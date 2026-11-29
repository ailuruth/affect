# Critique of the measurement spec "does a listener become partner-specific within one conversation, and do the partner's words or his face carry it?" (version 1)

Independent critic; I did not write the spec. Read in full:
- measurements/partner-specificity-source.md;
- the standard: critique-face-foretells-words.md and face-foretells-words.md (version 2);
- context: mechanism/constraints.md (K4, its consequence, §4 open problem 2); new-core-search-13-synthesis.md (the lab sources: Korb, Hofman, Hofree, Heerey & Gilder);
- the data as reduced: DECISIONS.md D70, D94, D95, D117, D118, D124, D126, D127, D129, D134, D135; research/build/m3-pilot.md, m3-events.md; notes/mac-m3-measured-dyad-facts.md; seamless-interaction.md (all entries, including the 2026-11-25 file-layout entry), seamless-interaction-limitations.md; research/harness/HARNESS.md, splits_v2.py, splits_v3.py, REVIEW-1.md §3; engine/dyads/reduce.py (AU_MAP and the kept arrays); research/build/spec.md rows A13, A16, A17; questions.md Q15; research/machine.md.

Numbers marked (est.) are my estimates from the stated rates, not measurements. The Mac can replace each one with a count on the train side in minutes. The Seamless metadata CSVs are not in this cloud checkout, and huggingface.co is blocked here, so I could not count sessions or partners per person myself.

## Summary

**Verdict: not ready.** The question is the right one for open problem 2, and the spec already names the common-cause limit (its weakness 3). The fixes below are concrete and would make it ready. But they replace the primary design: the unit, the control, the statistic and the sample that decides. So version 2 should be critiqued again before hand-off.

Six problems would decide the result before any face is read:

1. **The data have the structure the spec says they lack, and the spec does not use it.** Weakness 4 says "most pairs meet once". In fact a Seamless session is one pair doing a median of **9 interactions** (prompts) in a row, about 30 minutes together (V00; seamless-interaction.md, 2026-11-25 entry). That is the timescale of the lab results (Korb: about 30 pairings over about 15 minutes). Naturalistic participants also meet up to 10 different partners across sessions. Together this is a partial round-robin. Partner specificity can then be estimated from the *same pair's other interactions* (a different prompt, so a different topic, minutes away, so no shared momentary state), against the same listener's interactions with *other* partners. That is the standard relationship-effect decomposition of the Social Relations Model, and it is far cleaner than in-conversation kernel regression (Findings 1–3).
2. **The control P2s does not remove what it must, and its comparison is mismatched.**
   - "Another conversation of the same listener" will usually be another interaction with the *same* partner, from the same session, so it removes topic but not the partner.
   - P2s is word-keyed only, so it cannot be the control for P2f or P2wf.
   - P1's "listener trait from other conversations" has the same defect: it can contain this partner.
   - In the other direction, the within-conversation contrast also counts topic continuity, conversation phase, the listener's momentary state, the speaker's population-level effect on listeners, and a mechanical dependence that the 20-s moving baseline creates between nearby targets (Findings 1, 2, 4).
3. **The response unit is close to infeasible, and it collides with the second target.**
   - After a partner's utterance ends, the listener usually takes the turn within a fraction of a second. So "the listener does not speak in [0.3, 4.0) s" keeps mainly the utterances after which the partner goes on speaking. That selection depends on the listener's own response, which is the latency target.
   - "Cut at the listener's onset" leaves windows of a few hundred milliseconds, with anticipatory articulation in them.
   - Realistic yield is about 4–6 pairs per listener per conversation (est.), not 25 (Findings 6, 7).
4. **The deciding stratum barely exists on the test side.** Of 170 naturalistic test interactions under splits_v2, **149 are between familiar partners** (friends, spouses, family). Only about **21** are between strangers, from about 4 people (derived from HARNESS.md: 288 stranger test interactions, of which 267 are improvised, and all improvised sessions are between strangers). The improvised test side is mostly **5 repeat actor pairs** (194 of 267 interactions). "Naturalistic decides" therefore means "established relationships decide", which answers a different question from within-session formation (Finding 5).
5. **Power: Q1–Q3 cannot be decided on 41 test people.** Words predict a listener's face change with R² ≈ 0.0017 in the population (D134). An in-conversation kernel over about 5 earlier pairs can recover only a fraction of any partner-specific variance. On the test side, the smallest detectable partner-specific R² is about 0.015 per target direction (est.). The plausible true value is about 0.001. Q3's ratio needs a denominator many standard errors from zero. The train side, cross-fitted and sealed, can decide Q1, and probably Q2; Q3 only if the effect is large (Finding 12).
6. **The sealed predictions are not well formed.**
   - The source share is a ratio whose denominator can be near zero or negative.
   - Q2's "null" (upper bound < 0) means "it declines", not "no growth".
   - Q1's minimal effect is unspecified, in units and in value.
   - Growth is confounded with the number of earlier pairs available.
   - The gate P0 tests the wrong thing.
   - There is no positive control for the in-context machinery and no null calibration.
   - The outcome table has no row for a failed gate, an inconclusive Q1, offset-only specificity, inseparable keys, or familiar against stranger (Findings 9, 13–16).

Rules: nothing is broken as written. But the spec must state that the VAD transfer it needs is outside A13 as written, that transcripts never reach the Mac session's own output, that the relationship metadata it now needs is not a label, that BFI is never read, and that splits_v2 rather than v3 is in use (Finding 17).

## 1. Estimand (question 1)

**Finding 1. "Partner specificity" as defined is a bundle of six things, and only one of them is adaptation to this partner (serious).** A(P2·) − A(P2s) is the gain from this conversation's earlier pairs over another conversation's pairs. Within one conversation, those earlier pairs share, besides the partner:

| Component | Why the earlier pairs of this conversation carry it | Partner-specific? |
|---|---|---|
| (a) The listener's response function to *this* partner | The estimand | yes |
| (b) Topic continuity | One prompt per interaction. Utterances close in topic are close in embedding, and a listener's interest in the topic is a listener × topic effect | no |
| (c) Conversation phase | Openings and closings look alike in every conversation. P2s has no positional matching | no |
| (d) The listener's momentary state | Slow drift of mood, fatigue and posture within minutes, beyond what the 20-s baseline removes. Nearby pairs share it | no |
| (e) The speaker's population effect on listeners | An expressive speaker draws more face from *every* listener. P0 uses "no information about this speaker" | no (a partner effect, but not this listener's adaptation) |
| (f) Session artefacts | Lighting, camera placement, tracker fit and the day itself, all shared within a session | no |

Within a conversation the speaker's style is constant, so the key cannot separate (a) from (e). P2s, taken from another conversation, removes (a)–(f) together. So the contrast cannot attribute its gain to (a).

**Fix.** Make the primary estimand the **relationship component**: the covariance of a listener's residual responses within a dyad, beyond what the same listener shows with other partners and what the same speaker draws from other listeners. That is the Social Relations Model's relationship effect (Kenny 1994; Kenny, Kashy & Cook 2006; general knowledge, not read for this project). Estimate it on pair-pairs (two response units of the same listener) in five groups:

| Group | Pair-pair | Removes |
|---|---|---|
| **S** (primary) | same listener, same partner, *different interaction* of the same session | (b) topic (a different prompt), (c) if matched on relative position, (d) (minutes apart) |
| **W** | same listener, same interaction, \|Δt\| ≥ 30 s, no overlap of windows or baselines | nothing beyond the overlap; this is the spec's within-conversation case |
| **O** | same listener, *other partner* (another session), matched on relative position ±10 %, and on prompt hash where the listener has one | gives the listener (actor) component |
| **X** | *other listener*, same speaker, other session | gives the speaker (partner) component (e) |
| **N** | other listener, other speaker, same prompt hash, matched position | gives the topic and phase component shared by everyone |

The relationship component is Rel_g = C_g − C_O − C_X + C_N, for g = S or W, where C_g is the mean product of residuals over the group's pair-pairs.
- Rel_S is partner specificity free of topic and momentary state. It is still confounded with session (f) (Finding 5).
- Rel_W − Rel_S is the within-conversation surplus: topic, momentary state and local exchange. It is reported, and not counted as partner specificity.

**Finding 2. P2s is the wrong control even on its own terms (serious).**
- **It is usually the same partner.** A test listener has about 21 interactions (874 files / 41 people), at about 9 per session. Most of "the same listener's other conversations" are therefore with the *same* partner, so P2s keeps the partner. The fallback "a matched listener" changes the listener as well, and then the contrast mixes partner with listener specificity.
- **The key is mismatched.** P2s is word-keyed. A(P2f) − A(P2s) and A(P2wf) − A(P2s) then compare a face-keyed or two-keyed smoother with a word-keyed one. Whatever face keying gains in general goes to "partner specificity", including the listener's trait-level response to the speaker's smiles, which P1 (a mean profile only) does not hold.
- **The context size is not matched.** Kernel gain grows with the number of context pairs k. The spec does not say that P2s uses the same k, or the same lag and position distribution.
- **P1 is contaminated.** "The listener's mean response profile from her other conversations" includes the same partner's other interactions, so P1 already holds partner specificity and the contrast is biased toward zero.

**Fix.**
- "Other conversation" means **another partner**, always. P1's trait is estimated only from other-partner sessions. A listener without one is excluded from the contrasts and counted; the "first 60 s" fallback is dropped.
- Every control is **key-matched**: there is a word-keyed, a face-keyed and a two-keyed control. Each comparison uses the same k (subsampled to the minimum available) and matched relative positions.
- If the kernel-regression formulation is kept as a secondary readout (Finding 10), add three within-conversation controls. Each answers one item of the table above:
  - **keys shuffled among this conversation's earlier pairs**, which isolates key-contingency from the conversation-level offset;
  - **a recency-only kernel**, keyed by |t_i − t_j| alone, for momentary state (d);
  - **time-reversed context**: the same number of *later* pairs of the same conversation, at matched |lag|. Autocorrelation is symmetric in lag, so it cancels. A stationary dyad property predicts equally from the past and the future; accumulation does not. This is the right test for Q2 (Finding 14).
- The topic-matched same-listener other-partner control the brief proposes is the O group with prompt matching. Count how often a listener meets the same prompt hash with two different partners. Prompt hashes recur across sessions (1,206 of 1,292), but recurrence for the same person is unknown. Where it is rare, the N group (other dyads on the same prompt) carries the topic component instead.

**Finding 3. Offset against contingency: the spec does not separate them, and only contingency has a "source" (serious).**
- With about 5 earlier pairs, a validation-fitted bandwidth tends toward its wide limit. There a word-keyed and a face-keyed kernel both become the in-context mean of earlier responses. The source share then compares two copies of the same estimate.
- A partner-specific *offset* (this listener responds more, or differently, to this partner overall) has no key, so asking whether words or face carry it is meaningless.
- For open problem 2 the two parts differ in kind. An offset per partner is learnable from anything that identifies him. A contingent response function (responding to *what he says* in a way specific to him) is where the source matters.

**Fix.**
- Report the offset part with the constant kernel, Rel(1).
- Report the contingent part with similarity kernels, CRel(K) = Rel(K) − Rel(1): the extra covariance among pair-pairs whose keys are similar, beyond the dyad's offset.
- Q3 is asked of the contingent part only.
- In the kernel-regression form: report the fitted bandwidths and the gain over the keyless in-context mean. If both keys' bandwidths sit at their upper limit, Q3 is "undefined: no key-contingent adaptation".

**Finding 4. The 20-s pre-utterance baseline makes nearby targets mechanically dependent and brings the listener's own speech in (serious).**
- **Dependence.** r_j = face_j − mean(face over [t_j − 20, t_j)). Partner utterances are seconds apart, so the baseline of r_j contains the response windows of r_{j−1}, r_{j−2} and so on. Nearby targets are then negatively coupled by construction (regression to the baseline), and that coupling is strongest among exactly the recent pairs a word or face kernel weights most, since adjacent utterances are similar in both.
- **Speech.** The 20 s before u_j include the listener's own turns. The speaking face is mostly articulation (JawDrop r 0.27; m3-pilot). r_j therefore varies with how much the listener spoke in the last 20 s, which is autocorrelated and follows topic and phase.

**Fix.**
- Baseline = the listener's **listening-only frames** (no VAD speech, no words, ±0.5 s margin) in [t_j − 20, t_j), with at least 5 s of them, or else the unit is dropped.
- Context or pair-pair partners i of a unit j are excluded if r_i's window or baseline overlaps r_j's window or baseline (in effect |Δt| ≥ 24 s; the W group uses ≥ 30 s).
- Sensitivity: baseline = the listener's listening-only mean over the whole interaction, causal (earlier frames only).

**Finding 5. Familiar against stranger, actors, and session: the spec's strata are the wrong ones (serious).**
- **Familiar pairs.** relationships.csv labels each session `familiar` or `stranger`. All improvised sessions are between strangers, and familiar pairs exist only in naturalistic. Under splits_v2 (HARNESS.md):

| Side | Naturalistic interactions | of which familiar | of which stranger (derived) |
|---|---|---|---|
| Train | 4,664 | 3,691 | about 973 |
| Val | 218 | 203 | about 15 |
| Test | 170 | 149 | about 21 |

  Friends and spouses arrive already partner-specific. Within-session formation, which is the spec's question (a) and the agent's situation on day 1, can only be asked of strangers. On the test side that is about 21 interactions from about 4 people. Established specificity, which is the agent's situation after months with the operator, is asked of familiar pairs. Both are useful for open problem 2. They must not be pooled.
- **Actors.** In improvised sessions at least one participant is a professional actor working from a scenario. The scenarios set partner attitudes by instruction, which is Heerey & Gilder's one-sentence manipulation in another form. On the test side, 194 of 267 improvised interactions come from 5 repeat actor pairs who meet across many sessions.
- **Session.** For naturalistic V00 pairs, partner and session coincide: pairs never repeat across sessions. Rel_S therefore includes the day, the setup and the tracker's fit to that session. Only the improvised repeat actor pairs meet in several sessions, so only they can measure how large the session part is.

**Fix.**
- Three strata, never pooled for a decision:
  - **naturalistic stranger** decides question (a), formation within a session;
  - **naturalistic familiar** decides "established partner specificity", and its comparison with stranger is reported;
  - **improvised** is a replication only.
- **Session check (report).** On the improvised repeat actor pairs, compare Rel for the same dyad in the same session against the same dyad across sessions. If the cross-session value is below half the same-session value, the naturalistic Rel_S is read as "dyad × session", not "partner".
- **Standardisation.** Standardise each target channel group per listener-interaction, using the scale of the listening-only frames, so that session gain differences do not enter.
- The relationship label is session metadata, not an emotion label (Finding 17).

## 2. Source share (question 2)

**Finding 6. The comparison is not fair as specified (serious).**
- **P0 is asymmetric.** P0 holds the population word → response map but no population face → response map. A face-keyed in-context kernel therefore earns credit for population structure ("when the speaker smiles, everyone smiles back") that P0 lacks only for the face. That biases the share toward the face.
- **Nonlinear echo.** The linear 0–3 s residualisation leaves nonlinear echo, such as laugh contagion (about 2.3 laughs per conversation; D127). The face key (his face during u_j) is autocorrelated with his face in the response window, so it predicts that leftover echo. It is not partner-specific, and P2s cannot absorb it.
- **Dimensions and noise.**
  - The word key is 384-d MiniLM, or 64-d after D126's projection. The face key is 22 channels, with an unspecified number of 2-s blocks for utterances of varying length.
  - In high dimensions distances concentrate, so a word kernel over 5 earlier pairs is close to a uniform average.
  - The speaking face is mostly articulation, so his face key is in part a low-dimensional function of his words. Head movement during his own speech encodes yes and no (D117: nods ×1.97, shakes ×4.15), which is again word information.
- **What "words" should mean.** K4 lets the learning sector learn from his words *and his turn times*. The T key should hold both. Voice prosody is F-typed (constraints.md §1) and absent from these data (D118).

**Fix.**
- **P0\*** (all arms): words (e64), his face during u_j (non-articulator channels, head, gaze), laugh-onset indicators for both people (the D127 instrument), his turn timing (utterance duration, words per second, the preceding gap, overlap), and relative position. It is fitted on train people with 5-fold person-disjoint cross-fitting, so residuals are always out of fold. Nonlinear terms are included (for example binned his-smile × window-lag interactions on the smile group, after D129).
- **T key** = e64 of his words from u_j's start to the window's end, plus the four timing numbers. Words alone is a sensitivity.
- **F key** = his non-articulator AUs (dropping JO, PUK, FUN, LS, LPR, LRO, CHR, the face-foretells-words articulator set), head and gaze. Each is the utterance mean plus the mean of its last 2 s, which gives a fixed length.
- **Equal strength.** Each key is projected on train to its own rank-4 reduced-rank regression onto r. Similarity is then defined by **rank**: a pair-pair is "similar" if it is in the top 20 % of that key's similarity among same-dyad pair-pairs. The threshold is fixed on train and applied to every group. Each key then marks the same share of pair-pairs, whatever its dimension or noise. The whitened full-key version is a sensitivity.

**Finding 7. Word and face keys are not separable where both reflect topic; the spec only says so (serious).** Weakness 3 concedes it but leaves Q3 to a wide interval. A wide interval for the ratio does not show the confound; it can look decisive when it is not.

**Fix.** Cross the two similarity indicators into a 2 × 2 table of pair-pairs: similar by T only, by F only, by both, by neither.
- Q3 is decided on the **off-diagonal cells**: D = CRel(T only) − CRel(F only).
- Report the overlap: the rank correlation of the two similarities within a dyad, and the share of pair-pairs in each cell.
- If either off-diagonal cell holds less than 10 % of the S pair-pairs, Q3 is **undefined: the keys are inseparable in these data**.
- The S group helps here. Across interactions the prompt changes, so topic-driven agreement between the keys is weaker than within one conversation.

**Finding 8. The source share is ill-defined (serious).**
- (A(P2w) − A(P2s)) / (A(P2wf) − A(P2s)) has a denominator that may be near zero or negative.
- With a validation-fitted combination weight, P2wf can do worse than P2w on test, which puts the share outside [0, 1].
- A percentile bootstrap of a ratio whose denominator straddles 0 has no meaning.

**Fix.**
- The decision is on the difference D (Finding 7), in covariance units, with its own interval.
- The share is reported only if the denominator's lower bound is above the minimal effect, with a Fieller-type interval.
- Q3 is scored only if Q1's contingent part passes.

**Finding 9. Reading Q3 for K4 is asymmetric, and the spec reads it symmetrically.**
- Voice prosody is F-typed and unmeasured. Adding it could only raise F's unique contribution and lower T's. A **T-majority** result here is therefore an *upper* bound on T's share against F = face + prosody. An **F-majority** result is conclusive.
- The face is seen through a 17-AU tracker at 10 Hz, much coarser than what a person sees. "What people use" is therefore not measured.
- What *is* measured is what is available to a learner with sensors like the agent's. That is the question open problem 2 needs.

**Fix.** State both readings in the outcome table (§5). Rename Q3's question to "carried by T-typed or F-typed inputs, as an agent's sensors would see them".

## 3. Targets and leaks (question 3)

**Finding 10. The unit: the listener speaks right after the partner's utterance, and the latency target is incompatible with silent windows (serious).**
- If u_j ends the partner's turn, the listener's reply usually starts within about 0.2–0.5 s.
  - "Keep only if the listener does not speak in [0.3, 4.0)" keeps long pauses (rare) and utterances after which the partner goes on (est. about half of his turn-initial segments).
  - That selection depends on whether the listener took the turn, which is a response.
  - For every kept unit, next-turn latency is > 4 s by construction, so the latency target is undefined for most units.
- "Cut at the listener's onset" gives windows of 0.1–0.5 s. They cannot hold 2-s blocks, and they contain anticipatory articulation, which begins about 0.2–0.5 s before acoustic onset (face-foretells-words critique, Finding 10).
- "Whichever is fixed before sealing" leaves the choice as a forking path.

**Fix.**
- **Face unit.** The end of any partner segment followed by at least 3.7 s of listener silence by VAD *and* words, with a 0.5-s margin before any listener onset. The partner may continue speaking in the window. His words up to the window's end are then part of the key (Finding 6), and his concurrent face is in the residualisation.
- **Latency unit**, a separate set: every end of a partner turn. Target = the listener's signed gap (negative for overlap), rank-transformed per listener. Units without a reply within 5 s are recorded as censored, not dropped.
- **VAD.** It is needed (23 MB, as in face-foretells-words version 2). It is not in D118's reduction, and A13 (spec.md) says "VAD ... never opened" (Finding 17).
- **Count first**, on train (§4).

**Finding 11. Mimicry, backchannels, laughs and floors.**
- **Mimicry beyond linear.** D129 found weak minute-scale coupling outside the smile group, so linear residualisation removes little, while laugh contagion is nonlinear and large on the smile channels. The fix is in P0\* (Finding 6). In addition:
  - report the share of target variance the residualisation removes;
  - report every readout with the unresidualised target as a sensitivity;
  - report every readout with windows within ±2 s of either person's laugh onset excluded.
- **Backchannels.** The listener's "mm-hm" in the window is articulation on the face. VAD with the 0.5-s margin removes it. A rule that cut windows only at transcribed words would miss untranscribed short vocalisations.
- **Floors.** The AUs rest at 0 most of the time (D124: MAD ≈ 0). 2-s means minus a baseline are zero-inflated and heavy-tailed. A Gaussian log-likelihood over 22 channels × 2 blocks is then dominated by rare bursts, and the result depends on how each arm's predictive variance is set, which the spec does not say.
  - **Fix:** a rank-based normal-score transform per listener-interaction and channel, before the baseline.
  - Reduce the target to **6 fixed channel groups** (smile LP/CR/DIM; brow BI/BO/BL; lids UL/LT; head pitch; head yaw; gaze), each the mean of its standardised members. They are fixed before sealing (K7: no variance-ranked reduction).
  - Use one 3.7-s window mean per group, plus a sensitivity with blocks [0.3, 2.15) and [2.15, 4.0). The spec's "2-s blocks" do not tile a 3.7-s window.
  - "The listener's own session scale" is ambiguous (D127's agent scale, or the person's own spread). The standardisation above replaces it.
- **The lab phenomenon is not in the target.** The lab results in pass 13 are about *smile return*, the response to the partner's smile, gated per partner. Residualising on his concurrent face removes the population part of that return. A partner-specific deviation from it survives in the residual, and only the F key can find it. That is legitimate, but it means a face-majority Q3 is partly the lab phenomenon by construction. Report CRel_F on the smile group separately.

## 4. Feasibility and power (question 4)

**Finding 12. Counts and power (estimates; to be replaced by train counts before sealing).**

*Yield per listener per conversation* (naturalistic; about 61 segments per conversation, about 30 by the partner; V00 naturalistic mean length 208 s, improvised 281 s; seamless-interaction.md):

| Step | Kept (est.) | Remaining |
|---|---|---|
| Partner segments | – | about 30 |
| Followed by ≥ 3.7 s of listener silence by VAD and words, with a margin (he continues, or there is a long pause) | about 0.15–0.2 | about 4–6 |
| ≥ 5 s of listening-only baseline | about 0.85 | about 4–5 |
| Window ≥ 80 % valid | about 0.9 | **about 4 face units** |
| "Minute 3 onward" (t ≥ 120 s; about 42 % of a 208-s conversation) | about 0.42 | **about 1.7 scored units** |

The spec's "about 25 pairs per listener" is about 5–6 times too high. It also takes "about 4-min conversations" for naturalistic, whose mean is 208 s. "Conversations at least 4 min long" then excludes most of them from the growth readout.

*Power of the spec's design on the test side.*
- For a predictive gain of R² per target direction, the mean log-likelihood gain is about R²/2 nats per pair, with an SD of about √R². A contrast of two noisy smoothers about doubles the variance.
- With m ≈ 6 directions, 80 % power for "lower bound > 0" needs R² ≳ 63 / (m n).
- n, the number of scored test units in minute 3 onward:
  - naturalistic about 340 listener-conversations × 1.7 ≈ 600, so R² ≳ 0.018;
  - stranger naturalistic about 42 × 1.7 ≈ 70, so R² ≳ 0.15.
- Expected size: with a partner-specific share ρ of response variance and k context pairs, the recoverable R² ≈ ρ · kρ / (kρ + 1). For a contingent ρ ≈ 0.02 and an effective k ≈ 2–3, that is about 0.001. The population words model reaches 0.0017 (D134).
- **Q1, Q2 and Q3 are therefore all inconclusive by design on the test side.** The null bound of Q1 is also unreachable, unless the validation-fitted weight of the in-context term goes to 0. In that case test produces a narrow interval around 0 that reflects the validation fit on 60 people, not the test data. Report the fitted weight and bandwidth. A null is accepted only if the planted-effect control G2 (§5) passes.

*Power of the proposed design* (relationship component, Findings 1–3).
- Per dyad-session, a listener has about 9 interactions × 4 units ≈ 36 units, so about 600 S pair-pairs. The ICC-type standard error for G dyad-listener groups of n units is about √(2 / (n(n − 1) G)). Subtracting the O, X and N components multiplies it by about 1.7. Averaging over the 6 directions divides it by about √6, assuming weak correlation between them.

| Sample | Groups G (est.) | SE of Rel_S(1) (ICC units, est.) | SE of contingent D (est.) |
|---|---|---|---|
| Test, naturalistic familiar | about 33 | about 0.005 | about 0.02 |
| Test, naturalistic stranger | about 5 | about 0.012 | too few |
| Train, naturalistic familiar (cross-fit) | about 820 | about 0.001 | about 0.0045 |
| Train, naturalistic stranger (cross-fit) | about 216 | about 0.002 | about 0.009 |

The contingent column assumes each off-diagonal similarity cell holds about 10 % of pair-pairs, which multiplies the standard error by about √10 · √2 for a difference of two cells.

- With a minimal effect of ICC 0.005 (§5):
  - **Q1** is decidable on train in both naturalistic strata, and for familiar pairs on test as a replication;
  - **Q2** (within-conversation, at matched lag) is decidable on train naturalistic, marginal for strangers;
  - **Q3** is decidable only if the contingent relationship component is ≳ 0.01 (familiar) to 0.02 (stranger), on train.

**Fix.**
- **Primary decision: a sealed 5-fold person-disjoint cross-fit on train people.**
  - P0\* residuals are always out of fold.
  - Every threshold is fixed beforehand: similarity ranks, the 30-s lag, windows, groups.
  - Seal it in eval/registry.py *before any readout of this kind is computed on any side*. The registry entry records that none has been. D129 and D134 computed population coupling and the words → face fit on train, not these readouts.
- **The test side is read once, as a replication.** Its expected inconclusiveness for strangers is stated in the sealed entry.
- This departs from "test decides". It is a measurement of people, not a ranking of cores, so nothing is tuned on its readouts. But the author should state the departure, and the operator may overrule it.
- **Count on train first:**
  - face units and latency units per listener-conversation;
  - interactions per session;
  - distinct partners per listener;
  - same-prompt recurrence per listener with different partners;
  - stranger and familiar sessions per side;
  - the dyad graph's connected components on test.

  Seal K (the 20 % rank), the windows and the minimal effect from those counts, as face-foretells-words version 2 did.

## 5. Sealed predictions and outcome table (question 5)

**Finding 13. The gate P0 tests the wrong thing.**
- "P1 over P0" asks whether a listener's mean response *change* (after subtracting her own baseline) differs between people. After baseline subtraction that profile may be near 0 for everyone, so the gate can fail for real reasons.
- It never exercises the in-context machinery, so a broken kernel, or a kernel misaligned in time, passes it.
- There is no null calibration of the bootstrap.

**Fix.** Three gates, scored before Q1:
- **G1 (actor component, positive control):** C_O(1) − C_N(1) > 0 at the lower bound. People differ in how they respond; this uses the same pair-pair machinery.
- **G2 (planted effect):** a contingent relationship component of ICC 0.005 on the T key, and separately on the F key, is injected into copies of the train residuals, 200 replicates. It must be recovered with lower bound > 0 in ≥ 80 % of them, with bias within ±20 %. This checks the instrument and calibrates power.
- **G3 (null calibration):** for listeners with ≥ 2 other partners, Rel computed with an *other* partner's session in place of the S group. Its interval must contain 0, and |point| < 0.002.

**Finding 14. Q2 confounds growth with context size and phase, and its "null" is a decline.**
- In minutes 1–2 the kernel has fewer earlier pairs, so A is mechanically smaller.
- P1's fallback excludes minute 1 from scoring.
- Response variance itself may change with phase.
- "Upper bound < 0" means "decreases".

**Fix.**
- G = C_W(late–late) − C_W(early–early), over pair-pairs at matched |Δt| (30–90 s), in interactions ≥ 180 s. Halves are by relative position. Subtract the same contrast for the O group at matched positions, which removes phase changes common to everyone.
- Pass: lower bound > 0. "No growth": both bounds within ±0.005. "Declines": upper bound < 0. Otherwise inconclusive.
- Growth across the interactions of a session cannot be measured, because their order is not released (seamless-interaction.md). Say so.

**Finding 15. Q1's minimal effect is unstated, and "set on train" needs a rule.**

**Fix.**
- Minimal effect = ICC 0.005 in relationship-component units, averaged over the 6 directions. That is about 3 times what the population words model explains of a listener's face change (D134, R² 0.0017).
- The reason: a partner-specific share smaller than what the population words model already explains is not worth a design element for open problem 2. With hours of one person, the agent's achievable R² approaches the ICC itself.
- The author may choose a different anchor, but it must be a number and a reason, sealed.

**Finding 16. Missing outcome rows, and overclaiming rows.**
- Missing rows:
  - a gate fails;
  - Q1 is inconclusive (the likely test-side outcome);
  - offset-only specificity (Rel(1) passes, CRel null);
  - within-conversation only (Rel_W passes, Rel_S null), which means topic or momentary state, not partner;
  - the session check says "dyad × session";
  - familiar against stranger;
  - keys inseparable;
  - latency.
- "Q1 null → partner specificity must be designed from the lab literature" overclaims for a test with the power above. Say "below ICC 0.005 in these recordings at 10 Hz".
- "Q3 ≥ 0.5 → the words-only learning sector is human-like" overclaims twice:
  - prosody is unmeasured (Finding 9);
  - information present in T does not show that people learn from T, nor that one person's data suffice to learn it (K10).
- "Q2 null → first impressions" does not follow from a context-size-confounded contrast.

### Corrected sealed predictions

Each is registered under `M.partner_spec.<id>.v1` in eval/registry.py before any readout of this kind is computed. A change to a threshold, window, rank K or group definition is a new id.

**Statistics.**
- 95 % percentile bootstrap, 2,000 resamples, seed 0. The resampling unit is the **session** (one dyad). Within each resample, people are weighted equally by averaging each listener's pair-pair products first.
- Sensitivity: a bootstrap over connected components of the partner graph.
- Units are ICC-type covariance of standardised residuals, averaged over the 6 channel groups.

**Primary analysis.**
- Train, 5-fold person-disjoint cross-fit, sealed.
- Face units as in Finding 10.
- Residuals from P0\*.
- Rank-20 % similarity on the T key (words + timing) and the F key (non-articulator face, head, gaze).
- **Naturalistic stranger** decides (a); **naturalistic familiar** decides (b); improvised replicates.
- Test is read once afterward, as a replication.

| Id | Readout | Pass | Null / fail | Otherwise |
|---|---|---|---|---|
| **G1** (gate) | actor component C_O(1) − C_N(1) | lower bound > 0 | instrument broken; nothing below is scored | – |
| **G2** (gate) | recovery of a planted ICC 0.005 contingent component (T and F separately), 200 replicates | lower bound > 0 in ≥ 80 %, bias within ±20 % | instrument insensitive; a Q1 null is not reported as a null | – |
| **G3** (gate) | Rel with another partner's session as S | interval contains 0, \|point\| < 0.002 | bootstrap or matching miscalibrated; fix and re-seal | – |
| **Q1a** | Rel_S(1), offset relationship component, per stratum | lower bound > 0 | upper bound < 0.005: no partner offset | inconclusive |
| **Q1b** | CRel_S(T ∨ F), contingent relationship component, per stratum | lower bound > 0 | upper bound < 0.005 | inconclusive |
| **Q1w** (report) | Rel_W − Rel_S at \|Δt\| ≥ 30 s: the within-conversation surplus (topic, momentary state, local exchange) | – | – | not counted as partner specificity |
| **Q2** | growth G (Finding 14), naturalistic | lower bound > 0 | both bounds within ±0.005: no growth; upper bound < 0: declines | inconclusive |
| **Q3** (if Q1b passes) | D = CRel_S(T only) − CRel_S(F only) | lower bound > 0: T carries more | upper bound < 0: F carries more | inconclusive; **undefined** if either off-diagonal cell holds < 10 % of pair-pairs |
| **Q3s** (report) | the share CRel(T) / CRel(T ∨ F), Fieller interval | only if CRel_S(T ∨ F)'s lower bound > 0.005 | – | – |
| **SC** (report) | improvised repeat actor pairs: Rel for the same dyad in another session / in the same session | ≥ 0.5: Rel_S read as "partner" | < 0.5: Rel_S read as "dyad × session" | – |
| **L** (report) | Rel_S(1) on the rank-transformed signed gap (latency units) | – | – | – |
| **R** (report) | Q1–Q3 with the unresidualised target, with laughs excluded, with words-only T, with whitened full keys, on the smile group alone, and with the two test IDs that have a twin in train dropped | – | – | – |

**Predicted values** are the author's, written before sealing and separate from the thresholds. Mine, for reference: Rel_S(1) about 0.002–0.01 in familiar pairs and lower in strangers; CRel_S about 0–0.005; Q3 most likely inconclusive or undefined; the latency relationship component clearly positive (turn-timing entrainment within dyads is a general finding; general knowledge, not read for this project).

### Corrected outcome table

| Outcome | Meaning | Design consequence |
|---|---|---|
| G1, G2 or G3 fails | Instrument broken or insensitive | Fix; new id; nothing concluded |
| Q1a and Q1b null (strangers), gates pass | Below ICC 0.005 of partner-specific response within a ~30-min session among strangers, in these recordings at 10 Hz | Open problem 2 gets no human target for within-session formation from these data. The lab literature (pass 13) remains the only source, and living tests (S6) decide |
| Q1a passes, Q1b null | Listeners respond to a partner with a partner-specific offset, not a partner-specific response *function* | A per-partner offset is enough for human-like specificity at this scale. It can be learned from anything identifying him, so the source question does not arise |
| Q1w positive, Q1a and Q1b null | What looked like specificity within a conversation is topic, momentary state or local exchange | Not a partner mechanism; nothing for open problem 2 |
| Q1b passes, Q3: T carries more | Partner-specific contingency is mostly available from his words and turn times. This is an upper bound, since prosody is unmeasured | The words-and-times learning sector is not shown to lose what these sensors carry. A candidate for open problem 2 can be fitted on this structure, but must still show it learns it from one person's data (K10) |
| Q1b passes, Q3: F carries more | Partner-specific contingency is mostly in his face, as an agent's sensors would see it. Conclusive: prosody would only add to F | The words-only constraint removes something available. Report it to the operator plainly, as a cost of Principle 6 and K4 |
| Q3 inconclusive or undefined | The keys cannot be separated here, or the effect is too small | No source claim. Say which, with the overlap numbers |
| Familiar ≫ stranger on Q1a or Q1b | Specificity is mostly a property of established relationships | The agent's specificity is a long-run quantity; weight design toward slow accumulation over sessions, not within-session formation |
| Q2 passes (strangers) | Specificity grows within a conversation at matched lag | Within-minutes accumulation is human-like at this scale |
| Q2 "no growth" with Q1 passing | Specificity is present from early in the conversation, or is a session property | Consistent with fast first impressions or with the session confound. SC decides which reading stands |
| SC < 0.5 | Rel_S is mostly session (day, setup, tracker) | Read Q1 as an upper bound on partner specificity |

## 6. Rules (question 6)

**Finding 17. Nothing is broken as written, but these must be stated.**
- **Labels (A13, D70).**
  - The A13 loader and denylist are in force; `emotion_*` is never opened. No sentiment or emotion model runs on the text. MiniLM (A17) and e64 (D126) are the only text models.
  - relationships.csv (familiar or stranger) is session metadata already used by splits_v2. It is not an emotion label; say so.
  - participants.csv (BFI-2) is never read.
- **VAD.** The face unit needs it (Finding 10). spec.md row A13 says "VAD ... never opened", and D118's reduction kept no VAD. The transfer (about 23 MB, as in face-foretells-words version 2) needs A13's allowlist amended. Name it for the operator together with the C1/C2 question.
- **Data stays on the Mac.**
  - Only summary numbers and registry entries go to git, as the spec says.
  - The Mac session is itself a Claude Code session. The measuring scripts must print and write only aggregates; no transcript text, utterance, embedding row or per-unit row may reach its output (D70, and the face-foretells-words critique's reason for excluding Claude).
  - No text goes to the Claude route.
- **Q15.**
  - This measures a human regularity. It is not a criterion for ranking cores, and no fitted kernel or P0\* is loaded by the engine.
  - Its result must not become a "human-like partner specificity" score for the agent's face. That would be a surface criterion, which Q15 rejects.
  - Q15 also asks that the familiar-partner dial question be answered from the literature first. The Social Relations Model literature on dyadic and nonverbal behaviour should be checked, and cited as read or not read, before the run. The spec should say whether it leaves this question open.
- **Split discipline.**
  - Every choice is made on train or val, or fixed a priori. Seal before any readout of this kind on any side.
  - Test is read once.
  - 41 test people is below D124's 50; state the shortfall.
  - The engine uses **splits_v2**, but the harness replaced it with **splits_v3** (D76), because one person can carry two IDs. Under v2, P0844 (test) has a twin P0844A in train, and P1024A (test) has P1024 in train. Either say why v2 stands, or drop those two from test (readout R).
- **Budget** (machine.md). Pair-pair products over at most about 600 S pair-pairs per listener-session, plus matched O, X and N samples, plus 2,000 session-bootstrap resamples and 200 G2 replicates:
  - peak memory under 2 GB (est.);
  - disk: VAD 23 MB, derived features under 0.5 GB;
  - run time about 1–2 h including the cross-fit of P0\* (D134's comparable fit took 475 s for embeddings, and a ridge fit is minutes).

  State these in version 2.

## 7. Fixes required before hand-off (checklist)

1. Replace the estimand with the relationship component, using the S, W, O, X and N groups. S (same pair, other interaction of the session) is primary, and W is reported as the within-conversation surplus (Findings 1, 2).
2. "Other conversation" always means another partner. P1's trait comes from other-partner sessions only; drop the 60-s fallback. All controls are key-matched and size-matched. If kernel regression stays as a secondary readout, add the shuffled-key, recency-only and time-reversed controls (Finding 2).
3. Separate the offset part from the contingent part. Ask Q3 of the contingent part only (Finding 3).
4. Listening-only baseline, plus an exclusion band against overlapping windows and baselines (Finding 4).
5. Strata: naturalistic stranger, naturalistic familiar, improvised; never pooled for a decision. Add the session check on repeat actor pairs; standardise per listener-interaction (Finding 5).
6. Symmetric P0\* (words, face, timing, laughs, phase, nonlinear echo; cross-fitted). T key = words + turn times. F key = non-articulator face, head and gaze. Rank-matched similarity on equal-rank projections (Findings 6, 9).
7. Decide Q3 on the 2 × 2 off-diagonal difference D, with an inseparability rule. The ratio is reported only with a Fieller interval and a positive denominator (Findings 7, 8).
8. Redefine the units: a face unit after any partner segment with ≥ 3.7 s of VAD-and-word silence and a margin; a separate latency unit with signed, rank-transformed gaps. Transfer VAD, which needs an A13 amendment (Finding 10).
9. Rank-normal transform; 6 fixed channel groups; a defined window. Sensitivities: unresidualised, laughs excluded, smile group alone (Finding 11).
10. Count on train first (Finding 12's list). The primary decision is a sealed train cross-fit; test is read once as a replication, with its expected inconclusiveness stated (Finding 12).
11. Gates G1–G3 replace P0 (Finding 13).
12. Q2 at matched lag, against the O group; an equivalence null; "declines" as a separate outcome; cross-interaction growth stated as unmeasurable (Finding 14).
13. A numeric minimal effect, ICC 0.005 or the author's own number with its reason (Finding 15).
14. Replace §5 and §6 with the corrected predictions and outcome table above, with the author's predicted values (Finding 16).
15. Rule statements: denylist, relationship metadata, no BFI, the VAD and A13 amendment, aggregate-only output on the Mac, Q15 (including literature first), splits_v2 against v3, the 41-person shortfall, budget. Correct weakness 4 ("most pairs meet once"), which is factually wrong (Finding 17).
