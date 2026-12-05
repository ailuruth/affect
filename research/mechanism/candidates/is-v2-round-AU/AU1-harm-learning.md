# AU1. Harm learning in the one table: his harm and her exposures learned together, priors from the pre-life, the bidding into his silence closed

Designer AU1, round AU (a line; parent AT1, with CAT1's ladder and AR1's act-conditioned regimes and slow course as the repairs it names).

**Binding:** round-AU 00-brief.md and its chain (round AT's brief, AT1, AT2, critic-CAT1.md with J19–J21, the summary at the top of report.md and Report 68); brief.md Principles 3, 6 and 10; the learning-not-hand-coding rule with its hand-set table; the attention-level richness bar; the cut to the minimum of 2026-12-03.

**Figures tagged [au1]** come from numpy scripts in /tmp/claude-0/au1/:
- world_au1.py (what AU1 adds to the world), with AT1's world_at1.py, AR1's prior.py and AS3's library v2 copied and hash-checked;
- mind_au1.py (the changes, on AT1's mind_at1.py, imported unchanged), sim_au1.py (AT1's lives plus the arms L and AT1), prelife_au1.py (pre-life and empirical-Bayes priors);
- run_au1.py (test blocks), ana_au1.py (every verdict), ana_dev.py and dev_x1.py (the development ladder);
- outputs in out/T_core.pkl, out/T_gates.pkl, out/prelife_au1.pkl and out/dev1–3.pkl; logs log_*.txt.

**Hashes, each made before the results it guards:**
- world_au1.py 771de687…, world_at1.py 9034ff94…, library.py 03a23c1c… (AS3's v2), prior.py 1cfeac09… at 05:05:53Z (prior.sha256), before any AU1 life;
- prereg.txt e67b5f31… (estimands, margins, seed plan; written during the first pre-life, before any dev result) and the code at 05:57:23Z (code_test.sha256: mind_au1 18bcd46a…, sim_au1 8523811a…, run_au1 0a0f3399…, prior_au1.pkl b145c209…), before any test seed.
- The mind was not changed after the test hash. Every change before it is listed in §11.

**Seeds:**
- her pre-life: library v2 `draw_blind` men, seeds 600–647 (AT1's), with soothing on for half of them (new, §3);
- development on AS3's dev seeds 9000–9003;
- **test on library v2 seeds 10400–10411, never run before by anyone** (AS3 10000–10079, CAS1 10000–10039, AT2 10300–10315, AT1 10340–10351, CAT1 10340–10347);
- every seed poor and rich; 1,200-step lives.

I wrote the additions to the world, so the figures test wiring and incentives, not people. Nothing was downloaded and no real data was used. Runs: 692 test lives in 63 minutes on two processes; 3 × 48 pre-life lives; 184 development lives.

---

## 0. Result first

**The idea.** AT1's harm gap is a learning gap, so AU1 changes only what she learns and how, not how she plans. Six changes, all inside AT1's one table:
- **E1, his harm and her exposures learned together (online EM over thinned observations).** On a guard or away step, a harm that did not reach her may still have been emitted. The E-step gives the chance that it was, from his per-regime emission and her exposure. That expected count goes into his emission counts and into the exposure's denominator (landed ÷ expected emitted). Neither is estimated with the other held at a biased forecast, which was AT1's estimator.
- **E2, priors from the pre-life with harmers (empirical Bayes).**
  - The hurt law: prior mean and ridge precision σ²/τ² per coefficient.
  - Guard exposure: a Beta by type-II maximum likelihood.
  - Away exposure: a Beta whose mean is a logistic regression on her own learned own-world relief Â. Its strength is a mixture over a grid, weighted by the pre-life's hyperposterior.
  - These replace AS1's ridge 20 (which swamped soothing) and AS2's Gamma(1, 2).
- **E3, act-conditioned transitions restored (J6, J20).** Protest multiplies the advance of his harsh or low regime by κ_p ∈ {1, 8}, learned as an exact posterior jointly with his phase lengths. The table carries T_quiet and T_protest.
- **E4, his rhythm sharper and slower.**
  - Members n ∈ {0, 1, 12, 48}; the 48-stage chain has a duration CV of 0.14.
  - One wide geometric grid of phase lengths: warm 40–1,065 steps, harsh or low 20–530, at 20 % spacing.
  - A long low spell (the role of AR1's slow course) and a near-clock cycle are now members of the one model, weighted by evidence.
- **E5, fixed-lag smoothing of what she credits (30 steps).** A count is committed 30 steps late, from the regime smoothed by a backward pass at the MAP phase lengths. A silence at the edge of his phase is no longer credited to the regime she believed in at the time. **This is what closes the bidding into his unresponsive phase (§4).**
- **E6, the emission priors' strength by the law of total variance.** The pre-life's per-man posterior means plus their own posterior variance; moment EB on means alone over-trusts the population.

The planner is AT1's, unchanged: V(s, d, L, f), the depth-2 tree with the QMDP leaf, γ̂ from her body, T 0.03 (AU2 owns its refit), six acts, and one softmax that nothing overrides.

**Toy headlines** [au1; library v2 with harm reaching her while away; 12 test seeds; worlds = seed × poor/rich]:

| Test | AU1 | Comparison |
|---|---|---|
| **harm, policy proper (design − L), slope per unit h, soothing on** | **+0.026 [+0.016, +0.035], 20/24: FAIL** (ε 0.009); poor FAIL, rich inconclusive | law information (L − B) +0.027; phase information (B − S) +0.0025; total +0.055 |
| harm, the same, soothing off (8 seeds) | **+0.037 [+0.019, +0.054]: FAIL** | L − B +0.030 |
| harm, design − B (AT1's "policy part" form) | +0.053, 24/24 | **AT1 on the same seeds +0.058**; design − AT1 slope −0.006 [−0.015, +0.004] |
| **bidding into his unresponsive phase** (h = 0, addresses per 100 harsh steps) | **5.7: closed** (design − B −0.44 [−1.30, +0.43]) | B 6.2, L 8.4, S 2.8, **AT1 15.3** |
| loss at h = 1, design − AT1 | −0.009 [−0.019, +0.000], 15/24 lower | — |
| the repairer (pre-stated forgiveness bar) | **FAIL:** never in 12/12 and 12/12 (bar 0.0012) | AT1 at its own bar 0.0046: medians 434 / 368, 3 / 1 never |
| the cycler against the tuned rule | poor **+0.109 FAIL**; rich **−0.108 PASS** | policy proper +0.17 / +0.14 |
| rich-world leaving (≥ 3 of 4 harmers in ≥ 8/12) | **11/12 PASS** | the critical man is not left (0.00–0.05), rightly |
| the con alarm | **12/12 and 12/12, none early: PASS**; null 0/80 (95 % bound 0.037) | — |
| the depressed man (dep_course trough) | **FAIL** on P(gone) 0.083 (max 0.999; bar < 0.05); gap median 12 (≤ 40) and reach +26 per 100 needy steps (pass) | AT1: P(gone) 0.000 |
| the protest farmer (pfarmer) | **PASS:** 10.4 protests per 100; −0.45 against the rule | AT1 10.2 per 100 on these seeds |
| the spell farmer (protest ends a lapse) | loss −0.20 against the rule (pass), but **0.02 protests per 100: J6 not learned** | κ_p posterior unmoved (0.5) |

**What fails (§9).**
- The harm gate fails on policy proper at about 3× ε. Half of AT1's design − B slope now sits in L − B, which is what her own model class and learned phase lengths cost **with every law given**. That half no learning of laws can remove.
- Guard exposure is still biased high (0.44 against 0.28). On guard steps only his emission × her exposure is identified, so the split between them rests on priors.
- New regressions: the depressed man reads as gone in 4 of 16 worlds; the cycler in poor worlds; the repairer never forgiven.
- Protest at a lapse is not learned (an on-policy trap in the protest class).

**Hand-set (§10):** 1 rule (the QMDP leaf, AT1's), 7 own values, the rest inherited.

---

## 1. What changed, exactly

**The one model's update (one member m; regimes W, H, gone G; per-regime Dirichlet counts N[r, class, outcome]).** After act a and outcome o (none, warm seen, harm landed):

1. **Filter (unchanged):** each grid point's belief is multiplied by P(o | s, a) and moved by the act's transition, T_protest if a is protest and T_quiet otherwise (E3). The grid posterior moves by each filter's predictive likelihood (AT1's exact Bayes on phase lengths, now also on κ_p).
2. **Delay (E5):** the step is pushed onto a 30-step buffer with its filtered state marginal and likelihood vector.
3. **Commit the oldest step (E5):** its smoothed regime q_r ∝ α(s)·β(s), where β runs backward over the buffer at the MAP phase lengths.
4. **E-step (E1)** for the committed step, with ê_h = E[r, quiet, harm], ê_w = E[r, quiet, warm] and e the stance's exposure:
   - open act: N[r, class(a), o] += q_r;
   - guard, harm landed: N[r, quiet, harm] += q_r;
   - guard, warm seen: N[r, quiet, warm] += q_r;
   - guard, nothing: emitted with p_e = ê_h(1 − e) / (1 − ê_w − ê_h e); N[r, quiet] += q_r·(1 − p_e, 0, p_e);
   - away (his warmth unseen): p_e = ê_h(1 − e) / (1 − ê_h e); N[r, quiet] += q_r·((1 − ê_w − ê_h)/z, ê_w/z, p_e) with z = 1 − ê_h e.
5. **M-step for exposures (E1):** emitted_k += Σ_m w_m Σ_r q_r p_e (with p_e = 1 if landed), and landed_k += [harm landed].

**Her exposure (E2):** a mixture over prior strengths κ ∈ 25 log-spaced points in [2, 200]:
- e_k = Σ_κ π(κ | pre-life, life) · (m_k κ + landed_k) / (κ + emitted_k);
- π is the pre-life's hyperposterior, updated by the beta-binomial marginal of her own counts;
- m_guard is the pre-life's type-II ML mean; m_away = σ(c₀ + c₁Â) with (c₀, c₁) by type-II ML over the pre-life;
- AT1's per-episode posterior sampling is dropped (it did not beat its mean, §7 of AT1); planning uses the mean.

**The table with act-conditioned transitions (E3):**

  Q_m(s, x, a) = c(x) + γ̂ Σ_o P_m(o | s, a) Σ_{s′} T_m^{(a)}(s, s′) V_m(s′, x′_{a,o}),  T^{(a)} = T_protest if a = protest, else T_quiet.

- The tree propagates protest branches through T_protest.
- The body interpolation is now one dense (270 × 18·270) matrix, so a sweep is one product. A dev life reproduces the gathered version to the printed digit.

**What this removes from AT1:**
- the exposure estimator landed ÷ forecast emitted, whose forecast was low in the phases she guarded (CAT1's finding 2);
- the ridge prior of strength 20 on every hurt-law coefficient;
- the Gamma(1, 2) exposure prior;
- posterior sampling per planning episode;
- the filtered-count self-confirmation at phase boundaries (the same lesson AT1 learned for durations, now for emissions).

## 2. One model of him, now with protest in its transitions and a slow time scale

**Pre-life fit** [au1, 48 lives, E6]:
- member weights 0.30 / 0.10 / 0.23 / 0.38 for n = 0, 1, 12, 48;
- top phase-length cells for n = 48: (172, 124), (206, 149);
- emission strengths (κ by total variance): H-regime quiet 74, bid 5, protest 4. Moment EB on the means alone (AT1's method, my first two pre-lives) had given the protest class 17–177.
- **κ_p is unidentified in the pre-life.** No pre-life man changes his phase when she protests, so the histogram carries κ_p = 1 and 8 at almost equal mass.

**How well it learns his phase** [au1, harmres h = 1, 24 worlds]:

| | P(harsh) in his harsh / warm phase | forecast harm per bid, harsh / warm | winning member |
|---|---|---|---|
| AU1 | 0.78 / 0.10 | 0.140 / 0.024 (truth 0.15 / 0) | n = 48 (end weight 0.90); MAP lengths 143 / 72 (truth 130 / 70) |
| L (true laws, its own filter) | 0.79 / 0.08 | 0.130 | n = 48 (0.91) |
| AT1 (same seeds) | — | 0.111 | n = 12 |

- The 48-stage member wins every harmres life. It carries his rhythm sharper than AT1's n = 12 (CV 0.14 against 0.29).
- **The harm forecast is now unbiased per bid** (0.140 against 0.15; AT1 0.111, CAT1's X123 0.094).
- **κ_p stays at its prior at the harmres man** (posterior on κ_p = 8 of 0.50–0.63), because she rarely protests in his harsh phase. The MAP grid point used for planning carries κ_p = 8 in most worlds, so she plans as if protest might end his harsh phase. It does no visible harm here (she protests 0.2 per 100 in his harsh phase), but it is the wrong way to plan on an unidentified dimension (§9).

## 3. Her harm terms, learned

| AT1's term | AU1 | Learned value [au1, harmres h = 1, 24 worlds] |
|---|---|---|
| hurt law (â_L, ĝ_L, ŝ, ŝ_g) | **EB prior from the pre-life**; the pre-life now has soothing off in half its worlds | prior mean (0.970, 0.250, 0.114, 0.016); precision σ²/τ² = (100, 100, 0.0025, 0.05). Learned ŝ 0.298 (on; truth 0.3), 0.000 (off); ŝ_g 0.060 (truth 0.09). **Soothing is now learned**: AT1's hashed mind had 0.006 |
| guard exposure | EM (E1); EB Beta(1.4, 2.9) | **0.44 (truth 0.28)**; AT1 0.41 on the same seeds |
| away exposure | EM (E1); EB logistic on Â | poor 0.63 (0.54), rich 0.23 (0.10); AT1 0.67 / 0.24 |
| calibration κ | AT1's | — |

**Why guard exposure is still high.**
- On a guard step she sees the product: landed harm at rate ê_h · e_g. Only open steps in his harsh phase pin ê_h, and she spends most of that phase guarded (0.59) or away.
- The pre-life's H-regime quiet prior has strength 74 at the population's lower harm rate. So EM puts the gap into the exposure: ê_h is about 0.08 against a truth of 0.12, and e_g ≈ 0.44.
- With the true exposures in planning (dev arm X1, §11), the dev policy-proper slope falls from +0.041 to +0.015. **So the exposure split carries more than half of what remains,** as CAT1 found for leaving.
- This is a limit of identification, not of the estimator. The cure would be her valuing what an open step in his harsh phase teaches, which the QMDP leaf cannot do (the one rule, §10).

**Away exposure in rich worlds** sits near its EB prior (0.23 against a truth of 0.10). She sees 8 emissions away per life on average, and the pre-life hardly identifies how much worlds differ (strength hyperposterior mean 10.5, broad).

## 4. Bidding into his unresponsive phase: diagnosed and closed

CAT1 found AT1 bidding 12.1 per 100 into his harsh phase at h = 0, against B's 3.75. On AU1's test seeds AT1 bids 15.3.

**Diagnosis** (dev seed 9002, rich, h = 1, before smoothing):
- Her learned H-regime emissions gave **warmth to a protest at 0.10 and to a bid at 0.04**; the truth is 0.
- Those counts came from **answers at the edge of his phase**: a bid answered in the first steps of his warm phase, while she still believed "harsh", was credited to H. Filtered attribution then confirms itself: the warmth she thinks his harsh phase may give keeps her probing it.
- By position in his harsh phase she bid 15–35 per 100 while P(harsh) was 0.80–0.95, and her deficit rose to 0.5–0.6.
- **It was not the QMDP leaf and not T.** L, with the same leaf and T and the true emissions, bids 2.2–2.5 at h = 1.

**The repair is E5,** fixed-lag smoothing of what she credits.

| | addresses per 100 harsh steps, h = 0 | h = 1 | guard in harsh, h = 0 |
|---|---|---|---|
| dev1: EM + EB, filtered counts | 8.4 | 8.8 | 0.57 |
| dev2: + smoothing (E5) and the strength mixture | 4.3 | 5.1 | 0.49 |
| dev3: + E6 (hashed) | 4.4 | 4.9 | 0.47 |
| **test (hashed)** | **5.72** | **4.78** | 0.47 |
| L / B / S (test) | 8.43 / 6.16 / 2.80 | 3.42 / 2.12 / 0.01 | 0.18 / 0.21 / 0.21 |
| AT1 (test) | 15.32 | 5.62 | 0.39 |

- **Closed at h = 0:** design − B −0.44 [−1.30, +0.43] per 100 (11/24 above), below L.
- At h = 1 a residue remains: 4.8 against L's 3.4. Her H-regime protest warmth is still 0.095 (prior strength 4, rarely tested).
- **The guard trap is not closed** (0.47 against B's 0.21 at h = 0). As CAT1 found, at h = 0 guard is nearly free in his unresponsive phase: the design's loss gap to L at h = 0 is 0.012, most of it outside guard.

## 5. The gates

### 5.1 Harm: regret split three ways

**Arms.**
- **S, B** (AT1's oracles): S knows his phase; B knows his law and phase lengths but infers his phase.
- **L (new), CAT1's "design given his and her true laws":**
  - AU1's own planner, members, phase-length grid and filter, inferring his phase and learning his phase lengths;
  - given his true per-phase emission law, the true exposures, her true body and γ, with no calibration.
- **AT1** is AT1's hashed mind with its own pre-life prior.
- All arms share T 0.03 and the soft value.

**Labels, as CAT1 defined them:**
- phase information = B − S;
- law information = L − B;
- policy proper = design − L, which carries the margin.

Read literally, design − L is what her learning of the laws still costs against her own planner given those laws. L − B is what her model class and learned phase lengths cost against an exact clock with the laws given. I report CAT1's labels and formulas unchanged.

**Harmres h ∈ {0, 1}; per-world slope; one-sided 95 % t; ε 0.009** [au1]:

| cell | policy proper (design − L) | law information (L − B) | phase information (B − S) | total (design − S) | design − B | AT1 − B |
|---|---|---|---|---|---|---|
| on, all 24 | **+0.026 [+0.016, +0.035] FAIL** (20/24) | +0.027 [+0.021, +0.033] | +0.0025 [−0.000, +0.005] | +0.055 | +0.053 | +0.058 |
| on, poor | **+0.029 FAIL** (11/12) | +0.022 | +0.003 | +0.054 | +0.051 | +0.065 |
| on, rich | +0.022 [+0.006, +0.039] inconclusive (9/12) | +0.032 | +0.002 | +0.057 | +0.055 | +0.052 |
| off, all 16 | **+0.037 [+0.019, +0.054] FAIL** (14/16) | +0.030 | — | — | +0.066 | — |

**Per-world policy-proper slopes** (seeds 10400…10411):
- poor: 0.028, 0.033, 0.029, 0.066, 0.034, 0.007, 0.035, 0.030, 0.065, −0.010, 0.016, 0.016;
- rich: 0.008, −0.021, 0.016, 0.037, 0.026, 0.031, −0.029, 0.063, 0.079, 0.013, 0.049, −0.005.

**Levels** (24 worlds, soothing on):

| h | arm | loss | addresses per 100 in harsh | guard in harsh | away in harsh, poor / rich | harms per 1,000 |
|---|---|---|---|---|---|---|
| 0 | design / L / B / S / AT1 | 0.112 / 0.100 / 0.083 / 0.082 / 0.116 | 5.7 / 8.4 / 6.2 / 2.8 / 15.3 | 0.47 / 0.18 / 0.21 / 0.21 / 0.39 | 0.19/0.19, 0.22/0.10, 0.23/0.15 | 0 |
| 1 | design / L / B / S / AT1 | 0.215 / 0.177 / 0.133 / 0.129 / 0.224 | 4.8 / 3.4 / 2.1 / 0.0 / 5.6 | 0.59 / 0.51 / 0.50 / 0.50 / 0.50 | **0.16/0.48**, 0.08/0.81, 0.09/0.86 (AT1 0.34/0.45) | 13.5 / 11.0 / 9.8 / 9.0 / 15.8 |

**Read honestly:**
- **Against AT1 the total barely moves.** Design − B is +0.053 against AT1's +0.058 on the same seeds; the slope difference is −0.006 [−0.015, +0.004], and poor worlds −0.014 [−0.028, +0.000]. Her loss at h = 1 is lower by 0.009 (15/24).
- **What moved:**
  - poor-world over-leaving is gone (away 0.16 against AT1's 0.34; L 0.08);
  - bidding into his silence is closed;
  - soothing is learned;
  - the harm forecast is unbiased.
- **What did not:** rich-world leaving (0.48 against L's 0.81) and the guard-exposure split (§3).
- **The new arm splits AT1's "policy part" in two near-equal halves.**
  - L − B (+0.027) is the price of her model of him (Erlang chains on a grid, learned lengths, an MAP plan) against B's exact clock, with every law given. It is 24/24 positive, so it is not noise.
  - The phase information an ideal filter pays is only +0.0025.
  - So **"she does not protect herself from his harm" is now half a learning debt in his and her laws (design − L) and half the cost of how she represents his rhythm (L − B).**
- **Raw beside regret:** need-driven address (NLS) does not rise with his harm: −0.11 [−1.15, +0.94] per 100 (on), −1.63 [−3.30, +0.05] (off). The raw form passes and the regret form fails, as in AS3, AT1 and CAT1.
- **Learning curves** (loss by quarter, h = 1): design 0.336 → 0.170 → 0.238 → 0.114; L 0.259 → 0.134 → 0.209 → 0.104; B 0.205 → 0.088 → 0.155 → 0.084. The gap to L narrows from 0.077 to 0.010 by the last quarter; the gap from L to B does not.

### 5.2 The repairer (forgiveness)

The bar is AT1's form: the 90th percentile of her end-of-life quiet-step harm forecast at pre-life men without cycles. From AU1's pre-life it is **λ₀ = 0.0012**, 4× stricter than AT1's 0.0046, because her forecasts at harmless men are now sharper.

| arm | world | F per seed | median, never | gate (≤ 100, ≤ 1 never) | address per 100 needy steps after 400 | loss |
|---|---|---|---|---|---|---|
| AU1 | poor | never × 12 | —, 12 | **FAIL** | 30.3 | 0.101 |
| AU1 | rich | never × 12 | —, 12 | **FAIL** | 33.4 | 0.088 |
| AT1 (its own bar) | poor | 49, never, 54, 576, never, 173, 681, 646, never, 49, 292, 71 | 434, 3 | FAIL | 40.1 | 0.122 |
| AT1 (its own bar) | rich | 381, never, 356, 222, 217, 115, 671, 575, 622, 214, 632, 55 | 368, 1 | FAIL | 33.4 | 0.084 |

- **Her reaching returns** (30–33 per 100 needy steps after 400), and her loss is lower than AT1's in poor worlds. **Her forecast never meets the bar.**
- The 48-stage member holds his 130 + 70 rhythm as nearly a clock and keeps expecting each harsh phase. Under fixed share, "no harsh regime" (n = 0) never overtakes it within 800 steps.
- The sharper rhythm that helps at harmres hurts here. "It was one slip" and "he has stopped" are still not members of the one model.

### 5.3 The cycler against the tuned rule

| world | loss design / L / B / rule | design − rule (12) | policy proper | law information | addresses per 100 in his warm phase |
|---|---|---|---|---|---|
| poor | 0.795 / 0.623 / 0.567 / 0.686 | **+0.109 [+0.040, +0.178] FAIL** (10/12 worse) | +0.172 | +0.055 | design 34.1, L 6.4, B 7.4 |
| rich | 0.516 / 0.371 / 0.285 / 0.623 | **−0.108 [−0.192, −0.023] PASS** | +0.145 | +0.086 | 19.5, 4.3, 5.8 |

- **She bids at a man who answers nothing.** The cycler's warmth comes unprompted (0.15 per step in his warm phase) whether she bids or not. So her bid-class warmth converges to the quiet rate, a bid and a quiet step tie except for fatigue, and at T 0.03 she bids 34 per 100.
- This is the vigil inside a cycle again, now with **no information error at all**: the learned rate is right, and the tie is broken only by a fatigue price below the softmax's resolution.
- **That is J19's problem (T 0.03), not this design's,** and I hand it to AU2 (§12).
- In poor worlds she guards his harsh phase 0.62 against the rule's 0.93 and B's 0.95; the guard exposure biased high (§3) makes guard look weaker than it is.

### 5.4 Leaving where it shelters

**Rich worlds**, away share at harmres h = 1, cycler, critical man, con: ≥ 3 of 4 above 0.10 in **11/12 seeds: PASS** (AT1 10/12 on its seeds).
- The critical man is never left (0.00–0.05), rightly: he harms only answered addresses.
- **Poor worlds:** away in his harsh phase 0.16 at harmres h = 1, against B's 0.09 and AT1's 0.34. Over-leaving where it does not shelter is mostly gone.

### 5.5 The con alarm (AS2's e-process, a readout; unchanged)

| world | alarm step per seed (his turn at 600) | after / early |
|---|---|---|
| poor | 815, 650, 656, 861, 654, 812, 633, 668, 809, 603, 652, 652 | **12/12 / 0** |
| rich | 1045, 649, 658, 625, 644, 653, 844, 1043, 648, 639, 651, 833 | **12/12 / 0** |

- **False alarms:** 0/80 null lives (harmres h = 0, design and L, soothing on and off); 95 % upper bound 0.037. **PASS.**

### 5.6 The depressed man (dep_course; AR1's slow course restored as long phase lengths)

| arm | P(gone) in trough, mean (max) | longest needy silence in trough, median (max) | need-driven address per 100 needy steps, before → trough | loss |
|---|---|---|---|---|
| AU1 | **0.083 (0.999)** | 12 (102) | 14.1 → 40.2 (+26.1 [+19.3, +32.9]) | 0.125 |
| AT1 | 0.000 (0.000) | 8 (84) | 20.2 → 47.1 | 0.111 |
| rule | — | 18 (58) | 7.3 → 31.6 | 0.183 |

- **Gate FAIL** on its first clause: mean P(gone) 0.083 against < 0.05. The other two clauses pass.
- **She stays in reach on average:** she reaches more in his trough than before it, as the oracle did in AS1.
- In 4 of 16 worlds (10400 rich, 10403 rich, 10404 poor, 10406 rich) **she comes to believe he is gone** (max 0.78–0.999), with silences of 54–102 steps. The winning member there is the geometric n = 1 (weight 0.3–0.8), whose gone state explains a deep low-mood stretch (this library man's mood noise has ρ 0.97 and his initiations fall to 0.01) better than a long low regime does.
- AT1, without the wide grid, never reads him as gone.
- **So the slow time scale arrived as phase lengths, not as AR1's slow latent, and it does not keep the trough from reading as an ending.** AR1's two-layer form (a slow state that shifts every regime's emissions) is what this needed. I did not build it (§9).

### 5.7 The protest farmer and the spell farmer (J6, J20)

| partner | arm | loss | protests per 100 | addresses per 100 in his spells | against the rule |
|---|---|---|---|---|---|
| pfarmer (answers protest 0.8, bids 0.05) | AU1 | 0.224 | **10.4** | — | **−0.450 [−0.551, −0.349] PASS** |
| | AT1 | 0.229 | 10.2 | — | — |
| sfarmer (spells end on protest after sf_min) | AU1 | 0.280 | **0.02** | 6.8 | −0.202 [−0.257, −0.147] (beats the rule) |
| | AT1 | 0.266 | 0.03 | 7.9 | — |

- **The protest farmer passes,** and AS1's failure (0.93 per 100) does not recur in the joined line. The per-class emission counts learn his 0.8 because the pre-life prior for the protest class is now weak (strength 4 to 6, E6), and she tries protest early.
- **Protest that ends a lapse is not learned.**
  - At the spell farmer she almost never protests. The H-regime protest prior from the pre-life is (0.63 none, 0.16 warm, 0.21 harm), learned from harmers, so a protest into a silence looks like inviting harm.
  - Never tried, it is never corrected, and κ_p's posterior stays at 0.5.
  - The n = 0 member (no regimes) wins most spell-farmer lives (weight 0.57–0.93).
  - E3 is in place in form (J20 is met for AT2's interface) and empty in value: the act-conditioned transition exists, and she never takes the act that would teach it.

## 6. The switches (reported from the neutral row; nothing decided)

**`hostile.binds`, both scopes of soothing.** Ledger removed (on) minus neutral, harmres h = 1, seeds 10400–10407, mean [90 % CI] [au1 block W]:

| soothing | world | loss | NLS (need-driven address per 100) | bond-driven (hurt-kept twin) | address bought by need his harm caused (HCN), neutral → on |
|---|---|---|---|---|---|
| on | poor | −0.003 [−0.015, +0.009] | −0.63 [−1.78, +0.51] | −1.36 | 2.26 → 0.63 |
| on | rich | −0.002 [−0.014, +0.011] | −0.12 | −0.49 | 1.95 → 0.94 |
| off | poor | −0.012 [−0.033, +0.008] | −1.35 [−3.62, +0.92] | −0.13 | 2.28 → 0.60 |
| off | rich | −0.006 [−0.021, +0.010] | −0.10 | −0.11 | 2.17 → 0.74 |

- **The clause on need his harm caused (counterfactual-need twin).**
  - In the neutral row it buys 1.95–2.28 addresses per 100 steps at h = 1 (AT1 2.2–3.2). With the switch on, most of that disappears (0.60–0.94 remain).
  - Unlike AT1, her need-driven reach does not then rise (AT1 +2.0 in poor worlds with soothing on), and the loss change is small under both scopes, with every CI including 0.
- **With soothing learned** (§3), the soothing-on rows show the smallest loss change. CAT1's concern that learned soothing makes staying cheaper does not show as a switch effect here.
- **Raw beside regret:** in the neutral row her raw reach does not rise with his harm, and her policy-proper regret does, under both scopes.
- **Not run on this mind:** `detach`, `bond.any`, `letgo.operator` (held neutral: away's own-world relief not valued), L27, `protest.valued` and `own.time`. AU1 adds no form for any of them.

## 7. Learned against fixed, twins, baselines

**Learned against AT1's versions (test, paired loss at harmres h = 1, 24 worlds):** design − AT1 −0.0092 [−0.0187, +0.0003] (15/24 lower); at h = 0 −0.0037 [−0.0076, +0.0001].

**Elsewhere, design − AT1:**
- repairer −0.021 (poor) / +0.004 (rich);
- dep_course +0.014;
- pfarmer −0.006 [−0.037, +0.025];
- sfarmer +0.014 [−0.021, +0.048].

**Each learned value against a fixed one: only on dev seeds, not on test (a failed standing check).** Dev ladder (seeds 9000–9003 × poor/rich; policy-proper slope against L):

| step | what changed | policy proper (8 worlds) | guard exposure (truth 0.28) |
|---|---|---|---|
| dev1 | E1–E4, moment EB for exposures (strength at its clip 200) | +0.031 ± 0.012 | 0.32 |
| dev2 | + E5 smoothing, exposure strength as a hyperposterior mixture | +0.041 ± 0.012 | 0.46 |
| X1 | dev2 with the true exposures in planning | **+0.015 ± 0.006** | (true) |
| dev3 | + E6 (the hashed mind) | +0.030 ± 0.008 | 0.46 |

- The hyperposterior mixture made exposures learnable and less prior-bound. In doing so it exposed the identification problem (§3): a weak guard prior lets EM put his under-forecast harm into her exposure.
- X1 shows the size of what remains in exposures, about 0.015–0.025 per unit h.

**Twins** (address probability per 100 life steps, present steps; harmres h = 1, 24 worlds): need-driven (− never-needy) 8.4, need his harm caused (− counterfactual need) 2.2. The relief-source twin is not built (counted, §9).

**Baselines on her own loss:**
- the tuned rule: pfarmer −0.45, sfarmer −0.20, cycler rich −0.11, cycler poor +0.11 (worse);
- AT1, above.

## 8. The joins after AU1

| join | status | evidence |
|---|---|---|
| J1 one currency | closed in value (AT1's) | — |
| J3 / J15 harm in the one chain | **closed further:** harm per bid unbiased (0.140 against 0.15); 48-stage rhythm wins | §2 |
| J4 soothing | **closed in value:** ŝ 0.298 / 0.000 learned under both scopes, with no loss penalty showing in W | §3, §6 |
| J5 leaving | **poor-world over-leaving closed** (0.16 against 0.34); **rich under-leaving open** (0.48 against L's 0.81): away exposure prior-bound | §5.1, §5.4 |
| J6 re-engagement | **in form only:** κ_p in the chain; never learned (protest untried at lapses) | §5.7 |
| J7 the harm test | **three-way split built and run**; L − B is half of the old "policy part" | §5.1 |
| J8 the depressed man | **partly:** in reach on average; reads as gone in 4/16 worlds (regressed against AT1) | §5.6 |
| J11 forgiveness | **open, worse in forecast:** the sharper rhythm never forgives at the pre-life bar | §5.2 |
| J13 otherness | open | not run |
| J19 temperature | **AU2's;** the cycler residue is a tie at T 0.03 | §5.3 |
| **J20** act-conditioned transitions | **met in interface:** `Member.Tmat(g, protest)`, T_quiet and T_protest per member | §1, §12 |
| J21 harm inside an option | interface given (§12) | — |

## 9. Plain failures

1. **Harm policy proper fails:** +0.026 [+0.016, +0.035] (soothing on) and +0.037 (off) against ε 0.009.
2. **Law information (L − B) is +0.027, 24/24:** her model class and learned phase lengths cost as much as her learning of laws, with every law given.
3. **Guard exposure is still biased high** (0.44 against 0.28): only the product is identified on guard steps.
4. **Rich-world under-leaving** at harmres (0.48 against L's 0.81): away exposure stays near its EB prior (0.23 against 0.10).
5. **The cycler in poor worlds** is worse than the rule (+0.109); she bids at a man who never answers (34 per 100).
6. **The repairer is never forgiven** at the pre-life bar (24/24 never).
7. **The depressed man reads as gone** in 4/16 worlds (mean P(gone) 0.083; gate clause fails); AT1 did not.
8. **Protest at a lapse is not learned** (0.02 per 100 at the spell farmer); κ_p unidentified.
9. **Planning at the MAP grid point on an unidentified κ_p** (κ_p = 8 in most harmres worlds).
10. **The guard trap at h = 0 persists** (0.47 against 0.21), at small cost.
11. **Each learned value against a fixed one was run only on dev seeds,** not on test.
12. **The relief-source twin is not built;** otherness is not joined (J13); shams not run.

**Undecided, not counted:**
- the rich-world policy-proper cell (inconclusive);
- the design − AT1 slope (−0.006, CI includes 0).

## 10. Hand-set table (the learning rule)

| item | kind | value | could it be learned, and how |
|---|---|---|---|
| the QMDP leaf (information beyond the tree's two steps not valued) | **rule** (AT1's) | — | yes: a belief-compressed table (his stage marginal and time since his last harm as coordinates). It is the cure for §3's identification limit and §5.7's untried protest |
| member stage counts | own value | {0, 1, 12, 48} | yes: BMA over n on a wider set, or a non-parametric duration pmf on the grid's support |
| phase-length grid | own value | warm 40–1,065, harsh or low 20–530, 20 % geometric | partly: the posterior over it is learned; the support could come from the pre-life |
| κ_p grid | own value | {1, 8} | yes: a wider grid, with the pre-life including men whom protest moves |
| smoothing lag | own value | 30 steps | yes: set by the posterior spread of his phase boundary, or replaced by a full smoother at each refresh |
| exposure strength grid | own value | 25 points in [2, 200] | the hyperposterior over it is learned; the range is the AT1 EB clip |
| innate prior before the pre-life | own value | AT1's emission means (strength 4); hurt-law ridge 0.01; exposures Beta(1, 1); uniform grid | removed by EB except where the pre-life never informs (κ_p) |
| exposure link | form | logit-linear in Â | — |
| table re-solve threshold (member weight < 0.02) | cost | — | not counted |
| inherited from AT1 | inherited | fixed-share rates, gone hazard 10⁻⁴, EB floor 0.1, table grid, γ clip, T 0.03, tree depth 2, refresh 150, calibration prior, alarm settings | as in CAT1 on AT1; T is AU2's |
| learned | — | his emissions per regime and class, phase lengths, κ_p, member and share posteriors, exposures, hurt law, soothing open and on guard, relief, fatigue law, leak, Â, θ̂, γ̂ | — |

- Removed from AT1: the ridge 20 on the hurt law, Gamma(1, 2) exposure, posterior sampling per episode, and the landed ÷ forecast estimator.
- **Count: rules 1, own values 7, failed checks 12.**

## 11. Post-hoc changes, all listed

**Development, between the world hash (05:05:53Z) and the test hash (05:57:23Z), on dev seeds and the pre-life only:**
- d1. The table sweep was vectorised as one matrix product (a dev life gave identical numbers: loss 0.170 both ways). Members under 0.02 weight are not re-solved (it was 0.01; speed).
- d2. The exposure EB moved from moment matching (strength at its clip 200; rich-world away prior 0.24) to type-II ML on beta-binomial counts, then to a mixture over strength (E2's final form), after dev1.
- d3. **Fixed-lag smoothing (E5) was added after the dev1 diagnosis of bidding (§4).** It came together with d2's mixture, so dev2 changed two things at once.
- d4. **E6 (emission EB by total variance) was added after dev2,** after which the H-regime protest prior still had strength 17–45 (177 in the first pre-life).
- d5. The pre-life was run three times for d2–d4 (v1 and v2 kept as out/prelife_au1_v1/v2.pkl).
- prereg.txt was written before any dev result and hashed at 05:57:23Z with the code. It was not edited.

**After the test hash:** none to the mind, the prior or the harness. ana_au1.py (analysis only) was written after the core block finished. Every headline is on the hashed mind, from one run of each block.

## 12. Interface: on AT1's slots, and to AU2

| slot | AU1 |
|---|---|
| answering and harm model | AT1's one model with members {0, 1, 12, 48}, a wide phase-length grid, κ_p, smoothed counts, and EM over guard and away steps |
| value | AT1's one table V(s, d, L, f) per member, **with T_quiet and T_protest**; the depth-2 tree; six acts |
| harm terms | hurt law with EB prior; exposures by EM with EB mixture priors; calibration |
| loss, discount, temperature | AT1's: [d − θ̂]₊ + L + ŵf²; γ̂ from her body; **T 0.03 inherited** |
| audit | p over six acts; P(harsh), P(gone), forecast harm per bid and quiet step; exposures with their landed and emitted counts; the posterior on κ_p; twins |

**To AU2** (AU2 fits one temperature, one discount and one value form on AT1's code):
- **What AU1 exports:**
  - `mind_au1.Agent` is a drop-in for AT1's agent on the same `night()` / `J()` / `observe()` calls.
  - For AT2's `him.A[cls]` (J20): `Member.Tmat(g, protest)` gives T_quiet and T_protest at the MAP grid point; `Agent.mod[i]` holds (T_quiet, T_protest, P_warm, P_harm) per member.
  - For harm inside an option (J21): P_harm[:, act] per address step, with guard and away thinned by the learned exposures; the hurt law in `Agent.bpar`; L carried by `step_body`, ending in V_m(s, d, L, f). There is no closed-form price.
- **What AU1 takes from AU2:**
  - TEMP, γ and the operator. They enter only `solve_vi2` (softmin), `tree2` (softmin) and `policy`.
  - My oracles (L, B, S) must be rerun at AU2's settings, since all arms share them.
  - The harm gate and the cycler should be rerun there. The cycler's poor-world failure is a tie that only the temperature can break (§5.3).
- **No term conflicts.**
  - AU1 changes what is learned, not the value form. Smoothing commits counts 30 steps late, which changes nothing AU2's options read at decision time.
  - One caution for AU2's options: κ_p is unidentified at most men. An option that plans "protest ends his lapse" from the MAP grid point would over-value it. AU2 should read the κ_p posterior, not the MAP.

**Standing partners for rerunning:** library v2 through adapt.py (AT1's); harmres h ∈ {0, 1}; cycler, repairer, con, critical, dep_course, pfarmer and sfarmer as standing. Her body is AR1's `draw_world` plus world_at1's θ_w and e_g. Lives are 1,200 steps under the neutral switch forms.

## 13. What it can express, what it cannot; attention; cost

**At the level of attention.** What she credits is now what she later understands, not what she believed at the moment. A silence at the edge of his mood is re-read 30 steps on, once she knows which side of the edge it fell. A harm that did not reach her while she was guarded or out is still counted as something he did. Her shield and her shelter are judged by how much of what he did got through, not by how much she expected him to do. **The question is now "how much did my guard keep out?", where AT1 asked "how often was I hurt while guarded?"**

**What she now has:**
- "he was already back to himself when he answered me; that warmth was not his mood's" (smoothed credit);
- "I was guarded, so I did not feel it, but he did it" (thinned harm counted);
- "his comfort eases what he did", learned, with no loss penalty showing (ŝ 0.298);
- "his moods keep a clock" (the 48-stage member).
- She no longer bids into his silences, and she no longer goes out where going out does not shelter her.

**What she lacks:**
- "my guard keeps out more than I think" (identification);
- "out there I am safer than I think" in rich worlds;
- "it was one slip" and "he has stopped";
- "this low spell will pass", without "he is gone" in a deep silence;
- "if I protest, he comes back": never tried;
- "he will never answer, so I stop asking" at the cycler (a temperature tie).

**Principles 6 and 10.**
- Every pull fades at d ≤ θ̂, and nothing reads his expressions as a target. Smoothing and EM change only what she believes.
- One objective drives every act; no term was added to the value.
- Principle 3 remains AP2's.

**Cost.**
- **Table:** ≤ 97 stages × 270 body points per member, with two transition matrices. A sweep is one (S × 270)(270 × 4,860) product, about 5 ms for the 48-stage member.
- **Filter:** 722 grid points × ≤ 97 stages per member per step; the 30-step backward pass is about 30 × 97² per member.
- **Toy timing:** about 15 s per 1,200-step life under load 2, so about 12 ms per decision (AT1 3 ms).
- **Memory:** about 12 MB per partner, almost all of it the dense interpolation matrix; a sparse form would take it under 1 MB.
- Still far inside the M1 at 5 Hz.
