# Q63: open 2D neural talking heads, evaluated on this Mac (operator, 2026-12-02)

These are harness scripts only. Each candidate's code, environment and weights live under ~/affect-models/face2d/<name>/. Clips, metrics and screenshots go to assets/screens/face2d/, which git ignores.

**The scripts:**
- **make_inputs.py** writes the shared inputs (engine .venv): the 10-s Ming af_bella speech, and the control tracks at 25 fps (smile, blink, brows, jaw, yaw), including the engine's own learned mouth for the speech.
- **measure.py** holds what the harnesses share: the peak physical footprint (D111's sampler), mp4 writing, and LivePortrait's published slider edits.
- **The candidate harnesses:** liveportrait_clips.py, flp_mlx_clips.py, ditto_clips.py, musetalk_clips.py. Each runs in that candidate's own environment.
- **fate_clips.py** renders the same clips on her live FATE face, in headless Chrome.
- **csim_clips.py** scores ArcFace CSIM to front.png per clip.
- **syncnet_eval.py** scores SyncNet Sync-C/Sync-D (joonson/syncnet_python) for the speech clips.
- **side_by_side.py** builds one labelled row per clip (compare/*.mp4) and a page (compare/index.html).
- **sources.md** records the licences, Apple Silicon paths and successors, each with its source URL.
