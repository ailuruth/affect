# Measurement spec: is a listener's silent-listening response specific to the partner, and do his words and turn times or his face carry it? (version 4.2)

Status: **version 4.2 (2026-11-30):** 4.1 plus the head/gaze transform correction (§4) and the amendment partner-specificity-after-stage-a.md (version 2), which is binding where it differs. **Version 4.1 (2026-11-30).** Version 4 was spot-checked (spot-check-partner-specificity-source.md): ready after fixes; all applied here (§11b). **Handed off** as to-test/partner-specificity-source.md.

Version 4: It applies all 17 fixes of the second critique (critique-2-partner-specificity-source.md §8; map in §11 here). It is written for splits_v3 (D139, D144), for amendment WT (word-timing-fallback.md, version 2), for the fixed lists (wt0-lists.md) and for the fold-refit lesson (measurements README, lesson 6).
- Version 1: first critique, not ready, 17 findings. Version 2 applied it. Version 3 folded in the SRM addendum. Version 3 then had its second critique: ready after 17 fixes, with a spot-check against its §8 enough. This version goes to that spot-check, then to hand-off.

## 1. Why it matters, and what exactly is measured

constraints.md K4 forces the agent's learning sector to be taught only by his words, his turn times, the agent's own acts and time, never by his face. Open problem 2 asks how the agent can then become specific to *him*. This measures, in people as an agent's sensors would see them:
- **(a)** how much of a listener's **silent-listening** response is specific to the partner, beyond what she shows to anyone and what he draws from anyone;
- **(b)** whether that specificity is a **dyad-specific mean response change** or a partner-specific **response function** (contingent on what he does);
- **(c)** for the contingent part, whether T-typed inputs (his words and turn times) or F-typed inputs (his face, head and gaze) carry more of it;
- **(d)** whether **turn timing** (her reply latency) carries dyad-specific structure. Timing is T-typed and available to the learning sector.

**What a result can and cannot say.**
- **Conditional reading.** Every face readout is about moments when she listens silently while he goes on. Moments with her backchannels and vocal laughs are excluded (§4, selection).
- **Session.** In naturalistic Seamless, dyad = session. A positive Rel_S therefore includes her state that day (mood, seat, light, tracker fit). It is labelled **"dyad-session specificity"** unless SC says otherwise (§6). That confound only inflates Rel_S, so **a null is conclusive** (it bounds both) and a positive is ambiguous. This is why nulls are the decisive outcomes here. **Under amendment WT** a null is weaker: undetected vocalisation adds noise and biases toward the null (WT §7). Every null under WT is labelled "null under WT", including L's, which times her first *transcribed* word.
- **T against F.**
  - "T carries more" is an **upper** bound on T's share. Voice prosody is F-typed and was not transferred. D95 permits voice features, so this is a transfer choice, not a property of the data.
  - "F carries more" is conclusive relative to T *as the engine represents it*: e64 (D126, keeping 59 % of MiniLM's variance, D134) plus four timing numbers. That is the right comparison for K4.
- **Horizon.** A Seamless V00 session is one pair doing a median of 9 interactions on different prompts, about 30 minutes together. Naturalistic participants meet up to 10 partners across sessions. Sessions are labelled familiar or stranger (`relationship` in relationships.csv: session metadata, not an emotion label).

## 2. Estimand: the relationship component (Social Relations Model)

**Residuals.** Every face unit's target is residualised on **P0\***, fitted out of fold by the dyadic cross-fit rule of §5. P0\* contains:
- **his words:** e64 over the same span as the T key, from his segment start to the window end;
- **his turn timing:** segment duration, words per second, the preceding gap, overlap;
- **his face:** non-articulator channels, head and gaze, over two stated spans, his segment and the window, each as a mean;
- **laugh-onset indicators** (engine/dyads/laughs.py `laugh_onsets`, the D127 instrument; any parameter it fitted on train is refitted out of fold): **his** onsets anywhere in his segment and the window; **hers** only before the window starts. Her onsets inside the window are derived from the target and would remove partner-specific laugh responses before Rel is measured;
- **relative position** in the interaction;
- **nonlinear echo terms:** binned his-smile × window-lag on the D129 smile group.

The share of target variance P0\* removes is reported. e64 is an unsupervised projection (D126). **Its version is fixed at the seal (stage B):** the splits_v3 refit if the M3 pipeline has provided it by then, otherwise the D126 fit (made on the splits_v2 train side, which may include a few splits_v3 test people; label-free, recorded).

**Primary estimator: the SRM**, per channel group, fitted by REML (Bayes as a sensitivity). The model:
- **Person effects.** Actor (listener) a_i and partner (speaker) p_i, bivariate per person with a **generalized-reciprocity** covariance.
- **Relationship effects.** Directed r_ij (listener i toward speaker j). The pair (r_ij, r_ji) is bivariate, with one variance σ²_dyad and a **dyadic-reciprocity** covariance (the Nestler form).
- **Dyad × session,** wherever a dyad meets in more than one session (improvised repeat pairs). In naturalistic V00, dyad and session coincide, so σ²_dyad there is dyad-session by construction.
- **Directed dyad × interaction,** plus a residual.
- **Actor × familiarity variance**, in one naturalistic SRM with common actor and partner effects and stratum-specific σ²_dyad. It is identified on the train people with both familiar and stranger sessions. Decision quantities stay stratum-specific, and nothing is pooled for a decision.
- **Scale.** Residuals are standardised per stratum × channel group over all units, never per listener. The "total" is the residual variance after P0\*. The decision quantity is the mean over the 6 groups of the per-group share σ²_dyad / total.
- **Within-interaction dependence.**
  - Primary: units thinned within an interaction by a sealed greedy rule (earliest first) so that no two kept units' **full spans** overlap (§3).
  - Sensitivity: all units, with an exponential lag correlation of the residual within the interaction.
- **Implementation.** Named in stage A after a timing run on synthetic data. Candidates on the Mac: a Python crossed-REML fitter, or a moment/REML hybrid. The choice is sealed with B, the number of bootstrap resamples.

**The pair-pair moment estimator** (cross-check for Q1a; decider for Q1b, Q3 and Q1w). Two response units of the same focal listener, in five groups:

| Group | Pair-pair | Prompt status |
|---|---|---|
| **S** (primary) | same listener, same partner, a different interaction of the same session, matched on relative position ±10 % | different prompt (by construction; within-session prompt recurrences leave S) |
| **W** | same listener, same interaction, \|Δt\| ≥ 30 s, no overlap of windows or baselines | same prompt |
| **O** | same listener, another partner in another naturalistic session (same stratum where available, else the other stratum; the share is reported), matched position | **matched to the target group:** different prompt for Rel_S; same prompt where available for Rel_W |
| **X** | another listener, same speaker, another session, matched position | as for O |
| **N** | another listener, another speaker, matched position | as for O |

- **Symmetry:** S, O, X and N are matched identically on relative position (±10 %).
- **Rel_W and the topic term.** Where same-prompt O is unavailable for Rel_W, Q1w's surplus also contains the listener × topic variance. This is said in the readout.
- **Averaging.** C_g = mean product of standardised residuals over the group's pair-pairs, each **focal listener** (the listener of the first unit) averaged first.

**Components.**
- **Dyad-specific mean response change** Rel_g(1) = C_g − C_O − C_X + C_N, for g ∈ {S, W}. It is named so, not "offset", because the target removes levels (§4).
- **Contingent relationship component** CRel_g(K) = Rel_g(K) − Rel_g(1). Rel_g(K) restricts **every group** (S or W, and O, X and N) to pair-pairs that key K marks similar, at the **same global threshold**. So the population's nonlinear response and her own response function cancel.
- **Within-conversation surplus** Rel_W − Rel_S: topic, momentary state and local exchange. It is reported, and not counted as partner specificity.
- **SRM analogue of CRel** (sensitivity): dyad-specific random slopes on the 4-d projected T and F keys. The slope variance is a partner-specific response function in the model's own terms.

**Keys** (equal strength):
- **T key:** e64 of his words from his segment start to the window end, plus the four timing numbers. Words alone is a sensitivity.
- **F key:** his non-articulator AUs (JO, PUK, FUN, LS, LPR, LRO and CHR dropped), head and gaze, as the segment mean plus the mean of its last 2 s.
- **Projection:** each key gets its own rank-4 reduced-rank regression onto the **raw** target (not the residual), fitted on the **val people** only. That gives one space for every pair-pair, whatever folds its people are in, and uses no train outcome.
- **Similarity:** a pair-pair is "similar" by a key if its similarity exceeds **one global threshold**: the 80th percentile of that key's similarity among same-dyad pair-pairs **on val**. The threshold is applied to every group on train. The whitened full-key version is a sensitivity.
- **Source contrast:** cross the two similarity indicators into a 2 × 2 table (T only, F only, both, neither).
  - D = CRel_S(T only) − CRel_S(F only) decides Q3.
  - The rank correlation of the two similarities and the cell shares are reported.
  - **Q3 is undefined** if either off-diagonal cell holds < 10 % of S pair-pairs.

## 3. Units and speech timing

**Speech timing** follows Q41 and amendment WT (word-timing-fallback.md):
- If the operator keeps A13, WT is primary: speech intervals come from the transcripts' word times, with g_on = 0.635 s and g_off = 0.647 s (wt0-lists.md §6).
- If he allows VAD, "speech" means VAD or words, and WT is reported beside it.

Below, "speech" means whichever is primary.

**Face unit.** The end of any partner segment (each transcript segment line, including those after which he goes on) such that:
- the listener is not speaking at the segment end, and has not spoken within g_off before it;
- there is no listener speech and no listener word on [segment end, segment end + 4.0 s + g_on). Under VAD the margin is 0.5 s: [end, end + 4.5 s).
- **Window:** [0.3, 4.0) s after the segment end.
- **Baseline (primary):** the listener's listening-only frames in [his segment start − 20 s, his segment start). Frames within g_on before or g_off after any listener speech are excluded. At least 5 s of them, or the unit is dropped.
- **Baseline sensitivities:** the version-3 reading (the 20 s before the segment end), and a causal whole-interaction listening baseline (her listening-only median over the interaction so far).
- **Exclusion band:** a unit's **full span** is [baseline start, window end] = [his segment start − 20 s, segment end + 4.0 s + g_on). No two compared units' full spans overlap; W additionally needs ≥ 30 s between window starts.

**Latency unit,** a separate set: every end of a partner turn.
- **Target:** the listener's signed gap to her first **transcribed word** under WT (to her first speech under VAD), negative for overlap.
- **Censoring:** no reply within 5 s takes the top rank, tied.
- **Transform:** rank-transformed per listener. This removes the actor component by construction, so G1 does not apply to L.
- **Residualisation:** onto P0\*'s inputs without his concurrent face (the face of the window).

**Selection** (the unit selects on her own behaviour). Two selection outcomes are reported per listener-interaction:
- the **unit yield** (the silent-through rate per partner segment);
- her **vocalisation rate** during his turns, from speech intervals. Under WT it misses deleted backchannels and laughs, and is labelled "transcribed vocalisation rate".

The same SRM is fitted to each, giving a Rel_S of the selection itself. Selection sensitivities, with the result read as **"selection-sensitive"** if Rel_S moves by more than its SE under either:
- Q1a with the listener-interaction's yield added to P0\*;
- Q1a on a relaxed unit, window [0.3, 2.3) with the same margins (silence to 2.3 s + g_on).

Yields are reported by stratum.

## 4. Target

**Order of operations.** AU groups: each channel's frames are rank-normal transformed per listener-interaction (ties take average ranks), then the window mean minus the baseline mean is taken and averaged over the group's members. Head and gaze: the summary below is computed from the session-scaled signal, then the per-unit summaries are rank-normal transformed **per stratum** over all units (corrected in 4.2: a per-listener-interaction transform of per-unit summaries forces each interaction's mean to 0 and erases dyad, actor and day components for these three groups, which would bias every Rel and G1 toward 0). **Baseline power on non-contiguous frames:** log 1–4 Hz power is computed on each contiguous listening-only piece of ≥ 1.0 s and averaged weighted by length; pieces under 1.0 s are dropped.

**What this measures, and its costs:**
- every listener-interaction gets the same marginal distribution, and the baseline removes persistent levels. So Rel measures the **dyad-specific mean response change** relative to her spread in that interaction, not levels;
- scaling each interaction separately compresses an interaction in which she reacts strongly. That is the price of removing session gain.

**Six fixed channel groups:**

| Group | Members, and the summary used |
|---|---|
| smile | LP, CR, DIM: window mean of the standardised members |
| brow | BI, BO, BL: window mean |
| lids | UL, LT: window mean |
| head pitch | **log 1–4 Hz power** in the window minus that in the baseline (nods; D117) |
| head yaw | **log 1–4 Hz power**, window minus baseline (shakes; D117) |
| gaze | the **norm of the deviation** of the two gaze columns from their baseline mean (sign-free, because D117 leaves the axes open) |

**Sensitivities** (readout R):
- the head window means ("posture");
- per-listener normalisation instead of per listener-interaction. It keeps amplitude and also session gain, so it is read with SC;
- two half-windows, [0.3, 2.15) and [2.15, 4.0);
- the unresidualised target;
- the smile group alone, **including CRel_F on it**.

**Laugh exclusion** (windows within ±2 s of either person's laugh onset dropped) is **required** under WT (word-timing-fallback.md §3): undetected laughs that differ by partner would inflate the dyad component and favour the F key. Required means: Q1a's and Q1b's passes also hold laugh-excluded, and a Q3 direction counts only if the same sign bound holds laugh-excluded. Under VAD it is a sensitivity.

**JawDrop threshold coverage.** Every result states that 62.5 % of person-interactions had no usable JawDrop threshold (wt0-lists.md §6), so the guards come from the other 37.5 %.

## 5. Statistics, the deciding sample and power

**Primary decision: sealed, on the splits_v3 train people, with a dyadic cross-fit for the residuals.**
- **What the cross-fit is for:** only the out-of-fold residualisation (P0\*, and any fitted part of the laugh instrument). The key projections and similarity thresholds come from val (§2), so they need no folds.
- **Dyadic rule:** train people are split into 5 folds at random (seed 0). A unit's P0\* is fitted on units in which **neither** person is in the folds of the unit's listener or speaker, so at least 3 of 5 folds. Every unit is kept.
- **The SRM and the pair-pair estimator run once,** on the pooled out-of-fold residuals.
- Every threshold, window, group, rank, K and minimal effect is fixed beforehand.
- It is sealed in eval/registry.py under `M.partner_spec.<id>.v1` before any readout of this kind is computed on any side. D129 and D134 computed population coupling and the words → face fit, not these readouts.
- **The test side is read once, as a replication,** only after the train readouts are written and committed. A runner refusal enforces this, as D135 does. This departs from "test decides": it is stated here, and the operator may overrule it. No test person's data enters any other step.

**Deciding sample: the 2-core of the naturalistic partner graph** (both strata together). Every listener and every speaker keeps at least 2 distinct naturalistic partners, of either stratum, applied iteratively. Decision quantities stay stratum-specific: the stratum is the session's label. The actor × familiarity variance absorbs "friend in general"; in the pair-pair estimator, O is within-stratum where available (§2).
- The 3-core is a sensitivity in R.
- **Why ≥ 2 suffices:**
  - the moment estimator is unbiased with ≥ 2 partners when the same listener set enters S, O, X and N;
  - REML is consistent in unbalanced designs;
  - Nestler's warning concerns person-effect estimates, not variance components.
- **The familiar reading.** Rel_S(familiar) means "this partner beyond friends in general" only to the extent that people with ≥ 2 familiar partners, and people with both strata, support it. Their counts are reported.
- **Fallback (sealed).** If fewer than 30 train people have both strata, the actor × familiarity term is dropped, and Rel_S(familiar) is labelled "includes responding to a friend in general".

**Strata, never pooled for a decision:**
- **naturalistic stranger** decides formation within a session;
- **naturalistic familiar** decides established specificity;
- **improvised** (scenario-driven actors) is a replication only, and also gives SC (§6).

**Bootstrap.**
- 95 % percentile, seed 0.
- Co-primary schemes:
  - the **pigeonhole bootstrap**, which resamples listeners and speakers independently (Owen 2007; general knowledge, not read);
  - the **session bootstrap**.
- Connected components are used only if a stratum has ≥ 30 of them.
- A bound counts only if it holds under both schemes.
- **Resamples:**
  - pair-pair Rel(1): 2,000 resamples from **binned sufficient statistics** (residual sums per listener × speaker × interaction × position decile × prompt status), so each resample is a reweighting. In this binned form "matched position" means **the same position decile**, identically for every group;
  - pair-pair CRel (and G2b): **enumerated** S pair-pairs (±10 % position), and a **fixed random sample** of O, X and N pair-pairs (seed 0; size sealed from the timing run), each stored with its people's ids and its two similarity indicators, so each resample is a reweighting by person multiplicities;
  - SRM: B resamples, B set from the stage-A timing run (for example 500).
- **SRM boundary.** The REML lower bound comes from the crossed-bootstrap percentile. It cannot exceed 0 when the truth is 0, so it is conservative. The null's upper bound is the same interval's upper limit.

**Disagreement rule** (sealed). If the pair-pair 95 % interval for Rel_S(1) excludes the SRM point estimate in a stratum, Q1a there is reported as **"estimators disagree"**, not as a pass or a null.

**Minimal effect m = 0.005** (ICC, the mean over the 6 groups). It is about three times what the population words model explains of a listener's face change on a comparable target (D134: R² 0.0017 for V, A and T read 0.5–5 s after an utterance through Π̃₀), extrapolated. That is about the smallest partner effect that would change a design. Sealed with this reason.

**Estimator map:**

| Readout | Decided by | Cross-check, sensitivity |
|---|---|---|
| G1 | SRM σ²_actor, and pair-pair C_O − C_N, per stratum | both must pass |
| G2a, G2b | the full decision procedure on planted data | – |
| G3 | pair-pair under relabelled partners | – |
| Q1a | SRM σ²_dyad share | pair-pair Rel_S(1); disagreement rule |
| Q1b, Q3, Q3s | pair-pair CRel_S | SRM random-slope variance |
| Q1w | pair-pair Rel_W − Rel_S | – (the SRM has no lag term; none) |
| Q2 (report) | pair-pair, full Rel_W | – |
| SC | SRM σ²_dyad and σ²_dyad×session, improvised repeat pairs | – |
| FS | SRM, Rel_S(familiar) − Rel_S(stranger) | – |
| L | SRM on latency units | its own calibration gate G2L |
| RC | SRM covariances (dyadic, generalized) | correlations only where both variances' lower bounds > 0.005 |
| AG | two-indicator (odd/even windows) SRM on interaction aggregates of **listening-frame levels**, normalised per listener across her interactions in the stratum | – |

**Expected power** (estimates from critique 2, Finding 8, splits_v2 counts, for the 2-core over the naturalistic graph with partners from either stratum, which matches this version's definition; to be replaced by stage A's counts on splits_v3):

| Groups G | SE Rel_S(1), SRM | SE Rel_S(1), pair-pair | SE CRel(T) or CRel(F) | Power of a planted 0.005, T alone |
|---|---|---|---|---|
| ~300 (familiar 2-core, est.) | 0.0017 | 0.0038 | 0.0076 | ~0.10 |
| ~80 (stranger 2-core, est.) | 0.0032 | 0.0074 | 0.015 | ~0.05 |
| ~30 (any 3-core) | 0.0053 | 0.012 | 0.024 | ~0.04 |

**Which nulls are reachable** (to be confirmed by G2's MDE80 grid):
- **Q1a null:** reachable by the SRM in the familiar 2-core; marginal in the stranger 2-core; never in any 3-core.
- **Q1b null:** unreachable everywhere.
- **Q3:** reached only if CRel exceeds about 0.015–0.03.

So Q1b and Q3 are expected to be **inconclusive by design**, stated in advance.

**Undecidable floor.** The rule is sealed at stage B: if a stratum's MDE80 for Q1a (G2a) exceeds 0.01, that stratum is **undecidable in these data**. The MDE80 is computed and the declaration written at stage C, before any Q readout.

**Option, with its cost.** Adding the train ↔ val straddling interactions (no test person, ever) would raise the retained partners. That needs a further transfer and the operator's go-ahead. It is not requested unless the 2-core counts fall below the floor.

## 6. Sealed predictions

Gates are scored first. The runner writes the gate results, then **refuses** to compute any Q readout until they are written. Any change to a threshold, window, rank, K or group is a new id.

**Primary:** the naturalistic train sample, per stratum, on the 2-core and on thinned units, with out-of-fold residuals. Under WT, Q1a, Q1b and Q3 also require the laugh-excluded condition (§4), and nulls are labelled "null under WT".

| Id | Readout | Pass | Null / fail | Otherwise |
|---|---|---|---|---|
| **G1** (gate, per stratum) | actor component on change: SRM σ²_actor and pair-pair C_O − C_N | both lower bounds > 0 | instrument broken in that stratum; nothing below is scored there | – |
| **G2a** (gate, per stratum) | planted σ²_dyad on a grid (0, 0.0025, 0.005, 0.01, 0.02), through the full Q1a procedure (SRM and pair-pair, both bootstraps) | at 0.01: bias within ±20 %; at 0 and 0.01: 95 % coverage in ≥ 90 % of replicates. MDE80 written | Q1a is not scored in that stratum | – |
| **G2b** (gate, per stratum, T and F separately) | planted contingent component (below) on the same grid, through the Q1b procedure | as G2a. MDE80 written | Q1b and Q3 are not scored in that stratum | – |
| **G2L** (gate, per stratum) | planted σ²_dyad on null latency data, same grid and procedure as G2a | as G2a. MDE80 written | L's null is not reported | – |
| **G3** (gate) | **placebo Rel_S**: within each naturalistic stratum, partner labels are permuted among speakers across sessions (each session's speaker replaced by a random other speaker of the same stratum, seed 0), and the whole pair-pair Rel_S(1) = C_S − C_O − C_X + C_N is recomputed with S, O, X and N all defined on the fake labels. Real dyad structure is then attached to fake partners, and the expectation is 0 | interval contains 0, and \|point\| < 1 SE of the same estimator | bootstrap or matching miscalibrated; fix under a new id (free of Q outcomes, by the refusal) | – |
| **Q1a** | Rel_S(1): SRM σ²_dyad share, per stratum | lower bound > 0, and the disagreement rule not triggered | upper bound < 0.005, **only where MDE80 ≤ 0.005** | inconclusive; "inconclusive by design" where MDE80 > 0.005; "estimators disagree" |
| **Q1b** | CRel_S(T ∨ F), per stratum | lower bound > 0 | upper bound < 0.005, only where MDE80 ≤ 0.005 | as Q1a |
| **Q3** (if Q1b passes) | D = CRel_S(T only) − CRel_S(F only) | lower bound > 0: T carries more | upper bound < 0: F carries more | inconclusive; **undefined** if either off-diagonal cell < 10 % |
| **Q3s** (report) | CRel(T) / CRel(T ∨ F), Fieller interval | only if CRel_S(T ∨ F)'s lower bound > 0.005 | – | – |
| **Q1w** (report) | Rel_W − Rel_S at \|Δt\| ≥ 30 s | – | – | not partner specificity |
| **Q2** (report) | **growth of within-conversation dyadic covariance:** full Rel_W in the second half minus the first, at lags 30–90 s, interactions ≥ 180 s long, each of O, X and N's late-minus-early differences subtracted. Expected SE sealed (about 0.013 familiar, 0.026 stranger, est.) | – | – | no decision |
| **SC** (report) | σ²_dyad / (σ²_dyad + σ²_dyad×session) on improvised repeat pairs, crossed-bootstrap interval | interpreted only if the denominator's lower bound > 0.005 | – | – |
| **FS** (report) | Rel_S(familiar) − Rel_S(stranger), with interval | – | – | read with the actor × familiarity and selection caveats |
| **L** | Rel_S(1) on latency units, per stratum | lower bound > 0 | upper bound < 0.005, only where G2L's MDE80 ≤ 0.005; labelled "null under WT" under WT | inconclusive; "inconclusive by design" |
| **SEL** (report) | Rel_S of unit yield and of vocalisation rate; the two selection sensitivities | – | – | "selection-sensitive" if Rel_S moves by > 1 SE |
| **RC** (report) | dyadic and generalized reciprocity covariances | – | – | correlations only where both variances' lower bounds > 0.005 |
| **AG** (report) | aggregate decomposition (estimator map) | – | – | comparable with Hubbard 2023 and Wood 2022 |
| **R** (report) | Q1–Q3 under every sensitivity of §3 and §4; the 3-core; all units with lag correlation; words-only T; whitened full keys; the per-listener normalisation; the head means | – | – | – |
| **T** (test, once) | Q1a, L on the 50 splits_v3 test people, familiar 2-core | – | – | expected near empty; stated |

**Planting model (G2a, G2b, G2L).** The base data must have **known zero** dyad structure, or coverage at 0 has no reference, and estimating it would be the Q readout itself. So:
- **Base (primary): a parametric null.** The SRM is fitted with σ²_dyad (and dyad-specific slopes) constrained to 0. Its other components (actor, partner, their covariance, dyad × interaction, residual, the lag correlation) are used to simulate Gaussian residuals on the real design: the real units, people, interactions, positions and keys. No unconstrained fit runs before the gates. The constrained estimates are written with the gate results.
- **Base (sensitivity): sign-flipped real residuals.** Each directed dyad-interaction block's residuals are multiplied by an independent random sign. This keeps the within-interaction structure and the marginal shape, and destroys the dyad covariance across interactions (and the actor's).

Planted into the base:
- **Offset:** add r_ij·1 to every unit of directed dyad ij, with r_ij ~ N(0, σ²), (r_ij, r_ji) independent.
- **Contingent:** add b_ij·z_K(u), with z_K the in-fold projected key (T or F) and b_ij ~ N(0, τ²). τ² is chosen analytically on the train key distribution, so that the expected CRel_S(K) at the sealed threshold equals the planted value.
- **Replicates and compute.** Grid 5 points × 200 replicates, each replicate with B_g = 200 SRM bootstrap resamples, 6 groups and 3 strata, is millions of REML fits. The seal fixes the budget from the stage-A timing run. If the full design exceeds 8 h, it shrinks in this sealed order:
  1. 100 replicates;
  2. the grid {0, 0.005, 0.01};
  3. B_g = 100;
  4. G2 on the decision quantity only, the mean over groups, fitted jointly.

  The design actually run is stated.

**The cloud session's predicted values** (separate from the thresholds; intervals to be re-sealed after stage A):
- Q1a: 0.001–0.01 in the familiar 2-core, lower in strangers. A **null among strangers** is the single most likely decisive outcome, if the stranger stratum is decidable at all.
- CRel_S: ≈ 0. Pillinger 2023 finds partner-driven moment-to-moment tracking ≈ 0. Her cross-lags are only partly analogous to key similarity.
- Q3: inconclusive or undefined.
- L: positive. This is support by analogy only: Kluger & Malloy 2019 is about question asking, with a dyad × occasion term.
- G1: passes. Actor variance in response change is likely, though the published actor shares are of levels.
- C_X ≈ 0 on the smile group. Partner effects on positive expression are near zero (Wood 2022, Hubbard 2023), and that is not an instrument fault.
- SEL: the yield shows dyad variance. Engaged pairs backchannel more.

## 7. Outcomes and what each decides (every row per stratum)

| Outcome | Meaning | Design consequence |
|---|---|---|
| G1 fails in a stratum | Instrument broken there | Nothing concluded in that stratum; fix under a new id |
| G2a or G2b calibration fails | The estimator is biased or its intervals miscovered | G2a blocks Q1a; G2b blocks Q1b and Q3, in that stratum |
| G3 fails | Bootstrap or matching miscalibrated | Fix under a new id; nothing concluded |
| Stratum undecidable (MDE80 > 0.01) | These data cannot answer for that stratum | Recorded before the readout; no conclusion |
| Q1a null, strangers (MDE80 ≤ 0.005; "null under WT" if WT) | Below ICC 0.005 of dyad-specific silent-listening response change within a ~30-min session among strangers | Open problem 2 gets no human target for within-session formation from these data; the lab literature and living tests decide |
| Q1a null, familiar | No established dyad-specific response at this grain, even including day state | Per-partner face response is not a design target |
| Q1a passes, labelled "dyad-session" (SC unavailable or < 0.5) | A dyad-session effect: partner, her day state, or both | An upper bound on partner specificity; no per-partner design claim |
| Q1a passes, SC lower bound ≥ 0.5 | Partner specificity that persists across sessions (actor caveat) | A per-partner mean response change is a human target; learnable from anything identifying him |
| Estimators disagree | SRM and pair-pair differ beyond their intervals | No claim; both reported |
| Selection-sensitive | The result depends on which moments are silent | Read as selection, not response |
| Q1b inconclusive by design (expected) | Contingent specificity is below what these data resolve | No source claim; Q3 not reached |
| Q1b passes, Q3: T more | Partner-specific contingency is mostly available from his words and turn times (an upper bound) | The words-and-times learning sector is not shown to lose what these sensors carry |
| Q1b passes, Q3: F more | Partner-specific contingency is mostly in his face as e64-level sensors see it | Reported to the operator plainly as a cost of Principle 6 and K4 |
| Q3 inconclusive or undefined | Keys inseparable, or effect too small | Overlap numbers reported |
| L passes | Her reply timing carries dyad-specific structure | **T-typed and available to the learning sector**: a measured basis for per-partner timing in B_T |
| L null | No dyad-specific timing at this grain | Per-partner timing is not a design target |
| FS lower bound > 0 | Specificity is mostly a property of established relationships (with the actor × familiarity and selection caveats) | Weight design toward slow accumulation over sessions |
| Improvised contradicts naturalistic | Scenarios drive it | Naturalistic stands |
| Test replication empty or contradicting (expected empty) | – | Recorded; train stands unless the operator overrules |
| Under WT, a pass fails laugh-excluded | Possibly carried by undetected laughter | Not a pass |

## 8. What to build, in what order (the runner refuses each stage before the previous one is written)

- **(A) Counts and timing, outcome-blind, on splits_v3 train.**
  - Speech timing per §3: WT now. VAD only if Q41 allows it, and then with its crosstalk count. If VAD crosstalk exceeds about 10 %, WT is used instead, decided before sealing.
  - Face units and latency units per listener-interaction: the distribution, the share of interactions with ≥ 2 units, unit spacing, and the yield after ≥ 24-s thinning.
  - Matched-S yield at ±10 % position.
  - Interactions per session. Prompt recurrence within sessions, and across sessions with different partners.
  - Per naturalistic stratum: partner-graph 2-core and 3-core sizes (people, dyads, units); familiar partners per familiar person; the people with ≥ 2 familiar partners; the people with both strata; connected components on train.
  - Improvised repeat pairs on train.
  - The same counts on the test side (counts only).
  - Baseline coverage (≥ 5 s); yields by stratum; the share of units with a face-laugh onset within ±2 s.
  - Transcript bleed (WT).
  - A timing run of both estimators, and of one G2 replicate, on synthetic data of the real size. Name the SRM implementation, and set B, B_g, the O/X/N pair-pair sample size and the G2 design.
  - The counts of people with both strata (for the actor × familiarity fallback) and of the val units for the key projections.
- **(B) Seal,** from the counts: the predictions of §6, the predicted intervals, B, the G2 design, the e64 version, the undecidable-floor rule, and the val-fitted key projections and threshold.
- **(C) Gates** G1, G2a, G2b, G2L and G3 on train. MDE80s and the undecidable declarations are written.
- **(D) Q readouts and reports on train**, committed.
- **(E) Test, once.**

## 9. Rules

- **Labels.**
  - The A13 loader and denylist are in force, and `emotion_*` is never opened.
  - No sentiment or emotion model. MiniLM (A17) and e64 (D126) are the only text models; lexicons are the fixed lists of wt0-lists.md.
  - relationships.csv: the `relationship` field only, never `relationship_detail`.
  - participants.csv (BFI-2) is never read.
- **VAD.** Not opened unless the operator allows it (Q41). A13 is not amended by this spec (L28). Amendment WT is the variant that runs without it.
- **Data stays on the Mac.**
  - Per-unit files (residuals, keys, units, speech intervals) live under ~/affect-models or the ignored research/data/, never in git.
  - The runner prints and writes only aggregates and registry entries.
  - No transcript text, utterance, embedding row or per-unit row appears in any output, and no text goes to the Claude route.
- **Fold discipline** (lesson 6). P0\* and any fitted part of the laugh instrument are fitted out of fold by the dyadic rule (§5). The key projections and thresholds are fitted on val. No frozen M3 fit (Λ, the population reader, L_d) is used as an input.
- **Q15.**
  - This measures a human regularity, not a criterion for ranking cores.
  - No fitted kernel, projection or P0\* is loaded by the engine.
  - Its result must never become a "human-like specificity" score for the agent's face.
- **Literature first.** Done as far as this network allows (§10). Kenny's primaries remain unread.
- **Split discipline.**
  - splits_v3 throughout.
  - Every choice is made on train or val, or fixed a priori. Test is read once, after the train readouts are committed.
  - The 50 test people are the ones the M3 tests read (D139–D143). No choice here depends on those results.
- **Budget.** Memory within machine.md's 6 GB. Run time is restated after stage A's timing run.

## 10. Literature (from the SRM reading, 2026-11-29; notes in research/mechanism/index.md)

**Sources.**
- **Read:** Nestler et al. 2020 and Pillinger et al. 2023 (the SRM); Wood et al. 2022, Hubbard et al. 2023, Kluger & Malloy 2019 and Berrios et al. 2015 (behavioural SRM studies).
- **Unreachable, so not cited as read:** Kenny 1994; Kenny & La Voie 1984; Back & Kenny 2010; Kenny, Kashy & Cook 2006; Kenny & Malloy 1988.

**What the literature leaves open.** No study read estimates any of these:
- a nonverbal relationship component stable across occasions;
- one at the grain of single response windows;
- its formation among strangers within a session.

Published "relationship" shares (30–62 %) are dyad × occasion on interaction-level aggregates of levels. They are not comparable with this spec's per-window change ICC, except through readout AG.

## 11. Map of critique 2's fixes (§8 there) to this version

| Fix | Applied in |
|---|---|
| 1 estimator table; SRM random-slope analogue; disagreement rule and row | §5 estimator map; §2; §5; §7 |
| 2 SRM stated (directed effects, reciprocity covariances, dyad × session, dyad × interaction, dependence, scale, boundary) | §2; §5 bootstrap |
| 3 prompt status matched to the target group; X stated; recurrence counted | §2 table; §8 (A) |
| 4 key-matched subtraction; RRR on the raw target, in fold; spans; focal-listener averaging; global threshold | §2 |
| 5 G3 as C_{S\*} − C_O with relabelling; tolerance 1 SE; runner refusal | §6 |
| 6 renamed; AG on levels; per-listener normalisation sensitivity; ties; head as 1–4 Hz power; gaze norm; baseline before segment start | §2, §4, §5 map, §3 |
| 7 2-core decides, 3-core sensitivity; one naturalistic SRM with actor × familiarity; familiar reading; counts; undecidable floor; test restated | §5, §2, §8, §6 T |
| 8 power table replaced; reachable nulls stated | §5 |
| 9 build section; binned statistics; named SRM and timing run; pigeonhole bootstrap; budget | §8, §5, §9 |
| 10 face unit's silence interval; yield, spacing, matched-S, crosstalk counts | §3, §8 |
| 11 selection SRMs; yield covariate and relaxed unit; conditional reading | §3, §1, §6 SEL, §7 |
| 12 SC with interval and denominator rule; "dyad-session" default; null asymmetry | §6, §7, §1 |
| 13 G2a and G2b per stratum; generative planting; calibration gate; MDE80 grid; gate rows | §6, §7 |
| 14 Q2 demoted, renamed, full Rel_W, 30–90 s band, ≥ 180 s | §6 |
| 15 FS; rows for L, disagreement, per-stratum gates, replication, dyad-session, selection, undecidable; RC and AG as covariances; L's residualisation and censoring | §6, §7, §3 |
| 16 minimal-effect reason; Pillinger and Kluger caveats; G1 on change; small sensitivities; Q3 relative to e64; status lines | §5, §6, §3, §4, §1 |
| 17 `relationship` only; VAD now via Q41/WT (A13 not amended, L28); prosody a transfer choice; per-unit files and no Claude route; test after train committed | §9, §1, §5 |

## 11b. Map of the version-4 spot-check fixes (spot-check-partner-specificity-source.md) to version 4.1

| Fix | Applied in |
|---|---|
| A. G2 planted on a base with known zero dyad structure (parametric null; sign-flip sensitivity); no unconstrained fit before the gates | §6 planting model |
| B. Dyadic cross-fit rule (neither person in the unit's people's folds); key projections and threshold on val, so one space; SRM and pair-pair run once on pooled out-of-fold residuals; the nested inner P0\* fold dropped | §2, §5, §9 |
| C. One 2-core: over the naturalistic graph, either stratum; O within-stratum where available; power numbers match; actor × familiarity fallback sealed | §5, §2 |
| D. Binned statistics only for Rel(1), with "same decile" matching; CRel by enumeration and a sealed fixed sample; G2 compute budget and its sealed shrink order | §5, §6 |
| E. Exclusion band and thinning on full spans | §3, §2 |
| F. "Null under WT" label (L included); the Q3 laugh rule; the 62.5 % JawDrop statement; her own laugh onsets in P0\* only before the window | §1, §4, §6, §2 |
| G. e64 version fixed at the seal; undecidable rule sealed at B, declared at C | §2, §5, §8 |
| Minor: G3 redefined as a full placebo under permuted partner labels; Q1w's SRM cross-check removed; L gets G2L; head power on non-contiguous baselines; order of transforms | §6, §5, §4 |
