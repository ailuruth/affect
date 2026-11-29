"""The agent's speech end to end (spec §1.7, §1.3.1) in a headless, muted Chrome with a throwaway profile: a real
af_bella reply (engine/output/tts.py) goes to the page over /speech; the page plays it and reports its start and
how much was played; that report makes OwnHeard; from the reported start the engine pushes RenderFrames carrying
the viseme track (engine/output/visemes.py); the own-face tracker reads the drawn mouth back. A second reply is
stopped after 0.8 s to check the cut-short OwnHeard. Prints the start lag, the heard words and the own jaw reading
while speaking and in silence. Run:
    uv run python -m tools.speech_loop_check
"""
from __future__ import annotations

import asyncio
import json
import shutil
import subprocess
import tempfile
import time

import numpy as np

from engine.boundary import face_map as FM
from engine.boundary.server import RenderHub, SpeechHub, make_server
from engine.config.channels import TABLE
from engine.output.rig import render_frame
from engine.output.speech_out import SpeechOut
from engine.output.tts import Speech
from engine.output.visemes import FPS, track

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT = 8767
JO = TABLE.index("JO")
TEXT = "Hello there, how was your walk by the river? I hope it stayed dry for you."


async def main() -> dict:
    sp = Speech()
    reply = sp.speak(TEXT)
    vis = track(reply["phones"], len(reply["audio"]) / reply["fs"])
    hub, seen = RenderHub(), []
    so = SpeechOut(None)
    lags = []

    def on_report(m):
        if m.get("event") == "start":
            lags.append(float(m.get("lag_ms", 0)))
        so.report(m)
    speech = SpeechHub(on_report=on_report)
    so.send = speech.send
    state = {"speaking": None}

    def on_frame(f):
        if f.get("tag") == "own" and f.get("present") and f.get("bs") and f.get("M"):
            seen.append((state["speaking"], FM.p0(f["bs"], f["M"])[JO]))

    prof = tempfile.mkdtemp(prefix="affect-headless-")
    async with make_server(on_frame, PORT, hub=hub, speech=speech):
        pr = subprocess.Popen([CHROME, "--headless=new", f"--user-data-dir={prof}", "--no-first-run",
                               "--disable-extensions", "--mute-audio", "--autoplay-policy=no-user-gesture-required",
                               f"http://127.0.0.1:{PORT}/"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            t_end = time.time() + 40
            while not (hub.clients and speech.clients) and time.time() < t_end:
                await asyncio.sleep(0.2)
            await asyncio.sleep(6)                                    # the trackers load
            rest = np.zeros(len(TABLE.codes))
            t_stop = time.time() + 2
            while time.time() < t_stop:                               # 2 s of silence first
                state["speaking"] = False
                hub.push(render_frame(rest, time.time()))
                await asyncio.sleep(1 / 30)
            rid = so.say(reply)
            t_end = time.time() + 30
            while rid in so.pending and time.time() < t_end:
                p = so.pending[rid]
                v = None
                if p["t_start"] is not None:
                    k = int((time.monotonic() - p["t_start"]) * FPS)
                    v = vis[k] if 0 <= k < len(vis) else None
                state["speaking"] = bool(v is not None and v.any())
                hub.push(render_frame(rest, time.time(), viseme=v))
                await asyncio.sleep(1 / 30)
            rid2 = so.say(reply)
            await asyncio.sleep(0.8)
            so.stop(rid2)
            t_end = time.time() + 5
            while rid2 in so.pending and time.time() < t_end:
                await asyncio.sleep(0.05)
        finally:
            pr.terminate()
            pr.wait(timeout=10)
            shutil.rmtree(prof, ignore_errors=True)
    full = so.heard[0] if so.heard else None
    cut = so.heard[1] if len(so.heard) > 1 else None
    jaw = lambda flag: [j for s, j in seen[3:] if s is flag]   # noqa: E731
    return {
        "reply_s": round(len(reply["audio"]) / reply["fs"], 2),
        "start_lag_ms": [round(x, 1) for x in lags],
        "heard_full": None if full is None else {"words": len(full.words), "interrupted": full.interrupted,
                                                 "span_s": round(full.t_end - full.t_start, 2)},
        "heard_cut": None if cut is None else {"words": " ".join(cut.words), "interrupted": cut.interrupted},
        "own_jaw_speaking": round(float(np.mean(jaw(True))), 3) if jaw(True) else None,
        "own_jaw_silent": round(float(np.mean(jaw(False))), 3) if jaw(False) else None,
        "frames": {"speaking": len(jaw(True)), "silent": len(jaw(False))},
    }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(main()), indent=1))
