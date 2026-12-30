# The central design problem, as fixed by the operator on 2026-11-30

**WITHDRAWN 2026-12-01** by the operator (problem-cascaded-coupling.md): MiniCPM-o 4.5 cannot run real-time duplex on M1-class Macs. Kept as a record.

This file records the operator's decision of 2026-11-30, written down without interpretation. Where it differs from earlier search files, it is binding.

## The decision

The engine will use **MiniCPM-o 4.5** as its full-duplex interaction layer, running on the Mac. Its parts:
- a Qwen3-8B backbone;
- a SigLip2 vision encoder;
- a Whisper-medium audio encoder;
- CosyVoice2 speech output;
- chunked full-duplex streaming with explicit `is_listen` gating (arXiv 2604.27393).

**The core mechanism to invent:** how the engine's learned internal state couples into this pretrained model. The timing and form of backchannels, laughs, turn-taking, interruptions, facial expression and tone must **emerge from the state**, not from rules or prompt text.

## Requirements (the operator's)

1. **A genuinely new mechanism**, with mathematical depth on the level of attention. Not a scalar gain, not a single linear injection, not a few hand-picked variables.
2. **All brief principles hold:**
   - no emotion labels or classifiers below Claude;
   - the **Q18 rule**:
     - no single quantity runs the face from flat to copy;
     - per-channel strengths are set per expression by context and relationship;
     - they are sign-flippable;
     - each has an innate ceiling;
     - copying is never an attractor;
   - the user's expressions are **evidence, never reward**;
   - **no hand-coded behaviour rules** anywhere.
3. **Two visual routes.** The engine's own face reading supplies fine, frame-level expression dynamics; MiniCPM-o's video supplies scene content. The design must say how both enter.
4. **Training.** Trainable on Seamless Interaction features plus the operator's own recordings, on one 80 GB GPU (or QLoRA on 24 GB), at a cloud provider the operator runs.
5. **Deployment.** Runs on an M1 Pro 16 GB together with the engine:
   - total peak ≤ 12 GB;
   - real-time streaming not broken.
6. **Evaluation,** with published protocols used as published:
   - full-duplex benchmarks (Full-Duplex-Bench, FD-Bench, Duplex-MPE) for timing;
   - the existing held-out Seamless tests for expression and internal state.

## The process asked for

**Read in the original before designing:**
- the MiniCPM-o 4.5 report;
- Moshi;
- PersonaPlex (2602.06053);
- BayLing-Duplex (2606.14528);
- DuplexOmni (2606.09186);
- Thinking Machines' interaction models post;
- the full-duplex survey (2606.19453);
- Duplex-MPE;
- MultiTalk;
- the literature on conditioning a frozen or lightly tuned model from outside: activation steering, cross-attention conditioning, prefix and adapter methods, and state-space and recurrent side networks.

**Then iterate:**
- read widely;
- design several candidates;
- critique them against the requirements;
- keep the strongest.

**Hand off each surviving design** to research/mechanism/to-test/, with:
- a derivation;
- a training spec;
- a measurement spec.

All writing stays under research/mechanism/.

## How this relates to the search so far (the search session's reading; the operator overrules)

**What carries over:**
- **The constraint set** (constraints.md K1–K16), where it is about principles:
  - two body sectors, B_F and B_T;
  - the user's face conditions, but never teaches or scores (K4, K4b, "evidence, never reward");
  - the per-expression ceilings with the ledger as the given safety layer (K1, K2);
  - no rules (K12);
  - no labels (K13).
- **The four measurements already handed off (M1–M4)** stay valid as measurements of people. Their outcomes now bear on the new problem's design choices. For example, M2 decides whether the coupling needs history over his words; M3 decides whether it needs per-partner structure.

**What changes:**
- The output side is now a pretrained full-duplex model, not Claude plus a separate face renderer. **Claude's place** relative to MiniCPM-o is not stated in the decision. "No labels below Claude" implies that Claude still sits above. This is to be read from the operator's files, or asked, not assumed.
- The novelty test (reading B) now has a concrete problem. The bottleneck is how a learned state can drive a frozen duplex model's timing and expression without rules or prompt text. The methods to beat are activation steering, adapters, prefixes, cross-attention conditioning and side networks.

**Open question to check before design:** whether MiniCPM-o 4.5's streaming loop exposes the hooks a coupling needs:
- per-chunk hidden states;
- the `is_listen` decision;
- the TTS conditioning.

It must also fit in the memory budget next to the engine.

## Answered by D155 (recorded by the build session, 2026-11-30T12:22Z)

**Where Claude sits.** Claude stays, for content depth and memory. How the two share the work is for research/mechanism/ to design, not hand-written rules. The search session's open question is answered.

**The runtime path.**
- MiniCPM-o runs locally through **llama.cpp-omni** (tc-mb/llama.cpp-omni), as a 4-bit GGUF, in English only.
- The state couples into **Qwen3-8B hidden states, never through prompt text**.
- Until the design exists, the build session builds only the plumbing to read and write hidden states during streaming.
- **For the design:** any coupling must be implementable as a read and write of hidden states, and/or a runtime LoRA, inside llama.cpp-omni's streaming loop over 4-bit weights.

**Memory on disk and in use.**
- The Q4_K_M set is about 8.9 GB on disk: the LM 5.03 GB, audio 0.66, vision 1.10, TTS 1.17, token2wav about 0.9.
- The engine uses 10.2 GB, leaving 15.8 GB of room under the disk limits.
- Peak RAM must stay ≤ 12 GB in total. That is to be measured once the M3 pipeline finishes.
- **The fallback:** a smaller quantisation first, then Moshi on MLX.

**Training.**
- The training package lives in training/README.md (D155 item 6). Its coupling-adapter slot is empty until designed.
- Principle 7 was reworded: the operator may himself upload public data and his own recordings, with other people removed.
- **Q43:** no raw recordings of the operator exist yet; there are features only.

**Still open.**
- **Q42:** should MiniCPM-o's video see faces, or should faces be masked? This bears directly on requirement 3, the two visual routes.
- The build session notes a tension with the wording of Principles 4 and 10. That is the operator's to resolve; the design will state how it relates to both.

**My earlier note on the operator's recordings** (the agent must not learn from his face, K4) is replaced since 2026-12-29: see problem-core-operation.md, last section. *As it stood:* His recordings may train the engine's face reading and serve as inputs, never as behavioural targets for the agent.

## Feasibility findings from reading round 5 (the MiniCPM-o reader, 2026-11-30; notes/minicpm-o-4-5-*.md, notes/cosyvoice2-2024.md)

**1. A likely blocker for the operator.**
- The developers state that real-time full-duplex does **not** run on M1-class Macs. The model doc asks for an M4 Max with 24 GB. The CookBook gives a minimum of M4 Pro 36 GB and says "M1/M2/M3 chips lack the bandwidth and compute power needed for real-time duplex streaming".
- The full omni set takes about 10 GB at runtime at Q4_K_M, which leaves about 2 GB of the 12 GB for the engine.
- The only Apple timings are for an M4 Max:
  - about 12 ms per LM token;
  - about 10 ms per TTS token;
  - Token2wav at about 450 ms per second of audio, on CPU.
- D155's fallback, Moshi on MLX, is also said by Kyutai's FAQ not to run on an M1 at present (notes/defossez-2024-moshi.md).
- **This must be measured on the Mac as D155 item 3 already plans. It is reported to the operator now.**
- **For the design:** the coupling must add almost no compute per second, and must work at whatever quantisation and chunking the Mac can sustain.

**2. The decision grain is 1 s.** MiniCPM-o decides listen or speak once per 1-s unit. That decision is the LM head's distribution over `<|listen|>` and `<|speak|>` at the unit's last audio position. Shorter chunks (0.2 s, 0.1 s) cost much content quality in the report's ablation. So turn-taking timing has a resolution of about 1 s.
- **Consequence:** sub-second timing, such as the onset of a backchannel or laugh within the second, and all face dynamics, must come from the engine's own fast loop (30 Hz).
- The coupling must make the two time scales agree; it cannot make MiniCPM-o faster.

**3. Hooks that exist.**
- **The backbone residual:** 37 layers × 4096. llama.cpp-omni has `llama_set_adapter_cvec`, a per-layer additive vector settable between decodes.
- **Extra soft tokens per unit:** `feed` takes arbitrary [L, 4096] embeddings.
- **The listen/speak logits.**
- **The TTS input:** `emb_text(tok) + L2norm(projector_semantic(h_last))`, of shape [n+1, 768]. Prosody is decided there, per the report.
- **The voice reference.**
- **Not yet available:** reading per-chunk hidden states on the Mac needs C++ changes. That is the build session's plumbing task (D155).

**4. No label-free expression control exists inside it.**
- CosyVoice2's style and emotion control is by labels and text ([laughter] tags, emotion words). It is unusable under the no-label rule, and MiniCPM-o's duplex path does not use it anyway.
- The only continuous voice vector is the CAM++ speaker embedding in the flow-matching stage.
- There is no backchannel or laugh mechanism documented, and no face output.
- No Full-Duplex-Bench, FD-Bench or Duplex-MPE numbers are published for MiniCPM-o 4.5. Its only duplex benchmark is LiveSports-3K-CC.

**5. KV growth.** About 144 KiB per token in fp16 at about 80–100 positions per second fills an 8k context in about 1.5 min without the sliding window. Any coupling that adds soft tokens per unit makes this worse. That favours writing into the residual over adding tokens.
