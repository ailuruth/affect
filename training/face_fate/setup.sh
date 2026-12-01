#!/usr/bin/env bash
# One-time set-up for her video avatar (D173/D174) on one Ampere or Hopper GPU (A40, A100, H100; >= 24 GB).
# Four released projects at pinned commits, each in its own conda environment exactly as its repository specifies:
#   MICA (identity) @ af22e7a, metrical-tracker (per-frame FLAME) @ c2a5172, INSTA (data layout, matting) @ 3982701,
#   FATE (the avatar) @ d6fefa7. Plus an ArcFace environment for the frame filter.
# FLAME 2020 is needed by all of them: set FLAME_USERNAME and FLAME_PWD in this shell (used only for that download,
# never written anywhere), or put FLAME2020.zip next to this script.
# The two completion weights behind interactive links are placed by hand (README): weights/spherehead-ckpt-025000.pkl
# and weights/modnet_webcam_portrait_matting.ckpt. Without them run.sh skips the completion step and says so.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
MICA_SHA=af22e7a5810d474bc28a1433db533723d6bd2b07
MT_SHA=c2a517244759d7eeaa0e84893d6748e75293f81a
INSTA_SHA=39827018dff9fef7e34bbe14e54077a5cbc01d5b
FATE_SHA=d6fefa788d34761a6c0245358633327419a19b3a
SUDO=$([ "$(id -u)" = 0 ] && echo "" || echo sudo)
$SUDO apt-get update -qq && $SUDO apt-get install -y -qq git wget unzip ffmpeg cmake build-essential libgl1 \
  libglib2.0-0 libegl1 >/dev/null
if ! command -v conda >/dev/null; then
  wget -q https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh -O /tmp/mc.sh
  bash /tmp/mc.sh -b -p "$HOME/miniconda3"
fi
CONDA_BASE=$("${CONDA_EXE:-$HOME/miniconda3/bin/conda}" info --base)
eval "$("$CONDA_BASE/bin/conda" shell.bash hook)"
cd "$HERE"
log() { echo; echo "== $(date -u +%H:%M:%SZ) $*"; }
envexists() { conda env list | awk '{print $1}' | grep -qx "$1"; }

log "FLAME 2020 (once, for all four)"
if [ ! -f FLAME2020.zip ] || [ ! -f TextureSpace.zip ]; then
  : "${FLAME_USERNAME:?set FLAME_USERNAME and FLAME_PWD, or put FLAME2020.zip and TextureSpace.zip next to setup.sh}"
  urle() { python3 -c "import sys, urllib.parse; print(urllib.parse.quote(sys.argv[1], safe=''))" "$1"; }
  U=$(urle "$FLAME_USERNAME"); P=$(urle "$FLAME_PWD")
  [ -f FLAME2020.zip ] || wget -q --post-data "username=$U&password=$P" -O FLAME2020.zip \
    'https://download.is.tue.mpg.de/download.php?domain=flame&sfile=FLAME2020.zip&resume=1'
  [ -f TextureSpace.zip ] || wget -q --post-data "username=$U&password=$P" -O TextureSpace.zip \
    'https://download.is.tue.mpg.de/download.php?domain=flame&resume=1&sfile=TextureSpace.zip'
fi
wget -q -nc 'https://files.is.tue.mpg.de/tbolkart/FLAME/FLAME_masks.zip' -O FLAME_masks.zip || true
mkdir -p flame2020 && unzip -o -q FLAME2020.zip -d flame2020
# some copies of FLAME2020.zip hold their files inside a FLAME2020/ folder: flatten it
if [ ! -f flame2020/generic_model.pkl ] && [ -d flame2020/FLAME2020 ]; then mv flame2020/FLAME2020/* flame2020/ && rmdir flame2020/FLAME2020; fi
[ -f flame2020/generic_model.pkl ] || { echo "FLAME2020.zip has no generic_model.pkl"; exit 1; }
[ -f TextureSpace.zip ] || { echo "TextureSpace.zip is missing: metrical-tracker needs FLAME's texture space. Put it next to setup.sh (flame.is.tue.mpg.de, Downloads, 'FLAME texture space') or set FLAME_USERNAME and FLAME_PWD"; exit 1; }

log "MICA (identity), as its install.sh does, without the interactive prompt"
[ -d MICA ] || git clone -q https://github.com/Zielon/MICA.git
(cd MICA && git checkout -q "$MICA_SHA" && mkdir -p data/FLAME2020 data/pretrained && cp -r ../flame2020/* data/FLAME2020/)
envexists MICA || conda env create -q -f MICA/environment.yml
conda activate MICA
pip install -q gdown
# MICA's weights: the copy the operator bundled (weights_manual/mica.tar) first; Google Drive's quota often refuses gdown
if [ ! -f MICA/data/pretrained/mica.tar ] && [ -f "$HERE/weights_manual/mica.tar" ]; then
  cp "$HERE/weights_manual/mica.tar" MICA/data/pretrained/mica.tar
fi
[ -f MICA/data/pretrained/mica.tar ] || gdown -q --id 1bYsI_spptzyuFmfLYqYkcJA6GZWZViNt -O MICA/data/pretrained/mica.tar
[ -f MICA/data/pretrained/mica.tar ] || { echo "MICA weights missing: put mica.tar in weights_manual/ (README)"; exit 1; }
mkdir -p ~/.insightface/models
# InsightFace's model packs: the operator's bundled copies (weights_manual/) first, then Google Drive
for pack in antelopev2:16PWKI_RjjbE4_kqpElG-YFqe8FpXjads buffalo_l:1navJMy0DTr1_DHjLWu1i48owCPvXWfYc; do
  name=${pack%%:*}; id=${pack#*:}
  if [ ! -d ~/.insightface/models/$name ]; then
    if [ -f "$HERE/weights_manual/$name.zip" ]; then
      cp "$HERE/weights_manual/$name.zip" ~/.insightface/models/$name.zip
    else
      gdown -q --id "$id" -O ~/.insightface/models/$name.zip
    fi
    unzip -o -q ~/.insightface/models/$name.zip -d ~/.insightface/models/$name
  fi
done
pip install -q opencv-python                      # the frame filter (tools/face/video_filter.py) runs here, with buffalo_l
conda deactivate

log "metrical-tracker, as its install.sh does (its bare 'username and password input' line skipped)"
[ -d metrical-tracker ] || git clone -q https://github.com/Zielon/metrical-tracker.git
(cd metrical-tracker && git checkout -q "$MT_SHA" && mkdir -p data/FLAME2020 && cp -r ../flame2020/* data/FLAME2020/ \
  && mv -f data/FLAME2020/Readme.pdf data/FLAME2020/Readme_FLAME.pdf 2>/dev/null || true)
[ -f TextureSpace.zip ] && unzip -o -q TextureSpace.zip -d metrical-tracker/data/FLAME2020/
unzip -o -q FLAME_masks.zip -d metrical-tracker/data/FLAME2020/
if [ ! -f metrical-tracker/data/head_template_mesh.obj ] && [ ! -d metrical-tracker/data/mesh_done ]; then
  wget -q -O mesh.zip "https://keeper.mpdl.mpg.de/f/f158a430ef754edba5ec/?dl=1" && unzip -o -q mesh.zip -d metrical-tracker/data/ \
    && cp -r metrical-tracker/data/mesh/* metrical-tracker/data/ && rm -rf metrical-tracker/data/mesh && mkdir -p metrical-tracker/data/mesh_done
fi
envexists tracker || conda env create -q -f metrical-tracker/environment.yml

log "INSTA (data layout, matting, parsing), as its scripts/install.sh does"
[ -d INSTA ] || git clone -q https://github.com/Zielon/INSTA.git
(cd INSTA && git checkout -q "$INSTA_SHA")
(cd INSTA/scripts && { envexists rta || conda env create -q -f environment.yml; } \
  && if [ ! -d dependencies/RobustVideoMatting ]; then sed -i 's/^conda env create -f environment.yml$/true/' install.sh && bash install.sh; fi)
# FATE's patch (its README; the maintainer's answer in FateAvatar issue #4): dump the FLAME attributes its loader reads
sed -i "s/^    params = \['exp'\]$/    params = ['exp', 'shape', 'eyes', 'jaw', 'eyelids']/" INSTA/scripts/transforms.py
grep -q "params = \['exp', 'shape', 'eyes', 'jaw', 'eyelids'\]" INSTA/scripts/transforms.py || { echo "transforms.py patch failed"; exit 1; }
# generate.sh hard-codes /home/$USER/miniconda3; point it at this machine's conda
sed -i "s|^PYTHON_ENV=.*|PYTHON_ENV=$CONDA_BASE/etc/profile.d/conda.sh|" INSTA/scripts/generate.sh

log "FATE, from its environment.yml, with torch pinned to a CUDA build (the yml pins none; cu116 is 1.12.1's newest)"
[ -d FateAvatar ] || git clone -q --recursive https://github.com/zjwfufu/FateAvatar.git
(cd FateAvatar && git checkout -q "$FATE_SHA" && git submodule update -q --init --recursive)
envexists FateAvatar || conda env create -q -f FateAvatar/environment.yml
conda activate FateAvatar
pip install -q torch==1.12.1+cu116 torchvision==0.13.1+cu116 torchaudio==0.12.1 \
  --extra-index-url https://download.pytorch.org/whl/cu116
conda install -y -q -c "nvidia/label/cuda-11.6.2" cuda-nvcc cuda-toolkit >/dev/null
conda install -y -q -c conda-forge "gxx_linux-64=11" >/dev/null               # CUDA 11.6 accepts gcc <= 11
export CUDA_HOME=$CONDA_PREFIX
cd FateAvatar/submodules
grep -q "<cstdint>" diff-gaussian-rasterization/cuda_rasterizer/rasterizer_impl.h || \
  sed -i '1i #include <cstdint>' diff-gaussian-rasterization/cuda_rasterizer/rasterizer_impl.h
pip install -q ./diff-gaussian-rasterization ./simple-knn
[ -d pytorch3d ] || git clone -q https://github.com/facebookresearch/pytorch3d.git
(cd pytorch3d && git checkout -q v0.7.7 && pip install -q .)
pip install -q cmake dlib
(cd 3DDFA_V2 && bash build.sh)
(cd nvdiffrast && pip install -q .)
cd "$HERE/FateAvatar"
mkdir -p weights
cp ../flame2020/generic_model.pkl weights/
W() { [ -f "weights/$1" ] || wget -q -O "weights/$1" "$2" || { rm -f "weights/$1"; echo "could not fetch $1"; }; }
W GFPGANv1.3.pth https://github.com/TencentARC/GFPGAN/releases/download/v1.3.0/GFPGANv1.3.pth
W vgg16.pt https://nvlabs-fi-cdn.nvidia.com/stylegan2-ada-pytorch/pretrained/metrics/vgg16.pt
W shape_predictor_68_face_landmarks.dat \
  https://github.com/italojs/facial-landmarks-recognition/raw/master/shape_predictor_68_face_landmarks.dat
W parsing_parsenet.pth https://github.com/sczhou/CodeFormer/releases/download/v0.1.0/parsing_parsenet.pth
W 79999_iter.pth "https://keeper.mpdl.mpg.de/f/a3c400dc55b84b10a7d1/?dl=1"     # the same face-parsing weights, INSTA's mirror
if [ ! -f weights/modnet_webcam_portrait_matting.ckpt ]; then
  if gdown -q --folder 1umYmlCulvIFNaqPjwod1SayFmSRHziyR -O /tmp/modnet && [ -f /tmp/modnet/modnet_webcam_portrait_matting.ckpt ]; then
    cp /tmp/modnet/modnet_webcam_portrait_matting.ckpt weights/
  else
    echo "MODNet: place weights/modnet_webcam_portrait_matting.ckpt by hand (README)"
  fi
fi
for f in ../weights_manual/*; do
  case "$(basename "$f")" in mica.tar|antelopev2.zip|buffalo_l.zip) continue ;; esac     # placed above, not FATE's
  [ -f "$f" ] && cp "$f" weights/
done 2>/dev/null || true
# pre-cache the perceptual-loss networks torchvision and lpips download on first use
python -c "import torchvision, lpips; torchvision.models.vgg16(weights=torchvision.models.VGG16_Weights.DEFAULT); lpips.LPIPS(net='vgg')" \
  >/dev/null 2>&1 || echo "VGG pre-cache failed; the first training step will download it"
conda deactivate
echo "SETUP_DONE"
