"""D181 step 1, sub-step 0 (research/pipelines/adopt-live-audio-chain.md, "Measure first"): how much of her own voice
reaches the engine's /audio through Chrome on this Mac, with nobody else speaking.

The boundary page (web/app.js; ?aec=0 turns the browser's echo cancellation off for the comparison) sends its mic
to /audio as it does in a session. After a quiet stretch (the noise floor), she speaks a few Kokoro sentences
(engine/output/tts.py) through /speech, and the page's start report places each one on the engine clock
(engine/output/speech_out.py). Kept, numbers only (Principle 7; no audio is written):
- the mic's level in the quiet stretch and while she speaks, in dBFS per 20-ms frame;
- the coupling: mic level minus her output level, on frames where her output is active, after the bulk delay
  (the lag that best lines up the two 100-ms energy envelopes, 0-500 ms);
- Kyutai STT words (the live recogniser, engine/boundary/asr/live.py) whose audio time falls while she speaks or
  within 0.5 s after: each would be a false barge-in under the gate D181 adopts.
    uv run python -m tools.echo_check --label chrome-aec      # page URL printed; press Microphone on it
    uv run python -m tools.echo_check --label chrome-noaec    # the same page with ?aec=0
With --server-aec, every /audio frame also goes through the engine's AEC3 (engine/boundary/aec.py, her PCM as the
reference) and Kyutai hears the AEC3 output, as the D181 chain does; both signals are analysed, and the echo
return loss enhancement (ERLE: mic level minus AEC3 output level on her active frames) is reported.
With --maai, the turn-taking model (engine/boundary/turn.py: MaAI vap en_kyoto, 10 Hz) hears, after the run, the mic
(and with --server-aec also the AEC3 output) as the person's channel and her speech as her own; reported per input:
its person-vad while only she speaks (her own voice read as the person's) and in the quiet stretch.
With --bsd, the barge-in gate's first signal (engine/boundary/backchannel.py) hears the same inputs with her timeline
as its bot state; reported: its p(floor) while only she speaks (a floor-take read from her echo) against the card's
0.7 threshold.
"""
from __future__ import annotations

import argparse
import asyncio
import json
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research" / "build" / "echo"
RATE = 16000
FRAME = 320                       # 20 ms
TAIL_S = 0.5
SENTENCES = (
    "I was thinking about what you said yesterday, and I think you were right about the garden.",
    "The light changes so quickly this time of year, doesn't it?",
    "Tell me more about the trip. Where did you stay the first night?",
    "That sounds like a lot to carry on your own. How are you holding up?",
    "We could try the other road next time, the one along the river.",
)


def db(x: np.ndarray) -> float:
    return float(10 * np.log10(np.mean(np.square(x, dtype=np.float64)) + 1e-12))


def envelope(x: np.ndarray, hop: int) -> np.ndarray:
    n = len(x) // hop
    return np.array([db(x[i * hop:(i + 1) * hop]) for i in range(n)])


def bulk_delay(mic: np.ndarray, ref: np.ndarray, max_s: float = 0.5, hop_s: float = 0.01) -> float:
    """Lag (s, mic after ref) maximising the correlation of the two energy envelopes."""
    hop = int(hop_s * RATE)
    m, r = envelope(mic, hop), envelope(ref, hop)
    n = min(len(m), len(r))
    m, r = m[:n] - m[:n].mean(), r[:n] - r[:n].mean()
    best, lag = -np.inf, 0
    for k in range(int(max_s / hop_s) + 1):
        c = float(np.dot(m[k:], r[:n - k])) / max(1, n - k)
        if c > best:
            best, lag = c, k
    return lag * hop_s


def analyse(mic: np.ndarray, t0: float, ref: np.ndarray, quiet: tuple, plays: list, words: list) -> dict:
    """mic: the 16-kHz signal received, its first sample at engine time t0; ref: her output on the same timeline
    (zeros where she is silent); quiet: (t_a, t_b) of the quiet stretch; plays: [(t_start, t_end)];
    words: [(word, t_audio)]."""
    def idx(t):
        return int(round((t - t0) * RATE))
    q = mic[max(0, idx(quiet[0])):idx(quiet[1])]
    floor = [db(q[i:i + FRAME]) for i in range(0, len(q) - FRAME + 1, FRAME)]
    a, b = idx(plays[0][0]), idx(plays[-1][1] + TAIL_S)
    d = bulk_delay(mic[a:b], ref[a:b])
    k = int(round(d * RATE))
    on, coupling = [], []
    for s0, s1 in plays:
        for i in range(idx(s0), idx(s1) - FRAME + 1, FRAME):
            r = db(ref[i:i + FRAME])
            if r < -40.0:                 # her output active
                continue
            m = db(mic[i + k:i + k + FRAME])
            on.append(m)
            coupling.append(m - r)
    in_play = [w for w, t in words if any(s0 <= t <= s1 + TAIL_S for s0, s1 in plays)]
    in_quiet = [w for w, t in words if quiet[0] <= t <= quiet[1]]
    nf = float(np.median(floor)) if floor else None
    return {
        "noise_floor_dbfs_p50_p90": [round(nf, 1), round(float(np.percentile(floor, 90)), 1)] if floor else None,
        "mic_while_she_speaks_dbfs_p50_p90": [round(float(np.median(on)), 1), round(float(np.percentile(on, 90)), 1)]
        if on else None,
        "echo_above_floor_db_p50": round(float(np.median(on)) - nf, 1) if on and floor else None,
        "coupling_db_p50": round(float(np.median(coupling)), 1) if coupling else None,
        "bulk_delay_s": round(d, 3),
        "active_frames": len(on),
        "words_while_she_speaks": len(in_play),
        "false_barge_ins": sum(1 for s0, s1 in plays if any(s0 <= t <= s1 + TAIL_S for _, t in words)),
        "replies": len(plays),
        "words_in_quiet": len(in_quiet),
    }


def maai_read(person: np.ndarray, her: np.ndarray, t0: float, quiet: tuple, plays: list) -> dict:
    """MaAI's person-vad on 100-ms frames while only she speaks and in the quiet stretch."""
    from engine.boundary.turn import TurnModel
    tm = TurnModel()
    for s in range(0, len(person) - 1600 + 1, 1600):
        tm.push(person[s:s + 1600], her[s:s + 1600])
    time.sleep(2.0)
    tm.close()
    on, qv = [], []
    for f in tm.frames:
        a = int(f["i"] * 1600)
        tc = t0 + (f["i"] + 0.5) * 0.1
        v = f["vad"][0]
        if any(s0 <= tc <= s1 for s0, s1 in plays) and db(her[a:a + 1600]) >= -40.0:
            on.append(v)
        elif quiet[0] <= tc <= quiet[1]:
            qv.append(v)
    def pct(x):
        return [round(float(np.median(x)), 3), round(float(np.percentile(x, 90)), 3)]
    return {"frames": len(tm.frames),
            "person_vad_while_she_speaks_p50_p90": pct(on) if on else None,
            "share_over_0.5_while_she_speaks": round(float(np.mean(np.array(on) > 0.5)), 3) if on else None,
            "person_vad_in_quiet_p50_p90": pct(qv) if qv else None}


def bsd_read(person: np.ndarray, t0: float, replies: list, starts: dict, plays: list) -> dict:
    """The backchannel detector's p(floor) on 20-ms frames while only she speaks."""
    from engine.boundary.backchannel import BackchannelDetector, HerTimeline
    tl = HerTimeline()
    for rid, r in replies:
        tl.add(rid, r["audio"], r["fs"])
        if rid in starts:
            tl.start(rid, starts[rid])
    det = BackchannelDetector()
    res = det.feed(person, t0 + len(person) / RATE, tl)
    on = [r["p_floor"] for t, r in res if any(s0 <= t <= s1 for s0, s1 in plays)]
    if not on:
        return {"frames": len(res)}
    return {"frames": len(res), "p_floor_while_she_speaks_p50_p99_max": [round(float(np.median(on)), 3),
            round(float(np.percentile(on, 99)), 3), round(float(np.max(on)), 3)],
            "frames_over_0.7": int(np.sum(np.array(on) >= 0.7)), "frames_while_she_speaks": len(on)}


async def run(port: int, label: str, quiet_s: float, wait_s: float, server_aec: bool = False,
              maai: bool = False, bsd: bool = False) -> dict:
    from scipy.signal import resample_poly
    from engine.boundary.asr.kyutai import Kyutai
    from engine.boundary.asr.live import LiveWords
    from engine.boundary.server import SpeechHub, make_server
    from engine.output.speech_out import SpeechOut
    from engine.output.tts import Speech

    speech = Speech()
    aec = None
    if server_aec:
        from engine.boundary.aec import LiveAEC
        aec = LiveAEC()
    hub = SpeechHub()
    out = SpeechOut(hub.send)
    starts = {}

    def report(msg):
        if msg.get("event") == "start" and int(msg.get("id", -1)) in out.pending:
            p = out.pending[int(msg["id"])]
            starts[int(msg["id"])] = p["sent_at"] + max(0.0, float(msg.get("lag_ms", 0.0))) / 1000.0
            if aec is not None:
                aec.start(int(msg["id"]), starts[int(msg["id"])])
        out.report(msg)
    hub.on_report = report
    frames, frames_aec, words = [], [], []
    live = LiveWords(Kyutai().session(int((quiet_s + 120) / 0.08) + 100),
                     on_word=lambda w, ta, td: words.append((w, ta)))

    def on_audio(pcm: bytes):
        t = time.monotonic()
        x = np.frombuffer(pcm, dtype="<i2").astype(np.float32) / 32768.0
        frames.append((t, x))
        if aec is not None:
            y = aec.process(pcm, t)
            frames_aec.append((t, y))
            live.push(y, t)
        else:
            live.push(x, t)

    async with make_server(None, port, on_audio=on_audio, speech=hub):
        q = "?aec=0" if "noaec" in label else ""
        print(json.dumps({"page": f"http://127.0.0.1:{port}/{q}", "do": "open it and press Microphone; stay silent"}),
              flush=True)
        t_wait = time.monotonic() + wait_s
        while not (frames and hub.clients):
            if time.monotonic() > t_wait:
                raise SystemExit("no page connected with its microphone on")
            await asyncio.sleep(0.2)
        await asyncio.sleep(1.0)
        quiet = (time.monotonic(), time.monotonic() + quiet_s)
        await asyncio.sleep(quiet_s)
        replies = []
        for text in SENTENCES:
            r = await asyncio.to_thread(speech.speak, text)
            rid = out.say(r)
            if aec is not None:
                aec.add(rid, r["audio"], r["fs"])
            replies.append((rid, r))
            await asyncio.sleep(len(r["audio"]) / r["fs"] + 1.2)
        await asyncio.sleep(1.0)
    live.close()
    t0 = frames[0][0] - len(frames[0][1]) / RATE
    mic = np.concatenate([x for _, x in frames])
    ref = np.zeros_like(mic)
    plays = []
    for rid, r in replies:
        if rid not in starts:
            continue
        y = resample_poly(np.asarray(r["audio"], np.float32), RATE, r["fs"])
        i = int(round((starts[rid] - t0) * RATE))
        j = min(len(ref), i + len(y))
        if 0 <= i < j:
            ref[i:j] = y[:j - i]
            plays.append((starts[rid], starts[rid] + len(y) / RATE))
    if not plays:
        raise SystemExit("no playback start reported by the page")
    res = analyse(mic, t0, ref, quiet, plays, words)
    extra = {}
    if aec is not None:
        y = np.concatenate([v for _, v in frames_aec])[:len(mic)]
        ra = analyse(np.pad(y, (0, len(mic) - len(y))), t0, ref, quiet, plays, words)
        k = int(round(res["bulk_delay_s"] * RATE))
        act = [i for s0, s1 in plays for i in range(int((s0 - t0) * RATE), int((s1 - t0) * RATE) - FRAME + 1, FRAME)
               if db(ref[i:i + FRAME]) >= -40.0]
        erle = [db(mic[i + k:i + k + FRAME]) - db(y[i + k:i + k + FRAME]) for i in act if i + k + FRAME <= len(y)]
        keep = ("noise_floor_dbfs_p50_p90", "mic_while_she_speaks_dbfs_p50_p90", "echo_above_floor_db_p50")
        extra = {"after_server_aec": {kk: ra[kk] for kk in keep},
                 "erle_db_p50_p10": [round(float(np.median(erle)), 1), round(float(np.percentile(erle, 10)), 1)]
                 if erle else None,
                 "kyutai_heard": "the AEC3 output"}
    if maai:
        extra["maai_on_mic"] = maai_read(mic, ref, t0, quiet, plays)
        if aec is not None:
            extra["maai_on_aec3"] = maai_read(np.pad(y, (0, len(mic) - len(y))), ref, t0, quiet, plays)
    if bsd:
        extra["bsd_on_mic"] = bsd_read(mic, t0, replies, starts, plays)
        if aec is not None:
            extra["bsd_on_aec3"] = bsd_read(np.pad(y, (0, len(mic) - len(y))), t0, replies, starts, plays)
    gaps = np.diff([t for t, _ in frames])
    return {"label": label, "measured_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "frames_received": len(frames), "frame_gap_ms_p99": round(float(np.percentile(gaps, 99)) * 1000, 1),
            **res, **extra}


def main(argv=None) -> int:
    from engine.boundary.server import PORT
    from engine.config import operator as op
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--label", required=True, help="e.g. chrome-aec, chrome-noaec (noaec opens the page with ?aec=0)")
    a.add_argument("--port", type=int, default=PORT)
    a.add_argument("--quiet-s", type=float, default=5.0)
    a.add_argument("--wait-s", type=float, default=300.0)
    a.add_argument("--bsd", action="store_true", help="also read the barge-in gate's first signal (after the run)")
    a.add_argument("--maai", action="store_true", help="also read the turn-taking model's person-vad (after the run)")
    a.add_argument("--server-aec", action="store_true",
                   help="run the engine's AEC3 on /audio (Kyutai hears its output)")
    x = a.parse_args(argv)
    op.require("downloads_approved", "conversation_language", "hub_offline_after_download")
    res = asyncio.run(run(x.port, x.label, x.quiet_s, x.wait_s, x.server_aec, x.maai, x.bsd))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{x.label}.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
