"""The M3 pilot (spec §3.1, §6 M3): 20 files (10 naturalistic pairs, train split of splits_v2) to check, before any
fit, what the released streams are. It reports numbers only (research/build/m3-pilot.md); the files stay in
research/data/ (git-ignored) and are deleted with --delete afterwards.

Checks, none of which reads a label:
1. FAUValue: the 24 columns against his own speech from the transcript's word times (the README's name order puts
   JawDrop at 20 and LipsParts at 19, which should follow speech); columns 12 and 19 duplicated?
2. Transcripts: punctuated (for qform)?
3. Head: which axis of each head candidate moves in the 1-4 Hz band around his own "yeah"/"yes"/"mhm" (nods: pitch)
   against "no"/"nope" (shakes: yaw), ±1 s around the word.
4. Gaze: range, and its correlation with the head candidates.
Run:
    uv run python -m engine.dyads.pilot [--n-pairs 10] [--delete]
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import time
from pathlib import Path

import numpy as np
from scipy.signal import butter, sosfiltfilt

from engine.dyads import loader as Ld

FPS = 30.0
FAU_NAMES = ("InnerBrowRaiser", "OuterBrowRaiser", "BrowLowerer", "UpperLidRaiser", "CheekRaiser", "LidTightener",
             "NoseWrinkler", "UpperLipRaiser", "LipCornerPuller", "CheekPuffer", "Dimpler", "LipCornerDepressor",
             "LowerLipDepressor", "ChinRaiser", "LipPuckerer", "LipStretcher", "LipFunneler", "LipTightener",
             "LipPressor", "LipsParts", "JawDrop", "LipSuck", "JawSideways", "EyesClosed")
YES = {"yeah", "yes", "yep", "mhm", "mm-hmm", "uh-huh", "right"}
NO = {"no", "nope", "nah"}
HEAD = ("movement/alignment_head_rotation", "movement/head_encodings")
GAZE = "movement/gaze_encodings"
SPLITS = Path(__file__).resolve().parents[2] / "research" / "harness" / "splits_v2.json"
REPORT = Path(__file__).resolve().parents[2] / "research" / "build" / "m3-pilot.md"


def where() -> dict:
    """file_id -> (label, Seamless's own split): the S3 path uses these, not the person-disjoint split."""
    import csv
    with open(Ld.ROOT / "filelist.csv") as f:
        return {r["file_id"]: (r["label"], r["split"]) for r in csv.DictReader(f)}


def pick_pairs(n: int, label: str = "naturalistic") -> list:
    files = json.loads(SPLITS.read_text())["files"]["train"]
    loc = where()
    by = {}
    for f in files:
        if f in loc and loc[f][0] == label:
            by.setdefault(f.rsplit("_P", 1)[0], []).append(f)
    pairs = [sorted(v) for k, v in sorted(by.items()) if len(v) == 2 and k.startswith("V00_")]
    step = max(1, len(pairs) // n)
    return [(loc[v[0]], v) for v in pairs[::step][:n]]


def words(tr) -> list:
    out = []
    for seg in tr:
        for w in seg.get("words", []):
            if w.get("start") is None or w.get("end") is None:
                continue
            out.append((re.sub(r"[^\w'-]", "", str(w.get("word", "")).lower()), float(w["start"]), float(w["end"])))
    return out


def speech_mask(ws, T: int) -> np.ndarray:
    m = np.zeros(T, dtype=bool)
    for _, a, b in ws:
        m[int(a * FPS): int(b * FPS) + 1] = True
    return m


def band_power(x, lo=1.0, hi=4.0):
    sos = butter(2, [lo, hi], btype="band", fs=FPS, output="sos")
    return sosfiltfilt(sos, x, axis=0) ** 2


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--n-pairs", type=int, default=10)
    p.add_argument("--delete", action="store_true", help="delete the pilot files after the report")
    args = p.parse_args(argv)
    pairs = pick_pairs(args.n_pairs)
    fields = list(dict.fromkeys(list(Ld.ALLOW_FIELDS) + list(Ld.PILOT_FIELDS)))
    got = []
    for (label, split), pair in pairs:
        for fid in pair:
            try:
                for f in fields:
                    Ld.fetch(label, split, f, fid, pilot=True)
                got.append((label, split, fid))
            except Exception as err:              # a missing stream for this file: recorded, file skipped
                print(f"{fid}: {err}")
    corr = np.zeros(24)
    dup = []
    punct = []
    head = {h: {"yes": np.zeros(3), "no": np.zeros(3), "base": np.zeros(3), "n_yes": 0, "n_no": 0, "n_base": 0}
            for h in HEAD}
    gaze_rng, gaze_head_r = [], []
    hours = 0.0
    for label, split, fid in got:
        P = lambda f: Ld.path(label, split, f, fid, pilot=True)  # noqa: E731
        a = Ld.load_npy(P("movement/FAUValue")).astype(float)
        v = Ld.load_npy(P("movement/is_valid")).reshape(-1).astype(bool)
        tr = [json.loads(x) for x in P("metadata/transcript").read_text().splitlines() if x.strip()]
        ws = words(tr)
        T = a.shape[0]
        hours += T / FPS / 3600
        sp = speech_mask(ws, T)
        ok = v & (a.std(0).sum() > 0)
        for k in range(24):
            if a[ok, k].std() > 0:
                corr[k] += np.corrcoef(a[ok, k], sp[ok])[0, 1] / len(got)
        dup.append(bool(np.array_equal(a[:, 12], a[:, 19])))
        punct.append(np.mean([bool(re.search(r"[.?!,]", s.get("transcript", ""))) for s in tr]) if tr else np.nan)
        for h in HEAD:
            x = Ld.load_npy(P(h)).astype(float)
            bp = band_power(x - x.mean(0))
            head[h]["base"] += bp.mean(0)
            head[h]["n_base"] += 1
            for w, s, e in ws:
                kind = "yes" if w in YES else "no" if w in NO else None
                if kind is None:
                    continue
                i0, i1 = max(0, int((s - 1) * FPS)), min(len(bp), int((e + 1) * FPS))
                if i1 > i0:
                    head[h][kind] += bp[i0:i1].mean(0)
                    head[h]["n_" + kind] += 1
        g = Ld.load_npy(P(GAZE)).astype(float)
        hr = Ld.load_npy(P(HEAD[0])).astype(float)
        gaze_rng.append(np.percentile(g, [1, 99], axis=0))
        z = np.hstack([g, hr])[v]
        if (z.std(0) > 0).all():
            gaze_head_r.append(np.corrcoef(z.T)[:2, 2:])
    order = np.argsort(-corr)
    lines = [f"# M3 pilot: what the released Seamless streams are (written {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())})", "",
             f"{len(got)} files ({len(got) // 2} naturalistic pairs, people of the train side of splits_v2), {hours:.2f} h. "
             "Numbers only; the files stay on this Mac (research/data/, git-ignored).", "",
             "## 1. FAUValue columns against his own speech (word times)", "",
             "| rank | column | README name at that index | r with speech |", "|---|---|---|---|"]
    lines += [f"| {r + 1} | {k} | {FAU_NAMES[k]} | {corr[k]:.3f} |" for r, k in enumerate(order[:6])]
    lines += ["", f"Columns 12 and 19 identical in {sum(dup)} of {len(dup)} files.", "",
              "## 2. Transcripts", "", f"Share of segments with punctuation: {np.nanmean(punct):.2f}.", "",
              "## 3. Head: 1-4 Hz power per axis, ±1 s around his own yes-type and no-type words", "",
              "Each value is the axis's 1-4 Hz power around those words divided by its own mean power over the file "
              "(1 = no change).", "",
              "| stream | axis | yes words / baseline | no words / baseline |", "|---|---|---|---|"]
    for h in HEAD:
        y = head[h]["yes"] / max(head[h]["n_yes"], 1)
        n = head[h]["no"] / max(head[h]["n_no"], 1)
        b = head[h]["base"] / max(head[h]["n_base"], 1)
        for k in range(3):
            lines.append(f"| {h.split('/')[1]} | {k} | {y[k] / b[k]:.2f} | {n[k] / b[k]:.2f} |")
    lines += ["", f"Words counted: {head[HEAD[0]]['n_yes']} yes-type, {head[HEAD[0]]['n_no']} no-type.", "",
              "## 4. Gaze (gaze_encodings)", "",
              f"1st-99th percentile per column, mean over files: {np.round(np.mean(gaze_rng, axis=0), 3).tolist()}.",
              f"Mean correlation with alignment_head_rotation axes (rows gaze 0, 1; {len(gaze_head_r)} files with no "
              f"constant column): {np.round(np.mean(gaze_head_r, axis=0), 2).tolist()}.", ""]
    REPORT.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    if args.delete:
        for label, split, fid in got:
            for f in fields:
                Ld.path(label, split, f, fid, pilot=True).unlink(missing_ok=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
