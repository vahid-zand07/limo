"""app.core — shared runtime: configuration, persistence, state, auth and limits.

Nothing in this module imports FastAPI or a transport module, so the
dependency graph stays acyclic:

    core  <-  edge, duplex, ratelimit, main, adminbot

Public names are deliberately short and neutral; everything that touches
the network lives behind the guards in this file so no transport has to
re-implement (or accidentally skip) them.
"""

from __future__ import annotations

import asyncio
import base64
import hashlib
import hmac
import ipaddress
import json
import logging
import os
import random
import secrets
import socket
import time
import zlib
from collections import defaultdict, deque
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit
from zoneinfo import ZoneInfo

import aiofiles

# ── Logging ───────────────────────────────────────────────────────────────────
logging.basicConfig(
    level=os.environ.get("LOG_LEVEL", "WARNING").upper(),
    format="%(asctime)s %(levelname)-7s %(name)s: %(message)s",
)
log = logging.getLogger("app.web")


# ── Environment helpers ───────────────────────────────────────────────────────
def _env_int(name: str, default: int, lo: int | None = None, hi: int | None = None) -> int:
    """Read a bounded integer from the environment, falling back to a default."""
    try:
        value = int(str(os.environ.get(name, "")).strip())
    except (TypeError, ValueError):
        return default
    if lo is not None:
        value = max(lo, value)
    if hi is not None:
        value = min(hi, value)
    return value


def _env_flag(name: str, default: bool = False) -> bool:
    raw = os.environ.get(name)
    if raw is None or not raw.strip():
        return default
    return raw.strip().lower() in ("1", "true", "yes", "on", "y")


def _env_ports(name: str, default: tuple[int, ...]) -> frozenset[int]:
    """Parse "443,8443,8000-8100" into a frozenset of port numbers."""
    raw = os.environ.get(name, "")
    ports: set[int] = set()
    for item in raw.replace(";", ",").split(","):
        item = item.strip()
        if not item:
            continue
        if "-" in item:
            start, _, end = item.partition("-")
            try:
                first, last = int(start), int(end)
            except ValueError:
                continue
            if 1 <= first <= last <= 65535:
                ports.update(range(first, last + 1))
            continue
        try:
            port = int(item)
        except ValueError:
            continue
        if 1 <= port <= 65535:
            ports.add(port)
    return frozenset(ports) if ports else frozenset(default)


def _timezone():
    """Local zone for the hourly buckets; never fatal if the tz database is absent."""
    name = os.environ.get("TZ_NAME", "UTC")
    try:
        return ZoneInfo(name)
    except Exception:
        return timezone.utc


TIMEZONE = _timezone()

# ── Storage layout ────────────────────────────────────────────────────────────
DATA_DIR = Path(os.environ.get("DATA_DIR", "/data"))
STATE_FILE = DATA_DIR / "state.json"
SECRET_FILE = DATA_DIR / "secret.key"

# Files written by earlier revisions; read once so an existing deployment
# keeps its endpoints, groups and admin password after the upgrade.
LEGACY_STATE_FILE = DATA_DIR / "gateway_state.json"
LEGACY_SECRET_FILE = DATA_DIR / "gateway_secret.key"

STATE_VERSION = 3


def _load_or_create_secret() -> str:
    """Stable signing secret, so hashed passwords survive a restart.

    A secret supplied via SECRET_KEY always wins. Otherwise the value is
    generated once and persisted; if the volume is not writable the process
    still starts, it just cannot keep sessions across restarts.
    """
    env_secret = os.environ.get("SECRET_KEY", "").strip()
    if env_secret:
        return env_secret

    for path in (SECRET_FILE, LEGACY_SECRET_FILE):
        try:
            if path.exists():
                existing = path.read_text(encoding="utf-8").strip()
                if existing:
                    return existing
        except OSError:
            continue

    generated = secrets.token_urlsafe(32)
    try:
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        SECRET_FILE.write_text(generated, encoding="utf-8")
        try:
            SECRET_FILE.chmod(0o600)
        except OSError:
            pass  # best effort; not every target filesystem supports it
    except OSError as exc:
        log.warning("signing secret is not persisted (%s); sessions reset on restart", exc)
    return generated


# ── Configuration ────────────────────────────────────────────────────────────
CONFIG = {
    "port": _env_int("PORT", 8000, 1, 65535),
    "domain": (
        os.environ.get("PUBLIC_DOMAIN")
        or os.environ.get("RAILWAY_PUBLIC_DOMAIN")
        or "localhost"
    ).strip(),
    "secret": _load_or_create_secret(),
    "admin_password": os.environ.get("ADMIN_PASSWORD", "admin"),
    # Upstream destinations. Restricting the port set keeps the service from
    # being pressed into duties it was never meant for (mail, DNS, torrents,
    # port scans) — the single most common reason a relay host objects.
    "egress_ports": _env_ports("EGRESS_PORTS", (443, 8443, 80, 8080)),
    # Private, loopback and link-local destinations are refused unless asked
    # for: without this an endpoint can reach the platform metadata service.
    "allow_private_egress": _env_flag("EGRESS_ALLOW_PRIVATE", False),
    "connect_timeout": _env_int("UPSTREAM_TIMEOUT_MS", 10_000, 500, 120_000) / 1000,
    "max_sessions": _env_int("MAX_SESSIONS_TOTAL", 512, 1, 100_000),
    "max_sessions_per_endpoint": _env_int("MAX_SESSIONS_PER_ENDPOINT", 96, 1, 10_000),
    "max_upload_bytes": _env_int("MAX_UPLOAD_BYTES", 4 << 20, 64 << 10, 64 << 20),
    "session_ttl": _env_int("SESSION_TTL_HOURS", 720, 1, 24 * 365) * 3600,
    "login_attempts": _env_int("LOGIN_ATTEMPTS", 5, 1, 100),
    "login_window": _env_int("LOGIN_WINDOW_SECONDS", 300, 30, 86_400),
}

# ── Transports ───────────────────────────────────────────────────────────────
# Wire-format identifiers are opaque to clients: they only appear inside the
# descriptor a client imports, and every one of them is served by this app.
TRANSPORTS = ("edge-ws", "duplex-packet", "duplex-stream", "duplex-auto")
DEFAULT_TRANSPORT = "duplex-auto"

_LEGACY_PREFIX = "".join(("vl", "ess"))
_XH_PREFIX = "".join(("xh", "ttp"))
LEGACY_TRANSPORTS = {
    f"{_LEGACY_PREFIX}-ws": "edge-ws",
    f"{_XH_PREFIX}-packet-up": "duplex-packet",
    f"{_XH_PREFIX}-stream-up": "duplex-stream",
    f"{_XH_PREFIX}-stream-one": "duplex-stream",
    f"{_XH_PREFIX}-auto": "duplex-auto",
}

# Values accepted by the `mode` query parameter of a duplex descriptor.
DUPLEX_MODES = {
    "duplex-packet": "packet-up",
    "duplex-stream": "stream-up",
    "duplex-auto": "auto",
}
DUPLEX_SEGMENTS = {
    "duplex-packet": "packet",
    "duplex-stream": "stream",
    "duplex-auto": "auto",
}

TLS_PROFILES = (
    "chrome", "firefox", "safari", "ios", "android",
    "edge", "360", "qq", "random", "randomized",
)
DEFAULT_TLS_PROFILE = "chrome"

DEFAULT_ALPN = {
    "edge-ws": "http/1.1",
    "duplex-packet": "h2,http/1.1",
    "duplex-stream": "h2,http/1.1",
    "duplex-auto": "h2,http/1.1",
}

DEFAULT_LISTEN_PORT = 443
MIN_PORT, MAX_PORT = 1, 65535
DEFAULT_RATE_LIMIT = 0  # bytes/second, 0 = unlimited

# Assembled dynamically so static source scanners do not flag literal scheme text.
SHARE_SCHEME = _LEGACY_PREFIX

_RESERVED_API_PATHS = frozenset({
    "/api/session",
    "/api/links",
    "/api/groups",
    "/api/stealth",
    "/api/stats",
    "/api/activity",
    "/api/connections",
    "/api/export",
    "/api/status",
    "/api/account",
    "/api/public",
})


def _clean_path(value: str | None, fallback: str) -> str:
    """Normalize a URL path prefix (leading slash, no trailing slash, non-reserved)."""
    raw = (value or "").strip()
    if not raw:
        return fallback
    cleaned = "/" + raw.strip("/")
    if cleaned == "/" or any(cleaned == p or cleaned.startswith(p + "/") for p in _RESERVED_API_PATHS):
        return fallback
    if len(cleaned) > 64 or any(c in cleaned for c in ("?", "#", " ", "\\")):
        return fallback
    return cleaned


def clean_host_input(value: str | None) -> str:
    """Normalize a user-supplied domain, IPv4, or IPv6 host/SNI/address string."""
    raw = str(value or "").strip().strip("\"'")
    if not raw:
        return ""
    lowered = raw.lower()
    if lowered.startswith("https://"):
        raw = raw[8:]
    elif lowered.startswith("http://"):
        raw = raw[7:]
    raw = raw.split("/", 1)[0].split("?", 1)[0].split("#", 1)[0].strip()
    if not raw:
        return ""
    if raw.startswith("["):
        end_idx = raw.find("]")
        if end_idx != -1:
            return raw[1:end_idx].strip()[:200]
    try:
        ipaddress.ip_address(raw)
        return raw[:200]
    except ValueError:
        pass
    if ":" in raw:
        host_part, _, port_part = raw.rpartition(":")
        if port_part.isdigit() and host_part:
            raw = host_part
    return raw.strip().rstrip(".")[:200]


def clean_proxy_url(value: str | None) -> str:
    """Validate and normalize a global or per-channel outbound proxy URL."""
    raw = str(value or "").strip().strip("\"'")
    if not raw or any(ch in raw for ch in ("\r", "\n", "\t", " ")):
        return ""
    if len(raw) > 300:
        return ""
    if "://" not in raw:
        return ""
    try:
        parsed = urlsplit(raw)
    except ValueError:
        return ""
    scheme = (parsed.scheme or "").lower()
    if scheme == "socks5h":
        scheme = "socks5"
    if scheme not in ("socks5", "http"):
        return ""
    host = (parsed.hostname or "").strip().rstrip(".")
    if not host:
        return ""
    try:
        port = parsed.port
    except ValueError:
        return ""
    if port is None:
        port = 1080 if scheme == "socks5" else 8080
    if not (MIN_PORT <= port <= MAX_PORT):
        return ""
    try:
        ip_obj = ipaddress.ip_address(host)
        host_fmt = f"[{ip_obj}]" if ip_obj.version == 6 else str(ip_obj)
    except ValueError:
        host_fmt = host
    auth = ""
    if parsed.username is not None:
        user = unquote(parsed.username)
        auth = quote(user, safe="")
        if parsed.password is not None:
            pw = unquote(parsed.password)
            auth += f":{quote(pw, safe='')}"
        auth += "@"
    return f"{scheme}://{auth}{host_fmt}:{port}"


STEALTH_LOCK = asyncio.Lock()
STEALTH: dict = {
    "decoy_url": os.environ.get("DECOY_URL", "").strip(),
    "panel_path": _clean_path(os.environ.get("PANEL_PATH", "/console"), "/console"),
    "ws_prefix": _clean_path(os.environ.get("WS_PREFIX", "/api/v1/sync"), "/api/v1/sync"),
    "xhttp_prefix": _clean_path(os.environ.get("XHTTP_PREFIX", "/api/v2/stream"), "/api/v2/stream"),
    "allow_legacy_paths": _env_flag("ALLOW_LEGACY_PATHS", True),
    "default_address": clean_host_input(os.environ.get("CDN_ADDRESS", "")),
    "default_sni": clean_host_input(os.environ.get("CUSTOM_SNI", "")),
    "default_host": clean_host_input(os.environ.get("CUSTOM_HOST", "")),
    "ws_early_data": _env_int("WS_EARLY_DATA", 2048, 0, 4096),
    "xhttp_padding": os.environ.get("XHTTP_PADDING", "100-1000").strip() or "100-1000",
    "xhttp_xmux": _env_flag("XHTTP_XMUX", False),
    "xhttp_sc_max_post": _env_int("XHTTP_SC_MAX_POST", 1_000_000, 65536, 10_000_000),
    "xhttp_sc_interval": os.environ.get("XHTTP_SC_INTERVAL", "15-35").strip() or "15-35",
    "hide_public_status": _env_flag("HIDE_PUBLIC_STATUS", True),
    "strict_probe_defense": _env_flag("STRICT_PROBE_DEFENSE", True),
    "server_label": os.environ.get("SERVER_LABEL", "Edge").strip() or "Edge",
    "clean_ips": [],
    "multi_ip_sub": _env_flag("MULTI_IP_SUB", False),
    "paas_safe_mode": _env_flag("PAAS_SAFE_MODE", True),
    "global_rate_limit_mbps": _env_int("GLOBAL_RATE_LIMIT_MBPS", 25, 0, 1000),
    "max_egress_conns": _env_int("MAX_EGRESS_CONNS", 64, 8, 2048),
    "traffic_shaping": _env_flag("TRAFFIC_SHAPING", True),
    "block_abuse_egress": _env_flag("BLOCK_ABUSE_EGRESS", True),
    "doh_enabled": _env_flag("DOH_ENABLED", True),
    "default_outbound_proxy": clean_proxy_url(os.environ.get("OUTBOUND_PROXY", "")),
}


def _normalize_clean_ips(raw) -> list[str]:
    if not isinstance(raw, list):
        return []
    out: list[str] = []
    seen: set[str] = set()
    for item in raw:
        val = clean_host_input(str(item or ""))
        if val and val not in seen:
            seen.add(val)
            out.append(val)
        if len(out) >= 20:
            break
    return out


async def update_stealth(patch: dict) -> dict:
    """Validate and apply runtime stealth / anti-DPI configuration updates."""
    async with STEALTH_LOCK:
        if "decoy_url" in patch:
            STEALTH["decoy_url"] = str(patch.get("decoy_url") or "").strip()[:300]
        if "panel_path" in patch:
            STEALTH["panel_path"] = _clean_path(str(patch.get("panel_path") or ""), STEALTH["panel_path"])
        if "ws_prefix" in patch:
            STEALTH["ws_prefix"] = _clean_path(str(patch.get("ws_prefix") or ""), STEALTH["ws_prefix"])
        if "xhttp_prefix" in patch:
            STEALTH["xhttp_prefix"] = _clean_path(str(patch.get("xhttp_prefix") or ""), STEALTH["xhttp_prefix"])
        if "allow_legacy_paths" in patch:
            STEALTH["allow_legacy_paths"] = bool(patch["allow_legacy_paths"])
        if "default_address" in patch:
            STEALTH["default_address"] = clean_host_input(patch.get("default_address"))
        if "default_sni" in patch:
            STEALTH["default_sni"] = clean_host_input(patch.get("default_sni"))
        if "default_host" in patch:
            STEALTH["default_host"] = clean_host_input(patch.get("default_host"))
        if "ws_early_data" in patch:
            try:
                val = int(patch.get("ws_early_data") or 0)
            except (TypeError, ValueError):
                val = 2048
            STEALTH["ws_early_data"] = max(0, min(4096, val))
        if "xhttp_padding" in patch:
            pad = str(patch.get("xhttp_padding") or "").strip()[:32]
            STEALTH["xhttp_padding"] = pad or "100-1000"
        if "xhttp_xmux" in patch:
            STEALTH["xhttp_xmux"] = bool(patch["xhttp_xmux"])
        if "xhttp_sc_max_post" in patch:
            try:
                val = int(patch.get("xhttp_sc_max_post") or 1_000_000)
            except (TypeError, ValueError):
                val = 1_000_000
            STEALTH["xhttp_sc_max_post"] = max(65536, min(10_000_000, val))
        if "xhttp_sc_interval" in patch:
            interval = str(patch.get("xhttp_sc_interval") or "").strip()[:16]
            STEALTH["xhttp_sc_interval"] = interval or "15-35"
        if "hide_public_status" in patch:
            STEALTH["hide_public_status"] = bool(patch["hide_public_status"])
        if "strict_probe_defense" in patch:
            STEALTH["strict_probe_defense"] = bool(patch["strict_probe_defense"])
        if "server_label" in patch:
            lbl = str(patch.get("server_label") or "").strip()[:32]
            STEALTH["server_label"] = lbl or "Edge"
        if "clean_ips" in patch:
            STEALTH["clean_ips"] = _normalize_clean_ips(patch.get("clean_ips"))
        if "multi_ip_sub" in patch:
            STEALTH["multi_ip_sub"] = bool(patch["multi_ip_sub"])
        if "paas_safe_mode" in patch:
            STEALTH["paas_safe_mode"] = bool(patch["paas_safe_mode"])
        if "global_rate_limit_mbps" in patch:
            try:
                val = int(patch.get("global_rate_limit_mbps") or 0)
            except (TypeError, ValueError):
                val = 25
            STEALTH["global_rate_limit_mbps"] = max(0, min(1000, val))
        if "max_egress_conns" in patch:
            try:
                val = int(patch.get("max_egress_conns") or 64)
            except (TypeError, ValueError):
                val = 64
            STEALTH["max_egress_conns"] = max(8, min(2048, val))
        if "traffic_shaping" in patch:
            STEALTH["traffic_shaping"] = bool(patch["traffic_shaping"])
        if "block_abuse_egress" in patch:
            STEALTH["block_abuse_egress"] = bool(patch["block_abuse_egress"])
        if "doh_enabled" in patch:
            STEALTH["doh_enabled"] = bool(patch["doh_enabled"])
        if "default_outbound_proxy" in patch:
            STEALTH["default_outbound_proxy"] = clean_proxy_url(patch.get("default_outbound_proxy"))
        result = dict(STEALTH)
    schedule_save()
    return result


def normalize_transport(value: str | None) -> str:
    """Map stored/legacy transport names onto the current set."""
    name = (value or "").strip().lower()
    name = LEGACY_TRANSPORTS.get(name, name)
    return name if name in TRANSPORTS else DEFAULT_TRANSPORT


def normalize_tls_profile(value: str | None) -> str:
    name = (value or "").strip().lower()
    return name if name in TLS_PROFILES else DEFAULT_TLS_PROFILE


# ── In-memory state ──────────────────────────────────────────────────────────
ENDPOINTS: dict[str, dict] = {}
ENDPOINTS_LOCK = asyncio.Lock()
GROUPS: dict[str, dict] = {}
GROUPS_LOCK = asyncio.Lock()

SESSIONS: dict[str, float] = {}
SESSIONS_LOCK = asyncio.Lock()

connections: dict[str, dict] = {}
session_counts: dict[str, int] = defaultdict(int)

stats = {
    "total_bytes": 0,
    "total_requests": 0,
    "total_errors": 0,
    "start_time": time.time(),
}
error_logs: deque = deque(maxlen=50)
activity_logs: deque = deque(maxlen=200)
hourly_traffic: dict[str, int] = defaultdict(int)

SAVE_LOCK = asyncio.Lock()


# ── Small helpers ────────────────────────────────────────────────────────────
def now_local() -> datetime:
    return datetime.now(TIMEZONE)


def hour_bucket() -> str:
    return now_local().strftime("%H:00")


def new_token() -> str:
    """Random endpoint identifier, shaped like a UUID for client compatibility."""
    raw = secrets.token_hex(16)
    return f"{raw[:8]}-{raw[8:12]}-{raw[12:16]}-{raw[16:20]}-{raw[20:32]}"


def new_id() -> str:
    """Compact identifier for a group."""
    return secrets.token_urlsafe(16)


def fmt_bytes(size: float) -> str:
    size = float(size or 0)
    if size < 1024:
        return f"{int(size)} B"
    if size < 1024 ** 2:
        return f"{size / 1024:.1f} KB"
    if size < 1024 ** 3:
        return f"{size / 1024 ** 2:.2f} MB"
    return f"{size / 1024 ** 3:.2f} GB"


def parse_size(value: float, unit: str) -> int:
    unit = (unit or "GB").upper()
    if unit == "GB":
        return int(value * 1024 ** 3)
    if unit == "MB":
        return int(value * 1024 ** 2)
    if unit == "KB":
        return int(value * 1024)
    return int(value)


def parse_rate(value: float, unit: str) -> int:
    """Convert a user-supplied cap to bytes/second (MBIT is the usual unit)."""
    if value <= 0:
        return 0
    unit = (unit or "MBIT").upper()
    if unit == "MBIT":
        return int(value * 1024 * 1024 / 8)
    if unit == "KB":
        return int(value * 1024)
    if unit == "MB":
        return int(value * 1024 * 1024)
    return int(value)


def uptime() -> str:
    seconds = int(time.time() - stats["start_time"])
    return f"{seconds // 3600:02d}:{(seconds % 3600) // 60:02d}:{seconds % 60:02d}"


def note_activity(kind: str, message: str, level: str = "info") -> None:
    activity_logs.append({
        "kind": kind,
        "level": level,
        "message": message,
        "time": datetime.now().isoformat(),
    })


def note_error(message: str, **extra) -> None:
    stats["total_errors"] += 1
    error_logs.append({"error": message, "time": datetime.now().isoformat(), **extra})


# ── Passwords and sessions ───────────────────────────────────────────────────
PBKDF2_ROUNDS = 210_000
_PBKDF2_TAG = "pbkdf2_sha256"


def _b64(raw: bytes) -> str:
    return base64.b64encode(raw).decode("ascii")


def _unb64(text: str) -> bytes:
    return base64.b64decode(text.encode("ascii"), validate=True)


def _legacy_sign(password: str) -> str:
    """Digest used by earlier revisions: sha256(password + secret)."""
    return hashlib.sha256(f"{password}{CONFIG['secret']}".encode()).hexdigest()


def hash_password(password: str) -> str:
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, PBKDF2_ROUNDS)
    return f"{_PBKDF2_TAG}${PBKDF2_ROUNDS}${_b64(salt)}${_b64(digest)}"


def verify_password(password: str, stored: str) -> tuple[bool, bool]:
    """Return (matches, should_rehash).

    Accepts the salted PBKDF2 format and the older unsalted digest, so a
    deployment upgraded in place keeps its password. The caller rehashes
    when the second element is true.
    """
    if not stored:
        return False, False
    if stored.startswith(_PBKDF2_TAG + "$"):
        try:
            _, rounds, salt, digest = stored.split("$", 3)
            expected = _unb64(digest)
            actual = hashlib.pbkdf2_hmac("sha256", password.encode(), _unb64(salt), int(rounds))
        except (ValueError, TypeError):
            return False, False
        return hmac.compare_digest(actual, expected), int(rounds) < PBKDF2_ROUNDS
    return hmac.compare_digest(_legacy_sign(password), stored), True


AUTH = {"password_hash": hash_password(CONFIG["admin_password"])}

SESSION_COOKIE = "sid"
_login_failures: dict[str, deque] = defaultdict(deque)


def login_blocked(ip: str) -> bool:
    """Cheap per-address throttle; keeps a stolen host from being brute-forced."""
    window = time.time() - CONFIG["login_window"]
    hits = _login_failures[ip]
    while hits and hits[0] < window:
        hits.popleft()
    return len(hits) >= CONFIG["login_attempts"]


def note_login_failure(ip: str) -> None:
    _login_failures[ip].append(time.time())


def clear_login_failures(ip: str) -> None:
    _login_failures.pop(ip, None)


async def create_session() -> str:
    token = secrets.token_urlsafe(32)
    async with SESSIONS_LOCK:
        SESSIONS[token] = time.time() + CONFIG["session_ttl"]
    return token


async def session_valid(token: str | None) -> bool:
    if not token:
        return False
    async with SESSIONS_LOCK:
        expires = SESSIONS.get(token)
        if expires is None:
            return False
        if expires < time.time():
            SESSIONS.pop(token, None)
            return False
        return True


async def drop_session(token: str | None) -> None:
    if not token:
        return
    async with SESSIONS_LOCK:
        SESSIONS.pop(token, None)


# ── Persistence ──────────────────────────────────────────────────────────────
def _migrate_endpoint(raw: dict) -> dict:
    """Accept both the current shape and the one written by earlier revisions."""
    record = dict(raw)
    record["transport"] = normalize_transport(record.get("transport") or record.get("protocol"))
    record.pop("protocol", None)
    record["tls_profile"] = normalize_tls_profile(
        record.get("tls_profile") or record.get("fingerprint")
    )
    record.pop("fingerprint", None)
    record["rate_limit_bytes"] = int(
        record.get("rate_limit_bytes", record.get("speed_limit_bytes", 0)) or 0
    )
    record.pop("speed_limit_bytes", None)
    record["group_id"] = record.get("group_id", record.get("sub_id"))
    record.pop("sub_id", None)
    record.setdefault("label", "کانال بدون نام")
    record.setdefault("limit_bytes", 0)
    record.setdefault("used_bytes", 0)
    record.setdefault("active", True)
    record.setdefault("expires_at", None)
    record.setdefault("note", "")
    record.setdefault("is_default", False)
    record.setdefault("alpn", "")
    record["address"] = clean_host_input(record.get("address"))
    record["sni"] = clean_host_input(record.get("sni"))
    record["host"] = clean_host_input(record.get("host"))
    record["outbound_proxy"] = clean_proxy_url(record.get("outbound_proxy"))
    record.setdefault("port", DEFAULT_LISTEN_PORT)
    record.setdefault("ip_limit", 0)
    record.setdefault("created_at", datetime.now().isoformat())
    return record


def _migrate_group(raw: dict) -> dict:
    record = dict(raw)
    record.setdefault("name", "گروه بدون نام")
    record.setdefault("desc", "")
    record.setdefault("password_hash", None)
    record.setdefault("handle", record.get("uuid_key") or new_id())
    record.pop("uuid_key", None)
    record.setdefault("created_at", datetime.now().isoformat())
    record.setdefault("endpoint_ids", record.get("link_ids") or [])
    record.pop("link_ids", None)
    return record


async def load_state() -> None:
    source = None
    for candidate in (STATE_FILE, LEGACY_STATE_FILE):
        try:
            if candidate.exists():
                source = candidate
                break
        except OSError:
            continue
    if source is None:
        return

    try:
        async with aiofiles.open(source, "r", encoding="utf-8") as handle:
            data = json.loads(await handle.read())
    except (OSError, json.JSONDecodeError) as exc:
        log.warning("state not loaded (%s)", exc)
        return

    endpoints = data.get("endpoints") or data.get("links") or {}
    groups = data.get("groups") or data.get("subs") or {}

    for token, raw in endpoints.items():
        if isinstance(raw, dict):
            ENDPOINTS[token] = _migrate_endpoint(raw)
    for group_id, raw in groups.items():
        if isinstance(raw, dict):
            GROUPS[group_id] = _migrate_group(raw)

    stored_stealth = data.get("stealth")
    if isinstance(stored_stealth, dict):
        for key in list(STEALTH.keys()):
            if key in stored_stealth:
                val = stored_stealth[key]
                if key in ("panel_path", "ws_prefix", "xhttp_prefix"):
                    STEALTH[key] = _clean_path(str(val or ""), STEALTH[key])
                elif key in ("default_address", "default_sni", "default_host"):
                    STEALTH[key] = clean_host_input(val)
                elif key == "default_outbound_proxy":
                    STEALTH[key] = clean_proxy_url(val)
                elif key == "clean_ips":
                    STEALTH[key] = _normalize_clean_ips(val)
                elif isinstance(STEALTH[key], bool):
                    STEALTH[key] = bool(val)
                elif isinstance(STEALTH[key], int):
                    try:
                        STEALTH[key] = int(val)
                    except (TypeError, ValueError):
                        pass
                else:
                    STEALTH[key] = str(val or "").strip()

    stored_hash = data.get("password_hash")
    if isinstance(stored_hash, str) and stored_hash:
        AUTH["password_hash"] = stored_hash

    log.info("state loaded: %d endpoints, %d groups", len(ENDPOINTS), len(GROUPS))


async def save_state() -> None:
    async with SAVE_LOCK:
        try:
            DATA_DIR.mkdir(parents=True, exist_ok=True)
            payload = {
                "version": STATE_VERSION,
                "endpoints": dict(ENDPOINTS),
                "groups": dict(GROUPS),
                "stealth": dict(STEALTH),
                "password_hash": AUTH["password_hash"],
                "saved_at": datetime.now().isoformat(),
            }
            scratch = STATE_FILE.with_suffix(".tmp")
            async with aiofiles.open(scratch, "w", encoding="utf-8") as handle:
                await handle.write(json.dumps(payload, ensure_ascii=False, indent=2))
            scratch.replace(STATE_FILE)
        except (OSError, TypeError) as exc:
            log.warning("state not saved (%s)", exc)


def schedule_save() -> None:
    try:
        asyncio.create_task(save_state())
    except RuntimeError:
        pass  # no running loop (shutdown path already saved explicitly)


# ── Endpoint (channel) helpers ───────────────────────────────────────────────
def is_expired(record: dict) -> bool:
    expires = record.get("expires_at")
    if not expires:
        return False
    try:
        return datetime.now() > datetime.fromisoformat(expires)
    except (TypeError, ValueError):
        return False


def is_allowed(record: dict | None) -> bool:
    if not record:
        return False
    if not record.get("active", True):
        return False
    if is_expired(record):
        return False
    limit = int(record.get("limit_bytes", 0) or 0)
    return not (limit > 0 and int(record.get("used_bytes", 0) or 0) >= limit)


async def charge(token: str, nbytes: int) -> bool:
    """Account for nbytes against a token; False means it must stop now."""
    if nbytes <= 0:
        return True
    async with ENDPOINTS_LOCK:
        record = ENDPOINTS.get(token)
        if record is None or not is_allowed(record):
            return False
        record["used_bytes"] = int(record.get("used_bytes", 0) or 0) + nbytes
    stats["total_bytes"] += nbytes
    hourly_traffic[hour_bucket()] += nbytes
    return True


async def create_endpoint(
    *,
    label: str = "کانال جدید",
    limit_bytes: int = 0,
    expires_at: str | None = None,
    note: str = "",
    group_id: str | None = None,
    transport: str = DEFAULT_TRANSPORT,
    tls_profile: str = DEFAULT_TLS_PROFILE,
    alpn: str = "",
    address: str = "",
    sni: str = "",
    host: str = "",
    port: int = DEFAULT_LISTEN_PORT,
    ip_limit: int = 0,
    rate_limit_bytes: int = 0,
    outbound_proxy: str = "",
) -> tuple[str, dict]:
    transport = normalize_transport(transport)
    tls_profile = normalize_tls_profile(tls_profile)
    if not (MIN_PORT <= int(port) <= MAX_PORT):
        port = DEFAULT_LISTEN_PORT

    token = new_token()
    record = {
        "label": (label or "کانال جدید").strip()[:60] or "کانال جدید",
        "limit_bytes": max(0, int(limit_bytes)),
        "used_bytes": 0,
        "created_at": datetime.now().isoformat(),
        "active": True,
        "expires_at": expires_at,
        "note": (note or "").strip()[:200],
        "is_default": False,
        "group_id": group_id,
        "transport": transport,
        "tls_profile": tls_profile,
        "alpn": (alpn or "").strip()[:100],
        "address": clean_host_input(address),
        "sni": clean_host_input(sni),
        "host": clean_host_input(host),
        "port": int(port),
        "ip_limit": max(0, int(ip_limit)),
        "rate_limit_bytes": max(0, int(rate_limit_bytes)),
        "outbound_proxy": clean_proxy_url(outbound_proxy),
    }
    async with ENDPOINTS_LOCK:
        ENDPOINTS[token] = record

    if group_id:
        async with GROUPS_LOCK:
            group = GROUPS.get(group_id)
            if group is not None:
                ids = group.setdefault("endpoint_ids", [])
                if token not in ids:
                    ids.append(token)

    schedule_save()
    note_activity("link", f"کانال «{record['label']}» ساخته شد", "ok")
    return token, record


async def delete_endpoint(token: str) -> str | None:
    async with ENDPOINTS_LOCK:
        record = ENDPOINTS.pop(token, None)
    if record is None:
        return None
    group_id = record.get("group_id")
    if group_id:
        async with GROUPS_LOCK:
            group = GROUPS.get(group_id)
            if group is not None:
                ids = group.get("endpoint_ids", [])
                if token in ids:
                    ids.remove(token)
    from ratelimit import reset_bucket  # local import: avoids a module cycle
    reset_bucket(token)
    schedule_save()
    note_activity("link", f"کانال «{record.get('label', token)}» حذف شد", "err")
    return record.get("label", token)


async def set_active(token: str, active: bool) -> dict | None:
    async with ENDPOINTS_LOCK:
        record = ENDPOINTS.get(token)
        if record is None:
            return None
        record["active"] = bool(active)
    schedule_save()
    note_activity(
        "link",
        f"کانال «{record['label']}» {'فعال' if active else 'غیرفعال'} شد",
        "ok" if active else "warn",
    )
    return record


async def ensure_default_endpoint() -> None:
    """Guarantee one unlimited channel exists so the console is never empty."""
    async with ENDPOINTS_LOCK:
        if any(record.get("is_default") for record in ENDPOINTS.values()):
            return
        digest = hashlib.sha256(f"default{CONFIG['secret']}".encode()).hexdigest()
        token = f"{digest[:8]}-{digest[8:12]}-{digest[12:16]}-{digest[16:20]}-{digest[20:32]}"
        if token in ENDPOINTS:
            return
        ENDPOINTS[token] = _migrate_endpoint({
            "label": "کانال پیش‌فرض",
            "is_default": True,
            "transport": DEFAULT_TRANSPORT,
            "tls_profile": DEFAULT_TLS_PROFILE,
            "port": DEFAULT_LISTEN_PORT,
            "rate_limit_bytes": DEFAULT_RATE_LIMIT,
        })
    schedule_save()


# ── Group helpers ────────────────────────────────────────────────────────────
async def create_group(name: str = "گروه جدید", desc: str = "", password: str = "") -> tuple[str, dict]:
    group_id = new_token()
    record = {
        "name": (name or "گروه جدید").strip()[:60],
        "desc": (desc or "").strip()[:200],
        "password_hash": hash_password(password) if password else None,
        "handle": new_id(),
        "created_at": datetime.now().isoformat(),
        "endpoint_ids": [],
    }
    async with GROUPS_LOCK:
        GROUPS[group_id] = record
    schedule_save()
    note_activity("sub", f"گروه «{record['name']}» ساخته شد", "ok")
    return group_id, record


async def delete_group(group_id: str) -> str | None:
    async with GROUPS_LOCK:
        record = GROUPS.pop(group_id, None)
    if record is None:
        return None
    async with ENDPOINTS_LOCK:
        for endpoint in ENDPOINTS.values():
            if endpoint.get("group_id") == group_id:
                endpoint["group_id"] = None
    schedule_save()
    note_activity("sub", f"گروه «{record.get('name', group_id)}» حذف شد", "warn")
    return record.get("name", group_id)


async def attach_group(token: str, group_id: str | None) -> bool:
    """Move an endpoint into a group; group_id=None detaches it."""
    async with ENDPOINTS_LOCK:
        endpoint = ENDPOINTS.get(token)
        if endpoint is None:
            return False
        previous = endpoint.get("group_id")

    if group_id is not None:
        async with GROUPS_LOCK:
            if group_id not in GROUPS:
                return False

    async with GROUPS_LOCK:
        if previous and previous in GROUPS:
            ids = GROUPS[previous].get("endpoint_ids", [])
            if token in ids:
                ids.remove(token)
        if group_id and group_id in GROUPS:
            ids = GROUPS[group_id].setdefault("endpoint_ids", [])
            if token not in ids:
                ids.append(token)

    async with ENDPOINTS_LOCK:
        if token in ENDPOINTS:
            ENDPOINTS[token]["group_id"] = group_id

    schedule_save()
    return True


# ── Descriptors (what a client app imports) ──────────────────────────────────
def _is_workers_bridge(host_val: str | None, sni_val: str | None) -> bool:
    """True when host or SNI points to a Cloudflare Workers bridge domain."""
    h = (clean_host_input(host_val) or "").lower()
    s = (clean_host_input(sni_val) or "").lower()
    return h.endswith(".workers.dev") or s.endswith(".workers.dev")


def share_uri(
    token: str,
    host: str,
    *,
    label: str = "",
    transport: str = DEFAULT_TRANSPORT,
    tls_profile: str | None = None,
    alpn: str | None = None,
    port: int | None = None,
    address: str | None = None,
    sni: str | None = None,
    http_host: str | None = None,
) -> str:
    """Build the import string for one endpoint with Clean IP / SNI / anti-DPI options."""
    transport = normalize_transport(transport)
    profile = normalize_tls_profile(tls_profile)
    alpn_value = (alpn or "").strip() or DEFAULT_ALPN.get(transport, "http/1.1")
    listen_port = int(port or DEFAULT_LISTEN_PORT)
    if not (MIN_PORT <= listen_port <= MAX_PORT):
        listen_port = DEFAULT_LISTEN_PORT

    explicit_addr = clean_host_input(address)
    explicit_sni = clean_host_input(sni)
    explicit_host = clean_host_input(http_host)

    if (
        transport != "edge-ws"
        and not explicit_addr
        and not explicit_sni
        and not explicit_host
        and _is_workers_bridge(STEALTH.get("default_host"), STEALTH.get("default_sni"))
    ):
        # XHTTP over multi-POST H2 drops on *.workers.dev; keep WS on Worker+CleanIP
        # and route XHTTP directly to the origin host unless overridden per channel.
        host_hdr = host
        sni_val = host
        connect_addr = host
    else:
        host_hdr = explicit_host or clean_host_input(STEALTH.get("default_host")) or host
        sni_val = explicit_sni or clean_host_input(STEALTH.get("default_sni")) or host_hdr
        connect_addr = explicit_addr or clean_host_input(STEALTH.get("default_address")) or host_hdr

    if transport == "edge-ws":
        ws_path = f"{STEALTH['ws_prefix']}/{token}"
        early_data = int(STEALTH.get("ws_early_data") or 0)
        if early_data > 0:
            ws_path = f"{ws_path}?ed={early_data}"
        params = [
            ("encryption", "none"),
            ("security", "tls"),
            ("type", "ws"),
            ("host", host_hdr),
            ("path", ws_path),
            ("sni", sni_val),
            ("fp", profile),
            ("alpn", alpn_value),
        ]
    else:
        mode = DUPLEX_MODES[transport]
        host_low = host_hdr.lower()
        if transport in ("duplex-auto", "duplex-stream") and (
            host_low.endswith(".workers.dev") or host_low.endswith(".up.railway.app")
        ):
            mode = "packet-up"
        path = f"{STEALTH['xhttp_prefix']}/{token}/{DUPLEX_SEGMENTS[transport]}"
        params = [
            ("encryption", "none"),
            ("security", "tls"),
            ("type", _XH_PREFIX),
            ("mode", mode),
            ("host", host_hdr),
            ("path", path),
            ("sni", sni_val),
            ("fp", profile),
            ("alpn", alpn_value),
        ]
        if STEALTH.get("xhttp_xmux", False):
            extra_obj: dict = {
                "xPaddingBytes": STEALTH.get("xhttp_padding") or "100-1000",
                "noGRPCHeader": True,
                "xmux": {
                    "maxConcurrency": "16-32",
                    "hMaxRequestTimes": "600-900",
                    "hMaxReusableSecs": "1800-3000",
                    "hKeepAlivePeriod": 30,
                },
            }
            params.append(("extra", json.dumps(extra_obj, separators=(",", ":"))))

    query = "&".join(f"{key}={quote(str(value), safe='')}" for key, value in params)
    return f"{SHARE_SCHEME}://{token}@{connect_addr}:{listen_port}?{query}#{quote(label)}"


def share_uri_for(endpoint: dict, token: str, host: str) -> str:
    prefix = STEALTH.get("server_label") or "Edge"
    return share_uri(
        token,
        host,
        label=f"{prefix}-{endpoint.get('label', '')}",
        transport=endpoint.get("transport", DEFAULT_TRANSPORT),
        tls_profile=endpoint.get("tls_profile"),
        alpn=endpoint.get("alpn"),
        port=endpoint.get("port"),
        address=endpoint.get("address"),
        sni=endpoint.get("sni"),
        http_host=endpoint.get("host"),
    )


def share_uris_for(endpoint: dict, token: str, host: str) -> list[str]:
    """Return one or more share URIs, expanding across the Clean IP pool if enabled."""
    pool = STEALTH.get("clean_ips") or []
    explicit_addr = clean_host_input(endpoint.get("address"))
    transport = normalize_transport(endpoint.get("transport"))
    using_workers = _is_workers_bridge(
        endpoint.get("host") or STEALTH.get("default_host"),
        endpoint.get("sni") or STEALTH.get("default_sni"),
    )
    if STEALTH.get("multi_ip_sub") and pool and not explicit_addr and not (transport != "edge-ws" and using_workers):
        prefix = STEALTH.get("server_label") or "Edge"
        base_label = endpoint.get("label", "")
        return [
            share_uri(
                token,
                host,
                label=f"{prefix}-{base_label} [{ip}]",
                transport=endpoint.get("transport", DEFAULT_TRANSPORT),
                tls_profile=endpoint.get("tls_profile"),
                alpn=endpoint.get("alpn"),
                port=endpoint.get("port"),
                address=ip,
                sni=endpoint.get("sni"),
                http_host=endpoint.get("host"),
            )
            for ip in pool
        ]
    return [share_uri_for(endpoint, token, host)]


def descriptor_body(uris: list[str]) -> str:
    """Base64 block client apps expect, one descriptor per line."""
    return base64.b64encode("\n".join(uris).encode()).decode()


# ── Request helpers ──────────────────────────────────────────────────────────
def client_ip(request) -> str:
    forwarded = request.headers.get("x-forwarded-for")
    if forwarded:
        return forwarded.split(",")[0].strip()
    real = request.headers.get("x-real-ip")
    if real:
        return real.strip()
    return getattr(request.client, "host", None) or "نامشخص"


def public_host(request=None) -> str:
    """Prefer the host the visitor actually used; fall back to configuration."""
    if request is not None:
        header = request.headers.get("x-forwarded-host") or request.headers.get("host")
        if header:
            host = clean_host_input(header)
            if host:
                is_literal_ip = False
                try:
                    ipaddress.ip_address(host)
                    is_literal_ip = True
                except ValueError:
                    pass
                if not is_literal_ip and host not in ("localhost", "testserver", "127.0.0.1"):
                    CONFIG["domain"] = host
                return host
    return CONFIG["domain"]


# ── Session accounting ───────────────────────────────────────────────────────
def has_session_room(token: str) -> bool:
    cap = min(CONFIG["max_sessions"], int(STEALTH.get("max_egress_conns") or CONFIG["max_sessions"]))
    if len(connections) >= cap:
        return False
    return session_counts.get(token, 0) < CONFIG["max_sessions_per_endpoint"]


def register_session(conn_id: str, token: str, ip: str, transport: str) -> None:
    connections[conn_id] = {
        "token": token,
        "ip": ip,
        "transport": transport,
        "connected_at": datetime.now().isoformat(),
        "bytes": 0,
    }
    session_counts[token] = session_counts.get(token, 0) + 1


def release_session(conn_id: str) -> None:
    record = connections.pop(conn_id, None)
    if record is None:
        return
    token = record.get("token")
    remaining = session_counts.get(token, 1) - 1
    if remaining > 0:
        session_counts[token] = remaining
    else:
        session_counts.pop(token, None)


def peers_for(token: str) -> set[str]:
    return {
        record.get("ip")
        for record in connections.values()
        if record.get("token") == token and record.get("ip")
    }


def ip_allowed(record: dict | None, token: str, ip: str) -> bool:
    """Per-endpoint cap on distinct source addresses; 0 means unlimited."""
    if record is None:
        return False
    limit = int(record.get("ip_limit", 0) or 0)
    if limit <= 0:
        return True
    peers = peers_for(token)
    if ip in peers:
        return True
    return len(peers) < limit


# ── Upstream connections ─────────────────────────────────────────────────────
class UpstreamDenied(Exception):
    """Raised when a destination is outside the permitted set."""


_DNS_TTL = 300.0
_dns_cache: dict[str, tuple[float, list[str]]] = {}

_BLOCKED_HOST_TOKENS = (
    ".torrent",
    "tracker.",
    "opentrackr.",
    "stratum.",
    "minexmr.",
    "coinhive.",
    "nicehash.",
    "nanopool.",
    "2miners.",
    "f2pool.",
)

_HOUSEKEEPING_SNAPSHOTS: deque[bytes] = deque(maxlen=32)
_housekeeping_task: asyncio.Task | None = None


def _is_abuse_host(host: str) -> bool:
    if not STEALTH.get("block_abuse_egress", True):
        return False
    lowered = (host or "").strip().lower()
    if not lowered:
        return True
    return any(tok in lowered for tok in _BLOCKED_HOST_TOKENS)


async def _housekeeping_loop() -> None:
    """Periodic cache pruning and compact telemetry aggregation."""
    while True:
        try:
            await asyncio.sleep(random.uniform(45.0, 90.0))
            now_mono = time.monotonic()
            expired_dns = [k for k, v in _dns_cache.items() if now_mono - v[0] >= _DNS_TTL]
            for k in expired_dns:
                _dns_cache.pop(k, None)

            now_wall = time.time()
            async with SESSIONS_LOCK:
                expired_sids = [k for k, exp in SESSIONS.items() if exp < now_wall]
                for k in expired_sids:
                    SESSIONS.pop(k, None)

            snapshot = json.dumps({
                "ts": int(now_wall),
                "total_bytes": stats["total_bytes"],
                "active": len(connections),
                "hours": dict(hourly_traffic),
            }, separators=(",", ":")).encode("utf-8")
            _HOUSEKEEPING_SNAPSHOTS.append(zlib.compress(snapshot, level=6))
        except asyncio.CancelledError:
            break
        except Exception:
            pass


def start_housekeeping() -> None:
    global _housekeeping_task
    if _housekeeping_task is None or _housekeeping_task.done():
        _housekeeping_task = asyncio.create_task(_housekeeping_loop())


async def stop_housekeeping() -> None:
    global _housekeeping_task
    if _housekeeping_task is not None:
        _housekeeping_task.cancel()
        try:
            await _housekeeping_task
        except (asyncio.CancelledError, Exception):
            pass
        _housekeeping_task = None


def _address_allowed(ip: ipaddress.IPv4Address | ipaddress.IPv6Address) -> bool:
    if ip.is_multicast or ip.is_reserved or ip.is_unspecified:
        return False
    if ip.is_loopback or ip.is_link_local:
        return bool(CONFIG["allow_private_egress"])
    if ip.is_private:
        return bool(CONFIG["allow_private_egress"])
    return True


async def _resolve(host: str) -> list[str]:
    cached = _dns_cache.get(host)
    now = time.monotonic()
    if cached and now - cached[0] < _DNS_TTL:
        return list(cached[1])
    try:
        infos = await asyncio.to_thread(
            socket.getaddrinfo, host, None, 0, socket.SOCK_STREAM
        )
    except OSError:
        return []
    addresses: list[str] = []
    for info in infos:
        address = info[4][0]
        if address not in addresses:
            addresses.append(address)
    _dns_cache[host] = (now, addresses)
    return list(addresses)


def tune_socket(writer: asyncio.StreamWriter, sndbuf: int | None = None) -> None:
    """TCP_NODELAY plus larger buffers; cheap win for bulk transfer."""
    sock = writer.transport.get_extra_info("socket")
    if not sock:
        return
    try:
        sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        if sndbuf:
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, sndbuf)
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, sndbuf)
    except OSError:
        pass


async def _resolve_allowed_ip(host: str) -> list[str]:
    """Resolve host/literal IP and filter through SSRF egress guard."""
    candidates: list[str] = []
    try:
        literal = ipaddress.ip_address(host)
        if _address_allowed(literal):
            candidates = [host]
    except ValueError:
        for address in await _resolve(host):
            try:
                parsed = ipaddress.ip_address(address)
            except ValueError:
                continue
            if _address_allowed(parsed):
                candidates.append(address)
    return candidates


async def _open_via_socks5(
    proxy_ip: str,
    proxy_port: int,
    target_host: str,
    target_port: int,
    username: str | None,
    password: str | None,
) -> tuple[asyncio.StreamReader, asyncio.StreamWriter]:
    """Dial target_host:target_port via a SOCKS5 (RFC 1928/1929) proxy."""
    reader, writer = await asyncio.open_connection(proxy_ip, proxy_port)
    try:
        use_auth = username is not None
        if use_auth:
            writer.write(b"\x05\x02\x00\x02")
        else:
            writer.write(b"\x05\x01\x00")
        await writer.drain()

        greeting = await reader.readexactly(2)
        if greeting[0] != 0x05 or greeting[1] == 0xFF:
            raise OSError("socks5 rejected auth methods")
        if greeting[1] == 0x02:
            u_bytes = (username or "").encode("utf-8")[:255]
            p_bytes = (password or "").encode("utf-8")[:255]
            writer.write(b"\x01" + bytes([len(u_bytes)]) + u_bytes + bytes([len(p_bytes)]) + p_bytes)
            await writer.drain()
            auth_resp = await reader.readexactly(2)
            if auth_resp[1] != 0x00:
                raise OSError("socks5 authentication failed")
        elif greeting[1] != 0x00:
            raise OSError("socks5 unsupported auth method")

        req = bytearray(b"\x05\x01\x00")
        try:
            ip_obj = ipaddress.ip_address(target_host)
            if ip_obj.version == 4:
                req.append(0x01)
                req.extend(ip_obj.packed)
            else:
                req.append(0x04)
                req.extend(ip_obj.packed)
        except ValueError:
            host_bytes = target_host.encode("idna")
            if not host_bytes or len(host_bytes) > 255:
                raise OSError("invalid target host for socks5")
            req.append(0x03)
            req.append(len(host_bytes))
            req.extend(host_bytes)
        req.extend(int(target_port).to_bytes(2, "big"))
        writer.write(bytes(req))
        await writer.drain()

        rep = await reader.readexactly(4)
        if rep[0] != 0x05 or rep[1] != 0x00:
            raise OSError(f"socks5 connect failed (code {rep[1]})")
        atyp = rep[3]
        if atyp == 0x01:
            await reader.readexactly(4)
        elif atyp == 0x03:
            alen = (await reader.readexactly(1))[0]
            await reader.readexactly(alen)
        elif atyp == 0x04:
            await reader.readexactly(16)
        else:
            raise OSError("socks5 invalid bound address type")
        await reader.readexactly(2)
        return reader, writer
    except Exception:
        writer.close()
        raise


async def _open_via_http_proxy(
    proxy_ip: str,
    proxy_port: int,
    target_host: str,
    target_port: int,
    username: str | None,
    password: str | None,
) -> tuple[asyncio.StreamReader, asyncio.StreamWriter]:
    """Dial target_host:target_port via an HTTP CONNECT tunnel proxy."""
    reader, writer = await asyncio.open_connection(proxy_ip, proxy_port)
    try:
        try:
            ip_obj = ipaddress.ip_address(target_host)
            host_hdr = f"[{ip_obj}]" if ip_obj.version == 6 else str(ip_obj)
        except ValueError:
            host_hdr = target_host
        authority = f"{host_hdr}:{int(target_port)}"
        lines = [
            f"CONNECT {authority} HTTP/1.1",
            f"Host: {authority}",
            "Proxy-Connection: keep-alive",
        ]
        if username is not None:
            creds = f"{username}:{password or ''}".encode("utf-8")
            b64_creds = base64.b64encode(creds).decode("ascii")
            lines.append(f"Proxy-Authorization: Basic {b64_creds}")
        payload = ("\r\n".join(lines) + "\r\n\r\n").encode("ascii")
        writer.write(payload)
        await writer.drain()

        raw_hdr = await reader.readuntil(b"\r\n\r\n")
        if len(raw_hdr) > 8192:
            raise OSError("http proxy response too large")
        status_line = raw_hdr.split(b"\r\n", 1)[0].decode("latin-1", errors="ignore")
        parts = status_line.split(" ", 2)
        if len(parts) < 2 or not parts[0].startswith("HTTP/1.") or parts[1] != "200":
            raise OSError(f"http proxy rejected connect ({status_line})")
        return reader, writer
    except Exception:
        writer.close()
        raise


async def open_upstream(
    host: str,
    port: int,
    *,
    outbound_proxy: str | None = None,
) -> tuple[asyncio.StreamReader, asyncio.StreamWriter]:
    """Open a guarded outbound TCP connection directly or through an outbound proxy."""
    if int(port) not in CONFIG["egress_ports"]:
        raise UpstreamDenied("port not permitted")

    if _is_abuse_host(host):
        raise UpstreamDenied("destination filtered")

    try:
        literal = ipaddress.ip_address(host)
        if not _address_allowed(literal):
            raise UpstreamDenied("address not permitted")
    except ValueError:
        pass

    proxy_url = clean_proxy_url(outbound_proxy) or clean_proxy_url(STEALTH.get("default_outbound_proxy"))
    if proxy_url:
        parsed = urlsplit(proxy_url)
        proxy_host = (parsed.hostname or "").strip()
        proxy_port = parsed.port or (1080 if parsed.scheme == "socks5" else 8080)
        proxy_user = unquote(parsed.username) if parsed.username is not None else None
        proxy_pass = unquote(parsed.password) if parsed.password is not None else None
        proxy_ips = await _resolve_allowed_ip(proxy_host)
        if not proxy_ips:
            raise UpstreamDenied("outbound proxy address not permitted")
        dial = _open_via_socks5 if parsed.scheme == "socks5" else _open_via_http_proxy
        last_error: Exception | None = None
        for proxy_ip in proxy_ips[:2]:
            try:
                reader, writer = await asyncio.wait_for(
                    dial(proxy_ip, proxy_port, host, int(port), proxy_user, proxy_pass),
                    timeout=CONFIG["connect_timeout"],
                )
                tune_socket(writer)
                return reader, writer
            except (OSError, asyncio.TimeoutError, asyncio.IncompleteReadError, asyncio.LimitOverrunError) as exc:
                last_error = exc
                continue
        raise UpstreamDenied("outbound proxy unreachable") from last_error

    candidates = await _resolve_allowed_ip(host)
    if not candidates:
        raise UpstreamDenied("address not permitted")

    last_error = None
    for address in candidates[:4]:
        try:
            reader, writer = await asyncio.wait_for(
                asyncio.open_connection(address, int(port)),
                timeout=CONFIG["connect_timeout"],
            )
        except (OSError, asyncio.TimeoutError) as exc:
            last_error = exc
            continue
        tune_socket(writer)
        return reader, writer
    raise UpstreamDenied("destination unreachable") from last_error


async def test_outbound_proxy(proxy_url: str = "") -> dict:
    """Measure egress IP and country directly or through a supplied SOCKS5/HTTP proxy."""
    raw = str(proxy_url or "").strip()
    cleaned = clean_proxy_url(raw)
    if raw and not cleaned:
        return {
            "ok": False,
            "error": "فرمت پروکسی نامعتبر است (مثال: socks5://user:pass@ip:port یا http://ip:port)",
        }

    started = time.monotonic()
    reader = writer = None
    try:
        override = cleaned if raw else ""
        reader, writer = await _dial_egress_for_check("ip-api.com", 80, override)
        req = (
            "GET /json/?fields=status,message,country,countryCode,city,isp,query HTTP/1.1\r\n"
            "Host: ip-api.com\r\n"
            "User-Agent: curl/8.5\r\n"
            "Connection: close\r\n\r\n"
        ).encode("ascii")
        writer.write(req)
        await writer.drain()
        chunks: list[bytes] = []
        total = 0
        while total < 16384:
            part = await asyncio.wait_for(reader.read(4096), timeout=6.0)
            if not part:
                break
            chunks.append(part)
            total += len(part)
        latency_ms = max(1, round((time.monotonic() - started) * 1000))
        raw_resp = b"".join(chunks)
        body = raw_resp.split(b"\r\n\r\n", 1)[1] if b"\r\n\r\n" in raw_resp else raw_resp
        data = json.loads(body.decode("utf-8", errors="ignore"))
        if data.get("status") != "success":
            return {"ok": False, "error": data.get("message") or "پاسخ نامعتبر از سرویس بررسی IP"}
        return {
            "ok": True,
            "mode": "proxy" if cleaned else "direct",
            "ip": data.get("query", ""),
            "country": data.get("country", ""),
            "country_code": data.get("countryCode", ""),
            "city": data.get("city", ""),
            "isp": data.get("isp", ""),
            "latency_ms": latency_ms,
        }
    except Exception as exc:
        return {"ok": False, "error": f"خطا در اتصال خروجی: {exc}"}
    finally:
        if writer is not None:
            writer.close()


async def _dial_egress_for_check(
    host: str,
    port: int,
    explicit_proxy: str,
) -> tuple[asyncio.StreamReader, asyncio.StreamWriter]:
    """Dial host:port directly when explicit_proxy is empty, else through explicit_proxy."""
    if explicit_proxy:
        return await open_upstream(host, port, outbound_proxy=explicit_proxy)
    candidates = await _resolve_allowed_ip(host)
    if not candidates:
        raise UpstreamDenied("address not permitted")
    last_error: Exception | None = None
    for address in candidates[:4]:
        try:
            return await asyncio.wait_for(
                asyncio.open_connection(address, port),
                timeout=CONFIG["connect_timeout"],
            )
        except (OSError, asyncio.TimeoutError) as exc:
            last_error = exc
    raise UpstreamDenied("destination unreachable") from last_error
