#!/usr/bin/env bash
# Build the one archive the operator uploads to the GPU machine for the UIKA face job (D167): the job scripts
# (training/face_uika), the converter tested on this Mac (tools/face/uika_to_lam.py), and the inputs: the 25 selected
# references (assets/face-reference/selected/) and front.png (the LAM avatar's source, for the baseline). Written to
# assets/face_job_upload.tar.gz, never into git. Nothing is uploaded by this script; the operator does that himself.
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
STAGE=$(mktemp -d)/face_uika
mkdir -p "$STAGE/inputs"
cp "$ROOT"/training/face_uika/{README.md,setup.sh,run.sh,uika_export.py,lam_template.py,lam_track.py,lam_render.py} "$STAGE/"
cp "$ROOT/tools/face/uika_to_lam.py" "$STAGE/"
cp -R "$ROOT/assets/face-reference/selected" "$STAGE/inputs/selected"
cp "$ROOT/assets/face-reference/front.png" "$STAGE/inputs/front.png"
tar -czf "$ROOT/assets/face_job_upload.tar.gz" -C "$(dirname "$STAGE")" face_uika
ls -la "$ROOT/assets/face_job_upload.tar.gz"
echo "inputs: $(ls "$STAGE/inputs/selected" | wc -l | tr -d ' ') references + front.png"
