"""Q63's side-by-side: for each clip, every method's video in one row at the same height, labelled, plus one page
(assets/screens/face2d/compare/index.html) that plays them together. This ffmpeg has no drawtext, so the labels are
PNGs drawn with OpenCV and overlaid. Runs in the ArcFace env:
    ~/affect-models/runtime/arcface/.venv/bin/python research/face2d/side_by_side.py
"""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
S = ROOT / "assets" / "screens" / "face2d"
OUT = S / "compare"
METHODS = [("fate", "FATE (live now)"), ("liveportrait", "LivePortrait"), ("flp_mlx_quality", "LivePortrait-MLX"),
           ("ditto", "Ditto"), ("musetalk", "MuseTalk 1.5")]
CLIPS = ["smile", "blink", "brows", "jaw", "turn", "speech"]
H = 480


def dur(p: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True)
    return float(r.stdout.strip() or 0)


def label(text: str) -> Path:
    import cv2
    import numpy as np
    f = OUT / "labels" / (text.replace(" ", "_").replace("(", "").replace(")", "") + ".png")
    f.parent.mkdir(parents=True, exist_ok=True)
    (w, h), b = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 0.8, 2)
    img = np.zeros((h + b + 14, w + 16, 4), np.uint8)
    img[..., 3] = 150
    cv2.putText(img, text, (8, h + 6), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255, 255), 2, cv2.LINE_AA)
    cv2.imwrite(str(f), img)
    return f


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    made = {}
    for clip in CLIPS:
        have = [(m, lab, S / m / f"{clip}.mp4") for m, lab in METHODS if (S / m / f"{clip}.mp4").exists()]
        if not have:
            continue
        T = max(dur(p) for _, _, p in have)
        cmd, filt = ["ffmpeg", "-y", "-loglevel", "error"], []
        for k, (m, lab, p) in enumerate(have):
            cmd += ["-i", str(p)]
        for k, (m, lab, p) in enumerate(have):
            cmd += ["-i", str(label(lab))]
            n = len(have)
            filt.append(f"[{k}:v]scale=-2:{H},tpad=stop_mode=clone:stop_duration={T},setsar=1[b{k}];"
                        f"[b{k}][{n + k}:v]overlay=10:10[v{k}]")
        stack = "".join(f"[v{k}]" for k in range(len(have)))
        filt.append(f"{stack}hstack=inputs={len(have)}[out]" if len(have) > 1 else f"{stack}copy[out]")
        cmd += ["-filter_complex", ";".join(filt), "-map", "[out]"]
        aud = next((k for k, (_, _, p) in enumerate(have) if clip == "speech"), None)
        if aud is not None:
            cmd += ["-map", f"{aud}:a?", "-c:a", "aac"]
        cmd += ["-t", f"{T:.2f}", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", str(OUT / f"{clip}.mp4")]
        subprocess.run(cmd, check=True)
        made[clip] = [m for m, _, _ in have]
    rows = "\n".join(
        f'<section><h2>{c}</h2><div class="row">' + "".join(
            f'<figure><video src="../{m}/{c}.mp4" muted playsinline preload="auto"></video>'
            f'<figcaption>{lab}</figcaption></figure>' for m, lab in METHODS if (S / m / f"{c}.mp4").exists())
        + "</div></section>" for c in made)
    (OUT / "index.html").write_text(f"""<!doctype html><meta charset="utf-8"><title>Q63 side by side</title>
<style>body{{font:15px system-ui;background:#111;color:#eee;margin:16px}}.row{{display:flex;gap:8px;flex-wrap:wrap}}
figure{{margin:0}}video{{height:300px;background:#000}}figcaption{{text-align:center;opacity:.8}}
button{{font-size:16px;padding:6px 14px;margin:4px}}</style>
<p>Q63: her live FATE face and the 2D candidates, same controls and same 10-s speech. The speech row plays the audio
from the first video (unmute it). <button onclick="go()">Play all</button><button onclick="st()">Pause</button>
<label><input type=checkbox id=snd onchange="snd()"> sound on the speech row</label></p>
{rows}
<script>
const V=[...document.querySelectorAll('video')];
function go(){{V.forEach(v=>{{v.currentTime=0;v.play()}})}}
function st(){{V.forEach(v=>v.pause())}}
function snd(){{const on=document.getElementById('snd').checked;
 document.querySelectorAll('section').forEach(s=>{{if(s.querySelector('h2').textContent==='speech'){{
 s.querySelectorAll('video').forEach((v,i)=>v.muted=!(on&&i===0))}}}})}}
</script>""")
    print(json.dumps(made))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
