"""The engine's side of the turn-taking model (D181 step 1, B2): starts engine/boundary/turn_worker.py in MaAI's own
environment and streams it two 16-kHz channels, the person (after echo cancellation) and her own speech. Each model
frame (10 Hz) comes back as {"i", "p_now", "p_future", "vad"}, index 0 the person, index 1 her; `on_frame` receives
them on a reader thread, and `frames` keeps them.
"""
from __future__ import annotations

import json
import struct
import subprocess
import threading
from pathlib import Path

import numpy as np

PYTHON = Path.home() / "affect-models" / "runtime" / "timing" / ".venv" / "bin" / "python"
WORKER = Path(__file__).resolve().with_name("turn_worker.py")


class TurnModel:
    def __init__(self, on_frame=None, python: Path = PYTHON, timeout_s: float = 180.0):
        self.on_frame = on_frame
        self.frames = []
        self.p = subprocess.Popen([str(python), str(WORKER)], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.DEVNULL)
        self.ready = threading.Event()
        self.info = {}
        self.thread = threading.Thread(target=self._read, daemon=True)
        self.thread.start()
        if not self.ready.wait(timeout_s):
            self.close()
            raise RuntimeError("the turn-taking worker did not start")

    def _read(self) -> None:
        for line in self.p.stdout:
            d = json.loads(line)
            if d.get("ready"):
                self.info = d
                self.ready.set()
                continue
            self.frames.append(d)
            if self.on_frame is not None:
                self.on_frame(d)

    def push(self, person, her) -> None:
        a = np.asarray(person, dtype="<f4").reshape(-1)
        b = np.asarray(her, dtype="<f4").reshape(-1)
        n = min(len(a), len(b))
        self.p.stdin.write(b"A" + struct.pack("<I", n) + a[:n].tobytes() + b[:n].tobytes())
        self.p.stdin.flush()

    def close(self) -> None:
        try:
            self.p.stdin.write(b"Q")
            self.p.stdin.close()
        except (BrokenPipeError, ValueError):
            pass
        try:
            self.p.wait(timeout=30)
        except subprocess.TimeoutExpired:
            self.p.kill()
        self.thread.join(timeout=5)
