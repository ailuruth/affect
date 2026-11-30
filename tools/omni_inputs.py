"""Synthetic inputs for the MiniCPM-o measurement (tools/omni_measure.py): no microphone, no recordings, no person.
Kokoro (the engine's own, A17-checked) renders (1) the reference voice for the layer, in the operator's chosen voice
(Q1: af_bella), and (2) a user stream in a different Kokoro voice: questions separated by silent pauses, ending in
silence, so the layer's speaking decisions after a pause and its response latency can be timed. WAVs go outside the
repository (~/affect-models/runtime/omni_inputs/); .wav is never committed.
    uv run python -m tools.omni_inputs
"""
from __future__ import annotations

import json
import os
import sys
import wave
from pathlib import Path

import numpy as np

from engine.invariants.asserts import check_a17_model

MODEL = Path.home() / "affect-models" / "kokoro_82m"
OUT = Path.home() / "affect-models" / "runtime" / "omni_inputs"
RATE = 24000
REF_VOICE = "af_bella"
USER_VOICE = "am_michael"
REF_TEXT = ("I usually walk to the market on Saturday mornings. The bread there is still warm, "
            "and the people at the stalls know my name.")
USER_TURNS = ["Hi, can you hear me all right?",
              "I was thinking about learning to cook something new this week. Where would you start?",
              "Hmm, that sounds good. What would I need to buy for it?",
              "Okay. And how long does it usually take?"]
PAUSE_S = 6.0
TAIL_S = 10.0


def write(path: Path, x: np.ndarray) -> None:
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


def stimulus(turns: list, render, pause_s: float = PAUSE_S, tail_s: float = TAIL_S) -> tuple:
    """(audio, [(turn_start_s, turn_end_s)]): turns with silent pauses between and a silent tail."""
    parts, marks, t = [], [], 0.0
    for i, s in enumerate(turns):
        a = render(s)
        marks.append((round(t, 3), round(t + len(a) / RATE, 3)))
        parts.append(a)
        t += len(a) / RATE
        gap = tail_s if i == len(turns) - 1 else pause_s
        parts.append(np.zeros(int(gap * RATE), np.float32))
        t += gap
    return np.concatenate(parts), marks


def main() -> int:
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
    for p in (MODEL / "config.json", MODEL / "kokoro-v1_0.pth", MODEL / "voices" / f"{REF_VOICE}.pt",
              MODEL / "voices" / f"{USER_VOICE}.pt"):
        check_a17_model(p)
    from kokoro import KModel, KPipeline
    model = KModel(repo_id="hexgrad/Kokoro-82M", config=str(MODEL / "config.json"),
                   model=str(MODEL / "kokoro-v1_0.pth")).eval()
    pipe = KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M", model=model)

    def render(text: str, voice: str) -> np.ndarray:
        return np.concatenate([np.asarray(r.audio, np.float32) for r in pipe(text, voice=str(MODEL / "voices" / f"{voice}.pt"))])

    OUT.mkdir(parents=True, exist_ok=True)
    ref = render(REF_TEXT, REF_VOICE)
    write(OUT / "ref_af_bella.wav", ref)
    x, marks = stimulus(USER_TURNS, lambda s: render(s, USER_VOICE))
    write(OUT / "user_turns.wav", x)
    (OUT / "user_turns.json").write_text(json.dumps({"rate": RATE, "turns": marks, "voice": USER_VOICE}))
    print(json.dumps({"ref_s": round(len(ref) / RATE, 2), "user_s": round(len(x) / RATE, 2), "turns": marks}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
