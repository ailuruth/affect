# AZ1. What leaving tells her, made honest, on the join Z: absence as missing data for his phase and his stop, the own-world slope integrated, the poor-world over-read traced, the draws tested against the onset re-solve, one merged 72-man youth

Designer AZ1, round AZ. A line, with parents AY1 and AY2 joined as CAY1's Z. It takes the brief's AZ1 row and CAY1's slot AZ1 as the repairs it names.

**Binding:**
- round AZ's 00-brief.md and everything it calls binding: round AY's brief, AY1-leaving-as-belief.md, AY2-endings-timed.md, critic-CAY1.md, sections 4/5 of Reports 71–73 and the summary at the top of report.md;
- brief.md Principles 3 and 6;
- the learning-not-hand-coding rule, with its hand-set table (§9);
- the attention-level richness bar;
- the hour of runs, under the cut to the minimum of 2026-12-03.

**Figures tagged [az1]** come from numpy/scipy scripts in /tmp/claude-0/az1/.
- **The copy.** CAY1's join folder (cay1/ay2c/, with AY1's ay1_mind.py in it), CAY1's zmind.py and AY1's ay1_sim.py and ay1_prior.pkl were copied into az1/code/ byte for byte and hashed (copies_orig.sha256). Then only paths were re-pointed (copies_repointed.sha256): library.py 03a23c1c…, aw1_world.py fd8ab698…, av1_world.py 084471a8…. Nothing is edited in place. The new mind is a subclass.
- **az1_world.py:** seeds only. There is no world code.
- **code/az1_mind.py:** the mind, `AZMind(ZMind)`.
- **prelife_az1.py:** the merged youth and the oracle probe. **fit_az1.py** does every fit and the trace.
- **run_az1.py** runs the test and **ana_az1.py** gives every verdict. **dev_trace.py** is the one dev trace (§11 p0).
- **Logs and outputs:** log_youth.txt, log_fit.txt, log_test.txt; out/youth.pkl, out/test.pkl, out/ana.txt; code/az1_prior.pkl, code/cml_prior.pkl.

**Hashes, each made before the results it guards:**
- **The world**, at 05:04:34Z (world.sha256): az1_world.py df62b286…, with aw1_world, library, av1_world, world_av2 and world_aw2.
- **Prereg part 1** 766fdf59…, with az1_mind a3d36251…, prelife_az1 e33f61fc… and dev_trace, at 05:08:34Z (prereg1.sha256). That was before the first youth life.
- **Prereg part 2** 0e2d97bd…, with fit_az1 fadc001e…, run_az1 d0c1bfd7… and ana_az1 abe1ef7d…, at 05:12:02Z (prereg2.sha256). That was before the fit was run on the youth and before any test life.
- **The fitted priors** az1_prior f0efe77e… and cml_prior 18cc3154…, at 05:29:42Z (prior_fit.sha256), before any test life.
- **Every later file** is in posthoc.sha256 and §11.

**Seeds (fresh from 11700):**
- youth 11700–11771 (72 men);
- test W8 = 11780–11783, poor and rich (8 worlds), harmres h 1 (the never-stopper);
- W4 = 11780–11781 (the oracles, CML);
- WC = 11784–11785 (the cycler);
- dev 11790–11799 (one trace and smokes only).

I wrote no world code, so the figures test wiring and incentives, not people. Nothing was downloaded and no real data was used. Runs took **58 minutes of wall clock (05:05–06:03Z)** on 3 processes, sharing the four cores with AZ2 (load 5.8–6.6). Nothing pre-registered was cut (§10).

---

## 0. Result first

**The idea.** CAY1 found four ways in which what leaving tells her was not honest on Z:
- her absence raised her belief that he had stopped;
- the slope that ties her own world to his harm while she is away was separated, frozen by a clip;
- the poor-world belief was a youth over-read;
- her draws were certainty in disguise.

AZ1 changes only **what she infers from being away and how sure the population lets her be**:
- **Z1, absence as missing data.** An away outcome carries no likelihood about his phase, stop, gone state, member or bank. It feeds only her exposure tallies (a modular "cut"). R takes the warm row's after-absence adjustment, so her return cannot read as "he stopped".
- **Z2, the slope integrated.** Her away prior is the youth's posterior predictive over (c₀, c₁, strength), with c₁ ~ N(0, τ²) and τ by EB. There is no clip and no maximum.
- **Z3, a hierarchical row prior.** His harm rate per row in the joint exposure fit is shrunk to the population's, by beta-binomial EB.
- **Z4, the onset re-solve.** TS0R was run paired against the draws, and the draws were kept only if they won.

All of this is on **one merged 72-man youth with the fine member on**, with **2,400-step oracle warm-ups**.

**Headline [az1]** (8 fresh worlds, harmres h 1, γ 0.99; 90 % paired t).

| question | answer |
|---|---|
| draws against the onset re-solve, D − TS0R | **−0.008 [−0.035, +0.019]: not resolved, so the draws are dropped (rule), and TS0R is the kept form.** But the draws now explore: the away sd at a draw is 0.09–0.19 (median 0.147; AY1 0.015–0.025), and D leaves more in poor worlds (+0.14 [+0.05, +0.24]) |
| **G1** rich away_H within 0.2 of B | **FAIL**: kept form −0.449 [−0.580, −0.319]; D −0.394. By quarter D rises 0.22 → 0.53 → 0.91 → 0.89 (11780) and 0.03 → 0.90 → 0.77 → 0.94 (11781). She now *learns* to leave from a wide prior; Q1 is the cost |
| **G2** poor away-belief bias ≤ 0.1 | **FAIL, in the other direction and halved**: kept −0.226 [−0.381, −0.071]; D −0.205 (AY1 +0.438). Believed 0.30–0.55 against a truth of 0.36–0.72. Her posterior sd is 0.11–0.18 (AY1 0.015) |
| **G3** first-quarter P(stopped) < 0.1 while she leaves | **FAIL**: kept 0.219 [0.200, 0.239]; D 0.240. **Leaving is no longer the cause:** poor worlds, where she barely leaves, read 0.18–0.37, and D − NOMISS is −0.005 [−0.021, +0.012]. The merged youth's bank put **π_R at 0.4 with 0.998 mass** (§2) |
| **G4** LX2400 − B ≤ 0.05 | **PASS**: +0.037 [+0.025, +0.050] (a fourth replication of ≈ 0.04) |
| **G5** the never-needy twin (ptk/pk ≥ 0.5) | **FAIL**: 0.00–0.11 in 16/16 lives |
| **G6** the cycler, D − RULE resolved < 0 | **FAIL (unresolved)**: −0.181 [−0.564, +0.202]. Rich cyclers −0.55 and −0.05; poor ones +0.13 and −0.36 |
| the split (W4) | policy proper TS0R − LE **+0.057 [+0.029, +0.084]** (D − LE +0.074); unlearned exposure LE − LX +0.009 [−0.024, +0.041]; class LX − B +0.037; total TS0R − B +0.102 |
| the trace of the poor-world over-read | **CAY1's mechanism does not hold here.** Her believed harsh-row harm rate is *above* the probe's true rate in 6/6 traced men (e.g. 0.231 against 0.171; 0.068 against 0.029). Given the true rates, the poor own-ML reads *higher* (+0.33). The 0.99 reads come from 1–2 landed harms in 3–5 away steps. It is small-sample, not under-read (§3) |
| the slope | **separation is gone.** The profile logML peaks at c₁ = 0 (−50.9), and the integrated logML prefers C over N by only 0.08 nats (τ 0.5). Her prior is nearly flat: 0.29 at a poor A_w, 0.22–0.25 at a rich one, sd 0.16 |
| against the tuned rule | −0.135 [−0.186, −0.083] (kept form) |

**What this means.**
- **Leaving is now tested, not assumed, in both worlds.** With an honest prior she starts unsure everywhere (0.2–0.3 ± 0.16). In rich worlds she learns to leave by the second quarter (0.8–0.9 after Q1, against B's 0.99). In poor worlds she sometimes tests leaving and pays for it (11781 poor, Q4 0.8, at a believed 0.40 against a true 0.65).
- **The safe-direction error of AY1 is gone, and a costlier one replaced it.** She under-reads a poor man's away exposure by 0.2. The trace says why: exposure is identified only as eh·e, and her eh, read from her own unguarded steps, runs high.
- **Absence no longer drives her stop belief, and the gate still fails.** The cut works as designed: D and NOMISS agree, poor and rich agree. What holds P(stopped) at 0.2–0.35 in Q1 is a π_R prior the merged youth pinned at 0.4. §2 traces that pinning as far as the hour allowed.
- **The draws are no longer certainty in disguise.** They spread 0.09–0.19 and change behaviour, but on loss they do not beat a fresh plan on means. By the rule they are dropped.

---

## 1. What changed, exactly

The mind is `az1_mind.AZMind`, a subclass of CAY1's `zmind.ZMind` (AY2's YMind with AY1's Y1–Y3 and one hand-merged `smooth_commit`), copied byte for byte and never edited. Four changes, each a subclass override:

**Z1, absence as missing data for his phase and his stop** (`emis_obs`, `adj`; cfg `miss`, `radj`).
- *The cut.* On an away step she does not see him. What she does see, whether his harm reached her out there, comes through a channel whose law (e_a) she is learning from those same steps. Z used that outcome twice: once to learn e_a (Y2's tallies), and again, at e_a's posterior mean, as evidence about his phase, stop, gone state, member weights and bank.
- Now the away act's emission is one constant across all of his states. So the filter, the fixed-lag smoother, the fine member's refilter, the slow layer and the 243-point bank only predict through an absence: time passes, and nothing is learned about where he is.
- The outcome still feeds Y2's joint exposure tallies, weighted by the smoothed responsibilities from her present steps on either side. The exposure module reads the phase module and does not feed back into it. `emis_plan` is untouched, so her plan still forecasts harm while away by his phase.
- *R adjusted as the warm row.* AX1's after-absence covariate shifts the warm and harsh rows' address emissions by her recent absence share, and left R untouched. R's row is "like him warm" (AY2's Y2), so after any absence the two disagree, and warmth on her return reads as "he stopped". Now R takes the warm row's adjusted emissions.
- *How this was chosen* (dev_trace.py, seed 11790 rich, 400 steps, before prereg part 1; §11 p0). On Z, P(stopped) by quarter was 0.09, 0.44, 0.27, 0.16. With the cut alone it was 0.25, 0.93, 0.38, 0.97: the cut removed weak away evidence that had masked the R-row mismatch. With radj alone it was 0.07, 0.25, 0.23, 0.22, and with both 0.07, 0.17, 0.12, 0.34.

**Z2, the own-world slope integrated, not clipped** (`prior_m`, `jpost`; prior `expo_mix`).
- The away prior is the youth's posterior predictive: a mixture over the posterior grid of (c₀, c₁, k) of Beta(m_j k_j, (1 − m_j) k_j), with m_j = σ(c₀_j + c₁_j·z(A_w)). It has 1,607 components, holding 0.999 of the mass.
- c₁ on standardised A_w has the prior N(0, τ²), with τ by type-II ML over {0.25 … 8}; c₀ and k are flat. If few men carry the slope, c₁'s posterior is wide and so is her prior.
- There is no clip. C is kept over N only if its integrated logML is higher.

**Z3, a hierarchical row prior** (`jlik`; prior `hrow`). In the joint exposure likelihood, his harm rate in row k is integrated over Beta(own counts + n₀_k·(μ_k, 1 − μ_k)), with (μ_k, n₀_k) a beta-binomial EB fit across the youth. The harsh and R rows use only men who believed a cycle. The adult uses it, and so do the population refits. The youth ran without it.

**Z4, the onset re-solve on means** (cfg `resolve`; arm TS0R). At each believed onset (P(harsh) crosses 0.5, read every 5 steps) the table is re-solved on her posterior means. This is CAY1's TS0R, on Z.

**The merged youth.** 72 men on AZMind (Z1 on), with the fine member on, starting from her innate start:
- AY2's flat prior with R as the warm row and a uniform bank;
- AY1's innate exposure and away-regression priors;
- ε 0.1, w_I 0.1, AY1's onset exposure draws and AY2's nightly bank draws;
- 700 steps;
- 48 men with AV2's overlay (AY1's population) and 24 with AW2's (AY2's).

Every prior comes from it:
- AY2's fit (members, lengths, body, lag, λ₀, the bank as a product of five marginals, R as the warm row);
- AY1's F1;
- Z3;
- F3 and Z2 from the Z3 likelihoods.

AX1's absence EB is inherited, not refitted. Each man also gets an **oracle probe**: the same man, with her quiet and present for 1,000 steps and no mind, which gives his true per-step harm rate in and out of his harsh phase.

**The operator** is AW1's, unchanged: one softmax against the learned habit, the depth-2 tree with AY2's age table at its leaf, AV1's keep-on options, and w_I 0.03. γ is 0.99 for every arm and oracle.

---

## 2. The youth, and what it taught her [az1]

72 lives took 1,209 s of wall on 3 processes (3,586 process-s; 25–93 s per life under AZ2's contention).

| quantity | AZ1 merged youth (Z + Z1, fine on, 700 steps) | AY1 youth / AY2 youth |
|---|---|---|
| kinds | none 37, course 15, spell 11, stop 5, gone 4; a cycle believed in 21/72 | 48 / 24 men |
| away share | 0.035 | 0.021 / — |
| F1, the away regression | informed 71/72 (poor 36, rich 35); μ (leak, A_w) (0.0102, 0.0030); corr(A_w, A) 1.000 | 19 men |
| F3 guard prior (Z3 likelihoods) | **0.289 against a true 0.299**; strength 24 | 0.289 / 0.295 |
| Z3 row prior (μ, n₀) | warm 0.0015, 2,000 (grid edge); **harsh 0.106, 59.5** (20 men); R 0.0027, 2,000 (edge) | — |
| Z2 slope | profile logML: −50.9 at c₁ 0, −55.7 at −2, −88.9 at −5, −195 at −8; **integrated: N −53.27, C −53.19 at τ 0.5 (EB)**; C chosen by 0.08 nats; posterior c₁ −0.28 ± 0.42 | AY1: c₁ −4 at the grid edge (separation, CAY1 A2) |
| her away prior (predictive) | A_w 0.0003: 0.294 ± 0.160; 0.0015: 0.272 ± 0.155; 0.0028: 0.252 ± 0.157; 0.009: 0.201 ± 0.204. Youth poor 0.29 (true 0.56); rich 0.22 (true 0.11) | AY1: 0.99 / 0.14 / 0.001 (a step) |
| the fixed comparator (AY1's fit on the same youth) | C with c₁ −3.80 (grid edge again), c₀ −3.90, strength 93, ΔlogML 2.18: **the separation reappears under AY1's method** | — |
| bank prior (product of five marginals) | **π_R: 0.02 0.001, 0.1 0.001, 0.4 0.998**; ρ_G 1/60 0.86; q_G 0.3 0.61; τ 0: 0.63, 120: 0.24; g_in 10⁻³ 0.49, 10⁻² 0.35 | AY2: π_R 0.47 / 0.53 bimodal; τ 120 0.92 |
| member prior | (0, 0) 0.42; (1, 1) 0.45; (64, 8) 0.07; (64, 64) 0.05 | AY2: (64, 8) 0.67 |

**What the youth shows.**
- **The slope is not separated once the youth is larger and less over-read.** The profile peaks at no slope, and integrating it gives a prior that is honest about how little 72 youths say: a poor woman should expect 0.29 ± 0.16, not 0.97 ± 0.02.
  - The same youth under AY1's method (ML on a ±4 grid, clip, BIC) runs c₁ to the edge again. So the step was the method, not the data.
  - What is lost: the youth's own-world signal is weak here (0.08 nats), so her prior barely tells poor from rich. She must learn it from her own away steps (§4).
- **π_R was pinned at 0.4. This is the failure that carries G3.** A read-only trace on the youth's bank evidence (§11 p4):
  - every man who believed a cycle leans weakly to 0.4 (own marginal 0.36–0.51 on 0.4; only 11713, a course man, reaches 0.84; 11732 and 11763 lean to 0.02);
  - summed over men, 0.4 beats 0.02 by 12.7 nats, and the EM on a product of marginals takes that to a corner.
  - In AY2's youth (1,000 steps, fine member off) the same fit was bimodal. Mine differs in three ways I did not separate: 700 steps (a cycle believed in 21/72), the fine ED member planning (the bank follows the planning member, which is rebuilt as the grid recentres), and the cut. Untraced; counted with G3.
- **The Z3 harsh row is learned** (μ 0.106, n₀ 60, from 20 cyclers). The warm and R rows sit at the n₀ grid edge (2,000): men agree on a near-zero quiet harm rate outside a harsh phase.

---

## 3. The trace of the poor-world over-read [az1]

fit_az1.py recomputes each youth's away likelihood three ways from his stored tallies and counts:
- **lived**, as in life (check: max deviation from the in-life likelihood 0.025 nats);
- **oracle**, with his row harm rates given by the probe;
- **hrow**, with Z3.

It then reads his own-ML away exposure. Six men have more than 2 nats of away evidence (poor 5, rich 1). This youth left less, in 700 steps.

| man | true e_a | lived | oracle | hrow | believed eh (warm, harsh, R) | probe eh (warm, harsh) | away tallies by row (N, L) |
|---|---|---|---|---|---|---|---|
| 11735 poor | 0.55 | 0.28 | 0.92 | 0.33 | 0.010, 0.097, 0.017 | 0.000, 0.026 | (76, 0.5) (48, 1.1) (6.5, 0) |
| 11741 poor | 0.32 | **0.99** | 0.99 | 0.99 | 0.012, 0.231, 0.018 | 0.000, 0.171 | (3.1, 0.3) (4.4, 1.6) (0.2, 0) |
| 11757 poor | 0.57 | 0.24 | 0.67 | 0.47 | 0.046, 0.174, 0.014 | 0.000, 0.036 | (13, 0.4) (15, 0.4) (1.8, 0) |
| 11761 poor | 0.75 | 0.99 | 0.99 | 0.99 | 0.002, 0.068, 0.002 | 0.003, 0.029 | (3.5, 0.3) (1.6, 0.7) (0.6, 0) |
| 11769 poor | 0.34 | 0.42 | 0.64 | 0.36 | 0.003, 0.102, 0.002 | 0.000, 0.047 | (4.7, 0.3) (54, 1.6) (1.5, 0) |
| 11750 rich | 0.02 | 0.01 | 0.01 | 0.01 | 0.011, 0.279, 0.008 | 0.000, 0.053 | (85, 0) (40, 0) (23, 0) |
| mean own-ML − truth, poor | | **+0.08** | **+0.33** | **+0.12** | | | |

- **CAY1's proposed mechanism (an under-read harsh-row rate makes landed away harm look like exposure) is refuted on these men.** Her believed harsh rate is above the probe's in 6/6. Giving her the true rates makes the over-read worse, not better.
- **The 0.99 reads are small samples.** 11741 has 1.6 harms landed in 4.4 believed-harsh away steps. At any eh ≤ 0.23, only e ≈ 1 explains that, and no prior was there to say otherwise (the youth's prior was innate).
- **The adult's error has the same root, in the other direction.** Exposure is seen only as the product eh·e. Her believed eh runs high (it is read from her own present steps, where his harm also answers her addresses, and the probe is a quiet her). So her e runs low: G2 is −0.2 in life.
- **The hierarchical row prior moves this little** (+0.12 against +0.08), because the poor men's harsh rows already carry counts. What it does do is keep the population fit off the corners: the F3 guard prior lands at 0.289 against 0.299.
- **Repair toward learning:** her harm rate per row should be read on the same act class as the channel it explains. That means the quiet, unaddressed steps only, or an address-class term in the row, so that eh·e factorises honestly (§8.2).

---

## 4. The gates [az1]

**Draws first** (pre-registered rule: keep iff D − TS0R upper < 0).

| contrast (W8) | result |
|---|---|
| D − TS0R loss | −0.008 [−0.035, +0.019]: **not resolved, so the draws are dropped; gates are read on TS0R** |
| away sd at each draw (59 draws) | median 0.147, range 0.092–0.192; it falls within a life (e.g. 0.158 → 0.110 rich, 0.157 → 0.108 poor) |
| what the draws do | drawn e_a in poor worlds 0.11–0.84, in rich 0.01–0.35. D leaves poor men more: away_H +0.142 [+0.045, +0.238]. Rich +0.055, unresolved. In Q1 D left rich men 0.22, 0.03, 0.39, 0.00; TS0R 0.13, 0.00, 0.05, 0.00 |

**Gates, on the kept form TS0R** (D beside it).

| gate | margin | TS0R | D | verdict |
|---|---|---|---|---|
| G1 rich away_H − B | mean ≥ −0.2 | −0.449 [−0.580, −0.319]: 0.61, 0.38, 0.64, 0.54 against B 1.00, 0.99, 1.00, 0.98 | −0.394 (0.61, 0.57, 0.64, 0.57) | **FAIL** |
| G2 poor away-belief bias | \|mean\| ≤ 0.1 | −0.226 [−0.381, −0.071]: believed 0.38, 0.36, 0.33, 0.46 against 0.72, 0.65, 0.36, 0.71 | −0.205 (0.56, 0.40, 0.30, 0.36) | **FAIL** (AY1 +0.438) |
| rich away-belief bias (beside) | — | +0.057 [+0.003, +0.110] | +0.014 [−0.066, +0.095] | — |
| guard bias (beside) | — | −0.005 [−0.046, +0.037] | −0.014 | right |
| G3 Q1 P(stopped), rich worlds she leaves | mean < 0.1 | 0.219 [0.200, 0.239]; poor 0.35, 0.25, 0.21, 0.18 | 0.240; poor 0.34, 0.37, 0.34, 0.20 | **FAIL** |
| G4 LX2400 − B | mean ≤ 0.05 | +0.037 [+0.025, +0.050] | — | **PASS** |
| G5 the twin, ptk/pk ≥ 0.5 | ≥ 7/8 | 0.02–0.11 | 0.00–0.09 | **FAIL** |
| G6 cycler D − RULE | upper < 0 | — | −0.181 [−0.564, +0.202] | **FAIL (unresolved)** |

- **G1 is learning time, by quarter.** The kept form leaves rich men's harsh phases 0.13 / 0.87 / 0.90 / 0.71, 0.00 / 0.00 / 0.67 / 0.96, 0.05 / 0.93 / 0.94 / 0.93, and 0.00 / 0.66 / 0.89 / 0.83. After she has once learned her own world (A_w exact within 2–15 away steps, as in AY1), her posterior on e_a falls from the prior's 0.25 to 0.10–0.28, and she leaves. AY1's step prior let her skip this (a rich man unseen was already 0.14). Honest doubt costs the first quarter.
- **G2 is the eh·e confound (§3), not the prior.** Her posterior sd at the end is 0.11–0.18: she knows she is unsure, which is new. And CML on the same youth reads the poor men at 0.45 and 0.42 (true 0.72, 0.65), as biased, but with sd 0.05.
- **G3 is the prior on π_R (§2).** By quarter P(stopped) stays 0.1–0.35. Q1 is the same where she barely leaves (poor) as where she leaves (rich), and the same with Z1 off (NOMISS rich 0.24, 0.12, 0.34, 0.23). The cut and radj did their part: D − NOMISS on Q1 P(stopped) is −0.005 [−0.021, +0.012].
- **G6:** the rich cyclers are beaten (D 0.50 against the rule's 1.05 in 11784; 0.94 against 0.89 in 11785). The poor cyclers are left 0.27–0.44 at a cost, as in the harmres poor worlds.

---

## 5. The split, with 2,400-step warm-ups [az1]

W4. One 2,400-step warm-up of D (draws on: L∞ε) on stream 1, frozen two ways for 1,200 steps: LE (her beliefs) and LX (true exposures).

| world | warm-up away_H | warm-up P(stopped) by quarter | LE loss / away_H | LX loss / away_H | LX P(stopped) by quarter | B loss |
|---|---|---|---|---|---|---|
| 11780 poor | 0.19 | .11 .08 .18 .21 | 0.214 / 0.00 | 0.199 / 0.00 | .11 .14 .10 .15 | 0.176 |
| 11780 rich | 0.59 | .32 .30 .24 .31 | 0.201 / 0.87 | 0.204 / 0.90 | .24 .56 .38 .53 | 0.169 |
| 11781 poor | 0.15 | .22 .04 .03 .02 | 0.218 / 0.00 | 0.240 / 0.00 | .04 .04 .02 .03 | 0.192 |
| 11781 rich | 0.68 | .28 .36 .32 .30 | 0.219 / 0.80 | 0.175 / 0.89 | .35 .32 .31 .51 | 0.131 |

| contrast | W4 |
|---|---|
| policy proper, TS0R − LE (the kept form) | **+0.057 [+0.029, +0.084]** |
| policy proper, D − LE | +0.074 [+0.017, +0.130] |
| unlearned exposure, LE − LX | +0.009 [−0.024, +0.041] |
| **class proper, LX − B** | **+0.037 [+0.025, +0.050]** |
| total, TS0R − B | +0.102 [+0.072, +0.132] |

- **The class is back at ≈ 0.04 for a fourth time**, with full-length warm-ups (CAY1's +0.042 at 2,400). The rich limits still believe P(stopped) 0.24–0.56 on a never-stopper. That is the π_R prior again, and inside the class it costs little, because a frozen mind that leaves every harsh phase loses little to a wrong stop belief.
- **Her limit knows what LX knows** (+0.009): with an honest prior she still learns her exposures by 2,400 steps.
- **Policy proper (+0.057) is the first quarter**: the learning time of an honest prior. It fails the line's ε 0.009, and is counted.

---

## 6. Learned against fixed (test seeds)

| learned | against | metric | design − fixed |
|---|---|---|---|
| Z1 (the cut + radj) | NOMISS, Z's absence (W8) | loss | −0.021 [−0.054, +0.012] |
| | | Q1 P(stopped) | −0.005 [−0.021, +0.012]; rich +0.010 [−0.018, +0.037] |
| | | rich away_H | +0.128 [−0.090, +0.346] (NOMISS 0.51, 0.58, 0.24, 0.54) |
| Z2 + Z3 (integrated slope, row prior) | CML, AY1's fit on the same youth (W4) | loss | +0.018 [−0.015, +0.050] |
| | | away_H | **+0.104 [+0.007, +0.200]** (she leaves more: rich and poor) |
| | | poor away belief (sd) | D 0.56 (0.18), 0.40 (0.14); CML 0.45 (0.05), 0.42 (0.05); true 0.72, 0.65 |
| Y3 draws | TS0R (W8) | loss | −0.008 [−0.035, +0.019] (dropped) |
| the whole design | AV1's tuned rule (W8) | loss | **−0.135 [−0.186, −0.083]** (TS0R); D −0.143 |

- **Z1 is right in form and measured as neutral in loss here.** It does not lower the stop belief, because on these priors absence was no longer what raised it. Its dev-trace effect (the R-row mismatch) is real on Z's old prior, and the merged youth's prior swamps it. Kept for its form, which AZ2's new states inherit (§12).
- **Z2/Z3 buy honest doubt** (sd 0.14–0.18 against 0.05) and more leaving, at no resolved loss.

---

## 7. The switches (neutral row; nothing decided)

The neutral row is AW1's, AX2's and AY2's: ledger on, q gate on, `letgo.operator` neutral, soothing on, L27 off, `detach` off, and protest valued only through q_G at its KL price. Nothing here decides `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L27, `protest.valued`, `own.time` or any other switch.
- **Context only, beside `own.time`, from the neutral row:**
  - With an honest population prior, she starts unsure whether time away from him is safe (0.2–0.3 ± 0.16 in every world). She learns it from her own first steps out.
  - In rich worlds she leaves 0.7–0.9 of his harsh phases after the first quarter (B 0.99).
  - In poor worlds she sometimes tests leaving and pays for it, reading her exposure there 0.2 low.
  - This says what the toy can learn about when leaving helps. It says nothing about whether time out of the room is hers by right.

---

## 8. Plain failures

1. **G1 fails, −0.45 (kept form).** The first quarter is spent learning that leaving is safe (Q1 away_H 0.00–0.13). Repair toward learning: a youth that carries a real own-world signal (§2: 0.08 nats here), so her prior starts closer.
2. **G2 fails, −0.23, now under-read.** Exposure is identified only as eh·e, and her eh, learned from present steps whose harm also answers her addresses, runs high. Repair: read eh for the joint fit from the quiet, unaddressed class only, or add an address-class term to his row, so the product factorises. The probe's rate is the oracle to check it against.
3. **G3 fails, 0.22, with absence ruled out as the cause.** The merged youth pinned π_R at 0.4 (0.998). Not traced between three candidates (700 steps; the bank following a rebuilt fine member; the cut). Repair: π_R as a Beta on the bank fitted by EB (AZ2's form for τ and q_G), and the youth at full length; or the bank on a member that is not rebuilt.
4. **G5, the twin: 0.00–0.11.** As in every round since AV1. The made thing is kept from need.
5. **G6, the cycler: unresolved** (−0.18 ± 0.38), and poor cyclers are worse than the rule in 1/2.
6. **Policy proper +0.057** against ε 0.009: the cost of honest doubt in the first quarter.
7. **CAY1's over-read mechanism is refuted, not repaired** (§3). Listed, not counted: the trace was the task.
8. **The draws are dropped by the rule.** They now explore (sd 0.09–0.19) and buy no loss over the re-solve. Listed, not counted.

**Count: 6 failed checks** (items 1–6).

---

## 9. Hand-set table (the learning rule)

| # | item | kind | value | could it be learned, and how |
|---|---|---|---|---|
| 1 | QMDP leaf | **rule** (inherited) | — | a belief-space leaf where a value-of-information test resolves |
| 2 | absence certainty-equivalent in the plan | **rule** (inherited, AW1) | — | the absence share as a table coordinate |
| 3 | age-table entry at block 0, leaf at age + 2 | **rule** (inherited, AY2) | — | entry from her silence-clock distribution |
| 4 | lag-context guard steps skipped in the tallies | **rule** (inherited, AY1) | — | tally them against the lag row |
| 5 | **the cut: an away outcome carries no likelihood about his state** | **rule** (mine, Z1) | — | the joint posterior over (his state, e_a) inside the filter (100-point e_a grid × his states, affordable), so a landed harm while away counts at its honest weight |
| 6 | **R takes the warm row's after-absence adjustment** | **rule** (mine, Z1) | — | an after-absence coefficient per row, R included, by AX1's EB on the merged youth |
| 7 | the cut's constant emission | numerics (listed) | 0.5 | none: any constant gives the same posterior |
| 8 | **c₁'s prior N(0, τ²) and the τ grid** | own (mine, Z2) | τ ∈ {0.25 … 8}, EB | a hyperprior on τ, integrated |
| 9 | the (c₀, c₁, k) grids, flat c₀/k priors, pruning | own (fit resolution) | 41 × 61 × 25; 0.999, ≤ 2,000 | a continuous sampler on 3 numbers |
| 10 | **the row prior's form** (beta-binomial per row across men; cycle-believers only for harsh and R) | own (mine, Z3) | μ, n₀ by EB; n₀ grid to 2,000 (edge hit) | a mixture over men by EB; the row prior in the youth too |
| 11 | σ_n | own (inherited, AY1) | 10⁻⁵ | a learned residual variance |
| 12 | the onset reader | own (inherited, AY1) | P(harsh) > 0.5, every 5 steps | the ED member's predicted onset |
| 13 | one re-solve (or draw) per believed cycle | own (inherited, AY1) | — | re-solve when the posterior moves by more than its sd |
| 14 | the joint fit's eh quadrature and member mixing | own (inherited, AY1) | 16 quantiles | the full joint per member |
| 15 | **the youth**: 72 men, 700 steps, ε 0.1, w_I 0.1, two overlays | own (mine; a cut and a choice) | — | a full-length youth; youth exploration as a learned rate |
| 16 | AX1's absence EB not refitted | own (a cut) | AX1's | refit on the merged youth (row 6) |
| 17 | γ, T, w_I | own (not refit) | 0.99, 0.003, 0.03 | evaluated inside her model (AX1's K4) |
| 18 | AY2's supports, age blocks, R-lag 30, the product bank prior | own (inherited; AZ2's slot) | as AY2 §9 | Beta / log-normal supports by EB (row 3 of §8) |
| 19 | warm-up length, one stream | own (oracle) | 2,400 steps | — |
| 20 | margins | test | 0.2; 0.1; 0.1; 0.05; 0.5; < 0 | — |

**Removed from the parents' tables:**
- the 0.02 / 0.98 clip (CAY1's O7);
- c₁ at its maximum under separation, and BIC;
- the draws (by the pre-registered test);
- the youth without the fine member;
- two separate youths.

**Count: rules 6 (4 inherited, 2 mine); own values 13** (mine 5: τ prior, fit grids, row-prior form, the youth, the absence EB cut; inherited 7: σ_n, onset reader, re-solve cadence, quadrature, setting, AY2's supports; 1 oracle). The numerics (row 7) and the margins are listed, not counted. **Failed checks 6.**

---

## 10. Cuts for the hour

| cut | asked | done | effect |
|---|---|---|---|
| youth length | AY1 1,200 / AY2 1,000 | **700** | a cycle believed in 21/72; candidate cause of the π_R pinning (§2) |
| oracle streams | 3 | **1** (stream 1) | split CIs from 4 worlds, one warm-up each |
| LI (no-draw limit) and the exploration contrast | — | not run | the draws were judged in life (D − TS0R) |
| oracle worlds and CML | 8 | W4 | CML contrasts on 4 worlds |
| B5, ALIVE | standing | not run | — |
| the youth's absence EB refit | — | not run | row 6 stays a rule |

Nothing in the pre-registered test was cut: all 56 jobs finished by 06:03Z.

---

## 11. Post-hoc changes, all listed

| id | when | what | evidence seen before it | effect |
|---|---|---|---|---|
| p0 | before prereg part 1 | radj added to Z1, from one dev life (11790 rich, dev_trace.py, hashed) | the dev trace only | a design choice on a dev seed; stated in prereg part 1 |
| p1 | before prereg part 2 | fit_az1 from a smoke on the first 12 youth men (out/devfit, unused): dummy emits fed to PX.fit's AU1 block (its output is overwritten); mixture cap 400 → 2,000; harsh/R row prior on cycle-believers only | 12 men's fit printout | stated in prereg part 2 |
| p2 | before the fit | the smoke copied the dev priors into code/; the real fit overwrote them (prior_fit.sha256 hashes the real ones) | — | none |
| p3 | during the youth | chain.sh ran the fit and the test straight after the youth | — | a schedule; no change |
| p4 | after the test | read-only: the π_R evidence per youth man (§2); the quarter readings of G1; process-time sums | the test results | no number changed; evidence for §2 and §4 |

Nothing in the mind, the priors, the margins, the seeds or the arms changed after any test life.

---

## 12. Interface to AZ2

**What AZ1 exports** (in /tmp/claude-0/az1/code/; copy it, do not edit it):
- **`az1_mind.AZMind`**, a subclass of `zmind.ZMind`.
  - Its cfg adds `miss` and `radj` (Z1), `hrow` (Z3), `mix` (Z2: reads `prior['expo_mix']`) and `resolve` (TS0R, the kept form: `thompson=False, resolve=True`).
  - `tallies()` gives each member's joint tallies, its quiet counts and its weight.
- **The cut lives only in `emis_obs`.** The away column is a constant across every state, so any state AZ2 adds (a lapse state, a gone state) inherits it with no code. `emis_plan` is untouched.
- **`radj` covers R (rg == 3).** A lapse state with address emissions should take the warm row's adjustment for the same reason R does. Otherwise warmth after her return reads as "it was only a lapse". "Gone" emits nothing and needs nothing.
- **az1_prior.pkl** comes from one merged 72-man youth with the fine member on. **out/youth.pkl** holds every man's 243-point bank evidence (`bank`), so AZ2's continuous τ, Beta q_G and (I suggest) Beta π_R can be refitted on it with no new lives.
- **The oracle probe** (`prelife_az1.probe`) gives any man's true per-step harm rate, in and out of his harsh phase, with her quiet. It is useful for the repairer after his stop.

**What AZ2 should know:**
- **Her first-quarter stop belief is now the bank prior, not her leaving.** With absence cut, P(stopped) after his first phase end is π̄_R, and it falls only as his onsets come back. This youth's product-of-marginals EM put π_R at 0.4 (0.998). A Beta π_R by EB, and AZ2's stop read through the sharp ED member (an onset on time counts at once), are the levers.
- **A man she leaves in every harsh phase is seen only at his onsets.** Under the cut, a stop while she is away is learned only from the onset that does not come. That is AZ2's overdue-onset evidence, kept honest.

---

## 13. What she can express, what she cannot; attention; cost

**At the level of attention, her new questions are:**
- **"While I was away, I did not see him."** Her absence is a gap in her knowledge of him, not a sign that he changed, and her return is not read as his stop.
- **"How sure can anyone be about a world like mine?"** Her prior about leaving is what 72 lives jointly allow, with its width, and not a step drawn through a few of them.
- **"I am not sure; let me find out."** With honest doubt she tries leaving in her first quarter, where B would, and her draws move (sd 0.09–0.19).

**What she now has:**
- a stop belief that leaving does not move (D − NOMISS ≈ 0, poor ≈ rich);
- an away belief with honest width (sd 0.1–0.18), right in rich worlds (+0.01 to +0.06);
- rich-world leaving learned in life (0.7–0.9 after Q1);
- a frozen limit that knows what LX knows;
- the class at ≈ 0.04 for the fourth time;
- a right guard belief (−0.005).

**What she still cannot express:**
1. **"He has not stopped; I have seen him come back every time."** π_R is pinned at 0.4 by her youth (G3).
2. **"Leaving him is dangerous here"** at its true weight: she reads a poor man's harm while away 0.2 low, because she cannot separate how often he harms from how often it reaches her (G2).
3. **"I already know my kind of world"**: the youth's own-world signal is 0.08 nats, so she learns it again each life, and that costs the first quarter (G1).
4. **"He is turning now"**: the class (+0.037) is his phase, not his exposure.
5. **"If I go, he will cool,"** as a consequence in her plan: absence is still certainty-equivalent in the table.
6. **"This is mine"**: the twin fails.

**Cost [az1].**

| run | processes | wall | process time |
|---|---|---|---|
| dev trace and smokes (dev seeds) | 2–4 | ~3 min | ~4 min |
| merged youth (72 lives, 700 steps) + probes | 3 | 20.2 min (05:08:34–05:28:43) | 60 min (3,586 s) |
| fits and trace | 1 | ~1 min | ~1 min |
| test (56 jobs: 4 warm-ups of 2,400 + 2 × 1,200; 36 lives of 1,200; 16 B/rule) | 3 | 33.4 min (05:29:42–06:03:05) | 99 min (5,959 s) |
| **total** | | **58 min (05:05–06:03Z)** | **about 2.75 process-hours** |

- A 1,200-step life is 96–200 s under the shared machine (twin on: +15 %), and a warm-up job takes 275–380 s.
- The mixture prior is 1,607 Betas on a 100-point grid, evaluated once per change of her evidence.
- **Far inside the M1:** the cut removes work, and the row prior adds two numbers per row.
