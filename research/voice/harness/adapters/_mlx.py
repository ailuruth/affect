"""Shared body of the adapters that run a model through mlx-audio (the maintained Apple MLX port). A subclass sets
REPO (a Hugging Face repo mlx-audio loads) and `style(text, style)`, which returns the text and the model's own
generate() arguments for that style. Streaming uses mlx-audio's own stream=True path with STREAM_S seconds per
chunk.
MLX_CACHE_LIMIT_GB, when set, caps MLX's buffer cache (mx.set_cache_limit); unset, the run is as released."""
import os
from pathlib import Path

import numpy as np

_T = {}
exec((Path(__file__).resolve().parents[1] / "texts.py").read_text(), _T)
REF_TEXT = _T["REFERENCE"]
DESC = ("A young woman in her early twenties with a light, soft, slightly breathy voice, mid-to-high pitch, "
        "relaxed American English, gentle and friendly, natural and conversational.")


def cap_mlx_cache():
    if os.environ.get("MLX_CACHE_LIMIT_GB"):
        import mlx.core as mx
        mx.set_cache_limit(int(float(os.environ["MLX_CACHE_LIMIT_GB"]) * 1e9))


class MlxVoice:
    REPO = None
    STREAM_S = 0.5
    CAN_STREAM = True

    def __init__(self, device=None, ref=None):
        import mlx.core as mx
        from mlx_audio.tts.utils import load_model
        mx.random.seed(0)
        cap_mlx_cache()
        self.ref = ref
        self.model = load_model(self.REPO)
        self.fs = int(self.model.sample_rate)

    def style(self, text, style):
        return text, {}

    def _gen(self, text, style, stream):
        text, kw = self.style(text, style)
        if stream:
            kw = kw | {"stream": True, "streaming_interval": self.STREAM_S}
        for r in self.model.generate(text=text, **kw):
            yield np.asarray(r.audio, np.float32).ravel()

    def stream(self, text, style="neutral"):
        yield from self._gen(text, style, self.CAN_STREAM)

    def say(self, text, style="neutral"):
        return np.concatenate(list(self._gen(text, style, False)))
