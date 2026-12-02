"""Q63: lip sync of every speech clip, SyncNet's Sync-C (confidence, higher is better) and Sync-D (minimum distance,
lower is better), computed with the reference implementation exactly as the lip-sync papers report them (Wav2Lip's
LSE-C / LSE-D; MuseTalk, LatentSync, Ditto): joonson/syncnet_python run_pipeline.py (S3FD face tracks) then
run_syncnet.py with syncnet_v2.model, defaults (25 fps, vshift 15). Its own environment:
    ~/affect-models/face2d/eval/syncnet_python/.venv/bin/python research/face2d/syncnet_eval.py
Writes assets/screens/face2d/syncnet.json (per clip; the longest face track if there are several).
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import measure  # noqa: E402

SN = Path.home() / "affect-models" / "face2d" / "eval" / "syncnet_python"


def score(video: Path) -> dict:
    py = sys.executable
    with tempfile.TemporaryDirectory(prefix="q63-syncnet-") as work:
        v25 = Path(work) / "in.mp4"                      # the pipeline assumes 25 fps
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-r", "25", str(v25)], check=True)
        args = ["--videofile", str(v25), "--reference", "q63", "--data_dir", work]
        subprocess.run([py, "run_pipeline.py", *args], cwd=SN, capture_output=True, text=True, check=True)
        r = subprocess.run([py, "run_syncnet.py", *args], cwd=SN, capture_output=True, text=True, check=True)
        log = r.stdout + r.stderr
        off = [int(x) for x in re.findall(r"AV offset:\s*(-?\d+)", log)]
        dist = [float(x) for x in re.findall(r"Min dist:\s*([\d.]+)", log)]
        conf = [float(x) for x in re.findall(r"Confidence:\s*([\d.]+)", log)]
        crops = sorted((Path(work) / "pycrop" / "q63").glob("0*.avi"))
        if not conf:
            return {"tracks": 0}
        lens = [int(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0",
                                    "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", str(c)],
                                   capture_output=True, text=True).stdout.strip() or 0) for c in crops]
        k = max(range(len(conf)), key=lambda i: lens[i] if i < len(lens) else 0)
        return {"sync_c": round(conf[k], 3), "sync_d": round(dist[k], 3), "av_offset_frames": off[k],
                "tracks": len(conf), "track_frames": lens[k] if k < len(lens) else None}


def main() -> int:
    out = {}
    for v in sorted(measure.SCREENS.glob("*/speech*.mp4")):
        if v.parent.name in ("compare", "peek", "inputs"):
            continue
        key = f"{v.parent.name}/{v.stem}"
        try:
            out[key] = score(v)
        except subprocess.CalledProcessError as e:
            out[key] = {"error": (e.stderr or "")[-300:]}
        print(key, json.dumps(out[key]), flush=True)
    (measure.SCREENS / "syncnet.json").write_text(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
