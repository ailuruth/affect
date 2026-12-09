# AY1. Leaving learned as a belief, on the joined mind: an away-only relief regression, exposure and his harm rate fitted jointly, Thompson draws at each believed harsh onset through adulthood, and three warm-up streams per oracle

Designer AY1, round AY (a line; parents AX1 and AX2, joined by CAX1's X4; it follows CAX1's slot AY1 and the brief's AY1 row).

**Binding:**
- round AY's 00-brief.md and everything it calls binding: round AX's brief, AX1-leaving-learned.md, AX2-endings-in-his-world.md, critic-CAX1.md, sections 4/5 of Reports 70–72 and the summary at the top of report.md;
- brief.md Principles 3 and 6;
- the learning-not-hand-coding rule, with its hand-set table (§9);
- the attention-level richness bar;
- the hour of runs, under the cut to the minimum of 2026-12-03.

**Figures tagged [ay1]** come from numpy/scipy scripts in /tmp/claude-0/ay1/. CAX1's ax2c/ folder was copied as is, byte for byte, into ay1/code/; CAX1 had hash-checked it against AX1's and AX2's originals. Only paths were re-pointed (copies_orig.sha256, copies_repointed.sha256): library.py 03a23c1c…, aw1_world.py fd8ab698…, av1_world.py 084471a8…, ax1_mind.py 9ad21806…, AX2's mind as CAX1 copied it. Nothing is edited in place. The new mind is a subclass.
- **ay1_world.py:** seeds only. There is no world code.
- **code/ay1_mind.py:** the mind (AYMind, JMember, the away regression).
- **code/ay1_sim.py:** AX2's `life()` with AYMind in it.
- **prelife_ay1.py:** the youth and every fit. **run_test.py** runs the test and **ana.py** gives every verdict.
- **Post-hoc:** run_extra.py, run_rest.py and merge.py (§11).
- **Logs:** log_*.txt. **Outputs:** out/prelife.pkl, code/ay1_prior.pkl and out/test*.pkl.

**Hashes, each made before the results it guards:**
- **The world**, at 05:06:58Z (world.sha256): ay1_world.py b72baf27…, aw1_world fd8ab698…, library 03a23c1c…, av1_world 084471a8….
- **Prereg part 1** 546291ea…, with ay1_mind d85e1043…, ay1_sim 58efeba3… and prelife_ay1 5c7ab6de…, at 05:10:07Z (prereg1.sha256), before the first youth life.
- **Prereg part 2** (the test, written while the youth ran and before its fit was read), with run_test and ana, at 05:14:04Z. A job-order fix was made at 05:16:59Z, before any test life (prereg2b.sha256: part 2 bd99253f…, run_test 84313d28…, ana ef24f3be…).
- **The fitted prior** ay1_prior.pkl 18f54c1c…, at 05:33:08Z (prior_fit.sha256), before any test life.
- **Every later change** is in posthoc.sha256 and §11.

**Seeds (fresh from 11400):**
- youth men 11400–11447 (48);
- **test worlds 11450–11453, poor and rich (8)**, harmres h 1 for G1–G4, and W4 = 11450–11451 for G5 (h 0), the oracles and two learned-against-fixed arms;
- dev 11490–11491 (smokes only);
- oracle warm-ups on the test man's streams 1, 2 and 3.

I wrote no world code, so the figures test wiring and incentives, not people. Nothing was downloaded and no real data was used. Runs took about 58 minutes of wall clock (05:06–06:04Z) on 3 processes (4–6 for 12 minutes), sharing the four cores with AY2's 3 processes for almost all of it. See §13.

---

## 0. Result first

**The idea.** CAX1 located why she never leaves. She plans on means. Her away prior (about 0.55–0.58) sits above her guard belief (about 0.43), so leaving is never tested. And Ah, the covariate meant to tell her which world she is in, is unidentified in her body. This design changes **what she learns about leaving and how she comes to learn it**, on the joined mind, and nothing else:
1. **Y1, an own-world signal she can learn.** Her own-world relief is regressed on **away steps only**, where her need moves by d₁ − d₀ = leak·(1 − d₀) − A·d₀ exactly, with no relief term to misfit. It has an EB prior from her youth. Two away steps fix it. The posterior is the away prior's covariate (her youth's evidence chose it over no covariate) and the planner's relief.
2. **Y2, his harm rate fitted jointly with her exposures.** Guard and away steps no longer feed his counts through an imputation under her own belief. Her exposure posterior integrates his harm rate, which is learned from her unguarded steps, so guarding cannot confirm itself.
3. **Y3, exploration where it informs.** At each believed harsh onset she draws both exposures from her posterior and plans on the draws until the next believed onset, in youth and in adulthood. The draw's spread is her posterior's, so the exploring fades as she comes to know.
4. **The oracles** (LI without exploration, LE with it, LX given true exposures, B), with three warm-up streams each.

**Headline [ay1]** (8 fresh worlds, harmres h 1 unless said; 90 % paired t).

| question | answer |
|---|---|
| is her own-world relief learned? | **yes**: in the youth, 19 men took ≥ 2 clean away steps, and corr(A_w, A) is 1.00. In test life she learns it in every world (11–889 away steps) |
| is the away prior world-dependent? | **yes**: the covariate model beats no covariate by 2.61 nats (BIC penalty 1.61). Prior mean poor 0.47, rich 0.11 (true 0.55, 0.10), corr 0.41 over all 48 men. But the slope sits at the grid's edge, and the prior is close to a step at A_w ≈ 0.0025 (§2) |
| G1 rich away_H within 0.2 of B | **on the boundary**: design 0.795, B 0.995. Mean −0.2000 (336/420 exactly); ≤ 0.2 holds in exact arithmetic, and the float script prints FAIL (§3) |
| G2 poor away_H ≤ B + 0.05 | **PASS**: +0.022 [+0.013, +0.031]. She leaves 0.06 of the first quarter's harsh phases, then never again |
| G3 design − DEX ≤ ε 0.009 | **inconclusive**: −0.044 [−0.099, +0.012]. The design is *better* than DEX in 7/8 worlds, unresolved |
| G4 guard bias | **PASS**: +0.003 [−0.029, +0.036] (AX1 +0.087) |
| G4 away bias | **inconclusive**: +0.194 [+0.008, +0.379]. Rich −0.051 [−0.123, +0.021]; **poor +0.438 [+0.286, +0.589]**: she believes leaving a poor man is worse than it is |
| G5 guarding a harmless man (W4), within 0.1 of B | **PASS**: design 0.23, B 0.37 (−0.13). AX1: 0.85 against 0.25 |
| the split (W4, 3 streams) | policy proper D − E[LE] +0.013 [−0.015, +0.041] (inconclusive). **Unlearned exposure E[LE] − E[LX] +0.005 [−0.008, +0.017]** (her limit knows what LEX knows). **Class proper E[LX] − B +0.077 [+0.059, +0.094]** |
| exploration at the limit (W4, 3 streams) | **E[LI] − E[LE] −0.001 [−0.041, +0.039]: a tie.** Every rich warm-up left, with draws or without (6/6 each). Without draws, poor warm-ups also left 0.19–0.24 of his harsh phases (with draws 0.00–0.08) |
| what makes her leave | **the covariate**: without it (ALT, the no-covariate model) she leaves the two rich men 0.05 and 0.21 of their harsh phases, and one poor man 0.19. Without the draws (TS0), she still leaves rich worlds (0.75) and leaves poor ones a little more (0.09) |
| against the tuned rule | −0.137 [−0.188, −0.086] |

**What this means.**
- **Leaving is now learned as a belief, and it is learned by leaving cheaply.** In every test world she steps away within her first 5–35 steps with him, because the population's prior puts a man she has not yet left at about 0.14. Within 2–15 away steps she knows her own world's relief exactly. The covariate then sends her away prior to 0.02–0.06 in rich worlds and to 0.97–0.98 in poor ones.
- **In rich worlds she leaves 0.67–0.88 of his harsh phases**, rising by quarter (0.77 → 0.86). **In poor worlds she stops after the first quarter.** That is B's pattern, at 0.80 of B's rate.
- **The guard confound is gone, for a reason I did not expect.** Her guard belief is right (bias +0.003), and a harmless man is guarded less than B guards him. In adult life the joint fit and AX1's imputation tie (JF0, §5). What fixed it is the youth: pooling 48 men's joint likelihoods put the guard prior at 0.289 against a true 0.295, where AX1's 0.30 came with a bias that grew in life.
- **What remains is the class (+0.077), not the belief (+0.005).** Her limit knows the exposures as well as LEX does. The gap to B is knowing when he turns and when his answer is pending (CAW1's and CAX1's ≈ 0.04, larger here on 4 worlds of the joined mind).
- **The belief that is still wrong is the poor one, and in the safe direction:** 0.97 where the truth is 0.35–0.64. A prior almost a step, with strength ~100, outweighs what she never goes back to test. It costs nothing on these worlds (B does not leave them either). It would cost in a poor world where leaving is still the better of two bad acts (11450 poor has e_away 0.35 against e_g 0.30).

---

## 1. What changed, exactly

The mind is `ay1_mind.AYMind`, a subclass of AX2's `XMind`. It carries CAX1's join (Y0) and three changes (Y1–Y3). Nothing of AX1's, AX2's or AW1's is edited.

**Y0, the join (CAX1's X4, unchanged in substance).**
- AX1's logistic absence covariate enters her emissions through one override, `emis_base`, so it reaches her filter, her plan and AX2's bank alike. It is learned online (`absence_learn`) from AX1's EB prior.
- One softmax, one operator, one bond intake, one model of him (AX2's members, bank and explicit durations), one harm forecaster.
- γ is AW1's 0.99 for every arm and oracle. AX1's in-model γ choice is not ported: it was a direction, not an identification, and it needs AX1's table internals (as in CAX1's J).

**Y1, an own-world signal she can learn: the away-only relief regression.**
- On an away step her need moves with no relief and no warmth: d₁ − d₀ = leak·(1 − d₀) − A·d₀ exactly (AV1's body; the reveal credit is the only other term).
- So on every away step with no reveal credit and an unclipped need she adds x = (1 − d₀, −d₀), y = d₁ − d₀ to a Gaussian regression over (leak_a, A_w), with noise sd σ_n = 10⁻⁵ (the resolution of her need reading).
- Its prior N(μ, diag v) is **fitted by EB on the youth** (F1: the evidence of each man's away steps, leak and A_w integrated). In the youth it starts innate, N((0.01, 0.003), diag(0.01², 0.01²)).
- Its posterior mean A_w **replaces the body's Ah everywhere it is read**: in the planner's need dynamics (relief A_w away, ¼ A_w present) and, if the youth's evidence chooses it, as the away prior's covariate. The body's own Ah, which CAX1 showed is unidentified, is no longer read.
- Why it is learnable: the body's regression mixes away steps with present steps, where the relief term is misspecified (severity, gate, ledger). Away steps are clean, so two of them at different needs fix A_w.

**Y2, exposure and his harm rate fitted jointly (the guard confound).**
- AU1's E1 credited a guard or away step's unlanded harm into his quiet-row counts at an imputed rate eh·(1 − e)/(1 − ew − eh·e), using her *believed* exposure e. Guarding then confirms whatever she believes about guarding (CAX1 O4).
- Now guard and away steps credit **nothing** to his counts. His harm rate per row is learned only from her present, unguarded steps. Each guard or away step, smoothed, adds to tallies per row k: N_k += q_k and L_k += q_k·[harm landed], where q_k is the smoothed responsibility of row k. Lag-context guard steps are skipped (they carry the late-answer law).
- The exposure's posterior is computed on a 100-point grid, with his harm rate integrated out:

  p(e | data) ∝ Σⱼ wⱼ·Beta(e; m·κⱼ, (1 − m)·κⱼ) · Σᵢ πᵢ ∏ₖ E_{eh ∼ Beta(row k of member i)} [(eh·e)^{L_ik} (1 − eh·e)^{N_ik − L_ik}]

  Here πᵢ are her member weights, eh is integrated by 16 Beta quantiles, and the KGRID strength hyperposterior wⱼ comes from the youth. m is a constant for guard; for away it is σ(c₀ + c₁·A_w) or σ(c₀), as the youth's evidence chooses (F4).
- She plans and filters on the posterior mean; her draws (Y3) come from the whole grid posterior.

**Y3, exploration aimed where it informs: Thompson draws at each believed harsh onset, through adulthood.**
- Every 5 steps she reads P(harsh). When it crosses 0.5 upward (a believed onset), she draws guard and away exposure from Y2's posterior, re-solves her table on the draws and keeps them until her next believed onset. That is one draw per believed cycle.
- The draw's spread is her posterior's, so exploration **scales with the uncertainty of her away belief and fades as she comes to know**. No bonus enters the objective, no rate is set, and nothing switches it off with age.
- Draws are taken in the youth and in adult life. Frozen minds (L∞, L∞ε, LEX) and DEX plan on means or on the truth.
- A man she never believes harsh is never explored; she plans on means with him.

**The oracles, as the brief asks (three warm-up streams each).**
- **LI_k**: the design's mind warmed up on the test man's stream k with draws **off**, then frozen. This is L∞ without exploration.
- **LE_k**: the same warm-up with the design's own draws **on**, then frozen. This is L∞ε, and also her own mind's limit, since exploring is now part of her mind.
- **LX_k**: LE_k's warmed mind given the true exposures (LEX).
- **B**: AX2's OracleBX (his true phase and lag queue), at γ 0.99.
- The split: policy proper D − E[LE] (and D − E[LI]); exploration E[LI] − E[LE]; unlearned exposure E[LE] − E[LX]; class proper E[LX] − B.

---

## 2. The youth, and what it taught her [ay1]

48 men, 1,200 steps each, on the joined mind with the design's own learning (log_prelife.txt). 1,367 s of wall on 3 processes, about 85 s per life under AY2's contention (4,090 process-s).

| quantity | AY1 youth (joined mind, onset draws) | AX1 youth (AW1's mind, nightly draws) |
|---|---|---|
| kinds | none 27, course 13, spell 6, stop 2; 15 cyclers (10 poor) | 48, 30 with a harsh phase |
| away share of acts | 0.021 | 0.037 |
| away in his harsh phase | 0.078; 5/15 men left > 5 % of it | 0.064; 12/30 |
| draws per life | 1.85 (poor 2.6, rich 1.1); 17 men drew | nightly |
| men whose relief was learned (≥ 2 clean away steps) | **19 (9 poor, 10 rich); corr(A_w, A) 1.00** | Ah not learned (CAX1) |
| F1, the away-regression EB prior | μ (leak, A_w) = (0.0105, 0.00279), sd (0.0025, 0.0025) | — |
| men with away evidence (tallies) | 25 (12 poor, 13 rich); harm landed for 4 | 10 (9 poor, 1 rich) |
| F3 guard prior | **0.289 against a true 0.295**; strength hyperposterior mean 83 | 0.30 against 0.29, bias +0.09 in life |
| F4 away, no covariate (N) | mean 0.525, strength 2 (grid bottom); logML −97.99 | — |
| F4 away, covariate (C) | c₁ on standardised A_w **−4.0 (grid edge)**, strength 93 (mean 102); logML −95.39; poor 0.468, rich 0.105 (true 0.549, 0.100); corr 0.41 | corr 0.06, strength 200 |
| chosen | **C** (Δ 2.61 > BIC 1.61) | — |
| end-of-youth beliefs, poor (g, a) | 0.485, 0.625 (true 0.298, 0.549) | 0.436, 0.619 |
| end-of-youth beliefs, rich (g, a) | 0.491, 0.617 (true 0.292, 0.100) | 0.445, 0.610 |

**What the youth shows.**
- **One youth cannot learn her guard exposure, and that is now honest.** Behind a guard only the product eh·e is seen, so her posterior stays wide (sd 0.15) at the innate 0.5. The population can learn it: 48 men's joint likelihoods, pooled by type-II ML, put the mean within 0.006 of the truth.
- **Her relief out there is learned by any leaving, not only by leaving a harsh man.** 19 men learned A_w exactly, many from only a few away steps (n 2–8 in 9 of them). One away step does not identify it (leak and A_w trade off): in 11402, 11407 and 11447, n = 1 left A_w at 0.0023–0.0037, where the truth was 0.0002–0.0068.
- **The away likelihood is thin but now balanced.** 13 rich men contributed (AX1: 1), mostly as "no harm landed while I was away". Harm landed for only 4 men.
- **The fitted covariate prior is close to a step**: m = σ(5.50 − 2,619·A_w). That gives 0.99 at A_w 0, 0.95 at 0.001, **0.14 at the EB mean 0.0028**, 0.09 at 0.003 and 0.001 at 0.005. The slope is at the edge of the grid. A man she has not yet left is believed at 0.14 with strength ~100. That is why every adult tries leaving early (§3).
- **Individual youths did not move their own away belief** (0.62 at the end, as innate). The world dependence lives in the population prior, as the brief asked.

---

## 3. The gates [ay1]

| gate | margin | result | verdict |
|---|---|---|---|
| G1 rich away_H − B | \|mean\| ≤ 0.2 | design 0.85, 0.67, 0.88, 0.78 against B 0.99, 1.00, 1.00, 0.99: **−0.2000 [−0.313, −0.087]** | **boundary**: 336/420 = 0.8 exactly, so ≤ 0.2 holds in exact arithmetic; ana.py's float prints FAIL (§11 p4) |
| G2 poor away_H − B | mean ≤ 0.05 | 0.03, 0.02, 0.03, 0.01 against 0.00: +0.022 [+0.013, +0.031] | **PASS** |
| G3 loss design − DEX | upper ≤ 0.009 | −0.044 [−0.099, +0.012]; poor −0.055, rich −0.032 | **inconclusive** |
| G4 guard bias | CI inside ±0.05 | +0.003 [−0.029, +0.036] | **PASS** |
| G4 away bias | CI inside ±0.05 | +0.194 [+0.008, +0.379]; poor +0.438, rich −0.051 | **inconclusive** (poor alone wholly outside) |
| G5 h 0 guard_H − B (W4) | mean ≤ 0.1 | design 0.13, 0.16, 0.50, 0.14 against B 0.40, 0.35, 0.38, 0.33: −0.134 [−0.335, +0.067] | **PASS** |

**How she comes to leave (per world, design).**
- **Poor worlds.** By her first draw (t 5–20) a few away steps had already fixed A_w (0.0003–0.0008, true 0.0003–0.0008), so the prior had flipped to 0.97 and the draws were 0.96–0.98. She leaves 0.04–0.09 of the first quarter's harsh phases and then none (by quarter: 0.064, 0.004, 0, 0).
- **Rich worlds.** A_w 0.0032–0.0097 (exact), prior 0.02–0.06, believed 0.03–0.05 (true 0.02–0.13). Every draw lies below her guard belief, so she leaves 0.77, 0.73, 0.81 and 0.86 of his harsh phases by quarter.
- **Why not B's 0.99?** She plans on her member model, not his true phase. My reading, not traced: she believes his onsets a few steps late and sometimes returns before his phase ends. That is the phase belief, the class of §4. Her draws are not what holds her back: none in a rich world went above 0.11.
- **G3 is the wrong way round.** DEX, with true exposures and no draws, leaves less in rich worlds (0.68) and guards poor worlds less in 11453 (0.51; loss 0.487 against the design's 0.274). The design's only differences from DEX are its beliefs and its onset re-solves. TS0 (no draws, same beliefs) is also worse in poor worlds (§5). **So the onset re-solve, a fresh plan at each believed onset, may be what helps.** I did not test this (§8, item 6).

---

## 4. The split, three streams per oracle [ay1]

W4 (11450–11451, poor and rich). Warm-ups of 600 steps on streams 1–3, then frozen for 1,200 steps.

| arm | world | loss by stream | away_H by stream | warm-up away_H | warm-up belief (g, a) |
|---|---|---|---|---|---|
| LE (her own limit) | 11450 poor | 0.134, 0.203, 0.244 | 0, 0, 0 | 0.08, 0.07, 0.00 | 0.31–0.35, 0.97 |
| LE | 11450 rich | 0.135, 0.167, 0.111 | 0.87, 0.88, 0.92 | 0.78, 0.82, 0.80 | 0.28–0.30, 0.05–0.06 |
| LE | 11451 poor | 0.168, 0.179, 0.220 | 0, 0, 0 | 0.03, 0.01, 0.03 | 0.30–0.32, 0.97–0.98 |
| LE | 11451 rich | 0.193, 0.238, 0.189 | 0.86, 0.58, 0.93 | 0.73, 0.79, 0.68 | 0.29–0.30, 0.02–0.05 |
| LX (LE given truth) | 11450 poor / rich | 0.116, 0.183, 0.253 / 0.128, 0.145, 0.088 | 0 / 0.90, 0.88, 0.97 | | |
| LX | 11451 poor / rich | 0.166, 0.178, 0.239 / 0.172, 0.264, 0.190 | 0 / 0.84, 0.50, 0.90 | | |
| LI (no draws in the warm-up) | 11450 poor / rich | 0.203, 0.224, 0.149 / 0.153, 0.116, 0.143 | 0 / 0.80, 0.95, 0.83 | 0.20, 0.21, 0.19 / 0.59, 0.72, 0.65 | 0.30–0.35, 0.97 / 0.30–0.32, 0.05–0.06 |
| LI | 11451 poor / rich | 0.229, 0.278, 0.179 / 0.189, 0.149, 0.153 | 0 / 0.86, 0.91, 0.92 | 0.24, 0.20, 0.24 / 0.58, 0.82, 0.64 | 0.28–0.30, 0.98 / 0.28–0.30, 0.02–0.05 |

| contrast (loss per step, W4) | all 4 | poor 2 | rich 2 |
|---|---|---|---|
| policy proper, D − E[LE] | +0.013 [−0.015, +0.041] | +0.003 | +0.023 |
| policy proper against the non-exploring limit, D − E[LI] | +0.014 [−0.052, +0.081] | −0.016 | +0.045 |
| **exploration, E[LI] − E[LE]** | **−0.001 [−0.041, +0.039]** | +0.019 | −0.022 |
| **unlearned exposure, E[LE] − E[LX]** | **+0.005 [−0.008, +0.017]** | +0.002 | +0.008 |
| **class proper, E[LX] − B** | **+0.077 [+0.059, +0.094]** | +0.073 | +0.080 |
| total, D − B | +0.094 [+0.047, +0.142] | +0.078 | +0.111 [+0.011, +0.210] |

**Reading it.**
- **Every rich warm-up left, with draws (LE, 0.68–0.82 of his harsh phases) and without (LI, 0.58–0.82)**, and every frozen limit left 0.58–0.95. In AX1, two of eight rich warm-ups left, by chance. **The exploration term is no longer a coin toss between warm-ups: it is ≈ 0 (−0.001)**, because the covariate, not the draws, sends her out. The stream sd of loss within a world is 0.02–0.05, against AX1's ±0.1 between single draws.
- **What the draws do buy is in poor warm-ups:** without them she left 0.19–0.24 of a poor man's harsh phases while learning; with them, 0.00–0.08. The frozen limits tie (+0.019, unresolved), because both stop leaving once they know.
- **E[LE] − E[LX] ≈ 0.** Given the true exposures, her frozen limit gains 0.005. The rich-world exposure belief that cost 0.06 in AX1 and CAX1 is learned.
- **The class proper is +0.077, resolved, on 4 worlds of the joined mind.** That is larger than the ≈ 0.04 replicated in AW1's member class. I did not trace why. AX2's endings model (gone, stop, explicit durations) is a different class from AX1's, and B here is AX2's OracleBX.
- **Policy proper is inconclusive and small** (+0.013). Her live mind is within the warm-ups' spread of her frozen limit.

---

## 5. Learned against fixed (test seeds)

| learned | against | loss (design − fixed) | what moves |
|---|---|---|---|
| Y3 draws at believed onsets | TS0, plans on means (8) | −0.040 [−0.105, +0.025]; poor −0.080 [−0.211, +0.050], rich −0.001 | poor away_H −0.068 [−0.097, −0.040] (TS0 leaves poor men 0.09, mostly in the first quarter, 0.27); biases identical |
| Y2 joint fit | JF0, AX1's imputation (W4) | +0.005 [−0.043, +0.053] | guard bias D +0.030, JF0 +0.016: **a tie in adult life** |
| Y1 as covariate (model C) | ALT, model N (W4) | −0.020 [−0.126, +0.086] | **ALT leaves rich men 0.05 and 0.21 (design 0.85, 0.67) and 11450 poor 0.19 (design 0.03)**; believed away 0.47–0.56 everywhere; rich away_H +0.63 for the design (unresolved on 2) |
| the whole design | AV1's tuned rule (8) | **−0.137 [−0.188, −0.086]** | the rule never leaves |

- **The covariate is what makes leaving right.** Without it, the hierarchical prior is weak (strength 2) and centred at 0.52. She then tries leaving a poor man in his second quarter (0.86) and never learns to leave a rich one.
- **The draws matter little once the covariate is right.** They speed nothing up in rich worlds. In poor worlds they cut the early wrong leaving. Through TS0 they are the "re-solve at onset" confound of §3.
- **The joint fit's work is done in the youth.** JF0 runs on the prior the joint-fit youth produced. In adult life, with the prior right and strength ~83, the self-confirming loop has little room in 1,200 steps. The fair test of Y2 is a youth fitted with imputation, which I did not run (§10).

---

## 6. The switches (neutral row; nothing decided)

The neutral row is AW1's and AX2's throughout:
- ledger on (`hostile.binds` off);
- q gate on (`bond.any` off);
- `letgo.operator` neutral;
- soothing on;
- L27 off;
- `detach` off;
- protest valued only through q_G at its KL price (`protest.valued` off).

Nothing in this file decides `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L27, `protest.valued`, `own.time` or any other switch.
- **Context only, beside `own.time`, from the neutral row:** in this toy she now comes to leave a rich world's harsh phases (0.80; DEX 0.68; B 0.99) and not a poor world's (0.02 after the first quarter). She learns this from a few early steps out of the room, which tell her how her own world treats her. Given true exposures, the same planner leaves the same worlds. Whether time out of the room is hers by right is the operator's question; this says only that the toy can learn when leaving helps.

---

## 7. What is learned, what is fixed

| learned in life (from the prior) | learned once per population (the youth) | fixed |
|---|---|---|
| AX2's and AW1's list (members, bank, explicit durations, body, absence coefficients); **A_w and leak_a from her own away steps; both exposures, jointly with his per-row harm rate; where his harsh onsets are, which sets when she draws** | **the away-regression prior (EB); the guard exposure prior and its strength hyperposterior; the away prior's form (C over N, by evidence), its slope and strength**; AX2's priors and AX1's absence EB (not refitted) | σ_n; the onset reader (P(harsh) 0.5, every 5 steps); one draw per believed cycle; the grids; γ 0.99, T 0.003, w_I 0.03; the youth's innate priors (§9) |

---

## 8. Plain failures

1. **G1 only on its boundary.** She leaves 0.795 of a rich man's harsh phases against B's 0.995: exactly 0.2 short, in exact arithmetic.
2. **The away belief in poor worlds is wrong by +0.44** (0.97 against 0.35–0.64). Counted with G4 away (inconclusive overall, wholly outside in poor).
3. **The away covariate's slope sits at the fit grid's edge** (−4 on standardised A_w). The prior is close to a step, so a single misread away step (n = 1) could set the wrong world. This is the AX1 failure (a fit at its grid's limit) in a new place.
4. **G3 is inconclusive, and the reason is not traced.** The design beats DEX in 7/8 worlds. Its two differences, beliefs and onset re-solves, are confounded.
5. **The class proper is +0.077**, larger than the line's replicated ≈ 0.04, and not traced.
6. **The onset re-solve is untested as a cause.** D − TS0 in poor worlds (−0.080, unresolved) may be the re-solve, not the draw.
7. **Y2 is not separated from the imputation in adult life** (JF0 ties). The youth-level test was not run.
8. **The draws are not shown to buy anything at the limit** (E[LI] − E[LE] −0.001) or in life (D − TS0 −0.040, unresolved). Listed, not counted: the brief set no margin on it.
9. **Standing tests B5, TWIN, ALIVE and CYC were not run** (cut, §10). Counted as one failed check: the twins are a standing test.

**Count: 8 failed checks** (items 1–7 and 9; item 1 is counted though it is a boundary pass, to be conservative).

---

## 9. Hand-set table (the learning rule)

| item | kind | value | could it be learned, and how |
|---|---|---|---|
| QMDP leaf (the table policy as if his state were known) | **rule** (inherited) | — | a belief-space leaf where a value-of-information test resolves |
| absence certainty-equivalent in the plan | **rule** (inherited, AW1) | x is not a table coordinate | absence share as a table coordinate |
| age certainty-equivalent (q_late) and the ED member at its argmax cell | **rules** (2, inherited from AX2; AY2's slot) | — | an age axis; the posterior-predictive hazard |
| lag-context guard steps skipped in the joint tallies | **rule** (mine) | — | tally them against the lag row's harm rate, as the filter already does |
| guard and away steps credit no warm counts either | own (mine) | information discarded | credit the warm/not-warm split, which does not depend on e |
| σ_n, the resolution of her need reading in Y1 | own | 10⁻⁵ | a learned residual variance (normal-inverse-gamma); the data are exact, so any small value gives the same A_w |
| the youth's innate away-regression prior | own (innate) | N((0.01, 0.003), diag(0.01²)) | — (a newborn's prior; EB replaces it for the adult) |
| the youth's innate exposure priors | inherited (AV2) | guard 0.5, away 0.62, uniform strength | — (innate) |
| the onset reader | own | P(harsh) > 0.5, every 5 steps | draw at a change point her own filter scores, or when the posterior's information value crosses its cost |
| one draw per believed cycle, held to the next onset | own | — | redraw when the posterior moves by more than its sd |
| what is drawn | own | both exposures; not A_w, not his law | draw A_w and his harsh law too (a full posterior draw) |
| the joint fit's eh quadrature and member mixing | own (numerics + approximation) | 16 Beta quantiles; members mixed by weight; kap calibration ignored; planner uses e's marginal mean | the full joint (eh, e) posterior per member, planned on directly |
| exposure grid and fit grids | own (fit resolution) | 100 points; c₀ 81, c₁ 41 on ±4 (z); KGRID | **c₁ hit the edge**: widen the grid, or a continuous optimiser |
| model choice C vs N | test rule (listed) | BIC, 0.5 log n | a full marginal over c₁ (Laplace) rather than its maximum |
| the youth's non-exposure priors (members, bank, ED, absence) | own (a cut) | AX2's fitted prior and AX1's absence EB, not refitted | refit on this youth with AX2's pipeline |
| γ, T, w_I | own (not refit) | 0.99, 0.003, 0.03 | evaluated inside her model (AX1's K4, unresolved) |
| warm-up length, streams | own (oracle) | 600 steps, 3 streams | — (an oracle; longer warm-ups for the hour) |
| margins | test | ε 0.009; ±0.05; 0.2; 0.1 | — |
| inherited (AX2, AW1, AV1, line) | inherited | as in AX2 §9 and CAX1's table | as CAX1 |

- **Removed from the parents' tables:**
  - AX1's Ah covariate and its innate precision 200 (CAX1's O8);
  - the nightly Thompson cadence and "youth only";
  - AU1's exposure imputation under believed exposure.
- **Count: rules 5 (4 inherited, 1 mine); own values 10** (8 for her mind: the warm counts discarded, σ_n, the onset reader, the draw cadence, what is drawn, the joint fit's approximations, the youth's non-exposure priors, γ/T/w_I; 1 fit resolution; 1 oracle). The innate priors and the test values are listed, not counted. **Failed checks 8.**

---

## 10. Cuts for the hour

AY2 ran 3 processes beside my 3 on the four cores for the whole hour. Lives took 85–110 s, against about 45 s alone. Cut before the test (prereg part 2), unless marked:

| cut | asked | done | effect |
|---|---|---|---|
| oracle worlds | 8 | **W4** (11450–11451, poor and rich) | split CIs on 4 worlds (2 per group) |
| warm-up length | 2,400 (AX1) | **600** | her limit at 600 steps; the rich warm-ups had already left 0.68–0.82 of his harsh phases |
| JF0, ALT, h 0 | 8 worlds | W4 | G5 and both contrasts on 4 worlds |
| LI streams | 3 × 8 | 3 × W4, after p2, all 12 finished | the exploration contrast on 4 worlds |
| standing tests B5, TWIN, ALIVE, CYC | 4 worlds | **not run**; twin off everywhere | the made thing's own value is not re-read |
| γ selection | AX1's K4 | γ 0.99 | — |
| the youth's refit of AX2's priors | AX2's pipeline | not refitted | the youth's members and bank are the adult's |
| a youth fitted with imputation (the fair test of Y2) | — | not run | Y2's value is unmeasured (§5) |

---

## 11. Post-hoc changes, all listed

| id | when | what | why | effect on results |
|---|---|---|---|---|
| p0 | before any test life (05:16:59Z) | the job order in run_test.py fixed to match the prereg's "if late" line | the prereg named an order the code did not have | none; hashed as prereg2b |
| p1 | **05:47Z, after the G1–G4 arms had been read** | run_extra.py: the pre-registered h 0 (D, B) and JF0 jobs on W4, in one extra process beside the pool | at the pool's pace they would have fallen past the prereg's 06:00 stop | the same job(), arms and seeds; it moved G5 and JF0 inside the hour. The pool's stop was moved from 06:00Z to 06:12Z (about an hour from the first smoke) |
| p2 | 05:56–05:59Z, as the LE/LX streams finished | run_rest.py started (ALT, then the LI streams, rich first; hard stop 06:12Z). The main pool was stopped at 05:59:12Z, when its last LE stream finished; its next job, a re-run of a p1 job, was killed in flight (~40 s lost) | not to run anything twice | the same job(); order changed, nothing else. All of ALT and LI finished by 06:03:41Z |
| p3 | after the runs | merge.py joins the three pickles for ana.py | three output files | none |
| p4 | after the first ana run printed G1 | ana.py: a guard for arms without beliefs (B), and G1's mean printed to 4 places | a crash before the learned-against-fixed block, and to show that G1 is exactly −0.2000 | no number changed. **G1's verdict is read by me as a boundary pass** in exact arithmetic (336/420). The script's float compare prints FAIL. Both are shown, and §8 counts it as failed |

Nothing in the mind, the prior, the setting, the margins, the seeds or the arms changed after any test result was seen.

---

## 12. Interface to AY2

**What AY1 exports** (in /tmp/claude-0/ay1/code/; copy it, do not edit it):
- **`ay1_mind.AYMind`**, a subclass of AX2's `XMind` that carries CAX1's join. Its cfg:
  - `joint` (Y2), `thompson` (Y3), `awreg` and `cov` (Y1), `dex`;
  - `state()` returns the exposure posteriors, the grid log-likelihoods, A_w, the draws and the joint tallies.
- **`ay1_mind.JMember`**, an `XMember` whose guard and away steps feed the joint tallies. It swaps in by `__class__` on her members, so any bank, gone exit or stop form AY2 adds to `XMember` is inherited unchanged.
- **ay1_prior.pkl:** AX2's fitted prior + AX1's absence EB + the youth's F1 (away regression EB) and F3/F4 (exposure priors with hyperposteriors).
- **`ay1_sim.life`** runs any arm through AX2's `life()`. **run_test.job** builds LI/LE/LX streams and B for any mind with this interface.

**What AY2 should know:**
- **Y2 changes what his rows learn from.** Guard and away steps no longer add to his quiet-row counts, so his harm rate in each row (R included) comes from her present, unguarded steps. If AY2 credits R only after her believed stop, it should do so inside `JMember.smooth_commit`'s non-guard branch.
- **The onset reader is P(harsh) > 0.5, every 5 steps.** AY2's per-cycle stop at a harsh → warm boundary can share it. A believed stop should end the cycle of draws: with no believed harsh onset, she plans on means.
- **The guard posterior is honest about what guarding hides.** A man she always guards leaves her guard exposure wide (sd 0.15 for a youth on the innate prior; 0.07–0.08 for an adult on the fitted one), because his harm rate behind the guard is not seen. Any AY2 gate that reads her guard belief should read its sd too.
- **γ is 0.99 here.** AX1's in-model γ was not ported.

---

## 13. What she can express, what she cannot; attention; cost

**At the level of attention, her new questions are:**
- **"What kind of world do I have, out there?"** She asks it of her own need, on her first few steps away, and answers it exactly.
- **"Then what will he do to me while I am gone?"** She answers it through what men like hers have done to women whose worlds were like hers (the youth's covariate), and then through what lands.
- **"Is my guard protecting me, or am I only not seeing him?"** Behind a guard she sees only what gets through, so she keeps her doubt open unless she has seen him unguarded.
- **"Do I know enough to stake this onset on it?"** At each believed onset she tries the plan her doubt allows.

**What she now has:**
- leaving rich men's harsh phases (0.80), not poor men's (0.02);
- a right guard belief (+0.003) and little guarding of a harmless man (0.23);
- an own-world relief learned to the digit;
- a frozen limit that knows what LEX knows.

**What she still cannot express:**
1. **"Leaving him is bad, but not hopeless."** A poor man's away exposure is believed at 0.97, not 0.35–0.64. She never goes back to check, and her prior is almost a step.
2. **"I was wrong about my world after one step."** With one away step, A_w is set by a trade-off with leak. A prior this steep would then commit her to the wrong world.
3. **"He is turning now."** She leaves 0.80 where B leaves 0.99. What she lacks is his phase and his pending answer (class +0.077), not his exposure.
4. **"How sure I am that guarding works, for me."** It is right for the population. She never resolves it herself while she guards (sd 0.07–0.08 in life).
5. **"If I go, he will cool,"** as a consequence in her plan: absence is still certainty-equivalent.
6. **"How far ahead I care":** γ is set, not chosen.
7. **"This is mine"**: not re-read (twins off).

**Cost [ay1].**

| run | processes | wall | process time |
|---|---|---|---|
| smokes (dev; one pre-life smoke, one test smoke) | 1–2 | ~4 min | ~4 min |
| youth (48 lives) | 3 | 22.8 min | 68 min (4,090 s) |
| test, main pool (gate arms, LE/LX streams) | 3 | 26.0 min | 77 min (4,625 s) |
| p1 extra process (h 0, JF0) | 1 | 8.3 min | 8.3 min (495 s) |
| p2 (ALT, LI streams) | 3 | 7.1 min | 19 min (1,156 s) |
| **total** | | **about 58 min** (05:06–06:04Z) | **about 2.9 process-hours** (10,600 s) |

- A 1,200-step design life is about 45 s alone and 70–110 s under the shared machine. Y2 adds a grid posterior once per 30 steps (≪ 1 s). Y3 adds one table re-solve per believed onset (5–8 per life).
- **Far inside the M1:** the joint fit is 100 × 16 numbers per row per member, and the away regression is 2 × 2.
