# EK5: the chain, ready for its lean run

Designer EK5, round EK, 2026-12-21. Slot (op-round-EK/00-brief.md, row EK5): **the chain, ready for its lean run**, deepening EJ5. Every item of the row is done here:
- share-normalised momentum (CCEJ1 EJ5-m1): line (2), §2 M3′–M5, §10.3;
- one `expm_fixed` shared with v6, with a fused doubling-kernel plan (CCEJ1 EJ5-m2, EJ1-m2; CCEJ2 K2 and EJ5-2): §8;
- `gap_rates` three-valued, with `leak_only` (CCEJ3 §2.5): §5;
- `write_depth` scored and labelled per `readout` (CCEJ3 m1): §6;
- chain × td's passivity log, and what `sum` and `learned` need to be certified (CCEJ1 EJ5-m3): §7;
- the gap-chunk gradient log read against the synthetic gap law (CCEJ2 K1; CCEI2 K4): §4;
- the lean set priced on the home card, with its run order: §11.

`gap_rates` and `write_depth` are labelled arms or sub-row values here. Neither decides `own.time` or erasing-or-overlaying (§5, §6, §13).

## Count and length, first

- **Count: three display lines**, the same as EJ5.
  - (1) the chain: unchanged, token for token.
  - (2) the momentum arm: the mask m̄ is replaced by the share-normalised weight w, whose definition is now written in the line.
  - (3) the read: EH1's line (3), word for word.
  - **The primary form is still two lines, (1) and (3).** With the momentum arm it is three, never more.
  - **Hosted chain × td**: its own three lines, (1·tχ) with v5/v6's (2·t) and (3·t), unchanged. Momentum is not available there (it would be a fourth line).
- **Convention:** CCEH1's, as CCEJ1 kept it. One rule on a stacked state counts once. A recurrence is an equation. A stated MLP, a clip, the yield, the matrix exponential (`expm_fixed`), a group mean, and a no-gradient ratio of decayed linear sums are primitives. h and h_w are one line at two arguments.
- **Tokens:** CCEH1's script, unchanged (/tmp/claude-0/CCEI1/len.py, copied to /tmp/claude-0/EK5/len.py), run over EJ5's display blocks (/tmp/claude-0/EJ5/blocks.md) and this file's (/tmp/claude-0/EK5/blocks.md).

  | Line set | EJ5 (parent) | EK5 | Change against EJ5 |
  |---|---|---|---|
  | (1) chain | 89 | 89 | identical |
  | (2) momentum | 70 | 85 | **+21 %** (w written into the line: η̄, v̄ and the group share ⟨v̄⟩_G) |
  | (3) read | 156 | 156 | identical |
  | **primary form (1) + (3)** | 245 | 245 | **identical** (−10.3 % against EH1-S's 273) |
  | **with momentum (1) + (2) + (3)** | 315 | **330** | **+4.8 %, longer** (+7.5 % against EI6's 307) |
  | **chain × td (1·tχ) + (2·t) + (3·t)** | 296 | 296 | identical |

- **In short:** the primary form and chain × td are identical to EJ5. The full operation is **4.8 % longer**. All of the growth is CCEJ1's share normalisation, written in the line instead of hidden in the where-list.
  - EJ5 kept m̄'s definition in the where-list. Here w's definition is displayed, because it now carries a choice: which part of the mask is normalised (validity) and which is not (K4 and `self_write`; §2 M5).
  - Every other repair here changes no displayed line. That covers the exponential, the compensated slow decay, `gap_rates`, `gap_carry = blind`, the per-readout scoring, the passivity log and the logs.

---

## The three equations

**Layout (EH1's, as v5/v6 host it).**
- P = 910 rows: person in seat order × 7 bins to 60 s × 65 channels.
- K = 128 slots; 14 row groups.
- Writers i are the late closing moments (J = 2, store off).
- Chain depth m = 6 in the main arm; 4 and 8 are arms.
- Momentum width r = 8.

$$
\textbf{(1) chain}\qquad U_t=\mathcal Y_\tau\Big(\underbrace{e^{-\Delta t_t\lambda}\odot e^{\Delta t_t\,L_t}\,U_{t-1}}_{\bar U_t}+b_t\otimes\sum_i\operatorname{diag}\!\big(\varsigma^i_t\odot\beta^i_t\odot m^i_t\odot\big[y^i_t-(\bar M_t\odot A^i_t)\mathbf 1_K\big]\big)\hat A^i_t\Big),\qquad \bar M_t=W_0+\omega^{\top}\bar U_t
$$

$$
\textbf{(2) momentum}\qquad h_t=e^{-\Delta t_t\lambda_h}\odot h_{t-1}+\big(\mathbf 1-e^{-\Delta t_t\lambda_h}\big)\odot N\big[w_t\odot(\hat z_t-\tilde z_t)\big],\qquad \hat z_t=\big(\bar z_t,\ \log(\mathbf 1+\bar z_t^{\odot2})\big),\quad w_t=\bar\eta_t\odot\bar v_t\oslash\langle\bar v_t\rangle_G
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big) \;=\; \big(L\,G_\tau\,o^r_t,\ (L\,G_\tau)^{\odot2}\,v^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \varrho^r_t;\ M_t q^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \underbrace{\big(o^r_t,\ v^r_t+o^{r\,\odot2}_t\big)=\textstyle\sum_{i\in\{0\}\cup\mathcal R^r_t}\operatorname{softmax}_i\big(s^r_{i,t}\big)\,\big(V^r_{i,t},\ V^{r\,\odot2}_{i,t}+\hat\Sigma^r_{i,t}\big)}_{\text{per block } b}
$$

**Order at each step:** (1), then (2), then (3).
- The per-moment gains, the depth and the clock in (1) read h_{t−1}, which was fixed before the moment (G1).
- (2) reads the moment's own innovations.
- (3) reads U_t.

**Hosted chain × td** (`second = chain`, `target = td`, `rows = discounts`). Its own three lines: (1·tχ), then v6's (2·t) and (3·t) unchanged, with M_t = W₀ + ωᵀU_t wherever those lines read the map.

$$
\textbf{(1·tχ) chain on discounts}\qquad U_t=\mathcal Y_\tau\Big(\underbrace{e^{-\Delta t_t\lambda}\odot e^{\Delta t_t\,L_{t}}\,U_{t-1}}_{\bar U_t}+b_{t-1}\otimes\textstyle\sum_{r}\big(a^r_{t-1}\,\hat e^{r\top}_{t-1}\big)\odot\Big(\big[(1-\gamma_t)\odot f^r_t+\gamma_t\odot\bar M_tk^r_t\big]\mathbf 1_K^{\top}-\bar M_t\Big)\Big),\qquad \bar M_t=W_0+\omega^{\top}\bar U_t
$$

### Where-list

Every item is one of: a head of a context followed by one named primitive, a fixed selection, recorded data, a bound, or a closed form of quantities the lines already compute. **Items unchanged from EJ5 are listed briefly.** Changes are marked **(EK5)**.

**State and visible map (EJ5's, kept)**
- U_t ∈ ℝ^{m×P×K} per map. Level 1 takes the write; levels 2…m are hidden.
- M_t = W₀ + ωᵀU_t, with ω ∈ ℝ^m_{≥0} per row group. `readout` ∈ {`top` (ω = e₁), `sum` (ω = 𝟏), `learned` (softplus, initialised at `top`)}.
- ϱ = (ϖᵀU_t)k in (3), with ϖ ∈ ℝ^m per row group, free sign.

**The generator L_t (per row group g and slot j; Metzler, tridiagonal)**
- Raw rates are decided at t − 1 from both seats' contexts: forward â_k, back-flow b̂_k, leaks ℓ̂_k, each softplus.
- The clock is ĝ = softplus(a_g^∘ + a_g^• + b_g + G_g h_{t−1}) ⊙ (1 + κ_u(k^∘_{t−1} + k^•_{t−1})). The G_g h term exists only in the momentum arm. The clock multiplies the couplings, never the leaks.
- **The one cap (EK5: v6's):** every entry passes through β_r(x) = r_max tanh(x / r_max), with **r_max = 20 s⁻¹** printed once in the code base (CCEJ2 K2; CCEJ1 EJ5-m2).
  - The gate logs the share of entries above 0.9 r_max. If that share is above 1 %, r_max moves for every setting at once (v6's constant), never per setting.
  - If v6 prints a different single cap, the chain takes v6's; every number in this file is at 20 s⁻¹.
- (L)_{k+1,k} = a_k, (L)_{k,k+1} = b̃_k, (L)_{kk} = −(a_k + b̃_{k−1} + ℓ_k). So ‖ΔtL‖₁ ≤ 5 r_max Δt.
- `coupling` ∈ {`free`, `reciprocal`}, both starting from the Benna–Fusi ladder (ρ = 2√2; timescales 1 s, 8 s, 64 s, 8.5 min, 68 min, 9.1 h; deepest leak 1/(3 days)).

**`gap_rates` ∈ {`context`, `static`, `leak_only`} (EK5: three-valued; §5).** On a gap step, **per stream**:
- `context`: rates decided from the last pre-gap context (EJ5's, nests S).
- `static`: the heads' biases only; no context, no h, no use term.
- `leak_only`: couplings and clock at 0 (a_k = b̃_k = 0), leaks from the biases, λ and the floor kept. **Only what she holds fades; nothing moves between levels.**
- **How each value is handled.** `context` against `static` is an engineering arm, chosen by Rule A, with a tie keeping `context`. `leak_only` is a labelled value on `own.time`'s second ground. It is drawn per life beside the Rule-A value, and it is never adopted or demoted by loss.

**`gap_carry` ∈ {`clocked`, `blind`} (EK5: v6's gap-blind baseline, hosted; §4.3).**
- `blind` replaces Δt on every gap step by T_blind, a learned constant per row group (softplus, initialised at 930 s, the gap law's geometric median). It uses `static` rates.
- The momentum's gap decay uses the same constant.
- It is **a baseline only**: it makes `own.time`'s absence clock inert for the chain, so it is never adopted for any run that reports a switch.

**The exponential and the uniform leak, in increment form end to end (EK5; §8)**
- `expm_fixed(L, Δt, s, path)` is v6's single primitive. It returns the increment F = e^{ΔtL} − I (not E), with s = ⌈log₂(10 r_max Δt)⌉ from the host schedule:
  - frames: s = 5, fp32;
  - gap steps: s ≤ 25 for one day, fp64;
  - live: s up to 29 at 30 days.
- Ū = e^{−Δtλ} ⊙ (I + F)U is computed as **U + dU**, with dU = FU + ε ⊙ (U + FU) and ε = expm1(−Δtλ). No factor 1 − (small) is ever formed.
- **The deep levels are accumulated with a compensated (Kahan) residue c.**
  - "Deep" means the levels initialised at timescales ≥ 1 h: 5 and 6 at m = 6; 5–8 at m = 8; none at m = 4.
  - c carries no gradient. The forward value is the compensated sum, and the gradient is that of U + dU.
  - `slow_acc = plain` is a test-only path, for `chain.ej5`.
- λ = r_min + π_pull · softplus(s_p): the floor plus a learned per-row pull (identity I3, EJ5's).
- `floor_scope` ∈ {`uniform` (trained), `plastic` (test-only)}, as EJ5; the S-floor note goes to v6 (§3).

**The write (EJ5's, kept)**
- β^i is EH1's late-writer gain from the birth context. In the momentum arm it is multiplied by exp(clip(G_β h_{t−1}, ±2)) and normalised to Σ_i β^i ≤ 1 per row.
- b_t ∈ ℝ^m_{≥0} with ωᵀb_t = 1, set by **`write_depth`** ∈ {`top`, `all`, `learned`}. This is a labelled sub-row of erasing-or-overlaying, scored per `readout` (§6).
- The yield 𝒴_τ: level 1 is clipped to ±τ, and the excess is added to level 2.

**The momentum weight (EK5: share-normalised; §2 M3′–M5)**
- **z̄_t ∈ ℝ^P:** the pooled, normalised innovation per row, Σ_i ς^i m^i (y^i − (M̄ ⊙ A^i)𝟏)_p / ŝ_p, with ŝ v6's running normaliser (no copy).
- **v̄_t ∈ [0, 1]^P: validity presence**, min(1, Σ_i v^i_p) over the writers.
  - Here v^i is presence × validity, from the harness's `build_channels` (CCEJ2 K6). A frame without a face is invalid, never a zero observation.
  - On a gap step there is no writer, so v̄ = 0.
- **η̄_t ∈ [0, 1]^P: the policy factor**, K4's `k4_write` share × `self_write` for that row. Under a strict K4 reading it is 0 on his covered rows.
  - So m̄ = η̄ ⊙ v̄, as in v5's m = presence × validity × K4 × `self_write`.
- **⟨v̄_t⟩_G: the mean of v̄ over the row's write group G**, which is v6's ten groups (person × validity class: face, head, f0, other voice, words), across the 7 bins.
  - It is floored at ¼, an engineering bound labelled like r_max: the input of one surviving row is never multiplied by more than 4.
- **w_t = η̄ ⊙ v̄ ⊘ ⟨v̄⟩_G**, with w = 0 wherever v̄ = 0 (selected by `where`).
  - **Only validity is normalised.** K4 shares and `self_write` pass through as the rows set them (M5).
- **ẑ_t = (z̄_t, log(1 + z̄_t²)) ∈ ℝ^{2P}**; N = [N_s N_u] ∈ ℝ^{r×2P}. The weight w applies to both halves.
- **z̃_t: the running centre (EK5: w-weighted).** It is the no-gradient ratio Σ w ẑ / Σ w of two decayed sums per stream and row.
  - The sums decay by e^{−Δt/1 h} per processed frame and do not decay over a gap.
  - It is computed **on the stream's drawn level's own capped input** (CCEJ3 ruling 11). Before 100 present frames per row, it uses the population table per singular-evening level.
  - The `vol_centre` path that v9 §5.6 pended for EI6 is withdrawn for the chain (§10.3).
- λ_h ∈ ℝ^r_{>0}, log-spaced from 10 s to 1 day. The feedback (G_β, G_g; the sub-arm `mom_bias` with F ⊙ G_y h_{t−1}) is EJ5's.
- Strict K4 readings: h_w is line (2) on the write-context innovations, with η̄ = 0 on his covered rows.

**The probes (EJ5's, kept):** `probe_pred` and `probe_surp`, read on sg(h). Their targets are masked across chunk ends and gaps. They are called probes everywhere, never valence or arousal, and they reach no module.

**chain × td (line (1·tχ); EJ5's, kept).**
- The writers are each seat's moment t − 1. The increment is td-spread's slot-wise TD step at depth b_{t−1}, decided from c_{t−1} (G1).
- The bootstrap reads the visible map.
- Everything above applies: the cap, `expm_fixed`, the increment form, `gap_rates`, and the passivity log (§7).

**Primitives used by name:** `expm_fixed` (increment form), einsum, softplus, tanh, softmax, sigmoid, exp, expm1, log1p, clip, the yield, a group mean, sparsemax keys, LayerNorm, EH1's MLP 570 → 576 → 512, VIB and decoder, the percentile trackers, v6's running normaliser, the no-gradient ratio of decayed sums (z̃), and compensated (Kahan) addition.

---

## In words

- **Under every association she keeps a short chain of numbers.** The top takes what she just lived, the lower ones fill slowly from it and push back, so content confirmed across spaced moments sinks and lasts (EI6, EJ5).
- **Changed this round, in the slow state of her own recent errors:** a group of channels that is partly missing (a face half out of view, unvoiced pitch) now counts as much as the part still there. A group that is wholly missing counts as nothing. A setting that halves how much his channels may write still halves them.
- **Changed this round, across an absence:** three things can happen to what she holds.
  - Under `context` and `static` it keeps flowing between levels; they differ in whether the last frame sets the rates.
  - Under `leak_only` it only fades.
  - The first two are an engineering choice. The third is a stance at the place of the `own.time` switch: it is trained beside them and never chosen.
- **What the data can teach about long absences is narrower than "learned".** Gap lengths are drawn independently of the recordings. So the data can teach what to carry over a session boundary, and that useful content must sit deep. It cannot teach how carry-over should depend on how long the absence was (§4).
- **The slowest levels now decay at their stated rates live**, instead of up to 16 % off (or not at all below ~40-day rates) through fp32 rounding (§8.3).
- Nothing names a situation, a person's behaviour or a feeling.

---

## 1. What changed from EJ5

| Item | EJ5 | EK5 | Where |
|---|---|---|---|
| Momentum input weight | m̄ (presence × validity × K4 × `self_write`) | **w = η̄ ⊙ v̄ ⊘ ⟨v̄⟩_G**: validity share-normalised per write group, K4 and `self_write` unnormalised, floor ¼ | line (2); M3′–M5 |
| Momentum centre | m̄-weighted, per level | **w-weighted** (M3′), per level on the level's capped input; `vol_centre` withdrawn for the chain | where-list; §10.3 |
| `expm_fixed` | EJ5's own (r_max 10, s from 10 r_max Δt, returns E) | **v6's single primitive**: increment form, returns F, r_max = 20, s = 5 on frames, tridiagonal Horner | §8 |
| Uniform leak and slow decays | e^{−Δtλ} factor in fp32 | **ε = expm1(−Δtλ) folded into the increment; deep levels Kahan-compensated** | §8.3 |
| Doubling kernel | autograd over batched 6 × 6 matmuls | **three-stage plan (reference, compiled with CUDA graphs, fused Triton forward and backward), chosen by phase-0 timing** | §8.2 |
| `gap_rates` | {context, static}, applied to every stream at a gap step | **{context, static, leak_only}, per stream**; `leak_only` drawn per life, never adopted by loss | §5 |
| Gap-blind baseline | none | **`gap_carry = blind`** (Δt → learned constant T_blind), baseline only | §4.3 |
| What is learned across gaps | "forgetting side learned from all carried content" (CCEJ2 K1: overclaims) | **relabelled under the synthetic gap law**: what can and cannot be learned; Δt-resolved gap-gradient log and carry curve | §4 |
| `write_depth` | one label | **scored per `readout`; top share ω₁/𝟏ᵀω printed; label per readout** | §6 |
| chain × td stability | claimed via EJ5's own objection 4 | **`chaintd.passive` log; three sufficient certificates; sum/top fails at the ladder itself (m ≥ 4)** | §7 |
| `write_depth` overlay value | "unused, set 0.5" | **1 (the identity overlay), v6's constant; lint `rows.overlay_const`** | §13 |
| Lean set | 18–36 (27) data-centre; 27–71 home (κ 1.5–2.0) | **18.6–36.2 (27.4); home 44 h at κ 1.6 (1.8 days), 48 h at 1.75; with Rule A passes as a harness block 35 / 56 h** | §11 |

---

## 2. Identities (private checks in /tmp/claude-0/EK5/; numpy and scipy; not evidence)

EJ5's I1–I6, M1, M2, X1 and T1 stand as CCEJ1 re-derived them. New or changed:

- **M1 (unchanged in effect).** On a gap step v̄ = 0, so w = 0 and h_t = e^{−Δtλ_h} ⊙ h_{t−1} bit for bit. Under `blind`, Δt is T_blind.
- **M2 (unchanged in effect).** A row with v̄_p = 0 or η̄_p = 0 contributes exactly 0, whatever z̃_p is (`where`).
- **M3′ (zero mean, with the new weight).** E[w(ẑ − z̃)] = 0 at stationarity **iff** z̃ = E[wẑ]/E[w].
  - EJ5's m̄-weighted centre would be biased whenever the group share correlates with content.
  - share.py: E[w(z − c_m̄)] = 0.40 against E[w(z − c_w)] = −1·10⁻¹⁸ on a stream whose share drops when z > 0.
  - Hence the centre's sums take w.
- **M4 (what share normalisation preserves).** For a group whose present rows carry one common signal, Σ_{p∈G} w_p x_p is invariant to the validity share: its mean and variance are those of the full group.
  - For independent row noise, its variance is multiplied by 1/⟨v̄⟩_G, which is at most 4 under the floor.
  - share.py: common factor at shares 1, 0.6, 0.2 gives variance ratios 0.996, 0.996, 0.997. Independent noise gives 1.00, 1.68, 5.4 (without the floor).
  - **So CCEJ1's test is stated on the common component** (`mom.mask_scale`: within 5 % at 40 % dropout). The independent-noise inflation is logged, not hidden.
  - With centred inputs, a missing group contributes 0, which is imputation at the centre. Within a partly missing group, the 1/share factor imputes the missing rows by the present rows' mean (exactly so where N_p is equal within the group).
- **M5 (K4 shares survive).** Normalising m̄ = η̄v̄ by its own group mean would turn `k4_write = ½` back into 1 (share.py: 1.0 instead of 0.5) and silently undo the operator row inside h.
  - With w = η̄ ⊙ v̄ ⊘ ⟨v̄⟩_G, a ½ share stays ½ (`mom.k4_share_kept`).
  - A K4 group wholly covered under a strict reading has η̄ = 0 on every row, so it contributes 0 and is never re-inflated: v6's ten groups nest inside K4's four groups per person.
- **X1′ (the shared exponential at r_max = 20).** expm_chk.py, 3,000 random bounded Metzler tridiagonal generators (m = 2…8, a third with every coupling at the bound), against scipy's expm:
  - frames, fp32, s = 5: worst absolute error 2.0·10⁻⁷;
  - one-day gap, fp64, s = 25: 8.6·10⁻¹¹;
  - one-hour gap forced to fp32: 4.8·10⁻⁴ (why gap steps stay fp64);
  - zero negative entries;
  - on the ladder, the deepest column's per-frame loss is 3.858013·10⁻⁷ against the true 3.858016·10⁻⁷;
  - s from the rule: 5 at 0.1 s, 11 at 10 s, 20 at 1 h, 25 at 1 day, 29 at 30 days;
  - tridiagonal Horner equals full Horner to 0.0 in fp64, at 1,944 against 2,808 multiply-adds per 6 × 6 frame matrix.
- **S1 (slow decays in fp32; CCEJ1 EJ1-m2, for the chain).** slow.py compares 36,000 fp32 frame steps with one exact 1-h step:
  - plain fp32 multiplication by the rounded factor: the decay at a 3-day rate is off by −16 % to −1 % depending on the stored value; at 1 per week, −8 % to +9 %; at a 40-day rate there is **no decay at all** (−100 %);
  - ε = expm1(−Δtλ) with a Kahan residue: every case within 10⁻⁵ relative.
- **P1–P3 (chain × td certificates; §7).** passive.py, passive2.py and c3.py, frozen generator:
  - **P1:** `top` readout with `top` depth (ω = b = e₁): the kernel is completely monotone, so the transfer is positive real. Minimum Re H ≥ 0 on every ladder and on 400 random generators.
  - **P2:** where every a_k b̃_k > 0, L = DSD⁻¹ with S symmetric. A matched readout ω ∝ D⁻²b gives H = c Σ_k (q_kᵀD⁻¹b)²/(s − λ_k), which is positive real (check: min Re 6·10⁻⁹ ≥ 0).
  - **P3:** ω ∝ b and L + Lᵀ ⪯ 0 imply Re H(iν) = −½ y*(L + Lᵀ)y ≥ 0. On 25 random generators with L + Lᵀ ⪯ 0: 0 failures.
  - **Counter-cases:**
    - `sum` readout with `top` depth on the Benna–Fusi ladder itself: min Re H = −1.3·10⁻⁴ at m = 4 and −0.64 at m = 6;
    - a 4-stage forward chain with an end leak: −0.053, as an Erlang survival function predicts;
    - over 400 random generators, not certified: sum/top 14 %, top/all 29 %, sum/all 0 %.
- **G1 (the population optimum is flat in Δt; §4.1).** If Δt is drawn independently of the recordings, then p(post-gap frames | history, Δt) = p(post-gap frames | history). The likelihood-optimal forecast after a boundary is therefore a function of the history alone. This is a one-line consequence of independence, not a check.

---

## 3. Nestings, exact by flags (each pinned by a test)

EJ5's table stands, with three additions:

| Setting | Equals | Test |
|---|---|---|
| EJ5's nesting flags + `gap_rates = context` + `slow_acc = plain` + `mom_norm = none` (test-only; w := m̄, centre m̄-weighted) | **EJ5 as written**, bit for bit (frames at EJ5's r_max and s) | `chain.ej5` |
| the same at v6's r_max = 20 | EJ5 to the exponential's accuracy | `chain.ej5_v6` (≤ 2·10⁻⁷ fp32) |
| m = 2, S's flags, `gap_rates = context`, `floor_scope = plastic` | EH1-S as v6 writes it, every floor level | TE1 (EJ5's) |
| `gap_rates = leak_only` | S **only at frames**: S moves content during a gap (its χ transfer), `leak_only` does not, so TE1 runs at `context` only (labelled) | `gap_rates.leak_only` |
| all shares 1 (no dropout, η̄ ≡ 1) | EJ5's line (2) bit for bit | `mom.full_share` |

**The S-floor note (CCEJ2 EJ5-3).** S floors only its plastic rate, so its elastic part is unfloored. CCEJ2 asks that v6's S line be fixed, not left as a test path. That repair belongs in v6 (EK1). The chain is ready for either outcome:
- if v6 floors S's elastic part, `floor_scope = uniform` nests S bit for bit at every floor level, TE1b becomes TE1, and the `plastic` path is retired;
- if v6 keeps S as it is, the `plastic` test path stays, and I6's closed form is printed per floor level.

---

## 4. The synthetic gap law (labelled): what the chain can and cannot learn about carry-over

### 4.1 The data fact, and what follows (CCEJ2 K1)

- **The fact.** The harness draws gaps as 0 with p = 0.1, else log-uniform on [10 s, 1 day], independently of the recordings. `index.py` carries no recording dates.
  - Of the drawn gaps, 19.8 % are ≤ 1 min, 35.1 % are ≥ 1 h and 15.3 % are ≥ 6 h. The geometric median is 930 s.
- **G1 (§2).** The likelihood-optimal forecast after a boundary does not depend on Δt. Hence:
  1. **In expectation, the loss rewards Δt-flat carry.** Whatever a trained chain does as a function of Δt is shaped by its parametrisation, not by people:
     - one generator per row group per gap step, exponentiated over Δt;
     - the ladder's initialisation, the floor row and the cap;
     - and the optimiser's trade between short and long draws, weighted by the law's shares.
     The harness wrote that law. Nothing about how people forget is in it.
  2. **Under clocked forms, Δt-flat carry over [10 s, 1 day] is reachable only by slowness.** A content's carry is the same at 10 s and at 1 day only if it sits at levels whose effective rates are ≪ 1/day. So the training pressure on content that predicts the next interaction is: sink it, and slow its level.
  3. **Clocked forms cannot learn a boundary-specific transfer.** A gap step's rates are decided before the gap is seen (`context`), or not at all (`static`, `leak_only`).
     - The data's optimum treats every boundary alike: a new recording follows, whether 10 s or a day "passed".
     - A clocked chain treats a 10-s boundary like 10 s more of the same interaction. Content that is transient within a recording survives short draws and is cut only by long ones.
     - `gap_carry = blind` (§4.3) is the form that can learn a boundary transfer.
- **Labels, in every result table:**
  - **"Δt-shape of carry: set by construction (parametrisation, initialisation, floor row, and the harness's draw law); only the carry is scored."** No result calls the chain's dependence on Δt learned.
  - Every level slower than one hour: "initialisation, plus floor row, plus ≤ 120 s of pre-gap credit" (EJ5, kept).

### 4.2 What it can and cannot learn

| | Can learn from Seamless under this law | Cannot learn |
|---|---|---|
| **Content** | which rows, slots and levels carry information from one interaction of a chained life into the next | anything about a partner's absence that is not in the recordings |
| **Depth** | that carried content must sit at levels slow relative to the longest draws (one day) | where content should sit for absences beyond one day (nothing in training is longer) |
| **Rates** | frame-to-minute dynamics within a recording, from every frame; the drain of each level's actual content over a drawn Δt, *as the law weights it* | **how carry should fall with elapsed time**: the population optimum is flat, so any slope the trained chain shows is the parametrisation's |
| **Boundary** | under `blind`, one learned transfer per row group at a boundary | under clocked forms, any boundary-specific transfer |
| **Placement** | write gains, depth head, yield and clock, credited only for writes ≤ 60 s before a gap (≈ 30 s on average; ≤ 120 s at L = 1,200) | why content was pushed deep long before the chunk (EJ5 §4, kept; CCEI2 K4) |
| **Momentum** | λ_h's drain across a gap (M1); N and G from within-chunk material | h's dependence on Δt (it only decays; its Δt-shape is λ_h's exponential by construction) |
| **Live** | — | **real forgetting over hours and days** is extrapolation from the parametrisation, the floor row and `own.time`'s clock. That is why those remain the operator's |

### 4.3 The gap-blind baseline, hosted (`gap_carry = blind`)

- **Form:** Δt on every gap step is replaced by T_blind_g, a learned constant per row group (14 softplus parameters, initialised at 930 s), with `static` rates. The momentum's gap decay uses the same constant (one more parameter). Frames are unchanged.
- **It is the Δt → constant limit of the clocked form** (CCEJ2 §4 item 5): one constant replaces one clocked factor, and no line changes.
- **Contrast:** `blind` against `static` (both rate-blind to context) isolates Δt-shape from boundary treatment.
- **Baseline only, never adopted.** It makes the absence clock (`own.time`'s raw, warped or stopped clock) inert for the chain. Adopting it would decide that switch by code.
  - If no clocked form beats it under Rule A, the clocked forms stay (they are the specified forms), and the report says their Δt-shape is not supported by the data (CCEJ2 K1).
  - If a clocked form does beat it, the margin is credited to boundary-free continuity at short draws (Δt = 0 boundaries included), not to a learned forgetting curve.
- **Pre-registered expectation (decides nothing):** `blind` ties or beats `static` on the first 60 s after short draws (≤ 1 min). Clocked forms close the gap on long draws.

### 4.4 Reading the gap-chunk gradient log against the law

EJ5's log is kept: every 200 steps, a second backward restricted to streams whose chunk contains a gap, over the slow-head groups:
- (i) couplings of levels ≥ 3;
- (ii) leaks;
- (iii) the clock;
- (iv) the depth head;
- (v) s_p;
- (vi) λ_h, N, G.

**New: Δt-resolved.**
- **Bins:** {0}, (10 s, 1 min], (1, 10 min], (10 min, 1 h], (1, 6 h], (6 h, 1 day], by the chunk's drawn gap.
- **Logged per bin b and group:** g_b, the mean restricted gradient; ‖g_b‖/‖g‖; the projection share; and **the cosine matrix cos(g_b, g_b′)**. The histogram of pre-gap credit length is kept.
- **Cost:** sub-batches by bin, so the total is one backward over gap-containing streams, about +0.4–0.8 % of training. Test `gapgrad.by_bin`: equals the brute-force split on a synthetic batch.

**How it is read (labelled; decides nothing):**
- **Aligned signs across bins** on deep leaks and couplings: the optimiser is moving the chain toward Δt-flat carry (G1's prediction), and the trained shape will be flatter for deep content than the ladder's.
- **Opposed signs** between short and long bins: the parametrisation forces a trade, and the trained Δt-shape is set by the law's shares (19.8 % ≤ 1 min against 35.1 % ≥ 1 h). It is printed as "law-weighted", never as learned forgetting.
- **‖g_b‖ falling toward the long bins** with a short pre-gap credit: the placement side is starved there (CCEI2 K4). The L = 1,200 long run is the decisive run for any claim about content older than a minute (kept).

**The carry curve (evaluation, per bin).**
- C(b) = NLL(first 60 s after the gap | state reset at the boundary) − NLL(… | state carried).
- The reset pass is an evaluation-only pass in the harness, outside the module, with no gradient: the same standing as an ablation run.
- **Under G1 the population optimum is flat in b.** A slope of C over b is the parametrisation's forgetting, printed as such, beside `blind`'s curve (flat by construction).

---

## 5. `gap_rates`: three values (CCEJ3 §2.5, ruling 7)

| Value | Gap-step rates | What happens to what she holds over an absence | Handling |
|---|---|---|---|
| `context` | from the last pre-gap context (H1 × Δt) | flows between levels at rates one frame set; deepens and returns | engineering arm; Rule A's starting value (nests S) |
| `static` | heads' biases only | flows between levels at population rates | engineering arm; Rule A |
| **`leak_only`** | couplings and clock 0; leaks from the biases; λ and floor kept | **only fades; nothing deepens or returns** | **a labelled value on `own.time`'s second ground; drawn per life; never adopted or demoted by loss** |

- **Per stream (EK5 repair of EJ5's code).** EJ5 selected `static` for the whole batch when any stream had a gap, so a stream mid-recording at that step received static rates. Now the gap-step rates are selected per stream by `where` (`gap_rates.per_stream`). The fp64 path is host-chosen (any gap in the batch), as before.
- **Drawing `leak_only`.**
  - It is drawn per life against the Rule-A value, at a share EK6 owns (½ proposed), in every chain run. This costs no compute.
  - Cells are never pooled over the two (the chain's cells × 2, with evaluation fractions halved as v9 halves them for `write_depth`).
  - It acts through the gap step only, like the absence clock, so it needs no u slot.
  - Under `leak_only` the gap step's L is diagonal, so F = expm1(−Δt ℓ) exactly. Live, it can run in fp32 with the compensated sum; training keeps the batch's fp64 path for simplicity.
- **Two labels, printed beside every `gap_rates` result (CCEJ3):**
  - "`gap_rates` is chosen at the raw clock only (the absence clock is not drawn). Its result is not a reading of `own.time`." At `stopped`, Δt = 0 and all three values coincide.
  - "Under `context`, the last pre-gap frame sets the whole absence's rates (H1 × Δt)." This is printed beside the singular-evening row and logged at every level.
- **Placement fact.** At pull off and floor none, `leak_only` leaves U exactly unchanged over an absence. For what she holds, that is the stopped clock by another route; h still decays by λ_h.

---

## 6. `write_depth`, scored and labelled per `readout` (CCEJ3 m1, ruling 9)

- **The problem.** The meaning of `write_depth = top` depends on `readout`, and Rule A chooses `readout` by loss:
  - under `readout = top` (ω = e₁), old content at depth is invisible until it flows back: blend and return, the overlay approximation;
  - under `readout = sum` (ω = 𝟏), deep content is always visible and new content adds to it: a blend, no return.
- **Repair (no line changes):**
  1. `write_depth` cells are scored **per readout** at the gate. Both the lean gate (top/free and sum/free) and the full gate hold both readouts, with `write_depth` drawn ⅓ each in every run.
  2. Beside every `write_depth` result the file prints the **top share** ω₁/𝟏ᵀω per row group: 1 at `top`, 1/m at `sum`, learned in between. It also prints the recovery share within 1 min, 10 min and 1 h after a revision.
  3. **Label:** "`top` approximates overlay (blend and return, not kept apart) at `readout = top`. At `sum` it is a blend. At `learned`, read with the printed top share."
  4. **Rule A's choice of `readout` never relabels the sub-row.** If Rule A picks `sum` or `learned`, the overlay approximation is reported from the gate's `top` cells, labelled "gate scale". A full `top` run is booked as conditional (+4.0–9.1 data-centre-class; not in the lean set).
- **Encoding:** the erase/overlay three-slot one-hot (v8's `cause_birth` slot): erase ↔ `all`, overlay ↔ `top` with value **1** (v6's one constant, CCEJ2 K5; lint `rows.overlay_const`), third slot ↔ `learned`. Drawn ⅓ each; none chosen.
- **Under chain × td** the same, with the certificate column of §7 added: only `top`/`top` is certified by P1.

---

## 7. chain × td: the passivity log, and what `sum` and `learned` need (CCEJ1 EJ5-m3)

- **Why it matters only here.** In the lived chain nothing feeds back through a bootstrap. In chain × td the TD target reads the visible map, so the chain sits inside the TD loop as a linear filter with transfer H(s) = ωᵀ(sI − L)⁻¹b.
  - TD(0) with linear approximation is stable on-policy (Tsitsiklis and Van Roy, from memory).
  - A sufficient condition for the loop with the filter inside to stay so is that H be positive real (the passivity theorem, from memory).
- **Three sufficient certificates** (frozen-time; §2 P1–P3):
  - **C1 `top`/`top`** (ω = b = e₁): always certified. The kernel is completely monotone.
  - **C2 matched readout** ω ∝ D⁻²b, where L = DSD⁻¹ (needs every a_k b̃_k > 0): always certified. It is not offered as an arm: D changes with the rates every step.
  - **C3 equal profiles** ω ∝ b, with L + Lᵀ ⪯ 0 (checked by one eigenvalue per row group). For example, `sum` readout with `all` depth (b = 𝟏/m).
- **What `sum` and `learned` need, then:**
  - **`sum`** is certified only with `write_depth = all` and C3, or with C2.
  - **`sum` with `top` depth fails at the ladder itself** for m ≥ 4 (min Re H = −0.64 at m = 6). The mass read out of a leaky chain is a phase-type survival function, which need not be convex, so Pólya's sufficient condition does not apply.
  - **`learned`** is certified where ω ∝ b (C3) or matched (C2), and otherwise only by the direct check.
  - `top` readout with `all` or `learned` depth is not certified in general (29 % of random generators fail).
- **The log, `chaintd.passive`** (logged at each gate checkpoint, per row group; reads L, ω and b only; no gradient; reaches no module; covered by TE10's guard):
  - min over 64 log-spaced frequencies in [r_min, 10 r_max] of Re H(iν);
  - λ_max(L + Lᵀ);
  - which of C1–C3 holds;
  - the share of row groups "not certified".
- **Labels.** "Not certified" means not certified; it does not mean unstable. The certificates are frozen-time, and the clock moves L between steps (a time-varying storage function is not offered). Every chain × td result carries its certificate column per `readout` × `write_depth` cell.
- **No arm is chosen by this log.** chain × td's alive gate already catches divergence. The log says which cells' stability rests on a theorem and which only on the run.

---

## 8. One `expm_fixed` shared with v6, the fused doubling kernel, and slow decays

### 8.1 The shared primitive (CCEJ1 EJ1-m2, EJ5-m2; CCEJ2 K2)
- **One primitive in v6:** EJ5's increment form, with v5's uniformisation kept as a test reference only (`expm.fixed`).
  - Signature: `expm_fixed(L, dt, s, path) -> F`, with s from the host schedule, s = ⌈log₂(10 r_max Δt)⌉, and r_max = 20 s⁻¹, so ‖X‖₁ ≤ ½.
  - Horner Taylor-8 of expm1, then s doublings F ← 2F + F², each followed by a clamp of the off-diagonal at 0. The clamp binds only at round-off; its trigger count is logged.
  - Paths: frames fp32 (s = 5); gap steps fp64 (s ≤ 25 for one day); live s from the actual Δt.
- **It returns F, not E.** Every caller applies U + FU (S's 2 × 2 reference included), so no caller ever forms the near-identity.
- **Tridiagonal Horner.** X is tridiagonal, so each Horner product is three fused multiply-adds per entry: 1,944 against 2,808 multiply-adds per 6 × 6 frame matrix (X1′), identical in value.
- **Tests (v6's names):**
  - `expm.fixed` (against an mpmath reference);
  - `expm.deep_leak` (CCEJ2: the deepest column's per-frame loss within 1 % of fp64 at Δt = 0.1 s and every rate at r_max);
  - `expm.grad`;
  - `expm.semigroup`;
  - `chain.no_sync`.

### 8.2 The fused doubling-kernel plan (CCEJ2 EJ5-2)
A frame step exponentiates 1,792 generators per stream, 114,688 at B = 64, each 6 × 6. Unfused, that is 14 small kernels per step plus the apply, and its memory traffic (≈ 0.51 GB per step, arithmetic) exceeds the chain's own state traffic (≈ 0.36 GB). Three stages, one code path each, chosen by timing and never by loss:

| Stage | What | Backward | When used |
|---|---|---|---|
| **A, reference** (always built) | PyTorch: tridiagonal Horner as three elementwise FMAs, doublings as batched 6 × 6 bmm, then `apply_chain` | autograd; checkpointed per step (EJ5) | tests; the fp64 gap path always (≈ 3 % of steps) |
| **B, compiled** | stage A under `torch.compile`, with one CUDA graph per inner segment (s host-fixed: one graph for frames, one per gap bucket) | autograd | **the default** if phase 0's κ_chain(B) ≤ 2.0 and the exponential is ≤ 30 % of step time |
| **C, fused Triton** | one kernel per tile of (row group, slot): load 3m − 2 rates, Horner and s doublings in registers (one thread per matrix row, shuffles for the row-by-matrix products; m ≤ 8), then **apply to the 65 rows' U vectors in place**, with ε and the Kahan residue folded in. **E and F are never written to global memory** (−0.51 GB traffic, −33 MB of E per step) | a second kernel recomputes the forward from L, keeps the s + 1 increments in shared memory (≤ 6 × 36 floats per matrix on frames), and runs the adjoint: for F′ = 2F + F², F̄ = 2F̄′ + F̄′Fᵀ + FᵀF̄′; Horner likewise; the clamp's gradient is 0 where it binds | **only if** stage B misses either condition above |

- **Tests:**
  - `expm.fused_parity`: stage C's forward within 2·10⁻⁷ of stage A per entry in fp32; its backward within 10⁻⁵ relative of stage A's autograd in fp64 on 1,000 generators;
  - `expm.fused_no_E`: no E or F tensor is allocated (the allocator's trace);
  - `chain.no_sync`: no host sync at any stage.
- **Expected effect** (arithmetic, not measured): stage C removes the exponential's traffic and most launches, leaving the unavoidable U traffic. The chain's κ could then fall from the upper half of 1.3–2.0 toward its middle. Phase 0 measures this on the real data iterator (`perf.card_timing`, CCEJ2 K7). **No budget below assumes stage C.**

### 8.3 Slow decays (CCEJ1 EJ1-m2's `num.slow_decay_semigroup`, for the chain)
- **The defect** (§2 S1): per-frame factors near 1 and per-frame state changes below an fp32 ulp both round.
  - At the ladder's deepest leak (1/(3 days)) a live hour decays 1–16 % off.
  - Below about a 40-day rate nothing decays on frames, while the gap step decays exactly. The semigroup between "36,000 frames" and "one 1-h step" is broken live.
  - In training (chunks ≤ 60 s) the effect is ≤ 10⁻⁴ absolute.
- **Repair (no line changes):**
  - the uniform leak enters as ε = expm1(−Δtλ) inside the increment;
  - the deep levels (initialised at ≥ 1 h) carry a Kahan residue c, both in training and live, so training and live share one arithmetic;
  - c has no gradient and adds no parameter.
- **Memory:** c is stored at outer checkpoint boundaries only: +0.72 GB at m = 6 (two levels, 12 boundaries, B = 64); +1.43 GB at m = 8.
- **Cost:** four elementwise operations over a third of U per step, about +1–2 % of step time (inside the budget's +0–2 %).
- **Test `chain.semigroup32`:** 36,000 fp32 frames against one 1-h step, every learned rate above the floor and every level, within 10⁻³ relative. The plain path's result is reported beside it, never used.

---

## 9. Comparison with existing operations

**Diagonal SSMs (S4D, S5, LRU, Mamba): the same class at fixed couplings; different through time-varying transfer, the yield, depth access, and now three numerical points.**
- **Fixed couplings: the same class.** In the eigenbasis of a fixed L the chain is a diagonal linear SSM per association.
  - Under `top`/`top` it is the Cauer (ladder) form of a positive mixture of decays. A diagonal SSM with non-negative B_kC_k is the Foster form of the same completely monotone kernels.
  - **The Foster-positive diagonal map at the same m and parameters is a full baseline in the lean set** (§11).
- **Time-varying transfer.**
  - Mamba's selective Δ_t rescales every mode's decay at once (a time change). Persistence there is a property of the current gate: to keep a trace, Δ_t must stay small for as long as it is to last.
  - In the chain, a burst of the clock moves content to a slower level, and it stays slow after the burst. Persistence is a property of **where the content sits**.
  - The price is the per-step m × m exponential, now ≈ 1.9 k multiply-adds per matrix on frames, fused if needed (§8.2).
- **`leak_only` is the chain becoming a diagonal SSM on gap steps.** With couplings off, the gap step is e^{−Δt(λ + ℓ_k)} per level, an S4D-style exact zero-order hold. So the `leak_only`/`static` contrast is, among other things, "SSM on absences" against "chain on absences".
- **Irregular time.** S5 and continuous-time SSMs discretise with the actual Δt; most sequence SSMs ignore elapsed time. **`gap_carry = blind` is the Δt-ignoring SSM convention**, applied to gap steps only. Under the synthetic law it is the honest baseline for any Δt-aware model (§4.3).
- **Slow modes in fp32.** Diagonal SSMs with day-scale modes stepped at 100 ms would round their factor e^{−ΔA} near 1 exactly as §2 S1 shows. Standard SSMs rarely meet this because their slowest modes are set to the sequence length (from memory: LRU's exp(−exp(ν)) parametrisation addresses stability near |λ| = 1, not this rounding).
  - The chain's increment form with a compensated sum is what lets day-scale levels run at frame steps in fp32. That is an implementation property, not a new expressivity.
- **Passivity.** A positive-kernel SSM (Foster-positive) shares C1's certificate. Signed SSMs (Mamba-form B, C; S5's and LRU's complex spectra) carry none. That matters only where a bootstrap closes a loop, which is chain × td.
- **HiPPO-LegS** weighs [0, t] uniformly with no stationary regime. The chain is stationary under constant writes.

**Attention (KV cache):** it keeps every moment exactly and decides nothing about persistence. The chain keeps compressed traces at several depths in fixed memory across day-long gaps. EH1's store (attention over records) stays an arm.

**Linear attention, fast weights, DeltaNet, Gated DeltaNet, Titans:**
- the chain at m = 1 is EH1's GDN cell (TE3);
- Titans' momentum memory is the two-level, one-way case (from memory);
- line (2) is a slow state of her own error history that feeds back on gains and the clock across all associations (a rank-r loop), not a momentum on the write. Its input is now invariant to validity dropout for shared signals (M4).

**Gated cells (LSTM, GRU) and multi-timescale RNNs (MTRNN, Clockwork RNN):** fixed or gated per-unit timescales, with no mass flow under each association.

**Memory networks (NTM, DNC):** usage-based allocation and protection. The chain has no allocation; protection is EH1's hold (an operator row).

**TD and successor maps (chain × td):** the discount rows are the horizon axis, the chain the age axis. It is Kaplanis, Shanahan and Clopath's (2018) Benna–Fusi chains under TD, with learned context-gated conductances, exact Δt, discount rows, a yield, and now a per-cell passivity certificate.

---

## 10. Data, objective, input validity, the centre, and why the state carries the Principles

### 10.1 Data
- **The Seamless Interaction train split**, through the harness loader: both people's 100-ms frames, 65 live channels per person (`face_bs` 52, `head_deg` 3, `voice` 9, log(1 + `stt_word_emits`)), `face_present`, the window's Δt and gap flags, and a life's reset.
- Lives of 4–40 chained interactions; gaps from the harness's synthetic law (§4.1); chunks L = 600, long run 1,200; state carried across chunks and reset at a life's birth only.
- Validation and test on the harness split, `eval_disjoint` for the final evaluation. Similar real dyadic data could enter only through the same feature pipeline.
- **No data was opened.** Shapes come from training/data/README.md, the loader's docstrings and EJ1's layout.

### 10.2 Objective
- **The harness's L_total, unchanged:**
  - the negative log-likelihood of both people's futures at H1 over τ ∈ (0, 60] s (primary band 2–30 s; 60–120 s reported);
  - plus β_VIB · KL;
  - plus the K4 terms: shares (0.4, 0.2, 0.4), the word clause at factor 1, and (iii)'s two labelled forms.
- **Plus the two probe losses** on 18 separate parameters, with stop-gradient on h. They are the only parameters trained by a non-harness loss.
- **No term rewards his expressions.** The only term about him is the likelihood of his features: a forecast, not a reward. The probes' targets are her own surprise. There is no act path. T_blind is trained by the same likelihood.
- **Why this objective makes the chain and h carry what the Principles ask.** The only route from a moment minutes or a day ago to a forecast now is the state, so a level is paid for only if content kept at that depth predicts these two people after that gap.
  - Every rate, the depth and the clock are heads trained by that loss; the ladder is only initialisation.
  - §4 says exactly which part of "after that gap" Seamless can identify: carry, not its dependence on elapsed time.

### 10.3 Input validity and the centre (CCEJ2 K6; CCEJ3 m2)
- **Input validity.**
  - Before any filter, recurrence or exponential, every channel passes v6's `inputs.clean` (z-scored, zero-filled, with per-channel validity). The loader's NaN f0 in unvoiced frames, its NaN voice block where no hop exists, and its zero face where no face is present are all invalid, never observations (`data.face_zero_is_invalid`).
  - v̄ comes from `build_channels`; it is not recomputed here.
  - `where` precedes every `.double()`, so nothing NaN reaches the fp64 gap path (`data.nan_free` runs on the fp64 path too).
  - Inside the module, every masked quantity is selected by `where`. A device-side `torch._assert_async(isfinite)` runs every 1,000 steps, without host sync.
  - Tests: `mom.mask_zero`, plus the new `mom.mask_scale` and `mom.k4_share_kept`.
- **The centre, reconciled with v6.** CCEJ3 ruling 11 holds: a centre of a level-capped statistic is computed on that level's own capped input, never across levels.
  - Each stream draws one singular-evening level per life, so its running centre is on that level's input. The population table is kept per level.
  - The rule's wording proposed for v10, after CCEJ3: "no normaliser's scale depends on the keep code, hold or any level; a centre of a level-capped statistic is computed on that level's own capped input".
  - z̃'s sums take every present frame at the drawn level, kept frames included (v4-7).
  - `vol_centre` is not used for the chain.
  - Test `norm.centre_per_level`: the population entry at level ℓ equals the batch mean of that level's w-weighted capped input.

### 10.4 Principles served
- **Principle 2:** probes on a learned state; nothing set.
- **Principle 5:** §15's ablations.
- **Principle 10:** persistence learned under one likelihood.
- **The Goal's "persists across turns and days" and S6's temperament:** structural numbers (slowest eigenvalue per row group, h's slowest λ_h, the line-attractor score). §4 states that the "days" part is carried, not learned in shape.
- **Principle 6:** h is zero-mean (M3′), so nothing in it accumulates toward a maximum.
- **Weak or untouched:** Principle 3 (EK4's and EK2's ground).

---

## 11. Shapes, parameters, cost, memory, GPU-hours, and the lean run

**Shapes (per stream):**
- U [m, 910, 128] fp32;
- c (Kahan residue) [m_deep, 910, 128] fp32, no gradient;
- h, h_w [8];
- z̃ (two decayed sums) [2, 1,820];
- L [14, 128, m, m] recomputed, F never stored at stage C;
- λ [910];
- b [m] per writer;
- z̄, v̄, η̄ [910];
- the group share [10] (v6's ten groups);
- T_blind [14] + 1 (baseline only).

**Parameters:** chain (momentum off) ≈ 1.26 M; with momentum ≈ 1.28 M (m = 4: 1.16 M; m = 8: 1.40 M); chain × td ≈ 1.24–1.29 M. EK5 adds 0 to the main arms (the share floor and r_max are constants), and 15 to the `blind` baseline.

**Cost per frame** (live, B = 1, both seats, multiply-adds):
- EH1-S's items 3.8–5.9 M;
- the exponential 1,792 × 1,944 ≈ **3.5 M** (EJ5: 4.6 M);
- applying F 4.2 M;
- ε and the Kahan sum ≈ 0.5 M;
- visible map, write, yield and ϖ read 2.2 M;
- momentum with share ≈ 0.04 M;
- **total ≈ 14–16 M per frame**, about 0.3 GFLOP/s at 10 Hz;
- a gap step adds ≈ 11.2 M fp64 (s = 25), once per gap.

**Training memory** (B = 64; arithmetic from shapes, not measured; two-level checkpoint; reserved = allocated × 1.10–1.15):

| Run (B, L) | Allocated peak | Reserved |
|---|---|---|
| chain m = 6, two-level 50/7, (64, 600), Kahan on | ≈ 13.2–15.2 GB | ≈ 14.7–17.8 GB |
| chain + momentum | + < 0.1 GB | same |
| m = 8, two-level 50/7 | ≈ 15.9–18.9 GB | ≈ 17.6–21.8 GB → **B = 48 if > 21.5 GiB** |
| long run, two-level 100/7, (64, 1,200) | ≈ 15.2–17.2 GB | ≈ 17.2–19.8 GB |
| chain × td, two-level 50/7 | ≈ 11.7–14.7 GB | ≈ 13.2–16.9 GB |

- v6's rule binds: `max_memory_reserved` is logged, two-level for every chain run, B = 48 above 21.5 GiB, `expandable_segments`, and every compiled shape pre-warmed (both paths; stage B graphs per segment length).
- A 24-GB card (≈ 23–23.5 GiB usable) holds every lean run at B = 64.
- Stage C lowers the transient by ≈ 0.2 GB; no figure assumes it.

**GPU-hours.**
- **Data-centre class** means A100-80G hours.
- **Home** means one 24-GB card: × κ, with κ = 1.3 / 1.6 / 2.0 (the harness's central 1.6). The chain is expected in the upper half (1.5–2.0, 1.75) until phase 0 measures κ_chain on the real iterator.
- Per epoch, chain m = 6: 4.0–9.1. That is EJ5's 4.0–8.9, × 1.00–1.02 for s = 5 against the cheaper tridiagonal Horner and the Kahan sum.

### 11.1 The lean set (the briefed item)

| Block | Runs | Data-centre class | Home, κ 1.6 central |
|---|---|---|---|
| Phase 0 | every test of §14; `mem.phase0` at m = 6 (Kahan on); `perf.card_timing` on the real iterator, with stages A and B timed (and C if built), both exponential paths, fp64 latency | 0.6–1.1 | 1.4 |
| Gate (one-epoch subsample, 1 seed, 7 runs) | top/free (starting values); sum/free; m = 4; momentum on (share-normalised); `gap_rates = static`; chain × td (top/top); **`gap_carry = blind`**. In every run `write_depth` is drawn ⅓ each and `leak_only` ½ per life | 3.4–7.4 | 8.6 |
| Full runs, 1 epoch, 1 seed | chain main (Rule A's gate choices); **Foster-positive diagonal map** (same m, same parameters); EH1-S widened to 1.26 M | 10.5–20.3 | 24.6 |
| Long run (L = 1,200) | chain main (decisive for any claim older than a minute) | 2.9–5.1 | 6.4 |
| Evaluation | per singular-evening level, keep code, floor level, pull cell, K4 reading, `write_depth` × `readout`, and `leak_only`; H1 at every level; carry curve by bin; Δt-resolved gap log; `chaintd.passive`; probes; recovery shares | 1.2–2.4 | 2.9 |
| **Lean total** | | **18.6–36.2, central 27.4** | **44 h ≈ 1.8 days** (κ 1.3: 36 h; κ 1.75: 48 h ≈ 2.0 days; κ 2.0: 55 h ≈ 2.3 days); span 24–72 h |
| As a harness block with Rule A's evaluation passes (EJ6's N6-lean form, CCEJ2's figure kept) | | 22–48, **central 35** | **56 h ≈ 2.3 days** (κ 1.3 / 1.75 / 2.0: 46 / 61 / 70 h) |

- **Momentum** is decided at gate scale in the lean set, labelled "gate scale" (one seed short of Rule A's three), as v9 allows.
- `leak_only` and `write_depth` draws cost no extra training compute; their cell splits are in the evaluation line.
- Not re-booked: GDN, td-spread and the harness GRU, which v6 and the harness already run.

### 11.2 The full set (for comparison; not the briefed item)
- EJ5's 13 gate runs plus `blind` (14); four full runs (chain main, chain + momentum, Foster-positive, matched S); a `blind` full run; seeds (chain main +2, chain + momentum +2); two long runs; evaluation.
- **Total: 54.9–113.2 data-centre class, central 84.0.** That is consistent with CCEJ2's re-pricing of 82 with Rule A passes.
- Home: 134 h at κ 1.6 (5.6 days); 147 h at κ 1.75.
- Conditional additions:
  - chain × td full run (only on a significant gate flip against td-spread): +4.0–9.1;
  - a full `top` run if Rule A picks another readout (§6): +4.0–9.1;
  - the compensated sum's memory at m = 8 may force B = 48: +10–15 % on that run.

### 11.3 Ready for the lean run: order and what must exist first
1. **From v6 (EK1), behind the interface:**
   - `expm_fixed` returning F, with one cap and one s rule;
   - `Second.write` returning (z̄, v̄, η̄);
   - v6's ten write groups as `group`;
   - the `blind` hook in the schedule (gap steps' Δt → T_blind);
   - per-stream gap masks to `forget`;
   - the overlay constant 1;
   - `chain.ek5` (this file's lines hosted bit for bit, with `chain.ej5` at the test flags).
2. **Phase 0:** every test of §14 passes on the card; κ_chain is measured on the real iterator with stages A and B; stage C is built only if §8.2's condition fails; reserved memory at m = 6 is read.
3. **Gate** (7 runs) → Rule A on `readout`, m, momentum, `gap_rates` ∈ {context, static} (tie keeps `context`), and r_max's alive check. `blind` is scored as the baseline; `leak_only` and `write_depth` are reported per cell, never chosen.
4. **Full runs** (main, Foster-positive, matched S) on the same streams and draws.
5. **Long run.**
6. **Evaluation**, with every label of §4–§7 printed beside its numbers.

Nothing trains until every phase-0 test passes. If phase 0's κ_chain differs from 1.6, every figure above is restated from κ̂.

---

## 12. Standing checklist (nothing decided; no default labelled as chosen)

### 12.1 K4, its shares and readings
- Shares `self_write` and `k4_write` at {0, ½, 1} with p = (0.4, 0.2, 0.4), applied once, through η̄ in the write and in h's weight.
  - **Share normalisation never rescales them (M5).**
  - The K4 phase is the last 20 % for streams born in it.
- Readings:
  - D172: c_w ≡ c and h_w ≡ h;
  - (i): per-moment weights read the write context (β with G_β h_w, the depth b, h_w's input), while the rates (couplings, leaks, clock, λ, `gap_rates`, T_blind) read c;
  - (ii-a) and (ii-b): (i) plus keys from c_w;
  - (iii): every write quantity reads c_w and h_w, with her targets kept or excluded in two labelled forms, ½ / ½, neither chosen.
- The word clause is met at `k4_write[words]` = 1 under both recorded readings; 0 is the broader third reading, labelled broader.
- The K4 flip check for Rule A is EK6's. This file's arms are listed there with their cells.

### 12.2 The singular evening at every level, the keep criterion, G5, and H1 at every level

**G1 holds:** β, b and G_β h_{t−1} are decided before the moment (TE9); under chain × td, from c_{t−1}.

| Level | Chain (G5 column) | Through h | Gap step |
|---|---|---|---|
| **off** | the full increment lands at depth b; past τ the excess yields into level 2 and lasts longer: **larger lasts longer**; rates see the present (H1) | the raw z̄, share-weighted, moves h; later gains and the clock move with G's learned sign | under `context`, **one final frame can set a whole absence's transfer** (logged); `static`, `leak_only` and `blind` remove it |
| learned | = off | = off | as off |
| dilute at ℓ | influence capped at ℓ, so the yield's excess is capped | input capped; the centre is on the same capped input, so a cap does not move h by itself (M3′) | rates still see the present (logged) |
| keep (n) | gain 1 − (1 − β)^n at the drawn depth; fades on the chain's kernel | enters h with its level's ς; the centre includes it | as off |
| keep with hold | held entries frozen at every level; `keep.decay`, `keep_vs_floor`, `keep_vs_drain` | h unchanged by holding | held entries factor 1 over the gap (or e^{−Δt r_min} under `reaches`), under every `gap_rates` value |

- **H1 is logged at every level:** each rate-head group's response to the bin-0 innovation beyond the 99th percentile; h's feedback beside it; the gap-step rates against the last pre-gap innovation per `gap_rates` value (zero by construction under `static`, `leak_only` and `blind`).
- `rate_input = masked` is reported per level, never adopted.
- One keep code, one meaning of level (G4). "Keep never with dilute" does not appear (G3).
- `hold_stat` is v6's to decide by fidelity.

### 12.3 The permanence floor and the prior pull
- The floor is r_min in the uniform leak, now applied as expm1 and compensated, so the floor's rate is exact live (§8.3). Before this round, fp32 made 1 per week act up to 9 % off on frames.
- Levels are the harness's {none, 1 per week, 1 per day, 1 per hour}, at equal shares, none chosen, with live columns:

  | Floor level | Half-life | Left after one month | Left after one year |
  |---|---|---|---|
  | none | the chain's own kernel | the chain's own | the chain's own |
  | 1 per week | 4.85 d | 1.4·10⁻² | 2.3·10⁻²³ |
  | 1 per day | 16.6 h | 9.4·10⁻¹⁴ | 3·10⁻¹⁵⁹ |
  | 1 per hour | 41.6 min | ≈ 10⁻³¹³ (0 in fp32) | 0 |

- `keep_vs_floor` ∈ {exempt, reaches}, ½ / ½ where hold is on.
- The (pull off, floor none) cell can be drawn (π_pull = 0); pull off with a floor above zero raises.
- Under `leak_only` with pull off and floor none, an absence leaves U unchanged (§5). This is a placement fact, not a choice.
- The floor and the prior pull act on the same rate from opposite ends; their joint row is v6's and the harness's.

### 12.4 `seek.forecast`: every route to the forecast handle (registry rows)
No entrant values her acts, and no act path is wired. Every head, probe and log takes only the step's realised tensors.

| Route | What | Test |
|---|---|---|
| R-χ1 | line (3) or (3·t) at a counterfactual key | `guard.chain_key` |
| R-χ2 | the hidden levels at that key | `guard.chain_depth` |
| R-χ3 | the depth head at a counterfactual context | `guard.chain_depthhead` |
| R-χ4 | h and the probes at counterfactual inputs | `guard.mom_probe` |
| R-χ5 | the step at a counterfactual Δt; under `blind`, T_blind is private to the step | `guard.chain_dt` |
| **R-χ6 (new)** | the passivity log's H(iν) and the carry curve's reset pass: logs and evaluation only, reading realised L and realised boundaries; no public function returns them to a module | `guard.chain_logs` (signature and graph trace: no module consumes them) |

All are labelled **broader than the record's "off"**: they forbid any act path, while the record's "off" is the direct-effect form, computable nowhere yet. This is a note beside the switch, not a decision.

### 12.5 Erasing or overlaying: `write_depth` (§6)
- A labelled sub-row of this switch, drawn ⅓ each, none chosen.
- `top` approximates overlay only at `readout = top`. At `sum` it is a blend. At `learned`, read with the top share.
- The recovery-share diagnostic scores "overlaid then returned" apart from "erased".
- Hold alone is protection, not overlay (CCEJ3 ruling 10).
- `cause_birth` as a mechanism has no place (the chain has no causes); its slot only carries the encoding.

### 12.6 `own.time`, `mourn.drains`, `partner_drain`, `partner_maps`, `ache.ages`, ϑ_N
- **`own.time`:**
  - the absence clock sets the Δt the chain sees;
  - `gap_rates` sets which rates run over it, and its third value `leak_only` is the "only what she holds fades" stance on the switch's second ground: drawn, labelled, never chosen;
  - `blind` makes the clock inert and is a baseline only;
  - none of these is a reading of the switch.
- **`mourn.drains`:**
  - `drain_depth` ∈ {all, top} is a labelled sub-row, live only (`partner_drain` is not drawn), no default;
  - `all` reaches every level (the record's neutral scope);
  - h mixes all rows and is reached only whole.
  - Under one shared map his rows hold what his seat wrote about her; `partner_maps` makes the object his alone. Whether it can be drawn in training is `iter.partner_changes`, EK6's row.
- **`ache.ages`:** kept but unheld content ages on the chain's kernel. A placement fact only.
- **ϑ_N:** no effect; there is no generator of her acts.

### 12.7 G1–G5 and H1–H3

| Item | Status |
|---|---|
| G1 | met (TE9; `chaintd.g1`) |
| G2 | no gate overridden by a level; the clock, `gap_rates` and T_blind are rates |
| G3 | joint rule; "keep never with dilute" absent |
| G4 | one keep code; `keep.decay` and hold their own bits |
| G5 | §12.2's column: the yield, the clock, h and the gap step |
| H1 | logged at every level, with h's feedback and the gap-step rates per `gap_rates` value |
| H2 | the harness's floor levels with live columns, now exact live (§8.3) |
| H3 | hold is its own bit; frozen at every level |

### 12.8 The no-place list
`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `omission.stings`, `attn.feeds`, `disclose.valued`, K4b beyond conditioning, K9/Q36, `send_snippets`, the habit exponents, guests' templates, `cause_birth` as a mechanism, and `keep_singular` beyond the keep codes.

None is attached to any setting, flag, arm, log or row of this file, including `gap_rates`, `gap_carry` and the share normalisation. They are listed so that nobody assumes they are wired.

---

## 13. Settings rows (for EK6's table; none chosen)

### 13.1 Operator rows and labelled sub-rows

| Row | Kind | Values | Drawn in training | u slot |
|---|---|---|---|---|
| `write_depth` | sub-row of erasing-or-overlaying; **scored per `readout`** | top, all, learned | ⅓ each | erase/overlay one-hot; overlay value 1 |
| **`gap_rates = leak_only`** | **labelled value on `own.time`'s second ground** (a sub-row value, not a new question) | only fades (`leak_only`) against the Rule-A moving value | ½ per life (share EK6's) | none (acts through the gap step, like the absence clock) |
| `drain_depth` | sub-row of `mourn.drains` | all, top | no (live only) | none |
| permanence floor | operator row | none, 1/week, 1/day, 1/hour | equal shares | v8's floor slots |
| `keep_vs_floor` | operator row | exempt, reaches | ½ / ½ where hold is on | v8 |
| prior pull | operator row (joint with floor) | on; off (floor none only) | EK6's | v8's 40th slot |
| singular-evening levels, keep code and criterion, `keep.decay`, hold | operator rows | the harness's | the harness's | v8 |
| K4 shares and readings | operator rows | (0.4, 0.2, 0.4); §12.1 | the harness's | v8 |

### 13.2 Engineering arms, baselines and bounds (never operator rows)

| Flag | Values (code's starting value first) | Chosen by |
|---|---|---|
| m | 6, 4, 8 | Rule A |
| `readout` | top, sum, learned | Rule A (never relabels `write_depth`, §6) |
| `coupling` | free, reciprocal | Rule A (both reported) |
| `gap_rates` (moving values) | context, static | Rule A; a tie keeps `context` |
| momentum; `mom_bias` | off, on | Rule A (lean: gate scale, labelled) |
| **`gap_carry`** | clocked; **blind (baseline only, never adopted)** | not an arm |
| r_max | v6's one constant, 20 s⁻¹ | the gate's alive check, for all settings at once |
| **`expm_stage`** | B (compiled), A (reference), C (fused) | phase-0 timing (§8.2) |
| **`slow_acc`** | kahan (plain test-only) | not an arm |
| `mom_norm` | share (none test-only) | not an arm |
| `expm_impl`, `floor_scope`, `rate_bound` | fixed, uniform, on (test-only alternatives) | not arms |
| (outer, inner); B | (50, 7) at 600, (100, 7) at 1,200; 64 or 48 | memory |

### 13.3 Joins written or refused
- **chain × td (written):** 296 tokens, three lines; certificate column per cell (§7).
- **Supported as an arm with no new line:** the chain with EH1's store on.
- **Refused, each at four assignments:** chain × td with momentum; chain × cert, × cause, × vol; coupling × chain (CCEJ2 also prices it: two fp64 blocks exceed the home card's fp64 budget).
- **Not taken up here:** CCEJ3's chain with `writer_times = events`. It is three lines if EK1 or EK3 host the any-bit gating, and this file changes nothing for it.

---

## 14. Hosting in v6, forward pass, tests

**Hosting.** `second = chain` behind v6's `Second` protocol:
- `forget` returns Ū and the Kahan residue;
- `write` returns (z̄, v̄, η̄);
- `mread` returns ωᵀU and ϖᵀU;
- `fast_ref` and `fast_epi` are as EJ5;
- `pull_means` maps to π_pull;
- `aux_step` runs line (2);
- `u_map` prints the `write_depth` encoding.

The owner's file governs the module (the brief's rule). v6 hosts EK5's lines with `chain.ek5`, and EJ5's at test flags with `chain.ej5`.

**Forward pass** (inside v6's step; replaces S's `forget` and `write`; 30 lines):

Shapes: U [B, m, P, K] (P = 910, K = 128, 14 row groups); c [B, m_deep, P, K], the Kahan residue (no gradient); h, h_w [B, 8]; g [B], the per-stream gap mask.

```python
def expm_fixed(L, dt, s, f64):                                   # v6's single primitive: returns the INCREMENT F = e^{dt L} - I
    X = (dt / 2.0 ** s)[:, None, None, None, None] * (L.double() if f64 else L); I = eye_like(X); G = I
    for n in range(8, 1, -1): G = I + band3(X, G) / n            # Taylor-8 of expm1, Horner; X tridiagonal: 3 FMAs per entry
    F = band3(X, G)
    for _ in range(s): F = offdiag_clamp_min(2 * F + F @ F, 0)    # increment-form doubling; s host-fixed (5 frames, <=25 gaps)
    return F.float()                                             # stage C fuses this and apply_chain; E, F never stored
def chain_forget(U, c, H, h, kp, rt, dt, g, u, W, cfg, s, f64):
    if cfg.gap_carry == 'blind': dt = where(g, W.T_blind_h.expand_as(dt), dt)                  # baseline only (per row group inside)
    R = tree_where(g & (cfg.gap_rates != 'context' or cfg.gap_carry == 'blind'), rt.static, rt) # per stream, never the batch
    R = tree_where(g & u.leak_only, rt.static.no_flow(), R)      # drawn per life: bias leaks; couplings and clock 0 on the gap step
    gk = softplus(R.g + (h @ W.Gg.T) * R.ctx) [..., None] * (1 + W.ku * kp.sum(1))[:, None]    # R.ctx = 0 for static rates
    bd = lambda x: W.rmax * tanh(x / W.rmax)                      # v6's one cap, r_max = 20 s^-1
    L = tridiag_metzler(bd(gk[..., None] * R.a), bd(gk[..., None] * R.b), bd(R.l * u.pull[:, None, None]))
    F = ckpt(expm_fixed, L, dt, s, f64)                          # f64: host bool, any gap in the batch
    eps = expm1(-dt[:, None] * (u.r_min[:, None] + u.pull[:, None] * softplus(W.s_row)))      # uniform leak as an increment
    dU = apply_chain(F, U, W.row2grp); dU = dU + eps[:, None, :, None] * (U + dU)             # e^{-dt lam}(I+F)U - U
    Ub, c = kahan_add(U, dU, c, W.deep)                          # deep levels compensated; gradient as plain U + dU
    return drain(where(H[:, None], hold_decay(U, dt, u), Ub), dt, u), c                        # live only: drain_depth
def chain_write(Ub, wr, H, h, u, W, cfg):                        # EJ5's, returning (zb, vb, eta)
    Mb = W.W0 + einsum('gm,bmpk->bpk', W.omega, Ub, rows=W.row2grp)
    D, inn = W.target.increment(Mb, wr, exp(clip(h @ W.Gb.T, -2, 2)) if cfg.mom else None)
    V = Ub + W.depth(u.write_depth, wr.cbirth, W.omega)[:, :, None, None] * D[:, None]
    top = clip(V[:, 0], -W.tau, W.tau); V[:, 1] = V[:, 1] + V[:, 0] - top; V[:, 0] = top   # yield
    vb = wr.v.sum(1).clamp(0, 1); zb = where(vb > 0, (wr.sig * wr.m * inn).sum(1) / W.zf.scale(inn), 0.)
    return where(H[:, None], Ub, V), zb, vb, wr.eta              # eta: k4_write x self_write per row
def momentum(h, zb, vb, eta, dt, ctr, W):                        # line (2); again with the write-context zb for h_w
    w = where(vb > 0, eta * vb / group_mean(vb, W.grp10).clamp_min(0.25)[..., W.grp10_of_row], 0.)   # validity only (M5)
    zh = cat([zb, log1p(zb * zb)], -1); w2 = cat([w, w], -1); d = exp(-dt[:, None] * W.lam_h)
    x = where(w2 > 0, w2 * (zh - ctr.read()), 0.)                # centre: w-weighted no-grad ratio, drawn level (M3')
    return d * h + (1 - d) * (x @ W.N.T)                         # = d*h exactly on a gap step (w = 0)
```

- **Order:** `chain_forget`, `chain_write`, `momentum` (then `ctr.update(zh, w2, dt)`, no gradient, after the read), then v6's read with M = W₀ + ωᵀU and ϱ = ϖᵀUk. Under chain × td, v6's (2·t) and (3·t) follow.
- Probes are read on h.detach(); logs only.

**Tests** (code tests, not experiments; nothing trains until all pass):
- **Nestings:**
  - TE1, TE1b, TE1c, TE2–TE5, `chaintd.nest`, TE6′ (I2′ on both paths), TE7, TE8 (EJ5's);
  - new: `chain.ej5`, `chain.ej5_v6`, `chain.ek5`, `mom.full_share`.
- **The exponential and numerics:**
  - `expm.fixed`, `expm.deep_leak`, `expm.grad`, `expm.semigroup`;
  - `chain.long_gap`, `chain.no_sync`, `chain.rate_bound`, TE13;
  - new: `expm.fused_parity`, `expm.fused_no_E` (if stage C is built), `chain.semigroup32`.
- **Momentum:**
  - `mom.gap_decays` (also at T_blind under `blind`);
  - `mom.mask_zero`;
  - `mom.centre`, now M3′ with w;
  - new: `mom.mask_scale` (common-factor input variance within 5 % at 40 % validity dropout; the independent-noise ratio logged), `mom.k4_share_kept` (`k4_write` ½ halves the input exactly; a covered group gives 0).
- **Gaps:**
  - `gap_rates.static` (the gap step's generator is independent of c_{t−1});
  - new: `gap_rates.per_stream` (a stream without a gap keeps its context rates at a step where others gap), `gap_rates.leak_only` (F off-diagonal 0 on its gap steps; per-level decay e^{−Δt(λ + ℓ_k)}), `gap_carry.blind` (gap-step output independent of Δt for Δt ∈ {10 s, 1 h, 1 day}), `gapgrad.split`, `gapgrad.by_bin`.
- **chain × td:**
  - `chaintd.g1`;
  - new: `chaintd.passive` (the log reproduces C1, C2 and C3 on constructed generators and flags the ladder's sum/top case).
- **Guards and rows:**
  - TE9; TE10 (R-χ1 to R-χ6 by name); TE11 (live parity, compensated sum in both); TE12; TE14;
  - `rows.u` (`write_depth` round trip; (pull off, floor > 0) raises; `drain_depth` has no slot; `leak_only` has no slot);
  - `rows.overlay_const`; `rows.no_place`;
  - `data.nan_free` (also on the fp64 path); `data.face_zero_is_invalid`;
  - `norm.centre_per_level`;
  - `mem.phase0` at m = 6 and 8; `perf.card_timing`.

---

## 15. Ablation predictions (Principle 5; stated, not tested)

- **m → 1:** the forecast after long draws loses most; the recovery share → 0.
- **Back-flow off** under `top`: the recovery share falls; under `sum` it falls less.
- **Clock fixed:** entries in heavy use lose most after long draws.
- **Yield off:** the size-to-persistence coupling at "off" disappears from the write.
- **`write_depth = all` against `top`:**
  - at `readout = top`, the recovery share → near 0;
  - at `sum` the two differ less, since both are blends.
  - The difference is printed per readout.
- **`leak_only` against the moving value:**
  - content that predicts the next interaction can still survive, but only at the depth it reached before the gap;
  - post-gap loss rises most for content written shortly before long draws;
  - recovery after the gap is from pre-gap depth only.
- **`static` against `context`:** if the final frame's leverage is noise, they tie and H1's gap log shows it.
- **`blind` against `static`:** ties or wins after short draws (§4.3); `static` closes the gap on long draws. Any clocked win is credited to continuity, not to learned forgetting.
- **Share normalisation off** (test flag on the logging sub-batch): h's scale drops on streams with dropout, so the probes and G's feedback read dropout as a change of surprise.
- **Kahan off** (`slow_acc = plain`, live replay only): the deepest levels' live decay departs from the stated rates by up to tens of per cent; levels below ~40-day rates freeze on frames.
- **Momentum off:** the shared change of learning speed after a run of large errors disappears.
- **Probes removed:** no change to any forecast.
- **chain × td, m → 1:** td-spread exactly.

---

## 16. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file entry | Used as |
|---|---|---|
| Log-spaced timescales, slow fed by fast; Benna–Fusi chain | X1 S5 | the chain and its ladder |
| Yield: elastic springs back, the excess is kept | X1 U2 | 𝒴_τ |
| Fast-weight write with momentum | X1 U1 | feedback on gains |
| Consolidation gated by how much the model changed | X2 I19 | the clock |
| Diagonal-plus-skew generator, stable by sign structure | X3 A2 | L's Metzler structure; P1–P3's certificates |
| Learned forgetting hazards; power law by mixing | X3 B5 | the leaks |
| A gap is one step (exact Δt) | X3 B7 | `expm_fixed` over Δt; its Δt → constant limit as the `blind` baseline |
| Bounded-influence weight on the innovation | X3 B11 | ς |
| Divisive normalisation by a pooled lived scale | X3 B10 (as EJ1 cites it) | the validity share in w; the centre |
| Affect as reads of the operation | X3 C4 | the probes |
| Multi-horizon log-likelihood of both people | X3 D1 | the objective |
| Gains from broadcast modulators | X3 D5 | G_β, G_g from h |
| v5/v6 code base (EH1 lineage) | Reports 134–135 | the host; `expm_fixed`; the ten write groups |

**Sources.**
- Through the repository's notes, read in the original: Benna and Fusi (arXiv 1507.07580); Kaplanis, Shanahan and Clopath 2018; Gu et al. 2020 and 2021.
- Eldar et al. 2016 only through the repository's summarising-tool notes, as EJ5 said.
- **From memory, said so where used:**
  - Tsitsiklis and Van Roy 1997 (TD with linear approximation);
  - the passivity theorem (Desoer and Vidyasagar);
  - positive-real transfer functions;
  - Pólya's criterion for positive-definite functions;
  - Kahan's compensated summation (1965);
  - Moler and Van Loan 2003 and Higham 2005 on scaling and squaring;
  - Titans, S5, LRU, Mamba and HiPPO.
- **Derived here and checked privately, no source claimed:**
  - the increment identity e^{2X} − I = 2F + F²;
  - the adjoint of the doubling;
  - the certificates P1–P3 (P1 via the diagonal similarity of a tridiagonal Metzler matrix; P2 and P3 in two lines each).
- No web search was made for this file.

**Left out, deliberately:**
- a learned exponent on the share (it would let loss choose how far dropout streams move h; α = 1 with a ¼ floor is stated instead);
- a time-varying passivity certificate;
- a matched-readout arm (D changes every step);
- fp64 storage of the deep levels (the apply would run at 1/64 rate on the card; Kahan keeps fp32);
- any boundary token in the clocked forms (it would be a learned boundary transfer inside the specified form, blurring the `blind` contrast);
- chain × td with momentum (four lines);
- everything EJ5 left out.

---

## 17. What could reach Claude

Nothing is wired. The quantities a later coupling could attach to are named, not proposed: the depth profile at the present key, h's slow mode, and the probes. `send_snippets`, K9, Q36 and K4 are untouched. Principle 4 holds: no number or label from this state enters any prompt. **No fixed text for Claude is proposed.**

---

## 18. Objection table: every EJ critic objection against EJ5, with its repair and where it sits

| # | Critic, item | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | CCEJ1 EJ5-m1 | The masked input scales with the present share: h's variance and composition shift with masks; probes and feedback read a differently scaled h | share-normalised per v6 write group (validity only; floor ¼), written in line (2); centre w-weighted (M3′); test stated on the common component (M4), independent-noise inflation logged; **K4 and `self_write` not normalised**, since normalising them would undo `k4_write = ½` (M5) | line (2); where-list; §2 M3′–M5; `mom.mask_scale`, `mom.k4_share_kept` |
| 2 | CCEJ1 EJ5-m2; EJ1-m2 (chain part) | Two `expm_fixed` primitives (r_max, s rule, F against E); fp32 per-frame slow decays drift | one primitive in v6: increment form, returns F, r_max 20, s = ⌈log₂(10 r_max Δt)⌉; v5's uniformisation as test reference; the leak as expm1; deep levels Kahan-compensated; `num.slow_decay_semigroup` as `chain.semigroup32` | §8.1, §8.3; §2 X1′, S1 |
| 3 | CCEJ1 EJ5-m3 | chain × td is certified by passivity only under `readout = top` | `chaintd.passive` log; certificates C1 (top/top), C2 (matched), C3 (equal profiles with L + Lᵀ ⪯ 0); sum/top shown to fail at the ladder; certificate column per cell | §7; §2 P1–P3 |
| 4 | CCEJ1 EJ1-m3 (chain part) | v5's hosted momentum line is not the owner's | v6 hosts EK5's lines bit for bit (`chain.ek5`); EJ5's at test flags (`chain.ej5`) | §3; §14 |
| 5 | CCEJ2 K1; EJ5-1 | The forgetting side across gaps is called "learned"; the gap law is synthetic; a gap-blind baseline is needed | relabelled: the population optimum is flat in Δt (G1); can and cannot table; `gap_carry = blind` hosted as a baseline (Δt → T_blind), never adopted; Δt-resolved gradient log; carry curve per bin | §4 |
| 6 | CCEJ2 EJ5-1 (form) | Make `blind` the third value of `gap_rates` | not taken: the brief's third value is `leak_only` (CCEJ3), and `blind` is a baseline that would make `own.time`'s clock inert. It is hosted as its own flag `gap_carry`, still costing no line | §4.3; §13.2 |
| 7 | CCEJ2 K2 | Adopt the increment form; one r_max (20) with EJ5's s rule (s = 5 at 0.1 s) | as #2; `expm.deep_leak` | §8.1 |
| 8 | CCEJ2 EJ5-2 | Small batched 6 × 6 matmuls are launch-bound on consumer cards | three-stage plan (reference; compiled with CUDA graphs; fused Triton forward and backward with in-place apply), chosen by phase-0 timing on the real iterator; tridiagonal Horner | §8.2 |
| 9 | CCEJ2 EJ5-3 | S's floor does not reach its elastic part; fix it in v6's S line | belongs in v6 (EK1); the chain's tests are ready for either outcome (TE1b → TE1 if fixed) | §3 |
| 10 | CCEJ2 K5 | `write_depth`'s overlay value differs between files | value 1 in v6; `rows.overlay_const` | §6; §13.1 |
| 11 | CCEJ2 K6 | Face zeros are values; `where` before `.double()` | v̄ from `build_channels`; `data.face_zero_is_invalid`; `data.nan_free` on the fp64 path | §10.3 |
| 12 | CCEJ2 K7 | κ timed on synthetic tensors | `perf.card_timing` on the real iterator in phase 0, stages timed there | §8.2; §11.3 |
| 13 | CCEJ2 EJ6-1, EJ6-4 | Chain priced low (N6 → 82 / 35); Rule A lacks the `gap_rates` arm | full set 84 (central); lean 27.4 bottom-up and 35 as a harness block, both columns; `gap_rates` moving values in Rule A; `leak_only` drawn and reported; `blind` as a baseline | §11; §13.2 |
| 14 | CCEJ3 §2.5, ruling 7 | `gap_rates` keeps her state moving during an absence in both arms; "only fades" is not representable | `gap_rates = leak_only`: a labelled value on `own.time`'s second ground, drawn per life, never adopted or demoted by loss; the two labels printed | §5; §12.6; §13.1 |
| 15 | CCEJ3 m1, ruling 9 | `write_depth = top`'s meaning depends on `readout`, chosen by loss | scored per readout at the gate; top share printed; label per readout; Rule A never relabels; conditional full `top` run | §6 |
| 16 | CCEJ3 m2, ruling 11 | The momentum centre's level dependence conflicts with v9's normaliser rule | the centre on the drawn level's capped input (EJ5 right); `vol_centre` withdrawn for the chain; wording proposed for v10; `norm.centre_per_level` | §10.3 |
| 17 | CCEJ3 m3 | The probe's sign anchor is hand-chosen | the label kept ("a probe target; reaches no module") | where-list; §10.2 |
| 18 | CCEJ3 checklist (singular evening) | Under `context`, one frame sets a day | logged at every level; `static`, `leak_only` and `blind` remove it by construction; the label printed beside the singular-evening row | §5; §12.2 |
| 19 | CCEJ3 EK5 slot ("centre reconciled with v6") | One centre form across files | as #16, plus `chain.ek5` hosting | §10.3; §14 |
| 20 | CCEJ3 / report context note (`seek.forecast`) | Each route needs a registry row | R-χ1 to R-χ5 kept; R-χ6 added (logs and evaluation passes) | §12.4 |

---

## 19. Own objections, each with a repair

1. **EJ5's code applied `static` to every stream at a gap step.** A stream mid-recording at that step got bias-only rates.
   - *Repair:* per-stream selection by `where` (`gap_rates.per_stream`). The host-level choice is only the precision path.
2. **Share normalisation inflates independent noise** by up to 4× under the floor.
   - *Repair:* stated (M4) and logged. The common component, which is what a readout of a group's shared signal sees, is invariant. A learned exponent was considered and left out (§16).
3. **The compensated sum is not free on 24 GB** (+0.72 GB at m = 6, +1.43 GB at m = 8).
   - *Repair:* it covers only the deep levels; m = 8 already falls to B = 48 under the memory rule.
   - Should phase 0 show a lean-set run above 21.5 GiB, the residue moves to the deepest level only. Then `chain.semigroup32` must still pass for the remaining levels, or the run reports which levels fail.
4. **`leak_only` drawn on half the lives halves the data for the gap-step couplings.**
   - *Repair:* gap steps are ≈ 3 % of steps, and the couplings learn mainly on frames. The halving is printed beside every gap-side log. The draw share is EK6's.
5. **The passivity certificates are frozen-time.**
   - *Repair:* labelled. "Not certified" is reported, never "unstable". The alive gate catches divergence, and the clock's per-step change is logged beside the certificate.
6. **T_blind sits at a gap law's median, which is itself the harness's construction.**
   - *Repair:* it is a learned constant, and the baseline's purpose is only to be Δt-free. Its trained value is printed, never read as a timescale of people.

---

## 20. Open

- **For EK1 (v6):**
  - `expm_fixed` returning F, with one cap printed;
  - `Second.write` returning (z̄, v̄, η̄);
  - the ten write groups exposed to the chain;
  - the `blind` hook and per-stream gap masks in `forget`;
  - the overlay constant 1;
  - S's elastic floor (§3);
  - `chain.ek5`.
- **For EK6 (harness v10):**
  - the `leak_only` draw share and its cell split;
  - `gap_carry = blind` in the baseline list;
  - `gap_rates` {context, static} in Rule A;
  - `write_depth` × `readout` cells;
  - R-χ6;
  - the lean block in both columns (27.4 bottom-up; 35 as a block);
  - the centre's wording;
  - the K4 flip check over this file's arms.
- **For the critics:**
  - whether w's definition belongs in line (2) (counted here: +21 % on the line) or in the where-list, as EJ5 kept m̄ there;
  - whether `leak_only` should be drawn in training at all, or only reported at gate scale;
  - whether `blind` should be allowed into Rule A as an adoptable arm for runs that report no `own.time` result.
- **Not proposed:** any join of four lines; a learned boundary transfer inside the clocked forms.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
