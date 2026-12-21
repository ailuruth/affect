# EM2: Principle 3 hosted (deepens EL2)

Designer EM2, round EM, 2026-12-21. Slot: row EM2 of op-round-EM/00-brief.md. This file deepens op-round-EL/EL2-principle-3-complete.md on every objection CCEL1, CCEL2 and CCEL3 raised against it, and places it on code base v7 (EL1). EM1 writes v8 in parallel, so §16 states the interface v8 must host for this file to run unchanged.

## Count and length, first

- **Count: three display lines.** EH1-C's (1C) and (2C) are unchanged token for token. The third is one read line, (3·p′).
- **Against EL2: longer by 2 tokens on the `complete` row, identical on the `strong` row.** The counts use CCEH1's script (/tmp/claude-0/CCEH1/len.py, run unchanged over /tmp/claude-0/EM2/eq_em2.md, which holds EL2's (3·p) and this file's (3·p′) with the same seven-token label). This is a private count and not evidence. Run raw over this file, the read line gives 404, because its label "(3·p′)" is 7 tokens longer than the "(3) read" label EL2 was counted under. Label-normalised as CCEK1 and CCEL1 count, it gives 397.

  | Setting (three lines each) | EL2 | **EM2** | Against EL2 |
  |---|---|---|---|
  | **Map C, `p3_form = strong`** (the live arm; every Principle-3 repair here is a where-list mask) | 485 | **485** | **identical** (= EK4's join) |
  | Map S, `strong` | 404 | **404** | identical |
  | **Map C, `p3_form = complete`** (booked beside it, labelled broader): (1C) 104 + (2C) 94 + (3·p′) 397 | 593 | **595** | **+0.3 %, longer** |
  | Map S, `complete`: (1S) 78 + (2S) 39 + (3·p′) 397 | 512 | **514** | +0.4 %, longer |
  | Map C, `complete` with `events = channels` (marks defined in the line) | 613 | 615 | +0.3 % |
  | Coupling `complete`; J-a strong; J-a complete | 627; 528; 632 | 629; 528; 634 | +2; 0; +2 |

- **Where the +2 tokens go.** R†'s variance is written in centred form, Σ_k q̂_k[(ĝ_k − ô)^{⊙2} + J_k^{⊙2} v^z], in place of the difference of moments (CCEL2: it cancels in bf16). It now uses per-module Jacobians J_k in place of the single rest-point Jacobian J₀ (CCEL1 m2). Every other repair in this file is a where-list item, a test, a layout or a run-order item, and adds no token.
- **Private files** (not evidence): /tmp/claude-0/EM2/eq_em2.md (both read lines), chk.py, budget.py.

---

## The three equations (map host C; S uses (1S), (2S) with the same (3·p′))

$$
\textbf{(1C) map}\qquad M_t \;=\; \underbrace{W_0+\frac{\rho_t\odot\Lambda_{t-1}}{\underbrace{\rho_t\odot\Lambda_{t-1}+(1-\rho_t)\odot\Lambda_0}_{\bar\Lambda_t}}\odot(M_{t-1}-W_0)}_{\bar M_t}\;+\;\bar\Sigma_t\odot\Big[\mathbf A_t^{\top}\,\underbrace{\big(I_J+\Pi_t\,\mathbf A_t\,\mathrm{diag}(\bar\Sigma_t)\,\mathbf A_t^{\top}\big)^{-1}\Pi_t}_{G_t}\,\big(\mathbf y_t-\mathbf A_t\bar M_t\big)\Big]_{\text{row by row}}
$$

$$
\textbf{(2C) certainty}\qquad \Lambda_{t,j} \;=\; \bar\Lambda_{t,j}\;+\;\check{\mathbf a}_{t,j}^{\top}\,\big(I_J+\Pi_t\,\mathbf A_t\,\mathrm{diag}(\bar\Sigma^{(-j)}_t)\,\mathbf A_t^{\top}\big)^{-1}\Pi_t\,\check{\mathbf a}_{t,j}\qquad\text{(row by row; } \bar\Sigma^{(-j)}=\bar\Sigma \text{ with entry } j \text{ set to } 0\text{)}
$$

$$
\textbf{(3$\cdot$p$'$) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\big(L\,G_\tau\,\hat o^r_t,\ (L\,G_\tau)^{\odot2}\,\hat v^r_t\big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \varrho^r_t;\ M_t q^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \underbrace{\big(o^r_t,\ v^r_t+o^{r\,\odot2}_t\big)=\textstyle\sum_{i\in\{0\}\cup\mathcal R^r_t}\operatorname{softmax}_i\big(s^r_{i,t}\big)\,\big(V^r_{i,t},\ V^{r\,\odot2}_{i,t}+\hat\Sigma^r_{i,t}\big),\ \ (\hat o,\hat v)=\big(o^{\circ},v^{\circ};\,R^{\dagger}(o^{\bullet},v^{\bullet})\big)}_{\text{per block } b},\quad \underbrace{k^r_t=\operatorname{sparsemax}\!\Big(\big(W_q\big[R(y^{p}_t,m^{p}_t)\big]_{p\in r}+\chi\,W_c\,c^r_t\big)/T\Big),\ \ \mathbf y^{\bullet}_t=\big\langle R(y^{\bullet},m^{\bullet})\big\rangle_{\mathcal L},\ \ R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big),\ \ R^{\dagger}(o,v)=\Big(\hat o=\textstyle\sum_k\hat q_k\hat g_k,\ \textstyle\sum_k\hat q_k\big[(\hat g_k-\hat o)^{\odot2}+J_k^{\odot2}v^{z}\big]\Big),\ \hat q=\tfrac{[o^{q}]_+}{\mathbf 1^{\top}[o^{q}]_+},\ \hat g_k=G_k(o^{z})}_{g_k=G_k(z_0)}
$$

**Symbols that are new against EL2:**
- **J_k = ∂G_k/∂z |_{z₀} ∈ ℝ^{65×32}**, one per module (16 × 65 × 32 = 33,280 constants). They are computed once when the frozen R is loaded and stored beside its hash. They replace EL2's π-weighted J₀, so a reading that sits near one module carries that module's slope (CCEL1 m2). The term is still linearised at the rest point (labelled).
- **The variance is centred:** v̂ = Σ_k q̂_k (ĝ_k − ô)^{⊙2} + Σ_k q̂_k J_k^{⊙2} v^z. With Σ_k q̂_k = 1 this equals EL2's Σ_k q̂_k ĝ_k^{⊙2} − ô^{⊙2} + J-term in exact arithmetic (chk.py (b): 9·10⁻¹⁶). It is non-negative term by term, so no cancellation can make it negative.
- Everything else is EL2's (3·p), and through it EK4's join. **At `rows_other = raw`, (ô, v̂) = (o, v) on every block and y^• is his raw lived rows, so (3·p′) is (3·i) exactly. That is why `strong` is 485 tokens.**

**∘ is her and • is him, by person in every seat.** "Her" in training is each recorded person in their own lives (placement fact, §3.4).

### Where-list (EL2's W1–W8 hold unless marked ▲)

- **▲ W1′. `p3_form` ∈ {weak, strong, complete}: a fidelity item, never in Rule A.** The configuration raises if it is unset. Each value is a fixed bundle of flags (§4.1). **The live arm is `strong`** (§4.3, rule 2, worded as CCEL3 ruled).
- **W2. `rows_other` ∈ {raw, inverse}** (EL2's), **▲ stored on padded rows** (W9).
- **▲ W3′. `ctx_rows = hers`: one rule for every reader, at every singular-evening level, every keep level and criterion, and every floor level.** Under `strong` and `complete`:
  - **(a) P_m and all 14 row-group summaries are computed from her rows only.** This is v7-10's rule. It replaces EL2's "value-bearing summaries only", which left C's summaries of his rows open at every level but "off" (CCEL1 EL2-S1). One rule holds in both rows, so `strong` and `complete` differ only where their layouts differ (CCEL2 asked for one rule).
  - **(b) D_θ's code is evaluated per target person (`dec_code = per_target`).** One Π and one VIB, applied at two masks:
    - code° = VIB(Π[·] with his blocks of o, ϱ and M_t q zeroed) serves **her targets and every exported reader of r**;
    - code• = VIB(Π[·] unmasked) serves **his targets only**.
    At `strong` this closes EL2 §4.2's route (his stored raw values into her forecasts) and keeps the route the record's scope permits (his stored raw values read back as his own forecast, including its decoder correction). EL2's form, which zeroed his blocks for every target, over-closed that route and inflated `strong`'s price (CCEL3 EL2-m1). EL2's form is kept as a gate diagnostic, `dec_code = shared_masked`, so the over-closure is priced (§6.2). At `weak` and `complete`, code° = code• by construction (nothing is masked), so the code path is one.
  - **(c) The harness's common keep statistic reads her channels only (▲, new route r10, §4.2).** z̄²_t is "the mean over QC-clean live channels of ((Y_{t+0.1 s} − μ_t)/σ_t)²" (EF3 line 229; EG6 line 283), and it is a per-moment flag that sets n for every write of moment s, her rows included. Over both persons' channels it carries his raw recorded frame into her stored state at every `keep (n)` level under criterion `common`. That is not through R, and it is not his own forecast. Under `strong` and `complete`, z̄² is taken over her channels. Under `weak` it is taken over every channel, as before (label, §15.2).
  - **(d) The test defines the rule:** `p3.her_state`, below.
- **▲ W4.** EL2's κ mask, `p3.kappa_inverse`, is unchanged. It is one function for every host.
- **W5. `mark_input` ∈ {raw, out, reading}** (EL2's). R8-k is opened with `marks.his_only`.
- **▲ W6′. One R, one price.** R is EL2's and v7-2's (d = 32, K = 16, one pooled pairing term with ϖ, `pair_only`, pre-fit once, frozen, hash-checked). **The pre-fit is booked at v7's figure, 1.0–2.0 (1.5) data-centre GPU-h, until phase 0b times it.** EL2's 0.6 is withdrawn (CCEL1 m3, CCEL2 #4).
- **W7, W8** (e^him without body inputs; K4 masks before R): EL2's.
- **▲ W9. Padded rows (CCEL2).** At `rows_other = inverse`, his rows per bin keep v8's rectangular tensor `2 × 7 × (65 + C_ev)`.
  - Rows 0–47 hold his reading (q-means 16, z-means 32).
  - Rows 48–64 are **dead**: validity 0, never written, excluded from R†, and their W₀, per-row biases and Λ₀ are frozen at 0 and not counted.
  - His event rows (65–72 under `events = channels`) are as in v8.
  - P stays 910 / 1,022 in memory; the live rows are 791 / 903.
  - Π's input width stays 130 per bin. The dead entries are constant 0, so **`strong` and `complete` have identical tensor shapes and parameter shapes everywhere.** Pairing by stream and seed is then a comparison of the same trainable objects (§3.6, N5′).
  - The ring stores 65 fp16 per bin for him, dead entries zero.
- **▲ W10. R†'s numerics (CCEL2).**
  - G_k's matmuls run in bf16 with fp32 accumulation. ĝ_k is cast to **fp32** before ô and the centred variance are formed, and the centred variance is computed in fp32.
  - `num.no_tf32` (v8's) covers this fp32 path.
  - The test runs in the training precision (§12.3). chk.py (a): on bf16-rounded module outputs with small spread, the moment form gave negative variances on about 2 % of entries; the centred fp32 form matched the reference exactly. This is a toy and not evidence.
- **▲ W11. q̂'s alive rule (CCEL2).**
  - At the gate, the fallback share (𝟏ᵀ[o^q]₊ < 10⁻⁴, so q̂ = π) and the negative-mass share (Σ[o^q]₋/Σ|o^q|) are logged per row group.
  - The rule is alive if both are < 1 %.
  - Otherwise `q_norm = softplus` (q̂ ∝ softplus(o^q)) is used. This is an engineering arm chosen by the alive condition, never by loss, and labelled.

**`p3.her_state` (the defining test of W3′; replaces EL2's `p3.ctx_rows` and EL1's `p3.ctx_inverse_eh1` as the strong row's prerequisite).**
- **At `strong`:** finite differences are taken with respect to his body channels, with the map **not** held fixed, of:
  - her rows' (M, Λ) after a lived window;
  - every input of x, κ̄, the key and the heads;
  - code°;
  - her targets' (μ, σ²);
  - the keep flag, hold, trackers and normalisers;
  - every exported reader of r.
  All are zero except through R.
- **At `complete`:** the same quantities, plus his rows and code•, with the word channel inside R and e^him's text kept.
- **Run at every singular-evening level** (off, learned, dilute 8 / 4 / 2), **every keep level × criterion** (common, own) × hold, and **every floor level.**
- The test does not depend on knowing every route in advance. Any pooled statistic not listed here, such as a tracker across row groups, fails it, and v8 must then add it to W3′.

---

## In words

- Her body map R is one small autoencoder of her own frames. It is trained once, on people's frames in their own seat, and frozen.
- She reads his frame through it, and her context, address and decoder see him only through it.
- In the live arm (`strong`), what he went on to do is stored as he did it. That record may be read back only as her forecast of him, and nothing of it may shape her own rows, her context, or her forecasts of herself.
- In the booked row (`complete`), what he went on to do is stored as what her body would have had to be to show it, and read back by her own generator.
- Nothing names a mode, a channel's meaning, a situation, a behaviour or a feeling. Every weight is fitted by predicting recorded features.

---

## 1. Objection table: every EL critic's objection against EL2, each with its repair and where it sits

| Source | Objection | Repair | Where |
|---|---|---|---|
| **CCEL1 EL2-S1** (serious) | At every singular-evening level but "off", C's summaries of his rows read Λ, whose evidence π = mφς/ω reads his innovation; so his raw values reach x, κ̄, the key and D_θ | **All 14 summaries and P_m from her rows only**, at `strong` and `complete` (one rule, v7-10's). `p3.her_state` runs at every singular-evening level, every keep level × criterion and every floor level, with the map not held fixed. **Extended:** the same check exposes a further route, the common keep statistic z̄², which pools both persons' channels into a flag that sets her rows' keep weight; it is taken over her channels under `strong` and `complete` | W3′ (a), (c), (d); §4.2; §12.3 |
| CCEL1 EL2-m1 | R5 (R†∘R = pairing reconstruction) holds at one frame only, so the per-frame F_dec under-states what `complete` pays on window targets and attention-mixed reads | **F_dec at three scales:** per frame (EL2's); per lived window, E[½ϖ(⟨y^•⟩ − R†(⟨R(y^•)⟩))² − ½ log ϖ]; and at the read, the gap ‖R†(Σᵢ sᵢ Vᵢ) − Σᵢ sᵢ R†(Vᵢ)‖ on his blocks at the gate (a log). All three are printed beside `complete`'s price. One evaluation pass each | §6.3; §12.4 |
| CCEL1 EL2-m2 | J₀ is a π-weighted rest-point Jacobian; a reading near one module far from z₀ gets every module's slope | **Per-module J_k(z₀)**, mixed by q̂: Σ_k q̂_k J_k^{⊙2} v^z. Still linearised (label kept). Calibration of his reading rows printed per z² band; the old J₀ form is a gate diagnostic | line (3·p′); W10; §12.4 |
| CCEL1 EL2-m3; EL1-m3; CCEL2 #4 | One R, two pre-fit prices (0.6 against 1.5) | **One price:** v7's 1.0–2.0 (1.5) until phase 0b measures it; booked once per programme; this file's lean set is also given net of R | W6′; §10.4 |
| CCEL1 EL2-m4 | `complete` and `strong` are not nested; the coupling's `complete` collapses his five validity groups, so its Σ is not comparable group by group | Coupling `complete` and J-a are **priced on his rows' feature NLL only** (event-row NLL and Σ group figures are printed, never compared across `rows_other`). Within the map, **padding makes `strong` and `complete` share every tensor and parameter shape** (N5′) | §6.1; §3.6 |
| CCEL1 EL1-m4 | v7-10 misses the Π route; EL2's W3 misses the summaries route | **The union, as one function `p3.mask_him`**: her rows only in P_m and the summaries; code° for her targets and every exported reader; the her-channel keep statistic | W3′; §16 I7–I9 |
| **CCEL2 EL2 #1** | R†'s variance as a difference of moments cancels in bf16; a test at v^z = 0 in fp64 would not catch it | **Centred variance in fp32** (in the line, +2 tokens); G may stay bf16; `decode.var_train_precision` runs in bf16 autocast | (3·p′); W10; §12.3 |
| CCEL2 EL2 #2 | q̂'s ReLU-normalise gives zero gradient for negative stored responsibilities and a discontinuity at the fallback | **Fallback and negative-mass shares logged per row group; alive if < 1 %; otherwise `q_norm = softplus`** (engineering, by alive condition) | W11; §12.4 |
| CCEL2 EL2 #3 | The live arm's rule is CCEL3's | Applied as CCEL3 ruled (below) | §4.3 |
| **CCEL2 layout** | `complete` is ragged (his 48 rows against her 65); v7's forward assumes rectangular rows | **His rows padded to 65 with 17 dead rows** (validity 0, never written, excluded from R† and from Π's live inputs, W₀/biases/Λ₀ frozen at 0, not counted). P stays 910 / 1,022; EL2's "−13 % map state" is not taken; `rows.layout` checks the live-row mask | W9; §3.1; §12.3 |
| CCEL2 memory | `complete` on A0 crosses the display trigger | **A0 + `complete` runs at B = 48** (v7's trigger rule); C store on + `complete` ≤ 19.3 GiB reserved, ≥ 3.2 GiB with a display | §7 |
| **CCEL3 EL2 serious** | Rule 2 of EL2 §4.3 ("the most faithful implemented row is live") makes `complete`, broader than the record's scope, the live arm | **Reworded as CCEL3 ruled:** "The live arm is the most faithful implemented row within the record's scope, `strong` (with W3′). `complete` is booked to full runs and reported beside it, labelled *broader than the record's scope on the value route*. If `strong` is not implemented, the row below stands, labelled; `complete` does not replace it." **Whether `complete` ever becomes live is the operator's; this file does not rank it** | §4.3 |
| CCEL3 EL2-m1 | The `strong` mask also removes his own forecast's decoder correction, so `strong`'s price includes a cost the record's scope does not require | **`dec_code = per_target`:** her targets and every reader get code° (his blocks zeroed); his targets get code• (unmasked), which the record's scope permits. EL2's shared mask is a gate diagnostic that prices the over-closure; `dec.her_targets_equal` shows the two agree on her targets bit for bit | W3′ (b); §6.2; §12.3 |
| CCEL3 EL2-m2 | `omission.stings` changes meaning at `complete` (his event rows hold reading-mark shares) | `nonarrival` results **reported per `p3_form`, never pooled** (G4); label beside the row: "under `complete` the drawn row acts on changes in her rendering of him" | §15.4 |
| CCEL3 EL2-m3 | `words_other = absent` could be read as a fourth Principle-3 row | Labelled **"K4 word factor 0: the broader third reading"**; reported, never adopted, never a `p3_form` value | §12.5; §15.1 |
| CCEL3 EL2-m4 | The placement fact that "her body" in training is the population of recorded self-seats should sit beside every price | Printed beside every Principle-3 price, route share and F_dec figure | §6; §2.3 |
| CCEL3 checklist (EL2 column) | G2–G4: his rows' statistic in reading coordinates, labelled; rule 2 serious | Both kept and repaired as above; the her-channel common statistic labelled beside the keep row | §15.2 |
| CCEL3 ruling 2 / EL1 serious (shared) | The strong form overreaches through Π until EL2's mask is hosted | The mask is hosted as `p3.mask_him`, applied to **every** consumer of r and Π (decoder for her targets, EL3's act head, EL4's body read, EL6's read, probes); only his targets' decoder reads code• | §16 I8 |

---

## 2. One body map R (EL2 §2 holds; changes)

- **Definition, pairing term, `pair_only`, pre-fit recipe and alive conditions:** EL2 §2.1–2.3, unchanged. Identity D1 (R†'s mean at one frame = L_pair's reconstruction) holds unchanged, because the mean is unchanged.
- **Constants at load:** the 16 J_k(z₀) (33.3 k fp32) replace J₀ (2.1 k). Both are computed by autograd of the frozen G_k at z₀ and stored in the checkpoint beside the hash (`R.jac_hash`).
- **One price** (W6′). The pre-fit's memory (< 2.6 GiB reserved) is v7's figure.
- **Placement fact (printed beside every price):** "her own body" in training is the population of recorded self-seats; a partner in one life is a self in another; nothing in a life's partner frames reaches R through that life.

## 3. Layout and the two rows' state

### 3.1 Layout (padded)

| | Her rows per bin | His rows per bin (live / in memory) | P in memory | Live P |
|---|---|---|---|---|
| raw (weak, strong) | 65 | 65 / 65 | 910 | 910 |
| **inverse (complete)** | 65 | **48 / 65** (17 dead) | **910** | 791 |
| raw, `events = channels` | 73 | 73 / 73 | 1,022 | 1,022 |
| **inverse, `events = channels`** | 73 | **56 / 73** | **1,022** | 903 |

### 3.2 Targets, write, certainty, read

These are EL2 §3.2–3.3, unchanged:
- His rows' lived target is the w-weighted bin mean of per-frame readings.
- His innovation is formed in reading space, so the write route closes in the map.
- A bin with no valid frame of his writes nothing.
- His blocks of o are mixed like hers and decoded by R†, now with the centred, per-module variance.

**Dead rows** never enter `lived`, the write, Π's live inputs, R† or the loss.

### 3.3 By person in every seat

EL2 §3.4 holds:
- T21 applies at `weak` only;
- `p3.person_asym` applies under `strong` and `complete`;
- training stays symmetric over lives.

### 3.4 The coupling and J-a

EL2 §3.5 and §5 hold. His groups collapse to one reading group, plus an event group under J-a. Prices on feature NLL only (§6.1).

### 3.5 What `complete` is, in one sentence

A memory of the other in which every stored entry about him lies on the image of her own encoder. Its forecast of his features is her generator's rendering of that memory, corrected by a decoder that sees him only in her coordinates.

### 3.6 Nestings and corners (each a named test)

- **N1.** `rows_other = raw` gives (3·p′) ≡ (3·i) bit for bit (`rows.raw_is_ek4`).
- **N2.** EH1-C ⊂ weak at χ = 1, W_q = 0 (`key.nest_encoder`).
- **N3.** R's EJ2 corner (`reading.ej2_corner`).
- **N4.** Decode identity D1 (`decode.pair_identity`).
- **N4′. Centred = moment form in fp64** (`decode.centred_identity`). With all J_k equal to J₀ it is EL2's R† exactly (`decode.jk_equal_corner`; chk.py (c)).
- **N5′. `strong` and `complete` share every tensor and parameter shape** (padding). They differ only in his rows' layout and targets, the read of his blocks (raw against R†), the mask on Π for her targets (identity at `complete`), and `mark_input`. They are still not nested; the comparison is paired and reported under the fidelity rule, never under Rule A.
- **N6.** `mark_input`: out ⊂ reading (`marks.nest_out`).
- **N7.** `dec_code`: per_target and shared_masked give identical forecasts for her targets (`dec.her_targets_equal`). At `weak` and `complete` per_target is identical to EL2's single code.

---

## 4. Three rows, one rule

### 4.1 The rows (each a fixed bundle)

| `p3_form` | χ | `ctx_other` | κ | P_m, summaries | `dec_code` | keep statistic | `rows_other` | `mark_input` | e^him body inputs | What of his frames reaches her rows, context, address, her forecasts and every reader, live |
|---|---|---|---|---|---|---|---|---|---|---|
| **weak** | 1 | raw | full | all rows | single (no mask) | all channels | raw | raw | present | raw and through R |
| **strong** (the record's scope; **the live arm**) | 0 | inverse | mask | **her rows** | **per_target** | **her channels** | raw | out or reading (Rule A inside the row) | absent | R, presence, words. His stored raw futures reach **only his own forecast** (mean, variance and its decoder correction) |
| **complete** (booked; **broader than the record's scope on the value route**) | 0 | inverse | mask | her rows | per_target (no mask needed) | her channels | **inverse (padded)** | reading | absent | **R, presence, words only, everywhere, his own forecast included** |
| coupling strong | — | inverse | mask | — | — | her channels | raw | (J-a: reading) | absent | R as regressor; his raw targets written into his rows only |
| coupling complete | — | inverse | mask | — | — | her channels | inverse | (J-a: reading) | absent | R only |

### 4.2 Routes the `strong` row must close, and the one this file adds

- **Π into D_θ for her targets** (EL2 §4.2): closed by code°.
- **C's summaries of his rows** (CCEL1 EL2-S1): closed by her-rows-only summaries.
- **▲ The common keep statistic (new, r10).**
  - The harness owns one per-moment flag f_s: z̄² at or above the stream's percentile for the drawn keep level. It sets the confirmation count n for every one of moment s's writes, her rows included.
  - z̄² is the mean over live channels of the moment's normalised 0.1-s surprise, and the forecast it is taken against covers both persons. So at any `keep (n)` level with criterion `common`, whether her rows' moment is kept depends on his raw recorded frame at t + 0.1 s.
  - That is neither "through R" nor "his own forecast".
  - *Repair:* under `strong` and `complete`, z̄² is taken over her channels (`keep_stat_rows = hers`, bundled in `p3_form`). At `complete` his channels' surprise could enter through R (in reading space), but one rule in both rows keeps them paired; that alternative is left out (§14).
  - *Label:* "under strong and complete, the common keep criterion's statistic is her channels' surprise"; keep results reported per `p3_form`, never pooled (G4).
  - The `own` criterion is per row group and needs no change: her rows read her own surprise.
- **Every route not listed:** `p3.her_state` fails, and v8 adds the route to `p3.mask_him`.

### 4.3 One rule (as CCEL3 ruled; it replaces EL2 §4.3's rules 2 and 3)

1. **Principle 3 is decided; it is not an operator row.** Every row is booked to full runs, and none is adopted or demoted by loss or by Rule A.
2. **The live arm is the most faithful implemented row within the record's scope: `strong`, with W3′.**
   - The record's scope is CCEI3 §5, CCEJ3 §2.4, CCEK3 ruling 2 (a) and CCEL3 ruling 1: his raw stored futures may be read back as his own forecast, and no further.
   - Implemented means: R alive (EL2 §2.3); `p3.her_state` passes at every cell listed in W3′ (d); `p3.kappa_inverse` passes; if `mark_input = reading`, the reading-marks are not dead.
   - **If `strong` is not implemented,** it is reported "strong not implemented", never "worse", and `weak` stands, labelled "Principle 3 strong form not implemented". **`complete` does not replace it.**
3. **`complete` is booked beside `strong` to full runs, and reported beside it,** labelled **"broader than the record's scope on the value route"**.
   - It closes the read and write of his rows' values, which the record placed inside the principle.
   - **Whether `complete` ever becomes the live arm would widen the scope of a decided Principle. That is the operator's, not this search's.** This file does not rank `complete` against `strong` and makes no recommendation between them.
   - The inclusion order (weak ⊂ strong ⊂ complete, by closed routes) is the order in which reports are printed, not a ranking.
4. **Rule A acts only inside a row** (with v8's K4 flip check, tie-breaks included):
   - `key` within weak;
   - `mark_input` ∈ {out, reading} within strong (a tie keeps out);
   - `key_inv` at the gate.
5. **Engineering by alive condition, never by loss:** `R_train = pre`; `q_norm`.
6. **Reported, never adopted:** `dec_code = shared_masked`; `R_train = joint`; `words_other = absent` (K4 factor 0, broader third reading); the J₀ variance form.

---

## 5. Marks through her body

EL2 §5 holds unchanged: `mark_input = reading` applies the frozen H* (or H*_gate, v8's gate-scale head) to R†∘R(y^•) at one frame, mean part only, with no second head. Two changes:
- **Run order:** R → H*_gate (or H* where an events full run is in the set) → Principle-3 gates (v8's staged order).
- **R8-k is opened** with `marks.his_only`.

---

## 6. Training measures: forecast price and route shares (computed after training on dev; never a loss, never in Rule A, never deciding a row)

### 6.1 The forecast price of each form

- **Definition.** For forms f, g: Δ(f ‖ g) = L_pred(f) − L_pred(g), the difference in held-out negative log-likelihood per valid target frame, in nats.
  - Paired by stream and seed.
  - Separated **per target person** (her targets, his targets), **per seat**, **per horizon band** {0.1–2 s, 2–10 s, 10–60 s}, and **per operator cell** (singular-evening level, keep level × criterion, floor level, K4 reading). Never pooled over operator cells.
- **Reported prices:**
  - **Δ(strong ‖ weak)**: the price of the live arm. With `dec_code = per_target` it is not inflated by a closure the scope does not require (CCEL3 m1).
  - **Δ(shared_masked ‖ per_target)** on his targets: the price of EL2's over-closure, gate scale. On her targets it is 0 by `dec.her_targets_equal`.
  - **Δ(complete ‖ strong)** and Δ(complete ‖ weak): the price of the broader row, printed with **F_dec at three scales** beside it (§6.3).
  - **Coupling and J-a:** his rows' **feature** NLL only (CCEL1 m4). Event-row NLL and Σ group figures are printed with "not compared across `rows_other`".
- **Spread:** seed SD from the booked seeds (§10.4); one-seed figures carry "gate / one-seed scale".
- **Placement fact** printed beside every price (§2).

### 6.2 Route shares (evaluation only; recorded streams; his channels set absent in one route at a time; hers never altered; door D9)

| Route | weak | strong | complete | Removal pass |
|---|---|---|---|---|
| r1 key | R and c | R | R | s_key |
| r2 context x (innovation block, e^him body inputs) | raw | R | R | s_ctx |
| r3 κ | his VAD, turn one-hots | presence | presence | s_κ |
| r4 words | kept | kept | kept | s_words |
| r5 marks | raw | out or reading | reading | s_marks |
| r6 value-ctx (P_m, summaries) | raw | **0** | **0** (her rows only) | s_val-ctx |
| r7° value-dec into **her** targets and every reader of r | raw | **0** | through R | s_val-dec° |
| r7• value-dec into **his** targets | raw | raw (permitted: his own forecast) | through R | s_val-dec• |
| r8 value-read (his targets' mean and variance) | raw | raw (prediction) | through R and R† | s_val-read |
| r9 write (his rows' innovations) | raw | raw (his rows only) | through R | s_write |
| **r10 moment statistics** (common keep flag; any pooled tracker) | raw | **0** (her channels) | **0** | s_mom |
| all | | | | Δ(all) |

- **Shares:** s_r = Δ_r / Δ(all), where Δ_r is the NLL increase when his channels are set absent in route r only. They are reported on her targets and his targets separately, in each seat, at every row, with the interaction remainder 1 − Σ s_r.
- **Checks, not results:**
  - at `strong`, s_val-ctx = s_val-dec° = s_mom = 0 on **her** targets, and her targets depend on him only through r1–r5;
  - at `complete`, every raw share outside r4 is 0 on both persons' targets.

  `p3.her_state` and `p3.complete` verify these in code before any run.
- **At `complete`,** a second pass replaces his body channels by values that leave R unchanged (R is the only door).

### 6.3 The decode floor at three scales (computed on the frozen R before any host run, except the read scale)

- **Frame:** F_dec^f = E_his frames[½ϖ(y^• − R†R(y^•))² − ½ log ϖ], against the same on her frames (EL2's).
- **Window:** F_dec^w = E[½ϖ(⟨y^•⟩_𝓛 − R†(⟨R(y^•)⟩_𝓛))² − ½ log ϖ] over lived windows of every bin length. CCEL1 R5: the identity holds at one frame only.
- **Read (gate log):** the mixture gap ‖R†(Σ_i s_i V_i) − Σ_i s_i R†(V_i)‖ on his blocks at the gate's read weights.
- All three are printed per channel group beside Δ(complete ‖ strong). F_dec^w is the lower bound D_θ must recover on window targets.

### 6.4 Generator share

EL2 §6.3 holds: the share of his rows' NLL gain over W₀ carried by R†'s mean against D_θ's correction. Reported, never a condition.

---

## 7. Costs: parameters, compute, memory

| | weak | **strong** (live) | complete |
|---|---|---|---|
| Forecast-trained parameters (C host) | ≈ 1.03 M | ≈ 1.025 M (x 553) | **≈ 1.02 M** (dead rows frozen and uncounted; Π and P_m keep their widths, so parameter shapes equal `strong`'s) |
| Frozen R (+ constants) | 235 k (+ J_k 33 k) | same | same |
| Live MACs per stream-step over EH1-C's 3.8–5.9 M | +≈ 0.08 M | +≈ 0.08 M, **+≈ 0.09 M** for the second Π/VIB pass (code•; two seats × 7 bins × 3 × 130 × 16) | +≈ 2.8 M (R† on his 7 blocks × 2 seats), +≈ 0.06 M for the per-module variance term, +≈ 0.2 M per frame for reading-marks |
| Step time against weak (estimate; κ̂ in phase 0 replaces it) | 1 | ≈ 1.01 | ≈ 1.3–1.6 |
| **Peak memory, C store off (64, 600)**, from v7's join row (12.6–13.9 alloc, 13.2–16.0 res) | same | + code• activations ≈ 0.02 | **+0.25–0.55** (G activations in the recompute window; fp32 ĝ for the centred variance +≈ 0.05; no map-state saving under padding) → **12.9–14.5 alloc / 13.5–16.6 res; headroom ≥ 5.9 GiB with a display, ≥ 6.9 headless** |
| C store on | v7's ≤ 18.7 res | same | ≤ 19.3 res; **≥ 3.2 with a display** |
| A0 (two-level) | v7's B = 48 trigger | same | **B = 48** (the trigger fires at the upper estimate) |

- **Data-centre class (80 GiB):** every row fits at B = 64 with ≥ 60 GiB to spare.
- **The live arm's compute is free against `weak`.** Its price is in loss only (§6.1).

---

## 8. Input validity, gaps, and the synthetic gap law

- **Validity:**
  - every input is cleaned by `inputs.clean` before R, with `where` before any cast;
  - v comes from `build_channels`, so an absent face's zeros are never observations (`data.face_zero_is_invalid`);
  - `R.validity_invariance`: R's and R†'s outputs are identical for NaN, 0 or arbitrary invalid entries;
  - his reading rows carry weight w_f, so a frame with nothing valid of his writes nothing (B8);
  - **▲ dead rows** are validity 0 by construction and are never written or read (`rows.dead_never_written`);
  - **▲ the her-channel keep statistic** uses only her QC-clean valid channels; a frame with none valid gives no flag.
- **Across gaps:**
  - R, R†, the J_k and H*∘R†∘R are per-frame and stateless;
  - his reading rows relax toward W₀ and Λ₀ by C's prior like every row;
  - nothing here adds a Δt-shaped quantity;
  - the map **only fades** over an absence (this host's entry in the absence-flow stance column).
- **The synthetic gap law (labelled; v8's one definition).** Gaps are 0 with probability 0.1, otherwise log-uniform from 10 s to 1 day, drawn independently of the recordings. Label on every result: **"synthetic gap law: shape in Δt set by construction; only the carry is scored."**
  - The gap-blind cell (v7-9's single definition: Δt_blind on gap steps, {clocked, blind} × {context, static}, with the floor on the real Δt) runs once at `strong` and once at `complete` at gate scale.
  - The data can score whether carrying his rows across a gap helps, never how their retention should depend on Δt.

---

## 9. Training data and objective

- **Data:** the Seamless Interaction **train** split through `training/data/loader.py`'s windows as the harness serves them:
  - paired 100-ms frames of both people;
  - 65 live channels (`face_bs` 52, `head_deg` 3, the 9 voice columns, log(1 + word emissions)), cleaned, with validity and face presence;
  - lives of 4–40 interactions under the synthetic gap law;
  - L = 600, B = 64 (48 on A0), state carried detached, reset only at a life's birth;
  - validation and test on the harness split, `eval_disjoint` for the final evaluation.

  Pair-level turn labels are never inputs. Offline speech, word onsets and text are targets only. Similar real dyadic data could enter only through the same pipeline; none is booked. **No data was opened for this file;** the shapes are those the EK and EL files cite from the README and loader.
- **Objective (every row): the harness's one likelihood of recorded features.** L_total =
  - Σ over both people's recorded features, τ ∈ (0, 60] s, both seats at weight 1, of the Gaussian NLL of (3·p′)'s (μ, σ²);
  - plus event rows by EK3's share score;
  - plus β_VIB · ½(KL(code°) + KL(code•)), which equals EL2's single KL wherever code° = code•;
  - plus the K4 terms (shares 0.4, 0.2, 0.4; word clause at factor 1; (iii)'s two labelled forms).

  R is trained beforehand by L_pair alone, on her frames. **His recorded features remain his rows' targets in every row**, because training needs targets, and that is prediction.
- **No term rewards his expressions.** Every term is a log-likelihood of recorded features; none prefers any value of his face, voice, words or engagement. Prices, route shares, the decode floors and the generator share are evaluations, not loss terms.
- **Why this makes her state carry what Principle 3 asks.**
  - Under `strong`, the only paths from his frames into her rows, her context, her address, her forecasts of herself and every reader of r pass through R (or presence, or words). So the loss can pay for using him in her own processing only in her body's coordinates (clause b). His stored record is used only as a forecast of him, which the record permits.
  - Under `complete`, the same holds for his forecast as well.
  - Clause (a): his readings drive her key, context and gains, so mirroring may emerge and is never prevented.
  - Principle 6: nothing is maximised; every quantity is a forecast.

---

## 10. Shapes, parameters, cost, budget

### 10.1 Shapes (C host, per stream; both seats)

- **Inputs:** y ∈ ℝ^{2×65} cleaned; v ∈ [0, 1]^{2×65}; e ∈ ℝ^{2×128}; κ ∈ ℝ^6 (+ masks); u ∈ ℝ^40; Δt; gap bit.
- **State:** M ∈ ℝ^{910×128} (1,022 with events; his rows padded at `complete`); Λ (row ⊕ slot); the ring, whose records hold birth readings 2 × 48 fp16 and lived rows 2 × 7 × 65 fp16.
- **Outputs:** (μ, σ²) for 69 targets of both persons at every τ; r (exported, from code°).
- **R:** reading 48 per person-frame. **R†:** (mean 65, variance 65) per block, fp32.

### 10.2 Parameters

See §7. R ≈ 235 k (G 201.7 k, Ẽ 33.3 k); constants J_k 33.3 k; forecast-trained ≈ 1.02–1.03 M per row.

### 10.3 Cost

See §7. R's pre-fit costs ≈ 0.24 M MACs per self-frame; J_k at load is 16 Jacobians of a 32 → 128 → 65 MLP (negligible).

### 10.4 GPU-hours, both columns

Data-centre = A100-80G-class. Home = one 24 GB RTX 3090/4090-class card at κ = 1.3 / 1.6 / 2.0 on the central figure until phase 0's κ̂ replaces it. Span = data-centre low × 1.3 to high × 2.0. Days = home hours ÷ 24 at continuous running. The arithmetic is budget.py, private and **not evidence**; unit prices are EL2's and v7's.

| Block | Data-centre, low–high (central) |
|---|---|
| Phase 0b, Principle-3 tests (`p3.her_state` over every operator cell on synthetic tensors; `decode.*`; `rows.*`; `mem.reserved` and `perf.card_timing` with R† live) | 0.15–0.3 (0.2) |
| R pre-fit, d = 32 (**v7's figure; booked once per programme, shared with the coupling's and EL3–EL6's readers**) | 1.0–2.0 (1.5) |
| Gate, 11 map cells: weak; strong (`mark_input` out); strong (reading); **strong `dec_code = shared_masked`** (diagnostic); complete; complete + events; `R_train = joint`; S-host complete; blind cell at strong and at complete (one cell each, counted as one); `words_other = absent`; **J₀ variance form** (calibration diagnostic) | 2.75–4.6 (3.5) |
| Gate: coupling complete; J-a strong | 1.2–2.0 (1.6) |
| Full: weak, strong, complete | 11.2–20.9 (15.6) |
| Seeds: strong ×1, complete ×1, weak ×2 | 13.8–24.8 (18.9) |
| Full: coupling complete (lean, `cov_per = person`) ×1 | 3.5–6.5 (4.8) |
| Full: J-a strong ×1 | 3.0–4.5 (3.7) |
| Evaluation: route shares (10 routes × 3 rows × 2 seats × 2 target persons), decode floor at three scales, marks agreement, generator share | 1.1–2.7 (1.8) |
| **Total** | **37.7–68.3, central 51.6** |
| **Home** | **67 / 83 / 103 GPU-h; ≈ 3.4 days at κ 1.6; span 49–137 h** |
| Net of R (where the set already books R) | 36.7–66.3 (50.1); home 65 / 80 / 100 |
| **Lean** (phase 0b; R; 7 gate cells: weak, strong out, strong reading, strong shared_masked, complete, blind at complete, `R_train = joint`; full weak, strong, complete; evaluation) | **15.2–28.8, central 21.4; home 28 / 34 / 43 h, ≈ 1.4 days at κ 1.6; span 20–58 h** |
| Lean net of R | **14.2–26.8 (19.9); home 26 / 32 / 40 h** (EL2's lean net of R was 18.7: +1.2 for the shared_masked cell and the window and read floors) |

- **In the critics' sets:** CCEL2's set (195.1 central with EL2's lean net of R) becomes ≈ 196.3 with this lean. CCEL1's Set A and CCEL3's set move by the same +1.2. These are arithmetic only; **the final training set is the operator's**, and this file ranks no set.

---

## 11. Forward pass (the read with every row; v8's `map_step` otherwise unchanged; 30 lines)

```python
# B streams; seats r in {0 her, 1 him}; persons by identity (0 her, 1 him); bins H=7; rows/bin 65 (+8 ev); R: K_R=16, d=32
def p3_inputs(f, v, ev_raw, P, cfg):                                 # pure; f cleaned, v from build_channels
    rd = cat(reading(f, v * k4_mask(v, cfg), P), -1)                 # [B,2,16+32]; P detached (pair_only)
    if cfg.mark_input == 'reading':
        yh, _ = decode(rd[:, 1, None], None, P); ev = stack([ev_raw[:, 0], P.Hstar(yh[:, 0])], 1)
    else: ev = ev_raw if cfg.mark_input == 'raw' else ev_raw * HER_ONLY
    him = pad65(rd[:, 1]) if cfg.rows_other == 'inverse' else f[:, 1]  # [B,65]; rows 48..64 dead, validity 0
    keep_ch = HER_CH if cfg.p3_form != 'weak' else ALL_CH            # common keep statistic's channels (W3' c)
    return rd, ev, him, keep_ch

def read_p3(M, Lam, ring, k, q_post, c, kap, P, W, cfg):             # line (3.p'); per seat r
    o, vv = W.block_read(M, Lam, ring, k)                            # [B,2,H,65] means, variances (padded)
    rho, Mq = W.second_read(M, Lam, k), W.map_read(M, q_post)
    if cfg.rows_other == 'inverse':
        mh, vh = decode(o[:, 1, :, :48], vv[:, 1, :, :48], P)        # R-dagger on his 7 blocks, fp32 out
        oh, vh2 = stack([o[:, 0], mh], 1), stack([vv[:, 0], vh], 1)
    else: oh, vh2 = o, vv
    kap = kappa_mask(kap) if cfg.p3_form != 'weak' else kap; pin, kb = [o, rho, Mq], W.kbar(kap)
    code_her = W.vib(W.Pi(mask_him(pin, cfg), kb, c))                # code°: her targets and every exported reader
    code_him = W.vib(W.Pi(pin, kb, c)) if cfg.dec_code == 'per_target' else code_her   # code°=code• unless strong
    mu, var = W.L(W.G_tau(oh)), W.L(W.G_tau(vh2), sq=True)
    out = W.D_theta.per_person((code_her, code_him), kap, W.phi_tau)(mu, var)  # (+): her targets <- code°, his <- code•
    return out, code_her                                             # r is built from code° only (p3.mask_him)

def decode(o, vv, P):                                                # R-dagger; private (guard.decode_doors)
    qh = o[..., :16].clamp_min(0); s = qh.sum(-1, keepdim=True)
    qh = where(s > 1e-4, qh / s.clamp_min(1e-4), P.pi.expand_as(qh)) # or softplus by the alive rule (W11)
    with autocast(bf16): g = P.gen_all(o[..., 16:])                  # [...,16,65] G_k(o_z), bf16 matmuls, fp32 acc
    g = g.float(); m = einsum('...k,...kf->...f', qh, g)
    if vv is None: return m, None
    jv = einsum('kfd,...d->...kf', P.Jk ** 2, vv[..., 16:].float())  # per-module Jacobians (fp32)
    return m, einsum('...k,...kf->...f', qh, (g - m[..., None, :]) ** 2 + jv)   # centred, fp32
```

`mask_him` zeroes his blocks when `ctx_rows = hers` and `rows_other = raw`, and is the identity otherwise. `build_x` computes P_m and all 14 summaries from her rows under `strong` and `complete`. The harness's `keep_flag` takes `keep_ch`.

---

## 12. Training, baselines, tests, rules

### 12.1 Recipe and run order

- **Recipe:** EK4's join recipe:
  - AdamW, lr ∈ {3·10⁻⁴, 10⁻³}, cosine to 10 %, clip 1.0;
  - bf16 matmuls inside the one autocast line, with fp32 state;
  - TF32 off on every fp32 path (`num.no_tf32`);
  - B = 64, L = 600, one epoch;
  - operator rows at v8's shares, the K4 phase in the last 20 %.

  R is frozen. G inside R† is recomputed inside the activation-checkpoint window.
- **Run order (engineering; v8's staged phase 0):**
  1. phase 0a (core; first full run C/slot unblocked);
  2. **phase 0b for Principle 3** (this file's tests);
  3. R pre-fit and its alive check, then J_k and the hash;
  4. H*_gate (or H* where an events full run precedes);
  5. Principle-3 gates (map rows, then coupling and J-a);
  6. freeze;
  7. full runs weak → strong → complete;
  8. evaluation.

### 12.2 Baselines it must beat, or be priced against

- EH1-C with the encoder key.
- EK4's join as written ("the EK form": `strong` without any Π mask).
- EL2's strong (`dec_code = shared_masked`).
- The harness's GRU and Mamba-2 at equal forecast-trained parameters.
- The coupling's projection arm.
- The gap-blind cell.

### 12.3 Tests (synthetic tensors; each field's tests pass before its own gate)

| Test | Checks |
|---|---|
| EL2's `reading.*`, `R.*`, `psi.*`, `inverse.*`, `decode.pair_identity`, `rows.raw_is_ek4`, `lived.reading`, `p3.complete`, `p3.kappa_inverse`, `p3.person_asym`, `marks.*`, `coupling.groups_inverse`, `guard.*` | carried |
| **`p3.her_state`** | W3′ (d): every cell of singular-evening level × keep level × criterion × hold × floor level; map not held fixed. It replaces `p3.ctx_rows` and is the strong row's prerequisite |
| **`p3.keep_stat_hers`** | under `strong` and `complete`, the keep flag's finite difference in any of his channels is 0 |
| **`dec.her_targets_equal`** | per_target and shared_masked give bit-identical forecasts for her targets |
| **`dec.code_him_private`** | code• reaches only D_θ's his-target outputs (static scan plus autograd taint) |
| **`decode.var_train_precision`** | in bf16 autocast, on stored rows with small module spread, v̂ ≥ 0 and within 10⁻³ relative of an fp64 reference |
| **`decode.centred_identity`**, **`decode.jk_equal_corner`**, `R.jac_hash` | N4′; J_k stored with the hash |
| **`rows.layout`** (live mask), **`rows.dead_never_written`**, `ring.reading_roundtrip` | P = 910 / 1,022 in memory, live 791 / 903; dead rows never written, read, decoded or scored |
| **`decode.q_alive`** (log) | fallback and negative-mass shares per row group |

### 12.4 Gate checks (before any loss is compared)

- **Alive:**
  - R (N_eff ≥ 2; ψ capped and frozen);
  - R† finite;
  - q̂ within its alive rule;
  - reading-marks not dead;
  - C's certainty alive on his reading rows.
- **Reported:**
  - F_dec at frame and window scales, and the read-scale mixture gap;
  - calibration of his reading rows per z² band, J_k against J₀;
  - generator share;
  - route shares at gate scale;
  - `mem.reserved` and κ̂ with R† live.

### 12.5 Rules (fixed before any run)

§4.3 applies. **Operator rows are never chosen.** In the lean set, the `key` choice is labelled "gate / one-seed scale".

---

## 13. Comparison with existing operations

| Operation | Shared | What this operation adds or differs in |
|---|---|---|
| **Attention** (and masked attention) | softmax-weighted values; content keys; masks | Keys are her body's readings of both people. At `complete` the values about him live in her latent code and are **generated back** by her own decoder at read time. At `strong` the mask is not over positions but over **which stored values may reach which targets**: a per-target information barrier on a state, defined and tested by finite differences, not by an index pattern |
| **SSMs (S4, Mamba)** | carried state, exact decay | no SSM constrains which part of its state, or which readers of it, may depend on which input. Here her rows and every reader are invariant to his raw channels except through one frozen encoder, at every setting of the state's own write rules (`p3.her_state`) |
| **Linear attention, fast weights, DeltaNet; Kalman fast weights** | (1C)–(2C) are an exact per-row Kalman fast-weight write | at `complete` the write for him happens in a latent space shared with her body, with certainty per latent row |
| **Gated cells (LSTM, GRU)** | gated carry | no gated cell separates one input's raw route from its encoded route, or routes one input to one output only |
| **Memory networks (NTM, DNC)** | slot memory by content | stored content about him is compressed through and decoded by her own generator (`complete`), or kept raw but readable only by his own forecast (`strong`) |
| **Autoencoders, VAEs, latent world models** | encode, store, decode | the code is fitted on her frames only and frozen, then used to store and render him. The decoder variance is a mixture spread plus per-module linearised latent variance |
| **Mixtures of common factor analysers** (Baek, McLachlan and Flack 2010; Ghahramani and Hinton 1996, from memory) | K modules, shared latent | R is their posterior-mean recognition; R† is their mixture mean and spread, used as the coordinate system of a social memory |
| **MOSAIC; simulation accounts of reading others** (Wolpert, Doya and Kawato 2003) | reading others through one's own forward and inverse models | stored and forecast, not only perceived, through them |
| **EL2** | everything | per-target decoder code (the strong price no longer inflated); one summaries rule; the moment-statistics route closed; centred, per-module variance; padded rows |

**What only this operation represents among the entrants:**
- at `strong`, a state in which the other's raw record is kept but **can reach only the forecast of him**, never her own rows, context or self-forecasts, at every write rule of the state;
- at `complete`, a memory of the other that lies entirely on the image of her body's encoder.

**What it still cannot represent:**
- certainty over his reading within a frame (a fourth line, refused);
- his manner as an offset in his own coordinates (left out by Principle 3);
- a reading refined over several steps within a frame.

---

## 14. Ingredients (cited to the X-files) and what was left out

**Used:**
- **X3 A9** (reading him through her own generator, amortised as an encoder tied to that decoder; R103, R108 DF6, R117, R118): R, R†, D1, `rows_other = inverse`.
- **X1 R1** (ridge inverse of her own decoder) and **X2 I2** (one generator in two seats).
- **X3 A8** (one law by role): one R for both people.
- **X3 B1, B2** (write by innovation; evidence-counted gain): (1C)–(2C) on every row.
- **X3 A7** (stored records with keys recomputed).
- **X3 B8** (presence as a point of the domain): w-weighted targets; dead rows at validity 0.
- **X3 B10** (divisive normalisation): ϖ/⟨ϖ⟩.
- **X3 D1, D3** (multi-horizon likelihood; VIB): the objective; one VIB at two masks.
- **X1** (predictive coding, surprise): the common keep statistic, restricted to her channels under the strong forms.
- **EH1-C's map** through v7; **EK4's join and κ mask**; **EK2's (xR), P_R and groups**; **EK3's frozen H\* and share ratio**; **EL2's R†, reading targets and route table**; **v7-10's her-rows-only summaries**.
- **Numerics** (not an X-file ingredient): the centred two-pass variance, in the line of Chan, Golub and LeVeque, "Algorithms for computing the sample variance: analysis and recommendations", *The American Statistician* 37(3):242–247, 1983. Title, venue and pages were checked by web search this round; the paper's content is taken from its abstract.

**Left out:**
- A head trained on readings (refused; H* on R†∘R instead).
- A covariance over his reading within a frame (a fourth line).
- Propagating v^q through R† (only v^z enters, linearised).
- A Jacobian at o^z per module (≈ 45 M MACs per step; per-module J_k at z₀ instead).
- His channels in the common keep statistic at `complete`, through R (one rule kept for both strong rows).
- His reading rows in the summaries at `complete`, through R (the same reason).
- Two separate Π/VIB parameter sets for code° and code• (one set at two masks keeps the parameters of `strong` and `weak` equal).
- Her rows in reading coordinates (her frames are her body).

---

## 15. The standing checklist

### 15.1 K4

- His covered groups are zeroed in v **before R**: under (i) for the write reading and so for his reading-row targets; under (ii) and (iii) for every use.
- **Placement label:** at `complete`, under (i), the reading-space zero write is not the same object as a zero factor on raw rows.
- R's training reads self-frames only.
- **Carried:** shares (0.4, 0.2, 0.4); the word clause at factor 1; both (iii) forms labelled; K4b coincides with `k4_write = 0` with conditioning kept.
- **`words_other = absent`** is labelled "K4 word factor 0: the broader third reading", never a `p3_form` value.
- Rule A choices fall under v8's flip check, tie-breaks included. **No reading is chosen.**

### 15.2 The singular evening at every level; the keep criterion; G1–G5; H1–H3

- **Levels as in the host:** off; learned; dilute 8 / 4 / 2; keep (n). `p3.her_state` runs at every one of them.
- **At `complete`,** his rows' level statistic is the standardised innovation in reading coordinates. Label beside the row: "under complete his rows' singular statistic is measured in her body's coordinates".
- **The keep criterion:** under `strong` and `complete`, `common`'s statistic is her channels' surprise (W3′ c). Label beside the keep row: "under strong and complete, the common criterion reads her channels; under weak, every channel". Keep results are reported per `p3_form`, never pooled (G4). `own` is per row group and unchanged.
- **The keep code is not chosen.**
- **G1:** every per-moment weight is read from contexts of frames ≤ t − 1; R, R†, J_k and the masks add no per-moment weight; the her-channel flag keeps the harness's leak test (it uses Y_{t+0.1 s} only for a write after t + 0.1 s).
- **G2:** q̂ and q̃ are addresses and mixture weights, not bounds.
- **G3, G4:** one meaning per level within each `p3_form`, and results never pooled across rows.
- **G5:** his rows' size-to-persistence coupling is measured in reading coordinates at `complete` (labelled).
- **H1:** logged at every level in every row.
- **H2:** floor levels span the gap law, as in the host.
- **H3:** one meaning of hold: κ_h is a percentile of |M − W₀| per row, so his rows' hold at `complete` is in reading coordinates (labelled).

### 15.3 `seek.forecast`: every route to the forecast handle, guarded

Every guard carries the harness's label: **"encodes no act path; broader than off; not the record's direct-effect form."**

| Door | Route | Test |
|---|---|---|
| D1–D11, D2′, R7-e, R7-s, R8-hi, R8-f | carried registry rows | as filed |
| D12 | a candidate latent or reading of hers → R† → a frame → H* or the read → a forecast | `guard.decode_doors` (R† private; inputs taint-checked to his stored rows or recorded frames) |
| D13 | a candidate frame of hers → his reading-marks | `marks.his_only` |
| D14 | a candidate frame → his reading-row targets | `lived.reading` takes recorded frames only |
| D15 | the masked summaries evaluated at substituted rows | evaluation-only removal passes (D9) |
| R8-k (opened) | his marks from his reading at a substituted frame of hers | `marks.his_only` |
| **D16 (new)** | code• (his-target decoder code, carrying his stored raw values at `strong`) exported to any reader (act head, body read, probes, a planner) | `dec.code_him_private` |
| **D17 (new)** | the her-channel keep statistic evaluated at a candidate frame of hers | `keep_flag` takes recorded caches only; no public caller |
| **D18 (new)** | the window and read decode floors, and the J₀/J_k diagnostics, at candidate inputs | evaluation module only; returned by no public function |

- **Guard:**
  - `reading`, `decode`, `read_p3` and `p3_inputs` are pure in recorded inputs and state;
  - live, everything runs under no_grad with inputs that do not require gradient (asserted);
  - a static scan of call sites; harness R1–R6.
- **Nothing is wired, and no form of "off" is chosen.** This file generates none of her acts.

### 15.4 Every other switch (no-place list kept; none mapped to a setting; nothing decided; no default labelled chosen)

- **`omission.stings`:** placement only.
  - Masked channels write nothing.
  - At `complete` his event rows are reading-mark shares, and the hosted `nonarrival` sub-row acts on them ("changes in her rendering of him"). Results are reported **per `p3_form`, never pooled**.
  - In J-a, "unwritten" is π ≡ 0 on his event group.
  - Innovation on his reading rows writes a predicted change that does not come by construction ("written, not separable").
- **`own.time`:** the map's rows only fade toward W₀; R and R† are stateless. This host's stance-column entry is "only fades". The absence-flow sub-row is untouched.
- **`mourn.drains`, `partner_drain`:** at `complete` the drain's object, his rows, is his reading rows; R is never drained; `drain_depth` is carried.
- **`partner_maps`:** per-partner rows only if `iter.partner_changes` > 0; R is one map for every partner.
- **Guests' templates:** a guest is read through the same R (placement); nothing is enrolled.
- **The permanence floor and the prior pull:** his rows (raw or reading) are pulled to W₀ and floored like every row, at {none, 1 per week, 1 per day, 1 per hour}, with half-life, one-month and one-year columns. Under `blind` the floor is on the real Δt. The joint (pull, floor) row is carried. **None chosen.**
- **Erasing or overlaying; `cause_birth`; `write_depth`:** erase only in this host (labelled); `cause_birth` has no place here; `write_depth` does not apply.
- **ϑ_N:** no effect. R and R† generate features, not her acts. Where EL3's site is hosted (EM3), her rows are raw in every `p3_form`, so `p3_form` does not move that site.
- **The singular evening and `keep_singular`:** §15.2.
- **K4 and its readings, K4b:** §15.1.
- **No place, kept:** `hostile.binds`, `bond.any`, `detach`, `letgo.operator` (and `letgo.floor`), L25, L27, `protest.valued`, `attn.feeds`, `disclose.valued`, `ache.ages`, `depth.*`, `hurt.avoid`, `repay.binds`, `words.return`, `favour.charge`, the habit exponents, K9/Q36 and `send_snippets`.
- `p3_form`, `rows_other`, `ctx_rows`, `dec_code`, `keep_stat_rows`, `mark_input`, `R_train` and `q_norm` are run-level fidelity or engineering flags, not operator rows. **No u slot is added.**

### 15.5 What could reach Claude

Nothing. Readings, decodes, codes, route shares, prices, decode floors and agreement rates are logs, wired to nothing. Principle 4 holds. **No fixed text for Claude is proposed.**

---

## 16. Interface for code base v8 (EM1): what v8 must host for this file to run unchanged

| # | Item | Value | Test | Count |
|---|---|---|---|---|
| I1 | Module | `harness/reading.py`, private: `reading(y, v) → (q [...,16], z [...,32])`; `decode(o [...,48], vv or None) → (mean [...,65] fp32, var [...,65] fp32 or None)`, **centred, per-module J_k** [16, 65, 32] computed at load; `Hstar` handle (H*_gate or H*). Callers by static scan: `build_x`, `lived`, `read`, `closing_heads`, `KeyInverse.logits`, `regressor.feed`, `marks`, EM3's act head and EM4's body input where hosted | `guard.reading_callers`, `R.jac_hash` | — |
| I2 | R's rule and price | v7-2 unchanged; **one price 1.0–2.0 (1.5)** until phase 0b; J_k in the checkpoint | `reading.shared`, `R.pre_hash`, `reading.grad_isolated`, `psi.freeze` | — |
| I3 | Flags | `p3_form` ∈ {weak, strong, complete}, raising if unset, expanding to χ, `ctx_other`, κ mask, `ctx_rows`, `dec_code`, `keep_stat_rows`, `rows_other`, `mark_input` and e^him body inputs (§4.1); **live arm `strong`; `complete` booked, labelled broader**; fine flags for gate diagnostics only | `p3.form_bundle` | — |
| I4 | Row layout | **padded:** rows (o, h, c) `2 × 7 × (65 + C_ev)` unchanged; at `inverse` his rows 0–47 reading, 48–64 dead (validity 0; W₀, biases, Λ₀ frozen at 0); ring 65 fp16 per bin | `rows.layout` (live mask), `rows.dead_never_written`, `ring.reading_roundtrip` | — |
| I5 | `lived` | per-person channel tensor; his readings padded to 65, weights w_f | `lived.reading` | — |
| I6 | `build_x` | under `strong` and `complete`: P_m and **all 14 summaries from her rows** (v7-10), at every level; e^him without body inputs; κ by `p3.kappa_inverse` | `p3.her_state` | — |
| I7 | `read` | `decode` on his live blocks at `complete`; **D_θ per target person: code° (his blocks zeroed at `strong`) for her targets, code• for his**; one Π and one VIB; KL averaged | `rows.raw_is_ek4`, `dec.her_targets_equal`, `p3.complete` | (3·p′) |
| I8 | **`p3.mask_him`** (one function) | used by **every consumer of r and Π**: her decoder targets, EL3's act head (EM3), EL4's body read (EM4), EL6's read (EM6), probes; only his-target D_θ reads code• | `dec.code_him_private`, `p3.her_state` | — |
| I9 | Keep statistic | the harness's `keep_flag(…, channels)` takes `keep_ch`: her channels under `strong` and `complete`, all under `weak` | `p3.keep_stat_hers` | — |
| I10 | Coupling, J-a | `rows_other` as in EL2 I8; strong form = `regressor = inverse` ∧ `ctx_other = inverse` ∧ κ mask ∧ her-channel keep statistic; `complete` priced on feature NLL | `coupling.groups_inverse`, `p3.ctx_inverse_coupling` | coupling complete 629; J-a strong 528 / complete 634 |
| I11 | Marks | `mark_input = reading`: H*(decode(reading(y^•))) at one frame; hers raw | `marks.his_only`, `marks.nest_out` | — |
| I12 | Seat symmetry | T21 at weak only; `p3.person_asym` under strong and complete | `p3.person_asym` | — |
| I13 | Run order | phase 0a → (first full run C/slot may start) → phase 0b Principle-3 tests → R pre-fit → J_k, hash → H*_gate → P3 gates → freeze → full runs | harness run-order check | — |
| I14 | Registry | D12–D18 and R8-k (opened); `p3_form` (map, coupling, J-a) beside the Rule A grid, never in it | `guard.decode_doors` | — |
| I15 | Numerics and memory | `num.no_tf32` covers decode's fp32 path; `decode.var_train_precision` in phase 0b; `mem.reserved` and `perf.card_timing` with `decode` live; **A0 + complete at B = 48**; C store on + complete ≤ 19.3 GiB reserved | phase 0b | — |
| I16 | Counts to host | map C strong **485**, S strong **404**; map C complete **595**, S complete **514**; with events 615 | — | — |

If v8 writes R's constants differently, (3·p′) does not change: it reads R and R† by name, and only the token figure (±10) moves. If something must give way, my order of preference is: (1) `p3.her_state` as the defining test; (2) the per-target code; (3) one R object and price; (4) centred variance in fp32; (5) padding (a ragged layout is equivalent if v8 prefers it, at the cost of N5′).

---

## 17. Ablation predictions (stated before any run; not evidence)

- **strong against weak:** the largest cost is on his targets at 0.1–2 s (raw kinematics, turn one-hots), with s_κ largest at short horizons. Her targets change little. With per_target the cost on his targets at 2–30 s is **smaller** than EL2's figure.
- **shared_masked against per_target:** a positive price on his targets only, largest at 2–30 s; exactly 0 on her targets.
- **The her-channel keep statistic:** at keep levels × `common`, her rows' kept-moment rate moves slightly (fewer moments flagged by his surprise alone). Visible only per keep cell.
- **complete against strong:** his targets pay roughly F_dec^w at every horizon, minus what D_θ recovers (most at 10–60 s); her targets change within the seed spread. If her targets improve, the reading rows carry information about him in a form her forecasts use better (evidence for clause (a)'s route).
- **J_k against J₀:** better calibration of his reading rows in the z² tails; mean NLL within the spread.
- **Centred against moment variance in bf16:** the moment form produces negative or zero variances and NaN gradients on a small share of steps; the centred form produces none.

---

## 18. Own objections (EM2 against itself), each with its repair

1. **The per-target code doubles Π/VIB at `strong`, and code• is a new object that carries his raw stored values.**
   - *Repair:* it carries exactly what the record permits (his own forecast). It is private by test (`dec.code_him_private`, D16), costs ≈ 0.09 M MACs, and has no new parameters.
2. **Restricting the common keep statistic to her channels changes the column's meaning between rows.**
   - *Repair:* labelled beside the keep row; results never pooled across `p3_form`. The alternative (his raw surprise deciding her keep) breaks clause (b) at `strong`. At `complete` the through-R form is left out only to keep one rule (§14).
3. **`p3.her_state` over every operator cell is a large test grid.**
   - *Repair:* synthetic tensors, short windows, one finite-difference direction per channel group. Estimated inside phase 0b's 0.15–0.3 GPU-h. A cell that cannot be built is reported, and the row is "not implemented" there.
4. **Padding wastes 17 rows per bin of his.**
   - *Repair:* ≈ 0.47 MB per stream of state and nothing in compute (dead rows are skipped in R† and contribute no loss). It buys identical shapes across rows.
5. **J_k is still linearised at the rest point.**
   - *Repair:* label kept; calibration per z² band; the per-o^z Jacobian is left out on cost.

---

## 19. What is closed and what is open

**Closed (on paper):**
- `strong` with W3′ is the live arm, worded as CCEL3 ruled; `complete` is booked beside it, labelled broader, and not ranked;
- C's summaries from her rows at every singular-evening level, keep level and floor level, with one defining test;
- the common keep statistic as a route of his raw frame into her rows, closed;
- `strong`'s price no longer inflated by over-closing his own decoder correction;
- R†'s variance non-negative and stable in bf16 (centred, fp32), with per-module Jacobians;
- his rows padded to v8's tensors;
- q̂'s alive rule; one R price;
- F_dec at frame, window and read scales; route shares (ten routes, split by target person) and forecast prices stated as training measures;
- every route to the forecast handle guarded (D12–D18, R8-k).

**Open:**
- what each row costs in forecast, and every decode floor: training;
- whether `complete` ever becomes the live arm: the operator's (a widening of a decided Principle's scope), not this search's;
- whether reading-marks stay alive, whether J_k's variance is calibrated, and whether q̂ needs softplus: the gate;
- whether `p3.her_state` finds a route beyond those listed: phase 0b;
- certainty over his reading within a frame: a fourth line, refused;
- every operator switch.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
