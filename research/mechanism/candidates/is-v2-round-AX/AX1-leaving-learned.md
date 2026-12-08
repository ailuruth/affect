# AX1. Leaving learned, and a three-way split, on AW1's code: an exploring youth, world-dependent exposure priors, absence as a covariate, γ chosen inside her own model, and four oracles

Designer AX1, round AX (a line; parent AW1, with CAW1's findings 1–4 and 6 and its slot AX1).

**Binding:** round-AX 00-brief.md and everything it calls binding: round AW's brief, AW1-identified-setting.md, AW2-rhythm-to-the-end.md, critic-CAW1.md, sections 4/5 of Reports 69–71 and the summary at the top of report.md; brief.md Principles 3 and 6; the learning-not-hand-coding rule with its hand-set table; the attention-level richness bar; the hour of runs.

**Figures tagged [ax1]** come from numpy scripts in /tmp/claude-0/ax1/. AW1's folder was copied and hash-checked (copies.sha256): library.py 03a23c1c…, aw1_mind.py ab574eba…, aw1_world.py fd8ab698…, aw1_prior.pkl ec6f2217…, mind_av2.py f72bd10a…, av1_mind.py 2e39f551…, with paths re-pointed to ax1/ only. Nothing of AW1's is edited; the new mind is a subclass.

The scripts: ax1_world.py (populations and seeds only; no world code), ax1_mind.py (the mind), ax1_sim.py (AW1's lives with the new mind), prelife_ax1.py, check_B_ax1.py, run_test.py, ana_test.py. Logs are log_*.txt and outputs are in out/.

**Hashes, each made before the results it guards:**
- the world: ax1_world.py 707f7dc8… with aw1_world.py fd8ab698… and library 03a23c1c…, at 05:04:53Z (prior.sha256), before any AX1 life;
- prereg.txt 5758a9e9… with ax1_mind 9ad21806…, ax1_sim 6cf4f652…, prelife_ax1 edd0bb27…, run_test f56305d2…, ana_test b3f28a49… and check_B_ax1 d26f83df…, at 05:10:14Z (code_pre.sha256), before the pre-life;
- the refitted prior ax1_prior.pkl 8433b0ec…, at 05:22:30Z (prior_fit.sha256), before check_B and before any test life;
- every later change is in §12.

**Seeds (fresh from 11100):** pre-life men 11100–11147 (48); **test worlds 11150–11153, poor and rich (8)** for the split and the gates, and 11150–11151 (4) for the standing tests; dev 11160–11162 (smokes only). L∞ and L∞ε warm up with the test man on stream 1 (AW1's: his parameters and clock, every random stream shifted by 7919).

I wrote no world code, so the figures test wiring and incentives, not people. Nothing was downloaded and no real data was used. Runs took about 45 min of wall clock on 3 processes (about 2.1 process-hours), sharing the machine with AX2; see §14.

---

## 0. Result first

**The idea.** CAW1 showed that AW1's mind does not over-trust guarding; it under-trusts leaving (believed away exposure 0.84 in every world, true 0.07–0.80) and never tests it. CAW1 also showed that L∞ inherits that failure, so L∞ − B could not tell exploration from the class. This design keeps AW1's mind whole and changes only what she learns and how she comes to learn it:
1. **an exploring youth (K1):** each night of her pre-life her planner takes one Thompson draw of guard and away exposure from her own posterior, instead of the mean. 48 men, not 24;
2. **world-dependent priors (K2):** both exposure priors are logistic in her own learned relief Ah, the slope fitted on the exploring youth, with a strength hyperposterior for spread between men;
3. **absence as a covariate (K3):** her answer law after an address has her recent absence share as a logistic covariate, per regime and per valence (warm, harm). This replaces AW1's one fixed ratio and its hand clip;
4. **γ chosen inside her own model, per partner (K4):** at her first night after step 450 she runs the table policy of each γ ∈ {0.98, 0.99, 0.995} for 200 imagined steps, from where she is now, inside 3 common draws from her posterior over him, and keeps the γ with the lowest imagined loss;
5. **four oracles:** L∞ (AW1's), **L∞ε** (the same warm-up with the exploring youth's draws, then frozen), **LEX** (L∞ given the true exposures) and B. The split is policy proper = design − L∞, **exploration = L∞ − L∞ε**, class = L∞ε − B. Each is reported for poor and rich worlds.

**Headline [ax1]** (8 fresh worlds, harmres h 1 unless said; 90 % paired t).

| question | answer |
|---|---|
| does the youth explore? | a little more: away 3.7 % of acts (AW1 1.6 %), 6.4 % of his harsh phases; **rich youths leave least (2.1 %, poor 5.3 %)** |
| is the away prior world-dependent? | **No.** Away evidence came from 10 men, 9 of them poor. Her learned relief Ah does not separate the worlds (poor 0.0018, rich 0.0021; true A 1e-4–1e-3 against 3e-3–1e-2). The fit has a mean of about 0.55 at a typical Ah (0.58 over the informative men), a weak slope, **strength 200 (the grid's top)**, corr(prior, truth) 0.06 |
| is the guard prior fixed? | in the prior, yes: mean 0.30 against a true 0.29 (AW1 0.375 against 0.306). In life the bias comes back, smaller: **+0.087 [+0.048, +0.125]** (AW1's mind on CAW1's seeds +0.19) |
| G1 rich away_H within 0.2 of B | **FAIL:** design 0.00, B 0.99 |
| G2 poor away_H ≤ B + 0.05 | **PASS:** design 0.01, B 0.25 |
| G3 exposure biases ≤ 0.05 | guard +0.087 **inconclusive (above the margin)**; away +0.30 [+0.16, +0.44] **FAIL** (rich +0.49) |
| G4 L∞ − L∞ε ≤ ε | **inconclusive:** −0.012 [−0.046, +0.023]. Per rich world it is −0.110, −0.010, +0.012, +0.080: **whichever warm-up happened to leave, learned** |
| G5 guarding a harmless man, against B | **FAIL:** 0.85 against B 0.25 (+0.61) |
| the split, all 8 | policy proper +0.026 (inconclusive); exploration −0.012 (inconclusive); **class +0.082 FAIL**; total +0.097 FAIL |
| exposure belief in rich worlds (L∞ − LEX) | **+0.061 [+0.020, +0.101]**, resolved (CAW1 +0.043) |
| γ inside her model | chosen 0.98 in 5/8 harmful worlds, 0.995 in 5/8 harmless ones. Imagined differences are 0.0001–0.0009 per step against a draw sd of 0.001–0.025: **not identified in her own model either**. On world lives, design − γ 0.99 is −0.021 [−0.042, +0.001]; design − γ 0.98 ties |
| absence covariate | learned with the right sign for both valences (warm r0 −0.6, harm r1 −0.46: he answers less after her absence) from the youth; it barely moves in life; design − off ties (−0.002) |
| standing tests | ALIVE **PASS** 4/4; B5 **FAIL** (CI); TWIN 0.07 **FAIL**; CYC **FAIL** (+0.13 against the tuned rule) |
| post-hoc X1: away strength ≤ 20 | **the exploring warm-up then leaves 0.86–0.94 of every rich world's harsh phase and matches LEX** (+0.005 [−0.016, +0.027]); the adult design still never leaves |

**What this means.**
- **Leaving is now learnable, but this youth does not learn it.** When a warm-up leaves enough in a rich world, the frozen mind leaves ~0.9 of his harsh phases and loses 0.08–0.11 less per step. This happened by chance in 2 of 4 rich worlds, once to L∞ and once to L∞ε. So the exploration term is real and large per world, and its sign across oracles is noise. That is why G4 is inconclusive.
- **What stops her is a prior, not the class.** The away prior was fitted on poor men only, because only poor youths left while a man was harsh. Type-II ML then read "all men alike" (strength 200), and a strong prior absorbs a warm-up's evidence. With the strength made weak (X1, post-hoc), the same Thompson warm-up repairs the rich-world exposure belief completely.
- **The world dependence cannot come from Ah in this body.** Her relief out there is learned only by being out there. The covariate needs the very exploration it was meant to steer.
- **The rest of the class is still there:** LEX − B +0.043 [+0.027, +0.059]. That is AW1's and CAW1's knowledge of his phase and lag. It is AX2's ground, not this slot's.

---

## 1. What changed, exactly

**K1, the exploring youth.** `ex_draw(k)` samples the strength index from her hyperposterior over KGRID and then the exposure from Beta(a₀ + landed, b₀ + emitted − landed), the posterior AW1/AU1 already keep. With cfg `thompson`, `solve_him` plans each night on one draw of each exposure.
- It is on in the pre-life and in the L∞ε warm-up. It is off in the adult design and in every frozen test life.
- It prices information the Thompson way: an act is tried in proportion to her posterior probability that it is best. No bonus enters the objective.

**K2, world-dependent exposure priors.** `prior_m(GUARD)` is now logistic in Ah, like away (AV2/AU1's form): m_k = σ(c₀ₖ + c₁ₖ·Ah).
- (c₀, c₁, strength) are fitted jointly by type-II ML on the 48 youths' landed and emitted counts. The grid is ±4 on standardised Ah, 41 × 41, with strength on every second KGRID point.
- The strength hyperposterior over all of KGRID is kept. It is the spread between men.

**K3, absence as a logistic covariate.** x = her absence share over her last 50 steps (AW1's window).
- On the three address acts, in regime r: P(warm) = σ(logit p_w,r + b_r,warm·x) and P(harm) = σ(logit p_h,r + b_r,harm·x). They are renormalised only if their sum would pass 1. That is the clip that crashed AW1's seed 615, now gone.
- Each coefficient is Gaussian and gets one Laplace step per address step, weighted by the regime's posterior responsibility given the outcome.
- Its prior is empirical Bayes from the youths' end-of-life posteriors.
- The term is used in her filter and her plan, still certainty-equivalent in x.

**K4, γ by evaluation inside her own model.** It runs once per life, at her first night with t ≥ 450:
- For each γ ∈ GSEL the table is solved (the one operator, her habit, her mean model of her top member, with lag credit and absence). π_γ is its softmax.
- 3 posterior draws are taken: guard and away exposures, and his per-regime emission laws from their Dirichlet counts. The same draws serve every γ.
- Under each draw, π_γ is run for 200 imagined steps by backward evaluation from her present belief and body point. Undiscounted imagined loss per step is the score.
- She keeps the lowest. Before that she uses the population's modal choice (0.995).
- **Why draws and not the mean model:** under her mean model, the policy that minimises long-run loss is the longest γ, by construction. Only model uncertainty can make a shorter horizon better, so the evaluation has to be inside her posterior, not her point estimate.

**The oracles.**
- **L∞** is AW1's: a 2,400-step warm-up on stream 1, then `freeze`.
- **L∞ε** is the same warm-up with K1 on, then frozen with K1 off.
- **LEX** is L∞'s warmed mind with `ex_post` returning the world's e_g and e_away (CAW1's construction).
- **B** is AW1's `OracleB`, unchanged.
- All of them run at the γ the design chose in that world, with the same operator, T, w_I, habit form, tree and options.
- check_B_ax1 measured B's law in each of the 16 test worlds (h 0 and h 1) before any test life. The largest |z| is 2.76 over 218 cells (accepted at ≤ 4).

---

## 2. The exploring youth, and what it taught her [ax1]

48 lives, 694 s wall on 3 processes (2,046 process-s), sharing the machine with AX2 (log_prelife.txt).

| quantity | AX1 (48 men, Thompson youth) | AW1 (24 men, greedy youth) |
|---|---|---|
| away share of acts | 0.037 (poor 0.053, **rich 0.021**) | 0.016 |
| away in his harsh phase | 0.064; 12/30 men with a harsh phase left > 5 % of it | — |
| men with away evidence (emitted > 1) | **10 (9 poor, 1 rich: 0 landed of 3.1)** | — |
| guard share | 0.351 | 0.45 |
| member prior | (64, 8) 0.32, (0, 0) 0.30, (64, 64) 0.25; six others ≤ 0.04 | (0, 0) 0.43, (64, 8) 0.27, (64, 64) 0.17 |
| guard prior | σ(c₀ + c₁·Ah): **mean 0.30 against a true 0.29**, strength 13.6 | 0.375 against 0.306 |
| away prior | c₀ 0.73, c₁ −269 (z-slope −0.2): about 0.55 at a typical Ah, 0.58 over the informative men, **strength 200 (grid top)**, corr(prior, truth) 0.06 | 0.87, strength 200 |
| her learned Ah at the end of youth | poor 0.0018 ± 0.0008, rich 0.0021 ± 0.0007 | — |
| true own-world relief A | poor 1e-4–1e-3, rich 3e-3–1e-2 | — |
| absence prior (EB) | warm r0 −0.64, harm r0 −0.32, warm r1 −0.13, harm r1 −0.46; **between-man sd at its floor 0.22** | one ratio, Gamma(2, 2) |
| γ choices | 0.98 0.27, 0.99 0.125, 0.995 0.60 → γ₀ 0.995 | — |
| end-of-youth belief (guard, away), poor | 0.436, 0.619 (true 0.280, 0.579) | — |
| end-of-youth belief (guard, away), rich | 0.445, 0.610 (true 0.295, **0.101**) | — |
| protest share; q pmf | 0.011; [0.95, 0.025, 0.025], still at its edge | 0.0075; same |

**Why the world prior failed.**
- **Her innate exposure prior is not as flat as it looks.** AV2's flat prior has mean 0.62 and a uniform hyperprior over strengths 2–200, so most nights' draws fall near 0.62. A draw low enough to make leaving best in a believed harsh phase comes perhaps once a life.
- **Rich youths leave least** (2.1 %): presumably being present has more to offer them (not traced).
- **Away exposure is seen only through harm he emits while she is away.** So only youths who left during a harsh phase add evidence. That was 9 poor men and 1 rich one.
- **The covariate is learned through the same act.** Ah comes from her drive's regression on away steps (prior precision 200 at 0.003). Without leaving it stays at its prior, so the slope has nothing to regress on.
- Type-II ML on 10 poor-world men finds them alike and drives the strength to the top of its grid. Every later woman then holds a poor-world belief about leaving, firmly.

**The absence law is learned with the right sign** from the population: after her absence he is less warm in his warm regime and less harsh in his harsh one, as the library's falling wh makes him. Between-man spread is not resolved.

---

## 3. γ chosen inside her own model, per partner [ax1]

| world | h 1 chosen | imagined loss per step at 0.98 / 0.99 / 0.995 | draw sd | h 0 chosen |
|---|---|---|---|---|
| 11150 poor | 0.98 | 0.05854 / 0.05856 / 0.05858 | 0.004 | 0.99 |
| 11150 rich | 0.995 | 0.11115 / 0.11088 / 0.11082 | 0.001 | 0.995 |
| 11151 poor | 0.98 | 0.30327 / 0.30334 / 0.30339 | 0.014 | 0.98 |
| 11151 rich | 0.98 | 0.28848 / 0.28888 / 0.28891 | 0.025 | 0.995 |
| 11152 poor | 0.98 | 0.23741 / 0.23795 / 0.23840 | 0.017 | 0.98 |
| 11152 rich | 0.98 | 0.16016 / 0.16020 / 0.16030 | 0.003 | 0.995 |
| 11153 poor | 0.99 | 0.14246 / 0.14245 / 0.14253 | 0.010 | 0.995 |
| 11153 rich | 0.995 | 0.14708 / 0.14638 / 0.14620 | 0.011 | 0.995 |

- **Direction:** short horizons where he harms (0.98 in 5/8), long where he does not (0.995 in 5/8). This is the per-kind pattern CAW1 X1 found from world lives (harm kinds prefer shorter), now found inside her own model.
- **Size:** the imagined differences between cells are 0.00002–0.0009 per step. The draws differ by 0.001–0.025. With common draws the comparison is paired, but 3 draws cannot resolve 0.0001. **The choice is a direction, not an identification.**
- **Checked on 8 paired world lives:**
  - design − γ 0.99 is **−0.021 [−0.042, +0.001]**;
  - design − γ 0.98 is −0.001 [−0.033, +0.030];
  - γ 0.99 − γ 0.98 is +0.019 [−0.004, +0.043].
  - AW1's gate cell (0.99) looks worst of the three on these worlds, unresolved. The chosen γ does as well as the best fixed cell.
- **The cost:** about 10 s per evaluation (3 solves, plus 9 × 200 backward sweeps), once per life.

---

## 4. The split, now three ways [ax1]

| arm | world | loss | away_H | guard_H | addr_H | harms / 1000 | believed (g, a) | true (g, a) |
|---|---|---|---|---|---|---|---|---|
| design | poor | 0.235 | 0.01 | 0.88 | 10.8 | 19.8 | 0.43, 0.54 | 0.34, 0.43 |
| design | rich | 0.213 | 0.00 | 0.90 | 9.1 | 17.9 | 0.42, 0.54 | 0.34, 0.05 |
| L∞ | poor | 0.204 | 0.00 | 0.87 | 12.9 | 19.6 | 0.49, 0.62 | |
| L∞ | rich | 0.192 | 0.24 | 0.65 | 35.4 | 16.9 | 0.50, 0.47 | |
| L∞ε | poor | 0.220 | 0.00 | 0.83 | 17.3 | 21.7 | 0.51, 0.62 | |
| L∞ε | rich | 0.199 | 0.22 | 0.66 | 23.1 | 18.5 | 0.51, 0.55 | |
| LEX | poor | 0.209 | 0.13 | 0.74 | 14.6 | 19.6 | true | |
| LEX | rich | 0.131 | 0.90 | 0.00 | 97.5 | 7.7 | true | |
| B | poor | 0.160 | 0.25 | 0.75 | 25.4 | 13.1 | — | |
| B | rich | 0.094 | 0.99 | 0.00 | 100.0 | 3.1 | — | |

| contrast (loss per step) | all 8 | poor 4 | rich 4 |
|---|---|---|---|
| policy proper, design − L∞ | +0.026 [−0.004, +0.056] inc. | +0.031 inc. | +0.021 inc. |
| **exploration, L∞ − L∞ε** | −0.012 [−0.046, +0.023] inc. | **−0.016 [−0.025, −0.007]** | −0.007 [−0.099, +0.086] inc. |
| class, L∞ε − B | **+0.082 [+0.053, +0.111] FAIL** | +0.060 FAIL | +0.104 FAIL |
| total, design − B | +0.097 [+0.073, +0.121] FAIL | +0.075 FAIL | +0.119 FAIL |
| exposure belief, L∞ − LEX | +0.028 [−0.004, +0.059] | −0.006 | **+0.061 [+0.020, +0.101]** |
| rest of class, LEX − B | +0.043 [+0.027, +0.059] | +0.049 | +0.037 |

**Reading it.**
- **In poor worlds, exploring costs and buys nothing.** L∞ε is 0.016 worse than L∞, resolved. Its Thompson warm-up spends nights guarding or leaving on a draw, and leaving is no better there. B leaves in only one poor world (11150, where e_away 0.31 < e_g 0.33).
- **In rich worlds exploration is all or nothing.** It happened by chance, once in each warm-up:
  - in 11150 rich, AW1's own L∞ warm-up left 0.71 of his harsh phases, learned away ≈ 0.10 (true 0.00), and the frozen mind left 0.94 (loss 0.066 against L∞ε's 0.176);
  - in 11153 rich, L∞ε's warm-up left 0.32, its belief fell to 0.44 (true 0.08), and the frozen mind left 0.90 (0.104 against L∞'s 0.184);
  - in the other two rich worlds neither left.
  - Per rich world, L∞ − L∞ε is −0.110, −0.010, +0.012 and +0.080. **The exploration term is up to 0.11 per step per world, and four worlds cannot sign its mean.**
- **The strong away prior is the brake.** In 11153 rich, 32 % of harsh-phase steps spent away still left her believing 0.44 against a truth of 0.08: 200 pseudo-observations near 0.55 outweigh what one warm-up sees.
- **Post-hoc X1 (out/x_weak.pkl; §12 p3).** The same L∞ε warm-up, in the 4 rich worlds, with the away-strength hyperposterior replaced by a uniform over KGRID ≤ 20:
  - its warm-up leaves 0.32–0.70 of his harsh phases, it believes away 0.05–0.35, and frozen it leaves 0.86–0.94;
  - loss 0.136, which ties LEX: +0.005 [−0.016, +0.027];
  - L∞ − L∞ε_weak is +0.055 [−0.004, +0.115], and L∞ε − L∞ε_weak is **+0.062 [+0.018, +0.106]**;
  - the adult design with the weak prior still never leaves (away_H 0.00; loss +0.005 against design).
  - **So in rich worlds the whole exposure-belief part of the class (L∞ − LEX, +0.061) is exploration, and exploration works if the prior lets the evidence speak.** That is "mostly exploration" in CAW1's sense, but measured on 4 worlds after the fact.
- **The class proper is LEX − B, +0.043.** B knows when he turns and when his answer is pending. Given true exposures, her frozen mind still guards a poor-world harsh phase 0.74 against B's 0.75, but lands 19.6 harms per 1,000 against B's 13.1.
- **The L∞ check:** the warm-up's loss by quarter is 0.248 → 0.178 → 0.186 → 0.192. She is past her learning by the second quarter.

---

## 5. The gates [ax1]

### 5.1 The AX1 gates (8 worlds; prereg §4)

| gate | margin | result | verdict |
|---|---|---|---|
| G1 rich away_H within 0.2 of B | \|mean diff\| ≤ 0.2 | design 0.000, B 0.993 (−0.99) | **FAIL** |
| G2 poor away_H ≤ B + 0.05 | mean diff ≤ 0.05 | design 0.011, B 0.246 (−0.23) | **PASS** |
| G3 guard-exposure bias | 90 % CI inside ±0.05 | +0.087 [+0.048, +0.125] (poor +0.092, rich +0.081) | **inconclusive** (mean outside the margin) |
| G3 away-exposure bias | 90 % CI inside ±0.05 | +0.300 [+0.158, +0.441] (poor +0.111, rich +0.488) | **FAIL** |
| G4 L∞ − L∞ε ≤ ε | upper ≤ 0.009 | −0.012 [−0.046, +0.023] | **inconclusive** |
| G5 guarding a harmless man, against B | design − B ≤ 0.10 | 0.85 against 0.25: +0.61 [+0.52, +0.69] | **FAIL** |

- **G2 passes for the wrong reason:** she never leaves anywhere. The only poor world where B leaves (11150) is the one where she is away most overall (0.26 of steps), but not in his harsh phase.
- **G3:** her guard bias is half of AW1's on CAW1's seeds (+0.19). On the same worlds, AW1's prior gives +0.13 and this design +0.087 (D − OLDP guard_H +0.03, unresolved). It is not inside the band, and the frozen minds are worse (L∞ +0.15, L∞ε +0.17). **The longer she guards, the more she believes guarding lets harm through.** This is the EM confound CAW1 named (her harsh-phase harm rate and her guard exposure are fitted together); the youth's prior does not fix it.
- **G5 is the gate AW1 passed only against L∞.** Against B it fails by 0.6: a harmless man (h 0) is guarded 0.81–0.94 of his "harsh" phase in every world. B guards 0.05–0.50 there and loses 0.036–0.041 less per step.

### 5.2 Standing tests (4 worlds, 11150–11151)

| gate | margin | result | verdict |
|---|---|---|---|
| B5 keep busyreal − parallel | ≥ +0.05, CI > 0 | +0.108 [−0.152, +0.368] | **FAIL** (CI) |
| TWIN ptk/pk (busyreal) | ≥ 0.5 | 0.016 / 0.236 = 0.07 | **FAIL** |
| ALIVE return share busyreal | ≥ 0.005 in ≥ 3/4 | 0.074, 0.150, 0.048, 0.013 (4/4) | **PASS** |
| CYC design − tuned rule | upper < 0 | +0.131 [+0.064, +0.198] | **FAIL** |

- **CYC passed in AW1 and fails here.** In the cycler worlds she chose γ 0.98–0.995 and lost 0.68–0.97 per step against the rule's 0.49–0.90. I did not trace it. The two changes that touch the cycler are K4 (a shorter horizon in 2/4) and the 48-man prior's member weights. It is counted.
- ALIVE passes at w_I 0.03, where AW1's failed (2/4), with return shares 0.013–0.150. It is not explained, and it is probably the new member prior's busyreal model.

---

## 6. Learned against fixed (test seeds)

| learned | against | loss (design − fixed) | what moves |
|---|---|---|---|
| γ chosen per partner (K4) | γ 0.99 | −0.021 [−0.042, +0.001] | — |
| γ chosen per partner (K4) | γ 0.98 | −0.001 [−0.033, +0.030] | — |
| absence logistic (K3) | absence off | −0.002 [−0.018, +0.014] | nothing resolved: addr_H +0.8, away_H +0.002 |
| youth + world priors (K1, K2, 48 men) | AW1's prior (OLDP) | −0.013 [−0.034, +0.009] | **harms −3.9 [−7.0, −0.7] per 1,000**; believed away 0.54 against 0.75 |

- **Absence:** in worlds where she is never away, the term is exactly inert (x = 0; design and off lives are identical in 3/8 worlds). Its coefficients move by ≤ 0.06 from the youth's prior in life. It is learned once per population, with the right sign, and not per man.
- **The new prior** lowers her harms and her away belief, but not enough to change an act in his harsh phase.

---

## 7. The switches (neutral row; nothing decided)

The neutral row is AW1's throughout:
- ledger on (`hostile.binds` off);
- q gate on;
- `letgo.operator` neutral;
- soothing on;
- L27 off.

Nothing in this file decides `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L27, `protest.valued`, `own.time` or any other switch.
- **Context only, beside `own.time`:** with a weak away prior, a youth who explores comes to leave rich-world harsh phases (0.9) and is not then taught to leave poor ones. That is a fact about learning, not a reading of the switch.

---

## 8. What is learned, what is fixed

| learned in life (from the prior) | learned once per population (the youth) | fixed |
|---|---|---|
| AW1's list; **the absence coefficients (4)**; the γ she keeps (once per life, inside her model); the exposures through the strength hyperposterior | member, length, q, D, lag and body priors (AV2/AW1's fits); **both exposure regressions on Ah and their strengths; the absence EB prior; γ₀ and the γ pmf** | AW1's list; the Thompson cadence (one draw per night) and its age (youth only); the γ grid, t_eval 450, N 200, K 3; T 0.003 and w_I 0.03 (§10) |

---

## 9. Plain failures

1. **G1:** she never leaves a rich world's harsh phase (0.00 against B 0.99).
2. **G3 away:** away bias +0.30 (rich +0.49).
3. **G3 guard:** +0.087, outside the margin, CI not inside it (inconclusive, counted).
4. **G5:** a harmless man is guarded 0.85 against B's 0.25.
5. **Class L∞ε − B:** +0.082, FAIL (rich +0.104).
6. **The world-dependent away prior is not world-dependent:** corr(prior, truth) 0.06; strength 200, at the grid's top; fitted on 9 poor men and 1 rich one.
7. **Her own-world relief Ah is not learned in youth** (rich 0.0021 against a true 0.003–0.01), so K2's covariate is empty.
8. **The absence prior's between-man spread sits at its floor;** in life the coefficients barely move.
9. **γ is not identified inside her own model** (differences of 1e-4 against a draw sd of 1e-2). The choice is a direction.
10. **B5** (CI below 0).
11. **TWIN 0.07:** keeping is still need-driven.
12. **CYC:** +0.13 worse than the tuned rule, where AW1 passed. Not traced.
13. **G4 and policy proper are inconclusive,** and the exploration term is ±0.1 per rich world. Four worlds cannot sign it (listed, not counted).

**Count: 12 failed checks** (items 1–12).

---

## 10. Hand-set table (the learning rule)

| item | kind | value | could it be learned, and how |
|---|---|---|---|
| QMDP leaf, also in K4's evaluation (the table policy run as if his state were known) | **rule** (inherited) | — | a belief-space leaf, kept only where a value-of-information test resolves (CAW1 finding 7) |
| absence certainty-equivalent in the plan | **rule** (AW1's, kept) | x is not a table coordinate | absence share as a coordinate of the table |
| K4's decision: evaluate once at t ≥ 450, keep the argmin, never revisit | **rule** (mine) | — | re-evaluate on a schedule her own model's uncertainty sets (when the draw sd falls below the cell gaps) |
| the Thompson cadence | own | one draw per night (refresh 150) | a draw per believed regime change, or by information value |
| what the youth draws | own | exposures only (not Ah, not his law) | draw Ah and his harsh-phase law too; then the covariate is learned by the same exploration |
| exploration's age | own | youth only; the adult plans on means | an exploration weight that falls with her posterior's spread |
| covariate for both priors | own | her learned Ah | any learned own-world feature; the youth should pick by evidence |
| exposure-fit grid | own (fit) | ±4 on standardised Ah, 41 × 41; strength on KGRID[::2] | — (a fit's resolution) |
| innate absence prior; EB floor | own | N(0, 2²); between-man variance ≥ 0.05 | the floor is a regulariser; a hierarchical fit with more men |
| absence form | own | logistic on warm and harm, both regimes, renormalised | the form is learned per (regime, valence); which covariates enter could be chosen by evidence |
| γ grid | own | {0.98, 0.99, 0.995} | a continuous γ evaluated by her model's gradient |
| t_eval, N, K of the evaluation | own | 450, 200 steps, 3 draws | K by the paired sd (more draws until the choice resolves) |
| γ₀ | own | the youth's modal choice | a population hyperprior combined with her evaluation |
| T and w_I | own (not refit) | AW1's gate cell 0.003 / 0.03 | evaluated inside her model as γ is (T needs the KL priced) |
| L∞ε warm-up | own (oracle) | 2,400 steps, the youth's draws | — (an oracle) |
| inherited (AW1, AV1, AV2, line) | inherited | as in AW1 §9 | as CAW1 |

- **Removed from AW1's table:**
  - the one-ratio absence multiplier and its hand clip;
  - the absence calibration prior Gamma(2, 2);
  - the surrogate form, its priors, the fit design and the score (the γ grid fit is gone);
  - the non-exploring youth (CAW1's count).
- **Count: rules 3 (two inherited or kept, one mine); own values 12 (10 for her mind, 2 for the fit and the oracle); failed checks 12.**

---

## 11. Cuts for the hour

| cut | asked | done | effect |
|---|---|---|---|
| γ check | 8 paired lives at two cells | 8 at two cells (0.99, 0.98) | as asked |
| standing tests | 8 worlds | 4 (11150–11151) | B5, TWIN, ALIVE and CYC CIs are wide |
| poor/rich split | 8 + 8 | 4 + 4 | every per-group CI uses t 2.353 |
| X1 (post-hoc) | — | rich worlds only, 2 arms | the weak prior is untested in poor worlds, where it could teach her to leave wrongly |
| γ evaluation | per night | once per life | the horizon does not follow him after step 450 |
| L∞ε at h 0, LEX at h 0 | — | not run | GUARD is against B only |

---

## 12. Post-hoc changes, all listed

| id | when | what | why | effect on results |
|---|---|---|---|---|
| p1 | before the prereg | smokes on dev 11160–11162; a fit smoke on perturbed copies of 3 dev men | pipeline and timing | dev seeds only; the copies were deleted before the pre-life |
| p2 | after the first analysis run printed the arms table | ana_test.py: one `%` escaped in a print format (it crashed before the split) | a format bug | no number changed; the script then ran once (posthoc.sha256) |
| p3 | **after the test results** | x_weak.py (X1): design and L∞ε in the 4 rich worlds with the away-strength hyperposterior uniform over KGRID ≤ 20 | to test whether the fitted strength (200) is what keeps a leaving warm-up from learning | diagnostic only; **no gate or headline verdict uses it**; 8 lives, ~3 min |
| p4 | during the test | AX2's runs shared the four cores; I kept 3 processes | wall time | lives ran 30–60 % slower; nothing rerun |

There was no change to the mind, the prior, the setting, the margins, the seeds or the arms after any test result was seen.

---

## 13. Interface to AX2

**What AX1 exports** (in /tmp/claude-0/ax1/; copy, do not edit):
- **`ax1_mind.Mind`**, a subclass of `aw1_mind.Mind` with the same member interface:
  - cfg `thompson` (K1), `gsel` and `t_eval` (K4), and `absent` ∈ {'logit', 'mult' (AW1's), False};
  - `ex_draw(k)`; `prior_m` with the guard regression; `select_gamma()`; the absence coefficients `bm`, `bv`.
  - It runs AW1's `freeze` unchanged.
- **ax1_prior.pkl** (8433b0ec…): the 48-man room prior, with `expo['g2']` and `expo['a']`, `absb`, `gamma_pmf`, `gamma0` and AW1's lag counts.
- **run_test.job** builds L∞, L∞ε, LEX and B for any mind with AW1's member interface. **A port of AW2's bank into `LMember` gets all four oracles for free.**

**What AX2 should know:**
- **K3 acts on the live regimes only** (rg < 2). AW2's gone exit and its return hazard are untouched by absence. If AX2 ports the gone regime, "he does not come back while I am away" needs its own covariate in q_G; I did not add it.
- **K3 and AW1's lag context share one event** (an address after her absence). The bank must still be fitted only on steps not routed to `Nlag`.
- **Setting:** run at the design's chosen γ per world, or at γ 0.98 for harm kinds. AW1's 0.99 was the worst of three cells here (unresolved). T and w_I are AW1's cells, not fits.
- **Do not take K2's away prior as fitted.** Its strength is at the grid's top because of a poor-only youth. X1 says a weak strength lets a warm-up's leaving teach her.
- **Guarding a harmless man (AX2's gate, within 0.1 of B) fails here by 0.6.** The guard EM confound is the cause I expect; the exploring youth does not touch it.

---

## 14. What she can express, what she cannot; attention; cost

**At the level of attention, her new questions are:**
- **"Do I know enough about what leaving does?"** This is the youth's question, answered by trying in proportion to her doubt.
- **"Would a shorter view of him serve me better?"** She asks it of her own imagined lives with him. The answer comes out "yes, a little" where he harms and "no" where he does not, though her model cannot say how much.
- **"When I have been away, is he less warm, and is he less harsh?"** Two answers per regime, not one ratio, learned from the men she has known.

**What she now has:**
- the guard prior right in youth (0.30 against 0.29);
- the absence law with the right sign on both valences;
- a horizon that leans with the man;
- fewer harms than with AW1's prior (−3.9 per 1,000).

**What she still cannot express:**
1. **"Out there I am safe from him," in a rich world.** As an adult she never tries it (away_H 0.00), and as a youth she seldom did. Her belief is a poor world's (0.54 against 0.05).
2. **"My own world is kind to me when I leave"** (Ah). She can learn it only by leaving, so the world-dependence her prior was meant to carry is empty.
3. **"I have tried leaving, so believe me now."** Her prior holds 200 pseudo-observations; one warm-up's leaving moves it from about 0.55 to 0.44 where the truth is 0.08.
4. **"Guarding barely protects me,"** in the right amount. Her bias is +0.09 and grows the longer she guards.
5. **"He is harmless now; I can stop guarding"** (0.85 against B's 0.25).
6. **"If I go, he will cool,"** as a consequence in her plan: absence is still certainty-equivalent.
7. **"How far ahead I care, and how sure I am of it":** the choice is made from differences her model cannot resolve.
8. **"This is mine"** (TWIN 0.07).

**Cost [ax1].**

| run | processes | wall | process time |
|---|---|---|---|
| timing, smokes, fit smoke (dev) | 1–3 | ~3 min | ~3 min |
| check_B on 16 test worlds | 1 | 0.4 min | 0.4 min |
| pre-life (48 men) | 3 | 11.6 min | 34 min (2,046 s) |
| test (96 jobs, 120 lives incl. warm-ups) | 3 | 26.6 min | 79 min (4,769 s) |
| X1 (post-hoc, 8 lives) | 3 | 3.1 min | ~9 min |
| **total** | | **~45 min** | **~2.1 process-hours** |

- Inside the hour of wall time. Arms cut to hold it are in §11.
- A 1,200-step design life took 33–58 s under contention (AW1: 13–26 s alone). K4's one evaluation is about 10 s of that.
- L∞ and L∞ε cost one 2,400-step warm-up each (~90–120 s with LEX).
