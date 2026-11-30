# Critique of coupling round 1: requirements, safety and feasibility (2026-11-30)

**Source.** An independent critic (a subagent that did not write the design) reviewed candidates/coupling-round-1.md against problem-minicpm-coupling.md, the brief, Q18 and Q29, constraints.md, the build core, the round-5 notes, D70/D95/D154/D155 and A13. This file records the critique faithfully, condensed.

## Verdict: redesign

Two problems are structural, not patches:
- **(1)** The safety layer the design relies on, the K1/K2 ledger with its shadow, cannot be computed for any route through MiniCPM-o.
- **(2)** D's single latent for self and other makes "read him, then act from that state" a copy route by construction.

**What stays:** A (FPE) can remain the coupling operator inside a redesign, provided it is fed **only partner-free state**.

## Blocking problems and fixes

1. **D is a copy route.**
   - *Problem.* q_φ(x | his behaviour) is the x whose decoding reproduces his behaviour. Set as the agent's own x, it makes the agent emit his behaviour, and copying at the ceiling becomes the attractor.
   - *Fix.* Use two latents, **x_self and x_other**. x_other enters x_self's prior only as an input, with a bounded toward-copy slope shown for the decoder on x_other.
2. **MiniCPM-o's audio route is an uncapped H_F route, and no shadow exists for it.**
   - *Problem.* His prosody is F-typed. Whisper hears it raw, and the layer drives words, timing, prosody, and (through h_u) B's π_k and the face display. The ledger's partner-free run would need a second MiniCPM-o pass with his voice neutralised, which is impossible on M1 and undefined for raw audio.
   - *Fix.*
     - Put the question to the operator as Q42's audio counterpart.
     - Type every layer output as F.
     - Let the engine face read only the layer's decision events, counted as routes, with their partner-caused slope measured.
     - Clamp attenuate-only the voice's total toward-copy slope by WORLD re-synthesis. This costs CPU.
     - Count the layer's acts in K8's loops at full sensitivity.
3. **A gives his face an unbounded route into words, timing and prosody (K2).**
   - *Problem.* r_j(x) and β_j(x) read B_F.
   - *Fix.*
     - Drive A from **partner-free state only**: B_T plus the engine's shadow B_F.
     - Let face influence pass only through C, on the listen/speak logit and the TTS input. A bounded log-odds shift there gives a per-unit KL bound.
     - C's write also reaches later text through the KV cache, so it needs its own divergence bound.
4. **K5 (tempo).**
   - *Problem.* τ_j = ∫ r_j(x) du integrates a rate computed from T-containing state.
   - *Fix.* Count it as a tempo route and show it does not reach the face (T1). Or let r_j read only non-T components, or use a latch form.
5. **Claude is missing.**
   - *Problem.* D155 keeps Claude for content and memory, and the design never says how Claude's words enter the layer. §5's "through the state and Claude" is impossible, because Principle 4 forbids Claude from reading the state.
   - *Fix.*
     - A learned division of labour, with no rules (Q29).
     - K9's divergence-bounded path for the layer's state-shaped text before it reaches Claude.
     - A source for the laugh sound: CosyVoice2 makes laughter only through labels, so the build core's laugh synthesiser must be named.
6. **D conflicts with the build core (Principle 10).**
   - *Problem.* D's prior "is the engine's B_F update" yet is "free to carry whatever explains behaviour". It cannot be both.
   - *Fix.* Choose one and say so: the build core's fixed B_F, leaving little for the ELBO to learn, or a new learned latent, which is a second core.
7. **Mac feasibility.**
   - *Problem.* The developers say M1–M3 cannot run real-time duplex. The layer takes about 10 GB of the 12. The remaining ~2 GB must hold the engine, face reader, renderer, the engine's own ASR (B_T needs his words; MiniCPM-o produces no user transcript), the coupling and the posterior, plus KV growth. Full duplex on a laptop also needs echo cancellation.
   - *Fix.* Make M6 (D155's measurement) a **go/no-go gate** before any training money is spent, with the fallback named in advance.
8. **The llama.cpp changes are understated.**
   - *Problem.*
     - FPE needs a new ggml rope op with float per-token, per-band angles (llama_pos is an integer), a Metal kernel, Qwen3 graph changes, and stored per-token phases.
     - The sliding "context" mode re-indexes RoPE and would destroy the stamped phases.
     - C's mid-forward multiplicative write at one position of a 74-token prefill is neither a cvec nor a weight LoRA. It needs a custom graph op, outside D155's envelope.
     - GQA has 8 KV heads, so heads must be chosen per KV group.
     - Qwen3-8B has 36 layers, not 37.
   - *Fix.* State these changes in the design.
9. **Training feasibility and data.**
   - *Problem.*
     - A 4-min interaction is about 20k tokens. bf16 on 80 GB is plausible. QLoRA on 24 GB needs 1–2-min windows, so truncated BPTT with carried state is required for the slow clocks.
     - The design must either train against the quantised forward or measure the bf16–Q4 gap.
     - "Prosody numbers" cannot be differentiated through speech-token sampling and Token2wav.
     - Masking faces in Seamless video leaves almost no scene.
     - Raw Seamless audio and video in the cloud conflict with D70, D95 and A13 as written.
   - *Fix.*
     - A probe head for prosody.
     - Drop video in training, and state the train–runtime shift this causes.
     - An explicit operator amendment for raw audio and video in the cloud, with the A13 denylist enforced by the cloud loader. Training is Seamless-only: the operator's recordings cannot be listener targets, and none exist (Q43).
10. **B's timing is not causal.**
    - *Problem.* The decision comes at the end of unit u. Text, TTS and Token2wav put the voice in unit u+1 or later. π_k also reads the F-contaminated h_u.
    - *Fix.* Onset = decision time + measured latency + π offset, with playback scheduled. B also must not use the wt0 lexicon at runtime: as a token-to-behaviour mapping it is a hand-written rule (K12).
11. **Evaluation is under-specified.**
    - *Problem.*
      - Duplex-MPE's code and data are unreleased.
      - CANDOR is gated by licence, and Full-Duplex-Bench v2 needs OpenAI and Gemini keys; both are operator decisions.
      - Laughs and nonverbal sounds score as silence in v1.
      - If the M1 cannot run in real time, there are no Mac numbers.
      - The existing held-out Seamless tests test the build core, not a coupling.
    - *Fix.*
      - Report engine-on against engine-off; A's neutral state is exactly stock MiniCPM-o.
      - Declare the benchmark state: fresh per sample, learning frozen at its innate value, face reader absent, no image.
      - Pass FD-Bench's preamble through unchanged.
      - Define the coupling's own held-out tests before any run: held-out-person likelihood of listen/speak per unit and of onset position within the unit, plus lesions (A, B, C each off) and steering of x, with sealed predictions.

## Keep

- A's exact identity at neutral, its order preservation and its low cost.
- The two-clock factorisation, made causal and freed of the lexicon.
- The masking guard, extended to audio by an operator decision.
