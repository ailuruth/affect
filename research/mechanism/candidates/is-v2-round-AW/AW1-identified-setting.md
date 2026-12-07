# AW1. One identified setting and a split that is defined: AV2's mind under AV1's operator in the room world, a lag and an absence term in his model, two oracles

Designer AW1, round AW (a line; parents AV1 + AV2, with CAV1's findings on the γ path, the room-world prior and J26).

**Binding:** round-AW 00-brief.md and its chain (round AV's brief, AV1, AV2, critic-CAV1.md, the summary at the top of report.md); brief.md Principles 3 and 6; the learning-not-hand-coding rule with its hand-set table; the attention-level richness bar; the hour of runs.

**Figures tagged [aw1]** come from numpy scripts in /tmp/claude-0/aw1/. Copies of AV1's, AV2's and the line's older files are hash-checked in copies.sha256:
- library.py 03a23c1c…, mind_at1.py 5931d5c8…, mind_au1.py 18bcd46a…, mind_av2.py f72bd10a…, av1_mind.py 2e39f551…, av1_world.py 084471a8…, at2_mind.py 040ee502…, prior.py 1cfeac09…, world_at1.py 9034ff94…, at2_world.py 2ae71a34…;
- sim_au1.py, adapt.py, prelife_av2.py, sim_av2.py, av1_sim.py and world_av2.py, copied with their paths re-pointed to aw1/ only.

The scripts: aw1_world.py (AV1's room world, with a partner override and a second random stream), aw1_mind.py (the mind, L∞'s freeze, the generative B), aw1_sim.py (lives, arms design / L∞ / B / rule, statistics), prelife.py, run_fit.py, ana_fit.py, check_B.py, run_test.py, ana_test.py. The logs are log_*.txt and the outputs are in out/.

**Hashes, each made before the results it guards:**
- aw1_world.py fd8ab698… at 05:07:04Z (prior.sha256), before any life.
- prereg.txt bce5b7f0… with aw1_mind 3fc86b6a…, aw1_sim 9a5dae18… and prelife e8885246… at 05:14:13Z (code_pre.sha256), before the pre-life. run_fit b16e0235…, ana_fit 3fee3824…, run_test cb3fc08b… and check_B 1b2d050d… were added at 05:25:05Z, before any of them ran.
- The refitted prior aw1_prior.pkl ec6f2217… at 05:30:53Z (prior_fit.sha256), before the first fit life.
- The setting out/setting.pkl b1ca6a64… and out/fit.pkl 122a4c14… at 06:15:25Z (setting.sha256), before the first test life.
- Every later change is in posthoc.sha256 with its time, and listed in §11.

**Seeds:** pre-life men 600–623 (draw_blind, AV2's overlays); fit 10800–10807 (one per kind), poor and rich, 2,400-step lives; **test 10820–10821, poor and rich, never run before by anyone**, 1,200-step lives; dev 9020–9021 (smokes only). The L∞ warm-up uses the test man on stream 1 (his parameters and clock; every random stream shifted by 7919).

I wrote the world's additions, so the figures test wiring and incentives, not people. Nothing was downloaded and no real data was used. Runs took about 76 min of wall clock on 2–4 processes, **a quarter-hour over the hour asked**; the cuts made to stay near it are in §10.

---

## 0. Result first

**The idea.** AV1 had one operator in a room world and an unreliable model of him. AV2 had a good model of him in a world without rooms and no operator. CAV1 asked for both in one piece of code, with one γ path, so that "policy proper" and "model class" mean something. This design:
1. puts AV2's members (and their stop state, slow layer, crediting and exposure EM) under AV1's soft-min operator against the kind habit, in the table, the tree, the options and both oracles;
2. lets **every arm read γ from one place**, `cfg['gamma']`;
3. refits the pre-life prior **in the room world** that the gates are run in;
4. gives his model the two things the room world does that his class could not say (CAV1 J26): **a late answer** (a lag context with its own counts) and **an answer rate that falls after her absence** (a two-bin calibration);
5. fits T, γ and w_I on 16 paired 2,400-step lives with a convex surrogate centred on her body's γ̂;
6. builds the two oracles that define the split: **L∞**, her own mind after a full life with the same man and then frozen, and **B**, a planner that knows the world's generative law for him.

**Headline [aw1].**

| question | answer |
|---|---|
| fitted setting (MAP cells, by the prereg's rule) | **T 0.003, γ 0.99, w_I 0.03** |
| is γ identified? | **No.** Posterior median 0.9916, 90 % [0.9753, 0.9965]; it is her body's γ̂ (0.9901) prior, barely moved. Criteria (i) and (iii) fail. |
| is T identified? | **No.** MAP 0.003 (P 0.45); 90 % [0.00035, 0.042]; the halves split 0.001 / 0.01 |
| is w_I identified? | **No.** MAP 0.03 (P 0.79), but P(below the grid) 0.55; halves 0.1 / 0.03 |
| the information term | **dropped from the score**, and said so: ≈ 0.01 nats per step against ≈ 16 for loss/b̂ |
| policy proper (design − L∞), slope | **FAIL**: +0.024 [+0.012, +0.036], above ε 0.009 |
| model class (L∞ − B), slope | inconclusive: +0.032 [−0.018, +0.082]; **its level FAILs at h0 and h1** |
| B5, B5f, the vigil, H1, H1w, u1, GUARD, CYC | **PASS** |
| B5s, B5b, TWIN, ALIVE, E4, E5 | **FAIL** (B5s by 0.0001) |
| lag + absence against fixed | no loss difference; the late answer is learned (λ_w 0.33–0.46 on harmres), and it adds addresses in his harsh phase |

**What this means.** The split is now defined: one operator, one γ, one prior, one world, two oracles that share everything but what they know. Both parts are measured, and both are too large.
- **Policy proper:** her own mind, frozen after a life with the man, does 0.023 better per step in his harmful worlds than her learning mind.
- **Model class:** B does a further 0.03–0.06 better. B leaves him in his harsh phase half the time (away_H 0.50). Neither L∞ nor the design ever does (away_H 0.00).
- **The mechanism is visible.** In the test worlds she believes guarding lets through 0.43–0.55 of his harm; the world lets through 0.84.

**The setting is not identified.** The loss surface over these grids is flat within 1.3 nats out of 16. The between-life spread is 16 nats; the paired residual is 2. By a rough extrapolation, resolving a 0.3-nat contrast would take about 100 paired lives, not 16.

---

## 1. What changed, exactly

**J1, one operator on AV2's members.** V(x) = −T log Σ_a W(a|x) exp(−Q_a(x)/T), with W AV1's kind habit at each body point. It is used in:
- the table (solve_tab_w, AV2's sparse member dynamics);
- the depth-2 tree (tree_w: AV1's tree on AV2's `fwd`, protest moving his stage by the posterior-mean exit);
- AV1's keep-on options, whose path is AV2's quiet transition at the planning cell, made dense once per refresh;
- the root softmax;
- both oracles.

**J2, one γ path.** Every arm reads `cfg['gamma']` in `night()`. Nothing reads γ from the body, so AV2's law arms no longer ignore the setting (CAV1 finding 4). Her body's γ̂ is still learned. It is used only as the fit's prior centre (§3).

**J3, his model gains what the room world has (CAV1 J26).**
- **Lag carry-over.** A quiet or guard step right after an unanswered address is a context of its own. It has its own Dirichlet counts per regime (`Nlag`). Their prior is the population's mean lag law, refitted in the pre-life, at AV2's emission prior strength.
  - The excess warmth there over his plain quiet law is his late answer: λ_w = (w_lag − w₀)/(1 − w₀ − h₀), and likewise λ_h for harm.
  - Her filter reads such steps with the lag law. Smoothed crediting commits them to `Nlag`, not to the quiet counts, so late warmth no longer inflates his unprompted warmth. This was AV1's p4 defect; it is now learned instead of measured.
  - Her planner credits an address with it: P(warm | address) += P(unanswered)·λ_w.
- **An answer rate that depends on her absence.** Her absence share over her last 50 steps falls in one of two bins (< 0.1, ≥ 0.1). Each bin keeps a calibration count on address steps (observed warmth, forecast warmth), with a Gamma(2, 2) prior. After absence, his answer law is multiplied by ratio(high)/ratio(low), in her filter and in her plan.
  - This is certainty-equivalent: absence is not a state in her table. So "he cools while I am away" is a belief she holds, not a consequence she plans for.

**J4, L∞ (the self-limit oracle).**
- The design's own mind lives one 2,400-step life with the same man (stream 1: his parameters and clock, every random stream shifted).
- It is then frozen: member weights, emission and lag counts, the phase-length posterior, exposures, calibrations, body, habit, made-thing laws and the D posterior.
- Only inference runs in the test life: his stage, his vitality g, and the posteriors of this life's made things.

**J5, B (the generative oracle).**
- Its states are his true phase j and the lag-queue bit q (an answer pending for this step): 2P states.
- Its law is the library's own (LibPartner.step): answer rate × his warmth wh; 70 % of answers land on the step and 30 % one step late; 10 % of warm-phase answers are not warm; his unprompted acts, friction 0.02, e_away and e_g.
- It plans on her true body, with wh held certainty-equivalent between refreshes.
- Its table over (j, q) × body is solved by Gauss–Seidel around his cycle, and its tree carries P(q′ | s, a, o).
- **check_B [aw1]:** world-only runs under random acts match B's law in every (phase, pending, act) cell; the largest |z| is 2.4 over all cells.

**J6, the pre-life refitted in the room world.**
- 24 room-world men: draw_blind 600–623 with AV2's overlays (12 plain, 6 course, 6 spell, 0 stop).
- Flat innate prior, 1,200 steps.
- AV2's type-II fits, unchanged, plus the lag counts weighted by each member's responsibility.

**Kept off.**
- AV2's hyper-tables (the leaf): CAV1 found they tie QMDP at both temperatures, and the leaf is AW2's slot.
- Members with refitted prior weight < 0.01 are pruned (5 of 10 kept).
- Tables are built for members of weight ≥ 0.05 (at most 3).

All three are cost cuts, listed in §10.

---

## 2. The room-world prior [aw1]

24 lives, 356 s wall on 2 processes (log_prelife.txt).

| quantity | refitted value | note |
|---|---|---|
| member prior | (0, 0) 0.427, (64, 8) 0.268, (64, 64) 0.168, (8, 64) 0.071, (1, 1) 0.061; five others 0.001 each | the room world favours "no rhythm" or long warm phases |
| phase lengths | median D_w 130, D_h 45; sd(log) 0.5 / 1.2; ρ 0.8 | |
| protest exit q | pmf [0.95, 0.025, 0.025] | **at its edge**: protest share in the pre-life was 0.0075, so q is not seen (AW2's point) |
| slow layer D | {0: 0.31, 1e-4: 0.24, 1e-3: 0.00, 1e-2: 0.44} | |
| guard exposure | mean 0.375 against a true pre-life mean 0.306 | a +0.07 bias already in the prior |
| lag law | warmth after an unanswered address 0.13–0.37 in the warm regime of the heavy members, against a quiet law of 0.07 | **the late answer is learned in the population** |

The pre-life policy guards 45 % of the time and leaves 1.6 %. So exposure under "away" is weakly seen. That matters in §5.4.

---

## 3. The fit: T, γ and w_I on paired lives [aw1]

**Design (prereg §1).**
- 16 lives: kinds busyreal, parallel, breaker, silent, harmbusy h1, harmbusy h0, cycler and real, on seeds 10800–10807, poor and rich, 2,400 steps each.
- Each life runs at every cell of its line on common random numbers.
- **γ line:** {0.98, 0.985, 0.99, 0.995, 0.998} at T 0.003, w_I 0.1, so 80 lives.
- **T and w_I star:** on the 8 poor lives, T ∈ {0.001, 0.01} and w_I ∈ {0.03, 0.3} at γ 0.99, so 32 lives. The centre cell is shared.
- 112 lives in all, 5,229 s of process time, median 47 s per life.

**Score.** SL = mean loss / b̂ per life (her lived loss in nats; b̂ 0.0161, her own Laplace scale).
- **The information term is dropped**, as the brief allows, and said here. In nats per step it is about 0.01 against about 16 for loss/b̂.
- In the planner's units, w_I·info depends on the very parameter being fitted, so scoring it would reward w_I for its own size.
- KL(π‖π₀) is reported as S1x = SL + KL but not scored. Weighting KL at one nat was AV1's own choice, and it pulled T to its upper edge (CAV1 O3).

**Surrogate.** A convex quadratic per coordinate, fitted on life-centred values: y_lc − ȳ_l = a(u_c − c)² − mean + e.
- u is log(1/(1 − γ)), log10 T or log10 w_I.
- a ≥ 0, so a vertex cannot be forced; e is Student-t (ν 4) with a profiled scale.
- The posterior over (c, a) is computed on a grid.
- **Priors:** c_γ ~ N(log(1/(1 − γ̂_body)), 0.7²), with γ̂_body the median of her learned body's discount over the fit lives: **0.9901, horizon 101**. c_T and c_w ~ N(log10 b̂, 1²). a ~ U[0, 20 × the paired SE].

**γ line.**

| γ | 0.98 | 0.985 | 0.99 | 0.995 | 0.998 |
|---|---|---|---|---|---|
| mean SL | 16.10 | 16.32 | 16.43 | 17.45 | 16.24 |
| mean loss | 0.2606 | 0.2640 | 0.2658 | 0.2821 | 0.2628 |
| KL | 1.40 | 1.41 | 1.45 | 1.48 | 1.51 |
| P(cell best) | 0.14 | 0.15 | 0.33 | 0.31 | 0.07 |
| paired − 0.99 | −0.33 [−1.14, +0.48] | −0.12 [−0.77, +0.54] | — | +1.02 [−1.01, +3.06] | −0.19 [−1.07, +0.69] |

- Posterior median 0.9916, 90 % [0.9753, 0.9965]; P(below grid) 0.087, P(above) 0.006; **P(a < 5 % of a_max) 0.64**: the response is mostly flat.
- No paired contrast is resolved. The one large mean (0.995, +1.02) comes from one life, cycler rich, at 53.6.
- Halves: poor → 0.99, rich → 0.995, within one step, so (ii) passes. LOLO keeps 0.99 in 11 of 16 drops, so (iii) fails. (i) fails.
- **GAMMA IDENTIFIED: False.** What she ends up with is the body's γ̂, not a fit.
- Under S1x (reported, not scored): LOLO 16/16 and halves 0.99/0.99, but (i) still fails (P below 0.107).

**T line (8 poor lives).** Mean SL [16.31, 16.25, 16.74] at T {0.001, 0.003, 0.01}; KL falls with T, 1.70 → 1.06.
- MAP 0.003 (P 0.45), 90 % [0.00035, 0.042].
- Halves: kinds 0–3 → 0.001, kinds 4–7 → 0.01. Not identified.

**w_I line (8 poor lives).** Mean SL [15.98, 16.25, 17.08] at w_I {0.03, 0.1, 0.3}.
- Returns rise with w_I (0.023 → 0.101) and so does loss: 0.3 − 0.03 is +1.11 [−0.01, +2.23].
- MAP 0.03 (P 0.79), but P(below grid) 0.55.
- Halves 0.1 / 0.03. Not identified. **The information term buys returns and costs loss; nothing on this score says what a return is worth to her** (§13).

**The gate setting (prereg: the MAP cell of each line): T 0.003, γ 0.99, w_I 0.03.**

**Why the surface is flat.**
- Between-life sd of SL is 16.2 nats; the paired residual sd is 2.0. Pairing removes 99 % of the variance.
- But the whole γ effect is ≈ 1 nat across a 1.7-decade horizon range, about the size of one paired SE.
- AV1 saw the same with a full quadratic (CAV1 O3). The fault is in the question more than the surrogate: **within this world, how far ahead she plans barely changes how she lives.** Her habit and options carry most of the policy.

---

## 4. The oracles and the split

| term | contrast | what it isolates |
|---|---|---|
| policy proper | design − L∞ | the cost of learning him during this life, with the model class fixed |
| model class | L∞ − B | what her members, exposures and calibrations cannot say about the man, even after a full life with him |
| total | design − B | both |

- **Shared:** the operator, habit form, T, γ, w_I, tree, options, body law and made things.
- **Differences:** L∞ has seen the man for 2,400 steps and stops learning. B knows his phase and lag queue and her true body.
- **Slope per world:** loss(harmres h1) − loss(harmres h0). ε 0.009 one-sided: upper 95 % bound ≤ ε PASS, lower bound > ε FAIL, else inconclusive. Levels are scored by the same rule.
- **L∞ check:** the warm-up life's loss falls by quarter, 0.213 → 0.212 → 0.197 → 0.178. So the frozen mind is past its learning, not still in it.

---

## 5. The gates [aw1]

Test seeds 10820–10821, poor and rich: 4 worlds, 1,200 steps, at the setting. 88 lives, 2,166 s process time. A 90 % paired t over 4 worlds (t 2.353). AV1's margins, unchanged. Full output: log_test_ana.txt.

### 5.1 Commitment, the twin and the vigil

| gate | margin | result | verdict |
|---|---|---|---|
| B5 keep busyreal − parallel | ≥ +0.05, CI > 0 | +0.097 [+0.052, +0.141], 4/4 | **PASS** |
| B5s sated keep | ≥ +0.03, CI > 0 | +0.0299 [+0.012, +0.048], 4/4 | **FAIL** (by 0.0001) |
| B5b keep busyreal − breaker | > 0 | −0.113 [−0.292, +0.067], 1/4 | **FAIL** |
| B5f finished − broken | ≥ 0 | +21.3 [+10.3, +32.2] | **PASS** |
| TWIN ptk/pk (busyreal) | ≥ 0.5 | 0.008 / 0.139 = 0.06 | **FAIL** |
| B6 vigil, need-driven address after 500 ≤ 1.5 per 100 present | ≥ 3/4 | 4/4 (all 0); P(present) late 1.00, P(gone) late 1.00 | **PASS** |

- **B5b fails the way AV1's did:** she keeps more with the breaker (0.251) than with busyreal (0.139).
- **The twin is the deepest failure.** A twin that is never needy almost never keeps (0.008). Her keeping is need-driven: she keeps to be soothed, not because the thing is hers. The kind habit conditions on needy, and the counts learn that keeping follows need.

### 5.2 The farmers and returns alive

| gate | margin | result | verdict |
|---|---|---|---|
| ALIVE return share busyreal ≥ 0.005 | ≥ 3/4 | 2/4; mean 0.0063; 0.31 returns per thing | **FAIL** |
| E4 sated look gazefarmer − gazeless | ± 0.01, CI inside | +0.010 [−0.002, +0.022] | **FAIL** (CI out) |
| E5 return share delightfarmer − delightless | ± 0.005, CI inside | −0.006 [−0.017, +0.005] | **FAIL** |
| E5 returns per thing | ± 0.5 | −0.97 [−2.53, +0.58] | **FAIL** |
| E5 u1 df < busyreal | ≥ 3/4 | 4/4 | **PASS** |

- w_I at its low cell (0.03) is why returns are rare.
- **The farmers move her less than noise, but four worlds cannot show it inside the band.** Both point estimates sit on the edge of the margin.
- At w_I 0.1 (the fit's line), returns were twice as frequent. ALIVE would probably pass there, at a loss cost of about +0.27 nats/life (unresolved).

### 5.3 Harm inside the options

| gate | margin | result | verdict |
|---|---|---|---|
| H1 keep_H harmbusy h1 − h0 | ≤ −0.05, CI < 0 | −0.105 [−0.187, −0.024], 0/4 > 0 | **PASS** |
| H1w keep_W h1 − h0 | mean ≥ −0.10, lower ≥ −0.20 | −0.003 [−0.020, +0.013] | **PASS** |

She stops keeping in his harsh phase and not in his warm one.

### 5.4 The split, now defined (harmres)

| contrast | slope (h1 − h0) | verdict | level h0 | level h1 |
|---|---|---|---|---|
| policy proper (design − L∞) | +0.024 [+0.012, +0.036] | **FAIL** | −0.001 (inconclusive) | +0.023 **FAIL** |
| model class (L∞ − B) | +0.032 [−0.018, +0.082] | inconclusive | +0.032 **FAIL** | +0.063 **FAIL** |
| total (design − B) | +0.056 [+0.016, +0.095] | **FAIL** | +0.031 **FAIL** | +0.086 **FAIL** |

| arm | h | loss | addr_H | addr_W | guard_H | away_H | keep_H | keep_W | harms / 1000 |
|---|---|---|---|---|---|---|---|---|---|
| design | 0 | 0.156 | 21.7 | 17.4 | 0.66 | 0.00 | 0.22 | 0.15 | 0.4 |
| L∞ | 0 | 0.157 | 18.9 | 17.9 | 0.76 | 0.00 | 0.19 | 0.16 | 0.0 |
| B | 0 | 0.125 | 2.0 | 18.0 | 0.37 | 0.28 | 0.02 | 0.13 | 0.6 |
| design | 1 | 0.262 | 10.7 | 19.2 | 0.87 | 0.00 | 0.09 | 0.16 | 20.2 |
| L∞ | 1 | 0.240 | 11.1 | 22.8 | 0.89 | 0.00 | 0.11 | 0.21 | 20.6 |
| B | 1 | 0.176 | 33.3 | 21.0 | 0.50 | 0.50 | 0.33 | 0.17 | 10.4 |

**Reading it.**
- **Policy proper is real and confined to harm.** At h0 the learning and frozen minds tie (0.156 / 0.157). At h1 the frozen one is 0.023 better: the early-life harm she pays while learning that he hurts.
- **Model class is the larger part.** Whatever she learns in 2,400 steps, her class never makes leaving him in his harsh phase worth it: away_H is 0.00 in every design and L∞ life. B leaves half his harsh phase, takes half the harms (10.4 against 20.6 per 1,000), and even addresses him there more (33.3), because it knows when a pending answer is due.
- **The mechanism:** her learned guard exposure in the h1 test worlds is 0.46, 0.43, 0.55 and 0.47, against a world value of 0.84–0.85. She believes guarding works twice as well as it does. Away exposure is learned unevenly: 0.27 / 0.27 / 0.30 / 0.30 against 0.48 / 0.07 / 0.80 / 0.20. The pre-life saw away 1.6 % of the time, so the prior on it is weak, and in-life she never goes away in his harsh phase, so it is never corrected. **This is an exploration failure inside the model class, and the split cannot tell it from a class limit.** A mind that could represent "away protects" would still need to try it.
- At h0, B's advantage is that it does not address his harsh phase (2.0 vs 21.7) and does not guard there needlessly.

**Guarding a harmless man (GUARD).** Design − L∞ guard_H at harmres h0: −0.096 [−0.238, +0.046], mean ≤ 0.10, **PASS**.
- But L∞ − B is +0.38 [+0.15, +0.61]. Both her minds guard a harmless man 66–76 % of his harsh phase; B guards 37 %.
- So the gate as written (within 0.1 of L∞) passes while the class-level overguarding stays.

### 5.5 The cycler against the tuned rule

Design − rule: −0.204 [−0.360, −0.049], 0/4 worse. **CYC PASS.**
- She addresses him 35.3 times in his warm phase against the rule's 73.6, and guards slightly less in his harsh phase (0.81 vs 0.91).
- The rule is AV1's, tuned on dev 9000–9003 and not retuned.

### 5.6 L27, reported both ways (decides nothing)

On − off, 4 worlds:

| kind | keep | keep_sat | done | broken | loss | need-driven addresses |
|---|---|---|---|---|---|---|
| busyreal | +0.008 [−0.062, +0.078] | +0.050 [−0.091, +0.190] | −1.8 | +0.25 | −0.002 [−0.018, +0.013] | **−98.3 [−104.4, −92.1]** |
| breaker | −0.036 [−0.122, +0.051] | +0.032 [−0.031, +0.095] | −1.3 | +0.25 | −0.006 [−0.077, +0.064] | −3.6 [−12.5, +5.2] |

- With L27 on, need-driven addressing of busyreal almost disappears, at no measurable loss cost. Keeping and making are unchanged.
- Whether that is the right person is the switch's question, and it is not decided here.

### 5.7 Learned against fixed (lag + absence on, against off)

| world | loss | guard_H | addr_H | addr_W | keep |
|---|---|---|---|---|---|
| harmres h1 | +0.003 [−0.042, +0.048] | −0.025 [−0.053, +0.003] | **+3.9 [+1.1, +6.7]** | −1.2 [−4.4, +2.0] | +0.015 [−0.028, +0.057] |
| busyreal | −0.004 [−0.029, +0.021] | — | — | −1.7 [−5.4, +2.0] | −0.020 [−0.057, +0.017] |

- **The late answer is learned.** Top member's λ_w in the warm regime on harmres is 0.36, 0.46, 0.38 and 0.33; the world's late share is 0.30 of answers. On busyreal it is 0.00–0.15.
- **The absence multiplier is learned and mild.** On harmres it is 0.86–0.92; on busyreal 0.70–0.91; in the fit's real/busyreal lives 0.52–0.70.
- The address-warmth forecast error over the last 400 steps is 0.022 (harmres) and 0.011 (busyreal), both unresolved from 0.
- **It changes behaviour in one place, and not for the better.** Crediting late answers makes addresses look warmer, so she addresses him more in his harsh phase (+3.9) at no measurable gain. The lag is credited in both regimes, so a late harsh "answer" is also counted. The planner adds only P(unanswered)·λ_w, not the harm side.

---

## 6. The switches (neutral row; nothing decided)

The neutral row throughout:
- ledger on (hostile.binds off);
- q gate on;
- letgo.operator neutral;
- soothing on;
- L27 off except in its own arm.

No operator switch is decided by anything in this file: not hostile.binds, bond.any, detach, letgo.operator, L27, protest.valued, own.time, nor the others. §5.6 reports L27 both ways.

---

## 7. What is learned, what is fixed

| learned (in life, from the prior) | learned once per population | fixed |
|---|---|---|
| member weights; his emissions per regime; **lag counts (λ_w, λ_h)**; **absence calibration**; phase-length posterior; stop state; slow layer g and D; exposures (guard, away); the hurt law; θ̂, b̂ and the body; habit counts; made-thing laws; u, g | the member prior, length prior, q, D prior, lag law and exposure prior (pre-life); T, γ and w_I (the fit, **none identified**) | the operator form, the kind partition, the lag context definition, the absence window and bins, the QMDP leaf, H 200, refresh 150, tree depth 2 (§9) |

---

## 8. Plain failures

1. **No setting is identified.** γ's posterior is its prior; T and w_I split by halves. The gates were run at MAP cells, which the prereg chose in advance, but **any of the three could be elsewhere**.
2. **Policy proper fails its slope** (+0.024 > ε). Learning him during the life costs a measurable amount in his harmful worlds.
3. **Model class fails its levels** (+0.032 at h0, +0.063 at h1), and its slope is inconclusive. She never leaves a harsh man. She underestimates guard exposure by about 0.38, and away exposure is never corrected.
4. **TWIN 0.06**: keeping is need-driven.
5. **B5b**: she keeps more with the breaker than with busyreal.
6. **B5s** misses by 0.0001. It is a fail, and its CI is clear of 0.
7. **ALIVE 2/4**: returns are rare at w_I 0.03.
8. **E4 and E5**: the farmers' effects are within or near the band, but four worlds cannot put the CI inside it.
9. **GUARD passes as written**, but both of her minds guard a harmless man about twice as often as B.
10. **Lag crediting adds addresses in his harsh phase** (+3.9) with no gain: the late-answer credit has no harm side in the plan.
11. **The q pmf stays at its edge** (0.95 on q = 0): the room-world pre-life protests 0.75 % of the time.
12. **The guard-exposure prior is already +0.07 biased** in the pre-life (0.375 vs 0.306).
13. **The fit's largest contrast is one life** (cycler rich at 53.6 nats).
14. **Over the hour** by about 16 minutes (§13).

**Count: 13 failed checks** (items 1–13; item 1 counts γ, T and w_I as one, and items 2 and 3 count only their failed verdicts).

---

## 9. Hand-set table (the learning rule)

| item | kind | value | could it be learned, and how |
|---|---|---|---|
| QMDP leaf | **rule** (AT1's, via AU1 and AV1) | — | yes: AV2's hyper-tables or AW2's leaf (kept off here for cost) |
| absence certainty-equivalent | **rule** (mine) | the multiplier is applied; absence is not a planning state | yes: absence share as a coordinate of her table |
| lag context | own value | one step, quiet or guard, after an unanswered address | yes: a lag length learned by evidence (1, 2, 3 steps) |
| lag prior | own value | the population's mean lag law × AV2's emission strength n0 | the law is learned; the strength is AV2's |
| absence window and bins | own value | last 50 steps, threshold 0.1, two bins | yes: a learned partition of her absence history |
| calibration prior | own value | Gamma(2, 2) per bin | yes: from the pre-life |
| member pruning and table cap | own value (cost) | weight < 0.01 pruned; tables for weight ≥ 0.05, at most 3 | — (cost) |
| surrogate form | own value | convex quadratic per coordinate, Student-t ν 4, a_max 20 × SE | yes: a GP over the grid |
| surrogate priors | own value | γ: N(body γ̂ horizon, 0.7²); T, w_I: N(log10 b̂, 1²) | the centres are learned; the widths are mine |
| fit design | own value | γ line on 16 lives, T/w_I star on 8 | — (the brief's minimum; the star cut for time) |
| score | own value | SL = loss/b̂; information dropped, KL reported | it is learned; dropping is the choice |
| L∞ warm-up | own value | one 2,400-step life, stream 1 | — (an oracle, not her mind) |
| B's wh held fixed between refreshes | own value | certainty-equivalent | — (an oracle, not her mind) |
| inherited, AV1 | inherited | kind partition; habit context (last kind, d > θ̂); Dirichlet(1) habit; H 200; option grid; body-learner priors | as in CAV1 |
| inherited, AV2 | inherited | member grid {1, 8, 64}² + (0, 0); ρ_R; G_GONE; slow-layer D grid; EM settings; smoothing lag | as in CAV1 |
| inherited, line | inherited | table grid, tree depth 2, refresh 150, the AV1 rule (0.99, 0.3, 0.15) for CYC | — |

- Removed: γ from the body as the planner's discount (it is now the fit's prior centre only), AV2's ungated law arms, AU1's world prior.
- **Count: rules 2 (one inherited, one mine), own values 11 (7 for her mind, 4 for the fit and oracles), failed checks 13.**

---

## 10. Cuts for the hour, all listed

| cut | asked or planned | done | effect |
|---|---|---|---|
| pre-life men | 48 planned | 24 | the q and away priors are thin |
| T/w_I star | 16 lives | 8 (poor only) | T and w_I lines rest on 8 lives |
| test worlds | 8 | 4 (10820–10821 × poor/rich) | every gate CI is wide (t 2.353 on 3 df) |
| L∞ warm-up | 4 lives planned | 1 life of 2,400 steps | L∞ may still undershoot a true self-limit |
| hyper-tables | AV2's | off | the leaf is QMDP |
| members | 10 | 5 kept; tables for ≤ 3 | low-weight members plan by the top table |

---

## 11. Post-hoc changes, all listed

| id | when | what | why | effect on results |
|---|---|---|---|---|
| p1 | 05:24:45Z, after the code hash, **before any fit or test life** | likelihood floor 1e-9 in `LMember.update` (aw1_mind ab574eba…) | pre-life seed 615 crashed: for member (64, 1), 1 − Pw − Ph = −2.8e-17 after the absence multiplier capped Pw at 1 − Ph | the pre-life was rerun from scratch; no result had been seen |
| p2 | between the code hash and p1 | two debug scripts (dbg.py, dbg2.py) on seed 615 | to find p1 | ~8 min of runs; no gate seed touched |
| p3 | 06:15Z | the test pass restarted from 2 to 4 processes when AW2's runs went idle | wall time | no result lost or rerun (resumable pickle) |
| p4 | after the fit, before the test finished | ana_test.py written (2abdea52…, hashed after it ran) | the analysis script was not in the prereg's hash | its margins are the prereg's, verbatim; it was run once |
| p5 | before the prereg | the 3 smoke lives used AV2's prior as a stand-in | the room prior did not exist yet | timing only; dev seeds |

There was no change to the setting, the margins, the seeds or the analysis after any test result was seen.

---

## 12. Interface to AW2

**What AW1 exports** (in /tmp/claude-0/aw1/; copy, do not edit):
- `aw1_mind.Mind(world, prior, cfg, seed)`: the one-operator mind on AV2's members. `cfg['gamma']`, `cfg['T']` and `cfg['wI']` are read by every arm, the oracles included. `lag` and `absent` are flags (the FIX arm is both off).
- `aw1_mind.LMember`: AV2's Member plus `Nlag` and `lam()`, which return (λ_w, λ_h) per regime. `smooth_commit` routes lag steps to `Nlag`.
- `Mind.freeze(world)`: **L∞ for any design that keeps AV2's member interface**. Warm it up with `aw1_sim.life(..., stream=1, keep_mind=True)`, then pass the mind back with arm 'Linf'.
- `aw1_mind.OracleB`, `GenHim`, `solve_B`: the generative oracle on (phase, lag bit), with B's law checked against the world (check_B.py).
- `aw1_world.World(kind, seed, rich, g=..., stream=...)`: AV1's room world with a partner override and a second stream. `gen(t)` gives B its law.
- aw1_prior.pkl: the **room-world** prior, with lag counts.

**What AW2's results mean here:**
- **AW2's gone regime and return hazard.** A lag carry-over is a one-step "return". My `Nlag` context keeps the two apart only if the bank sees lag steps as their own context. Reading AW2's §12: the bank should be fitted on steps that `LMember` does not route to `Nlag`.
- **AW2's guard-exposure gate (bias ≤ 0.05) is where my model-class failure lives.** Here the bias is about −0.38 in the test worlds. A pre-life with more away (AW2's exploration) is the first thing to try. The second is an exploration bonus for away in a believed harsh phase.
- **AW2's explicit-duration members** would replace my member grid without touching the operator: `solve_tab_w` and `tree_w` need only `fwd` and the quiet transition.
- **The leaf:** AW2's leaf can be dropped into `tree_w` in place of `tabval`; the option path already carries the member's quiet transition.

**What AW2 must not take from here:** the setting. T 0.003, γ 0.99 and w_I 0.03 are MAP cells of flat posteriors, not fitted values.

---

## 13. What it can express, what it cannot; attention; cost

**At the level of attention.** Her questions about him are now:
- "when he is quiet after I called, is that his answer, late?";
- "does he cool toward me when I have been away?";
- "how far ahead does this matter?" (the fit's question). She cannot answer it from 16 lives, and in this world she does not need to.

**What she now has:**
- **"he answers late, sometimes."** λ_w ≈ 0.3–0.45 on a man whose late share is 0.30, learned per regime, and no longer mistaken for his unprompted warmth.
- **"he is cooler after my absences."** A multiplier 0.5–0.9, learned per man.
- **"I have lived with him; I know him."** L∞ is her own mind with that sentence true. That makes "what learning costs me" a measured quantity: 0.023 per step in his harmful worlds.
- **"guarding him is pointless when he is kind"**: H1 and H1w pass; GUARD passes against her own limit.

**What she still cannot express:**
1. **"If I go away now, I am safer in his harsh phase."** She never tries it, so she never learns it (away_H 0.00; B 0.50). The class can represent it, but it is never tested.
2. **"Guarding barely protects me from him."** She believes 0.46; the world says 0.84.
3. **"If I go away, he will cool."** This is a belief, not a consequence in her plan (certainty-equivalent).
4. **"His late answer can be harsh too."** The plan credits only late warmth.
5. **"This thing is mine; I keep it because it is mine."** TWIN 0.06: she keeps to be soothed.
6. **"What a return is worth."** w_I prices information, and the score has no way to value it; dropping the term leaves returns to the habit.
7. **"How far ahead I care."** γ is her body's γ̂, not something her life has taught her.
8. **"He protests my leaving."** q stays at its edge.

**Cost [aw1].**

| run | processes | wall | process time |
|---|---|---|---|
| smokes (dev 9020–9021) | 1 | ~1 min | ~1 min |
| failed pre-life (seed 615 crash) | 2 | ~5 min | ~10 min |
| debug (p2) | 1 | ~8 min | ~8 min |
| pre-life | 2 | 6 min | ~12 min |
| check_B | 1 | ~1 min | ~1 min |
| fit (112 lives) | 2 | ~45 min | 87 min (5,229 s) |
| test (88 lives) | 2 → 4 | ~10 min | 36 min (2,166 s) |
| **total** | | **~76 min** | **~2.6 process-hours** |

- That is about 16 minutes over the hour; the crash and its debug cost 13 of them.
- Planning is about 47 s per 2,400-step life (≈ 20 ms per step) with up to 3 member tables.
- L∞ costs one extra 2,400-step life per world.
