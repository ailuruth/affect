# The agent's face from UIKA, on one GPU (D167)

One archive up, one command, one archive back. It turns the 25 selected references into the avatar zip the Mac's live
renderer loads, and measures likeness against the current LAM avatar with published metrics. Nothing here uploads
anything; the operator moves the archives himself. No data, images or weights are in git.

## Run

1. On the Mac: `bash tools/face/pack_face_job.sh` → `assets/face_job_upload.tar.gz` (scripts, the tested converter,
   the 25 selected references, front.png).
2. On a Linux machine with **one Ampere or Hopper GPU** (A40, A100, H100; not Blackwell: CUDA 11.8 and 12.1 do not
   support it), about **60 GB of free disk**:
   ```bash
   tar -xzf face_job_upload.tar.gz && cd face_uika
   # FLAME 2023 for UIKA: copy flame2023.pkl and FLAME_masks.pkl into UIKA/model_zoo/human_parametric_models/
   # after setup clones UIKA, or set FLAME_USERNAME and FLAME_PWD now (used only for that download)
   bash setup.sh && bash run.sh
   ```
   `run.sh` writes `run.log` and prints **ALL_DONE** at the end (or `ALL_DONE (with failure: …)`).
3. Bring back `results.tar.gz` and `run.log`. On the Mac: `uv run python -m tools.install_avatar her_uika.zip`.

## What run.sh does

| Step | What | Released code used as released |
|---|---|---|
| 1 | UIKA on all 25 references: canonical Gaussians, and an orbit preview video | UIKA's inferrer (`uika_export.py` saves `cano_gs_lst`) and `uika.launch infer.uika` |
| 2 | the ARKit rig on the mean FLAME head | LAM's FlameHeadSubdivided, save_shaped_mesh, the authors' generate_glb with template_file.fbx (`lam_template.py`) |
| 3 | conversion into LAM's renderer format, with the alignment check (median ≤ 1 mm) | `uika_to_lam.py`, tested on the Mac: an exact round trip renders pixel-identical |
| 4 | likeness, leave one out over REF's six views: track the view; render UIKA built **without** it at its camera and pose; render the current LAM avatar the same way | LAM's single-image FLAME tracker (VHAP export, `lam_track.py`); UIKA with `camera_path=motion`; LAM's inference path (`lam_render.py`) |
| 5 | PSNR, SSIM, LPIPS, L1, AKD, CSIM (ArcFace, InsightFace buffalo_l), AED, APD, for both avatars | UIKA's `tools/metrics/evaluate.py --mode self`, as published |

A view whose tracking fails is reported in the log and dropped, not forced.

## Expected time and GPU memory (estimates; the log records the real ones)

- **setup.sh:** about 50–70 min. Two conda environments, with CUDA extensions built from source (pytorch3d, Gaussian
  rasterisers), and about 15 GB of downloads (UIKA 4.6 GB, LAM weights and assets, Blender 0.3 GB).
- **run.sh:** about 35–45 min. UIKA runs 8 times (all references, a preview, 6 leave-one-out), plus 6 trackings,
  6 LAM renders, the Blender export and the metrics.
- **GPU memory:** not published for UIKA inference. It fits the A40's 48 GB, the card the operator is using. The peak
  is written to `out/uika/export.json` (`peak_gpu_gb`) and `run.log`.

Not run on the Mac (no CUDA); the converter is the one piece tested there.
