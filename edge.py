"""edge — the WebSocket stream transport.

One accepted upgrade carries one stream: the initial frame names the
destination, and subsequent frames flow bidirectionally.
"""

from __future__ import annotations

import asyncio
import base64
import hmac
import secrets
import uuid

import httpx
from fastapi import WebSocket, WebSocketDisconnect

from core import (
    ENDPOINTS,
    ENDPOINTS_LOCK,
    STEALTH,
    UpstreamDenied,
    charge,
    connections,
    has_session_room,
    ip_allowed,
    is_allowed,
    log,
    note_activity,
    note_error,
    open_upstream,
    register_session,
    release_session,
    schedule_save,
    stats,
)
from ratelimit import adaptive_read_size, throttle

BUFFER = 256 * 1024
HANDSHAKE_TIMEOUT = 15.0
MAX_INIT_HEADER_BYTES = 16 * 1024
_DOH_ENDPOINTS = (
    "https://1.1.1.1/dns-query",
    "https://dns.google/dns-query",
)


def _peer_ip(websocket: WebSocket) -> str:
    forwarded = websocket.headers.get("x-forwarded-for")
    if forwarded:
        return forwarded.split(",")[0].strip()
    real = websocket.headers.get("x-real-ip")
    if real:
        return real.strip()
    return getattr(websocket.client, "host", None) or "unknown"


def header_complete_length(buf: bytes) -> int | None:
    """Return total byte length of the binary header, or None if more bytes are needed."""
    n = len(buf)
    if n < 1:
        return None
    if buf[0] != 0:
        raise ValueError("unsupported frame version")
    if n < 18:
        return None
    extra = buf[17]
    pos = 18 + extra
    if n < pos + 4:
        return None
    kind = buf[pos + 3]
    if kind == 1:
        need = pos + 8
    elif kind == 2:
        if n < pos + 5:
            return None
        need = pos + 5 + buf[pos + 4]
    elif kind == 3:
        need = pos + 20
    else:
        raise ValueError(f"bad address kind: {kind}")
    return need if n >= need else None


def parse_header(chunk: bytes, expected_token: str | None = None) -> tuple[int, str, int, bytes]:
    """Split the first frame into (command, destination, port, payload)."""
    if len(chunk) < 22:
        raise ValueError("short header")
    if chunk[0] != 0:
        raise ValueError("unsupported frame version")
    frame_uuid = str(uuid.UUID(bytes=chunk[1:17])).lower()
    if expected_token and STEALTH.get("strict_probe_defense", True):
        if not hmac.compare_digest(frame_uuid, expected_token.strip().lower()):
            raise ValueError("credential mismatch")

    pos = 17          # version (1) + account id (16)
    extra = chunk[pos]
    pos += 1 + extra  # extension block
    if pos + 4 > len(chunk):
        raise ValueError("truncated header")
    command = chunk[pos]
    pos += 1
    port = int.from_bytes(chunk[pos:pos + 2], "big")
    pos += 2
    kind = chunk[pos]
    pos += 1

    if kind == 1:
        if pos + 4 > len(chunk):
            raise ValueError("truncated ipv4")
        address = ".".join(str(octet) for octet in chunk[pos:pos + 4])
        pos += 4
    elif kind == 2:
        if pos + 1 > len(chunk):
            raise ValueError("truncated domain length")
        length = chunk[pos]
        pos += 1
        if pos + length > len(chunk):
            raise ValueError("truncated domain")
        address = chunk[pos:pos + length].decode("utf-8", errors="ignore")
        pos += length
    elif kind == 3:
        if pos + 16 > len(chunk):
            raise ValueError("truncated ipv6")
        raw = chunk[pos:pos + 16]
        pos += 16
        address = ":".join(f"{raw[i]:02x}{raw[i + 1]:02x}" for i in range(0, 16, 2))
    else:
        raise ValueError(f"bad address kind: {kind}")

    return command, address, port, chunk[pos:]


def _extract_early_data(websocket: WebSocket, expected_token: str | None = None) -> bytes | None:
    """Decode and validate optional 0-RTT early data from Sec-WebSocket-Protocol."""
    raw = (websocket.headers.get("sec-websocket-protocol") or "").strip()
    if not raw:
        return None
    for candidate in raw.split(","):
        token = candidate.strip()
        if not token:
            continue
        normalized = token.replace("-", "+").replace("_", "/")
        pad = (-len(normalized)) % 4
        if pad:
            normalized += "=" * pad
        try:
            decoded = base64.b64decode(normalized, validate=True)
        except Exception:
            continue
        try:
            if header_complete_length(decoded) is None:
                continue
            if expected_token and STEALTH.get("strict_probe_defense", True):
                frame_uuid = str(uuid.UUID(bytes=decoded[1:17])).lower()
                if not hmac.compare_digest(frame_uuid, expected_token.strip().lower()):
                    continue
            return decoded
        except Exception:
            continue
    return None


async def relay_doh(dns_query: bytes) -> bytes | None:
    """Resolve a raw DNS wire query over HTTPS (DoH) on port 443."""
    if not dns_query or len(dns_query) > 4096:
        return None
    async with httpx.AsyncClient(timeout=4.0) as client:
        for url in _DOH_ENDPOINTS:
            try:
                resp = await client.post(
                    url,
                    content=dns_query,
                    headers={
                        "Content-Type": "application/dns-message",
                        "Accept": "application/dns-message",
                    },
                )
                if resp.status_code == 200 and resp.content:
                    return resp.content
            except Exception:
                continue
    return None


async def _uplink(websocket: WebSocket, writer: asyncio.StreamWriter, conn_id: str, token: str) -> None:
    """Client frames -> destination socket."""
    try:
        while True:
            message = await websocket.receive()
            if message["type"] == "websocket.disconnect":
                break
            data = message.get("bytes") or (message.get("text") or "").encode()
            if not data:
                continue
            if not await charge(token, len(data)):
                await websocket.close(code=1000)
                break
            await throttle(token, len(data))
            stats["total_requests"] += 1
            record = connections.get(conn_id)
            if record is not None:
                record["bytes"] += len(data)
            writer.write(data)
            if writer.transport.get_write_buffer_size() > BUFFER:
                await writer.drain()
    except (WebSocketDisconnect, asyncio.CancelledError, RuntimeError):
        pass
    except Exception as exc:  # noqa: BLE001 - a broken peer must not kill the task group
        log.debug("uplink stopped: %s", exc)
    finally:
        try:
            writer.write_eof()
        except Exception:
            pass


async def _downlink(websocket: WebSocket, reader: asyncio.StreamReader, conn_id: str, token: str) -> None:
    """Destination socket -> client frames."""
    first = True
    try:
        while True:
            data = await reader.read(adaptive_read_size())
            if not data:
                break
            if not await charge(token, len(data)):
                await websocket.close(code=1000)
                break
            await throttle(token, len(data))
            record = connections.get(conn_id)
            if record is not None:
                record["bytes"] += len(data)
            # The protocol wants a two-byte response header ahead of the body.
            payload = (b"\x00\x00" + data) if first else data
            first = False
            await websocket.send_bytes(payload)
    except (asyncio.CancelledError, RuntimeError):
        pass
    except Exception as exc:  # noqa: BLE001
        log.debug("downlink stopped: %s", exc)


def _record_bytes(conn_id: str, size: int) -> None:
    record = connections.get(conn_id)
    if record is not None:
        record["bytes"] += size


async def realtime_tunnel(websocket: WebSocket, token: str) -> None:
    async with ENDPOINTS_LOCK:
        record = ENDPOINTS.get(token)

    if not is_allowed(record):
        await _safe_close(websocket, 1008)
        return

    if not has_session_room(token):
        await _safe_close(websocket, 1013)
        return

    peer = _peer_ip(websocket)
    if not ip_allowed(record, token, peer):
        note_activity("connection", f"اتصال {peer} رد شد (محدودیت تعداد آی‌پی)", "warn")
        await _safe_close(websocket, 1013)
        return

    await websocket.accept()

    conn_id = secrets.token_urlsafe(6)
    register_session(conn_id, token, peer, "edge-ws")
    schedule_save()

    writer: asyncio.StreamWriter | None = None
    try:
        first_frame = _extract_early_data(websocket, expected_token=token)
        if not first_frame:
            buf = bytearray()
            while True:
                message = await asyncio.wait_for(websocket.receive(), timeout=HANDSHAKE_TIMEOUT)
                if message["type"] == "websocket.disconnect":
                    return
                part = message.get("bytes") or (message.get("text") or "").encode()
                if not part:
                    continue
                buf.extend(part)
                if len(buf) > MAX_INIT_HEADER_BYTES:
                    raise ValueError("header too large")
                if header_complete_length(buf) is not None:
                    break
            first_frame = bytes(buf)
        if not first_frame:
            return

        command, address, port, payload = parse_header(first_frame, expected_token=token)

        if not await charge(token, len(first_frame)):
            await websocket.close(code=1000)
            return

        stats["total_requests"] += 1
        _record_bytes(conn_id, len(first_frame))

        if command == 2:
            if int(port) != 53 or not STEALTH.get("doh_enabled", True):
                raise UpstreamDenied("udp port not permitted")
            await _handle_dns_ws(websocket, payload, conn_id, token)
            schedule_save()
            return
        if command != 1:
            raise ValueError(f"unsupported command: {command}")

        reader, writer = await open_upstream(
            address,
            port,
            outbound_proxy=(record or {}).get("outbound_proxy"),
        )
        if payload:
            writer.write(payload)
            await writer.drain()

        tasks = {
            asyncio.create_task(_uplink(websocket, writer, conn_id, token)),
            asyncio.create_task(_downlink(websocket, reader, conn_id, token)),
        }
        _done, pending = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
        for task in pending:
            task.cancel()
            try:
                await task
            except (asyncio.CancelledError, Exception):
                pass
        schedule_save()

    except (WebSocketDisconnect, asyncio.CancelledError):
        pass
    except UpstreamDenied as exc:
        note_error(f"destination refused: {exc}")
        await _safe_close(websocket, 1011)
    except asyncio.TimeoutError:
        note_error("handshake timeout")
        await _safe_close(websocket, 1000)
    except ValueError as exc:
        note_error(f"bad frame: {exc}")
        await _safe_close(websocket, 1000)
    except Exception as exc:  # noqa: BLE001
        note_error(str(exc))
        log.debug("stream error: %s", exc)
        await _safe_close(websocket, 1011)
    finally:
        if writer is not None:
            try:
                writer.close()
                await writer.wait_closed()
            except Exception:
                pass
        release_session(conn_id)


async def _handle_dns_ws(
    websocket: WebSocket,
    initial_payload: bytes,
    conn_id: str,
    token: str,
) -> None:
    """Relay UDP:53 DNS queries over DoH on port 443."""
    dns_buf = bytearray(initial_payload)
    first = True

    async def _flush_packets() -> bool:
        nonlocal first
        while len(dns_buf) >= 2:
            pkt_len = int.from_bytes(dns_buf[:2], "big")
            if pkt_len == 0:
                del dns_buf[:2]
                continue
            if len(dns_buf) < 2 + pkt_len:
                break
            query = bytes(dns_buf[2:2 + pkt_len])
            del dns_buf[:2 + pkt_len]
            answer = await relay_doh(query)
            if not answer:
                continue
            if not await charge(token, len(answer)):
                return False
            _record_bytes(conn_id, len(answer))
            framed = len(answer).to_bytes(2, "big") + answer
            out = (b"\x00\x00" + framed) if first else framed
            first = False
            await websocket.send_bytes(out)
        return True

    if not await _flush_packets():
        return
    try:
        while True:
            message = await asyncio.wait_for(websocket.receive(), timeout=HANDSHAKE_TIMEOUT)
            if message["type"] == "websocket.disconnect":
                break
            data = message.get("bytes") or (message.get("text") or "").encode()
            if not data:
                continue
            if not await charge(token, len(data)):
                break
            _record_bytes(conn_id, len(data))
            dns_buf.extend(data)
            if not await _flush_packets():
                break
    except (WebSocketDisconnect, asyncio.TimeoutError, asyncio.CancelledError, RuntimeError):
        pass


async def _safe_close(websocket: WebSocket, code: int) -> None:
    try:
        await websocket.close(code=code)
    except (RuntimeError, WebSocketDisconnect):
        pass
