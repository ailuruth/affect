#!/usr/bin/env bash
# Build the upload archive for the Seamless feature job from a checkout of the repository:
#   bash training/data/job/pack.sh      ->  seamless_job.tar.gz in the current directory
# It holds training/data (scripts, tests, job files) and the few engine files the features are computed with
# (the live voice features, the face map, the text normaliser and the innate table they read), so the cloud computes
# exactly what the Mac computes. No data, no weights.
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/../../.." && pwd)
OUT=${1:-$PWD/seamless_job.tar.gz}
cd "$ROOT"
FILES=(training/__init__.py training/data
       engine/__init__.py engine/config/__init__.py engine/config/channels.py engine/config/innate.py
       engine/config/INNATE.lock engine/invariants/__init__.py engine/invariants/asserts.py
       engine/boundary/__init__.py engine/boundary/face_map.py engine/boundary/voice.py
       engine/boundary/asr/__init__.py engine/boundary/asr/normaliser.py)
STAGE=$(mktemp -d)
mkdir -p "$STAGE/seamless_job"
tar -cf - --exclude='__pycache__' --exclude='*.npz' --exclude='*.npy' --exclude='venv' --exclude='models' "${FILES[@]}" \
  | tar -xf - -C "$STAGE/seamless_job"
cp training/data/job/setup.sh training/data/job/run.sh training/data/job/requirements.txt "$STAGE/seamless_job/"
echo "$(git rev-parse HEAD 2>/dev/null || echo unknown)" > "$STAGE/seamless_job/COMMIT"
tar -czf "$OUT" -C "$STAGE" seamless_job
rm -rf "$STAGE"
echo "$OUT ($(du -h "$OUT" | cut -f1))"
