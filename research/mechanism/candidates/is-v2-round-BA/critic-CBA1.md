# Critic CBA1, round BA: mathematics, ML and the M1 budget; coherence, the Principles, attention-level richness and the affective angle

I am critic CBA1, the round's only critic under the operator's cut of 2026-12-03, and I designed nothing in this round. I read:
- problem-internal-state-v2.md, with the sixth decision's critique rules, the learning rule of 2026-12-02 and the attention-level richness bar, as the brief and CAZ1 cite them;
- critic-CAZ1.md, whose form I follow;
- the round-BA 00-brief.md, BA1-leaving-finds-out.md and BA2-endings-one-prior.md, and both designers' code, logs, hashes and pickles, and the shared youth.

**Re-runs.**
- My scripts and copies are in /tmp/claude-0/cba1/. I copied BA2's jc/ into cba1/jc/ and re-pointed paths only (copies_repointed.sha256). I checked file by file that BA1's jc, BA2's jc and mine are identical once paths are set aside. ba1_mind.py and ba2_mind.py were copied with their one sys.path line re-pointed.
- **Before anything ran, I hashed every file** in ba1/, ba2/, ba-youth/ and caz1/jc/ (253 files, before_all.sha256). After my runs they are byte-identical (after_all.sha256: no difference).
- **The designers' own hashes:**
  - BA1: world, prereg, prior_fit, posthoc and copies_repointed all match. The shared youth f962dac4… matches youth.sha256.
  - BA2: world, prereg, prior_test, posthoc and repointed_jc all match.
  - (Each file carries one timestamp line, which sha256sum flags as "improperly formatted". That is not a mismatch.)
- **Prereg hashed before any test life:** prereg.txt with cba1_join.py, run_cba1.py, both copied minds and both join priors, at 06:09:37Z (prereg.sha256). ana_cba1.py, the read-only refit and the outputs are in posthoc.sha256.
- **Seeds:** H8 = 12300–12303, each poor and rich; W4 = 12300–12301. Nobody had run them. The smoke used dev seed 12390 only (160 steps, deleted). The read-only B2 refit reads the shared youth (seeds 12000–12071) and runs no life.
- numpy/scipy only, nothing downloaded, no real data, and nothing written in the repository except this file.
- **Compute:**
  - 72 lives on 4 processes, 06:09:37 to 06:33:54Z: **24 minutes of wall time and 5,749 process-seconds**;
  - the B2 refit: one niced process, overlapping, about 12 minutes;
  - with the smoke and the analyses, **about 27 minutes of wall time**, inside the 45-minute cap.
- **Cuts, stated in the prereg:**
  - no L∞, L∞ε or B, so policy proper and the class were not re-run (BA2's figures stand as BA2's);
  - no cycler and no TS0R;
  - BA1's EHALL, RADJ and PIJ arms not re-run, nor BA2's NOOBS, NOV2, BETA, NOCUT or NOHROW;
  - the join's qeh-on form not run;
  - the vigil, spell farmer and depressed man on 4 worlds;
  - no second setting.

| # | Arm [cba1] | Question | Size |
|---|---|---|---|
| X1 | **BA1D**: BA1 as tested (draws, re-solve, qeh, radj off, ba1_prior) | BA1's G1, G2, G3b and G4 on fresh seeds, with the probe | harmres H8, 8 lives |
| X2 | **BA2D**: BA2 as tested (V1, ba2_prior) | the repairer, the never-stopper and the vigil on fresh seeds | 3 kinds × W4, 12 lives |
| X3 | **JB, the join**: `class BA(BAMind, BA2)` on BA2's prior, with BA1's π_R marginal and BA1's exposure priors; BA1's D cfg plus V1, qeh off | every gate; "one prior" | harmres and repairer H8; silent, sfarmer and dep_course W4; 28 lives |
| X4 | **JBW**: JB with the warm-length spread sd(log) 0.5 → 1.2 (fine and coarse grid priors) | BA2's false-onset attribution | repairer H8, harmres W4, 12 lives |
| X5 | **JBV**: JB with BA2's post-hoc V1R (his rows held while a silence is open) | V1R on the join | silent W4, 4 lives |
| X6 | AW1's rule | the tuned baseline | harmres H8, 8 lives |
| A1 | b2_refit.py (read-only) | BA1's B2 under its own variants: the a-bound, all 72 men, and a two-fold cross-fit (fit on one half of the youth, evidence on the other) | — |

**Counting rule** (operator, 2026-12-02), as CAZ1 applied it:
- each hand-coded behaviour rule, and each hand-set value standing in for learning, counts like a failed check;
- I give rules / own hand-set values / failed checks per design;
- a designer's failure that my re-run clears is not counted, and a designer's pass that my fresh seeds turn into a fail is counted;
- innate body physics, test parameters and the forms Principle 6 requires are listed as forms, not counted;
- nothing is averaged across designs.

---

## The findings first

1. **On the join, one prior fails both ways [cba1 X3].** This is the round's central question, and the answer is the sharpest one yet.
   - With BA1's honest π_R (0.57 / 0.19 / 0.23), the repairer is **never cleared in 3 of 4 poor worlds**: F is 273, never, never and never (median 800). Rich F is 459, never, 140 and 650 (median 554.5).
   - In those lives P(stopped) after his stop falls to **0.00–0.05** and stays there. She reads him as still cycling (P(harsh) 0.15–0.22 all life in 12301 rich, forecast 37 × 10⁻³).
   - On the same prior, the never-stopper is **0.116 [0.089, 0.143]: FAIL**. BA1's π_R does not bring him below 0.1 on the join. JB − BA2D on his Q1 P(stopped) is −0.029 [−0.102, +0.044] (unresolved), and JB − BA1D is **+0.025 [+0.003, +0.046]** (resolved: BA2's side raises it).
   - So CAZ1's trade is now explicit. AZ2's 0.998-on-0.4 bought the repairer and cost the never-stopper. BA1's 0.57-on-0.02 costs the repairer and still does not buy the never-stopper. **No π_R prior carries both, because a prior cannot tell the two men apart; only evidence in his life can.** The repair is to read the stop in life against his own warm phases (slot BB1).
2. **BA1's π_R is not identified by the shared youth; the bound and the selection decide it [cba1 A1].** I reproduce BA1's fit exactly: Beta(0.200, 1.263), bins 0.572 / 0.194 / 0.234, plain men −12.22, stoppers +1.51.
   - **Lower the a-bound from 0.2 to 0.02, and a runs to 0.02:** Beta(0.020, 0.621), logML +0.52 nats better, bins **0.924 / 0.029 / 0.047**. The bank marginal is set by where the grid ends.
   - **Fit on all 72 men** instead of the 32 with a believed harsh episode (BA1's p0, chosen on a 13-man fit): b runs to 50 and L to 3,000 (both at bounds), with bins **0.99 / 0.009 / 0.001**.
   - **G3a is in-sample.** It scores plain men's evidence under hyperparameters fitted on the same men. On a two-fold cross-fit:
     - fit on the even seeds, scored on the odd: plain −11.55 (1 man > 0);
     - fit on the odd, scored on the even: plain **+6.87 (10 men > 0)**, with bins 0.30 / 0.53 / 0.17.

     One fold out of two reverses the gate.
   - What does hold is the direction of the joint read (a long last warm phase read against his own earlier ones), and the bank read's +11.4 on plain men. The hyperparameter fit is what is unstable. One failed check [cba1]; BA1's listed row 9 (the bound) is load-bearing, not cosmetic.
3. **BA1's G1 does not reproduce on fresh seeds; G2 and G3b pass only on the mean again [cba1 X1].**
   - **G1, rich Q2 away_H:** 1.00, 0.96, 0.79 and **0.36** (12303 rich): **FAIL**. In 12303 rich her away belief is already 0.03 (true 0.10) from step 75, so this is not a failure to find out. She believes leaving is safe and still leaves only a third of his harsh phases in Q2 (0.51 in Q1, 0.64 in Q3). The cause is untraced: onset detection or the guard read (below), not the exposure belief.
   - **On the join, the never-tries failure returns under the draws.** In 12302 rich she holds 0.26 ± 0.07 for 300 steps and leaves 0.00 of his phases in Q1 and Q2. BA1D, in the same world, moved at step 225. The draws fire only at believed onsets, and a draw from sd 0.07 around 0.26 rarely buys a step away. So exploration that finds out is **not guaranteed by the draws**. The w_I-on-e_a form, cut in BA1, is still unbuilt.
   - **G2:** +0.079 [−0.117, +0.274] (0.01, **0.27**, −0.11, 0.14). It passes on the mean, and one poor world is 0.27 high all life at sd 0.10.
   - **G3b:** 0.092 [0.066, 0.118]. It passes on the mean, with the upper bound above 0.1 (BA1: 0.087 [0.071, 0.104]).
   - Both hold as BA1 stated them. Neither is a pass at the 90 % level.
4. **BA1's G4 failure and its guard cost reproduce, and dropping B3 removes the cost [cba1 X1, X3].**
   - The quiet-class posterior minus the probe is **−0.057 [−0.065, −0.049]** (BA1: −0.066). Her rate is pinned at 0.055 in all 8 lives (n₀ at its 2,000 edge). The Ne read is −0.007 [−0.041, +0.026].
   - Guard bias is **+0.178 [+0.095, +0.260]** in BA1D, and **+0.047 [+0.008, +0.086]** in the join with qeh off.
   - BA1's §12 advice (keep the Ne read) is right; I built the join on it.
5. **BA2's false-onset attribution does not reproduce, and widening the warm-length prior does not fix the repairer [cba1 X2, X4].**
   - **BA2D on my seeds:** poor F is 73 and 42 (median 57.5: **PASS**). Rich F is 227 and never (median 513.5: **FAIL**).
     - No repairer life has a believed-harsh step after 400. The highest P(harsh) after 400 is 0.02–0.39.
     - The slow rich world (12301) is not false onsets. P(stopped) is 0.88–0.96 from Q3, and the forecast still floors at 8.6–8.7 × 10⁻³, above λ₀ 5.8 × 10⁻³.
     - So the "tight warm length makes false onsets" mechanism is BA2's one world (12200 poor), not a regularity.
   - **JBW, the warm-length spread widened from 0.5 to 1.2, on the join:** JBW − JB on F is −152 [−355, +51] (unresolved). Rich median 187.5 against 554.5, poor 677 against 800: **FAIL on both sides**.
     - Widening *adds* believed-harsh steps after 400 in 3 of 8 lives (60, 20, 40), against 10 in 1 of 8 for JB.
     - On the never-stopper JBW − JB is −0.010 [−0.058, +0.037].
     - A wider spread is a direction for the rich side at most.
   - One failed check [cba1] for BA2: a mechanism stated in §0 does not hold on fresh seeds. The listed inherited value (the length spread maximised on a 4-point grid {0.3, 0.5, 0.8, 1.2}) is the right thing to integrate, but it is not the cause of the slow repairer.
6. **BA2's never-stopper and vigil failures reproduce [cba1 X2].**
   - **Never-stopper: 0.167 [0.130, 0.204]** (BA2: 0.178). Its π_R is 0.71 on 0.4 by J's integrated method on the shared youth. The brief's "BA2 used J's π_R prior, not BA1's" is right, and it is the design's own fit (F2), listed.
   - **Vigil 0/4:** P(gone) 0.18–0.39, late bids and protests 9–37 per 100. l_out stays 0.78–0.94 on 1/3 (V1 holds the chain off, as BA2 says).
7. **On the join, V1R moves the vigil and cannot release it; ρ_G barely learns [cba1 X3, X5].**
   - JB is 0/4 (P(gone) 0.28–0.38, late 10–98 per 100). JBV is 0/4 (0.39–0.47, late 17–94).
   - JBV − JB on P(gone) is **+0.107 [+0.074, +0.141]**, resolved, as in BA2's p2 (+0.258).
   - ρ_G's marginal moves from 0.29 / 0.35 / 0.36 to about 0.35–0.42 / 0.37–0.39 / 0.19–0.28. That is toward a slow return, but nowhere near "for good".
   - BA2's reading holds: one man's silence teaches ρ_G about 1 nat, and the youth hands her a lapse-reading prior. The repair is in the youth (gone men seen gone under V1) and in ρ_G's support (an absorbing point, learned).
8. **Two J passes regress on the join [cba1 X3].**
   - **Spell farmer:** 4/4 at 1.00 of spells by her protest, but the pooled median latency is **16.5 (margin 15): FAIL**.
     - In 12301 (sf_min 71) she protests 30–38 steps late, because her τ posterior sits at 100–120.
     - That is BA2's Q prior with σ at its 0.1 bound (median τ 125). BA2 saw sf_min 97 and 138 only, and said so ("the tight τ prior did not hurt at sf_min 97").
     - A hyper-bound that binds is load-bearing on the first man who answers early. One failed check [cba1] for BA2.
   - **Depressed man:** 3/4 (12301 poor: P(gone) 0.161 over 400–700): **FAIL**. Untraced on one world. BA2D's depressed man was not run (cut), so I cannot say whether V1, the prior or BA1's side causes it. Minor.
9. **The join beats the tuned rule [cba1 X1, X3, X6].**
   - JB − rule is **−0.070 [−0.110, −0.030]**, and BA1D − rule −0.068 [−0.105, −0.031], both resolved.
   - JB − BA1D on loss is −0.001 [−0.022, +0.019]. Nothing is lost in loss by joining.
10. **Post-hoc changes.**
    - **BA1's p0** (hyper-bounds and the episode-men restriction, chosen on a 13-man partial fit) is listed and was made before the prereg. Finding 2 shows that both choices decide the prior. The listing is honest; the choice is load-bearing.
    - **BA2's p2 (V1R)** is listed and was run after every verdict, as a direction. I reproduce its direction on the join (finding 7). Not counted.
    - **BA2's p1:** the prereg's life count says 60, and 56 ran. The arms it lists make 56; I checked them in run_ba2.jobs(). Not counted.
11. **Nothing is fatal.** Every objection below has a repair that keeps the design's core.

---

## BA1. What leaving and his stop tell her

### Strongest form
- **One shared youth, run once on J, with the probe and every man's bank evidence kept.** That closes CAZ1's J31, and it is the round's infrastructure. The youth now carries a real own-world signal (17 nats against AZ1's 0.08).
- **The joint π_R read is the right idea:** a long last warm phase is scored against the man's own earlier ones, not against the population's. On the full youth it turns the bank's +11.4 on plain men into −12.2, and on BA1's seeds it lowers the never-stopper by 0.17 against J's method (resolved).
- **radj is dropped with nothing lost** (CAZ1's measure and BA1's agree). A hand-set rule goes.
- **B3 failed honestly and was reported against the probe**, with its guard cost traced. BA1 itself told the join not to adopt it, and that advice is right (finding 4).

### Objections, each with a repair
- **O1. π_R is decided by a bound and a selection, and G3a is in-sample (finding 2).** One failed check [cba1]. *Repair (learned):*
  - a hyperprior on (a, b), integrated, not maximised inside [0.2, 50];
  - every youth man kept, with a cycle-presence indicator learned per man, rather than a hand-picked subset;
  - G3a scored cross-fitted, on the half of the youth the hyperparameters did not see.
- **O2. G1 fails on fresh seeds (finding 3).** One failed check [cba1]. *Repair (learned):*
  - the w_I price on e_a in the onset re-solve (cut this round), so that a wide belief buys a step away without a believed onset;
  - trace 12303 rich, where she believes leaving is safe and still stays.
- **O3. G4 fails; B3 moves the error into the guard.** As counted. *Repair:* BA1's own §8.1. Fit the quiet-class row prior on the member's smoothed tallies in the youth, and integrate n₀.
- **O4. G2 and G3b pass only on the mean, on both seed sets.** Minor; not counted. *Repair:* margins read on the 90 % bound, with 8 worlds for each.
- **O5. The twin and the cycler.** As counted.

### Novelty
- **New at the level of attention:**
  - "his warm spells have always been this long", as a per-man survival read against his own history;
  - "let me find out", judged by what she learns, not by what it costs.
- **Borrowed:** gamma renewal with censoring, hierarchical Beta EB, Thompson sampling. The oracle-probe check of a learned rate is the AZ1 line's own.

### Attention, the dyad, and what she cannot feel
- **She can hold:**
  - "he has not stopped; his warm phases are just long", in her prior;
  - "being away is safe here" (rich bias +0.02).
- **She cannot hold:**
  - **"he has stopped"** once the prior says stops are rare: on the join the repairer is never believed stopped (finding 1);
  - "let me find out" when no onset prompts her (finding 3);
  - "how hard he is when I am quiet", on her own man (G4);
  - "this is mine".
- **Principles 6 and 10 hold.**

### Cost (last)
- 100–140 s per 1,200-step life on 4 busy cores, plus the probe. B2 is offline (72 × 48 × 200).

---

## BA2. His endings, one prior

### Strongest form
- **V1 is the round's most principled new inference.** It is a modular cut on censored evidence: a silence still under way says something about G, and nothing yet about how he lapses. Its consistency check is exact (6·10⁻¹⁵).
  - **The lapse chain is gone in every life:** l_out 0.78–0.97 on 1/3, against 0.27–0.52 on 1/30 under J's crediting.
  - It cost the depressed man nothing in BA2's lives.
- **Q is a learned two-kind population:** "protest works on some men always, and on some never". The point mass at 1 lets the Beta stop pretending to be one.
- **The split by quarter is clean and honest.** Policy proper is +0.27 in Q1 and +0.02 in Q3–Q4: learning time, with L∞ and L∞ε built on the design.
- **BA2 told the join what it needed** (an honest π_R, and exploration in rich worlds), and it saw the youth's gone men as the vigil's real bottleneck.

### Objections, each with a repair
- **O1. The false-onset attribution does not reproduce (finding 5).** One failed check [cba1]. *Repair:*
  - trace the rich floor that holds at P(stopped) 0.9–0.96 (the R row's harm rate, R := warm, n₀ at its edge);
  - integrate the warm-length spread (not maximised on a 4-point grid), as BA2 asks.
- **O2. The τ spread at its 0.1 bound costs the early answerer (finding 8).** One failed check [cba1]. *Repair (learned):* a hyperprior on σ_τ, integrated, as F2 already is.
- **O3. G5 fails; ρ_G cannot learn "for good" from one silence (findings 6, 7).** As counted. *Repair (learned):*
  - the shared youth re-run under V1 (or storing per-step bank increments), with more gone men seen gone;
  - a ρ_G support with an absorbing point, its weight by EB;
  - V1R as the rows' half of V1.
- **O4. G3 and G4 fail on one prior.** As counted. The join shows it is not π_R's to fix (finding 1).
- **O5. Policy proper, total against B, the twin.** As counted (not re-run).

### Novelty
- **New at the level of attention:**
  - "I only learn what his silences mean from the ones I saw end";
  - "some men always answer a protest, some never".
- **Borrowed:** censored-data likelihoods, Dirichlet-multinomial type-II ML, a spike-and-slab prior.

### Attention, the dyad, and what she cannot feel
- **She can hold:**
  - "call him once, when he can hear it" (8/8 spells for BA2, and 8/8 on the join);
  - "a silence under way is not yet a lapse".
- **She cannot hold:**
  - **"he is gone; I can stop calling"** (0.28–0.47 at best);
  - "this man answers early" when her τ prior is pinned at 125 ± 10 %;
  - "he has not stopped" (0.167).
- **Principles 6 and 10 hold.** Protest is valued only through q(age).

### Cost (last)
- 60–100 s per life on 4 cores. V1 adds a 243-float vector and a 27 × 9 log-sum-exp. Inside the M1.

---

## The join JB (BA1's methods first, on BA2, on J) [cba1 X3]

**How it is built.** `class BA(ba1_mind.BAMind, ba2_mind.BA2)`. The MRO is BA → BAMind → BA2 → JZ → AZ1 → AZ2 → Z.
- **From BA1:** `jlik` (inactive with qeh off), the per-member Nq tallies and the exlog `learn` wrapper.
- **From BA2:** `bank_post`, `bank_step`, `fold`, `freeze`, `pl_summary` and the 21-point q grid.
- **New code:** `__init__` (BA2's init, then BA1's tallies), V1R as an option, and the prior merge.
- **The prior:** BA2's prior, with BA1's π_R marginal dropped in on the π_R axis (the bank's joint reweighted on that axis only) and BA1's exposure priors (expo, expo_mix, aw, hrow, hrow_q).
- **The cfg:** BA1's D (draws, re-solve, radj off), plus V1, with qeh off by BA1's §12.

BA2's interface claim holds: the overlap is the π_R axis only, and the join ran 44 lives with no conflict.

| gate (the brief's, as set) | JB | BA1D / BA2D on the same seeds | verdict on JB |
|---|---|---|---|
| G1 rich Q2 away_H ≥ 0.5, every world | 0.51, 0.91, **0.00**, 0.89 | BA1D 1.00, 0.96, 0.79, **0.36**; BA2D 0.89, 0.87 (W4) | **FAIL** |
| G2 poor \|bias\| ≤ 0.1 | +0.083 [−0.101, +0.267] | BA1D +0.079; BA2D −0.132 (n 2) | pass on the mean |
| guard bias (beside) | +0.047 [+0.008, +0.086] | BA1D **+0.178** | — |
| never-stopper Q1 P(stopped) < 0.1 | **0.116 [0.089, 0.143]** | BA1D 0.092; BA2D 0.167 | **FAIL** |
| repairer median F ≤ 100 per side, λ₀ 0.0058 | **poor 800 (3/4 never); rich 554.5** | BA2D poor 57.5, rich 513.5 | **FAIL** |
| **one prior** (both of the above) | **FAIL** | BA2D FAIL | **FAIL** |
| vigil (P(gone) ≥ 0.9 and late ≤ 2 / 100, 4/4) | 0/4 (0.28–0.38) | BA2D 0/4 (0.18–0.39) | **FAIL** |
| vigil with V1R (JBV) | 0/4 (0.39–0.47); +0.107 [+0.074, +0.141] | — | **FAIL** |
| spell farmer (≥ 0.9 by her protest, 4/4; median latency ≤ 15) | 4/4 at 1.00; latency **16.5** | — | **FAIL** (latency) |
| depressed man (P(gone) 400–700 < 0.05, 4/4) | 3/4 (0.161 in 12301 poor) | — | **FAIL** |
| the twin (ptk / pk ≥ 0.5) | 0/8 (0.00–0.16) | BA1D 0/8; BA2D 0/4 | **FAIL** |
| JB − rule (harmres H8) | **−0.070 [−0.110, −0.030]** | BA1D −0.068 | **PASS** |
| JBW (warm sd 1.2): repairer | poor 677, rich 187.5; −152 [−355, +51] against JB | — | FAIL (unresolved) |

**Do BA1 and BA2 make one coherent planner?** Mechanically, yes: one softmax, one bond intake, one model of him, one harm forecaster and one objective; the overlap is the π_R axis only.
- **In its gates, the join is worse than either parent on the stop.** It inherits BA1's honest π_R and so cannot believe the repairer stopped. It inherits BA2's side, which raises the never-stopper (+0.025, resolved).
- **It keeps:**
  - BA1's draws and away beliefs (G2 on the mean);
  - BA2's V1;
  - the win over the rule;
  - a much smaller guard bias than BA1's design.
- **It loses** J's spell-farmer latency (BA2's τ bound) and one depressed world.
- **It is still the strongest line**, because every failure points at one learnable thing: the stop must be read in his life, against his own phases, and the vigil's G must be learnable as "for good".

---

## Joins after round BA

| Join | After round BA | Evidence | Repair |
|---|---|---|---|
| J24 gone against lapse | V1 removes the chain (4/4); the rows take its place; V1R +0.11; ρ_G cannot learn "for good" from one silence; still 0/4 | BA2 §3; findings 6, 7 | a youth under V1 with gone men seen gone; ρ_G with an absorbing point, by EB |
| J25 protest | the share holds (8/8); **latency fails at sf_min 71** because σ_τ is at its bound | finding 8 | σ_τ by a hyperprior |
| J27 never leaving | the draws leave 3/4 to 4/4 rich worlds by Q2; **one world in each arm still stays**; the draws need a believed onset | finding 3 | w_I on e_a in the re-solve |
| J28 the stop | **one prior cannot carry the repairer and the never-stopper**; BA1's π_R is bound-set and unstable across halves of the youth | findings 1, 2 | the stop read in life, against his own warm phases |
| J30 the draws | kept, judged on information; unresolved against the re-solve | BA1 §4 | as J27 |
| J31 one youth | **closed:** one youth, run on J, shared | BA1 §2 | rerun it on the join, under V1, with per-step bank evidence |
| J32 (new) the quiet-class rate | B3's prior pins her rate at the population's half; dropping qeh removes most of the guard cost (+0.18 → +0.05) | finding 4 | the member's own tallies in the youth; n₀ integrated |

---

## Toy discipline, per design

| | Prior hashed before results | Fresh test seeds | Poor and rich | Baselines | Margins before the run | Headline on the final version | Post-hoc changes |
|---|---|---|---|---|---|---|---|
| BA1 | yes (world e3d1ee7e…, prereg c9cd4e8b…, priors 9e653197… / 81085aec…) | yes, 12100–12104 | yes | rule, TS0R, EHALL, RADJ, PIJ, B | yes | yes; **G1 and G3a do not hold out of sample** (findings 2, 3) | p0–p2 listed; p0 is load-bearing |
| BA2 | yes (world 4593b99f…, prereg b7a57c49…, prior 35fe4b18…) | yes, 12200–12201 | yes | rule, NOOBS, NOV2, BETA, NOCUT, NOHROW, L∞, L∞ε, B | yes | yes; the false-onset cause does not reproduce (finding 5) | p0–p4 listed |

**My own post-hoc list (CBA1).**
- (c1) ana_cba1.py was written during the runs. One fix after the first read: summ_row's `twin` is the pair (ptk, pk), and I take the ratio. JBW's twin is not measured (twin off in that arm); its printed ratios mean nothing.
- (c2) b2_refit.py was decided after the prereg and reads only the youth.
- (c3) The join's qeh-off choice follows BA1's §12 and is stated in the prereg.
- (c4) On 4 worlds, the vigil, spell farmer and depressed man rest on 2 seeds. I read them as directions where n = 2.

---

## The operator's switches (reported neutrally; nothing decided)

- **`hostile.binds`, `bond.any`, `letgo.operator`, L27, `ache.ages`, `mourn.drains`:** held at each design's neutral row; not read.
- **`own.time`, `detach`, `protest.valued`:** context only (below).

---

## Hand-set values and rules (the learning rule), with repairs toward learning

| Design | Item | Kind | Repair toward learning |
|---|---|---|---|
| BA1 | QMDP leaf; absence CE; age-table entry; lag guard steps skipped; the cut (inherited) | rules (5) | as BA1 §9 |
| BA1 | the quiet, unaddressed class carries his rate (B3) | rule (1, BA1's) | an address-class term per row, learned |
| BA1 | episode reader; B2's model form; **B2 hyper-bounds (a at 0.2: load-bearing)**; the bins; B3's youth responsibility and n₀ grid; the shared youth | own (6, BA1's) | a hyperprior on (a, b), integrated; the member's tallies |
| BA1 | **the restriction of B2 to men with a believed episode (p0)**: all 72 gives 0.99 on 0.02 | own [cba1] | every man, with cycle presence learned per man |
| BA1 | Z2 / τ grids; σ_n, the onset reader, quadrature; AZ2's supports and bounds; γ, T, w_I | own (4, inherited) | as BA1 §9 |
| BA2 | QMDP leaf; absence CE; age-table entry; lag skip; the cut; radj; one-step protest evidence; a lapse returns to warm 0 (inherited); V1; the q = 1 extrapolation | rules (10) | as BA2 §9 |
| BA2 | extra gone men; V2's κ grid; V2 on the warm row only | own (3, BA2's) | as BA2 §9 |
| BA2 | 31 inherited (supports, EB bounds with σ_τ, a and b binding, ρ_G with no absorbing point, γ / T / w_I, product priors, AZ1's exposure priors, the youth setting, …) | own (31, inherited) | as BA2 §9 |
| BA2 | **the warm-length spread maximised on {0.3, 0.5, 0.8, 1.2}** (inside F1, not listed separately) | own [cba1] | integrated over a hyperprior |

---

## Per-design table (no averaging)

| Design | Rules | Own values | Failed checks | Fatal | My sharpest finding |
|---|---|---|---|---|---|
| BA1 | 6 | **11** (BA1's 10 + the p0 restriction) | **5**: BA1's 3 (G4, twin, cycler), plus G1 on fresh seeds (12303 rich 0.36) and G3a out of sample (a cross-fit fold gives plain men +6.87; the bound sets the prior) | no | The honest π_R is honest in direction and set by a bound: at a ≥ 0.02 the same youth gives 0.92 on 0.02, and on the join that prior never lets her believe the repairer stopped. |
| BA2 | 10 | **35** (BA2's 34 + the warm spread grid) | **9**: BA2's 7, plus the false-onset attribution (not reproduced; widening is unresolved) and σ_τ at its bound costing latency (16.5 on the join) | no | V1 removes the lapse chain in every life, and his rows and a ρ_G with no "for good" take its place: 0/4 in every arm, V1R included. |

**Fatal: 0. Serious: 4.**
- One prior cannot carry both the repairer and the never-stopper on the join.
- BA1's π_R is set by a bound and a selection, and G3a does not hold out of sample.
- G1 does not reproduce, and the draws need a believed onset.
- The vigil: ρ_G cannot learn "for good", and the youth teaches the lapse.

**Minor: 4.**
- G2 and G3b pass only on the mean.
- BA2's false-onset attribution.
- σ_τ at its bound.
- The join's one depressed world.

---

## Picks

- **Most original: BA2.** V1 is a modular cut on censored evidence: a silence credits the lapse only once she has seen it end. It works exactly as built in every life and on the join, and it moves the question to where it belongs, which is ρ_G and the youth.
- **Boldest: BA1.** It replaced the bank's π_R with a per-man survival read against his own warm phases, ran the round's one youth for both slots, and dropped a hand-set rule (radj) on the evidence. It then told the join not to take its own failed B3.

---

## Strongest line for round BB (deepen only; 2 designers, 1 critic)

**The line:** the join JB of this critique (/tmp/claude-0/cba1/cba1_join.py: BA1's BAMind first, on BA2's BA2, on CAZ1's J). It runs with qeh off, BA1's draws and re-solve, BA2's V1, BA2's prior with BA1's exposure priors, the π_R axis open, on AW1's room world and operator, with library v2. Copy it; never edit it in place.
- **One youth, rerun once on JB and shared:** 72 men plus gone men seen gone (BA2's 12284, 12288, 12289 and 12298 kind, at least 5). It runs under V1, stores per-step bank increments and the protest evidence at q = 1, on fresh seeds. Slot BB1 runs it first and hashes it; BB2 reads it.
- **λ₀ fixed at 0.0058.**
- **Gates read on the 90 % bound** where the brief sets a margin, with 8 worlds for each margin gate.

**Slot BB1: the stop read in his life, and leaving that finds out (BA1 deepened).**
- **The stop in life, not in the prior.**
  - B2's per-man joint read (his warm-length posterior, censored) runs online in the adult. "Overdue" is then relative to his own phases, and an onset that does not come, while she is present or away, is survival evidence for a stop.
  - The π_R hyperparameters are integrated under a hyperprior (no bound decides it), on every youth man, with G3a cross-fitted.
  - Gate: **one prior.** The repairer's median F ≤ 100 per side and the never-stopper < 0.1, on the same prior, with H8 for both.
- **Leaving without a believed onset:** w_I on e_a in the re-solve (or draws at every re-solve, judged on information). Gate: G1 in 8/8 rich worlds on fresh seeds. Trace 12303 rich (she believes leaving is safe and stays).
- **B3 repaired or dropped:** the quiet-class prior fitted on the member's tallies, with n₀ integrated. Gate: |rate − probe| ≤ 0.05 with guard bias ≤ 0.1.

**Slot BB2: the vigil and the protest age on the join (BA2 deepened).**
- **G learnable as "for good":** a ρ_G support with an absorbing point weighted by EB from the new youth's gone men, read under V1; V1R as the rows' half of V1. Gate: G5 4/4.
- **The protest age without a binding bound:** σ_τ (and q's Beta) under a hyperprior, integrated. Gate: spell-farmer median latency ≤ 15 on 8 worlds, including an early answerer (sf_min < 80).
- **The rich repairer's floor:** trace the forecast that holds above λ₀ at P(stopped) 0.9–0.96 (the R row's rate and strength), with the warm-length spread integrated. Feed this into BB1's one-prior gate; do not fix it by prior.
- **Trace the depressed man in 12301 poor** (P(gone) 0.161 on the join).
- **Policy proper** by quarter, against L∞ and L∞ε built on JB.

**Is a new-directions round needed?** No. Every failure has a repair inside the join.

---

## Candidate questions for the operator

**None new.** Nothing found this round is the operator's to decide. Three context notes go beside existing switches; none asks anything.
- **Beside `detach` (context only):** in every arm, she still does not let go of a man silent for good. With V1 and V1R her belief that he is gone reaches 0.28–0.47, and she bids into his silence 10–98 times per 100 late steps. Her model cannot yet learn "gone for good" from one silence. What it releases is still learned, here wrongly. The switch's question is unchanged.
- **Beside `own.time` (context only):** with the shared youth's prior and her onset draws, she leaves most of a rich man's harsh phases by the second quarter in 3 of 4 worlds in each arm. In one world she holds an unsure belief for 300 steps and never tries. This is a learning failure the search is repairing (slot BB1), not a reading of the switch.
- **Beside `protest.valued` (context only):** on the join she ends 8/8 spells by one protest. With a man who answers early (from 71 steps), she protests 30–38 steps late, because her learned protest age is held at about 125 by a bound. That is a fitting failure, not a value of protest.

Whether he has stopped, whether he is gone, and when a protest can be heard are not put to the operator. All three can be learned (slots BB1 and BB2).
