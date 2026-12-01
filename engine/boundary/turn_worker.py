"""The turn-taking model's worker (D181 step 1, B2; research/build/timing-model.md): MaAI 2-channel VAP in its own
environment (~/affect-models/runtime/timing/.venv, maai 0.2.28), never in the engine's. Only numpy and maai are
imported here.

Channel 1 is the person (the mic after echo cancellation, engine/boundary/aec.py); channel 2 is her own speech as it
plays. Model: mode "vap", lang "en_kyoto" (MIT; never trained on Seamless), CPC encoder, 10 Hz, 20-s context, the
standard (not noise-robust) 2-channel variant; the weights come from the runtime's own Hugging Face cache.

Protocol, one process per session (engine/boundary/turn.py starts it):
- stdin, binary: b"A" + uint32 n (little-endian) + n float32 for ch1 + n float32 for ch2, 16 kHz, any n.
  b"Q" ends the process.
- stdout, one JSON object per line: {"ready": true, "variant": ...} once loaded, then one per model frame:
  {"i": frame, "p_now": [ch1, ch2], "p_future": [ch1, ch2], "vad": [ch1, ch2]}.
"""
from __future__ import annotations

import json
import os
import struct
import sys
from pathlib import Path

import numpy as np

HOME = Path.home() / "affect-models" / "runtime" / "timing"


def _pair(x) -> list:
    a = np.asarray(x, dtype=float).reshape(-1)
    return [round(float(v), 4) for v in a[:2]]


def main() -> int:
    out = os.fdopen(os.dup(1), "w")          # the protocol's own stdout; maai prints its notices to fd 1,
    os.dup2(2, 1)                            # which now goes to stderr
    sys.stdout = sys.stderr
    os.environ.setdefault("HF_HOME", str(HOME / "hf"))
    os.environ.setdefault("HF_HUB_OFFLINE", "1")
    os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")
    from maai import Maai, MaaiInput
    m = Maai(mode="vap", lang="en_kyoto", frame_rate=10, context_len_sec=20, audio_ch1=MaaiInput.Chunk(),
             audio_ch2=MaaiInput.Chunk(), device="cpu", model_type="normal", mc=False,
             cpc_model=str(HOME / "cpc" / "60k_epoch4-d0f474de.pt"), cache_dir=str(HOME / "hf"))
    out.write(json.dumps({"ready": True, "variant": getattr(m, "variant", None)}) + "\n")
    out.flush()
    inp = sys.stdin.buffer
    i = 0
    while True:
        tag = inp.read(1)
        if tag in (b"", b"Q"):
            return 0
        (n,) = struct.unpack("<I", inp.read(4))
        x = np.frombuffer(inp.read(8 * n), dtype="<f4")
        m.process(x[:n].astype(np.float32), x[n:].astype(np.float32))
        while not m.result_dict_queue.empty():
            r = m.result_dict_queue.get_nowait()
            out.write(json.dumps({"i": i, "p_now": _pair(r.get("p_now", [0, 0])),
                                  "p_future": _pair(r.get("p_future", [0, 0])), "vad": _pair(r.get("vad", [0, 0]))})
                      + "\n")
            i += 1
        out.flush()


if __name__ == "__main__":
    sys.exit(main())
