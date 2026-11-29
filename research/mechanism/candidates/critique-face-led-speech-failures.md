# Critique of candidate 4, face-led speech: concrete failures and argument checks

Critic: independent; I did not write the design or either sketch. Written 2026-11-29 under Q19: concrete failures, not rigour.

Read in full: face-led-speech.md, sketch-action-readiness.md, sketch-commitment.md. Also read: brief.md; questions.md Q15, Q18, Q20, Q22, Q26, Q29 (with the 2026-11-28 extension, D104) and Q36; conjecture-five-passes.md; design-cayley-ledger.md §0–§2.14 and §3.1–§3.12, with the r7 ledger text (§2.13 of `.r7.md`) and its code (`sims/design-g7/checks.py`, `ledger7`); lessons L1–L20 at the ends of dyadic-map-memory.md, character-reading.md and concern-attention.md; mac-m3-measured-dyad-facts.md; DECISIONS.md D95, D118, D127, D129; research/seamless-interaction.md (transcript and VAD format).

Numbers marked (S) come from a scratch numpy check: `/tmp/claude-0/-home-user-affect/d4aa9cec-60ea-5e0a-825a-9bb4b007f388/scratchpad/fls_checks.py`, output `fls_out.txt` next to it. It uses `ledger7` copied verbatim from the repository (attenuate-only clamp, 0.10 floor; the 9.1 ledger adds lagged constraints and κ = 0.70, which act on toward slopes in the same way). It runs on synthetic streams. It is algebra about the design's own rules, not evidence about people.

---

## Summary

**Fatal (to what the design claims as its own).**
- **F1. P2 is false as a bound.** The ledger limits one thing per channel: the toward slope of the partner-caused part against his *same* channel. It does not limit the size of the partner-caused display. A display that moves away from him, or moves on a channel other than the one he moves, passes untouched (S: 100 % kept at slope −0.58; 82 % kept on a cross-channel route). Three further points break the bound: the quantisation in R is not Lipschitz; after the first selection that differs, the words differ by more than any function of the current Δr; and the onset reads his face directly. The design's own contribution beyond the sketches (§4: "P2, the transfer of the face's safety bound to the words") therefore does not hold. What survives is a typing statement: if Δr ≡ 0 and the onset shift is removed, his face cannot change the words.
- **F2. The shadow that P2 and L11 need cannot be run as described.** P2 needs a shadow whose words diverge from the factual ones. After the first divergence, the shadow transcript pairs the shadow agent's words with his factual replies to different words. That needs a second Claude pipeline fed with words never spoken, or a replay of the factual drafts, which is exact only up to that first divergence. Either way the ledger then polices a fictional Δ. If the shadow instead holds the words equal (rule 10), L11 is open again.

**Serious.**
- **F3. Principle 6.** P5 is false. His face writes b (Q22). The forward model Ĵ is fitted on that body, and on bodies his replies write, so readiness favours acts that his smiles and engagement reward (L12, L18). The do-intervention names only his words, and only in J's gradient, not in Ĵ's target.
- **F4.** An uncapped route runs from his face to the whole display: appraisal → z (minutes to hours) → the weights → y^T. It reaches past the 300-s ledger scan. The weights' entropy is a whole-face amplitude dial (L13; S: ×3.5), and β is one scalar for every channel (Q18).
- **F5. r is not the "non-echo face".** At the AU floor and under the ledger's attenuation, r = R(y − e) carries −e (S: slope −0.28 overall, −0.56 at the floor). His smile reaches the words that way.
- **F6. Content-carried mimicry in m_φ.** Linear residualisation at lags 0–3 s leaves the variable echo and the echo that his words predict in y_⊥. The words route to the face has no amplitude cap, and the ledger cannot see it. The merge dropped this point from the weak points.
- **F7. M is not ready** (§4). Its scoring double-counts context. M3 is degenerate (S). The runtime channel r removes the head cues M is expected to find. The distractors leak utterance type and conversation phase. And any small positive gain counts as a pass.

**Fixable or argument errors.**
- **F8.** P4 and the T2a prediction are derived for the commitment sketch's learned display, which the merge removed. With the bottleneck bypassed, the face does not fall back to the innate rows.
- **F9.** P1 is false for the onset and for the draft pool.
- **F10.** Tempo reaches the display through the per-partial updates. The shadow holds tempo equal, so the ledger sees none of it, contrary to weak point 5.
- **F11.** The onset shift is a hand-written turn-taking rule (Q29).
- **F12.** Not at the centre: the face is population preview statistics, the voice is innate rows, and nothing marks where emotion is.
- **F13.** Several objects are undefined or inconsistent: the appraisal, Γ_own, pending tension, which parameters J trains, and the self-model adapter, which P7 names and the object never uses.

**Verdict on M:** not ready to hand to the Mac. The changes needed first are listed in §4.4.

---

## 1. Numbered findings

### F1. P2: the ledger bounds toward slope, not magnitude, so the words have no bound (fatal to §4's claim)

**The claim.** "The partner-caused shift in selection log-odds is bounded by γ L_F ‖R(Δy − Δe)‖, which is bounded by the per-expression ceilings that bound Δy."

**What the ceilings bound.** conjecture-five-passes §1.3 and the ledger (§2.13; r7 §2.13 steps 1–4) constrain one statistic per channel k: the in-phase toward slope of the partner-caused part Δ_k against *his* deviation on the same channel k, at the scanned windows and lags.
- The bound is one-sided (β ≤ κ c_k).
- The constraint is skipped while his deviation is below 0.10 of its running RMS.
- The clamp is attenuate-only.

Nothing in it bounds |Δ_k|. Theorem 1 does turn CG into a magnitude bound on *steerable gain*, but only against a partner who co-modulates his counterpart in step. The ledger enforces the slope only on the path that actually happens. A partner who does not co-modulate, or a natural partner, leaves Δ_k free.

**Scenario 1 (cross-channel).** He smiles. The appraisal in P raises some body variable, and Ĵ shifts the weights toward an "ask about it" particle. That particle's m_φ preview raises the agent's inner brow (BI).
- His BI barely moves, so the ledger's BI regressor sits near its floor or is uncorrelated with the route.
- (S) A +0.3-gain route from his lip pull to the agent's BI: 82 % of its RMS is kept, the 30-s toward slope after the ledger is −0.04 against κc = 0.07, and peak-to-peak 0.17 survives.
- If his brow co-moves with his smile (ρ ≈ 0.3), 73 % is still kept.

**Scenario 2 (away).** A route that lowers the agent's brow when he raises his (gain −0.6) is kept at 100 %, slope −0.58, with 0 frames changed.

**Consequence.** Δr is as large as the display's range on every channel and in every direction except the toward one. Through F, Δr moves the selection by up to the full log K. His face steers the words, and the design's ceilings give no bound on how much. That alone may be acceptable: Q22 and the build core's care load (C_F) let his face reach the words. But the claim "the words route inherits the face's bound" is false, and "closes L11" holds only in the sense of F2.

**Three further breaks of the same claim.**
- **(a) Quantisation is not Lipschitz.** r is "quantised per channel at a visibility step". A Δy of 0.01 that crosses a step boundary gives Δr = δ_k. So L_F‖Δr‖ is not bounded by any multiple of ‖Δy‖.
- **(b) Divergence breaks the Lipschitz induction.** Once a selection differs, X ≠ X^sh. At every later turn, q_pop(·|X), the onset hazard, the particles, μ(X), M(X), the snippet key and Claude's drafts all differ, and none of these differences scales with ‖Δr_t‖. The induction gives only *functional* dependence: if Δr_s = 0 for all s, the words are equal. It gives no bound. A one-step difference in r at turn 3 can change every later turn.
- **(c) The onset reads his face directly.** §2 shifts the onset by "the agent's reading of whether his face previews more speech", and P6 places that reading in P. The onset decides which ASR partial ends X at the deadline, and whether the third final fork (Claude p50 about 2.2 s) has returned. So the draft pool, and hence w*, depend on his face through a channel that is not Δr at all. P2 lists the onset under "remaining" but still states that the partner-caused selection is "a function of Δr only". That statement is false.

**Possible fix.**
- Restate P2 honestly, as typing: his face reaches the words only through the displayed non-echo face and one timing input.
- Drop "bounded by the ceilings".
- If a words bound is wanted, it must be stated in a words metric. For example, a per-turn cap on the partner-caused change of selection probabilities, measured in the shadow, with its own ceiling. That is a new constraint and a new choice for the operator, not a consequence of the ledger.
- The alternative is to return to sketch-commitment's typing, in which P never reads his face. There P2 is exact (F-freeness), at the cost of Q22: strong expressions would come from words only. That needs the operator.

### F2. The shadow that P2 needs is either fictional or reopens L11 (fatal as written)

**The two options.** P2 needs Δ = factual minus "the shadow run with his face neutral", with the shadow's words allowed to differ. Weak point 4 offers a second Claude pipeline, or a replay of the factual drafts under the shadow's weights.
- **Replay** is exact only until the shadow first picks a different draft. After that, the factual drafts answer the factual X, not X^sh, so the shadow's "choice" among them is not what the shadow agent would do.
- **A second pipeline** sends Claude a transcript in which the shadow agent's words are followed by *his recorded replies to different words*. Example: the shadow says "I'm sorry to hear that", and his factual next line, said to a joke, is "haha, it was hilarious".

**Consequence.**
- The shadow's q_pop particles, its m_φ previews and its body (which hears his words) run on a conversation that cannot occur.
- Δy then contains a large divergence term that is not the effect of his face in any useful sense: different preview content for minutes.
- The ledger polices that fictional Δ. Where it happens to co-vary with his face, the ledger trims the *total* partner-caused part, fast mimicry included (D81 must stay). Where the real face route is masked by the spurious Δ, it lets copying through.
- The second pipeline also doubles Claude use (up to about 10 calls per turn against 3 in the build core; Q37).
- If instead the shadow holds the words equal (build-core rule 10), Δr no longer covers the words-mediated part of his face's effect on the agent's face, which is exactly L11.

**Possible fix.** None that keeps P2's scope.
- Option one: hold the words equal (rule 10) and declare the closed loop through words as an uncounted route, measured offline by partner swap (T2b) at the lag between turns.
- Option two: make P F-free (sketch-commitment), so the shadow is exact without diverging.

### F3. Principle 6: readiness weights are fitted to what his face and replies do to the body (serious)

**Claim P5.** "No term of J or of any weight reads his face, smiles, attention or time." This is false in the merged object.
- **The face route.** The P row reads "his read face, through the agent's own appraisal (Q22)". So b and z are written by his face. The weights are w_i ∝ q_pop^α exp(β Ĵ_i(b, z)), so they read his face.
- **The forward model.** Ĵ is "a forward model learned on the agent's own body" of the change in b if the agent says e_i. Fitted on living data, its target after an act contains everything that changed b after the act: his face's response (through the appraisal) and his words' response (contact, information).
- **The do-intervention does not reach Ĵ.** It is stated only for J's credit and only for his words ("his later words held at their recorded values"). It is not applied to Ĵ's training target, and not to his later face at all.
- **The sketch did not have this problem.** In sketch-action-readiness, Ĵ used b^sh, the body in the shadow with his face neutral. The merge replaced it with Ĵ(b, z) on the factual body, and that reintroduces L18. L18 reads: "Draft scoring stays on the agent's own predicted body change from a state his face cannot write". Here scoring goes through the display, but the display is the only scorer.

**Scenarios.**
- Questions reliably draw long, informative replies. Information and contact deficits fall, so Ĵ rises for question particles. The face previews questions, and question drafts are selected. That is engagement-seeking, a reward for his time and attention.
- Acts after which his face brightens lower the appraisal's aversive load, so Ĵ rises for them: a smile-seeking route.
- **Own words heard.** P reads its own words heard, and credit flows along "own words heard → b". The merge dropped sketch-commitment's contraction form Γ_own ("pleasant words pay no more than relevant ones; zero at satiety"). With no form stated, hearing its own warm or agreeing drafts can relieve b, so the face learns to select warm drafts: flattery without even needing his response (sketch-commitment weak point 6).

**Possible fix.**
- Fit Ĵ on a body recomputed in replay with all of his inputs after the act's onset frozen at their pre-onset values. The body then changes only through the agent's own words heard, display costs and time.
- State Γ_own's contraction form and the rule "at satiety, zero".
- Make contact read his presence only, not his turns elicited after the act.
- Apply the do-intervention to his face as well as his words.

### F4. An uncapped route from his face to the display, slower than the ledger, and a whole-face dial (serious)

**The route.** His face → appraisal → b and z (z: "minutes to hours") → Ĵ → weights → y^T = Σ w_i m_φ(e_i, −δ_t). Nothing on it carries a cap.
- In the build core, every route that reads his face is counted with a sup-gain bound. The ledger there is the backstop, and "Knowing never sets a gain on a path to the agent's face (rule 6)". Q20's answer requires every path from knowing to expression to pass through the built-in limit.
- Here the main expressive display is an uncounted route from knowing, and the ledger alone limits it. The ledger scans only lags up to 300 s.
- **Scenario:** he smiled through the first 10 minutes. z then holds the weights on positive-reply particles, and the agent smiles now, through m_φ's pre-reply smiles. That is a delayed copy beyond the scan (design-cayley-ledger §2.13: "Routes delayed beyond 300 s are outside the scan").
- **Cost to fast mimicry.** Where the route is toward-correlated with his face, it uses up the ledger's 0.70 c budget, and the attenuate-only clamp then trims the fast echo too. The build core accepted that cost only for extreme partners, because its counted routes are small. Here a large uncounted route makes it the normal case.

**The dial.** The size of y^T is set by how concentrated the weights are.
- (S) With 16 previews of norm 0.29, ‖y^T‖ is 0.072 at uniform weights and 0.255 when β times the spread of Ĵ is 8. That is a ×3.5 gain on every channel at once, set by b and z, which his face writes over minutes to hours.
- Under L13 this is a slow state that scales all of the agent's own displays. It must be named and bounded, and kept off the memory-integrated side (L3; z is a memory).
- β is also one scalar that sets how strongly the partner-driven state moves the whole face. Q18 requires such strengths to be per channel, named and bounded.

**Possible fix.**
- Give the appraisal route a per-channel sup-gain budget inside 0.974 c, as the build core does for its appraisal display: a zero-DC band-pass, per-channel sets and the sign prior.
- Bound the readiness entropy's effect on amplitude, for example by normalising ‖y^T‖ to an innate level, or by a per-channel cap like |L_d,k| ≤ 0.45.
- Do not let z reach the weights. Alternatively, put z's effect on the display under a cross-minute metric.

### F5. r carries the echo through the AU floor and through the ledger (serious; easy to see)

**The floor.** y = Ledger(sat(y^T + y_reflex + e)) and r = R(y − e).
- m_φ's targets are deviations from a 20-s baseline, so previews are often negative. Most AUs rest near 0, so sat clips at the floor.
- There sat(a + e) − e = −e whenever a + e ≤ 0: his smile's echo lowers r_LP one for one.
- (S) With zero-mean previews (SD 0.08) and an echo e ≥ 0, half the frames have a < 0. The slope of the echo-caused part of r on e is −0.28 overall and −0.56 in the floor region.

**The ledger.** When the ledger scales the partner-caused part x = Δy^T + e by a factor a < 1, the partner-caused part of r becomes aΔy^T − (1 − a)e, unless the design splits the attenuation between e and y^T, which it does not say it does.

**Consequence.**
- His smile pushes the decoder toward "less smiley" drafts: a sign-flipped route from his face to the agent's words, outside "the agent's non-echo face".
- The clipping also means F, fitted on human deviations that can be negative, reads faces it never saw in training, so its decoding of r is off-distribution.

**Possible fix.**
- Compute r from the pre-saturation, pre-ledger non-echo display: r = R(sat(y^T + y_reflex)) in the agent's own units, with a resting offset so previews below baseline can render.
- For P2's typing, use the ledger's attenuation of y^T alone, and prorate the attenuation explicitly.
- This changes what "what a person could see" means, and that should be said.

### F6. Content-carried mimicry in m_φ is a word-driven face route with no cap, invisible to the ledger (serious; dropped in the merge)

**Residualisation.** It is linear at lags 0–3 s. It removes the *population-average* linear echo, and leaves three things in y_⊥:
- (i) each listener's variable echo: how much this person smiled back, which varies with their own state;
- (ii) nonlinear echo, such as a thresholded laugh return;
- (iii) echo at lags beyond 3 s.

**The fit.** m_φ is fitted on speakers' pre-onset faces, which also contain (iv) the face the partner's *words* predict: a smile before replying to a joke.

**At runtime.** The particles come from q_pop(·|X), and Claude's drafts are written to his words.
- So y^T contains the face that people show after words like his. When his words and face co-vary, as they naturally do (conjecture §4 point 3), the agent's face follows his face through his words.
- That route is T (identical in the shadow), so the ledger cannot see it. Unlike L_d (|L_d,k| ≤ 0.45, pooled correlation reported as F23), it has no cap and no report.
- sketch-action-readiness weak point 3 named it. The merged design dropped it from its weak points.
- Combined with F4's readiness mass, 1 − w_0 (T-typed), this is a T-typed whole-face dial on a content-carried echo.

**Possible fix.**
- Cap y^T per channel, as L_d is capped.
- Report m_φ's pooled correlation with the partner's face through his words at fit time (as F23).
- Residualise on the partner's words too: fit the face that X predicts, L_d-style, and remove it before fitting m_φ. That also fixes the double-counting in M (F7).

### F7. The measurement M (serious; details in §4)

Summary of §4:
- The score log p(face | e) + log q_pop(e | X) double-counts the part of the face that reacts to X.
- M3 is degenerate. y_∥ is a function of the partner's face, and the listener's variable echo lies in y_⊥. (S) gain(y_∥) is 0.000 bits and gain(y_⊥) 0.081 bits, so M3 "passes", yet 0.060 of those bits come from the echo-intensity term.
- The runtime channel r (1-Hz low-pass, sampled at 1 Hz) removes the nods and shakes that M2 predicts as its largest gain.
- The distractors leak utterance type, length, conversation phase and turn position.
- M1's window is usually the person's own articulation of the previous segment.
- There is no effect-size threshold, so 0.02 bits counts as a pass.

### F8. P4 and T2a are derived for an object the merge removed (argument error)

**P4's reasoning.** "Remove the bottleneck (select drafts from Ĵ directly). Then the learned part of the display gets no gradient from J, and the face falls back to the innate rows." In sketch-commitment the display had learned parts (U_θ and ρ_θ). In the merged object, y^T = Σ w_i m_φ(e_i, −δ_t), with m_φ frozen and w set by q_pop (frozen) and Ĵ (a supervised forward model).

**What actually happens with the bottleneck off.** The weights are computed exactly as before, so the face shows the same previews at the same amplitude. Only J's gradient into z changes route.
- The face does not fall back to the innate rows.
- T2a's prediction ("the learned display variance falls to the innate level") is wrong.
- The ablation would show no change in the face, which would wrongly count against the design.

**A related gap.** The design does not say which parameters J trains.
- If J trains z through Ĵ, then Ĵ stops being a predicted body change and becomes a policy score. L5's "own predicted body change" no longer describes it.
- If J does not train Ĵ, z is being trained to make a frozen forward model mispredict in useful directions.

**Possible fix.**
- Re-derive P4 for the merged object. The candidate ablations are: the weights' entropy under the bypass (J no longer rewards a concentrated, legible readiness), the m_φ shuffle (sketch T-C) and the low-dimensional readiness (c1).
- State J's trainable set.

### F9. P1 is false as written: the onset and the draft pool read P (fixable)

- The read table says A reads only r and X, but the onset shift reads ρ, which P6 places in P.
- The onset decides the deadline, and with it which drafts exist and which partial ends X.
- When the 2 partial forks are called, and what triggers them, is unstated. If R or P triggers them, P reaches the pool.
- The voice is driven from P through the innate synergy rows, not through the face. P1 does not cover the voice, but the claim of an "honest face" (§1) does.

**Fix.**
- Move ρ into A as a direct, counted F input, or drop it.
- Fix the fork times on T alone (fixed times after his turn start, not his rate; see F10).
- State that the voice bypasses the bottleneck.

### F10. Tempo reaches the display, and the ledger cannot see it (fixable)

- "The plan at 2 Hz and on each ASR partial". His partial rate therefore sets how often the particles are redrawn and y^T jumps.
- His words and their times are identical in the shadow, so this route is identical in both runs and invisible to the ledger. Weak point 5's "counted by the ledger as far as it moves level slopes" is wrong.
- This is build-core claim T1 (tempo does not reach the face) and lessons L6 and L17.

**Fix.**
- Update the plan on the 2-Hz clock only, reading the latest partial's content (a content value, not a count).
- Use a fixed particle refresh with no per-event resampling.
- Test by sweeping his rate from 5 to 30 utterances a minute.

### F11. Q29: the onset shift is a hand-written turn-taking rule (fixable)

**The rule.** "Shifted by at most ±0.6 s by the agent's reading of whether his face previews more speech". Both the direction (hold back when he looks about to go on) and the size are hand-set. That is Levinson & Torreira's go-signal written as a rule.
- The build core removed exactly this kind of rule (audit S34–S36) and replaced it with a hazard learned from dyads that reads both faces.
- The ±0.6 s is not an allowed innate item (body, reflex, newborn pattern, per-expression copy ceiling). It is a bound on behaviour.

**Fix.** Learn the hazard on Seamless with the m_φ reading of his face as one input, under a fitted, bounded contribution. A cap on how much an F input may move the timing is a data-flow guard, which Q29 allows. The direction must be fitted, not written.

**Other items checked.**
- The visibility step: a general perceptual constant, not situational. But it breaks the Lipschitz argument (F1a).
- The partial-turn fork text: new text that the operator must approve. Q36 approved only the present text (answer A, D104). Under the Q29 extension it may hold no behaviour guidance. "Write what you would say next" is neutral, but any wording about his unfinished turn is an instruction, and the transcript needs an observable "[still speaking]" marker.
- "Pending tension" (sketch: 3 latch constants and a 0.8 merge threshold): an innate drive to say what was readied. It must be justified as a body variable or as a general bias. The merged design leaves it undefined.

### F12. Not at the centre: an interface layer around a population face model (serious for the brief)

**The face.** It is Σ w_i m_φ(e_i, ·) plus innate rows plus the echo.
- m_φ is a frozen map from utterance content to how strangers' faces move before saying it, fitted on Seamless.
- The agent's state only chooses weights over candidate utterances.
- That is the brief's rejected "talking head that reproduces the statistics of human video", conditioned on Claude's drafts: the face nods because people nod before saying yes.

**Living.** It never changes the expressive repertoire, against the long-term goal ("acquires … its expressions by living with people").

**Emotion.** The design names no locus.
- The body is six innate scalars.
- z is a 64-d GRU with unspecified dynamics, read only through Ĵ.
- Readiness is intention, not affect (sketch weak point 9).
- Valence is a readout of Σ w Ĵ.

**Brief items.** One state driving face, voice and Claude holds for face and words only; the voice is innate rows (no audio offline; D118). The structure over people, relationships, episodes and time is absent: no per-person structure except the self adapter, which F13 shows is not wired in. It answers one open problem of the brief, the interface theory, and should be presented as that, not as a core.

**The influence trade.** If M gives what the data suggest (§4.3, about 0.02–0.09 bits per utterance), the agent's state reaches its words at a few percent of the build core's log₂3 = 1.6 bits per turn (R18′). When r says little, F's μ(X) term selects the most typical draft for a 4-min stranger conversation. The bottleneck then becomes a typicality filter on Claude, so "changes what it says" weakens to almost nothing.

### F13. Undefined or inconsistent objects (fixable)

- **The appraisal** (Q22 in P). Neither its form, nor its inputs, nor its gain is given, so its bound (F4) cannot be stated.
- **Γ_own.** Its contraction form was dropped (F3).
- **The self-model adapter.** P7 has it "fitted nightly on its own acts, with the commitment term removed", but the weights use q_pop^α, not an adapter, and the merged object has no commitment term. If the adapter replaces q_pop, then his face, through Δr, shaped the acts it trains on: a cross-session route, in the spirit of L4.
- **Contact and information.** What writes them is unstated (F3).
- **J's trainable set** is unstated (F8).
- **The particles.** Are they resampled or persistent (sketch: "the 8 best are kept")? If persistent, the selection has memory and per-event updates are counts (F10).

---

## 2. Argument checks P1–P7

| Property | Verdict | Why |
|---|---|---|
| **P1** (the face is the only channel to the words) | **Wrong as written; holds after a fix** | The onset reads ρ in P (F9), the draft pool depends on the onset, and the fork triggers are unstated. For the selection among a fixed pool, given X, r and the drafts, it holds by the read table. The clamp test T1a checks only the fixed-pool part. |
| **P2** (the face's bound covers the words) | **Wrong** | (i) The ledger bounds the per-channel toward slope, not ‖Δy‖; away and cross-channel partner-caused displays pass in full (S, F1). (ii) Quantisation is not Lipschitz. (iii) After divergence, X differs, and the induction gives only functional dependence, no bound. (iv) The onset reads his face directly. (v) r carries −e (F5). (vi) The shadow cannot be computed after divergence (F2). Only the typing statement survives: if Δr ≡ 0 and the onset shift is removed, the words are equal. |
| **P3** (the face leads the words) | **Holds with gaps** | Positive information follows by construction when particles and drafts overlap. Gaps: (a) during his turn the particles are mostly q_pop samples, because Claude's drafts arrive about 2 s or more after the forks. The preview is of what a population speaker would say, and it binds Claude's drafts only as far as they resemble those samples. If the 3 final drafts are similar in embedding, the selection carries about 0 bits. (b) "Bounded above by what human faces foretell" is not an upper bound: the agent's previews are noise-free, so F can decode them better than it decodes human faces. |
| **P4** (show to speak) | **Wrong for the merged object** | There is no learned display; with the bypass the face is unchanged (F8). |
| **P5** (Principle 6) | **Wrong** | The weights read b and z, which his face writes. Ĵ's target includes his face's and replies' effect on b. The do-intervention covers only his words, and only in J (F3). Γ_own is unspecified. |
| **P6** (Q22 kept) | **Gap** | His face reaches P, but the appraisal is undefined, and its route to the face is uncapped and slower than the scan (F4). The claim that it reaches the words "only by first showing on the agent's own face" is broken by the onset route (F9) and by the echo leak (F5). "Reading him through its own body" uses the population m_φ, not a model learned by the agent's own body. That is formally Principle 3 and functionally narrow (onset timing plus whatever the unspecified appraisal does). |
| **P7** (time scales) | **Gap** | The GRU's minutes-to-hours dynamics cannot be fitted on 4-min conversations, and J trains them only by living. The days-scale adapter is not wired into the object (F13). The minutes-to-hours scale reaches the face past the scan (F4). |

---

## 3. Copy routes, per channel (Q18), and Report 2

| Route | Typed | Seen by the ledger? | Bound |
|---|---|---|---|
| Echo e (the given gear) | F | yes | G_k, counted |
| His face → appraisal → b, z → Ĵ → w → y^T | F | toward part only, lags ≤ 300 s | none, uncounted (F4) |
| Readiness entropy, and β | F, through b and z | no (a gain, not a level slope; beyond 300 s) | none (L13; F4) |
| His words → q_pop, drafts → m_φ previews that contain content-carried echo | T | no | none; no cap like L_d (F6) |
| 1 − w_0 readiness mass | T | no | ≤ 1, whole-face (F6) |
| His tempo → per-partial updates → y^T | T | no | none (F10) |
| His face → ρ → onset → δ_t → y^T timing on every channel | F | toward part only | ±0.6 s, hand-set (F11) |
| His face → echo → floor and ledger → r → words → X → previews | F → T | only if the shadow diverges (F2) | none (F5) |
| His face → Δr → words → nightly adapter | cross-session | no | none, if the adapter is wired in (F13) |

**Report 2 (draft scoring by his predicted state).** Not reintroduced directly: drafts are scored only by r. It is reintroduced indirectly through Ĵ on a body his face writes (F3), which L18 forbids.

---

## 4. The measurement M

### 4.1 Can M1–M3 be run on the transferred data as described?

**Partly.**
- **Onsets.** The transcripts carry segment and word times (seamless-interaction.md: `words: [{word, start, end, score}]`), but:
  - (a) Seamless warns that about 10 % of interactions have time-stamp errors at segment boundaries;
  - (b) word starts from an aligner are commonly off by 0.1–0.3 s (general knowledge, not read here). At that error the window [−1.5, 0) includes the first articulation;
  - (c) segments are not turns. About 61 utterances in 4 min means many onsets follow the same person's own previous segment by a short pause.
- **Silent frames (M2).** D118 transferred movement streams and transcripts only, not the VAD files. Silence must come from word times with a guard band, or the VAD (about 1 KB per file) must be transferred. The VAD is a voice-timing number, so it is covered by D95.
- **The 8-way choice.** It can be run: about 30 utterances per speaker per conversation. But many are identical short tokens ("yeah", "mm-hmm"), with identical embeddings, so a candidate set can contain duplicates of the true one. Deduplicate, or score by class.
- **Fitting.** m_φ, q_pop and F must be fitted first, and the sentence encoder downloaded and locked (A17). All of it fits on the Mac.

### 4.2 Surface test or internal-state test?

Neither, strictly. M is a measurement of a human regularity, I(face before onset; own next words | X). It is the precondition L19 asks for before claiming the bottleneck. It does not score a generated face against human faces, so Q15's ban does not apply directly. But:
- It does not test the design. A pass establishes none of P1–P7. Any common-cause state that drives a face and words would also produce M2 > 0, so M cannot separate "one plan" from common cause.
- As scored, much of a pass can come from surface associations: articulation, yes/no gestures, utterance type and conversation phase (§4.3). Such a pass would say nothing about internal state.

### 4.3 Leaks, and how much signal to expect

1. **Double-counted context (the largest leak).**
   - The score is log p(face | e) + log q_pop(e | X). The correct quantity is log p(face | e, X) − log p(face | X).
   - The listener's face reacts to his words. A smile at a joke makes "haha that's funny" more likely under both p(face | e) and q_pop(e | X), for the same reason, so the gain over q_pop credits the face with context.
   - A weak q_pop, fitted on about 274 k utterances, makes this worse.
   - The control "context only" stands for existing methods whose words come from a strong LM (Claude reads the transcript), so the baseline must be a strong text model, not q_pop.

2. **Topic and phase.**
   - m_φ(e, τ) has no X, so greeting and farewell utterances, which share faces with conversation phase, are told apart by face states tied to phase (warming up, a laughing episode).
   - The other-onset surrogate taken from anywhere in the conversation removes phase information, so the true face beats it partly because of phase.
   - Same-conversation distractors are topically related but not matched to the local topic.

3. **Utterance type and length.** A backchannel inside his turn, a full turn-taking reply and a continuation of one's own turn have different pre-onset faces (listening versus speaking, inhale, mouth opening). This is type and timing information, not content.

4. **M1's window is mostly articulation.**
   - For within-turn segments, [−1.5, 0) is the speaker saying the previous segment. Articulation dominates the speaking face (JawDrop r 0.27, inner brow 0.17; mac-m3 facts, 0.98-h pilot).
   - The previous segment is topically continuous with the next, so m_φ learns "the face while saying content like e". Dropping the mouth does not remove the brow and head co-movement with speech.
   - At turn-initial onsets, the window is the listening face, which is M2.
   - So "M1 > M2" is expected from these leaks alone.

5. **Yes/no and head.** The predicted M2 gains on pitch and yaw are the measured nods (×1.97) and shakes (×4.15) "around" own yes/no words. These were measured around the words, so the effect before onset is smaller.
   - (S) Head cues alone, for 20 % yes-type and 4 % no-type utterances with pre-onset d′ = 0.3–0.7 (yes) and 0.6–1.4 (no), give 0.016–0.091 bits per utterance over a uniform prior (SD 0.22–0.49). q_pop already predicts some polarity from his question, so less remains over q_pop.
   - With about 874 test files (about 437 conversations, about 26 k utterances, a few thousand eligible M2 transitions), effects of 0.02 bits are detectable at person level. M2 will probably "pass" on polarity gestures alone.
   - That is a 1-bit preview on a few percent of utterances. It is not the 128-d content preview the design needs, and it is not affect.

6. **The runtime channel discards that signal.** r is low-passed at 1 Hz and sampled at 1 Hz (Nyquist 0.5 Hz).
   - Nod and shake cycles are commonly about 0.3–0.6 s (general knowledge, not read here). They are filtered out, and the 0.5–1 Hz band aliases.
   - The −267 ms question frown (Nota) is a sub-second event.
   - So M scored through m_φ at 10 Hz measures a channel the agent cannot use. M must also be scored through F on r exactly as the runtime builds it.

7. **M3 is degenerate.**
   - y_∥ is the linear prediction from the partner's face at lags 0–3 s. D129 shows weak coupling (6 face pairs with |ρ| ≥ 0.2, all in the smile group), so y_∥ has little variance, and gain(y_∥) ≈ 0 almost by construction.
   - y_∥ is a deterministic function of the partner's face, so its gain is the "speaker's face" control at reduced rank, not the listener's mimicry.
   - The listener's own mimicry, meaning how much they echoed (which varies with their state), lives in y_⊥.
   - (S) When echo gain depends on amusement, which also drives the reply: gain(y_∥) 0.000 bits, gain(y_⊥) 0.081 bits, and 0.060 of those bits come from the echo-intensity term. M3 "passes", but what commits is mimicry.

8. **The combination weight and frame dependence.** Summing a diagonal Gaussian log-likelihood over 15 autocorrelated 10-Hz frames overcounts evidence. The face/q_pop weight must be fitted on val, and the gain reported calibrated, or the gain can be inflated or negative.

9. **No effect-size threshold.** The failure rule is only "the interval includes the surrogate", so any gain detectably above the surrogate passes, 0.02 bits included. That is a few percent of R18′'s 1.6 bits. The design's own weak point 2 (sketch) says a few hundredths of a bit "would not justify a core". The threshold must be written down before the run.

### 4.4 What must change before M goes to the Mac

1. **Score the right quantity.** Use the gain log p(face | e, X) − log p(face | X): m_φ conditioned on X, or a face model residualised on an X → face predictor (L_d-style), against the strongest available text model. A local LLM's log-likelihood of the candidate given the transcript would serve, with q_pop reported as well.
2. **Score through the runtime channel as well:** F on r (10-s window, 1-Hz, quantised, after the agent's residualisation). Report the m_φ 10-Hz result separately, labelled as an upper reference.
3. **Onset hygiene.**
   - Turn-initial onsets only for M1, with at least 1.5 s of own silence before and a guard band excluding [−0.3, 0) s.
   - Check onset accuracy against JawDrop's rise, and drop interactions where they disagree.
   - Get silence from word times with margins, or transfer the VAD (D95).
4. **Matched distractors:**
   - the same utterance type (backchannel, turn-taking, continuation);
   - length within ±30 % in words;
   - the same opening-word class (yes/no/backchannel/laugh/other);
   - within ±60 s of the true onset;
   - topic-matched (embedding cosine to the true utterance, or q_pop score, in a band);
   - deduplicated.
5. **A yes/no and polarity control.** Report the gain with utterances whose first three words contain yes/no/backchannel tokens removed, and with the head channels dropped. The claim needs gain beyond polarity.
6. **Surrogates:** another onset near in time (±30 s, not in the candidate set) and one far in time; a within-class shuffle of candidate embeddings that keeps the face–onset alignment; the prompt hash as a covariate, plus a prompt-disjoint split as sensitivity (1,206 of 1,292 prompt hashes recur).
7. **Replace M3.**
   - (a) Test whether the listener's echo intensity (the interaction of partner face and listener face on the smile pairs) predicts their reply beyond y_⊥'s other components.
   - (b) Compare F on y against F on y_⊥. If residualising loses information about one's own words, mimicry commits.
   - (c) As sensitivity, residualise nonlinearly and at lags to 10 s.
8. **Pre-register an effect size** that justifies a core. For example: at least 0.1 bits per turn-initial utterance beyond polarity and the LLM baseline, at the person-level lower bound. Report per channel and per utterance class.
9. **Report m_φ's pooled correlation** with the partner's face through his words at fit time (F6).

Without items 1–5, 7 and 8, a positive M would most likely reflect articulation, polarity gestures, phase and double-counted context. A negative M would be uninformative about the channel the agent actually uses.

---

## 5. What would remain if everything above were fixed

The useful core idea is a typing, and it stands: drafts are selected only from a public reading of the agent's own non-echo face, with a decoder fitted on human self-data. It is honest as a statement of dependence, not of size. Its safety claim must go back to one of two forms:
- sketch-commitment's F-free private sector, which makes P2 exact but gives up Q22 for strong expressions (the operator's call);
- the build core's form, where every route from his face to the display is counted with a sup-gain bound and the words loop is declared and measured, not "inherited".

Either way, the first hand-off should be the corrected M of §4.4, with a pre-registered threshold. The design should be presented as an interface between Claude and the face, not as the emotional core.
