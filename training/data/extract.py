"""The Seamless feature extraction, resumable and unable to hang (research/data-prep/seamless-spec.md).

Three commands, run side by side on one pod (job/run.sh starts them):

  cpu   For each interaction of the index (this pod's share), in N parallel subprocesses, each with a hard timeout:
        fetch both participants' audio, video, transcript and VAD (and the released Imitator reference where it
        exists); compute the face (face.py) and the live voice features (voice.py); parse words and VAD; write
        SAMPLES/<key>/ and mark it `.cpu_done`. The video is deleted at once; the audio is kept for the gpu step.
  gpu   Polls SAMPLES for `.cpu_done` without `.gpu_done`; runs the live recogniser (stt.py: Mimi codes and the
        live STT's words in one streaming pass, 80-ms steps, batched across interactions; --no-stt for codes only)
        and MiniLM embeddings of the released transcript segments; deletes the audio; marks `.gpu_done`.
  pack  Packs finished samples into WebDataset tar shards (shards.py) and deletes the packed sample folders.

Every stage writes atomically; a sample is redone from its last missing file. Nothing raw outlives its sample.

    python -m training.data.extract cpu  --index index.jsonl --work /workspace/seamless --shard 0/10 --procs 30
    python -m training.data.extract gpu  --work /workspace/seamless
    python -m training.data.extract pack --work /workspace/seamless --shard-size 2e9
    python -m training.data.extract one  --index index.jsonl --work /workspace/seamless --key V00_S0080_I00000135
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

from training.data import common as C
from training.data import fetch as F

ONE_TIMEOUT_S = 3 * 3600          # one interaction's CPU stages; a longer one is killed, logged, and retried later
MAX_PENDING_AUDIO = 200           # cpu waits when this many samples wait for the gpu step (~70 MB each)
SLOTS = ("A", "B")


def _save(path: Path, **arrays) -> None:
    tmp = path.with_name(path.name + ".tmp.npz")
    np.savez(tmp, **arrays)
    os.replace(tmp, path)


def _save_json(path: Path, obj) -> None:
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(obj))
    os.replace(tmp, path)


def load_index(path: Path) -> list:
    return [json.loads(x) for x in Path(path).read_text().splitlines() if x.strip()]


def select(rows: list, shard: str, splits: str | None, labels: str | None) -> list:
    i, n = (int(v) for v in shard.split("/"))
    out = [r for r in rows if (not splits or r["official_split"] in splits.split(","))
           and (not labels or r["label"] in labels.split(","))]
    return out[i::n]


# ---------------------------------------------------------------------------------------------------------- cpu

def one(row: dict, work: Path, models: Path, stages=("face", "voice", "words", "ref")) -> dict:
    """The CPU stages of one interaction. Returns its meta (also written to meta.json)."""
    from training.data import face as FA, voice as VO, words as W
    key, label, split = row["key"], row["label"], row["official_split"]
    d = Path(work) / "samples" / key
    raw = Path(work) / "raw" / key
    d.mkdir(parents=True, exist_ok=True)
    raw.mkdir(parents=True, exist_ok=True)
    info = {"key": key, "index": row, "participants": {}, "versions": versions()}
    for slot, fid in zip(SLOTS, row["file_ids"]):
        p = {"file_id": fid}
        # words and VAD (small, kept as released)
        if "words" in stages and not (d / f"{slot}.words.json").exists():
            segs = vad = None
            try:
                segs = W.parse_transcript(F.fetch_text(C.url(label, split, C.RELEASED["transcript"], fid)))
            except F.Missing:
                pass
            try:
                vad = W.parse_vad(F.fetch_text(C.url(label, split, C.RELEASED["vad"], fid)))
            except F.Missing:
                pass
            _save_json(d / f"{slot}.words.json", {"transcript": segs, "vad": vad})
        # the released Imitator reference, where it exists (V00 movement and movement_v4; most V02 movement_v4)
        if "ref" in stages and not (d / f"{slot}.ref.npz").exists():
            ref = {}
            for ver in ("movement_v4", "movement"):
                for name, tmpl in C.REFERENCE.items():
                    try:
                        q = F.fetch(C.url(label, split, tmpl, fid, ver=ver), raw / f"{slot}.{ver}.{name}.npy")
                        ref[f"{ver}.{name}"] = np.load(q, allow_pickle=False)
                    except F.Missing:
                        pass
            _save(d / f"{slot}.ref.npz", **ref)
        # audio first (kept for the gpu step), then the voice features
        wav = d / f"{slot}.wav"
        if not wav.exists() and not (d / f"{slot}.mimi.npz").exists():
            F.fetch(C.url(label, split, C.RAW["audio"], fid), wav)
        if "voice" in stages and not (d / f"{slot}.voice.npz").exists():
            x16 = VO.load(wav, 16000)
            p["audio_s"] = len(x16) / 16000
            _save(d / f"{slot}.voice.npz", **VO.extract(x16), **VO.swift(x16))
        if "face" in stages and not (d / f"{slot}.face.npz").exists():
            vid = F.fetch(C.url(label, split, C.RAW["video"], fid), raw / f"{slot}.mp4")
            r = FA.extract(vid, FA.model_path(models))
            _save(d / f"{slot}.face.npz", **r)
            vid.unlink(missing_ok=True)
        info["participants"][slot] = p
    shutil.rmtree(raw, ignore_errors=True)
    from training.data import qc
    info["qc"] = qc.sample(d)
    _save_json(d / "meta.json", info)
    (d / ".cpu_done").touch()
    return info


def versions() -> dict:
    import importlib.metadata as md
    out = {}
    for pkg in ("mediapipe", "av", "pyworld", "swift-f0", "numpy", "scipy", "pyarrow", "moshi", "torch",
                "sentence-transformers"):
        try:
            out[pkg] = md.version(pkg)
        except md.PackageNotFoundError:
            pass
    out["face_model_sha256"] = C.FACE_MODEL_SHA256
    out["mimi_sha256"] = C.MIMI_SHA256
    return out


def run_cpu(args) -> int:
    work = Path(args.work)
    rows = select(load_index(args.index), args.shard, args.splits, args.labels)
    todo = [r for r in rows if not (work / "samples" / r["key"] / ".cpu_done").exists()
            and not (work / "packed" / f"{r['key']}").exists()]
    log = open(work / f"cpu_{args.shard.replace('/', 'of')}.log", "a")
    print(json.dumps({"rows": len(rows), "todo": len(todo)}), flush=True)

    def job(r):
        while sum(1 for _ in (work / "samples").glob("*/.cpu_done")) - \
                sum(1 for _ in (work / "samples").glob("*/.gpu_done")) > MAX_PENDING_AUDIO:
            time.sleep(30)
        t0 = time.time()
        cmd = [sys.executable, "-m", "training.data.extract", "one", "--index", str(args.index), "--work", str(work),
               "--models", str(args.models), "--key", r["key"]]
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=ONE_TIMEOUT_S,
                               env=dict(os.environ, OMP_NUM_THREADS="1"))
            res = "ok" if p.returncode == 0 else f"error: {p.stderr.strip().splitlines()[-1][:300] if p.stderr else p.returncode}"
        except subprocess.TimeoutExpired:
            res = "timeout"
        log.write(json.dumps({"key": r["key"], "result": res, "s": round(time.time() - t0, 1)}) + "\n")
        log.flush()
        return res
    with ThreadPoolExecutor(max_workers=args.procs) as ex:
        res = list(ex.map(job, todo))
    print(json.dumps({"done": res.count("ok"), "failed": len(res) - res.count("ok")}), flush=True)
    return 0


# ---------------------------------------------------------------------------------------------------------- gpu

def run_gpu(args) -> int:
    import torch
    from training.data import mimi as MI, stt as ST, text as TX, voice as VO
    work = Path(args.work)
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    rec = ST.Recogniser(dev) if args.stt else None
    model = None if args.stt else MI.load(MI.weights(), device=dev)
    enc = TX.load(device=dev)
    idle = 0
    while True:
        ready = sorted(d.parent for d in (work / "samples").glob("*/.cpu_done")
                       if not (d.parent / ".gpu_done").exists())[: max(1, args.batch // 2)]
        if not ready:
            if args.once or idle * 30 > args.idle_exit_s:
                return 0
            idle += 1
            time.sleep(30)
            continue
        idle = 0
        t0 = time.time()
        jobs = [(d, s) for d in ready for s in SLOTS if not (d / f"{s}.mimi.npz").exists()]
        if jobs:
            sigs = [VO.load(d / f"{s}.wav", MI.RATE) for d, s in jobs]
            if rec is not None:
                res = rec.run(sigs)
                for (d, s), r in zip(jobs, res):
                    _save_json(d / f"{s}.stt.json", {"pieces": r["pieces"], "words": r["words"], "frame_s": 0.08,
                                                     "delay_s": rec.delay_s, "model": C.STT_REPO})
                    _save(d / f"{s}.mimi.npz", codes=r["codes"], hz=np.float32(C.MIMI_HZ))
            else:
                for (d, s), c in zip(jobs, MI.encode_batch(model, sigs, device=dev)):
                    _save(d / f"{s}.mimi.npz", codes=c, hz=np.float32(C.MIMI_HZ))
        for d in ready:
            for s in SLOTS:
                if not (d / f"{s}.text.npz").exists():
                    segs = json.loads((d / f"{s}.words.json").read_text())["transcript"] or []
                    _save(d / f"{s}.text.npz", **TX.embed(enc, segs))
                (d / f"{s}.wav").unlink(missing_ok=True)
            m = json.loads((d / "meta.json").read_text())
            m["gpu"] = {"device": dev, "stt": bool(args.stt), "batch_seconds": round(time.time() - t0, 1),
                        "batch_size": len(jobs)}
            _save_json(d / "meta.json", m)
            (d / ".gpu_done").touch()
        print(json.dumps({"gpu_done": len(ready), "s": round(time.time() - t0, 1), "t": time.strftime("%H:%M:%S")}),
              flush=True)


# ---------------------------------------------------------------------------------------------------------- pack

def run_pack(args) -> int:
    from training.data import shards
    work = Path(args.work)
    shards.pack(work / "samples", Path(args.out) if args.out else work / "shards", int(float(args.shard_size)),
                final=args.final,
                packed_log=work / "packed")
    return 0


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = a.add_subparsers(dest="cmd", required=True)
    for name in ("cpu", "one"):
        s = sub.add_parser(name)
        s.add_argument("--index", type=Path, required=True)
        s.add_argument("--work", type=Path, required=True)
        s.add_argument("--models", type=Path, default=Path("models"))
        if name == "cpu":
            s.add_argument("--shard", default="0/1")
            s.add_argument("--procs", type=int, default=max(1, (os.cpu_count() or 2) - 2))
            s.add_argument("--splits", default=None, help="official splits, e.g. train,dev,test (default: all)")
            s.add_argument("--labels", default=None)
        else:
            s.add_argument("--key", required=True)
    g = sub.add_parser("gpu")
    g.add_argument("--work", type=Path, required=True)
    g.add_argument("--batch", type=int, default=64, help="audio streams per Mimi batch")
    g.add_argument("--once", action="store_true")
    g.add_argument("--no-stt", dest="stt", action="store_false",
                   help="Mimi codes only, without the live recogniser's words (stt.py)")
    g.add_argument("--idle-exit-s", type=float, default=3600)
    p = sub.add_parser("pack")
    p.add_argument("--work", type=Path, required=True)
    p.add_argument("--shard-size", default="2e9")
    p.add_argument("--final", action="store_true", help="also pack a last, smaller shard")
    p.add_argument("--out", default=None, help="shard folder (default WORK/shards), e.g. a shared network volume")
    x = a.parse_args(argv)
    if x.cmd == "one":
        row = next(r for r in load_index(x.index) if r["key"] == x.key)
        print(json.dumps(one(row, x.work, x.models)["qc"]))
        return 0
    if x.cmd == "cpu":
        (x.work / "samples").mkdir(parents=True, exist_ok=True)
        return run_cpu(x)
    if x.cmd == "gpu":
        return run_gpu(x)
    return run_pack(x)


if __name__ == "__main__":
    raise SystemExit(main())
