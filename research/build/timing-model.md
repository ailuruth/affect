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
