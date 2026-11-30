#!/usr/bin/env bash
# The long-hair job (Q53 option b): one command after setup.sh. Writes run.log and prints ALL_DONE.
#   bash run.sh        (inputs in ./inputs: REF's five cleaned full views, as packed by tools/face/pack_lhm_job.sh)
# 1. LHM++ (LHMPP-700M-PixelShuffle) on the five views -> her Gaussians in the canonical T-pose, as a standard
#    3DGS .ply (the release's scripts/inference/to_gs_ply.py, used as published)
# 2. the same, posed at the release's first sample frame (a check that the export is animatable; not used live)
# Everything below the head is taken on the Mac (tools/face/lhm_layer.py) and attached to her UIKA avatar's root joint.
set -uo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
cd "$HERE"
exec > >(tee -a run.log) 2>&1
eval "$("${CONDA_EXE:-$HOME/miniconda3/bin/conda}" shell.bash hook)"
step() { echo; echo "== $(date -u +%H:%M:%SZ) $*"; }
fail() { echo "FAILED: $*"; echo "ALL_DONE (with failure: $*)"; exit 1; }
IN=$HERE/inputs; OUT=$HERE/out; mkdir -p "$OUT"
n=$(ls "$IN"/*.png 2>/dev/null | wc -l); [ "$n" -ge 1 ] || fail "no inputs/*.png"
nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
conda activate lhmpp
cd LHM-plusplus
W=$(ls -d pretrained_models/*/LHMPP-700M-PixelShuffle* pretrained_models/*/*/LHMPP-700M-PixelShuffle* 2>/dev/null | head -1)
[ -n "$W" ] || fail "weights missing; run setup.sh"

step "1. LHM++ on $n views -> canonical T-pose Gaussians"
python scripts/inference/to_gs_ply.py --model_name LHMPP-700M-PixelShuffle --model_path "$W" \
  --images_dir "$IN" --ref_view "$n" --output "$OUT/her_lhm_tpose.ply" || fail "to_gs_ply (T-pose)"

step "2. posed check at the release's first sample frame"
J=$(ls motion_video/*/smplx_params/*.json 2>/dev/null | head -1)
if [ -z "$J" ]; then python scripts/download_motion_video.py --save-dir . >/dev/null 2>&1 || true
  J=$(ls motion_video/*/smplx_params/*.json 2>/dev/null | head -1); fi
if [ -n "$J" ]; then
  python scripts/inference/to_gs_ply.py --model_name LHMPP-700M-PixelShuffle --model_path "$W" \
    --images_dir "$IN" --ref_view "$n" --pose_dir "$J" --output "$OUT/her_lhm_posed_check.ply" \
    || echo "posed check failed (not needed for the layer)"
else echo "no sample motion found; posed check skipped"; fi

step "pack"
cd "$OUT" && tar czf "$HERE/her_lhm.tar.gz" ./*.ply && ls -la "$HERE/her_lhm.tar.gz"
nvidia-smi --query-gpu=memory.used --format=csv,noheader
echo "ALL_DONE"
