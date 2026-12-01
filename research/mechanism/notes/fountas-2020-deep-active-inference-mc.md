# Fountas, Sajid, Mediano & Friston 2020: "Deep active inference agents using Monte-Carlo methods" (read in the original, 2026-12-01)

Citation: Z. Fountas, N. Sajid, P. A. M. Mediano, K. Friston. "Deep active inference agents using Monte-Carlo methods." NeurIPS 2020. arXiv:2006.04176v2 (22 Oct 2020). https://arxiv.org/abs/2006.04176

What I read: arXiv v2 PDF, text-extracted: §1–5 in full (active inference recap, architecture, free energy and EFE, MCTS and habitual network, precision, results on dynamic dSprites and Animal-AI, comparison with model-free RL, concluding remarks). Not read: the supplementary material (derivation of Eq. 8, training details, traversals).

## What it is (exact)
- **Generative model.** Learned latent s_t (Gaussian), observations o_t (Bernoulli pixels), transition P_θs(s_{t+1}|s_t, a_t), decoder P_θo(o_t|s_t), encoder Q_φs(s_t), habitual policy Q_φa(a_t).
- **Variational free energy per step** (Eq. 4):
  F_t = −E_{Q(s_t)}[log P(o_t|s_t)] + KL[Q(s_t) ‖ P(s_t|s_{t−1}, a_{t−1})] + E_{Q(s_t)} KL[Q_φa(a_t) ‖ P(a_t)],
  where P(a) = Σ_{π: a₁ = a} P(π) is the planner's action distribution (Eq. 5). Training adds KL[Q(s_t) ‖ N(0, 1)].
- **Expected free energy, as computed** (Eq. 8):
  G(π, τ) = −E_{Q(θ|π)Q(s_τ|θ,π)Q(o_τ|s_τ,θ,π)}[log P(o_τ|π)] (8a, preference)
  + E_{Q(θ|π)}[E_{Q(o_τ|θ,π)} H(s_τ|o_τ, π) − H(s_τ|π)] (8b, state information gain)
  + E_{Q(θ|π)Q(s_τ|θ,π)} H(o_τ|s_τ, θ, π) − E_{Q(s_τ|π)} H(o_τ|s_τ, π) (8c, parameter information gain).
  θ is sampled with MC dropout; entropies are closed-form for Gaussian and Bernoulli; ancestral sampling through the learned model.
- **Policy.** P(π) = σ(−G(π)) (Eq. 3), evaluated by MCTS with the UCB U(s, a) = G̃(s, a) + c_explore · Q_φa(a|s) · 1/(1 + N(a, s)) (Eq. 9). The habitual network Q_φa is trained to reproduce executed actions and steers tree expansion. Planning stops when max P(a) − 1/|A| > T_dec.
- **Top-down precision** on the transition: s_t ~ N(µ, σ²/ω_t), with
  ω_t = α / (1 + e^{−(b − D_{t−1})/c}) + d, D_t = KL[Q_φa(a_t) ‖ P(a_t)] (Eq. 10).
  Precision is high when the habit agrees with the planner. The authors liken ω to β in β-VAE: it pushes the encoder toward independent latent dimensions.
- **Reward is an observation preference.** "We encode the actual reward from both environments as the prior distribution of future expected observations log P(o_τ|π)."

## Results
- **Dynamic dSprites (object sorting).** All EFE variants (8a; 8a+b; 8a+b+c) collect similar reward, but the variants with information gain explore more. All reconstruct reward better than a reward-maximising baseline, and the ranking matches their disentanglement.
- **Disentanglement.** Agents using ω_t have lower total correlation of Q(s) than the same agent with ω fixed at its average, the reward baseline and a plain VAE.
- **Behaviour.** Epistemic exploration early is "overtaken by reward seeking … once the agent is reasonably confident". Best T_dec ≈ 0.8 (dSprites) and ≈ 0.1 with 16 MCTS loops (Animal-AI).
- **Lights-off.** With visual input withheld, the agent keeps predicting and planning, degrading with the length of the blackout. This holds although the transition model is feed-forward.
- **Against model-free RL (Animal-AI, 2M iterations):** clearly better than DQN and A2C, comparable to PPO2, with less variance across runs. The authors say this is "not … a thorough benchmark".

## Relevance to the internal-state design
- **Where the need lives in this design: outside the latent.** Preference enters only as log P(o_τ), a fixed prior over *observations*. The latent s is shaped by reconstruction, transition prediction and the precision ω. Needs are therefore not structure inside the latent space; they are a target distribution on outputs.
- **Homeostatic reading.** Put interoceptive channels in o and set P(o_intero) peaked at the set-point. Then 8a is a need term whose cost goes to its minimum at satiation, so the pull fades there. But the fade is a property of a hand-set prior, not of the learned latent. The latent only carries it if the decoder maps latent regions to those observations.
- **ω_t is an affect-like scalar with an exact form.** It is a logistic function of habit–planner disagreement, it gates how precisely the latent transition is learned, and it changes the geometry of the latent (disentanglement). It sits close to hesp-2021 (valence as change in policy precision) but on *state-transition* precision. It is a candidate example of "a global modulator that reshapes the latent", not a region in it.
- **The EFE terms are learned scalar fields over latent × action.** In principle G(s, a) is an energy over the learned latent whose low regions are attractive. But it is computed by tree search per decision and never stored as a field, so it cannot be inspected for attractors.
- **What it cannot express.** No persistent internal variable that depletes and is satiated. Preferences are static. No emotion regions; the latent is explicitly pushed toward disentangled factors of the *world*, not of the agent's condition. Only discrete actions.

## Sources
- arXiv:2006.04176v2 PDF (read). Code (as stated): https://github.com/zfountas/deep-active-inference-mc
- Related repo notes: hesp-2021-deeply-felt-affect.md (research/), millidge-2020-deep-active-inference-policy-gradients.md and tschantz-2022-interoceptive-control-active-inference.md (this folder), hafner-2020-action-perception-divergence.md (research/).
