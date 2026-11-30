# Tsubamoto & Horii 2026: parent–infant homeostatic co-regulation by a Metropolis–Hastings naming game between two active-inference agents

Tsubamoto, Y. & Horii, T. "Dynamic Representational Synchrony through Collective Predictive Coding: A Computational Model of Parent–Infant Homeostatic Co-Regulation." arXiv:2605.07524v3 (25 May 2026), cs.MA. Osaka University. This is the same group as zhang-2026-co-constructed-emotion-cpc.md (Horii) and the CPC/MHNG line (Taniguchi).

**What I read (2026-11-30):** the full arXiv HTML text, which is short (a workshop-length paper): abstract, §1–5, Eqs. 1–20, figure captions. Figures 3–4 are described only through the text. The paper gives no tables of numbers, so the numbers below are the ones stated in the text.

## The model (exact)
- **Two POMDP agents X ∈ {A (parent), B (infant)}.** Each has a latent z^X, the infant's visceral state as that agent represents it, on a 6×6 grid of energy × body temperature (after Keramati & Gutkin 2014). There is a shared sign w and a joint action a:
  - z_t^X ~ P(z_t | z_{t−1}, a_{t−1}, B^X)
  - i_t^X ~ P(i_t | z_t, A^X)
  - w_t ~ P(w | z^A, z^B)
  - a_t ~ P(a | w, E)
  - E is the identity: one sign per action. The five actions are Cool, Warm, Eat, Play and Sleep, with set transitions and 20% stochastic temperature branches.
- **Asymmetric access, built into what each agent must learn.**
  - The **infant** observes its interoception i^B through an accurate A^B but must learn its transition model B^B (what actions do to its body).
  - The **parent** observes the infant's body-generated exteroceptive cue i^{BA} (crying, rooting) through an A^A it must learn, but has an accurate B^A.
  - Both observations are one-hot in the same state space. So the asymmetry is in which matrix is known, not in how much information each agent receives.
- **Each agent's sign posterior from expected free energy.**
  - F_exp^X(a) = E_q[H[p(i | z)]] + KL[q(i | a) ‖ p(i | C)]
  - G^X(w) = Σ_a P(a | w) F_exp^X(a)
  - P(w | z^X) = softmax(−G^X(w))
  - The prior preference C (a peak at the grid centre) is shared and fixed.
- **Metropolis–Hastings naming game.**
  - The target is the product of experts P(w) ∝ P(w | z^A) P(w | z^B).
  - The speaker proposes w′ ~ P(w′ | z^Sp).
  - The listener accepts with r = min(1, P(w′ | z^Li) / P(w | z^Li)). This is computed from the listener's own model only, so neither agent reads the other's internal state.
  - The roles alternate. One iteration is two joint actions.
- **Online Dirichlet learning (Hebbian-like).**
  - Parent: α_A(·, i_t^{BA}) += q(z_t^A).
  - Infant: β_B(·, ·, a_{t−1}) += q(z_t^B) ⊗ q(z_{t−1}^B).
- **Conditions.** A-led (the parent always wins), B-led (the infant always wins), MHNG. 10 trials × 1,000 iterations each.
- **Metrics.**
  - C^norm = C(state)/max C.
  - KL from the true A or B to the learned one.
  - JSD^z between P(z^A_t) and P(z^B_t).
  - Area under JSD^z over iterations 20–50, against a time-shuffled control.

## Results (as stated)
- **Regulation.** Ordered MHNG > A-led > B-led in mean C^norm (Fig. 3b; no values given in the text).
- **Learning is slow.** KL[A^true ‖ A^A] and KL[B^true ‖ B^B(Sleep)] fall monotonically and become small within about **500 iterations**.
- **Alignment is fast.** JSD^z reaches about 0 after about **20 iterations**, far before either agent's model has converged.
  - The authors' explanation: the parent tracks the infant **top-down, through its accurate model of what the joint actions do** (if the infant has just eaten, hunger is unlikely), before it has learned what the cues mean.
- **Sustained coupling.** JSD^z stays low, with brief spikes at the rare 20% transitions. At those moments the infant's posterior follows the realised state and the parent's follows the likely one; the two then re-align quickly. The shuffled control has a substantially larger AUC (Fig. 4c).

## Against this project's constraints and candidates
- **It is item 2 of constraints.md §4, in miniature.** One agent comes to track the other's private state while its access to that state's most direct expression (cues) is unlearned at first. The tracking that works early comes from **the consequences of shared acts under one's own transition model**, not from the cue channel.
  - Translated: the learning sector B_T could follow him through what the agent's own acts and his words did (do(his words = factual), own acts, time), with no face signal.
  - This is a demonstration in a 36-state toy with a hand-given true transition model, not a mechanism ready to import.
- **But it learns from the cue.** α_A is updated from i^{BA}, the infant's "face". In the project's terms that is a write rule reading H_F, which K4 and K6 forbid.
  - The paper does not ablate cue learning, so it does not show how far the B-route alone carries. The early-alignment result suggests far, but only while the transition model is accurate and shared by construction.
- **The selection rule is a no-logits product of experts.**
  - With Claude as the "speaker", the proposals are drafts w′ ~ P_Claude(w′ | context). With the state as the "listener", acceptance is min(1, P_S(w′)/P_S(w)). The resulting chain targets P_Claude(w) · P_S(w), and the ratio needs only the state's own score of each draft, never Claude's probabilities.
  - This is the independence-sampler form of what lew-2023-smc-steering.md and zhao-2024-twisted-smc.md already give (K9: selection ≤ log K nats per block). It is not new as a coupling. Its CPC reading ("the word is shared, the state stays private") is the same point as Zhang 2026.
- **No emotion emerges here.** C is fixed and E is the identity. The authors say symbol emergence is not addressed.

## What it offers
1. **Evidence that top-down tracking by one's own action model can precede and outpace cue learning.** This is a reason to make B_T a model of *what shared events do*, with his words and own acts as the events, and to let it infer his state before any cue reading exists.
2. **"Rational transient desynchronization" as a testable signature.**
  - When a low-probability event happens to him, a B_T that reads only consequences should lag a face-reading B_F for a step and then re-align.
  - The size and duration of the B_F–B_T gap at such events is a measurable internal-state statistic. It would fit the two-sector body directly.
3. **A JSD-with-shuffled-control measure of dyadic latent synchrony**, usable on Seamless pairs.

## Limits
- A toy: 36 discrete states, one-hot observations of equal information, a known shared preference, a fixed one-to-one sign–action map, a hand-specified true dynamics.
- No numbers beyond iteration counts. Ten trials per condition. No ablation of cue learning against transition-model tracking.
- "Inter-brain synchrony" is an analogy only, as the authors state.
