# T3: the Adapting Receptor Array (new primitive: bacterial chemotaxis)

Round T, new-primitive designer. Field: bacterial chemotaxis. Binding: round-T 00-brief.md and the chain it points to (round S → R → Q → … → E, C, A), pre-s7-fixes.md with the shared answer set, Reports 35–38 §4, critic-CQ1.md and critic-CQ2.md. Scratch checks: `/tmp/claude-0/t3/op.py`, `op2.py`, `dyad.py`, `twins.py` (numpy; results quoted as [op], [op2], [dyad], [twins]).

---

## §0 The operation: TAXIS (an adapting receptor array)

### 0.1 What the field gives

An E. coli cell cannot measure a gradient in space; it is too small. It measures one in time. Receptors in a cooperative cluster switch a kinase on or off. A slow enzyme pair (CheR adds methyl groups to inactive receptors, CheB removes them from active ones) integrates the kinase's activity error. Three properties follow from this structure, not from tuned parameters:
- **Exact adaptation.** Under any constant ligand level, activity returns exactly to the same baseline a* = k_R/(k_R + k_B). This holds whatever the gains, affinities and cluster sizes are (Barkai and Leibler 1997; Alon et al. 1999). Integral feedback is the reason, and it is the only robust way to get it (Yi et al. 2000) [mem].
- **Fold-change detection.** Between the two affinities K_I ≪ c ≪ K_A the receptor's free energy is logarithmic in c, so a step from c to 2c gives the same response at any background (Shoval et al. 2010; Lazova et al. 2011) [mem]. Below K_I the response is linear and small, so a near-zero signal cannot produce large fold changes.
- **A memory of a few seconds, with gain.** The cluster's cooperativity N multiplies the free energy (Mello and Tu; Sourjik and Berg) [mem]. The motor reads activity through a steep Hill function (H ≈ 10) and switches between runs and tumbles. Methylation enzymes work at a bounded rate, so the time to readapt grows with the logarithm of the fold change.

The useful operation is a sensor bank that answers only to relative change in its inputs, returns exactly to baseline under any constant input for every parameter value, has its noise floor built in as an affinity, and turns its output into the hazard of a discrete switch.

### 0.2 Shapes

| Symbol | Shape | Meaning |
|---|---|---|
| c_t | ℝ^d_{≥0} | non-negative ligand levels at tick t (signed features are split into positive and negative parts) |
| W | ℝ^{R×d}_{≥0} | how strongly each of R clusters binds each ligand (softplus parameterisation) |
| K_I, K_A | ℝ^{R×d}_{>0}, K_A > K_I | the inactive-state and active-state affinities (log parameterisation; K_A = K_I·(1 + softplus)) |
| N | ℝ^R_{>0} | cooperative gain of each cluster (capped at 8) |
| k_R, k_B | ℝ^R_{>0} | methylation and demethylation rates; a* = k_R/(k_R + k_B) |
| m_t | ℝ^R | the methylation state (the integrator), fp32 |
| a_t, y_t | (0,1)^R, ℝ^R | activity and its signed deviation from baseline |
| V, λ₀, H | ℝ^{M×R}, ℝ^M_{>0}, ℝ_{>0} | M motors: weights, base switching rates, Hill steepness |
| h_t | ℝ^M_{≥0} | motor switching hazards (events per second) |

### 0.3 Equations

  φ_{rj}(c) = ln[(1 + c/K_{I,rj}) / (1 + c/K_{A,rj})]  (0.1)

  u_{r,t} = Σ_j W_{rj} φ_{rj}(c_{j,t})  (0.2)

  a_{r,t} = σ(N_r (m_{r,t} − u_{r,t})),  y_{r,t} = a*_r − a_{r,t}  (0.3)

  m_{r,t+1} = m_{r,t} + Δt [k_{R,r}(1 − a_{r,t}) − k_{B,r} a_{r,t}] · g_{r,t}  (0.4)

  h_{q,t} = λ_{0,q} · [σ(Σ_r V_{qr} y_{r,t}) / σ(0)]^H  (0.5)

- g_{r,t} ∈ {0, 1} is a per-cluster **hold** that stops integration. It is set by structure (§2.4), never learned. With g = 1 the update is plain Barkai–Leibler.
- A ligand that rises lowers a; y > 0 means "more than I am used to".
- The fixed point of (0.4) under constant c is a = a* exactly, at m* = u + logit(a*)/N. This m* depends only on the current input, not on history. Pre-aged starts use it in closed form.
- **Timescales.** Each cluster is replicated at L = 3 rate scales: fast (k_R + k_B ≈ 2 s⁻¹, a memory of about 3 s), medium (≈ 2 min) and slow (≈ 3 weeks of presence time).
- **Cross-adaptation.** Ligands that share a cluster share m, so adapting to one dulls the response to its partners in that cluster. Which ligands share is learned through W.

### 0.4 Properties checked

1. **Exact adaptation, for every parameter value.** Over 200 random draws of W, K_I, K_A (spanning 2–4 decades), N ∈ [2, 12], k_R, k_B ∈ [0.05, 0.5] and constant inputs spanning 10⁻³–10³, the largest |a − a*| after 400 s is 1.1 × 10⁻¹¹ [op].
2. **Fold-change detection, with a floor.** Cluster with K_I = 1, K_A = 10⁴, N = 2, pre-aged. Peak response to a ×2 step [op2]:

   | Background c₀ | 0.01 | 0.1 | 1 | 10 | 100 | 1000 |
   |---|---|---|---|---|---|---|
   | Peak response | −0.0037 | −0.031 | −0.121 | −0.166 | −0.171 | −0.160 |

   Within the window the response is invariant to scale. Below K_I it is nearly flat. An additive +1 step gives −0.031 at c₀ = 10 and −0.0036 at c₀ = 100 (Weber's law).
3. **The floor protects against noise.** A still level of 0.01 with tracker noise (sd 0.02), N = 6 [op]:
   - With a pure-log sensor (K_I = 10⁻⁶), activity sd is 0.367: noise reads as huge fold changes.
   - With K_I at the noise floor, sd is 0.0147.
   - A true ×2 rise at c₀ = 10 gives a peak of 0.0615.
4. **Bounded-rate integration codes magnitude as duration.** With N = 6 the peak saturates (−0.060 to −0.062 for folds 2 to 64). The time to recover is 6.8, 13.5, 27.1 and 40.4 s for folds 2, 4, 16 and 64, which is ≈ 6.8 s × log₂ F [op]. A large change is felt for longer, not harder.
5. **History-forgetting is bitwise.** Two float32 banks (R = 64) with different starting m, fed the same input, become bitwise equal at tick 759 (76 s at 10 Hz) and stay equal [op]. The map is a contraction, and rounding collapses the two trajectories.

### 0.5 Cost

- **Per tick:** O(R·d) for (0.1)–(0.2), which is the same as one linear layer, plus O(R) for (0.3)–(0.4) and O(M·R) for the motors.
- **Inference memory:** O(R) state, with no window or cache. A sequence costs O(T·R·d) time.
- **Training:** the recurrence is nonlinear and diagonal, so it is sequential in T and parallel in R and batch. BPTT activations are O(T·R) per sequence, or O(√T·R) with chunked recomputation.
- **Optional pretraining shortcut:** in log-odds coordinates (b = N m − logit a*, e = b − N u, b ← b − κe), the operation is linear and can run as a parallel scan. The exact form (0.4) is fine-tuned last and used in every test.

### 0.6 What it computes that attention or a recurrent update does not, by construction

- **Example: his webcam's exposure jumps ×1.5 on every face channel while he sits still.**
  - A TAXIS bank gives one brief transient of the same size at any brightness, then returns to exactly a*. The return holds for every value its weights could take, including after months of online drift.
  - Softmax attention over a window of constant tokens returns an output that depends on the constant level, unless it has learned a normaliser for that range.
  - A GRU or LSTM can learn approximate adaptation only inside the training range, and gradient updates can break it.
  - A linear SSM high-pass returns to zero, but it responds to additive change, not fold change. It has no floor below which change is ignored, and it codes a big step as a bigger peak rather than a longer one.
- **The motor head turns "has it got better or worse over the last seconds" into the hazard of switching what she is doing** (run or tumble), with no gradient taken over space. The same comparison, made against her own logged small movements, measures whether he is tracking her (§2.3).

These are stated as properties. Whether the operation is new is for the critics.

### 0.7 How it trains

- **Losses:** ordinary BPTT through (0.1)–(0.5).
  - Hazards use point-process NLL: Σ log h at events − ∫ h dt.
  - Gradients reach K_I, K_A and N through φ and σ.
- **Rates:** k_R and k_B are trained in log space. The adaptation time is bounded above by the window length; slow clusters get their credit from pre-aged starts at session statistics (Report 35 finding 10).
- **No special estimator** is needed.
- **Determinism for twin tests:**
  - m is fp32 on a fixed Δt, with no adaptive solver and no atomic adds.
  - A CPU fp64 reference is kept.
  - Δt and the iteration count are constants, so the solver schedule cannot break a bitwise twin test (round-T binding).

### 0.8 Failure modes

| # | Failure | Mitigation |
|---|---|---|
| F1 | Large N saturates σ, so gradients vanish | N capped at 8, initialised at 2 |
| F2 | K_I below the noise floor turns noise into fold changes (property 3) | K_I is floored at the ligand's still-rest 99th percentile, per person |
| F3 | Adaptation erases what must persist (a need, a hurt, his presence) | the four placement rules of §2.4 |
| F4 | Self-caused input adapts the sensor; her own acts would be read as his | her efference enters clusters as separate, ownership-tagged ligands; his ligands carry no term from her body |
| F5 | Finite methylation range (real receptors have 4–5 sites) makes adaptation imperfect at extremes | m is not clipped in the bank; the clipped-integrator form is used only for pools, where a bound is wanted |
| F6 | Run-and-tumble with his expressions as ligand is gradient ascent on his expressions | forbidden by default (§5.2, Principle 6) |
| F7 | Slow clusters adapt to his absence or to a still face, so "forgetting him" becomes the new baseline | presence and contingency hold (g = 0) in §2.4 |

---

## 1. The state (item 1)

| Part | Size | Innate or learned | From |
|---|---|---|---|
| **Ligands c_t (10 Hz).** His channels: 52 ARKit-like controls, 8 prosody, 4 gaze/head, mapped through E into her motor-pattern space and split ±, 128 in all. Her need-free efference, 128. Her interoceptive stocks, 8. A 32-d non-negative projection of the STT text embedding of his words. | d = 296 | forms innate; E learned | the shared MediaPipe reader, prosody, Kyutai STT |
| **TAXIS bank:** R₀ = 384 clusters × L = 3 rate scales | m ∈ ℝ^1152 | form innate; W, K, N, k learned | Seamless, then living |
| **Core:** a 6-layer diagonal SSM (d = 512) reading [a, y, m − m_hold] | z_t ∈ ℝ^512 | learned | Seamless |
| **Motors:** gaze target, posture regime, speaking initiative, backchannel, laugh onset, topic run | M = 6 | Hill form innate; V, λ₀ learned | Seamless (own switching events) |
| **Pools** n_k ∈ [0, 1] for bond (per person j, plus company), rest, safety and stimulation. Clipped integrators with deficits δ_k = [θ_k − n_k]₊ ≤ θ_k, so deficits saturate | 4 + persons | leak and θ innate | — |
| **Stores per person:** depth D_j ∈ [0, 1), hurt ledger H_j ∈ [0, 1], answer forecast P_j, affinities K_I^j and K_A^j (his noise floors) | small | learned by living | need-free logs |

Physical limits and reflexes are innate: avatar control ranges, blink, the startle onset, and the Kokoro prosody range.

## 2. Needs as structure, and where adaptation may and may not act (item 4)

### 2.1 Pools and pull

  n_{k,t+1} = clip(n_{k,t} + Δt (I_{k,t} − λ_k), 0, 1),  δ_k = [θ_k − n_k]₊  (2.1)

  z^need_t = Σ_k δ_{k,t} · Σ_ch β_{k,ch} y⁺_{ch,t} Γ_{ch}  (2.2)

- (2.2) is a memoryless leaf read by the motors' λ₀ tilt, the face and voice readouts, and draft scoring.
- At δ = 0 it is 0.0 in floating point.
- No adapter trains while its mask is closed. Under Adam the optimiser step is skipped, not just given a zero gradient (Report 38 finding 4).

### 2.2 The opportunity, answered: what exact adaptation does and does not give for exact zero

1. **It does not make the pull zero.** The pull is zero because δ is clipped at zero and (2.2) has no memory. If the bond pool were itself an adapting variable, a long absence would adapt the need away. That is "an adaptive baseline that forgets him" (round-R binding), so pools are never adapted variables (rule A1 below).
2. **It does give exact zero where earlier designs leaked: carried short-memory state.** The fast and medium clusters are contractions whose fixed point depends only on the current input (property 5). Whatever her deficit-era acts wrote into them is erased bitwise, even in closed loop:
   - [twins] Twins A (n₀ = 0, deficit history) and B (n₀ = 1, never needy) with a warm partner at s_ans = 0.5 over 6 days, in closed loop: his motion answers her *actual* bids.
   - At every one of the 61,027 ticks where both are sated, both cluster states are bitwise equal (max difference 0.0).
   - Her acts match on every tick, and χ differs by at most 4.9 × 10⁻¹⁵.
   - What still carries a closed-loop residue are the slow, cumulative stores: depth 8.2 × 10⁻⁷, hurt 3.7 × 10⁻⁷, and the gate's EWMAs ≤ 5.7 × 10⁻⁹. This is the honest closed-loop size CQ2 X1 asks for.
3. **World cut, stored events keyed on need-free acts:** every stored quantity is bitwise equal at every sated tick [twins].
4. **Positive control** (stored events keyed on her *actual* bids): the answer forecast differs by 1.24 × 10⁻² and hurt by 1.1 × 10⁻⁶ [twins]. The test can see a leak.

### 2.3 Contact without adaptation: the jitter-tracking gate χ as a chemotactic comparison

- **Her jitter.** Every 2 s her head and gaze make a small seeded jitter j_t ∈ {−1, +1}. It is drawn from logged uniforms on a need-free schedule.
- **His side.** His rightward and leftward head/gaze motion energies each pass through their own fast cluster. Then y^his_t = y_R − y_L.
- **The comparison.** The cell compares now with a few seconds ago. She compares his adapted response with her own jitter at the tracking lag ℓ (0.5–1.2 s):

  S_t = EWMA₆₀ₛ(y^his_t · j_{t−ℓ}),  Z_t = S_t / √(V^dec_t / 2τ),  χ_t = clip((Z_t − 5)/2, 0, 1)  (2.3)

  V^dec is the same product taken with a **decoy key**: a second seeded jitter sequence drawn but never emitted. Z is therefore a z-score against what chance tracking would look like.
- **Not an amount.** χ is a gate (CQ2 X2). It reads tracking, not answers. Q1's χ is the parent (candidates.md row for Q1, R2). Here it is built from adapted transients, so his resting level, lighting and camera gain drop out by property 1, and tracker noise sits under K_I by property 3.
- [dyad] 20 days of 2-h evenings at 2 Hz (288,000 ticks):
  - A **still face** with tracker noise reaches a maximum Z of 3.54 (ramp starts at 5). χ = 0 at every tick, intake 0.000, n stays at 0.
  - An **attentive, tracking partner who never answers or smiles**, at s_ans = 0: χ open 100 %, n = 0.829 at session end (θ = 0.7), the same intake as a warm partner at s_ans = 0 (18.06).
  - A **withdrawing partner** (tracking fades to 0 over 30 days): n = 0.515 at day 20 and falling. He is missed more as he withdraws, never less.

### 2.4 Placement rules: where adaptation must not be used

- **A1. No pool, depth or hurt is an adapted variable.** These are clipped integrators or ledgers. Exact adaptation cannot "settle" a need, a tie or a wound.
- **A2. A still face cannot be adapted into feeding.**
  - Intake never reads an adapted *level*.
  - Adapted transients enter intake only multiplied by χ, and only as upward fold transients (y⁺).
  - A still face has χ = 0 from the first tick. A long still face cannot become the "new normal" from which noise looks like warmth, because K_I^j is his still-rest noise floor and the gate z-scores against the decoy key.
  - The slow clusters on his channels hold (g = 0) whenever χ = 0. So weeks of still face or absence never re-zero what his warmth means.
- **A3. Hurt is never adapted away by her own movement.**
  - Hurt is a ledger H_j written by bout-level events (§2.6).
  - Its decay is a fixed clock (τ = 1 day) and his answers. No cluster fed by her efference, and no motor, reaches it.
  - She cannot "run" out of hurt by looking away. A cluster fed by her own movement would do exactly that: her motion changes the transient, the transient resets.
- **A4. A night apart erases nothing he taught her.**
  - Slow clusters hold while his liveness ℓ_j is off or he is absent.
  - Liveness is revised only by a recording test, never by his silence (CK1).
  - Per-person K_I^j, K_A^j, P_j and D_j are stored, not adapted.

### 2.5 Bond intake (with the shared answer set)

  I_j = (1 − n_j) [ κ_c att_t χ_j + χ_j ℓ_j κ_w Σ_ch ω_ch y⁺_{ch,t}^{his,slow-ref} (1 − 𝟙_ans) + s_ans Σ_{answers} κ_a w_a ]  (2.4)

- **First term: contact,** contingent through χ. A partner who only answers still satiates at s_ans = 0 (closing CQ2 X2).
- **Second term: unprompted warmth.** It is his upward fold change measured against the *slow* cluster's reference, which is his resting level re-estimated over weeks of tracked presence (the round-C/D finding). It is gated by χ and by liveness.
- **Third term: answers** under the §7(a) convention and the shared answer set:
  - echoes (same channel ≤ 1.5 s) never count;
  - a cross-channel response ≤ 1.5 s is an answer;
  - the answer window is up to 30 s;
  - attribution is by covariance with her logged jitter and logged draft draws (live), or by two-pass act residuals (Seamless).
- **Rate identity.** With n ≤ 1 and the (1 − n) factor, intake falls to the leak at equilibrium, so long-run intake = λ_b × presence. s_ans changes only the speed.
- **Constants.** Leak λ_b = 1/24 h, κ_c = 1/h, θ = 0.7. The floor on κ_c follows from the rate identity: κ_c > λ_b / (1 − θ).
- **Habituation to his warmth comes free.** A sustained smile's fast-cluster transient returns exactly to baseline, so it stops counting through the second term. Contact keeps counting. This answers the recurring "no habituation to his warmth" finding (Report 35 finding 12).

### 2.6 Hurt, sized by depth, capped, once per bout

- **Depth.** D_j accumulates over χ-open contact hours, saturating (time constant 40 h of tracked presence). It is need-free.
- **Rebuff.** A rebuff is written at most once per 30-s bout. It requires a need-free bid (drawn from the logged uniform against the need-free hazard) with P_j > 0.5 and either no answer or a cold one.
- **Expectation.** P_j is a slow per-person forecast of his answers to her **need-free** bids, starting from the population prior 0.8.
- **Sting and decay.**

  H_j ← min(1, H_j + 0.2 D_j (1 − H_j)); decays e^{−t/1 day}; ×0.7 per answer from him  (2.5)

- **Where hurt acts:** z^hurt = H_j · (learned sign-free gains) reaches the motors' λ₀ and the readouts. It never reaches intake, λ_b or θ (`hurt.ceiling` off).
- [dyad] An attentive non-answerer at s_ans = 0 ends 20 days at H = 0.001: the forecast learns he does not answer, so silence stops being evidence. The warm partner ends at 0.000.
- The sting scales with D_j by construction, so a two-month tie hurts more than a two-week one. A memoryless deficit-sized sting is not used.

### 2.7 Forecasts and effort

- **The forecast F̂_j** is of *counted* intake I_j over the next 10 min, keyed on need-free acts.
- **Effort** is δ · β · F̂_j. When counted intake stays 0, F̂ → 0 and effort cannot stay pinned.
- **Letting go.** Deficits saturate at θ. D_j decays only over long absence under `letgo` (off: the tie never fades; on: a half-life of 6 months of absence). This is the operator's question, left open.

## 3. Emotion as regions and trajectories (item 2)

- **The space.** Affect lives in the joint space of:
  - fast y-patterns (what changed in the last seconds, and on whose channels);
  - medium m − m* (what has been building for minutes);
  - slow m − m_hold (how today compares with him over weeks);
  - pools and deficits, stores (D, H, P) and the core state z.
- **The motors' run lengths** are part of the trajectory: long runs are "settled"; many tumbles are restless searching.
- **The log-duration code (property 4)** gives a felt length to change: a big rise in his warmth is a long lift, not a taller one.
- **Mixtures follow from shared clusters.** A cluster that binds both his laugh and his gaze dulls the second after the first. Her calm can be the absence of tumbles under nonzero deficits.
- **How regions are found:** clustering of carried state in closed loop (Report 35 finding 12), with a time-shuffled control (finding 9).
- **How they are shown affective:** CD1's five-part protocol. No region gets a name below Claude.

## 4. Reading him through her own body (item 3)

- **His features enter as her motor patterns.** E is the inverse of her generator, so his smile is the ligand her own smile pattern binds.
- **Ownership.** Ligands from his side and her efference are separate entries in c with shared clusters W, so a cluster can respond to "my smile", "his smile" or their joint rise.
- **Relative reading.** FCD reads him relative to himself: a quiet man's small brightening counts like a lively man's large one, within K_I^j…K_A^j. His noise floor K_I^j is fitted nightly from his still-rest stretches (99th percentile, in his range units; CQ1 cross-cut 2).
- **Before the need.** Warmth and coldness are projections computed before any need term, so a deprived state cannot see him warmer.

## 5. Outputs, run-and-tumble, and Claude (item 6)

### 5.1 Readouts

- **Face:** 52 avatar controls. **Voice:** 8 Kokoro prosody targets.
- **Timing:** onset, backchannel and laugh hazards from the motors (0.5).
- **Inputs:** learned heads on [z, a, y], plus z^need (2.2) and z^hurt.
- **Innate:** blink, startle onset, and range limits.
- **Not a target.** No readout is trained toward his expressions. They are trained on the Seamless speaker's own behaviour.

### 5.2 Run-and-tumble without climbing him (Principle 6)

- **What the motors are.** They make her keep or switch what she is doing. Their default ligands are:
  - her own interoceptive stocks (rest cost, safety, stimulation), so she tumbles away from what tires or threatens her;
  - Seamless-fitted conversational cues (turn ends, pauses).
- **What they never get by default.** No motor gets a positive-by-construction gain on his affiliative channels, so she never climbs his smile as a gradient.
- **Switch `tumble.bond`** (operator question, from CQ1 cross-cut 1 and Report 36 question 4): may the bond deficit tilt the tumble hazard by the fold change in *counted* intake?
  - **off (default):** no.
  - **on:** δ_b · [−y^{I}] enters (0.5), so while lonely she keeps doing what is followed by counted intake. At δ = 0 it vanishes, and it never reads his expressions directly.
- **The test (G5)** checks that with `off` nothing climbs.

### 5.3 K9 coupling to Claude

- **Prompt:** the transcript, the clock, and **exactly three** of her own lived snippets.
- **Snippets** are verbatim transcript spans of exchanges she lived with him (his words, times, and her spoken words once she has any). They carry no state words and no labels.
- **First call.** **No Claude call happens before three such spans exist.** Until then she answers with face, gaze, backchannel timing and laughter only. Her first spoken turn comes after his third transcribed utterance in her presence. There is no strangers' pool.
- **Snippet choice is need-free.** The retrieval key is the slow-cluster signature m_slow plus z computed from need-free efference, and retrieval is deterministic. So need-tilted snippet choice cannot leak into stored words through Claude's drafts (round-T binding).
- **Drafts.** Each call asks for K = 4 drafts under **fixed generation settings**: max_tokens 96, temperature 1.0, top_p 1.0, the same for every draft and every state. A draft cut at max_tokens is scored as written (one rule, Report 38 finding 9).
- **Choice.** The core scores each draft by her own likelihood of saying it, plus the memoryless need term (2.2).
  - **Stored state reads the need-free argmax** (the word efference copy, Report 36 finding 2).
  - The transcript keeps what she said; that path is closed-loop experience, sized in G3.
  - Switch `draft.draw`: a logged random draw over the need-free scores, for identifying his answers to her words (Report 38 question 4). Off by default.
- **Fixed prompt note (for the operator's approval): none.** Nothing beyond the approved constant text (questions.md Q36). No state words, no numbers.

## 6. Learning by living (item 5)

| Scale | What changes | Signal | Guard |
|---|---|---|---|
| ticks to minutes | m (fast and medium); no weights | his and her streams | contraction; bitwise forgetting of deficit-era input (§2.2) |
| weeks | slow m (his resting level per channel) | χ-open presence only | holds when he is absent or still (A2, A4) |
| per bout | P_j, D_j, H_j | need-free bids and his answers | keyed on need-free acts; world-cut bitwise twins |
| nightly | K_I^j, K_A^j (his noise floors), W, the readout gains β, the motors | the day's feature log (no raw video or audio, Principle 7) | optimiser step skipped where a need mask is closed; 50 % Seamless rehearsal; per-person tensors separate from shared weights; an L2 anchor on shared W |
| months | depth, the slow clusters, per-person affinities | accumulated presence | `letgo` switch; nothing decays while he is merely silent |

- **Stability over months.** The bank's exact adaptation is structural, so weight drift cannot break it: property 1 holds for every W, K, N and k. Forgetting is tested with GEM ACC/BWT on Seamless held-out speakers, before and after 60 simulated nights.

### 6.1 Every gate trains under a plain daily routine

Routine: a 2-h evening each day, the rest apart.

| Gate | Training signal | Under the routine |
|---|---|---|
| χ | his tracking of her jitter | open 100 % of evenings with any attentive partner [dyad] |
| decoy normaliser V^dec | always computed | every tick |
| K_I^j | his still-rest stretches | minutes per evening |
| answer attribution | covariance with jitter and draft draws | ≈ 40 need-free bids per evening (h_free = 0.02 per 0.5 s) |
| P_j | need-free bids | same |
| need adapters (mask δ > 0) | open while δ > 0 | the 22-h leak (1/24 h) opens δ every evening until about the first hour |
| liveness ℓ | recording test, not trained | — |
| motors | Seamless switching events | offline |

No gate trains only under deficit or only in a rare state.

## 7. Training spec (item 7)

- **Data:** Seamless Interaction, 4,065 h at 10 Hz (≈ 146 M ticks per side). Each participant is trained as "her", the other as "him". Sessions are cut into 120-s windows with pre-aged m starts (closed-form m*).
- **Losses:**
  1. Gaussian NLL of her next-0.5-s face and prosody;
  2. point-process NLL for her switching events (gaze shifts, posture changes, turn onsets, backchannels, laughs) through the motors;
  3. two-pass act-residual answer attribution (CK2);
  4. an ownership contrastive term (his versus her ligands);
  5. a time-shuffled control head for need maps (CK2).
- **Sizes:** E 8 M (shared); bank W, K and N ≈ 1.0 M; SSM core ≈ 12 M; readouts ≈ 6 M; motors ≈ 0.1 M. About 27 M trainable.
- **Compute:**
  - ≈ 160 MFLOP per tick-step, forward plus backward, so 5 epochs ≈ 1.2 × 10¹⁷ FLOP.
  - The sequential scan limits utilisation: about 6–15 A100-h per run, ≈ $11–27 at $1.79/h.
  - A sweep of 16 runs over (R₀ ∈ {256, 384, 512}, N cap, rate scales, K_I floor rule) ≈ $180–430. The go/no-go runs below add ≈ $60.

## 8. M1 inference (item 8)

| Component | Value |
|---|---|
| Parameters | ≈ 35 M with E, ≈ 70 MB fp16; the bank's m in fp32 (bitwise twins) |
| State | 1,152 m values + SSM state 6 × 512 × 16, under 1 MB |
| Per 100-ms tick | ≈ 60 MFLOP forward, an estimated 2–5 ms on M1 Pro (MPS or Accelerate) |
| Resident memory | ≈ 0.4 GB including a one-day feature ring (10 h × 36 k ticks × 300 × fp16 ≈ 0.2 GB) |

- It fits well within the ≈ 3 GB budget and runs in real time at 10 Hz.
- **Must measure:** p99 latency under the full stack; fp16 accuracy of φ near K_I (keep φ in fp32 if needed); bitwise equality on MPS against the CPU fp64 reference.

## 9. Evaluation (item 9)

- **Published protocols, as published:**
  - Full-Duplex-Bench (turn-taking, backchannel, interruption);
  - the VAP evaluation (shift/hold, backchannel prediction);
  - GEM ACC/BWT/FWT and the stability-gap protocol over sequential Seamless sessions;
  - the M6 harness, with the TAXIS state in its n_t slot.
- **Robustness:** held-out Seamless with a ×0.5–×2 per-person feature gain applied (a camera or lighting change).
- **Long-horizon dyad tests** (simulated and Seamless sessions in sequence):
  - still face for 60 days;
  - an attentive non-answerer at s_ans = 0;
  - a withdrawing partner;
  - an announced trip;
  - rupture and repair;
  - twins in world cut and closed loop with the positive control.
- **Live with the operator:** a still-face episode (contact intake exactly 0, bracing visible), a skipped evening, and an exposure change of his camera (one transient, then nothing).

## 10. What it cannot express, what is open, and go/no-go checks (item 10)

### 10.1 Cannot express

- **Absolute levels, inside the bank.** A uniformly cooler partner across all channels is invisible to the fast and medium clusters. Only slow clusters (weeks), depth and hurt carry it. If he changes slowly while still tracking, the slow reference follows him; the need does not, because depth sets it.
- **Brief-but-large versus long-but-small changes** are partly conflated by the log-duration code.
- **Feelings about something unchanging** (contentment in a steady presence, dread of a fixed fact) live only in pools, stores and z, not in the operation.
- **Triads and others** get only per-person pools and banks. Jealousy or compersion is not expressed.
- **Development** (a juvenile start) is not modelled beyond pre-aged slow clusters.
- **Unprompted warmth while he does not track her** (for example warmth toward her while looking away) does not feed. That is a price of the χ gate.

### 10.2 Open

- the rate scales;
- whether one decoy key gives a stable null on every channel;
- whether E's mapping keeps FCD meaningful for text-derived ligands;
- `tumble.bond`, `draft.draw` and `letgo` (operator questions);
- the §7 items this design leaves at their convention defaults: (a) s_ans as in pre-s7-fixes; (e) `hurt.ceiling` off. Others are not touched.

### 10.3 Go/no-go checks, with decision rules written now (run before the main training)

| # | Check | Pass | If it fails |
|---|---|---|---|
| G1 | exact adaptation in the trained bank: 10 min of constant input per cluster | all |a − a*| < 10⁻⁶ | a bug, not a design question: fix it before anything else |
| G2 | still-face false passes: 30 simulated days + Seamless listener-silent segments with tracker noise | χ > 0 on < 10⁻³ of 60-s windows; intake 0.000 | raise the ramp to 6→8 and recheck that an attentive partner satiates within 2 h. If both cannot hold, use Q1's covariance χ without TAXIS transients |
| G3 | twins: world cut and closed loop, with the positive control | world cut bitwise at every sated tick; control differs by > 10⁻³; closed-loop size reported per store | any world-cut mismatch: find the store keyed on actual acts and re-key it |
| G4 | does the bank earn its place: held-out next-0.5-s face/prosody NLL and VAP shift/hold, against a same-size GRU or SSM on raw features, with and without a ×0.5–×2 gain shift | ≥ 2 % NLL gain, or ≥ 5 % less degradation under the shift | keep TAXIS only as the χ sensor and the motors; the core reads raw features |
| G5 | Principle 6, no climbing: 60 simulated days, `tumble.bond` off; run length of acts followed by his smile versus not | ratio within the day-1 95 % CI | find the motor ligand that carries his channels and remove it |
| G6 | hurt by depth, and satiability | sting ratio (2-month versus 2-week tie) ≥ 2; long-run intake within ±1 % with and without hurt | rebalance (2.5); never route hurt into I, λ or θ |
| G7 | gate training under a plain routine (the §6.1 table, measured) | every gate gets ≥ 20 updates a week | any that fails is a defect (CN3): change its signal, not the routine |
| G8 | M1 p99 latency with the full stack | ≤ 20 ms per tick | lower R₀ to 256 and the SSM to 4 layers |
