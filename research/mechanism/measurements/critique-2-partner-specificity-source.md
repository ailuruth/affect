# Second critique of the measurement spec "is a listener's response specific to the partner, and do his words and turn times or his face carry it?" (version 3)

I am an independent critic. I wrote neither the spec nor the first critique. Read in full:
- the spec: measurements/partner-specificity-source.md, version 3, including the addendum;
- the first critique: measurements/critique-partner-specificity-source.md (its §7 checklist is checked item by item in §1 below);
- the SRM notes listed in mechanism/index.md under "The Social Relations Model …": Nestler et al. 2020, Pillinger et al. 2023, Wood et al. 2022, Hubbard et al. 2023, Kluger & Malloy 2019, Berrios et al. 2015, Sosa-Hernandez et al. 2026;
- data and rules: DECISIONS.md D70, D76, D94, D95, D117, D118, D124, D126, D127, D129, D134, D135; notes/mac-m3-measured-dyad-facts.md (with its correction section); research/seamless-interaction.md; research/harness/HARNESS.md (splits_v2, splits_v3); research/build/spec.md row A13; engine/dyads/loader.py (ALLOW_FIELDS, DENY_FIELDS); research/machine.md; brief.md Principles; questions.md Q15, Q16; mechanism/constraints.md K4 and open problem 2; measurements/face-foretells-words.md (for the hand-off format).

Numbers marked (est.) are my estimates from the stated rates, not measurements. The Seamless metadata CSVs are not in this checkout, so I could not count partners per person. The Mac can replace each estimate with an outcome-blind count on the train side in minutes. The verdict below depends on those counts, and the spec should be sealed only after them.

## Summary

**Verdict: ready after the listed fixes. It is not ready as written.** All fifteen items of the first critique's checklist are applied or deliberately superseded (§1), and the addendum is folded into the body, with two exceptions: the power table and the minimal-partner rule. The structure is sound: an SRM relationship component, an across-interaction S group, strata, a sealed train cross-fit, gates, and a source contrast on the off-diagonal cells. The fixes below are concrete and none changes the question. A spot-check of the revision against §8 is enough; a third full critique is not needed. But the count step (Fix 7) has to run on the Mac before sealing, because it decides whether either naturalistic stratum can decide anything.

As written, the measurement would most likely end **uninterpretable or inconclusive by construction**, for these reasons:

1. **The deciding sample is mostly removed by the spec's own rules (decisive; Findings 7, 8).**
   - splits_v2 keeps an interaction only if both people fall in the same split, so a train person keeps each partner with probability about 0.7, and a test person about 0.15.
   - Requiring ≥ 3 distinct partners *within the stratum* for every listener and every speaker (in effect the 3-core of the partner graph) then leaves an estimated **40–120 of 820 familiar and 10–30 of 216 stranger dyad-listener groups on train**, and about none on test.
   - The power table in §4 is copied from the first critique. That critique assumed all dyads and an S group not matched on position. Version 3's ±10 % position matching keeps about 19 % of S pair-pairs. Together, the pair-pair standard errors are 2–5 times the stated ones.
   - Under those rules, Q1a's null bound (upper bound < 0.005) is out of reach in both strata. The predicted "informative null among strangers" cannot be reached.
2. **G2 fails by design, and the outcome table then concludes nothing (decisive; Finding 13).**
   - G2 plants exactly the minimal effect (0.005) in the contingent part and asks for ≥ 80 % recovery. My estimate of that power is about 0.2 for familiar pairs and below 0.1 for strangers, even before the partner filter.
   - §6 says a failed gate means "nothing concluded", which would also block Q1a. G2's own row says only that a Q1 null is not reported. The two rules contradict each other.
3. **Two subtraction errors bias the instrument (serious; Findings 3, 5).**
   - Matching O and N on the *same prompt* for Rel_S subtracts the listener × topic variance, which S, built from different prompts, does not contain. That biases Rel_S toward the null, and nulls are the decisive outcome here.
   - The G3 placebo, as defined, has expectation −σ²_partner, not 0. Its "|point| < 0.002" rule is about a coin flip at the expected standard errors.
4. **The estimator map is incomplete (serious; Findings 1, 2).**
   - The SRM covers only Q1a.
   - Q1b, Q3, Q1w, Q2 and the gates are pair-pair only.
   - L, SC, RC and AG have no defined estimator.
   - The SRM itself is underspecified: directed or undirected dyads, the reciprocity covariances, dyad × session, the dependence between units of one interaction, the boundary at 0.
   - There is no rule for when the SRM and the pair-pair estimator disagree.
5. **The target and the unit decide what "specificity" means, and the spec does not say so (serious; Findings 6, 10, 11).**
   - The per-interaction rank transform and the baseline subtraction remove the expression *levels* that every published share, and readout AG, refer to.
   - The head groups are window means, which miss nods and shakes (D117 found them as 1–4 Hz power).
   - The face unit removes every moment in which the listener vocalises, including her laughs and backchannels. Its yield depends on the dyad.
6. **Positives are confounded with the session, and the only check is a ratio without an interval (serious; Finding 12).**
7. **Buildability (moderate; Finding 9).**
   - There is no "what to build" section, although the measurements README requires the hand-off format.
   - 2,000 crossed-bootstrap refits of a cross-classified REML model per group and stratum do not fit the stated 1–2 h.
   - The connected-component bootstrap is degenerate on this graph (splits_v1 found one giant component).

**Rules** (Finding 17): stated correctly. Small additions:
- cite D95 as the basis for the VAD transfer;
- name the exact A13 changes (one amendment serves both measurement specs);
- add a seal-refusal in the runner, as D135 has for F16;
- say that no text goes to the Claude route;
- note that D95 also permits voice features, so the missing prosody (and the T-majority caveat) is a transfer choice, not a property of the data.

## 1. The first critique's checklist and the addendum

| # | Checklist item (first critique §7) | Status in version 3 |
|---|---|---|
| 1 | Relationship component on S, W, O, X, N; S primary; W as surplus | Applied (§2) |
| 2 | Other conversation = other partner; P1 from other partners; key- and size-matched controls; kernel controls if kernel kept | Applied by supersession: P1 and the kernel are gone. **Key matching of O, X and N inside CRel is not stated** (Finding 4) |
| 3 | Offset against contingent; Q3 on the contingent part only | Applied |
| 4 | Listening-only baseline; exclusion band | Applied. The causal whole-interaction baseline sensitivity (Finding 4 there) was dropped; its reference point is ambiguous (Finding 6) |
| 5 | Three strata; session check; per-listener-interaction standardisation | Applied. SC is ill-formed (Finding 12); the standardisation has a cost the spec does not state (Finding 6) |
| 6 | Symmetric P0\*; T = words + times; F = non-articulator face, head, gaze; rank-matched equal-strength keys | Applied. Spans and the RRR target are unspecified (Finding 4) |
| 7 | Q3 on the off-diagonal D; inseparability rule; Fieller | Applied |
| 8 | Face unit; latency unit; VAD and A13 | Applied. The silence interval is ambiguous (Finding 10) |
| 9 | Rank-normal; 6 groups; window; sensitivities | Applied. "Share of variance removed by the residualisation" (Finding 11 there) is missing |
| 10 | Count first; sealed train cross-fit; test once | Applied. The count list lacks the k-core sizes and the train components (Finding 7) |
| 11 | Gates G1–G3 | Applied, inheriting two defects of the first critique's own G2 and G3 (Findings 5, 13) |
| 12 | Q2 at matched lag, against O, equivalence null, "declines" | Partly. **The 30–90 s lag band and the ≥ 180 s interaction length were dropped** (Finding 14) |
| 13 | Numeric minimal effect with a reason | Applied, but the reason is garbled (Finding 16) |
| 14 | Corrected §5, §6 and predicted values | Applied, with the author's predicted values |
| 15 | Rule statements; weakness 4 corrected | Applied. "No text to the Claude route" is not stated explicitly |

**Addendum, items 1–7.**
- **1, estimator:** folded into §2.
- **2, symmetric matching:** folded. The matching rule itself is wrong for Rel_S (Finding 3).
- **3, minimum partners:** folded, with consequences the addendum did not foresee (Finding 7).
- **4, standard readouts (RC, AG):** folded as readouts, with no estimators (Finding 1).
- **5, crossed bootstrap:** folded.
- **6, expected gate behaviour:** in the predicted values.
- **7, predicted values:** folded.

**Stale text.** The power table (§4) was not updated after items 2 and 3. The status lines still say "version 2 goes to a second critique".

## 2. Internal consistency (question 1)

**Finding 1. Not every readout has an estimator, and the SRM is primary for one readout only (serious).**

| Readout | Estimator defined in §2–4 | Gap |
|---|---|---|
| G1 | pair-pair C_O − C_N | It gates the cross-check, not the primary. The SRM's σ²_actor should pass too |
| G2 | pair-pair, planted contingent | No planting model, no SRM path, no planted offset (Finding 13) |
| G3 | pair-pair | Biased (Finding 5) |
| Q1a | SRM σ²_dyad share; pair-pair cross-check | No rule for disagreement |
| Q1b, Q3, Q3s | pair-pair only | The SRM has no contingent term |
| Q1w | pair-pair Rel_W − Rel_S | Its SRM analogue (σ²_dyad×interaction at lags ≥ 30 s) is not mapped |
| Q2 | pair-pair, in prose | Lag band and minimum length missing (Finding 14) |
| SC | "Rel", estimator unstated | Needs a dyad × session term (Finding 12) |
| L | "Rel_S(1) on the latency units" | P0\* is defined for face targets only. There is no residualisation for latency, and no rule for censored gaps in a covariance |
| RC | none | Needs directed relationship effects with a dyadic-reciprocity covariance, and actor–partner covariances for generalized reciprocity. The SRM as written has neither |
| AG | none | Needs a two-indicator (odd/even) SRM on interaction aggregates, as Hubbard (SOREMO) and Kluger & Malloy did. Its input is undefined, and it is incompatible with the per-interaction rank transform (Finding 6) |

**Fix.**
- Add an estimator table to §4 with one row per readout. State that the SRM decides Q1a, SC and L, and fits RC. State that the pair-pair estimator decides Q1b, Q3 and Q1w, and Q2 if Q2 is kept.
- For the contingent part, add the SRM-standard analogue as a sensitivity: dyad-specific random slopes on the 4-d projected T and F keys. The slope variance is a "partner-specific response function" in the model's own terms.
- **Disagreement rule**, sealed: if the pair-pair 95 % interval for Rel_S(1) excludes the SRM point estimate in a stratum, Q1a in that stratum is reported as "estimators disagree", not as pass or null. Add the row to §6.

**Finding 2. The SRM specification is too loose to fit and to compare (serious).** Do the two estimators estimate the same quantity?

**The target is the same, after Finding 3's fix:** the variance of the directed dyad-session relationship effect as a share of residual variance.

**They differ in four ways:**
- **Weighting.** The pair-pair estimator averages each listener first. REML weights by information, so dyads with more units count more. Under heterogeneous σ²_dyad the two are different averages.
- **Position.** The pair-pair estimator uses only pairs matched within ±10 %. REML uses all cross-interaction pairs and handles position only through the P0\* main effect.
- **Boundary.** REML is truncated at 0; the moment estimator is not.
- **Dependence.** See the last bullet of the Fix.

**Fix.** State the model:
- **Directed relationship effects.** r_ij is the effect of listener i toward speaker j. (r_ij, r_ji) is bivariate with one variance and a dyadic covariance; (a_i, p_i) is bivariate with a generalized-reciprocity covariance. This is the Nestler form; RC needs it.
- **Dyad × session.** Add it wherever a dyad meets in more than one session (improvised repeat pairs). Otherwise the improvised "dyad" variance pools across sessions, while the naturalistic one is dyad-session by construction, and the strata's Rel_S are different quantities.
- **Interaction level.** Directed dyad × interaction, plus residual.
- **Scale.** Residuals standardised per stratum × channel group over all units, never per listener. The decision is on the mean over the 6 groups of the per-group dyad share. The "total" is the residual variance after P0\*.
- **Within-interaction dependence.** Face units cluster inside long partner turns, so many units of one interaction lie within 24 s of each other and share windows or baselines. The resulting mechanical coupling, which can be negative, lands in σ²_dyad×interaction. When REML truncates that at 0, it pulls σ²_dyad down. Either thin units to ≥ 24 s spacing by a sealed greedy rule, or give the residual an exponential lag correlation within the interaction (Pillinger's route). Report the other as a sensitivity.
- **Intervals at the boundary.** For the REML estimate, the lower bound comes from the crossed bootstrap (percentile, which cannot exceed 0 when the truth is 0, so it is conservative). The upper bound for the null is the same interval's upper limit. Seal this.

**Is dyad × interaction identifiable?** Yes, given about 9 interactions per dyad and 2 or more units per interaction. σ²_dyad comes from between-interaction covariance within the dyad, σ²_dyad×interaction from within-interaction covariance beyond it, and the residual from within-interaction variance. Three caveats:
- the dependence above;
- interactions with fewer than 2 units contribute nothing to σ²_dyad×interaction (count them);
- in naturalistic V00, dyad and session coincide, so "dyad" there always means dyad-session (Finding 12).

**Finding 3. The prompt-status rule makes Rel_S subtract a component S does not contain (serious).** Let σ²_t be the prompt (topic) variance, σ²_{a×t} the listener × topic variance (her interest in this topic), σ²_{p×t} the speaker × topic variance, and w the share of O and N pair-pairs that share a prompt. S pair-pairs come from different interactions of one session, hence different prompts. Then:
- C_S = σ²_a + σ²_p + σ²_d (+ shared position terms);
- C_O = σ²_a + w(σ²_t + σ²_{a×t});
- C_N = w·σ²_t;
- C_X = σ²_p + w_X(σ²_t + σ²_{p×t}). X's prompt status is not stated in §2.

So Rel_S = σ²_d − w·σ²_{a×t} − w_X(σ²_t + σ²_{p×t}). The addendum cancels σ²_t between O and N, but leaves a **downward** bias of w·σ²_{a×t}, and a further one if X is prompt-matched. The bias is toward the null, which is the outcome this measurement treats as decisive. The position terms cancel under symmetric matching, as the addendum says.

**Fix.** Match the comparison groups to the target group's prompt status:
- for **Rel_S**, O, X and N are all *different-prompt*, as S is. This is always available and needs no recurrence count;
- for **Rel_W**, O, X and N are all *same-prompt* where available, as W is. Where same-prompt O is unavailable, Q1w's surplus also contains σ²_{a×t}; say so;
- count prompt recurrence *within* sessions. If a prompt recurs within a session, those pairs leave S.

**Finding 4. The contingent component is not fully defined (moderate).**
- **Key-matched subtraction.** "Rel_g(K) uses only pair-pairs whose key K marks them similar" must say that C_O(K), C_X(K) and C_N(K) are all restricted by the same global threshold. Otherwise CRel picks up the population's nonlinear response to similar inputs (what P0\* misses), and the listener's own response function (actor × input), neither of which is partner-specific.
- **The RRR target.** P0\* already contains both keys linearly, so a reduced-rank regression of a key onto the *residual* fits noise. Fit it onto the raw target, and fit it **in fold**: the decision is on train, so a train-wide RRR uses the outcome it is then tested on.
- **Spans.**
  - The T key covers his words "from the utterance start to the window end". P0\*'s "his words (e64)" must cover the same span.
  - §2 puts "his face during the utterance" in P0\*; §3 puts "his concurrent face" there. State both spans: the segment, and the window.
- **"Each listener averaged first"** is undefined for X and N, which have two listeners. Average by the focal listener of the first unit.
- **The similarity threshold** is a single global value on train (not a per-dyad top 20 %). State it.

**Finding 5. The G3 placebo is biased by construction, and its tolerance is below its noise (serious).** "Rel with another partner's session substituted as S" takes pair-pairs of the same listener with *different* partners, which is exactly the O group. If C_X is still computed on the real speakers:

Rel_G3 = C_O − C_O − C_X + C_N = −σ²_p.

σ²_p is expected near 0 for smiles (Wood 4 %, Hubbard ≈ 0), but not for brow, lids, head and gaze: Hubbard found 20–39 % partner variance for negative expressions, and Kluger & Malloy about 15 % for a turn behaviour. Wherever the per-window σ²_p exceeds 0.002, G3 fails without any miscalibration. Separately, "|point| < 0.002" with a standard error of 0.003–0.01 (Findings 7, 8) passes only about 20–50 % of the time when everything is right. (Both defects come from the first critique's G3.)

**Fix.**
- Recompute all four groups under the relabelled partner, so that X uses other listeners with the *fake* speaker. Or define G3 = C_{S\*} − C_O directly.
- Pass: the interval contains 0, and |point| < 1 standard error of the same estimator.
- The runner computes and writes the gates, then **refuses** to compute any Q readout until the gate results are written. "Fix and re-seal" after a G3 failure is then free of the Q outcomes.

**Finding 6. The target transform decides what Rel measures (serious).**
- **Levels are gone.** The rank-normal transform per listener-interaction gives every listener-interaction the same marginal distribution. The baseline subtraction then removes any level that persists across the session ("she smiles more with him throughout").
  - What remains is the **dyad-specific mean response change** at the units, relative to her spread in that interaction. Name it so; "offset" suggests a level.
  - Every published share in the addendum (Hubbard, Wood, Pillinger, Kluger & Malloy) is of levels. **AG cannot be computed comparably from this target.**
- **Amplitude is partly gone.** Scaling each interaction separately compresses an interaction in which she reacts strongly, which attenuates "she reacts more to him". That is the price of removing session gain. Name it.
- **Zero floors.** With most frames at 0 (D124), the transform maps a large tied mass to one score. State the tie rule (average ranks).
- **Head groups.** A 3.7-s mean of pitch or yaw measures posture drift: a nod or a shake averages to about 0. D117 found nods (pitch ×1.97) and shakes (yaw ×4.15) as **1–4 Hz power**, resolvable at 10 Hz.
- **Gaze group.** D117 leaves the gaze axes open. A mean of two standardised columns of unknown orientation is an arbitrary direction.
- **Baseline reference point.** "In the 20 s before" does not say before what. If it means before the segment end, the baseline contains her face during his segment, so the early part of her response to it is subtracted.

**Fix.**
- Define AG on listening-frame levels per interaction, normalised per listener across all her interactions in the stratum, with odd and even windows as the two indicators.
- Add a Q1a sensitivity with per-listener normalisation. It keeps the dyad's amplitude, but also session gain, so read it with SC.
- Head groups: log 1–4 Hz power (window minus baseline) as primary, the window mean as a "posture" sensitivity.
- Gaze: the norm of the deviation from the baseline mean (two columns, so sign-free).
- Baseline: [segment start − 20 s, segment start), listening frames only, primary. The current reading is a sensitivity.
- All of this is fixed before sealing.

## 3. Feasibility and power (question 2)

**Finding 7. The ≥ 3-partner rule, within stratum and for every person, leaves little or nothing to decide on (decisive).**

**What drives it:**
- splits_v2 drops every interaction whose two people fall in different splits (HARNESS: 10,088 dropped). A train person keeps each partner with probability about 0.7, a test person about 0.15.
- Naturalistic V00 pairs never repeat across sessions, so partners equal sessions.
- **Train:** 518 naturalistic sessions (4,664 interactions at about 9 per session), so 1,036 person-slots over an estimated 450–550 naturalistic train people. That is about **2 sessions per person (est.)**. Familiar people mostly arrive with a friend, a spouse or a coworker: about 410 familiar train sessions over an estimated 450–500 familiar train people, so about 1.6–1.8 familiar partners each (est.).
- **"Every listener and every speaker has ≥ 3"** must be applied iteratively, because removing people lowers their partners' counts. The result is the **3-core** of each stratum's partner graph, which is smaller than the share of people with 3 partners.
- **"O within the same stratum"** means a familiar listener needs other *familiar* partners.

**Estimated survival (dyad-listener groups, est.):**

| Sample | Before the rule | ≥ 3, within stratum, 3-core (v3) | ≥ 2, partners from any naturalistic stratum, 2-core |
|---|---|---|---|
| Train familiar | about 820 | **40–120** | 250–370 |
| Train stranger | about 216 | **10–30** | 65–100 |
| Test familiar | about 33 | **about 0–6** | 5–15 |
| Test stranger | about 5 | **0** | 0–2 |
| Train improvised | about 1,200 | most (actors meet many partners; 195 V00 repeat pairs) | most |

The rule leaves the *replication* stratum intact and removes most of both deciding strata. The test-side replication is empty. HARNESS also notes that neither val nor test has a person with both familiar and stranger sessions, so on test only within-stratum person effects exist.

**Is ≥ 3 needed?**
- **The moment estimator** is unbiased with ≥ 2 partners, provided the *same* listener set enters S, O, X and N. The sum C_S − C_O − C_X + C_N is formed from group means, and no per-listener subtraction is involved.
- **REML** is consistent in unbalanced designs. People with one partner add information on σ²_a + σ²_d, and people with two or more separate the two.
- Nestler's warning concerns person-effect *estimates* and two-step use, not the variance components.
- So ≥ 3 buys stability at a price the sample cannot pay.

**The familiar stratum has a second identification problem.** If most familiar people have one familiar partner, "responding to *this* friend" cannot be separated from "responding to a friend" (actor × familiarity) except through the few people with ≥ 2 familiar partners. Within-stratum O avoids leaking actor × familiarity into Rel_S, but at the cost of the sample.

**Fix.**
- **The deciding sample is the 2-core** of each naturalistic stratum. The 3-core is a sensitivity (readout R).
- **One naturalistic SRM** with common actor and partner effects, an **actor × familiarity variance** (identified on the train people with both familiar and stranger sessions), and stratum-specific σ²_dyad. The decision quantities stay stratum-specific, so nothing is pooled for a decision.
- **State the familiar reading.** Rel_S(familiar) is "this partner beyond friends in general" only to the extent that people with ≥ 2 familiar partners support it. Report their count.
- **Count first** (outcome-blind), and add to §4's list:
  - per-stratum 2-core and 3-core sizes (people, dyads, units);
  - familiar partners per familiar person;
  - the number of train people with both strata;
  - prompt recurrence within sessions;
  - connected components on **train** per stratum, not only on test.
- **Seal a floor.** If a stratum's G2 minimal detectable effect at 80 % power (MDE80, Finding 13) exceeds 0.01, that stratum is declared **undecidable in these data** in the sealed entry, before any readout.
- **Option, with its cost.** Adding the train↔val straddling interactions (no test person, ever) would raise the retained share of partners from about 0.7 to about 0.85. That needs a further transfer and the operator's go-ahead. It is not needed if the 2-core suffices.
- **Test.** The replication is "familiar, 2-core, expected near empty". Say so, or drop it.

**Finding 8. The power table is stale, and position matching costs a factor of about 2.3 (serious).**

**Model.** The first critique's model is SE ≈ 1.7·√(1/(P·G))/√6, with P pair-pairs per dyad-listener group.
- About 36 units per group (9 interactions × 4) give about 576 cross-interaction pairs.
- **The SRM uses all of them.** The pair-pair S group, matched on position within ±10 %, keeps about 19 % (two uniform positions fall within 0.1 of each other with probability 0.19), so P ≈ 110.
- For the contingent part, CRel(T ∨ F) has a standard error about √2 times that of Rel(1) (a nested subset of about a third). One key alone (f = 0.2) has about 2 times.

| Groups G | SE Rel_S(1), SRM | SE Rel_S(1), pair-pair | SE CRel(T) or CRel(F), pair-pair | Power of G2 at 0.005 (T alone) |
|---|---|---|---|---|
| 820 (familiar, no filter) | 0.0010 | 0.0023 | 0.0046 | about 0.19 |
| 300 (familiar, 2-core) | 0.0017 | 0.0038 | 0.0076 | about 0.10 |
| 216 (stranger, no filter) | 0.0020 | 0.0045 | 0.0090 | about 0.08 |
| 80 (stranger, 2-core) | 0.0032 | 0.0074 | 0.015 | about 0.05 |
| 30 (3-core, either) | 0.0053 | 0.012 | 0.024 | about 0.04 |

All values are estimates. The crossed bootstrap is conservative, and "a bound counts only if it holds under both" widens these further. Even with the factor 1.7 removed and no position matching, G2 for strangers stays below 0.6.

**Consequences for the predictions:**
- **Q1a null** ("upper bound < 0.005") is reachable only by the SRM, and only with SE ≲ 0.002: familiar 2-core yes, stranger 2-core marginal, any 3-core no.
- **Q1b null** is unreachable everywhere.
- **Q3** is reached only if CRel exceeds about 0.015–0.03.
- **Q2:** see Finding 14.

**Fix.**
- Replace the power table with these estimates, labelled est., and with the counts from Finding 7 once made.
- Make the SRM the decider for Q1a, as §2 already says, with the pair-pair as the cross-check.
- State in the sealed entry which nulls are reachable in which stratum, from G2's MDE80 (Finding 13).

**Finding 9. Bootstrap, compute and the missing build section (moderate).**
- **Component bootstrap.** The "connected components" alternative is degenerate if the stratum graph has one giant component, as splits_v1 found for the whole set (34,765 files). Name the person-level crossed scheme: the pigeonhole bootstrap (Owen 2007; general knowledge, not read), which resamples listeners and speakers independently and is conservative. Use components only if a stratum has ≥ 30 of them.
- **Compute.**
  - Each crossed REML fit with about 10⁴–10⁵ units and thousands of random-effect levels takes seconds to minutes (est.). 2,000 resamples × 2 schemes × 6 groups × 3 strata is about 72,000 fits, far beyond 1–2 h.
  - G2's 200 replicates each need both bootstraps as well.
  - The O, X and N pair-pairs, enumerated, run to about 10⁸–10⁹ (est.).
  - There is no named library. R is not on the Mac (machine.md), and statsmodels' MixedLM is slow on crossed effects.
- **Fix.**
  - Pair-pair estimator: from binned sufficient statistics (residual sums per listener × speaker × interaction × position decile × prompt status), so each bootstrap is a reweighting.
  - SRM: name the implementation, and set B for the REML bootstrap from a timing run on synthetic data (e.g. B = 500).
  - G2: run with the same procedure, at a reduced number of replicates if the timing demands it, stated.
  - Add a "What to build and in what order" section in the hand-off format (as in face-foretells-words.md §3):
    - (A) amend A13, transfer VAD, make the outcome-blind counts, time both estimators on synthetic data;
    - (B) seal, from the counts;
    - (C) gates on train;
    - (D) Q readouts on train;
    - (E) test, once.
  - The runner refuses each step before the previous one is written, as eval/f16_lambda.py does (D135).

## 4. The face unit (question 3)

**Finding 10. Yield is plausible, but three conditions are unchecked (moderate).**
- **Expected yield.** The first critique estimated about 4 face units per listener-interaction: about 30 partner segments, 15–20 % with ≥ 3.7 s of listener silence and a margin, 0.85 with a baseline, 0.9 valid. I find it plausible, at 3–6. Segment ends inside a partner's turn are common (about 61 segments in 208 s, so about 3.4 s each). Silence through 4.5 s is limited by backchannels.
- **Clustering.** Units come in runs inside long turns, a few seconds apart. Effective units per interaction are therefore fewer than the count. Position coverage is uneven, which lowers the matched-S yield below Finding 8's 19 %. It also feeds the within-interaction dependence in Finding 2.
- **VAD crosstalk.** If a participant's VAD picks up the partner's voice, "listener silent while he continues" almost never holds, and the yield collapses to mutual pauses. One pair showed JawDrop following own VAD at r 0.51–0.59 (seamless-interaction.md), but bleed was not checked.
- **The silence interval** is ambiguous. State: no listener VAD speech and no listener word on [segment end, segment end + 4.5 s), and the listener not speaking at the segment end.

**Fix.** Add to the counts:
- the distribution of units per listener-interaction, and the share of interactions with ≥ 2 units;
- the spacing between units;
- the matched-S yield;
- the share of the partner's word time during which the listener's VAD is on while she has no words (crosstalk). If it exceeds about 10 %, the unit uses words plus a jaw-drop-free test (JO below its listening median) instead of VAD. This is decided before sealing.

**Finding 11. The unit selects on the listener's own behaviour, and that can create or remove dyad variance (serious).**
- **What is excluded.** Every unit is a moment of *silent listening while he continues*. Vocal backchannels and **the listener's laughs** (vocal, so caught by VAD) remove the unit.
  - Laughter is the smile-group behaviour with the strongest dyadic structure in the literature (Wood: dyadic reciprocity 0.38).
  - So the "laughs excluded" sensitivity is already half applied by construction: only *his* laughs remain.
- **Dyad-dependent selection.**
  - The rate of silent-listening moments varies by dyad: an engaged listener backchannels more. It also varies by partner: some speakers take long turns.
  - Where the rate is low, the moments that pass are atypical, for example disengaged listening with gaze away. Such a dyad-level shift in *which moments are kept* appears as σ²_dyad without any partner-specific response.
  - In the other direction, range restriction attenuates true dyad variance.
  - So the sign of the bias is unknown. Rel is in any case **conditional on silent listening**.
- **Strata differ in selection.** Familiar pairs overlap and backchannel more (est.), so the familiar–stranger contrast compares differently selected moments.

**Fix.**
- Report two selection outcomes per listener-interaction: the unit yield (the silent-through rate) and the listener's vocalisation rate during his turns. Fit the same SRM to each, giving a Rel_S of the selection itself. Both are listener behaviours, readable from VAD and words.
- **Selection sensitivity:**
  - Q1a with the listener-interaction's yield added to P0\* as a covariate;
  - Q1a on a relaxed unit (≥ 2.0 s window [0.3, 2.3), the same margin), which keeps more vocally active dyads.
  - If Rel_S moves by more than its standard error under either, the reading is "selection-sensitive".
- Name the conditional reading in §1 and §6: "partner-specific *silent listening* response".
- Report yields by stratum.

## 5. Sealed predictions and outcomes (question 4)

**Finding 12. The session confound: SC is a ratio without an interval, and the default reading is not stated (serious).**
- In naturalistic V00, dyad = session. Rel_S therefore holds the listener's own state that day (mood, fatigue, posture, seat, light, tracker fit) as much as anything about him. The per-interaction transform removes gain, not state. This listener × session term is probably the largest part of any positive Rel_S. It is not partner specificity.
- **The confound only inflates Rel_S.** A null is therefore conclusive (it bounds both), and a positive is ambiguous. The spec should say so: it explains why nulls are the decisive outcome.
- **SC is ill-formed.**
  - "Rel across sessions / Rel within a session ≥ 0.5" is a ratio whose denominator may be near 0, and the readout has no interval. This is the defect the first critique fixed for Q3.
  - It is also measured on actors, whose interactions follow scenarios that set the partner's attitude per interaction. Their within-session dyad covariance may be small for reasons absent from naturalistic pairs, and professionals' day-state may differ from lay people's.
  - The spec says it is a report, yet §6 uses it to decide readings.

**Fix.**
- On the improvised repeat pairs (about 95 on train, est.: 195 in V00 × 0.49 for both in train), fit σ²_dyad and σ²_dyad×session in the SRM.
- **SC** = σ²_dyad / (σ²_dyad + σ²_dyad×session), with a crossed-bootstrap interval, interpreted only if the denominator's lower bound exceeds 0.005.
- **Default:** a naturalistic Q1a pass is labelled "dyad-session specificity", and becomes "partner" only if SC's lower bound is ≥ 0.5. State the transfer caveat (actors, scenarios).

**Finding 13. G2 needs restructuring: a planting model, a planted offset, per-stratum results, and a role that does not block everything (decisive).**
- **No planting model.** "A planted ICC 0.005 contingent component" depends on the similarity threshold. Define it generatively: add b_ij·z_K(u) to each unit's residual, with a dyad-specific slope b_ij ~ N(0, τ²) on the projected key z_K. Choose τ² analytically on the train key distribution so that the expected CRel_S(K) at the sealed threshold equals the planted value.
- **No offset.** Q1a, the primary readout, is never planted, and the SRM path is never exercised. Plant σ²_dyad as well.
- **The size is chosen badly.** Planting exactly the minimal effect and requiring ≥ 80 % recovery makes G2 a power requirement. By Finding 8 it fails in every stratum. By §6 ("G1, G2 or G3 fails: nothing concluded"), that blocks Q1a too, contradicting G2's own row.
- **Per stratum** is not stated.

**Fix.**
- **G2a (offset, SRM and pair-pair)** and **G2b (contingent, pair-pair; T and F separately)**, per stratum. Each is run with exactly the decision procedure: the same sample, both bootstraps, "holds under both".
- **The gate tests calibration, not power.** At a planted 0.01 the bias must be within ±20 %. At 0 and at 0.01 the 95 % intervals must cover in ≥ 90 % of replicates.
- **Power becomes the MDE80**, read from a grid of planted sizes (0, 0.0025, 0.005, 0.01, 0.02). It is written into the sealed entry before any readout and decides which nulls may be reported. A null of Q1a or Q1b is reported only where its MDE80 ≤ 0.005. Otherwise the readout is "inconclusive by design", stated in advance.
- **§6:** a calibration failure of G2a blocks Q1a; one of G2b blocks Q1b and Q3. G1 is per stratum and gates both estimators.

**Finding 14. Q2 is inconclusive by design and overclaims (moderate).**
- **It cannot reach a decision.** Pair-pairs in the same half of an interaction ≥ 180 s long, at lags of 30–90 s, number about 0.5 per half per listener-interaction (est.). Familiar, unfiltered, that is about 2,000 per half, so SE(G) ≈ 0.013. Strangers ≈ 0.026.
  - The "no growth" null (both bounds within ±0.005) is unreachable.
  - A pass needs G ≳ 0.026–0.05, an order of magnitude above the predicted Rel_S.
- **It is underspecified.** Version 3 dropped the lag band and the minimum length.
- **The meaning is wrong.**
  - G uses the W-group component minus O, so it also grows with the partner component and with within-conversation state, topic and entrainment. The spec itself excludes those from partner specificity (Q1w).
  - "Q2 passes → within-minutes accumulation is human-like" therefore overclaims.

**Fix.**
- Demote Q2 to a report, with its expected SE sealed.
- Compute it on full Rel_W (subtracting the X and N late-minus-early differences too).
- Restore the 30–90 s band and the ≥ 180 s length.
- Rename it "growth of within-conversation dyadic covariance".
- Remove "no growth" and "growth" from the decision rows of §6.

**Finding 15. The outcome table lacks rows, and some report readouts are ill-formed (moderate).**
- **Missing readout.** "Familiar ≫ stranger" has no readout in §5. Add **FS** = Rel_S(familiar) − Rel_S(stranger), with an interval, read with the actor × familiarity caveat (Finding 7) and the selection caveat (Finding 11).
- **Missing rows:**
  - L positive, or null. Its consequence: turn timing carries dyad-specific structure, which is T-typed and available to the learning sector. This is the most likely positive result;
  - estimators disagree (Finding 1);
  - a gate fails in one stratum only;
  - the improvised replication contradicts a naturalistic result;
  - the test replication contradicts train, or is empty;
  - a Q1a pass labelled "dyad-session" (Finding 12);
  - a selection-sensitive result (Finding 11);
  - a stratum declared undecidable from its MDE80 (Finding 7).
- **Ambiguous rows.** The rows "Q1a passes, Q1b null" and "Q1b passes, Q3 …" do not say which stratum. Write each row per stratum. "Familiar → slow accumulation over sessions" must also carry the actor × familiarity caveat.
- **RC and AG.** At a per-window ICC of order 10⁻³, a reciprocity *correlation* is a ratio of two near-zero variances. Report covariances, and a correlation only when both variances' lower bounds exceed 0.005.
- **L.**
  - Define its residualisation: P0\*'s inputs, without his concurrent face, onto the signed gap.
  - Censored gaps take the top rank, tied.
  - Note that the per-listener rank transform removes the actor component by construction, so G1 does not apply to L.

**Finding 16. Wording and small omissions (minor).**
- **Minimal effect.** "ICC 0.005. That is below the population words → face R² of 0.0017 × 3 groups" is garbled.
  - 0.005 is about *three times* 0.0017.
  - D134's R² is for three different readouts (V, A and T, read 0.5–5 s after an utterance through Π̃₀), not for 3 of these channel groups.
  - Say "about three times what the population words model explains of a listener's face change on a comparable target (D134), extrapolated".
- **Pillinger.** Its cross-lags are not the spec's key similarity (the Pillinger note says the analogy is partial). Keep the prediction "CRel ≈ 0", with that caveat.
- **Kluger & Malloy** is about question asking, not latency, and its relationship term is dyad × occasion. That is support by analogy for "L positive", not evidence.
- **"G1 passes easily"** rests on actor shares of *levels*. G1 is on response change (Finding 6). It is still likely, but the reasoning should say "change".
- **Small items from the first critique:**
  - report the share of target variance P0\* removes;
  - restore the causal whole-interaction listening baseline as a sensitivity;
  - report CRel_F on the smile group (covered if the smile-only sensitivity includes CRel; state it).
- **Q3's "F carries more: conclusive"** is conclusive relative to T *as represented*: e64, which keeps 59 % of MiniLM's variance (D134), plus four timing numbers. Since e64 is the engine's own representation (D126), that is the right comparison for K4. Say so.
- **Stale status lines** (version 2 references).

## 6. Rules (question 5)

**Finding 17. Correct as stated; add the following (minor).**
- **Labels.** Correct:
  - A13 loader and denylist;
  - `emotion_*` never opened;
  - MiniLM and e64 the only text models;
  - relationships.csv is session metadata (familiar or stranger, `relationship_detail`), not an emotion label;
  - participants.csv (BFI-2) never read.
  
  Add: the measurement uses `relationship` only, never `relationship_detail`. If the detail is wanted (spouse against coworker), say why.
- **VAD and A13.** Correct that A13 says "VAD … never opened", so it must be amended. Add:
  - the data-use basis already exists. VAD is a voice-timing number, which D95 permits (as face-foretells-words.md §2 says), so the change is to the engineering guard, not to the operator's data approval;
  - the change is the A13 row in research/build/spec.md, `ALLOW_FIELDS` in engine/dyads/loader.py (`metadata/vad`: jsonl) and A13's test;
  - **one amendment serves both measurement specs**. Name it once for the operator with C1/C2.
- **Prosody.** D95 also permits voice features (pitch, loudness, timing), file by file. D118 simply did not transfer audio. So "voice prosody … unmeasured in these data" means *not transferred*. The T-majority upper-bound caveat could be removed by a voice-feature transfer, a much larger one (the audio files, reduced file by file). Leaving that out is a cost choice; state it as such.
- **Data stays on the Mac.** Correct (aggregate-only output; the Mac session is a Claude Code session). Add:
  - intermediate per-unit files live outside the git tree, under ~/affect-models or the ignored research/data/;
  - the runner prints only aggregates;
  - no text goes to the Claude route.
- **Q15.** Correct:
  - a human regularity, not a criterion for ranking cores;
  - no P0\* or kernel loaded by the engine;
  - never a "human-like specificity" score;
  - literature first, done and cited as read or not read, with Kenny's primaries named as unread.
- **Split discipline.** Correct (test once; the 41 < 50 shortfall; v2 against v3 and the two twins dropped in R). Add:
  - test is read only after the train readouts are written and committed (a refusal in the runner, as D135);
  - no test person's data enters any other step;
  - the stated departure from "test decides" is reasonable, and remains the operator's to overrule.
- **Budget.** Memory and disk are plausible, within machine.md's 6 GB and the disk floor. Run time is not (Finding 9). Restate it after the timing run.

## 7. What would make the result uninterpretable (question 6)

In order of likelihood, if unfixed:
1. **G2 fails in every stratum, so nothing is concluded** (Findings 8, 13).
2. **Q1a inconclusive in both naturalistic strata**, because the 3-core leaves too few dyads (Finding 7). The most likely and most useful outcome, an informative null among strangers, becomes unreachable.
3. **A Q1a null biased toward 0** by the prompt-matched O group (Finding 3). That is the one outcome the confound otherwise makes decisive.
4. **G3 fails whenever partner effects exist in brow, lid, head or gaze** (Finding 5).
5. **A Q1a positive cannot be labelled**: session, or selection (Findings 11, 12).
6. **SRM and pair-pair disagree** with no rule (Findings 1, 2).
7. **Head and gaze groups that measure posture and arbitrary directions** dilute the six-group mean with near-null groups (Finding 6).

With the fixes, the likely results are: L positive; Q1a decidable in the familiar 2-core and marginal in strangers; Q1b and Q3 inconclusive by design, stated in advance. That is still worth the run. A Q1a null among strangers at MDE80 ≤ 0.005 would tell open problem 2 that within-session formation has no human target in these data. A familiar positive labelled "dyad-session" would bound the established case.

## 8. Fixes required before hand-off (checklist)

1. **Estimator table** in §4, one row per readout. SRM for Q1a, SC, L and RC; pair-pair for Q1b, Q3 and Q1w; the random-slope SRM analogue of CRel as a sensitivity; a sealed disagreement rule and its §6 row (Finding 1).
2. **State the SRM** (Finding 2):
   - directed relationship effects with dyadic- and generalized-reciprocity covariances;
   - dyad × session for repeat pairs;
   - dyad × interaction;
   - the within-interaction dependence (≥ 24 s thinning or a lag-decay residual, the other as sensitivity);
   - standardisation per stratum × group; the decision on the mean of per-group shares;
   - boundary-aware intervals.
3. **Prompt status matched to the target group**: different-prompt O, X and N for Rel_S; same-prompt for Rel_W; X's status stated; within-session prompt recurrence counted (Finding 3).
4. **Contingent part**: O, X and N restricted by the same global threshold; RRR fitted in fold onto the raw target; identical word and face spans in P0\* and the keys; the listener-averaging rule for X and N (Finding 4).
5. **G3**: relabel all four groups, or use C_{S\*} − C_O; tolerance of 1 SE; the runner refuses Q readouts before the gates are written (Finding 5).
6. **Target** (Finding 6):
   - rename "offset" (dyad-specific mean response change);
   - define AG on per-listener-normalised levels with odd and even indicators;
   - a per-listener-normalisation sensitivity;
   - ties;
   - head groups as 1–4 Hz power;
   - gaze as the deviation norm;
   - the baseline before the segment start.
7. **Deciding sample** (Finding 7):
   - the 2-core per stratum, with the 3-core as sensitivity;
   - one naturalistic SRM with an actor × familiarity variance and stratum-specific σ²_dyad;
   - the familiar identification stated;
   - the extended outcome-blind count list;
   - the MDE80 floor that declares a stratum undecidable before any readout;
   - the test replication restated.
8. **Replace the power table** with position-matched, filtered estimates. State which nulls are reachable where (Finding 8).
9. **Build section and budget** (Finding 9):
   - the stages, each with a runner refusal;
   - binned sufficient statistics;
   - the named SRM implementation and a timing run;
   - the pigeonhole bootstrap, with components only if ≥ 30 exist;
   - run time restated.
10. **Face unit** (Finding 10): the exact silence interval; counts of yield, spacing, matched-S yield and VAD crosstalk, with the pre-sealed fallback.
11. **Selection** (Finding 11): the yield and vocalisation SRMs; the yield-covariate and relaxed-unit sensitivities; the conditional reading named in §1 and §6.
12. **Session** (Finding 12): SC as σ²_dyad / (σ²_dyad + σ²_dyad×session) with an interval and a denominator rule; positives labelled "dyad-session" by default; the conclusive-null asymmetry stated.
13. **G2 rebuilt** (Finding 13): G2a (offset) and G2b (contingent), per stratum, through the decision procedure; a generative planting model; calibration as the gate; MDE80 from a grid, sealed and used for the null rule; §6 gate rows per readout.
14. **Q2** demoted to a report on full Rel_W, with the 30–90 s band and ≥ 180 s length restored, and renamed (Finding 14).
15. **Outcome table** (Finding 15): the FS readout; rows for L, disagreement, per-stratum gates, replication conflicts, dyad-session, selection-sensitive and undecidable; every row per stratum; RC and AG as covariances; L's residualisation and censoring defined.
16. **Wording** (Finding 16): the minimal-effect reason; the Pillinger and Kluger caveats; G1 on change; the missing small sensitivities; Q3 relative to e64; the status lines.
17. **Rules additions** (Finding 17): `relationship` only; D95 as the VAD basis; the exact A13 changes, one amendment for both specs; prosody as a transfer choice; per-unit files outside git and no text to the Claude route; test read only after the train results are committed.
