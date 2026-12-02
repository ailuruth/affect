# Her video avatar (D173, D174): FATE from the operator's clip

From her reference video (the operator's decision of 2026-12-01: assets/face-reference/avatar_54s_reference.mp4, 54 s,
one continuous take with both full profiles and many expressions), one Ampere GPU builds a per-subject FATE head avatar,
the full head completed, and exports it in the page's format. The video is packed scale-stabilised
(tools/face/stabilize_scale.py cancels the clip's zoom), with front.png (its most frontal neutral early frame) as the
identity reference. On the Mac the result is converted, installed, measured by ArcFace CSIM per yaw against front.png,
and only then replaces the current face.

**Runs on:** one Ampere or Hopper GPU, >= 24 GB (A40, A100, H100). FATE's own training uses about 2 GB (its issue
#8); the completion's SphereHead inversion and the tracker need more. FATE was tested on RTX 3090/3080/V100.

**Inputs:** `assets/face_fate_upload.tar.gz` from `tools/face/pack_fate_job.sh`: these scripts, the frame filter, the
stabilised video as `inputs/video.mp4`, and `inputs/ref/front.png`. Nothing to add.

**By hand, once (links that cannot be scripted):**
- FLAME 2020: set `FLAME_USERNAME` and `FLAME_PWD` in the shell before setup.sh, or put `FLAME2020.zip` (and
  `TextureSpace.zip`) next to setup.sh. Needed by MICA, metrical-tracker and FATE.
- For the full-head completion (Q55): `weights_manual/spherehead-ckpt-025000.pkl` from FATE's README link
  (CUHK SharePoint), and `weights_manual/modnet_webcam_portrait_matting.ckpt` if the script's Google Drive fetch fails.
- InsightFace's `antelopev2.zip` and `buffalo_l.zip` in `weights_manual/`, likewise when Google Drive refuses.
- MICA's weights: `weights_manual/mica.tar`, when its Google Drive fetch is refused (the pack script bundles the copy in
  ~/Downloads; MICA's site needs a login). setup.sh stops with a clear message if neither source gives it.
  Without them the run trains on the video's own views only and says so.

    tar xzf face_fate_upload.tar.gz && cd face_fate
    bash setup.sh          # about 60–90 min: four conda environments, CUDA extensions, about 3 GB of weights
    bash run.sh            # about 2–3.5 h; run.log; ALL_DONE at the end. COMPLETION=0 bash run.sh skips completion

**Steps and expected times** (FATE's paper: 1.0 h training on INSTA subjects with one A6000; completion ~15 min):

| step | what | expected |
|---|---|---|
| 1 | ArcFace frame filter (tools/face/video_filter.py); the longest same-person span is kept, all spans reported | 2–5 min |
| 2 | MICA identity from the most frontal kept frame | 1–2 min |
| 3 | metrical-tracker, per-frame FLAME 2020 and camera | 20–60 min (frames) |
| 4 | INSTA generate.sh: layout, RobustVideoMatting, face parsing (FATE's transforms patch) | 5–15 min |
| 5 | FATE mono training (10 epochs); completion: pseudo views + full-head training | 1–2 h |
| 6 | export: avatar.npz + testvectors.npz (FATE's own formula on 3 tracked frames) | 2 min |

**Bring back:** `her_fate.zip` and `run.log`.

**Licences:** FATE code MIT. MICA, metrical-tracker and INSTA: MPI non-commercial research licences; FLAME 2020
likewise. SphereHead: unclear (Q55), treated as non-commercial if used.

## Fixes from the first run (RunPod, 2026-12-02), folded into setup.sh and run.sh

- **conda:** an existing conda (e.g. /opt/conda) is put on PATH before any install, the Anaconda ToS for pkgs/main and pkgs/r is accepted, and neither script uses `set -u` (conda's deactivate scripts fail under it).
- **Pins:** metrical-tracker's mediapipe 0.10.0 (gone from PyPI) becomes 0.10.5. INSTA's pip torch and torchvision become 2.0.0 and 0.15.1 (unpinned, pip backtracked for hours).
- **Packages added:** `av` 12.3.0 in the rta environment (RobustVideoMatting), and onnxruntime-gpu for InsightFace (it ran on the CPU).
- **FateAvatar:** crypt.h is copied into the environment before the CUDA extensions build. The README steps the environment.yml leaves out are added: functorch 0.2.1, libigl, smplx, pybind11, packaging, nvdiffrast, simple_phongsurf (conda-forge eigen, CPATH), and 3DDFA_V2's build.sh.
- **INSTA:** `<tracker output>/checkpoint/input` is linked to `../input`, and matting's PNGs, nested under the absolute output path, are moved up into `matted/`.
- **fate_export.py:** no `dict |=` (Python 3.8).
- **Weights:** mica.tar, InsightFace's antelopev2 and buffalo_l, and MODNet are taken from weights_manual/ before Google Drive. The pack script bundles them from ~/Downloads or assets/flame/.
- **run.sh is resumable:** every step whose output exists is skipped. Tracking is complete when checkpoint/ holds one .frame per source frame.

## Retraining without tracking

`~/affect-models/face/her_fate_work.tar` (2.1 GB, saved from the first run's pod) holds everything up to the trained
avatar, in this folder's own layout:
- FATE's input (FateAvatar/data/insta/her) and the tracker's checkpoints (metrical-tracker/output/her);
- the trained checkpoints (FateAvatar/workspace/insta/her: mono, and checkpoints_fullhead/fullhead.pth);
- the export (out/her), the scripts as patched on the pod, and every log.

To retrain from it: after setup.sh, unpack it into this folder (`tar xf her_fate_work.tar`), delete the checkpoints you
want redone, and run run.sh. With FateAvatar/data/insta/her/transforms_train.json present it skips steps 1-4 (the
filter, MICA, the 7-hour tracking and the INSTA layout), and it skips any training step whose checkpoint is present.
