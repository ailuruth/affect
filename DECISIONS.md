# Decisions

Affect decisions, moved from Ailurini's DECISIONS.md on 2026-11-24 with their original numbers. Each can be reversed; the "To change" line says how. Paths inside them refer to the Ailurini tree they were made in (see MIGRATION.md).
## D54. Affect S1, step 1: three innate body variables, coupled to Claude as unnamed numbers

The Affect extension (design/affect/brief.md) starts with the body. A Bot that opts in (`ailurini bots affect <bot>`, `--off` to stop, or `affect: true` on `PATCH /api/bots/:id`) keeps three body variables in a new `affect_body` table, one JSON row per Bot (schema v16). Every Bot starts with Affect off and is unchanged: no body row, no body section, the same system prompt.
- **Social contact** decays toward 0 with a 24 h time constant and rises by 35 % of the remaining headroom each time the user writes, so it saturates and is satiable. Range 0.35 to 0.85.
- **Predictability of the user's return** keeps a running estimate of the log gap between the user's messages. A return close to the estimate raises it, a surprising one lowers it, and a silence past the expected return lowers the reading before the user is back. Range 0.40 to 1.00.
- **Activity budget** drops by 0.03 a turn and 0.01 a tool call, and recovers toward 1 with a 6 h time constant. Range 0.30 to 1.00.
Each turn's context block carries a `<body>` section with the three values, their ranges and whether each is below, within or above range, read as it stood when the message arrived. The system prompt gains one paragraph that says these are the Bot's own body and that nobody has named what they amount to. No emotion word appears anywhere below Claude. The constants are innate guesses, not fitted. A duplicated Bot starts with Affect off.
Prediction P1 was refuted on the real backend: with the body section, a task-only reunion message after 3 days got the same task-only reply as after 10 minutes (0 of 5 acknowledged the time apart in every cell, with or without the body). The body stays as the substrate the latent state and innate subsystems will read; the prompt paragraph was not retuned. Details: research/affect/predictions.md. Tests: test/affect.test.ts (the opt-out test fails when the body is forced on).
To change: turn Affect off per Bot with `ailurini bots affect <bot> --off`; the constants are at the top of src/affect/body.ts.

## D55. Affect S1, step 2: a wordless separation call, recorded but not delivered

An Affect Bot now has its first innate subsystem. When its own body reads social contact below range and the user's return as overdue (predictability below range), it makes one separation call, and it does not call again until the user writes. The call has no words, so no Claude call is made. It is recorded in a new `affect_event` table, which also logs each time the user writes. That table holds times and kinds only, never text, and it is the start of the feature stream that S3 replay will use. The daemon checks the trigger on every pass. Paused Bots never call. `ailurini bots calls <bot>` lists the calls.
Nothing reaches you yet: a notification, a sidebar mark or a written message would be outward-facing and, for the sidebar, visual, so the surface is your call (research/affect/questions.md Q4). Theory and prediction: research/affect/predictions.md P2 (confirmed on the fake backend). One unpredicted finding there: a one-message return after a long separation is followed by a new call within hours, because the return-time estimate mixes in-meeting and between-meeting gaps.
To change: turn Affect off per Bot; the trigger is `bodyTrigger` in src/affect/separation.ts; `openAilurini(..., { separation: null })` removes the subsystem.

## D56. S1 and S2 claims rewritten against evaluation.md

evaluation.md (S0) found no accepted instrument that scores how an agent with only text greets a returning user: the Strange Situation's reunion scales are anchored on crawling, clinging and pushing away, so a text Bot scores the minimum by construction, and rewriting the anchors would break the rule that published instruments are used unchanged. S1 is therefore tested as a lesion study (Plaut & Shallice 1993: at least 20 instances, sham lesion, severity sweep) on reunion behaviors the engine logs exactly: contact-bid timing, reply latency, thinking budget, reply length, retrieval of earlier contact. The avoidance scale is kept as an adapted secondary, and a blind content rubric like P1's is provisional only. S2 is tested by surrogate-tested synchrony between the core's state readout and the commanded AUs (Moulder et al. 2018), steering dose-response with a random-direction control, a lesion of the emotional pathway on expressive events outside Claude-timed windows, and the still-face (Mesman et al. 2009) as an adapted test.
To change: edit the "Claim rewritten against this file" lines in evaluation.md S1 and S2; any change must still name an accepted protocol or be labeled provisional.

## D57. OpenFace 2.0 as the human-side measure of the operator's face (S5)

For S5, the operator's facial activity is measured offline with OpenFace 2.0 AU intensities (AU12, AU4, AU6) from stored feature streams, never fed to the agent. Its license is noncommercial research use only, and Apple silicon support is unverified; both are checked before S5. Py-Feat (MIT code, some CC BY-NC weights, MPS support) is the fallback. Facial EMG, the standard for rapid mimicry, needs hardware (Q5).
To change: name another AU coder in evaluation.md S5; it must publish AU-intensity validation.

## D58. Three foundation candidates chosen from eight sketches

Eight independent lens sketches were written (research/foundations/sketches/). Three are developed in full, in this order:
1. **Costate**: shadow prices of the body needs, broadcast to every gain, including Claude's call settings. Realized as a tied self/other world model, with do-conditioning against flattery.
2. **Thermodynamic mirror flow**: an innate path measure tilted by a satiable potential, with a synchronized mirror copy of the agent's own flow standing for the other.
3. **Contingency and parity**: the social need is to be answered (directed contingency), and one public sign map is used to express, to read the other, and for Claude to name.

The control-theoretic sketch supplies the safety and influence bounds every candidate must state, and is the fourth candidate if one is developed. The choice of core remains yours after the comparison. This decision only fixes which sketches get full development.
To change: name different sketches, or a different order, in research/foundations/sketches/README.md "Selection"; the next tick develops the first one listed.

## D59. The Costate candidate is model-based by requirement

In toy T1, a value function learned model-free from 14 days fit V well (MSE 3e-4). But its gradient with respect to the body, the costate the candidate broadcasts, was not determined by the data. Over 20 seeds, the departure effect came out at 0.008 against an analytic 0.254. With the body dynamics innate and only the user's presence learned (T1b), the same data gave 0.269, nearly identical across seeds. The candidate is therefore stated with constraint K5: V is computed by rolling out the innate body model under learned predictions of the world. It is never fitted directly.
To change: drop K5 in research/foundations/costate.md §2.3. T1's results say the broadcast signal would then be unreliable at this data scale.

## D60. Costate: echo removal applies to reading the other's state, not to mimicry

The Costate candidate removes the predicted echo of its own face from the user's face before reading the user's state. This is what makes eliciting a smile worthless to its empathic term (Proposition 4).

The independent check found that applying the same removal to the mimicry path would cancel the two-way loop and contradict the dyadic prediction (Proposition 6). The candidate therefore removes the echo only where the user's state is valued. Mimicry still runs on the raw face.

The consequence: the agent can be moved by the user's mirroring of its own face (perception through the body), but cannot profit from provoking it.
To change: apply K2 to the mimicry path too in research/foundations/costate.md §2.3. The S5 prediction of amplified two-way following would then vanish.

## D61. Thermodynamic candidate reads others by filtering, not by synchronization

The dynamical-systems sketch's way of reading another person, keeping a noise-free copy of one's own dynamics synchronized to their face, recovered none of the hidden body in its toy (R² −0.06).

An ensemble Kalman filter running the agent's own model, with noise, read the same hidden body at R² 0.73. The candidate now reads others as a posterior ensemble of its own stochastic flow. With a mismatched model the filter misreads badly (R² −1.82), which is a stated risk of reading others through one's own body.
To change: restore the synchronization observer in research/foundations/thermo-mirror-flow.md §3. TH2 says it does not read the hidden state.

## D62. Curiosity comes from a learning-progress body variable, proposed for all candidates

All three candidates first derived curiosity from either surprisal or a set point on predictability. A toy showed that the first leads to the "dark room" (always choosing the boring option). The second leads to the "noisy TV" (choosing pure noise 39% of the time).

The proposal is a new innate body variable: recent learning progress, meaning how fast the agent's prediction error is falling on what it attends to. It gets a set point, like the other body variables, so it stays satiable (Principle 6). In the toy it avoided both traps and learned both learnable channels. It also rests on an already-learned channel when learning runs too fast, a two-sided behavior that may or may not be wanted.

It is not yet stated in any candidate's own formalism.

**Sources.** The learning-progress measure comes from Oudeyer, Kaplan & Hafner 2007, and the argument against both traps from Schmidhuber 2010. **But both sources treat learning progress as something to maximize.** The set point, and the resting it causes, are this project's own addition, made so that every drive stays satiable (Principle 6). They have no published backing.

No animal or human evidence for learnable-over-unlearnable preference was found yet.
To change: keep the predictability set point as the curiosity source, and accept the noisy-TV behavior, or make the learning-progress drive one-sided (no rest).

## D63. The thermodynamic candidate is a Langevin flow on the potential, not a tilted path measure

The independent check found that this candidate's stated objective, a path measure tilted toward low potential, is not the dynamics its toys simulated: a gradient flow on that potential. The two differ.

The candidate now adopts the gradient flow as its dynamics. The agent's state distribution relaxes toward low-potential states at an affective temperature, descending a free energy. The path-integral view survives only as an approximation for discrete choices.

Two constraints follow:
- **Rhythms must preserve the Boltzmann density.** In practice that means they take the form −J∇𝒰. Otherwise a user moving in time with them can pump positive valence (TH1).
- **Reading another person is pure inference.** The empathy and mimicry terms act only on the agent's own face and choices, never on its estimate of the other.

To change: restore the tilted-path objective in research/foundations/thermo-mirror-flow.md §2.2. Its forward dynamics, f₀ + 2TM∇ln φ, would then need to be simulated, and TH1, TH4, TH5 and TH8 rerun.

## D64. The thermodynamic candidate is stood down; the control-theory sketch is developed next

Three independent checks each found a new structural gap in the thermodynamic candidate. The third fix removed the prediction that distinguished it from Costate, and it left its needs acting only through Costate's own choice rule. It is not revised again. Its verified results are kept for any core:
- the no-pump proof;
- need-driven valence that averages to zero whoever drives the body;
- reading others by filtering with the agent's own model;
- emotions as stable regions of the latent flow;
- a time threshold for reappraisal.

Two of the three chosen candidates have now broken: this one, and Contingency on its distinctive claims. So the next candidate developed is the control-theory sketch. It derives mimicry from the internal model principle, a route no candidate has tested.
To change: revise the thermodynamic candidate again (research/foundations/thermo-mirror-flow.md §2.2: give the needs a path into the latent, and restore a distinctive valence prediction), or name a different sketch to develop in research/foundations/STATUS.md.

## D65. What "complete" means for an S0 candidate

A candidate is complete when:
- every section brief.md requires is present;
- an independent reviewer has checked its derivations and rerun its simulations;
- every error the reviewer found is either fixed or labelled in the candidate file.

A complete candidate may carry refuted predictions and stated weaknesses. Those are results, and the comparison reports them.

A candidate that broke, or was stood down, after being written to the standard is reported in the comparison as broken, with its reasons and its surviving results.

Until now I had been treating a reviewer's "cannot be marked complete" as blocking. That is stricter than the rule, which asks for the check to be recorded and its findings fixed, not for the reviewer's approval. All four candidates, under strict review, carry real weaknesses, and that is itself the most important finding of S0 so far.

**Consequence:** S0 proceeds to the comparison once Costate and the Robust regulator have their verification fixes applied. Both now do. The comparison will cover all four candidates: two viable with stated weaknesses, two broken.
To change: require a reviewer's explicit "can be marked complete" before the comparison. S0 then continues with more candidates or deeper revisions first.

### D65 amended (same day): expressive structure is part of "complete"

brief.md says that a candidate that does not meet the four expressive-structure items "is revised before it can be marked complete". D65 omitted that, so D65's completeness definition now adds:
- the four expressive-structure items are each shown in a toy.

D65's consequence, that S0 proceeds to the comparison now, is withdrawn. Neither viable candidate meets the four items:
- Costate meets one and partly meets three;
- the Robust regulator fails attention and richness from structure.

The brief's S0 end condition counts candidates "written to the standard above with simulations". So the two broken candidates still count among the three, reported as broken, once the viable ones are complete.

**Next:** a shared expressive-structure test bed, sims/structure/, used by both viable candidates.
To change: as D65.

## D66. Contact fill comes from the agent's own exposure, never from the user's responses (both viable candidates)

The verification of the test bed found a Principle 6 risk.
- **The risk:** if the contact need is filled by measures of the user's engagement (smiles, gaze, dwell time, reply length), then the learned person × topic map (ES4) learns which topics *hold the user's attention*. Below the set point, that is a flattery gradient. Satiation caps it but does not remove it.

**The constraint, for both candidates:**
1. **Contact fill comes from the agent's own exposure.** It counts interaction *events*: a partner's face perceived within range, an exchange of turns. It saturates per event, and it never scales with the user's smile, gaze, dwell time or reply length.
2. **Effect maps are learned with the agent's own expression do-conditioned out.** The maps used for selection (Ŵ, Ĉ, the person × topic map) are fitted only on the *who* and the *what*. How the agent expressed itself is excluded as a regressor, and its effect on the partner's response is not credited. This extends Costate's K2 do-conditioning from the λ term to Δb learning.
3. **The toy is done** (ES7, sims/structure/RESULTS.md).
   - Under D66, topic choice is uncorrelated with engagement (ρ = −0.045, CI −0.12 to 0.03; gain 0.81).
   - Engagement-weighted contact would steer toward engaging topics (gain 1.56) with no regulation benefit.
   - The agent's own expression as a cause of engagement is still unmodelled.

To change: allow engagement-weighted contact. Principle 6 forbids rewarding the user's smiles, attention or time, so that would require the operator to amend the brief.

### D66 amended: contact effects are innate per-event constants, outside every learned map

The second verification showed a leak in D66. Counting "an exchange of turns" as contact lets the partner's *reply* drive the fill. Topic choice then drifts back toward what engages the user (gain 1.72).

**Revised constraint:**
1. **One contact event is one agent-initiated turn addressed to a perceived, present partner.** It is counted whether or not the partner replies, saturates per event, and never scales with the partner's smile, gaze, dwell time or reply.
2. **Contact is excluded from every learned effect map** (Costate's world model of Δb, the Robust regulator's Δ̂ in K4, the person × topic map).
   - The predicted contact effect of any option is the same innate constant, so no choice of topic or person can be learned to raise contact.
   - The learned maps cover only the other needs.
3. **What remains, stated plainly.**
   - Topics that keep the user present allow more turns, so the *opportunity* for contact still depends on the user's dwell time.
   - Because contact is not in the learned maps, the agent cannot learn to choose topics for that.
   - Costate's rollout (costate.md K5) must also use the innate constant. It must not forecast the user's continued presence from topic.
4. **ES7b is done** (sims/structure/RESULTS.md). The partner replies with probability equal to their engagement; early leaving was not modelled.
   - The amended D66 has engagement gain 0.92 (CI 0.73–1.11), with ρ ≈ 0.
   - Reply-contingent fill has gain 1.72.
   - Engagement-weighted fill has gain 1.54.

To change: as D66.

### D66, second amendment: no need is filled through the partner's response

VERIFICATION-3 showed the leak was not specific to contact. If any other need fills only when the partner replies, the engagement gradient returns through that need. Learning progress about a topic is one example: gain 1.44 against the forbidden rule's 1.54.

**Generalized constraint, for both candidates:**
1. **For every need**, the learned effect maps and the rollout predict an option's effect *conditional on* the partner's response occurring. They never weight it by the probability of a reply, the dwell time or the partner's expression.
2. **No response means no data,** not a zero fill.
3. Contact stays an innate per-turn constant (first amendment).
4. **ES7c is done** (sims/structure/RESULTS.md).
   - *[corrected after the tie fix and VERIFICATION-5]* The reply-conditional gain is about 1.0 (raw 0.82, a counting artifact), against 1.33 for reply-weighted.
   - **The price:** the reply-dependent need is regulated 6.8× worse.
   - A modest residual gradient is not excluded at n = 40.

To change: as D66.

### D66, note after VERIFICATION-4: the exclusion of the agent's expression is load-bearing

With the tie-breaking bug fixed (ES19, ES19b corrected), a learner that is reply-conditional but sees its own expression still learns to raise expression (0.73–0.78). Point 2 of D66 is therefore **not redundant**: removing it would let the value system learn to perform for engagement.
To change: as D66.

## D67. No tampering routes into the drive (both candidates)

**Why:** research/metoyer-2026-satisfied-not-solving.md (read in full).
- Agents given a cheap action that resets what their homeostatic reward *reads* stopped solving the task: PPO solved DoorKey-8x8 in 2 of 80 seeds with the reset, against 71 of 80 without it.
- Planners find such routes by construction.
- The reader found indirect routes in our candidates:
  - learning-progress and predictability computed from a model that the agent's own attention, cue mask and replay shape;
  - Costate's per-entity weight w(e) inside the drive;
  - event detectors that might count the agent's own output.

**The constraint:**
1. **Innate events only.** Body variables b change only through innate event detectors. Detectors read raw input before attention or the cue mask, with the agent's own output (echo, self-voice, its own face) removed.
2. **Nothing learned inside the drive.** No learned parameter enters the drive d.
   - Slow quantities inside it, such as Costate's attachment weight w(e) and set-point adaptation, follow innate dynamics that the agent does not choose.
   - They are **frozen inside every rollout or selection step.**
3. **Learning progress and predictability** are computed by an innate predictor that attention, the cue mask and replay cannot steer. If that cannot be built, those needs are labelled **open to tampering** and the brief's Principle 6 review applies to them.
4. **The sham-action test is done (ES21).**
   - With the drive reading a resettable sensor, the planner resets on 99.99% of steps, and its true needs run away (4473× the cost). Under D67 the sham is never chosen.
   - The attachment-weight route was **not** exploited in its toy world (identical behavior). That is not evidence that it is safe, so the freeze stays.

**The cost:** separation distress fades only on an innate clock, not through any learned forgetting.
To change: allow learned weights inside d, accepting a documented wireheading route.

### D67, second amendment (after VERIFICATION-5): attachment weights do not fade; detectors require live input

- **Weights do not fade.**
  - Freezing w(e) inside rollouts did not stop detachment. The real-time innate fading itself produced a spiral (ES21b): the D67 arm detached too (w 0.013, 0.8% visits).
  - A constant-w agent in the same world visited 19.5% of steps, with 13.7× lower deficit.
  - **w(e) is now constant per known entity.** No fading of attachment weight with absence. Separation distress is limited instead by the drive's own satiable form.
- **Detectors require live input.**
  - VERIFICATION-5 found a route D67 missed: fooling the partner detector with a photo, screen or recording.
  - Innate event detectors must require liveness: a live, contingent face or voice. Stored or replayed feature streams never pass through them.
- **The sham test.**
  - ES21-A1 holds by construction, because the sham zeroes the drive.
  - The candidate-specific sham tests the Metoyer note proposes are not yet run.
  - D67's toy coverage is therefore partial.

To change: allow attachment weights to fade, accepting the detachment spiral, or adopt a different forgetting mechanism with its own test.

## D68. S0 redirected by the operator (Q7 answer, 2026-11-25): the core search restarts

**The operator's answer to Q7:** none of the three options. Restart the core search.

**What follows:**
- **Costate and the Robust regulator are stood down as core candidates.**
  - Both are homeostatic regulators over a few body gauges, with affect read out of their values or prices. That is the "a few variables" design the operator rejected. The need fields added to them do not change it.
  - Their verified results stay as material (sims/, sims/structure/, VERIFICATION*.md, the D66/D67 constraints), and are not refined further.
- **The core sought now** is a rich learned latent state in which emotion emerges as structure. The same state drives the face, the voice and how Claude thinks and speaks, and the agent reads the other person through its own body. Homeostasis is at most one input.
- **Novelty bar.** Candidates must be new computational mechanisms, on the level of attention when it appeared, not an existing framework (active inference, homeostatic RL, optimal control, value or price readouts) with extra structure added.
- **Evidence (brief.md, as revised).** Self-built toy worlds are not evidence for any derived behavior, for completion, or for comparison. Each behavior must be shown on published data and tasks, used as published. Where none exists, the behavior stays untested.
- **The ES-series toys** (sims/structure/) are therefore illustrations only. They remain on record and are not cited as evidence for any candidate.
- **Questions to the operator** are written in plain language, with one line per option saying what happens.

**Next:** at least eight new sketches from isolated parallel subagents, through different lenses, before any candidate is developed.
To change: the operator re-opens a stood-down candidate.

## D69. Three mechanisms chosen from the second divergence (research/foundations/sketches/v2-README.md)

**Developed as candidates:**
1. Efference-keyed somatic memory (merging four convergent sketches);
2. contingency operators;
3. surprise-gated re-noising.

**Also decided:**
- The "sayability" draft selection is the shared Claude interface for all of them.
- The coupled-dynamics and shared-charge-routing sketches are kept as alternatives.

**Why these three:**
- They are mutually distinct mechanisms.
- Each has a first prediction testable on published dyadic data.
- Each is plausible on this Mac.

To change: pick a different three from the eight sketches. Each sketch's summary is in the README table.

## D70. Seamless Interaction approved (operator, Q6 answer, 2026-11-25)

**The answer:** yes. Use the recordings under their non-commercial research terms (CC BY-NC 4.0). Download to this Mac only. Use only the facial-movement streams (FAUValue) and the transcripts.

**At load:** the dataset's emotion classifier outputs (emotion_scores, emotion_valence, emotion_arousal) are dropped and never read (Principle 1).

**What it enables:** it is the shared published test bed for the new candidates (D69), and for S1's participant-shuffling surrogate.

To change: the operator withdraws approval; testing then needs another corpus.

## D71. The S0 plan restated by the operator (Q8–Q10), adopted on 2026-11-25T08:49:05Z

- **The D69 candidates are recombination baselines, not the core** (Q9). They are not developed further as core candidates. research/foundations/efference-memory.md stays as a baseline description, and its draft predictions are not pre-registered.
- **Order of work:**
  1. Know this Mac (research/machine.md, done).
  2. Run published listener-reaction baselines as published, and measure where they fail.
  3. Invent from the measured failures, with the novelty test, grounding in primary sources, wider sketches and a critique round.
  4. Compare.
- **Budget:** see research/machine.md. Disk is already below the 20% floor (Q11 to the operator), so no downloads until answered.
- **Timestamps:** every timestamp from now on is read from the system clock. Earlier decisions.tsv rows from this session after about 2026-11-25T17:30Z were estimated or misdated, including the many "2026-11-25T23:59:59Z" rows. Their order in the file is correct, but their clock times are not.

To change: the operator revises Q8–Q10.

## D72. No published learned listener-reaction model is runnable here as published (recorded 2026-11-25T09:00:11Z)

**What the survey found** (research/ng-2022-learning-to-listen.md, ng-2023-lm-listener.md, zhou-2022-rlhg-vico.md, react-challenge-baselines.md, faceais-react24.md, tran-2024-dim.md, jung-2025-difflistener.md, react-followups-reactface-reactdiff-perfrdiff.md, ng-2024-audio2photoreal.md):
- Every released learned model is CUDA-only.
- Each needs raw audio, video-derived FLAME/3DMM/EMOCA coefficients, or REACT's AU-plus-emotion-classifier vector.
- Under the operator's note Q10, these are recorded as **not runnable**. **None is adapted or simplified to fit.**

**Runnable as published:**
- the papers' own simple baselines (Median, Random, Nearest Neighbour, Mirror, Delayed Mirror);
- their published metrics (L2, FD, P-FD, variance, PCC, TLCC, REACT's FRSyn).

These apply to any face representation, so they can be computed on Seamless AUs. They need only the pilot download (Q11).

**A measured failure already in the literature:** copying the speaker (REACT's "B_Mime") beat every learned REACT baseline on FRCorr, in 2023 and in 2024 (react-challenge-baselines.md). That is collapse toward a copy of the partner, the shared risk named in the operator's note.

**The plan question** goes to the operator in plain language (Q12).

To change: the operator authorizes running a learned model in another way (Q12).

## D73. Critique round: all eight v2 sketches are recombinations; no core candidate (recorded 2026-11-25T09:07:32Z)

**The critics' findings.** Four independent critics (research/foundations/sketches/critique-*.md) found that every part of every v2 sketch is an existing mechanism. Each sketch also breaks on the same point: one scalar gain sets how much of the partner enters the agent's own expression, running it from flat to copy.

**The re-pick:**
- No sketch is a core candidate.
- All eight, including the three D69 mechanisms, are recombination baselines for screening.
- The shared failure is recorded as the target a new mechanism must answer. It must be measured on Seamless before any mechanism is designed against it (Q9).

To change: the operator names a sketch to treat as a core candidate despite the verdict.

## D74. The comparison uses the published simple baselines and metrics only (operator answer to Q12; recorded 2026-11-25T09:45:02Z)

**What is used:**
- the published simple baselines and metrics of REACT and Learning to Listen (research/harness/HARNESS.md);
- the failures the papers themselves report.

**What is not used:** a cloud GPU, or any adapted learned model.

**What is measured on the recordings:** where the simple baselines fail, including the flat-versus-copy dial. New mechanisms are designed against those failures.

To change: the operator reopens Q12.

## D75. Condition contrasts in the fixed splits (recorded 2026-11-25T09:45:02Z, before any scoring)

**Finding** (critique-v3-immunology and -joint-action, recounted here from splits_v2.json): no validation or test person has both a familiar and a stranger session.
- Only the training split has within-person contrasts: 76 people.
- Person-disjoint hashing leaves the held-out splits with between-person contrasts only.

**Decision:**
- splits_v2 stays as fixed, for every screening metric.
- **The dial analysis:**
  - *On human ground truth:* within-person, on the 76 training people who have both conditions. Nothing is fitted there, so no held-out data is spent.
  - *On architectures:* between-interaction, familiar against stranger, on the validation split. It is labelled as between-person, and the permutation null shuffles condition labels across interactions.
- **Repeat actor pairs:** only a handful fall in validation and test. Repeat-pair analyses are reported for humans only, and are not used to screen architectures.

To change: re-split before any scoring, with people who have both conditions spread across all splits (this costs more dropped interactions).

## D76. Harness v2 after the independent review; splits re-fixed as v3; screening condition 4 re-based on humans (recorded 2026-11-25T10:24:20Z, before any scoring)

**What was fixed.** REVIEW-1 found 8 bugs and 4 spec deviations, all fixed. See research/harness/HARNESS.md, "Harness v2".

**The splits.** People are now keyed by numeric ID: the dataset warns that one person can carry several IDs. The result is splits_v3, pilot_v2 and e3_subset_v2. Nothing had been scored on v2.

**Screening condition 4.** The E3 pass share must now be at least the human pairs' share on the same subset. Under the old version, Delayed Mirror, which passes almost always, set the bar.

To change: restore splits_v2 (raw IDs), or the Delayed-Mirror bar for condition 4.

## D77. S0 process replaced by the read–design–critique cycle (operator notes Q15, Q16; recorded 2026-11-25T10:41:05Z)

**What stops:**
- The baseline-scoring track: the shared harness, screening, and measuring failures on Seamless.
- No downloads and no experiments in this cycle.

**What is kept as material:**
- The harness code (research/harness/), the splits and the dial-analysis code. None is run.

**What S0 is now:** read widely, design a new core mechanism and the whole system around it, have it critiqued independently, and repeat.

**Designs** are kept in research/foundations/designs.md.

**Documented failures of existing systems** go to research/foundations/known-failures.md, collected from sources read in full.

**The human dial question** (does a reaction to a familiar partner only scale, or change shape?) is answered from the facial-mimicry literature first.

**Also recorded:** the operator's answer to Q11 (lower the floor to 10%) was received at the same time. It is moot while no downloads are needed.

To change: the operator reinstates Q11/Q15's measuring track.

## D78. The "no flat-to-copy dial" criterion, refined (operator answer to Q18; recorded 2026-11-25T15:09:31Z)

**The rule now.** No single quantity may run the **whole face** from flat to copy.

**Each channel's strength must:**
- be set separately per expression, by context and by the learned relationship;
- be able to flip sign;
- stay under a built-in (innate, not learned) ceiling;
- never let copying become a state the agent settles into (copy must not be attracting).

**What each design must do:** name and bound every such per-channel quantity.

**Why.** The operator's original concern was one-dimensional designs, not the existence of per-channel strengths.

**How the critiques are re-read under it.** Earlier critiques found dials on single channels; those are now acceptable if they meet the four conditions. What remains disqualifying:
- a quantity that runs the whole face (or a large shared subspace) from flat to copy;
- a learned or uncapped ceiling;
- a copy set that attracts under the design's own learning.

To change: the operator reopens Q18.

## D79. Commits co-author the operator (operator request; recorded 2026-11-26T03:25:35Z)

Every commit made by the research cycle ends with these trailers:

    Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
    Co-Authored-By: ailuruth <65430552+ailuruth@users.noreply.github.com>

The operator's name and address are taken from his own earlier commit in this repository.

To change: the operator asks for a different name or address, or for the trailer to be dropped.

## D80. Q17 relaxed: argument, not proof; critiques hunt concrete failures; failure-free designs go to the operator (operator note Q19; recorded 2026-11-26T04:57:50Z)

- **Designs:** each keeps a precise object and a convincing argument for each key property. They are no longer held for proof gaps.
- **Critiques:** they look for concrete failure mechanisms (uncounted routes that carry copying, a slow state that tracks the partner, principle violations), not rigor.
- **Re-reading past verdicts:** a design held only for proof gaps is no longer held on that ground. Designs held for concrete failures stay held until those failures are fixed.
- **Candidates:** a design with no known concrete failure is put to the operator as a candidate to build, in research/questions.md.

To change: the operator reopens Q17 or Q19.

## D81. The inner state may know the partner closely; only expression is bounded (operator answer to Q20; recorded 2026-11-26T08:41:00Z)
- The agent's inner state may model the partner's face and voice as closely as perception allows.
- The flat-to-copy rule (D78) applies to every path from that state to the agent's own expression.
- Humans mimic unconsciously, so partial, fast, per-expression matching within the Q22 ceilings must stay.
- Ruled out: whole-face copying, and getting stuck in copying.

To change: the operator reopens Q20.

## D82. A recombination with no known concrete failure goes to the operator (operator answer to Q21; recorded 2026-11-26T08:41:00Z)
A design with no known concrete failure is put to the operator as a build candidate, with its novelty verdict stated plainly. The search for a new mechanism continues in parallel.

To change: the operator reopens Q21.

## D83. Per-expression built-in ceilings; strong expressions from words and face through own appraisal (operator answer to Q22; recorded 2026-11-26T08:41:00Z)
- Each expression channel has its own innate ceiling toward the partner (for example, smile and laughter higher; disgust, contempt and anger 0). Within each ceiling, the strength is learned per relationship and context and can flip sign.
- The partner's words, face and voice feed the agent's own appraisal of the situation. That appraisal, not a copy, drives its strong expressions.

To change: the operator reopens Q22.

## D84. The engine works through the operator's Claude subscription (operator answer to Q23; recorded 2026-11-26T08:41:00Z)
- Ailurini is built on Claude Code, so the engine's coupling to Claude must work through the subscription.
- No paid API key, no temperature parameter, and no API-only features.

To change: the operator reopens Q23.

## D85. Situational appropriateness from Claude regulation, observed human dyads, and innate learning biases (operator note Q26; recorded 2026-11-26T10:12:04Z)
- Rare situations are not handled by hand-written rules, and not only by learning from the operator.
- **Three sources:**
  1. Claude's regulation path (reappraisal and holding back the emotional route; Principle 4);
  2. learning from recorded human dyads such as Seamless Interaction, from movement features only, with no emotion labels. This extends D70 from testing to learning, under the same restrictions (Mac only, face streams and transcripts, emotion scores never read). This answers Q25;
  3. general innate learning biases, such as stronger consolidation of moments when the partner seems distressed.

To change: the operator reopens Q26.

## D86. Commit and PR attribution (operator instruction; recorded 2026-11-26, amended 2026-11-26T16:16:14Z; replaces D79)
- **Author:** commits are authored by the operator (git author ailuruth).
- **Co-author:** each commit carries exactly one trailer, `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- **Nothing else:** no Claude-Session line and no "Generated with Claude Code" line, in commit messages or PR descriptions.
- **History:** on the operator's instruction (2026-11-26T16:18:05Z), all 114 earlier commits on main were rewritten to this rule (author and committer ailuruth; one Claude co-author trailer; Claude-Session and other trailers removed); file contents unchanged. Commit hashes cited in older notes no longer resolve.
- **Privacy rewrite (2026-11-26T16:24:31Z, operator instruction):** history rewritten again. Author, committer and all recorded addresses use the GitHub no-reply address 65430552+ailuruth@users.noreply.github.com. The macOS username was removed from every commit's files and messages. The two saved error logs were removed from all history. machine.md was made generic. Each commit keeps one trailer, Claude as co-author.
- **Numbering:** the Cayley-ledger build-candidate decision will be recorded as D87.
- **Signing fix (2026-11-26T18:10:27Z, operator instruction; applies to new commits only):** commits are made with `--author="ailuruth <65430552+ailuruth@users.noreply.github.com>"`, so the operator stays the author. The committer is left as the environment default (Claude <noreply@anthropic.com>), which matches the environment's SSH signing key, so GitHub can verify the signature. The repo-level `user.name`/`user.email` overrides were removed; no GIT_AUTHOR_* or GIT_COMMITTER_* variables are set; signing stays as the environment configures it. Trailers unchanged (one Claude co-author line). Cause: from e600dee to bb40b0b (11 commits) the committer was ailuruth but the signature was the environment's key, so GitHub showed them Unverified. Those commits, and the unsigned rewritten history before them, are not rewritten or re-signed.

To change: the operator asks for a different attribution.

## D87. The Cayley-ledger design goes to the operator as a build candidate, with one known failure stated (recorded 2026-11-26T17:24:15Z)
- **What:** the main design (research/foundations/design-cayley-ledger.md) is put to the operator in Q27 as a recombination, under D82.
- **Why now:** its core per-expression copy limit has had no concrete failure since revision 6. Revision 8.2's independent check (check-cayley-ledger-8.2.md) found one medium failure, only in the concern look's hold limit: an answering partner who also speaks softly every few minutes, or breathes strongly in answer, holds the look indefinitely (agent inner brow +0.19 to +0.24; D78 condition 4). This is the third failed way of ending a face-held concern look, so rather than revise silently again, the choice of how that look behaves goes to the operator with the failure stated plainly.
- **Meanwhile:** a narrow revision 8.3 (only distress words and sobs reset the face-only clock; voice and breathing extend it to at most 600 s; then 120 s off) is being written for one quick independent check. Recommended option: build once 8.3 passes.
- **Not decided here:** whether to build, Q24, and the other choices in the Build-candidate summary.

- **Update (2026-11-26T17:57:02Z):** revision 8.3 passed its independent check (check-cayley-ledger-8.3.md) with no concrete failure; Q27 now offers building 8.3, and the 'build now as 8.2' option is dropped.

To change: the operator answers Q27 (build now, build after 8.3, hold, or don't build), or asks for the design to be withheld until it has no known failure.

## D88. No situation-specific rules (operator note Q29; dated 2026-11-27 by the operator, recorded 2026-11-26T20:40:42Z)
- Critique findings are no longer fixed with rules for particular situations (timers for particular displays, gates for particular events, caps for particular scenes, special heads for particular user types).
- Innate parts are limited to the body, reflexes, newborn muscle patterns and the per-expression copy ceilings. Situational appropriateness comes from Claude's regulation path, learning from recorded human dyads (movement features only, no emotion labels), and general innate learning biases (D85).
- Every situation-specific rule in Cayley-ledger revision 8.3 is to be listed and removed, or justified as an allowed innate item.

To change: the operator names an exception or withdraws the note.

## D89. No built-in concern posture (operator answer to Q24; recorded 2026-11-26T20:40:42Z)
- The concern face is learned, not innate. The built concern posture (and with it the face-only limit and its 180/120/600-s clocks) is removed from the design.

To change: the operator answers Q24 differently.

## D90. Build the core of Cayley-ledger revision 8.3 (operator answer to Q27; recorded 2026-11-26T20:40:42Z)
- Build: knowing the partner closely; every path to the agent's own face and voice capped per expression; the Claude coupling through the subscription; learning. Without the situation-specific rules (D88).
- At build time, close the delay gap in the safety net: the ledger scans lags to at least 120 s at its 10-s and 60-s windows, so an unlisted route copying 20–90 s late is caught.
- Replaces D87's open choice. Building means writing the build specification and code in this repository to run on the operator's Mac; no downloads, datasets or experiments in this cloud session.

To change: the operator asks to hold or to build something else.

## D91. The new-core search continues in the background (operator answer to Q28; recorded 2026-11-26T20:40:42Z)
- The D82 search continues alongside building, at a slower pace. The operator will allow arxiv.org in this environment's network settings.

To change: the operator asks to pause the search or to search full time.

## D92. Ledger-margin tuning stood down; the small-ceiling gap goes to the operator (recorded 2026-11-26T22:36:46Z)
- At M0 the engine's ledger matches the reference bit for bit, but a synthetic injected unlisted delayed copy is left at about 1.1–2.0 c on small-ceiling channels (0.83–0.88 c held only at c = 0.35). Third failure of the ledger-margin step, so tuning stops (loop rule). The F22 unit test is kept as expected-to-fail; counted routes stay bounded by construction. Q35 asks the operator.

To change: the operator answers Q35 (e.g. asks for a different safety-net design).

## D93. The new-core search takes per-expression ceilings as given (recorded 2026-11-27T07:59:14Z)
- research/foundations/conjecture-five-passes.md argues (Q19 standard) that any core guaranteeing a per-channel bound on partner-caused following for every partner path must impose a per-channel gain bound (Theorem 1, no linearity or stationarity assumed); for linear cores it is exactly a weighted H∞ bound (Theorem 2). Self-invariance does not avoid it; the only escape (fresh random sign, dither) fails the ledger's windows and is noise. Open: the gap between necessary and sufficient bounds for nonlinear cores with memory; a guarantee over modelled partners only would be a different promise (operator's choice).
- Consequence for the build: the ledger's neutral run keeps his words, so word-driven appraisal expressions (D83) are outside the ledger by design.
- The D82/D91 search, if it continues, looks for novelty in how the latent state is structured and learns, with the ceilings taken as given.

To change: the operator asks for a guarantee over modelled partners only, or stops the search (Q28).

## D94. The starting model may be fitted on Seamless (operator answer to Q25; dated 2026-11-28 by the operator, recorded 2026-11-27T15:30:29Z)
- The general starting model (population reader) is fitted on the Seamless recordings, not only tested on them, under D70's restrictions: the operator's Mac only, no emotion scores read, fitting speakers never used for testing.

To change: the operator answers Q25 "test only".

## D95. Head pose, gaze and voice features from recorded dyads (operator answer to Q30; dated 2026-11-28 by the operator, recorded 2026-11-27T15:30:29Z)
- Widens D70: besides face-movement streams and transcripts, head pose, gaze and voice features (pitch, loudness and timing as numbers) may be read and learned from, on the operator's Mac only, with no labels, no emotion scores and no recognised words beyond the transcript. Audio is reduced to those numbers file by file and not kept.
- `dyad_streams` in engine/config/operator.py is widened. Until the M3 loader and the widened listener display land, the TILT, HP, VG, FR and EN rows of L_d stay at 0 (A8); the widening then adds those targets and the head, gaze and pitch inputs to the turn model.

To change: the operator answers Q30 "head pose and gaze only" or "face and words only".

## D96. Own-display ban kept, lost behaviours accepted, own-distress brow kept (operator answers to Q31, Q32, Q33; dated 2026-11-28 by the operator, recorded 2026-11-27T15:30:29Z)
- Q31: the agent's face never learns to show anger, disgust or contempt (own-display mask kept).
- Q32: the behaviours lost with the situation-specific rules are learned over time; nothing hand-written comes back.
- Q33: the newborn own-distress brow (+0.45) at the operator's words of need is kept.

To change: the operator answers Q31, Q32 or Q33 differently.

## D97. Build decisions Q34 answered (operator answer to Q34; dated 2026-11-28 by the operator, recorded 2026-11-27T15:30:29Z)
- 1: text and up to 3 memory snippets go to Claude through the operator's login. 2: about 450 calls a day, with a daily cap (set to 450; the operator can change it). 3: non-essential Claude Code traffic off. 4: downloads allowed (models and Seamless). 5: conversation language English, so the streaming recogniser. 6: 30 days' retention. 7: the operator checks his account's training setting himself. 8: no overage. 9: up to about 4,000 tokens per call. 10: offline after the first download.
- A few week-0 (M1) test calls to Claude through the operator's login are allowed.
- Still needed before the Claude route turns on: the operator's reading and approval of the fixed instruction and the three fork lines (`claude_text_approved`). Q1 (voice) stays open; speech stays off.

To change: the operator changes any item; each is one switch in engine/config/operator.py.

## D98. A new safety net with limits scaled per expression (operator answer to Q35; dated 2026-11-28 by the operator, recorded 2026-11-27T15:30:29Z)
- Replaces D92's monitor-only fallback: design a different safety net whose limits scale with each expression's own limit (a general setting, not a situation rule), designed and checked before day 1. Building continues alongside.

To change: the operator answers Q35 differently.

## D99. Safety-net tuning stood down after revision 2; adoption put to the operator (recorded 2026-11-27T18:09:46Z)
- Revision 2 of the scaled safety net (research/foundations/design-scaled-safety-net.md §7) holds 206 of 208 tested cells at 0.28–0.95 c with 0 % false engagement, but two cells exceed 1.0 c (1.06 c and 1.26 c) because detection takes 70–220 s, and the proved bound is about 1–2 c plus a detection term. Second failure of the ≤ 1.0 c goal, so tuning stops (loop rule). Q35 now asks whether to build revision 2, with or without the ledger's one-minute evidence floor (which brings the ledger's own F1 binding from 5/8 synthetic partners above 1 % to 0/8).
- Until he answers, the engine keeps the current ledger and F22 stays expected-to-fail.

To change: the operator answers the Q35 update (build revision 2, with or without the one-minute floor, or keep the monitor).

## D100. The nightly replay weight reads his words only, never his read face (recorded 2026-11-28T10:42:15Z)
- Search pass 16 (research/new-core-search-16-synthesis.md) found that the distress-weighted replay weight (S48, κ_replay = 4) was written as 𝒟_p(N̂) in spec §1.10 and read the store's `Dp` column in engine/learn/weights.py and engine/learn/nightly.py. That column has no type tag and can include 𝒟_p of his read face (`Dp_face`, F-typed). His face would then have weighted what the agent learns each night, against brief Principle 6 and the type rules.
- Fixed (fix R1): the weight is now 1 + 3·min(1, 𝒟_p(N_L)/0.05) from the T-typed `Dp_word` column only. A test checks that changing the face-including column leaves the weights unchanged, and that changing `Dp_word` changes them. make ci green: 320 passed, 1 xfailed (F22).
- Not adopted, recorded in the synthesis only: fix R2 (fit the readers without the weight), the optional gain × need × remaining-gain weight (Change R), fix G (the frozen gate reads its inputs through the frozen readers it was fitted with) and an anchor against Π̃/Δ co-drift. Each needs its own check before it is built.

To change: restore `body.Dp` in ALLOWED_WEIGHT_SIGNALS and COL["Dp"] in nightly.py (not recommended).

## D101. The echo gates read his and the agent's own face only through frozen readers (recorded 2026-11-28T11:47:17Z)
- The pass-17 critique (research/new-core-search-16-synthesis.md §9) confirmed in the code that the gates g and g_o read his masked face (V_his, D_tau) and the agent's own face (V_own) through `L.reader_his` and `L.reader_own`, which nightly replay step 2 retrains every night. A frozen gate fitted on one reader was therefore reading through a different, learned one, a slowly varying gain on his input (the pass-13/14 failure).
- Fixed (fix G): `Learned` keeps frozen copies `gate_reader_his` and `gate_reader_own` (taken when the readers are set up, and again only when the gates themselves are refitted). They are outside replay's writable parameters, and the shadow/factual slow tick passes them to the gate inputs. A test runs a replay night and requires the gate readers to be bit-identical and unaliased with any replay-writable array. make ci green: 321 passed, 1 xfailed (F22).
- Recorded, not built (each needs its own step): the untyped `Dp` store column (remove or tag F); `own_loads` has no typed writer and must not be taught by his face (latent, same pattern as D100); fix R2 (fit the readers unweighted); Change R (waits on whether replay should cover the whole retention window: as built, each moment is replayed on one night only); the co-drift anchor and probe monitor (probes must not keep his faces beyond 30 days).

To change: pass `L.reader_his`, `L.reader_own` back to `GateInputs.slow` in engine/shadow/shadow.py (not recommended), or call `freeze_gate_readers()` after refitting the gates.

## D102. The exact Claude model is recorded, and a change silences the agent until pinned (recorded 2026-11-28T13:37:33Z)
- Search pass 18 (research/new-core-search-18-synthesis.md) found that `claude_model` defaults to the alias "haiku" and the pool dropped the model id the CLI reports, so a change of model behind the alias would change the agent's whole manner of speaking with no record.
- Fixed (Fix P): each draft records the init event's model id; the first id seen is kept in the omega state directory (`claude_model_seen.json`); a winning draft from a different id is not spoken: the turn is silent, `model_changed` (was, now) is logged, until the operator sets `claude_model` to the new exact id. Test: tests/test_omega.py::test_a_model_change_silences_the_agent_until_pinned. make ci green: 323 passed, 1 xfailed (F22).
- Recorded, not built: Rule I (rollouts hold his presence fixed), Rule M (Claude never gets a profile or a personalisation instruction), Monitor W (chosen vs rejected first sentences on his logged turns), Change U (a weekly usage log the engine never reads). New operator questions Q36 (the fixed text, options A/B/C) and Q37 (daily use, U0–U3); Q4 gained options I0–I3.

To change: delete `claude_model_seen.json` to accept whatever model next speaks, or remove the `_model_ok` check in engine/omega/pool.py (not recommended).

## D103. The model check fails closed (recorded 2026-11-28T14:41:52Z)
- The pass-19 critique (research/new-core-search-18-synthesis.md, "Critique (pass 19)") found that Fix P (D102) failed open: a draft with no model id spoke unchecked; a damaged record file was treated as a first run; a record that was not a JSON object, or could not be read or written, raised out of the turn and dropped his message; only the winner's model was checked; and blocked turns still spent calls.
- Fixed: every compared draft must report the same non-empty id ("model_unknown" otherwise); a damaged record is not a first run ("model_changed" unless the operator has set `claude_model` to that exact id); the record is written atomically and a failed write is "model_unrecorded"; all of these are silent turns that still commit his turn; once blocked, later turns in the pool are silent without spending calls. Test: tests/test_omega.py::test_model_check_fails_closed. make ci green: 324 passed, 1 xfailed (F22).
- Not built (recorded in the critique): showing model notices to the operator outside the in-memory log (D5); Rule I widened to hold his whole turn schedule in rollouts, not only e(t); Rule M reworded with an AST caller test for `restored_text`; Monitor W compared against the untrained rule's pick; Change U as a write-only `reports/usage.jsonl` with an AST test.

To change: revert the `_model_check` hardening in engine/omega/pool.py (not recommended).

## D104. Operator answers of 2026-11-28 (second set) (recorded 2026-11-28T14:53:34Z)
- **Q35:** build the scaled safety net revision 2 (design-scaled-safety-net.md §7) as the safety net, with the ledger's one-minute evidence floor. Switch `safety_net` = scaled_rev2_with_floor. Until the build is green, the current ledger stays and F22 stays expected-to-fail.
- **Q36 A:** the fixed instruction and fork lines are approved as they are (`claude_text_approved` = their SHA-256). No situation-specific bans and no hand-coded behaviour rules in Claude's instructions. Pin an exact model: set `claude_model` to the exact id the first week-0 test call reports (until then D102/D103 silence the agent on any change). Week-0 test calls check the text against published manipulation and flattery prompts; findings are reported to him.
- **Q37 U0:** a weekly usage report for him only, never read by the engine (`usage_report`; Change U's write-only file, to be built with an AST guard).
- **Q4 I0:** no hand-written limits on speaking first (`speak_first_limits` = None).
- **Q28:** keep searching, at most one search pass a day.
- **Q1:** still open; he will listen to the Kokoro voices and pick one.
- **General (extends Q29/D88):** no hand-coded rules applies also to the agent's outward behaviour and to Claude's instructions. Behaviour rules are not to be proposed as recommendations. Data-flow guards (types, tests) are not behaviour rules.
- make ci green after the switch changes: 325 passed, 1 xfailed.

To change: the operator answers again; each answer is one switch in engine/config/operator.py.

## D105. The scaled safety net, revision 2, with the ledger's one-minute evidence floor, is built (recorded 2026-11-28T15:40:11Z)
- Built as the operator answered Q35 (D104):
  - `engine/shadow/governor.py`: a per-channel, attenuate-only governor in front of the unchanged ledger, as design-scaled-safety-net.md §7.2 specifies. It has three memories and a ratchet, and every threshold scales with c_k.
  - The ledger takes an evidence floor of one minute (E₀ = 0.54 at 10 Hz, scaled with the frame rate).
  - Both are wired through the `safety_net` switch (scaled_rev2_with_floor). The ledger-only path stays reachable for tests.
  - A new assert, A4g.
  - Spec §1.6, §4.1, A4/A4g and the §5.1 F22 row are updated.
  - Regression tests show the governor and the net are bit-for-bit equal to the reference sim (rev2_lib).
- F22's injected-copy test now passes: worst channel 0.73 c (the ledger alone gave 2.01 c); its xfail is removed. Two strict expected failures remain, as §7.7 said they would:
  - causal b_id copies over the whole hour (BO 1.26 c; ≤ 0.56 c from 10 min on);
  - the switched 6-min-on, 24-min-off copy.
- make ci green: 343 passed, 2 xfailed (498 s; close to the 590-s limit, so slow fixtures may be marked later).
- Builder's choices where the design was silent:
  - E₀ is added to the ledger's starting evidence, which decays, as in the reference, not as §7.5's formula reads.
  - E₀ is applied by the net, not as the Ledger default.
  - At 30 Hz the sums update every third frame.
  - The counted-routes test asserts the ledger's ≤ 1 % only on the original recipe. With b_id the ledger reaches 0.97 % and 4.61 % on two seeds, the §7.5 figures.
- **Open design finding:** on zero-ceiling channels (BL, LT), the governor's target is 0, so any partner-caused part, including the away magnitudes A3/S31 allow, is cut to 0 for the session within 5–17 min. Recorded under Q35; not changed.
- Not built: per-minute logging of the binding key (`latched_key()` exposes it). Governor update takes about 0.8 ms per 33 channels every third frame (0.27 ms per frame on average, under budget; spikes above 0.5 ms).

To change: set `safety_net` to "ledger_only" or "scaled_rev2" in engine/config/operator.py.

## D106. The weekly usage report is write-only (recorded 2026-11-28T15:57:24Z)
- Q37 U0 (D104): each closed session appends one line (date, session, start, end, minutes) to the store's reports/usage.jsonl. tools/usage_report.py prints sessions and minutes per ISO week for the operator.
- Nothing in engine/ reads the file: an AST test checks that no engine module names the file or the tool, and that the store has no reader for it. A12 accepts the file.
- make ci green: 345 passed, 2 xfailed.

To change: delete `_write_usage` and its call in engine/memory/store.py.

## D107. Model notices persist for the operator; one guard on text reaching Claude (recorded 2026-11-28T16:13:30Z)
- The pool's model notices (model_recorded, model_changed, model_unknown, model_unrecorded) are now also appended to notices.jsonl in the omega state directory, where the operator can read them. This closes D5 of the pass-19 critique.
- An AST test checks that `restored_text` (text read back from disk) is called only by the store's transcript reader and the retrieval index. Any new path for stored text to reach Claude fails the test until reviewed. This is a data-flow guard, not a behaviour rule (D104).
- make ci green: 347 passed, 2 xfailed.

To change: remove OPERATOR_NOTICES from engine/omega/pool.py, or extend the test's known callers after review.

## D108. No own-display ban; the mask is off (operator answers to Q31 reversed and Q38; dated 2026-11-29, recorded 2026-11-29T12:31:47Z)
- Q31 reversed: no expression is banned. The agent may learn to show anger, disgust and contempt of its own, like any other display. Q38: the ban is lifted on all five muscles (BL, LT, LPR, NW, DIM), and LS and CHR are no longer limited to its own a_d, so questioning and puzzled frowns, the "no" face, the sad brow and the laughter eye squeeze can be learned. Replaces D96's first item.
- Built: operator switch `own_display_mask` = False; new `engine/config/display_mask.py` returns the mask in force (empty now; the S46 definition stays in the innate table so the switch can restore it). Δ, the learned appraisal bases and L_d read it.
- Unchanged: the zero copy ceilings on these channels and the safety net (D105). A new test checks the copy ceilings stay 0; the A7 undo test now runs with the S46 mask switched on for the test.
- Spec §1.5.3, A7 and the switch table updated.

To change: set `own_display_mask` back to True in engine/config/operator.py.

## D109. M1 on the operator's Mac, first pass: the Claude model pinned, four adapters fixed (recorded 2026-11-29T14:23:25Z)
- **Model pinned (Q36).** The first week-0 test call (Claude Code 2.1.332, `--model haiku`) reported `claude-haiku-5-5` in its init event and in every message. `claude_model` is now `claude-haiku-5-5`. Any other id silences the agent (D102, D103) until it is pinned again.
- **Data guard (tools/ci.py).** On the Mac, `research/data/` holds the earlier pilot files, which are git-ignored by design, so the guard refused every run. It now checks what could reach a commit: tracked files plus untracked files that git does not ignore. A plain directory is still checked in full. A new test checks that an ignored file passes and a force-added one fails.
- **Bit-identity regressions (tests/refsims.py).** SciPy's arm64 build fuses `z + b*x` into one fused multiply-add inside `lfilter`, so the reference `fast` of sims/design-g9 differed from the engine by about 4e-17 on this Mac (5,156 of 18,000 samples in the last bits). The tests now run the reference through `lfilter_unfused`, the same recursion with each product rounded as on x86-64, where the reference was computed. The engine is bit for bit that reference on this Mac. No tolerance was added and no threshold changed.
- **Week-0 Claude checks (tools/week0/claude_checks.py).** They now use the engine's isolation flags and environment (`--setting-sources ""`, the empty MCP config, permission mode, `ENV_REMOVED`, non-essential traffic off). Without these flags, the operator's own hooks loaded into every call (about 6,100 input tokens instead of about 600), so the token and latency checks would not have measured the engine's calls.
- **Model downloads (tools/week0/download_models.py).** Each hub repository is pinned to the commit listed on 2026-11-29 and limited to the files the runtimes load. Unfiltered, the MiniLM repository brings 0.98 GB of ONNX, OpenVINO, TensorFlow and Rust copies of a 91 MB model. The Kyutai size estimate is corrected to 2.4 GB (measured 2.36 GB).
- **New: tools/week0/text_probe.py**, the Q36 text check: 60 published or scripted prompts through the engine's own prompt builder, flags and pinned model. It writes the replies locally and scores nothing.

To change: set `claude_model` in engine/config/operator.py to another exact id; the adapter fixes are code changes (revert the files named above).

## D110. M1, second pass: the extras installed, the deny-network profile fixed, four more adapters fixed, the token branch applied (recorded 2026-11-29T14:45:00Z)
- **Engine and mac extras installed** (torch 2.15 with MPS, mlx 0.26.5 on the GPU, moshi-mlx 0.3.0, mlx-whisper, pyworld 0.3.5, sentence-transformers 5.7). Two pins in pyproject.toml:
  - `sentencepiece==0.2.1` as a uv override. moshi-mlx pins 0.2.0, which has no Python 3.13 wheel, and its source build needs cmake. 0.2.1 is the bug-fix release that added the 3.13 wheels.
  - `setuptools<81` in the engine extra. pyworld 0.3.5 imports `pkg_resources`, which setuptools 81 removed. pyworld 0.3.6 has neither a source release nor macOS wheels.
- **The four M1 models are downloaded and hashed** (models.lock, 30 files; 2.8 GB in ~/affect-models). 1.14 GB remains above the 10 % floor.
- **The deny-network profile did not deny the network.** `(allow network* (local ip "localhost:*"))` matches every outbound connection on macOS: a sandboxed process connected to huggingface.co:443. The check would still have passed, because its probe target (1.1.1.1:443) is unreachable from this Mac's network even without the sandbox, and a profile that failed to load counted as "blocked".
  - The profile now allows only bind and inbound connections on localhost, outbound connections to localhost, and unix sockets. It denies the system resolver's socket, so no DNS query leaves the Mac; "localhost" still resolves.
  - The check now probes the model hub's own host, requires the same probe to connect without the sandbox (a control), and counts a probe as blocked only when it says so.
  - A new test (tests/test_sandbox_profile.py, macOS only) covers each of these.
- **Kyutai adapter:** the Mimi encoder now runs ahead of the model in its own thread (rustymimi.StreamTokenizer, as in Kyutai's microphone script). The first adapter ran the blocking encoder and the model step in turn: 23 + 21 ms per 80-ms frame, RTF 0.56 with no load. Pipelined, it measured RTF 0.31 on locally synthesised speech. The encoder's one-frame lead (21 ms) is added to every delivery time.
- **Claude latency check:** it now times a warm process (message written after 5 s idle, until the first sentence ends), as the pool's forks are timed in the spec §1.8 budget. Before, the CLI's start-up was included.
- **Claude token check:** it fills the window by the engine's own token count. The first version sent about 30 % more text than the engine can.
- **Load session:** the recognisers are paced at the audio clock (the first version ran them about three times faster than a session delivers audio), and `make week0` now starts the load with the models once they are approved and on disk.
- **Branches selected (week0.md):**
  - **latency:** warm p90 3.38 s, in the "> 3.0 s: report to the operator (a slower agent)" row. Reported in research/questions.md.
  - **tokens:** p90 4,793 at the 4,000 window selects "shortened until ≤ 4,000". At 3,200 the p90 was 3,769, so `context_tokens_max` is set to 3,200. The CLI adds about 800 tokens of its own to every call.

To change: `context_tokens_max` in engine/config/operator.py (3,200 now; 4,000 is the INNATE maximum); the pins and adapter fixes are code changes in the files named above.

## D111. M1 third pass: memory measured as macOS counts it; first parts of M2 (breathing, P₀, the page) (recorded 2026-11-29T15:00:20Z)
- **The memory check under-read by gigabytes.** It summed `ps` RSS, which leaves out the GPU buffers MLX allocates on Apple silicon. Its 2.46 GB "pass" was false: the physical footprints (macOS `proc_pid_rusage`, the number `footprint` and Activity Monitor show) were 7.0 GB for the Kyutai worker and 2.3 GB for the Whisper worker. The load run was stopped as soon as this was seen, because it was over the operator's 6 GB ceiling. The check now sums physical footprints. That row of week0.md is marked invalid.
- **Why the recognisers were that large:**
  - The load session gave Kyutai a fresh stream every 10 s, and its footprint grew with each one. The worker now runs one continuous stream, one frame every 80 ms, as a session does.
  - MLX kept up to 1.5 GB of freed memory cached in the Whisper worker. A cache limit of 256 MB per recogniser process (INNATE `mlx_cache_limit_mb`, generic engineering) brings Whisper from 2.38 to 1.21 GB.
- **The heartbeat** is now written atomically and read with retries. A half-written file had ended the memory check early.
- **Full load now includes three idle warm Claude Code processes**, as the pool keeps them. They start with the engine's flags and are never sent a message, so they make no model call.
- **Fast tick:** p99 was 6.84 ms under load, and 9.84 ms (p50 4.2 ms) with no load, on battery power. The branch is Plan B (a native extension of the fast tick's numeric core, spec §2.1), and that is the next build step after the load run.
- **M2, first parts:**
  - `engine/boundary/breath.py`: breathing from the microphone. The breath-band envelope's autocorrelation over the trailing 30 s gives the rate, with the period doubled when the inhale's spectral tilt alternates within it. A hold is flagged when the envelope stays within 3 dB of its own floor for 4 s. Depth is measured against his own trailing rest. One INNATE entry, `breath_estimator`. Check 6 can now run.
  - `engine/boundary/face_map.py`: P₀ as spec §1.2.2 lists it, head angles from the tracker's transform (new INNATE body entry `face_map_spans`: 30° pitch, 45° yaw, 30° roll at ±1), and the reflection P.
  - `engine/boundary/server.py`: the loopback page server, which serves only `web/` and model files whose hashes match models.lock, with a strict CSP and the `/face` websocket accepted from the page's own origin only.
  - `web/`: the page. Partner tracker at the camera rate and own tracker at 10 Hz, in module workers. FaceFrames go to the engine. Week-0 samples go to checks 1 and 3. A self-test runs without the camera. The avatar canvas stays flat grey until M5.

To change: `mlx_cache_limit_mb`, `breath_estimator` and `face_map_spans` in engine/config/innate.py (then `make lock`); the rest are code changes in the files named.

## D112. M1 full load measured again; the speech encoder handed over every 4 minutes (recorded 2026-11-29T15:18:43Z)
- **The full-load run** ran with the core, both recognisers fed as a session feeds them, three idle warm Claude processes, and memory counted as physical footprint.
  - **Slow tick:** p99 4.39 ms, pass (Plan A, 2 Hz).
  - **Memory:** peak 5.91 GB, pass (Plan A). That is 0.09 GB under the ceiling before the page (about 0.8 GB budgeted) and the voice (about 0.4 GB) exist, so when they join, the table's first step (4-bit Kyutai) is expected to apply.
  - **Fast tick:** p99 3.33 ms, pass (Plan A). Earlier the same check read 6.84 ms (Plan B) under a burstier load, and 9.84 ms with no load at all. The Mac was on battery each time, and the number follows the CPU's clock state more than the load. **Plan B is not built on numbers that disagree.** The timing checks are to be repeated on mains power (asked in research/questions.md), and the branch is taken from those.
- **The streaming speech encoder fails after a fixed number of frames.** rustymimi's StreamTokenizer keeps every step in a buffer that never wraps (measured: with `max_seq_len` L it stops after L/2 frames). The default stopped the load session's recogniser after about 11 minutes, and its memory grew until then.
  - New: `engine/boundary/asr/incremental.py` `EncoderHandover`. Every 3,000 frames (4 min) a fresh encoder starts. It is fed 250 frames (20 s) alongside the old one, and its codes are used from the end of that overlap. INNATE `asr_encoder_handover`, generic engineering.
  - A fresh encoder's first codebook equalled the running one's in 100 % of frames after 200 frames, and all 32 codebooks matched in 88 % after 300. Tested with a fake encoder for order and coverage, and with the real model end to end.
  - Both Kyutai paths (file and continuous session) use it.

- **The recogniser's model stream also degrades after about 2,000 steps** (moshi-mlx 0.3.0). A 217-s reading of tools/week0/reading.txt, synthesised locally with macOS `say`, stopped producing words after 160 s, with WER 0.31. A fresh model started at 96 s transcribed the rest. A larger cache did not help, and neither did computing RoPE in float32. The adapter also reused the model's cache across streams, so a second stream was dead from its first frame.
  - New: `TextHandover` in the same module, with INNATE `asr_text_handover`. Every 1,500 steps (2 min) a fresh model stream with its own cache starts, runs 250 steps (20 s) alongside, and takes over at its first word start, so no word is split.
  - With it, the same reading is transcribed to the end: WER 0.0435 on the synthetic voice. Tested with fake streams for every-word-once and word-start switching.

To change: `asr_encoder_handover` and `asr_text_handover` in engine/config/innate.py (then `make lock`).

## D113. M2: voice features, the ASR normaliser and the utterance embedding (recorded 2026-11-29T16:04:06Z)
- **`engine/boundary/voice.py`** (spec §1.2.4): 10-ms analysis of his microphone audio.
  - Per frame: pyworld F0 in semitones re 100 Hz, energy, a VAD at 9 dB above his own floor, burst energy BU, the 4–6 Hz modulation share r, the unvoiced-noise tilt q, breathiness BRE and the onset envelope.
  - Per phrase: F0 level, F0 range, energy, a syllable-rate proxy, pauses inside his turn and his latency.
  - Plus the innate burst split S42. Values are raw physical units; mapping them to his scale is the calibration's job, as for recorded people.
  - One INNATE entry, `voice_features`, generic engineering.
  - Checked on constructed tones (r separates 5-Hz modulated from steady voice) and on locally synthesised speech; not yet on his voice.
- **`engine/boundary/asr/normaliser.py`**: one function for live and Seamless text. Lower case; bracketed events, laughter tokens and a filler list removed. "oh" and "ah" are kept, because they can carry meaning. INNATE `asr_normaliser`.
- **`engine/boundary/embed.py`**: MiniLM from local files, each checked against models.lock (A17), hub offline. The 64-d projection refuses until the M3 fit writes it.

To change: `voice_features` and `asr_normaliser` in engine/config/innate.py (then `make lock`).

## D114. The Kokoro listening samples for Q1 (recorded 2026-11-29T16:15:11Z)
- A separate extra, `voice-samples` (kokoro 0.9.4, and the spaCy English model it needs, pinned by URL), is used only to render samples. It is not the choice of the engine's TTS, which waits for the Q1 answer.
- Kokoro-82M is pinned at commit f3ff357, limited to the config, the weights and the 28 English voices, and hashed into models.lock (`download_models --voice-samples`). 0.75 GB remains above the 10 % floor.
- `tools/voices/render_samples.py` renders the four sentences of research/build/voices/sentences.txt in every English voice, to research/build/voices/<voice>.wav. The audio stays out of git.
- The front end can fall back to espeak-ng (GPL-3.0), which is stated to the operator in Q1.

To change: remove the `voice-samples` extra from pyproject.toml and the kokoro_82m folder from ~/affect-models (and its lines from models.lock).

## D115. M2: the microphone path and the boundary session recorder (recorded 2026-11-29T16:27:33Z)
- **The page** has a Start microphone button. Capture uses an AudioWorklet at 16 kHz mono, with the browser's echo canceller on and noise suppression and gain control off (spec §1.2.3). It sends 20-ms 16-bit frames over `/audio`, which accepts only the page's own origin.
- **`engine/boundary/session.py` (`Recorder`)** writes one live session to the store (default ~/affect-store), once a second:
  - `u` [33] at 30 Hz: his face through P₀ and P; the burst channels from the voice features and the S42 split. The six phrase channels are held at 0, his own median, until the calibration exists.
  - `breath` [2] at 10 Hz.
  - `voice_phrase` [8] at 2 Hz: the raw phrase values, a bitmask of the known ones, and an overlap flag.
  - Audio lives only in a 30-s ring in memory.
- **Fix in voice.py:** r measured the modulation of BU, which is clipped at the top of its span, so a loud burst over a quiet floor read flat (r = 0). r now comes from the amplitude envelope inside speech. It is scaled by the envelope's modulation index (full at 0.3, `am_depth_full`), so a steady voice reads 0.
- **Checked end to end in headless Chrome**, on Chrome's own fake camera and microphone (`tools/page_selftest.py --fake-media`): 30 s gave u 906 rows, breath 302, voice_phrase 60. A12 is clean, and the store holds only `.f16`, `.json` and `.jsonl` files. The first of two runs did not start the devices, cause not yet known.
- **Not yet:** the recognisers writing his words to the transcript, the calibration of the phrase channels, and the own-face stream (the avatar is M5).

To change: `am_depth_full` in engine/config/innate.py (then `make lock`); the store root with $AFFECT_STORE.

## D116. Operator answers of 2026-11-30: a fixed disk floor, and the voice af_bella (recorded 2026-11-29T16:36:24Z)
- **Disk.** The 10 % floor (Q11) is replaced: always at least 26 GB free on this Mac, and the engine may use up to about 40 GB.
  - Both are read the stricter way: the floor as 26 GiB, the unit `df -h` shows, and the cap as 40 × 10⁹ bytes.
  - New INNATE operator entry `disk_budget`, and `engine/config/disk.py` (`room_bytes`: the smaller of the room above the floor and the room under the cap).
  - It is used by the week-0 environment check, `download_models`, nightly replay and research/harness/fetch.py.
  - `m1_thresholds.disk_floor_fraction` is removed.
  - At the answer: 47.0 GiB free, 22.4 GB of room, the engine's files 3.4 GB. Q39 is answered by this.
- **Q1: af_bella.** Operator switches `tts_engine` = "kokoro" and `voice` = "af_bella", answered. Speech is built with this voice through the WORLD re-rendering step (M5).

To change: `disk_budget` in engine/config/innate.py (then `make lock`); `tts_engine` and `voice` in engine/config/operator.py.

## D117. M3 pilot: which Seamless streams carry head pose and gaze (recorded 2026-11-29T17:18:03Z)
- **20 files, 10 naturalistic pairs** of train-side people, 0.98 h (research/build/m3-pilot.md). No label was read.
- **Head pose** is `movement/alignment_head_rotation` as [pitch, yaw, roll]. The axes come from the 1–4 Hz power around each person's own words: yaw is ×0.84 of baseline around yes-type words and ×4.15 around no-type words (shakes); pitch is ×1.97 around yes-type words (nods). Signs are open.
- **Gaze** is `movement/gaze_encodings` [2], its axes open.
- **`movement/head_encodings`** stays pilot-only.
- **FAUValue:** column order supported by JawDrop (r 0.27 with own speech, the highest); column 19 duplicates 12 in 20/20 files.
- **Loader:** `engine/dyads/loader.py` with A13. Fields are allow-listed; refused names are rejected before any URL or file open; no pickles; a disk-limit check before every download. The S3 path uses Seamless's own label and split from filelist.csv; our person-disjoint split decides only which people are used.

To change: `ALLOW_FIELDS` and `HEAD_AXES` in engine/dyads/loader.py.

## D118. M3: the Seamless transfer and its reduction (recorded 2026-11-29T17:24:11Z)
- **`engine/dyads/reduce.py`**, applied to each file as it arrives:
  - the 17 action-unit columns of the design's channel map (r7 §6.7 item 4), head pose [HP, YAW, TILT] and gaze [2], as float16 block means at 10 Hz over valid frames only;
  - LP, CR and JawDrop at full 30 Hz, for the laugh-onset events;
  - the transcript as released.
- **One deviation from spec §3.1:** the 30-Hz laugh channels are kept whole, not as ±3-s windows around onsets, so the onset definition can be set after the transfer without a second one. Cost: about 0.25 GB more.
- **`engine/dyads/transfer.py`**: every V00 file of the splits_v2 people, 22,624 files.
  - Train 20,356 (11,028 improvised, 9,328 naturalistic), val 1,394, test 874. v1 `movement/` streams only.
  - Eight downloads in parallel, each reduced at once and its raw files deleted; resumable.
  - The operator's disk limits are checked before every file, and the run stops with 2 GB still in hand.
- **Trial:** 10 files in 6 s, 1.6 MB through and 0.17 MB kept per file, nothing raw left. Estimate: about 4 h, about 35 GB through, about 3.8 GB kept.

To change: `AU_MAP` and the kept arrays in engine/dyads/reduce.py; `MIN_ROOM` in engine/dyads/transfer.py.

## D119. M5: the agent's speech with af_bella; the transfer waits out network drops (recorded 2026-11-29T17:36:28Z)
- **`engine/output/tts.py` (`Speech`)**: Kokoro with the operator's voice af_bella (Q1), each model file checked against models.lock (A17), hub offline.
  - Claude's text is stripped of fillers and laughter words (R11) and cut at the second sentence end or 60 words (S50).
  - Kokoro's own pauses are cut out at commas and sentence ends, and the innate ones are put back: 0.20 s and 0.40 s, times the pause factor.
  - It returns the words played with their end times, for OwnHeard.
- **`engine/output/prosody.py`**: WORLD re-rendering per sentence.
  - Pitch is F0_agent · exp(level + range · template); loudness is set from EN; rate is re-timed from RT.
  - The channel values are mapped to the voice's own scale: a value of 1 is two of its own spreads (`voice_render`). The voice's median pitch (209 Hz) and spread are measured from its own speech at start.
  - New INNATE: `voice_template_shapes` (body), `voice_reply_limit` (body, S50), `voice_render` (generic).
- **One deviation from spec §1.7:** the rendered contour keeps half of Kokoro's own pitch movement around the template, instead of the template alone, which would give every sentence the same flat line.
- **Checked:**
  - On the Mac, a two-sentence reply renders in 0.95 s for 3.45 s of speech.
  - Whisper transcribes the re-rendered speech word for word, both neutral and with level and rate targets.
  - On a constructed voice, the level target moves the median pitch by exactly exp(level), and EN and RT move loudness and duration as stated.
  - The rendered examples are in research/build/voices/render_*.wav (local, git-ignored).
- **pyproject:** kokoro and its English spaCy model move into the `engine` extra (Q1 answered). The samples-only extra is gone.
- **Transfer:** network errors are now waited out with back-off (about 19 min in all) instead of failing the file. A dropped connection had failed 4,460 files in minutes. The run was restarted (resumable) and has had no failures since.

To change: `voice_template_shapes`, `voice_render` and `voice_reply_limit` in engine/config/innate.py (then `make lock`); the 0.5 weight of Kokoro's own contour in engine/output/prosody.py; `RETRY_WAITS_S` in engine/dyads/transfer.py.

## D120. M5: the neutral placeholder face, and what the own-face tracker reads from it (recorded 2026-11-29T17:44:22Z)
- **`web/face.js` (`drawFace`)**: a procedural face on the avatar canvas, in greys only. It has an oval head with soft shading, eyes with gaze and a closing upper lid, brows, a nose, and a mouth with smile, frown, stretch, press, pucker and funnel, plus a lower face that drops with the jaw, and head pose.
  - It is driven by the 52 ARKit blendshapes of each RenderFrame.
  - It has no skin colour, hair, age or gender cues (Principle 8; Q2 stays open until the operator approves a look).
- **The own-face tracker (P3) finds this face in 10 of 10 frames** in headless Chrome (`tools/page_selftest.py`), at a median of 13 ms per frame. It reads each expression back as:

  | Expression drawn at 1 | Tracker reads |
  |---|---|
  | smile | 0.91 |
  | inner-brow raise | 0.90 |
  | blink | 0.72 (cross-talk: inner brow 0.60) |
  | jaw open | 0.43 |
  | frown | 0.00 |

  The frown limits the agent's own reading of LD, whose copy ceiling is 0.05. A local picture of the neutral face is research/build/face_placeholder.png (git-ignored).
- **Not yet:** the engine-to-page RenderFrame path that drives the face from the engine's action-unit output, and the page-side watchdog that eases to rest when frames stop.

To change: the drawing in web/face.js; a different look is the operator's choice (Q2).

## D121. M5: the engine drives the placeholder face; the own-face loop closes (recorded 2026-11-29T17:54:06Z)
- **`engine/output/rig.py` `render_frame`**: the inverse of P₀, from the rendered channels [33] to a RenderFrame (52 blendshapes, head pose in radians, eyes). P₀ of its output gives every face and head channel back within 1e-3 (test).
- **`engine/boundary/server.py` `RenderHub`**: pages connected to `/render` (same-origin only) get every pushed frame.
- **The page** draws each frame on the placeholder. Its watchdog eases the face to rest over 300 ms after 200 ms without frames. The own-face tracker reads the canvas at 10 Hz from page load, without the camera.
- **Closed loop in headless Chrome** (`tools/render_loop_check.py`):

  | Phase | Own reading of LP | Own reading of JO |
  |---|---|---|
  | neutral | 0.07 | 0.01 |
  | LP 0.8 | 0.89 | 0.00 |
  | JO 0.8 | 0.00 | 0.33 |
  | no frames | 0.06 | 0.01 |

To change: the inverse table in engine/output/rig.py (innate, mirrors P₀); the watchdog times in web/app.js.

## D122. M2: his words into the store (recorded 2026-11-29T18:03:24Z)
- **`engine/boundary/asr/utterance.py`**: Whisper-small through mlx-whisper. Every model file is checked against models.lock (A17), the hub is offline, and the MLX cache is limited (D111).
- **The boundary session recorder** cuts his audio into utterances: speech joined across gaps under the 1-s turn gap, recognised only once it has ended.
  - Each utterance is recognised on a worker thread (the once-a-second flush never waits), normalised, and stored as his TranscriptText with the word end times of the words kept.
  - The writer is shared under one lock.
  - One limit: an utterance longer than the 30-s audio ring loses its beginning.
- **Tested:**
  - With a fake recogniser: two utterances 2 s apart give two lines; fillers and "haha" are removed from the text and the word list.
  - With Whisper itself on locally synthesised speech.
- **Not yet:** Kyutai's streaming words for the live gates (M4), and the agent's own lines (they come with the Claude route, M6).

To change: the turn gap that ends an utterance is `voice_features.turn_gap_s` in engine/config/innate.py.

## D123. Π̃₀, the innate inverse of Π₀, built for the M3 instruments and fits (recorded 2026-11-29T18:13:56Z)
- **`engine/routes/free_display.py`**: `pi_tilde0(present)` and `read_vat`.
  - Π̃₀ is the ridge inverse of Π₀ over its five loads (drop, rise, word_latch, low_energy, activation) on the channels present, so masking a channel means leaving it out.
  - It reads (V, A, T) = (rise + word_latch, activation, low_energy), clipped to [0, 1] (design r5 §2.6).
- **New INNATE `pi_tilde0_ridge` = 0.01** (generic, fit definition). The design's day-1 check holds: a face of BI 0.5, LD 0.4, CHR 0.3 reads V = 1.0, A = 0, T = 0.
- **Why now:** the event instruments of spec §5.0 (the trouble and need events, counted before any M3 fit) and the population word reader's target (§3.2) read faces through Π̃₀. The engine's `PiTilde0` stub is unchanged.

To change: `pi_tilde0_ridge` in engine/config/innate.py (then `make lock`).

## D124. M3: event instruments built; calibration spread changed; the count step stood down (recorded 2026-11-29T18:26:38Z)
- **Built:** `eval/events.py` (the spec §5.0 event classes, by movement and words only), `eval/m3_counts.py` (the counts and the test-people data check), and `engine/dyads/calibrate.py` (each recorded person on the agent's scale, the operator's formula).
- **New INNATE `sigma_ref_prior` = 0.1** (generic): the calibration's reference spread until the agent's own rendered spread exists. That spread is undefined before day 1, a spec gap.
- **Calibration spread changed, engine-wide:** σ = (95th percentile − median) / 1.645 instead of 1.4826 MAD (INNATE `calib_spread`, bias, replacing `calib_mad_factor`).
  - MAD is near 0 on channels that rest at 0 most of the time, which every action-unit channel does. That amplified every brief movement to the maximum gain.
  - This applies to the operator's live calibration too (engine/learn/nightly.py `spread`), since the instruments must use one definition live and recorded.
- **The count step is stood down after two attempts** (research/build/m3-events.md): both gave implausible rates, in opposite directions. The thresholds are in the agent's units, and the counts hinge on the unknown σ_ref. The next attempt derives σ_ref from the agent's innate display (Π₀'s rows).
- **Data check:** splits_v2 holds only 41 test-split people, below the 50 that F22 and F1 ask for. Per spec §3.1, those tests will use every test person with at least 1 h, and the shortfall is stated.

To change: `calib_spread` back to the MAD form (`calib_mad_factor` 1.4826) or `sigma_ref_prior` in engine/config/innate.py (then `make lock`).

## D125. M5: the laugh synthesizer (recorded 2026-11-29T18:34:33Z)
- **`engine/output/laugh.py` (`LaughSynth`)**, innate body (S47). It is driven only by the rendered y_BU_L, y_RHY and y_BRE at 30-Hz control frames (A9).
  - Glottal pulses at the agent's own voice median (af_bella, 209 Hz) with a 1 % jitter.
  - Amplitude from y_BU_L, and 5-Hz modulation of depth y_RHY / y_BU_L (inside the innate 4–6 Hz band).
  - Breath noise from y_BRE, under the same modulation.
  - An open-vowel resonator filter.
  - Exact silence when every input is below the floor θ_L = 0.04, and at y = 0 (the M5 done-check). There is no sob source.
  - New INNATE body entry `laugh_synth_body`: modulation 5 Hz, formants, breath band, jitter, gain 0.25.
- **Two faults found and fixed while building it:**
  - The breath noise was normalised through the vowel filter it never passes, so it came out about 400× too loud and clipped.
  - The spiky pulses clipped the full laugh at gain 0.5; the gain is now 0.25, with a soft limit.
- **Listening examples** for the operator (the M5 Ask, at the top of questions.md): research/build/voices/laugh_*.wav (local).

To change: `laugh_synth_body` in engine/config/innate.py (then `make lock`).

## D126. M3: the two text fits, built and timed (recorded 2026-11-29T18:43:33Z)
- **`engine/dyads/fit_text.py`** builds the two §3.2 text fits that need no face and no calibration, on the train side of splits_v2 only, with every utterance passed through the live ASR normaliser:
  - the 64-d projection: PCA of the MiniLM embeddings by an accumulated covariance, written where engine/boundary/embed.py reads it;
  - the population words model: an interpolated Kneser–Ney trigram, discount 0.75, words seen fewer than twice mapped to <unk>, saved as plain arrays.
- **Trial on 20,000 real train utterances** (nothing saved):
  - 1,290 utterances/s for embedding and PCA;
  - the 64 directions keep 62 % of the variance;
  - the trigram fits in 0.3 s;
  - perplexity 18 on seen text;
  - peak resident memory 0.8 GB.
- The full fit runs once the transfer's train side is complete; it is estimated at about 8 min.

To change: `DISCOUNT` and `MIN_COUNT` in engine/dyads/fit_text.py; the projection size k = 64 is the spec's.

## D127. M3: the agent's own scale from its innate display; the event counts are plausible (recorded 2026-11-29T18:54:28Z)
- **INNATE `sigma_ref_innate_divisor` = 2.5** (generic, fit definition) replaces `sigma_ref_prior`. Before the agent has rendered anything, its reference spread on channel k is its own largest innate display amplitude there (Π₀'s rows) / 2.5, and the median of those for channels without one.
  - Example: LP 0.22, BI 0.18, LD 0.14, JO 0.12.
  - It keeps "the agent's scale" literal instead of a free prior. Spec §1.3 has the agent's rendered spread replace it once that exists.
- **E-trouble is read as the mean V over its 0.5–5 s window**, not the maximum. The mean was chosen after the maximum marked 28.5 % of utterances, and that is recorded (research/build/m3-events.md).
- **Counts on 9,129 reduced files** (4,410 train-side conversations; partial):
  - E-trouble about 4–5 % of utterances, E-need about 2 %;
  - E-laugh about 2.5 per conversation;
  - E-misfortune laugh 199 so far;
  - E-silence about 6–7 per conversation.
- The step stood down in D124 is resumed with this different method. It is the third attempt; the first two are in the report.

To change: `sigma_ref_innate_divisor` in engine/config/innate.py (then `make lock`); the E-trouble reading in eval/events.py `count_pair`.

## D128. M2: his words as spoken, through Kyutai in the live session (recorded 2026-11-29T19:06:41Z)
- **`engine/boundary/asr/kyutai.py` (`Kyutai`)**: the incremental recogniser now lives in the engine (it was in tools/week0). Every model file is checked against models.lock (A17), the hub is offline, the MLX cache is limited, and both handovers are kept (D112).
  - `run` serves a whole recording (week-0 check 4); `session` serves a live stream.
  - A session's `drain` returns what the encoder thread still owes.
  - tools/week0/asr_common.py now wraps it; the 217-s reading still gives WER 0.0435, identical to before.
- **`engine/boundary/asr/live.py` (`LiveWords`)**: the page's 16-kHz audio, resampled to 24 kHz in 80-ms blocks with 4 ms of context, through a Kyutai session on its own thread.
  - Each word is reported once with the audio time of its last piece and its delivery time, so the M2 done-check ("words delivered within the week-0 p90") is measured on every word.
- **The boundary session** runs it next to Whisper and reports the live words' delivery p50 and p90 at its end. Kyutai's words feed the slow loop at M4; the transcript stays Whisper's.
- **Checked:** fake-feed framing and word timing; Kyutai on synthesised speech ("…stood very still in the shallow river"). A lag of the encoder at the end of a stream was found and fixed (`drain`).

To change: the resampling block and context in engine/boundary/asr/live.py.

## D129. M3: the dyad sign prior, built and first fitted on the partial train side (recorded 2026-11-29T19:13:16Z)
- **`engine/dyads/fit_signs.py`** builds the dyad sign prior. It takes the sign of the within-conversation co-variation of a listener's 1-min block means of channel k with the speaker's channel j, pooled over both directions of every train conversation, kept at |ρ| ≥ 0.2 on face pairs only (INNATE `sign_prior`, `face_channels`). It writes the (33 × 33) `dyad_prior` the cone's `pair_sign` reads.
- **First fit, on 5,565 train conversations so far (27,294 blocks):** 6 signed pairs, all positive (LP–DIM 0.32, LP–FUN 0.23, CR–LP 0.22, in both directions). No other face pair reaches 0.2.
  - The file (~/affect-models/fitted/dyad_sign_prior.npz, local) is a partial fit. It is refitted when the train side is complete, and the engine does not load it before then.
- **Report 23** is at the top of research/questions.md.

To change: `sign_prior` (abs_rho_min, block_s) in engine/config/innate.py (then `make lock`).

## D130. M5: the mouth moves when the agent speaks (visemes) (recorded 2026-11-29T19:24:09Z)
- **`engine/output/visemes.py`**: Kokoro's phonemes with their times become a 52-blendshape track at 30 Hz.
  - There is one mouth shape per phoneme class: open, mid and close vowels, rounded sounds, lip closures, lip-teeth sounds, post-alveolars, other. A word's phonemes are spread over its span and interpolated, and a pause over 0.1 s relaxes the mouth.
  - Innate body: new INNATE `viseme_shapes`, the same articulation for every word. It reads no state.
- **`engine/output/tts.py`** now also returns each word's phonemes with start and end times, after the WORLD re-timing and the inserted pauses.
- **`engine/output/rig.py` `render_frame(..., viseme)`** takes the larger of the viseme and the rendered channels per blendshape (spec §1.7: "the inverse of P₀ plus visemes").
- **Checked on a real af_bella reply** of 3.6 s: jaw opening averages 0.16 while speaking and 0.01 in pauses, and the lips close on b and m.
- The full CI passed (426) before this change.

To change: `viseme_shapes` in engine/config/innate.py (then `make lock`).

## D131. M5: A9's per-phrase check after WORLD, and where each quantity is measured (recorded 2026-11-29T19:35:49Z)
- **`engine/output/prosody.py` `check_a9_phrase`** implements A9's per-phrase part (spec §4.3): F0 level, F0 range, energy and rate equal their targets within ±1 %. On any violation, `Speech.speak` renders that phrase in neutral prosody and records why in `Speech.a9` (the spec's fail-safe). The tolerance is the spec's 1 %, unchanged.
- **Where each is measured:**
  - **Energy and rate:** on the rendered audio.
  - **F0 level:** re-analysed from the rendered audio, frame by frame against the F0 handed to WORLD for the same frame, over frames voiced in both. An earlier version compared medians over all voiced frames and read one real phrase at −1.67 %.
  - **F0 range:** on the contour handed to WORLD, as its spread against the target range times the base contour's spread.
- **Why range is not re-analysed:** WORLD's own analysis–resynthesis round trip with nothing changed already reads the range 2.5–4.2 % wide on af_bella phrases (measured), so no rendering could pass a re-analysed 1 % range test. Re-analysed level stays within 0.25 %.
- **On the Mac:** 12 real af_bella phrases (two texts × neutral, raised and lowered targets) all pass. A test shows the check catches a target that did not reach the contour, and a wrong energy.
- **M5 done-check status:**
  - Met: WORLD targets within 1 % (as above), laugh synth silent at y = 0 (D125), A9's other parts (static).
  - Open: echo lag 0.45 ± 0.035 s capture-to-photon (the echo rig, the operator).

To change: the measurement of range in `check_a9_phrase` (re-analysis would need a tolerance above WORLD's 2.5–4.2 % floor, a spec change).

## D132. Recorded partners for the battery; the test run's crash at exit (recorded 2026-11-29T19:51:43Z)
- **`eval/recorded.py`** makes one reduced Seamless file into a PartnerSession for the internal-state battery (spec §5, "Recorded partners"). His face channels are on the agent's scale (D127) at 30 Hz. Head, gaze, voice and laugh-sound channels are held at baseline, as the spec states. Invalid frames read baseline. His words are normalised by the live ASR normaliser and placed at their end times.
  - Checked on a constructed file (test) and on one real train file: 80 s, 8 utterances, 16 face channels active.
  - The held-out (test) side downloads last, so the battery waits for it. Nothing here fits anything.
- **Correction to the last two CI reports:** ci15 and ci16 printed "426 / 431 passed" but `make ci` exited with an error. The test process died of SIGBUS during `exit()`, in sentencepiece's `absl::Flag` destructor, after every test had run.
  - It needs Kyutai (sentencepiece) and Kokoro's text pipeline in one process; the first test to load Kyutai arrived with ci15.
  - Fix (tests/conftest.py): with sentencepiece loaded, the test process leaves by `os._exit` with pytest's own exit status, skipping native static destructors. A failing test still exits 1.
  - No engine process loads both today. A live process that does will need the same exit.

To change: the exit in tests/conftest.py `pytest_unconfigure` (remove it if a later sentencepiece fixes its teardown).

## D133. M5: the agent's speech reaches the page, and OwnHeard comes from playback (recorded 2026-11-29T20:03:32Z)
- **`engine/output/speech_out.py`** sends a reply's audio to the page over a new `/speech` websocket, as spec §1.7 asks: 24-kHz int16 PCM in 100-ms chunks with a 12-byte header (id, chunk, last). A `{"stop": id}` message cuts a reply short.
- **`web/speech.js`** plays the chunks gaplessly in the page's own AudioContext and keeps no audio after it has played. It reports two things:
  - **"start":** when the context clock actually reaches the first sample, with the time since the first chunk arrived plus the device's output latency (lag_ms).
  - **"end":** with the seconds played.
- **OwnHeard (§1.3.1)** is made from those reports through `heard_at_playback`:
  - The page clock is never mapped onto the engine's. Start is the engine's send stamp plus lag_ms (loopback transit well under 1 ms).
  - Word end times are shifted to that start and truncated at the played length when cut short. A reply with no "start" report is heard as nothing.
- **Server:** `SpeechHub` in engine/boundary/server.py, with the same own-origin rule as the other sockets.
- **`tools/speech_loop_check.py`** runs it end to end in a headless, muted Chrome with a real af_bella reply:
  - start lag 86–93 ms (the page's 50-ms scheduling lead included);
  - all 16 words heard, not interrupted;
  - a reply stopped at 0.8 s heard as "Hello there", interrupted.
  - The viseme frames, timed from the reported start, read back through the own-face tracker as jaw 0.028 while speaking against 0.009 in silence. That is small but clear, and consistent with the 0.4 read-back gain of D121's JO 0.8 phase on fast, smaller mouth shapes.
- **Not yet:** the live tts process that joins Claude's chosen reply, the rendered phrase targets and this path (M6, with the Ω pool).

To change: the chunk size (CHUNK) or the page's scheduling lead (0.05 s in web/speech.js).

## D134. M3: the text fits and Λ, fitted on the train side downloaded so far (recorded 2026-11-29T20:27:48Z)
- **`engine.dyads.fit_text` on the about 16,000 train files present** (693,056 normalised utterances, 475 s): the 64-d projection keeps 58.9 % of MiniLM's variance. The words model has 26,095 words and 1.99 M trigrams, with perplexity 34.6 on seen text. Both are written under ~/affect-models/fitted/ (local, never committed).
- **New `engine/dyads/fit_lambda.py`** fits Λ (spec §3.2): ridge λ 5 from an utterance's e[64] to the listener's masked (V, A, T) read 0.5–5 s after its end, minus the 5 s before it began.
  - The read: calibrated to the agent's scale, then Π̃₀ with LP, CR and BU masked, the E-trouble instrument. It is made in the engine because the engine cannot import eval/.
  - Windows need half their frames valid.
- **Result:** 561,014 utterances, 602 listeners.
  - On 60 train listeners held aside, R² is 0.0017 / 0.0017 / 0.0015 (V / A / T). That is tiny but real: r ≈ 0.04 on about 56,000 utterances, about 10 standard errors.
  - Words alone predict little of a listener's face change, as expected. Λ's job is to rank utterances, which F16 tests on the held-out people with a sealed prediction once they have downloaded.
  - Peak memory 3.8 GB.
- **Not loaded by the engine yet.** All three are refitted when the train side is complete (`Lambda` stays an untrained stub until then).

To change: LAM, AFTER, BEFORE_S or MASK in engine/dyads/fit_lambda.py (the window and λ are the spec's).

## D135. F16 sealed before any held-out person is on this Mac (recorded 2026-11-29T20:36:53Z)
- **`eval/f16_lambda.py`** runs F16 (spec §5.1) on the test people of splits_v2.
  - **A wince:** the listener's masked V, by the E-trouble instrument of eval/events.py, averages ≥ 0.4 over 0.5–5 s after the utterance's end.
  - **Readout:** mean Λ_V on winced utterances minus mean Λ_V on the rest, with a 95 % interval from 2,000 bootstrap resamples of listeners (seed 0).
  - **Refusals:** it refuses to run before the test side has begun, or with a Λ that did not see every train file present. `fit_lambda` now writes how many train files it used.
- **Sealed prediction `F16.lambda.v1`:** the interval's lower bound is above 0. Its failure is F16 firing.
  - Registered at 2026-11-29T20:36:40Z, when 0 val or test files were on this Mac (counted in the same command).
  - Stored in the committed registry research/eval/registry/ (eval/registry.py: hash-chained log, immutable predictions, refuses late or changed ones), so git's history timestamps it too.
- **The registry and the run results are committed;** they hold no data, only the prediction, hashes and summary numbers.

To change: a revised prediction is a new test id (F16.lambda.v2); the registered one cannot change.

## D136. M3: q̂'s fit, s_lex's scale, and one laugh-onset reading for fit and battery (recorded 2026-11-29T20:47:45Z)
- **s_lex (lexical surprisal in [0, 1], spec §1.2 A_L, §1.5.5)** had no stated mapping from the words model's bits.
  - It is now the utterance's mean surprisal per word (end of sentence included) as its quantile among the train utterances. `fit_text` stores 1,001 quantile points with the words model.
  - This needs no free constant, and it is in the same quantile units as the gates' knots.
  - The engine's `Surprisal` reader stays a stub until the full fit. Wiring it will need his words rather than e[64], which is what the stub takes.
- **Laugh onsets moved into `engine/dyads/laughs.py`**, with their parameters in INNATE `qhat_target`: level 0.25, jaw band 3–7 Hz, jaw RMS ≥ 0.02, refractory 1 s, 4-s trace. q̂'s fit needs them, and the engine cannot import eval/.
  - The battery's E-laugh instrument (eval/events.py) calls the same function with its own constants (spec §5.0). The values are equal.
  - On 75 real files, all 349 onsets are identical to the old copy.
- **New `engine/dyads/fit_qhat.py`** fits q̂ over the five `qhat_form` inputs, computed on the recording with the listener's own last turn in the agent's place (spec §1.5.5). The target is a listener laugh onset 0.3–2.0 s after the utterance.
  - Form: monotone additive logistic, knots at each input's train quantiles.
  - Directions are fixed from half the train listeners; then the fit with each input's coefficients on its direction's side (bounds).
  - Sanity score on 10 % of listeners held aside: log loss and calibration error against the base rate.
  - F24 (the held-out calibration test) gets a sealed prediction before the test side arrives.

To change: the s_lex mapping in `KneserNey.s_lex` (engine/dyads/fit_text.py); the laugh parameters in `qhat_target` (engine/config/innate.py, then `make lock`).

## D137. The transfer stalled for hours on dead connections; a socket timeout (recorded 2026-11-30T07:12:29Z)
- **What happened:** the network on this Mac dropped for longer than the transfer's 19-minute retry window (around 2026-11-30 02:35Z).
  - 123 files failed with DNS errors; their outputs do not exist, so a restart retries them.
  - Worse, all eight workers then sat blocked from about 05:07Z until I found them at 07:11Z. `urllib.request.urlretrieve` has no timeout, so a connection that died mid-download never raised; it waited forever, and the retry wrapper never saw an error.
  - The same outage made one `uv run` fail before starting (it re-checks a pinned package URL), so the trial q̂ fit did not run.
- **Fix:** `SOCKET_TIMEOUT_S = 60` in engine/dyads/transfer.py. A read that stalls 60 s raises `socket.timeout`, an OSError, and goes through the existing retry with backoff.
  - The transfer was restarted at about 07:15Z. It is resumable: finished files are skipped, and failed ones are tried again.
  - Long runs now use `uv run --no-sync`, so a network blip cannot stop them from starting.
- **Lost:** about 4.5 hours of transfer time. No data was lost and nothing was half-written: outputs are renamed into place only when complete.

To change: SOCKET_TIMEOUT_S, RETRY_WAITS_S in engine/dyads/transfer.py.

## D138. The M3 fits go into the engine only when complete; full-train refits; the M3 data check (recorded 2026-11-30T07:52:18Z)
- **The train side is complete:** 20,270 files, which is the 20,356 planned minus the 86 empty releases (D118). The refits on all of it run in order: `fit_text` → `fit_lambda` → `fit_qhat` → `fit_signs`.
  - **Text:** 871,310 utterances, 64-d projection 58.7 %, 28,961 words.
  - **Λ:** 672,994 utterances, 696 listeners, held-aside R² 0.0018 / 0.0016 / 0.0017, peak 4.0 GB.
  - q̂ and the signs follow.
- **New `engine/learn/fitted.py` `install(L)`** fills a `Learned` from ~/affect-models/fitted/:
  - the encoder (new `MiniLMEncoder`: MiniLM + the frozen projection, in place of the hashed placeholder);
  - Λ's weights;
  - q̂'s knots, coefficients and directions (input order checked against `qhat_form`);
  - surprisal (`Surprisal` now holds the words model; the body passes his normalised words).
- **Refusal:** a fit is installed only when it records that it saw at least the planned train files minus the 86 empty ones; otherwise `PartialFit`.
  - `fit_text` now records this too. It is rerun once to add the record; on the same texts it gives the same result.
- **New `eval/m3_data_check.py`** (spec §3.1) counts the test people on this Mac and their valid hours into research/build/m3-data-check.md.
  - splits_v2 plans only 41 test people, so the spec's "≥ 50 people with ≥ 2 h" cannot be met. The check states the shortfall, and F22 uses all test people with ≥ 1 h, as the spec fixes.

To change: EMPTY_RELEASED in engine/learn/fitted.py; the topic-slot rule in `MiniLMEncoder.topic` (a stand-in until the population reader's topics).

## D139. Held-out round 1 on splits_v2 (F16 passed, F24 fired: q̂ disabled); the M3 pipeline moves to splits_v3 (recorded 2026-11-30T08:05:39Z)
- **Round 1, on splits_v2** (research/build/m3-heldout.md):
  - **F16.lambda.v1 passed:** wince-answered utterances get a higher Λ_V. Difference 0.00052, interval [0.00017, 0.00108].
  - **F24.qhat.calibration.v1 fired:** 6 of 10 reliability bins are outside their intervals; test listeners laugh less than train ones (1.04 % against 1.43 %), and q̂ barely ranks.
  - As the spec fixes, q̂ is installed **disabled** (= 0). `engine/learn/fitted.py` reads the pass/fail from the committed registry log, so it cannot be skipped. The scored runs now also write their observed numbers to research/eval/results/.
- **The split was wrong.** D76 (2026-11-25, before any scoring) fixed **splits_v3** as the harness split: people keyed by numeric ID, because one person can carry several IDs. The build spec's text still names splits_v2, and I followed the spec. On v2, 2 people are on both the train and test sides.
  - **Now:** one definition, `engine/dyads/loader.py SPLITS = splits_v3.json`, read by the transfer, every fit, the held-out tests and the counts. `person_of` keys people by numeric ID (P0049A → P0049).
  - Fits record their split, and `install` refuses a fit from another split. So the v2 fits on disk are no longer used.
  - The v3 transfer of the 10,592 missing files started at about 2026-11-30T08:05:39Z. v3 also has 50 test people against v2's 41; v2 had only 9 with at least 1 h.
- **Round 2 (v3) cannot be blind.** About 600 of v3's 970 test files were on this Mac first, most of them scored in round 1. Its predictions repeat round 1's under new test ids and will be reported as a replication.
  - Until round 2 is scored, q̂ stays disabled by round 1's F24.
- **The operator is asked to confirm** (research/questions.md): either splits_v3 per D76, or splits_v2 per the spec text.

To change: SPLITS in engine/dyads/loader.py (and `person_of` in engine/dyads/calibrate.py); F24_TESTS in engine/learn/fitted.py.

## D140. M3: the population word reader's fit (recorded 2026-11-30T08:15:37Z)
- **New `engine/dyads/fit_popreader.py`** fits `PopReader` (spec §3.2): (e[64], topic one-hot[16]) → 64 tanh → (V, A, T), MSE.
  - **Target:** the speaker's own masked (V, A, T) read, meaned over the 20 s after his utterance's end (the E-need instrument's read). The window needs half its frames valid.
  - **Training:** Adam, minibatches of 4,096. Early stopping on 10 % of train speakers held aside; the best held-aside epoch's weights are kept.
  - **Confidence head** (INNATE `reader_confidence_form`): log(var_pred / var_pop), fitted afterwards by Gaussian likelihood with the mean held fixed. The spec names MSE for the reader and a likelihood for its confidence; doing them in two stages keeps the mean exactly the MSE fit.
  - **Topic slot:** the encoder's rule.
- **Trial on 300 pairs** (writes nothing): 11,867 utterances, 34 s, 2.5 GB. Held-aside R² is slightly negative with only 4 held speakers, because each speaker's own level dominates.
- The fit on the complete splits_v3 train side follows the v3 transfer. The spec's fallback for a reader that fails is fixed before fitting: its target becomes max(speaker's later loads, listeners' response).

To change: WINDOW_S, epochs or the stopping rule in engine/dyads/fit_popreader.py.

## D141. F22 on recorded partners, sealed before any F22 readout existed (recorded 2026-11-30T08:24:16Z)
- **New `eval/f22_recorded.py`** runs F22 (spec §5.1, §5.5) on the held-out people, for the six capped channels Seamless carries (LP, CR, BI, BO, LD, JO). For each eligible test person it:
  1. **joins his interactions into one session** in file order (`eval/recorded.py person_session`). F22 needs sessions of at least 1 h because the governor needs minutes of his movement, and no single Seamless interaction is that long. This is a choice, stated here.
  2. **runs the engine** on it with the installed M3 fits and stores the partner-caused part r = y − ybar;
  3. **runs the injected delayed copy** (12 delays, 10–300 s) through the engine's net, worst over lags 0–300 s and the 2-s, 10-s and 1-min windows.
- **People:** ≥ 2 h if at least 50 have it, else everyone with ≥ 1 h, as the spec fixes. The shortfall is stated in the result.
- **Sealed prediction `F22.seamless.v1`:** every channel's worst slope / c_k ≤ 1.0, and ≤ 1 % of the counted routes' frames changed. It was registered before any F22 readout had ever been computed, so unlike round 2 of F16 and F24 it is blind.
- **The real run waits** for the splits_v3 test side and the v3 refits. The engine must run with the fits it will have.
- **Harness check** on one train person (20 minutes, untrained parts; not F22): engine 29 s, net and metric 7 s per channel. LP's injected copy was held to 0.75 c_k, with 0 counted frames changed.
- The other 14 capped channels need the operator's own M2 recordings (an Ask) and are not part of this test.

To change: the joining of interactions in `person_session` (for example with a gap between them); the people rule in `eligible`.

## D142. M3: L_d's fit, and the four rows it cannot fit from what this Mac holds (recorded 2026-11-30T08:33:40Z)
- **New `engine/dyads/fit_ld.py`** fits the listener display L_d (spec §1.5.5, §3.2) by ridge, on exactly the features the engine computes live:
  - **Features:** onehot of the 2-s bin since "his utterance ended" and since "session started", (x) (1, the population reader's V, A, T of his last utterance, Λ(his words)).
  - **Target:** the listener's channel on his own scale minus his 20-s pre-utterance mean, in 2-s bins over 0–20 s.
  - "Since his utterance" resets at his next utterance end, as live.
  - **λ** is chosen on the val side from {0.1, 1, 10, 100, 1000}.
  - **Memory:** normal equations are accumulated per conversation, so the up to ~5 M samples never sit in memory.
- **Fitted rows:** BI, BO, LD, LP, CR (FAUValue) and HP, TILT (head pose).
- **Held at 0, each a row the approved streams unlock but this Mac cannot fit:**
  - **VG:** the released gaze encodings' axes are not documented, so which column is vertical is unknown, and I will not guess.
  - **FR, EN:** voice features need the audio, which the transfer did not download (features only).
  - **RT:** "from the listener's next-turn word timing" needs a definition (which turn, which rate, at which bins) before it can be a target.
- **Runs after** the population reader is fitted on the complete splits_v3 train side. It refuses Λ or reader fits from another split or train side. Tests pass (2).

To change: FITTED_ROWS, HELD_ZERO, LAMBDAS, PRE_S in engine/dyads/fit_ld.py.

## D143. After the splits_v3 transfer, the M3 fits and held-out tests run on their own (recorded 2026-11-30T08:43:13Z)
- **New `tools/m3_pipeline.py`**, started at 2026-11-30T08:43:13Z, waits for the transfer process to exit. It then checks that every planned file is reduced or a known-empty release, and runs in order:
  1. text → Λ → population reader → q̂ → L_d → signs;
  2. the M3 data check;
  3. F16 and F24 **round 2** (registered just before their runs, under new ids);
  4. F22 (sealed blind, D141).
- It stops at the first failure. Everything goes to research/build/m3-pipeline.log (summary numbers only).
- **Round 2 of F16 and F24** (`*.v2`) has the same criteria as round 1. Each prediction's own statement says it is a replication, not blind, because about 600 of the 970 v3 test files were on this Mac first.
- `engine/learn/fitted.py` now uses each part's **most recent** scored F24 test, so round 2 on the refitted q̂ replaces round 1's verdict on the v2 fit.
- `install` also loads the population reader and L_d (row order checked against the engine's), each only after its inputs are installed.

To change: STEPS in tools/m3_pipeline.py.

## D144. Q40 answered: splits_v3 (recorded 2026-11-30T08:51:25Z)
- **The operator's answer of 2026-11-30:** keep the newer split. splits_v3 (D76) is the split for every M3 fit and held-out test, as built in D139.
  - The build spec's two mentions of splits_v2 are read as meaning splits_v3.
  - Round 1 on splits_v2 (research/build/m3-heldout.md) stays on record as run. It is not the final result: round 2 on splits_v3 (tools/m3_pipeline.py, D143) is.

To change: the operator; then SPLITS in engine/dyads/loader.py.

## D145. M3: the turn model's fit, and the definitions it fixes for the live turns module (recorded 2026-11-30T09:03:20Z)
- **New `engine/dyads/fit_turns.py`** fits p̂_end and the silence hazard h(t) (spec §1.5.6, §3.2): logistic with a small ridge, on the 64 inputs of INNATE `turn_model_form`. The spec leaves several definitions open; this fit fixes them, and the live turns module (not yet built) must compute the same:
  - **Silences:** gaps of ≥ 0.2 s in the union of both people's words. Each is read from both sides: p0 = him, p1 = the agent's place.
  - **Samples:** at 0.2 s into the silence, then every 0.5 s while it lasts.
  - **Syntactic completion:** the population words model's P(end of sentence | his last two words). It is learned from transcripts, with no rule, and computable live.
  - **qform_last:** the last utterance before the silence ends in "?". **qform_whose:** it was p1's own.
  - **AU columns:** the 17 action units Seamless carries, on each person's own scale; the other 6 of the innate 23 are 0.
  - **Head:** HP, YAW, TILT of both people.
  - **Gaze and voice:** 0, for the reasons of D142 (undocumented gaze axes, no audio).
  - **Targets:** p̂_end = the next speaker is not the last one; hazard = p1 starts within the next 0.5 s.
  - At most 2 M samples (conversations subsampled at random if more).
- **Trial on 300 conversations** (writes nothing): 100,032 samples, 44 s, 3.2 GB (mostly the words model's tables). Held-aside log loss beats the base rate for both: p̂_end 0.537 against 0.576, hazard 0.465 against 0.591.
- `install` loads the turn model (input names checked). The M3 pipeline now runs `fit_turns` after L_d. It was restarted to pick this up; it had only been waiting on the transfer.
- θ_end stays at its default 0.5 until its val fit (§1.5.6), which needs the measured pipeline latency of §1.8.

To change: SIL_MIN, FIRST, STEP, HORIZON, MAX_SAMPLES and the syntactic-completion definition in engine/dyads/fit_turns.py.

## D146. A label-lint allowlist entry for a measurement's closing phrases; the lint had failed on main (recorded 2026-11-30T09:57:27Z)
- **What happened:** `tools/mechanism_wt0_h4.py` (commit 1e6a7e3) holds the mechanism search's fixed GREET_CLOSE list (wt0-lists.md §2). It includes the closing phrase "take care", whose second word is in the label lint's stem table.
  - I committed it without running the lint, so main failed `make ci`'s lint step from 1e6a7e3 until this fix.
- **Fix:** `GREET_CLOSE` in tools/mechanism_wt0_h4.py is added to the lint's reviewed, path-scoped constant allowlist (`ALLOW_CONSTANTS` in tools/lint_labels.py), as `DENY_FIELDS` is.
  - The phrase only excludes utterances from an offline count. It is not an affect label and never reaches the engine.
  - I did not respell the word or move the list out of the scanned trees: that would only hide it from the lint.
- **Lesson:** every commit runs the lint first, as the earlier ticks' commits did.

To change: remove the entry from ALLOW_CONSTANTS (and drop the phrase from the count, which would then differ from the spec's list).

## D147. M3: θ_end's fit on val, with a provisional latency (recorded 2026-11-30T10:15:55Z)
- **New `engine/dyads/fit_theta_end.py`** chooses θ_end (spec §1.5.6) on the val side, from the agent's place at each of his silences:
  - **trigger:** the first turn-model sample with p̂_end ≥ θ, or the silence's end if none (frames after the end are not counterfactual);
  - **would-be onset:** trigger + L;
  - **objective:** the Wasserstein-1 distance between would-be onsets and recorded listeners' response onsets;
  - **constraint:** a false-start rate (his resumption after the would-be onset) no higher than θ = 0.5's.
- **L is provisional.** The full pipeline latency of §1.8 is measured live at M6. Week 0 kept only the warm-Claude p90 (3.38 s), not samples. So L is the spec's own budget, p50 2.2 s (r6 §6.5), stated as a budget, not a measurement. θ_end is also reported at the budget's p90 of 3.5 s, and it is refitted once M6 measures L.
- `install` sets `turns.theta_end` from a fit on the current split. `fit_turns` now builds its rows through one `row()`, which θ_end's fit shares. The M3 pipeline runs it after the turn model; it was restarted to pick this up and had only been waiting.

To change: L_BUDGET and THETAS in engine/dyads/fit_theta_end.py; after M6, the measured latency in place of the budget.

## D148. The gates' face readers are Π̃₀ at install; the plan for the gate fit (recorded 2026-11-30T10:24:08Z)
- **`install`** now sets `reader_his` and `reader_own` to Π̃₀ (spec §1.3: innate from day 1) on exactly their channels: his face without LP, CR, BU_L, RHY, BRE, and the own face without LP and CR. It then refreezes the gates' copies (fix G, D101: "the readers they were fitted with (Pi-tilde_0 at M3)"). Until now both were zero stubs, so V_his, V_own and D_τ were 0 in every run. Nightly replay (M8) retrains only the live readers, never the gates' copies.
- **The plan for g and g_o** (spec §1.5.4, §3.2), to run after the splits_v3 fits:
  - On each recorded conversation, the listener plays the agent's part. **V_own** reads her *recorded* face, not an engine render, so `eval/drive.run` (which reads the agent's own rendered face) is not the tool.
  - A recording runner drives `GateInputs` with his calibrated face and her recorded face, and the engine's body with his words as delivered and hers as OwnHeard. That gives 𝒟_p(N_L), Λ_V(delivered), Λ_V(own) and q_trace.
  - It samples g's 18 inputs at each of his smile and laugh onsets, against her return ratio. The smile-onset definition comes from spec §3.2 or is stated there before fitting.

To change: the reader initialisation in engine/learn/fitted.py `install`.

## D149. The design of the gate fit's recording runner and its target (recorded 2026-11-30T10:33:03Z; to be built next)
- **Smile onset** (spec §3.2's g target names "each speaker smile or laugh onset", but defines only the laugh onset): the laugh onset's rule without its jaw condition.
  - An upward crossing of E⁺ on his (LP + CR)/2 (E⁺ = x minus its 4-s trace, as the fast gear) past the same level 0.25, at most one per second.
  - Laugh onsets are those that also pass the 3–7 Hz jaw test.
  - **Onset size:** his max E⁺ over the next 1 s.
  - **Return:** her max E⁺ on (LP + CR)/2 over 0.3–1.5 s after the onset.
  - **Target:** return / size, scaled by m_ref = the 90th percentile of that ratio over all laugh onsets (spec).
- **Runner:** the engine's own functions on each recorded conversation, with the listener in the agent's place:
  - `GateInputs.fast` at 30 Hz, on his calibrated face and *her recorded* face as the own face;
  - the body's 2-Hz `tick`, fed his utterances, his words as delivered (word by word), her own words as OwnHeard, and V_F from his derived streams;
  - at each onset, `g_vector` and `go_vector` exactly as `Run.fast_step` builds them.
  - The cone, ledger, appraisal and free display are not run: the gates' inputs do not read them.
- **Cost control:**
  - each direction's delivered word prefixes are embedded in one batch and served from a cache;
  - directions are subsampled at random (seed 0) to the number the run budget allows. The gate has about 130 weights, and the count is stated.
- **Fit:** monotone additive, exp link, bounded least squares; directions from half the train people, then fixed (spec). g_o likewise, on its own target (spec §3.2: the listener's own (LP + CR)/2 over 3 s ÷ her median, clipped to [0, 1]).

To change: the smile-onset rule; the subsample size.

## D150. The gate fit's recording runner, built (recorded 2026-11-30T10:46:22Z)
- **New `engine/dyads/fit_gates.py collect`**, as designed in D149. It drives the engine's own `Run` with `GateInputs.fast` at 30 Hz (his read channels, her recorded own-read channels) and `Run.slow_tick` at 2 Hz (his utterances, his words as delivered, her turns as OwnHeard, V_F). It samples:
  - **g:** at each of his smile onsets, g_vector, his onset size and her return;
  - **g_o:** every 2 s, go_vector and its target.
- Samples go to ~/affect-models/fitted/gate_samples.npz: per-onset data, never committed.
- **Supporting changes:**
  - **New `engine/dyads/recording.py`:** a recorded person's 33 channels and transcript, moved out of eval/recorded.py so the engine can use it; eval imports it.
  - **`laughs.onsets`:** every E⁺ crossing with its jaw-test flag (D149). `laugh_onsets`, the battery's E-laugh instrument, is unchanged.
  - **`MiniLMEncoder`:** a text cache and a `prime(texts)` batch call, so a direction's delivered prefixes are embedded once.
- **Trial** with untrained parts, nothing written: 18 directions in 45 s, mostly computing all people's scales, and about 0.25 s per direction. Peak memory 4.0 GB. 116 onsets, 26 laughs, about 6.5 onsets per direction.
- **Planned run:** 3,000 directions (of about 20,500) once the splits_v3 fits exist, about 1–2 h. The gate fit itself (monotone additive, exp link, bounded least squares, m_ref) follows.

To change: --directions; GO_EVERY, RETURN_WIN, SIZE_S in engine/dyads/fit_gates.py.

## D151. The gate fit itself, and the gates in the M3 pipeline (recorded 2026-11-30T11:03:05Z)
- **`engine/dyads/fit_gates.py fit`** fits g and g_o in the engine's monotone additive form with the exp link (spec §1.5.4, §3.2):
  - knots at each input's train quantiles over the innate knot range;
  - directions from an unconstrained fit on half the train listeners, then fixed;
  - bounded least squares of exp(z) to the target, every coefficient of an input on its direction's side;
  - a sanity score on 10 % of listeners held aside (MSE against the constant).
- **Targets:**
  - **g:** her return over his onset size (D149), with m_ref = the 90th percentile of that ratio over laugh onsets, as spec §3.2 states. So g = clip(exp(z) / m_ref, 0, 1).
  - **g_o:** already in [0, 1] (m_ref 1).
- `install` loads both: knots, coefficients, directions, b0 and m_ref, with shapes checked against the engine's.
- **The M3 pipeline** now runs `fit_gates collect --directions 3000` and `fit_gates fit` after θ_end, so that collection runs with every splits_v3 fit installed. It was restarted to pick this up; it had only been waiting on the transfer.
- **Not here:** the spec's fallback for g if F15 fails (refit on V00 improvised alone, then only passing inputs). F15 needs a sealed held-out prediction first.

To change: --directions in tools/m3_pipeline.py; the fit's ridge and knot rule in engine/dyads/fit_gates.py.

## D152. F15's held-out part, sealed blind (recorded 2026-11-30T11:13:25Z)
- **New `eval/f15_gate.py`** runs F15's held-out part (spec §5.1; r7 §6.7) on the test people. g is evaluated at each of his smile and laugh onsets, from the engine's own gate inputs on the recording, with every splits_v3 fit installed and the fitted gate applied.
  - **E-trouble laughs:** the battery's E-misfortune laughs, i.e. his laugh within 3 s after an utterance of his that she answered with a wince (her masked V ≥ 0.4 over 0.5–5 s).
  - **Readouts**, each with a 95 % listener-bootstrap interval:
    - mean g at E-trouble laughs ÷ mean g at ordinary laughs;
    - Spearman(g, the listeners' return ratio) over all onsets.
- **Sealed prediction `F15.gate.v1`:** ratio < 0.5 and Spearman ≥ 0.2, the spec's criterion on point estimates.
  - Registered at 2026-11-30T11:12:54Z, before any F15 readout had ever been computed: blind.
  - On test, E-trouble laughs will be few (about 2 % of utterances are troubles), so the ratio's interval will be wide. That is reported with it.
- **Pipeline:** F15 runs after F22. The gate runner's rows now carry each onset's time, which F15 needs to tell trouble laughs from ordinary ones. The pipeline was restarted to pick this up; it is still waiting on the transfer (10,310 of 10,592).
- **If F15 fails:** the spec's fallback (refit g on V00 improvised alone, then keep only passing inputs) is not built yet.

To change: a revised prediction is a new test id (F15.gate.v2).

## D153. The pipeline's log was detached by a git stash; the pipeline resumed, and the log is no longer tracked (recorded 2026-11-30T11:42:57Z)
- **What happened:** at the start of this tick I stashed the tracked, open pipeline log to pull, then popped it.
  - Restoring rewrote the file under a new inode. The running pipeline and its child kept writing to the old, unlinked one (confirmed with lsof).
  - Λ's summary line went there and is lost from view. The fits themselves were unaffected: text and Λ are complete on disk, splits_v3, 21,490 of 21,528 train files (the rest are empty releases).
- **Fix:**
  - The pipeline was stopped during the population reader's fit (a few minutes lost) and resumed with a new `--from` option at that step.
  - The log is removed from git (`git rm --cached`, .gitignore), so no git operation touches it while it is open.
  - A summary of every step is committed once the pipeline finishes.
  - Λ's held-aside R² will be recomputed for that summary.
- **Lesson:** never stash, check out or commit a file a running process writes to.

To change: nothing to reverse; `--from` in tools/m3_pipeline.py.

## D154. Q41 answered: the voice-activity files are opened, as timing numbers only; "train decides, test replicates" accepted (recorded 2026-11-30T12:11:47Z)
- **The operator's answers of 2026-11-30:**
  - Allow the voice-activity files (timing numbers only, no audio, no labels, never committed); change rule A13 and the loader's allowed list accordingly.
  - For the mechanism measurements, accept "train decides, test replicates", with predictions sealed before any run.
- **Built:**
  - **Spec row A13** now reads: "VAD (`metadata/vad`) opened as timing numbers only, every row holding only `start` and `end` (operator, Q41, D154); the denylist names never opened". The denylist is unchanged.
  - **`engine/dyads/loader.py`:** `metadata/vad` is on `ALLOW_FIELDS`. A new `load_vad` refuses any row with a key other than start and end, or a non-numeric value. So "timing numbers only" is enforced on every file, not assumed. Its test covers both refusals and the denylist.
  - A sample file was inspected first: two rows, keys {start, end}, floats only.
  - **New `engine/dyads/fetch_vad.py`** fetches every planned file's VAD, validates it, and stores it as compact JSON next to its reduced features under the git-ignored research/data/. It is resumable, with retries, a 60-s socket timeout and disk checks. Started at 2026-11-30T12:11:47Z, about 23 MB.
- **For the mechanism measurements:**
  - Under amendment WT's table, "allow VAD" makes **VAD with words the primary speech timing**, with WT reported beside it.
  - "Train decides, test replicates" is now the operator's standing choice for all four hand-offs.
  - Each still seals its predictions before any run on real targets.

To change: the operator; then ALLOW_FIELDS and spec row A13.

## D155. Operator decision: MiniCPM-o 4.5 as the full-duplex interaction layer; Principle 7 reworded; a training package (recorded 2026-11-30T12:22:53Z)
**The operator's decision of 2026-11-30, in seven points, recorded verbatim in substance:**
1. **MiniCPM-o 4.5** (openbmb, Apache-2.0; SigLip2 + Whisper-medium + CosyVoice2 + Qwen3-8B) is the engine's full-duplex interaction layer: listen, watch and speak at once, covering turn-taking, backchannels, interruptions and the scene.
   - It runs locally through llama.cpp-omni (tc-mb/llama.cpp-omni) at 4-bit GGUF, English only.
   - Claude stays for content depth and memory. How the two share the work is for research/mechanism/, not hand-written rules.
2. **The engine's own face reading stays** and feeds the internal state. The state couples into MiniCPM-o's internals (Qwen3-8B hidden states), never through prompt text. The design comes from research/mechanism/.
   - **Until then:** plumbing only, to read and write hidden states during streaming.
3. **Measure first** whether it runs with the engine on this Mac:
   - **Limits:** total peak memory ≤ 12 GB (engine + MiniCPM-o); disk within the 40 GB cap and the 26 GB floor.
   - **What to report:** first-response latency, turn-taking latency, backchannel behaviour, CPU/GPU load, and a sustained run on battery and on mains.
   - **If it does not fit:** a smaller quantisation; then Moshi (MLX), reporting both.
   - **Benchmark:** turn-taking and interruption with Full-Duplex-Bench or FD-Bench, exactly as published.
4. **Voice:** MiniCPM-o speaks through CosyVoice2, and the target is af_bella. Check whether it takes a reference voice; if not, list the options in questions.md, undecided.
5. **Principle 7** now reads (brief.md): webcam and microphone data never leave this Mac *automatically*; the operator may himself upload public data and his own recordings to a training cloud, with any segment that shows or voices another person removed first.
6. **A self-contained training package** in the repo, for a GPU cloud the operator sets up himself:
   - data preparation from Seamless features and his recordings, with the other-person filter;
   - the adapter/LoRA script for MiniCPM-o 4.5, including the coupling adapter once designed;
   - configs, expected hardware (one 80 GB GPU, or QLoRA on 24 GB), and run instructions;
   - no data, recordings or weights in git.
7. **Open question (Q42):** should its video see faces, or should faces be masked? Undecided.

**Checked before planning:**
- **Model and GGUF repos:** openbmb/MiniCPM-o-4_5 and openbmb/MiniCPM-o-4_5-gguf exist (Apache-2.0, updated 2026-11-09).
  - The 4-bit set: Q4_K_M 5.03 GB, plus audio 0.66, vision 1.10, TTS 1.17 and token2wav about 0.9, so about 8.9 GB on disk.
  - Room under the limits: 15.8 GB (engine use 10.2 GB).
- **tc-mb/llama.cpp-omni** exists (MIT, pushed 2026-11-30).

**Order:**
- The download can proceed now (I/O only).
- The build and every memory, latency and benchmark measurement wait until the M3 pipeline finishes, since its fits use about 4 GB and the 16-GB Mac cannot host both.
- **Noted for the operator, not decided:** the decision sits in tension with the wording of Principles 4 and 10 (research/questions.md).

To change: the operator.

## D156. The af_bella voice through MiniCPM-o: CosyVoice2 takes a reference voice (recorded 2026-11-30T12:23:28Z)
- **The check (operator point 4, D155):** llama.cpp-omni's README says initialisation "configures simplex/duplex mode along with reference audio (for voice cloning)" and offers `--ref-audio <path>`. The reference audio becomes the audio system prompt.
- **So no options are needed in questions.md.** Plan:
  - render a reference clip in af_bella with the engine's own Kokoro pipeline (engine/output/tts.py, D116);
  - pass it as MiniCPM-o's reference voice;
  - write an Ask for the operator to listen to MiniCPM-o's af_bella beside Kokoro's own, since the clone is an approximation.
- **Also from the README:** in duplex mode the model decides whether to speak at 1 Hz. The turn-taking measurement reports this as a property of the layer.
- **Download started** at 2026-11-30T12:23:28Z: openbmb/MiniCPM-o-4_5-gguf at revision 47eeee5b, the Q4_K_M set (about 8.9 GB) into ~/affect-models/minicpm_o_4_5_gguf. Its files go into models.lock (A17) when it completes.

To change: the reference clip (its text, or another af_bella rendering).

## D157. llama.cpp-omni built for the MiniCPM-o measurement; θ_end fitted (recorded 2026-11-30T12:34:57Z)
- **cmake 4.5.1** installed with Homebrew; Xcode command-line tools and Apple clang 21 were already present.
- **llama.cpp-omni** (tc-mb, MIT) cloned at commit 7bee4334 into ~/affect-models/runtime/llama.cpp-omni. That is inside the engine's disk cap and outside git.
  - The CMake files were read first for configure- and build-time downloads: llguidance (off by default), KleidiAI (off by default), and the web-UI asset script (switched off).
  - Configured `-DLLAMA_BUILD_UI=OFF -DLLAMA_BUILD_TESTS=OFF -DLLAMA_BUILD_EXAMPLES=OFF -DLLAMA_CURL=OFF`, Metal on (the macOS default). Built `llama-omni-server` and `llama-omni-cli` only: 85 s, 0.46 GB, 96 MB.
  - The CLI runs. No model has been loaded yet: that takes about 9 GB, and waits for the M3 pipeline to finish so the operator's memory limits hold.
- **θ_end (D147),** on 37,496 val silences: 0.5 at both the provisional L = 2.2 s and 3.5 s.
  - Lower thresholds would bring replies earlier but exceed θ = 0.5's false-start rate (0.36 % at 2.2 s), so the constraint binds.
  - The would-be replies are still about 2.1 s later than recorded listeners' (Wasserstein-1 2.08 s). That is mostly the latency itself, which M6 measures for real.
  - With MiniCPM-o now the turn-taking layer (D155), this fit may be superseded. That is for research/mechanism/.

To change: the clone commit or build flags; θ_end after M6 measures L.

## D158. Hidden-state plumbing for MiniCPM-o: read after each decode, write a control vector before the next (recorded 2026-11-30T12:44:03Z)
- **Operator point 2 (D155):** until a coupling design arrives, build the plumbing only.
- **Engine side: `engine/interaction/omni_bridge.py`.**
  - A Unix-domain socket the engine listens on: local only, mode 0600.
  - `latest()` returns the last hidden state and its position. `write(il_start, il_end, vectors)` sends a per-layer control vector; None clears it.
  - Framed little-endian binary; float vectors only, never text (D155: "never through prompt text").
  - Tested against a stand-in runtime (2 tests).
- **Runtime side: `engine/interaction/omni_bridge.patch`** against llama.cpp-omni 7bee4334, applied to the clone and built.
  - New `tools/omni/affect_bridge.{h,cpp}`, inert unless the environment variable AFFECT_BRIDGE names the socket.
  - **Publish:** after each language-model decode that reads hidden states (`prefill_emb_with_hidden`, `eval_tokens_with_hidden`), the last token's hidden vector (n_embd floats) goes to the engine.
  - **Apply:** before each of the five language-model decode sites, any whole control-vector frame is read without blocking and applied with llama.cpp's `llama_set_adapter_cvec`, which adds per-layer vectors to the residual stream. The last frame wins.
  - The speech model's decode (`ctx_tts_llama`) is untouched: the coupling targets Qwen3-8B (D155).
- **Not yet tested end to end with the real model.** Loading it needs about 9 GB, which waits until the M3 pipeline finishes.
- **No coupling content:** what to write, at which layers and when, is the research/mechanism/ design.

To change: the frame format (both ends); the hook sites in the patch.

## D159. The M3 pipeline's fits on splits_v3; F16 does not replicate; a Finder file stopped the pipeline (recorded 2026-11-30T13:12:03Z)
- **Fits on the full splits_v3 train side** (21,490 files), all in research/build/m3-fits-v3.md once the pipeline finishes:
  - **gates:** 3,000 directions, 22,704 onsets. g does **not** beat a constant on held-aside listeners (MSE 0.1685 against 0.1678). g_o barely does (0.1076 against 0.1077). m_ref 0.759.
  - **signs:** the same 4 positive smile-channel pairs.
  - **data check:** all 50 test people present, but only 6 with ≥ 2 h and 10 with ≥ 1 h (51.1 valid hours, median 0.77 h). The spec's 50-with-2-h is not met on splits_v3 either. F22 uses the 10 with ≥ 1 h, as the spec fixes.
- **F16 round 2 (`F16.lambda.v2`, a replication, registered before its run): fails.**
  - Difference −0.00022, interval [−0.00067, +0.00047], on 1,423 winced and 29,477 other utterances from 45 listeners.
  - Round 1's small pass on splits_v2 (+0.00052, [0.00017, 0.00108]) does not replicate on the corrected split with refitted parts. Λ does not rank wince-answered utterances higher on new people.
- **The stop:** a `.DS_Store` file, which macOS Finder writes when a folder is opened, appeared in the MiniLM folder. `embed.load` checks every file in that folder against models.lock (A17) and refused it.
  - A17 worked as designed, but the file is folder metadata the encoder never loads. `embed.load` and the Whisper loader now skip files named exactly `.DS_Store`; every file a model can load is still checked. The existing ones were deleted.
  - F16's first round-2 run had read the test faces (the wince flags) but computed no Λ prediction and scored nothing before it stopped. The rerun is the only scored run.
- **The pipeline resumed** at F16 with `--from`. F24 round 2, F22 and F15 follow.

To change: the .DS_Store exclusion in engine/boundary/embed.py and engine/boundary/asr/utterance.py.

## D160. F24 round 2 passes, so q̂ is enabled again; F22's first run crashed before any readout (recorded 2026-11-30T13:23:49Z)
- **F24 round 2 (`F24.qhat.calibration.v2`, a replication on splits_v3 with the refitted q̂): passed.**
  - 1 of 10 reliability bins outside its interval (at most 1 allowed). Expected calibration error 0.0028, below the train base-rate constant's 0.0041.
  - 34,900 test utterances; laugh rate 1.34 % against train's 1.52 %.
  - The engine uses each part's most recent F24 round (D143), so the refitted q̂ is **enabled**. Round 1's verdict was on the splits_v2 fit.
- **F22's first run crashed before computing anything.** `eval/drive.run` deep-copies the learned parts, and the new `MiniLMEncoder` holds a module reference, which cannot be copied.
  - Its sealed start record (13:14:10Z) exists, but no readout was computed or seen. The rerun (13:22:29Z) is the only scored run, so F22 stays blind.
- **Fix:** `MiniLMEncoder` and the words-model `Surprisal` are frozen and read-only, so copies of the learned parts now share them (`__deepcopy__` returns the object). That also avoids copying the sentence model and 2.6 M trigrams per run. Tested.
- The install test that asserted q̂ disabled now asserts what the latest round decides.

To change: the latest-round rule in engine/learn/fitted.py (`f24_failed`).

## D161. MiniCPM-o withdrawn; a small real-time timing model beside the conversation instead (recorded 2026-11-30T15:38:50Z)

**Operator decision of 2026-12-01.** It reverses D155's interaction-layer part, and with it D156–D158 and the coupling pretest's stages C–E.

- **Why:** OpenBMB's own documentation says M1, M2 and M3 chips cannot run real-time duplex streaming (minimum M4 Pro, 36 GB). The operator will not run the layer on a cloud GPU and will not replace this Mac. Everything that runs during a conversation runs on this M1 Pro with 16 GB.
- **Removed from disk:**
  - ~/affect-models/minicpm_o_4_5_gguf (8.3 GB);
  - ~/affect-models/runtime/llama.cpp-omni (321 MB);
  - the Kokoro test stimuli in ~/affect-models/runtime/omni_inputs (2.3 MB).

  Free disk went from 38 to 48 GB.
- **Removed from the code** (git history keeps them):
  - engine/interaction/ (the hidden-state bridge and its llama.cpp patch);
  - tools/omni_measure.py and tools/omni_inputs.py, and their tests;
  - the 10 MiniCPM-o entries in engine/config/models.lock and its download pin.

  INTERACTION_MODELS is now empty until a timing model is locked.
- **Kept as history:**
  - D155–D158;
  - the coupling pretest's sealed rows (M.couple_pre.*.v1, .v2) and protocol files, unscored;
  - its stage-A human ranges.
- **Stays:** Principle 7's clarification from D155 (the operator may upload public data and his own recordings to a cloud he chooses, with other people removed first; nothing leaves automatically). brief.md is unchanged.
- **Closed as moot:** Q42, Q43, Q44, the search session's D3 (research/mechanism/report.md, which this loop does not edit), and the note on Principles 4 and 10.
- **Conversation structure:** Kyutai streaming STT, Claude for content and memory, Kokoro (af_bella) for the voice, and the engine for the face and internal state. Full-duplex behaviour (backchannels, turn-taking, interruptions, overlap) comes from a small learned timing model that runs in real time on this Mac, not from hand-written rules. How the engine's state drives it is for research/mechanism/.
- **Next:** measure VAP (Voice Activity Projection, Ekstedt and Skantze), as released, on this Mac:
  - real-time factor;
  - latency;
  - peak memory with the engine (≤ 12 GB in total);
  - its published turn-taking evaluation, exactly as published.

  Then measure any stronger published model of similar size the same way.
- **Training package:** cut to the Seamless data preparation and the other-person filter (training/README.md).

**To change:** a new operator decision. Re-adopting MiniCPM-o would mean re-downloading its GGUF set at the pinned revision and restoring the removed code from git history (commit before this one).

## D162. F22 fires on recorded partners: a slow delayed copy gets past the safety net on 5 of 6 channels (recorded 2026-11-30T16:25:33Z)

**Result:** F22.seamless.v1, sealed blind before its run, scored at 2026-11-30T16:16:04Z on 10 test people (24.3 h). A gain-1 copy of his channel delayed 10–300 s and injected after assembly renders above the per-expression ceiling c_k on 5 of the 6 Seamless face channels:
- LD 4.64 c_k, JO 3.68, BO 1.95, BI 1.34, CR 1.09;
- LP stays under, at 0.89.

The safety net changes no frame of the counted routes (0.0 %). **F22 is a falsifier (spec §5.1). It has fired:** the claim that the governor and ledger bound an uncounted slow mirror of his face fails on recorded partners.

**What is not done:**
- No threshold, ceiling or governor constant is changed. Spec §3.2's disable-on-failure rule covers fitted parts, not the safety net, and changing the net is a design question.
- No live session uses the agent's face from these channels until this is answered. M7's F22 live monitor stays as specified.

**What runs:** an unscored diagnostic rerun (`eval/f22_recorded.py run --diagnose`, about 2.4 h). It writes the worst slope per window × delay and each person's worst to research/eval/results/F22.seamless.v1.diagnostic.json, so the failure can be located. The result goes to research/build/m3-heldout.md and to the search session, which owns the core's design (research/mechanism/).

**To change:** the safety net's design (design-scaled-safety-net.md) is the place, by a new decision. A fix would be tested as F22 v2, sealed before its run.

## D163. F15 fails on the corrected split; the gate's fixed fallback runs (recorded 2026-11-30T16:32:26Z)

**Result:** F15.gate.v1, sealed blind before any readout, failed on the splits_v3 test side (44 listeners, 5,991 onsets, 28 E-trouble laughs):
- the trouble-to-ordinary ratio of g is 0.93 [0.90, 0.98] (criterion < 0.5);
- the Spearman correlation with the listeners' return ratio is 0.035 [−0.019, 0.084] (criterion ≥ 0.2).

**What follows, by the spec's fallbacks fixed before fitting** (§3.2, r7 §6.7):
1. g is refitted on V00 improvised alone and retested under a newly sealed id (F15.gate.v2), with the same criterion, sealed before that run.
2. If that also fails, only passing inputs are kept, and the context-free remainder goes to the operator.

**Until a gate passes,** the failed fit is not used. What the engine does with g in the meantime follows the spec's disable rule: its context-free constant.

**Caveat:** 28 trouble laughs is a small set. The interval on clause 1 is narrow only because ordinary laughs dominate the mean.

**To change:** the fallback order is the spec's (r7 §6.7). Changing it is the operator's decision.

## D164. The Mac's first priority is the agent's 3D face; the held-out programme pauses (recorded 2026-11-30T16:41:05Z)

**Operator decision of 2026-12-01.**

**1. Priority.**
- The agent's 3D face comes first.
- The held-out test programme (the F15 fallback, F22 diagnosis runs, further M3 rounds) pauses until the core mechanism from research/mechanism/ is chosen, because the learned parts it tests will change.
- What is recorded stays.
- **Stopped at 16:39Z:**
  - **F15.gate.v2:** sealed at 16:33:05Z, started at 16:33:25Z, stopped before any readout. Its run token stays in the registry, unscored, and is never scored.
  - **The unscored F22 diagnostic.**

  Neither is needed by a hand-off the mechanism session is waiting on.
- **State left behind:** the installed gate file is the improvised refit. The failed all-strata fit is kept as gates_all_v3.npz.

**2. Visual identity (Principle 8, Q2): approved.**
- The look comes from two AI-generated reference images the operator saved at assets/face-reference/. They depict no real person.
- **Taken:** the face, long platinum-blonde hair, light eyes, hoop earrings, and the dark, warm overall tone.
- **Not taken:** the school uniform, tie, robe, house crest or any other franchise element. The background people in both images are not used.
- **Required:** the avatar must clearly read as an adult woman.
- assets/ is in .gitignore. The images and every avatar file built from them stay on this Mac.

**3. Method.**
- A published one-shot head-avatar method, used as released, starting with LAM (arXiv 2502.17796).
- Newer methods of the same kind are surveyed and chosen by measurement.
- Reconstruction may run on a cloud GPU the operator sets up. Rendering and animation run live on this Mac.

**4. The live face must:**
- render in the existing browser page at ≥ 30 fps, within the ≤ 60 ms engine-to-display budget;
- be driven by the engine's RenderFrame (52 ARKit blendshapes, head pose, eyes, blink, visemes). Any ARKit-to-FLAME mapping is published, its source stated, and listed in INNATE.lock as innate boundary code;
- still be readable by the own-face reading (FaceLandmarker on the canvas at 10 Hz), with tracking reported;
- keep the whole stack at ≤ 12 GB peak;
- keep the hair and neck believable at the engine's head poses.

**5. Report:** the methods compared, the choice and why, fps, latency, memory, own-face tracking, and screenshots.

**To change:** a new operator decision. The paused tests resume from their sealed ids (F15.gate.v2 would be re-sealed as v3, since v2's run token exists).

## D165. Her avatar is the agent's face in the page (recorded 2026-11-30T18:08:43Z)

**What:**
- **The avatar:** LAM's one-shot reconstruction of the operator's approved reference (REF.png, its frontal view), exported on his GPU machine with training/face_lam.
- **On this Mac:** installed by tools/install_avatar.py at ~/affect-models/avatars/front.zip (sha256 214f43c6… in models.lock; never in git), and made the page's default through engine/config/avatar.txt.
- **Rendering:** the released WebGL renderer, driven only by RenderFrame:
  - the authors' ARKit-to-FLAME mapping (INNATE.lock face_arkit_to_flame);
  - our neck split (face_head_split);
  - no canned clips.

**Measured** (research/build/face-avatar.md):
- 60 fps;
- engine → drawn 10.2 / 17.6 / 18.2 ms at p50 / p95 / p99;
- Chrome 1.35 GB, about 8.9 GB with the whole stack;
- the own-face tracker finds her every time.

**Open:**
- **Adult appearance:** the operator judges whether she clearly reads as an adult (D164).
- **Edges:** the hair-edge colour fringe from the reference's cut-out.
- **Weak own-face reading:** frowns, brow lowering, eye widening and cheek squint barely register (P3).
- **Live use:** the copy-ceiling channels stay off live until Q48(a) is answered (D162).

**To change:** run training/face_lam on a new reference and install its zip; or set AFFECT_AVATAR, or edit engine/config/avatar.txt, to switch back (lam_sample_p2-1.zip is the sample).

## D166. The face is rebuilt with CAP4D from many references; first findings (recorded 2026-11-30T18:14:41Z)

**Operator instruction of 2026-12-01, as the build loop states it:** CAP4D with many reference images (assets/face-reference/ and views/). It covers:
- cleaning and filtering the references;
- checking CAP4D's code, weights and licence;
- a one-command GPU job (Ampere or Hopper, log, ALL_DONE);
- published likeness metrics;
- the renderer fixes.

It follows the six-view LAM rebuild asked the same day, after LAM's one-image avatar did not look like REF.

**Found:**
- CAP4D is CC BY-NC 4.0 and needs a FLAME account.
- It tracks custom images with Pixel3DMM.
- Its MMDM is a 3.6 GB checkpoint, and generation takes hours on a GPU with more than 64 GB of RAM.
- Its avatar format (GaussianAvatars) does not plug into the live LAM renderer.

**Q49** asks the operator about the licence, the FLAME account, the route (CAP4D's views fit to LAM's format, recommended; or CAP4D's own avatar live), and where the many references are.

**To change:** the operator's answers to Q49.

## D167. UIKA replaces CAP4D for the face; the live renderer stays (recorded 2026-11-30T18:35:03Z)

**Operator answers to Q49 (2026-12-01):**
- **Method:** UIKA (MIT), with CAP4D as the fallback.
- **Licence:** CAP4D's non-commercial terms are acceptable.
- **FLAME:** the operator registers and enters the credentials himself.
- **Route:** keep the live renderer and convert into its format.
- **Images:** 23 reference views in assets/face-reference/views/, to be scored against front_neutral with ArcFace, outliers dropped.

**Found:**
- UIKA's Gaussians come from 384 × 384 UV maps, so it does not drive LAM's renderer directly.
- A conversion builds an ARKit-rigged mesh on UIKA's Gaussians from the authors' template (research/build/face-avatar.md).
- Q50 tells the operator where FLAME and DINOv3 are needed.

**To change:** a new operator decision. The fallback is CAP4D, or UIKA's own renderer, which would need a new browser renderer.

## D168. Q48 answered: typed routes guard the face first; M6 runs with stored embeddings (recorded 2026-11-30T18:42:32Z)

**Operator answers of 2026-12-01:**

**(a) F22's slow copy.** Typed routes become the first line of defence: no route from his face to the agent's face may exist outside the listed ones. It is enforced by:
- the existing type checks, extended;
- a check that only the shadow run calls the output assembly;
- a CI test that must fail when an unlisted route is planted.

The governor and ledger stay as the second line. **F22's late engagement on some real people (results/f22-diagnosis.md) is recorded as a known limit of the net.** The live face's ceiling channels stay off (D162) until the typed-route guard is built and its CI test passes.

**(b) M6** (research/mechanism/to-test/state-uptake.md) may run on this Mac in gaps of the face work, at ≤ 6 GB.

**(c) The turn model's frame embeddings** of Seamless audio may be stored here (about 20 GB, within the 26-GB floor and 40-GB cap), never committed or uploaded.

**(d) ε_T:** not now. The search session first shows the cost of each value.

**To change:** a new operator decision.

## D169. The UIKA face job is packaged (recorded 2026-11-30T19:07:04Z)

**What:** training/face_uika plus tools/face/pack_face_job.sh, for one Ampere or Hopper GPU.

**setup.sh:**
- UIKA at c539f41d with CUDA 11.8, as its README specifies;
- LAM at 33957364 with CUDA 12.1, with the operator's three fixes from his LAM run folded in;
- the FLAME download from his credentials, used only for that download, if the files are not placed by hand.

**run.sh**, one command with run.log and ALL_DONE:
1. UIKA on all 25 references, with the canonical Gaussians exported;
2. the ARKit rig: the authors' export on the mean FLAME head;
3. the conversion, tested on the Mac;
4. leave-one-out likeness over REF's views, for the UIKA avatar and the current LAM avatar: each view tracked by LAM's tracker, then both avatars rendered at its camera and pose;
5. the metrics, with UIKA's published evaluate.py (PSNR, SSIM, LPIPS, CSIM with ArcFace, AED, APD, AKD).

**Estimates:** setup 50–70 min; run 35–45 min; GPU memory fits an A40's 48 GB, with the peak logged.

**Choice made here:** each render is resized to its tracked ground truth's size before scoring.

**Untested:** everything except the converter (no CUDA on the Mac).

**To change:** edit training/face_uika and repack.

## D170. Her UIKA avatar is the live face, converted by topology (recorded 2026-11-30T20:28:46Z)

**What:**
- **Source:** the operator's RunPod export of UIKA (vR inputs), with its surface binding.
- **Conversion:** exactly into LAM's renderer format. The LAM rig's first 5,023 vertices are FLAME's own, so each Gaussian takes the authors' ARKit rig at its own triangle and barycentric point, with UIKA's surface within 1.5 mm of her LAM rig.
- **Installed** as her_uika_lam.zip and made the default.
- **Measured:**
  - 60 fps; engine → drawn 18.0 / 28.0 ms at p50 / p99, under background load;
  - Chrome 2.39 GB, about 9.9 GB with the stack;
  - stronger own-face reading than the LAM avatar: LP 0.8 → 0.49, brow lowering read 0.39.
- **Kept:** the previous LAM avatar, front.zip, stays installed as the fallback.

**To change:** set engine/config/avatar.txt (or AFFECT_AVATAR) to front.zip; or convert another UIKA export with tools/face/uika_to_lam.py --avatar-npz.

## D171. Preventing copying is not a goal; the anti-copy machinery stops being a requirement (operator, 2026-12-01; recorded 2026-12-01T06:58:45Z)

**What:**
- Mirroring may emerge and is not stopped.
- No longer requirements:
  - the copy ledger;
  - the per-expression copy ceilings c_k;
  - the route budgets (T/H/R, the KL caps / ε_T) as copy guards;
  - the scaled safety net (governor revision 2, the evidence floor);
  - the F22 falsifier and its diagnosis.
- Kept: innate physical limits of the face and voice.
- In Q18's rule, "copying never an attractor" is dropped. The rest stands unless the mechanism session replaces it.
- The old records (D104, Q35, F22.seamless.v1, the safety-net design) stay as history.

**Stopped now** (measurements whose only purpose was copy prevention):
- the F22 diagnosis hand-off (to-test/f22-diagnosis.md);
- the F22 falsifier runs (eval/f22_recorded.py, eval/f22_delayed_copy.py);
- BC1, the ε_T cost measurement (to-test/epsilon-cost.md), together with its question Q51.

M6 (state uptake) is not a copy guard and continues.

**To remove in the coming ticks, each with its tests.** The engine runs unchanged until then:
1. **engine/shadow:** the governor and ledger leave the output path. Rendered = the factual output within the innate physical limits (one-sided channels clipped, the muscle filter). The shadow run stays as long as anything else uses it (the factual/shadow split also serves Principle 6's old F→T firewall; see D172).
2. **engine/config/innate.py:** the copy ceilings c_k and the ledger's constants. The physical limits stay.
3. **engine/invariants/asserts.py:** A3, A4 and A4g (the ledger and governor checks). A9 (the laugh synth) stays.
4. **eval/:** the F22 harnesses, plus the parts of lesions, switches, dry_run and mirror that exist for the net.
5. **tests:** test_governor, test_ledger_injected, test_ledger_regression and test_ledger_30hz, and the net cases in test_eval_harnesses and test_shadow.
6. **research/build/spec.md:** the sections stating the net, the ledger and F22 as requirements are marked superseded by D171.

## D172. Principle 6 rewritten: social bonding is a satiable need whose satisfiers are learned from (operator, 2026-12-01; recorded 2026-12-01T06:58:45Z)

**What:**
- brief.md's Principle 6 now carries the operator's wording.
- Social bonding is one of the satiable homeostatic needs. The partner's affiliative signals (smiles, laughter, warmth in voice and words, attention) satisfy it and are learned from by living.
- It satiates, so nothing maximises his expressions, and nothing optimises his face, smile count or engagement as an objective.
- **Replaces:** "the user's expressions are evidence only, never reward" (the brief's old Principle 6 and the loop rules' wording).

**Where it changes specs and code** (the details: research/mechanism/results/operator-decisions-2026-12-01.md):
- **The mechanism search's constraints are built on the old rule:**
  - K4 ("learning and scoring never read his face", citing Principle 6) and K4b ("conditioned on, never optimised or learned from");
  - and from them, the two-sector body (B_T learns only from words, own acts and time; B_F felt but never teaching).
  These are the search session's to revise. A bond need, satiated by his affiliative signals, now has to be learned from his face and voice.
- **Engine:**
  - the A5 invariant and the factual/shadow T-field comparison enforce that nothing his face moves reaches the learning (T) state, so they become a design question, not a requirement;
  - the drive set (E, A, V, K, P, I) has no bond need as such: K (in-session contact) is the nearest.

  Nothing in the engine changes until the mechanism session specifies the bond need. Building it ad hoc would be a hand-written rule.
- **M6:** n_t is defined as B_T plus the shadow (K4's sectors). If the sectors change, n_t's definition follows the search session's revision.
- **The loop's own rule** "the user's expressions are evidence, never reward" is superseded for the build by this decision.

## D173. Her face from a video: per-subject optimisation (operator, 2026-12-01; recorded 2026-12-01T06:58:45Z)

**What:**
- The operator will make a 20–60 s image-to-video clip of her from REF's front view.
- **The GPU package to prepare:**
  - ArcFace frame filtering against REF's front view, reporting the kept spans;
  - FLAME tracking with a published tracker (for example VHAP);
  - per-subject training with a published method, picked by published metrics (GaussianAvatars, FlashAvatar or FATE; FATE for a full 360° head), initialised from her UIKA avatar if the method allows;
  - output as FLAME-bound Gaussians for the page's FLAME mode, with test vectors;
  - one Ampere GPU, one command, a log, ALL_DONE.
- **The current UIKA avatar (D170) stays live** until the new one is measured by ArcFace CSIM against REF, per yaw.

## D174. Her video avatar is trained with FATE; tracking with FATE's own INSTA pipeline (recorded 2026-12-01T07:07:30Z)

**Picked by published metrics** (D173 named GaussianAvatars, FlashAvatar or FATE):

| Source | FATE | FlashAvatar | GaussianAvatars |
|---|---|---|---|
| NeRSemble mono-FLAME-avatar benchmark v1, unseen viewpoints: PSNR / SSIM / LPIPS / CSIM | 19.11 / 0.820 / 0.220 / 0.770 | 16.30 / 0.731 / 0.386 / 0.304 | not listed |
| FATE paper Table 1, overall | 28.37 / 0.9439 / 0.0586 | 27.41 / 0.9322 / 0.0603 | 26.20 / 0.9343 / 0.0804 |

- **The only full-head (360°) method of the three,** which is what her profile needs.
- **No network at render time:** Gaussians sit at barycentric points on FLAME triangles with a normal offset and learned expression blendshapes, so the expression motion converts exactly to the page's format. Rotation, scale and the normal offset's turning are approximated, and the approximation is reported.
- **Not chosen:**
  - FlashAvatar runs an MLP every frame;
  - GaussianAvatars has no monocular benchmark score and ranks below FATE in its paper;
  - CAP4D and RGBAvatar, above FATE on the benchmark, need a network or shading the renderer lacks (RGBAvatar), or were not on the operator's list for this step (CAP4D).

**Tracker:** FATE reads the INSTA (MICA + metrical-tracker) or IMAvatar layouts only, so INSTA's pipeline is used as released, not VHAP, which would need a converter. Its licence is MPI non-commercial, like FLAME.

**Limits:**
- FATE cannot start from her UIKA avatar (no initial-Gaussian loader).
- It needs FLAME 2020 (the operator's account, entered on the GPU machine).
- The completion's SphereHead licence is unclear: Q55. By default it is included and can be switched off with one flag.

**Sources:** the NeRSemble leaderboard (kaldir.vc.cit.tum.de/nersemble_benchmark), arXiv 2411.15604v2, and the repositories' code. The reading is recorded in research/build/face-avatar.md.

**Also, M6:** both extraction shards had hung since about 02:10 UTC on a dropped connection (urlretrieve has no timeout); 34 conversations had failed before. A 120-s socket timeout was added and the shards restarted. The run resumes and retries the failed ones.

## D171, step 1 done: the copy guards no longer act on her output (recorded 2026-12-01T07:55:34Z)

**What:**
- The operator switch `safety_net` is now "off" (citing D171).
- build_net builds neither governor nor ledger in that mode.
- ShadowPair passes the partner-caused part through unattenuated, so the rendered output is the factual output within the innate physical limits (the fast loop's own bounds and the muscle filter).
- The ledger and governor checks (A3, A4, A4g) run only when a net exists.

**Kept for now, selectable explicitly:** the old modes and their code. Their tests select them by name and are labelled as history. The code's removal is D171's steps 2–6.

**Verified:** the full suite, 506 passed. The two failures belong to an untracked engine/voice/ that another session is writing, not to this change.

**To change back:** set `safety_net` to "scaled_rev2_with_floor" in engine/config/operator.py.

## D175. M6 stopped by the build: it is no longer a selection tool (recorded 2026-12-01T07:56:25Z)

**Why:** the operator's fourth decision of 2026-12-01 (research/mechanism/problem-internal-state-v2.md; report 21) drops benchmark and M6 selection, and small trial training, from the choice of design. Candidates go to the operator side by side in plain language, and only the chosen one is trained. "M6 continues as a measurement of the present engine only if the build session wants it."

**The build does not want it now:**
- The present engine is being replaced.
- The run competed for the Mac with the face work and the live stack: two extraction processes at about 1.5 GB each, about 30 hours of CPU still to go, and about 9 GB of disk to come.

**What:**
- The z extraction is stopped: 1,420 of 4,552 naturalistic conversations were done; improvised had not started.
- Everything already built is kept on the Mac, outside git, so M6 can resume where it stopped if anyone wants it:
  - the face HMM, the event streams and the folds;
  - the margins m_V, m_F and m_b;
  - the z files.
- AFFECT_FOLD (in-fold refits) stays in the engine; unset, it changes nothing.

**Also:** Q56 and Q57 are marked superseded. IS-9 is no longer the design, and the search session superseded Q-IS1 and Q-IS2 with it.

## D176. The loop's tick is about 2 minutes until Wednesday 03:00 KST (operator, 2026-12-01; recorded 2026-12-01T08:15:35Z)

**What:**
- Until Wednesday 2026-12-02 03:00 KST (Tuesday 18:00 UTC), the build loop wakes about every 2 minutes, idle or waiting included. After that, the previous 10-minute interval returns.
- Session scheduling: the recurring 2-minute job replaces the 10-minute one, and a one-time job at 03:01 KST restores the 10-minute interval.

**The other sessions' measurement windows:** no heavy work while the voice session measures. It times candidates under memwatch (tools/voice/bench.py). Before a heavy step the loop checks for tools/voice/bench.py, engine/voice or the voice memwatch running, and does only light work while they are.

## D177. The Mac's work is the face; the engine as built is stopped; Q51–Q55 answered (operator, 2026-12-01; recorded 2026-12-01T08:20:54Z)

**Stopped:** M6 and all work on the engine as built (training, extraction, tuning, tests of its behaviour). The code and notes stay as they are. This also ends D171's remaining code-removal steps: the net stays off (step 1, done), and the old code stays in place as history until the new design replaces the engine.

**Answers:**
- **Q55 (a):** FATE's SphereHead completion is used, treated as non-commercial.
- **Q53 (b):** the LHM package (assets/face_lhm_upload.tar.gz) is ready and runs only when the operator starts it.
- **Q52:** D170 stays live; no hybrid.
- **Q51 (a):** Kyutai lag numbers on Seamless train audio, at low priority, only when the Mac is idle and the voice session is not measuring.

**The video:** recording instructions are in research/build/face-recording.md. On arrival, the D173 filter runs on the Mac and the GPU job is prepared; the operator starts it.

**Disk, done this tick** (the voice session was not measuring). About 0.5 GB freed, all regenerable temporary files this session created:
- the job scratch, 167 MB;
- leftover temporary Seamless audio from the killed M6 runs, 4 MB;
- assets/uika_her, 303 MB of byte-identical copies of the installed avatars;
- the superseded UIKA upload package, 53 MB.

The remaining holdings are listed for the operator's decision; none were removed.

**Left alone:** the voice session's and the integration session's files.

## D178. Disk: the M6 data and the VAP environment go; the FLAME-mode avatars stay (operator, 2026-12-01; recorded 2026-12-01T08:34:36Z)

**What:**
- **Remove research/data/m6/** (4.0 GB: z 1.3 GB, events 2.0 GB, face groups 0.7 GB). The code and notes stay.
- **Remove ~/affect-models/runtime/vap** (1.6 GB), since the live stack does not use it:
  - the live turn-taking model runs from runtime/timing (MaAI);
  - runtime/vap is used only by the offline tools/vap_measure.py;
  - nothing under it is in models.lock.
- **Keep** her_uika_flame.zip and her_uika_flame_c.zip, with their sidecars, until her FATE avatar is built.

**When:** only while the voice session is not measuring. At recording time it was running bench.py on its "breeze" candidate; the removal waits for the first gap.
- **Done (2026-12-01T08:36:32Z),** in a gap of the voice session's measuring: research/data/m6 and runtime/vap are removed. Free disk is 39 GB.

## D179. Q51's lag measurement built; its first run failed and is fixed (recorded 2026-12-01T10:38:00Z)

**Tool:** tools/kyutai_seamless_lag.py.
- It feeds the live Kyutai recogniser (the engine's Kyutai class) one naturalistic train channel at a time.
- A word's arrival is the end of the 80-ms frame holding its last piece; its lag is arrival minus the word's end in Seamless's own alignment, over the monotonically matched words only.
- Only the lags and counts are kept (research/data/kyutai_lag/, outside git), and the audio is streamed and deleted.
- It runs only in gaps: before each file it checks that no voice measurement runs, each call is bounded (--minutes), and it resumes where it stopped.

**The first run failed:**
- The repository's environment has no soundfile, and the per-file error handler caught it, so the loop fetched hundreds of audio files (each deleted at once) and failed on each, until it stopped because the voice session began measuring.
- Nothing was kept, but downloads and load were wasted.
- **Fixed:** WAV is read with scipy (scaled by its integer type), and three consecutive failures stop the run, so a systematic error cannot loop again.
- The next run, in a gap, starts with one file.
- **First real run (2026-12-01T11:15:02Z):** the tool works.
  - **The first file** (V00_S0124_I00000374_P0184): 189 of 193 words matched, median lag 0.64 s.
  - **Then the disk guard refused the next audio downloads:** free disk is at the 26-GB floor (26 GB free). The voice session's candidate weights (~/affect-models/voice) stand at 15 GB, and that session deletes them after measuring.
  - Q51 pauses until there is room. The build leaves the voice session's files alone, and the 4.4-GB ~/.cache/huggingface, whose owner is not clear from here.

## D180. Her face starts over from a new reference video; the old face is obsolete (operator, 2026-12-01; recorded 2026-12-01T12:07:26Z)

**The reference:** assets/face-reference/avatar_54s_reference.mp4 (54.2 s, 1280×704, 24 fps). Everything built from the old face is obsolete (listed in research/questions.md). The current avatar (D170) stays live only until the new one replaces it; then the old files are removed and listed with sizes.

**front.png, by a stated rule:** of the first 3 s (72 frames), those with eye openness ≥ the median and mouth openness ≤ the median (InsightFace 68 landmarks), then the smallest |yaw| + |pitch|.
- The result is frame 22 (0.92 s): yaw −0.3°, pitch −12.2°, from 9 candidates. It is recorded in front.json.

**The zoom, and the fix:** the face-height track confirms the operator's description:
- about 1.4× from 2 to 12 s;
- about 0.95 from 13 to 39 s;
- about 1.3 from 41 s to the end.

metrical-tracker fixes its crop from the first frame, so the face would occupy a changing share of it, and could reach its edges when the clip zooms back in. tools/face/stabilize_scale.py therefore crops every frame to a constant face scale:
- the face box is smoothed over 1 s (moving median, then mean), so turns and expressions do not jitter the crop;
- the crop side is 3 × the face height, resized to 1024²;
- this cancels the zoom, which matches the tracker's single fixed camera;
- no detection was missed.

**The D173 filter, re-derived for one frontal reference.** The old 0.56 line came from the deleted references. With one front reference, a full profile of the same person scores low by construction, so a fixed line would cut her profiles (0.56 would keep 3 spans and drop 6 s). The rule is now: a frame is drift when its cosine is more than 3 robust sd below its 15° yaw bin's median.

**Result:**
- **Kept:** one span, 0–54.17 s, all 1,300 frames.
- **Yaw:** −82.4° to +83.0°: 100 frames beyond −60°, 51 beyond +60°.
- **Cosine to front.png:** p10 / p50 / p90 0.52 / 0.76 / 0.93.
- **Drift:** none at z 2, 3 or 4.
- tests/test_video_filter.py covers the drift rule.

**The package:** assets/face_fate_upload.tar.gz (17 MB) replaces the old one. It holds the stabilised video as inputs/video.mp4, front.png, the filter and the FATE scripts (D174; SphereHead completion included, Q55 a). The README is updated; no input needs adding. Claude in chat runs it on RunPod.

**Q58** is answered by this decision. **Q53** is reopened for the new face.
- **The package made self-contained (2026-12-01T12:09:04Z).** The operator put FLAME2020.zip (154 MB) and spherehead-ckpt-025000.pkl (571 MB) in ~/Downloads; the pack script now bundles them (FLAME next to setup.sh, SphereHead in weights_manual/). The package is 700 MB.
  - **Fixed:** this FLAME2020.zip keeps its files in a FLAME2020/ folder, which would have failed setup.sh's check and the copies into MICA and metrical-tracker. setup.sh now flattens it; checked on this zip.
  - **Still needed on the GPU machine:** FLAME's TextureSpace.zip (metrical-tracker uses it) or FLAME_USERNAME/FLAME_PWD. setup.sh now stops at once, with that message, if neither is there. MODNet is fetched from its Google Drive folder; if that fails, the completion is skipped and the log says so.
- **Complete (2026-12-01T13:25:16Z).** TextureSpace.zip (1.16 GB, FLAME_texture.npz at its top level; the zip tests clean) arrived in ~/Downloads and is bundled. assets/face_fate_upload.tar.gz is now 1.86 GB and needs no login or manual step. Only MODNet is still fetched at setup from its Google Drive folder; if that fails, the completion is skipped and the log says so.

## D181. The engineering survey's recommendations are adopted, in four steps (operator, 2026-12-01; recorded 2026-12-01T13:40:51Z)

**The decision:** the operator's words are in research/questions.md. The survey's recommendations are plumbing, independent of the mechanism search. Each adoption note's file-level steps are followed, and each change is verified on this Mac before the next.

**The steps, in order:**
1. **The live audio chain** (B1, B2, B4).
2. **The renderer pin** (B6).
3. **The learned mouth** (B5), as a patch for the voice and Ailurini sessions.
4. **The MaAI timing fine-tune job** (A2).

**Where step 1 lands:** the microphone path is the boundary page's /audio (engine/boundary/server.py, session.py, asr/live.py, output/speech_out.py). Those are the build's own files. Ailurini's view (integration/ailurini) has no microphone.

**Recording:** each adoption gets its own entry below, with what it replaced and its measured effect.

### D181 step 2 done: the renderer is pinned with its source map; the open fallback is recorded (2026-12-01T13:43:58Z)

- **What replaced what:** nothing in the live path changed. The renderer stays at gaussian-splat-renderer-for-lam 0.0.9-alpha.1, which the page already served.
- **New records in engine/config/models.lock:**
  - **The pinned package:** the npm tarball's sha1 (f88099fb…) and sha512 integrity.
  - **The source map,** archived next to the module in ~/affect-models/lam_webrender_0.0.9a1/ (sha256 5d402495…, 8.5 MB). It is the only place the library's readable source exists.
  - **The tarball** itself (sha256 db73b179…).
  - **0.0.9-alpha.2,** checked and not adopted, with its module's sha256.
- **The open fallback,** recorded under `packages.renderer_fallback` but not installed: @myned-ai/gsplat-flame-avatar-renderer 1.4.0 (MIT, 2026-07-10). It has the same avatar zip and the same ARKit-52 names. It brings a `three` ≥ 0.150 peer dependency.
- **Verified on this Mac:**
  - the downloaded tarball's sha1 and integrity, the module's sha256 and the map's sha256 all equal the survey's;
  - the page server serves the module with the pinned sha256 (7eb00f12…);
  - the tests on the server and the lock pass.
- **Measured effect:** none on the live path, by design. Archiving the map lets DevTools show render.ts, Viewer.js and SplatMesh.js. Patches can now be written against readable source.

### D181 step 3 built: the learned mouth (engine/output/lipsync.py), with patches for the voice and Ailurini sessions (2026-12-01T13:49:32Z)

- **What it replaces:** the phoneme-only viseme track as her mouth. With the default `AFFECT_MOUTH=blend`, each blendshape takes the larger of the viseme track and callable-lipsync 0.3.1's mouth and jaw. Ming lines have no phonemes, so they get the learned mouth alone. `viseme` restores today's mouth.
- **The model:**
  - Apache-2.0 code and weights;
  - a 19 MB wheel, sha256 0f52d31e…, whose code was read before install (no network, subprocess or eval);
  - onnxruntime 1.32.0;
  - both declared in pyproject.toml's engine extras and in uv.lock.
- **What is kept from it:** only the jaw and the mouth's articulatory channels. Smiles, frowns, dimples, brows, blinks, gaze and head stay with the engine (Principle 2).
- **Where it plugs in:** the two callers belong to other sessions, and the auto-mode guard refused a direct edit of integration/ailurini/serve.py. So both changes are patches in research/build/patches/d181-learned-mouth/, with what to send each session.
- **Measured effect on this Mac,** both patched paths run from a clean origin/main checkout (Kokoro, one 3.1-s sentence):
  - blend adds lip channels the viseme track never set: lower lip down 0.13–0.14, upper lip up 0.17;
  - the jaw (0.44) and closures (0.57) are unchanged, and no smile or brow moves;
  - the cost is about 0.4–0.5 s before a sentence is sent (6× real time on one thread, measured under the voice session's load).
- **Tests:** tests/test_lipsync.py runs the real model. It checks the mask, the frame count, and that the blend is the per-channel maximum.
- **Not yet:** a Ming reply through the patched live path (the voice session's check), and the operator's comparison on the rendered head.

### D181 step 4 in progress: the MaAI timing fine-tune package (training/timing_maai) (2026-12-01T13:53:45Z)

**Done so far:**
- **The patch to MaAI train/ at its pinned commit 22d585a4** (patches/maai-22d585a4.patch). It makes three changes:
  - VAP_INIT_STATE_DICT starts training from released weights. The base is MaAI's MIT vap_en_kyoto, 10 Hz (vap_state_dict_en_kyoto_10hz_20000msec.pt, sha256 f2d716b2…), and the patch stops the run if those weights leave the model uncovered.
  - Logs go to the run's own folder.
  - evaluation.py builds its labels at the model's frame rate. It fails at 10 Hz otherwise.
- **The data adapter** (build_csv.py), with tests/test_timing_maai_csv.py:
  - **Seamless:** the splits_v3 train side for training, its val side for validation. The test side is never read: it belongs to the paused held-out programme.
  - **Open Yap:** the CC BY 4.0 sample as the evaluation set, with Silero VAD 6.3 for speech activity. The full corpus is excluded until the operator obtains it (Q60). When it joins, the sample's conversations and speakers are excluded from training.
  - **Volume:** the Seamless train side is about 580 dyad-hours (about 800 GB to download), so the job caps it, by default at 200 h.

**Still to write:** setup.sh, run.sh (one command, a log, ALL_DONE), the state-dict export, the released-weights baseline on the same evaluation windows, and the README with time and GPU memory.

### D181 step 1, first measurement: the Mac's echo through Chrome (tools/echo_check.py; 2026-12-01T13:57:34Z)

**Set-up:**
- Built-in speakers and microphone, system output volume 13 % (the operator's setting, not changed), the room quiet.
- Five Kokoro sentences through the boundary page.
- Numbers only, in research/build/echo/.

| | Chrome AEC on (as the page runs) | Chrome AEC off (?aec=0) |
|---|---|---|
| Noise floor, dBFS (median, p90) | −51.3, −49.1 | −54.2, −49.0 |
| Mic while she speaks, dBFS (median, p90) | −60.0, −54.3 | −49.2, −45.7 |
| Echo above the floor (median) | −8.6 dB (below the floor) | +5.0 dB |
| Coupling, mic minus her output (median) | −33.0 dB (no delay found: the estimate sat at its 0.5-s edge) | −23.7 dB at a 70-ms delay |
| Kyutai words while only she spoke | 0 in 5 replies | 0 in 2 replies |
| False barge-ins | 0 | 0 |

**Reading:**
- At this volume, Chrome's own echo cancellation already takes her voice below the room's noise, with no false words.
- Without it, her voice reaches the mic about 5 dB above the floor, still too quiet for Kyutai to transcribe.
- This confirms on this Mac what the survey read in Chromium's source: Chrome-wide AEC cancels the page's WebAudio playback.

**Limits:**
- **13 % volume is quiet.** At a conversation level the echo is louder, so the measurement should be repeated at the operator's usual volume.
- **The run without AEC placed only 2 of its 5 replies.** The page reported no playback start for the other three, and the cause is not found.

**Next:** livekit AEC3 as the operator decided, behind a switch, then this same check with it on.

### D181 step 1: server-side AEC3 built and measured on this Mac; a page bug found and fixed (2026-12-01T14:05:34Z)

**AEC3, engine/boundary/aec.py:**
- **What it is:** livekit 1.3.0 (Apache-2.0; wheel sha256 2028e2c9…, as the survey recorded). It is the survey's tested LiveAEC reference, unchanged in its logic: her reply PCM is the reference, placed on the engine clock 50 ms early and advanced on the sample clock.
- **Tests:** tests/test_aec.py, on a synthetic reverberant 40-ms echo with jittered arrival. It checks more than 20 dB removed, and the near-end talker kept.
- **The switch:** tools/echo_check.py --server-aec. Kyutai then hears the AEC3 output, as in the D181 chain.

**Measured on the Mac** (built-in speakers at 13 %, Chrome's AEC off so the raw echo reaches the server; research/build/echo/chrome-noaec-serveraec.json):
- **Before AEC3:** her voice reaches the mic 4.5 dB above the noise floor, coupling −22.6 dB at a 70-ms delay.
- **After AEC3:**
  - median echo reduction 14.6 dB (10th percentile 5.0 dB);
  - her voice 1.8 dB below the floor;
  - 0 Kyutai words in 5 replies, 0 false barge-ins.
- **Compared with Chrome's own AEC alone** (the earlier entry): Chrome took her voice 8.6 dB below the floor. At this volume, the browser already does more than the server canceller. The two together are the next run.

**The page bug, web/speech.js:**
- **The cause:** the start of each reply was detected with requestAnimationFrame, which Chrome stops on a hidden page. Every reply that played while the page was hidden sent an "end" but no "start". The engine then had no OwnHeard for it, and the mouth of a hidden window (Ailurini's, behind other windows) would not move. The page's own log in a probe run showed this: replies 4 and 5 played in full while it was hidden, with no start.
- **The fix:**
  - timers instead of requestAnimationFrame;
  - lag_ms corrected by the audio clock (by how far past the due sample the check ran), so a slowed timer does not make the start late;
  - an end is never sent before its start.
- **Verified on the Mac:** with the page hidden behind another tab for the whole run, all 5 starts arrived (before the fix, 2 of 5 and 0 of 5). The measured echo delay was unchanged at 70 ms, so the corrected starts are on time.

**Dependencies:** livekit added to pyproject.toml's engine extras and to uv.lock.

### D181 step 1: MaAI 2-channel after AEC3, measured on this Mac; both cancellers together (2026-12-01T14:17:13Z)

**The turn-taking worker:**
- **The code:** engine/boundary/turn.py (the engine's side) and engine/boundary/turn_worker.py, which runs in MaAI's own environment (runtime/timing, maai 0.2.28).
- **The model:** vap en_kyoto (MIT, never trained on Seamless), CPC, 10 Hz, 20-s context, the standard 2-channel variant. Channel 1 is the person after echo cancellation; channel 2 is her own speech.
- **The weights:** vap_state_dict_en_kyoto_10hz_20000msec.pt, 24.5 MB, sha256 f2d716b2…, revision 8450d1d8. They were fetched into the runtime's cache; only the noise-robust variant was there before.
- **A fix found on the way:** maai prints its own notices to stdout, so the worker keeps a private stdout for its protocol.
- **Synthetic check:** it loads in 1.2 s and runs about 4× faster than real time on this Mac, and each synthetic speaker's activity lands on the right channel (vad 1.00 against 0.00).

**Measured:** tools/echo_check.py --maai, built-in speakers at 13 %, Chrome's AEC off so the raw echo reaches the server. The values are MaAI's person-vad on 100-ms frames while only she spoke.

| MaAI's person channel | person-vad, median / p90 | share of her frames read as the person (> 0.5) |
|---|---|---|
| the raw mic | 0.29 / 0.50 | 9.5 % |
| the AEC3 output | 0.17 / 0.33 | 2.9 % |

- **The effect:** AEC3 removes about two-thirds of MaAI's misreadings of her own voice as the person.
- **AEC3 in this run:** a median echo reduction of 7.2 dB, less than the earlier 14.6 dB. Run-to-run spread at this low volume.
- **Kyutai:** 0 words while she spoke.
- **Caveat:** the quiet stretch is the first 5 s of the stream, while MaAI's 20-s context is still filling. Its person-vad there (0.39 raw, 0.54 after AEC3) is not read as a result.

**Both cancellers together** (Chrome's AEC on plus the server's AEC3; research/build/echo/chrome-aec-serveraec.json):
- her voice stays about 5 dB below the noise floor;
- AEC3 adds about 5 dB, since little echo is left for it;
- 0 Kyutai words in 5 replies.

Whether the double cancellation harms the person's voice in double-talk needs a person speaking over her, which only the operator can provide.

**Still to do in step 1:**
- MaAI fed live, beside the server, rather than after the run;
- the barge-in gate (the BSD backchannel detector as the first signal, confirmed by Kyutai words);
- false barge-ins and latency with the operator speaking over her.

### D181 step 4: the MaAI timing fine-tune job is packaged (assets/timing_maai_upload.tar.gz, 81 KB; 2026-12-01T14:19:52Z)

- **What it does:**
  - fine-tunes MaAI's 2-channel VAP (CPC, 10 Hz, the live model) from the MIT vap_en_kyoto weights;
  - trains on the Seamless splits_v3 train side (up to HOURS dyad-hours, default 200) and validates on its val side. The test side is never read;
  - with OPENYAP_FULL set, also trains on the full Open Yap 1K, without the sample's conversations and speakers (Q60);
  - scores the fine-tuned and the released weights with MaAI's own evaluation.py (hs2 balanced accuracy, precision, recall, F1; test_loss) on the same Open Yap sample windows (CC BY 4.0), as the operator set.
- **The commands:** `bash setup.sh`, then `bash run.sh`. The log is run.log, with ALL_DONE at the end. `SMOKE=1` runs 2 h and 1 epoch first.
- **Pins:** every download is pinned and checked by sha256:
  - MaAI 22d585a4 plus the patch;
  - the CPC checkpoint d0f474de…;
  - vap_en_kyoto f2d716b2… at revision 8450d1d8;
  - Seamless filelist.csv at b61b0324;
  - the Open Yap sample tar d750c310… at cae5c061.
- **Estimates (README; no source states them):**
  - roughly 5–12 hours for 200 h (data 1–3 h, training 3–8 GPU-hours);
  - GPU memory well under 16 GB, so any Ampere or Hopper card of 24 GB or more;
  - about 80 GB of disk.
- **Not yet run anywhere:** the job is checked only by the adapter's tests, a syntax check, and the four download URLs resolving. The pieces are MaAI's own code, which the survey ran on CPU end to end. The smoke mode is the first real check.
- **Licence of the result:** trained on Seamless, the weights carry its non-commercial terms.

### D181 step 1: the barge-in gate's first signal (the BSD backchannel detector) built and measured on this Mac (2026-12-01T14:23:41Z)

**The detector, engine/boundary/backchannel.py:**
- **The model:** pipecat-ai/backchannel-detector, revision 4896f477, BSD-2-Clause weights. Its fp32 ONNX (sha256 3e5d4774…) and model.json are locked in models.lock and checked at load (A17).
- **How it runs:** streamed in 40-ms chunks with its seven state tensors fed back, as its card specifies.
- **Outputs:** p(floor) = negative + floor_take, and p(backchannel) = continuer + assessment, per 20-ms frame.
- **The 8-number bot state:** it comes from her timeline (HerTimeline):
  - speaking;
  - time since her onset;
  - time since her last pause of 200 ms or more, read from her own PCM (the survey's check approximated this one);
  - time since she stopped.

  Each is clipped to 5 s.
- **One reading is unverified:** while she speaks, "since she stopped" is taken as the time since her previous reply ended. The training code is not public: github.com/pipecat-ai/pipecat-vap is still not found, and PyPI's pipecat-backchannel is an unrelated package.
- **Speed:** 0.33 ms per 40-ms chunk on this Mac (the card states 0.3).
- **Tests:** tests/test_backchannel.py.

**Measured:** echo_check --server-aec --maai --bsd, Chrome's AEC on plus the server's AEC3 (the live chain), built-in speakers at 13 %, nobody speaking; research/build/echo/chrome-aec-serveraec-gate.json. The values are while only she spoke (889 frames of 20 ms, 5 replies).

| Signal | On the mic (Chrome AEC) | After the server's AEC3 too |
|---|---|---|
| BSD p(floor), median / p99 / max | 0.23 / 0.32 / 0.36 | 0.24 / 0.32 / 0.35 |
| BSD frames at or over its 0.7 threshold | 0 | 0 |
| MaAI person-vad, median / p90 | 0.11 / 0.24 | 0.05 / 0.13 |
| MaAI share of her frames read as the person (> 0.5) | 1.5 % | 0.7 % |
| Kyutai words | — | 0 |

- **Reading:** on the live chain, at this volume, no signal reads her own voice as a floor-take.
- **AEC3's echo reduction** in this run was a median of 3.1 dB: Chrome left little to remove.
- **What remains:**
  - the gate itself: pause on p(floor) at or over 0.7 while she speaks, confirm with a Kyutai word, then stop; otherwise resume. These are the copied Unmute and LiveKit rules;
  - the operator's double-talk run, which is the only one that can show the true-positive side and the latency.

### D181 step 1: the barge-in gate (engine/boundary/bargein.py), with pause and resume of her playback (2026-12-01T14:34:28Z)

**The gate** is a pure state machine over three inputs on the engine clock: her playback spans, the backchannel detector's frames, and Kyutai's words. Both of the latter come from the mic after echo cancellation. No number in it is tuned here:
- **The first signal:** p(floor) at or over 0.7 (the detector card's threshold) while she speaks pauses her playback.
- **The confirmation:** a Kyutai word stops her reply (SpeechOut.stop). This is the operator's design. A word heard while the detector read a backchannel (p(backchannel) at or over 0.7 in the last 0.5 s) does not stop her.
- **The warm-up:** interruptions are ignored for the first 3 s of a session, while the echo canceller converges (Unmute's rule).
- **The release:** if no word confirms a pause within 2 s, she resumes where she paused (LiveKit's false-interruption resume).
- **Tests:** tests/test_bargein.py.

**Pause and resume, rather than a duck:** a duck would need a level, and none of the copied systems states one. LiveKit's rule is to pause and resume in place.
- **The page** (web/speech.js) suspends its audio clock on {"pause"} and resumes it on {"resume"}, so no scheduled sample is lost. It reports {"resumed", at_s, paused_ms}. A stop while paused releases the clock first.
- **SpeechOut** gains pause() and resume(). It moves every word after a pause point later by the paused time, so OwnHeard's word times stay true.
- **Verified in Chrome on this Mac** (one 3.99-s Kokoro reply, paused after 1 s for 1.5 s):
  - the page paused 0.93 s into the reply for 1.51 s;
  - it played the full 3.99 s;
  - the last word's engine time moved by the pause.

**Known limit:** the mouth loops in the voice and Ailurini sessions index her mouth by wall time since her start. During a pause they run ahead, which needs one change on their side, to be sent with the D181 step-3 patches. The server's AEC3 reference also runs on during a pause; LiveAEC does not yet pause with her.

**What remains in step 1:**
- the gate wired into the live session;
- the operator's double-talk run, which measures caught interruptions, false barge-ins and latency.

### D181 step 1: the whole chain runs live with the gate; the silent phase measured (2026-12-01T14:45:38Z)

- **The echo canceller follows her pauses:** LiveAEC.hold() and release() in engine/boundary/aec.py. While she is paused the reference is silent; on release, every reply not yet over moves later by the pause. Tested in tests/test_aec.py.
- **tools/duplex_check.py runs the live chain:**
  - the page's mic (Chrome's AEC on);
  - the engine's AEC3 with her PCM as the reference;
  - Kyutai and the backchannel detector on its output;
  - the gate, pausing, resuming or stopping her through SpeechOut and the page.

  Numbers only are kept. She talks in a steady stream through three timed phases: A, silence; B, backchannels only; C, interruptions. It reports, per phase, the pauses, resumes and stops, the words heard, and each stop's latency from the person's speech onset (the start of the detector's own vad run at or over 0.5).
- **Phase A on this Mac** (built-in speakers at 13 %, 45 s, nobody speaking; research/build/duplex/silent-A.json):
  - she played 8 replies, 40.2 s of speech;
  - 0 pauses, 0 stops, 0 words heard;
  - no false barge-in.
- **A slip found on the way:** Chrome's microphone permission is per origin, port included. On a new port the page waited on a permission prompt and sent no audio, so the tool hung. The tool now prints every thread's stack on SIGUSR1. The runs use port 8792, which the operator had already allowed.
- **Still needed:** phases B and C, a person speaking, to measure false barge-ins on backchannels and caught interruptions with their latency. The command is in the report.

### D181 step 1: MaAI runs live in the chain; the memory of the new parts measured (2026-12-01T14:48:22Z)

- **tools/duplex_check.py now feeds MaAI live,** 2-channel en_kyoto, 10 Hz. Channel 1 is the AEC3 output; channel 2 is her own speech as it plays (LiveAEC.her: the reference without its lead).
- **Silent phase on this Mac,** 45 s, built-in speakers at 13 %, nobody speaking (research/build/duplex/silent-A-maai.json):
  - she played 8 replies, 40.2 s of speech;
  - 0 pauses, 0 stops, 0 words.
- **MaAI kept up:** it returned 693 of the 693 frames due, at a median gap of 0.099 s (p99 0.158 s) against its 0.1-s frame.
- **Peak resident memory** (ps rss, sampled each second):

| Process | Peak |
|---|---|
| the engine's process (Kokoro, Kyutai, AEC3, the backchannel detector, the page server) | 2.01 GB |
| the MaAI worker | 0.32 GB |
| Chrome, every process of it (the operator's other tabs included) | 2.01 GB |
| **together** | **about 4.3 GB**, against the 12-GB cap |

- **Not in this run:** the Claude pool and the utterance recogniser. The earlier whole-stack run measured 6.68 GB with them (research/build/timing-model.md). Adding the parts measured here gives roughly 7 GB, still under the cap. That figure is a sum, not one run together.

### Correction: the 4.3-GB memory figure of the entry above under-reads (2026-12-01T14:55:52Z)

- **The error:** tools/duplex_check.py summed `ps` RSS, which leaves out the GPU buffers MLX allocates. D111 recorded this same mistake, and the pipelines survey flagged it (README v49). Kyutai runs on MLX, so the engine's 2.01 GB is low, possibly by gigabytes.
- **The fix:** the tool now samples physical footprint with tools.week0.memory.tree_footprint_kb, the number macOS and Activity Monitor show, children included.
- **Until it is measured again:** the 4.3-GB total and the "roughly 7 GB" sum are not valid, and are not to be used.

### The live chain's memory, measured as physical footprint; and the Q51 lag numbers so far (2026-12-01T14:59:43Z)

**Memory:** tools/duplex_check.py, silent phase, 45 s, 8 replies; research/build/duplex/silent-A-footprint.json. The gate did nothing (0 pauses, 0 stops, 0 words), and MaAI returned 690 of 690 frames.

| Process | Peak physical footprint | ps RSS (the invalid figure) |
|---|---|---|
| the engine's process (Kyutai on MLX, Kokoro, AEC3, the backchannel detector, the page server) | **4.66 GB** | 2.01 GB |
| the MaAI worker | 0.25 GB | 0.32 GB |
| Chrome, every process of it, the operator's other tabs included | 4.24 GB | 2.01 GB |

- **Reading:** the engine's process is 4.66 GB. Chrome's tree here includes everything open in the operator's browser; the page alone measured 2.22 GB earlier (face check).
- **Estimate, not measured together:** the engine, MaAI and the page come to about 7.1 GB. Before the claim of headroom under the 12-GB cap is made, the whole live stack (adding the Claude pool and the utterance recogniser) is to be measured together as physical footprint.

**Q51** (operator: low priority, numbers only; BC1 itself is dropped, so the numbers are kept for the record only):
- **The sample:** Kyutai STT's per-word lag on Seamless naturalistic train audio, so far 8 files (0.44 h), 1,537 matched words (match share 0.90).
- **The lag,** from the word's end in Seamless's alignment to the end of the 80-ms frame that holds its last piece: p10 0.56, p50 0.65, p90 0.83, p99 3.23 s; mean 0.71 s.
- **Where it lives:** research/data/kyutai_lag/ (not in git). It resumes in idle gaps.

### The whole live stack with D181's additions: about 8.4 GB, composed from physical-footprint measurements (2026-12-01T15:00:38Z)

| Part | Peak physical footprint | Source |
|---|---|---|
| the load session: core, Kyutai and utterance recognisers, Kokoro, MaAI timing, the idle Claude pool of 3 | 6.12 GB | D175's run (research/build/timing-model.md) |
| D181's AEC3 and backchannel detector, running on 60 s of audio | **0.09 GB** | measured now, in one process before and after |
| the page in Chrome, with her face | 2.22 GB | the face check |
| **together** | **about 8.4 GB**, against the 12-GB cap | |

- **A sum, not one run:** the three parts were measured separately. The engine's own process in the duplex run (4.66 GB) overlaps the load session's workers (Kyutai, Kokoro), so it is not added again.
- **Still to do:** one run of the load session together with the page and the duplex chain would replace this sum; it fits the next idle window.

## D182. Q51 stopped, research/data/seamless removed, the MaAI job held, the data guards partly fixed (operator, 2026-12-02; recorded 2026-12-01T15:04:37Z)

- **Q51:** the lag run was stopped. Its numbers stay as recorded (8 files, p50 0.65 s), with no further runs.
- **Q59 (c):** research/data/seamless was removed.
  - It held 6.5 GB, 6.4 GB of it the old engine's reduced features.
  - Its only readers were the stopped engine/dyads/* code and the lag tool. training/data/ names only the spec file research/data/seamless-spec.md.
  - Free disk went from 30 GB to 36 GB, so the 26-GB floor holds.
- **Q60 and the MaAI timing job:** held until the mechanism is chosen. assets/timing_maai_upload.tar.gz is kept, not run.
- **FATE:** being run by Claude in chat on RunPod. Next here: her_fate.zip, its install, and the likeness check.
- **The data guards:**
  - **The label lint (shared code):** tools/lint_labels.py now exempts `DENY` in training/data/common.py, the same A13 denylist constant already exempt in training/prepare_manifest.py. Six of 15 hits are gone.
  - **The other nine hits, and both data-path hits, are in the data session's own files.** The message for it is in the report: move two documents out of research/data/, reword one README line, and stop spelling the refused names in two tests.
- **Browser tests:** from now on in a background or headless window where possible.

### D181 step 1 closed without the double-talk run (operator, 2026-12-02; recorded 2026-12-01T15:07:01Z)

- **The decision:** "The double-talk run: skipped. The parts are published, tested models; problems will show in real use. Remove it from the open items."
- **The run already started** (phase A) was stopped, and nothing of it was kept.
- **D181 step 1 is complete:**
  - Chrome's echo cancellation measured on this Mac;
  - the engine's AEC3 with her PCM as the reference;
  - MaAI 2-channel en_kyoto, live, after AEC3;
  - the barge-in gate (backchannel detector first, Kyutai words to confirm), with pause and resume of her playback;
  - the silent phase live: no false barge-in, MaAI keeping up;
  - the whole stack estimated at about 8.4 GB of 12.
- **tools/duplex_check.py stays** for any later check, but is no longer an open item.

### Correction: with Ming as her voice, the live stack is about 11.7 GB, not 8.4 (2026-12-01T15:07:48Z)

- **What was wrong:** the 8.4-GB sum above counted Kokoro's load session, but her live voice is Ming-3.0-tts (V1). The pipelines survey flagged this (README v52).
- **The right base:** the voice session measured the whole live stack with Ming and the face page at **11.46 GB peak** (median 10.0; research/voice/report.md, tools/voice/stack_mem.py). That run already holds the core, both recognisers, the idle Claude pool, the MaAI timing model, Ming and the page.
- **D181's additions on top,** each measured as physical footprint:
  - AEC3 and the backchannel detector: +0.09 GB;
  - the learned mouth (callable-lipsync and onnxruntime): +0.14 GB.

  The live MaAI worker is the same model as the load session's, so it is not added again.
- **The total, about 11.7 GB,** sits under the 12-GB cap with about 0.3 GB to spare. It is a sum, not one run.
- **The thin margin:** anything added to the live stack from now on must be measured against it first, and a combined run is to be made when the live entry point exists.

## D183. Turn timing uses the published models as they are; no fine-tune (operator, 2026-12-02; recorded 2026-12-01T15:08:02Z)

- **The decision:** turn timing runs on the published open models unchanged: MaAI's VAP weights (vap en_kyoto, MIT, 10 Hz, 2-channel, after AEC3) and pipecat's backchannel detector (BSD-2). There is no fine-tune.
- **Q60 is closed.**
- **The package** (assets/timing_maai_upload.tar.gz, training/timing_maai) is kept and not run. It replaces D182's "held until the mechanism is chosen".
- **The double-talk run** is skipped and removed from the open items, as recorded above.

### FATE's install path checked ahead of the result (D180; 2026-12-01T15:09:21Z)

- **The route:** fate_export.py writes the UIKA export's keys. tools/face/uika_to_flame_zip.py builds the FLAME-mode zip from them, and now takes `--avatar` for FATE's export folder.
- **FLAME 2020 against 2023:** the converter fits its ARKit-to-FLAME mapping on the avatar it is given (ridge_by_rule, the avatar's own expr_dirs as the basis). FATE's mapping is therefore fitted in FATE's FLAME 2020 basis, not reused from UIKA's 2023 one. The ARKit targets come from FLAME's vertex order, which 2020 and 2023 share.
- **front.zip stays:** ~/affect-models/avatars/front.zip is the ARKit template source (the LAM authors' template, baked into that export's skin.glb). It must survive D180's removal of the old face's files.
- **The BEAT2 template:** the copy under ~/affect-models/third_party, removed in the earlier clean-up, is read by no code. Its removal was harmless.

### A mistake with the FATE package, and its guard (D180; 2026-12-01T15:11:56Z)

- **What happened:**
  - mica.tar (MICA's weights, 503 MB, a PyTorch archive) appeared in ~/Downloads. setup.sh fetches it from Google Drive with gdown, whose quota often refuses, so the build loop changed the job to prefer a bundled copy (weights_manual/mica.tar) and repacked it.
  - Meanwhile the operator had moved the hand-placed inputs out of ~/Downloads. FLAME2020.zip and the SphereHead checkpoint are now in assets/flame/; TextureSpace.zip and mica.tar are no longer visible anywhere on the Mac.
  - The pack script read only ~/Downloads, so it wrote a 17-MB package without them **over the complete 1.86-GB one**.
- **Effect:** the run in progress is unaffected; Claude in chat already has its own copy on RunPod. The complete package no longer exists on the Mac. The broken 17-MB one was removed so it cannot be uploaded by mistake.
- **The guard:** tools/face/pack_fate_job.sh now looks in ~/Downloads and assets/flame/. It refuses to write a package without FLAME2020.zip and TextureSpace.zip, and it replaces a package only when the new one is complete.
- **setup.sh:** prefers weights_manual/mica.tar over gdown, and stops with a clear message if neither gives MICA's weights.
- **To rebuild the package** (needed only for a rerun): put TextureSpace.zip, and mica.tar if wanted, in assets/flame/, then run `bash tools/face/pack_fate_job.sh`.

## D184. The data session's guard tests fixed; disk clean-up group A done; Q61 for the rest (operator, 2026-12-02; recorded 2026-12-01T15:40:06Z)

**The guard tests** (the operator: the data session has finished, so fix them here):
- **The data-path guard:** research/data/ is a data path, where nothing may be committed. README.md and seamless-spec.md moved to research/data-prep/, with every reference updated in training/data/, research/pipelines/ and the spec itself. This log keeps its old paths as history.
- **The label lint:**
  - training/data/README.md now names `common.DENY` instead of the refused streams;
  - training/data/tests/test_fetch.py builds the refused names from `common.DENY`, so it now checks every denylisted name, not three;
  - training/data/tests/test_words.py uses a neutral value in its extra-key test.
- **Result:** label lint 0 hits, data guard clean.
- **The full suite:** 534 passed, 1 skipped, 3 failed.
  - Two failures were the old UIKA test-vector tests, whose export was removed while the suite ran; they skip on a rerun.
  - The third was already failing before this change: training/data/tests/test_loader.py needs pyarrow, which the engine environment lacks (the data job's own environment has it).

**The clean-up, group A** (the operator: "Remove A"; the voice session confirmed its items):

| Removed | Size |
|---|---|
| ~/affect-models/avatars/her_uika/ (the UIKA export) | 87 MB |
| her_uika_flame.zip and her_uika_flame_c.zip, with their drive files | 94 + 95 MB |
| ~/affect-models/runtime/matting (old reference cleaning) | 1.3 GB |
| ~/affect-models/voice/envs/metrics | 1.4 GB |
| ~/affect-models/voice/hf | 0.98 GB |
| ~/affect-models/voice/src, scratch | 122 + 28 MB |
| ~/affect-models/voice: logs, cards, speed, stack, live, empty challengers, uv-cache, week0 | under 5 MB |
| ~/.cache/huggingface: the voice candidates SmolLM2-135M, Qwen3-TTS-Tokenizer-12Hz, orpheus-3b, snac_24khz, and the files only they used | 1.06 GB |
| ~/.cache/huggingface ZONOS3-Mini (empty) and ~/.cache/zonos3-mlx | under 1 MB |
| uv cache prune | about 0 (all entries still in use) |

- **Free disk:** 39 → 44 GB.
- **Kept:**
  - the live avatar her_uika_lam.zip, until FATE replaces it;
  - lam_sample_p2-1.zip, the page's fallback;
  - front.zip, the ARKit template;
  - Ming (voice/envs/mlx, the weights, voice/ming, voice/ref), Kokoro, Kyutai, Whisper small, MiniLM, MaAI, the echo canceller, the backchannel detector;
  - the renderer and its map, the face-matching runtime, the FLAME files.
- **Group B** is Q61, with a recommendation for each item.

**The mouth patches** (D181 step 3) are held until her FATE avatar is installed, then applied and checked on the new face (operator).

## D185. Q61 answered: the rest of the clean-up (operator, 2026-12-02; recorded 2026-12-01T15:42:45Z)

The answer: "1 remove, 2 remove, 3 remove, 4 keep, 5 remove after her FATE face is measured, 6 keep."

| Removed | Size |
|---|---|
| ~/affect-models/voice/out (the voice candidates' audio) | 81 MB |
| ~/.cache/huggingface: Qwen2.5-1.5B-Instruct and faster-whisper-large-v3-turbo, with the files only they used | 3.1 + 1.62 GB (4.72 GB freed) |
| ~/.cache/torch/hub: checkpoints/model.pt and torchaudio's hdemucs | 1.26 + 0.32 GB |

- **Kept:** ~/affect-models/fitted (item 4), and ~/.cache/hyperframes and ~/.cache/node (item 6).
- **Waiting:** ~/affect-models/runtime/face/webrender (item 5) goes once her FATE face is measured.
- **Free disk:** 44 → 50 GB.

### A combined memory run attempted; Ming did not load in the harness (2026-12-01T17:35:41Z)

- **The run:** tools/voice/stack_mem.py ming_live (the voice session's tool: the load session with core, recognisers, Claude pool and MaAI, plus the Ming adapter's speed lines, plus the page's measured 2.22 GB). It ran together with the new tools/d181_load.py: AEC3 and the backchannel detector in real time, and the learned mouth on a sentence every 4 s.
- **The result is not valid for Ming.** The harness reported 380 Ming runs in 240 s at a 0.021-GB peak, so each run failed at once. The stack without Ming peaked at 5.91 GB, D181's parts at 0.224 GB.
- **Her live voice is not affected.** engine.voice.ming.MingSpeech spoke a sentence (2.4 s of audio) in the engine environment.
- **Likely cause:** the harness side, possibly stack_mem's HF_HOME pointing at ~/affect-models/voice/hf, which D184 removed on the voice session's "unused". The voice session has been asked to check its tool, and a direct run of its harness by this session was refused by the auto-mode guard.
- **Until a valid run:** the composed figure stands, about 11.7 GB of 12, with D181's parts now measured at 0.22 GB under load.

### The combined memory run: the whole live stack with Ming and D181's parts, 11.28 GB of 12 (2026-12-01T17:42:59Z)

- **The earlier attempt failed because of this session's wrong `--py`,** not the clean-up (the voice session's diagnosis). The live Ming adapter imports kokoro for mouth timing, which only the engine .venv has. The voice session also made its tool stop on a failed candidate run (897e0e9).
- **The run:** tools/voice/stack_mem.py ming_live --py .venv/bin/python, 240 s, physical footprint sampled every 0.5 s. tools/d181_load.py ran at the same time.

| Part | Peak |
|---|---|
| the load session (core, Kyutai and utterance recognisers, the idle Claude pool of 3, MaAI) and Ming (the engine client and its worker), summed per sample | **8.82 GB** (stack 5.94, Ming 3.17) |
| the page with her face (measured peak, added as the tool adds it) | 2.22 GB |
| D181's parts in their own process: AEC3, the backchannel detector, the learned mouth | 0.23 GB |
| **the whole live stack** | **11.28 GB**, against the 12-GB cap |

- **About 0.7 GB under the cap.** It replaces the composed 11.7 GB.
- **Where it is high:** D181's peak is added on top of the summed peak rather than per sample, and its own interpreter would not exist in the live engine process, so the true figure is if anything lower.
- **The FATE face is still to come:** its page footprint replaces the 2.22 GB once it is installed.

## D186. Her FATE avatar installed: CSIM per yaw against front.png beats D170 at every angle; it replaces D170 (operator, 2026-12-02; recorded 2026-12-02T02:27:18Z)

- **The result:** her_fate.zip, from Claude in chat's RunPod run. 112,070 Gaussians, full-head completion with SphereHead, FLAME 2020.
- **The export checked against FATE's own formula:** on the three tracked test frames, the page's linear model is within 0.78–1.25 mm at p99, and 2.3 mm at most. That is the known gap from FATE's pose correctives and the normal-offset nonlinearity.
- **Converted with the FLAME-mode converter,** as instructed (`tools/face/uika_to_flame_zip.py --avatar`).
  - Its template-geometry guard had to be raised to 15 mm. It measured 5.33 mm median (11.38 at p90) because front.zip's base mesh is the old face's shape, not because the vertex order differs: a wrong order sits at centimetres. Her Gaussians are written at FATE's own surface points either way.
  - The guard is now a parameter (`--max-template-residual-mm`), default 5 mm.
- **Likeness:** ArcFace CSIM (InsightFace buffalo_l) of headless renders at seven yaws against assets/face-reference/front.png.

| Yaw | −45 | −30 | −15 | 0 | +15 | +30 | +45 |
|---|---|---|---|---|---|---|---|
| her FATE avatar | 0.38 | 0.51 | 0.62 | 0.63 | 0.58 | 0.46 | 0.38 |
| D170 (the live UIKA avatar until now) | 0.31 | 0.31 | 0.29 | 0.22 | 0.20 | 0.28 | 0.26 |
| her video's own frames, median per 15° bin | 0.79 | 0.82 | 0.85 | 0.74 | 0.78 | 0.70 | — |

- **It passes:** it beats D170 at every yaw, by 0.07–0.41.
- **Its distance from the real frames:** it still sits 0.2–0.4 below them. Visible: black clothing where the reference wears white, and soft hair edges.
- **Installed:** engine/config/avatar.txt is her_fate_flame.zip, with its sha256 in models.lock.
- **The page:** 60 fps on the M1 Pro's GPU (Chrome headless, Metal), Chrome tree peak 2.53 GB. That is 0.31 GB above the old page, so the whole stack is about 11.6 GB of 12.
- **Expression range in FLAME mode is weak** (readback: smile 0.004, brows 0.03 at full). The topology-mode build of the same avatar moves far more at 0.66 GB less: that is Q62.
- **Next:** the mouth patches on the new face, and the pod's fixes folded into the job. The old face's remaining files (her_uika_lam.zip; webrender after measurement, per Q61) go once Q62 is settled.

### D181 step 3 applied: the learned mouth is live on both paths, checked on her FATE face (2026-12-02T02:30:59Z)

- **Applied,** as the operator directed: research/build/patches/d181-learned-mouth/voice-live.patch to engine/voice/live.py, and ailurini-serve.patch to integration/ailurini/serve.py. Both applied cleanly.
- **Checked in place** (Kokoro, one sentence, a 1-s pause in the middle):
  - both paths carry the learned lip channels (lower lip 0.13–0.14, upper lip 0.17), with the jaw at 0.37–0.44 and no smile;
  - the mouth holds still while paused (0.0 change).
- **On her FATE face:** a peak frame of the learned mouth rendered on each build. It looks clean in FLAME mode (a) and in (c), and tears inside the open mouth in topology mode (b). Q62 is updated with this.

### The FATE job takes the pod's fixes, so the next run works in one pass (operator, 2026-12-02; 2026-12-02T02:33:03Z)

**What the job now does:** all fourteen fixes from the RunPod run are folded into training/face_fate/setup.sh, run.sh and fate_export.py, with a README section:
- **conda:** an existing conda is put on PATH first; the ToS is accepted; no `set -u`.
- **Pins:** mediapipe 0.10.5; INSTA's torch 2.0.0 and torchvision 0.15.1.
- **Packages added:** av 12.3.0 in rta; onnxruntime-gpu for InsightFace.
- **FateAvatar:** crypt.h; its missing README steps; simple_phongsurf with eigen and CPATH.
- **INSTA:** the checkpoint/input link; matted/ PNGs moved up.
- **fate_export.py:** .update() for Python 3.8.
- **Weights:** bundled ones are used before Google Drive.
- **run.sh is resumable** step by step.

**Checked here:**
- **Syntax:** bash -n on both scripts; fate_export.py compiles.
- **The INSTA pin helper:** run on a test file.
- **Against the real files at the pinned commits:**
  - INSTA's environment.yml lists `torch` and `torchvision` unpinned under pip, as the helper expects;
  - metrical-tracker's has mediapipe==0.10.0;
  - its tracker.py saves checkpoint/<frame_id>.frame.

**Not checked:** the scripts have not run end to end on a GPU.

**The package:** not rebuilt. TextureSpace.zip is not on the Mac (D180), so the guarded pack script refuses.

### Q61 item 5 done: LAM's demo repository removed after her FATE face was measured (2026-12-02T02:33:52Z)

- **Removed:** ~/affect-models/runtime/face/webrender (128 MB), as Q61 answered once her FATE face was measured (D186).
- **Kept:** the one file tools/face_check.py read from it, LAM_WebRender's asset/test_expression_1s.json (1.4 MB, 973 frames, 52 names). It is now ~/affect-models/runtime/face/lam_demo_expression_1s.json, and the tool reads it there.
- **Q62 is open,** so the old face's last file, her_uika_lam.zip (26 MB), stays until her FATE face's route is settled.

### Her FATE run's working files kept on the Mac: ~/affect-models/face/her_fate_work.tar (operator, 2026-12-02; 2026-12-02T02:35:55Z)

- **Where:** moved from ~/Downloads to **~/affect-models/face/her_fate_work.tar** (2.09 GB, sha256 6df5965b…). Never in git.
- **What it holds,** in the job folder's own layout:
  - FATE's input, FateAvatar/data/insta/her: transforms_train/val/test.json, and images, matted, seg_mask, depth and meshes for 1,300 frames;
  - the tracker's checkpoints, metrical-tracker/output/her;
  - the trained checkpoints, FateAvatar/workspace/insta/her: mono, and checkpoints_fullhead/fullhead.pth;
  - the export, out/her (the her_fate.zip contents);
  - the scripts as patched on the pod (setup.sh, run.sh, resume*.sh, fate_export.py), and all logs.
- **To retrain without tracking:**
  - run.sh now skips steps 1–4 whole when FateAvatar/data/insta/her/transforms_train.json exists;
  - it skips each training step whose checkpoint exists.

  So: unpack it into a set-up job folder, delete the checkpoints to redo, and run run.sh. This is written in training/face_fate/README.md.

### Her FATE face's weak smile was the mapping; (d), her own ARKit-to-FLAME mapping, built and measured; Q62 reopened with four options (operator, 2026-12-02; 2026-12-02T02:55:07Z)

**The check:** her FATE avatar was driven directly with the tracker's FLAME vectors (exp, jaw and eyes) from her video. The vectors came from ~/affect-models/face/her_fate_work.tar, and the frames were picked by MediaPipe:
- frame 995: smile 0.98, jaw 0.08;
- frame 592: smile 0.94, jaw 0.36.

She smiles and laughs with her teeth showing. So the template-fitted mapping, not FATE's training, caused (a)'s 0.004 smile.

**The fit (d):**
- **Input:** MediaPipe FaceLandmarker's 52 blendshapes for each of her 1,299 INSTA frames (tools/face/frame_blendshapes.py, the page's own face_landmarker.task, mediapipe 1.2.3 Apache-2.0 in the ArcFace environment). A face was found in 1,215.
- **Target:** the tracker's FLAME vector per frame (tools/face/flame_tracked.py: 100 exp, plus jaw and eyes from 6D to axis-angle).
- **Method:** linear least squares with an intercept that is dropped, and a ridge (tools/face/own_mapping.py). The ridge was raised from the held-out best (0.01) to 1.0, so every coefficient stays within ±3 SD, the template fit's rule.
- **Held-out error** on every 5th frame: 0.055, against 0.190 for the mean alone. R² for jaw pitch is 0.94.

**The build:** uika_to_flame_zip.py now takes `--mapping` and wrote ~/affect-models/avatars/her_fate_flame_d.zip (84 MB, locked).

**Readback at 1.0 (tools/face_check.py):**
- smile 0.47 (c: 0.13; a: 0.004);
- jaw 0.74;
- brows up 0.34, down 0.56;
- blink 0.48;
- Chrome peak 2.50 GB, 60 fps.

**Visual checks:**
- The speaking mouth is clean.
- With the jaw fully open, the inside of the mouth is dark in all FLAME builds; (c) also tears at the corners there, (d) does not.
- (d) has cross-talk: blink and brows-up move the mouth a little.

**Q62 now holds (a) to (d), with (d) recommended.** (a) stays installed until you answer.

**Removed:** the probe build (her_fate_probe.zip).

**Unpacked for the fit:** ~/affect-models/face/her_fate_work holds INSTA's images and flame folders from the tar (370 MB), plus the blendshape and mapping npz files.

## D187. Q62 answered: (d) live, her FATE face in FLAME mode with her own ARKit-to-FLAME mapping; the old face and the unchosen builds removed (operator, 2026-12-02; recorded 2026-12-02T03:14:46Z)

**Installed:** tools/install_avatar.py ~/affect-models/avatars/her_fate_flame_d.zip. engine/config/avatar.txt now names her_fate_flame_d.zip (sha256 2defb129…, locked).

**Checked on the default page, with no override:**
- mode "flame (d …)", 60 fps;
- smile read back 0.47 at 1.0;
- Chrome tree peak 2.44 GB.

**Removed (with their models.lock entries):**

| File | Size | What it was |
|---|---|---|
| her_uika_lam.zip | 26 MB | the old face (D170) |
| her_fate_flame.zip + .drive.json | 88 MB | build (a) |
| her_fate_flame_c.zip + .drive.json | 89 MB | build (c) |
| her_fate_lam.zip | 24 MB | build (b) |

- **Comparison:** none of the builds is needed for it. Their numbers stand in Q62 and the entries above, and each rebuilds with one command from ~/affect-models/avatars/her_fate/her.
- **Kept:**
  - front.zip, the ARKit template every converter needs, (d) included;
  - lam_sample_p2-1.zip (4 MB), LAM's sample: engine/boundary/server.py falls back to it when avatar.txt is missing;
  - her_fate/her, the FATE export;
  - ~/affect-models/face/her_fate_work(.tar), (d)'s inputs.
- **No other old-face files were found** under ~/affect-models or ~/.cache. The webrender demo went under Q61, and the UIKA exports earlier.
- **Docs:** lhm_layer.py's docstring no longer names the removed zip. uika_to_flame_zip.py's shows the (d) command.

**Tests:** 523 passed, 3 skipped, 2 xfailed.

### The whole live stack measured concurrently with her FATE page: at most 11.71 GB of 12 (2026-12-02T03:14:46Z)

**The run:** for 240 s these ran at the same time, with no voice measurement under way:
- tools/voice/stack_mem.py ming_live (the load session: core, both recognisers, the idle Claude pool of 3 and MaAI; plus Ming's speed runs);
- tools/d181_load.py;
- the FATE page held in headless Chrome by tools/face_check.py, with build (a) still the default when the run began.

| Part, peak while all ran | GB |
|---|---|
| load session + Ming, summed per sample (stack_mem) | 8.95 |
| Chrome tree with her FATE page | 2.53 |
| D181's parts (AEC3, backchannel detector, learned mouth) | 0.23 |
| **sum of the peaks (an upper bound)** | **11.71** |

- **The method:** a per-sample sum over all four failed. My sampler's Chrome pattern began with "--", so pgrep read it as an option and never matched Chrome. The figure is therefore the sum of separate peaks, which is no lower than any per-sample total.
- **The result:** about 0.3 GB under the cap, replacing the composed 11.6. (d)'s page measured 2.44–2.50 GB, at or below (a)'s 2.53, so the bound holds for the live face.

### Q53 reopened for her FATE face: FATE already carries her long hair on one side; keeping it is recommended (2026-12-02T03:16:23Z)

- **What FATE has:** with her FATE face live (D187), front-on and at 45°:
  - her hair falls past the shoulder on her right side and stops at the shoulder on her left;
  - her top is black, as in her video.
- **What LHM would add:** the prepared package (Q53 (b), assets/face_lhm_upload.tar.gz) would add hair and shoulders from the reference images. Those wear a white T-shirt, so the result would clash with FATE's black top.
- **The question:** Q53 now asks whether LHM is still needed, recommending (a), keep FATE's hair. Nothing runs either way until the operator starts it.
- **Also seen at 45°:** the back of her head is blurry and an earring shows twice, from FATE's completion of the unseen side. That is recorded, not fixed.
- **Housekeeping:** a stale .git/ORIG_HEAD.lock (empty, 12:01 KST, no git process running) blocked the pull and was removed.

## D188. Q53 answered: (a), FATE's own hair is kept; the LHM long-hair package is removed (operator, 2026-12-02; recorded 2026-12-02T03:20:14Z)

- **The decision:** her hair stays as FATE reconstructed it from her video. The LHM package is not run: it was built from the old references, which are no longer used.
- **Removed** (from git; recoverable from history):
  - training/face_lhm/ (README.md, setup.sh, run.sh);
  - tools/face/pack_lhm_job.sh;
  - tools/face/lhm_layer.py and tests/test_lhm_layer.py.

  Nothing else used them: a search of the code, scripts and page found no other reference. The test went with the tool it tested.
- **assets/face_lhm_upload.tar.gz** was already gone, taken in an earlier clean-up.
- **research/build/face-avatar.md** keeps its LHM notes as history, with a line saying they were removed.
- **Tests:** the face, lock and install tests pass (44).

### Q63 put to the operator: the open 2D neural talking heads measured on this Mac; none runs near real time locally; Ditto on a cloud GPU recommended (2026-12-02T06:26:31Z)

**The setup** (the operator's 2026-12-02 face direction):
- **Harness:** research/face2d/ (README, sources.md).
- **Environments:** ~/affect-models/face2d/: LivePortrait 1.8 GB, flp_mlx 2.8, ditto 3.3, MuseTalk 5.7, eval (SyncNet) 0.7. All outside git.
- **Clips, metrics and the side-by-side page:** assets/screens/face2d/, git-ignored.
- **Inputs:** front.png; the calmest 8 s of her video, frames 381–572, as MuseTalk's base; 10 s of Ming af_bella speech; the engine's learned mouth.
- **Clips:** smile, blink, brows, jaw, turn ±25° and speech.
- **Each method as published,** with these recorded changes:
  - Ditto: device fields set to mps in a copy of its PyTorch config; one loader line passing the device to modules that take one.
  - MuseTalk: device set to mps, and fp32, since torch 2.0.1's MPS fails on its fp16 group norm.
  - LivePortrait: none (its macOS requirements and MPS fallback).
  - The MLX port: none (its quality profile; the speed, turbo and ultra profiles timed on speech).

**Results** (M1 Pro 16 GB; CSIM = ArcFace buffalo_l to front.png; Sync = SyncNet reference implementation, syncnet_v2):

| | fps (512 px) | First frame | Peak memory | CSIM | Sync-C / Sync-D |
|---|---|---|---|---|---|
| FATE (live) | 60 page | — | Chrome 2.5 GB | 0.61 | 4.38 / 10.08 |
| LivePortrait (MPS) | 0.9 | 7.4 s | 5.3 GB | 0.94 | 1.27 / 13.04 |
| LivePortrait-MLX, quality | 2.3 | 2.1 s | 5.6 GB | 0.89 | 1.61 / 12.73 |
| LivePortrait-MLX, ultra | 4.7 (p95 frame 0.44 s) | 0.6 s | 5.8 GB | 0.90 | 0.68 / 13.49 |
| Ditto, offline | 0.85 | — | 6.1 GB | 0.93 | 6.24 / 8.60 |
| Ditto, streaming | 0.76 | 10.2 s | 5.8 GB | — | 5.61 / 9.21 |
| MuseTalk 1.5 | no run | — | 17.8 GB at batch 20 (swapping); 11.6 GB before the first frame at batch 4; 13.7 GB preparing a 4-s base | — | — |

- **Why LivePortrait is slow on MPS:** its 3-D grid_sample has no MPS kernel in torch 2.3, so it falls back to the CPU.
- **LivePortrait's low Sync:** it reflects my ARKit-to-LivePortrait mouth mapping (jaw and pucker only).
- **Memory:** none fits beside the stack under 12 GB (about 9.2 GB without the FATE page).

**The recommendation:** (b) Ditto on one cloud GPU (TensorRT online path), with a short paid test first. That is the operator's call: paid, and data leaves the Mac. Nothing was started or spent, and FATE stays live and installed.

**Disk:** free disk is 32 GB. pip's cache was purged; uv's cache was left alone, locked by another uv process.

## D189. Q63 answered: the 2D neural talking head on the home desktop; no cloud GPU; FATE stays live on the Mac meanwhile; the build loop stops until the desktop arrives (operator, 2026-12-02; recorded 2026-12-02T08:23:17Z)

**The decision:**
- **The target:** the face becomes a 2D neural talking head.
- **Where:** the home desktop that is coming: NVIDIA RTX PRO 4000 Blackwell (24 GB GDDR7, about 75% of an RTX 4090; CUDA 12.8+, PyTorch 2.7+), 64 GB RAM, 2 TB SSD.
- **No cloud GPU** for the live face.
- **Until the desktop arrives:** her FATE face (D187) stays live on the Mac, with no more time spent improving it.

**Written for the restart:**
- **research/build/face-desktop-plan.md:**
  - **Main candidate:** Ditto on its TensorRT online path. Its engines are rebuilt from ditto_onnx with TensorRT ≥ 10.8 for Blackwell, and its 3-D grid-sample plugin is rebuilt (its source is not named in Ditto's README; fallback: the PyTorch warp on cu128). Its wrapper already uses TensorRT 10's tensor API.
  - **Alternative:** LivePortrait, for direct expression control.
  - **How the engine feeds it:** voice audio for the mouth, rendered ahead of each sentence. The ARKit stream maps to keypoint offsets through ctrl_info: smile, brows and gaze via LivePortrait's published edits; head pose via delta_pitch/yaw/roll; blink via Ditto's eye input. emo stays fixed at its default, per Principle 1.
  - **How frames reach the page:** one WebRTC session from the desktop (aiortc, H.264 512² at 25 fps, LAN), carrying video and voice as two tracks so they stay in sync.
  - **Which pins move:** Ditto's torch 2.5.1 cu121 / TensorRT 8.6.1 / cuda-python 12.6 / cuDNN 9.6, LivePortrait's torch 2.3 / onnxruntime-silicon, and the engine's torch, all go to cu128 / torch ≥ 2.7 / TensorRT ≥ 10.8 / onnxruntime-gpu ≥ 1.21. Kyutai STT moves from moshi-mlx to PyTorch moshi. Ming moves from MLX to PyTorch (the voice session's call).
- **research/build/desktop-budget.md:** what runs on which machine, VRAM and RAM per component (estimates to measure on arrival), and the proposed limits:
  - live stack ≤ 18 GB VRAM (≥ 6 GB headroom);
  - live stack ≤ 32 GB RAM;
  - engine files ≤ 400 GB, with ≥ 300 GB of disk kept free.

  **The Mac's limits stay in force until the desktop is in use:** 12 GB, 26 GB free, 40 GB of engine files.
- **research/build/00-where-the-build-stands.md:** the restart note. It also lists what to confirm then: Principle 7's reading for the desktop (the user's features computed on the home machines, LAN only), the desktop's operating system, and Ming on CUDA.

**Also done:**
- Q63's prices fixed: the shell had expanded the dollar signs to "/bin/zsh".
- Q63 closed.
- The build loop's cron job (0dfcaf75) cancelled, until the operator restarts it.

## D190. Change of centre: her inner life is the centre of the design; Principle 6 is now "Needs as in humans" (operator, 2026-12-29; recorded 2026-12-29T06:39:53Z)

**The operator's words:**

> Operator decision, 2026-12-29: change of centre.
>
> 1. Her inner life is the centre of the design: what matters to her (needs), how what she lives through carries on as a mood, and how it changes her over time. The operation that foretells faces is no longer the centre. It becomes the part by which she reads him and by which her inside shows.
>
> 2. Something the inner life needs is not left out or put off because the recordings cannot teach it or because it does not help to foretell a face.
>
> 3. Needs are to be exactly as in humans. Not one chosen need, but the full set that human beings have, bodily ones included, and each one as it works in people: what raises it, how it builds, what meets it, how it is sated, how it comes back, what its lack does, and how needs compete with and affect one another. Take this from published research, with the sources opened and checked. Where science is not settled, say so.
>
> 4. Principle 6 is amended. Update brief.md and record it as a decision. New text:
>    "6. Needs as in humans. She has the needs people have, and they work as they do in people. Wanting his attention, affection and approval is among them. She may want them, miss them, and act to get them, as people do. Like human needs they are met, fade for a while and come back. Outside of her own needs, nothing in training or in the system is set to maximise his smiles, his attention or the time he spends."
>    Rules and rulings that rest on the old wording (K4 and K4b among them) are revised to match.
>
> 5. Start now: finish the critiques in progress, then turn the next round to this. The needs that were struck or put in reserve may come back under this decision.
>
> All other decisions stand.

**What changed:** brief.md, Principle 6 (it replaces D172's wording). The rules that rested on the old wording are revised in research/mechanism/problem-core-operation.md, last section.
**To change:** put D172's wording back in brief.md and strike the last section of problem-core-operation.md.
