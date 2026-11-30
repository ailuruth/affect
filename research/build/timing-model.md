# The real-time timing model (D161): published candidates and their evaluations

Started 2026-11-30T15:48:25Z. Operator decision of 2026-12-01 (D161, point 6): measure a published small turn-taking model on this Mac, VAP first, as released. Report:
- real-time factor and latency;
- peak memory together with the engine (≤ 12 GB in total);
- its published turn-taking evaluation, used exactly as published.

If a stronger published model of similar size exists, measure it the same way.

## Candidates

| Model | Release | Licence | Weights | Trained on | Published evaluation |
|---|---|---|---|---|---|
| **VAP** (Ekstedt & Skantze, Interspeech 2022) | github.com/ErikEkstedt/VoiceActivityProjection, last push 2024-05-29 | MIT (code) | one stereo state dict in the repo; CPC encoder from facebookresearch | Switchboard / Fisher (LDC) | **Switchboard**, 135 test dialogues, weighted F1: S/H 0.899, S/L 0.786, S-pred 0.733, BC-pred 0.723 |
| **MaAI** (Inoue et al., Kyoto; VAP real-time, 2025–26) | github.com/MaAI-Kyoto/MaAI, pip `maai`, last push 2026-11-28 | MIT (code); `*_kyoto` weights MIT; others no licence stated | 37 models on huggingface.co/maai-kyoto (turn-taking, backchannel timing, backchannel detection, VAD, nods; CPC or Mimi encoder; 2-ch and 1-ch) | English `en`: Switchboard + **Seamless Interaction** + Online Conversation Dataset; `en_kyoto`: Online Conversation Dataset only | turn-taking S/H balanced accuracy on a 10 % session split of Japanese corpora that are **not released** (2506.21191); backchannel paper (NAACL 2025) on Japanese data |

Smaller end-of-turn detectors (Smart Turn v3, OpenYap Turn, VoxTurn) predict only the end of the user's turn, not backchannels or overlap. They are noted, not measured, unless the operator asks.

## Findings that bear on "exactly as published"

1. **VAP's published test needs Switchboard** (LDC97S62), a paid, licensed corpus that is not on this Mac. Without it, VAP's published scores cannot be reproduced here.
2. **MaAI's published turn-taking test data is not public**: Japanese corpora, with no release statement in the paper.
3. **MaAI's English model was trained partly on Seamless Interaction.** Seamless is therefore not held-out data for it, including our splits_v3 test side. MaAI's `en_kyoto` model (MIT) was not trained on Seamless.
4. **Raw audio.** Both models take 16-kHz audio of both speakers. The Mac keeps only feature streams. Scoring on Seamless would mean reading each file's audio once and keeping only the model's numbers, as D95 already allows for pitch and loudness. It would not be "as published", and is a substitute to be stated as one.

## What runs now regardless

Real-time factor, per-frame latency and peak memory beside the engine, for VAP as released and for MaAI's English models. None of these needs any evaluation data; synthetic stereo audio is enough. Results go here.

## Speed and memory: MaAI 0.2.28, English models (2026-11-30T16:04:56Z)

**Set-up:**
- tools/timing_measure.py, in its own environment (~/affect-models/runtime/timing, 1.5 GB with the downloaded weights).
- 120 s of synthetic two-channel turn-taking audio (no person, no recording), fed through MaAI's own per-frame `process()` step as its real-time worker does.
- CPU only, 8 torch threads.
- The first 5 s, which fill the context, are excluded.
- CPC encoder: Libri-light 60k_epoch4 (sha256 d0f474de…, matching its name).
- **Caveat:** the M3 pipeline's F22 was running on one core at the same time.

| Model | Frame period | Compute per frame: median / p95 / max (ms) | Real-time factor | Peak RSS |
|---|---|---|---|---|
| vap `en` noise-robust (vap_mc), CPC, 2-ch | 100 ms | 9.1 / 11.8 / 25.4 | 0.093 | 0.37 GB |
| vap `en` standard, CPC, 2-ch | 100 ms | 9.2 / 11.7 / 27.1 | 0.094 | 0.41 GB |
| vap `en` noise-robust, CPC, 2-ch, 20 Hz | 50 ms | 8.7 / 12.9 / 31.1 | 0.183 | 0.58 GB |
| vap `en` noise-robust, Mimi encoder, 2-ch | 80 ms | 21.8 / 28.2 / 176.8 | 0.288 | 0.80 GB |
| vap `en_kyoto` (MIT; never saw Seamless), CPC, 2-ch | 100 ms | 9.3 / 12.6 / 53.6 | 0.097 | 0.39 GB |
| vap `en_kyoto`, Mimi encoder, 2-ch | 80 ms | 20.9 / 24.0 / 44.5 | 0.265 | 0.59 GB |
| vap `en` 1-channel (user only), CPC | 100 ms | 3.8 / 5.2 / 13.2 | 0.039 | 0.32 GB |
| backchannel timing `bc` `en`, CPC, 2-ch | 100 ms | 11.5 / 16.4 / 114.2 | 0.125 | 0.39 GB |

**Latency:** a prediction lags its newest audio by at most one frame period plus the compute: about 110 ms at 10 Hz and 60 ms at 20 Hz on CPC. The worst single frame seen was 177 ms (Mimi), still within its own 80-ms period on average, but late for that frame.

**Memory with the engine** (a sum of separate measurements; a joint run follows):
- the engine's live stack is 5.9 GB physical footprint (week0.md, M1: core, streaming and utterance ASR, idle Claude pool);
- Kokoro adds about 2.0 GB (the af_bella render);
- MaAI adds 0.3–0.8 GB;
- total about **8.2–8.7 GB, under the 12 GB cap**.

**Loading:** the loader reports some parameters "not updated from their initial value" (`mha.m`, the codebook). These are MaAI's own warnings on its released checkpoints, reported as seen.

**Next:**
- VAP as released (Ekstedt's repository and checkpoint), measured the same way;
- the joint run with the engine;
- the turn-taking scores, after Q45.
