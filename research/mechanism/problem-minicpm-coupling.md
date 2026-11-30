# The central design problem, as fixed by the operator on 2026-11-30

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
