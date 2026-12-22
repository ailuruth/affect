# ES3: the turn-taking projection, run-ready (J-vp on v10.4), with J-vp-tc written and booked

Designer ES3, round ES, 2026-12-22. Slot: row ES3 of op-round-ES/00-brief.md. **Deepens ER2** (op-round-ER/ER2-turn-taking-projection.md, J-vp). Read for this file: the ES brief; problem-core-operation.md (the operator decision of 2026-12-21); brief.md at the repository root; the top of report.md (summary, the open list with its context notes, Report 143); critic-CCER1.md, critic-CCER2.md and critic-CCER3.md; ER2 in full; ER5 (code base v10.3, harness v17); EQ6's three lines (to write the join). No data was opened. ES1 writes v10.4 in parallel; §9 states what this file needs from it.

**Primary sources checked on the web this round** (read, nothing downloaded): arXiv 2205.09812 (abstract page and ar5iv rendering), 2401.04868 (abstract page), 2403.06487 (ar5iv rendering), 2209.05161 (abstract page). §3 says what each confirms or corrects.

**Private files** in /tmp/claude-0/ES3/ (none of this is evidence): len.py and cnt.py (CCEH1's script, copied unchanged from /tmp/claude-0/ER2/), eq.md (this file's display blocks, counted), chk.py (the write's gradient identity with the normalised class embedding, the projected step's monotonicity on random states, and the shape of a band-passed cross-correlation under timing jitter), price.py (both price footings).

## Count and length, first

- **Equations: three display lines, three assignments, in every setting** of this file: (1) projection, (2) memory, (3) read. Under `strong` and `complete` the block (1s) is EQ6's and ER2's, byte for byte. It is the shared reading R, counted on both R footings as the record does; it is not a fourth line.
- **Counting convention:** CCEB1's as kept through CCEN1 with R-N1, CCEO1's rulings R-O1 to R-O6, R on both footings (R-O2). Tokens from CCEH1's script, copied unchanged and run over this file's display blocks (labels included, as ER2 and EQ6 counted them). Every state- or input-dependent term is displayed; parameter-only terms (the normalised class embedding, the ball radius, M₀'s parametrisation), schedule facts (the gap sub-step, the keep flag, the window validity) and logs read by nothing go in the where-list.

| Setting | Lines | Weak | Strong, R sym. | Strong, R wr. | Against ER2 (same footing) | Against EQ6 main (560 / 580 / 663) |
|---|---|---|---|---|---|---|
| **J-vp, ES3 main** | (1) 145, (2) 167, (3) 60 | **372** | **392** | **475** | **longer by 11 (+3.0 % weak; +2.4 % R wr.)** | shorter by 188 (−33.6 % weak; −28.4 % R wr.) |
| arm `vap.write_at = fresh` (reported, never chosen by loss) | (1), **(2·f) 197**, (3) | 402 | 422 | 505 | +41 (+11.4 %) | shorter by 158 |
| **J-vp-tc** (join with EQ6; booked only with its equal-state cell, §8) | (1·vt) 302, (2·vt) 322, (3·vt) 245 | **869** | **889** | **972** | — | longer by 309 (+55 % weak; +47 % R wr.) |

- **ES3 is longer than its parent ER2 by 11 tokens, all in line (2):** the ball projection clip_{ρ_M}(·) that bounds M (CCER1 ER2-m3; +8 with its brackets), and the field's majority rule for an active bin written as it is (CCER1 ER2-m2; the inner reading becomes a thresholded 𝟙[·] instead of a mean probability; +3). Line (1) and line (3) are ER2's, byte for byte. Every other repair (the stale-step wording, the step bound, the gap sub-step, the block keep flag, the leak rule, the alive condition, the labels) is a where-list item, a schedule fact, a harness item or a label.
- **J-vp-tc** (869 weak) sits between CCER3's estimate (≈ 780) and CCER1's (≈ 860). It is shorter than J-tc-a (935 / 955 / 1,038), the longest setting in the record.

---

## The three equations

$$
\textbf{(1) projection}\qquad \pi_t=\operatorname{softmax}\big(U_\pi h_t+U_r^{\top}M_{t-1}^{\top}k_t\big),\quad h_t=a_t\odot h_{t-1}+(1-g_t)(1-a_t)\odot W_h\big[\xi^{\circ}_t;\ \xi^{\bullet}_t;\ \xi^{\circ}_t\odot\xi^{\bullet}_t\big],\quad a_t=e^{-\Delta t_t\,\mathrm{softplus}(W_a[\xi^{\circ}_t;\,\xi^{\bullet}_t]+b_a)},\quad k_t=\mathrm{nrm}(W_k h_t),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big)
$$

$$
\textbf{(2) memory}\qquad M_t=\operatorname{clip}_{\rho_M}\Big(\bar M_0+a^M_t\,(M_{t-1}-\bar M_0)+m_s\,k_s\big(U_r(\hat y_s-\pi_s)\big)^{\top}\Big),\quad s=t-H-1,\quad \hat y_s=\mathrm{onehot}\Big(\big[\mathbb 1\big[\tfrac{1}{|\beta_j|}\textstyle\sum_{i\in\beta_j}\mathbb 1[w_v^{\top}x^r_{s+i}+b_v>0]>\tfrac12\big]\big]_{r,j}\Big),\quad m_s=\varsigma_s\,n_s\,\sigma(w_\eta^{\top}h_{s-1}+b_\eta),\quad a^M_t=e^{-\Delta t_t\max(\mathrm{softplus}(w_M^{\top}h_{t-1}),\,r_{\min})}
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h_t;\ U_r\pi_t;\ M_t^{\top}k_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**Under `strong` and `complete`**, both seats' code inputs are read through her body map (EQ6's (1s), unchanged):

$$
\textbf{(1s)}\qquad x^{r}_t=\big[R(y^{r}_t,m^{r}_t);\ m^{r}_t\big],\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\quad \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big)
$$

(R's π_k are its component weights, not the projection π_t; R's notation is kept as filed.)

**Reported arm `vap.write_at = fresh`** (§1.2; never chosen by loss). Line (2·f) replaces (2); (1) and (3) unchanged. The write's residual is recomputed at the current memory:

$$
\textbf{(2·f) memory}\qquad M_t=\operatorname{clip}_{\rho_M}\Big(\bar M_0+a^M_t\,(M_{t-1}-\bar M_0)+m_s\,k_s\big(U_r(\hat y_s-\tilde\pi_s)\big)^{\top}\Big),\quad \tilde\pi_s=\operatorname{softmax}\big(U_\pi h_s+U_r^{\top}M_{t-1}^{\top}k_s\big),\quad s=t-H-1,\quad \hat y_s=\mathrm{onehot}\Big(\big[\mathbb 1\big[\tfrac{1}{|\beta_j|}\textstyle\sum_{i\in\beta_j}\mathbb 1[w_v^{\top}x^r_{s+i}+b_v>0]>\tfrac12\big]\big]_{r,j}\Big),\quad m_s=\varsigma_s\,n_s\,\sigma(w_\eta^{\top}h_{s-1}+b_\eta),\quad a^M_t=e^{-\Delta t_t\max(\mathrm{softplus}(w_M^{\top}h_{t-1}),\,r_{\min})}
$$

**Order at each frame t** (ER2's, with the gap sub-step first):
0. **Gap sub-step** (only on a frame with `inp.gap = 1`, under v10.3-6's fold and CCER2 O-1's host branch on `sch.any_gap`): lines (1) and (2) are applied once with g = 1, ξ = 0, Δt = κ_u(Δ) and no write (every pending window spans the gap, so every m_s · ok = 0); the code window is cleared; the ring's pending moments are invalidated. Then the frame's own step runs on the real frame with g = 0 and Δt = 0.1 s. Nothing of the real frame is dropped.
1. Line (2) writes moment s = t − 21, whose two-second future (frames s + 1 … s + 20) has just closed.
2. Line (1) forms the projection at t from M_{t−1}.
3. Line (3) reads from M_t.

### Where-list (ER2's holds; changes marked ▲)

**Line (1): the projection.** As ER2: seats r ∈ {∘ her, • him}; x^r_t the 49-d reading under `strong` / `complete`, the 68 raw features under `weak`, with validity; E EQ6's causal convolution over 8 frames (in → 128, GELU, 128 → 32, one weight set per input type, shared by both seats, learned seat offset 2 × 32); ξ^r_t = 0 for an absent seat; h ∈ ℝ¹²⁸ an input-gated diagonal linear recurrence (a reads inputs only, so it scans); the product term ξ°⊙ξ• the only cross-person interaction before the head; π_t ∈ Δ²⁵⁵ over the 2⁸ joint patterns of four bins per person over the next 2 s, β₁ = {1, 2}, β₂ = {3 … 6}, β₃ = {7 … 12}, β₄ = {13 … 20} frames ahead (0.2, 0.4, 0.6 and 0.8 s; §3 confirms them); H = 20; U_π ∈ ℝ^{256×128}; k_t = nrm(W_k h_t), unit L2; M ∈ ℝ^{d_k×d_c}, d_k = 32, d_c = 50; logits and softmax in fp32.
- ▲ **U_r is the normalised class embedding** (CCER2 ER2-T1; parameter-only): U_r = Ũ_r / max(1, ‖Ũ_r‖₂), with Ũ_r ∈ ℝ^{50×256} the learned matrix and ‖·‖₂ its spectral norm, computed once per optimiser step by 8 power iterations with the vector carried between steps (as spectral normalisation does), then frozen in the forward of that step. The same U_r is used in the write and the read (tied), so the write is still exactly a gradient step (§1.2). With ‖k‖ = 1 and ‖U_r‖₂ ≤ 1, the tilt's logits move by at most ‖M_{t−1}‖_F per frame.

**Line (2): the memory.**
- ▲ **The realised pattern ŷ_s, by the field's majority rule** (CCER1 ER2-m2): her per-frame reading of person r is 𝟙[w_vᵀx^r + b_v > 0] (equivalently σ(·) > ½); a bin is active when more than half its frames read active, ties inactive (a 2-frame bin needs both frames). This is the rule the stereo VAP successors state ("more voiced frames than unvoiced", arXiv 2403.06487). ER2's display took the mean of probabilities, which is not that rule; the training target y_s (from binary `speech` labels) is the same majority rule exactly. ŷ_s carries no gradient. w_v is one linear reader shared by both seats, on the code input, so under `strong` his part is R-clean; it learns only from L_read.
- **The write weight** m_s = ς_s n_s σ(w_ηᵀh_{s−1} + b_η): ς_s the singular-evening factor (an operator row, v10's), n_s moment s's own keep flag (v10's `keep_flag`, served in block form, §6.2), the learned rate on h_{s−1}. Every factor is fixed before moment s's window opens (G1, H1). m_s · ok_s = 0 if any frame in s … t − 1 is present-masked or gap-folded (a schedule fact): no outcome is paired across an absence. So 0 ≤ m_s ≤ 1.
- ▲ **clip_{ρ_M}** is the projection onto the Frobenius ball of radius ρ_M (`clip_ρ(X) = X · min(1, ρ/‖X‖_F)`), the norm-clip primitive (as gradient-norm clipping). ρ_M = 8 is an engineering constant, pre-registered, never chosen by loss: it bounds the dyad tilt's logits, ‖U_rᵀMᵀk‖₂ ≤ ‖M‖_F ≤ 8 nats, for every parameter value and every life length (CCER1 ER2-m3, option (a)). `vap.clip_share` (the share of writes the projection shortens) is logged, read by nothing.
- ▲ **M₀ is parametrised inside the half ball**, M₀ = (ρ_M/2) · M̃₀ / max(1, ‖M̃₀‖_F) (parameter-only). Then both relaxation targets M̄₀ ∈ {M₀ (pull on), 0 (pull off)} lie inside the ball, the decay is a convex combination of points in the ball, and a drain to M₀ never needs the clip. Every (pull, floor) cell stays definable.
- **The relaxation target, birth, drain, rate:** as ER2. A life is born at M₀ at either pull; a drain returns M to M₀ whatever the pull; M = 0 means "no dyad tilt", the population head's timing (label: not "holding nothing"). r_min is the permanence-floor row's clamp. The decay runs in the increment form M̄₀ + expm1(·)(M − M̄₀) + (M − M̄₀); M in fp32.
- **Ring:** 21 pending moments × (k_s 32, U_rπ_s 50, m_s 1, the two readings 2) = 85 numbers per moment (1,785), frozen nowhere (folded gaps advance the ring like any frame), invalidated by the gap sub-step, cleared at a life's birth. Under `vap.write_at = fresh` the ring holds (h_s 128, m_s 1, readings 2) = 131 per moment (2,751), and k_s, U_πh_s are recomputed from h_s.

**Line (3): the read.** As ER2: D_θ, VIB, Π, κ_t, φ(τ) the harness's (v10); Π's input [h 128; U_rπ_t 50; M_tᵀk_t 50; seat 2] = 230; read under `p3.kappa_inverse` with `strong`.

---

## In words

- **Her state holds, at every moment, a calibrated projection of who of the two will be vocalising in each of four bins over the next two seconds**, one distribution over the 256 joint patterns, so overlap and shared silence are each a single outcome. It is computed from a short recurrent summary of both persons' recent behaviour, read through her own body map.
- **Beside it she keeps a small, bounded memory of how this partner's turns have departed from the population's projection.** Each moment is written once its two-second future has closed. What is written is the difference between the pattern she read happened and the pattern she had projected, keyed by where the dyad stood when she projected it. A moment that went as projected writes nothing.
- **The memory tilts every later projection**, by at most a fixed number of nats, and fades at a learned, clocked rate across turns and absences, so a partner's timing is carried across days.
- **What it holds** (gap lengths after her offsets, how much overlap the pair tolerates, whether a pause is followed by the same voice, how her timing comes to follow his) **is learned and never named.** Nothing in the operation names a partner, a situation, an act, a behaviour or a feeling; the loader's turn fields are read by nothing.

---

## 1. The serious objection first (CCER1 ER2-S1, with ER2-m1)

### 1.1 The leak rule without a shared clock: anchor at each span's measured peak, and test phase-locking, not position

**The objection.** ER2's L1 placed a leak at |lag| ≤ 50 ms on the two persons' native streams. The record says the A/B clock offset was never measured (training/data/qc.py, verified by ER5 v10.3-5: cross-correlation r < 0.4 with lags at the window edges, field dropped; δ's fallback 3 frames). On two unsynchronised clocks a leak sits at the offset, wherever it is, so a leak at a 200-ms offset would fail L1 and be kept. The "no human response is that fast" argument applies to the true acoustic lag, not to the measured one.

**What survives.** Two of ER2's three separations need no clock: the region (his-only spans, her label off; accommodation is measured on her own IPUs where he is silent) and the modulation band (a leak copies his syllabic envelope at 2–8 Hz; accommodation moves IPU-level means below 0.5 Hz). CCER1 confirms both. Only the lag position needs replacing.

**A correction to the proposed repair (private shape check, not evidence).** CCER1's repair tests the peak's half-width (≤ 30 ms). For a series band-passed to 2–8 Hz the cross-correlation of an exact copy has the shape of the band's own autocorrelation, ≈ cos(2π·5 Hz·ℓ)·sinc(6 Hz·ℓ), whose central lobe has a half-width at half maximum near 1/30 s ≈ 33 ms by the cosine alone; on a 100-Hz grid with white noise band-passed this way I get 40 ms (chk.py). So an exact copy would fail "≤ 30 ms". And timing jitter of the copy barely widens that lobe: with Gaussian jitter of SD 10, 20 or 30 ms the half-width stays at 40 ms, while the peak height falls to 0.95, 0.81 and 0.63 (the factor e^{−2π²f²σ²} at 5 Hz). **Width is set by the band, not by the timing.** What jitter destroys is phase-locking, and it destroys it more at the top of the band than at the bottom. The rule below tests that, and the stability of the peak's position, which is the clock-free signature of a fixed acoustic path.

**V2″, the peak-anchored rule** (pre-registered; phase 0a, CPU, dev split, per vendor; every threshold engineering, never chosen by loss). Spans as ER2: his-only, at least 1 s, her `speech` label off throughout and within ±0.5 s, both faces present, Q′-admitted. Per voice column c, both persons' native 100-Hz series band-passed to 2–8 Hz.

| Step | Statistic | Why it is clock-free |
|---|---|---|
| **P1, the peak, per span j** | ℓ*_j = argmax_ℓ \|r_j(ℓ)\| over ℓ ∈ [−500, 500] ms at 10-ms steps; height ρ_j = \|r_j(ℓ*_j)\| | the position is read, never assumed |
| **P2, the interaction's path** | a robust line ℓ*_j ≈ o_I + d_I · t_j over the spans of interaction I (Theil–Sen; d_I allows a slow drift between two recorders' clocks); residual spread s_I = 1.4826 · MAD of the residuals | a recording offset is one number per interaction (or a slow linear drift); a human response's latency varies from one exchange to the next by tens to hundreds of ms (research/levinson-torreira-2015-turn-taking-timing.md: responses spread over 0–300 ms and beyond) |
| **P3, phase-locking across the band** | after removing the fitted delay, the coherence magnitude between the two series in 6–8 Hz over that in 2–4 Hz, κ_I = \|C̄(6–8)\| / \|C̄(2–4)\|, and the phase's departure from linear at slope 2π·ℓ̂_I (research/nolte-2008-phase-slope-index.md: a pure delay is a linear phase 2πfτ) | a fixed-path copy is coherent across the whole band with linear phase; timing jitter of SD σ multiplies coherence by e^{−2π²f²σ²}, so at σ = 30 ms the 7-Hz to 3-Hz ratio falls to ≈ 0.49 and at 20 ms to ≈ 0.73 (arithmetic) |

**L1″ fires on column c, vendor v** iff, by the bootstrap over interactions against the placebo:
- (a) **height:** the median of ρ_j exceeds the placebo's (the placebo is his series from a different his-only span of the same vendor, put through **the same argmax search**, so the maximum's selection bias is matched);
- (b) **stability:** the share of interactions with s_I ≤ 20 ms exceeds the placebo's share (in the placebo, spans of different interactions share no path, so s_I is wide);
- (c) **phase-locking:** the median κ_I ≥ 0.8 with linear phase (residual phase SD ≤ 0.3 rad), above the placebo's.

**L2″ (pitch identity; f0 only):** evaluated only in interactions where (b) and (c) hold, at the interaction's fitted lag ℓ̂_I(t) = o_I + d_I t, and nowhere else: the share of his-only hops where her channel is voiced and |f0°(t) − f0•(t − ℓ̂_I(t))| ≤ 0.5 semitone exceeds the placebo's. This answers CCER3's objection (an unlabelled sound of hers that matches his pitch at 200–500 ms is accommodation, and must not fire L2) without assuming a shared clock: L2 is read only at the one lag the interaction's fixed path shows, and not at all where no such path is found. Where ℓ̂_I lies within ±50 ms, this is exactly CCER3's pin; outside it, CCER3's pin would have assumed the clocks agree.

**L3″ (gate step):** her column's mean step within ±50 ms of **his onsets shifted by ℓ̂_I(t)**, in her-silent spans, against placebo onsets shifted the same way; evaluated only where (b) holds. A suppression gate in her recording chain is triggered by his sound arriving at her microphone, i.e. on her clock at his onset plus the path offset.

**Removal:** column c on vendor v (validity 0, both seats, every frame; EQ4's V2) iff L1″, L2″ (f0) or L3″ fires. The level shift d̂ stays a printed diagnostic. **Fallback** where the native arrays are absent: ER6's 100-ms lag signature with its placebo, anchored the same way (ô replaced by o_I from P2 on the 100-ms series), as CCER1 ER6-m3 asks.

**By-products, read by nothing in this family:** o_I and d_I per interaction, the first measurement of the A/B offset the record has. They are offered to ES1's `qc.dead_time` as an M1-type check that **can only lengthen δ** (v10.3-5's rule), and printed beside B.12. They change no line and no row of this family.

**What this answers, and what it does not.**
- **Answered:** a column is removed only for a co-modulation that is (i) in his-only spans with her label off, (ii) in the syllabic band, (iii) at a lag that stays fixed (or drifts linearly) across all of an interaction's spans, and (iv) phase-locked across the band. A person's response is not at a fixed lag across exchanges, and is not phase-locked to his syllables at 6–8 Hz; a recording path is both. The test reads positions; it assumes none.
- **Not answered:** a leak through a path that itself varies within an interaction (an automatic gain or echo canceller adapting over seconds) may fail (b) and be kept; s_I and κ_I are printed per vendor so this is visible. A person who shadows his speech closely in his-only spans (her label off) is not expected; CCER3's label stays: the her-label-off condition is what excludes synchronous speech, and the share of her-unlabelled-voiced frames in the spans is printed. Overlap frames remain ambiguous (§2, CCER1 ER2-m4).
- **Placement:** V2″ is offered to the one shared stage. **Which rule removes and which is printed is ES1's engineering choice for v10.4, made once for every set, never per family, never by loss** (CCER2 O-5, CCER3 §3.2, CCER1 ER5-m5). This family reads the stage unchanged whichever is taken.
- **D171:** respected as in ER2 (CCER3 ruling 1): an input column is removed on a non-human signature; no output is bounded; the accommodation measures A1–A4 are printed before and after, read by nothing.

### 1.2 The write: one delayed step of the self-labelled cross-entropy, meta-trained by L_VAP (wording corrected; an exact fresh-step arm offered)

**The objection (CCER1 ER2-m1).** ER2 called line (2)'s write "exactly one gradient step of VAP's loss". It is a gradient taken at M_{s−1} (where π_s was formed), applied to M_{t−1} 21 frames and up to 20 writes later, after decay, against her thresholded reading ŷ_s, not the recorded label of L_VAP.

**The corrected statement (the identity, checked privately on random states with the normalised U_r: largest error 1.1·10⁻⁹; not evidence).** With logits ℓ(M) = U_πh_s + U_rᵀMᵀk_s and the cross-entropy against her own reading, CE_s(M) = −log softmax(ℓ(M))_{ŷ_s}, one has ∇_M CE_s = −k_s (U_r(ŷ_s − softmax(ℓ(M))))ᵀ. So:
- **main (`formed`):** line (2)'s write is **−m_s ∇_M CE_s evaluated at M_{s−1}, where the projection was made, applied H + 1 frames later to the decayed memory, then projected onto the ball.** It is delayed SGD with staleness H + 1 on the self-labelled loss.
- **arm (`fresh`, line (2·f)):** the residual is recomputed at M_{t−1}, so the write is **−m_s ∇_M CE_s at the current memory** (before this frame's decay; the decay and the step commute to first order in Δt · rate ≤ 0.1 · rate per frame). Nothing is stale; the label is still hers, and still delayed exactly to the horizon, because that is when it exists.
- **What L_VAP does.** L_VAP (the recorded labels) is the outer loss: it trains m's weights, U_r, W_k, w_M, M₀, E and W_h through every later projection the write tilts, by backpropagation through the carried writes. **The inner step is a self-labelled surrogate whose step, directions, keys and lifetime are learned by the outer task loss** — the inner/outer split of test-time training layers (research/sun-2024-test-time-training-layers.md), with her reading as the inner label for Principle 3. That is the honest form of ER2's §1.3, and it is "learned, not derived": nothing about which moments to write, or how much, is set by hand.
- **Staleness, bounded and printed.** The softmax is ½-Lipschitz in ℓ₂, ‖k‖ = 1 and ‖U_r‖₂ ≤ 1, so ‖U_r(π̃_s − π_s)‖ ≤ ½ ‖M_{t−1} − M_{s−1}‖_F: the stale residual differs from the fresh one by at most half of how far the memory moved during the window. `vap.stale_gap` (validation only, read by nothing) logs ‖U_r(π̃_s − π_s)‖ / ‖U_r(ŷ_s − π̃_s)‖ per write, from one extra recomputation of the logits on logged steps.
- **The step is stable for every parameter value** (CCER2 ER2-T1). CE_s is convex in M (logits affine in M; cross-entropy convex in logits) and its gradient is L-Lipschitz with L ≤ ½‖k‖²‖U_r‖₂² ≤ ½ (the cross-entropy Hessian in the logits, diag(π) − ππᵀ, has spectral norm ≤ ½). With 0 ≤ m_s ≤ 1 ≤ 1/L and the ball convex and containing the current M, **the projected fresh step never raises CE_s** (projected gradient descent with step ≤ 1/L). On random states the largest change was −7·10⁻⁶ (an increase never occurred; chk.py, not evidence). For the formed step the same holds at the formation point M_{s−1}. Test `vap.write_stable` (phase 0b): on synthetic states with the decay off, CE_s after a fresh write ≤ CE_s before, to fp32 tolerance; for the formed write, at M_{s−1}.
- **Which form runs:** `formed` is the main (it is ER2's state size, so every equal-state cell holds as filed); `fresh` is one reported gate cell (+0.6 data-centre GPU-h), never adopted by loss. Prediction (written before anything is built): fresh lowers L_VAP on later interactions only where `vap.stale_gap` is large; where it is small (slow memory, small m) the two are equal within seed spread.

---

## 2. Every ER critic objection against ER2, answered with a repair

| # | Objection (critic) | Repair | Where it sits | Tokens |
|---|---|---|---|---|
| 1 | **S1:** the 50-ms leak test assumes an unmeasured shared clock (CCER1, serious) | V2″: peak per span, a fixed (or linearly drifting) path per interaction, phase-locking across the band, placebo through the same argmax; L2″ and L3″ at the interaction's fitted lag only; CCER1's half-width test corrected (width is the band's) | §1.1; offered to ES1's one stage | 0 |
| 2 | **m1:** "exactly one gradient step of VAP's loss" is a stale step of a self-labelled loss (CCER1) | the corrected statement; L_VAP as the outer loss; staleness bounded by ½‖ΔM‖ and logged; arm `fresh` (2·f) with exact current-memory steps | §1.2; line (2·f) | 0 main; +30 arm |
| 3 | **m2:** three VAP citation fixes (CCER1) | checked against the primary sources; four corrections (threshold, mixed-mono input, cross-attention is the successors', BC-pred and S/L are named events); the display now uses the majority rule | §3; line (2) | +3 |
| 4 | **m3:** M has no bound (CCER1) | ball projection clip_{ρ_M}, ρ_M = 8 engineering; M₀ parametrised inside the half ball; tilt logits ≤ 8 nats for every life length | line (2); where-list | +8 |
| 5 | **m4:** overlap frames, and her released label firing on a leak, which moves leak frames into "both" (CCER1) | the share of "both" frames per vendor, before and after V1, printed beside B.12; her live-VAD on-rate in his-only against none spans (ER2's crosstalk diagnostic) beside it | §1.1; §9 item 4 (B.12 field `both_share`) | 0 |
| 6 | **T1:** the write's step unbounded through U_r (CCER2) | U_r spectrally normalised (parameter-only); the projected step is non-increasing in CE_s for every parameter value; `vap.write_stable` | where-list; §1.2 | 0 |
| 7 | **T2:** the gap step drops the first real frame after a gap under folding (CCER2 O-1) | the gap sub-step under the host branch on `sch.any_gap`, then the frame step; `slot.conform.gap_fold` against the two-step sequence | order step 0; §6.1 | 0 |
| 8 | **T3:** V2 can remove `vad_live` on a vendor (CCER2) | "`vad_live` removed" (and `energy_db` removed) printed per vendor beside every L_VAP result; L_VAP per vendor, never pooled across a removal; the target `speech` is untouched (labels are not features) | §4; B.12 | 0 |
| 9 | the block keep flag (CCER2 §1.4 item 6) | `W.keep.flags_block(aux_block, trk)` with the tracker scanned over the block; `slot.conform.keep_flag_family` covers it | §6.2; §9 item 2 | 0 |
| 10 | the alive condition on her reading (CCER2 §4) | pre-registered: L_read's balanced accuracy per seat and vendor on dev ≥ 0.75; below it, that vendor's writes are labelled "written from a weak reading" and the no-memory corner is the reported result there | §4 | 0 |
| 11 | transcripts empty on 0–14 % of files; live VAD agrees with Silero 0.79–0.91 (CCER2) | L_VAP reported stratified by `has_words`; L_read's balanced accuracy per vendor printed as the input-label disagreement floor | §4 | 0 |
| 12 | the block scan priced on a chunk-batched footing (CCER2) | both footings printed (§7) | §7 | 0 |
| 13 | **L2's lag** (CCER3) | L2″ read only at the interaction's fixed-path lag, and not where no such path is found; equal to CCER3's pin when the path lies within ±50 ms | §1.1 | 0 |
| 14 | whole-column removal also removes her own column as a target (CCER3) | label beside B.12: "on a vendor where a voice column is removed, her own column is no longer a target of L_harness there; mirroring in that column is not learnable from that vendor's data; a data limit, not an output bound" | §5; B.12 | 0 |
| 15 | the share of her-unlabelled-voiced frames in the spans (CCER3) | printed per vendor beside B.12 | §1.1 | 0 |
| 16 | evaluation events defined by timing only (CCER3) | label beside every evaluation: "events defined by timing only; never a mechanism, an input or a selection criterion" | §5.2 of ER2 (kept), §10 | 0 |
| 17 | `own.time` "moves" and `drain_scope = his part` raise on drawn rows (CCER3) | [P-ES3] prints "moves: not representable on this slot (only fades); not drawn here" and "his part: n.r. (the tilt is joint); not drawn here"; with CCER3's harness sentence (a cell a slot declares n.r. is not drawn and is printed so) | §10; §9 item 8 | 0 |
| 18 | [P-ER2]'s Principle-3 note in B.10 was wrong (CCER3 §3.5 item 1) | corrected wording: "[P-ES3]'s inputs include `vad_live` and `energy_db`; a removed column also leaves L_harness's voice target on that vendor; its L_VAP target (`speech`) is not a voice column" | §10; §9 item 5 | 0 |
| 19 | one V2 rule fixed before R's pre-fit (CCER2 O-5; CCER1 ER5-m5) | V2″ offered; the choice is ES1's, once, for every set | §1.1; §9 item 4 | 0 |
| 20 | J-vp-tc only if the equal-state cell shows the two add (CCER1, CCER3) | written and counted (§8); admitted to a set only with its three-cell V-J block and V-T booked; a main run only under a pre-registered complementarity rule | §8 | (join) |
| 21 | registries: VP1–VP6 routes; H, bins, λ_r engineering (CCER2 item 10) | routes mapped to ER5's reserved prefix (VP-n ↔ O9-n); engineering list extended with ρ_M, the U_r normalisation, the 0.75 bar and V2″'s thresholds | §9 item 6 | 0 |

No objection is left without a repair. None adds a line.

---

## 3. The VAP citations, checked against the primary sources

| Claim in ER2 | Primary source (read this round) | Verdict and correction |
|---|---|---|
| a 2-s window, four bins per speaker of 0.2, 0.4, 0.6, 0.8 s, 8 bits, 256 joint states | Ekstedt and Skantze, "Voice Activity Projection: Self-supervised Learning of Turn-taking Events", arXiv 2205.09812 (submitted to Interspeech 2022): "we define a VAP window of 2 seconds", "bin durations of 200, 400, 600 and 800ms", "4 for each speaker, resulting in 8 total bits, or 256 different possible states" | **confirmed**; on the 100-ms grid 2/4/6/8 frames, exact. The successors at 50 Hz use 0–200, 200–600, 600–1200, 1200–2000 ms (arXiv 2403.06487), the same bins |
| "a bin is active when its mean reading exceeds ½, VAP's rule" | 2205.09812: "a VA threshold is used to determine whether the bins are considered active or not"; no value given. 2403.06487: a bin is voiced if it has "more voiced frames than unvoiced" | **corrected:** the majority rule is the successors', stated in 2024; the 2022 paper leaves the threshold unstated. ER2's mean of probabilities was not the majority rule; line (2) now applies it to her thresholded per-frame reading (ties inactive) |
| the product term "stands in for VAP's cross-attention between channels" | 2205.09812: the input is "the combined speech waveforms of the two speakers", "mixed to a single channel", encoded by a pre-trained CPC at 100 Hz, with voice-activity and VA-history features added; the predictor is "a causal, decoder only, transformer"; no cross-attention. Inoue, Jiang, Ekstedt, Kawahara, Skantze, arXiv 2401.04868 (IWSDS 2024): stereo audio, self-attention then cross-attention, real time on CPU. Same authors, arXiv 2403.06487 (LREC-COLING 2024): per-channel one-layer self-attention, three-layer cross-attention, 50 Hz, at most 20 s of input | **corrected:** the product term stands in for the stereo successors' cross-attention (2024); VAP 2022 reads the mixed mono waveform |
| the per-channel current-VAD objective "of the public implementation" | 2403.06487: L = L_vap + L_vad, with L_vad a binary cross-entropy over the two speakers' voice activity | **re-sourced:** cited to the 2024 paper, not to an implementation read from memory. L_read is its counterpart (here on her reading, training only w_v) |
| the 256-way cross-entropy; an independent-bin alternative | 2205.09812: "The discrete model is optimized through the cross-entropy loss, while the others use the binary-cross-entropy loss" | **confirmed**; the reported arm `head = independent` is the paper's BCE comparison |
| zero-shot events | 2205.09812: four tasks, SHIFT vs HOLD, SHIFT prediction, backchannel prediction, SHORT vs LONG | **noted:** this family evaluates only the two defined by timing (next speaker after a mutual silence; floor change within 0.5 s). Backchannel prediction and SHORT vs LONG rest on named categories and are left out (CCER1 ER2-m2 (iii)) |
| prosody probes (SIGDIAL 2022) | Ekstedt and Skantze, "How Much Does Prosody Help Turn-taking? Investigations using Voice Activity Projection Models", arXiv 2209.05161 (SIGDIAL 2022, best paper) | **confirmed** (title and venue; the input format was not checked) |
| Skantze 2017 (SIGDIAL); dGSLM (Nguyen et al. 2023); Moshi (Défossez et al. 2024) | not checked this round | **from memory**, labelled so; none supports a mechanism claim here |

---

## 4. Training data and objective (ER2's holds; changes marked ▲)

**Data.** The Seamless Interaction `official_split = train`, both people per 100-ms window, through the harness's session cache and stream iterator over training/data/loader.py's features, after the one offline input stage. Inputs: the harness's code inputs (the voice group carries `vad_live`, the live energy VAD share, and `energy_db`; data spec M5). Targets of L_VAP and L_read: `speech` per person (released VAD ∪ timed words, D154; timing numbers only). Never read: the `turns` fields (`vap.no_turn_fields`); the native 100-Hz arrays except in phase 0a's V2″ and A1–A4; Mimi codes. Lives: 4–40 interactions chained by the harness with gaps by its synthetic law, folded into the first frame after each gap (label: "shape in Δt set by construction; only the carry is scored"). Each seat is "her" in turn (label: on Seamless her voice activity is a recorded person's). Selection on `eval_disjoint` dev; tests on `eval_disjoint` test and `v3_split` test.

**Objective.** L = L_harness + λ_V L_VAP + λ_r L_read + β L_VIB, as ER2: L_VAP = −log π_s(y_s), the field's 256-way cross-entropy on the recorded labels' joint class (majority rule), masked where either seat is absent or a gap lies in the window, projections of a chunk's last 20 frames carried and scored in the next; L_read the per-seat binary cross-entropy of her reading against `speech` (training only w_v, b_v; λ_r = 0.1 engineering); λ_V ∈ {0.3, 1, 3} a Rule-A arm on held-out L_pred. **What learns:** E, W_h, W_a, W_k, U_π, Ũ_r, w_η, w_M, M̃₀, w_v, Π, VIB, D_θ. R never learns (`vap.R_isolated`). ρ_M, H, the bins and λ_r are engineering or the field's grid; r_min and ς are operator rows.

▲ **Reporting rules** (CCER2 §4; none changes the loss):
- **Alive condition on her reading** (pre-registered, before any run): per seat and vendor, L_read's balanced accuracy on dev ≥ 0.75. Below it, that vendor's memory results are labelled "written from a weak reading" and **the no-memory corner is the reported result on that vendor**. The bar sits below the live-VAD/Silero agreement floor (0.79–0.91 per file), so it fails only where R's frozen body map has lost a one-bit voice activity, which is what it exists to detect.
- **`vad_live` and `energy_db` removals:** printed per vendor beside every L_VAP and L_read result; L_VAP reported per vendor, never pooled across a removal. On a vendor where both are removed, her reading reads only what R keeps from the remaining channels; the alive condition then decides.
- **`has_words`:** L_VAP reported stratified by whether the file's transcript is non-empty (empty on 0–14 % of files by vendor; there `speech` is the released VAD alone).

**Why this objective gives her state what the Principles ask** (ER2 §2 holds). No term rewards his expressions: L_VAP and L_read are likelihoods of both persons' recorded voice activity, maximised by calibration, never by more or less of his speech; no act of hers is generated, scored or chosen (Principle 6). Timing as state: the cheapest way to lower L_VAP over a life is to carry who is vocalising in h and this dyad's departures in M; M is the only path from a closed two-second outcome to any later projection, and the outer loss is what teaches the inner write what to keep (§1.2). The projection is joint by construction, so its state is a property of the pair (the brief's open problem of two agents as one system). Principles 1 and 2: continuous features in, no label in any input, no emotion variable; the bins are timing, not categories. Principle 10: one objective; the write is its learned inner step.

**What it learns across gaps** (CCER2). On a folded gap frame, h decays by e^{−κ_u(Δ)·softplus(b_a)} (the input-free gate), M relaxes toward M̄₀ at its learned rate read from the last h, no outcome is paired across the absence, the code window and pending ring are cleared, and the real frame is then stepped in full. The two decay rates across gaps are learned only from the harness's synthetic gaps (label carried); with the floor at none and the pull off the tilt returns toward the population head's projection.

---

## 5. Principle 3 and D171 (ER2 §3 holds)

- `strong` live with D19 in EN2's form; `complete` booked beside it, labelled broader; `weak` the third form. Under `strong`, what of him reaches her state: ξ• from E(R(y•, m•)); ŷ_s's his bits from her reader on x•; k, η, the rate and the read from h. His recorded `speech` enters only the losses.
- Pinned door `p3.her_state[vap]`: R's outputs from the fp32 cache; his raw body channels perturbed over a 64-frame window **with a folded gap inside it** (so the sub-step is covered); M, the ring, h, π, k, both (μ, σ²) and the keep flag bit-identical; a power check unpins R and must see M move. `p3.debleed_bound` and `p3.debleed_offline` inherited from the shared stage.
- **D171: nothing bounds mirroring.** No term penalises her projection, her timing or her features for following his; her bins in π are free to come to track his. **The ball radius ρ_M bounds the size of the dyad tilt, not its direction**, the same for her bins and his, and it is not there to prevent copying (label). δ enters no line; bin 1 lies inside δ and is printed beside it (`vap.lag_profile`); the arm `vap.skip_dead` shows its size.
- **Label owed (CCER3):** "on a vendor where a voice column is removed, her own column is no longer a target of L_harness there; mirroring in that column is not learnable from that vendor's data. A data limit, not an output bound." Printed beside B.12.

---

## 6. Run-ready on v10.4

### 6.1 Forward pass (`Family.step`; 29 lines from `def` to `return`, both included)

```python
def vap_step(inp, sch, st, W, cfg):                                        # -> (StepOut(None, mu, var, aux), st); B rows, both seats
    st = tree_where(inp.reset, W.init_state(), st)                         # birth: M <- M0 (inside the half ball) at either pull; h, win, ring <- 0
    M, h, win, ring = st                                                   # M [B,dk,dc] f32; h [B,128]; win [B,2,8,49]; ring [B,21,85]
    M0, Ur = (W.M0() if cfg.pull_on(inp.u) else 0.0), W.Ur()               # Ur = Ur_raw / max(1, ||Ur_raw||_2), frozen per optimiser step
    rate = clamp_min(softplus(W.wM(h)), W.rmin(inp.u))                     # reads h_{t-1}; r_min is the floor row's clamp
    if sch.any_gap:                                                        # host branch (v10.3-6 fold; CCER2 O-1): the gap sub-step, lines (1)-(2), g = 1
        dtg = (cfg.kappa_u(inp.Delta, inp.u) * inp.gap)[:, None]            # own.time: raw / warped / stopped (stopped -> 0: held); 0 on rows without a gap
        M = M0 + exp(-dtg * rate)[..., None] * (M - M0)                    # no write: every pending window spans the gap
        h = exp(-dtg * softplus(W.Wa.bias)) * h                            # a at xi = 0; (1 - g) adds nothing
        win, ring = tree_where(inp.gap, (zeros_like(win), ring.invalidate_pending()), (win, ring))
        rate = clamp_min(softplus(W.wM(h)), W.rmin(inp.u))
    win = cat([win[:, :, 1:], p3.code_input(inp.f, inp.v, inp.rd, inp.u, cfg)[:, :, None]], 2)   # (1s); inputs from the one offline stage
    xi = W.E(win) * inp.pres[..., None]                                    # [B,2,32]; absent seat -> 0
    vlog = W.wv(win[:, :, -1]).squeeze(-1)                                 # [B,2] reading logits; her reading is vlog > 0
    ring = ring.set_flag(lag=1, n=inp.keep_n)                              # moment t-1's own keep flag (block form in run_chunk)
    ks, up_s, m_s, ok = ring.oldest()                                      # moment s = t-21; ok = window present and gap-free
    cls = W.joint_class(ring.v_window().float().bin_mean() > 0.5)          # field's majority rule per bin, ties inactive -> one of 256
    m_t = cfg.sing(h, inp.u) * sigmoid(W.weta(h))                          # moment t's write weight from h_{t-1}; its flag joins at t+1
    M_prev = M
    M = ball_clip(M0 + expm1(-inp.dt * rate)[:, None, None] * (M - M0) + (M - M0) + (m_s * ok)[:, None, None] * ks[:, :, None] * (Ur[:, cls].T - up_s)[:, None, :], W.rho_M)   # line (2)
    a = exp(-inp.dt[:, None] * softplus(W.Wa(xi.flatten(1))))              # dt = 0.1 s on every real frame
    h = a * h + (1 - a) * W.Wh(cat([xi[:, 0], xi[:, 1], xi[:, 0] * xi[:, 1]], -1))
    k = F.normalize(W.Wk(h), dim=-1)
    pi = softmax((W.Upi(h) + einsum('bkc,bk->bc', M_prev, k) @ Ur).float(), -1)     # line (1): population head + dyad tilt, M_{t-1}
    up = pi @ Ur.T                                                         # [B,dc]
    mu, var = W.read(cat([h, up, einsum('bkc,bk->bc', M, k), seat_onehot(inp)], -1), inp.tau, p3.kappa(inp.kappa, inp.u))   # line (3)
    ring = ring.push(k, up, m_t, vlog > 0)
    aux = dict(pi=pi, vread_logit=vlog, rd=inp.rd_index, mu01_her=W.mu01_her(h, up), pres=inp.pres)
    return StepOut(None, mu, var, aux), (M, h, win, ring)
```

Notes: the rate and m_t read h_{t−1} (`vap.rate_reads_prev`); on a gap frame the rate is re-read from the decayed h, as the two-step sequence does (`slot.conform.gap_fold`). `ball_clip(X, ρ) = X·min(1, ρ/‖X‖_F)`, the projection onto the ball around 0, which holds both relaxation targets. `cd_her = None`; `acts_forms = ∅`. Under `fresh` the ring stores h_s and line (2) recomputes U_πh_s, k_s and the tilt at M_prev. `Family.score` is ER2's (`vap_score`), with the target's joint class formed by the same majority rule from the binary `speech` labels.

### 6.2 The chunk step: a block scan of length H + 1 (training only)
- **Dependence** (re-checked by CCER2): the write at t uses π_s, k_s, m_s, n_s with s = t − 21, all from the previous block; ŷ_s needs her readings over s + 1 … t − 1, which depend on inputs only (w_v on x), so they are computed for the whole chunk up front; h is one scan over the chunk because a reads inputs only. Within a block, M is a decay plus known outer products, followed by the ball projection. ▲ **The projection is not affine,** so the block scan is a sequential scan of 21 small steps per block (one fused kernel over [B, 32, 50]), not a parallel prefix; it is cheap (21 × 1,600 numbers per stream) and the projection is non-expansive, so fp32 error does not grow along the block.
- ▲ **Folded gaps inside a chunk:** the host knows every gap frame (`sch`); a block containing one is split at the gap frame (the sub-step, then the rest). With gaps every ≈ 3,000 frames per stream at B = 64, about 2 % of blocks split (CCER2 O-1's arithmetic); `slot.conform.gap_fold` runs on `run_chunk` too.
- ▲ **The block keep flag** (CCER2 §1.4 item 6): moment s's flag needs aux_s, which closes one block before it is needed. `W.keep.flags_block(aux_block, trk)` scans the keep tracker over block b − 1's aux and serves the flags as `inp.keep_n` for block b; `slot.conform.keep_flag_family` checks it against the per-frame flag, bit for bit.
- **`run_chunk`** = for each block: form the block's writes from the ring and the flags; scan M (with the projection); batch π, k and the read over the block. 29 block launches per 600-frame chunk (+≈ 2 % for split blocks) in place of 600 frame launches. `slot.conform.chunk_vs_step` checks it against §6.1's loop to 10⁻⁵ relative at L = 600, with an fp64 loop beside it.

### 6.3 Training recipe (ER2 §6.3 holds)
Run order: phase 0a (shared: R's pre-fit, `qc.dead_time`, the one input stage with whichever V2 rule ES1 fixes, V2″'s statistics printed either way, A1–A4, the readings cache); phase 0b (`vap` group); gate (11 cells at 20 %); freeze 2; main. AdamW at v9's settings, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0; E in bf16; logits, softmax, M, the decoder and the read in fp32; TF32 off for the M scan; B = 64, L = 600, state carried and detached; single-interaction curriculum for the first 15 %; one epoch; the K4 phase in the last 20 %; operator rows drawn as the harness draws them (cells a slot declares n.r. not drawn).

**Phase 0b tests** (code tests on synthetic tensors, not experiments): `vap.write_is_ce_step` (both forms, with the normalised U_r: formed at M_{s−1}, fresh at M_{t−1}); ▲ `vap.write_stable` (§1.2); ▲ `vap.ball` (‖M‖_F ≤ ρ_M after every write, and ‖M₀‖_F ≤ ρ_M/2, at every (pull, floor) cell and after a drain); ▲ `vap.majority_rule` (ŷ and y use the same bin rule, ties inactive); `vap.horizon_exact` (no write pairs a projection with a frame outside its bins; no window spans a folded gap); `vap.block_scan`; ▲ `slot.conform.gap_fold` (folded = sub-step then frame step, both in `step` and `run_chunk`); ▲ `slot.conform.keep_flag_family` (block form); `vap.R_isolated`; `vap.rate_reads_prev`; `vap.no_turn_fields`; `p3.her_state[vap]` (with a folded gap in the window); `p3.debleed_offline`; `slot.conform.*`; `slot.conform.acts_refused`; `mem.reserved`; `perf.card_timing`.

### 6.4 Arms, corners, baselines, decision rules (ER2 §6.4 holds; changes marked ▲)
- Rule-A arms (engineering; gate scale; held-out L_pred; cells per operator-row draw, never pooled; K4 flip check): λ_V ∈ {0.3, 1, 3}; lr.
- Reported only: `vap.skip_dead`; `head = independent`; d_c ∈ {32, 50, 64}; the equal-parameter cell; ▲ `vap.write_at = fresh`.
- Never by loss: H and the bins, λ_r, ▲ ρ_M, ▲ the U_r normalisation, ▲ the 0.75 alive bar, V2″'s thresholds, δ, r_min, ς.
- Corners (each must be beaten or priced): no memory (M ≡ M₀, η ≡ 0; the decisive VAP-head-on-a-recurrence corner); no tilt at birth (M₀ ≡ 0); no product term; undelayed write (diagnostic).
- Baselines: the harness's GRU, Mamba-2 and GDN at ≈ 1 M with the same 256-way head; a VAP-style causal transformer on the same inputs with 20 s of context; EQ6 at equal state (§5 of ER2: V-E2, V-E1, V-T, sizes unchanged, since the ring is the same 85 per moment); EK3 where the set holds it.
- Decision rule (fixed before training; ER2's): J-vp earns a wave slot iff its 2–30-s L_pred is within one seed SD of the best ≈ 1 M baseline, its L_VAP beats the no-memory corner and the VAP-style transformer by more than the seed spread on lives of at least 4 interactions with one partner, and ER2 §5's decisive negative does not hold at V-T. ▲ On any vendor failing the alive condition, the no-memory corner is the reported result there. **No operator row is chosen by loss.**
- Ablation predictions (Principle 5; ER2's five hold). ▲ Added: with the ball removed (ρ_M = ∞, a diagnostic), long synthetic lives at pull off and floor none show ‖M‖_F growing as a random walk; with it, the clip share stays small where the learned decay is not near zero.

---

## 7. Shapes, parameters, cost, memory and price

**Parameters:** ≈ 0.83 M as ER2 (Ũ_r and M̃₀ replace U_r and M₀ one for one). **State per stream:** M 1,600, h 128, ring 1,785, code window 784 ≈ 17 KB fp32 (fresh arm: ring 2,751). **Cost per frame live, B = 1:** ≈ 1.5–2.5 M MAC as ER2 (the projection adds one norm of 1,600 numbers). **Memory** (B = 64, L = 600): peak ≈ 5–8 GiB allocated, ≈ 6–9 GiB reserved, **≥ 12 GiB headroom** on a 24-GB card with a display; the sequential block scan stores 21 × [B, 32, 50] fp32 ≈ 8.6 MB per block for the backward (CCER2's figure).

**GPU-hours on two footings** (arithmetic in /tmp/claude-0/ES3/price.py; not measured; phase 0a's `perf.block_profile` replaces every figure). The gate has 11 cells at 20 % (ER2's ten plus `fresh`); the gap sub-step adds ≈ 2 % to each run.

| Footing | Full run (data-centre) | κ 4090 / 3090 (CCEQ2's one footing) | Lean net of 0b | Lean with EQ6 in the set | Home, net: 4090 / 3090 | At κ 1.3 / 1.6 / 2.0 (days) |
|---|---|---|---|---|---|---|
| **filed** (EQ6's launch-bound loop less 5 %; time shares L 0.4, T 0.4, D 0.2) | 2.96 | 1.16 / 1.68 | **11.03** | **9.67** | 12.8 h (0.53 d) / 18.5 h (0.77 d) | 0.60 / 0.74 / 0.92 |
| **chunk-batched** (the block scan removes most launches; T 0.6, W 0.2, D 0.2, CCER2's shares) | 1.89 (range 1.4–2.96) | 1.52 / 2.18 | **7.60** | **6.24** | 11.5 h (0.48 d) / 16.6 h (0.69 d) | 0.41 / 0.51 / 0.63 |

- The chunk-batched run is 2.9 × 0.6 (the non-launch part) plus the block launches (29/600 of the launch part), ≈ 1.85, plus 2 %. Its dc-hours fall by a third and its κ rises, so **home hours move by ≈ 10 %**: CCER2's "home hours robust to the swap" holds. Phase 0b (0.30) is extra on both footings.
- **Inside the record's sets** (prices only; none ranked; the final set is the operator's; adding J-vp net of 0b with EQ6's cells borrowed): CCEQ3's set + J-vp 196.93 (filed) / 193.50 (chunk) data-centre GPU-h, 10.67 / 13.13 / 16.41 and 10.48 / 12.90 / 16.12 days at κ 1.3 / 1.6 / 2.0; CCEQ2 K2 + J-vp 193.07 / 189.64; CCEQ1 P2 + J-vp 226.97 / 223.54.
- **J-vp-tc's booked block** (§8): three gate cells at 0.2 × 3.53 = 2.12; a main run 3.53 only if its rule holds.

---

## 8. J-vp-tc: the projection on EQ6, written, counted, and booked with its equal-state cell

**Written only with its cell booked.** The join is filed here so that it can be costed and checked. The harness admits it to a set only together with (i) ER2's V-T cell (J-vp against EQ6 at equal total) and (ii) the three-cell **V-J block** below; and it gets a main run only under the pre-registered complementarity rule. Nothing about it is chosen by loss.

**The lines.** EQ6's line (1) carries J-vp's recurrence (renamed v, so as not to clash with EQ6's h = MLP_c(·)) and the projection π^v (superscript v, so as not to clash with EQ6's per-seat π^r_t); EQ6's line (2) becomes the tuple (C, M); EQ6's line (3) reads U_rπ^v_t and M_tᵀk_t beside its own inputs. One encoder E feeds both (EQ6's and J-vp's E are the same receptive field and widths, ER2 §5).

$$
\textbf{(1·vt) change}\qquad \big(\varepsilon^r_t,\ \bar\xi^r_t,\ s^r_t\big)=\Big(\mathrm{pres}^r_t\,\mathbb 1\big[\|u^r_t\|^2\ge1\big],\ \bar\xi^r_{t-1}+\varepsilon^r_t\,(\xi^r_t-\bar\xi^r_{t-1}),\ (1-g_t)(1-\pi^r_t)(1-\varepsilon^r_t)(1-\varnothing^r_t)\,(s^r_{t-1}+\Delta)\Big),\quad u^r_t=\gamma\odot\big(\xi^r_t-\bar\xi^r_{t-1}\big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \varnothing^r_t=o^r\,\mathrm{pres}^r_t\,(1-\varepsilon^r_t)\,\mathbb 1\big[S^r_{t-1}(s^r_{t-1}+\Delta)\le\kappa^{\varnothing}\big],\quad \pi^v_t=\operatorname{softmax}\big(U_\pi v_t+U_r^{\top}M_{t-1}^{\top}k_t\big),\quad v_t=a^v_t\odot v_{t-1}+(1-g_t)(1-a^v_t)\odot W_v\big[\xi^{\circ}_t;\ \xi^{\bullet}_t;\ \xi^{\circ}_t\odot\xi^{\bullet}_t\big],\quad a^v_t=e^{-\Delta t_t\,\mathrm{softplus}(W_a[\xi^{\circ}_t;\,\xi^{\bullet}_t]+b_a)},\quad k_t=\mathrm{nrm}(W_k v_t)
$$

$$
\textbf{(2·vt) contingency}\qquad \big(C_{t,\ell},\ M_t\big)=\Big(\bar C_{0,\ell}+a_{t,\ell}\,(C_{t-1,\ell}-\bar C_{0,\ell})+m_{t-1}\begin{bmatrix}b_{t-1,\ell}\\ \chi_{t-1,\ell}\end{bmatrix}\begin{bmatrix}e_{t-1}\\ x_{t-1}\end{bmatrix}^{\top},\ \operatorname{clip}_{\rho_M}\big(\bar M_0+a^M_t\,(M_{t-1}-\bar M_0)+m^v_s\,k_s\big(U_r(\hat y_s-\pi^v_s)\big)^{\top}\big)\Big),\quad e^{r}_t=\big[\,\varepsilon^r_t\,\mathrm{softmax}(W_p u^r_t);\ \varnothing^r_t\,\big],\quad a_{t}=e^{-\Delta t_t\,\mathrm{softplus}(W_r h_{t-1})},\quad \hat y_s=\mathrm{onehot}\Big(\big[\mathbb 1\big[\tfrac{1}{|\beta_j|}\textstyle\sum_{i\in\beta_j}\mathbb 1[w_v^{\top}x^r_{s+i}+b_v>0]>\tfrac12\big]\big]_{r,j}\Big),\quad m^v_s=\varsigma_s\,n_s\,\sigma(w_\eta^{\top}v_{s-1}+b_\eta),\quad a^M_t=e^{-\Delta t_t\max(\mathrm{softplus}(w_M^{\top}v_{t-1}),\,r_{\min})},\quad s=t-H-1
$$

$$
\textbf{(3·vt) law and read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L^r\big[\bar\xi^r_t+p^r_t(\tau)\,\hat m^r_t\big],\ B^r(\tau)\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h_t;\ \bar\xi_t;\ \log S^r_t(s^r_t);\ \log S^r_t(s^r_t+\tau);\ U_r\pi^v_t;\ M_t^{\top}k_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad p^r_t(\tau)=1-\frac{S^r_t(s^r_t+\tau)}{S^r_t(s^r_t)},\quad S^r_t(s)=e^{-\beta^r_t s}\textstyle\sum_k w^r_{t,k}\,\bar\Phi\Big(\frac{\log s-m^r_{t,k}}{\varsigma^r_{t,k}}\Big),\quad h_t=\mathrm{MLP}_c\Big(\big[\log(C_{t,\ell}+\bar\gamma);\ \Lambda_{t,\ell}^{\top}b_{t+1,\ell}\big]_{\ell}\Big),\quad \Lambda_{t,\ell}=\textstyle\sum_{q}\omega_{\ell,q}\log\big(C^{q}_{t,\ell}+\bar\gamma^{q}\big)
$$

**Count:** 302 + 322 + 245 = **869 weak; 889 strong, R sym.; 972 R wr.** Three assignments by the tuple precedent (CCER1's R-R1: a tuple of state rules in one display line, as EQ6's line (1) and ER3's (2·e)). Against EQ6 main: +309 (+55 %); against J-vp ES3 main: +497; against J-tc-a (1,038 R wr.): shorter by 66. Where-list: EQ6's (with its ▲ items as filed) for C, the traces, the change record, the law and the read; this file's for v, π^v, M, ŷ, m^v, a^M, Ũ_r, M̃₀ and ρ_M. Order: EQ6's (1), then J-vp's projection inside (1·vt); line (2·vt): C's decay and its one-frame-buffered write, and M's write of moment t − 21; EQ6's ring and traces; line (3·vt). The gap: EQ6's and J-vp's sub-steps run together as one sub-step (both are "one absence application"), then the frame step.

**What the join holds that neither line holds alone.** EQ6's waits beyond 2 s, non-voice change types and its timed non-arrival marks, beside J-vp's joint bin patterns (overlap and mutual silence as outcomes) with a partner tilt; the read sees both. **What it does not do:** neither state writes the other; the projection does not read C and the table does not read π^v. It is two carried states in one family, read together. (CCER2's refusal, "ER2's M as a second state beside EQ6's table: four lines", is answered by the tuple: the two writes share line (2·vt), so it stays at three lines; whether a tuple is a fair count is CCES1's to rule, as it ruled for earlier tuples.)

**The V-J block (booked whenever the join is in a set; sizes by private arithmetic):**

| Cell | Carried state per stream (code window left out, as ER2 §5) | Note |
|---|---|---|
| J-vp-tc | EQ6 main 2,100 + M 1,600 + v 128 + ring 1,785 = **5,613** | the join |
| J-vp widened | M 48 × 64 = 3,072 + h 128 + ring 21 × (48 + 64 + 3) = 2,415 → **5,615** (+0.04 %) | the projection alone at the join's size |
| EQ6 widened | the table and traces grown by EQ6 §9's own sizing rule to 5,613 ± 2 % (exact widths are EQ6's rule to apply; ≈ 36 × 36 × 4 for the table) | the contingency table alone at the join's size |

**The complementarity rule** (pre-registered; evaluation only, read by nothing): J-vp-tc earns a main run iff, at V-T (ER2 §5) **and** in the V-J block, (a) J-vp beats EQ6 on L_VAP and both timing events by more than the seed spread, (b) EQ6 beats J-vp on NLL_time of his next change and beyond 2 s by more than the seed spread, and (c) the join is within one seed SD of the better single line on each of those targets. If (a) or (b) fails, one line dominates and the join is printed as "no complementarity at equal state", never trained further. **Price:** the V-J block 2.12 data-centre GPU-h (three gate cells at 0.2 × 3.53; the join's run is EQ6's 3.36 plus the projection's ≈ 3 % plus the gap sub-step's 2 %); a main run 3.53 only under the rule.

**Settings for the join:** the union of EQ6's B.10 column and this file's (§10), cell by cell, never pooled. `omission.stings`: EQ6's drawn row (his timed mark) **and** J-vp's by-construction write coexist; results split by source, never pooled. `seek.forecast` routes: EQ6's O7-1…O7-8 and this file's O9-1…O9-6; `acts_forms = ∅` (EQ6's tc checkpoints forbid every act form; lineage unchanged). `mourn.drains`: C → C̄₀ and M → M₀; `drain_scope = his part` n.r. for M (joint), EQ6's scopes for C.

---

## 9. The interface this file needs from v10.4 (ES1, written in parallel)

| # | Item | What [P-ES3] needs | Test |
|---|---|---|---|
| 1 | **gap sub-step** for per-frame families (CCER2 O-1) | a host branch on `sch.any_gap[t]` in `Family.step` and in `run_chunk` (blocks split at a gap frame); `inp.gap`, `inp.Delta`, `inp.back` as v10.3-6; `cfg.kappa_u` per `own.time` cell | `slot.conform.gap_fold` against the two-step sequence, for `step` and `run_chunk` |
| 2 | **block keep flag** | `W.keep.flags_block(aux_block, trk)`, the tracker scanned over a block, served as `inp.keep_n` | `slot.conform.keep_flag_family` (block form, bit for bit) |
| 3 | `run_chunk` override, `carry_out` | block length H + 1 = 21; carry of the last 20 projections (B × 20 × 256 fp32 ≈ 1.3 MB); the non-affine M scan as a sequential fused kernel | `slot.conform.chunk_vs_step` |
| 4 | **one V2 rule in the shared stage** | ES1 fixes which removes and which is printed, once, before R's pre-fit; V2″ (§1.1) offered with its placebo-through-the-same-argmax; B.12 gains fields `peak_path` (o_I, d_I, s_I per interaction), `phase_lock` (κ_I), `both_share` (before and after V1), `her_unlabelled_voiced_share`, `vad_live_removed`, `rule_source` | `p3.debleed_offline`, `p3.debleed_bound` (inherited) |
| 5 | B.10 column [P-ES3] | §10's rows, with CCER3's corrected Principle-3 wording | `slot.conform.table` |
| 6 | registries | routes VP1–VP6 as O9-1…O9-6 (ER5's reserved prefix for [P-ER2]; aliases in `names.aliases`); engineering list: H, bins, λ_r, ρ_M, the U_r normalisation (8 power iterations), the 0.75 alive bar, V2″'s thresholds (20 ms, 0.8, 0.3 rad, ±500 ms, 2–8 Hz) | `slot.conform.routes`; B.6's never-by-loss list |
| 7 | acts and guard | `acts_forms = ∅`; `cd_her = None`; certificate: none (acts refused at configuration). Her-source leaves declared, non-empty, for CCER1 ER5-m2's derivation: her code input x°, ξ°, and ŷ's her bits; every downstream (h, M, π, ring) is formed with them, so no act reader can pass certificate (a) | `slot.conform.acts_refused`; `guard.act_reader_formed_with` with lineage (no act head on any `vap` checkpoint) |
| 8 | n.r. cells not drawn | CCER3's harness sentence: "a cell a slot declares n.r. or n.s. is not drawn on that slot and is printed as such; never redrawn silently; never pooled across slots" | `slot.conform.nr_not_drawn` |
| 9 | κ and price rows | κ shares on both footings (filed L 0.4 / T 0.4 / D 0.2; chunk-batched T 0.6 / W 0.2 / D 0.2), `perf.block_profile` decides | — |
| 10 | memory row | ≥ 12 GiB headroom (owner's), `mem.reserved` before the 0b group | `mem.reserved` |
| 11 | set validator | J-vp-tc admissible only with V-T and the V-J block booked in the same set (`requires_cells`) | `sets.requires_cells` |
| 12 | `nest.v17_1` | adding [P-ES3] changes no EQ setting bit for bit | `nest.v17_1` |

Count cell for v10.4's hosted table: **[P-ES3] J-vp 372 / 392 / 475; `fresh` 402 / 422 / 505; J-vp-tc 869 / 889 / 972; against EQ6 at equal state.**

---

## 10. The standing checklist and the settings rows (no switch decided; no default labelled chosen)

**G1–G5, H1–H3.** G1 at "off": m_s, the rate and the key read h before moment s's content; π_s is formed before its window; the outcome enters only the written content. G2–G4: keep criteria per `p3_form`, never pooled. **G5 line:** "a moment's write is m_s‖k_s‖‖U_r(ŷ_s − π_s)‖ ≤ √2 at every level, and the memory never exceeds ρ_M. The outcome is a joint binary pattern, so nothing is written more because it was large; a moment is written more only if it departed from her projection (surprise, not size); a moment that went as projected writes nothing; every moment fades at the same learned rate; the ball shortens large and small contents alike." H1: m sees the present only through n and h_{s−1}. H2: the floor's levels span the gap law. H3: the hold of individual moments is not representable.

| Switch or row | Place in J-vp (ES3) | Levels (none chosen, none default) |
|---|---|---|
| **Principle 3** | `p3_form`: `strong` live with D19 in EN2's form; `complete` booked, labelled broader; `weak`. **Wording (CCER3):** "[P-ES3]'s inputs include `vad_live` and `energy_db`; a removed column also leaves L_harness's voice target on that vendor; its L_VAP target (`speech`) is not a voice column" | as the record |
| **K4, its readings, shares** | his writing codes, his VA reading in ŷ_s and his exposure from the write copy (k4mask before R); his targets (L_VAP's his bins, L_read his seat, L_harness) from full features and labels; the word clause only through his speech target, at factor 1; per vendor | shares (0.4, 0.2, 0.4); word clause at 1; (iii)'s two labelled forms |
| K4b; K9/Q36; `send_snippets`; habit exponents | no place | — |
| **the singular evening, `keep_singular`** | ς_s multiplies the write; `off` and `learned` representable; whether `dilute` is separable from `off` is logged (`vap.sing_reach`), unchecked until the gate. `keep_singular`, `keep.decay`, `keep_vs_floor`: not representable | the record's levels |
| the keep criterion | v10's `keep_stat` through n_s (block form); D19 an evaluation | as the record |
| **`omission.stings`** | written by construction (n.s.): his projected voice activity that does not come enters M as a negative residual on the classes that held it; no timed mark, no row. Her own projected-but-absent voice activity is written the same way: hers, outside the switch. Never pooled with O3, O7 or ER3's rows | — (no row) |
| **`own.time`: absence clock** | κ_u(Δ) reaches h's and M's decay in the gap sub-step; `stopped` ⇒ Δt = 0 ⇒ held | {raw; warped; stopped} |
| **`own.time`: absence flow** | only fades; **"moves: not representable on this slot (only fades); not drawn here"** | {moves; only fades} |
| `own.time`: `gap_replay`; `gap_grad` | no place | — |
| `ache.ages` | no place (no deficit exists) | — |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | a drain returns M to M₀ whatever the pull (inside the ball); h and the ring are the present stream's and are not drained (label); **"his part: n.r. (the tilt is joint); not drawn here"**; `partner_maps` drawn only if `iter.partner_changes` > 0 | the record's rows |
| **erasing or overlaying** | erase only: the write corrects toward the closed outcome and fades by decay; overlay not representable. **Label:** "the ball projection bounds the tilt's size and is not an erasing setting; it scales the whole memory, old and new content alike" | — |
| `cause_birth`; `write_depth` | no place | — |
| **`permanence_floor`** | r_min clamps M's rate; the floor sets a rate, and where content fades to is the pull's; the ball is independent of the floor (label: "not a permanence floor and not a cap chosen for any switch") | {none; 1/week; 1/day; 1/hour} |
| **the prior pull on means** | M̄₀ ∈ {M₀; 0}; birth at M₀ at either pull; both targets inside the ball, so every (pull, floor) cell is definable; (pull off, floor > 0) fades toward M = 0, the population head's projection. Label: "not 'holding nothing': the population's timing. 'Pull off' is not 'no prior'" | the joint row's cells |
| **ϑ_N** | no site (no acts, no body variables) | — |
| **`seek.forecast`** | no act path; routes O9-1…O9-6 (VP1–VP6) guarded; the direct effect is not computed | — |
| `attn.feeds`, `bond.any`, `hostile.binds`, `detach`, `letgo.operator` (and `letgo.floor`), L25, L27, `protest.valued`, `disclose.valued`, guests' templates | no place (the record's no-place list; none mapped onto a setting) | — |

**Not switches** (labelled so): δ, V2″'s outcome, o_I and d_I are measurements; H, the bins, λ_r, ρ_M, the U_r normalisation, the 0.75 bar and V2″'s thresholds are engineering or the field's grid; `head`, `vap.skip_dead`, d_c and `vap.write_at` are reported arms.

**`seek.forecast` routes** (each labelled "encodes no act path; broader than `seek.forecast = off`; not the record's direct-effect form; a guard, not a decision"): O9-1 (VP1) π's her bins, a forecast of her own voice activity; O9-2 (VP2) π's his bins after a counterfactual change of her inputs; O9-3 (VP3) the dyad tilt Mᵀk in the read; O9-4 (VP4) `vap.cross_lag_profile` (validation only); O9-5 (VP5) the her → him share of L_VAP gains (a proxy shown to the operator beside `seek.forecast` as context only; never reaches Claude, an act head, a row, a loss or a default); O9-6 (VP6) the phase-0a measures V2″, A1–A4, o_I, d_I, κ_I (read by nothing). **Labels:** "predictive, not causal" beside every her → him quantity; "events defined by timing only; never a mechanism, an input or a selection criterion" beside every evaluation; the projection is the engine's own estimate of turn timing, which S5's measures may also look at, and S5 is judged by the accepted instrument, never by this estimate.

---

## 11. Comparison with existing operations

| Operation | What J-vp does that it cannot | What it does that J-vp cannot |
|---|---|---|
| **Attention** (softmax(QKᵀ/√d)V) | a calibrated joint distribution over both persons' future voice activity as state, with a bounded partner memory written only by closed outcomes, at constant cost per frame and across absences | direct recall of any past moment; content-addressed retrieval over an unbounded context |
| **SSMs (S4, Mamba)** | h is one (an input-gated diagonal SSM); J-vp adds a second-order memory written by a learned inner step at the horizon, and a joint discrete head | long first-order linear memory of content at many scales |
| **Linear attention, fast weights, DeltaNet / GDN** | a delta-type write whose error is a softmax error in a learned class space of joint futures, available only H + 1 frames later, predicted by the whole head (population plus tilt), projected onto a ball | associative storage of arbitrary values; a write every frame from the present token |
| **Test-time training layers** (research/sun-2024-test-time-training-layers.md) | the same inner/outer split, with the inner label her own delayed reading and the outer loss the field's L_VAP; a low-rank tilt on the logits only, persistent across sessions, with a clocked fade and a drain | an expressive inner model (MLP) and a self-supervised inner loss on the present token |
| **Dynamic evaluation** (Krause et al. 2018, from memory) | restricted to a low-rank partner tilt with horizon-exact delayed labels, bounded, faded, and carried across absences | adaptation of all weights |
| **Projected / delayed SGD** (standard) | the step is learned (size, keys, class directions, lifetime) and stable for every parameter value (§1.2) | — (J-vp's write is an instance) |
| **LSTM, GRU** | an exact long-gap sub-step (clocked decay of h and M); partner persistence separated from the fast summary | free nonlinear per-frame content |
| **NTM, DNC** | a fixed-size key-by-class memory with a learned birth point, a ball bound and clocked fading | external addressable memory with allocation |
| **Kalman fast weights** (v10's C rung) | an LMS rung: no certainty carried, so cheaper and with no matrix inverse | certainty-weighted writes |
| **Predictive state representations** (Littman, Sutton and Singh 2002; from memory) | a predictive state over 256 fixed tests, learned end to end, adapted to one partner | linear-operator updates with identifiability results |
| **VAP 2022 and the stereo successors (2024)** | persistence across turns and absences; a test-time partner memory; both channels read through her own body map | raw-audio encoders (CPC); attention over 20 s of context |
| **Full-duplex dialogue models** (dGSLM, Moshi; from memory) | a small state with an explicit timing component, not tied to generating speech | generation of both channels' speech |
| **EQ6 (J-tc)** | joint bin patterns (overlap and mutual silence as outcomes); horizon-exact delayed writes | waits beyond 2 s; any modality's learned changes; timed non-arrival; per-person clocks |

**Special cases** (exact by flags): η ≡ 0 and M₀ ≡ 0 (any ρ_M): a VAP head on an input-gated linear recurrence. ρ_M = ∞, `formed`: ER2's write with the majority rule. d_c = 256, Ũ_r = I (so U_r = I): the tilt is a full key-by-class matrix and the write is the plain cross-entropy gradient on it. `head = independent`: VAP 2022's independent-bin comparison. **J-vp is a special case of J-vp-tc** with EQ6's table and read terms removed; EQ6 is J-vp-tc with the projection removed. Neither EQ6 nor EK3 is a special case of J-vp, nor J-vp of either.

**Original here.** Within the record, the first state holding a joint projection of both persons' voice activity, and the first whose write is a learned, bounded, delayed inner step of the projection loss with the outer task loss teaching it. In the field, as far as the primary sources read here show, no VAP model carries a partner state across sessions.

---

## 12. Ingredients (cited to the X-files, through ER2) and what was left out

ER2 §12's table holds (X3 D1, X2 I32 for predicting both people; X3 D2, X2 I31 for the mismatched-partner contrast; X3 A9, X2 I2 for reading him through her own generator; X3 A8 for one law for both people; X2 I5, X3 D4 for population slow weights plus a per-person fast state; X3 B1 for the write by innovation; X2 I9 for the event-gated retroactive write; X3 B7 for the elapsed-time step; X3 B8 for presence; X3 B5 for learned forgetting hazards; X3 B13 for births at the population point; X3 C3 for hazard read for timing; EQ4 §2–§3, EQ6 §4, CCEQ3 §3.4 for the dead time and the input stage). **Added this round:** the stereo VAP successors' majority rule and L_vad (arXiv 2403.06487) for ŷ and L_read; test-time training's inner/outer split (research/sun-2024-test-time-training-layers.md) for the corrected reading of the write; the linear phase of a pure delay (research/nolte-2008-phase-slope-index.md) for V2″'s phase-locking test; the broad spread of human response latencies (research/levinson-torreira-2015-turn-taking-timing.md) for V2″'s stability test; projected gradient descent and spectral normalisation (standard) for the bound.

**Left out, deliberately:** every named turn-taking category and the loader's `turns`; the 2022 paper's backchannel and SHORT/LONG tasks; raw-audio encoders and Mimi; long-context attention; sub-frame inputs in the state; an L_pair term; any act head, value or reward; body variables; a law for waits beyond the horizon (EQ6's, and in the join); a bound on any output; every named paradigm.

## 13. What could reach Claude

Nothing. No projection, tilt, memory entry, reading, measure, offset, coefficient or score produces text or enters a prompt. **No fixed text for Claude is proposed.**

## 14. Left open (recorded, nothing decided)

- **Which V2 rule removes columns** is ES1's engineering choice for v10.4, once for every set. V2″ is offered; its thresholds are first guesses, pre-registered, never tuned by loss.
- **A leak through a path that adapts within an interaction** may fail V2″'s stability test; printed per vendor, not solved.
- **Overlap frames** stay ambiguous between a leak and her simultaneous voice; their share is printed.
- **The chunk-batched price** rests on a launch-share estimate; `perf.block_profile` replaces it.
- **Whether `fresh` buys anything** over `formed` is one gate cell; `vap.stale_gap` says where to look.
- **Whether `dilute` is separable from `off`** on this write is logged at the gate, unchecked until then.
- **Live input parity** (the Mac's echo-cancelled live energy VAD against the recorded one) is the operator's parity check.
- **J-vp-tc's tuple count** is CCES1's to rule; the join is trained only under §8's rule.
- **EQ6's widened cell's exact widths** are EQ6's sizing rule to apply when the V-J block is booked.
- **Skantze 2017, dGSLM, Moshi** are from memory; the VAP grid, rule, inputs and losses are checked.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
