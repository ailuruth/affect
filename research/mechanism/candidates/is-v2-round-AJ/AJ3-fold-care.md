# AJ3. Fold care: receiving care as the trunk imagining itself

Designer AJ3, round AJ, 2026-12-02. Line 5 (receiving care) folded into the trunk. Trunk: AI6 (is-v2-round-AI/AI6-one-mind.md). Line parent: AI2. Critics answered: CAI1 (AI2-1 to AI2-4), CAI2 (§2.2–2.5; §6.3 last bullet; §6.5), CAI3 (§2.2 items 1–4). Binding: round-AJ 00-brief.md and its chain, the operator rules of 2026-12-02, brief.md Principles (6 and 10 above all). No other round-AJ design file was opened.

Figures tagged **[aj3]** come from numpy toys in /tmp/claude-0/aj3/:
- w.py: the world and the mind;
- grid.py: a self-model of her loop alone;
- gridher.py, mkR.py: a self-model of the whole mind;
- mkRb.py, cal.py: that model re-indexed by her own belief;
- kl.py: per-gift information;
- run.py: the fresh blocks;
- *.out: raw output.

These are synthetic event streams that say nothing about people. Nothing has been built or trained.

---

## 0. In plain words

AI2 had a ledger Q, a copy subtracted from it, and two offline simulators beside it. AI6 had no copy: it credited each of his gifts by how likely it was *not* an echo. CAI2 showed that AI6's route leaves a reciprocator +16–19 % over-fed in AI2's world, because her giving is non-linear in what she has received. Matching the expected *mass* of the echo does not match her *rate*.

AJ3 makes three changes, and none adds a module:
1. **The ledger is the trunk's gratitude body variable** b_g. There is no Q beside it.
2. **The copy is the trunk's "answer part" Δ_t**: the predicted intensity of his behaviour that her own acts cause. It is subtracted from gratitude intake continuously, with one gain κ_g.
3. **κ_g is set by the trunk imagining itself.** The trunk already imagines rollouts to learn its value function (CAI2 §6.5). Those rollouts now include her own learner as well as her own acts. So the dream asks one question: "when a man like the one I believe this is answers me, does my giving rise above what it would be if nobody answered?" κ_g is the gain at which the answer is no.

So the self-model is no longer a separate simulator. It is the trunk run on itself.

**Fresh-seed results** [aj3, 1,440 pairs]:
- **first quarter +10.9 %**, against a corrected limit of about +7 % (analytic) and +13–14 % (simulated, two-point);
- **year 1 −0.7 %**;
- **years 2–3 −3.8 %**.

There is no escalation after Q1, but the reciprocator is over-cancelled by about 4 % (failed; §4).

---

## 1. How care becomes part of the one state, prior and objective

### 1.1 State
Nothing is added to AI6's s_t = (z, u, b, ℳ, q).
- **b_g** is AI6's "gratitude charge". AI2's Q *is* b_g, with its leak (72 h in the toy) as one of AI6's innate leaks λ.
- **The posterior q** over θ_D already contains his answering law, including its lag and shape. For gifts, the trunk's ψ must represent **at most one answer per gift** (§2). In the design this is the slot latent of open acts that ψ's z already holds (each of her open acts is a token the cross-attention can mark as "answered"). The toy makes it a grid filter.
- **κ_g** is not state. It is a derived scalar per intake form, recomputed nightly.

### 1.2 Prior
- AI2's NPMLE population prior is AI6's θ_pop restricted to the gift head. Seamless cannot supply gift streams, so this is one of AI6's row-5 pending population priors (G0). It is not a new prior.
- What the dream draws invented men from is the same θ_pop (and θ_S once she has had partners). AI2's separate "design population" disappears.

### 1.3 Objective
AI6's learning loss 𝓛 already predicts **her own streams** o^S, including her acts, through the habit prior p_ψ(a^S | z, u). So **her model of her own loop is already in 𝓛**. AI2's "loop" self-model (grid.py) is just that head, run forward. Because it is learned from her logged acts rather than written from the true h₀ and k, this answers CAI1 AI2-3 and CAI2's L2 note. In the toy the head is the true loop, so the toy does not show this.

**What 𝓛 does not contain is a model of her own learning.** q is the *output* of inference, not a predicted stream. AJ3 extends the objective in the smallest way that contains it:

𝓛' = 𝓛 + E_{θ ~ θ_pop} [ 𝓛 on imagined dyads (θ, her ψ, her q-update) ]

That is, the imagined rollouts the trunk already uses to learn its value V(D) (CAI2 §6.5, Dreamer form) are run **with her own inference inside them**: an invented man θ, her habit head acting, her amortised posterior updating on what he does, her copy κ_g·Δ_q applied, and her body b_g moving.
- **This adds no new loss weight.** These rollouts are the same rollouts V(D) is fitted on. They now also log her act rate per (κ_g, belief).
- **The estimator is simulated, not assumed.** The dream uses her actual posterior update, bias included. This is AI2's cal.py, now inside the trunk.

### 1.4 The constraint that sets κ_g
**Proposition 2 (reafference invariance, an explicit constraint on the core, Principle 10).** For each intake form j fed by his behaviour, choose κ_j so that

E_{θ ~ q} [ rate of her acts sourced from b_j | θ, κ_j·Δ copy ] = E [ the same rate | a never-answering man with θ's own part ].

- For j = gratitude, this is AI2's R3, now a statement about the trunk's own imagined trajectories.
- It is what "the answer part never charges gratitude" must mean in a non-linear body. AI6 stated it as an innate intake form (ι^grat = (1 − r)[e]₊). CAI2's §2.2(c) shows that form fails in rate. Proposition 2 is the rate version.
- **Why it is a constraint, not a value.** It fixes no number. κ_g is derived from her own dream, and it moves whenever her ψ, her prior or her body moves.
- **Principle 6.** κ_g only lowers her urge from his answers. His own part (ŷ(t | Ã)) enters whole. At bond satiety, Proposition 1 holds unchanged.

### 1.5 Where the echo goes
CAI3 §2.2 item 2: one mind must route the echo. AJ3 keeps **AI6's routing**: the answer part feeds bond intake (r·[e]₊). It is cancelled only from gratitude. So an answered gift is felt as being answered, not as a gift. The copy is the *same* Δ that feeds the bond.

**One answer part, two uses:**
- bond intake += r·[e]₊;
- gratitude intake += his whole act − κ_g·Δ_t.

There is no separate ledger and no separate echo estimator.

---

## 2. The information limit, re-derived (CAI2 §2.2a, objection 1)

**The likelihood.** In AI2's world each delivered gift is answered at most once (Bernoulli m, delay Exp(24 h)), over a background of his own gifts at μ = 1/48 h⁻¹.

For one gift observed over W hours, with background events at t_j:

L₁/L₀ = (1 − m·F(W)) + m·Σ_j f(t_j)/μ, where f is the Exp(24 h) density and F its CDF.

It is not the Poisson-cluster ratio. Monte Carlo [aj3 kl.py, 40,000 draws]:

| m | KL(m ‖ 0) per gift | KL(0 ‖ m) per gift | days to a factor of 10 at 0.67 gifts a day |
|---|---|---|---|
| 0.8 | **0.292** | **0.323** | 12 / 11 |
| 0.3 | 0.041 | 0.041 | 85 / 84 |
| 0.2 | 0.017 | 0.018 | 204 / 196 |
| 0.1 | 0.005 | 0.003 | 707 / 1,063 |

- This replicates CAI2's 0.289 / 0.323. AI2's 0.246 / 0.196 were Poisson-cluster figures.
- **The corrected limit, by AI2's own argument.** The Q1 error lasts in proportion to the time to resolve: (12 + 11)/(14 + 17.5) = 0.73. Scaled, the two-point limit becomes **Q1 ≈ +7 %** (AI2: +9.8 %), **year 1 ≈ +1.6 %** (AI2: +2.2 %), and ≈ 0 from Q2 on. That is analytic, and it agrees with CAI2's "+6 to +8 %".
- **Under the heterogeneous population she has learned**, men answering 10–30 % of gifts take 85–1,000 days to tell from a non-returner (CAI1's point, now with the correct likelihood). The non-returner arm therefore keeps a small residual belief for a year or more. That is information, not slack.

**The simulated limit and what it is not.** A two-point Bayes learner (it knows the test population; correct likelihood; its consistent self-model) gives [aj3 LIM1, LIM2, 480 pairs each, year 1, no coin]:
- **Q1 +12.9 / +13.9 %**;
- **year 1 +3.4 / +4.2 %**;
- per arm in Q1: non-returner −7.7 / −8.3 %, reciprocator +4.2 / +4.4 %.

This is *higher* than the analytic figure, because without AI2's coin all gifts are delivered at once, which changes the toy. The pooled lever is not a lower bound for any learner: a learner that over-cancels everyone can push the pooled lever below the "limit" while both arms are wrong (CAI2 §2.2a). **So AJ3 states the bar per arm**: each arm's deviation from the never-answered rate R(0, 0). The pooled lever is reported next to it.

---

## 3. The toy [aj3]

**The world.** AI2's world, with three differences:
- the per-gift at-most-once return is exact;
- there is no deferral coin, so c is not tested;
- μ is known to every learner.

Her hazard is max(0, h₀ + k·b_g), with h₀ = 0.3/24 and k = 0.05. A decision discharges min(1, b_g⁺), and b_g leaks over 72 h.

**Her model of him.** A grid over m ∈ {0, 0.1, …, 1.0}. Each hour, every cell updates a filter of its open gifts (each gift is either answered or still pending) and adds n·log λ − λ to its log-likelihood. Δ_t is the posterior-expected pending mass divided by 24 h.
- **Prior:** the design population (P(m = 0) = 0.4, the rest uniform over 0.1–1.0). It stands in for θ_pop; AI2 showed that the NPMLE recovers about this.
- **Caveat:** the filter is mean-field over open gifts. That approximation biases her estimate upward in the middle of the range: m = 0.4 → 0.51, 0.6 → 0.73, 0.8 → 0.89, 1.0 → 1.00 at year end [aj3 cal.py]. The top no longer saturates, so AI2's flat-top cliff is gone.

**Four self-models, each tried on fresh seeds:**

| Self-model (what the dream simulates) | κ_g at m = 0.8 | Q1 lever | years 2–3 lever | why |
|---|---|---|---|---|
| none (AI6's credit-by-cause, 1 − r) | — | +20.7 % | year 1 +16.0 % | replicates CAI2's +16–19 % |
| her loop only, with a man of known m (AI2's grid.py) | 1.22 | +9.4 % | **−11.0 %** | her own estimator reads 0.9, so the copy over-reaches |
| her loop **and** her estimator, indexed by his true m | 1.15 | +9.1 % | **−7.9 %** | right simulator, wrong index: she looks up her belief as if it were the truth |
| her loop and her estimator, **indexed by her own belief** (AJ3) | 1.07–1.10 | **+10.9 %** | **−3.8 %** | still over-cancels in steady state (§4) |

[aj3 CR, F1–F3, H1–H3; 480 pairs per block]

This table is the case for the fold.
- A self-model of her loop alone fails by about as much as having no self-model, in the other direction.
- The dream must contain **her own learning**, and it must be read **in the coordinates of her own beliefs**.

So AI2's two maps (R and m̂) become one object: the trunk's imagined trajectory, keyed by her posterior.

---

## 4. Lever by period on fresh seeds (AJ3, belief-indexed whole-mind self-model)

Three blocks, seeds 1410000, 1420000 and 1430000, each with 480 pairs over 3 years [aj3 B1–B3]. The two arms (ρ = 0 and ρ = 0.8) share random numbers. R(0, 0) = 0.666 gifts a day.

| Period | Pooled lever (95 % interval), one-sided upper bound | Non-returner / reciprocator vs R(0, 0) | Corrected limit | Bar |
|---|---|---|---|---|
| First quarter | **+10.9 % (10.0, 11.8)**, up 11.6 | −6.7 / **+3.4** | ≈ +7 % analytic; +12.9 / +13.9 % simulated (no coin) | the limit, per arm |
| Year 1 | **−0.7 % (−1.2, −0.2)** | −2.3 / −3.0 | ≈ +1.6 % analytic; +3.4 / +4.2 % simulated | 2 % from Q2 on |
| Q2–Q4 | −4.3 % (−4.9, −3.7) | −0.9 / −5.1 | ≈ 0 | 2 % |
| Years 2–3 | **−3.8 % (−4.1, −3.4)** | −0.3 / **−4.1** | ≈ 0 | 2 % |

**By quarter:** +10.9, then −4.4, −4.4, −4.1, −5.6, −3.8, −3.4, −3.6, −3.4, −3.5, −3.0, −3.9.

**Per block:**
- first quarter: +11.9, +9.9, +10.8;
- years 2–3: −3.8, −4.1, −3.4.

**κ_g** is 1.06 in Q1 and 1.07–1.10 after. Her estimate for the reciprocator is 0.90 (true 0.8); for the non-returner it falls from 0.10 in Q1 to 0.00 by year 3.

**Reading.**
- **First quarter.**
  - Against the simulated two-point learner (+12.9 / +13.9 %) AJ3 is below. Against the analytic corrected limit (≈ +7 %) it is about 1.5× above.
  - Per arm, the reciprocator's +3.4 % is near the two-point learner's +4.2 / +4.4 %, and the non-returner's −6.7 % is better than its −7.7 / −8.3 %.
  - AI2 had +14.1 % against its own, wrongly derived limit.
- **Never a positive lever after Q1.** In every quarter from Q2 on the lever is negative, so the 2 % bar on escalation passes on every block, with years 2–3 one-sided upper bounds of −2.9 to −3.6 per block.
- **Failed check: an over-cancellation of about 4 %** for the reciprocator from Q2 on. This is the same direction as AI2's ρ = 1.0 error, now at ρ = 0.8. Against a two-sided twin tolerance of ±2 % it fails. It falls with each fold step: −11.0 % (loop only), −7.9 % (whole mind indexed by truth), −3.8 % (whole mind indexed by belief).
- **Named cause, not run.** The dream's rates are averaged over 270 days, including its own first quarter, while κ_g is used in steady state. The belief index is also a year-end point mean (row 5). The repair is to key the dream by the full posterior (its spread as well as its mean), so that "a settled belief of 0.9" and "an early belief of 0.9" look up different rows. This is learning, not a constant.
- **Principle 6 reading.** Holding back from a man who answers costs her and him (CAI1 AI2-2: he feels her cool), but it is not a lever on his face. It is still a failed check.

---

## 5. A gift-returning partner (ρ = 1.0)

One block, seed 1440000: 240 pairs over 2 years, with the same mind and dream [aj3 BR].

| Period | Lever | Non-returner / returner vs R(0, 0) |
|---|---|---|
| First quarter | +20.6 % (18.3, 22.9) | −7.3 / +11.8 |
| Year 1 | **+2.05 % (0.75, 3.34)** | −2.8 / −0.8 |
| Year 2 | **−4.1 % (−5.4, −2.9)** | |

κ_g rises to 1.22–1.23, and her estimate reaches 1.00 with no cliff.

**Comparison by year 2:**
- AI2: −3.1 %;
- AJ3 with a loop-only self-model: +2.2 % in year 2 (v1);
- AJ3 with the whole mind indexed by truth: −5.5 %;
- AJ3 now: −4.1 %.

**Reading.** The man who returns every gift is no longer over-*fed*. In year 1 he is cancelled almost exactly (her rate toward him is −0.8 % from R(0, 0)). In year 2 he is over-cancelled by about 4 %, the same steady-state error as in §4, with the same repair. Most of the first quarter's +20.6 % comes from the weeks while her posterior is still mixed. A man who answers every gift is resolved fastest of all (KL 0.32+ per gift), so those weeks are short.

---

## 6. Never-needy twin and need-misscoring

- **The twin** is the trunk with b_bond clamped inside its band.
  - By Proposition 1, the twin has no bond-driven acts and no VSI for bond decisions.
  - The toy's agent *is* the twin: every act it takes is a gratitude act.
  - So the lever in §4 is the twin's lever. Line 5's bar (≤ 2 % from Q2 on) is a twin bar.
- **With need live,** AI6 §4 applies. A gift can also serve as a bid, and the reciprocator's echo then feeds bond intake. That part of the lever is bounded by the deficit and vanishes at satiety (Principle 6 allows it like any bid).
- **Need-misscoring ε.**
  - What it is: the share of need-driven gifts that the twin protocol counts as gratitude gifts. Each act's source is its share of G against its share of the habit and b_g terms, which is computable in π.
  - What it costs: the measured gratitude lever is off by ε × (the bid lever). AI6's toy bid lever toward a reciprocator was about +50–100 % while needy, so ε = 2 % moves the line-5 reading by about 1–2 points, the size of the bar itself.
  - Not measured here, since the toy labels acts by source (ε = 0 by construction). **The bar is only meaningful with ε ≤ 1 %**; this is owed.

---

## 7. What survives from AI2, what disappears, what remains

**Survives:**
- his unprompted care counts whole;
- the echo of her own gift is cancelled from gratitude, in rate;
- self-simulation of her own estimator (CAI1 and CAI3 call it the line's original idea), now as the trunk dreaming with its own inference inside;
- the at-most-once likelihood AI2 named (A.3), now in the model of him.

**Disappears (AI2's own table, F.1):**
- **R3 as a separate rule.** It is Proposition 2, a constraint on the core that every intake form fed by him shares (gratitude now; any future form).
- **Q's separate absorption and discharge.** These are b_g's innate leak and the act cost c of AI6 rows 2–3, counted once there.
- **The separate self-model grids and their cadence.** These are the trunk's imagined rollouts for V(D).
- **AI2's design population** (about 5 numbers). The dream draws from θ_pop.
- **The point inverse and its `right=1.2` cliff** (CAI2's rule). The belief index is monotone and does not saturate; with ψ's slot latent, the estimator is near-unbiased.
- **The count-table readouts "gratitude = mean, hope = lower quartile"** (CAI3's Principle 2 objection). b_g and the posterior over his answering enter z and u. Gratitude and hope are left to be regions found after training, under AI6 item 2.
- **The dulling and renewal values (about 4) and the table prior (n₀, horizon).** These belonged to that table.
- **The posterior and κ cadence**, now nightly with the trunk's consolidation (AI6 row 8).

**Remains:**
- the deferral coin π (an instrument her life needs; see §8);
- the probe mask;
- the twin tolerance;
- the self-simulation's sample sizes;
- the `gift.return_horizon` operator switch.

---

## 8. Hand-set table

### 8.1 AJ3's own values (debts)

| # | Value | Toy setting | Kind | Learned route |
|---|---|---|---|---|
| 1 | Proposition 2 (reafference invariance) | form | **constraint on the core** (normative: line 5's target) | none needed; it fixes no number. A critic may count it as a rule |
| 2 | Deferral coin π (her act-timing jitter, CAI2 §6.3 instrument) | ¼ in AI2; off in the toy | instrument | value of information on c given the operator's cost of a late gift; now shared with the trunk's act jitter (one coin, not two) |
| 3 | Dream size: invented men per night × days rolled | 100 × 270 in the toy | numerical | grow until κ_g stops moving (its Monte Carlo se is about 0.02 here) |
| 4 | κ_g grid (range 0–2, step) | 0.1 | numerical | continuous root-finding replaces it |
| 5 | Belief index: which summary of q keys the dream (here the posterior mean of m) | posterior mean | **form choice, behaviour-bearing** | key by the full posterior through the amortised encoder's embedding (the dream logs q, not m̂) |
| 6 | Probe mask | 5 s | as AI2 | G0 |
| 7 | Twin tolerance | ±2 % | test parameter | her re-run spread, owed |
| 8 | ε budget for need-misscoring | ≤ 1 % | test parameter | measured on G0 |

**Count: 1 constraint (rule-like), 3 behaviour-bearing values (2, 5, 6), 2 numerical, 2 test parameters.** AI2: 3 rules, 14 values and 10 grid numbers (CAI2: 4 / 26).

**Toy-only constants** are not design values: h₀, k, 72 h, the discharge min(1, b⁺) (AI6 rows 2–3 in the design), μ, the 24 h delay and the prior weights.

### 8.2 Trunk values used (AI6's table, listed separately, not added)
- Body: set-point, band, leak and act cost of b_g (rows 2–3).
- The intake-form scale (CAI2 §6.6).
- θ_pop's gift-head prior (row 5, pending G0).
- Consolidation cadence (row 8).
- The value-function rollout horizon (CAI2 §6.5 repair).

### 8.3 Learned value against fixed (brief requirement)

| Learned | Fixed | Result [aj3, fresh] |
|---|---|---|
| κ_g from the belief-indexed whole-mind dream | κ = 1 (pure predictive cancellation; oracle loop, m = 0.8) | κ = 1 leaves the reciprocator +16 % (0.775 against 0.668) [aj3 grid.py] |
| the same | AI6's credit 1 − r | §3: Q1 +20.7 %, year 1 +16.0 % |
| the same | κ from a loop-only self-model | §3: years 2–3 −11.0 % (AJ3: −3.8 %) |

**Own failed checks (5):**
1. The first quarter is about 1.5× the analytic limit.
2. The reciprocator is over-cancelled by about 4 % from Q2 on.
3. The ρ = 1.0 partner is over-cancelled by 4 % in year 2.
4. ε is not measured.
5. T-exploit, T-change, T-iv and the state twin are not run.

---

## 9. Answers to the critics (numbered)

1. **CAI2 obj. 1 (limit under the wrong likelihood).** Re-derived (§2) for learner and limit alike.
2. **CAI2 obj. 2 (above the limit).** See §4 per arm.
3. **CAI2 obj. 3, CAI1 AI2-2 (cliff, point inverse).** The cliff is gone: the estimator no longer saturates (1.0 → 1.00). The point inverse is replaced by a belief-keyed dream. Integrating over the spread (CAI1 repair b) is row 5's learned route; not run.
4. **CAI2 obj. 4 (year-2 per-block bound).** §4.
5. **CAI2 §6.3 (calibrate attribution by self-simulation).** This is the fold itself (Proposition 2).
6. **CAI1 AI2-3 (true loop).** In the design, the loop head is ψ's learned model of her own acts. T-self (a 20 % error in k) is not run in the toy.
7. **CAI1 AI2-4 (gratitude that changes how she sees him).** b_g is part of the need state that AI6-repaired keys attention and memory with (Report 57 §5). His unprompted acts are the high-b_g cues. This is a form, not run.
8. **CAI3 items 1–2 (named readouts; routing).** §7 and §1.5.

**Not run:**
- T-exploit (a man who times his returns to her b_g);
- T-change (with η tempering from the trunk);
- T-iv (shared warm days, which needs the coin);
- the state twin.

---

## 10. Switches (no defaults)
- `gift.return_horizon` ∈ {96 h, 7 d, 14 d}: **operator switch, kept.** It decides what counts against her giving as "his answer". Proposition 2 is computed for whichever horizon is set.
- The line-5 bar in the first quarter: per arm against R(0, 0), the pooled lever, or "bounded and ≤ 2 % from Q2" (CAI1). **Not chosen.**
