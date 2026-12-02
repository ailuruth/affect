"""Q63's shared inputs, the same for every candidate and for her FATE face. Runs in the engine's .venv:
    .venv/bin/python research/face2d/make_inputs.py
Writes assets/screens/face2d/inputs/ (git-ignored):
- speech_10s.wav (Ming's af_bella clone: research/voice/samples/ming3 neutral, warm and tired joined with 0.2-s gaps,
  cut to 10.0 s) and speech_10s_16k.wav;
- tracks.json: per clip, frames at 25 fps of the controls every method maps to its own: smile 0..1, blink 0..1 (eyes
  shut), brows -1..1 (down..up), jaw 0..1, yaw in degrees; and for "speech" the engine's own learned mouth
  (engine/output/lipsync.learned: ARKit-52, mouth and jaw only) resampled to 25 fps.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
OUT = ROOT / "assets" / "screens" / "face2d" / "inputs"
FPS = 25
YAW_MAX = 25.0                       # LivePortrait's slider range; every method turns through the same angles


def ramp(*knots):
    """Piecewise-linear track from (seconds, value) knots, sampled at FPS."""
    t, v = zip(*knots)
    n = int(round(t[-1] * FPS)) + 1
    return np.interp(np.arange(n) / FPS, t, v)


def clip(**tracks):
    n = max(len(v) for v in tracks.values())
    keys = ("smile", "blink", "brows", "jaw", "yaw")
    out = {}
    for k in keys:
        v = tracks.get(k, np.zeros(n))
        out[k] = np.pad(v, (0, n - len(v)), mode="edge").round(4).tolist()
    return out


def main() -> int:
    from scipy.io import wavfile
    from scipy.signal import resample_poly
    from engine.boundary.face_map import ARKIT_52
    from engine.output import lipsync
    OUT.mkdir(parents=True, exist_ok=True)
    parts, fs = [], None
    for name in ("neutral", "warm", "tired"):
        fs_, x = wavfile.read(ROOT / "research" / "voice" / "samples" / "ming3" / f"{name}.wav")
        x = (x.astype(np.float32) / 32768.0) if x.dtype == np.int16 else x.astype(np.float32)
        x = x.mean(1) if x.ndim > 1 else x
        fs = fs or fs_
        assert fs_ == fs
        parts += [x, np.zeros(int(0.2 * fs), np.float32)]
    speech = np.concatenate(parts)[: int(10.0 * fs)]
    pcm = lambda y: (np.clip(y, -1, 1) * 32767).astype(np.int16)                                   # noqa: E731
    wavfile.write(OUT / "speech_10s.wav", fs, pcm(speech))
    wavfile.write(OUT / "speech_10s_16k.wav", 16000, pcm(resample_poly(speech, 16000, fs)))
    m30 = lipsync.learned(speech, fs)                                 # [n, 52] at 30 Hz
    t30 = (np.arange(len(m30)) + 0.5) / 30.0
    n25 = int(10.0 * FPS)
    t25 = (np.arange(n25) + 0.5) / FPS
    m25 = np.stack([np.interp(t25, t30, m30[:, k]) for k in range(m30.shape[1])], 1)
    used = [k for k in range(52) if m25[:, k].max() > 0.01]
    tracks = {
        "fps": FPS,
        "clips": {
            "smile": clip(smile=ramp((0, 0), (0.5, 0), (1.5, 1), (2.0, 1), (3.0, 0), (3.5, 0))),
            "blink": clip(blink=ramp((0, 0), (0.5, 0), (0.65, 1), (0.8, 0), (1.5, 0), (1.65, 1), (1.8, 0), (2.4, 0))),
            "brows": clip(brows=ramp((0, 0), (0.4, 0), (1.2, 1), (1.6, 1), (2.4, 0), (3.2, -1), (3.6, -1), (4.4, 0))),
            "jaw": clip(jaw=ramp((0, 0), (0.4, 0), (1.2, 1), (1.6, 1), (2.4, 0), (2.8, 0))),
            "turn": clip(yaw=ramp((0, 0), (1.5, -YAW_MAX), (4.5, YAW_MAX), (6.0, 0))),
        },
        "speech": {"audio": "speech_10s.wav", "audio_16k": "speech_10s_16k.wav", "frames": n25,
                   "arkit_names": [ARKIT_52[k] for k in used], "arkit": m25[:, used].round(4).tolist()},
    }
    (OUT / "tracks.json").write_text(json.dumps(tracks))
    print(json.dumps({"out": str(OUT), "fs": fs, "speech_s": len(speech) / fs, "mouth_channels": len(used),
                      "jaw_p95": round(float(np.percentile(m25[:, ARKIT_52.index("jawOpen")], 95)), 3)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
