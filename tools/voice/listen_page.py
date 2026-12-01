"""A local listening page for the operator: research/voice/samples/listen.html, one row per candidate in the
report's rank order, one player per line (neutral, warm, laughing, tired), with the line's text and the tags or
direction the candidate's adapter added. The page and the WAVs stay on this Mac (research/voice/.gitignore).

    python3 tools/voice/listen_page.py
"""
from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SAMPLES = ROOT / "research" / "voice" / "samples"
OUT = Path.home() / "affect-models" / "voice" / "out"
ORDER = [("vui", "Vui Nano 1.1"), ("ming3", "Ming-3.0-tts-0.5B (MLX port, 8-bit)"),
         ("ming3_ref", "Ming-3.0-tts-0.5B (reference code, bf16)"), ("breeze", "Breeze TTS 2 (4-bit)"),
         ("higgs3", "Higgs TTS 3 (q6)"), ("omnivoice", "OmniVoice (bf16)"), ("orpheus", "Orpheus 3B (4-bit, preset voice tara)"), ("maya1", "Maya1 (4-bit, prompt corrected)"), ("dia", "Dia 1.6B (fp16)"),
         ("chatterbox_turbo", "Chatterbox Turbo (8-bit)"), ("zonos3", "ZONOS3-Mini"),
         ("qwen3_design", "Qwen3-TTS 1.7B VoiceDesign (6-bit)"), ("kokoro", "Kokoro af_bella (live)"),
         ("chatterbox", "Chatterbox 500M (fp16)")]
STYLES = ["neutral", "warm", "laughing", "tired"]


def main() -> int:
    rows = []
    for tag, name in ORDER:
        rec = OUT / tag / "samples.json"
        files = json.loads(rec.read_text())["files"] if rec.exists() else {}
        cells = []
        for s in STYLES:
            f = SAMPLES / tag / f"{s}.wav"
            dur = files.get(f"{s}.wav", {}).get("dur")
            cells.append(f'<td><audio controls preload="none" src="{tag}/{s}.wav"></audio>'
                         f'<div class="d">{dur:.1f} s</div></td>' if f.exists() and dur else "<td>–</td>")
        rows.append(f"<tr><th>{html.escape(name)}</th>{''.join(cells)}</tr>")
    texts = json.loads((OUT / "kokoro" / "samples.json").read_text())["files"]
    head = "".join(f"<th>{s}<div class='t'>{html.escape(texts[s + '.wav']['text'])}</div></th>" for s in STYLES)
    page = f"""<!doctype html><meta charset="utf-8"><title>Her voice: listening samples</title>
<style>body{{font:14px system-ui;margin:24px;color:#222}}table{{border-collapse:collapse}}th,td{{padding:8px;
border-bottom:1px solid #ddd;text-align:left;vertical-align:top}}.t{{font-weight:400;color:#666;max-width:300px}}
.d{{color:#888;font-size:12px}}audio{{width:240px}}</style>
<h1>Her voice: listening samples</h1>
<p>Same four lines for every candidate, in the report's rank order (research/voice/report.md). Voices are cloned
from the af_bella reference, except Qwen3 (designed from a text description). Tags and directions each candidate
used are in research/voice/harness/adapters/.</p>
<table><tr><th>candidate</th>{head}</tr>{''.join(rows)}</table>"""
    (SAMPLES / "listen.html").write_text(page)
    print(SAMPLES / "listen.html")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
