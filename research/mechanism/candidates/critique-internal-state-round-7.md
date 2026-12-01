# Critique of internal-state round 7 (IS-9): the first-build version under Q-IS1 = (a) (2026-12-01)

**What this checks:** candidates/internal-state-round-7.md (IS-9), on IS-8, IS-7, IS-6 and IS-5 (rounds 6, 5, 4, 3), against §E of critique-internal-state-round-6.md (blocking 1–2, non-blocking 3–10).
**Checked against:** problem-internal-state.md (binding: the operator's points 1–3 and the rewritten Principle 6), brief.md Principles 1–10, candidates/internal-state-obligations.md (A–F), report.md Reports 16–17. Q-IS1 and Q-IS2 are still open. IS-9 is written for (a).
**Who wrote it:** an independent critic, not the author of IS-9.

**Numerical checks.** I re-ran analysis/is5-checks/live7.py unchanged, from a scratch directory outside the repository. Every figure in IS-9's §2 table and its multi-session line is reproduced exactly. I also ran two small closed-form checks: the habituation arithmetic and transient-spectrum similarity (habit.py), and the noise share of bond intake and the hazard KL in both directions. They are described in the appendix so they can be rebuilt. They check arithmetic and mechanism, not people.

## Verdict

**Write the hand-off. No further design round is needed.** IS-9 resolves both round-6 blocking items: liveness is dropped and its limit stated, and (b) is gated. The design under (a) meets the operator's point 3 and the rewritten Principle 6. No path learns to raise his expressions, and every need effect on behaviour vanishes at δ_b = 0.

**But the hand-off must not be a copy-through of IS-9.** Seven edits are **required in the hand-off text** (§G, R1–R7). None needs new mathematics or a new check. Each corrects a claim that is false or unspecified as written:
- **R1. The readouts' training targets are not stated.** Under (a) they are the only learned route from the state to expression. A relief-trained readout, like IS-1's U, would reopen a choice path, so the targets must be stated as likelihood-only. Their weights on δ itself cannot be learned from any data the design has, so they are innate (§B2).
- **R2. The habit's learning rule** must be counts of the executed option, with no outcome term (§B3).
- **R3. "Not which words it picks" is false.** Need-biased episodic recall reaches Claude's words through the snippets. It is satiable and bounded, and it is the one need path into choice under (a). State it and measure it (§B4).
- **R4. The 1-s delay prediction is wrong in direction.** Under IS-9 a 1-s delay **raises** intake slightly, by moving his reflection outside τ_H. It does not leave intake unchanged (§C3).
- **R5. MT-5's still-photo prediction (0) is now false.** Add an innate body-motion term to the presence gate, or restate MT-5 (§C2).
- **R6. Withdraw everything that rested on liveness:** A7, L-pilot, and "contingency" in P2 (iii). Restate each need's ablation reach under (a) (§B6, §C4).
- **R7. The (b) section's convergence citations** are theorems for linear architectures, but the W carried forward is softplus-nonlinear. Either make W linear in its parameters with fixed features, or claim boundedness only (§E3).

The startle edits (§D) and §E's smaller items are non-blocking and can go into the hand-off spec as stated there.

---

## A. The round-6 items

| # | Round-6 item | Status | Reason |
|---|---|---|---|
| 1 | **Liveness** (blocking): restate L3/A12; w, μ, σ and P₀ rules; delay/false-alarm table; derive the 1-s prediction; where the hold goes | **Resolved by removal** | Dropping the gate is a legitimate resolution (§C1). L3 and A12 are withdrawn, and the table is correct and reproduced. The later-version probe design (phrase-boundary hold, w from earlier sessions only) is recorded. **Left over:** the 1-s prediction is derived wrongly (§C3, R4). A7 and L-pilot still appear (R6). The false-alarm figures assume the true w and do not cover a misspecified w. That is moot now, but the later version needs it. |
| 2 | **The value's sign** (blocking for (b)/(c)) | **Resolved by gating** | (b) is off in the first build. The gate is the right kind of gate. It needs a pass criterion and two preconditions before it can be used (§E2). |
| 3 | Convergence claim | **Partly** | Restated as fixed-policy evaluation within a day and a bounded region across days. **Still wrong:** every cited result (Tsitsiklis–Van Roy, Gordon, Perkins–Precup, Melo–Meyn–Ribeiro) is for **linear** architectures, and IS-9 keeps IS-8's softplus W (R7). The damped nightly update, the stale memory φ-block and the within-day policy drift are not taken up. All of this is (b)-only. |
| 4 | Learning time; truth into value6b.py | **Partly** | 170 h stated, and MT-6/MT-10 dated after it. value6b.py still has no Monte Carlo truth (grep: none). Needed only for the (b) gate. |
| 5 | Near-satiety shape | **Done** (stated as a limit) | |
| 6 | Startle | **Mostly** | Same window, desk-noise set, hit rate and habituation are all added. New defects are in §D. The visual "large motion onset" channel and Candor are still not mentioned. |
| 7 | κ_b | **Done in form** | Rectified and gated. Its noise share is not stated (§E1). |
| 8 | Hazard | **Partly** | The bound is now in nats (0.64), but in one KL direction only. The reverse direction is 1.18. "Scale" is still not defined, and the lived fit target is not given (§E4). |
| 9 | Rest | **Partly** | The 80 % threshold is stated. Under (a), rest no longer caps the speaking share at all, because that cap acted through choice. Its reach is now the tempo reflex only (§B6). The m sentence and a monologue-heavy MT-2 day are not mentioned. |
| 10 | τ_V; LRU loss; L4 power; round-3 carry-overs; transition cost | **Partly** | LRU loss: given. L4 power: deferred to the planting pilot, which is acceptable. τ_V and the transition cost are moot under (a). **The round-3 carry-overs the critique named are not the ones IS-9 took up.** IS-9 lists F ≥ 10, the dither and τ_H. The open ones are Kakutani, the participation ratio of s_t, reflex gains fixed forever, K11/hysteresis, and the joint (H, A) estimator. Each needs one line in the hand-off (§E5). |

---

## B. Under (a): point 3 and Principle 6

### B1. Every route from his signals to the agent's outputs, under (a)

| Route | Learned? | Trained on | Relief-weighted? | Bound | At δ_b = 0 |
|---|---|---|---|---|---|
| **Reflexes** (bond relief → satiety display; startle/orienting; rest → tempo), as E₀'s per-need Gaussian targets | innate | — | fires *on* realised relief; not learned from it | innate gains, physical limits | no relief, so no reflex (MT-8). Exactly 0 if the gain scales with the fall in D_b rather than in δ_b (R1 note) |
| **Hazard over the move codebook** (timing and move form), reading s_t, δ_t | day 1: Seamless; lived: a 2-D per-person shift and scale | listener likelihood; lived target **not stated** (§E4) | must be no | KL ≤ 0.64 / 1.18 nats per transition | s_t's need-biased parts are at their sated values |
| **Posture targets and drafts:** E₀ + h | h is learned | **not stated** ("free-energy gradient") | **must be no** (§B3) | 2L_E = 2 nats log-odds | — |
| **Episodic bias → snippets → Claude's words** | the store, yes (append + merge); the bias is computed, not trained | realised Δδ_j of each stored episode | **yes**: b_j = ⟨D′(δ), Δδ_j⟩ | tie-break bound μ·range(b) ≤ β·m_sim (retrieval 0.97 at the bound) | bond part ∝ D_b′(δ_b) = δ_b, so **exactly 0** |
| **Memory heads M** → s_t → readouts | yes | prediction of [Δδ; Δc^p; Δe64; ι̂] (delta rule = Gaussian likelihood) | no | P1 | predicted Δδ_b still computed, but the readouts' δ-weights are innate (§B2) |
| **The value W** | yes, offline | TD on drive | — | none needed: no effect on behaviour | — |

**What follows.**
- **Nothing in the build maximises his expressions.** Only one learned quantity is weighted by relief, the episodic bias. It is a one-step, recorded-consequence prior with no horizon and no optimiser. It is capped below the strength at which it would override recognition, and it vanishes at satiety.
- **That is drive reduction of a satiable need,** which L25 as narrowed (03:52Z) and the rewritten Principle 6 explicitly permit. Principle 6 holds under (a), provided R1–R3 are written in.

### B2. The learned readouts: on what, and the δ-weights

IS-9 §1 rests (a)'s whole expressive claim on "s_t and δ_t feed the onset hazard's and the form heads' learned readouts". It never says what those readouts are trained on. Across rounds:
- **The hazard over the move codebook** (A′'s retained part) is fitted on Seamless as listener likelihood. It was "refined by F on lived data" (IS-5), and since IS-8 that refinement is clipped to two numbers per person.
- **"Form heads"** have had no definition since IS-4. In IS-4–IS-8, form was the posture target chosen through G. Under (a), form comes from the codebook moves the hazard selects, plus E₀'s reflex targets and h.
- **IS-1's U** was trained on "posture changes that were followed by need relief". **That is a policy-gradient on drive reduction.** If any readout is trained that way, (a) is no longer (a): the readout becomes an unclipped, learned need tilt on expression, in deficit, toward whatever displays preceded his warmth. It is the exact route the question asks about. It is satiable, but it is unbounded per choice and unmeasured.

**The δ-weights cannot be learned from the data the design has:**
- **Seamless has no needs.** MT-1 simulates them, so a likelihood fit gives δ-weights of about 0, or spurious ones.
- **Lived self-prediction cannot teach them.** A readout trained on the likelihood of the agent's own acts, which that same readout generated, learns its own current mapping and nothing more.
- **The lived hazard deviation is two numbers per person, independent of δ.**

So under (a), needs reach face, voice and timing through:
- **the innate reflexes**, which are the dominant route;
- **need-biased recall in s_t**, read by readouts whose weights were learned predictively on Seamless.

The weights on δ_t itself are innate, whether fixed or zero. That is allowed (K12 allows innate reflexes and body physics). It is honest. It is not "learned readouts" in the sense IS-9's sentence implies.

**Required (R1):** in the hand-off, write the following.
- **Every readout from the state to expression is trained only by likelihood:**
  - day 1: Seamless listener given speaker;
  - lived: the hazard's shift and scale fitted to the likelihood of **his** turn transitions (accommodation to his tempo).
- **No readout's target or sample weight is ever Δδ, ι, valence, or any function of his expressions.**
- **The δ-inputs of the hazard query and of E₀ are innate.** Name their values or their source.
- **Reflex gains scale with −ΔD_i**, i.e. with valence, not with −Δδ_i. That makes the reflex vanish exactly at the floor (D′(0) = 0). Otherwise it fires on the floor's leak-and-clear ticks. Those are tiny (λ_bΔ ≈ 4·10⁻⁷), but they are not zero.

### B3. The habit

h is "learned by the free-energy gradient, then projected" (IS-6), as a per-option table with step 0.01. Under (a) that phrase hides two possible rules:
- **If F includes the need preference** (−log p̃(o) = D(δ)) or the evidence term over outcomes under each policy, then ∇_h F is outcome-weighted:
  - with the need preference, it reinforces drafts and postures that preceded relief, a REINFORCE on drive;
  - with the outcome-evidence term, it reinforces those whose consequences were well predicted, the predictability incentive IS-7 §5 removed.
  Both are choice paths, bounded by L_E but present.
- **If h is the Dirichlet count of the executed option** (Hesp's E), it is self-imitation: a bounded Pólya-type drift (MT-4), blind to his response.

**Required (R2):** state the second rule. For executed acts, the policy posterior is concentrated on the act taken, so in active inference this is the standard rule anyway.

### B4. "Not which words it picks": false as written

The bias b_j = ⟨D′(δ_t), Δδ_j⟩ raises the prior of episodes that relieved the present deficit. The settle's j* and ξ* select **Claude's snippets** (IS-6 Fix 3: "the bias shapes what Claude sees. That is intended").
- So in bond deficit, Claude is shown more of the past exchanges after which his warmth arrived.
- That is a need-driven, relief-learned influence on **which words** the agent says, the one route by which the agent can "seek" him under (a).
- It is permitted and satiable, as §B1 shows. But IS-9 §1's sentence and its "Consequence for Principle 6" ("the only path … is through the readouts … and the reflexes") omit it.

**Required (R3):**
- Restate it: "needs shape choice only through need-congruent recall into Claude's snippets: bounded by the retrieval margin, ∝ δ_b for the bond, 0 at satiety".
- Restate L2 (the flattery drift) and MT-10 for (a) as measures of this path. For example:
  - the relief content of retrieved snippets, against δ_b;
  - the snippet-bias share in deficit against when sated, with μ = 0 as the null.

### B5. Is "expression, not choice" enough for point 3?

- **Point 3(c), "how needs shape the state and its dynamics":** yes, and independently of Q-IS1. Needs shape the state through several routes:
  - intake gating;
  - the episodic energy landscape through b_j, and with it which basins are occupied (L4);
  - the need-congruent read in s_t;
  - valence ν = −dD/dt;
  - the reflexes.
  "Expression, not choice" is a statement about 3(e), not 3(c). The hand-off should not let it stand as the answer to 3(c).
- **Point 3(e), "the state drives timing, face, voice and the coupling to Claude":** yes:
  - timing and move form from the hazard reading s_t;
  - face and voice from the reflexes and E₀;
  - Claude through snippets and the turn start.
  **One loss to state:** under (a), **draft selection carries no state** (E₀ is uniform over drafts, and h is a context-free table). Either generate one draft in the first build, or condition h on an s_t cluster (still counts, not relief). Say which.
- **The operator's "its pull fades":** under (a) the "pull" is the snippet bias and the relief reflex. Both are exactly 0 at δ_b = 0. P2 (iv) holds in that form.

### B6. Principles 5 and 10 under (a)

- **Principle 10.** q(π) ∝ E₀·exp(h) is the core's policy posterior with the precision on G set to 0. Name it that way, as the operator's choice of a zero policy precision on expected drive, so that choice still follows from the one functional.
- **Principle 5: each need's ablation reach changes under (a).** List each one:
  - **bond:** the satiety reflex (MT-8), the snippet bias and the basins;
  - **rest:** the tempo reflex only. The 80 % speaking cap acted through choice and is gone;
  - **novelty:** the snippet bias only. Curiosity by changing topic acted through choice and is gone;
  - **safety:** the startle and orienting reflexes and the snippet bias.
  MT-6 is "no prolonging", and MT-10 is the null.
- **W offline "with no effect on behaviour"** is not a component by Principle 5. Keep it out of the first-build engine and its compute. It is a measurement instrument for the (b) gate, run in simulation, not a part of the build.

---

## C. Dropping liveness

### C1. Is "a replay satiates" acceptable?

**Yes, as a stated limit.** The operator's text makes affiliative signals the intake and asks that nothing maximise them. It does not ask that the signals be contingent.
- Obligation C3 (iii) concerns the agent's **own acts** raising the estimate. A replay is not the agent's act.
- Liu…Dulac's "quality, not count" (C5) is met by reading through the body, not by contingency.
- **Removing the gate also removes harm.** IS-8's version starved a projective partner (46 % of sessions judged replay at a misspecified w, with a P₀ feedback loop) and cost turn quality on probed yields.

**Widen the stated limit.** "Only an experimenter would do it" is too narrow. Under IS-9, intake also comes from:
- a television or a video call in view or earshot;
- a second person in the room;
- a photograph (§C2).
The agent causes none of these, and under (a) nothing learns to seek them. State them as limits of the estimator, not as gaming routes.

### C2. Can the agent cause non-partner intake? Mostly no, with one exception that predates IS-9

- **Replays: true, the agent cannot cause one.** It has no actuator beyond its face, voice and Claude's words. Under (a) no choice is valued by intake, so nothing could learn to ask for a video.
- **Its own voice is the exception.** Kokoro's output leaks through echo cancellation into the microphone.
  - "Voice activity in the last 5 s" sets π^p.
  - The prosodic warmth emission of a has no own-speech covariate. Gaze has one; voice does not.
  - The satiety display includes warm prosody. So relief → warm prosody → echo → read as his warmth → relief is a self-loop.
  - H (lags 1–10 ticks of posture) does not cover it.
  - IS-8's liveness gate would not have caught it either: echo is perfectly contingent. So dropping the gate does not reopen it. It was always open.
  - **Under (a) it is a fixed-gain loop, ended by satiety.** Under (b) it would be a gaming route.
  - **Fix (one line, into R5):** mask voice-warmth and presence-by-voice for the frames the agent is speaking plus 300 ms, as gaze already is. Add MT-5's variant: the agent speaking to an empty room gives 0 intake.
- **The still photo.** MT-5 (IS-6) predicts 0 for "a still photo" from "the presence gate, the liveness test and the dead zone". Under IS-9:
  - the presence gate passes on a detected face;
  - liveness is gone, and IS-8's gate would not have moved either, since there are no onsets;
  - a smiling photo of him sits above his long-run median, so ⟨w_b, â⟩ can clear the dead zone.
  **The prediction is now false.** **Fix (R5):** either an innate sensor-level body term in presence (face-landmark motion variance above the reader's noise floor within the last 2 s; physics, not contingency, so allowed by K12), or restate MT-5's photo row as nonzero intake.

### C3. The 1-s delay prediction is wrong in direction (R4)

IS-9 says: "bond intake is insensitive to a 1-s delay of a live partner, because nothing in IS-9 tests contingency". Under the mechanism as specified, two terms respond:
- **The self-caused return leaves H's window.** His reflection of the agent's display, at lag ℓ ≈ 0.3–0.8 s, now arrives at ℓ + 1 s, beyond τ_H = 1 s. The kernel covers lags of 1–10 ticks (IS-7 spec). The instrument then estimates H ≈ 0 at those lags, and the reflection is **not** explained away. It enters â as warmth: A1's effect, with loop gain ‖H‖·‖B⁺‖.
- **Gaze is misattributed.** His looking at the speaker during the agent's turn now appears in the 1 s after the agent stops. The gaze emission conditions on own_speaking_t, so this counts as "gaze when the agent is not speaking", which is intake.

**Derived prediction:** under a 1-s delay, bond intake is **equal to or higher than** live, by at most A1's self-return plus the shifted gaze share, and the relief reflex fires correspondingly. Infants are reported to disengage instead. The contrast is sharper than "insensitive", and still testable as the L3 observation.

(The turn-taking hazard is disrupted by the delay. That changes timing, not intake.)

### C4. Remnants to withdraw (R6)

- **A7** (IS-5: "no contingency gate → replayed warmth satiates") is the same claim as A12. Withdraw it.
- **L-pilot** is in IS-9 §5's measurement list. It exists only to set w for liveness. Move it to the later-version note.
- **P2 (iii)'s "presence and contingency gate the rest: absence and replay give no intake"** becomes "presence and the dead zone gate the rest; absence gives no intake; a replay, a photo of him smiling (unless R5's motion term is adopted) and other people's warmth in view do give intake".
- **MT-9** has no jitter left to measure. Drop it from the list; IS-9 already omits it.

---

## D. The startle detector

**Sound in kind.** The design is now a sensible body-level detector:
- **The level test:** measured on the same window, which excludes plosives;
- **two physics tests:** rise time and flatness;
- **habituation**, which is startle physiology;
- **a two-sided seal:** a hit rate and a deployment-domain false rate.
Five defects, all non-blocking:

1. **The reference collapses in silence.** "The 90th percentile of his envelope over the last 60 s" is the room's noise floor when he has not spoken for a minute. Then +15 dB over the floor passes typing, mouse clicks and a mug. **Fix:** take the percentile over his voice-active frames only, with a floor at the population speech level at the deployment microphone. Before he has spoken, use that floor.
2. **"Spectral shape, cosine > 0.9" is unspecified, and with flat spectra it can generalise across event types.** Every transient that passes has spectral flatness > 0.5, and flat spectra are mutually similar. **Checked** (habit.py: 2,000 synthetic transient spectra with a tilt and 1–3 resonances of up to 12 dB, filtered to flatness > 0.5, on 40 bands). The share of **different** transients with cosine > 0.9:

   | Representation | Share > 0.9 | Median cosine |
   |---|---|---|
   | magnitude spectrum | **0.49** | 0.90 |
   | power spectrum | 0.11 | 0.68 |
   | dB, mean removed | 0.03 | 0.01 |

   On a magnitude representation, a typing burst would habituate about half of unrelated transients, such as a door after typing. That fails dishabituation, which real startle has.

   **Fix:**
   - name the representation (dB with the mean removed, or a learned-free cepstral shape);
   - add dishabituation by level: a transient ≥ 10 dB above the habituated set's level is counted as novel;
   - seal the hit rate **also after a 30-s typing burst**.
3. **The habituating series still adds up.** At 0.2 per event (IS-7 spec) scaled by exp(−n/3), a burst adds Σ 0.2·e^{−n/3} = **0.71** of δ_max, 0.68 of it within the first 10 keys. Recovery takes 5 minutes. So the first typing of each 10-minute window gives a near-maximal safety deficit, and the face shows it. "Habituates within a few keystrokes" is true per event, but not for δ_s. **Fix:** scale so that a habituating series sums to at most one event's increment, e.g. factor (1 − e^{−1/3})·e^{−n/3}, or habituate faster.
4. **Rise time cannot be measured on a 50-ms window.** State the rise-time envelope (1–2 ms resolution) separately from the 50-ms level window. Add the agent's own TTS through the speakers, after echo cancellation, to the desk-noise set.
5. **Still silent:** the visual "large motion onset" channel (kept or dropped), and Candor. One line each.

---

## E. Smaller items

### E1. κ_b's denominator is mostly his warm moments, but its noise share should be sealed

With â centred on his long-run median, E[(⟨w_b, â⟩ − θ_dz)₊ | median contact] is the tail of his within-session warmth variability plus read noise. A present but unresponsive face (a neutral partner) gives the noise-only tail. θ_dz = 2 posterior sd gives 0.0085 σ_post per tick.

Its share of median-contact intake, by the ratio r of his warmth sd to the read noise:

| r | noise-only share |
|---|---|
| 0.5 | **0.52** |
| 1 | 0.17 |
| 2 | 0.04 |
| 3 | 0.02 |

So for a partner who is hard to read, mere neutral presence feeds the bond at about half the rate of ordinary contact. **Seal it as an MT-5 number** (for example, neutral presence ≤ 10 % of median-contact intake in MT-2's daily simulation), or raise θ_dz when r is low.

### E2. The (b) gate needs a pass criterion and two preconditions

- **Pass criterion:**
  - the share of the visited state-mass with the correct sign of ΔQ (for example ≥ 0.95 of the visit-weighted mass with |ΔQ_truth| > 2 standard errors);
  - the number of seeds;
  - a stated policy-update rule (the damped nightly update of round 6 B1.4).
- **Precondition 1:** pass rich6's non-monotone synthetic world first. A simulator fitted to his sessions can only be as non-monotone as its fit, so passing it alone tests TD against the simulator, not against him.
- **Precondition 2:** close the echo self-loop (§C2) before (b) is switched on. Under (b) it becomes a gaming route.
- **Also before the gate can run:** put the Monte Carlo truth into value6b.py (round-6 item 4).

### E3. The convergence citations (R7, (b) only)

Every result IS-9 cites is for **linear** architectures:
- Tsitsiklis and Van Roy Thm 1, with the factor 61, is correct arithmetic for γ = 1 − 1/6000 and λ = 0.99;
- Gordon 2000;
- Perkins and Precup 2002;
- Melo, Meyn and Ribeiro 2008.

IS-9 keeps IS-8's W = cD + δ^{p−1}·softplus(u₀ + uᵀφ) with φ learned, which none of them covers. The hand-off's (b) section must do one of two things:
- adopt round-6's form (i): W = cD + δ^{p−1}(u₀ + uᵀφ) + D(v₀ + vᵀφ), φ frozen within the day, V = D − ((1−γ)/γ)·max(W, 0). Then the theorems apply to each day's evaluation;
- or claim boundedness only, through the clip and the ceiling.

### E4. The hazard

- **The 0.64-nat bound is KL(new ‖ day 1).** The reverse direction is **1.18 nats** (scale 0.7, shift 300 ms; Gaussian gap with mean 0.2 s and sd 0.3 s). State the direction, or quote the larger figure.
- **"Scale" is still undefined.** The KL arithmetic assumes it scales the time axis (the gap spread), not the onset rate. State that.
- **State the lived fit target:** the likelihood of his gaps (R1).

### E5. Round-3 carry-overs, one line each in the hand-off

- **Kakutani:** use the soft episodic read in the closed-loop map, so Brouwer applies, or cite Kakutani for the argmax.
- **The participation ratio of s_t:** report it from MT-2's simulation.
- **Reflex gains fixed forever:** under (a) these are the main need→expression route. Either state "innate, fixed; reshaped only through s_t's readouts" as a stated limit, or let a gain adapt by habituation (as the startle now does).
- **K11 and hysteresis:** state its position.
- **The joint (H, A) estimator:** write the instrumented regression with A's regressors included, not Ĥ alone.

---

## F. The derivations, in the form they should take in the hand-off

Each item is marked **[proved]** (a short derivation that holds under its stated premises), **[checked]** (numerically, synthetic), **[assumed]** or **[living]** (a sealed test, not a theorem).

**P1. Uniform boundedness** (for any input sequence; closed-loop ISS or incremental stability is **not** claimed).
- **Needs:** δ ∈ [0, δ_max] by the clip. [proved]
- **Memory heads** (two heads, unit keys, residual clipped at E per component): ‖M_t^{(h)}‖_F ≤ α_h^t‖M_0^{(h)}‖ + β_h E√n_v(1 − α_h^t)/(1 − α_h). The sum is bounded by the sum of the heads. [proved]
  - The bound is vacuous in size. The working condition is Σβ_h < 2 for repeated keys, with Σβ_h = 0.08 in the spec. [proved]
- **LRU:** |λ| ≤ r_max = 0.999 by parametrisation. Worst-case gain √((1 + r)/(1 − r)) = 44.7 with the normaliser. [proved]
- **Episodic settle:** the damped CCCP step is a descent, and its fixed points lie in conv(X) + q. [proved]
- **Posture:** c by projection onto the physical box. [proved]
- **Habit and hazard:** h ∈ [−L_E, L_E]; hazard shift and scale clipped. [proved]
- **Slow parameters:** bounded by weight decay **with clipped gradients**. Say "clipped". Weight decay alone does not bound SGD iterates under unbounded gradients. [proved, given the clip]

**P2. Bond satiation, under (a).**
- **(i) Per-choice bounds.**
  - Drafts and posture targets: |Δ log-odds − Δ log E₀| ≤ 2L_E = 2 nats. [proved]
  - Onset: the per-transition KL from the day-1 hazard is ≤ 0.64 nats (new‖day 1), or ≤ 1.18 nats in the reverse direction, under the Gaussian gap approximation. [proved, under the approximation]
  - The snippet bias: μ·range(b) ≤ β·m_sim, so recognition decides and needs break near-ties. [checked: retrieval 0.97 at the bound against 0.99 at μ = 0]
  - No need term enters choice (τ_V → ∞). **Under (b): add L.**
- **(ii) The rate identity.** δ_{b,T} − δ_{b,0} = λ_bT − κ_bΣι_bΔ + C⁻_T − C⁺_T. So the relieving intake is λ_bT − C⁺_T − (δ_{b,T} − δ_{b,0}). The long-run relieving intake rate is ≤ λ_b whatever the partner does, and intake at the floor has zero value (D′(0) = 0). [proved]
  - The intake it counts is belief-dependent (â, θ_dz). It now has a presence gate only.
- **(ii′) Sad and engaged.** The gaze and words loadings must satisfy κ_b⟨w_b, a_min⟩ > λ_b. [living: L1; Q-IS2]
- **(iii) Invariance, not unbiasedness.** ∂â_t/∂c_{t−τ} = 0 for 1 ≤ τ ≤ τ_H, provided:
  - the return is linear and ungated;
  - Ĥ = H **and** Â = A;
  - R∘Ren is inverted exactly on the row space of J.
  [proved under these premises]
  - **The instrument's conditions:** first-stage F ≥ 10, interior dither, 0.5–3 Hz band, amplitude linearity.
  - **Stated residues:**
    - a warmth-gated return (38 % of A1's self-intake survives; [checked]);
    - gaze capture;
    - the intercept equivalence A s ↔ B ā_j, fixed by person-normalisation and zero-mean A;
    - his genuine warmth within τ_H counted as reflection;
    - reflection beyond τ_H counted as warmth (§C3);
    - **the own-voice echo (§C2);**
    - replays, photos and third parties (§C1).
  - **Under (a), (iii) matters only for the reflex loop's gain, because nothing learns from its bias.**
- **(iv) The pull fades.** Every need effect on behaviour is exactly 0 at δ_b = 0. [proved]
  - The snippet bias's bond part is ∝ D_b′(δ_b) = δ_b.
  - The relief reflex is ∝ −ΔD_b, which is 0 at the floor (R1).
  - Surplus is worthless, not aversive, so there is no push below the setpoint.
  - **Under (b):** the learned pull fades as δ^{p−1}, while the true pull fades as about δ^p (5–25× too large near the floor), and its **sign is not guaranteed** in non-monotone worlds. Hence the gate.
- **C3 (i), the value ceiling,** holds for any policy (Keramati's identity with D ≥ 0). Under (a) no value enters choice, so it is moot. [proved]

**P3. What learning converges to.**
- **The memory, as a mean field.** Assume M varies slowly relative to the keys' correlation time. (IS-5's "independent keys" is the wrong premise.) Then, in the shared-key case, S̄ = C_vk(C + I/c)⁻¹ with c = Σ_h β_h/(1 − α_h), and the heads share S̄ in proportion to β_h/(1 − α_h). **This is a small-step statement:**
  - about 10 % from the predicted point at Σβ = 0.1, and 58 % at Σβ = 1.2;
  - at the spec's two heads and d_k = 256, the sum fits 0.97 of the map after 30 minutes.
  [proved, with the small-step condition; checked]
- **Regime:** constant plasticity, so a stationary guarantee (the mean fixed point plus O(β) misadjustment) that tracks a changing partner.
- **H:** the instrumented estimator is consistent given relevance. It identifies slowly (about ±25 % after 1 h at 8 % dither for one scalar kernel; slower at the spec's 5 %). [checked: 0.30 against 1.12 naive]
- **T_j:** median and MAD over his past sessions, consistent for his baseline. [assumed stationary]
- **Nightly Benna–Fusi chains give power-law forgetting.** [assumed: cited, not shown for this system]
- **The habit under (a):** a clipped self-reinforcing count, bounded only, with no limit claimed; MT-4 measures it.
- **The closed loop:** a fixed point exists by Brouwer on P1's compact set, with soft retrieval and soft choice, assuming his responses are continuous in the agent's behaviour. Uniqueness is not claimed. [proved under the assumption]
- **(b) only:** the convergence of the value is not proved for the carried form (R7). If W is made linear with fixed φ, each day's fixed-policy evaluation converges with error factor (1 − λγ)/(1 − γ) ≈ 61. Across days the weights reach a bounded region only, with the tilt chattering about 0.4 nats per day undamped. [checked, round 6]

**P4. Identifiability.**
- **His posture** is identified only on the row space of J = ∂(R∘Ren)/∂c. e_sat lies inside it. [proved]
  - The avatar's limits (AU6 0.00, frown 0.04–0.06, full smile 0.36) make the face channel a mouth-smile read. [measured; Q-IS2]
- **From Seamless (train, in fold):**
  - T_j's form and population prior;
  - the emissions' population priors, up to the latent's similarity transform, with a's scale fixed only once living ties a to δ_b through w_b and B's ball around T_j(e_sat);
  - the hazard and codebook;
  - ρ.
- **Not identifiable from Seamless:**
  - H (observational bias about 4×; [checked]);
  - the needs and their constants;
  - M;
  - W;
  - **the readouts' weights on δ.** These are not identifiable from living by self-prediction either, so they are innate (§B2). Add this line.
  - (λ_j and Γ are withdrawn.)
- **Gaze and words** are emissions of a learned by living, not read through the body. That is a stated limit of Principle 3's reach.

**Still unproven, and properly labelled as such:**
- (ii′), as L1;
- the Benna–Fusi forgetting in this system;
- the 3-step settle (MT-2);
- the dither's first stage (MT-2);
- the habit's long-run distribution (MT-4);
- L4's power (the pilot);
- for (b), the value's sign and convergence.

**Wrong if copied through unedited:**
- the 1-s prediction (R4);
- the photo prediction (R5);
- "not which words" (R3);
- P2 (iii)'s contingency clause (R6);
- the linear-theory citations for the softplus W (R7).

---

## G. Verdict and the hand-off edits

**Verdict: write the consolidated hand-off to research/mechanism/to-test/internal-state.md, marked as waiting on Q-IS1, Q-IS2 and reading round 8. No round 8 of design is needed.** The edits below are text and specification changes, with no new mechanism or check. They go into the hand-off directly. A short independent read of the hand-off against this list is enough; a full critique round is not needed.

**Required in the hand-off (ranked):**
1. **R1, the readouts.**
   - They are trained by likelihood only: day 1 on Seamless; lived, the hazard's shift and scale on his gaps.
   - No target or weight is ever relief, intake or his expressions.
   - The δ-weights are innate, with their values given.
   - Reflex gains scale with −ΔD_i.
   - Explicitly exclude IS-1's relief-trained U.
2. **R2, the habit:** counts of the executed option, never outcome-weighted.
3. **R3, the need path into words:** state the snippet route, its bound and its fading. Restate L2 and MT-10 as measures of it. Say how drafts are chosen under (a): one draft, or h on an s_t cluster.
4. **R4, the 1-s delay prediction:** intake equal or higher, from reflection beyond τ_H and shifted gaze.
5. **R5, presence and MT-5:**
   - an innate face-motion term in the presence gate (or MT-5's photo row restated as nonzero);
   - the own-speech mask on the voice channels, with an empty-room-with-agent-speaking row;
   - neutral presence's intake share sealed (§E1).
6. **R6, remnants and reach:**
   - withdraw A7 and L-pilot;
   - rewrite P2 (iii)'s gate sentence and widen the replay limit (TV, third parties, photos);
   - list each need's ablation reach under (a);
   - keep W out of the first-build engine;
   - name (a) as zero policy precision on G.
7. **R7, the (b) section:** a linear-in-parameters W with fixed φ, or a boundedness-only claim. Add the gate's pass criterion, rich6 as a precondition, the echo fix as a precondition, and the Monte Carlo truth in value6b.py (§E2–E3).

**Non-blocking, into the spec as stated:**
- **The startle** (§D):
  - a voice-active reference with a floor;
  - a named spectral representation with level dishabituation, and a post-typing hit-rate seal;
  - a summable habituation series;
  - a rise-time envelope separate from the level window;
  - the agent's own TTS in the desk set;
  - the visual channel and Candor.
- **The hazard KL direction and "scale"** (§E4).
- **The round-3 carry-overs**, one line each (§E5).
- **The derivation list in §F,** with its labels.

**For the operator, unchanged:** Q-IS1 (now with (a)'s reach stated plainly: needs shape expression through reflexes and recall, and choice only through recall), and Q-IS2. **New, for information:** under IS-9 a replay, a photo of him smiling, or someone else's warmth in view feeds the bond need. The agent cannot cause any of them, and nothing in the build seeks them.

---

## Appendix: the checks (numpy, synthetic; rebuildable from these descriptions)

- **live7.py (the candidate's), unchanged, run from a scratch directory.** It reproduces every cell:
  - replay flagged within its session: 0.21 / 0.00 / 0.00 at σ = 0.3 and 0.03 / 0.00 / 0.00 at σ = 0.45;
  - a live partner wrongly flagged: 0.000;
  - multi-session detection: 0.98 (median 2), 0.39, 0.73, 0.04.
  - **The live false-alarm rows assume the true w.** The misspecified-w rows of round 6 B3.3 are not re-run. That is moot now.
- **habit.py:**
  - 2,000 synthetic transient spectra on 40 bands: log power = a linear tilt (±10 dB) plus 1–3 Gaussian resonances (0–12 dB, width 0.03–0.2 of the band), kept if the spectral flatness of power > 0.5;
  - pairwise cosine on magnitude, power and mean-removed dB;
  - and the sum Σ_n 0.2·e^{−n/3}.
- **Closed forms:**
  - the noise-only share of bond intake: E[(X − 2)₊] for X ~ N(0, 1) against X ~ N(0, 1 + r²), r ∈ {0.5, 1, 2, 3};
  - the Gaussian KL in both directions for a 300-ms shift with scale 0.7 or 1.4 (day 1: mean 0.2 s, sd 0.3 s);
  - TvR's factor (1 − λγ)/(1 − γ) at λ = 0.99 and γ = 1 − 1/6000: 60.99;
  - the floor's leak-and-clear step λ_bΔ = 0.1 s / 3 days ≈ 3.9·10⁻⁷.
