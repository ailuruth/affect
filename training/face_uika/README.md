# The agent's face from UIKA on a GPU (D167): work in progress

One command on one Ampere or Hopper GPU turns the selected references (assets/face-reference/selected/, 25 images,
never in git) into the avatar zip the Mac's live renderer loads, plus likeness metrics. Not ready to run yet.

| Piece | State |
|---|---|
| `uika_export.py`: UIKA's own inferrer, one forward pass, canonical Gaussians saved twice (absolute, offset) | written (untested: no CUDA here) |
| template: the LAM authors' ARKit export on the mean FLAME (betas = 0) | to write |
| `tools/face/uika_to_lam.py`: the converter | written and tested on the Mac (exact round trip renders pixel-identical) |
| metrics: ArcFace cosine (CSIM) to each REF view; PSNR, SSIM, LPIPS on held-out REF views (leave one out), for the LAM avatar and the UIKA one, with UIKA's tools/metrics/evaluate.py | to write |
| `setup.sh`, `run.sh` (one command, a log, ALL_DONE) | to write |

Needs from the operator on the GPU machine (research/questions.md Q50): FLAME 2023 files, and Meta's DINOv3 checkpoints.
