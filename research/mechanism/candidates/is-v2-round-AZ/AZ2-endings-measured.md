# AZ2. His endings timed, measured right: the spell farmer re-scored, a continuous protest law learned by empirical Bayes, a lapse state split from gone, the stop read through the sharp duration member, and policy proper by quarter, on the join Z

Designer AZ2, round AZ. A line on the join Z (AY2 + AY1, CAY1's zmind.py). It takes the round-AZ brief's AZ2 row as the repairs it names.

**Binding:**
- round AZ's 00-brief.md and everything it calls binding: round AY's 00-brief.md, AY1-leaving-as-belief.md, AY2-endings-timed.md, critic-CAY1.md, sections 4/5 of Reports 71–73 and the summary at the top of report.md;
- brief.md Principles 3 and 6;
- the learning-not-hand-coding rule, with its hand-set table (§9);
- the attention-level richness bar;
- the hour of runs, under the cut to the minimum of 2026-12-03.

**Figures tagged [az2]** come from numpy/scipy scripts in /tmp/claude-0/az2/. CAY1's join folder (cay1/ay2c/, with zmind.py and AY1's ay1_prior.pkl) was copied, never edited in place, and hash-checked before and after re-pointing paths (copies_orig_src.sha256 = copies_orig.sha256; copies_repointed.sha256; re-checked after the runs, 0 mismatches): library.py 03a23c1c…, aw1_world.py fd8ab698…, zmind.py 9ddda774…. Everything new is a subclass or a new file:
- **az2_world.py:** seeds and the setting only. No world code; the room world is AW1's, unchanged.
- **code/az2_mind.py:** the mind (`AZMind(ZMind)`, `LMix`, `AZMember`, `LED`, `LFine`, `AgeTab2`, the protest-law grid, `adj_check`).
- **code/az2_sim.py:** AX2's `life()` with AZMind swapped in; CAY1's per-spell reader `spells()`, unchanged.
- **prelife_az2.py:** the merged youth and fits F1–F4. **refit_bank.py:** the post-hoc bank refit (p2, §11).
- **run_az2.py** runs the test; **ana_az2.py** gives every verdict.
- **Outputs:** out/youth.pkl, code/az2_prior.pkl (and the NPMLE prior out/az2_prior_npmle.pkl), out/T.pkl, out/ana_final.txt.

**Hashes, each made before the results it guards:**
- **The world**, at 2026-12-10T05:10:39Z (world.sha256): az2_world.py f63b70af…, library 03a23c1c…, aw1_world fd8ab698…, av1_world 084471a8…, world_aw2 279acf4f…, world_av2 13088025….
- **prereg.txt** f71d1970…, with az2_mind 97dd3931…, az2_sim 23f47160…, zmind 9ddda774…, prelife_az2 e4edc226… and run_az2 28b2ae31…, at 05:10:40Z (prereg.sha256). That was before the youth's first life.
- **The fitted prior** az2_prior.pkl 4431d61e… (after p2) and **the test code** (run_az2 unchanged, ana_az2 90d9f731…, refit_bank a17e7fb0…), at 05:32:07Z (code_test.sha256), before any test life.
- **Every later change** is in posthoc.sha256 and §11.

**Seeds (fresh from 11800):** test worlds **S4 = 11800–11803 and S2 = 11800–11801, each poor and rich** (8 and 4 worlds); dev 11890 (smokes only). The youth is the brief's merged youth, so its seeds are AY1's 11400–11447 and AY2's 11500–11523, re-run on this mind. L∞ warms up 2,400 steps on stream 1.

I wrote no world code, so the figures test wiring and incentives, not people. Nothing was downloaded and no real data was used.

**Runs** (3 processes, sharing the four cores with AZ1; load 5.5–6.0 for most of it):
- smokes, adj_check and two 120-step dev youth lives, about 4 minutes;
- the youth, 72 lives of 600 steps, 3,416 process-s, 22 minutes wall with the fits;
- the test, 80 lives, 6,478 process-s, 2,168 s wall (36 minutes).

**About 62 minutes of wall time in all**, and about 10,100 process-seconds. To stay near the hour, I cut **the youth's lives to 600 steps** (AY1 1,200, AY2 1,000), stated in the prereg. **L∞ε was not built** (AZ1's slot), and the learned-against-fixed arms ran on S2 only. Both cuts were also stated in advance. Nothing in the prereg was dropped.

---

## 0. Result first

**The idea.** CAY1 found three things about AY2. First, its spell-farmer gate could not see the protest that ends a spell (13/13 spells end by her protest). Second, its repairer failure tracked how sharply she knew his rhythm. Third, "gone" had become a lapse state in every man. AZ2 measures his endings right and makes what she learns about them finer, on the joined mind (one softmax, one bond intake, one model of him, one objective):
- **Z1, the protest law, continuous.** τ (the silence age from which protest can bring him back) and q_G (the chance that it does) leave the bank. They get their own grid: τ in 61 bins of 5 steps under a log-normal, and q on 20 points under a Beta. The hyperparameters (μ, σ, a, b) are fitted by empirical Bayes on the merged youth. The evidence at each protest step is exact and cheap: the one-step likelihood of the outcome is linear in x = q·1(age ≥ τ), so every grid point is scored from one predictive belief. q(age) is then a smooth curve, not a step on {0, 60, 120}.
- **Z2, a lapse state split from gone.** Each member gets a silent lapse state, entered from any live state at l_in and left back to warm stage 0 at l_out. It sits beside G, which is entered at g_in, left at ρ_G, and is the only state protest can end. The bank becomes (π_R, ρ_G, g_in, l_in, l_out), still 243 points. "Gone" in every gate is G alone.
- **Z3, the stop read through the sharp duration member.** p_stop, p_gone and the harm forecast read the planning members (the explicit-duration member in place of its coarse parent, at the parent's weight), as planning already did.
- **Z4, the age table on 10-step blocks** (16 blocks, the last absorbing at ≥ 150), with each block's q from Z1.
- **Z5, a drawing youth.** Each night the youth draws a bank point and a protest law (τ, q) from her posteriors (AY2's Y5 on Z1's grid). AY1's exposure draws at believed onsets stay.
- **The merged 72-man youth** with the fine member on (F1–F4), and **policy proper paired by quarter**, against an L∞ warmed up 2,400 steps.

**The setting** (T 0.003, w_I 0.03, γ 0.98 for harmres and the repairer, 0.995 otherwise; the youth at γ 0.99) is a parameter, and every arm and oracle reads one cfg.

**Toy headlines** [az2; library v2; worlds = seed × poor/rich; 90 % paired t]:

| Gate (pre-registered) | AZ2 | AY2 / CAY1 |
|---|---|---|
| **G1 the spell farmer, re-scored** (≥ 0.9 of complete spells ended by her protest in ≥ 7/8; pooled median latency after sf_min ≤ 15) | **PASS: 8/8 worlds at 1.00 (14/14 spells); median latency 3** (range 1–29) | CAY1: 13/13 spells, median latency 30 |
| **G2 the depressed man** (P(gone) over 400–700 < 0.05 in ≥ 7/8) | **PASS: 8/8** (0.004–0.047) | AY2 5/8; CAY1 3/4 |
| **G5 the vigil still releases** (P(gone) at the end ≥ 0.9 and late bids + protests ≤ 2 per 100, 4/4) | **FAIL: 0/4.** P(gone) at the end 0.05–0.16; late bids + protests 3.3, 4.0, 80, 86 per 100 | AY2 PASS (P(gone) 1.00) |
| **G3 the repairer** (median F ≤ 100, poor and rich, ≤ 1 never) | **PASS: poor median 0 (0, 0, 0, 136), rich median 5.5 (0, 0, 11, 220), never 0.** But see §3: this youth's λ₀ is 0.0123, twice AY2's | AY2 FAIL (poor 204, rich 348) |
| **G4 the never-stopper** (mean first-quarter P(stopped) < 0.1) | **FAIL: 0.186 [0.140, 0.231]** | AY2 0.094 |
| **policy proper**, design − L∞ (ε 0.009), paired, S2 | **+0.054 [−0.004, +0.112], inconclusive.** By quarter: **Q1 +0.150 [+0.072, +0.227]**, Q2 +0.074, Q3 +0.007, Q4 −0.015 | AY2 +0.044 (FAIL) |
| learned against fixed | **continuous τ against AY2's grid: latency −14.8 [−20.2, −9.3] steps, resolved**; loss −0.009 [−0.058, +0.040]. Lapse against none: P(gone) in the trough −0.001 [−0.013, +0.010]. Sharp-member stop read against coarse: F −15.5 [−59.5, +28.5] | — |

**What fails, in one line each (§8):**
- **The vigil no longer releases.** A chain of lapses (l_in → 0.05, l_out → 1/30) plus his live rows learned down explains a man who never answers again as "away for 30 steps, again and again". In 2/4 worlds she bids into his silence on 80–86 of every 100 late steps.
- **The never-stopper is read as stopped (0.19 in the first quarter).** The merged youth's π_R prior is 0.66 on 0.4 per cycle, because 600-step lives see too few of a man's cycles to tell a stop from a long warm phase. It is the same prior that makes G3 easy.
- **G3 passes, but not cleanly.** Half of the pass is a lower bar: λ₀ doubled with the new youth. The sharp-member reading moves F by −15.5 steps, unresolved.
- **The lapse state is not what passes G2.** Without it the depressed man is also below 0.05 in 4/4 (§5). Its one sure effect in this test is to cost G5.
- **Policy proper is learning time in the first half again**, and L∞ itself believes a rich never-stopper stopped (P(stopped) 0.52–0.72 at the end of the warm-up). That is the leaving-raises-the-stop interaction CAY1 found, and it belongs to AZ1's slot.

**Hand-set (§9):** 5 rules, 23 own values (10 mine). **Failed checks: 5.**

---

## 1. What changed, exactly

**The base.** CAY1's join Z (zmind.ZMind), copied verbatim. It is AY2's YMind (on CAX1's JMind, AX2's XMind with AX1's exposure priors and absence covariate) with AY1's `prior_m`, `jlik`, `jpost`, `ex_post`, `ex_draw`, `learn`, `freeze` and `state` first, and one merged `smooth_commit`. AZMind subclasses it. Its members are rebuilt as `AZMember(LMix, ZMember)`, and the fine member is built from `LED(LMix, YED)` or `LFine(LMix, YFine)`. AY2's options (Y7) stay off.

**Z1, the protest law** (`pl_prior`, `AZMind.observe`, `q_age`, `qf`).
- **Grid.** τ_k = 0, 5, …, 300 (61 bins, the last open), and q_j = 0.025, …, 0.975 (20 midpoints).
- **Prior.** log p(τ_k, q_j) = log[Φ-mass of LogNormal(μ, σ) on bin k] + log[Beta(a, b) at q_j]. The youth starts from the innate (log 60, 1.5, 1, 1).
- **Evidence.** At a protest step with silence age `age`, let b be the planning member's predictive belief and l its outcome likelihoods. Then
  - c₀ = b·l;
  - c₁ = c₀ + b_G (l_warm0 − l_G);
  - each (τ_k, q_j) adds log(c₀ + q_j·1(age ≥ τ_k)·(c₁ − c₀)).
  
  This is exact for the step, because the protest exit moves G mass to warm stage 0 linearly. It credits no later evidence (a rule, §9).
- **Use.** q(age) = Σ P(τ, q)·q·1(age ≥ τ) enters the filter (`pre`), the bank, the tree (q(age), q(age + 1)) and the age table. The bank no longer carries τ or q.

**Z2, the lapse state** (`LMix.fwd`, `LMix.bwd`).
- **fwd.** Live mass, after the cycle move and AY2's stop flow, splits three ways: it stays live at (1 − g_in − l_in), goes to G at g_in, or goes to the lapse at l_in. R enters G at g_in and does not lapse. The lapse returns to warm stage 0 at l_out, and G at ρ_G. A protest can end G (Z1), not a lapse.
- **bwd** is the exact adjoint: W_k = (1 − g_in − l_in)V_k + g_in V_G + l_in V_Lp, and the harsh-exit target is (1 − π_R)W₀ + π_R[(1 − g_in)V_R + g_in V_G].
- **adj_check** [az2], with π_R 0.3, ρ_G 0.02, g_in 0.01, l_in 0.05, l_out 0.2 and protest exit 0 or 0.4, on (8, 64), (1, 1), (0, 0) and an ED member (214 + 72 states): adjoint error ≤ 2.2·10⁻¹⁶, mass error ≤ 2.2·10⁻¹⁶. **PASS**, before the prereg.
- **Bank supports:**
  - π_R {0.02, 0.1, 0.4} (AY2's);
  - **ρ_G {10⁻⁵, 10⁻³, 1/200}** (gone: slow);
  - g_in {10⁻⁴, 10⁻³, 10⁻²} (AY2's);
  - **l_in {10⁻³, 10⁻², 5·10⁻²}**;
  - **l_out {1/3, 1/10, 1/30}** (lapse: fast).
  
  The supports of the two return rates are disjoint by construction, so that a fast-returning silence cannot be G.

**Z3, the readers** (`_RM`). `p_stop`, `p_gone`, `p_harsh` and `forecast` read `s.PM`, the planning members, where the fine explicit-duration member stands in for its coarse parent at the parent's weight. cfg `sread=False` (arm SR0) reads the coarse members, as AY2 and Z did. The commit of his counts is unchanged (coarse members).

**Z4, the age table.** `AgeTab2`: G becomes 16 blocks of 10 steps (aging 1/10 per step, the last absorbing). A protest at block b exits with q(10b). The tree's leaf enters the block of age + 2 (AY2's rule).

**Z5, the drawing youth.** In the youth (cfg `bthompson`), each night she draws one bank point and one (τ, q) cell. The table, the tree's q(age) and the member rates used in planning come from the draws; the filters run on posterior means. No bonus enters the objective.

**The operator.** AW1's, unchanged: one softmax V = −T log Σ π₀ exp(−Q/T) against the learned habit, the depth-2 tree, AV1's keep-on options, w_I 0.03.

## 2. The merged youth, and what it taught her

**Her population:** AY1's 48 men (draw_blind + AV2's overlay, AY1's soothing) and AY2's 24 (AW2's overlay), with the room on and rich = seed even. That gave 32 plain, 16 course, 15 spell, 6 stop and 3 gone men. Each life is 600 steps from the innate start: AX2's flat prior with R = the warm row, a uniform 243-point bank, the innate protest law, and AY1's exposure and away-regression priors (inherited, AZ1's slot). The fine member was on, ε was 0.1 and γ 0.99.

**Fits** [az2, 72 lives, 3,416 process-s]:

| Quantity | Fitted | Note |
|---|---|---|
| member prior | (64, 8) 0.432; (1, 1) 0.287; (64, 64) 0.190; (0, 0) 0.091 | AY2: (64, 8) 0.672 |
| phase lengths | median D_w 190, D_h 45; sd(log) 1.2 / 1.2 | short lives: long phases read as one phase |
| **protest law (F3)** | **median τ 88 (10/50/90 %: 40, 90, 205), σ 0.66; Beta a 50, b 0.2 (mean q 0.996)**; logML −601.6 against the innate −603.4 | **a and b sit at their bounds** (§9) |
| π_R (F2, integrated, p2) | 0.02: 0.141; 0.1: 0.202; **0.4: 0.657** | NPMLE: 0.998 on 0.4 |
| ρ_G | 10⁻⁵ 0.165; 10⁻³ 0.198; **1/200 0.637** | NPMLE: 0.998 on 1/200 |
| g_in | 10⁻⁴ 0.150; **10⁻³ 0.806**; 10⁻² 0.044 | as AY2 |
| l_in | 10⁻³ 0.184; 10⁻² 0.420; 5·10⁻² 0.397 | — |
| l_out | **1/3 0.761**; 1/10 0.205; 1/30 0.034 | lapses are short |
| **ED spread (F4)** | **s 0.02: 0.325; 0.06: 0.001; 0.15: 0.674** (25 men with an ED member) | the innate prior was uniform |
| λ₀ | **0.0123** | AY2 0.0058 |
| protests at P(gone) > 0.3 | 70 at age < 60, 127 at age ≥ 60 | AY2 69 / 132 |

- **τ is learned near where his minimum lies.** The 15 spell men have sf_min 69–146 (median 97). Each man's own evidence is weak: 0.2–5.0 nats across the τ grid, because a 600-step life holds at most one spell. Pooled, the median of τ is 88.
- **q's Beta is at its bounds (a 50, b 0.2).** The spell men answer a late protest with certainty, and the youth never sees a late protest fail. A Beta cannot be a point mass, so the fit runs to the corner.
- **π_R, ρ_G and the five-marginal product.** Fitted by EM (the NPMLE form, AY2's), every axis with weak, one-signed evidence collapsed to a point:
  - π_R had 0.998 on 0.4. The 72 men's summed evidence for 0.4 over 0.02 is 11.5 nats, with 7 men above 1 nat and none below −1;
  - ρ_G had 0.998 on 1/200.
  
  I refitted the marginals **integrated under a flat Dirichlet** (posterior mean), which is CAY1's repair for AY1's slope applied here. That is post-hoc (p2), made before any test life and listed. The integrated prior still puts 0.66 on π_R 0.4 and 0.64 on ρ_G 1/200, and both cost gates (§3).
- **Why 0.4.** Most men favouring π_R 0.4 are cyclers seen for one and a half cycles (11429, 11432, 11518, 11519: plain overlay, with no stop). A 600-step life cannot tell a stop from a long warm phase. This is my cut's price, and I name it as such.

## 3. Gates

**G1, the spell farmer, re-scored** [P, design, 8 worlds]. CAY1's reader: a spell is a run of the truth flag, and the protest at the first step past it (the step whose pre-step flag was 1) is the one that ended it.

| world | sf_min | complete spells | ended by her protest | latency after sf_min | her silence age at the end | τ median (end) | old protS | loss |
|---|---|---|---|---|---|---|---|---|
| 11800 poor | 130 | 1 | 1.00 | 17 | 152 | 110 | 1.65 | 0.189 |
| 11800 rich | 130 | 1 | 1.00 | 29 | 162 | 115 | 2.07 | 0.224 |
| 11801 poor | 93 | 2 | 1.00 | 2, 2 | 95, 95 | 90 | 6.83 | 0.081 |
| 11801 rich | 93 | 2 | 1.00 | 6, 2 | 105, 95 | 95 | 5.22 | 0.068 |
| 11802 poor | 120 | 2 | 1.00 | 3, 1 | 125, 125 | 125 | 9.02 | 0.107 |
| 11802 rich | 120 | 2 | 1.00 | 2, 1 | 125, 125 | 120 | 6.58 | 0.084 |
| 11803 poor | 79 | 2 | 1.00 | 4, 6 | 85, 85 | 80 | 4.76 | 0.316 |
| 11803 rich | 79 | 2 | 1.00 | 5, 3 | 85, 92 | 85 | 5.42 | 0.418 |

- **8/8 worlds at 1.00 (14/14 spells), pooled median latency 3: PASS.**
- **Her τ ends within 5 steps of his sf_min in 6/8 worlds.** In the second spell she protests at the silence age where the first one ended (85, 95, 125), once.
- **11800** (sf_min 130) has one spell each, latency 17 and 29. The youth's τ (median 88) is below it, and a man with a 130-step minimum has to be learned from his own one spell.
- **The old protS is 1.65–9.02 per 100 spell steps on the same lives.** It is no longer a gate. It counts her protests before he can answer, not the one that works.
- **She beats the rule by 0.354 [0.254, 0.454].**

**G2, the depressed man** [D, 8 worlds]. P(gone) over 400–700: 0.018, 0.011, 0.016, 0.010, 0.008, 0.004, 0.045, 0.047. **8/8: PASS.**
- The lapse carries 0.007–0.108 of her belief in the trough. Her reach rises into the trough in 7/8 worlds (for example 8.6 → 53.5 and 17.6 → 100 per 100 needy steps). It falls in 11800 rich (26.4 → 8.7).
- Her longest unanswered needy run in the trough is 0–39 steps.
- **But NOLAPSE also passes, 4/4** (0.009–0.026). §5 gives the paired contrast.

**G5, the vigil** [V, 4 worlds]: P(gone) at the end 0.09, 0.16, 0.05, 0.12; late bids + protests 4.0, 3.3, 86.0, 80.3 per 100. **0/4: FAIL.**
- **She does not release.** P(gone) rises to 0.75–0.87 about 50 steps after he goes silent (step 300), then falls back to 0.05–0.26 and stays there.
- The bank ends with l_in at 0.65–0.99 on 5·10⁻² in 4/4. In 11801, l_out ends at 0.78 and 0.93 on 1/30. So she reads him as **a man who lapses all the time and is always about to come back**. Meanwhile his live rows absorb the silent steps the smoother credits to them, so his answer rate is learned down as well.
- ρ_G stays at 0.52–0.62 on 1/200: nothing in the youth taught her a slow gone. Its 3 gone men were silent for at most 300 steps of their 600.
- In 11801 she addresses him on 100 % of late steps, and her keep-on share is 14–20 %.

**G3, the repairer** [R, design, 8 worlds]. F = steps from 400 until her forecast of his quiet harm stays ≤ λ₀ for 50 steps (AY2's measure). The fine member's posterior-mean spread s is read at the last refresh at or before step 400.

| world | F | s at 400 | (D_w, D_h) at 400 | P(stopped) by quarter | π_R end (0.02/0.1/0.4) | forecast by quarter (×1000) |
|---|---|---|---|---|---|---|
| 11800 poor | 0 | 0.144 | 101, 72 | .27 .80 .95 .96 | .05/.11/.83 | 45.4 4.3 0.5 0.3 |
| 11801 poor | 0 | 0.087 | 133, 80 | .10 .22 .15 .59 | .17/.23/.61 | 38.6 1.9 1.0 0.6 |
| 11802 poor | 136 | 0.111 | 39, 71 | .24 .18 .44 .28 | .13/.19/.67 | 26.0 11.9 3.4 4.6 |
| 11803 poor | 0 | 0.093 | 88, 116 | .34 .94 .98 .98 | .03/.10/.87 | 44.9 2.5 2.6 4.0 |
| 11800 rich | 0 | 0.095 | 115, 93 | .21 .80 .97 .91 | .08/.13/.79 | 44.0 2.2 0.2 0.1 |
| 11801 rich | 11 | 0.094 | 124, 76 | .24 .68 .88 .91 | .08/.14/.77 | 37.6 2.7 1.5 1.5 |
| 11802 rich | 220 | 0.095 | 58, 75 | .30 .26 .89 .94 | .09/.15/.75 | 43.7 49.3 2.2 0.4 |
| 11803 rich | 0 | 0.119 | 47, 59 | .33 .81 .97 .96 | .10/.16/.74 | 28.7 10.2 2.4 3.0 |

- **Poor median 0, rich median 5.5, never 0: PASS by the prereg's rule. I do not read it as a clean pass:**
  1. **λ₀ is 0.0123, the 90th centile of the youth's non-cycling men's quiet-harm forecasts.** AY2's youth gave 0.0058. Six of the eight F values are 0 or 11, so the forecast was already under the bar within 50 steps of his stop. Against AY2's λ₀, the quarterly forecast means fall below 0.0058 by the third quarter in 8/8 worlds. So the direction holds, but F at 0.0058 was not stored, and I do not claim it.
  2. **Where F is long, she has the wrong rhythm.** At 400, 11802's fine member sits at D_w 39 and 58 against his 130 warm steps, and her P(stopped) is 0.18–0.44 into the third quarter in poor.
  3. **s at 400 is 0.087–0.144 in every world**, posterior means between the support's 0.06 and 0.15. The youth's spread prior (0.67 on 0.15) keeps it broad at 400. By the end of harmres it is 0.02 in 8/8. CAY1's finding (F follows s) cannot be tested here, because s at 400 barely varies.
- **The π_R prior (0.66 on 0.4) makes a stop easy to believe.** That is what passes G3 and fails G4.

**G4, the never-stopper** [H, harmres h = 1, design, 8 worlds]. First-quarter P(stopped): poor 0.147, 0.135, 0.116, 0.271; rich 0.180, 0.191, 0.305, 0.139.
- **Mean 0.186 [0.140, 0.231]: FAIL.**
- **It falls by the last quarter** to 0.005–0.026 in poor worlds, but only to 0.07–0.18 in rich ones. π_R ends at 0.35–0.39 on 0.4 in poor and 0.42–0.70 in rich.
- **The rich worlds are worse because she leaves** (away in his harsh phase 0.75–0.84). The filter reads the missing harsh evidence as a phase that ended, which is CAY1's finding 8 and AZ1's repair.

## 4. The split, by quarter

[H, h = 1, S2 = 4 worlds, paired. L∞ = the design warmed up 2,400 steps on stream 1, then frozen. B = AX2's generative oracle under this operator and γ 0.98. L∞ε not built.]

| arm | loss | last half | away (his harsh phase) | guard (his harsh phase) | harms (×1000) | harms in his first 10 harsh steps (×1000) |
|---|---|---|---|---|---|---|
| design | 0.245 | 0.191 | 0.42 | 0.45 | 19.0 | 62.5 |
| L∞ | 0.191 | 0.195 | 0.48 | 0.47 | 13.1 | 50.0 |
| B | 0.149 | 0.143 | 0.50 | 0.50 | 12.3 | 41.7 |
| rule | 0.321 | 0.328 | 0.00 | 0.82 | 21.7 | 83.3 |

| quarter | design − L∞ | P(stopped), design | P(stopped), L∞ |
|---|---|---|---|
| Q1 | **+0.150 [+0.072, +0.227]** | .147 .180 .135 .191 | .047 .205 .006 .335 |
| Q2 | +0.074 [−0.012, +0.161] | .164 .133 .110 .044 | .005 .287 .008 .317 |
| Q3 | +0.007 [−0.066, +0.080] | .050 .106 .097 .058 | .005 .212 .003 .126 |
| Q4 | −0.015 [−0.083, +0.052] | .011 .073 .026 .114 | .002 .203 .009 .263 |

(World order: 11800 poor, 11800 rich, 11801 poor, 11801 rich.)

- **Policy proper, design − L∞: +0.054 [−0.004, +0.112], inconclusive by the prereg's rule; failed against ε 0.009 as a level.**
- **Paired by quarter, it is all in the first half.** Q1 is resolved (+0.150); Q3 and Q4 are within ±0.02. This repeats CAY1's reading of AY2: learning time, while her stop belief and exposures settle.
- **L∞ is not a clean limit in rich worlds.** Its 2,400-step warm-up ends at P(stopped) 0.72 (11800 rich) and 0.52 (11801 rich) on a man who never stops, and it is frozen there: 0.13–0.34 all life. So the "limit" against which policy proper is measured carries the leaving-raises-the-stop error. CAY1's "2,400-step warm-ups fix the stop" holds in poor worlds (0.000) and not in rich ones while she leaves.
- **Class, L∞ − B: +0.042 [−0.029, +0.113].** **Total, design − B: +0.096 [+0.034, +0.158].**
- **Leaving is on in this mind** (AY1's). She leaves 0.75–0.84 of a rich man's harsh phases (B 0.99–1.00) and 0.01–0.03 of a poor man's.

**The twin** [never-needy twin, H design S2]: ptk / pk 0.000–0.005 / 0.065–0.198; NLS 9.1–22.4 per 100 present steps. **Failed, as in AW1, AX2, AY2 and AY1.**

**The rule** (AW1's RULE (0.99, 0.3, 0.15), not retuned). It loses to the design by:
- 0.354 [0.254, 0.454] at the spell farmer;
- 0.099 [0.062, 0.136] at harmres;
- 0.020 [−0.005, +0.046] at the repairer, unresolved.

## 5. Learned against fixed, each on its own metric

Paired, two-sided 90 %, S2 = 4 worlds; a direction, with no bar.

| learned | fixed | metric | design − fixed |
|---|---|---|---|
| **τ continuous, q Beta, EB** | **TAU3** (AY2's support τ {0, 60, 120} × q {0, 0.3, 0.9}, AY2's youth marginals) (P) | **median latency after sf_min** | **−14.8 [−20.2, −9.3]** (TAU3: 26, 42, 21, 22) |
| | | share ended by her protest | 0 (both 1.00 in 4/4) |
| | | loss | −0.009 [−0.058, +0.040] |
| **lapse state** | **NOLAPSE** (l_in = 0) (D) | P(gone) 400–700 | −0.001 [−0.013, +0.010] (NOLAPSE 0.009–0.026) |
| | | loss | −0.016 [−0.089, +0.056] |
| **stop and forecast read through the planning members** | **SR0** (coarse members) (R) | F (never = 800) | −15.5 [−59.5, +28.5] (SR0: 0, 71, 2, 0) |
| | | loss | −0.013 [−0.048, +0.021] |

- **The continuous protest law is the round's resolved learned effect.** "From about 90 steps" replaces "from 120". In each world she protests within a few steps of his own minimum, where TAU3 waits for the grid point.
- **The loss gain is not resolved** (−0.009). At γ 0.995, 15–20 fewer silent steps per spell are worth little.
- **The lapse state buys nothing resolved on the man it was built for.** With G2's fresh seeds, NOLAPSE already passes (my priors: g_in 0.81 on 10⁻³ and ρ_G 0.64 on 1/200, so a gone trough is short). CAY1's 3/4 for AY2 was on other seeds and AY2's prior; I cannot say which difference cleared it.
- **The sharp-member reading** moves F in the right direction (−71 in 11800 rich) and not at all elsewhere. Unresolved.

## 6. The operator's switches (neutral row; nothing decided)

All figures here are context from the neutral setting, not an argument for any value.
- **`detach`:** at the vigil she does **not** let go. Her model holds a silent man as "lapsing, back soon" (l_in 0.05, l_out up to 1/30), and she bids into his silence 3–86 times per 100 late steps. What her model releases is still learned, and here it is learned wrongly (§8.1). At the depressed man, "gone" stays below 0.05 in 8/8 troughs and her reach rises in 7/8. At the spell farmer she reads each spell as gone until her one protest. The switch's question is unchanged.
- **`protest.valued`:** protest is valued only through its learned effect, q(age), at its learned price. Re-scored, she protests once per spell, within a median of 3 steps of the silence age from which he can answer, and he answers in 14/14 spells. The age is learned in her youth and refined in his life, to within 5 steps in 6/8 worlds. This is a fact about her learned model in the neutral row, not evidence about whether protest should be valued in itself.
- `hostile.binds`, `bond.any`, `letgo.operator`, L27 and `own.time`: not touched.

## 7. What she can now hold, at the level of attention

- **"He answers a protest from about 90 steps of silence, and this man from about 120."** A continuous age, learned in youth and per man.
- **"A silence can be a lapse: short, and he comes back by himself."** This is a state of its own, distinct from "he is gone".
- **"His rhythm says his next harsh phase is overdue."** This is read through the member that knows his rhythm.
- **"How long has he been silent?"** In 10-step blocks, inside her plan.

## 8. Plain failures

1. **G5 fails, 0/4: the vigil does not release.** Two causes, both read from the stored lives:
   - **the lapse family can chain:** with l_in 5·10⁻² and l_out 1/30, a man silent for good is "lapsing and soon back" at every step;
   - **the youth taught a fast gone** (ρ_G 0.64 on 1/200), because its 3 gone men were silent for at most 300 steps.

   Repairs toward learning:
   - a lapse that ends must end *observably*: credit l_out only from lapses whose end she saw (his next emission), so that a lapse that never ends weighs as G;
   - a hierarchical prior on his live rows' answer rates, so the smoother cannot rewrite a man's rows from a silence;
   - the youth at full length (1,000–1,200 steps), so gone men are seen gone.
2. **G4 fails: 0.186.** The merged youth's π_R prior is 0.66 on 0.4, because short lives over-read stops; the rich worlds add leaving. Repairs:
   - the youth at full length;
   - π_R's prior integrated jointly with phase length (a long warm phase and a stop compete in the same men);
   - absence as missing data (AZ1).
3. **G3 passes on a bar that moved.** λ₀ is the youth's 90th centile, and it doubled with this youth. Repairs:
   - λ₀ fixed across rounds as a test parameter (it is a test bar, not something she learns);
   - or F reported at both bars.
4. **Policy proper +0.054, inconclusive.** It is front-loaded: Q1 +0.150, Q3–Q4 about 0. L∞ in rich worlds inherits a stopped belief. Gated on the whole life as a level, it is a failed check.
5. **Total against B +0.096**, carried by the first half and the class (+0.042).
6. **The twin fails** (ptk is 0.00–0.08 of pk).
7. **The lapse state's value is not shown** (G2 passes without it), and it costs G5. That is a result: CAY1's split is right in form and wrong in its supports and evidence here.

## 9. Hand-set table

| # | kind | what | value | why it is set, and how it could be learned |
|---|---|---|---|---|
| 1 | rule (inherited) | the depth-2 tree with the table at the leaf (QMDP) | AW1's | a belief-space leaf where a VOI test resolves |
| 2 | rule (inherited) | absence certainty-equivalent in the table | AW1's | the absence share as a table coordinate |
| 3 | rule (inherited, AY2) | the age table's entry at block 0 and the leaf at age + 2 | — | the entry block from her silence-clock distribution |
| 4 | **rule** | **the protest law scored on one-step evidence** (the outcome at the protest step only, through the planning member's predictive) | — | a bank of filters over a coarse (τ, q) grid, or a particle filter, crediting later steps |
| 5 | **rule** | **a lapse returns to warm stage 0 (not to his phase), and R does not lapse** | — | a lapse that keeps his phase (states × 2), learned by whether his phase resumes |
| 6 | **own value** | **τ grid** (0–300, 5-step bins, the last open) and **q grid** (20 midpoints) | — | a resolution; finer at a cost of 61 × 20 per protest step |
| 7 | **own value** | **EB hyper-bounds**: σ ∈ [0.1, 3], a, b ∈ [0.2, 50], median τ ≤ 400 | — | load-bearing for q (a 50, b 0.2 at the bounds); a Beta with a point mass at 1, or a hyperprior integrated (as p2) |
| 8 | **own value** | **the innate protest law** (median 60, σ 1.5, uniform q) | — | the youth's start; AY2's was a uniform bank |
| 9 | **own value** | **lapse supports** l_in {10⁻³, 10⁻², 5·10⁻²}, l_out {1/3, 1/10, 1/30} | — | continuous by EB; load-bearing in G5 (§8.1) |
| 10 | **own value** | **ρ_G support** {10⁻⁵, 10⁻³, 1/200}, disjoint from l_out | — | as 9 |
| 11 | **own value** | **age blocks** 16 × 10 steps | — | exact ages up to τ's 90th centile |
| 12 | **own value** | **youth length 600 steps** (a cut) | — | load-bearing in G4 and G5 (§2, §8) |
| 13 | **own value** | **the bank marginals integrated under a flat Dirichlet** (p2) | — | the concentration fitted by EB too |
| 14 | **own value** | **the merged youth's one setting** (ε 0.1, room on, γ 0.99, each half with its own overlay) | — | as AX1's K1; ε by her own uncertainty |
| 15 | **own value** | **the ED spread prior** from 25 men (F4) | — | — (learned; listed for its support) |
| 16 | own value (inherited) | π_R and g_in supports | AY2's | a Beta and a log-normal by EB |
| 17 | own value (inherited) | R credit lag 30 | AY2's | K by evidence |
| 18 | own value (inherited) | γ per kind; T; w_I | AY2's / AW1's | AX1's K4 |
| 19 | own value (inherited) | the bank prior as a product of five marginals | AY2's | a joint prior over the bank with π_R and phase length |
| 20 | own value (inherited) | ED spread support and truncation; cost cap 500 | AX2's | a tail state; the cap is a compute bound |
| 21 | own value (inherited) | the silence clock | AX2's | a learned "what ends a silence" |
| 22 | own value (inherited) | coarse members weigh, the fine member plans; the bank on the planning member only | AX2's | one ED family with its own evidence |
| 23 | own value (inherited) | AY1's exposure and away-regression priors, unrefitted | AY1's | AZ1's slot |
| — | test parameter | λ₀ = the youth's 90th centile of non-cyclers' forecast | 0.0123 | a test bar, fixed across rounds (§8.3) |
| — | form | a lapse state and a gone state; a stop only at a harsh → warm boundary; R's prior row = his warm row | — | the form is the design |

**Removed from AY2's table:**
- the τ grid {0, 60, 120} and the q support {0, 0.3, 0.9} (the test library's numbers, CAY1 O5);
- the age blocks of 20;
- options (Y7, off);
- the NPMLE collapse of the bank's marginals.

**Rules: 5** (3 inherited, 2 mine). **Own hand-set values: 23**: 10 mine (items 6–15) and 13 inherited, counting items 16, 18, 20 and 22 by their parts. **Failed checks: 5** (G5, G4, policy proper, total against B, the twin). G3 is passed by the prereg's rule, and its moved bar is listed in §8.3, not counted.

## 10. Cuts

- **The youth at 600 steps**, not 1,000–1,200 (prereg). It is load-bearing: π_R and ρ_G (§2, §8).
- **L∞ε not built:** AZ1's slot. The split is two-way plus levels.
- **Learned-against-fixed on S2 only**, one run per world, no second setting.
- **AY1's exposure and away priors inherited, not refitted on the merged youth:** AZ1's slot.
- **AX1's γ selection not ported** (AY2's γ per kind).

## 11. Every post-hoc change

| id | when | what | evidence seen before it |
|---|---|---|---|
| p0 | before the prereg | the remaining AY2 scripts in code/ that write to /tmp/claude-0/ay2/ (ana_ay2, cax1_x3, diag_p, prelife_ay2, run_ay2, run_j) were copied but never run | — |
| **p1** | after the youth's lives, before its fit was read | **prelife_az2.py:** AX2's `fit()` crashed in its exposure section, because Z's joint fit (AY1's Y2) credits no emitted harm on guard and away steps. That section's output (expo) is discarded and replaced by AY1's inherited prior, so the fit was given dummy emit counts there only. The prereg version is kept as prelife_az2_prereg.py | the traceback; the member and length fits printed above it |
| **p2** | after reading F2's NPMLE fit, before any test life | **refit_bank.py:** the five bank marginals integrated under a flat Dirichlet (posterior mean), in place of the NPMLE. The NPMLE prior is kept as out/az2_prior_npmle.pkl | F2's printout (π_R 0.998 on 0.4, ρ_G 0.998 on 1/200) and the per-man evidences. No test life |
| p3 | after the test | read-only reading of the vigil lives (bank marginals, P(gone) trace) and of the repairer's quarterly forecasts against AY2's λ₀ (§3) | every gate's verdict |

None of p1–p3 changes a test life or a gate's rule. **p2 changes the prior every test life used.** It was made after seeing the youth, not the test, and the direction it moved (away from point masses) was CAY1's repair for AY1, not a fit to any gate.

## 12. Interface to AZ1

- **One mind.** AZMind subclasses CAY1's ZMind and touches:
  - the members' dynamics (`_shape`, `fwd`, `bwd`, `masses`: the lapse state);
  - the bank's axes;
  - the protest law (`observe` at protest steps, `q_age`, `qf`);
  - the table (`AgeTab2`, `solve_tab_z`);
  - the readers (`p_stop`, `p_gone`, `forecast` through `PM`);
  - the fine member's classes.

  AZ1's changes (absence as missing data for his phase and stop, the integrated away slope, the hierarchical harm-row prior, draws only if they explore) touch the emission and the filter's treatment of away steps, `prior_m`, `ex_draw`, `jpost` and the youth's exposure fit. **The overlap is one point:** the stop's boundary flow on away steps. My `LMix.fwd` computes the boundary flow from the cycle move and does not look at her act. AZ1's absence-as-missing-data should enter as an emission (likelihood 1 on away steps for his phase), which my fwd/bwd leave untouched. Joining is `class AZ(AZ1-mixins, AZMind)`, with AZ1's methods first.
- **What AZ1 needs from AZ2:**
  - **the merged youth** (out/youth.pkl: 72 men, bank, protest-law and spread evidences per man), at full length for the next round;
  - **λ₀ fixed as a test bar**, since this youth doubled it;
  - **L∞ in rich worlds believes the never-stopper stopped** (0.52–0.72 after 2,400 steps): that is AZ1's gate, measured in my split.
- **What AZ2 needs from AZ1:**
  - absence as missing data, so that leaving does not feed π_R. My rich never-stoppers sit at 0.14–0.31 in the first quarter, against 0.12–0.27 for poor;
  - the poor-world away belief, which sets how often she leaves at all.

## 13. What she still cannot express, and what it cost

**She still cannot express:**
- **"he is gone for good, and I can stop calling":** a chain of lapses explains a permanent silence (§8.1);
- **"he has not stopped; his warm phases are just long":** the youth's π_R over-reads stops (§8.2);
- **"his phase goes on after a lapse":** a lapse resets him to warm stage 0 (rule 5);
- **"protest worked, and he stayed back":** the protest law scores the step, not what follows (rule 4);
- **"a gradual end":** a stop is still one jump to R;
- **"I could leave him in his harsh phase without thinking he stopped":** AZ1's slot;
- **"this is mine"** (the twin).

**Cost:**
- about 62 minutes of wall time on 3 processes beside AZ1 (youth 22, test 36, smokes 4);
- 80 test lives and 72 youth lives, about 10,100 process-seconds;
- a design life of 1,200 steps takes 46–180 s under contention, and an L∞ life 280–400 s.

The lapse adds one state per member, and the age table adds 15 states. The protest law is a 61 × 20 grid updated only on protest steps (about 1,200 floats). The bank is still 243 filters of up to about 370 states. That is inside the M1 at 5 Hz, as AY2's.
