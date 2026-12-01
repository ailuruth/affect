#!/usr/bin/env bash
# Packs her video-avatar GPU job (training/face_fate, D173/D174) with the frame filter and REF's cleaned views into
# assets/face_fate_upload.tar.gz (never committed; the operator adds his clip as inputs/video.mp4 and uploads it).
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
T=$(mktemp -d); mkdir -p "$T/face_fate/inputs/ref" "$T/face_fate/weights_manual"
cp "$ROOT"/training/face_fate/{README.md,setup.sh,run.sh,fate_export.py} "$T/face_fate/"
cp "$ROOT/tools/face/video_filter.py" "$T/face_fate/"
for v in front three_quarter_left three_quarter_right profile_left profile_right look_back; do
  cp "$ROOT/assets/face-reference/clean/$v.png" "$T/face_fate/inputs/ref/"
done
tar czf "$ROOT/assets/face_fate_upload.tar.gz" -C "$T" face_fate && rm -rf "$T"
ls -la "$ROOT/assets/face_fate_upload.tar.gz"
