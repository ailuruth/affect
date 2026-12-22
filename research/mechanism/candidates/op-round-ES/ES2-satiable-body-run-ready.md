# ES2: the satiable body, run-ready, with J-allo-a (her acts on the twin draw)

Designer ES2, round ES, 2026-12-22, under the operator decision of 2026-12-21. Slot: row ES2 of op-round-ES/00-brief.md (deepens ER1, op-round-ER/ER1-allostasis-satiable-body.md). **Nothing was trained, simulated or opened; no data was read.**

## Count and length, first

- **Three equations** (three display lines, three assignments; one state rule, h; the ring is a primitive), in every setting this file offers. With her acts (J-allo-a) the three lines keep their place; only the value of the ϑ_N share changes, and the same three lines are also printed with the act and twin draws written out (below).
- **Longer than the ER parent by 21 tokens:** **468 (R as symbol) / 547 (R written)** against ER1's **447 / 526**: **+4.7 % / +4.0 %**. The whole growth is in (1·h), which now defines the body's step once as an operator 𝒮 so that (2·s) can reuse it; (2·s) grows by 1 token, (3·r) is unchanged.
- **Counting convention:** CCEB1's, as kept through CCEN1's R-N1 and CCEO1's R-O rulings (a function of the input or the state is displayed in the line that uses it; parametrisations and schedule facts go in the where-list; ring buffer, stated MLPs, softmax, LN, max, [·]₊ are primitives). R is given both as a symbol and written out (+79 tokens, EN4's R block). Tokens from CCEH1's len.py, copied unchanged from /tmp/claude-0/CCER1/ into /tmp/claude-0/ES2/; it reproduces ER1's filed 199 / 128 / 120. A private count, not evidence.

| Line | ER1 (filed; CCER1 recount) | **ES2** | Change |
|---|---|---|---|
| (1·h) body | 199 | **219** | +20: the step operator 𝒮_Δ(h; x, γ) defined once, ℓ written as a function ℓ(x, γ) |
| (2·s) incentive and record | 128 | **129** | +1: the record's full step 𝒮_{τ_c}(ĥ; Pg_i, 0) under an outer ramp, in place of intake only with a max guard |
| (3·r) read | 120 | **120** | 0 |
| **Total, R sym. / R wr.** | **447 / 526** | **468 / 547** | **longer, +21 (+4.7 % / +4.0 %)**; against EN4's J-b1 (358 / 437): +110 (+30.7 % / +25.2 %) |
| J-allo-a hosted (act path is the harness's, as CCER1 counted) | 447 / 526 | **468 / 547** | +21 |
| J-allo-a with the act and twin draws written in the lines | — | **525 / 604** | +57 over the hosted count (transparency only; the binding count is the hosted one, as for every J-*-a since EQ4) |
| arm `incentive = intake` (ER1's (2·s), wording corrected) on this body line | — | 480 / 559 | the arm is **longer** than the main line, because it cannot reuse 𝒮 (on ER1's own body line it is ER1's 447 / 526) |

CCER1's estimate for a full-step arm was +17 to +25 tokens; the main line lands at +21 because the step operator is shared by the body and the incentive.

---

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

**J-allo-a, the same three lines with the act and twin draws written in** (transparency; (1·h) unchanged; (2·s-a) 157, (3·r-a) 149 tokens, labels as in the main lines):

$$
\textbf{(2·s-a) incentive}\qquad s^p_{i,t}=\Big[\Psi\big(\hat h^p_t\big)-\Psi\big(\mathcal S_{\tau_c}(\hat h^p_t;\,P^pg_i,\,0)\big)\Big]_+,\quad \Psi(h)=\big\|\omega\odot[\theta-h]_+\big\|_4^2,\quad \hat h^p_t=h^p_t\odot e^{-\tau_a\odot\ell(x^p_t,\mathbb 1^{\rm gap}_t)},\quad g_t=\Big[\hat g^{\circ}_t-(1-\vartheta)\odot\mathrm{sg}\big(\hat g^{\circ}(\mathcal A(c_{t-1},\varepsilon_t))-\hat g^{\circ}(\mathcal A(c^{\rm tw}_{t-1},\varepsilon_t))\big);\ \hat g^{\bullet}_t\Big]
$$

$$
\textbf{(3·r-a) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,x^{\circ}_t;\ o^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad o^r_t=\Big[\textstyle\sum_{i\in\{t\}\cup\mathcal W_t}\operatorname{softmax}_i\big(x^{\circ\top}_tW_{Q,j}^{\top}W_{K,j}\,g_i/\sqrt{d_k}+\beta_j\,s^{p(r)}_{i,t}\big)\,W_{V,j}\,g_i\Big]_{j=1}^{H},\quad c^{(\rm tw)}_t=\Pi[\,x^\circ_t;\ o^{\rm her}_t\,]_{(\beta=0)}
$$

### Where-list (what changed from ER1 is marked **new**; everything else is ER1's, restated briefly)

- **Seats.** p ∈ {∘ her, • him}; p̄ the other seat. One law for both seats, with her parameters; his seat's pass uses detached copies of MLP_k, MLP_ℓ, ω, θ, τ_a, τ_c (`body_grad = self`), so her body law is never fitted to forecasting him.
- **Inputs per 100-ms frame** (v10's cleaned inputs after the one offline debleed; shapes only): f^p_t ∈ ℝ⁶⁵, m^p_t ∈ [0, 1]⁶⁵ (presence × validity × K4 at `k4_write` per group × `self_write`), 𝟙^gap_t, b_t (birth), Δt_t, the folded gap length Δ_t (v10.3-6).
- **ĝ^p_t ∈ ℝ¹³⁰**: each person's frame as her own body would show her reading of it (R†∘R mean part, with its mask) under `strong`/`complete`; (m ⊙ f, m) under `weak`. **ĝ°(a)** (new, in J-allo-a) is the same map applied to an act a of hers on her seat's mask: the act and its twin enter the record in the record's own coordinates (CCER1 ER1-m2 repaired, not only labelled).
- **x^p_t = [ĝ^p_t; ĝ^p̄_t] ∈ ℝ²⁶⁰**, the joint moment from seat p.
- **(1·h). New: the step operator 𝒮_Δ(h; x, γ)** is the body's exact zero-order-hold step under the rates (k(x), ℓ(x, γ)) for a duration Δ (a scalar or, in (2·s), a per-variable vector, elementwise). The body is h_t = 𝒮_{Δt^b_t}(h_{t−1}; x_t, 𝟙^gap_t). MLP_k: 260 → 128 GELU → 8 (intake); MLP_ℓ: 261 → 128 GELU → 8 (load, also reading the gap flag γ). Rates in [r_lo, r_b], r_b = 1 s⁻¹, r_lo = 1/172,800 s⁻¹ (engineering, labelled; r_lo is a speed bound, not a permanence-floor level). The rates read x and γ only, never h, Ψ, s or a read (X2 I23).
- **Δt^b_t = Δt_t · (1 − 𝟙^gap_t 𝟙^held_u)** with v10's step time (0.1 s on a frame; `absence_clock` κ_u(Δ) on a gap sub-step; Δt_blind in the gap-blind cell) and the life's absence-flow bit. **New: the gap sub-step** (§3.4): on the first real frame after a gap the body applies 𝒮 twice, first for the absence (x = the absent frame, γ = 1, duration κ_u(Δ_t)·(1 − 𝟙^held)), then for the real frame (x_t, γ = 0, 0.1 s); the two affine steps compose exactly into one coefficient pair, so the scan stays one step per frame and **the real frame is never read with the gap flag**.
- **Birth.** At a life's first step h ← h*_∅ (𝒮's balance at the absent frame, γ = 1), every ring record is marked dead; an affine mask in the scan, no gradient across a birth. No reset at a new partner.
- **(2·s). New: the record's value is its full step.** 𝒮_{τ_c}(ĥ; P^p g_i, 0) is where the anticipated body would be after τ_c of the record's moment under the body's own law: **its intake and its load both**, with the gap flag 0. s is the drop in drive that this step brings, **or 0 if the drive would not drop** (outer ramp). P^∘ = I; P^• swaps the two halves of a record. The record's rates (k_i, ℓ_i) per seat are computed once at the write and cached (fp32).
  - θ = ξ_max σ(θ̃) ∈ (0, ξ_max)⁸, ξ_max = 0.9 (engineering); ω = softplus(ω̃); τ_a = 60 s · σ(τ̃_a) (allostatic horizon); τ_c = softplus(τ̃_c) (the dwell over which a record's step is taken).
  - Ψ(h) = ‖ω ⊙ [θ − h]₊‖₄² = (Σ_v (ω_v[θ_v − h_v]₊)⁴)^{1/2}: Keramati and Gutkin's drive with n = 4, m = 2 (innate form; not an operator row; unrelated to the habit-exponent switch).
  - ĥ^p_t = h^p_t ⊙ e^{−τ_a ⊙ ℓ(x^p_t, 𝟙^gap_t)}: the state anticipated τ_a ahead under the present load alone. (After a gap the real frame's load is used: γ = 0 on a real frame, §3.4.)
  - **Numerics, new (values unchanged, §3):** Ψ is computed zero-safe (no NaN at exact satiation); every [·]₊ and Ψ in (2·s) carry a backward-only straight-through surrogate at β_s = 20 (engineering, pre-registered), which replaces ER1's gradient leak ε_g = 0.01.
  - **The record g_t**: her half is her sensed reading minus (1 − ϑ) times the need share of the act that produced the frame; â_t = ĝ°(a_t) for her act a_t drawn for frame t (from her code at t − 1 and the draw ε_t, v10.3-3), â^tw_t = ĝ°(a^tw_t) for **the same head on her twin code at the same ε_t** (v10.4's twin draw). Without an act head, â ≡ â^tw ≡ 0. **ϑ is ϑ_N's level, read from the operator row u; no level is chosen here.**
- **(3·r).** H = 4 heads, d_k = 32, W_{Q,j}, W_{K,j}, W_{V,j}: 260 → 32; β_j = softplus(β̃_j) ≥ 0. r ∈ {her, him}; p(r) the seat whose body biases the read. Entry {t} is the present record, so the read is never empty. Π: ℝ³⁸⁸ → ℝ²⁵⁶ per target; VIB and D_θ are v10's (κ_t its context, φ(τ) the window embedding, seven windows, targets 2–30 s). **c_t = Π[x°_t; o^her_t]** (pre-VIB) is her code; **c^tw_t is the same with β = 0** (the need-free twin code). The act head 𝒜 (EN3's, the harness's) reads only sg(c) and sg(c^tw).

---

## In words

- She carries eight unnamed slow numbers per seat, each between empty and full. What fills a number (intake) and what drains it (load) are learned from what both people's faces and voices are doing, read through her own body. Each number has a learned level above which it is "enough".
- Every lived moment is kept for a minute as a record. **When she recalls a record, it is worth the drop in her need that living that moment for a short learned while would bring, from where she expects to be shortly, under her body's own law: what the moment fills and what it drains both count.** If the moment would not lower her need, it is worth exactly nothing; never less.
- So a record is never worth more than what she lacks; more of what fills is worth more, more of what drains is worth less; and when nothing lacks, every record is worth zero and her read is exactly the one she would make with no body at all.
- Need changes only which lived moments she recalls. It writes nothing, shifts no carried state and enters no loss. What fills each number is learned only by forecasting both people's next half minute.
- With her acts on, what she remembers of a moment she produced subtracts, at the operator's level ϑ_N, the part her present need put into the act: the act minus the act her need-free twin would have drawn at the same draw.

---

**Read:** op-round-ES/00-brief.md (Rules followed as written); problem-core-operation.md (both decisions; the 2026-12-21 one last); brief.md at the repository root (there is no research/mechanism/brief.md), Principles 2, 3, 4, 6 and 10 especially; report.md's summary, its open list with the context notes through round ER, and Report 143; critic-CCER1.md, critic-CCER2.md and critic-CCER3.md (their ER1 sections, joins, table F, slots, checklist); ER1 in full; ER5 (code base v10.3 + harness v17: the where-list v10.3-1 to -18, the hosted table, B.4–B.10). training/data/README.md and loader.py were not reopened (ER1 and CCER2 already took shapes from them). **No data was opened.**

**Private files** in /tmp/claude-0/ES2/ (none of this is evidence): len.py (CCEH1's script, unchanged), eq.md, eqa.md, arm.md (the displays); chk.py (numpy, 20,000 random parameter draws, n = 8, rates across the whole box, ω up to e⁹: 0 violations of monotonicity in each intake, 0 of antitonicity in each load, 0 of 0 ≤ s ≤ Ψ(ĥ), exact 0.0 at every satiated state; and the straight-through form x + (y − y) equals x bit for bit in fp32 on 10⁵ values); the price arithmetic.

---

## 1. Every objection from the ER critics against ER1, with its repair and where it sits

CCER1's serious objection first, then CCER1's minors, CCER2's stability findings, and CCER3's guards and labels.

| # | Critic, item | Objection | Repair (in this file) | Where |
|---|---|---|---|---|
| **1** | **CCER1 ER1-S1 (serious)** | a record is valued by intake with load left out, so "the drop in need its moment would bring if lived again" is false; the CQ2 tie holds for intake only; a record that fills and drains more is valued positively | **(b) taken as the main line, counted (+21 tokens in all):** the record's value is the drive drop under the body's **own step operator** 𝒮 for τ_c with the record's intake **and** load, under an outer ramp. The tie now holds for the whole step (the same function fills the body and prices the memory). P0, P1, P2 hold unchanged; P3 is restated as monotone (rising in intake, falling in load) and saturating, **concavity dropped**, as CCER1 found it must be. The intake-only form stays as a Rule-A arm `incentive = intake` with (a)'s corrected wording | (2·s); §2; §8 |
| 1′ | CCER1 ER1-S1, second point | at ϑ < 1 with acts the record's her-half is a need-subtracted moment, so the tie is to a counterfactual moment | said: "with acts at ϑ < 1, the record (and so the step that prices it) is the moment as it would have been with the need share of her act removed; at ϑ = 1 or without acts it is the lived moment" | §2 (P3″); §6 |
| 2 | CCER1 ER1-m1 | P3's saturation needs τ_cκ → ∞ with κ ≤ r_b; P5 bounds the net reduction only | "s ∈ [0, Ψ(ĥ) − Ψ(𝒮_{τ_c}(ĥ; r_b, r_lo))] ⊂ [0, Ψ(ĥ)]" (exact maximum over the rate box, by P3′'s monotonicity); "the net drive reduction over any interval is at most one full drive; gross reductions are not bounded" | §2 (P2, P5) |
| 3 | CCER1 ER1-m2 | under `strong` the act difference is subtracted in raw coordinates from an R†∘R reading | **repaired, not only labelled:** the act and its twin pass through the same ĝ° map before subtraction (two R calls per frame on acts-on runs only). At ϑ = 0 the record's her half is then exactly ĝ°(a^tw) wherever her sensed frame is her rendered act; ‖R†R(a) − a‖/‖a‖ is still logged | where-list; (2·s-a); §6 |
| 4 | CCER1 ER1-m3 | P1's satiation is per seat at the act's frame | "at satiation of her seat at frame t − 1, the frame her act was drawn from" in §2 and §6 | §2 (P1); §6 |
| 5 | CCER1 ER1-m4 | the gradient leak moves θ, ω, τ at satiation; drift printed only above 99 % | the leak is retired for a backward surrogate (row 7); **the drift of θ_v − ĥ_v is printed per variable at every satiated share** (alive condition A5) | §3.2; §4 |
| 6 | CCER2 ER1-T1 | Ψ written with an explicit square root gives NaN gradient at exact satiation, the very state P1 is about | **zero-safe Ψ**: `where(S > 0, sqrt(where(S > 0, S, 1)), 0)`, S = Σ(ωu)⁴, both Ψ terms; value unchanged, P1 bit for bit; test `allo.psi_grad_finite` (fp32, satiated and near-satiated states, both modes of `num.sg_transparent`) | §3.1 |
| 7 | CCER2 ER1-T2 | ∂Ψ/∂u_v = 2ω_v⁴u_v³/Ψ is 0 at u_v = 0, so a variable above its level on every frame gets no gradient at all and cannot revive | **straight-through surrogate in the backward only**: the forward value is the exact Ψ and the exact ramp; the backward is that of Ψ at ũ = softplus(β_s(θ − ĥ))/β_s and of softplus_{β_s} for the outer ramp, β_s = 20 (engineering, pre-registered). Tests `allo.surrogate_forward_equal` (bit-equal forward), `allo.surrogate_reach` (gradient to θ_v nonzero at every satiated state within 3/β_s of the level). The surrogate's reach is printed (alive condition A2) | §3.2; §4 |
| 8 | CCER2 ER1-T3 | at initialisation the need bias moves a logit by ≤ ≈ 0.06, so the body learns about ten times slower than the read | **β_j initialised at 1** (the need bias can move a logit by up to ≈ 0.57 at init) and **a learning-rate group `allo.body`** {MLP_k, MLP_ℓ, θ̃, ω̃, τ̃_a, τ̃_c} with multiplier λ_b = 1 and Adam ε 10⁻¹² (both pre-registered); `allo.body_grad_share` and `allo.body_update_ratio` logged; one pre-registered rule: if at the 20 % gate the body group's median update ratio is below 0.1 of the read's, the gate is rerun at λ_b = 10 and both are printed (chosen by a measured ratio, never by loss). Note: under AdamW a small gradient scale alone does not slow a parameter (per-parameter normalisation); what remains is a small effect size and Adam's ε floor, which this repair addresses | §3.3; §7 |
| 9 | CCER2 ER1-T4 | the acts path needs v17.1's twin draw; until then ϑ_N's argument is identically zero | J-allo-a written and counted on v10.4's twin draw (`ActDraw.a_tw`, same ε); the interface is stated in §10; until v10.4 provides it, `acts` raises on [P-ES2] | §6; §10 |
| 10 | CCER2 §5.1, memory | with acts the family runs as a per-frame loop; no memory row was given | a memory row for the per-frame loop (headroom ≥ 18 GiB, private arithmetic) and **a timing-chosen two-pass variant** (a no-grad per-frame pass that forms the ϑ_N shares, then the chunk-batched pass with gradient; equal gradients because every act-derived quantity in the family is stop-gradient); `mem.reserved` before the acts gate | §9; §11 |
| 11 | CCER2 §7, special case | at β ≡ 0 the body receives no gradient at all (h feeds only s) | label beside the twin baseline: "the twin's body is untrained; its h is printed for scale only" | §8 |
| 12 | CCER2 §1.4 item 1 | the gap fold is exact only for affine scans; as written the first real frame after a gap is dropped (read with the gap flag) | the body is affine, so **the gap sub-step composes exactly**: absence step then the real frame's step, one coefficient pair; ĥ on that frame reads the real frame's load (γ = 0); the ring writes only the real frame. Test `allo.gap_substep` beside `slot.conform.gap_fold` | §3.4 |
| 13 | CCER2 §1.4 items 3, 5, 10, 11 | twin draw; `acts_forms` and a certificate; registries; memory rows | stated as the interface needed from v10.4 (§10), including a leaf typing request so the guard is not vacuous | §10 |
| 14 | CCER3 §3.1 ruling 1 | nothing lets the operator see whether a variable is filled mainly through the partner's half; Principle 6's bond clause cannot be checked even as a fact | **`allo.his_share`** (validation only, read by nothing, under `guard.probe_grad_zero`): per variable and seat, the partner-half share of intake by a half-mask contrast, and the partner-half share of cumulative filling; integrated gradients printed as a check. No variable is named or selected by it; never a loss | §5.1 |
| 15 | CCER3 ruling 3 | `guard.allo_no_act_in_salience` checks frame t only | **`allo.records_lived`**: a typed `LivedRecord` (birth frame, lived features, the act share for that frame) constructed only on the write path; a teacher-forced perturbation of her draw at t changes only record t + 1's her half (by exactly (1 − ϑ)Δ) and what reads it; no record born ≤ t, no ĥ and no s at frames ≤ t; under re-entry, every further change passes through lived frames ≥ t + 1. ER1-1 labelled verbatim | §5.2 |
| 16 | CCER3 ruling 3 | a fence for every future join: no gradient from s or Ψ may reach the act head except through the code's forecasting loss | **`guard.allo_no_drive_grad_to_act`** (normal mode, every join): the act head reads only sg(c), sg(c^tw); re-entered acts enter the family as sg; autograd of Σs, ΣΨ, Σh and L_pred with respect to act-head parameters is exactly 0, and the head's gradient equals the one from its own command likelihood alone, bit for bit | §5.3 |
| 17 | CCER3 §3.1, drains | `drain_scope = his only` "raises" on joint records | **both forms offered, none chosen:** (i) "his-only: n.r. on joint records; not drawn on this slot"; (ii) `his_half_mask`: every live record's his half replaced by the absent frame, caches recomputed, her model of his body h• returned to the rest balance; her halves and her body kept | §5.4; §13 |
| 18 | CCER3 §3.1 | the ring is held across absences at both stances | label beside `own.time`: "after an absence her recall still holds the last minute before it, whatever the absence flow; only the body moves or fades" | §13 |
| 19 | CCER3 ruling 2 | without the acts adder ϑ_N's site exists but has no effect | label beside any set that books the lean alone: "ϑ_N has a site but no effect in this set (no act head)" | §6; §11 |
| 20 | CCER3 §3.5 item 4 | "raises" in a drawn row | every n.r. or n.s. cell of [P-ES2] is "not drawn on this slot, printed as such", never silently redrawn, never pooled across slots | §13 |
| 21 | CCER1 joins | J-allo-a needs ER5-m2's declaration (non-empty source leaves) before acts | a leaf typing request to v10.4 (two kinds of draw-formed cells) with [P-ES2]'s declaration and its typed proof `allo.theta_site_only` | §10 (I-4) |

---

## 2. The serious objection answered: the value of a record is now its full step, exactly

### 2.1 What changed and why the main line, not an arm

ER1 valued record i by F = 1 − (1 − ĥ)e^{−τ_c k_i}: the anticipated body filled at the record's intake with its load set to zero. CCER1 showed that this counts a moment whose living would drain the variable (h*_i < ĥ) as worth something, which is the shape of CQ2's finding ("a need whose forecast counted more than intake ever filled"). ES2 replaces F by the body's own step under the record's rates, and puts the ramp outside:

  s^p_{i,t} = [Ψ(ĥ^p_t) − Ψ(𝒮_{τ_c}(ĥ^p_t; P^p g_i, 0))]₊.

This is the main line, not only an arm, for three reasons:
- **Principle 6 and CQ2.** With intake only, a partner's signal that the body law treats as both filling and draining (as any learned satiable quantity of a joint moment can be) is valued for its filling alone. The full step values exactly what the body would net-gain in drive. Satiation (P1, P2) holds either way; the full step removes the one place where the value exceeds what the body would actually do.
- **Exactness by construction.** The same operator 𝒮 that moves the body in (1·h) prices the memory in (2·s). The statement "a record is worth the drive drop its moment would bring" is then a definition the code cannot drift from (one function, one set of parameters).
- **It is shorter than the alternative.** On one body line the intake arm costs 480 tokens against the main line's 468.

The intake form is kept as the Rule-A arm `incentive = intake`, worded as CCER1's (a): "a record's value is the drive reduction its intake alone would bring over τ_c, load omitted; the tie is to the intake head". Rule A decides between the arms at gate scale by held-out L_pred, cell by cell, never as a level and never by an operator row.

### 2.2 Properties, for every parameter value

Fix any parameter values (MLP_k, MLP_ℓ, θ ∈ (0, ξ_max)⁸, ω > 0, τ_a ∈ (0, 60 s)⁸, τ_c > 0, β ≥ 0, any W's, Π, VIB, D_θ), any ϑ ∈ [0, 1] and any input stream. Write F_i = 𝒮_{τ_c}(ĥ; P g_i, 0), with record rates (k_i, ℓ_i) ∈ [r_lo, r_b]⁸ × [r_lo, r_b]⁸, h*_i = k_i/(k_i + ℓ_i), a = τ_c(k_i + ℓ_i) per coordinate. Seat p is **satiated at t** when Ψ(ĥ^p_t) = 0, i.e. ĥ^p_t ≥ θ coordinatewise.

**P0 (bounded body).** h ∈ (0, 1)⁸ for every t, every Δt^b ≥ 0, every input; also F_i ∈ (0, 1)⁸. *Proof:* 𝒮 is a convex combination of h and h* ∈ (0, 1) with weight e^{−Δ(k+ℓ)} ∈ (0, 1]; the gap sub-step is a composition of two such steps. ∎

**P1 (exactly need-free at satiation).** If seat p is satiated at t, s^p_{i,t} = 0 for every record, and every read with p(r) = p equals the β = 0 read bit for bit. If p = ∘ at frame t − 1 (the frame her act is drawn from), c_{t−1} = c^tw_{t−1}, her act equals its twin at the shared draw, and **ϑ_N's argument â_t − â^tw_t is exactly 0**. *Proof:* Ψ(ĥ) = 0.0 exactly (the inner ramp is exact in value). Ψ(F_i) ≥ 0, so the outer argument is 0.0 − Ψ(F_i) ≤ 0 and the outer ramp returns 0 (a signed zero at worst, and x + β_j·(±0.0) = x for every float x). The rest is the same computation on the same inputs. **The outer ramp is necessary for P1:** without it, a record that would drain a satiated variable below its level would get a negative bias at satiation. ∎

**P2 (no moment is worth more than the need).** 0 ≤ s^p_{i,t} ≤ Ψ(ĥ^p_t) − Ψ(𝒮_{τ_c}(ĥ^p_t; r_b, r_lo)) ≤ Ψ(ĥ^p_t) ≤ ‖ω ⊙ θ‖₄². *Proof:* the ramp gives ≥ 0; Ψ(F_i) ≥ 0 gives ≤ Ψ(ĥ); the middle bound is P3′ (the step is largest at maximal intake and minimal load). ∎ So the pull of a read toward any recalled moment is a logit shift of at most β_jΨ(ĥ).

**P3′ (more intake is worth more; more load is worth less; saturating).** For fixed ĥ, s is non-decreasing in each k_{i,v} and non-increasing in each ℓ_{i,v}. As every k_{i,v} → ∞, s → Ψ(ĥ); inside the rate box its supremum is the middle term of P2. **Concavity is not claimed** (CCER1 found it fails in about 74 % of random draws under the full step).
*Proof (per coordinate; write c = k + ℓ, h* = k/c, a = τ_c c).* F = ĥe^{−a} + h*(1 − e^{−a}).
- ∂F/∂k = (1/c)[a e^{−a}(h* − ĥ) + (1 − h*)(1 − e^{−a})]. Since ĥ ≤ 1, h* − ĥ ≥ −(1 − h*), so ∂F/∂k ≥ ((1 − h*)/c)[(1 − e^{−a}) − a e^{−a}] ≥ 0, because e^a ≥ 1 + a.
- ∂F/∂ℓ = (1/c)[a e^{−a}(h* − ĥ) − h*(1 − e^{−a})]. Since ĥ ≥ 0, h* − ĥ ≤ h*, so ∂F/∂ℓ ≤ (h*/c)[a e^{−a} − (1 − e^{−a})] ≤ 0.
- Ψ is non-increasing in each coordinate of its argument (the inner ramp is non-increasing; ω > 0; the 4-norm squared is non-decreasing on the non-negative orthant). So Ψ(F) is non-increasing in k_v and non-decreasing in ℓ_v; s = [Ψ(ĥ) − Ψ(F)]₊ follows, the ramp preserving monotonicity.
- As k_v → ∞ with ℓ_v fixed, h*_v → 1 and e^{−a} → 0, so F_v → 1 > θ_v, Ψ(F) → 0. ∎
(chk.py: 0 violations in 20,000 draws; not evidence.)

**P3″ (what the value is, exactly).** s^p_{i,t} = D(ĥ) − D(ĥ after τ_c of the record's moment under the body law (1·h), its intake and its load both, gap flag 0) where this is positive, and 0 otherwise. The counterfactual is stated: the record's rates are held for τ_c, from the anticipated state. With acts at ϑ < 1 the record is the moment with the need share of her act removed (CCER1's second point); at ϑ = 1 or without acts it is the lived moment. **This replaces ER1's sentence "exactly the drop in need that its moment would bring if lived again"**, which was not exact.

**P4 (deprivation potentiates; an unrelated deficit inhibits; first order).** For small τ_c, F − ĥ ≈ τ_c ⊙ (k_i ⊙ (1 − ĥ) − ℓ_i ⊙ ĥ), so s ≈ [−∇Ψ(ĥ)ᵀ τ_c ⊙ (k_i ⊙ (1 − ĥ) − ℓ_i ⊙ ĥ)]₊: Keramati and Gutkin's Eq. 13 with the record's net outcome, ∂Ψ/∂ĥ_v = −2ω_v⁴u_v³/Ψ. Potentiation in u_v and inhibition by an unrelated deficit hold as in their Eqs. 7–8 under n = 4 > m = 2. First order; P0–P3′ are exact.

**P5 (no pumping, net).** Over any interval on one seat, Σ_t (Ψ(ĥ_{t−1}) − Ψ(ĥ_t)) telescopes to Ψ(ĥ_{t₀}) − Ψ(ĥ_{t₁}) ≤ ‖ω ⊙ θ‖₄²: **the net drive reduction over any interval is at most one full drive; gross reductions are not bounded** (they can repeat under oscillation, each needing load to have recreated the deficit).

**P6 (one moment's reach).** One frame moves each h_v by at most 1 − e^{−0.1·2r_b} ≈ 18.1 % of its distance to the frame's balance; one record is one of at most 601 terms of a softmax whose logit it shifts by at most β_jΨ(ĥ).

**P7 (a draining moment is worth exactly nothing).** If 𝒮_{τ_c}(ĥ; P g_i, 0) ≤ ĥ coordinatewise on every coordinate in deficit, s_i = 0 exactly: a moment the body law would turn into more need is never recalled for need's sake. It is still recalled by content (the query term), as every record is.

---

## 3. Stability on 100-ms windows (CCER2's findings, repaired)

### 3.1 The zero-safe drive (T1)
`Psi(u) = where(S > 0, sqrt(where(S > 0, S, 1)), 0)`, S = Σ_v (ω_v u_v)⁴, for both Ψ terms and in the surrogate. Values are unchanged everywhere (P1 bit for bit); no NaN reaches any parameter at exact satiation. Needed in two places: in normal training (any code path that differentiates the exact Ψ) and in the guard's `num.sg_transparent` mode, where every stop-gradient is the identity in the backward graph and the exact Ψ is differentiated (§3.2). Test `allo.psi_grad_finite` in both modes, fp32, at satiated, near-satiated (S ≈ 10⁻³⁰) and unsatiated states.

### 3.2 The backward surrogate (T2), replacing the leak
- **Form.** In (2·s), Ψ_st(h) = sg(Ψ(u)) + Ψ(ũ) − sg(Ψ(ũ)), with u = [θ − h]₊ and ũ = softplus(β_s(θ − h))/β_s > 0; the outer ramp is ramp_st(z, z̃) = sg([z]₊) + softplus_{β_s}(z̃) − sg(softplus_{β_s}(z̃)), with z̃ the surrogate difference. β_s = 20 (engineering; pre-registered; never chosen by loss).
- **Forward bit-equal.** sg(Ψ(u)) + (y − y) = Ψ(u) for every float y (x + 0.0 = x), so every forward value is ER1's computation with the full step, and P1 holds bit for bit. Test `allo.surrogate_forward_equal`.
- **Revival.** A variable sitting above its level still receives gradient through θ_v, ω_v, τ_{a,v}, τ_{c,v} and its rows of MLP_k and MLP_ℓ, decaying like e^{−β_s(ĥ_v − θ_v)}: the surrogate reaches about 3/β_s = 0.15 above the level. Beyond that a variable is printed "always satiated beyond the surrogate's reach" (alive condition A2); nothing revives it silently, and nothing redraws it.
- **Bias.** ũ ≥ u with ũ − u ≤ log 2/β_s ≈ 0.035: the gradient is slightly biased toward need everywhere near the level. This is a training device (CCEM1 R6's class), changes no value, and is logged (the share of gradient norm from |θ − ĥ| < 3/β_s).
- **Guards see the exact derivative.** In `num.sg_transparent` mode the surrogate's sg's become identities and the terms cancel to the exact Ψ, which is what a dependence test should see; the zero-safe form keeps that finite.
- **ER1's leak ε_g = 0.01 on [·]₊ is retired** (it could not revive: it multiplied u³ = 0). CCER1 ER1-m4's drift is still printed (A5).

### 3.3 The body's learning-rate group and the small-signal start (T3)
- β_j initialised at 1 (ER1: 0.1). At init Ψ ≤ ‖ω ⊙ θ‖₄² = 0.45²·√8 ≈ 0.57, so the need bias can move a logit by up to ≈ 0.57: a visible effect from the first step, still far from the content logits' range. P1–P7 hold at every β.
- Group `allo.body` = {MLP_k, MLP_ℓ, θ̃, ω̃, τ̃_a, τ̃_c}: AdamW, lr multiplier λ_b = 1, Adam ε = 10⁻¹² for the group (pre-registered), so per-parameter normalisation is not floored by ε on the body's small gradients.
- Logs: `allo.body_grad_share` (the body's share of the global gradient norm), `allo.body_update_ratio` (median ‖Δθ‖/‖θ‖ per step against the read's).
- **One pre-registered rule:** if at the 20 % gate the body group's median update ratio is below 0.1 of the read's, the gate runs again at λ_b = 10 and both are printed side by side. This is chosen by a measured ratio, never by loss, and is listed in v10.4's engineering registry.

### 3.4 The gap sub-step (CCER2 §1.4 item 1)
- On the first real frame after a gap (v10.3-6's folded frame, `inp.gap = 1`, `inp.Delta`), the body applies the absence step and then the frame's own step: h_t = 𝒮_{0.1 s}(𝒮_{κ_u(Δ)(1 − 𝟙^held)}(h_{t−1}; ∅, 1); x_t, 0). Each step is affine in h (h ↦ a ⊙ h + b), so the two compose exactly into (a_f a_g, a_f b_g + b_f), one scan coefficient pair. **The real frame is read with γ = 0** (ER1 read it with the gap flag, CCER2's "dropped frame"). "Only fades" (𝟙^held = 1) makes the absence step the identity.
- ĥ on that frame uses the real frame's load ℓ(x_t, 0). The ring writes exactly one record, the real frame's; nothing is written for the absence.
- Tests: `slot.conform.gap_fold` (the folded step equals the two sub-steps to 10⁻⁵ relative at every `own.time` cell) and **`allo.gap_substep`** (the first real frame's record and rates equal those of the same frame with no gap before it, bit for bit; only h differs).

### 3.5 What it learns across gaps (unchanged facts, carried)
Under "moves" the body relaxes toward the absent frame's balance h*_∅ over the clocked absence; under "only fades" it is held. MLP_ℓ reads γ, so what an absence does to load is learned only on synthetic gaps (the synthetic gap law, labelled, with v10's one gap-blind definition). The ring is held at both stances. Rates slower than the 5-minute window are set by initialisation and the rate bound, printed per variable with k̂·L_b and (h* − h₀).

---

## 4. Alive conditions, pre-registered per variable

Fixed before any run (engineering; never chosen by loss; nothing is adopted by them; every failure is printed per variable and counted, never redrawn silently). Computed on held-out recordings for her seat; his seat printed beside.

| # | Condition (per variable v) | Pre-registered threshold | Printed if it fails | Action |
|---|---|---|---|---|
| A1 | satiated share (ĥ_v ≥ θ_v) | in [1 %, 99 %] | "satiable in form, unsatiated in data" (< 1 %) or "always satiated" (> 99 %) | below 1 %: the ξ_max = 0.5 arm at gate scale (as ER1) |
| A2 | surrogate reach: among satiated frames, the share with ĥ_v − θ_v ≤ 3/β_s | ≥ 5 % | "always satiated beyond the surrogate's reach" | none |
| A3 | rate band: share of frames with k_v or ℓ_v within 1 % of a rate bound | ≤ 50 % | "pinned at a rate bound" (which, and its bite share) | none |
| A4 | incentive alive: on unsatiated frames, share with max_i s_{i,t} > 10⁻³Ψ(ĥ_t) | ≥ 1 % | "need without satisfiers in the minute" | none |
| A5 | drift of θ_v − ĥ_v (median, per checkpoint, sign), at **every** satiated share | printed always | — | none (CCER1 ER1-m4) |
| A6 | `allo.his_share` (§5.1) | printed always, never a condition | — | none; read by nothing |
| run | `allo.body_grad_share`, `allo.body_update_ratio` | the λ_b rule of §3.3 | — | the λ_b = 10 gate rerun only |

The decisive comparisons (§8) are printed on all eight variables with "alive k of 8" beside them; "no satiable variable learned on real streams" is printed if A1 fails for all eight.

---

## 5. CCER3's guards and the drain forms

### 5.1 `allo.his_share` (validation only, read by nothing)
- Per variable v and seat p, with x^{p̄→∅}_t the joint moment whose other-seat half is replaced by the absent frame (ĝ = (0, 0)) and x^{p→∅}_t the same for the own half:
  - **intake share:** E_t|k_v(x_t) − k_v(x^{p̄→∅}_t)| ÷ (E_t|k_v(x_t) − k_v(x^{p̄→∅}_t)| + E_t|k_v(x_t) − k_v(x^{p→∅}_t)|);
  - **filling share:** the fraction of cumulative filling Σ_t k_v(x_t)(1 − h_{v,t−1})Δt that is lost when x_t is replaced by x^{p̄→∅}_t, holding h;
  - integrated gradients of k_v along the his half (baseline: the absent half) printed as a check.
- For her seat this is "the partner's share"; for his seat (her model of his body) "her share", both printed. Stop-gradient inputs; `guard.probe_grad_zero`; no variable is named, selected, re-weighted or reported as a need of any kind by it; it never enters a loss, row, default or Claude.

### 5.2 `allo.records_lived`
- **Type.** The ring accepts only `LivedRecord(birth = t, ĝ from the inputs at t, share from the ActDraw for frame t)`, constructed only on the write path of step t. No code path builds a record from a candidate act, an evaluation draw or a forecast.
- **Teacher-forced perturbation (training form, synthetic tensors):** with every input frame held, perturbing her draw ε_t changes record t + 1's her half by exactly (1 − ϑ)·Δ(ĝ°(a) − ĝ°(a^tw)) and the s, o and outputs that read it; it changes no record born ≤ t, no ĥ, and no s or o at frames ≤ t.
- **Re-entry form (live form):** with her act re-entered at t + 1, every further change passes through lived frames ≥ t + 1 (records written then, and her body's reading of them, ER1-3). Logged as the share of change through each path.
- **ER1-1, labelled verbatim (CCER3):** "his realised response, data, not an estimate; broader than off in nothing; the record's 'off' not written".

### 5.3 The drive-gradient fence, for every join: `guard.allo_no_drive_grad_to_act`
- The act head reads only sg(c_{t−1}) and sg(c^tw_{t−1}); re-entered acts enter the family's inputs as sg (v10.4 interface I-3); the ϑ_N share is under sg in the record.
- Test (normal mode, synthetic chunk with acts on, every join that hosts this body): ∂(Σs, ΣΨ, Σh, L_pred)/∂(act-head parameters) = 0 exactly, and the act head's parameter gradient equals the gradient of its own command likelihood alone, bit for bit.
- The test runs in normal mode because it is a statement about the training graph. Value dependence of later acts on earlier acts through lived records is allowed and is ϑ_N's route (§6); that is checked by `allo.records_lived` and `allo.theta_site_only`, not by this fence.
- Any join that adds an objective on s, Ψ or h, or lets an act head read them, fails this guard and is refused (it would score an act by drive reduction through his response, the "on" form of `seek.forecast`).

### 5.4 Drains (live only; never in training; levels the operator's)
- **Full drain:** every ring record dead; the body is not drained (hers; labelled, as EL4); destination "nothing recalled but the present moment", the population's read, independent of the pull.
- **His-only scope, two forms offered, none chosen:**
  - (i) **n.r.** on joint records: "not drawn on this slot, printed as such";
  - (ii) **`his_half_mask`**: every live record's his half is replaced by the absent frame; the cached rates per seat and the record's K, V are recomputed; her model of his body h• returns to the rest balance h*_∅ (independent of the pull); her halves and her own body are kept. Label: "her halves still hold her own reactions to him; a his-only drain removes his frames, not her reactions".
- No reset at a new partner; `partner_maps` has no input slot.

---

## 6. J-allo-a: her acts on the twin draw, and ϑ_N's site live

- **The lines.** J-allo-a is (1·h), (2·s), (3·r) with EN3's act head 𝒜 on her code: her act for frame t is a_t = 𝒜(sg c_{t−1}, ε_t), its twin a^tw_t = 𝒜(sg c^tw_{t−1}, ε_t) **at the same draw**, both from v10.4's `ActDraw` record (a, a_tw); c^tw is (3·r)'s her code with β = 0. The record subtracts (1 − ϑ)·sg(ĝ°(a_t) − ĝ°(a^tw_t)). **Count: 468 / 547 hosted (the act path is the harness's, as for every J-*-a); 525 / 604 with the draws written in (2·s-a) and (3·r-a).**
- **Training on Seamless.** ε_t is EN3's implied draw (her recorded deviation from the head's mean, v10.3-3); a_t is then her recorded command; a^tw_t is the head on the twin code at the same implied ε. Every level is a proxy (her seat is another person). **Two-pass variant (timing-chosen):** because every act-derived quantity in the family is stop-gradient and her recorded frames do not depend on the draw, a no-grad per-frame pass can form all shares first and a chunk-batched pass with gradient then reproduces the per-frame loop's gradient as a function (`allo.two_pass_equal`, 10⁻⁵ relative on synthetic streams). Phase 0a chooses the faster by measured time, never by loss.
- **Live.** L = 1; ε_t one truncated-normal draw per frame; her rendered act re-enters at t + 1 (sg); the share is exact in R's coordinates: at ϑ = 0 the record of a frame whose sensed her-frame is her rendered act holds exactly ĝ°(a^tw_t).
- **ϑ_N's site, live, no level chosen.** The site is the ring record of the moment her act produced; its argument ĝ°(a_t) − ĝ°(a^tw_t) is what her present need put into the act. By P1 it is exactly 0 whenever her seat was satiated at frame t − 1, and the record is the sensed moment at ϑ = 1. The record is everything she later recalls of that moment, **including the step that prices it** (the record's rates are computed from the subtracted record). Levels are drawn per stream as v16 (and v18) draw ϑ_N's row, results per level, never pooled; no level is labelled chosen or default.
- **Labels carried:** "need share under the comonotone (shared-draw) counterfactual; a choice of the search, not identified by data", with the `twin_draw = independent` sensitivity printed per level, never a Rule-A arm; "proxy on Seamless"; "her body is outside the switch: her own acts fill or drain her body through her sensed frame whatever ϑ is"; "without the acts adder ϑ_N has a site but no effect" beside any set that books the lean alone.
- **Satiation with acts.** P0–P7 hold with acts at every ϑ (the act share enters only records, and every property holds for any record). The body sees her acts only as lived frames (ER1-3).
- **What J-allo-a does not do.** No act is scored, chosen or trained by s, Ψ, h or any forecast of him (§5.3); the act head is trained only on her own command likelihood on sg(c).

---

## 7. Training data and objective

- **Data:** the Seamless Interaction **train** split; both people's 65 cleaned features and validity per 100-ms window as v10's loader serves them (shapes only, training/data/README.md and loader.py); lives chained by the harness's iterator; gaps by the synthetic gap law (labelled) with v10's one gap-blind definition; voice inputs debleeded once offline before R's pre-fit (v10.3-4); R's readings from the shared cache. Similar real dyadic data may be added through the same loader. Validation and test splits only for gates, alive conditions, probes and evaluation.
- **Objective: v10's L_total, unchanged.** L_pred (masked Gaussian NLL of both people's observed features at seven windows, 2–30 s; her targets from her code, his from his under `strong`), the VIB term, the K4 terms (shares 0.4, 0.2, 0.4; word clause at factor 1; (iii)'s two labelled forms). With acts, the act head's own command likelihood on sg(c) (the harness's). **Nothing else:** no loss on h, Ψ, s, k, ℓ, θ, ω or the τ's; no term rewards intake, satiation or drive reduction; **no term rewards, scores or selects his expressions**; no physiological target. Satisfiers are learned and never a loss term.
- **Why this objective gives her state what the Principles ask.** Principle 2: what is innate is only form (eight bounded variables, a two-rate step, a level, a drive, drive reduction as recall value); everything else is fitted to forecasting. Principle 6: satisfiers are learned by living, and P1–P3′ and P7 hold for every value they can take; the full step makes the recall value exactly what the body law would net-gain, which closes the one gap CCER1 found between Principle 6 and ER1. Principle 3: his modelled body is her law on his frames read through her body map, biasing only the read that forecasts him. Principle 1: no label enters. Principle 10: one need-conditioned read under the single forecasting objective; this file does not claim to derive the core.
- **What Seamless can and cannot train (labelled, carried):** can: rates up to the 5-minute window, satisfier and load maps of the joint moment, levels, horizons and the strength of the need bias insofar as they help forecast people over 2–30 s. Cannot: real deprivation over hours or days. Proxy: every ϑ_N level with acts.

---

## 8. Parameters, shapes, cost per frame; training; baselines

| Item | Shape | Count |
|---|---|---|
| MLP_k (intake) | 260 → 128 → 8 | 34,440 |
| MLP_ℓ (load) | 261 → 128 → 8 | 34,568 |
| θ̃, ω̃, τ̃_a, τ̃_c | 4 × 8 | 32 |
| W_Q, W_K, W_V (4 heads × 32) | 3 × (260 → 128) | 100,224 |
| β̃ | 4 | 4 |
| Π (two targets) | 2 × (388 → 256) | 199,168 |
| **New, this family** | | **≈ 0.37 M** (unchanged from ER1) |
| VIB, D_θ | v10's | ≈ 0.3 M |

- **State per stream:** h°, h• (16 fp32); the ring of 600 × 260 fp16 with cached K, V (600 × 2 × 128) and **cached record rates k, ℓ per seat (600 × 32 fp32; new: ℓ added)** ≈ 0.65 MB. Training only: the 3,000-record window buffer (≈ 1.6 MB).
- **Cost per frame (forward, both seats):** MLPs on x° and x• ≈ 0.14 M MAC; the new record's k, ℓ (both seats), K, V ≈ 0.21 M; full steps and drives for 601 records × 8 × 2 seats ≈ 0.08 M; two four-head reads ≈ 0.31 M; Π, VIB, decoder ≈ 1.5–2 M. **≈ 2.3–2.8 M MAC per frame**, inside the 10-Hz live budget. With acts: + the twin read (≈ 0.16 M), a second head pass, two R calls (small).
- **Training.** Chunks of 600 frames at B = 64; h, ring and window buffer carried and detached between chunks; the window buffer recomputed by `lin_scan` with two-level checkpointing so gradient reaches the rates over 5 minutes; reset at a life's birth. AdamW on v10's schedule with the `allo.body` group (§3.3). fp32 with TF32 off for the body, the step operator and the drive (`tf32_off = {allo.body, allo.drive}`); bf16 only in the read's matmuls and the decoder. Initialisation: β_j = 1, τ_a ≈ 10 s, τ_c ≈ 1 s, ω = 1, θ = ξ_max/2, time constants 1/(k + ℓ) log-uniform on 30 s – 1 h, h* = ½. Operator rows drawn as v16/v18 draw them (absence flow ½/½ per life; clock raw under the gap law; K4; ϑ_N per its row; Principle 3 by the fidelity rule).
- **Baselines and controls** (same data, loss, rows, ring, clock, inputs; Rule A at gate scale; no arm adopted by loss alone):
  1. **the need-free twin** (β ≡ 0), decisive: any gain must sit on frames with Ψ > 0. Label: "the twin's body is untrained (h feeds only s); its h is printed for scale only" (CCER2);
  2. **`incentive = intake`** (ER1's form, wording corrected): decisive for whether load in the record's value matters;
  3. **`incentive = linear`**: the tied first-order form of the main line, s = [−∇Ψ(ĥ)ᵀ τ_c ⊙ (k_i ⊙ (1 − ĥ) − ℓ_i ⊙ ĥ)]₊: zero at satiation, unbounded in the outcome; decisive for saturation (P2–P3′);
  4. **`incentive = untied`** (EN4's kind: s = δᵀW_δᵀW_K g_i, δ = [θ − ĥ]₊): decisive for the tie;
  5. EN4's J-b1 strong at equal state; 6. a free-latent control at equal n;
  7. n ∈ {4, 16}; the gap-blind cell; `ring_stride = 10` at gate scale; ξ_max = 0.5 only on A1 failure; λ_b = 10 only on the §3.3 rule;
  8. the harness's GRU, Mamba-2, GDN and matched SSMs.

---

## 9. Forward pass (one chunk; live is L = 1; 30 lines)

```python
def allo_chunk(inp, st, W, cfg, u):            # f,m [B,L,2,65]; gap,birth,dt,Delta [B,L]; draw: ActDraw(a,a_tw)[B,L,65] or None
    g = W.proj_R(inp.rd, inp.m)                                    # [B,L,2,130] R†∘R reading ⊙ m (strong); raw under weak
    x = cat_seats(g)                                               # [B,L,2,260] x^p = [g^p; g^pbar]; seat • via detached params
    k, l = W.rates(x, gam=0)                                       # [B,L,2,8] the real frame's rates (gamma = 0)
    a_f, b_f = W.S_coef(k, l, inp.dt)                              # (1·h): S as an affine map h -> a*h + b, 0.1 s
    k0, l0 = W.rates(W.absent_x, gam=1)                            # absent frame, gap flag 1 (rest balance h*_∅)
    a_g, b_g = W.S_coef(k0, l0, inp.Delta_clock * (1 - u.held))    # gap sub-step (identity unless inp.gap)
    a_g, b_g = where(inp.gap, a_g, 1.), where(inp.gap, b_g, 0.)
    A = a_f * a_g * (1 - inp.birth)                                # exact composition; no gradient across a birth
    Bc = a_f * (b_g * (1 - inp.birth) + inp.birth * W.h_rest) + b_f
    h = lin_scan(A, Bc, st.h)                                      # [B,L,2,8] (1·h); window recompute in training
    hh = h * exp(-W.tau_a * l)                                     # anticipated state under the real frame's load
    sh = 0. if inp.draw is None else W.proj_R1(inp.draw.a) - W.proj_R1(inp.draw.a_tw)   # in ĝ's coordinates (m2)
    rec = cat(g[:, :, 0] - (1 - u.theta_N) * sg(sh), g[:, :, 1])  # ϑ_N's site; LivedRecord(birth = t) only
    R_g, alive, kc, lc = W.ring_write(st, rec, inp.birth)          # record rates per seat (gamma = 0) cached at the write
    F = W.S(hh[..., None, :], kc, lc, W.tau_c)                     # [B,L,2,601,8] each record's full step for tau_c
    s = ramp_st(psi_st(hh)[..., None] - psi_st(F), W.beta_s)       # (2·s): exact value, zero-safe, surrogate backward
    q, K, V = W.WQ(x[:, :, 0]), W.WK(R_g), W.WV(R_g)               # heads [., 4, 32]
    lg = einsum('blhd,bjhd->blhj', q, K) / sqrt(32) + causal_ring_mask(alive, L, 600)
    o = {r: softmax(lg + W.beta[:, None] * s[:, :, None, p(r)], -1) @ V for r in ('her', 'him')}   # (3·r)
    code = {r: W.Pi[r](cat(x[:, :, 0], o[r].flatten(-2))) for r in o}
    mu, var = W.decode(W.vib(code), inp.kappa, cfg.windows)       # both targets, seven windows
    aux = {'rd': inp.rd, 'mu01_her': mu['her'][..., 0, :]}
    if cfg.acts:                                                   # twin code for v10.4's twin draw (beta = 0)
        aux['cd_her_tw'] = W.Pi['her'](cat(x[:, :, 0], (softmax(lg, -1) @ V).flatten(-2)))
    st = st.keep_last(R_g, alive, kc, lc, h[:, -1], 600)
    return StepOut(code['her'], mu, var, aux), st
```

`psi_st(h) = sg(Psi(relu(th − h))) + Psi(sp(th − h)) − sg(Psi(sp(th − h)))` with `sp(z) = softplus(beta_s z)/beta_s` and `Psi` the zero-safe form; `ramp_st` likewise. With acts the family runs as `family_loop` at L = 1 with `ckpt_every = 50`, or as the two-pass variant (§6).

---

## 10. The interface needed from v10.4 (ES1 writes it in parallel)

Hosted as **[P-ES2]** (the satiable body; slot prefix O8, as reserved for [P-ER1]). No display changes. If v10.4 words an item differently, [P-ES2] follows v10.4's form; until an item exists, the configuration that needs it raises.

| # | Item | What [P-ES2] needs | Test |
|---|---|---|---|
| I-1 | **twin draw** | `ActDraw.a_tw` from a second typed reader of form `need_free_twin` (the family's `aux['cd_her_tw']`) at **the same ε** as `ActDraw.a`; no twin on gap frames (`valid = 0`); reset at birth | `acts.twin_same_draw`; `slot.conform.act_draw_lag` for both |
| I-2 | act coordinates | `W.proj_R1(a)`: R†∘R applied to a 65-d act on her seat's mask (detached, frozen R; two calls per frame on acts-on runs only) | `allo.share_coords` (ĝ°(a) − ĝ°(a) = 0 bit for bit; ‖R†R(a) − a‖/‖a‖ logged) |
| I-3 | re-entry under sg | `reenter` delivers sg(a) into the family's inputs at t + 1 | `guard.allo_no_drive_grad_to_act` (§5.3) |
| I-4 | **leaf typing for the act-reader contract** (non-empty, not vacuous) | two typed kinds of draw-formed cells: `draw_to_his` (a cell formed from her draw and paired with or indexing his outcome: draw rows, lifts, influence moments; `seek.forecast`'s ground) and `draw_to_her_own` (her draw written into her own half of her own memory: ϑ_N's site). [P-ES2] declares `draw_to_her_own` = {the share in every record's her half}, non-empty with acts at ϑ < 1, and `draw_to_his` = ∅, **proved by type**: `allo.theta_site_only` (substituting every draw value changes only her halves of records born at t + 1, by exactly (1 − ϑ)Δ; no his half, no k•, ℓ• of a his half, no h• input changes at write time). Certificate (a) is declared on `draw_to_his`. ER1-1 (his realised data in lived records) is registered in the realised class. If v10.4 admits only one leaf type, [P-ES2]'s acts stay at gate scale with this declaration printed, and nothing is decided | `allo.theta_site_only`; v10.4's `guard.act_reader` on the declared leaves |
| I-5 | ϑ_N's slot of u | readable by the family on the ring-write path only | `rows.u` assert |
| I-6 | gap sub-step | the folded frame's `inp.Delta` and absence clock; the family's composed coefficients | `slot.conform.gap_fold`; `allo.gap_substep` |
| I-7 | learning-rate groups | `opt.groups` with per-group lr multiplier and Adam ε, in the engineering registry with the λ_b rule | `opt.groups_applied` |
| I-8 | sg-transparent mode | applies to the surrogate's sg's (the guard then sees the exact derivative); requires the zero-safe Ψ | `num.sg_transparent_forward_equal`; `allo.psi_grad_finite` |
| I-9 | probes | `allo.his_share` registered under `guard.probe_grad_zero`, validation only | `guard.probe_grad_zero` |
| I-10 | routes | O8-1 = ER1-1 (recall by lived outcome; realised class), O8-2 = ER1-2 (his modelled body biases only o^him), O8-3 = ER1-3 (her re-entered act fills her own body), O8-4 = the twin code (read only by the twin draw) | `slot.conform.routes`; `guard.allo_his_body_not_in_code_her` |
| I-11 | drain hook | `Family.drain` with `scope ∈ {full, his_half_mask}`, his-only n.r. printed where (ii) is not offered | `rows.drain_target_pull_free` |
| I-12 | timing-chosen variant | `allo.acts_two_pass` vs `family_loop`, chosen by phase 0a's time | `allo.two_pass_equal` |
| I-13 | n.r.-cell rule | cells [P-ES2] declares n.r. or n.s. are not drawn on this slot and are printed as such | harness |
| I-14 | nest | at `incentive = intake`, β_j init 0.1, surrogate off and the leak on, the forward equals ER1 as filed bit for bit (except the gap sub-step frames, which ER1 read with γ = 1) | `nest.allo_er1` |
| I-15 | κ shares and memory rows | chunk-batched T 0.40, W 0.45, L 0.10, D 0.05; per-frame loop T 0.25, W 0.20, L 0.50, D 0.05; rows of §11 | `perf.block_profile`; `mem.reserved` |

**Conformance group (phase 0b, synthetic tensors; code tests, not experiments):** v10.4's group; `allo.bounded`, `allo.semigroup` (one step of Δ equals two of Δ/2; also for the gap composition), **`allo.satiation_exact`** (P1, full step, bit for bit), **`allo.incentive_bounds`** (P2, P3′ monotonicity, P7), `allo.psi_grad_finite`, `allo.surrogate_forward_equal`, `allo.surrogate_reach`, `allo.gap_substep`, `allo.records_lived`, `allo.theta_site_only`, `guard.allo_no_drive_grad_to_act`, `allo.share_coords`, `allo.two_pass_equal`, `allo.write_blind` (no rate, record or K/V reads Ψ, s or a read), `allo.birth_rest`, `allo.clock_row` (stopped with "moves" equals "only fades" for the body), `allo.his_grad` (his seat trains no body parameter), `guard.allo_p3` (his raw channels reach k•, ℓ•, h•, s•, the ring and o^him only through R), `guard.allo_no_act_in_salience` (kept), `nest.allo_er1`.

---

## 11. Price per card and memory

**Basis** (private arithmetic; planning priors, not measurements): ER1's figures, with the ES2 changes priced on the same footing.
- Per epoch: ER1's 1.8–3.2 data-centre GPU-h (central 2.4), +≈ 3 % for the cached load per record, the full step and the surrogate's backward.
- Gates: one more gate arm than ER1 (`intake`, now an arm), +0.5; phase 0b's new tests +0.1; evaluation +0.2 (`allo.his_share` and the per-variable alive report).
- κ̂ on CCEQ2's one footing (EQ1's type priors × this family's own shares): chunk-batched **1.67 / 2.15** (4090 / 3090), L-heavy 1.55 / 1.95; with acts as a per-frame loop 1.29 / 1.67. Phase 0a's `perf.block_profile` replaces all of them.

| Block | Runs | Data-centre, central (low–high) |
|---|---|---|
| Phase 0b (§10's group, `mem.reserved`, card timing) | — | 0.5 (0.4–0.6) |
| Gates, 20 %, 1 seed | main; twin; `intake`; `linear`; `untied`; EN4 J-b1; n = 4; n = 16; gap-blind; `ring_stride = 10` | 4.9 (3.6–6.6) |
| Full, 1 epoch, 1 seed | main; twin; `intake` | 7.2 (5.4–9.9) |
| Evaluation, probes, alive report | — | 1.6 (1.2–2.0) |
| **Lean** | | **14.2 (10.6–19.1); 13.7 net of phase 0b** |
| **Acts adder (J-allo-a)** | 1 gate + 1 full, twin draw, two R calls per frame | **4.5 (3.2–6.4)** |

| Item | 4090 (one footing; L-heavy) | 3090 (one footing; L-heavy) | Home at κ 1.3 / 1.6 / 2.0 |
|---|---|---|---|
| **Lean (13.7 net)** | **22.9 h, 0.95 d** (21.2 h, 0.88 d) | **29.5 h, 1.23 d** (26.7 h, 1.11 d) | 17.8 / 21.9 / 27.4 h (0.74 / 0.91 / 1.14 d) |
| **Acts adder (4.5), per-frame loop** | 5.8 h | 7.5 h | — |
| Acts adder, two-pass variant | phase 0a's measurement (not booked) | same | — |

**Beside the ER critics' sets** (arithmetic only; none ranked, none chosen; the lean at 14.2 on the owner's footing, as CCER3 booked ER1's 13.1):

| Set | Data-centre | Home days at κ 1.3 / 1.6 / 2.0 |
|---|---|---|
| CCER3's V6 + ES2 lean | 201.46 | 10.91 / 13.43 / 16.79 |
| V6 + ES2 lean + acts adder (ϑ_N live; proxy on Seamless) | 205.96 | 11.16 / 13.73 / 17.16 |
| CCER1's R1 + ES2 lean | 208.70 | 11.30 / 13.91 / 17.39 |
| R1 + ES2 lean + acts adder | 213.20 | 11.55 / 14.21 / 17.77 |
| CCEQ2's K2 (V4) + ES2 lean | 197.56 | 10.70 / 13.17 / 16.46 |

Labels for any set holding this block: without the acts adder ϑ_N's site has no effect; on Seamless every act and draw is a proxy. **The final training set is the operator's.**

**Memory on a 24 GB card** (B = 64; private arithmetic, not evidence; `mem.reserved` replaces every row):
- **Chunk-batched (L = 600):** decoder and read as EN4's J-b1 (5.9–8.9 GiB); full steps and drives in 100-frame segments, recomputed, ≈ 0.3 GiB transient (the surrogate's backward recomputes Ψ̃ in the same segment); the read's activations ≈ 0.3 GiB; ring, record-rate cache and window ≈ 0.16 GiB. **Allocated ≈ 6.7–9.8 GiB; reserved ≤ 11.3; headroom ≥ 12.7 GiB with a display.** Fallback: 50-frame segments (+≈ 4 % time).
- **With acts, per-frame loop (L = 1, `ckpt_every = 50`):** 12 segment boundaries per chunk, each ring + K, V + record rates ≈ 45 MB at B = 64 (≈ 0.54 GiB); one 50-frame segment's activations recomputed ≈ 0.2 GiB; the decoder per segment ≈ 0.5–0.75 GiB; the window recompute ≈ 0.3 GiB. **Allocated ≈ 2–3.5 GiB; reserved ≤ 4.0; headroom ≥ 18 GiB with a display.**
- **Two-pass variant:** pass 1 no-grad ≈ 1 GiB; pass 2 as chunk-batched (≥ 12.7 GiB headroom).

---

## 12. Comparison with existing operations

- **Attention.** (3·r) is softmax attention over the last minute with an additive, non-negative, state-dependent logit bias per item (ALiBi-like in form). New in ES2: **the bias for item i is the decrease of a convex drive under the carried state's own transition operator, run on the item's input**: D(ĥ) − D(𝒮_{τ_c}(ĥ; item i)), ramped. No attention layer computes a per-key bias by applying the model's own state update to the key's content; and none guarantees that the bias is exactly zero for every key whenever the state is past a learned level, at most a state functional, rising in what an item fills and falling in what it drains. A transformer could learn a bias like this on its training distribution; nothing would make it vanish exactly.
- **State-space models (S4, Mamba).** (1·h) is a diagonal selective SSM with zero-order hold (A = −(k + ℓ), Bx = k), boxed in (0, 1) and exact over any clocked Δ, including the gap sub-step. The recurrence is not new. What is new is that **its transition is evaluated on remembered inputs** to value them, a one-step "what would this item do to me" rollout of the SSM itself, without a separate world model.
- **Linear attention and fast weights** (DeltaNet, GDN, TTT, Titans). No outer-product memory, no test-time write; the ring is FIFO and holds one minute. Those operations have no level past which their memory stops mattering, and no tie between what an item is worth and what it would do to a carried state.
- **Gated cells (LSTM, GRU).** The body step is a GRU-like convex update whose gate and candidate are exact in clocked time, read no h (I23), and whose candidate (both rates) is reused to price memories.
- **Memory networks (NTM, DNC).** No learned addressing, write or allocation; recall is content plus need. ES2 cannot do what DNC's allocation does.
- **Kalman and Bayesian fast weights (v10's map).** No uncertainty over memories. A stand-alone family beside the map.
- **Homeostatic RL (Keramati and Gutkin 2014; Yoshida, Sprekeler and Gutkin 2025).** The drive and drive reduction are theirs (n > m > 1). ES2 uses drive reduction of a learned, state-dependent outcome only as the value of recalled moments inside one read; no reward, return, policy or discount exists. Its outcome now is the body's own step with intake and load, which is closer to their K (a net change of the internal state) than ER1's intake-only outcome.
- **Special cases, exactly by flags:** β = 0, a one-minute causal attention plus a decoder (the twin; its body untrained); `incentive = intake`, ER1 (with the nest test of I-14); `incentive = linear`, Keramati and Gutkin's first-order form with the net outcome, tied; EN4's J-b1 is not a special case (its gate and need-only query differ), and ES2 is not a special case of EN4.
- **Joins (for the critics; each three lines):** J-allo-a (§6). Need-conditioned replay with this body is ES5's slot; the step operator 𝒮 is available there unchanged, and the refusal of a need-biased selection (the deficit selecting what is written) is ES5's to state. ER1's incentive as a bias on another family's read stays refused (it needs the body line: four lines beside a two-line host).

---

## 13. Settings rows ([P-ES2] column for v10.4's table; nothing decided; no default labelled as chosen)

(n.r. = not representable; n.s. = not separable. Every n.r./n.s. cell is not drawn on this slot and is printed as such.)

| Switch | [P-ES2] (`family = allo`, full step) |
|---|---|
| **No-place list** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates, v16's further rows) | no place (`rows.no_place`). Beside `bond.any`, as context: no variable is named; any of his channels may become a satisfier or a load of some variable by learning; whether a variable comes to be filled mainly through his half is reported by `allo.his_share`, read by nothing; P1–P3′ bound its pull exactly as any other's |
| **`attn.feeds`** | no place. His channels reach k and ℓ only through R. Were a variable filled by his attention alone, the place for this switch would be a mask on the his-half of MLP_k's input; not written; no level |
| **`seek.forecast`**; L27's handle note | no place; no act is chosen by any estimate; "on" not representable; the direct effect not computed. Routes O8-1 (ER1-1, realised class, labelled verbatim §5.2), O8-2, O8-3, O8-4, guarded; the drive-gradient fence for every join (§5.3); certificate (a) on `draw_to_his` = ∅ by type (I-4) |
| **ϑ_N** | **site: the ring record of the moment her act produced, live with the acts adder on v10.4's twin draw**; argument exactly 0 when her seat was satiated at the act's frame and without acts; the record's price follows the subtracted record; levels drawn per stream as v16/v18, never pooled; comonotone label; independent-draw sensitivity printed; proxy on Seamless; her body outside the switch; **no level chosen**; "no effect" label on any set without the acts adder |
| **`own.time`** (absence flow {moves; only fades}) | body: both, settable live through Δt^b and the gap sub-step; stopped with "moves" equals "only fades" for the body. **Label: "after an absence her recall still holds the last minute before it, whatever the absence flow; only the body moves or fades"** |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | full: every record dead, body not drained, destination independent of the pull; **his-only: (i) n.r., not drawn, or (ii) `his_half_mask` (his halves masked, caches recomputed, h• to rest balance; her halves and body kept), both offered, none chosen**; no reset at a new partner; `partner_maps` no input slot |
| **The joint (pull, floor) row** | neither reaches h or the ring; all four cells definable and give the same state; n.s., printed per cell, never pooled; a life is born at the rest balance whatever the pull |
| **`omission.stings`** | n.r.: no expectation of his changes is held; a stretch without satisfiers lets load act, which is neither a timed mark nor his non-arrival |
| **The singular evening; `keep_singular`; keep criterion** | `reader_only`; levels n.s.; `keep_singular` n.r. **G5 line:** "at any level, one moment is one record of at most 601 in a softmax, its logit shifted by need by at most β_jΨ(ĥ); one frame moves each body variable by at most 18.1 % of its distance to balance" |
| **G1–G5; H1–H3** | G1 met at "off"; G2–G4 per `p3_form`, never pooled; G5 above. H1: the rates read the present frame (logged); H2: the floor does not reach; H3 n.r. |
| **Erasing or overlaying; `cause_birth`, `write_depth`** | erase only (FIFO; relaxation); overlay n.r.; `cause_birth`, `write_depth` no place |
| **`ache.ages`** | no place (the drive reads the present and anticipated state; records carry no age) |
| **K4, readings, K4b; K9/Q36; `send_snippets`; habit exponents** | K4 met at (0.4, 0.2, 0.4), word clause at factor 1, `k4mask` before R, m from `k4_write` on both seats; the rest no place (Ψ's (4, 2) are innate form) |
| **The permanence floor; the prior pull** | do not reach this state (labelled); no level chosen |
| **Principle 3** | `strong` live: his raw values reach no rate, record, h•, s• or read except through R (`guard.allo_p3`); D19 n/a (no keep reader); `complete` = `strong` for the state; `weak` booked beside; seat symmetry priced apart (`R.recon_own`) |
| **Engineering (never Rule A, never a level)** | r_lo, r_b, ξ_max, β_s, the alive thresholds A1–A4, λ_b's rule and Adam ε, segment sizes, `ckpt_every`, W = 600, L_b = 3,000, the two-pass choice |
| **Rule-A arms (gate scale, held-out L_pred, cell by cell)** | `incentive` ∈ {`full_step` (main), `intake`, `linear`, `untied`} |

---

## 14. Ingredients, and what was left out

**Used** (with their X-file sources, as ER1 cited them): the bounded two-rate body, log-space rates, birth reset, absence clock, window buffer and alive checks (EN4; X2 I25, X3 B7); the deficit only at read time and the carried state never reading it (X2 I23); need may key a read, never shift a mean (X3 D6), as a non-negative logit bias; her own acts typed by a need-free twin (X2 I24; ϑ_N as the operator's level, EL3–EN3); one law for both seats and him read through her body map (X3 A8, A9; X1 R1; EN2/EN4's R†∘R); multi-horizon forecasting as the only objective (X1 T1; X3 D1); records recomputed under the current encoder in training, cached live (X3 A7). From the field: Keramati and Gutkin's drive and drive reduction (their Eqs. 1, 2, 10, 13) with the outcome now the net change under the body's own law; Sterling's anticipatory regulation (τ_a); Zhang, Berridge et al.'s fresh incentive computation with a firewall (records written once, worth recomputed at every read). From the ER critics: the full-step outcome (CCER1), the zero-safe drive, the surrogate and the body group (CCER2), the probe, the lived-records guard and the fence (CCER3).

**Left out, deliberately:** any reward, return, policy, value function or discount; any loss on the body or the drive; the two-sided drive; EN4's precision gate; per-need modular values; any named variable, physiological target or channel assigned to a variable; any decay of records by age; any keep-flag reading; any partner index; any reader of the direct effect; concavity as a claim (dropped with the full step); ER1's gradient leak (replaced by the surrogate).

---

## 15. Ablation predictions (written before any run; not evidence)

1. **Satiated frames carry no need effect** (P1 exact): any gain over the twin sits on frames with Ψ > 0.
2. **`intake` against the main line:** if load in the record's value matters, the difference concentrates on unsatiated frames whose recalled minute holds records with large intake and larger load (h*_i < ĥ on a deficit coordinate), where `intake` over-weights them; if none appears there, the data do not use it, and that is printed.
3. **`linear` against the main line:** if saturation matters, the difference sits where recalled records have large net outcomes.
4. **`untied` against the main line:** if the tie matters, `untied` loses most on records whose keys resemble satisfiers but whose step would not lower the drive.
5. **n = 4 against 16:** a few regulated balances saturate by n ≈ 4–8 with A1 met; a generic latent would keep improving with n.
6. **His modelled body off** (β on his target zero): the loss on his forecast rises only where his modelled body is unsatiated.
7. **ϑ_N with acts** (gate scale, proxy): differences between levels in later recall weights are zero on frames where she was satiated when acting (P1).
8. **The surrogate:** with it off (exact backward) the share of variables failing A1 above 99 % is at least as large as with it on.

---

## 16. What could reach Claude

Nothing. No line, state, incentive, record, read, level, probe, alive report or log produces text or enters a prompt; no body value, drive, his-share or label is shown to Claude (Principle 4). How the body might change how Claude processes is not opened here. **No fixed text for Claude is proposed.** `send_snippets`, K9 and Q36 stay undecided.

---

## 17. Left open

- Whether any satiable variable is learned on real streams (the alive conditions decide what is printed, not what is claimed).
- Whether `full_step` or `intake` is kept (Rule A at gate scale).
- Whether ER1-1 sits inside `seek.forecast`'s "off": registered in the realised class with CCER3's label; nothing decided.
- v10.4's acceptance of the leaf typing (I-4); until then [P-ES2]'s acts run at gate scale only, with the declaration printed.
- The two-pass variant's speed, and every κ̂ and memory figure, until phase 0a measures them.
- Whether the ring should be longer than a minute (`ring_stride = 10` at gate scale only).

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
