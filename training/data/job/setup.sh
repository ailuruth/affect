#!/usr/bin/env bash
# One-time set-up of a pod for the Seamless feature job (training/data/README.md). Any Linux pod with an NVIDIA
# GPU (CUDA 12.x driver) and Python 3.12; RunPod's "PyTorch 2.x" templates work. Idempotent. About 5 min.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
cd "$HERE"
SUDO=$([ "$(id -u)" = 0 ] && echo "" || echo sudo)
$SUDO apt-get update -qq
# libEGL/libGLES: MediaPipe's Python wheel loads them even on the CPU delegate; ffmpeg libs come with PyAV's wheel
$SUDO apt-get install -y -qq libegl1 libgles2 libgl1 libsndfile1 >/dev/null
command -v uv >/dev/null || { curl -LsSf https://astral.sh/uv/install.sh | sh; export PATH="$HOME/.local/bin:$PATH"; }
[ -d venv ] || uv venv -q -p 3.12 venv
export VIRTUAL_ENV="$HERE/venv"
uv pip install -q torch==2.9.1 torchaudio --index-url https://download.pytorch.org/whl/cu126
uv pip install -q -r requirements.txt
# models, each checked against the hash the live Mac uses (engine/config/models.lock)
PYTHONPATH="$HERE" venv/bin/python - <<'PY'
from pathlib import Path
from training.data import face, stt, text
face.model_path(Path("models"))                 # MediaPipe face_landmarker.task, sha256-checked
from huggingface_hub import snapshot_download
snapshot_download("kyutai/stt-1b-en_fr")        # Mimi + the STT LM (CC-BY 4.0); Mimi sha256 checked at load
text.load("cpu")                                 # all-MiniLM-L6-v2
print("models ok")
PY
# the pipeline's own tests (synthetic inputs; no download)
PYTHONPATH="$HERE" venv/bin/python -m pytest -q -p no:cacheprovider training/data/tests
nvidia-smi --query-gpu=name,memory.total --format=csv,noheader || true
echo "SETUP_DONE"
