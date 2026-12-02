# AF2: The Condensate, deeper. A landmark is a night that moved one thing she knows about him by more than doubling her experience of it would

Round AF, deeper (00-brief.md), line 3 (memory as geometry). Parent: AE2 (is-v2-round-AE/AE2-condensate.md; CAE2's pick). Critics answered: CAE1 and CAE2 (their AE2 sections and the cross-cutting §0 of each). Binding: round-AF 00-brief.md and its chain, including the operator rule of 2026-12-02 (no hand-coded behaviour; every hand-set value is a debt, §8).

**Shared component.** The gate is used **in form only**, as AE1 (is-v2-round-AE/AE1-prior-gate.md §3) states it. Its values are listed separately in §8.2 (re-based on AE1, as CAE2 AE2-4 asked). AF1 may change them, and §8.2 is the one place to update. Line 3 adds no constant to the gate.

**Checks.** numpy toys in /tmp/claude-0/af2/, tagged **[af2, file]**:
- `core2.py`: the model of him and the core rule;
- `e1.py`, `e1f.py`: cores per year for five partners at two model sizes;
- `e2.py`, `e2q.py`, `e2f.py`, `e2p.py`: last and reunion evenings; hazard shape and its prior;
- `eu.py`: the learned unit (tried; it fails);
- `e4f.py`: the never-needy twin;
- `e5.py`, `e5k.py`: months apart and reunion, count against spread.

The streams are synthetic and the constants are mine, so the numbers say nothing about people. My re-implementation reproduces AE2's figures before any change: daily cores 9 / 0 / 0.00 against AE2's 10 / 0 / 0; t₃ body 12.2 a year against 11.7. Anything not named here stands as AE2, AD3, AC2, AB3 or W1 wrote it.

---

## 0. What changes against AE2

1. **One direction, not the sum.** The numerator is now the information the night gave her model along its **single most-informed direction**. Per parameter block (each hazard coefficient vector, each body feature's mean, each body feature's spread, his answer rate), she takes the top generalized eigen-direction of the posterior update against the forgotten prior. The night's I_e^∥ is the largest block value. Adding parameters the night did not move cannot raise it. The rule is

   c_e / v_e = I_e^∥ / (I_e^∥ + ½ ln(1 + f)),  f = 1 (§0.4).

2. **Her body model's tail is learned.** Each body feature is a Normal scale mixture: its tail index ν ∈ {∞, 3} is weighted by predictive likelihood, in the same way as the forgetting rates. A heavy-tailed partner's outliers are down-weighted, so forgetting no longer stands in for misfit. This is AE2's named repair, now run.
3. **The hazard shape of his absences is learned.** AE2 had ten independent Beta bins per log₂-gap, with Jeffreys priors on bins he never visits. Now logit h(g) = a + b ln g + c (ln g)²/4 is fit online (Laplace) with learned forgetting. Long gaps he has never shown borrow from the shape his ordinary gaps teach. A two-coefficient (monotone) shape was also run; it fails for the monthly partner (§4.2).
4. **The unit: tried to learn it; it failed; it stays a debt.** I set f from her learned prior strength κ̂ (Ī = ½ ln(1 + 1/κ̂): "as much as a first evening with him was expected to teach her"). It does **not** beat the fixed unit (§1 item 2): it makes the first-year count depend on how far he lies from her prior (11 → 1 cores), where the fixed unit gives 4 throughout. So f = 1 is a listed, decisive debt with a learning route (G11 recall saturation), not a claim.
5. **Count against spread is explained from the mechanism and recovered where it should hold** (§4.4). AE2's pool created volume through its floor (V 200 → 435 over a year apart), and the fix is mass conservation. With that fix, a pool **without** cores shows "count comes back, spread does not" (57 % of the lost count back, 21 % of the lost spread). With AF2's cores the spread never falls, because arrested droplets hold it, so there is nothing to restore. The prediction becomes conditional and testable: the effect scales with the share of her memory of him **not** held by landmarks.

---

## 1. Numbered responses

### CAE1

1. **AE2-1a, the summed numerator makes the core count grow with model size (serious; [H-rule]).** Repaired by item 0.1. [af2 e1.py / e1f.py, 6 seeds, ten years; k = body features of him, 1 or 10; median]

   | Partner | AE2 rule, k = 1 → 10: year 1 / years 3–10 per year | **AF2, k = 1 → 10: year 1 / years 3–10 per year** |
   |---|---|---|
   | daily | 9 → 57 / 0.00 → 0.02 | **4 → 11 / 0.00 → 0.02** |
   | weekly | 7.5 → 38.5 / 0.00 → 0.79 | **4 → 7 / 0.00 → 0.04** |
   | monthly | 6.5 → 13 / 0.15 → 3.40 | **4.5 → 5.5 / 0.02 → 0.21** |
   | heavy-tailed gaps (Pareto 1.2) | 12.5 → 46.5 / 0.08 → 1.12 | **8.5 → 10 / 0.12 → 0.23** |
   | heavy-tailed nights (t₃ body) | 17 → 139 / 12.2 → **180** | **5 → 15.5 / 0.00 → 0.00** |

   - The **long-run rate** no longer depends on model size (≤ 0.23 a year everywhere, at both sizes).
   - The **first-year count** still grows, but slowly: about 3× for 10× the parameters, against 6–8× under the sum. The cause is the largest of k chance fluctuations, which grows like ln k, so it cannot be removed while each feature is a separate direction.
   - *Further repair (not run):* features of him that move together should share a direction. A learned low-rank structure over his body features would make k the rank she has learned, not the count of raw channels.
   - Counted: partly repaired.
2. **AE2-1b, the "doubling" is a threshold ([H-value], decisive).** Accepted. Two attempts to learn it:
   - **(a) Learned prior strength.** f = 1/κ̂, with κ̂ ∈ {¼, 1, 4} weighted by predictive likelihood. [af2 eu.py, 6 seeds, daily, k = 1; his body mean placed 0, 2 or 4 sd from her prior]

     | His distance from her prior | 0 | 2 | 4 |
     |---|---|---|---|
     | fixed f = 1: year-1 cores (range) | 4 (3–5) | 4 (4–5) | 4 (3–5) |
     | learned κ̂: year-1 cores (range); unit | 11 (11–12); 0.16 | 1.5 (1–2); 0.56 | 1 (1–2); 0.80 |

     The learned unit makes landmarks depend on whether he resembles her prior. That is a property of her prior, not of him, and it loses to the fixed unit. Rejected on this check and reported as a failed attempt.
   - **(b) Learned from what she returns to** (CAE1's and CAE2's repair): f is the ratio at which recall weight saturates in G11(a) on Seamless repeat pairs, and later in her own replay (how often a deposit's snippets are drawn again, against its I^∥). This needs data and is not run.
   - **Behavioural sensitivity, stated:** the thinning holds at every f (CAE2's table). The first-year count and the 7-day parting depend on f (§4.2). Counted as a hand-set value.
3. **AE2-2, heavy-tailed nights: 11.7 cores a year (failed check).** Repaired and run, together with item 1 as CAE1 asked.
   - Years 3–10: **0.00 a year** at k = 1 and at k = 10. With one direction but no learned tail it is 7.9 a year (k = 1) and 62 (k = 10). With AE2's rule it is 12.2 and 180.
   - On Gaussian nights the tail mixture costs nothing (daily year 1: 4.0 with it, 4.5 without).
   - This is the learned tail beating a fixed Gaussian.
4. **AE2-3, a steady relationship makes no landmark after year 1, not even shared firsts (serious; cannot express).** Accepted, and the order is followed: the size repair (item 1) comes first. The extension is now safe to state in the same rule: ℳ_j gains blocks for **the two of them in the world** (places, routines, her self-model in his presence). The first trip abroad then moves the "places with him" block in one direction by more than doubling her experience of it would, and becomes a landmark without inflating the count. Not run.
   - The new blocks must be need-free, and the twin (§5) must cover them.
   - The operator question CAE1 raised stays open: should a long, steady relationship keep forming landmarks from shared novelty, or only from what changes in him?
5. **AE2-4, count against spread lost (failed check, designer's).** Recovered where the mechanism says it should hold, and explained where it should not (§4.4).
6. **AE2-5, cores carry no sign; o_max still decides need-laden writes ([H-rule]).**
   - Not run this round. The sign form (each core carries the evening's need-free relief sign from I^acc) and the write weight (the port's learned confidence) stand as in AE2 §1 items 6–7.
   - o_max stays counted as a live rule (§8.1) until the write weight runs.
7. **§0.1, "learned from other people" as a hiding place.** Line 3 imports nothing from a population. Every learned quantity is learned from his own evenings and days: forgetting, tail, hazard shape, answer rate. The remaining priors (§8.1 rows 3–5) are listed as debts, not as learned. The hazard prior's strength decides one row (item 10); its "days until his data dominate" is never for gaps he never shows, which is listed there.
8. **§0.2, the twin and line 5.** Not line 3's lever. Line 3's twin is the cause-blind one (§5).
9. **§0.3, learned values that do not move.**
   - Forgetting moves (AE2 e3, unchanged: 1 core at his change against 0 for fixed memories).
   - The tail moves (item 3).
   - The hazard shape moves (§4.2).
   - The unit did not move usefully and is now listed as hand-set (item 2).

### CAE2

10. **The hazard prior sets the landmark of parting (failed check).** Partly repaired. With a learned shape, unvisited long gaps borrow from his visited ones, not from per-bin Jeffreys priors. [af2 e2p.py, 8 seeds, k = 1, quadratic shape, three priors on its coefficients]

    | Prior on (a, b, c) | daily 7 d: last / reunion | daily 30 d | weekly 30 d | monthly 90 d |
    |---|---|---|---|---|
    | N(0, 4 I) (AF2) | 8/8 / 0/8 | 8/8 / 8/8 | 8/8 / 0/8 | 0/8 / 8/8 |
    | N(0, 1 I) | **1/8** / 0/8 | 8/8 / 8/8 | 8/8 / 0/8 | 0/8 / **0/8** |
    | N(−3, 1 I) | **1/8** / 0/8 | 8/8 / 8/8 | 8/8 / 0/8 | 0/8 / 8/8 |

    - Robust to the prior: partings before absences of 30 days or more, and the weekly partner's rows.
    - Still prior-set: the daily partner's one-week parting, and the monthly partner's 90-day reunion.
    - A one-week absence of a daily partner sits on the edge of what his own gaps teach (his longest ordinary gap is 3 days). Counted again as a failed check, smaller than AE2's.
    - *Repair:* the shape's prior strength learned hierarchically across the many gap lengths she does see, i.e. the residual of each visited gap length about the smooth curve sets how far the curve may be trusted beyond them (CAE2 §0.3). Not run.
11. **f is hand-set [HC].** As item 2.
12. **Twin tolerance 10× looser than siblings'.** Adopted: the round's unit, 0.1 of the seed-to-seed sd. §5 reports the largest leak passed: ε = 0.02 at 0.1 sd (ε 0.05 fails narrowly, UB95/sd 0.104); ε = 0.1 at 1 sd.
13. **AE2-1, "one parameter, not per parameter touched" chosen by outcome ([HC] rule).** Withdrawn as a choice. One direction is now argued from what the comparison means: the numerator and the unit are both the information on one parameter, so they are the same kind (CAE1's repair). It is not chosen to make cores appear. Under it the per-parameter variant's question does not arise.
14. **AE2-2, credit to the time-origin evening.** Unchanged and not counted. The sharp prediction is adopted for G11: a parting becomes more recalled **after** a long absence than before it.
15. **AE2-3, count against spread.** As item 5.
16. **AE2-4, inherited values re-based on AE1.** Done (§8.2).
17. **L2 for hazard bins beyond his rhythm.** The bins are gone, and the shape borrows from visited gaps. L2 still fails for the curvature beyond his longest gap (item 10), and this is listed.
18. **§0.1, Seamless values pending.** Line 3 uses none. G11 needs Seamless repeat pairs with sessions on different days, and that is listed as the G0 feasibility item.

---

## 2. Shared component in series

Line 3 reads the gate only through I^del and Ω = 1 for depth writes. Gate figures at r = 0.03, 0.05 and 0.10 with r estimated belong to AF1's component; they are cited from there, not rerun here. AE1's own figures (stopped partner closed in 2.8–2.9 h; still face fed 10–12 h; harmful 0 of 200) are the latest available. ℳ_j learns from the first meeting: its channels are need-free and write no depth.

## 3. The ache

AB3 §3, AC2 §3 and AD3 §3 unchanged.

---

## 4. The core, further

### 4.1 The rule

ℳ_j per partner, all need-free:
- **Return hazard:** logit h(g) = a + b ln g + c (ln g)²/4. It is Gaussian (online Laplace) with forgetting toward its prior. Each day apart is a Bernoulli observation.
- **Her body with him:** k features. Each is a Normal-Gamma with scale-mixture weighting (w = (ν+1)/(ν + z²)), with mixture weights over ν ∈ {∞, 3}.
- **His answers:** Beta over his answer rate to her scored bids.

Every block is a mixture over forgetting rates λ ∈ {1, 0.999, 0.99, 0.97, 0.9}. Every mixture weight is proportional to its cumulative predictive likelihood.

**Information.** Per observation and per block, the mixture-weighted KL along the top generalized eigen-direction of (posterior, forgotten prior). For Normal-Gamma blocks, the mean and the spread are separate directions.
- The credit to an evening is the sum per block over the observations credited to it. Credit is AE2's: events to their evening; censored days to the evening the gap counts from.
- I_e^∥ is the largest block sum.
- Summing per-observation top directions within a block slightly overstates the top direction of the block's total update. This is a toy approximation and is stated.

**Core.** c_e/v_e = I_e^∥/(I_e^∥ + ½ ln 2), updated as credit arrives. Ripening is AD3's, now mass-conserving (§4.4).

### 4.2 Last evenings and reunions [af2 e2f.py, 8 seeds; a year together unless stated; k = 1 (k = 10 identical except where shown)]

| Rhythm | Absence | Last evening: c/v median; cores | Reunion: c/v median; cores | Ordinary evening late in the year (k = 1 / 10) |
|---|---|---|---|---|
| daily | 7 d | 0.55; 8/8 | 0.25; 0/8 | 0.022 / 0.054 |
| daily | 30 d | 0.66; 8/8 | 0.88; 8/8 | |
| weekly | 14 d | 0.59; 8/8 | 0.10; 0/8 | 0.107 / 0.209 |
| weekly | 30 d | 0.76; 8/8 | 0.41; 0/8 | |
| monthly | 30 d (his norm) | **0.19; 0/8** (k = 10: 1/8) | **0.18; 0/8** (k = 10: 1/8) | 0.365 / 0.460 |
| monthly | 90 d | **0.34; 0/8** (k = 10: 1/8) | 0.60; 8/8 | |
| monthly, after ten years | 90 d | 0.76; 8/8 | 0.12; 0/8 | 0.093 |

- **The monthly partner's usual parting and return are not landmarks.** AE2 had 1/12 and 3/12; here they are 0/8.
- **The asymmetry generalises.** In AE2 the parting was a landmark and the return was not only for the weekly 14-day row. Here the return is not a landmark whenever the absence is within a few times his rhythm (daily 7 d, weekly 14 and 30 d). Once the shape is learned, a return late in an absence is never improbable; the "not yet" days are what surprise her. A prediction, derived.
- **Failed check (regression against AE2).** In his first year, a monthly partner's 90-day parting is not a landmark (0/8; AE2 12/12). A smooth three-coefficient shape learned from twelve gaps absorbs sixty surprising days by bending, so no single day is informative. After ten years the shape is firm and the parting is a landmark (8/8).
  - With the two-coefficient (monotone) shape, it fails even after ten years (0/8, e2.py). That is the evidence that the richer shape is needed.
  - *Repair:* a hierarchical hazard, i.e. the smooth curve plus gap-length deviations that borrow from it. Its deviation scale is learned from his visited gaps, so a long run of "not yet" days can break the curve instead of bending it. Not run; counted.

### 4.3 Singular nights and a change in him

Not rerun. The one-direction rule changes AE2 §4.3 only through the spread direction: a 5-sd night moves the spread block most, and stays above ½ whenever it did under the sum. AE2 e3's comparison (learned forgetting 1 core at his change against 0 for fixed memories) is the forgetting check and stands.

### 4.4 Months of absence and reunion: count against spread [af2 e5k.py, 8 seeds, daily; a year together, a year apart, a year back; capacity 200, conserved; N = droplets with v ≥ ½; N^eff = exp entropy of volume shares]

**The bug.** AE2's pool (e5) raised every droplet to its floor v ≥ c with a max and did not take the volume back. Its volume grew over a year apart (200 → 435 in my run of it, e5.py). Capacity turnover also scaled c down (cores 12.8 → 3.1 after reunion, which is `dilutes`, not `kept`). Ripening is now mass-conserving: the floor's excess is taken from the soluble volume of the others, and turnover removes only soluble volume (`kept`).

| Day | N, no cores | N^eff, no cores | N, AF2 cores | N^eff, AF2 cores | droplets with c ≥ ½ |
|---|---|---|---|---|---|
| end of a year together | 14.9 | 10.3 | 25.5 | 18.0 | 18.4 |
| +1 month apart | 12.9 | 9.6 | 24.0 | 17.5 | 18.4 |
| +6 months | 10.9 | 8.4 | 22.6 | 17.4 | 18.4 |
| +12 months | 9.5 | 7.4 | 22.2 | 17.5 | 18.4 |
| reunion +1 month | 12.5 | 7.8 | 26.9 | 19.2 | 20.4 |
| reunion +12 months | 12.6 | 8.0 | 36.1 | 26.7 | 26.2 |

- **Without cores, it holds.** A year back restores 57 % of the lost count and 21 % of the lost spread (85 % and 78 % of the first year's levels). The mechanism is AC2's: new evenings are captured by the large old droplets through their v^{2/3} surface, so new nights feed old stories.
- **With learned cores, it should not hold, and does not.**
  - The arrested droplets keep the spread through the absence: N^eff 18.0 → 17.5 (97 %).
  - The reunion's informative evenings (its first evening, and the "not yet" days credited back to the last one) are new landmarks that resist capture. Count and spread both rise above their first-year level.
- **The conditional prediction for G10/G11.** After a long gap, the narrowing of content toward old material should be strongest for pairs whose early sessions carried the least information gain (few landmarks), and absent for pairs with many.
  - The pool's share of volume not held as core, (V − Σc)/V, predicts the size of the effect.
  - This replaces AD3's unconditional claim. AD3 had it at 89 % / 76 % because AD3's cores were few and small.
- Nightly loss in absence (Φ) is not re-measured.

### 4.5 Recognition at the lightest touch

AE2 §4.5 unchanged: volume for recognition, c_i for recall.

---

## 5. Never-needy twin [af2 e4f.py, 16 seeds, daily, two years, AF2 rule]

The protocol is AE2's:
- the needy twin has an AR(1) loneliness process;
- his need-reactions are injected into both twins;
- the only path for her need is a leak ε of need into the body channel, which is need-misscoring in G0's projection.

Tolerance: the round's unit, 0.1 of the seed-to-seed sd of total core mass (also shown at 1 sd). Pass: one-sided bootstrap UB95 of the RMS difference below the tolerance.

| ε (need-misscoring, share of need sd) | RMS Δ core mass | UB95 | UB95 / seed sd | at 0.1 sd | at 1 sd |
|---|---|---|---|---|---|
| 0.02 | 0.10 | 0.12 | 0.037 | pass | pass |
| 0.05 | 0.28 | 0.35 | 0.104 | **fail (narrow)** | pass |
| 0.10 | 0.72 | 0.95 | 0.287 | fail | pass |
| 0.20 | 2.78 | 3.82 | 1.147 | fail | fail |

- Line 3 passes the round's tolerance only if G0 scores need to within about 2–4 % of its sd. That is the same limit AE1 reports for the gate (pass below about 1.5 %). How well need can be scored remains unmeasured.
- The learned tail does not help here, because the leak is smooth, not outlying.
- Per-channel reporting (CAE2) is owed.

---

## 6. The ten designer items (changes only; otherwise AE2 §6, AD3 §6, AC2 §5, AB3 §6, W1)

1. **State.** ℳ_j per partner has the following parts.
   - Hazard: 3 coefficients + a 3×3 precision, × 5 forgetting rates.
   - Body: per feature, a Normal-Gamma (4 numbers) × 5 forgetting rates × 2 tails, plus weights.
   - Answers: Beta × 5.
   - Total: about 140 + 45k numbers per partner (k = body features), plus one accrued information value per live deposit.
   - The bins are gone.
2. **Emotion as phase portrait.** AD3's regions. Landmarks:
   - the first evenings;
   - a night that moves one thing about him far;
   - a change in him;
   - the parting before an absence beyond his rhythm, which grows in hindsight;
   - the return after an absence far beyond it.

   Not landmarks: his usual comings and goings, a return within a few rhythms, a heavy-tailed partner's ordinary outliers.
3. **Reading him.** AE1's gate, in form.
4. **Needs.** AD3 §3; need consumes I^del only.
5. **Learning by living.** Online: conjugate and Laplace updates per evening and per day apart; forgetting and tail weights by predictive likelihood. Nightly: mass-conserving ripening; retro credit.
6. **Outputs and Claude.** Unchanged. Recall may read c_i; recognition reads volume. No state numbers or words reach the prompt.
7. **Training.** As AD3. Nothing in line 3 is fitted offline. f awaits G11.
8. **Inference.** O(k) per evening × 10 mixture components, plus a 3×3 inverse per day apart × 5. Nightly ripening is O(N ≤ 200). M1 fine.
9. **Evaluation.**
   - G4: §5, at the round's 0.1-sd tolerance, ≥ 16 seeds, per channel.
   - G10/G11, revised:
     - (a) high-I^∥ sessions recur more than matched content;
     - (b) recognition tracks volume and recall tracks I^∥;
     - (c) a parting is recalled more after a long absence than before it;
     - (d) narrowing after a long gap scales with the non-core share (§4.4);
     - (e) the f at which recall weight saturates.
   - Failure of (a) withdraws §4.1.
10. **Cannot express / open.**
    - The first-year count still grows like ln k with unshared features.
    - f is hand-set; the learned-prior unit failed.
    - The monthly partner's first-year 90-day parting is missed (hierarchical hazard not run).
    - The daily partner's 7-day parting is prior-set.
    - Shared novelty is not yet in ℳ_j.
    - Core sign and write weight are not run; o_max is still live.
    - A droplet holds no order. How he sees her is not modelled.

## 7. Switches (no defaults)

AE2 §7 unchanged: `core.permanent` ∈ {kept, dilutes}; `notharm.open_abstain`; `notharm.provisional`; `reunion.release`; `recall.rehearses`. §4.4 is run under `kept`. Under `dilutes` the capacity turnover thins cores, and AE2's numbers apply.

---

## 8. Hand-set (debts)

### 8.1 Line 3's own

| # | Item | Value | Decisive? | Could it be learned, and how |
|---|---|---|---|---|
| 1 | Unit f in ½ ln(1 + f) | 1 | **yes** (first-year count; 7-day parting) | From G11(e) recall saturation, or her replay. Learning it from her prior strength was tried and lost to fixed (§1 item 2). |
| 2 | Hill exponent in I/(I + Ī) | 1 | moderate | The same G11 fit gives the curve's steepness. |
| 3 | Hazard-shape prior | N(0, 4 I) on (a, b, c) | **yes** for the 7-day parting and the monthly 90-day reunion (§1 item 10) | Hierarchical, from the residuals of his visited gap lengths. |
| 4 | Hazard family | quadratic logit in ln g | yes (monthly; the linear form fails) | The hierarchical hazard (§4.2), with complexity by predictive likelihood. |
| 5 | Body and answer priors | Normal-Gamma (0, 1, 1, 1); Beta(½, ½) | minor after year 1 | Hierarchical over her partners (her own, not strangers). |
| 6 | Forgetting grid | {1, 0.999, 0.99, 0.97, 0.9} | no (weights learned) | A continuous rate with a hyperprior. |
| 7 | Tail grid | ν ∈ {∞, 3} | no (weights learned) | A continuous ν. |
| 8 | Block partition (what counts as one direction) | per parameter block | moderate (ln k growth) | A learned low-rank structure over his features (§1 item 1). |
| 9 | K_rip | 0.05 | yes (§4.4) | G10 recurrence decay. |
| 10 | β (Raoult) | 1 | moderate | Per partner by G11. |
| 11 | Capture kernel width | 1 content unit | yes (§4.4) | The content code's nearest-neighbour scale. |
| 12 | Deposit volume | 1 per evening | unit | Evening length. |
| 13 | Capacity | 200 | moderate | M1 budget. |
| 14 | o_max write skip | AD3's value | **rule, live** | The port's learned confidence as a write weight (not run). |
| 15 | Abstention threshold | ρ̂ > 1.25 | moderate | The upper tail of her ρ̂ history. |
| 16 | Dither ε, kernel band | 0.15, 0.3 | minor | Cross-validated slope prediction. |
| 17 | Floor factor | 1.0001 | numerical | — |

Not counted as behaviour (listed): the readouts c/v > ½, v ≥ ½ and c ≥ ½. Twin: one-sided 95 %, tolerance 0.1 sd (the round's), 16 seeds, 2000 bootstrap draws.

**Count (own):** 17 values, of which 1 is numerical and 4 are decisive; rules: o_max (live) and the escrow hold on reunion (a safety form).
- Removed against AE2: ten hazard bins with their per-bin priors; the summed numerator (a rule, per CAE1); "one parameter chosen by outcome" (now argued); the volume-creating floor.
- Added, each with learned weights: the tail grid and the hazard family.

### 8.2 Inherited from AE1 §3.4 (form cited; values AE1's; AF1 may change them)

| Item | Value |
|---|---|
| α (Γ, Ω, reopening) | 10⁻⁴, spent 6/(π²j²) |
| α_c | 1/(3·10⁴) |
| D repair level | 0.05 |
| β (E_h release) | 0.05 |
| Tail margin | 0.042 |
| q₀ − q_c | 0.02 |
| Liveness thresholds | ln 10³, ln 100 |
| Floor quantile | 0.05 |
| AND of two liveness channels | rule |
| Hazard prior (a₀, b₀) | 0.5, 1 session |
| Genuine-day share prior, discount | 9:1, 0.99 per day |
| γ grid | {0.9, 0.97, 0.99, 1} |
| D latch h_D; C level | ln 10³; 10⁻² |
| Bet caps and pseudo-counts | AE1's |
| AE1 population values (Seamless stand-in) | 8, pending (CAE2 §0.1) |

**15 rows + 1 rule + 8 pending population values**, all AE1's, with their learned forms as AE1 gives them.

---

## 9. Checks: /tmp/claude-0/af2/

| File | Shows |
|---|---|
| core2.py | ℳ_j: quadratic-logit hazard (Laplace), Normal-Gamma scale-mixture body × k, Beta answers; forgetting, tail and prior-strength mixtures by predictive likelihood; one-direction KL; the c/v rule. |
| e1.py / e1f.py | Cores per year at k = 1 and 10. Years 3–10: ≤ 0.23 a year for all five partners at both sizes (AE2 rule: up to 180). Year 1: 4–15.5 (AE2 rule: 6.5–139). |
| e2.py / e2q.py / e2f.py | Last and reunion evenings. Monthly norm 0/8 and 0/8. Monthly 90-d first-year parting 0/8 (failed). Linear shape fails after ten years too. |
| e2p.py | Hazard-prior sensitivity: 7-d parting 8/8 against 1/8; ≥ 30-d partings robust. |
| eu.py | The learned unit loses to fixed: 11 → 1 against 4 across his distance from her prior. |
| e4f.py | Twin UB95/sd: 0.037, 0.104, 0.287, 1.147 at ε 0.02, 0.05, 0.10, 0.20. |
| e5.py / e5k.py | AE2's pool created volume (200 → 435). Mass-conserving: without cores 57 % of the count and 21 % of the spread return; with cores the spread holds at 97 % and both rise. |
