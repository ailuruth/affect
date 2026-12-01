"""D181 step 1, the live check of the whole audio chain with the barge-in gate: the page's mic (Chrome's own echo
cancellation on), the engine's AEC3 with her PCM as the reference (engine/boundary/aec.py), Kyutai's words, the
backchannel detector and the turn-taking model (engine/boundary/turn.py) on its output, the gate
(engine/boundary/bargein.py) pausing, resuming or stopping her playback
(engine/output/speech_out.py, web/speech.js). Numbers only are kept (Principle 7); no audio is written.

She talks in a steady stream of replies through three timed phases; the operator follows the printed cue:
- A, silence: nobody speaks. Every pause or stop is false.
- B, backchannels only ("mm-hmm", "yeah", "right") while she talks. A stop is a false barge-in on a backchannel.
- C, interruptions: cut in with a real sentence whenever you like. Each stop is a caught interruption; its latency
  runs from the person's speech onset (the start of the detector's own vad >= 0.5 run before it) to the stop.
    uv run python -m tools.duplex_check --label operator-1      # page URL printed; press Microphone; follow cues
    uv run python -m tools.duplex_check --label silent --phases A --a-s 60   # the silent phase alone
"""
from __future__ import annotations

import argparse
import asyncio
import json
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research" / "build" / "duplex"
RATE = 16000


def _footprint_gb(pids) -> float:
    """Physical footprint, as macOS counts it (D111: ps RSS misses the GPU buffers MLX allocates), children included."""
    from tools.week0.memory import tree_footprint_kb
    pids = [int(p) for p in pids if p]
    return tree_footprint_kb(pids) / 1e6 if pids else 0.0


def _chrome_pids() -> list:
    import subprocess
    out = subprocess.run(["pgrep", "-f", "Google Chrome"], capture_output=True, text=True).stdout
    return [int(x) for x in out.split()]


STORY = (
    "Last summer I spent a few weeks by the sea, in a small town where the bakery opened before sunrise.",
    "Every morning I walked along the harbour and watched the fishing boats come back with their nets.",
    "There was an old man who mended the nets by hand, and he told me about the storms he had seen.",
    "One afternoon the fog came in so quickly that the lighthouse switched on in the middle of the day.",
    "I remember thinking that the town felt like it belonged to another century altogether.",
    "In the evenings people gathered on the steps of the church and talked until it was completely dark.",
    "The children played a game with pebbles that I never quite understood, though they tried to teach me.",
    "On my last day it rained, and the whole harbour smelled of salt and wet stone and woodsmoke.",
)


async def run(port: int, label: str, phases: str, secs: dict) -> dict:
    from engine.boundary.aec import LiveAEC
    from engine.boundary.asr.kyutai import Kyutai
    from engine.boundary.asr.live import LiveWords
    from engine.boundary.backchannel import BackchannelDetector, HerTimeline
    from engine.boundary.bargein import BargeInGate
    from engine.boundary.turn import TurnModel
    from engine.boundary.server import SpeechHub, make_server
    from engine.output.speech_out import SpeechOut
    from engine.output.tts import Speech

    speech, hub = Speech(), SpeechHub()
    out = SpeechOut(hub.send)
    aec, tl, det = LiveAEC(), HerTimeline(), BackchannelDetector()
    maai_t = []                                # (time a MaAI frame came back)
    turn = TurnModel(on_frame=lambda f: maai_t.append(time.monotonic()))
    pushed = [0]
    import os
    import threading
    mem = {"engine": 0.0, "maai_worker": 0.0, "chrome_all_tabs": 0.0}
    watching = [True]

    def watch():                               # physical footprint, sampled each second
        while watching[0]:
            mem["engine"] = max(mem["engine"], _footprint_gb([os.getpid()]))
            mem["maai_worker"] = max(mem["maai_worker"], _footprint_gb([turn.p.pid]))
            mem["chrome_all_tabs"] = max(mem["chrome_all_tabs"], _footprint_gb(_chrome_pids()))
            time.sleep(1.0)
    threading.Thread(target=watch, daemon=True).start()
    gate = None
    phase = {"name": None}
    events, vad = [], []                       # (phase, kind, rid, t); (t, person vad)
    words = []
    loop = asyncio.get_running_loop()
    durations = {}

    def act(actions):
        for kind, rid, t in actions:
            events.append((phase["name"], kind, rid, t))
            if kind == "pause":
                out.pause()
                aec.hold(t)
            elif kind == "resume":
                out.resume()
                aec.release(t)
            elif kind == "stop":
                out.stop(rid)
                aec.stop(rid, t)
                tl.stop(rid, t)

    def report(msg):
        rid = int(msg.get("id", -1))
        if msg.get("event") == "start" and rid in out.pending:
            p = out.pending[rid]
            t0 = p["sent_at"] + max(0.0, float(msg.get("lag_ms", 0.0))) / 1000.0
            aec.start(rid, t0)
            tl.start(rid, t0)
            if gate is not None:
                gate.started(rid, t0, durations[rid])
        if msg.get("event") == "end" and gate is not None:
            gate.ended(rid, time.monotonic())
        out.report(msg)
    hub.on_report = report

    def on_word(w, t_audio, t_delivered):
        words.append((phase["name"], w, t_audio))
        if gate is not None:
            loop.call_soon_threadsafe(lambda: act(gate.on_word(w, t_audio)))
    live = LiveWords(Kyutai().session(int(sum(secs.values()) / 0.08) + 2000), on_word=on_word)

    def on_audio(pcm: bytes):
        nonlocal gate
        t = time.monotonic()
        if gate is None:
            gate = BargeInGate(t)
        y = aec.process(pcm, t)
        live.push(y, t)
        turn.push(y, aec.her(t, len(y)))
        pushed[0] += len(y)
        for tf, r in det.feed(y, t, tl):
            vad.append((tf, r["vad"]))
            act(gate.on_detector(tf, r["p_floor"], r["p_backchannel"]))

    cues = {"A": "PHASE A: stay silent", "B": "PHASE B: only backchannels (mm-hmm, yeah, right) while she talks",
            "C": "PHASE C: interrupt her with real sentences whenever you like"}
    async with make_server(None, port, on_audio=on_audio, speech=hub):
        print(json.dumps({"page": f"http://127.0.0.1:{port}/", "do": "open it and press Microphone"}), flush=True)
        while not (gate is not None and hub.clients):
            await asyncio.sleep(0.2)
        replies = [await asyncio.to_thread(speech.speak, s) for s in STORY]
        k = 0
        for ph in phases:
            phase["name"] = ph
            print(cues[ph], flush=True)
            t_end = time.monotonic() + secs[ph]
            while time.monotonic() < t_end:
                if not out.pending:                     # the next reply once the last one has ended or was stopped
                    r = replies[k % len(replies)]
                    k += 1
                    rid = out.say(r)
                    durations[rid] = len(r["audio"]) / r["fs"]
                    aec.add(rid, r["audio"], r["fs"])
                    tl.add(rid, r["audio"], r["fs"])
                await asyncio.sleep(0.1)
                act(gate.tick(time.monotonic()))
        print("DONE: you may stop talking", flush=True)
        await asyncio.sleep(2.0)
    live.close()
    watching[0] = False
    turn.close()
    mem = {k: round(v, 2) for k, v in mem.items()}

    def onset_before(t):
        """Start of the person-vad >= 0.5 run that holds t (or ends within 0.3 s before it)."""
        vs = [(tf, v) for tf, v in vad if tf <= t]
        i = len(vs) - 1
        while i >= 0 and vs[i][1] < 0.5 and t - vs[i][0] < 0.3:
            i -= 1
        if i < 0 or vs[i][1] < 0.5:
            return None
        while i > 0 and vs[i - 1][1] >= 0.5:
            i -= 1
        return vs[i][0]

    res = {"label": label, "measured_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "phases": {},
           "replies_played": len(out.heard),
           "her_seconds_played": round(sum(h.t_end - h.t_start for h in out.heard), 1),
           "maai": {"frames": len(turn.frames), "expected_frames": pushed[0] // 1600,
                    "frame_gap_s_p50_p99": [round(float(np.percentile(np.diff(maai_t), q)), 3) for q in (50, 99)]
                    if len(maai_t) > 2 else None},
           "peak_memory_gb": mem}
    for ph in phases:
        ev = [e for e in events if e[0] == ph]
        stops = [e for e in ev if e[1] == "stop"]
        lat = [round(e[3] - o, 3) for e in stops if (o := onset_before(e[3])) is not None]
        res["phases"][ph] = {"seconds": secs[ph], "pauses": sum(e[1] == "pause" for e in ev),
                             "resumes": sum(e[1] == "resume" for e in ev), "stops": len(stops),
                             "words_heard": sum(w[0] == ph for w in words),
                             "stop_latency_s_from_onset": lat,
                             "stop_latency_s_p50": round(float(np.median(lat)), 3) if lat else None}
    return res


def main(argv=None) -> int:
    from engine.boundary.server import PORT
    from engine.config import operator as op
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--label", required=True)
    a.add_argument("--port", type=int, default=PORT)
    a.add_argument("--phases", default="ABC")
    a.add_argument("--a-s", type=float, default=60.0)
    a.add_argument("--b-s", type=float, default=60.0)
    a.add_argument("--c-s", type=float, default=120.0)
    x = a.parse_args(argv)
    import faulthandler
    import signal
    faulthandler.register(signal.SIGUSR1, all_threads=True)          # kill -USR1 <pid> prints where it waits
    op.require("downloads_approved", "conversation_language", "hub_offline_after_download")
    res = asyncio.run(run(x.port, x.label, x.phases, {"A": x.a_s, "B": x.b_s, "C": x.c_s}))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{x.label}.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
