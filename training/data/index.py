"""The work list: every Seamless interaction with both participants, its metadata, and both split assignments.

Reads the dataset's own metadata CSVs (common.META_FILES; downloaded with timeouts if absent) and writes
index.jsonl, one line per interaction:
  key, label, official_split (train/dev/test, as released), v3_split (the project's person-disjoint rule,
  common.v3_bucket, applied to every vendor; identical to research/harness/splits_v3.json for V00; null when the
  two people fall on different sides, which splits_v3 drops), eval_disjoint (a dev/test interaction none of whose
  people appears in official train: the recommended evaluation set),
  vendor, session, prompt_hash, file_ids [A, B] (A = the lower file id, as M6's slot rule), persons, relationship,
  relationship_detail, ipc_a, ipc_b, interaction_type, prompt_a, prompt_b (prompt texts by participant role is not
  documented: kept as released, role unassigned), has_imitator_movement, has_annotation_1p/3p.
BFI-2 scores are joined per person (participants.csv), as released, never used as targets by this pipeline.

    python -m training.data.index --meta DIR --out index.jsonl [--labels naturalistic,improvised]
"""
from __future__ import annotations

import argparse
import collections
import csv
import json
from pathlib import Path

from training.data import common as C
from training.data.fetch import fetch


def meta(dir_: Path) -> Path:
    dir_ = Path(dir_)
    for f in C.META_FILES:
        fetch(f"{C.META_BASE}/{f}", dir_ / f)
    return dir_


def build(dir_: Path) -> list:
    dir_ = Path(dir_)
    files = list(csv.DictReader(open(dir_ / "filelist.csv")))
    rel = {(r["vendor_id"], r["session_id"].zfill(4)): r for r in csv.DictReader(open(dir_ / "relationships.csv"))}
    inter = {r["prompt_hash"]: r for r in csv.DictReader(open(dir_ / "interactions.csv"))}
    bfi = {}
    for r in csv.DictReader(open(dir_ / "participants.csv")):
        v = "V" + r["vendor_id"].zfill(2)
        bfi[f"{v}_P{int(r['participant_id']) if r['participant_id'].isdigit() else r['participant_id']}"] = {
            k[:-4]: (float(r[k]) if r[k] not in ("", "Undisclosed") else None)
            for k in r if k.endswith("_raw")}
    by = collections.defaultdict(list)
    for r in files:
        by[C.interaction_of(r["file_id"])].append(r)
    out = []
    for key, rs in sorted(by.items()):
        if len(rs) != 2:
            continue
        rs.sort(key=lambda r: r["file_id"])
        m = C.FILE_ID.match(rs[0]["file_id"])
        vendor, session, ihash = m.group(1), m.group(2), m.group(3)
        persons = [C.person_of(r["file_id"]) for r in rs]
        buckets = {C.v3_bucket(p) for p in persons}
        rr = rel.get((vendor, session), {})
        it = inter.get(ihash, {})
        out.append({
            "key": key, "label": rs[0]["label"], "official_split": rs[0]["split"],
            "v3_split": buckets.pop() if len(buckets) == 1 else None,
            "vendor": vendor, "session": session, "prompt_hash": ihash,
            "file_ids": [r["file_id"] for r in rs], "persons": persons,
            "relationship": rr.get("relationship"), "relationship_detail": rr.get("relationship_detail"),
            "ipc_a": it.get("ipc_a"), "ipc_b": it.get("ipc_b"), "interaction_type": it.get("interaction_type"),
            "prompt_a": it.get("participant_a_prompt_text"), "prompt_b": it.get("participant_b_prompt_text"),
            "has_imitator_movement": [r["has_imitator_movement"] == "1" for r in rs],
            "has_annotation_1p": [r["has_annotation_1p"] == "1" for r in rs],
            "has_annotation_3p": [r["has_annotation_3p"] == "1" for r in rs],
            "bfi": [bfi.get(_bfi_key(r["file_id"])) for r in rs],
        })
    train_people = {p for r in out if r["official_split"] == "train" for p in r["persons"]}
    for r in out:
        r["eval_disjoint"] = r["official_split"] != "train" and not any(p in train_people for p in r["persons"])
    return out


def _bfi_key(fid: str) -> str:
    m = C.FILE_ID.match(fid)
    p = m.group(4)
    return f"{m.group(1)}_P{int(p) if p.isdigit() else p}"


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--meta", type=Path, required=True)
    a.add_argument("--out", type=Path, required=True)
    a.add_argument("--labels", default="naturalistic,improvised")
    x = a.parse_args(argv)
    rows = [r for r in build(meta(x.meta)) if r["label"] in x.labels.split(",")]
    with open(x.out, "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    c = collections.Counter((r["label"], r["official_split"]) for r in rows)
    v = collections.Counter(r["v3_split"] for r in rows)
    e = collections.Counter(r["official_split"] for r in rows if r["eval_disjoint"])
    print(json.dumps({"interactions": len(rows), "official": {f"{k[0]}/{k[1]}": n for k, n in sorted(c.items())},
                      "v3": {str(k): n for k, n in v.items()}, "eval_disjoint": dict(e)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
