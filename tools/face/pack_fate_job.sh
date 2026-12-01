#!/usr/bin/env bash
# Packs her video-avatar GPU job (training/face_fate, D173/D174) with the frame filter, her video (inputs/video.mp4)
# and front.png into assets/face_fate_upload.tar.gz (never committed; the operator, or Claude in chat, uploads it).
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
T=$(mktemp -d); mkdir -p "$T/face_fate/inputs/ref" "$T/face_fate/weights_manual"
cp "$ROOT"/training/face_fate/{README.md,setup.sh,run.sh,fate_export.py} "$T/face_fate/"
cp "$ROOT/tools/face/video_filter.py" "$T/face_fate/"
# the operator's decision of 2026-12-01: the one reference is her video; front.png is its most frontal early frame.
# The video goes in scale-stabilised (tools/face/stabilize_scale.py) when that file exists, as recorded otherwise.
cp "$ROOT/assets/face-reference/front.png" "$T/face_fate/inputs/ref/front.png"
if [ -f "$ROOT/assets/face-reference/video_stabilized.mp4" ]; then
  cp "$ROOT/assets/face-reference/video_stabilized.mp4" "$T/face_fate/inputs/video.mp4"
else
  cp "$ROOT/assets/face-reference/avatar_54s_reference.mp4" "$T/face_fate/inputs/video.mp4"
fi
# the files behind interactive links, when the operator has put them in ~/Downloads: FLAME 2020 and its texture space
# (next to setup.sh) and SphereHead's checkpoint (weights_manual/), so the job needs no login or manual step
for f in FLAME2020.zip TextureSpace.zip; do [ -f "$HOME/Downloads/$f" ] && cp "$HOME/Downloads/$f" "$T/face_fate/"; done
[ -f "$HOME/Downloads/spherehead-ckpt-025000.pkl" ] && cp "$HOME/Downloads/spherehead-ckpt-025000.pkl" "$T/face_fate/weights_manual/"
[ -f "$HOME/Downloads/modnet_webcam_portrait_matting.ckpt" ] && cp "$HOME/Downloads/modnet_webcam_portrait_matting.ckpt" "$T/face_fate/weights_manual/"
tar czf "$ROOT/assets/face_fate_upload.tar.gz" -C "$T" face_fate && rm -rf "$T"
ls -la "$ROOT/assets/face_fate_upload.tar.gz"
