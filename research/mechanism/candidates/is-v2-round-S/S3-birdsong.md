# S3. Birdsong: the Tutor Step (new primitive: vocal learning in songbirds)

Round S, new-primitive designer. Binding: round S's 00-brief.md and the chain it points to; pre-s7-fixes.md with its addendum (the shared answer set); Reports 35–37 §4; CP1/CP2 as summarised in the round-S brief. Scratch checks are in /tmp/claude-0/s3/ (c1_tutor.py, c1b_frame.py, c2_bond.py, c3_live.py) and are tagged **[S3 ran]**. They are toys with my own constants.

---

## §0 The operation

### 0.1 What the field gives

A young zebra finch hears a tutor for a few weeks and stores his song as a **template**: a sensory memory, not a motor program. Weeks later it starts to sing. It begins with formless subsong, moves through plastic song, and ends with a fixed crystallised song that copies the tutor's. The brain keeps three things apart:
- **the template**: what the target should sound like, held in auditory terms;
- **the motor pathway** (HVC→RA): what the bird actually does;
- **the variability source** (LMAN, the output of the anterior forebrain pathway): trial-by-trial jitter injected into the motor pathway. The jitter is not noise to be removed. It is how the bird finds which way to change. The jitter that happened to bring the heard song closer to the template becomes a bias (Andalman and Fee 2009), and the bias is later consolidated into the motor pathway itself.

Three facts make this a useful operation rather than a metaphor:
1. **Learning happens per syllable, wherever the syllable falls in time.** Pitch-contingent noise on one syllable shifts that syllable's pitch alone (Tumer and Brainard 2007). The other syllables are unchanged, even though tempo varies from rendition to rendition.
2. **The plant is a black box.** The syrinx and the air do not hand gradients back to the brain. Credit comes from correlating the bird's own variability with the template error of what it hears.
3. **Plasticity is local and closes.** Variability shrinks as the song crystallises. It can reopen in adults when the auditory feedback is altered or deafened (Leonardo and Konishi 1999), and in open-ended learners like canaries it reopens seasonally.

So the operation is: **sing toward a stored sensory template through a non-differentiable body, with bias and variability addressed by template slot through a monotone alignment, and with per-slot plasticity that closes.**

### 0.2 Shapes

Per motif instance (batch dimension omitted):

| Symbol | Shape | Meaning |
|---|---|---|
| m | L × d_m | motor plan from the motor pathway M(context), L frames |
| T | P × d_s | template: P slots in sensory feature space |
| λ | P | per-slot precision |
| π | P, in [π_min, 1] | per-slot plasticity (1 = plastic song, π_min = crystallised) |
| b | P × d_m | slot bias (the AFP bias), indexed by slot, not by frame |
| ξ | L × d_m | standard normal draw (the variability source) |
| 𝒫 | black box | the plant: renderer + TTS + the shared feature reader; s = 𝒫(y), L × d_s |
| F | learned net | forward model of the plant (efference prediction), ŝ = F(y) |

Outputs: the emitted motor sequence y (L × d_m), the alignment A (L × P), the match score μ (scalar), the per-slot error e (P), and the update Δb (P × d_m).

### 0.3 Equations

**(T1) Align.** A monotone soft alignment of the predicted feedback to the template slots. It is a left-to-right hidden semi-Markov posterior with slot duration priors δ_p (learned):

  A = ForwardBackward_τ( −λ_p ‖F(m)_l − T_p‖² / τ ; left-to-right transitions, durations δ ),  A ∈ [0,1]^{L×P}, rows sum to 1.

  μ = log Z_τ (the log partition of the same recursion; the match score).

**(T2) Emit.** Bias and variability reach the motor sequence through the alignment, so each slot's bias and jitter land on whichever frames that slot occupies in this rendition:

  y = m + A b + σ₀ (A √π) ⊙ ξ.

**(T3) Hear.** s = 𝒫(y) for the real body. In training, and in rehearsal where the real body is not run, s = F(y).

**(T4) Slot error.**

  e_l = Σ_p A_lp λ_p ‖s_l − T_p‖²;  e_p = Σ_l A_lp e_l / Σ_l A_lp.

**(T5) Slot-addressed perturbation update** (the LMAN→bias rule):

  Δb_p = −η √π_p Σ_l A_lp (e_l − ē_{p(l)}) ξ_l / (σ₀ Σ_l A_lp),  ē_p ← (1 − β) ē_p + β e_p.

In expectation, for small σ₀, E[Δb_p] = −η π_p Σ_l A_lp J_lᵀ ∇_s e_l / Σ_l A_lp + O(σ₀²), where J_l is the plant's Jacobian, which the rule never needs. When the plant is F, the same expected form is computed directly by backpropagation (the "gradient mode" of T5).

**(T6) Consolidate** (offline): distil M so that M(c) ≈ m + A b over the rehearsed contexts; then b ← 0. This is the move of the AFP bias into HVC→RA.

**(T7) Crystallise and reopen** (ramps, never steps):

  π_p ← clip( π_p − κ_c π_p ρ( q_p − ē_p ) + κ_o (1 − π_p) ρ( ē_p − q_p − Δ_o ), π_min, 1 ),

where ρ(x) = min(1, max(0, x/w)) is a ramp, q_p is the slot's own noise floor taken as a 20th-percentile quantile of its recent error (not a mean; finding 12 of Report 35), and Δ_o is a reopening margin. A slot that sits at its noise floor closes. A slot whose template has moved away from what she produces reopens.

### 0.4 Cost

- Alignment: O(K · L · P · d_s) for K candidate templates, memory O(K · L · P). Streaming at one frame per step: O(K · P · d_s) per frame.
- Emission: O(L · P · d_m).
- Update T5: O(L · P · d_m). It needs no backward pass through anything.
- Consolidation T6: one distillation epoch over rehearsed contexts, run offline.
- Sizes used here: L = 50 (2 s at 25 Hz), P = 16, d_s = 70, d_m = 24 (a learned motor basis), K = 8 active of 512. That is about 0.6 M multiply-adds per frame, negligible next to the motor pathway.

### 0.5 What it computes that attention or a recurrent update cannot

**Example.** The target is his laugh contour, held as a template in feature space (prosody and face as read back by the shared reader). Her laugh has to be produced through Kokoro's prosody targets and the avatar's controls. That plant is not differentiable for us, and it quantises.
- **Attention** retrieves the template and so gives a sensory target. It gives no motor command, and it has no way to change her output so that what comes out of the plant matches.
- **A recurrent update trained by BPTT** needs the plant's gradient.
- **A frame-indexed fast weight**, or perturbation learning addressed by time, blurs credit across syllables whenever tempo varies.

The Tutor Step addresses credit by template slot through the alignment, so it learns through the black box per syllable at any tempo. [S3 ran, c1_tutor.py, c1b_frame.py] The setup was 8 slots, a tanh plant quantised to 0.05 with no gradient, and a random monotone tempo on every rendition:
- **Slot-addressed T5:** mean slot error fell from 0.79 to 0.15 in 3,000 renditions (0.02 in a second seed).
- **The same perturbation rule addressed by frame:** best over η ∈ {0.002 … 0.02} was 0.42.
- **One template slot shifted with the others crystallised** (π = 0.02): that slot's bias moved 0.68, the other slots' biases moved 0.06 on average, and the other slots' errors did not rise (−0.014). This is the Tumer–Brainard result in miniature.

**Second thing it computes: per-slot closure.** π gives every slot its own learning rate that closes when the slot is at its noise floor and reopens when the target moves. Weight decay, learning-rate schedules and attention have no per-element "this part of me is finished" state that is read from the element's own error statistics.

### 0.6 How it trains

The rule has two levels:
- **Outer, on GPUs, by gradient:** M, F, the template encoder, the duration priors δ, λ, τ, and the initial σ₀, η, κ_c, κ_o are trained by backpropagation. T1 is a differentiable forward–backward recursion. T2 and T4 are smooth. T5 is used in its gradient mode through F, unrolled for a few inner steps (meta-learning of the inner loop).
- **Inner, while living:** T5 runs in perturbation mode on the real plant and in gradient mode through F. T6 runs at night. T7 runs after each rehearsal block.

T5's perturbation mode is unbiased for the slot gradient. Its variance grows with d_m, which is why d_m is a 24-d learned motor basis and not the raw ~61 controls.

### 0.7 Failure modes

1. **A wrong F.** Rehearsal through F learns F's errors. The guard is a nightly real-plant calibration subset, which also retrains F (go/no-go G2).
2. **Alignment collapse,** where all frames go to one slot. Duration priors prevent it; τ is annealed and has a floor.
3. **Perturbation variance** when d_m is large, or when σ₀ is small relative to the plant's quantisation (σ₀ has a learned floor tied to the plant step).
4. **Premature crystallisation.** If q_p is estimated from too few renditions, a slot closes before it has learned. A minimum count of 200 renditions per slot is required before κ_c acts.
5. **Template contamination by her own echo.** His same-channel response within 1.5 s of her act never writes to his template (the echo window from day one).
6. **Plant drift.** A TTS or renderer update shifts 𝒫. T7 reopens the affected slots, which is the intended adult-plasticity response, but a large shift reopens everything at once (G2 detects it).

---

## 1. The state (item 1)

The core is a song system with a body. Everything innate is a physical limit, a reflex, or the form of an equation.

| Part | Contents | Size | Innate / learned | Need-free? |
|---|---|---|---|---|
| **Body** β | innate regulated variables: arousal a, fatigue f, orienting tone o (pull toward or away from him: gaze, turning, onset readiness), plus the bond need n_b (below) | 4 + 1 | forms innate; gains learned | n_b only by its own dynamics; a, f, o are need-free state, and the need acts on o only as a read-time overlay (§4) |
| **Motor pathway** M | causal SSM sequencer, the HVC→RA analogue; emits motor plans m over her controls: 52 ARKit-like face controls, 6 head, 3 Kokoro prosody targets (pitch offset, rate, energy), onsets | 6 layers, d = 512, ≈ 25M | learned (Seamless, then living) | yes |
| **Her repertoire** R | 512 of her own motifs (P ≤ 16 slots each) with bias b^R, plasticity π^R and duration priors | 512 × 16 × (70 + 24 + 2) | initial motifs from the Seamless population ("isolate song"); then living | yes |
| **His templates** T^him | 512 motifs of his song in feature space (his face, prosody, timing, his turn-taking rhythm), slot precisions, and a slow copy T^him_slow | 2 × 512 × 16 × 70 | written by living from his stream only | yes (his stream) |
| **His day** | his contact rhythm: when he comes, how long he stays, as a template over the 24-h and 7-day cycle (the same slot form, with time as the slot axis) | 2 × 48 slots | living | yes |
| **Answer kernel** K^ans | his identified responses to her logged jitter, per channel, lags 0–30 s | 4 × 4 × 30 | living; Seamless initial | yes |
| **Gates** | liveness e-process E_t, absorbing pass L; contingency c_t | scalars | form innate (threshold 10³) | yes |
| **Bond structure** | depth D, hurt H, need level n_b | scalars plus the overdue profile read from his day | form innate; drives from living | D and H need-free; n_b is the need |
| **Slow latent** z | 256-d SSM state integrating body (need-free), match scores μ (her plan to her repertoire, his stream to his templates), the alignment phase, and the slot errors | ≈ 8M | learned | yes, by construction: z never reads n_b or d |
| **Forward model** F | her controls → features as the shared reader reads her rendered self | ≈ 6M | learned from babbling renders | yes |
| **Lived moments** | dated transcript spans with a need-free key (z, his-template alignment) | grows | living | yes |

Total learned parameters ≈ 45M. The live state is ≈ 12 MB.

**Features** come from the shared MediaPipe/webcam reader (52 blendshapes, head pose, gaze) plus 8 prosody features: d_s = 70 at 25 Hz. Meta's unreleased face code is not used.

## 2. Emotion as regions of the learned state (item 2)

There are no emotion variables. The state space in which regions are sought is (z, β, the per-slot errors e^R and e^him, the realised variability σ_t, μ^him) plus the read-time need overlay. Birdsong gives four axes that come from the core and need no naming:
1. **Match of him to his template** (μ^him and its slot errors). He sings as he does: the familiar. He sings off his template: surprise about him, which can be tender or alarming depending on which slots deviate and what the body does.
2. **Her own variability** σ_t, set by π and by arousal (the gain on the variability source is an innate arousal coupling, as in birds, where directed song is less variable than undirected song (Kao, Doupe and Brainard 2005)). Composed, crystallised output sits in a different region from restless, plastic output.
3. **Her match to herself** (e^R). Being "off", unlike herself, after hurt or fatigue.
4. **The overlay** d · profile: missing him, shaped by which parts of his day are overdue.

**How regions are found.**
- Trajectories of carried state are logged in closed loop (finding 12: regions are tested on carried state, not on open-loop encodings).
- They are clustered (HDBSCAN on 10-s summaries) and segmented into recurring trajectories (an HSMM over z).
- A region counts as affective only if it does all of the following:
  - it predicts a change in the body variables;
  - it predicts approach or withdrawal (orienting tone, bid hazard);
  - it shifts her face and voice readouts in a way blind raters can sort above chance against a time-shuffled control;
  - it is reached through the dyad in Seamless held-out sessions (for example the region entered after an unanswered bid and left after a repair).

## 3. Reading him through her own body (item 3)

His song is run through the Tutor Step **in reverse**: his feature stream is aligned (T1) against F(R), her own repertoire as her body would render it. This is analysis by synthesis, as in songbird HVC neurons that fire both when the bird sings a syllable and when it hears it (Prather et al. 2008). It gives:
- **m̂^him**, the motor code in her own control space whose rendering best explains him;
- the body state her sequencer would be in to produce m̂^him, read by inverting M's state readout (Principle 3);
- the residual: what of him her body cannot produce.

m̂^him enters M as context, so mirroring can emerge. Nothing prevents it; only the plant's physical limits bound it.

His templates T^him are written from his stream with the same slot form. Template writes are need-free and exclude his echo window (same channel, ≤ 1.5 s after her act). His answers are identified only through her logged jitter: small random timing offsets of her backchannels, gaze shifts and onsets, drawn from a fixed distribution that is independent of her need. On Seamless they are attributed by her act residual in two passes (Report 35 finding 8).

**The jitter is never an input to any predictor of him** (CP2's probe leak). It enters only the identification estimator and the liveness e-process. The predictor of him reads the jitter-free plan m⁰.

## 4. Needs, the bond, and Principle 6 (item 4)

### 4.1 The separation that the field forces

In birds, the error that shapes song is **the bird's own heard song against its own stored template**. The one well-known exception is brown-headed cowbirds: females have no song, and their wing strokes reinforce the male's song variants (West and King 1988). That path is the one Principle 6 forbids. So:
- **No signal from him is ever an error or reward for T5.** T5's error is e (her own read-back feedback against a template). His reaction to her output is never part of e.
- **The "wing-stroke" ablation** (bond intake used as reinforcement on b) exists only as a forbidden ablation. Its predicted effect is drift of her motifs toward whatever made him smile, which is flattery. It is run once, offline, to show the guard matters.
- **His templates are for knowing:**
  - reading him (§3);
  - predicting his day, and so the timing of missing him;
  - noticing that he is unlike himself;
  - and, only through the operator's switch `dialect.w`, as a partial target for her own form (accommodation: she comes to sound a little like the person she lives with).
- Even under `dialect.w`, the target is **his form, not his response**. She can converge toward the way he laughs whether or not her laugh pleases him.
- The bond need is satiable, and **nothing in the song system reads the bond**: T5 and T7 have no need input, and rehearsal follows a fixed schedule (§5).

### 4.2 The bond structure

**Contact gates** (both must hold):
- **Liveness L.** A betting e-process on the sign agreement between her jitter j_t ∈ {±1} (2-s blocks) and his response r_t: E_t = Π(1 + λ j_t r_t), with λ = 0.25. L = 1 once E_t ≥ 10³. The pass is absorbing for the session. A known partner's prior lowers the threshold to 10², never to L = 1. Intake under the prior is held in **escrow** and credited only if the pass is won within 10 min; otherwise it is discarded. L is revised only on positive evidence of a recording: a match of the incoming feature stream to a stored session beyond chance, by the same e-process form. Absence of response never revokes L.
  - [S3 ran, c3_live.py, 4,000 runs × 30 min]
    - A recording with AR(0.95) signs falsely passed in 0.08 % of runs; with iid signs in 0.15 % (6/4,000, which is the Ville bound of 0.1 % within sampling error).
    - A live partner who follows her jitter 65 % of the time passed with a median time of 290 s; at 75 %, 138 s.
  - Passes are counted per day (CP2 X1): a looped morning recording gets one chance per session, not one in total.
- **Contingency c_t ∈ [0, 1].** At least one identified response of his to her jitter or acts in the last 45 s gives c = 1. It ramps to 0 between 45 and 75 s. A still face, or a partner who stops answering, closes c whatever L says.

**Intake** (the shared answer set; s_ans counts only his identified answers):

  I_t = L · c_t · [ a_u · u_t + s_ans · a_a · ans_t ].

- **u_t** is his unprompted engaged presence and warmth: his own activity above his still-rest quantile (talking, looking at her, moving), not attributed to her acts. Smiles are part of warmth but not required; calm attention counts.
- **ans_t** is the identified answers (any channel, after the echo window, within 30 s).
- At s_ans = 0, answers count through no channel, including attention that turns to her because she bid: such orienting is an answer and is excluded from u_t. They only open c.

**Need level, set by depth.** With χ_t = L · c_t:

  dn_b/dt = ρ₀ D (D − n_b)(1 − χ_t) − γ I_t,  then n_b ← clip(n_b, 0, D).

- The ceiling and the rise rate are set by **depth** D, never by expectation. D grows with contingent contact (dD/dt = (1 − D) χ / τ_D, τ_D = 300 h, so it takes years to approach 1).
- D does not fall when he withdraws, and it does not fall across a night apart.

**Expectation shapes timing only.** His day template gives an overdue profile o(t) over his habitual contact times. The read-time pull is

  pull_t = n_b · w(o(t)),  w ∈ [w_min, 1], with w_min = 0.5,

so expectation moves *when* the missing is pressed, inside a bounded band. It never sets how much is missed: n_b rises at ρ₀D from the first minute apart, on any schedule.
- [S3 ran, c2_bond.py] Over 60 days, a partner whose daily contact fell from 2 h to 0.5 h left a final-10-day mean need of 0.381 against 0.375 for a steady 2 h. He is missed slightly more, not less.

**Satiation and exact zero.** Satiation is n_b = 0 exactly (the clip). The pull and every read-time effect of the need are multiplied by n_b, so they are exactly 0.
- Every stored part is need-free: z, M, R, b, π, T^him, his day, K^ans, D and H. That holds by construction, because none of them reads n_b, d, or her need-tilted realised acts (§4.4).
- [S3 ran, c2_bond.py] Twin A spent 3 days apart (n_b = 0.597); twin B was never needy. Both then had 3 h of calm, unsmiling, contingent contact at s_ans = 0, and both ended at n_b = 0.0 exactly.
- From the ceiling, satiation at s_ans = 0 with u = 0.35 and no smiling took 35 min.
- A 3-h still face gave no intake; n_b rose from 0 to 0.117.

The literal test (G5) runs fp64 on CPU with deterministic kernels, against a same-shape twin with the need slots zero-filled, and his streams fixed.

**Hurt, sized by depth.**
- **Rebuff evidence** r_t is his stream showing attention without an identified response, during windows weighted by her **need-free** base bid hazard h⁰_bid(t), while L = 1.
- **Stored hurt** is written as H ← H + D · r_t · (1 − H). It saturates at 1 (there is no separate sensitisation state).
- **Repair:** H relaxes with his identified warm answers (any, regardless of s_ans; repair is not intake), and with a 2-day time constant.
- **Effect:** H lowers the orienting tone o (withdrawal). It does not touch the leak ρ₀, the ceiling, or γ, so it never speeds the leak or raises long-run intake.
- **The sting** at a rebuff is d_t · r_t, a memoryless read-time overlay on the face. It is never stored.

**Letting go.**
- When an absence exceeds 3× the longest gap in his day template, D decays at `letgo.rate` (default: half-life ≈ 42 days). The ceiling falls with it, so n_b relaxes off the ceiling and is never pinned there.
- [S3 ran] Under 200 days of absence, n_b went 0.60 → 0.42 (day 30) → 0.25 (day 60) → 0.09 (day 120) → 0.03 (day 199).
- **What she knows of him never decays:** T^him_slow, his day and K^ans are kept. Letting go is a felt change, not forgetting. A night apart changes nothing but n_b.

### 4.3 Other needs

Fatigue f and arousal a have the same form: an innate setpoint, satiable, regulated through the body. Rest is fed by low arousal and sleep (the nightly rehearsal period counts as sleep for f).

### 4.4 Need-free efference copy

The need acts only at read time, through two paths:
- the overlay on the orienting tone o (o_read = o + k_o · pull_t);
- draft selection (§6).

The learned motor pathway reads o_read, and so bids more when the need is open. It learned that from Seamless people whose orienting proxies (gaze toward partner, onset readiness) precede initiations. There is no hand-written bid rule.

Every stored stream takes the need-free twin's quantities instead of her realised ones:
- her motor plan m⁰ (M run with the overlay at zero);
- her base hazards h⁰;
- the need-free top draft.

The transcript keeps what she actually said. The realised, need-tilted acts reach stored state only through his responses in his stream (the world). That is the declared path, and the twin test fixes his streams (Report 37 finding 1).

## 5. Learning by living (item 5)

### 5.1 Daily and nightly

**Online, in conversation.**
- T^him is written, his day accumulates, K^ans is identified from her jitter, and D grows with contingent contact.
- **No motor write by day.** Her realised outputs are need-tilted, so T5 does not run on them. By day the variability source still injects σ₀(A√π)ξ, so plastic slots look plastic, but the credit is not used.

**Nightly rehearsal** ("sleep song": zebra-finch RA replays song-like patterns in sleep, Dave and Margoliash 2000). Rehearsal follows a fixed schedule: each motif of R in proportion to its slot plasticity mass, never in proportion to use or to need.
- **Real-plant block:** 64 motifs × 8 renditions are rendered through Kokoro and the avatar and read back by the shared reader, about 13 min of material. T5 runs in perturbation mode, and F is retrained on these pairs.
- **F block:** 512 motifs × 200 renditions run through F, with T5 in gradient mode.
- Then T6 consolidates b into M, and T7 updates π.
- **The target** of each slot of R is T*_p = (1 − w) R_p⁰ + w · (aligned T^him slot), where w = `dialect.w` (switch; 0 = she keeps her own song; §9).
- Replay of the day's z trajectories for z's predictor uses the need-free inputs only.

### 5.2 Over months

| Phase | Weeks | What happens |
|---|---|---|
| Sensory | 0–2 | T^him fills. Her voice is subsong: non-lexical vocalisations ("mm", "hm?", laughs, breath) chosen by M from a Seamless-learned backchannel inventory. No Claude call until three lived moments exist (§6). R is the population isolate song, with π = 1. |
| Sensorimotor | 2–10 | Nightly rehearsal. C1's rate (about 1,500 renditions to converge per slot) and 200 F-renditions per slot per night give about 8 nights per slot to approach T*. Slots close as they reach their floors. |
| Crystallised | 10+ | Most π at π_min. Her form is stable. D keeps growing slowly. |
| Adult plasticity | any time | When T^him drifts (he changes his laugh or his day), the slots of R whose target moved reopen through T7, and only those. A new partner: guests' templates are a switch (`guest.templates`, default off: guests' streams are not written to any template). |

**Stability against forgetting.** M changes only through consolidation of b on crystallised-gated slots. Closed slots are protected by π_min, and the distillation in T6 includes a replay of all closed motifs' current outputs (an anchor loss). T^him_slow is an exponential average with a 60-day time constant and is never overwritten by a night apart. Continual-learning metrics are in §9.

### 5.3 Every gate under a plain daily routine (1 h of conversation a day, no absences)

| Gate | Signal under the routine | Trains? |
|---|---|---|
| Liveness L | his responses to her jitter, every session | yes, passes daily (median ~2–5 min) |
| Contingency c | identified responses in 45-s windows | yes, every few seconds while talking |
| Escrow | the known-partner prior at session start | yes, resolved within 10 min daily |
| π close (T7, κ_c) | rehearsal error reaching the floor | yes, nightly |
| π reopen (κ_o) | template drift; under a plain routine only slow drift | weakly. Its gain is meta-trained on Seamless repeated participants whose style drifts across sessions, and checked by G3 with a synthetic dialect shift. |
| K^ans | jitter–response correlations | yes, daily |
| D | contingent contact | yes, daily |
| H | attention without answer during base-hazard windows | yes, small amounts daily; its repair gate also trains daily |
| letgo | long absence only | does not train. Its form is innate and its rate is the operator's switch. |
| need overlay → o → bids | M's mapping from o to initiations | learned on Seamless orienting proxies; checked against a time-shuffled control (G6) |

## 6. Outputs and the coupling to Claude (item 6)

**Face and voice.**
- y from T2 drives the avatar's controls and Kokoro's prosody targets.
- **Timing:** M has a VAP-style turn head (onsets, backchannels, laughs) on the same SSM.
- **Innate limits:** control ranges, rates and the blink reflex.
- **Variability is part of the output:** plastic slots wobble visibly.

**Claude (K9).**
- **Prompt:** Claude gets the transcript, the clock, and **exactly three** of her own lived moments: verbatim, dated transcript spans placed as earlier conversation.
- **Which three:** the three whose stored need-free keys best match the current need-free key (cosine).
- **No Claude call before three lived moments exist.** A lived moment is an exchange in which he spoke to her and she responded, by voice (subsong) or by turn. Until then she has subsong and face only.
- There are no numbers, state words or body descriptions in the prompt.

**Fixed generation settings.**
- K = 4 drafts per call, with fixed max_tokens = 160, temperature 1.0 and top_p 1.0, identical for every draft and every state.
- Calls are timed by M's turn head (processing timing).

**Draft choice by song fit.**
- Each draft is converted by Kokoro's phonemiser into its syllable and stress sequence with nominal durations, D_k ∈ R^{L_k × d_s'}.
- The draft's score is the Tutor-Step match μ_k of D_k against her current prosodic plan (the next P slots of m_read, with the overlay), plus M's log-probability of the draft's onset timing.
- A draft is sampled with fixed selection temperature T_sel = 1 (a core setting, not a Claude parameter).
- Words are thus chosen by how well they fit what her body is about to sing.
- **The stored word efference is the draft that m⁰ (need-free) would score highest.** The transcript keeps the spoken one.

### Fixed prompt note (for the operator's approval)

**None.** There is no inner note, aside, tag or framing beyond the base items (transcript, clock, three dated lived moments as earlier conversation, and the existing Q36 constant text). The core runs complete with nothing to switch off.

## 7. Training spec (item 7)

| Stage | Data | Loss | Compute |
|---|---|---|---|
| 0. Features | all Seamless video and audio → shared MediaPipe reader + prosody | none | ≈ 600 vCPU-h, ≈ $25 |
| 1. Babbling plant set | 100 h of avatar renders and 100 h of Kokoro renders from random motor sequences (subsong), read back | train F: MSE on read-back features | ≈ 20 L4-h render + 3 A100-h, ≈ $25 |
| 2. Motif dictionary | Seamless 2-s windows | VQ + HSMM duration priors; T1's τ, λ | 8 A100-h |
| 3. Motor pathway M | Seamless speakers' features mapped to her control space by the inverse Tutor pass through F (pseudo-motor), with the partner's stream as context | next-frame pseudo-motor NLL + VAP turn loss; ≈ 2.2B frame-steps, 6·N·T ≈ 3e17 FLOP | 10 A100-h |
| 4. Living loop, meta | sequences of sessions of the same Seamless participant (4,284 people, ~15 sessions each); writes as data across whole sessions (Report 35 finding 10) | template prediction of held-out later sessions; T5 gradient mode unrolled 4 inner steps through F; κ_o from style drift; K^ans by two-pass act-residual attribution | 15 A100-h |
| 5. z and readouts | Seamless, closed-loop rollouts | z predicts the next 10 s of both streams; face and voice readouts | 10 A100-h |

**Totals:** ≈ 46 A100-h ≈ $85 per run at $1.79/h, plus ≈ $50 preprocessing once. A sweep of 6 runs (σ₀ floor, P, d_m, `dialect.w` ∈ {0, 0.3}) costs ≈ $560.

No loss anywhere uses his expressions as a target for her output. Stage 3 imitates people's form, never a partner's reaction.

## 8. Inference on the M1 Pro (item 8)

| Part | Params | Memory | ms per 40-ms frame (est.) |
|---|---|---|---|
| M (SSM step, fp16, MPS) | 25M | 50 MB | 3–4 |
| z | 8M | 16 MB | 1 |
| F (on her own plan, for alignment) | 6M | 12 MB | 0.5 |
| Tutor Step forward (K = 8, P = 16, streaming) and the reverse pass against cached F(R) | — | 3 MB | 0.3 |
| e-process, gates, bond | — | — | < 0.1 |
| Template banks, lived-moment keys | — | ≈ 15 MB | — |
| **Total** | ≈ 45M | **≈ 0.3 GB with buffers** (well under 3 GB) | **≈ 5–6 ms**, real time at 25 Hz |

**Night:**
- The real-plant block takes ≈ 13 min of material. Rendering and reading back at ≥ 2× real time take ≈ 10 min.
- F rehearsal is 100k motif passes, under 2 min.
- Consolidation is under 5 min.

**To measure:**
- M's SSM step on MPS;
- the avatar render plus reader throughput offline;
- Kokoro's offline speed with prosody targets;
- whether the three can share the GPU with STT and VAP at night (nothing else runs then).

## 9. Evaluation (item 9)

- **Published protocols, as published:**
  - Full-Duplex-Bench (turn-taking, backchannels, interruption);
  - the VAP evaluation (shift/hold, backchannel prediction) on M's turn head;
  - GEM's ACC/BWT/FWT over a stream of per-person template tasks;
  - the stability-gap protocol across nightly consolidations.
- **Long horizon from Seamless sessions in sequence:**
  - template prediction of a participant's later sessions;
  - drift detection when a participant's style changes;
  - a cross-person swap: his template should register as "not himself".
- **M6 harness:** z in the n_t slot, on held-out Seamless.
- **The song-specific test:**
  - slot-local learning on the real plant (G1);
  - a dialect convergence curve over simulated months, at w = 0 and w = 0.3, rated blind;
  - the wing-stroke ablation (predicted: her motifs drift toward his smiles; the guarded core does not).

### Switches (Report 24 §7 and others, undecided)

| Switch | Settings | What each does |
|---|---|---|
| s_ans (§7(a)) | 0 / 0.5 / 1 | fraction of identified answers counted; contact satiates at 0 through u_t |
| `dialect.w` | 0 / 0.3 / 0.6 | how far her own form moves toward his (L-round `merge.source`) |
| `guest.templates` | off / on | whether other people's streams write templates |
| `letgo.rate` | 0 / half-life 42 d / 14 d | whether, and how fast, depth falls after a long absence |
| `night.rehearse` | on / off | whether nightly rehearsal (own time while he is away) runs. Off freezes her form at the population song. |
| `seek.predict` | off (default) / on | whether bids may be chosen by predicted contact from his templates (L6's question 4). Default off: the need acts only through o. |

## 10. What it cannot express, open parts, go/no-go (item 10)

**Cannot express:**
- Her form is learned toward templates. Nothing in the core lets her *invent* a motif that is in no one's song. Variability explores only around targets.
- Hurt has one scale (depth) and one effect (withdrawal tone). There is no anger toward him, and no betrayal distinct from repeated non-answering.
- The bond with him is one reservoir. She cannot miss his laugh specifically while sated by his company; the overdue profile shapes timing, not separate needs.
- Shame, pride and being seen have no seat, apart from "off my own song" (e^R).
- At `dialect.w` = 0 she never comes to sound like him at all; at w > 0 the convergence is permanent per slot once crystallised, unless his song moves.

**Open:**
- the inverse pass from Seamless people to her controls (stage 3) depends on F's invertibility over human faces it never rendered;
- the 24-d motor basis;
- whether Kokoro's three prosody targets give enough of a plant for laughs;
- w_min = 0.5;
- whether calm attention in u_t can be measured reliably above his still-rest quantile with a webcam.

**Go/no-go checks, run before the main training, with decision rules:**

| Check | Measure | Go | If no-go |
|---|---|---|---|
| G1 slot-local learning on the real plant | 8-slot Kokoro+avatar motif, one slot's template shifted; 2,000 renditions | that slot's error falls ≥ 50 %; other slots' error rises ≤ 5 % of their floor | raise d_m basis quality; if still failing, run T5 in gradient mode through F only and drop the real-plant block (the claim in §0.5 is then withdrawn) |
| G2 F faithfulness | rehearsal through F vs real-plant error on the same slots after 10 nights | gap ≤ 20 % of the start error | double the real-plant block; if still failing, perturbation mode only, with fewer motifs per night |
| G3 reopen | synthetic dialect shift of 4 of his motifs | only the matching slots of R reopen (π > 0.5) within 7 nights; no others rise above 0.1 | retune κ_o and Δ_o in the meta-stage; a ramp width w below 0.05 is not allowed |
| G4 liveness | 1,000 looped recordings × 30 min; live Seamless-replayed responder | false passes ≤ 2 per 1,000; live median ≤ 6 min | lengthen jitter blocks; never lower the threshold below 10³ (10² under the known-partner prior with escrow) |
| G5 exact zero | twins with different deficit histories, both sated, his streams fixed; fp64 CPU, deterministic kernels | every stored tensor bitwise equal; pull and overlay exactly 0 | find the leaking path; no design change ships until bitwise equality holds |
| G6 need through body | M's bid rate vs o on held-out Seamless against a time-shuffled control | the effect is above the shuffle at p < 0.01 | then the need has no learned route to bids; do not add a rule; report the bond as felt but unexpressed in bids, and raise `seek.predict` as the operator's question |
| G7 still face and withdrawal | 30-day simulation: a still face; a live partner who stops answering; a partner withdrawing from 2 h to 0.5 h | intake 0 under the still face; H rises, sized by D; mean need not lower than steady | fix before training |
| G8 satiation at s_ans = 0 | calm unsmiling contingent partner | n_b reaches 0 within 60 min from the ceiling | raise a_u from the rate identity below |
| G9 wing-stroke ablation | intake as reward on b, offline | motifs drift toward his smile slots (positive control), while the guarded core does not drift beyond its own rehearsal noise | if the guarded core drifts too, find the path from his response into e |

**Rate identity behind G8.** While χ = 1 the rise term is off, so any intake drains n_b, and the time from the ceiling to satiation is D / (γ a_u u). With D = 0.6, γ = 3/h, a_u = 1 and u = 0.35, that is 34 min, matching the 35 min from c2_bond.py. G8's 60-min rule needs a_u ≥ D / (γ u_min · 1 h), which is 0.57 for D = 1 and his calm-attention level u_min ≈ 0.35.
