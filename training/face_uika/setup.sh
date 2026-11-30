#!/usr/bin/env bash
# One-time set-up for the UIKA face job on one Ampere or Hopper GPU (A40, A100, H100; Blackwell lacks CUDA 11.8/12.1).
# Two conda environments, as each release specifies: UIKA (CUDA 11.8, torch 2.3.0) and LAM (CUDA 12.1, its own script,
# with the ARKit export's FBX SDK and Blender). Every fix from the operator's LAM run of 2026-12-01 is folded in.
# FLAME 2023 for UIKA: either already in UIKA/model_zoo/human_parametric_models/ (flame2023.pkl, FLAME_masks.pkl), or
# FLAME_USERNAME and FLAME_PWD set in this shell (used only for that download; never written anywhere).
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
UIKA_COMMIT=c539f41df842ff21faba49cd60e65e73774e8fbd
LAM_COMMIT=339573649dd93df4cba8093a964e85a80d1b61f3
SUDO=$([ "$(id -u)" = 0 ] && echo "" || echo sudo)
$SUDO apt-get update -qq && $SUDO apt-get install -y -qq git wget zip unzip libxrender1 libxi6 libxkbcommon0 libsm6 \
  libgl1 libxfixes3 libxxf86vm1 libegl1 >/dev/null
if ! command -v conda >/dev/null; then
  wget -q https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh -O /tmp/mc.sh
  bash /tmp/mc.sh -b -p "$HOME/miniconda3"
fi
eval "$("${CONDA_EXE:-$HOME/miniconda3/bin/conda}" shell.bash hook)"
cd "$HERE"
# ---- UIKA (README, Installation)
[ -d UIKA ] || git clone -q https://github.com/ant-research/UIKA.git
(cd UIKA && git checkout -q "$UIKA_COMMIT")
conda env list | grep -q "^uika " || conda create -y -q -n uika python=3.10
conda activate uika
conda install -y -q -c "nvidia/label/cuda-11.8.0" cuda=11.8.0
pip install -q torch==2.3.0 torchvision==0.18.0 torchaudio==2.3.0 --index-url https://download.pytorch.org/whl/cu118
pip install -q -U xformers==0.0.26.post1 --index-url https://download.pytorch.org/whl/cu118
(cd UIKA && pip install -q -r install/requirements.txt --no-build-isolation)
(cd UIKA && python install/prepare_assets.py --metrics) || true          # FLAME is checked below
F=UIKA/model_zoo/human_parametric_models
if [ ! -f "$F/flame2023.pkl" ] || [ ! -f "$F/FLAME_masks.pkl" ]; then
  : "${FLAME_USERNAME:?put flame2023.pkl and FLAME_masks.pkl in $F, or set FLAME_USERNAME and FLAME_PWD}"
  urle() { python -c "import sys, urllib.parse; print(urllib.parse.quote(sys.argv[1], safe=''))" "$1"; }
  U=$(urle "$FLAME_USERNAME"); P=$(urle "$FLAME_PWD")
  wget -q --post-data "username=$U&password=$P" -O /tmp/FLAME2023.zip \
    'https://download.is.tue.mpg.de/download.php?domain=flame&sfile=FLAME2023.zip&resume=1'
  wget -q --post-data "username=$U&password=$P" -O /tmp/FLAME_masks.zip \
    'https://download.is.tue.mpg.de/download.php?domain=flame&sfile=FLAME_masks.zip&resume=1'
  unzip -o -q /tmp/FLAME2023.zip -d /tmp/flame && unzip -o -q /tmp/FLAME_masks.zip -d /tmp/flame
  cp "$(find /tmp/flame -name flame2023.pkl | head -1)" "$F/" && cp "$(find /tmp/flame -name FLAME_masks.pkl | head -1)" "$F/"
  rm -rf /tmp/FLAME2023.zip /tmp/FLAME_masks.zip /tmp/flame
fi
(cd UIKA && python install/prepare_assets.py --metrics --verify-only)
conda deactivate
# ---- LAM (training/face_lam/setup.sh, all fixes folded in)
[ -d LAM ] || git clone -q https://github.com/aigc3d/LAM.git
(cd LAM && git checkout -q "$LAM_COMMIT")
conda env list | grep -q "^lam " || conda create -y -q -n lam python=3.10
conda activate lam
(cd LAM && sh ./scripts/install/install_cu121.sh)
pip install -q huggingface_hub patool scipy
(cd LAM && [ -d model_zoo/lam_models ] || {
  huggingface-cli download 3DAIGC/LAM-assets --local-dir ./tmp
  tar -xf ./tmp/LAM_assets.tar && rm ./tmp/LAM_assets.tar
  tar -xf ./tmp/thirdparty_models.tar && rm -r ./tmp/
  huggingface-cli download 3DAIGC/LAM-20K --local-dir ./model_zoo/lam_models/releases/lam/lam-20k/step_045500/; })
(cd LAM && [ -f fbx-2020.3.4-cp310-cp310-manylinux1_x86_64.whl ] || \
  wget -q https://virutalbuy-public.oss-cn-hangzhou.aliyuncs.com/share/aigc3d/data/LAM/fbx-2020.3.4-cp310-cp310-manylinux1_x86_64.whl)
(cd LAM && pip install -q fbx-2020.3.4-cp310-cp310-manylinux1_x86_64.whl)
(cd LAM && [ -x thirdparties/blender/blender ] || { mkdir -p thirdparties
  wget -q https://download.blender.org/release/Blender4.0/blender-4.0.2-linux-x64.tar.xz
  tar -xf blender-4.0.2-linux-x64.tar.xz -C thirdparties && mv thirdparties/blender-4.0.2-linux-x64 thirdparties/blender; })
(cd LAM && [ -f assets/sample_oac/template_file.fbx ] || { wget -q https://virutalbuy-public.oss-cn-hangzhou.aliyuncs.com/share/aigc3d/data/LAM/sample_oac.tar
  tar -xf sample_oac.tar -C assets/; })
conda deactivate
echo SETUP_DONE
