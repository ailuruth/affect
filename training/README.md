# Training package for MiniCPM-o 4.5 (operator decision of 2026-11-30, D155 point 6)

A self-contained package the operator runs on a GPU cloud he sets up himself. It does **not** run on this Mac, in this
session, or in the Claude cloud session. **Nothing here uploads anything:** Principle 7, as reworded on 2026-11-30, means
nothing leaves the Mac automatically. The operator chooses what to upload, after the other-person filter.

No data, recordings or weights are in git: only code, configs and these instructions.

## What it trains

- **LoRA / QLoRA adapters on MiniCPM-o 4.5's language model (Qwen3-8B).** Their target is the full-duplex behaviour of the
  recorded conversations: when to speak, backchannel or yield, from the speech and timing the model hears.
- **The coupling adapter,** which writes the engine's internal state into MiniCPM-o's hidden states, *once its design
  arrives from research/mechanism/*. Until then, the package carries an empty slot for it, not a guess (D155 point 2).

## Data, and what is not on the Mac

MiniCPM-o listens to audio and watches video, so its adapters need **raw media**. This Mac stores feature streams only
(Principle 7; the data rules).

| Source | Raw media | How the cloud job gets it |
|---|---|---|
| Seamless Interaction (public, CC BY-NC) | not on the Mac | the job downloads it from the public source itself, using a manifest of file ids (`prepare_manifest.py`): splits_v3 train files only, no labels, the A13 denylist enforced |
| The operator's own recordings | **none exist** (only features are stored) | only if the operator records raw media for upload, filtered by `filter_other_people.py` first (research/questions.md Q43) |

The engine's Seamless feature streams are **not** exported: the loop's data rule keeps them on this Mac. The cloud job
recomputes the same features from the public raw files with the engine's own reduction (`engine/dyads/reduce.py`,
`engine/dyads/calibrate.py`), so the coupling adapter sees what the engine sees, and nothing leaves the Mac.

## Expected hardware

- **Full LoRA:** one 80 GB GPU (A100 or H100 80 GB), bf16.
- **QLoRA:** one 24 GB GPU (4-bit base, LoRA in bf16).

## The recipe gap (Q44)

OpenBMB's published fine-tuning recipe (github.com/OpenBMB/MiniCPM-V, `finetune/`, Apache-2.0) covers image-and-text
SFT of MiniCPM-o 2.6, MiniCPM-V 4.0 and earlier, with LoRA through `peft`. Its LoRA runs at about 13-15 GiB per A100 80 GB.
It has nothing for MiniCPM-o 4.5's audio, speech or full-duplex behaviour. `train_lora.py` is therefore not written
until the operator answers Q44: wait for the official 4.5 recipe, text-only adapters now, or our own duplex training.

## Status

- [x] README and plan
- [x] `prepare_manifest.py`
- [ ] `filter_other_people.py`
- [x] no feature export: the cloud recomputes features from public data (`engine/dyads/reduce.py`)
- [ ] `train_lora.py` and `configs/`
- [ ] the coupling adapter (waits for research/mechanism/)

Each item is built and listed in DECISIONS.md as it lands.
