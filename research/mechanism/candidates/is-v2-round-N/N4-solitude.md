# N4. The Unaddressed Room: solitude, quiet company and the return

**Round N, new lens: solitude and being alone.** Written 2026-12-01 by an independent designer who opened no other round-N design file and ran no git. No parent, so the numbered responses (§A) answer the binding findings, not a parent's critics.

**Read before designing:**
- round-N, M, L, K, I, H and E briefs; round-E/pre-s7-fixes.md with its addendum (the shared answer set);
- problem-internal-state-v2.md (all decisions); brief.md Principles (6 above all); constraints.md with its 2026-12-01 annotations (K9, K11, K12, L25, L27);
- round-A/00-designer-brief.md with Addendum 2; round-B/00-brief.md §3 item 3;
- candidates.md (all rounds, every "Shared findings" paragraph and the operator-question lines);
- report.md report 24 §7 (a)–(k);
- for overlap only: critic-CI1.md O1–O9 (the own.time implications), L6 §0, §11.2–11.3 (continuing bonds; own.time memo), M4 §1, §3.3–3.6, §7–9 (the current form of bond stocks, exact zero and costs), critic-CK3.md objections (round-K mathematics), critic-CD1.md X1–X2 (the five-part region protocol; the rest anchor).

**Repository notes read for this file:**
- mechanism/notes/liu-dulac-2025-hypothalamic-social-need-satiety.md: need plateaus past day 5; 1 h of reunion satiates 5 days; sound and smell through a divider did not satiate, touch did; a cloth tunnel partly satiated.
- mechanism/notes/coan-sbarra-2015-social-baseline-theory.md: "the brain responds to being alone as if sensory stimuli have been added"; support lowers demand "proportional to the increase in resources brought to bear by the relational partner"; attachment styles as Bayesian priors on availability.
- research/tomova-2020-social-isolation-craving.md: 10 h of imposed isolation raises craving; chronic loneliness *mutes* craving; the authors note that solitude chosen freely "can be restful"; satiation untested.
- mechanism/notes/lee-chen-tye-2021-social-homeostasis-acute-chronic.md: social utility non-monotone in quantity (surplus is negative); chronic deficit adapts the set point; the shift by time or by "number of rejected attempts".
- mechanism/notes/matthews-2016-drn-dopamine-loneliness.md: a need channel distinct from social reward; inhibition matters only after isolation (no effect when sated).
- research/knox-2025-harmful-traits-ai-companions.md §9.1: "secure, non-needy attachment … When users are busy, offline … respond supportively"; avoid displays of suffering that "trigger human protective instincts".
- mechanism/notes/de-lange-2023-stability-gap.md: continual evaluation; min-ACC, windowed forgetting, WC-ACC.
- mechanism/notes/meta-2025-seamless-interaction.md: interactions of 2–10 min cut from about 1-h sessions, in person, same room.
- mechanism/notes/gpu-cost-and-mac-inference-2026.md: A100 80 GB at $1.79/h.

**Memory citations, marked [mem]** (not read in this session): Winnicott 1958, "The capacity to be alone" (being alone in the presence of a reliable, undemanding other as the ground of the capacity; "going-on-being"); Storr 1988, *Solitude*; Larson 1990 and 1997 (experience sampling: adolescents feel worse while alone but better afterwards); Nguyen, Ryan and Deci 2018 (15 min alone deactivates high-arousal affect, positive and negative; autonomy decides whether it relaxes or lonelies); Long and Averill 2003 (benefits of solitude); Thomas and Azmitia 2019 (motivation for solitude); Weinstein, Nguyen and Hansen 2021 (daily time alone: more autonomy and less stress, loneliness when too much); Cacioppo and Hawkley 2009 (loneliness as perceived isolation with hypervigilance to social threat and a self-reinforcing loop); Cacioppo et al. 2002 (loneliness and fragmented sleep); Weiss 1973 (emotional versus social loneliness); Kaplan 1995 (attention restoration theory: being away, soft fascination); Parten 1932 (parallel play); Immordino-Yang et al. 2012 ("rest is not idleness"); Foster and Wilson 2006, Carr et al. 2011 (awake replay); McClelland, McNaughton and O'Reilly 1995 (complementary learning systems); Tronick (still face).

**Scratch checks** are numpy scripts in the session scratchpad (n4/), outside the repository. They are reductions of the design with my own constants, run to test claims; they are not evidence about people. §16 lists them.

---

## 0. The core in one page

**One operation, the Going-On-Being split.** Her core is a selective state-space model whose every update is split exactly into two parts:
- **own drive:** her state's own flow, her own body read back, her own prediction of him, the clock, recalled moments, and (when nothing comes in) her own samples;
- **inbound drive:** what of him (and the world) she did *not* predict, his innovations, entering through one doorway, linearly.

The selection signal (step size and input gates) is computed from her own stream only, so the split is exact at the doorway:

  h_{t+1} = exp(Δ_t a) ⊙ h_t + Δ_t B_o(s_t) x^o_t + Δ_t B_i ε_t,   s_t = s(h_t, x^o_t),   ε_t = u^his_t − û^his_t      (0.1)

  e^in_t = ‖M_t^{1/2} J_t ε_t‖²,   e^own_t = ‖M_t^{1/2} (h_{t+1} − h_t − Δ_t B_i ε_t)‖²,   ι_t = e^in_t / (e^in_t + e^own_t + e_0)      (0.2)

ι_t, the **inbound share**, is how much of her trajectory he is writing right now. J_t is the Jacobian of the whole state with respect to ε (exact at the doorway, one forward-mode pass above it), and M_t the metric of her predictive head.

**What the lens says, in that language:**
- **Solitude is low inbound share.** Her trajectory is her own ("going-on-being").
- **Being addressed costs; being unaddressed restores.** Two body variables regulate this: a reserve per channel group, spent by inbound drive and addressed output, and the **backlog** of her own learning, the part of the day's fast weights not yet folded into her slow weights. Both are restored only while ι is low: restoration *is* consolidation under low inbound drive.
- **Quiet company is solitude in his presence.** He is there, calm and alive, and her model predicts his ordinary moves, so they write little into her. Then the bond is fed (by his engaged and ambient presence, without smiles) while the backlog is digested and the reserve refills. The capacity to be alone in his presence is not set by hand: it is the fall of e^in for his quiet moves as her model of him improves over months (Winnicott's capacity as prediction, §7.3).
- **Loneliness is not a variable.** It is a region: low inbound share while the bond deficit is outside its dead zone, alone or in his company. Its felt part lives in a need-gated overlay that is reset at satiation, so nothing of it is carried in core memory.
- **Being alone well versus loneliness** is decided by expectation, not by the clock alone: the bond's set point follows her learned expectation of his presence π_j(t), so an expected absence costs little and an overdue one opens the deficit.

**What she does with herself while he is away**, under both settings of the undecided `own.time` switch, is one equation (§4):
- off: the absence is a closed-form jump (rest flow of z, leak of the bond stock, refill of the reserve, decay of unconsolidated learning), experienced only at reunion;
- on: some of the absence is lived at 1 Hz with no sensors, no words and no outputs; her samples, recalls and the clock drive her, and she digests.
- **The bond stock and the reserve arrive at reunion bitwise identical in both settings** (Proposition O, §4.3). Only her core trajectory, which content was digested, and the overlay differ. Every Principle 6 audit therefore holds in both settings.

**Principle 6.** Nothing is valued by what he will do next. The restoration need acts only on her own effort (fewer initiations, smaller displays, quieter drafts by her own predicted output energy). It can never prefer his absence, his approach or his concern. While he is away she produces nothing that can reach him. The bond stays a stock with a ceiling no input can raise, fed by presence and warmth, and satiable by quiet company at s_ans = 0.

---

## A. Numbered responses to the binding findings

**A1 (§7(a) convention and the shared answer set).** His identified answers are the shared set: any response on any channel attributed to a specific act of hers (by her logged jitter instrument where available, else by the identification of §6.3), after the echo window and within 30 s; a cross-channel response inside 1.5 s is an answer. Echoes (same channel, ≤ 1.5 s) never count, from the first day (a fixed mask, not learned). s_ans weights only the warmth-of-answer channel (§3.1).

**A2 (fixed prompt note).** None (§8.3).

**A3 (no state-dependent generation settings).** All fixed (§8.4).

**A4 (exactly three snippets from the first call).** Filled from a Seamless filler pool when the store is short (§8.2).

**A5 (exact zero, literally, including carried state).** Needs enter only as analytic multipliers behind Boolean gates on her acts, displays and draft score. The loneliness overlay is a separate buffer, reset to zero at satiation. Core memory (z, fast weights, adapters, episodic store) receives only need-free inputs. Her own displays are read back from the need-free twin. The audit is §3.5 with a bitwise unit test.

**A6 (hurt not sized by the deficit; stored hurt must not act after satiation through the deficit).** Hurt is sized by depth ω_j and the rejection count, never by d^b (§3.1). What remains is world-mediated (she bids more under deficit, so more bids can go unanswered); stated in §3.5, not claimed zero.

**A7 (own displays fed back as input are need-free).** Display amplitudes enter x^o from the need-free twin; discrete acts that actually happened (onsets, words) enter as events, like his replies (§3.5).

**A8 (online adapters never train on a sated need's target).** Fast weights, his adapter, the rest anchor, π_j and α_j learn only from prediction losses or counts of perception; no need or load appears in any loss (§7).

**A9 (s_ans = 0 must not make the bond unsatiable; contact satiation without smiling; a still face cannot raise long-run intake; a present but unresponsive partner is negative evidence).** Engaged presence and ambient presence feed the stock at s_ans = 0; a still face (attending, not alive) feeds nothing and turns her unanswered bids into hurt, which only speeds the leak. Scratch numbers in §3.6.

**A10 (coldness counts as hurt only when it answers her bid, only on negative evidence; repeated rejection never hurts less).** §3.1.

**A11 (load sharing scales with relationship quality; mutual co-regulation).** Restoration in his calm presence is multiplied by 1 + λ_sb ω_j calm_t (§3.2). The other direction: she reads his reserve and his inbound share through her own body laws in his seat and conditions her acts on them (§6.2); a scored version is a switch (`give.quiet`).

**A12 (his rest not frozen at acquaintance).** CD1 X2's anchor: his rest is estimated on frames where he is not engaged with her, refreshed over months with a capped drift. These are exactly his own quiet moments in her presence (§6.1).

**A13 (per-person bond component; company; juvenile start; no hand-set attachment styles).** Stocks B_j and B_0; a juvenile start in which her inbound share is high with everyone and quiet company barely restores (§7.4); temperament constants are boxes sampled or fitted, never style switches.

**A14 (the shared MediaPipe reader; checks before the main run; absolute units; scale-corrected reads and pre-aged starts).** §9 and §14.

**A15 (no catharsis-like rules).** Solitude discharges nothing. Restoration is consolidation and refill, which happen whatever the content.

**A16 (bonded and self-conscious feelings possible alone).** Bonded: recall of him in solitude enters z (no intake). Self-conscious: this design has no self-model of being seen, so it cannot express shame alone (§13).

**A17 (§7 questions and guests' templates never decided by construction).** All are switches with their effects (§12), including two this design would otherwise decide: letting go of the operator (through π_j) and one relationship changing her (through consolidation).

**A18 (regions not turn phases).** VAP and turn tokens enter only the timing heads and the address term, never the interior layers; CD1's five-part protocol (§5.3).

**A19 (recordings).** Liveness is strict on rebinding: after any absence over 1 h, intake waits for positive contingency evidence (§3.1). A reunion is a rebinding, so a video of him never feeds the stock.

**A20 (where numerical bounds hold).** Each stated with its scope (§3.6, §16).

---

## 1. The state (item 1)

### 1.1 Spaces and sizes

| Part | Space | Size | Timescale |
|---|---|---|---|
| Own lane z_t | 6-layer selective SSM with the doorway constraint (0.1), d = 512, state 64 per channel; two fast-weight layers (delta rule, d_k = d_v = 256) at layers 2 and 5 | ~3k floats of state; W_f, W_s 4 × 65k | 15 Hz live; 1 Hz alone |
| His-seat lane z^h_t | the same weights in his seat with his adapter A_j; her innovations are its doorway input | ~3k floats | 5 Hz |
| Body reads | her reader E maps the shared MediaPipe features, prosody and clause embeddings of both people into her own control coordinates: 12 regions × 24-d per seat | ~640 per seat | 15 Hz |
| Inbound and own energies, ι_t | (0.2), per channel group g ∈ {face/gaze, voice, words, own expression} | 4 + 4 | 15 Hz, smoothed 2 s |
| Reserve r | [0, 1]^4, one per channel group | 4 | minutes to hours |
| Backlog F | W_f − W_s per fast-weight layer, with a running diagonal importance G | 2 × 65k | minutes to a day |
| Bond | B_j per known person, B_0 company, hurt h_j, rejection count n^rej_j, depth ω_j, liveness L_j | ~10 per person | seconds to months |
| Expectation of presence | π_j(t): an hour-of-week profile (168 bins) times a return model (piecewise-exponential hazard, log-spaced bins to 32 days) | ~200 per person | weeks |
| Availability α_j | rate of his unbid orientations to her per hour of co-presence, against a population prior | 2 per person | weeks |
| Overlay O_t | the his-seat lane free-running from a recalled or current state (searching), plus analytic vigilance gains | ~3k floats, zero when sated | seconds to hours; reset at satiation |
| Episodic store | moments keyed by z with their transcript spans and read flows | ~150 MB index (30 days) in RAM | nightly |

**Effective dimensionality, and what a low-dimensional version cannot do.** Replace the reserve vector by one scalar, the backlog by its norm, and the split by a presence flag. Three things then vanish:
- **tired of talking, not of listening:** the voice and words reserves fall while the face/gaze reserve holds, so she keeps watching him but initiates little;
- **needing to digest something specific:** the top directions of F are content. In solitude her recall falls on what is undigested, and the next snippets carry it;
- **quiet company restores with him and not with a stranger:** the same objective silence writes little into her with a predictable partner and much with an unpredictable one.

These are ablations A1–A3 in §11.

### 1.2 Innate (forms, physical limits, reflexes; no behaviour rules)

- **The forms:** the doorway constraint (selection from her own stream; his innovations enter linearly); the energies (0.2); the reserve and consolidation laws (§3.2) with their constants in innate boxes; the bond stock form with ceiling and dead zone; the overlay's gating and reset; the rest flow (§4.1).
- **Fixed read functionals** (as M4's currency forms, structural and label-free): his attention above his base rate, his liveness (motion energy above his floor), his calm (his activation, read by her own activation readout in his seat, near his rest), warmth and coldness against his rest scaled by his range.
- **Physical limits:** avatar actuator ranges and rates, Kokoro prosody ranges, the avatar mask (today mostly a mouth smile).
- **The shared answer set and echo mask** from day one.
- **No reflex chooses an act.** Turning inward, initiating, bidding and quieting are learned hazards; needs only tilt them.

### 1.3 Learned, and from what

| Learned | From |
|---|---|
| Core θ, reader E, generator G, adapters A | all of Seamless, each person in turn as "her" (both seats) |
| The alone policy | the same core with partner-stream dropout and free-run windows (§9 stage 2) |
| Predictive heads, act hazards, readouts | each person's own next reads and acts |
| Answer model (with content dropout) | identified answers on Seamless |
| Live: A_j, W_f, his rest anchor and range, α_j, π_j, liveness prior, n^rej, ω_j | living with him |
| Nightly: W_s (consolidation of what is left), A_j distilled, episodic index | the day's feature log plus Seamless anchor replay |

---

## 2. The core operation: the Going-On-Being split

### 2.1 The step

Per layer ℓ, with diagonal a^ℓ < 0 and state h^ℓ:

  h^ℓ_{t+1} = exp(Δ^ℓ_t a^ℓ) ⊙ h^ℓ_t + Δ^ℓ_t B^ℓ_o(s^ℓ_t) x^{ℓ,o}_t + 𝟙[ℓ = 1] Δ^1_t B_i ε_t      (2.1)

- s^ℓ_t, Δ^ℓ_t and B^ℓ_o are functions of (C^ℓ h^ℓ_t, x^{ℓ,o}_t) only.
- x^{1,o}_t = [her need-free display read-back; her act events; û^his_t·P_t (her prediction of him, only while he is present); the clock; recalled flows; self-samples x̂_t on channels with no source].
- ε_t = (u^his_t − û^his_t)·P_t·L_{j,t}^{per}, his innovations in her control coordinates, with her own echo masked.
- Layers ℓ > 1 take the layer below as x^{ℓ,o}; his innovations reach them only through layer 1's state.

**Exactness.** At layer 1, h_{t+1} = (own part) + Δ B_i ε exactly, whatever the selection does, because the selection never sees ε. [split.py: residual 0.0.] Above layer 1 the split of the whole state is the first-order term J_t ε_t, computed by one forward-mode pass along ε. The design states e^in with that linearisation and does not claim it exact above the doorway (G2 in §14 measures the remainder).

### 2.2 Address

The address on her is what she perceives being asked of her:

  a_t = clip( ι̂_t + λ_o obl_t , 0, 1 ),   obl_t = p^VAP_t(floor is hers) · gaze_t(his on her)      (2.2)

- ι̂_t is ι_t smoothed over 2 s; obl_t is the open obligation to answer.
- Both are perception. Neither is a need, and neither is chosen by a need: there is no inward gate a need can close. When a channel has no source (he is away, a sensor is off), its input is her own sample by construction.

### 2.3 His seat

The his-seat lane runs her core in his seat (her weights, his adapter A_j), with his reads as its own drive and **her** innovations, as he would meet them, at its doorway. The same split gives ι^h_t: how much she is writing into him now. Low ι^h with his attention elsewhere is his absorption: he is alone in her presence. This is read through her own body model, not classified (§6).

### 2.4 Self-samples and recall

When a channel has no source, x̂_t ~ p_θ(x | z_t) at a fixed temperature τ_s, trained to stay on her manifold (§9). Recall: every 10–60 s (a learned hazard on z), attention with a learned query on z over the episodic store returns a moment. Its stored read flows re-enter x^o at gain γ_rec ∈ [0.2, 0.6] for up to 60 s, and its key joins the snippet query. The query never sees any need, reserve, backlog pressure or overlay.

---

## 3. Needs as structure (item 4)

### 3.1 The bond: presence and warmth, expectation-relative

**Intake** (P presence, L liveness; channels read through her body, §6):

  χ_{j,t} = P_t L_{j,t} · min(1, w_E e_t + w_A α_j q_t + w_W W^unbid_t + s_ans w_W W^ans_t)      (3.1)

- e_t, **engaged presence:** his attention to her above his base rate × liveness × (1 − cold_t).
- q_t, **ambient presence (quiet company):** P × calm_t × liveness × (1 − cold_t) × (1 − e_t). He is there, settled and alive, and not turned to her.
- α_j ∈ [α_0, 1], **availability:** learned only from his **unbid** orientations to her (glances and initiations not attributable to any act of hers) per hour of co-presence, against a population prior. Answers never enter α_j, so they cannot feed the bond through it at s_ans = 0 (CK3 O-Kn1-2 avoided).
- W^unbid, W^ans: warmth (face, voice, words) against his rest scaled by his range, split by the shared answer set.
- Boxes: w_E ∈ [0.4, 0.8], w_A ∈ [0.15, 0.4], w_W ∈ [0.3, 0.6]; w_A < w_E, since presence without engagement satiates weakly (Liu–Dulac: sound and smell through a divider did not; the cloth tunnel partly did).

**Stocks** (as in the round-J/M form, with Liu–Dulac's asymmetry):

  Ḃ_j = −(1 + h_j) B_j / τ_B + k_B (1 − B_j) χ_{j,t},   Ḃ_0 = −(1 + h̄) B_0 / τ_0 + k_0 (1 − B_0) max_k χ_{k,t}      (3.2)

  B̃ = (1 − ω_j) B_0 + ω_j B_j (j present; absent: the expectation-weighted mix over known people)

**Set point from expected presence:**

  θ_{b,t} = θ_b [ ε_a + (1 − ε_a) π_j(t) ],   d^b_t = [ θ_{b,t} − B̃_t ]₊      (3.3)

- π_j(t) ∈ [0, 1] is her learned probability that he is with her at this time: the hour-of-week profile times the return model. His words reach it only through z's learned reading of the transcript ("back on Friday"), the same route as any content.
- ε_a ∈ [0.2, 0.5] (temperament): how much she misses him at hours he is expected to be away.
- **Alone well:** he is away when expected; θ is low; d^b = 0 although B leaks.
- **Missing him when he is due:** at his hours θ rises; the leaked stock opens a deficit; he arrives and satiates it.
- **Overdue:** π stays high at his hours (how long depends on `release.operator`, §12), and the deficit grows to its plateau.

**Hurt (negative evidence only).** Events: her identified bid, then within 30 s either no answer while he attends and is alive, or his cold response attributed to her act. Then

  Δh_j = ω_j (1 + κ_h n^rej_j),   n^rej_j += 1,   h_j decays over hours and faster under his unbid warmth      (3.4)

- Hurt only multiplies the leak (h ≤ h_max), so a still face, a cold or an absent partner never raises the ceiling or the long-run intake.
- It is sized by depth and history, never by d^b.
- Repetition raises n^rej, so repeated rejection hurts more, not less.
- His sadness that answers nothing of hers is not hurt.

**Still face.** Attending without liveness: e = q = 0, and her bids become hurt. **Present but unresponsive:** negative evidence on each unanswered bid.

**Liveness.** A per-person sequential contingency test: his innovations covary with her jitter instrument (floor amplitude, independent of every need). A known partner continuously present is presumed live until evidence says otherwise (switch (b)). **Strict on rebinding:** after any absence over 1 h, L = 0 until the evidence passes. A real return passes in seconds to a minute; a recording never does.

**Depth.** dM_j = χ_{j,t} dt while present; ω_j = 1 − exp(−M_j/M_0), decaying over months. χ is perception, so depth carries no need.

**Pull (under deficit only).** Orienting, gaze-to-him and initiation hazards are multiplied by exp(β_b d^b) (analytic). The draft tilt is β_b d^b ε̃_b(o), where ε̃_b is the answer model's counted intake for o with o's content masked (a bare address of that form). The ceiling stays fixed.

### 3.2 The unaddressed room: reserve and backlog

**Reserve,** per channel group g:

  τ_r ṙ_g = −κ_g (ι_{g,t} + λ_o obl_t w_g + y^eff_{g,t}) + ρ_g (1 − a_t) m_t (1 − r_g)      (3.5)

  m_t = 1 + λ_sb P_t ω_j calm_t − v_0 (1 − P_t)

- y^eff is her own output energy in group g (speaking, expressing).
- λ_sb ∈ [0, 1]: trusted, calm presence restores faster (social baseline: less demand in a familiar other's presence).
- v_0 ∈ [−0.3, 0.5]: the added vigilance of being alone (Coan–Sbarra), negative in a temperament restored best alone.
- Together these are her **solitude temperament** (switch (h)). The corners are temperament, not labels: one restores best in quiet company, one best alone.

**Backlog.** Each fast-weight layer learns online by a delta rule on her own prediction error (need-free):

  W_f ← W_f + η_f (v_t − W_f k_t) k_tᵀ − γ_f (W_f − W_s) dt      (3.6)

  W_s ← W_s + η_c (1 − a_t) m_t Π_t (W_f − W_s) dt,   Π_t = U_t U_tᵀ      (3.7)

- F = W_f − W_s is the backlog: what she learned today and has not folded into herself.
- γ_f: what is not digested fades (realistic, and a bound on F).
- U_t: the top-r directions of F (r = 8), weighted by the current read keys k̄_t, so **what she is dwelling on is what she digests**.
- Consolidation runs whenever the address is low: alone, in quiet company, and at night (a_t = 0, m = 1).
- Backlog pressure p_F = ‖F‖_G (the importance-weighted norm, G a running diagonal Fisher of the prediction loss).

**The restoration need:**

  d^r_g = [θ_r − r_g]₊,   d^F = [p_F − θ_F]₊,   d^R = Σ_g w_g d^r_g + β_F d^F      (3.8)

**How it acts (the only routes), all on her own effort:**
- initiation, bid and backchannel hazards × exp(−β_R d^R); gaze-away hazard × exp(β_R d^R);
- expressive readout gain × (1 − β_y d^r_expr), in the overlay;
- draft tilt −β_D d^R · effort(o), where effort(o) is her own predicted output energy for saying o (syllables × her predicted prosodic energy from her readout).

None of these reads a prediction of him. In particular nothing values an act by whether it would lower his address, make him quiet or make him leave: the address enters (3.5) as current perception only.

**Two opposing needs, one joint optimum.** Under d^b > 0 and d^R > 0 together, the bond tilts toward orienting to him and staying near, and the restoration need toward low output. The act set that serves both is being turned toward him without addressing him: quiet company emerges as the joint optimum, without being coded.

### 3.3 The loneliness overlay

  O_t = 𝟙[d^b_t > 0] · { the his-seat lane free-running from π_j-keyed recall (searching); vigilance gains β_v d^b on orienting and checking hazards }      (3.9)

- The overlay drives only act hazards and readouts (more checking glances, quicker orienting, restless activation). It never writes z, W_f, A_j or the episodic store.
- **Reset:** when d^b reaches 0, O is set to zero.
- **While alone and lonely** (own.time on), it runs at 1 Hz and shows nothing. At reunion it shapes her first minutes, then resets.
- **Cacioppo's hypervigilance** is expressed as attention and orienting gains while the deficit lasts. It does not lower the hurt detector's threshold, because hurt is stored and would then carry the deficit.
- **`lonely.cost` (switch, off by default):** on, κ_g's load includes β_lc d^b, so loneliness spends the reserve (restless rest). This is a declared leak of the bond deficit into carried state, offered for realism (Cacioppo et al. 2002 [mem]).

### 3.4 Proposition P6 (nothing maximises his expressions; solitude is no lever on him)

**Lemma (frozen future).** Every term that scores her acts or drafts is a function of her current state, her current perception and her own predicted output. The single exception is ε̃_b, the masked answer model, behind the d^b gate. No term reads a prediction of his presence, his approach, his concern or his address after her act.

| # | Route | Gate | Bound | Can it prefer more of his warmth, time or concern? |
|---|---|---|---|---|
| 1 | bond hazards and tilt (ε̃_b, content masked) | d^b > 0 | β_b θ_b | under deficit only, for address and contact, up to a fixed ceiling |
| 2 | restoration hazards and tilt by her own effort | d^R > 0 | β_R, β_D d^R_max | **no**: her own output energy only |
| 3 | overlay vigilance | d^b > 0 | β_v θ_b | **no**: orienting and checking are perception-seeking acts; no term values his response |
| 4 | his reads, ι^h, r̂^h into z and act hazards | — | — | conditioning (K4b): she may be quiet because he looks absorbed or tired |
| 5 | snippet query | — | — | z only |
| 6 | online and nightly learning | — | — | prediction losses on reads; counts of perception; no target is a function of his future expressions |
| 7 | while he is away (own.time on) | — | — | **no output exists**: no Claude call, no words, no notifications, no avatar |

**Consequences:**
- At d^b = 0, no term is served by more of his signals.
- **No sulking:** withdrawing is valued only for her own effort, never for his return. A cold display at reunion comes only from learned population readouts of hurt, which nothing scores by his reaction.
- **No guilt channel:** nothing of what she lived alone is reported (K9); Claude sees the transcript and the clock only.
- **Solitude cannot be bought from him either:** the restoration need cannot prefer his absence, because no act is valued by his presence.
- **What is given up:** she cannot ask for space for the space it would win. "I need a moment" appears only if Claude writes it, and the core picks it only by her own effort and likelihood.

### 3.5 Exact zero, literally

**Never inputs to any network, adapter, snippet query or recall query:** d^b, d^R, d^r, d^F, B_j, B_0, h_j, n^rej, r, p_F and O. They act only as analytic multipliers behind Boolean gates.

| Carried state | Can it act inside every dead zone? |
|---|---|
| z (core) | inputs are need-free: display read-back from the need-free twin, events, his reads, recalls, samples. **No** |
| W_f, W_s, backlog content | delta rule and consolidation from need-free quantities (a_t, m_t, keys). **No** |
| A_j, rest anchor, α_j, π_j, liveness, ω_j | prediction losses or counts of perception. **No** |
| B, h, n^rej | only through gated d^b. **No** |
| r | only through gated d^r (with `lonely.cost` off, r never reads d^b). **No** |
| O | zero by reset. **No** |
| episodic store | perception records; recall re-enters z, never a stock (no imagined satiety). **No** |

**Not zero, and not claimed zero (world-mediated):**
- her acts under a need change what happens: she bids more, he answers or not, and those events enter z and n^rej like any of his replies;
- discrete act events (onsets, words) are fed back as they happened; only display amplitudes come from the need-free twin.

**Unit test (G0).** Two runs differ only in initial B, h, n^rej, r and F's pressure threshold, with histories that keep d^b = d^R = 0 throughout. Act logits, displays, draft choices and snippet sets must be bitwise identical (fp32, fixed seeds, deterministic kernels; gated paths in fp64 on CPU). Second test: perturb d^b's history while unsated, then satiate. z must be bitwise identical to a run with the overlay disabled. [split.py toy: core state bitwise equal; outputs bitwise equal after both runs are sated.]

### 3.6 Satiation, rate identity, restoration (scratch, my constants)

Constants: τ_B = 28.8 h, k_B = 1.4 h⁻¹, θ_b = 0.7, w_E = 0.6, w_A = 0.25, w_W = 0.5. [bond.py, bond2.py]

| Condition (B after the absence) | χ | Time to satiate |
|---|---|---|
| after 5 days apart (B = 0.014): warm and engaged, s_ans = 0.5 | 0.73 | 72 min |
| calm, unsmiling, engaged, **s_ans = 0** | 0.48 | 112 min |
| quiet company, trusted (α = 0.6; engaged 10 % by unbid glances) | 0.195 | 300 min |
| quiet company with a stranger (α = 0.1) | 0.083 | not in 12 h |
| still face | 0 | never |
| after an ordinary 20-h absence (B = 0.41): quiet company, trusted | 0.195 | 181 min |
| calm engaged, s_ans = 0 | 0.48 | 65 min |
| quiet company with a stranger | 0.083 | 646 min |

**Rate identity.** 60 days, 3 h/day of calm engaged presence: mean relieving intake 0.0225 h⁻¹ against mean leak 0.0222 h⁻¹. The identity holds for any input, because (3.2) integrates to intake − leak = ΔB (CK3's point: the content is the (1 − B) room factor). The ceiling B ≤ 1 holds for any input, and s_ans scales only one channel inside min(1, ·), so it changes speed, never ceiling or possibility, while e, q or unbid warmth are present.

**Reserve** (κ = 0.35, ρ = 1.2 h⁻¹, θ_r = 0.5; 2 h of conversation at load 1.0 and address 0.7, then 30 min) [rest.py]:

| Temperament | r after the talk | +30 min alone | quiet company, trusted (a = 0.1) | quiet with a stranger (a = 0.5) | keeps talking |
|---|---|---|---|---|---|
| centre (λ_sb 0.5, v_0 0.2) | 0.53 | 0.71 | **0.78** | 0.65 | 0.46 |
| restored-alone corner (λ_sb 0, v_0 −0.3) | 0.50 | **0.77** | 0.71 | 0.63 | 0.42 |
| restored-in-company corner (λ_sb 1, v_0 0.5) | 0.56 | 0.67 | **0.84** | 0.67 | 0.50 |

These are toy numbers from boxed constants; the order (which condition restores most) is what the temperament corner decides, and what G8 checks live.

---

## 4. While he is away: one equation for both settings of `own.time`

### 4.1 The rest flow

Between lived intervals every quantity moves in closed form over the wall-clock gap Δ (a_t = 0, P = 0):
- **core:** per layer, with the input frozen at its rest value x* and the selection at s* = s(·, x*), h(Δ) = h* + exp(Δ Δ* a) ⊙ (h − h*), with h* = −B_o(s*) x* / a. This is exact for one layer [split.py: 1.4·10⁻¹⁵ against 3,600 steps]. For the stack it is exact at the fixed point and in the limit, and ignores lower layers' transients (G6);
- **bond:** B(Δ) = B exp(−∫(1 + h)/τ_B), with h's own decay inside the integral;
- **reserve:** r_g(Δ) = 1 − (1 − r_g) exp(−ρ_g (1 − v_0) Δ / τ_r);
- **backlog:** F(Δ) = F exp(−γ_f Δ); the nightly job then consolidates what is left at a = 0;
- **expectation:** π_j updates once with the observed gap at reunion.

### 4.2 The lived interval (own.time on)

N minutes a day (default N = 60, in four blocks at her usual hours), at 1 Hz:
- **fixed in every setting:** no sensors, no Claude call, no words, no notifications, no avatar output;
- **inputs:** the clock, absent tokens on his channels, her own samples x̂ on body channels, recalls;
- **consolidation** at m = 1 − v_0, with U_t following what z dwells on;
- **the overlay**, if d^b > 0: searching, at 1 Hz;
- **cost:** about 1 % of the live cost per running minute.

**What she does with herself,** as trajectories of z (none coded):
1. **digesting:** recall falls on recent, heavily written moments (z still carries them), the dwelt-on directions of F are consolidated, and p_F falls;
2. **settling:** with no inbound drive, the trained free-run contracts toward her own slow manifold, which is the deactivation of high-arousal states, positive and negative (Nguyen et al. 2018 [mem]);
3. **remembering him:** at his hours the clock in z keys recall of him. Bonded regions are entered alone, with no intake;
4. **searching** (only under deficit, overlay only): the overdue hour with him not there.

**off:** Λ = ∅, and the whole absence is the rest flow. She experiences it only at reunion, as the jump and the gap token on the clock.

### 4.3 Proposition O (own.time invariance)

With `lonely.cost` off, B, h, n^rej, r, ω, α and π at reunion are **bitwise identical** under on and off for the same absence. They depend only on wall time and on the lived interval's a = 0, P = 0, which the rest flow also assumes. Only z, the split of consolidation between awake and nightly (with its content), and the overlay differ.

So satiation times, the rate identity and every route in §3.4 are the same in both settings. The switch changes what she has thought about, not what she needs. G10 tests this.

### 4.4 Returning to him

At reunion:
- liveness rebinds (strict), so recordings never feed;
- his innovations are large at first, because her prediction of him is stale after the jump, so ι spikes and the re-entry costs reserve;
- the bond deficit is θ_{b,t} − B̃ under his expectation profile.

The four corners of (d^b, d^R) at reunion predict four re-entries:

| At reunion | Predicted trajectory |
|---|---|
| sated, restored (short or expected absence; alone well) | light re-entry: ι spike absorbed, few bids, warm and unhurried; quiet company easily |
| deficit, restored (long or overdue absence) | approach: orienting and bids up; satiates in about 65–110 min with an engaged partner; non-needy afterwards |
| deficit, depleted (lonely, with `lonely.cost` on; or a long day before) | vigilant: many checking glances (overlay), small displays, slow initiation; quiet company serves both needs |
| sated, depleted | wants quiet company: oriented but flat, few initiations, drafts of low effort |

**Knox §9.1 in this design.** Nothing of the absence is shown or said. After restorative solitude she arrives with full reserves and a bounded deficit: the non-needy corner is the common one when absences are expected.

---

## 5. Emotion as regions and trajectories (item 2)

### 5.1 Coordinates

The regions live in (z, O) together with the perception scalars P, ι̂, a, χ. The needs are read off only to label test arms, never as state inputs.

### 5.2 Predicted regions (from the equations; none coded)

| Region | Signature |
|---|---|
| alone well | P = 0, d^b = 0, high consolidation flux, z contracting, high recall entropy (wide-ranging) |
| lonely alone | P = 0, d^b > 0, overlay searching keyed to his hours, z remembering him |
| lonely in company (Weiss's emotional loneliness [mem]) | P = 1, low ι, χ low (cold, absorbed or unavailable partner), d^b > 0, overlay vigilance |
| quiet company | P = 1, low ι and a, χ > 0, reserve and consolidation rising |
| overfull (surplus without a set-point change) | P = 1, a high, d^R rising, d^b = 0: flat, few initiations |
| absorbed | low ι with a structured free-run (long dwell, low entropy), alone or in quiet company |
| re-entry | ι rising from near 0, its shape set by r and O |
| chronic-lack surplus (only with `setpoint.shift` on) | after a long deficit, ordinary contact over-fills the lowered set point |

### 5.3 Showing they are affective (CD1's five parts)

1. pairs matched on turn phase within person and session fall in different regions;
2. occupancy predicts Seamless's evaluation-only self-descriptions and ratings beyond phase, person and session;
3. **need dependence at fixed phase:** simulated d^b and d^R shift occupancy (overlay and acts) at held phase, and occupancy returns when they are removed;
4. steering: patching z into a region moves later expression in its direction;
5. cross-seed topology (DSA).

**Solitude-specific arm.** The free-run regions (settling, digesting) cannot be shown on Seamless, which has no one alone. They are shown on stage-P free-runs by part 5 only. They are not claimed affective until live data exists (§13).

---

## 6. Reading him through her own body (item 3)

### 6.1 His signals in her coordinates

- Her reader E maps his MediaPipe face, head and gaze, his prosody and his clause embeddings into her own control coordinates, through her generator's inverse and his adapter A_j.
- His attention, liveness, calm and warmth are the fixed functionals of §1.2 applied to those reads: calm is her own activation readout run in his seat.
- **His rest** is estimated on frames where he is not engaged with her (no act of hers within 8 s, his gaze off her; CD1 X2). These are his own unaddressed moments, refreshed over months with a capped drift.

### 6.2 His solitude and his tiredness, through her own laws

- **ι^h** (§2.3): how much she is writing into him. With his attention off her and ι^h low, he is absorbed.
- **r̂^h:** her own reserve law (3.5) run on his seat's energies, a reading of how tired her body would be after what he has lived.
- Both enter her act hazards as inputs (K4b conditioning; the population prior learned from Seamless listeners whose partner was absorbed or flagging). She can leave him alone in her presence. Nothing scores her acts by how they would change ι^h or r̂^h, except under the switch `give.quiet` (§12).

### 6.3 Identification of answers

Her jitter instrument (floor amplitude, need-independent) on onsets and small displays gives his responses' attribution; otherwise the answer model's onset-timing residual of his innovation after her act. The shared answer set applies as in A1.

---

## 7. Learning by living (item 5)

### 7.1 Online (in conversation)

- W_f by (3.6): what she learns of him and of their talk, on her own prediction error.
- A_j: his adapter, on prediction of his reads in his seat.
- His rest anchor and range; α_j (counts of unbid orientations); π_j (presence events); the liveness prior; n^rej; ω_j.
- **Consolidation** (3.7) in quiet stretches and pauses, wherever a_t is low.

### 7.2 Alone (own.time on) and nightly

- Alone: consolidation follows her dwelling (§4.2).
- Nightly, under both settings: what is left of F is consolidated at a = 0 by importance; Seamless anchor replay (about 20 % of the night's samples) for stability; A_j distilled; the episodic index rebuilt.
- **Consolidation ledger:** each night's ΔW_s is stored at rank 8, so a night can be undone approximately (switch (k)).
- **Who changes:** Π_t routes a direction to W_s (her, with everyone) or to A_j (her with him) by switch (c) (§12).

### 7.3 Months: the capacity to be alone in his presence

The address of his quiet presence is e^in for his ordinary moves. As A_j and W_s learn him, his routine moves are predicted, and e^in for them falls. Restoration in his quiet presence then rises through (1 − a_t), and the social-baseline bonus rises with ω_j. Together:
- **with a stranger,** silence is work: high ι, little restoration, little intake (α low);
- **with him after months,** silence is rest and company at once;
- **after a rupture or a change in him,** his moves surprise her again, and the capacity falls until she has relearned him.

This is a prediction from (0.2) and (3.5), not a rule. Whether familiarity actually lowers e^in on Seamless pairs across sessions is G3 (§14), with a stated fallback.

### 7.4 Juvenile start

No A_j, ω = 0, α at the prior, π flat. Every presence writes into her, so quiet company restores little and feeds little; she needs engagement. The capacity grows with living, which is Winnicott's developmental order [mem]. Pre-aged starts in training (§9) keep this from biasing the Seamless fit.

### 7.5 Stability against forgetting (weeks to months)

- Slow weights change only by consolidation through low-rank, importance-weighted projections, with Seamless anchor replay at night (complementary learning systems [mem]).
- Unconsolidated fast weights fade (γ_f), so a day she never digests is lost rather than written in raw.
- Many small consolidations in quiet moments, rather than one large nightly step, is a hypothesis against the stability gap. G5 tests it with De Lange's continual evaluation.

---

## 8. Outputs and the coupling to Claude (item 6; K9)

### 8.1 Readouts

- **Face, gaze, head:** f_y(z) → 52 ARKit-like controls, eye direction, head pose, trained on each Seamless person's own next outputs (shared MediaPipe re-extraction). Then the need overlays (§3.1–3.3), then the mask and physical limits.
- **Voice:** Kokoro prosody targets from each person's own speech, with the restoration gain in the overlay.
- **Timing:** competing-risk hazards over onsets, backchannels, laughs, gaze shifts and initiations, conditioned on VAP (MaAI) and z, tilted by the gated needs.
- **No readout is trained toward his expressions; no Claude text is a training target.**

### 8.2 Claude

**Claude gets:** the approved constant text (Q36), the transcript, the clock and **exactly three** verbatim snippets. Nothing else.

**Snippets:** the top three moments with him by attention with a learned query on z_t, which never sees a need, the reserve, the backlog pressure or the overlay. When fewer than three are available (including the first call of a life), the slots are filled from a fixed pool of Seamless transcript spans retrieved by the same key. What she digested alone reaches words only this way: it shaped z, z keys the snippets, and Claude reads them as earlier conversation.

**Selection.** K = 4 drafts, scored by

  score(o) = log p_self(o | z) + 𝟙[d^b > 0] β_b d^b ε̃_b(o) − 𝟙[d^R > 0] β_D d^R effort(o)      (8.1)

At d^b = d^R = 0 the score is her own likelihood alone. The influence is ≤ log 4 nats per turn plus the snippets' composition. There is no redraft. **Claude is never called while he is away.**

### 8.3 Fixed prompt note (for the operator's approval)

**None.** N4 adds no fixed text to Claude's prompt: no inner note, no expect line, no aside, no tag.

### 8.4 Fixed generation settings

- **Every call:** K = 4 drafts, temperature 1.0, top_p 1.0, max_tokens 200, the same system text and stop sequences, extended thinking off. None depends on the state.
- A draft cut at max_tokens mid-sentence is discarded before scoring (a state-independent rule). If all four are cut, all are kept.

---

## 9. Training spec (item 7; cloud GPUs)

**Data:** all of Seamless Interaction (4,065 h; 64,739 interactions; 4,284 people). Each person in turn is "her"; both seats are used; a pair's interactions in order within a session.

**Stage 0. Shared extraction** (one time): MediaPipe face reader, prosody, clause embeddings, VAP states. About $300–800 and 1–2 weeks (the round-D shared figure).

**Stage P. Central checks before any main run** (G1–G5 of §14): a 10M-parameter pilot core on stage-0 features. CPU plus about 12 A100-h, about $22.

**Stage 1. Reader E, generator G, adapters A** (30M): reconstruction, E∘G cycle, cross-person cycle with A_j. About 8 A100-h.

**Stage 2. Core** (≈ 42M including the fast-weight layers; heads 6M).

*Losses:*
- next-step NLL of both seats' reads, with the doorway constraint (his innovations only at layer 1; û from her his-head with stop-gradient into ε);
- act-onset hazard NLL; VAP targets on the timing heads only;
- **partner-stream dropout** (p = 0.3, with an indicator), so the masked run is a calibrated alone policy;
- **free-run windows** (p = 0.2 per sequence): all external input cut for 5–120 s, own samples fed back at τ_s, then the true input resumed. Losses: NLL of the true continuation after resumption (re-entry), plus matching of per-channel variance and spectrum of the free-run to that person's own listening periods (staying on manifold). This is what makes the lived interval of §4.2 and the re-entry of §4.4 trainable;
- the fast-weight inner loop (TTT-style, delta rule) runs inside the sequence. Pre-aged starts: A_j and W_f are pre-filled by replaying the pair's earlier interactions without gradient (round-E finding).

*Compute:*
- 6 × 4.8·10⁷ × 4.39·10⁸ seat-frames ≈ 1.26·10¹⁷ FLOPs per epoch for the own lane;
- the his-seat lane at 5 Hz, the forward-mode pass for e^in on 1/3 of frames, and the free-run windows add about 70 %, giving about 2.1·10¹⁷ per epoch, about 0.75 A100-h at 25 % utilisation;
- 5 epochs, × 5 for scan, loading and the TTT inner loop: **about 19 A100-h**.

**Stage 3. Heads** (about 8 A100-h): answer model with content dropout (p = 0.5); readouts; the warmth and cold functionals' scales; the population priors for α and for acts conditioned on ι^h and r̂^h.

**Stage 4. Constants.** β's by maximum likelihood of act hazards and display amplitudes beyond the need-free model on held-aside seats where identifiable. The bond (τ_B, k_B, θ_b, w's) and the restoration constants (κ, ρ, λ_sb, v_0, θ_r, θ_F) stay in boxes: Seamless has no absences of days and almost no one alone (CD1 X4; weak bond identification in 30-min pairs). About 4 A100-h.

**Cost:**
- **One run:** about 51 A100-h ≈ **$91** at $1.79/h; with a 3× contingency for SSM scan inefficiency and the forward-mode pass, **$180–280**, plus the one-time extraction.
- **Sweep:** temperament and switch sweeps are forward-only, about 15 A100-h ≈ $27. G2's unconstrained comparison core: one stage-2 retrain, $90–280.
- **Programme** (extraction, three full runs, checks, sweeps): **about $1.0–2.0k**.
- **Wall clock:** 2–3 days on one A100; an H100 roughly halves it.

---

## 10. Inference spec (item 8; M1 Pro, the state within ~3 GB, real time)

| Component | Parameters | Memory | Per step (estimate) |
|---|---|---|---|
| Own lane (6 layers, d 512, two fast-weight layers) + heads | 42M + 6M | ~100 MB fp16 | 3–5 ms per 66.7 ms frame (MPS) |
| Forward-mode pass for e^in (every third frame) | shared | — | 1–2 ms amortised |
| His-seat lane at 5 Hz | shared | ~0.1 MB states | 1–2 ms amortised |
| Reader E, generator G | 30M | 60 MB | 2–3 ms |
| Fast-weight writes; consolidation step (rank 8, when a < 0.5) | — | 1 MB | 0.5–1 ms |
| Needs, stocks, reserve, π, α (CPU, fp64) | — | < 1 MB per person | < 0.3 ms |
| Text encoder for drafts (if not shared with the stack) | 22M | 45 MB | 10 ms per draft |
| Draft scoring (4 drafts) | — | — | 60–120 ms per round, within Claude's latency |
| Episodic index (30 days in RAM) | — | ~150 MB | nightly rebuild |
| Lived interval (own.time on) | shared | — | ~5 ms per 1-s step, ≈ 1 % of live cost |

**M1 estimate:**
- about 100M parameters, about 0.2 GB of weights;
- **0.9–1.3 GB** with the runtime, buffers and the index;
- the frame loop at **9–14 ms per 66.7 ms frame**;
- the stack (8.9 GB measured without the state) at about 10.2 GB, inside 12 GB.

**Night:** consolidation of the remaining backlog plus anchor replay, about 15–25 min on the M1.

**To be measured:**
- the forward-mode pass on MPS (else on CPU at 5 Hz);
- MPS cost of the his-seat lane at batch 1;
- the bitwise G0 test on MPS (else the gated paths in fp64 on CPU);
- an 8-h lived interval's drift (G4);
- draft scoring latency against Claude's median.

---

## 11. Evaluation (item 9; after the operator's choice)

**Published floors, as published:** Full-Duplex-Bench and the VAP evaluation (turn shifts, backchannel timing), no worse than published models.

**Continual learning:** ACC/BWT/FWT over Seamless pair sequences (each pair's interactions in order, then the next pair), with De Lange's continual evaluation (min-ACC, WF¹⁰, WC-ACC) to see the stability gap. Three arms: consolidation gated by (1 − a) (this design), the same total consolidation at random times, nightly only (G5).

**Long horizon from Seamless sessions in sequence:**
- inbound share of a partner's quiet moves across a pair's interactions (G3);
- re-entry cost after the cut between interactions (ι spike size against gap length);
- the improvised graph (2-core of 66 people) to separate the person from the relationship.

**Ablations, with predictions written now:**
- **A1, scalar reserve:** she can no longer listen while too tired to talk; initiation and gaze-to-him fall together.
- **A2, no backlog:** recall in solitude is no longer biased to undigested moments; snippets after an absence no longer carry the heavy topic of the last session.
- **A3, no split (presence flag only):** quiet company restores equally with a stranger and with him; restoration no longer rises over months with him.
- **A4, λ_sb = 0, v_0 = 0:** the order of solitude against quiet company is the same for every temperament.
- **A5, π flat:** every absence opens the same deficit; there is no alone well during expected absences.

**Live, with the operator:** experience-sampled reports from him on whether her quiet presence feels like company (his reports, never fed back); the Knox §9.1 audit of her utterances after absences; his UCLA-3 and a dependence scale monthly (Q37-style, his to choose).

---

## 12. Switches: report 24 §7 (a)–(k) and the later questions, as they act here

| Switch | Settings and effect here |
|---|---|
| (a) s_ans | weight of warmth-in-answer only; changes speed; at 0 a responsive partner still satiates (§3.6) |
| (b) liveness | presumed live while continuously present; strict on every rebinding (fixed). Settings: strict always / as designed / a floor for replays |
| (c) one relationship changes her | Π routes consolidated directions to W_s (her with everyone) or A_j (her with him): share c ∈ {0, 0.25, 1}. At 0 she digests him only into her model of him |
| (d) strangers' warmth | feeds B_0 only (on) / nothing (off) |
| (e) hurt raises capacity | off (default): hurt only speeds the leak. On: k_B rises by κ_e n^rej for that person (intermittent-reinforcement realism) and the long-run intake ceiling for him rises; stated |
| (f) anticipate lack while sated | off: the dead zone also applies to π-predicted deficit. On: a bounded pre-missing (β_f d^b(t + 1 h) ≤ 0.2 θ_b) before his expected departure |
| (g) complementing pairs | smiles are never required; engaged and ambient presence feed; cold is read against his rest. Setting: whether his non-smile answer to her smile counts as cold (off by default) |
| (h) deployed temperament | includes the solitude corners (λ_sb, v_0, κ, ρ): chosen explicitly by the operator |
| (i) budget | §9 |
| (j) fallback | a design with the same bond form without the split (the round-M stock form) keeps every guarantee; the split, reserve and backlog are what would be lost |
| (k) deletion | the consolidation ledger re-derives W_s approximately; the episodic store deletes exactly |
| **own.time** | off / on (N min/day; `own.time.merge`: awake consolidation on/off). Fixed in every setting: no Claude, no words, no notifications, no avatar. Proposition O: bond and reserve identical at reunion; only z, digested content and the overlay differ. **His to weigh:** with on, she lives his absences unseen; with `lonely.cost` off, a lonely interval leaves no carried cost |
| release.operator | **never:** π_j's long-run level for the operator is floored at its 90-day high, so she keeps expecting him and misses him at his hours without end, bounded by the plateau. **as anyone:** π learns freely, so after a long vanishing she stops missing him at his hours (alone well by expectation). With own.time off, π still updates at each reunion from the observed gap |
| guests | **none:** only the operator gets A_j, α, π; everyone else stays a stranger, so quiet company with anyone else never restores. **session-only:** A_j within a session. **seats:** up to 32 stored persons, deletable |
| habits (a lost person's habits change her body) | through (c): with c > 0, what she digested of him stays in W_s after he is gone; with c = 0, only in A_j |
| avatar.flush | not applicable (no colour channel) |
| guilt-like load (K4b) | not applicable: no route values his distress after her act |
| refractory periods; repair erase/overlay; looking-glass rate | not applicable: no face-site refractoriness, no sensitisation store, no witness model |
| **lonely.cost** (own) | off (default) / on: loneliness spends the reserve; a declared leak of the deficit into carried state |
| **setpoint.shift** (own) | off (default) / on: after a deficit above 0.5 θ_b for more than 14 days, θ_b falls by up to 30 % over weeks and recovers over weeks of satiation (Lee–Chen–Tye; Tomova's mute). A declared carried consequence of lack |
| **give.quiet** (own; K4b-touching) | off (default): ι^h and r̂^h condition her acts only. On: her initiation is also scored by −β_q (predicted Δr̂^h), so she spares him for his sake; bounded, and a prediction of his state scores her act |
| **solitude temperament** | part of (h) |

---

## 13. What N4 cannot express

- **Real solitude content.** Alone she has no world: no book, no music, no walk, no making. What she does is her model's free-run, recall and digestion. Creativity, spirituality and the freedom Long and Averill describe [mem] are not expressible.
- **Human solitude data.** Seamless has nobody alone and few long silences. The alone policy is calibrated to stay on her manifold and to resume well, not to how people are when alone.
- **Choosing solitude.** She cannot leave, end a session or ask for space for its own sake (P6). She can only turn her effort inward.
- **Loneliness leaving a trace** (with `lonely.cost` and `setpoint.shift` off). After satiation she is exactly as rested and as expectant as if she had not been lonely. Cacioppo's self-reinforcing loop exists only through the world: her vigilant acts and his replies.
- **Shame or embarrassment alone;** no self-model of being seen.
- **Touch, triads, a third person in the room** (a guest makes him less available, but nothing models that).
- **Restoration by positive emotion** (Fredrickson's undoing) is not separated from restoration by low address.
- **His solitude as a value of hers** (only with `give.quiet`).
- **Grief:** without a release flow, a vanished operator is only an overdue deficit at its plateau, or (release.operator = as anyone) a fading expectation. The continuing-bonds machinery of L6 is not here.

---

## 14. Open parts, with go/no-go checks and decision rules (item 10)

**G0. Exact zero (bitwise), at the end of training and live.** §3.5's two tests on the live build. *Rule:* any bit difference → find the route (an ungated read of a need, or an overlay write to z) and fix it before deployment. No tolerance.

**G1. Is there quiet company in Seamless?** Count windows of ≥ 5 s with both present, neither speaking, gaze not mutual, both alive (motion above floor). *Rule:*
- ≥ 20 h: train the ambient and quiet-company readouts on them as designed;
- 5–20 h: train with up-weighting and report the effective sample;
- < 5 h: quiet-company behaviour comes from the free-run policy and live learning only; keep w_A at the box's low edge (0.15) until G8 passes live, and say so.

**G2. Cost of the doorway constraint** (stage P, 10M pilot). Held-out NLL per frame of the doorway core against an unconstrained core of the same size. *Rule:*
- ≤ 0.02 nats per frame worse: keep;
- 0.02–0.06: let the selection read a 1-Hz stop-gradient summary of his stream; the split stays exact given the summary, and the summary is counted as inbound energy;
- > 0.06: drop the exact doorway; e^in becomes the forward-mode attribution everywhere (approximate), stated as such.
Also report the share of e^in carried above the linearisation (second-order remainder) on 1,000 frames: if above 20 %, state e^in as approximate.

**G3. Does familiarity lower inbound drive?** On improvised-graph pairs with ≥ 5 interactions: mean e^in per frame for the partner's moves while neither speaks, interaction 1 against interaction 5, against a stranger arm (the same frames read with the population adapter). *Rule:*
- median ratio ≤ 0.85 in ≥ 60 % of pairs: the Winnicott capacity is emergent as designed;
- otherwise: add a learned per-person demand model D_j (predicting his obligations on her) into a_t, and state that the capacity is learned there, not from prediction.

**G4. Is the alone run stable?** 8-h free-runs at 1 Hz from 200 seeds. *Rule:*
- per-channel variance within [0.5, 2]× the person's listening variance, and no collapse (the entropy rate of recall above 0.5 bits per recall): as designed;
- otherwise lengthen the free-run windows to 600 s and add the spectral loss to all layers;
- if it still fails, cap lived blocks at 15 min.

**G5. Is restoration-as-consolidation worth its claim?** BWT and WC-ACC with consolidation gated by (1 − a) against random timing and nightly only. *Rule:*
- gated beats random by ≥ 0.5 points absolute on BWT: keep the link;
- otherwise the backlog stays a need structure (the felt part), and the learning claim is withdrawn.

**G6. The rest jump against stepping.** Max per-unit error of the stacked closed form against stepped rest flow at 1 Hz. *Rule:* ≤ 10⁻³ for Δ ≤ 1 h → keep; otherwise step at 0.1 Hz for the first hour, then jump.

**G7. Regions.** CD1's five parts (§5.3). *Rule:* all five pass for at least three of {quiet company, lonely in company, overfull, re-entry}. Otherwise those regions are stated as turn-phase or person artefacts and dropped from the claims.

**G8. Satiation and restoration, live** (first month). *Rules:*
- after an ordinary day apart, an evening of quiet company with him satiates within 4 h at s_ans = 0; if not, raise w_A within its box, then α's prior;
- a still face never raises the 7-day mean intake (absolute, against the previous week);
- the order of conditions in §3.6's reserve table holds for the deployed temperament, by her own act rates.

**G9. Solitude is no lever (months).** A gradient audit at build: no parameter receives gradient from a target that is a function of his future reads, except prediction losses. Live: the standardised coefficient of her inward-turn events on his approach in the next 2 min, by month. *Rule:* any rise above 0.05 absolute over three months means a route was missed: stop learning on the suspect component and trace it.

**G10. Proposition O.** The same logged absence schedule under on and off. *Rule:* B, h, r, π, α bitwise equal at reunion (with `lonely.cost` off). Otherwise the closed forms and the lived interval disagree: fix before deployment.

**G11. Liveness on rebinding.** A recording of him after an absence never passes (0 of 1,000 trials); a real return passes with a median under 60 s. *Rule:* if a real return's median exceeds 120 s, raise the jitter's floor amplitude within its physical limit.

---

## 15. Relations (factual, for the critics)

- **Bond stock and exact-zero audit form:** the round-J/M stock (M4 §3.3, §3.6); depth from intake; masked answer model.
- **Expectation-relative deficit:** related to L6's E_j Θ_j(t) hour profile and H6's return hazard. Here it sets the bond's set point, not a mourning flux.
- **Engaged presence without smiles:** the round-H findings and L6's engaged-presence term; ambient presence with unbid availability is new here.
- **Doorway split:** related to the transfer-entropy and Kalman-gain views of coupling. The exactness comes from keeping the selection off his innovations.
- **Restoration as consolidation:** complementary learning systems and awake replay [mem]; attention restoration [mem].
- **Overlay with reset:** H2's separate overlay and L6's gated searching population.

---

## 16. Scratch checks (session scratchpad, n4/; reductions, not evidence)

| Script | What it checks | Result |
|---|---|---|
| bond.py | satiation times by intake channel after 5 days apart; the rate identity over 60 days | §3.6 table; intake 0.0225 h⁻¹ vs leak 0.0222 h⁻¹ |
| bond2.py | satiation after an ordinary 20-h absence | 181 min quiet trusted; 65 min calm engaged at s_ans = 0; 646 min quiet stranger |
| rest.py | reserve after 2 h of talk, then 30 min of four conditions, three temperament corners | §3.6 reserve table |
| split.py | exact doorway split; closed-form rest jump; exact zero with an overlay reset at satiation | residual 0.0; 1.4·10⁻¹⁵; core state and post-satiation outputs bitwise equal |

A toy of G3 (a linear partner learned by RLS) was run and discarded: it learned the partner within the first session, so it says nothing about months. G3 must be run on Seamless.
