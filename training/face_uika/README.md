# The agent's face from UIKA on a GPU (D167): work in progress

One command on one Ampere or Hopper GPU turns the selected references (assets/face-reference/selected/, 25 images,
never in git) into the avatar zip the Mac's live renderer loads, plus likeness metrics. Not ready to run yet.

| Piece | State |
|---|---|
| `uika_export.py`: UIKA's own inferrer, one forward pass, canonical Gaussians saved twice (absolute, offset) | written (untested: no CUDA here) |
| `lam_template.py`: the LAM authors' ARKit export on the mean FLAME (betas = 0), using only the release's parts | written (untested: no CUDA or Blender here) |
| `tools/face/uika_to_lam.py`: the converter | written and tested on the Mac (exact round trip renders pixel-identical) |
| metrics: ArcFace cosine (CSIM) to each REF view; PSNR, SSIM, LPIPS on held-out REF views (leave one out), for the LAM avatar and the UIKA one, with UIKA's tools/metrics/evaluate.py | to write |
| `setup.sh`, `run.sh` (one command, a log, ALL_DONE) | to write |

Needs from the operator on the GPU machine (research/questions.md Q50): FLAME 2023 files, and Meta's DINOv3 checkpoints.

## For the run already going on the operator's RunPod A40 (2026-12-01)

UIKA's standard `infer.uika` saves renders (frames, video), not the avatar. The converter needs UIKA's canonical
Gaussians, so run this once on the pod, inside the UIKA checkout, with the same overrides as the inference command:

```bash
PYTHONPATH=$PWD python /path/to/uika_export.py --config configs/infer_uika.yaml \
  inference.image_input=/path/to/selected inference.motion_dir=assets/motion/<any sample sequence> \
  inference.output_dir=/path/to/out
```

Bring back `out/cano_xyz.ply`, `out/cano_offset.ply` and `out/export.json` (and any renders, to look at).
The template rig comes from the LAM checkout (`lam_template.py`, `out/template/template.zip`): run it on the same pod if
LAM is installed there, or say so and it is packaged into the one-command job.
On the Mac: `uv run python tools/face/uika_to_lam.py --template template.zip --xyz cano_xyz.ply --offset cano_offset.ply --out her_uika.zip`,
then `uv run python -m tools.install_avatar her_uika.zip`.
