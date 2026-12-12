# BB1. His stop read in his life: the per-man warm-length read run online in the adult, the π_R hyperparameters integrated, draws at every re-solve, and the quiet-class rate dropped, on the join JB

Designer BB1, round BB. A line, with parent JB: CBA1's join (cba1_join.BA: BA1's BAMind first, on BA2's BA2, on CAZ1's J). It takes the brief's BB1 row and CBA1's slot BB1 as the repairs it names, and it runs round BB's one shared youth.

**Binding:**
- round BB's 00-brief.md and everything it calls binding: round BA's brief, BA1-leaving-finds-out.md, BA2-endings-one-prior.md, critic-CBA1.md (its "Strongest line for round BB" and slot BB1), sections 4/5 of Reports 73–75 and the summary at the top of report.md;
- brief.md Principles 3 and 6;
- the learning-not-hand-coding rule, with its hand-set table (§9);
- the attention-level richness bar;
- the hour of runs, under the cut to the minimum of 2026-12-03.

**Figures tagged [bb1]** come from numpy/scipy scripts in /tmp/claude-0/bb1/.
- **The copy.** CBA1's folder (jc/, cba1_join.py, ba1_mind.py, ba2_mind.py, ba2_v1r.py, run_cba1.py, ana_cba1.py, join_prior.pkl) and BA1's / BA2's fit scripts were copied into bb1/ byte for byte (copies_orig.sha256). Only paths were re-pointed (copies_repointed.sha256). Library v2 is the same file (03a23c1c…). The new mind is a subclass. Nothing in /tmp/claude-0/cba1 was touched.
- **bb_world.py:** seeds and setting only; no world code.
- **bb_youth.py:** the shared youth (JB, V1) and the oracle probe.
- **bb1_mind.py:** the mind, `BB(JB)`. **bb1_mind_c.py:** the post-hoc repair `BBc(BB)` (§11, p3).
- **fit_bb1.py** (with fit_ba1.py and fit_ba2.py, via run_fits.sh) does every fit.
- **run_bb1.py** runs the test, **run_post.py** the post-hoc arm, and **ana_bb1.py** gives every verdict.
- **Logs and outputs:** log_youth.txt, out/log_fit_*.txt, log_test.txt, log_post.txt; /tmp/claude-0/bb-youth/youth.pkl; out/bb1_prior.pkl, out/jb_prior.pkl, out/T.pkl, out/P.pkl, out/ana.txt, out/ana_bbc.txt.

**Hashes, each made before the results it guards:**
- **The world** at 05:02Z (world.sha256): bb_world.py 2346cbf8…, before the first youth life.
- **The prereg** 2d1c9afe…, with bb1_mind 69602faa…, fit_bb1, fit_ba1, fit_ba2, run_bb1, ana_bb1, bb_youth and run_fits.sh, at 05:11:49Z (prereg.sha256). That was before the full-youth fit and before any test life.
- **The shared youth** (youth.sha256): youth.pkl 4e11ccad…, at 05:24:53Z, then DONE.
- **The fitted priors** bb1_prior 925bc899…, jb_prior ab06535…, at 05:28:28Z (prior_fit.sha256), before any test life.
- **The test output** T.pkl 1a0fd8b0… at 05:57:10Z (test.sha256). **The post-hoc arm's code** (posthoc_p3.sha256, 05:57:38Z) was hashed before its first life; its output P.pkl 20bad905… in posthoc_out.sha256 (06:11:09Z).

**Seeds (fresh from 13000):**
- the shared youth: 13000–13071 (72 men) and 13080–13089 (10 gone men of BA2's added kind);
- test: W8 = 13100–13103, poor and rich (harmres h 1, the never-stopper; the repairer), and R8 = 13100–13107 rich (leaving: 8 rich worlds);
- dev 13190 (smokes only, never a test figure).

I wrote no world code, so the figures test wiring and incentives, not people. Nothing was downloaded and no real data was used.

**Compute:**
- the shared youth took 21.8 minutes of wall (05:03:05–05:24:53Z) on 3 processes;
- my own runs took about 47 minutes of wall (fits 3.5 min, test 05:28:28–05:57:04Z, post-hoc arm 05:57:38–06:10:50Z), also on 3 processes;
- BB2 shared the machine (4 cores) throughout.

---

## 0. Result first

**The idea.** CBA1 showed that no prior about his stopping carries both the repairer and the never-stopper, because a prior cannot tell the two men apart; only evidence in his life can. BB1 moves the stop out of the prior and into his life:
- **S1, the stop read in his life.** BA1's per-man joint read (his warm-length posterior, censored) runs online in the adult, on her own believed episodes. "Overdue" is relative to his own earlier warm phases, and an onset that does not come is survival evidence for a stop. It is her one π_R reader, and it sets the stop marginal of her one model of him. Its prior is the youth's posterior predictive with every hyperparameter integrated, on every youth man, with cycle presence learned; the plain-men gate is cross-fitted.
- **S2, leaving without a believed onset.** Her draws of (e_g, e_a) happen at every re-solve, not only at believed onsets. Judged on information.
- **S3, the quiet-class rate dropped** in the adult (qeh off, the Ne read). Its repair (the prior fitted on the member's own tallies, n₀ integrated) is fitted and checked against the probe offline, and not adopted.

All of it runs on round BB's **one shared youth**, rerun on JB under V1: 82 men, 1,000 steps, the fine member on, with per-step bank increments and the exact protest evidence at q = 1 stored for BB2.

**Headline [bb1]** (90 % two-sided t over worlds; 8 worlds for each margin gate). BB is the design as pre-registered; BBc is BB with the reader repair found in the test (§3, §11 p3), run on the same worlds after the verdicts.

| gate | margin | BB (pre-registered) | BBc (post-hoc p3) | JB, refitted on this youth |
|---|---|---|---|---|
| **G-one: the repairer**, median F per side | ≤ 100 | poor **338.5** (77, 679, 262, 415); rich **never** (4/4) | poor **409** (92, 504, 314, 543); rich **611.5** (360, never, never, 423) | poor 744.5; rich 750 |
| **G-one: the never-stopper**, Q1 P(stopped), upper bound | < 0.1 | **0.212 [0.114, 0.311]** | **0.134 [0.084, 0.185]**; Q2–Q4 0.12, 0.06, 0.06 | 0.209 [0.165, 0.254] |
| **one prior** | both | **FAIL** | **FAIL** | FAIL |
| **G-leave**, rich Q2 away_H ≥ 0.5 | 8/8 | **5/8** (0.17, 0.81, **0.00**, 0.74, 0.89, 0.41, 0.81, 0.66) | **6/8** (0.79, 0.81, 0.91, **0.06**, 0.83, **0.17**, 0.67, 0.66) | 2/4 |
| **G-rate**, Ne rate − probe, both bounds in ±0.05 | ±0.05 | −0.007 [−0.032, +0.019] | −0.015 [−0.039, +0.009] | −0.001 [−0.025, +0.023] |
| guard bias, both bounds in ±0.1 | ±0.1 | +0.082 [+0.018, **+0.146**] | +0.104 [+0.060, **+0.149**] | +0.108 [+0.040, +0.175] |
| **G-rate** (both) | | **FAIL** (on the guard's bound) | **FAIL** (same) | FAIL |
| **G3a**, plain youth men, cross-fitted, both folds | ≤ 0 | **PASS**: −10.54 (even → odd), −1.44 (odd → even); in-sample −10.39 | (same prior) | — |
| no bound decides π_R's hyperparameters | edge mass < 0.05 | **PASS**: (a, b) edge mass ≤ 0.004 | (same prior) | — |
| against the tuned rule (harmres W8, loss) | — | +0.054 [−0.072, +0.180] | **−0.078 [−0.117, −0.038]** | −0.066 [−0.106, −0.025] |
| the twin | ptk/pk ≥ 0.5 | 0/8 | 0/8 | 0/8 |

**What this means.**
- **The stop is now read in his life, and after the first quarter it reads the two men apart.** With BBc, the never-stopper's P(stopped) falls from 0.13 in Q1 to **0.06** in Q3–Q4, where JB holds 0.08–0.11. The repairer's P(stopped) climbs to 0.67–0.94 by the end in 7 of 8 worlds. In JB it stays at 0.00–0.12 in 3 of 8.
- **The first quarter is still the prior's.** Before she has seen one of his warm phases complete, the read can only say "a phase just ended; men like him stop at 0.24 per phase end", and 0.24 is what the youth says (0.18 on the 72 alone). So Q1 fails at 0.134. The read is honest, and the margin asks the prior for something the youth does not hold.
- **The repairer improves on one side and still fails.** BBc − JB on F is −200 [−422, +23] (unresolved). Poor F is 92–543. In rich worlds the forecast floors at 0.011–0.015 even at P(stopped) 0.82–0.94, above λ₀ = 0.0058. That is BB2's floor (§12), not the read.
- **The design as pre-registered had a coherence bug, and the test found it (§3).** The reader read her unconditional P(harsh). The stop projection caps that at 1 − P(stopped). Once the read said "stopped" at above one half, no onset could ever be believed again, and the read locked itself in: in two rich never-stopper worlds she was harmed through every harsh phase (loss 0.53 and 0.70). Reading P(harsh | cycling), which the projection leaves unchanged, removes it (BBc − BB, rich: loss **−0.135 [−0.269, −0.002]**, resolved).
- **Leaving without a believed onset is helped and not guaranteed.** S2 (draws at every re-solve) gives BB − BBn2 +0.13 [−0.30, +0.56] on rich Q2 away_H, and **−0.034 [−0.068, −0.001]** on Q2 |away bias| (resolved: she learns more). In BBc's one failing world she believes harsh (0.80) and leaving fairly safe, and still stays present. That is the planner's choice, not her onset or her belief (§3).

---

## 1. What changed, exactly

The mind is `bb1_mind.BB`, a subclass of CBA1's `cba1_join.BA` (MRO BB → BA → BAMind → BA2 → JZ → AZ1 → AZ2 → Z), copied into /tmp/claude-0/bb1 with only paths re-pointed. Nothing is edited in place.

**S1, the stop read in his life** (cfg `slife`; prior `slife`).
- **The reader.** Every 10 steps she reads her own belief that he is harsh, and keeps it as a step history. Her believed episodes are runs above 0.5, with gaps under 20 steps merged. This is the youth's reader (fit_ba1.episodes), unchanged, so the prior and the adult read the same thing. In BBc (post-hoc) the belief read is P(harsh | cycling) (§3).
- **The model.** His warm phases are the gaps between episodes, plus the phase before his first onset. The gap since his last episode ended is censored, and it keeps growing whether she is present or away. His warm length is Gamma(k, mean L). Each phase end is a stop with probability π. Her posterior over (k, π, L) is
  p(k, π, L | his life) ∝ p₀(k, π, L) · Π_j f(g_j | L, k) · (1 − π)^{n_c} · [π + (1 − π) S(g_c | L, k)].
  So a long gap is read against **his own** earlier phases, and P(stopped) = E[π / (π + (1 − π) S(g_c | L, k))] under it. During an episode, or before his first one ends, P(stopped) is 0, as in the filter's own dynamics.
- **Where it enters her one model of him**, and nowhere else:
  - (a) **π_R.** The bank's own evidence is integrated flat over π_R's three points, and the read's bin likelihood (posterior bin mass over prior bin mass) takes its place. So ρ_R in her planning is the read's posterior mean, and the other four bank axes keep the bank's evidence. J's bank read, which CBA1 found puts half the plain men on "stopped", no longer touches π_R.
  - (b) **The stop marginal.** Every cycling member's belief (the fine member included) is projected each step onto the read's P(stopped): live states and R rescaled, G and lapse mass kept. This is the I-projection under that one constraint, so her harm forecast, her plan and her P(stopped) all read the same stop.
- **The prior** (fit_bb1.py, on all 82 youth men).
  - Each man's likelihood table over (k, π, L), with cycle presence c learned: a man with no believed episode is a non-cycler, or a cycler whose first onset did not come in 1,000 steps.
  - The hyperparameters are integrated on grids, none maximised:
    - (a, b) of π's Beta, under log a, log b ~ N(0, 1.5²) on [0.01, 100]²;
    - the warm-length population (median L on 25 points over 10–3,000, sd log on 12 points over 0.1–3);
    - k ∈ {1, 2, 4, 8, 16};
    - c on 10 points.
  - The adult's p₀ is the posterior predictive for a new cycler. The bank's π_R marginal is p₀'s π mass in BA1's bins [0, 0.045), [0.045, 0.2) and [0.2, 1].
  - **This removes BA1's hyper-bounds (a ≥ 0.2) and its p0 restriction to episode men, the two choices CBA1 found load-bearing.**

**S2, leaving without a believed onset** (cfg `drawall`; arm BBn2 turns it off).
- At every re-solve (every night) she draws (e_g, e_a) from her joint posterior and plans on the draw. The onset draws stay.
- Judged on information: her away belief's |bias| and sd by quarter, and rich Q2 away_H. The w_I-on-e_a form was not built (§10).

**S3, the quiet-class rate dropped** (qeh off, as in JB). In the adult, his harsh rate is read on Ne. The repair CBA1 asked for was fitted offline: a beta-binomial on each youth man's top member's own Nq tallies (the member's smoothed responsibilities), with μ and n₀ integrated (n₀ log-uniform 0.5–10⁵), cross-fitted. It reads **+0.045 [+0.029, +0.060]** against the probe on 22 youth cyclers. Its upper bound is above 0.05, so it was not adopted (§2).

**The JB comparator** is the join as CBA1 ran it (cfg D + V1, qeh off), on priors refitted on this youth: BA2's fit, joined with BA1's fit by `cba1_join.join_prior`. One change was made in my copy of fit_ba1: its protest-law fit reads the 20 interior q points, because the join never uses BA1's protest law.

**The operator** is AW1's, unchanged: one softmax against the learned habit, AY2's age table, w_I 0.03, T 0.003, γ 0.98. λ₀ is 0.0058 (fixed).

---

## 2. The shared youth, and what it taught her [bb1]

**Round BB's one youth** (bb_youth.py), run on JB under V1 (obsend), from the innate start:
- 13000–13047 with AV2's overlay, 13048–13071 with AW2's, plus 13080–13089 as gone men of BA2's added kind;
- rich = seed even, room on, 1,000 steps, fine member on, ε 0.1, γ 0.99;
- BA1's youth cfg with JB's own settings: radj off, V1 on, qeh off, draws and re-solve on.

**BA2's added kind had to be set, not drawn, on these seeds.** AW2's overlay gives one gone man on 13080–13089 (13081, stop_at 833). So each of the ten gets library draw_blind(seed) and AW2's gone branch, with stop_at drawn from U(300, 500), BA2's selected range. This was stated in bb_world.py before any youth life.

82 lives took 1,298 s of wall on 3 processes (3,832 process-s).

**What the youth stores, per man:**
- everything BA's youth stored;
- **bank_inc**: per bank step, log Z over the 243 bank points (float32, 1,000 × 243), with bank_t and bank_meta (t, act, outcome, lag step, ends-silence), so V1's closed and pending split can be replayed;
- **pl_lE21**: protest-law evidence with the exact q = 1 column;
- the full `rec` arrays, the members' Nq tallies, `eh`, `exlog` and the probe.

| quantity | round BB's youth (JB, V1, 82 men) |
|---|---|
| kinds | none 32, course 16, spell 15, gone 11 (one drawn, ten set), stop 8; a believed harsh episode in 46/82; a cycle believed in 26 |
| member prior | (1, 1) 0.71, (64, 64) 0.15, (64, 8) 0.12 |
| the gone men under V1 | P(gone) at the end 0.15–0.87 (mean after stop + 100: 0.17–0.72); every silence still open at the end |
| **S1 hyper-posterior** | (a, b) edge mass ≤ 0.004; mode a 0.25, b 1.0 (E[a] 0.33, E[b] 2.02); median warm length 353, sd log 0.87; k = 2 (0.885), 1 (0.115); cycle presence 0.70 |
| **S1 predictive π** | mean **0.236**; bank bins **0.369 / 0.255 / 0.376**. On the 72 alone: 0.183; 0.418 / 0.281 / 0.301 |
| BA1's B2 refit (JB comparator) | Beta(**0.200, bound**, 0.614), bins 0.462 / 0.168 / 0.369. J's product EM: 0.068 / 0.106 / 0.826 |
| BA2's Q (protest law) | median τ 120, **σ_τ 0.164** (off its 0.1 bound on this youth), Beta(0.2, 50) still at bounds, w₁ 0.44 |
| Z3 on Ne | warm 0.0037; harsh 0.118 (n₀ 26); R 0.0070 (n₀ 2,000, edge) |
| youth harsh read against the probe | Ne +0.060 (18 cyclers); BA1's quiet read −0.013; **S3 member-tally read, cross-fitted, +0.045 [+0.029, +0.060]** |

**π_R evidence (0.4 against 0.02) by kind, every youth man, read under S1's integrated prior [bb1].**

| kind | men (with an episode) | sum (men > 0) |
|---|---|---|
| course | 16 (6) | −12.04 (0) |
| none | 32 (20) | −0.22 (11) |
| spell | 15 (11) | −2.15 (7) |
| gone | 11 (3) | **+4.02 (3)** |
| **plain, summed** | 74 | **−10.39 (21)** |
| stop | 8 (6) | +1.67 (4) |

- **G3a holds out of sample.** Fitted on the even seeds and scored on the odd: plain −10.54, stoppers −2.01. Fitted on the odd and scored on the even: plain −1.44, stoppers +2.32. CBA1's fold that reversed (+6.87) does not reverse here, with nothing bounded and nobody left out. The odd → even fold is close to 0 (−1.44), so this is a pass and not a wide one.
- **A gone man with an episode reads as a stopper** (+4.0 over 3 men). To a survival read, "no onset ever again" is what a stop looks like. The read cannot tell gone from stopped. In the adult this is held apart by the projection (G mass is kept outside it), but in the youth's π fit the gone men push π up. Without them, π's mean is 0.18 against 0.24.
- **The never-stopper's Q1 is set here.** With π's predictive mean at 0.24, her first stop belief after any phase end is about 0.24 until his own phases speak. No honest read of this youth gives a Q1 below 0.1.

---

## 3. The traces [bb1]

**3.1 The lock-in (BB, as pre-registered).** In harmres 13100 rich, his harsh phases are 0–69, 200–269, 400–469 and so on.
- Her read found an episode at 0–69, then a second, then nothing more after step ~150. P(stopped) went 0.40 (t 110), 0.74, 0.87 and 0.92, reaching 0.98 by t 810.
- Her P(harsh) in his later harsh phases averaged **0.01–0.11** and never passed 0.042 after step 300, while he was harsh for 420 steps.
- 13102 rich is the same (one episode, then P(stopped) 0.46 → 0.94).
- **The cause is in the design, not the world.** The projection scales warm and harsh mass together, so the unconditional P(harsh) is at most 1 − P(stopped). Once P(stopped) > 0.5, the reader's threshold cannot be crossed, no onset can be believed, and the gap, and with it P(stopped), only grows.
- In those two worlds she guarded or stayed through his phases (loss 0.53 and 0.70; Q2 away_H 0.17 and 0.00).
- **The repair is the reader's own quantity: P(harsh | cycling)**, the harsh share of warm + harsh mass, which the projection leaves unchanged (BBc; §11 p3).
- **p3b**, made in the same arm: an episode under way at her first read is left-censored, with no f(g) term for the unobserved phase before it. BB scored it as a 1-step warm phase.
- After the repair: 13100 rich loss 0.21, Q2 away_H 0.79; 13102 rich loss 0.16, Q2 away_H 0.91.

**3.2 Where the never-stopper's stop belief comes from (BBc).** Q1 by world: 0.14, 0.24, 0.14, 0.02, 0.11, 0.17, 0.04, 0.21. Then, by quarter: 0.134, 0.120, **0.061, 0.061**.
- After his second completed phase, the read knows his warm length (period 200, harsh 70) and his evidence for "no stop" accumulates as (1 − π)^{n_c}.
- So the read does what CBA1 asked of it: P(stopped) falls as his own phases come round on time. JB holds 0.21, 0.15, 0.08 and 0.11.

**3.3 The rich repairer floor (BBc).**

| world | P(stopped) 500–700 | P(stopped) at end | hq mean 500–700 | hq min after 400 | F |
|---|---|---|---|---|---|
| 13100 rich | 0.44 | 0.82 | 0.0115 | 0.0012 | 360 |
| 13101 rich | 0.22 | 0.73 | 0.0258 | 0.0099 | never |
| 13102 rich | **0.82** | 0.94 | **0.0150** | 0.0111 | never |
| 13103 rich | 0.31 | 0.94 | 0.0109 | 0.0011 | 423 |

- In 13102 rich she believes him stopped at 0.82 through 500–700, and the forecast never drops below 0.011, twice λ₀.
- This is CBA1's "floor at P(stopped) 0.9–0.96". I hand it to BB2 (slot: trace the forecast that stays above λ₀), and do not fix it by prior.

**3.4 She believes leaving is safe and stays (BBc 13103 rich).**
- True e_a is 0.175 (her end belief +0.17 high) and e_g 0.275 (her belief 0.384).
- In his phase 400–469 she believes harsh at 0.80 and stopped at 0.03, and she is away 0.06, guarding 0.40, and present otherwise 0.54. In 600–669 she leaves 0.80.
- So it is neither onset detection nor her belief: the plan chooses to stay present through a believed harsh phase in Q2, with an away belief that is too high but still below her guard belief.
- 13105 rich (0.17) is different. Her away belief is +0.11 to +0.19 high, so she does not believe leaving is safe.
- Context beside `own.time` only (§7).

---

## 4. The gates [bb1]

As in the headline. Every margin gate reads 8 worlds, on the 90 % bound where a margin is set.

| gate | BB | BBc | verdict |
|---|---|---|---|
| G-one (repairer median F ≤ 100 per side, AND never-stopper Q1 upper < 0.1) | poor 338.5, rich never; 0.212 [0.114, 0.311] | poor 409, rich 611.5; 0.134 [0.084, 0.185] | **FAIL** (both, both arms) |
| G-leave (8/8 rich Q2 away_H ≥ 0.5) | 5/8 | 6/8 | **FAIL** |
| G-rate (rate − probe in ±0.05 AND guard bias in ±0.1, both bounds) | rate passes; guard upper +0.146 | rate passes; guard upper +0.149 | **FAIL** (on the guard) |
| G3a cross-fitted (both folds ≤ 0) | −10.54, −1.44 | — | **PASS** |
| hyper-bounds (edge mass < 0.05) | ≤ 0.004 | — | **PASS** |

**Information (S2, judged on what she learns).** BB − BBn2 on the 8 rich worlds:
- Q2 |away bias|: **−0.034 [−0.068, −0.001]**, resolved;
- Q2 sd: −0.007 [−0.028, +0.014];
- Q2 away_H: +0.13 [−0.30, +0.56];
- loss: +0.083 [−0.045, +0.211] (the lock-in worlds are inside BB).

Poor-world away bias at Q2 is −0.067 [−0.279, +0.144] (BB) and −0.067 [−0.344, +0.209] (BBc). Rich end bias is +0.10 in every arm.

---

## 5. The split: cut

The regret split against L∞, L∞ε and B was not run (§10). BB2 runs policy proper on JB by quarter.

---

## 6. Learned against fixed (test seeds, W8 unless marked)

| learned | against | loss | the stop | leaving / information |
|---|---|---|---|---|
| S1 + S2 (BB) | JB (fixed π_R prior + J's bank read; onset draws) | harmres +0.120 [−0.007, +0.247]; repairer −0.005 [−0.037, +0.026] | F −100 [−326, +126]; Q1 P(stopped) +0.003 [−0.116, +0.122] | — |
| S1 + S2 (BBc) | JB | harmres −0.012 [−0.031, +0.008]; **repairer −0.033 [−0.060, −0.007]** | F −200 [−422, +23]; Q1 −0.075 [−0.156, +0.006]; Q3–Q4 0.06 against 0.08–0.11 | rich Q2 6/8 against 2/4 |
| S2 (draws at every re-solve) | BBn2 (onset draws only), R8 | +0.083 [−0.045, +0.211] | — | **Q2 \|bias\| −0.034 [−0.068, −0.001]**; away_H +0.13 [−0.30, +0.56] |
| the reader repair (BBc) | BB, R8 | **−0.135 [−0.269, −0.002]** | — | away_H +0.05 [−0.29, +0.39] |
| S1's integrated hyperprior | BA1's bound-set fit (JB's π_R) | (as BB − JB) | π_R bins 0.37 / 0.26 / 0.38 against 0.46 / 0.17 / 0.37 | — |
| the whole design | AW1's tuned rule (harmres W8) | BB +0.054 [−0.072, +0.180]; **BBc −0.078 [−0.117, −0.038]** | — | — |

- **S1 is resolved only on the repairer's loss (BBc − JB).** Its stop-belief effects are in the expected direction on both men and unresolved on 8 worlds.
- **S2 is resolved on information** and not on leaving.

---

## 7. The switches (neutral row; nothing decided)

The neutral row is the parents': ledger on, q gate on, `letgo.operator` neutral, soothing on, L27 off, `detach` off, and protest valued only through q_G at its KL price. Nothing here decides `hostile.binds` (under either scope of soothing, or the clause on need his harm caused), `bond.any`, `detach`, `letgo.operator`, L27, `protest.valued`, `own.time`, `ache.ages`, `mourn.drains` or any other switch.

**Context only, beside `own.time`, from the neutral row.** With draws at every re-solve and the reader repaired, she leaves at least half of a rich man's harsh phases by Q2 in 6 of 8 fresh worlds. In one more she leaves 0.80 by Q4. In one world (13103 rich) she believes him harsh, believes leaving is the safer exposure, and still stays present through a Q2 phase. That is her plan's choice under the neutral row, reported, not read as a value of her time.

**Context only, beside `detach`.** The stop read cannot tell gone from stopped (§2). The projection keeps her G mass out of it, so the read does not release a gone man. That remains BB2's ρ_G.

---

## 8. Plain failures

1. **G-one fails on both sides of one prior.**
   - The never-stopper's Q1 (0.134 in BBc) is the youth's π predictive (0.24) before his phases speak.
   - The rich repairer floors at a forecast of 0.011–0.015 with P(stopped) up to 0.82–0.94.
   - *Repairs (learned):*
     - **π_R per phase end conditioned on what precedes it**, so that a remorse display or a change in his harsh phases moves π (the repairer shows remorse; the never-stopper does not). This is a learned covariate on π, fitted on the youth's stoppers.
     - **The gone men's π evidence removed by the read's own G posterior**, with each youth man's episodes weighted by 1 − P(gone), so the gone kind stops inflating π.
     - The floor is BB2's trace.
2. **G-leave 6/8** (BBc). One world stays present through a believed harsh phase. One holds an away belief 0.11–0.19 too high.
   - *Repair (learned):* the w_I price on e_a in the re-solve (cut, §10), so that a high-but-unsure away belief buys a step away. Trace the plan's value of presence in 13103 rich Q2.
3. **G-rate fails on the guard's bound** (+0.104 [+0.060, +0.149] in BBc; JB +0.108 [+0.040, +0.175]). The rate itself passes. B3 is not the cause, since it is off.
   - *Repair:* the joint (eh, e_g) posterior's identification; the guard prior's strength (F3 guard 2.0, mean 0.354 against 0.303 true) is too weak to hold its mean, and its mean is high.
4. **The reader lock-in in the pre-registered design** (§3.1): a design error, caught by the test, repaired post hoc (p3) and listed.
5. **The twin: 0/8**, as in every round since AV1.

**Listed, not counted:**
- S3's offline repair reads +0.045 [+0.029, +0.060] (upper above 0.05). Not adopted; S3 stays dropped.
- G3a's odd → even fold passes narrowly (−1.44).
- BBc is post hoc: its gates are reported beside BB's, not in place of them.
- The split was cut.

**Count: 5 failed checks** (items 1–5).

---

## 9. Hand-set table (the learning rule)

| # | item | kind | value | could it be learned, and how |
|---|---|---|---|---|
| 1 | QMDP leaf | **rule** (inherited) | — | a belief-space leaf where a value-of-information test resolves |
| 2 | absence certainty-equivalent in the plan | **rule** (inherited, AW1) | — | the absence share as a table coordinate |
| 3 | age-table entry at block 0, leaf at age + 2 | **rule** (inherited, AY2) | — | entry from her silence-clock distribution |
| 4 | lag-context guard steps skipped in the tallies | **rule** (inherited, AY1) | — | tally them against the lag row |
| 5 | the cut: an away outcome carries no likelihood about his state | **rule** (inherited, AZ1) | — | the joint posterior over (his state, e_a) inside the filter |
| 6 | one-step protest evidence | **rule** (inherited, AZ2) | — | as BA2 §9 |
| 7 | a lapse returns to warm 0 | **rule** (inherited, AZ2) | — | as BA2 §9 |
| 8 | V1: a silence credits the lapse axes only once it ends | **rule** (inherited, BA2) | — | as BA2 §9 |
| 9 | **S1(a): π_R read only from his phases** (the bank's own π evidence integrated flat) | **rule** (mine) | — | a learned mixing weight between the two π reads, fitted by the youth's predictive score |
| 10 | **S1(b): the stop marginal projected onto the read** each step | **rule** (mine) | — | the read inside the filter: the members' warm length as his posterior L, so no projection is needed |
| 11 | **S2: a draw at every re-solve** (at night) | **rule** (mine) | — | the w_I price on e_a, so the draw rate is a value of information |
| — | ~~q = 1 extrapolation~~ (the youth now stores q = 1 exactly) | **removed** | — | — |
| — | ~~B3, the quiet unaddressed class~~ (qeh off) | **removed** (S3 dropped) | — | — |
| — | ~~radj~~ | removed (BA1) | — | — |
| 12 | **the episode reader, now in the adult** | own (mine) | P(harsh [\| cycling]) > 0.5, every 10 steps, gaps < 20 merged | the ED member's believed phase boundaries with their uncertainty |
| 13 | **S1's model form** | own (mine) | Gamma warm length, a stop only at a phase end, π independent of L, one L per man | a mixture over length laws by EB; π with covariates (§8.1) |
| 14 | **S1's grids and hyperpriors** | own (mine) | π 200 points; L 48 on [10, 3,000]; k ∈ {1, 2, 4, 8, 16}; log a, log b ~ N(0, 1.5²) on [0.01, 100]²; median L 25 points, sd log 12 points on [0.1, 3]; c 10 points | the hyperprior's scale by its own EB; edge mass reported (≤ 0.004) |
| 15 | BA1's bins onto the bank's three π_R points | own (inherited, BA1) | 0.045, 0.2 | a continuous π_R in the bank |
| 16 | **the youth's added gone men** | own (mine; the brief's) | 10 men, stop_at U(300, 500) | a gone rate in the youth's population, drawn |
| 17 | **the youth cfg** | own (mine; the brief's) | 82 men, 1,000 steps, ε 0.1, w_I 0.1, BA1's YCFG with radj off and V1 on | youth exploration as a learned rate |
| 18 | JB's inherited values | own (inherited) | 34: BA2's 35 as CBA1 counted them (supports, EB bounds with Beta(0.2, 50) binding, ρ_G with no absorbing point, γ / T / w_I, product priors, AZ1's exposure priors, the warm-spread grid, V2's κ grid, …), less its extra-gone-men item (now row 16) | as BA2 §9 and BB2's slot |
| 19 | λ₀ | test parameter (brief) | 0.0058 | — |
| 20 | the oracle probe | oracle | her quiet and present, 1,000 / 1,200 steps | — |
| 21 | margins | test | 100; 0.1; 0.5 in 8/8; 0.05; 0.1; 0 | — |

**Removed from the parents' tables:**
- BA1's B2 hyper-bounds (a at 0.2, load-bearing) and the p0 restriction to episode men (now every man, with cycle presence learned);
- B3's youth responsibility and n₀ grid (B3 dropped);
- the q = 1 extrapolation.

**Count: rules 11** (8 inherited, 3 mine). **Own values 40** (mine 5: rows 12, 13, 14, 16, 17; inherited 35: row 15 and the 34 of row 18). λ₀, the probe and the margins are listed, not counted. **Failed checks 5.**

---

## 10. Cuts for the hour (made up front, in the prereg)

| cut | asked | done | effect |
|---|---|---|---|
| regret split (L∞, L∞ε, B) | standing | **not run** (BB2 runs policy proper on JB) | no split figures here |
| w_I on e_a in the re-solve | one of the brief's two forms | **not built**; draws at every re-solve instead | S2 judged on information only |
| an S1-only arm | — | **not run** | BB − JB confounds S1 with S2 on the repairer and the never-stopper; S2 is isolated on leaving by BBn2 |
| JB on rich 13104–13107 | — | **not run** | JB's G-leave is on 4 rich worlds |
| sfarmer, silent, dep_course | — | BB2's | — |

Nothing pre-registered was cut after the prereg: all 52 lives finished by 05:57:04Z. The post-hoc arm (20 lives) ran inside the hour.

---

## 11. Post-hoc changes, all listed

| id | when | what | evidence seen before it | effect |
|---|---|---|---|---|
| p0 | before the prereg (05:08–05:10Z) | fit_ba1's protest-law fit reads the 20 interior q points (a shape mismatch with the 21-point lE; that fit is unused by the join); fit_bb1's hyper() loops over the length population to fit in memory | a dev fit on the first 20 youth men (out/devfit, wiring only) | none on any prior the join uses |
| p1 | before the prereg | the smoke (dev 13190, 200 steps, on the dev fit); output deleted | wiring only | none |
| p2 | after the test, read-only | the merged-pickle relabel for BBc's verdicts (out/M_bbc.pkl: BBc as "BB", BB's rich lives as "BBn2") so ana_bb1 reads it unchanged | — | in ana_bbc.txt, "BB − BBn2" means BBc − BB |
| **p3** | **after the first 17 BB lives (code 05:42Z; final wrapper fix and hash 05:57:38Z), before the main verdicts** | **BBc: the reader reads P(harsh \| cycling)** (p3a) **and left-censors an episode under way at her first read** (p3b). Run on the same 20 worlds as BB (run_post.py); a first launch failed on a recursion bug in the wrapper (no life ran) and was relaunched at 05:57:38Z | the lock-in trace in 13100 and 13102 rich (§3.1) | BBc's figures stand beside BB's; the pre-registered verdicts are BB's |
| p4 | after the test, read-only | the per-phase traces of §3.1, §3.3 and §3.4 | the test results | no number changed |

The youth prior was fitted with the unconditional reader and the 1-step first phase. BBc reads the conditional one, with left-censoring. That mismatch is listed, not repaired.

Nothing in the mind as pre-registered, the priors, the margins, the seeds or the arms changed after any test life.

---

## 12. Interface to BB2

**The shared youth** is at /tmp/claude-0/bb-youth/youth.pkl (sha256 4e11ccad…), with DONE written at 05:24:53Z.
- It is a list of 82 dicts, sorted by seed:
  - 72 men on 13000–13071;
  - **11 gone men**: 13058 (drawn, stop_at 316), and 13080–13089 (set, stop_at 304–479, `pop` 'aw2x').
- **The fields are everything BA's youth had, plus:**
  - `bank_inc`: 1,000 × 243 float32, log Z per bank step over the 243 bank points, in AZ2's axis order (π_R, ρ_G, g_in, l_in, l_out). Rows align with `bank_t`, and with `bank_meta` (t, act, outcome, lag step, ends-silence). V1's closed and pending split is replayable from these.
  - `nclose`, `pend_end`, `sil_end` (every gone man's silence is still open at 1,000);
  - `pl_lE21`: protest evidence, τ × 21, with the **exact** q = 1 column; and `w1_post`;
  - `rec` with every life array; `Nq` per member; `eh`; `exlog`; `probe`.
- Under V1 in the youth, the gone men's P(gone) at the end is 0.15–0.87.
- **On this youth BA2's Q fit leaves σ_τ at 0.164, off its 0.1 bound.** The Beta's (0.2, 50) still binds.

**For BB2's floor trace.** With the stop read in life (BBc), the rich repairer reaches P(stopped) 0.82 over 500–700 in 13102 rich, and the forecast stays at 0.011–0.015 (λ₀ 0.0058). In 13101 rich it holds 0.026 at P(stopped) 0.22–0.73. Poor sides clear at F 92–543. So **the one-prior gate on the rich side now waits on the floor, not on the stop belief.** If BB2's floor repair is a forecast change, my class takes it unchanged: BBc's projection sets only the stop marginal.

**If BB2 builds on my class, take BBc (bb1_mind_c.BBc), not BB.** BB's reader locks in (§3.1). BBc beats the tuned rule (−0.078, resolved) and JB on the repairer's loss (−0.033, resolved).

**The read cannot tell gone from stopped.** In the adult, G mass is kept outside the projection, so the vigil is still BB2's ρ_G. In the youth fit, gone men with an episode push π up (+4.0 over 3 men). BB2's "gone for good" posterior per youth man would let me down-weight them (§8.1).

---

## 13. What she can express, what she cannot; attention; cost

**At the level of attention, her new questions are:**
- **"He has had two warm spells of this length; this one is twice as long. Has he stopped?"** The question is asked against his own history, and it is answered more strongly the longer his silence about harm runs. With the repaired reader, the repairer's stop belief climbs to 0.67–0.94, and the never-stopper's falls to 0.06 once his phases come round on time.
- **"Let me find out, even without a sign."** Draws at every re-solve make her away belief more accurate by Q2 (resolved), and she tries leaving in 6 of 8 rich worlds by Q2.

**What she now has:**
- one π_R reader, his own phases, with no bound deciding its prior;
- a plain-men gate that holds out of sample;
- a stop belief that moves in his life in both directions;
- the join's win over the tuned rule, kept (BBc).

**What she still cannot express:**
1. **"He has stopped, so I am safe now"** in a rich world: her forecast floors above λ₀ at a stop belief of 0.8–0.9 (BB2's).
2. **"This man doesn't stop"** in his first quarter: before his phases speak, she holds the youth's 0.24.
3. **"I know he is harsh, and leaving is safer, so I go"** in one world in eight.
4. **"Stopped is not gone":** the read cannot tell them apart; the filter's G does.
5. **"This is mine":** the twin fails.

**Cost [bb1].**

| run | processes | wall | process time |
|---|---|---|---|
| shared youth (82 lives × 1,000 steps) + probes | 3 | 21.8 min (05:03:05–05:24:53) | 64 min (3,832 s) |
| dev fit and smoke (dev seed) | 1–3 | ~1.5 min | ~2 min |
| fits (fit_ba1, fit_ba2, fit_bb1) | 1–2 | 3.5 min | 3.6 min |
| test (52 lives: 44 mind lives of 1,200 steps, 8 rule) | 3 | 28.6 min (05:28:28–05:57:04) | ~84 min |
| post-hoc BBc (20 lives) | 3 | 13.2 min (05:57:38–06:10:50) | ~38 min |
| **total** | | **69 min of wall**, of which my own runs (beyond the youth) took **about 47 min** | **about 3.2 process-hours** |

- A 1,200-step life takes 82–158 s with BB2 on the machine.
- S1 adds a (5 × 200 × 48) table update every 10 steps and a per-step projection of the members' beliefs: under 5 % of a life.
- The S1 fit integrates 300 length populations × 5 shapes × 441 Beta hyperparameters × 10 cycle presences over 82 men in under a minute.
- **Far inside the M1.**
