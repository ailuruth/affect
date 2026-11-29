"""The M3 count report (spec §3.1): rare events counted before fitting (eval/events.py), and the data check on the
test-split people (how many, and their valid hours). Numbers only, written to research/build/m3-events.md. Run on
whatever the transfer has reduced so far (the report states how many files that is):
    uv run python -m eval.m3_counts
"""
from __future__ import annotations

import collections
import json
import time
from pathlib import Path

import numpy as np

from engine.dyads import loader as Ld
from engine.dyads.calibrate import person_of, person_scale
from eval import events as E

ROOT = Path(__file__).resolve().parents[1]
REDUCED = Ld.ROOT / "reduced"
SPLITS = ROOT / "research" / "harness" / "splits_v2.json"
REPORT = ROOT / "research" / "build" / "m3-events.md"


def main() -> int:
    side_of = {f: s for s, fs in json.loads(SPLITS.read_text())["files"].items() for f in fs}
    files = sorted(REDUCED.glob("*/*/*.npz"))
    by_person, by_pair = collections.defaultdict(list), collections.defaultdict(list)
    for p in files:
        by_person[person_of(p.stem)].append(p)
        by_pair[p.stem.rsplit("_P", 1)[0]].append(p)
    scale = {}
    hours = collections.defaultdict(float)
    for person, ps in by_person.items():
        arrs = []
        for p in ps:
            z = np.load(p, allow_pickle=False)
            arrs.append((z["u10"], z["valid10"]))
            hours[person] += float(np.asarray(z["valid10"]).sum()) / 10.0 / 3600.0
        if any(np.asarray(v).any() for _, v in arrs):
            scale[person] = person_scale(arrs)
    totals = collections.defaultdict(lambda: collections.Counter())
    pairs_done = collections.Counter()
    for key, ps in sorted(by_pair.items()):
        if len(ps) != 2:
            continue
        a, b = (E.load(p) for p in ps)
        if a["person"] not in scale or b["person"] not in scale:
            continue
        a["scale"], b["scale"] = scale[a["person"]], scale[b["person"]]
        side, label = side_of.get(ps[0].stem, "?"), ps[0].parent.parent.name
        totals[(side, label)].update(E.count_pair(a, b))
        pairs_done[(side, label)] += 1
    test_people = {person_of(f) for f, s in side_of.items() if s == "test"}
    test_hours = sorted((hours[p] for p in test_people if p in hours), reverse=True)
    keys = ("utterances", "trouble", "need", "laugh", "misfortune_laugh", "sentence_final_laugh", "opening", "silence")
    lines = [f"# M3 event counts and data check (written {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())})", "",
             f"Counted on {len(files)} reduced files ({sum(pairs_done.values())} complete conversations) of the "
             "22,624 planned; the transfer is still running, so these are partial. Counted before any fit, by "
             "movement and words only (eval/events.py; instrument thresholds in eval/config.py). Each person is on "
             "the agent's scale, its reference spread taken from its own innate display (D127).", "",
             "| side | label | conversations | " + " | ".join(keys) + " |",
             "|---|---|---|" + "---|" * len(keys)]
    for (side, label) in sorted(totals):
        t = totals[(side, label)]
        lines.append(f"| {side} | {label} | {pairs_done[(side, label)]} | " + " | ".join(str(t[k]) for k in keys) + " |")
    lines += ["", "## Data check (spec §3.1): test-split people", "",
              f"- Test-split people in splits_v2: {len(test_people)}; with reduced files so far: {len(test_hours)}.",
              f"- With at least 2 h of valid face: {sum(h >= 2.0 for h in test_hours)}; with at least 1 h: "
              f"{sum(h >= 1.0 for h in test_hours)}; total valid hours: {sum(test_hours):.1f}.",
              "- F22 and F1 need at least 50 test people with at least 2 h each; if fewer, they use every test person "
              "with at least 1 h and the shortfall is stated (spec §3.1).", ""]
    history = REPORT.with_name("m3-events-history.md")
    if history.exists():
        lines += ["", history.read_text()]
    REPORT.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
