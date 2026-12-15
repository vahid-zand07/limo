"""ratelimit — per-channel and container-wide bandwidth shaping (token bucket).

A per-channel bucket exists only for a channel that has an explicit cap, while
the optional container-wide bucket keeps aggregate throughput within natural
web-application limits.
"""

from __future__ import annotations

import asyncio
import random
import time

from core import ENDPOINTS, STEALTH

_buckets: dict[str, "_Bucket"] = {}
_global_bucket: "_Bucket | None" = None

MIN_RATE = 1024          # 1 KB/s floor, keeps the arithmetic sane
MIN_BURST = 16 * 1024    # enough headroom that small chunks never queue


class _Bucket:
    __slots__ = ("rate", "capacity", "tokens", "updated")

    def __init__(self, rate: float):
        self.rate = max(rate, MIN_RATE)
        self.capacity = max(self.rate, MIN_BURST)
        self.tokens = self.capacity
        self.updated = time.monotonic()

    def _refill(self) -> None:
        now = time.monotonic()
        elapsed = now - self.updated
        if elapsed > 0:
            self.updated = now
            self.tokens = min(self.capacity, self.tokens + elapsed * self.rate)

    async def take(self, size: int) -> None:
        """Wait (asynchronously) until `size` tokens are available."""
        while True:
            self._refill()
            if self.tokens >= size:
                self.tokens -= size
                return
            deficit = size - self.tokens
            await asyncio.sleep(min(max(deficit / self.rate, 0.004), 0.5))


def _bucket_for(token: str, rate: int) -> _Bucket:
    bucket = _buckets.get(token)
    if bucket is None or bucket.rate != max(rate, MIN_RATE):
        bucket = _Bucket(rate)
        _buckets[token] = bucket
    return bucket


def _global_bucket_for(rate_bytes: int) -> _Bucket:
    global _global_bucket
    if _global_bucket is None or _global_bucket.rate != max(rate_bytes, MIN_RATE):
        _global_bucket = _Bucket(rate_bytes)
    return _global_bucket


async def throttle(token: str, size: int) -> None:
    """Block just long enough to stay under channel and global soft ceilings."""
    if size <= 0:
        return
    record = ENDPOINTS.get(token)
    rate = int((record or {}).get("rate_limit_bytes", 0) or 0)
    if rate > 0:
        await _bucket_for(token, rate).take(size)

    if STEALTH.get("paas_safe_mode", True):
        mbps = int(STEALTH.get("global_rate_limit_mbps", 0) or 0)
        if mbps > 0:
            global_bytes = mbps * 1024 * 1024 // 8
            await _global_bucket_for(global_bytes).take(size)


def adaptive_read_size(base_min: int = 16384, base_max: int = 65536) -> int:
    """Return a randomized read size when traffic shaping is active."""
    if STEALTH.get("traffic_shaping", True):
        return random.randint(base_min, base_max)
    return 256 * 1024


def reset_bucket(token: str) -> None:
    """Drop the bucket after a cap change or a deletion."""
    _buckets.pop(token, None)
