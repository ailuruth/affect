# ET2: the satiable body final, with J-allo-a frozen for a first-wave set

Designer ET2, round ET, 2026-12-22, under the operator decision of 2026-12-21. Slot: row ET2 of op-round-ET/00-brief.md (deepens ES2, op-round-ES/ES2-satiable-body-run-ready.md). **Nothing was trained, simulated or opened; no data was read.**

**Count, first.** **Three equations** (three display lines, three assignments; one state rule, h; the ring is a primitive), in every setting this file offers, J-allo-a included. **Identical in length to the ES parent: 468 (R as symbol) / 547 (R written), 0 tokens and 0 % change** (ES2 filed 468 / 547). Every repair in this file sits in the backward pass, the where-list, the storage layout, the harness or a label; none touches a displayed symbol. Counting convention: CCEB1's, as kept through CCEN1's R-N1 and CCEO1's R-O rulings (a function of the input or the state is displayed in the line that uses it; parametrisations and schedule facts go in the where-list; ring buffer, stated MLPs, softmax, LN, max, [·]₊ are primitives); R given both as a symbol and written out (+79, EN4's block). Tokens from CCEH1's len.py, copied unchanged from /tmp/claude-0/ES2/ into /tmp/claude-0/ET2/; on the three blocks below it prints 219 / 129 / 120, as CCES1 reproduced for ES2. A private count, not evidence.

## The three equations

$$
\textbf{(1·h) body}\qquad h^p_t=\mathcal S_{\Delta t^b_t}\big(h^p_{t-1};\,x^p_t,\,\mathbb 1^{\rm gap}_t\big),\quad \mathcal S_\Delta(h;x,\gamma)=h^\ast+(h-h^\ast)\odot e^{-\Delta\odot(k(x)+\ell(x,\gamma))},\ h^\ast=k(x)\oslash\big(k(x)+\ell(x,\gamma)\big),\quad \big(k(x),\ \ell(x,\gamma)\big)=\big(\rho(\mathrm{MLP}_k\,x),\ \rho(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \rho(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\quad x^p_t=\big[\hat g^p_t;\ \hat g^{\bar p}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

$$
\textbf{(2·s) incentive}\qquad s^p_{i,t}=\Big[\Psi\big(\hat h^p_t\big)-\Psi\big(\mathcal S_{\tau_c}(\hat h^p_t;\,P^pg_i,\,0)\big)\Big]_+,\quad \Psi(h)=\big\|\omega\odot[\theta-h]_+\big\|_4^2,\quad \hat h^p_t=h^p_t\odot e^{-\tau_a\odot\ell(x^p_t,\mathbb 1^{\rm gap}_t)},\quad g_t=\Big[\hat g^{\circ}_t-(1-\vartheta)\odot\mathrm{sg}\big(\hat a_t-\hat a^{\rm tw}_t\big);\ \hat g^{\bullet}_t\Big]
$$

$$
\textbf{(3·r) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,x^{\circ}_t;\ o^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad o^r_t=\Big[\textstyle\sum_{i\in\{t\}\cup\mathcal W_t}\operatorname{softmax}_i\big(x^{\circ\top}_tW_{Q,j}^{\top}W_{K,j}\,g_i/\sqrt{d_k}+\beta_j\,s^{p(r)}_{i,t}\big)\,W_{V,j}\,g_i\Big]_{j=1}^{H}
$$

R written out (R-wr. footing; EN4's block, unchanged): R(y,v) = (q̃, z₀ + Σ_k q̃_k κ₀ ⊙ Ẽ_k((ϖ/⟨ϖ⟩_v) ⊙ v ⊙ (y − g_k))), q̃ = softmax_k(log π_k − (ψ/2F̄_v) 1ᵀ(ϖ ⊙ v ⊙ (y − g_k)^{⊙2})).

| Line | ES2 (filed; CCES1 recount) | **ET2** | Change |
|---|---|---|---|
| (1·h) body | 219 | **219** | 0 |
| (2·s) incentive and record | 129 | **129** | 0 (the share is stored as its own ring field, §3.3; the displayed g_t is the same function of the same quantities) |
| (3·r) read | 120 | **120** | 0 |
| **Total, R sym. / R wr.** | **468 / 547** | **468 / 547** | **identical (0 %)**; against ER1 (447 / 526) still +21 |
| J-allo-a hosted (act path is the harness's) | 468 / 547 | **468 / 547** | 0 |
| J-allo-a with the act and twin draws written in ((2·s-a) 157, (3·r-a) 149; ES2's displays, unchanged) | 525 / 604 | **525 / 604** | 0 (transparency print; the binding count is the hosted one) |
| Rule-A arm `incentive = intake` on this body line | 480 / 559 | 480 / 559 | 0 |

**J-allo-a printed with the draws** is ES2's (2·s-a) and (3·r-a), unchanged; they are not repeated here (ES2 §"The three equations"). The binding count is the hosted 468 / 547, as for every J-*-a since EQ4.

### Where-list (ES2's, restated briefly; what changes in ET2 is marked **ET2**)

- **Seats.** p ∈ {∘ her, • him}; p̄ the other seat. One law for both seats, with her parameters; his seat's pass uses detached copies of MLP_k, MLP_ℓ, ω, θ, τ_a, τ_c (`body_grad = self`), so her body law is never fitted to forecasting him.
- **Inputs per 100-ms frame** (v10's cleaned inputs after the one offline debleed; shapes only): f^p_t ∈ ℝ⁶⁵, m^p_t ∈ [0, 1]⁶⁵ (presence × validity × K4 at `k4_write` per group × `self_write`), 𝟙^gap_t, b_t (birth), Δt_t, the folded gap length Δ_t.
- **ĝ^p_t ∈ ℝ¹³⁰**: each person's frame as her own body would show her reading of it (R†∘R mean part with its mask) under `strong`/`complete`; (m ⊙ f, m) under `weak`. ĝ°(a): the same map applied to an act a of hers on her seat's mask. x^p_t = [ĝ^p_t; ĝ^p̄_t] ∈ ℝ²⁶⁰.
- **(1·h).** 𝒮_Δ(h; x, γ) is the body's exact zero-order-hold step under rates (k(x), ℓ(x, γ)) for a duration Δ (scalar, or per-variable vector in (2·s)). MLP_k: 260 → 128 GELU → 8; MLP_ℓ: 261 → 128 GELU → 8 (reads γ). Rates in [r_lo, r_b], r_b = 1 s⁻¹, r_lo = 1/172,800 s⁻¹ (engineering; a speed bound, not a permanence-floor level). The rates read x and γ only, never h, Ψ, s, a read or a share (X2 I23).
- **ET2, folded-frame wording (CCES1 ES2-m2).** Δt^b_t = Δt_t on an ordinary frame. **On a folded frame (the first real frame after a gap) line (1·h) is applied twice: first for the absence, at x = x_∅ (the absent frame, ĝ = (0, 0) on both halves), γ = 1, duration κ_u(Δ_t)·(1 − 𝟙^held_u); then for the real frame, at x_t, γ = 0, 0.1 s. ĥ in (2·s) reads the second application's load ℓ(x_t, 0). The display shows one application with 𝟙^gap_t; this schedule fact is where it is stated.** The two affine steps compose into one scan coefficient pair; the real frame is never read with the gap flag; the ring writes only the real frame.
- **Birth.** At a life's first step h ← h*_∅ (𝒮's balance at x_∅, γ = 1); every ring record dead; an affine mask in the scan; no gradient across a birth. No reset at a new partner.
- **(2·s).** The record's value is its full step: 𝒮_{τ_c}(ĥ; P^p g_i, 0), with its intake and its load, gap flag 0; s is the drop in drive that step brings, or 0 (outer ramp). P^∘ = I; P^• swaps a record's halves. Record rates per seat are cached at the write (fp32).
  - θ = ξ_max σ(θ̃) ∈ (0, ξ_max)⁸, ξ_max = 0.9; ω = softplus(ω̃); τ_a = 60 s · σ(τ̃_a); τ_c = softplus(τ̃_c).
  - Ψ(h) = ‖ω ⊙ [θ − h]₊‖₄²: Keramati and Gutkin's drive with n = 4, m = 2 (innate form; not an operator row; unrelated to the habit-exponent switch). Computed zero-safe.
  - **ET2, the backward (§2):** every forward value is exact. In the backward only, Ψ carries a **per-variable revival tail** on coordinates at or above their level, and the outer ramp a sigmoid derivative. Both are written as parenthesised straight-through terms (§3.1). ES2's softplus surrogate inside the 4-norm is retired.
  - **ET2, the record's storage (§3.3):** each ring slot holds the lived reading ĝ_i (both halves) and **the share σ_i = ĝ°(a_i) − ĝ°(a^tw_i) ∈ ℝ⁶⁵ as its own field**; g_i = [ĝ°_i − (1 − ϑ)⊙[σ_i; 0]; ĝ•_i] is formed from the two fields. The value is the displayed g_t bit for bit. Without an act head σ ≡ 0. **ϑ is ϑ_N's level, read from the operator row u; no level is chosen here.**
- **(3·r).** H = 4 heads, d_k = 32, W_{Q,j}, W_{K,j}, W_{V,j}: 260 → 32; β_j = softplus(β̃_j) ≥ 0, initialised at 1. Entry {t} is the present record. Π: ℝ³⁸⁸ → ℝ²⁵⁶ per target; VIB and D_θ are v10's (seven windows, 2–30 s). c_t = Π[x°_t; o^her_t] (pre-VIB) is her code; c^tw_t the same with β = 0. The act head 𝒜 reads only sg(c) and sg(c^tw).

---

## In words

- She carries eight unnamed slow numbers per seat, each between empty and full. What fills a number and what drains it are learned from what both people's faces and voices are doing, read through her own body. Each number has a learned level above which it is "enough".
- Every lived moment is kept for a minute. When she recalls one, it is worth the drop in her need that living that moment a little longer would bring, under her body's own law, counting what it fills and what it drains. A moment that would not lower her need is worth exactly nothing.
- When nothing lacks, her read is exactly the read with no body at all.
- **New in ET2, during training only:** a number that sits above its level still gets a small learning signal, as if it lacked a little. The signal no longer depends on the other numbers, and its size is now checked against a real yardstick. It changes nothing she computes, only how her body learns.
- With her acts on, what she remembers of a moment she produced, and how much need draws her back to it, both leave out the part her present need put into the act. That part is stored apart, at the operator's level ϑ_N, never chosen here.

---

**Read:** op-round-ET/00-brief.md (Rules followed as written); problem-core-operation.md (the 2026-12-21 decision, last section); brief.md at the repository root (there is no research/mechanism/brief.md), Principles 2, 3, 4, 6 and 10 especially; report.md's summary, its open list with the context notes, and Report 144; critic-CCES1.md, critic-CCES2.md and critic-CCES3.md (their ES2 sections, joins, slots, table G and the checklist; their ES1 and ES5 items where they touch this family); ES2 in full; ES1 (v10.4 + harness v18: v10.4-1 to -10, the hosted table, B.7–B.10); ES5's join body (for the shared parametrisation, §4). training/data/README.md and loader.py were not reopened (shapes as ER1, ES2 and CCES2 took them). **No data was opened.**

**Private files** in /tmp/claude-0/ET2/ (none of this is evidence): len.py (CCEH1's script, unchanged), eq.md and eqa.md (ES2's displays; 219 / 129 / 120 and 157 / 149 reproduced); surr.py (the backward magnitude of the drive term to θ_v against the distance above the level: ES2's filed surrogate, CCES2's quadratic form, and the tail of §2 at β_r ∈ {5, 7.5, 10, 15, 20}; it reproduces CCES1's 5·10⁻², 1.5·10⁻³, 3.3·10⁻⁵ at d = 0.05, 0.10, 0.15 with one other variable at deficit 0.3); st.py (fp32: the parenthesised x + (y − y) equals x on 10⁵ of 10⁵ values, the unparenthesised (x + y) − y on 17.7 %; tensor sizes; set sums).

---

## 1. Every objection from the ES critics against ES2, with its repair and where it sits

CCES1's serious objection first; then CCES1's minors, CCES2's items, CCES3's rulings and labels.

| # | Critic, item | Objection | Repair (in this file) | Where |
|---|---|---|---|---|
| **1** | **CCES1 ES2-S1 (serious)**; CCES2 ES2-T1 | the surrogate's revival reach is overstated about 1,000-fold: the gradient to θ_v above the level falls like e^{−4β_s d} (e^{−2β_s d} with all satiated), 4.6·10⁻⁵ of its level value at d = 0.15, and depends on the other variables through Ψ(ũ); `allo.surrogate_reach` tests only "nonzero"; the shared hidden layers see nothing beyond d ≈ 0.05 | **both parts taken.** (a) **Restated** for the record: ES2's filed surrogate had a useful reach of about 1/β_s = 0.05, not 0.15. (b) **A per-variable quadratic backward with its own temperature**: on every coordinate the backward of Ψ gains the derivative of T(h) = Σ_v ω_v²(sp_{β_r}(θ_v − h_v)² − [θ_v − h_v]₊²), β_r = 10 (engineering, pre-registered), forward bit-equal. It reads no other variable; it leaves the exact L⁴ gradient untouched on deficits up to a bias ≤ 0.07 ω_v² that vanishes like u e^{−β_r u}. **Magnitude reach test:** at d = 0.05 / 0.10 / 0.15 the drive term's backward to θ_v is 8.9·10⁻² / 4.2·10⁻² / 1.8·10⁻² of the unsatiated reference (≥ 10⁻² required), bit-identical whatever the other seven variables are; useful reach 0.185. **Finding:** CCES2's quadratic form at β_s = 20 is the lone-variable case of ES2's surrogate and gives 5.8·10⁻⁴ at d = 0.15, failing its own 10⁻² test: the temperature, not the exponent, sets the reach | §2; §3.2; §10 (0b group); §8.1 (A2) |
| 2 | CCES1 ES2-m1 | the straight-through code was not parenthesised: (sg(x) + y) − sg(y) equals x only at x = 0 | `psi_st` and `ramp_st` written as x + (y − sg(y)); `allo.surrogate_forward_equal` tests off satiation as well (fp32: 10⁵ of 10⁵ bit-equal parenthesised against 17.7 % unparenthesised, st.py) | §3.1; §9 |
| 3 | CCES1 ES2-m2 | the display shows one application of (1·h) with 𝟙^gap, while a folded frame applies it twice | where-list wording: "on a folded frame the line is applied twice, the second time with 𝟙^gap = 0; ĥ reads the second application's load" | where-list |
| 4 | CCES1 ES2-m3; CCES2 O-3 | the record's her half mixes a `realised` part and an `own_cf` part in one tensor; per-leaf typing cannot split a sum | **the share is its own ring field** (600 × 65 fp16 per stream, 78 kB; 5 MB at B = 64); g_i formed from (ĝ_i, σ_i, ϑ); K, V and rate caches typed by the closure rule; `allo.share_field_recompose` | §3.3; §10 |
| 5 | CCES1 ES2-m4 | P2 with acts holds for the subtracted moment | wording: "at ϑ < 1 a moment she produced is never worth more than what she lacks, valued as the moment with her need's share removed" | §2.4; §6 |
| 6 | CCES2 ES2-T2 | the λ_b re-run is unpriced | booked as a sensitivity beside the lean, not in it: +0.98 data-centre (4090 1.6 h, 3090 2.1 h) | §11 |
| 7 | CCES2 memory | chunk-batched memory under-booked (drive tensors ≈ 1.4–1.8 GiB, read logits ≈ 1.4 GiB) | **corrected row:** allocated ≈ 9.5–12.6 GiB, reserved ≤ 14.5, plus device context ≤ 0.6 by `mem.reserved` at device level; **headroom ≥ 7.5 GiB with a display**; fallback 50-frame segments | §11 |
| 8 | CCES2 ES2-T3; §1.4 items 3–5 | `proj_R1`, the two-pass hook (`draw_batch`), per-group ε, the leaf-type mapping are not in v10.4 | stated as the interface needed from v10.5 (§10, I-1 to I-16) | §10 |
| 9 | CCES2 O-1 (for every act family) | after a gap the draw stays on the pre-gap state | **the draw re-formed:** on a gap stream the family produces the absence row's code (her read at x_∅ with the post-absence body, ring held, nothing written); the harness re-forms the draw's past part from it; ε at t keeps reading frame t's own reading in training. `allo.gap_draw_reformed`; `slot.conform.gap_fold` with acts | §3.4 |
| 10 | CCES3 slot; CCES2 I-12 | the two-pass variant's equality needs a precise test | **`allo.two_pass_equal` in three parts:** shares bit-identical between pass 1 and the per-frame loop; pass 2's gradient equal to the per-frame loop's to `chunk_vs_step` tolerance; VIB noise counter-keyed in both | §3.5 |
| 11 | CCES3 slot; CCES2 O-11 | `mem.reserved` before the acts gate | `mem.reserved` at device level (`mem_get_info`), in phase 0a, before the lean's first gate and again before the acts gate, both cards | §11 |
| 12 | CCES3 ruling 2 | ϑ_N reaches two things inside its one site | **the two-channel label:** "at ϑ_N below 1, both what she recalls of a moment she produced and how much her need draws her back to it exclude the part her need put into the act" (inside the site, not a second site) | §6; §13 |
| 13 | CCES3 ruling 3 | `allo.his_share` invites naming a variable | label beside every table: "a share is not a name; a variable fed mainly through his half is not thereby the social need of Principle 6: it may be her mirroring, a load-linked quantity, or a channel both people share; no variable is reported as any need" | §5.1; §13 |
| 14 | CCES3 ruling 4 | the drain (ii) needs its label | label beside `drain_scope`: "her own body keeps whatever his frames filled in it; a his-only drain removes his frames from her recall and resets her model of his body, not what living with him did to hers" | §5.4; §13 |
| 15 | CCES3 other | the λ_b rule needs its label | "λ_b changes how fast the body learns, not whether a variable is satiable; A1–A6 are printed at both λ_b if the re-run occurs" | §3.6 |
| 16 | CCES2 §6; CCES3 §6; slot | one body parametrisation for ES2 and ES5's join | **`BodyLaw`, fixed here for ET3** (§4): rates, step, gap sub-step at the absent frame, birth, levels, horizon, lack, initialisation, numerics, backward constants; `body.law_shared` | §4 |
| 17 | CCES1 ES1-S1 (for this family) | derivative coverage misses threshold paths | this family has no hard threshold on a draw path except the ramps, whose value change is covered by **value coverage** (re-draw and compare); [P-ET2]'s declaration is checked by both traces | §3.3; §10 |
| 18 | CCES2 ES2-T1, second half | A2's threshold should read "within the measured reach" | A2: share of satiated frames with ĥ_v − θ_v ≤ d_reach = 0.185 (the computed 10⁻² point at β_r = 10); "always satiated beyond the surrogate's measured reach" | §8.1 |
| 19 | CCES1 (most promising) | ES2 supplies the body law that ES5's join and J-vp-n reuse | stated as `BodyLaw` (§4); J-vp-n is ET5's to write | §4; §12 |

Every CCER item ES2 answered stays answered as ES2 filed it (ES2 §1, rows 1–21); none is reopened.

---

## 2. The serious objection answered: revival with a measured reach

### 2.1 What was wrong, restated for the record
ES2's backward replaced u = [θ − ĥ]₊ by ũ = softplus(β_s(θ − ĥ))/β_s inside the 4-norm. The backward to θ_v at a variable d = ĥ_v − θ_v > 0 above its level is 2ω_v⁴ũ_v³/Ψ(ũ) · σ(−β_s d). With ũ_v ≈ e^{−β_s d}/β_s and Ψ(ũ) set by the other variables, it falls like e^{−4β_s d}; with every variable satiated, Ψ(ũ) shrinks with ũ_v and it falls like e^{−2β_s d}. At β_s = 20, relative to its value at the level, it is 5.0·10⁻², 1.5·10⁻³, 3.3·10⁻⁵ at d = 0.05, 0.10, 0.15 with another variable at deficit 0.3 (surr.py; CCES1's figures). **ES2's sentence "the surrogate reaches about 3/β_s = 0.15 above the level" was wrong; its useful reach was about 1/β_s = 0.05.** It also depended on the other variables, so the hidden layers of MLP_k and MLP_ℓ, which every variable shares, saw almost nothing from a satiated variable while another was in deficit.

### 2.2 Why the quadratic alone does not repair it
CCES2 proposed taking the backward from the quadratic drive Ψ̃₂ = ‖ω ⊙ ũ‖₂², per-variable slope 2ω_v²ũ_v σ(β_s(θ_v − ĥ_v)). That removes the cross-variable dependence (the right half of the repair). But for a lone variable the L⁴ drive *is* the quadratic one, so at β_s = 20 the slope is the lone-variable column of ES2's own surrogate: 2.3·10⁻⁴ at d = 0.15 against an unsatiated reference of 0.4 (one variable at deficit 0.2, ω = 1), a ratio of 5.8·10⁻⁴. **It fails the magnitude test CCES2 set for it (≥ 10⁻² at d = 3/β_s).** ũσ decays like e^{−2βd} whatever the exponent of the drive; the temperature sets the reach.

### 2.3 The repair: a per-variable revival tail at its own temperature
**Backward only.** The forward of (2·s) is unchanged (exact Ψ, exact ramps; P0–P7 bit for bit). Define, per variable,

  T(h) = Σ_v ω_v² ( sp_{β_r}(θ_v − h_v)² − [θ_v − h_v]₊² ),  sp_β(z) = softplus(βz)/β,  β_r = 10 (engineering, pre-registered; never chosen by loss).

and use Ψ_st(h) = Ψ(h) + (T(h) − sg(T(h))) in both Ψ terms of (2·s), with the exact Ψ differentiated (zero-safe) beside it. The outer ramp's backward is σ(β_s z) at the exact difference z, β_s = 20: ramp_st(z) = [z]₊ + (sp_{β_s}(z) − sg(sp_{β_s}(z))).

What the backward then is, per coordinate v (write u_v = [θ_v − h_v]₊, d_v = h_v − θ_v):
- **Satiated (u_v = 0):** the exact derivative is 0; the tail gives ∂/∂θ_v = 2ω_v² sp_{β_r}(−d_v) σ(−β_r d_v), which **reads no other coordinate** and falls like (2ω_v²/β_r) e^{−2β_r d_v}.
- **In deficit (u_v > 0):** the exact L⁴ derivative 2ω_v⁴u_v³/Ψ, which carries P4's potentiation and inhibition structure, **plus** 2ω_v²(sp_{β_r}(u_v)σ(β_r u_v) − u_v), a bias in [−0.025, +0.069]·ω_v² at β_r = 10, largest at the level and vanishing like u_v e^{−β_r u_v} (surr.py). ES2's filed surrogate biased every deficit coordinate (ũ ≥ u everywhere); this one leaves the deficit gradient exact away from the level.
- **Continuous at the level:** both sides give ω_v² log 2/β_r = 0.069 ω_v² at d = 0.
- **Guards see the exact derivative:** in `num.sg_transparent` mode T − sg(T) has zero derivative, so every dependence test sees exact Ψ (zero-safe keeps it finite).

**Magnitudes** (drive term, ω = 1, against the unsatiated reference 0.4; surr.py):

| d above the level | ES2 filed, another variable at 0.3 | CCES2's quadratic at β_s = 20 | **ET2 tail, β_r = 10** | ET2 at β_r = 5 / 15 (for scale; not chosen) |
|---|---|---|---|---|
| 0 | 1 (reference at level) | 8.7·10⁻² | **1.7·10⁻¹** | 3.5·10⁻¹ / 1.2·10⁻¹ |
| 0.05 | 5.0·10⁻² of its level value | 2.1·10⁻² | **8.9·10⁻²** | 2.5·10⁻¹ / 4.1·10⁻² |
| 0.10 | 1.5·10⁻³ | 3.8·10⁻³ | **4.2·10⁻²** | 1.8·10⁻¹ / 1.2·10⁻² |
| 0.15 | 3.3·10⁻⁵ | 5.8·10⁻⁴ | **1.8·10⁻²** | 1.2·10⁻¹ / 3.2·10⁻³ |
| 10⁻² point (useful reach) | ≈ 0.05 | 0.073 | **0.185** | 0.445 / 0.108 |
| largest bias on a deficit coordinate | ≤ log 2/β_s = 0.035 on ũ, everywhere | as ES2 | **≤ 0.069 ω_v², at the level only** | 0.139 / 0.046 |

**Why β_r = 10 (engineering, fixed before any run, never by loss):** it is the largest temperature (smallest bias) whose 10⁻² point lies beyond d = 0.15, the distance both critics used. β_r = 5 reaches farther at twice the bias; 15 fails at 0.15. The value is in v10.5's engineering registry; no arm on it is drawn.

**The restated reach (the record's sentence for ET2):** "a variable above its level receives, in training only, the gradient of a quadratic tail of its own; it falls like e^{−2β_r d} with the distance d above the level, independent of every other variable, and stays at or above 10⁻² of an unsatiated variable's gradient up to d ≈ 0.185 (β_r = 10). Beyond that a variable is printed 'always satiated beyond the surrogate's measured reach'; nothing revives it silently."

### 2.4 Properties, for every parameter value (forward unchanged, so ES2's proofs stand)
Fix any parameters, any ϑ ∈ [0, 1], any input stream. **P0** h ∈ (0, 1)⁸ (convex combination; the gap step a composition of two). **P1** at satiation of seat p every s^p_{i,t} = 0.0 and every read with p(r) = p equals the β = 0 read bit for bit; at satiation of her seat at frame t − 1 ϑ_N's argument is exactly 0 (the outer ramp is necessary for this). **P2** 0 ≤ s ≤ Ψ(ĥ) − Ψ(𝒮_{τ_c}(ĥ; r_b, r_lo)) ≤ Ψ(ĥ) ≤ ‖ω ⊙ θ‖₄²; **with acts at ϑ < 1 this bound is for the moment as subtracted** (CCES1 ES2-m4). **P3′** s non-decreasing in each record intake, non-increasing in each record load, saturating; concavity not claimed. **P3″** s is the drive drop over τ_c of the record's moment under the body law, intake and load both, gap flag 0, where positive, else 0. **P4** Keramati and Gutkin's first-order form (first order only). **P5** net drive reduction over any interval at most one full drive. **P6** one frame moves each h_v by at most 18.1 % of its distance to balance; one record is one of ≤ 601 softmax terms shifted by ≤ β_jΨ(ĥ). **P7** a moment whose full step does not lower any deficit coordinate is worth exactly 0. Proofs: ES2 §2.2, re-derived by CCES1. None reads the backward.

**New, P8 (the backward is per-variable on satiated coordinates).** For every parameter value and every state, the backward of Ψ_st to (θ_v, h_v) at a coordinate with u_v = 0 is a function of (θ_v, h_v, ω_v) alone. *Proof:* the exact term's v-th partial is 2ω_v⁴u_v³/Ψ = 0 at u_v = 0 (zero-safe where Ψ = 0); T is a sum of per-coordinate terms. ∎ Test `allo.surrogate_per_variable`.

---

## 3. Code-level repairs and the tests that hold them

### 3.1 Parenthesised straight-through (CCES1 ES2-m1)
`psi_st(h) = Psi0(relu(th − h)) + (T(h) − sg(T(h)))` and `ramp_st(z) = relu(z) + (sp(z, bs) − sg(sp(z, bs)))`. For every finite y, x + (y − y) = x in IEEE arithmetic (y − y = +0.0; x + 0.0 = x, signed zero preserved for x = −0.0 since −0.0 + +0.0 = +0.0 is the one case, and it is absorbed by β_j·s as ES2's P1 shows). **`allo.surrogate_forward_equal`**: the forward of `psi_st` and `ramp_st` equals the exact Ψ and ramp bit for bit on 10⁵ random fp32 states, satiated, near-satiated and far from the level (the unparenthesised form fails on 82 % of them, st.py).

### 3.2 The magnitude reach test (replaces "nonzero")
**`allo.surrogate_reach`** (phase 0b, synthetic states, fp32): for each v and each d ∈ {0.05, 0.10, 0.15}, with the other seven variables (i) all satiated, (ii) one at deficit 0.2, (iii) all at deficit 0.3:
- |∂Ψ_st(ĥ)/∂θ_v| ≥ 10⁻² · r_ref, with r_ref = |∂Ψ/∂θ| of a lone variable at deficit 0.2, ω = 1 (= 0.4), scaled by ω_v²; expected 8.9·10⁻², 4.2·10⁻², 1.8·10⁻²;
- the value is bit-identical across (i)–(iii) (P8);
- at the record level, the median |∂s_i/∂θ_v| over satiated records is printed (a log, read by nothing; it is smaller, because a record's value is a difference of two drives).

**`allo.surrogate_bias`** (0b): on deficit coordinates the added term lies in [−0.026, 0.070]·ω_v² and is below 10⁻³ ω_v² for u_v ≥ 0.72 (β_r = 10). Logged in training: the share of the body group's gradient norm from the tail (`allo.tail_share`), read by nothing.

### 3.3 The share as its own ring field; leaf typing (CCES1 ES2-m3; CCES2 O-3)
- **Ring slot** = (ĝ_i ∈ ℝ²⁶⁰ fp16, σ_i ∈ ℝ⁶⁵ fp16, birth, alive) plus caches (K_i, V_i per head; record rates k_i, ℓ_i per seat, fp32). σ_i = ĝ°(a_i) − ĝ°(a^tw_i) is the mean-part difference (the mask parts of ĝ°(a) and ĝ°(a^tw) are equal, so their difference is exactly 0 and is not stored).
- **g_i = [ĝ°_i − (1 − ϑ)·[σ_i; 0]; ĝ•_i]** is formed from the two fields when the caches are computed: at the write live, and at each re-encoding under the current parameters in training (X3 A7). ϑ is drawn per stream and fixed for a life, so "subtract at the write" and "subtract at the read" (CCES1's wording) give the same value bit for bit; the cache is formed once.
- **Types** (v10.5's widened classes, CCES2 O-3): σ is `own_cf` (her draw written into her own memory, rendered or not, never paired with his outcome; route **O8-4**); ĝ of records born ≥ t + 1 and h° are `realised` (her rendered act re-entered as an input at t + 1, and what was lived after it); K, V and the rate caches take the union of the types they are computed from (closure rule); `source` = ∅ (no entry is indexed by her draw as a regressor of him). Certificate (a) is admissible only through coverage and `realised_paths` passing, never vacuously.
- **Coverage, both forms** (CCES1 ES1-S1): the forward-tangent trace and the value trace (re-draw her ε at t with a fresh sub-key and compare every leaf at t + 1 … t + 20 bit for bit) must both find only typed leaves. In this family the draw reaches state only through σ (smooth), through re-entry (smooth in the lived frame) and through the two ramps of (2·s), which hold no state; the value trace is what catches a leaf moved only across a ramp's kink.
- Tests: **`allo.share_field_recompose`** (K, V and rate caches recomputed from (ĝ, σ, ϑ) equal the stored caches bit for bit; at ϑ = 1 and at σ ≡ 0 they equal the lived-only caches); **`allo.theta_site_only`** (substituting every draw value changes only σ of records born at t + 1 and what is computed from it; no his half, no k•, ℓ• of a his half, no h• input at write time); **`guard.realised_paths`** with `reenter` off and σ frozen: every `realised` leaf bit-identical.

### 3.4 After a gap, the draw re-formed (CCES2 O-1)
- In the unfolded reference the first real frame's draw is formed from the absence row's code. On a folded frame the family therefore exposes **`absence_code(st, Delta, u)`**: her read with x° = x_∅, the body after the absence sub-step, the ring held, nothing written (one extra read on ≈ 2 % of frames). The harness re-forms the draw's past part (q̂, ẑ^act, ŝ) from it, for both readers (c and c^tw at the same ε). In training ε keeps reading frame t's own reading (her recorded deviation); live it is one truncated draw formed after the absence.
- No draw on the absence itself; one share, for the real frame, in the record born at t.
- Tests: **`allo.gap_draw_reformed`** (the folded loop's ActDraw at the first post-gap frame equals the unfolded reference's to fp32 tolerance) and `slot.conform.gap_fold` with acts on, on `family_loop` and on the two-pass `run_chunk` (CCES2 O-4's form).

### 3.5 The two-pass equality test (CCES3; CCES2 I-12)
Why the two forms agree: every act-derived quantity in the family enters under sg (the share, the re-entered act), and in training her recorded frames do not depend on the draw. The training gradient is therefore the gradient of L_total at fixed shares; any procedure that computes the same shares and then the same loss gives the same gradient.
- **Pass 1** (no grad, per frame, `family_loop` at L = 1): from the carried state, forms c_{t−1}, c^tw_{t−1}, the draws (re-formed after gaps, §3.4) and every σ_t.
- **Pass 2** (grad, chunk-batched `run_chunk`): the shares enter as inputs; everything else as the lean.
- **`allo.two_pass_equal`, three parts** (phase 0b, synthetic streams with ≥ 2 folded gaps per chunk, acts on, ϑ ∈ {0, 0.5, 1}):
  1. the shares of pass 1 equal those of the per-frame loop with gradient, **bit for bit** (same kernels; grad mode does not change values);
  2. the parameter gradient of pass 2 equals that of the per-frame loop to `slot.conform.chunk_vs_step`'s tolerance (10⁻⁵ relative, fp32 body and drive, bf16 read at its tolerance), **including the act head's gradient**, which comes from its own command likelihood alone;
  3. VIB noise and any dropout keyed by (run seed, stream, frame) in both forms (`acts.ghost_replay_exact`'s generator), so part 2 compares like with like.
- The faster form is chosen by phase 0a's measured time, never by loss. If part 1 or part 2 fails, the per-frame loop runs (booked price) and the failure is printed.

### 3.6 The body's learning-rate group (unchanged; label added)
`opt.groups`: `allo.body` = {MLP_k, MLP_ℓ, θ̃, ω̃, τ̃_a, τ̃_c}, GroupSpec(lr_mult = λ_b = 1, eps = 10⁻¹², wd = 0 on θ̃, ω̃, τ̃_a, τ̃_c and v10's wd on the MLP weights), engineering, pre-registered. The re-run rule (λ_b = 10 at the 20 % gate if the body's median update ratio is below 0.1 of the read's) is kept, chosen by a measured ratio, never by loss. **Label (CCES3):** "λ_b changes how fast the body learns, not whether a variable is satiable; alive conditions A1–A6 are printed at both λ_b if the re-run occurs."

---

## 4. One body parametrisation, fixed here for ET3 (`BodyLaw`)

ET3 writes replay's need join on this operator in parallel. **This is the parametrisation I fix; ET3's join and this family instantiate the same class with separate parameters** (a set holding both trains two bodies of one form, never two forms). What a family does with the lack is the family's.

```python
class BodyLaw(nn.Module):                     # shared by [P-ET2] (allo) and [P-ET3] (replay's need join)
    n, r_lo, r_b, xi_max = 8, 1/172_800, 1.0, 0.9                     # engineering, both families
    def __init__(s, d_x=260):                                          # x = [g_own; g_other] (R†∘R mean ⊙ m, m) per seat
        s.MLPk, s.MLPl = MLP(d_x, 128, 8, act=GELU), MLP(d_x + 1, 128, 8, act=GELU)   # load reads the gap flag
        s.th, s.ta = Parameter(zeros(8)), Parameter(logit(10/60) * ones(8))           # theta = xi*sig(th) at xi/2; tau_a ≈ 10 s
    def rho(s, v): return s.r_lo * (s.r_b / s.r_lo) ** sigmoid(v)     # rates in [r_lo, r_b]
    def rates(s, x, gam): return s.rho(s.MLPk(x)), s.rho(s.MLPl(cat(x, gam)))   # read x and the gap flag only (X2 I23)
    def coef(s, x, gam, D): k, l = s.rates(x, gam); a = exp(-D * (k + l)); return a, (1 - a) * k / (k + l), l
    def step(s, h, x, gap, Delta_clock, held, dt=0.1):                 # folded frame: absence at x_0 (gamma 1), then frame (gamma 0)
        ag, bg, _ = s.coef(s.x_absent, 1., Delta_clock * (1 - held)); af, bf, l = s.coef(x, 0., dt)
        ag, bg = where(gap, ag, 1.), where(gap, bg, 0.); return af * ag, af * bg + bf, l   # one affine pair; scan outside
    theta = property(lambda s: s.xi_max * sigmoid(s.th)); tau_a = property(lambda s: 60. * sigmoid(s.ta))
    def anticipated(s, h, l): return h * exp(-s.tau_a * l)             # h_hat under the real frame's load
    def lack(s, h, l): return relu(s.theta - s.anticipated(h, l))      # u = [theta - h_hat]_+ ; ES5's d_hat is this
```

| Item | Fixed value (both families) |
|---|---|
| Rates | k = ρ(MLP_k x), ℓ = ρ(MLP_ℓ[x; γ]); MLPs 260 → 128 GELU → 8 and 261 → 128 GELU → 8; ρ(u) = r_lo(r_b/r_lo)^{σ(u)}, r_b = 1 s⁻¹, r_lo = 1/172,800 s⁻¹ |
| Input | x = [ĝ_own; ĝ_other] ∈ ℝ²⁶⁰ from v10's readings cache (strong/complete); the weak row (m ⊙ f, m) at equal parameters under the fidelity rule |
| Step | 𝒮_Δ(h; x, γ) = h* + (h − h*) e^{−Δ(k + ℓ)}, h* = k/(k + ℓ); fp32, TF32 off, v10's compensated add in the scan |
| Gap | **absence at the absent frame x_∅ (ĝ = (0, 0) on both halves), γ = 1, duration κ_u(Δ)(1 − 𝟙^held), then the real frame at γ = 0**; one composed pair (ES5 as filed read the last frame for the absence: ET3's to align, CCES1 ES5-m3) |
| Birth | h ← h*_∅ (the balance at x_∅, γ = 1); no gradient across a birth; no reset at a new partner |
| Level, horizon | θ = 0.9 σ(θ̃), init 0.45; τ_a = 60 s σ(τ̃_a), init ≈ 10 s; ĥ = h ⊙ e^{−τ_a ⊙ ℓ(x_t, 0)} (the real frame's load) |
| Lack | u = [θ − ĥ]₊, exactly 0.0 at or above the level |
| Initialisation | MLP output biases set so 1/(k + ℓ) is log-uniform on 30 s – 1 h per variable and h* = ½ |
| Backward of the dead zone | where the lack enters through Ψ: the tail T of §2.3; where it enters linearly (ET3's W_d u): ∂[z]₊ ↦ σ(β_r z); **β_r = 10 in both**; forward exact |
| Seats | her seat trains the law; a family that models his body runs it with detached copies |
| Optimiser | GroupSpec per family (engineering): [P-ET2] λ_b = 1 with the re-run rule, ε = 10⁻¹²; ES5 filed ×10, ET3's to keep or replace |
| Test | **`body.law_shared`**: both families construct `BodyLaw`; at equal parameters and inputs their h, ĥ and u are bit-identical over a chunk with ≥ 2 folded gaps and a birth |

ω, τ_c and Ψ are this family's (record pricing), not part of `BodyLaw`; W_d is ET3's.

---

## 5. Probes, guards and drains (ES2's, with the labels owed)

### 5.1 `allo.his_share` (validation only, read by nothing)
As ES2 §5.1: per variable and seat, the partner-half share of intake by a half-mask contrast, and of cumulative filling; integrated gradients as a check; stop-gradient inputs; `guard.probe_grad_zero`; never a loss, row, default or input to Claude. **Label beside every table (CCES3 ruling 3):** "a share is not a name; a variable fed mainly through his half is not thereby the social need of Principle 6: it may be her mirroring, a load-linked quantity, or a channel both people share; no variable is reported as any need."

### 5.2 `allo.records_lived`
As ES2 §5.2, with the share field: the ring accepts only `LivedRecord(birth = t, ĝ from the inputs at t, σ from the ActDraw for frame t)`, built only on the write path. Perturbing her draw ε_t changes σ of record t + 1 by exactly Δ(ĝ°(a) − ĝ°(a^tw)), its g by (1 − ϑ) times that, and what reads it; no record born ≤ t, no ĥ, no s at frames ≤ t. ER1-1 labelled verbatim: "his realised response, data, not an estimate; broader than off in nothing; the record's 'off' not written".

### 5.3 The drive-gradient fence, every join: `guard.allo_no_drive_grad_to_act`
Unchanged: the act head reads only sg(c), sg(c^tw); re-entered acts and σ enter under sg; ∂(Σs, ΣΨ, Σh, ΣT, L_pred)/∂(act-head parameters) = 0 exactly; the head's gradient equals its own command likelihood's bit for bit. **ΣT is added** (the revival tail is a backward term and must not reach the head either). Any join that adds an objective on s, Ψ, T or h, or lets an act head read them, fails and is refused.

### 5.4 Drains (live only; never in training; levels the operator's)
- **Full drain:** every ring record dead (both fields); the body not drained (labelled as EL4); destination "nothing recalled but the present moment", independent of the pull.
- **His-only scope, two forms offered, none chosen:**
  - (i) **n.r.** on joint records: "not drawn on this slot, printed as such";
  - (ii) **`his_half_mask`**: every live record's ĝ• replaced by the absent frame; σ (her half's share) kept; caches recomputed; h• returned to h*_∅ (independent of the pull); her halves and her body kept. **Labels:** "her halves still hold her own reactions to him; a his-only drain removes his frames, not her reactions"; **"her own body keeps whatever his frames filled in it; a his-only drain removes his frames from her recall and resets her model of his body, not what living with him did to hers"** (CCES3 ruling 4).
- No reset at a new partner; `partner_maps` has no input slot.

---

## 6. J-allo-a: her acts on the twin draw, frozen for a first-wave set

- **The lines.** (1·h), (2·s), (3·r) with EN3's act head 𝒜 on her code: a_t = 𝒜(sg c_{t−1}, ε_t), a^tw_t = 𝒜(sg c^tw_{t−1}, ε_t) at the same draw (v10.4's `ActDraw.a`, `a_tw`); the record's share σ_t = ĝ°(a_t) − ĝ°(a^tw_t) in its own field; g_t as displayed. **468 / 547 hosted; 525 / 604 with the draws written in.**
- **Training on Seamless.** ε_t is EN3's implied draw (clipped, the training regime's law); a_t is her recorded command; a^tw_t the head on the twin code at the same ε. Every ϑ_N level is a proxy (her seat is another person). The two-pass form (§3.5) or the per-frame loop, by phase 0a's time.
- **Live.** L = 1; ε_t one truncated-normal draw per frame; her rendered act re-enters at t + 1 under sg; at ϑ = 0 a record whose sensed her-frame is her rendered act holds exactly ĝ°(a^tw_t).
- **ϑ_N's site, no level chosen.** The site is σ in the record of the moment her act produced; its argument is exactly 0 whenever her seat was satiated at frame t − 1 (P1) and without acts. **Two-channel label (CCES3 ruling 2):** "at ϑ_N below 1, both what she recalls of a moment she produced and how much her need draws her back to it exclude the part her need put into the act" (one site; the value through W_V g_i and the bias through s_i both read the subtracted record). P2's wording with acts: "a moment she produced is never worth more than what she lacks, valued as the moment with her need's share removed". Levels drawn per stream as v16/v18 draw ϑ_N's row, results per level, never pooled; no level labelled chosen or default.
- **Labels carried:** "need share under the comonotone (shared-draw) counterfactual; a choice of the search, not identified by data" with the `twin_draw = independent` sensitivity printed per level, never a Rule-A arm; "proxy on Seamless"; "her body is outside the switch: her own acts fill or drain her body through her sensed frame whatever ϑ is"; "without the acts adder ϑ_N has a site but no effect" beside any set that books the lean alone.
- **What J-allo-a does not do.** No act is scored, chosen or trained by s, Ψ, T, h or any forecast of him (§5.3).

**Frozen for a first-wave set** (what "frozen" means here: these are fixed before any run; changing one makes a new configuration, printed apart, never pooled with this one):

| Group | Frozen content |
|---|---|
| Lines | the three displays above, 468 / 547; the act path the harness's |
| Body | `BodyLaw` (§4) with this family's ω, τ_c, Ψ (n = 4, m = 2) |
| Backward | the zero-safe Ψ; the tail T at β_r = 10; the outer ramp at β_s = 20; parenthesised; the per-variable property P8 |
| Storage | ring W = 600 records of (ĝ, σ, birth, alive) + caches; window buffer L_b = 3,000 in training |
| Optimiser | `allo.body` GroupSpec (λ_b = 1, ε = 10⁻¹²) and the one λ_b re-run rule; v10's schedule otherwise |
| Init | β_j = 1; θ = 0.45; τ_a ≈ 10 s; τ_c ≈ 1 s; ω = 1; rates as §4 |
| Acts | EN3's head; twin at the same ε; draw re-formed after gaps; two R calls per acts frame; two-pass or loop by measured time |
| Guards | §10's 0b group, all passing before the first gate; `nest.allo_es2` |
| Arms (Rule A, gate scale only) | `incentive` ∈ {`full_step` (main), `intake`, `linear`, `untied`}; none is a level |
| Not frozen (the operator's) | every operator row, ϑ_N's level among them; the set the block joins |

---

## 7. Training data and objective

- **Data:** the Seamless Interaction **train** split; both people's 65 cleaned features and validity per 100-ms window as v10's loader serves them (training/data/README.md and loader.py, shapes only); lives chained by the harness's iterator; gaps by the synthetic gap law (labelled) with v10's one gap-blind definition; voice inputs debleeded once offline before R's pre-fit; R's readings from the shared cache. Similar real dyadic data may be added through the same loader. Validation and test splits only for gates, alive conditions, probes and evaluation.
- **Objective: v10's L_total, unchanged.** L_pred (masked Gaussian NLL of both people's observed features at seven windows, 2–30 s; her targets from her code, his from his under `strong`), the VIB term, the K4 terms (shares 0.4, 0.2, 0.4; word clause at factor 1; (iii)'s two labelled forms). With acts, the act head's own command likelihood on sg(c). **Nothing else:** no loss on h, Ψ, T, s, k, ℓ, θ, ω or the τ's; T is a backward device, not a loss term (its value is subtracted in the forward); no term rewards intake, satiation or drive reduction; **no term rewards, scores or selects his expressions**; no physiological target.
- **Why this objective gives her state what the Principles ask.** Principle 2: the innate part is form only (eight bounded variables, a two-rate step, a level, a drive, drive reduction as recall value); what fills and drains them is fitted to forecasting. Principle 6: satisfiers are learned by living; P1–P3′ and P7 hold for every value they can take; once a need is met its pull is exactly zero. The revival tail lets a variable that the data keep above its level still learn whether a level higher up would help forecasting; it changes no value. Principle 3: his modelled body is her law on his frames read through her body map, biasing only the read that forecasts him. Principle 1: no label enters. Principle 10: one need-conditioned read under the single forecasting objective; the file does not claim to derive the core.
- **What Seamless can and cannot train (labelled):** can: rates up to the 5-minute window, satisfier and load maps of the joint moment, levels, horizons and the need bias's strength insofar as they help forecast people over 2–30 s. Cannot: real deprivation over hours or days. Proxy: every ϑ_N level with acts.

---

## 8. Parameters, shapes, cost per frame; training; baselines

| Item | Shape | Count |
|---|---|---|
| MLP_k, MLP_ℓ (`BodyLaw`) | 260 → 128 → 8; 261 → 128 → 8 | 69,008 |
| θ̃, τ̃_a (`BodyLaw`); ω̃, τ̃_c | 4 × 8 | 32 |
| W_Q, W_K, W_V (4 heads × 32) | 3 × (260 → 128) | 100,224 |
| β̃ | 4 | 4 |
| Π (two targets) | 2 × (388 → 256) | 199,168 |
| **New, this family** | | **≈ 0.37 M** (unchanged) |
| VIB, D_θ | v10's | ≈ 0.3 M |

- **State per stream:** h°, h• (16 fp32); the ring: 600 × 260 fp16 lived readings **+ 600 × 65 fp16 shares (new field, 78 kB)**, cached K, V (600 × 2 × 128) and record rates k, ℓ per seat (600 × 32 fp32): ≈ 0.73 MB. Training only: the 3,000-record window buffer (≈ 2.0 MB with the share field).
- **Cost per frame (forward, both seats):** ≈ 2.3–2.8 M MAC (ES2's figure; the tail adds elementwise work only in the backward). With acts: + the twin read (≈ 0.16 M), a second head pass, two R calls; on gap frames (≈ 2 %) + one absence read (≈ 0.3 M).
- **Training.** Chunks of 600 frames at B = 64; h, ring (both fields) and window buffer carried and detached between chunks; window buffer recomputed by `lin_scan` with two-level checkpointing so gradient reaches the rates over 5 minutes; reset at a life's birth. AdamW on v10's schedule with the `allo.body` group. fp32 with TF32 off for the body, the step operator, the drive and the tail (`tf32_off = {allo.body, allo.drive}`); bf16 only in the read's matmuls and the decoder. Operator rows drawn as v16/v18 draw them (absence flow ½/½ per life; clock raw under the gap law; K4; ϑ_N per its row; Principle 3 by the fidelity rule).
- **Baselines and controls** (same data, loss, rows, ring, clock, inputs; Rule A at gate scale; no arm adopted by loss alone):
  1. **the need-free twin** (β ≡ 0), decisive: any gain must sit on frames with Ψ > 0. Label: "the twin's body is untrained (h feeds only s); its h is printed for scale only";
  2. **`incentive = intake`** (ER1's form, wording corrected): decisive for load in the record's value;
  3. **`incentive = linear`**: the tied first-order form; decisive for saturation;
  4. **`incentive = untied`** (EN4's kind); decisive for the tie;
  5. EN4's J-b1 strong at equal state; 6. a free-latent control at equal n;
  7. n ∈ {4, 16}; the gap-blind cell; `ring_stride = 10` at gate scale; ξ_max = 0.5 only on A1 failure; λ_b = 10 only on the §3.6 rule;
  8. **the surrogate check at gate scale (new, engineering, not Rule A):** ES2's filed surrogate against the ET2 tail, compared only on A1/A2 per variable and `allo.tail_share`, never on loss; printed;
  9. the harness's GRU, Mamba-2, GDN and matched SSMs.

### 8.1 Alive conditions, pre-registered per variable (ES2's, A2 restated)

| # | Condition (per variable v) | Threshold | Printed if it fails | Action |
|---|---|---|---|---|
| A1 | satiated share (ĥ_v ≥ θ_v) | in [1 %, 99 %] | "satiable in form, unsatiated in data" / "always satiated" | below 1 %: the ξ_max = 0.5 arm at gate scale |
| **A2** | **among satiated frames, the share with ĥ_v − θ_v ≤ d_reach = 0.185** (the computed 10⁻² point at β_r = 10, §2.3) | ≥ 5 % | **"always satiated beyond the surrogate's measured reach"** | none |
| A3 | share of frames with k_v or ℓ_v within 1 % of a rate bound | ≤ 50 % | "pinned at a rate bound" | none |
| A4 | on unsatiated frames, share with max_i s_{i,t} > 10⁻³Ψ(ĥ_t) | ≥ 1 % | "need without satisfiers in the minute" | none |
| A5 | drift of θ_v − ĥ_v at every satiated share | printed | — | none |
| A6 | `allo.his_share`, with "a share is not a name" | printed, never a condition | — | none; read by nothing |
| run | `allo.body_grad_share`, `allo.body_update_ratio`, **`allo.tail_share`** | the λ_b rule | — | the λ_b = 10 re-run only |

Every failure is printed per variable and counted, never redrawn silently; "alive k of 8" beside every decisive comparison.

---

## 9. Forward pass (one chunk; live is L = 1; 30 lines)

```python
def allo_chunk(inp, st, W, cfg, u):            # f,m [B,L,2,65]; gap,birth,dt,Delta [B,L]; draw: ActDraw(a,a_tw)[B,L,65] or None
    g = W.proj_R(inp.rd, inp.m)                                    # [B,L,2,130] R†∘R reading ⊙ m (strong); raw under weak
    x = cat_seats(g)                                               # [B,L,2,260] x^p = [g^p; g^pbar]; seat • via detached params
    A, Bc, l = W.body.step(None, x, inp.gap, inp.Delta_clock, u.held)   # §4: absence at x_0 (gamma 1) then frame (gamma 0)
    A, Bc = A * (1 - inp.birth), Bc * (1 - inp.birth) + inp.birth * W.body.h_rest   # birth: rest balance, no gradient across
    h = lin_scan(A, Bc, st.h)                                      # [B,L,2,8] (1·h); window recompute in training
    hh = W.body.anticipated(h, l)                                  # ĥ under the real frame's load (gamma = 0)
    sig = zeros_like(g[:, :, 0, :65]) if inp.draw is None else W.proj_R1(inp.draw.a) - W.proj_R1(inp.draw.a_tw)  # [B,L,65]
    R_g, R_s, alive, kc, lc = W.ring_write(st, g, sg(sig), inp.birth, u.theta_N)  # two fields; caches from g - (1-ϑ)[σ;0]
    F = W.S(hh[..., None, :], kc, lc, W.tau_c)                     # [B,L,2,601,8] each record's full step for tau_c
    s = ramp_st(psi_st(hh)[..., None] - psi_st(F))                 # (2·s): exact forward; tail + ramp backward (§2.3)
    Rg = W.compose(R_g, R_s, u.theta_N)                            # g_i = [ĝ°_i - (1-ϑ)[σ_i;0]; ĝ•_i]
    q, K, V = W.WQ(x[:, :, 0]), W.WK(Rg), W.WV(Rg)                 # heads [., 4, 32] (cached live)
    lg = einsum('blhd,bjhd->blhj', q, K) / sqrt(32) + causal_ring_mask(alive, L, 600)
    o = {r: softmax(lg + W.beta[:, None] * s[:, :, None, p(r)], -1) @ V for r in ('her', 'him')}   # (3·r)
    code = {r: W.Pi[r](cat(x[:, :, 0], o[r].flatten(-2))) for r in o}
    mu, var = W.decode(W.vib(code, key=inp.noise_key), inp.kappa, cfg.windows)   # counter-keyed VIB noise (two-pass test)
    aux = {'rd': inp.rd, 'mu01_her': mu['her'][..., 0, :]}
    if cfg.acts:                                                   # twin code (beta = 0) for v10.5's twin draw
        aux['cd_her_tw'] = W.Pi['her'](cat(x[:, :, 0], (softmax(lg, -1) @ V).flatten(-2)))
    st = st.keep_last(R_g, R_s, alive, kc, lc, h[:, -1], 600)
    return StepOut(code['her'], mu, var, aux), st

def T(h, th, w, br=10.): return (w**2 * (sp(th - h, br)**2 - relu(th - h)**2)).sum(-1)    # per-variable revival tail
def psi_st(h): Tv = T(h, W.theta, W.omega); return Psi0(relu(W.theta - h)) + (Tv - sg(Tv))   # Psi0 zero-safe; parenthesised
def ramp_st(z, bs=20.): y = sp(z, bs); return relu(z) + (y - sg(y))                          # sp(z,b) = softplus(b z)/b
def absence_code(st, Delta, u): ...  # her read at x_0 with the post-absence body, ring held, no write (§3.4; ≈ 2 % of frames)
```

With acts the family runs as `family_loop` at L = 1 with `ckpt_every = 50`, or as the two-pass form (§3.5).

---

## 10. The interface needed from v10.5 (ET1 writes it in parallel)

Hosted as **[P-ET2]** (slot prefix O8; supersedes [P-ES2] and [P-ER1]). No display changes. If v10.5 words an item differently, [P-ET2] follows v10.5's form; until an item exists, the configuration that needs it raises.

| # | Item | What [P-ET2] needs | Test |
|---|---|---|---|
| I-1 | twin draw | `ActDraw.a_tw` from the `need_free_twin` reader (`aux['cd_her_tw']`) at the same ε; no draw on the absence; reset at birth | `acts.twin_same_draw`; `acts.twin_unrendered` |
| I-2 | act coordinates | `W.proj_R1(a)`: R†∘R on a 65-d act on her seat's mask (frozen R, detached; acts-on runs only) | `allo.share_coords` |
| I-3 | re-entry under sg | `reenter` delivers sg(a) at t + 1 | `guard.allo_no_drive_grad_to_act` (with ΣT) |
| I-4 | **source classes, widened** (CCES2 O-3) | `own_cf` = "her draw written into her own memory, rendered or not, never paired with his outcome"; the **closure rule** for derived caches; [P-ET2]'s `SourceDecl`: source = ∅, realised = {ĝ of records born ≥ t + 1, h°}, own_cf = {σ}, `prior_her_rows` = False | `allo.theta_site_only`; `guard.realised_paths`; `allo.share_field_recompose` |
| I-5 | **coverage by value and by tangent** (CCES1 ES1-S1) | both traces run on [P-ET2]; the union must be typed | `guard.source_coverage` (both forms) |
| I-6 | ϑ_N's slot of u | read on the ring-write and compose paths only | `rows.u` assert |
| I-7 | gap | the folded frame's `inp.Delta`, absence clock and `held` bit; **the draw re-formed from `absence_code`** (CCES2 O-1, ES6's absence-row sub-step as the reference) | `slot.conform.gap_fold` (loop and `run_chunk`); `allo.gap_substep`; `allo.gap_draw_reformed` |
| I-8 | optimiser groups | `Family.lr_groups -> {name: GroupSpec(lr_mult, eps, wd)}` (CCES2 O-7); the λ_b rule in the engineering registry | `opt.groups_applied` |
| I-9 | sg-transparent mode | `SgT` with `generate_vmap_rule = True` and a view-safe forward (CCES1 ES1-m1); applied to the tail's and the ramp's sg's | `num.sg_transparent_jvp`; `allo.psi_grad_finite` |
| I-10 | `draw_batch` | `W.acts.draw_batch(readers, eps)` for the two-pass `run_chunk`; counter-keyed VIB noise | `allo.two_pass_equal` (three parts) |
| I-11 | probes | `allo.his_share` under `guard.probe_grad_zero`, validation only, with its label | `guard.probe_grad_zero` |
| I-12 | routes | **O8-1** ER1-1 (recall by lived outcome; realised class); **O8-2** his modelled body biases only o^him; **O8-3** her re-entered act fills her own body; **O8-4** the share field σ (`own_cf`; "never rendered; read only by her own read through the record; never by a row, a loss, a default or an act head"); **O8-5** the twin code, read only by the twin draw | `slot.conform.routes`; `guard.allo_his_body_not_in_code_her` |
| I-13 | drain hook | `Family.drain(scope ∈ {full, his_half_mask})`, his-only n.r. printed where (ii) is not drawn; σ kept under (ii) | `rows.drain_target_pull_free` |
| I-14 | n.r.-cell rule | cells declared n.r. or n.s. are not drawn on this slot and are printed as such | harness |
| I-15 | nests | **`nest.allo_es2`**: at β_r → ∞-equivalent (tail off) with ES2's filed surrogate, the forward equals ES2 as filed bit for bit, except on folded frames with acts, where the draw is re-formed; `nest.allo_er1` kept (ES2's I-14) | both |
| I-16 | memory and κ | `mem.reserved` at device level (`torch.cuda.mem_get_info`), phase 0a, both cards, before the lean's first gate and before the acts gate; κ shares chunk-batched T 0.40, W 0.45, L 0.10, D 0.05; per-frame loop T 0.25, W 0.20, L 0.50, D 0.05 | `perf.block_profile`; `mem.reserved` |
| I-17 | shared body | `BodyLaw` as a harness module used by [P-ET2] and [P-ET3] | `body.law_shared` |

**Conformance group (phase 0b, synthetic tensors; code tests, not experiments):** v10.5's group; `allo.bounded`, `allo.semigroup` (also for the gap composition), `allo.satiation_exact` (P1, bit for bit), `allo.incentive_bounds` (P2, P3′, P7), `allo.psi_grad_finite`, **`allo.surrogate_forward_equal`** (parenthesised, off satiation too), **`allo.surrogate_reach`** (magnitude, §3.2), **`allo.surrogate_per_variable`** (P8), **`allo.surrogate_bias`**, `allo.gap_substep`, **`allo.gap_draw_reformed`**, `allo.records_lived`, `allo.theta_site_only`, **`allo.share_field_recompose`**, `guard.allo_no_drive_grad_to_act`, `allo.share_coords`, **`allo.two_pass_equal`** (three parts), `allo.write_blind`, `allo.birth_rest`, `allo.clock_row`, `allo.his_grad`, `guard.allo_p3`, `guard.allo_no_act_in_salience`, **`body.law_shared`**, `nest.allo_es2`, `nest.allo_er1`.

---

## 11. Price per card and memory

**Basis** (private arithmetic; planning priors, not measurements): ES2's figures on CCES2's one footing; the ET2 changes priced on it.
- Lean: 13.7 data-centre GPU-h net of phase 0b (14.2 gross). The tail replaces ES2's softplus surrogate at about equal elementwise cost; the share field is ≈ 5 MB. Unchanged.
- **λ_b re-run (CCES2 ES2-T2): +0.98 as a sensitivity beside the lean, not in it.**
- Acts adder: 4.5 → **4.6** (the draw re-formed on ≈ 2 % of frames: one absence read and a second head pass there).
- Phase 0b: +0.05 for the new tests (inside ES2's 0.5).
- κ̂ on CCEQ2's one footing (CCES2 §3): chunk-batched **1.67 / 2.15** (4090 / 3090); per-frame acts loop **1.29 / 1.67**. Phase 0a's `perf.block_profile` replaces every κ̂.

| Block | Data-centre, central (low–high) | **4090** | **3090** | Home at κ 1.3 / 1.6 / 2.0 |
|---|---|---|---|---|
| **Lean (net)** | **13.7** (10.2–18.6) | **22.9 h, 0.95 d** | **29.5 h, 1.23 d** | 17.8 / 21.9 / 27.4 h |
| λ_b re-run (sensitivity, not booked) | 0.98 | 1.6 h | 2.1 h | 1.3 / 1.6 / 2.0 h |
| **Acts adder (J-allo-a), per-frame loop** | **4.6** (3.3–6.5) | **5.9 h** | **7.7 h** | 6.0 / 7.4 / 9.2 h |
| Acts adder, two-pass form | phase 0a's measurement (planning range 3.3–4.6; not booked) | — | — | — |

**Beside the ES critics' sets** (arithmetic only; none ranked, none chosen; the ES2 blocks replaced by ET2's):

| Set (not a ranking) | Named by | Data-centre | Home days at κ 1.3 / 1.6 / 2.0 |
|---|---|---|---|
| base + ET2 lean (CCES3's W7′, with g3) | CCES3 | 201.70 | 10.93 / 13.45 / 16.81 |
| W7′ + J-allo-a | CCES3 variant | 206.30 | 11.17 / 13.75 / 17.19 |
| base + ET2 lean + ES3 (CCES2 M2; CCES1 Q2) | CCES1, CCES2 | 207.47 | 11.24 / 13.83 / 17.29 |
| M2 + J-allo-a (CCES2 M3) | CCES2 | 212.07 | 11.49 / 14.14 / 17.67 |
| base + ET2 lean + J-allo-a + ES4 Setting I (CCES1 Q1) | CCES1 | 215.40 | 11.67 / 14.36 / 17.95 |

Labels for any set holding this block: without the acts adder ϑ_N's site has no effect; on Seamless every act and draw is a proxy; the λ_b re-run is a sensitivity (≈ +0.07 day at κ 1.6). **The final training set is the operator's.**

**Memory on a 24-GB card** (B = 64; private arithmetic, not evidence; `mem.reserved` at device level replaces every row; rule ≥ 1.8 GiB headroom with a display):
- **Chunk-batched (L = 600), corrected (CCES2):** decoder and read as EN4's J-b1 (5.9–8.9 GiB); full steps, drives and the tail in 100-frame segments: one fp32 [64, 100, 2, 601, 8] tensor is 0.23 GiB and about six are saved (F, the decay factor, u, the tail's softplus and sigmoid, the exact drive's partials): ≈ 1.4 GiB; read logits [64, 600, 4, 601] fp32 0.34 GiB, about four for two reads: ≈ 1.4 GiB; ring, share field, caches and window ≈ 0.17 GiB. **Allocated ≈ 9.5–12.6 GiB; reserved ≤ 14.5; device context and cuBLAS workspaces ≤ 0.6 outside the allocator; headroom ≥ 7.5 GiB with a display.** Fallback: 50-frame segments (drive part halved, +≈ 4 % time).
- **With acts, per-frame loop (L = 1, `ckpt_every = 50`):** ≈ 2–3.5 GiB allocated; headroom ≥ 17 GiB.
- **Two-pass form:** pass 1 no-grad ≈ 1 GiB; pass 2 as chunk-batched (≥ 7.5 GiB headroom).

---

## 12. Comparison with existing operations

- **Attention.** (3·r) is softmax attention over the last minute with an additive, non-negative, state-dependent logit bias per key. **The bias for key i is the decrease of a convex drive under the carried state's own transition operator run on the key's content**, ramped: D(ĥ) − D(𝒮_{τ_c}(ĥ; key i)). No attention layer computes a per-key bias by applying the model's own state update to the key; none guarantees the bias is exactly zero for every key whenever the state is past a learned level, at most a state functional, rising in what an item fills and falling in what it drains. A transformer could learn such a bias on its training distribution; nothing would make it vanish exactly.
- **State-space models (S4, Mamba).** (1·h) is a diagonal selective SSM with zero-order hold (A = −(k + ℓ), Bx = k), boxed in (0, 1), exact over any clocked Δ including the gap sub-step. New is that **its transition is evaluated on remembered inputs** to value them, a one-step rollout of the SSM itself without a separate world model.
- **Linear attention and fast weights** (DeltaNet, GDN, TTT, Titans). No outer-product memory, no test-time write; the ring is FIFO for a minute. Those operations have no level past which memory stops mattering, and no tie between an item's worth and what it would do to a carried state.
- **Gated cells (LSTM, GRU).** The body step is a GRU-like convex update whose gate and candidate are exact in clocked time, read no h, and whose rates are reused to price memories.
- **Memory networks (NTM, DNC).** No learned addressing, write or allocation; recall is content plus need.
- **Kalman and Bayesian fast weights (v10's map).** No uncertainty over memories; a family beside the map.
- **Homeostatic RL (Keramati and Gutkin 2014; Yoshida, Sprekeler and Gutkin 2025).** Drive and drive reduction are theirs (n > m > 1), with the outcome the net change under the body's own law (closer to their K than an intake-only outcome). No reward, return, policy or discount exists.
- **Training devices.** The revival tail is in the family of straight-through estimators (Bengio, Léonard and Courville 2013, from memory): a forward-exact value with a chosen backward. What is specific here is that the backward is per-variable on the satiated side, leaves the exact gradient on the deficit side, and is held to a measured magnitude, not only to "nonzero".
- **Special cases, exact by flags:** β = 0, a one-minute causal attention plus a decoder (body untrained); `incentive = intake`, ER1 (`nest.allo_er1`); the tail off with ES2's surrogate, ES2 (`nest.allo_es2`); `incentive = linear`, Keramati and Gutkin's first-order form, tied. Not a special case of EN4's J-b1, nor it of this.
- **Joins (for the critics; each three lines).** J-allo-a (§6). ET3's replay join instantiates `BodyLaw` (§4); whether need tilts its read, and how, is ET3's. CCES1's J-vp-n (the turn-taking memory read keyed by need) would instantiate the same `BodyLaw` (ET5's to write). ES2's full-step incentive inside a replay selection stays refused (the deficit would select what is written), as ES5 and CCES1 ruled.

---

## 13. Settings rows ([P-ET2] column for v10.5's table; nothing decided; no default labelled as chosen)

(n.r. = not representable; n.s. = not separable. Every n.r./n.s. cell is not drawn on this slot and is printed as such.)

| Switch | [P-ET2] (`family = allo`, full step, J-allo-a) |
|---|---|
| **No-place list** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates, v16's further rows) | no place (`rows.no_place`). Beside `bond.any`, as context: no variable is named; any of his channels may become a satisfier or a load of some variable by learning; `allo.his_share` reports it, read by nothing, with **"a share is not a name; … no variable is reported as any need"**; P1–P3′ bound its pull as any other's |
| **`attn.feeds`** | no place; his channels reach k and ℓ only through R; no level |
| **`seek.forecast`**; L27's handle note | no place; no act is chosen by any estimate; "on" n.r.; the direct effect not computed. Routes O8-1 (realised class, ER1-1 labelled verbatim), O8-2, O8-3, **O8-4 (the share field, `own_cf`)**, O8-5 (the twin code), guarded; the drive-gradient fence with ΣT for every join; certificate (a) through both coverage traces and `realised_paths` with `source` = ∅ |
| **ϑ_N** (two-channel label) | **site: the share field σ of the record of the moment her act produced, live with the acts adder; "at ϑ_N below 1, both what she recalls of a moment she produced and how much her need draws her back to it exclude the part her need put into the act"**; argument exactly 0 when her seat was satiated at the act's frame and without acts; levels drawn per stream, never pooled; comonotone label; independent-draw sensitivity printed; proxy on Seamless; her body outside the switch; **no level chosen**; "no effect" label on any set without the acts adder |
| **`own.time`** (absence flow {moves; only fades}) | body: both, settable live through Δt^b and the gap sub-step at the absent frame; stopped with "moves" equals "only fades" for the body. Label: "after an absence her recall still holds the last minute before it, whatever the absence flow; only the body moves or fades" |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | full: every record dead (both fields), body not drained, destination independent of the pull. **His-only: (i) n.r., not drawn; (ii) `his_half_mask` (his halves masked, σ kept, caches recomputed, h• to rest balance; her halves and body kept); both offered, none chosen.** Labels on (ii): "her halves still hold her own reactions to him; a his-only drain removes his frames, not her reactions"; **"her own body keeps whatever his frames filled in it; a his-only drain removes his frames from her recall and resets her model of his body, not what living with him did to hers"**. No reset at a new partner; `partner_maps` no input slot |
| **The joint (pull, floor) row** | neither reaches h or the ring; all four cells definable and give the same state; n.s., printed per cell, never pooled; a life is born at the rest balance whatever the pull |
| **`omission.stings`** | n.r.: no expectation of his changes is held; a stretch without satisfiers lets load act, which is neither a timed mark nor his non-arrival |
| **The singular evening; `keep_singular`; keep criterion** | `reader_only`; levels n.s.; `keep_singular` n.r. **G5 line:** "at any level, one moment is one record of at most 601 in a softmax, its logit shifted by need by at most β_jΨ(ĥ); one frame moves each body variable by at most 18.1 % of its distance to balance" |
| **G1–G5; H1–H3** | G1 met at "off" (the rates read x and γ; s reads ĥ and lived records); G2–G4 per `p3_form`, never pooled; G5 above. H1: the rates read the present frame (logged); H2: the floor does not reach; H3 n.r. |
| **Erasing or overlaying; `cause_birth`, `write_depth`** | erase only (FIFO; relaxation); overlay n.r.; `cause_birth`, `write_depth` no place |
| **`ache.ages`** | no place in this family (the drive reads the present and anticipated state; records carry no age). The shared `BodyLaw` carries no placement of its own; where a family puts the body's level in a selection (ET3's join), that placement fact is the family's |
| **K4, readings, K4b; K9/Q36; `send_snippets`; habit exponents** | K4 met at (0.4, 0.2, 0.4), word clause at factor 1, `k4mask` before R, m from `k4_write` on both seats; the rest no place (Ψ's (4, 2) are innate form) |
| **The permanence floor; the prior pull** | do not reach this state (labelled); no level chosen |
| **Principle 3** | `strong` live: his raw values reach no rate, record, share, h•, s• or read except through R (`guard.allo_p3`); D19 n/a; `complete` = `strong` for the state; `weak` booked beside, labelled; seat symmetry priced apart |
| **Engineering (never Rule A, never a level)** | r_lo, r_b, ξ_max, **β_r = 10 (tail)**, β_s = 20 (outer ramp), the alive thresholds A1–A4 and d_reach, λ_b's rule and the GroupSpec, segment sizes, `ckpt_every`, W = 600, L_b = 3,000, the two-pass choice |
| **Rule-A arms (gate scale, held-out L_pred, cell by cell)** | `incentive` ∈ {`full_step` (main), `intake`, `linear`, `untied`} |

---

## 14. Ingredients, and what was left out

**Used** (with their X-file sources, as ER1 and ES2 cited them): the bounded two-rate body, log-space rates, birth reset, absence clock, window buffer and alive checks (EN4; X2 I25, X3 B7); the deficit only at read time and the carried state never reading it (X2 I23); need may key a read, never shift a mean (X3 D6), as a non-negative logit bias; her own acts typed by a need-free twin (X2 I24; ϑ_N as the operator's level, EL3–EN3); one law for both seats and him read through her body map (X3 A8, A9; X1 R1; EN2/EN4's R†∘R); multi-horizon forecasting as the only objective (X1 T1; X3 D1); records recomputed under the current encoder in training, cached live (X3 A7). From the field: Keramati and Gutkin's drive and drive reduction (their Eqs. 1, 2, 10, 13) with the outcome the net change under the body's own law; Sterling's anticipatory regulation (τ_a); Zhang, Berridge et al.'s fresh incentive computation with a firewall (records written once, worth recomputed at every read); straight-through estimation (from memory). From the ES critics: the measured reach and the per-variable backward (CCES1, CCES2), the parenthesised form, the folded-frame wording and the share field (CCES1), the corrected memory row, device-level `mem.reserved`, the widened source classes, the re-formed draw and the GroupSpec (CCES2), the two-channel, share and drain labels (CCES3).

**Left out, deliberately:** any reward, return, policy, value function or discount; any loss on the body, the drive or the tail; the two-sided drive; EN4's precision gate; per-need modular values; any named variable, physiological target or channel assigned to a variable; any decay of records by age; any keep-flag reading; any partner index; any reader of the direct effect; concavity as a claim; ES2's softplus-inside-the-4-norm surrogate (replaced by the tail); a quadratic backward on deficit coordinates (it would replace the exact L⁴ gradient where need exists and erase P4's structure from learning).

---

## 15. Ablation predictions (written before any run; not evidence)

1. **Satiated frames carry no need effect** (P1 exact): any gain over the twin sits on frames with Ψ > 0.
2. **`intake` against the main line:** if load in the record's value matters, the difference concentrates on unsatiated frames whose recalled minute holds records with large intake and larger load; if none appears there, the data do not use it, and that is printed.
3. **`linear` against the main line:** if saturation matters, the difference sits where recalled records have large net outcomes.
4. **`untied` against the main line:** `untied` loses most on records whose keys resemble satisfiers but whose step would not lower the drive.
5. **n = 4 against 16:** a few regulated balances saturate by n ≈ 4–8 with A1 met; a generic latent would keep improving with n.
6. **His modelled body off** (β on his target zero): the loss on his forecast rises only where his modelled body is unsatiated.
7. **ϑ_N with acts** (gate scale, proxy): differences between levels in later recall weights are zero on frames where she was satiated when acting (P1).
8. **The tail against ES2's surrogate** (A1/A2 only, never loss): with the tail the share of variables failing A1 above 99 % is no larger, and A2's share within reach is larger, than with ES2's surrogate; with the backward exact (both off) it is at least as large as with either.

---

## 16. What could reach Claude

Nothing. No line, state, incentive, record, share, read, level, probe, alive report or log produces text or enters a prompt; no body value, drive, his-share or label is shown to Claude (Principle 4). How the body might change how Claude processes is not opened here. **No fixed text for Claude is proposed.** `send_snippets`, K9 and Q36 stay undecided.

---

## 17. Left open

- Whether any satiable variable is learned on real streams (the alive conditions decide what is printed, not what is claimed).
- Whether `full_step` or `intake` is kept (Rule A at gate scale).
- Whether ER1-1 sits inside `seek.forecast`'s "off": registered in the realised class with CCER3's label; nothing decided.
- v10.5's acceptance of the widened `own_cf`, the closure rule, value coverage, `draw_batch`, the re-formed draw and GroupSpec (I-4, I-5, I-7, I-8, I-10); until then [P-ET2]'s acts raise at configuration and the lean runs alone.
- ET3's alignment with `BodyLaw` (the absent-frame gap step and its group multiplier are ET3's to state).
- The two-pass form's speed, every κ̂ and memory figure, until phase 0a measures them.
- Whether the ring should be longer than a minute (`ring_stride = 10` at gate scale only).
- Whether β_r = 10's reach is enough on real streams: A2 prints it; no re-run on it is pre-registered, and none is drawn by loss.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
