# The long-hair job (Q53 option b)

Her references show hair past the shoulders; the UIKA avatar is head-only. This job reconstructs her whole upper body
with LHM++ (aigc3d/LHM-plusplus, Apache-2.0, pinned commit) from REF's five cleaned views, as standard 3D Gaussians.
On the Mac, tools/face/lhm_layer.py keeps what lies below UIKA's head (long hair, shoulders, top of the T-shirt),
aligns it to UIKA's neck and attaches it to UIKA's root joint (it turns with her head's lower share, no hair swing).

**Runs on:** one Ampere or Hopper GPU with at least 16 GB (A40, A100, H100; the release states 8 GB for 8 views).
**Inputs:** `assets/face_lhm_upload.tar.gz` from `tools/face/pack_lhm_job.sh` (REF's five cleaned full views and these
scripts; nothing else). The operator uploads it himself.

    tar xzf face_lhm_upload.tar.gz && cd face_lhm
    bash setup.sh          # 35-50 min: compiles pointops, downloads 12.9 GB of weights (5.2 + 7.7)
    bash run.sh            # about 2 min; ends with ALL_DONE; log in run.log

**Bring back:** `her_lhm.tar.gz` (the T-pose .ply and the posed check), and `run.log`.

**Licences:** LHM++ code and weights Apache-2.0. The prior bundle redistributes MPI's body models (SMPL-X, SMPL,
FLAME), which keep their non-commercial research licences (as FLAME 2023, accepted in D167).
