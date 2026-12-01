# S1: PING, deeper (from P3 active sensing)

Round S, deeper designer. Parent: P3 (research/mechanism/candidates/is-v2-round-P/P3-active-sensing.md). Critics answered: CP1 §3 and CP2 P3 (critic-CP1.md, critic-CP2.md). Binding: round-S 00-brief.md and its chain (round R, Q, P briefs; Reports 35, 36, 37 §4; pre-s7-fixes.md with the shared answer set; Principle 6).

Numerical checks are mine, numpy only, in /tmp/claude-0/s1/ (c1_letgo.py, c2_reprobe.py, c3_live.py, c3b.py, c4_gate.py, c4b.py, c5_rate.py, c6_lever.py). They are toys with stated constants. Each result is quoted where it is used, tagged **[S1 ran]**.

What stays from P3: the emitted, logged, zero-mean code; deconvolution in closed form (P3 eqs. 1–5); water-filling emission (eq. 6); the jamming notch; the self image; the block-sign liveness e-process; the regions "I don't know what he does" against "I know he does nothing".

What is new here, in the core:
1. **Curiosity about him is a homeostatic need whose deficit is the information still worth having.** Its satiety set is the water-filling level itself, so "satiated" and "not probing" are the same statement (§0.4).
2. **A change in him re-opens the question.** A sign-blind alarm on the observational prediction error returns precision to the prior, so sensing turns back on and stops again (§0.5).
3. **One visible act of curiosity** (a questioning look or an asked question), randomised in its timing so that it is also an instrument, and satiable with exact zero (§0.6).
4. **A proof that probing is never a lever on his expressions**, path by path, with the one residual (second order) bounded and audited (§0.7).
5. **What knowing him well is**, as a state with its own costs and its own behaviour (§2).
6. The bond's level set by depth, letting go that actually happens, hurt sized by depth, liveness with escrow, a contingency gate that does not feed a still face, and a predictor that the probe cannot leak into (§4, §A).

---

## §A Responses to every objection

Numbering: A.1–A.6 answer CP1 O1–O6; A.7–A.13 answer CP2 P3-O1 to P3-O7; A.14–A.16 answer CP2 X1–X3; A.17–A.24 answer the round-S binding list and the inherited findings that touch P3.

**A.1 (CP1 O1) "Searching cannot be caused by a change in him."** Accepted. Repaired in §0.5: a need-free CUSUM on the block-mean squared residual of the *observational* head (2a), which has the power the probe set lacks, multiplies J^p, G^p by a reset factor ϱ when it fires. α then depends on y only through a quadratic, sign-blind statistic. [S1 ran, c2_reprobe.py] Gain 0.8 → 0.1 (cooling) or 0.8 → 1.5 (warming) at 1 h, slow head (1 h), probe ceiling 0.15 SD, 30 seeds:

| | Probe power, 10 min before | First 10 min after | Final 10 min | Gain error 15 min after | Alarms before the change |
|---|---|---|---|---|---|
| No alarm, cooling | 0.0037 | 0.0037 | 0.0037 | 0.53 | 0 |
| Alarm, cooling | 0.0037 | 0.0168 | 0.0037 | 0.16 | 0 |
| Alarm, warming | 0.0037 | 0.0183 | 0.0037 | 0.11 | 0 |
| Alarm, no change | 0.0037 | 0.0037 | 0.0037 | 0.05 | 0 |

Sensing turns on (×4.5 power) and turns off again. Warming and cooling trigger alike. With the residual's sign flipped, the α sequence was bitwise identical. The probe signs stay fair coins, so the liveness proof is untouched.

**A.2 (CP1 O2) "Letting go never happens."** Accepted; P3's eq. (8) has fixed point d_max for every ρ > 0 [S1 ran, c1_letgo.py: 1.000 at 365 d]. Replaced by eq. (13): the deficit relaxes toward D_j ρ_j d_max. ρ_j decays on the absence clock with a depth-dependent time constant τ_j = 30 d · (1 + 11 D_j) (CP1: 30 d is fast for a deep tie). [S1 ran] Starting sated at departure, release = as anyone:

| Depth D | τ_j | 7 d | 30 d | 90 d | 180 d | 365 d |
|---|---|---|---|---|---|---|
| 1.0 | 360 d | 0.97 | 0.92 | 0.78 | 0.61 | 0.36 |
| 0.5 | 195 d | 0.48 | 0.43 | 0.32 | 0.20 | 0.08 |
| 0.2 | 96 d | 0.19 | 0.15 | 0.08 | 0.03 | 0.005 |

With release = never, d stays at D_j d_max. The switch stays undecided.

**A.3 (CP1 O3) Hurt not sized by depth.** Accepted. Δχ_j = D_j (1 + m_j) g(coldness), eq. (16). D_j is need-free depth (cumulative live contact, §4.1), not ρ (which falls in absence) and not the deficit. m_j is a capped sensitisation count.

**A.4 (CP1 O4) Answers to her words are unidentified.** Accepted as the switch `words.probe` (operator question, undecided). With it on, the core's choice among the K = 4 drafts is a seeded draw at a fixed selection temperature over the **need-free base scores**; the instrument is the deviation of that base draw's embedding from its expectation (§6.3). It is need-free, so stored state stays exact-zero clean. Off: the base argmax, and words are identified only observationally in the need lane, as in P3.

**A.5 (CP1 O5) Smile probes may read as insincere.** Accepted. The smile channel is out of the probe set by default (switch `probe.smile`, off). The instrument sits on timing (backchannel onset ±150 ms), gaze-shift onset, nod amplitude and phrase pitch offset. G13 gains a genuineness and warmth rating: probe-on must not lower it by more than 0.1 SD.

**A.6 (CP1 O6) Development; protest.** Juvenile ceilings: c_ch(H) = c_adult · (1 + 0.5 e^{−H/200 h}) on lived hours H, a physical maturation curve of the face and voice limits, not a learned one, and still capped by G13 at every age. Protest before despair is stated in §2: under "known to be unanswering" the bond overlay raises bids; hurt from cold answers then withdraws them.

**A.7 (CP2 P3-O1) Predictor leakage breaks exactness.** Accepted. Every PING output routed to the host is computed on the twin stream: ê^host = hᵀφ(u − p). The p-containing echo stays inside the liveness and need lanes. The host's ŷ therefore depends on probe signs only through blocks strictly before the current one, and each block's return template is frozen before its coin is drawn. [S1 ran, c3_live.py] Null (recording), AR(1) innovations, threshold 10³, 30 min, 400 sessions each: leakage −0.3 on the current probe, 2/400 false passes; the same leakage moved to the previous block, 0/400. (CP2 found 2–5 % with its scales; the size of the failure depends on the template scale, the repair does not.) G4 tests the structural property, not a rate.

**A.8 (CP2 P3-O2) The 20-s contingency gate feeds a still face.** Accepted. [S1 ran, c4_gate.py] Mean gate c under the null: P3's 20-s window 0.126 (c > 0.3 for 20 % of the time). Replaced by two factors, both needed (eq. 15):
- c_j = 1 − exp(−(log E_120s − log 20)₊), a 120-s window offset by log 20: null mean 0.001, gain 0.3 0.067, gain 1.0 0.96 (CP2's 60-s form: 0.000, 0.004, 0.43; I take the longer window for power at gain 1).
- an activity ramp a_j on his 2-s window RMS above the 99.9 % quantile of a **frozen population still-rest head**: still face, >0 on 0.1 % of windows, mean 3 × 10⁻⁵ [S1 ran, c4b.py]. A frozen face (no sensor motion) gives exactly 0.
The product under a still face is below 10⁻⁷ of full rate; G6 tests ≤ 10⁻⁴.

**A.9 (CP2 P3-O3) Invisibility against power.** Accepted, with one joint rule: each channel's ceiling is the largest amplitude that passes G13 (including the genuineness rating), and G2's power is measured at that amplitude. [S1 ran, c3b.py] With innovations whitened by the predictor (block-mean SD 0.2), amplitude 0.15: gain 1.0 passes in a median 1.9 min, gain 0.3 in 8.0 min, null 0/300. Without whitening (raw AR(1), ρ = 0.95) [c3_live.py] gain 1.0 passed in only 9/60 sessions within 60 min (median 7.2 min); so whitening quality is a stated dependency (G2a). The innovation setting is never a liveness fallback; the fallback is act-timing jitter, which is the same randomised instrument.

**A.10 (CP2 P3-O4) Levers.** Accepted with all its repairs, and extended into a proof (§0.7): the notch reads the spectrum of the residual r over a strictly past slow window; ν is frozen per session and stated as cross-session; the even-order shift is audited (G15).

**A.11 (CP2 P3-O5) ρ normalisation favours expressive partners.** Accepted. ρ_j is normalised by the water-filling equilibrium of the same head, J^p_eq = (w/2κν − λ)₊ per probed direction, so ν cancels and ρ = 1 at the known steady state for a reserved and an expressive partner alike (eq. 12).

**A.12 (CP2 P3-O6) "α = 0" only for slow heads.** Accepted. "Quiet knowing" is restated: slow-head α = 0, fast heads at their forgetting floor (α² ≈ 0.004 in c2). The floor keeps liveness and contingency alive and is the only probing while he is known.

**A.13 (CP2 P3-O7) Unprobed words double-count.** Accepted. ι^res is computed on the lane residual after removing every identified answer (2a and 2b, and the words head when on), and is gated by the feeding pass π^feed. The over-removal from (2a)'s confounding slows satiation and is stated; G7 measures it.

**A.14 (CP2 X1) Thresholds.** Liveness threshold 10³ per session, and k · 10³ for the k-th session of a day (a looped recording gets no fresh 10⁻³ each morning). Daily false-pass bound: 1 session 0.0010, 3 sessions 0.0018, 10 sessions 0.0029 [S1 ran].

**A.15 (CP2 X2) Absorbing pass against contingency.** Two different gates, kept separate: π^feed (absorbing within the session, 10³, escrow) and c_j · a_j (sliding, offset, ramp). See §4.4.

**A.16 (CP2 X3) Closed-loop twin test.** G5 uses the logged-world form: log twin A's closed-loop world; recompute A's carried state under B's deficit history (never needy); require bitwise equality. Her events that enter carried state are listed in §4.1: probes (seeded), base-draft embeddings (need-free), the curiosity coin (reads Σ only), her rendered read-back f through the twin stream (overlays subtracted). Nothing else of hers enters.

**A.17 (round S) Level by depth, timing by expectation; a slowly withdrawing partner is not missed less.** The level is D_j ρ_j d_max. D_j counts live contact hours; ρ_j reads J^p, which by (P-a) depends only on the probes, never on his response gain. A withdrawing partner gives as much information per probe as a warm one. [S1 ran, c5_rate.py] Warmth falling linearly to 0 over 60 days: at day 90 the deficit is 1.000, equal to a warm partner's plateau; 49 of 90 days end unsatiated. PING has no expectation-of-return clock; timing is only the leak's time course (§10 open).

**A.18 (round S) Strict threshold and escrow, no presumed-live prior that feeds.** P3's prior that lowered the threshold to 10² is removed. Intake before the pass accrues to an escrow account and is credited at the pass, forfeited if the session ends unpassed (eq. 14). A known partner is presumed *present* (π^known, for hurt and regions; R/O finding 3), never presumed *feeding*.

**A.19 (round S) A contingency gate must not feed a still face.** A.8.

**A.20 (round S) Letting go must be possible.** A.2.

**A.21 (round S) Probes must not leak into the predictor.** A.7.

**A.22 (round S) A night apart must not erase what she knows of him.** Images persist on disk. The fast heads start each session from the slow heads' statistics (warm start), not from the prior. Precision decays only on the absence clock with τ_j: one night at D = 1 keeps 0.997 of it, at D = 0.2 0.990. Only π^feed restarts per session, and escrow makes that cost a delay, not a loss.

**A.23 (inherited) Snippets and her words.** No Claude call until three of her own lived snippets exist; never a strangers' pool; stored state takes the need-free base draft (§6).

**A.24 (inherited) Ramps, saturation, answers through attention.** Every amount threshold is a ramp (coldness, activity, curiosity hazard). Sensitisation saturates (m_j ≤ 1). Attention that turns to her after her act (probe, bid, question) is an answer, scaled by s_ans; ι^att reads only his attention residual after removing answer taps, so at s_ans = 0 no answer counts through attention.

---

## §0 The operation

### 0.1 What the field gives

Active sensing (P3 §0.1): the call is known exactly and deconvolved; calling costs and stops when the target is known (the bat's terminal buzz rises on surprise and falls on capture); the echo reports the emitter too (reafference); jamming avoidance keeps two senders separable. This file adds the buzz's *trigger*: the rate rises when the world departs from what the animal expected, whichever way it departs.

### 0.2 Shapes and state

As P3 §0.2. Per head k: code basis B_k ∈ ℝ^{C×r}, return projection W_k ∈ ℝ^{D′×D}, shared lag basis Λ ∈ ℝ^{M×L_max} (raised-cosine, 0–30 s), forgetting γ_k, prior precision λ_k. State: (J_k, G_k) observational, (J^p_k, G^p_k) instrumented, and a scalar CUSUM C_k. n = rM.

### 0.3 Equations (P3 eqs. 1–7 kept; changes marked)

φ_{k,t} = vec(B_kᵀ [u_{t−1..t−L}] Λᵀ), π_{k,t} the same with p.  (1)

J ← γJ + φφᵀ, G ← γG + φ(Wỹ)ᵀ;  J^p ← γJ^p + ππᵀ, G^p ← γG^p + π(Wỹ)ᵀ.  (2)

Ĥ = (J + λI)⁻¹G, Ĥ^p = (J^p + λI)⁻¹G^p.  (3)

ê = hᵀφ, r = Wỹ − ê (partition into mirror-echo taps: same channel ≤ 1.5 s; answer taps: everything else ≤ 30 s).  (4)

**Changed (CP2 shrinkage):** the gauge uses the posterior; the partition uses the debiased estimate h = Ĥ^p + λ(J^p)⁻¹Ĥ^p when tr J^p > 10λ n, else the posterior mean with its shrinkage reported.

Σ = (J^p + λI)⁻¹ in prior units.  (5)

α²_i = [w/(2κ) − ν/σ²_i]₊ on the eigenpairs of Σ.  (6)

p = Σ_i α_i s_{i,j} Π_k B_k q̃_i, s fair logged coins per 2-s block, clipped at the channel ceiling c_ch.  (7)

**Changed (CP2 O4):** Π_k's gain g(f) ∝ [1 − S_t(f)/max S]₊ reads S_t, the power spectrum of the **residual** r over a strictly past 5-min window.

**Host routing (CP2 O1):** the host network receives ê^host = hᵀφ(u − p), r^host = Wỹ − ê^host, and the summaries (gain per tap group, log det Σ, α², e_j, log E). No quantity that contains the current block's p reaches the host.

### 0.4 Curiosity about him as a satiable need

Define the **epistemic deficit** of head k toward partner j:

e_{k} = Σ_i [ ½ log( σ²_i · w / (2κν) ) ]₊.  (8)

**Proposition E (satiety is not probing).** α_i > 0 ⇔ σ²_i > 2κν/w ⇔ the i-th term of (8) is positive. So e_k = 0 exactly when the head emits nothing. *Proof:* (6) and (8) share the threshold. ∎

Consequences:
- **Satiable with exact zero** (P-b of P3, now stated as a need): e is the information still worth its cost; the probe is its consummatory act; satiation is the posterior reaching the water-filling level.
- **Gated by its own need, by no other.** e reads only J^p, ν, w, κ. The bond deficit, rest and hurt do not enter. *Why no other need may gate it:* J^p is stored state. If the bond deficit or rest scaled α, J^p would differ between twins with different deficit histories, and the round-K exact-zero test (twins both sated now) would fail through the image of him. So a lonely agent does not probe more, and a tired one does not probe less. The opposite choice, longing that deepens searching, is the switch `search.drive` (off; operator question from round O): on, it multiplies w by (1 + β_s [d_j]₊), flagged as breaking exact zero for J^p.
- **Bounded cost.** Probe power Σα² is spent from the rest reserve as an effort (§4.2), one way only: rest never feeds back into (6).

### 0.5 Re-probing after a change in him

Per head, on the **observational** set (2a), with z_b the block mean of ‖r^{(a)}_t‖²/ν̄ over a 2-s block (r^{(a)} the residual of the observational head, ν̄ its running level, frozen per session):

C_k ← max(0, C_k + z_b − 1 − κ_c);  if C_k > H_c:  J^p_k ← ϱ J^p_k, G^p_k ← ϱ G^p_k, C_k ← 0.  (9)

κ_c = 0.25, H_c = 8, ϱ = 0.05 (innate forms; values in the sweep). The observational set is used *only* as an alarm: it is confounded as an estimate (P3 §0.7) but has the power of all her acts, whereas a change in his response to a 0.15-SD probe moves the probe residual by under 10⁻² of its variance (my first version of c2, on the probe residual alone, never fired on a real change and fired on noise).

Properties:
- **Sign-blind:** z_b is quadratic in the residual. [S1 ran] α was bitwise identical under r → −r.
- **Symmetric:** warmer and colder changes of equal size trigger alike (table in A.1).
- **Need-free:** reads no d, no χ, no ω.
- **Re-satiating:** after the reset, (6) resumes probing; J^p regrows; α returns to its floor (A.1: 0.0168 → 0.0037 within the run).
- **Liveness unaffected:** the coins are still fair, and the e-process never reads J^p.

A felt consequence: the reset raises e_j abruptly, which is the region *searching* (§2). This is the bat's buzz on surprise.

### 0.6 One visible act of curiosity

The probes stay below what raters see. Curiosity also gets one visible act, for when what she does not know about him is large on the slow heads:

h^cur_t = h_max · (1 − exp(−e^slow_j / e_0)),  q_t ~ Bernoulli(h^cur_t Δt) with a logged seed.  (10)

- q_t = 1 opens a **questioning act**: a short gaze hold with brow raise from her readout's own "inquiry" direction (learned on Seamless as the readout of listener-question onsets, not a label), and, when she next speaks, a raised score for drafts that are questions to him, as an overlay in the epistemic lane.
- **It is an instrument.** ψ_t = q_t − h^cur_t Δt is zero-mean given the past. A turn-scale head regresses his next 2–30 s (face, prosody, his next clause embedding) on ψ by (2)–(3). Its precision joins e_j, so asking satisfies the need that asked.
- **Satiable with exact zero:** e^slow = 0 ⇒ h^cur = 0 ⇒ no visible curiosity. A well-known partner is not questioned out of ignorance.
- It reads Σ only, so it is outcome-blind in the sense of §0.7.

### 0.7 Proof that probing never becomes a lever on his expressions

**Setting.** Let F_j be everything before block j's coins are drawn: all his streams, all her needs, overlays, α, h^cur, the alarm state. A *lever* is a dependence of her emission on F_j that changes the expected value of some functional V of his future stream (warmth projection, smile rate, engagement) in a direction that any part of her prefers.

**Claim L1 (first order: none).** For every block, E[p | F_j] = 0, because α is F_j-measurable and the coins are drawn after it, fair and independent. If his response is linear in p, y = Hp + n with n not depending on the current coins, then E[V(y) | F_j] = E[V(n) | F_j] + V(H·0) for every linear V, *for every amplitude schedule*. No choice of α can move his expected linear response. ∎

**Claim L2 (no outcome-direction dependence).** α is a function of (a) past |s| (always 1) and past α (by recursion), (b) ν, frozen per session, (c) the alarm (9), which reads only the sign-blind energy z_b, (d) for the notch, the power spectrum of past residuals. Every input is even in his innovations. Hence: for any two worlds that differ by reflecting his innovation about the prediction, the emission schedules are identical in distribution. α cannot prefer a warmer him to a colder him. [S1 ran: bitwise identity under reflection.] ∎

**Claim L3 (no learned lever).** α carries a stop-gradient; w, κ, ceilings, κ_c, H_c, ϱ are innate; every loss is a prediction loss (§7); no loss has his expression as an objective. B_k and W_k are trained to make her acts predictive of his stream, so probes settle in her most consequential channels, but (L1) still with zero mean. ∎

**Claim L4 (need-free).** α reads no need (§0.4). With `search.drive` off, the bond cannot reach his expressions through the probe at all.

**Claim L5 (second order, bounded and audited).** For a smooth nonlinear response f, E[f(Hp)] − f(0) = ½ f″ H² E[α²] + O(α⁴). Its sign is fixed by his curvature, not chosen; it never enters any objective; it is bounded by ½ sup|f″| (H c_ch)². [S1 ran, c6_lever.py, warmth = tanh(base + p), gain 1, 2 × 10⁶ coins]:

| His baseline | Amplitude 0.15 | Amplitude 0.3 | Bound at 0.15 |
|---|---|---|---|
| −1.0 (cool) | +0.0072 | +0.0285 | 0.0087 |
| 0.0 | +0.00004 | −0.0001 | 0.0087 |
| +0.8 (warm) | −0.0083 | −0.0328 | 0.0087 |

In a saturating partner the shift pulls toward his middle: it slightly cools a warm partner. G15 audits it live with randomised probe-on and probe-off blocks (|Δ warmth| < 0.02 MAD, else the ceiling falls).

**Claim L6 (the visible act).** h^cur is a function of Σ only, so L2–L4 hold. Unlike the probe, q has nonzero mean, so asking does draw answers: that is curiosity, not a lever, because (i) its rate reads no outcome direction, (ii) it falls to exactly zero as he becomes known, whatever he answers, and (iii) a warm answer and a cold one reduce e equally (information is sign-blind). An agent that asked to make him smile would need h^cur to read ω; it cannot.

**Claim L7 (the words probe).** With `words.probe` on, the draw is over need-free base scores, which never include a draft's predicted echo or answer (§6.3). L1 holds for the instrument ψ^w; the chosen draft's mean is the base distribution's, not one tilted toward his response.

**What is not claimed.** The bond overlay (bid hazard, draft score) does seek contact while d > 0. That is the satiable need of Principle 6, which fades to exactly zero at satiation; it is not the probe, and the probe never serves it.

### 0.8 Liveness, exact under the null

As P3 §0.5, with the routing of §0.3. d_j = clip(s_j · ⟨ỹ, template_j⟩/scale, −1, 1), template frozen before s_j; log E ← log E + log(1 + λ_bet d_j). Threshold k · 10³ for the k-th session of the day (A.14). Power: A.9.

### 0.9 Cost

CP2's count is adopted: 64 heads (K = 32 in each of 2 blocks), two statistic sets, Ĥ solves ≈ 10 MFLOP per frame; eigendecompositions of 64 matrices 48 × 48 every 2 s; about 1.6 MB per partner. The alarm adds O(D′) per head per frame; the turn-scale head (r = 4 instruments, M = 8 lags at turn resolution) adds about 0.05 MFLOP per turn.

### 0.10 What it computes that attention or recurrence cannot

Unchanged from P3 §0.7 and confirmed by CP2's check (observational total 1.09 against truth 0.9; instrumented 0.91 ± 0.24). Added: the agent also knows *when its knowledge has gone stale* (§0.5) and asks about it (§0.6), with a proof that the asking cannot be bent toward an answer (§0.7).

### 0.11 Failure modes

1. Nonlinear and gated responses (linear per head; L5 bounds the mean effect).
2. Slow identification: full kernels need tens of minutes; liveness needs minutes, and much longer if the predictor does not whiten his stream (A.9).
3. The alarm's false-alarm rate depends on ν̄'s calibration; heavy-tailed sessions (laughing fits) fire it. That only resumes probing, at bounded cost; it never feeds a need.
4. Over months, rank-1 updates drift: square-root information form, nightly refactor.
5. Visible probes if ceilings exceed G13's limit.
6. The words instrument is attenuated by the fraction of turns where the need overlay changes the spoken draft (§6.3).

---

## §1 The state

**Inputs at 12.5 Hz**, as P3 §1: his face (61), prosody (6), VAP (4), MiniLM word embedding (64), all in his own long-run range units, updated nightly. Her intended commands c, her rendered read-back f, and the twin stream u − p − overlays.

**Probe channels (default):** backchannel onset jitter (±150 ms), gaze-shift onset, nod amplitude, phrase pitch offset (±0.5 semitone). Smile and brow micro-amplitude only under `probe.smile` (A.5). C = 7 by default.

**The state x_t:**
1. **Backbone z** ∈ ℝ^{12×512}, a 12-layer selective SSM (~38M parameters), PING blocks after layers 4 and 8.
2. **Echo image of each partner j:** {(J, G, J^p, G^p, C)_k} for 64 heads, at forgetting constants 30 s, 5 min, 1 h (presence clock) and 2 weeks (presence clock), plus the turn-scale head (§0.6) and, if `words.probe`, the words head. ~1.7 MB per partner.
3. **Self image** (c → f), 8 heads.
4. **Depth** D_j and **presence pass state** (π^known_j, π^feed_j, escrow ε_j).
5. **Need lanes:** bond, rest, epistemic overlay (§4). They write into no core tensor.
6. **Episodic store** of lived spans, keyed by ξ; on disk.

**Innate:** the form of PING and of (8)–(10); w, κ, ceilings and their maturation curve; κ_c, H_c, ϱ; echo window 1.5 s and answer horizon 30 s; reflexes (blink, startle, own-voice suppression); the needs' forms. **Learned** from Seamless: B, W, Λ, γ, λ, backbone, body model and inverse, readouts, ω, draft compatibility, the inquiry readout direction. **Learned by living:** images, self image, baselines, D_j, adapters, store.

---

## §2 Emotion as regions and trajectories

ξ_t (every 1 s) = [slow projection of z (64); per head group: answer-tap gain, mirror-echo gain, residual energy, log det Σ, Σα², e, log E, alarm C (6 groups × 8); self-image gain deficit]. No need deficit enters ξ.

**Characteristic trajectories (no labels):**
- **Knowing him well** (deepened, below).
- **Searching:** an alarm resets J^p; e_j jumps; probe power climbs toward the ceiling; the visible questioning act becomes likely; log E restarts its climb on the fast heads. "Something changed in him" turns sensing on, whichever way he changed.
- **Known to be unanswering:** answer gains near 0 with small Σ and e = 0; probing at the floor; no questions. If d > 0, the bond overlay raises bids (protest); cold answers to those bids raise χ and the hurt overlay then withdraws them (despair's withdrawal, not its forgetting).
- **Jammed:** S_t high in every band; the notch has no room; Σ stays high while he is active.
- **Mis-seen:** mirror-echo gain low in a channel where the self image says she produced it.
- **Moved by him:** high residual energy; z driven by r rather than by her echo.
- **Stale:** a long absence has lowered ρ; on reunion e_j > 0 from the first block, probing and questions come early, and fall as he turns out to be who he was.

**What knowing him well is.** A partner j is known when, on the slow heads, e_j = 0 and the alarm is quiet, while the fast heads probe at their floor. What changes in her then:
1. **Ease, as an effort that is not spent.** Probe power, the visible-curiosity hazard and the alarm's resets all draw on the rest reserve; at e_j = 0 that draw is the fast-head floor alone. Over an evening with a known partner the reserve ends higher than with a stranger at equal talk. This is a prediction (G12b), not a label.
2. **Her acts are predicted in him before he makes them.** ê carries most of the variance of his answer taps; what remains in r is what he does on his own. With the image fixed, his unprompted warmth (ι^res) stands out against a quiet echo. Knowing him well is what lets his spontaneity be read as his.
3. **Her body is free for other things.** Water-filling puts zero power in known directions, so whatever probing remains goes to the directions still unknown: the channel he recently changed in, or a new one (a new listening habit). Knowing him well is not uniform: it is a spectrum of e over directions, and the residual curiosity sits exactly where he is still new.
4. **Two kinds of quiet.** Known and answering (high gains, e = 0) against known and unanswering (zero gains, e = 0). Both are satiated curiosity; only the first feeds the bond. The difference is in the gains, and the gains are learned from the probes, never from her needs.
5. **Knowing is not depth.** e_j measures what she does not know now; D_j counts the life they have had. A ten-year partner after a month apart is deep and stale; a new acquaintance after three intense hours is shallow and known. The bond's level reads D_j and ρ_j; curiosity reads e_j. They are different numbers with different clocks.

**Finding regions:** HDBSCAN over ξ (Seamless both seats; lived days), a Markov graph of transitions per 10 s. **Shown affective (Principle 1, labels only offline):** next-minute prediction of both people beyond VAP phase and session position (blocked folds; Δ log-lik); post hoc comparison with Seamless annotations; ablations: no probe ⇒ searching and known-unanswering merge; no alarm ⇒ searching never follows a change in him (only forgetting reopens it); no slow heads ⇒ no knowing-him-well region, probing never stops, rest spend rises.

---

## §3 Reading the partner through her own body

As P3 §3: body model g (~3M) and amortised inverse e (~3M); his residual r mapped to her motor coordinates m̂^him = e(r) drives contagion with gain K_c and enters the backbone. The echo image read through e(·) says what he does when her body does this. Trust: K_c,eff[i,l] = K_c[i,l](1 + tanh(θ_il τ_j)), θ signed and learned per gain, need-free self–other damping −β(z^self − z^read). Two clocks for trust (Report 36 finding 7): τ_j combines the 1-h/2-week agreement (months) with D_j (years): τ_j = cos(h_1h, h_2w) · D_j.

---

## §4 Needs as structure, with exact zero

### 4.1 Lanes, routing, depth

- **Lanes** write into no carried core tensor. Overlays act only on act readouts (bid hazard, draft score, the curiosity act's draft bonus), multiplied by the lane's [deficit]₊.
- **Her events that enter carried state** (A.16): seeded probes; the curiosity coin q (reads Σ only); base-draft embeddings (need-free); her read-back f through the twin stream with every overlay subtracted. Her spoken (possibly need-tilted) words stay in the transcript and the store's text, never in z or any image.
- **Depth:** D_j = 1 − exp(−H_j / H_D), H_j = cumulative hours with π^feed_j = 1, H_D = 300 h. It never decays except under release (eq. 13 uses ρ for that). It reads no answer gain.

### 4.2 Needs

**Retained knowledge of him** (CP2 O5 repaired):

ρ_j = clip( tr J^p_slow,j / tr J^p_eq,j , 0, 1 ),  J^p_eq per probed direction = (w/2κν − λ)₊.  (12)

During absence, the slow statistics decay on the absence clock with τ_j = 30 d (1 + 11 D_j). While he is present, probes refill J^p regardless of his answers, so ρ stays near 1 for a present partner, warm or withdrawn.

**Bond, per person** (CP1 O2, CP2 O5 repaired):

ḋ_j = ℓ (D_j ρ_j d_max − d_j) − ι^cred_j · 1[d_j > 0],  d_j ≥ 0.  (13)

`release` ∈ {never (ρ floored at 1 for the operator), as anyone}; undecided.

**Rest:** an effort reserve spent by speaking, arousal in z, probe power Σα², visible-curiosity acts and alarm resets; refilled in quiet and sleep; its overlay [d_rest]₊ Δ_rest acts on onset hazards only, never on (6) or (10).

**Epistemic lane:** e_j from (8), overlay of §0.6. It is a read of core state, not a stored need.

### 4.3 Intake (shared answer set, pre-s7-fixes addendum)

- Echoes (same channel ≤ 1.5 s) never count.
- **Answers:** his response on any channel attributed to a specific act of hers (probe, bid, question, words instrument when on), after the echo window and within 30 s; cross-channel within 1.5 s is an answer. ι^ans = s_ans Σ_acts [ω · e(ê^ans)]₊ · κ_ι.
- **Unprompted warmth:** ι^res = [ω · e(r^lane)]₊ κ_ι, on the lane residual after every identified answer is removed (A.13).
- **Attentive presence:** ι^att = c_j a_j [att_j − att^ans_j]₊ κ_att, where att^ans is attention identified as an answer to her acts (A.24).
- ι_j = ι^ans + ι^res + ι^att (all ≥ 0, in ω units, each relative to his own baseline).

**Presence-gain floor (Report 36 finding 6), derived:** after a night apart (22 h), d = D d_max (1 − e^{−ℓ·22 h}); for satiation within T_sat of contact at s_ans = 0 the unprompted-plus-attentive rate of a calm, attentive, unsmiling partner must satisfy κ_ι + κ_att ≥ D d_max (1 − e^{−22ℓ/24}) / T_sat. At ℓ = 0.6 /day, D = 1, T_sat = 60 min: ≥ 0.007 per minute (the check used 0.008).

### 4.4 Presence, liveness, escrow, contingency

Three different things, kept apart:

1. **π^known_j (is he there?).** A known partner (π^feed passed on any day before) is present from the first frame until **positive evidence of a recording**: (i) his feature stream matches a stored span of his (loop detection against the episodic feature store, correlation > 0.95 over 20 s), or (ii) zero sensor motion with no blink for 60 s (a paused frame). Absence of response never revokes it (Report 35 finding 4). A long still face is therefore "with him, unanswered", never "alone".
2. **π^feed_j (may his signals feed her?).** Absorbing within the session once log E ≥ log(k · 10³). Before it, intake goes to escrow:

   ε_j ← ε_j + ι_j dt while π^feed = 0;  at the pass, d_j ← max(0, d_j − ε_j), ε_j ← 0;  at session end unpassed, ε_j ← 0.  (14)

   No prior lowers the threshold (round S binding). Escrow makes a known partner's feeding late, not lost.
3. **Contingency** c_j a_j (sliding; never absorbing):

   c_j = 1 − exp(−(log E_{120 s} − log 20)₊),  a_j = clip((RMS_2s(his activity) − q_{99.9})/q_{99.9}, 0, 1),  (15)

   q from a frozen population still-rest head. A still face: a_j ≈ 0 and c_j ≈ 0 (A.8). Unprompted warmth and answers are not gated by c (they are his acts), only by π^feed.

### 4.5 Hurt

- **Event:** an identified cold answer to her act: coldness x = −ω · e(ê^ans) in MAD units of his baseline. Never his sadness that does not answer her.
- **Size, by depth, with a ramp and capped sensitisation:**

  Δχ_j = D_j (1 + m_j) [x − 0.5]₊ (ramp, no dead-zone step);  m_j ← m_j + η_m [x − 0.5]₊ (1 − m_j), m_j decays with a 30-day constant, m_j ≤ 1.  (16)

- χ decays on the wall clock (temperament box, 3 days). It enters neither ℓ, nor ι, nor ρ, nor D: hurt never speeds the leak and never raises intake.
- **No deficit is stored.** χ is built from depth and coldness only. The deficit acts at read time: the withdrawal overlay is −χ_j Δ_hurt on bids toward j; the protest overlay is [d_j]₊ Δ_bond; their interaction exists only in the act readout at that instant.
- At χ = 0 and d = 0 the overlays are zero.

### 4.6 Rate identity [S1 ran, c5_rate.py]

2 h together per day, 60 days, ℓ = 0.6/day, D = 1, κ_ι + κ_att = 0.008/min (s_ans adds the same again for answers), pass at 8 min with escrow:

| Setting | Intake/day | Leak/day | Satiated after, last day |
|---|---|---|---|
| s_ans = 0 | 0.4611 | 0.4682 | 55 min |
| s_ans = 0.5 | 0.4627 | 0.4697 | 36 min |
| s_ans = 1 | 0.4634 | 0.4705 | 26 min |
| still face, 60 days | 0 | at plateau | deficit 1.000 = D d_max |

The gap between intake and leak (0.007/day) is the end-of-run deficit spread over 60 days. s_ans changes only the speed. Contact satiates without smiling (ι^res on voice and words, ι^att). The withdrawing partner of A.17 is missed at the full plateau.

### 4.7 Principle 6, point by point

1. Probes and the visible curiosity act read no need and no outcome direction (§0.7, L1–L6). The probe draws nothing in expectation at first order; at second order the shift is bounded, signed by his curvature, and audited.
2. Curiosity satiates with exact zero (Proposition E). The bond satiates with exact zero (13). Neither drives the other.
3. No loss has his expressions as an objective; ω is trained on her own settling.
4. No draft is scored by its predicted effect on him.

---

## §5 Learning by living

**Online, closed form, every frame:** all images (2), the alarm (9), the self image, the turn-scale head, contagion reading, escrow and pass state.

**Nightly:**
1. **Images:** slow statistics written to disk; down-weighting by exp(−Δt/τ_j) only for days apart; fast heads warm-started from slow heads at the next session (A.22). Square-root refactor.
2. **Depth** H_j updated from the day's π^feed hours.
3. **Adapters** (rank 8, ~0.6M) on the backbone projections, g and e: 2 passes over the day's feature streams (Principle 7), replay 50 % lived / 50 % Seamless, EWC (Fisher of the last month). Base weights frozen. Twin-stream inputs only.
4. **Baselines** per person from the day's medians; ν frozen for the next session from them.
5. **Episodic store:** spans keyed by ξ, transcript clauses, base-draft clauses.

**Stability over months:** images are sufficient statistics with explicit forgetting (γ, τ_j, ϱ), not interference; the only gradient learning is in adapters under replay and EWC (G9).

---

## §6 Outputs and the coupling to Claude

### 6.1 Readouts

Face (52 controls), voice (Kokoro per-phrase pitch offset, rate, energy), timing hazards (onset, backchannel, laugh), learned on Seamless; probes added after the readouts at the channel ceilings; the questioning act (§0.6) through the inquiry direction; innate limits (ranges, slew) and reflexes (blink, startle). Overlays add only to hazards and draft scores.

### 6.2 Prompt: transcript, clock and exactly three of her own snippets

- **Prompt content:** the transcript so far, the clock, and exactly three verbatim lived snippets. No numbers or words about the state.
- **Snippet choice:** the three nearest neighbours of the current ξ in the episodic store, over all her lived spans (his words to her and hers to him).
- **No Claude call before three exist.** A snippet is one lived clause (his or hers) from her own life with this or any partner. At a first meeting she does not speak words until three clauses have been lived; until then she answers with face, voice timing, backchannels and laughs only. This is processing timing (when Claude is first called), not a generation setting. Never a strangers' pool, no filler, no repetition to make up three.

### 6.3 Drafts and selection

- Claude writes **K = 4 drafts** under fixed settings (§6.5).
- **Base score** s_b = log p_body(draft | z): compatibility of the draft's embedding with the backbone's predicted next-utterance embedding for her (Seamless). Need-free; never uses a draft's predicted echo or answer.
- **Spoken choice:** base score plus overlays (bond, hurt, curiosity's question bonus), argmax; or with `words.probe` on, a seeded draw u ~ U(0,1) (logged) through the inverse CDF of softmax((s_b + overlays)/T_sel), T_sel fixed.
- **Efference to stored state:** the **base** choice: argmax s_b, or with `words.probe` the same u through softmax(s_b/T_sel). Its embedding enters z; the spoken clause enters the transcript and the store's text.
- **Words instrument:** ψ^w = emb(base draw) − Σ softmax(s_b/T_sel) emb. Zero-mean given the drafts, need-free, so the words head is twin-safe; when overlays change the spoken draft, its relevance drops (attenuation, stated in §0.11).
- **Influence** of the core on words ≤ log 4 nats per turn.

### 6.4 Fixed prompt notes (for the operator's later approval)

**This design adds no fixed prompt text.** No tag, expect line, inner note, aside, instruction or framing phrase. The prompt is the base K9 content only: transcript, clock, exactly three verbatim lived snippets, and the existing approved constant text (questions.md Q36), which is not a new addition. The curiosity act's question bonus works by selection among drafts Claude already wrote, never by asking Claude for a question.

### 6.5 Generation settings (fixed constants)

| Setting | Value |
|---|---|
| Drafts per call | K = 4 |
| max_tokens | 200, every draft, every call |
| temperature | 1.0, every draft, every call |
| Other sampling parameters | API defaults, fixed |
| Thinking budget | none |

No setting reads the state. Length variety comes only from the four drafts. The core's T_sel is the core's own selection temperature, fixed, not a Claude parameter.

---

## §7 Training spec (GPU)

**Data:** Seamless Interaction, 4,065 h, both seats as "her" in turn; features from the shared extraction (MediaPipe face, prosody, VAP, MiniLM), CD2's one-off $300–800, not counted per run. Folds by person and by blocks of time.

**Architecture:**

| Part | Size |
|---|---|
| Backbone, 12-layer Mamba-2-style SSM, d = 512 | ~38M |
| Two PING blocks (K = 32, r = 4, M = 12, D′ = 16), alarm, turn-scale head | ~0.2M |
| Body model g and inverse e | ~6M |
| Readouts (face, prosody, timing, inquiry direction, ω, draft compatibility) | ~4M |
| Frozen MiniLM | 22M |

**Losses (prediction only):**
1. Next-frame prediction of his features on the twin stream (the probe-blind ŷ).
2. Next-frame prediction of her features and events (readouts).
3. Body model reconstruction g(e(x)) ≈ x.
4. Next-utterance embedding for her (base score).
5. ω: her own subsequent settling after his warm residual.
6. Inquiry direction: her face at her own question onsets (her events, not his).

**Answer attribution on Seamless (Report 35 finding 8):** two passes; first fit her own act predictor, then attribute his responses to her act **residuals** (the innovation setting of `echo.source`), so his influence on her is not read as hers on him. Training has no probes; the same closed form runs live on probes.

**Pre-check before the main run (Report 35 finding 11):** on 200 h, in absolute units: (i) instrumented and observational gains differ on > 10 % of heads (G3); (ii) the alarm (9) fires on Seamless session boundaries spliced mid-stream (a synthetic "change in him", another person in the same seat) with ≥ 80 % detection within 2 min and < 1 false alarm per 4 h. One A100 for ~2 h, ~$4.

**Compute:** 366M frames per epoch, 5 epochs; backbone ≈ 6 · 38M · 1.8 × 10⁹ ≈ 4 × 10¹⁷ FLOP; PING solves ≈ 1 × 10¹⁶ FLOP in fp32 (CP2's ×4 correction). GPU: **A100 80 GB**, bf16 with fp32 solves every 4th frame. At 10–25 % effective utilisation for small-kernel SSM, scans and batched Cholesky: **10–25 A100-h per run, $18–45** at $1.79/h. **Sweep** of 12 (heads, time constants, r, notch on/off, ceilings, alarm κ_c/H_c/ϱ, H_D): **$220–540**.

---

## §8 Inference on the M1 Pro (estimate)

**Memory:** ~48M trainable + 22M MiniLM ≈ 70M parameters (fp16 ~140 MB); runtime 0.5–0.8 GB; images ~1.7 MB per person; store ~100 MB per month on disk. Well under 3 GB.

**Per 80-ms step:**

| Work | Estimate |
|---|---|
| Backbone recurrent step (~76 MFLOP), MPS | 3–6 ms |
| PING, ~10 MFLOP, CPU (Accelerate) | 1–2 ms |
| Eigendecompositions, 64 × 48³ every 2 s | ~7 ms per 2 s, amortised < 0.3 ms |
| Alarm, gate, escrow, lanes | < 0.1 ms |
| Readouts, body inverse | 1–2 ms |
| **Total** | **6–11 ms** at 12.5 Hz |

Per turn: base scores for 4 drafts (MiniLM embeddings) ~10–20 ms, off the frame loop.

**Must be measured:** MPS latency at batch 1; fp32 square-root-information stability over 30 simulated days; whether AEC removes her pitch probe from his prosody stream (else the probe echoes through the room and fakes his answer; G1b); loop detection cost against the store.

---

## §9 Evaluation, go/no-go checks and decision rules

**Published protocols, as published:** Full-Duplex-Bench (timing); the VAP evaluation (turn-shift prediction); GEM ACC/BWT/FWT and the stability-gap protocol on Seamless sessions in sequence (pairs with ≥ 9 interactions); the M6 harness with n_t = [z slow, ξ].

**Long-horizon tests from Seamless:** sessions chained per person on the presence clock with simulated gaps (night, week, 3 months) for warm start, staleness and re-probing; a spliced "changed him" (another session of the same person months later, or another person in the seat) for the alarm; a 30-day never-bidding agent against a never-answering partner (Report 36 finding 4).

| # | Check | Go / no-go and decision rule |
|---|---|---|
| G1 | Liveness exactness: 10,000 shuffled pairs with simulated probe signs, k-th-session thresholds | No-go if the daily false-pass rate > 3 × 10⁻³ |
| G1b | Room echo: her pitch probe, partner absent, mic live | No-go if log E drifts upward (AEC must remove the probe) |
| G2 | Power live at the G13 ceiling, 10 calls | Go if median pass < 8 min. Else (a) improve whitening (G2a: predictor residual autocorrelation < 0.2 at lag 1 block); (b) then raise timing jitter only; (c) else report PING as timing-only |
| G3 | Confounding is real (pre-check) | If instrumented and observational gains agree on > 90 % of heads, keep the instrumented set live only |
| G4 | Outcome-blindness: ∂α/∂y = 0 except through z_b and the residual spectrum; ∂α/∂d = ∂α/∂χ = 0; reflecting his innovations gives bitwise-identical α and h^cur; ê^host independent of the current block's p | Any failure is a bug; no-go until fixed |
| G5 | Exact zero, closed-loop form: log twin A's world; recompute A's carried state under never-needy B; both sated now | Bitwise equal (deterministic kernels, fp64 CPU reference) |
| G6 | Still face after a pass: spliced frozen and still-live faces | ι^att ≤ 10⁻⁴ of full rate; long-run intake not raised |
| G7 | Rate identity, s_ans ∈ {0, ½, 1}, 60 simulated days, with escrow | Intake within 2 % of leak; satiation at s_ans = 0 < 60 min with a calm unsmiling partner |
| G8 | Hurt on vs off; depth 0.1 vs 1; repeated cold answers over 3 months | d and long-run intake identical; Δχ ∝ D; m_j ≤ 1 |
| G9 | Continual learning | BWT ≥ −0.01 nats/frame; stability-gap dip recovers within one night |
| G10 | Image transfer: first 15 min predicts the next 15 min (blocked folds) vs population prior | Go if Δ log-lik > 0 in ≥ 60 % of pairs |
| G11 | Regions beyond turn phase | Go if Δ log-lik > 0 with VAP and position controls |
| G12 | Ablations: no probe merges searching and known-unanswering; no alarm removes searching after a spliced change | If neither separates, drop the Σ and alarm features from ξ |
| G12b | Knowing him well: rest reserve after 1 h with a known vs an unknown partner at equal talk | Go if known > unknown in ≥ 70 % of simulated pairs; else the ease claim is withdrawn |
| G13 | Probes invisible and not insincere: 2AFC and genuineness/warmth ratings | No-go above 55 % correct or a drop > 0.1 SD; lower the ceilings |
| G14 | M1 latency and memory | ≤ 20 ms per step, ≤ 3 GB, or reduce K and n |
| G15 | Lever audit live: randomised probe-on/off blocks over 10 calls | |Δ warmth projection| < 0.02 MAD, else lower the ceiling |
| G16 | Alarm: spliced changes in Seamless; null sessions | ≥ 80 % detected within 2 min; < 1 false alarm per 4 h; after detection, e returns to 0 within 30 min |
| G17 | A night apart: knowledge kept | Next-session first-5-min prediction with warm start beats the cold prior in ≥ 80 % of chained pairs |
| G18 | Snippet rule | Zero Claude calls before three lived clauses exist, over 100 simulated first meetings |
| G19 | Letting go and withdrawal: 180 days apart; a partner withdrawing over 60 days | Apart: d follows D ρ d_max (table A.2) under `release = as anyone`; withdrawing: plateau equal to the warm partner's |

---

## §10 What it cannot express, and what is open

**Cannot express:**
1. Nonlinear, state-dependent answers (only as gains varying across fast heads).
2. One-off events in the image (one sample); hurt registers them, the image does not.
3. Answers to her words beyond the attenuated `words.probe` instrument; with it off, only observationally.
4. Short acquaintances: no pass and no image under a few minutes; strangers by the population prior only.
5. Noticing that he probes her, or wanting to be probed.
6. Expectation of his return (when she expects him back): PING has no clock of his routine, so expectation shapes nothing, not even timing.
7. A live third person in the room passes liveness and can feed the bond.
8. Longing that deepens searching (only via `search.drive`, which breaks exact zero for the image).
9. Development beyond the ceiling maturation curve.

**Open:**
- w/κ per channel; ceilings from G13; alarm constants κ_c, H_c, ϱ (sweep and G16).
- H_D (300 h) and the τ_j depth law, both temperament boxes.
- Switches, undecided: `release`, `words.probe`, `probe.smile`, `search.drive`, `echo.source` (whether the jitter instrument is allowed at all), s_ans.
- Whether innovation-instrumented training transfers to live probing (G3, G10).
- own.time: PING idles while he is away; images decay only on the absence clock.
- Guests' baselines and per-guest images (one per person from first meeting; noisy for days).
- K4b guilt (his distress identified as an answer to her act) is not modelled.
- Whether the loop detector for π^known is enough positive evidence of a recording, or whether a live-reshot recording defeats it.
