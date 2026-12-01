#!/usr/bin/env bash
# D181 step 4: the environment for MaAI train/ on one Ampere or Hopper GPU (CUDA 12.x driver). Idempotent.
# Fetches only public, pinned files; every download is checked by its sha256 where the source publishes one.
set -euo pipefail
cd "$(dirname "$0")"
W=${WORK:-$PWD/work}
mkdir -p "$W"
log() { echo "[setup $(date -u +%H:%M:%S)] $*"; }

command -v uv >/dev/null || { log "installing uv"; python3 -m pip install -q uv; }
[ -x .venv/bin/python ] || { log "python 3.11 venv"; uv venv -q -p 3.11 .venv; }
log "torch 2.3.0 + torchaudio 2.3.0 (cu121)"
uv pip install -q --python .venv/bin/python --index-url https://download.pytorch.org/whl/cu121 torch==2.3.0 torchaudio==2.3.0
uv pip install -q --python .venv/bin/python -r requirements.txt
.venv/bin/python -c "import torch; assert torch.cuda.is_available(), 'no CUDA GPU'; print('GPU', torch.cuda.get_device_name(0), round(torch.cuda.get_device_properties(0).total_memory/2**30,1), 'GB')"

if [ ! -d "$W/MaAI" ]; then
  log "MaAI at 22d585a4 + the affect patch"
  git clone -q https://github.com/MaAI-Kyoto/MaAI "$W/MaAI"
  git -C "$W/MaAI" checkout -q 22d585a49a9b8ede2288c02a074c2161c4037689
  git -C "$W/MaAI" apply "$PWD/patches/maai-22d585a4.patch"
fi

get() {  # url dst sha256|"-"
  if [ ! -s "$2" ]; then log "fetch $(basename "$2")"; curl -sSfL --retry 4 -o "$2.part" "$1" && mv "$2.part" "$2"; fi
  if [ "$3" != "-" ]; then echo "$3  $2" | sha256sum -c --quiet - || { echo "sha256 mismatch: $2"; exit 1; }; fi
}
mkdir -p "$W/ckpt" "$W/data"
get https://dl.fbaipublicfiles.com/librilight/CPC_checkpoints/60k_epoch4-d0f474de.pt "$W/ckpt/60k_epoch4-d0f474de.pt" \
    d0f474de968c7243c20f43dee1626681618f2f150d3e638e82b79e22563b17f1
get https://huggingface.co/maai-kyoto/vap_en_kyoto/resolve/8450d1d8bba95f1e240a82667b29cbc105b4ef78/vap_state_dict_en_kyoto_10hz_20000msec.pt \
    "$W/ckpt/vap_state_dict_en_kyoto_10hz_20000msec.pt" f2d716b22525c4ddfad869e10b09ce890890185b65f46a7a4166e3d4bb11d68b
get https://raw.githubusercontent.com/facebookresearch/seamless_interaction/b61b0324461f05221659cc38a1130f854fdd2855/assets/filelist.csv \
    "$W/data/filelist.csv" -
get https://huggingface.co/datasets/TheAgenticDataCompany/open-yap-1k/resolve/cae5c0617b2e225422076599ef99516b73c637e3/open-yap-1k-sample.tar \
    "$W/data/open-yap-1k-sample.tar" d750c3109461953bae429b23e091c7e9c590a2a1bf6c6bd0f2f57ed08ca6c39a
log "setup done"
