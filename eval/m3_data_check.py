"""The M3 data check (spec §3.1): before F22 and F1 rely on "≥ 50 test people with ≥ 2 h each", count the test-split
people of splits_v2 on the downloaded subset and their total valid FAUValue hours; if fewer, F22 uses all test people
with ≥ 1 h and the shortfall is stated. Writes research/build/m3-data-check.md (counts only, no data). Run:
    uv run python -m eval.m3_data_check
"""
from __future__ import annotations

import collections
import datetime as dt
import json
from pathlib import Path

import numpy as np

from engine.dyads import loader as Ld
from engine.dyads.calibrate import person_of

ROOT = Path(__file__).resolve().parents[1]
SPLITS = ROOT / "research" / "harness" / "splits_v2.json"
OUT = ROOT / "research" / "build" / "m3-data-check.md"


def hours_by_person(paths) -> dict:
    h = collections.defaultdict(float)
    for p in paths:
        z = np.load(p, allow_pickle=False)
        h[person_of(p.stem)] += float(np.asarray(z["valid10"], bool).sum()) / 10.0 / 3600.0
    return dict(h)


def summary(h: dict, planned_people: int) -> dict:
    hrs = sorted(h.values(), reverse=True)
    return {"test_people_planned": planned_people, "test_people_with_files": len(h),
            "people_ge_2h": sum(x >= 2.0 for x in hrs), "people_ge_1h": sum(x >= 1.0 for x in hrs),
            "valid_hours_total": round(sum(hrs), 1), "valid_hours_median": round(float(np.median(hrs)), 2) if hrs else 0,
            "meets_50_people_2h": sum(x >= 2.0 for x in hrs) >= 50}


def main() -> int:
    test = set(json.loads(SPLITS.read_text())["files"]["test"])
    planned = len({person_of(f) for f in test})
    paths = [p for p in sorted((Ld.ROOT / "reduced").glob("*/*/*.npz")) if p.stem in test]
    s = summary(hours_by_person(paths), planned)
    s["test_files"] = len(paths)
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    lines = [f"# M3 data check (spec §3.1), {now}", "",
             "Counts only (no data): test-split people of splits_v2 on this Mac and their valid FAUValue hours.", ""]
    lines += [f"- {k}: {v}" for k, v in s.items()]
    if not s["meets_50_people_2h"]:
        lines += ["", f"**Shortfall:** {s['people_ge_2h']} test people have ≥ 2 h, not 50. As the spec fixes, F22 "
                  f"uses all {s['people_ge_1h']} test people with ≥ 1 h, and its power is lower than planned."]
    OUT.write_text("\n".join(lines) + "\n")
    print(json.dumps(s))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
