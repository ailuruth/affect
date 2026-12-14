# Critic CCK1 on round CK: mathematics and internal consistency (CK1–CK6)

Critic CCK1, round CK (deepening), 2026-12-14. Angle (00-brief.md, Critique): shapes, well-definedness, claimed derivations and special cases re-derived, stability, what is learned versus set. Main thread of the round: unity (one operation, defined once).

**Read:** 00-brief.md (round CK); problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); the summary, Report 86 and the open-questions list of report.md; CK1–CK6 in full; critic-CCJ1.md (summary, X1–X6, the objection sections) and the ledgers of CCJ2 and CCJ3 as the designers quote them, to check what was really repaired. I did not read the other round-CK critiques.

**Checks run** (equations only; no behaviour, no partner, no benchmark, no gate), in /tmp/claude-0/cck1/checks.py:
- K1: the per-tick central condition of CK2's test when the world's next residual has a predictable mean;
- K2: CK1's rejection envelope M_t and its leak bound h_G(M_t) when his face does not move her act;
- K3: CK5's separation bound (Sep) in CK5's own numerical regime, against the union–Bhattacharyya rate and Shannon capacity;
- K4: an explicit martingale kernel realising the mean-held relaxation for Gamma blocks;
- K5: CK3's temperature read φ_c = E[σ²/(1 − Σa)²] under the posterior it is taken under;
- K6: the drift of CK2's merge statistic when two causes coincide;
- K7: CK4's information load under an emission whose prior predictive is not range-limited.

Results are in §10. Everything else below was re-derived by hand.

---

## 1. Summary

| Design | Fatal | Serious | Minor | What re-derives |
|---|---|---|---|---|
| **CK1** the join written whole | 0 | **1**: (S1) removing the stored floor removes a third job the floor did, which K3(e)'s argument misses: the uniform contraction of the run's own errors on learned blocks. In a still world q_b → 0, so the parameter row of the run's error recursion (CK6 Theorem R) tends to 1, and the need-allocation bias K6 admits (≤ ε_N nats per tick) has no bound over a life | 7 | **K1(a)–(b)** (the DAG chain rule, and the split into index information, partition TC, I(J; θ \| ι), non-Gaussianity; regrouping checked by hand); K1(c)–(d); K2; **K3** (Diaconis–Ylvisaker means held; ν* = ν⁰ + I/(hq); proper limits; Gaussian covariance addition; an explicit Gamma kernel, K4); K4(e) exact satiation; **K5(a)–(c)** (noninterference by induction; H(N) ≤ h_G(E M) by the geometric max-entropy law; first stage Cov_q(ψ, h)/M re-derived) |
| **CK2** universal edit test | 0 | **1**: (S1) validity under misspecification fails at every rate when her model misses serial structure: with a predictable conditional mean in the residual, the per-tick central condition E[(p_θ/p_θ°)^η \| past] ≤ 1 is violated for every η > 0 (check K1). Retiring D̄ was premature; and the test's valid rate is a one-step functional, not the host's long-run temperature | 7 | **U1** (an identity, exact); **U0, U0′** (Tonelli; Jensen); **U2(a)** (well-specified ⇒ central at every λ ≤ 1); U2's nuisance step (prior–posterior ratio as an η-mix e-process); **U3** (η̄ = s²/σ²_ψ₂, and = the sandwich temperature for Gaussian residuals); U5(a)'s logic; dim(U ∩ V) = dim ker 𝓛 under injectivity on each factor |
| **CK3** one misfit spectrum | 0 | **1**: (S1) the temperature read φ_c = E[σ²_c/(1 − Σ_ℓa_{c,ℓ})²] is +∞ under the Normal–Inverse-Gamma posterior it is taken under (the Student-t marginal of Σa has positive density at 1), so as written η_b = 0 for every block (check K5) | 6 | **M1** (Rényi finiteness iff α + (1 − α)σ² > 0, and the Hölder step's direction D_α(world ‖ model) checked); **M2** (GLS information n²/(φn + τ²n²); equal as a function to Miller–Dunson's ζ_n at φ = 1, α = 1/τ²); **M3(a)–(c)**; M4(a); M6's argument |
| **CK4** need sets resolution; satiable load | 0 | **2**: (S1) L1's cap ℓ ≤ C_o needs her own model's prior predictive per channel to respect the sensor range; ℓ is computed under her linear-Gaussian model, whose predictive is unbounded, so at the prior the load grows like ½log(model size) (check K7; CK4's own C4 "range ignored" row). (S2) ν is lived occupancy: dwelling where observations teach little shifts ν there and lowers ℓ with no evidence about the rest, a slow dark room at the occupancy time scale; L2 holds per decision only, and the form fails CK1's property (i) | 5 | **S1** (Gibbs variational identity = d_L); **S2** (moment conservation of a grouped collapse); **S3** (c″ = σ⁻²1[b ∉ S] and the stop-loss identity); L2(a)–(b); **L4** (κ_t = γ_E c_E′(ℓ_t)); A1 |
| **CK5** recall read and port set | 0 | **1**: (S1) the capacity claim does not follow from (Sep). With ‖n‖D by Cauchy–Schwarz the bound is vacuous unless the per-dimension signal-to-noise s exceeds 2; in CK5's own sep2 regime (s = 1) it evaluates to 10⁸ while the wrong mass is 0.003 (check K3). log N ≲ L·d·½log(1 + s) is Shannon's limit for random Gaussian codebooks under ML decoding, not a consequence of the union bound, and lived stretches are not random codewords | 5 | **R2** (the softmax limit; Gabbur et al.'s norm prior); the product kernel; **R1(b)** reductions; (Sep) as an inequality; **Prop. P** (counts (a)–(c) by the z-transform argument; (d) = CJ5's J1(a)) |
| **CK6** run forgetting | 0 | **0** | 5 | **Lemma X** (both steps re-derived: tilted TVs are what make it true); **Theorem S** (S1 is Lemma X with α = P^h rows, β = P^{h′} rows, M = W_{t+1}; S2's two brackets; S0 via the Hilbert diameter); the dwell fixed point L* = log[(1 − τ)/(e^{−L^em} − τ)] ≈ L^em/(1 − τ); Theorem F given (S3); the gain θ_b ≈ 1 − hq_b |

**Fatal: none.** Every serious objection has a repair that keeps its design's core (§§3–8).

**Picks** (reasons in §9.1):
- **Most original: CK3.** It shows that the line's three currencies of self-trust are three functionals of one spectral measure of her model's misfit, and proves that the persistent part of that misfit is identifiable only from her own exogenous acts.
- **Boldest: CK5.** It puts a nonparametric, content-addressed read of everything she has lived, and an open set of persons bound with exclusion, inside the one tick as sample sites, with no new rule.
- **Strongest operation:** the join with CK1 as host, CK4's lumped need-calibrated projection, CK3's misfit block, CK2's hindsight test with CK3's misfit edit inside its null, CK5's read as a sample site, and CK6 as its proof layer (§9.4).

**Unity of the join (§9.3): 2 write rules and 2 kinds of state** (the tick; the priced commit / a point of the enlarged carried family; the store). Four conditions must hold. (a) Eviction from the store has one place: CK4 puts it in the projection, CK5 in the commit. (b) The tick's non-likelihood writes (learned drift q_b, CK3's misfit block, CK3/CK5 moment losses) are read as generalised-Bayes losses of the one step (Bissiri, Holmes and Walker 2016). (c) CK2's κ_er records and CK5's merges of stored positions are R2 edits. (d) CK5's keys and values are store entries written by replay.

---

## 2. Where the designs meet: consistency findings

Six designers worked independently on one join. These are the places where their texts meet and do not agree, and the one reading the join should take. None is a decision on an operator switch.

**X1. The structural test and the misfit block (CK2 against CK3).**
- **CK2** retires D̄, uses the host's tempering η_s as the test's rate, and claims validity for η_s ≤ η̄, the null's central rate.
- **CK3** keeps D̄ as a closed-form Rényi margin with a predictable mean, freezes a test temper ½(1 ∧ 1/σ²⁺) per cell, and keeps CJ2's learning-predictive mixture null (M5), leaving the learning null to CK2.
- **What is true.**
  - The per-tick central condition is a **one-step** property. CK3's M1 reading is right that the test needs the one-step functional σ² (or its sub-Gaussian proxy), not the long-run φ. Where errors alternate (φ < σ²), CK3's own posterior temperature 1/φ exceeds 1/σ², so "the test's rate is the host's tempering" (CK2 §3.3) breaks.
  - A predictable conditional mean in the residual, which is what CK3's continuous part f holds when it is not flat, violates the central condition at **every** rate (check K1: μ = 0.1, η = 0.25 gives 1.0017 > 1). So CK2's U2(b) does not cover serial misfit at all.
  - Conversely, CK3's M5 inherits CCJ1's CJ2-S1 failure (a learning denominator is not a null).
- **The join (one repair for both).** Put CK3's **misfit edit** (i, {𝔪}) (AR coefficients and innovation scale of the whitened residual) into CK2's precedence null 𝒩(e) as a component **fitted in hindsight**. Then a Gaussian serial misfit is inside the null's model, so the well-specified case U2(a) covers it at every λ ≤ 1 with no margin. D̄ can go, and CK3's per-cell freeze is no longer needed for validity. The rate is λ_s = w_s·(1 ∧ 1/σ²⁺_ψ), a one-step read of the one block. What remains is the shared weakest point: tails heavier than the misfit family (CK2 §14.1, CK3 §12.1).

**X2. One forgetting form (CK1 against CK3, CK5, CK6).**
- CK1 writes the relaxation one-sided: ν′ = ν − hq(ν − ν⁰)₊, in the prior-whitened eigenbasis.
- CK3 §2.4, CK5 §2.6 and CK6 §2 write it two-sided: Λ ← (1 − hq)Λ + hqΛ⁰.
- The two agree while Λ ⪰ Λ⁰. They differ after a moment-matched mixture (IMM mixing, window close, merges), which can leave a conditional below the prior's concentration. There the two-sided form **adds certainty in silence**, and is no longer a covariance addition.
- **The join takes CK1's one-sided form.** CK6's validity remark ("dilation only for Gaussians") can be strengthened for Gamma blocks: λ′ = (α/α′)·B·λ with B ~ Beta(α′, α − α′) independent is an exact martingale kernel from Gamma(α, β) to Gamma(α′, βα′/α) (check K4: mean 4.004 vs 4.000, variance 5.348 vs 5.333, KS p = 0.13, E[λ′ | λ = 2.5] = 2.502). This is the Gamma–Beta multiplicative random walk of the power-steady models (Smith 1979; Harvey and Fernandes 1989). It also gives CK2's null a generative drift for Gamma blocks (CK2 m6).

**X3. What the act releases (CK1 against CK5).**
- CK1 K5: under K4 (iii) the proposal is face-free, sampling is by exact rejection, the tape is exogenous, and the release is the accepted index N_t (≤ h_G(M_t) nats per tick).
- CK5 §6.3 still states CCJ1's interim restatement ("the act's quantile at the recorded seed vector … d_u·d_h reals per window").
- CK1's is the sharper and the proved statement. **The join takes CK1's.** Both use the first proposal's draw as the instrument, so CK3's and CK5's group 1 are unchanged.

**X4. The epistemic coordinate (CK1 against CK4).**
- CK1 asks for three properties: (i) only evidence lowers it; (ii) it is bounded by its prior value; (iii) it is intensive. CK1 gives one form, a per-parameter ½log det(I + Λ⁰Λ⁻¹).
- CK4's form is the ν-averaged conditional MI per tick, sensor-capped. It fails (i) through ν (CK4 S2). It meets (iii) only under an innate constraint on the prior predictive (CK4 S1).
- CK1's form fails (ii) whenever a conditional is below the prior (X2), and its intensive average lets a newly born block (after a commit) move ℓ by only 1/d_ℬ, which is close to nothing in a large model.
- **The join:** CK4's form with both repairs. ν is uniform over lived situation classes, not occupancy time. The prior predictive per channel is ≤ r_c²/4, a structural constraint on innate priors. The read is clipped at its prior value. Then (i)–(iii) hold, and the coordinate still sees what the lived world can teach.

**X5. Need in the projection (CK1 K6 against CK4 (R)).**
- CK1 is lexicographic: minimise Δℱ subject to KL ≤ min + ε_N.
- CK4 sums the two regrets 𝒟 = KL + KL(p*[Πp] ‖ p*[p]) over allocations that all conserve the coarse moments.
- CK4's construction (lumping into a moment-matched remainder) is stronger. It conserves every coarse moment, so need cannot move a mean, and it removes CJ1's one e-projection, which CK1 still lists in K1(b).
- CK4's implicit guard is KL(A*) ≤ KL(A_free) + act-regret(A_free).
- **The join takes CK4's criterion, with CK1's explicit ε_N as a cap**, so that Theorem R's injection bound (CK6) has a stated per-tick size.

**X6. Who evicts from the store (CK4 against CK5, and CK2's κ_er).**
- CK4 (R6): when the store exceeds B_𝒮, the raw stretch with the least refinement value is reduced to its sites, counted as "the projection applied to the store" (R1).
- CK5 §4: "a stored position leaves the store only by CJ2's commit" (R2), priced by what it erases.
- CK2 §5: κ_er records written by R2.
- The join needs one place. **Proposal:** eviction is an R2 edit whose price is CK4's refinement value π_e in nats (the currency of F and κ_er), triggered by the budget. Then R1 never deletes, and every deletion is priced in one currency. Either placement keeps 2 rules; having both does not.

**X7. Engagement: conditioned (CK1) or tempered (CK2).**
- CK1 conditions blocks on the engagement index e (exact per value).
- CK2 §3.1 weights each cell's statistics by the lineage's prior engagement w_s as a power, which is the soft collapse CK1's index replaces.
- **The join:** CK1's per-index conditionals for the statistics; CK2's w_s only in the test's rate. U0′ keeps validity for any predictable w ∈ [0, 1].

**X8. Small hygiene.**
- **n_eff:** CK2 uses (Λ − Λ⁰)/I, saturating at 1/(hq). CK6 uses Λ⁰/I + 1/(hq). Use one; CK2's excludes the prior's pseudo-count from "what the block knows from living".
- **Symbols:**
  - ι is CK1's index roots, CK5's recall index and CK6's injections;
  - ℓ is CK1's and CK4's load and CK2's loss;
  - 𝔊 is renamed 𝔈 only in CK6.
- **The γ_amb count (CK2) should read CK5's pooled count (Prop. P)**: with several presence sets the ambiguous dimension is max(0, n − d_o(1 + Σ_p(ν_p − 1))), not the one-other max(0, n·d_r − d_oν).

---

## 3. CK1: the join written whole

### 3.1 Strongest form
- Her state is one point of one conditional-Gaussian network in Lauritzen's sense, plus a store. Its categorical roots are CJ2's structural cells and a one-slice coarsening of the configuration. Block posteriors are conditioned on the part of the index they read. The fast layer is regressed on the blocks. The act has its tilt family.
- One tick is one two-stage semi-modular Bayes step, then one family-wise moment-matching projection. Its error is **one exact identity** with named terms. Merge, weak marginalisation and family projection are one map with one defect.
- Ageing is one mean-held concentration relaxation for every conjugate family.
- The act is one Gibbs tilt at the habit's mean, valued in need units only, with curiosity a satiable coordinate.
- Under K4 (iii) the act is drawn by exact rejection from a face-free proposal, so the release is one integer per tick, and one envelope M_t sets leak, instrument strength and cost.

### 3.2 Audit (re-derived)
- **K1(b).** With order ι, θ_{r₁..r_R}, J, x, H(V) − Σ_v H(v | pa) regroups as Σ_r[H(θ_r | ι_π) − H(θ_r | ι, θ_{<r})] + [H(J | ι) − H(J | ι, θ)] + [H(x | J, ι, θ_pa) − H(x | J, ι, θ)]. The first bracket is Σ_r I(θ_r; ι_{−π} | ι_π) + TC(θ | ι), and the second is I(J; θ | ι). **True, except that the third bracket is not zero in general** (m1). C2's table is consistent: given ι = J the residual is the partition TC (0.126 and 0.078 rows), and 0 when each configuration informs one block.
- **K3.**
  - In DY coordinates the posterior mean of the mean parameter is χ/ν, so χ′ = ν′χ/ν holds it exactly.
  - Relax-then-add gives the fixed point ν* = ν⁰ + I/(hq).
  - For Gaussians, λ′ ≤ λ on the whitened eigenvalues is a covariance addition, provided hq_b ≤ 1 (a constraint on the learned rate, to be stated).
  - For Gamma blocks, K4 gives the exact martingale kernel.
- **K4(e).** Every term carries a γ, so q_a = π_hab exactly at full satiation.
- **K5.**
  - (a) is CJ4's induction with u_s = ζ_{s,N_s}.
  - (b): given the state, N_s is geometric with success probability 1/M_s, so E N_s = E M_s, and the geometric law maximises entropy at fixed mean, h_G(m) = m·H_b(1/m).
  - (c): E[ψ(u)h(ζ₁)] = E_q[ψh]/M + (E_νh − E_qh/M)E_qψ, so Cov = Cov_q(ψ, h)/M.
  - All true.

### 3.3 Objections and repairs

**S1 (serious). The floor's third job: uniform contraction of the run's own errors on learned blocks.**
- **The gap.** K3(e) argues that the stored floor q⁰ had two jobs (a stability margin; forgetting a wrong start) and that the learned rate does both. It had a third.
  - In CK6's Theorem R, which joins CK1's own projection budget to the drift, the parameter row of the error recursion is θ_b ≈ 1 − hq_b.
  - Without a floor, q^L_b → 0 in a still world (K3(e) says so), so θ_b → 1. The stationary bound d_∞ ≲ (I − Ḡ)⁻¹ῑ then has no finite value on those blocks.
  - Every per-tick injection into a parameter row is held with polynomial fade at best: CK1's own I(J; θ | ι) and D^{wm} (weakest point 1), and K6's deliberate need-allocation bias of up to ε_N nats per tick (exception 9).
- **Consequence.** CK1's two guarantees do not compose over a life on learned blocks in a still world: "need may cost belief at most ε_N per tick" and "silence never drains lived content" (K3). This is weakness 2 made precise. The cause is the floor's removal, not ε_N alone.
- **Repair (keeps the core: no floor on certainty).** Either of the following works:
  - (a) Confine need allocation to the live fast layer (CK4's (R1)–(R3)) and keep the learning copies' parameter allocations evidence-only. This is the same cut CK4 §4.4 already makes for K4. Then the parameter rows receive only need-free injections.
  - (b) Scale the guard per block, ε_{N,b} ≤ c·(hq_b)². By Pinsker the stationary need-bias on block b is then ≤ √(c/2), uniformly in q_b.

  Under either, the remaining evidence-optimal injections on non-drifting blocks are unbiased in sign. Say so beside K1(f): replay with smoothed weights is what bounds them.

**m1. K1(b)'s named split drops I(x; θ_{−pa} | J, ι, θ_pa).**
- "The term is zero, because x's law reads only its declared parents" is true of the model, not of the posterior.
- When the emission reads a block that is not a parent of x (a learned observation-noise or bias block), conditioning on o creates explaining away between x and that block.
- **Repair:** keep the term as a named entry of the identity (it is inside Σ H(v | pa) − H anyway), or declare every block read by the emission a parent of x.

**m2. K3(b)'s silence limit is min(ν_start, ν⁰), not max.**
- If ν_start > ν⁰, ν falls to ν⁰. If ν_start < ν⁰, (·)₊ leaves it.
- Relatedly, the invariant ν ≥ ν⁰ is **not** kept by conjugate updates alone, because the conditionals are themselves moment-matched mixtures after IMM mixing (§2.2) and window close. So "Σ never exceeds the prior's" holds only for conditionals that never mixed, and ℓ's bound ≤ ½log 2 (property (ii)) can fail.
- **Repair:** state the limit correctly and clip the ℓ read at its prior value (X4).

**m3. K4(b) with ℓ inside ℱ: neither the sign of v nor "weight 1, exactly".**
- ℱ = −log E_π e^{−𝒥} is concave in the posterior only when 𝒥 is linear in it.
- Q_ℓ is a forecast of ℓ, a log-det read, which is non-linear. So v = E[ℱ(post) − ℱ(post′)] is not guaranteed ≥ 0.
- The hold's information is also priced twice: once as Q_ℓ's forecast decrease, and again through ℱ's dependence on Q_ℓ.
- **Repair:** evaluate v with the ℓ coordinate removed from ℱ (ℓ prices its own information through Q_ℓ), and state "weight 1 exact" for the posterior-linear coordinates.

**m4. K5(d)'s lower bound on M_t is false, and the leak bound is loose where it matters.**
- When q_a = q^sh, M = q_max/((1 − β)q_max + βν₀) < 1/(1 − β) (check K2: 1.081 against 1.111 at β = 0.1). So "M_t ≥ 1/(1 − β), with equality when they coincide" should read "M_t ≥ 1".
- With no face influence at all, h_G(M_t) is still 0.17–0.69 nats per tick (K2). Over a window of hundreds of ticks that is a budget of tens to hundreds of nats, although the true leak is zero.
- **Repair (sharper, same proof):** I(N_{≤t}; F | o^{¬F}, tape) ≤ Σ_s E KL(Geom(1/M_s) ‖ Geom(1/M̄_s)), with M̄_s the envelope of the shadow act against its own proposal. That is face-free, hence computable, and the bound is 0 when his face does not move her act.

**m5. "One Bayes step" with non-likelihood writes.**
- The relaxation rate q_b is written by covariance matching (Mehra). Command and habit blocks are written by estimating functions (CJ5's moment loss).
- Neither is Bayes's rule on a likelihood.
- **Repair (keeps the count):** state the tick as one generalised-Bayes step, posterior ∝ prior·exp(−Σ_typed w·loss) (Bissiri, Holmes and Walker 2016), of which the likelihood, the moment loss and a Wishart-type innovation loss for q_b are three losses under the typing sentence. CK3's (M*) is already of this form.

**m6. K2: a window root that touches non-Gaussian blocks.**
- A Dirichlet, Gamma or MNIW block joined to a "joint Gaussian root in information form" needs a Gaussian surrogate in some parameterisation (log, logit), a Laplace or delta step that K1 does not book.
- **Repair:** book NG of the root at close, or keep non-Gaussian blocks out of window roots and pass their cross-information through the Schur complement of their Gaussian surrogate only.

**m7. The intensive ℓ cannot see a newly born block** (X4). A block born by commit sits at its prior and moves the per-parameter average by 1/d_ℬ. **Repair:** CK4's ν-weighted form, repaired as in X4.

### 3.4 One operation?
- **Yes: 2 write rules and 2 kinds of state, with 11 named exceptions.** The enlarged family is one family. Ageing, IMM mixing, merges and window refinement are the projection. The act is one tilt without a fixed point. The tape and N are fields of the record.
- Conditions:
  - m5 (generalised Bayes, so that q_b and the moment losses are losses of the one step);
  - S1's repair, so that its two guarantees compose.

### 3.5 Learned versus set
- **Learned:** q_b, every θ, the hazards, the habit.
- **Innate:** ν⁰ and Λ⁰ (with MNIW ν⁰ > d + 1, correctly stated); S_ℓ and σ_ℓ.
- **Computation:** ε_N, β and ν₀ (the act's law does not depend on them; the leak bound does, via M_t, which m4's sharper bound removes).
- **Not set:** hq_b ≤ 1 must be a constraint on the learned rate.

---

## 4. CK2: the universal edit test

### 4.1 Strongest form
- Every structural edit is committed when its tempered η-mix predictive beats, by log(ηF/ρ), the best hindsight fit of everything that precedes it.
  - The fit is restricted to the region the continuing block's own posterior certifies (a prior–posterior-ratio confidence set).
  - The rate is one predictable rate.
- The statistic is CJ2's minus the realised regret (U1), so the two repairs CCJ1 offered are one.
- It is an e-process under every law for which a null component is λ-central, so a still-learning null is covered whenever her model holds the truth (U2(a)).
- Her own act precedes the world only on the image her draw identifies, and the kernel's ambiguous group commits as "total effect changed".
- Merges are tested against "distinct by at least the line".
- One lever κ_er keeps erase-or-overlay open.

### 4.2 Audit (re-derived)
- **U1.** Numerator = Q_{a:t}·e^{S^{CJ2}}; dividing by D = sup_θ Π p_θ gives log E = S − (log D − log Q) = S − R^{cont}. Exact (an identity, so the "two repairs are one" claim is a reading, correctly made).
- **U0.** (m^c)^λ = ∫π p_θ^λ with π predictable; Tonelli gives E[(m/p°)^λ | past] = ∫π E[(p_θ/p°)^λ | past] ≤ 1.
- **U0′.** E[X^{ηw}] ≤ (E X^η)^w.
- **U2(a).** E[(p_θ/p_θ°)^λ] ≤ (E p_θ/p_θ°)^λ = 1.
- **U2's nuisance step.** π_0(θ°)/π_t(θ°) = Π_s(m_s/p_θ°)^{λ_s}, so the prior–posterior-ratio set is a time-uniform confidence sequence at level α_C. True without drift; Bayesian per window with drift, as stated.
- **U3.** exp(−ηδ²/2s² + η²δ²σ²_ψ₂/2s⁴) ≤ 1 iff η ≤ s²/σ²_ψ₂, and for a Gaussian residual the sandwich-matched temperature for a mean is s²/σ². Correct.
- **K5's identity.** dim(U ∩ V) = dim B + dim G − rank 𝓛 = dim ker 𝓛 when 𝓛 is injective on each factor. Correct.

### 4.3 Objections and repairs

**S1 (serious). U2(b) does not cover serial misfit, at any rate.**
- U2(b) asserts validity when η_s ≤ η̄, "the null's central rate".
- Let the world's whitened next residual have a predictable mean μ_s ≠ 0 that the null's model does not hold. This is exactly what a non-flat continuous part f of CK3's misfit block describes, and what any model with missing serial structure produces. Then for alternatives θ with δ in the direction of μ_s, E[(p_θ/p_θ°)^η | past] = exp(−ηδ²/2 + ηδμ_s + η²δ²σ²/2) > 1 for small δ and every η > 0 (check K1: 1.0017 at μ = 0.1, η = 0.25; 1.046 at μ = 0.3, η = 0.5).
- So the central rate is 0, the bound P ≤ 1/A has no class to hold on, and **retiring D̄ removed the one term that charged this** (CK3's predictable-mean margin).
- Second, the rate. CK2 reads η_s as "the host's tempering", which CK3 sets from the long-run functional 1/φ. The per-tick condition needs the one-step functional, and with alternating errors φ < σ², so 1/φ > 1/σ² ≥ η̄.
- **Repair (X1; keeps the hindsight denominator, U1 and the one-block unity).**
  - Add CK3's misfit edit (AR coefficients and scale of the whitened residual, fitted in hindsight like every preceding edit) to 𝒩(e) for every content edit e. CJ2's clause (i) already orders it first.
  - Read the rate as λ_s = w_s·(1 ∧ 1/σ²⁺_ψ) from the same misfit block.
  - Then Gaussian serial misfit is in the null's model, U2(a) applies, and no margin is needed.

**m1. U3 covers location alternatives only.**
- The edit grammar has volatility edits, and merges change scale.
- For a scale alternative under a misspecified residual, the central condition involves E exp(c·z²). That needs a sub-exponential condition on z² and gives a different rate.
- **Repair:** the rate is the minimum over the edit kinds' central rates, all read from the same misfit block (it holds the residual's law). State the scale case beside U3.

**m2. U6's drift is r²/8, not r²/4.**
- When the causes coincide, the best fit constrained to separation ≥ r sits at ±r/2, costing (r/2)²/2 per engaged tick (check K6: 0.0308 and 0.1232 against r²/8 = 0.0312 and 0.125).
- The conclusion (linear-time merges) stands.

**m3. The γ_amb regrouping rotates the basis under open cells.**
- Own_id and amb are a basis read "refreshed at window close". Coordinate groups define ties (tied on Γ∖g) and every open cell's statistics, so a basis change at close re-defines live cells and existing children.
- **Repair:** write ties as linear-subspace constraints (basis-free), freeze the basis per cell at its start (as CK3 freezes tempers), and use the refreshed basis only for new cells.

**m4. U5(b)'s information rate uses the plain projection P_own_id.**
- The identifiable information about ΔB is what remains after profiling the through-other coefficients: the component of 𝓛(ΔB, 0) orthogonal to V, a Schur complement.
- **Repair:** replace ‖Σ^{−1/2}ΔB P_own_id‖² by that Schur form. The rate is smaller, and the commit delay correspondingly longer.

**m5. The κ_er trigger fires in silence.**
- Under the join's mean-held relaxation, KL(q^rec ‖ q^now) grows as concentration relaxes, with no content erased, so silence writes records.
- **Repair:** measure 𝔈 between the record and the live block at matched concentration (the mean part), so only moved content counts.

**m6. The null's "drift model" for non-Gaussian blocks.**
- The Kalman marginal given θ_a exists for Gaussian blocks. For Gamma, Beta and Dirichlet blocks the join's relaxation was stated only as a move of the posterior, which has no likelihood.
- **Repair:** the explicit kernel of X2 for Gamma blocks; a no-drift null within the window for the others (valid and slightly conservative).

**m7. Engagement as a power.** The cell statistics should be CK1's per-index conditionals, with w_s only in the rate (X7).

### 4.4 One operation?
- **Yes: R2 is this part's one rule, and it adds 0 kinds.**
- κ_er's record-on-erase is an R2 write only under the reading "R2 = any write triggered by a nats statistic crossing a nats price". State that definition once, because X6's eviction and CK5's merges of stored positions then fall under it too.

### 4.5 Learned versus set
- **Clean.** ρ and π are learned; η is a read; α_C, F and A are derived; κ_er is the operator's lever.
- α_C = W_hρ_e/(ηF_e) needs α_C ≤ 1, a constraint on the window, to be stated.

---

## 5. CK3: one misfit spectrum

### 5.1 Strongest form
- One persistent learned block 𝔪 holds a spectral measure of how her model's whitened moments depart from the world's: an AR density plus an atom at zero, per channel group and pooling class.
- CJ1's temperature is its density at zero, CJ2's margin its one-step law, and CJ5's bias variance its atom.
- One variance function φn + χτ²n² makes SafeBayes-type tempering and Miller–Dunson coarsening two regimes, chosen per block by whether the act reads it as a cause.
- The atom is identifiable only from her own exogenous acts.
- Every block's write is CJ5's two-group loss with a persistent bias, so CJ1's typing sentence becomes a prior.

### 5.2 Audit (re-derived)
- **M1.**
  - CJ2's Hölder step: E_Q[(ℓ/q)^η] ≤ (∫ℓ)^η(∫Q^α q^{1−α})^{1−η} with α = 1/(1 − η), which is exp(ηD_α(Q ‖ q)). So the divergence needed is the world's from her model's, as CK3 uses.
  - For 𝒩(μ, σ²) against 𝒩(0, 1) it is finite iff α + (1 − α)σ² > 0 ⇔ η < 1/σ² (σ² > 1).
  - Correct.
- **M2.** GLS information n²/(φn + τ²n²), so η_eff = 1/(φ + τ²n). At φ = 1, α := 1/τ², this is ζ_n = 1/(1 + n/α), and for Gaussian location with a flat prior the two posteriors coincide.
- **M3(a)–(c).** The Schur complements check, including the stationary Λ⁰ + 1/(τ² + hq/i).
- **M6(b).** A persistent shift of a model moment is absorbed by relabelling the pseudo-true value. Only a moment valid in the world's measure that does not move with her parameters separates it.

### 5.3 Objections and repairs

**S1 (serious). φ_c is infinite as written, so every temperature is 0.**
- φ_c = E[σ²_c/(1 − Σ_ℓa_{c,ℓ})²] is a posterior expectation.
- Under the Normal–Inverse-Gamma factor of §1.2 the marginal of Σa is a Student-t, which has positive density at Σa = 1. Near that point the integrand behaves like (1 − Σa)⁻², which is not integrable. So φ_c = +∞, φ_b = +∞ and η_b = 1 ∧ 1/φ_b = 0 for every block that touches channel group c.
- Check K5: the truncated integral grows without bound as the excluded band shrinks (2.21, 2.22, 2.38, 3.09 at bands 10⁻², …, 10⁻⁵, for a tight posterior; the plug-in value is 2.04). For a newborn's wide posterior the divergence is visible immediately.
- **Repair (one line, keeps the core).** Any of:
  - read φ_c at the posterior mean or median of (a, σ²);
  - use 1/E[(1 − Σa)²/σ²];
  - restrict the AR factor to the stationary region (a truncated NIG), with an upper posterior quantile if conservatism is wanted. This matches how σ²⁺ is already read for the test.

**m1. Which predictive the innovations are of, and the loop.**
- §3.1 keeps the living copy untempered. §3.6 says the innovations are those of the "projected, pruned, linearised and tempered" run predictive.
- If they are the living copy's, the predictive still uses the tempered θ-marginal of the learning copies (two-stage SMI). So φ depends on η: η → learning copy → predictive → innovations → φ → η. Read at window start, this is a lagged iteration, and its stability is not argued.
- **Repair:** state that the innovations are the living copy's. Show the map is monotone: lower η widens Σ_θ, which widens S + ZΣZᵀ, which shrinks the whitened innovations, which lowers φ. It is therefore self-correcting, and with damping it has a fixed point.

**m2. τ²'s update needs the Ω̄-orthogonal projector.**
- tr(Ω̄_b⁻¹P_bE[δδᵀ]P_b) has expectation τ²r_b only when P_b is Ω̄_b-orthogonal (or the coordinates are whitened). A Euclidean projector biases τ² when Ω̄_b is not isotropic.
- **Repair:** state P_b in Ω̄_b's metric.

**m3. M2's reading of Miller and Dunson.**
- The curves are equal at α = 1/τ².
- Read as a discrepancy prior, a Gaussian bias of variance τ² has expected KL τ²/2. An Exp(α) prior with the same mean would have α = 2/τ².
- **Repair:** say "the same power curve", not "their prior plays the atom's role".

**m4. M5 still rests on CJ2's learning-predictive mixture null.** The interface "CK2's charges add" does not match CK2, which removed the mixture. **Repair:** X1 (the misfit edit inside CK2's hindsight null), which also makes the per-cell freeze and the factor ½ in η^test unnecessary for validity.

**m5. Ageing in the two-sided form** (§2.4) adds certainty below the hyperprior's concentration. **Repair:** CK1's one-sided form (X2).

**m6. The factor ½ costs power.** η^test = ½(1 ∧ 1/σ²) is half the valid rate under Gaussian misfit. Under X1 it can be 1 ∧ 1/σ²⁺_ψ.

### 5.4 One operation?
- **Yes: 0 rules and 0 kinds added.**
- 𝔪 is a product of conjugate factors written by the tick (an estimating function one level up). This is a generalised-Bayes loss in the sense of CK1 m5.
- Its prequential sites are store records typed never-replayed.
- The misfit edit is R2 on one more coordinate group.

### 5.5 Learned versus set
- **Learned:** a_c, σ²_c, τ²_f, δ_b, q.
- **Hyperparameter:** L_m.
- **Structural and argued:** the pooling classes and χ_b. χ_b is a typing read (is the block read causally?), not a hand table.
- **The exchangeability assumption** is honestly the one untestable assumption (M6(b)).

---

## 6. CK4: need sets the resolution; satiable load

### 6.1 Strongest form
- Inside the one projection, every approximation choice is chosen by the regret of the tick's two decisions in one unit: which components stay resolved, merges, covariance rank, index-conditioning, replay order and retention.
  - KL for the forecast;
  - the act's free-energy regret, which is Lacoste-Julien et al.'s d_L.
- Every allowed choice conserves the coarse moments, by lumping into a moment-matched remainder. So need decides resolution, never a mean, and the selection is sign-blind.
- Curiosity is the present-gated transport of one innate coordinate: lived-site-averaged conditional MI, capped by sensor capacity. With it, κ_I ≡ λ⁰ becomes a derived rate, zero at satiation.

### 6.2 Audit (re-derived)
- **S1.** F_p(ρ) − F_p(p*_p) = KL(ρ ‖ p*_p) for the Gibbs objective, so KL(p*_q ‖ p*_p) is the act's regret.
- **S2.** A grouped collapse conserves the group masses, means and covariances, hence the coarse moments. The claim is true for the map CK4 defines (see m1 on its name).
- **S3.** c″ = σ⁻²1[b ∉ S]; equal first two moments leave only the stop-loss tails beyond the set edges.
- **L2(b).** I(θ; ō | Y) ≤ I(θ; ō) for ō ⊥ Y | θ.
- **L4.** First order in ΔI.
- **A1.** Every term carries its γ.

### 6.3 Objections and repairs

**S1 (serious). L1's cap needs a constraint on her own prior that is not stated.**
- L1 bounds I(f; ō) using Var(f_c) ≤ r_c²/4, because "the emission passes through the sensor's range".
- But ℓ is computed **under her own model** (§2.1: ½log det(I + S_J⁻¹Z_JΣ_θZ_Jᵀ) in a linear-Gaussian component), whose predictive mean is unbounded. Its prior predictive variance per channel is Σ_b(ZΣ⁰_bZᵀ)_cc, which grows with the number of blocks a channel reads.
- At the prior the load is ½log(1 + that sum/ρ_c), which grows like ½log(model size) (check K7: 0.55, 1.75, 3.12 nats at d = 2, 32, 512 against C_o = 0.35). CK4's own C4 "range ignored" row shows the same.
- So the headline "never larger than C_o whatever the model's size" is true only if her innate priors respect the sensors.
- **Repair (keeps the core).** Make it an innate structural constraint: the prior predictive variance of every channel is ≤ r_c²/4 (fan-in-scaled block priors, the standard initialisation scaling, stated as a sensor fact). Or compute ℓ through the sensor's saturating map. Either way L1 then holds with the stated proof.

**S2 (serious). ν is lived occupancy, so dwelling lowers the load without evidence.**
- L2's no-dark-room argument holds ν fixed at the decision, and within one decision that is exact.
- But ν is "the occupancy of lived situations as recorded in the store's sites", so it changes as she lives. A long stretch where observations teach little about θ adds sites there, shifts ν toward them, and lowers ℓ = E_ν I(θ; ō | s) with **no evidence** about the situations she has left.
- The coordinate then satiates by habituation of occupancy: the dark room at the occupancy time scale. This also fails CK1's property (i), "only evidence lowers it".
- **Repair.** Define ν as uniform over lived situation **classes** (committed causes or configuration clusters), each counted once when first lived and never re-weighted by dwell time. Or use the maximum over lived classes. The load stays satiable (L3), capped (with S1's repair) and evidence-only (L2 then holds across decisions).

**m1. "Π_A is an m-projection onto an exponential family."** A mixture family is not an exponential family, and the argmin of KL over mixtures is not moment matching. Conservation holds because Π_A is a grouped collapse with fixed groups. **Repair:** name it so. S2's proof is the collapse's, not Koller and Friedman's.

**m2. v^dec with E inside ℱ.** As CK1 m3: the load is non-linear in the posterior, so v^dec's sign is not guaranteed, and the load's information is priced in both Q_E and v^dec. **Repair:** evaluate v^dec with E's term removed from ℱ.

**m3. Across ticks.**
- The guarantee is per tick (§12 says so).
- With CK6's Theorem R the accumulated deviation is bounded by Σ G-products × the per-tick KL sacrificed. CK4's implicit per-tick bound on that is KL(A*) − KL(A_free) ≤ act-regret(A_free).
- **Repair:** state this bound, add CK1's ε_N as an explicit cap (X5), and keep parameter-row allocations need-free (CK1 S1(a)), so the parameter rows cannot accumulate it.

**m4. Eviction.** Conflicts with CK5 §4 (X6). **Repair:** one place, priced in nats.

**m5. Habit features restricted to 𝒬_0.** Correctly named as structural. Say beside it that CK5's recall index ι is fine structure, so a habit that reads recall would break S4. The habit must read recall only through its moment-matched effect on the stalks.

### 6.4 One operation?
- **Yes: 0 rules and 0 kinds added**, with eviction counted inside a rule (X6).
- It removes one exception (CJ1's e-projection) and one place (κ_I/λ⁰).

### 6.5 Learned versus set
- **Innate:** u_E, σ_E, r_c, ρ_c.
- **Structural:** the unit weight between the two regrets (any positive weight keeps S2–S6, correctly stated).
- **Missing from the constants table:** S1's prior constraint.

---

## 7. CK5: recall read and port set

### 7.1 Strongest form
- Per head, a recall index over stored positions and archived causes is one more categorical coordinate of the configuration.
- It is drawn by a mixture-of-experts gate comparing her present belief with stored beliefs (keys) by a product kernel with a learned tolerance, followed forward by a learned stickiness, and scored by what follows. Its values are the innovations her current laws leave unexplained, so recall fades as replay consolidates.
- Softmax attention is the gate's one-tick, point-belief, equal-norm limit.
- Persons are the same read over level-1 copies with injective binding.
- Prop. P: separate presence sets identify her direct effect beyond CJ5's one-other kernel, and simultaneous company does not.
- No rule and no kind are added.

### 7.2 Audit (re-derived)
- **R2.** −½‖m − k‖²/σ² = m·k/σ² − ½‖k‖²/σ² − ½‖m‖²/σ². With equal norms the middle term is constant, and the last cancels.
- **The product kernel.** ∫𝒩(x; m, R)𝒩(x; k, R′)dx = 𝒩(m; k, R + R′).
- **The gate.** Σ_ι ĝ = 1 per J, so keys never move J's weight. CK5's discipline holds: only the observation scores.
- **(Sep).** As an inequality: log(w_j/w_i) = log(π_j/π_i) − ½D² − nᵀΔ, and Cauchy–Schwarz.
- **Prop. P.**
  - Per presence set the strictly proper part fixes δG_p from δB.
  - The leading polynomial equation C·δB = 0 is shared, leaving d_o(ν_p − 1) specific equations. That gives (a).
  - Pooled unknowns n(1 + P) against n + d_oΣν_p gives (b).
  - V = δB gives (c).
  - (d) is CJ5's count.

### 7.3 Objections and repairs

**S1 (serious). The capacity claim does not follow from (Sep), and (Sep) is vacuous where it was checked.**
- The noise term in (Sep) is ‖n‖D, with ‖n‖ the norm of the whole stacked noise, about √(Ld). For stretches whose whitened predictions differ like random vectors with per-dimension signal-to-noise s, D² ≈ 2sLd. The exponent is then about Ld(−s + √(2s)), which is **positive unless s > 2**.
- In CK5's own sep2 regime (keys 𝒩(0, 1) per coordinate, unit noise, so s = 1; the text says "random unit keys") the bound evaluates to 1.1·10⁸, while the true wrong mass is 0.003 (check K3). "The bound holds in all 800 cases" is true because it is vacuous.
- The stated capacity, log N ≲ L·d·½log(1 + s), is Shannon's capacity of the Gaussian channel. It is achieved by ML decoding (which the posterior's argmax is) over **random Gaussian codebooks**. It is not what the union bound gives, and lived stretches are not random codewords.
- **Repair (keeps R3's message: separation accumulates with cue length).**
  - Bound the cross term by the Gaussian tail of nᵀΔ_{ij} (variance D²_{ij}) and a union over j. With probability ≥ 1 − δ, 1 − w_i ≤ Σ_{j≠i}(π_j/π_i)exp(−½D²_{ij} + D_{ij}√(2log(N/δ))).
  - Recall is then reliable once D²_min(L) ≳ 8log(N/δ). That is linear in L·d·s, the union–Bhattacharyya (cutoff-rate) order s/4 per dimension, against capacity ½log(1 + s) ≈ s/2 at low s.
  - State capacity in terms of the actual stored set's D²_min(L), and cite random coding only as the ceiling.

**m1. R4's "erasure at zero price" ignores the noise floor.**
- d_ι = x̄_{s+1} − f_θ(x̄_s, ·) contains the smoothed process-noise realisation, whose size tends to the smoothed noise level, not to zero, as the laws learn.
- Recall of a fully consolidated stretch is suppressed by the **value evidence** (it does not predict the present), not because d → 0. The information an erasure destroys is the realisation, which is not zero nats.
- **Repair:** price erasure by the posterior KL with and without the entry, which is near zero only when the entry is rarely selected and adds little predictive value. Or whiten d by the law's residual covariance and store only its structured part.

**m2. The release statement** (§6.3) is CCJ1's interim restatement. Adopt CK1's face-free rejection theorem (X3).

**m3. Eviction only by commit** conflicts with CK4 (R6) (X6).

**m4. Stale keys are not caches of the current point.**
- Keys computed under the θ of a window's last replay are not a function of the current (q, 𝒮) unless the store holds them.
- **Repair (keeps the count):** say they are store entries written by replay, which is R1 on stored data.

**m5. The binding and recall indices are not carried conditionally** (I(ι; θ), I(β; θ) logged). That is fine as stated. But CK1's family offers exactly this: β is a natural index root for the copy blocks, and CK5 already conditions copy blocks on the binding through site splitting. Say that β is one of CK1's index roots, so the identity of K1(b) books it.

### 7.4 One operation?
- **Yes: 0 rules and 0 kinds added, under m4's reading.**
- The read is a sample site. Its posterior is written by the condition, and its blocks by the tick. Re-engagement is a beam top-up (the projection). Storage is window close. Erasure and merges of stored positions are R2.

### 7.5 Learned versus set
- **Learned:** π, α, ρ, Σ_h, γ_h, κ_c, Σ^id_c, π^𝒞, α_𝒞, G_c, Δ_c, B̄, Δ^B_S.
- **Structural and argued:** the innovation as value; confinement to class rec; hardware tracks; B shared under a learned tie.
- **Computation:** the index projection P and |𝒯|, with the certified pruning bound (correct: the projected distance lower-bounds the whitened one).

---

## 8. CK6: run forgetting

### 8.1 Strongest form
- Forgetting is stored only as the variance-only predict.
- A new elementary lemma (Lemma X: a cross-ratio bound with evidence-tilted TVs) gives an exact recursion for the smoothed in-tick interaction (Theorem S). It shows CJ6's O(L^em) conjecture false in the sticky regime: the factor is the joint survival time 1/(1 − TT′).
- Theorem F then holds unconditionally, with the eight-head headline honestly withdrawn in its per-head form.
- A good-set comparison needs no interaction bound.
- One inequality d_t ≤ G_td_{t−1} + ι_t joins joint forgetting, Schur content forgetting, drift contraction, the corrected projection budget and commit epochs.

### 8.2 Audit (re-derived)
- **Lemma X.**
  - With u = Mβ_{j′}, u′ = Mβ_{k′}, v = u/u′: D = log E_{α̃_j}v − log E_{α̃_k}v, with α̃_a ∝ α_au′. Then |E_pv − E_qv| ≤ TV·osc v and E_qv ≥ min v.
  - log v(z₁) − log v(z₂) = log E_{β̃^{(z₂)}_{j′}}r − log E_{β̃^{(z₂)}_{k′}}r, with r = M(z₁, ·)/M(z₂, ·) and osc log r ≤ L(M).
  - Both steps check. The tilting is essential: Birkhoff's diameter is tilt-invariant, and raw TVs fail (CK6's K3).
- **Theorem S.**
  - β_t = α_{y_h}ᵀW_{t+1}β_{y_{h′}}, with rows of P^h, P^{h′} and W_{t+1} = Σ_{z_r}P^r w_{t+1}. So the mixed difference of log β_t is Lemma X's D.
  - (S2)'s brackets: the first is ≤ the pinned oscillation, the second is Lemma X's first step.
  - (S0) by the Hilbert diameter.
- **The fixed point.** L = L^em + log(1 + τ(e^L − 1)) gives e^L = (1 − τ)/(e^{−L^em} − τ).
- **The refutation.** The online tanh(L^em/4) is violated by the exact smoothed C by up to 10.7× in CK6's exact two-head smoothers, and L^w/L^em tracks 1/(1 − TT′). The headline's form (a constant-factor O(L^em)) is refuted. The finding stands.

### 8.3 Objections and repairs (all minor)

**m1. Units in Theorem R.**
- The parameter rows of d_t are mean errors in each block's posterior metric, but ι_t's parameter part is converted from KL by Pinsker into TV.
- **Repair:** for Gaussian blocks use ‖Δm‖_Λ ≤ √(2KL) (from KL ≥ ½‖Δm‖²_Λ). For other families use a transport inequality in the block's Fisher metric. The assignment rows stay in TV.

**m2. θ_b's formula double-counts I.** In the dwell, the precision before the update is Λ* − I (with Λ* = Λ⁰ + I/(hq), relax then add). So θ_b = 1 − I/Λ* ≈ 1 − hq. Same first order.

**m3. Theorem R's contraction fails in still worlds under the join's floorless drift.** CK6 says "polynomial fade" honestly. Cross-reference CK1 S1, whose repair is what makes Theorem R's stationary bound finite on learned blocks.

**m4. Theorem F′'s proof is a sketch.** "In the coupled stationary law the boundaries have the marginals R_t(x, ·)" needs the coupling to be the one Dobrushin's iteration constructs. **Repair:** state it as the comparison theorem's coupling (Georgii Thm 8.20 form) with the good-set restriction, and write out the one-site interpolation step.

**m5. The non-Gaussian relaxation.** CK6 claims a dilation only for Gaussians. The Gamma case has the explicit martingale kernel of X2 (check K4). Take CK1's one-sided form for conditionals below the prior.

### 8.4 One operation?
- **Yes: 0 rules and 0 kinds added.**
- Every statement is a read of the one emission's Gram matrix and the store's backward pass. None feeds a write.

### 8.5 Learned versus set
- **Clean.** q_b is learned; the prior concentrations are innate; the lag and good sets are reads.

---

## 9. Picks, joins, unity, the strongest operation

### 9.1 Most original and boldest
- **Most original: CK3.**
  - "How far she trusts her own model" becomes one second-order object, a spectral measure. The line's three currencies are exactly its density at zero, its one-step law and its atom, and each is assigned to the read that needs it (sites sum windows, so they need the long-run functional; Ville runs tick by tick, so it needs the one-step functional).
  - Its M6 is a clean, general principle: the persistent part of model misfit is unidentifiable from any path of her own predictions and identifiable only against an exogenous reference, of which she owns one, her draw.
  - Runner-up: CK6's Lemma X, small and new.
- **Boldest: CK5.**
  - It adds the first nonparametric, growing component to the state: every lived window is addressable by content, followed forward and scored by what follows. It adds an open set of persons with exclusion.
  - It claims both are sample sites of the one tick with no new rule.
  - Prop. P is a genuinely new identification count.

### 9.2 Joins and special cases
- **CK2's array is CK1's κ root.** CK2's read 1 is CK1's condition on it; CK2's test is a read of CK1's carried point and store.
- **CK3's (M*) at χ = 0 with no group 1 is CK1's learning copy at η = 1/φ.** CK5's (B, G_c) per presence set is (M*) at χ = 1 with group 1. CK3's misfit edit belongs inside CK2's null (X1).
- **CK1's K6 is a lexicographic special case of CK4's (R).** CK4's lumping replaces CK1's pruning e-projection, and CK1's K1 budget becomes CK4's first term.
- **CK1's ℓ(i)–(iii) are a specification; CK4's load, repaired (X4), is a form meeting it.**
- **CK5's recall index and binding are two more of CK1's categorical roots** (CK5 m5). CK5's archived-cause re-engagement is CK2's archive read by content. CK5's verbatim store is the stretch-level analogue of CK2's κ_er records.
- **CK6's Theorem R takes CK1's K1 identity as its injection and CK3's η as its parameter-row factor.** Its n_eff is CK2's line under drift.
- **CK5's Prop. P generalises the count CK2's γ_amb reads** (X8).

### 9.3 Unity: the count with each design in the join

| Design | Rules added | Kinds added | Join with it | Condition |
|---|---|---|---|---|
| CK1 | (host) | (host) | **2 / 2** | m5 (generalised Bayes); S1's repair for its guarantees to compose |
| CK2 | 0 (R2) | 0 | **2 / 2** | R2 defined as "a nats statistic crosses a nats price"; κ_er's record inside it |
| CK3 | 0 | 0 | **2 / 2** | 𝔪's AR factor and τ² written as losses of the one step |
| CK4 | 0 | 0 | **2 / 2** | eviction placed once (X6) |
| CK5 | 0 | 0 | **2 / 2** | keys and values are store entries written by replay (m4); store merges are R2 |
| CK6 | 0 | 0 | **2 / 2** | none (reads only) |

**The join after CK: 2 write rules** (the tick: predict with the one-sided relaxation, one generalised-Bayes condition over index, fast causes, blocks and act, one need-calibrated moment-conserving projection; the priced commit: structural edits, merges, records and, by X6, evictions) **and 2 kinds of state** (one point of CK1's enlarged carried family, now with the recall, binding and misfit blocks; the store). The four contradictions Report 86 named are settled:
- the act's centre: CK1 and CK4 agree, the habit's mean;
- the forgetting form: X2, CK1's one-sided form;
- the instrument under reading (iii): the first proposal's draw, used consistently by CK1, CK3 and CK5;
- the misfit currency: CK3's block, with X1 for the test.

### 9.4 Strongest operation(s)
- **Strongest single designs:** CK1, the host, mathematically the most complete after its repairs; and CK2 with X1's repair, which makes it a valid test under a learning and serially misfit null.
- **Strongest operation:** the join of §9.3, with CK6 as its proof layer. Theorem R, with CK1 S1's repair, is what turns "one projected tick" into a statement about the run actually executed.

---

## 10. Checks (/tmp/claude-0/cck1/checks.py; equations only)

| Id | What | Result |
|---|---|---|
| K1 | max over δ of E[(p_θ/p_θ°)^η \| past] for Gaussian location when the residual has predictable mean μ | μ = 0: 1.0000 at every η; μ = 0.1: 1.0017 (η = 0.25), 1.0050 (0.5); μ = 0.3: 1.0151, 1.0460 → no positive central rate |
| K2 | CK1's envelope with q_a = q^sh = 𝒩(0, 1), defensive uniform on [−5, 5] | β = 0.05, 0.1, 0.3: M = 1.039, 1.081, 1.290 (< 1/(1 − β) = 1.053, 1.111, 1.429); h_G(M) = 0.17, 0.29, 0.69 nats per tick with no face influence |
| K3 | (Sep)'s exponent per unit Ld, −s + √(2s); (Sep) evaluated in CK5's sep2 regime (d = 4, L = 8, N = 1000, s = 1) | positive for s < 2; at s = 1 the bound is 1.1·10⁸ against a true wrong mass of 0.0029; union–Bhattacharyya rate s/4 vs capacity ½log(1 + s) |
| K4 | λ′ = (α/α′)Bλ, B ~ Beta(α′, α − α′), from Gamma(8, 2) to α′ = 3 | mean 4.004 (target 4.000), variance 5.348 (5.333), KS p = 0.13; E[λ′ \| λ = 2.5] = 2.502 (martingale) |
| K5 | E[1/(1 − a)²] under a Student-t(20) posterior at 0.3 ± 0.1, excluding \|a − 1\| < ε | 2.205, 2.221, 2.381, 3.092 at ε = 10⁻², …, 10⁻⁵ (integrator flags divergence); plug-in 2.041 |
| K6 | U6 drift when causes coincide, separation ≥ r | 0.0308 and 0.1232 at r = 0.5, 1 (r²/8 = 0.0312, 0.125; r²/4 = 0.0625, 0.25) |
| K7 | ½log(1 + Σ prior variance) for one channel at d unit-variance parameters, ρ = 1 | 0.55, 1.75, 3.12 at d = 2, 32, 512 against C_o = 0.35 for r²/4 = 1 |

---

## 11. Proposed slots for round CL (widening; 4 of 6 from fields not used so far)

The fields used so far are those listed in the report's history (attention, SSMs, Bayesian filters and clocks, optimal transport, operator theory, path algebra and path signatures, nonequilibrium physics, multi-target tracking, causal decision theory, PSRs, hippocampal maps, categorical cybernetics, sheaves, intrinsic motivation, filter stability, system identification, information geometry, effect handlers, evolutionary dynamics, change detection, allostasis, renormalisation (CH4); this round, e-values, robust Bayes and loss-calibrated inference). The four new fields below do not appear in any design of rounds CA–CK.

| Slot | Starts from | Object |
|---|---|---|
| **CL1** (new field) | **Stein's method and score-based discrepancies** (kernel Stein discrepancies; Stein operators of the model's own score) | Her own model's misfit measured without a normaliser and beyond the Gaussian family. The misfit block's continuous part as a learned Stein discrepancy of her innovations, giving the central-condition rate for heavy tails and scale alternatives (the weakest point CK2 and CK3 share), and a certificate for non-conjugate blocks. One block, no new rule; compared with CK3's spectral form |
| **CL2** (new field) | **Source coding with side information** (rate–distortion; Wyner–Ziv; the information bottleneck as its special case) | What the store keeps, as one code whose decoder has the laws as side information. CK5's innovation value as the Wyner–Ziv residual; eviction, κ_er records and merges of stored positions priced as one rate in nats (settling X6); recall capacity derived from the code's rate and the stored set's distances, not from random codebooks (CK5 S1) |
| **CL3** (new field) | **Learning in games and calibration** (fictitious play, no-regret dynamics, Foster–Vohra and Dawid calibration) | Copies of others as learners whose response laws adapt to her acts. What happens to CK2's validity (a null that learns from her), to CK5's Prop. P (presence sets when the others adapt), and to the instrument (her draw as excitation of a reactive system); calibration as the guarantee her forecasts of a learning other can have. Nothing named; behaviours only as illustrations |
| **CL4** (new field) | **Geometric numerical integration and operator splitting** (Lie–Trotter and Strang splitting, order conditions, structure-preserving integrators) | The tick (predict, relax, condition, project) as one splitting step of one continuous-time generator. What order it has, which invariants (moment conservation, mean-holding, proper limits) the splitting preserves, what the learned clocks mean as step sizes, and whether "one operation, defined once" can be stated as one generator rather than a composition |
| **CL5** (deepening) | CK1 + CK2 + CK3 + CK4 + CK5 | **The join written once more, with this round's settlements:** CK1's one-sided relaxation; CK1's release; CK2's hindsight test with CK3's misfit edit in the null and the one-step rate (X1); CK4's moment-conserving need projection with CK1's ε_N cap; CK4's load with ν over classes and the prior-range constraint; CK5's read and binding as index roots; one placement of eviction; the count with every exception named |
| **CL6** (deepening) | CK6 + CK1 S1 | **The run's error bound made uniform:** Theorem R with the Lipschitz couplings recomputed for the join, the need-allocation bias kept off the parameter rows or scaled by (hq_b)², the accumulated need dependence across ticks (CK4's weakest point) bounded, and CK5's (Sep) restated with a valid cross term |

---

## 12. Sources

**Design documents:** CK1–CK6 (round CK); 00-brief.md; critic-CCJ1.md (round CJ) and the CCJ2 and CCJ3 ledgers as quoted by the designers; report.md (summary, Report 86, open questions); problem-core-operation.md; brief.md.

**Used from prior reading (bibliographic, not re-read this round):**
- Bissiri, Holmes and Walker, *A general framework for updating belief distributions*, JRSSB 78 (2016) (generalised-Bayes losses);
- Smith, *A generalization of the Bayesian steady forecasting model*, JRSSB 41 (1979), and Harvey and Fernandes, *Time series models for count or qualitative observations*, JBES 7 (1989) (the Gamma–Beta multiplicative random walk, K4);
- Cover and Thomas, *Elements of Information Theory*, ch. 9–10 (Gaussian channel capacity, random coding);
- Gallager, *Information Theory and Reliable Communication* (1968) (union–Bhattacharyya bound, cutoff rate);
- Koller and Friedman (2009) ch. 8;
- Diaconis and Ylvisaker, Ann. Statist. 7 (1979);
- Georgii, *Gibbs Measures and Phase Transitions* (2011), Thm 8.20;
- the remaining sources as cited by the designs.
