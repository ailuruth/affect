# CN4: Need over a stream. Her gates read her present deficit from the need-free channel, so the uneven checking of hope and dread over a whole stream is bounded by the gate's smoothness times a need-free decay, and its total over a life is finite. In imagination one need proposal, a tilt and a spread of the composed read, draws what is most informative about her open needs in the same location-free metric her code uses. Every draw is weighted exactly, and her act is drawn by Poisson thinning, so the law of her act equals the need-free law, not only in expectation of a valuation

Designer CN4, round CN (deepening; full pace), 2026-12-14. Slot (00-brief.md, CN4 row): *need over a stream. CM2's equal treatment of hope and dread as a bound over a whole stream (through the gate's smoothness), the residual across configurations, the learning site written from imagined draws, CM3's imagination term replaced by CM2's proposal; Lieder, Griffiths and Hsu credited and what is new narrowed.* Main thread: unity.

**Binding sources read.**
- Round CN's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles 1–10, and the expressive-structure paragraph: "what the agent needs and expects selects what it perceives, remembers and does"); constraints.md §1–3 with the 2026-12-01 annotations; problem-internal-state-v2.md (IS-9's carried constraint: at satiation, the need's effect on behaviour vanishes).
- report.md: the summary, Report 89, and the open-questions list.
- Parents: CM2-need-chooses-the-channel.md in full; CM3-reads-that-compose-learned-by-contrast.md §§0, 0.1, 1.3, 8–12 (its imagination term, §9).
- All three round-CM critiques in the parts on CM2, CM3 and the cross-cutting findings: critic-CCM1.md §§1, 2 (X1–X9), 4, 5, 9, 11; critic-CCM2.md §§1, 1.1, 3, 4; critic-CCM3.md §§1, 3, 4, 8, 9, 14.
- For the join's internals: CL6 §§1, 2 (living and learning copies, the class set), CK1 §2.1 (two-stage denotation, the K4 shadow), CM1 §2.2 (where the bounded-influence weight reaches).

**Primary sources.**
- *Read this round, in the original:* Lieder, Griffiths and Hsu, "Over-representation of extreme events in decision making reflects rational use of cognitive resources", *Psychological Review* 125(1):1–32, 2018. I read the PMC author manuscript (escholarship.org/content/qt76k2f46r) as text. Its equations are images in that copy, so I give their content from the surrounding text, with equation numbers. What it says is set out in §5.
- *From prior reading, not re-checked this round (bibliographic):*
  - Kahn and Marshall 1953; Owen 2013 ch. 9; Hesterberg 1995 (defensive importance sampling).
  - Rubinstein 1999 and Rubinstein–Kroese 2004 (the cross-entropy method for importance sampling).
  - Wagner 1987 and Papaspiliopoulos 2011 (the Poisson estimator); Beskos, Papaspiliopoulos and Roberts 2006 (the exact algorithm, Poisson thinning for e^{−∫φ}); Fearnhead, Papaspiliopoulos and Roberts 2008 (random-weight particle filters); Łatuszyński, Kosmidis, Papaspiliopoulos and Roberts 2011 (Bernoulli factories); Andrieu and Roberts 2009 (pseudo-marginal).
  - Anderson and Moore 1979 ch. 4 (exponential stability of the Kalman filter); Bougerol 1993 (the Riccati map is a strict contraction in the Riemannian metric).
  - Atar and Zeitouni 1997; Le Gland and Mevel 2000 (exponential forgetting of the initial condition in filters for mixing hidden Markov chains).
  - Linderman et al. 2017 (recurrent switching LDS).
- *Via the critics, as they cite them:* Howard 1966; Brunnermeier and Parker 2005; Polani's relevant-information line (Tishby–Polani 2011; van Dijk–Polani); Mattar and Daw 2018.

**No validation was run.** No simulation of her, no partner, no gate, no benchmark. Six equation checks (K1–K6, §13) are in /tmp/claude-0/cn4/checks.py. Each evaluates a closed form, an inequality on one fixed stream, or an identity.

**Independence.** I read no other round-CN design. I saw only the file name of CN2.

---

## 0. The operation in one paragraph

The host is the join: CM1 with round CM's six settlements. Her state is X_t = (q_t, 𝒮_t), a point of the carried family 𝒬⁺ and the store. Rule 1 is the tick (one generalised-Bayes step and one projection). Rule 2 is the priced commit. CM2's code is the projection's criterion for the channel and the store; (R*), with its level term, stays on lumping (CCM2 S3). I change three things, and add no write rule and no kind of state.

1. **The gates read the need-free channel.** Every present gate γ_{t,k} = 1 − exp(−c_k(b̂⁰_{t,k})) reads the body read b̂⁰_t of the posterior on the need-free channel. That is the channel round CM's settlement already runs, because arousal is read on it (CCM1 X2). The living copy's own body read enters no need term. This cuts the loop gate → sensor → body read → gate. **Theorem S** then bounds, on any stream, how unequally a hopeful and a dire belief are treated. The bound is the gate's Lipschitz constant ℓ_k = e^{−1/2}/σ_k times a need-free geometric decay, and its total over the stream is finite. Across configurations, the per-tick residual is a covariance of her world's regimes with location. It is learned need-free and carries no built-in sign, and over a stream it is a transient wherever her configuration filter forgets its start (§3.3).
2. **One need proposal in imagination: a tilt and a spread.** The composed read's chain law P (CM3's (R′)) is replaced in the rollout handler by a defensive mixture P̃ = αP + (1 − α)P_{D,κ}. P_{D,κ} shifts each hop's query by Σ_kγ_kD_{r,e,k} and changes its metric by Σ_kγ_kκ_{r,k}W^k_t, where κ may take either sign. Its target is
   q*_t(T) ∝ P(T)·‖Δ_T‖_{W^γ_t},  W^γ_t = Σ_kγ_{t,k}W^k_t   (CM2's (W°), need part),
   where Δ_T is the tuple's transported contribution to her forecast. That contribution is the recall's innovation beyond her laws, so it has no location to read. q* is the Kahn–Marshall proposal in the code's own metric. It brings to mind the memories most informative about her open needs' futures, hopeful and dire alike. CM3's ∇Q∇Qᵀ term is withdrawn (CCM1 X5, CCM3 S1).
3. **The learning site and the act.**
   - D and κ are written by a **contrastive site** of rule 1: the relevance-tilted responsibility minus the proposal's own responsibility. This is the cross-entropy method's score, in the same algebraic form as CM3's (L).
   - The act keeps the join's rejection draw from the habit. It accepts a candidate u with probability ∏_{n≤N}(1 − Σ_kγ_kL(T_n)Q_k(u | T_n)/c_t), where N ~ Poisson(c_t), c_t = Σ_kγ_{t,k}Q̄_k/α, and the T_n are fresh draws from P̃.
   - The accepted act's law is then **exactly** π_hab·e^{−Σγ_kQ_k}, with Q_k computed under the need-free recall P. This holds for every D, κ, α and M. CM2's Monte Carlo residual (P5(d)) is gone.
   - At γ ≡ 0: c_t = 0, N = 0, every candidate is accepted, and the act is the habit, exactly.

**The line, restated (CCM3 m1).** Need never *biases* an expectation. It changes how fast an expectation tracks evidence, and it does so equally for hope and dread: exactly per tick, and within a finite, need-free-decaying total over a stream. In imagination it changes which memories come to mind and nothing about the law of what she does.

**One-line form** (everything not written is the join's tick):

  γ_t = γ(b̂⁰_t);  X_{t+1} = 𝔈_{μ_t}(⟦tick⟧(X_t; o_{t+1}));  in roll: T ~ P̃_t = αP + (1 − α)P_{D,κ},  L = P/P̃_t,
  u ~ π_hab, accept w.p. ∏_{n=1}^{N}(1 − Σ_kγ_{t,k}L(T_n)Q_k(u|T_n)/c_t), N ~ Poisson(c_t);
  site for ψ = (D, κ): s_ψ = Ê_{q*_t}[∇_ψ log P_{D,κ}(T)],  q*_t ∝ P·‖Δ_T‖_{W^γ_t}.   (N∞)

---

## 0.1 Objection ledger

### Serious objections against CM2

| Critic, objection | Answer or repair | Where |
|---|---|---|
| **CCM1 S1:** P2(a) holds per tick, not over a stream. A translation orthogonal to the body read enters it after τ ticks; then gates, sensors and gains differ | **Repaired with a theorem, and with a structural change that makes it provable without a small-gain condition.** (a′) Per tick: equal present gates give equal sensors and gains (CM2's P2, kept). (a″) **Theorem S:** with gates read from the need-free channel, the need-free gap between the two beliefs is propagated exactly by the need-free filter. The gate gap is ≤ ℓ_k‖C_{θ,k}Φ⁰_{t,0}e_0‖, with ℓ_k = e^{−1/2}/σ_k (check K1). The departure ε_t from equal treatment obeys a linear recursion driven by that gap (checks K2b, K2c: 0 violations), and Σ_t‖ε_t‖ ≤ K₀ℓ‖e_0‖Σ_s(s + 1)ρ̄^s(‖ν_s‖ + ‖ζ_s‖) on any stream. CCM1's suggested route (P2(b)'s held precision makes the body-read gap contract at the need-free rate) is not quite right. Holding a *precision* does not make the *mean* update need-free, so gating from the living copy leaves a loop that needs a small-gain condition. Reading the gate from the need-free channel removes the loop | §3.1–3.2, Thm S |
| **CCM2 S1:** P5 is Lieder, Griffiths and Hsu's utility-weighted sampling | **Credited from the text and narrowed further than CCM2 asked.** UWS already *learns* its proposal (utility-weighted learning, Eq. 34–37: associations grow by \|prediction error\|), so "a learned shift" is not new. What survives: (i) the target is relevance in Fisher units, gated by the present deficit, not utility extremity. Under a flat-topped cost UWS's target is location-dependent (check K4: at a comfortable forecast UWS draws 25 % better-than-forecast sequels, at an edge 37 %, at a bad one 49 %; the relevance target draws 50 % at every location). (ii) A composed multi-hop read with a tilt-and-spread family. (iii) Exact weights in valuation *and* an exact act law (Poisson thinning). LGH's biases come from self-normalisation at s ≈ 1 and from judgments that read samples unweighted. (iv) Exactly zero at satiation | §5 |
| **CCM2 S2:** "open needs as relevance variables" has precedent (Polani); P7 is the zero value of information (Howard) | **Accepted** as CCM2 words it. Kept as new only: the present gate on the relevance variables, and the corollary that any decision-calibrated proposal or metric under a flat-topped cost is location-dependent. Here it is extended to imagination (Prop. R2) | §5, §8 |
| **CCM2 S3:** (D°) on lumping drops (R*)'s level term; CM2's sensor conflicts with CM1's exact living target | **Adopted as settled in round CM.** (R*) with its level term stays on lumping. (D°) governs only the channel and the store. The living sensor is a likelihood choice inside rule 1, and the need-free channel is what arousal and, now, the gates read | §0, §3.1 |
| **CCM3 S1:** CM2's `mourn.drains` row fixes the drain's form and domain, and ties curiosity's scope to it | **Repair adopted.** The "off" row is class-uniform. "On" leaves form, rate, clock and domain (every memory and coefficient learned from him) at the switch. ω_s gets its own row by default. My part adds no place for the switch: D and κ are per relation and coordinate, with no copy provenance, so there is nothing in them to drain | §9 |

### Serious objection against CM3's imagination term

| Critic, objection | Answer | Where |
|---|---|---|
| **CCM3 S1 on CM3 (also CCM1 X5, m1; CCM2 m4):** γκ∇Q_k∇Q_kᵀ is sign-blind but not location-free (∇Q_k → 0 inside S_k), it is used without weights, and κ is need-written and read by an uncorrected valuation | **Withdrawn and replaced.** (a) The direction matrix is CM2's W^k (location-free), not ∇Q∇Qᵀ. (b) It enters only a proposal, with exact weights, and the act law is exact (Prop. R4). (c) κ is class rec-imag, like D, so no expectation reads it. (d) A new fact: with a location-free two-tailed target, the best metric change is a *spread*, not a sharpening. In the scalar case the cross-entropy-optimal Gaussian for q* ∝ P\|δ\| has the same mean and twice the variance (check K6). So κ must be free in sign, and CM3's sharpening had the wrong sign for a sign-blind target | §3.4, R1–R4 |

### Minor objections

| Objection | Answer |
|---|---|
| CCM1 m1 (LD is a write from imagination and must be named) | Replaced by a contrastive cross-entropy site with the same algebra as CM3's (L) (§3.5). Named as one clause of group A1 (the read's non-conjugate contrastive sites), not hidden: "for class rec-imag, the relevance weight stands where the observation's likelihood stands" |
| CCM1 m2 (redundancy across stored atoms) | The store's coding belongs to CN1. The repair (code each stretch conditionally on the laws and on the kept set, in a fixed order) is compatible with everything here |
| CCM1 m3 (P7's scope) | Stated in Prop. R2: S_k wider than the forecast spread, and acts that change Q's slope outside S_k |
| CCM1 m4 (the held body read is a joint constraint) | **Made moot.** No need term reads the living copy's body read (§3.1), so the hold is no longer needed. The sensor is unconstrained water-filling. The hold remains as a fallback row if the need-free channel is not run |
| CCM1 m5 (infeasible stock) | CN1's; nothing here reads μ |
| CCM2 m1 (Feldman–Friston wording) | §8 says "believed precision without a channel change" |
| CCM3 m2 (the middle repair of the configuration residual) | Adopted as the default: configuration weights in W^k come from the need-free channel (§3.3) |
| CCM3 m3 (the presence clause also covers short absences) | Noted beside `own.time` in §9; not my place |

---

## 1. Objects

Taken from the join: 𝒬⁺ with index roots ι = (κ, e, β), blocks, the living fast CG layer, learning copies, the act cluster; the store 𝒮; innate coordinates k with set regions S_k, scales σ_k, flat-topped costs c_k(b) = ½(dist(b, S_k)/σ_k)² on the outside branch (CM2 §3.1 (ii)), and cost caps Q̄_k over the influence horizon; CM2's W^F, W^k, μ, μ⁰, μ^in, μ^{in,0}; CM3's composed read (R′), (V′), (L), with relations piecewise on e; the habit π_hab; the random tape.

Mine, all reads or blocks of an existing kind:

| Object | What | Kind |
|---|---|---|
| p⁰_t, b̂⁰_t | the posterior on the need-free channel (the living sensor at γ ≡ 0, price μ^{in,0}) and its body read C_θm⁰_t | a component of the carried point, **already run** for arousal (round CM settlement 2); a read here |
| ℓ_k | sup_b \|∂γ_k/∂b\| = e^{−1/2}/σ_k | derived constant |
| Δ_T | the tuple's transported contribution to the imagined forecast, stacked over imagined steps: Σ_j Γ_{r_j,e_j}d_{ι^j}, pushed through CJ3's transport | read |
| W^γ_t | Σ_kγ_{t,k}W^k_t, with configuration weights from p⁰_t | read |
| D_{r,e,k} ∈ ℝ^{d_q} | need shift of relation r's query in piece e for coordinate k; prior 𝒩(0, Σ_D) | block of 𝒬⁺, class rec-imag |
| κ_{r,k} ∈ (−κ_min, ∞) | need spread (κ < 0) or sharpening (κ > 0) of relation r's metric along W^k; prior 𝒩(0, s_κ²), truncated to keep the metric positive definite | block of 𝒬⁺, class rec-imag |
| α ∈ (0, 1) | defensive share of the need-free chain law in the proposal | structural (§10) |
| c_t, N, L | Poisson rate, count, likelihood ratio | reads / tape draws |

---

## 2. The line, two guarantees

From CM2 §2, kept, with CCM3 m1's separation:
- **Class 1 (precision-only, location-free):** the living sensor and the store's refinement at ϑ_R. The guarantee: no expectation is biased under her own model (Bayes's martingale under any channel). The rate of tracking depends on present gates only, never on where her forecast lies relative to S_k. Theorem S extends this from a tick to a stream.
- **Class 2 (first-moment neutral):** lumping with conserved moments, and the imagination proposal. The guarantee: every expectation computed from it equals the need-free one. Prop. R4 extends this from valuations to the **law of the act**.

A part is admitted only if it falls in one class. Nothing else of need reaches belief, laws, commits or acts.

---

## 3. The operation

### 3.1 The gates read the need-free channel

The present gate of coordinate k is γ_{t,k} = 1 − exp(−c_k(b̂⁰_{t,k})), where b̂⁰_t = C_θm⁰_t is the body read of p⁰_t, the posterior on the need-free channel.
- **Why that channel.** Round CM settled that arousal is read on the need-free channel (CCM1 X2). So p⁰_t is already run each tick: one need-free filter of the fast layer on the full observation, at μ^{in,0}. Under the lax K4 reading and reading (i) it can coincide with the learning copy's fast filter (CK1 §2.1). Under (ii) and (iii) it must **not** be the shadow: the social coordinate's deficit has to see his affiliative signals (Principle 6), and the gate is conditioning, not a learning target (K4b).
- **What reads it.** Every term that needs her present deficit reads b̂⁰ and nothing else: the gates in (W°), in P̃, in c_t and in the act's tilt. That includes the level read used by CM6's valence; that read is CN3's, and I note the seam. The living copy's own body-read marginal is read by no need term.
- **What it removes.** CM2's P2(b) held the living copy's body-read precision at the need-free value to stop complacency being sticky. It is not needed now, because the deficit that drives every need effect is estimated need-free. CCM1 m4's joint-constraint problem disappears with it. The fallback row (no need-free channel run) is CM2's hold, written as the constrained log-det program.

**IS-9.** If b̂⁰_{t,k} ∈ S_k then γ_{t,k} = 0 exactly, and every term below carries γ_{t,k} as a factor.

### 3.2 Need over a stream: Theorem S

**Setting (per configuration).** On a configuration path held fixed, the fast layer is x_{t+1} = A_tx_t + w_t, o_t = Hx_t + v_t under her model. The world may be anything. The living copy conditions on the channel y_t = C_to_t + Λ_t^{1/2}ζ_t, with ζ_t from her tape. Its mean update is

  m_{t+1} = A_tm_t + G_t(o_t − HA_tm_t) + K̃_tζ_t,  G_t = K_tC_t,  K̃_t = K_tΛ_t^{1/2},

where (G_t, K̃_t) = 𝒢(Σ⁻_t, γ_t, μ^in_t) is the water-filled channel's gain. By CM2's P2(a), 𝒢 reads covariances and gates and **no mean**. The need-free channel's update is the same with γ ≡ 0. Its covariance recursion does not depend on the mean, so its gain sequence is common to any two beliefs with equal starting covariances.

**Assumptions.**
- (S1) The need-free closed loop is exponentially stable: ‖C_θΦ⁰_{t,s}‖ ≤ c⁰(ρ⁰)^{t−s} with Φ⁰ the product of (I − G⁰H)A (Anderson–Moore, under uniform complete observability of the need-free channel).
- (S2) The living closed loop is exponentially stable: ‖Φ_{t,s}‖ ≤ c ρ^{t−s}. This holds whenever (S1) does, because need only adds precision on top of W^F.
- (S3) The gain map is Lipschitz, with Riccati memory: ‖𝒢_t − 𝒢′_t‖ ≤ κ Σ_{r≤t}θ^{t−r}Σ_k|γ_{r,k} − γ′_{r,k}|, θ < 1. The direct term is the water-filling's Lipschitz constant, about 1/λ_min(W^F) at the kept threshold (scalar case: K = 1 − θ_μ/(wv), so |∂K/∂w| ≤ 1/w). The memory term is Bougerol's contraction of the Riccati map.

**Theorem S.** Let two beliefs start at m_0 and m′_0 = m_0 + e_0 with equal covariances and equal configuration weights, and let them see the same observations and the same tape. Let e_t = m′_t − m_t and ε_t = e_t − Φ_{t,0}e_0, with Φ the first belief's closed-loop transition. ε_t ≡ 0 is equal treatment: the gap moves as if both had the same gains, so both leave on the same evidence at the same speed.
- **(a) Exact need-free gap.** m⁰′_t − m⁰_t = Φ⁰_{t,0}e_0, on every stream, under every misspecification.
- **(b) Gate gap.** |γ′_{t,k} − γ_{t,k}| ≤ ℓ_k‖C_{θ,k}Φ⁰_{t,0}e_0‖ ≤ ℓ_kc⁰(ρ⁰)^t‖e_0‖, with ℓ_k = e^{−1/2}/σ_k.
- **(c) Departure from equal treatment.** ε_{t+1} = (I − G_tH)A_tε_t + (G′_t − G_t)ν′_t + (K̃′_t − K̃_t)ζ_t, where ν′_t is the second belief's innovation. Hence
  ‖ε_t‖ ≤ cκc⁰(Σ_kℓ_k)‖e_0‖ Σ_{s<t}ρ^{t−s−1}(s + 1)ρ̄^s(‖ν′_s‖ + ‖ζ_s‖),  ρ̄ = max(θ, ρ⁰).
- **(d) Finite over a life.** Σ_{t≥0}‖ε_t‖ ≤ K₀(Σ_kℓ_k)‖e_0‖Σ_s(s + 1)ρ̄^s(‖ν′_s‖ + ‖ζ_s‖), with K₀ = cκc⁰/(1 − ρ). This is finite on every stream whose innovations grow subexponentially, that is, every stream on which the need-free filter itself does not diverge exponentially. No bound on the size of the misspecification is needed.
- **(e) Exact cases.** If C_θΦ⁰_{t,0}e_0 ≡ 0 (the gap never reaches the body read), then ε ≡ 0 forever: CM2's P2(a) holds over the whole stream. If both beliefs sit where γ is flat, the gap is zero to first order: deep inside S_k (γ ≡ 0), and far outside, where ∂γ/∂b = e^{−c}c′ → 0.

*Proof.*
- (a): the need-free gains are common to both beliefs and the update is affine in the mean.
- (b): |∂γ/∂b| = e^{−c(d)}d/σ² for d = dist(b, S_k), maximised at d = σ_k with value e^{−1/2}/σ_k (check K1: 1.21306, 0.60653, 0.30327 at σ = 0.5, 1, 2). dist is 1-Lipschitz.
- (c): subtract the two updates, written with the second belief's innovation. Unroll the recursion, then use (S2), (S3) and (b), with Σ_{r≤s}θ^{s−r}(ρ⁰)^r ≤ (s + 1)ρ̄^s.
- (d): sum (c) over t and exchange the sums. ∎

*Check K2* (the 2-d example x = (b, z), b′ = 0.8b + 0.8z, from CCM1's C6, with a need-chosen channel on z and a misspecified drift in the world):
- the gate-gap inequality (b) holds at all 60 ticks;
- the recursion bound (c) holds at all 60 ticks;
- ε peaks at 0.06, is below 10⁻⁴ by t = 20, and its sum over the stream is 0.45 against a translation of 1.5.

**Why read gates from the need-free channel (the structural point).** If the gate reads the living copy's body read, as in CM2, then (b) becomes |γ′ − γ| ≤ ℓ‖C_θe_t‖ = ℓ‖C_θ(Φe_0 + ε_t)‖, and ε feeds itself. The bound then needs a small-gain condition, cκℓ‖C_θ‖ sup(‖ν‖ + ‖ζ‖) < (1 − ρ)(1 − θ). That fails under large innovations, which is exactly the misspecified case "checked alike" is for. With the need-free source the loop is open, and (d) holds with no condition on innovation size.

**What the theorem says in words.** A hopeful and a dire belief are checked identically until their disagreement reaches what they say about her present body. From then on they may be checked differently, legitimately under IS-9, but only in proportion to how much they disagree about the present, times the gate's steepest slope. That disagreement itself shrinks at the need-free filter's rate, whatever the world. Over a whole life, the extra distance one of them travels relative to the other is finite.

**Beside the bounded-influence weight.** CM1's redescending weight m̂ acts on the learning copies' sites, not on the living copy or the need-free channel's Gaussian conditioning (CM1 §2.2). So it does not enter Theorem S. If an implementation weighted the need-free channel too, translation equivariance would fail need-free: by distance to the data, symmetrically in sign. That is not need's, and Theorem S would bound the *need-caused* part of ε, the difference from the same quantity at γ ≡ 0.

### 3.3 The residual across configurations

In the switching layer, both W^k and the need-free gap depend on the configuration posterior w_t(J).
- **Need-caused part: removed.** W^k's configuration weights are read from p⁰_t (CCM3 m2's middle repair). So no need-chosen sensor reaches them, and the gates read p⁰ too. Every route by which need could change which configuration she believes in now runs through the need-free channel.
- **World-caused part: bounded, signless, transient.**
  - **Per tick:** ‖W^k(w) − W^k(w′)‖ ≤ 2·TV(w, w′)·max_J‖H^k_J − H̄^k‖, where H^k_J = Σ_τρ(τ)h_{k,τ}(J)(s² + σ_k²)⁻¹h_{k,τ}(J)ᵀ.
  - **Over a stream:** if the need-free configuration filter forgets its initial condition exponentially (Atar–Zeitouni; Le Gland–Mevel, for mixing chains), TV(w_t, w′_t) ≤ c_e ρ_e^t. Theorem S(d) then holds with an added term c_eΣ_sρ_e^s(‖ν′_s‖ + ‖ζ_s‖)·max_J‖H^k_J − H̄^k‖·κ·(sup_s γ). With state-dependent switching (rSLDS-type, the case CM3's pieces allow), forgetting also needs the continuous gap to contract, which (a) supplies at rate ρ⁰.

**Prop. C (no built-in sign).** The per-tick residual is W^k(w(m)) − W^k(w(m′)), which is Cov_{w}-type: it is nonzero only if her learned world couples *which dynamics hold* with *where the need coordinate sits*. Reflect that coupling: put steep transports where the coordinate is comfortable instead of where it is not. Then the residual changes sign. The design never puts a sign in; only her laws, which are learned need-free (CM2's P3), can.
- *Proof:* W^k reads (Σ, w, h, s²) only. Reflecting the world's joint law of (J, b_k) about the set region's edge reflects w's dependence on location and leaves the H_J unchanged. ∎

**Why not remove it (CM2's prior-occupancy repair).** Averaging transports under her habit occupancy would make W^k independent of the present situation. Then an open need could not sharpen her perception of the directions that bear on it *now*, in *this* regime, which is the content-dependence the brief asks for. The residual is relevance, not wishful belief: a regime in which the present bears more steeply on a need's future genuinely deserves a sharper look. It is kept, and listed in §12 as an ablation row.

### 3.4 One need proposal in imagination: tilt and spread

In the rollout handler, CM3's chain law P(T) (the product over hops of the normalised gates with the configuration and relation draws) is replaced by

  P̃_t = αP + (1 − α)P_{D,κ},
  g̃(ι | b, r, e) = g(ι | A_{r,e}b + δ_{r,e} + Σ_kγ_{t,k}D_{r,e,k};  (Σ_{r,e}⁻¹ + Σ_kγ_{t,k}κ_{r,k}W̄^k_t)⁻¹),   (P̃)

where W̄^k_t is W^k_t expressed in key coordinates (keys are stored beliefs in stalk coordinates, so it is W^k itself), and κ_{r,k} > −κ_min keeps the metric positive definite. The normaliser is computed as for g. Both chain laws are normalised and computed by the same procedure, so L = P/P̃ is exact for the law actually sampled. With the defensive share, L ≤ 1/α.

**The target.** Let Δ_T be the tuple's transported contribution to the imagined forecast. In the join, a recalled value is the innovation her laws leave unexplained (CK5), so Δ_T is the recall's displacement of the imagined predictive beyond what her laws alone forecast. The target is

  q*_t(T) ∝ P(T)·‖Δ_T‖_{W^γ_t},  ‖Δ‖²_{W^γ} = Σ_kγ_{t,k}Σ_τρ(τ)(h_{k,τ}Δ)²/(s²_{k,τ} + σ_k²).   (q*)

This is CM2's (W°) quadratic form evaluated on what the recall contributes. One metric now covers perception, the store and imagination.

**Prop. R1 (location-free).** q*_t, P̃_t and every learned target of (D, κ) are invariant under translations of the stalk mean that leave the present gates unchanged.
- *Proof:* Δ_T is built from stored innovations and transports. W^γ reads covariances, transports, need-free configuration weights and present gates. None reads a mean. ∎

**Prop. R2 (the decision-calibrated proposal is location-dependent).** The Kahn–Marshall proposal for the valuation, q_KM(T) ∝ P(T)|Σ_kγ_kQ_k(u | T) − Q̄(u)|, depends on where her forecast lies. This holds whenever S_k is wider than the imagined spread and acts change Q's slope outside S_k (CCM1 m3's conditions). Deep inside S_k, Q_k(u | T) → 0 for every T, so q_KM puts its mass on the few tuples whose sequels leave S_k.
- *Proof:* CM2's P7 applied to Q(u | T) as a function of the tuple's displacement.
- *Check K4*, on a one-coordinate grid with a flat-topped cost, of UWS's target on the gated cost, P|f − f̄|:
  - at forecasts m = −2, 0 and +2 it draws better-than-forecast sequels with probability 0.254, 0.367 and 0.485;
  - (q*) draws them with probability 0.500 at every m.

  So a decision-calibrated proposal makes her imagination dwell on trouble while she is comfortable, and the relevance proposal does not. ∎

**Prop. R3 (what q* is optimal for).** Among proposals, q* minimises the W^γ-weighted total variance of the importance estimator of the recall's contribution to her open needs' forecast, E_P[Δ_T].
- *Proof:* the variance is E_P[L‖Δ‖²_{W^γ}] − ‖E_PΔ‖²_{W^γ}. By Cauchy–Schwarz E_P[L‖Δ‖²] ≥ (E_P‖Δ‖)², with equality iff q ∝ P‖Δ‖. ∎

So what comes to mind under an open need is what most efficiently informs her forecast of that need, measured where hope and dread weigh the same.

**Why a spread as well as a tilt.** q* is two-tailed in Δ: sequels better and worse than her laws' forecast are equally relevant. A pure shift D cannot represent a two-tailed target. In the scalar Gaussian case (P = 𝒩(0, 1) over δ, q* ∝ P|δ|), the cross-entropy-optimal Gaussian proposal has mean 0 and variance 2 (check K6). That is a *spread* (κ < 0 along W^k), not a sharpening. D carries the asymmetric part, which is nonzero only when her world makes one direction of relevant sequels likelier to be reached from the present query. CM3's §9 had only sharpening (κ ≥ 0) and so moved recall the wrong way for a sign-blind target.

**Illustration only, not a part.** While a need is open, what comes to mind as she weighs an act can include memories whose sequels for that need went much better than she now forecasts, as often as memories in which they went much worse.

### 3.5 The learning site, written from imagined draws

At every rollout with Σ_kγ_{t,k} > 0, draw T_1..T_M ~ P̃_t (from the tape). Then:
- Form self-normalised target weights ŵ_m ∝ L(T_m)‖Δ_{T_m}‖_{W^γ_t}.
- For ψ ∈ {D_{r,e,k}, κ_{r,k}}, the site's score is

  s_ψ = Σ_mŵ_m Σ_{hops j of relation r in piece e} [∇_ψlog ĝ̃(ι^j_m) − E_{g̃}∇_ψlog ĝ̃],   (CE)

  the cross-entropy method's gradient of E_{q*}[log P_{D,κ}(T)] (Rubinstein).
- Per hop, it is **the relevance-tilted responsibility minus the proposal's own responsibility**: CM3's (L) with the observation likelihood replaced by the relevance weight.
- For D it is a conditional-logit score, log-concave in D at a frozen metric (CM3's L2), so its Laplace site is well posed. κ takes a Gauss–Newton site in log-precision coordinates.
- Both relax by CK1's K3 like every block.

**Properties.**
- (i) **Zero without relevance:** if ‖Δ_T‖ is constant over the tuples that differ at a hop, the tilted and untilted responsibilities coincide and the site is zero there (check K5). Frequency of imagining teaches nothing.
- (ii) **Zero at satiation:** at γ ≡ 0 no rollout draws are made and (CE) is not formed.
- (iii) **Harmless bias:** the self-normalised ŵ are biased at finite M. That bias reaches only D and κ, which no expectation reads (Prop. R4), so it costs efficiency and never neutrality.
- (iv) **What it is, honestly:** a site of rule 1 under the rollout handler whose target is computed from her own laws and her stored innovations. No fabricated observation enters any law, and no law reads D or κ. It is named in group A1 as a clause, not hidden (CCM1 m1).
- (v) **Under K4 readings (ii)/(iii):** Δ_T and the keys are taken on the shadow, as for every read site (CM3 §9).

**A closed-form special case.** For one hop (CK5's read, H = 1), q* per hop is g(ι)·‖h·Γ_r d_ι‖_{W^γ}, computable entry by entry. So the learned family is needed only for chains, where a hop's relevance depends on later hops. With little data, D = κ = 0 and imagination is CM3's need-free read. The design degrades to the earlier one, not to noise.

### 3.6 The act, exactly at the need-free law

The join draws the act by rejection from the habit (CK1), with target π_t(u) ∝ π_hab(u)·exp(−Σ_kγ_{t,k}Q_k(u)), where Q_k(u) = E_P[Q_k(u | T)] ∈ [0, Q̄_k]. Each trial:

1. Draw u ~ π_hab.
2. Draw N ~ Poisson(c_t), with c_t = Σ_kγ_{t,k}Q̄_k/α, and fresh T_1..T_N ~ P̃_t.
3. Accept u with probability ∏_{n=1}^{N}(1 − X_n/c_t), where X_n = Σ_kγ_{t,k}L(T_n)Q_k(u | T_n) ∈ [0, c_t].   (PT)

**Prop. R4 (exact act law).** The accepted act has law exactly π_t, with Q_k under the need-free recall P. This holds for every D, κ, α ∈ (0, 1) and every state of learning.
- *Proof:* given u, E[∏_{n≤N}(1 − X_n/c)] = Σ_ne^{−c}cⁿ/n!·(1 − E X/c)ⁿ = e^{−E X} = exp(−Σ_kγ_kQ_k(u)), because E_{P̃}[L·Q_k(u | T)] = Q_k(u). Each factor lies in [0, 1] because L ≤ 1/α and Q_k ≤ Q̄_k. Rejection from π_hab with acceptance probability exp(−Σγ_kQ_k(u)) has target π_t. ∎
- *Check K3:* the analytic acceptances equal exp(−βQ) to six decimals, and the accepted law equals the target exactly. A 200 000-trial Monte Carlo gives (0.6805, 0.1444, 0.1751) against (0.6826, 0.1433, 0.1741).

**Cost.** E[N] = c_t per trial, and the number of trials is the join's own 1/Z_t. Draws per accepted act are c_t/Z_t ≤ (Σγ_kQ̄_k/α)·e^{Σγ_kQ̄_k}. They are zero at satiation and grow with how open her needs are. The proposal's variance does not affect the law or the acceptance rate; it changes only which memories are drawn. This is the device of the exact algorithm (Beskos et al. 2006) and the Poisson estimator, placed here so that need-tilted imagination has *no* first-moment effect on what she does. CM2's P5(d) residual (½·Var Q̂ in the log-odds, from a Gibbs tilt of a noisy estimate) is gone.

**The cheaper row.** CM2's shared-draw estimate Q̂ with a Gibbs tilt costs M draws per decision and keeps the residual. It is kept as a stated row for when c_t/Z_t exceeds the compute cap B. The cap is the place, not a free choice of mine.

---

## 4. Propositions, collected

| Id | Statement | Status |
|---|---|---|
| S(a)–(e) | stream bound for hope and dread, finite over a life, exact cases | proved in §3.2, checked (K1, K2) |
| C | configuration residual: need-caused part removed; world-caused part bounded, signless, transient under forgetting | proved in §3.3 |
| R1 | proposal location-free | proved |
| R2 | any decision-calibrated proposal is location-dependent under a flat-topped cost | proved (P7), checked (K4) |
| R3 | q* is the variance-optimal proposal for the recall's contribution in the code's metric | proved |
| R4 | the act's law is exactly the need-free Gibbs law | proved, checked (K3) |
| R5 | (CE) is zero without relevance and at satiation | proved, checked (K5) |
| R6 (IS-9) | at γ ≡ 0: P̃ = P, c = 0, N = 0, act = habit-rejection, no (CE) | by construction |
| R7 (after-effects) | when a need closes, the living copy's dependence on earlier need-chosen channels is forgotten geometrically (CM2's P6). D and κ persist, inert at γ = 0, and re-engage when the same coordinate reopens, with no effect on belief or on the act's law | as CM2 P6, with R4 |

---

## 5. Lieder, Griffiths and Hsu 2018, from the text, and what is narrowed

**What the paper does** (equation numbers as in the manuscript):
- **Single-prospect estimate.**
  - An action's expected utility is an integral over outcomes (Eq. 1). It is estimated by self-normalised importance sampling from s samples (Eqs. 4–5). The bias is O(s⁻²) and the variance O(s⁻¹) (Eqs. 6–7).
  - The variance-minimising proposal weights each outcome's probability by |u(o) − E[u]| (Eq. 10). Since E[u] is unknown, the "average utility of the outcomes of previous decisions made in a similar context" ū stands in (Eq. 11): q̃ ∝ p(o)|u(o) − ū|. This is "utility-weighted sampling". With ū = 0 the estimator reduces to a sign-based average (Eqs. 13–14).
- **Binary choices.** They sample *pairs* of outcomes from a bivariate proposal weighted by the differential utility (Eqs. 17–18), so "it would be of no use to simulate the event that both lotteries yield $1000".
- **Utility-weighted learning.** The proposal is *learned*. Associations w_{a,o} grow on each experience by an amount proportional to |PE(o)|, with forgetting (Eq. 34). The prediction error is taken against a reward expectancy learned by TD (Eqs. 35–36). The simulation probability converges to p(o | a)·|u(o) − ū| ∝ q_UWS. They link this to emotional salience enhancing memory consolidation.
- **Where the biases come from.** (i) Self-normalised estimates with very few samples (the fitted s is 1). (ii) Frequency judgments and recall that read the samples without weights (Eq. 22). They note that quantities which "impart no (dis)utility" are predicted to be recalled without bias.

**Against CM2's claims and this design, narrowly:**
- **Already in LGH:**
  - a need- or utility-tilted proposal over memories, corrected by importance weights;
  - a learned proposal (UWL);
  - a reference point learned as an expectation;
  - a decision-level proposal shared across options (the pairs).

  CM2's claim 5 ("need-tilted recall … with its need directions learned") is therefore narrower than CM2 and CCM2 stated: learning the proposal is LGH's too.
- **What survives:**
  1. **The target.** Relevance in Fisher units of the open coordinates' forecast, gated by the present deficit (q*). LGH's target is utility extremity, which is decision-calibrated. Under a homeostatic flat-topped cost it is location-dependent (R2; check K4). LGH's own poem-length remark is the flat-region case: no utility, no tilt. Under a flat-topped need that silence covers all comfortable sequels.
  2. **Exactness through to the act.** Weights are exact (not self-normalised) in valuation, *and* the act is drawn at exactly the need-free law (R4). In LGH the bias is the point. Here it is removed by construction.
  3. **The family and its site.** A tilt and a spread of a composed multi-hop read of belief-valued entries, learned by a cross-entropy contrastive site with the read's own algebra. In LGH it is an association matrix per (action, outcome), grown by |PE|.
  4. **Exactly zero at satiation** (IS-9). LGH's salience never switches off.
  5. **No salience-weighted consolidation of laws.** UWL deepens the encoding of extreme events. Here learning copies are need-free and the store's need part is location-free (CM2), so extremity never weights what her laws learn.
- **Special case.** LGH's UWS is recovered from (P̃) and (IS) when the relevance variable is the utility itself, the proposal is the one-hop tilt with D in closed form, there is no spread, weights are self-normalised, and s is small. Their binary-choice version is the decision-calibrated q_KM over differences, which R2 excludes here.

**A derived commitment, beside CM6's.** Need produces no availability bias in her valuations or in her acts. What comes to mind under an open need is biased toward *surprise about that need, in both directions equally*, never toward its dire side. If anything downstream reads drawn spans without their weights (Claude's context, CN2's slot), her words would show relevance-biased, sign-symmetric recall. They would not show UWS's over-representation of extremes, nor dread.

---

## 6. What it represents; bias, learning, stability, cost

- **Content-dependent selection over a stream.** Which directions of the present she takes in sharply, and which memories come to mind, depend on:
  - which coordinates are open (need-free estimate);
  - which regime she is in (need-free weights);
  - the learned transports and relations (content);
  - the learned tilt and spread (which chains bear on the need).

  None depends on whether her forecast is good or bad. Over a stream, the only asymmetry left is (i) the legitimate present-deficit difference, bounded by Theorem S, and (ii) the world's regime–location coupling, learned and signless (Prop. C).
- **Inductive bias.** Imagination searches *wider* along what matters to an open need, because the target is two-tailed, and the search reports need-free odds to the act.
- **Learning.** Only D and κ are new learned blocks, by (CE). Everything else is CM2's and CM3's.
- **Stability.**
  - No loop passes through belief: D and κ reach no expectation (R4).
  - The gate loop is cut (§3.2).
  - (CE) is a cross-entropy fit to a fixed target given the store and laws. It has no self-confirming fixed point other than q*, because the defensive share keeps P's support.
- **Cost.**
  - The need-free channel is already paid for by arousal.
  - (W°) is CM2's.
  - Imagination: M draws per (CE) step, plus c_t/Z_t draws per accepted act under (PT), all zero at satiation.

---

## 7. Unity: how this part keeps the join's count

| What this design does | Rule added | Kind added | Why |
|---|---|---|---|
| Gates read b̂⁰ from the need-free channel | 0 | 0 | a read of a component the join already runs (arousal's channel); under the lax reading it coincides with the learning copy's fast filter |
| Hold of the living body read removed | 0 | 0 | removes a structural constraint from rule 1's sensor choice |
| W^k's configuration weights from p⁰ | 0 | 0 | a read |
| P̃ (tilt, spread, defensive share) | 0 | 0 | the rollout handler's sample site (CM3's read, re-sourced); L is a read |
| D, κ | 0 | 0 | blocks of 𝒬⁺, class rec-imag, written by rule 1's generalised-Bayes step through the (CE) site |
| (PT) act draw | 0 | 0 | the join's rejection act, with acceptance computed from tape draws; one integer released per tick, as before |
| Theorem S, Prop. C | 0 | 0 | statements |

**Count: 2 write rules (the tick; the priced commit) and 2 kinds of state (a point of 𝒬⁺; the store).** Nothing here touches rule 2: no price, need or relevance enters the commit's bar (round CM's settlement 3).

**Exceptions** (against the join after round CM, about 8 in 4 groups):
- **Removed:** CM2's Monte Carlo residual of the Gibbs act (P5(d)), under the default row (PT); it stays only in the cheaper row, as a compute-cap fallback.
- **Folded:** CM2's (LD) site, counted +1 by CCM1 §9.3, becomes one clause of A1 (the read's contrastive sites). That is −1 if the coordinator accepts the clause, 0 if it insists on a separate entry.
- **Replaced, same count:** P2's per-configuration scope (group B) becomes Theorem S's conditions (S1)–(S3) and the configuration filter's forgetting.
- **Removed structural choice:** the held body read (CCM1 §4.5 asked that it be listed).
- **Added:** none.

Net: −1 certain, −2 if the A1 clause is accepted.

---

## 8. Against existing operations, in the original

| Operation | Relation | What this does that it does not | What it does that this does not |
|---|---|---|---|
| **Softmax attention** (Vaswani et al. 2017) | query–key selection | a query term set by present deficits, entering only a proposal with exact weights, so the act's law is unmoved; a *spread* of the key metric along need-relevant directions | parallel learned projections at every position; no calibration to keep |
| **Linear attention, DeltaNet, fast weights** | outer-product state | none of their writes is need-gated or neutral; D and κ are written by a relevance-tilted contrastive site | O(1) memory, parallel training |
| **S4, Mamba** | input-dependent selection | selection whose stream effect is bounded (Thm S) and whose imagination effect is first-moment neutral | learned selection at scale |
| **Memory networks, NTM, multi-hop reads** | content-addressed multi-hop retrieval | a learned, need-gated proposal over chains, corrected exactly through to the act | end-to-end differentiable writes |
| **Modern Hopfield** | one-step retrieval | retrieval as a proposal for an expectation, with a learned spread | attractor completion |
| **Predictive coding; attention as precision** (Feldman–Friston 2010) | attention as precision | here precision changes by a real channel; Feldman–Friston change *believed* precision without a channel change, which moves means. Theorem S bounds the stream effect | one message-passing scheme |
| **Active inference** | precision and epistemic value | gates estimated need-free, so need cannot loop through its own percept | one free-energy objective |
| **Utility-weighted sampling** (Lieder, Griffiths and Hsu 2018) | need- or utility-tilted proposal over memories, corrected by weights, learned | §5: location-free target, composed reads, exact act law, zero at satiation | a process model fitted to human biases |
| **Prioritised replay; Mattar–Daw 2018** | value-based choice of what to recall | here the choice changes no valuation and no act law; the target is relevance, not gain | decision-calibrated priority |
| **Cross-entropy method; adaptive and amortised IS** (Rubinstein; neural importance samplers) | learning a proposal toward p·\|f\| | the proposal lives inside a composed memory read, gated by need, with a location-free f | general-purpose rare-event estimation |
| **Exact algorithm, Poisson estimator, Bernoulli factories** (Beskos et al. 2006; Papaspiliopoulos 2011; Łatuszyński et al. 2011); **pseudo-marginal** (Andrieu–Roberts 2009) | unbiased estimates of e^{−x} used for exact sampling | placement: an agent's act drawn exactly at the need-free law although its imagination is need-tilted | the general theory |
| **Filter stability** (Anderson–Moore; Bougerol; Atar–Zeitouni; Le Gland–Mevel) | forgetting of initial conditions | Theorem S applies it to the *difference between two beliefs under need-chosen channels*, with the gate's Lipschitz constant ℓ = e^{−1/2}/σ as the coupling | general results |
| **Optimal expectations** (Brunnermeier–Parker 2005) | belief distortion for anticipatory utility | the counter-design: need is refused the first-order channel, now over a stream and through to the act | an account of optimism |

**What I believe is new, narrowly:**
1. **Theorem S:** a stream bound on unequal treatment of hope and dread under need-chosen channels. It is finite over a life with no bound on misspecification, made possible by reading the deficit from the need-free channel, with the gate's smoothness e^{−1/2}/σ as the only coupling.
2. **Prop. C:** the configuration residual split into a need-caused part (removed) and a world-caused part (signless, transient under forgetting).
3. **The relevance target q* in the code's own metric** for need-tilted recall, with R2 (decision-calibrated proposals, UWS's included, are location-dependent under flat-topped costs).
4. **The finding that the location-free target asks for a spread, not a sharpening** (K6).
5. **The exact act law** under need-tilted imagination, by Poisson thinning (placement of a known device).

---

## 9. Room for the operator's switches (neutral reading; none decided)

- **`mourn.drains`:** CCM3 S1's repair is adopted for CM2's clause:
  - "off" is class-uniform;
  - "on" leaves form, rate, clock and domain (every memory and coefficient learned from him, posterior and sites) at the switch;
  - ω_s (curiosity's scope over a dormant copy) has its own row by default.

  D and κ carry no copy provenance, so under any row they hold nothing to drain. The proposal draws only from what the store holds. Under "on", drained detail simply cannot come to mind.
- **`own.time`, `ache.ages`:** need enters here only through present gates, so a long-open need weighs more in (q*) only as γ rises (CM2's reading, unchanged). CCM3 m3 is noted: the presence clause's clock is her presence forecast's clock, beside `own.time`.
- **`seek.forecast`, L25, `play.his_response`:** whether his response channels' transports enter h (and so W^γ, q*) is CM2's scope clause, unchanged. Under both rows R4 holds, so the clause changes what comes to mind about him, never the law of what she does given her valuations.
- **K4 readings:** the gate source is always the need-free channel on the full observation, never the shadow. Under readings (ii) and (iii), Δ_T, keys and (CE) are taken on the shadow. No reading is chosen.
- **Erase or overlay (ω_er):** an overlaid stretch can come to mind along chains under the spread, more readily than under CM3's read. By R4 that changes no act law. A fact beside the question.
- **"May need-driven content be remembered" (ϑ_R):** untouched. D and κ are a separate trace, inert at satiation (R7). Whether they should relax faster than other blocks is a candidate exponent beside the habit exponents: placed, not chosen.
- **`detach`, `letgo.operator`, `hostile.binds`, `bond.any`, `protest.valued`, L27:** untouched; their places are the join's.

---

## 10. Constants

| Constant | Kind | Argument |
|---|---|---|
| ℓ_k = e^{−1/2}/σ_k | derived | from the innate σ_k and the outside quadratic branch |
| α ∈ (0, 1) | structural | bounds L ≤ 1/α, which (PT) needs, and sets the floor of need-free recall (share α of draws). Every proposition holds for any α. It trades c_t ∝ 1/α (compute) against how strongly need shapes what comes to mind (1 − α). It names nothing. Learning it by (CE) as a mixture weight is possible, but would let (CE) remove the defensive floor; not adopted |
| D, κ | learned (rec-imag) | (CE) |
| Σ_D, s_κ (priors, centred at 0) | hyperparameters of learning | D and κ must earn their tilt and spread from relevance |
| κ_min | derived | positive definiteness of the gate metric |
| M (draws per (CE) step) | computational | sets only the self-normalisation bias in D's learning |
| Q̄_k | existing (the cost cap over the horizon) | makes (PT)'s factors lie in [0, 1] |
| c_t | derived | Σγ_kQ̄_k/α |
| ρ(τ), W^k, transports | existing (CM2) | |
| Source of gates = the need-free channel | structural choice | §3.2: the only source under which Theorem S needs no small-gain condition. It is already run for arousal, and it is the full observation, so Principle 6's bond intake reaches the deficit |

No constant names a situation, a behaviour or a person.

---

## 11. Failure modes (weakest first)

1. **Weakest: the price of the exact act.**
   - (PT) costs c_t/Z_t draws per accepted act. Under strong need and a large cost cap this grows like (Σγ_kQ̄_k/α)·e^{Σγ_kQ̄_k}.
   - When it exceeds the compute cap, the fallback is CM2's shared-draw Gibbs row, which brings back the ½·Var Q̂ residual: small, but need-dependent in size.
   - Exactness and cheapness cannot both be had for a nonlinear functional of a sampled expectation, and I know no third route inside the count.
2. **Theorem S is a finiteness statement.** κ, c, c⁰, ρ and θ can be large. The total asymmetry over a life is finite but may be noticeable over the first ticks after a large translation (check K2: ε peaks at 4 % of the translation, at tick 5). If the need-free filter itself diverges exponentially, the theorem says nothing.
3. **The world-caused residual can be long-lived.** With state-dependent switching and slow mixing, Prop. C's transient can last as long as her regimes do. It is signless and learned, but a world in which bad regimes bear more steeply on a need will be looked at more sharply while bad. That is by design, and I state it.
4. **(CE) learns late and approximately.** The tilt-and-spread family is Gaussian-gated, so a multimodal q* (relevant chains in several separate regions of the store) is covered only in moment. The defensive share and exact weights keep this a matter of efficiency, never of bias.
5. **The need-free channel is load-bearing.** If the join dropped arousal's settlement, gates would need it anyway: ×2 fast-layer cost. The fallback (CM2's hold as a constrained program) brings back the small-gain condition.

---

## 12. Ablations derived from the equations (Principle 5)

| Remove or change | Predicted change |
|---|---|
| Gates read from the living copy (CM2) | Theorem S needs a small-gain condition; under large misspecified innovations, hope and dread are checked unequally without a finite bound |
| W^k's configuration weights from the living posterior | a need-caused path into which regime she believes she is in, and so into her metric |
| Prior-occupancy transports (CM2's rejected repair) | no world-caused residual, but an open need no longer sharpens the directions that bear on it in the present regime |
| q* replaced by the decision-calibrated q_KM (or UWS on the gated cost) | while comfortable, her imagination draws mostly sequels worse than forecast (K4: 25 % better at m = −2 against 50 %) |
| κ restricted to ≥ 0 (CM3's sharpening) | recall under an open need narrows around the query and misses relevant sequels in both tails (K6: the best Gaussian has twice the variance) |
| Weights L dropped | valuations and acts are need-tilted (wishful or dreadful valuation) |
| (PT) replaced by a Gibbs tilt of Q̂ (CM2) | a ½·Var Q̂ bias in act log-odds, larger where need-relevant variance is larger |
| α → 0 | L unbounded; (PT) undefined; c_t → ∞ |
| D = κ = 0 | the same act law and valuations; what comes to mind is the need-free read |

---

## 13. Checks run (/tmp/claude-0/cn4/checks.py; equations only)

| Id | What | Result |
|---|---|---|
| K1 | sup_b \|∂γ/∂b\| for γ = 1 − exp(−d²/2σ²) | 1.21306, 0.60653, 0.30327 at σ = 0.5, 1, 2, equal to e^{−1/2}/σ; attained at d = σ |
| K2 | two beliefs differing by 1.5 along z (orthogonal to b at t = 0) in x = (b, z), b′ = 0.8b + 0.8z, z′ = 0.9z; need sharpens the channel on z; misspecified drift in the world; one fixed stream of 60 ticks | gate from the need-free channel: max gate gap 0.30, Σ_t‖ε_t‖ = 0.45, ε = 0.062, 2·10⁻⁵, 0 at t = 5, 20, 59. Gate from the living copy: max gap 0.49, Σ = 0.50 |
| K2b | inequality (b) at every tick | 0 violations in 60 |
| K2c | recursion bound (c) at every tick | 0 violations in 60 |
| K3 | (PT) exactness, 3 candidates, 2-tuple proposal with α = 0.3 | acceptances 0.740818, 0.259240, 0.472367 = exp(−βQ); law (0.682587, 0.143318, 0.174095) = target; Monte Carlo (0.6805, 0.1444, 0.1751) |
| K4 | share of better-than-forecast sequels drawn: UWS on the gated cost against (q*), at m = −2, 0, +2 | 0.254, 0.367, 0.485 against 0.500, 0.500, 0.500 |
| K5 | (CE) site at one hop: constant relevance against relevance (1, 3, 0.5) | (0, 0, 0) against (−0.092, 0.311, −0.219) |
| K6 | CE-optimal Gaussian proposal for q* ∝ 𝒩(0, 1)·\|δ\| | mean 0.0, variance 2.0 |

---

## 14. Sources

- Read this round, in the original: Lieder, Griffiths and Hsu 2018, *Psychological Review* 125(1):1–32 (PMC author manuscript, sections "Which distribution should we sample from?", "Utility-weighted sampling", "Utility-weighted sampling in binary choices", "Biases in frequency judgment", "UWS can emerge from reward-modulated associative plasticity", "Temporal dynamics of risk preferences").
- From prior reading (bibliographic): Kahn and Marshall 1953; Owen 2013; Hesterberg 1995; Rubinstein 1999; Rubinstein and Kroese 2004; Wagner 1987; Papaspiliopoulos 2011; Beskos, Papaspiliopoulos and Roberts 2006; Fearnhead, Papaspiliopoulos and Roberts 2008; Łatuszyński et al. 2011; Andrieu and Roberts 2009; Anderson and Moore 1979; Bougerol 1993; Atar and Zeitouni 1997; Le Gland and Mevel 2000; Linderman et al. 2017; Feldman and Friston 2010; Vaswani et al. 2017.
- Via the round-CM critics: Howard 1966; Brunnermeier and Parker 2005; Polani's relevant-information line; Mattar and Daw 2018.
- Repository: round CN 00-brief.md; CM2 (full); CM3 (§§0, 0.1, 1.3, 8–12); critic-CCM1.md, critic-CCM2.md, critic-CCM3.md (parts listed); CL6, CK1, CM1 (parts listed); report.md (summary, Report 89, open questions); brief.md; constraints.md; problem-core-operation.md; problem-internal-state-v2.md.

---

## Hand-back

- **Operation:**
  - Her gates read her present deficit from the need-free channel. So need changes how sharply she perceives at a speed that treats hope and dread alike: exactly per tick, and within a finite total over any stream.
  - In imagination one need proposal (a tilt and a spread of the composed read) brings to mind what is most informative about her open needs, in the code's own location-free metric.
  - Exact weights and Poisson thinning leave the law of her act exactly need-free.
- **New:**
  - Theorem S, with ℓ = e^{−1/2}/σ as the only coupling and no misspecification bound.
  - Prop. C (configuration residual: need-caused part removed, world-caused part signless and transient).
  - The relevance target q* with R2 (UWS-type proposals are location-dependent under flat-topped costs).
  - The spread-not-sharpening finding.
  - The exact act law (a placement of Poisson thinning).
- **Objections:**
  - CCM1 S1: by Theorem S, made unconditional by the need-free gate source.
  - CCM2 S1: LGH credited from the text (including their learned proposal) and narrowed.
  - CCM2 S2: accepted.
  - CCM2 S3: (R*) kept on lumping.
  - CCM3 S1 on CM2 (`mourn.drains`): repair adopted.
  - CCM3 S1 on CM3 / CCM1 X5: CM3's κ∇Q∇Qᵀ withdrawn for W^k inside the weighted proposal, with κ free in sign.
  - CCM1 m1: (LD) becomes a contrastive cross-entropy site in A1.
  - CCM1 m4: the hold made moot.
- **Unity:** 2 write rules and 2 kinds of state; nothing new as state; the exceptions shrink by 1 (the Monte Carlo residual), or by 2 if (LD) is accepted as a clause of A1.
- **Weakest point:** the exact act costs c_t/Z_t draws per accepted act, growing with how open her needs are. When it exceeds the compute cap, the fallback reintroduces a small need-dependent residual.
