"""Check 0b: download the four M1 models (after Q34 item 4), check free space first, write their SHA-256 into
engine/config/models.lock (A17).

Refuses until `downloads_approved` (Q34 item 4) is answered with models approved. Each download is preceded by a
free-space check: nothing is written beyond the operator's disk limits (26 GiB always free, the engine's files at
most about 40 GB; engine/config/disk.py). After the download
every engine process runs offline (`hub_offline_after_download`, Q34 item 10). Run:
    uv run python -m tools.week0.download_models
The model files go to $AFFECT_MODELS_DIR (default ~/affect-models), outside the repository.
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import sys
import tarfile
import urllib.request
from pathlib import Path

from engine.config import disk
from tools.week0 import common, thresholds

MODELS_DIR = Path(os.environ.get("AFFECT_MODELS_DIR", Path.home() / "affect-models"))
MODELS_LOCK = common.ROOT / "engine" / "config" / "models.lock"
# (name, kind, source, approximate size in GB). Hub ids are the operator's to confirm before running (handoff §6).
MODELS = (
    ("mediapipe_tasks_vision_0.10.35", "npm", "https://registry.npmjs.org/@mediapipe/tasks-vision/-/tasks-vision-0.10.35.tgz", 0.02),
    ("face_landmarker", "url", "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task", 0.01),
    ("kyutai_stt_1b_en_fr", "hub", "kyutai/stt-1b-en_fr-mlx", 2.4),
    ("whisper_small", "hub", "mlx-community/whisper-small-mlx", 0.5),
    ("all_minilm_l6_v2", "hub", "sentence-transformers/all-MiniLM-L6-v2", 0.1),
)
# The Kokoro voice samples for Q1 (M5; D114): the operator listens before choosing; not the engine's TTS choice.
VOICE_SAMPLE_MODELS = (("kokoro_82m", "hub", "hexgrad/Kokoro-82M", 0.37),)
# The real-time interaction models beside the conversation (D161; D181): the barge-in gate's first signal, pipecat's
# backchannel detector (BSD-2-Clause weights, adopted by D181 step 1). The MaAI timing model runs from its own runtime
# (~/affect-models/runtime/timing). MiniCPM-o 4.5 (D155-D156) was withdrawn by D161 and its files removed.
INTERACTION_MODELS = (("backchannel_detector", "hub", "pipecat-ai/backchannel-detector", 0.004),)
# The agent's face (operator decision of 2026-12-01, D164): LAM's MIT WebGL renderer (npm gaussian-splat-renderer-for-lam
# 0.0.9-alpha.1, the build module only) and avatar zips. The sample avatar comes from github.com/aigc3d/LAM_WebRender at
# 12174e94 (asset/arkit/p2-1.zip) and only builds and measures the pipeline; the agent's own avatar is added when the
# operator's reference is approved (Q46). Placed by hand (npm, git), checked by hash like every model.
FACE_MODELS = (("lam_webrender_0.0.9a1", "npm", "gaussian-splat-renderer-for-lam@0.0.9-alpha.1", 0.004),
               ("avatars", "git", "aigc3d/LAM_WebRender@12174e944957fc6445f235c5e0ff7e3e16ba209a", 0.008))
# Hub repositories: the exact revision (the commit listed on 2026-11-29) and the files the runtimes load. Without the
# file list, the MiniLM repository brings 0.98 GB of ONNX, OpenVINO, TensorFlow and Rust copies of a 91 MB model.
HUB_FILES = {
    "kyutai/stt-1b-en_fr-mlx": ("2b995724eef1e964b7ccb6a762b35a665c4abe0d",
                                ["config.json", "model.safetensors", "mimi-pytorch-e351c8d8@125.safetensors",
                                 "tokenizer_en_fr_audio_8000.model"]),
    "mlx-community/whisper-small-mlx": ("45f3915923c7a79a5a5b5a7d909d39aeb0e5630e", ["config.json", "weights.npz"]),
    "pipecat-ai/backchannel-detector": ("4896f4774cdf1a9c5b581b0cd4a0c4000e8bb854",
                                        ["backchannel-fp32.onnx", "model.json", "README.md"]),
    "hexgrad/Kokoro-82M": ("f3ff3571791e39611d31c381e3a41a3af07b4987",
                           ["config.json", "kokoro-v1_0.pth", "voices/a*.pt", "voices/b*.pt"]),
    "sentence-transformers/all-MiniLM-L6-v2": ("1110a243fdf4706b3f48f1d95db1a4f5529b4d41",
                                               ["config.json", "config_sentence_transformers.json", "modules.json",
                                                "sentence_bert_config.json", "1_Pooling/config.json", "model.safetensors",
                                                "tokenizer.json", "tokenizer_config.json", "special_tokens_map.json",
                                                "vocab.txt"]),
}


def spare_gb(path: Path) -> float:
    return disk.room_bytes(path) / 1e9


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _fetch(url: str, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    with urllib.request.urlopen(url, timeout=60) as r, tmp.open("wb") as f:
        shutil.copyfileobj(r, f)
    tmp.replace(dest)


def download(name: str, kind: str, source: str, dest_root: Path) -> Path:
    dest = dest_root / name
    if kind == "hub":
        hub = common.lazy("huggingface_hub", "uv sync --extra engine")
        revision, files = HUB_FILES[source]
        hub.snapshot_download(repo_id=source, revision=revision, allow_patterns=files, local_dir=str(dest))
    elif kind == "npm":
        tgz = dest / "package.tgz"
        _fetch(source, tgz)
        with tarfile.open(tgz) as t:
            t.extractall(dest, filter="data")
        tgz.unlink()
    else:
        _fetch(source, dest / Path(source).name)
    return dest


def main(argv=None) -> int:
    p = common.parser(__doc__)
    p.add_argument("--voice-samples", action="store_true",
                   help="only the Kokoro model and its English voices, for the Q1 listening samples")
    args = p.parse_args(argv)
    ok = common.require_approval("downloads_approved", "hub_offline_after_download")
    if not ok["downloads_approved"].get("models"):
        raise common.Refused("the operator's answer to Q34 item 4 does not approve the models")
    common.require_mac()
    os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
    os.environ.pop("HF_HUB_OFFLINE", None)               # the one online step (spec §7.5); every other process is offline
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    for name, kind, source, size in (VOICE_SAMPLE_MODELS if args.voice_samples else MODELS):
        left = spare_gb(MODELS_DIR)
        if left < size:
            raise common.Refused(f"{name} needs about {size} GB; only {left:.2f} GB within the disk limits")
        if args.dry_run:
            print(f"would download {name} ({kind}: {source}), about {size} GB; {left:.2f} GB spare")
            continue
        print(f"downloading {name} ...")
        download(name, kind, source, MODELS_DIR)
    if args.dry_run:
        return 0
    files = {}
    for f in sorted(MODELS_DIR.rglob("*")):
        if f.is_file() and ".cache" not in f.parts:
            files[f.relative_to(MODELS_DIR).as_posix()] = sha256(f)
    MODELS_LOCK.write_text(json.dumps({"files": files, "root": "$AFFECT_MODELS_DIR",
                                       "note": "SHA-256 of every model file, written by tools/week0/download_models.py (A17)"},
                                      sort_keys=True, indent=1) + "\n")
    if args.voice_samples:
        print(f"{len(files)} files hashed into {MODELS_LOCK.name}; {spare_gb(MODELS_DIR):.2f} GB within the disk limits")
        return 0
    got = {name for name, *_ in MODELS if (MODELS_DIR / name).is_dir() and any((MODELS_DIR / name).rglob("*"))}
    v = thresholds.downloads(len(got), len(MODELS), spare_gb(MODELS_DIR))
    return common.finish(v, args, load="-", note=f"{len(files)} files hashed")


if __name__ == "__main__":
    sys.exit(main())
