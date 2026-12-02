"""The face in a browser (D164): load the page in Chrome with a throwaway profile (no camera, no extension, nothing of
the operator's profile), wait for the avatar, then report the renderer's frame rate and save page screenshots to
assets/screens/ (git-ignored: avatar pictures never enter git). Needs the page server running
(`uv run python -m engine.boundary.server`). --headed opens a visible window (the GPU path); headless Chrome may
render WebGL in software.
    uv run python -m tools.face_check [--headed] [--seconds 10]
"""
from __future__ import annotations

import argparse
import asyncio
import base64
import json
import shutil
import subprocess
import tempfile
import time
import urllib.request
from pathlib import Path

from websockets.asyncio.client import connect

from tools.week0.memory import tree_footprint_kb

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PAGE = "http://127.0.0.1:8764/"
SCREENS = Path(__file__).resolve().parents[1] / "assets" / "screens"
CHROME_LOG = False          # --chrome-log: Chrome's own stderr (GPU-process errors) to assets/chrome_stderr.log
READBACK = [["mouthSmileLeft", "mouthSmileRight"], ["jawOpen"], ["browInnerUp"], ["eyeBlinkLeft", "eyeBlinkRight"],
            ["mouthFrownLeft", "mouthFrownRight"], ["browDownLeft", "browDownRight"], ["mouthPucker"],
            ["eyeWideLeft", "eyeWideRight"], ["cheekSquintLeft", "cheekSquintRight"]]
HEADS = [[0, 0, 0], [0, 0.2, 0], [0, -0.2, 0], [0, 0.4, 0], [0.2, 0, 0], [-0.2, 0, 0]]
POSES = [("neutral", {}, [0, 0, 0]),
         ("smile", {"mouthSmileLeft": 1, "mouthSmileRight": 1, "cheekSquintLeft": 0.5, "cheekSquintRight": 0.5}, [0, 0, 0]),
         ("jaw_open", {"jawOpen": 1}, [0, 0, 0]),
         ("brows_up", {"browInnerUp": 1, "browOuterUpLeft": 1, "browOuterUpRight": 1}, [0, 0, 0]),
         ("blink", {"eyeBlinkLeft": 1, "eyeBlinkRight": 1}, [0, 0, 0]),
         ("frown", {"mouthFrownLeft": 1, "mouthFrownRight": 1, "browDownLeft": 1, "browDownRight": 1}, [0, 0, 0]),
         ("jaw_0.1", {"jawOpen": 0.1}, [0, 0, 0]),
         ("jaw_0.2", {"jawOpen": 0.2}, [0, 0, 0]),
         ("jaw_0.3", {"jawOpen": 0.3}, [0, 0, 0]),
         ("jaw_0.4", {"jawOpen": 0.4}, [0, 0, 0]),
         ("jaw_0.8", {"jawOpen": 0.8}, [0, 0, 0]),
         ("smile_0.8", {"mouthSmileLeft": 0.8, "mouthSmileRight": 0.8}, [0, 0, 0]),
         ("yaw_neg_pitch_neg", {}, [-0.25, -0.4, 0.1]),
         ("yaw_pos", {}, [0, 0.35, 0]),
         ("pitch_pos", {}, [0.3, 0, 0])]


async def main(headed: bool, seconds: float) -> int:
    prof = tempfile.mkdtemp(prefix="affect-face-")
    args = [CHROME, f"--user-data-dir={prof}", "--remote-debugging-port=9334", "--no-first-run",
            "--no-default-browser-check", "--disable-sync", "--disable-extensions", "--window-size=900,900"]
    if not headed:
        args.insert(1, "--headless=new")
    log = open(SCREENS.parent / "chrome_stderr.log", "w") if CHROME_LOG else subprocess.DEVNULL
    pr = subprocess.Popen(args + (["--enable-logging=stderr", "--v=0"] if CHROME_LOG else []) + ["about:blank"],
                          stdout=subprocess.DEVNULL, stderr=log)
    SCREENS.mkdir(parents=True, exist_ok=True)
    try:
        for _ in range(50):
            try:
                tabs = json.loads(urllib.request.urlopen("http://127.0.0.1:9334/json", timeout=1).read())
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
                    if m.get("method") == "Runtime.consoleAPICalled":
                        txt = " ".join(str(a.get("value", a.get("description"))) for a in m["params"]["args"])
                        if "[affect]" in txt or "rror" in txt or "WebGL" in txt or "GL_" in txt:
                            print("console:", txt[:300])
                    if m.get("method") == "Log.entryAdded":
                        e = m["params"]["entry"]
                        if e.get("level") in ("error", "warning") or e.get("source") == "rendering":
                            print("log:", e.get("source"), e.get("text", "")[:300], e.get("url", ""))
                    if m.get("method") == "Runtime.exceptionThrown":
                        print("exception:", m["params"]["exceptionDetails"].get("exception", {}).get("description"))
                    if m.get("id") == n:
                        return m

            async def js(expr):
                r = await call("Runtime.evaluate", expression=expr, awaitPromise=True, returnByValue=True)
                return r["result"]["result"].get("value")

            await call("Runtime.enable")
            await call("Log.enable")
            await call("Page.enable")
            await call("Page.navigate", url=globals()["PAGE"])
            for _ in range(60):
                await asyncio.sleep(1)
                if await js("!!window.__lam"):
                    break
            peak = 0
            t_end = time.time() + seconds
            while time.time() < t_end:                          # Chrome's whole process tree (GPU process included)
                peak = max(peak, tree_footprint_kb([pr.pid]))
                await asyncio.sleep(0.5)
            print(json.dumps({"chrome_tree_peak_gb": round(peak / 1e6, 3)}))
            info = await js("JSON.stringify({lam: !!window.__lam, fps: window.__lam ? window.__lam.fps() : 0, "
                            "gl: (() => { const c = document.createElement('canvas').getContext('webgl2'); "
                            "const d = c && c.getExtension('WEBGL_debug_renderer_info'); "
                            "return d ? c.getParameter(d.UNMASKED_RENDERER_WEBGL) : 'n/a'; })()})")
            print("page:", info)
            shot = await call("Page.captureScreenshot", format="png")
            p = SCREENS / f"page_{'headed' if headed else 'headless'}.png"
            p.write_bytes(base64.b64decode(shot["result"]["data"]))
            print("screenshot:", p)
            # poses: the engine's own channels set directly (paint paused), the avatar box captured
            box = await js("(() => { const r = document.getElementById('avatarBox').getBoundingClientRect(); "
                           "return [r.x, r.y, r.width, r.height]; })()")
            for name, bs, head in POSES:
                await js("window.__paintPaused = true; (async () => { const a = await (await fetch('/arkit.json')).json();"
                         f" const bs = new Array(52).fill(0); const set = {json.dumps(bs)};"
                         " for (const k in set) bs[a.indexOf(k)] = set[k];"
                         f" window.__lam.update(bs, {json.dumps(head)}); return 1; }})()")
                await asyncio.sleep(0.5)
                shot = await call("Page.captureScreenshot", format="png",
                                  clip={"x": box[0], "y": box[1], "width": box[2], "height": box[3], "scale": 1})
                q = SCREENS / f"pose_{name}.png"
                q.write_bytes(base64.b64decode(shot["result"]["data"]))
            print("poses:", [n for n, _, _ in POSES])
            errs = await js("JSON.stringify(window.__glerr || null)")      # ?glerr diagnosis (web/face_lam.js)
            print("glerr:", errs if errs else "null")
            # the release's own expression data (LAM_WebRender's asset/test_expression_1s.json), as its demo plays
            demo = json.loads((Path.home() / "affect-models" / "runtime" / "face" /
                               "lam_demo_expression_1s.json").read_text())       # copied out of the demo repo (Q61)
            ji = demo["names"].index("jawOpen")
            order = sorted(range(len(demo["frames"])), key=lambda k: demo["frames"][k]["weights"][ji])
            for tag, k in (("demo_jaw_median", order[len(order) // 2]), ("demo_jaw_max", order[-1])):
                w = dict(zip(demo["names"], demo["frames"][k]["weights"]))
                await js("window.__paintPaused = true; (async () => { const a = await (await fetch('/arkit.json')).json();"
                         f" const set = {json.dumps(w)}; const bs = a.map((n) => set[n] || 0);"
                         " window.__lam.update(bs, [0, 0, 0]); return 1; })()")
                await asyncio.sleep(0.5)
                shot = await call("Page.captureScreenshot", format="png",
                                  clip={"x": box[0], "y": box[1], "width": box[2], "height": box[3], "scale": 1})
                (SCREENS / f"pose_{tag}.png").write_bytes(base64.b64decode(shot["result"]["data"]))
                print(tag, "jawOpen", round(w["jawOpen"], 3))
            print("debug:", await js("JSON.stringify(window.__lam.debug())"))
            rb = await js("window.__readback(" + json.dumps(READBACK) + ", [0.25, 0.5, 0.75, 1.0], "
                          + json.dumps(HEADS) + ").then((r) => JSON.stringify(r))")
            out = SCREENS.parent / "readback.json"          # assets/ (never in git): the numbers go to the report
            out.write_text(rb or "null")
            print("readback:", rb)
    finally:
        pr.terminate()
        try:
            pr.wait(timeout=10)
        except subprocess.TimeoutExpired:
            pr.kill()
        shutil.rmtree(prof, ignore_errors=True)
    return 0


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--headed", action="store_true")
    a.add_argument("--seconds", type=float, default=10.0)
    a.add_argument("--query", default="", help="page query string, e.g. nohead&noframe (diagnosis)")
    a.add_argument("--chrome-log", action="store_true")
    a.add_argument("--page", default=PAGE, help="the page server (default: the boundary page's port)")
    x = a.parse_args()
    CHROME_LOG = x.chrome_log
    PAGE = x.page if x.page.endswith("/") else x.page + "/"
    if x.query:
        PAGE = PAGE + "?" + x.query
    raise SystemExit(asyncio.run(main(x.headed, x.seconds)))
