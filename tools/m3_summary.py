"""Summarise the untracked M3 pipeline log (research/build/m3-pipeline.log) into a committed markdown file: each
step's start time and its JSON summary line, nothing else (D153). Run after the pipeline:
    uv run python -m tools.m3_summary [--extra JSON-LINE ...]
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOG = ROOT / "research" / "build" / "m3-pipeline.log"
OUT = ROOT / "research" / "build" / "m3-fits-v3.md"


def parse(text: str) -> list:
    """[(step, started, summary dict or None, failed line or None)] in log order."""
    out, cur = [], None
    for line in text.splitlines():
        if line.startswith("== ") and not line.startswith("== pipeline") and not line.startswith("== resumed"):
            parts = line[3:].rsplit(" ", 1)
            cur = [parts[0], parts[1] if len(parts) > 1 else "", None, None]
            out.append(cur)
        elif line.startswith("{") and cur is not None:
            try:
                cur[2] = json.loads(line)
            except ValueError:
                pass
        elif line.startswith("FAILED") and cur is not None:
            cur[3] = line
    return out


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--extra", action="append", default=[], help="step=JSON, e.g. a recomputed summary")
    args = a.parse_args(argv)
    rows = parse(LOG.read_text())
    extra = dict(x.split("=", 1) for x in args.extra)
    lines = ["# M3 fits and held-out tests on splits_v3 (summary of the pipeline log)", "",
             "Each step of tools/m3_pipeline.py with its start time (UTC) and the summary it printed: counts and scores "
             "only, no data. The log itself is not tracked (D153).", ""]
    for step, started, summary, failed in rows:
        lines.append(f"## {step}  ({started})")
        if step in extra:
            summary = json.loads(extra[step])
        lines.append("")
        lines.append("```json")
        lines.append(json.dumps(summary, indent=1) if summary is not None else "(no summary line in the log)")
        lines.append("```")
        if failed:
            lines += ["", f"**{failed}**"]
        lines.append("")
    OUT.write_text("\n".join(lines))
    print(f"wrote {OUT.relative_to(ROOT)}: {len(rows)} steps")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
