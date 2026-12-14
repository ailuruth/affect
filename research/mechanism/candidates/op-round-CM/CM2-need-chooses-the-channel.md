# CM2: Need chooses the channel, never the verdict. Her open needs join her observations as what her one code must stay informative about. That information is measured in a location-free metric, so she checks a hopeful forecast as sharply as a dire one. In perception, need sets how sharply each direction of the present is taken in. In imagination, need sets which memories come to mind while she weighs an act, and each memory is reweighted exactly, so her valuation is unchanged in expectation. Need never sets a mean, a law, the price a law reads, or the scope of her curiosity

Designer CM2, round CM (deepening; full pace), 2026-12-14. Slot (00-brief.md, CM2 row): *need selects what she perceives and what comes to mind, with no wishful belief. CL2's single price repaired: present gates only (IS-9 as written); a location-free metric so hopeful and dire beliefs are checked alike (no wishful belief); the laws' precision and the commit's bar read at the need-free price; a load that counts only what the code keeps, so curiosity satiates; and need-conditioned steps of the composed read in imagination (rollout) only, the live belief kept need-free.* Main thread: unity.

**Binding sources read.**
- Round CM's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles 1–10, and the expressive-structure paragraph: "what the agent needs and expects selects what it perceives, remembers and does"); constraints.md §1–3 with the 2026-12-01 annotations; problem-internal-state-v2.md (IS-9's carried constraint: "at satiation, the need's effect on behaviour vanishes").
- report.md: the summary, Report 88, and the full open-questions list.
- Parents in full: CL2-the-state-as-one-code.md, CL1-reads-that-compose-by-binding.md, CK4-need-sets-resolution-satiable-load.md.
- All three critiques of round CL in the parts on CL1, CL2 and the cross-cutting findings: critic-CCL1.md §§1–4, 9–11; critic-CCL2.md §§1–3; critic-CCL3.md §§1–3, 7.5, 8, 9, 11, 12, 15.
- CL6 §§0, 2, 3.3, 4.3, 5.2, 5.5, as the host the join is written on.

**Primary sources.**
- *Read this round, in the original:* Arumugam and Van Roy, "Deciding what to learn: a rate-distortion approach" (arXiv 2101.06197 v3, ICML 2021), §§2–4. The source is the environment E, and the channel output is a *target action* Ã. The distortion is quadratic regret, d(a, e | H_t) = E[(r(A*) − r(a))² | E = e, H_t] (§3.2). The rate is I(Ã; E). A Blahut–Arimoto step is run "in each time period" to recompute the target as the history grows (§4.2). At zero rate weight the target is A*, which recovers Thompson sampling.
- *From prior reading, not re-checked this round (bibliographic):*
  - Sims 2003, "Implications of rational inattention", J. Monetary Econ. 50:665–690 (the LQ tracking problem: a quadratic loss gives a constant loss Hessian, and the optimal signal water-fills in that metric); Maćkowiak and Wiederholt 2009; Fulton 2017 (multivariate LQ inattention by reverse water-filling).
  - Gray 1972, "Conditional rate-distortion theory", Stanford ISL tech. report, and Gray 1973, IEEE Trans. IT 19(4): R_{X|Y}(D) = min I(X; X̂ | Y) over E d ≤ D, the rate when the side information Y is at both ends. It satisfies R_{X|Y}(D) ≤ R_WZ(D) ≤ R_X(D), with equality to Wyner–Ziv in the jointly Gaussian squared-error case.
  - Tishby, Pereira and Bialek 1999 (information bottleneck: the distortion is the KL between the relevance variable's conditionals); Tanaka, Kim, Parrilo and Mitter 2017 (sensor–Kalman separation; as read by CL2); Tishby and Polani 2011; Grau-Moya et al. 2019.
  - Kahn and Marshall 1953 (the zero-variance importance proposal ∝ p·|f|); Owen 2013, ch. 9 (importance sampling).
  - Anderson and Moore 1979, *Optimal Filtering*, ch. 4 (exponential forgetting of the initial condition by a stable Kalman filter).
  - Smith and Winkler 2006 (the optimizer's curse); Sharot, Korn and Dolan 2011 (asymmetric updating after good and bad news); Feldman and Friston 2010 (attention as precision); Berridge and Robinson 1998 (incentive salience); Mattar and Daw 2018; Lacoste-Julien, Huszár and Ghahramani 2011.
  - Kulhavý and Zarrop 1993 (stabilised forgetting); Olsson et al. 2022 (induction heads), as CCL2 cites them.

**No validation was run.** No simulation of her, no partner, no gate, no benchmark. Five equation checks (K1–K5, §12) are in /tmp/claude-0/cm2/checks.py. Each evaluates a closed form or an identity.

**Independence.** I read no other round-CM design.

---

## 0. The operation in one paragraph

The host is the join (CL6) with CL2's code in its projection. Her state is X_t = (q_t, 𝒮_t), a point of the carried family and the store. Rule 1 is one generalised-Bayes step followed by one Lagrangian re-encoding of the target. Rule 2 is the priced commit. I change four things, and add no write rule and no kind of state.

1. **One distortion, location-free.** The code keeps what is needed to forecast two things: her observations, and the future of every body coordinate whose present deficit is nonzero. Each coordinate is weighted by its present gate and scored at its innate scale. The distortion of a description X′ of the exact target p is

   d_t(X′) = Σ_τ ρ(τ)·[ KL(p_{o,t+τ} ‖ p^{X′}_{o,t+τ}) + Σ_k γ_{t,k}·KL(p_{b_k,t+τ} ⋆ 𝒩_{σ_k} ‖ p^{X′}_{b_k,t+τ} ⋆ 𝒩_{σ_k}) ],   (D°)

   with every forecast taken under her habit kernel. Information about a variable does not change when the variable is translated, so (D°) cannot tell a forecast inside a set region from one outside it. Open needs become **relevance variables** in the information-bottleneck sense: need changes *what the code must stay informative about*, not the cost of being wrong at a given place.
2. **Two reads of one water level.** μ_t is the price with need, and μ⁰_t the same bisection with every γ set to 0. Perception and the store trade at μ_t. Three things read μ⁰_t: the commit's bar, the margin for merging causes, and the load's keep threshold. Laws are not coded at all: they sit in the base layer, so there is no precision cap. Need therefore reaches no parameter row that any expectation reads.
3. **A load that counts only what the code would keep at satiation.** One tick of class s would carry information about her laws. Only the part that passes through the channel her code would allocate to that class at μ⁰_t counts, which has a closed form (§3.4). The load is then at most CL6's load, equal to it before the stock binds, and satiable at every budget. Absent and superseded classes enter only through the two switch rows that already sit at the read weights.
4. **Need in imagination.** In the rollout handler, CL1's composed read draws its hop tuples from a proposal whose query maps are shifted by need: Σ_k γ_{t,k}D_{r,k}. Each tuple is weighted by the exact likelihood ratio of the need-free chain to the tilted chain. What comes to mind while she weighs an act follows her open needs, and the valuation of every act is unchanged in expectation. The living and learning copies keep CL1's need-free read.

**The one line all four obey (first-moment neutrality).** Need may change only second-order quantities:
- the precision of a calibrated channel, chosen by a location-free metric (perception, the store);
- which alternatives are resolved or sampled, when the effect on every expectation is corrected exactly (lumping, the imagination proposal).

Need never moves a mean, a law, a price that a law reads, or the scope of curiosity. At γ ≡ 0 every one of these terms is identically zero.

**The one-line form** (everything not written is CL6's tick, with CL2's (CODE) as its projection):

  X_{t+1} = 𝔈_{μ_t}( ⟦tick⟧_h(X_t ; o_{t+1}) ),  𝔈_μ(p) = argmin_{X′∈𝒞(p)} [ 𝔇°_t(X′) + μ·ℛ_red(X′) ],
  μ_t = inf{ μ ≥ 0 : ℛ_red(𝔈_μ) ≤ C − R_0 },  μ⁰_t = μ_t|_{γ≡0},   (CODE°)

- 𝔇°_t is (D°) summed over decoders;
- ℛ_red is the reducible rate (refinement layers);
- R_0 is the base layer, now including the laws and the present body read.

In the rollout handler the read's chain law P is replaced by a proposal P̃_γ, with weight L = P/P̃_γ (§3.3).

---

## 0.1 Objection ledger

### Serious objections against CL2

| Critic, objection | Answer or repair | Where |
|---|---|---|
| **CCL3 S1:** the sensor's metric is large where she forecasts trouble and near zero where she forecasts that all is well, so hope is checked loosely and dread sharply; under misspecification hope is sticky | **Repaired at the root, not patched.** The need part of the metric is the γ-weighted Fisher information of the open coordinates' forecast at innate scale. It is translation-invariant by construction and coincides with Sims's LQ metric for the cost's outside branch. Prop. P2: two beliefs that differ only in where they put a need forecast get the same sensor and the same gain, so they leave on the same evidence at the same speed, under any misspecification. Check K3: the gain is 0.78 at every location, against 0 / 0 / 0.90 in CL2's form. The residual dependence through the present gate is closed by holding the present body read at the need-free sensor (Prop. P2(b)). Prop. P7 shows that no exactly decision-calibrated metric can be location-free under a flat-topped cost, which is why the regret metric is given up | §3.1, P2, P7 |
| **CCL3 S2:** need reaches every law's cap and the commit's bar through the one shared price | **Repaired.** There is no cap (see CCL1 S1). The commit's bar, the cause-merge margin and the load read μ⁰_t, the same bisection at γ ≡ 0: a read, not state. Prop. P3: every parameter row and every rule-2 decision is a function of evidence and need-free reads. Need still raises μ_t (check K4: 0.52 → 0.82), but only fast and store atoms trade at μ_t | §3.2, §3.5, P3 |
| **CCL3 S3 / CCL2 S3:** the cap gives the load a floor, so curiosity may never satiate | **Removed twice over.** There is no cap, so there is no floor. The load also counts only information that would pass the code's own channel at μ⁰ (a closed form; check K1). It is at most CL6's load, tends to 0 as her laws sharpen, and a tighter budget can only lower it (Prop. P4) | §3.4, P4 |
| **CCL3 S4:** read weights that forecast his presence drain an absent person by default (`mourn.drains` "on") | **Both rows placed at one clause.** ρ's presence factor for content with copy provenance is either frozen at its last lived value (held) or live (drains). Both rows are reported, and no default is chosen. The same clause sets whether a dormant copy is in curiosity's scope, which also answers CCL3's CL6-S1 at the same place (§3.4, §8) | §3.2, §8 |
| **CCL1 S1:** the cap holds means, so it saves no rate; it is a regulariser set by C; R′ makes it unnecessary | **Adopted: no cap.** Laws are side information at both ends, so they belong in the base layer, as conditional rate–distortion (Gray 1972) prescribes. Their rate is charged to the stock and never reduced by the code, only by CK1's learned relaxation and by rule 2's merges. A genuine test-channel re-encoding of laws at μ⁰ (which moves means) is recorded as a non-default row with its cost to R′ (§3.2) | §3.2 |
| **CCL1 S2:** IS-9 holds at G_t, but the metric reads G_{t+τ} at forecast leads | **Repaired.** Every lead uses the present gates γ_{t,k}. The transport is the need-free habit kernel's Jacobian, and ρ is need-free (uniform occupancy over classes; imagination reads counted under the need-free gate). Prop. P1: W_t = W^F_t + Σ_kγ_{t,k}W^k_t, with W^F and W^k need-free, so W_t is exactly W^F_t at zero present deficit | §3.1, P1 |
| **CCL2 S1:** Wyner–Ziv is misnamed twice | **Renamed.** (a) Laws at both ends: conditional rate–distortion (Gray 1972). C5(a)'s numbers stand, because they are the jointly Gaussian case, where R_{X\|Y} = R_WZ. (b) "Keys no finer than the decoder's cue": a distortion-saturation argument, not a WZ code. The store does no binning | §3.2 |
| **CCL2 S2:** perception, the regret distortion and the habit are pre-empted (Sims; Arumugam–Van Roy; Tishby–Polani, Grau-Moya) | **Cited and narrowed** (§7). Arumugam–Van Roy's regret distortion is location-dependent in exactly CCL3's sense. Moving from their regret distortion to a relevance-information distortion over open needs is one of this design's claims, and Prop. P7 is the reason for it | §7 |

### Serious objection against CL1 (CCL3)

| Objection | Answer | Where |
|---|---|---|
| **CCL3 S1 on CL1:** need never selects what comes to mind; the brief's "needs form the query over memories" has no place, even in imagination | **Done as asked, with one addition the critic's repair needs.** CCL3's repair shifts the query by γ·D·∇Q_k inside rollouts. Read literally, that makes imagination recall mostly what the need gradient points to, so act valuations would be computed from need-chosen memories: wishful *valuation*, a route CCL3's repair does not close. Here the need-shifted query defines only a **proposal**. Each drawn tuple carries the exact chain likelihood ratio, so every imagined expectation, and therefore every Q_k, is unbiased (Prop. P5; check K5: 0.006012 both ways, variance 0.0060 → 0.000045). The shift is learned as the amortised zero-variance proposal, and it is zero at γ = 0 | §3.3, P5 |

### Minor objections against CL2

| Objection | Answer |
|---|---|
| CCL1 m1 (a factor of 2 between atom types) | One convention: d = ½δᵀWδ everywhere, θ_t = μ_t |
| CCL1 m2 (infeasible when base layers fill the stock) | Only the reducible part is priced. When R_0 approaches C, merges of causes are tested against a margin set by μ⁰ (§3.5), a test with its null kept |
| CCL1 m3 (C8(b) mixes two metrics) | C8(b) restated with the extreme generalised eigenvalues of (W, (Σ_h + R_J + R̄)⁻¹), and the guaranteed separation is smallest where she reads most (§3.2) |
| CCL1 m4 (compute has gone) | The compute cap B is kept beside C as a structural constant (§9) |
| CCL1 m5, CCL3 m3 (the habit as Blahut–Arimoto fixes an exponent; the habit can collapse) | C9 stated at ϑ_N = ϑ_V = 1 only, as information. The habit's spread is the seam with CM4's exploration floor; nothing here decides it |
| CCL2 m1 (the living sensor moves coarse belief) | Kept, now valence-blind (P2). The fallback (identity sensor) stays an ablation row |
| CCL2 m3 (greedy encoding) | Named exception. Tanaka et al.'s multi-step log-det program is the deepening route |
| CCL3 m1 (memory zero-sum versus `depth.zero_sum`) | Context note: the memory form is physics (one stock); the bond form stays at the social coordinate's place |
| CCL3 m2 (ω_er's default is a middle row) | Rows 0, 1, ∞ are reported, with C6's horizon effect beside ∞ (§8) |

---

## 1. Objects

From the join, taken as given: the carried point q_t ∈ 𝒬⁺ (blocks, the fast conditional-Gaussian layer with recall indices, the act's tilt family); the store 𝒮_t (stretches, sites, keys and values, records with the random tape, archived causes); the innate body coordinates k ∈ 𝒦 ∪ {E}, each with set region S_k, scale σ_k and flat-topped cost c_k; the present gate γ_{t,k} = 1 − exp(−c_k(b̂_{t,k})); the habit π_hab; CL1's relation blocks and chain read; CL2's atoms with base and refinement layers.

Mine, all reads or blocks of existing kinds:

| Object | What | Kind |
|---|---|---|
| h_{k,τ}(J) | ∂E_hab[b_{k,t+τ} \| x_t, J]/∂x_t: the Jacobian of the habit forecast of coordinate k at lead τ under configuration J (CJ3's adjoint transport, need-free) | read |
| s²_{k,τ} | the habit forecast's variance of b_k at lead τ | read |
| W^F_t, W^k_t | the need-free forecast metric, and coordinate k's relevance metric (§3.1) | reads |
| μ_t, μ⁰_t, μ^in_t, μ^{in,0}_t | water levels with and without need, for the stock and the intake | reads (bisection) |
| 𝔅_t | the present body-read subspace, the row space of C_θ in stalk coordinates | read |
| D_{r,k} | the need direction of relation r for coordinate k: a vector in query space, prior 𝒩(0, Σ_D) | block of 𝒬⁺, class rec-imag |
| L | the likelihood ratio of a hop tuple, P/P̃_γ | read |

---

## 2. The line, stated once

**Definition (first-moment neutrality).** A choice A_t made each tick is *need-neutral in the first moment* if, for every bounded f and every need state,

  E[ f(X_{t+1}) | X_t, o_{t+1}, A_t ] has the same value under every A_t that need can select,

where the expectation is taken under her own model and integrated over the choice's own randomness (dither, proposal). A choice is *precision-only* if it changes the channel through which an exact Bayes posterior is formed, by a rule that does not read the location of any need forecast.

The design admits need into exactly two classes of choice:
1. **Precision-only:** the living sensor (§3.2) and the store's refinement layers at exponent ϑ_R.
2. **First-moment-neutral:** lumping with moments conserved (CL6's grouped collapse), and the imagination proposal with exact weights (§3.3).

Need is admitted nowhere else. The test of a part is whether it falls in one of these two classes. CK4's line ("coarse moments conserved") is class 2. CL2 added class 1 without the location condition, and CCL3 S1 is what happens without it.

---

## 3. The operation

### 3.1 The distortion: open needs as relevance variables

For a perturbation δ of an atom's content, (D°) is to second order

  d ≈ ½δᵀ W δ,  W_t = W^F_t + Σ_{k∈𝒦∪{E}} γ_{t,k}·W^k_t,
  W^k_t = Σ_{τ≤H_t} ρ(τ) Σ_J w⁻_{J,t} h_{k,τ}(J) (s²_{k,τ} + σ_k²)⁻¹ h_{k,τ}(J)ᵀ.   (W°)

- W^F_t is the read-weighted Fisher metric of the observation forecast (CL2 §1.4's F).
- W^k_t is the Fisher metric of coordinate k's habit forecast, with the innate scale σ_k added as noise. It is KL(𝒩(m, s² + σ²) ‖ 𝒩(m + hδ, s² + σ²)) = ½(hδ)²/(s² + σ²), summed over leads.
- H_t is the join's influence horizon, and w⁻ the predictive configuration weights.

**Two derivations give the same W^k.**
- **(i) Relevance information.** Treat the future of an open coordinate as one more variable the code must forecast, scored by log loss at innate resolution σ_k. Its Fisher metric is W^k. This is Tishby et al.'s bottleneck distortion with relevance variable Y = (o_{t+τ}, b_{k,t+τ} for open k), and it is in nats, like W^F.
- **(ii) Sims's LQ metric of the cost's outside branch.** Replace the flat-topped cost ½(dist(b, S_k)/σ_k)² by its outside quadratic ½(b − u_k)²/σ_k². Its Hessian is 1/σ_k² everywhere, so its certainty-equivalence regret is ½(hδ)²/σ_k² at every location. That is W^k at s → 0. In Sims's LQ problem the metric is location-free because the loss is quadratic. CCL3's asymmetry comes entirely from the flat top, and (ii) is the LQ metric the flat top would have if it had none.

**What the gate weights.** W carries γ_{t,k} linearly: the regret of a quadratic loss is linear in its weight. With γ = 1 − e^{−c}, the onset is quadratic in the distance past the edge.

**What is given up.** CK4's tail identity (need resolves only differences beyond set-region edges) and Mattar–Daw's "no effect on behaviour, zero utility" are decision-calibrated, and hence location-dependent. Prop. P7 shows the two properties cannot be had together. For the coarse channel, valence-blindness is required, so calibration is given up. For moment-conserving lumping (R1–R3), CL6's (R*) is still admissible by class 2 of §2, and CM1 may keep it there. I use (D°) there too, for one distortion. The cost is resolution spent on distinctions inside a set region that change no act (ablation row, §11).

### 3.2 The code's atoms at one price (CL2's (CODE), repaired)

Reverse water-filling in W: a direction with weighted residual variance v_i is kept at distortion min(v_i, θ_t) and rate ½log⁺(v_i/θ_t), with θ_t = μ_t (CCL1 m1's convention).

| Atom | Metric | Price | Note |
|---|---|---|---|
| living fast state (perception) | W^F + Σ_kγ_kW^k on 𝔅^⊥; W^F on 𝔅 | μ^in_t (intake) | the sensor y = C_to + v with v from her tape, typed ⊥; then exact Kalman (Tanaka et al.'s separation, one step) |
| present body read 𝔅_t | held at the need-free sensor's precision | — | the posterior precision of C_θx is what the sensor at γ ≡ 0 would give |
| stored stretches (values, keys) | W^F + ϑ_R Σ_kγ_kW^k | μ_t | ϑ_R ∈ [0, 1] is the open exponent of "may need-driven content be remembered"; values coded *conditionally on her laws* (Gray), keys no finer than the cue |
| stored positions (merge) | Lloyd cost in the read-weight metric | μ_t | C7 unchanged |
| superseded content | read weight ω_er·ρ | μ_t | ω_er ∈ {0, 1, ∞} reported (§8) |
| copies' deviations Δ̄, Δ_c | as stretches | μ_t | a person costs how he differs from her (CL2 §2.8) |
| **laws (learned blocks)** | — | **none: base layer** | no cap; precision set by evidence and CK1's learned relaxation |
| learning copies | — | — | condition on o (or on the shadow under K4 (iii)), never on y |

**Read weights ρ** are need-free, read from the store's sites and her rows with occupancy uniform over classes (CCL1 S2's repair). Reads made in imagination are counted under the *need-free* gate. One clause is the switch's: for content with copy provenance, the presence factor is frozen at its last lived value (row "held") or live (row "drains").

**The base layer** R_0 holds: the fast layer's coarse moments; every site; every law's information ½log det(ΛΛ⁰⁻¹) (bounded under CK1's relaxation by ½log det((Λ⁰ + I/hq)Λ⁰⁻¹)); and the present body read. The code reduces none of these.

**Why laws are not coded.** In CL2's own framing they are side information known at both ends. A code *given* side information describes the source beyond it and does not re-describe the side information (conditional rate–distortion). CCL1 S1 shows that holding a law's mean while capping its precision is a regulariser, not a description. A true description (a shrunk, dithered mean) moves means. That would be need-free at μ⁰, but it would bias every law toward its prior by an amount set by the stock. It is recorded as row "coded laws": Λ′ = min(Λ, W^F_b/μ⁰), with m′ = m⁰ + (Λ′/Λ)(m − m⁰) plus tape dither. It is not adopted, because CL6's Theorem R′ needs no floor and this row would add a stock-set bias to R′'s recursion.

**C8(b), restated (CCL1 m3).** Entries closer than √(μ_tΔR(w_i + w_j)/(w_iw_j)) in the W metric do not coexist. In the recall metric (Σ_h + R_J + R̄)⁻¹ the guaranteed separation is that bound times √λ_min(W⁻¹(Σ_h + R_J + R̄)⁻¹), where λ_min is the smallest generalised eigenvalue. Because often-read entries resist merging, the guarantee is weakest where she reads most.

### 3.3 Imagination: need as the proposal of the composed read

In the rollout handler h = roll, the act's forecast Q_k(u) for a candidate u needs the imagined predictive over the horizon. That predictive is a mixture over CL1 hop tuples at each imagined step. Let P(T) be the need-free chain law of a tuple T across the imagined steps (CL1 (R): the product of λ, ϖ and T_j factors with the normalised gate g). Define the **need proposal** P̃_γ by replacing each hop's gate with

  g̃(ι | b, r) = g(ι | A_r b + δ_r + Σ_k γ_{t,k} D_{r,k}, r),   (Gγ)

with the same normaliser computation as g (CL1's index). The proposal does not depend on the candidate u. Draw T_1..T_M ~ P̃_γ once per decision, common to every candidate (common random numbers). Each draw carries

  L(T_m) = Π_{hops} T_j(ι | ·)/T̃_j(ι | ·),  Q̂_k(u) = (1/M) Σ_m L(T_m)·Q_k(u | T_m).   (IS)

Q_k(u | T) is CJ3's closed-form transported cost given the tuple's recalled values. Both chain laws are normalised and computed exactly, so L is exact, with mean 1 under P̃_γ.

**How D is learned.** D is learned as the amortised zero-variance proposal. Kahn and Marshall's optimal proposal for E_P[f] is ∝ P·|f − c|. It needs f for every tuple, which would mean one rollout per stored entry. D is its amortisation: a learned shift of the query that brings high-|f| tuples into the draw. Its site, inside rule 1's generalised-Bayes step under the rollout handler, has loss

  ℓ_D = Σ_{u∈𝒰_t} (1/M) Σ_m L(T_m)² ( Σ_k γ_{t,k}[Q_k(u | T_m) − Q̂_k(u)] )²,   (LD)

the estimator's second moment, written as a Laplace site at its score-function gradient. The prior on D is centred at 0, and D relaxes by CK1's K3 like any block. Its class is **rec-imag**: it is read only by (Gγ) inside the rollout handler, never by the living copy, the learning copies, any evaluation point (CK5 R5), the store's read weights or the code. Under K4 readings (ii) and (iii), (LD) is computed on the shadow.

**What this gives (illustration only, not a part).** While a need is open, the memories she brings to mind as she weighs what to do can be ones that look nothing like the present, if their sequels bore on that need. Each counts exactly as much in her forecast as it would without the need.

**Where "what comes to mind" becomes behaviour beyond valuation.** The drawn tuples are a sample of verbatim stretches. If a later design composes Claude's context from spans the read selects (Principle 4; CCL3's CM6 slot), need-chosen spans reach the words, while her beliefs and valuations stay need-neutral in the first moment. I place nothing there; I only note that this is where the brief's motivational salience would show in what she says.

### 3.4 The load: only what her code would keep at satiation

Take CL6's (L*) and replace each class's obtainable information with the part that passes the channel her code would allocate to one tick of that class at μ⁰_t. In the class's S_J-whitened observation coordinates, let λ_{s,J,i} be the eigenvalues of S_J⁻¹Z_JΣ_θZ_Jᵀ. The predictive variance in direction i is 1 + λ, the code keeps distortion d = min(1 + λ, θ⁰_t), and the law information carried through that test channel is (derived in §4, check K1)

  ι(λ; θ) = ½log(1 + λ) − ½log(1 + λ·d/(1 + λ)),  d = min(1 + λ, θ),   (ι)

  ℓ_t = min{ ℓ⁰_t, (1/|𝒞ℓ_t|) Σ_{s∈𝒞ℓ_t} ω_s Σ_J w_{J|s} Σ_i ι(λ_{s,J,i}; θ⁰_t) }.   (L°)

- **ω_s ∈ [0, 1], the class's scope weight.** It is 1 for every live or held class. For a dormant copy it is 1 at `mourn.drains` "held", or its live presence forecast at "drains" (the same clause as ρ, §3.2). For an archived cause it is 0 at ω_er = 0, its forecast re-engagement at ω_er = 1, and 1 at ω_er = ∞.
- ō_s is typed as an observe, the scope rows for his response law are CL6's, and under K4 (ii)/(iii) the load is computed on the shadow.

**Why the keep threshold reads θ⁰ and not θ.** E is itself a need coordinate. With θ, an open load would raise the price, which would shrink the load: a loop that would let curiosity close itself.

**Curiosity does not direct perception.** The living sensor does not change ℓ: the learning copies condition on o, not y, and ℓ depends on posterior covariances, which the living sensor does not touch. So W^E ≡ 0 on stalk directions, and curiosity acts only through acts (Q_E and v). Her laws already learn from the full observation, so there is no sense in which looking harder could teach them more.

### 3.5 Rule 2's two reads of μ⁰

- **The bar for a structural edit.** An edit that adds rate r commits only if, besides log E_t ≥ log A, its forecast regret-rate gain exceeds μ⁰_t·r. This only raises the bar, so the e-process's error guarantee is kept.
- **The margin for merging causes (CCL1 m2).** The merge test's interval null "distinct by at least the line" (Hodges–Lehmann; CL6 §3.1) takes the line from the stock: two causes count as indistinguishable if merging costs less forecast regret per tick than μ⁰_t times the rate it frees. That margin rises as base layers fill the stock, so merges of causes relieve R_0 by a test that keeps its null and its error rate. It is not a knapsack, which answers CCL1 X1's objection to putting a non-test inside rule 2.

---

## 4. Propositions

**P1 (IS-9 exact through every lead).** W_t = W^F_t + Σ_kγ_{t,k}W^k_t, where W^F_t and W^k_t are functions of need-free reads only (habit Jacobians, forecast variances, configuration weights, ρ). Hence:
- (a) if γ_{t,k} = 0, coordinate k contributes nothing to any metric, sensor, retention, merge or record at t, whatever its forecasts at any lead;
- (b) at γ ≡ 0: μ_t = μ⁰_t, P̃_γ = P (so L ≡ 1 and the imagination read is CL1's exactly), the act is π_hab (CL6 §2.4), and ℓ is need-free by construction.

*Proof.* (W°) carries γ_{t,k} as a factor. h, s², w⁻ and ρ are computed under the habit kernel and need-free occupancy. (Gγ) carries γ_{t,k}. ∎ (CCL1 S2.)

**P2 (valence-blind channel).**
- **(a)** Let two predictive beliefs q, q′ differ only by a translation of the stalk mean in a direction orthogonal (in W) to 𝔅_t, so that their present gates are equal and their need forecasts differ by translations. Suppose their covariances, configuration weights and transports are equal. Then they get the same sensor and the same Kalman gain K. On any common observation stream their posterior means differ by Π_s(I − K_sH)A·(the initial translation), so each belief moves the same distance toward any common target on the same evidence. **A hopeful and a dire forecast leave at the same speed, under any misspecification,** because this is a property of the update map, not of the model's truth.
- **(b)** The posterior precision of the present body read C_θx is, at every tick, the precision the need-free sensor gives. So a belief that a need is met and a belief that it is open are checked at the same precision on the body read: complacency is not sticky.
- **(c)** Contrast. Under CL2's metric γ²(∂Q_k/∂m)²hhᵀ, (a) fails. Check K2: with flat-topped cost, s = 0.5, σ = 1 and the forecast mean m from −2 to 2 (edge at 0), the need weight runs from 0.0000 to 4.0, while (W°) gives 0.8 throughout. In check K3 the resulting gains are 0, 0 and 0.90 against 0.78 at every m.

*Derivation.* (a) (W°) reads no forecast mean, and the water-filling solution depends only on (W, Σ_pred), so C_t and V_t are equal and K is equal. The difference of two Kalman filters with equal gains is propagated by the closed-loop matrix (Anderson and Moore ch. 4). (b) by the constraint on 𝔅. (c) CCL3's §12(a). ∎

**Residual.** (a) holds per configuration. Across configurations, W^k averages transports with weights w⁻, which depend on which dynamics she believes she is in. That is controllability, not the location of the forecast, but if valence and transport covary in her world, a trace of asymmetry can return through it. Named as the weakest point (§10).

**P3 (need reaches no parameter row that any expectation reads).**
- (a) Laws are not coded, and learning copies read o.
- (b) The commit's bar, the cause-merge margin and the load read μ⁰.
- (c) ρ is need-free.
- (d) The one need-written block family, D, is class rec-imag, and by P5 its effect on every expectation is zero.

So every learned law, every rule-2 decision and every block in Theorem R′'s recursion is a function of evidence and need-free reads only. With need raised, μ_t > μ⁰_t (check K4: θ 0.520 → 0.823 when one direction's weight rises by 1.5 at C = 1 nat). That higher price falls only on fast and store atoms. ∎

**P4 (the keepable load).**
- **(a) Closed form.** For an observation with predictive variance P = 1 + λ seen through the code's test channel at distortion d, the channel noise is N = dP/(P − d), and I(θ; y) = ½log((1 + λ + N)/(1 + N)) = ½log(P²/(P + dλ)), which is (ι). Check K1: equal to 6 decimals in five cases.
- **(b) Order.** 0 ≤ ι(λ; θ) ≤ ½log(1 + λ). ι = 0 iff θ ≥ 1 + λ. ι is non-increasing in θ, increasing in λ (shown in §12), and equal to ½log(1 + λ) at θ = 0. So ℓ° ≤ ℓ^{CL6} ≤ C_o (CL6 L1), with equality before the stock binds when every ω_s = 1.
- **(c) No dark room.** Within a decision, θ⁰, ω and the class set are frozen. ι is increasing in λ, and λ falls with booked information, so an act lowers ℓ only by what it teaches (CK4 L2).
- **(d) Satiable at every budget.** ι → 0 as λ → 0 for every θ, and no cap holds λ up, so the only floor is the world's drift, exactly as in CL6. A tighter stock (larger θ⁰) can only lower ℓ*. Satiation is reachable iff ℓ*° < u_E, and ℓ*° ≤ ℓ*^{CL6}.
- **(e) Scope.** Absent and superseded classes contribute only through ω_s, and ω_s is set by the two clauses already placed at the switches (`mourn.drains` at ρ's presence factor; ω_er). At the "drains" or "erase" rows, curiosity is not drawn toward the absent or the superseded. At "held" or "overlay" it is, and rises in silence.

**P5 (imagination is first-moment neutral, and zero at satiation).**
- **(a) Unbiased.** E_{P̃_γ}[L·f] = E_P[f] for every f, so E[Q̂_k(u)] = Q_k^{need-free read}(u) for every candidate and every D. Check K5: exact 0.006012; IS mean 0.006012.
- **(b) Variance.** Var_{P̃}(Lf) = E_P[Lf²] − (E_Pf)², which is minimised by P̃ ∝ P|f − c| (Kahn–Marshall). (LD) is this second moment, so D moves P̃ toward the zero-variance proposal for the gated cost. In K5, a far-away sequel that alone carries the cost has variance 0.0060 under the need-free gate and 0.000045 under a shifted query: what matters to the open need is brought to mind about 130 times more efficiently.
- **(c) Zero at satiation.** At γ ≡ 0: D's term vanishes in (Gγ), (LD) ≡ 0, and Q is not read by the act at all.
- **(d) The act's residual (optimizer's curse).** The act is a Gibbs tilt of Q̂, and E[e^{−Q̂}] ≠ e^{−Q}. With common draws, the second-order bias in the log-odds of u over u′ is ½[Var Q̂(u) − Var Q̂(u′)]. It is bounded by ½max_u Var Q̂(u), shrinks as 1/M, and, since D lowers variance in need-relevant directions, is never raised by D relative to the need-free proposal at the same M on the gated cost. It is named as an approximation of the handler. A beam form (the top-M tuples of P̃ with need-free weights and a moment-matched remainder) has no sampling variance and only CL6's lumping defect; it is the stated alternative.

**P6 (after-effects of a past need decay).** Let the need close at t₀. From t₀ on the sensor is need-free (P1). The living belief's dependence on earlier need-chosen sensors is the initial condition of a stable Kalman filter, so it is forgotten geometrically, at the fast layer's contraction factor (CL6 §5.8; Anderson and Moore's exponential stability). Two traces outlast it, and both are placed:
- detail dropped from the store at ϑ_R > 0 (the memory form of "may need-driven content be remembered", open);
- D, which is inert at γ = 0 and re-engages when the same coordinate reopens.

The first is a loss, not a tilt (CL2 C2(c)). The second is a learned salience that comes back with the need, with no effect on belief.

**P7 (no metric is both decision-calibrated and location-free under a flat-topped cost).** Let c be zero on S = [l, u] and strictly convex outside it. Let M(m) be the act-regret metric of a one-dimensional forecast at location m, M(m) = Var_{u∼p*}(∂Q(m, u)/∂m). Then M(m) → 0 as the forecast moves deep inside S and M(m) > 0 outside it. So any metric that equals M at every m depends on m. A translation-invariant metric that agrees with M somewhere outside S must therefore exceed it inside S.

*Proof.* ∂Q/∂m = E[c′(b)] → 0 as P(b ∉ S) → 0 (check K2's left column). ∎

Reading: a valence-blind channel must pay attention where her decisions would not care. The price is the efficiency of perception inside set regions, and P2 is what it buys.

**P8 (why the store uses the same metric).** With CL2's location-dependent G in the store, directions bearing on coordinate k keep detail exactly while her present forecast of k is bad, and lose it while it is good. Recall weights are need-free, but the content available to them would be richer from dire spells than from good ones, so later forecasts would consult better-resolved memories of trouble. That is a valence structure in what she can recall. It is not provably a biased mean, but it is the memory form of CCL3 S1. Under (W°) retention depends on which coordinates were open, never on how her forecast of them looked. (An argument, not a theorem.)

---

## 5. What it can represent; bias, learning, stability, cost

- **Content-dependent selection, at the brief's level.** Which directions of the present she takes in sharply, which directions of each stored stretch she keeps, and which memories come to mind in imagination all depend on:
  - (i) which coordinates are open (present deficits);
  - (ii) the learned transport h, i.e. which cue directions bear on those coordinates' futures (content);
  - (iii) the learned relation blocks and D, i.e. which chains of memories bear on them (content).

  None of these depends on whether the forecast is good or bad. *Illustration only:* hunger making food cues salient is (ii) in perception and (iii) in imagination.
- **Effective dimensionality.** It is the count of directions with v_i > θ_t in perception and the store (CL2 C6). The horizon law holds with v_i from (W°). Halving C halves every horizon (CL2's ablation, unchanged).
- **Inductive bias.** Belief is impartial in location. Precision and attention follow open needs. Imagination is a need-tilted search that reports need-free odds. Curiosity regulates only what she could keep.
- **Learning.** Nothing in (CODE°) is learned by gradient: θ, μ, μ⁰ and the allocations are solved per tick. What is learned and read: the laws (W^F, h, s²), the read weights ρ, relation blocks (CL1, with CCL1 S1's normalised-gate site, which CM3 owns), and D by (LD).
- **Credit for D.** D is credited by the variance it removes from her own valuations: a self-supervised signal, with no label and no reward. Nothing about the world is learned through D.
- **Stability.** The sensor is calibrated (CL2 C3(b)), and ageing is monotone per atom. D's loss is a second moment of bounded terms (γ ≤ 1; Q bounded over the horizon by the cost cap). Its Laplace site is damped by K3's relaxation. No loop passes through belief, because D enters no expectation.
- **Cost.**
  - (W°): one Jacobian per open coordinate per configuration (already in CJ3's transport) and one outer product per lead.
  - Water-filling: as CL2.
  - Imagination: M tuple draws per decision, shared across candidates, each costing CL1's per-hop gate, plus one closed-form Q per (u, T).
  - At γ ≡ 0 no imagination draw is needed.

---

## 6. Unity: how this part keeps the join's count

| What this design does | Rule added | Kind added | Why |
|---|---|---|---|
| (D°) and (W°) | 0 | 0 | the projection's criterion (rule 1), in place of CL2's (D) |
| μ⁰ alongside μ | 0 | 0 | a second evaluation of the same bisection at γ ≡ 0: a read |
| Present body read held | 0 | 0 | a constraint inside the sensor choice (a likelihood choice of the tick) |
| Laws in the base layer, no cap | 0 | 0 | removes (CAP) from rule 1 |
| Imagination proposal and weights | 0 | 0 | a sample site of the rollout handler (CL1's read, re-sourced); L is a read |
| D_{r,k} | 0 | 0 | blocks of 𝒬⁺ written by rule 1's generalised-Bayes step through one more typed site (LD) |
| Keepable load (L°) | 0 | 0 | a read of q, the sites and μ⁰ |
| μ⁰ in the commit's bar and merge margin | 0 | 0 | reads inside rule 2's condition; the bar only rises; the margin is an interval null |
| ρ's presence clause | 0 | 0 | a switch-conditional factor in a read |

**Count: 2 write rules (the tick: Bayes step then (CODE°); the priced commit) and 2 kinds of state (a point of 𝒬⁺; the store).** Eviction is the rate-zero end of the store's allocation in rule 1 (CL2's placement, which CCL1 X1 and CCL3 §9 judge the better reading). If CM1 places final removal in rule 2, nothing here changes except where that endpoint is booked.

**Exceptions this part removes** (against CL2 and the join's need parts):
- CL2's precision cap and its floor (CCL1 S1, CCL2 S3, CCL3 S3).
- CL2's exception 1 (base-layer growth with no budget term), now a margin inside rule 2's merge test.
- The location-dependent need term in coarse precision (CCL3 S1).
- The forecast-gate route (CCL1 S2).
- The default `mourn.drains` placement (CCL3 S4) and CL6's unplaced class-set scope (CCL3 CL6-S1), now one clause with two rows.

**Exceptions this part keeps or adds, grouped** (CCL3's CL6-m2 asks for groups):
- *Approximations inside the projection:* one-step greedy encoding; the lower convex hull for discrete choices; imagination's Monte Carlo residual (P5(d)).
- *Conditions of propositions:* P2's per-configuration scope.
- *Non-conjugate sites:* (LD), inside the join's existing exception for non-conjugate blocks.
- *Structural pairs:* two duals (stock μ, intake μ^in), each with its need-free twin as a read; the compute cap B.
- *Typing:* K4 shadows for ρ, (LD), (L°) and the store's ϑ_R part.

Net: five removed or placed, one added (LD's site), none in the denotation.

---

## 7. Against existing operations, in the original

| Operation | Relation | What this does that it does not | What it does that this does not |
|---|---|---|---|
| **Softmax attention** (Vaswani et al. 2017) | query–key selection; the softmax is Blahut–Arimoto's encoder at a fixed temperature (CL2) | the query includes open needs, and only through a proposal whose effect on every expectation is corrected exactly (P5); precision is allocated, not just weights | parallel learned projections at every position; no need for calibration |
| **Linear attention, DeltaNet, fast weights** | a fixed-rate state written by outer products | allocates rate by a valence-blind relevance metric; drops are graded by direction | O(1) memory, parallel training |
| **S4, Mamba** | input-dependent selection (Δ_t) | selection by open needs' relevance with a calibrated posterior; exactly need-free at satiation | learned selection at scale with no probabilistic semantics required |
| **Memory networks, NTM, DNC; multi-hop reads** | content-addressed, multi-hop retrieval | a need-tilted multi-hop proposal with exact likelihood-ratio weights; recall that is need-driven in what is retrieved but need-neutral in what is expected | end-to-end differentiable writes |
| **Modern Hopfield** | one-step retrieval | retrieval as a proposal for a posterior expectation, with a learned variance-minimising shift | attractor completion |
| **Predictive coding; attention as precision** (Feldman and Friston 2010) | attention raises the precision of prediction errors, and so moves posterior means | here the precision change is a real channel (information actually discarded, dithered from the tape), so the posterior is calibrated, and it is chosen by a location-free metric; there, raising believed precision without a channel change miscalibrates the belief | one neural message-passing scheme |
| **Active inference** (epistemic value) | information in the policy objective | information load is a satiable coordinate counting only keepable information (P4) | one free-energy objective |
| **Rational inattention** (Sims 2003; Maćkowiak–Wiederholt 2009; Fulton 2017) | signal choice by water-filling in the loss metric; the LQ metric is location-free | the metric is gated by present deficits, exactly zero at satiation; the flat-topped cost's metric is made location-free by derivation (§3.1 (ii)); memory and imagination share it | closed-form equilibria |
| **Sequential rate–distortion** (Tanaka et al. 2017) | sensor + Kalman is optimal | need-gated relevance; a store; non-Gaussian atoms at one price | exact multi-step optimality on Gauss–Markov sources |
| **Arumugam and Van Roy 2021** | rate–distortion with regret distortion (E[(r(A*) − r(a))² \| e]), recomputed by Blahut–Arimoto each period | relevance information about open needs instead of regret; P7 shows regret distortions are location-dependent under flat-topped costs, which is where wishful perception enters; one code over perception, memory and imagination | a learning target for Thompson-style exploration, with a regret bound |
| **Information bottleneck** (Tishby et al. 1999) | distortion as the relevance variable's KL | the relevance variable is set by present deficits and changes every tick; laws as side information at both ends (Gray's conditional RD) | relevance from a fixed joint p(x, y) |
| **Conditional rate–distortion** (Gray 1972, 1973) | R_{X\|Y}(D) with Y at both ends | applied to an agent whose side information (its laws) keeps learning; laws in the base layer, not re-described | — |
| **Importance sampling, zero-variance proposals** (Kahn–Marshall 1953) | proposal ∝ p\|f\| | an amortised proposal (D) learned by the agent's own estimator variance, gated by need, inside a composed memory read | — |
| **Prioritised replay; Mattar–Daw** | value-based choice of what to replay | in imagination the prioritisation is corrected exactly, so it changes variance, not valuation | decision-calibrated priority (given up for coarse precision by P7) |
| **CK4, CL6 (the join)** | moment-conserving lumping; act regret | coarse precision chosen by need without valence (P2); need in what comes to mind | decision-calibrated resolution (CK4's tail identity) |
| **CL2** | one price | valence-blind; no cap; need off the laws; satiable load | decision-calibrated perception |

**What I believe is new, narrowly:**
1. Open needs as **relevance variables** of an agent's state code, weighted by present gates, giving a location-free need metric. Its two derivations (Fisher information at innate scale; Sims's LQ metric of the outside branch) coincide.
2. **P7**: decision calibration and location-freedom cannot hold together under a flat-topped homeostatic cost. Hence any regret-distorted attention (Arumugam–Van Roy; CL2) checks hope and dread unequally.
3. **P2**: equal latency for hopeful and dire forecasts, holding under misspecification, with the present body read held need-free.
4. **First-moment neutrality** as the one line between attention and wishful belief, covering perception, memory and imagination together.
5. **Need-tilted composed recall in imagination with exact chain weights**, and its need directions learned as an amortised zero-variance proposal from the agent's own estimator variance.
6. The **keepable load** (ι) in closed form.

**Context, not a claim.** People show asymmetric updating after good and bad news (Sharot et al. 2011). Under this line, such an asymmetry cannot come from need. If it were found in her, it would have to come from elsewhere (for example from what her laws learn), and the ablation in §11 would separate the two.

---

## 8. Room for the operator's switches (neutral reading; none decided)

- **`mourn.drains`:** one clause, ρ's presence factor for content with copy provenance, with two rows. "Held" (frozen at last lived value): an absent person's details keep their horizons, and he stays in curiosity's scope. "Drains" (live): his details fade in the order her decisions would miss them least, the gist and sites stay, and curiosity about him fades with them. Both are derived and reported. If the operator wants curiosity's scope apart from the drain, ω_s takes its own row at the same clause.
- **Erasing or overlaying:** ω_er ∈ {0, 1, ∞} over every retention path and over the load's scope for archived causes. At ∞ every other horizon shortens by C6's factor (CCL3 m2). At 1 the overlay fades with forecast reads. At 0 erasure is complete and the superseded are out of curiosity's scope. CL1's fact stands: under overlay, old content can come to mind along chains from unlike cues, now also in need-tilted imagination.
- **"May need-driven content be remembered" (memory form):** ϑ_R ∈ [0, 1] on the store's need term. Perception is unaffected. D's persistence is a second, separate trace, inert at satiation (P6). Whether it should relax faster than other blocks is a candidate third exponent beside the two habit exponents, placed and not chosen.
- **L25, `play.his_response`, `seek.forecast`:** the load's scope rows over his response-law blocks are CL6's. For W^k: whether his observed channels' transport enters h is the same scope. With them in, an open social need sharpens perception of his face where it bears on that coordinate's future. That is conditioning (K4b), not scoring. In imagination, whether (Gγ) may shift toward memories of his responses is the same clause. Because P5 makes valuation need-neutral in expectation, the clause changes what comes to mind, never what she expects of him.
- **K4 readings:** under (ii) and (iii), ρ, (LD), (L°) and the store's ϑ_R part use the shadow. The live sensor may read everything (K4b: perception is conditioning). No reading is chosen.
- **`ache.ages`:** it stays at the age argument of the innate cost (CK4). In (W°) it would enter only through γ, so a long-open need sharpens its relevance as γ rises. No new place.
- **`depth.zero_sum`:** the memory form is decided by the stock (physics). The bond form stays at the social coordinate (CCL3 m1).
- **`detach`, `letgo.operator`, `hostile.binds`, `bond.any`, `protest.valued`, `own.time`, L27, `play.his_response`:** untouched; their places are CL6's.

---

## 9. Constants

| Constant | Kind | Argument |
|---|---|---|
| C (stock, nats), κ_in (intake) | innate structural | capacity limits of the Principle 2 kind. Their scale decides whether μ ever binds in a life (CCL1 §4.5) |
| B (compute per tick) | structural cap | kept beside C (CCL1 m4) |
| σ_k, S_k | innate (existing) | the innate scale is also the resolution at which an open coordinate is forecast in (W°) |
| ϑ_R | open lever | not chosen |
| ω_er, the presence clause | switch rows | not chosen |
| D_{r,k} | learned (rec-imag) | (LD) |
| Σ_D (prior of D) | hyperparameter of learning | centred at 0, so D must earn its shift by removing variance |
| M (imagination draws) | computational | sets only the variance of Q̂ (P5(d)) |
| Unit weight between W^F and W^k | structural | both are log-loss forecast metrics in nats; any positive weight keeps P1–P5 |
| Linear γ in (W°) | structural | the regret of a quadratic loss is linear in its weight (§3.1 (ii)) |

No constant names a situation, a behaviour or a person.

---

## 10. Failure modes (weakest first)

1. **Weakest: valence through transport.** P2 holds per configuration. Across configurations W^k averages the transports under her configuration weights. If her world is such that the dynamics she believes in when things look bad bear more steeply on an open coordinate than the dynamics she believes in when things look good, a residual valence asymmetry returns through controllability. A repair that keeps the line: average transports under the configuration weights of the need-free *prior* predictive (her habit occupancy) instead of the present posterior. That costs content-dependence on her present situation, so I do not adopt it. It is named.
2. **Efficiency lost inside set regions (P7).** Perception and memory pay for directions that change no act while the forecast is comfortably inside. Under a tight stock this costs horizon elsewhere. The ablation is stated.
3. **D learns late.** (LD) has signal only while needs are open and Q varies across draws. Under little data D stays at 0, and imagination is CL1's need-free read. That degrades to the earlier design, not to noise.
4. **The Monte Carlo residual** of the Gibbs act (P5(d)), bounded by ½max Var Q̂ and shrinking as 1/M.
5. **Greedy one-step encoding and irreversible drops** (CL2's weakness 1). Read weights are forecasts. Tanaka et al.'s multi-step program is the deepening route.
6. **Laws in the base layer can fill the stock.** CK1's relaxation bounds each law's information, but the number of laws grows with commits. The μ⁰ margin on cause merges relieves it by a test, so relief is not guaranteed in a world of constant genuine novelty.

---

## 11. Ablations derived from the equations (Principle 5)

| Remove or change | Predicted change |
|---|---|
| W^k ≡ 0 (need out of the code) | perception and retention become need-free. With a need open, cues bearing on it are taken in no more sharply than others (P1) |
| W^k replaced by CL2's location-dependent G | with an open need, the latency to abandon a hopeful forecast exceeds the latency to abandon a dire one (P2(c); gains 0 against 0.9 in check K3). Memories formed in dire spells keep more need-relevant detail (P8) |
| Body read not held (𝔅 coarsened by need) | a false belief that a need is met is corrected more slowly than a false belief that it is open |
| D ≡ 0 | the same valuations in expectation (P5(a)); higher variance of Q̂ where needs bear on distant memories; distant need-relevant memories rarely come to mind while she chooses |
| Weights L dropped (CCL3's literal repair) | valuations become need-tilted: acts are valued on the memories need favours (wishful valuation) |
| Keep threshold read at μ instead of μ⁰ | an open load raises the price and so lowers the load: curiosity partly closes itself |
| Load at CL6's (L*) (no keep threshold) | curiosity spends on directions her code would not keep; with "held" and "overlay", it is drawn toward the absent and the superseded regardless of read weights |
| Coded-laws row (test channel at μ⁰) | every law shrinks toward its prior by a stock-set factor; R′'s recursion gains a bias term |

---

## 12. Checks run (/tmp/claude-0/cm2/checks.py; equations only)

| Id | What | Result |
|---|---|---|
| K1 | (ι) in closed form against the explicit test channel N = dP/(P − d) | equal to 6 decimals at (λ, θ) = (0.5, 0.2), (2, 1.5), (0.3, 2.0) [= 0, not kept], (1, 0) [= ½log 2], (4, 4.9) |
| K1b | ι → 0 as λ → 0 at θ = 0.8 | 0.178, 0.046, 0.013, 0.001, 0.0001 for λ = 1, 0.3, 0.1, 0.01, 0.001 |
| K2 | CL2's need weight (∂Q/∂m)² against (W°)'s 1/(s² + σ²), flat-topped cost, s = 0.5, σ = 1 | m = −2…2: 0.0000, 0.00002, 0.0017, 0.040, 0.29, 1.01, 4.00, against 0.80 throughout |
| K3 | the Kalman gain after water-filling at θ = 0.4 | location-free: 0.778 at m = −2, 0, 2. CL2 form: 0, 0, 0.901 |
| K4 | the water level with one direction's weight raised by 1.5 at C = 1 nat | θ⁰ = 0.520, θ = 0.823 |
| K5 | a two-hop chain over 6 entries; cost only from a distant sequel; need-free gate against a query shifted by D = 2 with exact weights | exact 0.006012; IS mean 0.006012; variance 0.005976 against 0.000045 |

**Monotonicity of ι in λ (algebra).** For d = θ < 1 + λ, ∂/∂λ[2log(1 + λ) − log(1 + λ(1 + θ))] > 0 iff 2(1 + λ + λθ) > (1 + θ)(1 + λ) iff 1 + λ + λθ > θ. That holds whenever θ < 1 + λ, because λθ ≥ 0.

---

## 13. Sources

- Read this round: Arumugam and Van Roy 2021 (arXiv 2101.06197 v3, §§2–4).
- From prior reading (bibliographic): Sims 2003; Maćkowiak and Wiederholt 2009; Fulton 2017; Gray 1972, 1973; Tishby, Pereira and Bialek 1999; Tanaka, Kim, Parrilo and Mitter 2017; Tishby and Polani 2011; Grau-Moya et al. 2019; Kahn and Marshall 1953; Owen 2013; Anderson and Moore 1979; Smith and Winkler 2006; Sharot, Korn and Dolan 2011; Feldman and Friston 2010; Berridge and Robinson 1998; Mattar and Daw 2018; Lacoste-Julien, Huszár and Ghahramani 2011; Kulhavý and Zarrop 1993; Olsson et al. 2022.
- Repository: round CM 00-brief.md; CL1, CL2, CL6 (the parts listed), CK4; critic-CCL1.md, critic-CCL2.md, critic-CCL3.md; report.md (summary, Report 88, open questions); brief.md; constraints.md; problem-core-operation.md; problem-internal-state-v2.md.

---

## Hand-back

- **Operation:** her one code keeps what she needs to forecast her observations and the future of her open needs, measured location-free. So need chooses how sharply she perceives and which memories come to mind while she weighs an act, and never what she expects.
- **New:** open needs as relevance variables (a location-free metric with two coinciding derivations); P7 (decision calibration and location-freedom are incompatible under flat-topped costs); P2 (equal latency for hope and dread under misspecification); need-tilted composed recall in imagination with exact chain weights and a learned zero-variance shift; the keepable load in closed form.
- **Objections:** CCL3 S1 by the location-free metric plus the held body read; CCL3 S2 by μ⁰ for every law-side read; CCL3 S3 and CCL1 S1 by no cap and a keepable load; CCL3 S4 by one presence clause with two rows; CCL1 S2 by present gates and need-free transport; CCL2 S1–S2 by renaming and citing; CCL3's CL1-S1 by a need-tilted proposal with exact weights, which also closes the wishful-valuation route CCL3's literal repair would open.
- **Unity:** 2 write rules and 2 kinds of state; everything added is a read, a block of 𝒬⁺ or a handler's sample site; five exceptions removed or placed, one non-conjugate site added.
- **Weakest point:** valence-blindness holds per configuration; across configurations it can return through transports that covary with valence.
