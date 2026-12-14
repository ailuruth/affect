# CK2: The universal edit test. Structure under a learning null: each edit's predictive against the best hindsight fit of everything that precedes it, at the host's one learning rate; her own act first only where her draw can tell; whether revision erases kept open by one lever priced in nats

Designer CK2, round CK (deepening; full pace), 2026-12-14. Slot (00-brief.md, CK2 row): *structure under a learning null. CJ2's edit test made valid when the continuing cause is itself still learning (CCJ1: charge its regret and stay probability in the threshold, or a universal-inference or reverse-information-projection denominator), with the null's own hazard; the precedence of her own act applied only on directions her instrument identifies (CJ5's kernel; CCJ3); the erase-or-overlay question kept open by a named lever, not answered case by case; Gershman et al. 2017 and generalized universal inference cited.* Main thread: unity.

**Binding sources read.** Round CK's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); the summary, Report 86 and the open-questions list of report.md (the erasing-or-overlaying question, `detach`, `own.time`, `mourn.drains`, `seek.forecast`, K4); CJ2 in full; CJ5 §0–§6 (the kernel J1–J2, the cap J6, τ²); critic-CCJ1.md (§1, §2 X1–X5, §4, §9), critic-CCJ2.md (§1, §3, §9–§10), critic-CCJ3.md (§3, §8–§11, §14).

**Read in the original this round.**
- **Dey, Martin and Williams,** *Generalized Universal Inference on Risk Minimizers*, arXiv 2402.00202v3 (HTML text, first ~100k characters): the online GUe-value G_{n,on}(θ) = exp[−ω Σ_{i≤n}{ℓ(θ̂_{i−1}; Z_i) − ℓ(θ; Z_i)}] (their Eq. 2), with θ̂_{i−1} any estimator on the first i − 1 points; the offline split form (Eq. 3); the **strong central condition** (§3.2): there is ω̄ > 0 with E exp[−ω{ℓ(θ, Z) − ℓ(θ*, Z)}] ≤ 1 for all θ and all ω ∈ [0, ω̄); Theorem 3 (Pr{G_n(Θ₀) ≥ 1/α} ≤ α for every Θ₀ ∋ θ*, at every stopping time for the online form; Lemmas 1–2 give the e-process and e-value properties); §4.1 (data-dependent learning rates ω̂_i under a "unit-dominance" condition, Theorem 4); Algorithm 1 (bootstrap calibration of ω, after the general posterior calibration algorithm).
- **Gershman, Monfils, Norman and Niv,** *The computational nature of memory modification*, eLife 6:e23763, 2017 (PMC text, results and methods): a time-sensitive Chinese-restaurant prior over latent causes (old causes weighted by a power-law temporal kernel 𝒦(τ) = 1/τ summed over their past trials, a new cause weighted by α); Gaussian likelihoods per cause (Eq. 16); a **local MAP** approximation (Eq. 14–15: each trial's cause chosen conditionally optimally given earlier hard assignments); within a cause a Rescorla–Wagner/delta rule gated by the cause posterior, w_kd ← w_kd + η x_td δ_tk with δ_tk = q_tk(r_t − Σ_d w_kd x_td); the reading "new memories are formed when the structure learning mechanism infers that a new latent cause underlies current sensory observations", while old memories are modified when old and new observations are inferred to share a cause; gradual change resolved by unlearning, accumulated prediction error raising the posterior of a new cause; stronger memories giving larger prediction errors and so new causes; older observations less likely under the prior to share a cause. Parameters set by hand (α = 0.1, η = 0.3, σ_r² = 0.4, …), as the authors say.
- **Wasserman, Ramdas and Balakrishnan,** *Universal inference*, PNAS 2020 (arXiv 1912.11436; abstract only this round): split likelihood-ratio tests with finite-sample validity for composite nulls without regularity conditions, runnable sequentially for anytime-valid p-values and confidence sequences. Its running-estimator form and its prior-posterior-ratio confidence sequences are used here from prior reading.
- **Grünwald, de Heide and Koolen,** *Safe testing* (arXiv 1906.07801; JRSSB 2024; abstract only this round): growth-optimal (GRO) e-variables for composite nulls and alternatives take the form of Bayes factors with special priors. The reverse-information-projection characterisation (the GRO e-variable for a simple alternative q is q/p_{←q}, with p_{←q} the reverse information projection of q onto the convex hull of the null) is used from prior reading.

**From prior reading, not re-checked this round:** everything CJ2 lists (Alami, Maillard and Féraud 2020; Fukushima and Yamanishi; Ville; Lai 1998; Lai and Xing 2010; Shin, Ramdas and Rinaldo 2024 (e-detectors); Grünwald and van Ommen 2017; van Erven, Grünwald and de Rooij 2012; Hughes and Sudderth 2013; Knoblauch and Damoulas 2018; Turner, Saatçi and Rasmussen 2009; Gershman, Blei and Niv 2010); Grünwald and Mehta 2020 (the central condition and fast rates); Holmes and Walker 2017 and Lyddon, Holmes and Walker 2019 (calibrating the power of a generalised posterior by matching the sandwich); Vovk 1990/2001 (mixability; the aggregating algorithm's η-mix); Cappé 2011 (online EM with fixed-lag smoothed statistics); Berger and Boos 1994 (p-values maximised over a confidence set for a nuisance parameter); Blakemore, Wolpert and Frith 2002 (the comparator account of agency); Pan et al. 2022 (Iso-Dream); Robins and Greenland 1992; Imai, Keele and Yamamoto 2010.

**No validation was run.** No simulation of behaviour, no scripted partner, no gate, no benchmark. Seven checks of equations (K1–K7, §15) are in /tmp/claude-0/ck2/checks.py; none samples a stream to estimate an error rate.

**Independence.** I read no other round-CK design.

---

## 0. The operation in one paragraph

CK2 is the structural half of the joined operation: the second write rule, R2, the priced commit. Its objects are CJ2's: per head, one array of cells. A cell is either a committed cause continuing or an **edit** in force since some start k. An edit is a child tied to its parent on some typed coordinate groups and free on the rest, or a merge. Read 1, the array as Bayes, is unchanged. It is the tick's condition on one categorical factor. What changes is read 2, the test, in three ways.
- **(1) A hindsight denominator.** CJ2 divided each edit's predictive by the *learning* predictive of the structure that precedes it. That ratio is not a martingale when the truth is a fixed member of that structure (CCJ1 S1). CK2 divides instead by the **best hindsight fit** of the preceding structure: the maximum over its components (the continuing cause, or any preceding edit at any start in the window) of the likelihood at the fitted parameters, restricted to the region the continuing block's own posterior certifies. This is universal inference with a confidence-set nuisance, in Berger and Boos's form. Exactly: the new statistic is CJ2's statistic minus the continuing cell's realised regret (Prop. U1). So "charge the regret" and "use a universal-inference denominator" are one repair, not two.
- **(2) One learning rate.** Every term is raised to one rate λ_s = η_s·w_s. Here η_s is the host's own tempering, read from the one misfit block, and w_s is the parent lineage's predictable engagement. The numerator is the host's tempered predictive in Vovk's η-mix form. The test is therefore an e-process under every law for which the preceding structure is the η-central risk minimiser (Prop. U2): generalized universal inference, with the learning rate being the one the host already tempers by. CJ2's previous-window misfit D̄ is retired. The null's own hazard appears only in predictable quantities, never as a decaying path weight in the denominator.
- **(3) Precedence where the draw identifies.** Her own act is tested before the world only on the part of her command's effect that her own draw identifies. On CJ5's kernel, own and through-other edits are one ambiguous group, unordered, and a change there commits as "the total effect of my command changed", with its split left at the posterior (Prop. U5).

The commit writes what CJ2 wrote. One switch-conditional trigger is added: whether an erasing write records the version it destroys, priced in nats by one lever κ_er. It keeps the erase-or-overlay question open without touching the test.

**The one-line form.** For head h, a parent lineage i with window start a, an edit cell c = (e, k) with k ≥ a, and λ_s = η_s w_s(i):

  log E_t(c) = Σ_{s=a}^{t} λ_s log m^{c}_s(o_s) − max_{n ∈ 𝒩(e)} sup_{θ ∈ C^{n}_a} Σ_{s=a}^{t} λ_s log p_{n,θ}(o_s | ·),  commit c ⇔ log E_t(c) ≥ log A_{e,k} = log(η F_{e,k}/ρ_{e,k}).   (U)

- m^c_s is the cell's η-mix predictive: the continuing cell's for s < k and the edit's for s ≥ k, each computed from the host's tempered posterior.
- 𝒩(e) is the precedence null of e: the continuing structure, plus every edit e′ ≺ e at every start k′ ∈ [a, t].
- C^n_a is the region of the null's parameters at a that the host's own block certifies at level α_C (the whole space when α_C = 0).
- ρ is the learned hazard and F the code length a false commit puts at stake.

Every object is a predictive density, a fitted likelihood, a learned rate, a code length or a count. Nothing names a situation.

---

## 1. Objection ledger

| Objection (critic) | Handling | Where |
|---|---|---|
| **CCJ1 S1(a), serious:** Prop. 2's class excludes the nulls it is applied to. A preceding cell that is still learning is outside the class during its transient; check: P(sup S ≥ log 20) = 0.98–1.00 against 0.05 | **Repaired.** The denominator is a hindsight fit, not a learning predictive. For every fixed parameter of any preceding component, the statistic is dominated by a nonnegative supermartingale (Prop. U2). The truth "a fixed member of the learning null" is now inside the class by construction. The identity log E = S_CJ2 − R^c_realised (Prop. U1, check K1) shows this is CCJ1's repair (i) with the realised regret in place of a bound. The two repairs CCJ1 offered are one | §3.2, Props U1–U2 |
| **CCJ1 S1(b), serious:** the null is a hazard mixture, so its path weight decays as (1 − ρ_out)^{t−k} and a fixed log A is not time-uniform | **Repaired.** The denominator is a maximum over null components, with no prior weights, so nothing decays. The null's own hazard (its stay probability, its preceding edits' hazards) enters only the predictable engagement weight w_s and the numerator's mixture, where it cannot break validity. L^≺ is removed from the threshold | §3.2, Prop. U2(c) |
| CCJ1 S1 repair: "re-derive Prop. 5(a) as a comparison of regrets" | **Stronger than asked.** Under (U) the truth "an own edit at ν" is a member of every world edit's null, fitted in hindsight. Prop. 5(a) then follows from Ville directly, with no regret comparison | Prop. U5(a) |
| **CCJ1 m1:** Δ_min ignores the host's forgetting; use n_eff | **Done.** n_eff := (Λ_i − Λ⁰)/I, the continuing block's current precision in units of per-tick information, under CJ6's variance-only drift. The line is Δ²_min ≈ r_a² = 2[log(1/α_C) + (d_i/2)log(1 + ηn_eff/d_i)]/(η n_eff) | Prop. U4 |
| **CCJ1 m2:** D̄ is certified at Rényi order 2 from a log-loss gap without a tail condition | **Removed with D̄.** Validity needs the strong central condition at rate η. For the host's Gaussian blocks this is a ratio of variance proxies: η ≤ s²/σ²_ψ₂, with σ²_ψ₂ the residual's sub-Gaussian proxy. That proxy is the tail condition CCJ1 asked to be stated (Prop. U3, check K2) | Prop. U3 |
| **CCJ1 m3:** tied children of a merged cause need re-pointing | **Stated.** On (j ⇒ i), every child tied to j is re-tied to i on the same groups. The cause tree stays acyclic | §3.5 |
| **CCJ1 m4:** Lai's bound constrains the false-alarm rate, not a per-start probability | **Stated "in order".** The delay is first-order optimal in order | Prop. U4 |
| **CCJ1 m5:** CJ2's η and CJ1's η differ; one read can set both | **Unified.** One rate. The test reads the host's tempering η_s from the one misfit block (CK3's object), and the numerator is the host's own tempered predictive | §3.3, §6 |
| **CCJ1 m6 / X1:** the array is a factor only of the enlarged carried family | **Adopted.** The cells are a categorical factor of CK1's enlarged family. The test adds only reads | §6 |
| **CCJ2 S1, serious:** the erase/overlay line is Gershman et al. 2017's account | **Cited and narrowed** after reading it in the original. What survives: the quantitative line with an error rate, its n_eff scaling, partial edits, and the lever κ_er. The qualitative criterion (same inferred cause ⇒ modify; new cause ⇒ new memory) is theirs | §5, §9 |
| **CCJ2 S2, serious:** a tempered likelihood ratio that stays an e-value under misspecification is generalized universal inference | **Cited, read in the original, and adopted as the statistic.** CK2 *is* online GUI on log loss, with an η-mix numerator, a precedence-union null and a confidence-set nuisance. What survives is narrowed to the placement (§9 item 2) | §3.3, §9 |
| CCJ2 m1: comparator model and Iso-Dream beside clause (ii) | Cited | §9 |
| CCJ2 m2: lagged counts are fixed-lag online-EM statistics | Labelled (Cappé 2011) | §3.6 |
| CCJ2 m3: Knoblauch–Damoulas model selection inside BOCPD | Cited as the nearest prior for several edit kinds per start | §9 |
| CCJ2 m4: Prop. 8(a) is CJ6's (R) with a diagonal Gram | Retention is stated once, as CJ6's (R); CJ2's 8(a) is its block-diagonal case | §3.6 |
| **CCJ3 S1, serious:** the erasing-or-overlaying question is answered case by case, with no lever | **Repaired.** The derived line (Prop. U4) decides only which writes are in place. Whether an in-place write erases is one lever, κ_er ∈ [0, ∞]: the nats of content an erasing write may destroy unrecorded. It reaches absorption and merges alike. It leaves the test, its guarantees and the live belief untouched. None of its settings is chosen | §5 |
| **CCJ3 S2, serious:** clause (ii) decides attribution exactly where no evidence can (CJ5's kernel) | **Repaired.** Clause (ii) reads Own_id, the command coordinates whose effect lies outside the image both her own and the other's coefficients can produce. On that intersection a group γ_amb is unordered and commits as "total effect changed", with the split at the posterior (CJ5's prior plus capped group 2). Its dimension is CJ5's count (check K5) | §2.2, Prop. U5 |
| CCJ3 m1: Γ = CJ4's sides × {content, own, volatility} | **Adopted**, with own split into own_id and amb | §2.2 |
| CCJ3 m2: the `mourn.drains` domain should follow the neutral scope | Placed on every record, dormant cause and coefficient learned from the other's ports, the records written under κ_er included | §12 |
| CCJ3 m3: one currency for misfit | D̄ is retired. The test reads η only | §3.3 |
| CJ2 §14.1 (own weakest point): D̄ is a previous-window plug-in | Replaced by a predictable η_t from the misfit block. In the well-specified case validity needs no certificate at all (η ≤ 1). See §14 for what remains | Prop. U2 |
| CJ2 §14.5: merges are slow | **Repaired.** A merge is tested against "distinct by at least the line", so its statistic grows linearly when the causes coincide | Prop. U6 |

---

## 2. Objects

### 2.1 Kept from CJ2
These are kept without change: the stream with masks, her command u_t never in o_t (R1′) and entering every predictive as a forward input; heads and committed causes; blocks partitioned into typed coordinate groups; the innate base β = Π_γ β^{[γ]}; the additive edit (i, g) (tied on Γ∖g, free on g from β^{[g]}) and the subtractive edit (j ⇒ i); cells (e, k) on a start grid within window W_h; and per-cell conditional statistics. The array is a categorical factor of CK1's enlarged carried family, and each cell's statistics are that factor's conditional blocks (CCJ1 X1).

### 2.2 Γ, refined: sides, and own split by what the draw identifies
- Γ = Σ × T, where Σ = CJ4's causal sides {world, self} and T = {content, own_id, amb, volatility}.
- **own_id and amb** exist only in command-effect blocks: CJ5's (B, G) for an engaged item set, and command columns that act on evidence directly. Let 𝓛 be CJ5's identification map (her draw's instrumented responses as a linear function of the coefficients). Write U = 𝓛(B-space ⊕ 0), the image of her direct coefficients, and V = 𝓛(0 ⊕ G-space), the image of the through-other coefficients. Then:
  - **amb** is the coordinate subspace whose image lies in U ∩ V: changes of her direct effect that are observationally identical to changes of her effect through the other. When 𝓛 is injective on each factor, dim(U ∩ V) = dim ker 𝓛 = max(0, n·d_r − d_o·ν) in CJ5's count (check K5: equal at n = 2, 3);
  - **own_id** is the rest of B, whose image lies outside U ∩ V;
  - the rest of G stays with the world side, typed to the other's ports.
- **The regrouping is a read, refreshed at window close.** Its dimension is CJ5's integer count from learned (n, d_o, ν). Its basis is the eigenvectors of the group-1 information J₁ᵀWJ₁ with the smallest eigenvalues, that many. No tolerance is set: the count is structural, and ν is read from the learned reaction latency. It is a change of basis within one block, so it adds no state.
- Own_id := {(σ, own_id) : σ ∈ Σ}. This is the set that clause (ii) reads.

### 2.3 Precedence (CJ2's order with clause (ii) restricted)
e′ ≺ e iff (i) same parent and g′ ⊊ g, or (ii′) g′ ⊆ Own_id and g ⊄ Own_id. As in CJ2 this is a strict partial order (inclusion is acyclic, and (ii′) composes with (i) as (ii) did: CCJ1's transitivity argument carries over with Own replaced by Own_id). γ_amb is in neither side of (ii′): an amb edit neither precedes nor is preceded by world edits through (ii′), only through (i).

### 2.4 Engagement and lineage
- The **lineage** of cause i is i's continuing cells together with all of i's open edit cells.
- w_s(i) := Σ_{c ∈ lineage(i)} W⁻_s(c) ∈ [0, 1], the lineage's prior mass before o_s. It is predictable.
- Mass that moves between i and its own edits after a change stays in the lineage, so the test of i's edits does not lose weight when the change it tests occurs. Data that another cause explains enter with small weight: explaining away is read 1's.

### 2.5 The rate
- λ_s = η_s · w_s(i). η_s ∈ (0, 1] is the host's tempering for the block's temperature class, read from the one misfit block (CK3's object), and fixed before o_s.
- The test has no rate of its own.

---

## 3. The tick

### 3.1 Read 1 (Bayes): unchanged
W_t(c) = W⁻_t(c)ℓ^c_t(o_t)/p_t(o_t), with injections at the learned hazards, as CJ2 §3.1. Under the host's tempering, each cell's statistics take o_s at weight λ_s (soft counts times temperature). That is the one step's conjugate condition at its class temperature (CJ1), so the cells' posteriors *are* tempered posteriors.

### 3.2 The denominator: the best hindsight fit of what precedes
For an edit e of lineage i, the **precedence null** 𝒩(e) has these components:
- n = (cont): cause i continuing, with the host's drift model on its blocks, parameters θ = θ_{i,a} (its state at window start a);
- n = (e′, k′) for each e′ ≺ e and each k′ ∈ [a, t]: cause i continuing until k′, then e′'s child, with parameters (θ_{i,a}, θ^{free}_{e′}).

The fit is
  log D_t(e) = max_{n ∈ 𝒩(e)} sup_{θ ∈ C^n_a} Σ_{s=a}^{t} λ_s log p_{n,θ}(o_s | o_{a:s−1}, u),
with C^n_a = C_a(i) × (free parameters unrestricted). C_a(i) is the level-α_C region of the continuing block at a:
  C_a(i) = { θ : π_0(θ)/π_a(θ) < 1/α_C },
the **prior-posterior-ratio set** of i's tempered block (Wasserman, Ramdas and Balakrishnan 2020). With α_C = 0, C_a is the whole space, which gives plain universal inference on the window.

Three facts:
- **Computable.** Every block is in an exponential family (CK1's carried family). Its tempered log-likelihood is concave in the natural parameter, and, for a drifting Gaussian block, the Kalman marginal given θ_a is Gaussian in θ_a. So each sup is a concave maximisation over a convex region (an ellipsoid for Gaussian blocks): global, and a function of sufficient statistics. The maximum over k′ uses prefix sums of the window's per-tick statistics, which the store's recent stretch already holds. A non-concave block (a mixture inside a cell) is the one place where a local fit could undercut validity. It is named as an exception (§6).
- **No path weight.** Components enter by a maximum, not by a hazard-weighted mixture. Nothing in D_t decays with t − k.
- **The null now learns in hindsight.** A preceding edit begun recently is fitted at its best parameters. That is exactly the case CCJ1's check broke.

### 3.3 The numerator: the host's own tempered predictive
For s < k, m^c_s is the continuing cell's η-mix predictive. For s ≥ k, it is the edit cell's:

  m^c_s(o) = ( ∫ π^c_{s−1}(θ) p_θ(o | ·)^{λ_s} dθ )^{1/λ_s},

where π^c_{s−1} is the cell's tempered posterior: the host's, so no new state. At λ = 1 this is the Bayes predictive. For λ < 1 it is Vovk's η-mix (a loss, not a normalised density). The η-mix is what makes the mixture numerator valid under the central condition (Lemma U0). Because π_t ∝ π_0 Π p^{λ}, the running product Π_s m_s^{λ_s} is the cell's tempered marginal likelihood. The numerator is then the log-weight the array already carries, up to CJ2's injection terms (its identity C4). It is a read.

### 3.4 Read 2, the statistic
log E_t(c) = Σ_{s=a}^{t} λ_s log m^c_s(o_s) − log D_t(e). This is (U). It is one running scalar per open edit cell, plus per lineage the fits of its null components (functions of sufficient statistics).

### 3.5 Commit: what R2 writes
At tick t, among the cells with log E_t(c) ≥ log A_{e,k}, R2 commits the one with the largest surplus (one per head per tick). Open cells continue against the updated structure.
- **Additive (i, g) from k.** A new cause i′, tied to i on Γ∖g, with the cell's statistics on g. i is unerased.
- **Subtractive (j ⇒ i).** j's statistics are added to i's. Every child tied to j is re-tied to i on the same groups (CCJ1 m3). j is removed. If κ_er < ∞, a record of j is written first (§5).
- **Record on erase (only when κ_er < ∞).** See §5.
- **Theorem P (CH3)** logs the start uncertainty discarded by collapsing (e, ·) onto k̂.

### 3.6 Kept as CJ2 stated, with labels
- **Hazards** are Gamma(a₀ + C_e, b₀ + X_i) on lagged soft counts. These are Cappé's fixed-lag online-EM sufficient statistics (CCJ2 m2), unbiased and not self-confirming (CJ2 Prop. 6).
- **The threshold** is h* = log(ηF/ρ), the first-order Shiryaev form (CJ2 Prop. 7, re-derived by CCJ1).
- **F.** It is log(1/π_k(e)) for an additive edit, and log(1/π_k(e)) + (d_j/2)log(1 + n_{j,k}) for a merge.
- **Retention** is CJ6's (R), whose block-diagonal case is CJ2's 8(a) (CCJ2 m4).
- **Archiving** dormant causes to the store and replay continuing a statistic, never restarting it, are as in CJ2 §3.6–3.7. Ville's single-use rule applies to stored data.

---

## 4. Guarantees

Notation: H₀(e, k; η) is the set of stream laws Q under which some null component n ∈ 𝒩(e), with parameter θ° ∈ C^n_a, is the **λ-central risk minimiser** against e's alternatives. That is, for every s ≥ a and every θ in the cell's parametric class,

  E_Q[ (p_θ(o_s | ·)/p_{n,θ°}(o_s | ·))^{λ_s} | 𝓕_{s−1} ] ≤ 1.   (central)

The condition is conditional and per tick, the time-series form of Dey, Martin and Williams's strong central condition at rate λ_s.

**Lemma U0 (the η-mix keeps the central condition).** If (central) holds for every θ in the cell's class, then E_Q[(m^c_s/p_{n,θ°})^{λ_s} | 𝓕_{s−1}] ≤ 1.
*Proof.* (m^c_s)^{λ_s} = ∫π^c_{s−1}(θ)p_θ^{λ_s}dθ, so the conditional expectation equals ∫π^c_{s−1}(θ)E_Q[(p_θ/p_{n,θ°})^{λ_s} | ·]dθ ≤ 1 by Tonelli. ∎ (Check K3: the two sides agree to 10⁻¹⁵ at η = ½ for a Gaussian class; the value is 1 at the boundary rate.) The ordinary Bayes mixture would not do: (Σwx)^λ ≥ Σwx^λ by concavity, which is the wrong direction. This is why the numerator is the η-mix.

**Lemma U0′ (weights).** If (central) holds at rate η, it holds at every λ = ηw with w ∈ [0, 1], since E[X^{ηw}] ≤ (E[X^η])^w by Jensen (check K7). So the predictable engagement weights cost no validity.

### Prop. U1 (one repair, not two: the universal statistic is CJ2's minus the realised regret)
Take α_C = 0, a single null component n = (cont), and λ ≡ 1. Then

  log E_t(c) = S^{CJ2}_t(c) − R^{cont}_{a:t},  R^{cont}_{a:t} := sup_θ Σ_{s=a}^{t} log p_θ(o_s) − Σ_{s=a}^{t} log q^{cont}_s(o_s) ≥ 0,

where S^{CJ2} is CJ2's statistic at η = 1, D̄ = 0 (the edit's predictive over the continuing cell's, from k), and R^{cont} is the continuing cell's realised prequential regret on its stretch.
*Proof.* Split the numerator at k. The numerator is Π_{s<k} q^{cont}_s · Π_{s≥k} ℓ^c_s = Q_{a:t}·exp(S^{CJ2}), with Q_{a:t} = Π_{s=a}^{t} q^{cont}_s. Divide by D = sup_θ Π p_θ. ∎ (Check K1: 13.6893436257 both ways.)

**Reading.**
- CCJ1's repair (i) (charge the null's regret in the threshold) and repair (ii) (a universal-inference denominator) are the same statistic, with the *realised* regret in place of a time-uniform bound. The realised regret is always smaller than the bound, so it is never worse.
- Equivalently, log E = G_t − R^{cont}_{a:k−1} − R^{c}_{k:t}: the generalised likelihood ratio of "edit at k" against "no edit", minus the regret the predictable numerator pays on each side. This is the standard relation between universal inference and the likelihood-ratio test, here per start and per edit kind.

### Prop. U2 (false commits under a learning, misspecified null)
For every k, every Q ∈ H₀(e, k; η) with θ° ∈ C_a, and every stopping time:

  P_Q( sup_t log E_t(c) ≥ log A_{e,k} ) ≤ 1/A_{e,k} = ρ_{e,k}/(η F_{e,k}).

Including the nuisance set: P_Q(edit e commits from k) ≤ ρ_{e,k}/(ηF_{e,k}) + P_Q(θ_{i,a} ∉ C_a(i)).

*Derivation.*
1. **Dominate.** D_t ≥ Π_{s=a}^{t}p_{n,θ°,s}^{λ_s} because θ° ∈ C^n_a and n ∈ 𝒩(e). So E_t ≤ M_t := Π_{s=a}^{t}(m^c_s/p_{n,θ°,s})^{λ_s}.
2. **Supermartingale.** By Lemmas U0 and U0′, M is a nonnegative Q-supermartingale from 1. For s < k the numerator is the continuing cell's η-mix, which is also in the class.
3. **Ville.** P(sup M ≥ A) ≤ 1/A.
4. **The nuisance.** With q = 0 (no drift), the prior-posterior ratio is itself the η-mix e-process of the continuing block (π_0/π_t = Π_s(m_s/p_θ)^{λ_s}, since Z_s/Z_{s−1} = m_s^{λ_s}). So P(θ° ∉ C_a for some a) ≤ α_C once for the cause's whole life (the confidence-sequence property). With drift, θ_{i,a} is a random state, and α_C is the host's posterior coverage at each window start (Bayesian, exact under a well-specified host). It is charged per window. ∎

**(a) The learning null.** When Q is a fixed member of the null's own model (well specified), (central) holds at every λ ≤ 1, because E[(p_θ/p_{θ°})^λ] ≤ (E[p_θ/p_{θ°}])^λ = 1. So **CK2 is valid for every learning null at η ≤ 1 with no certificate at all.** That is the case CCJ1's check broke: truth inside a preceding cell that is still learning from a far base.

**(b) Misspecified.** The null is "the continuing structure is the risk minimiser among the edits that do not precede e": the right null when every model she holds is wrong. Validity needs η_s ≤ η̄ for the null's central rate.

**(c) The null's own hazard.** No hazard enters D. The continuing cause's stay probability and its preceding edits' hazards enter only:
- w_s, which is predictable;
- the numerator's mixture (read 1's prior), which is predictable and affects power only.

So the bound holds at a fixed log A, uniformly in time, repairing CCJ1 S1(b). The preceding edits' rates also no longer appear as a mixture weight L^≺ in the threshold: CK2's threshold is log(ηF/ρ) alone.

**(d) What is not covered.** A real change of a kind neither preceding e nor equal to e (an incomparable edit of the same lineage) is not a null of e. If e commits for it, that is a misattribution among real changes, not a false alarm. It is controlled only by the largest-surplus rule of §3.5 (§14).

### Prop. U3 (the central rate of a Gaussian block is its sandwich temperature)
Gaussian location class p_θ = 𝒩(θ, s²), truth with mean θ° and residual z sub-Gaussian with proxy σ²_ψ₂. Write δ = θ − θ°. Then

  E[(p_θ/p_{θ°})^η] = exp(−ηδ²/(2s²))·E[e^{ηδz/s²}] ≤ exp( (ηδ²/(2s²))(ησ²_ψ₂/s² − 1) ),

which is ≤ 1 for all δ iff η ≤ s²/σ²_ψ₂, with equality for a Gaussian residual (check K2: the maximum over δ is 1.000 at η = 0.4 and 0.5, and 1.716 at η = 0.6, for s²/σ² = ½).
- **Reading.** For a Gaussian residual, η̄ = s²/σ² is exactly the sandwich-matched temperature for a Gaussian mean (information over variability of the score, Lyddon–Holmes–Walker), which is CJ1's η.
- **Consequence.** The host's tempering *is* the test's valid rate when its residuals are Gaussian. With heavier tails, the misfit block must read the sub-Gaussian proxy, not only the variance. That is the tail condition CCJ1 m2 asked for, stated once, for the one block that holds it.

### Prop. U4 (delay; the line at n_eff)
**(a) Delay.** For an edit truly in force from ν (start k = ν within the window; the max over k′ removes CJ2's grid-lag factor from the null side only):
- log E_{ν+m} ≥ η[ G_{ν+m} − R^{cont}_{a:ν−1} − R^{c}_{ν:ν+m} ] − (cost of C_a);
- G is the GLR, with conditional drift the KL of the truth from the best null fit;
- R^c ≈ (d_g/2η)log(1 + ηm/d_g) is the η-mix regret of the edit's free groups (only d_g, CJ2's advantage of partial edits, kept).

So the delay is ≈ [log A/η + R]/I_eff, with Bernstein deviations as in CJ2 Prop. 3. It is first-order optimal *in order* against Lai's lower bound on the false-alarm rate (CCJ1 m4), at the price ×1/η and the two regrets.

**(b) The line (with drift).** Let n_eff := (Λ_i − Λ⁰)/I be the continuing block's precision in units of per-tick information. Under CJ6's variance-only drift it saturates at I/(hq). The null may move θ_{i,a} anywhere in C_a(i), whose radius in noise units is

  r_a² ≈ 2[log(1/α_C) + (d_i/2)log(1 + ηn_eff/d_i)]/(η n_eff).

A sustained shift of size Δ ≤ r_a is fitted by the null (absorbed). For Δ > r_a, the post-change evidence against the best null fit grows linearly, at rate ≈ ½(Δ − r_a)², and commits. So

  Δ²_min ≈ r_a² ∝ [log(1/α_C) + (d_i/2)log n_eff]/(η n_eff).   (line)

Check K6: r_a = 1.20, 0.56, 0.29 at n_eff = 10, 50, 200 (η = 1, log(1/α_C) = 6), and 1.66, 0.78, 0.41 at η = ½. CJ2's form gave 1.27, 0.64 (re-derived as 0.58 at n = 50 in K4's convention), 0.29.
- **The cost of validity is small** where the line matters. Plain universal inference on the window alone (α_C = 0) is costlier: the minimum detectable shift rises to 1.85, 0.89, 0.47 at windows of 10, 50, 200 pre-change ticks (check K4), and long-lived content is protected only up to the window's length. The confidence set restores what CJ2 had: **the line scales with what the block already knows (n_eff), not with the window.**
- **α_C is derived, not set.** Spending half the per-tick budget on each part gives α_C = W_h·ρ_e/(ηF_e). Then log(1/α_C) = log A − log W_h, and the line reads Δ²_min ≈ 2[log A − log W_h + (d_i/2)log n_eff]/(η n_eff).

### Prop. U5 (her own act before the world, only where her draw can tell)
Assume her command has a randomised component from the act's seed (CJ4's draw, the one exogenous source; Cov(ξ) ⪰ σ_ξ²I).
- **(a) No world commit from an identified self-caused change.** Suppose the truth since ν is the continuing structure with only an own_id group changed. That truth is the null component (e′, ν) of every world-touching e (clause (ii′)), fitted in hindsight. So it lies in H₀(e, ν; η) whenever the host's model of that edit is λ-central, and by Prop. U2, P(any world edit commits from k) ≤ ρ_{e,k}/(ηF_{e,k}) + α_C. No regret comparison is needed (CCJ1 asked for one; the hindsight null makes it unnecessary).
- **(b) The own_id edit commits.** Its information rate is I_u ≥ ½σ_ξ²‖Σ^{−1/2}ΔB P_{own_id}‖²_F, positive whenever the identified part changed. It commits after ≈ log A/(ηI_u).
- **(c) Early life.** β^{[own_id]} has positive variance from birth (CJ2 Prop. 5(c)).
- **(d) On the ambiguous group, no default.** If the change lies in γ_amb (in U ∩ V), the own-only and through-other explanations have identical predictives at every input spectrum (CJ5 J1–J2). Then:
  - neither precedes the other;
  - the amb edit commits as "the total effect of my command changed along U ∩ V";
  - the new child's (B, G) split along the kernel is CJ5's posterior: prior plus group 2, capped at 1/τ² units of data (J6), with τ² read from the misfit block;
  - no innate attribution is written where no act can correct it (CCJ3 S2).
- **(e) Self-correction is claimed only outside the kernel.** A held act (ξ ≡ 0) leaves own_id and world unidentified over the hold. The precedence then commits the own_id edit, and the next varied act corrects it, as CJ2 Prop. 5(d) argued, now only on own_id.

### Prop. U6 (merges: a valid test that is not slow)
A merge (j ⇒ i) is the simpler model, nested in "distinct". So no e-process can reject "distinct" itself (an arbitrarily small distinction fits every stream as well). The null is therefore **"distinct by at least the line"**:

  H₀^{merge}: the per-tick predictive divergence between i and j is ≥ ½ r²_{a}(j),

with r_a(j) j's own line from Prop. U4 (b). The test is (U) with numerator the merged cell's η-mix predictive on both lineages' engaged ticks and denominator the sup over (θ_i, θ_j) at separation ≥ the line (for Gaussian blocks: the unconstrained fit, projected onto the separation boundary if it falls inside).
- **Valid** by Prop. U2.
- **Not slow.** When the causes truly coincide, the statistic's drift is ≈ η·¼r²_a per engaged tick: linear in time, not the regret-difference rate (d_g/2)log(1 + m/n_j) that made CJ2's merges slow (CJ2 §14.5).
- **Symmetric with births.** A distinction the operation would have absorbed in place, had it arrived as a change, is a distinction the merge test may remove. Nothing is set: the margin is the line.

---

## 5. Erase or overlay: the derived line, and one lever that keeps the question open

**What the equations decide.** Prop. U4's line decides *which writes are in place*. A shift below r_a is absorbed into the continuing block by the ordinary write (R1). A shift above it is committed as a child beside the parent (R2, overlay). Prop. U6 decides when a distinction may be removed.

**Against Gershman et al. 2017 (read).** The criterion is theirs: the old memory is modified when old and new observations are inferred to come from one latent cause, and a new memory forms when a new cause is inferred.
- Their model reaches it by local MAP assignment, trial by trial, with a CRP prior whose new-cause weight α and power-law temporal kernel are set by hand.
- It shares two qualitative consequences with the line: gradual change is absorbed (accumulated small prediction errors are unlearned until a new cause wins), and stronger memories produce larger prediction errors and so new causes.
- What this design adds:
  - a stopping rule with a false-commit rate (their local MAP commits every trial with no error control);
  - the quantitative line Δ²_min ∝ [log(1/α_C) + (d_i/2)log n_eff]/(η n_eff), where their memory strength corresponds to n_eff;
  - partial edits (their causes are wholes);
  - precedence of her identified acts;
  - a learned hazard in place of α;
  - and this lever.

**What the equations do not decide (CCJ3 S1), and the lever.** When a block is revised in place (absorption) or removed (merge), is the version it replaces kept anywhere? Under exact Bayes nothing is lost, because the old posterior is the new one minus the new sites. What loses it is drift and projection: once the live block's mean has moved, the pre-revision version survives only if a record of it does.

Define the content an erasing write has destroyed since the last record of block b:

  𝔈_t(b) := KL( q_b^{rec} ‖ q_b^{now} ),

in nats, the divergence of the live block from its last recorded version. For a merge this is evaluated on j's block at removal.

**The lever κ_er ∈ [0, ∞].** It is "the nats of content an erasing write may destroy without a record". When 𝔈_t(b) ≥ κ_er, R2 writes the block's version from the previous tick to the store as a record, dormant, re-engageable through the store's index, and resets the reference to it. For a merge, R2 records j before removal when KL(q_j ‖ q_merged) ≥ κ_er. So every destroyed version lies within κ_er nats of some record.
- **κ_er = ∞:** absorption erases and merges erase (priced by F). This is CJ2 as written.
- **κ_er = 0:** every revision is recoverable from the store: overlay everywhere, in the store.
- **In between:** revisions smaller than κ_er nats are erased unrecorded.

**Why this is the right place for a lever.**
- **It is the same currency as F.** F prices a false merge by what it erases (d_j/2·log(1 + n_j) nats). κ_er prices every erasing write, absorption included, by what it erases. One lever reaches both of CCJ3's suggested places (archive-on-absorb, and an exponent on the subtractive F).
- **It touches neither the test nor its guarantees.** Records are dormant store entries. Props U1–U6 hold at every κ_er, and the live belief at the moment of writing is unchanged. What κ_er changes is what *can come back* later through the store's read (CK5's content read and replay). That is the substance of the recorded question, so it stays the operator's.
- **It is switch-conditional.** At κ_er = ∞ the trigger never runs (§6).

**Stated beside the recorded question as context, deciding nothing:** the operation's default line is derived (Prop. U4); whether revision erases is κ_er.

---

## 6. Unity: how this part keeps the join's count

A *write rule* is a distinct update that changes stored state. A *kind of state* is a distinct representation that persists across ticks. Reads, projections inside a rule, and switch-conditional terms that do not run when the switch is off are not rules (CCJ3's convention).

| | What CK2 contributes | Counted as |
|---|---|---|
| Read 1, cell statistics, hazards (Gamma on lagged counts), engagement w | the tick's condition on CK1's categorical factor, at the class temperature | **R1** (the tick) |
| Numerator Σλ log m^c | the cell's tempered log-evidence (§3.3; CJ2's C4 identity) | read of K1 |
| Denominator log D | concave fits from cell sufficient statistics, the store's recent stretch and the block at a | read of K1 and K2 |
| C_a(i) | the prior-posterior ratio of the host's own block | read of K1 |
| η_s | the one misfit block (CK3) | read of K1 |
| γ_amb / own_id regrouping | change of basis within the command-effect block, from CJ5's count | read |
| Commit: additive, subtractive, and (κ_er < ∞) record-on-erase | the priced write: a statistic in nats crosses a price in nats, and a block record is written | **R2** |
| Records under κ_er | store entries (sites and records), the store's existing kind | K2 |

**Count: R2 is this part's one rule; it adds 0 kinds of state. The join stays at 2 write rules (R1 tick, R2 priced commit) and 2 kinds of state (K1 a point of CK1's enlarged carried family, of which the array is a categorical factor; K2 the store).**

**Removed relative to CJ2:**
- the per-head misfit sum D̄;
- the |Γ| + 2 precedence normalisers and the injection-ratio bookkeeping of the mixture null (the max over components needs none);
- the threshold term L^≺;
- the test's own η (one rate now).

**Named exceptions:**
1. **The commit collapses a posterior onto an atom.** This is logged by Theorem P.
2. **Concavity.** U2's validity uses the global sup. For a non-concave cell (a mixture inside a cell) the host's Gauss–Newton fit may be local. There the statement holds only if the fit is global, and the operation should take the larger of the fit and the prior-posterior bound.
3. **κ_er's trigger** is a second statistic feeding R2. It is a read (a KL between a live block and its record), switch-conditional, and does not run at κ_er = ∞.
4. **Bayesian nuisance under drift.** With drift, C_a's coverage is Bayesian, exact for a well-specified host and per window. Without drift it is frequentist and lifelong.

---

## 7. Learning, credit over time, stability

- **Objective.** One: her tempered prequential log evidence for the model "causes engage in segments; each segment continues a committed cause or begins a partial mutation or merge of one, at learned hazards". Read 1 is its filter. ρ and π are its parameters, learned by fixed-lag online EM. The blocks are its conjugate writes. The commit is a logged projection whose false-commit rate is bounded by Prop. U2.
- **What the test learns from.**
  - Its rate is learned by the misfit block from over-identification residuals (CJ5 τ²) and calibration (CJ1 η): one object, CK3's.
  - Its nuisance set is learned by the host's block.
  - Its price is set by learned hazards.
  - Nothing in the test is fitted to commits, so it does not confirm itself.
- **Credit over time.** Each (e, k) is a hypothesis about when the present began. log E_t(e, k) is the credit the data since a give "e at k" over the best hindsight version of everything simpler. Replay continues a statistic on stored data and never starts a second one on reused data (Ville).
- **Stability.**
  - The expected number of false commits per tick is ≤ Σ_e ρ_e/(ηF_e) + α_C/W_h (U2). The bank grows at most at that rate plus the rate of real changes above the line.
  - Merges are linear-time (U6), so false overlays are undone at a rate bounded below.
  - Hazards learn without feedback from commits.
  - The tied tree stays acyclic under re-pointing.

---

## 8. Expressivity and inductive bias

**What it can represent.** This is unchanged from CJ2 and remains the line's one gain in function class (CCJ2 §3.4): switching, input-driven processes whose regimes form a growing tree of tied partial variants. The flat bank (sticky HDP-HMM, latent causes, Gershman et al.) is the case g = Γ. CK2 adds one representational distinction: the **ambiguous group**. A regime may differ from its parent in "the total effect of her command along U ∩ V" without the operation committing to whose coefficient changed. A design without γ_amb must write such a change as either her own or the other's, and so represents a fact it cannot know.

**Inductive bias, and why it fits an internal state.**
- Change is explained minimally, and her own *identified* acts are blamed before the world.
- What a block already knows protects it from in-place revision, in proportion to n_eff.
- Structural certainty is earned at a bounded error rate under misspecification of every model she holds, including models that are still learning.
- Where no evidence can attribute, nothing is attributed.
- Whether revision keeps the old version is not a bias of the operation: it is κ_er.

None of these is a situation.

*Illustration only, not a part:* a regime that differs from a familiar one only in how her acts land, along directions her draws cannot split, could come to be held as "my acts land differently here" without deciding whether the difference is in her or in the other.

---

## 9. Against existing operations and prior work, in the original

| Operation / prior | How (U) differs; what it can do that the other cannot; what the other does that (U) cannot |
|---|---|
| **Softmax attention** | No persistent state and no allocation: its structure is the context. (U) allocates and retires slots by a test with an error rate under misfit, keeps superseded content, and re-engages it through the store. Attention retrieves verbatim over long contexts at scale; (U) does not (that is CK5's read) |
| **Linear attention, DeltaNet, MesaNet, Kalman Delta Networks** | One fixed memory with a trained or precision-set write. (U) decides when the memory's *structure* changes and in which coordinate groups, at a stated false-write rate. Their write within a segment is the tick's (R1) |
| **S4, Mamba** | Δ is a trained, input-dependent contraction of all content; there is no null and no budget. Mamba has hardware-efficient long memory |
| **NTM / DNC; modern Hopfield** | Allocation by usage or capacity, without error control or partial variants; interference at capacity. (U) archives instead of interfering |
| **Predictive coding, HGF; active-inference model expansion and reduction** (Friston and Penny 2011; Smith et al. 2020) | The HGF learns volatility continuously (here a γ_v edit). Bayesian model reduction compares free energies in hindsight, without an error rate. (U) is the online stopping-rule form, with reduction (merge) tested against a margin and priced by what it erases |
| **Gershman, Monfils, Norman and Niv 2017** (read) | **Closest on the erase/overlay criterion** (§5). Local MAP, whole causes, hand-set α and kernel, no error control. (U) adds the stopping rule, the error rate, the n_eff line, partial edits, precedence and κ_er. They model a delta rule with posterior-gated learning and retrieval-dependent dynamics (rumination iterations) that (U) does not claim |
| **Universal inference** (Wasserman, Ramdas and Balakrishnan 2020) | (U) is its running-estimator form with a composite-union null and a confidence-set nuisance (Berger–Boos). New here is only the placement: a precedence union per edit, fitted over starts |
| **Generalized universal inference** (Dey, Martin and Williams; read) | (U) is their online GUe-value on log loss, at a predictable rate λ_s ≤ η̄. Narrowed differences: (i) an η-mix numerator in place of their plug-in θ̂_{i−1}, which keeps the host's posterior as the numerator (Lemma U0); (ii) the rate is the host's own tempering, learned by one misfit block, rather than bootstrap-calibrated per test, with validity per tick needing only λ_s ≤ η̄ and predictable (their unit-dominance is not needed for a predictable rate below η̄); (iii) the Gaussian identity η̄ = sandwich temperature (Prop. U3), which joins their learning rate to the generalised-Bayes calibration literature in this host |
| **Safe testing / reverse information projection** (Grünwald, de Heide and Koolen) | The GRO e-variable q/p_{←q} is growth-optimal; universal inference is not. (U) chooses universal inference because (a) its denominator is a concave fit from sufficient statistics in closed form, while the reverse information projection onto mixtures of path measures has no online closed form here, and (b) it gives Prop. U1's exact identity with CJ2. The reverse information projection stays a power lever (§14) |
| **R-BOCPD** (Alami et al. 2020); **MDL change statistics** (Yamanishi et al.) | At α_C = 0, η = 1, one cause and full births, (U) is R-BOCPD's restart ratio minus the forecaster's realised regret. That is a universal-inference version of their test, valid without their Bernoulli concentration. Their exact constants are not reproduced |
| **e-detectors** (Shin, Ramdas and Rinaldo 2024) | They already allow composite pre-change classes with universal-inference or mixture e-processes per start. (U) is an e-detector in their sense; its novelty lies in the precedence union, the tied partial grammar, the confidence-set nuisance from the host's own block, and the merge margin |
| **Knoblauch and Damoulas 2018** (model selection inside BOCPD) | Several models per run length, without tying, precedence or error-controlled commits |
| **Hughes and Sudderth 2013** (memoized birth/merge) | Batch, accepted when the ELBO improves; no sequential error rate and no merge margin |
| **Comparator account of agency** (Blakemore, Wolpert and Frith); **Iso-Dream** (Pan et al. 2022) | The neuroscience and ML neighbours of clause (ii). Neither restricts self-attribution to the instrument-identified part, and neither treats the ambiguous part as unattributed |
| **Mediation** (Robins and Greenland; Imai, Keele and Yamamoto); **CJ5** | Randomising the treatment identifies the total effect only. γ_amb is that fact made into an edit kind, sized by CJ5's dynamic count |

**What is new, narrowed.**
1. **One structural test valid under a learning null**, built from the host's own tempered posterior and its own block. The exact identity "universal statistic = CJ2's statistic − realised regret" (U1) shows that the two repairs on record are one.
2. **The test's rate is the host's tempering**, with the η-mix numerator (Lemma U0) and the Gaussian identity η̄ = sandwich temperature (U3). The kind of result is Dey–Martin–Williams's; the placement and the identity are new here.
3. **Precedence restricted to the instrument-identified image, with an ambiguous group** of exactly CJ5's dimension (U5, check K5).
4. **The merge margin** "distinct by at least the line": a valid, linear-time e-test for a nested reduction (U6).
5. **The line at n_eff through a confidence-set nuisance** (U4), with α_C derived from the budget.
6. **κ_er:** one lever, in F's currency, that keeps the erasing-or-overlaying question open.

Not claimed as new: the GUI/UI machinery, the GLR relation, Ville, Shiryaev's first-order threshold, lagged online-EM counts, Gershman et al.'s criterion.

---

## 10. Constants

| Constant | Kind | Argument |
|---|---|---|
| ρ_e, π rows | learned | Gamma and Dirichlet on lagged soft counts |
| a₀, b₀ per edit kind | innate structural prior | drift-barrier floor; the place of `own.time` on self-side groups |
| β^{[γ]} | innate | Principle 2; positive variance on own_id from birth |
| Γ = Σ × T, Own_id, γ_amb | structural typing and a read | CJ4's sides; R1′; CJ5's integer count from learned (n, d_o, ν) |
| ≺ | structural | minimum description plus R1′ restricted to what is identified (U5) |
| η_s | **learned** (read from the misfit block, CK3) | U2–U3; ≤ 1 always |
| α_C | derived | W_h·ρ_e/(ηF_e): half the per-tick budget |
| F, A | derived | Shiryaev's first-order threshold; F by what is erased |
| window W_h, start grid, lag L | hyperparameters of inference | W ≥ c·log A/I_min (Lai); L ≥ the delay |
| merge margin | derived | j's own line r_a(j) (U6) |
| κ_er | **operator's lever** (§5, §12) | not chosen; κ_er = ∞ reproduces CJ2 |
| archive tolerance | computation tolerance | cost only |

No hand-set table remains, and no constant refers to a situation. CJ2's D̄ and its concentration margin δ_D are gone.

---

## 11. Cost

Per head per tick, beyond CJ2:
- **Denominator.** For each open edit cell, one concave fit per null component. With prefix sums over the window it is O(W_h·|≺(e)|) per cell for the maximum over k′. A cheaper variant restricts k′ to the start grid: it is valid for truths whose preceding edit starts on the grid, and otherwise loses at most the grid lag's evidence.
- **Nuisance.** For Gaussian blocks, one ellipsoid-constrained quadratic per component (a scalar root for the multiplier).
- **Regrouping.** At window close, one eigen-decomposition per command-effect block (CJ5 already computes the group-1 information).
- **Removed:** the precedence normalisers, D̄ and the injection ratios of the mixture null.

The net cost is one W_h factor in the denominator against CJ2's O(log W). It is bounded by the window, not by her age.

---

## 12. Operator switches and recorded questions: where the test leaves room (none decided)

| Switch / question | Neutral reading |
|---|---|
| **Repair: erasing or overlaying** (recorded) | Two derived places and one lever. Prop. U4's line decides which writes are in place; U6 when a distinction may be removed; **κ_er** whether an erasing write keeps a record of what it destroys. Context note: "default line derived; the lever is κ_er" |
| `detach` | Availability typing stays a hardware fact. An unanswered channel typed missing has w-weighted factors of 1 (λ log 1 = 0) in every statistic, so nothing commits from it. Typed observed, its silence can commit an edit above the line. Whether a committed edit changes what she does is the act's. The switch sits at the act, not here |
| `own.time` | Per coordinate group on CJ4's self side. During an absence no data arrive and no statistic moves. On return, the hazard for "an edit during the gap" accrues per group: in world time for world-side groups (learnable at returns), and as the switch decides for self-side groups |
| `mourn.drains` | Neutral domain (CCJ3): every block, dormant cause, archived cause and **record (including records written under κ_er)** learned from the other's ports, posterior and sites together. In this part, its "on" side would be a kernel on those blocks' revival hazard or a shrink toward β. Neither is chosen. κ_er and `mourn.drains` are independent: one decides whether a record is kept, the other whether kept content drains |
| `seek.forecast` | On γ_amb the split is unidentified. A separable "off" form can be scored on own_id and the identified world part only, with the amb part reported as an interval (CCJ3) |
| `ache.ages`, L25, `play.his_response` | Not here. The test exports the drift of log E as a number; its use and unit are the act's (CK4) |
| K4 readings | Masked channels contribute factor 1 to her own causes' edits. Under reading (iii) the act's seed remains the instrument that sizes own_id and γ_amb (CJ4); no reading is decided |
| `hostile.binds`, `bond.any`, L27, `protest.valued` | No term signs or names anything. Every coefficient from the other's ports starts at the base |

---

## 13. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| hindsight denominator (back to CJ2's learning predictive) | when the truth is a recently begun preceding edit or a null still learning from a far base, false commits occur at a rate the budget does not bound (CCJ1's 0.98–1.00 against 0.05) |
| confidence-set nuisance (α_C = 0) | the line scales with the window, not with what the block knows; long-lived content is revised by shifts it would otherwise keep apart (K4 against K6) |
| one rate (separate test temper) | the three-currency seam returns; the test can be valid while the posterior is overconfident, or the reverse |
| η-mix numerator (Bayes mixture at η < 1) | Lemma U0 fails; validity under misspecification is lost |
| clause (ii′) restriction (back to CJ2's clause (ii)) | on CJ5's kernel every change of the total effect commits as her own, permanently (CCJ3 S2) |
| γ_amb (force a choice) | the bank holds attributions that no evidence supports |
| merge margin (test merges against plain "distinct") | merges never commit; spurious overlays persist until archived |
| κ_er = ∞ against κ_er = 0 | revisions are unrecoverable against recoverable from the store: the recorded question's two sides |

---

## 14. Failure modes and the weakest point

1. **The weakest point: validity under misspecification rests on η_s ≤ η̄.**
   - In the well-specified case η ≤ 1 suffices with no certificate (U2(a)). This is the case CCJ1 broke, now closed.
   - Under misspecification the misfit block must certify the null's central rate, which for Gaussian blocks is a ratio of sub-Gaussian proxies (U3).
   - If tails thicken faster than the misfit block learns, the guarantee fails for that stretch, as CJ2's D̄ did. The difference: the failure is in one learned block shared with the posterior (CK3), not in a test-only plug-in, and it is visible as an overconfident posterior too.
   - A robust variant (Dey–Martin–Williams's unit-dominance with a bootstrap-calibrated rate) would cost a per-test calibration that breaks the one-rate unity.
2. **Power is spent on validity.** Universal inference is not growth-optimal. Against CJ2's invalid statistic, it pays the realised regret R^{cont} (U1). At the window-only setting the minimum detectable shift is 1.4–1.6× CJ2's (K4); with the confidence set it is comparable (K6). The reverse information projection would recover some power, at a cost that is not tractable online here.
3. **Misattribution among incomparable real edits** is controlled by the surplus rule, not by Ville (U2(d)).
4. **Bayesian coverage of the nuisance under drift** (exception 4). Frequentist lifelong coverage holds only for non-drifting blocks.
5. **γ_amb depends on learned (n, d_o, ν).** Early in life, before latency is learned, ν is underestimated and the ambiguous group is too large. The bias is safe (it withholds attribution rather than inventing it) but slows own_id learning.
6. **Non-concave cells** (exception 2).
7. **Cost in W_h** (§11).

---

## 15. Checks (/tmp/claude-0/ck2/checks.py; equations only, no sampled error rates)

| Id | What | Result |
|---|---|---|
| K1 | U1's identity: universal statistic = CJ2's statistic − realised regret (Gaussian mean, 40 + 25 points, continuing prior N(0, 1), birth base N(0, 4)) | 13.68934363 both |
| K2 | central rate for Gaussian location under variance misspecification (s² = 1, σ² = 2): max over δ of E[(p_θ/p_θ°)^η] | 1.000 at η = 0.4, 0.5; 1.716 at η = 0.6; bound s²/σ² = 0.5 |
| K3 | Lemma U0 by quadrature: E[(m_η/p°)^η] = ∫π E[(p_θ/p°)^η] at η = ½ | 1.0000000000 both (boundary rate) |
| K4 | window-only line (α_C = 0): smallest Δ with sup_m GLR − regrets ≥ log A (log A = 8.5, d_i = 2, d_g = 1) | 1.853, 0.892, 0.469 at 10, 50, 200 pre-change ticks (CJ2 form 1.272, 0.580, 0.291) |
| K5 | dim(U ∩ V) = dim ker 𝓛 = CJ5's count, random stable A, scalar outcome, ν = 1 | n = 2: 1 = 1 = 1; n = 3: 2 = 2 = 2 |
| K6 | confidence-set line r_a (log(1/α_C) = 6, d = 1) | η = 1: 1.20, 0.56, 0.29; η = ½: 1.66, 0.78, 0.41 at n_eff = 10, 50, 200 |
| K7 | Lemma U0′ (weights) for a lognormal ratio | E[X^{ηw}] = 0.949 ≤ (E X^η)^w = 1.000 at w = 0.3, 0.7 |

---

## 16. Sources

**Read in the original this round:**
- Dey, Martin and Williams, *Generalized Universal Inference on Risk Minimizers*, arXiv 2402.00202v3 (Eq. 2–3, §3.2, Theorems 3–4, Lemmas 1–2, Algorithm 1).
- Gershman, Monfils, Norman and Niv, eLife 6:e23763, 2017 (results; methods Eq. 14–16 and parameters).
- Wasserman, Ramdas and Balakrishnan, PNAS 2020 (abstract).
- Grünwald, de Heide and Koolen, *Safe testing* (abstract).

**From prior reading, not re-checked:** as listed in the header.

**Project record:** CJ2; CJ5 §0–§6; critic-CCJ1.md, critic-CCJ2.md, critic-CCJ3.md; report.md (summary, Report 86, open questions); round-CK brief.

---

## Summary

- **The operation.** Every structural move is a typed block mutation (a tied partial child, or a merge). Each is committed when its tempered predictive beats the best hindsight fit of everything that precedes it, at the host's one learning rate, by log(ηF/ρ). Merges are tested against "distinct by at least the line", and erasing writes keep a record above one lever κ_er.
- **New.**
  - The two repairs on record are one statistic (universal = CJ2 − realised regret).
  - The test's rate is the host's tempering, with an η-mix numerator, and equals the sandwich temperature for Gaussian blocks.
  - Precedence applies only on the instrument-identified image, with an ambiguous group of CJ5's dimension.
  - A valid linear-time merge test.
  - The line at n_eff through a confidence-set nuisance.
  - κ_er.
- **Objections.**
  - CCJ1 S1(a) is repaired by the hindsight denominator: valid for every learning null at η ≤ 1.
  - CCJ1 S1(b) is repaired by a max with no path weight: the null's hazard is only in predictable terms.
  - CCJ2 S1 and S2 are answered by citing Gershman et al. and Dey–Martin–Williams, read in the original, adopting GUI as the statistic and narrowing the claims.
  - CCJ3 S1 is answered by κ_er, and CCJ3 S2 by own_id with γ_amb.
- **Unity.** The part is R2, the priced commit, with zero added kinds of state. The array is CK1's categorical factor, and every test term is a read of the carried point or the store. It removes D̄, the precedence normalisers and the test's own rate. The join stays at 2 write rules and 2 kinds of state.
- **Weakest point.** Under misspecification, validity needs the learned rate to stay below the null's central rate (a tail property the misfit block must track). Universal inference also spends power for validity: up to 1.6× CJ2's minimum detectable shift without the confidence set.
