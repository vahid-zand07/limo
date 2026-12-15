"""decoy — neutral multi-route camouflage site and live reverse-proxy decoy.

Serves a cohesive multi-page developer documentation site (HTML, stylesheet,
and sitemap) for unauthenticated visitors and probes, or transparently proxies
and caches a configured upstream decoy site.
"""

from __future__ import annotations

import hashlib
import time
from urllib.parse import urlparse

import httpx
from fastapi import Request
from fastapi.responses import HTMLResponse, Response

_CACHE_TTL = 300.0
_CACHE_MAX = 64
_decoy_cache: dict[tuple[str, str], tuple[float, int, str, bytes]] = {}

_STRIP_HEADERS = frozenset({
    "content-encoding",
    "transfer-encoding",
    "content-length",
    "set-cookie",
    "strict-transport-security",
    "content-security-policy",
    "connection",
    "keep-alive",
    "te",
    "trailers",
    "upgrade",
})

_CHROME_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.0.0 Safari/537.36"
)

_STYLE_CSS = """\
:root {
  --bg: #f8fafc;
  --card: #ffffff;
  --ink: #0f172a;
  --muted: #475569;
  --line: #e2e8f0;
  --accent: #2563eb;
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #0b1120;
    --card: #111827;
    --ink: #f1f5f9;
    --muted: #94a3b8;
    --line: #1e293b;
    --accent: #60a5fa;
  }
}
* { box-sizing: border-box; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  line-height: 1.65;
}
a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }
.wrap { max-width: 860px; margin: 0 auto; padding: 36px 20px 64px; }
nav.top {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
  padding-bottom: 18px;
  border-bottom: 1px solid var(--line);
  margin-bottom: 28px;
}
.brand { font-weight: 700; font-size: 17px; color: var(--ink); }
.links { display: flex; gap: 16px; font-size: 13.5px; color: var(--muted); }
.links a { color: var(--muted); }
.links a:hover { color: var(--ink); }
h1 { margin: 0 0 10px; font-size: 28px; font-weight: 700; letter-spacing: -0.02em; }
h2 { margin: 26px 0 8px; font-size: 18px; font-weight: 600; }
.lead { margin: 0; color: var(--muted); font-size: 15px; }
.grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 16px; margin-top: 24px; }
.card {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 10px;
  padding: 18px 20px;
}
.card h3 { margin: 0 0 8px; font-size: 15px; font-weight: 600; color: var(--accent); }
.card p { margin: 0; font-size: 13.5px; color: var(--muted); }
pre {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 8px;
  padding: 14px 16px;
  overflow-x: auto;
  font-size: 13px;
  margin-top: 20px;
}
footer {
  margin-top: 44px;
  padding-top: 20px;
  border-top: 1px solid var(--line);
  font-size: 12.5px;
  color: var(--muted);
  display: flex;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px;
}
"""


def _page_shell(title: str, body_html: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} — Edge Notes</title>
<link rel="stylesheet" href="/assets/style.css">
</head>
<body>
  <div class="wrap">
    <nav class="top">
      <a class="brand" href="/">Edge Notes</a>
      <div class="links">
        <a href="/docs">Documentation</a>
        <a href="/guides/caching">Caching</a>
        <a href="/guides/streams">Streams</a>
        <a href="/changelog">Changelog</a>
      </div>
    </nav>
    {body_html}
    <footer>
      <span>Static reference build &middot; Edge Notes</span>
      <span><a href="/sitemap.xml">Sitemap</a> &middot; <a href="/healthz">Status</a></span>
    </footer>
  </div>
</body>
</html>
"""


_STATIC_PAGES: dict[str, tuple[str, str]] = {
    "/": (
        "text/html; charset=utf-8",
        _page_shell(
            "Home",
            """<header>
      <h1>Edge Notes</h1>
      <p class="lead">Compact engineering notes for event-driven web workers, HTTP caching, and streaming pipelines.</p>
    </header>
    <div class="grid">
      <div class="card">
        <h3><a href="/guides/caching">Cache Control</a></h3>
        <p>Use immutable static assets with content-hashed filenames and short TTLs on dynamic fragments.</p>
      </div>
      <div class="card">
        <h3><a href="/guides/streams">Backpressure</a></h3>
        <p>Flush downstream buffers only when transport queues exceed the configured high-water mark.</p>
      </div>
      <div class="card">
        <h3><a href="/docs">Graceful Shutdown</a></h3>
        <p>Drain active request handlers on SIGTERM before closing upstream connection pools.</p>
      </div>
    </div>
    <pre><code>GET /healthz HTTP/1.1
Host: localhost
Accept: application/json</code></pre>""",
        ),
    ),
    "/docs": (
        "text/html; charset=utf-8",
        _page_shell(
            "Documentation",
            """<h1>Architecture Notes</h1>
    <p class="lead">Guidelines for running lightweight async HTTP services behind reverse proxies and CDN edges.</p>
    <h2>1. Request Lifecycle</h2>
    <p>Keep middleware overhead minimal, avoid blocking disk I/O on the event loop, and rely on bounded in-memory queues for streaming endpoints.</p>
    <h2>2. Health Checks</h2>
    <p>Expose <code>/healthz</code> with a fast JSON response so load balancers can verify liveness without touching persistent storage.</p>
    <pre><code>curl -fsS https://example.com/healthz</code></pre>""",
        ),
    ),
    "/guides/caching": (
        "text/html; charset=utf-8",
        _page_shell(
            "HTTP Caching Guide",
            """<h1>HTTP Caching &amp; Conditional Requests</h1>
    <p class="lead">Practical defaults for ETags, Cache-Control directives, and stale-while-revalidate headers.</p>
    <h2>Static Assets</h2>
    <p>Serve CSS and SVG assets with explicit <code>Cache-Control: public, max-age=3600</code> and strong or weak <code>ETag</code> validators.</p>
    <pre><code>Cache-Control: public, max-age=3600
ETag: "static-v2"</code></pre>""",
        ),
    ),
    "/guides/streams": (
        "text/html; charset=utf-8",
        _page_shell(
            "Streaming & Backpressure",
            """<h1>Adaptive Stream Buffers</h1>
    <p class="lead">Balancing syscall overhead with memory bounds on asynchronous Python streams.</p>
    <h2>AIMD Watermarks</h2>
    <p>When downstream sockets drain in under 2 ms, high-water thresholds can expand gradually; slow drains should halve the buffer target immediately.</p>""",
        ),
    ),
    "/changelog": (
        "text/html; charset=utf-8",
        _page_shell(
            "Changelog",
            """<h1>Release Notes</h1>
    <p class="lead">Recent runtime maintenance updates.</p>
    <div class="card" style="margin-top:18px">
      <h3>v2.4 — Runtime Polish</h3>
      <p>Added bounded session cleanup, improved cache eviction timers, and standardized static asset headers.</p>
    </div>""",
        ),
    ),
    "/assets/style.css": ("text/css; charset=utf-8", _STYLE_CSS),
    "/sitemap.xml": (
        "application/xml; charset=utf-8",
        """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>/</loc></url>
  <url><loc>/docs</loc></url>
  <url><loc>/guides/caching</loc></url>
  <url><loc>/guides/streams</loc></url>
  <url><loc>/changelog</loc></url>
</urlset>
""",
    ),
}

DEFAULT_DECOY_HTML = _STATIC_PAGES["/"][1]

DEFAULT_NOT_FOUND_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>404 Not Found</title>
<style>
  body {
    margin: 0;
    min-height: 100vh;
    display: grid;
    place-items: center;
    font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
    background: #f8fafc;
    color: #0f172a;
  }
  @media (prefers-color-scheme: dark) {
    body { background: #0b1120; color: #f1f5f9; }
    p { color: #94a3b8; }
  }
  .box { text-align: center; padding: 24px; }
  h1 { margin: 0 0 8px; font-size: 42px; font-weight: 700; }
  p { margin: 0; font-size: 14px; color: #475569; }
</style>
</head>
<body>
  <div class="box">
    <h1>404</h1>
    <p>The requested resource was not found on this server.</p>
  </div>
</body>
</html>
"""


def is_decoy_route(path: str) -> bool:
    """Return True if `path` matches one of the built-in static site routes."""
    norm = "/" + (path or "").strip("/") if (path or "").strip("/") else "/"
    return norm in _STATIC_PAGES


def _valid_decoy_base(decoy_url: str) -> str | None:
    raw = (decoy_url or "").strip()
    if not raw:
        return None
    parsed = urlparse(raw)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        return None
    return raw.rstrip("/")


def _evict_if_needed() -> None:
    if len(_decoy_cache) < _CACHE_MAX:
        return
    now = time.monotonic()
    expired = [k for k, v in _decoy_cache.items() if now - v[0] >= _CACHE_TTL]
    for k in expired:
        _decoy_cache.pop(k, None)
    while len(_decoy_cache) >= _CACHE_MAX:
        oldest = min(_decoy_cache.items(), key=lambda item: item[1][0])[0]
        _decoy_cache.pop(oldest, None)


def clear_decoy_cache() -> None:
    _decoy_cache.clear()


def stealth_404(request: Request) -> Response:
    """Return an unremarkable 404 response without leaking FastAPI JSON signatures."""
    accept = (request.headers.get("accept") or "").lower()
    if "text/html" in accept or "*/*" in accept or not accept:
        return HTMLResponse(DEFAULT_NOT_FOUND_HTML, status_code=404)
    return Response("Not Found", status_code=404, media_type="text/plain")


async def serve_decoy(request: Request, decoy_url: str, status_code: int = 200) -> Response:
    """Serve either a cached upstream decoy page or the multi-page static fallback."""
    base = _valid_decoy_base(decoy_url)
    if base:
        req_path = request.url.path or "/"
        if request.url.query:
            req_path = f"{req_path}?{request.url.query}"
        cache_key = (base, req_path)
        now = time.monotonic()
        cached = _decoy_cache.get(cache_key)
        if cached and (now - cached[0]) < _CACHE_TTL:
            _, cached_status, content_type, body = cached
            out_status = cached_status if status_code == 200 else status_code
            return Response(content=body, status_code=out_status, media_type=content_type)

        target_url = f"{base}{req_path if req_path.startswith('/') else '/' + req_path}"
        try:
            async with httpx.AsyncClient(follow_redirects=True, timeout=6.0) as client:
                resp = await client.get(
                    target_url,
                    headers={
                        "User-Agent": _CHROME_UA,
                        "Accept": request.headers.get("accept", "text/html,application/xhtml+xml,*/*;q=0.8"),
                        "Accept-Language": "en-US,en;q=0.9",
                    },
                )
            content_type = resp.headers.get("content-type", "text/html; charset=utf-8")
            body = resp.content
            _evict_if_needed()
            _decoy_cache[cache_key] = (now, resp.status_code, content_type, body)
            out_headers = {
                k: v
                for k, v in resp.headers.items()
                if k.lower() not in _STRIP_HEADERS and k.lower() != "content-type"
            }
            out_status = resp.status_code if status_code == 200 else status_code
            return Response(
                content=body,
                status_code=out_status,
                media_type=content_type.split(";")[0].strip(),
                headers=out_headers,
            )
        except Exception:
            pass

    norm = "/" + request.url.path.strip("/") if request.url.path.strip("/") else "/"
    static_entry = _STATIC_PAGES.get(norm)
    if static_entry is not None and status_code == 200:
        ctype, content = static_entry
        etag = f'W/"{hashlib.md5(content.encode("utf-8")).hexdigest()[:12]}"'
        max_age = "3600" if norm.startswith("/assets/") else "300"
        return Response(
            content=content,
            status_code=200,
            media_type=ctype.split(";")[0].strip(),
            headers={"cache-control": f"public, max-age={max_age}", "etag": etag},
        )

    if status_code == 404:
        return stealth_404(request)
    return HTMLResponse(
        DEFAULT_DECOY_HTML,
        status_code=status_code,
        headers={"cache-control": "public, max-age=300"},
    )
