# EJ5: the chain and momentum, honest at gaps

Designer EJ5, round EJ, 2026-12-21. Slot (op-round-EJ/00-brief.md, row EJ5): **deepens EI6. The chain and momentum, honest at gaps.** Every item of the row is done here:
- the momentum input is masked on gap steps and on masked rows, and centred on a running mean (CCEI1 S1);
- couplings are bounded, and the exponential has a fixed cost (CCEI2 S1);
- the floor nesting;
- the gap-chunk gradient log;
- `write_depth` is a labelled sub-row of erasing-or-overlaying, and `drain_depth` of `mourn.drains`;
- the probes are labelled probes;
- H1 is logged at every level;
- chain × td is written and counted;
- it is hosted in v5.

## Count and length, first

- **Count: three display lines**, the same as EI6.
  - (1) is the chain, unchanged token for token.
  - (2) is the momentum arm, now with a masked and centred input.
  - (3) is the read, EH1's line (3) word for word.
  - **The primary form is still two lines, (1) and (3).** With the momentum arm the operation is three lines and never more.
  - **Hosted chain × td** (new, written instead of reserved) is its own three lines: (1·tχ) below, with v5's (2·t) spread and (3·t) read as written. Momentum is not available there, because it would be a fourth line (§9.3).
- **Convention:** CCEH1's, as CCEI1 kept it. One rule on a stacked state counts once. A recurrence is an equation. A stated MLP, a clip, the yield (a clip whose excess has a destination, CCEI1's ruling), the matrix exponential, and a no-gradient ratio of decayed linear sums are primitives. **h and h_w are one line at two arguments** (CCEI1's ruling).
- **Tokens:** CCEH1's script, unchanged (/tmp/claude-0/CCEI1/len.py, identical to /tmp/claude-0/CCEH1/len.py), run over EI6's display blocks and over this file's draft blocks (/tmp/claude-0/EJ5/blocks.md). Ratios are the comparable quantity.

  | Line set | EI6 (parent) | EJ5 | Change against EI6 | Against EH1-S (273) |
  |---|---|---|---|---|
  | (1) chain | 89 | 89 | identical | |
  | (2) momentum | 62 | 70 | **+13 %** (the mask m̄ and the running centre z̃; the two input halves stacked as ẑ) | |
  | (3) read | 156 | 156 | identical | |
  | **primary form (1) + (3)** | 245 | 245 | **identical** | **−10.3 %**, one equation fewer |
  | **with the momentum arm (1) + (2) + (3)** | 307 | 315 | **+2.6 %, longer** | +15.4 % |
  | **chain × td: (1·tχ) + (2·t) + (3·t)** | reserved | 111 + 91 + 94 = 296 | — | **+15.2 % against td-spread's 257** (its own ground) |

- **In short:** the primary form is unchanged, and the full operation is **2.6 % longer than EI6**. All of the growth is CCEI1-S1's repair: the input that used to say "everything predicted" during an absence now says nothing.
  - Every other repair is a where-list definition or engineering: the bound, the exponential, the floor scope, the logs, the labels.
  - The hosted chain × td is 15 % longer than the td setting it extends, because the chain replaces td-spread's one-line forgetting with a stacked state and a write at depth.

---

## The three equations

**Layout (EH1's, as v5 hosts it).**
- P = 910 rows: person in seat order × 7 bins to 60 s × 65 channels.
- K = 128 slots; 14 row groups.
- Writers i are the late closing moments (J = 2, store off).
- Chain depth m = 6 in the main arm; 4 and 8 are arms.
- Momentum width r = 8.

$$
\textbf{(1) chain}\qquad U_t=\mathcal Y_\tau\Big(\underbrace{e^{-\Delta t_t\lambda}\odot e^{\Delta t_t\,L_t}\,U_{t-1}}_{\bar U_t}+b_t\otimes\sum_i\operatorname{diag}\!\big(\varsigma^i_t\odot\beta^i_t\odot m^i_t\odot\big[y^i_t-(\bar M_t\odot A^i_t)\mathbf 1_K\big]\big)\hat A^i_t\Big),\qquad \bar M_t=W_0+\omega^{\top}\bar U_t
$$

$$
\textbf{(2) momentum}\qquad h_t=e^{-\Delta t_t\lambda_h}\odot h_{t-1}+\big(\mathbf 1-e^{-\Delta t_t\lambda_h}\big)\odot N\big[\bar m_t\odot(\hat z_t-\tilde z_t)\big],\qquad \hat z_t=\big(\bar z_t,\ \log(\mathbf 1+\bar z_t^{\odot2})\big)
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big) \;=\; \big(L\,G_\tau\,o^r_t,\ (L\,G_\tau)^{\odot2}\,v^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \varrho^r_t;\ M_t q^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \underbrace{\big(o^r_t,\ v^r_t+o^{r\,\odot2}_t\big)=\textstyle\sum_{i\in\{0\}\cup\mathcal R^r_t}\operatorname{softmax}_i\big(s^r_{i,t}\big)\,\big(V^r_{i,t},\ V^{r\,\odot2}_{i,t}+\hat\Sigma^r_{i,t}\big)}_{\text{per block } b}
$$

**Order at each step:** (1), then (2), then (3).
- The per-moment gains, the depth and the clock in (1) read h_{t−1}, which was fixed before the moment.
- (2) then reads the moment's own innovations.
- (3) reads U_t.

**The hosted setting chain × td** (`second = chain`, `target = td`, `rows = discounts`). It is its own three lines: (1·tχ), then v5's (2·t) and (3·t) unchanged, with M_t = W₀ + ωᵀU_t wherever those lines read the map.

$$
\textbf{(1·tχ) chain on discounts}\qquad U_t=\mathcal Y_\tau\Big(\underbrace{e^{-\Delta t_t\lambda}\odot e^{\Delta t_t\,L_{t}}\,U_{t-1}}_{\bar U_t}+b_{t-1}\otimes\textstyle\sum_{r}\big(a^r_{t-1}\,\hat e^{r\top}_{t-1}\big)\odot\Big(\big[(1-\gamma_t)\odot f^r_t+\gamma_t\odot\bar M_tk^r_t\big]\mathbf 1_K^{\top}-\bar M_t\Big)\Big),\qquad \bar M_t=W_0+\omega^{\top}\bar U_t
$$

### Where-list

Every item is one of: a head of a context followed by one named primitive, a fixed selection, recorded data, or a closed form of quantities the lines already compute.

**The chain state and what is visible (EI6's, kept)**
- **U_t ∈ ℝ^{m×P×K} per map.** Level 1 takes the write. Levels 2…m are hidden.
- **The visible map:** M_t = W₀ + ωᵀU_t, with ω ∈ ℝ^m_{≥0} per row group. W₀ is the trained population map.
- **`readout`** ∈ {`top` (ω = e₁, Benna–Fusi's reading), `sum` (ω = 𝟏, EH1-S's reading), `learned` (softplus, initialised at `top`)}.
- **The second-state read in (3):** ϱ = (ϖᵀU_t)k, with ϖ ∈ ℝ^m per row group, free sign.

**The generator L_t (per row group g and slot j; Metzler, tridiagonal), now bounded (CCEI2 S1)**
- **Raw rates**, decided at t − 1 from both seats' contexts (heads a^∘ + a^• + bias, as EH1's rate heads):
  - forward â_k = softplus(·), k → k + 1;
  - back-flow b̂_k = softplus(·), k + 1 → k;
  - leaks ℓ̂_k = softplus(·) toward W₀.
- **The consolidation clock:** ĝ = softplus(a_g^∘ + a_g^• + b_g + G_g h_{t−1}) ⊙ (1 + κ_u(k^∘_{t−1} + k^•_{t−1})).
  - The G_g h term is present only in the momentum arm.
  - The clock multiplies the couplings, never the leaks.
- **The bound:** every entry of the generator is passed through β_r(x) = r_max · tanh(x / r_max):
  - a_k = β_r(ĝ â_k), b̃_k = β_r(ĝ b̂_k), ℓ_k = β_r(π_pull ℓ̂_k);
  - **r_max = 10 s⁻¹** (one e-fold per frame), an engineering bound labelled like ν ≥ 1. It is not a persistence setting: it caps only rates faster than the frame can resolve.
  - At small rates β_r(x) = x − x³/(3r_max²) + …, so nothing slower than about a second is moved.
  - The gate logs the share of entries above 0.9 r_max. If that share is above 1 % at the gate's end, the full runs use r_max = 20 s⁻¹, labelled (s_frame then becomes 5).
- **The generator:** (L)_{k+1,k} = a_k, (L)_{k,k+1} = b̃_k, (L)_{kk} = −(a_k + b̃_{k−1} + ℓ_k). Its off-diagonal is ≥ 0 and its columns sum to −ℓ_k ≤ 0.
  - Hence ‖ΔtL‖₁ ≤ 5 r_max Δt, which is what fixes the exponential's cost.
- **`coupling`** ∈ {`free`, `reciprocal` (a_k = γ_k/C_k, b̃_k = γ_k/C_{k+1})}. Both start from the Benna–Fusi ladder (ρ = 2√2; timescales 1 s, 8 s, 64 s, 8.5 min, 68 min, 9.1 h; the last leak starts at 1/(3 days); ω starts at `top`).
- **`gap_rates`** ∈ {`context`, `static`} (new; §15.1). On a gap step:
  - `context` uses the rates decided from the last pre-gap context. This is EI6's form, and the one that nests S.
  - `static` uses the heads' biases only, with no context, no h and no use term. A whole absence's consolidation is then never set by one frame.
  - An arm under Rule A; the code's starting value is `context`.

**The exponential: fixed cost, positive in floating point (CCEI2 S1, CCEI1 m2)**
- e^{ΔtL} = I + F, with F computed in **increment form** by `expm_fixed`:
  - s = ⌈log₂(10 r_max Δt)⌉;
  - X = 2^{−s}ΔtL, so ‖X‖₁ ≤ ½;
  - F₀ = e^X − I by a degree-8 Taylor polynomial in Horner form;
  - then s squarings F ← 2F + F², each followed by a clamp of the off-diagonal at 0. The clamp is a projection that changes nothing in exact arithmetic.
- **Two compiled paths, both with a fixed shape and no host synchronisation.** s is a host integer from the precomputed schedule, as v4-5's bucket is.
  - **Frames** (Δt = 0.1 s): s = 4, fp32, 12 matmuls of m × m.
  - **Gap steps:** s = 24 (covers 1 day at r_max = 10 s⁻¹), fp64 for the whole batch at that step, 32 matmuls. Only about 2.9 % of steps carry a gap in some stream (64 streams, interactions of about 2,220 frames).
  - **Live** (B = 1, eager): s from the actual Δt (28 at 30 days).
- **Why increment form.** Squaring E ← E² in fp32 loses rates near 10⁻⁵ s⁻¹: 1 − 10⁻⁶ rounds badly, and squaring amplifies it. F keeps them at full relative precision.
  - Private check (chk3–chk5): plain squaring in fp32 had a worst absolute error of 0.21 at a one-day gap.
  - Increment form, frames in fp32: 1.5·10⁻⁷, rates at the bound included.
  - Increment form, gaps in fp64: 5·10⁻¹¹.
  - Zero negative entries anywhere; column sums ≤ 1 to round-off.
- **Activation checkpointing:** the exponential is checkpointed inside the step. Only L is stored (16.5 MB per step at B = 64), and E is recomputed in backward. Autograd runs through Horner and the squarings; nothing is custom.
- **Considered and refused:** a symmetric eigendecomposition (CCEI1 m2's suggestion). The symmetrisation needs a_k b̃_k > 0, but the nesting baseline EH1-S has b̃ ≡ 0. Near b̃ = 0 the eigenvectors are ill-conditioned, so the eigen route fails exactly where the comparison is made. It remains a test reference at b̃ > 0.

**The uniform leak and the floor**
- λ = r_min + π_pull · softplus(s_p): the floor plus a learned static per-row pull, factored outside the exponential (identity I3).
- **(pull off, floor > 0) raises**, consistent with v4-12: the two ask opposite things of one rate.
- **`floor_scope`** ∈ {`uniform` (trained), `plastic` (test-only, never trained)}:
  - `plastic` folds λ into the leaks of levels ≥ 2 only, which reproduces EH1-S's floor (on r_γ only) bit for bit at every floor level;
  - identity I6 (§2) gives the difference in closed form.

**The write (EI6's, kept)**
- β^i is EH1's late-writer gain, recomputed at closing from the birth context. In the momentum arm it is multiplied by exp(clip(G_β h_{t−1}, ±2)), then normalised so that Σ_i β^i ≤ 1 per row.
- **b_t ∈ ℝ^m_{≥0} with ωᵀb_t = 1** (the visible map moves by exactly the delta increment). It is set by **`write_depth`** ∈ {`top`, `all`, `learned`}:
  - `learned` is a softmax head of the moment's birth context (G1);
  - this row is a **labelled sub-row of erasing-or-overlaying** (§8.5).
- **The yield 𝒴_τ:** level 1 is clipped to ±τ (τ = τ_max · sig(b_τ)sig(b̄_τ)ᵀ, as EH1-S). The excess is added to level 2.

**The momentum input (CCEI1 S1: masked and centred)**
- **z̄_t ∈ ℝ^P** is the pooled, normalised innovation per row: Σ_i ς^i m^i (y^i − (M̄ ⊙ A^i)𝟏)_p / ŝ_p.
  - ŝ is **v5's running normaliser itself**, not a second copy (CCEI2 §4).
- **ẑ_t = (z̄_t, log(1 + z̄_t²)) ∈ ℝ^{2P}.** The signed half and the magnitude half are stacked, so N = [N_s N_u] ∈ ℝ^{r×2P}.
- **m̄_t ∈ [0, 1]^P (applied to both halves)** is the row's write presence: m̄_p = min(1, Σ_i m^i_p).
  - It is 0 on gap steps (no writer), on absent or invalid channels, and on his covered rows under a strict K4 reading, wherever m^i is 0.
  - Selection is by `where`, never by multiplication, so a non-finite value on a masked row cannot leak (§6.3).
- **z̃_t ∈ ℝ^{2P}** is the running centre: per stream and row, the no-gradient ratio of two exponentially decayed sums, Σ m̄ ẑ / Σ m̄.
  - It decays by e^{−Δt/1 h} per processed frame and does not decay over a gap, as v4-7's normaliser does.
  - It is read at t from the sums after t − 1.
  - Before a stream holds 100 present frames per row, it reads **the population table per singular-evening level** (the sum of the batch's own centres at each 10 % snapshot, frozen between snapshots; v4-4's discipline).
  - This replaces EI6's Gaussian c_ℓ, which was the wrong centre for a pooled, heavy-tailed sum (CCEI1).
- **Consequences, each an identity in §2:**
  - on a gap step the input is exactly 0, so h_t = e^{−Δtλ_h}h_{t−1} (M1);
  - a masked row contributes exactly 0, so K4's covered rows no longer shift h (M2);
  - at stationarity the presence-weighted input has mean 0 at every level (M3).
- **Parameters:** λ_h ∈ ℝ^r_{>0}, log-spaced from 10 s to 1 day at initialisation. The feedback (G_β, G_g, and the sub-arm `mom_bias`: F ⊙ G_y h_{t−1} added to the innovation, f initialised at 0, |F| ≤ 1 by tanh) is EI6's. h_{t−1} enters x (8 inputs).
- **Strict K4 readings:** h_w is line (2) evaluated on the write-context innovations, with m̄ = 0 on his covered rows.

**The probes (labelled probes; CCEI3 ruling 11)**
- **`probe_pred`** = w_pᵀ sg(h_t) + b_p. Target: minus the change of her mean normalised surprise, over (t, t + 30 s] against (t − 30 s, t].
- **`probe_surp`** = w_sᵀ sg(h_t) + b_s. Target: the log of her mean normalised surprise over (t, t + 30 s].
- Each target is masked unless both windows lie inside the same chunk and the same interaction (no window straddles a gap).
- **They are probes, not her valence or arousal, and are never named so downstream.**
  - They are trained only by their own squared losses on 18 separate parameters, with stop-gradient on h.
  - Their outputs reach no module (TE14).

**chain × td (line (1·tχ))**
- The writers are each seat's moment t − 1, as in v5's td settings.
- The increment is td-spread's slot-wise TD step: gain a^r_{t−1} (with ς on z_f inside it, v4-9) times the eligibility ê^r_{t−1}, applied to the TD target (1 − γ_t) ⊙ f^r_t + γ_t ⊙ M̄_t k^r_t minus the visible map.
- The increment lands at depth b_{t−1}, decided from c_{t−1}, the writer's own context (G1, EG3's discipline). Then comes the yield.
- The bootstrap reads the visible map, so content returning from depth also enters the target.
- (2·t)'s spread V and (3·t)'s read are v5's, with M̄ and M the visible map. ϖ is unused (3·t has no ϱ slot).
- Floor, pull, bound, exponential and `gap_rates` are as above.

**Primitives used by name:** the increment-form fixed-cost exponential (`expm_fixed`, s from the host), einsum, softplus, tanh, softmax, sigmoid, exp, log1p, clip, the yield, sparsemax keys, LayerNorm, EH1's MLP 570 → 576 → 512, VIB and decoder, the percentile trackers, v5's running normaliser, and the no-gradient ratio of decayed sums (the centre z̃).

---

## In words

- **Under every association she keeps a short chain of numbers, not one** (EI6's chain, kept).
  - The top one takes what she just lived. The lower ones fill slowly from it, and they push back when new evidence stops.
  - So a contradiction is learned at once and fades back toward the long history, unless it is confirmed across spaced moments, in which case it sinks and lasts.
- **Changed in this round: the slow state of her own recent errors now says nothing when she has nothing to say.**
  - While nobody is there, and on channels she cannot see, it simply fades. Before, an absence pushed it to a fixed "everything was predictable" value.
  - Its input is measured against what has been usual for her over the last hour, not against a textbook bell curve.
- **Changed too: one moment cannot set how a whole day of absence consolidates, unless the data say it should** (the `gap_rates` arm).
- **What she can learn about long absences is limited by the training data.** How fast each level drains across a gap is learned from everything she carries into the gap. What she chooses to push deep is credited only from the last minute before a gap (§4).
- **The two numbers read from the slow state are probes.** They are not her valence or arousal, and nothing acts on them.
- Nothing names a situation, a person's behaviour or a feeling.

---

## 1. What changed from EI6

| Item | EI6 | EJ5 | Where |
|---|---|---|---|
| Momentum input on gaps and masked rows | −N_u c_ℓ, a constant offset (CCEI1 S1) | **exactly 0** (mask m̄, `where`) | line (2), M1, M2 |
| Momentum centre | the Gaussian c_ℓ | **running presence-weighted mean**, population table per level until warm | where-list, M3 |
| Signed half of the input | uncentred | centred on its own running mean | line (2) |
| Couplings | unbounded softplus | **r_max · tanh(·/r_max)**, r_max = 10 s⁻¹ | where-list |
| Exponential | matrix_exp (Padé, data-dependent degree) | **increment-form Taylor-8 with fixed s; frames fp32, gap steps fp64; checkpointed** | where-list, §7 |
| Floor nesting | claimed exact; exact only at floor none (CCEI1 m1) | **`floor_scope = plastic` test path (exact at every level); I6 closed form at `uniform`** | §3 |
| Gap-step rates | always from the last frame | **`gap_rates` arm {context, static}** | where-list, §15.1 |
| What is learned across gaps | labelled for levels beyond a day | **stated per side (forgetting / placement); gap-chunk gradient log; every level slower than 1 h labelled** | §4 |
| `write_depth`, `drain_depth` | rows | **labelled sub-rows** of erasing-or-overlaying and of `mourn.drains` | §8.5, §8.7 |
| Probes | "valence-like", "arousal-like" | **`probe_pred`, `probe_surp`: probes**; targets masked across gaps | where-list, §6 |
| H1 | logged at "off" | **logged at every level**, with h's feedback and the gap step beside it | §8.2, §7 logs |
| chain × td | reserved | **written: (1·tχ) + v5's (2·t), (3·t); counted (+15.2 %)** | line (1·tχ), §9.3 |
| Host | v4 | **v5**, `second = chain`, segment sizes as parameters | §10 |

---

## 2. Identities (private checks in /tmp/claude-0/EJ5/, numpy and scipy; not evidence)

EI6's I1–I5 stand. CCEI1 re-derived each of them. The I1 overflow note is corrected below.

- **I1 (corrected note).** EH1-S's step is the m = 2 chain. The literal product γ·e^{−Δtρ} overflows in fp32 when Δt|ρ| > 88.7 (CCEI1), not at −709, which is fp64's limit. The chain never forms that product: the exponential is computed whole.
- **I2′ (positivity and no expansion, in floating point).**
  - In exact arithmetic, e^{ΔtL} is entrywise ≥ 0 and sub-stochastic (EI6's I2).
  - `expm_fixed` keeps the off-diagonal ≥ 0 by its clamp, and the diagonal 1 + F_kk ∈ (0, 1] by construction.
  - chk5: 12,000 generators with m from 2 to 8, Δt from 0.1 s to 1 day, including every rate at the bound: 0 negative entries; column sums ≤ 1 + 1.2·10⁻⁷ (fp32) and ≤ 1 (fp64).
- **I3 (the floor is exact):** ‖e^{−Δtλ}e^{ΔtL}‖₁ ≤ e^{−Δt r_min}, as in EI6.
- **I4 (pull off, floor none):** a line attractor, as in EI6.
- **I5 (completely monotone kernel):** as in EI6.
- **I6 (the floor nesting).** Take m = 2, b̃ ≡ 0, ℓ₁ = r_λ, ℓ₂ = softplus part of r_γ, and EH1-S's r_γ = r_min + softplus(·) (EF1's form).
  - `floor_scope = plastic` reproduces S at every floor level (chk: difference 0.0).
  - `floor_scope = uniform` equals **S with its elastic leak raised by r_min** (chk: 2.4·10⁻¹⁷).
  - The difference is the factor e^{−Δt r_min} on the elastic part's own decay. At 1 per hour and a 1-h gap that factor is 0.37; on frames it is invisible (10⁻⁵).
- **M1 (the momentum decays across a gap).** On a gap step every m^i = 0, so m̄ = 0 and the input is exactly 0. Hence h_t = e^{−Δtλ_h} ⊙ h_{t−1}, bit for bit, because N·0 = 0 in floating point.
- **M2 (masked rows are neutral).** A row with m̄_p = 0 contributes 0 to both halves of the input, whatever z̃_p is.
  - So K4's covered rows, absent channels and invalid voice frames move h by nothing.
  - EI6 moved h by −c_ℓ per masked row per step.
- **M3 (zero mean at every level).** With z̃ the presence-weighted mean of ẑ over the stream's own frames, E[m̄(ẑ − z̃)] = 0 at stationarity.
  - chk: −1·10⁻¹⁷ on a synthetic stream with 40 % masked rows.
  - The level enters only through ς inside z̄. The centre is taken on the same quantity, so it is level-consistent, which is the role EI6's c_ℓ had.
  - The Gaussian value (0.534 at "off") is no longer used.
- **X1 (the exponential's accuracy).** chk4 and chk5, against scipy's expm in fp64:

  | Path | Worst absolute error | Note |
  |---|---|---|
  | frames, fp32, s = 4 | 9·10⁻⁸ (1.5·10⁻⁷ with every rate at the bound) | |
  | gap steps, fp64, s ≤ 24 | 2·10⁻¹¹ (5·10⁻¹¹ at the bound) | |
  | gap steps in fp32, same form | 1.2·10⁻⁴ | why gap steps run in fp64 |
  | plain squaring E ← E² in fp32 | 0.21 | why the increment form is used |

- **T1 (chain × td at m = 1 is td-spread's line (1·t)).** With m = 1, τ = ∞, ω = b = 1: U = M − W₀ and e^{−Δtλ}e^{ΔtL} = e^{−Δt(λ+ℓ₁)}.
  - Setting ρ = e^{−Δt(λ+ℓ₁)} gives (1·t) exactly (chk: 0.0).
  - So chain × td nests td-spread by flags, as the lived chain nests S.

---

## 3. Nestings, exact by flags (each pinned by a test)

| Setting | Equals | Test |
|---|---|---|
| m = 2, `free`, b̃ ≡ 0, a₁ = r_ζ, ℓ₁ = r_λ, ℓ₂ = r_γ − r_min, `sum`, `top` depth, τ as S, g ≡ 1, momentum off, ϖ = e₁, **`floor_scope = plastic`**, **`expm_impl = closed2`** (v5's stable two-rate closed form, called at m = 2 and b̃ ≡ 0), **`rate_bound = off`** | **EH1 setting S as v5 writes it**, at **every** floor level | TE1, bit for bit on T27's reference stream |
| as above with `floor_scope = uniform` | S with the elastic leak + r_min (I6) | TE1b: the difference equals I6's closed form to 10⁻¹² (fp64) |
| as above with `expm_impl = fixed` | S to the exponential's accuracy | TE1c: ≤ 2·10⁻⁷ on frames (fp32), ≤ 10⁻¹⁰ at gaps (fp64) |
| a_k = 0 for k ≥ 2 | EH1-S (deeper levels stay at 0) | TE2 |
| m = 1, τ = ∞ | EH1's GDN-λ/γ cell | TE3 |
| `reciprocal`, `top`, g ≡ const, leaks at level m only | Benna–Fusi chain driven by delta writes (Kaplanis et al. 2018's eq. 1–3 with exact Δt) | TE4 |
| momentum on, G ≡ 0 | the chain, with h computed and only read | TE5 |
| chain × td, m = 1, τ = ∞ | td-spread (1·t), (2·t), (3·t) (T1) | `chaintd.nest` |

- `rate_bound = off`, `floor_scope = plastic` and `expm_impl = closed2` exist only for these tests and are never trained, like v4's `loo_guard = off`.
- **A note for EJ1 on S's own floor, raised and not decided.** As written, S floors only the plastic rate. Its elastic part decays at r_λ + r_ζ, which nothing holds above r_min. Whether the record's "any permanence floor" must reach the elastic part is a fidelity question for v5's G2 row.
  - If v5 floors both parts, the trained `uniform` chain nests S bit for bit at every level, and TE1b becomes TE1.
  - Either way the comparison is printed per floor level and never pooled.

---

## 4. What it learns across gaps (CCEI2 K4, stated per side)

**The data fact.** State is carried and detached at 60-s chunk boundaries. A gap of any length is one step. About one chunk in four contains a gap step (interactions average about 3.7 min). Gradient therefore crosses a gap only inside a chunk.

**What follows for the chain: two sides, learned differently.**
- **The forgetting side is learned from everything she carries into the gap.**
  - At a gap step the loss after the gap differentiates e^{−Δtλ}e^{ΔtL}U_{t−1} with respect to L and λ.
  - U_{t−1} is the full carried state, including content written in earlier chunks (detached, but present as a value).
  - So the couplings, leaks, clock and per-row pull at the gap step learn how fast **each level's actual content** drains over that Δt, for every age of content the stream carries.
  - The gap law runs to one day, so the drain over 10 s to 1 day is identified for whatever content sits at each level at gap time.
- **The placement side is credited only from the last ≤ 60 s before the gap** (≈ 30 s on average; ≤ 120 s in the L = 1,200 run).
  - The write gains β, the depth head b, the yield threshold τ, and the clock at the steps that pushed content deep before the gap get credit only for writes inside the same chunk.
  - Content placed deep in earlier chunks is taken as given: its placement got no credit for what survived.
  - Consequence: whether the operation learns to push something deep *because* it will matter after an absence is learned only from ≤ 1–2 minutes of pre-gap material. The consolidation clock's long-range use is the weakest-identified part of the design.
- **Levels slower than about one hour** (levels 5 and 6 at initialisation) are labelled "**initialisation, plus floor row, plus ≤ 120 s of pre-gap credit**" (CCEI2 minor 1, extended to every level slower than one hour).
  - Beyond one day nothing is identified: no training life holds a longer gap.
  - The deepest leak starts at 1/(3 days) and stays mostly where the ladder put it. The floor row then decides live behaviour there (§8.3's columns).

**What follows for the momentum arm.**
- λ_h learns from the carried h at every gap step (the forgetting side): by M1, h only decays there.
- N (input selection) and the feedback G learn from within-chunk material.
- What h carries across an absence is its components slower than the gap.

**What follows for chain × td.** The same split. The TD target bootstraps from the visible map, so content returning from depth after a gap enters the target. That return is credited on the forgetting side (rates) and not on the placement side beyond the chunk.

**The gap-chunk gradient log (new; decides nothing).**
- Every 200 steps, a second backward of the loss restricted to streams whose current chunk contains a gap step (a host mask from the schedule), taken only with respect to the slow-head groups:
  - (i) couplings of levels ≥ 3;
  - (ii) leaks;
  - (iii) the clock;
  - (iv) the depth head;
  - (v) s_p;
  - (vi) λ_h, N, G.
- **Logged per group:** ‖g_gap‖/‖g‖, the projection share ⟨g_gap, g⟩/‖g‖², and the histogram of pre-gap credit length (frames between the chunk's start and the gap).
- Cost: about +0.4 % of training. Test `gapgrad.split`: the log equals the brute-force split on a synthetic batch.
- **The decisive run for any claim about content older than one minute is the L = 1,200 long run** (CCEI2 K4), for the chain and for chain + momentum (both booked, §7).

---

## 5. Comparison with existing operations

**Diagonal SSMs (S4D, S5, LRU, Mamba): the same class for fixed couplings, and a different class once transfer varies.**
- **Time-invariant couplings: the same class.**
  - In the eigenbasis of a fixed L the chain is a diagonal linear SSM per association, input at level 1, readout ω.
  - Under `reciprocal` with `top` it is the Cauer (ladder) form of a positive mixture of decays. A diagonal SSM with non-negative B_kC_k is the Foster form. Both realise the same completely monotone kernels (EI6 §5; CCEI1 confirmed).
  - **The Foster-positive diagonal map at the same m and parameter count is a full baseline (§7).**
- **Discretisation: the price of not being diagonal.**
  - S4D and Mamba step each mode by an elementwise e^{ΔA}, exact and trivially fixed in cost.
  - The chain's generator changes its eigenvectors from step to step, so its step needs the m × m exponential.
  - The fixed-cost increment form above costs about 2.6 k multiply-adds per (row group, slot) per frame, a little more than EI6's Padé estimate. That is the honest price of the one thing a diagonal SSM cannot do (next item).
- **What time-varying transfer adds.**
  - Mamba's selective Δ_t rescales every mode's decay in a channel at once: a time change e^{Δ_t A}. Between writes, the ratios among the modes' contents evolve only through their own decays.
  - A burst of the chain's clock between writes moves mass from level 1 to deeper levels with no new input. After the burst the same trace decays on a slower kernel, and **that persists without the gate staying low**.
  - In a diagonal SSM, persistence is a property of the current gate. To keep a trace, Δ_t must stay small for as long as the trace is to last, and every content in that mode ages alike. In the chain, persistence is a property of **where the content sits**.
  - The yield adds the same by size: a nonlinear overflow that no SSM has.
- **S5 and LRU** use complex diagonal spectra and can oscillate. The chain's spectrum is real and its kernel positive (I2): no rebound, no oscillation. That is a restriction, by design. The signed-diagonal map (Mamba-form B, C at the same m) is a gate baseline.
- **HiPPO-LegS** weighs [0, t] uniformly and has no stationary regime. The chain is stationary under constant writes (EI6 §5).
- **Liquid time-constant networks** (Hasani et al. 2021, from memory) make each unit's time constant input-dependent, but no content flows between units.

**Attention (KV cache):** it keeps every moment exactly and decides nothing about persistence. The chain keeps compressed traces at several depths in fixed memory across day-long gaps. EH1's store (attention over records) is orthogonal; chain plus store stays an arm.

**Linear attention, fast weights, DeltaNet, Gated DeltaNet:**
- The chain at m = 1 is EH1's GDN cell (TE3).
- Titans' momentum memory (Behrouz et al. 2024, from memory) is the two-level, one-way case.
- The chain adds depth, back-flow and gated transfer.
- Line (2) is not a momentum on the write itself (Titans' surprise momentum). It is a slow state of her own error history that feeds back on gains and the clock across all associations: a rank-r loop.

**Gated cells (LSTM, GRU) and multi-timescale RNNs (MTRNN, Clockwork RNN):** fixed or gated per-unit timescales with no mass flow under each association. Exponential forgetting given the gates.

**Memory networks (NTM, DNC):** usage-based allocation and protection. The chain has no allocation; protection is EH1's hold (an operator row).

**TD and successor maps (for chain × td).**
- The discount rows are the **horizon** axis: which future a row forecasts.
- The chain is the **age** axis: how long a learned association lasts, with a heavy-tailed kernel.
- The two are orthogonal. td-spread and td-C forget each entry exponentially (ρ).
- Kaplanis, Shanahan and Clopath (2018) drove Benna–Fusi chains with Q-learning (TD) updates. chain × td is that setting with learned, context-gated conductances, exact Δt, discount rows and a yield.

**EH5 (changeability).** For the same history, EH5 predicts a damped immediate response and the chain a plastic but transient one (EI6 §4.3; CCEI1 called it a sharp contrast). chain × vol stays refused (four assignments).

---

## 6. Data, objective, input validity, probes, and why the state carries the Principles

### 6.1 Data
- **The Seamless Interaction train split**, through the harness loader (training/data/loader.py's `Windows`): both people's 100-ms frames, **65 live channels per person** (CCEI3 m5's correction of EI6's data line):
  - face channels, head pose, voice, speech and words, as EH1's layout maps them;
  - the window's Δt and gap flags;
  - a life's reset.
- No data was opened. Shapes come from the loader's docstring and EH1's layout.
- **Lives and gaps** are the harness's: gaps 0 with p = 0.1, else log-uniform from 10 s to 1 day; lives of 4–40 interactions; chunks L = 600, long runs 1,200; state carried across chunks and reset at a new life; validation and test on the harness split, `eval_disjoint` for the final evaluation.

### 6.2 Objective
- **The harness's L_total, unchanged:** the negative log-likelihood of both people's futures at H1 over τ ∈ (0, 60] s (primary band 2–30 s; 60–120 s reported), plus β_VIB · KL, plus the harness's K4 terms (shares (0.4, 0.2, 0.4), the word clause at factor 1, (iii)'s two labelled forms).
- **Plus two probe losses** on 18 separate parameters, with stop-gradient on h. They change nothing in the operation. They are the only parameters trained by a loss outside the harness's terms, listed so in the registry (CCEI2 minor 5).
- **No term rewards his expressions.**
  - The only term about him is the likelihood of his features: a forecast, not a reward for producing them.
  - The probes' targets are her own surprise, not any feature of his.
  - There is no act path.
- **Why this objective makes the chain and h carry what the Principles ask.**
  - The only route from a moment minutes or a day ago to a forecast now is the state, so a level is paid for only if keeping content at that depth predicts these two people after that gap.
  - Every rate, the depth and the clock are heads trained by that loss. The ladder is only the initialisation.
  - §4 says exactly which half of that is identifiable from Seamless.

### 6.3 Input validity (CCEI2 K3; a harness rule, applied here)
- **Before any filter, recurrence or exponential,** every channel passes the harness's single cleaning function: z-scored, zero-filled, with per-channel validity.
  - The loader's f0 is NaN in unvoiced frames, the whole voice block is NaN where no voice hop exists, and face blendshapes are 0 without a face.
  - Validity enters m^i, so an invalid channel never writes, never enters z̄, and never moves h (M2).
  - Test `data.nan_free` (the harness's), plus `mom.mask_zero` here: NaN f0 and a missing voice block on a synthetic stream leave U, h and z̃ finite and identical to the same stream with those channels zero-filled.
- **Inside the module:**
  - every masked quantity is selected by `where`, so a non-finite value on a masked row cannot become NaN · 0;
  - Δt is finite by schedule;
  - a device-side `torch._assert_async(isfinite)` on the step's summed innovation runs every 1,000 steps, with no host sync (v4-5's discipline).

### 6.4 The probes (labelled probes)
- `probe_pred` and `probe_surp` are reads of a learned state, trained only as probes. **They are called probes everywhere, never valence or arousal** (CCEI3 ruling 11).
- **The sign anchor of `probe_pred` is her forecast loss** (her world becoming more predictable to her), a hand-chosen target, and weak. Seamless has no body. With a satiable body variable (S4 onward), that error would enter z̄ as one more row.
- **The kinship with Eldar et al. 2016 is loose** (CCEI1 m3). Their mood integrates signed reward prediction errors. N_s z̄ integrates signed feature-forecast errors, whose sign carries no valence. The probe's target, not h's input, carries the sign.
- Their targets are masked when a 30-s window crosses a chunk end or a gap, so a probe never learns across an absence it cannot see.

### 6.5 Principles served
- **Principle 2:** probes on a learned state, nothing set.
- **Principle 5:** §11's ablations.
- **Principle 10:** persistence is learned under the one likelihood.
- **The Goal's "persists across turns and days" and S6's temperament:**
  - temperament is readable as structural numbers (the chain's slowest eigenvalue per row group; h's slowest λ_h; the line-attractor score);
  - relationship-specific content lives in the hidden levels.
- **Weak or untouched:**
  - Principle 3 (EI5's and EJ4's ground);
  - Principle 6 only through the centred input: h is zero-mean, so nothing in it accumulates toward a maximum.

---

## 7. Shapes, parameters, cost, memory and GPU-hours

**Shapes (per stream):**
- U [m, 910, 128] fp32;
- h, h_w [8];
- z̃ (two decayed sums) [2, 2·910];
- L, E [14, 128, m, m], recomputed, not stored;
- λ [910];
- b [m] per writer;
- z̄, m̄ [910];
- probes: scalars.

**Parameters** (m = 6; EH1-S store-off ≈ 0.97 M is the base):

| Item | Count |
|---|---|
| coupling and leak heads (16 per row group × 14, from both seats' 512-d contexts), replacing S's rate outputs | +187 k net |
| clock head and κ_u | +14 k |
| depth head (`write_depth = learned`) | +86 k |
| ω, ϖ, C_k, s_p, τ | +1.2 k |
| **chain (momentum off)** | **≈ 1.26 M** (unchanged; r_max is a constant, and `gap_rates = static` reuses the heads' biases) |
| momentum: N (8 × 1,820), λ_h, G_β, G_g, G_y, F, x + 8, probes (18) | +19.6 k |
| **with momentum** | **≈ 1.28 M** (m = 4: 1.16 M; m = 8: 1.40 M) |
| **chain × td** (td-spread ≈ 0.95–1.0 M; its ρ heads replaced by the coupling heads; clock; depth from c_{t−1}) | **≈ 1.24–1.29 M** |

**Cost per frame** (live, B = 1, both seats, multiply-adds):
- EH1-S's items: 3.8–5.9 M.
- The exponential: 1,792 generators × 12 matmuls × 216 ≈ **4.6 M**, against EI6's 3.1 M.
  - A gap step: 32 matmuls in fp64 ≈ 12.4 M, once per gap.
- Applying e^{ΔtL}: 4.2 M.
- Visible map, write at depth, yield, ϖ read: 2.2 M.
- Momentum: 0.03 M.
- **Total ≈ 14.8–16.9 M per frame**, about 0.3 GFLOP/s at 10 Hz: well inside the Mac's live budget.
- **Training:** the exponential's backward is about 2× its forward (two matmuls per product, autograd through Horner and the squarings), plus one recompute from the checkpoint. That is about 4× the forward exponential per trained frame, **booked in the contingency below** (CCEI1 m2).
- **The gap path on the home card:** fp64 runs at 1/32–1/64 of the fp32 rate on 24-GB consumer cards. A gap step at B = 64 is ≈ 1.6 GFLOP fp64 forward, ≈ 6 GFLOP with backward and recompute, so a few milliseconds at ≈ 1 TFLOP/s fp64. On about 2.9 % of steps that is < 0.5 % of step time. It is timed in phase 0.

**Training memory** (arithmetic from shapes, not measured):
- U is 2.80 MB per stream, so 179 MB per step at B = 64.
- **v5's two-level driver with segment sizes as parameters** (CCEI2 minor 4): the chain sets (outer, inner) = (50, 7) at L = 600 and (100, 7) at L = 1,200.
  - The inner segment holds U, Ū and V per step (≈ 0.55 GB × 7).
  - The exponential is checkpointed, so it adds only L (16.5 MB per step) plus a transient during the backward: 0.18 GB fp32 on frames, ≈ 1.0 GB fp64 on a gap step, one step at a time.

| Run (B, L) | Allocated peak | With reserved headroom (+10–15 % fragmentation; CCEI2 K2) |
|---|---|---|
| chain m = 6, two-level 50/7, (64, 600) | ≈ 12.5–14.5 GB | ≈ 14–17 GB |
| chain + momentum | + < 0.1 GB | same |
| m = 8, two-level, (64, 600) | ≈ 14.5–17.5 GB | ≈ 16.5–20 GB |
| long run, two-level 100/7, (64, 1,200) | ≈ 14.5–16.5 GB | ≈ 16.5–19 GB |
| chain × td, two-level 50/7, (64, 600) | ≈ 11–14 GB | ≈ 12.5–16 GB |

- **The rule (v5's, CCEI2 K2):** `max_memory_reserved` is logged beside allocated. Two-level applies to every chain run. **B = 48 if two-level reserved exceeds 21.5 GiB** (most likely at m = 8). `expandable_segments:True`. Phase 0 pre-warms both exponential paths (fp32 frame, fp64 gap).
- A 24-GB card (≈ 23–23.5 GiB usable, less a display) holds every arm at B = 64 except possibly m = 8, which falls back to 48.

**GPU-hours.** A100-class figures are re-based from EI6's per-epoch numbers (chain m = 6: 3.6–7.4 per epoch).
- **×1.12–1.20 for the fixed-cost exponential with its backward and recompute** (CCEI2's contingency was +10–20 %), giving 4.0–8.9 per epoch.
- **Home-card factor κ_chain = 1.5–2.0, central 1.75.** The chain is state-traffic-bound (179 MB per step), so it sits at the upper half of CCEI2's ×1.3–2.0. It is measured per run type in phase 0, and both columns are quoted until then.

| Phase | Runs | A100-class | 24-GB home card (×1.5–2.0) |
|---|---|---|---|
| 0 | TE1–TE14 and the new tests (§10); `mem.phase0` at m = 6 and 8 (reserved); a 1,000-step timing of the frame and gap paths per run type, on the card | 0.5–0.9 | 0.8–1.8 |
| Gate (one-epoch subsample, 1 seed, 13 runs) | readout {top, sum, learned} × coupling {free, reciprocal} (6); m ∈ {4, 8} (2); momentum on; `mom_bias`; signed-diagonal map; **`gap_rates = static`**; **chain × td** | 6.3–13.6 | 9.5–27.2 |
| Full runs, 1 epoch, 1 seed | chain main; chain + momentum; **Foster-positive diagonal map** (same m, same parameters); EH1-S widened to 1.26 M (matched) | 14.5–29.0 | 21.8–58.0 |
| Seeds | chain main +2; chain + momentum **+2 (the third seed, CCEI2 minor 2)** | 16.6–35.0 | 24.9–70.0 |
| Long runs (L = 1,200) | chain main; **chain + momentum** (decisive for claims older than a minute, §4) | 5.8–10.2 | 8.7–20.4 |
| Evaluation | every singular-evening level, keep level, floor level, `write_depth` code, pull cell, K4 reading, `gap_rates`; H1 logs at every level; line-attractor scores; probes; recovery share; the carry metric by gap length; the gap-chunk log | 2.0–3.5 | 3.0–7.0 |
| **Total** | | **≈ 46–92, central ≈ 67** (about 2.8 days on one A100-class card) | **≈ 69–184, central ≈ 117** (about 4.9 days) |
| chain × td full run (conditional: only if the gate shows a significant flip against td-spread under Rule A) | 1 epoch, 1 seed | +4.0–8.9 | +6.0–17.8 |
| **Lean set** | gate reduced to 5 (top and sum at free; m = 4; momentum; `gap_rates = static`; chain × td); chain main, Foster-positive and matched S at 1 seed; chain main long run | **≈ 18–36, central ≈ 27** | **≈ 27–71, central ≈ 47** (about 2 days) |

- **Against EI6:** 33–66 (47) as written; CCEI2 re-priced it to 40–80 (59). This file adds the third momentum seed, the momentum long run, the `gap_rates` gate arm and the chain × td gate run.
- **Not re-booked:** EH1-S, GDN, td-spread and the harness GRU, which v5 and the harness already run and which are the baselines here.

**Baselines it must beat** (primary-band NLL, Rule A):
- EH1-S (the nesting baseline, in the same runs);
- EH1-S at matched parameters;
- the Foster-positive diagonal map;
- GDN;
- the harness GRU;
- **for chain × td:** td-spread (its nesting) and td-C.
- EH1-C and EH5-V are reported beside them.

**Decision rules** (fixed before any run; arm choices only, deciding no switch):
- **Rule A only:** significant flips only; pre-registered cells; null → the simpler arm or the code's starting value, labelled "tie".
- Cells are never pooled over floor levels, keep criteria, `write_depth` codes, pull cells or K4 readings. `write_depth` multiplies this entrant's cells by 3; EJ6 owns the grid's count and draw fractions.
- **"Simpler"** is ordered: S < m = 4 < 6 < 8; `sum` < `top` < `learned`; momentum off < on; `mom_bias` off < on. `free` and `reciprocal` are equal (both reported). `gap_rates` keeps `context` on a tie (the starting value, which nests S).
- Seeds: three per full run; a choice that flips across seeds is "unstable" and keeps the starting value.
- **r_max** is decided by the gate's alive check (share above 0.9 r_max), never by loss.

**Logs (decide nothing):**
- per row group: eigenvalues, the line-attractor score, mass per level;
- the clock against key use;
- the recovery share within 1 min, 10 min and 1 h after a revision, per `write_depth` code;
- **H1 at every level** (§8.2);
- the realised write depth;
- the probes and their losses; h's slowest λ_h; h's autocorrelation sign (the `mom_bias` oscillation);
- the bound's saturation share;
- the gap-chunk gradient log (§4);
- `max_memory_reserved` per run type;
- measured step time per path (frame, gap) and κ_chain.

---

## 8. Standing checklist (nothing decided; no default labelled as chosen)

### 8.1 K4, its shares and readings
- **Shares:** `self_write` and `k4_write` at {0, ½, 1} with p = (0.4, 0.2, 0.4), applied once, in m. The K4 phase is the last 20 % for streams born in it.
- **Readings:**
  - D172: c_w ≡ c and h_w ≡ h.
  - (i): per-moment weights (β with G_β h_w, the depth b, h_w's input) read the write context. The rates (couplings, leaks, clock, λ, `gap_rates`) read c.
  - (ii-a), (ii-b): as (i), plus keys from c_w.
  - (iii): every write quantity reads c_w and h_w. Her targets are kept or excluded in two labelled forms, ½ / ½, neither chosen.
- **The word clause** is met at `k4_write[words]` = 1 under both recorded readings; 0 is the broader third reading, labelled broader.
- **M2 makes the strict readings exact for h:** his covered rows contribute 0, not −c_ℓ.
- The probes' targets use m-weighted surprise, so his covered rows leave them wherever they leave the write.

### 8.2 The singular evening at every level, the keep criterion, the G5 column, and H1 at every level

**G1 holds.** β, the depth b and G_β h_{t−1} are decided before the moment, from the birth context and h_{t−1} (TE9). Under chain × td, b is decided from c_{t−1} (`chaintd.g1`).

| Level | The chain and the moment's size (G5 column) | Through h (arm) | Gap step (new) |
|---|---|---|---|
| **off** (ς = 1) | the full increment lands at depth b; past τ the excess **yields into level 2 and lasts longer: larger lasts longer** (the yield in the G5 column, CCEI3 m3); rates see the present (H1) | the raw z̄ moves h; later gains and the clock move with G's learned sign; a size-to-later-plasticity coupling, never on the moment itself | under `context`, the last pre-gap frame's rates set the whole gap's consolidation, so **one unusual final moment can set a day's transfer**: logged; `static` removes it |
| **learned** | = off (delta setting) | = off | as off |
| **dilute at ℓ** (Huber, one function at every level) | influence capped at ℓ, so the yield's excess is capped | the input is capped (ς z̄ ≤ ℓ); **the running centre is taken on the same capped input, so a cap does not shift h by itself** (M3) | rates still see the present: logged |
| **keep (n)** (test first on the raw innovation; criterion `common` or `own`; under chain × td, own forms {frame, outlook}) | gain 1 − (1 − β)^n at the drawn depth; kept content then fades on the chain's kernel (power-law-like) | the kept moment enters h with its level's ς; the centre includes it (every present frame enters the sums at every level, as v4-7) | as off |
| **keep with hold** | held entries frozen at every level; per `keep.decay`, `keep_vs_floor` and `keep_vs_drain` | h unchanged by holding | held entries keep factor 1 over the gap (or e^{−Δt r_min} under `reaches`) |

- **One keep code, one meaning of level** (G4). "Keep never with dilute" does not appear (G3).
- `hold_stat` is v5's to decide by fidelity; the chain offers deep-level mass as a candidate statistic without proposing it.

**H1 logged at every level (CCEI3 m5).** At off, learned, each dilute ℓ and each keep code, per stream class:
- the response of each rate-head group (forward couplings per level, back-flow, leaks, clock, s_p unaffected) to the bin-0 innovation beyond the 99th percentile;
- **beside it, h's feedback** (G_β h and G_g h against the same innovation, CCEI3 m4);
- **and the gap-step rates against the last pre-gap frame's innovation**, per `gap_rates` value.
- `rate_input = masked` is a reported gate arm at every level. These logs decide nothing.

### 8.3 The permanence floor
- The floor is r_min in the uniform leak; by I3 it bounds every content at every level.
- **Levels** are the harness's {none, 1 per week, 1 per day, 1 per hour}, at equal shares, none chosen.

| Floor level | Half-life | Left after one month | Left after one year |
|---|---|---|---|
| none | the chain's own kernel (pull per §8.6) | the chain's own | the chain's own |
| 1 per week | 4.85 d | 1.4·10⁻² | 2.3·10⁻²³ |
| 1 per day | 16.6 h | 9.4·10⁻¹⁴ | 3·10⁻¹⁵⁹ |
| 1 per hour | 41.6 min | ≈ 10⁻³¹³ (0 in fp32) | 0 |

- **Placement facts:**
  - any non-zero floor cuts the chain's long tail (levels slower than 1/r_min are idle beyond the floor's horizon);
  - the comparison with S is printed per floor level;
  - `keep_vs_floor`: `exempt` (held entries factor 1 at every level) or `reaches` (decay at r_min), ½ / ½ where hold is on.
- **The floor nesting is §3:** exact at every level through the test path, and in closed form at `uniform` (I6).

### 8.4 `seek.forecast`: every route to the forecast handle, each a registry row (CCEI2 K6)
No entrant values her acts, and no act path is wired. Every head and probe takes only the step's realised tensors, and no public function accepts a counterfactual argument (checked by signature and by a trace of the compiled graph).

| Route | What it would be | Test name for EJ6's registry |
|---|---|---|
| R-χ1 | line (3) (or (3·t)) at a counterfactual key | `guard.chain_key` (with v5's `guard.doors`) |
| R-χ2 | the hidden levels at that key (ϖᵀU k, or deep content through ω) | `guard.chain_depth` |
| R-χ3 | the depth head at a counterfactual context ("how long would this last if…") | `guard.chain_depthhead` |
| R-χ4 | h and the probes at counterfactual inputs (a route to a predictability-seeking value) | `guard.mom_probe` |
| **R-χ5 (new)** | **the step at a counterfactual Δt** ("what would survive an absence of this length"): Δt comes only from the schedule; `expm_fixed` and `chain_forget` are private to the step | `guard.chain_dt` |

All five are labelled **broader than the record's "off"** (they forbid any act path; "off" is the direct-effect form, computable nowhere yet). This is a note beside the switch, not a decision.

### 8.5 Erasing or overlaying: `write_depth` as a labelled sub-row
- **`write_depth` ∈ {top, all, learned} is a sub-row of the erasing-or-overlaying switch, not a new operator question** (CCEI3 ruling 10).
  - `all`: the increment lands at every depth, so the old content's hidden support moves too. **The erase side.**
  - `top`: the old content stays at depth and returns as the top relaxes. **This approximates overlay by blend and return, not by keeping the old content apart** (the record's overlay keeps it apart).
  - `learned`: the birth-context head decides the depth.
- **Drawn at ⅓ each; none chosen.**
- **Encoding (CCEI2 K5):** it is carried in the erasing-or-overlaying row's three-slot one-hot (v8's `cause_birth` slot): slot erase ↔ `all`, slot overlay ↔ `top` (its value unused), third slot ↔ `learned`. The mapping is printed in the entrant's u map and tested by `rows.u`.
  - This is an encoding, not a placement of `cause_birth`. The chain has no causes, so `cause_birth` as a mechanism has no place (§8.9).
- **Diagnostic cell:** the recovery share at each code, so "overlaid then returned" and "erased" are scored apart.
- **Under chain × td:** the same three codes, with b decided from c_{t−1}.

### 8.6 The prior pull on means, and the joint (pull, floor) row
- The pull here is the leaks ℓ_k and the per-row s_p, both toward W₀; the floor bounds the same rate from below.
- **"Pull off" (π_pull = 0)** sets every learned leak and s_p to 0 (override, never trained over).
  - With no floor, mass is conserved: an exact line attractor per association (I4).
  - With a floor above zero, it **raises** (v4-12's rule; "pull off with a floor above zero is undefined", CCEI3 ruling 3), so that cell is never drawn here.
- **The (pull off, floor none) cell can be drawn at no parameter cost.** The pull bit is v8's 40th slot. Whether it is drawn is EJ6's.
- With mass conserved, the deep content performs a random walk (Benna–Fusi's variance argument). The cell runs with an engineering range guard |U| ≤ 10⁴, logged when hit, which is not a permanence setting.

### 8.7 `mourn.drains` and `drain_depth`; `partner_drain`, `own.time`, `ache.ages`, ϑ_N
- **`drain_depth` ∈ {all, top} is a labelled sub-row of `mourn.drains`, not a new question.**
  - Record placement facts (CCEI3 m2): `all` reaches every level of the drained rows, which is the record's neutral scope; `top` is narrower, and back-flow from depth undoes it.
  - **No default.**
  - It is live only, because `partner_drain` is not drawn in training (neutral, as CCEE3 ruled). It is a configuration-table row with no u slot (CCEI2 K5).
- **Placement facts:**
  - under one shared map, his rows also hold what his seat wrote about her; per-partner maps (`partner_maps`) make the object his alone;
  - h mixes all rows and is not separable by source, so a drain reaches it only whole or not at all.
- **`own.time`:** the chain runs on the Δt that the absence clock supplies. Consolidation continues across an absence on that clock. Under `gap_rates = context` the absence's rates come from the last pre-gap context; under `static` from the biases. Placement fact.
- **`ache.ages`:** kept but unheld content ages on the chain's kernel. Placement fact only, attached to no row.
- **ϑ_N:** no effect; there is no generator of her acts.

### 8.8 G1–G5 and H1–H3

| Item | Status here |
|---|---|
| G1 | met: β, b, G_β h_{t−1} decided before the moment (TE9); under chain × td from c_{t−1} |
| G2 | no gate is overridden by a level; the clock and `gap_rates` are rates |
| G3 | "keep never with dilute" absent; joint rule |
| G4 | one keep code; `keep.decay` and hold their own bits |
| G5 | §8.2's table: the yield, the clock, h, and the gap step |
| H1 | **logged at every level**, with h's feedback and the gap-step rates beside it; `rate_input = masked` reported per level |
| H2 | the harness's floor levels, with the live columns |
| H3 | hold is its own bit; every level frozen |

### 8.9 Switches with no place here (the no-place list; CCEI3)
`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `omission.stings`, `attn.feeds`, `disclose.valued`, K4b beyond conditioning, K9/Q36, `send_snippets`, the habit exponents, guests' templates, `cause_birth` as a mechanism, and the singular evening's `keep_singular` beyond the keep codes above.
- None is attached to any setting, flag or row of this file. They are listed so that nobody assumes they are wired.

---

## 9. Settings rows (for EJ6's table; none chosen)

### 9.1 Operator rows and labelled sub-rows

| Row | Kind | Values | Drawn in training | u slot |
|---|---|---|---|---|
| `write_depth` | **sub-row of erasing-or-overlaying** | top, all, learned | ⅓ each | the erase/overlay three-slot one-hot (v8's `cause_birth` slot) |
| `drain_depth` | **sub-row of `mourn.drains`** | all, top | no (live only) | none |
| permanence floor | operator row | none, 1/week, 1/day, 1/hour | equal shares | v8's floor slots |
| `keep_vs_floor` | operator row | exempt, reaches | ½ / ½ where hold is on | v8 |
| prior pull | operator row (joint with floor) | on; off (floor none only; with floor > 0 raises) | EJ6's choice | v8's 40th slot |
| singular-evening levels, keep code and criterion, `keep.decay`, hold | operator rows | the harness's | the harness's | v8 |
| K4 shares and readings | operator rows | (0.4, 0.2, 0.4); readings as §8.1 | the harness's | v8 |

### 9.2 Engineering flags (arms or bounds, never operator rows)

| Flag | Values (code's starting value first) | Chosen by |
|---|---|---|
| m | 6, 4, 8 | Rule A |
| `readout` | top, sum, learned | Rule A |
| `coupling` | free, reciprocal | Rule A (both reported) |
| `gap_rates` | context, static | Rule A; tie keeps `context` |
| momentum | off, on | Rule A |
| `mom_bias` | off, on | Rule A |
| r_max | 10 s⁻¹ (20 s⁻¹ if saturated) | the gate's alive check |
| `expm_impl` | fixed (closed2 test-only) | not an arm |
| `floor_scope` | uniform (plastic test-only) | not an arm |
| `rate_bound` | on (off test-only) | not an arm |
| (outer, inner) segments | (50, 7) at L = 600; (100, 7) at 1,200 | memory (phase 0) |
| B | 64; 48 if reserved > 21.5 GiB | memory |
| `rate_input` | as EH1 | reported, never adopted |

### 9.3 Joins written or refused (with counts)
- **chain × td (written):** (1·tχ) + (2·t) + (3·t) = 296 tokens, three lines. Supported with `target = td`, `rows = discounts`, `second = chain` (spread kept as v5's (2·t)).
- **Refused, each with its count of assignments:**
  - chain × td with momentum: four ((1·tχ), (2), (2·t), (3·t));
  - chain × td-C, and chain × cert in general: four (the chain and Λ are two stacked states, plus the read);
  - chain × cause: four;
  - chain × vol: four;
  - chain × coupling (EI3 × EI6, a chain under every coupling slope): four, as CCEI1 counted.
- **Supported as an arm (no new line):** chain with EH1's store on (`target = lived`; replays write like late writers).

---

## 10. Hosting in v5, forward pass, tests

**Hosting.** `second = chain` behind v5's `Second` protocol:
- `forget` returns Ū;
- `write` writes the increment at depth with the yield, and returns z̄ and m̄;
- `mread` returns ωᵀU and ϖᵀU;
- `fast_ref` and `fast_epi` (for chain × td's z_f) return the fastest row's visible forecast at the write key, and 0, as spread does;
- `pull_means` maps to π_pull;
- `stats` feeds the trackers.

The momentum is a small module whose state (h, h_w, the centre's sums) is carried in the state dict and reset at a life's birth. `expm_fixed` is the code base's core primitive, as the EJ1 slot asks; the host supplies s and the dtype path from the schedule. Layout, lived targets, schedule, contexts, trackers, the K4 path and u are v5's. This setting does not stand alone.

**Forward pass** (inside v5's step; replaces S's `forget` and `write`; 30 lines):

```python
# second='chain' on v5. U [B,m,P,K] (P=910, K=128, 14 row groups, m levels); h,hw [B,r]; Tg [B] s; s_host,gap: host ints/bools
def expm_fixed(L, Tg, s, gap):                                   # e^{Tg L}, L [B,14,K,m,m] Metzler, |entries| <= r_max
    X = ((Tg / 2.0 ** s)[:, None, None, None, None] * (L.double() if gap else L)); I = eye_like(X); G = I
    for n in range(8, 1, -1): G = I + X @ G / n                  # Taylor of expm1 (Horner), ||X||_1 <= 1/2
    F = X @ G
    for _ in range(s): F = offdiag_clamp_min(2 * F + F @ F, 0)    # increment-form squaring: keeps slow rates (X1)
    return (I + F).float()                                       # entrywise >= 0, columns <= 1 (I2')
def chain_forget(U, h, kp, rt, Tg, H, u, W, cfg, s, gap):
    R = rt.static if (gap and cfg.gap_rates == 'static') else rt  # raw softplus rates decided at t-1 (or biases only)
    g = softplus(R.g + (h @ W.Gg.T if cfg.mom and R is rt else 0))[..., None] * (1 + W.ku * (kp[:, 0] + kp[:, 1]))[:, None]
    bd = lambda x: W.rmax * tanh(x / W.rmax)                      # bounded couplings
    L = tridiag_metzler(bd(g[..., None] * R.a), bd(g[..., None] * R.b), bd(R.l * u.pull[:, None, None]))  # [B,14,K,m,m]
    E = ckpt(expm_fixed, L, Tg, s, gap)                          # fixed shape per path; nothing syncs
    lam = u.r_min[:, None] + u.pull[:, None] * softplus(W.s_row)  # (pull off, floor>0) raised upstream (rows.u)
    Ub = exp(-Tg[:, None] * lam)[:, None, :, None] * apply_chain(E, U, W.row2grp)
    return drain(where(H[:, None], hold_decay(U, Tg, u), Ub), Tg, u)   # live only: drain_depth all|top
def chain_write(Ub, wr, H, h, u, W, cfg):
    Mb = W.W0 + einsum('gm,bmpk->bpk', W.omega, Ub, rows=W.row2grp)       # visible map
    gm = exp(clip(h @ W.Gb.T, -2, 2)) if cfg.mom else None
    D, inn = W.target.increment(Mb, wr, gm)                      # lived: Σ_i diag(ς β m inn) Â (Σβ<=1); td: (a ê^T)⊙(y1^T - Mb)
    b = W.depth(u.write_depth, wr.cbirth, W.omega)                # top|all|learned; birth context (c_{t-1} under td); ω^T b = 1
    V = Ub + b[:, :, None, None] * D[:, None]
    top = clip(V[:, 0], -W.tau, W.tau); V[:, 1] = V[:, 1] + V[:, 0] - top; V[:, 0] = top   # yield
    mb = wr.m.sum(1).clamp(0, 1)                                 # [B,P]: 0 on gap steps, masked and invalid rows
    zb = where(mb > 0, (wr.sig * wr.m * inn).sum(1) / W.zf.scale(inn), 0.)   # v5's running normaliser, no copy
    return where(H[:, None], Ub, V), zb, mb
def momentum(h, zb, mb, Tg, ctr, W):                             # line (2); again with the write-context zb for h_w
    zh = cat([zb, log1p(zb * zb)], -1); m2 = cat([mb, mb], -1); d = exp(-Tg[:, None] * W.lam_h)
    x = where(m2 > 0, m2 * (zh - ctr.read()), 0.)                # masked, centred on the running mean (M1-M3)
    return d * h + (1 - d) * (x @ W.N.T)                         # = d*h exactly on a gap step
```

- **Order:** `chain_forget`, `chain_write`, `momentum` (then `ctr.update(zh, m2, Tg)`, no gradient, after the read), then v5's read with M = W₀ + ωᵀU and ϱ = ϖᵀU k. Under chain × td, v5's (2·t) and (3·t) follow.
- The probes p = W.pp(h.detach()) and s = W.ps(h.detach()) go to the logs.

**Tests** (code tests, not experiments; nothing trains until all pass):
- **Nestings and EI6's identities:**
  - TE1, TE1b, TE1c (§3: the floor nesting at every level);
  - TE2–TE5;
  - `chaintd.nest`;
  - TE6′ (I2′ in floating point on both paths);
  - TE7 (I3 at every floor level);
  - TE8 (I4).
- **The exponential:**
  - `chain.expm_fixed`: against fp64 scipy-equivalent references, frames fp32 ≤ 2·10⁻⁷ absolute, gaps fp64 ≤ 10⁻¹⁰;
  - `chain.long_gap`: a one-day gap in the gap path is finite and within 10⁻¹⁰; the fp32 value is reported, never used;
  - `chain.no_sync`: a compiled segment containing a gap step has no graph break and no device-to-host copy; s comes from the schedule;
  - `chain.rate_bound`: every entry of L ≤ r_max; the saturation share is logged;
  - TE13: the exponential's gradient against finite differences in fp64 at 0.1 s and 1 day.
- **Momentum:**
  - `mom.gap_decays`: over a one-day gap, h equals e^{−Δtλ_h}h bit for bit;
  - `mom.mask_zero`: masked, invalid and his covered rows contribute exactly 0; NaN in a masked channel never reaches U, h or the centre;
  - `mom.centre`: on a stationary synthetic stream the mean input → 0 at every level, including dilute caps.
- **Guards, G1, H1 and the rest:**
  - TE9 (G1, and `chaintd.g1`);
  - TE10: the five routes of §8.4 by name;
  - TE11 (live parity);
  - TE12 (two-level gradient equals the reference, with segment sizes passed as parameters);
  - TE14 (the probes are detached);
  - `gap_rates.static` (the gap step's generator is independent of c_{t−1});
  - `gapgrad.split`;
  - `rows.u` (`write_depth` round trip in the one-hot; (pull off, floor > 0) raises; `drain_depth` has no slot);
  - `data.nan_free` (the harness's);
  - `mem.phase0` at m = 6 and 8, with reserved memory.

---

## 11. Ablation predictions (Principle 5; stated, not tested)

- **m → 1:** the forecast after gaps of minutes to a day loses most where the gap is longest. Forgetting is exponential; the recovery share → 0.
- **Back-flow off** under `top`: the recovery share falls. Under `sum` the loss is smaller.
- **Clock fixed** (g ≡ 1, κ_u = 0): entries in heavy use lose most at long gaps.
- **Yield off:** the size-to-persistence coupling at "off" disappears from the write. H1's route remains.
- **`write_depth = all` against `top`:** the recovery share → near 0. The loss difference is the measured cost of erasing against overlaying by depth.
- **`gap_rates = static` against `context`:** if absences' consolidation depends on how the interaction ended, `static` loses most in the first minute after a gap. If it does not, `static` ties, and the H1 gap log shows the final frame's leverage was noise.
- **Momentum off:** the shared change of learning speed after a run of large errors disappears; the first minutes of a new interaction lose most.
- **Masking off** (EI6's input, an ablation run only on the logging sub-batch): h after a long gap is pulled to a fixed point independent of what preceded it. The probe on h then reads absence as a predictability change.
- **Probes removed:** no change to any forecast (they are reads).
- **chain × td, m → 1:** td-spread exactly. The difference measures heavy-tailed age on top of the horizon axis.

---

## 12. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file entry | Used as |
|---|---|---|
| Log-spaced timescales, slow fed by fast; Benna–Fusi chain | X1 S5 | the chain and its ladder |
| Yield: elastic springs back, the excess is kept | X1 U2 | 𝒴_τ |
| Fast-weight write with momentum | X1 U1 | the two-level kinship; feedback on gains |
| Consolidation gated by how much the model changed | X2 I19 | the clock on couplings |
| Diagonal-plus-skew generator, stable by sign structure | X3 A2 | L's Metzler structure (dissipative, positive) |
| Learned forgetting hazards; power law by mixing | X3 B5 | the leaks; the kernel as a positive mixture |
| A gap is one step (exact Δt) | X3 B7 | the exponential over Δt, now at fixed cost |
| Bounded-influence weight on the innovation | X3 B11 | ς |
| Affect as reads of the operation, not state | X3 C4 | the probes |
| Multi-horizon log-likelihood of both people | X3 D1 | the objective |
| Gains from broadcast modulators | X3 D5 | G_β, G_g from h |
| v5 code base (EH1 lineage, EI1 v4 → EJ1 v5) | Report 134 | the host; td-spread's (2·t), (3·t) for chain × td |

**Primary sources.**
- Through the repository's notes, read in the original: Benna and Fusi (arXiv 1507.07580); Kaplanis, Shanahan and Clopath 2018; Nair et al. 2023; Mastrogiuseppe and Ostojic 2018; Gu et al. 2020 and 2021.
- **Eldar, Rutledge, Dolan and Niv 2016 were read through a summarising tool** (notes/eldar-2016-mood-momentum.md and eldar-2016-mood-as-momentum.md). Box 2 is used as rendered there, and nothing rests on its details (CCEI3's provenance note).
- Fusi, Drew and Abbott 2005: the abstract only.
- **From memory, said so where used:** Titans (Behrouz et al. 2024); the Cauer/Foster realisation; S5 (Smith et al. 2023); LRU (Orvieto et al. 2023); liquid time-constant networks (Hasani et al. 2021); Joffily and Coricelli 2013.
- The increment form of scaling and squaring is the identity e^{2X} − I = 2F + F² with F = e^X − I, checked privately. No source is claimed for it.
- No web search was made for this file.

**Left out, deliberately:**
- the eigen-based step (ill-conditioned at the nesting, §where-list);
- a custom backward;
- Benna–Fusi's discrete bounded variables;
- stochastic metaplastic transitions;
- a full low-rank network on activity;
- rSLDS;
- the chain under certainty, causes or changeability (four lines each);
- any separate memory loss;
- `mom_bias` as anything but a sub-arm initialised at 0.

---

## 13. What could reach Claude

Nothing is wired. The quantities a later coupling could attach to are named and not proposed: the depth profile at the present key, h's slow mode, and the probes. `send_snippets`, K9, Q36 and K4 are untouched. Principle 4 holds: no number or label from this state enters any prompt. **No fixed text for Claude is proposed.**

---

## 14. Objection table: every EI critic objection against EI6, with its repair and where it sits

| # | Critic, item | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | CCEI1 S1 | On gap steps and masked rows the centred input is −c_ℓ, not 0: a long absence sets h to a fixed state; K4 masking shifts h; c_ℓ is the Gaussian centre, not the pooled sum's | input masked by m̄ (by `where`), both halves centred on a no-gradient, presence-weighted running mean, population table per level until warm; the signed half centred too | line (2); where-list; M1–M3; `mom.gap_decays`, `mom.mask_zero`, `mom.centre` |
| 2 | CCEI1 m1 | The m = 2 nesting is exact only at floor none | test path `floor_scope = plastic` (exact at every level); I6's closed form for `uniform`; TE1 at every level; a fidelity note for EJ1 on S's unfloored elastic part | §3; §2 I6; TE1, TE1b |
| 3 | CCEI1 m2 | The exponential's backward is not booked (block form; ≈ 17 squarings at a day) | fixed-cost increment-form Taylor-8 with host s; backward via autograd, ≈ 2× forward plus one recompute, booked; eigen route considered and refused (ill-conditioned at b̃ → 0) | where-list; §7 cost and contingency |
| 4 | CCEI1 m3 | The Eldar kinship is loose; N_s z̄'s sign carries no valence | said beside the probe; the sign anchor is the probe's target | §6.4 |
| 5 | CCEI1, I1 note | The overflow threshold in fp32 is 88.7, not −709 | corrected | §2 I1 |
| 6 | CCEI1 slot | chain × td from reserved to written, if it stays three lines | written: (1·tχ) + (2·t) + (3·t), 296 tokens; nests td-spread at m = 1 | line (1·tχ); §2 T1; §9.3 |
| 7 | CCEI1 J4 | EI6 inside EI1 is exact at floor none only | as #2 | §3 |
| 8 | CCEI2 S1 | matrix_exp over 114,688 matrices per step has no fixed cost; couplings unbounded | couplings bounded by r_max·tanh(·/r_max), r_max = 10 s⁻¹ with a saturation check; two fixed-shape paths (frames s = 4 fp32, gap steps s = 24 fp64) from host integers; checkpointed; timed in phase 0; +12–20 % contingency | where-list; §7; `chain.no_sync`, `chain.rate_bound`, `chain.expm_fixed` |
| 9 | CCEI2 K1 | Budgets are in data-centre-class hours only | both columns, κ_chain = 1.5–2.0 (central 1.75), measured in phase 0 | §7 |
| 10 | CCEI2 K2 | The memory rule must read reserved memory | reserved logged; two-level always; B = 48 above 21.5 GiB; expandable segments; both exponential paths pre-warmed | §7 |
| 11 | CCEI2 K3 | NaN inputs (f0, voice block) before any recurrence | the harness's cleaning function first; `where` on every mask; device-side finiteness assert; `mom.mask_zero` | §6.3 |
| 12 | CCEI2 K4 and minor 1 | Persistence beyond a minute is learned only from gaps inside a chunk; K4 binds EI6 most | the forgetting side and the placement side stated separately; every level slower than 1 h labelled; the gap-chunk gradient log; both long runs decisive | §4; §7 |
| 13 | CCEI2 K5 | `write_depth` needs a u place; `drain_depth` has no slot; the pull bit | `write_depth` in the erase/overlay one-hot with a printed map; `drain_depth` a configuration-table row; the pull at v8's 40th slot | §8.5; §8.7; §9.1 |
| 14 | CCEI2 K6 | The four routes to the forecast handle should be registry rows | five named rows (one new: a counterfactual Δt) with test names | §8.4 |
| 15 | CCEI2 minor 2 | Rule A's three seeds for momentum | the third chain + momentum seed booked | §7 |
| 16 | CCEI2 minor 3 | `write_depth` multiplies Rule A's grid by 3 | stated; cells never pooled over codes; EJ6 owns the grid count and draw fractions | §7 rules; §8.5 |
| 17 | CCEI2 minor 4 | Segment sizes differ from EI1's | v5's driver takes (outer, inner) as parameters; the chain's values stated; TE12 with parameters | §7; §10 |
| 18 | CCEI2 minor 5 | The probes carry their own losses | listed in the registry as the only parameters trained by a non-harness loss; TE14 | §6.2 |
| 19 | CCEI2 §4 | Line (2) should read v5's normaliser, not a second copy | `W.zf.scale` is v5's normaliser | where-list; §10 |
| 20 | CCEI3 m1 | `write_depth`'s overlay mapping is approximate | labelled a sub-row of erasing-or-overlaying; "`top` approximates overlay by blend and return, not kept apart"; equal shares; recovery-share diagnostic | §8.5; §9.1 |
| 21 | CCEI3 m2 | `drain_depth` must be labelled | labelled a sub-row of `mourn.drains`, no default; the placement facts as the record states them | §8.7; §9.1 |
| 22 | CCEI3 m3 | The yield belongs in the G5 column | carried into §8.2's G5 column | §8.2 |
| 23 | CCEI3 m4 | h's feedback is a size-to-later-plasticity coupling | logged beside H1 at every level | §8.2; §7 logs |
| 24 | CCEI3 m5 | H1 logged at "off" only; the data line is inconsistent | H1 at every level (with the gap step); the data line corrected to 65 live channels per person | §8.2; §6.1 |
| 25 | CCEI3 ruling 11 and P2 | The valence-like probe is a probe, not a valence | renamed `probe_pred` and `probe_surp`; "never her valence or arousal" | where-list; §6.4 |
| 26 | CCEI3 provenance | Eldar was read through a summarising tool | said in the source note | §12 |
| 27 | CCEI3 note 6 | The deep rates are set by initialisation, then learned | no ruling was needed; §4 states which side is identifiable | §4 |
| 28 | CCEI3 checklist | The no-place list must not be attached to anything | restored, attached to nothing | §8.9 |

---

## 15. Own objections, each with a repair

1. **One frame can set a day.** Under `context`, the rates decided at the last pre-gap frame govern the whole absence. A singular final moment would then set a day's consolidation: H1 multiplied by Δt.
   - *Repair:* the `gap_rates` arm (`static` uses biases only), logged at every level, under Rule A.
   - Neither value is a switch. The singular-evening rows stay as they are.
2. **The increment form clamps the off-diagonal.** That is a projection with zero gradient where it binds.
   - *Repair:* it binds only at round-off (0 negatives found unclamped in chk3), and its trigger count is logged. If it ever binds above 10⁻⁶, the step falls back to fp64, labelled.
3. **The running centre makes h relative to her last hour.** A slow drift in her error level is read as zero after about an hour, so h cannot carry an absolute surprise level longer than that.
   - *Repair:* stated as what h is (momentum relative to recent experience, as in Eldar's account). The centre's window is engineering. An arm at 1 day is not proposed, because the population table would then dominate early life.
4. **chain × td's bootstrap reads returned depth.** Old content that resurfaces enters the TD target and is propagated over discounts, which strengthens old outlooks without new evidence.
   - *Repair:* that is the operation's claim (age and horizon interact). The recovery share is logged under td too, and `write_depth = all` removes it, scored at every code.
5. **Fp64 on the home card.** Consumer cards run fp64 at 1/32–1/64.
   - *Repair:* fp64 is used only on gap steps (about 2.9 %), costed at < 0.5 % of step time, and timed in phase 0. If it is slower, gap steps can run in fp32 at s = 24 with the increment form (1.2·10⁻⁴ absolute, X1), reported, never silently.

---

## 16. Open

- **For EJ1 (v5):**
  - `expm_fixed` as the core primitive with host s and the two paths;
  - `Second.write` returning (z̄, m̄);
  - the fidelity note on S's elastic floor (§3).
- **For EJ6 (harness v9):**
  - the rows of §9.1 (the `write_depth` encoding, `drain_depth` as a table row, the pull cell);
  - the five registry rows of §8.4;
  - the cell multiplier for `write_depth`;
  - the gate runs `gap_rates` and chain × td;
  - both GPU-hour columns.
- **For the critics:**
  - whether ẑ stacked in line (2) counts as written (it is in the line);
  - whether the `gap_rates` arm leans on `own.time` (it changes which context sets the absence's rates, not the clock).
- **Not proposed:** chain plus EH1's store beyond an arm; any join of four lines.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
