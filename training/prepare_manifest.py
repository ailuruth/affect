"""The Seamless manifest for the cloud training job (training/README.md): every V00 file of the splits_v3 **train** side
(person-disjoint from val and test), with its label, split and the public URLs of the streams the training uses.
Run where the job runs; it reads only public metadata (filelist.csv from the dataset) and the committed split file,
and writes a CSV to the folder given. Nothing from the operator's Mac is in it.

Raw audio and video: the dataset releases them as Hugging Face `extras/{audio,video}` shards; no per-file S3 path is
verified here, so the manifest lists the file ids and the job fetches the raw media with the dataset's own tooling
(github.com/facebookresearch/seamless-interaction, `fs.py`). The A13 denylist fields are never listed.
    python training/prepare_manifest.py --filelist /path/to/filelist.csv --out manifest.csv
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPLITS = ROOT / "research" / "harness" / "splits_v3.json"
BASE = "https://dl.fbaipublicfiles.com/seamless_interaction"
STREAMS = {"transcript": "metadata/transcript/{fid}.jsonl", "vad": "metadata/vad/{fid}.jsonl"}
DENY = ("emotion_scores", "emotion_valence", "emotion_arousal", "EmotionValenceToken", "EmotionArousalToken")


def rows(filelist_rows, train_ids) -> list:
    out = []
    for r in filelist_rows:
        fid = r["file_id"]
        if fid not in train_ids or not fid.startswith("V00_"):
            continue
        row = {"file_id": fid, "label": r["label"], "split": r["split"]}
        for name, tmpl in STREAMS.items():
            url = f"{BASE}/{r['label']}/{r['split']}/{tmpl.format(fid=fid)}"
            assert not any(d.lower() in url.lower() for d in DENY)
            row[f"{name}_url"] = url
        out.append(row)
    return out


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--filelist", type=Path, required=True)
    a.add_argument("--out", type=Path, required=True)
    args = a.parse_args(argv)
    train = set(json.loads(SPLITS.read_text())["files"]["train"])
    with open(args.filelist) as f:
        out = rows(csv.DictReader(f), train)
    with open(args.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]) if out else ["file_id"])
        w.writeheader()
        w.writerows(out)
    print(f"{len(out)} train files -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
