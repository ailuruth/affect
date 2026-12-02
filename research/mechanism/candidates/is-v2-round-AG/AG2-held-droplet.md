# AG2: The Held Droplet, his silences learned. Giving up as the posterior that he has stopped, read from a learned run-length model of his own silences

Round AG, deeper, line 4 (00-brief.md). Parent: AF4 (candidates/is-v2-round-AF/AF4-held-droplet.md), itself AC4 → AA3 → W2. Critiques answered: critic-CAF1.md §4 and critic-CAF2.md §4 (AF4 sections), plus the cross-cutting points CAF2 §0.2 and §0.4. Binding: the round-AG brief, the operator's rule of 2026-12-02 (no hand-coded behaviour; hand-set values are debts), Report 54 §5, brief.md Principles (6 above all). No other round-AG design file was opened.

Checks marked **[ag2, file]** are numpy toys in /tmp/claude-0/ag2/. They are day-level streams with stated constants and say nothing about real people. Nothing has been built or trained. Parts that are unchanged from AF4 or AC4 are cited by section and not repeated.

---

## A. What changed against AF4

**The core is kept.** She gives up only on evidence, read against his own learned rhythm, that he has stopped answering, and her protest cannot add to that evidence. Ending clusters, the evening boundary and change-point seasons are kept (AF4 §C.1–C.3).

**What is rebuilt is the grievance tier.** AF4 fed a CONDENSE droplet g with "bouts per bit". The bits came from a beta-binomial rhythm, and the 9:1 responsibility odds decided which days were allowed to teach it. AG2 removes the droplet, the bouts and the odds. In their place it puts a filter over his days:

| Part | AF4 | AG2 |
|---|---|---|
| What a day is | evidence e_d (chance against his rhythm), added to a stock | one observation of a **hidden semi-Markov chain** with three kinds of state: **with her** (ON), **in one of his silences, d days long** (S_d), **stopped** (X) |
| His silences | not modelled; off days kept out of his rhythm by the 9:1 odds | a **learned run-length distribution**: a grid of discretised log-normals (14 medians × 5 spreads), weighted by likelihood on his completed silences, with a learned forgetting average γ ∈ {0.8, 0.9, 0.97, 1} (per silence). This gives "how long his silences usually last" (the median) and "their tail" (the spread) |
| Online hazard | none (season hazard chosen over the whole run) | h(d) = P(this silence ends after d days, given it has lasted d) is **read off the learned distribution every day**. Each silent day moves the posterior of X by −ln(1 − h(d)), so the hazard *is* the per-day evidence |
| Grievance 𝔊 | droplet g (η_G, η_r, ν, β_G, decays 0.995/0.97, GMAX, rejuvenation ½, spinodal and binodal from L, χ) | **𝔊 = P(X \| his days so far)**, the posterior that he has stopped, in bits of log-odds. No stock and no rates |
| Giving up / return | g crosses the spinodal / the binodal | she withdraws when 𝔊 > ½ (Bayes decision); she returns when P(ON) > ½ |
| Probe rate | hazard 0.3 · (1 − e^{−t/21}) | her bids while withdrawn = 40 · max(f_base, P(he answers today)). This is the **predictive** chance that the silence ends today, so it is learned |
| Protest drive | spread of his day rate × min(1, 4·var) × min(1, g/SP) | 1 + U · Ĝ_p, where U = 4𝔊(1 − 𝔊) is her uncertainty about whether he has stopped, and Ĝ_p is the **learned payoff of protest**: how much more often his silences end on her high-bid days than on her low-bid days. Its prior comes from the early history |
| Temperament (h.attach, ~11 numbers) | boxed | **drawn from a chosen early history** (§C.3): the caregivers' silence durations (median, spread, count), how often a caregiver left and came back, and whether protest paid off. These seed the priors of the grid, of π (his stop rate), of the return rate and of Ĝ_p. The history is aged by 10 silences at each forgetting rate, so how much it still counts is decided by the learned γ |
| Stop rate π | 9:1 odds (fixed) | **per partner**, Beta(0.5 + early leavings, 0.5 + early silences + his completed silences) |
| Gate figures | inherited from AC4's gate | **re-run on the shared gate in form** (AF1's code, AF1's values; §D.2) |

Why protest cannot add to 𝔊, by the form of the statistic: the evidence per day is −ln(1 − h(d)), a function of how many days the silence has lasted. Her bids enter only through the day's classification, P(ON) against P(S ∪ X). More bids make a silent day *more certainly* silent, but a silent day cannot count for more than one day. CAF2's κ objection (the evidence grows linearly in bids against a steady rhythm) therefore no longer applies. A steady rhythm now means a sharp silence-length distribution, and that bears on how fast the days accumulate evidence, not on the bids.

---

## B. Numbered responses

### B.1 CAF1 on AF4 (§4.2)

1. **AF4-1, "his usual coolness" not produced; the 9:1 odds decide (serious).** Accepted and repaired as CAF1 proposed. His silences are a run-length distribution learned from his completed silences, so his off days *are* his rhythm. [ag2, silences.py; anxious history, 20 seeds, 365 days, protest on]
   - Alternating fortnights (AF4 and CAF2: 40/40 left): **0/20**.
   - Alternating weeks: 0/20. 3-day alternation: 0/20.
   - A refuser after alternating weeks: given up on at days 210–212 (10–12 days into the refusal).
   - A refuser after alternating fortnights: given up on at days 229–247 (29–47 days in).

   *His usual coolness* now exists as a region: inside a silence whose length is ordinary for him, P(S_d) is high and 𝔊 stays near 0 (§E item 2).
2. **AF4-2, cooling feeds nothing (serious).** Kept as a statement, not a fix. A partner going from 90 % to 40 % without silences gives 𝔊 = 0 (0/20). The on-rate posterior tracks the fall (learned forgetting over γ_q ∈ {0.95, 0.99, 1}).
   - AG2 routes a downward shift of the on-rate to the season tier (a change-point on his on-rate, read as *drifting*), not to grievance.
   - Whether drifting may also feed 𝔊 is put as a switch, `cooling.grieves`, with no default. CAF1 asked this as an operator question, so it is not decided here.
   - The demand–withdraw contingency CAF1 proposes is half present: Ĝ_p falls when protest does not end his silences. It does not yet feed anything.
3. **AF4-3, parting hurt carries need (moderate).** Adopted: an ending's hurt is her relief dip **minus her own learned need trajectory**, i.e. the residual of y regressed on her bond-need state over her endings (AF1 §3.5's second route). Not re-run; the ending toy (AF4 endings.py) has no need channel. Listed as open.
4. **AF4-4, h.attach boxed (moderate).** Adopted in CAF1's form (§C.3). Three named histories were run [ag2, g_h_*.out; 10 seeds]:
   - **secure** (caregiver silences of ~1.5 days, one leaving with a return, protest rarely paid): gives up on a refuser in 4–13 days; briefly gives up on a fortnightly partner in his first silence (8/10, back 1–3 days later, never again).
   - **anxious** (silences of ~3 days, wide; two leavings, both returned; protest paid): 0/20 on every intermittent partner; protests most.
   - **avoidant** (silences of ~6 days; four leavings, one return; protest never paid): gives up on a refuser in 9–20 days and on the irregular partner 10/10; protest is lowest at the start.
   - **flat** (no history, the learning-delay control): misses 4/10 refusers within a year and leaves a stonewaller only 3/10.

   So the history carries her through the first weeks, as Report 54 asked. Which history is chosen is the operator's named, reviewable choice (§C.3). It is not a hidden tuning.
5. **AF4-5, season hazard in hindsight; steady partners get false season ends (failed checks).** Repaired to an online choice and re-scored as CAF2 §0.4 asks, with the best fixed hazard chosen on *other* seeds [ag2, season_online.py, season_online2.py; AF4's generator; seeds 100–119]:

   | | online, his data only | online + prior from other people's histories | best fixed (chosen on seeds 0–9: 1/400) |
   |---|---|---|---|
   | mean F1 over 7 rhythms | 0.66 | **0.79** | 0.86 |
   | steady nightly all year | 0.50 | 0.80 | 0.95 |
   | announced trip | 0.60 | 0.80 | 0.90 |

   **Still a failed check**: the online learned hazard loses to the best fixed hazard. The online version with no prior is worse than AF4's hindsight figure (0.76). The prior from other people, which is the round's shared lesson, closes about two thirds of the gap. Rule 7 (a season is a segment above her long-run rate) is still a rule (§D.1).
6. **AF4-6, announcements trusted.** Adopted. An explained absence is missing data with weight ρ̂_ann, his learned announcement reliability: Beta over "came back within 2 days of the announced date" against "did not". A partner whose "away until the 20th" fails has his absences scored as silences. Not run.
7. **AF4-7, a shy partner's evidence grows with bids.** Covered by the form (§A): the per-day evidence is bounded by −ln(1 − h(d)).
   - Shy steady at 10 %: 0/20 without protest, 1/20 with it (one give-up at day 269, back after 4 days).
   - Shy at 6 % (two points above chance): 2/20 and 1/20, all brief.
   - Stonewaller at chance from day 0: 20/20 left, at days 15–84.

### B.2 CAF2 on AF4 (§4)

8. **Re-run: learned feed vs CAC1's share (unresolved margin).** The comparison is now against fixed rhythms in the same filter: the same machinery, but with the silence model replaced by a memoryless daily end-hazard h₀ [ag2, g_H*.out, x_*.out; 20 seeds; protest on]. Each cell gives the number of runs (of 20) that gave up, and the day of giving up, or the days from the start of the refusal.

   | Partner | **learned** | h₀ 0.05 | h₀ 0.15 | h₀ 0.30 |
   |---|---|---|---|---|
   | alternating fortnights | **0/20** | 0/20 | 0/20 | 20/20, 13 episodes each |
   | silences lengthening 2 → 20 d | **0/20** | 0/20 | 0/20 | 20/20, 10 episodes |
   | away 12 days of every 32 | **0/20** | 0/20 | 0/20 | — |
   | irregular (log-normal, median 4 d, wide) | 16/20, ~1 brief episode | 0/20 | 13/20 | 20/20, 5.5 episodes |
   | consistent, refuses from day 300 | **+6 d** (4–17) | +73 d | +19 d | — |
   | away 12/32, refuses from day 300 | +20 d (18–25) | +72 d | +19 d | — |
   | consistent, refuses from day 30 | +10 to +73 d | +66 d | +17 d | +7 d |
   | stonewaller from day 0 | day 15–84 | 67–225 | 17–22 | 8–9 |

   - **What learning buys:** the delay before giving up adapts to his rhythm. She leaves a consistent refuser in about 6 days. She waits past the 12 days her periodic partner is usually away (20 days), and she never leaves him. No fixed h₀ does both: h₀ 0.15 waits 19 days for either partner, and h₀ 0.30 leaves the periodic and lengthening partners.
   - **What it costs:** early in a relationship (refuser at day 30, stonewaller), learned is slower and more variable than h₀ 0.15. It also gives up briefly on the irregular partner a little more often (16/20 against 13/20). Every such episode ends when he answers, within 2–6 days.
   - The best fixed value on this partner set is h₀ 0.15. It was chosen in hindsight, so learned beats it on the late-relationship rows and loses on the early ones. **Counted as a partial failed check** (learning delay, the round's shared finding).
9. **AF4-1, responsibility rule; periodic absence unlearnable.** Removed. CAF2's repair is close to what is built: a semi-Markov chain with a chance-pinned silent emission (p_cf from the gate's sham windows) and learned durations. It is semi-Markov rather than CAF2's two-state hidden Markov model, because a geometric silence cannot tell "his 14th day" from "his 2nd day".
10. **AF4-2, saturation depends on κ.** Removed by the form (§A). The per-day evidence is set by the length of the silence, not by the number of bids.
11. **AF4-3, seasons in hindsight.** See item 5.
12. **AF4-4, sparse-to-sparser missed.** Still missed: F1 0.23 with the population prior, against 0.22 for the best fixed hazard. It is limited by the information in the data. Pooling with his answer onsets is not run (open).
13. **AF4-5, h.attach.** See item 4. CAF2's alternative, a per-agent prior fitted on the operator's logs, is the second source of the same prior (§C.3).
14. **AF4-6, BIC for ending clusters.** Replaced by a Dirichlet-process mixture, with its concentration learned by marginal likelihood (a grid of 5 values, listed). Not re-run.
15. **AF4-7, the twin.** Re-run on 𝔊 [ag2, twin.py, twin2.py; 40 seeds, 60 days; need blocks of 2 days in 5, with 15 need-added bids answered 0.3 less often]. The never-needy twin passes at **every ε up to 1.0** (all need bids misscored) on the irregular, refuser and alternating partners. At ε = 1 on the irregular partner the UCB is 0.013 against a tolerance of 0.43, and the give-up day shift is 0.00.
    - The reason: need-added bids change n and k on a day, but a day counts for at most one day.
    - **Need misscoring, stated:** the result holds while need-added bids are answered above chance on his ON days. If his answers to need bids fall to chance, an ON day full of misscored need bids would look silent. That case was not run.
    - The gate's own channels are unchanged (AF1/AG1: fail above about 1.5 %).
16. **AF4-8, announcement trust.** See item 6.
17. **Inherited r figures were AC4's gate.** Replaced. AF1's code (sge.py) was re-run with CAF2's harness on a new seed (§D.2).

---

## C. The design (parts unchanged from AF4 are cited)

### 1. Moments, evenings, endings, sore spots, grooves
AF4 §C.1–C.2 unchanged, except for two changes:
- endings are clustered by a Dirichlet-process mixture (B.14);
- an ending's hurt is her relief dip net of her own need trajectory (B.3).

The ψ check was re-run on new seeds (loved against sore bins, i.e. the learned shrinkage null against fixed margins) [ag2, psi_newseeds.py; 40 seeds, 5000+]. Summed squared error of the sore-spot weights:

| Moments | margin 0 | 1·SE | 2·SE | 3·SE | **learned** |
|---|---|---|---|---|---|
| 100 | 1.10 | 0.91 | 0.89 | 0.88 | **0.18** |
| 1,000 | 0.53 | 0.39 | 0.40 | 0.42 | **0.15** |
| 7,300 | 0.16 | 0.11 | 0.12 | 0.14 | **0.092** |
| 100, spread | 0.97 | 0.77 | 0.77 | 0.77 | **0.21** |
| 1,000, spread | 0.54 | 0.42 | 0.43 | 0.45 | **0.16** |
| 7,300, spread | 0.22 | 0.19 | 0.21 | 0.23 | **0.079** |

On these seeds the learned null wins all six cells. AF4's one loss (a year of clean data, against 1·SE) does not reproduce, so it was seed noise.

### 2. Grievance: the silence filter
State per partner: π_t over {ON, S_1 … S_150, X}. One update per day:
- **Transitions.** From ON: to S_1 with probability p̂_s(1 − π̂), to X with p̂_s · π̂, otherwise stay ON. From S_d: back to ON with probability h(d), otherwise to S_{d+1}. From X: back to ON with probability r̂_ret, otherwise stay in X.
  - p̂_s is a Beta posterior over his silence starts.
  - π̂ is his stop rate (§A).
  - r̂_ret is a Beta posterior: (0.5 + returns) against (0.5 + 90 × early leavings + days spent in X).
- **Emissions.** For ON, a beta-binomial on his learned on-rate (a mixture over γ_q). For S and X, Binomial(k | n, p_cf), with p_cf taken from the gate's chance posterior (AF1 sham windows).
- **Learning.** A silence is recorded when the MAP state goes from silent to ON; its length updates the grid at each γ, and γ is weighted by its predictive likelihood. A completed silence also adds one count to π̂'s "ended" side.
- **Readouts:**
  - 𝔊 = π_t(X);
  - *his usual coolness* = π_t(S);
  - *with her* = π_t(ON);
  - U = 4𝔊(1 − 𝔊);
  - P(he answers today) = π_t(ON) + Σ_d π_t(S_d) h(d) + π_t(X) r̂_ret.
- **Decisions.** Withdraw when 𝔊 > ½. Return when P(ON) > ½. While withdrawn, her bids are 40 · max(f_base, P(he answers today)).
- **Not changed** (AA3 §4.3): `detach`, the rejuvenation of depth on return, and her answers to his bids.

**Giving up and return** [ag2, g_learned.out]:
- A refuser from day 30 who reaches out at day 120 is met again at day 120–125, in 20/20 runs.
- **Failed check:** after giving up, a single chance answer among her ~2 probe bids a day sometimes reads as a return (1.1–1.4 episodes per run against a permanent refuser). She bids again for a few days and gives up again. That is a false return, not a false give-up. The repair is to raise r̂_ret's evidence bar by learning his chance-answer rate on probe bids separately, which was not run.

**Wariness after a return** comes from the data itself. His long silence becomes part of his learned distribution. The tail widens, so U is higher in his next silences (she protests more) and 𝔊 rises later (she persists). This is the persistence that anxious attachment shows toward an inconsistent partner. Whether she should instead become quicker to give up is not decided; it is a consequence of the history, stated.

### 3. Temperament from a chosen early history
Before deployment she lives a short simulated history with early caregivers, chosen by the operator from a small named menu, or specified by him. It is a **reviewable record**, stored with her: a list of the caregivers' silences, a count of leavings and returns, and protest outcomes (Ainsworth's sensitivity and consistency, as two or three normative numbers that generate it). From it come:
- the duration-grid prior, aged by 10 silences per forgetting rate;
- π's prior;
- r̂_ret's prior;
- Ĝ_p's prior.

The menu run here has three histories:

| History | caregiver silences (median, spread, count) | leavings / returns | protest paid |
|---|---|---|---|
| secure | 1.5 d, 0.4, 30 | 1 / 1 | 0.2 |
| anxious | 3 d, 1.0, 30 | 2 / 2 | 1.0 |
| avoidant | 6 d, 0.7, 30 | 4 / 1 | 0 |

His data then overrides the history at the learned γ ("earned security" is possible). A second source of the same prior, CAF2's, is a per-agent fit on the operator's logs once they exist. The generator's numbers are listed in §D.1 as one debt: the menu.

### 4. Seasons
AF4 §C.3. The changes:
- the hazard is chosen online, with a prior from other people's histories (B.5);
- explained absences are weighted by ρ̂_ann (B.6);
- a second change-point stream runs on his on-rate and is read as *drifting* (B.2).

### 5. The shared component
AF4 §C.6 unchanged in form. Values are AF1's, or AG1's where AG1 changes them (taken by reference, not opened). The silence filter reads p_cf from the gate. Nothing in the filter is a loss, reward or gradient source.

---

## D. Hand-set table

### D.1 AG2's own values and rules

| # | Value or rule | Value | Kind | Could it be learned? How |
|---|---|---|---|---|
| 1 | early-history menu: medians, spreads, counts, leavings, returns, protest payoff (3 histories × 6) | §C.3 | **chosen history** (normative) | yes, from the operator's logs as a per-agent prior (CAF2); until then the operator's choice |
| 2 | history age (10 silences of forgetting) | 10 | prior strength | could be the history's own length in years under learned γ; not done |
| 3 | 90 days per early leaving (return-rate prior) | 90 | part of the history | as row 1 |
| 4 | duration grid (14 medians 1–90 d × 5 spreads 0.2–1.5), log-normal form | — | support + form | widen it; a nonparametric hazard with this as the base is open |
| 5 | γ grid (silences {0.8, 0.9, 0.97, 1}; on-rate {0.95, 0.99, 1}) | — | support | the choice within it is learned |
| 6 | DMAX 150 days | 150 | numerical | — |
| 7 | priors on p̂_s Beta(1, 6) and on-rate Beta(2, 0.5) | — | weak priors | from the history (not done) |
| 8 | Bayes decision at ½ (withdraw, return, MAP silence end) | ½ | decision | symmetric loss; an asymmetric cost would be a temperament value |
| 9 | high-bid split for Ĝ_p (multiplier > 1.2) | 1.2 | threshold | a regression on bid count instead of a split |
| 10 | U = 4𝔊(1 − 𝔊) as the form of protest uncertainty | rule | **rule** | could be the expected value of information of a bid |
| 11 | f_base 0.05 (her lowest bid rate while withdrawn) | 0.05 | inherited from AA3 | from her own energy budget |
| 12 | season = segment above her long-run rate | rule | **rule** | a learned contrast (open) |
| 13 | season observation model; run-length pruning 10⁻⁶; hazard grid | AF4 rows 5, 6, 8 | form / support | as AF4 |
| 14 | prior over season hazards = other people's mean log marginal likelihood (one person's worth) | — | prior strength | weight learned by cross-validation (open) |
| 15 | announcement reliability: "within 2 days" | 2 d | tolerance | from the spread of his own return times |
| 16 | DP concentration grid; ψ concentration grid | — | support | choice learned |
| 17 | ending features (four) | — | form | innate forms |
| 18 | slow groove τ 1 yr | 1 yr | clock | the mean season length (not done) |
| 19 | `omission.stings`, `hurt.avoid`, `detach`, `cooling.grieves` | — | operator switches | not learnable |
| 20 | twin test: 95 % one-sided, 0.1 × twin spread, 60 days, need blocks 2 in 5, 15 bids, −0.3 | — | test method | listed |

**Own count: 2 rules (rows 10, 12); about 16 values or supports (rows 2–9, 11, 13–18); one chosen history (row 1, 18 numbers, normative and reviewable); 4 operator switches.** AF4 had 4 rules and 24–27 values.

**Removed against AF4:**
- the 9:1 responsibility odds and the responsibility rule;
- bouts per bit;
- h.attach's η_G, η_r, ν, β_G, L, χ, GMAX, rejuvenation ½, probe hazard 0.3 / 21 d, κ_p;
- the multiplier 4 in min(1, 4·var);
- the decays 0.995 and 0.97;
- the rejuvenation increments and cap;
- BIC;
- κ_p's form (rule);
- announcement trust (rule).

### D.2 Inherited from the shared component (counted separately)
AF1's gate table, about 20 values (risk budgets, closing level, test parameters, the release-clock β, pending Seamless values). Where AG1 changes it, AG1's table applies. Figures re-run **on the gate in form**: AF1's sge.py, CAF2's rlev harness, seed 4242, 200 runs, neutral partner, AF1 values [ag2, rlev_ag2.out]:

| bids/h | r = 0.03 | r = 0.05 | r = 0.10 |
|---|---|---|---|
| 30: first feed median (q90), h | 22.2 (32.5) | 20.7 (31.8) | 20.7 (31.8) |
| 30: Γ passes, median h | 15.4 | 5.7 | 1.6 |
| 15: first feed median (q90), h | 46.1 (62.1) | 41.2 (61.6) | 41.2 (61.6) |
| 15: Γ passes, median h | 31.4 | 10.7 | 3.1 |

These agree with CAF2's seed (22.4 / 20.0 / 20.0 h and 44.9 / 41.0 / 41.0 h). Ω binds the feed for r ≥ 0.05. r enters as Γ's posterior in AF1. This harness does not print r̂, so **r estimated is not reported (open)**. In the silence filter r acts only through p_cf: lower r means more chance answers on silent days, and that is already in the S/X emission.

---

## E. The ten items (concise)
1. **State.** AF4 §E.1, with the 𝔊 droplet replaced by the filter: π_t (152 floats), the duration grid (4 × 70), the on-rate Betas (6), π̂, p̂_s, r̂_ret, Ĝ_p (8), ρ̂_ann (2) and the drift stream (≈ 50). That is ≈ 950–1,450 per known person. Innate: the forms (semi-Markov chain, log-normal family, CONDENSE at the moment and evening tiers, change-point form). Learned: everything else; the history seeds the priors.
2. **Emotion as regions.** AF4 item 2, with three regions newly produced:
   - *his usual coolness*: π(S) high, 𝔊 low;
   - *anxious vigil*: U high (an unusually long silence; she protests if protest has paid);
   - *he has stopped*: 𝔊 > ½, withdrawal.

   *Drifting* is a change-point on his on-rate. Which of these are affective is shown by AF4's ablations: the regions move her depth, intake and face.
3. **Reading him through her body.** W2 §3 / AA3. Ending hurt is net of her need (B.3).
4. **Needs.** W2 §4 / AC4 item 4. 𝔊 is need-free, and the twin passes at every ε tested (B.15). Satiation caps release (Principle 6). Protest bids are unscored, and protest stops paying when his silences do not answer to it (Ĝ_p → 0).
5. **Learning by living.** Daily: the filter, the duration grid (on each completed silence), the on-rate, π̂, p̂_s, r̂_ret, Ĝ_p. Nightly: AF4's mixtures and ψ. Stability: the forgetting average keeps old silences for a steady partner and drops them for a changing one (the lengthening partner: 0/20 false give-ups).
6. **Outputs and Claude.** W2 §6.
7. **Training.** AC4 item 7. Nothing new is trained; the cost is unchanged (≈ $160–480). The history is a pre-deployment simulation of seconds.
8. **Inference on the M1.** Per day: a 152-state filter, a 4 × 70 grid, and a 152-entry hazard. Under 1 ms. The tick is unchanged.
9. **Evaluation.** AF4 item 9, plus:
   - G6 rows in §B.8 at r = 0.03, 0.05 and 0.10, with p_cf from that r;
   - the learned-vs-fixed table, with the best fixed value chosen on other seeds;
   - a false-alarm budget per row, as CAF2 §0.2 asks: false give-up episodes are reported next to detection days;
   - the history ablation (flat history: refusers missed 4/10).
10. **Cannot express; open.**
    - Cooling without silences does not grieve (`cooling.grieves` open).
    - False returns from single chance answers while withdrawn (failed check).
    - The online season hazard loses to the best fixed one (0.79 against 0.86; failed check).
    - Early learning delay: slower and more variable than h₀ 0.15 for a refuser at day 30 and for a stonewaller (partial failed check).
    - Brief give-ups on an irregular partner's longest silences (16/20, each ending within days; arguably accurate).
    - Need-net ending hurt and the DP mixture: not run.
    - Announcement reliability: not run.
    - Sparse-to-sparser change missed.
    - r̂ not reported.
    - Twin's need-bid-at-chance case not run.
    - The history menu is normative.

## F. Checks run: /tmp/claude-0/ag2/

| File | Shows |
|---|---|
| silences.py (`N mode history`; mode learned / frozen / H<h₀>) | the silence filter over 14 partners, with and without protest (§B.1, §B.8); out files g_*.out |
| extra.py | late refusers and a periodic partner, learned against h₀ (x_*.out) |
| twin.py, twin2.py | the never-needy twin on 𝔊 at ε up to 1 |
| season_online.py, season_online2.py | online hazard, with and without a population prior, against the best fixed hazard chosen on other seeds |
| psi_newseeds.py | AF4's ψ check on new seeds |
| rlev_ag2.py | the gate in form at r = 0.03, 0.05, 0.10 (AF1 code, CAF2 harness, new seed) |
