"""The closed loop of the agent's own face (spec §1.7, P3), end to end in a headless Chrome with a throwaway
profile and no camera: the engine pushes RenderFrames (engine/output/rig.py) over /render, the page draws the
neutral placeholder, the own-face tracker reads the canvas at 10 Hz and sends FaceFrames tagged "own" back, and
the engine maps them through P₀. Phases: 4 s neutral, 4 s LP 0.8, 4 s JO 0.8, then 2 s with no frame (the page's
watchdog must ease the face to rest). Prints the mean own reading of LP and JO per phase. Run:
    uv run python -m tools.render_loop_check
"""
from __future__ import annotations

import asyncio
import json
import shutil
import subprocess
import tempfile
import time
import urllib.request

import numpy as np

from engine.boundary import face_map as FM
from engine.boundary.server import RenderHub, make_server
from engine.config.channels import TABLE
from engine.output.rig import render_frame

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT = 8766
LP, JO = TABLE.index("LP"), TABLE.index("JO")


async def page_numbers() -> dict:
    """The page's own latency arrays and the face's frame rate, over the DevTools protocol (D164)."""
    from websockets.asyncio.client import connect
    tabs = json.loads(urllib.request.urlopen("http://127.0.0.1:9335/json", timeout=2).read())
    ws_url = next(t["webSocketDebuggerUrl"] for t in tabs if t.get("type") == "page")
    expr = ("JSON.stringify({lat: window.__latency ? window.__latency() : null, "
            "fps: window.__lam ? window.__lam.fps() : null, face: window.__lam ? 'lam' : 'placeholder'})")
    async with connect(ws_url, max_size=None) as ws:
        await ws.send(json.dumps({"id": 1, "method": "Runtime.evaluate", "params": {"expression": expr,
                                                                                   "returnByValue": True}}))
        while True:
            m = json.loads(await ws.recv())
            if m.get("id") == 1:
                d = json.loads(m["result"]["result"]["value"])
                break
    q = lambda xs: [round(float(np.percentile(xs, p)), 1) for p in (50, 95, 99)] if xs else None
    lat = d.get("lat") or {}
    tr, dr = lat.get("transit_ms") or [], lat.get("draw_ms") or []
    tot = [a + b for a, b in zip(tr[-len(dr):], dr)] if tr and dr else []
    return {"face": d.get("face"), "fps": round(d["fps"], 1) if d.get("fps") else None,
            "transit_ms_p50_p95_p99": q(tr), "page_to_drawn_ms_p50_p95_p99": q(dr),
            "engine_to_drawn_ms_p50_p95_p99": q(tot), "n": len(dr)}


async def main() -> dict:
    hub = RenderHub()
    seen = []
    phase = {"name": "boot"}

    def on_frame(f):
        if f.get("tag") == "own" and f.get("present") and f.get("bs") and f.get("M"):
            u = FM.p0(f["bs"], f["M"])
            seen.append((phase["name"], u[LP], u[JO]))

    prof = tempfile.mkdtemp(prefix="affect-headless-")
    async with make_server(on_frame, PORT, hub=hub):
        pr = subprocess.Popen([CHROME, "--headless=new", f"--user-data-dir={prof}", "--no-first-run",
                               "--disable-extensions", "--remote-debugging-port=9335", f"http://127.0.0.1:{PORT}/"],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            t_end = time.time() + 40
            while not hub.clients and time.time() < t_end:
                await asyncio.sleep(0.2)
            await asyncio.sleep(12)                        # the trackers and the avatar load
            u = np.zeros(len(TABLE.codes))
            for name, vals, secs in (("neutral", {}, 4), ("LP 0.8", {LP: 0.8}, 4), ("JO 0.8", {JO: 0.8}, 4),
                                     ("no frames", None, 2)):
                phase["name"] = name
                t0 = time.time()
                while time.time() - t0 < secs:
                    if vals is not None:
                        x = u.copy()
                        for k, v in vals.items():
                            x[k] = v
                        hub.push(render_frame(x, time.time()))
                    await asyncio.sleep(1 / 30)
            page = await page_numbers()
        finally:
            pr.terminate()
            pr.wait(timeout=10)
            shutil.rmtree(prof, ignore_errors=True)
    out = {"page": page}
    for name in ("neutral", "LP 0.8", "JO 0.8", "no frames"):
        rows = [(a, b) for p, a, b in seen if p == name]
        # skip the first 0.5 s of each phase (the tracker reads frames drawn before the change)
        rows = rows[5:]
        out[name] = {"frames": len(rows), "LP": round(float(np.mean([a for a, _ in rows])), 3) if rows else None,
                     "JO": round(float(np.mean([b for _, b in rows])), 3) if rows else None}
    return out


if __name__ == "__main__":
    print(json.dumps(asyncio.run(main()), indent=1))
