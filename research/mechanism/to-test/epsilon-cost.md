# Hand-off: BC1, the cost of each timing budget ε_T (for D168 (d))

Handed off 2026-12-01. The specification is research/mechanism/measurements/epsilon-cost.md (version 2). Its commit hash is pinned in log.md before any run.

## Why

The operator asked to see what each value of ε_T costs before choosing one (D168 (d)). ε_T limits how far his raw voice and face may move the agent's onset timing, beyond what his words and their STT-delayed timing already do.

## What to run, in order

1. **Q51 first:**
   - if it is allowed, measure the Kyutai STT per-word lag on Seamless train audio, against Seamless's word alignments, keeping lag numbers only;
   - if not, measure it on the operator's own spontaneous recordings.
2. **Fine-tune two turn models per person-disjoint fold** (M6's folds), both from MaAI `en_kyoto` and never from `en`:
   - η^raw, with his raw audio;
   - η^T, with his STT-delayed voice-activity track.

   In both, the own channel is voice activity plus the prosody targets. Also fit the R̂ head (specification §1).
3. **The grid:** ε_T × γ ∈ {1, 2, 4}, open-loop first passage from the factual history at each anchor (specification §2–§3), on the train cross-fit.
4. **The readouts** of specification §5, including the time-stretch slope relative to ε = 0 and the V-only scope note.
5. **Do not read the splits_v3 test side** (specification §6, stage C deferred).

## Resources

- ≤ 6 GB on the Mac, in gaps of the face work.
- The CPC features are stored under D168 (c) and are never committed or uploaded.
- Report the fine-tuning compute. If it would take longer than a night on the Mac, say so before moving it to a cloud GPU.

## What it decides

Nothing automatically. The operator chooses ε_T, and how to split it between voice and face, from the stage-B curves.

**Result:** research/mechanism/results/epsilon-cost.md.

## Disk and order (added 2026-11-30T19:58:27Z, after M6 stage A part 2)

- **BC1 needs only his channel's CPC encoder output,** because the own channel is replaced by voice activity plus prosody. At 256-d, 10 Hz and fp16, that is about **13.8 GB** for the train side.
- **This does not fit beside M6's z.** About 5.6 GB would be left.
- **Order:** BC1's extraction runs **after M6's train-side fits are frozen and its z is deleted.** That leaves about 19.4 GB of room, so 13.8 GB fits.
- **Fine-tuning reads the stored features,** never the audio again. Streaming the audio once per epoch would mean about 500 GB of transfer per pass.
- **Naturalistic only** (about 4.7 GB) is acceptable if the room is tighter by then. The result states it.

**Update (2026-11-30T23:16:11Z):** M6's z is 0.9 MB per conversation as measured, about 10 GB for both strata, against the 13.8 GB estimated. On the same scale, BC1's single-channel features for naturalistic are about 4 GB. So **BC1's naturalistic extraction may fit beside M6's z** (about 9 GB of room). Check the room when Q51 is answered.

**Context for the result (2026-12-01T02:02:21Z).** Published Full-Duplex-Bench v1 turn-taking latencies (Thinking Machines, 2026-05; notes/thinking-machines-interaction-models.md):
- TML-Interaction-Small 0.40 s;
- Gemini-3.1-flash-live (minimal) 0.57 s;
- GPT-realtime-1.5 0.59 s;
- GPT-realtime-2.0 (minimal) 1.18 s.

BC1's result should print its median latency at each ε_T beside these anchors, as **context only**. BC1 is an open-loop Seamless measurement, not Full-Duplex-Bench, so the numbers are not comparable as scores. The live system's Full-Duplex-Bench run is separate.

## WITHDRAWN (2026-12-01T03:33:33Z)

**The operator's decision of 2026-12-01** (problem-internal-state.md) drops every anti-copy budget. ε_T was a bound on his raw signal's influence, so BC1 has no decision left to inform. **Do not run it.** Q51 is moot.
