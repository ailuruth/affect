"""Ming-3.0-tts-0.5B through its reference implementation (github.com/inclusionAI/Ming-3.0-tts, ming_tts.py, MIT),
bf16 weights as released, with text normalization off (it needs pynini; the test lines hold no numbers). Clones
af_bella as upstream does: reference clip, transcript and CAM++ speaker embedding (`use_spk_emb=True`). Tasks and
controls as upstream's recipes use them: TTS with inline tags on the full clone, EMOTION through the embedding
alone. Does not stream.
One shim, no code change: the released code wraps inference in torch.autocast(device_type="cuda") to cast fp32
activations to the bf16 weights. Off CUDA that autocast is disabled, and both MPS ("'mps.add' op requires the same
element type") and CPU ("mat1 and mat2 must have the same dtype") refuse the mixed operation. The shim points that
autocast at the device in use (MING_DEVICE, default mps)."""
import os
import sys
from pathlib import Path

import numpy as np

SRC = Path(os.environ.get("MING_DIR", Path.home() / "affect-models" / "voice" / "src" / "Ming-3.0-tts"))
_T = {}
exec((Path(__file__).resolve().parents[1] / "texts.py").read_text(), _T)
STYLE_TEXTS = set(_T["STYLES"].values())
TEXT = {"laughing": "[Laughter] Oh no, you didn't! That's the funniest thing I've heard all week. [Laughter]",
        "tired": "It's been such a long day. [Sigh] I think [Breathing] I just need to sit quietly for a while."}
# A tag at the very start of a cloned line stops the model after 0.3 s, in the reference code as in the port
# ([Sigh], [Breathing]; research/voice/report.md); mid-line it renders.
# Upstream's recipes: inline tags belong to the TTS task (clip + transcript + embedding, no captions); EMOTION and
# BASIC captions clone through the speaker embedding alone (README "Emotion" example: no prompt_text).
TASK = {"warm": ("EMOTION", {"emotion": "高兴"})}


class Voice:
    def __init__(self, device=None, ref=None):
        import torch
        dev = os.environ.get("MING_DEVICE", "mps")
        cuda_autocast = torch.autocast

        def autocast(device_type, *a, **k):
            return cuda_autocast(dev if device_type == "cuda" else device_type, *a, **k)
        torch.autocast = autocast
        sys.path.insert(0, str(SRC))
        from ming_tts import MingTTS
        self.ref = ref
        self.tts = MingTTS("inclusionAI/Ming-3.0-tts-0.5B", device=dev, text_normalization=False)
        self.fs = int(self.tts.sample_rate)

    def say(self, text, style="neutral"):
        task, controls = TASK.get(style, ("TTS", None))
        wav = self.tts.synthesize(task=task, text=TEXT.get(style, text) if text in STYLE_TEXTS else text,
                                  language_id="English", controls=controls, prompt_wav_path=self.ref,
                                  prompt_text=None if controls else _T["REFERENCE"], use_spk_emb=True)
        return np.asarray(wav.float().cpu()).ravel()
