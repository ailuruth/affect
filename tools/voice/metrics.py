"""UTMOS and WER for the WAVs one run of research/voice/harness/run.py wrote (research/voice/report.md). Runs in the metrics
environment (~/affect-models/voice/envs/metrics).

    python tools/voice/metrics.py DIR

Per file, each model used as its authors publish it:
- utmos: UTMOS22 strong learner (SpeechMOS, tarepan/SpeechMOS v1.2.0), predicted MOS on 1-5.
- wer: Whisper large-v3-turbo (mlx-community port) transcript against the line, both through Whisper's
  EnglishTextNormalizer, jiwer WER.
Expressive features (laughter, sighs, breaths, style control) come from each model's published
documentation, not from audio (operator decision of 2026-12-01). Writes DIR/metrics.json (per file, and the mean of
each metric per mode).
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

import numpy as np

VOICE = Path.home() / "affect-models" / "voice"
os.environ.setdefault("HF_HOME", str(VOICE / "hf"))
os.environ.setdefault("TORCH_HOME", str(VOICE / "hf" / "torch"))

ASR = "mlx-community/whisper-large-v3-turbo"


class Scorer:
    def __init__(self):
        import torch
        from whisper_normalizer.english import EnglishTextNormalizer
        self.torch = torch
        self.norm = EnglishTextNormalizer()
        self.mos = torch.hub.load("tarepan/SpeechMOS:v1.2.0", "utmos22_strong", trust_repo=True).eval()

    def score(self, path: Path, text: str | None) -> dict:
        import jiwer
        import librosa
        import mlx_whisper
        x16 = librosa.load(path, sr=16000)[0]
        with self.torch.no_grad():
            out = {"dur": len(x16) / 16000,
                   "utmos": float(self.mos(self.torch.from_numpy(x16)[None], 16000)[0])}
        if text:
            hyp = mlx_whisper.transcribe(str(path), path_or_hf_repo=ASR, language="en")["text"]
            r, h = self.norm(text), self.norm(hyp)
            out |= {"asr": hyp, "wer": float(jiwer.wer(r, h)) if r.strip() else None}
        return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("dir", type=Path)
    a = ap.parse_args()
    files = {}
    for rec in sorted(a.dir.glob("*.json")):
        if rec.name != "metrics.json":
            r = json.loads(rec.read_text())
            files |= {fn: info | {"mode": r["mode"]} for fn, info in r.get("files", {}).items()}
    sc = Scorer()
    rows = {fn: info | sc.score(a.dir / fn, info.get("text")) for fn, info in sorted(files.items())}
    summary = {}
    for mode in sorted({r["mode"] for r in rows.values()}):
        rs = [r for r in rows.values() if r["mode"] == mode]
        summary[mode] = {k: float(np.mean([r[k] for r in rs if r.get(k) is not None]))
                         for k in ("utmos", "wer") if any(r.get(k) is not None for r in rs)}
    (a.dir / "metrics.json").write_text(json.dumps({"summary": summary, "files": rows}, indent=1))
    print(json.dumps(summary))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
