#!/usr/bin/env bash
# The UIKA face job (D167): one command after setup.sh, on one Ampere or Hopper GPU. Writes run.log and prints ALL_DONE.
#   bash run.sh            (inputs in ./inputs: selected/ with the 25 references, front.png for the LAM baseline)
# Steps:
#   1. UIKA on all 25 references: canonical Gaussians (uika_export.py) and UIKA's own orbit preview video
#   2. the template rig: the LAM authors' ARKit export on the mean FLAME (lam_template.py)
#   3. the conversion into LAM's renderer format (uika_to_lam.py) -> out/her_uika.zip
#   4. likeness, leave one out over REF's views (inputs/selected/clean__*.png): track the view (LAM's tracker), render
#      UIKA built WITHOUT that view at its camera and pose, render the current LAM avatar (from front.png) the same way
#   5. metrics with UIKA's published tools/metrics/evaluate.py (--mode self: PSNR, SSIM, LPIPS, L1, AKD, CSIM, AED, APD)
# A view whose tracking fails is reported and dropped, never forced.
set -uo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
cd "$HERE"
exec > >(tee -a run.log) 2>&1
eval "$("${CONDA_EXE:-$HOME/miniconda3/bin/conda}" shell.bash hook)"
step() { echo; echo "== $(date -u +%H:%M:%SZ) $*"; }
fail() { echo "FAILED: $*"; echo "ALL_DONE (with failure: $*)"; exit 1; }
IN=$HERE/inputs; OUT=$HERE/out; mkdir -p "$OUT"
[ -d "$IN/selected" ] && [ -f "$IN/front.png" ] || fail "inputs/selected/ and inputs/front.png are needed"
nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
MOTION=$(ls -d "$HERE"/UIKA/assets/motion/*/ | head -1)

step "1. UIKA on all references"
conda activate uika
(cd UIKA && PYTHONPATH=$PWD python ../uika_export.py --config configs/infer_uika.yaml \
   inference.image_input="$IN/selected" inference.motion_dir="$MOTION" inference.output_dir="$OUT/uika") || fail "uika_export"
(cd UIKA && PYTHONPATH=$PWD python -m uika.launch infer.uika --config configs/infer_uika.yaml \
   inference.image_input="$IN/selected" inference.motion_dir="$MOTION" inference.camera_path=orbit \
   inference.output_dir="$OUT/uika_preview") || echo "preview render failed (not needed for the avatar)"
conda deactivate

step "2. the template rig"
conda activate lam
(cd LAM && PYTHONPATH=$PWD python ../lam_template.py --out "$OUT/template" --blender ./thirdparties/blender/blender) || fail "lam_template"

step "3. conversion"
python uika_to_lam.py --template "$OUT/template/template.zip" --xyz "$OUT/uika/cano_xyz.ply" \
  --offset "$OUT/uika/cano_offset.ply" --out "$OUT/her_uika.zip" --name her_uika | tee "$OUT/convert.json" || fail "conversion"

step "4. likeness, leave one out over REF's views"
mkdir -p "$OUT/likeness"
for v in "$IN"/selected/clean__*.png; do
  name=$(basename "$v" .png); d="$OUT/likeness/$name"; mkdir -p "$d"
  (cd LAM && PYTHONPATH=$PWD python ../lam_track.py --image "$v" --out "$d/track") || { echo "DROPPED $name: tracking failed"; rm -rf "$d"; continue; }
  mkdir -p "$d/refs" && for f in "$IN"/selected/*.png; do [ "$f" = "$v" ] || ln -sf "$f" "$d/refs/"; done
  conda deactivate; conda activate uika
  (cd UIKA && PYTHONPATH=$PWD python -m uika.launch infer.uika --config configs/infer_uika.yaml \
     inference.image_input="$d/refs" inference.motion_dir="$d/track" inference.camera_path=motion \
     inference.save_frames=true inference.save_video=false inference.output_dir="$d/uika") || echo "UIKA render failed for $name"
  conda deactivate; conda activate lam
  (cd LAM && PYTHONPATH=$PWD python ../lam_render.py --image "$IN/front.png" --motion "$d/track" --out "$d/lam") || echo "LAM render failed for $name"
done

step "5. metrics (UIKA's evaluate.py, as published)"
python - "$OUT/likeness" <<'PY'
import sys, shutil
from pathlib import Path
from PIL import Image
root = Path(sys.argv[1])
for kind in ("uika", "lam", "gt"):
    (root / f"_{kind}").mkdir(exist_ok=True)
for d in sorted(p for p in root.iterdir() if p.is_dir() and not p.name.startswith("_")):
    gt = d / "track" / "images" / "00000_00.png"
    u = sorted((d / "uika" / "frames").glob("*.png")) if (d / "uika" / "frames").exists() else []
    l = d / "lam" / "00000.png"
    if not (gt.exists() and u and l.exists()):
        print("skipped", d.name); continue
    g = Image.open(gt).convert("RGB")
    for kind, src in (("uika", u[0]), ("lam", l)):            # renders resized to the ground truth's size
        Image.open(src).convert("RGB").resize(g.size, Image.LANCZOS).save(root / f"_{kind}" / f"{d.name}.png")
    g.save(root / "_gt" / f"{d.name}.png")
print("views scored:", len(list((root / "_gt").glob("*.png"))))
PY
conda deactivate; conda activate uika
for kind in uika lam; do
  (cd UIKA && python tools/metrics/evaluate.py --mode self --pred-dir "$OUT/likeness/_$kind" \
     --gt-dir "$OUT/likeness/_gt" --output "$OUT/metrics_$kind.csv") || echo "metrics failed for $kind"
done
conda deactivate

step "6. results"
nvidia-smi --query-gpu=memory.used --format=csv,noheader
tar -czf "$HERE/results.tar.gz" -C "$OUT" her_uika.zip convert.json uika/export.json metrics_uika.csv metrics_lam.csv \
  likeness/_uika likeness/_lam likeness/_gt uika_preview 2>/dev/null || true
echo "bring back: $HERE/results.tar.gz and $HERE/run.log"
echo ALL_DONE
