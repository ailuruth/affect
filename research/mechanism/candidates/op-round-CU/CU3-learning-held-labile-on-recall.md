# CU3: Learning held labile on recall. Every learned block is filtered under a latent that may jump. A block changes only when a site that weighs it runs (a reactivation). At each reactivation the block is held as two branches: the held branch (no jump since it settled) and the fresh branch (the most probable recent jump). The tick's own evidence weighs the two before anything is collapsed. Jump mass accrues with the block's own age, measured in its information, under a learned power-law hazard, and optionally with elapsed time. So a block is exactly unchanged between reactivations; a confirming recall restores it at full strength; a contradicting recall opens it; and a settled convention, a lossless direction of the coupled learners, drifts only logarithmically in its recalls and can be revised after a number of recalls that grows only with the log of its age. The join's time relaxation is this step with the evidence ignored before the collapse. It replaces that clause: 2 write rules, 2 kinds of state, no new exception. Nothing named.

Designer CU3, round CU (widening; full pace), 2026-12-14. Slot (00-brief.md, CU3 row): *new field: memory reconsolidation and continuous-attractor networks (Nader, Schafe and LeDoux 2000; Lee 2009; Amit; Burak and Fiete; Seung). What lasts: conventions and memories that are kept, made labile on recall and restabilised, so that they neither lock in early nor drift without bound; lossless directions given a principled lifetime; neutral on the prior pull, `mourn.drains` and `own.time`.*

**Read.** Round CU's 00-brief.md (binding); problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md (IS-9 and the carried constraints); constraints.md §1–3 with the 2026-12-01 annotations (K5 withdrawn; K9–K13 kept); report.md (the summary after round CT, the open-questions list, Report 96). Round CT: CT1 §§0–3, 10 (the host: (PX), the one-sided relaxation, the store's write times, ε_N lumping); CT5 §4 in full (two eras, Prop. L, the prior pull's effect); critic-CCT1.md §7.3 (CT5 S1: lossless conventions diffuse as Tε posterior variances) and its CU slots; critic-CCT2.md CT5-S1 (neutral drift, tracking theory) and its CU slots; critic-CCT3.md m2 on CT5 (carried statistics have their own clocks) and its CU slots.

**Checks run.** /tmp/claude-0/cu3/chk.py checks equations only: the Laplace evidence (EV) against a Monte Carlo of the same integral (−0.6402 vs −0.6405); E_stay[BF] = 1 analytically (1.0000000000000009); the step is the identity at A = 0; and the collapsed information stays at or above the fresh branch's information. No behaviour was simulated.

---

## 0. The operation in one paragraph

The join learns every block b by one implicit step (PX) at the pre-tick information. Between ticks it relaxes the block's information toward its floor at a fixed rate ε_b. CT5 showed this gives two eras: lock-in while gains fall, then a floor era in which a lossless convention wanders by about √(Tε) posterior widths. CCT1 and CCT2 showed that the floor era has no bound. The relaxation is what reconsolidation research says a memory does *not* do. A memory that is not reactivated is not disturbed (Nader, Schafe and LeDoux 2000). A reactivated memory becomes labile only when the reactivation carries a prediction error (Pedreira, Pérez-Cuesta and Maldonado 2004; Sevenster, Beckers and Kindt 2013; Exton-McGuinness, Lee and Reichelt 2015). It is then restabilised with its update (Lee 2009, "maintaining memory relevance"). Older and stronger memories resist (Suzuki et al. 2004; Milekic and Alberini 2002).

These four facts follow exactly from one Bayesian statement. Suppose a block's true value is a latent that changes by **jumps** rather than by diffusion. Then the posterior between reactivations is a mixture of "no jump yet" and "jumped", whose mixing mass grows but whose components do not move. At a reactivation the tick's evidence resolves the mixture before anything is collapsed. CU3's operation is this filter: a switching Gaussian filter one level up, on the blocks, with the same predict–condition–collapse form the join already applies to configurations in the fast layer. It carries two run lengths, as Adams and MacKay's (2007) change-point filter truncated to its best two: the held branch and the most probable recent jump. Jump mass flows with the block's age in information under a learned Lomax (power-law) hazard. The join's time relaxation is the special case that collapses the mixture *before* looking at the evidence.

---

## 1. Objects and shapes

For each learned block b of the join (CT1 §1.3, "blocks"):

| Symbol | Shape | What | Status |
|---|---|---|---|
| θ_b | ℝ^{d_b} | natural parameter (the join's) | exists |
| P_b | S^{d_b}_{++} | held information, Ī_b in CT1 | exists |
| K_b | S^{d_b}_{++} | floor information 𝒦_b⁻¹, the join's relaxation target | exists |
| u_{b,t}, A_{b,t} | ℝ^{d_b}, S^{d_b}_+ | the tick's weighted score message Σ_s G_s(μ_t)∇ℓ_s and weighted curvature Σ_s G_s(μ_t)F̂_s, over the sites 𝒯_b at the join's receptor weights | exist (the inputs of (PX)) |
| (θ^h_b, P^h_b), (θ^f_b, P^f_b) | two Gaussians in θ-coordinates | held branch and fresh branch | **a binary index root on the block** (§5) |
| w_b ∈ [0, 1] | scalar | weight of the fresh branch | part of that index root |
| t^f_b, t^r_b | two times | birth of the fresh branch; last reactivation | already in the store as write times of the block's site messages (CT1 §2.10: "messages stored with write times, exact downdates") |
| α_b ≥ 0 | scalar per class of blocks | hazard exponent per unit of age | **learned** (type-II site) |
| q_b ≥ 0 | scalar per class | hazard per unit of elapsed time | **learned** (type-II site); its clock is the `own.time` row |
| c_b | ℝ^{d_b} | centre of a jump | **structural slot**: the held mean at the reference; the prior pull's row (§7) |

**Age.** The block's age is a function of what it already holds, with no counter added:

  τ_b := max{0, d_b⁻¹ tr(K_b⁻¹P^h_b) − 1}.   (AGE)

This is the held information above the floor, in floor units per dimension. A confirming reactivation raises it by δτ_{b,t} := d_b⁻¹ tr(K_b⁻¹A_{b,t}). A jump that is taken resets it to about 0.

**The hazard (Lomax survival in age, exponential in elapsed time).**

  S_b(τ) = (1 + τ)^{−α_b},  π_{b,t} = 1 − [S_b(τ_b + δτ_{b,t})/S_b(τ_b)]·exp(−q_bΔ_{b,t}),  Δ_{b,t} = t − t^r_b.   (HAZ)

π is the prior probability that the held value jumped between the last reactivation and this one. At α_b = q_b = 0 it is zero. Elapsed time enters only through q_b, and only at the next reactivation (§2, R0).

---

## 2. The operation: the reconsolidation step ℛ

For each block b at each tick, after the join has formed (u_{b,t}, A_{b,t}) and before its projection:

**(R0) Inert without reactivation.** If A_{b,t} = 0, then ℛ is the identity: θ, P, w and both branches stay exactly as they are. (Applying the elapsed-time mass later is exact, because a reset centred on the held mean composed with another such reset is one reset. Survival factors multiply.)

**(R1) Jump flow.** Move mass π_{b,t} from the held branch into the fresh branch. A jump from the held branch is the Gaussian N(c_b, K_b⁻¹), which keeps the content and releases the confidence. It is merged into the fresh branch by the join's moment-conserving collapse Π_𝒬:

  w ← w + π(1 − w),  (θ^f, P^f) ← Π_𝒬[ (w_old/w)·N(θ^f, (P^f)⁻¹) + (π(1 − w_old)/w)·N(c, K⁻¹) ].   (FLOW)

If no fresh branch exists (w_old = 0), it is born here: (θ^f, P^f) = (c, K), t^f = t.

**(R2) Condition both branches by the join's own step.** Each branch takes (PX) at its own prior information:

  θ^i⁺ = θ^i + (P^i + A)⁻¹u^i,  P^i⁺ = P^i + A,  i ∈ {h, f},   (STEP)

where u^i is the score message at θ^i. Sites whose data predate t^f are not sites of the fresh branch: a stored window older than the fresh branch's birth informs only the held branch (replay included; §4.4).

**(R3) Weigh by the tick's own evidence.** The Laplace evidence of the tick's message under a branch with prior information P is

  log Z(P, u) = ½uᵀ(P + A)⁻¹u − ½ log det(I + P⁻¹A),   (EV)

and the fresh branch's posterior weight is

  w⁺ = w·Z^f / (w·Z^f + (1 − w)·Z^h),  log BF_t = log Z^f − log Z^h.   (W)

(At c = θ^h and w_old = 0, log BF_t = ½uᵀ[(K + A)⁻¹ − (P + A)⁻¹]u − ½ log det[(I + K⁻¹A)(I + P⁻¹A)⁻¹]. This is checked against Monte Carlo, and E_stay[BF] = 1 is checked analytically.)

**(R4) Restabilise.** The three cases below are the join's existing lumping rule (class-2 lumping within ε_N), applied to a two-component block:
- w⁺ ≥ 1 − ε_N: the fresh branch becomes the held branch, and no fresh branch remains (**restabilised on the new value**).
- w⁺ ≤ ε_N, or the fresh branch has lost evidence since its birth (Σ_{t^f ≤ s ≤ t} log BF_s < 0): the fresh branch is dropped (**restabilised on the old value**). The second test is the maximum-likelihood choice of change time behind Page's CUSUM and the Shiryaev–Roberts statistic, written as a run-length pruning. A fresh branch that has lost since its birth is dominated by one born now, which (R1) will create at the next reactivation.
- d_H(branches) < ε_N: lump them.

**(R5) Read.** Every reader of the block (the act's class-2 reads, other sites, the certificate) reads the moments of the two-branch mixture, Π_𝒬 of {(1 − w)·h, w·f}. Only the moments are read; the branches are never read separately.

**The one-line form.**

  ℛ_b: (θ^h, P^h, θ^f, P^f, w) ↦ R4 ∘ W ∘ STEP ∘ FLOW_{π(τ(P^h), A, Δ)} if A ≠ 0; identity if A = 0.   (ℛ)

**Composition over time.** ℛ is applied per block per tick inside rule 1, in place of the join's line "between ticks every block relaxes one-sidedly: J ← (1 − ε_b)J + ε_b𝒦⁻¹" (CT1 §2.6). It composes with itself across reactivations only. Across silence it does nothing, and the elapsed time is booked in Δ at the next reactivation.

**How the parameters change with experience.** α_b and q_b are learned by the join's type-II site on the predictive log score of the tick's messages under the mixture, log[(1 − w⁺_prior)Z^h + w⁺_prior Z^f], where w⁺_prior is the weight after (FLOW). That score is proper, and its gradient in α and q runs through π. They are stepped by (PX) like the join's rates Λ and Route T's ε_κ, which they replace. They are shared per class of blocks with a population prior (borrowed under the join's source clause), because one life sees few real jumps per block.

---

## 3. Why this is the reconsolidation step, read in the original

| Finding (primary source) | Where it sits in ℛ |
|---|---|
| A memory that is not reactivated is not disturbed by a protein-synthesis blocker; a reactivated one is (Nader, Schafe and LeDoux 2000) | (R0): no site, no change; at reactivation the held branch is exposed to (R1)–(R4) |
| Reactivation destabilises only with a mismatch, a prediction error (Pedreira et al. 2004; Sevenster et al. 2013; review Exton-McGuinness et al. 2015) | (W): w⁺ rises only when Z^f > Z^h, i.e. when the message is better explained by a branch with released confidence. A message the held branch predicts lowers w |
| Reconsolidation maintains a memory's relevance: it is an update, not an erasure (Lee 2009) | the jump keeps the content (c = θ^h) and releases only confidence. Restabilisation onto the fresh branch is the old content moved by the new evidence |
| Older and stronger memories resist destabilisation (Suzuki et al. 2004; Milekic and Alberini 2002) | (HAZ): π falls like α·δτ/(1 + τ). The barrier B(τ) = log((1 − π)/π) grows like log τ (§6, Prop. A) |
| A small mismatch updates the old memory; a large one forms a new memory, as in extinction (Gershman, Monfils, Norman and Niv 2017, latent-cause inference; Osan, Tort and Amaral 2011, mismatch in attractor networks) | moderate log BF: (R3)–(R4) update the block. A recurring alternative that should be **kept beside** the old value is the commit's business (rule 2 adds configurations or classes). A dropped held branch may be offered to the commit as a proposal, which is free in its grammar and adds no test |
| Power-law forgetting and Jost's law: of two equally strong memories the older decays more slowly (Wixted and Ebbesen 1991; Wixted 2004); cascade and multi-timescale synapses give power laws (Fusi, Drew and Abbott 2005; Benna and Fusi 2016) | the Lomax survival (HAZ) is a power law in age, and a learned mixture of α across classes spans a family of power-law curves |

**The continuous-attractor reading.** A convention in the line's sense (CQ6's pencil, CT5 §4) is a **lossless direction**: a manifold of rest points of the coupled learners' mean ODE, so a continuous attractor (Amit 1989; Seung 1996). On such a manifold noise produces diffusion, and Burak and Fiete (2012) give its fundamental rate: D ∝ 1/N for N noisy neurons. In the join's floor era the same object diffuses at g²F per tick, with nothing to stop it. Two known brain remedies map onto ℛ:
- **A quantised attractor with hysteresis** (Koulakov, Raghavachari, Kepecs and Lisman 2002; Goldman, Levine, Major, Tank and Seung 2003): bistable units make the integrator ignore input below a threshold, so it moves in steps and holds between them. In ℛ the threshold is the barrier B(τ) on the evidence, and movement along the manifold is a jump resolved by evidence, not a diffusion.
- **Stiffening with confirmation:** N in Burak–Fiete plays the role of the block's information n. The held branch's per-recall motion is ~1/n² (summable), so the attractor becomes stiffer the more it is confirmed. A persistent internal state held on an approximate line attractor (Nair et al. 2023) is the fast-layer analogue. The join's fast filter already resolves jumps by evidence through its configuration index, and ℛ gives the slow learners the same form.

---

## 4. Relations inside the join (special cases, and what enters where)

### 4.1 The join's relaxation is ℛ with the evidence ignored
Replace w⁺ in (W) by the prior weight π (collapse before conditioning). With w_old = 0 and c = θ, the collapsed prior covariance is (1 − π)P⁻¹ + πK⁻¹. That is the covariance-form relaxation toward the floor at rate π. With π = 1 − e^{−q_bΔ} it is the join's ε_b per tick (the join mixes information rather than covariance, and the two agree to first order in ε when P ≈ K; they differ when P ≫ K, where covariance mixing forgets more). So **the join = ℛ at (α = 0, evidence ignored); era 1 = ℛ at α = q = 0.** ℛ is the Bayes rule for a jump latent. The join's relaxation is the exact rule for a diffusing latent (Kalman process noise) only, and for a jump latent it is the rule that discards the evidence that tells the branches apart.

### 4.2 Known reduced forms
- Scalar case, one datum, w_old = 0: the effective gain is (1 − w⁺)/(P + A) + w⁺/(K + A). This is the learning rate "change-point probability plus (1 − CPP)·relative uncertainty" of Nassar, Wilson, Heasly and Gold (2010), and the two-node case of Wilson, Nassar and Gold's (2013) mixture of delta rules.
- Two run lengths with pruning: Adams and MacKay (2007) with a hazard that depends on run length, truncated as in Fearnhead and Liu (2007). The run length here is measured in information, not ticks.
- The pruning test of (R4): Page (1954), Shiryaev–Roberts. Detection delay ≈ barrier/KL: Lorden (1971).

These are credited. The field I start from adds three things: the reactivation gate (R0), age in information units with a power-law hazard, and the content-keeping jump (c = θ^h).

### 4.3 The certificate (CT5)
ℛ changes only the gain of (PX), which is now (1 − w)(P^h + A)⁻¹ + w(P^f + A)⁻¹. Because P^f ⪰ K, it lies between the era-1 gain and (K + A)⁻¹. CT5's Prop. M (the gains' deviation δ_t) holds with (K + A)⁻¹ as the worst case, so the certificate keeps its form and reads the gain bound from the floor. Clause NT still holds: no quantity of ℛ is a target.

### 4.4 The store and replay
Raw records in 𝒮 are never rewritten: they are evidence, and a learner that rewrote its evidence would confirm itself. ℛ acts on what is learned from the store (blocks, compiled fields). Replay is the tick on stored data, so replay reactivates and can labilise. A stored window older than the fresh branch's birth informs only the held branch (R2), so replaying the past cannot pull a new value back to an old one. After restabilisation onto a fresh branch, the pre-birth messages are not downdated at the reference row (c = θ^h keeps their content in the centre). Downdating them is the other centre (§7).

### 4.5 Carried statistics (CCT3 m2 on CT5)
ℛ applies to blocks. The fading features (clock 1/λ), the public copies and the twin keep their own clocks; a convention held only there lasts about their memory time whatever ℛ does. ℛ also applies verbatim to any carried statistic written as a Gaussian with sites, which would bring it under one clock. That is a row, not done here.

---

## 5. Does it enter the join without a new rule or kind of state?

- **Rules.** ℛ replaces one clause of rule 1 (the one-sided relaxation) and uses rule 1's (PX), its evidence and its projection Π_𝒬. Rule 2 is untouched. **2 write rules.**
- **Kinds.** The two branches are a binary index root on the block. The carried point is "one point of one carried conditional-Gaussian family" over discrete index roots (CT1 §0), and configurations J are such roots already, so a block mixture is a point of 𝒬⁺. Birth and last-reactivation times are write times the store already holds. α_b and q_b are blocks. **2 kinds of state.**
- **Exceptions.** None added. The relaxation clause is removed and ℛ takes its place, so if the convention counts relaxation as part of C-rows it is replaced, not added. The pruning test is the join's ε_N lumping plus a sign test on an evidence sum the branch already holds (log Z ratios).
- **Learned constants:** α, q replace ε_b / ε_κ (ε_κ was already learned on Route T).

So ℛ **replaces part of the join** (its forgetting) and adds nothing in rule or kind. Cost: the slow layer roughly doubles while a block is labile. The fresh branch differs from the held branch only on the span of the curvature received since its birth, so it can be carried at low rank r ≤ Σ rank A_s.

---

## 6. Propositions (derivations, not proofs)

**Prop. I (inert).** If every site weight on b is zero at t, then A_{b,t} = 0, u_{b,t} = 0, and ℛ_b is the identity: no mean, information or branch moves. (CCT1 S3 found the join's (PX) moving a block at zero total weight. Under ℛ, with the relaxation removed, that defect disappears for this clause. (PX)'s own unweighted-curvature defect is CU6's to repair.)

**Prop. E (evidence is calibrated).** Under the held branch's predictive, u ~ N(0, A + AP⁻¹A) on range(A), and E_h[BF] = det(I − Sc)^{−½}e^{ld} = 1 (check 2). Since ℓ = πBF/(πBF + 1 − π) is concave in BF, E_h[w⁺] ≤ π. By Markov, P_h(w⁺ ≥ ½) ≤ π/(1 − π). In a world where the held value is right, a single reactivation tips the block with probability at most its prior jump odds.

**Prop. A (the barrier grows with age).** For δτ ≪ 1 + τ, π ≈ α δτ/(1 + τ), and the barrier is B(τ) = log((1 − π)/π) ≈ log(1 + τ) − log(α δτ). False tipping has probability ≤ e^{−B}. This is the analogue of a Kramers escape rate exp(−ΔU/σ²), with log-odds in place of energy. Older blocks sit in deeper wells, but only logarithmically deeper (Jost's law, Ribot's gradient).

**Prop. L (what lasts on a lossless direction).** Scalar direction, data-noise information a per reactivation, floor k ≪ a, stationary world (the held value is right), R reactivations.
- **(a) No early lock-in.** After a true shift of the latent by δ data standard deviations, a fresh branch born after the shift gains ≈ ½δ² nats per reactivation over the held branch. It takes over after
  N_rev(τ) ≈ 2[B(τ) + log(1/ε_N)]/δ² ≈ 2[log(1 + τ) + log(k/(αa)) + log(1/ε_N)]/δ²
  reactivations. This grows with the log of age. The join's era 1 needs a number of recalls that grows linearly with age, and its floor era a fixed 1/ε. So a convention can be revised at any age at a cost that grows only logarithmically.
- **(b) No unbounded linear drift.** θ (the read mean) is a martingale under the held predictive: E[u] = 0, and w⁺ is even in u at c = θ^h, so E[w⁺u] = 0. Its increments are orthogonal. (i) The held branch's motion has second moment Σ_r a(1 + a/P_r)/(P_r + a)² ≤ (1/a)·π²/6: bounded for life. (ii) Takeovers: each reactivation injects mass π_r whose likelihood ratio against the held branch is a mean-one martingale. By Ville, P(this mass ever reaches weight 1 − ε_N) ≤ π_r ε_N/((1 − π_r)(1 − ε_N)). So the expected number of false takeovers after R reactivations is ≤ (ε_N/(1 − ε_N))Σ_rπ_r/(1 − π_r) ≈ ε_N α log(1 + Ra/k). Each moves the value by at most about a floor width k^{−½}. **The read drifts with variance at most O(ε_N α log R/k + 1/a): logarithmic in recalls, independent of wall time at q = 0.** The join's floor era gives Tε posterior variances, linear in ticks (CCT1 check C4).
- **(c) Two learners.** For the pair, CT5 S1's repair still holds: the difference between the two parties' coordinates is dissipative, and the common value is lossless. Under ℛ her contribution to the common value's wander is (b)'s logarithm rather than √(Tε). What his learning contributes is a fact of the world that ℛ cannot change.
- **(d) A trilemma, stated.** On a lossless direction with no restoring force, the life's total jump mass Σ_rπ_r decides everything. If it is finite, the value locks in (the probability of ever revising tends to 0). If it is infinite, drift is unbounded. The Lomax hazard puts Σπ_r on the edge, at ~α log R, the slowest divergence that keeps (a) finite at every age. A strictly bounded drift with revision possible at every age needs a restoring force, which is the prior pull's row (§7). The operation shows where that boundary lies and does not cross it.
- **(e) Elapsed time.** At q > 0, mass 1 − e^{−qΔ} accrues over a silence and is **resolved at the next reactivation**. If that reactivation confirms the held value, the block keeps its full information (E_h[w⁺] ≤ π, and the held branch is not widened). If it contradicts, the block is revised at once. The join instead widens every unvisited block during the silence, so after an absence the first datum moves it strongly, whether it confirms or contradicts.

*Derivation notes.* (a) the expected log BF per reactivation under the shifted world, plus the pruning statistic as in Lorden (1971). (b)(i) is a sum of variances of a constant-information Kalman step. (b)(ii) is Ville's inequality on the fresh-to-held predictive likelihood ratio, plus Σ_r α(a/k)/(1 + ra/k) ≈ α log(1 + Ra/k). A tighter estimate using the Gaussian tail of z² multiplies (b)(ii) by about √(k/a)·√(2 log(a/(kπ))). This is an estimate, not a bound.

**Prop. N (IS-9 and typing).** ℛ reads only (u, A) as the join forms them at its receptor weights. It adds no input and no need term.
- A site gated by μ^γ_k (cell L^γ) reactivates its block only while need k is open. At zero deficit such a block is neither reactivated nor labilised. ℛ adds nothing at zero deficit.
- The efference veto removes coordinates her own draw produced, so her own acts never labilise her own blocks through self-produced surprise. This is the reafference reading of the veto.
- **A stated defect (class M).** (W) is nonlinear in u. Where a site carries the mean-one ratio modulator μ^ρ (her draws shaped the design), the evidence is mean-correct only to first order, with a bias of order Var(μ^ρ)·∂²w⁺. This is a class-2 leak of the same order as the join's window leak, booked with it. *Repair row:* compute (W) from the site messages at weight without the M factor, and keep the M factor in (STEP) only.
- Nothing in ℛ reads his face as a target. It optimises nothing of his.

---

## 7. Room for the operator's switches (neutral; none decided)

| Switch / open item | Where ℛ leaves room | Rows representable |
|---|---|---|
| **prior pull on means** | the centre c_b of a jump | c = θ^h (reference: content kept, confidence released; no pull); c = θ⁰_b, or the exact downdate of pre-birth messages (a jump that returns toward the innate or population prior: the pull in jump form, acting only when evidence opens the block); a learned convex combination. CT5 §4.3's Ornstein–Uhlenbeck pull is the evidence-ignoring version of the second row |
| **`mourn.drains`** | whether anything moves without reactivation | q = 0: nothing changes in absence (R0). q > 0 with evidence resolution: absence prepares a revision that the next contact settles. Draining in absence itself requires the evidence-ignoring collapse (§4.1) and a centre other than θ^h. All three are rows; ℛ chooses none |
| **`own.time`** | the clock of Δ in (HAZ); whether replay during her own time reactivates blocks | Δ counts or excludes her own time; replay in her own time does or does not run ℛ |
| `ache.ages`, `letgo.operator`, `detach` | only through which blocks are reactivated and through q | no term added; ℛ never names a partner |
| ϑ_N, L27, `seek.forecast`, K4 readings | untouched: ℛ adds no need term, no forecast, no objective | — |

---

## 8. Against existing operations, in the original

- **Attention (softmax and linear).** Attention reads; it does not change what it reads. Retrieval in attention is a query–key match with no write and no state of confidence. In ℛ a read (a site that weighs the block) is what *opens* a write, and the write is gated by evidence against held confidence. Linear attention's state is a sum that never forgets, or decays globally.
- **SSMs (S4, Mamba, Mamba-2).** Forgetting is a decay A_t applied to the whole state each step. In Mamba it is input-dependent, but it does not depend on whether a direction was read, and it does not depend on a confidence state. ℛ decays nothing that is not reactivated, and what it releases is confidence, not content.
- **Fast weights and delta rules (Schmidhuber 1992; Schlag et al. 2021; Gated DeltaNet, Yang, Kautz and Hatamizadeh 2025; Longhorn, Liu et al. 2024).** The delta rule is already mismatch-driven and local to the key. Its rate β_t is a learned function of the input, and Gated DeltaNet's α_t is a global decay. ℛ's rate is the posterior of a jump: (1 − w)/(P + A) + w/(K + A). It depends on the held information (age), on the evidence against it, and on a learned hazard. There is no global decay. Longhorn's implicit online-learning view of SSMs is the nearest form of (STEP). Titans (Behrouz, Zhong and Mirrokni 2025) writes on "surprise" with a forgetting gate. Its surprise is a gradient norm and its forgetting is a global, input-dependent decay. ℛ's surprise is a Bayes factor against confidence, with reactivation locality and a power-law hazard in age.
- **Memory networks / NTM / DNC.** Writes are separate heads with learned erase vectors; reads do not destabilise. ℛ makes read and destabilisation one event, and makes the erase a release of confidence with content kept.
- **Hopfield networks.** Classical Hopfield stores point attractors. Palimpsest variants (Nadal, Toulouse, Changeux and Dehaene 1986; Parisi 1986) forget old patterns at a fixed rate as new ones arrive, which is the join's floor era in another form. Modern Hopfield networks are attention. ℛ forgets on contradiction at recall, not on arrival of other content.
- **Continuous attractor networks (Seung 1996; Burak and Fiete 2012; Koulakov et al. 2002).** These give the physics of lossless directions and of their stabilisation by hysteresis. ℛ is a learned, Bayesian hysteresis whose threshold grows with confirmation, applied to a learner's parameters rather than to neural activity.
- **Predictive coding and active inference.** Belief updates are precision-weighted prediction errors. Volatility is a continuous diffusion of log-precision (the HGF, Mathys et al. 2011). There, precision falls with time whether or not anything was observed. ℛ keeps precision between reactivations and releases it only when evidence favours a jump.
- **Bayesian continual learning (VCL, Nguyen et al. 2018; Kurle et al. 2020's Bayesian forgetting; EWC).** Forgetting is by time or by task boundary. Synapses as Bayesian filters (Aitchison et al. 2021) use diffusion priors. ℛ is the jump-prior counterpart, with reactivation locality.
- **Change-point filters (Adams and MacKay 2007; Nassar et al. 2010; Wilson et al. 2013).** These are the mathematical core and are credited. ℛ differs in its sampling (only at reactivations, with run length in information) and in its power-law hazard in age. It also differs in role: it is placed as the learner's forgetting inside a join whose fast layer already has the same form.
- **Latent-cause models of reconsolidation (Gershman et al. 2017).** These are the closest model of the phenomena. They use a CRP over causes, which grows without bound. ℛ keeps two run lengths and leaves new causes to the commit, where they are bets.

**What ℛ can do that the join cannot.** It keeps an unvisited block exactly. It restores a confirmed block after an absence at full strength. It revises a contradicted convention at a cost logarithmic in its age. Its drift is logarithmic in recalls rather than linear in time. It shows ambivalence while labile (w as a read: the block held both ways), as a read, never named.

**What the join can do that ℛ cannot.** It tracks a latent that diffuses smoothly, without lag. Under ℛ a gradual drift below the barrier is absorbed by the held branch at the era-1 gain and caught in steps once the accumulated evidence crosses the barrier: a staircase, as in Koulakov's quantised integrator. *Repair row:* add a learned diffusion rate d_b ≥ 0 to the predict at reactivation (Σ ← e^{−d_bΔ}Σ + (1 − e^{−d_bΔ})K⁻¹, mean kept). The type-II site sets it, and it goes toward 0 in a stationary world. With it, ℛ contains the join as d > 0, α = q = 0.

---

## 9. Expressivity, inductive bias, learning, cost, failure modes

**Expressivity.** For each block, the read follows a martingale whose increments are a Kalman step at shrinking gain plus evidence-resolved jumps under a power-law (Lomax in information) and exponential (in time) hazard. Optionally d adds diffusion. Across classes with different α, the forgetting curves span a family of power laws, so a learned spectrum of α gives multi-timescale retention without a cascade of variables. A mixture of α across classes approximates Benna–Fusi's power-law trace with no extra state.

**Inductive bias.** What her blocks hold (another person's manner, the pair's conventions, the consequences of her acts) changes mostly by episodes, not continuously. Content should be kept unless use contradicts it, and confirmation should make it harder to dislodge, but only logarithmically. This is the bias of reconsolidation and of Jost's law. It fits an internal state that must last across days and restarts (brief.md S6) and still be revisable.

**Learning.** α, q (and d on the row) are learned by a proper predictive score. Credit over time needs no backpropagation through ℛ: π enters the tick's predictive directly, and each reactivation's score is a separate, exact term. The certificate is unchanged in form (§4.3).

**Cost.** At most double the slow-layer cost while labile, with the fresh branch at low rank. Two log-determinants per reactivated block, of rank(A) size by the matrix determinant lemma.

**Failure modes, each with a repair.**
1. Gradual drift → staircase (§8). *Repair:* the d_b row.
2. Heavy tails and outliers tip blocks. *Repair:* (W) reads the join's censored, credit-form messages. Where the commit has a heavy-tail class, the evidence uses that class's predictive.
3. A self-confirming pair keeps a convention that both confirm, even if another would fit better. This is intended: ℛ does not explore. Exploration is the act's business.
4. Class-M bias (Prop. N). *Repair row* as stated.
5. Weak identification of α and q in one life. *Repair:* class sharing with borrowed population priors; read their posterior widths and report them.
6. An old value that will return is lost on takeover. *Repair:* the dropped branch is offered to the commit as a candidate configuration, so a recurring alternation becomes a kept configuration (rule 2's bet), not an overwrite.

---

## 10. Constants

| Constant | Class | Argument |
|---|---|---|
| jump latent (rather than diffusion) as the reference prior on blocks | structural, argued | reconsolidation phenomena (§3); the join is its evidence-ignoring case (§4.1); d_b row restores diffusion if the data want it |
| two run lengths (held, most probable recent) | structural, argued | Adams–MacKay truncated; the CUSUM argument for keeping the best change time; index-root cost |
| Lomax form S(τ) = (1 + τ)^{−α}, age in information units (AGE) | structural, argued | Prop. L(d): the slowest divergent Σπ; age read from what the block holds, so no counter |
| c_b = θ^h at the reference | structural slot | keeps neutrality on the prior pull (§7) |
| α_b, q_b (and d_b on its row) | learned (type-II), shared per class with borrowed prior | §2 |
| ε_N | the join's computation constant | lumping and restabilisation |
| K_b | the join's floor (existing) | — |

No constant names a situation, a behaviour or an emotion category.

## 11. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| evidence resolution (ℓ := π) | the join's floor era returns: conventions wander as √(Tε) widths; a confirmed block after an absence returns weakened |
| reactivation gate (apply (FLOW) every tick) | unvisited blocks become labile with time alone, and the first contact after silence is over-weighted |
| age in (HAZ) (α-term constant per reactivation) | drift linear in recalls; no Jost-like resistance of old conventions |
| the fresh branch's persistence (collapse each tick) | small true shifts below the barrier are absorbed at the era-1 gain: revision time grows like a power of age (lock-in for small changes) |
| content-keeping centre (c = θ⁰) | revisions are pulled toward the prior (the pull's row) |

## 12. Sources
- Nader K., Schafe G. E., LeDoux J. E. (2000). Fear memories require protein synthesis in the amygdala for reconsolidation after retrieval. *Nature* 406: 722–726.
- Lee J. L. C. (2009). Reconsolidation: maintaining memory relevance. *Trends in Neurosciences* 32: 413–420.
- Pedreira M. E., Pérez-Cuesta L. M., Maldonado H. (2004). Mismatch between what is expected and what actually occurs triggers memory reconsolidation or extinction. *Learning & Memory* 11: 579–585.
- Sevenster D., Beckers T., Kindt M. (2013). Prediction error governs pharmacologically induced amnesia for learned fear. *Science* 339: 830–833.
- Exton-McGuinness M. T. J., Lee J. L. C., Reichelt A. C. (2015). Updating memories—the role of prediction errors in memory reconsolidation. *Behavioural Brain Research* 278: 375–384.
- Suzuki A. et al. (2004). Memory reconsolidation and extinction have distinct temporal and biochemical signatures. *J. Neurosci.* 24: 4787–4795. Milekic M. H., Alberini C. M. (2002). Temporally graded requirement for protein synthesis following memory reactivation. *Neuron* 36: 521–525.
- Gershman S. J., Monfils M.-H., Norman K. A., Niv Y. (2017). The computational nature of memory modification. *eLife* 6: e23763.
- Osan R., Tort A. B. L., Amaral O. B. (2011). A mismatch-based model for memory reconsolidation and extinction in attractor networks. *PLoS ONE* 6: e23113.
- Amit D. J. (1989). *Modeling Brain Function: The World of Attractor Neural Networks.* Cambridge UP.
- Seung H. S. (1996). How the brain keeps the eyes still. *PNAS* 93: 13339–13344.
- Burak Y., Fiete I. R. (2012). Fundamental limits on persistent activity in networks of noisy neurons. *PNAS* 109: 17645–17650.
- Koulakov A. A., Raghavachari S., Kepecs A., Lisman J. E. (2002). Model for a robust neural integrator. *Nat. Neurosci.* 5: 775–782. Goldman M. S., Levine J. H., Major G., Tank D. W., Seung H. S. (2003). Robust persistent neural activity in a model integrator with multiple hysteretic dendrites per neuron. *Cereb. Cortex* 13: 1185–1195.
- Nair A. et al. (2023). An approximate line attractor in the hypothalamus encodes an aggressive state. *Cell* 186: 178–193.
- Fusi S., Drew P. J., Abbott L. F. (2005). Cascade models of synaptically stored memories. *Neuron* 45: 599–611. Benna M. K., Fusi S. (2016). Computational principles of synaptic memory consolidation. *Nat. Neurosci.* 19: 1697–1706.
- Wixted J. T., Ebbesen E. B. (1991). On the form of forgetting. *Psychol. Sci.* 2: 409–415. Wixted J. T. (2004). The psychology and neuroscience of forgetting. *Annu. Rev. Psychol.* 55: 235–269.
- Adams R. P., MacKay D. J. C. (2007). Bayesian online changepoint detection. arXiv:0710.3742. Fearnhead P., Liu Z. (2007). On-line inference for multiple changepoint problems. *JRSS B* 69: 589–605.
- Nassar M. R., Wilson R. C., Heasly B., Gold J. I. (2010). An approximately Bayesian delta-rule model explains the dynamics of belief updating in a changing environment. *J. Neurosci.* 30: 12366–12378. Wilson R. C., Nassar M. R., Gold J. I. (2013). A mixture of delta-rules approximation to Bayesian inference in change-point problems. *PLoS Comput. Biol.* 9: e1003150.
- Page E. S. (1954). Continuous inspection schemes. *Biometrika* 41: 100–115. Lorden G. (1971). Procedures for reacting to a change in distribution. *Ann. Math. Stat.* 42: 1897–1908.
- Mathys C. et al. (2011). A Bayesian foundation for individual learning under uncertainty. *Front. Hum. Neurosci.* 5: 39.
- Nadal J.-P., Toulouse G., Changeux J.-P., Dehaene S. (1986). Networks of formal neurons and memory palimpsests. *Europhys. Lett.* 1: 535. Parisi G. (1986). A memory which forgets. *J. Phys. A* 19: L617.
- Yang S., Kautz J., Hatamizadeh A. (2025). Gated Delta Networks. ICLR. Liu B. et al. (2024). Longhorn: state space models are amortized online learners. arXiv:2407.14207. Behrouz A., Zhong P., Mirrokni V. (2025). Titans: learning to memorize at test time. arXiv:2501.00663.
- Aitchison L. et al. (2021). Synaptic plasticity as Bayesian inference. *Nat. Neurosci.* 24: 565–571. Nguyen C. V. et al. (2018). Variational continual learning. ICLR. Kurle R. et al. (2020). Continual learning with Bayesian neural networks for non-stationary data. ICLR.
- Toulis P., Airoldi E. (2017). Asymptotic and finite-sample properties of estimators based on stochastic gradients. *Ann. Stat.* 45: 1694–1727 (the implicit step, as in the join).

## Hand-back
One operation ℛ (§2): each learned block is filtered under a jump latent. It is inert without reactivation, held as two run lengths while labile, weighed by the tick's own evidence, and restabilised by the join's lumping. Jump mass flows with the block's age in information (Lomax) and optionally with elapsed time. It replaces the join's time relaxation, which is ℛ with the evidence ignored. It adds no rule and no kind (2 rules, 2 kinds; the branches are an index root). On lossless directions it gives revision at a cost logarithmic in age and drift logarithmic in recalls. A strictly bounded drift needs a restoring force, which is left at the prior pull's switch.
