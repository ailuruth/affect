"""Q63's reference: her live FATE face (D187) doing the same clips as the candidates, rendered frame by frame on the
page in headless Chrome (tools/face/render_views.py's route: paint paused, each frame set through the page's own
window.__lam.update, the avatar box captured). Same tracks (make_inputs.py), mapped to ARKit-52:
  smile -> mouthSmileLeft/Right   blink -> eyeBlinkLeft/Right   brows -> browInnerUp + browOuterUpLeft/Right (up),
  browDownLeft/Right (down)       jaw -> jawOpen               yaw -> head yaw (degrees)
  speech -> the engine's learned mouth as it is.
Needs the page server (http://127.0.0.1:8764/) with the FATE avatar. Engine .venv:
    .venv/bin/python research/face2d/fate_clips.py
"""
from __future__ import annotations

import asyncio
import base64
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import measure  # noqa: E402

PAGE = "http://127.0.0.1:8764/"
OUT = measure.SCREENS / "fate"


def arkit(c, i):
    s, b, br, j = c["smile"][i], c["blink"][i], c["brows"][i], c["jaw"][i]
    w = {"mouthSmileLeft": s, "mouthSmileRight": s, "eyeBlinkLeft": b, "eyeBlinkRight": b, "jawOpen": j}
    if br > 0:
        w.update({"browInnerUp": br, "browOuterUpLeft": br, "browOuterUpRight": br})
    elif br < 0:
        w.update({"browDownLeft": -br, "browDownRight": -br})
    return w


async def main() -> int:
    import shutil
    import subprocess
    import tempfile
    import time
    import urllib.request

    from websockets.asyncio.client import connect
    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    prof = tempfile.mkdtemp(prefix="affect-fate-clips-")
    pr = subprocess.Popen([chrome, "--headless=new", f"--user-data-dir={prof}", "--remote-debugging-port=9338",
                           "--no-first-run", "--disable-extensions", "--window-size=900,900", "about:blank"],
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(50):
            try:
                tabs = json.loads(urllib.request.urlopen("http://127.0.0.1:9338/json", timeout=1).read())
                break
            except OSError:
                time.sleep(0.2)
        ws_url = next(t["webSocketDebuggerUrl"] for t in tabs if t.get("type") == "page")
        async with connect(ws_url, max_size=None) as ws:
            n = 0

            async def call(method, **params):
                nonlocal n
                n += 1
                await ws.send(json.dumps({"id": n, "method": method, "params": params}))
                while True:
                    m = json.loads(await ws.recv())
                    if m.get("id") == n:
                        return m

            async def js(expr):
                r = await call("Runtime.evaluate", expression=expr, awaitPromise=True, returnByValue=True)
                return r["result"]["result"].get("value")
            await call("Page.enable")
            await call("Page.navigate", url=PAGE)
            for _ in range(90):
                await asyncio.sleep(1)
                if await js("!!window.__lam"):
                    break
            await asyncio.sleep(3)
            await js("window.__paintPaused = true; (async () => { window.__ark = await (await fetch('/arkit.json'))"
                     ".json(); return 1; })()")
            box = await js("(() => { const r = document.getElementById('avatarBox').getBoundingClientRect(); "
                           "return [r.x, r.y, r.width, r.height]; })()")

            tmp = Path(tempfile.mkdtemp(prefix="affect-fate-frames-"))

            def to_mp4(pngs, path, audio=None):        # PNG frames -> H.264 at 25 fps (no image library needed)
                cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", "25", "-i", str(tmp / "%05d.png")]
                if audio:
                    cmd += ["-i", str(audio), "-c:a", "aac", "-shortest"]
                path.parent.mkdir(parents=True, exist_ok=True)
                subprocess.run(cmd + ["-vf", "scale=trunc(iw/2)*2:trunc(ih/2)*2", "-c:v", "libx264",
                                      "-pix_fmt", "yuv420p", "-crf", "18", str(path)], check=True)
                for f in pngs:
                    f.unlink()

            async def shot(w, k, yaw=0.0):
                head = [0.0, math.radians(yaw), 0.0]
                await js(f"(() => {{ const v = new Array(52).fill(0); const set = {json.dumps(w)};"
                         " for (const k in set) { const i = window.__ark.indexOf(k); if (i >= 0) v[i] = set[k]; }"
                         f" window.__lam.update(v, {json.dumps(head)}); return 1; }})()")
                await asyncio.sleep(0.12)
                r = await call("Page.captureScreenshot", format="png",
                               clip={"x": box[0], "y": box[1], "width": box[2], "height": box[3], "scale": 1})
                f = tmp / f"{k:05d}.png"
                f.write_bytes(base64.b64decode(r["result"]["data"]))
                return f
            tr = measure.tracks()
            for name, c in tr["clips"].items():
                frames = [await shot(arkit(c, i), i, c["yaw"][i]) for i in range(len(c["smile"]))]
                to_mp4(frames, OUT / f"{name}.mp4")
                print(name, len(frames), flush=True)
            sp = tr["speech"]
            frames = [await shot(dict(zip(sp["arkit_names"], row)), i) for i, row in enumerate(sp["arkit"])]
            to_mp4(frames, OUT / "speech.mp4", audio=measure.INPUTS / sp["audio"])
            shutil.rmtree(tmp, ignore_errors=True)
            print("speech", len(frames), "box", box)
    finally:
        pr.terminate()
        pr.wait(timeout=10)
        shutil.rmtree(prof, ignore_errors=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
