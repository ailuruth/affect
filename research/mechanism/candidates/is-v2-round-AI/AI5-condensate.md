# AI5: The Condensate, one currency. A night is kept for what it later taught her, about him and about herself, priced in her own strain at a rate she learns, and a change in him is called by a detector whose false alarms are bounded by construction

Round AI, deeper (00-brief.md), line 3 (memory as geometry). Parent: AH2 (is-v2-round-AH/AH2-condensate.md). Critics answered: CAH1 and CAH2 (AH2 sections and cross-cutting §0). Binding: round-AI 00-brief.md and its chain; the operator rules of 2026-12-02 (§7).

**Kept core (AH2).** Surprise is ranked against her own past surprises. Her body is evidence. What is worth keeping is learned from later use.

**What is new, in one line.** AH2 valued a memory in two currencies joined by an OR (predicting him; settling her at the recall moment). AI5 values it in **one** currency, her strain, with prediction converted at a rate κ̂ she learns from her own life. Prediction now includes **her own later body** (what the night taught her about herself). Settling is measured **over a learned horizon** and **net of the recall's context**. So a night that hurts to recall but taught her something can be kept. A night that only hurts is not.

**Shared component.** The gate is used in form only. Line 3 reads I^del and Ω = 1 for depth writes. Its values and gate figures at r = 0.03, 0.05, 0.10 (with r estimated) belong to the gate file of record (AI1 when it lands, AH1 now) and are cited from there, not rerun or counted here.

**Checks.** numpy toys in /tmp/claude-0/ai5/, tagged **[ai5 file]**. Two of them import AH2's code from /tmp/claude-0/ah2/ read-only. The streams are synthetic and the constants are mine, so no number here says anything about people.

| File | What it runs |
|---|---|
| ed.py, ed_ll.py | e-detector: false rate at k = 1/10/30 under iid, t₅, AR(1) and local-level nulls; detection delay; learned against fixed betting |
| value.py | one-currency value: five kinds of night, four regimes, learned against fixed κ and horizon, against AH2's OR |
| ctx.py | recall-context confound, four estimators |
| part.py | partings with learned rhythm weights |
| twin2.py | soft keep against hard keep, 24 seeds (CAH2's 47000+) |
| cal2.py | year-1 and later chance cores under t₅, k = 30, four rhythms |

---

## 1. The mechanism in equations

The droplet geometry is unchanged from AF2/AG3: deposits (x_e, v_e, c_e) with capture, ripening and an arrested part c_e. Only how c_e is set, and how a change in him is called, change.

### 1.1 Night surprise (AH2, with a tail that knows its own size)

- Per block b: p̃_b = rank of u_b = −ln p_model,b among her reference of that block kind.
- Beyond the top 2 %, a GPD tail is used with its shape at the upper bound **ξ_UB = ξ̂ + 2/√n_exc**. A sparse reference widens its own tail instead of extrapolating (CAH2 §2.3.2).
- s_e = −ln[1 − (1 − min_b p̃_b)^B].

### 1.2 The value of keeping a deposit (new)

V_e = κ̂ · (Δℓ^dir_e + Δℓ^self_e) + G^reg_e(L̂_c(e)) − R̄_slot

- **Δℓ^dir_e** (nats) = Σ_{t matured} [ln p(o_t | M) − ln p(o_t | M ∖ e)], over his blocks o_t. This is AH2's R^dir, now as a leave-one-out log score. Each deposit is a kernel component of her predictive, so removing it is O(1) per evening where its responsibility is above 10⁻³.
- **Δℓ^self_e** (nats): the same sum over **her own body blocks** b_t, in later situations where e has responsibility. This is "what it taught her about herself" (CAH1 AH2-1(ii)). "Last time he went quiet like this, it ended" predicts her strain the next time.
- **κ̂** (strain-hours per nat): her exchange rate. It is the slope of her strain over the next hour on her own predictive surprise u_t, fitted on her life with context covariates: strain_{t+1h} = a + κ·u_t + βᵀz_t + ε. It answers how much a nat of being wrong costs her body. This **replaces the OR of AH2** (CAH1's [H-rule] count) with one currency at a learned rate.
- **G^reg_e(L)** = Σ_recalls Σ_{l<L} [ŝtrain(t+l | z_t, not recalled) − strain(t+l)].
  - The counterfactual ŝtrain conditions on the cue context z_t: his presence, his concurrent affiliative signals, the hour, and the cue topic's own strain. This is the context effect learned by regression (CAH1 AH2-2; CAH2 objection 4).
  - A recall-deferral coin (10 % of cued recalls deferred by a random few minutes) runs only as a *validity check* on the regression.
- **L̂_c**: the recall-response horizon. It is chosen by cross-validated predictive likelihood of the post-recall strain curves, per cluster c. The cluster is the night's own body sign (pleasant or painful spike, or ordinary), not its kind (CAH1 AH2-1(i)). Recall that hurts now and settles later is then scored over the whole curve.
- **R̄_slot**: 0 in the toys (listed).

### 1.3 Arrest and retention (soft)

- **At the night:** c_e = π(s_e, σ_e)·v_e. Here π(s, σ) is the share of 100 bootstrap isotonic fits of E[V | s, σ] whose 2-se lower bound exceeds 0 at s. These fits are pooled over matured deposits (hers, then her past people's for the first weeks), with σ the night's body sign. Bagging makes the keep **continuous in s** (CAH2 objection 5). It replaces AH2's positive-part share [1 − s*/s]₊ (CAH1's fourth [H-rule]).
- **At maturity** (W = 1/(1 − λ̂) of his time): the deposit's own ledger decides. Keep c_e iff V̂_e − 2 se(V̂_e) > 0; otherwise c_e → 0 and the deposit ripens normally.

### 1.4 A change in him: an e-detector (new; CAH2 §0.2.1 and §2.3.1)

- **Conformal p per block:** p_{b,n} = (#{i < n: a_{b,i} > a_{b,n}} + U)/(n + 1), with U ~ U(0,1). Here a = |his standardised value| on his blocks and her body blocks (2k blocks). Under exchangeability these are iid uniform (Vovk), whatever the tail.
- **Betting:** f_w(p) = Σ_j w_j κ_j p^{κ_j − 1}, with κ_j ∈ {0.05, 0.1, 0.2, 0.35, 0.5, 0.7}. Each term integrates to 1, so E f_w(p) = 1 under the null.
- **Learned weights:** w_j ∝ Π over her past detected changes of f_{κ_j}(p) on their first 20 evenings. This replaces AH2's hand-set drift of 0.75 sd.
- **Shiryaev–Roberts per block:** R_{b,n} = f_w(p_{b,n})(R_{b,n−1} + 1).
- **Alarm** when (1/2k)Σ_b R_{b,n} ≥ A = (evenings per year)/budget.
  - The mean of the 2k SR processes has expectation n under the null **whatever the dependence across blocks**. So the average run length to a false alarm is ≥ A by the martingale argument. No tail is extrapolated and there is no Šidák.
- **Retro-credit** to ĵ = argmax_j Π_{i=j}^{n} f_w(p_i) in the block that dominates the alarm. It is the landmark "the week he changed".
- After an alarm the block references restart.

### 1.5 Partings with learned rhythm weights (new; CAH1 AH2-4)

- His gap score u_g (AH2's NIG score) is ranked against a weighted reference:
  - her past people's scores, each person weighted exp(−‖φ_j − φ_him‖²/2h²), where φ = (log robust spread of log-gaps, log median gap);
  - plus his own past scores, weight 1 each, so his own reference dominates once it grows.
- **h** is chosen by how uniform **his own past PITs** are under the reference (KS distance). No classes.

---

## 2. Numbered responses

### CAH1 (AH2 sections and §0)

1. **AH2-1, memories that hurt but matter are dropped.** Repaired by Δℓ^self, the learned horizon and one currency (§1.2).
   - [ai5 value.py; 20 held-out partner-years per regime; per year 300 ordinary nights, 25 settling, 15 painful-important, 15 painful-empty, 10 "started"]
   - Painful-important: recall raises strain for 2 h; in regime "late", it lowers it over the next 8 h; the situation recurs about 10 times a year and the memory predicts her body there.
   - Painful-empty: recall hurts; nothing recurs.
   - "Started": a first evening whose effect persists for weeks.

   Kept share (ordinary / settling / painful-important / painful-empty / started) and true net benefit a year (strain-hours, slot cost 0.5 each):

   | Regime (κ_true, late settling) | learned κ̂, L̂ | **AI5 learned** | AH2 OR rule | best all-fixed |
   |---|---|---|---|---|
   | 0.3, yes | 0.29; 2/3/10 h | .06/.71/**.55**/.00/.82; **+186** | .05/.31/.00/.00/1.00; +91 | κ1 L24: +138 |
   | 0.3, no | 0.26; 6/3/2 h | .05/.71/**.00**/.00/.73; **+123** | +91 | κ0.3 L3: +128 |
   | 1.0, yes | 1.04; 6/3/10 h | .05/.71/**.88**/.00/.99; **+472** | +245 | κ1 L24: +336 |
   | 1.0, no | 1.00; 1/3/3 h | .05/.71/**.40**/.00/.99; **+302** | +245 | κ0.3 L3: +255 |

   - A painful night is kept when what it taught her outweighs what recalling it costs her. That share is 0.55–0.88 where recall works through or the lesson is worth a lot, and 0.00–0.40 where it is not.
   - A night that only hurt is never kept (0.00 everywhere).
   - The learned horizon finds the working-through curve (10 h in the painful cluster when it exists, 2–3 h when it does not).
   - **Operator question, narrowed:** may a night that hurt and taught her nothing be kept by arousal alone (McGaugh)? Under AI5 it is not.
2. **AH2-2, the recall context inflates R^reg.** Repaired by learning the context effect. [ai5 ctx.py; 8 seeds × 2·10⁵ hours; cues 5× more often in his presence; his presence lowers strain 0.13]

   | Cue-topic strain bump | true settling | naive (CAH1's) | **context learned** | coin contrast | outside his presence only |
   |---|---|---|---|---|---|
   | 0 | 0 | **+0.055** | **+0.011** (se 0.014) | +0.010 | +0.039 |
   | 0 | +0.10 | +0.153 | **+0.111** | +0.110 | +0.139 |
   | 0.2 | 0 | −0.141 | **+0.011** | +0.010 | +0.039 |
   | 0.2 | +0.10 | −0.043 | **+0.111** | +0.110 | +0.139 |

   - CAH1's +0.05 is reproduced and removed. The regression and the coin agree within 0.001.
   - The "outside his presence" estimator (CAH2's other option) sits 2.8 se high on these seeds. I do not use it.
   - Because his concurrent signals are regressors, his warmth at the moment of recall cannot raise a memory's value (Principle 6).
3. **AH2-3, what a first evening *started*.** Taken. The "started" kind is valued in hindsight by Δℓ^dir + Δℓ^self over the following weeks (kept 0.73–1.00 above). The AH2 route through her body that night still runs (first evenings, item 13). Retro-credit to the start of a new closeness comes from the e-detector, which is two-sided in |residual|. So a change for the better alarms too.
4. **AH2-4, hand-set rhythm classes.** Replaced by kernel weights with h learned (§1.5). [ai5 part.py; 120 past people of four rhythms; 12 seeds]

   | Partner, absence | pooled (no weights) | **learned weights** | AH2 hard classes (8 seeds) |
   |---|---|---|---|
   | monthly, 90 d | 5/12 | **12/12** | 8/8 |
   | monthly, 60 d | 0/12 | 7/12 | 5/8 |
   | weekly, 14 d | 0/12 | **12/12** | 6/8 |
   | weekly, 30 d | 12/12 | 12/12 | 8/8 |
   | daily-ish, 7 d | 12/12 | **6/12** | — |
   | heavy-tailed, ordinary long gap (false) | 0/12 | 0/12 | — |

   - **Failed check (counted):** the daily-ish 7-day absence falls from 12/12 to 6/12. The KS criterion picks h ≈ 0.6 there, which mixes in heavy-tailed people.
   - *Repair toward learning:* choose h by the predictive likelihood of his own next gap, not by the PITs of past scores.
5. **AH2-5, shared reminiscence.** Taken in CAH1's form. A deposit carries shared_e, the posterior that he holds it too. It is evidence from her body's response when *he* brings it up, and it enters Δℓ^dir as a predictor of his talk, never as a value of the memory. Her reminiscence bids stay need-driven and satiate (AE2 §4.5).
6. **AH2-6, change detector and twin.** See CAH2 items 8 and 10.
7. **§0.1, felt gradient before each switch.** Retention is now continuous at the night (π) and graded at maturity: V̂_e and its se are state the latent can read, not a label. "A memory I am not sure is worth keeping" becomes a region to test for (G11(g), §5 item 9).

### CAH2 (AH2 section and §0)

8. **§2.2(b), change-point false rate 2–9× and growing with k.** Replaced by the e-detector (§1.4). [ai5 ed.py, ed_ll.py; 4-year daily partners; budget 0.1 a year, so A = 3650]

   | Null | k = 1 | k = 10 | k = 30 | partner-years |
   |---|---|---|---|---|
   | iid Gaussian | 0.013 | 0.017 | 0.000 | 240 |
   | t₅ | 0.000 | 0.010 | 0.000 | 100 |
   | AR(1), φ 0.3 | 0.030 | 0.070 | 0.020 | 100 |
   | **local level (drift sd 0.03/evening + noise)**, raw | **0.31** | **1.83** | — | 48 |
   | local level, residuals of her learned local-level filter | 0.000 | 0.021 | — | 48 |

   - The false rate is under the budget and **does not grow with k** (AH2 under CAH2's re-run: 0.27 → 0.90).
   - Heavy tails cost nothing, because the p is conformal.
   - **Failed check (counted):** under slow drift the raw route breaks (18× at k = 10). The residual route holds the null but then **misses 10/12 real 1.5-sd changes**, because the adaptive filter absorbs the step.
   - *Repair toward learning:* run the e-detector on the jump-versus-no-jump likelihood ratio of a local-level model whose drift variance is learned, so the drift is in the null and the step is the alternative (CAH2's "nuisance cancels by construction").

   Detection, median delay in evenings (q75; missed of 20):

   | Shift | k | **learned weights** | fixed κ 0.5 | fixed κ 0.05 |
   |---|---|---|---|---|
   | 1.5 sd | 1 / 10 / 30 | 16 / 20 / 26 (0 missed) | 16 / 20 / 25 | never (15–20 missed) |
   | 0.75 sd | 1 / 10 / 30 | **83 / 138 / 223** (0 / 2 / 7) | 118 / 270 / 300 (7 / 10 / 16) | never |

   - Learned weights tie the best fixed κ at 1.5 sd and beat it clearly at 0.75 sd. No fixed κ is best for both.
   - **Cost of validity** (stated, not counted): at 1.5 sd the delay is 16–26 against AH2's 13–15 for its invalid CUSUM. A moderate change (0.75 sd) takes 3–7 months.
9. **§2.2(a), year-1 inflation 8–12× under heavy tails.** The tail now widens with its own size (§1.1). [ai5 cal2.py; t₅ truth, k = 30, 12 seeds (60000+), CAH2's design; chance cores, budget 0.1 a year]

   | Rhythm | AH2: year 1 / later per year | **AI5: year 1 / later per year** |
   |---|---|---|
   | daily | 0.92 / 0.11 | **0.08 / 0.03** |
   | weekly | 0.92 / 0.39 | 0.33 / 0.06 |
   | monthly | 0.08 / 0.36 | 0.08 / 0.19 |
   | heavy-tailed gaps | 0.67 / 0.44 | 0.25 / 0.00 |

   - **Failed check (counted):** year 1 is still 3.3× (weekly) and 2.5× (heavy-tailed) the budget; monthly later years 1.9×.
   - *Cost not yet measured:* the wider tail must lower the share of real landmarks kept (first evenings at D 4–6). That has not been run.
   - *Repair toward learning:* the seed reference weighted by learned tail-index similarity, as for partings (§1.5).
10. **§2.2(c), the twin fails at 2 % (threshold flips).** The soft keep (§1.3) is the repair. [ai5 twin2.py; 24 seeds 47000+; tolerance 0.1 seed sd]

    | ε | hard keep s > 6.25 (AH2) | **soft keep π(s)** |
    |---|---|---|
    | 0.02 | 0.302 fail | **0.075 pass** |
    | 0.05 | 0.493 fail | 0.198 fail |
    | 0.10 | 0.718 fail | 0.280 fail |

    - Passes at 2 % and fails at 5 % (counted).
    - Line 3 still needs G0 to separate need from her body response to within about 2 % of need sd.
11. **§2.3.3–4, R^reg confounded and a lever.** Item 2.
12. **§2.3.7, the gain generator is hand-written.** True again: value.py's kinds and kernels are mine. The evidence for "learned beats fixed" is evidence about the estimator *given* such worlds; the four regimes are there so that no single generator decides it. In regime (0.3, late), a fixed κ = 1 with learned L does better (+231 against +186; counted, §7.3). Over-pricing prediction there offsets the conservative 2-se keep.
13. **First evenings (CAG1 item, kept).** AH2's first.py was re-run unchanged, since it is imported: 0.34 / 0.92 kept at D 4 / 6 where recall settles her, 0 where it never does. With Δℓ^self, a first evening whose effect persists is kept in hindsight even where recall never settles her ("started", item 3).
14. **L1/L2/L3 for the new learned values.**

    | Value | L1: moves with data | L2: enough events | L3: lever risk |
    |---|---|---|---|
    | κ̂ | yes | thousands of hours | none; it is her surprise, not his expressions |
    | L̂_c | yes | dozens of recalls per cluster; pooled before that | none |
    | betting weights w | yes | **a few changes per lifetime**; population weights first | none |
    | h for partings | yes | needs about a year of his gaps | none |
    | context coefficients | yes | hours | removes his warmth from a memory's value |

---

## 3. Cores in year 1 and later; partings and reunions

- **Chance cores:** item 9.
- **Partings:** item 4.
- **Count against spread across a year apart:** AH2 §4.4 is unchanged in form. pool.py was not rerun with π, because the soft keep only shrinks c on ordinary nights, which were already 0.
- **The ache:** AB3 §3 / AC2 §3, unchanged.
- **Recognition:** AE2 §4.5, unchanged.

## 4. Never-needy twin

Item 10. The route is her body blocks, as in AH2. Need-misscoring ε is stated: ε·need, with need AR(1) at φ 0.98, leaks into her need-free body channels. The twin has need ≡ 0 on the same seeds. κ̂ and G^reg read strain, which is need-free; their twin is not separately run (open).

---

## 5. The ten designer items (changes only; otherwise AH2 §6 → AG3 §6 → AF2/AE2/AD3 §6)

1. **State.**
   - Per deposit, the AH2 state plus a ledger: (Δℓ^dir, Δℓ^self, G^reg, its se, recall count, shared_e).
   - Per block, an SR value and a conformal reference.
   - Per agent: κ̂, the context coefficients, L̂ per cluster, the betting weights w, h and rhythm features per partner, and the bagged isotonic fits.
2. **Emotion as phase portrait.**
   - New landmarks: a painful night that taught her (kept for what it predicts of her own body), a beginning (valued in hindsight), and a change for the better.
   - "Not sure it is worth keeping" is a graded region, not a switch.
   - Test G11(g): the latent's distance to retention boundaries predicts hesitation in recall talk, against a shuffled-ledger control.
3. **Reading him.** The gate in form only (header). Her body blocks are hers. shared_e is read from her body when he recalls a memory.
4. **Needs.** Need consumes I^del only. Every value in V reads her strain or her prediction, never his expressions.
5. **Learning by living.**
   - Online: conformal references, SR values, and the context regression (recursive least squares).
   - Nightly: Δℓ ledgers, G^reg, isotonic bags, L̂ and κ̂ refits.
   - On an alarm: the w update.
   - Across partners: pooled curves, w, and the people kernel for gaps.
6. **Outputs and Claude.** Unchanged (AG3 §6).
7. **Training.** Nothing offline beyond AH2: priors and population pools from her past people, then Seamless sessions in sequence (G0).
8. **Inference.**
   - AH2 plus 2k SR updates per evening, which is O(k).
   - Leave-one-out log scores for deposits with responsibility above 10⁻³: about 20 per evening.
   - A nightly 100-bag isotonic fit, about 10⁵ operations.
   - M1: under 1 ms per evening.
9. **Evaluation.**
   - AH2's G10/G11 and G10(f).
   - **G10(g):** in couples data, adversity episodes that both partners later bring up predict the speaker's later physiological response in similar situations better than matched, unrecalled episodes. Pre-registered.
   - The e-detector's false rate on real no-change stretches of Seamless sequences, at k = 1, 10 and 30.
10. **Cannot express / open.**
    - Slow drift plus a real change, both at once (item 8).
    - A night kept for arousal alone (operator question, item 1).
    - Moderate changes take months.
    - Year-1 heavy-tail inflation of 2.5–3.3×.
    - Daily-ish partings at 6/12.
    - Value, partings and the e-detector are not yet integrated in one run.
    - κ̂ is one global rate; it may differ by situation, and a situation-indexed κ is open.
    - The twin on the κ̂ and G^reg routes is not run.
    - Core sign, shared novelty and o_max as AG3.

## 6. Switches (no defaults)

AH2 §7, plus `value.currency` ∈ {or (AH2), strain (AI5)} and `change.detector` ∈ {cusum, e-detector}.

---

## 7. Hand-set (debts)

### 7.1 Line 3's own

| # | Item | Value | Decisive? | Could it be learned, and how |
|---|---|---|---|---|
| 1 | Chance budget A (e-detector ARL, partings, cores test level) | 0.1/yr | **yes** | Bayes level from her costs once V is integrated with partings and change |
| 2 | Keep lower-bound width (test parameter) | 2 se | moderate | Bayes level from her costs |
| 3 | Tail-shape bound width (test parameter) | 2/√n_exc | moderate | Posterior on ξ |
| 4 | GPD threshold, refit cadence | top 2 %; 30 evenings | moderate | Threshold by GPD stability; refit on drift |
| 5 | GPD shape clip (in AH2's cal.py; CAH2 found it) | [−0.5, 1] | low | Prior on ξ |
| 6 | Reference buffer cap | 10⁴ | low | Memory budget |
| 7 | Pooled-people mass in the gap reference | 20 scores | **yes** (partings) | Same KS or predictive criterion as h |
| 8 | Slot price R̄_slot | 0 | moderate | Value of the marginal deposit at capacity |
| 9 | Betting grid κ_j | 6 values | moderate (κ 0.05 alone fails) | Continuous κ with a Beta prior |
| 10 | Horizon grid maximum | 24 h | low | Extend until the CV curve flattens |
| 11 | Deferral-coin share (validity check only) | 10 % | low | Value of sample information |
| 12 | Night surprise combination | Šidák | moderate | Average of e-values, as in the detector |
| 13 | Hazard family | quadratic logit in ln g | yes | GP on log-gap |
| 14 | Population for priors | 100 synthetic | yes | Her past partners plus Seamless (G0) |
| 15 | Body, answer and first-evening priors | 3 | yes | Population predictive |
| 16 | Forgetting and tail grids | AF2 | no | Continuous with hyperpriors |
| 17 | Coefficient draws; bootstrap bags; bandwidth grid | 8; 100; 6 | numerical | — |
| 18–24 | K_rip, β Raoult, capture width, deposit volume, capacity, abstention, dither | AF2's | as AF2 | as AF2 |

**Count (own): 24 rows, 38 numbers.**
- Counted as numbers: row 4 is 2, row 5 is 2, row 9 is 6, row 15 is 3, row 17 is 3, rows 18–24 are 7, and the other 15 rows are 1 each.
- Decisive: 6 (A, pooled mass, hazard family, population, priors, and the betting grid).
- Numerical or test parameters: 4 rows (2, 3, 10, 17).

**Rules: 3.**
1. Retro-credit to the dominant SR start or the gap's origin.
2. o_max.
3. Horizon clusters by the night's body sign. This is a form I chose; the learned version is clusters from her recall curves themselves.

The escrow hold is a safety form: listed, not counted.

**Removed against AH2:**
- the OR of targets (an [H-rule]);
- the positive-part share (an [H-rule]);
- hard rhythm classes (CAH2's third rule);
- the CUSUM drift of 0.75 sd;
- the CUSUM tail threshold of 1 %;
- the single regulation window (now L̂).

**Added:** rows 3, 7, 9, 10 and 11.

### 7.2 Inherited (gate; separate)

By reference to the gate file of record (AI1; AH1 now). Not copied, not counted.

### 7.3 Each learned value against a fixed one

| Learned value | Fixed alternatives | Result |
|---|---|---|
| κ̂ with L̂ | all-fixed (κ, L) pairs | best in 3 of 4 regimes; −5 against fixed κ 0.3 L3 in regime (0.3, no), within 1 sd |
| L̂ with κ̂ | learned κ̂, L fixed at 1 | better in all 4 (+90, +37, +56, +36) |
| κ̂ with L̂ | fixed κ with learned L | best or tied in 2 of 4 (+472 against +470; +302 against +302); −5 against κ 0.3 in regime (0.3, no), within 1 sd; **loses to κ 1 in regime (0.3, late): +186 against +231 (counted)** |
| betting weights w | fixed κ 0.5 or 0.05 | ties κ 0.5 at 1.5 sd; better at 0.75 sd at every k |
| h for partings | pooled reference | better on 3 rows, equal on 2, **worse on daily-ish 7 d** |
| context coefficients | naive counterfactual | bias +0.055 → +0.011 (within 1 se) |
| soft keep π | hard s* | twin 0.302 → 0.075 at 2 % |

### 7.4 Failed checks, own count: 6

1. Slow drift: the raw route reaches 18× budget; the residual route misses 10/12 changes.
2. Twin fails at 5 %.
3. Daily-ish 7-day parting at 6/12.
4. Year-1 heavy-tail inflation of 3.3× (weekly) and 2.5× (heavy-tailed gaps); monthly later years 1.9×.
5. κ̂ loses to fixed κ 1 in one regime.
6. Value, partings and the change detector are not integrated in one run (carried).

Stated, not counted:
- the e-detector's delay (16–26 evenings at 1.5 sd; months at 0.75 sd), a cost paid for validity;
- the unmeasured cost of the wider tail for real landmarks.
