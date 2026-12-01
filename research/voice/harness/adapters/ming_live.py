"""The live voice path itself (engine/voice/ming.py: the engine-side client with Kokoro's G2P, plus the Ming worker
process), for the harness's speed run and tools/voice/stack_mem.py. Runs in the engine's environment."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))


class Voice:
    fs = 24000

    def __init__(self, device=None, ref=None):
        from engine.voice.ming import MingSpeech
        self.m = MingSpeech()

    def stream(self, text, style="neutral"):
        for s in self.m.stream(text):
            yield np.asarray(s["audio"], np.float32)

    def say(self, text, style="neutral"):
        return self.m.speak(text)["audio"]
