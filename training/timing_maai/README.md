# The timing model's fine-tune (D181 step 4)

MaAI's 2-channel turn-taking model (VAP, CPC encoder, 10 Hz, the model the live stack runs) is fine-tuned from MaAI's
MIT `vap_en_kyoto` weights on public dyadic audio. It is scored with MaAI's own evaluation, `hs2` shift/hold balanced
accuracy, precision, recall and F1, plus `test_loss`, as in Inoue et al. (LREC-COLING 2024). The released weights are
scored on the same windows. The design is in `research/pipelines/adopt-maai-timing.md`.

## Run it (one Ampere or Hopper GPU)

```
tar xzf timing_maai_upload.tar.gz && cd timing_maai
bash setup.sh          # Python 3.11 venv, torch 2.3.0 cu121, MaAI at 22d585a4 + patch, pinned downloads
bash run.sh            # data, training, evaluation, export; the log is run.log; ALL_DONE at the end
```

- **First run, optional:** `SMOKE=1 bash run.sh` runs 2 h of data for 1 epoch, an end-to-end check in about 20–40
  minutes. Delete `work/run` and `work/seamless` before the full run.
- **Bring back:** `timing_maai_result.tar.gz`. It holds:
  - the exported weights `vap_state_dict_affect_10hz_20000msec.pt` (about 24 MB), with its sha256;
  - `score_*.csv` for the fine-tuned and the released weights;
  - the data statistics and the training logs;
  - `run.log`.

  No audio is in it.

## Data

| Role | Source | Licence | Speech activity |
|---|---|---|---|
| train | Seamless Interaction, the splits_v3 **train** side (V00, paired by interaction), up to `HOURS` dyad-hours (default 200, chosen at random with seed 0) | CC BY-NC 4.0 | the dataset's own VAD files |
| validation | Seamless, the splits_v3 **val** side, up to 10 h | CC BY-NC 4.0 | the dataset's own VAD files |
| test | the Open Yap 1K **sample** (16 conversations, 8.9 h) | CC BY 4.0 | Silero VAD 6.3 per track |
| train, optional | the full Open Yap 1K (`OPENYAP_FULL=` its shard tars), without the sample's conversations and speakers | Open Yap 1K DUA v1, obtained by the operator (Q60) | Silero VAD 6.3 |

- **The Seamless test side is never read.** It belongs to the project's held-out programme.
- **Leakage:** neither model saw the Open Yap sample in training. `vap_en_kyoto` was trained on MaAI's online corpus
  only.
- **Licence of the result:** trained on Seamless, the weights carry its non-commercial terms. With the full Open Yap
  alone they would not, but that is a second run.

## Expected time, GPU memory and disk (estimates; no source states them, adopt-maai-timing.md §6)

- **Setup:** about 10 minutes, plus the 1.9-GB Open Yap sample.
- **Data:**
  - **Seamless:** about 1.4 GB of download per dyad-hour, deleted after conversion to 16-kHz stereo (about 230 MB per
    dyad-hour). At 200 h that is about 280 GB downloaded, one pair at a time, which takes roughly 1–3 hours.
  - **The Open Yap sample:** about 10 minutes, Silero VAD on CPU.
- **Training:** 200 h is about 36 k windows, so about 4.5 k steps per epoch at batch 8. 20 epochs (early stopping on
  val_loss, patience 10) is roughly **3–8 GPU-hours**.
- **Evaluation and export:** about 15 minutes.
- **Total for 200 h: roughly 5–12 hours.**
- **GPU memory:** the model has 5.6 M parameters, and its CPC encoder is frozen. Batch 8 of 20-s stereo windows should
  stay **well under 16 GB**. Any 24-GB or larger Ampere or Hopper card is ample (A10, L4, A40, A100, H100).
- **Disk:** about **80 GB** for 200 h: about 46 GB of WAVs, the sample, the environment and the checkpoints.

## What the patch changes in MaAI train/ (22d585a4)

- **`train.py`:**
  - `VAP_INIT_STATE_DICT` loads the released weights before training. The run stops if they do not cover the model.
  - CSV logs go to the run folder.
- **`evaluation.py`:** labels are built at the model's own frame rate. At 10 Hz it fails without this.
