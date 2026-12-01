"""The best Lightning checkpoint of a run -> a tensors-only state dict in the released vap_state_dict_*.pt layout, so
maai's runtime loads it with Maai(local_model=...). Run with MaAI train/ on PYTHONPATH (the checkpoint pickles its
config classes). Checks the key set against the released file it started from.
    python export_state_dict.py --run /out/run --released vap_state_dict_en_kyoto_10hz_20000msec.pt --out model.pt
"""
import argparse
import glob
import json
import re
import sys

import torch


def main() -> int:
    a = argparse.ArgumentParser()
    a.add_argument("--run", required=True)
    a.add_argument("--released", required=True)
    a.add_argument("--out", required=True)
    x = a.parse_args()
    ckpts = glob.glob(f"{x.run}/*-epoch*-val_*.ckpt")
    if not ckpts:
        raise SystemExit(f"no checkpoint in {x.run}")
    best = min(ckpts, key=lambda p: float(re.search(r"val_([0-9.]+)\.ckpt$", p).group(1)))
    ck = torch.load(best, map_location="cpu")
    sd = {k: v.detach().clone() for k, v in ck["state_dict"].items() if isinstance(v, torch.Tensor)}
    ref = torch.load(x.released, map_location="cpu")
    missing = sorted(set(ref) - set(sd))
    extra = sorted(set(sd) - set(ref))
    torch.save(sd, x.out)
    print(json.dumps({"best": best, "tensors": len(sd), "missing_vs_released": missing, "extra_vs_released": extra}))
    return 1 if [k for k in missing if not k.startswith("zero_shot.")] else 0


if __name__ == "__main__":
    sys.exit(main())
