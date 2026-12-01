# Adoption note: MaAI train/ for the timing model

> **Reference implementation (13:50Z):** [snippets/seamless_to_maai.py](snippets/seamless_to_maai.py) implements section 4. On two real Seamless pairs, MaAI's own `VapDataset` read all 18 windows, and the VAD equalled MaAI's `get_vad_list_subset` frame for frame (checks.md). It needs the torch 2.3-era environment: torchaudio 2.11 lacks `info`.

> **Update (10:25Z, release watch and container check):** non-NC dyadic audio now exists for this trainer:
> - **Open Yap 1K:** 1,000 h, dual-channel 48 kHz, friends and family. The full corpus is under a DUA that allows training and commercial models; the 8.9 h sample is CC BY 4.0.
> - **otoSpeech-full-duplex-280h:** CC BY 4.0.
>
> Both fit the trainer's input as they are (one track per speaker), so they avoid both Seamless's NC licence and its leakage into `vap_en`. On one Open Yap sample conversation, with a simplified shift/hold protocol (checks.md), the MIT `vap_en_kyoto` scored AUC 0.85 and the NC-ND `vap_en` 0.91. The sample can serve as the public evaluation set this note lacked.

**Summary**
- MaAI's `train/` (MIT, last change to `train/` 2025-04-28; repo HEAD 2026-11-28) trains one thing: the **2-channel VAP turn-taking model with the frozen CPC encoder** (MaAI `model_type="normal"`). That is the model the project already runs live (`vap` en / en_kyoto, CPC, 10 Hz, about 9 ms per frame on the M1).
- Feeding it Seamless needs one adapter: pair the two participants' files, mix them to a stereo 16-kHz WAV, and write 20-s windows with per-window VAD lists. The full spec is below.
- **Ran here, CPU only.** Synthetic 2-min stereo audio went through MaAI's `train.py` (2 steps), its `evaluation.py`, a state-dict export and the pip `maai` 0.2.28 runtime. The trained file loads and streams in `Maai(local_model=…)`.
- **Released weights as a starting point.** The MIT `vap_en_kyoto` 10-Hz CPC weights load into the training model with 0 missing keys, so fine-tuning from them is a small patch.
- **Not covered by `train/`:** the Mimi (`normal-ver2`) encoder, noise-robust `mc` training, 1-channel models, VAD-only, backchannel timing or detection, nods, prompt and 3-party models.
- **Code fixes needed:** `pandas` is missing from the requirements; `evaluation.py` breaks at any frame rate other than 50 Hz; a val/test split smaller than one batch crashes training; Lightning checkpoints must be exported before `maai` (torch ≥ 2.6) can load them.
- **Licence and leakage:** Seamless is CC BY-NC, so trained weights inherit NC use. `vap_en` (2-ch standard), `vap_mono` en and `vad_en` were trained partly on Seamless, so they cannot serve as clean baselines on Seamless. Their weights are CC BY-NC-ND, so they are not a fine-tuning base either. `vap_en_kyoto` (MIT, no Seamless) is the clean base and baseline.

---

## 1. What MaAI `train/` is (read end to end at commit 22d585a4)

Files: `train.py` (CLI, LightningModule `VAPModel`, optimiser), `model.py` (`VapGPT`, `VapConfig`), `encoder.py` + `encoder_components.py` (CPC), `modules.py` (GPT / GPTStereo with ALiBi attention), `objective.py` (VAP codebook and losses), `events.py` (turn-taking events for metrics), `dataset.py`, `datamodule.py`, `audio.py`, `utils.py`, `callbacks.py`, `transforms.py`, `evaluation.py`, `requirements-train.txt`, `sample/{train,valid,test}.csv`, `sample/jpn_mix_16k.wav`. The README says it is "currently under development".

### 1.1 Data CSV (exact, from `dataset.py`, `utils.py`, README)
- **Parser:** `pandas.read_csv(path)` with default comma separator. `vad_list` is parsed with `json.loads`; `session` is cast to str.
  - The README shows the sample block with tab separators, but the shipped `sample/*.csv` files are comma-separated. Use commas.
- **Columns, in order:** `audio_path,start,end,vad_list,session,dataset`.
  - `audio_path`: path to a WAV of the **whole session**. Relative paths resolve against the working directory of `train.py`.
  - `start`, `end`: seconds into that file. The README says each row is a 20-s window, "generally continuous" (0–20, 20–40, …). The code rounds `end-start` to whole seconds for the VAD length.
  - `vad_list`: a JSON string `[[[s,e],…],[[s,e],…]]`, one list per channel (ch0, ch1). Times are seconds **relative to `start`** and cover **22 s**: the 20-s window plus the 2-s projection horizon.
    - `vad_list_to_onehot(vad_list, duration=dur+2, frame_hz)` builds `int(22*frame_hz)` frames. Each segment sets frames `int(s*hz)`…`int(e*hz)`, so segments may overlap.
    - The helper `get_vad_list_subset(vad_list, start, end)` clips and rebases session-level lists in exactly this way.
    - The shipped sample CSVs repeat one unwindowed list in every row, so they are not an example of correct windowing.
  - `session`, `dataset`: free text, must not be empty.
- **Audio:** the README asks for stereo (2 channels), 16 kHz, 16-bit, one participant per channel.
  - `audio.load_waveform` reads `[start,end)` with `torchaudio.load(frame_offset, num_frames)` and resamples to 16 kHz if needed. It does not mix to mono (`mono=False`).
  - The README says `sox` is needed. In this run the soundfile backend loaded the WAV without sox.
- **Labels:** frame rate `--vap_frame_hz` (default 50). Projection bins are 0.2/0.4/0.6/0.8 s (2-s horizon), giving 2^8 = 256 classes.
  - 20 s of audio at 50 Hz → 1000 model frames; 22 s of VAD → 1100 frames; unfold(100) → 1000 labels.
- **Batching:** `DataLoader(…, drop_last=True)` for train, val **and** test. A split with fewer windows than `--data_batch_size` yields no batches.
  - Verified: with val windows < batch size, `ModelCheckpoint(monitor='val_loss')` cannot find `val_loss` and the run aborts.
- **Augmentation actually applied:** only `SymmetricSpeakersCallback`, which swaps the channels of both audio and VAD with p = 0.5 on train batches.
  - `DataConfig.flip_channels` and `mask_vad` are parsed but never passed to the datamodule.
  - `AudioAugmentationCallback` (Gaussian noise, pitch shift, frequency masking) is imported but not used.

### 1.2 Model config (`VapConfig`, CLI prefix `--vap_`)
- **Defaults:** `sample_rate 16000`, `frame_hz 50`, `bin_times [0.2,0.4,0.6,0.8]`, `encoder_type cpc`, `cpc_model_pt`, `freeze_encoder 1`, `load_pretrained 1`, `dim 256`, `channel_layers 1`, `cross_layers 3`, `num_heads 4`, `dropout 0.1`, `context_limit -1` (frames), `context_limit_cpc_sec -1`, plus `lid_*` and `lang_cond`.
- **Encoder:** `EncoderCPC` is the Libri-light CPC checkpoint `60k_epoch4-d0f474de.pt`.
  - If the path is missing it is fetched from `dl.fbaipublicfiles.com/librilight/CPC_checkpoints/` and saved there with `makedirs` (no `exist_ok`).
  - The CPC is frozen. It is followed by a trainable Conv1d with kernel = stride = `100/frame_hz`, then LayerNorm and GELU.
- **Model:** one channel-wise transformer layer shared by both speakers, then a 3-layer cross-attention stereo transformer.
  - Heads: `va_classifier` (per-speaker VAD logit) and `vap_head` (256 classes).
  - Size from this run: **5.6 M parameters, 3.7 M trainable, 1.8 M frozen (CPC)**.
- **Only `encoder_type="cpc"` builds an encoder.** Other values reach code that references missing config fields (`hubert_model`) or has no encoder.
- **Do not use `context_limit_cpc_sec > 0`.** It hard-codes the authors' cache path `/n/work1/inoue/temp/…` and calls `.cuda()`.
- **Side effect at import:** `model.py` runs `everything_deterministic()`, which sets `torch.use_deterministic_algorithms(True)` and `CUBLAS_WORKSPACE_CONFIG`.

### 1.3 Trainer, loss, evaluation, CLI
- **Trainer:** `python train.py --data_train_path … --data_val_path … --data_test_path … --vap_* --event_* --opt_* --data_* --devices 0 --seed 0`.
- **Optimiser:** AdamW with lr 3.63e-4, betas (0.9, 0.999), weight decay 0.001.
  - `ReduceLROnPlateau` on `val_loss` (factor 0.5, patience 2).
  - Optional `EarlyStopping` (`--opt_early_stopping 1`, patience 10).
  - `ModelCheckpoint` keeps top-k by `val_loss`, named `VapGPT_<hz>Hz_ad20s_134-epoch<e>-val_<loss>.ckpt`.
- **Strategy:** always `DDPStrategy`. On CPU it ran as single-process gloo.
- **Interactive prompt:** the run asks yes/no on stdin if `saved_dir` already holds more than one checkpoint of the same run name. Use a fresh directory in batch jobs.
- **Loss:** `loss = vap_loss + vad_loss`.
  - `vap_loss`: cross-entropy over the 256 projection classes per frame.
  - `vad_loss`: BCE-with-logits on current per-speaker activity.
- **Validation and test metrics:** events from `events.TurnTakingEvents(EventConfig)` (shift/hold, predicted shift, backchannel prediction, short/long).
  - Main reported metric: **`hs2`**, turn shift vs hold during mutual silence, scored with balanced accuracy, precision, recall and F1, as in Inoue et al. 2024.
  - `EventConfig` defaults: `min_context_time 3`, `metric_time 0.2`, `metric_pad_time 0.05`, `max_time 20`, `equal_hold_shift 1`, `prediction_region_time 0.5`, `sh_pre/post 1.0`, `bc_pre/post 1.0`, `bc_max_duration 1.0`, `long_onset_region_time 0.2`, `long_onset_condition_time 1.0`.
- **`evaluation.py`:** `--checkpoint <file or dir>`; for a directory it picks the lowest `val_` in the file name. Writes `runs_evaluation/<ckpt-basename>/score.csv`, or `runs_evaluation/score.csv` when a directory path with a trailing slash is given.
  - **Bug, verified:** it builds `VapDataModule` without `frame_hz`, so VAD is always made at 50 Hz. At `--vap_frame_hz 10` it fails with `ValueError: Expected input batch_size (400) to match target batch_size (2160)`.
  - Fix: pass `frame_hz=configs["model"].frame_hz`, one line.
- **No init-from-checkpoint or resume flag** in `train.py`.

### 1.4 Dependencies (`train/requirements-train.txt`)
- **Pinned:** `torch==2.3.0`, `numpy==1.23.5`, `einops==0.7.0`, `torchaudio==2.3.0`.
- **Unpinned:** `pytorch-lightning`, `soundfile`. The file's comment assumes CUDA 11.8 and the GPU build of PyTorch.
- **Missing:** `pandas`, which `dataset.py` imports (verified `ModuleNotFoundError`). `torchmetrics` arrives through pytorch-lightning.
- **Python:** these pins need Python ≤ 3.11. numpy 1.23.5 has no 3.12+ wheels. The container's 3.13 could not be used; 3.11 was.
- **Working set here:** Python 3.11.15, torch 2.3.0+cpu, torchaudio 2.3.0+cpu, numpy 1.23.5, einops 0.7.0, pytorch-lightning 2.6.6, torchmetrics 1.9.0, soundfile 0.14.0, pandas 2.0.3.
- **Inference side** (`pyproject.toml` of pip `maai` 0.2.28, PyPI upload 2026-11-28): `torch>=2.6.0`, `transformers==5.5.3`, onnxruntime, pyaudio, pygame-ce, pyqt5 and others. So training and runtime need **separate environments**, as the project already does for its runtime.

### 1.5 What the trainer does NOT cover (inference models in `src/maai/models/`)

| Runtime mode / class | Trainable with `train/`? | Why not / what is missing |
|---|---|---|
| `vap` 2-ch, CPC (`VapGPT`, `normal`) | **Yes** | This is what `train/` trains. Checkpoint layout is compatible (verified both ways, §8). |
| `vap_mc` (noise-robust) | No | Recipe (2503.06241): CHiME4/DEMAND/MUSAN noise at 5/10/15/20 dB SNR plus random gain. No noise mixing in `train/`; the unused `AudioAugmentationCallback` is a different, simpler augmentation. |
| `vap_mono`, `vap_mc_mono` (`VapGPT_mono`, 1-ch) | No | Different model class, objective (`probs_self_activity`) and codebook (16 classes); no 1-ch path in `train/`. |
| Mimi encoder, `model_type="normal-ver2"` (`EncoderMimi` / `EncoderMimiOnnx`, 12.5 Hz, `frame_rate_conv`) | No | `train/model.py` builds only `EncoderCPC`; no Mimi code in `train/`. |
| `vad` / `vad_mono` (`VadGPT`) | No | VAD-only model; no trainer. |
| `bc_det` (`BcDetGPT`) | No | Needs backchannel labels and a `bc_classifier` head; no trainer. |
| `bc` (`VapGPT_bc`: `bc_head`, `bc_detect_head`), `bc_2type` (3-way `bc_head`: react/emo) | No | Needs backchannel labels and extra losses; no trainer. |
| `nod`, `nod_timing`, `nod_para` | No | Needs nod labels from head motion; no trainer. |
| `vap_prompt`, `vap_tri` / `MaaiTri` (3-party) | No | No trainer. |
| LID heads (`lid_classify`) | No | Config fields exist; the dataset has no language labels and `training_step` has no LID loss. |

### 1.6 Licences

| Item | Licence | Source |
|---|---|---|
| MaAI code, including `train/` | MIT (© 2025 MaAI Development Team) | `LICENSE`; PyPI `maai` 0.2.28 |
| CPC code it copies | MIT (facebookresearch/CPC_audio) | raw.githubusercontent.com/facebookresearch/CPC_audio/master/LICENSE |
| CPC checkpoint `60k_epoch4-d0f474de.pt` | Not stated for the file. MaAI README: "please follow its specific license" | **(unverified)** |
| Mimi (`kyutai/mimi`) | CC BY 4.0 | HF API tag; MaAI README |
| `maai-kyoto/continuous-mimi-onnx` | CC BY 4.0 | HF API |
| `vap_jp`, `vap_en`, `vap_ch`, `vap_fr`, `vap_ca` | **CC BY-NC-ND 4.0** | HF API, `cardData.license` |
| `vap_tri` | CC BY-NC-SA 4.0 | HF API |
| `vap_{jp,en,ch,tri}_kyoto` | **MIT** | HF API; MaAI `readme/vap.md` |
| `vap_bc_{jp,en,ch,tri}`, `vap_bc_2type_jp`, `vap_nod_jp`, `vap_nod_para_jp`, `vap_nod_timing_jp`, `vap_prompt_jp` | MIT | HF API |
| `vad_{jp,en,ch}`, `bc_det_jp`, `bc_det_ch` | CC BY-NC-ND 4.0 | HF API |
| `bc_det_en` | **No licence stated** (no tag, no README in the repo) | HF API |
| Seamless Interaction data and repo | CC BY-NC 4.0 | repo `LICENSE` |

Correction to `research/build/timing-model.md`, which says "others no licence stated": every non-`kyoto` VAP/VAD/bc_det repo except `bc_det_en` now carries an NC licence tag on HF.

---

## 2. Seamless Interaction layout (as it bears on the adapter)
- **File id:** `V<vendor>_S<session>_I<interaction>_P<participant>`.
  - The participant part is not always numeric: **20,533 of 129,371** ids in `assets/filelist.csv` end in a letter (for example `P0844A`, `P0299A`).
  - The dataset's own `InteractionKey.from_file_id` regex `P(\d+)` silently drops that letter. Group on the full string instead.
- **Pairing:** the dataset groups files by the interaction key `V##_S####_I########` (`fs._group_files_into_pairs`).
  - In `filelist.csv`, grouping by (label, split, interaction key) gives **64,619 groups of exactly 2 and 132 singletons**, never more than 2.
  - 42,932 of the ids are V00 (the project's manifest keeps V00 only).
- **Paths on the public bucket**, the same ones the project's `loader.py` uses: `https://dl.fbaipublicfiles.com/seamless_interaction/<label>/<split>/{audio/<id>.wav, metadata/vad/<id>.jsonl, metadata/transcript/<id>.jsonl}`, with label ∈ {improvised, naturalistic} and split ∈ {train, dev, test}.
- **Audio.** The README's modality table says WAV, 48 kHz, 16-bit, "denoised audio with separate channels"; the folder is described as "speaker-bleed denoised".
  - **The headers say otherwise.** Two headers read here (64-byte range requests, no audio content): **WAVE format 3 (IEEE float), 32-bit, 1 channel, 48 kHz**. So each participant has a mono float32 file; the README's "16-bit" does not match these files.
  - **Paired files have identical length** in all 5 pairs checked by HEAD content-length: 148.0, 158.0, 228.0, 272.0 and 176.0 s, each pair equal. Equal length is consistent with a common time origin, but that is **(unverified)** beyond these 5.
- **VAD jsonl.** README: "VAD, JSONL, 100 Hz". Each row is `{"start": s, "end": e}` in seconds.
  - Seen in all 10 files fetched here; the project's `loader.load_vad` enforces the same 2 keys. The repo's test fixture shows an extra `is_speech` key, which the real files do not have.
  - Files can be empty or nearly so. One improvised/dev pair had 2 segments and 0 segments. Four train pairs had 13–71 segments per participant.
- **Transcript jsonl:** rows of `{"words":[{"word","start","end","score"}],"start","end","transcript"}`. Not needed by MaAI.
- **Known noise** (README): about 10 % of interactions have misaligned start/end stamps; some participant ids are wrong; there is speaker bleed; recording quality varies by vendor.
- **Project side** (read-only):
  - `training/prepare_manifest.py` emits splits_v3 **train-side V00 files only**, with `transcript_url` and `vad_url` and **no audio URL**. Its docstring says no per-file audio path is verified.
  - `engine/dyads/loader.audio_once` already uses `…/<label>/<split>/audio/<id>.wav`. HEAD returned 200 for 10 such URLs here.
  - `engine/dyads/reduce.py` reduces face and head features only; nothing in it is reused by this adapter.

---

## 3. What replaces what in the repo

**Today:**
- There is no trainer for the timing model.
- `research/build/timing-model.md` measures released MaAI/VAP weights "as published". Its finding 4 says scoring on Seamless would need each file's audio read once.
- `training/README.md` lists the timing model as a purpose of the package, but only `prepare_manifest.py` exists for it.

**Adopting `train/`:**
- **Replaces** writing an own VAP trainer and data loader. The model, objective, events and metrics come from MaAI at a pinned commit, used unmodified apart from 2 patches (below).
- **Replaces** the live weights' source. Instead of HF `vap_en` / `vap_en_kyoto`, the engine loads the project's own state dict through `Maai(mode="vap", frame_rate=10, model_type="normal", mc=False, local_model=<file>, cpc_model=<same CPC file>)`. The runtime, latency and memory already measured stay valid because the architecture is identical.
- **Adds** a project benchmark: MaAI's `hs2` metrics and `test_loss` on the splits_v3 **test** side. It sits beside, not in place of, the published numbers that cannot be reproduced.

**Files to add under `training/`** (proposed names):

| File | Purpose |
|---|---|
| `training/timing_maai/requirements.txt` | Python 3.11. `torch==2.3.0` and `torchaudio==2.3.0` (CUDA build on the cloud), `numpy==1.23.5`, `einops==0.7.0`, `pytorch-lightning==2.6.6`, `torchmetrics==1.9.0`, `soundfile`, `pandas==2.0.3`, `requests`. |
| `training/timing_maai/build_csv.py` | The adapter in §4: manifest rows → paired stereo 16-kHz WAVs + `train.csv` / `val.csv` / `test.csv`. Deletes the 48-kHz originals after conversion. |
| `training/timing_maai/run.sh` | Self-contained cloud job: clone MaAI at the pinned commit, apply the patches, fetch CPC, run `build_csv.py`, `train.py`, `evaluation.py`, `export_state_dict.py`. |
| `training/timing_maai/patches/` | (1) `evaluation.py`: pass `frame_hz` to `VapDataModule`. (2) `train.py`: optional `--init_state_dict` that calls `model.load_state_dict(torch.load(p), strict=False)` before `fit`. (3) Optional: `logger=CSVLogger(saved_dir)`, so logs do not land in the clone. |
| `training/timing_maai/export_state_dict.py` | Lightning `.ckpt` → tensors-only state dict, the shape of the released `vap_state_dict_*.pt`. Run with MaAI `train/` on `PYTHONPATH`, because the checkpoint pickles `model.VapConfig` and `__main__.OptConfig`. |
| `training/timing_maai/eval_released.py` | Wraps a released state dict (for example `vap_en_kyoto` 10 Hz) into `VAPModel` and runs the same `trainer.test` on the test CSV, giving a baseline on identical windows. |
| `training/prepare_manifest.py` (change) | Also emit `audio_url` (`{BASE}/{label}/{split}/audio/{fid}.wav`), and emit the val and test sides of splits_v3 (a `side` column). Today it lists train only. |

**Outside `training/`:** `tools/timing_measure.py` gets a `--local-model` flag passed through to `Maai(local_model=…)`.

**Changes to `research/build/timing-model.md`'s plan:**
1. **New track, "Trained on Seamless (MaAI train/)".** A 2-ch CPC VAP at **10 Hz** (the rate already measured live), trained on the splits_v3 train side, optionally initialised from `vap_en_kyoto` 10 Hz (MIT).
2. **Evaluation on the splits_v3 test side** with MaAI's own `evaluation.py`: `hs2` balanced accuracy, F1, precision, recall, `test_loss`, `test_loss_va`.
   - Baselines on the same windows: `vap_en_kyoto` (clean) and `vap_mc` en (per MaAI's README, Seamless "Not used for the noise-robust model (vap_mc)"; NC-ND weights, so evaluation only).
   - `vap_en` standard is reported only as **contaminated**: Seamless was in its training data and the split used is not stated.
3. **Correct finding 3.** Seamless is in the training data of `vap_en` (2-ch standard), the 1-ch `en` models and `vad_en`. MaAI's README states it was **not** used for `vap_mc` en.
4. **Correct the licence column** (see §1.6).
5. **Keep from the release, out of this track:** backchannel, nod and Mimi models, until code exists (§7).

---

## 4. Seamless → MaAI CSV adapter (field-by-field spec)

**Input:** manifest rows `file_id, label, split, side, vad_url, audio_url` (the `side` and `audio_url` columns are the proposed additions).

**Pairing**
1. `ikey = re.fullmatch(r"(V\d+_S\d+_I\d+)_P\w+", file_id).group(1)`. Keep the full participant string; do not use the dataset's `P(\d+)` regex.
2. Group by `(label, split, ikey)`. Keep a group only if it has exactly 2 files **and** both are on the same splits_v3 side. Log the dropped groups.
3. **Channel order:** sort the two `file_id` strings; ch0 = first, ch1 = second. Record it in `pairs.csv` (`ikey, ch0_file_id, ch1_file_id, duration_s`).
   - Order carries no meaning for training: `SymmetricSpeakersCallback` swaps channels with p = 0.5 on train batches.
   - It does matter for reading val/test events per speaker, which is why it is recorded.

**Audio, per pair**
4. Download both WAVs to a temporary directory. Read with soundfile; expect float32 mono 48 kHz and assert `channels == 1`.
5. If sample counts differ, trim to the shorter and log the difference. All 5 pairs checked were equal.
6. Resample 48 k → 16 k with `torchaudio.functional.resample` (orig 48000, new 16000), then stack to `[N, 2]` (ch0, ch1).
7. Clip to [-1, 1] and write `PCM_16` WAV, as the README asks, to `<data>/<label>/<split>/<ikey>.wav`.
   - No loudness normalisation; MaAI's loader does none.
   - Delete the 48-kHz originals.

**VAD, per pair**
8. Parse each participant's `metadata/vad` jsonl and refuse rows whose keys are not exactly {start, end}, as `loader.load_vad` does.
9. Sort, clip to [0, duration], drop zero-length segments, and merge overlapping segments within a channel (optional; the one-hot handles overlaps). Result: `vad = [segs_ch0, segs_ch1]`.

**Pair filter** (adapter choice, not from MaAI):
10. Drop the pair if either VAD file is empty, if either speaker has < 10 s of speech in total, or if `duration < 22 s`. Log every drop with its reason.

**Windows, per pair**
11. `start = 0, 20, 40, …` with `end = start + 20`. Keep a window only if `end + 2 ≤ duration`, so the 2-s horizon is real audio-backed VAD rather than padding.
    - Step 20 s follows the README. The authors' default file names (`sliding_window_ad20_ov1_ho2`) suggest they also used an overlapping variant; its meaning is **(unverified)**.

**CSV row, per window** (comma-separated, header exactly `audio_path,start,end,vad_list,session,dataset`):
- `audio_path`: absolute path of the stereo WAV.
- `start`: the window start in seconds (int-valued float).
- `end`: `start + 20`.
- `vad_list`: `json.dumps(get_vad_list_subset(vad, start, start+22))`, which keeps segments intersecting [start, start+22], rebases them to `start`, clips to [0, 22] and rounds to 2 decimals. Re-implement this or import MaAI's function; it is in `train/utils.py`.
- `session`: `ikey`.
- `dataset`: `f"seamless_{label}"`.

**Splits and outputs**
12. `train.csv` ← splits_v3 train side. `val.csv` ← splits_v3 val side, or a person-disjoint 5–10 % carved from train if the val side is reserved. `test.csv` ← splits_v3 test side.
    - **Each must hold ≥ `--data_batch_size` windows** (drop_last), or training and evaluation fail.
13. Write `stats.json`: pairs kept and dropped by reason, hours per side, speech ratio per channel.

**Volume.** Downloads are 2 × 48 kHz × 4 B ≈ **1.38 GB per dyad-hour**. Storage after conversion (16 kHz stereo PCM16) is ≈ **230 MB per dyad-hour**.
- My 5 sampled pairs averaged about 196 s. If that is typical, the 42,932 V00 files (≈ 21.4 k pairs) are of the order of **1,100–1,200 dyad-hours** (estimate from 5 samples, **unverified**). The splits_v3 train side is a subset of that.

---

## 5. Steps
1. Extend `prepare_manifest.py` (audio_url and all splits_v3 sides); run it where the job runs.
2. On the rented GPU box:
   1. Python 3.11 venv from `training/timing_maai/requirements.txt` (CUDA build of torch 2.3.0).
   2. `git clone https://github.com/MaAI-Kyoto/MaAI && git checkout 22d585a4` (`train/` last changed at 56be17c5, 2025-04-28). Apply the patches.
   3. Fetch `60k_epoch4-d0f474de.pt` (7,379,446 bytes; sha256 begins `d0f474de968c7243`) to a fixed path.
3. `python build_csv.py --manifest manifest.csv --out /data/seamless_maai`.
4. Optional: fetch `maai-kyoto/vap_en_kyoto/vap_state_dict_en_kyoto_10hz_20000msec.pt` (MIT) as `--init_state_dict`.
5. Train from `MaAI/train`:
   ```
   python train.py --data_train_path …/train.csv --data_val_path …/val.csv --data_test_path …/test.csv \
     --vap_encoder_type cpc --vap_cpc_model_pt /ckpt/cpc/60k_epoch4-d0f474de.pt --vap_freeze_encoder 1 \
     --vap_channel_layers 1 --vap_cross_layers 3 --vap_context_limit -1 --vap_context_limit_cpc_sec -1 \
     --vap_frame_hz 10 --event_frame_hz 10 --opt_early_stopping 1 --opt_save_top_k 5 --opt_max_epochs 20 \
     --opt_saved_dir /out/run1/ --data_batch_size 8 --data_num_workers 8 --devices 0 --seed 0
   ```
   - The hyperparameters are the LREC-COLING 2024 settings (20 epochs, batch 8, lr 3.63e-4, weight decay 0.001, AdamW). lr and weight decay are the `OptConfig` defaults and batch 8 is the `DataConfig` default. Epochs must be set, since `--opt_max_epochs` defaults to -1.
   - **`--vap_frame_hz` must equal the live `frame_rate`.** The CPC downsample kernel is `100/frame_hz`; the released 10-Hz weights have kernel 10 (verified).
6. Run `python evaluation.py … --vap_frame_hz 10 --event_frame_hz 10 --event_equal_hold_shift 0 --checkpoint /out/run1/` (patched), then `eval_released.py` for the baselines on the same `test.csv`.
7. Run `export_state_dict.py` and bring the result back. The operator decides what returns: about 24 MB of weights trained on public data.
8. On the Mac: `tools/timing_measure.py --local-model …` for RTF, latency and memory. It should match the existing `vap` CPC 10-Hz row, since the architecture is the same. Then the engine switch.

---

## 6. Hardware and time to train, as the sources state them
- **`train/README.md`:** "We highly recommend using GPUs for optimal performance during training." **`requirements-train.txt`:** written "for utilizing a GPU", assuming CUDA 11.8.
- **LREC-COLING 2024** (Inoue et al.): 20 epochs, batch 8, lr 3.63e-4, weight decay 0.001, AdamW. Data per language: Switchboard train 218.7 h; HKUST about 130 h, trimmed to match; Travel Agency 92.5 h; validation and test 11.5 h each.
- **IWSDS 2024** (2401.04868): 92.5 h train. Inference timing on an Intel Xeon Gold 6128 CPU; **no training hardware or time stated**.
- **Noise-robust paper** (2503.06241): about 161 h, 8:1:1 split, noise at 5–20 dB SNR, 10 Hz and 5-s context at inference; no training hardware or time stated.
- **VAP 2022** (2205.09812): early stopping at 20 epochs, AdamW lr 3.63e-4, PyTorch Lightning; no hardware or time stated.
- **No source states a GPU type, GPU memory or wall-clock training time.**
- **Measured here (CPU, 4 vCPU, not representative of a GPU):** at 10 Hz and batch 8 of 20-s stereo windows, **≈ 5.3 s per step (0.19 it/s)**. At 50 Hz and batch 2, the first step took 17 s (warm-up) and the second about 1 s.
- **My estimate (unverified):** the frozen CPC forward over 2 × 20 s dominates a step, and on one current datacenter GPU a batch-8 step should take about 0.1–0.3 s plus data loading.
  - 200 dyad-hours ≈ 36 k windows ≈ 4.5 k steps per epoch, so 20 epochs is roughly **3–8 GPU-hours**.
  - 1,000 dyad-hours is roughly **15–40 GPU-hours**.
  - Data preparation (download and resampling) is likely to take as long as training at the larger sizes: about 1.4 GB of download per dyad-hour.

---

## 7. Risks
- **Data licence.** Seamless is CC BY-NC 4.0. Weights trained on it should be treated as non-commercial: fine for the current research use, a blocker for commercial use. This is an interpretation, not legal advice.
- **Licence of the starting weights.**
  - `vap_en`, `vap_mc` en, `vad_en` and `bc_det_*` are CC BY-NC-ND 4.0. ND forbids sharing adapted material, so do not fine-tune from them for anything that leaves the operator's hands.
  - `vap_en_kyoto` (MIT) is the safe initialisation.
  - The CPC checkpoint's own licence is **(unverified)**.
  - Mimi is CC BY 4.0 (attribution only), if ever used.
- **Seamless leakage.** `vap_en` (2-ch standard), the 1-ch `en` models and `vad_en` were trained with Seamless; MaAI does not say which files or splits. Any Seamless score for them, including on the splits_v3 test side, is optimistic. Use `vap_en_kyoto` as the clean baseline; `vap_mc` en is stated as Seamless-free.
- **Missing training code.** Mimi `normal-ver2`, the noise-robust `mc` recipe, 1-channel, VAD-only, backchannel timing and detection, nods and 3-party are all outside `train/`.
  - The project's full-duplex needs (backchannels, overlap) therefore stay on released MIT `vap_bc_en` / `nod` weights, or on new code: own heads and losses on top of `VapGPT`, plus labels derived from Seamless transcripts. Those labels are not yet defined.
  - Training without noise augmentation gives a "clean" model. Live use has the browser echo canceller and mic noise, and the noise-robust paper shows clean models degrading at low SNR.
- **Code maturity.** `train/` is research code (README: "under development"; last change 2025-04-28) while inference moved on (2026-11-28). Five bugs or gaps were hit here (§1, §8).
  - Future `maai` releases may change the state-dict layout; pin the `maai` version used live.
- **Channel semantics live.** Seamless gives two clean, bleed-denoised close channels. Live, ch1 is the operator's mic after the browser AEC and ch2 is her own TTS signal. The domain gap and echo leaks are **(unverified)** until measured.
- **Data quality.** About 10 % of interactions have misaligned stamps; some VAD files are empty or sparse (1 of 5 pairs sampled); improvised acting quality varies. Filters in §4 step 10 and logged statistics are needed.
- **Audio format.** The released WAVs are float32, not the README's 16-bit. The adapter must not assume PCM16 input.
- **Reproducibility.** `everything_deterministic()` forces deterministic algorithms. On CUDA some ops may raise, as the code's own docstring notes for CPC; GPU behaviour is **(unverified)**.

---

## 8. Effort estimate (my estimate)

| Work | Estimate |
|---|---|
| Manifest extension + `build_csv.py` + unit test on synthetic pairs | 1–1.5 days |
| `run.sh`, requirements, 2–3 patches, `export_state_dict.py`, `eval_released.py` | 0.5–1 day |
| First cloud run on a small subset (≈ 20 h) end to end, debugging | 1 day + about 1 GPU-hour |
| Full run (200–1,000 dyad-hours) | ≈ 0.5 day attended + 3–40 GPU-hours + download time (§6) |
| Evaluation vs `vap_en_kyoto` / `vap_mc` baselines, Mac measurement, write-up in timing-model.md | 1 day |
| **Total for the 2-ch CPC VAP track** | **≈ 4–5 working days + GPU time** |
| Optional: noise-robust (`mc`) augmentation (noise corpora, each with its own licence) | +1–2 days |
| Optional: Mimi encoder training path matching `EncoderMimi.frame_rate_conv` | +3–5 days, research risk |
| Optional: backchannel or nod heads with Seamless-derived labels | separate project; label definition first |

---

## 9. Container run (2026-12-01, this sandbox: 4 vCPU, 15 GB RAM, no GPU)

**Environment, `d1/venv`:**
- `uv python install 3.11` (3.11.15). The system Python 3.13 cannot take numpy 1.23.5.
- `uv pip install --index-url https://download.pytorch.org/whl/cpu torch==2.3.0 torchaudio==2.3.0`
- `uv pip install numpy==1.23.5 einops==0.7.0 pytorch-lightning soundfile`, which gave pytorch-lightning 2.6.6 and torchmetrics 1.9.0.
- `python train.py --help` → **`ModuleNotFoundError: No module named 'pandas'`**. Fixed with `uv pip install "pandas<2.1"` (2.0.3).

**Data, `d1/scripts/make_synth.py`:**
- 120 s of synthetic two-speaker audio (no person): harmonic tones at 140 and 210 Hz with 4-Hz modulation, gated by turns.
  - 14 segments on ch0 and 21 on ch1, with overlaps and backchannels, plus floor noise.
  - Written as a 2-ch, 16 kHz, PCM16 WAV. VAD written as Seamless-shaped jsonl.
- 6 rows of 20-s windows with VAD relative to the window and covering 22 s, built by the §4 rule. Train = rows 0–80 s (4 rows); val = test = rows 80–120 s (2 rows).

**Training, 50 Hz** (the README command with `--opt_max_epochs 1 --data_batch_size 2 --data_num_workers 0`, CPC at a local path):
- **exit 0, 23 s wall**, 2 training steps and 1 validation batch.
- Model summary: 5.6 M parameters (3.7 M trainable).
- Logged: `loss_train` 4.707 (VAP), `loss_train_va` 0.538, `val_loss` 1.821, `val_loss_va` 0.129.
- Checkpoint `VapGPT_50Hz_ad20s_134-epoch0-val_1.82080.ckpt` (52 MB).
- Ran under single-process DDP/gloo on CPU, with IPv6 socket warnings only.

**Evaluation, 50 Hz** (`evaluation.py … --checkpoint <dir>/`):
- **exit 0, 6 s**. `test_loss` 1.8208, `test_loss_va` 0.1285; `hs2_*` all 0.0.
- The zeros are expected: the code returns 0 when no shift/hold events qualify (20-s synthetic windows, `min_context_time` 3 s). Written to `runs_evaluation/score.csv`.

**Training, 10 Hz** (`--vap_frame_hz 10 --event_frame_hz 10`): **exit 0, 8 s**, `val_loss` 2.371.

**Evaluation, 10 Hz:** **fails**, `ValueError: Expected input batch_size (400) to match target batch_size (2160)`. This is the `frame_hz` bug in `evaluation.py` (§1.3).

**Batch 8, 16 train rows (4 × repeated), 10 Hz:**
- Training ran at **0.19 it/s (≈ 5.3 s/step)**.
- Then it **aborted**: `ModelCheckpoint(monitor='val_loss') could not find the monitored key`, because the val set had 2 windows < batch 8 with `drop_last=True`.

**Export** (`d1/scripts/export_state_dict.py`, run with `PYTHONPATH=MaAI/train`; it must import `train.OptConfig` to unpickle):
- 102 tensors, top-level `ar, ar_channel, encoder, objective, va_classifier, vap_head`.
- Loading the raw `.ckpt` in maai fails under torch 2.6's `weights_only` with `Unsupported global: model.VapConfig`. Hence the export step.

**Runtime round trip** (`d1/venv-infer`):
- Set-up: Python 3.11, torch 2.6.0 CPU, `maai==0.2.28 --no-deps` plus numpy, scipy, einops, soundfile, huggingface-hub, pygame-ce, pydub, matplotlib, seaborn and pyaudio (the import needs pyaudio).
- Call: `Maai(mode="vap", lang="en", frame_rate=fr, context_len_sec=20, audio_ch1=Chunk(), audio_ch2=Chunk(), cpc_model=<CPC>, model_type="normal", local_model=<exported>, mc=False)`, then `process()` per frame over the first 30 s.
- **10 Hz:** variant `vap`. **300 frames out in 3.8 s** (≈ 13 ms per frame here, RTF 0.13–0.14). The last frame gives `vad` [0.05, 0.89], with speaker B active at 30 s in the synthetic script.
- **50 Hz:** 1,500 frames. RTF warnings above 1 during warm-up, then about 0.5.
- **Loader warnings:** "not updated from its initial value" for `mha.m` and the codebook. These are the same warnings the project saw on released weights. `m` is the fixed ALiBi slope parameter (`requires_grad=False`), deterministic at init, so the warning is benign.
- With `audio_ch2=MaaiInput.Zero()` the runtime picks the 1-ch class and fails on codebook size (256 vs 16). Pass a real second input.

**Released weights into the trainer:**
- `vap_en_kyoto/vap_state_dict_en_kyoto_10hz_20000msec.pt` (MIT, 24.5 MB) loaded into `train/model.VapGPT(VapConfig(frame_hz=10))` with **0 missing keys and 1 unexpected key** (`zero_shot.codebook.emb.weight`).
- Its `encoder.downsample.1.weight` is `[256,256,10]`, the train code's 10-Hz kernel.

**Cleanup:** the clones, both venvs, the downloaded weights and papers, and the fetched Seamless VAD and transcript files were deleted after the run. The scripts and logs remain in `d1/scripts/` and `d1/run/*.log`.

---

## Sources
- github.com/MaAI-Kyoto/MaAI, cloned at 22d585a49a9b (2026-11-28); `train/` last commit 56be17c5 (2025-04-28).
  - Read: `train/README.md`, `train/requirements-train.txt`, all `train/*.py`, `train/sample/*.csv`, `LICENSE`, `README.md`, `readme/vap.md`, `readme/vad.md`, `readme/vap_bc.md`, `readme/bc_det.md`, `pyproject.toml`, `src/maai/{model.py,util.py,encoder.py,modules.py,input.py}`, `src/maai/models/*.py`.
- https://huggingface.co/api/models/maai-kyoto/{vap_jp,vap_en,vap_ch,vap_fr,vap_tri,vap_jp_kyoto,vap_en_kyoto,vap_ch_kyoto,vap_tri_kyoto,vap_ca,vap_bc_jp,vap_bc_en,vap_bc_ch,vap_bc_tri,vap_bc_2type_jp,vap_nod_jp,vap_nod_para_jp,vap_prompt_jp,vap_nod_timing_jp,vad_jp,vad_ch,vad_en,bc_det_jp,bc_det_en,bc_det_ch,continuous-mimi-onnx}
- https://huggingface.co/maai-kyoto/vap_en/raw/main/README.md; https://huggingface.co/maai-kyoto/vap_en_kyoto/raw/main/README.md; https://huggingface.co/maai-kyoto/vap_en_kyoto/resolve/main/vap_state_dict_en_kyoto_10hz_20000msec.pt
- https://huggingface.co/api/models/kyutai/mimi; https://pypi.org/pypi/maai/json
- https://raw.githubusercontent.com/facebookresearch/CPC_audio/master/LICENSE; https://dl.fbaipublicfiles.com/librilight/CPC_checkpoints/60k_epoch4-d0f474de.pt
- github.com/facebookresearch/seamless_interaction, cloned at b61b0324 (2025-12-13). Read: `README.md`, `LICENSE`, `src/seamless_interaction/fs.py`, `tests/conftest.py`, `assets/filelist.csv`.
- https://dl.fbaipublicfiles.com/seamless_interaction/…: 10 `metadata/vad` jsonl, 2 `metadata/transcript` jsonl, 10 `audio` HEAD requests, 2 × 64-byte WAV header ranges. No audio content was downloaded.
- arXiv: 2401.04868 (IWSDS 2024), 2205.09812 (VAP 2022), 2503.06241 (noise-robust VAP), 2506.21191 (MaAI prompt / Online Conversation Dataset).
- https://aclanthology.org/2024.lrec-main.1036.pdf (LREC-COLING 2024).
- Project (read-only): `engine/dyads/reduce.py`, `training/prepare_manifest.py`, `engine/dyads/loader.py`, `engine/dyads/fetch_vad.py`, `research/build/timing-model.md`, `training/README.md`, `tools/timing_measure.py`.
