"""The scripted 10-minute full-load session for the M1 timing checks (spec §6: "full load" = every process of §2.1
running, with a scripted 10-min session).

What runs today: the M4 offline core (factual and shadow runs, ledger, assertions) stepped in real time at 30 Hz on
a scripted synthetic partner with scripted utterances (`core`), in its own process; with `--with-models` (after Q34
items 4, 5 and 10) also the two recognisers looping over a synthetic noise buffer (`asr_stream`, `asr_utterance`).
The other §2.1 processes (`voice`, `tts`, `omega`, the page) are added here as they are built (M2, M5, M6); each
check records the components that were running, so a number measured under a partial load says so.

Start it in its own Terminal window, then run the checks in another:
    uv run python -m tools.week0.load_session [--seconds 600] [--with-models]
It stops by itself after the session (or on Ctrl-C) and stops its worker processes.
"""
from __future__ import annotations

import json
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

from tools.week0 import common


def scripted_core(seconds: float, fs: float = 30.0) -> None:
    """The engine core in real time: one scripted partner (slow level changes and bursts), one utterance every
    8 s and one own reply every 13 s."""
    import numpy as np
    from engine.routes.learned_t import Learned, randomise_for_trace
    from engine.shadow.shadow import Frame, ShadowPair
    from engine.state.body import Session
    from engine.state.types import Utterance, heard_at_playback
    r = np.random.default_rng(0)
    N = 33
    pair = ShadowPair(Session(K=0.6), np.full(N + 3, 0.1), randomise_for_trace(Learned(), 5), fs=fs)
    t0 = time.perf_counter()
    n = 0
    while True:
        t = n / fs
        if t >= seconds:
            return
        u = np.clip(0.1 + 0.05 * np.sin(2 * np.pi * 0.02 * t + np.arange(N)) + 0.02 * r.standard_normal(N), -1, 1)
        if n % int(8 * fs) == int(4 * fs):
            pair.push_utterance(Utterance("him", (), "some scripted words", t, "some scripted words"))
        if n % int(13 * fs) == int(6 * fs):
            pair.push_own_heard(heard_at_playback(["a", "scripted", "reply"], [t - 0.6, t - 0.3, t], "statement", t - 0.9))
        pair.step(Frame.from_u(t, u))
        n += 1
        delay = t0 + n / fs - time.perf_counter()
        if delay > 0:
            time.sleep(delay)


def asr_loop(kind: str, seconds: float) -> None:
    """A recogniser fed synthetic noise (no recording) the way a session feeds it. Kyutai: one continuous stream,
    one 80-ms frame every 80 ms. Whisper: one 10-s utterance every 10 s. The first version ran 10-s buffers back
    to back (about three times a session's demand) and gave Kyutai a new stream every 10 s, which grew its memory
    to 7 GB in 8 minutes on the operator's Mac (D110, D111)."""
    import numpy as np
    from tools.week0 import asr_common
    t_end = time.time() + seconds
    rng = np.random.default_rng(1)
    if kind == "asr_utterance":
        rec = asr_common.utterance_recogniser()
        audio = (0.01 * rng.standard_normal(16000 * 10)).astype(np.float32)
        while time.time() < t_end:
            t0 = time.time()
            rec(audio)
            time.sleep(max(0.0, 10.0 - (time.time() - t0)))
        return
    feed = asr_common.stream_recogniser().session(int(seconds / asr_common.FRAME_S) + 10)
    frame = (0.01 * rng.standard_normal(1920)).astype(np.float32)
    t0, n = time.time(), 0
    while time.time() < t_end:
        feed(frame)
        n += 1
        time.sleep(max(0.0, t0 + n * asr_common.FRAME_S - time.time()))


TIMING_PY = Path.home() / "affect-models" / "runtime" / "timing" / ".venv" / "bin" / "python"


def tts_loop(seconds: float) -> None:
    """The voice (M5): Kokoro in the operator's chosen voice (engine/output/tts.py), one reply every 13 s, as the
    scripted core's own reply rate."""
    from engine.output.tts import CALIBRATION_TEXT, Speech
    sp = Speech()
    t_end = time.time() + seconds
    while time.time() < t_end:
        t0 = time.time()
        sp.speak(CALIBRATION_TEXT)
        time.sleep(max(0.0, 13.0 - (time.time() - t0)))


def main(argv=None) -> int:
    p = common.parser(__doc__)
    p.add_argument("--seconds", type=float, default=600.0)
    p.add_argument("--with-models", action="store_true", help="also load the two recognisers (Q34 items 4, 5, 10)")
    p.add_argument("--with-pool", action="store_true",
                   help="also three idle warm Claude Code processes, as the pool keeps them (never sent a message)")
    p.add_argument("--with-tts", action="store_true", help="also the voice: Kokoro, one reply every 13 s (M5)")
    p.add_argument("--with-timing", action="store_true",
                   help="also the timing model (D161): MaAI in its own environment, fed at real-time pace")
    p.add_argument("--worker", choices=("core", "asr_stream", "asr_utterance", "tts"), help=argparse_hidden())
    args = p.parse_args(argv)
    if args.worker == "core":
        scripted_core(args.seconds)
        return 0
    if args.worker == "tts":
        tts_loop(args.seconds)
        return 0
    if args.worker:
        asr_loop(args.worker, args.seconds)
        return 0
    components = ["core"]
    if args.with_models:
        common.require_approval("downloads_approved", "conversation_language", "hub_offline_after_download")
        components += ["asr_stream", "asr_utterance"]
    env = dict(os.environ, HF_HUB_OFFLINE="1", HF_HUB_DISABLE_TELEMETRY="1")
    procs = [subprocess.Popen([sys.executable, "-m", "tools.week0.load_session", "--worker", c,
                               "--seconds", str(args.seconds)], cwd=common.ROOT, env=env) for c in components]
    if args.with_tts:
        procs.append(subprocess.Popen([sys.executable, "-m", "tools.week0.load_session", "--worker", "tts",
                                       "--seconds", str(args.seconds)], cwd=common.ROOT, env=env))
        components.append("tts")
    if args.with_timing:
        if not TIMING_PY.exists():
            raise common.Refused(f"no timing-model environment at {TIMING_PY} (research/build/timing-model.md)")
        procs.append(subprocess.Popen([str(TIMING_PY), str(common.ROOT / "tools" / "timing_measure.py"), "--realtime",
                                       "--seconds", str(args.seconds)], cwd=common.ROOT, env=env,
                                      stdout=subprocess.DEVNULL))
        components.append("timing_maai")
    if args.with_pool:
        procs += idle_pool(pool_size())
        components.append(f"claude_pool_idle_{pool_size()}")
    stop = {"now": False}
    signal.signal(signal.SIGTERM, lambda *a: stop.update(now=True))
    t_end = time.time() + args.seconds
    print(f"load session: {'+'.join(components)} for {args.seconds:.0f} s (Ctrl-C to stop)")
    try:
        while time.time() < t_end and not stop["now"] and all(pr.poll() is None for pr in procs):
            hb = {"t": time.time(), "components": components, "pids": [os.getpid()] + [pr.pid for pr in procs],
                  "ends": t_end}
            common.write_heartbeat(hb)
            time.sleep(1.0)
    except KeyboardInterrupt:
        pass
    finally:
        for pr in procs:
            if pr.poll() is None:
                pr.terminate()
        for pr in procs:
            try:
                pr.wait(timeout=5)
            except subprocess.TimeoutExpired:
                pr.kill()
        try:
            common.HEARTBEAT.unlink()
        except OSError:
            pass
    # a stopped worker reports -15 (Python) or 143 = 128 + 15 (a CLI that handles SIGTERM itself, e.g. the pool)
    bad = [pr.returncode for pr in procs if pr.returncode not in (0, -signal.SIGTERM, 128 + signal.SIGTERM)]
    print("load session ended" + (f" (a worker exited with {bad})" if bad else ""))
    return 1 if bad else 0


def pool_size() -> int:
    from engine.config import operator as op
    return int(op.SWITCHES["pool_size"].value)


def idle_pool(n: int) -> list:
    """n warm forks as the omega pool keeps them: the CLI started with the engine's isolation flags and stream-json
    input, idle on stdin. No message is ever written, so no model call is made; they are stopped with the session."""
    import tempfile
    from engine.config import operator as op
    from engine.omega import isolation
    from engine.omega import lines as L
    common.require_approval("claude_test_calls_m1")
    cli = common.require_tool("claude", "install Claude Code first")
    work = Path(tempfile.mkdtemp(prefix="affect-pool-", dir=common.WEEK0_DIR))
    cfg = isolation.OmegaConfig.from_operator(cli, work, common.WEEK0_DIR / "pool_state")
    argv = isolation.command(cfg, L.instruction(), None)
    env = isolation.environment(cfg)
    return [subprocess.Popen(argv, cwd=work, env=env, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
                             stderr=subprocess.DEVNULL) for _ in range(n)]


def argparse_hidden():
    import argparse
    return argparse.SUPPRESS


if __name__ == "__main__":
    sys.exit(main())
