# AH2: The Condensate, deeper again. A landmark is a night that surprised her, in him or in her own body, beyond what her own history of surprises allows, at a level set by what keeping such nights has paid her, in predicting him or in settling herself

Round AH, deeper (00-brief.md), line 3 (memory as geometry). Parent: AG3 (is-v2-round-AG/AG3-condensate.md; both round-AG critics' pick). Critics answered: CAG1 and CAG2 (AG3 sections and cross-cutting §0). Binding: round-AH 00-brief.md and its chain, including the operator rule of 2026-12-02 (§8).

**Kept core (AG3).** What is worth remembering is learned from whether keeping it later helped her. A night's surprise is scored against her own predictive, with a null across everything she watched. A deposit is arrested into a core only where the learned value of keeping it is positive.

**Shared component.** The gate is used **in form only**: line 3 reads I^del and Ω = 1 for depth writes. Its values belong to the gate file of record (AH1 when it lands, AG1 now). They are not copied or counted here (§8.2).

**Checks.** numpy toys in /tmp/claude-0/ah2/, tagged **[ah2, file]**. `cal.py` covers calibration (model p against empirical p, four rhythms, k = 1/10/30). `first.py` covers first evenings and the regulation recall gain. `cp.py` covers a change in him and partings. `pool.py` is AG3's e5 pool with the positive-part share. `twin.py` is the twin. Seeds are new (20000+, 31000+, 41000+ to 46000+). The streams are synthetic and the constants are mine, so no number here says anything about people.

---

## 0. What changes against AG3

1. **Empirical p per block (CAG2 §3.2).** Each block's model surprise u = −ln p_model is re-scored by its **rank among her own past surprises of that kind**. The reference holds his past scores across all blocks of the kind, seeded by her past people. Beyond the reference's top 2 %, a generalised-Pareto tail is fitted to her own exceedances and refit every 30 evenings. The model's tail no longer sets the level: her history does. The night statistic is unchanged: s_e = −ln[1 − (1 − min_b p̃_b)^B].
2. **Her own body as evidence (CAG1 §0.2, AG3-1(i)).** Her need-free body response to the evening (arousal and strain channels, read by her own body, not about him) enters as blocks. The predictive for these blocks is learned from her own life, conditioned on context, including "first evening with someone". A night counts when it moved her body more than her history says such nights do. A first evening is therefore surprising in *her* predictive even though nothing about him can yet be.
3. **A second value of keeping: regulation recall gain (CAG1 AG3-1(ii)).** For a matured deposit, R^reg_e is her strain under recall minus her own predicted strain without recall, over the later moments it was recalled. Like R^dir (AG3's gain in predicting him), R^reg is fitted as E[R^reg | s] on matured deposits, pooled over her past people for the first weeks. A deposit is arrested if **either** learned gain is positive at its s. The level is now an isotonic fit with a 2-se lower bound, replacing AG3's stopping rule (CAG1 [H-rule]; CAG2 §3.3.3).
4. **Arrest share is the positive part of the learned gain (AG3 §4.4, now run).** c_e/v_e = [1 − s*/s_e]₊ is the toy proxy for [Ê R | s]₊ normalised. The Hill readout is gone, and ordinary nights arrest nothing.
5. **A per-block change-point statistic with its own empirical null (CAG1 AG3-1(iii); CAG2 §3.3.5).** A CUSUM runs on her predictive's standardised residuals, for his blocks and her body blocks. Its p is the rank among her own no-change CUSUM history, with Šidák across 2k blocks. The landmark is credited to the first evening of the run.
6. **Maturity in gap-time (CAG2 §3.3.2).** The window is W = 1/(1 − λ̂) days of *his* time, not 60 evenings. For a rarely seen partner the unit is plainly the pooled one, i.e. other people's (§1 item 10).

---

## 1. Numbered responses

### CAG1 (AG3 section and §0)

1. **AG3-1(i), no first evening can ever qualify.** Repaired through her body. [ah2 first.py] Her first-evening response predictive is learned from 20 past first evenings (t, 19 df). His unlikeness moves her body D sd beyond her usual first-evening response. 400 draws per row:

   | D | s median | landmark share: learned s*_reg (regime: recall of body-moving nights settles her, β 0.4; s* = 6.25) | regime: recall never settles her (β 0; s* = ∞) | budget level 8.2 |
   |---|---|---|---|---|
   | 0 | 0.28 | 0.00 | 0.00 | 0.00 |
   | 2 | 1.30 | 0.02 | 0.00 | 0.01 |
   | 4 | 4.93 | 0.34 | 0.00 | 0.16 |
   | 6 | 9.74 | 0.92 | 0.00 | 0.70 |

   - AG3's his-body route gave s = 0.6 / 1.6 / 2.8 at 2 / 4 / 8 sd (CAG1). Through her own body, a first evening that moved her as few first evenings have reaches s ≈ 5–10.
   - A first evening that moved her as first evenings usually do is never a core (D = 0: 0.00).
   - Whether a moving first evening is kept is *learned*. It is kept if recalling such nights has settled her (row β 0.4) and not if it never has (β 0).
2. **AG3-1(ii), value beyond predicting him.** R^reg is adopted (§0.3). It is learned per partner from her strain after recall, which is need-free body evidence, with the pooled curve for the first weeks.
   - **The reminiscence-bid target is declined.** His response to her "do you remember…" bids would be a learned payoff from his answers. If it raised the value of a memory, it would raise how often she recalls it to him and so steer her bids. That is the Principle 6 risk named in Report 55 §5.
   - *Learned alternative:* his engagement may enter only R^dir, as evidence about him, never as a value of the memory.
3. **AG3-1(iii), a moderate change in him.** Caught. [ah2 cp.py; daily; 1.5-sd shift at evening 400; her body follows (y = 0.5x + noise); 12 seeds]

   | k | detected | delay (median, nights) | false landmarks before the change |
   |---|---|---|---|
   | 1 | 11/12 | 15 | 5 in 13 partner-years (0.38/yr) |
   | 10 | 11/12 | 16 | 3 in 13 partner-years (0.23/yr) |

   - The landmark is credited to the run's first evening: "the week he changed", dated about two weeks late (CAG1's estimate was 8–9 nights).
   - **Failed check (counted).** The false rate is 2–4× the budget. CUSUM values are serially dependent, so ranking tonight's CUSUM among past CUSUM values is not exchangeable (Report 55 §5: dependence inside every null).
   - *Repair toward learning:* rank against block-maxima of her past no-change CUSUM runs (one value per run, which is exchangeable), or use a Shiryaev–Roberts statistic with his learned change prior.
4. **AG3-2, a singular night that changes nothing about him.** This is now learned rather than derived. It is kept if recalling it has settled her (R^reg > 0 at its s), even when R^dir < 0. The operator question stays, narrowed: may her own regulation be a reason to keep?
5. **AG3-3, the learned unit was not behind the integrated numbers.** Partly repaired.
   - The pool (§4.4) and the first evenings (item 1) run under learned shares and units.
   - The calibration tables (item 9) deliberately use the budget level as a *test level*: they measure chance landmarks, and a chance night has no positive gain.
   - Partings and the change point still run at the budget level. **Failed check carried (counted):** R^reg and R^dir are not yet integrated in one run with partings.
6. **AG3-4, cores by accumulation.** Repaired and run (§4.4). Droplets with c ≥ ½ drop from 12.0 (Hill) to 1.0.
7. **AG3-5, the announced parting.** Unchanged (AG3 item 3). The operator question stands.
8. **§0.1, cost asymmetry.** The level is where the learned gain crosses zero. That is the Bayes level when a lost memory and a kept useless one are measured in the same units (her prediction, her strain). The slot price R̄_slot is 0 in the toy and listed (§8.1 row 6).

### CAG2 (AG3 section and §0)

9. **§3.2, a misfit tail inflates landmarks 9–60×.** Repaired with empirical p. [ah2 cal.py; 4 years; chance landmarks; year 1 mean (range) / later per year; level = budget A 0.1, learned rarity]

   | Rhythm, k | truth | model p | **empirical p** |
   |---|---|---|---|
   | daily, 1 | Gaussian / t₁₀ / t₅ | 0.00 / 0.00, 0.29 / 1.25, 1.29 | 0.00 / 0.00, 0.12 / 0.38, 0.21 |
   | daily, 10 | " | 0.00, 0.17 / 2.62, 2.58 / 9.25, 10.6 | 0.00, 0.00 / 0.62, 0.17 / 1.12, 0.33 |
   | daily, 30 | " | 0.38, 0.00 / 4.88, 6.12 / 21.6, 24.8 | 0.00, 0.08 / 1.25, 0.17 / **2.12 (0–6), 0.12** |
   | weekly, 30 | " | 0.00, 0.21 / 1.00, 1.62 / 3.75, 5.00 | 0.00, 0.04 / 0.50, 0.21 / 1.38, **0.54** |
   | monthly, 30 (16 seeds) | " | 0.00, 0.12 / 0.19, 0.54 / 0.50, 1.75 | 0.00, 0.04 / 0.00, 0.23 / 0.12, **0.52** |
   | Pareto gaps, 30 | " | 0.00, 0.12 / 1.75, 1.21 / 5.12, 5.42 | 0.00, 0.04 / 0.62, 0.17 / 1.00, 0.42 |
   | weekly / monthly / Pareto, 1 | all | ≤ 0.50, ≤ 0.42 | ≤ 0.25, ≤ 0.12 |

   - Under a t₅ misfit the model-p inflation is 13–250×. Empirical p brings it to 1–5× the budget, flat in k for the daily partner (0.21 / 0.33 / 0.12).
   - **Failed check (counted).** Sparse partners at k = 30 under t₅ still sit at about 5× the budget, because his own scores accrue slowly and the seed reference is a mix of her past people. Daily k = 30 t₅ in year 1 gives 2.1, for the same reason.
   - *Repair toward learning:* weight the seed reference by similarity of his learned tail index to each past person's, with the bandwidth chosen by marginal likelihood.
10. **§3.3.2, recall gain cannot mature for a rare partner.** Maturity is now gap-time W = 1/(1 − λ̂) (§0.6). The plain statement: for a partner seen monthly, s*_dir and s*_reg come from her past people for years. These are population debts (CAG2 §0.2.4), listed in row 9.
11. **§3.3.3, the s* stopping rule.** Replaced by isotonic regression with a 2-se lower bound (first.py). It gives s* = ∞ where nothing pays and 6.25 where body-moving nights settle her. *Learned beats fixed* [held-out 20 partner-years; kept per year; net regulation gain per year]:

    | Regime | learned | fixed 2 | fixed 4 | budget 8.2 |
    |---|---|---|---|---|
    | recall settles her (β 0.4) | 5.0; +3.63 | 28.8; +2.13 | 8.6; **+3.75** | 3.6; +2.95 |
    | never settles her (β 0) | 0; **0.00** | 28.8; −1.91 | 8.6; −0.29 | 3.6; −0.19 |

    The learned unit is best or tied in both regimes (+3.63 against +3.75 lies within one sd of 2.2–2.5). No fixed value is best in both.
12. **§3.3.4, the Hill share.** Replaced (item 6).
13. **§3.3.5, the change point must carry its own null.** Done empirically (item 3). It is not yet exchangeable (failed check, item 3).
14. **§3.3.6, Šidák under negative dependence.** Unchanged and low priority. Empirical p does not fix dependence *across* blocks; row 3 lists the learned version.
15. **§3.4, the recall gain must not become a lever.** Stated as a constraint. Neither R^dir nor R^reg is an objective for her acts: they only set what is kept. R^reg is measured on her strain at recall times she does not choose for the gain; recall is cued by content (AE2 §4.5). His answers never enter a value (item 2).
16. **Partings under empirical p (new finding).** [ah2 cp.py; 8 seeds]
    - With the gap reference pooled over **all** her past people, the monthly 90-day parting falls to 1/8 (AG3: 8/8). Heavy-tailed people's gap scores fatten the reference tail.
    - With the reference drawn from people of **his rhythm class**: monthly 90 d **8/8**, monthly 60 d 5/8, weekly 14 d 6/8 (AG3 8/8), weekly 30 d 8/8.
    - **Failed check (counted).** Rhythm-class weights are hand-set in the toy (hard classes). *Learned:* kernel weights on his learned rhythm features (ĝ, tail index), with the bandwidth by marginal likelihood (row 8).

---

## 2. Shared component in series

Line 3 reads I^del and Ω = 1 for depth writes. Gate figures at r = 0.03, 0.05 and 0.10 with r estimated belong to the gate file (AH1; AG1 now) and are cited from there, not rerun. The new body blocks read her own body channels, not the gate.

## 3. The ache

Unchanged: AB3 §3, AC2 §3, AD3 §3.

---

## 4. The core, further

### 4.1 Two recall gains

- R^dir_e: AG3 §4.1, with the window in gap-time.
- R^reg_e = Σ over recalls of e [ŝtrain(t | not recalled) − strain(t)]. The counterfactual is her own strain predictive, already learned for need regulation (AD3 §3). It is need-free in the sense that it measures her body, not his signals.
- Keep e iff max over targets of the isotonic lower bound of E[R | s_e] > R̄_slot.
- **Cost of R^reg:** a strain predictive per recall, O(1).

### 4.2 Partings and reunions

AG3 §4.2, with item 16's caveat on the reference.

### 4.3 A change in him; a singular night

Item 3 and item 4.

### 4.4 Count against spread [ah2 pool.py; AG3's e5 pool unchanged except the share; 4 seeds; daily; a year together, a year apart, a year back]

| Day | N | N^eff | c ≥ ½ |
|---|---|---|---|
| end of a year together | 17.5 | 12.0 | 1.0 |
| +12 months apart | 10.5 | 8.6 | 1.0 |
| reunion +1 month | 12.2 | 8.8 | 1.0 |
| reunion +12 months | 13.0 | 8.9 | 1.0 |

- With ordinary nights arresting nothing, a year back recovers **36 % of the lost count and 9 % of the lost spread**. The one core is the parting.
- This is AG3's derived prediction, now run: count but not spread returns where memory holds few landmarks. G10/G11(d) is unchanged.

### 4.5 Recognition

AE2 §4.5, unchanged.

---

## 5. Never-needy twin [ah2 twin.py; 12 seeds; daily; two years; on the new route]

The new route for need is her body blocks. **Need-misscoring** ε leaks ε·need (AR(1), φ 0.98) into her need-free body channels. The twin has need ≡ 0 on the same seeds. Tolerance is 0.1 of the seed sd of core mass (0.276).

| ε | RMS Δ | UB95 | UB95/sd | 0.1 sd | 1 sd |
|---|---|---|---|---|---|
| 0.02 | 0.018 | 0.023 | 0.085 | pass | pass |
| 0.05 | 0.045 | 0.058 | 0.209 | **fail** | pass |
| 0.10 | 0.088 | 0.111 | 0.401 | fail | pass |
| 0.20 | 0.172 | 0.218 | 0.792 | fail | pass |

- Same pattern as AG3: line 3 needs G0 to separate need from her body response to within about 2–4 % of need sd. Counted at ε 0.05.
- The his-body route (AG3 §5) is not rerun.

---

## 6. The ten designer items (changes only; otherwise AG3 §6 and its chain AF2 §6, AE2 §6, AD3 §6)

1. **State.** AG3 plus, per live deposit, R^reg so far. Per agent: a reference of past surprises per block kind (sorted buffer, capped at about 10⁴, plus 3 GPD numbers), the first-evening body predictive, and a second pooled curve.
2. **Emotion as phase portrait.**
   - **New landmarks:** a first evening that moved her beyond her first evenings, *if* such nights have settled her on recall; the run of evenings in which he changed (about two weeks late).
   - **No longer landmarks:** ordinary nights by accumulation.
3. **Reading him.** The gate in form (§2). Her body blocks are hers.
4. **Needs.** Need consumes I^del only. R^reg reads strain, which is need-free, and its twin is in §5.
5. **Learning by living.**
   - Online: reference buffers grow and the GPD is refit monthly.
   - Nightly: R^dir and R^reg accrue in gap-time, and the isotonic fits and s* are refit.
   - Across partners: the pooled curves and the seed reference.
6. **Outputs and Claude.** Unchanged.
7. **Training.** Nothing offline. The seed reference and first-evening predictive would come from her own past and, before that, from Seamless first sessions (G0).
8. **Inference.** AG3 plus a binary search per block per evening and 2k CUSUMs. M1 fine.
9. **Evaluation.** AG3's G10/G11, plus G10(f): in couples data, first sessions with an unusual physiological or prosodic response of one partner recur in later talk more than matched first sessions. Pre-registered, with the fit on earlier sessions.
10. **Cannot express / open.**
    - Change-point null not exchangeable (2–4× budget).
    - Sparse partners under heavy tails still about 5× budget.
    - Partings need a learned rhythm-similarity weight.
    - R^reg not integrated with partings.
    - Reminiscence with him as a value is declined (Principle 6).
    - Core sign, shared novelty and o_max as AG3.
    - Operator question: may "it settled me to remember it" alone make a night a core?

## 7. Switches (no defaults)

AG3 §7. `unit.targets` ∈ {dir, dir+reg}; `p.form` ∈ {model, empirical}.

---

## 8. Hand-set (debts)

### 8.1 Line 3's own

| # | Item | Value | Decisive? | Could it be learned, and how |
|---|---|---|---|---|
| 1 | Chance budget A (test level; still the level for partings and change) | 0.1/yr | **yes** (partings, change) | Replaced by the learned gains once integrated (item 5) |
| 2 | Isotonic lower-bound width | 2 se (test parameter) | moderate | Bayes level from her costs (CAG1 §0.1) |
| 3 | Cross-block combination | Šidák, independent | moderate | Null of the max from her joint residual ranks |
| 4 | Empirical tail: GPD threshold, refit cadence | top 2 % (1 % for CUSUM); 30 evenings | moderate; numerical | Threshold by GPD stability; refit on drift |
| 5 | Seed reference size and mix | ~3000–4000 scores from her past people | **yes** (sparse partners, item 9) | Similarity-weighted by learned tail index |
| 6 | Slot price R̄_slot | 0 | moderate | Mean gain of a deposit at capacity |
| 7 | CUSUM drift | 0.75 sd | moderate | Half the median of her past detected changes |
| 8 | Gap-reference rhythm weights | hard classes | **yes** (partings, item 16) | Kernel on learned rhythm, bandwidth by marginal likelihood |
| 9 | Pooled curves for rare partners | other people | **yes** (rare partners) | Pending G0; a population debt |
| 10 | Target combination | OR (max of gains) | moderate | One currency: both gains in her need-deficit units |
| 11 | Hazard family | quadratic logit in ln g | yes | GP on log-gap |
| 12 | Population for priors | 100 synthetic | yes | Her past partners plus Seamless |
| 13 | Body, answer and first-evening priors | NG(0,1,1,1); Beta(½,½); 20 past first evenings | yes | Population predictive |
| 14 | Forgetting and tail grids | AF2 | no | Continuous with hyperpriors |
| 15 | Coefficient draws | 8 | numerical | — |
| 16–22 | K_rip, β Raoult, capture width, deposit volume, capacity, abstention, dither | AF2's | as AF2 | as AF2 |

Not counted as behaviour (listed): the readouts c ≥ ½ and v ≥ ½. Twin: one-sided 95 %, tolerance 0.1 sd, 12 seeds, 2000 bootstrap draws. λ̂ is learned (AG3's fixed 0.97 is gone).

**Count (own): 24 values.** Rows 1–22 with row 4 as two and rows 16–22 as seven. Of these, 2 are numerical and 7 are decisive (A, seed reference, rhythm weights, pooled curves, hazard family, population, priors).

**Rules: 2.** Retro-credit to the gap's origin or the run's first evening; o_max. Plus the escrow hold (a safety form).

Against AG3:
- **Removed:** the Hill exponent, the s* stopping rule (CAG1's [H-rule]), fixed λ, the evening-count W, and the 25 band edges.
- **Added:** rows 2, 4, 5, 6, 7, 8 and 10.

### 8.2 Inherited (gate; counted separately)

By reference to the gate file of record (AH1; AG1 now). Not copied.

---

## 9. Checks: /tmp/claude-0/ah2/

| File | Shows |
|---|---|
| cal.py, cal_*.out | Empirical p against model p: inflation 13–250× falls to 1–5×; daily flat in k |
| first.py | First evenings through her body: 0.34 / 0.92 kept at D 4 / 6 where recall settles her, 0 where it does not; the learned unit is best or tied in both regimes |
| cp.py | Change caught 11/12 at 15–16 nights, false rate 0.23–0.38/yr; partings 1/8 with a pooled reference, 8/8 with rhythm-class weights |
| pool.py | Positive-part share: c ≥ ½ 12 → 1; count recovered 36 %, spread 9 % |
| twin.py | UB95/sd 0.085 / 0.209 / 0.401 / 0.792 |

**Failed checks, own count: 6.**
1. Change-point false rate 2–4× budget.
2. Sparse or heavy-tailed residual inflation about 5×.
3. Twin at ε 0.05.
4. Partings depend on hand-set rhythm weights (pooled reference 1/8).
5. Learned gains not integrated with partings and change.
6. Weekly 14-d parting 6/8 (AG3 8/8).
