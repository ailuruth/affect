# CZ5: Marks under the actual step. With the reader-keyed site rule (RK) in place of exclusion, a need leaves no mark at all on any memory read at zero deficit, because no pair exists there to differ. Marks live only where IS-9 lets them: in class-1 beliefs and in memories that a need alone opens. There the log-ratio is exactly fixed by a shared step once both copies are linearised at one centre, the need-free copy's. When the actual step keeps each copy's own centre, the defect is multiplicative in the mark, so a zero mark stays zero. One closed-form envelope covers marks of either sign. The collapse becomes a bound with zero in and zero out. The life ledger stays finite under RK, because responses are priced at the act, where the act has full support.

Designer CZ5, round CZ (a deepening round; full pace), 2026-12-14. Slot (00-brief.md, CZ5 row; deepens CY3): *marks under the actual step. CY3's three ledgers with RK in place of exclusion. The isometry under linearisation at her own centre, or an honest bound where it fails. Where the per-tick zero, the flat life ledger and the mark each sit relative to IS-9. Credit CX6's envelope rule.*

**Read (binding).**
- Round CZ's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles).
- problem-internal-state-v2.md (the IS-9 constraints carried); constraints.md §§1–3 with the 2026-12-01 annotations (K2's divergence-type bound, K3's single-step shadow, K9, K13).
- report.md: the summary after round CY, Report 101, the open-questions list.
- Round CY: CY3 (my parent) in full; CY2 §§0–5 in full (RK, DISSOLVE, RESP, NEST, ANY, POS♭, Z♭, COMMIT, EST); CY1 where the critics cite it. critic-CCY1.md §§0, 3, 7–9; critic-CCY2.md §§1, 4, 8–9; critic-CCY3.md §§1, 4, 8–10, 14.
- Round CX: CX6's access rule (ACC^𝔈), its envelope 𝔈 and its conformal leak bound (§2.1 and the ledger rows that cite them).

**Independence.** I read no other round-CZ design.

**Primary sources checked by web search this session** (records or abstracts only; nothing downloaded):
- Á. F. García-Fernández, L. Svensson, M. Morelande and S. Särkkä, *Posterior linearization filter: principles and implementation using sigma points*, IEEE Trans. Signal Processing 63(20):5561–5573, 2015 (DOI 10.1109/TSP.2015.2454485), with its 2014 FUSION precursor *Iterated statistical linear regression for Bayesian updates*. The search found the record and summary.
- E. E. Leamer, *Sets of posterior means with bounded variance priors*, Econometrica 50(3):725–736, 1982. The record describes the matrix-weighted average (H + V⁻¹)⁻¹Hb and the ellipsoids that contain it. The search did not find the 1976 Chamberlain–Leamer paper on matrix-weighted averages, so it is cited from prior reading.

Everything else is cited from prior reading or from the round-CY designs and critics (§16).

**No validation was run.** Eight short equation checks are in /tmp/claude-0/cz5/checks.py, with output in checks.out (§15). Each evaluates an identity or an inequality on random numbers. None models her, another party or a situation.

"Exact" below means exact for the operation as written, per realised path, relative to its declared families. It never means exact against the world.

---

## 0. The operation in one paragraph

Her state is the join's X_t = (q_t, 𝒮_t): one point of the carried conditional-Gaussian family and the store. Two rules change it, the tick and the commit. This design changes nothing in what either rule writes. It changes three things in how the tick is read and stepped:

1. **RK replaces RT(f).** Every block takes its sites by CY2's reader-keyed rule. Outside the block's label every gate is held at 1. Inside the label the gate thins, on the tape's uniform. A taken site counts at weight 1. CY3's exclusion clause RT(f) is withdrawn.
2. **One shared centre.** Every site that two carried copies of the same quantity both take is linearised once, at the need-free copy's centre. Both copies receive that one Gaussian factor. This is a choice of argument inside the existing conditioning step (ℛ♯'s R1), not a new update.
3. **The three ledgers are restated for the actual step.** That covers the increment, the record ledger and the mark, together with the linearisation, the collapse, signed marks and RK's responses. Each is stated against IS-9.

**The one-line forms.**

  site rule (CY2's RK, adopted): r^b_s = 𝟙[T(s) ⊆ R(b)]·𝟙[U_s ≤ G_s(μ^{⟨R(b)⟩}_{t_s})], taken at weight 1;   (RK)
  increment (CY3, kept): ι_t = Σ_routes[⟨η_t, T_t(y_t)⟩ − A_t(η_t)], with Möbius dividends λ_{L,t} = 0 whenever any j ∈ L is closed;   (INC)
  record ledger: L_T = Σ_{t≤T} ι_t = log dP•/dP⁰ over her emitted draws given the seed;  KL = E•[Λ_T(1)];   (REC)
  mark (a carried or virtual pair): φ_b = log q•_b − log q^∅_b = −½θᵀΔP_bθ + θᵀΔu_b + const;   (MARK)
  shared centre: c_s := centre of the need-free copy; both copies take ℓ̂_{c_s};   (C-LIN)
  tilt identity: g(m_t) = P^∅K_t⁻¹g(m^∅), where g(θ) := ∇φ(θ) = Δu − ΔPθ, K_t := P^∅ + tΔP, m_t := mean of q_t ∝ q^∅e^{tφ};   (TID)
  envelope (any sign): D_α(q•‖q^∅) ≤ (α/2)·[L_b²/(λ_min(P^∅)(1 − ᾱw₋)³) + ½(Σ_{w_i≥0}w_i² + Σ_{w_i<0}w_i²/(1 + ᾱw_i)²)],   (BLE±)
   with W := (P^∅)^{−½}ΔP(P^∅)^{−½}, eigenvalues w_i, w₋ := max(0, −min_i w_i), ᾱ := max(α, 1), valid when ᾱw₋ < 1, and L_b := sup_{θ∈𝒳_b}‖ΔPθ − Δu‖;
  collapse: KL(Πq•‖Πq^∅) ≤ ½s₁²V + (d/4)·x²/(1 − x),  x := s₄√V + s₁²V < 1,  V := sup_{t∈[0,1]}Var_{q_t}(φ).   (PROJ)

Here T, A, η, μ and the monomial grammar are CX2's and CW6's. R(b) is the label (the intersection of the gate supports of b's readers). 𝒳_b is the block's declared bounded parameter box (B1c). s₁ and s₄ are second- and fourth-moment spreads along the tilt curve in whitened coordinates (§6).

---

## 1. Objection ledger: every objection the three CY critics raised against CY3

### 1.1 Serious

| Objection | Disposition | Where |
|---|---|---|
| **CCY1 S1.** PM(a) is an isometry only when both copies receive the same likelihood factor. The join conditions "at each component's centre", so for a non-linear-Gaussian site the two copies receive different Gaussian factors, and φ′ ≠ φ + const | **Repaired both ways the critic offered, with the choice argued.** (i) **Shared centre (C-LIN), the reference.** Every site a carried pair both take is linearised once, at the need-free copy's centre, so both receive one factor and PM(a) is exact for the projected step (Prop. ISO-L). The need-free copy is stepped exactly as before; only the gated copy is conditioned off its own centre. That accuracy cost falls on a copy read only while needs are open, and it is bounded by the mark (Prop. ISO-L(c)). It also halves the Jacobians per shared site. (ii) **Own centres, the honest bound.** If the step keeps each copy's own centre, the per-site change of (ΔP, Δu) is at most κ_s·‖m• − m^∅‖ ≤ κ_s·L_b/λ_min(P•). That is multiplicative in the mark: a zero mark stays exactly zero, and the lifetime growth is a product (Prop. DLIN) | §4 |
| **CCY1 S2; CCY2 S1; CCY3 S1.** RT(f) is the c = 0 vertex of CY2's DISSOLVE. It starves every block read at zero deficit of gated evidence, and an all-gated block of that kind gets no content | **Repaired: RK replaces RT(f).** RT(f) is withdrawn. Under RK, a block with R(b) = ∅ has one record, the same in her life and in the never-needy life given the world record and her uniforms. So its mark is identically zero, not merely bounded (Prop. M0). Content is the full untainted record; nothing starves. The mark machinery now applies only to class-1 beliefs and to blocks with R(b) ≠ ∅. There the records are nested (CY2's NEST), so each labelled block carries two signed marks, against the never-needy copy and against the gates-at-1 sister (Prop. SAND) | §3 |
| **CCY2 S2.** The envelope rule is not propose–test–release. Dwork and Lei's test is itself private, while CY3's test is deterministic with no neighbouring structure. The guarantee is CX6's conformal coverage inside 𝔈 plus occlusion outside, and inside 𝔈 its validity needs a declared physical bound | **Accepted and credited.** Prop. PTR is withdrawn and restated as **CX6's envelope rule (ACC^𝔈)**: inside 𝔈, max(conformal, declared physical) with the miscoverage α_ε; outside 𝔈, occlusion. Propose–test–release is credited as an analogy of form only. "Validity is never declared" is withdrawn: inside 𝔈 validity rests on the condition leak ⫫ y given the descriptors (booked in A1) or on the declared physical bound. Nothing is claimed as extended. CCY3 m2's narrowing (⊥ only on her image span on the shared audio sensor) is adopted | §9 |

### 1.2 Minor

| Objection | Disposition |
|---|---|
| CCY1 m1: (BLE)'s m_t is not on the segment between the two means, and for α > 1 it leaves their hull | **Repaired by an identity, without needing the segment.** g(m_t) = P^∅K_t⁻¹g(m^∅) (TID; check E1, error 2·10⁻¹³). The gradient of the mark at any point of the tilt curve is a contraction of the gradient at the need-free copy's own mean, which lies in 𝒳_b. For ΔP ⪰ 0 this gives ‖g(m_t)‖²_{K_t⁻¹} ≤ ‖g(m^∅)‖²/λ_min(P^∅) for every t ≥ 0, so CY3's bound survives for every α. Off the PSD cone, (BLE±) carries the factor (1 − ᾱw₋)⁻³ (§5). Matrix-weighted means leaving the hull is the classical fact of Chamberlain and Leamer (1976) and Leamer (1982), credited |
| CCY1 m2: (BLE) needs ΔP ⪰ 0 | **Repaired by (BLE±),** which holds for any sign with the explicit finiteness condition ᾱw₋ < 1. For α ≥ 1, D_α is finite iff P^∅ + αΔP ≻ 0, i.e. αw₋ < 1 (check E3b, 1000/1000). KL is always finite, because w₋ < 1 whenever both copies are proper. The Gaussian case no longer needs Brascamp–Lieb: the variance of a quadratic under a Gaussian is closed form, which also halves CY3's trace term |
| CCY1 m3: Prop. F conditions on a need-dependent event | Restated as the third life (all routes off after t₀) against the never-needy life, which is what the strong data-processing argument proves (§7.4) |
| CCY2 m1: credits | Grabisch and Roubens (1999) interaction index; Hoeffding's decomposition and the functional ANOVA of a multilinear function; the Doob decomposition of the log-likelihood-ratio process. All credited in §11 |
| CCY2 m2: "never rises under shared evidence" holds only between kernels, since a forgetting injection lowers λ_min(P^∅) | Adopted. Monotonicity is stated on evidence steps (Prop. ENV(c); check E4: 0 rises in 38 977 steps). After a common kernel the envelope is recomputed, and the exact divergence obeys data processing |
| CCY2 m3: 2^{|O_t|} normalisers per draw | Leave-one-out shares use |O_t| + 1 normalisers. Shapley shares are a read reported only where |O_t| ≤ 4. For Gaussian act tilts they use the multilinear extension's closed form (Owen's), one quadrature in one variable per need |
| CCY3 m1: "never read" is stricter than IS-9 while needs are open, and it leaves the ledger outside Principle 5 | **Typed by RK, not by a new clause.** Λ^L is a running sum of increments whose dividends carry label L. So it is a block of label L, and RK already says who may read it: a reader whose gate support contains L. In the reference the ledger stays an instrument of the testbed, a Clause NT field, because no ablation of a component rests on it. The labelled read is a row with its own ablation prediction (§14). No text, call or context is added |
| CCY3 m2: propose–test–release routes every novel voice to ⊥ for the whole window | Adopted: ⊥ applies to her image span on the shared audio sensor, per sensor and per physical subspace, at the rung the test selects (CY2's RT♭(a)). Other parties' concurrent signals outside that span stay observed |

---

## 2. Objects and shapes

| Object | Shape or space | Where it lives in the join |
|---|---|---|
| μ_t ∈ [0, 1)^K | gate vector (CW2's smooth gate) | read each tick |
| r^b_s ∈ {0, 1} | one response per (block, site) | a function of the seed, the site's identity and μ^{⟨R(b)⟩}, never stored (CY2's counter-based uniforms) |
| ι_t, λ_{L,t}, leave-one-out shares | 1, 2^{|O_t|} and |O_t| reals | reads; one normaliser per subset used |
| L_T, Λ_T(α), Λ^L_T, U_T | running sums | Clause NT fields of the index root |
| class-1 pair (q•_b, p^∅_b) | two carried copies, as now | the join already carries both |
| (ΔP_b, Δu_b) for a class-1 pair | d_b × d_b and d_b | a difference of carried natural parameters: a read |
| labelled block b (R(b) ≠ ∅): virtual copies q^0_b, q^1_b | the block's shape | reads, refitted from the store with regenerated uniforms (CY2's LAZY, COMMIT) |
| (ℓ^±_b, π^±_b) for a labelled block past the store's horizon | four scalars | fields of the existing block entry, raised only at taken (+) or thinned-out (−) sites |
| W_b spectrum, λ_min(P^∅_b) | d_b reals and 1 | reads |
| s₁, s₄, V at a collapse | three reals per merged set | reads |

Shapes check. (TID) maps ℝ^{d_b} → ℝ^{d_b}. (BLE±) is a scalar function of one eigen-decomposition of a d_b × d_b whitened matrix, plus one sup of a convex function over the box. That sup is attained at a vertex, or bounded by ‖ΔP‖_op·r_𝒳 + ‖Δu‖ with r_𝒳 the box's radius. For a block with R(b) = ∅ no pair exists, so it has no mark field.

---

## 3. RK in place of exclusion: where marks can live (Props M0, SAND)

### 3.1 Blocks read at zero deficit carry no mark (Prop. M0)

**Prop. M0.** Let R(b) = ∅. Hold the world record W and her seed fixed. Then b's record 𝓡_b(t) is the same in her life and in the never-needy life. So q•_b ≡ q^∅_b, φ_b ≡ 0, and every functional of b is need-free on every path.

*Derivation.* Under RK every gate outside R(b) is held at 1, so r^b_s = 𝟙[T(s) = ∅]·𝟙[U_s ≤ 1] = 𝟙[T(s) = ∅], with no μ. CY2's Prop. ANY then gives the claim for every measurable functional, by induction over the tick order. Exposure is world at the reference cell 𝔡 = 0 of the recorded reading. ∎

**What this replaces.** CY3's RT(f) reached φ_b ≡ 0 for these blocks by giving them only ungated sites. RK reaches it by giving them every untainted site at a constant weight. Both are counterfactually need-free per path, and CCY1 re-derived that these are the only two kinds of rule that are (DISSOLVE). RK takes all the information: CCY3's Z2 gives fractions 0.67, 0.50, 0.33, 0.10 and 0 under exclusion at gated shares ⅓, ½, ⅔, 0.9 and 1, against 1 throughout under RK. CY3's PM(a)–(e), (BLE) and (MARK″) are therefore not needed on any block with R(b) = ∅. CY3's (MARK″) propagation into such blocks is cut by taint typing, not by exclusion: a site whose datum reads a marked copy carries that copy's label, so T(s) ⊄ ∅.

### 3.2 Labelled blocks carry two signed marks (Prop. SAND)

Let R(b) ≠ ∅. Three records of b are defined on the same world record and uniforms:
- 𝓡^0_b: the never-needy life, where every site gated by a need in R(b) has response 0;
- 𝓡^μ_b: her life under RK;
- 𝓡^1_b: the gates-at-1 sister, with every gate held at 1, which is the record a label-∅ block over the same site types would take.

**Prop. SAND.**
- **(a) Nesting.** 𝓡^0_b ⊆ 𝓡^μ_b ⊆ 𝓡^1_b on every path. This is CY2's NEST at the two ends of the lattice, since G_s(0^{⟨R⟩}) ≤ G_s(μ^{⟨R⟩}) ≤ 1 with one shared U_s (check E7, 1000/1000).
- **(b) Two marks with signs.** With every site conditioned at a common centre (§4), the two log-ratios are exact sums of site factors:
  - φ⁺_b := log q^μ − log q^0 = Σ_{s ∈ 𝓡^μ∖𝓡^0} ℓ̂_s, with ΔP⁺ = Σ A_s ⪰ 0. This is what need *let in*.
  - φ⁻_b := log q^μ − log q^1 = −Σ_{s ∈ 𝓡^1∖𝓡^μ} ℓ̂_s, with ΔP⁻ = −Σ A_s ⪯ 0. This is what need *left out*.
- **(c) In expectation over the tape,** E_U[ΔP⁺] = Σ_s G_s(μ^{⟨R⟩})A_s, the tempered site (CY2's RESP(a)). The thinning noise around it is CCY2's K2 (sd 0.18 of the thinned mean in that configuration). The mark records which sites were taken, not only how many in expectation.
- **(d) Finiteness of the left-out mark.** Against the sister, W⁻ = −(P^1)^{−½}I_out(P^1)^{−½}, with I_out the information thinned out. Its eigenvalues lie in (−1, 0], and w₋ is the largest share of the sister's information that thinning removed in any direction. So KL(q^μ‖q^1) is finite always, and D_α(q^μ‖q^1) for α ≥ 1 is finite iff α·w₋ < 1. The share h of CCY2's K3 enters here as w₋.

*Derivation.* (a) by NEST. (b): with common centres, every site taken by both copies contributes the same factor to both, and those factors cancel in the ratio. A site in one record and not the other contributes its own factor, PSD in precision under Gauss–Newton or Fisher curvature. (c): linearity of E over U_s. (d): P^μ = P^1 − I_out ≻ 0 gives w > −1, and the Gaussian Rényi integral ∫p^α q^{1−α} converges iff αP^μ + (1 − α)P^1 = P^1 + αΔP⁻ ≻ 0. ∎

**What IS-9 asks of these marks: nothing.** b is read only through readers whose gate support contains R(b). At μ_k = 0 for any k ∈ R(b), every such reader outputs exactly 0. So φ^± never reaches the act while any need of the label is closed. They are instruments. They measure how far need's selection made a memory differ from the never-needy memory and from the shared one, which is the size of the brief's motivational salience inside a label.

### 3.3 Class-1 beliefs

For a class-1 belief the pair is (q•_b, p^∅_b): the join's actual belief and its need-free fast copy, both carried. The mark is CY3's, kept. It is admissible because q• reaches the act at μ_k = 0 only through gated forecasts Q_kμ_k = 0, and p^∅ has no mark (CX2 §5, accepted by CCX3). Inside the label, a class-1 belief may also be tempered by need, above or below 1 (CCY1 m2). So its ΔP is signed, and §5 covers both signs.

---

## 4. The actual step: linearisation (Props ISO-L, DLIN)

### 4.1 The step

ℛ♯ conditions each component on a non-conjugate site by a Gaussian factor built at a centre c:

  ℓ̂_c(θ) = −½θᵀA_cθ + θᵀa_c,  A_c = J_cᵀR_s⁻¹J_c,  a_c = J_cᵀR_s⁻¹(y_s − h_s(c) + J_cc),

the Gauss–Newton (or, in statistical-linear-regression form, the sigma-point) factor of the site y_s = h_s(θ) + ε_s. Before this round each copy used its own centre.

### 4.2 The shared centre (Prop. ISO-L)

> **(C-LIN).** A site taken by both members of a carried pair is conditioned in both at one centre: the component centre of the pair's need-free member (p^∅ for class 1; for a labelled block's virtual copies, the actual block's own centre along its trajectory, as refitted). A site taken by only one member is conditioned at that member's own centre.

**Prop. ISO-L.**
- **(a) Exact isometry of the projected step.** Under (C-LIN), a shared site adds the same (A_c, a_c) to both copies' natural parameters. So (ΔP, Δu) is unchanged, φ′ = φ + const, and the Hilbert-metric isometry of CY3's PM(a) holds exactly for the join's actual step, not only for linear-Gaussian sites (check E5: zero change by construction).
- **(b) The need-free copy is untouched.** p^∅ is conditioned at its own centre, as before. Its record and centres are need-free, so the shared centre is need-free too, and IS-9's class-1 argument is unchanged. The centre is read *from* p^∅ *into* q•, never the reverse. A rule that linearised p^∅ at q•'s centre would carry need into the need-free copy; it is excluded by construction.
- **(c) The price is paid by the gated copy, and bounded by the mark.** q• is conditioned off its own centre by ‖m• − m^∅‖ ≤ ‖g(m^∅)‖/λ_min(P•) ≤ L_b/λ_min(P•) (from (TID) at t = 1, since m• − m^∅ = (P•)⁻¹g(m^∅); check E5: 2000/2000). Its extra linearisation error per site is at most κ_s·‖m• − m^∅‖, with κ_s the site's linearisation modulus (§4.3). This error lies in the gated copy's approximation, which A1 already books (Louis's form on non-Gaussian sites), and it vanishes as the mark vanishes.
- **(d) Cost.** One Jacobian per shared site instead of two.

**Why the need-free centre and not the gated one.** Three reasons:
- IS-9: the need-free copy must stay a function of need-free quantities.
- Accuracy where it matters at rest: p^∅ is what the act reads at zero deficit.
- The comparison is then the actual step's own comparison: the mark is measured in the step that runs.

The closest prior work is García-Fernández, Svensson, Morelande and Särkkä's posterior linearisation (2015). It linearises by statistical linear regression with respect to a chosen density, the posterior, rather than the prior. (C-LIN) uses the same freedom, the choice of the density a site is linearised against, for a different purpose. They choose the density for one filter's accuracy. Here it is chosen so that two filters run under different tilts share every factor, which is what keeps their log-ratio exact.

### 4.3 Own centres: the honest bound (Prop. DLIN)

If the join keeps each copy's own centre, the isometry fails. Define the site's **linearisation modulus**

  κ_s := sup_{c≠c′∈𝒳_b} (‖A_c − A_{c′}‖ + ‖a_c − a_{c′}‖)/‖c − c′‖,

which is finite when J_s is Lipschitz on the box (check E5: a finite ratio, at most 39.8 on its test site). It is zero exactly for linear h_s. Then:

**Prop. DLIN.**
- **(a) Per shared site,** ‖Δ(ΔP)‖ + ‖Δ(Δu)‖ ≤ κ_s·‖m• − m^∅‖ ≤ κ_s·L_b/λ_min(P•). So the defect is **multiplicative in the mark**. Since L_b = sup_𝒳‖ΔPθ − Δu‖ ≤ r_𝒳‖ΔP‖ + ‖Δu‖, one shared site multiplies L_b by at most 1 + κ_s(1 + r_𝒳)/λ_min(P•).
- **(b) Zero stays zero.** If φ ≡ 0 before a shared site, the two centres coincide and the factors are equal. So no linearisation defect ever creates a mark. A pair that has never been split by a gated write has no mark, exactly, under either centre rule.
- **(c) Over a life,** between gated writes, L_{b,n} ≤ L_{b,0}·Π_{s≤n}(1 + κ_s(1 + r_𝒳)/λ_min(P•_s)). If shared information grows at least linearly, λ_min(P•_s) ≥ λ₀ + a·s, and κ_s ≤ κ, then L_{b,n} ≤ L_{b,0}·(1 + an/λ₀)^{κ(1+r_𝒳)/a}. Then (BLE±) falls like n^{2κ(1+r_𝒳)/a − 1}.
  - Under **mild nonlinearity**, 2κ(1 + r_𝒳) < a, the envelope still falls with shared evidence. a is the per-site information rate.
  - Otherwise it may grow polynomially. That is the honest failure, and it is reported as a read: the ratio 2κ(1 + r_𝒳)/a per block.

*Derivation.* (a): the mean-value theorem on c ↦ (A_c, a_c) and (TID) at t = 1. (b): (a) with ‖m• − m^∅‖ = 0. (c): a product of (a), with log(1 + x) ≤ x and Σ_{s≤n} 1/(λ₀ + as) ≤ (1/a)·log(1 + an/λ₀). ∎

**The choice.** (C-LIN) is the reference, because it makes the slot's isometry exact on the step that runs, at lower cost. DLIN is the bound for any part of the join that keeps own centres, for example a component whose need-free member is not carried. Either way, IS-9's zeros never rest on it: label-∅ blocks have no pair (M0), and class-1 marks reach the act only through gated forecasts.

---

## 5. The envelope for marks of either sign (Prop. ENV)

### 5.1 The tilt identity

Let q^∅ = N(m^∅, (P^∅)⁻¹) and φ(θ) = −½θᵀΔPθ + θᵀΔu. Then q_t ∝ q^∅e^{tφ} has precision K_t = P^∅ + tΔP and mean m_t = K_t⁻¹(P^∅m^∅ + tΔu) = m^∅ + tK_t⁻¹g(m^∅). Hence

  g(m_t) = Δu − ΔPm_t = (I − tΔPK_t⁻¹)g(m^∅) = P^∅K_t⁻¹g(m^∅).   (TID)

The exact variance of the quadratic φ under the Gaussian q_t, in whitened coordinates g̃ := (P^∅)^{−½}g(m^∅), is

  Var_{q_t}(φ) = g̃ᵀ(I + tW)⁻³g̃ + ½·tr[((I + tW)⁻¹W)²]   (VAR)

(check E2: against a numerical second derivative of the log-partition, relative error 3.5·10⁻⁵).

### 5.2 The envelope

**Prop. ENV.** Let m^∅ ∈ 𝒳_b and ᾱw₋ < 1.
- **(a) Bound.** D_α(q•‖q^∅) ≤ (BLE±).
- **(b) Finiteness.** For α ≥ 1, D_α < ∞ iff αw₋ < 1. KL is always finite.
- **(c) Monotone on evidence steps.** Under a shared evidence step P^∅ → P^∅ + A (A ⪰ 0), with (ΔP, Δu) fixed by Prop. ISO-L:
  - λ_min(P^∅) does not fall (Weyl);
  - each generalised eigenvalue w_i of (ΔP, P^∅) moves toward 0 without changing sign (Courant–Fischer on the Rayleigh quotient θᵀΔPθ/θᵀP^∅θ, with Sylvester's inertia);
  - L_b is unchanged.

  So the envelope does not rise (check E4: 0 rises in 38 977 steps, with signed and NSD ΔP). The exact divergence may still rise inside it, as K3's mean shift did, because the need-free mean can move to where the fixed log-ratio is steep.
- **(d) Kernels.** A common Markov kernel (forgetting injection, broadening, a branch-common reset) cannot raise the exact divergence (data processing per path). The envelope is recomputed after the kernel, since λ_min(P^∅) may fall (CCY2 m2).

*Derivation.* (a): g(t) = A(t) − tA(1) has g(0) = g(1) = 0 and g″ = Var_{q_t}(φ). Interpolation at the nodes 0 and 1 gives g(α) = ½α(α − 1)g″(ξ) for some ξ in the hull of {0, 1, α}, so D_α = (α/2)g″(ξ) ≤ (α/2)·sup_{t∈[0,ᾱ]}Var_{q_t}(φ). (For α < 1 the sup must run to t = 1, not to α. A first version of check E3 that ran it only to α found 11 violations, all at α = ½; with ᾱ there are 0.) In (VAR), (I + tW)⁻³ ⪯ max_i(1 + tw_i)⁻³·I, which on [0, ᾱ] is at most (1 − ᾱw₋)⁻³. Also ‖g̃‖² ≤ ‖g(m^∅)‖²/λ_min(P^∅) ≤ L_b²/λ_min(P^∅), because m^∅ ∈ 𝒳_b. The trace term is bounded termwise in the same way. (b): the Gaussian Rényi integral. (c): as stated. (d): data processing for f- and Rényi divergences. ∎ *Check E3:* 0 violations in 8 379 cases (α ∈ {½, 1, 2, 4}; PSD, NSD and signed ΔP); largest ratio of exact divergence to envelope 0.71.

**Against CY3's (BLE).** For ΔP ⪰ 0, (BLE±) is CY3's bound with the trace term halved, because the exact Gaussian variance replaces Brascamp–Lieb. It no longer needs the false segment claim, because (TID) carries the gradient from the need-free mean, which is in the box, to every point of the tilt curve. Brascamp–Lieb is kept only for non-Gaussian strongly log-concave blocks, as CY3 had it.

### 5.3 What "contract per path" means now

- The log-ratio is fixed by every shared step of the actual join (ISO-L).
- Every common kernel is non-expansive on the divergence (ENV(d)).
- A closed-form envelope, valid for either sign and raised only by gated writes, thinned-out sites or (under own centres) a mark-proportional defect, falls as shared information grows.

---

## 6. The collapse as a bound, not an A1 entry (Prop. PROJ)

The join's collapse (ℛ♯'s R4) merges branches and moment-matches each merged set to one Gaussian. It is applied to each copy of a pair separately. It has two parts:
- **Marginalising** the branch index within a merge set is a deterministic kernel on the joint law of (θ, z), so data processing holds for it.
- **Moment matching** Π is not a kernel, and it can raise a divergence: a small, distant component moves a mean far at small KL.

**Prop. PROJ.** Let q^∅ and q• = q^∅e^φ/Z be laws on (θ, z) whose branches are Gaussian, with φ quadratic per branch (the joint mark). Let q_t be the tilt curve, and V := sup_{t∈[0,1]}Var_{q_t}(φ), which is closed form branchwise by (VAR) and the law of total variance. In coordinates whitened by Πq^∅'s covariance, let:
- s₁² := sup_t λ_max(Cov_{q_t}(θ));
- s₄² := sup_t sup_{‖v‖=1} Var_{q_t}((vᵀ(θ − μ^∅))²), which is closed form per branch by Isserlis.

If x := s₄√V + s₁²V < 1, then

  KL(Πq•‖Πq^∅) ≤ ½s₁²V + (d/4)·x²/(1 − x).

- **Zero in, zero out.** V = 0 gives 0, so the collapse never creates a mark.
- **Linear in V near zero**, with constants that are reads of the two copies.

*Derivation.* d/dt E_{q_t}f = Cov_{q_t}(f, φ). Cauchy–Schwarz then gives ‖Δμ_w‖ ≤ s₁√V, and for every unit v, |vᵀ(Σ•_w − I)v| ≤ s₄√V + s₁²V = x. Then KL between the two Gaussians is ½‖Δμ_w‖² + ½Σ_i(e_i − log(1 + e_i)), with e_i the eigenvalues of Σ•_w − I, and e − log(1 + e) ≤ e²/(2(1 − |e|)) for |e| < 1. ∎ *Check E6:* 0 violations in 215 random two-branch pairs; largest ratio of KL to the bound 0.32.

So CY3's PM(e) leaves A1. What remains in A1 is the collapse's own approximation error against the uncollapsed law, which the join already books. The collapse's effect *on a mark* is this bound.

---

## 7. The record ledger under RK

### 7.1 Responses are priced at the act, where it has full support (Prop. FS)

RK draws each response from her tape: r^b_s = 𝟙[U_s ≤ G_s(μ^{⟨R(b)⟩})], with U_s = 𝔘(seed, id(s)). The seed is part of her innate program, the same in both lives ((W2)).

**Prop. FS.**
- **(a) Responses are not draws of the ledger.** Given the seed, r^b_s is a deterministic function of the record before t_s. The ledger is a log-ratio over her *emitted* draws (acts, drafts, onsets) given the record and the seed. So L_T, Λ_T and the KL identity of CY3's Prop. L hold unchanged in form.
- **(b) Every effect of a labelled block on what she emits passes through η.** A reader of b contributes G_ρ(μ_t)·f_ρ(x^b_t) to the act's natural parameter. That is a gate monomial with a path-dependent coefficient, and supp G_ρ ⊇ R(b). So it is charged in ι_t, and its Möbius dividend lies in the labels containing supp G_ρ, which are 0 whenever any member is closed (CY3's Prop. I(b), unchanged).
- **(c) Booking responses as draws would be infinite.** Against the never-needy life a taken gated site has probability G_s(0^{⟨R⟩}) = 0. Against the gates-at-1 sister a thinned-out site has probability 0. So any ledger that books responses as Bernoulli draws has infinite loss at the first one. CY2's RESP(f), "charge thinning as subsampling, which amplifies privacy (Balle, Barthe and Gaboardi)", is withdrawn. Amplification by subsampling protects a record entry when the inclusion coin is hidden and its probability is fixed. Here the secret, the need, *sets* the inclusion probability, and both reference probabilities are 0 or 1.
- **(d) A hidden seed only lowers the ledger.** If an observer does not see the seed, the observable ledger is over emissions marginalised over U. U has the same law in both lives, so KL(P•_Y‖P⁰_Y) ≤ E_U KL(P•_{Y|U}‖P⁰_{Y|U}). The seed-known ledger of (a) is therefore an upper bound in law.

*Derivation.* (a) by the definition of the tape. (b): by RT♭(d), a gate never weights a site and only multiplies readers; with (TILT). (c): the log-ratio of Bern(p) against Bern(0) at outcome 1 is +∞, and symmetrically for Bern(1) at outcome 0. (d): the chain rule of KL with an identical marginal for U. ∎

"Priced where they have full support" thus means: the act's base law has full support (CX2's Prop. E), and the act is the only place where RK's responses reach anything the ledger compares.

### 7.2 The body corner: inside the ledger, outside every mark

CCY1's objection to CY2 is that RK's per-path claim stops for a block whose gate another need reaches through her body. A j-tilted act moves her body, the body moves μ_k, and μ_k thins a k-labelled block. In the ledger this route is exact and visible:
- every such influence starts at a j-tilted emitted draw, which is charged in the dividends of labels containing j at that tick;
- everything after it (the body's response, μ_k, the thinning, the block) is post-processing of the record.

So the body corner is inside Λ^{L∋j} and adds nothing beyond it. Marks are computed between copies on the same record, so the corner does not appear in any φ_b. Whether the corner is admissible is the recorded reading of "world" (is her body's response to her own acts world or state?). The ledger prices it under either cell, and neither cell is set here.

### 7.3 Labels per need, and cost

CY3's (MÖB), (SH) and the per-need Rényi formula are unchanged. The cost is reduced per CCY2 m3: |O_t| + 1 normalisers for leave-one-out shares, Shapley only where |O_t| ≤ 4, and Owen's multilinear extension in closed form for Gaussian act tilts.

### 7.4 What fades in law (Prop. F, restated per CCY1 m3)

Compare two lives: the third life, which is hers up to t₀ and has every route off after it, and the never-needy life. Both run the same kernels after t₀ ((W1), (W2)), so

  KL(law of the third life's act at t ‖ the never-needy act at t) ≤ η_{t₀→t}·E•[Λ_{t₀}(1)],

with η the strong data-processing coefficient of the shared closed loop. No conditioning on a need-dependent event is used. As before, η is not a read she can compute, and nothing uses it. Whether a past need's consequences should fade faster than the world lets them is `ache.ages` and `mourn.drains`, undecided.

---

## 8. Where each object sits relative to IS-9

IS-9 says every effect of a need is exactly zero when that need's present deficit is zero. In its operational reading, the act at t depends on a past need only through class-1 information, consequences in the world, and class-2 blocks weighted as in a never-needy life.

| Object | What IS-9 asks of it | Status under this design | Why |
|---|---|---|---|
| **Increment ι_t** and its dividends | IS-9's letter: zero per tick, per need, per label at a closed need | **Holds exactly per path** (CY3 Prop. I, unchanged; RK's readers enter as gate monomials, Prop. FS(b)) | (TILT) at η = 0; Möbius cancellation |
| **Record ledger L_T** | Nothing of its size, which is the record's memory of past need-shaped draws and the world's answers. Flat on satiated stretches: implied by the increment. Not read by any route: required, since a read would be a deterministic need route | Flat exactly on satiated stretches; finite under RK (FS); a Clause NT instrument; the labelled read Λ^L is typed by RK as a label-L block (a row) | Sum of zero increments; responses are not draws |
| **Mark on a label-∅ block** | IS-9's third route: zero | **Identically zero** (M0), with full content | One record in both lives |
| **Mark on a labelled block** (φ^±) | Nothing: never read while any need of its label is closed | Exact sums of site factors (SAND); envelope (ENV) | Readers gated by R(b) |
| **Mark on a class-1 belief** | Nothing beyond the class-1 route: read only through gated forecasts | Isometric under shared steps (ISO-L); envelope (ENV); collapse bound (PROJ) | Q_kμ_k = 0 at μ_k = 0; p^∅ unmarked |
| **Linearisation and collapse** | Must not move anything a reader at zero deficit reads | Cannot: label-∅ blocks have no pair; on pairs, zero in gives zero out (DLIN(b), PROJ) | — |
| **The body corner** | Decided by the recorded reading of "world" | Priced in the ledger's j-dividends; absent from every mark (§7.2) | Post-processing of j-tilted draws |

In one sentence: **the per-tick zero is IS-9 itself; the flat ledger is its consequence over time, kept as an instrument; the mark is where IS-9 is silent, and RK removes it from every place where IS-9 is not.**

---

## 9. Her own voice: CX6's envelope rule, credited (CCY2 S2, CCY3 m2)

The access rule of the join is **CX6's (ACC^𝔈)**. Its envelope 𝔈 is the conformal region of her solo-window descriptors, and r_τ = R (occlusion) outside it. Inside it, the rung is the least one whose leak bound meets ε_tol. With CCX1's and CY2's repairs, that bound is max(weighted-conformal ε̂^{cf}, declared physical ε̂^{phys}) over the descriptor cell. This design states:

**Prop. ENV-V (restating CY3's PTR).** For every emission y in her innate range:
- intake receives none of y: the masked rung releases only samples with no emission of hers in [σ − L, σ];
- inside 𝔈, another party's belief receives at most ε_tol of y's content per window, except with probability at most α_ε. Coverage is marginal. Its validity rests on the condition leak ⫫ y given 𝔡(y), booked in A1, or on ε̂^{phys} where that condition cannot be argued;
- outside 𝔈, ⊥ applies to her image span on the shared audio sensor only, per sensor and per physical subspace (CCY3 m2). Other parties' concurrent signals outside that span stay observed, and the camera is untouched.

**Credit.** This is CX6's envelope rule as it stood, with CCX1's max(conformal, physical) and per-sample causal typing. Propose–test–release (Dwork and Lei 2009) is credited as an analogy of form only (propose, test, release or ⊥). Its test is private, and this one is deterministic, so no privacy guarantee follows from the name. Nothing is extended beyond her solo record. A real extension needs a physical echo-path model with out-of-family error certified on the hardware, or a private test with a stated δ if a divergence-type statement (K2) is wanted. Either belongs to a later slot. The need half of CY3 §6.1 is kept: need's mark through any voice of hers is post-processing of the record, so it is inside L_T.

---

## 10. Entering the join: the count

**Convention (CCJ3's).** A write rule is a distinct update that changes stored state. A kind of state is a distinct persistent representation. Reads, projections inside a rule, and switch-conditional terms that do not run while off are not counted.

| Item | Kind | Counted as |
|---|---|---|
| RK (CY2's RT♭) in place of CY3's RT(f) | the typing clause | C1; RT(f) is removed, not added |
| (C-LIN) | the argument of ℛ♯'s R1 for sites shared by a carried pair | inside the tick's conditioning step; folded into C1 (+1 apart under the per-sentence convention) |
| ι, λ, shares, ρ | normaliser evaluations | reads |
| L_T, Λ_T, Λ^L_T, U_T | running sums | Clause NT fields of the index root |
| (ΔP, Δu) of class-1 pairs | difference of carried copies | reads |
| φ^± of labelled blocks | refits from the store | reads within the store horizon; four scalars (ℓ^±, π^±) per labelled block past it, fields of the existing entry, replacing CY3's (L_b, ‖ΔP_b‖) |
| (BLE±), ENV, PROJ, DLIN, FS | bounds and identities | reads |
| ENV-V | CX6's (ACC^𝔈) | no change |

**Removed against CY3:**
- RT(f) and the R-copy as a block's read content (RK makes the block its own need-free record);
- the mark fields of every label-∅ block, which no longer have a pair;
- PM(e)'s A1 entry, replaced by PROJ;
- Prop. PTR's claim to extend the bound;
- CY2's RESP(f) subsampling reading.

**Count: 2 write rules, 2 kinds of state. Exceptions: 8 folded, 14 apart.** Under the per-sentence convention, 15: (C-LIN) is +1, and RT(f) is not counted, since RK carries it. The join stays one operation.

---

## 11. Against existing operations and prior work, in the original

### 11.1 Closest prior work

- **Posterior linearisation and iterated statistical linear regression** (García-Fernández, Svensson, Morelande and Särkkä 2015; the 2014 FUSION paper; checked). These choose the density a nonlinear site is linearised against, for one filter's accuracy. (C-LIN) uses that freedom so that two filters under different tilts share every factor. That is what makes the log-ratio between them exactly invariant on the step that actually runs. The paper has no second copy and no invariant.
- **Expectation propagation and assumed-density filtering** (Minka 2001; Opper and Winther). Sites as Gaussian factors in natural parameters are their language. EP has no pair of copies and no statement about a ratio under shared factors.
- **Hilbert-metric filter stability** (Atar and Zeitouni 1997; Le Gland and Oudjane 2004; Carli and Sepulchre). Bayes is non-expansive, an isometry of the log-ratio. ISO-L carries this to the projected, linearised step, and DLIN states what fails when the copies are linearised apart.
- **Matrix-weighted averages** (Chamberlain and Leamer 1976, prior reading; Leamer 1982, checked). Posterior means are matrix-weighted averages, which can leave the hull of their inputs. (TID) is the identity that makes the envelope independent of where the tilt curve's means go.
- **Privacy accounting** (CY3's credits, kept): Feldman and Zrnic; Rogers, Roth, Ullman and Vadhan; Whitehouse, Ramdas, Rogers and Wu; Smith and Thakurta. Amplification by subsampling (Balle, Barthe and Gaboardi 2018): Prop. FS(c) says why it does not apply to RK's responses.
- **Interaction indices and dividends** (Harsanyi 1963; Shapley 1953; Grabisch and Roubens 1999), Hoeffding's decomposition and the functional ANOVA of a multilinear function, and Owen's multilinear extension: the per-label split is that standard transform, applied to a log-ratio.
- **The Doob decomposition** of the log-likelihood-ratio process: L_T − Λ_T(1) is its martingale part.
- **Generalised eigenvalue perturbation** (Courant–Fischer; Weyl; Sylvester's law of inertia): ENV(c).
- **The repository's own influence budget** (research/influence-bounds-synthesis.md; design-cayley-ledger.r1): one ledger over every route, filters against meters, post-processing for free. Credited as in CY3 §9.1.
- **CY2's RK**, adopted whole. CY3's mark object is what survives into it.

**What is new here, and only this:**
1. Under the reader-keyed rule, the mark vanishes on every act-read memory *identically* rather than by starving, so marks are confined to where IS-9 is silent.
2. The sandwich of records gives every labelled memory two signed marks with exact site-sum forms and a finiteness condition in terms of the share thinned out.
3. The shared-centre linearisation makes the log-ratio isometry exact on the actual non-conjugate step. When centres differ, the defect is multiplicative, so a zero mark stays zero.
4. (TID) and (BLE±) give a closed-form envelope for marks of either sign, monotone on evidence steps, without the segment claim.
5. The collapse's effect on a mark is a zero-in, zero-out bound.
6. RK's responses are priced at the act, and the subsampling reading is shown to be infinite.

### 11.2 Against the standard operations

- **Softmax attention.** A need-dependent query is a tilt over keys, and its increment is a log-sum-exp gap. Attention has no exact zero, no label lattice, and no second copy against which a carried mark is defined. Its keys and values are written without a reader key, so a need-shaped write reaches every later query. RK's typing and M0 have no counterpart.
- **Linear attention, S4, Mamba.** A need-dependent selectivity is deterministic, so its ledger loss is infinite (CY3's failure 1). Their state is one point, not a law, so no log-ratio mark and no isometry exist. A selective scan conditioned on need writes into the state read at rest. Under RK that write is typed away from every label-∅ state.
- **Fast weights and delta-rule memories.** A need-dependent write is an overwrite of a matrix, with no posterior. A mark in such a memory is neither invariant nor bounded: later writes move it with the data. In the join, shared steps leave the mark exactly fixed (ISO-L), and only gated writes or thinned-out sites change it (SAND).
- **Memory networks, NTM, modern Hopfield networks.** Reads are tilts and could be priced. Writes have no copy, no envelope and no reader key. A Hopfield energy shaped by a gated write moves every later retrieval.
- **Predictive coding and active inference.** Precision weighting is a tempered site, so a mark of a class-1 belief. Under PC each copy is linearised at its own expansion point, which is DLIN's case with no invariant. Policy selection is an exponential mechanism with no satiation zero, and prior preferences leave a permanent increment. The join with RK gives an exact per-tick zero, an exact shared-step isometry, and no marks on what is read at rest.
- **Differentially private filtering** (Le Ny and Pappas): the private object there is an input signal, protected by added noise. Here it is a set of internal routes, with no noise added, and a breach shows as infinite loss.

---

## 12. Expressivity, inductive bias, learning, cost, failure modes

**Expressivity.** This design restricts nothing the state can represent, and it gives back what CY3's RT(f) took. Under RK, every regularity met while a need attended enters every memory read at rest, at weight 1, and every memory a need alone opens keeps need's selection. Lessons learned under need k teach every reader. What need may *select* stays in memories gated by k (CY2 §4).

**Illustration only, not a part.** A regularity observed only while some need drew her attention becomes part of the shared learned state. A memory that only that need opens holds a thinned version of it, whose two marks report how much the need let in and how much it left out.

**Inductive bias.** Need changes what she samples, how sharply she attends while it is open, and what memories it alone opens keep. It never changes what she knows at rest, and the step that runs now respects that exactly.

**Learning.** Nothing new is learned. The join's learners run on RK's records. (C-LIN) changes the expansion point of the gated copy's site factors and leaves every gradient path of the need-free copy unchanged. Credit assignment over time is the join's.

**Cost.**
- Per shared site: one Jacobian instead of two.
- Per pair with a mark, per read: one eigen-decomposition of a d_b × d_b whitened matrix and one box supremum.
- Per collapse: three moment reads (s₁, s₄, V).
- Labelled blocks' virtual marks: one refit over the store horizon, on demand, or four scalar accumulators past it.
- Ledger: as CY3, with |O_t| + 1 normalisers for per-need shares.

**Failure modes.**
1. *Strongly nonlinear sites under own centres:* 2κ(1 + r_𝒳)/a ≥ 1, and the envelope may grow polynomially (DLIN(c)). The ratio is a read. (C-LIN) removes this.
2. *Off-centre conditioning of the gated copy under (C-LIN):* the gated belief's accuracy falls with the mark. That is booked in A1, affects only acts while needs are open, and vanishes at zero mark.
3. *A need-free mean outside the box:* (BLE±) needs m^∅ ∈ 𝒳_b, which is a declared range (B1c); a breach is booked in A1.
4. *Heavy thinning against the sister:* D_α(q^μ‖q^1) is infinite for α ≥ 1/w₋. This is a true property of the pair, not a failure of the bound. KL stays finite.
5. *A typing breach:* infinite ledger loss, detected, not repaired.
6. *Non-Gaussian blocks:* Brascamp–Lieb needs strong log-concavity. Mixtures are booked per branch and joined by PROJ.
7. *Fed directions with κ = 1* in the certificate accumulate marks between labelled blocks (CY3 §5.3). Taint typing keeps the network of marks out of every label-∅ block. The lifetime verdict is the certificate's.

---

## 13. Constants

| Constant | Status | Argument |
|---|---|---|
| θ_L, Q_k, the habit law, gate gains | learned or declared in the join | unchanged |
| The centre rule (C-LIN) | structural | §4.2: IS-9 (need-free copy untouched), accuracy at rest, an exact isometry, lower cost |
| κ_s, the linearisation modulus | a read of the site's declared observation map on the box | not chosen; zero for linear sites |
| 𝒳_b | structural (B1c) | already declared; (BLE±) needs nothing more |
| Order grid 𝔄 | hyperparameter of reads | orders ½, 1, 2 and ∞ for bounded routes; ᾱ := max(α, 1) is a fact of the interpolation, not a choice |
| The bound |O_t| ≤ 4 for reporting Shapley shares | hyperparameter of a read | cost only; leave-one-out is always reported |
| Virtual-filter budget B, GDP μ², odometer δ | hyperparameters of reads | gate nothing; a real filter sits at the switches |
| ε_tol, α_ε, α_𝔈, 𝔈, ε̂^{phys} | CX6's C2 and A1 | reused; nothing new |
| The seed of 𝔘 | innate program | the same in both lives; hiding it only lowers the ledger (FS(d)) |

There is no hand-set table, and nothing is named.

---

## 14. Room for the operator's switches and recorded readings (neutral; none decided)

| Switch or reading | Where this design leaves room |
|---|---|
| IS-9's reading of "world" ((P) or (S); the exposure cell 𝔡) | M0 holds at 𝔡 = 0. The body corner is priced in the ledger under either cell (§7.2). The cell decides attribution, not the number |
| `own.time` | Under RK the only memory without a record is one whose world presents no untainted site. Whether elapsed time revises it is this switch. Marks are not involved |
| `ache.ages`, `mourn.drains`, `detach`, `letgo.operator` | A real Rényi filter on Λ^L would end label L's reach over a life: a row, not adopted. Prop. F's fading is world and forgetting |
| K9 / Q36 | No call, context or fixed text is added. Claude's drafts are charged as before (≤ log K, split by labels). A labelled read of Λ^L on the wire would add no text; it is a row, undecided |
| `hostile.binds`, `bond.any`, `protest.valued`, L27, `seek.forecast` | Nothing moves. The ledger and marks score nothing. A mark used as a score would be a target, which Clause NT forbids |
| The echo mask, `attn.feeds` | ENV-V keeps her voice out of intake exactly. What counts as a satisfier is the switch's content |
| The prior pull on means | Open. A pull is a common kernel, so it cannot raise a mark's divergence (ENV(d)) |

---

## 15. Ablation predictions derived from the equations (Principle 5; none run)

- **RK replaced by RT(f) (c = 0):** marks on label-∅ blocks stay zero. Their information fraction falls to 1 − g at gated share g, and an all-gated block read at rest stays at its prior.
- **RK replaced by thinning at the actual gate on label-∅ blocks:** φ_b ≠ 0 on those blocks, and the act at zero deficit reads need's past. M0 fails exactly on blocks with gated sites (CCY3's Z1: means 0.529 against 0.581).
- **(C-LIN) replaced by own centres:** class-1 marks drift at shared non-linear sites by at most DLIN's factor. Linear-Gaussian blocks are unaffected. Zero marks stay zero.
- **(C-LIN) replaced by linearising the need-free copy at the gated copy's centre:** p^∅ becomes need-shaped, and the class-1 argument for IS-9 fails at the first shared non-linear site.
- **Collapse with merged sets of large kurtosis:** PROJ's bound loosens through s₄, and the post-collapse mark can exceed the pre-collapse divergence. A Gaussian-only family (s₄ fixed) bounds it tightly.
- **Responses booked as draws:** the ledger is infinite at the first taken gated site (FS(c)).
- **The labelled ledger read (the row of CCY3 m1) turned on:** acts while all needs of L are open may depend on Λ^L. At any closed member, nothing changes, exactly.

---

## 16. Checks (/tmp/claude-0/cz5/checks.py → checks.out; equations only, none models her)

| Id | What | Result |
|---|---|---|
| E1 | (TID): g(m_t) = P^∅K_t⁻¹g(m^∅), signed ΔP, 2 000 random cases | max error 2.3·10⁻¹³ |
| E2 | (VAR): closed-form variance against the numerical A″(t) | max relative error 3.5·10⁻⁵ |
| E3 | (BLE±) against the exact Gaussian Rényi divergence, α ∈ {½, 1, 2, 4}, PSD, NSD and signed ΔP, need-free mean in the box | 0 violations in 8 379; max ratio 0.71. A first version with the sup to α instead of max(α, 1) gave 11 violations, all at α = ½, which is why ᾱ appears |
| E3b | Finiteness: P^∅ + αΔP ≻ 0 iff αw₋ < 1 | 1000/1000 agree |
| E4 | Envelope under shared Gaussian evidence, 30 steps per path | 0 rises in 38 977 steps |
| E5 | Gauss–Newton site, shared against own centres | shared: identical factors, zero change; a zero mark stays zero; own-centre change per unit centre gap finite (max 39.8); ‖m• − m^∅‖ ≤ ‖g‖/λ_min(P•) in 2000/2000 |
| E6 | PROJ on random two-branch pairs, moment-matched | 0 violations in 215; max ratio 0.32 |
| E7 | Sandwich of records under one uniform per site, with signs of ΔP^± | 1000/1000 |

---

## 17. Sources

Checked by web search this session (records or summaries only):
- Á. F. García-Fernández, L. Svensson, M. R. Morelande and S. Särkkä, *Posterior linearization filter: principles and implementation using sigma points*, IEEE Trans. Signal Processing 63(20):5561–5573, 2015; and *Iterated statistical linear regression for Bayesian updates*, FUSION 2014 (research.chalmers.se records 224518 and 207097).
- E. E. Leamer, *Sets of posterior means with bounded variance priors*, Econometrica 50(3):725–736, 1982 (econometricsociety.org record).

In the repository (credited):
- Round CY: CY2 (RK, DISSOLVE, RESP, NEST, ANY, POS♭, Z♭, COMMIT, EST, RT♭); CY3; critic-CCY1.md, critic-CCY2.md, critic-CCY3.md as read.
- Round CX: CX6's (ACC^𝔈), 𝔈 and conformal leak bound; CX2's tilt grammar (TILT) and Prop. E.
- research/influence-bounds-synthesis.md; research/foundations/design-cayley-ledger.r1.md §§2.4, 3.3 (via CY3).

From prior reading:
- G. Chamberlain and E. E. Leamer (1976), matrix-weighted averages and posterior bounds, J. R. Statist. Soc. B.
- T. Minka (2001), expectation propagation; M. Opper and O. Winther, Gaussian processes and assumed-density filtering.
- R. Atar and O. Zeitouni (1997); F. Le Gland and N. Oudjane (2004); F. A. C. C. Carli and R. Sepulchre (arXiv 1503.09113), via CY3.
- H. J. Brascamp and E. H. Lieb (1976).
- C. Dwork and J. Lei (2009), propose–test–release.
- B. Balle, G. Barthe and M. Gaboardi (2018), amplification by subsampling.
- V. Feldman and T. Zrnic (2021); R. Rogers, A. Roth, J. Ullman and S. Vadhan (2016); J. Whitehouse, A. Ramdas, R. Rogers and Z. S. Wu (2023); A. Smith and A. Thakurta (2022); S. Howard, A. Ramdas, J. McAuliffe and J. Sekhon (2021).
- J. C. Harsanyi (1963); L. S. Shapley (1953); M. Grabisch and M. Roubens (1999); W. Hoeffding (1948); G. Owen (1972), multilinear extensions.
- Y. Polyanskiy and Y. Wu; M. Raginsky (2016), strong data processing.
- D. Rubin (1976), ignorable selection.
- J. Le Ny and G. J. Pappas (2014), differentially private filtering.
- R. Courant and D. Hilbert, the min–max principle; H. Weyl (1912); J. J. Sylvester (1852), the law of inertia.
- L. Isserlis (1918), Gaussian moments.
