"""Reference for D181 step 4 (research/pipelines/adopt-maai-timing.md, section 4): Seamless Interaction pairs to
MaAI train/ input, i.e. one 16-kHz stereo PCM16 WAV per interaction and CSV rows of 20-s windows with 22-s VAD lists.

Not engine or training code: a tested reference the build session can copy into training/. It lives under
research/pipelines/ only. Usage, on a machine that may hold the audio (a rented GPU box, not the Mac's data rule):

    python seamless_to_maai.py --out DIR --base https://dl.fbaipublicfiles.com/seamless_interaction \
        --split-name train naturalistic/dev/V00_S0526_I00000307_P0672 naturalistic/dev/V00_S0526_I00000307_P0681 ...

Each positional argument is label/split/file_id. Files are paired by V..._S..._I... (the full participant string is
kept; ids such as P0844A are valid). Pairs are dropped, with the reason logged, if a side is missing, a VAD file is
empty, a speaker has < 10 s of speech, or the interaction is shorter than 22 s.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import re
import tempfile
import urllib.request
from collections import defaultdict
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import resample_poly

WIN, HORIZON, MIN_SPEECH = 20.0, 2.0, 10.0
HEADER = ["audio_path", "start", "end", "vad_list", "session", "dataset"]


def ikey_of(file_id: str) -> str:
    m = re.fullmatch(r"(V\d+_S\d+_I\d+)_P\w+", file_id)
    if not m:
        raise ValueError(f"not a Seamless file id: {file_id}")
    return m.group(1)


def load_vad(text: str, duration: float) -> list:
    segs = []
    for line in text.splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        if set(row) != {"start", "end"}:
            raise ValueError(f"unexpected VAD keys {sorted(row)}")
        s, e = max(0.0, float(row["start"])), min(duration, float(row["end"]))
        if e > s:
            segs.append([s, e])
    segs.sort()
    merged = []
    for s, e in segs:
        if merged and s <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], e)
        else:
            merged.append([s, e])
    return merged


def vad_subset(vad: list, start: float, end: float) -> list:
    """As MaAI train/utils.get_vad_list_subset: segments intersecting [start, end], rebased to start, clipped, 2 dp."""
    out = []
    for ch in vad:
        cur = []
        for s, e in ch:
            if e <= start or s >= end:
                continue
            cur.append([round(max(s, start) - start, 2), round(min(e, end) - start, 2)])
        out.append(cur)
    return out


def fetch(url: str, path: str, timeout: float = 60.0) -> str:
    with urllib.request.urlopen(url, timeout=timeout) as r, open(path + ".part", "wb") as f:
        while True:
            b = r.read(1 << 20)
            if not b:
                break
            f.write(b)
    os.replace(path + ".part", path)
    return path


def convert_pair(base: str, label: str, split: str, ikey: str, fids: list, out: Path, log: dict) -> list:
    fids = sorted(fids)                                       # ch0, ch1: sorted file ids (recorded in pairs.csv)
    with tempfile.TemporaryDirectory() as tmp:
        sig, vads = [], []
        for fid in fids:
            wav = fetch(f"{base}/{label}/{split}/audio/{fid}.wav", f"{tmp}/{fid}.wav")
            x, sr = sf.read(wav, dtype="float32")
            if x.ndim != 1:
                raise ValueError(f"{fid}: expected mono, got {x.shape}")
            sig.append((x, sr))
            with urllib.request.urlopen(f"{base}/{label}/{split}/metadata/vad/{fid}.jsonl", timeout=60) as r:
                vads.append(r.read().decode())
    n = min(len(x) for x, _ in sig)
    sr = sig[0][1]
    if any(s != sr for _, s in sig):
        raise ValueError("sample rates differ")
    if any(len(x) != n for x, _ in sig):
        log["trimmed"].append((ikey, [len(x) for x, _ in sig]))
    dur = n / sr
    vad = [load_vad(t, dur) for t in vads]
    speech = [sum(e - s for s, e in ch) for ch in vad]
    if dur < WIN + HORIZON:
        log["dropped"].append((ikey, "shorter than 22 s"))
        return []
    if min(speech) < MIN_SPEECH:
        log["dropped"].append((ikey, f"speech per channel {speech[0]:.1f}/{speech[1]:.1f} s"))
        return []
    g = np.gcd(16000, sr)
    st = np.stack([resample_poly(x[:n], 16000 // g, sr // g) for x, _ in sig], 1)
    path = out / label / split / f"{ikey}.wav"
    path.parent.mkdir(parents=True, exist_ok=True)
    sf.write(path, np.clip(st, -1.0, 1.0), 16000, subtype="PCM_16")
    log["pairs"].append((ikey, fids[0], fids[1], round(dur, 3), [round(s, 1) for s in speech]))
    rows, start = [], 0.0
    while start + WIN + HORIZON <= dur:
        rows.append([str(path.resolve()), start, start + WIN, json.dumps(vad_subset(vad, start, start + WIN + HORIZON)),
                     ikey, f"seamless_{label}"])
        start += WIN
    return rows


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--base", default="https://dl.fbaipublicfiles.com/seamless_interaction")
    ap.add_argument("--split-name", default="train", help="name of the CSV written (train / val / test)")
    ap.add_argument("items", nargs="+", help="label/split/file_id")
    a = ap.parse_args(argv)
    out = Path(a.out)
    groups = defaultdict(list)
    for it in a.items:
        label, split, fid = it.split("/")
        groups[(label, split, ikey_of(fid))].append(fid)
    log = {"pairs": [], "dropped": [], "trimmed": []}
    rows = []
    for (label, split, ikey), fids in sorted(groups.items()):
        if len(fids) != 2:
            log["dropped"].append((ikey, f"{len(fids)} files"))
            continue
        rows += convert_pair(a.base, label, split, ikey, fids, out, log)
    with open(out / f"{a.split_name}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(HEADER)
        w.writerows(rows)
    json.dump({**log, "windows": len(rows)}, open(out / f"{a.split_name}_stats.json", "w"), indent=1)
    print(json.dumps({"windows": len(rows), "pairs": len(log["pairs"]), "dropped": log["dropped"]}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
