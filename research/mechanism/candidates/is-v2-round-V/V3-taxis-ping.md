# V3: TAXIS × PING, the Echo-Reading Receptor Array (cross)

Round V, cross designer. Parents: T3 chemotaxis TAXIS (is-v2-round-T/T3-chemotaxis.md; critic-CT1 T3 section; critic-CT2 did not exist when this was written) × S1 PING (is-v2-round-S/S1-ping.md; critic-CS1 and critic-CS2, S1 sections). Binding: round-V 00-brief.md and its chain (rounds U, T, S, …, E), pre-s7-fixes.md with its addendum, section 4 of Reports 35–40, Principle 6 (brief.md).

Scratch checks: numpy only, in /tmp/claude-0/v3/ (c1_lockin.py, c1b.py, c2_rest.py, c4b.py, c4c.py, c6b.py). They are toys with stated constants and say nothing about people. Results are tagged **[V3 ran]**.

---

## §0 The cross in one paragraph

PING emits a logged, zero-mean probe on her channels and reads his reaction by deconvolution. TAXIS reads his channels through a bank of receptors that answer only to fold change and return exactly to baseline under any constant input. In V3, the receptor bank is the ear the probe listens with:
- The probe's echo is read from **adapted fold transients**. So "how he answers her" is learned in his own fold units. A camera, lighting or microphone gain change does not touch it, and a quiet man's small answer counts like a lively man's large one.
- The receptor gets a **second port**. The part of his signal that the probe identifies as caused by her is taken out *before* the integral feedback, so the receptor adapts only to him, never to the dance she leads. Her pressing cannot make his answers his "new normal".
- **Change in him** is detected by a further adapting receptor whose ligand is the energy of his *own* (not-caused-by-her) residual. Sudden change shows as a fold transient, warming and cooling alike. Slow change shows against a **fixed reference** that never adapts.
- **Exact adaptation is kept away from needs, hurt, depth, the bond's knowledge trace and a still face.** These are clipped integrators or ledgers (T3's rule A1–A4). Every gate that could feed is S1's evidence-window e-value, read off the adapted transients.

### 0.1 What each parent contributes, and what is new

| Part | From T3 TAXIS | From S1 PING | New in V3 |
|---|---|---|---|
| Sensor | adapting bank (0.1)–(0.5), FCD, noise floor K_I as affinity, holds g, log-duration code | — | second port: identified caused part removed before the integral feedback (§1.3) |
| Reading him | relative to himself (FCD) | instrumented deconvolution (J^p, G^p), water-filling probe, outcome-blind proof L1–L7 | deconvolution on fold transients: gain-invariant answer kernels (C1) |
| Change in him | slow clusters follow him (CT1 T3-4 defect) | CUSUM alarm on residual energy (CS2 S1-O2 leak; CS1 S1-O1 ρ crash) | **energy receptor**: an adapting cluster on his own-residual energy, held (g = 0) after overlay-changed acts; plus a **fixed season reference** for slow change |
| Contact gate | χ against a decoy key | e-value window with offset (eq. 15) | e-value window on lock-in of adapted transients, 300 s, offset log 200 |
| Curiosity | — | satiable epistemic need e_j = 0 ⇔ no probing (Prop. E); visible question act | curiosity also reopened by the energy receptor and by novelty in his words (CS1 S1-O3) |
| Bond | pools as clipped integrators (A1) | level D ρ d_max; escrow; liveness e-process | ρ from a reset-free trace J^ρ; D on two clocks counted on contingent hours; valence factor on contact; `detach` |
| Hurt | depth-sized, once per bout | depth × sensitisation for cold answers | two ledgers (engaged-hour clock; answer-only clock), unanswered bids at reduced weight, lost-expectation read |
| Motors | run-and-tumble, Hill hazard | — | undirected restlessness from the deficit (CT1 T3-5); probe channels = motor jitter (one instrument, not two) |

---

## §A Every binding finding and critique, and where it is met

| Source | Finding | Where met |
|---|---|---|
| V brief | twin tests: fixed-stream, closed-loop and reactive-partner arms, each with a positive control | §9.3, G3 |
| V brief; CS2 X2/X3; R finding 4 | a look-and-move partner who never answers opens no contact gate | c_j in §4.1; C4: null c mean 1.2 × 10⁻⁴ |
| V brief | every bond store drains toward a floor set by depth, never pinned at max deficit for years | eq. (10) with release always on; §4.3 |
| V brief | a need always rises in his absence; a cold, merely present partner must not keep her less needy than a warm one who is there less | eq. (10) leak; valence factor v_j in (13); C5 |
| V brief; CT1 T3-1, X1 | depth not zero-sum; not saturating in two months; two clocks; fixed reference | eq. (9); §4.6; C2 |
| V brief; CS1 X2; R finding 8 | a way to give up on a present partner who no longer answers; `detach` stays a switch | §4.4 |
| CT1 T3-2 | hurt heals with nothing done | two ledgers, eq. (16) |
| CT1 T3-3; CT1 X2 | resignation leaves no trace; protest vs resignation | lost-expectation read ΔP; blended expectation (§4.5) |
| CT1 T3-4 | slow cooling becomes the new normal | fixed season reference y_then (§1.5); C2b |
| CT1 T3-5 | no restless longing | undirected λ₀ raise (§5.2) |
| CT1 X4 | companionable non-tracking time | voice channels in the probe-lock (§1.4), stated limit (§10) |
| CS1 S1-O1; CS2 S1-O3 | alarm just before parting cuts missing him to 15 % | ρ from J^ρ, which the alarm never resets (eq. 8); C3 |
| CS2 S1-O1 | ι^res rectifies noise (0.4 SD) | rectify after 60-s averaging, ramp above 3 SE, × c_j × Â (eq. 13); C4 |
| CS2 S1-O2 | the alarm reads answers to her need-added acts | hold (g = 0) of the energy receptor for 30 s after any overlay-changed act; C6 |
| CS2 S1-O4 | liveness weak; escrow forfeits | one e-process per day, adaptive (ONS) bet, escrow kept across the day (§4.2); C4b |
| CS2 S1-O5 | read-back through a nonlinear renderer | carried state reads g(c⁰), the plant model on the need-free command |
| CS2 L6 | answers to the curiosity act feed the bond | excluded from ι^ans; they feed e_j only |
| CS1 X1 | warmth aimed at someone else feeds | Â_him→her factor on ι^res and ι^att |
| CS1 X3, S1-O4 | depth from presence alone | `depth.counts` switch, default contingent (c_j a_j-weighted hours) |
| CS1 S1-O2 | non-answers never hurt | unanswered-bid evidence at weight κ_nr (eq. 16) |
| CS1 S1-O3 | sustained interest in a known partner | novelty dictionary on his clauses (§1.6) |
| CS1 S1-O5 | hand-coded question detector | question bonus from the learned inquiry direction of her next-utterance embedding |
| CS1 S1-O6 | a live re-shoot fools the recording test | reverse e-process (§4.2) |
| R findings 1, 2, 3; Q finding 1 | need-free snippet keys; gates read only need-free acts; compare his answer with her realised act | §6.2; §1.4; §1.4 ratio rule |
| R finding 6 | no unbounded accumulator | D saturates on both clocks; J decays; reference is a max over a bounded set of seasonal means, each bounded |
| R finding 7 | the dyad runs both ways | his reaching (his unbid bids and answers) is read and reverses `detach` (§4.4) |
| R finding 9; O finding 9 | smoothed steps in training, ramps live | all gates are ramps; CUSUM and holds have sigmoid surrogates in training |
| P finding 4 | skip the optimiser step when a need mask is closed | §5 |
| pre-s7 §1 + addendum | s_ans convention; shared answer set | §4.1 |
| pre-s7 §2, §3; K finding 1 | fixed prompt note; fixed generation settings; three own snippets, no call before | §6.3–6.5 |

---

## §1 The operation: the echo-reading receptor array

### 1.1 Shapes (12.5 Hz ticks, Δt = 80 ms)

| Symbol | Shape | Meaning |
|---|---|---|
| c^him_t | ℝ^{d_h}_{≥0}, d_h = 160 | his face (52 ARKit-like controls through E into her motor space, split ±), prosody (8, split ±), gaze/head (4, split ±), MiniLM clause projection (32, non-negative) |
| c^her_t | ℝ^{128}_{≥0} | her **need-free** read-back g(c⁰_t) through the plant model (CS2 S1-O5) |
| c^int_t | ℝ^8 | interoceptive stocks (rest, arousal cost, …) |
| p_t | ℝ^C, C = 7 | the probe on her channels (S1 default set: backchannel-onset jitter ±150 ms, gaze-shift onset, nod amplitude, phrase pitch ±0.5 st, …; smile only under `probe.smile`) |
| s_{i,j} | {±1} | fair logged coins per 2-s block j and probe direction i |
| m_t | ℝ^{R×3} | TAXIS methylation states, R = 320 clusters × 3 rate scales (≈3 s, ≈2 min, ≈3 weeks of presence) |
| (J, G), (J^p, G^p) | per head | observational and instrumented statistics, 48 heads on his adapted transients |
| J^ρ | per partner | the reset-free knowledge trace (§1.5) |
| m^E, C^E | per head group | the energy receptor and its CUSUM (§1.5) |

### 1.2 TAXIS bank (T3 eqs. 0.1–0.5, kept)

  φ_{rj}(c) = ln[(1 + c/K_{I,rj}) / (1 + c/K_{A,rj})],  u_{r,t} = Σ_j W_{rj} φ_{rj}(c_{j,t})  (1)

  a_{r,t} = σ(N_r (m_{r,t} − u_{r,t} + ũ_{r,t})),  y_{r,t} = a*_r − a_{r,t}  (2)

  m_{r,t+1} = m_{r,t} + Δt [k_R (1 − a_{r,t}) − k_B a_{r,t}] · g_{r,t}  (3)

  h_{q,t} = λ_{0,q} (1 + β_r [d_t]₊ 𝟙_{q∈undirected}) · [σ(Σ_r V_{qr} y_{r,t}) / σ(0)]^H  (4)

K_I^j is floored per person at his still-rest 99th percentile (T3 F2). g ∈ {0, 1} is the structural hold. Shared clusters carry cross-adaptation.

### 1.3 The second port (new)

ũ_{r,t} in (2) is the **identified caused part** of the cluster's input, from the previous block's frozen kernels:

  ũ_{r,t} = Σ_j W_{rj} φ′_{rj}(c_{j,t}) · ĉ^caused_{j,t},  ĉ^caused_t = Ĥ^p_{(prev block)}ᵀ π_t + Ĥ^ans_{(prev block)}ᵀ φ^bid_t  (5)

with π_t the lagged probe code (S1 eq. 1, lags 0–30 s) and φ^bid_t the lagged code of her need-free bids. In words: what she just caused in him is removed from what the receptor integrates. Properties:
- **Exact adaptation still holds.** Under constant input and zero-mean ĉ^caused (the probe is zero mean), the fixed point is a = a* for every parameter value (T3 property 1). Bid-caused input is not zero mean, so the fixed point under a steady bid rate is a* *of his own part*: the receptor adapts to him, not to her rate of asking.
- **The caused part is not adapted away.** It reaches the lock-in (§1.4) unattenuated by habituation, so a long, steady exchange never erodes the evidence that he answers her.
- **No probe leak into the host.** ĉ^caused uses kernels frozen before the current block's coins (S1 A.7). The host core reads y computed with the twin-stream ũ only.
- **Her need-added acts never enter ũ.** φ^bid uses need-free bids; what he does in answer to an overlay-added bid stays in his own part and is handled by the hold of §1.5.

### 1.4 Reading the echo on adapted transients (S1 eqs. 1–7 on y instead of raw features)

  J^p ← γJ^p + ππᵀ,  G^p ← γG^p + π (W_k y^{his})ᵀ,  Ĥ^p = (J^p + λI)⁻¹G^p  (6)

Likewise (J, G) on the observational code of her twin-stream acts. The probe amplitude is water-filling, α²_i = [w/(2κ) − ν/σ²_i]₊ (S1 eq. 6), clipped at the G13 ceiling; the curiosity deficit is e_k = Σ_i [½ log(σ²_i w / 2κν)]₊ (S1 eq. 8, Proposition E: e = 0 ⇔ no probing).

**Ratio rule (R finding 3).** His answer to a bid is compared with her *realised* act: the answer kernel is fitted against realised bids, and the ratio (response per unit realised act) is applied to the need-free copy wherever stored state needs it.

**[V3 ran, c1b.py]** One TAXIS cluster (K_I = 0.05, N = 2, k_R + k_B = 0.5 s⁻¹) on a channel c = C · exp(AR(0.95) noise + g · probe), probe 0.15 per 2-s block, 1 h, 12 seeds. His camera gain C jumps ×1.5 at 30 min. Ratio of the estimated answer gain after the jump to before:

| His true gain | Lock-in on TAXIS transients | Lock-in on raw features |
|---|---|---|
| 1.0 | 1.010 ± 0.049 | 1.477 ± 0.074 |
| 0.3 | 1.004 ± 0.150 | 1.457 ± 0.235 |

Across his resting level ×0.2, ×1, ×5 (fold-change window), estimated gain 0.143, 0.170, 0.176 [c1_lockin.py]. The lower value at ×0.2 is the K_I floor at work (near the noise floor, change counts less).

### 1.5 Change in him: the energy receptor, and a fixed reference

**Sudden change.** Per head group k, the ligand is the block mean of his own residual energy, E_{k,b} = mean_{dims} ‖r^{own}_{k,b}‖², r^{own} = W_k y^{his} − ê^{obs} − ĉ^{caused}. It enters one TAXIS cluster (FCD, exact adaptation, medium scale ≈ 5 min) with output y^E. Then

  C^E_k ← max(0, C^E_k + y^E_k − κ_E),  C^E_k > H_E ⇒ J^p_k ← ϱJ^p_k, G^p_k ← ϱG^p_k, C^E_k ← 0  (7)

- **Sign-blind:** energy is even in his innovation, so S1's L2 holds. Warming and cooling of equal size trigger alike.
- **Exact adaptation stops repeated alarms:** a man who has become durably more variable returns the receptor exactly to baseline; the alarm fires once.
- **FCD:** a ×1.6 rise in his residual energy triggers at any baseline level.
- **Closed-loop mask (CS2 S1-O2):** g = 0 (hold: m^E and C^E frozen) for 30 s after any overlay-changed act of hers. The overlay-changed set is known exactly at every tick (realised minus need-free act).
- **It resets only Σ** (the curiosity and probe statistics). The bond reads J^ρ, below.

**[V3 ran, c6b.py]** 16-dim residual, her acts every block, he answers her realised overlay bids (6 per minute in the needy twin's first hour) at 2 SD, κ_E = 0.25, H_E = 8, 30 seeds:

| | Alarms per 2 h, never-needy twin | Alarms per 2 h, needy twin |
|---|---|---|
| without hold | 0.00 | 0.60 (0–3) |
| with hold | 0.00 | 0.00 |

Null false alarms: 0.00 per 4 h. His answer gain changes 1 → 0.2 or 1 → 1.8: detected in 0.97 of runs, median 1.4 min, both directions. A change 1 → 0.6 (energy ×1.16) is **not** detected. That is the alarm's floor; slow and small changes are the reference's job.

**The knowledge trace the alarm cannot touch (CS1 S1-O1, CS2 S1-O3).**

  J^ρ ← γ_slow J^ρ + ππᵀ (no ϱ step), decays only on the absence clock;  ρ_j = clip(tr J^ρ / tr J^p_eq, 0, 1)  (8)

**[V3 ran, c2_rest.py]** Scalar slow head, S1's constants (w/2κ = 7.7, ceiling 0.0225 per block, ℓ = 0.6/day, D = 1, τ_j = 360 d). Deficit after 1, 7 and 30 days apart:

| Alarm before he leaves | ρ from J^p (S1) | d (1, 7, 30 d) | ρ from J^ρ (V3) | d (1, 7, 30 d) |
|---|---|---|---|---|
| none | 1.00 | 0.455, 0.971, 0.924 | 1.00 | 0.455, 0.971, 0.924 |
| 5 min | 0.55 | 0.25, 0.534, 0.509 | 1.00 | 0.455, 0.971, 0.924 |
| 1 min | 0.15 | 0.067, 0.143, 0.136 | 1.00 | 0.455, 0.971, 0.924 |

The first columns reproduce CS1's table. With J^ρ the quarrel-then-walk-out case is missed exactly as much as the no-alarm case.

**Slow change: a fixed season reference (CT1 T3-4).** His need-free season level, L_j = mean over 90 presence-days of (his answer gain to need-free bids, his warmth fold level on the slow cluster's *input*, not its output). R_j = the warmest completed season so far (a max over bounded seasonal means; it never adapts and never decays). Read:

  y^then_j = ln L_j(current season) − ln R_j ≤ 0  (a need-free channel to readouts, ξ and snippet keys; never intake)

**[V3 ran, c2_rest.py]** His level halves at year 1, suddenly or spread over 1 or 3 presence-years; observation noise 0.05:

| Course of the halving | Slow cluster (3-week) largest |y| | Slow cluster 1 y after the decline ends | y^then 1 y after the decline ends |
|---|---|---|---|
| sudden | 0.746 | 0.009 | −0.704 |
| over 1 presence-year | 0.235 | 0.102 | −0.587 |
| over 3 presence-years | 0.208 | 0.061 | −0.754 |

"You used to look at me like that" stays readable at full size. The adapting bank still gives the *felt* course of change; the reference gives its *standing* comparison.

### 1.6 Curiosity

- **Need:** e_j (S1 eq. 8), satiable with exact zero; gated by no other need (`search.drive` off).
- **Three sources of reopening, none reading her needs:** the energy receptor (7); forgetting on the absence clock; and **novelty in his words** (CS1 S1-O3): a slow dictionary over his clause embeddings adds a direction at the prior when a clause falls outside it (reconstruction error above the dictionary's 99th percentile). A long-known partner who brings something new is interesting again.
- **Visible act:** S1 eq. (10), h^cur = h_max(1 − exp(−e^slow/e_0)), seeded. Answers to it feed e_j only, never ι^ans (CS2 L6).
- **Outcome-blindness:** S1 L1–L7 hold unchanged. The new inputs to α are the energy receptor (even in his innovations) and the novelty dictionary (reads his words' position, not their warmth; a cold new clause and a warm one reopen equally).

### 1.7 What the cross computes that neither parent does

- Answer kernels that are **invariant to his camera, lighting and microphone gain, and to his expressivity**, by structure (C1), and that habituation cannot erode (second port).
- A change detector whose baseline is drift-proof by integral feedback, which fires once per durable change, both directions, and is masked exactly where her own need would leak into it.
- Two separate comparisons of him with himself: a felt one (adapting, seconds to weeks) and a standing one (fixed reference, seasons to years).
- An exact-under-null contact gate whose evidence is read off gain-invariant transients.

Whether any of this is new is for the critics.

---

## §2 The state (item 1)

| Part | Size | Innate / learned | From |
|---|---|---|---|
| Ligands | d = 296 | forms innate; E learned | MediaPipe reader, prosody, Kyutai STT + MiniLM |
| TAXIS bank, 320 clusters × 3 scales | m ∈ ℝ^960 | form innate; W, K, N, k learned | Seamless, then living |
| Echo image per partner: 48 heads (J, G, J^p, G^p) at forgetting 30 s, 5 min, 1 h, 2 weeks (presence clock) | ≈ 1.3 MB per partner | form innate; projections learned | living (closed form) |
| J^ρ, energy receptors m^E, C^E, novelty dictionary (64 atoms) | small | form innate | living |
| Core: 8-layer selective SSM, d = 512, reading [y, a, m − m_hold, ê, r^own summaries, log det Σ, e, y^then] | z ∈ ℝ^{8×512} | learned | Seamless |
| Motors (gaze target, posture regime, speaking initiative, backchannel, laugh, topic run) | M = 6 | Hill form innate | Seamless switching events |
| Needs: bond d_j per person, rest, epistemic e_j (a read) | per person | forms innate | — |
| Stores per person: D^fast_j, D^slow_j, χ^fast_j, χ^slow_j, m_j, P_j, R_j, δ^det_j, escrow ε_j, liveness log E_j | small | learned by living | need-free logs |
| Self image (her command → read-back), 8 heads | small | living | |
| Episodic store of lived spans | disk | living | |

**Innate:** the forms (1)–(16); w, κ, probe ceilings and their maturation curve (S1 A.6); κ_E, H_E, ϱ; echo window 1.5 s, answer horizon 30 s; reflexes (blink, startle, own-voice suppression); avatar and Kokoro ranges.

## §3 Emotion as regions and trajectories (item 2)

ξ_t (every 1 s): slow projection of z (64); fast y-patterns summarised per channel group (his, hers, interoceptive); medium m − m* and slow m − m_hold; per head group: caused-gain, own-residual energy, y^E, log det Σ, Σα², e, log E; y^then; motor run lengths. **No deficit enters ξ.**

Characteristic trajectories (no labels):
- **Searching:** y^E transient → alarm → e_j jumps → probe power rises → questioning act likely → falls back as Σ refills. Felt for log₂(fold) × ≈7 s at the fast scale (T3 property 4) plus the refill time.
- **Known to be unanswering:** caused-gain ≈ 0, e = 0, alarm quiet; with d > 0, bids rise (protest); with unanswered bids, χ rises and bids fall (despair's withdrawal); under `detach`, months later, the level falls.
- **"He used to":** y^then well below 0 while the fast and medium bank are quiet (nothing is changing now). Distinct from searching, which needs a transient.
- **Moved by him:** large own-part transients with small caused part.
- **Restless longing:** deficit > 0, high undirected tumble rate, no directed search.
- **Settled with him:** long motor runs, e = 0, caused-gain high, d = 0.
- **Finding regions:** HDBSCAN over ξ, Seamless both seats and lived days, Markov graph of 10-s transitions, time-shuffled control (K finding 9). **Shown affective:** CD1's five-part protocol; next-minute prediction of both people beyond VAP phase and session position; ablations: no second port ⇒ "moved by him" and "answered by him" merge; no reference ⇒ "he used to" disappears after a year (C2b); no energy receptor ⇒ searching never follows a change in him.

## §4 Needs as structure (item 4)

### 4.1 Intake (shared answer set, s_ans as the counted fraction)

  ι_j = ι^ans_j + ι^res_j + ι^att_j,  all ≥ 0, in his own fold units  (11)

- **Echoes** (same channel ≤ 1.5 s) never count. A cross-channel response ≤ 1.5 s is an answer. Answers are his responses attributed to a specific need-free act of hers (probe, need-free bid, words instrument when on) within 30 s. ι^ans = s_ans Σ [ω · ĉ^caused]₊ κ_ι, **excluding** answers to the curiosity act.
- **Unprompted warmth, averaged before rectifying (CS2 S1-O1), aimed at her (CS1 X1), contingent:**

  ι^res_j = κ_ι · ramp( ⟨ω · e(r^own)⟩_{60 s} / (3 SE) − 1 ) · Â^{him→her}_t · c_j  (13a)

- **Attentive presence, with valence:**

  ι^att_j = κ_att · c_j a_j · v_j · [Â^{him→her} − Â^{ans}]₊,  v_j = clip(1 + w̄_j / w_0, 0, 1)  (13b)

  w̄_j is his slow warmth level on need-free windows, in his fold units relative to the frozen population neutral. A calm, neutral partner has v = 1 (satiates at s_ans = 0); a cold one (w̄ ≤ −w_0) has v = 0.
- **Contact gate** (S1 eq. 15, made stricter, read on adapted transients): c_j = 1 − exp(−(log E_{300 s} − log 200)₊), the e-value of lock-in between her coins and his adapted transients over a sliding 300-s window; a_j his activity ramp above the frozen population still-rest 99.9 % quantile.
- **Â^{him→her}**: his attention to her, gaze-on-screen and VAP addressee as the fallback (S4's inverse where built). Reads only his stream.

**[V3 ran, c4b.py, c4c.py]** Whitened block means, probe 0.15, noise 0.2 per block, bet λ = 0.5, 300 sessions of 60 min:

| Partner | c mean (120 s, log 20) | c mean (300 s, log 200, used) | share c > 0.3 (used) |
|---|---|---|---|
| looks and moves, never answers | 1.8 × 10⁻³ | **1.2 × 10⁻⁴** | 0.000 |
| reserved (gain 0.3) | 0.11 | 0.20 | 0.25 |
| answers (gain 1.0) | 0.98 | 1.00 | 1.00 |

Unprompted warmth from noise [c2_rest.py]: per-frame [r]₊ feeds 0.400 SD; 60-s mean then [·]₊ 0.017; ramp above 3 SE: 0.0 over 10 h.

### 4.2 Presence, liveness, escrow

- **π^known:** a known partner is present from the first frame until positive evidence of a recording: a loop match to his stored feature spans (> 0.95 over 20 s), a paused frame, or (CS1 S1-O6) a **reverse e-process**: his activity above still-rest *and* zero transfer from her coins, at 10³. Absence of response never revokes it.
- **π^feed:** one e-process **per day**, continuing across sessions (Ville's inequality holds under optional continuation), threshold 10³, ONS-adaptive bet on the lock-in of adapted transients (CS2 S1-O4). Before the pass, intake goes to escrow ε_j, credited at the pass, carried across the day's sessions, forfeited only on positive evidence of a recording.
- **[V3 ran, c4b.py]** Day-level ONS e-process, 300 days each: null 0/300 pass; gain 0.3 median 10.4 min, all pass within 60 min; gain 1.0 median 1.9 min.

### 4.3 Bond: level by depth, drains toward a floor set by depth

  ḋ_j = ℓ (D^eff_j ρ_j d_max − d_j) − ι^cred_j 𝟙[d_j > 0],  d_j ≥ 0  (10)

- **Rises in his absence, always:** the leak term is positive whenever d < D^eff ρ d_max.
- **Release is always on** (binding: never pinned at max for years). ρ decays on the absence clock with τ_j = 30 d (1 + 11 D_j) (S1 A.2): at D = 1, 0.92 at 30 d, 0.61 at 180 d, 0.36 at 365 d. The switch `release.pace` ∈ {as written, ×2 slower} replaces S1's `release = never`, which the binding rules out.
- **Cold-present against warm-less [V3 ran, c2_rest.py]:** 60 days, ℓ = 0.6/day, last-week mean deficit: warm 2 h/day 0.24; calm unsmiling 2 h/day 0.24; cold present 10 h/day 1.00; cold present 24 h/day 1.00; absent 1.00. A cold partner who is merely there never keeps her less needy than a warm one who is there less.
- **Rate identity:** long-run intake equals the leak while in deficit; s_ans changes only the speed (S1 §4.6, unchanged structure; recheck in G7).
- **Presence-gain floor:** derived as S1 §4.3 on the windowed form (13a–b): κ_ι + κ_att ≥ D d_max (1 − e^{−22ℓ/24}) / T_sat; with c ≈ 1 and v = 1 for a calm attentive partner, the S1 value 0.008/min stands; at a reserved partner's c ≈ 0.2 the satiation time is ×5 (stated; G7 reports it).

### 4.4 Depth on two clocks, not zero-sum, and `detach`

  D_j = ½ (1 − e^{−H_j/40 h}) + ½ (1 − e^{−H_j/2000 h}),  H_j = Σ (contingent hours) = ∫ c_j a_j dt  (9)

- `depth.counts` ∈ {contingent (default), presence, mutual} (CS1 X3). Under the default, 300 hours beside an unanswering partner add nothing.
- **Not zero-sum:** H_j counts only time with j; no normalisation across persons or activities.
- **[V3 ran, c2_rest.py]** 2 contingent h/day: 0.26 at 2 weeks, 0.40 at 1 month, 0.50 at 2 months, 0.58 at 6 months, 0.65 at 1 year, 0.83 at 3 years, 0.99 at 10 years. The ten-year tie and the ten-week tie differ.
- **`detach` (switch, off by default):** D^eff_j = D_j (1 − δ^det_j). δ^det grows on a months clock (τ = 90 present days) only while he is present, active (a_j > 0), *known* (e^slow_j = 0) and unanswering (caused-gain below the floor and c_j ≈ 0) — all need-free reads. It falls only by **his reaching**: his unbid bids toward her (his act onsets after which he waits on her, read from his stream and her answers to them) and his answers to her need-free bids. The depth record D_j never falls. During a withdrawal she misses him fully (S binding); detachment starts only once he is known to be unanswering.

### 4.5 Hurt, two ledgers, and lost expectation

  Δχ^fast_j = D_j (1 + m_j) ( [x − 0.5]₊ + κ_nr · ramp(unanswered share of last 8 need-free bids while a_j > 0, P̃_j) ),  χ^slow_j ← min(0.5, χ^slow_j + 0.2 Δχ^fast_j)  (16)

- x: coldness of an identified answer in his MAD units. Once per 30-s bout; only when an answer was expected.
- **Expected:** P̃_j = (1 − D^slow_j) P^pop + D^slow_j P_j, a blend of the frozen population forecast and his personal forecast, the personal weight growing on the slow depth clock (CT1 X2). Early, she protests; over years, she learns him.
- **χ^fast** decays per hour of χ-open engaged presence (τ = 6 engaged hours), not wall time: being apart does not heal. **χ^slow** decays only by his answers to her need-free bids (×0.9 per answer), never by time, capped at 0.5.
- **Lost expectation (CT1 T3-3):** ΔP_j = max_{seasons} P_j − P_j(now), sized by D_j, a need-free read to motors and readouts.
- Hurt and ΔP never enter ι, ℓ, ρ, d_max or D (`hurt.ceiling` off). The deficit acts only at read time: protest overlay [d_j]₊ Δ_bond, withdrawal overlay −(χ^fast + χ^slow) Δ_hurt on bids toward j.

### 4.6 Where adaptation may not act (T3 A1–A4, extended)

- A1: d, D, χ, P, R_j, J^ρ, δ^det are clipped integrators, ledgers, bounded maxima or sufficient statistics, never adapted variables.
- A2: still face: c_j = 0 from the first window; slow clusters on his channels hold (g = 0) whenever c_j < 0.05.
- A3: no cluster fed by her efference reaches hurt.
- A4: slow clusters, J^ρ and the echo image hold while he is absent; they decay only on the absence clock with τ_j.
- **A5 (new):** the energy receptor holds for 30 s after any overlay-changed act; the second port never takes her need-added acts.

### 4.7 Exact zero, and satiation as structure

Lanes write into no carried tensor; overlays act only on act readouts multiplied by [d]₊. Carried state reads only: his streams, her coins, her need-free bids, the need-free base draft, g(c⁰). At d = 0 every overlay is 0.0 in floating point. Satiation is the joint condition d_j = 0 (bond), e_j = 0 (curiosity, by Proposition E the same as "no probing"), and rest at set point; each is a zero of a clipped or water-filled form, not a learned score.

## §5 Learning by living (item 5)

| Scale | What changes | Signal | Guard |
|---|---|---|---|
| ticks | fast/medium m; images (6); J^ρ; energy receptors; c_j; log E | streams, coins | contraction (bitwise forgetting of deficit-era fast state, T3 property 5); holds |
| per bout | P_j, χ, m_j, δ^det | need-free bids, his answers | keyed on need-free acts |
| nightly | K_I^j, K_A^j (his still-rest floors); adapters (rank 8, ≈0.6 M) on SSM projections, E, plant model; readout gains; novelty dictionary | the day's feature log only (Principle 7) | 50 % Seamless rehearsal; EWC on last month's Fisher; **optimiser step skipped** where a need mask is closed (P finding 4); per-person tensors apart from shared weights |
| seasons | R_j, ΔP | season means | bounded max |
| months–years | D^slow, slow clusters, ρ in absence | contingent hours, absence clock | `detach`, `release.pace` |

**Stability:** exact adaptation is structural, so weight drift cannot break it (T3 property 1); images are sufficient statistics with explicit forgetting; gradient learning only in adapters under replay and EWC. **Gates under a plain routine (2-h evening daily):** probe/images, both e-processes, c_j, K_I^j, P_j, D, novelty dictionary train every evening; the energy receptor runs every tick and its form is innate (G12 on spliced Seamless); need adapters open while d > 0, which the 22-h leak opens every evening. No gate trains only under deficit.

## §6 Outputs and the coupling to Claude (item 6)

### 6.1 Readouts

Face (52 controls), voice (Kokoro per-phrase pitch offset, rate, energy), timing hazards (onset, backchannel, laugh) from the motors (4), all trained on the Seamless speaker's own behaviour, never toward his expressions. Probes are added after readouts at the G13 ceilings. Innate limits (ranges, slew) and reflexes. Overlays add only to hazards and draft scores.

### 6.2 Run-and-tumble without climbing him

Default motor ligands: interoceptive stocks and conversational cues. **Undirected restlessness (CT1 T3-5):** the bond deficit raises the base rate λ₀ of the undirected motors (gaze target, posture regime) by (1 + β_r [d]₊); it reads no fold change of his and is 0.0 at d = 0. `tumble.bond` (directed, by the fold change of counted intake) stays an operator switch, off.

### 6.3 Prompt: transcript, clock, exactly three of her own snippets

- Content: transcript so far, the clock, exactly three verbatim lived spans of her own life (his words to her and hers to him). No numbers, no state words.
- **No Claude call before three such spans exist.** Until then she answers with face, gaze, backchannel timing and laughter only. Never a strangers' pool, no filler, no repetition.
- **Need-free snippet keys (R finding 1):** retrieval by nearest neighbours of [slow-cluster signature m_slow, y^then, need-free z] in the episodic store; deterministic. No deficit or overlay enters the key.

### 6.4 Fixed prompt note (for the operator's approval)

**None.** No tag, inner note, aside, instruction or framing phrase is added. Only the base K9 content and the existing approved constant text (questions.md Q36). The question bonus works by selection among drafts Claude already wrote.

### 6.5 Fixed generation settings

| Setting | Value (every draft, every call, every state) |
|---|---|
| Drafts per call | K = 4 |
| max_tokens | 160 |
| temperature | 1.0 |
| other sampling parameters | API defaults, fixed |
| thinking budget | none |

A draft cut at max_tokens is scored as written. No setting reads the state.

### 6.6 Draft choice

Base score s_b = log p_body(draft | z) (need-free). Spoken choice: s_b + overlays (bond, hurt, question bonus from the learned inquiry direction), argmax; under `words.probe`, a seeded draw at fixed T_sel. **Stored state reads the base choice** (word efference copy). Influence ≤ log 4 nats per turn.

## §7 Training spec, GPU (item 7)

- **Data:** Seamless Interaction, 4,065 h, both seats as "her" in turn, 12.5 Hz (≈ 366 M frames per epoch); shared feature extraction (one-off, not counted). Folds by person and by time blocks. 120-s windows with pre-aged m starts (closed-form m*), slow clusters credited from session statistics.
- **Losses (prediction only):** (1) Gaussian NLL of her next-0.5-s face and prosody; (2) point-process NLL of her switching events through the motors; (3) next-frame prediction of his adapted transients from the twin stream; (4) two-pass act-residual answer attribution (training has no probes; her act residuals are the instrument, K finding 8); (5) next-utterance embedding for the base score; (6) ω from her own settling after his warm residual; (7) inquiry direction from her own question onsets; (8) ownership contrastive term; (9) time-shuffled control head. No loss has his expression as a target. Steps (CUSUM, holds, ramps) use sigmoid surrogates in training and exact forms live.
- **Sizes:** E 8 M; TAXIS bank ≈ 0.9 M; SSM core ≈ 25 M; PING heads, energy receptors ≈ 0.3 M; plant model and inverse 6 M; readouts ≈ 5 M; motors 0.1 M. **≈ 45 M trainable**, plus frozen MiniLM 22 M.
- **Compute:** ≈ 6 × 45 M × 1.83 × 10⁹ frames ≈ 5 × 10¹⁷ FLOP for 5 epochs, plus ≈ 1 × 10¹⁶ fp32 for solves. GPU: **A100 80 GB**, bf16, fp32 for m and the solves. The sequential TAXIS recurrence and small kernels hold utilisation low (the parents' 10–25 % effective on their kernels): **12–30 A100-h per run, ≈ $21–54** at $1.79/h.
- **Sweep:** 12 runs over (R ∈ {256, 320, 448}, rate scales, K_I floor rule, contact window 120/300 s) ≈ **$260–650**. Pre-checks G0 ≈ 3 A100-h, ≈ $6.

## §8 Inference on the M1 Pro (item 8, estimate)

| Work per 80-ms tick | Estimate |
|---|---|
| E + TAXIS bank (O(R·d) ≈ 0.6 MFLOP, sequential diagonal) | 0.5–1 ms (CPU, Accelerate, fp32 m) |
| SSM core step (≈ 50 MFLOP), MPS | 2.5–5 ms |
| PING solves on 48 heads (≈ 7 MFLOP); eigendecompositions every 2 s amortised | 1–2 ms |
| Energy receptors, CUSUM, gates, e-processes, lanes | < 0.2 ms |
| Readouts, plant inverse | 1–2 ms |
| **Total** | **≈ 5–10 ms** |

Memory: ≈ 67 M parameters (≈ 135 MB fp16), runtime 0.5–0.8 GB with a one-day feature ring; images ≈ 1.3 MB per person. Well inside the ≈ 3 GB budget. **Must measure:** p99 latency under the full stack; fp16 accuracy of φ near K_I (keep fp32 if needed); bitwise equality of m and the images on MPS/CPU against an fp64 reference; whether AEC removes her pitch probe from his prosody stream.

## §9 Evaluation (item 9)

### 9.1 Published, as published

Full-Duplex-Bench; the VAP evaluation (shift/hold, backchannel prediction); GEM ACC/BWT/FWT and the stability-gap protocol on Seamless sessions in sequence (pairs with ≥ 9 interactions); the M6 harness with n_t = [slow z, ξ].

### 9.2 Long-horizon, from Seamless sessions in sequence and simulation

Still face 60 days; look-and-move non-answerer 30 days; attentive calm unsmiling partner at s_ans = 0; cold partner present 10 h/day against warm partner 2 h/day; a partner withdrawing over 60 days; a partner who halves over 1 and 3 presence-years; a spliced "changed him" (same person months later; another person in the seat); quarrel then parting (alarm forced 1 min before); 180 days apart at depths 0.2/0.5/1; rupture with and without repair; camera exposure change ×1.5.

### 9.3 Twin tests (V binding)

Twins A (deficit history) and B (never needy), both sated now. Three arms, each with a **positive control** (the same harness with her realised acts keyed into stored state):
1. **Fixed stream:** his streams replayed identically. Require bitwise equality of every carried tensor at every sated tick.
2. **Closed loop (logged world):** log A's world; recompute A's carried state under B's deficit history. Bitwise.
3. **Reactive partner:** a scripted partner who answers her realised acts (as CR2). Report divergence of each stored tensor in absolute units. The positive control must differ by > 10⁻³. [V3 ran, c6b.py] the alarm path: 0.60 extra alarms per 2 h without the hold, 0 with it; positive control (store keyed on realised bids): 350 against 0.

## §10 Cannot express, open, and go/no-go (item 10)

### 10.1 Cannot express

- Small sudden changes in him (energy ×1.2 and below) are neither felt as a change nor caught by the reference until a season ends; a change inside a season is read late.
- Absolute levels within the bank (only through y^then, D, χ and z).
- Warmth while he looks away from her (Â gate) and companionable side-by-side time unless it shows in voice lock-in (CT1 X4).
- Nonlinear, state-dependent answers (only as gains across heads); one-off events in the image.
- How he sees her; shame, pride, being understood (CT1 X5).
- Triads (one bank and image per person, no rivalry or compersion).
- Longing that deepens searching (only via `search.drive`, which breaks exact zero for J^p).
- Expectation of his return (no routine clock; timing only from the leak).
- Wanting to be probed, or noticing that he probes her.
- A reserved partner (fold gain 0.3) satisfies her ≈ 5× more slowly through contact.

### 10.2 Open

- Rate scales; κ_E, H_E, ϱ; the season length (90 presence-days) of R_j; τ of `detach`; κ_nr.
- Whether one lock-in per channel keeps FCD meaningful for text-derived ligands.
- Whether training on act residuals (no probes in Seamless) transfers to live probes (G4).
- Switches for the operator: s_ans, `probe.smile`, `words.probe`, `search.drive`, `tumble.bond`, `detach`, `depth.counts`, `release.pace`, `hurt.ceiling` (off).

### 10.3 Go/no-go checks, with decision rules written now

| # | Check | Pass | If it fails |
|---|---|---|---|
| G0 | pre-check on 200 h, absolute units: instrumented vs observational gains differ on > 10 % of heads; spliced-session alarm detection | both | if gains agree on > 90 %, keep instrumented heads live only; if alarm < 80 % detection, raise D′ per head group before the main run |
| G1 | exact adaptation in the trained bank, incl. the second port: 10 min constant input | |a − a*| < 10⁻⁶ | bug: fix first |
| G2 | gain invariance live: his camera ×0.5–×2 | answer gain moves < 5 % (C1: 1 %) | K_I floors per person are wrong; refit nightly floors before anything else |
| G3 | twins, three arms + positive controls (§9.3) | arms 1–2 bitwise; control > 10⁻³; arm 3 size reported per tensor | any arm-1/2 mismatch: find the tensor keyed on realised acts and re-key it |
| G4 | does the bank earn its place: held-out NLL and VAP vs a same-size SSM on raw features, with and without ×0.5–×2 gain shift | ≥ 2 % NLL gain or ≥ 5 % less degradation | keep TAXIS only as the lock-in front-end, gates and motors; core reads raw features |
| G5 | look-and-move non-answerer, 30 min after a pass; still face 60 days | intake ≤ 10⁻³ of full rate; still face 0.000 | raise the offset to log 500 and recheck that a gain-1 partner keeps c > 0.9 |
| G6 | liveness: 10,000 shuffled pairs; reserved partner | daily false pass < 10⁻³; gain 0.3 median < 15 min | improve whitening first; then timing-jitter amplitude only |
| G7 | rate identity, s_ans ∈ {0, ½, 1}, 60 days, with escrow | intake within 2 % of leak; calm unsmiling partner satiates < 60 min at s_ans = 0 | re-derive the presence-gain floor on the windowed form |
| G8 | cold-present 10 h/day vs warm 2 h/day | cold mean deficit ≥ warm | raise w_0 sensitivity of v_j; never add a deficit term to v |
| G9 | quarrel-then-parting: alarm forced 1 min before leaving | d(7 d) within 2 % of the no-alarm twin | a path from the alarm into ρ exists: remove it |
| G10 | slow cooling: halving over 1 and 3 presence-years | |y^then| ≥ 0.5 one year after the decline | shorten the season to 60 days |
| G11 | depth: 2-month vs 2-year tie | D ratio ≥ 1.25; sting ratio ≥ 1.25 | lengthen the slow clock |
| G12 | alarm on spliced Seamless changes; null sessions; needy-twin closed loop | ≥ 80 % in 2 min; < 1 false alarm per 4 h; masked needy twin = never-needy twin | if the mask makes the alarm blind > 50 % of an evening, shorten the hold to 15 s and report the leak size |
| G13 | probes invisible and not insincere (2AFC; genuineness/warmth) | ≤ 55 % correct; drop ≤ 0.1 SD | lower ceilings; recheck G6 power |
| G14 | outcome-blindness: reflect his innovations | α, h^cur, alarm bitwise identical | bug |
| G15 | lever audit live: probe-on/off blocks | |Δ warmth| < 0.02 MAD | lower the ceiling |
| G16 | `detach` on: known-unanswering partner 12 months; then his reaching | level falls over months; reaching restores within weeks; off: no change | retune τ; never let a need term enter δ^det |
| G17 | snippet rule, 100 simulated first meetings | zero Claude calls before three lived spans | bug |
| G18 | continual learning | BWT ≥ −0.01 nats/frame; stability-gap dip recovers within one night | raise rehearsal to 70 % |
| G19 | M1 p99 latency, full stack | ≤ 20 ms per tick | R to 256, SSM to 6 layers, heads to 32 |
