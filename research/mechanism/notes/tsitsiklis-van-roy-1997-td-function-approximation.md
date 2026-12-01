# Tsitsiklis & Van Roy 1996 (NIPS 9): "Analysis of Temporal-Diffference Learning with Function Approximation" (read in the original, 2026-12-01), with Tsitsiklis & Van Roy 1997 "An analysis of temporal-difference learning with function approximation" (NOT READ: the journal copies on mit.edu, stanford.edu, dspace.mit.edu and ieeexplore.ieee.org are blocked by this session's network policy; nothing below is taken from the journal version)

- J. N. Tsitsiklis and B. Van Roy. "Analysis of Temporal-Diffference Learning with Function Approximation" (the misspelling "Diffference" is in the printed running head and proceedings title). Advances in Neural Information Processing Systems 9 (NIPS 1996), pp. 1075–1081. PDF: https://proceedings.neurips.cc/paper_files/paper/1996/file/e00406144c1e7e35240afed70f34166a-Paper.pdf. Read in full (7 pages). The text layer is a poor OCR, so every equation below was checked against page images rendered from the PDF.
- J. N. Tsitsiklis and B. Van Roy. "An analysis of temporal-difference learning with function approximation." IEEE Transactions on Automatic Control 42(5):674–690, May 1997. (Volume, issue and pages are as listed in reference [17] of Perkins & Precup 2002, which I read; the NIPS paper cites it as "to appear in the IEEE Transactions on Automatic Control".) Author copy at https://www.mit.edu/~jnt/Papers/J063-97-bvr-td.pdf. NOT READ (host blocked). The NIPS paper says the journal version holds the formal proof, general (continuous, unbounded) state spaces, and the two counter-examples. **A citation of the journal's exact assumptions needs someone to read it; the NIPS statement below is the authors' own short statement of the same theorem for finite state spaces.**

## What it is / claims (exact)

**Setting (§2).** "an aperiodic irreducible Markov chain with a state space S = {1, …, n}, a transition probability matrix P … transition costs g(i, j) … and a discount factor α ∈ (0, 1)." (The paper's discount factor is **α**; its step size is **γ_t**. Do not confuse them with the project's γ.) Cost-to-go J*(i) = E[Σ_{t=0}^∞ α^t g(i_t, i_{t+1}) | i_0 = i]. Approximation J̃(i, r) = (Φr)(i), Φ an n × K matrix whose i-th row is φ(i)′.

**Algorithm (§2, exact):**
- temporal difference d_t = g(i_t, i_{t+1}) + α J̃(i_{t+1}, r_t) − J̃(i_t, r_t);
- eligibility z_t = Σ_{k=0}^{t} (αλ)^{t−k} φ(i_k), i.e. z_{t+1} = αλ z_t + φ(i_{t+1}), z_{−1} = 0;
- update r_{t+1} = r_t + γ_t d_t z_t, λ ∈ [0, 1].
- States i_t are "a single endless trajectory" of the chain (abstract: "on-line updating … during a single endless trajectory").

**Definitions (§3, exact).** π(i) steady-state probabilities, assumed > 0; D = diag(π(1), …, π(n));
‖J‖_D = sqrt(Σ_{i∈S} π(i) J²(i));
ΠJ = argmin_{J̄ = Φr} ‖J − J̄‖_D, and "It is easy to show that Π = Φ(Φ′DΦ)^{−1}Φ′D."
(T^{(λ)}J)(i) = (1 − λ) Σ_{m=0}^∞ λ^m E[ Σ_{t=0}^{m} α^t g(i_t, i_{t+1}) + α^{m+1} J(i_{m+1}) | i_0 = i ], for λ ∈ [0, 1); T^{(1)}J = J*.
"T^{(λ)} is a contraction of the norm ‖·‖_D. It follows from this fact that the composition ΠT^{(λ)} is also a contraction with respect to the same norm, and has a fixed point of the form Φr* for some parameter vector r*."

**Mean dynamics (§3, exact).** With X_t = (i_t, i_{t+1}, z_t) and s(r, X) = (g(i, j) + αJ̃(j, r) − J̃(i, r))z, TD(λ) is r_{t+1} = r_t + γ_t s(r_t, X_t), and
E_0[s(r, X_t)] = Φ′D(T^{(λ)}(Φr) − Φr),
(r − r*)′E_0[s(r, X_t)] ≤ ‖Φr − Φr*‖_D · ‖ΠT^{(λ)}(Φr) − Φr*‖_D − ‖Φr* − Φr‖²_D ≤ (α − 1)‖Φr − Φr*‖²_D.
Convergence of the stochastic algorithm is then deduced from "a theorem from (Benveniste, et al., 1990)".

**Theorem 1 (§4, verbatim).**
"Let the following conditions hold:
(a) The Markov chain i_t has a unique invariant distribution π that satisfies π′P = π′, with π(i) > 0 for all i.
(b) The matrix Φ has full column rank; that is, the "basis functions" {φ_k | k = 1, …, K} are linearly independent.
(c) The step sizes γ_t are positive, nonincreasing, and predetermined. Furthermore, they satisfy Σ_{t=0}^∞ γ_t = ∞, and Σ_{t=0}^∞ γ_t² < ∞.
We then have:
(a) For any λ ∈ [0, 1], the TD(λ) algorithm, as defined in Section 2, converges with probability 1.
(b) The limit of convergence r* is the unique solution of the equation ΠT^{(λ)}(Φr*) = Φr*.
(c) Furthermore, r* satisfies
  ‖Φr* − J*‖_D ≤ (1 − λα)/(1 − α) · ‖ΠJ* − J*‖_D."

**So the form asked about is correct**, with the paper's α in place of the project's γ: ‖Φθ* − V‖_D ≤ (1 − λγ)/(1 − γ) · ‖ΠV − V‖_D, D = diag of the **stationary distribution of the chain being evaluated**, no square root on the factor. The authors' gloss: "if there exists a vector r such that Φr = J*, then this vector will be the limit of convergence of TD(λ), for any λ ∈ [0, 1]. … This latter distance is amplified by a factor of (1 − λα)/(1 − α), which becomes larger as λ becomes smaller." The Acknowledgments thank Sutton "for pointing out a simplification in the expression for the error bound of Theorem 1".

## Results and conditions

- **On-line, on-trajectory sampling is required.** §5: "q-sampled TD(0)" (states drawn i.i.d. from q, successor from P) converges when q = π, but "for any sampling distribution q(·) that is different from π(·) there exists a Markov chain with steady-state probabilities π(·) and a linearly parameterized function approximator for which q-sampled TD(0) diverges." Similar counter-example: Baird (1995).
- **Linear parameterisation is required.** A second counter-example: a smooth ("infinitely differentiable") nonlinear approximator for which TD(0) with gradient eligibility diverges ("somewhat contrived").
- Step sizes must decay (Σγ_t = ∞, Σγ_t² < ∞, nonincreasing, predetermined). A constant step size is not covered by this theorem.
- The chain must be a single fixed chain: P (hence the policy, if the chain comes from an MDP) is fixed throughout. Nothing in the paper covers a P that changes.
- Finite state space in the NIPS statement; general state spaces are deferred to the journal version (not read).
- The NIPS paper gives no rate of convergence. §6: "A full understanding of how λ influences the rate of convergence is yet to be found."
- §6: "the margins allowed by the error bounds are inversely proportional to λ" (their words; the factor actually shrinks as λ → 1), "it strongly suggests that higher values of λ are likely to produce more accurate approximations."

## Relevance to the internal-state design

- **Within one day the design meets the theorem's structure.** The policy reads a value frozen overnight, so during day k the behaviour is a fixed stationary policy π_k, the internal-state process is (assumed) a single Markov chain P_k, and TD(λ) updates along its trajectory are exactly the on-line, on-trajectory case the theorem covers. The divergence result for q ≠ π shows why this matters: any replay, resampling or reweighting of transitions that departs from the day's own trajectory distribution leaves the theorem.
- **What the theorem does not give within a day:** (i) convergence needs Σγ_t² < ∞ with an endless trajectory; one day is finite, and if TD uses a constant step size the iterate only hovers near Φr*_k. Each day is therefore *partial* evaluation of π_k, warm-started from yesterday's weights, not the exact fixed point. (ii) The limit and the bound are in ‖·‖_{D_k}, the stationary distribution of π_k, so the norm changes from day to day. (iii) Condition (a) needs a unique invariant distribution with full support under each π_k; a clipped softmax policy (all actions above the clip floor) is the natural way to keep this. (iv) Condition (b) linear independence must hold in L²(D_k) for every π_k reached.
- **Size of the bound at the project's settings** (my arithmetic, not in the paper). With γ = 1 − 1/6000, λ = 0.99: (1 − λγ)/(1 − γ) = (0.01 + 0.99/6000) · 6000 = 60 + 0.99 = **60.99**. So the TD(0.99) fixed point is guaranteed only within ≈61× the best-in-class D-norm error (λ = 1 gives 1×; λ = 0 gives 6000×). The bound is loose; it is a worst case, not an estimate.
- The contraction modulus of ΠT^{(λ)} that is standard in later literature, γ(1 − λ)/(1 − γλ), is not stated in the NIPS text (the NIPS proof only uses "≤ α"). At the project's values it would be ≈ 0.9836 (my arithmetic); do not cite it to this paper without reading the journal version.
- For the nightly composition across days (policy changes between days) see Gordon 2000, Perkins & Precup 2002 and Melo et al. in this folder; this paper alone justifies only "each day is on-policy evaluation of a fixed policy".

## Sources

- NIPS 1996 PDF (read): https://proceedings.neurips.cc/paper_files/paper/1996/file/e00406144c1e7e35240afed70f34166a-Paper.pdf
- Abstract page: https://papers.neurips.cc/paper_files/paper/1996/hash/e00406144c1e7e35240afed70f34166a-Abstract.html
- Journal author copy (not reachable from this session): https://www.mit.edu/~jnt/Papers/J063-97-bvr-td.pdf
- IEEE Xplore record (not reachable): https://ieeexplore.ieee.org/document/580874
