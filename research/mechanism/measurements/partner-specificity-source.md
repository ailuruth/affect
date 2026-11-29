# Measurement spec: is a listener's response specific to the partner, and do his words and turn times or his face carry it? (version 3)

Status: **version 3, prepared, not handed off** (2026-11-29). Version 3 folds in the addendum after the SRM reading (end of file): an SRM random-effects estimator as primary, symmetric matching, a minimum of 3 partners, reciprocity readouts, a crossed bootstrap and revised predictions.
- Version 1 was critiqued in [critique-partner-specificity-source.md](critique-partner-specificity-source.md): not ready; 17 findings. Version 2 applies the critique's whole checklist (§7 there) and adopts its estimand, statistics, sealed predictions and outcome table.
- Because the fixes change the unit, the control, the statistic and the deciding sample, version 2 goes to a **second critique** before any hand-off.
- Held until the operator answers report 4 (C1/C2).

## 1. Why it matters

constraints.md K4 forces the agent's learning sector to be taught only by his words, his turn times, the agent's own acts and time, never by his face. Open problem 2 asks how the agent can then become specific to *him*. This measures, in people as an agent's sensors would see them:
- (a) how much of a listener's response is specific to the partner, beyond what the listener shows to anyone and what the partner draws from anyone;
- (b) whether that specificity is a per-partner **offset** or a partner-specific **response function** (contingent on what he does);
- (c) for the contingent part, whether T-typed inputs (his words and turn times) or F-typed inputs (his face, head and gaze) carry more of it.

**How to read the outcome.**
- *T carries more:* an **upper** bound on T's share, because voice prosody is F-typed and unmeasured in these data.
- *F carries more:* conclusive.
- *Either way:* what is measured is what is available to a learner with sensors like the agent's (a 17-AU tracker at 10 Hz), not what people perceive.

**Data structure** (corrected from version 1; notes/mac-m3-measured-dyad-facts.md).
- A Seamless V00 session is one pair doing a median of 9 interactions on different prompts, about 30 minutes together.
- Naturalistic participants meet up to 10 partners across sessions.
- Sessions are labelled familiar or stranger (relationships.csv, session metadata, not an emotion label).

## 2. Estimand: the relationship component (Social Relations Model)

**Residuals.** Every response unit's target is residualised on **P0\***, fitted on train people with 5-fold person-disjoint cross-fitting (always out of fold). P0\* contains:
- his words (e64) and his turn timing (utterance duration, words per second, the preceding gap, overlap);
- his face during the utterance (non-articulator channels, head, gaze);
- laugh-onset indicators for both people (the D127 instrument);
- relative position in the interaction;
- nonlinear echo terms (binned his-smile × window-lag on the D129 smile group).

**Primary estimator (SRM standard).** Per channel group, a cross-classified random-effects model of the standardised residuals with random actor (listener), partner (speaker), dyad, dyad × interaction and residual terms, fitted by REML (Bayes as a sensitivity). Rel_S(1) is the dyad variance as a share of the total. The pair-pair moment estimator below and gate G2 are cross-checks.

**Pair-pairs.** Two response units of the same listener, in five groups:

| Group | Pair-pair | Removes |
|---|---|---|
| **S** (primary) | same listener, same partner, a *different interaction* of the same session, matched on relative position ±10 % | topic (a different prompt), phase, momentary state (minutes apart) |
| **W** | same listener, same interaction, \|Δt\| ≥ 30 s, no overlap of windows or baselines | – (the within-conversation case) |
| **O** | same listener, another partner (another session, same stratum), matched position, same prompt status as N | gives the listener (actor) component |
| **X** | another listener, same speaker, another session, matched position | gives the speaker (partner) component |
| **N** | another listener, another speaker, same prompt status as O, matched position | gives the topic and phase component shared by everyone |

**Symmetry rule.** S, O, X and N are matched identically on relative position (±10 %); O and N have the same prompt status (both same-prompt where available, else both unmatched). Otherwise the subtraction carries σ_position² and topic biases. **Minimum partners:** in the deciding sample every listener and every speaker has at least 3 distinct partners; others are excluded and counted.

**Components** (C_g = mean product of standardised residuals over the group's pair-pairs, each listener averaged first):
- **Offset relationship component** Rel_g(1) = C_g − C_O − C_X + C_N, for g ∈ {S, W}.
- **Contingent relationship component** CRel_g(K) = Rel_g(K) − Rel_g(1), where Rel_g(K) uses only pair-pairs whose key K marks them similar: the extra covariance among similar pairs, beyond the dyad's offset.
- **Within-conversation surplus** Rel_W − Rel_S: topic, momentary state and local exchange. It is reported and not counted as partner specificity.

**Keys** (equal strength):
- **T key:** e64 of his words from the utterance start to the window end, plus the four timing numbers. Words alone is a sensitivity.
- **F key:** his non-articulator AUs (JO, PUK, FUN, LS, LPR, LRO and CHR dropped), head and gaze, as the utterance mean plus the mean of its last 2 s.
- **Projection:** each key is projected on train to its own rank-4 reduced-rank regression onto the target. A pair-pair is "similar" by a key if it is in the top 20 % of that key's similarity among same-dyad pair-pairs. The threshold is fixed on train and applied to every group. The whitened full-key version is a sensitivity.
- **Source contrast:** cross the two similarity indicators into a 2 × 2 table (T only, F only, both, neither). D = CRel_S(T only) − CRel_S(F only) decides Q3. The rank correlation of the two similarities and the cell shares are reported. **Q3 is undefined** if either off-diagonal cell holds < 10 % of S pair-pairs.

## 3. Units, targets and strata

**Face unit.** The end of any partner segment followed by at least 3.7 s of listener silence by VAD *and* words, with a 0.5-s margin before any listener onset. The partner may go on speaking; his words up to the window end are in the T key, and his concurrent face is in P0\*.
- **Window:** [0.3, 4.0) s after the segment end.
- **Baseline:** the listener's listening-only frames (no VAD speech, no words, ±0.5 s margin) in the 20 s before, with at least 5 s of them, or the unit is dropped.
- **Exclusion band:** no two compared units share a window or a baseline (|Δt| ≥ 24 s; W uses ≥ 30 s).

**Latency unit**, a separate set. Every end of a partner turn. Target = the listener's signed gap (negative for overlap), rank-transformed per listener. No reply within 5 s is recorded as censored, not dropped.

**Target, per face unit.** A rank-based normal-score transform per listener-interaction and channel, then the baseline is subtracted. The target is then reduced to **6 fixed channel groups**, each the mean of its standardised members over the window:
- smile: LP, CR, DIM;
- brow: BI, BO, BL;
- lids: UL, LT;
- head pitch;
- head yaw;
- gaze.

Sensitivities:
- two half-windows, [0.3, 2.15) and [2.15, 4.0);
- the unresidualised target;
- windows within ±2 s of either person's laugh onset excluded;
- the smile group alone.

**Strata, never pooled for a decision:**
- **naturalistic stranger** decides formation within a session;
- **naturalistic familiar** decides established partner specificity;
- **improvised** (scenario-driven actors) is a replication only.

**Session check.** On the improvised repeat actor pairs, Rel for the same dyad across sessions over Rel in the same session (readout SC).

## 4. Statistics and the deciding sample

- **Primary decision: a sealed 5-fold person-disjoint cross-fit on train people.** Every threshold (similarity rank, the 30-s lag, windows, groups, the minimal effect) is fixed beforehand. It is sealed in eval/registry.py before any readout of this kind is computed on any side. D129 and D134 computed population coupling and the words → face fit, not these readouts.
- **The test side is read once, as a replication.** Its expected inconclusiveness for strangers is stated in the sealed entry: about 5 stranger groups; SE of Rel_S(1) about 0.012.
- **This departs from "test decides".** It is stated here, and the operator may overrule it. The justification: this is a measurement of people, not a ranking of cores, so nothing is tuned on its readouts.
- **Bootstrap:** 95 % percentile, 2,000 resamples, seed 0. Two co-primary resampling schemes: the session (one dyad), and a person-level crossed bootstrap (or connected components of the partner graph). A bound counts only if it holds under both.
- **Units:** ICC-type covariance of standardised residuals, averaged over the 6 channel groups.
- **Minimal effect:** ICC 0.005. That is below the population words → face R² of 0.0017 × 3 groups and about the smallest partner offset that would change a design. Sealed with this reason.
- **Count on train first,** and seal from the counts:
  - face units and latency units per listener-conversation (expected about 4 face units);
  - interactions per session;
  - distinct partners per listener;
  - same-prompt recurrence per listener with different partners;
  - stranger and familiar sessions per side;
  - the dyad graph's connected components on test.

**Expected power** (estimates from the critique, Finding 12):

| Sample | SE of Rel_S(1) | SE of D |
|---|---|---|
| Train, familiar | ~0.001 | ~0.0045 |
| Train, stranger | ~0.002 | ~0.009 |
| Test, familiar | ~0.005 | ~0.02 |

## 5. Sealed predictions

Each is registered under `M.partner_spec.<id>.v1`. A change to a threshold, window, rank, K or group definition is a new id. Gates are scored first.

| Id | Readout | Pass | Null / fail | Otherwise |
|---|---|---|---|---|
| **G1** (gate) | actor component C_O(1) − C_N(1) | lower bound > 0 | instrument broken; nothing below is scored | – |
| **G2** (gate) | recovery of a planted ICC 0.005 contingent component (T and F separately), 200 replicates | lower bound > 0 in ≥ 80 %, bias within ±20 % | instrument insensitive; a Q1 null is not reported as a null | – |
| **G3** (gate) | Rel with another partner's session substituted as S | interval contains 0, \|point\| < 0.002 | bootstrap or matching miscalibrated; fix and re-seal | – |
| **Q1a** | Rel_S(1), offset, per stratum | lower bound > 0 | upper bound < 0.005: no partner offset | inconclusive |
| **Q1b** | CRel_S(T ∨ F), contingent, per stratum | lower bound > 0 | upper bound < 0.005 | inconclusive |
| **Q1w** (report) | Rel_W − Rel_S at \|Δt\| ≥ 30 s | – | – | not counted as partner specificity |
| **Q2** | growth G (below), naturalistic | lower bound > 0 | both bounds within ±0.005: no growth; upper bound < 0: declines | inconclusive |
| **Q3** (if Q1b passes) | D = CRel_S(T only) − CRel_S(F only) | lower bound > 0: T carries more | upper bound < 0: F carries more | inconclusive; **undefined** if either off-diagonal cell < 10 % |
| **Q3s** (report) | the share CRel(T) / CRel(T ∨ F), Fieller interval | only if CRel_S(T ∨ F)'s lower bound > 0.005 | – | – |
| **SC** (report) | repeat actor pairs: Rel across sessions / Rel within a session | ≥ 0.5: Rel_S read as "partner" | < 0.5: Rel_S read as "dyad × session" | – |
| **L** (report) | Rel_S(1) on the latency units | – | – | – |
| **RC** (report) | dyadic reciprocity (i's relationship effect toward j against j's toward i) and generalized reciprocity | – | – | – |
| **AG** (report) | interaction-aggregate SRM decomposition with odd/even-window indicators, comparable with Hubbard 2023 and Wood 2022 (published shares are of aggregates, not of single windows) | – | – | – |
| **R** (report) | Q1–Q3 with each sensitivity of §3, words-only T, whitened full keys, and the two test IDs with a twin in train (P0844, P1024A under splits_v2) dropped | – | – | – |

**Growth G** (Q2): within an interaction, the W-group component at matched lag for pair-pairs in the second half minus that in the first half, minus the same difference in the O group (which removes position effects common to all partners). Growth *across* interactions cannot be measured, because their order within a session is not released; this is stated.

**Author's predicted values**, separate from the thresholds (revised after the SRM reading):
- Rel_S(1): 10⁻³–10⁻² in familiar pairs, lower in strangers; Q1a null among strangers is the most likely outcome;
- CRel_S (contingent): ≈ 0 (partner-driven moment-to-moment tracking is ≈ 0 in Pillinger 2023);
- Q3: most likely inconclusive or undefined;
- L clearly positive (turn behaviour carries partner and relationship variance, Kluger & Malloy 2019);
- G1 passes easily; C_X ≈ 0 on the smile group is expected (partner effects on positive expression are near zero, Wood 2022, Hubbard 2023) and is not an instrument fault.

## 6. Outcomes and what each decides

| Outcome | Meaning | Design consequence |
|---|---|---|
| G1, G2 or G3 fails | Instrument broken or insensitive | Fix; new id; nothing concluded |
| Q1a and Q1b null (strangers), gates pass | Below ICC 0.005 of partner-specific response within a ~30-min session among strangers, in these recordings | Open problem 2 gets no human target for within-session formation from these data; the lab literature (pass 13) and living tests (S6) decide |
| Q1a passes, Q1b null | A partner-specific offset, not a partner-specific response function | A per-partner offset suffices at this scale. It is learnable from anything identifying him, so the source question does not arise |
| Q1w positive, Q1a and Q1b null | Within-conversation "specificity" is topic, momentary state or local exchange | Not a partner mechanism |
| Q1b passes, Q3: T more | Partner-specific contingency is mostly available from his words and turn times (an upper bound) | The words-and-times learning sector is not shown to lose what these sensors carry; a candidate for open problem 2 can be fitted on this structure |
| Q1b passes, Q3: F more | Partner-specific contingency is mostly in his face, as an agent's sensors see it (conclusive) | The words-only constraint removes something available; reported to the operator plainly as a cost of Principle 6 and K4 |
| Q3 inconclusive or undefined | Keys inseparable here, or effect too small | No source claim; the overlap numbers are reported |
| Familiar ≫ stranger | Specificity is mostly a property of established relationships | The agent's specificity is a long-run quantity; weight design toward slow accumulation over sessions |
| Q2 passes (strangers) | Specificity grows within a conversation | Within-minutes accumulation is human-like |
| Q2 no growth, Q1 passing | Specificity present early, or a session property | Fast first impressions, or the session confound; SC decides |
| SC < 0.5 | Rel_S is mostly session (day, setup, tracker) | Q1 is read as an upper bound on partner specificity |

## 7. Rules

- **Labels.**
  - The A13 loader and denylist are in force; `emotion_*` is never opened. No sentiment or emotion model runs on the text; MiniLM (A17) and e64 (D126) are the only text models.
  - relationships.csv (familiar or stranger) is session metadata already used by splits_v2, not an emotion label.
  - participants.csv (BFI-2) is never read.
- **VAD.** The face unit needs it (about 23 MB). spec.md row A13 says "VAD ... never opened", so the transfer needs A13's allowlist amended. This is named for the operator together with C1/C2.
- **Data stays on the Mac.** Only summary numbers and registry entries go to git. The Mac session is itself a Claude Code session, so the scripts print and write only aggregates: no transcript text, utterance, embedding row or per-unit row in their output.
- **Q15.** This measures a human regularity. It is not a criterion for ranking cores, and no fitted kernel or P0\* is loaded by the engine. Its result must not become a "human-like specificity" score for the agent's face.
- **Q15, literature first.** Done as far as this network allows (addendum below; notes in research/mechanism/index.md, "The Social Relations Model …"). No study read estimates a nonverbal relationship component stable across occasions, at single-window grain, or its formation among strangers, so the measurement is not redundant. Kenny 1994 and Kenny, Kashy & Cook 2006 remain unread (hosts outside the network).
- **Split discipline.**
  - Every choice is made on train or val, or fixed a priori; test is read once.
  - 41 test people is below D124's 50; the shortfall is stated.
  - The engine uses splits_v2 while the harness uses v3 (D76). The two test IDs with a twin in train are dropped in readout R.
- **Budget** (estimates; research/machine.md):
  - peak memory under 2 GB;
  - disk: VAD 23 MB, features under 0.5 GB;
  - run time about 1–2 h including the cross-fit of P0\*.

---

## Addendum after the SRM reading (2026-11-29; notes listed in research/mechanism/index.md, "The Social Relations Model …")

The literature-first step is done as far as this network allows. Kenny's own primaries (Kenny 1994; Kenny & La Voie 1984; Back & Kenny 2010; Kenny, Kashy & Cook 2006; Kenny & Malloy 1988) were unreachable and are not cited. The SRM is read in Nestler et al. 2020 and Pillinger et al. 2023. Behavioural SRM studies: Wood et al. 2022, Hubbard et al. 2023, Kluger & Malloy 2019, Berrios et al. 2015.

**What the literature leaves open, so the measurement is not redundant (Q15).**
- No study read estimates a nonverbal relationship component that is stable across occasions.
- None estimates one at the grain of single response windows.
- None measures its formation among strangers within a session.

Published "relationship" shares (30–62 %) are dyad × occasion on interaction-level aggregates, and are not comparable with this spec's per-window ICC.

**Changes to version 2, to be folded into version 3 before the second critique.**
1. **Estimator.** A cross-classified random-effects SRM per channel group is the primary estimate of Rel_S(1): random actor, partner, dyad, dyad × interaction and residual, fitted by REML or Bayes. The pair-pair moment estimator and gate G2 are cross-checks.
2. **Symmetric matching.** S, O, X and N are matched identically on relative position. O and N have the same prompt status (both same-prompt where available, else both unmatched). Otherwise the subtraction carries σ_position² and (1 − w)·σ_topic² biases.
3. **Minimum partners.** At least 3 distinct partners per listener and per speaker in the deciding sample. O is defined within the same stratum (stranger or familiar).
4. **Standard readouts added:**
   - dyadic reciprocity (i's relationship effect toward j against j's toward i);
   - generalized reciprocity;
   - an interaction-aggregate decomposition with odd/even-window indicators, comparable with Hubbard and Wood.
5. **Bootstrap.** A person-level crossed (or connected-component) bootstrap is co-primary with the session bootstrap.
6. **Expected gate behaviour, sealed:** G1 should pass easily; C_X ≈ 0 on the smile group is expected (partner effects on positive expression are near zero) and is not an instrument fault.
7. **Predicted values revised.**
   - Rel_S(1): 10⁻³–10⁻² (familiar), lower for strangers.
   - Q1b (contingent): ≈ 0, since partner-driven moment-to-moment tracking is ≈ 0 in Pillinger.
   - L clearly positive.
   - Q1 null among strangers is the most likely outcome, and an informative one.
