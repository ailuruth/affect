"""The operator's weekly usage report (Q37 U0, D106). Reads the store's reports/usage.jsonl and prints, per ISO
week, the number of sessions and the minutes of session time. Run by the operator only:

    python3 tools/usage_report.py <store root>

Nothing in engine/ imports this tool or reads the file (tests/test_usage_report.py).
"""
from __future__ import annotations

import collections
import datetime as dt
import json
import sys
from pathlib import Path


def weekly(path) -> list:
    weeks = collections.OrderedDict()
    p = Path(path)
    if not p.exists():
        return []
    for line in p.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        y, w, _ = dt.date.fromisoformat(r["date"]).isocalendar()
        k = f"{y}-W{w:02d}"
        n, m = weeks.get(k, (0, 0.0))
        weeks[k] = (n + 1, m + float(r["minutes"]))
    return [(k, n, round(m, 1)) for k, (n, m) in weeks.items()]


def main(argv) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    for week, n, minutes in weekly(Path(argv[1]) / "reports" / "usage.jsonl"):
        print(f"{week}: {n} sessions, {minutes} minutes")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
