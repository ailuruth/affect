# Glover 2026: somatic-marker analogues in a language model by re-injecting stored emotion vectors on recall

Glover, J. "The Echo Amplifies the Knowledge: Somatic Marker Analogues in Language Models via Emotion Vector Re-Injection." arXiv:2605.08611v1 (9 May 2026). Single author.

**What I read (2026-11-30):** the full arXiv HTML text: abstract, §1–6 (method, the four-condition experiments, discussion, the "should we build it" section), Tables 1–5, figure captions. The paper has no appendix.

## The mechanism (exact)
- **Model.** Gemma 3 1B-IT with pretrained Gemma Scope 2 JumpReLU SAEs (16,384 features) at layers 7, 13, 17 and 22. It is white-box: this needs access to the residual stream.
- **Emotion feature discovery.** 8 emotional probe texts (hope, grief, rage, joy, fear, love, betrayal, awe) against 8 neutral ones. At layer 22, **310 features** are "emotion-exclusive": activation > 5 on emotional text and < 1 on neutral text.
  - Mean inter-emotion cosine is 0.88 at layer 22 against 0.94 at layer 13.
- **Echo construction** (distinctive features, after "full emotion vector injection fails: shared features dominate").
  - S_j = top-K(|f_j − f̄|), with K = 50, over the layer-22 SAE code of experience j.
  - Δr_j = Σ_{i∈S_j} f_{j,i} W_dec,i.
- **Injection at every token on recall:** r′_t = r_t + α (‖r̄‖/‖Δr_j‖) Δr_j, at layer 22.
  - α = 0.05 for orientation and 0.20 for decisions; below about 0.15 there is no effect on decisions.
- **Trigger: context match at layer 7** by binarised, mean-subtracted feature overlap, BDN(f₁, f₂) = b₁·b₂ / √(|b₁||b₂|). Raw cosine fails because all contexts are > 0.999 similar. It gets 19/20 correct across domains and struggles within a domain.
- **Two-vector memory per episode:** a layer-7 context key and a layer-22 emotion echo.
- **Four conditions.**
  - A: no memory.
  - B: a semantic text label prepended to the prompt ("VMPFC patient").
  - C: echo only.
  - BC: both.
  - Outputs were rated blind by Gemini 2.5 Pro for threat and warmth (1–10).

## Results (as reported)
- **Behavioural differentiation** (temperature 0.01, α = 0.05). Fear, hope, love and joy echoes give qualitatively distinct continuations of the same prompt (Table 1; qualitative only).
- **Fear conditioning (orientation).** Three threat memories and three safe ones; seven new scenarios graded by similarity.
  - Medium similarity, threat/warmth: A 3.45/5.10, C 4.88/3.90, B 6.60/2.17, BC 7.33/1.90.
  - Safe marketplace, threat: A 2.45, C 1.80, B 1.15, BC 1.80.
  - Slope of threat on similarity: A 0.557, **C 0.799 (p = 0.011)**, B 1.195, BC 1.130 (permutation tests). **The text label alone beats the echo alone**, and the two together add nothing over the label.
- **Two-path Iowa-Gambling analogue (decisions, α = 0.20, N = 40 per condition).**
  - % good choices: A 20%, C 22% (n.s.), B 52%, **BC 80%** (BC vs B z = +2.60, p < 0.01).
  - Blue-first ordering, where the baseline is 0%: B 10%, BC 70%.
  - At α = 0.20, about 50% of generations become tangential.

## Against this project's constraints and candidates
- **K9: not available to this project as built.** Claude is black-box, and the mechanism needs residual-stream writes. Its black-box counterpart is condition B, a text label in the context. By Principle 4 and Q36 that is forbidden as "state as words", unless the text is verbatim own-episode spans (K9's "composition of the context").
- **K13.** Discovery uses eight named emotion probes. The stored vector is continuous over 310 features, but its selection is label-seeded.
- **What it shows that bears on the coupling question.**
  - In a small model, an activation-level "how it felt" signal, keyed by context similarity, shifts orientation by itself, but shifts choices only when paired with explicit content.
  - The text label is the stronger lever for both.
  - This agrees with the repo's reading (Hendel 2023; the label-equivalence worry in index.md): what reaches the LM through context acts like a label. Here an activation-level echo is weaker than the label, not richer.
- **Prior work.** A candidate claiming "affect from a past episode is re-activated by context similarity and colours later generation" in an LLM is covered here for white-box models. The repo's faul-labar-2023 note gives the human side; this paper is the LLM side.
- **Dropped candidates.** It is close to concern-attention's "re-entry of earlier hard moments", which was dropped as EntNet/MemoryBank/FAtiMA. This adds an activation-level variant to that family. Nothing in it is about a partner or a face.

## What it offers
1. **A measured dissociation to reuse as a test design.** Orientation ("how it relates to what it describes") versus decision. And the four-cell design {label, echo} × {absent, present}, with a blind external rater and a similarity gradient as the dependent measure.
   - For the project, the black-box analogue is: {verbatim own-episode spans selected by the state} × {draft selection by the state}, with the similarity-graded slope as the measure.
2. **Context keys must be decorrelated from the shared baseline** (mean-subtracted, binarised) to discriminate at all. The same issue will arise for any state-keyed retrieval over Claude-generated text.
3. **The amplitude threshold** (α 0.05 versus 0.20) is a small-model instance of selection-strength limits: weak conditioning colours tone, and only strong conditioning flips choices.

## Limits
- One 1B model; small N (20–40 per cell); toy scenarios written by the author.
- An LLM rater (Gemini 2.5 Pro) as the only measure.
- No extinction or reconsolidation. No multi-episode blends.
- Large disruption at the useful amplitude.
- The "Damasio replication" framing is an analogy.
- The reliance on Anthropic's 171 features is a citation; I did not verify it here.
