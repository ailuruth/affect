#!/usr/bin/env bash
# The Seamless feature job on one pod (training/data/README.md). Resumable: run it again after any stop.
#   POD=3 PODS=10 bash run.sh             this pod takes interactions 3, 13, 23, ... of the index
# Optional:
#   WORK=/workspace/seamless              index, samples in progress, logs, markers: on the pod's volume disk, which
#                                         survives a pod restart (the container disk does not)
#   SHARDS=$WORK/shards                   finished shards; may be a folder shared by all pods (shard names and
#                                         catalogs carry the pod tag)
#   SPLITS=train,dev,test                 official splits to process (default: all)
#   PROCS=<n>                             parallel CPU workers (default: vCPUs - 2)
#   STT=0                                 Mimi codes only, without the live recogniser's words
#   UPLOAD_CMD='rclone copy {} r2:bucket/seamless-v1/{name}'   run on every finished shard ({} = its folder)
# Writes run.log; prints ALL_DONE when every interaction of this pod's share is packed.
set -uo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
cd "$HERE"
exec > >(tee -a run.log) 2>&1
export PYTHONPATH="$HERE" OMP_NUM_THREADS=1 HF_HUB_DISABLE_TELEMETRY=1
PY="$HERE/venv/bin/python"
WORK=${WORK:-/workspace/seamless}; SHARDS=${SHARDS:-$WORK/shards}; POD=${POD:-0}; PODS=${PODS:-1}
PROCS=${PROCS:-$(( $(nproc) > 3 ? $(nproc) - 2 : 1 ))}
export SHARD_TAG="p$(printf %02d "$POD")"
mkdir -p "$WORK" "$SHARDS"
step() { echo; echo "== $(date -u +%Y-%m-%dT%H:%M:%SZ) $*"; }
step "index"
[ -f "$WORK/index.jsonl" ] || $PY -m training.data.index --meta "$WORK/meta" --out "$WORK/index.jsonl" || { echo "ALL_DONE (with failure: index)"; exit 1; }
SPL=${SPLITS:+--splits $SPLITS}
STTFLAG=$([ "${STT:-1}" = 0 ] && echo --no-stt || echo "")
step "cpu ($PROCS workers) and gpu side by side; shards every ~1 GB of samples"
$PY -m training.data.extract cpu --index "$WORK/index.jsonl" --work "$WORK" --models "$HERE/models" \
    --shard "$POD/$PODS" --procs "$PROCS" $SPL > "$WORK/cpu.out" 2>&1 &
CPU=$!
$PY -m training.data.extract gpu --work "$WORK" $STTFLAG --idle-exit-s 600 > "$WORK/gpu.out" 2>&1 &
GPU=$!
upload() {
  [ -n "${UPLOAD_CMD:-}" ] || return 0
  for d in "$SHARDS"/shard-"$SHARD_TAG"-*/; do
    d=${d%/}; [ -f "$d/done.json" ] && [ ! -f "$d.uploaded" ] || continue
    n=$(basename "$d"); c=${UPLOAD_CMD//\{\}/$d}; c=${c//\{name\}/$n}
    timeout 3600 bash -c "$c" && touch "$d.uploaded" || echo "upload failed: $n (retried next round)"
  done
}
while kill -0 $CPU 2>/dev/null; do
  for _ in $(seq 30); do kill -0 $CPU 2>/dev/null || break; sleep 10; done   # every 5 min, or at once when cpu ends
  kill -0 $GPU 2>/dev/null || { $PY -m training.data.extract gpu --work "$WORK" $STTFLAG --idle-exit-s 600 >> "$WORK/gpu.out" 2>&1 & GPU=$!; }
  $PY -m training.data.extract pack --work "$WORK" --out "$SHARDS" --shard-size 1e9 && upload
  echo "$(date -u +%H:%M:%SZ) cpu_done=$(ls "$WORK"/samples/*/.cpu_done 2>/dev/null | wc -l) gpu_done=$(ls "$WORK"/samples/*/.gpu_done 2>/dev/null | wc -l) shards=$(ls -d "$SHARDS"/shard-"$SHARD_TAG"-*/ 2>/dev/null | wc -l) disk_free=$(df -h "$WORK" | awk 'NR==2{print $4}')"
done
step "cpu finished: $(tail -1 "$WORK/cpu.out")"
$PY -m training.data.extract gpu --work "$WORK" $STTFLAG --once >> "$WORK/gpu.out" 2>&1
kill $GPU 2>/dev/null
$PY -m training.data.extract pack --work "$WORK" --out "$SHARDS" --shard-size 1e9 --final && upload
FAILED=$(grep -c '"result": "\(error\|timeout\)' "$WORK"/cpu_*.log 2>/dev/null || echo 0)
step "failed interactions this pass: $FAILED (run.sh again retries them; see $WORK/cpu_*.log)"
$PY -m training.data.report --shards "$SHARDS" --tag "$SHARD_TAG" | tee "$WORK/report.json"
echo "ALL_DONE"
