# ET5: the turn-taking projection final (J-vp on v10.5), with J-vp-n written, counted and booked

Designer ET5, round ET, 2026-12-22. Slot: row ET5 of op-round-ET/00-brief.md. **Deepens ES3** (op-round-ES/ES3-turn-taking-run-ready.md, J-vp). Read for this file: the ET brief; problem-core-operation.md (the operator decision of 2026-12-21, last section); brief.md at the repository root (there is no research/mechanism/brief.md); the top of report.md (summary, the open list with its context notes, Report 144); critic-CCES1.md, critic-CCES2.md and critic-CCES3.md; ES3 in full; ES2 (the body law 𝒮, its where-list, CCES1's and CCES2's ES2 sections) and ES5's J-rp-hq lines and propositions (for the need port); ES1 (v10.4, harness v18: V2.pk, the gap sub-step, the engineering registry); EQ6 §9 and §11 (to size the V-J block). training/data was not reopened (ES3, CCER2 and CCES2 took the shapes from README.md and loader.py). **No data was opened. Nothing was trained, simulated or run on data.** ET1 writes v10.5 in parallel; §9 states what this file needs from it.

**Private files** in /tmp/claude-0/ET5/ (none of this is evidence): len.py and cnt.py (CCEH1's script, copied unchanged from /tmp/claude-0/ES3/), eq.md and eq2.md (this file's display blocks), chk.py (the centred projected step on random states; the block scan's matrix form against the sequential clipped loop; the need key's bit-equality at d̂ = 0 in fp32; parameter and state arithmetic), price.py (both price footings), fwd.py (§7.1's forward pass, line-counted).

**Web:** none this round. ES3 checked the VAP sources (arXiv 2205.09812, 2401.04868, 2403.06487, 2209.05161); every other citation here is from memory and says so where it carries a claim.

## Count and length, first

- **Equations: three display lines, three assignments, in every setting** of this file. **J-vp (ET5 main):** (1) projection, (2) memory, (3) read. **J-vp-n:** (1·n) projection and body, (2) memory (identical to the main line), (3·n) need-keyed read. Under `strong` and `complete`, the block (1s) is EQ6's and ES3's, byte for byte: the shared reading R, counted on both R footings as the record does, not a fourth line.
- **Counting convention:** CCEB1's as kept through CCEN1's R-N1 and CCEO1's rulings R-O1 to R-O6; R on both footings (R-O2); CCER1's state-rule column R-R1 (context, not a test); CCES1's ruling R-S1 (a tuple of independent recurrences is one line, flagged "independent components"). Tokens from CCEH1's script, copied unchanged, run over this file's display blocks with labels (as ES3 and CCES1 counted). Every state- or input-dependent term is displayed; parameter-only terms (U_r's normalisation, M₀'s parametrisation, the radii), schedule facts (the gap sub-step, the keep flag, window validity) and logs read by nothing go in the where-list.

| Setting | Lines (tokens) | Weak | Strong, R sym. | Strong, R wr. | **Against ES3 (same footing)** | State rules |
|---|---|---|---|---|---|---|
| **J-vp, ET5 main** | (1) 145, (2) 167, (3) 60 | **372** | **392** | **475** | **identical (0 tokens, 0 %)** | 2 (h, M) |
| arm `vap.write_at = fresh` (reported only) | (1), (2·f) 197, (3) | 402 | 422 | 505 | identical to ES3's arm | 2 |
| **J-vp-n** (the memory read keyed by need, on ES2's body law) | (1·n) 364, (2) 167, (3·n) 114 | **645** | **665** | **748** | +273 over J-vp (+73 %); CCES1's estimate ≈ 600 / 620 / 700 | 3 (h, M, b) |
| J-vp-tc·c (co-hosting with EQ6, the clip centred) | (1·vt) 302, (2·vt·c) 322, (3·vt) 245 | 869 | 889 | 972 | identical to ES3's J-vp-tc | 5, independent components |

- **ET5 main is exactly as long as its parent ES3.** The one display change, the clip centred at the cell's own relaxation target (CCES3's repair), moves M̄₀ outside the clip: ES3's `clip_{ρ_M}(M̄₀ + a^M(M − M̄₀) + …)` becomes `M̄₀ + clip_{ρ_P}(a^M(M − M̄₀) + …)`, the same symbols in another order. CCES3 estimated about +8 tokens for a form that wrote ρ_M/2; the form here, with its own radius name, costs 0. Every other repair is a where-list item, a schedule fact, a harness item, a test or a label.
- **J-vp-n** is longer than CCES1's estimate by 45 tokens because it displays ES2's step operator 𝒮 and the body's input map ĝ in full (so that the body is one parametrisation with [P-ET2] and [P-ET3], `body.law_shared`). It is shorter than ES5's J-rp-hq (698 / 777 on the R sym. / R wr. footings) by 33 / 29. Weak here means the displayed lines with ĝ in its displayed (strong) form, as ES2 displays it; under `weak` ĝ is (m ⊙ f, m).
- **J-vp-tc·c** keeps ES3's count: the centred clip is 0 tokens in (2·vt) too.

---

## The three equations

**J-vp, ET5 main.**

$$
\textbf{(1) projection}\qquad \pi_t=\operatorname{softmax}\big(U_\pi h_t+U_r^{\top}M_{t-1}^{\top}k_t\big),\quad h_t=a_t\odot h_{t-1}+(1-g_t)(1-a_t)\odot W_h\big[\xi^{\circ}_t;\ \xi^{\bullet}_t;\ \xi^{\circ}_t\odot\xi^{\bullet}_t\big],\quad a_t=e^{-\Delta t_t\,\mathrm{softplus}(W_a[\xi^{\circ}_t;\,\xi^{\bullet}_t]+b_a)},\quad k_t=\mathrm{nrm}(W_k h_t),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big)
$$

$$
\textbf{(2) memory}\qquad M_t=\bar M_0+\operatorname{clip}_{\rho_P}\Big(a^M_t\,(M_{t-1}-\bar M_0)+m_s\,k_s\big(U_r(\hat y_s-\pi_s)\big)^{\top}\Big),\quad s=t-H-1,\quad \hat y_s=\mathrm{onehot}\Big(\big[\mathbb 1\big[\tfrac{1}{|\beta_j|}\textstyle\sum_{i\in\beta_j}\mathbb 1[w_v^{\top}x^r_{s+i}+b_v>0]>\tfrac12\big]\big]_{r,j}\Big),\quad m_s=\varsigma_s\,n_s\,\sigma(w_\eta^{\top}h_{s-1}+b_\eta),\quad a^M_t=e^{-\Delta t_t\max(\mathrm{softplus}(w_M^{\top}h_{t-1}),\,r_{\min})}
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h_t;\ U_r\pi_t;\ M_t^{\top}k_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**J-vp-n** (line (2) is the main line, unchanged; (1·n) adds the body to (1) as a tuple; (3·n) keys the memory read by the need):

$$
\textbf{(1·n) projection and body}\qquad \big(\pi_t,\ b_t\big)=\Big(\operatorname{softmax}\big(U_\pi h_t+U_r^{\top}M_{t-1}^{\top}k_t\big),\ \mathcal S_{\Delta t^b_t}\big(b_{t-1};\,\hat g_t,\,\mathbb 1^{\rm gap}_t\big)\Big),\quad h_t=a_t\odot h_{t-1}+(1-g_t)(1-a_t)\odot W_h\big[\xi^{\circ}_t;\ \xi^{\bullet}_t;\ \xi^{\circ}_t\odot\xi^{\bullet}_t\big],\quad a_t=e^{-\Delta t_t\,\mathrm{softplus}(W_a[\xi^{\circ}_t;\,\xi^{\bullet}_t]+b_a)},\quad k_t=\mathrm{nrm}(W_k h_t),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_\iota\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\quad \hat g_t=\big[\hat g^{\circ}_t;\ \hat g^{\bullet}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

$$
\textbf{(3·n) need-keyed read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h_t;\ U_r\pi_t;\ M_t^{\top}q_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad q_t=\mathrm{nrm}\big(W_k h_t+W_d\,\hat d_t\big),\quad \hat d_t=\big[\theta-b_t\odot e^{-T_a\odot\ell(\hat g_t,0)}\big]_+
$$

**Under `strong` and `complete`**, both seats' code inputs are read through her body map (EQ6's and ES3's (1s), unchanged; R's π_k are its component weights, not the projection):

$$
\textbf{(1s)}\qquad x^{r}_t=\big[R(y^{r}_t,m^{r}_t);\ m^{r}_t\big],\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\quad \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big)
$$

**Reported arm `vap.write_at = fresh`** (never chosen by loss): ES3's (2·f) with the same centred clip, `M_t = M̄₀ + clip_{ρ_P}(a^M_t(M_{t−1} − M̄₀) + m_s k_s(U_r(ŷ_s − π̃_s))ᵀ)`, π̃_s = softmax(U_πh_s + U_rᵀM_{t−1}ᵀk_s), the rest of the line as (2): 197 tokens, identical to ES3's arm.

**J-vp-tc·c** is ES3 §8's three lines with one change in (2·vt): its M component is written `M̄₀ + clip_{ρ_P}(a^M_t(M_{t−1} − M̄₀) + m^v_s k_s(U_r(ŷ_s − π^v_s))ᵀ)` (322 tokens, as ES3's). §3 gives its block.

**Order at each frame t** (ES3's, with v10.5's gap reference first):
0. **Gap sub-step** (only where `inp.gap = 1`, the host branch on `sch.any_gap`, v10.5's per-frame reference): lines (1) and (2) once with g = 1, ξ = 0, Δt = κ_u(Δ) and no write (every pending window spans the gap, so every m_s·ok = 0); in J-vp-n the body takes 𝒮 at the absent frame (x = the absent frame's ĝ, γ = 1) for κ_u(Δ)(1 − 𝟙^held), as [P-ET2] does; the code window is cleared; the ring's pending moments are invalidated. Then the frame's own step on the real frame with g = 0, γ = 0, Δt = 0.1 s. Nothing of the real frame is dropped, and the real frame is never read with the gap flag.
1. Line (2) writes moment s = t − 21, whose two-second future (frames s + 1 … s + 20) has just closed.
2. Line (1) (or (1·n)) forms the projection at t from M_{t−1}; in J-vp-n the body steps on the real frame.
3. Line (3) (or (3·n)) reads from M_t.

### Where-list (ES3's holds; changes marked ▲)

**Line (1).** As ES3: seats r ∈ {∘ her, • him}; x^r_t the 49-d reading under `strong` / `complete`, the 68 raw features under `weak`, with validity; E EQ6's causal convolution over 8 frames (in → 128, GELU, 128 → 32, one weight set per input type, both seats, learned seat offset 2 × 32); ξ^r_t = 0 for an absent seat; h ∈ ℝ¹²⁸ an input-gated diagonal linear recurrence; the product ξ°⊙ξ• the only cross-person interaction before the head; π_t ∈ Δ²⁵⁵ over 2⁸ joint patterns of four bins per person over 2 s (β₁ = {1, 2}, β₂ = {3 … 6}, β₃ = {7 … 12}, β₄ = {13 … 20}; the VAP grid, confirmed by ES3); H = 20; U_π ∈ ℝ^{256×128}; k_t unit L2; M ∈ ℝ^{32×50}; logits and softmax in fp32.
- ▲ **U_r = Ũ_r / max(1, σ_max(Ũ_r))**, with σ_max the **exact** largest singular value of the 50 × 256 matrix (`torch.linalg.matrix_norm(Ũ_r, ord=2)`), computed in the forward of each optimiser step and differentiated through, as spectral normalisation differentiates through its estimate (Miyato et al. 2018, from memory). This replaces ES3's eight power iterations, which converge from below (CCES2 ES3-T1). Cost: one SVD of a 50 × 256 matrix per optimiser step, negligible. Parameter-only. ‖U_r‖₂ ≤ 1 to fp32 rounding at every step from the first; tied in the write and the read.

**Line (2).**
- ▲ **The clip is centred at the cell's own relaxation target** (CCES3 §3.5, ruling 1): M_t = M̄₀ + clip_{ρ_P}(D_t), D_t = a^M_t(M_{t−1} − M̄₀) + m_s k_s(U_r(ŷ_s − π_s))ᵀ, with clip_ρ(X) = X·min(1, ρ/‖X‖_F) (the norm-clip primitive). **The bound moves only partner content D = M − M̄₀; the pull's destination is never moved by a write.** ρ_P = 8 (engineering, pre-registered, never chosen by loss; ES3's radius, so that at pull off this line is ES3's line bit for bit).
- ▲ **M₀ inside a ball of radius ρ₀ = 4** (ES3's half ball, renamed): M₀ = ρ₀ · M̃₀ / max(1, ‖M̃₀‖_F), parameter-only. Then (i) at birth M = M₀ lies in the ball about M̄₀ at either pull (distance 0 at pull on, ≤ 4 at pull off); (ii) a drain to M₀ never needs the clip; (iii) ‖M_t‖_F ≤ ‖M̄₀‖_F + ρ_P, so the tilt's logits are bounded by **12 nats at pull on and 8 at pull off** for every parameter value and life length (‖U_rᵀMᵀk‖₂ ≤ ‖M‖_F with ‖U_r‖₂ ≤ 1 and ‖k‖ = 1). Label: "the bound on partner content is the same in every (pull, floor) cell; the total tilt differs only by the population tilt that the pull keeps".
- ▲ **`vap.clip_share`** (the share of writes the clip shortens) is logged **per (pull, floor) cell and per ς level** (CCES3), read by nothing. ▲ **`vap.recentre`**: if the operator changes the pull row during a life, the next write projects onto the new ball; that frame is logged, and the descent statement of §1.2 is not claimed for it.
- ŷ_s by the field's majority rule (ties inactive), carrying no gradient; m_s = ς_s n_s σ(w_ηᵀh_{s−1} + b_η) ∈ [0, 1], every factor fixed before moment s's window opens (G1, H1); m_s·ok_s = 0 if any frame in s … t − 1 is present-masked or gap-folded. The relaxation target M̄₀ ∈ {M₀ (pull on), 0 (pull off)}; birth at M₀ at either pull; a drain returns M to M₀ whatever the pull; r_min is the permanence-floor row's clamp; the decay runs in the increment form; M in fp32. Ring: 21 pending moments × 85 numbers (1,785).

**Line (3).** As ES3: D_θ, VIB, Π, κ_t, φ(τ) the harness's; Π's input 230 wide; read under `p3.kappa_inverse` with `strong`.

**J-vp-n only (lines (1·n), (3·n)).**
- **Her body b_t ∈ (0, 1)⁸**, her seat only (the need is hers), stepped by ES2's exact zero-order-hold operator 𝒮 under the intake rate ι(x) and the load rate ℓ(x, γ) (ES2's k(x) renamed ι, since k_t is the key here; ES2's ρ(·) and ES5's Λ(·) are the same rate map, written Λ). MLP_ι: 260 → 128 GELU → 8; MLP_ℓ: 261 → 128 GELU → 8; rates in [r_lo, r_b], r_b = 1 s⁻¹, r_lo = 1/172,800 s⁻¹ (engineering, ES2's). **The rates read ĝ and the gap flag only, never b, d̂, M, h, π or any read** (X2 I23). ĝ_t = [ĝ°_t; ĝ•_t] ∈ ℝ²⁶⁰, each person's frame as her own body would show her reading of it (ES2's map; (m ⊙ f, m) under `weak`); the absent frame x_∅ has ĝ = (0, 0) on both halves (ET2's `BodyLaw`); m^p carries presence × validity × K4 at `k4_write` × `self_write`. **One body law** with [P-ET2] and [P-ET3]: the same 𝒮, the same ĝ, the same rate map, absent-frame gap step and birth at 𝒮's balance at the absent frame (`body.law_shared`; trained separately in each family, labelled).
- **The need d̂_t ∈ [0, ξ_max)⁸**: her anticipated lack per variable over the learned horizon T_a under the present load alone, exactly 0 on every variable at or above its level. θ = ξ_max σ(θ̃), ξ_max = 0.9 (engineering); T_a = 60 s · σ(T̃_a); the load is read at γ = 0 (the real frame's). The ramp's forward is exact; its backward is the parenthesised straight-through surrogate `relu(u) + (sp(u) − sg(sp(u)))` with sp(u) = softplus(β_r u)/β_r, β_r = 10 (ET2's `BodyLaw` constant for a lack that enters linearly; engineering), so the forward is bit-equal to relu (CCES1 ES2-m1). The ramp is linear, so the cubic damping of ES2's L⁴ drive (CCES1 ES2-S1) does not arise: the surrogate gradient to θ_v at d above the level is σ(−β_r d), 0.047 of its value at the level at d = 3/β_r = 0.3 (CCES2's reading of ES5's ramp).
- **The read key q_t = nrm(W_k h_t + W_d d̂_t)**, W_d ∈ ℝ^{32×8}, initialised 𝒩(0, 1/8) per entry (CCES2 ES5-T1: at zero the body would see no gradient), pre-registered. **W_d d̂ is computed as its own product and added** (`vpn.read_key_split`), so at d̂ = 0 the key equals k_t bit for bit (§2.2). **Only the read uses q_t; the projection, the write and the ring use k_t.**

---

## In words

- **Her state holds a calibrated projection of who of the two will be vocalising in each of four bins over the next two seconds**, one distribution over the 256 joint patterns, so overlap and shared silence are each one outcome. It is computed from a short recurrent summary of both persons' recent behaviour, read through her own body map.
- **Beside it she keeps a small, bounded memory of how this partner's turns have departed from the population's projection.** Each moment is written once its two-second future has closed, by the difference between the pattern she read happened and the pattern she had projected, keyed by where the dyad stood when she projected it. A moment that went as projected writes nothing.
- **The bound now limits only what this partner has written**, measured from where the memory relaxes to in the operator's chosen cell. The population's own tilt, kept when the pull is on, is never shrunk by a write.
- **In J-vp-n she also carries eight unnamed slow numbers, her body**, filled and drained by what both people are doing as her body map reads it. Where a number is expected to fall below its learned level, that lack tilts **which part of the partner memory she reads** into her forecast of both people over the next half minute. It writes nothing, moves no projection and enters no loss; when nothing is short, her read is exactly the read with no body.
- **What any of this holds is learned and never named.** Nothing in the operation names a partner, a situation, an act, a behaviour, a need or a feeling; the loader's turn fields are read by nothing.

---

## 1. The slot's repairs to J-vp

### 1.1 The centred clip (CCES3 §3.5, ruling 1)

**The objection.** ES3's clip projects M onto a ball about 0, the pull-off target. At pull on, whenever it binds it shrinks the population tilt M₀ along with this partner's content: a write-driven drift toward the other cell's destination.

**The repair, at 0 tokens.** M_t = M̄₀ + clip_{ρ_P}(a^M_t(M_{t−1} − M̄₀) + m_s k_s(U_r(ŷ_s − π_s))ᵀ). What it gives, for every parameter value:
- **No write moves the pull's destination.** With the write switched off (m ≡ 0), D_t = a^M_t D_{t−1} with 0 < a^M ≤ 1, so ‖D_t‖_F ≤ ‖D_{t−1}‖_F ≤ ρ_P and the clip is the identity: the relaxation toward M̄₀ is exactly ES3's at both pulls (the clip can bind only on a frame that writes).
- **Pull off is ES3, bit for bit** (M̄₀ = 0: the line is ES3's line), `nest.es3_pull_off`. Pull on differs from ES3 only on frames where either form's clip binds (ES3's at ‖M‖_F > 8, this one at ‖M − M₀‖_F > 8).
- **Every (pull, floor) cell stays definable:** birth at M₀ and the drain to M₀ lie in the ball about either target (‖M₀‖ ≤ ρ₀ = 4 < ρ_P = 8). The floor sets the rate clamp r_min in a^M and nothing else; the ball is independent of the floor (label: "not a permanence floor and not a cap chosen for any switch").
- **Bounded:** ‖M_t − M̄₀‖_F ≤ 8; ‖M_t‖_F ≤ 12 at pull on, ≤ 8 at pull off; the tilt's logits move by at most these many nats.
- **What it is not** (label, CCES3): "the centred bound is neither a permanence floor nor an erasing setting; it scales the whole of this partner's content, old and new alike, and never the population tilt". `vap.clip_share` per (pull, floor) cell and per ς level is printed beside the joint row, read by nothing.

**The alternative not taken.** CCES3's 0-token label on ES3's uncentred form ("when the ball binds at pull on, her memory is shrunk toward the population head's projection without the population tilt"). The centred form is taken because it is also 0 tokens.

### 1.2 The write's monotonicity at its true scope, and exact σ_max (CCES1 ES3-m2, m3; CCES2 ES3-T1)

**What holds** (re-derived; checked privately on 20,000 random states, not evidence). With logits ℓ(M) = U_πh_s + U_rᵀMᵀk_s and CE_s(M) = −log softmax(ℓ(M))_{ŷ_s}, ∇_M CE_s = −k_s(U_r(ŷ_s − softmax(ℓ(M))))ᵀ. CE_s is convex in M with an L-Lipschitz gradient, L ≤ ½‖k‖²‖U_r‖₂² ≤ ½ (the cross-entropy Hessian in the logits has spectral norm ≤ ½). Let 𝔹 = {M : ‖M − M̄₀‖_F ≤ ρ_P}, convex.
- **Statement (replacing ES3 §1.2's).** For every parameter value: **each write is a projected descent step on its own label's loss CE_s, at the point where its gradient is taken, with the decay off.** That is, for M ∈ 𝔹 and 0 ≤ m ≤ 2/L, CE_s(Proj_𝔹(M − m∇CE_s(M))) ≤ CE_s(M). The fresh arm's gradient is taken at the current memory M_{t−1} (decay off: the statement applies); the main (`formed`) write's gradient is taken at M_{s−1}, where π_s was formed, so the statement applies there. **As applied, neither write is a descent step on any one function:** the main write applies a gradient taken at M_{s−1} to the decayed point a^M(M_{t−1} − M̄₀); the fresh write applies a current gradient to a decayed point. As applied, each write is bounded in norm by m_s‖k_s‖‖U_r(ŷ_s − π_s)‖ ≤ m_s√2.
- **The sharper constant (CCES1).** Non-increase needs only m ≤ 2/L, i.e. with m ≤ 1, ‖U_r‖₂ ≤ 2. The exact σ_max gives ‖U_r‖₂ ≤ 1, a factor 2 of margin; the power-iteration underestimate is gone in any case. Private check: the largest change of CE_s over 10,000 states each at ‖U_r‖₂ = 1 and at the boundary ‖U_r‖₂ = 2 (m ≤ 1, M̄₀ either target, M anywhere in 𝔹) was −5·10⁻⁶ and −4·10⁻⁵; no increase.
- **Staleness, worded exactly (CCES1 ES3-m3).** ‖U_r(π̃_s − π_s)‖ ≤ ½‖M_{t−1} − M_{s−1}‖_F: "the stale residual differs from the fresh one by at most half of how far the memory moved, **by decay and writes**, during the window". `vap.stale_gap` logs the ratio on validation, read by nothing.
- **Tests (phase 0b):** `vap.write_stable` (fresh at M_{t−1}, formed at M_{s−1}, decay off, both pulls, ‖U_r‖₂ printed per checkpoint, max over the run ≤ 1 + 10⁻⁶); `vap.sigma_exact` (U_r's σ_max against an fp64 SVD to 10⁻⁶); `vap.ball_centred` (‖M − M̄₀‖_F ≤ ρ_P after every write, at every (pull, floor) cell and after a drain; ‖M₀‖_F ≤ ρ₀); `vap.no_write_no_clip` (with m ≡ 0, the clip never binds, bit for bit against the unclipped decay).

### 1.3 The exact fast path for the clipped block scan, and its timing plan (CCES2 ES3-T2)

**The objection.** With the clip, the 21-step M scan inside a block is not affine; written as 21 unfused steps it is 609 small launches per 600-frame chunk, and ES3's chunk-batched price would not hold.

**The fast path (exact in arithmetic).** Inside a block b of length H + 1 = 21, every decay a^M_t (from h, a scan over inputs only) and every write W_t = m_s k_s(U_r(ŷ_s − π_s))ᵀ (from the previous block's ring and the block's readings) are known before the block's M is formed. Write D_t = M_t − M̄₀ and the unclipped recursion D′_t = a^M_t D′_{t−1} + W_t from D′_0 = D_0.
1. **Matrix form, no division:** with c_t = Σ_{j ≤ t} log a^M_j, L_{t,i} = exp(c_t − c_i) for i ≤ t (exponents ≤ 0, so no overflow) and P_t = exp(c_t), D′ = L W + P D_0: one batched [B, 21, 21] × [B, 21, 1,600] product per block (the chunked form of a scalar-decay linear recurrence, as in state-space-duality kernels; Dao and Gu 2024, from memory).
2. **Check:** n_t = ‖D′_t‖_F for every t in the block.
3. **Exactness (by induction):** if n_t ≤ ρ_P for all t ≤ j, the clip was the identity on steps 1 … j, so D_t = D′_t there. **If the first step whose norm exceeds the margin is j\*, the block is exact up to j\* − 1, and the sequential fused loop runs from j\* to the block's end** (not the whole block).
4. **Floating point:** the matrix form and the loop round differently, so the fast path is accepted only while n_t ≤ ρ_P(1 − 10⁻⁵); within that margin the sequential clip is also the identity up to rounding. Private check (not evidence): on 2,000 random blocks, where the fast path applied (854), its largest relative difference from the sequential clipped loop was 2·10⁻¹⁵ in fp64.
5. **Gap frames** split a block at the gap (the sub-step first), as ES3 §6.2; the fast path runs on each piece.

**How often the fallback runs.** A block falls back if any of its 21 writes binds: with a per-write clip share p, about 1 − (1 − p)²¹ of blocks (p = 0.001: 2 %; p = 0.01: 19 %; p = 0.1: 89 %). `vap.clip_share` predicts it; `vap.fallback_share` is logged per block, read by nothing.

**Timing plan (phase 0a, `perf.block_profile`, on the home card, synthetic tensors at B = 64, L = 600):** three variants of the M scan timed at forced fallback shares {0, 0.02, 0.2, 1}: (a) the sequential fused kernel (one kernel, 21 steps, on [B, 32, 50]); (b) the matrix form with check and partial fallback to (a); (c) the unfused 21-step loop (the launch-bound reference). **Booking rule (pre-registered):** the filed (launch-bound) footing is booked until the profile runs; the chunk-batched footing replaces it only if (a) or (b), at the fallback share that `vap.clip_share` shows at the gate, measures at or below the chunk-batched estimate's M-scan share (W 0.2 of the run) plus 25 %. `slot.conform.chunk_vs_step` checks (a) and (b) against §7.1's loop to 10⁻⁵ relative at L = 600, with an fp64 loop beside; `vap.fast_path_exact` checks (b) against (a) on blocks forced to bind at a chosen step.

### 1.4 The leak rule: one rule, the phase-only criterion printed (CCES1 ES3-m1; CCES2 ES3-T3, O-5; CCES3 ruling 3)

- **V2″ is withdrawn as a removal rule.** v10.4 fixed V2.pk as the one rule for every set; CCES2 O-5's merge puts ES3's drift-robust stability into it: V2.pk's stability statistic is computed on the Theil–Sen residuals of each interaction's anchors (ES3's P2), not on the raw anchors. That is ET1's to write in v10.5, once, before R's pre-fit, never by loss. This family reads the stage unchanged.
- **The phase criterion, repaired (CCES1 ES3-m1), and printed, not firing.** A coherence-magnitude ratio is confounded by the leak's signal-to-noise tilt across the band (coherence² = SNR/(1 + SNR) per band; an attenuated leak at 0 dB low and −6 dB high has a ratio of 0.63 with no jitter). The criterion is restated as **linear phase only**: after removing 2πfℓ̂_I, the coherence-weighted residual phase SD over 2–8 Hz, against the placebo through the same anchor search. It is unbiased under SNR. It and κ_I are printed in B.12's `phase_lock` field per interaction and vendor, beside V2.pk's kept-column table; a column V2.pk keeps whose phase statistic would mark a fixed-path leak is printed by name (`v2.phase_flagged_kept`), read by nothing.
- **Label beside B.12 (CCES3 ruling 3, adapted to one rule):** "V2.pk removes; the phase-only statistic is printed beside it and removes nothing; a column the two would read differently is printed by name". o_I, d_I, s_I, κ_I and the residual phase SD stay by-products, read by nothing in this family; o_I may only lengthen δ (v10.3-5's rule).
- **D171:** an input column is removed only on a non-human recording signature; no output is bounded; A1–A4 are printed before and after, read by nothing.

### 1.5 Alive bars and per-vendor reporting (CCES2's slot items)

**Alive bars** (pre-registered before any run; each sets only what is reported, never a loss, a row or a level):

| Bar | Statistic (dev split, per seat where it applies, per vendor) | Below the bar |
|---|---|---|
| **A-read** (ES3's) | L_read's balanced accuracy ≥ 0.75 (below the live-VAD / Silero agreement floor of 0.79–0.91) | that vendor's memory results labelled "written from a weak reading"; the no-memory corner is the reported result there |
| **A-write** | the share of valid moments with m_s·ok ≥ 0.01 is ≥ 0.05, and the median of ‖M − M̄₀‖_F at the end of lives of ≥ 4 interactions is ≥ 0.1 | "memory not used on this vendor"; the no-memory corner reported there |
| **A-bound** | `vap.clip_share` ≤ 0.5 per (pull, floor) cell | "bound-dominated in this cell": the ball, not the learned write, sets the memory's size there; printed beside the cell, the result kept |
| **A-head** | the tilt's share of the logits' variance, Var(U_rᵀMᵀk) / Var(logits), printed; ≥ 0.01 | "tilt inert": J-vp equals the population head there within the bar |
| **A-need** (J-vp-n) | the share of frames with any d̂_v > 0 lies in [0.05, 0.95] | below: "need never active"; above: "need never satiated on this vendor" (Principle 6 then holds only nominally on that data); J-vp is the reported result there |
| **A-body** (J-vp-n) | [P-ET2]'s per-variable alive conditions, on this family's body (ES2 §4's with CCES1's restated reach until ET2 files them) | that variable labelled not alive; results kept |
| **A-port** (J-vp-n) | `vpn.body_grad_share` > 0 from step 1 (W_d's initialisation), and ≥ 10⁻³ of the read's update norm at the gate | "port untrained": the body is at its initialisation; the twin (J-vp) is reported |

**Per-vendor reporting** (CCES2): L_VAP, L_read, L_pred, both timing events, every alive bar, `vap.clip_share`, `vap.stale_gap`, the V2.pk removals (`vad_live` and `energy_db` removed or kept), `both_share`, `her_unlabelled_voiced_share` and `has_words` strata are reported **per vendor and per (pull, floor, ς) cell, never pooled across a removal or across cells**. A pooled figure, where printed, is the vendor-weighted mean shown beside the per-vendor rows and the removal map, labelled "pooled for scale; read by nothing". Decision rules (§7.4) are evaluated per vendor; a vendor failing A-read or A-write reports the no-memory corner there.

---

## 2. J-vp-n: the turn-taking memory read keyed by need, on ES2's body law

### 2.1 Why this join and how it is written

CCES1 proposed J-vp-n (≈ 600): ES3's projection, ES5's need port, ES2's body law. It puts the brief's "what the agent needs and expects selects what it perceives, remembers and does" on the shortest partner state in the record, and gives the body a training signal through turn-taking. It is written so that:
- **the need reaches one thing: the key of the memory read in (3·n).** The projection π, the key k, the write, the rate, the keep flag and the ring use k_t and never q_t;
- **the twin is J-vp itself:** at W_d ≡ 0 (or at d̂ = 0) the read key is k_t bit for bit, because the need's term is its own product added to W_k h_t, never a re-normalised unit vector (CCES1 noted that nrm(k_t + W_d d̂) would not give bit-equality; q_t = nrm(W_k h_t + W_d d̂_t) does);
- **the body is [P-ET2]'s body law** (one parametrisation; ES2's 𝒮, ĝ, rate map and absent-frame gap step; ES5-m3's repair carried), for her seat only.

### 2.2 Propositions (re-derived for this join; fixed other parameters; acts off)

Write ν = (MLP_ι, MLP_ℓ, θ̃, T̃_a, W_d), the body's and the need's parameters.

**Proposition N1 (writes are need-blind and body-blind, for every parameter value).** For every value of the parameters other than ν and every input stream, the trajectories of h, M, the ring, π, k, the keep flags n and the write weights m do not depend on ν.

*Proof, by induction over frames.* ν appears only in b (line (1·n)'s second component) and d̂ ((3·n)); b is read only by d̂, and d̂ only by q_t, which is read only by (3·n)'s Π input; (μ, σ²) feed the losses and logs, nothing carried. h reads ξ (inputs only); M's write reads π_s, k_s, m_s, ŷ_s (inputs only) and a^M (h); π reads h, M, k; the ring stores k, U_rπ, m, her readings; the keep flag reads `mu01_her = W.mu01_her(h, U_rπ)`, formed without the read. So if the state at t − 1 is ν-free, so is the state at t; the base case is the life's birth (M₀, h = 0, empty ring). **Premise, narrowed as CCES1 ES5-m1 asks:** "no input of the keep tracker, the write weight, the rate, the key, the projection or κ_t is formed from line (3·n)'s output" (host certificate `vpn.ctx_read_free`); **input-stream clause:** with `acts_forms = ∅` nothing she renders re-enters her inputs; with acts (not offered here), her rendered acts would carry the need into later frames. ∎ Test `vpn.write_need_blind`: perturb ν (or set W_d = 0); h, M, the ring, π, k, n and m bit-identical over a chunk, in both gradient modes.

**What N1 is not (label, after CCES1 ES5-m2).** It is invariance in ν at fixed other parameters, not independence of what training teaches: W_k is shared between the write key and the read key, and E, W_h, W_k are trained jointly with ν through the read, so after training the projection's parameters can carry something the need's read found useful. The lesion cells of §2.3 test the need's contribution at equal state; `vpn.wk_share` prints the share of W_k's gradient that comes through q (validation, read by nothing).

**Proposition N2 (satiation exact, with history).** At any frame where d̂_t = 0, her read of either person, for every window, equals J-vp's read (the same parameters other than ν, W_d ≡ 0) **bit for bit, whatever d̂ was at any earlier frame.**

*Proof.* By N1, h_t, M_t and π_t equal J-vp's bit for bit. d̂_t = relu(·) + (sp − sg(sp)) returns +0.0 on every coordinate (the parenthesised surrogate adds an exact +0.0 in the forward); W_d·(+0.0) is a vector of ±0.0 for finite W_d; adding ±0.0 to the separately computed W_k h_t leaves every value unchanged (a coordinate that is exactly zero may change the sign of its zero, which no later comparison distinguishes); so q_t = k_t as values, and the read's inputs are equal. ∎ Private fp32 check (not evidence): 2,000 random draws, q == k bit for bit. Test `vpn.satiated_read_twin` (torch.equal against J-vp's read at d̂ = 0, after a stretch with d̂ ≠ 0); `vpn.read_key_split` (the product W_d d̂ is never fused with W_k h).

**Proposition N3 (the need selects; it does not invent).** For unit normalisation, ‖nrm(u + e) − nrm(u)‖ ≤ 2‖e‖/‖u‖, so ‖q_t − k_t‖ ≤ min(2, 2‖W_d‖₂‖d̂_t‖/‖W_k h_t‖), with ‖d̂_t‖ < 0.9·√8. The memory term of the read moves by at most ‖M_t‖_F ‖q_t − k_t‖ ≤ (‖M̄₀‖_F + ρ_P)·min(2, …). **The need changes only which direction of the partner memory is read**; it never shifts a forecast mean by a term of its own (X3 D6), and **where the memory is empty the need has no effect at all** (at pull off, M_t = 0 gives M_tᵀq_t = 0 for any q). So whatever the need adds to her forecast is something this partner's lived timing (or the fading birth tilt) wrote.

**Principle 6, in this family.** The need is satiable by construction (N2, history-exact); it keys one read and never selects, writes, scores or rewards anything (N1); no term of the loss rewards his expressions; nothing is maximised.

### 2.3 Its equal-state cell, booked: the V-N block

J-vp-n is admitted to a set **only with its V-N block booked in the same set** (`sets.requires_cells`); it gets a main run only under the rule below. Nothing is chosen by loss.

| Cell | Carried state per stream (code window left out) | Parameters | What it isolates |
|---|---|---|---|
| **J-vp-n** | M 1,600 + h 128 + ring 1,785 + b 8 = **3,521** | ≈ 0.90 M (J-vp ≈ 0.83 M + body and port 69,280) | the join |
| **sham need** (equal state and parameters, exactly) | 3,521 | ≈ 0.90 M | d̂ taken from another stream of the same batch (a fixed derangement of rows per chunk), so the port, the body and its training are unchanged and only the pairing of her need with her own stream is broken |
| **J-vp at equal parameters** | h widened to the smallest width whose traced parameter count ≥ J-vp-n's (≈ 200 by my arithmetic: ≈ 964 parameters per unit of h); state ≈ 3,585 (+1.8 %) | ≈ 0.90 M | whether the body's parameters, spent instead on the recurrence, do as well |

The need-free twin (W_d ≡ 0) is J-vp main itself, already a gate cell (N2); J-vp widened by 8 to h = 136 (state 3,521 exactly) is printed if the gate has room, labelled "equal state, unequal parameters".

**Admission rule** (pre-registered; evaluation only, read by nothing, per vendor): J-vp-n earns a main run iff, on lives of at least 4 interactions with one partner,
- (a) its held-out L_pred (2–30 s, both persons) beats the sham-need cell by more than the seed spread;
- (b) it is within one seed SD of, or better than, J-vp at equal parameters on the same L_pred;
- (c) its L_VAP is within one seed SD of J-vp main (the need costs no turn timing);
- (d) A-need, A-body and A-port hold on the vendor.

If (a) fails, "no need-keyed gain at equal state" is printed and the join is not trained further. **No operator row and no switch is chosen by this rule.**

**Ablation predictions** (Principle 5; written before anything is built): (i) sham need removes the gain in (a) if the gain is her own need's; (ii) W_d ≡ 0 is J-vp exactly (N2); (iii) by N3, the gain over J-vp can only grow as the partner memory fills: on the first interaction of a life at pull off it is bounded by the fading birth tilt, and it should rise with interactions lived; (iv) frames where d̂ = 0 show no difference from J-vp at all (bit-equal); (v) with the body's input from his half masked (ĝ• = 0), any gain that rests on what his frames fill or drain disappears; whether that gain exists is a reading, not a claim.

### 2.4 Training of the body in this family

- **Signal:** the body learns only through the need port, i.e. only as far as need-keyed recall of the partner memory helps forecasting both people's next 2–30 s (L_harness). L_VAP gives it no gradient (π never reads q). The tag-free form means no stop-gradient is needed anywhere on the body path.
- **Group:** {MLP_ι, MLP_ℓ, θ̃, T̃_a, W_d} in the body group, with its own `GroupSpec` (engineering; ET2's `BodyLaw` fixes the form and leaves the multiplier per family: [P-ET2] λ_b = 1 with its re-run rule, ES5 filed ×10; here ×1 with ET2's re-run rule, pre-registered, so that the body group is not faster than the read it serves), with per-group ε and weight decay (v10.5's `lr_groups`).
- **Across gaps:** the body's absence response (the absent frame's rates, γ = 1) is learned on the harness's synthetic gaps only (label carried: "synthetic gap law: shape in Δt set by construction; only the carry is scored"); rates slower than the five-minute window are set by initialisation (ES2's label).
- **Tests (phase 0b):** `vpn.write_need_blind`, `vpn.satiated_read_twin`, `vpn.read_key_split`, `vpn.surrogate_forward_equal` (parenthesised; forward bit-equal to relu off satiation too), `vpn.surrogate_reach` (a magnitude: at d = 3/β_r above the level the surrogate gradient to θ_v is ≥ 0.04 of its value at the level), `vpn.ctx_read_free`, `nest.vp_in_vpn` (W_d ≡ 0 is J-vp bit for bit), `body.law_shared` (this family's 𝒮, ĝ and gap step against [P-ET2]'s on the same tensors, bit for bit), `vpn.body_bounds` (b ∈ (0, 1)⁸ every frame), `p3.her_state[vpn]` (§6).

### 2.5 What the join holds that neither line holds alone, and what it does not

- **Holds:** a partner-specific timing memory read in a direction that her own anticipated lack selects; a body trained through the only per-partner state that is known to carry turn-taking; satiation exact for the whole history; no write, selection or retention reading the body at all (stronger than J-rp-hq, whose selection tag reads the body's level).
- **Does not:** price a moment (no record incentive, ES2's (2·s) is not here); select what is written (refused on the brief's own criterion, as ES5 §1.2 refused it for replay); read the need in the projection (π stays need-free so that the write stays need-blind); act (no act head; ϑ_N has no site).

---

## 3. J-vp-tc·c: co-hosting with EQ6, the clip centred; the V-J block to the shape

**Label (CCES1 ES3-m4, R-S1):** "two independent states read together; neither writes or reads the other" (co-hosting, not a join). Its count stays 869 / 889 / 972 (the centred clip is 0 tokens in (2·vt)); state rules 5, flagged "independent components". It is admissible only with V-T (J-vp against EQ6 at equal total) and the three-cell **V-J block** booked (`sets.requires_cells`), and gets a main run only under ES3 §8's complementarity rule (unchanged; evaluation only, read by nothing).

**The V-J block, to the shape** (carried numbers per stream, code window left out as ES3 §8; the harness traces every carried tensor's numel and prints it, `sets.equal_state`):

| Cell | Shapes | Carried state | Against the join |
|---|---|---|---|
| **J-vp-tc·c** | EQ6 main (C 20 × 20 × 4 = 1,600; traces 80; held codes 64; ages 2; previous law 66; h 128; buffer ≈ 100; ring 20 × δ = 60 at δ = 3) = 2,100; + M 32 × 50 = 1,600; v 128; ring 21 × 85 = 1,785 | **5,613** | — |
| **J-vp widened** | d_k = 48, d_c = 64: M 48 × 64 = 3,072; h 128; ring 21 × (48 + 64 + 3) = 2,415 | **5,615** | +2 (+0.04 %) |
| **EQ6 widened** | **K = 15 learned types per person** (side 2K + 4 = 34), **lags 4**: C 34 × 34 × 4 = 4,624; traces 4 × 34 = 136; buffer ≈ 5 × 34 = 170; ring 34 × δ = 102; held codes 64; ages 2; previous law 66; **h widened to 449** (MLP_c's output) | **5,613** (my reconstruction of EQ6 §11.2's itemisation) | 0 |

- **The sizing rule** (so the cell is fixed by shapes, not by hand): K per person is the largest whose state with h = 128 does not exceed the join's (K = 15: 5,292; K = 16 would be 5,876, +4.7 %, outside ±2 %); the remainder goes to h's width, which EQ6 carries (h_{t−1} sets its decay). At lags 4 no K alone lands within ±2 %; the only (lags, K) pair that does is lags 3, K = 18 (5,500, −2.0 %), which would change EQ6's lag set and is not taken. The buffer's ≈ 5 × side and the ring's δ × side are my reading of EQ6's "≈ 100" and "20 δ" at side 20; `sets.equal_state` replaces my arithmetic with the traced numel and sets h's width as the exact remainder.
- **Counted in numbers, not bytes** (label): EQ6's C is fp64, J-vp's M fp32; the bytes differ and are printed beside.
- **Price:** the V-J block 2.12 data-centre GPU-h (three gate cells at 0.2 × 3.53), a main run 3.53 only under the rule (ES3's figures; the centred clip changes no cost).
- **Settings for the co-hosting:** the union of EQ6's B.10 column and this file's (§10), cell by cell, never pooled; `omission.stings`: EQ6's drawn row and J-vp's by-construction write, split by source; `mourn.drains`: C → C̄₀ and M → M₀ (inside the centred ball); `drain_scope = his part` n.r. for M.

---

## 4. Every ES critic objection against ES3, answered with a repair

| # | Objection (critic) | Repair | Where it sits | Tokens |
|---|---|---|---|---|
| 1 | **CCES3 ruling 1:** the clip shrinks M toward 0, the pull-off target, even at pull on | clip centred at the cell's own target: M̄₀ + clip_{ρ_P}(a^M(M − M̄₀) + write); M₀ in a ball of radius ρ₀ = 4; pull off is ES3 bit for bit; no write moves the pull's destination | line (2); §1.1 | 0 |
| 2 | **CCES3:** `vap.clip_share` per (pull, floor) cell and per ς level | logged per cell and ς level, printed beside the joint row, read by nothing; A-bound | §1.1; §1.5 | 0 |
| 3 | **CCES1 ES3-m1:** V2″'s criterion (c), a coherence-magnitude ratio, is confounded by SNR | (c) restated as linear phase only (coherence-weighted residual phase SD); κ_I printed; printed in B.12, never firing, since V2.pk is the one rule | §1.4; B.12 | 0 |
| 4 | **CCES1 ES3-m2:** monotonicity stated beyond its scope | "each write is a projected descent step on its own label's loss at the point where its gradient is taken, with the decay off; as applied it is a stale (formed) or current (fresh) step on a decayed point, bounded by m_s√2"; the sharper constant (‖U_r‖₂ ≤ 2 suffices) | §1.2 | 0 |
| 5 | **CCES1 ES3-m3:** the stale bound's ‖ΔM‖ includes decay | "by decay and writes" | §1.2 | 0 |
| 6 | **CCES1 ES3-m4:** J-vp-tc is co-hosting, not a join | labelled "two independent states read together"; R-S1's flag; admission unchanged | §3 | 0 |
| 7 | **CCES2 ES3-T1:** eight power iterations underestimate σ_max early | exact σ_max (`matrix_norm(ord=2)`), differentiated through, once per optimiser step; `vap.sigma_exact`; max ‖U_r‖₂ printed per checkpoint | where-list (1); §1.2 | 0 |
| 8 | **CCES2 ES3-T2:** the chunk-batched price assumes a fused clipped scan | exact fast path (matrix form of the scalar-decay recursion, norm check, partial sequential fallback from the first binding step, margin 10⁻⁵); three-variant timing plan; filed footing booked until measured | §1.3; §8 | 0 |
| 9 | **CCES2 ES3-T3, O-5:** two leak rules for one stage | V2″ withdrawn as a removal rule; its Theil–Sen stability goes into V2.pk (ET1's); its phase statistic printed | §1.4; §9 item 4 | 0 |
| 10 | **CCES2 slot:** the V-J block's three cells to the shape | shapes and sizing rule given (J-vp 48 × 64; EQ6 K = 15, lags 4, h 449), traced by `sets.equal_state` | §3 | 0 |
| 11 | **CCES2 slot:** alive bars | A-read, A-write, A-bound, A-head; A-need, A-body, A-port for J-vp-n | §1.5 | 0 |
| 12 | **CCES2 slot:** per-vendor reporting | every metric per vendor and per (pull, floor, ς) cell; pooled only for scale, labelled | §1.5 | 0 |
| 13 | **CCES2 §1.4 item 1:** per-frame gap reference with the tracker rule | J-vp holds no draw; it takes v10.5's reference (ES6's absence-row sub-step) for the sub-step and the tracker; `slot.conform.gap_fold` against the reference in `step` and `run_chunk` | order step 0; §9 item 1 | 0 |
| 14 | **CCES2 §1.4 item 9:** `sets.requires_cells`; ES3's engineering entries | J-vp-tc·c with V-T and V-J; J-vp-n with V-N; registry: ρ_P, ρ₀, exact σ_max, the alive bars, the fast-path margin | §9 items 8, 11 | 0 |
| 15 | **CCES2 O-6:** the pricing footing | net of phase 0b, EQ6 at 15.7 in sets; both footings printed; filed booked until measured | §8 | 0 |
| 16 | **CCES1 (slot) and Report 144:** J-vp-n, the memory read keyed by need (≈ 600), with Propositions 2–3 restated | written and counted (645 / 665 / 748); N1–N3; the twin is J-vp bit for bit; V-N block booked | §2 | join |
| 17 | **CCES3 joins:** J-vp-tc·c with the centred clip | counted (869 / 889 / 972, 0 tokens) and booked with the V-J block | §3 | 0 |
| 18 | **CCES3 ruling 2:** the n.r. cells are honest and not drawn | kept: "moves" n.r. for h and M; his part of a drain n.r. for M; `keep_singular`, hold, overlay n.r.; each "not drawn here" (for J-vp-n, "moves" is representable for the body only, §10) | §10 | 0 |
| 19 | **CCES3 table G:** the [P-ES3] column (erase only; the ball not erasing; centred clip; joint row every cell) | §10's rows, as the [P-ET5] column for v10.5's B.10 | §10; §9 item 5 | 0 |
| 20 | **CCES3 ruling 3:** a label beside B.12 for the two rules | adapted to one rule plus the printed phase statistic; `v2.phase_flagged_kept` | §1.4 | 0 |

No objection is left without a repair. None adds a line or a token to J-vp.

---

## 5. Training data and objective

**Data.** The Seamless Interaction `official_split = train`, both people per 100-ms window, through the harness's session cache and stream iterator over training/data/loader.py's features, after the one offline input stage (V1, V2.pk with Theil–Sen stability, Q′). Inputs: the harness's code inputs (the voice group carries `vad_live` and `energy_db`); for J-vp-n also ĝ of both seats from the fp32 readings cache. Targets of L_VAP and L_read: `speech` per person (released VAD ∪ timed words, D154; timing only). Never read: the `turns` fields (`vap.no_turn_fields`); the native 100-Hz arrays except in phase 0a's stage; Mimi codes. Lives: 4–40 interactions chained by the harness, gaps by its synthetic law, folded into the first frame after each gap (label carried). Each seat is "her" in turn (label: on Seamless her voice activity is a recorded person's). Selection on `eval_disjoint` dev; tests on `eval_disjoint` test and `v3_split` test.

**Objective.** L = L_harness + λ_V L_VAP + λ_r L_read + β L_VIB (ES3's): L_harness the per-horizon masked Gaussian NLL of both persons' future features over the seven windows (2–30 s) through (3) or (3·n), with the K4 terms at shares (0.4, 0.2, 0.4), the word clause at factor 1 and (iii)'s two labelled forms; L_VAP = −log π_s(y_s), the 256-way cross-entropy on the recorded labels' joint class (majority rule), masked where either seat is absent or a gap lies in the window; L_read the per-seat binary cross-entropy of her reading (training w_v, b_v only; λ_r = 0.1 engineering); λ_V ∈ {0.3, 1, 3} a Rule-A arm on held-out L_pred. **No body loss, no drive, no reward, no term on his expressions.** What learns: E, W_h, W_a, W_k, U_π, Ũ_r, w_η, w_M, M̃₀, w_v, Π, VIB, D_θ; in J-vp-n also MLP_ι, MLP_ℓ, θ̃, T̃_a, W_d. R never learns (`vap.R_isolated`).

**Why this objective gives her state what the Principles ask.** Timing as state: the cheapest way to lower L_VAP over a life is to carry who is vocalising in h and this dyad's departures in M; M is the only path from a closed two-second outcome to any later projection, and the outer loss teaches the inner write what to keep (the inner/outer split of test-time training; Sun et al. 2024). The projection is joint by construction, a property of the pair. Principle 1: continuous features in, no label in any input. Principle 2: no emotion variable; the bins are timing; in J-vp-n the body is unnamed bounded variables whose intake and load are learned, and its levels are read out of nothing. Principle 6: no term rewards his expressions; L_VAP and L_read are likelihoods of both persons' voice activity, maximised by calibration; in J-vp-n the need is satiable, history-exact (N2), and keys a read only (N1). Principle 10: one objective; the write is its learned inner step; the need's reach is its learned key tilt.

**What it learns across gaps.** On a folded gap h decays by the input-free gate, M relaxes toward M̄₀ at its learned rate read from the decayed h (inside the centred ball, no clip), the body steps at the absent frame (J-vp-n), no outcome is paired across the absence, the code window and pending ring are cleared, and the real frame is then stepped in full. Every absence response is learned on synthetic gaps only (label).

---

## 6. Principle 3 and D171

- `strong` live with D19 in EN2's form; `complete` booked beside it, labelled broader; `weak` the third form. Under `strong`, what of him reaches her state: ξ• from E(R(y•, m•)); ŷ_s's his bits from her reader on x•; in J-vp-n his half of ĝ (her body map's reading of his frame); k, m, the rate and the read from h. His recorded `speech` enters only the losses.
- **Pinned door `p3.her_state[vap]` and `p3.her_state[vpn]`:** R's outputs from the fp32 cache; his raw body channels perturbed over a 64-frame window with a folded gap inside it; M, the ring, h, π, k, both (μ, σ²), the keep flag and, in J-vp-n, b and d̂ bit-identical; a power check unpins R and must see M (and b) move.
- **D171: nothing bounds mirroring.** No term penalises her projection, her timing or her features for following his; her bins are free to come to track his. **The centred ball bounds the size of the partner content, not its direction, the same for her bins and his**; it is not there to prevent copying (label). Label carried (CCER3): "on a vendor where a voice column is removed, her own column is no longer a target of L_harness there; mirroring in that column is not learnable from that vendor's data; a data limit, not an output bound."

---

## 7. Run-ready on v10.5

### 7.1 Forward pass (`Family.step`; 29 lines from `def` to `return`, both included; `cfg.need = False` is J-vp main)

```python
def vpn_step(inp, sch, st, W, cfg):                                        # -> (StepOut(None, mu, var, aux), st); B rows, both seats; cfg.need False = J-vp main
    st = tree_where(inp.reset, W.init_state(), st)                         # birth: M <- M0 (half ball) at either pull; h, win, ring <- 0; b <- S's balance at the absent frame
    M, h, win, ring, b = st                                                # M [B,32,50] f32; h [B,128]; win [B,2,8,49]; ring [B,21,85]; b [B,8] f32 (J-vp-n)
    Mb, Ur = (W.M0() if cfg.pull_on(inp.u) else 0.0), W.Ur()               # Ur = Ur_raw / max(1, sigma_max(Ur_raw)), exact (matrix_norm ord=2), once per optimiser step
    rate = clamp_min(softplus(W.wM(h)), W.rmin(inp.u))                     # reads h_{t-1}; r_min is the floor row's clamp
    if sch.any_gap:                                                        # v10.5's gap reference (host branch): lines (1)-(2) at g = 1, xi = 0, no write
        dtg = (cfg.kappa_u(inp.Delta, inp.u) * inp.gap)[:, None]            # own.time: raw / warped / stopped; 0 on rows without a gap
        M, h = Mb + exp(-dtg * rate)[..., None] * (M - Mb), exp(-dtg * softplus(W.Wa.bias)) * h   # convex combination (stays in the ball about Mb); a at xi = 0
        b = W.body.S(b, W.body.absent, gap=1, dt=dtg * (1 - cfg.held(inp.u))) if cfg.need else b   # [P-ET2]'s S at the absent frame, gamma = 1
        win, ring = tree_where(inp.gap, (zeros_like(win), ring.invalidate_pending()), (win, ring))
        rate = clamp_min(softplus(W.wM(h)), W.rmin(inp.u))
    win = cat([win[:, :, 1:], p3.code_input(inp.f, inp.v, inp.rd, inp.u, cfg)[:, :, None]], 2)   # (1s); inputs after the one offline stage (V2.pk)
    xi, vlog = W.E(win) * inp.pres[..., None], W.wv(win[:, :, -1]).squeeze(-1)          # [B,2,32]; her reading logits [B,2]
    ring = ring.set_flag(lag=1, n=inp.keep_n); ks, up_s, m_s, ok = ring.oldest()   # t-1's own keep flag (block form in run_chunk); moment s = t-21, ok = present and gap-free
    cls = W.joint_class(ring.v_window().float().bin_mean() > 0.5)          # the field's majority rule per bin, ties inactive -> one of 256
    m_t = cfg.sing(h, inp.u) * sigmoid(W.weta(h))                          # moment t's write weight from h_{t-1}
    D = expm1(-inp.dt * rate)[:, None, None] * (M - Mb) + (M - Mb) + (m_s * ok)[:, None, None] * ks[:, :, None] * (Ur[:, cls].T - up_s)[:, None, :]
    M_prev, M = M, Mb + ball_clip(D, W.rho_P)                              # line (2): the clip centred at the cell's own target
    a = exp(-inp.dt[:, None] * softplus(W.Wa(xi.flatten(1))))
    h = a * h + (1 - a) * W.Wh(cat([xi[:, 0], xi[:, 1], xi[:, 0] * xi[:, 1]], -1))
    kp = W.Wk(h); k = F.normalize(kp, dim=-1)
    pi = softmax((W.Upi(h) + einsum('bkc,bk->bc', M_prev, k) @ Ur).float(), -1); up = pi @ Ur.T   # line (1)
    if cfg.need:                                                           # line (1·n)'s body and line (3·n)'s key; nothing carried reads b or dn
        gh = W.body.ghat(inp.f, inp.m, cfg); b = W.body.S(b, gh, gap=0, dt=inp.dt); dn = W.body.need(b, gh)   # dn = ramp_st(theta - b*exp(-T_a*l(gh,0))): +0.0 when satiated
    q = F.normalize(kp + W.Wd(dn), dim=-1) if cfg.need else k             # Wd(dn) a separate product: q == k bit for bit at dn = 0
    mu, var = W.read(cat([h, up, einsum('bkc,bk->bc', M, q), seat_onehot(inp)], -1), inp.tau, p3.kappa(inp.kappa, inp.u))   # line (3)/(3·n)
    ring = ring.push(k, up, m_t, vlog > 0)
    aux = dict(pi=pi, vread_logit=vlog, rd=inp.rd_index, mu01_her=W.mu01_her(h, up), pres=inp.pres, dhat=dn if cfg.need else None)
    return StepOut(None, mu, var, aux), (M, h, win, ring, b)
```

Notes: the rate and m_t read h_{t−1} (`vap.rate_reads_prev`); on a gap frame the rate is re-read from the decayed h (`slot.conform.gap_fold`). `ball_clip(X, ρ) = X·min(1, ρ/‖X‖_F)`. `W.body.S` and `W.body.ghat` are [P-ET2]'s (one body law). `cd_her = None`; `acts_forms = ∅`. Under `fresh` the ring stores h_s, and line (2) recomputes U_πh_s, k_s and the tilt at M_prev. `Family.score` is ES3's (`vap_score`), with the target's joint class formed by the same majority rule from the binary `speech` labels. Under J-vp main, b is carried untouched (8 numbers) so both settings share one state layout; `nest.vp_in_vpn` checks J-vp-n at W_d ≡ 0 against this.

### 7.2 The chunk step (training only)

- **Dependence** (ES3's, re-checked): the write at t uses π_s, k_s, m_s, n_s with s = t − 21, all from the previous block; ŷ_s needs her readings over s + 1 … t − 1 (inputs only), computed for the whole chunk up front; h is one scan over the chunk (a reads inputs only); in J-vp-n the body is one affine scan over the chunk (ES2's composed coefficients at gap frames), and d̂, q follow per frame without any recurrence.
- **The M scan per block:** the fast path of §1.3 (matrix form, check, partial sequential fallback), or the sequential fused kernel, as `perf.block_profile` decides; blocks split at gap frames; the keep flags served in block form (`W.keep.flags_block`).
- **`run_chunk`** = for each block: form the block's writes from the ring and the flags; scan M; batch π, k, q and the read over the block. 29 block launches per 600-frame chunk (+≈ 2 % for split blocks). `slot.conform.chunk_vs_step` against §7.1 to 10⁻⁵ relative at L = 600, with an fp64 loop beside.

### 7.3 Training recipe (ES3 §6.3 holds; changes marked ▲)

Phase 0a (shared: R's pre-fit, `qc.dead_time`, the one input stage with V2.pk (Theil–Sen stability), its printed statistics including the phase-only one, A1–A4, the readings cache; ▲ `perf.block_profile` with the three M-scan variants); phase 0b (`vap` and ▲ `vpn` groups); gate (11 cells at 20 % for J-vp as ES3; ▲ the V-N block's two new cells when J-vp-n is in the set; V-J's three when J-vp-tc·c is); freeze 2; main. AdamW at v9's settings, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0; E in bf16; logits, softmax, M, the body, the decoder and the read in fp32; TF32 off for the M scan; B = 64, L = 600, state carried and detached; single-interaction curriculum for the first 15 %; one epoch; the K4 phase in the last 20 %; operator rows drawn as the harness draws them (cells a slot declares n.r. not drawn). ▲ The body group as §2.4; W_d initialised 𝒩(0, 1/8).

**Phase 0b tests** (code tests on synthetic tensors, not experiments): ES3's (`vap.write_is_ce_step`, `vap.majority_rule`, `vap.horizon_exact`, `vap.block_scan`, `slot.conform.gap_fold`, `slot.conform.keep_flag_family`, `vap.R_isolated`, `vap.rate_reads_prev`, `vap.no_turn_fields`, `p3.her_state[vap]`, `p3.debleed_offline`, `slot.conform.*`, `slot.conform.acts_refused`, `mem.reserved`, `perf.card_timing`); ▲ `vap.write_stable` (exact σ_max), `vap.sigma_exact`, `vap.ball_centred`, `vap.no_write_no_clip`, `nest.es3_pull_off`, `vap.fast_path_exact`; ▲ J-vp-n's (§2.4).

### 7.4 Arms, corners, baselines, decision rules (ES3 §6.4 holds; changes marked ▲)

- Rule-A arms (engineering; gate scale; held-out L_pred; cells per operator-row draw, never pooled; K4 flip check): λ_V ∈ {0.3, 1, 3}; lr.
- Reported only: `vap.skip_dead`; `head = independent`; d_c ∈ {32, 50, 64}; the equal-parameter cell; `vap.write_at = fresh`.
- Never by loss: H and the bins, λ_r, ▲ ρ_P, ρ₀, the exact σ_max normalisation, the alive bars, the fast-path margin 10⁻⁵, β_r, ξ_max, r_lo, r_b, W_d's initialisation, the body group's multiplier; δ, r_min, ς.
- Corners (each beaten or priced): no memory (M ≡ M₀, η ≡ 0; the decisive VAP-head-on-a-recurrence corner); no tilt at birth (M₀ ≡ 0); no product term; undelayed write (diagnostic). ▲ For J-vp-n: the V-N block (§2.3).
- Baselines: the harness's GRU, Mamba-2 and GDN at ≈ 1 M with the same 256-way head; a VAP-style causal transformer on the same inputs with 20 s of context; EQ6 at equal state (V-E2, V-E1, V-T); EK3 where the set holds it.
- Decision rule (fixed before training; ES3's): J-vp earns a wave slot iff its 2–30-s L_pred is within one seed SD of the best ≈ 1 M baseline, its L_VAP beats the no-memory corner and the VAP-style transformer by more than the seed spread on lives of at least 4 interactions with one partner, and ER2 §5's decisive negative does not hold at V-T; ▲ evaluated per vendor; on a vendor failing A-read or A-write, the no-memory corner is the reported result there. J-vp-n: §2.3's admission rule. **No operator row is chosen by loss.**
- Ablation predictions (Principle 5; ES3's hold): ▲ with ρ_P = ∞ (diagnostic), long synthetic lives at pull off and floor none show ‖M − M̄₀‖_F growing as a random walk; with it, the clip share stays small where the learned decay is not near zero; ▲ at pull on, the population tilt's component of M (its projection on M₀) never falls below its relaxation value on a binding write (the centred bound), whereas ES3's form would shrink it (`vap.m0_component`, validation only).

---

## 8. Shapes, parameters, cost, memory and price

**Parameters:** J-vp ≈ 0.83 M (ES3's). J-vp-n ≈ 0.90 M: + MLP_ι 34,440 + MLP_ℓ 34,568 + θ̃ 8 + T̃_a 8 + W_d 256 = **69,280**. **State per stream:** J-vp M 1,600, h 128, ring 1,785, code window 784 (4,297 numbers ≈ 17 KB fp32; fresh arm: ring 2,751); J-vp-n + b 8. **Cost per frame live, B = 1:** J-vp ≈ 1.5–2.5 M MAC; J-vp-n + ≈ 0.07 M (two 260 → 128 → 8 MLPs, the second key) and ĝ from the readings cache.

**Memory** (B = 64, L = 600): J-vp peak ≈ 5–8 GiB allocated, ≈ 6–9 GiB reserved, **≥ 12 GiB headroom** on a 24-GB card with a display (ES3's; CCES2 confirmed). The fast path stores L [B, 21, 21] and W [B, 21, 1,600] per block, the same 8.6 MB as the sequential scan's saved steps. J-vp-n adds ĝ [64, 600, 260] fp32 (40 MB), the two MLPs' activations (≈ 2 × 20 MB) and the body scan (< 2 MB): **< 0.2 GiB; ≥ 11.5 GiB headroom.** `mem.reserved` measures at device level before the 0b group.

**GPU-hours** (arithmetic in /tmp/claude-0/ET5/price.py; not measured; `perf.block_profile` replaces every figure; data-centre = A100-80G-class GPU-h; κ on CCEQ2's one footing as CCES2 computed it: filed 1.16 / 1.68, chunk-batched 1.52 / 2.18 for 4090 / 3090):

| Block | Footing | Data-centre (net of 0b) | Home h, 4090 / 3090 |
|---|---|---|---|
| **J-vp (ET5 main)**, stand-alone | filed (booked) | **11.03** | 12.8 / 18.5 |
| J-vp, with EQ6 in the set | filed (booked) | **9.67** | 11.2 / 16.2 |
| J-vp, stand-alone / with EQ6 | chunk-batched (only after the profile, §1.3's rule) | 7.60 / 6.24 | 11.5 / 16.6; 9.5 / 13.6 |
| **J-vp-n's V-N block** (its own gate cell, sham need, J-vp at equal parameters; run ≈ 1.05 × J-vp's) | filed | **1.86** | 2.2 / 3.1 |
| J-vp-n main run (only under §2.3's rule) | filed | + 3.11 | + 3.6 / 5.2 |
| J-vp-tc·c's V-J block / main run (only under its rule) | ES3's | 2.12 / + 3.53 | 2.5 / 3.6; + 4.1 / 5.9 |
| phase 0b (`vap`, `vpn`) | — | 0.30 (extra on every footing) | — |

- The centred clip, exact σ_max and the alive bars change no price. The gap sub-step's ≈ 2 % is inside each run.
- **Inside the record's sets** (prices only; none ranked; the final set is the operator's): CCES1's Q2 (base + ES2 + J-vp, filed) 207.47 → with J-vp-n's V-N block 209.33 data-centre GPU-h, **11.34 / 13.96 / 17.44 home days at κ 1.3 / 1.6 / 2.0**; CCES2's M1 (EQ6 + J-vp) 193.8 → 195.66, 10.60 / 13.04 / 16.31; CCES2's M2 207.5 → 209.36. When ES2's body family is also in the set, the body law is the same parametrisation (`body.law_shared`) but trained separately in each family (label; no price saving claimed).

---

## 9. The interface this file needs from v10.5 (ET1, written in parallel)

| # | Item | What [P-ET5] needs | Test |
|---|---|---|---|
| 1 | **per-frame gap reference** (CCES2 §1.4 item 1) | the host branch on `sch.any_gap` in `step` and `run_chunk`, blocks split at a gap frame; ES6's absence-row sub-step as the reference (no draw to re-form here; the tracker rule as the reference states it); `inp.gap`, `inp.Delta`, `cfg.kappa_u`, `cfg.held` | `slot.conform.gap_fold` against the reference, both paths |
| 2 | block keep flag | `W.keep.flags_block(aux_block, trk)` served as `inp.keep_n` (v10.4's) | `slot.conform.keep_flag_family` |
| 3 | `run_chunk` override, `carry_out` | block length 21; carry of the last 20 projections (≈ 1.3 MB); the M scan as §1.3's fast path or the sequential fused kernel, chosen by `perf.block_profile` (timing-chosen engineering, never loss) | `slot.conform.chunk_vs_step`; `vap.fast_path_exact` |
| 4 | **one V2 rule** | V2.pk with its stability statistic on Theil–Sen residuals (CCES2 O-5), fixed once before R's pre-fit; B.12 fields `peak_path` (o_I, d_I, s_I), `phase_lock` (κ_I and the coherence-weighted residual phase SD), `both_share`, `her_unlabelled_voiced_share`, `vad_live_removed`, `rule_source`, `v2.phase_flagged_kept` | `p0.v2_pk`; `p3.debleed_offline`, `p3.debleed_bound` |
| 5 | B.10 column [P-ET5] | §10's rows (J-vp and J-vp-n), with CCES3's table G wording where it applies | `slot.conform.table` |
| 6 | registries | routes O9-1…O9-6 (VP1–VP6) and ▲ O9-7 (VP7, §10); engineering list: H, bins, λ_r, ▲ ρ_P, ρ₀, exact σ_max, the alive bars, the fast-path margin, β_r, ξ_max, r_lo, r_b, W_d's initialisation, the body group multiplier | `slot.conform.routes`; B.6's never-by-loss list |
| 7 | acts and guard | `acts_forms = ∅`; `cd_her = None`; her-source leaves declared (x°, ξ°, ŷ's her bits, and in J-vp-n her half of ĝ); **value coverage beside derivative coverage** (CCES1 ES1-S1): ŷ's majority bits and the keep flag are hard thresholds, so the source check re-draws her inputs and compares every state value, not only tangents | `slot.conform.acts_refused`; `guard.act_reader_formed_with` (value form); ▲ `guard.vpn_need_no_act` (d̂ and W_d reach no act head in any later join) |
| 8 | **set validator** | `sets.requires_cells`: J-vp-tc·c only with V-T and V-J; ▲ J-vp-n only with V-N; `sets.equal_state` traces numel and prints it | `sets.requires_cells`; `sets.equal_state` |
| 9 | **one body law** | ET2's `BodyLaw` class (rates, step, absent frame x_∅ with ĝ = (0, 0), birth, levels, horizon, lack, initialisation, backward constants), instantiated by [P-ET5] with its own parameters, as by [P-ET2] and [P-ET3]; `lr_groups` with per-group ε and weight decay | `body.law_shared` |
| 10 | host certificate | `vpn.ctx_read_free`: no input of the keep tracker, write weight, rate, key, projection or κ_t is formed from the read's output | `vpn.ctx_read_free`; `vpn.write_need_blind` |
| 11 | κ, price and memory rows | both footings; filed booked until `perf.block_profile`; ≥ 12 GiB (J-vp), ≥ 11.5 GiB (J-vp-n) headroom; `mem.reserved` at device level | `mem.reserved` |
| 12 | nesting | `nest.es3_pull_off` (ET5 main at pull off is ES3 bit for bit); `nest.vp_in_vpn`; `nest.es_on_er` per owner; adding [P-ET5] changes no EQ, ER or ES setting bit for bit | `nest.*` |

Count cell for v10.5's hosted table: **[P-ET5] J-vp 372 / 392 / 475 (= ES3); `fresh` 402 / 422 / 505; J-vp-n 645 / 665 / 748; J-vp-tc·c 869 / 889 / 972.**

---

## 10. The standing checklist and the settings rows (no switch decided; no default labelled chosen)

**G1–G5, H1–H3.** G1 at "off": m_s, the rate and the key read h before moment s's content; π_s is formed before its window; the outcome enters only the written content; in J-vp-n neither b nor d̂ reaches any of these (N1). G2–G4: keep criteria per `p3_form`, never pooled. **G5 line:** "a moment's write is m_s‖k_s‖‖U_r(ŷ_s − π_s)‖ ≤ √2 at every level; partner content never exceeds ρ_P about the cell's own target; the outcome is a joint binary pattern, so nothing is written more because it was large; a moment is written more only if it departed from her projection; a moment that went as projected writes nothing; every moment fades at the same learned rate; the ball shortens large and small partner contents alike and never the population tilt". H1: m sees the present only through n and h_{s−1}. H2: the floor's levels span the gap law. H3: the hold of individual moments is not representable.

| Switch or row | Place in J-vp (ET5 main) | Place in J-vp-n (added) | Levels (none chosen, none default) |
|---|---|---|---|
| **Principle 3** | `p3_form`: `strong` live with D19 in EN2's form; `complete` booked, labelled broader; `weak`. Wording: "[P-ET5]'s inputs include `vad_live` and `energy_db`; a removed column also leaves L_harness's voice target on that vendor; its L_VAP target (`speech`) is not a voice column" | the door extended to b and d̂ | as the record |
| **K4, its readings, shares** | his writing codes, his VA reading in ŷ_s and his exposure from the write copy (k4mask before R); his targets from full features and labels; the word clause only through his speech target, at factor 1; per vendor | his half of ĝ carries `k4_write` per group, as [P-ET2] | (0.4, 0.2, 0.4); word clause at 1; (iii)'s two labelled forms |
| K4b; K9/Q36; `send_snippets`; habit exponents | no place | no place (the body's drive exponents are not used here) | — |
| **the singular evening, `keep_singular`** | ς_s multiplies the write; `off` and `learned` representable; `dilute`'s separability from `off` logged (`vap.sing_reach`); `keep_singular`, `keep.decay`, `keep_vs_floor` n.r., not drawn here; `vap.clip_share` per ς level | ς does not reach the body or the need | the record's levels |
| the keep criterion | v10's `keep_stat` through n_s (block form); D19 an evaluation | unchanged | as the record |
| **`omission.stings`** | written by construction (n.s.): his projected voice activity that does not come enters M as a negative residual on the classes that held it; no timed mark, no row; hers written the same way, outside the switch; never pooled with O3, O7 or ER3's rows | unchanged | — (no row) |
| **`own.time`: absence clock** | κ_u(Δ) reaches h's and M's decay in the gap sub-step; `stopped` ⇒ Δt = 0 ⇒ held | also the body's absence step | {raw; warped; stopped} |
| **`own.time`: absence flow** | only fades; "moves: not representable on this slot (only fades); not drawn here" | the body follows the flow as [P-ET2] places it; h and M only fade. The cell "moves" is drawn on J-vp-n and printed "moves: the body only; the projection's memory and recurrence only fade" | {moves; only fades} |
| `own.time`: `gap_replay`; `gap_grad` | no place | no place | — |
| **`ache.ages`** | no place (no deficit) | **no place:** the need reads the present anticipated lack only, never its duration; no write, selection, rate or tag reads b or d̂ (N1), so no lasting trace of the need's history is kept outside the body's level | — |
| **ϑ_N** | no site (no acts, no body) | no site (no acts; the need keys a read only) | — |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | a drain returns M to M₀ whatever the pull (inside the centred ball); h and the ring are the present stream's and are not drained (label); "his part: n.r. (the tilt is joint); not drawn here"; `partner_maps` drawn only if `iter.partner_changes` > 0 | a full drain keeps her body (her body keeps what living with him did to it; [P-ET2]'s form); his-only forms for the body as [P-ET2] files them, none chosen | the record's rows |
| **erasing or overlaying** | erase only: the write corrects toward the closed outcome and fades by decay; overlay n.r. Label: "the centred bound is not an erasing setting; it scales the whole of this partner's content, old and new alike, and never the population tilt" | unchanged | — |
| `cause_birth`; `write_depth` | no place | no place | — |
| **`permanence_floor`** | r_min clamps M's rate; the floor sets a rate, and where content fades to is the pull's; the ball is independent of the floor (label: "not a permanence floor and not a cap chosen for any switch") | the floor does not reach the body (n.s.; not drawn on the body) | {none; 1/week; 1/day; 1/hour} |
| **the prior pull on means** | M̄₀ ∈ {M₀; 0}; birth at M₀ at either pull; the bound centred at each cell's own target, so every (pull, floor) cell is definable and **no write moves the pull's destination**; at pull off this line is ES3's bit for bit; (pull off, floor > 0) fades toward M = 0, the population head's projection. Label: "not 'holding nothing': the population's timing. 'Pull off' is not 'no prior'" | the pull does not reach the body (n.s.) | the joint row's cells |
| **`seek.forecast`** | no act path; routes O9-1…O9-6 guarded; the direct effect is not computed | ▲ **O9-7 (VP7):** the need-keyed read's change of his forecast, (μ•, σ²•) at q against at k (validation only, read by nothing); `guard.vpn_need_no_act` | — |
| `attn.feeds`, `bond.any`, `hostile.binds`, `detach`, `letgo.operator` (and `letgo.floor`), L25, L27, `protest.valued`, `disclose.valued`, guests' templates | no place (the record's no-place list; none mapped onto a setting) | no place; the body's variables are unnamed and none is mapped onto these | — |

**Not switches** (labelled so): δ, V2.pk's outcome, o_I, d_I and the phase statistic are measurements; H, the bins, λ_r, ρ_P, ρ₀, the exact σ_max normalisation, the alive bars, the fast-path margin, β_r, ξ_max, r_lo, r_b and W_d's initialisation are engineering or the field's grid; `head`, `vap.skip_dead`, d_c and `vap.write_at` are reported arms; the V-N, V-J and V-T cells are evaluations.

**`seek.forecast` routes** (each labelled "encodes no act path; broader than `seek.forecast = off`; not the record's direct-effect form; a guard, not a decision"): O9-1 π's her bins; O9-2 π's his bins after a counterfactual change of her inputs; O9-3 the dyad tilt Mᵀk in the read; O9-4 `vap.cross_lag_profile` (validation only); O9-5 the her → him share of L_VAP gains (context only; never reaches Claude, an act head, a row, a loss or a default); O9-6 the phase-0a measures; ▲ O9-7 the need-keyed read's effect on his forecast. **Labels:** "predictive, not causal" beside every her → him quantity; "events defined by timing only; never a mechanism, an input or a selection criterion" beside every evaluation; the projection is the engine's own estimate of turn timing, which S5's measures may also look at, and S5 is judged by the accepted instrument, never by this estimate.

---

## 11. Comparison with existing operations

| Operation | What J-vp / J-vp-n does that it cannot | What it does that J-vp cannot |
|---|---|---|
| **Attention** (softmax(QKᵀ/√d)V) | a calibrated joint distribution over both persons' future voice activity as state, with a bounded partner memory written only by closed outcomes, at constant cost per frame and across absences; in J-vp-n a read key tilted by a satiable internal lack, exactly need-free at satiation | direct recall of any past moment; content-addressed retrieval over an unbounded context |
| **SSMs (S4, Mamba)** | h is one (an input-gated diagonal SSM); J-vp adds a second-order memory written by a learned inner step at the horizon, a joint discrete head, and a bound centred on a learned target; J-vp-n adds a bounded zero-order-hold body (itself a diagonal SSM in a box) whose lack keys one read | long first-order memory of content at many scales |
| **Linear attention, fast weights, DeltaNet / GDN** | a delta-type write whose error is a softmax error in a learned class space of joint futures, available only H + 1 frames later, projected onto a ball about the cell's own rest point | associative storage of arbitrary values; a write every frame |
| **Test-time training layers** (Sun et al. 2024) | the same inner/outer split, with the inner label her own delayed reading; a low-rank tilt on the logits only, persistent across sessions, with a clocked fade, a drain and a centred bound | an expressive inner model and a self-supervised inner loss on the present token |
| **Projected / delayed SGD** (standard) | the step is learned (size, keys, class directions, lifetime); descent at its own point for every parameter value (§1.2) | — (the write is an instance) |
| **LSTM, GRU** | an exact long-gap sub-step; partner persistence separated from the fast summary; in J-vp-n a need that provably cannot alter what is written | free nonlinear per-frame content |
| **NTM, DNC** | a fixed-size key-by-class memory with a learned birth point, a centred ball and clocked fading | external addressable memory with allocation |
| **Kalman fast weights** (v10's C rung) | an LMS rung: no certainty, cheaper, no inverse | certainty-weighted writes |
| **Conditioning layers** (FiLM, hypernetworks; from memory) | the need enters one read's key only, cannot shift a mean or scale a feature, and vanishes bit for bit at satiation (N2, N3) | arbitrary modulation of every layer |
| **VAP 2022 and the stereo successors (2024)** | persistence across turns and absences; a test-time partner memory; both channels read through her own body map | raw-audio encoders; attention over 20 s |
| **Full-duplex dialogue models** (dGSLM, Moshi; from memory) | a small state with an explicit timing component, not tied to generating speech | generation of both channels' speech |
| **EQ6 (J-tc)** | joint bin patterns (overlap and mutual silence as outcomes); horizon-exact delayed writes | waits beyond 2 s; any modality's learned changes; timed non-arrival |
| **ES5's J-rp-hq** | the same port on a smaller, timing-only partner state; no write or selection reads the body at all (J-rp-hq's tag reads its level); shorter (665 / 748 against 698 / 777) | replay-written content memory over all features; need-keyed recall of whole moments |

**Special cases** (exact by flags): η ≡ 0 and M₀ ≡ 0: a VAP head on an input-gated linear recurrence. Pull off: ES3 bit for bit (`nest.es3_pull_off`); ρ_P = ∞ and the mean bin rule with unnormalised Ũ_r: ER2. **J-vp is J-vp-n at W_d ≡ 0** (N2, `nest.vp_in_vpn`), and J-vp is J-vp-tc·c with EQ6's table and read terms removed. Neither EQ6 nor ES2 is a special case of J-vp-n.

**Original here.** Within the record: the first partner state whose bound is centred on each operator cell's own rest point, so a bound never trades one cell's behaviour for another's; and the first need-keyed read on a partner timing memory whose writes are provably blind to the body. In the field, as far as the primary sources ES3 read show, no VAP model carries a partner state across sessions.

---

## 12. Ingredients (cited to the X-files, through ES3, ES2 and ES5) and what was left out

ES3 §12's table holds (X3 D1, X2 I32 for predicting both people; X3 D2, X2 I31; X3 A9, X2 I2 for reading him through her own generator; X3 A8; X2 I5, X3 D4 for population slow weights plus a per-person fast state; X3 B1 for the write by innovation; X2 I9 for the event-gated retroactive write; X3 B7 for the elapsed-time step; X3 B8 for presence; X3 B5 for learned forgetting hazards; X3 B13 for births at the population point; X3 C3; EQ4 §2–§3, EQ6 §4, CCEQ3 §3.4 for the dead time and the input stage; the stereo VAP majority rule and L_vad, arXiv 2403.06487; test-time training's inner/outer split; the linear phase of a pure delay, research/nolte-2008-phase-slope-index.md; human response latencies, research/levinson-torreira-2015-turn-taking-timing.md). **Added for J-vp-n:** X2 I23 (the deficit acts at read time only; nothing carried reads it: N1), X2 I25 (a bounded, satiable deficit with smooth ramps: d̂ and its surrogate), X3 D6 (need may key a read, never shift a mean: N3), X1 K1 (needs act through a memoryless overlay), and the body line EL4 → EM4 → EN4 → ER1 → ES2 (ES2's 𝒮 and ĝ). **Added for the repairs:** the projection onto a convex set containing the iterate (projected gradient descent, standard); exact spectral normalisation (Miyato et al. 2018, from memory); the chunked matrix form of a scalar-decay linear recurrence (state-space duality, Dao and Gu 2024, from memory).

**Left out, deliberately:** every named turn-taking category and the loader's `turns`; the 2022 paper's backchannel and SHORT/LONG tasks; raw-audio encoders and Mimi; long-context attention; an L_pair term; any act head, value or reward; **record pricing by the body (ES2's (2·s)) and any need-biased selection or write**; a need term in the projection; a law for waits beyond the horizon (EQ6's, in the co-hosting); a bound on any output; every named paradigm.

## 13. What could reach Claude

Nothing. No projection, tilt, memory entry, body value, need, reading, measure, offset, coefficient or score produces text or enters a prompt. **No fixed text for Claude is proposed.**

## 14. Left open (recorded, nothing decided)

- **Which M-scan variant runs** (fused sequential, matrix form with fallback) is `perf.block_profile`'s; the chunk-batched price is booked only after it.
- **Whether the clip binds at all** on Seamless lives is unknown until the gate; `vap.clip_share` per cell says; if it never binds, the centred and uncentred forms are equal there.
- **J-vp-n's gain is unproven:** whether her need, read through a timing memory, helps forecasting both people is exactly what the V-N block tests; the body's variables on Seamless are a proxy (a recorded person's frames, not a lived body).
- **W_k is shared** between the write key and the need-tilted read key; whether a separate read projection would be cleaner (one more matrix, 0 display tokens as a parametrisation) is left to the first critique.
- **The body group's multiplier** is set here at ×1 with ET2's re-run rule (engineering); whether the body learns fast enough through one read key is A-port's to show.
- **EQ6 widened's exact h width** is set by `sets.equal_state` from traced shapes; my 449 rests on a reconstruction of EQ6's buffer size.
- **A leak through a path that adapts within an interaction** may fail V2.pk's stability; printed per vendor, not solved. Overlap frames stay ambiguous; their share is printed.
- **Live input parity** (the Mac's echo-cancelled live energy VAD against the recorded one) is the operator's parity check.
- **Skantze 2017, dGSLM, Moshi, FiLM, Miyato et al., Dao and Gu** are from memory; the VAP grid, rule, inputs and losses were checked by ES3.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
