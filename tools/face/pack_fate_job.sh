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
# the files behind interactive links, from ~/Downloads or assets/flame/ (where the operator keeps them): FLAME 2020 and
# its texture space (next to setup.sh); SphereHead, MODNet and MICA weights (weights_manual/). Without FLAME 2020 and the
# texture space the job cannot run, so the package is not written and any existing one is left as it is.
find_in() { for d in "$HOME/Downloads" "$ROOT/assets/flame"; do [ -f "$d/$1" ] && { echo "$d/$1"; return 0; }; done; return 1; }
missing=()
for f in FLAME2020.zip TextureSpace.zip; do
  if p=$(find_in "$f"); then cp "$p" "$T/face_fate/"; else missing+=("$f"); fi
done
for f in spherehead-ckpt-025000.pkl modnet_webcam_portrait_matting.ckpt mica.tar antelopev2.zip buffalo_l.zip; do
  if p=$(find_in "$f"); then cp "$p" "$T/face_fate/weights_manual/"; else echo "optional, not found: $f"; fi
done
if [ ${#missing[@]} -gt 0 ]; then
  rm -rf "$T"
  echo "not packed (the existing package is kept): missing ${missing[*]} in ~/Downloads and assets/flame/" >&2
  exit 1
fi
tar czf "$ROOT/assets/face_fate_upload.tar.gz.part" -C "$T" face_fate && rm -rf "$T"
mv "$ROOT/assets/face_fate_upload.tar.gz.part" "$ROOT/assets/face_fate_upload.tar.gz"
ls -la "$ROOT/assets/face_fate_upload.tar.gz"
