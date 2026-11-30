#!/usr/bin/env bash
# Packs the long-hair GPU job (training/face_lhm, Q53 b) with REF's five cleaned full views as its inputs, into
# assets/face_lhm_upload.tar.gz (never committed; the operator uploads it himself).
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
T=$(mktemp -d); mkdir -p "$T/face_lhm/inputs"
cp "$ROOT"/training/face_lhm/{README.md,setup.sh,run.sh} "$T/face_lhm/"
for v in front three_quarter_left three_quarter_right profile_left profile_right; do
  cp "$ROOT/assets/face-reference/clean/${v}_full.png" "$T/face_lhm/inputs/${v}.png"
done
tar czf "$ROOT/assets/face_lhm_upload.tar.gz" -C "$T" face_lhm && rm -rf "$T"
ls -la "$ROOT/assets/face_lhm_upload.tar.gz"
