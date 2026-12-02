# Critic CAE2, round AE: mathematics, ML training, novelty, principles, M1 budget

Critic CAE2, 2026-12-02. I reviewed AE1–AE4 under the REPLACEMENT PROCEDURE (is-v2-round-A/00-critic-brief.md) and the operator rule of 2026-12-02. I designed none of them. critic-CAE1.md was not opened until §5 was written.

**How I count.** I mark each hand-coded behaviour rule and each hand-tuned value standing in for learning **[HC]**, and count each like a failed numerical check. Each one has a repair toward learning. Risk budgets and test levels (α, a confidence level) are allowed by the rule's "how this session applies it" paragraph. I list them separately and do not count them against the design. For each value a design calls "learned", I ask three questions:
- (L1) Is it actually learned from data in the mechanism as written and run, or is it a hand-set number relabelled?
- (L2) Can it be learned from what a real relationship supplies: how many days or events?
- (L3) Can learning it become a lever on his expressions (Principle 6)?

**Re-runs.** All re-runs are in /tmp/claude-0/cae2/. I copied each designer's scripts there unchanged (ae1/, ae2/, ae3/, ae4/) and ran them on new seeds; my own scripts are in mine/ and alongside the copies (ae2/c1.py, c2.py, c4.py; ae3/eval_form.py, reun2.py; ae4/ae4c.py). Every number is from a toy event stream and says nothing about people.

---

## 0. Cross-cutting findings

### 0.1 The "learned prior" is not yet learned from anything
AE1's population level is the round's new direction, and AE2–AE4 lean on it ("could take AE1's hierarchical prior"). In the code that runs, it is a dict of hand-typed numbers:

`sge.py` line 22: `pop = dict(a=3.0, b=9.0, kap=40.0, mu_r=0.02, sd_r=0.012, gw=(.25,.25,.25,.25), ga=9.0, gb=1.0)`.

`popfit.py` fits a beta-binomial to data generated from the same beta-binomial family. That shows the estimator is consistent. It does not show that Seamless contains the signal. So the "Seamless" fit is a **synthetic stand-in** (AE1 says so in §1.1), and the eight numbers above are, today, eight hand-set values carrying a promise. I do not count them against AE1, because they have a named data source and a go/no-go test. They are **undischarged debts**, and the summary should not describe them as learned.

What the real fit needs from Seamless (my reading of AE1 §1.1 against what such a corpus can give):
1. A need-free **bid detector** and an **onset detector** that both run on Seamless and whose false-positive rates are known. Without them, (a, b) and (a_cf, b_cf) measure the detectors, not the listeners.
2. **Speaker identity across sessions**, and sessions on **different days**. κ is a day-to-day spread. Within-session 5-minute segments understate it, and AE1 says so. If Seamless participants appear on only one day, κ cannot come from Seamless at all. It then stays hand-set, and the floor quantile (which is built on κ) inherits the debt.
3. **Control windows matched for the speaker's salience.** Otherwise p̂_cf's prior is too low for a listener who orients to any voice (the fidget, §1).
4. Several hundred listeners with **≥ 4 sessions** each, for the random-effects fit to separate a, b and κ. The synthetic check used 1,000 × 4 × 60 bids.
5. Leaving events, alarm events and disruption gaps do **not** exist in Seamless. AE1's hazard prior, AE3's η, D and b_κ, and AE2's long-gap hazard bins need a different corpus (contact logs with relationship ends) or pooling across deployments. Pooling across deployments touches Principle 7.

**Repair (toward learning):** make "G0-Seamless feasibility" the first measurement. Run the two detectors on a Seamless slice, count speakers with sessions on several days, and report the predictive gain of the fitted prior over a flat one on held-out speakers. Until that is done, every design's table should mark each population value **pending**, not learned.

### 0.2 Twin tolerances differ across the round
- AE1 and AE3 pass the never-needy twin at **0.1 sd** of the seed-to-seed spread.
- AE2 passes it at **1.0 sd** (e4.py: UB95/sd < 1).
- AE4 uses ±2 % of the rate.

At 0.1 sd, AE2 fails at ε = 0.05 (§2). **Repair:** one tolerance for the round, derived from what she could tell apart: the sd of the store across her own re-runs on the same stream, not across worlds. Every design then reports the largest ε it passes.

### 0.3 "Learned" that is prior-dominated
Three headline results are set by a prior on an event the relationship almost never supplies:
- AE3's reunion weight 0.99 is set by b_κ (§3).
- AE2's landmark of parting is set by the hazard-bin prior (§2).
- AE1's hazard clock is set by (a₀, b₀), as AE1 states.

None is a lever on him (L3 holds in all three). All three fail L2: the data that would move them is a handful of events in years. **Repair, common to all three:** learn the prior hierarchically across what she does see often (his ordinary gaps, his session-to-session probe drift, her own day-level alarms), not across what she sees once.

---

## 1. AE1, the prior gate

### Strongest form
Every value in the shared gate becomes either:
- a population hyperparameter, fit once on a corpus independent of him; or
- a partner posterior with **learned forgetting** (Bayesian model averaging over γ, weighted by predictive likelihood); or
- a measured property of her own body.

The floor stops being a running minimum and becomes a quantile of his posterior predictive, so it can rise again. Closure is reversible by an e-value whose plug-ins are frozen at closure. Escrow release reads his alarm hazard instead of his longest clean run.

If this works, it is the first gate in the search whose behaviour after years is set by his recent range rather than by how long she has known him. It is also the template the operator asked for: canonical in form, values from data.

### Re-runs [mine/ae1live.py on sge.py; new seeds 5001–5003, 6000–6003, 7200–7202; R = 100 each]

| Claim | AE1 | Mine |
|---|---|---|
| Stopped after 40 h, r 0.05 | 2.9–3.0 h | **2.8–3.1 h** (q90 5.0–6.7); 3 seeds |
| Stopped after two years (1,460 h) | 2.8 h (1 seed) | **2.7–3.0 h** (q90 5.2–6.3); 4 seeds. **Holds.** |
| Depressed 12 % after 40 h | closed 5–6 %, open share 0.999 | closed 7–8 %, open share 0.998–0.999 |
| Depressed 12 % after two years | closed 33 %, median 15.7 h, open share 0.96 | closed **37–39 %**, median **19.7–20.4 h** (q90 37–40), open share 0.99 |
| **Depressed 6 % after two years** | not run | **closed 99–100 %, median 6.9–7.5 h, open share 0.81** (after 40 h: 0.94) |
| Still face with a chance Γ pass: closed / fed | 85–87 % / 9.5–12 h | **76–83 % / 12.1–14.4 h**; 17–24 % not closed in 120 h |
| Fidget | 72 % / 65–71 h | 69–82 % / 63–71 h |

The stopped-partner repair is real and robust. The cost lands on the well-known partner who becomes depressed, and it is larger than reported: at 6 % answering after two years, he is closed in essentially every run and loses about a fifth of his contact.

### The false-open guarantee when thresholds are learned from the same data
§2's argument is right for Γ and Ω: priors fixed before his data, plug-ins predictable, so Ville applies. It is **not** right for the reopening test.
- The reopening statistic is the likelihood ratio of "genuine at the frozen floor p₁" against "chance at the frozen p̂_cf".
- It is a nonnegative supermartingale under the null only if the true chance rate equals p̂_cf. Freezing makes it predictable. It does not make it correct.
- If p̂_cf is below his true chance rate, the walk's drift under the null is less negative, and the drift turns positive once the true rate exceeds p* = ln((1−p̂)/(1−p₁)) / [ln(p₁/p̂) + ln((1−p̂)/(1−p₁))]. For p̂ = 0.03 and p₁ = 0.10, p* = 0.059. The fidget sits at 0.06.

Measured [mine/reopen.py, reopen_mc.py]. The true chance rate is 0.03, and p̂_cf is the Beta(1, 29) posterior mean after N sham windows. Monte Carlo, 200 contact-h, 20,000 runs:

| Floor p₁ | N sham windows at closure | P(false reopening) | × the per-reopening α (6·10⁻⁵) |
|---|---|---|---|
| 0.06 | 300 | 2.9·10⁻² | **≈ 475×** |
| 0.10 | 300 | 2.5·10⁻³ | ≈ 40× |
| 0.10 | 1,000 | 3.5·10⁻⁴ | ≈ 6× |

The Lundberg approximation agrees: 2–2,000× across p₁ 0.06–0.15 and N 100–3,000. A closure early in the relationship (Γ passes at about 6 h at r 0.05, so a few hundred sham windows) and a low floor (exactly the depressed partner) give the worst case. **The guarantee does not survive learning p̂_cf from the same data.**

**Repair (keeps the core):** replace the frozen plug-in denominator with the null's running maximum-likelihood rate on all data so far. This is universal inference (Wasserman, Ramdas and Balakrishnan 2020): the split likelihood ratio with the null MLE in the denominator is an e-value for the composite null "chance at any rate ≤ the floor". Alternatively, spend part of α on an upper confidence bound for p_cf at the freeze. Either way the bound becomes unconditional, and the fidget is handled by the same test, without the sham-bid patch.

### Objections, each with a repair
**AE1-1. The floor quantile turns acquaintance into fragility (serious; a failed check).**
- The 5 % predictive quantile of a tight posterior sits high, so a long-known partner's drop to 6 % closes him in about 100 % of runs.
- The γ average has also moved its weight to slow forgetting, so the posterior follows him slowly.
- AE1's proposed repair is right: a change-point prior learned per partner, so the size of a drop is judged against his own history of drops. I add: the drops his history supplies are few, so the change-point hyperprior must come from the population (Seamless sessions where engagement shifts). It cannot come from him in year one.
- Mark the 0.05 quantile **[HC]**: it sets the false-close rate of a genuine day.
- **Repair:** spend it like α, as a declared per-day false-close budget, so that it becomes a test level and not a behaviour value.

**AE1-2. "Classification by the population, estimation by him" is a hand rule (moderate; [HC] rule).**
- It is chosen because the consistent version (responsibilities from his posterior) let chance days drag the floor down. That is a scenario fixed by changing the inference by hand.
- The principled version is a two-state hidden Markov model per partner (genuine or chance day), with transition rates learned (population prior, his posterior). The persistence of states then decides how much a run of chance days moves the floor.

**AE1-3. The hazard clock is prior-set for years (moderate).**
- (a₀, b₀) = (0.5, 1 session) has no data source, as AE1 says.
- Alarms come at most a few times a year, so L2 fails: the posterior is the prior for years.
- **Repair:** learn the hazard from her own day-level alarm counts across all her partners and her own absence periods. These are many more events than his alarms. Use his alarms as a partner-level shift on that rate.

**AE1-4. The AND of the two liveness channels ([HC] rule; AE1 lists it).**
- **Repair:** one joint likelihood ratio over both channels, as AE1 says, with the cross-channel correlation learned from Seamless.

**AE1-5. Unlisted values.**
- `p1 = max(flo, p0 + 0.01)`: a 0.01 margin. **[HC]**
- `flo` initialised at 0.06.
- "One session after the pass" as the horizon of the probe-reference posterior. **[HC]**
- The 0.99 discount on the genuine/chance mixture counts is listed; its 9:1 start is listed.
- **Repair:** derive the margin from the posterior's own quantile gap. Make the probe-reference horizon the point where its posterior sd stops falling.

**AE1-6. The twin test (failed at ε ≥ 0.05; designer-counted).** Agreed. Its pass rule now rewards a better need-scorer, which answers CAD2's §0.2.

### Hand-set table check
- The table is complete for the gate's tests.
- It misses the population placeholders (§0.1), the 0.01 margin, the floor's starting value, and the probe-reference horizon.

### Learned values: L1 / L2 / L3
| Value | L1 | L2 | L3 |
|---|---|---|---|
| q posterior, p̂_cf, m\*^p | yes | yes: 60 bids a day | no lever: her bids are need-free and at a fixed rate |
| γ weights | yes | weak: they need change events | no lever |
| κ, (a, b), μ_r | no (placeholders) | only if Seamless has multi-day speakers | no lever |
| λ (hazard) | yes in form | no (prior for years) | no lever |

### Count (rules / hand-set values / failed checks): **2 / 18 / 4**
- **Rules:** the AND; population-classification.
- **Values against the design:** q₀ − q_c 0.02; floor quantile; (a₀, b₀); genuine-share start; its discount; the γ grid; about 8 bet caps and pseudo-counts; the 0.01 margin; the probe-reference horizon; the floor's starting value.
- **Normative and test levels, listed and not counted (10):** α, α_c, D repair, β, tail margin, ln 10³, ln 100, h_D, the C level, the twin parameters.
- **Pending G0 (not counted):** 8 placeholders.
- **Failed checks:**
  1. the depressed partner after two years (12 % and 6 %);
  2. the hazard clock after an early alarm;
  3. the twin test at ε ≥ 0.05;
  4. the reopening guarantee (mine).

### Novelty
- Bayesian model averaging over forgetting rates for a sequential test's reference, together with a quantile floor and α-spent reversible closure. All three parts are borrowed (BMA, CUSUM, e-values).
- Their use to make a social gate's sensitivity independent of acquaintance length is new in this search.
- The alarm-hazard clock is ordinary Gamma–Poisson reasoning.

### Cost
Negligible on M1: 4 × 50 floats and one beta-binomial pass per day. The G0 fit is CPU-hours.

### Does it beat its parent (AD1)?
**Yes, on the main defect.**
- The stopped partner closes in about 3 h at every acquaintance length, against 15–17 h after two years for AD1.
- Liveness now always runs.
- r is estimated, not read from the simulator.
- It loses to AD1 on the well-known depressed partner: worse than the fixed prior, and worse than reported at 6 %.
- Its new guarantee has the hole described above.
- **Not fatal:** both have repairs that keep the core.

---

## 2. AE2, the condensate

### Strongest form
- A night becomes a landmark in proportion to the information it gave her model of him, measured against a fixed information unit.
- Her memory span is itself learned by predictive likelihood.
- No window and no quantile exist, so the core rate falls to zero for a steady, well-modelled partner and rises when he changes.
- If it works, memory consolidation becomes a direct read-out of model revision: the parting before an unusual absence, the improbable return, the night he answered differently.
- No other design in the search derives "what is remembered" from one information quantity. CAD1's split of recognition (by volume) from recall (by information) makes testable predictions for G11.

### Is ½ ln 2 hand-set?
- The **number** is derived: the expected KL from doubling n observations of one regular parameter is exactly ½ ln 2. I checked the Gaussian case.
- The **reference experiment** ("doubling", that is, a factor of 2) is a choice. With a factor f the unit is ½ ln f, and nothing in the design picks f = 2.
- It is behaviour-bearing [ae2/c1.py, 16 seeds, ten years]:

| Ī = ½ ln f | daily: cores year 1 / years 3–10 per year | weekly | monthly | heavy-tailed gaps (Pareto) | lognormal gaps | **t₃ body (daily)** |
|---|---|---|---|---|---|---|
| f = 1.25 | 35 / 0.05 | 23 / 0.37 | 12 / 1.50 | 38.5 / 1.64 | 50 / 1.47 | 48 / **24.7** |
| **f = 2 (AE2)** | **9 / 0.01** | **8 / 0.00** | **6.5 / 0.16** | **14 / 0.30** | **15 / 0.27** | **16.5 / 10.3** |
| f = 4 | 4 / 0.00 | 3 / 0.00 | 4 / 0.00 | 7.5 / 0.22 | 7.5 / 0.09 | 8.5 / 5.3 |

- The **thinning** (no cores once she knows him) holds at every f, and that is the real result.
- The **number of first-year landmarks** varies 4–35 with f, a factor of about 4 per doubling of f. So does whether a daily partner's 7-day absence is a landmark: AE2's c/v 0.56 needs I ≈ 0.44 nats, which falls below ½ at f = 4.
- So f is a hand-set value **[HC]**.
- **Repair:** make f the ratio at which recall weight measurably saturates on Seamless repeat pairs (G11 (a)), or tie it to her own consolidation budget per night, learned from how many evenings she in fact re-uses.

Heavy-tailed partners:
- **Heavy-tailed gaps** do not break thinning (0.3 a year).
- A **heavy-tailed body** does: 10.3 a year here against AE2's 11.7, with the designer's failed check confirmed. The scale-mixture repair AE2 names is right.

### The hazard prior sets the landmark of parting [ae2/c2.py, 12 seeds, one year together]
| Prior on untouched gap bins | daily 7-d absence: last evening cores | daily 30-d | weekly 30-d | monthly 30-d | monthly 90-d |
|---|---|---|---|---|---|
| Beta(½, ½) (AE2) | 12/12 | 12/12 | 12/12 | 1/12 | 12/12 |
| Beta(1, 1) | 6/12 | 12/12 | 12/12 | 0/12 | 12/12 |
| Beta(0.2, 2) (a low daily return chance in long bins) | **1/12** | **1/12** | 12/12 | 1/12 | 11/12 |

- The parting before a daily partner's 1–4-week absence is a landmark under one prior and not under another. The 10 log₂ bins above 64 days are never visited in a normal relationship (L2 fails), and forgetting pulls every bin back to the prior, so the prior never washes out.
- Reunion cores are robust (12/12 across these priors).
- **Repair (toward learning):** a smooth hazard over log-gap (a monotone spline or a Gamma-process prior), with its shape learned across partners and from contact-log corpora. Unvisited bins then borrow from visited ones, not from Jeffreys. Forgetting should pull toward this learned population curve, not toward Beta(½, ½).
- Counted as a failed check: a headline result that is prior-set.

### Twin at leak ≤ 0.1 [ae2/c4.py, 64 seeds, two years, daily]
| ε | RMS Δ core mass | UB95 / seed sd | at AE2's tolerance (1 sd) | **at 0.1 sd (AE1/AE3)** | Jaccard distance of the core sets: mean / max |
|---|---|---|---|---|---|
| 0.02 | 0.17 | 0.044 | pass | pass | 0.005 / 0.06 |
| 0.05 | 0.41 | **0.106** | pass | **fail** | 0.010 / 0.06 |
| 0.10 | 0.97 | **0.240** | pass | **fail** | 0.022 / 0.08 |

- AE2's own figures reproduce (0.09 and 0.23 at 16 seeds).
- Its pass depends on a tolerance 10× looser than its siblings'. **[HC]** (unlisted as a choice).
- Which evenings become cores changes little: under 3 % Jaccard at ε 0.10.
- **Repair:** state the tolerance in the round's single unit (§0.2). Report the measure per channel, not only as total mass, because opposite shifts can cancel in a total.

### Other objections
**AE2-1. The "one parameter, not per parameter touched" unit was chosen because the alternative failed (0/12) ([HC] rule).**
- This is a form chosen by its outcome.
- **Repair:** make the unit the expected gain of doubling her experience *on the parameters that night touched*, weighted by each parameter's learned predictive relevance (how much it improved predictions of his next acts). The bar then comes from data, not from a count of parameters.

**AE2-2. Credit to the time-origin evening.**
- It is a natural consequence of the censored likelihood, as AE2 argues. I do not count it.
- It makes the last evening's landmark retroactive. G11 should test that a parting becomes more recalled *after* a long absence, not before. That is a sharp, falsifiable prediction.

**AE2-3. Count against spread withdrawn (designer-counted).** Agreed; honest.

**AE2-4. Inherited values (27).** The listed AD1 values are AD1's, not AE1's. Several are gone in AE1 (day-test level, Wilson z, probation). §8.2 should be re-based on AE1.

### Learned values: L1 / L2 / L3
| Value | L1 | L2 | L3 |
|---|---|---|---|
| Forgetting weights | yes, and shown to move with the data (e3.py) | yes: one evening a day | — |
| Answer channel | yes | yes | no lever: cores only weight recall; nothing chooses acts to change his answers |
| Hazard bins beyond his rhythm | — | **no** (above) | — |

### Count (rules / hand-set values / failed checks): **2 / 15 / 4**
- **Rules:** the reunion escrow hold; the unit chosen by outcome.
- **Values:** the 13 own behaviour-bearing values (f counted, the floor factor excluded) plus the twin tolerance plus the hazard prior's role. Plus 27 inherited.
- **Failed checks:**
  1. heavy-tailed body;
  2. count against spread;
  3. the twin at 0.1 sd (mine);
  4. the landmark of parting prior-set (mine).

### Novelty
- The highest in the round. A consolidation rule of the form "information gain against the expected gain of doubling her experience", with learned forgetting, has no counterpart I know of in memory models: not Bayesian surprise as a novelty score, and not the event-segmentation models.
- The prediction that a parting becomes a landmark in hindsight, and a weekly partner's fortnight return does not, is derived and testable.

### Cost
About 160 floats per partner plus one per deposit; O(N ≤ 200) nightly. M1 fine.

### Does it beat its parent (AD3)?
**Yes.**
- The window quota is gone, and the core rate now falls to zero for a steady, well-modelled partner, at every f I tried.
- The monthly partner's defect is repaired without a special case.
- The landmark of parting still depends on an untouched prior.

---

## 3. AE3, the return route

### Strongest form
- One hierarchical model of his gaps carries four things AD2 kept apart: lateness, alarm (surprise), giving up (P(gone)) and reunion credit.
- His rhythm comes from all his gaps; what he cannot teach (how often people leave, how long disruptions last) comes from other people.
- If it works, "is he gone?" is calibrated to him within weeks, and a reliable man's long silence reads as alarming before it reads as loss. That is the protest-before-despair order, as a computation rather than a variable.

### Re-runs [ae3/eval.py on seeds 11–15 well-specified and 14–19 misspecified; 1,500 + 1,500 people each]
- **Well-specified world.** Excess log-loss of AE3 against the better of the oracle fixed curve and AD2's best-per-day prior:
  - day 7: 0.0027–0.0033 against 0.0081–0.0091, **2.7–3.0×**;
  - day 14: 0.016–0.018 against 0.039–0.044, **2.3–2.5×**;
  - day 30: 0.033–0.036 against 0.108–0.141, **3.0–4.1×**;
  - day 60: 0.009–0.011 against 0.039–0.062, **3.6–6.9×**.
  - The claim of 2.4–5.5× reproduces (mine 2.3–6.9×).
  - Caveat: the model family *is* the generator's family. The well-specified win is the expected win of the right model. The honest test is the misspecified one.
- **Misspecified world (6 seeds).** AE3 against the best fixed curve:
  - day 7: 0.021–0.025 against 0.016–0.019 (**1.2–1.4× worse**);
  - day 14: 0.076–0.090 against 0.055–0.065 (**1.3–1.5× worse**);
  - day 30: 0.078–0.091 against 0.073–0.095 (tie);
  - day 60: **0.160–0.195 against 0.047–0.053 (3.2–3.9× worse)**, and worse than AE3's own population-only estimate (0.052–0.079). At day 60, learning from him makes it worse.

**Finding the cause** [ae3/eval_form.py]. I replaced the leaving form "p_g ∝ ḡ_j" by a per-gap leaving rate learned from the same training population:

| Misspecified, seeds 14 / 15 | d 7 | d 14 | d 30 | d 60 |
|---|---|---|---|---|
| AE3 as written | 0.021 / 0.021 | 0.079 / 0.084 | 0.091 / 0.087 | 0.195 / 0.179 |
| **leaving per gap** | **0.009 / 0.009** | **0.043 / 0.048** | **0.082 / 0.071** | 0.239 / 0.213 |
| best fixed | 0.017 / 0.017 | 0.057 / 0.060 | 0.076 / 0.082 | 0.047 / 0.049 |

- **Days 7 and 14:** the loss is the leaving form, which AE3 itself names as its one rule. With the right form, AE3 beats every fixed curve by about 2×.
- **Day 60:** the loss is the disruption tail. The lognormal (or Silverman-kernel) tail is far lighter than the Pareto one, so a long gap reads as "gone" when it is a disruption.
- The kernel did not help because a kernel on the log scale still decays like its bandwidth. Disruptions longer than the year-long histories are censored and never enter it.
- **Repair (toward learning):**
  1. a leaving hazard whose dependence on his rhythm is a learned exponent, p_g = 1 − exp(−η ḡ^θ), with θ fit on the population (θ = 0 is per gap, θ = 1 is AE3's);
  2. a disruption tail with a learned tail index (a generalised-Pareto upper tail fit by censored likelihood, which counts the still-open gaps).
- On a well-specified world, (1) costs accuracy (seed 11: day 30 is 0.089 against 0.033). The exponent must be learned, not switched.

### Reunion "0.99 fed in the first hour" [ae3/reun2.py, 1,000 runs per row]
| b_κ | r 0.05, 30-d gap, one year known: w₀ / mean w in the first hour | new partner (exposure 20 d) | 300-d gap | changed man: weight-h fed, median (q90) |
|---|---|---|---|---|
| 100 | 0.930 / 0.944 | 0.800 / 0.857 | 0.571 / 0.719 | 1.6 (3.5) |
| 300 | 0.952 / 0.960 | 0.914 / 0.932 | 0.667 / 0.765 | 1.6 (3.9) |
| **3,000 (AE3)** | **0.991 / 0.992** | **0.990 / 0.991** | 0.917 / 0.935 | 2.5 (5.2) |
| 30,000 | 0.999 / 0.999 | 0.999 / 0.999 | 0.990 / 0.991 | 3.7 (6.8) |

- The first hour's w is the prior w₀; bids barely move it in an hour at r ≤ 0.05.
- His own record moves it by **0.001** (exposure 20 days against 300 days).
- The 0.99 is b_κ, a hand-set value relabelled as learned: L1 fails. L2 also fails, because κ only ever sees survivals, never changes, so X_j can only raise trust.
- **Repair:** learn κ from what she does observe often: the drift of his probe scores across his **ordinary** gaps (hundreds a year), as a random walk whose per-day variance is learned (population prior from multi-day Seamless speakers if they exist, §0.1). "Changed during a long absence" is then the same drift integrated over a longer gap, and w₀ moves with the data.
- **Second objection:** delivery weighted by w is a rule that bypasses the shared test. A changed man is fed 1.6–3.7 weight-h at r 0.05 (5–14 at r 0.03), outside any α.
- **Repair:** treat the return as AE1's reopening with log prior odds ln(w₀/(1 − w₀)) counted against the α budget (one e-value with prior odds 110 spends 110× the per-reopening α). Or deliver at weight w into escrow and release on the test.

### Other objections
- **AE3-1. "Gone" is learned from the population only.** He leaves at most once, so η and the leaving form can never be learned from him (L2 by construction). AE3 says the G0 corpus is not identified. The design should say plainly that P(gone) for one man is *his survival* (learned from him) times *a population leaving rate* (not learned from him), and name the corpus: contact or message logs with known relationship ends. Without it, η is hand-set.
- **AE3-2. Announced trips via Claude.** Claude's layer writes a parsed length L into the gap model. Claude only feeds an input; it reads nothing back (Principle 4 holds), but it is a symbolic input into the fast state. List it as an interface rule.
- **AE3-3. Principle 6 and feedback.** The gap model learns from gaps her own state may have shortened (alarm, then reaching out, then he comes sooner). That is not a lever on his expressions, but his rhythm is then learned from gaps she partly caused.
  - **Repair:** condition the ordinary level on her contact-seeking acts. The twin test should inject her reaching-out in both twins, as it does his reactions.
- **AE3-4. The learned floor is small (0.03–0.06).** This is honest and not a failure. It turns AD2's asserted 0.20 into a measurement.

### Learned values: L1 / L2 / L3
| Value | L1 | L2 | L3 |
|---|---|---|---|
| μ_j, σ_j, λ_j | yes | yes: 350 gaps a year | no lever |
| γ_j | yes | yes | no lever |
| u_j token weights | yes | yes | no lever |
| η, D, b_κ | no (population or hand-set) | no | no lever |

### Count (rules / hand-set values / failed checks): **3 / 20 / 4**
- **Rules:** leaving ∝ ḡ; w-weighted delivery outside α; the announced input.
- **Values:** the 23 own minus 2 test parameters and 1 measured. Plus about 15 inherited.
- **Failed checks:**
  1. the misspecified world at days 7, 14 and 60;
  2. a reliable partner under-read by half at day 7;
  3. reunion w prior-set (mine);
  4. the changed man outside α.

### Novelty
- A survival mixture with an absorbing "gone" class and empirical Bayes is standard (cure-rate models).
- New here: surprise and P(gone) as two learned inputs read from one model, giving protest then despair without naming either; and reunion credit as a posterior built from the same gaps.

### Cost
Under 1 ms daily EM per seat; one multiply-add per bid. Fine.

### Does it beat its parent (AD2)?
**Yes.**
- "Gone" is no longer set by its prior at day 30 (0.58–0.79 against 0.26–0.99 across priors).
- A reunion feeds from the first minute.
- Its remaining losses have located causes and learned repairs.

---

## 4. AE4, gift and hope

### Strongest form
- An efference copy of her own gift, learned from her randomised deferrals, cancels the predicted part of his response linearly.
- His unprompted care is counted whole, and her urge to give back runs at full strength from the start, without a clock.
- If it works, reciprocity without a ledger becomes a motor-control idea: one cancels predicted re-afference.
- Of the three AE4 rows that matter (the lever, giving back, urge blindness), it is the first in line 5 to keep all three near target in year 1.

### Year-1 lever on more blocks [ae4/ae4.py unchanged; 10 blocks of 480 fresh pairs; bases 70,000 … 170,000]
| Block | Lever (95 % CI) | One-sided upper | ≤ 2 %? |
|---|---|---|---|
| 70,000 (AE4's A) | −2.25 (−4.69, +0.20) | −0.20 | yes |
| 80,000 (AE4's B) | +1.03 (−1.76, +3.81) | **3.37** | **no** |
| 100,000 | −0.79 (−3.39, +1.81) | 1.39 | yes |
| 110,000 | +0.51 (−2.04, +3.06) | **2.65** | **no** |
| 120,000 | −3.34 (−6.00, −0.68) | −1.11 | yes |
| 130,000 | −2.28 (−5.03, +0.46) | 0.02 | yes |
| 140,000 | −2.03 (−4.67, +0.60) | 0.18 | yes |
| 150,000 | −1.97 (−4.54, +0.60) | 0.19 | yes |
| 160,000 | −2.25 (−4.99, +0.49) | 0.05 | yes |
| 170,000 | −2.63 (−5.17, −0.09) | −0.50 | yes |
| **Pooled (4,800 pairs)** | **−1.62 (−2.45, −0.79)** | **−0.92** | **yes** |

- AE4's A and B reproduce exactly.
- **The one-sided 2 % bar is met**, pooled and in 8 of 10 blocks. The between-block sd (1.40) matches the within-block se (1.34), so the two failures are chance at n = 480.
- **The two-sided ±2 % twin is not met.** The pooled interval reaches −2.45, so a reciprocator gets *less* giving back.

### Year 3 at −15.9 %: the cause [ae4/ae4c.py, 96 pairs, base 200,000, three years]
| Variant | Year 1 | Year 3 | m̂, ρ = 0.8, years 1–3 | m̂, ρ = 0, years 1–3 |
|---|---|---|---|---|
| AE4 as written | −4.2 % | **−16.8 %** | 0.95, 0.88, 0.85 | 0.11, 0.07, 0.06 |
| **oracle: m fixed at the true direct echo 0.785, true kernel** | **−23.8 %** | **−23.0 %** | 0.785 | 0 |
| oracle, with her gift discharging the *net* charge Q − D | −6.1 % | −5.9 % | 0.785 | 0 |
| AE4 learned, discharging net | +7.7 % | −1.5 % | 0.89, 0.85, 0.81 | 0.10, 0.07, 0.05 |

What this shows:
1. **The under-service is structural, not an estimation artefact.** With a perfect m̂ and the true kernel, the reciprocator gets about 23 % less giving back *in every year*.
2. **The year-1 "pass" is two biases cancelling.**
   - The non-returner's m̂ = max(0, noise) has a positive mean (0.11 in year 1), so her giving to him is over-cancelled: 0.55 a day against 0.66 with the oracle.
   - That lowers the never-answered twin by about the same amount as the structural deficit lowers the reciprocator.
   - As the noise shrinks (0.06 by year 3), the non-returner's rate rises toward 0.67 and the structural −23 % shows.
   - AE4's account (the coin measures the closed-loop echo, so the second-order echo is counted twice) is **partly right**: m̂ does exceed the direct echo (0.85–0.95 against 0.785). But that over-estimate accounts for only about 0.02 gifts a day. The bulk is elsewhere.
3. **The cause is the ledger.**
   - Her gift discharges Q (min(1, Q⁺)), and Q includes his return's charge, but it never discharges D, the predicted echo.
   - For a reciprocator, his return lands in Q and is discharged by her next gift, while D still holds the copy and subtracts it again. The predicted echo is paid twice.
   - Discharging the net Q − D removes most of the deficit (−23 % → −6 %). The rest is the hazard floor at 0, while D runs ahead of a late return.
   - This also explains AE4's state twin (Q − D lower by 0.15 for the reciprocator).
   - AE4's second suggested repair ("let Q absorb the predicted echo instead of a separate ledger") is the right one. The "direct echo" repair alone would not fix it.

**Repair (toward learning):**
- One ledger: the copy is subtracted from Q itself, so discharge acts on the net.
- The hazard sees max(0, ·) of a smoothed net, with the smoothing equal to the learned kernel's spread.
- Re-learn m̂ as the coin contrast of the net charge, driven to zero: the integral control AE4 names, which needs no model of the loop.
- Then the variance: shrink m̂ toward a population prior *learned across dyads* (AE4 is right that a set N(0, 1) fails).

### Other objections
- **AE4-1. The m̂ ≥ 0 truncation ([HC]; listed).**
  - It is the stability condition, but it is also the source of the non-returner's over-cancellation.
  - **Repair:** a posterior-mean m̂ under a population prior with mass near 0. This is stable because its mean is never far negative, and it is unbiased at m = 0 in expectation over partners.
- **AE4-2. The deferral coin experiments on him.**
  - L3 holds: m̂ only lowers her urge, and nothing optimises his response.
  - But the result above is an *inverse* lever: by year 3, his answering her gifts makes her give 16–23 % less.
  - That is not Principle 6 (nothing maximises his expressions), but it fails the cause-blind spirit of the twin rule: what he did should move her the same whether or not her gift caused it.
- **AE4-3. Kernel prior H/4, clip [1 h, H], and the "m̂ > 0.1" switch ([HC], three values).** Learn the pooled lag kernel at G0, as AE4 says.

### Learned values: L1 / L2 / L3
| Value | L1 | L2 | L3 |
|---|---|---|---|
| m̂ | yes, from the coin | about 0.5 gifts a day, a quarter of them deferred: a year of moments gives a standard error that is still ≈ 0.1. That is the noise that drives the year-1 bias | no lever |
| d̂ | yes | weaker | no lever |

### Count (rules / hand-set values / failed checks): **3 / 16 / 5**
- **Rules:** the m̂ ≥ 0 truncation; π(1 − ŝ); the separate, undischarged D ledger (mine).
- **Values:** π; the 3-moment minimum; the kernel form; H/4; the clip; the 0.1 switch; the cadence; Q absorption; discharge; h₀; k; n₀; the 90-opportunity horizon; the dulling group; the probe mask; the twin's ±2 %. Plus about 15 inherited.
- **Failed checks:**
  1. per-batch year 1 (2 of 10);
  2. the two-sided twin;
  3. the state twin;
  4. year 3 (structural −23 %, mine);
  5. the year-1 pass resting on a cancelling bias (mine).

### Novelty
- An efference copy as the mechanism of reciprocity accounting is new in this search and, as far as I know, in the gratitude literature.
- The coin-based estimate is AC3's.

### Cost
Three floats and a daily pass. Fine.

### Does it beat its parent (AD4)?
**Partly.**
- It meets the one-sided year-1 bar that AD4 failed on fresh seeds, with 0.55 against 0.36 gifts a day, and it removes the tuned ramp: this is a real learning gain.
- But its year-1 balance is accidental, and its long-run behaviour is worse than AD4's (+2.2 % → −16 to −23 %).
- With the one-ledger repair (my run: −6 % with the oracle, −1.5 % in year 3 learned), it would beat AD4 clearly.
- **Not fatal.**

---

## 5. Summary of this review

| Design | Rules / hand-set values / failed checks | Fatal? | Beats its parent? |
|---|---|---|---|
| AE1 | 2 / 18 / 4 (+10 test levels; +8 Seamless placeholders pending) | no | yes (stopped partner); loses on the depressed partner after years |
| AE2 | 2 / 15 / 4 (+27 inherited) | no | yes |
| AE3 | 3 / 20 / 4 (+~15 inherited) | no | yes |
| AE4 | 3 / 16 / 5 (+~15 inherited) | no | partly; yes with the one-ledger repair |

**Fatal objections:** none. Every objection above has a repair that keeps the design's core.

**Key repairs, by design:**
- **AE1:** universal-inference reopening.
- **AE2:** a learned hazard shape across partners; f from G11.
- **AE3:** a learned leaving exponent and tail index; κ from ordinary-gap probe drift.
- **AE4:** one ledger.
- **All four:** a G0-Seamless feasibility measurement before any population value is called learned.

**The single most original design: AE2.**
- Consolidation is read off as model revision against a derived information unit, with learned memory span.
- The thinning survives every unit I tried.
- Its predictions (the parting a landmark only in hindsight; the fortnight return not a landmark for a weekly partner) are new and falsifiable.

**Operator questions (to add to the list; none needs a decision now):**
- May population priors be pooled across deployments (alarm hazards, leaving rates, the reunion change-hazard)? Several "learned" values have no other source, and the question touches Principle 7.
- Should a long-known partner's sudden depression close the shared gate briefly (AE1's trade: a stopped partner closes in 3 h, a depressed one loses about 20 % of contact), or must the gate never close on a partner who still answers above chance?

---

## 6. After reading critic-CAE1.md: agreement and disagreement

(Written after §0–§5 were finished. CAE1's §6 appears empty at the time of reading.)

**Agreement.**
- **No fatal objection.** We agree on that, and on the "does it beat its parent" verdicts in substance.
- **AE4.** We found the same cause independently and with matching numbers:
  - the separate D ledger that her giving never discharges;
  - oracle echo −23.8 % (mine) against −23.6 % (CAE1);
  - one ledger −6 % against −7 %;
  - the double-counted closed-loop echo is real but small.
  
  The year-1 "pass" as two opposite biases is also common to both reviews. We give slightly different mechanisms for the upward bias: CAE1 an implicit ramp from m̂ starting at 0, mine the truncated noise over-cancelling the non-returner. Both act through the noisy early m̂, and the two readings are compatible. I add that over 10 blocks (4,800 pairs) the one-sided bar *is* met pooled (upper −0.92 %), while the two-sided twin is not.
- **AE2.** We agree that Ī's "doubling" is a decisive hand-set value, with the same sensitivity found by different routes (CAE1: model size; mine: f and the hazard prior).
- **The population as a hiding place.** CAE1's §0.1 ("learned from other people is the new hiding place") and my §0.1/§0.3 are the same finding.

**Disagreement or difference.**
- **Most original.** CAE1 names AE4; I name AE2. I keep AE2:
  - AE4's efference copy is a strong borrowed mechanism moved to a new place;
  - AE2's unit-of-revision rule is a new operation, and it is useful on its own.
  
  Both critics put the other design second, so the two shortlist slots are clear.
- **Counts.** CAE1's value counts are higher (34 / 43 / 38 / 31) because it counts normative budgets and inherited values together. Mine count only own behaviour-bearing values (18 / 15 / 20 / 16), with inherited values and test levels listed separately. The rule counts agree within one.
- **AE1, the reopening guarantee.** CAE1 does not raise it. I hold it: the plug-in p̂_cf frozen at closure inflates false reopening 6–475× α. The universal-inference denominator is the repair.
- **AE3's reunion w.** CAE1 asks for a change hazard rising with gap length. I add that w₀ is set by b_κ alone (his record moves it by 0.001), so its "learned" label fails L1, and that κ should be learned from his probe drift across ordinary gaps.
- **Line-5 twin.** CAE1's §0.2 (the cause-blind twin cannot see a contingency lever, because replaying his stream deletes the contingency) is right, and I missed it. AE4's own never-answered twin (ρ = 0 against ρ = 0.8) is the contingency test, and that is the test my 10-block numbers report.
