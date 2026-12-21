# EI6: persistence across timescales — a chain under every association, and a slow mode of her own errors

Designer EI6, round EI, 2026-12-21. Slot (op-round-EI/00-brief.md, EI6 row): **new field, persistence across timescales: a state that outlasts its cause through its own dynamics.**

## Count and length, first

- **Count: three display lines.** Line (1) is the chain, one rule on one stacked state. Line (2) is the momentum arm. Line (3) is the read, which is EH1's line (3) word for word.
  - **The primary form is two lines, (1) and (3).** The momentum arm adds line (2), so the whole operation never goes past three.
  - Counting convention: CCEB1's, as CCEC1–CCEH1 keep it. A recurrence is an equation; one rule on a stacked state counts once; a matrix exponential (the zero-order-hold step every SSM uses, X3 B7), a clip, a stated MLP and a pooling are primitives; underbraced sub-expressions that are not stored are accepted.
  - Stored bookkeeping outside the lines: EH1's percentile trackers and EI1's running normaliser for z, neither with gradient.
- **Longer or shorter than the shortest EH design covering the same ground.** That design is **EH1's size setting S**, lines (1S), (2S), (3): two-timescale content with an elastic part, at 246 tokens on CCEG1's footing. I ran EH1's own len.py, unchanged, over this file (/tmp/claude-0/EH1/len.py; compare only within it):

  | Line set | EH1-S | EI6 | Change |
  |---|---|---|---|
  | content and its persistence: (1S) + (2S) against (1) | 71 + 24 = 95 | 80 | **−16 %** (two lines become one: the elastic part is level 1 of the chain) |
  | the read (3) | 151 | 151 | identical |
  | **primary form** (1) + (3) against S's three lines | 246 | 231 | **−6 %, one equation fewer** |
  | **with the momentum arm**, (1) + (2) + (3) | 246 | 282 | **+15 %** (the arm is line (2), 51 tokens) |

  Against EH5's changeability family (Part V, 287 tokens on the same footing), the full EI6 is **−2 %**.
- **In short:** the primary form is **shorter than EH1-S** by one equation and 6 % of tokens, and nests it exactly (§3). The momentum arm makes the whole 15 % longer than S and about as long as EH5-V.

---

## The three equations

**Layout (EH1's, frozen).** There are P = 910 rows (person in seat order × 7 bins to 60 s × 65 channels) and K = 128 slots. Writers i are the late closing moments (J = 2, store off). The chain depth is m (6 in the main arm; 4 and 8 are arms). The momentum width is r = 8.

$$
\textbf{(1) chain}\qquad U_t=\mathcal Y_\tau\Big(\underbrace{e^{-\Delta t_t\lambda}\odot e^{\Delta t_t\,L_t}\,U_{t-1}}_{\bar U_t}+b_t\otimes\sum_i\operatorname{diag}\!\big(\varsigma^i_t\odot\beta^i_t\odot m^i_t\odot\big[y^i_t-(\bar M_t\odot A^i_t)\mathbf 1_K\big]\big)\hat A^i_t\Big),\qquad \bar M_t=W_0+\omega^{\top}\bar U_t
$$

$$
\textbf{(2) momentum}\qquad h_t=e^{-\Delta t_t\lambda_h}\odot h_{t-1}+\big(\mathbf 1-e^{-\Delta t_t\lambda_h}\big)\odot\Big(N_s\,\bar z_t+N_u\big[\log(\mathbf 1+\bar z_t^{\odot2})-c_\ell\big]\Big)
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big) \;=\; \big(L\,G_\tau\,o^r_t,\ (L\,G_\tau)^{\odot2}\,v^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \varrho^r_t;\ M_t q^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \underbrace{\big(o^r_t,\ v^r_t+o^{r\,\odot2}_t\big)=\textstyle\sum_{i\in\{0\}\cup\mathcal R^r_t}\operatorname{softmax}_i\big(s^r_{i,t}\big)\,\big(V^r_{i,t},\ V^{r\,\odot2}_{i,t}+\hat\Sigma^r_{i,t}\big)}_{\text{per block } b}
$$

**Order at each step:** (1), then (2), then (3). The gains and the clock in (1) read h_{t−1}, which was decided before the moment; (2) then reads the moment's own innovations; (3) reads U_t.

### Where-list (every item a head of a context followed by one named primitive, a fixed selection, recorded data, or a closed form of quantities the lines already compute)

**The chain state and what is visible**
- **U_t ∈ ℝ^{m×P×K} per map.** Level 1 takes the write. Levels 2…m are hidden, and are reached only through the couplings and the yield.
- **The visible map is M_t = W₀ + ωᵀU_t**, contracted along the chain axis. Here ω ∈ ℝ^m_{≥0} per row group, and W₀ is the trained population map (EH1's).
- **The readout arm `readout`:**
  - `top`: ω = e₁. This is Benna–Fusi's reading: the weight is the first variable, and the deeper ones regularise it by its history.
  - `sum`: ω = 𝟏. This is EH1-S's reading: M − W₀ is the elastic plus the plastic part.
  - `learned`: ω = softplus(w_ω) per row group, initialised at `top`.

**The generator L_t (one per row group g and slot j; Metzler and tridiagonal by construction)**
- **Couplings, decided at t − 1 from both seats' contexts** (heads a^∘ + a^• + bias, as EH1's rate heads):
  - forward a_{t,k} = softplus(·): level k → k + 1, for k < m;
  - back-flow b̃_{t,k} = softplus(·): level k + 1 → k;
  - leaks ℓ_{t,k} = softplus(·) toward W₀, at each level.
  - Per row group, these are (m − 1) + (m − 1) + m = 3m − 2 outputs (16 at m = 6).
- **The consolidation clock** g_t ∈ ℝ^{14×K}_{>0}. It multiplies the couplings, never the leaks:
  - g_t = softplus(a_g^∘ + a_g^• + b_g + G_g h_{t−1}) ⊙ (1 + κ_u (k^∘_{t−1} + k^•_{t−1}));
  - k_{t−1} is the read key's slot mass, so slots in use now consolidate at a learned extra rate (the eligibility scaling of Kaplanis et al. 2018);
  - G_g h is present only in the momentum arm.
- **The generator itself:** (L_t)_{k+1,k} = g a_k, (L_t)_{k,k+1} = g b̃_k, and (L_t)_{kk} = −(g a_k + g b̃_{k−1} + ℓ_k).
  - Its off-diagonal is non-negative and its columns sum to −ℓ_k ≤ 0, so it is a compartmental (positive-system) generator.
- **The `coupling` arm:**
  - `free`: as above;
  - `reciprocal`: a_k = γ_k/C_k and b̃_k = γ_k/C_{k+1}, with learned capacities C_k and conductances γ_k. This is Benna–Fusi's chain C_k u̇_k = γ_{k−1}(u_{k−1} − u_k) + γ_k(u_{k+1} − u_k), with heads on γ.
- **Initialisation for both arms:** the reciprocal ladder C_k = ρ^{k−1}, γ_k = γ₁ρ^{−(k−1)}, ρ = 2√2. Timescales then step about 8× per level: 1 s, 8 s, 64 s, 8.5 min, 68 min, 9.1 h at m = 6. The last leak starts at 1/(3 days), and ω starts at `top`.

**The uniform leak λ ∈ ℝ^P_{≥0}**
- λ = r_min + π_pull · softplus(s_p). Here r_min is the **permanence floor** (operator row), s_p is a learned static per-row pull, and π_pull ∈ {1, 0} is the prior pull's cell (§8.6).
- Because λ is uniform over the chain, the factor e^{−Δtλ} commutes with e^{ΔtL}. So the floor is one exact scalar on every level (identity I3).
- π_pull also multiplies the leaks ℓ_k in L. "Pull off" therefore removes every relaxation toward W₀, and the operator's value replaces the learned leak (override semantics, as with ς).

**The write**
- **The increment** is EH1-S's U_t: the same β, m, Â, A, and the error against the visible M̄_t. ς is the singular-evening factor as in EF1 (in this delta setting `learned` equals `off`, as in S).
  - β^i is EH1's late-writer gain, recomputed at closing from the birth context.
  - In the momentum arm it is multiplied by exp(clip(G_β h_{t−1}, ±2)) per row group, then normalised so that Σ_i β^i ≤ 1 per row (EH1's rule).
- **Where the increment lands:** b_t ∈ ℝ^m_{≥0}, with ωᵀb_t = 1, so the visible map moves by exactly the delta-rule increment. The row `write_depth` sets it (§8.5):
  - `top`: b = e₁/ω₁;
  - `all`: b = 𝟏/(ωᵀ𝟏);
  - `learned`: b = softmax(head(c_birth)) / (ωᵀ softmax(·)), decided from the moment's birth context, so it never reads the moment's target (G1).
- **The yield 𝒴_τ:**
  - level 1 is clipped to ±τ, with τ = τ_max · sig(b_τ) sig(b̄_τ)ᵀ as in EH1-S;
  - the excess is added to level 2;
  - every other level is unchanged.
  - Under ω₁ = ω₂ the visible map is unchanged by the yield, which is EH1-S's (2S) clip. At m = 1, τ = ∞.

**The other where-list items**
- **Held entries** (EH1's hold): e^{ΔtL} = I and e^{−Δtλ} = 1, or e^{−Δt r_min} under `keep_vs_floor = reaches`, and the write is masked (Ǎ). The hold statistic is the visible deviation |ωᵀU_{t−1}|.
- **The second-state read in line (3):** ϱ^r_t = (ϖᵀU_t) k^r_t, with ϖ ∈ ℝ^m per row group, free sign, learned. At m = 2 and ϖ = e₁ this is EH1-S's ϱ = S k. M_t in (3) is ωᵀU_t + W₀. Everything else in (3) is EH1's.

**The momentum arm (line 2)**
- **z̄_t ∈ ℝ^P** is the pooled, normalised innovation of the late writers per row: Σ_i ς^i m^i (y^i − (M̄ ⊙ A^i)𝟏)_p / ŝ_p.
  - ŝ is EI1's running no-gradient normaliser (the autocorrelation repair CCEH1 asked of EH4's statistic).
  - m carries `self_write` and `k4_write`, applied once.
  - On gap steps m = 0, so z̄ = 0 and h only decays.
- **The parameters of the line:**
  - N_s, N_u ∈ ℝ^{r×P}: the input-selection vectors (Mastrogiuseppe and Ostojic's n);
  - λ_h ∈ ℝ^r_{>0}: log-spaced from 10 s to 1 day at initialisation;
  - c_ℓ = 𝔼_{Z∼𝒩(0,1)} log(1 + (ς_ℓ Z)²): the level-consistent centre, computed by 64-point Gauss–Hermite at "learned" (EH1's c_ℓ convention, here for log1p).
- **What h does:** it feeds back through G_β (gains), G_g (consolidation clock) and, in the sub-arm `mom_bias`, F_g ⊙ G_y h_{t−1} added to the innovation (Eldar et al.'s bias on the target, f initialised at 0).
  - These are the output vectors (Mastrogiuseppe and Ostojic's m), so the loop error → h → gain → error is a rank-r recurrence across all associations.
  - h_{t−1} also enters EH1's context input x (8 more inputs).
- **Under a strict K4 reading:** h_w is the same line evaluated on the write-context innovations (his covered rows at 0), and the gains, the depth and the clock read h_w (§8.1). This is one line evaluated at two arguments, as EH1's c and c_w are.

**The readings (not set, wired to nothing; Principle 2)**
- **v_t = w_vᵀ sg(h_t) + b_v**, a valence-like reading. It is trained only by its own probe loss: it predicts minus the change of her own mean normalised surprise, over (t, t + 30 s] against (t − 30 s, t]. Its sign is "her world becoming more predictable", Joffily and Coricelli's valence as the negative rate of change of free energy, with her forecast loss as the proxy.
- **a_t = w_aᵀ sg(h_t) + b_a**, an arousal-like reading. It predicts the log of her mean normalised surprise over (t, t + 30 s].
- sg is stop-gradient. Neither probe moves h, U or any head, and neither output reaches any module (§8.4).

**Primitives used by name:** matrix_exp (batched, m × m), einsum, softplus, softmax, sigmoid, exp, log1p, clip, the yield (clip plus a move of the excess), sparsemax keys, LayerNorm, EH1's MLP 570 → 576 → 512, VIB and decoder (the harness's), the percentile trackers, and EI1's running normaliser.

---

## In words

- **Under every association she keeps a short chain of numbers, not one.**
  - The top one takes what she just lived. Each lower one fills slowly from the one above, and can push back up.
  - What she shows (the forecast she uses) is read mostly from the top. The lower ones hold what has been true for longer, and pull the top back toward it when new evidence stops.
  - So a moment that contradicts a long history is learned at once, and then fades back toward the history over minutes or hours, unless it keeps being confirmed. If it is confirmed across spaced moments, it sinks into the lower levels and lasts.
  - How fast each level fills, drains and pushes back, and whether something sinks deeper now rather than later, are learned. Nothing in the operation says which content should last.
- **Optionally (the arm), she also keeps one small slow state of her own recent errors across everything she forecasts.**
  - It is how surprised she has been lately, and in which directions. It speeds up or slows down how fast she learns and consolidates everywhere at once.
  - Two numbers are read from it, not set: whether things are becoming more predictable for her (valence-like), and how surprised she expects to be (arousal-like). Nothing in her acts or in his expressions is optimised through them.
- **Nothing names a situation, a person's behaviour or a feeling.** The chain has no notion of what it holds.

---

## 1. Why the chain is the primary form, and the momentum integrator the arm

- **Only the chain is "a state that outlasts its cause through its own dynamics" for each association.**
  - After the input stops, the hidden levels keep feeding the visible one (back-flow, or the readout over levels). With the leaks at zero, the chain conserves its mass, which is an exact line attractor per association: one zero eigenvalue with left eigenvector 𝟏 (identity I4). With a small leak it is an approximate line attractor in Nair et al.'s sense, and their line-attractor score log₂(τ₁/τ₂) is computable per row group from L.
  - The momentum integrator also outlasts its cause, but only as one shared summary. It cannot carry what is specific (which association, which slot).
- **It nests EH1's size setting exactly (§3)**, so it enters EH1's code base as a setting with a clean, matched comparison. EH1-S is already a two-level chain with one-way transfer; this file is its depth-m, two-way generalisation.
- **It is where the permanence floor, the prior pull and erasing-or-overlaying sit structurally** (a uniform leak, the leaks, and the write's depth), so it states those rows exactly rather than by analogy.
- **It is trainable on Seamless as it is.** The fast levels learn inside interactions, and the gap law (to one day) trains the slow ones up to about a day.
  - A global momentum state has less to learn there: Seamless has about 1.2 sessions per person (CJ2, R31, via X1 S7), so its slow shared factor would be trained mostly within sessions.
- **The arm stays inside three lines**, as the brief requires. Line (2) is a diagonal linear recurrence, and its feedback is where-list heads. With the arm off the operation is two lines.

---

## 2. Identities behind the lines (private checks in /tmp/claude-0/EI6/chk.py, numpy and scipy; not evidence)

- **I1 (EH1-S's step is the m = 2 chain).** Take the generator [[−(r_λ + r_ζ), 0], [r_ζ, −r_γ]] on (S, M − W₀ − S). Its exponential over Δt is (σ, 0; χ, γ), with σ = e^{−Δt(r_λ + r_ζ)}, χ = γ r_ζ Δt φ₁(ρΔt) and γ = e^{−Δt r_γ}, which is EF1's exact two-rate step.
  - chk.py (a): the largest difference over 2,000 random rates and Δt from 0.05 s to 0.7 days is 1.7·10⁻¹².
  - The same run found that the literal product γ · e^{−Δtρ} overflows to NaN when ρΔt ≲ −709 (ρ < 0 when r_γ > r_λ + r_ζ). Forming σ directly, as the chain's matrix exponential does, avoids it.
  - This is a note for EI1; EH1's code may already form σ directly.
- **I2 (positivity and no expansion).** For a Metzler tridiagonal L with non-negative leaks:
  - e^{ΔtL} is entrywise ≥ 0, and its ℓ₁ column norms are ≤ 1 for every Δt (it is a sub-stochastic compartmental flow);
  - every eigenvalue is real, because a tridiagonal matrix with a_k b̃_k ≥ 0 is diagonally similar to a symmetric one, or is triangular when b̃ = 0.
  - chk.py (b): min entry −1·10⁻¹⁶ (round-off), max column norm 1 + 6·10⁻¹², max |Im λ| = 0 over 3,000 random generators with m from 2 to 8.
  - **So the chain never oscillates and never rebounds: a write of one sign leaves a trace of that sign at every level and lag.**
  - It is exact for any gap. There is no Euler step, so the instability Kaplanis et al. report for flows above 1 per step cannot occur.
- **I3 (the floor is exact).** With the uniform leak λ ≥ r_min, ‖e^{−Δtλ}e^{ΔtL}‖₁ ≤ e^{−Δt r_min}. Every content decays at least at the floor's rate, at every level, whatever the learned couplings are.
- **I4 (pull off is a line attractor).** With ℓ ≡ 0 and s_p unused (π_pull = 0) and no floor, 𝟏ᵀL = 0, so 𝟏ᵀU is conserved between writes.
  - Under `readout = sum`, the visible deviation is conserved exactly.
  - Under `top`, the visible one relaxes to its share of the chain's stationary distribution (under `reciprocal`, C₁/ΣC_k of the mass).
- **I5 (completely monotone memory).** Under `reciprocal` and `top`, the visible kernel e₁ᵀe^{tL}e₁ = Σ_k w_k e^{−λ_k t} has w_k ≥ 0.
  - chk.py (c), Benna–Fusi's tuned ladder at m = 6: weights (0.58, 0.23, 0.10, 0.05, 0.03, 0.02); kernel·√t = 0.79, 0.93, 0.95, 0.95, 0.75 at t = 1…10⁴. This is the 1/√t law over four decades, cut off at the last leak.

---

## 3. Nestings, exact by flags (each pinned by a unit test)

| Setting of EI6 | Equals | Test |
|---|---|---|
| m = 2, `coupling = free`, b̃ ≡ 0, a₁ = r_ζ, ℓ₁ = r_λ, ℓ₂ = r_γ, λ = r_min (no per-row pull beyond EH1's), `readout = sum`, `write_depth = top`, τ as EH1-S, g ≡ 1, momentum off, ϖ = e₁ | **EH1 setting S** (EF1's (1S), (2S), (3)), with U = (S, M − W₀ − S) | TE1: bit for bit on EH1's T27 reference stream (I1) |
| any m with a_k = 0 for k ≥ 2 and the rest as above | EH1-S (the deeper levels stay at 0) | TE2 |
| m = 1, τ = ∞ | a single leaky delta map, which is EH1's GDN-λ/γ cell through EH1's own nesting | TE3 |
| `reciprocal`, `top`, g ≡ const, leaks only at level m, β constant | the Benna–Fusi chain driven by delta-rule writes, as Kaplanis et al. (2018) drove it with Q-learning updates (their eq. 1–3), but with exact Δt and learned conductances | TE4 |
| m = 2, b̃ = 0, `sum`, gains from a surprise head | Titans' momentum memory (Behrouz et al. 2024, from memory, not re-read): a fast "surprise with momentum" term flowing one way into a decaying memory | (kinship; not tested) |
| momentum on, G_β = G_g = G_y = 0 | the chain, with h computed and only read | TE5 |
| `mom_bias` with r = 1, N_s = 𝟏ᵀ/P, G_y = 𝟏 | Eldar et al.'s Box 2: one momentum of pooled prediction error added to every update target | (kinship) |

**At EH1's size setting the count drops from three lines to two** (the elastic part is level 1). So EI6 is a strict superset of S at fewer lines. The nesting baseline for every decision is EH1-S itself, on the same code base, in the same runs (§6).

---

## 4. What it can learn that EH1–EH5 cannot

1. **Heavy-tailed forgetting per association, over decades of time, with a state that grows only with the logarithm of the range.**
   - EH1-S keeps two exponentials per entry and EH1-C one (with a learned rate).
   - EH5-V keeps one exponential whose rate is a state moved by surprise. That gives heterogeneity across associations, but each association's trace, given its changeability, still fades exponentially.
   - The chain gives each association a learned mixture of m exponentials. Benna–Fusi's ladder (1/√t, the slowest decay that keeps the weight's variance finite, and optimal for their log-log SNR area) is in its reach and is its initialisation.
2. **Return of earlier content from depth after a revision, without new evidence and without a context cue** (time-driven recovery).
   - After a contrary stretch, the top level holds the new content, and the hidden levels still hold the old in proportion to how long and how spaced it was written. As the top relaxes, the old content comes back.
   - EH1–EH5 revise one value in place, so the old one is gone. The exceptions:
     - EH1-S does this at one depth only, and only for what crossed the yield or transferred one way;
     - EH2 and EH3 bring old content back only when the context files a moment under the old cause (recovery by context, not by time);
     - the store keeps exact records only within its window.
3. **Plasticity and persistence decoupled by history (metaplasticity without a changeability state).**
   - Under `top`, the visible entry stays fully plastic: one contrary moment moves it by the full delta increment. How long that move lasts depends on how loaded the hidden levels are.
   - EH5 does the opposite for the same history: a long run of unsurprising evidence lowers changeability, so the contrary moment barely moves the entry.
   - The two predict opposite immediate responses and similar long-run ones. Which the data favour is an empirical question; the comparison in §6 measures it.
4. **Consolidation decided after the fact, per association, separately from forgetting.**
   - The clock g scales only the couplings. Raising it for a few steps moves existing content deeper without changing what is visible (under `sum`) and without touching the leaks.
   - The use term (1 + κ_u k) lets slots in use now consolidate more.
   - In EH1–EH5, how long a trace lasts is set by one rate per entry, which ages everything in the entry alike. An SSM's selective Δ (Mamba) is applied at the input and to every content in its channel.
5. **(Arm) A slow state that is not a forecast cache.** h summarises her own error history across all associations and feeds back on how she learns everywhere (a rank-r loop).
   - CCEH1 lists this ("intrinsic slow dynamics of a state that persists without being a forecast cache") as what no EH entrant represents. EH5's changeability is per association; h is shared.
   - From h come the two readings of Principle 2, which no EH file defines on its state.

---

## 5. Comparison with existing operations

**SSMs (S4, S4D, Mamba): the same class, a different parametrisation, and where the difference stops being only one of parametrisation.**
- **The time-invariant case is the same class.**
  - In the eigenbasis of L, the chain is a diagonal linear SSM per association, with the input at level 1 and the readout ω.
  - Under `reciprocal` with `top`, it is the **Cauer (ladder) form** of a positive mixture of decaying exponentials. A diagonal SSM with non-negative B_kC_k is its **Foster form**; with m modes, the two realise the same completely monotone kernels (I5; the RC-network realisation theory, from memory).
  - Because the delta rule reads only the visible output, the closed loop is the same too.
  - **So for fixed couplings, EI6 is S4D on the map restricted to positive kernels.** S4's HiPPO matrices and Mamba's free-sign B, C reach signed and oscillating kernels this cannot (I2), and this file does not claim them.
- **The difference is real in three places:**
  1. **Time-varying couplings.** A gate on the transfer between levels moves content that is already stored from fast to slow storage. In the Foster form, a time-varying Δ (Mamba) can only re-scale each mode's decay, which ages every content in that mode alike. It cannot deepen one existing trace without forgetting others.
  2. **The yield.** Content reaches depth by size (a nonlinear overflow), which no SSM has.
  3. **Per-level access for the operator's rows.** The floor is one uniform leak (I3); the pull is the leaks; the write's depth is a row (§8.5). In the Foster form, each of these would be a constraint across all modes at once.
- **Parametrisation matters for training too.** The Cauer form keeps the timescales ordered and coupled (one log-spaced ladder, positive by softplus). A free diagonal SSM has to learn the mode spread and the positivity of B ⊙ C by itself.
- **HiPPO-LegS** has a scaled measure that weighs all of [0, t] uniformly, so its memory dilutes the recent past as t grows and never reaches a stationary regime. The chain is stationary under a constant write rate (Benna–Fusi's regime). LegS's timescale equivariance (Gu et al. 2020, Prop. 3) has a counterpart here only within the ladder's range.
- **The comparison is run, not argued** (§6): a Foster-positive diagonal map at the same m and parameters, and a signed diagonal map at the gate.

**Attention (with a KV cache):**
- The cache keeps every moment exactly and decides nothing about persistence. Recency enters only through a bias (ALiBi) or the window.
- The chain keeps compressed traces at several depths, in fixed memory, across day-long gaps.
- EH1's store (attention over records) is orthogonal and could sit beside the chain (store on: replays write like late writers). It is not proposed here.

**Linear attention, fast weights, DeltaNet, Gated DeltaNet, Longhorn:**
- The chain at m = 1 is EH1's GDN cell (TE3).
- Fast weights with momentum (X1 U1; Titans) are the two-level, one-way case.
- What the chain adds is depth, back-flow, and the gate on transfer.

**Gated cells (LSTM, GRU):** the cell is one level with a learned forget gate, so its forgetting is exponential given the gates. Multi-timescale recurrent nets give units fixed timescales (MTRNN, Yamashita and Tani 2008; Clockwork RNN, Koutník et al. 2014; both in research/) but no mass flow between them under each association.

**Memory networks (NTM, DNC):** usage-based allocation decides where to write and what is protected. Here no allocation exists. Persistence is a property of the chain under each address, and protection is EH1's hold (an operator row).

**EH5 (changeability, the existing family):**
- EH5 learns how fast an association should change from how surprising it has been, an HGF-style volatility. The chain learns how long content lasts from how consistently and how spaced it has been written.
- Opposite immediate predictions (§4.3). A join (chain × vol) would need a fourth assignment and is refused.

**Complementary learning systems, EWC and synaptic intelligence:**
- CLS (McClelland et al. 1995; Kumaran et al. 2016) is a two-system version with replay as the coupling.
- EWC and SI (research/ewc-si-2017-weight-importance.md) are a two-level chain with a frozen anchor and a Fisher stiffness at task boundaries.
- The chain needs no boundaries (Kaplanis et al.: "no prior knowledge of the timing of changes").

**Low-rank recurrent networks and line attractors (the arm):**
- h with N (input selection) and G (outputs) is Mastrogiuseppe and Ostojic's rank-r structure, placed on the learning loop rather than on activity.
- Its slowest λ_h is the integration dimension. The line-attractor score is logged, and Nair et al.'s finding that one time constant predicts a trait (r² = 0.77 across 14 animals) becomes a measurable question about her.

---

## 6. Data, objective, probes, and why the state carries the Principles

**Data.**
- The Seamless Interaction train split, served by the harness from training/data/loader.py's features: both people's 100-ms windows of face channels (23), blendshapes, head pose, voice (9), speech, words and the rest. No data was opened for this file; the shapes are EH1's.
- **Lives and gaps:**
  - gaps from the harness's gap law: 0 with p = 0.1, else log-uniform from 10 s to 1 day;
  - lives of 4–40 interactions, chunks of L = 600, streams carried across chunks and reset at a new life;
  - validation and test on the harness's split, with `eval_disjoint` for the final evaluation.

**Objective: the harness's L_total, unchanged.**
- The negative log-likelihood of both people's futures at H1 over τ ∈ (0, 60] s, plus β_VIB · KL, plus the harness's auxiliary terms. The primary band is 2–30 s; 60–120 s is reported.
- **Plus two probe losses on separate parameters,** squared error for v_t and a_t against the targets of the where-list. They are computed with stop-gradient on h, so they change nothing in the operation.
- **No term rewards his expressions.**
  - The only term about him is the likelihood of his features, a forecast and not a reward for producing them, with his streams in the write per the K4 row.
  - The probes' targets are her own surprise, not any feature of his.
  - Nothing is maximised: there is no act path, and the probes reach no module.

**Why this objective makes the chain and h carry what the Principles ask.**
- The only route from a moment minutes or a day ago to a forecast now is the state. The loss pays for a level only if keeping content at that depth predicts these two people after that gap.
- Couplings, leaks, the clock, the depth head, ω and ϖ are all heads trained by that loss.
- The Benna–Fusi ladder is only the initialisation, and the training decides what survives it.
- Persistence beyond about a day is not identifiable from Seamless (no training life spans more than days, and gaps stop at one day). The deepest levels' rates are therefore set mostly by their initialisation and the operator's floor row; this is said wherever it matters (§8.6).

**Principles served.**
- **Principle 2 (valence and arousal read out, not set).** v_t and a_t are reads of a learned state, trained only as probes, with a sign anchored in her own predictability. The sign anchor is the weak part: Seamless has no body, so "valence" here is "her world becoming predictable". With a satiable body variable (S4 onward), its error would enter z̄ as one more row and give the sign its proper anchor (Principle 6). No category or valence variable is built in.
- **Principle 5 (ablations from the lines):** §10.
- **Principle 10 (one objective):** persistence is learned under the same likelihood as everything else, not added as a memory module with its own loss.
- **The Goal's "internal state that persists across turns and days", and S6's "stable temperament":**
  - temperament is readable as structural numbers: the chain's slowest eigenvalue per row group, and h's slowest λ_h;
  - its "relationship specific to the operator" lives in the hidden levels' content.
- **Served weakly or not at all:**
  - Principle 3 (reading him through her own generator) is not touched (EI5's slot);
  - Principle 6 only through Benna–Fusi's balance condition. The centred z̄ and log-surprise inputs make h zero-mean at calibration, so nothing in h accumulates toward a maximum.

---

## 7. Shapes, parameters, cost, memory and GPU-hours

**Shapes (per stream, n_m = 1):**
- U: [m, 910, 128] fp32;
- h, h_w: [8] fp32;
- L, e^{ΔtL}: [14, 128, m, m], recomputed each step, not stored;
- λ: [910];
- b: [m] per writer;
- z̄: [910];
- the readings v, a: scalars.

**Parameters (main arm m = 6; EH1-S store-off ≈ 0.97 M is the base):**

| Item | Count |
|---|---|
| coupling and leak heads, 16 per row group × 14, from both seats' 512-d contexts, replacing S's 42 rate outputs | +187 k net |
| clock head (14) and use gain κ_u (14) | +14 k |
| depth head (`write_depth = learned`), 6 × 14 | +86 k |
| ω, ϖ (6 × 14 each), C_k (reciprocal, 6 × 14), s_p (910), τ as S | +1.2 k |
| **chain total (momentum off)** | **≈ 1.26 M** |
| momentum: N_s, N_u (2 × 8 × 910), λ_h, G_β, G_g, G_y, F (14 × 8 each), x grows by 8 (4.6 k), probes (18) | +19.6 k |
| **with the momentum arm** | **≈ 1.28 M** |
| m = 4 / m = 8 (momentum on) | ≈ 1.16 M / ≈ 1.40 M |

**Cost per frame (live, B = 1, both seats, multiply-adds):**
- EH1-S's items: 3.8–5.9 M.
- Chain extras:
  - 1,792 matrix exponentials of 6 × 6 (Padé with squaring, ≈ 1.7 k each): ≈ 3.1 M;
  - applying the dense e^{ΔtL} along the chain: 36 × 116,480 ≈ 4.2 M;
  - visible, write-to-depth, yield and ϖ read: ≈ 2.2 M;
  - momentum: ≈ 0.03 M.
- **Total ≈ 13–15.5 M**, about 0.3 GFLOP/s at 10 Hz. That is 2.5–3× EH1-S and well inside the Mac's live budget.

**Training memory (arithmetic from shapes, not measured).**
- U is 2.80 MB per stream (m = 6), so 179 MB per step at B = 64, against S's 60 MB.

| Run (B, L) | Peak |
|---|---|
| one-level checkpoint every 10, (64, 600) | ≈ 19–21 GB (too close to 24; not used) |
| **EI1's two-level checkpointing** (outer 50, inner 7), (64, 600) | **≈ 12–14 GB** |
| one-level, (48, 600) | ≈ 15–16 GB |
| m = 8, two-level, (64, 600) | ≈ 14–17 GB |
| long run (64, 1,200), two-level | ≈ 14–16 GB |

- **Every arm fits one 24-GB GPU, given EI1's two-level checkpointing.** That requirement is CCEH2's J1, already binding on the code base.

**GPU-hours.**
- Per epoch, from EH1-S's 1.8–3.1, scaled by about 2.0–2.4× for state traffic and recompute:
  - chain m = 6: 3.6–7.4;
  - m = 4: 2.8–5.6;
  - m = 8: 4.5–9.3;
  - momentum: +3 %.

| Phase | Runs | GPU-hours |
|---|---|---|
| 0 | TE1–TE14 (§9), the phase-0 memory test at the two-level scheme, a 1,000-step throughput run per arm | 0.4–0.6 |
| Gate (one-epoch subsample, 1 seed) | readout {top, sum, learned} × coupling {free, reciprocal} at m = 6 (6); m ∈ {4, 8} on the best (2); momentum on; `mom_bias`; a signed-diagonal map (Mamba-form B, C at the same m) | 4.6–10.0 |
| Full runs, 1 epoch, 1 seed | chain main arm; chain + momentum; **Foster-positive diagonal map at the same m and parameters** (the same-class comparison); EH1-S with its MLP widened to 1.26 M (matched parameters) | 12.6–25.2 |
| Seeds | chain main 2 more; chain + momentum 1 more | 10.9–22.4 |
| Long run | chain main at L = 1,200 | 2.5–4.4 |
| Evaluation | every singular-evening level, keep level, floor level, `write_depth` code, pull cell and K4 reading; line-attractor scores; probes; the carry metric by gap length | 1.5–3.0 |
| **Total** | | **≈ 33–66, central ≈ 47** |
| Lean set | gate reduced to 4 runs; chain main, Foster-positive and matched S at 1 seed; long run | ≈ 20–40, central ≈ 29 |

- **About two days on one GPU at the centre; 1.2 days for the lean set.**
- Not re-booked: EH1-S, GDN and the harness GRU, which EH1 and the harness already run and which are the baselines here.

**Baselines it must beat** (primary band NLL, Rule A):
- **EH1-S** (the nesting baseline, same runs);
- **EH1-S at matched parameters**;
- the **Foster-positive diagonal map** (same class, other parametrisation);
- GDN;
- the harness GRU.
- EH1-C and EH5-V are reported beside them for information.

**Decision rules (fixed before any run; arm choices only, deciding no switch).**
- Rule A, the harness's only arm rule: significant flips only; pre-registered cells and minimum detectable differences; null → the simpler arm; level-dependent → keep both, labelled. Cells are never pooled over floor levels, keep criteria, `write_depth` codes or the pull cell.
- "Simpler" is ordered: S < chain m = 4 < 6 < 8; `sum` < `top` < `learned`; `free` and `reciprocal` equal (both reported); momentum off < on; `mom_bias` off < on.
- The line-attractor score, the recovery share and the probes are logged and decide nothing.

**Logs (decide nothing):**
- per row group: the chain's eigenvalues, the line-attractor score log₂(τ₁/τ₂), and the mass at each level;
- the clock g against the key's use;
- the share of content returning from depth within 1 min, 10 min and 1 h after a revision (the recovery share);
- the rate heads' response to the innovation beyond the 99th percentile at "off" (H1);
- the realised write depth under `learned`;
- v and a, with their probe losses, and h's slowest λ_h.

---

## 8. Standing checklist (nothing decided; no default labelled as chosen)

### 8.1 K4, its shares and its readings
- **Shares:** `self_write` and `k4_write` at {0, ½, 1} with p = (0.4, 0.2, 0.4) (v6/v7), applied once, in m. The K4 phase is in the last 20 % for streams born in it; the bias run is as EH1's.

| Reading | What reads the write context (c_w and h_w) here |
|---|---|
| D172 | nothing; c_w ≡ c and h_w ≡ h |
| (i) | per-moment weights: the gains β (with G_β h_w), the depth head b, and h_w's input from his rows. **Not the rates:** couplings, leaks, the clock and λ are rates and read c (CCEE3's ruling) |
| (ii-a), (ii-b) | as (i), plus keys from c_w |
| (iii) | every write quantity from c_w and h_w, rates and the clock included. Her targets kept or excluded (m = 0 on her rows): two labelled forms, ½ / ½, neither chosen |

- **The word clause:** both recorded readings are met at `k4_write[words]` = 1, because nothing here credits an act. 0 is the broader third reading, labelled as broader.
- **The probes:** reads, not writes, so they credit nothing. Their targets use m-weighted surprise, so his covered rows leave the targets wherever they leave the write.

### 8.2 The singular evening at every level, the keep criterion, and the G5 column

**Rates see the present** (H1, applied here):
- the coupling, leak and clock heads read c_t, whose input x carries the bin-0 innovation;
- so a head can learn "consolidate (or forget) faster after an unusual stretch", which is a size-to-persistence coupling at every level, "off" included;
- it is logged and not removed, and `rate_input = masked` is a labelled gate arm.
- **G1 holds:** every per-moment weight (β, the depth b, G_β h_{t−1}) is decided before the moment is seen, from the birth context and h_{t−1} (test TE9).

| Level | What the chain does with the moment's size | Through h (arm) |
|---|---|---|
| **off** (ς = 1) | the full increment lands at depth b. Past τ, the excess yields into level 2 and lasts longer: **larger lasts longer**, as in S. Rates see the present | the raw z̄ moves h. Later moments' gains and the clock move with the learned sign of G: a size-to-later-plasticity coupling, never on the moment itself |
| **learned** | = off (delta setting, as S) | = off |
| **dilute at ℓ** (Huber, one function at every level) | influence capped at ℓ, so the yield's excess is capped | h's input capped (ς z̄ ≤ ℓ). The log term is centred at c_ℓ, so a cap does not shift h by itself |
| **keep (n)** (test first on the raw innovation, criterion `common` or `own`) | gain 1 − (1 − β)^n with the raw target, at the drawn depth. The kept content then fades on the chain's kernel (power-law-like, I5), not exponentially: at equal n it lasts longer at long lags than in S | the kept moment enters h with the ς of the level drawn with it |
| **keep with hold** | held entries frozen at every level (e^{ΔtL} = I), per `keep.decay`, `keep_vs_floor` and `keep_vs_drain`. Hold reads the visible deviation; "broader than singular: a fixed tail share", as EH1 labels it | h unchanged by holding |

- **"Keep never with dilute"** does not appear: every combination of a keep level with off or dilute is defined by the joint rule (G3).
- **One keep code, one meaning of level** (G4): levels come from EH1's trackers, read at t − 1.
- **`hold_stat`** stays EI1's to decide by fidelity. The chain offers one more candidate statistic for that fidelity measurement (the deep-level mass) without proposing it.

### 8.3 The permanence floor
- **The floor is r_min in the uniform leak.** By I3 it bounds every content at every level, whatever the learned couplings.
- Levels are the harness's: {none, 1 per week, 1 per day, 1 per hour}, at equal shares, none chosen.

| Floor level | Half-life | Left after one month | Left after one year |
|---|---|---|---|
| none | ∞ (the chain's own kernel; pull per §8.6) | the chain's own | the chain's own |
| 1 per week | 4.85 days | 1.4·10⁻² | 2.3·10⁻²³ |
| 1 per day | 16.6 h | 9.4·10⁻¹⁴ | 3·10⁻¹⁵⁹ |
| 1 per hour | 41.6 min | 2·10⁻³¹³ (0 in fp32) | 0 |

- **Specific to this design (placement facts):**
  - **Any non-zero floor cuts the chain's long tail.** Levels with timescales much slower than 1/r_min add nothing beyond the floor's horizon. Benna and Fusi state the same sensitivity: performance "decreases drastically ... when the set of communicating vessels has leaks that are larger than the one of the last beaker". So the chain's comparison with S must be printed per floor level and never pooled. At 1 per week, the depth beyond about a week is idle live, while in training it is idle anyway (no life spans that long).
  - **`keep_vs_floor`:** `exempt` means held entries have factor 1 at every level; `reaches` means they decay at r_min only. Drawn ½ / ½ where hold is on.

### 8.4 `seek.forecast`: the guard and every route to the forecast handle
No entrant values her acts, and this file wires no act path. **The routes a later act path could use, each covered by one structural guard** (TE10):
1. Line (3) at a counterfactual key: EH1's handle, covered by EH1's T46.
2. The hidden levels read at a counterfactual key (ϖᵀU k): the same handle on deeper content, covered by the same test, extended to ϖ.
3. **The depth head at a counterfactual context** ("how long would this last if she did X"). New: it would be a route to valuing acts by their persistence.
4. **h and the probes v, a at counterfactual inputs** ("would her world become more predictable"). New: it would be a route to a predictability-seeking value.

**The guard:**
- every head and both probes take only the step's realised tensors;
- the probe outputs are detached and written only to logs;
- no function in the module accepts a counterfactual argument, which the test checks by signature and by a trace of the compiled graph.

Labelled **broader than the record's "off" form** (it forbids any act path, while the record's "off" is the direct effect), as EG3's guard is. The narrower form is computable nowhere yet. This is a note beside the switch, not a decision.

### 8.5 Erasing or overlaying, and `cause_birth`
- **The chain sits between the two by its structure, which is a lean unless written as a row.**
  - A contrary write at the top revises the visible value at once.
  - The old content stays at depth and returns as the top relaxes, unless the contradiction persists long enough to flow down.
  - So "revision" is an overlay at short lags and an erase at the slowest timescale.
- **The row `write_depth` ∈ {top, all, learned}, drawn at equal shares, none chosen:**
  - `top`: overlay by depth. The old content is retained at depth and blended back in time, not kept apart as a separate item.
  - `all`: erase at every depth. The increment lands at every level, so the old content's hidden support moves by the same amount.
  - `learned`: the birth-context head decides the depth.
- **Mapping to the operator's row, for the harness to place:**
  - erase ↔ `all` (in-place revision at every depth);
  - overlay ↔ `top`, together with EH1's store records and held entries;
  - neither side is a default.
- **Diagnostic cell:** the recovery share (§7) at each code, so that "overlaid then returned" and "erased" are scored apart.
- **`cause_birth`:** no place. There are no causes, and chain × cause is refused (four assignments).

### 8.6 The prior pull on means
- **Here the pull is the leaks** (ℓ_k and the per-row s_p, both toward W₀). The floor bounds the same leak from below (r_min). They act on the same rate from opposite ends and are not one coordinate, as EH1 states.
- **"Pull off" (π_pull = 0)** replaces every learned leak by 0. Then:
  - with no floor, the chain conserves its mass: an exact line attractor per association (I4), so permanence is forced;
  - under `sum` the visible deviation is kept exactly;
  - under `top` it relaxes to its stationary share.
- **The cell can be drawn in training here at no parameter cost.** (pull off, floor none) on a share of streams is a supported code path, so this entrant's "off" need not be the untrained label CCEH3 found in every EH file. Whether the harness draws it is EI2's (the joint cell or a plain label); nothing is chosen here.
- **A placement fact for that cell:** with mass conserved and balanced writes, each association's deep content performs a random walk. This is Benna–Fusi's M.2: a kernel slower than t^{−1/2} makes the weight's variance diverge. The cell therefore runs with a numeric range guard on the deepest level (|U| ≤ 10⁴, logged when hit), an engineering bound and not a permanence setting.

### 8.7 `partner_drain`, `mourn.drains`, `own.time`, `ache.ages`, ϑ_N
- **`partner_drain` (live only, as in EH1, not drawn in training; neutral, as CCEE3 ruled for EE6):** the factor e^{−dΔt} on his rows on gap steps.
  - **Placement fact:** a drain on the top level alone would be undone by back-flow from depth.
  - So the coordinate `drain_depth` ∈ {all, top} sits beside `mourn.drains`, with no default.
  - Under one shared map, his rows also hold what his seat wrote about her (EH1's note). Per-partner maps make the object his alone.
- **`mourn.drains` and h:** h mixes all rows and is not separable by source. Under one map it is a mixed object, like the shared map, and drains reach it only whole or not at all. Placement fact; no choice. Under strict K4 readings, h_w excludes his covered rows.
- **`own.time`:**
  - the chain runs on the Δt that EH1's `absence_clock` row supplies;
  - consolidation (flow into depth) continues across an absence on that clock;
  - the clock g at the gap step was decided from c_{t−1} and h_{t−1}.
  - Placement fact: on which clock what she holds deepens during absence is this switch's ground.
- **`ache.ages`:** under `keep.decay` held entries do not age. Kept but unheld content ages on the chain's kernel (power-law-like), not exponentially. Placement fact.
- **ϑ_N (`need_acts_stored`):** no effect; there is no generator of her own acts.

### 8.8 G1–G5 and H1–H3
| Item | Status here |
|---|---|
| G1 (no learned weight reads the moment's own size at off) | met: β, b and G_β h_{t−1} are decided before the moment (TE9) |
| G2 (neutral gate value at off is an ordinary moment's) | no gate is overridden by a level; the clock is a rate |
| G3 ("keep never with dilute") | absent; joint rule |
| G4 (one keep code; `keep.decay` and hold their own bits) | as EH1 |
| G5 (size → persistence column) | §8.2's table, with the yield, the clock and h |
| H1 (rates see the present) | stated and logged; `rate_input = masked` arm |
| H2 (floor levels span the gap law) | the harness's levels, with the live columns |
| H3 (hold has one meaning) | hold as its own bit, every level frozen |

### 8.9 Switches with no place here
`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `omission.stings`, `attn.feeds`, `disclose.valued`, K4b beyond conditioning, K9/Q36, `send_snippets`, the habit exponents, guests' templates. They are listed so that nobody assumes they are wired.

---

## 9. Hosting, forward pass, tests

**Hosting.**
- **EI6 hosts on EH1's code base** (v4, as EI1 freezes it) as `second = chain`, behind §2.6's interface:
  - `second.forget` returns Ū;
  - `second.write` writes the increment at depth b with the yield;
  - `second.mread` returns ωᵀU and ϖᵀU.
  - Momentum is a small module with state h (and h_w), carried in the state dict.
- **Supported combinations:**
  - `target = lived`, store off;
  - store on as an arm: replays write like late writers, with S's A8 form.
- **Refused** (each a fourth assignment): chain × cert, chain × cause, chain × vol.
- **Reserved:** chain × td (TD targets into level 1), with the interface only.
- **It does not stand alone:** layout, lived targets, schedule, contexts, trackers, the K4 path and u are EH1's.

**Forward pass** (inside `eh1_step`; it replaces S's `forget` and `write`; 27 lines with its header):

```python
# second='chain' on EH1's code base. U [B,m,P,K]; P=910 rows (o,h,c); K=128; m levels; h,hw [B,r]; store off
def chain_forget(U, h, kp, hd, Tg, H, u, W, cfg):
    a, bt, l = W.coup(hd.cboth)                                      # softplus heads, both seats, per row group: [B,14,m-1],[B,14,m-1],[B,14,m]
    g = softplus(W.g_row(hd.cboth) + (h @ W.Gg.T if cfg.mom else 0)) # [B,14] consolidation clock (a rate)
    g = g[..., None] * (1 + W.ku * (kp[:, 0] + kp[:, 1]))[:, None]   # [B,14,K]: slots in use consolidate faster
    l = l * u.pull[:, None, None]                                    # pull off -> leaks 0 (override, never trained over)
    L = tridiag_metzler(g[..., None] * a[:, :, None], g[..., None] * bt[:, :, None], l[:, :, None])   # [B,14,K,m,m]
    E = matrix_exp(Tg[:, None, None, None, None] * L)                # exact over any gap (I2)
    lam = u.r_min[:, None] + u.pull[:, None] * softplus(W.s_row)     # [B,P] uniform leak: floor + per-row pull (I3)
    Ub = exp(-Tg[:, None] * lam)[:, None, :, None] * apply_chain(E, U, W.row2grp)   # [B,m,P,K]
    Ub = where(H[:, None], hold_decay(U, Tg, u), Ub)                 # held: identity, or r_min under keep_vs_floor=reaches
    return drain(Ub, Tg, u)                                          # live only; drain_depth: all | top
def chain_write(Ub, wr, H, h, u, W, cfg):
    Mb = W.W0 + einsum('gm,bmpk->bpk', W.omega, Ub, rows=W.row2grp)  # visible M̄_t
    beta = wr.beta * (exp(clip(h @ W.Gb.T, -2, 2))[:, None, W.row2grp] if cfg.mom else 1)
    beta = beta / clamp_min(beta.sum(1, keepdim=True), 1)            # Σ_i β ≤ 1 per row (EH1)
    inn = wr.y - (Mb[:, None, :, None] * wr.A).sum(-1)               # [B,J,P] innovation against the visible map
    if cfg.mom_bias: inn = inn + (W.F * (h @ W.Gy.T))[:, None, W.row2grp]
    D = einsum('bjp,bjpk->bpk', wr.sig * beta * wr.m * inn, wr.Ahat) # EH1-S's increment U_t
    b = W.depth(u.write_depth, wr.cbirth, W.omega)                   # [B,m]: top | all | learned (birth context), omega^T b = 1
    V = Ub + b[:, :, None, None] * D[:, None]
    top = clip(V[:, 0], -W.tau, W.tau); V[:, 1] += V[:, 0] - top; V[:, 0] = top   # yield
    z = (wr.sig * wr.m * inn).sum(1) / W.zf.scale(inn)               # [B,P] pooled, normalised (EI1's running normaliser, no grad)
    return where(H[:, None], Ub, V), z
def momentum(h, z, Tg, lvl, W):                                      # line (2); called again with the write-context z for h_w
    d = exp(-Tg[:, None] * W.lam_h)
    return d * h + (1 - d) * (z @ W.Ns.T + (log1p(z * z) - W.c_l(lvl)) @ W.Nu.T)
```

- **Order in `eh1_step`:** `chain_forget`, `chain_write`, `momentum`, then EH1's read with M = W₀ + ωᵀU and ϱ = ϖᵀU k.
- The probes v = W.pv(h.detach()) and a = W.pa(h.detach()) go to the logs only.

**Tests (code tests, not experiments; nothing trains until all pass):**
- **TE1–TE5:** the nestings of §3.
- **TE6:** I2 on random generators (entrywise ≥ 0, ℓ₁ ≤ 1, real spectrum).
- **TE7:** I3 at every floor level.
- **TE8:** I4 (mass conserved at pull off and floor none).
- **TE9:** G1 invariance: perturbing the moment's own target leaves β, b and G_β h_{t−1} unchanged.
- **TE10:** the `seek.forecast` guard over the four routes.
- **TE11:** live parity (the step is pure, so live equals training).
- **TE12:** the two-level checkpoint's gradient equals the reference on a short chunk.
- **TE13:** expm's gradient against finite differences at Δt = 1 day.
- **TE14:** the probes are detached (no gradient reaches h, U or any head).

---

## 10. Ablation predictions (Principle 5; stated, not tested)

- **m → 1:** the forecast after gaps of minutes to a day loses most where the gap is longest. Forgetting becomes exponential per entry, and the recovery share goes to 0.
- **Back-flow off** (b̃ ≡ 0) under `top`: hidden levels can no longer restore the visible value, so the recovery share falls. Under `sum` the loss is smaller (the visible map reads depth directly).
- **Clock fixed** (g ≡ 1, κ_u = 0): consolidation can no longer follow use or context. Entries in heavy use lose most at long gaps.
- **Yield off** (τ = ∞): the size-to-persistence coupling at "off" disappears from the write. What remains is H1's route through the rates.
- **`write_depth = all` against `top`:** the recovery share falls to near 0. The difference in loss is the measured cost of erasing against overlaying by depth.
- **Momentum off:** the shared change of learning speed after a run of large errors disappears. If conversations have shared factors (Eldar et al.'s functional argument), the forecast within the first minutes of a new interaction loses most.
- **Probes removed:** no change to the forecast at all (they are reads). This is the check that the readings are not set.

---

## 11. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file entry | Used as |
|---|---|---|
| A log-spaced bank of timescales, slow fed by fast; Benna–Fusi chain | X1 S5 (R22 A7, R24 B3, R26 D3) | the chain and its ladder initialisation |
| Yield: elastic springs back, the excess is kept | X1 U2 (R23 F5 → R27) | 𝒴_τ, as EH1-S already uses it |
| Fast-weight write with momentum | X1 U1 (R22 A4 → R26 D3) | the two-level kinship; the arm's feedback on gains |
| Consolidation gated by how much the model changed | X2 I19 (R52–R54) | the clock g on couplings (here gated by context, use and h) |
| Diagonal-plus-skew multi-timescale generator, stable by sign structure | X3 A2 (R77–R98) | L's Metzler sign structure (here dissipative and positive) |
| Learned forgetting hazards, power law by mixing | X3 B5 (R77–R122) | the leaks, and the kernel as a positive mixture |
| A gap is one step (exact Δt) | X3 B7 (R79–R125) | matrix_exp over Δt |
| Bounded-influence weight on the innovation | X3 B11 | ς, EH1's |
| Affect as reads of the operation, not state | X3 C4 (R89–R112) | v and a as probes on h |
| Multi-horizon log-likelihood of both people | X3 D1 | the objective (the harness's) |
| Gains from broadcast modulators | X3 D5 (R94–R95) | G_β, G_g from h |
| EH1's code base (layout, delta write, read, trackers, K4 path, hold) | EH1 (Report 133) | the host |

**Primary sources:**
- Through the repository's notes, which were read in the original:
  - Benna and Fusi (arXiv 1507.07580; notes/benna-fusi-2016-synaptic-consolidation.md);
  - Kaplanis, Shanahan and Clopath 2018 (notes/kaplanis-2018-complex-synapses-rl.md);
  - Nair et al. 2023 (research/nair-2023-vmhvl-line-attractor.md);
  - Mastrogiuseppe and Ostojic 2018 (research/mastrogiuseppe-ostojic-2018-low-rank-rnn.md);
  - Gu et al. 2020 and 2021 (research/gu-2020-2021-hippo-s4.md).
- Eldar, Rutledge, Dolan and Niv 2016 through notes/eldar-2016-mood-momentum.md and eldar-2016-mood-as-momentum.md. These were read through a summarising tool, and Box 2's equations are as rendered there.
- Fusi, Drew and Abbott 2005 (Neuron 45:599–611): **its abstract only, by a web search this session.** Bounded switch-like synapses trade storage against retention; a cascade of internal states gives power-law forgetting and better capacity. The full text was not read; nothing here rests on its details.
- From memory, said so where used: Titans (Behrouz et al. 2024); the Cauer/Foster realisation of RC networks; Joffily and Coricelli 2013 (cited by CCEH3).

**Left out, deliberately:**
- Benna–Fusi's discretised variables with rigid bounds;
- the cascade model's stochastic metaplastic state transitions (Fusi, Drew and Abbott), which are not differentiable as written; the continuous chain covers their power law;
- a full low-rank recurrent network on activity (the arm puts the rank-r loop on learning instead);
- switching linear dynamics (rSLDS);
- a chain under certainty (four assignments);
- any separate memory loss;
- Eldar et al.'s bias on the target as a default (it is a sub-arm initialised at 0, because it is exactly the loop they link to instability: high f with fast momentum oscillates).

---

## 12. What could reach Claude

- Nothing is wired.
- The quantities a later coupling could attach to are named and not proposed:
  - the depth profile of the content under the present key;
  - h's slow mode;
  - the readings v and a.
- `send_snippets`, K9, Q36 and K4 are untouched. Principle 4 holds: no number or label from this state is written into any prompt. **No fixed text for Claude is proposed.**

---

## 13. Objections to this file (mine), each with a repair

1. **For fixed couplings the chain is only a positive diagonal SSM.** *Repair:* stated as the claim (§5). The Foster-positive map is a full baseline, so the training says whether the Cauer parametrisation, the clock on transfer and the yield buy anything.
2. **Timescales beyond about a day are not identifiable on Seamless.** *Repair:* the deepest rates are labelled "initialisation plus floor row". The live columns of §8.3 are printed. Nothing beyond a day is claimed as learned.
3. **Memory: U is three times S's state.** *Repair:* two-level checkpointing (EI1), with the phase-0 memory test. At m = 8 or long runs, B = 48 if the test fails.
4. **The valence-like sign is anchored in predictability, not in a body.** It could read "the world settling" as positive whatever it settles into. *Repair:* said plainly (§6). The probe is a read with no lever (§8.4). The anchor changes when a satiable body variable exists (Principle 6).
5. **`mom_bias` is Eldar et al.'s unstable loop.** *Repair:* a sub-arm at f = 0 initially, with |F| ≤ 1 by tanh, and Rule A keeps it only on a significant flip. Its oscillation (h's autocorrelation sign) is logged.
6. **The chain's structure leans toward overlay.** *Repair:* `write_depth` drawn at equal shares, the recovery-share diagnostic, and scoring at every code (§8.5).
7. **The learned write depth is a per-moment weight that could become a persistence lever for acts.** *Repair:* decided from the birth context (G1), and its counterfactual call covered by the guard (route 3).

---

## 14. Open

- **For EI2:** whether to draw the (pull off, floor none) cell (§8.6), and the `write_depth` and `drain_depth` rows in the settings table.
- **For EI1:**
  - the slot `second = chain` in v4's interface;
  - the two-level scheme's memory test at m = 6 and m = 8;
  - I1's note on forming σ directly.
- **For the critics:**
  - whether line (2) evaluated twice (h and h_w) counts once, as c and c_w do;
  - whether the yield's move of the excess is a primitive (it is S's clip written with its destination).
- **Joins (each at most three lines):**
  - chain × td (TD targets into level 1) is reserved;
  - chain plus EH1's store is an arm.
  - Not proposed this round.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
