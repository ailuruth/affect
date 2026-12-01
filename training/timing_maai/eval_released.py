"""A released state dict (e.g. MaAI's MIT vap_en_kyoto 10 Hz) wrapped as a Lightning checkpoint of MaAI's own
VAPModel, so evaluation.py scores it on exactly the windows and events it scores the fine-tuned model on.
Run with MaAI train/ on PYTHONPATH.
    python eval_released.py --released vap_state_dict_en_kyoto_10hz_20000msec.pt --cpc 60k_epoch4-d0f474de.pt --out base.ckpt
"""
import argparse
import json
import sys

import pytorch_lightning as pl
import torch

from events import EventConfig
from model import VapConfig
from train import OptConfig, VAPModel


def main() -> int:
    a = argparse.ArgumentParser()
    a.add_argument("--released", required=True)
    a.add_argument("--cpc", required=True)
    a.add_argument("--frame-hz", type=int, default=10)
    a.add_argument("--out", required=True)
    x = a.parse_args()
    conf = VapConfig(frame_hz=x.frame_hz, cpc_model_pt=x.cpc)
    ev = EventConfig(frame_hz=x.frame_hz)
    model = VAPModel(conf, opt_conf=OptConfig(), event_conf=ev)
    sd = torch.load(x.released, map_location="cpu")
    missing, unexpected = model.load_state_dict(sd, strict=False)
    torch.save({"state_dict": model.state_dict(), "pytorch-lightning_version": pl.__version__,
                "hyper_parameters": {"conf": conf, "opt_conf": OptConfig(), "event_conf": ev}}, x.out)
    print(json.dumps({"missing": list(missing), "unexpected": list(unexpected)}))
    return 1 if [k for k in missing if k.startswith(("encoder.", "ar", "va_classifier", "vap_head"))] else 0


if __name__ == "__main__":
    sys.exit(main())
