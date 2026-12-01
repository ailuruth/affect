# Melo, Meyn & Ribeiro 2008: "An Analysis of Reinforcement Learning with Function Approximation" (read in the original, 2026-12-01: the authors' corrected arXiv version, not the ICML 2008 printing)

- Francisco S. Melo, Sean P. Meyn, M. Isabel Ribeiro. "An analysis of reinforcement learning with function approximation." Proc. 25th International Conference on Machine Learning (ICML 2008), pp. 664–671. DOI 10.1145/1390156.1390240 (both as given in the arXiv record's journal-reference and related-DOI fields).
- **What I read:** arXiv:2611.10981v1 [cs.LG], submitted 7 Nov 2026 by Francisco S. Melo (per the arXiv submission history). https://arxiv.org/abs/2611.10981. I read the full LaTeX source (`melo08icml.tex`) from https://arxiv.org/e-print/2611.10981, so the equations below are exact.
- **This is not the ICML text.** The arXiv comment and the paper's Acknowledgements say (verbatim): "This version of the paper corrects the one that was presented at the 25th International Conference on Machine Learning. We corrected condition (7) of Theorem 1 and its proof, as well as the importance-sampling update (11). We also made the assumptions of Theorems 1 and 2 more precise and revised the proof of Theorem 2, adding an appendix with the auxiliary results it uses." The ICML 2008 PDF (https://icml.cc/imls/conferences/2008/papers/652.pdf) is blocked by this session's network policy and was NOT READ. **Cite the arXiv version, and say so, for any condition below.**

## What it is / claims (exact)

**Setting.** MDP with compact state space X ⊂ ℝ^p, finite A, discount 0 ≤ γ < 1, bounded reward r(x, a, y). Linear Q_θ(x, a) = φ′(x, a)θ, θ ∈ ℝ^M. For a fixed policy π the chain (X, P_π) is assumed "uniformly ergodic with invariant probability measure μ_X", with π(x, a) > 0 for all a and μ_X-a.a. x. μ_π(U × {a}) = ∫_U π(x, a) μ_X(dx). Basis functions are assumed "bounded and linearly independent in L²(μ_π)". Σ_π = E_π[φ(x, a)φ′(x, a)].

**Q-learning with linear FA, fixed behaviour policy (Theorem 1, verbatim):** "Let M, π and {φ_i, i = 1, …, M} be as defined above. If there is η > 0 such that, for all θ,
 Σ_π ≥ 2(1 + η)γ² Σ*_π(θ) (7)
and the step-size sequence verifies Σ_t α_t = ∞, Σ_t α_t² < ∞, then the algorithm in (6) converges w.p.1 and the limit point θ* verifies the recursive relation Q(θ*) = Π_Q 𝐇Q(θ*), where Π_Q is the orthogonal projection onto Q." Here Σ*_π(θ) = E_π[(φ^θ_x)′φ^θ_x], with φ^θ_x the feature row of a greedy action for θ at x; 𝐇 is the Bellman optimality operator; update (6) is θ_{t+1} = θ_t + α_t φ(x_t, a_t)Δ_t, Δ_t = r_t + γ max_b Q_t(x_{t+1}, b) − Q_t(x_t, a_t).
- Authors on (7) (verbatim): "condition (7) is quite restrictive. For example, if the features have the same norm for all actions, then Σ_π and Σ*_π(θ) have the same trace, and (7) can only hold if γ < 1/√2. … Such condition will seldom be met in practice."
- Interpretation (verbatim, italic in the paper): "In problems where the performance of the agent greatly depends on future rewards (γ ≈ 1), the information provided by the learning policy can only be "safely generalized" to nearby greedy policies".

**SARSA with linear FA and a θ-dependent policy (§3.2).** Learning policy π_θ with π_θ(x, a) ≥ ε/|A| "(for example, a mixture of uniform exploration, with probability ε, and a softmax policy with respect to φ′(x, a)θ_t) and is Lipschitz continuous with respect to θ, with Lipschitz constant C (with respect to some preferred norm)". For every fixed θ the induced chain (X, P_θ) is uniformly ergodic; features bounded and linearly independent in L²(μ_{π_θ}). Update (verbatim) θ_{t+1} = θ_t + α_t φ(x_t, a_t)Δ_t, Δ_t = r_t + γφ′(x_{t+1}, a_{t+1})θ_t − φ′(x_t, a_t)θ_t, with a_t ~ π_{θ_t}, i.e. **the policy changes at every step**.

**Theorem 2 (verbatim):** "Let M, π_{θ_t} and {φ_i, i = 1, …, M} be as defined above, with X finite. Let C be the Lipschitz constant of the learning policy π_θ with respect to θ. Assume that the step-size sequence verifies Σ_t α_t = ∞, Σ_t α_t² < ∞. Then, there is C_0 > 0 such that, if C < C_0, the algorithm in (12) converges w.p.1."

**Proof structure (exact pieces).** ODE θ̇ = A_θθ + b_θ, A_θ = E_θ[φ_x′(γφ_y − φ_x)], b_θ = E_θ[φ_x′ r(x, a, y)], expectations under the θ-dependent invariant measure.
- Appendix Lemma A.3: there is c > 0 independent of C with v′A_θv ≤ −c‖v‖₂² for all θ, v. Proof: v′A_θv ≤ −(1 − γ)v′Σ_{π_θ}v, "taking c as 1 − γ times the minimum of this eigenvalue over the set" of policies with π ≥ ε/|A|.
- Lemma A.2: ‖A_{θ₁} − A_{θ₂}‖₂ ≤ c_A‖θ₁ − θ₂‖₂, ‖b_{θ₁} − b_{θ₂}‖₂ ≤ c_b‖θ₁ − θ₂‖₂, "c_A, c_b > 0, proportional to C" (via Lemma A.1, Lipschitz invariant distribution, Seneta 1993 condition number).
- Theorem A.4: A_θθ + b_θ = 0 has a solution with ‖θ*‖₂ ≤ ρ, ρ independent of C (Brouwer; cf. de Farias & Van Roy 2000, Thm 5.1).
- Then d/dt‖θ − θ*‖₂² ≤ −2(c − λ)‖θ − θ*‖₂² with λ = c_Aρ + c_b; "for C sufficiently small, c − λ > 0". So **the threshold C_0 is where (c_Aρ + c_b) = c**, with c = (1 − γ)·min eigenvalue of Σ_π over the ε-soft set.

## Results and conditions

- Authors' remark on Theorem 2: "This result is similar to the result in (Perkins & Precup 2003 [NIPS 2002]), although the algorithms are not exactly similar: we consider a continuing task, while the algorithm featured in (Perkins & Precup) is implemented in an episodic fashion. Furthermore, in our case, convergence was established using an ODE argument, instead of the contraction argument … both methods of proof are, in its essence, equivalent and the results in both papers concordant."
- Decaying exploration breaks it (verbatim): "as the exploration decays to zero, the learning policy approaches the greedy policy w.r.t. θ which is, in general, discontinuous. Therefore, there is little hope that the smoothness condition in Theorem 2 … can be met as the exploration approaches zero. Moreover, as ε approaches zero, the uniform lower bound on the learning policies used in Appendix A is lost." They note that decaying exploration could be cast as a two-timescale algorithm, citing Borkar 1997.
- On Gordon's counter-example (verbatim): "the divergence example in (Gordon 1996) is due to the fact that the learning policy fails to verify the Lipschitz continuity condition stated in Theorem 2".
- All conditions are "only sufficient". No error bound is proved. The authors "expect the error bounds in (Tsitsiklis & Van Roy) to carry with little changes", and no eligibility traces are used ("it is just expectable that the methods … can easily be adapted").

## Relevance to the internal-state design

- **The Lipschitz-softmax condition, in a second independent form.** Theorem 2 is the on-line counterpart of Perkins & Precup: the policy reads the *current* weights at every step, is ε/|A|-soft, and is C-Lipschitz in θ. SARSA with linear FA then converges w.p.1 if C < C_0. The paper names "a mixture of uniform exploration … and a softmax policy" as the example, which is the project's clipped softmax.
- **Where the design sits between the two papers.** Perkins & Precup update the policy only after evaluation has converged; Melo et al. update it every step. The nightly freeze is in between: the policy changes once per day while TD runs online. Neither theorem covers it as stated. A two-timescale argument (Borkar; see `borkar-two-timescale-sa.md`, `konda-tsitsiklis-2004-two-timescale-rate.md`) or Perkins & Precup's contraction with an evaluation-error term (see `perkins-precup-2002-convergent-api.md`) would be needed to close the gap.
- **The threshold scales with 1 − γ.** In this proof, C_0 is where c_Aρ + c_b = c, and c = (1 − γ)·λ_min(Σ_π) (Lemma A.3). With γ = 1 − 1/6000, c is 1/6000 of the min-eigenvalue. So the allowed policy sensitivity C (∝ 1/τ_V for a softmax) is correspondingly small under this sufficient condition (my reading of the proof's constants; the paper gives no number). That points to a high temperature τ_V, or to treating 1/τ_V as an empirical knob, as Perkins & Precup suggest.
- **Theorem 1 (off-policy Q-learning) is a warning, not a tool.** At γ ≈ 1, condition (7) essentially never holds. This supports keeping the design on-policy (TD evaluates the policy that generated the data that day).
- Mismatches: Theorem 2 needs finite X (the design's internal state is continuous); the method is TD(0) SARSA on Q (the design uses TD(λ = 0.99) on V); step sizes must decay.

## Sources

- arXiv abstract page (read): https://arxiv.org/abs/2611.10981
- arXiv LaTeX source (read in full): https://arxiv.org/e-print/2611.10981
- arXiv PDF: https://arxiv.org/pdf/2611.10981
- ICML 2008 PDF (not reachable from this session; not read): https://icml.cc/imls/conferences/2008/papers/652.pdf
