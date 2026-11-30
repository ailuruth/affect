#!/usr/bin/env bash
# One-time set-up of LAM on a Linux GPU machine with CUDA 12.1 (the operator's cloud; D164). Follows the release's
# README and tools/AVATAR_EXPORT_GUIDE.md, pinned to the commit read on 2026-12-01.
set -euo pipefail
# Blender 4.0.2's shared libraries (operator's GPU run of 2026-12-01, Ubuntu)
sudo apt-get update && sudo apt-get install -y libxrender1 libxi6 libxkbcommon0 libsm6 libgl1 libxfixes3 libxxf86vm1 libegl1
LAM_COMMIT=339573649dd93df4cba8093a964e85a80d1b61f3
git clone https://github.com/aigc3d/LAM.git && cd LAM && git checkout "$LAM_COMMIT"
sh ./scripts/install/install_cu121.sh
pip install huggingface_hub patool pathlib
# assets and weights (the README's Hugging Face route)
huggingface-cli download 3DAIGC/LAM-assets --local-dir ./tmp
tar -xf ./tmp/LAM_assets.tar && rm ./tmp/LAM_assets.tar
tar -xf ./tmp/thirdparty_models.tar && rm -r ./tmp/
huggingface-cli download 3DAIGC/LAM-20K --local-dir ./model_zoo/lam_models/releases/lam/lam-20k/step_045500/
# the ARKit export (tools/AVATAR_EXPORT_GUIDE.md): the authors' FBX SDK wheel, Blender 4.0.2, their template files
wget https://virutalbuy-public.oss-cn-hangzhou.aliyuncs.com/share/aigc3d/data/LAM/fbx-2020.3.4-cp310-cp310-manylinux1_x86_64.whl
pip install fbx-2020.3.4-cp310-cp310-manylinux1_x86_64.whl
mkdir -p thirdparties && wget -q https://download.blender.org/release/Blender4.0/blender-4.0.2-linux-x64.tar.xz
tar -xf blender-4.0.2-linux-x64.tar.xz -C thirdparties && mv thirdparties/blender-4.0.2-linux-x64 thirdparties/blender
wget https://virutalbuy-public.oss-cn-hangzhou.aliyuncs.com/share/aigc3d/data/LAM/sample_oac.tar
tar -xf sample_oac.tar -C assets/
echo "set-up done; next (inside LAM/): PYTHONPATH=\$PWD python ../lam_export.py --image ../front.png --out ../export"
