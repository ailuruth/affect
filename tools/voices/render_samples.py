"""The Q1 listening samples (M5): the same English sentences in every English Kokoro voice, written to
research/build/voices/<voice>.wav (24 kHz) for the operator to listen to on his Mac. The audio files stay out of
git; research/build/voices/README.md lists them.

Kokoro-82M (Apache-2.0) and its voices load from ~/affect-models/kokoro_82m only, each file checked against
models.lock (A17), with the model hub offline. Run (after `uv sync --extra voice-samples` and
`python -m tools.week0.download_models --voice-samples`):
    uv run python -m tools.voices.render_samples
"""
from __future__ import annotations

import os
import sys
import wave
from pathlib import Path

import numpy as np

from engine.invariants.asserts import check_a17_model

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "research" / "build" / "voices"
MODEL = Path(os.environ.get("AFFECT_MODELS_DIR", Path.home() / "affect-models")) / "kokoro_82m"
RATE = 24000
GAP_S = 0.6


def voices() -> list:
    return sorted(p.stem for p in (MODEL / "voices").glob("*.pt") if p.stem[:1] in ("a", "b"))


def main() -> int:
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
    for p in [MODEL / "config.json", MODEL / "kokoro-v1_0.pth", *sorted((MODEL / "voices").glob("*.pt"))]:
        check_a17_model(p)
    from kokoro import KModel, KPipeline
    model = KModel(repo_id="hexgrad/Kokoro-82M", config=str(MODEL / "config.json"),
                   model=str(MODEL / "kokoro-v1_0.pth")).eval()
    pipes = {c: KPipeline(lang_code=c, repo_id="hexgrad/Kokoro-82M", model=model) for c in ("a", "b")}
    sentences = [s for s in (OUT / "sentences.txt").read_text().splitlines() if s.strip()]
    gap = np.zeros(int(GAP_S * RATE), dtype=np.float32)
    rows = []
    for v in voices():
        parts = []
        for s in sentences:
            for res in pipes[v[0]](s, voice=str(MODEL / "voices" / f"{v}.pt")):
                parts += [np.asarray(res.audio, dtype=np.float32), gap]
        x = np.concatenate(parts)
        with wave.open(str(OUT / f"{v}.wav"), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(RATE)
            w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
        rows.append((v, len(x) / RATE))
        print(f"{v}: {len(x) / RATE:.1f} s", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
