# Critic CCI1 on round CI: mathematics and internal consistency (CI1–CI6)

Critic CCI1, round CI (widening), 2026-12-14. Angle (00-brief.md, Critique): shapes, well-definedness, claimed derivations and theorems re-derived, stability, what is learned versus set. Main thread of the round: unity (one operation, defined once).

**Read:** 00-brief.md; problem-core-operation.md; brief.md (Goal, Principles); the summary and Report 84 of report.md; CI1–CI6 in full; critic-CCH1.md (to check whether CI6 repairs the round-CH serious objections).

**Checks run** (equations only; no behaviour, no partners, no benchmarks), in /tmp/claude-0/cci1/:
- ci1_meanfield.py: one step of CI1's (T) over the product family against the Schur complement;
- ci1_capacity.py: CI1's Prop. 4(c) ("a cluster holds at most its inflow over its floor") on one scalar Gaussian cluster;
- ci1_bkterm.py: whether the projection term in CI1's (BK′) is the multi-information I_t;
- ci1_tensor*.py: whether the input-free KL contraction coefficient of a product kernel is the max of the factors';
- ci3_beta.py: CI3's selection intensity β under a correct model;
- ci4_evalue.py: CI4's e-value (E) and commit (C) on one deterministic stream;
- ci6_u5joint.py: CI6's Prop. U5 when B is not known independently of G.

Results are in §11.

---

## 1. Summary

| Design | Fatal | Serious | Minor | What re-derives |
|---|---|---|---|---|
| **CI1** dual-affine step | 0 | **3**: (S1) the step (T), solved over the product family 𝒬, is mean field (an e-projection, in CI1's own terms). Its cluster precisions are the diagonal blocks, not the Schur complements Prop. 2(b) claims. (S2) Prop. 4(c)'s capacity "inflow over floor" is false: KL of steps is not additive along a path, and held information scales as credit/ε², not credit/ε (check: H = 1.52 nats where credit/ε = 0.011). (S3) (BK′) is not a rate: the predict factor is the slowest floor, the evidence term has no lower bound, and the projection term is not I_t (its ratio to I_t ranged from −53 to +54) | 6 | Prop. 1 (conjugate and Kalman cases); Prop. 3(b)'s closed form (½log 3 = 0.549 at η = 1; 0.284 at η = 0.5); Prop. 4(a) (Bregman three-point); Prop. 4(b); (E) (chain rule) |
| **CI2** handled tick | 0 | **2**: (S1) the ledger's per-block tempering, "scale_τ for the purpose of θ_b", is a cut, not a handler of `tick`. It lies outside the one denotation that Prop. 7 measures every approximation against, and by Thm 2's own test it depends on the representation. (S2) Thm 3 (K4 as noninterference) is false as stated: the act reads the full run, so the decision record that the writes read is H-labelled | 6 | **Thm 1(a)** (substitution under (N1); (Disc) under (N2), since the forecast's re-sourcing leaves no score); **Thm 2** (H2 re-derived: P(X = 1, X′ = 0) = 0 and 0.3); Thm 4 under its stated hypothesis; Prop. 5 (Gibbs); H1's TE row (0.98) by hand |
| **CI3** one generation map | 0 | **3**: (S1) (ET) is a stationary retention result, not the joint forgetting-of-start bound the line lacked. (S2) Per-block selection intensities are not one selection map on joint lineages; they make a cut. (S3) β is set by the realised selection KL against an expected budget, so under a correct model β < 1 in 20–30 % of windows at P·I ≤ 1, exactly on the large-innovation windows | 6 | Prop. 1 (Price = Kalman); (ET)'s threshold κ* = −Σlog(1 − ε_h) and x* (0.3317, 0.8365); Prop. 3(a) (½β²Var f); Prop. 4(b) (γ = 0.9); Prop. 6(a) (Lande = Riccati) |
| **CI4** renewal-test array | 0 | **1**: (S1) the e-value is a ratio against her **whole** predictive, which contains the ∗ cells. So E = W/W̄ ≤ 1/W̄, and a commit is impossible until π_∗(1 − ρ)^{t−k} < 1/F. The delay is then ≈ log(Fπ_∗)/ρ, not log A/I (check: 1641 ticks against 2), and Prop. 3 fails for (E) as defined. Prop. 2's "false" writes are commits under a law that itself predicts births | 5 | Prop. 1 to first order; **Prop. 2's Ville step** (a valid statement about (E)); (A) (h* = log F/ρ); (Ω); Prop. 4; Prop. 5(a) (E[ω] = ρ under 𝒫) |
| **CI5** adjoint allostatic need | 0 | **1**: (S1) the gate, frozen at the habit's forecast, leaves every forecast-satiated coordinate unprotected. An act that pushes such a coordinate out of its set region costs nothing on it, so the function transported is not the innate cost | 5 | Prop. 1; Prop. 2 (E[BᵀPB] = B̄ᵀPB̄ + s²tr(P)I); Prop. 3 (Stein equation; rank bound); Prop. 4(a, b); Prop. 5 (preview feedforward); the ρ < 1 divergence condition (narrowed in m2) |
| **CI6** one-box tick | 0 | **2**: (S1) Prop. U3(b, c) cover the product and triangular cases, but U4(b)'s one additive emission makes every head and its scale copies explain the same coordinates. The stability statement claimed covers a case the design excludes. (S2) Prop. U5 takes B "from the instrument", but the instrument's response to her draw is the **total** response, through him too. B and G are solved from the same ε; the joint condition is what binds (in CI6's own example the joint solve is identified but has condition number ≈ 150; with B taken from the total response, Ĝ = (0.23, −0.50) against (0.6, −0.3)) | 6 | **U1(a–d)** (one fixed point; Laplace precision); **U2** as an identity of definitions; **U4(a)** (‖E[(RK)^{1+N′}]‖ ≤ k̄(1 + (m/a)(1 − k̄))^{−a}); U4(d) (superposed Lorentzians); **the U5 identity** (re-derived: Ψ^z_{k+1} = AΨ^z_k + BΨ^u_k + GΨ^r_k); U6 |

**Fatal: none.** Every serious objection has a repair that keeps its design's core (§§3–8).

**Picks** (reasons in §9):
- **Most original: CI2.** It classifies "off" forms by the operation their handler touches, with a theorem that follows from two laws every probabilistic semantics has, and it shows that the twin-world form is unsound for the theory of distributions.
- **Boldest: CI5.** It makes the act's objective a derived quantity of the state-building kernel (its adjoint), and it reads satiation on her own forecast.
- **Strongest operation: CI6**, as the joined host. Its write is CI1's step (repaired), its structural moves are CI4's test (repaired), its handlings are CI2's algebra, and its act's cost is CI5's adjoint.

**One operation, mathematically** (details in each section):
- **CI1:** one update schema in form, but mean field as defined;
- **CI2:** one denotation, with a run that is several parts;
- **CI3:** one map schema, generic, with per-locus exceptions;
- **CI4:** one operation for the structural and temporal half only;
- **CI5:** a part that removes three parts;
- **CI6:** a unified system with two condition formulas and four named exceptions, the closest to operational unity.

---

## 2. Cross-cutting findings

**Y1. A temperature or factorisation per block, inside one joint update, is a cut.** CI1, CI2 and CI3 run into the same structural fact in three languages.
- **CI1.** (T) is argmin_{q∈𝒬}{E_q[ℓ] + KL(q‖q⁻)} = argmin_{q∈𝒬} KL(q ‖ q⁻e^{−ℓ}/Z): the reverse-KL (information) projection of the tilted posterior onto the product family. That is mean field. One step of (O) from a product prior adds to cluster c's precision the c-diagonal block of the curvature, never its Schur complement (ci1_meanfield.py: the eigenvalues of BLR − Schur are 0.08 and 0.15, both > 0).
- **CI2.** One `observe` scores the joint (s, θ). Raising it to τ_b "for the purpose of θ_b" alone attributes one factor differently to different latents. That is Plummer's cut, or semi-modular inference, which is not the posterior of any program.
- **CI3.** One lineage carries one weight, so it cannot be selected at intensity β_b on one locus and β_{b′} on another.

The honest forms are to condition jointly and then m-project (CI1), or to declare the modular posterior as the target and write it as a program (CI2, CI3). CI6 is already honest here: its (W) is per block, with an explicit cross-block deflation, and it calls itself an estimating-function step.

**Y2. "Value = expected credit by construction" needs a predictable map.**
- **The identity holds by definition.** CI1 (Prop. 3), CI3 (Prop. 3(c)) and CI6 (U2) all define value as the expectation, under her predictive, of the credit function with the step map frozen at decision time. The tower property then gives the identity exactly.
- **The realised ledger uses another map.** It applies the temperature or certification set at the window's close: η_W (CI1), β_W (CI3), and ρ_b and δ_𝒞 at the write (CI6). These depend on the window's own data, so they are not decision-time measurable.
- **So the identity is between value and a frozen-map credit**, not the credit actually booked.
- **Repair (common):** set every temperature, world check and deflation from the **previous** window, so that they are predictable. The identity is then exact for the booked credit, at the cost of one window of lag.

**Y3. KL is not additive along paths.**
- Summing the KLs of successive steps does not measure what is held. In a stationary regime with linear forgetting, held information H = KL(q‖p⁰) is ≈ credit/ε², not credit/ε.
- The per-tick balance is carried by CI1's "alignment" term (≈ 2εH), not by credit (≈ ε²H): ci1_capacity.py.
- **Budgets in nats should therefore be stated in √KL** (Hellinger or Fisher–Rao length). There linear forgetting contracts by about (1 − ε) and steps add by the triangle inequality, so the stationary distance is ≤ step/ε.
- This affects CI1 Prop. 4(c) (S2) and the "one currency" reading of CI1 and CI3.

**Y4. The joint forgetting bound is still open.** Three designs claim it; none has it.
- **CI1's (BK′)** has no rate (S3). Its predict factor is max_c(1 − ε_c), the floor, and nothing bounds the evidence term below.
- **CI3's (ET)** concerns retention, not forgetting of a wrong start (S1).
- **CI6's U3(b)** is CCH1's Σ_hΠ_tδ^h_t, correct in the product case. CI6's own additive emission removes that case (S1).

The common missing object is an **evidence contraction per head, with an interaction matrix computed from the emission gains**: the KL or TV analogue of CH3's backward-conditioned δ(R^h_t), plus the Dobrushin comparison with a checkable row-sum. CJ6 below proposes exactly this.

**Y5. The input-free KL contraction coefficient does not tensorise to the max over factors.** CI1 Prop. 5 cites the opposite.
- For BSC(0.1) ⊗ BSC(0.1), inputs supported on the diagonal {00, 11} reach the contraction of a one-bit repetition channel, 0.7805 (exact: P(Y₁ = Y₂)·(E[X|Y])² = 0.82·0.9518), against (1 − 2δ)² = 0.64 (ci1_tensor3.py).
- Tensorisation holds for **product** inputs, trivially by additivity of KL. CI1's two copies are product form after the m-projection, so CI1's use survives. The cited general lemma should be restated (CI1 m5).

**Y6. A test whose null contains its alternative cannot detect quickly.**
- CI4's e-value divides by the whole predictive, ∗ cells included, so it equals posterior over prior.
- Its growth stops once her predictive has absorbed the change (§6, S1).
- The repair is already in CI4's own (Ω): the null is p̃, the continuing cells' predictive.

---

## 3. CI1: the dual-affine step

### 3.1 Strongest form
- **The state.** Her state is one point of a product of exponential families.
- **The tick** is one proximal problem, solved by one Bayesian-learning-rule step at unit rate from the predicted point (BONG). It has two halves:
  - a predict that is affine in expectation coordinates, followed by an m-projection (moment matching: the guarded merge, and Boyen–Koller's product of marginals);
  - a condition that is affine in natural coordinates.
- **The same condition** is Bayes on fast clusters, learning (with RTRL tangents, Ollivier) on slow clusters, subtract-and-add replay on stored stretches, and the Gibbs act on the act cluster.
- **Bookkeeping in one currency.** The ledger is the precision coordinates of the state. Credit, value and forgetting are KL in one geometry. Replay is an affine move in λ.

It is the cleanest statement of "one write rule for every part" written so far, and the right frame for the line.

### 3.2 Audit
- **Prop. 1: holds** for conjugate clusters (Bayes in natural parameters) and the linear-Gaussian case. (d) is BONG-LIN.
- **Prop. 3(b): holds.** KL(N(m′, P′) ‖ N(m, P)) = ½[P′/P + (Δm)²/P − 1 + log(P/P′)] with E(Δm)² = k²S. At η = 1, P′/P + k²S/P = 1 and V = ½log(1 + P/R). The numbers are 0.549 and 0.284.
- **Prop. 4(a): holds** (Bregman three-point; re-derived from KL(q_λ‖q_λ′) = A(λ′) − A(λ) − ⟨λ′ − λ, μ⟩).
- **Prop. 4(b): holds.** KL is convex in its first argument, and Pythagoras applies to the e-flat family containing p⁰.
- **(E): holds** by the chain rule, since both copies share the likelihood.
- **Prop. 2(a): holds as a statement about the conditional** (others-known) **information.** The cluster's increment is the c-diagonal block of the joint (PE) ⪯ F_cc. It is not bounded by the marginal information (S1).

### 3.3 Objections and repairs

**S1 (serious). The step as defined is mean field; Prop. 2(b) states the opposite.**
- (T) minimises E_q[ℓ] + KL(q‖q⁻) over q ∈ 𝒬 = ∏_c𝓔_c. That is KL(q ‖ posterior) over a product family: the e-projection, in Amari's naming, which Prop. 2(b) itself calls over-confident.
- In (O), λ_c ← λ⁻_c − ∇_{μ_c}E_{q⁻}[ℓ]. For a loss that couples blocks b and b′, the precision part of the gradient is ½H_bb. The cross term moves only the mean.
- So the cluster precision is Λ⁻_b + H_bb, the conditional precision, not the Schur complement (ci1_meanfield.py).
- **Consequences:**
  - CH2's deflation is **not** produced by the step;
  - Prop. 2(a)'s "the ledger never exceeds the world's information" holds only for the information with the other blocks known;
  - Prop. 3's identity holds, but between two over-stated quantities.
- **Repair (keeps the core, and is what Boyen–Koller do):** condition on the joint family of each co-supported set of clusters, then m-project as the first part of the next predict:
  - q_{t+1} = Π_m(argmin_{q∈𝒬_joint}{E_q[ℓ] + KL(q‖q⁻)}).
  - For Gaussian slow clusters this is the joint GGN precision followed by marginalisation, i.e. the Schur complement CH2 computed.
  - The "m-project, never e-project" rule then becomes true of the operation, not only of its predict half.

**S2 (serious). Prop. 4(c)'s capacity is false, and the nats ledger does not balance.**
- The iterated bound H_t ≤ (1 − ε)^tH₀ + Σ(1 − ε)^{t−s}(credit + alignment) is correct. But the alignment ⟨λ⁻ − λ⁰, μ_{t+1} − μ⁻⟩ grows with √H. So "sup(credit + alignment)/ε" is not a capacity: it contains H.
- With credit alone (the KL of the step, Bayesian surprise), held information exceeds credit/ε by a large factor (ci1_capacity.py; scalar cluster, fixed observation y = 2):
  - ε = 10⁻³, R = 100: H = 1.52 nats, against credit/ε = 0.011 and credit/ε² = 10.8;
  - ε = 10⁻², R = 1: H = 2.27, against credit/ε = 1.11.
- Forgetting per tick (H − H⁻ = 4.1·10⁻³ in the first case) is 400 times the credit per tick (1.1·10⁻⁵). The tick's KL credit therefore cannot be the inflow that forgetting drains.
- **Repair:**
  - state the capacity in Fisher–Rao or Hellinger length, d(q, p⁰) ≤ sup(step length)/ε, i.e. H ≲ (√(2·credit)/ε)²/2;
  - or define inflow as the held gain H_{t+1} − H⁻ (= credit + alignment) and drop the word "capacity".
- §9's claims 4 and "one currency" should be narrowed accordingly.

**S3 (serious). (BK′) gives no rate, and its projection term is not I_t.**
- **No rate.** With floors, max_cη_KL(𝒦_c) ≤ 1 − ε_min ≈ 1 for slow clusters (10⁻⁶ in the line), so the predict half contracts at the silent floor rate. All evidence sits in −E KL(p_o‖p′_o), and nothing bounds that below by a multiple of KL_t: directions her observations do not separate give zero.
- **Vacuous stationary form.** The stationary form of (BK′) is (I_t + δ^B + δ^P)/ε_min nats, about 10⁴ at I ≈ 0.01 nats per tick. That is the round-CG vacuity in KL.
- **The projection term.** Pythagoras gives KL(p‖Π_mp̃) = KL(p‖Π_mp) + KL(Π_mp‖Π_mp̃), where p is the exact copy and p̃ the approximate one. The increase from projecting is therefore not KL(p̃‖Π_mp̃), the approximate copy's multi-information. In ci1_bkterm.py the ratio of the increase to I_t(p̃) ranged from −53 to +54 (median −1.7).
- **Repair:**
  - define a per-cluster evidence coefficient κ_{c,t} := E KL(p_{o,c}‖p′_{o,c})/KL(p_c‖p′_c), the KL analogue of CH3's backward-conditioned δ(R^h_t), and state the rate as max_c(1 − ε_c)(1 − κ_{c,t});
  - write the projection term as BK do, measured under the exact belief, or use CH3's Theorem P in TV;
  - drop the claim that (BK′) answers the unsolved joint bound (Y4).

**Minor.**
- **m1. Predictable temperature (Y2).** η_c is set per window from that window's residuals. Use the previous window's η inside both credit and value.
- **m2. "One state q" omits state.** The tangents ψ (d_ℓ × n_x per engaged item), the window buffers and the stored sites g_e evolve by their own recursions, outside ∏_c𝓔_c. List them as auxiliary state; they are the RTRL and memoization machinery.
- **m3. The exchange rate is moved, not removed.** "Nothing is chosen" (Prop. 3(e)): the precision of the innate preferred density *is* the exchange rate between need and information. Say that the choice sits there (it is innate, Principle 6).
- **m4. The Ollivier 2019 equivalence needs a condition.** It holds for process noise proportional to the posterior covariance (as §15 records). Prop. 1(a) does not need it, since conjugate Bayes suffices; drop the trajectory-space reading or state the condition.
- **m5. Tensorisation is cited too broadly (Y5).** It is false for the input-free coefficient (0.78 against 0.64), and true for the product-form copies CI1 actually compares. Restate it so.
- **m6. A one-step BLR condition is not ADF for non-conjugate likelihoods.** For a fast cluster whose likelihood is a mixture over the other heads, one BLR step from q⁻ (expectations under the prior) differs from the m-projection of the tilted posterior (moment matching). Say which is run. The "every approximation is an m-projection" sentence needs the latter.

### 3.4 One operation?
**One update schema** (predict on μ, condition on λ) with three kinds of loss: run predictive, moment condition and act cost. In form this is the attention sense of one operation.
- As defined, its condition step is mean field across clusters (S1). After S1's repair it is an ADF- or EP-type step: condition jointly, then m-project.
- Two named exceptions remain (F1 structural moves; F2 moment losses), plus the auxiliary state of m2.

### 3.5 Learned versus set
- Clean in the table, and every constant is classed.
- ρ = 1 is argued.
- ε_c is learned above an innate ε⁰_c.

---

## 4. CI2: the handled tick

### 4.1 Strongest form
- **The term.** Her state is one probabilistic program `tick` over sample, observe and cmd, folded each tick into the measure monad: Bayes's filter with learning, since θ is a latent of the program.
- **Everything else is a handler** (rename, fix or re-source a site), so a property proved for a class of handlers is inherited by every member:
  - **Thm 1:** fixes of command sites that feed only his part pass the sharp null, by substitution (N1) and by discardability of a normalised subterm (N2);
  - **Thm 2:** the twin-world form needs noise representations, so it is not a function of the program's meaning;
  - **Thm 4:** a tail-resumptive act clause makes the record decision-time measurable;
  - **Prop. 5:** perception and act are −log of the mass of one query.

### 4.2 Audit
- **Thm 1(a): re-derived; holds.**
  - Under (N1) the bound variable is dead, so substitution gives equal terms in every model.
  - Under (N2), fwd re-sources every observe to a draw, so his subgraph carries no score. By (Comm) it can be moved after her draws (they do not read it), and (Disc) removes it.
  - It holds branchwise for a mixture over situations, since let-binding is a congruence.
  - The H1 TE row (0.98 at u = 0) re-derives by hand.
- **Thm 2: holds.** The H2 example: with shared U, 1{U < 0.3} and 1{U < 0.6} give P(1, 0) = 0, while 1{U < 0.3} and 1{U ≥ 0.4} give 0.3. Unsoundness relative to Staton's semantics is the right name.
- **Thm 4: holds** under its stated second hypothesis (writes read only records and observed outcomes).
- **Prop. 5: holds** (Gibbs variational identity), with CH5's g-term (m5).

### 4.3 Objections and repairs

**S1 (serious). The ledger's tempering is not a handler of `tick`; the run then has no single denotation (Y1).**
- **The step at issue.** §3.2 writes "observe_c ↦ score K(o|a)^{τ_b} for the purpose of θ_b" and calls it Pyro's `scale`.
- **It is not `scale`.** `scale` multiplies the whole site's log-density, for every latent. Tempering one score for θ_b while s receives it untempered gives it two attributions. That is a cut (Plummer 2015) or semi-modular posterior. It is not normalise⟦M⟧ for any term M that has one `observe` of o.
- **The conjugate factorised handler is not a handler of the denotation either:** it is an inference algorithm.
- **Consequences:**
  - Prop. 7's "every approximation judged against one denotation" fails for the ledger;
  - by Thm 2's own criterion the tempered run depends on the representation, namely which latents a factor is attributed to.
- The same holds for §4.5's instrument clause, which scores a moment residual, not a density.
- **Repair (keeps the core):** make the tempered target a term. Semi-modular inference has a two-copy program form (Carmona and Nicholls 2020): an auxiliary copy s̃ that receives the untempered observe, and θ_b's update reads s̃ under a power score with exponent τ_b. Then normalise⟦tick_SMI⟧ is the one denotation, and Prop. 7 holds against it. Otherwise list tempering and moment losses as transformers outside the denotation, with their own error accounts.

**S2 (serious). Thm 3 is false as stated.**
- **The labelling makes the record H.** Under reading (ii), "every argument of every write must be L". The act reads the full run (Thm 3's last paragraph), so u_t, ε_t = ψ(u_t) − μ_{p*}, the features f_t and 𝐆_t, ĉ_t in ρ_t are all computed from H-labelled values, and by the stated propagation rule the record is H.
- **So the writes see H.** The habit write and the instrument write read ρ_t. For two sensor streams that differ only on H channels, u_t differs and so do these writes. The proof sketch treats records as L.
- **Repair:**
  - **declassify at cmd:** the emitted command u_t and her fresh draw ε_t are L by an explicit endorsement rule (K4b allows her act to read everything);
  - under (ii) and (iii), compute the record's features, 𝐆_t and ĉ_t from the shadow (CH4: σ(D^sh) ⊂ σ(D), so the instrument stays valid);
  - **restate:** for two streams that differ only on H channels *and give the same command sequence*, every write is equal. In closed loop, H information reaches writes through her act and the world. That is the content of K4b, and it should be said.

**Minor.**
- **m1. Thm 1(c)'s "iff" fails in both directions.** cH passes the null while being a sample-fix (the text says so). A cmd-fix of ω^{◁her} changes her body and so departs from TE under (N1). State it as: a fix of ω^{◁him} sites only, by values independent of the rest given the record, passes; sample-fixes pass only when his part shares no moved ancestor with her cost path.
- **m2. Thm 4's hypotheses.** Tail-resumption is necessary and not sufficient. The guarantee comes from the second hypothesis ("writes read only records and observed outcomes"); say that the rule is the conjunction.
- **m3. Prop. 6's clock law** clock_ν ∘ clock_ν′ = clock_{ν⋆ν′} is exact for the iteration. It is not exact for "observes in the block summarised" unless the summary is sufficient and compositional (Haar sums are; general summaries are not).
- **m4. cH is a handler of a different term.** Σ exposes no noise, so the twin handler is defined only on a noise-explicit rewriting of `tick`. Say that cH needs a second term (Thm 2's choice), not only a second handler.
- **m5. Prop. 5 with CH5's self-reference.** v depends on μ_p, so the query's mass is −log Z only at the fixed point, with CH5's g-term: 𝔽 = −log Z + g_pᵀμ_p (CCH1 CH5-m2).
- **m6. Labels per run (§12 F3).** Under (iii) every curiosity value must read the shadow. With labels per run, the act's own rollouts used for 𝒱 need a second rollout family. State the cost (×2 on rollouts, not only on the fold).

### 4.4 One operation?
**One denotation:** one term and one fold.
- Read as a specification, this is one operation, and the strongest statement of unity in the round. The handler laws really do move guarantees from module proofs to classes.
- The **run** (tempering, conjugate factorisation, beam, instrument) is several algorithms, two of which (S1) are not approximations of that denotation.
- So: one operation semantically, a system of numerical parts as run, until S1 is repaired.

### 4.5 Learned versus set
- Clean: only kernels are learned, and handlers are structural or the operator's.
- The noise representation is correctly confined to cH.

---

## 5. CI3: one generation map

### 5.1 Strongest form
- **One map.** Her state is a population of typed lineages, changed by one generation map: transmission, then recombination, then selection.
- **Exact closed forms:**
  - the replicator on discrete types (Bayes as selection);
  - Price–Robertson on Gaussian traits (exactly Kalman);
  - sufficient-statistic addition on conjugate traits.
- **Phase structure:**
  - the floors become mutation, with a sharp Eigen threshold for holding a jointly evidenced configuration;
  - Kingman's condensation governs when a born cause becomes held;
  - modifier loci learn the rates, with a drift-barrier minimum;
  - Lande's balance is Kalman's steady state.
- **The act** is selection at a locus recombined to linkage equilibrium, so it can never be evidential.

### 5.2 Audit
- **Prop. 1: holds** (E[zg]/E[g] is the posterior mean; C1).
- **(ET) under its hypotheses: holds.**
  - With selection before mutation: x* = (e^κQ − 1)/(e^κ − 1).
  - Under (G)'s own order (𝒯 before 𝒮): x* = (e^κQ − 1)/(Q(e^κ − 1)), which is 0.3343 and 0.8433 against 0.3317 and 0.8365.
  - The threshold e^κQ > 1 is the same in both orders (m1).
- **Prop. 3(a): holds** (cumulant expansion).
- **Prop. 4(b): holds** (∫2(1 − x)/(1 − x)dx = 2; γ = 1 − 0.05·2 = 0.9).
- **Prop. 6(a): holds.** V(V + V_s) = VV_s + V_m(V + V_s) gives V² = V_mV + V_mV_s; this is the predicted-variance Riccati.
- **Prop. 7(a): holds.** If g_act depends only on u and the act locus is in linkage equilibrium, the world marginal is unchanged by selection.

### 5.3 Objections and repairs

**S1 (serious). (ET) is retention, not the missing forgetting bound.**
- **What the unsolved item asks.** Report 84's item is the rate at which a wrong start is forgotten across heads: filter stability, how fast two filters merge.
- **What (ET) states.** (ET) is the stationary posterior mass on a true configuration under a constant evidence rate, i.e. a retention or bias statement. It says when evidence beats summed leave rates. It says nothing about two filters started apart.
- **The silent counterpart is a product.** e^{−tΣ_hε_h} = Π_he^{−tε_h} is the survival of a composite configuration (any head leaving ends it). CCH1 Z2's bound is a **sum** of per-head products; the two do not "agree in form".
- **Back-mutation smooths the threshold.** By C3b, with base mass 0.1 the threshold becomes a crossover (0.171 at κ = 0.005), and that is the line's regime (beams of 8 to 512 items per head).
- **Repair:**
  - present (ET) as a retention threshold, and keep it as such: it is new and useful, telling when a jointly evidenced configuration survives at all;
  - take forgetting of the start from CCH1's Σ_hΠ_tδ^h_t, or from Y4's object.

**S2 (serious). Per-block selection intensities are not one selection map (Y1).**
- 𝒮_{β,g}(p) = g^βp/⟨g^β, p⟩ gives each lineage one weight. With β_b per block (Prop. 3(b)) the map is undefined on joint lineages, unless the parameter loci are pooled (ρ = 1 between lineages' statistics). In that case each block's update s_b += β_bE[T_b] is a modular (cut) update, not selection on the population.
- Two claims then fail for tempered blocks:
  - §6.2's "credit flows along genealogies": pooled statistics have no genealogy;
  - §5's "every write is selection".
- **Repair:**
  - select lineage weights at β = 1 (state evidence);
  - apply β_b only to pooled conjugate statistics, stated as a modular update;
  - or use one β per window for the whole population.

**S3 (serious). β from realised spend tempers correct models, selectively on surprising windows.**
- β_{b,W} = sup{β ≤ 1 : realised selection KL ≤ ½tr(Σ^{1/2}I^certΣ^{1/2})}. The right side is an expectation (in fact an upper bound on the expected KL, ½log det(I + ΣI) ≤ ½tr). The left side is random and has a heavy right tail (the squared mean shift).
- Under a correct scalar Gaussian model with certified information equal to the run's, ci3_beta.py gives:
  - P(β < 1) = 0.30, 0.21 and 0.002 at P·I = 0.1, 1 and 10;
  - mean β given β < 1 of 0.68–0.70.
- The windows tempered are the large-innovation ones, so learning is attenuated exactly where change shows. This is a bias toward the prior under a correct model, and slower tracking under drift.
- **Repair:** set β from information, not from realised spend, e.g. β_b = λ_min or the trace ratio of I^cert to the run information (CH2's certificate ratio, the "matrix temperature" of CI1 §3.4).

**Minor.**
- **m1. Order of the tick.** Under (G) (𝒯 then 𝒮) x* = (e^κQ − 1)/(Q(e^κ − 1)). C3 prints the selection-then-mutation form. The threshold is unchanged; state which phase of the tick x* refers to.
- **m2. Credit = value needs a predictable β (Y2).** Prop. 3(c) freezes β for value, while credit uses β_{b,W} set from the window.
- **m3. Kingman assumes types with fixed fitness and no learning within a lineage.** The host's traits are Kalman-updated after birth, so a born cause moves toward the optimum without mutation. Condensation then concerns which births survive, not whether the trait reaches the optimum. Restate Prop. 4(b) for traits that learn.
- **m4. Hazard learning on filtered switches can confirm itself.** A low learned leave rate suppresses filtered switch detection, which keeps the rate low. Use CI4's soft counts (unbiased under her model, CI4 Prop. 5(a)), preferably on smoothed switch posteriors in replay.
- **m5. Units in Prop. 10.** It compares a per-tick discarded mutual information with information certified per window. Compare window sums.
- **m6. Replay by "dividing out the old factor"** is valid for conjugate statistics. It is not valid for lineage weights after resampling and mutation. Say that it is restricted to parameter statistics (as stated) and that lineage weights are re-smoothed instead.

### 5.4 One operation?
**One map schema.**
- In form, (G) is a Feynman–Kac particle filter with recombination: every Bayes filter is mutation followed by selection, so the unity is real but generic (the designer says so, §12.1).
- With per-block intensities (S2) the selection is a family of per-locus maps.
- The act is a second application with another source of fitness (need under do(u)), and the habit is a Moran step.
- Verdict: one schema, with its parts at the loci; the new mathematics is in (ET), Prop. 4(b), Prop. 5 and Prop. 6.

### 5.5 Learned versus set
- Clean and improved.
- The floors become hazard beliefs with a prior pseudo-count.
- The modifier's own drift cuts the regress at one hyperparameter per family, which is argued.

---

## 6. CI4: the renewal-test array

### 6.1 Strongest form
- **The array.** Per head, one array over (cause, start), with "not yet born" as a cause, multiplied each tick by each cell's predictive over hers.
- **Two reads:**
  - weighted by the hazard, it is the Bayes posterior (assignment, content forgetting by the posterior over starts, predictive);
  - divided by the prior weights, it is a set of e-processes.
- **Commit.** A ∗ cell whose e-value passes F/ρ commits a birth, and the old cause stays dormant.
- **Supporting results:**
  - Prop. 1 shows that the host's floored chain is Shiryaev's statistic;
  - Prop. 2 bounds commits online by Ville's inequality;
  - (A) prices the threshold in nats;
  - (Ω) makes excess surprise and forgetting rate one number;
  - Prop. 4 reads λ_d as the hazard used as a prior instead of a posterior.

The design turns the structural and temporal half of the host into one statistic with online guarantees.

### 6.2 Audit
- **Prop. 1: holds to first order** (m1). With q(i) = 1/(1 + φ), φ⁻ = [φ + ρ_j(1 + φ)]/[1 + ρ_i(1 + φ)] with ρ_b = εβ_b/(1 − ε).
- **The Ville step of Prop. 2: holds for (E) as defined.**
  - Each ℓ^{(∗,k)}_s is a predictable density, and E_p[ℓ/p] = 1.
  - A_k is fixed at k, and a commit needs some start to cross.
  - So E[#commits] ≤ Σ_kρ_k/F_k.
- **(A): holds** (C2).
- **(Ω) and Prop. 5(a): hold.** ω = ρℓ_new/p and E_p[ℓ_new/p] = 1.
- **Prop. 4: holds.** Exponential forgetting weights are the prior survival (1 − ρ)^{t−s}.

### 6.3 Objections and repairs

**S1 (serious). The null contains the alternative, so (E) is posterior over prior: commits stall and Prop. 3 fails (Y6).**
- **The identity.** p_t is her whole predictive, a mixture that includes the ∗ cells with their hazard weights. Then Π_{s=k}^tℓ^c_s/p_s = W_t(c)/W̄_t(c) exactly: posterior over prior (CI4 states this as "weight and e-value are the same array").
- **The cap.** Because W ≤ 1, E_t(c) ≤ 1/W̄_t(c), and with a constant hazard W̄_t(∗, k) = ρπ_∗(1 − ρ)^{t−k}. So a commit is **impossible** until π_∗(1 − ρ)^{t−k} < 1/F.
- **The delay.** When π_∗F > 1 (early life: π_∗ ≈ 1 and F > 1 by Prop. 5(b)), the delay is at least log(Fπ_∗)/ρ ticks, of the order of the mean dwell time, whatever the evidence.
- **Check** (ci4_evalue.py, a jump from N(0, 1) to y = 3, ρ = 10⁻³, F = 5, π_∗ = 1):
  - W(∗, ν) reaches 0.96 after 3 ticks;
  - E then tracks 1/W̄ (958 against 1003), creeps at 1/(1 − ρ) per tick, and crosses A = 5000 after **1641** ticks (bound: 1609);
  - the same cell's ratio against the continuing cells crosses after **2**.
- **So Prop. 3 is false for (E).** Its upper bound [log A + O(log log A)]/I assumes a drift I = KL(post-change ‖ null) per tick. Here the null adapts to the change, because it contains the cell, and the drift collapses once the posterior moves.
- **Prop. 2's reading.** Under 𝒫 her predictive itself produces new causes at rate about ρπ_∗, so commits under 𝒫 are not "false". The bound says that she commits at most 1/F of the births her own model expects.
- **Repair (keeps the core and the single array):**
  - test each ∗ cell against p̃_t, the continuing cells' predictive (existing and dormant causes, no ∗), which CI4 already uses in (Ω): E′_t(∗, k) = Π_{s=k}^tℓ^{(∗,k)}_s/p̃_s;
  - this is a nonnegative martingale under "no new cause", so Ville bounds genuinely false births by Σρ_k/F_k, and Lai's and Siegmund–Venkatraman's mixture delay [log A + (d/2)log log A]/I applies;
  - the two reads still share the array: W = W̄·E′·Π_s(p̃_s/p_s), one running scalar per start;
  - re-engagement of a dormant cause stays read 1's business, because p̃ contains the dormant cells.

**Minor.**
- **m1. Prop. 1 is first order over short horizons.**
  - Per tick the host's odds carry 1/(1 + ρ_i(1 + φ)) where Shiryaev's carry 1/(1 − ρ_j). The relative factor ≈ (1 − ρ_i)(1 − ρ_j), i.e. e^{−2ρn} over n ticks, so agreement needs nρ ≪ 1.
  - The host's chain is recurrent (a Wonham filter), Shiryaev's is absorbing.
  - With more than two causes, the odds recursion involves the others' masses.
  - State "to first order in ρ, over horizons ≪ 1/ρ, two causes".
- **m2. F_k for a birth.** "F_k fixed at time k" uses n, the certified count of the block at stake. For a birth that block is new, so n = 0 and F = log(N_h + 1). The sentence "a richly learned cause is hard to supersede" describes no rule, since a birth supersedes nothing. Say which block's n enters F, for a birth and for a merge.
- **m3. Merge is a second statistic.** M_t(j → i) is not a read of W; it is a separate SPRT per pair. "One array, two reads" should be "one array and one pairwise e-process".
- **m4. Prop. 5(b) is a heuristic.** ρ̂ = ρ* + ρ̂/F substitutes the bound for the rate. Keep it as a heuristic, or derive it from Prop. 2.
- **m5. Prop. 2 under the projected predictive.** The e-process property holds for her projected predictive (§3.6), as stated; the multiplicity across heads (§13.3) is acknowledged. Add that the composite-null repair of §13.1 and S1's repair compose: test against p̃ widened by the ledger.

### 6.4 One operation?
**One operation for the structural and temporal half:** one recursion, two reads and one comparison, plus the merge statistic.
- It wraps every continuous write and the act unchanged, as it says (§10).
- It is the discrete companion that CI1 (F1), CI6 (§7.3) and CI3 (Prop. 9) each need.

### 6.5 Learned versus set
- Clean: ρ and π are learned, F is derived, ε_min is a margin and F_min > 1 is argued.
- The hazard prior is the one innate number with a meaning in time.

---

## 7. CI5: the adjoint allostatic need

### 7.1 Strongest form
- **The adjoint.** The need is an innate, flat-topped cost on her body ports, transported back through the adjoint (Kolmogorov backward operator) of the **same** learned kernel that moves her belief forward, under her habit and with a gate read on her own forecast.
- **The act** lowers the pairing ⟨Π_t, K^uN_t⟩ under KL to the habit.
- **Derived quantities.**
  - Satiation is exact where the forecast stays in the set region.
  - Caution is the parameter-variance part of the pairing; Åström's cautious control comes out of one integral.
  - The need field's quadratic part is her body's discounted observability Gramian.
  - Self-efficacy and curiosity's metric are its first-order gain and its second derivative.
  - Anticipation is preview control on her own forecast.
- Nothing is added to the state or the writes.

### 7.2 Audit
- **Prop. 1: holds.**
- **Prop. 2: holds.** E[(B − B̄)ᵀP(B − B̄)]_{ij} = Σ_{kl}P_{kl}E[δB_{ki}δB_{lj}] = s²tr(P)δ_{ij}.
- **Prop. 3: holds.** ρAᵀ(M + P)A = Σ_{τ≥1}ρ^τ(Aᵀ)^τMA^τ, and the rank is ≤ min(d_ℓ, d_bH).
- **Prop. 4(a, b): hold** (quadratic minimisation; h = 0 at B̄ = 0).
- **Prop. 5: holds** (standard preview feedforward).
- **The ρ < 1 condition: holds as stated, and is narrowed in m2.** With ρ = 1, Σ_τΩ_{t,τ}E[c*(b_τ)] converges iff the gate is summable. A stable closed loop whose forecast mean settles in the interior of S gives Ω = 0 after a finite lead. A mean settling on ∂S gives geometric decay of Ω (g Lipschitz at 0). A mean settling outside S gives a constant positive term and divergence.

### 7.3 Objections and repairs

**S1 (serious). The frozen habit-forecast gate leaves forecast-satiated coordinates unprotected; the transported function is not the innate cost.**
- Ω_{t,τ,k} = g_k(dist(m^{hab}_{t,τ,k}, S_k)/σ_k) is computed on the **habit's** forecast and frozen, then multiplies c*_k.
- For any coordinate k whose habit forecast stays in S_k, Ω_k ≡ 0. A candidate act u that relieves coordinate j but drives k out of S_k therefore pays nothing on k, even though c*_k(b_k) > 0 along u's forecast.
- So the function transported is c* masked by the habit's forecast, not "the innate cost". "Her need is the adjoint of the innate body cost" holds only along the habit.
- The line's present gate shares the defect (CH5's Ω_t = g(|δ_t|/σ) is zero for a coordinate at its set point), so it is inherited. Here, though, it contradicts the design's central sentence.
- **Repair (keeps Prop. 1 at the habit):**
  - gate each candidate on the forecast it produces, Ω^u_{t,τ,k} = g_k(dist(m^u_{t,τ,k}, S_k)/σ_k), with m^u the forecast under u for the hold and then the habit;
  - or use max(Ω^{hab}, Ω^u).
- At forecast satiation under the habit, acts that keep every forecast mean in S still cost 0, and acts that push one out cost > 0. p* = π_hab then holds exactly whenever the habit's support keeps the forecast in S, which is Prop. 1's own hypothesis read on the support.
- The price is that the gate depends on u, so Prop. 2's closed form holds per candidate rather than globally.

**Minor.**
- **m1. Backward closure in the host.**
  - N is closed form for one linear-Gaussian item with a quadratic cost. The host has a flat-topped c*, chain rows modulated by z through the port terms, N_h^H joint configurations, and a habit that reads belief features, not x.
  - Under jump-linear dynamics with z-independent rows, per-mode quadratics stay closed under K^⊤; port-modulated rows and the flat top break closure, and joint configurations grow as N_h^H.
  - "Factors per head with the Boyen–Koller error" has no theorem behind it for backward value functions: BK bounds forward beliefs.
  - **Repair:** one quadratic per configuration of each head, with c* replaced by its exact Gaussian expectation (closed form via truncated moments) and z-dependent rows linearised. The per-head additive approximation of N should be named as an approximation with its error unbounded, so "no new rule" becomes "one named backward projection".
- **m2. ρ is needed generically, not only under chronic deficit.**
  - With floors to base laws, the habit closed-loop forecast tends at long leads to the chain's stationary mixture. Its body mean need not lie in S, so divergence at ρ = 1 is the usual case.
  - If w_τ's clock part decays (a Laplace transform at an argument < 1), ρ is redundant.
  - **Repair:** take the horizon weight from her learned hazards, i.e. the survival of the present configuration under her own rows. That is "how long her forecast is about the present", learned, not a temperament constant.
- **m3. The newborn is not "habit plus curiosity" under need.** With B̄ = 0 the need gradient is zero, but the caution term ½s²tr(P)‖ψ̃‖² is not. Under need the act narrows toward ψ̄ in proportion to tr(P): CH5's stilling under deficit (CH5 Prop. N, CCH3 CH5-m2). Correct the sentence in Prop. 4(b).
- **m4. Prop. 6's rate identity is loose.** "Up to the time spent forecasting deficit" is not derived. State it as a bound with the deficit-forecast frequency f and the range, and give the steps.
- **m5. The gate reads the forecast mean.** §7.2 says so. Note also that IS-9's "pull exactly zero at satiation" is met by the forecast reading only where the forecast is right. The present gate is the special case and is computed beside it (§10.1); CCI3 judges the reading.

### 7.4 One operation?
**Not a whole operation, and it does not claim to be.**
- It is one construction (the adjoint of the host's kernel), which turns three need-weighted formulas (CH5's Ω_t, 𝒞, 𝔊) into one function and its moments, with no write and no state.
- Mathematically sound (policy evaluation on the learned kernel).
- It is the act-side counterpart of CI1's and CI6's write-side unity.

### 7.5 Learned versus set
- Clean apart from ρ (m2).
- The set regions and scales are innate and argued (Stephan's reflex level).
- g_k is inherited from the line and learned.

---

## 8. CI6: the one-box tick

### 8.1 Strongest form
- **The tick.** One box and one tick on two layers of one kind: fast stalks on CH3's joint beam, and parameter stalks as Gaussian or conjugate posteriors.
- **The write.** One write rule (W): a Gauss–Newton step on an estimating function whose site precision is the certified window-sum information. The estimating function is chosen by one typing sentence: the world measure where her own draw reaches the block, her model's otherwise.
- **Symmetries and handlings.** Persons are a port swap, and scales are negative-binomial clock subordinations emitting into one predictive. Every other computation is the tick under a handling (port, clock, mask, intervention, data source).
- **Results:**
  - U1 shows that EM, conjugate and Kalman writes share one fixed point and one Laplace posterior;
  - U2 makes value equal expected post-map credit by definition;
  - U4 gives one norm certificate for every clock;
  - U5 identifies his effect with her state hidden by holding A and B at lived posteriors.
- All 33 round-CH serious objections are tabled, with four named exceptions to unity.

### 8.2 Audit
- **U1(a–d): hold.**
  - (a): EM is an exact gradient step in expectation coordinates (μ_new = μ + ∇_λℓ). In natural coordinates the I_c⁻¹ form is first order (m6).
  - (c): the fixed points coincide for any positive-definite metric.
- **U2: holds as an identity of definitions** (Y2 for what is booked).
- **U3(a), (b): hold as CCH1 re-derived them,** but see S1 for scope.
- **U4(a): holds.** The norm of a convex combination is at most the combination of norms, and the NegBin pgf is E[z^N] = (1 + (m/a)(1 − z))^{−a}. This also holds when K varies across the fine ticks of an event, since each ‖RK_t‖ ≤ k̄.
- **U4(d): holds** (superposed Lorentzians with geometric corners).
- **The U5 identity: re-derived.** Ψ^z_{k+1} = AΨ^z_k + BΨ^u_k + GΨ^r_k with Ψ^z_0 = 0; ε is independent of every noise. CI6's check recovers G exactly with A, B, C known.
- **U6: holds** (inherits CH1 Prop. 5(c), CH6 Prop. S).

### 8.3 Objections and repairs

**S1 (serious). U3's cross-head statements cover the product and triangular cases; the design's one additive emission excludes both.**
- **What U4(b) does.** It makes every head, level and scale copy emit into one sum o = ΣH_{hJ}μ_{hJ} + … + ν, and §3.2 gives each scale copy amplitudes D^{(g)}_b on the **same** coordinate groups as its fine head.
- **What follows.** Conditioning on a sum couples all contributors (explaining away), so the conditioned kernels are never a product, and U3(b) (Σ_hΠ_tδ^h_t) does not apply. Nor is the triangular case (c) possible: a fine head and its scale copy explain exactly the same coordinates, so C^{prev} ≠ 0 for any order ≺.
- **What remains.** Only U3(c)'s general case is left, and it is cited with an unchecked row-sum condition. The stability account therefore covers a host that CI6 has replaced. Forgetting across scales, the one place scale copies were introduced to help, is exactly where explaining away is maximal.
- **Repair (either keeps the core):**
  - **(i)** Compute the Dobrushin interaction matrix from the emission gains. The explaining-away coefficient between head h and h′ is bounded by the share of the predictive precision on shared coordinates, ‖S^{−1/2}H_hP_hH_{h′}ᵀS^{−1/2}‖. Then state U3(c) with that checkable condition, per tick, as a read.
  - **(ii)** Let scale b emit only on the b-th Haar detail band of the window (an orthogonal, invertible transform, so evidence is still counted once). Each scale then explains its own band, the case is triangular (indeed diagonal across scales), and U3(c) applies. The cost is CCH1's CH4-m4 model assumption (a scale explains only its band), stated.

**S2 (serious). U5's "B from the instrument" is not independent of G; the binding condition is joint.**
- **What the instrument returns.** CH4's decision-time instrument identifies the response of her body to her own draw at every lag. That response is the **total** one, through him included (CCH1 CH4-m3). The command-type estimating function regresses on 𝐆^{(ℓ)} ⊗ ε, where 𝐆^{(ℓ)} is the rollout of her current model: a direct B is extracted from it only through a model of his path, i.e. through G.
- **So B and G are solved from the same ε,** and "no count of independent references is needed because B is not solved for here" moves the reference problem rather than removing it.
- **Check** (ci6_u5joint.py, CI6's own system):
  - **Joint solve.** Given A and C, the joint map (B, G) ↦ Ψ^b is injective here, with singular values (1.87, 1.38, 0.24, 0.012) at H = 0.8 and (1.16, 0.44, 0.071, 0.023) at H = 0: identified, but with condition numbers ≈ 150 and 50.
  - **B with his path omitted.** If B is taken from the total response with his path left out, B̂ = (−1.45, 5.19) against (0.5, 0.2), and U5 then returns Ĝ = (0.23, −0.50) against (0.6, −0.3). At H = 0: (0.32, −0.57).
- **Repair:**
  - state U5 as the joint solve for (B, G) given A and C, with injectivity of [𝓛^u_K, 𝓛^r_K] as the condition (CCH1 CH6-S1 repair (ii));
  - carry the joint posterior, whose small singular values set G's width;
  - or keep the alternation (B from the command type with G in its rollout, G from (U5)) and say that it converges to the joint solution only under the joint condition.
- CCH1's CH6-S1 is then repaired; as written it is half repaired.

**Minor.**
- **m1. Predictable maps (Y2).** U2 freezes ρ_b and δ_𝒞 for value. The booked credit uses them at write time; set them from the previous window.
- **m2. The moment-matched predictive under subordination omits a term.** U4's covariance "by the same pgf on RK ⊗ RK applied to vec W" leaves out the spread between N values of the mean, Cov_N((RK)^{1+N}x̄). Moment matching of the mixture needs it. Without it the slow heads' predictive is too narrow (over-certain) exactly where the clock is most random (small a_b).
- **m3. U7(b) is internally inconsistent.**
  - A margin applied only as a read-time inflation, never stored, cannot make the stored parameter posterior forget its start exponentially. So "(Drift) holds with exponential rather than polynomial forgetting" does not follow.
  - U3(e) already says forgetting is polynomial at Q^L = 0.
  - Either store a minimal drift Q^L ≥ λ⁰ (which drains, narrowly, at an argued margin) or drop the claim.
- **m4. (W) when T_b is rank-deficient.** θ̂_b = θ^lin + T_b⁻¹𝒢_b is undefined early in a window, and C_bT_b⁻¹ is ill-formed when Π_b and the deflation do not commute with T_b. Write the site in information form, h_b = C_b(θ^lin + T_b⁺𝒢_b) on range(T_b), with C_b's range inside range(T_b).
- **m5. The count of condition rules.** The fast layer conditions by exact Kalman/Bayes and the parameter layer by (W). U1(b) shows that they coincide where regressors are observed, but the fast layer's condition is not an instance of (W). The honest count is two condition formulas of one kind (precision-weighted updates), not "one write rule" for every change of state.
- **m6. From held steps to impulses.** U5 uses impulse responses to ε_t, while CH4's instrument identifies held-step responses under exogenous random hold durations. State the map (differencing with the hold-duration law) and its variance cost.

### 8.4 Were the round-CH serious objections (CCH1) repaired?

| CCH1 objection | CI6 | Verdict |
|---|---|---|
| CH1-S1: diagonal is the floor rate | Joint beam; per-head δ(R^h_t); ε_act dropped (U3) | **Repaired** per head; cross-head scope reopened by S1 |
| CH1-S2: per-tick Kronecker α = 0 | Window-sum precision, projected once (W, U1(d)) | **Repaired** |
| CH1-S3: (IR) omits BΨ^u; observed state | U5 carries BΨ^u at every lag; A, B at posteriors | **Feedback repaired** (re-derived); latent case half repaired (S2) |
| CH2-S1: credited ≠ valued | U2: expected post-map credit, E outside the inverse | **Repaired as a definition**; booked credit needs predictable maps (m1) |
| CH3-S1: product of per-head gaps | Σ_hΠ_tδ^h_t (U3(b)) | **Repaired in the product case**; that case is excluded by U4(b) (S1) |
| CH5-S1: Prop. C false for matrices | Replaced by U2 | **Repaired** |
| CH6-S1: latent state; reference count | U5 with A, B held | **Half repaired** (S2): the joint (B, G) condition binds |

### 8.5 One operation?
**A unified system, the closest to operational unity in the round,** and honest about it (§7).
- One map with typed handlings.
- Two condition formulas (Kalman on F, (W) on Θ).
- The act as a condition step only at its own fixed point.
- Four named exceptions: Π, structural moves, the act's fixed point, and 𝒦_b's three parts.
- Its handlings are CI2's three redirections, instantiated: port permutation = rename; intervention = fix cmd; mask and data source = re-source; clock = rename of the iteration.

### 8.6 Learned versus set
- Clean.
- The phase sensor and the clock type by emission support are structural and argued; CCI3 judges their place.
- The drift prior per block family is the one prior that still governs a regime (§12.2), as stated.

---

## 9. Picks, joins, the strongest operation

**Most original: CI2.**
- **Thm 1** turns the safety of an "off" form into a fact about which operation its handler touches. It follows from two laws (substitution, discardability) true in every probabilistic semantics. CH6's split and Miles's null become consequences, not devices.
- **Thm 2** correctly names cH's representation dependence: a handler unsound for the theory of distributions.
- **Novelty.** Using a handler algebra as the definition of an agent's state operation, with guarantees moving from module proofs to handler classes, is not in Pyro, ChiRho or Wang et al. 2025 as far as I can check.

**Boldest: CI5.**
- It claims the act's objective is not given but is the adjoint of the kernel that builds her state, with innate content only at the body. It reads satiation on her own forecast, against a binding constraint's present reading, and says so.
- It makes caution, curiosity's metric and self-efficacy derivatives of one function.
- If it holds, the line's need cost stops being a module.

**Strongest operation: CI6** as the host, with the joins below. Mathematically it has the most re-derived content and the fewest broken claims beyond its two serious ones, both repairable from the round's other designs.

**Joins and special cases.**
- **One write, four forms.** CI1's condition on conjugate clusters, CI2's conjugate handler (W), CI3's selection on conjugate traits and CI6's (W) at observed regressors (U1(b)) are the **same update**.
- **CI6's (W) is CI1's BONG-LIN step** with CH2's certified metric. CI6's typing sentence is what CI1 lacks for its F2: the moment-condition loss is CI6's command-type estimating function.
- **CI3's 𝒮 ∘ 𝒦 ∘ 𝒯 is CI1's predict and condition** in particle form (Shahshahani's metric is Fisher's): recombination at ρ = 1 is CI1's Boyen–Koller m-projection, and β is CI1's η. CI3's per-locus intensities and CI1's product-family step fail in the same way (Y1).
- **CI4's array is the host's chain with a start index.** CI4 Prop. 1 shows that the host's floor is Shiryaev's hazard. CI3 Prop. 5 and CI4 Prop. 5 are the same hazard posterior, and CI4's soft counts fix CI3 m4. CI4's commit is the **discrete companion** that CI1 (F1), CI3 (Prop. 9) and CI6 (§7.3) each leave outside their step.
- **CI6's handlings are CI2's redirections.** CI2 Thm 1 is CI6 U6's classification; CI2 Thm 4 is CH5's Prop. R, which CI6 adopts.
- **CI5's need is the adjoint of CI6's tick kernel.** It replaces CH5's 𝒥, 𝒞 and 𝔊 in CI6's (A) and gives CI1's act-cluster loss its −log preferred density (CI1 Prop. 3(e)).
- **The joined operation:** CI6's box as the kernel; CI1's step (S1-repaired: condition jointly on co-supported blocks, then m-project), with CI6's typed estimating functions as its losses and predictable temperatures; CI4's test (S1-repaired null) for births, merges and splits; CI2's handler semantics for the act, the "off" forms, K4 (S2-repaired) and replay; CI5's adjoint (S1-repaired gate) as the act's cost.

---

## 10. Proposed slots for round CJ (a deepening round)

1. **CJ1. The joined host, one step.**
   - CI6's box, with CI1's dual-affine step repaired (joint condition on co-supported blocks, then m-projection) as the one write.
   - CI6's three estimating functions as its losses; predictable temperatures and maps, so that booked credit equals value (Y2).
   - Budgets in √KL (Y3).
   - Count the auxiliary state (tangents, buffers, sites) honestly.
2. **CJ2. Structural moves as one sequential test.**
   - CI4 with the continuing-cells null.
   - Births, merges, splits and branching under one Ville bound; Lai's delay re-derived for the host's switching AR stream.
   - Hazards by soft counts (absorbing CI3's modifier loci); the composite null widened by the ledger.
   - What a commit does to the joint beam and to Theorem P.
3. **CJ3. Handler semantics with laws.**
   - CI2 deepened: the ledger as a semi-modular two-copy term, so that the run has one denotation.
   - K4 noninterference with declassification at cmd, stated for closed loop.
   - cH as a noise-explicit second term.
   - Thm 1 proved for the three-level tower and for replay; which handlings commute (clock and replay, clock and twin).
4. **CJ4. The need as adjoint inside the act.**
   - CI5 with the per-candidate gate.
   - Backward closure on the hybrid space (per-mode quadratics, the flat top in closed form, linearised port rows).
   - Horizon weights from learned configuration survival instead of ρ.
   - Caution and stilling under need for the newborn; the present-gate special case computed beside it.
5. **CJ5. His effect on her with her state hidden.**
   - CI6 U5 as a joint (B, G) solve given A and C.
   - The minimal K and conditioning; the map from held steps to impulse responses with random durations.
   - The similarity freedom of her latent basis; propagation of A's posterior.
   - What part of G_⊥ remains unidentified.
6. **CJ6. Forgetting and retention across heads, proved for the joined host.**
   - A per-head evidence contraction (the KL or TV analogue of CH3's δ(R^h_t)).
   - The interaction matrix computed from the additive emission's gains (Dobrushin comparison with a checkable row-sum), or the Haar-band emission that makes it triangular.
   - CI3's (ET) as the retention companion.
   - One statement that is not vacuous at eight heads and several scales.

---

## 11. Checks

| Id | What | Result |
|---|---|---|
| ci1_meanfield.py | 2 + 2 Gaussian blocks, product prior, quadratic coupling loss; one step of (O) over 𝒬 against the Schur complement | step precision = diagonal block of the posterior; eig(step − Schur) = (0.081, 0.151) > 0: mean field, over-confident |
| ci1_capacity.py | scalar cluster, linear forgetting to N(0, 1), conjugate condition on y = 2, noise R; stationary H, credit per tick, H − H⁻ | ε = 10⁻³, R = 100: H = 1.518, credit = 1.08·10⁻⁵ (credit/ε = 0.011, credit/ε² = 10.8), H − H⁻ = 4.1·10⁻³. ε = 10⁻², R = 1: H = 2.27, credit/ε = 1.11 |
| ci1_bkterm.py | 2000 random 3 × 3 joints p (exact) and p̃ (approximate): [KL(p‖Πp̃) − KL(p‖p̃)]/KL(p̃‖Πp̃) | min −52.8, median −1.68, max 54.0: not an identity |
| ci1_tensor3.py | sup KL(PK‖QK)/KL(P‖Q) for K = BSC(0.1) ⊗ BSC(0.1) and BSC(0.1) ⊗ BSC(0.2) | 0.7805 and 0.7006 against max factor 0.64; the maximisers sit on the diagonal (repetition channel; exact 0.82·0.9518 = 0.7805) |
| ci3_beta.py | scalar Gaussian, correct model, I^cert = run information; β by bisection on realised KL against ½tr | P(β < 1) = 0.303, 0.206, 0.002 at P·I = 0.1, 1, 10; E[β \| β < 1] = 0.70, 0.68, 0.68 |
| (by hand) | CI3 x* under (G)'s order | 0.3343 and 0.8433 against the printed 0.3317 and 0.8365; same threshold |
| ci4_evalue.py | one existing cause N(0, 1); fresh cause base N(0, 9); ρ = 10⁻³, F = 5, π_∗ = 1; stream 0 then 3 from ν = 50 | W(∗, ν) = 0.96 at 3 ticks; E = 958 against 1/W̄ = 1003; crossing of A = 5000 after 1641 ticks (bound 1609); against the continuing cells, after 2 ticks |
| ci6_u5joint.py | CI6's system; joint (B, G) given A, C; B fitted to the total response with his path omitted, then U5 | joint singular values (1.87, 1.38, 0.24, 0.012) at H = 0.8 and (1.16, 0.44, 0.071, 0.023) at H = 0, exact joint recovery; B̂ = (−1.45, 5.19) and (0.14, 1.12); U5's Ĝ = (0.23, −0.50) and (0.32, −0.57) against (0.6, −0.3) |
| (by hand) | CI1 Prop. 3(b) and 4(a); CI2 H1 TE row and H2; CI3 Prop. 4(b) and 6(a); CI4 Prop. 1 odds recursion and (Ω); CI5 Props. 2–3; CI6 U4(a) and the U5 identity | all as stated in §§3–8 |

---

## 12. Sources

As cited by the designers, plus the following, from prior reading and not re-checked this round:
- Plummer, *Cuts in Bayesian graphical models*, Statistics and Computing 25 (2015): the cut distribution is not the posterior of a joint model.
- Carmona and Nicholls, *Semi-modular inference*, AISTATS 2020: the tempered cut and its two-stage (auxiliary-copy) construction.
- Ahlswede and Gács 1976; Anantharam, Gohari, Kamath and Nair 2013: SDPI constants and their tensorisation for product inputs. The repetition counterexample to input-free tensorisation is re-derived here (ci1_tensor3.py).
- Lai 1998; Siegmund and Venkatraman 1995: mixture or GLR delay against a fixed pre-change null.

No web search was needed for this critique.
