"""duplex — the HTTP streaming transport.

Two modes share one engine:

  packet  the client POSTs numbered slices; they are re-ordered and written
          straight to the destination socket.
  stream  one long POST carries the uplink, one long GET carries the
          downlink; both run through an adaptive buffer that trades
          syscalls for throughput and backs off under real backpressure.

Data is never held for the sake of it: every byte is written as it arrives.
The only thing that adapts is *when* the coroutine waits.
"""

from __future__ import annotations

import asyncio
import random
import secrets
import time

from fastapi import HTTPException, Request
from fastapi.responses import JSONResponse, Response, StreamingResponse

from core import (
    CONFIG,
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
    note_error,
    open_upstream,
    register_session,
    release_session,
    schedule_save,
    stats,
)
from edge import MAX_INIT_HEADER_BYTES, header_complete_length, parse_header, relay_doh
from ratelimit import adaptive_read_size, throttle

MODES = ("packet", "stream", "auto")

READ_SIZE = 512 * 1024
QUEUE_MAX = 512
IDLE_TIMEOUT = 30.0
CONNECTED_IDLE_TIMEOUT = 180.0
REAP_INTERVAL = 10.0
MAX_HELD = 64

# ── Adaptive engine tuning ───────────────────────────────────────────────────
SOCKET_BUFFER = 2 * 1024 * 1024

FLOW_MIN = 256 * 1024
FLOW_MAX = 16 * 1024 * 1024
FLOW_START = 2 * 1024 * 1024
FLOW_FAST_MS = 2.0     # downstream kept up -> allow a deeper buffer
FLOW_SLOW_MS = 25.0    # real backpressure -> halve immediately

QUOTA_MIN = 32 * 1024
QUOTA_MAX = 1 * 1024 * 1024
QUOTA_START = 64 * 1024
QUOTA_INTERVAL = 0.2   # check at least this often even if the batch is small

PACKET_HIGH_WATER = 2 * 1024 * 1024

sessions: dict[str, dict] = {}
SESSION_LOCK = asyncio.Lock()

def _response_headers() -> dict[str, str]:
    """Build per-response headers with SSE content-type (disables CDN buffering) and padding."""
    return {
        "content-type": "text/event-stream",
        "cache-control": "no-store, no-cache, no-transform",
        "x-accel-buffering": "no",
        "x-content-type-options": "nosniff",
        "x-padding": secrets.token_urlsafe(random.randint(64, 320)),
    }


def _ok_packet_response(payload: dict) -> JSONResponse:
    return JSONResponse(
        payload,
        headers={
            "cache-control": "no-store",
            "x-padding": secrets.token_urlsafe(random.randint(32, 128)),
        },
    )


def _deny(status_code: int = 403, detail: str = "not authorized") -> HTTPException:
    if STEALTH.get("strict_probe_defense", True):
        return HTTPException(status_code=404, detail="not found")
    return HTTPException(status_code=status_code, detail=detail)


def _peer_ip(request: Request) -> str:
    forwarded = request.headers.get("x-forwarded-for")
    if forwarded:
        return forwarded.split(",")[0].strip()
    real = request.headers.get("x-real-ip")
    if real:
        return real.strip()
    return getattr(request.client, "host", None) or "unknown"


class _QuotaGate:
    """Batch budget accounting, with a batch size that follows the actual rate.

    A fast session gets large batches (fewer awaits); a slow one keeps small
    batches so an exhausted budget stops it promptly. Nothing is ever held
    back — only the moment of accounting adapts.
    """

    __slots__ = ("token", "pending", "last_check", "ok", "batch", "rate")

    def __init__(self, token: str):
        self.token = token
        self.pending = 0
        self.last_check = time.monotonic()
        self.ok = True
        self.batch = QUOTA_START
        self.rate = 0.0

    async def add(self, size: int) -> bool:
        if not self.ok:
            return False
        self.pending += size
        now = time.monotonic()
        elapsed = now - self.last_check
        if self.pending >= self.batch or elapsed >= QUOTA_INTERVAL:
            flushed, self.pending = self.pending, 0
            if elapsed > 0:
                instant = flushed / elapsed
                self.rate = instant if self.rate == 0 else 0.7 * self.rate + 0.3 * instant
                target = int(self.rate * QUOTA_INTERVAL)
                self.batch = max(QUOTA_MIN, min(QUOTA_MAX, target or QUOTA_MIN))
            self.last_check = now
            self.ok = await charge(self.token, flushed)
            return self.ok
        return True

    async def flush(self) -> bool:
        if self.pending:
            flushed, self.pending = self.pending, 0
            self.ok = self.ok and await charge(self.token, flushed)
        return self.ok


class _AdaptiveFlow:
    """Write-buffer ceiling that follows drain latency (AIMD).

    A drain that returns quickly means the link is keeping up, so the
    ceiling grows and the next drain happens later; a slow drain means
    backpressure is real, so the ceiling halves at once.
    """

    __slots__ = ("high_water",)

    def __init__(self):
        self.high_water = FLOW_START

    def should_drain(self, buffered: int) -> bool:
        return buffered > self.high_water

    async def drain(self, writer: asyncio.StreamWriter) -> None:
        started = time.monotonic()
        await writer.drain()
        elapsed_ms = (time.monotonic() - started) * 1000
        if elapsed_ms < FLOW_FAST_MS:
            self.high_water = min(FLOW_MAX, int(self.high_water * 1.5) + 65536)
        elif elapsed_ms > FLOW_SLOW_MS:
            self.high_water = max(FLOW_MIN, self.high_water // 2)


async def _authorize(token: str) -> dict:
    async with ENDPOINTS_LOCK:
        record = ENDPOINTS.get(token)
    if not is_allowed(record):
        note_error(f"duplex auth rejected: token={token[:8]}")
        raise _deny(403, "not authorized")
    return record


async def _open_session(token: str, mode: str, session_id: str, peer: str) -> dict:
    """Sessions are keyed by the id the client chose, created on first use."""
    async with SESSION_LOCK:
        existing = sessions.get(session_id)
        if existing is not None:
            existing["last_seen"] = time.time()
            return existing

        if not has_session_room(token):
            raise _deny(429, "busy")

        async with ENDPOINTS_LOCK:
            record = ENDPOINTS.get(token)
        if not ip_allowed(record, token, peer):
            raise _deny(403, "ip limit reached")

        conn_id = secrets.token_urlsafe(6)
        register_session(conn_id, token, peer, f"duplex-{mode}")
        session = {
            "token": token,
            "mode": mode,
            "writer": None,
            "down_task": None,
            "queue": asyncio.Queue(maxsize=QUEUE_MAX),
            "last_seen": time.time(),
            "conn_id": conn_id,
            "connected": False,
            "downlink_attached": False,
            "upstream_done": False,
            "closed": False,
            "held": {},
            "next_seq": 0,
            "gate": None,
            "flow": None,
            "doh_mode": False,
            "doh_buf": bytearray(),
            "doh_first": True,
        }
        sessions[session_id] = session
        log.debug("session %s open (%s)", session_id[:8], mode)
        return session


async def _close_session(session_id: str) -> None:
    async with SESSION_LOCK:
        session = sessions.pop(session_id, None)
    if session is None:
        return
    session["closed"] = True
    for key in ("down_task",):
        task = session.get(key)
        if task:
            task.cancel()
            try:
                await task
            except (asyncio.CancelledError, Exception):
                pass
    writer = session.get("writer")
    if writer is not None:
        try:
            writer.close()
            await writer.wait_closed()
        except Exception:
            pass
    release_session(session.get("conn_id", ""))
    queue = session.get("queue")
    if queue is not None:
        try:
            queue.put_nowait(None)
        except Exception:
            pass


async def _reap() -> None:
    while True:
        await asyncio.sleep(REAP_INTERVAL)
        now = time.time()
        unconn_cutoff = now - IDLE_TIMEOUT
        conn_cutoff = now - CONNECTED_IDLE_TIMEOUT
        async with SESSION_LOCK:
            stale = [
                sid for sid, s in sessions.items()
                if (not s.get("connected") and s["last_seen"] < unconn_cutoff)
                or (s.get("upstream_done") and not s.get("downlink_attached") and s["last_seen"] < unconn_cutoff)
                or (s.get("connected") and s["last_seen"] < conn_cutoff)
            ]
        for sid in stale:
            await _close_session(sid)


_reaper_running = False


def _ensure_reaper() -> None:
    global _reaper_running
    if not _reaper_running:
        asyncio.create_task(_reap())
        _reaper_running = True


async def _flush_doh_session(session: dict, token: str) -> None:
    """Resolve length-prefixed DNS wire packets buffered on a UDP:53 session."""
    dns_buf: bytearray = session["doh_buf"]
    queue: asyncio.Queue = session["queue"]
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
            break
        record = connections.get(session["conn_id"])
        if record is not None:
            record["bytes"] += len(answer)
        framed = len(answer).to_bytes(2, "big") + answer
        await queue.put(framed)


async def _open_stream(session_id: str, token: str, session: dict, first: bytes) -> None:
    """Dial the destination named by the first frame and start the downlink."""
    command, address, port, payload = parse_header(first, expected_token=token)
    if command == 2:
        if int(port) != 53 or not STEALTH.get("doh_enabled", True):
            raise UpstreamDenied("udp port not permitted")
        session["doh_mode"] = True
        session["connected"] = True
        if payload:
            session["doh_buf"].extend(payload)
            await _flush_doh_session(session, token)
        schedule_save()
        return
    if command != 1:
        raise ValueError(f"unsupported command: {command}")

    async with ENDPOINTS_LOCK:
        record = ENDPOINTS.get(token)
    reader, writer = await open_upstream(
        address,
        port,
        outbound_proxy=(record or {}).get("outbound_proxy"),
    )
    session["writer"] = writer
    session["connected"] = True
    session["down_task"] = asyncio.create_task(
        _pump(reader, session["queue"], token, session_id)
    )
    if payload:
        writer.write(payload)
        await writer.drain()
    schedule_save()


async def _pump(reader: asyncio.StreamReader, queue: asyncio.Queue, token: str, session_id: str) -> None:
    gate = _QuotaGate(token)
    try:
        while True:
            data = await reader.read(adaptive_read_size())
            if not data:
                break
            if not await gate.add(len(data)):
                break
            await throttle(token, len(data))
            async with SESSION_LOCK:
                session = sessions.get(session_id)
            if session is not None:
                session["last_seen"] = time.time()
                record = connections.get(session["conn_id"])
                if record is not None:
                    record["bytes"] += len(data)
            await queue.put(data)
    except asyncio.CancelledError:
        pass
    except Exception as exc:  # noqa: BLE001
        note_error(f"duplex pump: {exc}")
    finally:
        await gate.flush()
        async with SESSION_LOCK:
            session = sessions.get(session_id)
            if session is not None:
                session["upstream_done"] = True
                session["last_seen"] = time.time()
                writer = session.get("writer")
                session["writer"] = None
            else:
                writer = None
        if writer is not None:
            try:
                writer.close()
                await writer.wait_closed()
            except Exception:
                pass
        try:
            queue.put_nowait(None)
        except asyncio.QueueFull:
            pass


def _stream(session_id: str, session: dict):
    async def generate():
        try:
            # Flush HTTP 200 + SSE headers + 2-byte VLESS response header immediately.
            yield b"\x00\x00"
            queue: asyncio.Queue = session["queue"]
            while True:
                chunk = await queue.get()
                if chunk is None:
                    break
                session["last_seen"] = time.time()
                yield chunk
        finally:
            await _close_session(session_id)

    return generate()


# ── Downlink ────────────────────────────────────────────────────────────────
async def handle_downlink(token: str, mode: str, session_id: str, request: Request):
    _ensure_reaper()
    if mode not in MODES:
        raise HTTPException(status_code=404, detail="not found")
    await _authorize(token)
    session = await _open_session(token, mode, session_id, _peer_ip(request))
    if session.get("closed"):
        raise HTTPException(status_code=404, detail="session closed")
    session["downlink_attached"] = True
    session["last_seen"] = time.time()
    return StreamingResponse(_stream(session_id, session), headers=_response_headers())


# ── Packet uplink ───────────────────────────────────────────────────────────
async def handle_packet_upload(token: str, mode: str, session_id: str, seq: int, request: Request):
    _ensure_reaper()
    if mode not in ("packet", "stream", "auto"):
        raise HTTPException(status_code=404, detail="not found")
    await _authorize(token)
    session = await _open_session(token, mode, session_id, _peer_ip(request))
    if session.get("closed"):
        raise HTTPException(status_code=404, detail="session closed")

    session["last_seen"] = time.time()
    body = await request.body()
    if not body:
        return _ok_packet_response({"ok": True})
    if len(body) > CONFIG["max_upload_bytes"]:
        raise HTTPException(status_code=413, detail="slice too large")

    if not await charge(token, len(body)):
        await _close_session(session_id)
        raise _deny(403, "quota/disabled/unknown")
    await throttle(token, len(body))

    stats["total_requests"] += 1
    record = connections.get(session["conn_id"])
    if record is not None:
        record["bytes"] += len(body)

    try:
        if session.get("upstream_done"):
            return _ok_packet_response({"ok": True})

        if session["writer"] is None and not session.get("doh_mode"):
            # The first slice carries the header; later ones may arrive early,
            # so out-of-order slices wait in a bounded holding area.
            if seq != 0:
                if len(session["held"]) >= MAX_HELD:
                    raise _deny(429, "too many out-of-order slices")
                session["held"][seq] = body
                return _ok_packet_response({"ok": True, "buffered": True})
            await _open_stream(session_id, token, session, body)
            following = 1
            while following in session["held"]:
                chunk = session["held"].pop(following)
                if session.get("doh_mode"):
                    session["doh_buf"].extend(chunk)
                    await _flush_doh_session(session, token)
                else:
                    session["writer"].write(chunk)
                following += 1
            session["next_seq"] = following
            if session["writer"] is not None:
                await session["writer"].drain()
            return _ok_packet_response({"ok": True, "connected": True})

        if seq == session["next_seq"]:
            if session.get("doh_mode"):
                session["doh_buf"].extend(body)
                await _flush_doh_session(session, token)
            else:
                session["writer"].write(body)
            session["next_seq"] += 1
            while session["next_seq"] in session["held"]:
                chunk = session["held"].pop(session["next_seq"])
                if session.get("doh_mode"):
                    session["doh_buf"].extend(chunk)
                    await _flush_doh_session(session, token)
                else:
                    session["writer"].write(chunk)
                session["next_seq"] += 1
            if session["writer"] is not None:
                await session["writer"].drain()
        else:
            if len(session["held"]) >= MAX_HELD:
                raise _deny(429, "too many out-of-order slices")
            session["held"][seq] = body
    except UpstreamDenied as exc:
        note_error(f"duplex upstream denied: {exc}")
        await _close_session(session_id)
        raise HTTPException(status_code=404, detail="not found")
    except ValueError as exc:
        note_error(f"bad frame: {exc}")
        await _close_session(session_id)
        raise _deny(400, "bad frame") from exc
    except Exception as exc:  # noqa: BLE001
        note_error(f"duplex packet write: {exc}")
        await _close_session(session_id)
        raise _deny(502, "write failed") from exc

    return _ok_packet_response({"ok": True})


# ── Stream uplink ───────────────────────────────────────────────────────────
async def handle_stream_upload(token: str, mode: str, session_id: str, request: Request):
    _ensure_reaper()
    if mode not in ("stream", "auto"):
        raise HTTPException(status_code=404, detail="not found")
    await _authorize(token)
    session = await _open_session(token, mode, session_id, _peer_ip(request))
    if session.get("closed"):
        raise HTTPException(status_code=404, detail="session closed")

    gate = session.get("gate") or _QuotaGate(token)
    session["gate"] = gate
    flow = session.get("flow") or _AdaptiveFlow()
    session["flow"] = flow

    writer = session["writer"]
    record = connections.get(session["conn_id"])
    init_buf = bytearray()

    try:
        async for chunk in request.stream():
            if not chunk:
                continue
            session["last_seen"] = time.time()

            if not await gate.add(len(chunk)):
                raise _deny(403, "quota/disabled/unknown")
            await throttle(token, len(chunk))

            stats["total_requests"] += 1
            if record is not None:
                record["bytes"] += len(chunk)

            if writer is None and not session.get("doh_mode"):
                init_buf.extend(chunk)
                if len(init_buf) > MAX_INIT_HEADER_BYTES:
                    raise ValueError("header too large")
                if header_complete_length(init_buf) is None:
                    continue
                await _open_stream(session_id, token, session, bytes(init_buf))
                init_buf.clear()
                writer = session["writer"]
                record = connections.get(session["conn_id"])
                continue

            if session.get("doh_mode"):
                session["doh_buf"].extend(chunk)
                await _flush_doh_session(session, token)
                continue

            writer.write(chunk)
            if flow.should_drain(writer.transport.get_write_buffer_size()):
                await flow.drain(writer)

    except HTTPException:
        await gate.flush()
        await _close_session(session_id)
        raise
    except UpstreamDenied as exc:
        note_error(f"duplex stream denied: {exc}")
        await gate.flush()
        await _close_session(session_id)
        raise HTTPException(status_code=404, detail="not found")
    except ValueError as exc:
        note_error(f"bad frame: {exc}")
        await gate.flush()
        await _close_session(session_id)
        raise _deny(400, "bad frame") from exc
    except Exception as exc:  # noqa: BLE001
        note_error(str(exc))
        await gate.flush()
        await _close_session(session_id)
        raise _deny(502, "stream error") from exc

    await gate.flush()
    return {"ok": True}


# ── Stream-one / auto single-request mode ───────────────────────────────────
async def handle_stream_one(token: str, mode: str, request: Request):
    """Single-POST bidirectional stream for auto / stream-one transport mode."""
    if mode not in ("stream", "auto"):
        raise HTTPException(status_code=404, detail="not found")
    record_ep = await _authorize(token)
    if not has_session_room(token):
        raise _deny(429, "busy")
    peer = _peer_ip(request)
    if not ip_allowed(record_ep, token, peer):
        raise _deny(403, "ip limit reached")

    conn_id = secrets.token_urlsafe(6)
    register_session(conn_id, token, peer, f"duplex-{mode}")
    queue: asyncio.Queue = asyncio.Queue(maxsize=QUEUE_MAX)
    state: dict = {
        "writer": None,
        "down_task": None,
        "doh_mode": False,
        "doh_buf": bytearray(),
        "doh_first": True,
        "disconnected": False,
    }

    async def flush_doh() -> None:
        dns_buf: bytearray = state["doh_buf"]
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
                break
            conn = connections.get(conn_id)
            if conn is not None:
                conn["bytes"] += len(answer)
            framed = len(answer).to_bytes(2, "big") + answer
            await queue.put(framed)

    async def pump_down(reader: asyncio.StreamReader) -> None:
        down_gate = _QuotaGate(token)
        try:
            while True:
                data = await reader.read(adaptive_read_size())
                if not data:
                    break
                if not await down_gate.add(len(data)):
                    break
                await throttle(token, len(data))
                conn = connections.get(conn_id)
                if conn is not None:
                    conn["bytes"] += len(data)
                await queue.put(data)
        except asyncio.CancelledError:
            pass
        except Exception as exc:  # noqa: BLE001
            note_error(f"duplex stream-one down: {exc}")
        finally:
            await down_gate.flush()
            try:
                queue.put_nowait(None)
            except Exception:
                pass

    async def pump_up(receive) -> None:
        up_gate = _QuotaGate(token)
        flow = _AdaptiveFlow()
        init_buf = bytearray()
        try:
            while True:
                message = await receive()
                mtype = message.get("type")
                if mtype == "http.disconnect":
                    state["disconnected"] = True
                    break
                if mtype != "http.request":
                    continue
                chunk = message.get("body", b"")
                more_body = bool(message.get("more_body", False))
                if chunk:
                    if not await up_gate.add(len(chunk)):
                        break
                    await throttle(token, len(chunk))
                    stats["total_requests"] += 1
                    conn = connections.get(conn_id)
                    if conn is not None:
                        conn["bytes"] += len(chunk)
                    writer = state["writer"]
                    if writer is None and not state["doh_mode"]:
                        init_buf.extend(chunk)
                        if len(init_buf) > MAX_INIT_HEADER_BYTES:
                            raise ValueError("header too large")
                        if header_complete_length(init_buf) is not None:
                            command, address, port, payload = parse_header(bytes(init_buf), expected_token=token)
                            init_buf.clear()
                            if command == 2:
                                if int(port) != 53 or not STEALTH.get("doh_enabled", True):
                                    raise UpstreamDenied("udp port not permitted")
                                state["doh_mode"] = True
                                if payload:
                                    state["doh_buf"].extend(payload)
                                    await flush_doh()
                                schedule_save()
                            elif command != 1:
                                raise ValueError(f"unsupported command: {command}")
                            else:
                                reader, writer = await open_upstream(
                                    address,
                                    port,
                                    outbound_proxy=(record_ep or {}).get("outbound_proxy"),
                                )
                                state["writer"] = writer
                                state["down_task"] = asyncio.create_task(pump_down(reader))
                                if payload:
                                    writer.write(payload)
                                    await writer.drain()
                                schedule_save()
                    elif state["doh_mode"]:
                        state["doh_buf"].extend(chunk)
                        await flush_doh()
                    else:
                        writer.write(chunk)
                        if flow.should_drain(writer.transport.get_write_buffer_size()):
                            await flow.drain(writer)
                if not more_body:
                    break
        except (asyncio.CancelledError, UpstreamDenied, ValueError, Exception) as exc:
            if isinstance(exc, (UpstreamDenied, ValueError)):
                note_error(f"duplex stream-one up: {exc}")
        finally:
            await up_gate.flush()
            if state["writer"] is not None:
                try:
                    state["writer"].write_eof()
                except Exception:
                    pass
            if state["disconnected"] and state["down_task"] is not None:
                state["down_task"].cancel()
            if state["down_task"] is None or state["disconnected"]:
                try:
                    queue.put_nowait(None)
                except Exception:
                    pass

    class _DuplexStreamResponse(Response):
        async def __call__(self, scope, receive, send) -> None:
            start_headers = [(k, v) for k, v in self.raw_headers if k.lower() != b"content-length"]
            await send({"type": "http.response.start", "status": 200, "headers": start_headers})
            await send({"type": "http.response.body", "body": b"\x00\x00", "more_body": True})
            up_task = asyncio.create_task(pump_up(receive))

            async def send_down() -> None:
                while True:
                    chunk = await queue.get()
                    if chunk is None:
                        break
                    await send({"type": "http.response.body", "body": chunk, "more_body": True})

            send_task = asyncio.create_task(send_down())
            try:
                await send_task
            except (asyncio.CancelledError, Exception):
                pass
            finally:
                for task in (up_task, send_task, state.get("down_task")):
                    if task is not None and not task.done():
                        task.cancel()
                for task in (up_task, send_task, state.get("down_task")):
                    if task is not None:
                        try:
                            await task
                        except (asyncio.CancelledError, Exception):
                            pass
                writer = state.get("writer")
                if writer is not None:
                    try:
                        writer.close()
                        await writer.wait_closed()
                    except Exception:
                        pass
                try:
                    await send({"type": "http.response.body", "body": b"", "more_body": False})
                except Exception:
                    pass
                release_session(conn_id)

    return _DuplexStreamResponse(status_code=200, headers=_response_headers())
