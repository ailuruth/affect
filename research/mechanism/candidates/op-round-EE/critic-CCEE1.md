# Critic CCEE1, round EE: mathematics and depth

Critic CCEE1, 2026-12-21. This review covers EE1–EE6 against op-round-EE/00-brief.md, the operator decision of 2026-12-21 (at most three equations; learned, not derived; trained end to end on real interaction data), Report 129, the ED designs and the three ED critiques.

**My angle:**
- I re-derive each equation.
- I check the claimed identities and nestings, especially the five the brief names: EE1's slot-form certainty write and its read correction with learned ψ; EE2's exact joint gain, its store-off identity and its replay cap; EE3's keep masks and its delta form; EE4's lag-group keys and convex write bound; EE5's masked delta/coverage line and its Gated DeltaNet split.
- I compare expressivity with attention, SSMs, linear attention and fast weights, gated cells, memory networks, point processes and Kalman/Bayesian fast weights. Where a claim turns on a source, I read the original (§10).

**Private checks** are in /tmp/claude-0/CCEE1/chk.py. They are not evidence. Each one only confirms algebra that the text below derives:
- EE1's slot-form certainty under a recurring spread key, with and without the read correction;
- EE3's delta Jacobian with a per-entry keep gain (eigenvalues and norm);
- EE2's peak replay weight u·d;
- EE1's keep gain in setting S, summed over the two seats.

**Counting convention:** CCEB1's, as kept by CCEC1 and CCED1.
- One linear map followed by one named primitive is a projection.
- A stated MLP, convolution, quadrature or ring buffer is a primitive.
- A recurrence, or a selection that changes state, is an equation.
- A line that assigns two stored state variables counts twice.
- An underbraced or comma-named sub-expression that is not stored is accepted.

**Primary sources read in the original for this review** (§10):
- Longhorn (Liu et al. 2024, eqs. 5–7);
- Gated DeltaNet (Yang, Kautz, Hatamizadeh, eq. 10);
- Kalman Delta Networks (Bui, Huang, Ying 2026, eqs. 5–26);
- Kalman Linear Attention (Shaj et al. 2026; abstract and §4.3, as indexed).

For GSA eq. 6, Schlag et al. 2021 eqs. 20–29, Mei–Eisner eqs. 5–8 and the VB Student-t filter, I rely on CCED1's and the designers' readings, which I checked where a claim turns on them.

---

## Summary

| | Count (first check) | Against its ED parent | Serious | Minor | Out? |
|---|---|---|---|---|---|
| **EE1** map code base, frozen | **3 per setting and write form, strict** (M, S or Λ, read) | **Lines: S identical to ED1; C +1 %.** The slot forms are 10–12 % shorter. Where-list +4 items, each asked for by an ED critic | 1 | 4 | no |
| **EE2** store and certainty map | **3** (M, Λ, read; G underbraced) | **About 12 % longer than ED3** (250 against 224 symbols; 3 % with the read kernel moved). All of the growth is the consistency repair | 1 | 2 | no |
| **EE3** two-seat SSM on the shared map | **3** (e, z, M) | **Lines about 5 % longer than ED4.** About 24 % with the new where-items (Ê's two forms, κ, σ) | 1 | 2 | no |
| **EE4** event-time map reaching a minute | **3** (flow, fast jump, map jump) | **The same length as ED5** (189 against 190 in one convention). The where-list is longer (Q̃, φ_h, keep, v) | 1 | 2 | no |
| **EE5** two towers, delta values, counting coverage | **3 as stated; 4 by the convention's letter** (line (2) assigns two row groups by two rules at two rates) | **Lines about 25 % longer than ED6** (line (2) about 60 % longer) | 1 | 2 | no |
| **EE6** harness v4 | exempt (specification) | — | 1 | 2 | — |

- **No design is out.** Every serious objection has a repair that adds no line. One repair (EE5's) takes a line *away*.
- **Most promising: EE1.** Every identity in it re-derives. Its new slot form of setting C turns out to be the cleanest certainty write the search has produced (finding 1 below).
- **Boldest: EE4.** It gives an event-time state lived expectations over four horizons to a minute, read by the present content, with every entry provably in a hull. Its one serious objection, the far keys, is a one-word repair.
- **New findings** (each derived below; 1, 3 and 4 were checked privately):
  1. **In EE1's slot form of setting C, the plain diagonal read is already exact along a recurring spread key.** The participation-ratio correction then makes it overconfident by n_eff^ψ: 8× at s = 8 with ψ = 1, and EE1 initialises ψ ≈ 0.95. The slot form's evidence-conserving increment πk_j is π k_j² · (1/k_j). That is the published Diagonal Kalman Delta Network's information scaling with μ = n_eff for flat keys, the scaling KDN found best empirically (μ = d_k). **The correction belongs to the delta form only.**
  2. **EE2's store-off identity does not hold as written.** Its read divides the whole variance by n_eff (CCED1's literal form, which EE1 rejects as overconfident at birth). Its late evidence multiplies a Student-t weight by a Huber cap, where EE1 uses one factor ς with override semantics. Its noise head lacks EE1's ē term. **The joint gain itself is justified,** and it is the right departure from the brief.
  3. **EE3's "symmetric Jacobian with eigenvalues in [0, 1]" fails exactly when the keep side is active.** The keep gain σ is per entry, because it compares V with W₀_pj. The eigenvalues stay in [0, 1], but the norm reaches 1.12, the same phenomenon EE3 found for the unrestricted recall. In the delta form, the keep mask can also be triggered by superposition overshoot, and it is not budgeted.
  4. **"Dilute at ℓ" is two different functions across entrants** (EE6). At a fixed level, EE2, EE3 and the harness default use a redescending Student-t weight with ν = ℓ², so an extreme moment counts almost nothing. EE1 uses a Huber cap, so it counts ℓ. EE2 multiplies both. Cross-family results at a level therefore compare different settings.
  5. **EE1-C's mean line is Longhorn's proximal online-regression step** (eq. 5: min ‖S − S_{t−1}‖² + β‖Sk − x‖²) with a per-association diagonal metric Λ̄ that is itself state, two observations solved jointly, and forgetting toward a population prior. GDN-κ with a single seat is Longhorn's exact eq. 6 in the Λ₀ metric, not its diagonal eq. 7.
- **Joins (§7):** EE2 is EE1-C plus a store once finding 2 is repaired. EE3's map is EE1's slot arm. **A new join, "EE5-K":** EE5's coverage row used as a diagonal precision for its own value rows gives a bounded, counting KDN inside the two towers, still in three lines.
- **For the home desktop:** EE1 (S, C-delta, C-slot, the GDN arms), EE2 reduced, and EE5. EE3 and EE4 go in the second wave. About 90–100 GPU-hours (§8).

---

## EE1: the map code base, frozen

### Count, and longer or shorter

**Three per setting and write form, strict.**
- (1S), (2S), (3) and (1C), (2C), (3) each assign three quantities.
- In the slot form of C, (2C/slot) is computed first and (1C/slot) divides by it: two assignments, no hidden third.
- M̄, Λ̄, U and G are underbraced and not stored.
- `write_form` selects between two complete line sets. It does not add a line to any run.

**Against ED1:**
- Setting S's lines are identical (37, 15, 50 tokens).
- In setting C, (1C) is one token shorter and (2C) is two longer (moment-matched instead of mean-field): +1 %.
- The slot forms are 10–12 % shorter than their delta forms.
- The where-list grows by four items (φ, ς, n_eff^ψ, ē), each asked for in round ED.
- The comma clauses CCED1 counted "at the edge" in ED2 are gone.

**Verdict: as long as ED1 in its lines.**

### Strongest form

One code base holds four exact three-line operations at equal state (two P × K matrices): size or certainty decides what lasts, and the write lands either by correcting the recall (delta) or by correcting each slot (slot). Gated DeltaNet, EB1, the two-rate model, EC6 and ED4's map are flags of it, each pinned by a unit test. I re-derived:
- **(1C)** is the exact posterior mean of the two seats' pooled observations under N(M̄, diag Σ̄). Push-through gives Π(I + BΠ)⁻¹ = (Π⁻¹ + B)⁻¹, Π is never inverted, and det(I + BΠ) ≥ 1.
- **(2C)** is the exact marginal (moment-matched, forward-KL) precision. Its increment 𝐤_jᵀ(Π⁻¹ + 𝐊_{−j}Σ̄𝐊_{−j}ᵀ)⁻¹𝐤_j ≤ Σ_r π^r k_j^{r2}, the mean-field increment.
- **(1C/slot) with (2C/slot)** is the information form Λ_t M_t = Λ̄M̄ + Σ_r π^r K^r ⊙ Y^r 𝟏ᵀ:
  - (Λ̄ + ΣπK)M̄ + ΣπK(Y − M̄) = Λ̄M̄ + ΣπKY. ✓
  - The certainty increments sum to π per seat on simplex keys. ✓ Evidence is conserved.
  - It is X3 B2 per association, with the key share as a fixed responsibility. ✓
- **Hull bounds** of both slot forms ✓. **No reflection** in (S, delta): Σ_r β^r k̂^r k^{r⊤} is symmetric PSD with norm ≤ Σβ ≤ 1. ✓
- **The read correction in the delta form:**
  - Mean-field increments πk_j² = π/s² give Λ_j = Λ₀ + nπ/s², so the plain read is 1/(sΛ₀ + nπ/s).
  - Scaling the lived part by n_eff = s gives 1/(sΛ₀ + nπ), which is exact. ✓ It is also exact at birth. ✓
- **The Student-t weight** (ν + 1)/(ν + ε̃²) < 1 + 1/ν < 2 for ν > 1. ✓

**Against the originals.** EE1-C's mean line is Longhorn's online convex programme (eq. 5) with the Frobenius proximal term replaced by the Λ̄-weighted one, i.e. MAP under a diagonal Gaussian prior. Longhorn keeps that metric fixed (I) and, for a parallel scan, replaces I − εkkᵀ by the diagonal 1 − εk^{⊙2} (eq. 7). EE1-C keeps the exact rank-one correction and makes the metric state, updated by (2C).

Diagonal KDN (eqs. 11–12, 17) has a precision per **key channel**, shared over values, projected by **reverse** KL (mean-field). EE1-C has a precision per **association** (row × slot), projected by **forward** KL, with a population prior it forgets toward, a Student-t evidence weight, and two observations solved jointly. Neither KDN nor KLA forgets toward a learned prior, counts confirmations, or writes delayed lived futures. The novelty claim in EE1 §6 stands.

### Serious objection

**EE1-S1. The read correction is shared by both write forms, but it is right only for the delta form.**

The derivation, under the slot form's own increments:
- Under (2C/slot), a recurring key spread evenly over s slots adds πk_j = π/s per touch, not π/s².
- After n touches, Λ_j = Λ₀ + nπ/s.
- The plain diagonal read gives Σ_j k_j²/Λ_j = s · (1/s²)/(Λ₀ + nπ/s) = 1/(sΛ₀ + nπ). **That is already exact.**
- With the correction at ψ: Λ₀ + s^ψ(nπ/s) in the denominator, which is overconfident by up to s.

My check reproduces the exact value with the plain slot read and finds the ψ = 1 read too small by 2, 4 and 8 at s = 2, 4, 8.

The slot form is also exact for EE1's own failure case (two one-hot-confirmed slots read with (½, ½)). So **in the slot form both of EE1's test cases are exact with ψ = 0**. In the delta form, ψ trades them off.

EE1 initialises ψ ≈ 0.95 (§2.6) whatever the write form, and T18 tests only the delta case. A C/slot run would start about n_eff-fold overconfident along every spread key, and the likelihood would have to unlearn that.

The external cross-check: slot increments πk_j = πk_j² · (1/k_j) are KDN's "information scaling" u = (μ/r)(k ⊙ k) (eqs. 18, 21) with a per-entry μ_j = 1/k_j, which equals n_eff for a flat key. KDN reports μ = d_k as its best fixed choice. So the slot form puts into the write the same scaling that the delta form puts into the read; it is the principled version of what KDN tuned by hand.

**Repair (no line added):**
- `read_corr` defaults per write form: `lived` (ψ learned, initialised at 0.95) for delta, and `none` (ψ ≡ 0) for slot.
- Add a T18-slot unit test.
- State in the Identities section that C/slot needs no read correction.

This also makes C/slot the cheapest calibrated certainty in the family. I recommend it as a first-wave arm (§8).

### Minor objections

- **EE1-m1. Keep in setting S can break both bounds.**
  - The keep gain 1 − (1 − β^r)^n is applied per seat (the `gain_S` helper). When both seats' moments cross κ at one step, Σ_r can exceed 1: 1.82 at β^r = 0.45 and n = 4 (checked).
  - That breaks the no-reflection argument (Σβ ≤ 1) and the slot hull bound (Σh ≤ 1). Shared moments are exactly when both seats cross.
  - *Repair:* apply the keep to the summed gain and split it by the seat share: β^r = [1 − (1 − Σ_r β^r)^n] · share^r.
- **EE1-m2. The certainty ceiling omits the second seat.**
  - Per association, the increment is at most Σ_r π^r k_j^r ≤ 2π_max (slot form) or Σ_r π^r k_j^{r2} ≤ 2π_max (delta form).
  - *Repair:* Λ ≤ Λ₀ + 2π_max/(1 − e^{−r_min Δt}), with π_max already carrying n at keep.
- **EE1-m3. The slot form of C needs one sentence on what it is a posterior of.**
  - It is the conjugate update of a mixture in which the observation comes from slot j with *fixed prior* responsibility k_j (tempered likelihoods), not the linear model y = kᵀm + noise.
  - Its natural predictive variance is then Σ_j k_j V_j + Σ_j k_j(m_j − μ)², not Σ_j k_j²V_j.
  - Its Student-t weight uses the recall surprise (Y − kᵀM̄) where the model's per-slot surprise is Y − M̄_j.
  - *Repair:* state the model; keep the linear-model read (it is exact along the key, EE1-S1); add `slot_var = mixture` as a gate arm. Neither change adds a line.
- **EE1-m4. Name Longhorn in the comparison** (finding 5). GDN-κ with a single seat and Λ₀ = λI is Longhorn's eq. 6 with gain β/(1 + β‖k‖²/λ). With two seats it is Longhorn's step for two simultaneous observations. *Repair:* one row in §6.

### Expressivity and originality

| Family | Can it do what EE1 does? |
|---|---|
| Attention | No fixed-size state; nothing decides what lasts. EE1 cannot recall one moment exactly (Zoology bound), as it says. |
| Mamba/S4 | A vector state with input-independent binding; no context-to-future association. |
| Linear attention, DeltaNet/GDN | Nested (GDN-λ/γ). |
| Longhorn | Its proximal step is (1C)'s mean with a fixed metric. |
| KDN, KLA | Per-channel precision, no prior, no robust evidence. |
| LSTM/GRU | O(C) numbers, no binding. |
| NTM, DNC, GSA | The slot form is their coupled erase–add with the gate given by a delayed key. **In C, the slot form also counts evidence, which no slot memory in the record does.** |
| Point processes | EE1 is frame-clocked. ΔT makes its writes exact in lived time, but it has no intensity. |

**What is new:**
- one code base where time, size, certainty and replacement are settings at equal state;
- an evidence-conserving per-association certainty (C/slot) whose plain read is exact along a recurring key.

---

## EE2: the store and certainty map, on the frozen layout

### Count, and longer or shorter

**Three:** M, Λ and the read (o, o₂).
- G is underbraced in (1) and reused in (2), as EE1's G is.
- M̄ and Λ̄ are underbraced.
- The read is a softmax over the map item and the ring records. o₂ is a second moment of that same mixture, so it is one assignment.

**About 12 % longer than ED3** (250 against 224 symbols), as EE2 reports. I re-derived where the growth sits: line (2) goes from Λ̄ + Π(A ⊙ A) to Λ̄ ⊘ (1 − Σ̄ ⊙ diag(AᵀGA)). That is the consistency repair CCED1 asked for. **Accepted.**

### Strongest form

EE1's setting C with J writers per row: two seats' late closings plus R replayed records in both seat orders, all solved in one Kalman step. Certainty is therefore exactly the certainty of the content moved, for any overlap of addresses. A learned replay query picks remembered moments whose known futures are written again, with evidence in proportion to how far the map has drifted from them. The read lets the map compete with episodes by the log certainty it holds at the present key.

I re-derived:
- the joint mean and the marginal precision: ADF with the forward-KL projection ✓;
- non-reflection for any symmetric 0 ⪯ G ⪯ (Π⁻¹ + B)⁻¹ ✓;
- the scalar gain's tax on living: 10 disjoint one-hot writers with πΣ̄ = 1 give D = 11, so the late mean moves 1/11 = 0.091 against 0.5 exact ✓;
- the one-hot fixed point M* = (aΛ₀W₀ + εȲ)/(aΛ₀ + ε), Λ* = Λ₀ + ε/a, from the continuous information-form ODE ✓;
- the peak of u·d at (ν_R + 1)/(√ν_R + √ν_d)² ✓ (checked).

**Is the departure from the brief's scalar gain justified? Yes, on two grounds that both re-derive:**
1. **The store-off arm must be EE1's setting C** (the brief's own requirement). EE1-C solves the two seats jointly. A scalar gain pools them under one denominator, so it would make A2 a different operation.
2. **The scalar gain is consistent but not exact.** It charges every writer for every other writer's evidence, even on disjoint addresses. So each replay slows living, the opposite of what a store should do.

The scalar gain met CCED1's consistency requirement, and the joint gain meets it with equality. The cost is about 13 M multiply-adds per stream-step (J² K per row), with no P × J × K tensor. Keeping `gain = scalar` as the fallback arm is right.

### Serious objection

**EE2-S1. The store-off identity A2 ≡ EE1-C does not hold as the lines and where-list are written.** Three places differ from EE1:
1. **The read.** EE2's map item uses Σ̂_0 = Λ^{⊙−1}(k ⊙ k)/n_eff (§"objects", forward pass line `S0 = …/neff(k)`). That is CCED1's literal division, which EE1 measured as overconfident by n_eff at birth (0.0625 against 0.25 at s = 4) and kept only as the arm `read_corr = div`. EE1's default is (Λ₀ + n_eff^ψ(Λ − Λ₀))⁻¹.
2. **The single-moment factor.**
   - EE2 writes u_ν · h_ι, a Student-t weight times a Huber cap, and at levels 8, 4, 2 sets ν = ι² *and* caps by h_ι.
   - EE1 has one item ς: the Huber factor alone at a dilute level, the Student-t weight alone at "learned", and keep at (κ, n).
   - EE2 has no keep level on the late writes at all (its keep side is ring eviction).
3. **The noise head.** EE2's ω = softplus(a_ω + b_ω) lacks EE1's v_g ē term.

EE2 §"Provenance" says it inherits EE1's modules wherever they differ, so the code would probably agree. But the file as written would fail its own unit test (§8.2). The identity is the slot's main requirement and the decision rule for J-C rests on it.

**Repair (shortens the file):**
- Delete EE2's own definitions of the late writers' evidence, ς, ω and the map item's spread, and point to EE1's (V_t(k) with n_eff^ψ, ς with override semantics, ω with ē).
- Write replay's factor as ς_R, defined like ς, with its own ν_R and the drift weight d.
- After EE1-S1, the map item's spread also follows `write_form`.

### Minor objections

- **EE2-m1. The replay cap is stated more tightly than it holds.**
  - "All replays together carry at most one step's evidence clock per row" holds for Σ β^R χ φ^R, per seat order.
  - The evidence also carries u_{ν_R} · d. Its peak (ν_R + 1)/(√ν_R + √ν_d)² exceeds 1 whenever ν_d is small (1.0019 at ν_R = 2, ν_d = 0.1; up to (ν_R + 1)/ν_R < 2 as ν_d → 0). And each record writes in two seat orders.
  - So replay can certify up to about 2× living's rate per seat order, and living plus replay up to about 3×.
  - *Repair:* floor ν_d at 1 (ν_d = 1 + softplus(·)). Then the peak is (ν_R + 1)/(√ν_R + 1)² < 1 for every ν_R > 0, and the stated cap holds exactly per seat order. The §4.4 bound 4 should also carry the factor 2 for seats (as EE1-m2).
- **EE2-m2. Replay during substepped absences.**
  - φ^R uses the absence clock on gap substeps. If `own.time` substeps a long absence, replay certifies at living's rate for the whole absence. It is held back only by d, and d regrows as forgetting pulls M̄ away from the replayed record.
  - The equilibrium (replay balancing forgetting) is consolidation, as EE2 says. But its strength depends on the number of substeps, which is a harness choice, not a learned one: a gap taken as one step gives one step's replay.
  - *Repair:* make replay on a gap step a function of the gap's length only: φ^R = min(1, Δt_gap/w_h) once, and R scaled by a learned function of log Δt_gap. Add a unit test that "gap = substeps" also holds with replay on, or state that it does not and give it to EE6 as an `own.time` interaction.

### Expressivity and originality

- **Against memory networks:** the store is exact episodic memory with a learned hazard.
- **Against attention:** the read is attention over the store plus one consolidated item.
- **Against complementary-learning-systems models:** replay as Kalman evidence with a drift guard is, to my knowledge, unpublished as a differentiable operation.
- **Against KDN and KLA:** neither has an episodic store or replay.
- **The bold claim** is "replay raises certainty after the fact", and it is decidable (A4).

---

## EE3: the two-seat SSM over the shared map, with a keep side

### Count, and longer or shorter

**Three:** e, z and M.
- κ and σ are comparisons of quantities already in the line.
- Ê is a choice between two named sub-expressions.

**Lines about 5 % longer than ED4** (line (3): 173 against 154 symbols). With the keep row unset and the slot form, line (3) is shorter (148). About 24 % longer with the new where-items. The keep side costs +25 symbols in the line. Both are honestly reported. **Accepted.**

### Strongest form

A stable complex-diagonal SSM per seat, coupled across seats, whose drive and next-frame guess read a lived map of both people's next minute. The map is written late, per slot, toward what actually followed. It is hull-bounded at every floor, clock, gap, drain and keep level.

I re-derived:
- the slot hull bound ✓;
- the invariant ball ‖z‖∞ ≤ max(‖z₀‖∞, d_max/(1 − c_C)) ✓;
- the Jensen chain (V − (Mk))² ≤ Σ_j k_j(V − M_j)² ≤ Σ_j k̂_j(V − M_j)² ✓, with CCED1's qualification about the decay kept;
- the slot fixed point D* = h̄(E_j V − W₀)/(1 − (1 − h̄)Γ) ✓;
- with keep unset, the delta Jacobian I − η̃ m D k̄ k̄ᵀ D/‖k̄‖∞ is symmetric PSD-complemented with eigenvalues in [0, 1] ✓.

### Serious objection

**EE3-S1. In the delta form, the keep side breaks the stated Jacobian and can freeze superposition artefacts.** Three parts:
1. **The keep gain is per entry.** σ_pj = 𝟙[|V_p − W₀_pj| ≥ λ_k] · 𝟙[κ_p𝟏 < n_k] depends on W₀_pj, so the gain diag(max(η, σ_pj)) varies along j within a row.
   - The Jacobian is then I − m D G k̂ k̄ᵀ D, which is not symmetric.
   - Its one non-unit eigenvalue is 1 − m k̄ᵀDGk̂ ∈ [0, 1] ✓, but its spectral norm exceeds 1 (up to 1.12 over 20,000 random cases, checked).
   - This is the same phenomenon EE3 §2.3(b) found and avoided for the unrestricted recall. The recall error along the key still contracts: it is multiplied by 1 − m k̄ᵀDGk̂ ∈ [0, 1].
2. **The keep mask can be triggered by overshoot.** In the delta form there is no hull bound (ED4's (1, −1) example reaches (2, 0)). So κ = 𝟙[|M − W₀| ≥ λ_k] can switch on from superposition alone, with no lived value λ_k from the population. The entry is then held forever, since max(Γ, κ) = 1. In the slot form this cannot happen: the hull guarantees that a crossing needs a lived value at least λ_k away.
3. **The budget does not bound the mask.** n_k gates only the full-share writes σ. Entries that cross λ_k by accumulation are all kept.

**Repair (no state, no line):**
- Make σ **row-level**: σ_p = 𝟙[|V_p − (W₀k̄)_p| ≥ λ_k] · 𝟙[κ_p𝟏 < n_k]. The gain is then scalar per row, and the symmetric argument holds again.
- Define κ by a **top-n_k threshold** per row: κ = 𝟙[|M − W₀| ≥ λ_k] ⊙ 𝟙[rank_j |M − W₀| ≤ n_k]. A top-N threshold is already a named primitive in EE4.
- In the delta form, log the share of kept entries never written at full share. If it is above a pre-registered level, the keep side is reported as slot-form-only for that run.

### Minor objections

- **EE3-m1. Sharper keys and the delta form pull in opposite directions,** and EE3 sets T differently per form (median support 2 for slot, 8 for delta).
  - That is right for each form. But it makes the `write_form` comparison also a key-sharpness comparison.
  - *Repair:* a gate cell with the delta form at support 2. It is cheap, and it separates the two effects.
- **EE3-m2. The keep level compares in raw units** (|M − W₀| ≥ λ_k in SD of the channel), while EE6 draws keep levels as percentiles of each entrant's own single-moment statistic.
  - *Repair:* EE3 states its statistic (single-step |ΔM| on full-share writes) so that EE6's percentile draw maps onto λ_k.

### Expressivity and originality

- **Against Mamba-2:** the same diagonal recurrence class, plus a P × K hetero-associative map in the drive. It holds lived futures, which a vector state cannot bind.
- **Against GSA:** the map write is GSA eq. 6 with the slot gate given by a delayed key and lived values.
- **Against gated cells:** a cell's gates read its state, as here, but there is no binding.

What EE3 adds to the family is **live coupling of two seats every frame** through C̃. EE1's read and EE4's event coupling cannot do that.

---

## EE4: the event-time map, bounded and reaching a minute

### Count, and longer or shorter

**Three:** flow, fast jump and map jump. C̄ is comma-named; Q̃ is a gate matrix.

**The same length as ED5** in one convention (189 against 190). Everything the slot asked for sits in Q̃'s definition, and EE4 says so. **Accepted.**

### Strongest form

Two seats of continuous-time cells that relax, between events, toward a target read from a lived map by the last event's key. That target itself relaxes per cell toward the population map. Four lag groups make the target hold what came at the next event, and 0.5–5 s, 5–30 s and 30–60 s after moments like this one. Each group is written at events under the lived-time mean of the key in force over its window, counted once per lived second.

I re-derived:
- **The flow (1).** The ODE ċ = −δ(c − C₀q − e^{−ετ}(C_i − C₀)q) has the solution C₀q + e^{−δτ}(c_i − C₀q) + δ ∫₀^τ e^{−δ(τ−s)}e^{−εs} ds · (C_i − C₀)q. The integral is (e^{−ετ} − e^{−δτ})/(δ − ε) = τe^{−ετ}φ((δ − ε)τ). ✓
- **The convex write.** C_dj ← (1 − g)C̄_dj + g v_d with g = ῑφ q̂(1 − κ) ∈ [0, 1] and C̄ a convex mix of C and C₀. So C_dj ∈ [min(C₀, −1), max(C₀, 1)] at any ε, gap, clock, spread or length. ✓
- **The K = 1 nesting:** C_{i+1} = C₀ + (1 − ῑ)e^{−ετ}(C_i − C₀) + ῑ(z − C₀), which is EC4 with f̄ = 1 − ῑ and the value shifted by the rest. ✓ It is stated correctly now. With C₀ = 0 and ε = 0 it is Mei–Eisner with coupled target gates. ✓
- **The value reads x̃ and log τ only,** so the map's content no longer passes through its own read. This answers CCED1's ED5-S1 at the root, not only by the bound.

### Serious objection

**EE4-S1. The far groups' keys are means of many sparse keys, so the slot write becomes the smoother CCED1 warned about, exactly where the reach was added.**
- Group 2's key is the time-mean of the key in force over 25 s, and group 3's over 30 s. At ~14 events/s, that mean pools hundreds of sparse keys. Its support is the union of their supports, likely tens of slots.
- With q̂ = q̄/‖q̄‖∞, the dominant slot moves by ῑφ, and every other slot in the union moves by its share toward the same v.
- The far groups' entries therefore converge to near-common averages over large slot unions. The recall of group 3 is close to a population-level mean, whatever the present key.
- EE4 §1.4 states the no-superposition limit and sharpens the *present* key's T. But the pooled far keys are not sparse even when every present key is.

**Repair (no line, keeps ED1's contract that keys come from stored logits):**
- Pool the **logits**, not the keys: q̄_h = sparsemax(ℓ̄_h/T_h), where ℓ̄_h is the lived-time mean of the stored logits over window h (still a difference of prefix sums) and T_h is a learned temperature per group.
- Support is then set by the learned T_h, not by the window's length.
- Keep the key-mean form as the arm `lag_pool = keys`, and log the support per group.

### Minor objections

- **EE4-m1. The value is weighted by the interval before its event, not the time it was in force.**
  - The write at event i + 1 carries v_{i+1} with φ_h ∝ τ_{i+1}, the interval *before* the event. Over a window, a slot therefore holds Σ_i τ_i v_i/Σ τ_i: each event's content weighted by the time *preceding* it.
  - If "what came a_h–b_h s after" means the content in force over that span, each content should be weighted by its own duration τ_{i+2} (an inspection-paradox bias for bursty events).
  - *Repair:* an arm `value_time = in_force`, which writes v_i at event i + 1 with φ from τ_{i+1}, lagging group 0's value by one event. Or state that the map holds event-rate-weighted content and that this is intended.
- **EE4-m2. Group 0 counts events, not seconds** (φ_0 = 1). Its effective write rate per lived second rises with the event rate, and the event rate depends on the tokeniser's unit rate (EE4 §7.1 measures three).
  - *Repair:* group 0 under the same clock with w_0 set to the median inter-event interval at the measured rate, as the arm `evidence_clock_0 = seconds`. Then the comparison across tokeniser rates is not confounded.

### Expressivity and originality

| Family | Against EE4 |
|---|---|
| Point processes | Mei–Eisner's CT-LSTM relaxes toward a target set by the last event. Here the target is retrieved from a content-addressed, lived, four-horizon map. The intensity head is theirs. Neural jump ODEs and SDEs (Jia and Benson 2019) jump a latent vector, not an association. |
| Attention | Transformer Hawkes processes attend over event histories and keep no bounded lasting map. |
| SSMs | EE4's flow is an exact non-uniform-step SSM with a state-dependent target. |
| Gated cells | Gated cells are EE4 at K = 1. |
| Memory networks | Its map is GSA-type with delayed keys. |

**Bold and new:** event time and a minute-long lived map in one three-line continuous-time operation, with a hull bound.

---

## EE5: two towers, delta values over a counting coverage

### Count, and longer or shorter

**Three as stated, four by the convention's letter.**
- Line (2) assigns one matrix M = [V; nᵀ] in one line, but its two row groups are updated by two different rules: a rank-one delta step on V and a per-column convex step on n. They also have two gains and two rates (κ_V, κ_n).
- Under "a line that assigns two stored state variables counts twice", that is two assignments.
- In ED6 the normaliser row shared the value rows' rule, so one matrix was one variable. Here it is not.

**Lines about 25 % longer than ED6**, line (2) about 60 % longer, as EE5 reports.

### Strongest form

Two weight-tied towers with an exact 30-s window under a Forgetting-Transformer clock. Beyond the window, a lasting memory is written at eviction by a learned gate:
- **value rows** take the Widrow–Hoff correction toward what followed;
- **a coverage row** counts, convexly and per evidence-clocked second, how often each address has been written.

The coverage gives the memory its mass inside attention's normaliser, so the memory weighs in by familiarity, bounded by e^ω at any age.

I re-derived:
- **The GDN split.** With D = V − V₀ and V̄ − V₀ = αD: D_t = αD(I − βââᵀ) + β(v − V₀â)âᵀ, which is Gated DeltaNet eq. 10 with value v − V₀â. ✓ (eq. 10 read in the original: S_t = S_{t−1}(α_t(I − β_t k_t k_tᵀ)) + β_t v_t k_tᵀ, with L2-normalised q and k.)
- **The coverage.** n_j ← n̄_j(1 − β^n a_j) + β^n a_j, with a_j ≤ 1, β^n ≤ 1 and n̄ a convex mix of n and n₀ ∈ (0, 1). So n ∈ [n₀, 1]. ✓
- **The denominator** of (1) is at least e^ω min n₀ > 0, since φ is on the simplex. ✓
- **W = 0 with one stream** gives o = Vâ(q), because the masses cancel: GDN on Hedgehog features. ✓
- β = w e^{F_t − F_{t−W}} γ ∈ [0, 1], so I − βââᵀ has eigenvalues in [0, 1]. ✓

### Serious objection

**EE5-S1. Line (2) hides a second update rule.** A critic counting strictly gets four assignments: o, V, n, F. The rule says "count them honestly: no hidden sub-equations".

**Repair (keeps three, and is more honest):**
- Line (3), F_t = F_{t−1} − (1 − g)δt softplus(·) − g(…), is a **linear recurrence of a gate with no state feedback**: a cumulative sum of a projection. Rule 1 lists "a linear recurrence" as a standard primitive, and EE5's own primitive list includes "a cumulative sum".
- So F moves to the where-list (as the Forgetting Transformer itself writes it), and the three lines become:
  - (1) the read;
  - (2) the value rows' delta step;
  - (3) the coverage row's convex count.
- The masks disappear, and the count is strict.

### Minor objections

- **EE5-m1. The memory's mean is unbounded while its mass is bounded,** so one well-covered address with a bad interpolant (14‖v‖ at key cosine 0.99) gets full weight e^ω.
  - EE5's guards (decay, logging, the slot arm) are right but passive.
  - *Repair:* the join of §7 (coverage as a diagonal precision of the value step, with Longhorn's and KDN's normalised gain). It shrinks steps on well-covered addresses and keeps the step's eigenvalues in [0, 1), with no line added.
- **EE5-m2. The coverage counts writes, not confirmations,** and EE5 says so plainly. Under the join, a write that agrees moves V little, and the count still rises. That is the slot-form-C behaviour (EE1) carried to a delta memory. A per-address confirmation count would still need a response to the error, which stays out (a fourth line).

### Expressivity and originality

| Family | Against EE5 |
|---|---|
| Infini-attention | Its z is EE5's coverage written additively with gain 1 and no clock. EE5 is that model with z bounded and counting. |
| Schlag et al. | Their additive normaliser "always grows with the number of steps, and may result in instability", which EE5 answers by convexity, not sum normalisation. |
| FoX, GDN | Nested at W = ∞ and W = 0. |
| Attention, linear attention | It is the bridge between them. |
| Point processes | Cross-referenced to EE4's head, not built in. |

**What EE5 adds:** a principled split of a delta memory's *mean* (corrected) from its *mass* (counted). No cited source has it.

---

## EE6: harness v4

**Exempt from the three-equation rule.** I check only its mathematics and its fidelity to EE1–EE5. CCEE2 and CCEE3 judge sufficiency and fairness.

### Serious objection

**EE6-S1. "Dilute at ℓ" is not one setting across entrants** (finding 4).
- EE6 §2.2 maps a fixed level ℓ to ν = ℓ² for every entrant that has a learned weight. That is the Student-t score weight (ν + 1)/(ν + ε̃²), which is **redescending**:
  - the influence ε̃ · w peaks at ε̃ = √ν = ℓ with value (ν + 1)/(2√ν) ≈ ℓ/2;
  - it tends to 0 as ε̃ → ∞.
  - At "dilute 4", a 40-SD moment counts about 0.1 of an ordinary one in EE2 and EE3.
- EE1 uses the **Huber** factor ℓ/max(|z|, ℓ) at the same level, under which the influence is capped at ℓ and never falls. EE2 applies both.
- So at one sampled level the entrants do different things: discard in EE3, cap in EE1, both in EE2. Rule 3's "level-dependent" reading is then confounded with the function. This is the singular evening, the row where the operator's meaning matters most.

**Repair:**
- One function per level for every entrant: the **Huber cap at fixed levels** (the meaning of "an influence bound at ℓ") and the **Student-t weight only at "learned"**.
- Or, if the redescending form is wanted, make it a separate, labelled level (`discard at ℓ`) sampled for all entrants.
- In both cases the row-compliance test checks the function, not only "off".

### Minor objections

- **EE6-m1. Several [assumed] cells do not match the EE files:**
  - EE2's gain is the joint G, not scalar (EE6 §1.1).
  - EE3's default is per-seat maps (`maps = two`), not one shared map (A1). So `partner_drain`'s object in EE3 is his seat's map, as EE6 §2.7 allows.
  - EE1 has a keep level at (κ, n) inside ς (EE1 §where-list, §7.3), so "EE1: none" in §2.3 is wrong.
  - EE4 has a keep mask κ (top-N over slot-groups) and EE5 has reserved keep columns, so "EE4: none" and "EE5: none" in §2.3 and A4 are wrong.
  - *Repair:* re-read the five files and fill §2.3 from them. The percentile draw needs each entrant's statistic (EE3-m2).
- **EE6-m2. "Cap ℓ" in the ν = ℓ² map is half-strength.** The peak influence is about ℓ/2, not ℓ. *Repair:* if EE6-S1's first option is not taken, use ν = 4ℓ², so that the peak influence is about ℓ. Its argument √ν then falls at 2ℓ, which matches the ±2ℓ data clip.

---

## 7. Joins and special cases (each at most three equations)

1. **EE2 ⊃ EE1-C.** EE2 with the store off is EE1-C once EE2-S1 is repaired: same lines, J = 2. EE2 is a store *flag* on EE1's setting C. Accepted, and recommended as the code path.
2. **EE3's map = EE1's arm** (`second = size`, τ = 0, `write_form = slot`) with per-seat maps, read by an SSM instead of the harness head. EE3 is "EE1's slot arm plus a recurrent reader".
3. **EE4 at K = 1** is EC4 with tied target gates. With `fast_cells = off` it is a GSA-type event-time slot memory. Its A8 (J-E) is EE1 written only at events.
4. **EE5 at W = 0** is two Gated DeltaNets mixed by coverage. EE1's GDN-γ is GDN on delayed per-row keys. The `write_form` flag is the same in EE1, EE3 and EE5, so "slot against delta" can be asked identically in three architectures, as EE5 notes.
5. **New join, "EE5-K": coverage as precision.** In EE5's value step, replace β(V̄â − v)âᵀ by β(V̄â − v)(â ⊘ n̄)ᵀ / (1 + β âᵀ(â ⊘ n̄)).
   - That is the diagonal-precision delta step (KDN eq. 25 with P = diag(1/n̄)), normalised as Longhorn's eq. 6 normalises its gain.
   - In the n̄-metric, the error map I − ε â âᵀdiag(1/n̄) has eigenvalues in [0, 1).
   - Well-covered addresses move little, new addresses move a lot. This is evidence-weighted writing with the precision bounded in [n₀, 1] by the convex count.
   - It needs no new state, and it stays three lines under EE5-S1's repair: read, V with the n-weighted gain, n.
   - **It is the delta-memory analogue of EE1's C/slot,** and it answers EE5-m1.
6. **Not joinable within three:** size and certainty together (M, S, Λ, read); EE3 or EE4 with a certainty line (e, z, M, Λ or flow, jump, C, Λ); EE2 with EE1's setting S as the main line (A8 is the arm). Each takes four assignments.

---

## 8. Most promising, boldest, and training on the home desktop

**Most promising: EE1.**
- Every identity re-derives.
- Its slot form of setting C is an evidence-conserving, per-association certainty whose plain read is exact along a recurring key. That is the first certainty in the search that does not drift on the read, once EE1-S1's default is set.
- It contains GDN, EB1, EC6 and ED4's map by flags, and EE2 is a flag on it.

**Boldest: EE4.**
- Event time, two seats and a lived map reaching a minute, in three provably bounded lines.
- Its claim that a continuous-time state relaxing toward content-retrieved lived expectations beats frame-clocked maps is the riskiest claim in the round and the most informative if true.

**For the home desktop** (from all rounds since EA; GPU-hours from EE6 §6 and the EE files, not measured):

| Pick | What runs | GPU-hours |
|---|---|---|
| **1. EE1** (with ED2's lines as setting C) | S; C-delta (`read_corr = lived`); **C-slot (`read_corr = none`)**; the better GDN-λ/γ; GDN-κ; EB1 arm | about 40 (EE6's 8.4–14.2 full-run figure plus one C-slot run, seeds and long runs) |
| **2. EE2, reduced** | A0, A1′, A4 and R-off; A2 is shared with EE1 | about 25 |
| **3. EE5**, with the EE5-K join as its main arm and the published form as its nesting arm | N-window, N-lin and N-additive | about 15 |

- **Total about 90–100 GPU-hours** (about 4 days), close to EE6's central 95.
- **Second wave:** EE3 (with EE3-S1's row-level σ), then EE4 (with logit-pooled far keys), about 20–30 more.
- **Why EE5 over EE3 for the third slot, on this angle:**
  - EE5 nests GDN and FoX in the attention family that the general baselines represent, so its margin is the cleanest test of "a lasting memory beyond a window".
  - Its kernels exist (EE6 runs it first as the harness check).
  - EE3's map duplicates EE1's slot arm.
  - CCEE2's cost view may reverse this, and EE6's rule 8 fallback is fair.

---

## 9. Slots for round EF (a widening round)

**Fields used so far:** continuous-time point processes; full-duplex dialogue models; adaptive filtering and continual learning.
**Proposed but unused:** tag-and-capture; online Koopman operators; path signatures.

The new fields proposed here are:
- **reinforcement learning's temporal-difference and γ-models** (bootstrapped multi-horizon prediction);
- **Bayesian online changepoint detection** (run-length posteriors);
- **vector-symbolic architectures and holographic reduced representations** (binding by circular convolution);
- **dynamic neural field theory** (Amari and Schöner fields with lateral interaction), as an alternate;
- **coupled-oscillator and interpersonal-synchrony models** from social neuroscience, as an alternate.

### If EF starts before 2026-12-23 03:00 KST (6 designers, 3 critics; four from new fields)

| Slot | Kind | What |
|---|---|---|
| EF1 | deepen | **EE1 + EE2 as one frozen code base:** EE1-S1 (`read_corr` per write form), EE1-m1/m2, EE2-S1 (one ς, one ω, one read), EE2-m1 (ν_d ≥ 1), and replay on gap steps a function of the gap length. Unit tests pin A2 ≡ EE1-C and C/slot's exact read. |
| EF2 | deepen | **EE5-K:** EE5 with F as a cumulative-sum primitive, lines (V, n, read), the coverage-preconditioned normalised delta step. Its nesting to KDN's diagonal step and GDN stated and tested. |
| EF3 | new field: TD learning and γ-models | A map of lived futures learned by **bootstrapping** (TD(λ) targets r + γMk′) instead of the Monte-Carlo late writes. It reaches beyond 60 s with no longer ring, and the horizon is learned. In three lines, on EE1's layout, with the lived write as the λ = 1 nesting. |
| EF4 | new field: Bayesian online changepoint detection | State as a run-length posterior over "how long the present regime has held", with per-run-length sufficient statistics. What lasts is decided by the posterior over change, not by size or certainty. Written short (a truncated run-length vector, a hazard head, a predictive mixture), learned end to end. |
| EF5 | new field: vector-symbolic architectures and HRR | Binding of context and lived future by circular convolution in one superposed vector per seat. It reads by unbinding, and capacity and crosstalk follow from the dimension. It is a fixed-size alternative to the P × K map, with no slots and no keys on a simplex. |
| EF6 | from the unused list: online Koopman operators | A learned lifting in which the dyad's evolution is linear, with the operator itself updated online (DMD-style rank-one corrections). What she learns of him is a change of operator, not a change of state. |

**Alternates for EF5 and EF6:** path signatures (the state as a truncated signature of the two-person path, with a learned linear read); tag-and-capture (writes tagged at once and captured later by a learned second signal); dynamic neural fields; coupled oscillators.

### If EF starts after 2026-12-23 03:00 KST (2 designers, 1 critic; at least one new field)

| Slot | Kind | What |
|---|---|---|
| EF1 | deepen | EE1 + EE2 as one frozen code base, with the repairs listed for EF1 above. |
| EF2 | new field: TD learning and γ-models | A bootstrapped multi-horizon map on EE1's layout, in three lines. Lived writes are its λ = 1 nesting, so it trains in EF1's code. |

**The one critic** covers mathematics and the goal together, with CCED3's standing checklist.

---

## 10. Sources

**Read in the original for this review:**
- Liu, B. et al. 2024. *Longhorn: State Space Models are Amortized Online Learners.* arXiv 2407.14207 (HTML v5, eqs. 5–7, Algorithm 1). https://arxiv.org/html/2407.14207v5
- Yang, S., Kautz, J., Hatamizadeh, A. *Gated Delta Networks: Improving Mamba2 with Delta Rule.* arXiv 2412.06464 (HTML v3, eq. 10; L2-normalised q and k). https://arxiv.org/html/2412.06464v3
- Bui, N., Huang, T., Ying, R. 2026. *Kalman Delta Networks: Uncertainty-aware Associative Memory.* arXiv 2609.07816 (eqs. 5–7, 10–26: dense key-space covariance shared over values; diagonal per key channel with a reverse-KL projection; information scaling μ, best at μ = d_k). https://arxiv.org/html/2609.07816
- Shaj, V. et al. 2026. *Kalman Linear Attention: Parallel Bayesian Filtering for Efficient Language Modelling and State Tracking.* arXiv 2602.10743; ICML 2026 (information form; precision recursion as a Möbius map; §4.3 as a precision-weighted least-squares step), as indexed. https://arxiv.org/abs/2602.10743

**As read by CCED1 and the designers, and checked where a claim turns on them:**
- Gated Slot Attention (arXiv 2409.07146, eq. 6).
- Schlag, Irie, Schmidhuber 2021 (arXiv 2102.11174, eqs. 20–29).
- Infini-attention (eqs. 7–10).
- Mei and Eisner 2017 (arXiv 1612.09328, eqs. 5–8).
- Agamennoni, Nieto, Nebot 2012, and the Särkkä-group VB Student-t filter.
- Opper 1998; Minka 2001 (assumed-density filtering).
- Martins and Astudillo 2016 (sparsemax).
- Jia and Benson 2019 (neural jump SDEs), by name only.

**Private algebra checks:** /tmp/claude-0/CCEE1/chk.py. They are not evidence.
