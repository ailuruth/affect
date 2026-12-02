"""Render the installed avatar at given head poses (neutral expression unless --bs), for likeness scoring (D166 item 4; D170).
Starts nothing: needs the page server running with the avatar to render (AFFECT_AVATAR or engine/config/avatar.txt).
Headless Chrome with a throwaway profile; paint paused; each pose set through the page's own face update (the head is
clamped to the rig's range, pitch and roll 30 degrees, yaw 45). Writes <out>/yaw<deg>_pitch<deg>.png (the avatar box).
    uv run python -m tools.face.render_views --out assets/screens/views/her_uika --yaw -38 -34 -26 -1 0 20 45
"""
from __future__ import annotations

import argparse
import asyncio
import base64
import json
import math
import shutil
import subprocess
import tempfile
import time
import urllib.request
from pathlib import Path

from websockets.asyncio.client import connect

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PAGE = "http://127.0.0.1:8764/"
REPEAT = False          # --repeat: keep every render (time-dependence checks)


async def main(out: Path, yaws: list, pitch: float, bs: dict | None = None, query: str = "") -> int:
    prof = tempfile.mkdtemp(prefix="affect-views-")
    pr = subprocess.Popen([CHROME, "--headless=new", f"--user-data-dir={prof}", "--remote-debugging-port=9337",
                           "--no-first-run", "--disable-extensions", "--window-size=900,900", "about:blank"],
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    out.mkdir(parents=True, exist_ok=True)
    try:
        for _ in range(50):
            try:
                tabs = json.loads(urllib.request.urlopen("http://127.0.0.1:9337/json", timeout=1).read())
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
            await call("Page.navigate", url=PAGE + (("?" + query) if query else ""))
            for _ in range(90):
                await asyncio.sleep(1)
                if await js("!!window.__lam"):
                    break
            await asyncio.sleep(3)
            box = await js("(() => { const r = document.getElementById('avatarBox').getBoundingClientRect(); "
                           "return [r.x, r.y, r.width, r.height]; })()")
            for y in yaws:
                head = [math.radians(pitch), math.radians(y), 0.0]
                await js("window.__paintPaused = true; (async () => { const a = await (await fetch('/arkit.json')).json();"
                         f" const w = new Array(52).fill(0); const set = {json.dumps(bs or {})};"
                         " for (const k in set) w[a.indexOf(k)] = set[k];"
                         f" window.__lam.update(w, {json.dumps(head)}); return 1; }})()")
                await asyncio.sleep(0.6)
                shot = await call("Page.captureScreenshot", format="png",
                                  clip={"x": box[0], "y": box[1], "width": box[2], "height": box[3], "scale": 1})
                (out / f"yaw{y:+.0f}_pitch{pitch:+.0f}_{len(list(out.glob('*.png'))):02d}.png" if REPEAT else out / f"yaw{y:+.0f}_pitch{pitch:+.0f}.png").write_bytes(base64.b64decode(shot["result"]["data"]))
            print(json.dumps({"rendered": len(yaws), "out": str(out)}))
            errs = await js("JSON.stringify(window.__glerr || null)")      # ?glerr diagnosis (web/face_lam.js)
            if errs and errs != "null":
                for e in json.loads(errs):
                    print("glerr:", json.dumps(e))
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
    a.add_argument("--out", type=Path, required=True)
    a.add_argument("--yaw", type=float, nargs="+", required=True, help="degrees, page convention (+ = to the viewer's right)")
    a.add_argument("--pitch", type=float, default=0.0)
    a.add_argument("--repeat", action="store_true", help="number the files instead of overwriting (repeated poses)")
    a.add_argument("--bs", nargs="*", default=[], help="ARKit weights as name=value (default: neutral)")
    a.add_argument("--query", default="", help="page query string (diagnosis flags)")
    a.add_argument("--page", default=PAGE, help="the page server to render from (default: the boundary page's port)")
    x = a.parse_args()
    PAGE = x.page if x.page.endswith("/") else x.page + "/"
    REPEAT = x.repeat
    bs = {k: float(v) for k, v in (t.split("=") for t in x.bs)}
    raise SystemExit(asyncio.run(main(x.out, x.yaw, x.pitch, bs, x.query)))
