# Borkar 2024: "Stochastic Approximation with Two Time Scales: The General Case" (read in the original, 2026-12-01), with Borkar 1997 "Stochastic approximation with two time scales" (NOT READ: Elsevier paywall, the IISc eprint is restricted; its theorem is taken only from Borkar's own restatement in the 2024 paper)

- V. S. Borkar. "Stochastic Approximation with Two Time Scales: The General Case." arXiv:2412.19872v1 [math.PR], 27 Dec 2024; submitted to Operations Research Letters. https://arxiv.org/abs/2412.19872. 6 pages, read in full from the PDF via text extraction.
- V. S. Borkar. "Stochastic approximation with two time scales." Systems & Control Letters 29(5):291–294, 1997. doi:10.1016/S0167-6911(97)90015-3. Not read. The 2024 paper's Section 1 restates its result and cites "[6], also section 8.1 of [8]", where [8] is Borkar's book *Stochastic Approximation: A Dynamical Systems Viewpoint* (2nd ed., 2022/24), also not read.

## What it is / claims (exact)

**The iteration (Section 1, exact):**
x(n+1) = x(n) + a(n)[h(x(n), y(n)) + M(n+1)],
y(n+1) = y(n) + b(n)[g(x(n), y(n)) + M′(n+1)].

**Assumptions as stated (exact):**
1. "for d, s ≥ 1, h : R^d × R^s → R^d, g : R^d × R^s → R^s are Lipschitz".
2. {M(n)}, {M′(n)} "are martingale difference sequences with respect to the increasing σ-fields F_n := σ(x(0), y(0), M(m), M′(m), m ≤ n), satisfying E[‖M(n+1)‖² + ‖M′(n+1)‖² | F_n] ≤ K(1 + ‖x(n)‖² + ‖y(n)‖²)" (eq. 1).
3. "a(n), b(n) ∈ (0, ∞) are step size sequences satisfying the Robbins-Monro conditions Σ_n a(n) = Σ_n b(n) = ∞; Σ_n (a(n)² + b(n)²) < ∞, and the additional requirement b(n) = o(a(n))."
4. Stability: "We shall assume that these iterates are stable, i.e., sup_n (‖x(n)‖ + ‖y(n)‖) < ∞, a.s. (2). This usually needs to be established separately" (citing Lakshminarayanan & Bhatnagar 2017; see deb-bhatnagar-2025-multi-timescale-sa.md for verifiable conditions).

**The 1997 theorem as restated (exact):** "x(·) sees y(·) as quasi-static ... Suppose the ODE ẋ(t) = h(x(t), y) has a unique asymptotically stable equilibrium λ(y) for a Lipschitz λ(·). Being on a slower time scale, y(·) in turn sees x(·) as quasi-equilibrated, i.e., x(t) ≈ λ(y(t)). Hence ẏ(t) ≈ g(λ(y(t)), y(t)). Suppose the ODE ẏ(t) = g(λ(y(t)), y(t)) has a unique globally asymptotically stable equilibrium y*. Then one expects (x(n), y(n)) → (λ(y*), y*) a.s., which is indeed the case ([6], section 8.1 of [8])." It adds: "In applications, the faster iterates often emulate a subroutine of the algorithm on a slower time scale, albeit concurrently updated."

**The general case (Section 2, exact):** Markov noise Z(n) on a finite set enters both drifts:
x(n+1) = x(n) + a(n)[h(x(n), y(n), Z(n)) + M(n+1)], y(n+1) = y(n) + b(n)[g(x(n), y(n), Z(n)) + M′(n+1)],
with P(Z(n+1) ∈ A | F_n) = p_{x(n),y(n)}(A | Z(n)). The kernel is Lipschitz in (x, y) and "irreducible ∀ x, y", with unique stationary law π_{x,y}, which is then also Lipschitz.

- **Lemma 2.1:** almost surely, the interpolated fast iterate tracks the ODE ẋ = Σ_z h(x, y, z) π_{x,y}(z) with y frozen at y(n), uniformly on windows [t(n), t(n)+T].
- **Theorem 3.1 (fast scale):** "Almost surely, µ*_t is of the form µ*_t(dx, z) = η*(dx) π_{x,y}(z) where η(·) belongs to the compact convex set I* of invariant distributions of the ODE ẋ*(t) = h*(x*(t), y*) := Σ_z h(x*(t), y*, z) π_{x*(t),y*}(z)" (eq. 5). Here µ is the empirical occupation measure of the fast iterates.
- **Lemma 4.2:** the set J_y of invariant probability measures of (5) is "nonempty compact and convex for each fixed y", and y ↦ J_y is upper semicontinuous.
- **Theorem 4.3 (slow scale):** with the differential inclusion ẏ(t) ∈ H(y(t)), where H(y) := { ∫ Σ_z π_{x,y}(z) g(x, y, z) η(dx) : η ∈ J_y }, "Almost surely, as t → ∞, every limit point of ȳ(t + ·) ... is a trajectory in an internally chain transitive invariant set of (11)."
- Open problem, Section 5: there is no selection principle for which invariant measure the fast scale settles into. A Freidlin–Wentzell style selection "seems too ambitious here", because the noise acts on the same time scale as the drift.

## Results and conditions

| Result | Needs | Gives |
|---|---|---|
| 1997 (restated) | Lipschitz h, g; martingale noise with eq. 1; Robbins–Monro on both a(n) and b(n); b(n) = o(a(n)); a.s. boundedness; unique asymptotically stable λ(y), λ Lipschitz; unique GAS y* of ẏ = g(λ(y), y) | (x(n), y(n)) → (λ(y*), y*) a.s. |
| 2024 Thm 3.1 / 4.3 | the same, plus finite-state Markov noise with a kernel that depends on (x, y), is Lipschitz and irreducible; no uniqueness of equilibria | Fast: an invariant measure of the y-frozen averaged ODE. Slow: an internally chain transitive invariant set of the inclusion ẏ ∈ H(y) |

## Relevance to the internal-state design

- **This is the theorem that says what learning by living converges to**, provided the design is cast in its form:
  - x = the fast, online-learned quantities (within-conversation adaptation of the partner model and of appraisal weights, updated from words, face, voice and the agent's own acts) with step a(n).
  - y = the slow, consolidated parameters with step b(n) = o(a(n)).
  - Z(n) = the conversational situation. It is a Markov chain whose kernel p_{x,y} depends on the agent's current parameters, because the agent's acts change what the partner does next. The 2024 setting is exactly this controlled-Markov-noise case.
  - The limit is then: consolidated parameters → y*, the unique zero of the slow drift g averaged over the stationary conversation distribution π_{λ(y),y} with the fast learner at its equilibrium λ(y). Online parameters → λ(y*).
  - Plainly: the agent converges to the self-consistent fixed point where (i) the online learner has equilibrated to the consolidated model, (ii) the partner's behaviour is the stationary response to the agent's own policy, and (iii) the slow learning signal averages to zero under (i) and (ii).
- **What must be proven separately for the design:**
  - Lipschitz drifts, which rules out hard resets such as continual backprop's unit reinitialisation unless they are modelled as noise or small perturbations (see Deb et al. Theorem 4).
  - Bounded iterates, for example through Deb et al.'s scaled-ODE conditions or by projection.
  - Uniqueness and global asymptotic stability of the fast equilibrium for each frozen y.
  - Global asymptotic stability of the reduced slow ODE.
  - Irreducibility of the conversation chain for every parameter value.
- **Where nightly replay fits:**
  - The theorem is stated for concurrent updates every step. Nightly consolidation is a batched slow update: y changes only between days, by b × (sum of replayed gradients). Treating a day as a block, with b(n) indexing days, keeps the two-timescale form. The block-averaging error is an extra perturbation term (Deb et al. Theorem 4 allows ε_n → 0).
  - Replay that reweights experience, such as salience-prioritised replay, changes the measure the slow drift is averaged against. y* is then the zero of the *replay-weighted* drift, not of the lived distribution. That is a design choice the derivation makes explicit.
- **Where the theory does not reach:**
  - Robbins–Monro steps (Σ b² < ∞) make the slow learner freeze. A partner who changes over months is a non-stationary target, so a frozen y* is not the goal. Constant-step tracking results (Benveniste et al., Borkar's book chapter on constant step sizes) are not read here.
  - Without a unique fast equilibrium (multiple attractors, as in affect models with bistability), only the weaker Theorem 4.3 holds: the slow parameters wander within an internally chain transitive set of a differential inclusion. There is no point convergence and no selection principle.
  - Nothing here addresses loss of plasticity in deep networks (Dohare 2024); see dohare-2024-loss-of-plasticity.md.

## Sources
- arXiv:2412.19872v1 PDF, read in full via pdftotext, 2026-12-01.
- Not read: Borkar 1997 (doi 10.1016/S0167-6911(97)90015-3) and Borkar's book (2nd ed.).
