"""Kokoro-82M, voice af_bella: the live voice (D116), as the baseline. Raw Kokoro output, without the engine's WORLD
re-rendering. Weights from ~/affect-models/kokoro_82m. No style control: every style is the same voice."""
import os
from pathlib import Path

import numpy as np

DIR = Path.home() / "affect-models" / "kokoro_82m"


class Voice:
    fs = 24000

    def __init__(self, device="cpu", ref=None):
        os.environ["HF_HUB_OFFLINE"] = "1"
        from kokoro import KModel, KPipeline
        m = KModel(repo_id="hexgrad/Kokoro-82M", config=str(DIR / "config.json"),
                   model=str(DIR / "kokoro-v1_0.pth")).to(device).eval()
        self.pipe = KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M", model=m)
        self.voice = str(DIR / "voices" / "af_bella.pt")

    def stream(self, text, style="neutral"):
        for r in self.pipe(text, voice=self.voice):
            yield np.asarray(r.audio, np.float32)

    def say(self, text, style="neutral"):
        return np.concatenate(list(self.stream(text, style)))
