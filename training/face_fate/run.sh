#!/usr/bin/env bash
# Her video avatar (D173/D174): one command after setup.sh. Writes run.log and prints ALL_DONE at the end.
#   bash run.sh                 (inputs/video.mp4: the operator's clip; inputs/ref/*.png: REF's cleaned views)
#   COMPLETION=0 bash run.sh    (skip FATE's full-head completion: Q55)
# 1. frame filter: ArcFace against REF's views; the longest same-person span is kept (all spans are reported)
# 2. MICA: her identity from the kept frame nearest to frontal
# 3. metrical-tracker: per-frame FLAME and camera (as released)
# 4. INSTA generate.sh: the data layout FATE reads, with matting and face parsing (as released, FATE's patch applied)
# 5. FATE: mono training; then, if the completion weights are present, pseudo views and the full-head avatar
# 6. export: avatar.npz and testvectors.npz in the page's format -> her_fate.zip
# A failing step stops the run with its name and still prints ALL_DONE (with failure).
# Resumable: a step whose output already exists is skipped (rerun after a late failure without redoing the 7-h tracking;
# delete a step's output to redo it). No `set -u`: conda's deactivate scripts fail under it.
set -o pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
cd "$HERE"
exec > >(tee -a run.log) 2>&1
for c in "${CONDA_EXE:-}" /opt/conda/bin/conda "$HOME/miniconda3/bin/conda" "$HOME/anaconda3/bin/conda"; do
  if [ -n "$c" ] && [ -x "$c" ]; then export PATH="$(dirname "$c"):$PATH"; break; fi
done
CONDA_BASE=$(conda info --base)
eval "$("$CONDA_BASE/bin/conda" shell.bash hook)"
step() { echo; echo "== $(date -u +%H:%M:%SZ) $*"; }
fail() { echo "FAILED: $*"; echo "ALL_DONE (with failure: $*)"; exit 1; }
IN=$HERE/inputs; OUT=$HERE/out; SUBJ=her
mkdir -p "$OUT"
[ -f "$IN/video.mp4" ] || fail "inputs/video.mp4 is missing"
ls "$IN"/ref/front.png >/dev/null 2>&1 || fail "inputs/ref/front.png (REF's cleaned front view) is missing"
nvidia-smi --query-gpu=name,memory.total --format=csv,noheader

# Retraining from a saved layout (e.g. ~/affect-models/face/her_fate_work.tar unpacked here): FATE reads only step 4's
# output, so with it present steps 1-4 are skipped whole.
if [ -f "FateAvatar/data/insta/$SUBJ/transforms_train.json" ]; then
  step "1-4. skipped: FateAvatar/data/insta/$SUBJ already holds FATE's input layout"
  NF=$(ls "FateAvatar/data/insta/$SUBJ/images" 2>/dev/null | wc -l)
else
step "1. frame filter (ArcFace against REF's views)"
if [ -f "metrical-tracker/input/$SUBJ/front_frame.txt" ] && [ -f "$OUT/filter/report.json" ]; then echo "done before: skipped"; else
conda activate MICA
python video_filter.py --video "$IN/video.mp4" --ref "$IN/ref" --out "$OUT/filter" --models "$HOME/.insightface" \
  || fail "frame filter"
python - "$OUT/filter/report.json" "$HERE/metrical-tracker/input/$SUBJ" "$OUT/filter/frames" <<'PY' || fail "no same-person span of >= 1 s"
import json, shutil, sys
from pathlib import Path
rep = json.loads(Path(sys.argv[1]).read_text()); dst = Path(sys.argv[2]) / "source"; src = Path(sys.argv[3])
sp = max(rep["spans"], key=lambda s: s["last"] - s["first"])            # the longest same-person span
print(json.dumps({"spans": rep["spans"], "kept_for_tracking": sp, "sensitivity": rep["sensitivity"]}))
if dst.exists():
    shutil.rmtree(dst)
dst.mkdir(parents=True)
rows = rep["per_frame"]
for n, i in enumerate(range(sp["first"], sp["last"] + 1)):             # the tracker needs frames 00000..N-1
    shutil.copy(src / f"{i:05d}.png", dst / f"{n:05d}.png")
front = min(range(sp["first"], sp["last"] + 1), key=lambda i: abs(rows[i].get("yaw", 999)))
Path(sys.argv[2], "front_frame.txt").write_text(f"{front - sp['first']:05d}")
PY
conda deactivate
fi

step "2. MICA identity"
if [ -f "metrical-tracker/input/$SUBJ/identity.npy" ]; then echo "done before: skipped"; else
conda activate MICA
FR=$(cat "metrical-tracker/input/$SUBJ/front_frame.txt")
rm -rf "$OUT/mica_in" && mkdir -p "$OUT/mica_in" && cp "metrical-tracker/input/$SUBJ/source/$FR.png" "$OUT/mica_in/$SUBJ.png"
(cd MICA && python demo.py -i "$OUT/mica_in" -o "$OUT/mica_out" -a "$OUT/mica_arcface") || fail "MICA"
cp "$OUT/mica_out/$SUBJ/identity.npy" "metrical-tracker/input/$SUBJ/identity.npy" || fail "MICA identity.npy"
conda deactivate
fi

step "3. metrical-tracker"
NF=$(ls "metrical-tracker/input/$SUBJ/source" | wc -l)
NDONE=$(ls "metrical-tracker/output/$SUBJ/checkpoint/" 2>/dev/null | grep -c '\.frame$')
if [ "$NDONE" -ge "$NF" ]; then echo "done before ($NDONE of $NF frames tracked): skipped"; else
conda activate tracker
cat > "metrical-tracker/configs/actors/$SUBJ.yml" <<YML
# Tracker config
actor: './input/$SUBJ'
save_folder: './output/'
optimize_shape: true
optimize_jaw: true
begin_frames: 1
keyframes: [ 0, 1 ]
YML
(cd metrical-tracker && python tracker.py --cfg "configs/actors/$SUBJ.yml") || fail "metrical-tracker"
conda deactivate
fi

step "4. INSTA layout (transforms with FATE's patch, matting, parsing)"
D=$HERE/FateAvatar/data/insta/$SUBJ
if [ -f "$D/transforms_train.json" ]; then echo "done before: skipped"; else
NTEST=$(( NF / 10 > 10 ? NF / 10 : 10 ))                                 # the last 10 % (>= 10 frames) held out
mkdir -p "FateAvatar/data/insta"
# INSTA's transforms.py reads <tracker output>/checkpoint/input, which the tracker does not create
[ -e "metrical-tracker/output/$SUBJ/checkpoint/input" ] || ln -s ../input "metrical-tracker/output/$SUBJ/checkpoint/input"
(cd INSTA/scripts && bash generate.sh "$HERE/metrical-tracker/output/$SUBJ/" "$D/" "$NTEST") \
  || fail "INSTA generate.sh"
# RobustVideoMatting's ImageSequenceWriter nests its PNGs under the absolute output path: bring them up into matted/
if [ -d "$D/matted" ] && [ -z "$(ls "$D/matted"/*.png 2>/dev/null | head -1)" ]; then
  find "$D/matted" -mindepth 2 -name '*.png' -exec mv -t "$D/matted" {} +
  find "$D/matted" -mindepth 1 -type d -empty -delete
  echo "matted/: $(ls "$D/matted"/*.png | wc -l) PNGs brought up from the nested path"
fi
[ -f "$D/transforms_train.json" ] || fail "INSTA layout: no transforms_train.json"
fi
fi                                                                         # end of steps 1-4

step "5a. FATE mono training"
conda activate FateAvatar
cd FateAvatar
WS=./workspace/insta/$SUBJ
if ls "$WS"/checkpoints/*.pth >/dev/null 2>&1; then echo "done before: skipped"; else
python train_mono_avatar.py --model_name FateAvatar --config ./config/fateavatar.yaml --root_path "./data/insta/$SUBJ" \
  --workspace "$WS" --name "$SUBJ" || fail "FATE mono training"
fi
CKPT=$(ls -t "$WS"/checkpoints/*.pth | head -1)
if [ "${COMPLETION:-1}" = "1" ] && [ -f weights/spherehead-ckpt-025000.pkl ] && [ -f weights/modnet_webcam_portrait_matting.ckpt ]; then
  step "5b. FATE completion (SphereHead pseudo views, then the full head)"
  if [ -f "$WS/checkpoints_fullhead/fullhead.pth" ]; then echo "done before: skipped"; else
  python train_generate_pseudo.py --model_name FateAvatar --config ./config/fateavatar.yaml --workspace "$WS" --name "$SUBJ" \
    || fail "FATE pseudo views"
  python train_full_avatar.py --model_name FateAvatar --config ./config/fateavatar.yaml --root_path "./data/insta/$SUBJ" \
    --workspace "$WS" --name "$SUBJ" || fail "FATE full avatar"
  fi
  CKPT=$WS/checkpoints_fullhead/fullhead.pth
else
  echo "completion skipped (COMPLETION=${COMPLETION:-1}; SphereHead or MODNet weights present: \
$( [ -f weights/spherehead-ckpt-025000.pkl ] && echo yes || echo no ) / $( [ -f weights/modnet_webcam_portrait_matting.ckpt ] && echo yes || echo no ))"
fi

step "6. export to the page's format"
python ../fate_export.py --ckpt "$CKPT" --data "./data/insta/$SUBJ" --out "$OUT/$SUBJ" || fail "export"
cp "$OUT/filter/report.json" "$OUT/$SUBJ/filter_report.json"
cd "$OUT" && rm -f "$HERE/her_fate.zip" && python -c "import shutil; shutil.make_archive('$HERE/her_fate', 'zip', '.', '$SUBJ')"
ls -la "$HERE/her_fate.zip"
nvidia-smi --query-gpu=memory.used --format=csv,noheader
echo "ALL_DONE"
