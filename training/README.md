# Training package: data preparation for the timing model and the engine

A self-contained package the operator runs on a GPU cloud he sets up himself. It does **not** run on this Mac, in this
session, or in the Claude cloud session. **Nothing here uploads anything:** under Principle 7 nothing leaves the Mac
automatically, and the operator chooses what to upload, after the other-person filter.

No data, recordings or weights are in git: only code, configs and these instructions.

**Scope since 2026-12-01 (D161).** MiniCPM-o 4.5 was withdrawn as the interaction layer. The package now serves only:
- the small real-time timing model (backchannels, turn-taking, interruptions, overlap) that runs beside Kyutai STT,
  Claude and Kokoro on this Mac;
- the engine.

The MiniCPM-o adapter plan, its recipe gap (Q44) and the coupling-adapter slot are dropped. They remain in git history
and in D155–D158.

## Data, and what is not on the Mac

| Source | Raw media | How a cloud job gets it |
|---|---|---|
| Seamless Interaction (public, CC BY-NC) | not on the Mac | the job downloads it from the public source itself, using a manifest of file ids (`prepare_manifest.py`): splits_v3 train files only, no labels, the A13 denylist enforced |
| The operator's own recordings | none exist (only features are stored) | only what the operator himself chooses to upload, after `filter_other_people.py` |

The engine's Seamless feature streams are **not** exported: the loop's data rule keeps them on this Mac. A cloud job
recomputes the same features from the public raw files with the engine's own reduction (`engine/dyads/reduce.py`,
`engine/dyads/calibrate.py`), so it sees what the engine sees, and nothing leaves the Mac.

## Status

- [x] `prepare_manifest.py`
- [x] no feature export: the cloud recomputes features from public data (`engine/dyads/reduce.py`)
- [ ] `filter_other_people.py`
- [x] `face_lam/`: the face reconstruction on a GPU (D164), the one step that cannot run on the Mac
