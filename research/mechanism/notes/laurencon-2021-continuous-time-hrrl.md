# Laurençon, Ségerie, Lussange & Gutkin 2021: "Continuous Homeostatic Reinforcement Learning for Self-Regulated Autonomous Agents" (read in the original, 2026-12-01)

Hugo Laurençon, Charbel-Raphaël Ségerie, Johann Lussange, Boris S. Gutkin. arXiv:2109.06580v1 [cs.AI], 14 Sep 2021. https://arxiv.org/abs/2109.06580
Companion read: Laurençon, Bhargava, Zantye, Ségerie, Lussange (et al.), "Continuous Time Continuous Space Homeostatic Reinforcement Learning (CTCS-HRRL): Towards Biological Self-Autonomous Agent", arXiv:2401.08999v1, 17 Jan 2024. It restates the same lemma as its Eqs. 7–9 and adds a 4-variable simulation.
Both were read in full from the arXiv PDFs, with text extracted by pdftotext.

This was not on the priority list. It is included because it states the Keramati–Gutkin equivalence **in continuous time, over an infinite horizon, with a body that drifts on its own**: the setting an agent that "learns by living" is actually in. The proof is one line and checkable.

## What it is / claims (exact)
- **The limitation it fixes** in discrete HRRL: "the internal state of the agent is assumed to be fixed when the agent does not take action, thus, the agent only has to reach its homeostatic set point once and take no more action to be in its perfect state."
- **Dynamics (Eq. 3).** The agent's state is ζ = [δᵀ, eᵀ]ᵀ, with δ := x − x* the internal deviation and e the external environment:

      dζ = f(ζ, u, t) dt + g(ζ, t) dS                       (3)

  "f, g and S are unknown to the agent at the beginning of its task". "If the agent does not perform any action, its internal state will naturally deviate from its current state". "Assume that each feature of x is bounded."
- **The agent senses only deviations.** "the internal information the agent has access to are the differences between the individual internal variables and their respective set points: δ := x − x*".
- **Value and deviation.**

      V^π(ζ_t, t) = ∫_t^∞ γ^{s−t} r(s) ds,  γ ∈ ]0,1[            (1)
      J^π(ζ_t, t) = E[ ∫_t^∞ γ^{s−t} d(δ(s)) ds ]               (4)

  "the integral is well-defined thanks to the discount factor and the fact that x and x* are bounded."
- **Reward (Eq. 6).** r(t) = −(d(δ))′(t).
- **Lemma 1.** "The pursuit of homeostatic stability is equivalent to the maximization of the reward. Formally, we have arg max_{π∈Π} V^π = arg min_{π∈Π} J^π." (7)
  - Proof: "by doing an integration by parts (valid even in the case where the function ζ is continuous everywhere and piece-wise C¹, which is the case when f is continuous and u is piece-wise continuous)":

        V^π(ζ_t, t) = d(δ_t) + ln(γ) J^π(ζ_t, t),   with ln(γ) < 0      (8)

- **Drive used.** d(δ) = √(δᵀδ) (Eq. 9; "in practice, ε + δᵀδ"). Reward: r(t) = −δ_tᵀ δ̇_t / √(δ_tᵀ δ_t) (Eq. 10).
- **Sign properties** under constant consumption u = [m, 0, …], near t_0, regulation negligible:
  - Eq. 13: ∂r/∂|δ_{0,1}| ≤ 0 if δ_{0,1} ≥ 0 (overshoot is punished more, the further past the setpoint), and ≥ 0 if δ_{0,1} ≤ 0 (deprivation potentiation).
  - Eq. 14, cross-need: ∂r/∂|δ_{0,2}| ≤ 0 if δ_{0,1}+tm ≤ 0. "the negative derivative means that this reward will be reduced if |δ_{0,2}| increases".
  - Eq. 15, dose: ∂d/∂(tm) ≤ 0 below the setpoint and ≥ 0 above it.
- **HJB on the deviation function (Eq. 16).**

      −log(γ) J*(ζ_t) = min_{a∈A_{ζ_t}} [ d(ζ_t, u_a) + ∂J*/∂ζ(ζ_t) · f(ζ_t, u_a) ]     (16)

- **Algorithm 1.** Model-based. A learned transition net f(ζ, u | θ_f) is trained on L_f = ‖ζ_{k+1} − ζ_k − f Δt‖². A deviation net J(ζ | θ_J) is trained on L_J = (d(ζ_{k+1}) + ∂J/∂ζ · f + log(γ) J)². Action choice is ε-greedy on a_k = argmin_a [d(ζ_k + fΔt) + ∂J/∂ζ · f]. "the drive function d is known initially, modeling the agent's a priori interoception."

## Results and conditions
- **Conditions for Lemma 1.**
  1. γ ∈ (0, 1).
  2. Bounded x and x*, so d is bounded and γ^s d → 0.
  3. ζ continuous and piecewise C¹ (f continuous, u piecewise continuous).
  4. For the paper's simplified setting: "x* is constant, ... there is no stochasticity and ... f is continuous". With stochasticity, (8) holds in expectation by linearity if the pathwise conditions hold; that is our reading, and the paper does not state it.
- Unlike Keramati & Gutkin's discrete proof, there is **no requirement that trajectories end at the setpoint**, and the body may drift.
- **Simulations.** 2-D arena with hidden resources, fatigue and sleep. Learning is shown qualitatively (Fig. 3, deviation maps).
  - CTCS 2024: set point x* = [1, 2, 0, 0] over (r1, r2, muscle fatigue, sleep fatigue). "both kinds of fatigue achieve relative stability after 2000 iteration". "70% actions taken are exploitative and 30% exploratory".
  - There are no statistics over seeds.
- **Stated open problems.**
  - "pro-social behaviors, self-sacrifice, desire for recognition" are hard to cast in HRRL.
  - The suggestion of a colony in which "each member implements de facto empathy for its cohorts ... by modeling an agent's welfare as a function of the weighted average of the internal states of all colony members".
  - "provide theoretical results on the stability of the agent learning algorithm" is left for future work.

## Relevance to the internal-state design
- **The cleanest usable lemma for "a satiable bond need cannot run away". [our corollary of Eq. 8]**
  - Since J^π ≥ 0 (d ≥ 0) and ln γ < 0, V^π(ζ_t) ≤ d(δ_t) for every policy, with equality iff the deviation is zero for almost all s > t.
  - The return available from the bond channel is bounded by the current bond deficit. A policy that elicits ever more partner signal cannot raise V above d(δ_t). Pushing the bond variable past its setpoint raises d, and so lowers V.
  - This holds with a self-draining bond variable (contact decays when the partner is absent), over an infinite horizon, in continuous time, with no endpoint condition. That is exactly the "learns by living" setting.
- **Where the corollary can fail.** It assumes reward is exactly −d′ of the **true** deviation.
  - If the agent's bond deviation is an *estimate* δ̂ updated from partner expressions, the lemma applies to δ̂, not δ. Runaway is then possible through manipulating δ̂, which is the K̂-bias failure in Keramati & Gutkin's Eq. 10.
  - The proof obligation moves to the estimator: δ̂ must not be pushable toward zero by agent actions that do not change δ.
- **The bound also holds for a coupled (empathic) drive. [ours]**
  - Take Yoshida & Man's d = d_self + w·d_partner (research/yoshida-man-homeostatic-coupling.md) with w ≥ 0 and both terms bounded and non-negative. The same integration by parts gives V^π ≤ d_self(δ_t) + w·d_partner(δ̂_t).
  - Care for the partner is therefore also satiable. Once the agent's *estimate* of the partner's deficit is zero, there is nothing to gain from it.
  - The same caveat applies to that estimate: δ̂_partner must not be movable toward zero by the agent's own effect on the partner's display.
- **Stability of the learned value.** Eq. 16 gives a concrete Lyapunov-like candidate. J* ≥ 0 decreases along optimal trajectories wherever d > −log(γ) J*: along the optimal flow, dJ*/dt = ∂J*/∂ζ · f = −log(γ) J* − d. No convergence proof for the learning algorithm is given (stated as future work).
- **Partially model-based split.** The drive is innate ("known initially") while the body model f and the value J are learned. This matches the brief: setpoints and drive form are innate, and the rest is learned by living.
- **Cross-need inhibition** appears in continuous time too (Eq. 14). With the Euclidean drive, a large unrelated deficit shrinks the reward of satisfying another need.
- **Limits.** One agent, no social variable, no stochastic analysis, no learning-convergence result. Simulations are qualitative.

## Sources
- https://arxiv.org/pdf/2109.06580v1 (full text, read 2026-12-01)
- https://arxiv.org/pdf/2401.08999v1 (full text, Lemma 1 and appendix parameters, read 2026-12-01)
