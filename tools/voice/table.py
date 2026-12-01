"""The measured table of research/voice/report.md, from what tools/voice/bench.py wrote under ~/affect-models/voice.

    python3 tools/voice/table.py [tag ...]

Columns: speed (median time to first audio, median and worst real-time factor, peak footprint of the TTS process),
quality on the 20 Harvard sentences (UTMOS, WER), and the four listening lines' own real-time factor (styles may switch on guidance that doubles compute). Standard library only.
"""
from __future__ import annotations

import json
import statistics
import sys
from pathlib import Path

VOICE = Path.home() / "affect-models" / "voice"


def _load(p: Path):
    return json.loads(p.read_text()) if p.exists() else None


def row(tag: str) -> dict:
    m = _load(VOICE / "out" / tag / "metrics.json") or {"summary": {}, "files": {}}
    sp = (_load(VOICE / "speed" / tag / "speed.json") or {}).get("speed", {})
    mem = _load(VOICE / "speed" / f"{tag}.mem.json") or {}
    smp = (_load(VOICE / "out" / tag / "samples.json") or {}).get("files", {})
    q = m["summary"].get("quality", {})
    style_rtf = [v["synth_s"] / v["dur"] for v in smp.values() if v.get("dur")]
    return {"tag": tag, "ttfa": sp.get("ttfa_median_s"), "rtf": sp.get("rtf_median"), "rtf_max": sp.get("rtf_max"),
            "peak_gb": mem.get("peak_gb"), "utmos": q.get("utmos"), "wer": q.get("wer"),
            "style_rtf": statistics.median(style_rtf) if style_rtf else None}


def fmt(v, nd=2, pct=False):
    if v is None:
        return "–"
    return f"{100 * v:.1f} %" if pct else f"{v:.{nd}f}"


def main() -> int:
    tags = sys.argv[1:] or sorted(p.name for p in (VOICE / "out").iterdir() if p.is_dir())
    print("| candidate | first audio (s) | RTF median / max | peak GB | UTMOS | WER | style-line RTF |")
    print("|---|---|---|---|---|---|---|")
    for t in tags:
        r = row(t)
        print(f"| {t} | {fmt(r['ttfa'])} | {fmt(r['rtf'])} / {fmt(r['rtf_max'])} | {fmt(r['peak_gb'], 1)} | "
              f"{fmt(r['utmos'])} | {fmt(r['wer'], pct=True)} | "
              f"{fmt(r['style_rtf'])} |")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
