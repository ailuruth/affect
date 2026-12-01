#!/usr/bin/env bash
# D181 step 4: fine-tune MaAI's 2-channel VAP (CPC, 10 Hz) from the MIT vap_en_kyoto weights on public dyadic audio,
# and score it with MaAI's own evaluation (hs2 shift/hold balanced accuracy, F1; test_loss) on the Open Yap sample
# (CC BY 4.0), beside the released weights on the same windows. One command; the log is run.log; ALL_DONE at the end.
#   bash setup.sh && bash run.sh                     # Seamless train side, up to HOURS (default 200) dyad-hours
#   SMOKE=1 bash run.sh                              # 2 h, 1 epoch: an end-to-end check first (about 20 min)
#   OPENYAP_FULL="/data/oy/shard-*.tar" bash run.sh  # also the full Open Yap 1K, once obtained under its DUA (Q60)
set -euo pipefail
cd "$(dirname "$0")"
exec > >(tee -a run.log) 2>&1
W=${WORK:-$PWD/work}
PY=$PWD/.venv/bin/python
T=$W/MaAI/train
export PYTHONPATH=$T
HOURS=${HOURS:-200}; EPOCHS=${EPOCHS:-20}
if [ "${SMOKE:-0}" = 1 ]; then HOURS=2; EPOCHS=1; fi
log() { echo "[run $(date -u +%H:%M:%S)] $*"; }
[ -d "$T" ] || { echo "run setup.sh first"; exit 1; }
nvidia-smi --query-gpu=name,memory.total --format=csv,noheader || true

log "data: the Open Yap sample (evaluation)"
[ -s "$W/oy_sample/test.csv" ] || $PY build_csv.py openyap --tar "$W/data/open-yap-1k-sample.tar" --out "$W/oy_sample" \
    --csv-name test.csv --dataset openyap_sample
log "data: Seamless, splits_v3 train (<= $HOURS h) and val (<= 10 h); the test side is never read"
[ -s "$W/seamless/train.csv" ] || $PY build_csv.py seamless --splits splits_v3.json --filelist "$W/data/filelist.csv" \
    --out "$W/seamless" --max-hours "$HOURS"
cp "$W/seamless/train.csv" "$W/train.csv"
if [ -n "${OPENYAP_FULL:-}" ]; then
  log "data: the full Open Yap 1K, without the sample's conversations and speakers"
  CONV=$($PY -c "import json;print(','.join(json.load(open('$W/oy_sample/stats.json'))['conversations']))")
  SPK=$($PY -c "import json;print(','.join(json.load(open('$W/oy_sample/stats.json'))['speakers']))")
  [ -s "$W/oy_full/train.csv" ] || $PY build_csv.py openyap --tar $OPENYAP_FULL --out "$W/oy_full" --csv-name train.csv \
      --dataset openyap_1k --max-hours "$HOURS" --exclude-conversations "$CONV" --exclude-speakers "$SPK"
  tail -n +2 "$W/oy_full/train.csv" >> "$W/train.csv"
fi
$PY - "$W" <<'PY'
import sys, pandas as pd
w = sys.argv[1]
for n in ("train.csv", "seamless/val.csv", "oy_sample/test.csv"):
    d = pd.read_csv(f"{w}/{n}")
    print(n, len(d), "windows", round(len(d) * 20 / 3600, 1), "h")
    assert len(d) >= 8, f"{n}: fewer windows than the batch size"
PY

log "train: from vap_en_kyoto 10 Hz, $EPOCHS epochs, batch 8, lr 3.63e-4 (LREC-COLING 2024 settings)"
RUN=$W/run; mkdir -p "$RUN"
if ! ls "$RUN"/*-epoch*.ckpt >/dev/null 2>&1; then
  ( cd "$T" && VAP_INIT_STATE_DICT=$W/ckpt/vap_state_dict_en_kyoto_10hz_20000msec.pt $PY train.py \
      --data_train_path "$W/train.csv" --data_val_path "$W/seamless/val.csv" --data_test_path "$W/oy_sample/test.csv" \
      --vap_encoder_type cpc --vap_cpc_model_pt "$W/ckpt/60k_epoch4-d0f474de.pt" --vap_freeze_encoder 1 \
      --vap_channel_layers 1 --vap_cross_layers 3 --vap_context_limit -1 --vap_context_limit_cpc_sec -1 \
      --vap_frame_hz 10 --event_frame_hz 10 --opt_early_stopping 1 --opt_save_top_k 5 --opt_max_epochs "$EPOCHS" \
      --opt_saved_dir "$RUN/" --data_batch_size 8 --data_num_workers 8 --devices 0 --seed 0 )
fi

log "evaluate: fine-tuned and released, MaAI's evaluation.py on the same Open Yap sample windows"
$PY eval_released.py --released "$W/ckpt/vap_state_dict_en_kyoto_10hz_20000msec.pt" --cpc "$W/ckpt/60k_epoch4-d0f474de.pt" \
    --out "$W/vap_en_kyoto_released.ckpt"
BEST=$(ls "$RUN"/*-epoch*.ckpt | $PY -c "import sys,re;p=[l.strip() for l in sys.stdin];print(min(p,key=lambda x:float(re.search(r'val_([0-9.]+)\.ckpt$',x).group(1))))")
for C in "$BEST" "$W/vap_en_kyoto_released.ckpt"; do
  ( cd "$T" && $PY evaluation.py --checkpoint "$C" --data_test_path "$W/oy_sample/test.csv" --data_batch_size 8 \
      --data_num_workers 8 --vap_frame_hz 10 --event_frame_hz 10 --event_equal_hold_shift 0 --devices 0 --seed 0 )
done

log "export and pack"
OUT=$PWD/out; mkdir -p "$OUT"
$PY export_state_dict.py --run "$RUN" --released "$W/ckpt/vap_state_dict_en_kyoto_10hz_20000msec.pt" \
    --out "$OUT/vap_state_dict_affect_10hz_20000msec.pt"
find "$T/runs_evaluation" -name score.csv | while read -r f; do cp "$f" "$OUT/score_$(basename "$(dirname "$f")").csv"; done
cp "$W/seamless/stats.json" "$OUT/stats_seamless.json"; cp "$W/oy_sample/stats.json" "$OUT/stats_openyap_sample.json"
[ -n "${OPENYAP_FULL:-}" ] && cp "$W/oy_full/stats.json" "$OUT/stats_openyap_full.json"
cp -r "$RUN/logs" "$OUT/train_logs" 2>/dev/null || true
cp run.log "$OUT/"
( cd "$OUT" && sha256sum vap_state_dict_affect_10hz_20000msec.pt > SHA256SUMS )
tar czf timing_maai_result.tar.gz -C "$OUT" .
log "result: $PWD/timing_maai_result.tar.gz"
echo ALL_DONE
