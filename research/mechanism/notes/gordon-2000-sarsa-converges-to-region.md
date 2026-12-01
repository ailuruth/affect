# Gordon 2000: "Reinforcement Learning with Function Approximation Converges to a Region" (read in the original, 2026-12-01)

- Geoffrey J. Gordon. "Reinforcement Learning with Function Approximation Converges to a Region." Advances in Neural Information Processing Systems 13 (NIPS 2000), pp. 1040–1046 (pages as given in reference [8] of Perkins & Precup 2002). PDF: https://proceedings.neurips.cc/paper_files/paper/2000/file/04df4d434d481c5bb723be1b6df1ee65-Paper.pdf. Read in full (7 pages). Lemma 1's displays are missing from the text layer, so I read them from a rendered page image.
- The "chattering" example itself is in Gordon, "Chattering in SARSA(λ)", CMU Learning Lab internal report, 1996 (ref. [4]). NOT READ: the CMU host is blocked here. Gordon 2000 only reports its conclusion.

## What it is / claims (exact)

**Abstract (verbatim):** "there are counterexamples showing that the adjustable weights in some algorithms may oscillate within a region rather than converging to a point. This paper shows that, for two popular algorithms, such oscillation is the worst that can happen: the weights cannot diverge, but instead must converge to a bounded region. The algorithms are SARSA(0) and V(0)".

**Background (§1, verbatim):** "Q-learning with linear function approximators can diverge, even when the states are updated according to a fixed update policy [3]; and SARSA(0) can oscillate between multiple policies with different value functions [4]." SARSA(0) "is stable in the sense that there exist bounded regions which with probability 1 it eventually enters and never leaves, but for some Markov decision processes it may not converge to a single point. The proofs extend easily to SARSA(λ) for λ > 0." (This last sentence is a claim; the proof is given for λ = 0 only.)

**Setting (§2).** Finite S and A, terminal state T, γ = 1 fixed ("our results carry through to γ < 1"), all policies proper, all states reachable. Q is "a full-rank linear function of some parameters w". Update for Q(s, a) ← V: w_new = w_old + α(V − Q(s, a)) ∂Q(s, a)/∂w, with SARSA target V = r + Q(s′, a′). Step sizes "fixed before the start of learning and satisfies Σ_t α_t = ∞ and Σ_t α_t² < ∞", α constant within a trajectory.

**Trajectory-based (footnote 1, verbatim):** "the exploration policy may not change within a single episode of learning. The policy may change between episodes, and the value function may change within a single episode." The policy at the start of each trajectory is ε-greedy for the current Q. "(The use of ε-greedy policies is not essential. We just need to be able to find a region that contains all of the approximate value functions for every policy considered, and a bound on the convergence rate of TD(0).)"

Why within-trajectory updates are harmless (§2): updates within one trajectory are O(α), so they change later updates by O(α²), negligible as α → 0. "(If we were to change policies during the trajectory, this argument would no longer hold, since small changes in Q or V can cause large changes in the policy.)"

**Theorem 1 (verbatim):** "For any Markov decision process M satisfying our assumptions, there is a bounded region R such that the SARSA(0) algorithm, when acting on M, produces a series of weight vectors which with probability 1 converges to R. Similarly, there is another bounded region R′ such that the V(0) algorithm acting on M produces a series of weight vectors converging with probability 1 to R′."

**Lemma 2 (verbatim):** "The update made by SARSA(0) or V(0) during a single trajectory can be written in the form w_new = w_old − α(A_π w_old − r_π + ε) where the constant matrix A_π and constant vector r_π depend on the currently greedy policy π, α is the current learning rate, and E(ε) = 0. Furthermore, A_π is positive definite, and there is a constant K such that Var(ε) ≤ K(1 + ‖w‖²)." With A_π = Xᵀ D_π (I − T_π) X, r_π = Xᵀ D_π r, d_π = (I − T_πᵀ)^{−1} s the expected visit counts (Sutton 1988's expected TD(0) update).

**Lemma 1 (Polyak & Tsypkin 1973, Corollary 1; verbatim from the page image):** "Let J be a differentiable function, bounded below by J*, and let ∇J be Lipschitz continuous. Suppose the sequence w_t satisfies w_{t+1} = w_t − α_t s_t for random vectors s_t independent of w_{t+1}, w_{t+2}, …. Suppose −s_t is a descent direction for J in the sense that E(s_t|w_t)ᵀ∇J(w_t) > δ(ε) > 0 whenever J(w_t) > J* + ε. Suppose also that E(‖s_t‖²|w_t) ≤ K₁J(w_t) + K₂E(s_t|w_t)ᵀ∇J(w_t) + K₃ and finally that the constants α_t satisfy α_t > 0, Σ_t α_t = ∞, Σ_t α_t² < ∞. Then J(w_t) → J* with probability 1."

**Proof idea (§3, verbatim pieces):** "on any given trajectory they always follow the TD(0) update rule for some policy. The TD(0) update is, under general conditions, a 2-norm contraction … what causes SARSA(0) and V(0) not to converge to a point is just that they consider different policies (and so take steps towards different fixed points) during different trajectories. Crucially, under general conditions, all of these fixed points are within some bounded region." With w_π = A_π^{−1} r_π and ρ the smallest eigenvalue of A_π, the potential H(w) = max(0, ‖w − u‖ − C)² has −s_t as a descent direction once C is large, because ∇H(w_t)ᵀE(s_t|w_t) ≥ d(w_t)(ρ‖w_t − w_π‖² − ‖w_π − u‖‖A‖‖w_t − w_π‖). "since there are finitely many policies that SARSA(0) or V(0) can consider, we can pick any u and then choose a C large enough that the above argument holds for all policies simultaneously."

## Results and conditions

- What converges: the **weight vector converges w.p.1 to a bounded set** (a ball of radius C around an arbitrary u). Neither the weights nor the policy are shown to converge to a point. The policy can keep switching ("chattering").
- Gordon on usefulness (§1, verbatim): "the bound given here is not of much use as a practical guarantee: it is loose enough that it provides little reason to believe that SARSA(0) and V(0) produce useful approximations".
- Needed: episodic task with all policies proper (or γ < 1); the policy fixed within a trajectory; decaying step sizes; full-rank linear features; every state-action visited with positive probability under every policy considered (ε-greedy gives this); a finite set of policies, or more generally a bounded region containing every policy's TD fixed point.
- No Lipschitz or continuity condition on the policy is needed for boundedness. Continuity is what later work (Perkins & Precup 2002; Melo et al.) adds to get convergence to a point.

## Relevance to the internal-state design

- **Gordon's "trajectory-based" scheme matches the nightly freeze.** The policy is fixed within a trajectory and changes only between trajectories, while the value keeps learning online within each trajectory. Read a day as the trajectory. Within a day, TD follows "the TD(0) update rule for some policy", which is the on-policy case of Tsitsiklis & Van Roy.
- **What it guarantees for the design, at best:** non-divergence. The TD weights end up in a bounded region even if the daily policy changes discontinuously. It does not guarantee that days settle on one policy. With a hard argmax or ε-greedy reading of V, day-to-day chattering is a known possibility.
- **Fit to the clipped softmax.** The design does not have finitely many policies (a softmax is continuous in V). Gordon's own parenthetical says this is not essential: what is needed is a bounded region containing every considered policy's fixed point, plus a uniform TD rate. A clip floor (π ≥ ε) gives a compact policy set. Perkins & Precup 2002 Lemma 4 shows the TD fixed points are bounded on such a set, so Gordon's argument should carry over. That extension is my reading; Gordon does not prove it for softmax.
- **Mismatches to state when citing:** episodic with γ = 1 (he asserts it carries to γ < 1 and continuing tasks via the standard episodic transformation, without proof); λ = 0 (λ > 0 asserted, not proved; the project uses λ = 0.99); decaying α_t (a constant TD step size in the design would need a different argument); the policy is ε-greedy on Q, not a softmax on a state value.

## Sources

- PDF (read): https://proceedings.neurips.cc/paper_files/paper/2000/file/04df4d434d481c5bb723be1b6df1ee65-Paper.pdf
- Abstract page: https://proceedings.neurips.cc/paper/2000/hash/04df4d434d481c5bb723be1b6df1ee65-Abstract.html
