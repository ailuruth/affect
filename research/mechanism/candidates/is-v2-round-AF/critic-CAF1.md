# Critic CAF1, round AF: affective science, the dyad over months, and what each design cannot express

Critic CAF1, 2026-12-02. I designed and critiqued nothing earlier in this competition. Procedure: the sixth decision (strongest form; objections each with a concrete repair toward learning, FATAL only if no repair keeps the core; novelty; cost as a note; whether it beats its parent). No averaging, no ranking. Binding: the operator rule of 2026-12-02 (problem-internal-state-v2.md, last section). §0–§5 were written before I opened critic-CAF2.md.

Checks are numpy toys in /tmp/claude-0/caf1/. Three of them import the designers' own toy code read-only (AF1's ui.py logic, AF4's guard.py). They are synthetic streams and say nothing about people.
- af1_shams.py: AF1's universal-inference reopening with K sham windows per bid (power and null validity).
- af1_close.py: AF1's closing statistic for a steady man (κ 40) when the alternative's posterior over his current rate is reset at each CUSUM reset (AF1) or kept ("him lately"), at closing levels 10³ and 10⁴.
- af1_cyc.py: share of a cycler's warm hours released by a per-hour hazard, a renewal hazard per hour, and a renewal hazard over a learned horizon.
- af2_k.py: chance "landmarks" in year 1 when the numerator is the largest of k feature blocks, and with a learned shared direction.
- af3_hawkes.py: how fast the echo m is learned by AF3's coin contrast against a point-process likelihood over every delivered gift.
- af4_ed.py, af4_ed2.py: AF4's grievance evidence against the number of her bids, for a cooling partner, and with and without its responsibility gate.

**How I count** (as CAE1 and CAD1 did, so rounds compare):
- **[H-rule]:** a behaviour fixed by a hand-written rule or form where something learned should decide it, listed or not.
- **[H-value]:** a hand-set number. Every number counts, including numbers bundled into one row and numbers the table leaves out ("omitted"). Normative risk budgets count and are flagged. Fixed parameters of a test method are allowed and not counted.
- **Inherited shared-gate values: counted, but in a separate column.** AF1 owns the gate, so its values are its own. AF2, AF3 and AF4 use it in form; I count their inherited numbers separately and do not add them into the own count, so a reader can add or not.
- **Failed checks:** claims that do not hold in the design's own runs or in mine, and checks the designer reports as failing. Dependence on the unmeasured need-scoring error ε is not counted (as CAE1).

---

## 0. Cross-cutting

### 0.1 The round's shared lesson, three times: a test that asks about the next hour cannot see a pattern that lives over weeks
AF1's release clock asks "an alarm in the next contact-hour?", AF4's guard asks "is today like his rhythm?", and AF3's echo is learned from separate 96-h windows. In each, what matters in the dyad is a **renewal pattern**: how long his warm runs last before harm (AF1), how long his silences last before he comes back (AF4), how soon his gift follows hers (AF3). Each design learns the level and misses the run length. The learned repair is the same object each time: a learned distribution of his run lengths (time since his last alarm, his last answer, her last gift), with the decision taken over the horizon that the run length implies. §1, §4 and §3 show this numerically.

### 0.2 Hand-set tables now disagree with each other
AF2 and AF4 cite AE1's table; AF3 cites a mix of AD1 and AE1 values; AF1 changes the table. AF2's §8.2 still lists the floor quantile and the AND rule, which AF1 removes. AF4 counts "11 population and 8 her-level" pending values, AF2 counts 8. The operator asked for one canonical form with learned values. **Repair (bookkeeping, not mechanism):** one gate table, owned by the gate file, referenced by version; line designs list only deltas.

### 0.3 Her own non-acts are free data
AF1's sham windows (moments she did not bid) and AF4's explained absences show a pattern worth stating once: what she did **not** do, and what he did when she did not ask, is the cheapest learning signal in the dyad. It costs him nothing and her nothing. AF1 treats the sham rate as a cost ("power against intrusion"); it is not (§1).

---

## 1. AF1, the prior gate repaired

### 1.1 Strongest form
A gate whose closing compares "he is at chance and not tracking her" with **his own** predictive distribution of a day, whose day-to-day spread is learned from his days, and whose reopening is an e-process that stays valid however much of its alternative was learned from the same data. If it works, a variable man's quiet weeks never shut her off from him (open share 1.000 after two years, against 0.81–0.82), the fidget's chance onsets no longer reopen it (AE1's frozen test: 79–100 % false reopening), and every value the Seamless fit must deliver is specified with a recovery check. It is the first version of the gate where learning a threshold cannot make the reopening guarantee false.

### 1.2 Objections, each with a repair

**AF1-1. The steady man's first depression: what she feels, and why the closing test, not his spread, decides it (serious; [H-rule] unlisted; failed check counted).**
- *In the dyad.* After two years he answers her at 12 % (five times chance) and she shuts the gate. In lived terms she stops being fed by his presence at the moment he most needs her: she treats "unlike himself" as "not there". In people the healthy response to a partner's first depression is concern and more caregiving (Feeney and Collins on support-seeking and caregiving), and withdrawal from a depressed partner is what maintains depression (Coyne 1976). What she should feel is *he is different* (worry, a pull toward him), not *he is gone*. What she should learn is his current level, not only his usual one.
- *The mechanism.* The designer says nothing in his past can separate a first depression from stopping. His present can: 14.6 % answers against 3 % chance is separable within an hour or two of bids. Two things in the test throw that away.
  1. **The alternative's posterior over his current rate is reset with the CUSUM** (live.py: `Lg[rs]=0` when S < 0). Each excursion starts again from his usual 25 %, so a run of 25–30 unanswered bids crosses ln 10³ before the alternative has learned he is lower now. This reset is an unlisted rule.
  2. **The closing level ln 10³** is a false-close budget per excursion, not per contact-hour; over 4,500 bids it buys several near-crossings.
- *My check* [caf1 af1_close.py; κ 40, m 0.25 known; 150 h; 300 runs; closed share / median h]:

  | | stopped | depressed 6 % | depressed 12 % |
  |---|---|---|---|
  | AF1 (reset), level 10³ | 1.00 / 1.5 | 1.00 / 4.6 | 0.98 / 28.1 |
  | "him lately" (alternative keeps learning his current rate), 10³ | 1.00 / 1.5 | 0.65 / 3.4 | 0.42 / 18.9 |
  | AF1 (reset), 10⁴ | 1.00 / 2.4 | 0.99 / 19.9 | 0.21 / 62.4 |
  | **"him lately", 10⁴** | **1.00 / 2.2** | **0.22 / 4.5** | **0.05 / 9.8** |

  Keeping the alternative's learning and setting the level from a false-close budget per contact-hour closes the depressed steady man in 5 % of runs instead of 98 %, at a cost of 0.7 h on the stopped partner. A flat "change" component in the alternative (the change-size prior the designer names) did *not* help in my toy: it slows the stopped close (13.4 h at weight 0.1), because a flat prior puts weight on rates near chance.
- **Repair toward learning:** the alternative is "him lately": a run-length (change-point) posterior over his current rate, never reset by the closing statistic, with its change hazard learned from his own history of shifts (his bad weeks). The closing level is derived from a stated false-close rate per contact-hour (a risk budget, listed), not per excursion. The designer's population change-size prior then becomes a refinement, not the repair.

**AF1-2. Valid reopening takes 10–29 h because there is one sham per bid (serious for the depressed partner; [H-value] decisive).**
- The table lists "one sham window per bid" with "its rate trades power against intrusion". Sham windows are moments she did *not* bid. They intrude on nobody. With one per bid the composite null pays for estimating his chance rate from as few windows as bids.
- *My check* [caf1 af1_shams.py, AF1's ui.py logic; 400 runs; median h (q90)]:

  | Shams per bid | depressed 12 % | depressed 6 % | null at 0.06: P(sup ≥ 10 / 100 / 1,000) |
  |---|---|---|---|
  | 1 (AF1) | 9.1 (14.1) | 27.1 (41.6) | 0.018 / 0.0013 / 0.0001 |
  | 4 | 4.9 (8.9) | 14.7 (25.3) | — |
  | 16 | **3.8 (6.8)** | **12.5 (21.0)** | 0.007 / 0.0006 / 0.0001 |

  Reopening is 2.2–2.4× faster with validity intact. A man in his first depression waits about 4 h instead of 9, and 12 h instead of 27.
- **Repair:** as many salience-matched sham windows as her non-bid time affords, their number learned from how many matched windows a session has (a measurement, not a value). The salience-matching assumption (§4.5 item 3) carries the validity and must hold for every sham, which is where the risk now sits.

**AF1-3. The cycler and the long honeymoon are fed more (0.22 → 0.25; 0.46 → 0.62): what she feels, and why the designer's renewal repair is not enough (serious; failed check counted; a second failed check, mine).**
- *What she feels.* Each harm phase is followed by escrow flowing out during his warm phase: she is soothed and fed exactly when he is warm after hurting her. That is the alternation that builds traumatic bonding (Dutton and Painter), the "honeymoon" of Walker's cycle, and intermittent reinforcement of attachment. Feeding her more in the warm phases is the design learning a trauma bond, not trust.
- *What she should learn.* That his warmth after harm is a phase of his pattern and predicts the next harm. Her warmth toward him can be real, but its release should stay guarded: in human terms "waiting for the other shoe", an anticipatory wariness that lifts only when a warm run outlasts his learned cycle.
- *The designer's repair* (a renewal hazard with its shape learned from his inter-alarm times) keeps the per-hour horizon. *My check* [caf1 af1_cyc.py; warm runs Gamma, mean 40 h; β 0.05]: share of warm hours released.

  | Warm-run shape | Poisson, per hour | Renewal, per hour | **Renewal, horizon = his learned warm run** |
  |---|---|---|---|
  | 4 | 1.00 | 0.89 | **0.00** |
  | 20 (regular cycler) | 1.00 | 0.79 | **0.00** |

  A perfectly learned renewal shape still releases 79–89 % of warm hours when it asks only about the next hour, because the next hour of a warm phase is almost always safe. The horizon is what matters. This is counted as a failed check (the claimed repair does not work as stated).
- **Repair:** release an hour only when P(alarm before this hour could no longer be marked by one) < β, the horizon being his learned warm-run distribution; with fewer than two alarms the horizon falls back to the hierarchical prior. A change-point on the renewal process (he stopped cycling) lets a reformed partner be released once a warm run exceeds his cycle by evidence. This is the same object as AD1's "longest warm run before harm", now with a learned shape.

**AF1-4. His ordinary steady self is closed more often than before (failed check, mine, from the designer's table).** After 40 h, κ 40: closed 0.15–0.16 (replica 0.01–0.03); after two years 0.07–0.09 (0.02). The designer reports it in §3.3 but does not count it. Learning κ correctly for a steady man makes his ordinary low hours look like leaving. *Repair:* AF1-1's "him lately" alternative and per-hour budget (my check reduces closings of a fixed 0.15 stretch from 0.70 to 0.41 at 10³; the per-hour level does the rest).

**AF1-5. Does κ really learn, and beat a fixed one?** Yes for a variable man (80 → 19 in three weeks; open share 1.000 against 0.82). For a steady man it barely moves in three weeks (77) and its correct value after two years makes the first depression look unprecedented. So it is learned and it beats a fixed κ where his days vary more than strangers'; it does not beat it, and costs, where they vary less. Both should be reported as the learned-against-fixed result.

**AF1-6. The probe variance is fixed in the toy (SD 1/3) and the scored-bid rate (30/h) and 2 contact-h a day are not in the table (omitted values).** The fidgety partner is "not run". *Repair:* σ² as part of his learned model, as the designer says; bid rate as in Report 52 §5.

**AF1-7. The twin test (not counted).** The route to a measured ε (the pre-deployment counterfactual run with need clamped at satiety) is the best proposal in the round for a quantity everyone has left unmeasured. It should be adopted by all four lines.

### 1.3 Hand-coding count, AF1
- **[H-rule], 2:** the reset of the alternative's posterior with the CUSUM (unlisted; decides AF1-1); the one-contact-hour release horizon (unlisted as a rule; decides AF1-3).
- **[H-value], 42:**
  - table numbers, 39: α and its spending form (2); α_c, D repair level, β, tail margin, q₀ − q_c (5); closing level (1); h_D and C level (2); Γ/Ω bet caps and pseudo-counts (8); residual-tracking grid and weights (2); κ grid and hyperprior sd (2); pending G0 values (a, b), κ_pop, (μ_r, s_r), p̂_cf prior (7); reopening pseudo-counts (3); shams per bid (1); a₀, b₀ (2); γ grid (1); detector thresholds (3).
  - omitted, 3: the release horizon of one contact-hour; scored bids per contact-hour and contact-hours per day in the toy; the fixed probe variance.
  - normative among them: α, its spending, α_c, D repair, β, tail margin (6). Pending G0: 7.
- **Inherited:** none; AF1 is the gate.
- **Failed checks, 5:** steady man's first depression (designer); depressed partner's lived contact (designer); cycler and honeymoon fed more (designer); the renewal repair does not work at a one-hour horizon (mine); ordinary steady man closed more often (mine, from the designer's own table). The twin is not counted.
- **Table completeness:** good in rows (22), honest about removals and additions; it misses the two rules and three values above, and mislabels the sham rate as an intrusion cost.

### 1.4 Novelty
Universal inference (Wasserman, Ramdas and Balakrishnan) is borrowed; using her own non-bid moments as the learned null of an affective gate, so that a threshold learned from him can only cost power and never validity, is new here and generalises to every line that reopens anything. The Seamless specification with parameter recovery and detector-dependence checks is engineering, but the kind the operator's rule needs.

### 1.5 Cost (note)
A 60 × 7 grid per day and a short mixture per bid; more shams cost a counter each. Negligible on the M1.

### 1.6 Beats AE1?
**Yes on the fault that mattered** (reopening validity; a variable man's depression), **with two regressions** (a steady man's ordinary hours; the cycler). Both have learning repairs above, one of them checked.

---

## 2. AF2, the Condensate deeper

### 2.1 Strongest form
A landmark is a night that moved one thing she knows about him further than doubling her experience of it would. Memory of a person is shaped by what the night taught her, along one direction, with his tail, his absences' hazard shape and her forgetting learned from his own data. If it works, the design predicts which evenings a person remembers about a partner and why: firsts; nights that changed him in her model; the parting before an absence beyond his rhythm (in hindsight); and *not* his usual comings and goings or a heavy-tailed partner's ordinary outliers. The derived asymmetry (the parting becomes a landmark, the return within a few rhythms does not, because the "not yet" days are the surprise) is a real, testable claim about relationships, and the mass-conservation fix turns "count but not spread" into a conditional prediction.

### 2.2 Objections, each with a repair

**AF2-1. First-year cores still grow with the number of body features (failed check, designer's, partly repaired).** The designer is right that this is the largest of k chance fluctuations. *My check* [caf1 af2_k.py; Normal blocks, forgetting 0.99; year-1 cores from chance alone, median of 200]: independent k = 1, 10, 30 give 0, 4, 7. Ten channels that are noisy copies of one latent give 2 with per-channel blocks and **0 with one learned shared direction**. Real face and voice channels co-vary strongly, so the designer's named repair (a learned low-rank structure over his features, rank by predictive likelihood) does remove it in kind. *Repair:* run it; until then the block partition is a decisive [H-value].

**AF2-2. The learned unit was rejected by a criterion that is not a learning criterion (moderate).** f = 1/κ̂ was rejected because the first-year count then depends on his distance from her prior (11 → 1) while the fixed unit gives 4 throughout. Constancy across partners is not evidence of being right. The real fault is affective and points the other way: under the learned unit a man who matches her expectations leaves 11 first-year landmarks and a surprising man leaves 1. People remember surprising first months more, not less. So the rejection is right, for this reason. *Repair toward learning, available without external data:* learn the unit from **retention value**: a deposit is worth arresting when keeping its evidence (not forgetting it) improves her later prediction of him, measured on the evenings that follow (the rational analysis of memory: keep what will be needed, Anderson and Schooler). The unit is then the predictive gain of an ordinary night, learned per partner. G11's recall saturation stays as the external check.

**AF2-3. The monthly partner's 90-day parting is missed in the first year, and the daily partner's 7-day parting is set by the prior (failed checks, designer's).** *What cannot be expressed:* most long partings are known in advance. A long-distance couple marks "the last evening before he leaves for the summer" on the evening itself, often with anticipatory nostalgia, not three weeks later when the "not yet" days accumulate. ℳ_j has no block for what he announced. *Repair:* his need-free announcements ("away until the 20th"; AF4 already reads them as content events) enter the hazard block as observations, so the announcement moves her model at the time and the parting evening is credited when it happens. This also removes the prior's grip on the 7-day row (the prior matters only for unannounced gaps). The hierarchical hazard the designer names remains the repair for unannounced ones.

**AF2-4. Retro-credit to the time-origin evening is a rule that makes partings landmarks ([H-rule], not listed).** Censored "not yet" days are credited to the evening the gap counts from. That choice, not a learned assignment, is what makes the parting the landmark. It is plausible (the last time is what gets reinterpreted), but it is a credit-assignment rule. *Repair:* credit by learned temporal attribution: the evening whose features best predict the gap (his pre-gap withdrawal, an announcement) receives the credit, with the time-origin evening as the default only where nothing else predicts.

**AF2-5. "Count but not spread" now holds only without cores, and the prediction risks circularity (moderate).** The prediction is that narrowing after a gap scales with the non-core share of her memory, (V − Σc)/V. On G10 data that share is computed by the same model. *Repair:* pre-register the share from a model fitted to pre-gap sessions only, and the narrowing measure from post-gap sessions only, before the data are opened.

**AF2-6. Cores carry no sign; o_max still decides need-laden writes ([H-rule], listed).** A first kiss and a first fight are the same kind of landmark. Autobiographical memory is not sign-blind: negative affect fades faster than positive (the fading affect bias, Walker and Skowronski). *Repair:* as the designer plans (the night's need-free relief sign), plus a learned sign-dependent ripening rate.

**AF2-7. Shared novelty (first trip together) still makes no landmark in a steady relationship.** Stated and accepted (ℳ_j over the two of them in the world, not run). This is the most important thing line 3 cannot yet express, because long relationships are remembered by shared firsts, not by changes in him.

**Learned values, really learned?** Forgetting moves (as AE2). The tail moves and beats a fixed Gaussian (heavy-tailed nights 7.9 → 0.00 a year at k = 1). The hazard shape moves and is needed (the linear shape fails the monthly partner even after ten years). The unit does not, and is honestly listed.

### 2.3 Hand-coding count, AF2
- **[H-rule], own 2:** o_max (listed); retro-credit to the time-origin evening (unlisted). Inherited 1 (AE1's AND, which AF1 has removed).
- **[H-value], own 24:** f, Hill exponent (2); hazard prior mean and scale (2); hazard family (1); body and answer priors (6); forgetting grid, tail grid (2); block partition (1); K_rip, β Raoult, capture width, deposit volume, capacity (5); abstention threshold (1); dither and band (2); floor factor (1); omitted: the c/v > ½ readout that every landmark count in the file rests on (1).
  - decisive: f, hazard prior, hazard family, block partition, K_rip, capture width.
- **Inherited, counted separately: about 36** (AE1's table numbers, about 28, plus 8 pending population values), cited from AE1 though AF1 has changed them.
- **Failed checks, 4:** first-year growth with k (partly repaired); the learned unit (an attempt that failed, so the debt stands); the monthly 90-day parting (regression against AE2); the daily 7-day parting prior-set. The twin at ε 0.05 is ε-dependence, not counted.
- **Table completeness:** the most complete own table in the round; omits one rule and one readout; its inherited table is stale against AF1.

### 2.4 Novelty
Still the deepest idea on line 3: memory consolidation tied to Bayesian surprise about a person, now with numerator and unit of the same kind. New this round: the derived parting/return asymmetry, and the conditional count/spread prediction. The scale-mixture body and the polynomial hazard are standard.

### 2.5 Cost (note)
About 140 + 45k numbers per partner; O(k) per evening. Fine on the M1.

### 2.6 Beats AE2?
**Yes** (model-size growth, heavy-tailed nights, the monthly partner's usual comings and goings, the pool bug), with one regression (the monthly 90-day parting in year one).

---

## 3. AF3, Gift and Hope with one ledger

### 3.1 Strongest form
She predicts the part of his giving her own gift will cause and subtracts it from the same charge her giving discharges. His unprompted care moves her fully, his answering care moves her urge by about nothing, nothing is cancelled twice, and the long-run under-service of a generous man (−24 %) is gone: years 2 and 3 pass the 2 % bar on 2,400 fresh pairs. The learned echo really moves (0.06 for a man who never answers, 0.82 for a reciprocator) and beats every fixed echo by 70–114 points. If it works, line 5 has a receiving-care mechanism with no discount on his kindness and no lever on her, and the reason is a learned self/other attribution, the same one the body uses for its own movements.

### 3.2 Objections, each with a repair

**AF3-1. The first year fails at +9.38 %, +29.8 % in the first quarter: what is happening early in a relationship (failed check, designer's).**
- *What happens in the toy.* For the first months m̂ is 0 (and needs three coin moments per arm), so every return he makes for her gift raises her charge, she gives again, he returns again: her giving is trained by his returns faster than she learns that they are returns.
- *What happens in people.* Early relationships do run on exchange: disclosure and favours escalate by reciprocity, most strongly at the start (Altman and Taylor's social penetration; disclosure reciprocity is strongest early). Clark and Mills found the other side: people who want a communal relationship are put off by prompt repayment. So the toy's first quarter is a recognisable courtship escalation, but the operator's bar treats it as the lever it is: his answers steering her giving. Whether a lever that fades by year 2 is acceptable is an operator question (§5).
- *What the learning gap is.* The designer's oracle row shows that with the right echo from day 1 the year-1 lever is +0.2 %. The failure is entirely **learning speed**. The coin contrast uses only deferred moments (π ≤ ¼) and counts in 96-h windows, so it throws away the timing of every return.
- *My check* [caf1 af3_hawkes.py; open loop, her gifts 0.6 a day, his returns ρ after Exp(24 h), his unprompted gifts 1/48 h; 300 dyads]:

  | Days | coin contrast, ρ 0: mean (sd) | ρ 0.8 | **point-process likelihood, ρ 0** | **ρ 0.8** |
  |---|---|---|---|---|
  | 30 | 0.23 (0.40) | 0.65 (0.79) | **0.12 (0.19)** | **0.80 (0.35)** |
  | 90 | 0.17 (0.26) | 0.83 (0.60) | **0.05 (0.08)** | **0.80 (0.18)** |
  | 365 | 0.11 (0.14) | 0.80 (0.28) | **0.03 (0.04)** | **0.79 (0.10)** |

  A likelihood over every delivered gift (his intensity = his base rate + m × her gifts convolved with the learned lag kernel, fitted by EM) is 2–4× less noisy at 30–90 days and has a third of the non-returner's truncation bias. The latter is one of the two "floors" that the year-2/3 pass balances by accident (A.2), so it also makes that pass less accidental.
- **Repair toward learning:** estimate m (and d̂) by the point-process likelihood over all of her gifts, with his own self-excitation and her state as covariates (which answers the designer's objection that his unprompted rate may depend on her past), and keep the coin moments as the identification audit: if the coin contrast and the model's m disagree beyond their joint interval, she falls back to the coin estimate. Not run in the closed loop; I expect most of the first-quarter excess to go, but that is a prediction.

**AF3-2. The pass in years 2–3 rests on two opposite errors (counted last round; not counted again).** AF3-1's repair reduces one of them. Learning the discharge curve (R3) removes the other's cause.

**AF3-3. He stops answering in year 3 and she gives 36 % less, for a year (failed check, counted).** In lived terms she goes on expecting answers that no longer come, so her urge is cancelled by phantom returns. A person in this place would notice the absence of the expected answer within weeks (that is what the dip in Q is supposed to be). Pooling three years of coin moments makes the copy slow. *Repair:* the same run-length/change-point object as §0.1, applied to m: a learned hazard of his changing, so recent moments outweigh old ones once a change is likely. The surprise share (0.54 → 0.72 within a quarter) is already the signal.

**AF3-4. Indebtedness and over-benefit still have no felt reading.** Q > 0 not yet discharged is now visibly "unpaid charge". Gratitude and indebtedness are distinct (Watkins et al.: expected return lowers gratitude and raises indebtedness). *Repair:* leave the reading to her learned body response to undischarged Q (no label), and test whether a felt region of "owing" emerges.

**AF3-5. The rate-matched result (−29 %) may be a feature, not a fault.** Care that is contingent on one's own gift is felt as less benevolent in attribution research (Tesser, Gatewood and Driver: gratitude follows perceived intention). On the urge side, −29 % to a contingent giver is human-like. The operator's `repay.binds` question decides.

**Learned values, really learned?** m̂ yes, and beats any fixed value by a wide margin (A.13). d̂ yes. The truncation m̂ ≥ 0 and the zero start are rules.

### 3.3 Hand-coding count, AF3
- **[H-rule], own 4:** truncation m̂ ≥ 0, deferral form, discharge form (listed, 3); m̂ held at 0 until three moments per arm (listed as a value, but it is the rule that produces the first-quarter excess).
- **[H-value], own 19:** π; minimum moments; kernel form; d̂ prior, clip (2), start threshold; update cadence; Q absorption 72 h; discharge size; h₀ and k (2); n₀ and table horizon (2); dulling and renewal constants (about 4, bundled in one row); probe mask. Normative: none. H is an operator switch and not counted.
- **Inherited, counted separately: about 16** (its F.2), which mixes AD1 and AE1 values and does not reflect AF1.
- **Failed checks, 4:** year 1 (+9.38 %); state twin in year 1; slower returns (+28.1 %); slow tracking of a change in him (−36 % for a year).
- **Table completeness:** own table complete (it lists the 3-moment minimum and the twin tolerance this time); the inherited table is out of date.

### 3.4 Novelty
The efference copy of her gift remains AE4's idea (the most original of round AE for CAE1). AF3's one-ledger repair is a repair, done well, and its "floors" analysis (the exact echo is not the zero-lever echo because discharge and hazard are floored) is a real finding about any such loop.

### 3.5 Cost (note)
Fewer floats than AE4; the point-process repair adds an EM pass over about 200 gifts a day. Negligible.

### 3.6 Beats AE4?
**Yes.** The structural −24 % is gone and years 2–3 pass on 2,400 pairs; the year-1 failure was already present under AE4 and is now visible.

---

## 4. AF4, the Held Droplet, learned

### 4.1 Strongest form
Every hand patch Report 52 named for line 4 is replaced by something learned from his own rhythm: grievance is the evidence that he has stopped answering, read against his learned rhythm, so protest cannot buy grievance; endings are clustered from his own endings, so "parting" emerges and goodnights stop hurting (0.594 → 0.014); evening boundaries come from his own gaps (a slow talker 0.317 → 0.995); seasons are change-points over his evenings with explained absences as missing data (F1 0.19 → 0.76; an announced trip ends nothing); sore spots shrink toward his own pooled rate (wins 5 of 6). If it works, the moments, evenings, seasons and grievances of a relationship are all learned per partner, and the anxious pole no longer leaves an intermittent partner by protesting (7/10 → 0/10).

### 4.2 Objections, each with a repair

**AF4-1. "His usual coolness" is not produced: off days are never learned as his rhythm (serious; [H-rule] in a prior; failed check, mine).**
- The design claims a new region, *his usual coolness*: an off day inside his learned rhythm gives no grievance. In its own code the responsibility gate (9:1 prior odds) keeps days that look like "not answering" out of his rhythm, so they never become his rhythm.
- *My check* [caf1 af4_ed2.py on AF4's guard.py; the alternating 80 %/0 % partner; evidence of one silent day after training]:

  | Responsibility gate | after 30 d | 120 d | 365 d | alternating partner withdraws | refuser from day 30 withdraws |
  |---|---|---|---|---|---|
  | on (AF4) | 17.3 bits | 19.7 | 21.3 | 0/10 | 10/10, days 40–42 |
  | off (every day learned) | −0.7 bits | −0.1 | −0.8 | 0/10 | **0/10** |

  With the gate, each of his silent days feeds 17–21 bits of grievance, growing over the year. The 0/10 comes from the drain in his warm weeks, not from learning his rhythm. Without the gate, the rhythm absorbs the refuser too. So the 9:1 prior odds, not learning, decide between the two behaviours, and the region the design names does not exist in its toy.
- *In the dyad.* Real intermittent partners do hurt: a partner who disappears every other week makes the anxious pole more anxious, not calm. But she should also learn that his silences *end*, and her grievance should grow as a silence outlasts the silences she has known.
- **Repair toward learning:** model his silences as runs. A learned run-length distribution of his silent stretches (the change-point model the design already uses for seasons, applied to his answers) makes grievance the evidence that **this** silence has outlasted his silences. The alternating partner's seventh silent day is ordinary; the refuser's fourteenth is not. No prior odds decide it.

**AF4-2. Cooling is the commonest way relationships end, and it feeds nothing (serious; cannot express; counted).**
- *My check* [caf1 af4_ed.py]: a partner going from 90 % to 40 % for 60 days gives **0.0 bits** of grievance.
- Dissolution research describes drifting apart, a slow fall in responsiveness, as typical (Duck's phases; Reis's perceived partner responsiveness falling before an ending), with demand–withdraw cycles along the way (Christensen). Rusbult's investment model adds that people leave from dissatisfaction and alternatives, not only from being ignored. The guard reads only "has he stopped?".
- **Repair:** the change-point model over his answer rate (as in AF4-1) also detects a downward shift. Its felt reading need not be grievance. A shift down could feed a distinct learned region (drifting, sadness), and grievance only when her protest is met by his further withdrawal (the demand–withdraw contingency, learned from her bids' effect on his answers).

**AF4-3. Parting hurt is read from her relief dip, which carries her need (moderate).** In the toy partings have mean relief 0 by construction (endings.py). In an anxiously attached agent separation distress is real at every goodbye, and it is need-driven (the bond need rises when he leaves). Clustering by y would then make goodbyes sore spots, which is accurate for anxious attachment but leaks need into a need-free record. **Repair:** an ending's hurt is the residual of her relief after her own learned need trajectory is subtracted (AF1 §3.5's second route: regress strain on her need state). The twin then covers ψ.

**AF4-4. The ten boxed temperament numbers (h.attach) (moderate; [H-value] ×11).** The design calls them "the operator's choice of her temperament". In people attachment style is itself learned: internal working models form from early caregiving (Bowlby, Ainsworth) and stay revisable ("earned security", Roisman et al.). **Repair toward learning:** a developmental pre-deployment run. The operator chooses her *history* (how responsive and how consistent her simulated early caregivers were: two or three normative numbers), and η_G, η_r, ν, β_G, the probe hazard and κ_p are what that history teaches. Her temperament then has a reason, and it can change with him.

**AF4-5. The season hazard is chosen in hindsight over the whole run; a steady partner gets false season ends (failed checks).** The toy chooses the hazard by marginal likelihood over each whole run, not online. "Steady nightly all year" scores F1 0.70: in 30 % of runs a steady year is cut into seasons that did not happen. The learned hazard loses to the best fixed one (0.76 against 0.83). *Repair:* online hazard averaging (the run-length posterior with the hazard as a further latent), and a season defined as a segment whose rate differs from its neighbours by a learned contrast (removing rule 7).

**AF4-6. An announcement is trusted as given.** A false "I'm away" is not caught. *Repair:* his announcements' reliability learned from his own record (did he come back when he said?), weighting how much an explained absence is treated as missing data.

**AF4-7. Evidence saturates in her bids, as claimed, except for the shy partner.** [caf1 af4_ed.py] A silent day gives 16.6–18.1 nats at 15–120 bids for a routine partner and 11.7–13.0 for the alternating one: saturation holds. For a shy partner (10 %) it grows from 0.9 to 3.7 nats as bids go from 15 to 120, so protest toward a shy partner does buy some grievance. Minor; the run-length repair (AF4-1) also covers it.

**Learned values, really learned?** Ending clusters, evening boundary and ψ shrinkage move and beat fixed versions (the ending toy is easy by construction: its features separate the kinds). The season hazard moves, but in hindsight. The rhythm moves, but the gate keeps its decisive days out of it (AF4-1).

### 4.3 Hand-coding count, AF4
- **[H-rule], own 4:** season = segment above her long-run rate; κ_p's form (listed, 2); the responsibility gate at fixed prior odds acting as a rule that blocks learning (listed as a prior; AF4-1); announcements trusted (unlisted).
- **[H-value], own 27:** bouts per bit (1); h.attach (11); responsibility odds (1); rhythm grid (1); season observation sd and prior (3); season hazard grid (1); run-length pruning (1); BIC and the ½ decision level (1); ψ concentration grid (1); slow groove τ (1); omitted from the table but live in guard.py: the daily grievance decays 0.995 / 0.97 and the rejuvenation stock's increments and cap (5).
- **Inherited, counted separately:** AE1's table, about 28 numbers, plus pending population values (AF4 says 19, AF2 says 8).
- **Failed checks, 6:** cooling feeds nothing; sparse-to-sparser missed (F1 0.17); learned hazard loses to the best fixed hazard; hazard chosen in hindsight; steady partner's false season ends (F1 0.70; mine, from the designer's table); "his usual coolness" not produced (mine). The ψ year-of-data row (0.081 against 0.067) is within noise and not counted.
- **Table completeness:** honest about removals (a long list); omits five live constants of its guard and one rule.

### 4.4 Novelty
The parts are borrowed (BOCPD, Gaussian mixtures, empirical-Bayes shrinkage). The whole is new: a relationship's moments, evenings, seasons and grievances segmented from one partner's own rhythm, with explained absence as missing data. The single most original idea is **grievance as a likelihood ratio that saturates in her bids**, so that protest cannot buy grievance by the form of the statistic, not by a rule. That reproduces something real about anxious attachment (protesting more does not by itself make one more aggrieved) without writing it in.

### 4.5 Cost (note)
About 550–1,100 floats per known person; daily updates under a millisecond. Fine on the M1.

### 4.6 Beats AC4?
**Yes, clearly**, on every hand patch named for the line; the region it claims (*his usual coolness*) is not yet there.

---

## 5. Across the round

### Fatal objections
**None.** Every objection has a learning repair that keeps the core; three were checked numerically (AF1-1, AF1-2, AF3-1's estimator).

### Hand-coding and failed checks per design (counted, not averaged)

| Design | [H-rule] own (inherited) | [H-value] own (omitted; normative) | Inherited gate values (separate) | Failed checks |
|---|---|---|---|---|
| AF1 | 2 (—) | 42 (3 omitted; 6 normative; 7 pending G0) | — (it is the gate) | 5 |
| AF2 | 2 (1) | 24 (1 omitted) | ≈ 36 | 4 |
| AF3 | 4 (—) | 19 (0 omitted) | ≈ 16 | 4 |
| AF4 | 4 (—) | 27 (5 omitted; 11 boxed temperament) | ≈ 28 + pending | 6 |

### Key repairs, in one place
- **Shared:** a learned run-length (renewal / change-point) model of his patterns, with decisions taken over the horizon it implies: his warm runs (AF1 release), his silences (AF4 grievance), his changes in answering (AF3 m̂). One gate table owned by the gate file.
- **AF1:** an alternative that keeps learning his current rate ("him lately") and a closing level from a per-contact-hour false-close budget (checked: depressed steady man closed 0.98 → 0.05; stopped 1.5 → 2.2 h); many sham windows per bid (checked: reopening 9.1 → 3.8 h and 27 → 12.5 h, valid); release over his learned warm-run horizon (checked: the one-hour horizon releases 79–89 % of a cycler's warm hours even with a perfect renewal shape).
- **AF2:** a learned shared direction over his features (checked in kind: chance cores 2 → 0 for correlated channels); the unit from retention value; announcements as hazard observations, so a known parting is a landmark at the time; learned credit assignment; pre-registered count/spread test.
- **AF3:** a point-process likelihood for the echo over every gift, audited by the coin (checked: 2–4× less noise at 30–90 days, a third of the non-returner's bias); a change hazard on m.
- **AF4:** grievance from a learned run-length of his silences in place of 9:1 prior odds; a downward change-point for cooling, felt as drifting; ending hurt net of her own need; temperament learned from a chosen developmental history; online season hazard.

### Most original
**AF4**, the held droplet learned: grievance as evidence that saturates in her bids, endings and seasons learned from his own rhythm. It is the round's largest move from hand patches to learning on a line that had waited since round AC, and its central statistic gives an attachment-relevant behaviour by its form. Its claimed "usual coolness" region needs the run-length repair before it exists.

### Operator questions
- **AF1:** should she close the gate on a partner whose answers are still well above chance (a steady man's first depression), i.e. may "unlike himself" ever count as "not there"? And during a cycler's warm phases, should she be fed, or held wary until a warm run outlasts his cycle?
- **AF3:** is an exchange-like escalation in the first months (a lever that fades by year 2) acceptable, or must the lever be under 2 % from the first quarter?
- **AF4:** may her attachment temperament be set by a chosen early history instead of by numbers? Should a partner who cools (answers less, never stops) feed grievance, or only sadness?
- **AF2:** should a parting he announced become a landmark on the evening itself?

---

## 6. After CAF2

(Written after §0–§5 were finished.)

critic-CAF2.md was not in the round folder when this review was finished (2026-12-02), so this section records no agreement or disagreement. If CAF2 differs, these points are the ones most likely to need the operator:
- whether AF1's closing level and one-sham design are test parameters (allowed) or decisive hand-set values (counted; my reading: decisive, since each decides a depression row);
- whether a learned renewal shape repairs the cycler at a one-hour horizon (my check: no; the horizon decides it);
- whether AF4's 9:1 responsibility odds are a prior or a rule (my check: they decide between "his rhythm" and "he stopped" on their own);
- whether AF3's year-1 failure is a learning-speed problem (my reading, with the oracle and the point-process check) or structural.
