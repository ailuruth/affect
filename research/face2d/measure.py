"""Shared by Q63's candidate harnesses (each runs in its candidate's own environment): physical footprint of this
process tree sampled every 0.25 s (the engine's own sampler, tools/week0/memory.py, D111), a CSV-free timing log,
and mp4 writing through ffmpeg (audio muxed when given)."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
SCREENS = ROOT / "assets" / "screens" / "face2d"
INPUTS = SCREENS / "inputs"


class Peak:
    """Peak physical footprint (GB) of this process and its children while running."""

    def __init__(self):
        from tools.week0.memory import tree_footprint_kb
        self._f, self.peak, self._on = tree_footprint_kb, 0.0, True
        self._t = threading.Thread(target=self._run, daemon=True)
        self._t.start()

    def _run(self):
        while self._on:
            self.peak = max(self.peak, self._f([os.getpid()]) / 1e6)
            time.sleep(0.25)

    def stop(self) -> float:
        self._on = False
        self._t.join()
        self.peak = max(self.peak, self._f([os.getpid()]) / 1e6)
        return round(self.peak, 3)


def tracks() -> dict:
    return json.loads((INPUTS / "tracks.json").read_text())


def write_mp4(frames, path: Path, fps: int = 25, audio: Path | None = None) -> Path:
    """frames: list of HxWx3 uint8 RGB. H.264 yuv420p (even sizes), CRF 18; audio cut to the video."""
    import numpy as np
    path.parent.mkdir(parents=True, exist_ok=True)
    h, w = frames[0].shape[:2]
    h2, w2 = h - h % 2, w - w % 2
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w2}x{h2}",
           "-r", str(fps), "-i", "-"]
    if audio:
        cmd += ["-i", str(audio), "-c:a", "aac", "-shortest"]
    cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", str(path)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in frames:
        p.stdin.write(np.ascontiguousarray(f[:h2, :w2, :3]).astype(np.uint8).tobytes())
    p.stdin.close()
    p.wait()
    return path


def lp_delta(smile=0.0, brows=0.0, jaw=0.0):
    """[21, 3] keypoint-expression delta from LivePortrait's published slider edits (gradio_pipeline
    update_delta_new_*), slider units as its app: smile
    0..1.3, eyebrow -30..30, lip close<->open 0..120."""
    import numpy as np
    d = np.zeros((21, 3), np.float32)
    s, e, o = 1.3 * smile, 30.0 * brows, 120.0 * jaw
    if s:
        d[20, 1] += s * -0.01; d[14, 1] += s * -0.02; d[17, 1] += s * 0.0065; d[17, 2] += s * 0.003  # noqa: E702
        d[13, 1] += s * -0.00275; d[16, 1] += s * -0.00275; d[3, 1] += s * -0.0035; d[7, 1] += s * -0.0035  # noqa
    if e > 0:
        d[1, 1] += e * 0.001; d[2, 1] += e * -0.001                                             # noqa: E702
    elif e < 0:
        d[1, 0] += e * -0.001; d[2, 0] += e * 0.001; d[1, 1] += e * 0.0003; d[2, 1] += e * -0.0003  # noqa: E702
    if o:
        d[19, 1] += o * 0.001; d[19, 2] += o * 0.0001; d[17, 1] += o * -0.0001                  # noqa: E702
    return d
