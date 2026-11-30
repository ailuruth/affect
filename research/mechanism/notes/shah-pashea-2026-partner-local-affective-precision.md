# Shah & Pashea 2026: partner-local affective precision in social active inference

Shah, H. & Pashea, A. "Partner-Specific Affective Precision in Social Active Inference." arXiv:2609.24876v1 (21 Sep 2026). Code: github.com/har5h1l/affect_aif (not opened).

**What I read (2026-11-30):** the full arXiv HTML text: abstract, §1–5, Appendix 1 (generative process, partner tables), Appendix 2 (the focal agent's POMDP) and the opening of Appendix 3 (the affective-precision update). I did not read the remainder of Appendix 3 (the exact categorical update with its persistence prior), Appendix 4 (protocols, uncertainty estimation) or Appendix 5 (profile parameters).

## The mechanism (exact)
- **The task.** A focal pymdp agent plays a repeated trust game with 4 scripted partners.
  - Each partner has a hidden type (cooperator, reciprocator, exploiter, random) and a hidden stance (trusting, neutral, hostile).
  - Investment a ∈ {0, …, 5}. Payoff 10 + 0.5a if the partner cooperates, 10 − a if it defects.
  - Stance transitions interpolate between a trust-building and a trust-damaging matrix by ρ(a) = a/5. Trust is slow to build and fast to lose.
- **One generative model M_k per partner** (type × stance × own investment = 72 states), with planning horizon H = 4 (6⁴ = 1,296 policies per partner).
- **Affective signal = partner-response predictability, not payoff.**
  - ε_{k,t} = −log Σ P(ô_k | type, stance) q⁻_{k,t}(type, stance): the surprisal of partner k's observed response under the *pre-update* posterior.
  - Affective charge: φ_{k,t} = α(log 2 − ε_{k,t}) = α log(p_{k,t}/0.5).
  - φ shifts a categorical posterior over the inverse precision β_k, with a persistence prior (Appendix 3). The authors call it an auxiliary tracker, not a state inside the POMDP.
- **Deployment.** γ_k = γ_base / β̄_k. Within-partner policy scores are sharpened or flattened about the partner's mean, ũ_{k,π} = ū_k + γ_k(u_{k,π} − ū_k), then a softmax over all 5,184 partner–policy candidates.
  - The precision changes **how strongly** beliefs are acted on, not their content.
- **Ablations.** Shared β (evidence pooled across partners); tracked-only (β updates but γ fixed); no-affect.

## Results (30 seeds per condition, 95% CIs)
- **Precision tracks predictability, not payoff.** Active-encounter partial correlations: precision–surprisal r = −0.660 [−0.766, −0.492] against precision–payoff r = 0.094 [−0.112, 0.291].
  - Pooling (shared β) weakens the first to r = −0.454.
- **Tracked-only ablation.** β̄ moves almost identically (mean-range difference 0.043), but full modulation lowers policy entropy by **0.770 nats** [−0.966, −0.577].
  - Payoff 2003.3 against 1966.8: a difference of 36.5, CI [−8.6, 84.1], which includes 0.
- **Partner choice.** Policy entropy 6.887 against 7.657 for no-affect. Selected partner types stay balanced (all differences' CIs include 0).
- **Abrupt betrayal** (partner 0 switches stance at round 31).
  - Entropy −2.149 nats against no-affect.
  - Type–stance accuracy +0.158 [0.084, 0.226]; payoff +58.2 [37.5, 82.3].
  - But confidence built before the switch **stays behaviourally active after it** (a lag).
- **Gain sweep.** The β̄ range rises monotonically from 0.097 (α = 0.05) to 0.675 (α = 8.0), Spearman ρ = 1.0. Payoff is not monotone.
  - The "anxious-reactive" profile (naive prior, high gain) has the highest betrayal payoff (2285.8).

## Against this project's constraints and candidates
- **Family.** This is the affect-as-precision line: Hesp et al. 2021 "deeply felt affect", cited as [15], made partner-local and driven by response surprisal.
  - It is a recombination by its own account. The novelty claimed is locality per relationship plus the predictability source.
- **K12/K13.** "Affective charge" is a named, hand-specified scalar rule (log-evidence against chance). The partner types are hand-enumerated.
- **K6.** The tracker *sets a gain*: policy precision. K6 forbids anything memory-derived from setting a gain. The paper is a clean example of exactly the route K6 closes. The confidence lag after betrayal is the failure K6 anticipates: stale history acting as a gain.
- **K4, positively.** The signal is computed from the partner's *response* (his move), not from his displayed affect.
  - The project's analogue is the surprisal of his words given the agent's model of him: T-typed, so K4-admissible as a learning or scoring quantity.
  - The paper's central dissociation transfers. "How predictable he is to me" is a different quantity from "how well things are going", and both can be computed from T alone.
- **K11.** Per-partner, expectation-relative updates with persistence fit K11's description of human dynamics. But the project has one person, so locality across partners matters only if "partner" is replaced by "topic" or "episode".
- **Dropped candidates.** The dropped modulator-space sketch (broadcast modulators setting gains) is close in spirit and was dropped partly for the K6 reason. This paper adds nothing that rescues it.

## What it offers
1. **A K4-clean, label-free statistic for B_T:** the per-topic or per-episode surprisal of his words under the agent's model of him, kept separate from any valence of outcome. It is measurable on Seamless today as a candidate structure variable. Here it is a probe target, not a gain.
2. **The tracked-only ablation as a design pattern.** Separate "the state moved" from "the state was used". This is the same separation the project needs to show that a B_T quantity matters to behaviour only through its permitted route.
3. **The lag after betrayal** is a concrete, testable dynamic. If the project's B_T keeps a confidence-like quantity, it should be tested for staleness after a sharp change in his manner.

## Limits
- Scripted partners with four hand-designed types; a binary response channel; a discrete POMDP.
- Payoff effects mostly include 0 outside the betrayal regime.
- The precision tracker sits outside the generative model, so the agent cannot anticipate its own confidence, as the authors note.
- No human data.
