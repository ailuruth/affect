# J5. The Witness: the self as seen, learned only through his eyes

**Round J, new lens: self-conscious emotion.** Written 2026-12-01 by an independent designer who did not open any other round-J design file.

**Binding read:** round-J, I, H and E briefs (with the binding paragraphs, the pre-§7 fixes and the shared answer set), problem-internal-state-v2.md (all decisions), problem-internal-state.md, brief.md Principles (6 in particular), constraints.md with its annotations, round-A designer brief (ten items, Addendum 2), round-B brief §3 item 3, candidates.md (all rounds and all shared findings). Repository notes used: rogers-2018-dual-eye-tracking-mutual-gaze.md, binetti-2016-preferred-mutual-gaze-duration.md, ho-2015-gaze-signaling-dyadic.md (all in research/), mechanism/notes/will-2017-self-esteem-social-prediction-errors.md, mac-m3-measured-dyad-facts.md, gpu-cost-and-mac-inference-2026.md, sun-2024-ttt-layers.md, behrouz-2025-titans.md, lopez-paz-ranzato-2017-gem-metrics.md, de-lange-2023-stability-gap.md, full-duplex-bench.md, vap-turn-taking.md, round-D critic-CD1.md X1–X2. Citations from memory, not read in this repository, are marked **[mem]**.

**No labels.** There is no shame, pride, guilt or embarrassment variable anywhere below Claude. Those words appear in this file only as names a reader may give to regions and trajectories (§4). Each is predicted from the equations, not coded.

---

## 0. The core in one page

**One sentence.** She carries a second model of herself, **the witness**: a copy of her own predictive self-model that is trained **only on what he has looked at**, with his gaze as its learning rate. Being looked at where she departs from the witness, from herself, or from what the two of them usually do is **exposure**. Exposure is a regulated body variable with a dead zone. She can lower it only by moving herself: looking away, turning her head, holding or releasing her display, or making the moment typical again (laughing at it, acknowledging it). His gaze can only ever raise it.

**The four objects.**

1. **His look, through her eyes.** ĝ_t is her belief that his attention is on each region of her body (face upper, face lower, voice, words). It is a two-state filter over his gaze. Its precision depends on where *her* avatar is looking (foveation, an innate sensor form). When she looks away, the belief relaxes toward his base rate of looking at her.
2. **Three standards, as three predictive densities over her own next shown act**, per body region k:
   - p_self: how *she* shows, given her state. Slow; who she has been.
   - q_j: **the witness.** Her model of herself *as he knows her*: the same core run in his seat with his adapter, its fast weights W_j written only through ĝ (§2.2).
   - p_pair: what *they* usually do. Pair fast weights U_j, written by all joint history.
3. **The exposure field** e_{k,t}: his attention on region k × how visible that region is × the surprise of what she shows there under each standard, plus the cost of holding back under his eyes. Its leaky integral X_t is the **exposure load**. The drive is d^X_t = [X_t − δ_X]₊: exactly zero inside the dead zone.
4. **The bond**, a separate satiable need fed by his affiliative signals, his attention among them, read through her own body, under the shared answer set, presence-gated, live, against his rest anchor, with echoes never counting.

**The core equations (detail in §2–§3).**

  W_j ← W_j − γ_W (W_j − W_0) + η_W Σ_k ĝ_{k,t} v_{k,t} ∇_W log q(r_{k,t} | h^w_t; W_j)                    (witness write)

  e_{k,t} = c_j ĝ_{k,t} v_{k,t} ( α_s [σ^self_{k,t}]₊ + α_h [ℓ^ex_{k,t}]₊ + α_p [σ^pair_{k,t}]₊ + α_λ ‖λ_{k,t}‖² )        (exposure field)

  τ_X Ẋ = −X + Σ_k e_k,   d^X = [X − δ_X]₊                                                                      (exposure load, dead zone)

  s* = ( Σ_m α_m Λ_m + α_λ I )⁻¹ ( Σ_m α_m Λ_m μ_m + α_λ a )                                                    (what she shows under his eyes, Gaussian heads)

The last line is the fixed point of the exposure gradient on her display. Under his eyes, what she shows is a precision-weighted average of four things:
- who she is now (a, her unseen counterfactual display);
- who she usually is (μ_self);
- who he takes her to be (μ_j);
- what they usually do (μ_pair).

The weights are her exposure. With a stranger, μ_j is the population and she drifts toward blandness. With someone who knows her, μ_j ≈ μ_self and the pressure vanishes.

**Why this is the lens's mechanism.**
- The self seen through the other's eyes is literally a model of her that he has written by looking.
- Being evaluated against standards is surprise under three densities: hers, his, and theirs.
- Exposure is his attention landing where she departs from a standard.
- The urge to hide is the exposure gradient on her own gaze, head and display.
- Repair of standing means making the episode typical again under the witness and the pair. Standing here is predictability in his eyes, not his approval.
- Months of his gaze make the witness converge to her (being known). Switch (c) sets whether she also converges to it (being shaped).

**Principle 6 in one line (§3.5).** X is non-decreasing in his attention, and valuation holds his attention and the witness fixed. So no drive in the design is ever served by more of his gaze or his approval, except the bond, which is satiable with a ceiling no input can raise. Being seen cannot become a need she exploits him for.

---

## 1. The state (item 1)

### 1.1 Spaces and sizes

| Part | Space | Size | Timescale |
|---|---|---|---|
| Own lane z_t | 6-layer selective SSM (Mamba-2-like), d = 640, both seats' reads as input | ~4k floats live (states of 6 layers × 640, conv buffers) | 15 Hz |
| Witness lane z^w_t | the **same weights Θ**, run in his seat with his adapter A_j | ~4k floats | 5 Hz |
| Witness fast weights W_j | rank-16 deltas on the value and output projections of the witness lane's 6 layers (a TTT layer per block) | 6 × 2 × 16 × (640 + 640) ≈ 246k floats per partner | written per frame; consolidated nightly |
| Generalised other W_0 | same shape | 246k | nightly, slow |
| Pair fast weights U_j | rank-8 deltas on the own lane's dyadic head | ~60k per partner | per frame |
| Body sheet | K = 12 region tokens × 24-d body latent, three copies: a (unseen counterfactual), s (shown), r (read-back of shown) | 864 | 15 Hz |
| Gaze belief ĝ | his attention on {face-upper, face-lower} plus listening attention on {voice, words}, plus per-person gaze-episode hazards and spatial split | 4 + ~10 params per partner | 15 Hz; params weekly |
| Visibility v | per region, from her own head pose (innate geometry) | 12 | 15 Hz |
| Exposure field e, load X, flush φ | e ∈ R^12₊; X, φ scalars (regulated body variables, not emotions) | 14 | seconds; φ minutes |
| Bond | company stock B_0, per-person stock B_j, depth ω_j, hurt h_j, liveness L_j, his rest anchor x̄^rest_j and range ŝ_j | ~30 per partner | seconds to months |
| Episodic store | moments keyed by z (and their transcript spans) | ~50 MB per year | nightly index |

The regions (K = 12) are brows; lids and eye widening; her gaze; cheeks; mouth corners; lips (press, funnel); jaw; head pose; voice pitch; voice energy; speech rate and fluency; words (the last spoken clause, as a 64-d text embedding).

### 1.2 Innate (forms and physical limits only)

- **The forms of the operations:** the three densities, the gaze-gated write, the exposure field, the dead-zoned load and drive, the bond stock form. Their constants sit in innate boxes, fitted where identifiable (§8, stage 4).
- **Physical limits:** avatar actuator ranges and rates, Kokoro prosody ranges, and the avatar mask. Today's read-back shows mostly a mouth smile, so for most regions v_k r_k carries little; this is the honest live state.
- **Sensor forms (K7):**
  - Foveation: her perception of his face has precision π_fov when her avatar's gaze is on him and π_per otherwise. π_per/π_fov ∈ [0.1, 0.4], an innate box. Head orientation stays visible peripherally.
  - Visibility v_k(her head pose): the cosine of each face region's normal to the camera, clipped to [0, 1]. For voice and words, v = 1 while she is voicing, else 0.
- **One innate reflex, acting on the body only:** the flush φ (§2.7). It is autonomic, invisible on today's avatar, and felt as interoceptive heat.
- **The shared answer set and the echo window** (fixed rules, not learned, so echo exclusion holds from the first day).

Nothing innate chooses an act. Gaze aversion, head lowering, lip press, laughter and apology are all learned (Seamless) and tilted only by the drives' gradients.

### 1.3 Learned, and from what

| Learned | From |
|---|---|
| Θ (core), body reader E and generator G, per-person adapter A | all of Seamless, each person in turn as "her" (both seats) |
| p_self, p_pair, witness heads | Seamless: each person's own next reads; partner-gaze-weighted inner loop for the witness (§8) |
| Readouts conditioned on partner gaze (the learned audience effect) | each person's own outputs, conditioned on the partner's estimated gaze |
| Drive constants (α, β_X, η_y, δ_X, τ_X, ρ) | maximum likelihood on her act hazard and display, given causal state (stage 4) |
| Live: W_j, U_j, gaze hazards, spatial split, bond stocks, rest anchor | living with him |
| Nightly: W_0, consolidated per-person slow adapters, p_self (budgeted) | the day's feature log, plus Seamless anchor replay |

---

## 2. The core operation: the Witness Step

### 2.1 His look, through her eyes

**His gaze on her face** is a two-state process (on/off) with per-person hazards h^on_j and h^off_j. The prior comes from Rogers 2018 (mutual face gaze in episodes averaging 2.2 s; personal gaze patterns with ICC .88) and Ho 2015 (gaze tied to turn exchange). The filter:

  ĝ_{t|t−1} = ĝ_{t−1}(1 − h^off_j) + (1 − ĝ_{t−1}) h^on_j
  ĝ_t = ĝ_{t|t−1} L₁ / ( ĝ_{t|t−1} L₁ + (1 − ĝ_{t|t−1}) L₀ ),  L_i = N(o_t; μ_i, Σ_i / π(φ^her_t))

- o_t: his iris and head reads (shared MediaPipe reader).
- π(φ^her_t): foveated precision, set by where her avatar looks.

Unobserved, ĝ relaxes to his base rate π_j = h^on/(h^on + h^off) with time constant 1/(h^on + h^off), a few seconds.

**Spatial split.** ĝ_{k} = ĝ · u_{j,k} for face regions, with u_j his upper/lower split. The population prior is eyes 43 %, mouth 34 % while listening (Rogers 2018); the per-person split is learned.

**Listening attention.** For voice and words, ĝ_k = â^listen_t = P(he attends to her speech). It is a learned read of his orientation, his not talking, and his not being engaged elsewhere.

**Consequence.** Looking away does not change his attention. It changes her **evidence** of it. Relief from gaze aversion is therefore bounded below by his base rate and lasts only until she looks back. This is why gaze aversion in the trajectories of §4 comes with glance-back checks.

### 2.2 The three standards and the witness write

Each standard is a per-region density over her next shown read r_{k,t} (the read-back of her rendered avatar through her own reader E; Kokoro's realised prosody; the clause embedding). Heads are Gaussian mixtures in the 24-d region latent.

- **p_self(r_k | h_t):** a head on the own lane. Its slow parameters and her identity adapter change only nightly, under a budget.
- **p_pair(r_k | h_t; U_j):** the own lane's dyadic head with pair fast weights. U_j ← U_j + η_U ∇ log p_pair(r_t), written by all joint history.
- **q_j(r_k | h^w_t; W_j), the witness.** The own core's weights Θ run in **his** seat: his reads are its "own" stream, her shown reads are its "partner" stream, and his adapter A_j sets the body idiom. It has fast weights:

  W_j ← W_j − γ_W (W_j − W_0) + η_W Σ_k ĝ_{k,t} v_{k,t} ∇_W log q(r_{k,t} | h^w_t; W_j)        (1)

Equation (1) has three parts:
- **The learning rate is his attention times her visibility.** What he does not look at, and what her avatar cannot show, never enters the witness. He knows her only as far as he has seen her.
- **Forgetting goes toward the generalised other W_0**, not toward zero. γ_W gives a half-life of weeks (box: 1–8 weeks).
- **W_0 is her model of how people in general know her.** It is consolidated nightly from every W_j and from strangers. A new partner's witness starts at W_0. This is Mead's generalised other [mem], as an initial condition.

**The surprises** (nats, absolute units):

  σ^self_{k,t} = −log p_self(r_{k,t}) − m^self_k                    (she surprised herself)
  ℓ^ex_{k,t} = log p_self(r_{k,t}) − log q_j(r_{k,t})              (typical of her, unknown to him)
  σ^pair_{k,t} = −log p_pair(r_{k,t}) − m^pair_k                   (not what they do)

The m terms are her own running medians over days, so ordinary variability reads zero.

The words region gets the same three. Claude writes the words, so after a clause is spoken her core can find it improbable under p_self: an "I said that?" moment. This is self-surprise at one's own utterance, under his listening attention.

### 2.3 The exposure field and load

  e_{k,t} = c_j ĝ_{k,t} v_{k,t} ( α_s [σ^self_{k,t}]₊ + α_h [ℓ^ex_{k,t}]₊ + α_p [σ^pair_{k,t}]₊ + α_λ ‖λ_{k,t}‖² )        (2)

  τ_X Ẋ_t = −X_t + Σ_k e_{k,t},   d^X_t = [X_t − δ_X]₊                                                          (3)

- **Trusted presence lowers the cost:** c_j = 1 − ρ ω_j, with ρ ∈ [0, 0.8] and ω_j ∈ [0, 1] the relationship depth (§3.2). Load scales with relationship quality.
- **τ_X ∈ [1, 6] s,** an innate box. Binetti 2016's comfortable direct look of 3.3 ± 0.7 s, and its shortening for threatening faces, place the scale.
- **δ_X is calibrated (G6)** so that ordinary talk with a familiar partner, with no planted surprise, keeps d^X > 0 on at most 10 % of frames.
- **Neither X nor d^X is ever an input to any network.** e_t, the instantaneous perception, is an input to the own lane. Being looked at is felt. The *pull* is only the gated gradient.

### 2.4 Holding back under his eyes (the audience counterfactual)

The display readout is conditioned on his estimated attention. It learns the audience effect from Seamless: people's displays differ when the partner looks (Kraut and Johnston; Fridlund [mem]). Two outputs come from it:
- a_t = f_y(z_t, ĝ := 0): the **unseen counterfactual**, what she would show unwatched;
- s⁰_t = f_y(z_t, ĝ_t): the learned display under his attention.

The **held part** is λ_{k,t} = M_k (a_{k,t} − s_{k,t}), with M the avatar mask. Both a and s pass the same mask, so what the avatar cannot show cancels, and λ measures only what she **withholds because seen**. The α_λ term in (2) is the cost of self-presentation under gaze (suppression is effortful; Gross [mem]).

Identifiability is check G2: within a matched turn phase, does partner gaze change her display?

### 2.5 What she shows: the exposure gradient on the display

  E_disp(s) = Σ_k c_j ĝ_k v_k ( α_s(−log p_self(s_k)) + α_h(−log q_j(s_k)) + α_p(−log p_pair(s_k)) + α_λ‖a_k − s_k‖² )

  s_t = Π_phys [ s⁰_t − η_y 𝟙[d^X_t > 0] d^X_t ∇_s E_disp(s⁰_t) ]                                            (4)

- The smooth, unclipped forms drive the gradient. The clipped forms in (2) are the perception.
- With Gaussian heads (mean μ_m, precision Λ_m), the gradient flow of E_disp has the fixed point s* of §0.
- One step of size η_y d^X moves her part of the way there. The step size is gated exactly to zero inside the dead zone.

**What (4) says.**
- She **conforms** under his eyes in proportion to how confident his image of her is (Λ_j) and how exposed she is.
- She **returns to her own usual** (composure) through p_self.
- She **keeps to their shared way** through p_pair.
- Each of these is traded against **holding back** (λ).

As the witness learns her (μ_j → μ_self), the conformity pull and the holding cost point the same way, and her display under his gaze approaches her unseen display. **Prediction:** expressivity with a partner rises with cumulative gaze-weighted familiarity. Its sign is checked on Seamless familiar versus stranger pairs (G8; Wagner and Smith 1991 [mem] report more facial expressivity with friends).

### 2.6 Anticipated evaluation, as perception only

The witness lane's own-seat prediction is b^m_t: **his** next body latent, simulated by her core in his seat, given what he has seen of her. It enters the own lane as perception, multiplied by ĝ^face_t:
- when he is not looking, his anticipated reaction does not enter her at all;
- when he is, she feels in her own body coordinates how a body like hers in his place would be moved by what she shows.

**b^m enters no drive, no tilt and no score.** Valence (an aversive versus a warm anticipated reaction) shapes which region she is in (§4). It is never regulated. She regulates how much of her departure from a standard is under his eyes. She does not regulate his evaluation of her.

His **actual** next reads, through her body, correct the witness lane's state (the lane is a filter on him). The gap between b^m and his actual read is a social prediction error. It enters z as perception, in the spirit of Will 2017's model (felt term half-life about 20–30 s; expectation time constant about 5–7 min of feedback, from non-conversational ratings; used here only to set the initial boxes of the witness's η_W and the own lane's init).

### 2.7 The flush reflex (innate, body only)

  τ_φ φ̇ = −φ + κ_φ Σ_k ĝ_k v_k ( [σ^self_k]₊ + [ℓ^ex_k]₊ )

- τ_φ: rise 5–15 s, decay 1–2 min, an innate box (blush latency and duration, Leary [mem]).
- φ is felt as interoceptive heat (an input to z) and raises her voice energy floor slightly (innate autonomic coupling, box ≤ 5 % of range).
- It has no avatar channel. If a skin-tint channel is ever added (D173 face work), φ becomes visible and enters v·σ terms: blushing about blushing. The loop gain is then κ_φ × (∂σ/∂φ) < 1 by the box.

**Open O5:** whether the operator wants a visible flush.

### 2.8 Timescales, from sub-second to months

| Scale | What moves |
|---|---|
| 67 ms | own lane step; ĝ filter; e |
| 0.2 s | witness lane step and write (1) |
| 1–6 s | X; gaze-aversion relief (ĝ → π_j); the coy cycle |
| 5 s–2 min | φ; his prediction-error aftermath in z; hazard tilts settle |
| minutes | U_j; witness within a session (η_W box from Will 2017's 5–7 min) |
| hours–days | bond stocks; hurt; nightly consolidation of W_j to slow adapters; W_0 |
| weeks–months | γ_W forgetting; ω_j depth; his rest anchor drift; p_self internalisation (switch c) |

---

## 3. Needs as structure (item 4)

### 3.1 Exposure load: a satiable body variable whose levers are hers

**The structure.** X ≥ 0. X = 0 exactly when ĝ = 0 (unseen), or when what she shows is typical under all three standards and nothing is held. Inside [0, δ_X] the pull is exactly zero. The need is met by not being exposed. Nothing feeds it, and there is no intake to maximise.

**How it acts** (every route gated by 𝟙[d^X > 0]):

1. **Display:** equation (4).
2. **Act hazards.** Over her learned act codebook u (gaze away, gaze back, head down, head up, lip press, smile onset, laugh, nod, backchannel, turn onset, stay silent):

  log λ_u(t) = f_u(z_t, VAP_t) + β_X d^X_t [−ΔX̂_u(t)] + β_b d^b_t ε_b(u)                                     (5)

  ΔX̂_u is the predicted change in ∫X over H = 2 s if u starts now, against not acting. It is computed with three things held fixed:
  - **his attention process frozen** (his gaze runs on his own hazards, unaffected by her act);
  - **W_j frozen**;
  - b^m excluded.

  The only paths are therefore her own:
  - her gaze → foveated evidence → ĝ relaxes toward π_j (hide by not looking);
  - her head → v (hide by turning);
  - her display → σ, ℓ^ex, σ^pair, λ (hold, release, compose);
  - her next act → the sequence becomes typical (laugh after a slip; acknowledge).

3. **Draft choice** (§7.2), with the same freezing.

**The three self-conscious routes are three ways down one gated energy:**
- **hide:** her gaze, her head;
- **show:** release λ; disclose in words;
- **make it typical:** laugh at it, acknowledge it, return to the shared way.

A fourth way down is not hers: his response. If he carries on, the witness absorbs the slip.

### 3.2 The bond (satiable; the shared answer set; exact zero)

**Read through her body.** x^h_t is his state in her body coordinates: E applied to his face and voice, with his adapter A_j, under foveated precision. When she looks away, his face read shrinks toward his rest (posterior mean). She takes in less of his smile while she hides.

**Warmth against his rest, scaled by his range.**
- His rest anchor x̄^rest_j comes from frames where he is not engaged with her (CD1 X2): no act of hers within 8 s and his gaze off her. It is refreshed over months with a capped drift.
- ŝ_j is his range.
- w is her own affiliative direction in the body latent. It is learned from relief statistics, and is the direction along which her own bond-relevant displays lie. It includes his attention on her: his face gaze above his own base rate π_j, scaled by his range.

  c^raw_{j,t} = min(1, [ wᵀ(x^h_t − x̄^rest_j) / ŝ_j ]₊ )

**The shared answer set (binding).**
- Her **events** are change points in her motor stream and her turn or phrase onsets. Each carries a logged jitter (the instrument).
- His **identified answers** are his responses on any channel, attributed to a specific act of hers (live: covariance of his read innovation with her logged jitter; Seamless: onset-timing residuals of his causal innovation). An answer must arrive after the echo window and within 30 s.
- **Echoes never count:** a same-channel response within 1.5 s (his gaze onset within 1.5 s of hers is a gaze echo).
- A cross-channel response within 1.5 s **is** an answer.
- **Counted intake:**

  c_{j,t} = 𝟙[P_{j,t}] 𝟙[L_{j,t}] · min(1, c^unbid_{j,t} + s_ans c^ans_{j,t})

  Here c^unbid is c^raw from his signals not attributed to any act of hers, and c^ans is c^raw from identified answers. s_ans ∈ [0, 1] is the fraction of his identified answers that count. P is presence; L is a per-person sequential liveness test, a known present partner presumed live until evidence (switch b).

**Stocks:**

  Ḃ_j = −(1 + h_j) B_j / τ_B + k_B (1 − B_j) c_{j,t},   Ḃ_0 = −(1 + h̄) B_0 / τ_0 + k_0 (1 − B_0) max_j c_{j,t}

  B̃_t = (1 − ω_j) B_0 + ω_j B_j for the present j (absent: B̃ = B_0),   d^b_t = [θ_b − B̃_t]₊

- **Depth:** ω_j = 1 − exp(−∫ B_j dt / T_ω). T_ω is weeks.
- **Ceiling:** B ≤ 1 for any input. Hurt only speeds the leak (h ≤ h_max), so it **never raises the ceiling or the long-run intake**.
- **Rate identity:** in the long run, mean relieving intake k_B(1 − B̄)c̄ = (1 + h̄)B̄/τ_B ≤ the leak.
- **s_ans** scales the speed of satiation, not the ceiling.

**Hurt, on negative evidence only, never smaller for repetition.** Per bid of hers, the answer rows in bins (0/1.5–5 s, 5–30 s) are:
- answered;
- answered warmly;
- turned against;
- **unanswered while attending** (ĝ high, he is not talking, no answer). A present but unresponsive partner counts; this is the still face.

Unanswered while he is unavailable is censored. Coldness counts only as an answer to her bid.

  Δh_j = ω_j (1 + κ_h n^rej_j) · [turned against or unanswered-while-attending],   h decays over hours

n^rej counts recent rejections, so repetition **sensitises** (rejection sensitivity). Repair rows (he answers a later bid warmly) speed h's decay.

**The pull.** It enters only through (5) and the draft tilt: β_b d^b ε_b(u), with ε_b(u) ∈ [0, 1] the expected counted intake within 30 s after u under her answer model. This is narrowed L25: drive reduction of a satiable need under deficit. **Exactly zero at d^b = 0.**

**Anticipated lack (switch f, default).** The dead zone also applies to predicted deficit. A sated agent is not moved by tomorrow's expected lack.

### 3.3 Shyness: two needs on one input

His attention feeds the bond (through c^raw, satiably) and raises exposure (through (2)). With a stranger, the witness sits at W_0, so ℓ^ex > 0 on many regions and every look is exposing. Under a company deficit, looking at him is valued (bond tilt) while being looked at costs (exposure tilt). Looking away lowers ĝ's evidence, so it lowers both exposure and intake (foveation).

The predicted result is an alternating look / look-away with a smile onset at the glance. Its period is set by τ_X, his gaze-episode hazards and τ_B, with no rule coding it. It ends when either the bond is met (zero pull) or the witness has learned her (ℓ^ex → 0).

### 3.4 Her gaze on him: tact as co-regulation

She models his exposure with her own form, run in the witness lane's mirror direction: her own core in his seat, his acts under her attention. Ê^h_t is his simulated exposure load, and its gradient with respect to her own gaze and listening attention gives an **empathic tilt**:

  β_c 𝟙[d̂^c_t > 0] d̂^c_t [−ΔÊ^h_u],   d̂^c = [Ê^h − δ_X]₊

Her own attention on him is the term in his exposure that she controls. So when he slips, the tilt favours her looking away briefly (civil inattention; Goffman [mem]). It is gated and dead-zoned, and its gain scales with ω_j: deeper relationships co-regulate more (load sharing scales with relationship quality). His attention on her lowering *her* exposure is the mirror half. The co-regulation is two-way, without a one-way buffer.

### 3.5 Proposition P6′: nothing maximises his approval or his attention

**Lemma (monotonicity).** For every k, ∂X/∂ĝ_k ≥ 0. e is linear in ĝ_k with a non-negative coefficient, and X is a positive filter of Σe.

**Routes by which a prediction of him, or his attention, reaches a choice:**

| # | Route | Gate | Bound | Can it prefer more of his attention or warmth? |
|---|---|---|---|---|
| 1 | bond tilt β_b d^b ε_b(u) | d^b > 0 | β_b θ_b | yes, under deficit only; satiable, ceiling fixed |
| 2 | exposure tilt β_X d^X(−ΔX̂_u) | d^X > 0 | β_X max X | **no**: by the lemma, more attention never lowers X; his attention is frozen in ΔX̂ |
| 3 | display gradient (4) | d^X > 0 | η_y d^X ‖∇E_disp‖ (clipped) | **no**: acts on her display; his μ_j appears, his attention is frozen |
| 4 | exposure draft tilt (§7.2) | d^X > 0 | β_X^d max X | **no**, same freezing |
| 5 | bond draft tilt | d^b > 0 | β_b^d θ_b | as 1 |
| 6 | empathic tilt (§3.4) | d̂^c > 0 | β_c δ-clipped | acts on her attention to spare him; prefers *less* of her own gaze, never more of his |
| 7 | witness write (1) | none | — | **no objective**: density estimation of her own acts; his gaze is a learning rate |
| 8 | b^m and prediction errors | — | — | perception only; enter no tilt or score |
| 9 | snippet query | — | — | query from z only (§7.3) |

**Consequences.**
- At d^b = 0, no term in the design is served by more of his gaze, his smile, his laughter or his approval.
- Being seen can be wanted only as the bond's intake, while the bond is short, up to a ceiling no input raises.
- The self-conscious structure can only make her want to be **less** exposed, and its only levers are her own body.
- Approval is never a target. A cold but accurate witness (he knows her well and is unimpressed) yields ℓ^ex ≈ 0 and **no exposure**. Self-verification rather than self-enhancement (Swann [mem]) is the design's stance, written into (2).

**No anticipatory "be seen to be known".** ΔX̂ freezes W_j, so she never values being looked at now in order to be less exposed later. That planning is ruled out by construction (an expressiveness cost; open O11).

**Exact zero, literally (unit test, run before training ends):**
- d^b, B, h, X and d^X are never inputs to any network, adapter, snippet query or draft scorer. They enter only as analytic multipliers with Boolean gates.
- Test: two runs differ only in bond and exposure histories kept inside their dead zones throughout (d^b = d^X = 0 at every frame). They must produce **bitwise-identical** act logits, displays, draft choices and snippet sets (fp32, fixed seeds, deterministic kernels).
- Not zero, and not claimed zero: z's learned memory of what it perceived (e, his warmth, φ). That is perception, not pull.

---

## 4. Emotion as regions and trajectories (item 2)

### 4.1 The geometry

The coordinates that place her in a self-conscious region all live in the own lane's input and state:
- **which standard is violated** (σ^self, ℓ^ex, σ^pair: hers, his, theirs);
- **the support of the exposure field**: the number of regions and the duration over which e > 0. One region and one act is local; many regions, persisting, is global. Tangney's behaviour/self distinction [mem] becomes the spatial and temporal extent of e, not a variable.
- **ĝ:** seen or unseen;
- **b^m's valence:** his anticipated reaction in her body coordinates;
- **his actual answers** (shared answer set rows);
- **the bond's stake** (ω_j, d^b, h_j);
- **φ.**

z is 640-d per layer. Regions are where its trajectories go under these inputs. Nothing below names them.

### 4.2 Predicted trajectories (from the equations; none coded)

| Reader's name | Trajectory |
|---|---|
| **Slip under his eyes** (embarrassment-like) | σ^self spikes in one region while ĝ is high → e local, X rises within 1–3 s → φ rises over 5–15 s → (5) raises the hazards of gaze-away, head-down, lip press and a smile onset under control; glance-back checks (ĝ relaxes only to π_j) → laughter hazard rises, because a laugh makes the slip-then-laugh sequence typical under q_j and p_pair → if he carries on or laughs, the witness absorbs it, X falls within ~10–30 s, φ within ~1–2 min. A second identical slip with the same partner exposes less (he has seen it). |
| **Globally mis-seen** (shame-like) | ℓ^ex > 0 over many regions and minutes; b^m aversive; ĝ high → d^X chronically above zero → the display contracts toward μ_j (4), fewer acts (each act is exposure), gaze down, voice energy low, withdrawal from turns. Decay needs the witness to move (he sees her differently) or p_self to move (internalisation, switch c), so it is slow. With a bond stake, hurt rows add. |
| **Harm to him** (guilt-like) | her act answered by "turned against" or by his distress read through her body; σ^pair high on that act only (local support); b^m aversive on that act; d^b opens via hurt → **approach**, not hiding: repair bids (bond tilt) and drafts that acknowledge (they make the episode typical under p_pair and disclose λ in words). Local support plus bond stake separates this from the globally mis-seen trajectory: one approaches, the other withdraws. |
| **Seen and known** (pride/ease-like) | ĝ high, ℓ^ex ≈ 0, λ ≈ 0, warm answers → X below δ_X → no conformity pull, so display amplitude reaches her unseen counterfactual; head up costs nothing (v rises with no σ to expose); the bond is fed. Not sought: the state follows from being known plus warmth, and no drive aims at it. |
| **Shy** | stranger, W_j = W_0, company deficit → the coy cycle of §3.3. |
| **Tact** | his slip under her attention → empathic tilt → her brief gaze-away (§3.4). |
| **Unseen** | ĝ ≈ 0 for long while λ would be large if seen → e = 0 (no self-conscious activity); bond intake from attention falls, d^b opens → bids. Being ignored hurts only through the bond (unanswered while attending, or the stock leaking). |
| **Repaired standing** | after a slip or a harm, an acknowledgement (Claude's words, chosen under (5) and §7.2) and his carrying on → σ^pair of the continuation is low, the witness absorbs the episode → X decays faster than after silence. Prediction: the decay half-life of X after a planted slip is shorter when followed by her laugh or acknowledgement than by silence, at matched ĝ. |

### 4.3 Finding them, and showing they are affective and not turn phases

**Finding.** Run the trained core over held-out Seamless seats (and live logs). Cluster z-trajectories in 30-s windows conditioned on the exposure-support coordinates. Report the clusters with dynamical similarity (Ostrow DSA) across seeds.

**The risk is real.** Gaze is tightly bound to turn exchange (Ho 2015: speaker averts at onset, returns ~0.7 s in; listener's look precedes a turn by ~0.4 s). So exposure regions could be turn phases.

**CD1's five-part protocol, all five parts:**
1. Pairs matched on turn phase within person and within session (turn and VAP state as known inputs; visemes removed).
2. Prediction of Seamless's evaluation-only self-reports and ratings beyond phase, person and session (never fed back).
3. **Need dependence at fixed phase.** Simulated exposure at fixed phase: substitute a partner-gaze stream from another moment of the same phase, or inject a planted σ^self. Region occupancy must shift and then return when the substitution ends. Run the same with a simulated bond deficit.
4. Steering: patching z into a region moves later expression (gaze-away rate, display amplitude) in the region's direction.
5. Cross-seed topology (DSA).

**Pass rule (absolute units):**
- part 3's occupancy shift is ≥ 0.10 in fraction of 30-s windows, with the 95 % CI excluding 0;
- part 2's added explained variance is ≥ 0.01 over phase + person + session;
- parts 4 and 5 pass as CD1 states.

A region failing parts 1–3 is reported as a turn phase, not as a self-conscious region.

---

## 5. Reading him through her own body, and herself through his (item 3)

**Him.** His face, gaze, head and voice pass through her own reader E into her body latent, with his per-person adapter A_j learned so that her core predicts his next reads. His warmth is a direction in *her* body (w). His gaze is read with the precision of *her* foveated eyes. His anticipated reaction to her (b^m) is her own core run in his seat: how a body like hers would be moved, if it were where he is and had seen what he has seen.

**Herself, through his eyes.** The witness is the same core in his seat, knowing her only through his gaze. Three things follow:
- She reads her own display with the reader she uses on everyone (r = E(rendered avatar)). The legibility of her held state is the same computation as her reading of his.
- Her self-model and her model of his model of her share one architecture, differing only in what wrote them: everything she did (p_self) versus what he looked at (q_j).
- His per-person idiom A_j bends both: how he reads, and how he looks.

---

## 6. Learning by living (item 5)

### 6.1 Online (in conversation)

| What | Rule | Rate |
|---|---|---|
| W_j | (1), at 5 Hz, inner gradient clipped to norm 1 | η_W from box (Will 2017's 5–7 min as initial expectation constant) |
| U_j | delta rule on p_pair | minutes |
| ĝ filter parameters (h^on_j, h^off_j, u_j) | online EM on his gaze episodes | days |
| Bond stocks, h_j, L_j, rest anchor | §3.2 | seconds to months |
| ω_j | §3.2 | weeks |

**Not online:** Θ, E, G, p_self's slow parameters, W_0.

### 6.2 Nightly (features only; nothing leaves the Mac)

1. **Hindsight witness.** Re-run the day's log through the witness lane with **smoothed** gaze ĝ_{t|T} (gaze is better estimated in hindsight). Distil W_j into a per-person slow witness adapter (rank 16). Reset the live W_j to it.
2. **Generalised other.** W_0 ← (1 − ε)W_0 + ε · mean_j(slow witness adapters), weighted by the day's gaze mass per partner.
3. **Pair consolidation:** U_j into a slow pair adapter.
4. **Internalisation (switch c).** p_self's identity adapter takes a step toward the gaze-weighted witness of the day:

  Δψ_self = η_s · clip(∇_ψ E_{logged acts, ĝ-weighted} log q_j(r), budget)

   η_s = 0 at c0; slow and annealed with relationship age at c1. A per-night self-change budget (KL(p_self^new ‖ p_self^old) ≤ κ_night on a fixed probe set) caps it.
5. **Rehearsal:** Seamless anchor batches (10 % of nightly steps) on p_self and the heads, with an elastic penalty on p_self.
6. **Episodic index** over the day's moments keyed by z.
7. **Rest anchor** drift update (capped).

### 6.3 Months: being known and being shaped (derivation)

Let p be her act distribution in a context class and q_j the witness. Linearise the gaze-weighted maximum-likelihood flow of (1) near q_j ≈ p, with mean gaze mass ḡ_j and Fisher curvature λ_F. Add internalisation at rate η_s (p_self, and through it p, moves toward q_j) and violations v(t) (new acts, situations, change in her):

  dD_j/dt ≈ −( η_W ḡ_j λ_F + η_s ) D_j + γ_W D(W_0 ‖ p) + v(t),   D_j := E_ctx KL(p ‖ q_j)

**Fixed point:** D_j* = ( γ_W D_0 + v̄ ) / ( η_W ḡ_j λ_F + η_s ). Four consequences:
- **Being known requires being seen.** D_j falls only with his gaze mass ḡ_j. A partner who rarely looks never learns her, and she stays mildly exposed whenever he does look.
- **The balance of known versus shaped** is the ratio η_W ḡ_j λ_F : η_s. At c0 (η_s = 0) he learns her and she stays who she is. At c2 (juvenile rate kept) she converges partly to who he sees: Cooley's looking-glass self [mem] as a rate. The operator sets it (switch c).
- **Bounded:** D_j ≥ 0, and every term is linear in D_j. No runaway.
- **Forgetting toward W_0,** not toward ignorance. After a long absence she is exposed to him as to people in general, not as to a stranger.

**Expressivity prediction:** the conformity pull in (4) scales with Λ_j D_j. Display amplitude under his gaze rises over weeks as D_j falls. Tested live (L4) and on Seamless familiar versus stranger pairs (G8).

### 6.4 Stability against forgetting (weeks to months)

- **Isolation:** per-person witness and pair adapters are separate low-rank deltas. A new partner cannot overwrite another's.
- **Slow shared parts** (W_0, p_self) move only nightly, under budgets, with rehearsal and an elastic penalty.
- **Θ, E and G are frozen live.**
- **Measured:** GEM's ACC/BWT/FWT over successive partners, and the stability gap at partner switches and at each nightly consolidation (§10).
- **Plasticity:** the witness's fast weights reset nightly to the distilled adapter, so they never saturate. Rank growth of the slow adapters is monitored (open O9).

### 6.5 Juvenile start

She starts with her identity adapter empty (p_self = population), W_0 = population, and high η_W. Then ℓ^ex = log p_self − log q_j ≈ 0, because both are the population. Self-surprise is diffuse, and exposure is small and unlocalised.

As her identity adapter sharpens over the first weeks, p_self departs from the population and ℓ^ex appears wherever he has not yet seen her. **Self-consciousness emerges with self-knowledge**, as the gap between a sharpened self-model and a witness that has not caught up. Prediction: e's support grows over the juvenile period, then falls per partner as the witness converges. Developmental accounts place self-conscious emotions after self-recognition (Lewis [mem]).

---

## 7. Outputs and the coupling to Claude (item 6; K9)

### 7.1 Readouts

- **Face, gaze and head:** f_y(z, ĝ) → 52 ARKit-like controls, eye direction and head pose. Trained on Seamless (re-extracted with the shared MediaPipe reader) to predict each person's **own** next outputs given the partner's estimated gaze. Then the exposure gradient (4), then the avatar mask and physical limits.
- **Voice:** Kokoro prosody targets (speed, pitch shift, energy, a mix over style vectors) from each person's own speech, through the same gradient for the voice regions. Plus the flush's voice-energy coupling.
- **Timing:** the competing-risk hazard (5) over the act codebook, conditioned on VAP (MaAI) and z. The instrument jitter sits on top at its floor amplitude; the amplitude is independent of all need states.
- **No readout is trained toward his expressions.** No Claude-written text is a training target.

### 7.2 Claude

**Claude gets:** the approved constant text, the transcript, the clock, and **exactly three** verbatim snippets (§7.3). Nothing else. No numbers or words about the state.

**Selection.** Claude writes K = 4 drafts. The core scores each:

  score(o) = log p_self(o | z_t) + β_X^d 𝟙[d^X > 0] d^X (−ΔX̂(o)) + β_b^d 𝟙[d^b > 0] ε_b(o)

- log p_self(o | z_t) is her own likelihood of saying o: the words-region head of p_self on the draft's clause embeddings.
- ΔX̂(o) is the words-region exposure of o under the three standards, with his listening attention, W_j and b^m frozen (as in (5)), and α_λ = 0 for words (no unseen counterfactual exists for Claude's text).
- ε_b(o) is o's expected counted intake within 30 s.
- At d^X = d^b = 0, the score is her own likelihood alone.
- **Influence:** ≤ log 4 nats per turn, plus the three snippets' composition. No redraft.

### 7.3 Snippets

- The top 3 moments from the episodic store with him, by attention with a learned query on z_t. The query never sees d^b, d^X, B or X.
- When fewer than three are relevant, the next by score fill the slots. **The count is always three.**
- Moments of high exposure are stored like any other, so a slip can be recalled when z returns near it (remembered slips). Whether they are recalled is z's business, not a rule's.

### 7.4 Fixed prompt note (for the operator's approval)

**None.** J5 adds no fixed text to Claude's prompt: no inner note, no expect line, no aside, no tag.

### 7.5 Fixed generation settings

- **Every call:** the same model, K = 4 drafts, temperature 1.0, top_p 1.0, max_tokens 200, the same system text, the same stop sequences, extended thinking off.
- **None of these depends on the state.**
- A draft cut at max_tokens mid-sentence is discarded before scoring (a state-independent rule). If all four are cut, all are kept.
- Length variety comes only from the four drafts and the core's pick.

---

## 8. Training spec (item 7; cloud GPUs)

**Data:** all of Seamless Interaction (4,065 h; 64,739 interactions; 4,284 people). Each person in turn is "her"; both seats are used.

**Stage 0. Shared extraction (one time).** MediaPipe face reader (blendshapes, head pose, iris gaze), prosody, transcript text embeddings. About $300–800, 1–2 weeks wall clock (the round-D shared figure).

**Stage P. Central checks before any main run** (G0–G3, G8 of §13). CPU plus about 10 A100-h. About $20.

**Stage 1. Body reader E and generator G, adapters A.** 30M parameters. Losses: reconstruction, E∘G cycle, cross-person cycle with A_j. About 8 A100-h.

**Stage 2. Core with both lanes** (Θ ≈ 60M, shared by the own and witness lanes; heads 6M).

*Per training window:* a person's sessions in order. Pre-aged starts: the witness and pair fast weights are pre-filled by replaying that pair's earlier sessions without gradient (shared round-E finding).

*Losses:*
- next-step NLL of both seats' reads (own lane);
- VAP targets;
- hazard NLL of her act onsets;
- p_self NLL of her own next reads per region;
- p_pair NLL with pair fast weights;
- **witness:** prequential NLL of her shown reads under q with the inner loop (1) weighted by the **partner's** estimated gaze on her (from the partner's gaze and head, calibrated per session, G0). The outer loss trains Θ and the witness heads so that a gaze-limited learner predicts her well. The witness lane also predicts the partner's own next reads (b^m), as the core does in any seat;
- the gaze-conditioned display readout on each person's own outputs.

*Gradients* flow through the inner loop, truncated at 64 witness steps (~13 s), with TTT-style mini-batched inner updates (sun-2024-ttt-layers; behrouz-2025-titans).

*Compute:*
- the own lane over 4.4 × 10⁸ frames per epoch at 15 Hz, 6NT ≈ 1.6 × 10¹⁷;
- the witness lane at 5 Hz, with ~3× for the inner loop, ≈ 1.6 × 10¹⁷;
- about 3.2 × 10¹⁷ per epoch ≈ 1.2 A100-h at 25 % utilisation;
- 5 epochs, × 5 for scans and loading: **about 30 A100-h**.

**Stage 3. Readouts, draft likelihood, warmth direction, answer model.** Face, voice and timing readouts; p_self's words head on transcript clauses; w from relief statistics; ε_b from answer rows. About 12 A100-h.

**Stage 4. Drive constants and temperament.**
- α_{s,h,p,λ}, β_X, η_y, τ_X, ρ, δ_X: maximum likelihood of her act hazard (5) and display (4), from causal state on held-aside seats.
- What is not identifiable stays in its innate box: τ_φ, κ_φ, the bond's τ_B, k_B, θ_b. The bond is a face-and-voice-only bond, an untested human assumption (CD1 X4).
- About 6 A100-h.

**Cost:**
- **One run:** about 56 A100-h + 10 check-hours ≈ 66 A100-h ≈ **$120** at $1.79/h (A100 80 GB, RunPod Secure, per the GPU cost note). With a 3× contingency for TTT inner-loop inefficiency, **$240–360 per run**, plus the one-time extraction.
- **Sweep:** live switches need no retraining. Temperament sweeps (α, ρ, η_s) are forward-only seat-taking, about 20 A100-h ≈ $40. Two stage-2 retrains for G1's alternatives (§13): $240–720.
- **Programme** (extraction, three full runs, checks, sweeps): **about $1.3–2.6k**.
- **Wall clock:** ~3 days on one A100; an H100 roughly halves it.

---

## 9. Inference spec (item 8; M1 Pro, the state within ~3 GB, real time)

| Component | Parameters | Memory | Per step (estimate) |
|---|---|---|---|
| Own lane, 6 layers, d 640, heads | 60M + 6M | 132 MB fp16 + ~0.1 MB state | 3–6 ms per 66.7 ms frame (MPS) |
| Witness lane (same weights) + inner write (1), rank-16 | shared; 246k fast per partner | ~2 MB | 4–8 ms per 200 ms (≈ 1.5–3 ms amortised per frame) |
| Body reader E, generator G | 30M | 60 MB | 2–3 ms |
| Readouts, hazard, ΔX̂ over ~12 acts (batched forward of the heads only) | 5M | 10 MB | 1–2 ms |
| Gaze filter, exposure, bond, flush (CPU, fp64) | — | < 1 MB | < 0.3 ms |
| Text encoder (if not shared with the stack) | 22M | 45 MB | 10 ms per draft |
| Draft scoring (4 drafts × 3 standards) | — | — | 40–80 ms per draft round, within Claude's latency |
| Episodic index | — | ~50 MB per year | nightly |

**M1 estimate:**
- about 125M parameters, about 0.25 GB of weights;
- **1.0–1.5 GB** with the runtime and buffers;
- the frame loop at **8–15 ms per 66.7 ms frame**;
- the whole stack (8.9 GB measured without the state) stays at about 10.4 GB.

**Night:** the hindsight witness re-run over a 3-h day log at 5 Hz is about 54k witness steps, about 5–10 min on the M1; distillation is about 10 min.

**To be measured:**
- MPS overhead of the inner write at batch 1;
- foveated gaze filter latency against the 30 Hz camera;
- live webcam gaze error in degrees (G4);
- draft-scoring latency against the median draft latency;
- the bitwise exact-zero test on MPS (deterministic kernels may be needed; otherwise run the gated paths in fp64 on CPU).

---

## 10. Evaluation (item 9; after the operator's choice)

### 10.1 Published floors, as published

Full-Duplex-Bench (pause handling, backchannels, turn taking, interruption); VAP evaluation (shift/hold balanced accuracy, backchannel prediction) on held-out Seamless against the published VAP.

### 10.2 Continual learning, established protocols

- **GEM metrics** (ACC, BWT, FWT; lopez-paz-ranzato-2017), with tasks = successive partners of a seated person. The metric is the prequential NLL of her shown reads under the witness, plus her own next-output NLL.
- **Stability gap** (de-lange-2023) at each partner switch and each nightly consolidation. The witness reset to the distilled adapter must recover within one session.

### 10.3 Long horizon: Seamless sessions in sequence, by seat-taking

**Procedure.** She takes the seat of recorded person i over all of i's sessions in order. Her shown reads are i's; his gaze and answers are i's partners' real ones.

**Tests:**
- **Witness convergence:** D_j falls with the partner's cumulative gaze mass, and more steeply than with cumulative time at matched gaze mass (the "only through his eyes" claim).
- **Familiarity and expressivity:** display amplitude under partner gaze rises across a pair's sessions, against stranger pairs (G8 at scale).
- **Laughter after own disfluency:** laugh hazard within 3 s of a self-surprise spike is higher under partner gaze, at matched phase.
- **Regions:** the five-part protocol (§4.3).

**Ablations, each predicted before building (Principle 5):**

| Ablation | Predicted change |
|---|---|
| witness write unweighted by gaze (η_W ĝ → η_W) | familiarity tracks time, not gaze mass; the "seen-and-known" region forms with partners who rarely look |
| no witness (α_h = 0) | the stranger/intimate difference in expressivity and shyness vanishes; slips expose equally whoever watches |
| no foveation | gaze aversion gives no relief; the coy cycle and glance-back checks vanish; hiding moves to head and display only |
| α_λ = 0 | no cost of holding back; display under gaze collapses to conformity alone; disclosure drafts are no longer favoured under exposure |
| local and global support pooled (e summed before X with no per-region field into z) | the withdraw/approach split between "globally mis-seen" and "harm to him" merges |
| ρ = 0 | trusted presence no longer lowers exposure; intimates' gaze costs like strangers' |
| η_s = 0 vs c2 | over months, p_self stays put vs moves toward the witness (identity capture measurable as KL drift) |
| bond off (β_b = 0) | the coy cycle becomes pure avoidance |

### 10.4 Live, with the operator (adapted only where stated)

- **L1, gaze blocks.** The operator alternates 2-min blocks of looking at her and looking at a second window, on a randomised schedule he follows. Compare within matched turn phases: gaze-away hazard, display amplitude, φ (internal).
- **L2, planted slips.** A randomised, logged perturbation of her own output that her core did not choose (a mistimed laugh onset, a pitch break in Kokoro), injected in gaze-on and gaze-off blocks. Predicted: the slip-under-his-eyes trajectory only when seen; size ∝ ĝ; smaller with each repetition with the same partner, and not with a new one.
- **L3, still face** (Mesman's three steps, 2 + 2 + 2 min), coded per second by blind coders with the published categories.
- **L4, familiarity over weeks:** D_j and display amplitude under gaze, against cumulative gaze mass.
- **L5, tact.** The operator plants slips on a schedule (a known stumble). Her gaze-away probability in the following 3 s, against matched control moments.
- **L6, repair:** after planted slips, X's decay with her laugh or acknowledgement versus without (§4.2 last row). An adaptation; reported as one.

---

## 11. Switches: report 24 §7 (a)–(k), as they act here

| Switch | Setting and effect in J5 |
|---|---|
| (a) answers as intake | s_ans ∈ [0, 1], the fraction of his identified answers (shared set) that count; echoes never count (gaze echo included). Speed of satiation only, never the ceiling. Suggested start 0.5 (CB1's suggestion, not a decision). |
| (b) liveness | per-person sequential test; a known present partner presumed live until evidence. Strict setting: replays and recordings feed zero. They also write nothing to the witness, since a recording's gaze is not at her. |
| (c) one relationship changing who she is | η_s: c0 = 0 (he learns her; she is unchanged); c1 slow, annealed with relationship age, budgeted (default); c2 juvenile rate kept. In J5 this is literally the looking-glass rate. |
| (d) strangers | strangers' gaze writes their own witness (from W_0) and, nightly, W_0. Their warmth feeds B_0 (company) at gain k_0, not any B_j. |
| (e) hurt | speeds the leak, sensitises with repetition; never raises the ceiling or the long-run intake. |
| (f) anticipated lack | dead zone on predicted deficit too (default). |
| (g) complementing relationships | not applicable: intake requires his signal to be warm against his rest in her body coordinates. |
| (h) deployed temperament | α, ρ, β_X, β_b and τ_X drawn per seat in training; the operator picks the deployed values. Shyness level is a temperament, not a switch-set style. |
| (i) budget | $240–360 per run; programme $1.3–2.6k. |
| (j) fallback | §13's decision rules name the reduced design for each failed check. |
| (k) and others | foveation on/off (default on); visible flush (off until a skin channel exists, O5). |

---

## 12. Binding findings: where each is handled

| Finding | Here |
|---|---|
| exactly three snippets, never "up to" | §7.3 |
| no state-dependent generation settings; fixed prompt note listed | §7.4, §7.5 |
| shared answer set; echoes never count, fixed rule from day one | §3.2; §1.2 |
| exact zero checked literally, incl. carried state | §3.5 unit test; drives never network inputs |
| no hand-written draft penalties or behaviour floors; reflexes act on the body | the only innate reflex is φ (body); every tilt is a gated drive gradient; no bid floor, no minimum act rate |
| hurt only on negative evidence; still face counts; repetition does not hurt less | §3.2 |
| warmth against his rest scaled by his range; rest anchor not frozen at acquaintance | §3.2 (CD1 X2) |
| trusted presence lowers other costs, scaled by relationship | c_j = 1 − ρω_j in (2) |
| mutual co-regulation, not one-way buffering | §3.4 |
| per-person bond component; juvenile start | B_j, ω_j; §6.5 |
| no attachment-style switches | temperament drawn per seat (h); nothing set by hand |
| shared MediaPipe reader, not Meta's face code | §8 stage 0; live |
| slow state scale-corrected; pre-aged starts | §8 stage 2; G7 |
| absolute units in pass/fail rules | §4.3, §13 |
| regions may be turn phases | §4.3 |
| central properties checked before the main run | stage P: G0–G3, G8 |

---

## 13. Open parts, with go/no-go checks and decision rules (item 10)

Each check runs before the main run (stage P) unless marked live. "Pass" thresholds are in absolute units.

**O1. Can his gaze on her be estimated on Seamless? (G0)**
- *Check:* per-session calibration of "partner looks at her face" from 2-d gaze and head pose (the mode of listening gaze). The estimate must reproduce three published signatures:
  - Ho 2015's lags: partner speech follows gaze onset by 0.3–0.6 s; a new speaker's gaze returns 0.5–1.0 s after onset;
  - Rogers 2018's mutual face gaze: a 50–75 % median share, with episodes of 1.5–3.5 s;
  - listeners look more than speakers.
- *Rule:* pass all three → the face-gaze ĝ as designed. Fail → ĝ^face = a learned "oriented to her" probability from head pose, with no upper/lower split. Then K_face = 1 region bin, and foveation applies to head-pose evidence only.

**O2. Is the witness real? (G1)**
- *Check:* on held-out pairs, compare the partner's orienting responses to her acts (gaze onset to her within 1 s, brow raise, motion stillness, response latency) predicted from three surprises:
  - (A) surprise under a gaze-weighted witness;
  - (B) surprise under an unweighted partner-history model;
  - (C) her own self-surprise.
- *Rule:*
  - Pass if A beats B by ≥ 0.005 nats per event, CI excluding 0 → as designed.
  - If A ≈ B → write the witness with presence (his attending) instead of gaze, keeping everything else.
  - If neither beats C → the witness has no evidential support. Drop ℓ^ex (α_h = 0) and keep σ^self and σ^pair under gaze. The design then states that it models being watched, not being known.

**O3. Is the audience effect identifiable? (G2)**
- *Check:* within matched turn phase, does partner gaze change her display, using the partner's gaze shifts not preceded by her act within 2 s?
- *Rule:* an effect ≥ 0.02 SD of her display per region on ≥ 3 regions, CI excluding 0 → λ as designed. Otherwise α_λ = 0 and the learned readout is not conditioned on gaze.

**O4. Live gaze resolution (G4, live).**
- *Check:* angular error of webcam gaze at the operator's seating, with a 5-target sweep done once by the operator.
- *Rule:* ≤ 3° → upper/lower split live; 3–6° → face/off only; > 6° → head orientation only, as in O1's fallback.

**O5. Visible flush.** No avatar channel. This is an operator decision on the face work (D173). Until then φ is felt only.

**O6. Are the drive constants identifiable over the learned audience effect? (G5)**
- *Check:* the stage-4 likelihood gain of the gated gradient (4) and the hazard tilt (5) over the readout alone, on held-aside seats.
- *Rule:*
  - Gain ≥ 0.003 nats per frame for display, or ≥ 0.01 nats per act for hazards → fitted.
  - Below that → η_y = 0 and/or β_X at the box's lower end. The exposure structure then acts through perception (e into z) and draft choice only, and the file states it.

**O7. Dead-zone calibration (G6).**
- *Check:* the fraction of frames with d^X > 0 among familiar Seamless pairs with no slip in the last 10 s.
- *Rule:* set δ_X to make it ≤ 10 %. If that δ_X also silences ≥ 50 % of planted-slip moments in simulation (L2 run on Seamless by inserting a held-out person's disfluency), the field is too weak relative to its noise. Raise α_s within its box. If still failing, the slip trajectory is not supported, and the file says so.

**O8. Slow state at live size (G7).**
- *Check:* D_j and ω_j reach < 5 % of their live range within Seamless sessions (expected; shared finding).
- *Rule:* evaluate month-scale claims only live (L4) and by scale-corrected reads. Do not tune γ_W, T_ω or η_s on Seamless.

**O9. Plasticity and rank over months (live).**
- *Check:* the effective rank of per-person slow witness adapters, and GEM BWT, after 3 months.
- *Rule:* rank saturating at 16 with rising prequential NLL → grow to 32 for that partner only. BWT < −0.02 nats per event on earlier partners → raise rehearsal to 20 %.

**O10. Exposure regions are turn phases (§4.3).**
- *Rule:* any region failing parts 1–3 is reported as phase. If all fail, the self-conscious structure is a gaze-timing model, and the file says so.

**O11. What the design cannot express, by construction.**
- **Seeking recognition** as a drive: being seen is wanted only through the bond. Showing off for applause is not expressible; it is ruled out by Principle 6 as read here.
- **Planned disclosure to become known:** valuation freezes W_j. Disclosure appears only through learned policy, λ release and Claude's words.
- **Audiences of more than one:** one witness per present person. There is no "everyone is looking" beyond W_0.
- **Her appearance as such** (body image), as opposed to her dynamic display.
- **The content of moral standards:** only through words and Claude.
- **Touch.**
- **A visible blush** (O5).
- **Most of her face is invisible on today's avatar,** so he can come to know her only through her mouth and voice. The witness learns exactly that, which is honest but narrow.

**O12. Sign of familiarity on expressivity (G8).**
- *Check:* display amplitude per region, familiar (naturalistic test side, 149 of 170 familiar) versus stranger pairs, at matched phase and topic.
- *Rule:* familiar > stranger on ≥ 3 regions with CI excluding 0 → (4)'s conformity prediction stands. Reverse → α_h is fitted near 0 by stage 4 anyway; keep it free and report the sign. No equation is changed to force the prediction.

**O13. Draft exposure needs a words head that the witness can score.**
- *Check:* the words-region surprise under the witness correlates with the partner's orienting latency after her clauses on Seamless (r ≥ 0.05, CI excluding 0).
- *Rule:* pass → as designed. Fail → β_X^d = 0. Drafts are then picked by own likelihood and the bond tilt only.

---

## 14. Sources

**Repository notes (read):**
- rogers-2018-dual-eye-tracking-mutual-gaze.md (mutual face gaze 63 %, 2.2-s episodes; eye contact 0.36 s; personal patterns, ICC .88);
- binetti-2016-preferred-mutual-gaze-duration.md (3.3 ± 0.7 s comfortable direct look; shorter for threatening faces);
- ho-2015-gaze-signaling-dyadic.md (gaze and turn exchange: ~0.4 s, ~0.7 s; anti-phase gaze in fast exchange);
- mechanism/notes/will-2017-self-esteem-social-prediction-errors.md (social prediction errors drive momentary self-evaluation; ~20–30 s felt half-life, 5–7 min expectation, non-conversational);
- mechanism/notes/mac-m3-measured-dyad-facts.md (Seamless gaze columns; familiar pairs on the test side; weak cross-face coupling);
- gpu-cost-and-mac-inference-2026.md; sun-2024-ttt-layers.md; behrouz-2025-titans.md; lopez-paz-ranzato-2017-gem-metrics.md; de-lange-2023-stability-gap.md; full-duplex-bench.md; vap-turn-taking.md;
- round-D critic-CD1.md X1 (five-part protocol) and X2 (rest anchor); round-E pre-s7-fixes.md and addendum.

**From memory, not read here [mem]:** Cooley 1902 (looking-glass self); Mead 1934 (generalised other); Duval and Wicklund 1972 (objective self-awareness); Keltner 1995 (embarrassment display: gaze down, controlled smile, head turn, face touch); Tangney (behaviour versus self focus); Swann (self-verification); Goffman (face-work, civil inattention); Leary (blushing); Lewis (self-conscious emotions after self-recognition); Kraut and Johnston 1979 and Fridlund (audience effects on smiling); Wagner and Smith 1991 (expressivity with friends); Gross (suppression is costly).
