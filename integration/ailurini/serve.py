"""Her face and voice for Ailurini's window (Ailurini's design/avatar.md). A loopback page server built from the
boundary's own pieces (engine/boundary/server.py): the same page modules, the same models.lock check on every vendored
file, the same /render and /speech protocols. Two things differ from the boundary page:
- the page is view.html: her face and her voice only, no camera, no microphone, no tracker;
- its Content-Security-Policy lets exactly one origin frame it (--frame-ancestor, Ailurini's page).

Ailurini starts this as a child process and talks to it only through the pipe:
- stdin, one JSON object per line: {"say": text} speaks a reply (Kokoro, engine/output/tts.py) with the mouth moving
  to it (engine/output/lipsync.py: the viseme track and the learned mouth, D181); {"hush": true} cuts the current reply short. stdin closing ends the process, so it
  never outlives the Ailurini process that started it.
- stdout, one JSON object per line: {"event": "ready", "url"} once the page is served; {"event": "error", "error"}.
Nothing about the engine's state is written to stdout.

Run (Ailurini does this; by hand for a check):
    .venv/bin/python -m integration.ailurini.serve --port 4319 --frame-ancestor http://127.0.0.1:4317
"""
from __future__ import annotations

import argparse
import asyncio
import json
import re
import sys
import time
from pathlib import Path

import numpy as np

from engine.boundary import server as S
from engine.config import operator as op
from engine.config.channels import TABLE

HERE = Path(__file__).resolve().parent
VIEW_FILES = {"/": "view.html", "/index.html": "view.html", "/view.js": "view.js"}
ENGINE_MODULES = ("face.js", "face_lam.js", "uika_joints.js", "speech.js")
SOCKETS = ("/render", "/speech")
_ORIGIN = re.compile(r"^http://127\.0\.0\.1:\d{1,5}$")


def view_csp(port: int, frame_ancestor: str) -> str:
    """The boundary page's policy with one change: only `frame_ancestor` may frame the page."""
    base = S.csp(port)
    assert "frame-ancestors 'none'" in base, "the boundary's policy changed; review this override"
    return base.replace("frame-ancestors 'none'", f"frame-ancestors {frame_ancestor}")


def resolve(path: str) -> tuple:
    """(file, content type) for a request path, or (None, reason)."""
    path = path.split("?", 1)[0]
    if path in VIEW_FILES:
        p = HERE / VIEW_FILES[path]
        return p, S.TYPES[p.suffix]
    if path.lstrip("/") in ENGINE_MODULES or path.startswith("/vendor/"):
        return S.resolve(path)
    return None, "not found"


def write_line(obj: dict) -> None:
    sys.stdout.write(json.dumps(obj) + "\n")
    sys.stdout.flush()


class Voice:
    """Her voice and the mouth that moves with it. Kokoro loads on the first reply, so the window costs no voice
    memory until she speaks."""

    def __init__(self, hub: S.RenderHub, speech: S.SpeechHub):
        from engine.output.speech_out import SpeechOut
        self.hub = hub
        self.out = SpeechOut(speech.send)
        speech.on_report = self.out.report
        self.tts = None
        self.current = None
        self.rest = np.zeros(len(TABLE.codes))

    async def say(self, text: str) -> None:
        from engine.output.lipsync import mouth as mouth_track
        from engine.output.tts import Speech
        from engine.output.visemes import FPS
        if self.tts is None:
            self.tts = await asyncio.to_thread(Speech)
        reply = await asyncio.to_thread(self.tts.speak, text)
        if not len(reply["audio"]):
            return
        # the learned mouth blended with the viseme track (D181 step 3; AFFECT_MOUTH = viseme | blend | learned)
        mouth = await asyncio.to_thread(mouth_track, reply["phones"], reply["audio"], reply["fs"])
        self.hush()
        rid = self.current = self.out.say(reply)
        await self._move_mouth(rid, mouth, FPS)

    async def _move_mouth(self, rid: int, mouth, fps: float) -> None:
        from engine.output.rig import render_frame
        deadline = time.monotonic() + len(mouth) / fps + 10.0
        while rid in self.out.pending and time.monotonic() < deadline:
            pos = self.out.position(rid)                # seconds into her audio, pauses taken out (D181)
            v = None
            if pos is not None:
                k = int(pos * fps)
                v = mouth[k] if 0 <= k < len(mouth) else None
            self.hub.push(render_frame(self.rest, time.time(), viseme=v))
            await asyncio.sleep(1 / fps)

    def hush(self) -> None:
        if self.current is not None and self.current in self.out.pending:
            self.out.stop(self.current)


def finished(tasks: set, t: asyncio.Task) -> None:
    tasks.discard(t)
    if not t.cancelled() and t.exception() is not None:
        write_line({"event": "error", "error": f"{type(t.exception()).__name__}: {t.exception()}"})


async def read_commands(voice: Voice) -> None:
    """One JSON command per stdin line until stdin closes."""
    loop = asyncio.get_running_loop()
    reader = asyncio.StreamReader()
    await loop.connect_read_pipe(lambda: asyncio.StreamReaderProtocol(reader), sys.stdin)
    tasks = set()
    while line := await reader.readline():
        if not line.strip():
            continue
        try:
            cmd = json.loads(line)
        except ValueError:
            write_line({"event": "error", "error": "not a JSON line"})
            continue
        if isinstance(cmd.get("say"), str) and cmd["say"].strip():
            t = asyncio.create_task(voice.say(cmd["say"]))
            tasks.add(t)
            t.add_done_callback(lambda t: finished(tasks, t))
        elif cmd.get("hush"):
            voice.hush()


def make_view_server(port: int, frame_ancestor: str, hub: S.RenderHub, speech: S.SpeechHub):
    from websockets.asyncio.server import serve
    from websockets.datastructures import Headers
    from websockets.http11 import Response

    arkit = json.dumps(list(S.ARKIT_52)).encode()
    cache: dict = {}

    def respond(status: int, reason: str, body: bytes, ctype: str, bound: int) -> Response:
        return Response(status, reason, Headers([("Content-Type", ctype),
                                                 ("Content-Security-Policy", view_csp(bound, frame_ancestor)),
                                                 ("Cache-Control", "no-store"), ("X-Content-Type-Options", "nosniff"),
                                                 ("Content-Length", str(len(body)))]), body)

    def process_request(connection, request):
        bound = connection.local_address[1]
        if request.path in SOCKETS:
            if request.headers.get("Origin") != f"http://127.0.0.1:{bound}":
                return respond(403, "Forbidden", b"origin", "text/plain", bound)
            return None
        if request.path == "/arkit.json":
            return respond(200, "OK", arkit, S.TYPES[".json"], bound)
        if request.path not in cache:
            cache[request.path] = resolve(request.path)
        p, ctype = cache[request.path]
        if p is None or not Path(p).is_file():
            return respond(404, "Not Found", str(ctype).encode(), "text/plain", bound)
        return respond(200, "OK", Path(p).read_bytes(), ctype, bound)

    async def handler(ws):
        if ws.request.path == "/render":
            hub.clients.add(ws)
            try:
                await ws.wait_closed()
            finally:
                hub.clients.discard(ws)
        elif ws.request.path == "/speech":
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

    return serve(handler, "127.0.0.1", port, process_request=process_request, max_size=1 << 16)


async def run(port: int, frame_ancestor: str) -> None:
    hub, speech = S.RenderHub(), S.SpeechHub()
    voice = Voice(hub, speech)
    async with make_view_server(port, frame_ancestor, hub, speech) as srv:
        bound = srv.sockets[0].getsockname()[1]
        write_line({"event": "ready", "url": f"http://127.0.0.1:{bound}/"})
        await read_commands(voice)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="her face and voice for Ailurini's window (loopback only)")
    p.add_argument("--port", type=int, default=4319)
    p.add_argument("--frame-ancestor", required=True, help="the one origin allowed to frame the view")
    args = p.parse_args(argv)
    if not _ORIGIN.match(args.frame_ancestor):
        write_line({"event": "error", "error": "--frame-ancestor must be http://127.0.0.1:<port>"})
        return 2
    try:
        op.require("downloads_approved", "conversation_language", "hub_offline_after_download")
        asyncio.run(run(args.port, args.frame_ancestor))
    except KeyboardInterrupt:
        pass
    except Exception as e:  # noqa: BLE001 - reported to the parent on its pipe, then the process ends
        write_line({"event": "error", "error": f"{type(e).__name__}: {e}"})
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
