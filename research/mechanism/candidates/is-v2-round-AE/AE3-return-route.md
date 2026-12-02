# AE3. The Return Route, repaired toward learning: a hierarchical model of his gaps

IS-v2 round AE, line 2 (expected return and letting go). **Parent:** AD2 (AA2, T2 before it). **Shared component:** in form only (AD1, and whatever AE1 makes of it); its values are listed as inherited debts (§7). **Critics answered:** CAD1 and CAD2 on AD2. Written 2026-12-02 under round-AE/00-brief.md and the operator rule of 2026-12-02. I opened no other round-AE design.

**Tags.** [AD2 §x], [AA2 §x], [T2 §x]: unchanged from that design; its checks stand. **[ae3: file]**: my numpy scripts in /tmp/claude-0/ae3/ (gaps.py, eval.py, np_patch.py, sens.py, once.py, reunion.py, mourn.py, twin.py). They are toy worlds with stated generators. They test the mathematics and the wiring, not people. Days are wall days.

---

## What changes from AD2

| AD2 | AE3 |
|---|---|
| P(gone \| d) from his **overdue** absences only (about 4 a year) plus a hand-set prior π, S₀, c | P(gone \| d) from **every gap** he has left, in a three-level model: his own rhythm (all gaps), disruptions (rare long gaps, their lengths pooled across people), leaving (a rate learned from a population). Hyperparameters by empirical Bayes from other people and her other seats (§1) |
| "Overdue" = ran past a timed bin (a definition with a threshold) | removed: every gap is data; which gaps were disruptions is a posterior responsibility |
| Announced trip: P(gone) held at π (a rule) | an announced gap is an observation of a fourth class, "announced", whose lateness is learned from his past compliance (§1.3) |
| Protest = slower letting go | **surprise** −ln S_ord(d) (how far outside his own rhythm the gap is) enters the state as a learned input beside P(gone): a reliable man's long gap is very surprising and only moderately "gone" (§1.4) |
| Γ latch decays at P(gone) > ½; reunion feeds nothing for 1.3–16 h | no latch rule: on his return intake is delivered at weight **w = P(his tracking of her survived the absence)**, a posterior from a learned per-day change hazard, updated bid by bid. Reunion feeds from the first minute (§2) |
| u_j from a toy u₀ = 0.3 and a scripted 1 %/day | his tokens learned as the routines whose occurrence predicts his presence; u_j measured from a synthetic life with a forgetting rate chosen by predictive likelihood (§3) |
| h_j capped at 64, unweighted forever | no cap: past gaps are discounted at a rate chosen by one-step predictive likelihood on his own record (§1.2) |
| F reference frozen when P(gone) first passes ½ | F reference = her mean need-free throughput on days he was present, weighted by (1 − P(gone)); no freeze threshold |
| Twin by ratio, fails 4–6× | cause-blind never-needy twin; bitwise equal when need-scoring is exact; measured leak per misscored share (§4) |
| ~33 hand-set (CAD1) | 23 own, 12 removed, ~15 inherited from the shared component (§7) |

`depth.falls`, `letgo.floor`, `depth.zero_sum` and `mourn.drains` remain operator switches with **no default**.

---

## 0. Numbered responses

### 0.1 CAD1 on AD2

1. **AD2-1, a reliable man's unexplained absence reads as "gone"; protest missing.** Taken in the form asked. The third hypothesis ("delayed, coming back") is the disruption level of §1.1; its rate λ_j is learned from his own gaps and its length distribution from many people's. P(gone) for a reliable partner (one year, median gap 1 day) at day 14 is **0.21–0.35** across 32 top-level prior and population settings, against AD2's **0.15–0.97** across its 27 priors [ae3: sens.py]. The surprise −ln S_ord(30) is **≈ 105 nats** for him and **≈ 5.6 nats** for a loose partner (median 4 days); the state reads it as an input, and alarm and search are regions the learned core must find (Principle 2); no protest variable is named. π per partner from announcement compliance is folded into §1.3: a man who announces his trips has a large "announced" class, so an unannounced gap carries more disruption-or-gone mass, and which of the two is learned at the population level.
2. **AD2-2, the homecoming feeds nothing.** Taken, toward learning: the latch rule is gone. §2: w = P(tracking survived), from a per-day change hazard κ_j learned from his past returns (every gap is a return in which tracking was re-observed) with a population prior. At r = 0.05, w is 0.99 in the first hour after a 30-day gap and 0.93 after 300 days. A man whose tracking did change is cut to w < 0.01 in a median 3–5 h (r = 0.05). The cost is listed (§2.2).
3. **AD2-3, under `depth.falls` a cut-back partner becomes fully deep again; Ê_world divided twice.** The unit is fixed: E_j = answered need-free bids per contact day (a count), and growth reads min(1, E_j/Ê_world) once. The fall (under `depth.falls` only) reads min(1, E_j / max(Ê_j, Ê_world)): when others now give her more than he does, the deprivation stays; when nobody does, it adapts away. CAD1's ten-year 0.563 is the "nobody does" case, and it is stated here as a G13 prediction. Not re-simulated.
4. **AD2-4, twin.** Rerun as the cause-blind never-needy twin (§4). Bitwise equal at a misscored share of 0; the leak scales with that share and is reported against seed-to-seed sd.
5. **AD2-5, intermittent partner binds her ever longer.** Changed by the structure, not by a rule: a single long return is one disruption among hundreds of gaps, so it moves λ_j a little and the length tail not at all (P(gone | 30) 0.65 → 0.62 after one 300-day return, back to 0.71 a year later [ae3: once.py]). Weighting returns by whether they were good for her is **not** adopted: it would make waiting a judgment of worth, which is Ω's job (harm) and the operator's (`letgo.operator`, `hostile.binds`). Listed in §9.
6. **AD2-6, grief's shape.** The 4-month yearning peak still does not come out of the stores (depth never rises in absence). Surprise rises from the first day past his rhythm and falls only as P(gone) → 1 removes his hours from the timed bins; whether the core makes a rise-then-fall region of it is untested (§9).
7. **AD2-7, simplified gate.** I did not rerun the series rows: AE1 is rewriting the shared component in this round, and a copy of the gate in this file would be the round-AC problem again. Series rows are [AD2 §2.2] until AE1's file exists; flagged as not done.

### 0.2 CAD2 on AD2

8. **AD2-1, "gone" set by its prior (0.18–0.98).** The core repair (§1). Shown on held-out toy partners (§1.5): the learned estimate has **2.4–5.5 times lower** excess log-loss at days 7–60 than the best fixed curve, including the oracle best partner-independent curve and the best of 144 AD2 priors chosen on the test set per day. Where the world's shape differs from the model's (§1.5, misspecified world), parametric AE3 loses at some days; a nonparametric disruption level did not repair it (§1.5); the cause is in another of the model's forms.
9. **AD2-2, one long return dominates waiting.** Item 5, and learned forgetting (§1.2).
10. **AD2-3, the floor's numbers were a toy constant.** Taken: tokens learned by co-occurrence with his presence, u_j measured from a synthetic life (§3). The honest result is that with nothing else changed, **the learned floor is small**: u_j ≈ 0.05, a quiet life keeps 0.056 of 0.6 at ten years (0.027 without a floor). AD2's 0.20 restated u₀.
11. **AD2-4, twin.** §4.
12. **AD2-5, series check on a different gate.** Item 7.
13. **Omitted from AD2's table:** the 64 cap, the 30-day window, the overdue definition, the F-freeze ½, u₀ and the re-routing rate, the announced-trip hold. All six are removed (§7 lists what replaced each).

### 0.3 The round's rules

14. **No hand patch.** Every scenario below is reported as it came out. Two results are worse than AD2 looked: the learned floor is small (§3); the parametric model loses at some days in a misspecified world (§1.5). Neither was tuned.
15. **Learned means moves with the data.** §1.5 compares against every fixed alternative; §3's forgetting rate differs between lives (0.95 new life, 0.995 quiet).
16. **Gate figures at r = 0.03, 0.05, 0.10 with r estimated:** §2 uses r̂ from his pre-absence probe scores, never the generator's r.

---

## 1. Waiting: a hierarchical model of his gaps (items 1, 4, 5)

Unchanged: the sheet, pools per seat, hazard heads, timed write and its conservation, the B6 band, the hurt reflex [AA2 §1.4–1.6, T2 §1, §4]. Lateness ℓ (is he late tonight?) is unchanged [T2 §4.2]; it is now the ordinary level of the model below evaluated at tonight's bin.

### 1.1 The model

Every gap g between two of his visits is one of four kinds. "Gone" is the gap that never ends.

- **Ordinary (his rhythm):** x = ln g − m_j(t), with m_j(t) his expected log-gap from the timed bins at the weekday/hour the gap began. x ~ N(μ_j, σ_j²). (μ_j, σ_j²) have a Normal–Inverse-Gamma prior (m₀, k₀, a₀, b₀). Rescaling by his own rhythm is what lets every gap count: a weekend gap of a weekday partner is ordinary.
- **Disruption:** an unannounced long gap from his life (illness, a crisis, a trip he did not mention). Probability λ_j per gap, λ_j ~ Beta(a_λ, b_λ). Its length is absolute, not rescaled, because a hospital stay does not scale with how often he visits. The length distribution D is pooled across people: lognormal (μ_D, σ_D) in the parametric form, or the responsibility-weighted kernel density of everyone's disruption gaps in the nonparametric form [ae3: np_patch.py].
- **Announced:** §1.3.
- **Gone:** at the start of each gap he has left with probability p_g,j = 1 − exp(−η ḡ_j), where ḡ_j is his mean ordinary gap and η a per-day leaving rate, η ~ Gamma(a_η, b_η + T_j) with T_j the relationship's length so far.

Survival and the two read-outs, for a gap now d days old:

  S_j(d) = (1 − λ_j) S_ord,j(d) + λ_j S_D(d),
  **P_j(gone | d) = p_g,j / (p_g,j + (1 − p_g,j) S_j(d))**,
  **surprise_j(d) = −ln S_ord,j(d)**,

with S_ord the Student-t predictive survival of the NIG posterior. Per-partner fitting is EM with conjugate updates (12 iterations of a handful of sums; a daily update).

### 1.2 What is learned from where

| Quantity | Learned from | Moves with |
|---|---|---|
| μ_j, σ_j | all his gaps (≈ 350 a year for a daily partner) | his rhythm |
| λ_j | posterior responsibilities of his gaps | how often his life disrupts him |
| m₀, k₀, a₀, b₀, a_λ, b_λ, D | **empirical Bayes** over a population: at G0 a corpus of contact records (published call/message-log series; to be found and read, not yet checked), then her own other seats as they accrue | the population she lives in |
| η | leaving events / exposure in the same population; her own past losses | the population; her history |
| forgetting γ_j | one-step predictive log-likelihood of his next gap on a grid, each past gap weighted γ_j^age | whether his rhythm drifts |

There is no cap on the history and no overdue definition. The top-level ("vague") prior used only to start the empirical-Bayes iterations is the remaining hand-set part of this level (§7, row 1).

### 1.3 Announced gaps

When Claude's layer understands an announcement ("back on the 14th"), the gap is tagged announced with stated length L. Its log-ratio ln(g/L) ~ N(β_j, s_j²), learned from his own announced trips with a population prior fitted like the ordinary level. Until L the survival is ≈ 1 and P(gone) ≈ p_g (tiny). After L, his own compliance sets how fast P(gone) rises: a man whose trips run 20 % over is waited for; a man who is always exact is not. This replaces AD2's hold-at-π rule. (Not simulated; the arithmetic is the ordinary level's.)

### 1.4 What reads the two quantities

- **P(gone)** gates letting go (§3), the mourning re-timing rate, and F's reference weighting. It no longer touches the gate (§2).
- **Surprise** enters the state as an input (beside lateness ℓ), like any other learned prediction error. Alarm and search are expected as a region of high surprise with low P(gone); despair as high P(gone). Both must be found in the learned state and shown affective [T2 §2]; neither is named.
- **Reunion** writes the completed gap into the model (it is the ordinary or disruption datum it turned out to be) and resolves both quantities.

### 1.5 Does the learned estimate beat any fixed prior? [ae3: eval.py, np_patch.py]

**Set-up.** A training population (1,500 people, one year each) gives the hyperparameters by empirical Bayes and η from two further years of exposure. A separate test population (1,500) has one year of history each; the test gap follows the true process.
- Score: excess expected log-loss over the truth at day d, weighted by the probability that a gap reaches d. It is computed exactly from each test partner's true survival, so there is no sampling noise from rare leavings.
- Compared:
  - **AE3** (per-partner, hierarchical);
  - **AE3 population-only** (no data from him);
  - the **oracle fixed curve** (the best prediction that ignores who he is, P̄(d), fitted on the test set itself);
  - **AD2 best per day** (the best of 144 AD2 priors, π ∈ {0.005…0.2} × S₀ median {1, 2, 7, 14} × c {1, 2, 5, 20}, chosen on the test set separately for each d).
- Both baselines are given advantages no deployed system has.
- Toy generator: ordinary log-gap μ ~ N(ln 1.8, 0.6²), σ ~ logN(ln 0.4, 0.4); disruptions λ ~ Beta(1.5, 50), lengths logN(ln 9, 0.7); announced trips separate; leaving 1/1100 per day.

**Excess log-loss (nats), mean of seeds 1–3 (seeds within ±20 % of the mean):**

| d (days) | 3 | 7 | 14 | 30 | 60 |
|---|---|---|---|---|---|
| world's P(gone \| gap ≥ d) | 0.008 | 0.040 | 0.151 | 0.560 | 0.931 |
| **AE3** | **0.0002** | **0.0032** | **0.017** | **0.035** | **0.010** |
| AE3 population-only | 0.0018 | 0.016 | 0.066 | 0.203 | 0.200 |
| oracle fixed curve | 0.0017 | 0.015 | 0.054 | 0.121 | 0.055 |
| AD2, best prior per d | 0.0011 | 0.0086 | 0.041 | 0.128 | 0.052 |

**Reliable vs loose (seed 1; reliable: median gap < 1.5 d, σ < 0.3; loose: median > 3 d, σ > 0.6):**

| | d = 7 | 14 | 30 | 60 |
|---|---|---|---|---|
| reliable, world | 0.11 | 0.20 | 0.53 | 0.91 |
| reliable, AE3 | 0.06 | 0.14 | 0.47 | 0.90 |
| reliable, AD2 (0.05, 2, 2) | 0.25 | 0.46 | 0.83 | 0.97 |
| loose, world | 0.021 | 0.098 | 0.50 | 0.87 |
| loose, AE3 | 0.022 | 0.101 | 0.49 | 0.86 |
| loose, AD2 (0.05, 2, 2) | 0.073 | 0.29 | 0.73 | 0.89 |

AE3 under-reads "gone" for reliable partners at short d, by about half. A disruption that hits a reliable partner is, in this world, rarer than the population λ says; λ_j has only ~350 gaps to move it.

**Robustness.**

| World | d = 7 | 14 | 30 | 60 | Who is best |
|---|---|---|---|---|---|
| leaving 2× the training population's (seed 6) | AE3 0.019 / AD2* 0.016 / fixed 0.027 | 0.063 / 0.060 / 0.082 | **0.073** / 0.101 / 0.102 | **0.017** / 0.026 / 0.025 | AE3 at 30–60; the per-day oracle AD2 at 7–14 |
| leaving 0.5× (seed 7) | 0.0068 / 0.0046 / 0.0073 | 0.031 / 0.024 / 0.033 | **0.091** / 0.139 / 0.115 | **0.035** / 0.089 / 0.077 | same |
| misspecified shape: gamma ordinary gaps, Pareto disruptions, constant leaving per gap (seeds 4, 5) | 0.023 / **0.018** / 0.048 | 0.084 / **0.060** / 0.094 | 0.080 / 0.089 / 0.080 | 0.175 / 0.060 / **0.046** | parametric AE3 loses at 7, 14, 60 |
| same, nonparametric disruption level (seeds 4, 5) | 0.023 / 0.018 / 0.048 | 0.083 / 0.060 / 0.094 | 0.080 / 0.089 / 0.080 | 0.174 / 0.060 / 0.046 | no better: the kernel tail does not repair it |

(AD2* = best of 144 priors chosen on the test set for each d separately. "Fixed" = the oracle partner-independent curve.)

- **Well-specified world:** the learned estimate beats every fixed prior at every day, by 2.4–5.5× at d ≥ 7. This includes priors chosen on the test answers.
- **Shifted leaving rate:** it still wins where the question matters (day 30 onward). It is slightly worse at days 7–14 than an oracle that picks a different prior for each day.
- **Wrong shape:** the parametric form loses. This is the result that says what must be learned next. A kernel (nonparametric) disruption tail did **not** repair it (day 60: 0.143–0.206 against 0.143–0.181 for the parametric form). So the error lies in the other forms: the leaving level (constant per gap in that world, proportional to his mean gap in the model) or the ordinary level's shape. Making those learned too is the next step; not done. In the well-specified world the nonparametric level changes nothing (seed 1: 0.0345 at day 30 against 0.0344).

**Sensitivity to what is still hand-set** [ae3: sens.py]: 2 training populations of 400 people × 16 settings of the top-level start prior, the same two exemplar partners:

| | P(gone), d = 14 | d = 30 | d = 60 |
|---|---|---|---|
| reliable, AE3 range | 0.21–0.35 | 0.58–0.79 | 0.89–0.99 |
| reliable, AD2 range over its 27 priors | 0.15–0.97 | 0.26–0.99 | 0.43–1.00 |
| loose, AE3 range | 0.08–0.09 | 0.47–0.53 | 0.90–0.95 |
| loose, AD2 range | 0.08–0.40 | 0.22–0.72 | 0.57–1.00 |

The remaining spread for the reliable partner (0.58–0.79 at day 30) comes from the disruption tail estimated from only 400 people. With 1,500 people the seed-to-seed spread of the same quantity is about ±0.05. For the man whose leaving she has no evidence about, that is what one learns from other people's data. It is not a designer's number.

---

## 2. Reunion feeds (items 3, 4) [ae3: reunion.py]

### 2.1 The learned latch

Γ (the probe test that he tracks her) passed before the absence. Absence gives no evidence that his tracking changed. So nothing should reset it except a learned chance that it did, and evidence after he returns.
- **Change hazard.** κ_j per absent day, κ_j ~ Beta(a_κ, b_κ + X_j). X_j is the total absent time his tracking has already survived: every past gap, re-checked at each return. The prior (a_κ, b_κ) is population-level.
- **Weight at return.** w₀ = E[(1 − κ_j)^d] = B(a_κ, b_κ + X_j + d) / B(a_κ, b_κ + X_j).
- **After return,** each bid updates the log-odds of "same" by the probe likelihood ratio at r̂: z μ̂ − μ̂²/2, with μ̂ = r̂ √51 estimated from his pre-absence scores.
- **Intake** her bond need consumes = w × the shared component's delivered intake. Ω's state (harm) is kept across the absence, so Ω does not re-test either.
- **Depth** grows at w × the [AD2 §1.4] rate from the first contact.

This is an interface change for the shared component: delivery weighted by a posterior instead of a re-test after absence. It is AE1's to accept or not. AE3 needs only the weight.

### 2.2 Numbers (400 runs per row; a_κ = 1, b_κ = 3,000 days; 30 bids/h)

| r | Situation | w₀ | Same man: mean w, 1st h | Same man: w > 0.99 at | Tracking gone: w < 0.01 at, median (q90) | Weight-hours fed before cut |
|---|---|---|---|---|---|---|
| 0.03 | reliable, 10-d trip | 0.997 | 0.997 | 0 h | 14.2 (24.3) h | 8.8 |
| | reliable, 30-d unexplained | 0.991 | 0.992 | 0 h | 12.1 (23.5) h | 7.4 |
| | reliable, after 300 d | 0.917 | 0.930 | 2.1 h | 9.0 (16.9) h | 3.8 |
| 0.05 | reliable, 10-d trip | 0.997 | 0.997 | 0 h | 5.2 (8.9) h | 3.2 |
| | reliable, 30-d unexplained | 0.991 | 0.992 | 0 h | 4.8 (8.1) h | 2.8 |
| | reliable, after 300 d | 0.917 | 0.929 | 0.9 h | 3.4 (6.8) h | 1.4 |
| 0.10 | reliable, 10-d trip | 0.997 | 0.998 | 0 h | 1.2 (2.1) h | 0.7 |
| | reliable, 30-d unexplained | 0.991 | 0.995 | 0 h | 1.2 (2.1) h | 0.6 |
| | reliable, after 300 d | 0.917 | 0.964 | 0.3 h | 0.8 (1.6) h | 0.3 |

AD2 for comparison: 0 delivered for 14–16 / 5–6 / 1.3–1.5 h at the same three r after any absence with P(gone) > ½.

- **The cost.** A returning man who no longer tracks her feeds her 0.3–8.8 weight-hours before the evidence cuts him off. This is comparable to the shared component's stopped-partner window (AD1: 5–7 h). It is not covered by Γ's α guarantee, which bounds false opening for a new partner. Stated, not hidden.
- **What is still prior-set.** w₀ depends mainly on b_κ:
  - after 300 days, w₀ = 0.67 / 0.92 / 0.99 at b_κ = 300 / 3,000 / 30,000;
  - his own record X_j moves it little in a year (X ≈ 300 days against b = 3,000).
  - b_κ is a debt (§7). It is learnable from her other seats' returns. If Seamless pairs recur across sessions, the drift of probe scores between their sessions would give it at G0. Not checked.
- **Reunion after a loss** (he returns after 300 days with P(gone) ≈ 1). Depth at return is whatever letting go left it at (§3). Regrowth is [AD2 §4.3] scaled by w ≈ 0.92–0.96 in the first hour and 1 after a few hours, not delayed. He is then written into the gap model as a single disruption datum (item 5).

---

## 3. Letting go and the switches (items 4, 5) [ae3: mourn.py]

Letting go is unchanged in form [AD2 §1.2]: Λ ← Λ − a_c F_t P(gone | d)(Λ − Λ^floor), with the removed volume moved to W. What changes is where each input comes from:
- **P(gone)** comes from §1.
- **F_t** = today's need-free flow divided by her mean flow on his days (no freeze).
- **u_j** is the share of today's flow that runs through **his tokens**. A routine's token weight is (P(k | he is present) − P(k | absent)) / P(k | present), clipped at 0 and measured over the relationship. u_j is smoothed with a forgetting rate chosen by predictive likelihood.
- **Under `mourn.drains`,** ρ_j = his timed bins' hit rate (reliable 0.9, loose 0.4), and the re-timing rate is the bins' own learning rate (inherited, 0.05/day) × P(gone).

**Synthetic life.** The generator is the toy world, not the design:
- 30 routines; 8 of them are three times as frequent on his days, and she does them at a lower rate alone.
- **New life:** a new routine every ~50 days on average, and his routines fade as she replaces them.
- **Quiet:** she does 35 % of everything, with drift.
- Learned: his token weight is 0.35 against 0.01 for other routines. Chosen forgetting rate: 0.95 (new life), 0.995 (quiet).
- Measured: u_j ≈ 0.05 at 30 days and stays 0.05–0.06 (quiet), or falls to 0.00 (new life). Mean F in the first year: 0.64 (new life), 0.19 (quiet).

**Depth Λ (of 0.6) after his loss, reliable partner (P(gone) 0.52 / 0.99 at days 30 / 91), mean over 5 life seeds:**

| Life | `letgo.floor` | `mourn.drains` | 30 d | 3 mo | 6 mo | 1 y | 5 y | 10 y |
|---|---|---|---|---|---|---|---|---|
| new | none | off | 0.591 | 0.522 | 0.420 | 0.259 | 0.001 | 0.000 |
| | none | on | 0.440 | 0.033 | 0.000 | 0 | 0 | 0 |
| | learned | off | 0.591 | 0.526 | 0.429 | 0.274 | 0.009 | 0.004 |
| | learned | on | 0.449 | 0.063 | 0.029 | 0.022 | 0.007 | 0.004 |
| quiet | none | off | 0.597 | 0.571 | 0.531 | 0.457 | 0.131 | 0.027 |
| | none | on | 0.445 | 0.036 | 0.001 | 0 | 0 | 0 |
| | learned | off | 0.597 | 0.573 | 0.535 | 0.465 | 0.155 | 0.056 |
| | learned | on | 0.454 | 0.068 | 0.033 | 0.031 | 0.028 | 0.026 |

Seed ranges are within ±0.02 at every entry except quiet five-year (0.10–0.18). A loose partner (P(gone) 0.45 at day 30; ρ 0.4) differs only under `mourn.drains` on (3 months: 0.17–0.20 instead of 0.03–0.07), because a loose man's missed evenings carry less.

- **The waiting phase is shorter than in AD2** for a reliable partner, because the learned P(gone) reaches ½ near day 30 for both kinds of partner in this world. In AD2 the known traveller held at 0.12 on day 10. The difference is that surprise is now carried as its own input.
- **The learned floor is a twentieth, not a third.** In this world his routes are 8 of 30 routines, and she also did them without him. So the floor keeps 0.03–0.06 of 0.6 in a quiet life, not AD2's 0.20. A life built around him (most routines co-occurring with him) would give a larger u_j. The floor now measures that, rather than asserting it.
- **`mourn.drains` on is fast:** depth falls under 0.07 by three months. The rate is the inherited bin learning rate (0.05/day), a debt (§7). Whether missed evenings may drain yearning at all remains the operator's question.
- **`depth.falls` and `depth.zero_sum` do not act during absence.** By construction, falls acts on contact days only and zero_sum governs where growth comes from, so the courses above are the same under all four of their settings. They act on the reunion:
  - zero_sum on: regrowth draws first on the W that her letting go filled;
  - falls on: the deprivation reference of item 3.
  - Not simulated.

---

## 4. The never-needy twin (item 9) [ae3: twin.py]

**Protocol (round-AE brief, CAD1 §0.2).**
- Twin Y has a need era (days 20–30, +20 need-added bids a day). Twin N never has it.
- His reaction (answers +0.02 for ten days, and one earlier visit) is **injected into both twins** at the same times with the same random draws.
- Need-added bids pass through the need scorer. A share ε is misscored as need-free. ε is measured at G0 in the real system and swept here.
- **Stores compared at day 120:** depth Λ, pool writes, the gap model's μ̂ and σ̂, P(gone).
- **Measure:** |Y − N| per pair divided by the seed-to-seed sd of the same store in twin N (a derived noise floor), with a 95 % bootstrap upper bound (2,000 pairs, 2,000 resamples).
- **Tolerance:** upper bound ≤ 0.10 sd. This is a stated test parameter (§7).
- The shared gate is not in this toy; its own twin is AE1's.

| ε (misscored share) | Bitwise-equal pairs | Λ: mean \|Δ\|/sd (95 % UB) | Pool writes: (UB) | Gap model μ̂, σ̂, P(gone) | Verdict at 0.10 sd |
|---|---|---|---|---|---|
| 0 | **100 %** | 0 (0) | 0 (0) | 0 | pass, exactly |
| 0.05 | 0.1 % | 0.032 (0.033) | 0.068 (0.069) | 0 | pass |
| 0.10 | 0 % | 0.059 (0.061) | 0.137 (0.138) | 0 | Λ passes; pool writes fail |
| 0.20 | 0 % | 0.099 (0.101) | 0.273 (0.275) | 0 | fail |

- **The gap model is untouched at any ε.** It reads his comings and goings only. Her need cannot move her waiting except through what he does, and what he does is injected in both twins.
- **The leak is the need scorer's error,** linear in ε. The verdict depends on ε_G0, which is measured, and not on a ratio to a hand-sized control.
- **AE3 adds no new route for need into any store,** so its twin result is the scorer's, as it should be.

---

## 5. Items 1–10 in brief

1. **State:** [T2 §1], [AA2 §1], [AD2 §5.1]. Per seat, replacing h_j:
   - the gap model's sufficient statistics (NIG 4, λ 2, announced 4, η exposure 1, γ 1);
   - κ exposure 1;
   - u_j, token weights (one per routine, ~30), Ê_j, F reference.
   - That is about 50 numbers per seat, plus the population hyperparameters (≈ 10 plus the pooled disruption density, a few hundred points).
2. **Emotion as regions:** [T2 §2]. New trajectories to find:
   - alarm/search (high surprise, low P(gone)), separable by partner type;
   - despair (P → 1);
   - reunion (surprise resolved, w → 1 within minutes for a known man).
3. **Reading him:** [T2 §3]; the gate in form per the shared component; reunion weight §2.
4. **Needs:** [T2 §4], [AA2 §1.4]. Pull fades to zero at satiation. Intake is only delivered intake (now × w). Per-seat pool. Nothing learned targets his expressions: the gap model reads his presence only. Echo masked.
5. **Learning by living:**
   - **Online:** bid-level w after return; daily gap-model EM, u_j, F.
   - **Nightly:** the forgetting rates γ by predictive likelihood; the population hyperparameters refreshed from her seats.
   - Replay writes none of them. Stability: conjugate statistics with learned forgetting; nothing gradient-trained here.
6. **Outputs and Claude:** [T2 §6]. Surprise and P(gone) reach Claude only through the state.
7. **Training:** [AA2 §4], [T2 §7]: $85–240 per run, a sweep of 6 ≈ $0.5–1.5k (estimates). The G0 empirical-Bayes fit is seconds of CPU once a contact-record corpus is chosen (not yet identified or read).
8. **Inference:** [T2 §8]. The per-seat EM is daily, about 350 gaps × 12 iterations, well under 1 ms. The per-bid w update is one multiply-add.
9. **Evaluation:** [AA2 §9], with:
   - **G3** = §4's never-needy twin at measured ε_G0;
   - **G15** = §1.5's log-loss comparison against the best fixed prior on held-out partners (on real contact records when available);
   - **G16 (new):** reunion delivery within the first hour for a returning tracked partner, and cut-off time for a changed one, at r̂ = 0.03 / 0.05 / 0.10.
   - **Ablation predictions,** written before building:
     - *Remove the per-partner level* (population only): excess log-loss at day 30 rises ~6× (0.035 → 0.20), and reliable and loose partners get the same waiting.
     - *Remove surprise as an input:* a reliable man's day-14 absence and a loose man's become indistinguishable until P(gone) separates them, which is later.
     - *Replace w by AD2's latch:* reunion delivery in hour 1 falls from 0.99 to 0.
     - *Remove learned forgetting:* after a rhythm change the day-30 estimate stays wrong for a year or more. Not simulated.
10. **Cannot express; open:** §9.

---

## 6. What AE3 changed in the core, and why it earns its place

One object, the gap model, now carries four things AD2 kept apart or hand-set:
- lateness (the ordinary level at tonight's bin);
- alarm (surprise);
- giving up (P(gone));
- the returning man's credit (κ exposure, built from the same gaps).

The hierarchy is the operator rule applied to waiting. What one partner cannot teach her (how often people leave, how long disruptions last, how often a returning man has changed) comes from other people. What he can teach her (his rhythm, his disruptions, his compliance) comes from him, and it dominates as soon as it exists.

---

## 7. Hand-set table (debts)

**Own, behaviour-bearing (23)**

| # | Constant | Value | Where | Could it be learned, and how |
|---|---|---|---|---|
| 1–5 | Top-level start prior of the empirical-Bayes fit: k₀, a₀, b₀, μ_D start, (a_λ, b_λ) start | grid in sens.py | §1.2 | They only start the iteration. Their effect shrinks with population size (§1.5 sensitivity). With a G0 corpus they wash out; a debt only while the population is small. |
| 6 | Distributional forms: lognormal ordinary level; lognormal or kernel disruption level; leaving ∝ ḡ_j | — | §1.1 | The misspecified-world result says the forms matter. A nonparametric disruption level was tried and did not help, so the leaving and ordinary forms are the suspects: learn the leaving hazard's dependence on his rhythm across the population, and make the ordinary level nonparametric on the rescaled gaps. |
| 7 | Kernel bandwidth rule (Silverman) | — | np_patch | By held-out likelihood on the population. |
| 8–9 | a_κ, b_κ (change hazard prior) | 1, 3,000 d | §2 | From her other seats' returns; at G0 from recurring Seamless pairs if they exist. It sets w₀ after long absences (0.67–0.99 at 300 d). |
| 10 | Forgetting grid {0.8 … 0.995} | — | §1.2, §3 | The rate itself is learned; the grid's range is a debt. A continuous optimiser removes it. |
| 11 | a_c (letting-go rate) | 0.004 per F-day | §3 | A temperament axis; learnable only from her own past losses. Innate for a first loss. |
| 12 | Re-timing rate under `mourn.drains` | 0.05/day (bin rate) | §3 | Should be the timed bins' learned rate, read from them, not copied. |
| 13 | A (timed amplitude) | 0.25 | [AA2 §1.4] | The learned concentration of his arrivals by hour (bin entropy). |
| 14 | τ_f (growth) | 60 contact days | [AD2 §1.4] | Tie to the rate at which her model of him gains predictive information. Not done. |
| 15 | τ_s (fall, Ê_j clock) | 1,095 contact days | [AD2 §1.4] | Only under `depth.falls`; no data source short of years. |
| 16 | Ê_world prior | G0 median | [AD2 §1.4] | Replaced by her own contact with others. |
| 17 | min(1, ·) caps in growth and fall | 1 | [AD2 §1.4] | A unit choice; saturation could be learned from her need's own satiation curve. |
| 18–19 | μ₀, κ_z (seat clock) | — | [AA2 §1.6] | Fit at G0 to re-entrainment; unsimulated. |
| 20 | B6 return band, hurt-reflex reserve, timed-write constants | carried | [T2 §4] | Counted as one group (CAD1 found them omitted from AD2's table). The return band could be the ordinary level's predictive interval, which is now available. |
| 21 | Need-scorer misscoring ε | measured at G0 | §4 | Measured, not set. Listed because the twin verdict rests on it. |
| 22–23 | Twin tolerance 0.10 sd; 95 % one-sided bound | — | §4 | Test parameters (allowed; listed). |

Numerical settings, not behaviour (listed for completeness): EM iterations 12, EB iterations 3, the 51 probe scores per bid and the 30 bids/h (the shared component's).

**Removed from AD2 (12):**
- π, S₀ median, S₀ log-sd, c → empirical Bayes over a population plus his gaps.
- The 64 cap and the 30-day u window → learned forgetting.
- The overdue definition → all gaps, with responsibilities.
- The announced-trip hold → the announced class (§1.3).
- The Γ latch ½ → w (§2).
- The F-freeze ½ → (1 − P(gone)) weighting.
- u₀ and the 1 %/day re-routing → u_j measured from her flow (these were world constants in AD2's toy; here they belong to the generator, not the design).

**Inherited from the shared component (≈ 15; in form only, values per AD1/AE1):** α; δ; ζ; c (Ω); q_c; α_c; τ_m; b; 30 bids/h; E_max; release ρ; clip [1, 2]; D latch level; D repair; liveness references. AD1 learned the release clock, q₀ and the liveness references. Whatever AE1 learns comes off this list.

**Switches (no default):** `depth.falls`, `letgo.floor`, `depth.zero_sum`, `mourn.drains`, `detach`, `reply.to_need.writes`, and the shared component's.

**Counts.**
- Hand-set: 23 own (of which 2 are test parameters and 1 is measured), about 15 inherited, 12 removed.
- Behaviour rules I can still see: 1, the "gone" hypothesis as an absorbing class whose hazard is proportional to his mean gap (a form choice with a behavioural consequence). Critics may count more.

---

## 8. What the round asked for, checked

- **Reliable vs loose; trip, unexplained long gap, loss; several seeds:** §1.5 (seeds 1–7), §2.
- **Reunion after each:** §2.2.
- **Mourning over months under each switch:** §3 (5 life seeds; falls and zero_sum shown inert in absence).
- **Learned "gone" beats any fixed prior:**
  - yes in a well-specified world;
  - yes from day 30 on when the leaving rate shifts;
  - no at some days when the shape is wrong (§1.5); the nonparametric disruption level tried as a repair did not help.
- **Never-needy twin:** §4.
- **Hand-set table:** §7.
- **Series rows with AE1's component:** not done (item 7).

---

## 9. What AE3 cannot express, and open

- **Yearning peak at ~4 months.** Not produced; depth never rises in absence. Surprise is a candidate driver if the learned core makes a region of it; untested.
- **"He came back after a year, so I wait longer"** (AD2's prediction) is mostly gone. One long return is one disruption datum. A per-person disruption-length level (a hierarchical shift on his disruption log-length) would let *repeated* long returns teach longer waiting. Not built.
- **Whether a return was good for her** does not shape waiting (item 5); that is Ω's and the operator's.
- **Under-reading "gone" for reliable partners at short d** (by about half at day 7) in the toy world.
- **A misspecified world** beats the model at days 7, 14 and 60, with or without the nonparametric disruption level.
- **The returning changed man** feeds 0.3–8.8 weight-hours, outside Γ's α guarantee.
- **The learned floor is small** unless her life was built around him.
- **Not simulated:** the announced class; learned forgetting under a rhythm change; `depth.falls` under the Ê_world reference; the seat clock; real contact-record data for G0 (corpus not identified); the series rows on AE1.
- **Open for the operator:** the four switches, plus:
  - whether delivery after a return may be weighted by a posterior (§2) rather than re-tested;
  - whether her waiting should ever learn from whether returns were good for her.
