"""The page server of the boundary (spec §1.2.1, §2.1): the browser page, its vendored face tracker, and the `/face`
websocket on which the page sends FaceFrames. Loopback only (127.0.0.1); no CDN; nothing but the page's own files
and the hashed model files is served.

- Page files come from `web/`; `/arkit.json` is engine/boundary/face_map.py's ARKit order, so the page and P₀ share
  one list.
- `/vendor/tasks-vision/...` and `/vendor/face_landmarker.task` come from the downloaded models
  ($AFFECT_MODELS_DIR, default ~/affect-models). Every vendored file is checked against engine/config/models.lock
  before it is served (A17); a file not in the lock, or with another hash, is refused.
- Every response carries a Content-Security-Policy that lets the page reach only this server and the week-0
  sample port on 127.0.0.1 (Q3: no telemetry endpoint can be reached even if a build tried).
- `/face`, `/audio`, `/render` and `/speech` accept websocket connections from this server's own origin only.
  `/render` carries RenderFrames from the engine to the page (`RenderHub.push`); `/speech` carries the agent's PCM
  to the page and the page's playback reports back (engine/output/speech_out.py, `SpeechHub`). `/audio` carries 20-ms
  frames of 16-kHz 16-bit PCM to `on_audio`, which measures features from them; the sound itself is never stored.
- `/face` messages: one FaceFrame each (JSON:
  t_capture, t_source, present, bs[52] in ARKit order, M[16] column-major, tag "his" or "own"); `on_frame` receives
  it. No pixel ever reaches the engine.

Run (the camera opens in the page, only after Q34 items 4, 5 and 10 are answered):
    uv run python -m engine.boundary.server [--port 8764]
"""
from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
import mimetypes
import os
from pathlib import Path

from engine.boundary.face_map import ARKIT_52
from engine.config import operator as op

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "web"
MODELS_DIR = Path(os.environ.get("AFFECT_MODELS_DIR", Path.home() / "affect-models"))
LOCK = ROOT / "engine" / "config" / "models.lock"
PORT = 8764
WEEK0_PORT = 8765
PAGE_FILES = ("index.html", "app.js", "worker_track.js", "worklet_audio.js", "face.js", "face_lam.js", "uika_joints.js",
              "speech.js")
# The avatar the page shows (D164): AFFECT_AVATAR names a zip under avatars/ (models.lock); until the operator's own is
# built (Q46) it is LAM's released sample, used only to build and measure the pipeline.
_AVATAR_FILE = Path(__file__).resolve().parents[1] / "config" / "avatar.txt"     # set by tools/install_avatar.py
AVATAR = os.environ.get("AFFECT_AVATAR") or (_AVATAR_FILE.read_text().strip() if _AVATAR_FILE.exists()
                                             else "lam_sample_p2-1.zip")
VENDOR = {"/vendor/tasks-vision/": "mediapipe_tasks_vision_0.10.35/package/",
          "/vendor/face_landmarker.task": "face_landmarker/face_landmarker.task",
          "/vendor/lam/renderer.mjs": "lam_webrender_0.0.9a1/gaussian-splat-renderer-for-lam.module.js",
          # the native UIKA path (operator decision "the face is built with UIKA"): the renderer's FLAME mode, made
          # reachable and sized by tools/face/patch_lam_renderer.py, and the avatar's drive sidecar (absent: ARKit mode)
          "/vendor/lam/renderer_flame.mjs": "lam_webrender_0.0.9a1/gaussian-splat-renderer-for-lam.flame.module.js",
          "/vendor/avatar_drive.json": f"avatars/{Path(AVATAR).stem}.drive.json",
          "/vendor/avatar.zip": f"avatars/{AVATAR}"}
TYPES = {".js": "text/javascript", ".mjs": "text/javascript", ".wasm": "application/wasm",
         ".task": "application/octet-stream", ".json": "application/json", ".html": "text/html; charset=utf-8",
         ".zip": "application/zip"}


def csp(port: int) -> str:
    # blob: for workers and fetches: the face renderer (D164) unpacks the avatar zip into blob: URLs it then loads, and
    # starts its sorting worker from one; blob: URLs are minted only by this page from data it already holds
    return ("default-src 'self'; script-src 'self' 'wasm-unsafe-eval'; worker-src 'self' blob:; "
            f"connect-src 'self' blob: ws://127.0.0.1:{port} http://127.0.0.1:{WEEK0_PORT}; img-src 'self' blob: data:; "
            "media-src 'self' blob: mediastream:; style-src 'self' 'unsafe-inline'; object-src 'none'; "
            "base-uri 'none'; frame-ancestors 'none'")


def _lock() -> dict:
    try:
        return json.loads(LOCK.read_text()).get("files", {})
    except (OSError, ValueError):
        return {}


def resolve(path: str, lock: dict | None = None, models_dir: Path | None = None) -> tuple:
    """(file path, content type) for a request path, or (None, reason). Vendored files must match models.lock."""
    path = path.split("?", 1)[0]
    if path in ("/", "/index.html"):
        return WEB / "index.html", TYPES[".html"]
    if path.lstrip("/") in PAGE_FILES:
        p = WEB / path.lstrip("/")
        return p, TYPES.get(p.suffix, "application/octet-stream")
    models_dir = MODELS_DIR if models_dir is None else models_dir
    lock = _lock() if lock is None else lock
    for prefix, rel in VENDOR.items():
        if path == prefix.rstrip("/") or path.startswith(prefix):
            tail = path[len(prefix):] if prefix.endswith("/") else ""
            key = rel + tail
            if ".." in Path(key).parts or key not in lock:
                return None, "not in models.lock"
            p = models_dir / key
            try:
                digest = hashlib.sha256(p.read_bytes()).hexdigest()
            except OSError:
                return None, "missing"
            if digest != lock[key]:
                return None, "hash differs from models.lock"
            return p, TYPES.get(p.suffix, mimetypes.guess_type(p.name)[0] or "application/octet-stream")
    return None, "not found"


class RenderHub:
    """The pages connected to /render; `push` sends one RenderFrame (engine/output/rig.py) to all of them."""

    def __init__(self):
        self.clients = set()

    def push(self, frame: dict) -> None:
        """t_sent (wall-clock seconds, this Mac's clock, which the page shares) lets the page measure engine-to-display
        latency (D164); the page ignores it otherwise."""
        import time
        from websockets.asyncio.server import broadcast
        broadcast(self.clients, json.dumps(dict(frame, t_sent=time.time())))


class SpeechHub:
    """The pages connected to /speech: `send` delivers a message to all of them; their playback reports go to
    `on_report` (SpeechOut.report)."""

    def __init__(self, on_report=None):
        self.clients = set()
        self.on_report = on_report

    def send(self, msg) -> None:
        from websockets.asyncio.server import broadcast
        broadcast(self.clients, msg)


def make_server(on_frame=None, port: int = PORT, host: str = "127.0.0.1", on_audio=None, hub: RenderHub | None = None,
                speech: SpeechHub | None = None):
    """An unstarted websockets server coroutine factory: `await make_server(...)` serves until closed."""
    from websockets.asyncio.server import serve
    from websockets.datastructures import Headers
    from websockets.http11 import Response

    arkit = json.dumps(list(ARKIT_52)).encode()
    cache: dict = {}

    def respond(status: int, reason: str, body: bytes, ctype: str, bound: int = port) -> Response:
        return Response(status, reason, Headers([("Content-Type", ctype), ("Content-Security-Policy", csp(bound)),
                                                 ("Cache-Control", "no-store"), ("X-Content-Type-Options", "nosniff"),
                                                 ("Content-Length", str(len(body)))]), body)

    def process_request(connection, request):
        bound = connection.local_address[1]
        if request.path in ("/face", "/audio", "/render", "/speech"):
            if request.headers.get("Origin") != f"http://127.0.0.1:{bound}":
                return respond(403, "Forbidden", b"origin", "text/plain", bound)
            return None
        if request.path == "/arkit.json":
            return respond(200, "OK", arkit, TYPES[".json"], bound)
        if request.path not in cache:
            cache[request.path] = resolve(request.path)
        p, ctype = cache[request.path]
        if p is None or not Path(p).is_file():
            return respond(404, "Not Found", str(ctype).encode(), "text/plain", bound)
        return respond(200, "OK", Path(p).read_bytes(), ctype, bound)

    async def handler(ws):
        if ws.request.path == "/render":              # engine -> page; the page sends nothing back here
            if hub is None:
                return
            hub.clients.add(ws)
            try:
                await ws.wait_closed()
            finally:
                hub.clients.discard(ws)
            return
        if ws.request.path == "/speech":             # engine -> page PCM; page -> engine playback reports
            if speech is None:
                return
            speech.clients.add(ws)
            try:
                async for msg in ws:
                    if isinstance(msg, str) and speech.on_report is not None:
                        try:
                            speech.on_report(json.loads(msg))
                        except ValueError:
                            continue
            finally:
                speech.clients.discard(ws)
            return
        if ws.request.path == "/audio":
            async for msg in ws:                      # 20-ms frames of 16-bit PCM; never written anywhere
                if isinstance(msg, (bytes, bytearray)) and on_audio is not None:
                    on_audio(bytes(msg))
            return
        async for msg in ws:
            try:
                frame = json.loads(msg)
            except ValueError:
                continue
            if on_frame is not None:
                on_frame(frame)

    return serve(handler, host, port, process_request=process_request, max_size=1 << 16)


async def _main(port: int) -> None:
    stats = {"his": 0, "own": 0}

    def on_frame(f):
        stats[f.get("tag", "his")] = stats.get(f.get("tag", "his"), 0) + 1
    async with make_server(on_frame, port):
        print(f"page at http://127.0.0.1:{port}/ (Ctrl-C to stop)", flush=True)
        while True:
            await asyncio.sleep(10)
            print(f"frames received: {stats}", flush=True)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="the boundary's page server (loopback only)")
    p.add_argument("--port", type=int, default=PORT)
    args = p.parse_args(argv)
    op.require("downloads_approved", "conversation_language", "hub_offline_after_download")
    try:
        asyncio.run(_main(args.port))
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
