# Critique of the measurement spec "does a person's face before speaking foretell what they then say?"

Independent critic; I did not write the spec. Read in full: measurements/face-foretells-words.md; candidates/critique-face-led-speech-failures.md (§4 in full, and F6, F7, F12); candidates/face-led-speech.md §6; DECISIONS.md D70, D95, D97, D117, D118, D124, D126, D127, D129, D134, D135; research/build/m3-pilot.md, m3-events.md; notes/mac-m3-measured-dyad-facts.md; seamless-interaction.md; seamless-interaction-limitations.md; research/machine.md; engine/config/models.lock; engine/dyads/reduce.py (AU_MAP); eval/registry.py; questions.md Q15. Numbers marked (est.) are my estimates from the stated rates, not measurements. The Mac can replace each one by a count on the train side in minutes.

## Summary

**Verdict: ready after the listed fixes. Not ready as written.**

The question is the right one, and most of the critique's corrections are present in name. Five problems would decide the result before any face is read:

1. **The distractor rule cannot be met.** Seven same-type, length-matched, same-opening-class, topic-banded utterances by the same person within ±60 s do not exist. A person has about 2–3 turn-taking replies per minute, and about 1 in 10 of them passes the other filters. About 0 % of onsets survive (Finding 8).
2. **The window reaches past the silence.** The window starts at −3.0 s, but only 1.5 s of own silence is required. For many onsets, [−3.0, −1.5) is the person's own previous speech, which is the articulation leak the correction was meant to close (Finding 6).
3. **The fix for double-counted context looks applied but is not.**
   - The term −log p(face | X) is the same for every candidate, so it cancels in the 8-way choice. Whether context is double-counted depends entirely on how X enters the face model, and the spec does not say.
   - The text model is unnamed. The only text model installed locally is the Kneser–Ney trigram, which is q_pop itself.
   - The text model's temperature is not fitted. A language model's summed log-probabilities differ by tens of nats between candidates, so a face term with a single weight cannot move the choice. That biases the result toward zero (Findings 1–3).
4. **No positive control.** If S1 failed, it could not be told apart from a broken pipeline (Finding 16).
5. **The sealed predictions are not well formed.**
   - S1 does not refer to the surrogates.
   - None of the predictions has an interval definition or an inconclusive zone.
   - S2's "polarity control" is ambiguous. Polarity is already matched out of the primary by the opening-class rule.
   - S4 inherits the M3 degeneracy that the critique identified: D129's weak coupling means residualising on the partner's face removes almost nothing, so S4 passes by construction.
   - The informative mimicry test (a) is not sealed (Findings 13–15).

**Power is not the problem.** With the fixes, about 4,000–4,700 test onsets from 41 people survive (est.). The person-level 95 % half-width is about 0.02 bits (est.). S2 at 0.10 bits can therefore be decisively rejected if the true gain is near the 0.02–0.09 bits the critique expects, and passed only if the true gain is about 0.125 bits or more (Finding 12).

**Rules.** The spec breaks no rule as written, but it must say three things:
- the text model runs locally;
- Claude through the CLI is excluded, because the Seamless transcripts would leave the Mac (D70, D95);
- the fitted face model is an instrument that the engine never loads (Q15, and the critique's F12).

## 1. Is each correction of the critique's §4.4 applied?

| §4.4 item | In the spec? | What is missing |
|---|---|---|
| 1. Score log p(face \| e, X) − log p(face \| X) against the strongest text model; report q_pop too | **In form only** | The second term cancels within a candidate set. How X enters the face model is unspecified. The text model is unnamed, and none suitable is installed. No text temperature is fitted (Findings 1–3). |
| 2. Score through the runtime channel; label 10 Hz as the upper reference | **Partly, and inconsistent** | §2 says "the same window" at 1 Hz; Tests says "the 1-Hz, 10-s version". A 10-s window holds the person's own earlier speech. The low-pass filter is not stated to be causal (Finding 7). |
| 3. Onset hygiene: turn-initial onsets, silence, guard band, JawDrop check, VAD or word times | **Partly** | 1.5 s of silence for a 2.7-s window (Finding 6). "Word times or VAD" is left as a choice, which is a forking path. The JawDrop check is undefined and, if applied per onset, selects on the face (Finding 10). |
| 4. Matched distractors | **Copied verbatim** | Infeasible (Finding 8). "Type" and the topic band are undefined. Past distractors sit verbatim in X (Finding 9). |
| 5. Yes/no and polarity control | **Yes** | Largely redundant with opening-class matching. S2 does not say which variant it uses (Findings 9, 14). |
| 6. Surrogates | **Listed** | They play no part in any sealed prediction. The "±30 s other onset" often does not exist. The "within-class shuffle" is undefined. The prompt-hash covariate is constant within a within-conversation set (Findings 11, 13). |
| 7. Replace M3: (a) echo intensity; (b) raw against residualised; (c) nonlinear, to 10 s | **Listed** | (a) is not sealed. S4 is placed on (b), which is degenerate (Finding 15). |
| 8. Pre-registered effect size; report per channel and per utterance class | **Threshold yes; per-channel and per-class reporting no** | The interval and bootstrap are not defined. The threshold's meaning depends on K and on the distractor rule (Finding 14). |
| 9. Fit-time pooled correlation with the partner's face through his words | **Yes, vaguely** | This is F6's concern about the agent's display. For a measurement of people it should be defined or dropped (Finding 19). |
| §4.1: lock the sentence encoder (A17); dedupe identical short tokens | **Dedup yes; encoder no** | e is never defined (MiniLM-64 per D126/D134?). |
| Original M controls: partner's face instead of own; mouth channels dropped; post-onset window | **Dropped** | The partner-face control is the only direct test of shared context. Mouth-dropped and post-onset are needed as articulation checks and as a positive control (Findings 4, 16). |

## 2. Findings, each with its fix

### Estimand and estimator (question 1)

**Finding 1. −log p(face | X) cancels; the double-count fix rests on an unspecified conditioning (serious).**
- Within one onset's candidate set, log p(face | X) is the same constant for every candidate, so the softmax over candidates ignores it.
- The only thing that removes the double count is p(face | e, X) conditioning on X at least as richly as the text model does. If X enters weakly (a bag of words, the last utterance only), the face term acts as a proxy for context the text model missed: the listener smiled because the joke was funny, and the language model missed the joke.
- The measured gain then equals I(F; U | X) plus the part of I(X; U) that the text model lost and the face recovers. That is neither a lower nor an upper bound on the estimand.

**Fix.**
- State the face model's X input exactly. It should be the text model's own representation at the onset (its final hidden state, PCA to 64 dimensions), fitted on train people.
- Add a text-model ladder as a diagnostic: the gain over q_pop, over a small language model and over the chosen model.
- If the gain falls by more than half from the trigram to the chosen model, the face is partly proxying context, and the result is reported as an upper reference, not as the estimand.

**Finding 2. One weight, no text temperature: not calibrated, and biased toward the null (serious).**
- A language model's summed log-probabilities over 10–15-token candidates typically differ by 5–30 nats, so the text-only 8-way posterior is nearly one-hot and often confidently wrong.
- With only the face weight w fitted, the face term cannot move such sets. The text arm's log-loss is dominated by heavy-tailed confident errors, which costs power.
- Conversely, if the face term correlates with the language model's length or frequency bias, it can "gain" by correcting the text model's miscalibration.

**Fix.**
- Fit the text arm's own temperature τ₀, and length normalisation if used, on val people.
- Fit (τ, w) for the combined arm on val.
- Report held-out log-loss in bits for both arms. "Calibrated" means exactly this, and the spec should say so.

**Finding 3. "The strongest local text model available on the Mac" does not exist yet (serious, fixable).**
- Installed (models.lock): MiniLM-L6, which is an encoder and gives no likelihoods; Whisper-small and Kyutai STT, which are audio-conditioned decoders, with no audio transferred (D118); and the KN trigram words model (D126, D134: perplexity 34.6 on seen text), which is q_pop.
- So the "strong baseline" as written collapses to q_pop, the weak baseline the critique rejected.
- Claude Haiku 5.5 (the pinned `claude_model`) is the strongest text model the project can call, but it is ruled out three ways:
  - it runs off the Mac, so the Seamless transcripts would leave it (D70 "Download to this Mac only"; D95 "on the operator's Mac only");
  - the CLI gives no token log-probabilities;
  - the call cap is about 450 calls a day (D97).

**Fix.**
- Name and pin a local open-weights **base** model, not an instruction-tuned one, for calibrated log-probabilities of conversational text. A 3–4B model at 4-bit through MLX (mlx-whisper already uses MLX) needs about 2–2.5 GB of weights. A 7–8B model at 4-bit needs about 4.5 GB and is too close to the 6-GB per-run cap once the face model and data are loaded.
- Add it to models.lock (A17). The download is allowed by D97 item 4. Disk: 22.4 GB usable minus about 3.8 GB of reduced Seamless.
- Feasibility (est.; measure on 20 train conversations first):
  - Prefill on an M1 Pro is roughly 400–600 tokens/s for a 3B model and roughly 150–250 tokens/s for a 7B model.
  - **With prefix caching** (one pass per conversation, branching at each onset to score the 8 candidates of about 15 tokens each): about 4,000 tokens per conversation; about 1,100 val and test conversations, so about 4.4 M tokens; about 2–3 h for 3B, about 5–8 h for 7B.
  - **Without caching:** about 8 × 470 tokens × about 10,000 onsets, so about 37 M tokens; about 20 h for 3B, about 2 days for 7B.
  - The hidden-state features for X (Finding 1) on a 5,000-conversation train subsample: about 5 M tokens, so about 3 h for 3B.
- So a 3–4B base model with prefix caching is feasible. State it in the Budget.

**Finding 4. The estimand includes context the transcript lacks (limitation; state it and test the part that can be tested).**
- Before a turn-initial onset, the listener's face reacts to the partner's voice and face, neither of which is in X.
  - No audio features were transferred.
  - The partner's face is available but is not used as a control.
- "Beyond a strong text model" is therefore not "beyond the conversation". A pass shows the face carries information beyond the transcript, part of which may be the partner's prosody and face read through the listener.

**Fix.**
- Restore the original M's control "the partner's face instead of one's own" (the same window and model), and report the gain of one's own face over (text + partner's face).
- Optionally, under D95, transfer the partner's pitch and loudness numbers and condition on them.
- State in the outcome table that an S2 pass bounds a plan preview from above and does not establish one. The critique's §4.2 already says M cannot separate one plan from common cause.

**Finding 5. A cleaner estimator: discriminative scoring, design-like candidates, and a paired surrogate (recommendation).** A high-dimensional density model (22 channels × 27 frames), with the frame-overcounting problem of the critique's §4.3 item 8, is the wrong instrument for an 8-way discrimination. Proposed primary:
- **Candidates.** The true utterance plus 7 continuations sampled from the local language model given X, rejection-sampled to the same opening class and to ±30 % in words, and deduplicated (normalised string, and MiniLM cosine > 0.95).
  - This mirrors the design's selection among drafts, keeps every eligible onset (no attrition), and needs no topic band.
  - With exact models and negatives drawn from p(u | X), the true index is exchangeable, and the face arm's log-loss gain is an InfoNCE-type lower bound on I(F; U | X), at most log₂ 8 = 3 bits.
  - With language-model negatives it is an approximation. Say so, and call it "identification information among drafts", not mutual information.
- **Scorer.** Softmax over candidates of τ·log q(e | X) + s₀(e, X) + s_θ(f, e, X), where s_θ = g(f)ᵀ W h(e, X) is low rank. It is trained on train people with the same candidate construction.
  - The baseline arm is τ₀·log q + s₀′(e, X), the same contrastive training with the face removed. That absorbs any "human versus language-model text" shortcut, so it cannot count as face gain.
- **Paired surrogate.** Primary statistic = gain(true face) − gain(near-in-time face swap, same candidate set). This removes any remaining candidate-only bias.
- **Secondary (set-free) cross-check.** The held-out Gaussian predictive gain on the content embedding, I(F; φ(U) | X):
  - fit φ(U) ≈ μ(X) + B g(f) against φ(U) ≈ μ(X) on train people;
  - report bits on test (equivalently, cross-validated canonical correlations of the face residual against the content residual).
  - It needs no distractors, uses every eligible onset, and does not depend on K.
- **Sensitivity arm.** If language-model drafts are rejected, use real utterances of p from p's *other* conversations (different prompt hash), matched on type, length, opening class and relative position in the conversation (±10 %). Each person has about 21 test conversations (874 files / 41 people), so 7 matches are available for over 90 % of onsets (est.).

### Leaks and survival (question 2)

**Finding 6. Window longer than the required silence (serious; articulation).**
- The window is [−3.0, −0.3) and the silence requirement is ≥ 1.5 s. An onset with 1.6 s of silence has 1.4 s of the person's own previous speech in the window. The speaking face is mostly articulation (JawDrop r 0.27), and the previous speech is topically continuous with the next utterance. This is exactly the critique's §4.3 item 4.

**Fix.**
- Require ≥ 3.3 s of own silence (window plus a 0.3-s margin), with silence defined as no VAD speech *and* no transcribed words.
- Transfer the VAD files (about 1 KB per file, about 23 MB for all 22,624; covered by D95). Word times alone miss untranscribed backchannels and short vocalisations.
- Choose one silence source before sealing. VAD and words together are recommended.

**Finding 7. The runtime-channel version is inconsistent, and a non-causal filter leaks the onset (serious).**
- §2 uses "the same window" at 1 Hz, which is 2–3 samples. Tests uses "the 1-Hz, 10-s version". A 10-s window needs 10 s of silence, which few onsets have, or else it includes the person's own speech.
- A zero-phase 1-Hz low-pass applied to the whole stream spreads about 1 s of post-onset articulation back into [−1.3, −0.3).

**Fix.**
- Runtime version = the same [−3.0, −0.3) window, a **causal** 1-Hz low-pass computed only from frames before −0.3 s, sampled at 1 Hz.
- Label it "the information available at 1 Hz in people", not the agent's r. The agent's quantisation and residualisation do not apply to human faces.
- Drop the 10-s version, or run it only on onsets with ≥ 10.3 s of silence and report that count.

**Finding 8. The distractor rule is infeasible; estimated survival (serious).** About 61 utterances per conversation means about 30 per person, and turn-taking replies are perhaps half of them, so about 11–15 per person per conversation, about 2.8 per minute.

| Step (per person, per conversation, test side) | Fraction kept (est.) | Remaining |
|---|---|---|
| Person's utterances | – | about 30 |
| Turn-initial (previous word by the partner) | about 0.5 | about 15 |
| ≥ 3.3 s own silence (Finding 6; ≥ 1.5 s would keep about 0.7) | about 0.55 | about 8 |
| Not a backchannel (rule to be defined) | about 0.8 | about 6.5 |
| Interaction passes the timing check (Seamless: about 10 % misaligned) | about 0.9 | about 5.8 |
| ≥ 80 % valid face blocks in the window | about 0.9 | about **5.2 eligible onsets** (about 17 % of utterances; about 4,500 on the test side) |
| 7 matched distractors within ±60 s (about 5.5 same-type replies in range × about 0.4 length × about 0.45 opening class × about 0.5 topic band, so about 0.5 matches expected) | **about 0** | **about 0** |
| The same, over the whole conversation (about 10 replies, so about 0.9 matches) | about 0 | about 0 |
| Language-model drafts, or the other-conversation pool (Finding 5) | about 0.9–1.0 | about 4,000–4,700 onsets |
| S2's polarity-removed subset (first three words without yes/no/backchannel tokens) | about 0.55–0.65 | about 2,300–3,000 |

**Fix.** Replace the ±60 s same-conversation pool (Finding 5). Before sealing, count eligibility and distractor feasibility on the **train side** (no test people needed, as in D124's data check), and seal K and the matching rule from those counts.

**Finding 9. Past distractors sit verbatim in X; polarity is matched twice; "type" is undefined (serious).**
- A distractor from −60 s to 0 s appears in the transcript so far. A language model scores a verbatim repeat by its copy behaviour, which is a text-model artefact, and the face model's conditioning sees it as already said. Use only candidates absent from X: drafts, other-conversation utterances, or same-conversation utterances after the onset.
- The opening-class match already removes word-1 polarity from the primary, so the outcome row "S1 holds, S2 fails → polarity" cannot occur as described.
  - Define the primary as "beyond opening class".
  - Make the polarity-removed subset (words 1–3, from a fixed lexicon that also covers "not really", "exactly", "I don't think so") the S2 subset.
  - Keep the head-dropped version as a sensitivity.
- Define "type" mechanically, from timing and lexicon, never by a classifier:
  - backchannel = ≤ 2 tokens from a fixed lexicon, with the partner continuing within 1 s;
  - continuation = the same speaker within the 1-s turn gap (`voice_features.turn_gap_s`);
  - turn-taking reply = everything else.
- Define "utterance": the first transcript segment of the turn, or its first N words. The pre-onset face can preview only the beginning.

**Finding 10. The timing check selects on the face; the guard band is marginal (serious, fixable).**
- If "onset disagrees with JawDrop's rise" is checked per onset, onsets whose jaw was already moving (laughing, smiling, an aborted start) are dropped selectively. That is selection on the pre-onset face, correlated with laugh- and backchannel-initial content.
- Aligner errors of 0.1–0.3 s against a 0.3-s guard leave the window's last block at the edge of articulation, and anticipatory lip shaping for the first phoneme begins about 0.2–0.5 s before acoustic onset (general knowledge).

**Fix.**
- Apply the check **per interaction**: the median lag, over all of p's onsets in the interaction, between word start and the 30-Hz JawDrop rise (a fixed threshold, defined before the run); drop the interaction if |median| > 0.3 s.
- Report the gain against window end (−0.0, −0.3, −0.5, −1.0 s) and with the articulator channels dropped. Fix the articulator set before the run, from AU_MAP: JO, PUK, FUN, LS, LPR, LRO, CHR.
- Pre-register the rule: if the gain at guard 0.5 s is more than 1 standard error below the gain at 0.3 s, S1 and S2 are scored on the 0.5-s version.

**Finding 11. Prompt reuse, phase, identity, duplicates and actors (moderate).**
- **Prompt.** Within a same-conversation set, the prompt hash is constant, so "as a covariate" does nothing. It matters only if candidates come from other conversations; then require a different prompt hash. Keep the prompt-disjoint split: train conversations whose prompt hash occurs in test are dropped from fitting. It costs a large share of train, but it is a sensitivity analysis only.
- **Phase.** Same-conversation drafts carry no phase difference. For the other-conversation pool, match relative position (±10 %).
- **Surrogate availability.** About 1.3 eligible onsets per minute (est.) means a "±30 s other onset" exists for only about half of onsets. Use any silent listening window of p within ±30 s (same length and silence rule, not overlapping the true window), and report coverage. Define the "within-class shuffle" or drop it; the face-swap surrogate already covers it.
- **Identity.** Seamless warns that participant IDs are sometimes split and sometimes merged, so person-disjointness can fail silently. As a sensitivity analysis, drop test people whose per-person mean face and head vector lies closer to some train person than the 1st percentile of between-person distances.
- **Actors.** Improvised sessions include professional actors. Report naturalistic and improvised separately, and let **naturalistic** carry the decision (the agent's partner is an ordinary person). Improvised is a replication.
- **Duplicates.** Deduplicate by normalised string and by embedding cosine, both against the true utterance and among candidates.

### Power (question 3)

**Finding 12. Power is adequate if about 2,500 or more onsets survive; the binding risk is bias, not variance.**
- **Assumptions (est.).** 41 test people (D124), about 21 conversations each. Per-onset SD of the log-loss gain about 0.4 bits (the critique's simulation gives 0.22–0.49). Between-person SD of the true gain about 0.04 bits.
- **SE of the person-weighted mean:**
  - S1 sample (about 110 onsets per person): about 0.0085 bits;
  - S2 subset (about 65 per person): about 0.010 bits;
  - naturalistic stratum alone: about ×1.3.
- **S2 (lower bound ≥ 0.10):**
  - If the true gain is about 0.03, the upper bound is about 0.05, so S2 is **decisively rejected**.
  - 80 % power to pass needs a true gain of about 0.10 + 2.49 × 0.010, about **0.125**.
  - True gains between about 0.08 and 0.12 are inconclusive; say so in the table.
- **S1** detects about 0.02 bits. Any residual leak of that size will "pass", so S1 must be against the surrogate, with an equivalence bound (Finding 13).
- **Positive control P1 (yes/no head cue).**
  - About 4 % no-type openings, so about 180 no-type onsets; AUC for d′ 0.6–1.4 is about 0.66–0.84, SE about 0.025, so detectable.
  - Yes-type openings, d′ 0.3–0.7: AUC about 0.58–0.69, detectable.
  - The pilot effects were measured *around* the words, so the effect before onset may be smaller. P1 can fail for real reasons, which is why P0 is also needed (Finding 16).
- **Cluster dependence.** Test people share conversations. Add a bootstrap over connected components of the partner graph as a sensitivity.
- **Optional, increases power without touching test.** A 5-fold person-disjoint cross-fit on train people (about 1,200 people) before sealing, used to set the predicted values. Test then confirms.

### Predictions and outcomes (question 4)

**Finding 13. S1 is not against the surrogates and has no null bound.** "> 0 at the person-level lower bound" passes on a 0.01-bit leak, and its failure cannot be told from low sensitivity. **Fix:** S1 = gain(true) − gain(face swap), with a 95 % percentile bootstrap over people (2,000 resamples, seed 0, as in F16). Pass if the lower bound > 0. "No preview" if the upper bound < 0.02 bits (the critique's "few hundredths"). Otherwise inconclusive.

**Finding 14. S2 is ambiguous, and its threshold is set-relative.**
- "Beyond the polarity control" names two variants (yes/no removed; head dropped).
- 0.10 bits means one thing among 8 language-model drafts and another among 8 other-conversation utterances.

**Fix.**
- S2 = the S1 statistic on the polarity-removed subset, all channels, with the guard set by Finding 10's rule. Head-dropped and articulators-dropped are sensitivities, reported with the size of their change.
- Record the author's **predicted value** with an interval (the critique's §4.3 suggests 0.01–0.05 beyond polarity) separately from the **decision threshold** 0.10.
- Tie the threshold explicitly to K = 8 and to the candidate rule. A change to either is a new test id.
- Report per channel group (brow, eyes, mouth, head, gaze) and per utterance class, as item 8 asked.

**Finding 15. S3 and S4 are ratios of possibly null quantities; S4 is degenerate; mimicry (a) is unsealed (serious).**
- If the 10-Hz gain is about 0, S3's ratio is noise. Condition S3 on S1 passing, and use the bootstrap of the ratio.
- D129: only 6 face pairs couple, all in the smile group. Residualising on the partner's face (linear, lags 0–3 s) therefore removes little variance, raw ≈ residualised, and **S4 passes by construction**. This is the M3 degeneracy again.
- The residualisation also removes shared context carried by the partner's face, so an S4 failure would not identify the echo.

**Fix.**
- Seal mimicry (a): the gain from adding the echo-intensity feature (partner smile × listener smile at lags of 0–3 s, on the smile pairs) to the face scorer. Mimicry commits if its lower bound > 0.
- Report for (b) the fraction of face variance that the residualisation removes, and declare (b) uninformative if that fraction is < 5 %.
- Condition both on S1.

**Finding 16. No positive control (serious).** A null result is uninterpretable without one. Add two, scored before the S tests:
- **P0, pipeline.** The window [0, 1.0) s after onset (articulation, the original M's "talking heads" control), same candidates and scorer. It must give a lower bound > 0, and a point estimate well above S1's null bound. If P0 fails, the scorer or alignment is broken: nothing is scored, and a new test id is issued after the fix.
- **P1, known small cue.** On a set with opening class *not* matched, the head-only scorer's gain has a lower bound > 0, and the no-type-opening AUC from pre-onset yaw 1–4 Hz power has a lower bound > 0.5.
  - If P0 passes and P1 fails, S1 is still scored, but an S1 null is reported as "below the instrument's sensitivity for sub-second head cues", not as "no preview".

**Finding 17. The outcome table lists only failures, and some rows are wrong.**
- The table has no pass rows and no inconclusive rows.
- "S1 holds, S2 fails → polarity and type": type and opening class are matched out, so this outcome means "information beyond text exists but is below what a core needs".
- "S1 fails → the face can only follow words" overclaims for 4-min stranger conversations scored through AU estimates at 10 Hz. Say "no population-decodable preview in these data".
- Corrected table in §4.

**Finding 18. Forking paths.** Each of these choices, left open, changes the result:
- word times or VAD;
- 10-Hz versus 1-Hz;
- two polarity variants;
- naturalistic versus improvised;
- the guard band;
- the density model's form ("a small conditional density model", unspecified);
- the encoder e;
- the topic band ("a fixed band", no numbers).

**Fix.** Fix every one before sealing, or give a mechanical rule. Name exactly one primary analysis. Every other analysis is a sensitivity, with the rule for disagreement written beforehand (for example, "S2 pass, not robust" if the naturalistic stratum or the prompt-disjoint split has a point estimate < 0.10).

**Finding 19. Fit-time report (item 9).** "The face model's pooled correlation with the partner's face through his words" is F6's concern about the agent's display generator, not about a measurement of people. Either define it (the correlation, over train onsets, between s_θ's preferred-candidate embedding and the partner's concurrent smile channels) or drop it.

### Rules (question 5)

**Finding 20. No rule is broken as written, but five things must be stated.**
- **Emotion labels (D70, K13, A13).** Not read. State that the A13 loader and denylist are in force, that `emotion_*` is never opened, and that no sentiment or emotion classifier runs on the text: type, opening class and polarity come from fixed lexicons and timing. A17 already refuses an unlisted model, such as a sentiment pipeline.
- **Data leaving the Mac (D70, D95, A16).**
  - The text model must be local, and Claude is excluded (Finding 3).
  - The language-model process runs offline after its one download.
  - Only summary numbers and the registry entries are committed (as in D135). No transcripts, utterances or per-onset rows go to git. Seamless is CC BY-NC, and the repository is pushed.
- **Q15.**
  - This measures a human regularity. It does not score a generated face against human faces, so Q15's ban does not apply directly.
  - S2 decides whether a design class has its human precondition. It must not be used to rank cores by how human their face–word statistics look.
  - The fitted face scorer must never become the agent's display generator. That is the critique's F12 "talking head conditioned on drafts", which the brief rejects. Like D129's file, it is not loaded by the engine.
  - Note that eval/registry.py describes its criteria as being "on internal-state readouts". These readouts are human-data measurements, so register them under their own id prefix (for example `M.face_words.*`).
- **Split discipline.**
  - Seal with eval/registry.py before this pipeline opens any test file (start_run timing).
  - Make every choice (filters, guard, K, scorer, text model) on train or val.
  - Test people are read once.
  - 41 test people is below the 50 of D124. State the shortfall.
- **Operator gating.** Held until C1/C2 are answered, as the spec says. The one model download and the VAD transfer are within D97 item 4 and D95, but they should be named in the hand-off.

**Finding 21. The budget is not stated as machine.md requires.**

**Fix.** State peak memory (≤ 6 GB: a 3–4B 4-bit language model at about 2.5 GB, plus the scorer and data), disk (model 2–2.5 GB, VAD 23 MB, features under 1 GB), and run time with prefix caching (Finding 3: about 3 h of language-model features on train, about 2–3 h of val and test scoring, under 1 h of draft sampling, scorer fits under 1 h; about 8 h in all, est.).

## 3. Corrected sealed predictions

All are registered in eval/registry.py before the run, under one id each (`M.face_words.<name>.v1`).
- **Statistics.** All are on test people, each person weighted equally, with a 95 % percentile bootstrap over people (2,000 resamples, seed 0).
- **"Gain".** Held-out log-loss of the face arm minus the face-free arm, in bits per onset. Both arms have temperatures fitted on val (Findings 2, 5).
- **"Net gain".** The gain minus the same-set gain with the near-in-time face swap.
- **Primary analysis.** Naturalistic plus improvised pooled, K = 8 language-model drafts, window [−3.0, −0.3) s, ≥ 3.3 s silence by VAD and words, all 22 channels at 10 Hz.
- **The decision.** It rests on the naturalistic stratum where the two disagree.

| Id | Readout | Pass | Null / fail | Otherwise |
|---|---|---|---|---|
| **P0** (gate) | Gain, window [0, 1.0) s | lower bound > 0 | pipeline broken: nothing below is scored | – |
| **P1** (sensitivity) | Head-only gain, opening class unmatched; no-type AUC from pre-onset yaw | both lower bounds > 0 (gain) and > 0.5 (AUC) | an S1 null is read as "below head-cue sensitivity" | – |
| **G** (guard rule) | Net gain at guard 0.5 s against 0.3 s | within 1 standard error: guard 0.3 s is used | S1 and S2 are scored at 0.5 s | – |
| **S1** | Net gain, primary | lower bound > 0 | upper bound < 0.02 bits: no preview | inconclusive |
| **S2** | Net gain, polarity-removed subset | lower bound ≥ 0.10 | upper bound < 0.10: reject | inconclusive (true gain about 0.08–0.12) |
| **S2r** (robustness, if S2 passes) | S2's point estimate in the naturalistic stratum, the prompt-disjoint split, and with articulators dropped | all ≥ 0.10 | "S2 pass, not robust" | – |
| **S3** (if S1 passes) | Net gain at 1 Hz (causal) / net gain at 10 Hz | ratio lower bound ≥ 0.5 | ratio upper bound < 0.5 | inconclusive |
| **S4a** (if S1 passes) | Gain from adding the echo-intensity term | upper bound < 0.01 bits: the echo does not commit | lower bound > 0: mimicry commits | inconclusive |
| **S4b** (report) | Net gain on the raw face − net gain on the face residualised on the partner's face; face variance removed | – | – | uninformative if < 5 % of the variance is removed |
| **C1** (context, report) | Own-face net gain over text + the partner's face; the gain ladder q_pop → small language model → chosen language model | – | – | a drop of more than 50 % along the ladder: the face partly proxies context |

**Predicted values**, written by the author before sealing and separate from the thresholds. The critique's §4.3 suggests about 0.02–0.09 for S1 including polarity, and about 0.01–0.05 for S2. The author should seal its own, ideally from the train-side cross-fit.

## 4. Corrected outcome table (what each outcome decides)

| Outcome | Meaning | Design consequence |
|---|---|---|
| P0 fails | The instrument is broken | Fix it; new test id; nothing concluded |
| S1 null (upper bound < 0.02), P0 and P1 pass | No preview of content beyond the transcript that a population model can decode, in 4-min recorded conversations | A face–words link in a core is common cause or face-follows-words only. The readiness preview (constraints.md open item 4) has no human basis and is dropped. |
| S1 null, P1 fails | Below the instrument's sensitivity | No design consequence; consider a finer instrument |
| S1 passes, S2 rejected (upper bound < 0.10) | Information beyond text exists, but well below the 0.10 bits per onset a core needs | No core is built around a face-previews-words bottleneck. The preview may survive as a minor display component, sized by the measured S2. |
| S2 passes and S2r holds | People's pre-speech faces carry ≥ 0.10 bits about the content of their next utterance among drafts, beyond text and polarity | The precondition of a face-previews-words core holds, as an upper bound on a plan preview (Finding 4). The design is still to be tested on internal state (E1–E3), not on this number. |
| S2 or S3 inconclusive | Too close to the threshold | No decision; a replication on V02 (v4 AUs) or more people is needed before the design relies on it |
| S3 fails (S1 passes) | The information lives in sub-second movements | Any face–words channel reads the face at 10 Hz, not 1 Hz |
| S4a: mimicry commits | Part of what people commit to runs through their echo of the partner | Excluding the echo from a face–words channel removes real information; the safety design decides (the operator's call) |
| C1: steep fall along the ladder, or the partner's face explains the gain | The gain is partly context, read through the listener's face | Read S2 as an upper reference only |

## 5. Fixes required before hand-off (checklist)

1. Replace the ±60 s distractor pool: language-model drafts as primary, or the other-conversation pool. Count feasibility on train first (Findings 5, 8, 9).
2. Silence ≥ 3.3 s by VAD and words; transfer the VAD (D95) (Finding 6).
3. Runtime version: the same window, a causal 1-Hz filter; drop or restrict the 10-s version (Finding 7).
4. Name, pin (A17) and budget a local 3–4B base language model with prefix caching; exclude Claude (Finding 3).
5. The face model conditions on the language model's representation of X; add the text-model ladder and the partner-face control (Findings 1, 4).
6. Fit text temperatures in both arms; use a discriminative scorer with a face-free contrastive arm and the face-swap difference (Findings 2, 5).
7. Timing check per interaction; guard sweep; articulators-dropped variant (Finding 10).
8. Define type, utterance, the polarity lexicon, the encoder and the articulator set; fix every forking choice; name one primary analysis (Findings 9, 18).
9. Positive controls P0 and P1 (Finding 16).
10. Rewrite the sealed predictions and the outcome table as in §3–4, with intervals, null bounds, inconclusive zones, predicted values, S4a sealed and S4b's degeneracy check (Findings 13–15, 17).
11. Rule statements: denylist, no emotion or sentiment models, local only, summary numbers only in git, the scorer never loaded by the engine, sealed before any test read, the 41-person shortfall (Finding 20).
12. Budget: memory, disk, run time (Finding 21).
