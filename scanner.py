"""scanner — Clean IP candidate discovery and strict TLS/SNI origin verification.

Supports:
1. Community Clean IP feeds (with in-memory cache and Iranian ISP tags)
2. Randomized sampling across Cloudflare Anycast IPv4 CIDR ranges
3. Origin domain DNS resolution (`source="origin"`)
4. Custom IP / IP:port / CIDR parsing
5. Strict TLS + SNI + HTTP `/healthz` verification and actionable route diagnosis
"""

from __future__ import annotations

import asyncio
import ipaddress
import random
import socket
import ssl
import time

import httpx

DEFAULT_CIDRS: tuple[str, ...] = (
    "104.16.0.0/13",
    "104.24.0.0/14",
    "172.64.0.0/13",
    "162.159.0.0/16",
    "188.114.96.0/20",
    "141.101.64.0/18",
)

COMMUNITY_FEEDS: tuple[str, ...] = (
    "https://raw.githubusercontent.com/vfarid/cf-clean-ips/main/list.txt",
)

_FEED_TTL = 600.0
_feed_cache: dict[str, tuple[float, list[dict]]] = {}


def _is_valid_public_ipv4(raw: str) -> str | None:
    try:
        addr = ipaddress.IPv4Address(raw.strip())
    except ipaddress.AddressValueError:
        return None
    if (
        addr.is_private
        or addr.is_loopback
        or addr.is_multicast
        or addr.is_reserved
        or addr.is_link_local
        or addr.is_unspecified
    ):
        return None
    return str(addr)


def _sample_cidr(cidr_text: str, limit: int) -> list[str]:
    try:
        net = ipaddress.IPv4Network(cidr_text.strip(), strict=False)
    except (ipaddress.AddressValueError, ipaddress.NetmaskValueError):
        return []
    if net.is_private or net.is_loopback or net.is_multicast or net.is_reserved:
        return []
    total = net.num_addresses
    if total <= 2:
        ip_str = _is_valid_public_ipv4(str(net.network_address))
        return [ip_str] if ip_str else []

    start = int(net.network_address) + 1
    end = int(net.broadcast_address) - 1
    span = end - start + 1
    take = min(limit, span)
    picked: list[str] = []
    seen: set[int] = set()
    attempts = 0
    while len(picked) < take and attempts < take * 4:
        attempts += 1
        val = random.randint(start, end)
        if val in seen:
            continue
        seen.add(val)
        ip_str = _is_valid_public_ipv4(str(ipaddress.IPv4Address(val)))
        if ip_str:
            picked.append(ip_str)
    return picked


def parse_ip_or_cidr_lines(raw_text: str, max_ips: int = 100) -> list[dict]:
    """Parse plain IPs, `IP:port`, `IP operator`, or CIDRs into candidate dicts."""
    max_ips = max(1, min(100, int(max_ips)))
    results: list[dict] = []
    seen: set[str] = set()

    for line in (raw_text or "").splitlines():
        cleaned = line.split("#", 1)[0].strip().lstrip("-•* \t")
        if not cleaned:
            continue
        parts = cleaned.replace(",", " ").split()
        head = parts[0]
        operator = parts[1].upper()[:16] if len(parts) > 1 else ""

        if "/" in head:
            for ip in _sample_cidr(head, max(1, min(16, max_ips - len(results)))):
                if ip not in seen:
                    seen.add(ip)
                    results.append({"ip": ip, "operator": operator, "source": "cidr"})
                if len(results) >= max_ips:
                    return results
            continue

        host_part = head.split(":", 1)[0]
        ip = _is_valid_public_ipv4(host_part)
        if ip and ip not in seen:
            seen.add(ip)
            results.append({"ip": ip, "operator": operator, "source": "list"})
        if len(results) >= max_ips:
            return results

    return results


def sample_default_cidrs(count: int = 30) -> list[dict]:
    """Sample unique public IPs evenly across Cloudflare Anycast IPv4 ranges."""
    count = max(1, min(100, int(count)))
    per_cidr = max(2, (count // len(DEFAULT_CIDRS)) + 2)
    pool: list[str] = []
    seen: set[str] = set()
    cidrs = list(DEFAULT_CIDRS)
    random.shuffle(cidrs)
    for cidr in cidrs:
        for ip in _sample_cidr(cidr, per_cidr):
            if ip not in seen:
                seen.add(ip)
                pool.append(ip)
    random.shuffle(pool)
    return [{"ip": ip, "operator": "CF", "source": "cidr"} for ip in pool[:count]]


async def resolve_origin_ips(origin_host: str, limit: int = 20) -> list[dict]:
    """Resolve the current server domain to its edge IPv4 addresses."""
    host = (origin_host or "").strip()
    if not host or host in ("localhost", "testserver"):
        return []
    try:
        infos = await asyncio.to_thread(socket.getaddrinfo, host, None, socket.AF_INET, socket.SOCK_STREAM)
    except OSError:
        return []
    out: list[dict] = []
    seen: set[str] = set()
    for info in infos:
        ip = _is_valid_public_ipv4(info[4][0])
        if ip and ip not in seen:
            seen.add(ip)
            out.append({"ip": ip, "operator": "ORIGIN", "source": "origin"})
        if len(out) >= limit:
            break
    return out


async def _fetch_community_feed() -> list[dict]:
    now = time.monotonic()
    cached = _feed_cache.get("community")
    if cached and (now - cached[0]) < _FEED_TTL:
        return list(cached[1])

    parsed: list[dict] = []
    for url in COMMUNITY_FEEDS:
        try:
            async with httpx.AsyncClient(follow_redirects=True, timeout=6.0) as client:
                resp = await client.get(url, headers={"User-Agent": "Mozilla/5.0"})
            if resp.status_code == 200 and resp.text:
                items = parse_ip_or_cidr_lines(resp.text, max_ips=100)
                for item in items:
                    item["source"] = "community"
                if items:
                    parsed = items
                    break
        except Exception:
            continue

    if parsed:
        _feed_cache["community"] = (now, parsed)
    return list(parsed)


async def get_candidates(
    source: str = "community",
    operator: str = "ALL",
    count: int = 30,
    custom_text: str = "",
    origin_host: str = "",
) -> list[dict]:
    """Return up to 100 clean IP candidates from community, CIDR, origin, or custom input."""
    src = (source or "community").strip().lower()
    op = (operator or "ALL").strip().upper()
    count = max(1, min(100, int(count or 30)))

    if src == "custom":
        return parse_ip_or_cidr_lines(custom_text, max_ips=count)

    if src == "origin":
        items = await resolve_origin_ips(origin_host, limit=count)
        if items:
            return items

    if src == "community":
        items = await _fetch_community_feed()
        if items:
            if op and op != "ALL":
                filtered = [x for x in items if op in x.get("operator", "").upper()]
                if filtered:
                    items = filtered
            random.shuffle(items)
            return items[:count]

    return sample_default_cidrs(count=count)


def _ssl_context(verify_tls: bool = True) -> ssl.SSLContext:
    ctx = ssl.create_default_context()
    if verify_tls:
        ctx.check_hostname = True
        ctx.verify_mode = ssl.CERT_REQUIRED
    else:
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
    return ctx


def _classify_error(exc: Exception) -> str:
    if isinstance(exc, ssl.SSLCertVerificationError):
        return "cert_mismatch"
    if isinstance(exc, ssl.SSLError):
        return "tls_error"
    if isinstance(exc, (asyncio.TimeoutError, TimeoutError)):
        return "timeout"
    if isinstance(exc, OSError):
        return "conn_refused"
    return type(exc).__name__


async def test_single_ip(
    ip: str,
    *,
    host: str,
    sni: str,
    port: int = 443,
    timeout_s: float = 2.5,
    operator: str = "",
    source: str = "",
    verify_tls: bool = True,
) -> dict:
    """Open TCP+TLS(SNI) to candidate IP and probe GET /healthz with Host header."""
    started = time.monotonic()
    writer: asyncio.StreamWriter | None = None
    try:
        ctx = _ssl_context(verify_tls=verify_tls)
        reader, writer = await asyncio.wait_for(
            asyncio.open_connection(ip, int(port), ssl=ctx, server_hostname=sni),
            timeout=timeout_s,
        )
        req = (
            f"GET /healthz HTTP/1.1\r\n"
            f"Host: {host}\r\n"
            f"User-Agent: Mozilla/5.0\r\n"
            f"Accept: application/json\r\n"
            f"Connection: close\r\n\r\n"
        ).encode("ascii", errors="ignore")
        writer.write(req)
        await asyncio.wait_for(writer.drain(), timeout=timeout_s)
        raw = await asyncio.wait_for(reader.read(1024), timeout=timeout_s)
        latency_ms = max(1, int((time.monotonic() - started) * 1000))

        status = 0
        first_line = raw.split(b"\r\n", 1)[0].decode("ascii", errors="ignore")
        parts = first_line.split(" ", 2)
        if len(parts) >= 2 and parts[1].isdigit():
            status = int(parts[1])

        verified_origin = status == 200 and b'"status"' in raw
        return {
            "ip": ip,
            "ok": status > 0,
            "verified_origin": verified_origin,
            "latency_ms": latency_ms,
            "status": status,
            "operator": operator,
            "source": source,
            "error": "" if verified_origin else (f"http_{status}" if status else "empty_response"),
        }
    except Exception as exc:  # noqa: BLE001
        return {
            "ip": ip,
            "ok": False,
            "verified_origin": False,
            "latency_ms": None,
            "status": 0,
            "operator": operator,
            "source": source,
            "error": _classify_error(exc),
        }
    finally:
        if writer is not None:
            try:
                writer.close()
                await writer.wait_closed()
            except Exception:
                pass


def _build_diagnosis(address: str, host: str, sni: str, res: dict) -> str:
    if res["verified_origin"]:
        return (
            f"مسیر کاملاً سالم است و گواهی TLS برای SNI={sni} تایید شد "
            f"(پاسخ سرور در {res['latency_ms']} ms)."
        )

    err = res.get("error") or ""
    host_lower = (host or "").lower()
    sni_lower = (sni or "").lower()
    is_railway = host_lower.endswith(".up.railway.app") or sni_lower.endswith(".up.railway.app")

    if err == "cert_mismatch":
        if is_railway:
            return (
                "خطای تطبیق گواهی TLS (cert_mismatch): دامنه‌ی *.up.railway.app روی کلودفلر میزبانی نمی‌شود! "
                "اگر IP تمیز کلودفلر (مثل 104.x یا 172.64.x) بگذارید، کلودفلر گواهی Railway را ندارد و اتصال قطع می‌شود. "
                "راه‌حل: دامنه شخصی روی Cloudflare (ابر نارنجی) یا از «پل Cloudflare Worker» استفاده کنید، یا IP تمیز و SNI سفارشی را خالی بگذارید."
            )
        return (
            f"خطای تطبیق گواهی TLS (cert_mismatch): گواهی ارائه‌شده توسط {address} با SNI={sni} هم‌خوانی ندارد. "
            "مقدار SNI باید دقیقاً همان دامنه‌ی متصل به این IP/CDN باشد."
        )

    if err == "tls_error":
        return (
            f"خطای دست‌دهی TLS روی {address} با SNI={sni}: لبه مقصد درخواست TLS را رد کرد "
            "(احتمالاً این IP متعلق به CDN دامنه شما نیست)."
        )

    if err in ("timeout", "conn_refused"):
        return f"اتصال به {address} روی پورت مورد نظر برقرار نشد ({err}). IP یا شبکه مقصد در دسترس نیست."

    status = res.get("status") or 0
    if status:
        if is_railway:
            return (
                f"سرور لبه کد HTTP {status} برگرداند ولی به سرور شما نرسید! "
                "دامنه‌ی *.up.railway.app مستقیماً از پشت IP کلودفلر روت نمی‌شود؛ برای استفاده از IP تمیز، "
                "یک دامنه شخصی روی Cloudflare یا یک Cloudflare Worker بسازید و Host/SNI را روی آن بگذارید."
            )
        return (
            f"گواهی TLS تایید شد اما لبه کد HTTP {status} برگرداند (مسیر /healthz این سرور دیده نشد). "
            f"بررسی کنید رکورد DNS دامنه‌ی Host={host} روی Cloudflare به سرور شما متصل و Proxy (ابر نارنجی) روشن باشد."
        )

    return "مسیر تایید نشد؛ ترکیب آدرس ورودی، Host و SNI را بررسی کنید."


async def verify_route(
    address: str,
    host: str,
    sni: str,
    port: int = 443,
    timeout_s: float = 3.5,
) -> dict:
    """Strictly verify whether `address` + `sni` + `host` reaches this server's /healthz."""
    target_addr = (address or "").strip() or (host or "").strip()
    target_host = (host or "").strip() or target_addr
    target_sni = (sni or "").strip() or target_host

    resolved_ip = target_addr
    try:
        ipaddress.ip_address(target_addr)
    except ValueError:
        try:
            infos = await asyncio.to_thread(
                socket.getaddrinfo, target_addr, None, socket.AF_INET, socket.SOCK_STREAM
            )
            if infos:
                resolved_ip = infos[0][4][0]
        except OSError:
            return {
                "ok": False,
                "verified_origin": False,
                "latency_ms": None,
                "status": 0,
                "error": "dns_failed",
                "address": target_addr,
                "host": target_host,
                "sni": target_sni,
                "diagnosis": f"نام دامنه/آدرس «{target_addr}» به IP تبدیل نشد (DNS Failed).",
            }

    res = await test_single_ip(
        resolved_ip,
        host=target_host,
        sni=target_sni,
        port=port,
        timeout_s=timeout_s,
        verify_tls=True,
    )
    res["address"] = target_addr
    res["resolved_ip"] = resolved_ip
    res["host"] = target_host
    res["sni"] = target_sni
    res["diagnosis"] = _build_diagnosis(target_addr, target_host, target_sni, res)
    return res


async def scan_ips(
    candidates: list[dict],
    *,
    host: str,
    sni: str,
    port: int = 443,
    timeout_s: float = 2.5,
    concurrency: int = 16,
) -> list[dict]:
    """Concurrently verify a batch of candidate IPs and sort by health and latency."""
    sem = asyncio.Semaphore(max(1, min(32, int(concurrency))))

    async def _worker(item: dict) -> dict:
        async with sem:
            return await test_single_ip(
                item["ip"],
                host=host,
                sni=sni,
                port=port,
                timeout_s=timeout_s,
                operator=item.get("operator", ""),
                source=item.get("source", ""),
                verify_tls=True,
            )

    results = await asyncio.gather(*(_worker(c) for c in candidates))
    results.sort(
        key=lambda r: (
            not r["verified_origin"],
            not r["ok"],
            r["latency_ms"] if r["latency_ms"] is not None else 99999,
        )
    )
    return list(results)
