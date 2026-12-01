"""Shared constants for the Seamless feature pipeline (research/data-prep/seamless-spec.md).

Everything that names a Seamless stream, a model file or a version lives here, so the spec, the extractor and the
loader cannot drift apart. The A13 denylist (research/build/spec.md, D154) is enforced on every URL built here.
"""
from __future__ import annotations

import hashlib
import re

BASE = "https://dl.fbaipublicfiles.com/seamless_interaction"
META_BASE = "https://raw.githubusercontent.com/facebookresearch/seamless_interaction/main/assets"
META_FILES = ("filelist.csv", "interactions.csv", "participants.csv", "relationships.csv")

# A13: classifier outputs are never requested, opened or stored (engine/dyads/loader.py DENY_FIELDS, plus the
# v4 occlusion file that was once a pickled object array).
DENY = ("emotion_scores", "emotion_valence", "emotion_arousal", "EmotionValenceToken", "EmotionArousalToken",
        "is_occluded")

# Raw media: fetched, reduced to features, deleted. Never stored.
RAW = {"audio": "audio/{fid}.wav", "video": "video/{fid}.mp4"}
# Released streams kept as they are (small; timing and reference only).
RELEASED = {"transcript": "metadata/transcript/{fid}.jsonl", "vad": "metadata/vad/{fid}.jsonl"}
# Released Imitator reference streams (V00: movement and movement_v4; most V02: movement_v4 only). Optional; kept
# only as a cross-check of our own face features, never as a training target unless the operator says so.
REFERENCE = {"FAUValue": "{ver}/FAUValue/{fid}.npy", "is_valid": "{ver}/is_valid/{fid}.npy",
             "alignment_head_rotation": "{ver}/alignment_head_rotation/{fid}.npy",
             "gaze_encodings": "{ver}/gaze_encodings/{fid}.npy"}

# Model files, pinned. The face model is byte-identical to the live one (engine/config/models.lock).
FACE_MODEL_URL = ("https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/"
                  "face_landmarker.task")
FACE_MODEL_SHA256 = "64184e229b263107bc2b804c6625db1341ff2bb731874b0bcc2fe6544e0bc9ff"
STT_REPO = "kyutai/stt-1b-en_fr"                 # the live recogniser (engine/boundary/asr/kyutai.py)
MIMI_FILE = "mimi-pytorch-e351c8d8@125.safetensors"
MIMI_SHA256 = "09b782f0629851a271227fb9d36db65c041790365f11bbe5d3d59369cf863f50"   # models.lock, live
TEXT_MODEL = "sentence-transformers/all-MiniLM-L6-v2"   # the live utterance encoder (engine/boundary/embed.py)

FRAME_S = 0.1          # the live system's clock
VOICE_HOP_S = 0.01     # engine/boundary/voice.py
MIMI_HZ = 12.5         # Mimi frame rate (80 ms)

FILE_ID = re.compile(r"^(V\d+)_S(\d+)_I(\d+)_P(\w+)$")


class Refused(PermissionError):
    pass


def check_deny(s: str) -> str:
    low = s.lower()
    for d in DENY:
        if d.lower() in low:
            raise Refused(f"A13: {s!r} names a refused field ({d})")
    return s


def url(label: str, split: str, tmpl: str, fid: str, ver: str = "movement_v4") -> str:
    return check_deny(f"{BASE}/{label}/{split}/" + tmpl.format(fid=fid, ver=ver))


def interaction_of(fid: str) -> str:
    return fid.rsplit("_P", 1)[0]


def person_of(fid: str) -> str:
    """splits_v3's person key (engine/dyads/calibrate.py person_of): vendor + numeric participant id, letter suffix
    dropped (one person can carry several ids)."""
    m = FILE_ID.match(fid)
    if not m:
        raise ValueError(fid)
    return f"{m.group(1)}_P" + re.match(r"\d+", m.group(4)).group(0)


def v3_bucket(person: str) -> str:
    """The splits_v3 rule (research/harness/splits_v3.py), applied to any vendor: unchanged for V00 people."""
    h = int(hashlib.sha256(("affect-split-v3:" + person).encode()).hexdigest(), 16) % 100
    return "train" if h < 70 else ("val" if h < 85 else "test")
