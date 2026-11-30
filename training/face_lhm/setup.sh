#!/usr/bin/env bash
# One-time set-up for the long-hair job (Q53 option b) on one Ampere or Hopper GPU (A40, A100, H100; >= 16 GB).
# LHM++ (Qiu et al., aigc3d/LHM-plusplus, Apache-2.0) at a pinned commit, installed exactly as its README specifies
# (python 3.10, CUDA 12.1, torch 2.3.0). Weights: LHMPP-700M-PixelShuffle (the release's default and one of the two
# models with Gaussian-PLY export; 5.2 GB, ModelScope, Apache-2.0) and the LHMPP-Prior bundle (7.7 GB).
# Licence note: the prior bundle redistributes MPI's body models (SMPL-X, SMPL, FLAME); those keep their own
# non-commercial research licences, the same terms the operator accepted for FLAME 2023 (D167).
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
LHMPP_COMMIT=906b5d9fb967ab42efb92f6fa55bf22cac86b653
SUDO=$([ "$(id -u)" = 0 ] && echo "" || echo sudo)
$SUDO apt-get update -qq && $SUDO apt-get install -y -qq git wget libgl1 libglib2.0-0 libegl1 >/dev/null
if ! command -v conda >/dev/null; then
  wget -q https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh -O /tmp/mc.sh
  bash /tmp/mc.sh -b -p "$HOME/miniconda3"
fi
eval "$("${CONDA_EXE:-$HOME/miniconda3/bin/conda}" shell.bash hook)"
cd "$HERE"
[ -d LHM-plusplus ] || git clone -q https://github.com/aigc3d/LHM-plusplus.git
(cd LHM-plusplus && git checkout -q "$LHMPP_COMMIT")
conda env list | grep -q "^lhmpp " || conda create -y -q -n lhmpp python=3.10
conda activate lhmpp
conda install -y -q -c "nvidia/label/cuda-12.1.0" cuda-toolkit=12.1.0      # nvcc for pointops
cd LHM-plusplus
# ---- the README's "Environment Setup", in its order
pip install -q torch==2.3.0 torchvision==0.18.0 torchaudio==2.3.0 --index-url https://download.pytorch.org/whl/cu121
pip install -q -U xformers==0.0.26.post1 --index-url https://download.pytorch.org/whl/cu121
pip install -q -r requirements.txt
pip install -q "rembg[cpu]"
(cd lib/pointops && python setup.py install >/dev/null)
pip install -q spconv-cu121
pip install -q https://data.pyg.org/whl/torch-2.3.0+cu121/torch_scatter-2.1.2+pt23cu121-cp310-cp310-linux_x86_64.whl
pip install -q --no-index --no-cache-dir pytorch3d \
  -f https://dl.fbaipublicfiles.com/pytorch3d/packaging/wheels/py310_cu121_pyt230/download.html
pip install -q git+https://github.com/ashawkey/diff-gaussian-rasterization/
pip install -q git+https://github.com/camenduru/simple-knn/
pip install -q gsplat==1.4.0 --index-url https://docs.gsplat.studio/whl/pt23cu121
# ---- weights (the README's download script: HuggingFace first, ModelScope as fallback)
python scripts/download_pretrained_models.py --prior
python scripts/download_pretrained_models.py --models
ls -d pretrained_models/*/LHMPP-700M-PixelShuffle* pretrained_models/*/*/LHMPP-700M-PixelShuffle* 2>/dev/null | head -1 \
  || { echo "LHMPP-700M-PixelShuffle weights not found after download"; exit 1; }
echo "SETUP_DONE"
