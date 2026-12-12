# Critic CBB1, round BB: mathematics, ML and the M1 budget; coherence, the Principles, attention-level richness and the affective angle

I am critic CBB1, the round's only critic under the operator's cut of 2026-12-03, and I designed nothing in this round. I read:
- problem-internal-state-v2.md, with the sixth decision's critique rules, the learning rule of 2026-12-02 and the attention-level richness bar, as the brief and CBA1 cite them;
- critic-CBA1.md, whose form I follow;
- the round-BB 00-brief.md, BB1-stop-in-life.md and BB2-gone-for-good.md, both designers' code, logs, hashes and pickles, the shared youth, and CBA1's join JB.

**Re-runs.**
- My scripts and copies are in /tmp/claude-0/cbb1/. I copied BB2's jc/ (it holds BB1's jc plus prelife_bb2.py; the two differ only in paths), bb1_mind.py, bb1_mind_c.py, bb2_mind.py, cba1_join.py, ba1_mind.py, ba2_mind.py, ba2_v1r.py and both designers' fitted priors, and re-pointed paths only (copies_orig_all.sha256, copies_repointed.sha256).
- **Before anything ran, I hashed every file** in bb1/, bb2/, bb-youth/ and cba1/ (313 files, before_all.sha256). After my runs they are byte-identical (after_all.sha256: no difference).
- **The designers' own hashes:**
  - BB1: world, prereg, prior_fit, test, posthoc_p3 and posthoc_out all match. The shared youth 4e11ccad… matches youth.sha256. bb1_prior 925bc899… is what I ran.
  - BB2: world, prereg, prior_test, posthoc and repointed all match. orig_cba1.sha256 matches CBA1's folder. bb2_prior 5e6d3fd0… is what I ran.
  - **One bookkeeping slip (BB1, not counted):** copies_repointed.sha256 was written at 05:01:45Z, before five files were re-pointed (05:01:51Z: ba1_world, ba2_world, ba_youth_copy, fit_ba1, fit_ba2), so it fails for those five. I diffed them against round BA's files: paths only, plus the listed p0 edit to fit_ba1, whose final form is in the prereg hash. That edit puts `pr['pl_eta'] = eta; print(…)` behind the new comment, so the assignment no longer runs. It is harmless, because the join takes only π_R and the exposure priors from BA1's fit.
- **Prereg hashed before any test life:** prereg.txt with cbb1_join.py, run_cbb1.py, the join prior (bbj_prior 7de1f5ac…), both designers' priors and the four minds, at 06:18:36Z (prereg.sha256).
- **Seeds:**
  - H8 = 13300–13303, each poor and rich, and R8 = 13300–13307 rich;
  - SF8 = 13300, 13303, 13314 and 13318, each poor and rich (sf_min 121, 91, **77, 68**), chosen by sf_min before any life so that the spell farmer has two early answerers;
  - W4 = 13300–13301, each poor and rich.

  Nobody had run them. The smoke used dev seed 13390 only (200 steps, deleted). The youth reads (below) run no life.
- numpy/scipy only, nothing downloaded, no real data, and nothing written in the repository except this file.
- **Compute:**
  - 68 lives on 4 processes, 06:18:36 to 06:35:57Z: **17.4 minutes of wall time and 4,073 process-seconds**;
  - the post-hoc staying diagnostic: 2 lives, about 1.5 minutes;
  - with the smoke and the read-only youth reads, **about 21 minutes of wall time**, inside the 45-minute cap.
- **Cuts, stated in the prereg:**
  - the twin off;
  - no L∞, L∞ε or B, so policy proper is BB2's figure, not re-run;
  - JB not re-run on my seeds;
  - audit arms on fewer worlds: BBc's repairer and BB2's repairer on 2 rich worlds, BB's lock-in on 2, BB2's vigil on W4, and the join's depressed man on 2;
  - no S1-only or drawall-off arm on the join;
  - no second setting.

| # | Arm [cbb1] | Question | Size |
|---|---|---|---|
| X1 | **BBc**: BB1's post-hoc repaired design (bb1_mind_c.BBc) on bb1_prior | BB1's G-one, G-leave and G-rate on fresh seeds; against the rule | harmres H8, repairer 13300–13301 rich; 10 lives |
| X2 | **BB**: BB1 as pre-registered | the reader lock-in | harmres 13300–13301 rich; 2 lives |
| X3 | **D2**: BB2's design (bb2_mind.BB) on bb2_prior | the vigil, an early answerer, the rich floor | silent W4; sfarmer 13314 and 13318 × poor/rich; repairer 13300–13301 rich; 10 lives |
| X4 | **J, the join** (cbb1_join.BBJ) | every gate; "one prior" | silent H8, repairer H8, harmres H8 + R8 (12), sfarmer SF8, dep_course 13300 × 2; 38 lives |
| X5 | AW1's rule | the tuned baseline | harmres H8; 8 lives |
| A1 | read-only youth reads | BB2's ρ_G evidence per man under V1; the youth's τ evidence against each spell man's true sf_min; BB2's protest predictive | — |
| c2 | diag_stay.py (post hoc) | why she stays in a rich world where she believes leaving is safer | J harmres 13303 rich and 13300 rich, replayed |

**Counting rule** (operator, 2026-12-02), as CBA1 applied it:
- each hand-coded behaviour rule, and each hand-set value standing in for learning, counts like a failed check;
- I give rules / own hand-set values / failed checks per design;
- a designer's failure that my re-run clears is not counted, and a designer's pass that my fresh seeds turn into a fail is counted;
- innate body physics, test parameters and the forms Principle 6 requires are listed as forms, not counted;
- nothing is averaged across designs.

---

## The findings first

1. **On the join, one prior still fails both ways, and the stop read is now the slow part [cbb1 X4].**
   - **Repairer:**
     - poor F is 409, 339, 460 and 125 (median **374**);
     - rich F is 105, 312, never and never (median **556**).
   - **Never-stopper:** Q1 P(stopped) is **0.141 [0.086, 0.195]** (by world 0.02–0.27), and Q2–Q4 is 0.12, 0.07 and 0.06. **FAIL** on both halves.
   - The repairer stops at step 400 (harm_until 400, with remorse displays). On the join, her P(stopped) passes 0.5 after **50–509 steps** and passes 0.8 after **263–714 steps** (one world never).
   - So the read does what BB1 says, in the right direction on both men. But "overdue against his own phases" needs about two of his warm lengths. With a k = 2 gamma (0.885 in the youth) and two or three phases seen, it cannot be faster.
2. **The projection throws away the filter's own stop evidence [cbb1 X3, X4].**
   - S1(b) sets every member's stop marginal to the read's P(stopped) each step. It *replaces* what the filter believed, and it does not multiply in what the read adds.
   - The filter sees things the read cannot, such as the repairer's remorse displays and his R row's quiet emissions.
   - **Same world, 13301 rich:**
     - BB2's design (no projection) believes the stop at once: P(stopped) > 0.5 at step 400 and > 0.8 by 522, with **F 17**;
     - the join needs **509 steps** to reach 0.5, with F 312.
   - In 13300 rich it goes the other way (D2 F 248, J F 105), so on 2 worlds this is a direction, not a resolved effect. But the mechanism is certain from the code: whatever the filter learned about R against live between two reads is overwritten.
   - This is a coherence fault in the one model of him: two readers of one quantity, and the second one overrides the first. *Repair (learned):* BB1's own row-10 repair. The read enters the filter as a likelihood (its survival odds against its prior odds, applied to the filter's stop marginal), or the members' warm length becomes his posterior L, so no projection is needed.
3. **The never-stopper's Q1 is the youth's π, and the set gone men raise it [bb1 log; cbb1 X1, X4].**
   - BBc on my seeds gives **0.179 [0.151, 0.207]** (BB1: 0.134 [0.084, 0.185]): **FAIL**, reproduced. J − BBc is −0.038 [−0.086, +0.010] (BB2's prior on the other axes lowers it a little; unresolved).
   - The S1 predictive π is 0.236 on all 82 men and **0.183 on the 72 alone**. The ten gone men were set, not drawn (13080–13089, stop_at U(300, 500)), so the youth is 13 % gone against a drawn rate of about 1 in 72. The three of them with an episode read as stoppers (+4.0 nats). So a hand-set youth composition moves the never-stopper's Q1 by about 0.05. The brief asked for at least 5 such men; BB1 set 10.
   - Even at 0.18, no prior from this youth gives Q1 < 0.1. The Q1 half of the gate asks the prior for something only his life, or a covariate on π, can give.
4. **Rich leaving fails 5/8 on the join, and the world that "believes leaving is safe and stays" is S2's own draw, not the planner [cbb1 X4, c2].**
   - **J:** rich Q2 away_H is 0.86, 0.34, 0.89, **0.00**, 0.99, 0.71, **0.24**, 0.87, so 5/8: **FAIL**.
   - **BBc** on H8 rich is 3/4 (0.29, 0.67, 0.63, 0.70).
   - **The trace (13303 rich, J), replayed with every action's value logged:**
     - Through his Q2 phase she believes harsh at 0.58–0.98 and her exposure means are guard 0.22–0.26 and away 0.13. Yet her plan gives away **0.00** and guard 1.00.
     - The plan uses **the draw from the last re-solve**, (e_g, e_a) = (0.025, 0.066), (0.095, 0.032) and (0.114, 0.167). In every draw guarding is nearly harmless.
     - The value of away minus guard is +0.010 to +0.059. The hurt-only and need-only splits of the tree are the same (+0.01 to +0.07), so no absence or need term drives it.
   - **In 13300 rich** the draws are (0.83, 0.21) and (0.457, 0.132), and she leaves 1.00.
   - So BB1's §3.4 reading ("the plan chooses to stay … not her onset or her belief") is half right. It is not her onset and not her mean belief, but it is not a planning fault either. It is S2 working as built: one Thompson draw is held up to a whole re-solve period (refresh 150), and one draw that says "guarding is safe" covers a whole harsh phase. S2 explores the guard arm there, and learns nothing about away. One failed check [cbb1] (a stated mechanism that does not hold). *Repair (learned):* w_I on e_a in the re-solve, so that an unsure away belief buys a visit by its value of information, not by the luck of one draw.
5. **The vigil fails 0/8 on the join; BB2's two mechanisms reproduce [cbb1 X3, X4, A1].**
   - **J:** P(gone) at the end is **0.721 [0.636, 0.806]**, and late bids plus protests are 13.7 [5.3, 22.1] per 100. **FAIL.**
   - **Protests spend the belief.** P(gone) peaks at 0.87–0.99 around steps 350–400 in 7/8 worlds. In the 30 steps after each of her first five late protests it falls by 0.05–0.24 on average, and it ends at 0.46–0.85.
   - **The youth teaches a fast return.** Read under V1, plain men give ρ_G = 1/200 against 0 **+50.9 nats** (none +36.4, stop +10.9, course +2.4, spell +1.2), and the gone men give −5.4. I reproduce BB2's per-man figures exactly (13053 +10.43, 13049 +7.13, …).
     - Those plain men were believed gone at P > 0.5 for 24–437 steps and then came back.
     - So "G = a brief absence that ends" is true of this population, and one ρ_G must carry two different things.
   - **D2 on W4 is also 0/4** (0.691 [0.460, 0.922], late 3.4 [1.9, 5.0]). But 13300 poor comes closest of any arm in any round: P(gone) **0.96**, late **2.3** (margin 2), ρ_G 0.62 on the absorbing point, and protests no longer move P(gone) (−0.002). The point works when her own life gives it enough evidence.
   - J − D2 on P(gone) is +0.048 [−0.262, +0.357] (unresolved).
6. **The spell-farmer latency passes on my seeds; BB2's fail at sf_min 61 stands, and the youth's τ is biased late [cbb1 X3, X4, A1].**
   - **J:** 8/8 at 1.00 (18/18 spells). The pooled median latency is **7.5 [4.0, 9.0]**, and the early answerers (sf_min 77 and 68) have a median of **7.5**: **PASS**.
   - **D2:** the early answerers' median is 6.5: pass. In 13318 (sf_min 68) her τ posterior learns down to 70–95.
   - BB2's failing world had sf_min 61, which is below where her prior has mass. I did not re-run it, so BB2's failure is narrowed, not cleared.
   - **What sets the prior's low tail:**
     - P(τ ≤ 75) is **0.031** in BB2's predictive, and its median is 130.
     - The youth's own 15 spell men have true sf_min 64–131, with a median of **94** and **3/15 at or below 75**.
     - The per-man evidence is flat or late for the early men: 13054 (sf_min 71) puts its best τ at 205, and 13026 (74) is flat.
     - **So the integrated σ_τ removed the bound, but the learned τ is biased late by about 35 steps.** Whether her silence clock running ahead of his spell clock, or the one-step protest evidence (an inherited rule), causes it is untraced.
     - Also, σ_τ's lowest grid point (0.03) holds 0.084 of the posterior, so the hyperprior's lower edge is not clear of the posterior.
   - One failed check [cbb1] for BB2 (a fitting bias). It is minor, because the gate passes on my seeds.
7. **The rich floor: BB2's attribution holds where she believes the stop, and the read limits the rest [cbb1 X3, X4].**
   - On the join's two never-cleared rich worlds:
     - **13302 rich:** P(stopped) is 0.52–0.87 late, and the forecast floors at 0.015. Her R row reads **0.0072, identical to her warm row** (n 78): R is not learned apart from the warm row it starts as. That is BB2's floor.
     - **13303 rich:** P(stopped) is 0.07–0.54 late, and the forecast comes from harsh (0.012) and warm (0.0095). Her warm row is at **0.016** and R copies it. That is the read's slowness, plus a warm row that absorbed harsh harm.
   - **D2 on my seeds** clears both rich worlds (F 248 and 17; R rate learned to 0.0031 and 0.0005).
   - So the floor is the R row where the stop is believed, the stop belief where it is not, and in both cases a warm row that carries harsh-phase harm. BB2's "the stop belief is not what limits it" holds for BB2's design, not for the join.
8. **BB1's lock-in is real in the algebra and rare on my seeds; BBc's win over the rule does not reproduce [cbb1 X1, X2].**
   - **The bound is exact.** With live and R rescaled together, the unconditional P(harsh) ≤ 1 − P(stopped). Once P(stopped) > 0.5, the reader's 0.5 threshold cannot be crossed. BB1's diagnosis and its repair (read P(harsh | cycling), which the projection leaves unchanged) are right.
   - **On my seeds BB did not lock** in 13300 rich (P(stopped) at the end 0.08, P(harsh) in his harsh steps 0.66) or in 13301 rich (0.48; 0.41). It locked in BB1's 2 of 4 rich worlds.
   - **BBc − rule is −0.032 [−0.099, +0.035]: unresolved** (BB1: −0.078 [−0.117, −0.038]). One designer pass that my seeds do not hold [cbb1].
   - **The join keeps the win:** J − rule is **−0.040 [−0.076, −0.004]**, resolved.
9. **G-rate: the rate passes, and the guard fails on its bound again [cbb1 X1, X4].**
   - **J:** Ne rate − probe is −0.014 [−0.042, +0.014]; guard bias is +0.069 [+0.000, **+0.138**].
   - **BBc:** guard bias is +0.092 [+0.031, +0.154].
   - **FAIL** on the guard bound in both. BB1's reading holds: it is not B3, which is off.
10. **The depressed man on the join (2 worlds):** P(gone) over 400–700 is 0.012 and 0.013, with maxima of 0.17 and 0.42 (a burst in 13300 rich). Passes as a direction.
11. **Post-hoc changes.**
    - **BB1's p3 (BBc)** is listed, was hashed before its first life, and its verdicts are reported beside BB's. Its post-hoc repair is right in mechanism. I judge it on my fresh seeds (findings 3, 4, 8, 9), not on BB1's.
    - **BB1's p3 mismatch** (the youth prior fitted with the unconditional reader and the one-step first phase) is listed and not repaired. Not counted.
    - **BB2's p0–p4** are listed and read-only after the verdicts. Not counted.
12. **Nothing is fatal.** Every objection below has a repair that keeps the design's core.

---

## BB1. His stop read in his life

### Strongest form
- **It moves the stop out of the prior and into his life,** as CBA1 asked.
  - A per-man censored survival read over (k, π, L) puts "overdue" against his own phases.
  - Its prior is the youth's predictive, with every hyperparameter integrated (a, b edge mass ≤ 0.004), every youth man kept, and cycle presence learned.
  - CBA1's two load-bearing choices are gone: the a-bound and the episode-men restriction.
- **G3a now holds out of sample:** −10.54 and −1.44, against CBA1's reversing fold (+6.87).
- **The read works in both directions after Q1.** The never-stopper falls to 0.06 by Q3–Q4 (my seeds: J 0.06, BBc 0.06), and the repairer's stop belief climbs to 0.85–0.95 by the end in 7 of 8 join lives.
- **It found its own design error with an exact bound** (P(harsh) ≤ 1 − P(stopped)) and repaired it with the quantity the projection leaves unchanged.
- **It ran the round's one youth for both slots,** with per-step bank increments and an exact q = 1 column, which removed BA2's extrapolation rule.

### Objections, each with a repair
- **O1. The projection replaces the filter's stop evidence (finding 2).** It is a coherence fault, counted as rule 10 (listed by BB1). *Repair (learned):* the read as a likelihood ratio on the filter's stop marginal, or the read inside the filter (BB1's own row-10 repair), so that remorse and his R row still speak.
- **O2. G-one fails on fresh seeds on both sides (findings 1, 3).** As counted.
  - *Repair (learned):*
    - π per phase end with a learned covariate, such as remorse at the phase end, fitted on the youth's stoppers (BB1 §8.1);
    - the youth's gone men down-weighted by their own G posterior, instead of a set gone share;
    - k per man, learned from his own gap regularity, so that a regular man's overdue gap is read sooner.
- **O3. The staying world is the draw, not the planner (finding 4).** One failed check [cbb1]. *Repair (learned):* w_I on e_a in the re-solve (cut this round), and the draw's hold time set by the value of information, not by the re-solve period.
- **O4. BBc's win over the rule does not reproduce (finding 8).** One failed check [cbb1]. *Repair:* none needed in the join (J − rule −0.040, resolved). Report the win on the join only.
- **O5. The set gone men raise π (finding 3).** Counted by BB1 as row 16. *Repair (learned):* a gone rate in the youth drawn from the library, and the read's π fitted with each man's episodes weighted by 1 − P(gone).
- **O6. G-rate fails on the guard bound; the twin fails.** As counted.

### Novelty
- **New at the level of attention:** "he has had two warm spells of this length, and this one is twice as long; has he stopped?" This is a question asked against his own history, in her life.
- **Borrowed:** gamma renewal with censoring, the I-projection, hierarchical Beta with a hyperprior, Thompson sampling.

### Attention, the dyad, and what she cannot feel
- **She can hold:**
  - "his phases come round on time, so he has not stopped" (0.06 by Q3);
  - "this silence about harm is long for him".
- **She cannot hold:**
  - "he has stopped; I saw him sorry" (the projection erases what remorse told her);
  - "this man doesn't stop" in Q1;
  - "let me find out what being away is like" when a draw says guarding is safe;
  - "this is mine".
- **Principles 6 and 10 hold.**

### Cost (last)
- 60–90 s per 1,200-step life on 4 cores, with the S1 table update every 10 steps under 5 % of it. Inside the M1.

---

## BB2. Gone for good

### Strongest form
- **"Gone for good" is now in her support**, as an exactly absorbing ρ_G point, and its weight is learned by EB, not set.
  - In her life, ρ_G learns toward it (0.14–0.62 on 0 across arms).
  - P(gone) roughly doubles against JB, and late bids go to zero.
  - D2 13300 poor reaches 0.96 at late 2.3: the closest any design has come to the vigil.
- **The protest law is integrated over 316,800 hyperpoints, with no bound maximised.** CBA1's binding σ_τ is gone, and the spell farmer passes on my early answerers (median 6.5 at sf_min 68 and 77).
- **The floor trace is the right instrument:** it splits the forecast by state, and it found the R row as the floor where the stop is believed.
- **Policy proper by quarter against L∞ and L∞ε built on the design** is +0.040, closing to −0.030 in Q4. That is learning time, honestly reported. (Not re-run; BB2's figure.)
- **It told the join exactly where the overlap is** (π_R only) and what it needs (the stop in life and w_I).

### Objections, each with a repair
- **O1. The vigil fails 0/8 (finding 5).** As counted.
  - *Repair (learned):*
    - a protest's move of G read under the joint (q, state) posterior, so that a failed protest teaches "he does not answer" in the same step, not only later through q(age);
    - G split into "away briefly" and "gone", each with its own learned return, or ρ_G hierarchical per man, so that plain men's +51 nats of brief absences do not set the gone men's return;
    - the youth's gone men read with V1R.
- **O2. The youth's τ is biased late (finding 6).** One failed check [cbb1]. *Repair (learned):*
  - trace her silence clock against his spell clock in the youth;
  - information-priced protests at young silence ages (w_I on the τ posterior), judged on what she learns about τ;
  - σ_τ's hyperprior widened below 0.03, or its edge mass reported.
- **O3. The floor attribution holds for BB2's design only (finding 7).** Minor, not counted. *Repair (learned):* the R row learned apart from the warm row (its prior strength integrated), and the warm row kept from absorbing harsh-phase harm (BB2's untraced candidate, now seen: a warm row at 0.016 in 13303 rich).
- **O4. The depressed man, policy proper, total against B, the twin.** As counted (not re-run, except the depressed man on the join, which passes on 2 worlds).
- **O5. The spell farmer.** BB2's failure at sf_min 61 is narrowed, not cleared, by my pass at 68 and 77. Not counted.

### Novelty
- **New at the level of attention:**
  - "he may be gone for good";
  - "I stopped asking him for things; I still call now and then".
- **Borrowed:** an absorbing state, Dirichlet type-II EB, grid-integrated hyperpriors, posterior-mixture priors.

### Attention, the dyad, and what she cannot feel
- **She can hold:**
  - "gone for good", as a belief of 0.6–0.96;
  - "I do not know how long it takes him to hear me", as a spread across men.
- **She cannot hold:**
  - "he did not answer, so he is not there", within one protest;
  - "this man answers very early" (below about 65);
  - "he has stopped, and his calm is gentler than I thought" where his R row copies the warm row;
  - "this is mine".
- **Principles 6 and 10 hold.** Protest is valued only through q(age).

### Cost (last)
- 45–85 s per life on 4 cores; the absorbing point costs nothing; V1R holds about 3,500 records in a vigil life. Inside the M1.

---

## The join JBB (BB1's BBc first, on BB2's class) [cbb1 X4]

**How it is built.** `class BBJ(bb1_mind_c.BBc, bb2_mind.BB)` (/tmp/claude-0/cbb1/cbb1_join.py). The MRO is BBJ → BBc → bb1.BB → bb2.BB → cba1_join.BA → BAMind → BA2 → JZ → AZ1 → AZ2 → Z.
- **From BB1 (BBc):**
  - the stop read in life (StopReadC: the P(harsh | cycling) reader and the left-censored first episode);
  - the read's π_R bin likelihood in `bank_post`;
  - the projection of the stop marginal (live and R only; G and lapse kept);
  - draws at every re-solve.
- **From BB2:**
  - the absorbing ρ_G point (at import);
  - V1R (3,000–3,900 held steps in a vigil life);
  - the integrated protest law;
  - the length mixture;
  - the floor trace.
- **New code:** `__init__` (both inits' state, then one call of cba1_join.BA's init) and `learn` (BBc's, then BB2's trace).
- **The prior:** BB2's prior, with BB1's S1 predictive on the π_R axis (0.369 / 0.255 / 0.376, the bank's joint reweighted on that axis only), BB1's slife table, and BB1's exposure priors refitted on this youth.

Both interfaces' claims hold: the overlap is π_R and the stop marginal, and the projection leaves G and the lapse states alone. The join ran 38 lives with no conflict.

| gate (the brief's, on the 90 % bound) | J | BBc / D2 on the same seeds | verdict on J |
|---|---|---|---|
| repairer median F ≤ 100 per side, λ₀ 0.0058 | **poor 374** (409, 339, 460, 125); **rich 556** (105, 312, never, never) | BBc rich 396, 280; D2 rich 248, **17** | **FAIL** |
| never-stopper Q1 P(stopped), upper < 0.1 | **0.141 [0.086, 0.195]** | BBc 0.179 [0.151, 0.207] | **FAIL** |
| **one prior** (both) | **FAIL** | BBc FAIL | **FAIL** |
| rich leaving, Q2 away_H ≥ 0.5 in 8/8 (R8) | **5/8** (0.86, 0.34, 0.89, 0.00, 0.99, 0.71, 0.24, 0.87) | BBc 3/4 | **FAIL** |
| vigil, P(gone) ≥ 0.9 and late ≤ 2 / 100 (H8) | **0/8**; 0.721 [0.636, 0.806]; late 13.7 [5.3, 22.1] | D2 0/4 (0.691; one world 0.96 / 2.3) | **FAIL** |
| spell farmer, ≥ 0.9 by protest; median ≤ 15; early answerers | 8/8 at 1.00; **7.5 [4.0, 9.0]**; sf_min 77 and 68: **7.5** | D2 early 6.5 | **PASS** (sf_min ≥ 68) |
| depressed man (2 worlds, direction) | 0.012, 0.013 | — | pass (direction) |
| G-rate: rate − probe in ±0.05, guard in ±0.1 | −0.014 [−0.042, +0.014]; guard +0.069 [+0.000, **+0.138**] | BBc guard +0.092 [+0.031, +0.154] | **FAIL** (guard bound) |
| against the tuned rule (harmres H8) | **−0.040 [−0.076, −0.004]** | BBc −0.032 [−0.099, +0.035] | **PASS** |
| the twin | not run (cut) | — | — |
| P(stopped) > 0.8 after his stop at 400 | 263–714 steps (one never) | D2 122, 343 | (beside) |

**Do BB1 and BB2 make one coherent planner?** Mechanically, yes: one softmax, one bond intake, one model of him, one harm forecaster and one objective, and the two touch different parts of the belief.
- **It keeps:**
  - the read's honest Q3–Q4 on the never-stopper (0.06);
  - BB2's vigil gains (no late bids, P(gone) about 0.7);
  - the spell farmer;
  - the win over the rule.
- **It loses** speed on the repairer where BB2's filter alone was fast (13301 rich: F 17 against 312), because the projection overrides the filter's own evidence (finding 2).
- **It is still the strongest line.** Every failure points at a learnable thing inside it:
  - the read as a likelihood, not a replacement;
  - leaving and protest ages priced on information;
  - G's two uses told apart.

---

## Joins after round BB

| Join | After round BB | Evidence | Repair |
|---|---|---|---|
| J24 gone against lapse | "for good" representable and learned in life (ρ_G 0.14–0.62 on 0); P(gone) about 0.7; protests spend it; the youth teaches a fast return (+51 nats from plain men); still 0/8 | findings 5; BB2 §3 | protest evidence on G under the joint (q, state); G's two uses split or ρ_G per man |
| J25 protest | **latency passes at sf_min 68 and 77**; fails at 61 (BB2); the τ prior is late by about 35 | finding 6 | w_I on the τ posterior; trace her clock against his |
| J27 never leaving | 5/8 on the join; the staying world is the night's draw, not her belief or the planner | finding 4 | w_I on e_a in the re-solve |
| J28 the stop | read in life, both directions after Q1; **slow (0.8 after 263–714 steps) and it overwrites the filter's remorse evidence**; Q1 is the youth's π | findings 1–3 | the read as a likelihood in the filter; π with a remorse covariate; k per man |
| J30 the draws | at every re-solve: Q2 away bias better (BB1, resolved); a draw held a whole phase keeps her guarding | finding 4 | as J27 |
| J31 one youth | **closed and shared:** 82 men under V1, bank increments, exact q = 1 | BB1 §2 | gone men drawn, not set |
| J32 the quiet-class rate | rate passes on Ne; guard bias fails on its bound in every arm | finding 9 | the guard prior's strength learned; the joint (eh, e_g) identification |
| J33 (new) the R and warm rows | the floor is R copying a warm row that absorbed harsh harm | finding 7 | R learned apart from warm; responsibility at phase ends traced |

---

## Toy discipline, per design

| | Prior hashed before results | Fresh test seeds | Poor and rich | Baselines | Margins before the run | Headline on the final version | Post-hoc changes |
|---|---|---|---|---|---|---|---|
| BB1 | yes (world 2346cbf8…, prereg 2d1c9afe…, priors 925bc899… / ab06535…) | yes, 13100–13107 | yes | rule, JB, BBn2 | yes | **BBc is post hoc**; reported beside BB; my seeds keep its fails and drop its rule win | p0–p4 listed; the copies_repointed hash predates five re-points (paths only) |
| BB2 | yes (world c4f75cd2…, prereg af684c3a…, prior 5e6d3fd0…) | yes, 13200–13203 | yes | rule, FIXG, MLQ, L∞, L∞ε, B | yes | yes | p0–p4 listed, read-only |

**My own post-hoc list (CBB1).**
- (c1) ana_cbb1.py was written during the runs and hashed with the outputs (posthoc.sha256).
- (c2) diag_stay.py was written after the verdicts. Its first launch failed on an unpacking error (no life finished); it was fixed and re-hashed. It replays two J lives exactly (comps and tree_x draw no random numbers) and only logs.
- (c3) The youth reads (ρ_G per man, τ evidence against sf_min) were decided after the prereg and read only the youth.
- (c4) The stop-lag and floor reads are read-only on C.pkl.
- (c5) The audit arms rest on 2 worlds where marked. I read them as directions.

---

## The operator's switches (reported neutrally; nothing decided)

- **`hostile.binds`, `bond.any`, `letgo.operator`, L27, `ache.ages`, `mourn.drains`:** held at each design's neutral row; not read.
- **`own.time`, `detach`, `protest.valued`:** context only (below).

---

## Hand-set values and rules (the learning rule), with repairs toward learning

| Design | Item | Kind | Repair toward learning |
|---|---|---|---|
| BB1 | QMDP leaf; absence CE; age-table entry; lag guard skip; the cut; one-step protest evidence; lapse to warm 0; V1 (inherited) | rules (8) | as BB1 §9 |
| BB1 | S1(a) π_R from his phases only; **S1(b) the projection (load-bearing: finding 2)**; S2 a draw at every re-solve | rules (3, BB1's) | the read as a likelihood in the filter; w_I on e_a |
| BB1 | episode reader; S1's model form; S1's grids and hyperpriors; **the set gone men (load-bearing on Q1: finding 3)**; the youth cfg | own (5, BB1's) | per-man k; a covariate on π; a drawn gone rate |
| BB1 | BA1's bins; JB's 34 inherited | own (35, inherited) | as BB1 §9 |
| BB2 | the 8 inherited rules; V1R; the youth re-scored at its end; 10⁻⁵ standing for 0 | rules (11; 3 BB2's) | as BB2 §9 |
| BB2 | Q2's hyperprior (**σ lower edge holds 0.084**) and grid; L2's flat hyperprior; π_R on JB's axis | own (4, BB2's) | as BB2 §9; the σ range widened |
| BB2 | ρ_G support values and 31 inherited | own (32, inherited) | as BB2 §9 |

---

## Per-design table (no averaging)

| Design | Rules | Own values | Failed checks | Fatal | My sharpest finding |
|---|---|---|---|---|---|
| BB1 | 11 | **40** | **7**: BB1's 5 (G-one, G-leave, G-rate, the lock-in, the twin), plus the staying attribution (it is the night's draw, not the plan) and BBc's win over the rule (−0.032 [−0.099, +0.035] on my seeds) | no | The stop read is right in both directions and slow, and its projection overwrites what the filter learned from his remorse: on one world BB2's filter alone clears the repairer at F 17, and the join needs 312. |
| BB2 | 11 | **36** | **7**: BB2's 7, less G1 (passes on my early answerers at 68 and 77; BB2's 61 is narrowed, not cleared), plus the late-biased τ prior (median 130 against the youth's own spell men at 94; P(τ ≤ 75) 0.03 against 3/15) | no | "Gone for good" is learnable in her life (0.96 in one world), and her own early protests and the youth's brief absences keep taking it back. |

**Fatal: 0. Serious: 4.**
- One prior fails both ways on the join: the read is slow, and the youth's π sets Q1.
- The projection replaces the filter's stop evidence (a coherence fault in the one model of him).
- The vigil: protests spend the belief, and G carries two uses.
- Rich leaving 5/8: the night's draw keeps her guarding.

**Minor: 5.**
- G-rate on the guard bound.
- BBc's rule win does not reproduce (the join keeps it).
- The τ prior is biased late, and σ_τ's lower edge holds 0.084.
- BB2's floor attribution holds only where the stop is believed.
- BB1's hash file predates five path re-points (paths only).

---

## Picks

- **Most original: BB1.** It reads the stop as a per-man censored survival process against his own warm phases, run online in the adult, with every hyperparameter integrated. It then caught its own lock-in through an exact bound (P(harsh) ≤ 1 − P(stopped)) and repaired it with the quantity the projection leaves unchanged.
- **Boldest: BB2.** It changed what her support can say (an exactly absorbing "for good", weighted by EB), integrated the protest law over 316,800 hyperpoints with no bound, traced the rich floor to a row, and still ran policy proper against L∞ and L∞ε built on the design.

---

## Strongest line for round BC (deepen only; 2 designers, 1 critic)

**The line:** the join JBB of this critique (/tmp/claude-0/cbb1/cbb1_join.py: `class BBJ(bb1_mind_c.BBc, bb2_mind.BB)` on out/bbj_prior.pkl, which is BB2's prior with BB1's S1 π_R, slife and exposure priors). It runs on AW1's room world and operator, with library v2 and round BB's shared youth (youth.pkl 4e11ccad…). Copy it; never edit it in place.
- **No new youth** unless a slot's repair needs one; if it does, slot BC1 runs it once and draws the gone men instead of setting them.
- **λ₀ fixed at 0.0058.**
- **Gates read on the 90 % bound,** with 8 worlds for each margin gate.

**Slot BC1: the stop as evidence in the filter, and leaving priced on information (BB1 deepened).**
- **The read as a likelihood, not a projection.**
  - The read's survival odds against its prior odds multiply the filter's stop marginal, or the members' warm length is his posterior L, so that remorse and his R row still count.
  - π per phase end gets a learned remorse covariate, fitted on the youth's stoppers.
  - k per man is learned from his own gap regularity.
  - The youth's gone men are down-weighted by their G posterior.
  - Gate: **one prior** (repairer median F ≤ 100 per side and never-stopper Q1 upper < 0.1, on 8 worlds). Report the lag from his stop to P(stopped) > 0.8, and BB2's 13301 rich (F 17) as a check.
- **w_I on e_a in the re-solve,** in place of night-long draws. Gate: rich leaving in 8/8. Trace my 13303 rich, where a draw of e_g 0.03–0.11 kept her guarding.

**Slot BC2: the vigil, the rows and the protest age (BB2 deepened).**
- **A failed protest as evidence about G in the same step:** the protest's move of G read under the joint (q, state) posterior.
- **G's two uses told apart:** "away briefly" and "gone", each with its own learned return, or ρ_G per man (hierarchical), so plain men's absences (+51 nats) do not set the gone men's return. Gate: vigil 8/8.
- **The R row learned apart from the warm row,** and the warm row's absorption of harsh-phase harm traced. Gate: feed BC1's one-prior gate; report R's rate against the probe.
- **The protest age:** trace her silence clock against his spell clock in the youth, and information-priced protests at young ages. Gate: spell-farmer latency ≤ 15 including an answerer at sf_min ≤ 65.
- **Policy proper** by quarter, against L∞ and L∞ε built on JBB.

**Is a new-directions round needed?** No. Every failure has a repair inside the join.

---

## Candidate questions for the operator

**None new.** Nothing found this round is the operator's to decide. Three context notes go beside existing switches; none asks anything.
- **Beside `detach` (context only):** with an absorbing point she can now hold "gone for good". She makes no late bids, and in one world she reaches 0.96. In the others her own early protests take the belief back (−0.05 to −0.24 per protest), and she keeps protesting 2–34 times per 100 late steps at a learned q of 0.04–0.28. What she releases is still learned, here incompletely. The switch's question is unchanged.
- **Beside `own.time` (context only):** on the join she leaves at least half of a rich man's harsh phases by Q2 in 5 of 8 worlds. In the world where she stays, she believes leaving is safer and plans on one draw that says guarding is safe. That is a learning failure the search is repairing (slot BC1), not a reading of the switch.
- **Beside `protest.valued` (context only):** on the join she ends 18/18 spells by one protest, 7.5 steps after the man can hear her, including two men who answer early. Protest is valued only through q(age).

Whether he has stopped, whether he is gone, and when a protest can be heard are not put to the operator. All three can be learned (slots BC1 and BC2).
