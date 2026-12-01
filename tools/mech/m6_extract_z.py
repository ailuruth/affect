"""M6's turn-model frame features z (research/mechanism/to-test/state-uptake.md; D168 c): for each splits_v3 train
conversation, stream both people's Seamless audio once (engine/dyads/loader.audio_once: a temporary file, deleted at
once), run MaAI en_kyoto (CPC, MIT, never saw Seamless) through its own MaaiBatch, and keep only z, the joint
transformer output that feeds its prediction head (a forward hook on the transformer; MaAI's own outputs stay
bit-identical), as float16, one row per 100-ms frame. Channel order fixed per conversation: channel 1 = the person with
the lower id (the search session's answer (b); every head on z is slot-specific).
Writes research/data/m6/z/<stratum>/<conversation>.npz (z, end_sample, slot1, slot2), never committed or uploaded.
Resumable (skips conversations already written); stops if the disk room falls below the run's need. Runs in MaAI's own
environment with the repository on PYTHONPATH:
    PYTHONPATH=. ~/affect-models/runtime/timing/.venv/bin/python tools/mech/m6_extract_z.py --stratum naturalistic
"""
from __future__ import annotations

import argparse
import collections
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "research" / "data" / "m6" / "z"
HOME = Path.home() / "affect-models" / "runtime" / "timing"
SR = 16000


def conversations(stratum: str) -> list:
    from engine.dyads import fit_lambda as FL
    paths, _ = FL.train_paths()
    by = collections.defaultdict(list)
    for p in paths:
        if p.parent.parent.name == stratum:
            by[p.stem.rsplit("_P", 1)[0]].append(p)
    return [(k, sorted(v, key=lambda q: q.stem)) for k, v in sorted(by.items()) if len(v) == 2]


def load_16k(path: Path) -> np.ndarray:
    import soundfile as sf
    from scipy.signal import resample_poly
    x, sr = sf.read(str(path), dtype="float32", always_2d=True)
    x = x.mean(1)
    if sr != SR:
        g = np.gcd(int(sr), SR)
        x = resample_poly(x, SR // g, int(sr) // g).astype(np.float32)
    return x


def make_batch():
    os.environ.setdefault("HF_HOME", str(HOME / "hf"))
    os.environ.setdefault("HF_HUB_OFFLINE", "1")
    import maai.models.vap as V
    from maai import MaaiBatch
    cap = {}

    def hook(_m, _i, o):
        cap.setdefault("parts", []).append(o["x"].detach())
    for cls in [c for c in vars(V).values() if isinstance(c, type) and "forward_batch" in vars(c)]:
        orig = cls.forward_batch

        def fb(self, x1, x2, _orig=orig):
            cap["parts"] = []
            h = self.ar.register_forward_hook(hook)
            try:
                res = dict(_orig(self, x1, x2))
            finally:
                h.remove()
            res["z"] = cap["parts"][-1]
            return res
        cls.forward_batch = fb
    return MaaiBatch(mode="vap", lang="en_kyoto", device="cpu", model_type="normal", frame_rate=10,
                     cpc_model=str(HOME / "cpc" / "60k_epoch4-d0f474de.pt"), cache_dir=str(HOME / "hf"))


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--stratum", choices=("naturalistic", "improvised"), required=True)
    a.add_argument("--limit", type=int, default=0, help="stop after this many new conversations (0: all)")
    a.add_argument("--need-gb", type=float, default=6.0, help="stop if disk room falls below this")
    a.add_argument("--shard", default="0/1", help="i/n: this process takes conversations i, i+n, ... (parallel runs)")
    a.add_argument("--threads", type=int, default=4)
    x = a.parse_args(argv)
    import socket
    socket.setdefaulttimeout(120)        # a dropped connection fails the file (logged, retried on the next run), never hangs
    from engine.config import disk
    from engine.dyads import loader as Ld
    import torch
    torch.set_num_threads(x.threads)
    batch = make_batch()
    out_dir = OUT / x.stratum
    out_dir.mkdir(parents=True, exist_ok=True)
    i, n = (int(v) for v in x.shard.split("/"))
    todo = conversations(x.stratum)[i::n]
    done = new = 0
    t0 = time.time()
    for conv, (pa, pb) in todo:
        dst = out_dir / f"{conv}.npz"
        if dst.exists():
            done += 1
            continue
        if disk.room_bytes() < x.need_gb * 1e9:
            print(json.dumps({"stopped": "disk room", "room_gb": round(disk.room_bytes() / 1e9, 2)}), flush=True)
            break
        try:
            with Ld.audio_once(pa.parent.parent.name, pa.parent.name, pa.stem) as fa:
                xa = load_16k(fa)
            with Ld.audio_once(pb.parent.parent.name, pb.parent.name, pb.stem) as fb_:
                xb = load_16k(fb_)
            r = batch.process(xa, xb)
        except Exception as e:                       # one bad file does not stop the run; it is logged and skipped
            print(json.dumps({"conversation": conv, "error": str(e)[:200]}), flush=True)
            continue
        tmp = dst.with_name(dst.stem + ".tmp.npz")
        np.savez(tmp, z=np.asarray(r["z"], dtype=np.float16), end_sample=np.asarray(r["end_sample"]),
                 slot1=pa.stem, slot2=pb.stem)
        os.replace(tmp, dst)
        new += 1
        if new % 25 == 0 or new == 1:
            el = time.time() - t0
            print(json.dumps({"stratum": x.stratum, "new": new, "done_before": done, "total": len(todo),
                              "s_per_conv": round(el / new, 1), "room_gb": round(disk.room_bytes() / 1e9, 1)}),
                  flush=True)
        if x.limit and new >= x.limit:
            break
    print(json.dumps({"finished": x.stratum, "new": new, "done_before": done, "total": len(todo),
                      "hours": round((time.time() - t0) / 3600, 2)}), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
