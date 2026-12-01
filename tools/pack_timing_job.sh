#!/usr/bin/env bash
# D181 step 4: pack training/timing_maai into assets/timing_maai_upload.tar.gz for the GPU machine (code and the
# committed split file only; every data file and weight is fetched there by setup.sh from its public source).
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p assets
tar czf assets/timing_maai_upload.tar.gz --exclude __pycache__ -C training timing_maai
ls -l assets/timing_maai_upload.tar.gz
tar tzf assets/timing_maai_upload.tar.gz
