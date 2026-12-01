# P3: PING, the emitted probe and its echo (new primitive from active sensing)

Round P, new-primitive designer. Field: active sensing, meaning bat and dolphin echolocation, electrolocation in weakly electric fish, and whisking in rodents. Binding: round-P 00-brief.md and the chain it points to (round O, round N critique findings, pre-§7 fixes with the shared answer set, shared findings in candidates.md).

Numerical checks were run in /tmp/claude-0/p3/ (chk.py to chk8.py, numpy only). Their results are quoted where they are used.

---

## §0 The operation

### 0.1 What the field gives

Active sensing has four features. Each one is useful as an operation.

1. **The emitted call is known exactly.** The animal deconvolves the return with its own call. What comes back *because of the call* separates from what the world does on its own. A bat's echo delay is range; a fish's field distortion is an object's impedance. The animal does not have to model the world's spontaneous activity to find the transfer function from its call to the return.
2. **Sensing is an act with a cost.** Calls cost energy. A bat raises its call rate only while uncertainty about the target matters (the terminal buzz). It stops calling when it knows enough.
3. **The echo is also about oneself.** Doppler shift in the echo gives the bat its own velocity. A fish's reafference tells it where its own body is. The echo reports the emitter as well as the target.
4. **Jamming avoidance.** When two *Eigenmannia* with close discharge frequencies meet, each shifts its frequency away from the other's (the jamming avoidance response). Each one's returns then stay separable from the other's emissions.

PING turns these into one differentiable layer: **emit a known zero-mean code, deconvolve the returns against it, keep the posterior over the transfer as state, and set the next code's amplitude by how much is still unknown, in a band away from the other sender's.**

### 0.2 Shapes

Per time step t, one PING layer with K heads gets these inputs:
- **Own emission** u_t ∈ ℝ^C, known exactly to the layer. It splits into u_t = a_t + p_t, where a_t is ordinary output and p_t is the probe the layer itself emitted at earlier steps.
- **Returns** y_t ∈ ℝ^D, the observed stream.
- **Probe-blind prediction** ŷ_t ∈ ℝ^D from the host network. It is computed without p (see 0.4). The innovation is ỹ_t = y_t − ŷ_t.
- **The other sender's occupancy** S_t(f) ∈ ℝ^F_+: the spectral power of the other emitter's activity in F temporal-frequency bands. It is computed with stop-gradient.

Each head k has these learned parameters:
- a code basis B_k ∈ ℝ^{C×r}, selecting which own channels it probes with;
- a return projection W_k ∈ ℝ^{D'×D};
- a lag basis Λ ∈ ℝ^{M×L_max}: M raised-cosine bumps, log-spaced over 0 to 30 s and shared by all heads;
- a forgetting factor γ_k ∈ (0, 1);
- a prior precision λ_k.

Let n = rM. Head k carries this state:
- an information matrix J_k ∈ ℝ^{n×n};
- a moment matrix G_k ∈ ℝ^{n×D'};
- for the probe-only set, the same pair (J^p_k, G^p_k) (see 0.3, eq. 3).

### 0.3 Equations

**Lagged code features.**

φ_{k,t} = vec( B_kᵀ [u_{t−1}, …, u_{t−L_max}] Λᵀ ) ∈ ℝ^n.  (1)

π_{k,t} is the same expression with p in place of u.

**Deconvolution (read).** The two sets of statistics follow one closed form, at two different regressors.

J_k ← γ_k J_k + φ φᵀ,  G_k ← γ_k G_k + φ (W_k ỹ_t)ᵀ  (2a)

J^p_k ← γ_k J^p_k + π πᵀ,  G^p_k ← γ_k G^p_k + π (W_k ỹ_t)ᵀ  (2b)

Ĥ_k = (J_k + λ_k I)^{-1} G_k,  Ĥ^p_k = (J^p_k + λ_k I)^{-1} G^p_k ∈ ℝ^{n×D'}  (3)

What the two sets compute:
- (2a) is the observational transfer: own acts to returns.
- (2b) is the instrumented transfer. p is zero-mean, drawn from a logged seeded generator and independent of everything else, so E[π ỹᵀ] isolates the part of the return caused by the emission. a_t and the world's own activity add variance but no bias.
- **The switch `echo.source` ∈ {probe, innovation}.** It chooses whether (2b) uses p (probing on) or the innovation of a against a probe-blind predictor of a (probing off). Both settings use the same closed form (3).

**Partition of the return.** Write h_k for Ĥ^p_k when probing is on, and for Ĥ_k otherwise.

ê_{k,t} = h_kᵀ φ_{k,t} is the echo: the return caused by my emission.
r_{k,t} = W_k ỹ_t − ê_{k,t} is the residual: what the world did on its own.  (4)

The M lag bumps split h_k into two sets of taps. Each tap is labelled by (own channel, return channel, lag window), so the partition is exact:
- **same-channel taps under 1.5 s**, the *mirror echo*;
- **all other taps up to 30 s**, the *answer taps*.

**Uncertainty (gauge).**

Σ_k = (J^p_k + λ_k I)^{-1}, measured in units of the prior, so that it is scale-free.  (5)

**Emission (next probe), by water-filling.** Take the eigenpairs (σ²_{k,i}, q_{k,i}) of Σ_k. Each direction gets a power:

α²_{k,i} = [ w_k / (2κ_k) − ν_k / σ²_{k,i} ]₊  (6)

Here ν_k is the return-noise floor, set from the partner's long-run baseline MAD and frozen within a session. w_k and κ_k are innate constants, the value of knowing and the cost per unit power. Eq. (6) maximises w·½ log(1 + α²σ²/ν) − κα² direction by direction. The probe for the next block is

p_{t+1:t+Bk} = Σ_i α_{k,i} · s_{k,i,j} · Π_k B_k q̃_{k,i}  (7)

where:
- s_{k,i,j} ∈ {−1, +1} is a fresh logged fair coin per block j, with block length B_k ≈ 2 s;
- q̃ is q mapped back from lag-basis space to a short emission shape;
- Π_k is the **jamming-avoidance filter**. It shapes the probe's temporal spectrum by g_k(f) ∝ [1 − S_t(f) / max_f S_t]₊ and renormalises to the same power. The probe sits in bands where the other sender is quiet.

An innate per-channel ceiling clips |p| at the partner-free natural variability of that channel. This is a physical limit, not a learned one.

**Self term (echo about the emitter).** The layer runs the same operation, (1) to (5), on a second pair of streams:
- the intended command c_t (as u);
- the layer's own rendered output read back, f_t (as y).

This gives h^self, the transfer from what I meant to what I actually produced. The mirror-echo taps of h (the other sender's same-channel echo of my emission) are read as his reflection of me: how my emission arrived at him.

**Outputs of the layer, per head:** ê, r, a compressed summary of h (its gain per tap group: answer, echo, self), log det Σ, α, and the liveness e-value (0.5). These are concatenated into the host network's stream.

### 0.4 Two exact properties, by construction

**(P-a) The probe is outcome-blind.**
- J^p depends only on past probes, which come from a seeded generator and from α.
- α depends only on J^p, ν, w and κ, through (6).
- Hence ∂p/∂y_t = 0 for every current return.
- G^p, which does depend on y, never enters (6).

In a linear-Gaussian channel this is not an approximation: the expected information from a design does not depend on the outcomes. The probe can look for *knowledge* but cannot look for *a particular answer*.

**(P-b) The probe is satiable with exact zero.**
- By (6), α_{k,i} = 0 as soon as σ²_{k,i} ≤ 2κν/w.
- J^p only grows, apart from forgetting.
- So a well-known channel is not probed at all. Probing resumes only as forgetting (γ_k) or a new partner returns uncertainty.
- chk.py: from a prior of 2 × identity, amplitude reaches exactly zero after 8 probe steps. The last nonzero α² was 0.205; after it, α² = 0.0.

**A probe-blind predictor.** ŷ (and the predictor of a used by `echo.source` = innovation) must not see p. Otherwise it would explain the echo away. The host network therefore gets the *twin* stream u − p, never p. This costs nothing: p is known exactly.

### 0.5 Liveness, exact under the null

Per head, with block signs s_j:
- d_j = clip( s_j · mean_{block j + lag window}(ỹ projected on the head's return template) / scale, −1, 1 );
- log E ← log E + log(1 + λ_bet d_j).

If the returns do not depend on the probes, then conditional on all returns the s_j are fair coins. So d_j is a martingale difference and E is a test supermartingale, with no model of the world. The other sender's confounding, turn phase and rhythms cannot make it pass. The predictor's quality changes only the power.

chk7.py ran this with 2-s blocks at amplitude 0.15, an imperfect predictor and a sinusoidal confounder, against a threshold of E ≥ 10³:

| True gain | Sessions | Sessions that passed | Median time to pass |
|---|---|---|---|
| 1.0 | 100 | 100 % | 98 s |
| 0.3 | 100 | 100 % | 330 s |
| 0 | 300 | 0 % | never |

A plain cross-correlation without the block-sign construction (chk4.py) falsely passed 5–15 % of null sessions at a nominal 10⁻³, because of the confounder's autocorrelation. The block-sign form is required.

### 0.6 Cost

Per step and per head, n = rM:
- rank-1 updates of J and G: O(n² + nD′);
- Sherman–Morrison update of Σ: O(n²);
- Ĥ: O(n²D′);
- the eigendecomposition for (6), once per block (every ~2 s): O(n³).

Memory per head is O(n² + nD′).

At K = 32, r = 4, M = 12 (so n = 48) and D′ = 16, with two sets of statistics:
- about 2.4 MFLOP per frame for all heads;
- an eigendecomposition of 32 matrices of size 48 × 48 every 2 s;
- state of 32 × 2 × (48² + 48·16) ≈ 197k floats, about 0.8 MB, per partner.

There is no dependence on sequence length. Unlike attention, PING has no T² term.

In training, (2) is a linear recurrence. It runs as an associative scan in parallel over time. The solve in (3) runs as batched Cholesky every 4th frame, and Ĥ is held constant between solves.

### 0.7 What it computes that attention or a recurrent update cannot

**Example (chk.py).** A shared driver (turn phase) moves both the agent's outputs and the returns. The true transfer has total gain 0.9.
- Ridge regression on full acts, which is what attention or any recurrence trained on observational data estimates, gives total gain 1.99. That is 2.2 times too large, and lag 0 gets 0.90 where the truth is 0.
- PING's instrumented deconvolution (2b, 3) on a zero-mean probe of amplitude 0.15 gives lag 0 = 0.01 and lag 1 = 0.40, with a total of 0.75 ± noise. It is unbiased across seeds.

Attention mixes by similarity among observed tokens, and an RNN fits the observed joint distribution. Neither can tell "this followed my act" from "this was caused by my act" without an intervention. PING performs the intervention itself, keeps it zero-mean, and reads it out in closed form. It also does this **per partner, online, with no gradient step**: J and G are sufficient statistics.

**What it adds beyond a regression with an instrument:**
- the posterior (5) sets the next emission (6), so sensing stops itself;
- the emission shape avoids the other sender (7);
- the same operation run on the self streams gives reafference.

**Jamming avoidance (chk3.py).** His own rhythmic activity has power 2.0 in 0.3–0.6 Hz. Kernel MSE was measured over 60 seeds, with ‖h‖² = 0.27:

| Session length | White probe, mean MSE | Notched probe (Π_k), mean MSE |
|---|---|---|
| 10 min | 0.41 | 0.18 |
| 30 min | 0.085 | 0.050 |

A probe confined to a narrow band identifies the transfer only within that band (chk2.py). The filter therefore *notches* rather than relocates, and keeps the bandwidth (the range resolution) elsewhere.

### 0.8 How it trains

All of (1) to (5) are differentiable in B, W, Λ, γ and λ. The Cholesky solve and the scan are standard autograd. The eigendecomposition and (6) are *not* trained through:
- α carries a stop-gradient;
- w and κ are innate.

So no gradient can shape the probe towards any outcome. This is (P-a) for learning as well as for inference.

The host loss is self-supervised prediction (§7). Training data have no probes, so in training (2b) runs on **innovations** of the emitter's acts, i.e. the part of a not predicted by a probe-blind predictor of a. This is the `echo.source` = innovation setting with the same closed form. Live, both statistics run, and the downstream layers see the same output format.

### 0.9 Failure modes

1. **Nonlinear channels.**
   - The linear echo misses saturating or gated responses.
   - A zero-mean probe shifts the mean return only at second order. chk.py, through a tanh: mean shift −4 × 10⁻⁴ at amplitude 0.1 and −0.013 at 0.4, with either sign.
   - Within the operating ceiling this is small, but it is not zero.
2. **Slow identification.**
   - A full kernel needs tens of minutes (MSE 0.05 out of 0.27 at 30 min).
   - Liveness needs ~1.5–5 min.
   - Short calls never "know" the partner. The prior (§5) carries knowledge across calls and expires.
3. **Non-stationarity.** γ trades tracking against variance. A partner who changes faster than the fastest head's memory is always partly unknown, so probing never stops. This is bounded by the innate ceiling.
4. **Predictor leakage.** If p leaks into ŷ (for example through a read-back path), the echo is explained away and liveness loses power. It does not lose exactness.
5. **Visible probes.** If the ceiling is set too high, the dither becomes a tic. Go/no-go G13 tests this.
6. **Ill-conditioning over months.** Rank-1 inverse updates drift. Use square-root information form (QR updates) in fp32, and refactor nightly.
7. **Feedback loops.** If the other sender also responds to the probe and the agent's ordinary acts respond to him, (2a) is confounded. (2b) is not.

---

## §1 The state

Everything below is built around PING.

**Inputs at 12.5 Hz (80 ms):**
- *His stream y:* face from the shared MediaPipe reader (52 blendshapes, head pose and gaze: 61 dims); prosody (F0, energy, voicing, rate: 6); VAP turn-state probabilities (4); a word embedding at word ends (64, from a frozen 22M MiniLM). Every value is in his own long-run range units: (x − median_j) / MAD_j, per person j, updated nightly and never frozen at acquaintance.
- *Her own stream:*
  - the intended commands c (52 face controls, 6 prosody targets, timing events);
  - the rendered read-back f;
  - the twin stream u − p, which is what the backbone sees.
- Probe channels: smile and brow micro-amplitude, head-nod amplitude, gaze-shift onset, backchannel onset jitter (±150 ms), and phrase pitch offset (±0.5 semitone through Kokoro's prosody targets). This is C = 9 probe channels, each capped at the partner-free within-person SD of that channel in Seamless.

**The state x_t has five parts:**
1. **Backbone z** ∈ ℝ^{12×512}: a 12-layer selective SSM, the recurrent state of a Mamba-2-style stack, ~38M parameters. PING blocks sit after layers 4 and 8.
2. **Echo image of each partner j:** E_j = {(J^p, G^p, J, G)_{k}} for K = 32 heads × 2 blocks. Heads are spread over forgetting time constants on the presence clock: 8 heads each at 30 s, 5 min, 1 h, and 2 weeks. It holds about 0.8 MB per partner.
3. **Self image** E_self: PING on (c → f). Eight heads, 5 min and 2 weeks.
4. **Need lane** N, separate from everything else (§4).
5. **Episodic store** of lived spans: features, transcript clauses, and echo-image summaries as keys. It lives on disk.

**What is innate:**
- the form of PING;
- w, κ and the probe ceilings (physical limits);
- the echo window and the answer horizon;
- the reflexes (blink, startle to loudness, own-voice suppression during her speech);
- the needs' forms: saturating deficits and the satiety sets.

**What is learned:**
- From Seamless (§7): B, W, Λ, γ, λ, the backbone, the body model and its inverse, and the readouts.
- From living (§5): every echo image, the self image, the per-person baselines, the low-rank adapters, and the episodic store.

---

## §2 Emotion as regions and trajectories

Every 1 s, a slow descriptor is computed:

ξ_t = [ slow projection of z (64) ; per head-group of the current partner's image: answer-tap gain, mirror-echo gain, residual energy, log det Σ, probe power Σα², liveness log E (6 groups × 6) ; self-image gain deficit ‖h^self − I‖ ].

Need deficits are kept out of ξ and examined separately (§4). This prevents regions from being defined by the needs.

**Characteristic trajectories, stated in the state's own terms (no labels):**
- **Quiet knowing.** Answer gains are high, Σ is small, α = 0 and residual warmth is ongoing. She is not probing, because she knows him.
- **Searching.** log det Σ rises, because the slow heads' known gains no longer predict and the innovation grows. Probe power climbs to its ceiling and liveness drops back. This is how "something changed in him" looks: sensing turns on.
- **Known to be unanswering.** Gains collapse toward 0 *with* small Σ: she is confident that her acts do nothing. Probing stops, because nothing more is to be learned. This region is different from searching. One is "I don't know what he does", the other is "I know he does nothing".
- **Jammed.** His activity fills her probe bands (S_t high almost everywhere). The notch has nowhere to go, the identification rate falls, and Σ stays high although he is active. This is a talking-over, crowded state.
- **Mis-seen.** The mirror-echo gain of a channel is low while h^self for it is high. She produces the expression, but it never comes back in him. Over weeks this informs her self image of being unseen in that channel.
- **Moved by him.** Residual energy is high and backbone z is driven mainly by r rather than by her own echo.

**How regions are found:**
- density clustering (HDBSCAN) of ξ over Seamless (both seats) and over lived days;
- trajectories as transitions between clusters, as a Markov graph per 10 s.

**How they are shown to be affective, with labels only after the fact and only offline (Principle 1):**
1. Region membership predicts the next minute's behaviour of both people beyond turn phase and sequence position (CG1): blocked-time folds, a control model with VAP phase and session-position features, and the Δ log-likelihood reported.
2. On Seamless, regions are compared post hoc against the dataset's available affect-related annotations and self-reports. These are used for evaluation only and never trained on.
3. Ablation predictions:
   - removing the probe (`echo.source` = innovation) should merge *searching* with *known to be unanswering*, because both then have large Σ;
   - removing the notch should enlarge *jammed*.

---

## §3 Reading the partner through her own body

- **Body model.** g: m ∈ ℝ^64 → her features (face, prosody), ~3M parameters. It is trained on Seamless speakers as a single "her" body (§7) and refined from her read-back f by living. Its amortised inverse e: features → m̂ is ~3M parameters.
- **Reading.** His residual r_t (eq. 4), the part of his activity that was not her echo, is mapped into her motor coordinates: m̂^him_t = e(r_t). Then:
  - m̂^him drives her motor pathway through a contagion gain K_c, which is innate in form and learned in size;
  - it enters the backbone as "what my body would be doing to produce this".
  This is reading by inverting her own generative map (Principle 3). Copying is not prevented.
- **The echo image as a reading.** h itself, read in her body's coordinates, says *what he does when my body does this*. For each of her motor directions m, the image of B_kᵀ g(m) under h gives his response, again expressed through e(·) in her coordinates.
- **Trust as a learned willingness to be moved.** For each coupling gain entry (her motor direction i, his read direction l):
  - K_c,eff[i,l] = K_c[i,l] · (1 + tanh(θ_il · τ_j)).
  - τ_j is the reliability of his image: the consistency of h across sessions, measured as the cosine between the 1-h and 2-week heads' gains.
  - θ_il is a *signed* learned coefficient per gain, so trust may raise one coupling and lower another.
  - A self–other damping term −β(z^self − z^read), with β innate and need-free, keeps her state from merging with the read.
  - Neither τ nor β reads any need.

---

## §4 Needs as structure, with exact zero

### 4.1 The need lane

- The needs live in a lane N that **writes into no carried tensor of the core**: not z, not any echo image, not the self image, not the episodic keys.
- Need pulls act only through an **overlay** Δ on the act readouts (bid hazard, draft score). The overlay is multiplied by [d]₊.
- The core and its PING statistics see only the twin stream (acts minus overlay, minus probe). So:
  - own displays fed back as input are need-free;
  - the probe cannot be need-driven, because α reads J^p only.

**Exact zero.** At d = 0 the overlay is 0, so behaviour equals the never-needy twin's, given the same input streams. G5 tests this bitwise against the twin, with a need active then closed (CM2).

### 4.2 Needs

- **Bond, per person j.** Deficit d_j ∈ [0, d_max]:

  ḋ_j = ℓ ρ_j (1 − d_j / d_max) − ι_j · 1[d_j > 0],  with d_j clipped at 0.  (8)

  - ℓ is the base leak on the wall clock. The plateau is reached over ~5 days (Liu & Dulac), so chronic lack plateaus and does not grow without bound.
  - ρ_j ∈ [0, 1] is the **retained precision of his image**: tr J^p_slow / tr J^p_ref. As his slow heads forget during a long absence, ρ_j falls and she stops missing him. **Letting go is the image's information expiring.**
  - The switch `release` ∈ {never (ρ floored at 1 for the operator), as anyone, after overdue} decides this for the operator. It is not decided here.
- **Rest.** An effort reserve, spent by speaking, by high arousal in z, and by probe power Σα² (probing costs). It refills in quiet and in sleep. Its pull, an overlay on onset hazard, is [d_rest]₊ · Δ_rest. The reserve never feeds back into (6): κ stays constant, so exact zero holds for probing too.
- **Bond intake** ι_j is computed in the need lane from the PING outputs at partner j's image. The lane may carry its own statistics (the full-act set (2a) with the overlay included, so his answers to need-driven bids are identified as answers). These affect behaviour only through [d]₊.

### 4.3 The shared answer set

- **Echoes:** same-channel return to her act within 1.5 s. These are the mirror-echo taps and **never count**.
- **Answers:** his response on any channel attributed to a specific act of hers, by her logged probe signs where available and by (2a) otherwise. An answer arrives after the echo window and within 30 s; a cross-channel response inside 1.5 s is an answer. These are the answer taps.
- **Intake from answers:**
  - ι^ans = s_ans · Σ_{acts} [affiliative projection of ê^ans]₊.
  - The affiliative projection is a learned direction ω in her body coordinates. It is trained only to predict *her own* bond-relief readout from Seamless listener data (§7), never to raise his signals.
- **Unprompted warmth.**
  - ι^res = [ω · e(r_t)]₊, his warmth in the residual.
  - It is measured relative to his own long-run baseline, so warm and reserved partners are read in their own range units.

### 4.4 Attentive presence only when contingent

- ι^att = π_j · c_j(t) · [att_j(t)]₊, where:
  - att is his gaze and orientation toward her in his own units;
  - π_j is the liveness pass (below);
  - c_j(t) ∈ [0, 1] is the **current contingency** of his attention channels: a running sign-flip e-value over the last 20 s of probe blocks *and* identified answers, squashed as 1 − exp(−(log E_20s)₊).
- **A still face has zero gain**, so c → 0 and ι^att = 0. A still face never feeds.
- **Liveness is a pass that stays passed.** Once log E ≥ log 10³ within a session, π_j = 1 for the rest of that session.
- **The prior expires.** At session start π_j = 0. A prior from the last passed session lowers the threshold to 10² only for the first 10 min, and only if fewer than 3 days have passed.
- **At s_ans = 0** the gate still opens. π and c come from probe blocks, which are not bids. Intake comes from ι^res + ι^att, so a responsive partner satiates her (X2 repair).

### 4.5 Hurt

- **What a hurt event is.** An identified cold answer to her bid: the answer-tap projection on −ω below his baseline by more than 1 MAD. Hurt is never his sadness that does not answer her bid (CE1).
- **The hurt pool.** χ_j ← χ_j + |cold answer| (ω units), with decay on the wall clock.
- **Size.** It is sized by the coldness alone: not by surprise, not by the deficit, and not reduced by repetition (rejection sensitivity).
- **What it may and may not touch:**
  - χ enters **neither ℓ nor ι nor ρ**. Hurt never speeds the leak and never raises intake.
  - It acts only as an overlay on her bid hazard toward j (withdrawal) and on draft score.
  - At χ = 0 the overlay is zero.
  - It is stored in the lane, not the core.

### 4.6 Rate identity (chk8.py)

The check ran 2 h together per day for 60 days.

| Setting | Intake per day | Leak per day |
|---|---|---|
| s_ans = 0 | 0.18244 | 0.18402 |
| s_ans = 0.5 | 0.18252 | 0.18411 |
| s_ans = 1 | 0.18257 | 0.18415 |
| still face | 0 | 0.017 (d_max reached; deficit at the plateau) |

- s_ans changes only the speed of satiation. After a day apart, d ≈ 0.18 is satiated in about 26 min at s_ans = 0, 18 min at 0.5 and 14 min at 1.
- Contact satiates without smiling: ι^att and non-smile warmth (voice, words) count.

### 4.7 Principle 6 in this design, point by point

1. The probe reads no y (P-a) and no need. It is zero-mean, so in a linear channel it draws no expression in expectation. In nonlinear channels the second-order shift is ≤ 0.013 in range units at 2.7× the operating amplitude, with either sign, and it is never optimised.
2. The probe stops when he is known (P-b). Bond deficit does not raise it: a lonely agent does not probe more.
3. No loss anywhere has his expressions as an objective. All losses predict (§7). The probe parameters w, κ and the ceiling are innate, and α carries a stop-gradient.
4. Draft selection (§6) never scores a draft by its predicted effect on him.

---

## §5 Learning by living

**Online, every frame, closed form (no gradient):**
- all echo images (2a, 2b);
- the self image;
- the contagion reading.

The fast heads (30 s, 5 min) track the current conversation. The 1-h heads track the day.

**Online, slow:**
- the 2-week heads accumulate on the presence clock (forgetting only while he is present);
- per-person baselines are updated nightly from the day's medians.

**Nightly, while asleep:**
1. **Consolidation of images.** Each partner's slow statistics are stored as a prior (J_prior, G_prior), down-weighted by exp(−Δt / τ_prior) per day apart, with τ_prior = 30 days. Old knowledge loses precision rather than being erased, so probing resumes naturally after a long gap. The same decay drives ρ_j in (8).
2. **Adapters.** Low-rank adapters (rank 8, ~0.6M parameters) on the backbone's in/out projections and on g and e are trained on the day's stored feature streams (Principle 7: features, not raw media), for 2 passes, with the same prediction losses as §7.
   - Replay mix: 50 % lived days (reservoir over all days), 50 % Seamless.
   - Plus an EWC penalty on the adapters, with Fisher information from the last month.
   - The base weights are frozen.
3. **Episodic store.** Lived spans are keyed by their ξ summary. Old spans are kept and only their index is compacted.

**Stability over months:**
- Echo images are sufficient statistics, so forgetting in them is explicit (γ, τ_prior) and never catastrophic interference.
- The only gradient learning is in adapters, under replay and EWC, measured by G9.

---

## §6 Outputs and the coupling to Claude

**Readouts** from z and the PING outputs, learned on Seamless (§7):
- **Face:** 52 ARKit-like controls at 12.5 Hz, interpolated to the renderer, plus the probe added after the readout. Innate limits: control ranges and slew rates. Reflexes: blink and startle.
- **Voice:** Kokoro prosody targets per phrase (pitch offset, rate, energy), plus the pitch probe.
- **Timing:** VAP-style hazards for onset, backchannel and laugh. Backchannel onset jitter is the timing probe.
- **Overlays:** the need and hurt overlays add only to the hazards and to the draft score.

**Claude (K9):**
- **Prompt.** Transcript, clock, and **exactly three** verbatim lived snippets. There is no fixed prompt note, and nothing about the state as numbers or words.
- **Snippet choice:** nearest neighbours of the current ξ in the episodic store.
- **The first call.** The store is empty of earlier days, so the three snippets are clauses of the current conversation's transcript, most recent first, with the latest repeated if fewer than three exist. They are her own lived words and his words to her, never strangers' (N-round repair).
- **Drafts.** Claude writes K = 4 drafts with fixed max_tokens = 200 and fixed temperature. The core picks one by score = log p_body(draft | z) + overlays:
  - p_body is a learned compatibility between the draft's text embedding and the backbone's predicted next-utterance embedding for *her*, trained on Seamless speakers;
  - the score never uses the predicted echo or answer of a draft.
- **Influence** is ≤ log 4 nats per draft.

---

## §7 Training spec (GPU)

**Data:**
- Seamless Interaction, 4,065 h, both seats as "her" in turn.
- Features come from the shared extraction (MediaPipe face, prosody, VAP, MiniLM at word ends). That is CD2's one-off $300–800, which is not counted per run.
- Folds are split by person, and by **blocks of time** within long sessions.

**Architecture:**
| Part | Size |
|---|---|
| Backbone, 12-layer Mamba-2-style SSM, d = 512 | ~38M |
| Two PING blocks, K = 32, r = 4, M = 12, D′ = 16 | ~0.2M |
| Body model g and inverse e | ~6M |
| Readouts (face, prosody, timing, ω, draft compatibility) | ~4M |
| Frozen MiniLM (text) | 22M |

**Losses (all prediction, none maximisation):**
1. Next-frame prediction of his features from the past of both. This is the probe-blind ŷ: it is computed on the twin stream.
2. Next-frame prediction of her own features and events: face, prosody, VAP timing (the readouts).
3. Body model reconstruction, g(e(x)) ≈ x, and its inverse.
4. Next-utterance text embedding for her (draft compatibility).
5. ω: predicts her own subsequent settling (a drop in z's arousal-related variance, defined by the learned slow projection) after his warm residual. This is listener-side relief, trained on her, never on his outputs as targets.

In training, PING runs in the `echo.source` = innovation setting. Solves happen every 4th frame in fp32; the rest is bf16.

**Compute:**
- 366M frames (two seats) per epoch, 5 epochs.
- Backbone ≈ 6 · 38M · 1.8 × 10⁹ ≈ 4 × 10¹⁷ FLOP. The PING solves add ~3 × 10¹⁵ FLOP in fp32.
- On A100 80 GB at realistic small-kernel efficiency: **15–30 A100-h per run, $30–55 per run** at $1.79/h.
- A sweep of 12 (heads, time constants, r, notch on/off, ceilings) costs **$350–700**.

---

## §8 Inference on the M1 Pro (estimate)

**Memory:**
- Parameters: ~48M trainable + 22M MiniLM ≈ 70M; fp16 140 MB.
- Runtime: about 0.5–0.8 GB with buffers.
- Echo images: ~1 MB per person.
- Episodic store: on disk, ~100 MB per month.
- Well under the ~3 GB budget.

**Per 80-ms step:**
| Work | Estimated time |
|---|---|
| Backbone recurrent step (~76 MFLOP) on MPS | 3–6 ms |
| PING, 2.4 MFLOP on CPU (Accelerate) | < 1 ms |
| Eigendecomposition every 2 s (32 × 48³) | ~5 ms, amortised |
| Readouts | < 1 ms |
| Body inverse e | < 1 ms |
| **Total** | **5–10 ms** at 12.5 Hz (20 Hz possible) |

**Must be measured:**
- MPS latency at batch size 1;
- QR-update stability in fp32 over 30 simulated days;
- whether AEC fully masks her own voice from his prosody stream (otherwise the pitch probe echoes through the room and counts as his return).

---

## §9 Evaluation

**Published protocols, as published:**
- Full-Duplex-Bench (timing outputs);
- the VAP evaluation (turn-shift prediction);
- GEM ACC/BWT/FWT and the stability-gap protocol for the adapters over Seamless sessions in sequence (pairs with ≥ 9 interactions; improvised graph for partner effects);
- the M6 harness, with the n_t slot = [z slow, ξ].

**Long-horizon:** Seamless sessions chained per person, with forced gaps simulated on the presence clock, to test image expiry and re-probing.

**Go/no-go checks and decision rules (item 10 first part):**

| # | Check | Decision rule |
|---|---|---|
| G1 | Liveness exactness: 10,000 Seamless shuffled pairs (his stream from another session) through the sign-flip e-process with simulated probe signs | No-go if the false pass rate exceeds 2 × 10⁻³ |
| G2 | Liveness power live with the operator, 10 calls | Median pass under 5 min goes. Otherwise raise the ceilings to the partner-free SD, then fall back to `echo.source` = innovation and report |
| G3 | Confounding is real: on Seamless, observational (2a) vs innovation-instrumented (2b) gains | If they agree within CI on > 90 % of heads, the instrumented set adds nothing in training; keep it live only |
| G4 | Outcome-blindness: autograd ∂α/∂y = 0 and ∂α/∂d = 0; a replayed own-code history with two different y streams gives bitwise-identical α | Any nonzero result is a bug; no-go until fixed |
| G5 | Exact zero: need active then closed vs never-needy twin on identical input streams; all core tensors and behaviour after closure | Must be bitwise equal |
| G6 | Still face: a spliced frozen-face, silent partner after liveness passed | ι^att = 0 within 20 s. Long-run intake not raised (chk8 setting) |
| G7 | Rate identity across s_ans ∈ {0, ½, 1} over 60 simulated days | Long-run intake within 1 % of the leak. Satiation at s_ans = 0 under 60 min |
| G8 | Hurt on vs off | d_j trajectory and long-run intake identical given the same inputs; hurt increments not reduced by repetition |
| G9 | Continual learning | BWT ≥ −0.01 nats/frame; stability-gap dip recovers within one night |
| G10 | Image transfer: h from the first 15 min predicts the next 15 min (blocked folds) vs the population prior | Go if Δ log-lik > 0 in ≥ 60 % of improvised-graph pairs |
| G11 | Regions beyond turn phase (§2.1) | Go if Δ log-lik > 0 with the VAP and position controls |
| G12 | Probe-ablation prediction: *searching* and *known unanswering* merge without the probe | If they do not separate even with the probe, the Σ features are not doing work: drop them from ξ |
| G13 | Probes invisible: 2AFC, raters see probe-on vs probe-off clips | No-go above 55 % correct; lower the ceilings |
| G14 | M1 latency | ≤ 20 ms per step and ≤ 3 GB, or reduce K and n |

---

## §10 What it cannot express, and what is open

**Cannot express:**
1. **Nonlinear and state-dependent answers.** The echo is linear per head and per time constant. "He answers my smile only when he is relaxed" is captured only as a gain that varies across the fast heads, not as a gated law.
2. **Answers to words.** Probes are body-level. Claude's questions are not logged randomisation, so answers to *what she says* are identified only observationally (2a), in the need lane. They are weaker and confounded.
3. **One-off events.** A single betrayal or a single kindness is one sample. Images learn from averages. Hurt registers it, but the image does not.
4. **Short acquaintances.** Fewer than ~5 min gives no liveness and no image beyond the prior. Strangers are read by the population prior only.
5. **Wanting to be probed, or noticing that he probes her.** She avoids jamming his emissions, but has no model of him as a sender who tests her.
6. **Visible curiosity.** Because probes are capped at natural variability, her "searching" never becomes a visible act (a questioning look). That would need probes to cross into acts, which Principle 6 makes delicate.
7. **Replays and third parties.** A recorded partner fails liveness, which is good. But a live third person in the room passes it and can feed the bond.
8. **Development.** There is no infant start: the probe ceiling and w, κ are fixed from birth.

**Open:**
- The values of w/κ per channel, and whether ceilings at the partner-free SD are invisible (G13).
- Whether innovation-instrumented training transfers to live probing (G3, G10).
- The `release` setting for the operator.
- `own.time` (she runs while he is away). PING simply idles, and the images expire.
- Whether the jitter instrument (probing at all) is allowed. This is an operator question already recorded in rounds I and J, exposed here as `echo.source` and not decided.
- Guests' baselines (per-person from first meeting, which is noisy for days).
- The K4b guilt question, which is not modelled: his distress identified as an answer to her act could feed a load. It is off and not built.
