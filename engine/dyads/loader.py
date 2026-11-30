"""The allow-listed Seamless Interaction loader (spec §3.1; D70 widened by D95; A13).

Only these streams are ever requested or opened, on the operator's Mac only:
- `movement/FAUValue`, `movement/is_valid` (the face, D70);
- `metadata/transcript` (words with timestamps, D70);
- head pose and gaze (D95), as the M3 pilot found them (research/build/m3-pilot.md, D117):
  `movement/alignment_head_rotation` [pitch, yaw, roll] (axis order from nods and shakes around his own yes and no
  words; signs not yet confirmed; units radian-like) and `movement/gaze_encodings` [2] (documented as an encoding of
  gaze direction; its axes are not yet confirmed). `movement/head_encodings` (documented as a neural encoding of
  head position and rotation) stays a pilot-only field;
- the audio, read only to compute numbers from it, file by file (D95: pitch, loudness, timing; D168 (c): the turn
  model's frame features for M6), through `audio_once` only: one file to a temporary path, deleted as soon as the
  numbers are taken, even on error. `url` and `fetch` still refuse "audio", so audio can never be kept;
- `metadata/vad`, voice-activity segments as timing numbers only (operator, Q41, D154): `load_vad` refuses any row
  with a key other than `start` and `end`, or a value that is not a number.

`DENY_FIELDS` are refused by name before any URL is built or any file is opened (A13). Every `.npy` is loaded
with allow_pickle=False (one released `is_occluded` file was a pickled object array). Every download first asks
engine/config/disk.py for room within the operator's limits.
"""
from __future__ import annotations

import contextlib
import os
import tempfile
import urllib.request
from pathlib import Path

import numpy as np

from engine.config import disk

BASE = "https://dl.fbaipublicfiles.com/seamless_interaction"
ROOT = Path(__file__).resolve().parents[2] / "research" / "data" / "seamless"
# The person-disjoint dyad split (spec §3.1): splits_v3, the harness's fixed split since D76 (people keyed by their
# numeric ID, because one person can carry several IDs; splits_v2 let such people straddle sides). The build spec's
# text still names splits_v2; the M3 pipeline first ran on it and was moved here by D139.
SPLITS = Path(__file__).resolve().parents[2] / "research" / "harness" / "splits_v3.json"
DENY_FIELDS = ("emotion_scores", "emotion_valence", "emotion_arousal", "EmotionValenceToken", "EmotionArousalToken")
ALLOW_FIELDS = {"movement/FAUValue": "npy", "movement/is_valid": "npy", "metadata/transcript": "jsonl",
                "movement/alignment_head_rotation": "npy", "movement/gaze_encodings": "npy",
                "metadata/vad": "jsonl"}
VAD_KEYS = frozenset({"start", "end"})
PILOT_FIELDS = {"movement/head_encodings": "npy"}
HEAD_AXES = ("HP", "YAW", "TILT")          # columns of movement/alignment_head_rotation (pilot, D117)


class Refused(PermissionError):
    pass


def check_a13(name: str) -> None:
    """A13: a denied field name anywhere in a field, URL or array key is refused."""
    low = str(name).lower()
    for d in DENY_FIELDS:
        if d.lower() in low:
            raise Refused(f"A13: {name!r} names a refused field ({d})")


def load_vad(text: str) -> list:
    """[(start, end)] in seconds from a released VAD .jsonl; refuses any other key or a non-numeric value (D154)."""
    import json
    out = []
    for line in text.splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        if not isinstance(row, dict) or set(row) - VAD_KEYS:
            raise Refused(f"VAD row with fields other than start and end: {sorted(set(row) - VAD_KEYS)}")
        if not all(isinstance(row.get(k), (int, float)) and not isinstance(row.get(k), bool) for k in VAD_KEYS):
            raise Refused("VAD row with a non-numeric start or end")
        out.append((float(row["start"]), float(row["end"])))
    return out


def _ext(field: str, pilot: bool) -> str:
    check_a13(field)
    allowed = dict(ALLOW_FIELDS, **(PILOT_FIELDS if pilot else {}))
    if field not in allowed:
        raise Refused(f"{field!r} is not on the allow-list")
    return allowed[field]


def url(label: str, split: str, field: str, file_id: str, pilot: bool = False) -> str:
    u = f"{BASE}/{label}/{split}/{field}/{file_id}.{_ext(field, pilot)}"
    check_a13(u)
    return u


def path(label: str, split: str, field: str, file_id: str, pilot: bool = False, root: Path = ROOT) -> Path:
    return Path(root) / "s3" / label / split / field / f"{file_id}.{_ext(field, pilot)}"


def fetch(label: str, split: str, field: str, file_id: str, pilot: bool = False, root: Path = ROOT,
          min_room_bytes: int = 50_000_000) -> Path:
    """Download one allow-listed file (skipped if present). Refuses below the operator's disk limits."""
    dst = path(label, split, field, file_id, pilot, root)
    if dst.exists():
        return dst
    if disk.room_bytes(root if Path(root).exists() else root.parent) < min_room_bytes:
        raise Refused("no room within the operator's disk limits")
    src = url(label, split, field, file_id, pilot)
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.with_suffix(dst.suffix + ".part")
    urllib.request.urlretrieve(src, tmp)
    os.replace(tmp, dst)
    return dst


def load_npy(p: Path) -> np.ndarray:
    check_a13(p.name)
    check_a13(str(p.parent))
    return np.load(p, allow_pickle=False)


AUDIO_EXT = "wav"


@contextlib.contextmanager
def audio_once(label: str, split: str, file_id: str, root: Path = ROOT, opener=urllib.request.urlretrieve):
    """Yield the path of one Seamless audio file, downloaded to a temporary file that is deleted on exit, even on
    error (D95, D168 c): its numbers are taken inside the block and the audio is never kept. Refuses below the
    operator's disk limits (room for the file and a margin)."""
    for part in (label, split, file_id):
        check_a13(part)
    if disk.room_bytes(root if Path(root).exists() else Path(root).parent) < 500_000_000:
        raise Refused("no room within the operator's disk limits")
    u = f"{BASE}/{label}/{split}/audio/{file_id}.{AUDIO_EXT}"
    tmpdir = Path(root) / "tmp_audio"
    tmpdir.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(suffix=".wav", dir=tmpdir)
    os.close(fd)
    try:
        opener(u, tmp)
        yield Path(tmp)
    finally:
        try:
            os.unlink(tmp)
        except OSError:
            pass
