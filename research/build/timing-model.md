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

## Speed and memory: VAP as released (2026-11-30T16:12:09Z)

**Set-up:**
- Repository github.com/ErikEkstedt/VoiceActivityProjection at f39a78b2, with its state dict example/VAP_3mmz3t0u_50Hz_ad20s_134-epoch9-val_2.56.pt and the same CPC checkpoint.
- Own environment: ~/affect-models/runtime/vap, with torch 2.15 and the release's own requirements for `run.py`.
- tools/vap_measure.py.
- **Sanity:** the release's example audio gives its documented outputs (p_now, p_future, vad, probs, H).
- **One change outside the model:** WAV files are read with soundfile, because torchaudio ≥ 2.9 needs TorchCodec to load audio.

**How it can run:**
- **Offline (the release's `run.py` chunking:** 20-s context, 5-s step, over 120 s): real-time factor **0.065** on CPU.
- **Live:** the release has no incremental mode. Each new prediction reruns `probs()` over the last context window, which is what VAP-Realtime does.

| Live, re-run per step | Compute per step (median) | RTF at 10 Hz | RTF at 20 Hz | Peak RSS |
|---|---|---|---|---|
| CPU, 20-s context (as trained) | 296 ms | **3.0** | 5.9 | 1.57 GB |
| MPS (GPU), 20-s context | 180 ms | **1.8** | 3.6 | 0.68 GB |
| CPU, 5-s context | 85 ms | 0.85 | 1.7 | 0.71 GB |
| MPS, 5-s context | 51 ms | 0.51 | 1.0 | 0.71 GB |

**Reading:**
- **VAP as released cannot run live on this Mac at its trained 20-s context.** It is 1.8–3× slower than real time even at 10 predictions a second.
- It keeps up only with the context cut to 5 s. That is a departure from how it was trained, and its accuracy there is unmeasured.
- **MaAI runs the same VAP architecture incrementally** (cached encoder and transformer state) at about 9 ms per 100-ms frame on CPU (above), about 30 times cheaper.
- So for a live timing model on this Mac, **MaAI is the practical form of VAP**. Its English models differ in training data: `en` saw Seamless, `en_kyoto` did not.

## Joint memory run: the engine with the timing model (2026-11-30T16:24:04Z)

**Command:** `tools.week0.load_session --seconds 600 --with-models --with-pool --with-tts --with-timing`, sampled by tools/joint_memory.py. It uses check 9's sampler (physical footprint of every process in the session, summed once a second) but is not judged against check 9's 6-GB line.

**Components running together:**
- the engine core at 30 Hz;
- Kyutai streaming STT and the Whisper utterance recogniser, on synthetic noise;
- Kokoro af_bella, one reply every 13 s (new worker `tts`);
- MaAI vap `en` noise-robust, CPC, 2-channel, 10 Hz, fed at real-time pace in its own environment (new worker `timing_maai`);
- three idle warm Claude Code processes (the pool).

| Samples | Median | **Peak** | Cap |
|---|---|---|---|
| 583 (10 min) | 6.58 GB | **7.50 GB** | 12 GB |

**Reading:**
- The whole conversation stack with the timing model peaks at **7.5 GB, 4.5 GB under the operator's 12-GB cap.**
- The earlier summed estimate was 8.2–8.7 GB.
- The M3 pipeline's F22 was also running, in its own process, outside this tree.
- The session reported three workers "exited with 143". That is the SIGTERM exit (128 + 15) of the idle Claude pool processes when the session stopped them, not a failure. load_session.py now accepts it.

## Whole live stack with her UIKA face, measured together (2026-11-30T22:48:54Z)

**Set-up:**
- A 180-s load session with every live component: the core, streaming and utterance recognisers, Kokoro (af_bella), MaAI timing, and the idle Claude pool of 3.
- Sampled once a second by tools.joint_memory.
- At the same time, the page in headless Chrome with the live avatar her_uika_lam.zip (D170), its process tree sampled by tools.face_check over 100 s.
- The two M6 extraction shards kept running (they are not part of the live stack).

| part | peak | median |
|---|---|---|
| live stack (every process of the load session) | 6.68 GB | 6.05 GB |
| Chrome process tree, page with her face | 2.22 GB | — |
| **sum of the two peaks (upper bound)** | **8.90 GB** | cap 12 GB |

**Reading:**
- The 12 GB cap holds with 3.1 GB to spare. The earlier additive estimate (about 9.9 GB) was high.
- **The Mac itself was tight.** It has 16 GB of RAM; during the run, system-wide free memory fell to 34 %, and swap stood at 7.2 GB used afterwards (cumulative, including the operator's other apps). Free memory was back at 77 % once the run ended.
- **The two M6 shards are the largest other residents,** about 1.5 GB each. When the operator talks to her live, stopping them avoids swap pressure on the stack. They resume where they stopped: `pkill -f m6_extract_z`, then restart with the same command.

## The live stack with the copy guards off (D171 step 1) and M6 stopped (D175) (2026-12-01T08:07:04Z)

**The engine:** a 90-s load session with every live component, whose core steps `ShadowPair` in real time with the new default net ("off"). It ran without an error.
- **Peak:** 6.12 GB, against 6.68 GB on the earlier measurement (median 5.35 GB, against 6.05).
- **The difference is load, not the net:** M6's two extraction processes were still running then and are stopped now.

**The page:** render_loop_check gives 60 fps; engine → drawn 16.8 / 24.0 / 25.8 ms (p50 / p95 / p99); the closed loop reads LP 0.8 as 0.49 and JO 0.8 as 0.78, unchanged.

**With Chrome's 2.22 GB measured earlier,** the whole live stack is at most about 8.3 GB, against the 12-GB cap.
