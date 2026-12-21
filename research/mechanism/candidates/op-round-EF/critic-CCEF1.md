# Critic CCEF1, round EF: mathematics and depth

Critic CCEF1, 2026-12-21. This review covers EF1–EF6 against op-round-EF/00-brief.md (its Critique section followed as written), the operator decision of 2026-12-21 (at most three equations; learned, not derived; trained end to end on real interaction data; no named situations or behaviours; every objection with a repair), Report 130 and the round-EE files (EE1, EE2, EE5 and critics CCEE1–3).

**My angle.** I re-derive each design's equations, check the claimed identities and nestings, and compare what each operation can represent with attention, SSMs, linear attention and fast weights, gated cells, memory networks, Kalman/Bayesian fast weights, latent-cause and changepoint models, volatility filters, and TD and successor models.

**Method and limits.**
- Every identity marked ✓ below was re-derived by hand in this review. I ran no code, no simulation and no training, and opened no data.
- Primary sources: I tried to re-read Mathys et al. 2014 in the original; its volatility equations render only as images. **The HGF level-3 update used in §EF5 is therefore quoted from memory** (Mathys et al. 2011: Δμ₃ = (κ/2)σ₃w₂δ₂, w₂ = e^{κμ₃+ω}π̂₂, δ₂ = (σ₂ + (μ₂ − μ̂₂)²)π̂₂ − 1). It agrees with the verbal description the page does give ("observed over predicted uncertainty"). Longhorn and Kalman Delta Networks are taken as CCEE1 and EF2 read them in the original. Every other source is as the designers cite it, and I checked each claim that turns on one.
- **Counting convention:** CCEB1's, as kept by CCEC1, CCED1 and CCEE1, with one clarification I state and apply in §EF4.
  - One linear map followed by one named primitive is a projection.
  - A stated MLP, convolution, cumulative sum or ring buffer is a primitive.
  - A recurrence, or a selection that changes state, is an equation.
  - A line that assigns two stored state variables **by two rules** counts twice.
  - Underbraced sub-expressions that are not stored are accepted.
- Token counts are the designers' own, each in its own convention. I compare only within a convention.

---

## Equation count (first check) and longer or shorter

| Design | Count | Against | Lines: longer or shorter | Serious | Minor | Out? |
|---|---|---|---|---|---|---|
| **EF1** map code base, final | **3 per setting, write form and flag** (M, S or Λ, read) | EE1 (store off); EE2 (store on) | **Store off: identical to EE1** (S, C, S/slot 0 %; C/slot +1 %, the accent on Ǎ). **Store on: +22 % to +31 % over EE1**, all of it line (3)'s mixture, which is EE2's read. Ratios re-checked: 224/180, 245/201, 196/152, 196/150. The displayed line (3) *is* the store-on line, so the code base's own length is the store-on figure. The where-list is 4 items longer. | 1 | 4 | no |
| **EF2** coverage as precision (EE5-K) | **3, strict** (o, V, n). The clock is a cumulative sum in the definitions. | EE5 | **Displayed lines 10 % shorter** (283 against 316). **Lines plus the moved clock 16 % longer** (367). The memory proper goes from 115 to 166 tokens: the KDN denominator plus the honest split into two lines. | 1 | 3 | no |
| **EF3** harness v5 | exempt (specification) | v4 | — | 0 | 2 | — |
| **EF4** a new cause instead of overwriting | **3** (ruling below: line (2) is one rule on stacked natural parameters) | EE1-C/slot (shortest covering) | **+19 %** (124 against 104 tokens), and +4 % against EE1-C/delta. All of the growth is line (1); line (2) is half the length of the two lines it replaces. | 1 | 3 | no |
| **EF5** changeability as state | **3** (M, A, read). The heads ω, μ, u are t − 1 caches. | EE1-C/slot | **+13 % to +27 %**: 117 against EE1's own 104, or against EF5's hand count of 92. EF5 states 13–25 %, but 117/92 = 1.27. All of the growth is line (2). | 2 | 2 | no |
| **EF6** TD map of discounted futures | **3** (M, V, read) | EE1-C/slot | **+8 %** (116 against 107) in EF6's convention, about +12 % against EE1's own 104. The where-list is much shorter (no ring, schedule, φ, ω, ē, ψ). | 1 | 3 | no |

- **None is out.** Every serious objection below has a repair that adds no line.
- **Most promising: EF1.** Every identity re-derives, and its two remaining defects are numerical, with closed-form repairs.
- **Boldest: EF4.** It changes *what the state can represent* (keeping an old association intact beside a new one), and it nests EE1-C/slot exactly in natural parameters.

**Findings derived in this review** (each in its section):
1. **EF1's certainty line (2C) still divides by a subtraction**, 1 − Σ̄ diag(AᵀGA), clamped at 10⁻⁶. That is the cancellation the determinant repair removed, moved one line down. It has an always-positive, additive form (§EF1-S1).
2. **EF1's `kalman_joint` takes √π under autograd.** Its gradient is infinite at π = 0, which is common (empty replay rows, m = 0), so the file's own T23 fails as written. Push-through gives a square-root-free form (§EF1-m1).
3. **EF2's distinction from KDN is misstated.** KDN's precision is *not* unbounded when its process noise is positive: n_t ≤ 1/ω_n + μ′μβ. EF2's convex count is also not the posterior precision its own gain assumes. The KDN arm is the self-consistent one (§EF2-S1).
4. **EF4 files each bin of one moment separately**, so one moment's futures can land in seven different causes, and the context-only read is no longer the mixture's posterior predictive. A sequential prior carried in the ring repairs this (§EF4-S1). Its T2 nesting is exact only with one closing per bin (§EF4-m1).
5. **EF5's volatility rule drops the HGF's precision weighting.** At the steady state, HGF's δ₂ = κ(Z² − 1) and w₂ = κ, so HGF's step is ∝ κ²(Z² − 1); EF5's is ∝ (Z² − 1) (§EF5-S1). Its gain also uses the frame interval where the association's own observation interval belongs (§EF5-S2).
6. **EF6 normalises surprise by the return variance V**, but the TD error's variance is (1 − γ²)V at stationarity. On its slowest row (τ = 410 s) that is a factor of about 2,000, so dilute and keep never bind there (§EF6-S1). Its variance read *over*states, not understates, when A(τ) has mixed signs, so the decoder cannot correct it (§EF6-m2).

---

## EF1: the map code base, final

### Count, and longer or shorter

- **Three display lines and three assignments in every setting, write form and flag.**
  - ℍ (the held mask) is a comparison of the state with a level and a rank. It assigns nothing and is recomputed each step.
  - By the letter of "a selection that changes state", ℍ is borderline. The sparsemax keys and EE2's store eviction are the same class, and both were accepted in rounds EC–EE. **I keep the precedent: 3.**
- **The length claims are confirmed:** +1 % for C/slot with the store off; +22–31 % with the store on.
- **One clarification for the record:** the displayed line (3) is the store-on line. The "identical to EE1" figures are the line specialised at 𝓡 = ∅.
  - Both figures are honest once labelled.
  - The code base's own length is the store-on one. The store-off arm's length is EE1's.

### Strongest form

**One code base, four exact three-line operations at equal state.** Size or certainty decides what lasts; delta or slot decides how a write lands. A store, a hold side and a write context are flags that change only definitions. I re-derived the following.

- **(1C)/(2C) for any J.** With B = 𝐀 diag(Σ̄) 𝐀ᵀ:
  - G = Π(I + BΠ)⁻¹ = (Π⁻¹ + B)⁻¹ ✓.
  - Posterior covariance diagonal: Σ̄_j(1 − Σ̄_j a_jᵀGa_j), so the marginal precision is Λ̄_j/(1 − Σ̄_j a_jᵀGa_j) ✓.
- **The determinant at J = 2.** det(I + BΠ) = (1 + B₀₀π₀)(1 + B₁₁π₁) − B₀₁²π₀π₁ = 1 + B₀₀π₀ + B₁₁π₁ + π₀π₁(B₀₀B₁₁ − B₀₁²).
  - The bracket is ≥ 0 because B is PSD, so det ≥ 1 ✓.
  - The `clamp_min(0)` on the bracket is the right floating-point guard.
- **Cholesky for J > 2.** With C = Π^½, (I + CBC)C = C(I + BCC), hence Π(I + BΠ)⁻¹ = C(I + CBC)⁻¹C ✓. Every eigenvalue of I + CBC is ≥ 1 ✓.
- **Hold through zero prior variance.** Σ̄ = 0 on held entries removes them from B and from the mean step. The innovation uses the unmasked A, so held entries enter as known constants ✓. With ρ = 1 on held entries, Λ̄ = Λ and M̄ = M there ✓. (2C) returns Λ̄ on held entries ✓.
- **No reflection in S with J writers and hold.** I checked that the size-setting update stays free of reflection.
  - The unheld Jacobian is I − Σ_i β^i D k̂_i k_iᵀ D with k̂ = k/‖k‖∞.
  - Each term is symmetric PSD with norm ≤ β^i‖Dk_i‖²₂/‖k_i‖∞ ≤ β^i, because on the simplex Σk_j² ≤ max_j k_j.
  - With β ← β/max(1, Σβ) applied after ς and after the keep transform, the eigenvalues lie in [0, 1] ✓.
  - The slot form is then a convex mix (Σh ≤ Σβ ≤ 1) ✓.
  - The normalisation binds only at keep. Without keep, the late gains are (1 − e^{…}) × softmax over seats, which sums to at most 1. So the store-off S arm is unchanged wherever EE1 was already correct.
- **C/slot needs no read correction** (CCEE1's EE1-S1, now applied) ✓.
- **The certainty ceiling.**
  - Per entry, the increment is x_j = a_jᵀ(Π⁻¹ + B_{−j})⁻¹a_j ≤ Σ_i π_i a_ij² ≤ Σ_i π_i (finding below).
  - Late writers give ≤ 2π_max. Replays give ≤ 2/ω_min (one evidence clock per seat order).
  - Forgetting gives the stated bound ✓.
- **Store-off identity.** With 𝓡 = ∅ the read softmax is over one item and equals 1, so o = Mk, v = Σ̂₀ and κ̄ = 0 ✓. J = 2 then gives EE1's lines.
  - Because the store arm and the store-off arm are now one code path, **EE2-A2 ≡ EF1-C holds by construction**. T27's first half ("store on with an empty store equals store off, bit for bit") is the real content of the identity.

**Against the originals.** CCEE1's placement stands, with one addition.
- **(1C) for J writers** is Longhorn's proximal step (eq. 5) in a carried diagonal metric, solved jointly.
- **(2C)** is the forward-KL (moment-matched) marginal. KDN eq. 17 uses the reverse-KL, mean-field one.
- **The addition: (2C)'s increment is the exact leave-one-out precision gain.** Neither KDN nor KLA has it in closed form for several simultaneous writers.

### Serious objection

**EF1-S1. (2C) reintroduces the cancellation that the determinant repair removed.**
- `cert_write` returns `Lb / (1 − Sb·q).clamp_min(1e-6)`, where q = diag(AᵀGA).
- For a well-observed entry, Σ̄_j a_jᵀGa_j → 1.
  - Example: one writer, one-hot key, πΣ̄ = 10⁶ (keep n at `off`, where ω_min = 10⁻⁶).
  - The exact value is 1 − 10⁶/(1 + 10⁶) ≈ 10⁻⁶.
  - In fp32 (ε ≈ 6·10⁻⁸) it carries a relative error of order 6 %. At keep n > 1 it falls below the clamp.
- At the clamp, Λ is silently wrong by the clamped factor. T26 checks only Λ ≥ Λ̄, which the clamp guarantees.
- In setting C, Λ is the whole content of the setting (what lasts, the read spread, the store's map score). A silent error there is serious even if rare. The clamp share is logged, but a log is not a repair.

**Repair (no line added): (2C) in its always-positive, additive form.**
- Let u_k = Σ̄_k^½ Π^½ a_k (a J-vector per slot k), and let C = I + Σ_k u_k u_kᵀ = I + Π^½BΠ^½.
- Write C = C_{−j} + u_j u_jᵀ. Sherman–Morrison gives u_jᵀC⁻¹u_j = x_j/(1 + x_j), with x_j = u_jᵀ C_{−j}⁻¹ u_j ≥ 0.
- So 1 − Σ̄_j a_jᵀGa_j = 1/(1 + x_j), and on unheld entries (Λ̄_jΣ̄_j = 1):

  **Λ_t,j = Λ̄_j + v_jᵀ (I + Π^½ B_{−j} Π^½)⁻¹ v_j, with v_j = Π^½ a_j.**

- This is an exact, additive, never-cancelling increment: the leave-one-out precision gain. On held entries, v_j = 0, so the increment is 0 ✓.
- **At J = 2:** I + Π^½B_{−j}Π^½ is a 2 × 2 matrix with determinant ≥ 1, written in the same closed form as `kalman2` with B_{−j} = B − Σ̄_j a_j a_jᵀ. Each B_{−j} entry should be accumulated over k ≠ j, not subtracted, to keep the form positive.
- **Cost:** one 2 × 2 solve per touched (row, slot). With support ~8 slots (delta), that is about 8× `kalman2`'s per-row solve on the touched entries only. That is under 0.3 M multiply-adds per frame.
- **For J = 10 (store on):** keep the subtraction form, but compute q in fp64 inside `kalman_joint`. Gate on the logged clamp share being exactly 0.
- **Add T26′:** the additive form equals the subtraction form in fp64 to 10⁻¹², and stays finite and exact in fp32 at πΣ̄ up to 10⁸.

### Minor objections

- **EF1-m1. `kalman_joint` differentiates √π at π = 0.**
  - s = π^½ has derivative 1/(2√π) = ∞ at 0. Any upstream gradient then gives ∞ or 0·∞ = NaN.
  - π = 0 is routine: empty replay rows, m = 0 on the other seat's map, nothing closing, gap steps. T23 lists "π = 0" and would fail as the code stands.
  - *Repair (exact, square-root-free):* (I + ΠB)Π = Π(I + BΠ), so G = (I + ΠB)⁻¹Π. Solve with `torch.linalg.solve(I + Π·B, diag(π))`.
    - The eigenvalues of ΠB equal those of Π^½BΠ^½, which are ≥ 0, so I + ΠB is nonsingular with determinant ≥ 1.
    - Symmetrise G afterwards.
- **EF1-m2. "One exact Kalman step" holds for the late writers; with replay it is a power-posterior evidence count.**
  - A replayed record re-observes a moment the map has already absorbed.
  - Treating it as an independent observation makes Λ a tempered (power) likelihood count, not a posterior precision. The drift weight d is the data-reuse discount.
  - The read's softmax also lets the same moment speak twice: once through its record, once through the map it was written into.
  - *Repair:* state the identity for 𝒲 = late writers. Name the replay part "power-likelihood evidence at weight ς_R d". Add the read's double count to the A4/A0 comparison's interpretation. No line changes.
- **EF1-m3. Two thresholds share one symbol.**
  - ℍ compares |M − W₀| (feature SD units) with κ_k. The keep criterion compares |z| (a normalised surprise) with κ_k.
  - ℍ is also a ratchet. A held entry has unit forgetting and receives no write, so it stays held until a larger deviation in its row displaces it under the top-n_k cap.
  - *Repair:* name the hold level κ_h, with its own code in u. State in §7 that held entries are permanent up to displacement (the operator's choice, not decided here).
- **EF1-m4. The ℓ draw disagrees with harness v5.** EF1 §5.1 draws off 0.25, learned 0.15 and 8/4/2 at 0.2 each. EF3 §0(1) fixes equal shares across the five levels. *Repair:* EF3 binds; use 0.2 each.

### Expressivity and originality

The CCEE1 table for EE1 and EE2 holds unchanged. The new pieces are:
- **The hold side as zero prior variance:** an exact "known constant" conditioning. No slot memory in the record (NTM, DNC, GSA) has an exact form of this; DNC's free gates erase, they do not hold.
- **One write function for J observations:** a batch Kalman step in a per-association metric with exact marginal precisions.
- **A cache of lived futures:** against attention, the store is a KV cache whose values are lived futures, read in competition with a consolidated item.

What it cannot do is unchanged: exact recall of one moment from the map (the Zoology bound); intensities in continuous time.

---

## EF2: two towers whose coverage is certainty (EE5-K)

### Count, and longer or shorter

- **Three, strict:** o, V and n, each its own line. The clock is a cumulative sum, which Rule 1 names as a primitive and the Forgetting Transformer writes the same way.
- EE5's "two rules in one line" (CCEE1 EE5-S1) is gone.
- **Length:** display −10 %; with the clock +16 %; the memory proper +44 % (115 → 166).
- **Ruling: shorter in display, longer in substance.** The growth is the KDN denominator (~25 tokens) and the honest split of V and n. Both were asked for.

### Strongest form

EE5's two weight-tied towers, with the memory's correcting write preconditioned by its own coverage, so familiar addresses move little and fresh ones a lot. I re-derived:
- **KDN eq. 12 with p̂ = 1/n̄ and r = 1/(μβ):** κ = μβ(â ⊘ n̄)/(1 + μβs) ✓.
- **The proximal form.** Stationarity of ‖(V − V̄)N^½‖² + μβ‖Vâ − ṽ‖², with N = diag(n̄), gives V(N + μβââᵀ) = V̄N + μβṽâᵀ. Sherman–Morrison returns line (2) exactly ✓.
- **The spectrum.** The non-unit eigenvalue of I − âκᵀ is 1/(1 + μβs) ∈ (0, 1] ✓.
- **Self-adjointness in the n̄-metric.** (I − âκᵀ)N = N − c ââᵀ, which is symmetric, so the norm is 1 ✓. The written term's norm is ‖κ‖_{n̄} = c√s ≤ 1/√s ≤ 1 ✓.
- **The kernel form.** With D̃ = D N̄^½ and k̃ = â ⊘ √n̄: (I − câ(â⊘n̄)ᵀ)N̄^½ = N̄^½(I − ck̃k̃ᵀ).
  - The decay picks up √(n̄_t/n̄_{t−1}), defined on the *prior* n̄ at both steps ✓.
  - It telescopes ✓. This is a real kernel contribution: a gated delta rule whose per-column gates may exceed 1 but are bounded over any span.
- **n ∈ [n₀, 1]** ✓; **GDN nesting at n₀ ≡ 1** ✓; **the KDN precision-form arm** reproduces eqs. 11, 17 and 21 ✓.

### Serious objection

**EF2-S1. The coverage is not the precision its own gain assumes, and the stated contrast with KDN is wrong.**

1. **Inconsistency.**
   - Line (2) treats n̄ as the prior precision and μβ as the observation precision.
   - After the write, the Gaussian posterior precision along â is n̄ + μβ(â ⊙ â) (KDN eq. 17; the reverse-KL diagonal).
   - Line (3) instead adds β^n a ⊙ (1 − n̄), with β^n = β · min(1, δt/w) · sigmoid(b_n). That is of order β, not μβ, and saturating.
   - At μ = 4 (the initial value), the count understates the gain in certainty by about a factor μ on fresh addresses. It overstates it near saturation, where it stops at 1 while the posterior keeps rising.
   - So "coverage is certainty" holds as a metric (familiarity sets plasticity), not as a filter. The file half-says this in §2.1 ("relative, with μ setting its scale").
2. **The contrast with KDN.** EF2 says KDN's additive precision write is "unbounded above" and keeps the convex count for that reason. But KDN's predict step p̂ = α²p + ω, in precision form 1/(α²/n + ω_n), is **< 1/ω_n for any n**. So the KDN arm satisfies n_t < 1/ω_n + μ′μβ at every step.
   - **It is bounded whenever ω_n > 0.** Its fixed point under steady writing is finite.
   - It is also self-consistent: the precision it stores is the one the gain used.
   - So the convex count's advantages over KDN are boundedness *in [n₀, 1] with a learned floor*, and that it is the same row the read uses as mass. Boundedness as such is not an advantage.

**Repair (no line added):**
- (a) State in §2.1 and §10 that n is a familiarity metric. The coverage-weighted proximal reading (the minimal change in that metric) is exact. The Kalman reading is exact only for the gain, not for line (3).
- (b) Correct §1 and §3: KDN's precision is bounded by 1/ω_n + μ′μβ when ω_n > 0.
- (c) Put **`precision_write = kdn` with ω_n learned (floored)** in the first-wave gate beside the convex count, and decide between them by the gate. One is self-consistent; the other shares its row with the read's mass.
- (d) If the convex count is kept, tie its scale to the gain's: β^n = μβ/(1 + μβ) · min(1, δt/w) in place of β · sigmoid(b_n). The increment then equals the Kalman effective gain β_eff at a fully covered address. This is consistent at both ends of the range and adds no symbol.

### Minor objections

- **EF2-m1. The non-expansion bound needs α < 1, but the reserved columns at λ_k = 1 have α = 1.**
  - *Repair:* state the bound on unreserved columns. On reserved columns, V â = ṽ is exact replacement, so their norm is bounded by the largest flagged ‖ṽ‖.
- **EF2-m2. Keep as μβ = ∞ should not be computed with infinities.**
  - *Repair:* write the limit κ = P̄â/s explicitly in code (a `where` on the flag), and add a unit test that the flagged write gives V â = ṽ to 10⁻¹².
- **EF2-m3. Amplification is reduced, not bounded, as EF2 says.**
  - The ridge formula x/x* ≈ 1/(1 + (1 − α)/(g s_u²)) is the right object.
  - *Repair:* the gate's number should be stated per head as a bound on (1 − α)/(g_min s_u²) at the slow heads, with g_min = μβ_min/(1 + μβ_min). Then it is checkable from the trained parameters alone, without data.

### Expressivity

- **Exactly placed:** EE5 + KDN-diag gain + Longhorn's proximal metric, with a bounded familiarity row shared by the read and the write.
- **Against KDN:** a read mass that is the same row as the precision; a window of exact recent attention; two weight-tied towers.
- **Against Longhorn:** a non-Euclidean metric that is lived state.
- **What it still cannot do** (as it says): tell consistent from contradictory familiarity, because the count has no innovation term.

---

## EF3: harness v5 (exempt)

Not an operation; checked only where it touches the mathematics.

- **EF3-m1.** The ℓ draw (equal shares) disagrees with EF1 §5.1 (see EF1-m4). EF3 binds.
- **EF3-m2.** The **[B1]** cell anticipates CCEE1's recommendation that C/slot be a first-wave arm. EF1 did put C/slot in its full runs, so the trigger moves to phase 3, as EF3 foresaw.
  - The dilute function (Huber in rsqrt form, influence capped at ℓ) matches EF1 and EF6 exactly.
  - It matches EF5 in value (ℓ/max(|Z|, ℓ)), but EF5 squares it in (2), giving min(Z², ℓ²). That is a different function of z on the volatility line. EF3's table should list it as EF5's.
  - *Repair:* one row per entrant naming where ς enters (gain, evidence, or squared in a second line).

---

## EF4: a new cause instead of overwriting

### Count: 3 or 4? Ruling: **3**

- **The issue:** line (2) assigns η = (Λ, H), two halves of a stored tensor.
- **What the convention is for:** "two stored variables count twice" was written to catch **two update rules hidden in one line** (EE5's two row groups at two rates).
- **What line (2) is:** one linear recurrence with one forgetting factor ρ, one input π ⊙ (1, y) and one responsibility a, applied to a stacked state.
  - It is the same device as linear attention's appended normaliser ([S; z] updated by [v; 1]kᵀ), which EF2's read line also uses ([Vâ; 1]).
  - In mean form it is two lines, because M = H/Λ makes the mean update nonlinear.
- **Ruling:** one rule on a stacked natural-parameter state is one equation. **EF4 counts 3.**
- **For fairness of comparison:** EE1-C/slot written in natural parameters would also take two lines. So the token comparison against EE1-C/slot's 104 (124, +19 %) is the right one, and it is reported honestly.
- I add this clarification to the convention: **a line counts once if it is one rule (one gate, one input map) on a stacked state.**

### Strongest form

- **Lines (1) and (2) are one E-step and one M-step per closing** of a finite Dirichlet mixture of conjugate Gaussian causes, with time-decayed counts.
- **A birth is the posterior choosing a column at its prior.** There is no birth move and no threshold.
- **(3) is the mixture's posterior predictive given the present context.**

I re-derived:
- **The nesting in natural parameters.** Λ_tM_t = Λ̄M̄ + ΣπaY. With Λ̄M̄ = ρΛM + (1 − ρ)Λ₀W₀, that is ρH + (1 − ρ)H₀ + ΣπaY. So line (2) ≡ EE1's (1C/slot) + (2C/slot) with the key replaced by the responsibility ✓.
- **Evidence conservation** (Σ_j a_j = 1) ✓ and **the hull bound** (an information-weighted mean of W₀ and the targets) ✓.
- **The prior.** log(ñ_j + α/K) gives P(new) = K_free(α/K)/(N + α) at equal fit ✓. This is the finite symmetric-Dirichlet truncation of the DP (Neal 2000; Ishwaran and Zarepour 2002). It tends to Gershman, Blei and Niv's CRP as K → ∞ ✓.
  - With counts in decayed lived seconds, it is a distance-dependent CRP (Blei and Frazier 2011) with a learned kernel. Gershman et al. 2017 fixed the kernel at 1/Δτ. Worth citing.
- **Bayesian Occam** through −log Λ̃, the predictive-precision normaliser ✓. Small errors revise and large ones file apart, with a learned "sweet spot" between them, as in Gershman et al. 2017.
- **The mixture's spread.** σ² = (Λ⁻¹ + M²)q − (Mq)² = Σ_j q_jΛ_j⁻¹ + Σ_j q_j(M_j − μ)² (the law of total variance) ✓.
  - This is also the "slot_var = mixture" read CCEE1 asked of EE1's slot form (EE1-m3). EF4 is the first design in which the slot form's read matches its model.

### Serious objection

**EF4-S1. A cause is assigned per bin, not per moment, so the read is not the mixture's posterior predictive.**
- `resp` returns a ∈ [B, 2, 7, K]: one responsibility per seat and bin. `scatter` writes each future row with "its own bin's responsibility", and the context rows only with bin 0's.
- So one moment's seven horizons, which close between 0.1 s and 60 s apart, can be filed into seven different causes. Bin 6 of a moment can land in cause j′, whose context rows never received that moment's code.
- In a latent-cause model, one cause generates the whole observation (Gershman, Blei and Niv eq. 2: a partition of trials, not of features). Here the partition is of (moment, bin) pairs.
- **Consequences:**
  1. The read q = a(x̂, O_ctx) weighs causes by context fit. But cause j′'s far rows were written by moments whose contexts went elsewhere, so q · M on far rows is not E[future | context] under any one mixture.
  2. The Occam argument works within a bin but not across bins: a moment can "open a new cause" at bin 6 while revising an old one at bin 0.

**Repair (no line added): a sequential prior carried in the ring.**
- At bin 0, compute a₀ as now and store it with the record. The ring then holds K (or the top 8, sparse) responsibilities per seat: [R, 2, K] bf16, EE1's own ring size.
- At bin h > 0, line (1)'s prior term becomes log(a_{moment,h−1} + ε). This is exact sequential Bayes for one cause per moment: yesterday's posterior is today's prior, with the bin's futures as new evidence.
- Line (1) keeps its form; only the prior argument changes with h. Count ñ only at bin 0, as now.
- Add an arm, `cause_per = bin | moment`, and a unit test: with `moment` on and the likelihood off for h > 0, every bin's a equals a₀.
- This also makes the context-only read q the right posterior predictive.

### Minor objections

- **EF4-m1. T2 ("bit for bit with EE1-C/slot") holds only with one closing per bin.**
  - EF4 pools the closing moments' logits (`rec = Σ w_i [code, ā]`) and then maps once. EE1 pools the maps: Σ_i w_i sparsemax(ℓ_i/T).
  - With C_max = 4 closings, sparsemax(Σ w ℓ) ≠ Σ w sparsemax(ℓ).
  - *Repair:* compute a per closing moment and pool the responsibilities (a = Σ_i w_i a_i). That is also the right mixture semantics (each moment its own cause), at about C_max× line (1)'s cost at closings (+~8 % of the step). T2 then holds exactly.
- **EF4-m2. The read's within-cause spread uses Λ⁻¹, while line (1) uses Λ̃⁻¹ = Λ⁻¹ + ω.**
  - The aleatoric part is left to the decoder, so the model's predictive and its likelihood are not the same distribution.
  - *Repair:* read (Λ̃⁻¹ + M²)q − (Mq)², or state that D_θ carries ω.
- **EF4-m3. Empty causes are not exchangeable draws from one base measure.** Each column has its own learned prototype (W₀_j, Λ₀_j), so "new cause" means choosing among 128 learned prototypes.
  - T9's exchangeability holds jointly with the prototypes, as stated.
  - Capacity is real: when every column has counts, a contradiction must be filed into the least-bad occupied cause.
  - *Repair:* label the prior as a finite Dirichlet mixture with learned prototypes. Log the share of steps with K_free = 0 and the birth mass b at those steps.

### Expressivity and originality

| Family | Can it do what EF4 does? |
|---|---|
| **Attention** | No: it keeps items, not inferred generative causes; nothing is filed apart by misfit. |
| **SSMs, GDN, DeltaNet** | No: one matrix, so a contradiction always overwrites along the key. |
| **NTM, DNC** | DNC's usage-based allocation writes to free slots, but by usage, not by a posterior that weighs fit, counts and certainty. EF4's allocation is inference. |
| **Slot attention, mixture-of-experts** | Responsibility-weighted updates, but no outcome term in the assignment and no counts with births. |
| **Latent-cause models** (Gershman et al. 2010, 2017) | EF4 is their online E/M step made differentiable, with a conjugate per-association M-step, learned temporal kernel, learned prototypes and end-to-end training. Theirs are hand-set per experiment. |
| **BOCPD, MOCA** | EF4's sticky arm approximates a run-length posterior. Exactly, BOCPD needs per-run-length statistics with a reset. EF4 keeps old causes instead of resetting, which BOCPD cannot (it forgets the pre-change regime). |
| **CN-DPM** | Expansion by a DP prior, but over whole networks (experts), not associations, and not inside one recurrent state. |

**What is new, to my knowledge:** a recurrent state whose write chooses, per moment, between revising and opening an association, by an exact conjugate posterior inside a trained network. EE1–EE5 have no such choice; EF5 can only make an association more changeable.

---

## EF5: changeability as state

### Count, and longer or shorter

- **Three:** M, A and the read. The heads ω, μ and u are t − 1 caches (EE1 precedent). The keep side replaces values inside lines (1) and (2).
- **Length:** +13 % to +27 %, all of it in line (2). EF5's stated 13–25 % should read 13–27 %.

### Strongest form

**A per-association local-level Kalman filter whose process noise is lived state.** The gain is the Riccati steady state at that noise. Changeability also sets the OU lifetime and the forecast spread, and it is rewritten by a three-factor volatility rule whose third factor is a learned context signal. I re-derived:

- **The steady-state gain.** With p = Pπ the normalised prior variance and x = qΔtπ, the fixed point gives p²/(1 + p) = x, and κ = p/(1 + p) gives κ²/(1 − κ) = x.
  - Solving κ² + xκ − x = 0 gives κ = 2√x/(√x + √(x + 4)) ✓.
- **The gain's derivative.** From κ² = x(1 − κ): xκ′ = κ(1 − κ)/(2 − κ) ✓.
- **Unit mean square of Z.** s = P + 1/π = (1 + p)/π = (1/π)/(1 − κ), so Z² = δ²(1 − κ)π and E[Z²] = 1 at the true q ✓.
- **The OU identity.** θ = q/2S₀, and the conditional variance over τ is S₀(1 − e^{−qτ/S₀}) ✓.
- **The hull bound** after per-seat clamping at 1 and normalisation by the seats' sum ✓. **The gap as one step** ✓.

### Serious objections

**EF5-S1. The volatility rule is not the HGF's, and loses exactly the HGF's precision weighting.**
- In the HGF (Mathys et al. 2011, quoted from memory, see Method), the volatility prediction error is δ₂ = (σ₂ + (Δμ₂)²)π̂₂ − 1.
- With the posterior variance (1 − κ)P and Δμ₂ = κδ:
  - δ₂ = (1 − κ) + κ²δ²/P − 1;
  - δ²/P = Z²s/P = Z²/κ;
  - so **δ₂ = κ(Z² − 1)**.
- The weighting factor is w₂ = qΔt/P = x/p, which at the steady state equals p/(1 + p) = **κ**.
- So the HGF's step on log q is ΔA = (κ_c²/2) σ₃ w₂δ₂ **∝ σ₃ κ²(Z² − 1)**.
- EF5's step is μ · φmK · (Z² − 1), **without the κ²**.
- **Why it matters.**
  - Z² − 1 has variance 2 at calibration whatever κ is.
  - Its sensitivity to a misestimated q scales like κ for small x: s′/s − 1 ≈ √x′ − √x.
  - So the signal-to-noise ratio of each volatility step is ∝ κ. Associations that are barely informed by a moment (a small key share, high ω, far bins with φ < 1) take full-size, mostly noise, steps in A.
  - μ is per row group and context, so it cannot supply a per-association κ².
  - The rule is still a learned three-factor rule. It is just not the precision-weighted one that EF5 §Identities presents as the HGF's.
- **Repair (no line added):** multiply the eligibility by κ(·)², which is already computed in line (1): [(ςZ)² − 1] → κ²[(ςZ)² − 1]. μ then absorbs σ₃κ_c²/2.
  - Add the arm `vol_weight = hgf | none` to the gate.
  - Restate the identity as: "line (2) is the HGF's level-3 mean step at the steady state when `vol_weight = hgf`, with σ₃ folded into μ".
  - Add a unit test: δ₂ = κ(Z² − 1) and w₂ = κ at the Riccati fixed point.

**EF5-S2. The gain uses the frame interval where the association's own observation interval belongs, and the same A sets forgetting.**
- x = e^{Ā+u} Δt π uses Δt = 0.1 s, the frame interval.
- An association (p, j) is observed only when slot j is in a closing key's support: about 2 of 128 slots at the slot form's initial temperature.
- Between its observations the drift accumulates over about Δt/f, with f the slot's touch frequency. So the Kalman gain should be about κ(x/f).
  - For small x that is √(1/f)× larger: about 8× at f = 1/64.
- **Two ways the model can compensate:**
  - **A inflates by 1/f.** A also sets the OU forgetting rate e^A/2S₀, so forgetting is then 1/f too fast: about 64× at f = 1/64.
  - **u learns log(1/f).** u enters the gain but not the forgetting. This is the design's intended escape, but at initialisation u = 0, so training starts with A pushed toward the wrong place.
- **Repair (no line added):**
  - Initialise u's per-slot bias at log(K/support), the expected log inverse touch rate, and say that u carries the observation rate.
  - Log A − A₀ against each slot's touch frequency.
  - Make `forget = free` a decisive gate arm (not "by trigger"). If tying forgetting to A costs at the gate, the OU tie is kept for the spread only.
- This sharpens EF5's own O2. O2 concerns long absences; this concerns ordinary within-session sparsity of the keys.

### Minor objections

- **EF5-m1. The read's spread V(k ⊙ k) is the drift spread over the bin's lag only.** It omits the association's own steady-state posterior variance P_post = κ/π (in units where π is the observation precision).
  - It also uses the linear-model form (Σk_j²V_j), although the slot form is a mixture (CCEE1 EE1-m3).
  - *Repair:* read Σ_j k_j(V_j + κ_j/π_j). Or give the decoder those two terms as separate inputs (Π[…] already has room).
- **EF5-m2. E[Z²] = 1 is shown for one-hot keys.** With a spread key, the applied gain is K̂·κ(x), not κ(x · k_j), so Z's normalisation is off by the key share.
  - *Repair:* state V3 for one-hot keys only, and log mean(ςZ)² − 1 per key-support bin.

### Expressivity and originality

| Family | Can it do what EF5 does? |
|---|---|
| **GDN** | β is a scalar per step from the present input; it cannot keep a per-association, lived rate. |
| **Mamba** | Δ is from the present input, not accumulated. |
| **Backpropamine, differentiable plasticity** | Plasticity coefficients are fixed within a life; Hebbian, not error-driven. EF5 makes them lived and error-driven. |
| **IDBD** | Per-weight log step sizes by a meta-gradient, with a trace state. EF5 has no trace state and lets backpropagation train the modulator. |
| **HGF, volatile Kalman filter** (Piray and Daw 2020) | EF5 is their structure in a population-trained, keyed fast-weight memory. After S1's repair, it is their steady-state level-3 step. |
| **KDN, KLA** | Process noise is constant or from the input. |

**Original in the search, and I know of no differentiable sequence operation that does this:** changeability as per-association state with forgetting tied to it by OU. Its limit is what it says: no transient certainty, and no way to keep two values in one association. EF4 is that complement.

---

## EF6: a map of discounted futures, written by its own next prediction

### Count, and longer or shorter

- **Three:** M, V and the read. δ is defined on line (2) and reused, as G is in EE1.
- **Length:** +8 % (EF6's convention) to about +12 % (against EE1's 104) in lines. Much shorter around them: no ring, schedule, φ, ω, ē or ψ.
- The comparison against C/slot (the EE design carrying a second state, as V is) is the right one.

### Strongest form

**Successor features of both people's live features at seven learned discounts, held as a slot-form fast weight and written by TD(0) at every frame**, with the variance of the discounted future written by the variance Bellman recursion (cumulant δ², discount γ²). The outer loss is Monte-Carlo, so it pays for the inner loop's bias. I re-derived:

- **The TD(0) fixed point.** The expected update is stationary when M = (1 − γ)PF + γPM, so M = (1 − γ)(I − γP)⁻¹PF ✓ (normalised SR form, Dayan; Janner's Proposition 1 in its expected-value form).
- **The variance recursion.** With e_t = G_t − M̂k_t (the return minus the map's forecast), e_{t−1} = δ_t + γe_t exactly. So E[e²_{t−1}] = E[δ²] + γ²E[e_t²] + 2γE[δe_t].
  - The cross term vanishes only at an unbiased M̂. EF6 states this itself (R6) ✓.
  - Under i.i.d. noise, V* = (1 − γ)²σ²/(1 − γ²) = σ²(1 − γ)/(1 + γ) ✓.
- **The slot bound.** y is a convex mix of f_t and of M̄'s columns in the same row (k on the simplex). With entry gains summing to at most 1 after renormalisation, every entry stays in [min(W₀, f), max(W₀, f)] by induction ✓. V ≥ 0 ✓.
  - The Jacobian has non-negative entries with row sums 1 − g(1 − γ) ≤ 1: an averager in Gordon's sense ✓.
- **Continuous-time discount.** γ = e^{−Δt/τ} with f the frame mean over Δt is exact for piecewise-constant features ✓.

### Serious objection

**EF6-S1. The normalised surprise uses the return's variance, not the TD error's.**
- ς's statistic is z² = δ²/(V̄k_{t−1} + ω_min), with V the variance of the discounted *return*.
- From e_{t−1} = δ_t + γe_t, with δ uncorrelated with e_t at the fixed point and stationarity, **Var(δ) = (1 − γ²)V**. So z² is too small by 1/(1 − γ²):

| τ_h (Δt = 0.1 s) | 1 − γ² | z² too small by |
|---|---|---|
| 0.1 s | 0.86 | about 1.2× |
| 6.4 s | 0.031 | about 32× |
| 410 s | 4.9·10⁻⁴ | about 2,000× |

- **Consequences on the middle and slow rows:**
  - "dilute at ℓ" never binds;
  - keep (|z| ≥ κ) never triggers;
  - "learned" sits at its maximum (ν + 1)/ν.
- So the singular evening, which the harness scores at every level, is effectively absent on exactly the rows that carry EF6's reach. Every level would then report the same number on those rows, and the level-by-level comparison would be vacuous there.

**Repair (no line added):** z² = δ²/((1 − γ²) ⊙ V̄k_{t−1} + ω_min), with γ the row's own discount over the step just lived.
- At the fixed point and stationarity, E[z²] = 1 on every row.
- Add a unit test on an i.i.d. stream: mean z² = 1 per discount.

### Minor objections

- **EF6-m1. The where-list claims "Σ_r β^r ≤ 1, so Σ_r a^r ê^r_j ≤ 1".** At `learned`, ς reaches 1 + 1/ν < 2, so a = βmς can sum past 1.
  - The code renormalises (`entry_gain`), so the bound holds; only the stated reason is wrong.
  - *Repair:* say the bound comes from renormalisation after ς and keep.
- **EF6-m2. The variance read errs high, not low, so the decoder cannot correct it.**
  - EF6 objection 4 says (LA)²Vk "understates the window's variance when A has mixed signs".
  - Errors at adjacent discounts are positively correlated: the normalised kernel correlation is 2√r/(1 + r) = 0.8 at the ratio r = 4 between discounts. A box window starting at τ/2 needs signed coefficients, because a non-negative mixture of decreasing exponentials is decreasing and cannot vanish near s = 0. So the cross terms 2A_hA_{h′}Cov are mostly **negative**, and the true variance is **below** the diagonal sum.
  - The decoder can add variance but not subtract it, so the overstatement cannot be corrected downstream.
  - The proposed arm (Σ|A_h|√V_h)² is larger still.
  - *Repair:* read the variance through its own learned non-negative map B(τ) = softplus(head of φ(τ)) over the seven V rows, so σ²_lin = (L ⊙ L)(B(τ)Vk). B can go below the diagonal sum. Initialise B at the diagonal value times a factor from the stationary AR(1)-noise model. Calibration (PIT) per horizon stays a gate condition.
  - Keep weight decay on A (EF6's own repair of the inverse-Laplace ill-conditioning).
- **EF6-m3. Representation collapse under bootstrapping.** A constant key makes TD trivially self-consistent (M → the unconditional discounted mean).
  - The Monte-Carlo outer loss penalises this, as EF6 argues. The risk is a slow drift toward low key entropy on long rows, where the outer loss is weak (EF6 objection 2: horizons stop at 30 s).
  - *Repair:* make key entropy and support a gate condition (EF6 logs them), and take EF6's request for a 60–120-s horizon band into EF3 for every entrant.

### Expressivity and originality

| Family | Can it do what EF6 does? |
|---|---|
| **Nexting** (Modayil, White and Sutton 2014), **Horde, GVFs** | The closest prior art: thousands of online TD predictions of sensors at multiple timescales. EF6 is nexting as a fast-weight state *inside a trained network*, with discounts, keys, gains and priors learned by an outer Monte-Carlo loss, a variance recursion, and both people as cumulants. That is new as an operation, not as an algorithm. |
| **Successor features** (Barreto et al.), **γ-models** | EF6's M is linear SF with keys as features and live features as cumulants, in an averager form. γ-models are generative and offline-trained. |
| **Fedus et al. 2019; Kurth-Nelson and Redish 2009** | Multiple discounts. EF6 learns them, ordered. |
| **Attention, SSMs, GDN** | None writes a target that contains its own next forecast. GDN's delta rule with v = (1 − γ)f + γSk_t is EF6's delta arm, and its instability is the known function-approximation half of the deadly triad, which EF6 finds (1.39) and avoids by the slot form. |
| **EE1–EE5** | Only lived-target writes, to 60 s with a ring. EF6's reach costs nothing in state, and its "outlook shift" (γ(M̄k_t − M̄k_{t−1})) is a native surprise the others lack. |

---

## Expressivity across the round (one table)

What each operation can represent that the families cannot:

| | attention | SSM, Mamba | linear attention, fast weights, GDN | LSTM, GRU | NTM, DNC | KDN, KLA, Longhorn | latent cause, BOCPD | HGF, VKF | TD, SR, γ-models |
|---|---|---|---|---|---|---|---|---|---|
| **EF1** | consolidated item vs episodes | per-association certainty | nests GDN-λ/γ/κ | binding | evidence-counted slot write | joint J-writer step with exact marginals, carried metric, prior | — | — | — |
| **EF2** | window + memory | — | nests GDN at n₀ = 1 | — | — | KDN gain in a bounded familiarity metric | — | — | — |
| **EF4** | inferred causes, not items | — | no overwrite forced | — | allocation by posterior, not usage | conjugate per association | online E/M with births and keeps old causes | — | — |
| **EF5** | — | lived timescale | lived per-entry rate | — | — | process noise as state | — | in a keyed, trained memory | — |
| **EF6** | — | — | bootstrapped target | — | — | — | — | — | nexting as trained fast-weight state with variance |

---

## Most promising and boldest

- **Most promising: EF1.**
  - Every identity re-derives: the joint gain at any J; the hold side as exact conditioning; no reflection with J writers; the store-off identity by construction; the slot read without correction.
  - Its remaining defects are two numerical forms with exact repairs (S1, m1).
  - It is also the code base that EF4, EF5 and EF6 each say they can enter as one more setting.
- **Boldest: EF4.**
  - It is the only design in the round that changes the *representational* answer to a contradiction (file apart, or revise) rather than the rate of revision.
  - It nests EE1-C/slot exactly in natural parameters, and its read is the first slot read in the search that matches its model.
  - Runner-up: EF6, for reach without memory and the outlook shift.

---

## Joins and special cases (each at most three equations)

**Accepted joins:**
1. **EF4 ⊂ EF1 as `second = cert`, `write_form = slot`, `key = posterior`.** Line (2) in natural parameters is EF1's (1C/slot) + (2C/slot) (verified). Line (1) replaces the key. EF1's modules (ring, schedule, `lived`, ς, hold) are imported. **3 lines.** EF4-S1's repair needs EF1's ring to carry a K-vector per record, which EF1's block ring already supports.
2. **EF5 ⊂ EF1 as `second = vol`.** EE1-C/slot with `slot_C` replaced by `vol_write` and `var_read` by `drift_read`. **3 lines.**
3. **EF6 ⊂ EF1 as `target = td`, `rows = discounts`, `spread = td`.** With `target = lived` and `rows = bins`, it is EE1-S/slot at τ = 0 (EF6's T7). **3 lines.**
4. **EF6-C (EF6's own proposal): TD targets in EE1-C/slot's certainty lines** (M, Λ, read). This is per-association Kalman TD for SR (Geerts et al.). **3 lines.**
   - The observation noise of a bootstrapped target should carry γ²V̄k_t, here EE1-C's own read variance.
   - The certainty then counts correlated pseudo-observations, a power-likelihood count (as in EF1-m2). Label it.
5. **EF6 with EF5's changeability in place of V (new):** M by the TD write with gain κ(e^{Ā+u}Δtπ); A by EF5's line (2) on the TD error, normalised as in EF6-S1's repair; the spread read from A (EF5's V). **3 lines: M, A, read.**
   - Changeability then sets how fast an outlook is revised, which EF6 §13 asked for. It replaces the variance recursion with the OU spread.
   - I propose it for EG; it is not decided.
6. **EF2's `precision_write = kdn` arm is EE5 + KDN-diagonal exactly** at W = 0, one stream, V₀ = 0 (verified). It belongs in EF2's own gate, not in EF1.

**Refused (more than three assignments):**
- EF4 + EF5 (M, Λ, A and the read);
- EF4 + EE2's store;
- EF6 with V and Λ;
- EF2's coverage inside EF1.

---

## For the home desktop (proposed, not decided): picks from all rounds since EA

1. **EF1, the code base (absorbs EE1 and EE2 reduced).**
   - Arms: S, C (delta), C/slot, the better of GDN-λ/γ, GDN-κ, EB1, ν = ∞; store arms A0, A4, A1′ after the T27 identity passes.
   - Prerequisite: EF1-S1's additive (2C) and m1's square-root-free solve, both written before phase 0's tests.
   - **About 60–100 GPU-hours, central 80** (EF1's own 61–107 with seeds, long runs and the bias run).
2. **EF2 (EE5-K), as the third slot**, with EE5 (K off) and **`precision_write = kdn` as a decisive arm** (EF2-S1).
   - **About 12–18 GPU-hours** (EF3's 9–15 plus the KDN arm).
   - It is the only non-map family on the list and runs on existing kernels.
3. **EF4, as an EF1 arm (second wave unless the first wave runs under budget).**
   - Gate (~10 runs: births on and off, `cause_per = moment`, `resp_input`, `mix_var`), one full run, one extra seed.
   - **About 8–12 GPU-hours** (2.4–4.2 h per epoch).

**In all: about 80–130, central ≈ 100 GPU-hours** on one 24-GB GPU (about 4 days). Lean, with EF4 moved to the second wave: ≈ 72–118, central ≈ 92.

- **Second wave:** EE3 (eager 20–35); EF6 with S1's repair (gate plus N1 and `nstep = ring`, ~10–15); EF5 with S1 and S2's repairs (gate plus VOL-off and MOD-const, ~10–15); EE4 lean (16–24).
- This differs from EF3's first wave (EF1, EE2 reduced, and EF2 or EE3) only in that EE2 reduced is counted inside EF1, as EF1 makes it, and EF2 takes the third slot.

---

## Slots for round EG (a deepening round)

### Six designers, three critics

| Slot | Kind | Content |
|---|---|---|
| **EG1** | deepens EF1 | **The code base, numerically final.** The additive (2C) for J = 2 and fp64 q for J > 2 (EF1-S1); the square-root-free joint gain (m1); replay labelled as power-likelihood evidence (m2); κ_h for hold (m3); the ℓ shares of harness v5; settings `second = cause | vol` and `target = td` as interfaces with their unit tests, not tuned. |
| **EG2** | deepens EF4 | **One cause per moment.** The sequential prior carried in the ring (EF4-S1); responsibilities pooled per closing (m1); the mixture read with ω (m2); a capacity log; written inside EF1's modules; the per-moment E-step's cost. |
| **EG3** | deepens EF2 | **Familiarity or precision.** The convex count against KDN's bounded precision (EF2-S1), each written fully, with the scale tie β^n = μβ/(1 + μβ); the amplification bound per head from parameters alone; a decision rule between them. |
| **EG4** | deepens EF5 | **The HGF step, keyed.** κ²-weighted volatility (EF5-S1); the touch rate in u and `forget = free` as decisive (S2); the read with the posterior variance (m1); as EF1's `second = vol`. |
| **EG5** | deepens EF6 | **TD futures, calibrated.** z normalised by (1 − γ²)V (EF6-S1); the variance read through B(τ) (m2); the join with EF5's changeability (join 5) as an arm; `nstep = ring` and the SR-Dyna join written against EF1's store. |
| **EG6** | specification | **Harness v6.** EF3 with EF4–EF6 entered through its §10 template; a 60–120-s horizon band for every entrant; ς's place per entrant (gain, evidence, or squared); the budget re-priced with this round's picks. Exempt from the three-equation rule. |

### Two designers, one critic (if EG starts after 2026-12-23 03:00 KST)

| Slot | Kind | Content |
|---|---|---|
| **EG1** | deepens EF1 + EF4 | **One code base with causes.** EF1's numerical repairs (S1, m1) and EF4 as `second = cert`, `write_form = slot`, `key = posterior` with one cause per moment (EF4-S1, m1). Unit tests for the nesting at C_max = 4. |
| **EG2** | deepens EF6 (+ EF5) | **TD futures with changeability.** EF6 with S1's normalisation and the B(τ) variance read, plus join 5 (changeability as the TD gain and spread) as its alternative second state. Each in three lines; harness entries per EF3 §10. |

The single critic covers mathematics, trainability and principles together, and checks the EF3 entries for both.

---

No experiments, training or simulations were run for this review, and no data was opened. No operator switch is decided, and no fixed text for Claude is proposed.
