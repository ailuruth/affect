# Zhang, Wang & Song 2026: IFRGA, an LLM "inner thought flow" as the listener's latent state for facial reaction generation

Zhang, H., Wang, J. & Song, S. "Beyond End-to-End Black-Box Mapping: An Intentional Agent Framework for Cognitively Driven Facial Reaction Generation." arXiv:2609.34419v2 (22 Nov 2026), cs.AI. Exeter and William & Mary. Song leads the REACT challenges; see song-2025-react2025-challenge.md and song-2026-react2026-challenge.md in research/.

**What I read (2026-11-30):** the full arXiv HTML main text: abstract, §1–5 (method, settings, comparison, the two perceptual studies, human evaluation, RQS, ablations), Tables 1–2. The appendices (B: state evolution and probes; D: affect estimator; E: protocols, including the Seamless adaptation; F: human evaluation; H: the update prompt) were not read. I quote only numbers stated in the main text.

## The mechanism
- **Latent state.** S_t = {M_t memory, T_t retained thought, E_t emotion, A_t action, expectation and prediction error}.
- **Memory selection.** M_t = Select(𝓜_t, N_t, T_t): embedding similarity between [speaker-behaviour text N_t + retained thought] and stored memories, plus the most recent memories.
- **State update.** (S_{t+1}, at_{t+1}) = 𝓤(S_t, N_t): **one LLM call** (frozen Qwen3-8B Q4, context 8,192, 4-s bins) plus programmed updates.
  - The LLM writes the next thought T_{t+1} (text), whether to act, the next expectation, and a self-reported prediction error.
  - Emotion is updated *before* the call by a programmed rule: new values from N_t, M_t and T_t are blended with the retained emotion, and the previous prediction error sets both the new values and the retention.
  - The "inner thought flow" (ITF) is the chain of retained thoughts.
  - Affect is VAD from the **NRC VAD lexicon** on text (EmoBank r = .512/.236/.151 for V/A/D).
- **Face generation (FRGM).**
  - The thought becomes a 300-d vector, averaged with the speaker's word vectors.
  - A trained model predicts 25 values (15 AUs, V/A, 8 emotion probabilities) from the speaker's features and V/A.
  - A DiT conditioned on 317 values (thought vector, V/A, 15 AUs) predicts 25 residuals (20 DDIM steps, CFG 3). These are smoothed and clipped, and the 15 AUs are rendered.

## Results (main text)
- **REACT 2025 (MARS; 1,250 directed inputs × 10 samples).**
  - FRCorr **.8367** and FRDist **143.64**. The best listed learnt reference is .71 / 155.49; those reference numbers are not re-evaluated by the authors.
  - Diversity is low: FRDiv .0181 against GT .1876, and PerFRDiff .1596.
- **Blinded perceptual studies** (Holm-corrected Wilcoxon over contexts).
  - Full (ITF) vs **Factual summary**, same update times and token caps: Δ appropriateness +.854, Δ naturalness +.958 (24 contexts, 4 raters, p ≤ .001).
  - Full vs B_Mime: +1.79 / +1.86.
- **8 raters × 96 clips.** Full 5.527, Event-Triggered 3.059, Heuristic-Only (a rule V/A → AU) 1.445.
- **Seamless adaptation** (only the DiT retrained): AU-MAE .230 → .101, velocity gap .0095 → .0046.
- **Ablations.**
  - Full vs Learnt-Only low-frequency AU error: .234 vs .251 (60 contexts, p = .018). During long silences: .227 vs .276.
  - Fact retention after 80 thought updates with no input: 20.89% (Full), 3.08% (No-Memory), 8.06% (Only-Thought). But 57.9% of successive thoughts are near-identical (cos ≥ .995): the flow stalls.
- **Latency.** About 2.0 s per update on a laptop RTX 5090.

## Against this project's constraints and candidates
- **This is the 2026 state of the art for "a dyadic face model with an internal state", and it is the design the project's constraints exclude.**
  - The state is LLM-written text plus a lexicon-derived **named VAD** emotion (K13).
  - Its emotion update is a programmed rule (K12).
  - The LLM reads a text description of the speaker's face (N_t includes visual descriptions), so the speaker's face writes the state that drives the listener's face. That is the approval and echo route K1/K4 police. B_Mime-like copying is limited only by the DiT, with no slope bound.
- **K9.** It couples a frozen LLM by **making the LLM itself the state-update function**: text in, thought text out, retained. This is the "LLM-as-RNN" pattern (the LLM-as-RNN paper, arXiv:2601.13352, screened). It is the opposite of the project's arrangement: here the LLM *is* the state, whereas the project has the state below the LLM.
  - The matched ITF-vs-factual-summary study is the cleanest evidence I have read that carrying the LM's own previous *interpretation* (not facts) improves the appropriateness of a listener's face. That is a self-conditioning effect (sinha-2025, perez-2025 in this folder), now shown to reach the face.
- **Prior work for the dropped candidates.**
  - Face-led speech and the readiness display: IFRGA's state → action → face pathway, with "expectation" and "prediction error", is a prompted version of readiness.
  - Concern attention: memory selected by similarity to current behaviour plus thought is MemoryBank-like.
  - Nothing here is new against K16. It confirms that the field's direction (an LLM as the listener's mind) is what the project defines itself against.

## What it offers
1. **A strong 2026 baseline to beat on Seamless** for the readiness display and listener face, with a published adaptation result on Seamless (AU-MAE .101). A learned-state engine should at least match the ITF variant on blinded appropriateness.
2. **A diagnostic pair worth copying:** carry-interpretation versus carry-facts at a matched budget. In the project it becomes carry-B_T versus carry-transcript for the face generator.
3. **The stall statistic** (57.9% near-identical successive thoughts) is a warning for any self-conditioned loop through an LM, matching the telephone-game attractors.

## Limits
- Reference baselines are not re-run.
- Small rater pools (4–8).
- Low diversity.
- The LLM's self-reported "prediction error" is a generated number.
- The memory for the offline benchmark is populated from training-set interactions, selected by the speaker's full transcript.
- Appendices not read: the update prompt, the affect estimator, and the Seamless protocol.
