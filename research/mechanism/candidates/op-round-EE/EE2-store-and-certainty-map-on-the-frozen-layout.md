# EE2: the store and certainty map, on the frozen layout

Designer EE2, round EE, 2026-12-21. Slot (00-brief.md, EE2 row): ED3 with ED2's certainty line, so that certainty is credited in proportion to how far the mean moved; its store-off arm equal to EE1's setting C, so that the whole design is EE1's setting C plus a store; the singular-evening repairs (the operator's "off" overrides the learned weights; a separate learned weight for replayed writers; an arm with the confirmation weight off for replays; `keep_singular` at several levels); decisive arms only, with their budget.

---

## The three equations

Frame t, elapsed step Δt_t. Seats s ∈ {∘ her, • him}. Map rows p = (o, h, c) as in ED1 (person in the reading seat's order, bin, live channel; P = 910). Slots j = 1…K (K = 128). Value blocks b = (o, h, group), 56 of them. For each row p, the **writers** of frame t are the J observations whose future covers row p's bin: the two seats' pooled closing moments of bin h(p) (EE1's late writes) and R replayed ring records, each written in both seats' orders (J = 2 + 2R = 10 at R = 4). Per row, A ∈ [0, 1]^{J×K} stacks the writers' addresses, y ∈ ℝ^J what actually followed each of them on row p, and Π = diag(π) ∈ ℝ^{J×J}_{≥0} their evidence. Row p and frame t are implicit on A, y, Π and G.

$$
\textbf{(1) map}\qquad M_t \;=\; \underbrace{W_0+\frac{\rho_t\odot\Lambda_{t-1}}{\underbrace{\rho_t\odot\Lambda_{t-1}+(1-\rho_t)\odot\Lambda_0}_{\bar\Lambda_t}}\odot(M_{t-1}-W_0)}_{\bar M_t}\;+\;\bar\Sigma_t\odot\Big[A^{\top}\,\underbrace{\Pi\big(I+A\,\mathrm{diag}(\bar\Sigma_t)\,A^{\top}\Pi\big)^{-1}}_{G}\,\big(y-A\,\bar M_t\big)\Big]_{\text{row by row}}
$$

$$
\textbf{(2) certainty}\qquad \Lambda_t \;=\; \bar\Lambda_t\;\oslash\;\Big(\mathbf 1-\bar\Sigma_t\odot\big[\operatorname{diag}(A^{\top}G\,A)\big]_{\text{row by row}}\Big)
$$

$$
\textbf{(3) read}\qquad \big(o,\;o_2\big)^s_{t,b} \;=\; \sum_{i\,\in\,\{0\}\,\cup\,\mathcal R^s_{t,b}}\operatorname{softmax}_i\big(\sigma^s_{i,t,b}\big)\,\Big(V^s_{i,b},\;\;V^{s\,\odot2}_{i,b}+\hat\Sigma^s_{i,b}\Big)
$$

Σ̄_t = Λ̄_t^{⊙−1}. diag(AᵀGA) ∈ ℝ^K has entry j equal to a_jᵀ G a_j, with a_j column j of A.

**The objects.**
- **M_t ∈ ℝ^{P×K}** is the map: the mean of each association between a slot of lived context and a future row. **Λ_t ∈ ℝ^{P×K}_{>0}** is its certainty, one precision per association. W₀ ∈ ℝ^{P×K} (the population map) and Λ₀ ∈ ℝ^{P×K}_{>0} (the population's certainty, log-factorised row ⊕ slot) are trained parameters. Both are exactly EE1's setting C state.
- **G** is the gain of one Kalman step with all of the frame's writers on that row, solved jointly. It is ED2's G with J observations instead of n_o. **The arm `gain = scalar`** replaces it by Π / (1 + tr(Π A diag(Σ̄) Aᵀ)), CCED1's repair (3′) to ED3, in the same two lines (§0.2 says why the joint gain is the default).
- **Item 0 of the read is the map**, read at the seat's present key k^s_t exactly as EE1's setting C reads it: V^s_0 = M_t k^s_t, Σ̂^s_0 = Λ_t^{⊙−1}(k^s_t ⊙ k^s_t) / n_eff(k^s_t), with n_eff(k) = (Σ_j k_j²)² / Σ_j k_j⁴ the key's participation ratio (CCED1 ED1-m3; 1 for a one-hot key). **Items j ∈ 𝓡^s_{t,b} are ring records** whose block b is lived: V^s_j = Y^s_j, what followed record j for both people in seat s's order, and Σ̂^s_j = 0.
- The read's spread is v = o₂ − o^{⊙2}, an elementwise primitive of the read: the mixture variance (law of total variance). κ^s_{t,b} = 1 − softmax_0 is the episodic share of block b.
- **(o, v) enters EE1's harness head in place of (M k, Λ^{⊙−1}(k ⊙ k)/n_eff):** μ(τ) = L G_τ o ⊕ D_θ(…) and σ²(τ) = (L G_τ)^{⊙2} v ⊕ D_θ(…). That head (the H1 path, the VIB code, the decoder) is EB6's shared head, named as a primitive here, as ED3 named it; it is written out in EE1's line (3).

### Where-list (projections, recorded data and primitives; none is a further equation)

Each item is one linear head of a context followed by one named primitive, a stated MLP, recorded data, or a closed form of quantities the lines already compute. Row-group heads have 14 outputs (person × bin), broadcast over the 65 channels.

**Inherited from EE1's setting C unchanged:**
- **Context** c^s_t = MLP_θ(LN(x^s_t)) (EE1's MLP 479 → 576 → 512, GELU, deterministic), with x extended by κ^s_{t−1} (56) and the store's operator codes (6), both 0 when the store is off. Key k^s = sparsemax(ℓ^s/T), query q^s = sparsemax((q̃^s + G_need d)/T), with ℓ, q̃ heads of c.
- **Forgetting** ρ_t = exp(−Δt^{clock}_t [softplus(a^{row}_{t−1} ⊕ a^{slot}_{t−1} + b_ρ) + r_min]), rates decided at t − 1 from both seats, **held over a gap**; a^{slot} reads the per-slot normalised surprise of the late writers (w_ε log(1 + ē)).
- **Late writers:** the pooled closing rule (ED1 §1.5): per seat and bin, the moments closing bin h in (T_{t−1}, T_t], at most C_max = 4, pooled by lived time into one key K^r_h and one target Ȳ^r_p.
- **Late evidence** π^L = s · m · φ_h · u_ν(ε̃) · h_ι(ε̃) / ω, with:
  - s the operator's write factor (`self_write` on rows of her features, `k4_write` per group on his);
  - m the pooled presence × ring validity × (1 − gap);
  - φ_h = min(1, ΔT_h / w_h), the evidence clock, w = (0.1, 0.4, 0.5, 1, 3, 10, 45) s (CCED2 G4);
  - ε̃² = (y − a M̄)² / (aᵀ diag(Σ̄) a + ω), the writer's normalised innovation;
  - **u_ν(ε̃) = (ν + 1)/(ν + ε̃²), the predictive Student-t score weight** (CCED1's name), 1/ν = sigmoid(b_ν) per row group, so ν > 1 and u < 2;
  - h_ι(ε̃) = min(1, ι/|ε̃|) the influence cap at the `innovation_bound` level ι, with a floored square root (CCED2 ED1-S1);
  - ω = max(ω_min(ι), softplus(a_ω + b_ω)) the learned observation noise.

**Added by EE2 (the store):**
- **Ring records** (ED1 §1.8's permitted additions). Each processed step appends one record: EE1's fields (both seats' key logits ℓ^∘, ℓ^• in fp16, T, Δt, fidx, iid, the closing validity bit) plus the birth surprise ε_j ∈ ℝ^{130} (the normalised bin-0 innovation of both people, already formed), a partner tag, a kept bit and an alive bit. Closing validity ends at a gap; a record stays **alive** in the store until evicted (first in, first out by lived seconds, `ring_seconds`, with `keep_singular`).
- **Episode keys from the stored logits** (`key_source = context`, default): k̃^s_j = W_e ℓ^s_j ∈ ℝ^{32}, Γ^s_j = Γ_min + (Γ̄ − Γ_min) σ(W_Γ ℓ^s_j). They are recomputed under the current W_e, W_Γ; ℓ itself is attached within its chunk and detached beyond it, as in ED1. `key_source = stream` (ED3's keys from φ(recorded stream), with its `regrad` budget) is a gate arm that must earn the default (CCED2 ED3-S2).
- **Read scores.** For a record: σ^s_{j,t,b} = −½‖q̂^s_t − k̃^s_j‖²_{γ^s_t ⊙ Γ^s_j} + β_j(t), with the query q̂^s = W_qe c^s (plus G_need d on her seat; zero on Seamless) and γ^s = γ_min + (γ̄ − γ_min)σ(W_γ c^s). Standing β_j(t) = c_Γ · ½ 𝟏ᵀ log Γ^s_j + c_w log(Δt_j / 0.1 s) + w_b · z_j − (T_t − T_j) κ_j, with z_j = LN([ℓ^∘_j; ε_j]), hazard κ_j = softplus(w_κ · z_j + b_κ), plus the `partner_drain` rate on gap time for records tagged with an absent partner. For the map: σ^s_{0,t,b} = b^M_b + ζ_b · ⟨log(Λ_t ⊘ Λ₀) k^s_t⟩_b, the mean over block b's rows of the log certainty gain at the present key; ζ_b ≥ 0 per block. **The map competes with remembered moments by how much lived evidence it holds at the present key.**
- **The read set** 𝓡^s_{t,b}: records alive in the store whose block b is lived (bin closed, present on at least half of it, inside the record's interaction), restricted to the top 64 settled records (all bins lived) and the top 64 filling records (EC2's split; exact as 64 → N). `k4_reading` masks his rows of stored values per group.
- **Replay.** A replay query q̂^ρ_t = W_ρ c^∘_t (her context) scores the alive records with σ^ρ_j = −½‖q̂^ρ − k̃^∘_j‖²_{Γ^∘_j} + β_j(t). Records closing a bin at this step are excluded (CCEC1 EC2-m2). The top R = 4 are replayed with weights χ_j = softmax over the top R. Record j writes as two observations, one per seat order, with key sparsemax(ℓ^r_j / T) and target Y^r_j on its lived bins.
- **Replay evidence** π^R = s · m_j · β^R_g · χ_j · φ^R_h · u_{ν_R}(ε̃) · d_{ν_d}(ε̃) · h_ι(ε̃) / ω, with:
  - β^R_g = σ(head of c^∘ per row group), the replay share;
  - φ^R_h = min(1, Δt^{clock}_t / w_h), the evidence clock of this step's lived time (on a gap substep, the absence clock's Δt);
  - **u_{ν_R} the predictive Student-t weight with its own ν_R per row group,** 1/ν_R = sigmoid(b_{νR}), initialised at ν (CCED3 ED3-S1 repair 2);
  - **d_{ν_d}(ε̃) = ε̃² / (ν_d + ε̃²), the drift weight** (ED3's guard), ν_d = softplus(b_{νd}) per row group.
  - Since Σ_j χ_j = 1 and β^R ≤ 1, **all replays together carry at most one step's evidence clock per row**: replay cannot certify faster than living.
- **`innovation_bound` "off" overrides, it does not multiply** (CCED3 G1; EE6 §2.2): at ι = off, u_ν ≡ u_{ν_R} ≡ 1 for every writer, h ≡ 1, no data clip, ω_min numerical. At "learned", ν and ν_R are the learned values. At 8, 4, 2 they are replaced by the harness's value (EE6 §2.2: ν = ν_R = ι²). The drift weight is not on this row: it rises monotonically with surprise, so it never discounts an extreme moment (§4.5).

**Standard primitives used by name:** matrix products; a J × J symmetric solve per row (Cholesky of I + Π^{½} A diag(Σ̄) Aᵀ Π^{½}, all eigenvalues ≥ 1, so π = 0 is safe and Π is never inverted); sparsemax; softmax; top-k; softplus; sigmoid; exp; log; elementwise products, reciprocals, min, max; LayerNorm; one stated MLP; EB6's harness head; a ring buffer used as attention uses its KV cache. Nothing else.

### Honest count, and longer or shorter than ED3

- **Three display lines, three assignments:** M_t, Λ_t and the read (o, o₂). M̄ and Λ̄ are underbraced inside (1) in ED1's nesting (no comma clauses). G is underbraced in (1) and reused in (2), as EC1's U and ED2's G are. None of them is stored.
- G is one Kalman step with the frame's writers solved jointly: not a loop over writers, not a second equation.
- u, d, ε̃, π, ρ and the scores σ are where-list projections in the class every ED critic accepted for ED1–ED3.
- **Against ED3, line by line,** in one convention (row, frame and seat indices implicit in both, the read's kernel written in; /tmp/claude-0/EE2/len.py):

  | Line | ED3 | EE2 | |
  |---|---|---|---|
  | map | 121 | 125 | the joint gain G in place of the pooled scalar bracket |
  | certainty | 15 | 35 | a division by (1 − Σ̄ ⊙ diag(AᵀGA)) in place of an addition: this is the consistency repair |
  | read | 88 | 90 | one map item instead of K columns |
  | **all three** | **224** | **250** | **about 12 % longer** |

  With the read's kernel moved to the where-list (as the map item's score already is), the three lines are 231 symbols, 3 % longer than ED3. I report the 12 % figure. All of the growth is the repair CCED1 asked for. The scalar-gain arm writes line (1) in 128 symbols, so the arm is no shorter.
- **The where-list and the code are shorter than ED3's.** Gone: φ_θ's re-encoding of every read and writer window (`regrad`), the late-share split β^L/β^R by lived time, ED3's ZOH gain g and its closing padding. All three are replaced by EE1's pooled closing rule and EE1's evidence clock. Added: ν_R, the n_eff correction (EE1's), the map item's score.
- **Against EE1's setting C:** lines (1) and (2) are EE1's (C) lines with J writers instead of two seats. Line (3) is EE1's read with episodes added to it.

### Flags against the brief (each a deviation with its reason)

0. **My reading of the slot's phrase** "its store-only arm equal to EE1's setting C plus store": the design is EE1's setting C plus one store flag set, so that **the arm with the store off (A2) is EE1's setting C exactly** (CCED2 ED3-S2's request). The arm with the map frozen and only the store on (A1/A1′) stays as the test of EB2's claim. If the coordinator meant something else, only the arm names in §9 change.
1. **The default gain is the exact joint G, not the scalar gain the slot names.** The scalar gain is the arm `gain = scalar` in the same two lines. Reasons, each checked privately:
   - **Store-off identity.** With R = 0 and no episodes, the joint G is exactly EE1's two-seat solve (2·10⁻¹⁶ against ED1's `kalman2`). The scalar gain would pool the two seats under one denominator. The store-off arm would then not be EE1's setting C, which the slot asks for and CCED2 ED3-S2 asked for.
   - **Replays slow living down under the scalar gain.** With 2 late and 8 replay observations on disjoint one-hot slots, each with πΣ̄ = 1, the late writer's mean moves 0.091 under the scalar gain against 0.500 under the exact step. Its certainty rises by 0.1 against 1.0. The scalar gain is consistent (certainty credited exactly for the content moved, as CCED1 proved), but it makes every replay a tax on living. The joint gain charges a writer only for overlap with the other writers' addresses.
   - **Both are "credited in proportion to how far the mean moved"**: the joint gain exactly (exact posterior mean and exact marginal certainty per step), the scalar gain in CCED1's sense.
   - **Cost.** The joint gain is two matrix products per bin over writer pairs and one 10 × 10 Cholesky per row: about 13 M multiply-adds per stream-step more than the scalar gain, and no [P, J, K] tensor (§2.4).
   - If the batched solve proves slow on the desktop, `gain = scalar` is the fallback, and the gate measures both.
2. **The map competes in the read as one item, not as K columns.** With no episodes, the read is then exactly EE1's read (the softmax over one item is 1). ED3's column-level competition is the gate arm `map_items = columns`.
3. **R = 4 records, each in both seats' orders,** so J = 10, the same number of replayed observations as ED3's R = 8 her-order writers. This keeps the map seat-symmetric, as EE1's is.
4. **Keys from stored logits by default** (`key_source = context`), so the ring keeps ED1's contract. ED3's stream keys are an arm (CCED2 ED3-S2).

### Provenance of this file

Nothing was trained, simulated or opened as data. Private checks in /tmp/claude-0/EE2/ (chk.py, len.py, params.py, fwd.py) are not evidence. They confirm only algebra that the text derives:
- the joint gain against a brute-force posterior with 1–10 writers on sparse simplex addresses (mean 1·10⁻¹², marginal precision 7·10⁻¹³);
- the non-reflection range of the joint and the scalar gain (eigenvalues in [9·10⁻⁵, 1] and [5·10⁻⁴, 1] over 3,000 random sets each);
- the store-off identity with ED1's closed-form 2 × 2 step (2·10⁻¹⁶);
- the scalar gain's dilution of a late write by replays;
- the peak of the replay evidence weight;
- composition of stabilised forgetting over substeps (1·10⁻¹⁵);
- symbol counts, the parameter count and the line count of the forward pass.

EE1 is written in parallel. I use ED1's layout as the brief freezes it, and EE1's setting C as the brief describes it (ED1 with ED2's lines: the evidence clock φ, the predictive Student-t weight with a floor on ν, the moment-matched certainty, the participation-ratio read correction). Wherever EE1 fixes a detail of setting C differently, EE2 inherits EE1's choice unchanged, because EE2 calls EE1's modules (§8.1).

---

## In words

She keeps two things, both on EE1's layout.
- **A ring of the moments she lived, kept exactly.** Each record holds the keys she and he had at that moment, and pointers into the recorded stream, so its value is what then happened to both people, filling in bin by bin over the next minute. Each record's standing in recall falls with age at its own learned rate.
- **A map with a certainty on every association.** This is exactly EE1's setting C. The map is her consolidated expectation of what follows a kind of moment. The certainty is how much lived, confirmed evidence each association holds.

Every frame:
- **She forgets a little.** Certainty relaxes toward the population's. Each mean relaxes in proportion to the certainty it lost.
- **She writes.** Each moment whose bin has just closed corrects the map from both seats (EE1's late write). A learned query also picks a few remembered moments and writes their known futures again. All of these writers are solved together, so a writer moves an association as far as its evidence warrants given the others, and **certainty rises exactly as far as the content moved.**
- **Replay adds certainty only where the map has drifted** from what the moment showed. Replaying what the map already holds adds almost nothing.
- **She reads** the map and the remembered moments in one softmax per block, from her seat and from his. The map competes by the certainty it holds at the present key. The read returns a forecast and its spread: how much the remembered moments disagree with the consolidated expectation, plus how unsure that expectation is.

What lasts is decided in two learned places: **which moments are written again** (the replay query and the records' standing), and **how firmly each association is held** (certainty, which counts confirmations). With the store switched off, she is exactly EE1's setting C.

---

## 0. What changed from ED3, and why each change keeps it short

### 0.1 Table

| | ED3 | EE2 |
|---|---|---|
| Layout | F = 68, P = 952, its own closing split, φ-stream keys | **ED1's frozen layout:** F = 65, P = 910, edges (0, 0.1, 0.5, 1, 2, 5, 15, 60) s, K = 128 sparsemax slots from stored logits, 64-s closing ring, pooled closing rule (C_max = 4) |
| Writers | her moments only (his-order births an arm) | both seats, as EE1: two pooled late observations per row; each replayed record in both seats' orders |
| Gain | one scalar denominator per row | the joint J × J solve per row (ED2's G); scalar as arm |
| Certainty line | Λ̄ + Π(A ⊙ A): full credit while the mean moved part way (CCED1 ED3-S1) | **Λ̄ ⊘ (1 − Σ̄ ⊙ diag(AᵀGA))**: the exact marginal, consistent with the mean |
| Evidence clock | ZOH gain g with a late/replay split | EE1's φ_h for late writes; φ^R = min(1, Δt/w_h) shared over replays by χ, scaled by β^R ≤ 1 |
| Confirmation weight | one ν for late writes and replays; ν_cap multiplied "on top" | **ν for late writes, ν_R for replays;** "off" replaces both by ∞ |
| Read | softmax over K columns and episodes | softmax over **the map's read at the present key** and episodes; spread with the n_eff correction; reduces exactly to EE1's read |
| Store-off arm | A2 differed from ED1-C in keys, seats and pooling | **A2 ≡ EE1's setting C**, by construction and by a unit test |
| Gradient budget | `regrad` re-encoding of 16 read entries per seat and every writer | none needed: keys are projections of stored logits |
| `keep_singular` | one level | unset, or three levels × three N_keep values, plus an `ages` coordinate (§10) |

### 0.2 Why the joint gain is consistent, and what the scalar arm keeps

- **Line (1) with the joint G** is the exact posterior mean of all J observations under the diagonal prior N(M̄, diag Σ̄). By push-through, Π(I + BΠ)⁻¹ = (Π⁻¹ + B)⁻¹ with B = A diag(Σ̄) Aᵀ, so G is symmetric. **Line (2)** is then the exact marginal posterior precision of each association: 1/(Σ̄_j − Σ̄_j² a_jᵀGa_j) = Λ̄_j / (1 − Σ̄_j a_jᵀGa_j) (ED2 §3.1, re-derived by CCED1). Together they are assumed-density filtering with the forward-KL projection (Opper 1998; Minka 2001). **So the certainty credited is exactly the certainty of the content moved.**
- **The scalar arm** is the same pair of lines with G = Π/D, D = 1 + tr(ΠB). CCED1 showed that for disjoint one-hot writers each slot's increment π_j/(1 + Σ_{i≠j} π_iΣ̄_i) is exactly the evidence for which the single-writer exact step would move the mean as far as the pooled step does (my check: 0.1000 against 0.1000).
- **Non-reflection, both forms, any writers, any evidence.** In the Σ̄-metric the error map is I − U G Uᵀ with U = diag(Σ̄)^{½} Aᵀ. Any symmetric G with 0 ⪯ G ⪯ (Π⁻¹ + B)⁻¹ gives eigenvalues in (0, 1]. The joint G meets this with equality. The scalar G meets it because Π^{½}BΠ^{½} ⪯ tr(Π^{½}BΠ^{½}) I. Private checks: [9·10⁻⁵, 1] and [5·10⁻⁴, 1] on 3,000 random sets of 1–10 sparse simplex writers each.
- **What remains approximate:** across steps, the diagonal projection drifts under a recurring spread key. Each slot becomes overconfident toward the mean-field rate, and the read along the same key becomes underconfident by the key's participation ratio (CCED1's new finding 1). The n_eff correction on the map item's spread repairs the second, and PIT by key support is logged (§9.5).
- **With replay, Λ is held evidence, not a posterior precision** (CCED1 ED3-m1). A replay re-presents data already counted once. The drift weight limits how much, and the evidence clock bounds the rate (§4.4). Calibration of the read is scored by L_pred through the H1 variance path, and PIT is reported separately with replay on and off (§9.5).

### 0.3 What the join still gives up

- **The yield** (size decides) is not in the main line. Size and certainty together take four assignments (Report 129). The arm A8 (EE1's setting S plus the store) compares them with the store on, at equal state.
- **Column-level competition in the read** (ED3's) becomes one map item. It is the arm `map_items = columns`.
- **A per-episode record of evidence already granted** (exact non-double-counting) would change a ring entry at every replay, which is a further state assignment. The drift weight reads the same information from the map.

---

## 1. The layout (frozen) and what EE2 adds

**Kept verbatim from ED1 §1** (no deviation): rows P = 910 in order [o, h, c] with F = 65 (`face_bs` 52, `head_deg` 3, `voice` 9 in VOICE_COLS order, the live speech row log(1 + min(`stt_word_emits`, 3))); `head_xyz` in E_in and the loss only; bins with edges (0, 0.1, 0.5, 1, 2, 5, 15, 60) s; K = 128 sparsemax slots from stored key logits re-normalised at the current T; one ring record per processed step; the pooled closing rule with C_max = 4 and a bounded backlog; gap invalidation of closing; the `lived` signature; G_τ and the H1 path; one map in seat order written and read by both seats.

**Added under ED1 §1.8:**
- **Ring length:** `ring_seconds` ∈ {∞, 409.6 s, 64 s} (the closing pointers still run over the last 64 s). The floor is ED1's 64-s ring, so with `ring_seconds = 64` the store holds only what EE1 already holds.
- **Fields:** birth surprise ε_j (130 fp16), partner tag (int16), kept bit, alive bit. Projected keys W_e ℓ_j and precisions are a cache, recomputed when θ changes.
- **Closing validity against store life:** a gap clears closing validity (ED1) and leaves records alive. A record's unclosed bins never close: `lived` cuts every window at the record's interaction end, so they read as not lived in the read and carry no evidence in a replay.
- **Blocks:** b = (o, h, group) with group ∈ {face, head, voice, words}, the K4 groups (ED1 §1.1): 2 × 7 × 4 = 56.

**Engineering (CCED2 G3, adopted):** the closing schedule (idx, w, ΔT, validity) and the lived targets (Ȳ, m) of late writes are computed for the whole chunk before the forward pass, outside autograd. The ring's logits are an append-only chunk tensor: the previous chunks' records detached and resident, this chunk's attached. Replay and read targets of past records come from the same session-resident `lived` prefix sums. `ee2_step` is a pure function of (inputs, state), with `reset` and gap handled per stream by `torch.where`.

---

## 2. Shapes, parameters, state, cost

### 2.1 Inputs and outputs (live parity; harness v2–v4)

- **Inputs:** EB6's per-person code E_in (128 per person), the continuous κ (6), u (EE1's operator rows plus the store's: the `ring_seconds` code, the `keep_singular` level, N_keep and `ages` codes, ψ, log(1 + n_gap)), Δt with log(Δt + 0.01 s) (CCED2 G8), gap, reset. The core does not read the coded `who_live` or `floor_live` one-hots.
- **Values, write targets, ε:** the 65 live channels from `lived`, clipped at the harness's per-stream level. Her rows come from the `need_acts_stored` (ϑ_N) source. Offline speech, onsets and released text are loss targets only.
- **Her live sources:** EE1's table (ED1 §4.7): the renderer's blendshapes and pose, voice frames on her TTS audio, and **the live recogniser run on her TTS audio for her words and text** (CCED2 G7). ED3's use of her released text is withdrawn. The bleed check stays in the Mac parity check.
- **Outputs:** r^s = [Π₀ o; Π₁ v; Π₂ M_t q^s; Π_κ κ^s; c^s] (3 × 7 × 16 + 16 + 512 = 864) to the harness's W_z, VIB and decoder; and (μ_lin, var_lin) = (L G_τ o, (L G_τ)^{⊙2} v) to the H1 hook. With the store off, κ ≡ 0 and r is EE1's r plus a zero block.

### 2.2 State per stream

| Part | Shape | Notes |
|---|---|---|
| M, Λ | [2, 7, 65, 128] each, fp32 | 2 × 116,480: exactly EE1's setting C |
| rates for the next step | [2, 7, 65] + [128] | held over gaps |
| k_{t−1}, κ_{t−1} | [2, 128], [2, 56] | |
| ring records | N × (logits 2 × 128 fp16, T f64, Δt, fidx, iid, ε 130 fp16, tag, bits) ≈ 800 B | N = `ring_seconds`/Δt plus ≤ N_keep kept records |
| key cache | N × 2 × (32 + 32) fp16 | recomputable |
| recorded live channels | N frames × 2 × 65 fp16, plus 60 s ahead | what `lived` reads; frames no alive record points into are pruned |

Live memory for a one-hour store: about 29 MB of records, 9 MB of key cache and 9 MB of recorded channels, plus 1 MB of map and certainty. That is about 50 MB per hour of lived time kept. With `ring_seconds = ∞` it grows with lived time; that growth is the operator's choice (§10).

### 2.3 Parameters (K = 128, C = 512; /tmp/claude-0/EE2/params.py)

| Parameter | Shape | Count |
|---|---|---|
| EE1's setting C core (W₀, log Λ₀, biases, ν, LN + MLP, heads, P_m, Π, L, T, w_ε) | ED1 §3 | ≈ 970,000 (EE1's figure governs) |
| W_qe, W_γ (episodic query and its precision), W_ρ (replay query), on c | 3 × (32 × 512 + 32) | 49,248 |
| W_e, W_Γ (episode key and precision from stored logits) | 2 × (32 × 128 + 32) | 8,256 |
| standing: LN on z_j (258), w_b, w_κ, b_κ, c_Γ, c_w | | 1,035 |
| map item's score: b^M, ζ per block | 2 × 56 | 112 |
| β^R head (14 row groups) on c^∘ | 512 × 14 + 14 | 7,182 |
| b_{νR}, b_{νd} per row group | 2 × 14 | 28 |
| Π_κ (56 → 16) | | 912 |
| MLP_θ's first layer and LN for the 62 new inputs (κ_{t−1}, store codes) | 62 × 576 + 124 | 35,836 |
| G_need on q̂^∘ and q̂^ρ (configuration; zero and frozen on Seamless) | n_d × 32 × 2 | 0 trained |
| **Core total** | | **≈ 1.07 M**, inside EB6's 1.0 M ± 10 % |

### 2.4 Cost per frame, live (both seats, R = 4, J = 10; a one-hour store, N = 36,000)

| Part | Multiply-adds |
|---|---|
| EE1's setting C (forgetting, late terms, write, certainty, reads, prior read) | ≈ 3.3 M |
| pair products of the J writers per bin (7 × 100 × 128) and B = A diag(Σ̄) Aᵀ per row as **one matrix product** [P, K] × [K, J²] | ≈ 11.6 M (≈ 6.4 M using symmetry) |
| innovations and the mean update for the 8 replay observations | ≈ 1.9 M |
| one 10 × 10 Cholesky and solve per row (910) | ≈ 0.4 M |
| diag(AᵀGA) per row as **one matrix product** [P, J²] × [J², K] | ≈ 11.6 M (≈ 6.4 M) |
| episodic and replay scores, 3 queries × N, as one product of quadratic features (width 98) | ≈ 10.6 M |
| values and second moments of 2 × 128 read records | ≈ 0.5 M |
| encoder, heads, new projections | ≈ 1.8 M |
| **total** | **≈ 30–42 M per 100-ms frame (0.3–0.4 GFLOP/s)** |

- The joint gain costs about 13–25 M more than the scalar arm. No tensor of shape [P, J, K] is ever formed: both J-contractions are matrix products against the [J², K] pair products (CCED2 G6's concern for three-operand einsums does not arise).
- The score term grows linearly with the store: about 0.2 GFLOP/s more per 10 hours kept. The top-64 truncation keeps the value side constant.

### 2.5 Training memory (B = 64, L = 600; arithmetic from the shapes, not measured)

| Item | Per stream-step | Total |
|---|---|---|
| EE1's setting C step saved for backward (with `torch.compile`'s recompute partitioner or EE1's hand backward) | ≈ 3.8 MB | |
| joint gain: B, its Cholesky factor and G per row ([910, 10, 10] fp32 × 3), pair products per bin, replay innovations and evidence | ≈ 1.6 MB | |
| read: 2 × 128 gathered values (bf16), scores and weights of the selected records only (top-k needs no gradient on the rest) | ≈ 0.5 MB | |
| **per stream-step** | **≈ 5.9 MB** | |
| one recomputed segment (checkpoint every 25 steps): 64 × 25 × 5.9 MB | | ≈ 9.4 GB |
| segment-boundary states (M, Λ, rates, κ ≈ 1 MB) × 24 × 64 | | ≈ 1.5 GB |
| session-resident ring (logits, ε, metadata ≈ 20 MB per stream) and `lived` prefix sums (CCED2 ED3-m2) | | ≈ 2.5–3.5 GB |
| harness head with 4 horizons, transients | | ≈ 2.5 GB |
| **peak, L = 600** | | **≈ 16–17 GB** |
| **peak, L = 1,208** (49 boundaries) | | **≈ 17.5–18.5 GB** |

This fits one 24-GB card at B = 64. Checkpointing every 10 steps brings the L = 600 peak to about 12–13 GB, at about 15 % more time.

### 2.6 Time

- Per step: CCED2's G5 estimate for setting C is 6–11 ms (memory-bound). The joint gain adds about a third of C's traffic plus a batched solve of 58,000 10 × 10 systems; the store adds the score pass over the cached keys and the gathers. **≈ 9–16 ms per step, ≈ 3.9–6.9 h per epoch** (1.56·10⁶ steps at B = 64). That is close to CCED2's corrected 3.5–6.5 h for ED3, without `regrad`.
- **A gate run** under CCED2 G9's single rule (three passes over 2 % of sessions, capped at 2 h) is about 6 % of an epoch: **≈ 0.25–0.4 h**.
- A1′ trains as one masked-attention layer over each whole session: ≈ 0.5–0.8 h per epoch.

---

## 3. Training data and objective

### 3.1 Data

- Seamless Interaction, `official_split = train`, through EB6's session cache and stream iterator. One stream is one session with its interactions chained in a fresh random order each epoch, and one random "her" per stream per epoch; both seats run in one pass.
- Selection on `eval_disjoint` dev. Tests on `eval_disjoint` test and the person-disjoint `v3_split` test.
- Other dyadic face-and-voice corpora count only if the operator extracts them with the same pipeline (training/data/). Shapes were read from training/data/README.md and the ED files. No data was opened.

### 3.2 Streams (identical for EE2, every arm and every baseline it is paired with)

- **Gap law (harness v3):** δt_gap = 0 with probability 0.1, otherwise log-uniform on [10 s, 1 day]. A gap is presence 0, no late writes, closing validity cleared, records alive. Carry gain reported per gap decade.
- **Gap substeps:** n_gap ∈ {0, 1, 8, 32} per gap, drawn crossed with the absence clock (EE6 §2.6). Rates are held over every substep. **With no replay, n substeps compose exactly into one step** (stabilised forgetting composes; private check 1·10⁻¹⁵). What substeps add is only replay and its consequences. At n_gap = 0 the gap is EE1's single forgetting step.
- **Decimation per stream per epoch** (CCED2 G2 (a); EE6 §3.2), plus the 2 % jitter drop, with ED1's pooled closing rule (G2 (b)). So the backlog path is tested but almost never taken.
- **Store loss** ψ ∈ {0, 0.1, 0.25, 0.5, 1} per stream: at each interaction start after the first, the store is cleared with probability ψ, after the gap's replay substeps (kept records too, since a restart without a persisted store loses them). ψ is in u.
- **The operator rows** are drawn once per stream from the data seed (EE6 §2.1): `innovation_bound` (EE6 §2.2: off 0.25, learned 0.15, 8/4/2 0.2 each, the data clip at ±2ι on the same draw), `keep_singular` (§10), `ring_seconds` ∈ {∞, 409.6, 64} s, `certainty_bounds` r_min ∈ {0, 1/h, 1/10 min}, `self_write`, `k4_write`, `k4_reading` and the K4 phase (EE6 §2.4).
- Each stream's first chunk starts at a random offset, so gaps fall at random positions inside chunks.

### 3.3 Objective

EE1's objective, unchanged, so that A0 and A2 are trained on the same loss:

  L = L_pred(∘) + λ_• L_pred(•) + β Σ_t Σ_d max(λ_fb, KL_d) − α InfoNCE(real run only)  (+ α_s L_state as EE1's arm)

- **L_pred** is EB6's masked likelihood of both people's 69 channels and the words group, at horizons log-uniform on [0.1, 30] s, late-half targets, masked at interaction ends and gaps. Its Gaussian mean is μ_lin + μ_D and its variance σ²_lin + σ²_D, with μ_lin = L G_τ o and σ²_lin = (L G_τ)^{⊙2} v. **The read's spread, map and episodes together, is scored by the common likelihood itself.**
- λ_• and α_s take EE1's defaults (ED1: λ_• logged, α_s = 0; CCED2 proposes λ_• = 0 in the seeded runs). Whatever EE1 fixes, A0 and A2 use the same values. EE2 adds no term of its own, so the harness v3 "extras off" report is shared with EE1's.
- **There is no term for the store, replay or certainty.** They are trained only by how they change later forecasts.

### 3.4 Why this objective trains the guard against inflated certainty

- If replay inflates Λ beyond what the futures support, three things follow, and each costs L_pred:
  - the gain of every later write on that association falls, so the map stops following what she lives;
  - the map item's score ζ · log(Λ/Λ₀) rises, so the read leans on an overconfident map against the remembered moments that contradict it;
  - its state spread falls below the realised error. The decoder can add variance but cannot subtract it, so this costs least directly, which is why the first two routes matter.
- The gradient reaches ν_d, ν_R, β^R, ω and the replay query through all three.
- The `alpha_s = 1` arm adds EC6's direct state-read likelihood. It is EE1's arm and is not budgeted here.

### 3.5 How slow rates get gradient under 60-s truncation (harness v3)

As EE1 (ED1 §4.6): mainly through the sampled gaps that fall inside chunks, where ∂ρ/∂r carries Δt_gap. EE2 adds one route. Replay substeps during a gap re-add evidence in proportion to drift, so the post-gap loss sees both what forgetting removed and what replay restored, and the gradient separates the two through β^R and ν_d. What no data fixes: rates beyond about a session. The gap is sampled, not measured, and that is why `absence_clock`, `certainty_bounds`, `gap_steps` and `partner_drain` are configurations.

### 3.6 Recipe

- B = 64 streams; L = 600 processed steps for A0, every arm and the GRU (H5); the paired L = 1,208 run for A0 (two boundaries on a quarter of batches). State carried and detached across chunks.
- Checkpoint every 25 steps (every 10 if the measured peak exceeds 20 GB).
- bf16 matrix products; fp32 M, Λ, reciprocals, the J × J solve, scores and sparsemax logits; ring logits fp16; T float64 outside the compiled step (precomputed schedule).
- AdamW, lr from EE1's gate for setting C (reused, since A0 shares its code and parameters), cosine decay, 1,000 warm-up steps, weight decay 0.01 (not on W₀, Λ₀, b^M, static biases), clip 1.0. `torch.compile` with CUDA graphs per chunk.
- **Initialisation (initialisations, not laws):** EE1's setting C (slot lifetimes log-spaced over 1–60 s; Λ₀ = 1; ω ≈ 1; ν = 5; T so that about 8 slots are in a key's support). Then ν_R = ν; ν_d = 1; β^R = 0.5; ζ_b = ½; b^M so that a newly lived record starts 3 logits below the map item; hazards κ_j so that record lifetimes span 10 s–10 h; Γ and γ floors 0.1, ceilings 10; W_e, W_Γ small.
- **Curriculum:** EE1's (single interactions for the first 15 %, then chained streams), with store loss, `ring_seconds`, `keep_singular` and n_gap on from the first chained step.
- **ν and ν_R are fitted on QC-clean frames only** (QC-flagged frames enter as presence 0 at every level). The learned u is logged on QC-clean residuals above 4 SD, separately from all residuals (CCED3 G1).

---

## 4. Properties

### 4.1 The store-off identity (the slot's nesting)

**Store off** means: `ring_seconds = 64` with no read (𝓡 = ∅), R = 0, the store's codes and κ at 0. Then:
- line (1) has J = 2, and G is EE1's 2 × 2 joint solve: Π(I + BΠ)⁻¹ with B the 2 × 2 matrix of K diag(Σ̄) Kᵀ, which is `kalman2`'s closed form;
- line (2) is EE1's moment-matched certainty;
- line (3) is a softmax over one item, so o = M_t k and v = Λ_t^{⊙−1}(k ⊙ k)/n_eff, which is EE1's read;
- x is EE1's x, because the added inputs are 0;
- gap substeps with π = 0 compose into EE1's single gap step.

So **A2 = EE1's setting C**, and its runs are EE1's runs. This is pinned by a unit test that runs both modules on the same inputs (§8.2). Any later change to EE1's setting C reaches EE2 through the shared module.

### 4.2 The map's fixed point (one-hot addresses, stationary gates)

With one-hot addresses, the joint step and the diagonal certainty are exact, and lines (1)–(2) are the information form η = Λ ⊙ M even with several writers on different slots (which was false for ED3's pooled step; CCED1 ED3-S1). With a forgetting rate a and an expected evidence rate ε_k per slot:

  M*_{pk} = (a Λ₀ W₀ + ε_k Ȳ_{pk}) / (a Λ₀ + ε_k),  Λ*_{pk} = Λ₀ + ε_k / a,

where Ȳ_{pk} is the evidence-weighted mean of the lived futures written into slot k: the late futures at rate φ · u, plus the replayed futures at rate β^R χ φ^R u_R d. With spread addresses the statement is the one-hot limit (CCEC1 EC2-m3).

### 4.3 What replay does that a late write cannot

- A late write is evidence about a moment when its future closes. Afterwards its certainty decays at the association's rate, and its mean relaxes toward W₀ in proportion to the certainty lost: the deviation decays as c e^{−at} / (1 + (c − 1)e^{−at}), with half-life (1/a) ln(1 + c) (ED2 §3.3, re-derived by CCED1).
- A replay of that moment, chosen later by the replay query, re-adds evidence in proportion to how far the map has drifted from what the moment showed. That restarts the plateau. **Replay during an absence is therefore consolidation in the precise sense: what is re-written is both restored and held longer.**
- What replay cannot do: re-certify a moment whose future equals the population's. Its drift stays near 0, because M̄ relaxes toward W₀, which is what it showed. Living does that. `replay_evidence = full` is the arm without the guard.

### 4.4 The guard against repeated replay

Five parts, each learned or structural; none is a fixed cap on a moment.
1. **The evidence clock** (structural): Σ_replays β^R χ φ^R ≤ φ^R ≤ 1 per row and step. All replays together add at most one step's lived time of evidence.
2. **The drift weight** d = ε̃²/(ν_d + ε̃²). Its limits are the two naive joins: ν_d → 0 gives every replay full evidence, and ν_d → ∞ gives replay that moves means only.
3. **The replay confirmation weight** u_{ν_R}. Its product with d, (ν_R + 1)ε̃² / ((ν_R + ε̃²)(ν_d + ε̃²)), is 0 at no drift, peaks at ε̃² = √(ν_R ν_d) with value (ν_R + 1)/(√ν_R + √ν_d)², and falls for contradictions. Checked at four (ν_R, ν_d) pairs. **The peak is a learned bound,** set by two learned numbers per row group (the EE3-slot request in CCED1 §9).
4. **Forgetting:** Λ ≤ Λ₀ + π_max u_max / (1 − e^{−r_min Δt}) with r_min > 0, where u_max = (ν + 1)/ν < 2 because ν > 1. At r_min = 0 there is no ceiling; that is the operator's `certainty_bounds`.
5. **The loss** (§3.4).

### 4.5 The singular evening in this design: a "keep" side for every "dilute" side

| Where a singular moment could be diluted | Its "keep" side |
|---|---|
| The late write's Student-t weight u_ν (learned on Seamless, whose extremes are mostly tracking glitches; CCED3 G1) | `innovation_bound = off` sets ν = ∞: **an override, not a multiplier** |
| Replay's restoring of a faded singular association: with one ν this was u·d ≈ 0.17 at 5 SD and 0.05 at 10 SD (ν = 4, ν_d = 1), against ≈ 0.5–0.9 for ordinary drift (CCED3 ED3-S1) | **ν_R, separate and learned,** so the data can discount glitches at birth and still let chosen replays restore. With u_R neutral, d alone is 0.96 at 5 SD and 0.99 at 10 SD. "off" sets ν_R = ∞. The arm `replay_conf = off` (u_R ≡ 1 at every level) is decisive and budgeted (§9) |
| The drift weight d | none needed: d rises monotonically in ε̃², so it never discounts an extreme moment; it discounts only what the map already holds |
| First-in-first-out eviction from the store | `keep_singular` (§10), sampled at three levels × three N_keep values |
| A kept record's standing ageing by its hazard | `keep_singular.ages` ∈ {learned hazard, none}, sampled when `keep_singular` is on (new; flagged for EE6 §2.3) |
| The data clip | on the same draw: none at "off" |

Nothing here chooses keep or dilute. Every keep side is a configuration trained in its range, and the default is the operator's.

### 4.6 Boundedness and finiteness

- **Λ ≥ min(Λ₀, Λ_init) > 0.** The denominator 1 − Σ̄ ⊙ diag(AᵀGA) lies in (0, 1]: for the joint G it is Σ_post/Σ̄; for the scalar G, Σ̄_j π a_j² / D < 1. It is clamped at 10⁻⁶ with the clamped share logged.
- **No 0/0 at the first step or after a gap** (CCED2 ED1-S1): zero pooled keys give zero columns of A with π = 0, which is exact in the joint solve. `lived` returns Ȳ = 0 where Σwm = 0. Square roots in h_ι are floored. n_eff is evaluated on k_t, which lies on the simplex and is never zero. The read's softmax always contains the map item, so it is never empty. Unit test: the first step after a reset and after a gap is finite with finite gradients.
- **The map stays in a ball** set by the largest target and Λ₀: each row's step is a contraction toward its writers' targets (§0.2), and forgetting pulls toward W₀.

---

## 5. Why the objective makes her state carry what brief.md's Principles ask

- **A state that persists and is learned by living (Goal; Long-term goal).** With θ frozen live, the store, the map and its certainty keep changing her. The loss is lower on later interactions under store loss or a 64-s ring only if late writes and replay moved what mattered into the map with enough certainty to survive the gap.
- **Two learned answers to "what lasts", separable by arms:** which moments are written again (replay; A4, and A1′ against A2), and how firmly each association is held (certainty counted in confirmations; inherited from EE1, where it is tested against GDN-κ). The size answer is A8.
- **Him through her own body (Principle 3).** Both seats write and read one map in seat order, and both read the store, each in its own order. His lived futures enter her map through his seat. Mirroring may be learned or not (D171).
- **Her head is a habit prior (EB6 §1.2).** W₀, Λ₀ and the decoder hold the population's π₀. What living rewrites is named: the store, M − W₀ and Λ − Λ₀.
- **"Never written" against "confirmed equal to the population"** (Λ − Λ₀ against M − W₀), EC6's distinction, is kept.
- **Nothing is named (2026-12-13 rule; Principle 2).** Bins, blocks and groups are horizons and sensor groups. No term names a situation, an act or an emotion.
- **Affect reads are reads of the operation (X3 C4), driving nothing:**
  - κ per block (one remembered moment against consolidated life);
  - the read's spread;
  - the information gained per frame, ½ Σ log(Λ_t ⊘ Λ̄_t);
  - the certainty restored by replay over an absence;
  - the mean evidence weight ū (ED2's "how far the present runs against what she held firmly").
- **Homeostasis (Principle 6).** Nothing about him is maximised. Every term is a proper score of both people's futures or a discrimination of his real future.
- **What the objective cannot give:** rates beyond about a session; satiation and need (Seamless has no body block, so need enters only queries, X3 D6).

---

## 6. Comparison with existing operations

| Operation | Shared | What EE2 does that it does not |
|---|---|---|
| **Softmax attention** (and FoX) | (3) is masked softmax attention with a Mahalanobis kernel, per-record time slope and per-block causal masks; with the map item fixed it is one layer of the whole-session Transformer with future values (A1′) | Values are futures that fill in. One extra item in the same softmax is a written state, whose weight is its certainty at the key and whose spread is its uncertainty. Live cost is bounded by the store and K |
| **S4, Mamba, LRU** | ZOH steps exact in Δt | A vector state cannot recall arbitrary past items (Zoology bound; Arora et al. 2023); the store can. The decay of an entry depends on its own certainty, so the transition is nonlinear in the state |
| **Linear attention, DeltaNet, Gated DeltaNet** | (1) is a delta rule on a matrix memory against the decayed map | The gain is per association from its own evidence and solved jointly over several writers. Forgetting is toward a prior with certainty-stretched lifetimes. Writes are late (per horizon, when the future is known) and again by content-chosen replay. GDN-κ (EE1's) is the certainty-frozen nesting without the store |
| **Fast weights** (Ba et al. 2016) | a decaying associative matrix | hetero-associative (context → lived future of both people), error-correcting, second-order, written late and by replay |
| **TTT, Titans, Longhorn, Mesa/MesaNet** | online regression inside the forward pass | A robust second-order step whose diagonal curvature is state, with replayed observations. Titans attends over a window and a memory too, but writes in stream order by a surprise gradient; here the memory is written late and by replay, and competes with episodes by certainty |
| **Kalman Delta Networks; Kalman Linear Attention** (as CCEC1 and CCED1 read them) | a Kalman gain on a delta memory; a precision recursion with a precision-dependent forget gate | Per-association certainty (KDN's is per key channel, shared across values); forgetting toward a population prior; Student-t evidence; writers that are lived futures, late and replayed; replay that re-adds evidence under a drift weight; a read mixing exact episodes with the filter's mean |
| **LSTM, GRU, sLSTM** | gates that read the previous read | no exact episodes; no per-binding confidence |
| **NTM, DNC, memory networks** | content addressing | Episodes are never edited (their values are recorded); only the map is written. DNC's usage is a per-slot scalar for allocation; Λ is per association and sets gain, lifetime, standing and spread |
| **Memorizing Transformers, kNN-LM, NEC** | an external store read by top-k; NEC's values are outcomes | Their retention is FIFO or LRU and nothing consolidates. Here standing is learned, kept records are an operator row, and a certainty-bearing map learns from the store |
| **Compressive Transformer, Infini-attention** | an exact local memory plus a compressed one | Their transfer is at eviction, in order (arm A5′ of ED3, not budgeted); here it is by late writes and learned replay at any time, including input-free gap substeps |
| **Complementary learning systems, MbPA, MERLIN, prioritised replay; EWC, online EWC, SI** | a fast store and a slow learner with replay; importance-weighted consolidation | The slow learner is a state, so consolidation runs live with θ frozen. Line (2) with Λ₀ = 0, one-hot keys and ν = ∞ is online EWC's running Fisher per association; with the Student-t weight it is the observed Fisher, i.e. importance as contribution (SI's idea), per association. Replay adds Fisher for re-presented data, which EWC forbids as double counting; the drift weight is the learned answer. Mattar and Daw's gain × need is expressible by the replay score, not set |

**What EE2 can represent or learn that none of these does alone, and that EE1 does not:**
- an exact lived moment and a certainty-weighted consolidated expectation competing per block, the latter weighted by its evidence at the key;
- replay that raises an association's certainty after the fact, exactly as far as it moves the mean, without certifying what the map already holds;
- a read spread that separates "a remembered moment disagrees with my consolidated expectation" from "my consolidated expectation is itself uncertain";
- a singular moment kept exactly (`keep_singular`) beside a map that may have diluted it.

**What it is not.** It is not more expressive than a whole-session Transformer with future values, which is the upper bound. Its claim is an inductive bias: bounded live cost, learned consolidation, calibrated persistence, trainable on scarce two-person data.

---

## 7. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file (reports) | Where |
|---|---|---|
| Episodic store whose values are what followed, filled per bin | X1 S8 (R22 A8, R25 C10, R27 Fx2, R31 J4) | V_j; block masks |
| Records with keys recomputed under current weights; pointers into the stream | X3 A7 (R111 DI3, R112 DJ1) | episode keys from stored logits; `lived` |
| Evidential records with per-coordinate precision | X3 A1 (R77 CA1, R78, R80) | Γ_j, γ |
| Memory carrying its own uncertainty; diagonal Kalman step with a floor | X1 U10 (R27 Fn5, R30 H6, R23 F7, R24 B3; CF4) | Λ; lines (1)–(2); floor Λ₀ |
| Evidence-counted gain | X3 B2 (R77 CA1, R78 CB1, R85 CI1) | G |
| Matrix fast weights written by a delta rule | X3 A3 (R79 CC5, R80 CD4) | (1) |
| Consolidation, fast to slow transfer | X2 I19 (R52 AD3, R53 AE2, R46 X1) | replay re-adding evidence (kin: the gate is learned replay and drift, not ‖ΔW_fast‖) |
| Forgetting in the variance | kin to X3 B6 (R86 CJ6, R87 CK6) | Λ relaxes to Λ₀; means by lost certainty |
| Learned forgetting hazards, log-spaced | X3 B5 (R77 CA1, R78 CB2, R81 CE2) | κ_j; ρ |
| Bounded influence (Student-t) | X3 B11 (R88, R89) | u_ν, u_{νR}; `innovation_bound` |
| Event-gated write by innovation | X3 B1 (R123–R125); X2 I9 (R35, R39) | ε̃ in evidence, ε_j in standing, ē in ρ |
| Conserved competition for capacity | X2 I12 (R39 Q3, R43 U3) | one softmax per block; Σ χ = 1 under the evidence clock |
| Elapsed-time step; a gap is one or more steps | X3 B7 (R79, R80 CD4, R122–R124) | ZOH forgetting, held rates, gap substeps |
| Presence as missing data | X3 B8 (R77 CA1, R120 DR1) | m; block masks; π = 0 |
| Births at zero weight | kin to X3 B13 (R119 DQ1, R123 DU2) | a record's bins absent until lived; a new partner at (W₀, Λ₀) |
| One law in two seats | X2 I2; X1 S2; X3 A8 | seats with tied weights; seat-ordered rows |
| Population slow weights plus per-person fast state | X2 I5 (R53 AE1, R54 AF1); X3 D4 | (W₀, Λ₀) against store, M − W₀, Λ − Λ₀ |
| Own acts as known inputs | X3 B3 (R81, R124, R125) | `self_write`; ϑ_N as `lived`'s source |
| Act residual | X2 I28 (R35, R36) | bin-0 innovation in x and ε_j |
| Predict both; bottleneck; contrast on the real run | X2 I32, I31; X3 D1–D3; X1 T1 | EB6's loss |
| Affect as reads of the operation | X3 C4 (R89 CM6, R112 DJ1) | §5 reads |
| Need keys a read, never shifts a mean | X3 D6; X2 I23 | `need_query` on q, q̂^∘ and q̂^ρ (off) |

**From outside the X-files** (as cited and checked by CCEC1 and CCED1; none re-read for this file): stabilised forgetting (Kulhavý 1987; Kulhavý and Zarrop 1993); assumed-density filtering and its two projections (Opper 1998; Minka 2001); the Student-t measurement weight, here in its predictive-score form (Agamennoni, Nieto and Nebot 2012; Roth, Özkan and Gustafsson 2013, with CCED1's naming correction); Kalman Delta Networks; Kalman Linear Attention; Mesa/MesaNet; EWC, online EWC, SI. The participation-ratio correction is CCED1's.

**Left out, and why:**
- **The yield** (four assignments with certainty): the arm A8 at equal state.
- **ED3's per-column-support denominator** (ED3 §12.3): dropped, as CCED3's EE2 slot allows ("proven non-reflecting or dropped"). The joint gain makes it unnecessary, and the scalar arm keeps the proved per-row denominator.
- **`regrad` and φ-stream keys:** the arm `key_source = stream`.
- **The late-share split:** replaced by ED1's pooled closing rule.
- **EB4's learned eviction:** the ring is FIFO in seconds with `keep_singular`. ED3's A7 is not budgeted.
- **A full or low-rank covariance per row:** 910 × 128² numbers per stream.
- **A volatility tier:** a fourth line; the slot-rate head reading ē has its role.
- **Per-episode bookkeeping of granted evidence:** a further state assignment (§0.3).
- **Reconsolidation of episodes, mixtures per association, momentum:** as in ED3.
- **Hand laws, named situations, certificates.**

---

## 8. Implementation

### 8.1 Modules (additions to EE1's `mapfamily/`)

```
mapfamily/
  second/cert.py   + kalman_joint(Bp, pi): Cholesky of I + Π^½ B Π^½ per row; scalar_gain(Bp, pi) for the arm.
                     kalman2 becomes kalman_joint at J = 2 (kept as a test oracle)
  store/ring.py    StoreRing: append-only chunk tensor over EE1's KeyRing; alive/kept/tag/eps fields; FIFO by seconds;
                   keep_singular (level, N_keep, ages); store loss; prune of unreferenced stream frames
  store/keys.py    episode keys and precisions from stored logits (cache); key_source = stream arm (phi + regrad, ED3 §2.6)
  store/replay.py  replay scores, top-R, chi; writer stacking with the late writers per bin (A [B,7,J,K]; y, m [B,2,7,65,J])
  store/read.py    block_mix: map item + top-64 settled + top-64 filling per seat; second moments; kappa; k4_reading masks
  store/evidence.py replay evidence (beta_R, chi, phi_R, u(nu_R), drift); the innovation_bound override for nu and nu_R
  core.py          MapCore with flag store = off | on; off is exactly EE1's setting C
```

### 8.2 Unit tests (code tests, not experiments)

1. **Store-off identity:** EE2 with store off against EE1's setting C on the same inputs, state and weights: outputs, state and gradients equal to fp32 tolerance, over 600 steps with gaps and jitter.
2. **Joint gain:** against a brute-force posterior (mean and marginal precision), J ∈ {1, …, 10}, random zero evidence.
3. **Non-reflection:** eigenvalues of the error map in [0, 1] for the joint and scalar gains.
4. **Gap substeps:** with replay off, n_gap ∈ {1, 8, 32} equals one step.
5. **First step and after a gap:** finite outputs and gradients.
6. **Checkpoint recompute:** a segment recomputed under checkpointing gives identical ring contents (no double append).
7. **Leak test (H3):** permuting frames after T_t changes no value, target or score used at t.
8. **Override:** at `innovation_bound = off`, every u ≡ 1 (EE6 §2.1's row-compliance test).
9. **K4 rows:** EE6 §2.1's compliance tests for `k4_write`, `k4_reading` and the readings (§10).

### 8.3 Forward pass (29 lines; /tmp/claude-0/EE2/fwd.py)

```python
# B streams; seats s=0 her,1 him; rows [o 2,h 7,c 65]=P 910; K=128; per row J=2 late + 2R replay observations (R=4, J=10)
def ee2_step(e, kap, u, dt, gap, st, sch, W, cfg):           # sch: EE1's closing schedule for the chunk (idx,w,dT,Y,m), no autograd
    M, L, ring, kp, rt, kq = st                                # M,L [B,2,7,65,K]; ring append-only: logit [B,N,2,K], T, dt, fidx, eps, tag, kept, alive
    Tg = cfg.absence_clock(dt, gap, u)                         # [B] Δt that decays, hazards and the replay clock see (own.time)
    rho = exp(-bc5(Tg) * (rt.row[..., None] + bc5(rt.slot) + bc5(cfg.r_min(u))))           # [B,2,7,65,K], rates held over gaps
    Lb = rho*L + (1 - rho)*W.L0; Sb = 1/Lb; Mb = W.W0 + rho*L*Sb*(M - W.W0)                 # forgetting (underbraced in (1))
    Kl = einsum('bhi,bhisk->bhsk', sch.w, sparsemax(bgather(ring.logit, sch.idx)/W.T))       # EE1's pooled late keys [B,7,2,K]
    hd = W.H(W.mlp(LN(W.build_x(e, kap, u, Mb, Lb, Kl, sch, kp, kq))))                      # EE1's x + κ_{t-1} + store codes
    kE, GE, bE = W.ep_keys(ring, st.T, u)                      # [B,N,2,32] x2 from stored logits (cached); [B,N,2] standing
    lr = (-.5*maha(hd.qr, 1, kE[:, :, 0], GE[:, :, 0]) + bE[:, :, 0]).masked_fill(closing(sch.idx) | ~ring.alive, -inf)
    jr = lr.topk(R).indices; chi = softmax(lr.gather(1, jr), -1)                             # [B,R] replayed records, weights
    Kr = sparsemax(bgather(ring.logit, jr)/W.T); Yr, mr = lived(bgather(ring.fidx, jr), clip=cfg.clip(u))   # [B,R,2,K]; [B,R,2,2,7,65]
    A, y, m = stack_writers(Kl, sch.Y, sch.m, Kr, Yr, mr)      # A [B,7,J,K]; y, m [B,2,7,65,J] (late first, then replays x seats)
    PA = einsum('bhik,bhjk->bhijk', A, A).flatten(2, 3)        # [B,7,J*J,K] pair products: no [P,J,K] tensor is formed
    Bp = einsum('bohck,bhqk->bohcq', Sb, PA).unflatten(-1, (J, J)); inn = y - einsum('bohck,bhjk->bohcj', Mb, A)
    pi = evidence(m, inn, Bp, hd, chi, sch.dT, Tg, u, W, cfg)  # late: EE1's; replay: β^R χ φ^R u(ν_R) drift; 'off' sets ν=ν_R=∞
    G = joint_gain(Bp, pi) if W.gain == 'joint' else scalar_gain(Bp, pi)                     # [B,2,7,65,J,J]
    M1 = Mb + Sb*einsum('bohcj,bhjk->bohck', (G @ inn[..., None])[..., 0], A)               # eq (1)
    L1 = Lb/(1 - Sb*einsum('bohcq,bhqk->bohck', G.flatten(-2), PA)).clamp_min(1e-6)         # eq (2)
    k, q = sparsemax(hd.l/W.T), sparsemax((hd.q + cfg.need(u) @ W.Gn.T)/W.T)                # [B,2,K]
    V0 = einsum('bohck,bsk->bsohc', M1, k); S0 = einsum('bohck,bsk->bsohc', 1/L1, k*k)/neff(k)   # map item, n_eff-corrected
    s0 = W.bM + W.zeta*blockmean(einsum('bohck,bsk->bsohc', log(L1/W.L0), k))              # map item's score [B,2,56]
    sE = -.5*maha(hd.qe, hd.ge, kE, GE) + bE.transpose(1, 2)   # [B,2,N] episodic scores, each seat in its own order
    Jr = cat(topk_in(sE, ring.settled, 64), topk_in(sE, ring.filling, 64), -1)              # [B,2,128] read set
    Ye, me = lived(bgather(ring.fidx, Jr), seat=True, k4=cfg.k4_read(u))                    # [B,2,128,910]; block masks [B,2,128,56]
    o, v, kap_ = block_mix(s0, V0, S0, sE.gather(2, Jr), Ye, me)                            # eq (3); v = o2 - o^2; κ [B,2,56]
    r = cat(W.Pi[0](o), W.Pi[1](v), W.Pi[2](einsum('bohck,bsk->bsohc', M1, q)), W.Pk(kap_), hd.c, -1)   # -> harness W_z, VIB, D
    ring = ring.append(hd.l, dt, gap, eps=W.inn0n(inn, Bp, hd), tag=u.partner).evict(u)     # functional; FIFO in seconds + keep_singular
    return (r, W.L(o), W.L2(v)), (M1, L1, ring, k, W.rates(hd, inn, Bp, A, m), kap_)
```

Notes:
- At a gap the step is called n_gap times with Δt/n_gap and `gap = 1`: the schedule is empty (π^L = 0), rates are held, and replay runs. The read on gap substeps feeds nothing and can be skipped.
- `W.rates` reads the per-slot surprise ē of the **late** writers only (EE1's), so that replays of drifted moments do not speed forgetting.
- `evict` keeps at most N_keep records whose age-free standing (β_j without the age term) exceeds the running percentile level. When the kept set is full, the lowest-standing kept record goes first. At `ages = none` the age term is dropped from kept records' scores.
- At `reset`: an empty store, M = W₀, Λ = Λ₀, rates at their biases, κ = 0.

---

## 9. Decisive arms, decision rule, gate, budget

### 9.1 Arms (each a flag of the same code)

**Decisive, with full runs:**

| Arm | Setting | The claim it decides |
|---|---|---|
| **A0 J-C** | default | this file |
| **A2 store off** | §4.1 | **≡ EE1's setting C**; runs shared with EE1, at no cost here |
| **A1′ store only, attention form** | Π ≡ 0 (map fixed at W₀, Λ₀; the map item is a constant population read); c from present inputs only (EE1's key-dependent inputs off), so the whole session trains in parallel as one masked-attention layer | **EB2's claim** against the whole-session Transformer, and "the map helps the store" against A0 |
| **A4 replay without certainty** | `replay_evidence = mean_only`: replays enter the mean step; line (2) receives only the late writers | "**replay raises certainty after the fact**" |
| **R-off** | `replay_conf = off`: u_{νR} ≡ 1 at every level (late writes keep ν) | the singular-evening arm (CCED3 ED3-S1 repair 4); which replay form is the default |

**Gate only, each with a pre-registered trigger for a full run (drawn from the shared reserve):**

| Arm | Setting | Trigger for a full run |
|---|---|---|
| A1 | store only, recurrent (Π ≡ 0, feedback kept) | replaces A1′ in the full runs if it beats A1′ at the gate |
| A4′ naive J-C | `replay_evidence = full` (ν_d ≡ 0, u_R ≡ 1) | the gate's 68 % coverage of A0 on rows written mostly by replay falls outside 55–80 % |
| A8 size with the store | second state = S (EE1's setting S) with store and replay; the replay write enters S's write | its gate dev NLL at 2–30 s is within A0's gate margin |
| `gain = scalar` | CCED1's (3′) | it is within A0's gate margin and ≥ 20 % faster |
| `key_source = stream` | ED3's φ keys with `regrad` | it beats A0 at the gate (CCED2 ED3-S2) |
| `map_items = columns` | ED3's column-level read | it beats A0 at the gate |

Not budgeted (named only): `cov_form = meanfield`, `t_weight = vb1`, A5 (uniform replay), A5′ (transfer at eviction), A6 (Λ frozen with the store), A7 (learned eviction), A9 (K = 8 with a 64-s store), `alpha_s = 1`, `psi_decoupled`.

### 9.2 Decision rule (pre-registered)

- **J-C counts** only if A0 beats **both A2 (EE1's setting C) and the better of A1/A1′** on L_pred at 2–30 s, on interactions k ≥ 2, at `innovation_bound = off` (CCED2 ED1-m3: headline at the unclipped level), under store loss (ψ = 1 at evaluation) or the 64-s store, by more than both twice the seed SD and the bootstrap half-width. Otherwise it is scored as whichever arm wins. Also reported at ψ = 0 with an unbounded store.
- **"Replay raises certainty after the fact"** needs A0 to beat A4 on NLL, or on calibration at equal NLL, in the first five minutes after gaps with n_gap ≥ 8.
- **The replay form:** R-off becomes the default replay form (an arm choice, never the operator's row) if it is within the margin of A0 on L_pred and calibration overall and better on associations restored from records of high birth surprise (top 1 % of ‖ε_j‖). Otherwise A0's learned ν_R stays.
- **The guard** (if A4′ runs in full): A0 must beat A4′ on calibration of rows written mostly by replay.
- **EB2's claim** is decided by A1′ against the whole-session Transformer.
- Every claim is also reported at the strict K4 readings within the family (EE6's fairness rule), at the other `innovation_bound` levels as robustness, and with EE1's extras off against the GRU.

### 9.3 Learnability gate ("alive" for A0)

EE1's setting C conditions (median gain on touched entries ≥ 1/100 over the longest chained stream; 68 % coverage in 55–80 %; fewer than 10 % of entries with Λ > 100 Λ₀; more than 8 slots in use), and:
- κ per block stuck at neither 0 nor 1;
- replay's share of Λ − Λ₀ strictly between 0 and 0.9;
- the replay weights χ not collapsed onto one record (entropy above log 2 on median);
- a carry gain after store loss.

### 9.4 Budget for this design's runs (one 24-GB GPU; estimates from §2.6)

| Phase | Runs | GPU-hours |
|---|---|---|
| 0 | unit tests of §8.2, including the store-off identity | ≈ 0.1 |
| 1 Gate (CCED2 G9's rule) | A0, A1, A4, A4′, A8, R-off, `gain = scalar`, `key_source = stream`, `map_items = columns` at EE1-C's learning rate (9 × 0.25–0.4); A1′ (≈ 0.05) | ≈ 2.3–3.7 |
| 2 Full, 1 seed, 1 epoch | A0 3.9–6.9; A4 3.9–6.9; R-off 3.9–6.9; A1′ 0.5–0.8 | ≈ 12.2–21.5 |
| 3 Second seed | A0 (the seed SD for every comparison of this family; A2's seeds are EE1's) | ≈ 3.9–6.9 |
| 4 Paired long run (H5) | A0 at L = 1,208 (the GRU's paired run is the harness's) | ≈ 4.3–7.6 |
| 5 Evaluation | carry gain per gap decade, store-loss and 64-s evaluations, calibration and PIT by key support, replay share by birth surprise, K4 readings, truncation check | ≈ 1–1.5 |
| **Total** | | **≈ 24–41, central ≈ 31** |

- **A2 costs nothing here:** it is EE1's setting C (gate, full runs, seeds).
- **Triggered reserve, not counted:** one full run each for A1 (replacing A1′), A4′, A8, `gain = scalar`, `key_source = stream`, `map_items = columns`, at 3.9–6.9 h, only on §9.1's triggers.
- **Against ED3:** ED3 stated 25–35 h; CCED2 corrected it to 18–28 h under G9's gate rule. EE2 is ≈ 24–41 h because it runs R-off and A4 in full (the slot's decisive singular-evening arm and the design's own claim) and drops `regrad`. With A4 or R-off moved to the reserve it is ≈ 20–34 h.

### 9.5 Mechanism-alive logs (every 1,000 steps)

- κ per block; entropies of χ and of addresses; slot usage; address support size.
- The distribution of log(Λ/Λ₀); **the share of Λ − Λ₀ from replay per row group, binned by the restored record's birth surprise ‖ε_j‖** (CCED3 ED3-S1 repair 3).
- ν, ν_R, ν_d and the replay-weight peak √(ν_R ν_d) per row group.
- u on QC-clean residuals above 4 SD and on all residuals (CCED3 G1).
- **PIT and coverage of the read per bin, by key support, and separately for replay on and off** (CCED1 ED3-m1; ED2-S2 repair 3).
- The mass outside the top-64 truncation, and on dev the change in o when the truncation is doubled (CCED1 ED3-m2).
- The clamped share of the certainty denominator.
- The kept share of the store against stream length.
- Gradient norms on W_ρ, W_qe, W_e, β^R; wall time per step for the joint solve.

### 9.6 Ablation predictions (Principle 5, written before any training)

| Removed or changed | Predicted change |
|---|---|
| A2 (store off) | Within an interaction, worse at 0.5–5 s in the minutes after a recurring moment. Under store loss, worse at 2–60 s on k ≥ 2, more so at larger k, because nothing was consolidated during the gaps |
| A1′ (no map writes) | Little change within a session with ψ = 0 and an unbounded store. Under store loss or the 64-s store, much worse at 2–60 s on k ≥ 2 |
| A4 (replay adds no certainty) | After gaps with n_gap ≥ 8, carry gain falls most in slots whose certainty decayed during the gap; the read's spread just after the gap is wider than A0's and its NLL higher |
| R-off | Equal calibration on ordinary rows; associations first written by high-surprise records last longer after a gap; slightly worse NLL on face rows where extremes are mostly tracking glitches |
| A4′ (no guard) | Coverage of the 68 % interval below nominal on rows written mostly by replay; a larger replay share of Λ − Λ₀; equal or worse NLL at 15–60 s |
| A8 (size in place of certainty) | Better than A0 only on rows where rare large surprises must last; worse calibration everywhere (no spread from the state) |
| `gain = scalar` | Slower recovery of late-written associations on steps with many replays; little change when R is small |
| ν = ν_R = ∞ throughout | Certainty grows on contexts that recur with inconsistent futures; their state spread falls below the realised error |
| n_gap = 0 at evaluation | The first minute after store loss is worse than at n_gap = 8; later minutes recover |
| ψ ≡ 0 in training | β^R and the late gain fall; κ rises; ‖M − W₀‖ and Λ − Λ₀ are smaller |

---

## 10. Configurations the operator chooses (none decided here)

"Trained" means sampled per stream in training (EE6's draw) and given in u, so that one set of weights serves every value.

| Configuration | What it sets in EE2 | Training |
|---|---|---|
| `innovation_bound` (**the singular evening**, evidence side) | the level ι: "off" sets ν = ν_R = ∞ for every writer (**override**), no cap, no clip, ω_min numerical; "learned" uses ν, ν_R; 8/4/2 set ν = ν_R = ι², the cap ι, the data clip ±2ι and ω_min = ι⁻² on one draw (EE6 §2.2's harness map, adopted) | trained: off 0.25, learned 0.15, 8/4/2 0.2 each |
| `keep_singular` (**the singular evening**, exact side) | eviction skips records whose learned age-free standing exceeds the stream's running {99th, 99.9th, 99.99th} percentile, at most N_keep ∈ {16, 64, 256}; the lowest-standing kept record goes first. **`ages`** ∈ {learned hazard, none}: whether kept records' standing still ages | trained: unset 0.4, else 3 levels × 3 N_keep (EE6 §2.3); `ages` 50/50 when on (new; flagged for EE6) |
| `ring_seconds` | the store's capacity in lived seconds (≥ 64) | trained {∞, 409.6, 64} |
| `store_persistence` | whether the store survives restarts and upgrades (sets ψ). It also sets how much she consolidates into lasting expectation, so it sits beside `own.time` (CCEC3 EC2-m2) | trained ψ ∈ {0, 0.1, 0.25, 0.5, 1} |
| `gap_steps` | n_gap replay substeps per absence (replay while he is away) | trained {0, 1, 8, 32}, crossed with the clock (EE6 §2.6) |
| `absence_clock` (**own.time**) | the Δt that forgetting, standing ages, hazards **and the replay evidence clock** see on gap substeps: raw, warped or stopped. Stopped stops both forgetting and replay's evidence | trained raw; a zero gap trains "stopped" |
| `partner_drain` (**mourn.drains**, its own row) | an extra rate on gap time, on (a) **records tagged with the absent partner, which are his alone** (their hazard), and (b) under one map the lived part of the other-person rows, which also drains what his seat wrote there (stated, as EE1) | not trained; default none |
| `partner_maps` | one (M, Λ) per partner over a shared (W₀, Λ₀); then the drain's object is also his whole map | as EE1: one partner per Seamless stream, so identical to the trained operation |
| `certainty_bounds` | r_min, how permanent anything can become | trained {0, 1/h, 1/10 min} |
| `self_write` | her rows' evidence factor (late and replayed) | trained {0, ½, 1} |
| `k4_write` (**K4**) | his rows' evidence factor per group (face, head, voice, **words**), for late writes **and replays** | trained {0, ½, 1} per group |
| `k4_reading` (**K4**) | masks his rows of stored record values in the read, per group including words | trained with the K4 phase (EE6 §2.4) |
| `need_acts_stored` (**ϑ_N**) | `lived`'s source for her rows of late targets, replay targets and record values: realised, need-free, or a mix | not trainable on Seamless (realised = need-free) |
| `need_query` | a deficit enters q, q̂^∘ and q̂^ρ only; never a key, write or evidence | zero, frozen |
| `seek.forecast` | not used: no handle scores her acts by their effect on him | — |

**`own.time`, `mourn.drains` and `partner_drain` are separate rows and are never merged.**

**K4 mapped to the readings on record** (report.md: round CG, CCG3's three strict readings; round CH, CCH3's two readings of the word clause; round CI, CCI1 and CCI3 on the broader third reading; Report 129; EE6 §2.4's table of codes):
- **D172** (K4 as replaced): every factor 1.
- **(i) target only:** `k4_write[covered] = 0` (his covered rows add neither content nor certainty, late or replayed) and `k4_reading[covered] = 0` (his covered rows of stored values are not recalled). Every evidence weight, replay score and eviction standing comes from a write context with his covered groups masked.
- **(ii-a) / (ii-b) any write:** as (i), plus record keys from the masked context. Under (ii-a) a record's birth counts as a write; under (ii-b) it does not.
- **(iii) the original K4:** a shadow write path (map, replay and store).
- **The word clause:**
  - **(w-L) learning only:** `k4_write[words] = 0` and `k4_reading[words] = 0`. His live speech row never enters anything that lasts, neither the map nor the recall of stored values. His live text still enters E_in as conditioning.
  - **(w-V) learning and the value of acts:** identical to (w-L) here, because EE2 values no act. Said so, not a third setting.
  - Whether the exact store's recall counts as "learning" under (w-L) is the operator's reading. That is why `k4_reading[words]` is a factor separate from `k4_write[words]`, so either answer can be set.
- **Broader settings, labelled as broader** (outside the record's readings): `k4_words_input = off` (his words masked as conditioning in E_in); `w_other_words = 0` (his words removed as a loss target).
- Nothing is chosen.

**No new fixed text for Claude. No switch is decided.**

---

## 11. What of the state could reach Claude (Principle 4; nothing decided)

These are handles only. Each is a quantity the operation already computes, and none is shown to Claude as numbers or words:
- **R2-store:** the pointers of the records most read from her seat select verbatim lines near those moments (EB6 §7.3, selection only).
- **R1-habit, R3-hazard:** through the harness head (EB6 §7.2).
- **Optional weights on R2 relevance:** the read's spread v^∘; κ; the information gained per frame; the certainty restored by replay over an absence.

`seek.forecast` is not used and not proposed. Whether any handle is wired, and with which quantity, falls under `send_snippets`, K9, Q36 and K4, all undecided.

---

## 12. Every ED critic objection to ED3, with its repair in EE2

| Objection (source) | Repair in EE2 |
|---|---|
| **The pooled mean moves part way while the certainty line credits all the evidence; §3.1's information-form claim false with several writers** (CCED1 ED3-S1) | Line (2) is ED2's moment-matched certainty, consistent with the mean by construction. Default joint G: exact posterior mean and exact marginal per step. Scalar G (CCED1's (3′)) is the arm. §4.2's fixed point now holds with several one-hot writers |
| **Not on ED1's layout; default keys break ED1's ring contract** (CCED1 ED3-S2) | ED1's §1 verbatim (F = 65, P = 910, edges, 64-s closing ring, pooled closing, keys from stored logits). `key_source = stream` is a gate arm that must earn the default |
| **With replay on, Λ is not a posterior precision** (CCED1 ED3-m1) | Stated (§0.2: "held evidence"). Calibration scored by L_pred through the H1 variance path; PIT reported separately with replay on and off |
| **Top-64 read truncation** (CCED1 ED3-m2) | Mass outside the truncation logged; the doubling check on dev (§9.5) |
| **"One VB iteration" misnamed** (CCED1 ED1-m2, shared) | Named the predictive Student-t score weight; 1/ν = sigmoid, so ν > 1 and u < 2; `t_weight = vb1` is a named arm |
| **Diagonal certainty drifts under a recurring spread key; the read along the key becomes underconfident** (CCED1 new finding 1; ED2-S2) | The map item's spread is divided by n_eff(k); PIT by key support logged; the claim restated as per-step exact, asymptotically mean-field |
| **Far-bin windows counted as fresh evidence every step** (CCED1 ED1-S1; CCED2 G4; ED3 used a ZOH g) | EE1's evidence clock φ_h for late writes; φ^R = min(1, Δt/w_h) for replays, shared by χ and scaled by β^R ≤ 1 |
| **The closing assert fires after decimation changes** (CCED2 ED3-S1; G2) | ED1's pooled closing rule (any number of closings, C_max = 4, bounded backlog); decimation per stream (EE6 §3.2) |
| **A2 is not ED1's setting C; the shared budget is not real** (CCED2 ED3-S2) | A2 ≡ EE1's setting C exactly (§4.1): same keys, both seats, the joint two-seat solve, the same read; pinned by a unit test. Its runs are EE1's |
| **Time 3.5–6.5 h per epoch, not 2.5–5** (CCED2 ED3-m1) | Re-estimated at 3.9–6.9 h (§2.6), without `regrad` and with the joint solve |
| **`history`/`lived` prefix sums not counted in memory** (CCED2 ED3-m2) | Counted (§2.5): ≈ 16–17 GB at L = 600, ≈ 18 GB at L = 1,208 |
| **Per-stream gaps branch on a [B] tensor** (CCED2 ED3-m3) | `ee2_step` is a pure function; gap, reset and held rates by `torch.where` per stream |
| **Her live text from released text; gate budget priced at the cap** (CCED2 ED3-m4; G7, G9) | Her words and text from the live recogniser on her TTS audio. Gate runs at three passes over 2 % (≈ 0.25–0.4 h each) |
| **A mutable ring inside checkpointed steps** (CCED2 G3) | Precomputed closing schedule and lived targets outside autograd; an append-only ring tensor; unit test 6 |
| **Three-operand einsums keep [.., J, K] intermediates** (CCED2 G6) | Both J-contractions are matrix products against the [J², K] pair products; no [P, J, K] tensor (§2.4) |
| **log δt at a zero gap** (CCED2 G8) | log(Δt + 0.01 s) |
| **One `innovation_bound` draw owned by the harness** (CCED2 G1) | EE6 §2.2's draw adopted, with its ι → ν map; the same clip for every entrant |
| **Replay consolidates the ordinary and discounts the singular; "off" multiplies on top of the learned ν** (CCED3 ED3-S1) | (1) "off" sets ν = ν_R = ∞, an override; (2) a separate learned ν_R per row group for replays; (3) replay's share of Λ − Λ₀ logged by birth surprise, and u on QC-clean extremes; (4) the arm `replay_conf = off`, decisive and budgeted, with its prediction (§9) |
| **A learned bound on one moment that "off" cannot switch off** (CCED3 G1) | As above; ν and ν_R fitted on QC-clean frames only |
| **K4's word clause not mapped to the readings on record** (CCED3 ED3-m1; G2) | §10: (w-L) and (w-V) mapped, the store's recall given its own factor, broader settings labelled as broader, with citations to rounds CG, CH and CI |
| **`keep_singular` trained at one level** (CCED3 ED3-m2) | Unset or {99th, 99.9th, 99.99th} × N_keep {16, 64, 256}, codes in u, kept share logged; plus `ages` so that the store's own ageing has a keep side |
| **68 channels, not ED1's 65** (CCED3 ED3-m3; G3) | ED1's layout |
| **The per-column-support denominator unproved** (ED3 §12.3; CCED3's EE2 slot) | Dropped: unnecessary under the joint gain; the scalar arm keeps the proved per-row denominator |
| **The guard's peak as a learned bound** (CCED1 §9, EE3 slot) | §4.4: peak at ε̃² = √(ν_R ν_d), value (ν_R + 1)/(√ν_R + √ν_d)², two learned numbers per row group, logged |
| **`partner_drain` must act on something of his alone** (Report 129 checklist) | Records tagged with him are his alone; under one map the other-person rows are named as shared; `partner_maps` named |

---

## 13. Objections I can see now, each with a repair

1. **A batched 10 × 10 Cholesky over 58,000 rows per step may be slower than the arithmetic suggests on the desktop.** *Repair:* the gate times both gains. The rows of one bin share their addresses, so the solve can instead be done on the [J, J] matrices of each row in a fused kernel. If neither is fast enough, `gain = scalar` becomes the default, and its cost (replays slow living, §0.2) is then measured by its own prediction.
2. **The map competes as one item, so a single strongly matching column cannot beat an episode on its own.** *Repair:* `map_items = columns` at the gate. If it wins, it becomes the default, and the store-off identity then holds only up to the read (stated).
3. **The drift weight is a fixed form.** Its limits are the two naive joins, so A4′ (no guard) and A4 (no certainty from replay) bracket it. If both beat it, the form goes.
4. **Replay is chosen by her query, so his seat's view of what lasts follows hers.** That is Principle 3's one-law-two-seats, applied to consolidation. *Repair if it matters:* a replay query from both seats' contexts summed, as the rates are; an arm, not budgeted.
5. **Rates beyond a session are not identified** (§3.5). `absence_clock`, `certainty_bounds`, `gap_steps` and `partner_drain` are configurations, and persistence beyond a session is stated as untested.
6. **Sequential training only.** Neither gain admits a chunkwise form, because the gain and the decay depend on the state. A1′ is the parallel, cheap member.
7. **An unbounded store grows the score cost linearly** (≈ 0.2 GFLOP/s per 10 h kept). That growth is the operator's `ring_seconds`; nothing is decided. Pruning by standing would be a learned eviction (A7), which is not budgeted.

---

## Summary

- **The three equations:**
  - (1) **map:** one joint Kalman step per row of every writer (both seats' pooled closing moments and replayed records in both seat orders) against the map forgotten toward the population;
  - (2) **certainty:** ED2's exact marginal certainty, Λ̄ ⊘ (1 − Σ̄ ⊙ diag(AᵀGA)), so certainty rises exactly as far as the content moved;
  - (3) **read:** one softmax per block over the map's read at the present key and the lived records, returning forecast and spread.
- **Length:** three lines, three assignments. About 12 % longer than ED3 in one convention (250 against 224 symbols, kernels written in), all of it the consistency repair. The where-list and the code are shorter (no `regrad`, no late-share split).
- **Size and cost:** ≈ 1.07 M core parameters; state = EE1's two P × K matrices plus a store of ≈ 50 MB per lived hour; ≈ 30–42 M multiply-adds per frame live at a one-hour store; ≈ 16–17 GB at B = 64, L = 600; ≈ 3.9–6.9 h per epoch; **≈ 24–41 GPU-hours (central ≈ 31) for the decisive arms**, with A2 shared with EE1 at no cost.
- **Main choices:**
  - ED1's frozen layout verbatim;
  - the store-off arm exactly EE1's setting C;
  - the joint gain by default, the brief's scalar gain as an arm (a stated deviation: it keeps the store-off identity, and the scalar gain makes replays slow living);
  - the map as one read item;
  - keys from stored logits;
  - replay evidence under an evidence clock shared by replays, with a separate ν_R and the drift weight;
  - "off" overriding every learned weight;
  - `keep_singular` at several levels with an `ages` coordinate;
  - decisive full runs A0, A4, R-off and A1′, with everything else at the gate behind pre-registered triggers.
