"""Vui Nano 1.1 (Fluxions, 305M, Apache-2.0) through its own package `vui-tts`, whose Engine() runs the MLX backend
on Apple silicon (int8 weights by default). Voice cloned from the af_bella reference: its Qwen-codec codes and its
transcript prefill the row once, and row.rewind() returns to that prompt before every line. Expression: inline tags
from docs/prompting.md ([breath], [laugh], [sigh], [gasp], [cough], [hesitate]), written as that guide says (laugh
mid-sentence, tags never touching punctuation).
VUI_REF_CODES: the reference's codes precomputed by tools/voice/vui_ref_codes.py, so the torch encoder never loads in
this process."""
import os

import numpy as np

_T = {}
exec((__import__("pathlib").Path(__file__).resolve().parents[1] / "texts.py").read_text(), _T)
STYLE_TEXTS = set(_T["STYLES"].values())
TEXT = {"laughing": "Oh no, you didn't! That's [laugh] the funniest thing I've heard all week.",
        "tired": "[sigh] It's been such a long day. [breath] I think I just need to sit quietly for a while.",
        "warm": "[hesitate] I'm really glad you came back today. I was hoping you would."}


class Voice:
    fs = 24000

    def __init__(self, device=None, ref=None):
        import vui  # noqa: F401  (preloads the ffmpeg libraries torchcodec opens)
        import soundfile as sf
        import torch
        from julius.resample import resample_frac
        from vui.engine import Engine, GenConfig, Segment
        from vui.qwen_codec import SAMPLE_RATE, QwenCodecEncoder
        from _mlx import cap_mlx_cache
        cap_mlx_cache()
        self.cfg = GenConfig(temperature=0.7, max_secs=20)
        self.engine = Engine(max_rows=1)
        self.engine.set_conditioning()
        self.row = self.engine.new_row()
        if os.environ.get("VUI_REF_CODES"):
            prompt = torch.from_numpy(np.load(os.environ["VUI_REF_CODES"]))
        else:
            x, sr = sf.read(ref, dtype="float32")
            w = resample_frac(torch.from_numpy(x)[None], sr, SAMPLE_RATE)
            enc = QwenCodecEncoder.from_pretrained().to("cpu").float().eval()
            with torch.inference_mode():
                prompt = enc.encode(w.float().unsqueeze(0))[0, : self.engine.Q].T.long()
            del enc
        self.row.prefill([Segment(_T["REFERENCE"], prompt)])

    def _text(self, text, style):
        return TEXT.get(style, text) if text in STYLE_TEXTS else text

    def stream(self, text, style="neutral"):
        self.row.rewind()
        for frame in self.row.stream(self._text(text, style), self.cfg):
            yield np.asarray(frame.squeeze().cpu().float() if hasattr(frame, "cpu") else frame,
                             np.float32).ravel()

    def say(self, text, style="neutral"):
        return np.concatenate(list(self.stream(text, style)))
