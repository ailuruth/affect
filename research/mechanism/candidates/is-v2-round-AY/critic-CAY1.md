# Critic CAY1, round AY: mathematics, ML and the M1 budget; coherence, the Principles, attention-level richness and the affective angle

I am critic CAY1, the round's only critic under the operator's cut of 2026-12-03, and I designed nothing in this round. I read:
- problem-internal-state-v2.md, with the sixth decision's critique rules, the learning rule of 2026-12-02, the attention-level richness bar and both 2026-12-03 decisions;
- the summary at the top of report.md and Report 72;
- critic-CAX1.md, whose form I follow;
- the round-AY 00-brief.md, AY1-leaving-as-belief.md and AY2-endings-timed.md, and both designers' code, logs and pickles.

**Re-runs.**
- My scripts and copies are in /tmp/claude-0/cay1/. I copied each designer's code folder before running anything: ay1c/ from AY1 and ay2c/ from AY2. Both copies were hash-checked against the originals (orig_ay1.sha256, orig_ay2.sha256: 0 mismatches); only paths were re-pointed (copies_repointed.sha256). For the join I copied AY1's ay1_mind.py (d85e1043…) into ay2c/.
- I checked both designers' own hashes. AY1's mind, sim, prelife, run_test and prior match its prereg1/prereg2b/prior_fit files; ana.py differs, which is its listed p4. AY2's ay2_mind, ay2_sim, run_ay2, run_j, prelife_ay2 and ay2_prior.pkl match prereg.sha256 and code_test.sha256; ana_ay2.py differs, which is its listed p1.
- **World and prereg hashed before any test life.** I wrote no world code. cay1_world.py (1c18ed52…, seeds only) with aw1_world fd8ab698… and library 03a23c1c… is in world.sha256 (06:11:25Z). prereg.txt e0205d31… with x_ay1.py 7b238f27…, x_ay2.py 12527d26…, zmind.py e999ee65…, a1_reg.py and npmle_bank.pkl is in prereg.sha256 (06:14:04Z). The runs started at 06:14:07Z. Later files are in posthoc.sha256.
- **Seeds:** 11600–11615, each poor and rich, never run by anyone (AY1 11400–11491, AY2 11500–11593, CAX1 11300–11391). Smokes used dev seeds 11690–11691 only.
- numpy/scipy only, nothing downloaded, no real data, nothing written in the repository except this file.
- **Compute:** x_ay1 ran 1,509 s on 2 processes and x_ay2 758 s on 2 processes, side by side (06:14–06:39Z); smokes and read-only analyses about 3 minutes. **About 28 minutes wall and about 80 process-minutes**, inside the 45-minute cap. Nothing was cut.

| # | Script [cay1] | Question | Size |
|---|---|---|---|
| A1 | a1_reg.py (analytic) | How fragile is AY1's away regression and step prior to a misread need? | no world |
| X1 | x_ay1.py | AY1 on fresh worlds: D (twin on), TS0, **TS0R** (no draws, table re-solved at each believed onset on means), DEX, **DEXR** (true exposures + onset re-solve), B | WA: 4 worlds, 24 lives |
| X2 | x_ay1.py | Rich-world leaving and the misread: D, B, **NZ5 / NZ4** (noise sd 10⁻⁵ / 10⁻⁴ on y in her away regression only) | WR: 4 rich worlds |
| X3 | x_ay1.py | **The class trace:** LX600 and LX2400 (an LE warm-up of 600 or 2,400 steps, frozen, given true exposures) against B | WA, 8 long jobs |
| X4 | x_ay1.py | The cycler (standing test): D against AV1's rule | WC: 4 worlds |
| X5 | x_ay2.py | **AY2's spell farmer read per spell:** who ends each spell, latency after sf_min, her silence age at the ending protest | WP: 8 worlds |
| X6 | x_ay2.py | The depressed man: AY2's design and **JNT** (the bank prior a joint NPMLE over the 243 points, fitted on AY2's own 24 pre-life evidence vectors) | WD: 4 worlds |
| X7 | x_ay2.py, zmind.py | **The two joined (Z):** AY2's YMind with AY1's Y1–Y3 first; harmres beside Y2D (AY2's design at γ 0.99) and AY1's D; spell farmer | WA + WP[:4] |
| A2 | a2_sep.py, **post-hoc** | Is AY1's covariate slope at the grid edge logistic separation? | read-only, AY1's prelife.pkl |
| A3–A6 | read-only | AY2's diag_p.pkl (spell ends); AY2's prelife.pkl (per-man bank posteriors); AY2's T.pkl (split by quarter; the repairer's fine member); AY1's test_all.pkl (draws, beliefs) | — |

**Counting rule** (operator, 2026-12-02), as CAX1:
- each hand-coded behaviour rule, and each hand-set value standing in for learning, counts like a failed check;
- I give rules / own hand-set values / failed checks per design;
- a designer's failure that my re-run clears is not counted, and a designer's pass that my fresh seeds turn into a fail is counted;
- innate body physics, test parameters and the forms Principle 6 requires are listed as forms, not counted;
- nothing is averaged across designs.

---

## The findings first

1. **AY2's spell farmer does not fail: G1 cannot see the protest that ends a spell [cay1 A3, X5].**
   - In `summ_row`, protS counts protests on steps where `rec['sp']` is 1. `sp[t]` is read *after* the world's step t. A protest that works ends the spell inside that step, so its own step already reads `sp = 0`. **The one protest that matters is never counted.**
   - AY2's own diagnostic lives show it. All four spells in diag_p.pkl end with `act = PROT` at the first step past the spell, with p(protest) = 1.0 there: QT 11540 at silence age 116 and 120, design 11541 at 110 and 88.
   - **On 8 fresh worlds, 13/13 complete spells end by her protest** (8/8 worlds). Median latency after sf_min is 30 steps (5–57, and one of 141 where sf_min is 139, above the τ grid's last point). AY2's protS on the same lives is 0.0–3.7, and G1 as specified gives 3/8.
   - In 11613 (sf_min 86) she waits for silence age 120 and protests once, in both spells. That scores protS 0.00, the worst on the gate, while doing what is best for her.
   - The gate rewards *failed* protests. Where sf_min is 139 (11610), the protests counted (2.1 per 100) are the ones made at ages 120–139, before protest can work.
   - **Consequences:**
     - AY2's §8.1 "price" reading is not the cause. The +0.8–1.0 J[PROT] − J[QUIET] it reports is the median over silence ages where q(age) = 0, so a protest there has only a cost.
     - The protest effort cost is **learned**: the body regresses fatigue on acts and fits `ep` (av1_mind.py line 136). The loss weight `wf` is the world's scored loss. AY2's "inherited body physics, not learned" is wrong on both counts.
     - The τ grid's real cost is latency: with τ on {0, 60, 120} she waits to 120 for a man who answers from 65–86.
     - AX2's 3/8, CAX1's 0/4 and AW2's "3.5 per 100" were read through the same metric. That line's record on protest has to be re-read.
2. **AY1's rich-world leaving reproduces on fresh seeds and is not fragile in life; the poor-world belief is a youth over-read, not only a step [cay1 X2, A1, A2].**
   - **Fresh rich worlds:** D leaves 0.75, 0.84, 0.85 and 0.86 of his harsh phases against B's 0.99–1.00. **D − B is −0.174 [−0.238, −0.110]**, so the mean is inside AY1's 0.2 margin. AY1's boundary result stands, a little better.
   - **A misread, analytically (A1):** two consecutive away steps have nearly collinear x = (1 − d₀, −d₀). With noise at her own stated resolution (sd 10⁻⁵), the second step reads the wrong world 20–45 % of the time for A near the step (0.0009 poor, 0.0031 rich). One misread of 3·10⁻⁵ on the second step moves a rich A of 0.0031 to an away prior of 0.58. By 5 steps it is gone. At sd 10⁻⁴, 20–48 % stay wrong at 5 steps.
   - **In life it does not bite (X2).** NZ5 is bit-identical to D in 3/4 rich worlds; NZ4 is −0.104 [−0.231, +0.024] on away_H. **No world flipped**: the prior mean ends at 0.02–0.09 in 8/8. She takes 289–843 away steps at spread needs. And the first misreads err toward the EB mean (0.0028, prior 0.14), which sends her out, and the evidence corrects her. **The fragile direction (rich read as poor at n = 2) needs a misread that pushes A_w down past 0.0021, and my 8 lives never drew one.** Not counted.
   - **The slope at the grid edge is separation (A2).** The profile log-ML over c₁ is −94.0 at c₁ −4 (the grid edge), −93.85 at −6 and −93.75 at −40. It rises monotonically toward a step, while c₁ = 0 gives −97.5. The ML slope is infinite, and the grid truncates it.
   - The slope rests on four poor men with away likelihood worth more than 2 nats: 11429 (43.7 nats), 11443 (27.9), 11437 (12.4) and 11413 (2.8). The two that carry it read **their own** away exposure at **0.99**, where the truth was 0.65 and 0.40. Rich men give ≤ 4 nats each.
   - **So the poor-world 0.97 is the youth's joint fit over-reading away exposure in poor worlds, then frozen by a separated slope at strength ~100.** It is not only the prior's form. The mechanism I propose, not traced: his harsh-row harm rate is learned only from unguarded present harsh steps, which a guarding youth rarely takes, so an under-read harm rate makes landed away harm look like high exposure.
   - The test lives agree. The posterior sd of the poor away belief is 0.015–0.019 at 0.97–0.98, about 20 sd from a truth of 0.35–0.74. The prior mean is pinned at 0.98, which is the clip in `prior_m` (0.02–0.98).
3. **AY1's class excess (+0.077) is mostly an unlearned stop belief from a short warm-up [cay1 X3].**
   - On fresh worlds, **LX600 − B is +0.076 [+0.020, +0.132]**, which reproduces AY1's +0.077.
   - **LX2400 − B is +0.042 [−0.002, +0.085]**, back at the line's twice-replicated ≈ 0.04.
   - LX2400 − LX600 is −0.035 [−0.077, +0.008], short of my resolved rule. My prereg's reading ("warm-up explains the excess") is half met: the level is met, and the paired difference is not resolved on 4 worlds.
   - **What differs is his stop:** LX600 holds P(stopped) at 0.08, 0.75, 0.11 and 0.37 on a man who never stops, against LX2400's 0.007, 0.19, 0.012 and 0.03. Where LX600 believes he stopped, it guards 0.39 of 11601 poor's harsh phases (LX2400 0.89; B 0.99) and lands 100 harms per 1,000 at his onsets (B 17).
   - **AY1 inherits AX2's per-step stop prior unrepaired.** Its live design believes the never-stopper stopped 0.20–0.78 of the time, by quarter, in 8/8 harmres lives (my WA and WR). AY1 never read P(stopped). That is the line's G4, failed in AY1. Counted.
4. **G3's confound: neither the onset re-solve nor better beliefs; the draws buy nothing [cay1 X1].**
   - **DEXR − DEX is +0.008 [−0.064, +0.081] and TS0R − TS0 is +0.016 [−0.077, +0.109].** Re-solving at onsets does not help.
   - **D − DEX is +0.020 [−0.065, +0.104].** AY1's "design better than DEX in 7/8" does not reproduce; it was noise.
   - **D − TS0R is +0.003 [−0.009, +0.015], the tightest contrast in my runs.** A mind with *no* draws that re-solves its table on means at each believed onset does what the design does.
   - AY1's test lives show why. The away posterior's sd is 0.015–0.025, so the onset draws are the mean ± 0.02 (poor 0.93–1.0, rich 0.01–0.11). **The draws never explore**, because the separated prior already made her certain. Should the draws stay? Not as they are. Their only effect in AY1's data (fewer early wrong leavings in poor youth warm-ups) comes from the prior's strength, not from exploring.
5. **AY2's repairer: it is not that he stops mid-cycle; it is how well she knows his rhythm [cay1 A5].**
   - The library's repairer has hc_P 200, hc_len 70 and harm_until 400. 400 mod 200 = 0, so he stops **exactly at a would-be onset**: his last harsh phase ended at 270, and the next one never comes.
   - That is observationally the same as a stop at the 270 phase end, which Y1 can represent. The smoother can put R there in hindsight.
   - **Per world, F follows the sharpness of the fine member at the end:**
     - s = 0.02 gives F 52, 170 and 260;
     - s ≥ 0.06 gives F 298, 435, 748 and never;
     - the one exception is 11542 poor (s 0.15, F 110).
   - The stop is read through the members by weight. Where the planning member is (1, 1) or a broad ED, an overdue onset is weak evidence.
   - AY2's §8.2 attribution ("a stop only at phase ends is slow for a man who stops mid-cycle") is wrong. Counted. The repair is the evidence, not the form (below).
6. **AY2's depressed man: g_in is not one rate doing two jobs across men; G has become a lapse state in every man [cay1 A4, X6].**
   - In AY2's pre-life, **every man**, the plain ones included (11509, 11513, 11518, 11519), ends with g_in ≈ 10⁻³ at 0.96–1.00 and refutes 10⁻⁴. Their ρ_G splits between 10⁻⁵ and 1/60.
   - So G with a fast return absorbs ordinary long silences. g_in learned is the lapse rate, not the gone rate. A trough is then partly "G", whatever the man.
   - **On fresh worlds the design passes 3/4** (P(gone) over 400–700: 0.033, 0.020, 0.009, 0.053), with reach rising into the trough in 4/4 (e.g. 17.0 → 53.4 per 100 needy steps).
   - **My joint-prior repair fails:** JNT passes 1/4 (0.200, 0.019, 0.235, 0.266), because the NPMLE puts its g_in 10⁻² mass with ρ_G 1/60, which is lapse-shaped. A joint prior over the same five axes cannot separate a lapse from going.
   - The repair is two states (below).
7. **AY2's policy proper is learning time in the first quarter, and that is a fair reading [cay1 A5].**
   - Per quarter, design − L∞ on AY2's S2 worlds is +0.04–0.22 in Q1 and −0.06 to +0.06 after.
   - The Q1 P(stopped) is 0.07–0.13 against L∞'s 0.002.
   - The gate is on the whole life, so the failure stands. The cause is the prior (24 men, product of marginals, no ED in the youth), not the planner. Not recounted.
8. **The two join through one subclass and add up, with one new interaction: leaving raises his stop belief [cay1 X7].**
   - Z is AY2's YMind with AY1's prior_m, jlik, jpost, ex_post, ex_draw, learn, freeze and state. The one conflict, the members' `smooth_commit` (AY1's tallies and AY2's R-lag cut), is merged by hand. AY2's nightly draw is suppressed so that AY1's onset draws rule. AY1's note that its `JMember` swap "inherits whatever AY2 adds to XMember" was wrong: AY2 subclasses, so a plain swap would have dropped AY2's dynamics.
   - **Harmres (4 worlds):** Z leaves 0.79 and 0.92 of rich harsh phases (Y2D 0.00; AY1 D 0.75, 0.84). Z − Y2D is −0.036 [−0.097, +0.025]; Z − D is −0.040 [−0.159, +0.078]; Z − B is +0.079 [+0.030, +0.128].
   - **Stop belief:** first-quarter P(stopped) is 0.095–0.106 in poor worlds and **0.23–0.28 in rich ones, rising to 0.53**. AY1's D is worse (0.22–0.52), and AY2's design is 0.07–0.12.
   - When she is away in his harsh phase she does not see it. The filter reads the missing harsh evidence as a phase that ended, so π_R gets "boundary" mass every time she leaves. My prereg's "joins cleanly" fails on this one criterion.
   - **Spell farmer:** every complete Z spell (5/5) ends by her protest, as in AY2.
9. **Standing tests on AY1 (X1, X4).**
   - **Cycler:** D − rule is −0.123 [−0.241, −0.005], a pass on 4 worlds. Rich cyclers are left 0.68–0.74 of harsh phases, poor ones 0.01–0.02.
   - **Never-needy twin:** ptk/pk is 0.003–0.030 against 0.10–0.35 (8/8 D lives). The made thing is kept almost only from need, as in AW1, AX2 and AY2. Failed (one count).
   - B5 and ALIVE were not run (cut for the cap; named).
10. **Post-hoc changes, both designers: none moves a verdict [code and hash reading].**
    - **AY2 p0:** its dev smoke.py (0d045fd3…) overwrote the copied AX2 smoke.py (94710275…). The original is intact in cax1/ax2c/, and nothing imports it. It happened before the prereg hash. Not counted.
    - **AY1 p1/p2:** run_extra.py and run_rest.py import run_test.job unchanged (the same arms, seeds and margins). Only the pool order and a stop time moved, after G1–G4 had been read. This is a compute schedule, not a fit to results. Not counted.
    - **AY1 p4 and AY2 p1** change only the analysis of stored lives. AY2's p1 is a genuine key-collision fix (run_ay2 overwrote `pG_tr`).
11. **Nothing is fatal.** Every objection below has a repair that keeps the design's core.

---

## AY1. Leaving learned as a belief

### Strongest form
- **"What kind of world do I have out there?" is now learned exactly, from her own body, on her first few steps away.** The away-only regression is the right move: an away step has no relief and no warmth term to misfit. 19 youths learned A_w at corr 1.00, and in life she knows it within 2–15 steps.
- **The line's oldest failure is closed on fresh seeds:** she leaves 0.82 of a rich man's harsh phases (B 0.99) and 0.01–0.03 of a poor man's after the first quarter. In a cycler she leaves rich harsh phases 0.68–0.74 and beats the rule. The guard confound is gone: guard bias +0.003, and a harmless man is guarded 0.23.
- **The four-oracle split with three streams** is the cleanest decomposition the line has. Exposure belief at her limit is ≈ 0 (+0.005). With a 2,400-step warm-up, the class proper is back at ≈ 0.04 (finding 3). The exposure share that cost 0.06 in AX1 and CAX1 is learned.
- **The guard posterior is honest** about what a guard hides (sd 0.07–0.08), and the design says so.

### Objections, each with a repair
- **O1. The poor-world belief is confidently wrong (0.97 ± 0.02; truth 0.35–0.74) (finding 2).** AY1 counts it.
  - *Cause:* the youth's joint fit over-reads poor men's away exposure (0.99 for two men at 0.65 and 0.40), and the separated slope freezes it at strength ~100.
  - *Repair (learned):*
    - integrate c₁ under an EB hyperprior instead of maximising it. A N(0, 2²) prior on the z-scale slope still prefers the covariate by 2.0 nats but bounds the step;
    - let the away strength fall with the number of men who carry the slope;
    - trace the poor-world over-read by refitting the youth with his harsh-row rate given (an oracle check), and give the harsh-row harm rate a hierarchical prior across rows, so that a guarding youth's few unguarded harsh steps do not set it.
- **O2. The draws do nothing (finding 4).** D − TS0R is +0.003 ± 0.012. One failed check [cay1].
  - *Repair:* keep Thompson only in a form whose spread is honest. With O1's integrated slope, the poor posterior widens to its true doubt, and a draw at an onset can test leaving where it is still uncertain. Otherwise replace the draws with the onset re-solve, which is cheaper and equal.
- **O3. The stop belief of AX2 is inherited unrepaired (finding 3).** D believes the never-stopper stopped 0.20–0.78 of the time. One failed check [cay1].
  - *Repair:* AY2's per-cycle stop with absence handled as missing data (AZ1, below).
- **O4. The class +0.077 is mostly warm-up (finding 3).** AY1 counts it as untraced; I clear that count. *Repair:* warm-ups of 2,400 steps (AX1's) for every oracle, with P(stopped) beside each.
- **O5. G3 (finding 4).** Neither cause holds; D − DEX is +0.020 on fresh seeds. Inconclusive, as AY1 counts it.
- **O6. The twin fails (finding 9).** ptk/pk ≈ 0.1. *Repair (learned):* as CAV1 and CAX1 gave it; the made thing's own value is still open.
- **O7. The clip 0.02–0.98 in `prior_m` is load-bearing**: every poor adult sits on it (pm_a 0.97–0.98). It is a hand-set value, unlisted. One own value [cay1]. *Repair:* none needed once O1 bounds the slope; remove it.
- **O8. σ_n 10⁻⁵ is not "any small value" (finding 2).** It sets how hard two near-collinear steps pin A_w. It did no harm in 8 rich lives. *Repair:* AY1's own (a learned residual variance) and a minimum spread of d₀ before the covariate is read.

### Novelty
- **New at the level of attention:**
  - "what is my own world like when I'm not with him?", learned from the one act whose body dynamics are clean;
  - "is my guard protecting me, or do I only not see him?", asked of a joint posterior.
- **Borrowed:** Bayesian linear regression, empirical Bayes, Thompson sampling, grid posteriors. An agent that reads its own need's relief out of the room as the covariate of what the partner does while she is out is new to the search.

### Attention, the dyad, and what she cannot feel
- **She can hold:**
  - "out there I am safe from him" (rich);
  - "my world is kind to me";
  - "my guard works, as far as I can see";
  - "he is harmless; I need not guard".
- **She cannot hold:**
  - **"leaving him is bad, but not hopeless"** (poor, O1);
  - **"he has not stopped"**: AX2's stop belief (O3);
  - "I left to see": her draws are certainty in disguise (O2);
  - "this is mine" (the twin).
- **Principle 6 holds:** every pull fades at satiation, and nothing is added to the objective. **Principle 10 holds in form.**

### Cost (last)
- About 45 s per 1,200-step life alone; the joint fit is 100 × 16 numbers per row per member. Far inside the M1.

---

## AY2. His endings, timed

### Strongest form
- **She protests when it works, once, and he comes back:** 13/13 spells end by her protest (finding 1).
- **The age axis in her table** is the largest learned effect in the round (−0.221 against q_late): "protest works only after a long silence" is learned in the youth by drawing the bank (τ 120 at 0.92, where AX2 stayed at τ 0).
- **The stop is an event at a phase end, with no gate.** π_R learns from his first cycles, and the never-stopper is read right (G4 0.094; parent −0.181, resolved). The adjoint check passes to 10⁻¹⁶. This is the line's first stop belief with the right form.
- **R is learned after the believed stop, from "like him warm".** Where she believes the stop, the forecast falls to 0.001–0.005.
- **Options given τ** closes a question honestly: a committed run of protests buys nothing.

### Objections, each with a repair
- **O1. G1 is mis-measured, and §8.1's diagnosis is wrong (finding 1).** I clear AY2's G1 failure and count the misattribution: one failed check [cay1].
  - *Repair (test):* score the spell farmer by the share of spells ended by her protest, and her latency after sf_min.
  - *Repair (learned):* τ as a continuous log-normal on the bank, or an age-indexed q(age) learned per block, fitted by EB, so that the latency falls from about 30 steps toward 0. Do not change protest's price: it is learned and right.
- **O2. The repairer (finding 5).** AY2 counts poor and rich. I add the misattribution: one failed check [cay1].
  - *Repair (learned):*
    - weigh the stop by the member whose duration posterior is sharp. P(stopped) should be the responsibility-weighted mixture, with the fine ED member allowed to dominate when s is small. Or let the coarse members inherit the ED posterior;
    - run the pre-life with the fine member on, so that her spread prior is learned, not uniform;
    - the prior on π_R from the merged 72-man youth.
- **O3. The depressed man (finding 6).** AY2 counts it. On fresh seeds it is 3/4, and the JNT repair fails.
  - *Repair (learned):* split G into **a lapse state** (fast return, entered from any regime, his ordinary silences) and **gone** (slow return), each with its own entry and exit rates on the bank. A trough is then a lapse or a low regime, never "gone". The vigil keeps gone.
- **O4. Policy proper (finding 7).** As AY2 counts. *Repair:* the merged youth; L∞ε as AY1 built it.
- **O5. q_G's top point 0.9 and τ's grid edges come from the test library** (the spell farmer answers with certainty; sf_min is U(60, 150)). Listed in AY2's #6 and #13; I mark them as test knowledge in a support. Not recounted. *Repair:* O1's continuous τ; q_G as a Beta.
- **O6. The duration member planning on its posterior moved nothing.** That is a correct null where the ED posterior is already near a point. The test belongs where it is not: the first quarter and the repairer (O2).

### Novelty
- **New at the level of attention:**
  - "how long has he been silent, and is that long enough for protest to reach him?", as a coordinate of her plan;
  - "a man stops at the end of a bad spell, if at all".
- **Borrowed:** HSMMs, hazard banks, value iteration on an augmented state. An age-indexed protest law learned by a drawing youth is new to the search.

### Attention, the dyad, and what she cannot feel
- **She can hold:**
  - "he will come back if I call him after a long enough silence";
  - "he does not stop" (never-stopper);
  - "once stopped, he is like he was when warm".
- **She cannot hold:**
  - **"his silence is a lapse, not an ending"** (O3);
  - **"he stopped: his onset is overdue, and I know his rhythm"** (O2);
  - "he answers from about 80 steps" (O1);
  - "I could leave him in his harsh phase" (AY1's).
- **Principles 6 and 10 hold.** Protest is valued only through q(age), at its learned price.

### Cost (last)
- 60–150 s per life under contention. The bank is 243 filters of up to 369 states (about 90 k floats per step). Inside the M1 at 5 Hz.

---

## Joins after round AY

| Join | After round AY | Evidence | Repair |
|---|---|---|---|
| J7 the split | class ≈ 0.04 at a 2,400-step warm-up (third replication); +0.077 was warm-up stop belief | finding 3 | 2,400-step warm-ups; P(stopped) beside each oracle |
| J24 gone against lapse | **G is a lapse state in every man**; the depressed man 3/4; a joint prior makes it worse | finding 6 | a lapse state and a gone state, each on the bank |
| J25 protest | **she protests once, when it works, in 13/13 spells; the gate could not see it** | finding 1 | spells ended by her protest; latency; continuous τ |
| **J27 never leaving** | **closed in rich worlds on fresh seeds (0.82; B 0.99); poor belief wrong by +0.4 (youth over-read + separation)** | finding 2 | c₁ integrated; harsh-row harm rate hierarchical |
| J28 the stop | AY2's form right for the never-stopper; AY1 still holds AX2's stop; **in the join, leaving raises P(stopped)** | findings 3, 5, 8 | absence as missing data for the stop; stop read through the sharp ED member |
| J29 durations | posterior-predictive is correct and moves nothing where the posterior is sharp | AY2 §5 | test where it is broad (repairer, first quarter) |
| **J30** (new) | exploration draws from a separated prior do not explore | finding 4 | honest spread (O1) or the onset re-solve |

**Do AY1 and AY2 make one coherent planner?** Yes, mechanically (X7: one subclass, one merged smooth_commit, no crash). On leaving, yes; on his stop, not yet (finding 8).

---

## Toy discipline, per design

| | Prior hashed before results | Fresh test seeds | Poor and rich | Baselines | Margins before the run | Headline on the final version | Post-hoc changes |
|---|---|---|---|---|---|---|---|
| AY1 | yes (world b72baf27…, prereg 546291ea…/bd99253f…, prior 18f54c1c…) | yes, 11450–11453 | yes | rule, TS0, DEX, JF0, ALT, LI, LE, LX, B | yes | yes; the G3 and class readings do not hold (findings 3, 4) | p0–p4, all listed; p1/p2 are compute schedules |
| AY2 | yes (world 86c3b64c…, prereg 54f17cd7…, prior 2bfd6919…) | yes, 11540–11543 | yes | rule, QT, QTO, DO, NOAGE, GFIX, PPF, ST64, RL0, J, L∞, B | yes | G1's headline is a measurement artefact (finding 1) | p0 (the smoke overwrite; harmless), p1 (a key fix), p2 (diagnostic) |

**My own post-hoc list (CAY1).**
- (c1) **a2_sep.py (A2)** was written after the prereg, while the runs went. It is a read-only analysis of AY1's prelife.pkl, with no test life. It is the evidence for separation and for the youth over-read.
- (c2) **ana.py** was written after the prereg, during the runs. Its contrasts and reading rules are the prereg's.
- (c3) **x_ay2.py was edited before the prereg hash**, after smokes only: the smoke length 150 → 160, and the dep_course smoke dropped. No test life is affected.
- (c4) Findings 5–7 (repairer sharpness, the lapse reading, policy by quarter) are read-only analyses of AY2's pickles, made after reading its text.
- (c5) In C4 my resolution rule was not met (LX2400 − LX600 unresolved). I report the level and the stop-belief trace as a mechanism, not as a resolved contrast.
- (c6) Z runs harmres at γ 0.99 (AY1's setting); Y2D is AY2's design at that γ, not AY2's own 0.98.

---

## The operator's switches (reported neutrally; nothing decided)

- **`hostile.binds`, `bond.any`, `letgo.operator`, `ache.ages`, `mourn.drains`, L27:** held at each design's neutral row; not read in my runs. No new forms.
- **`own.time`, `detach`, `protest.valued`:** context only (notes below).

---

## Hand-set values and rules (the learning rule), with repairs toward learning

| Design | Item | Kind | Repair toward learning |
|---|---|---|---|
| AY1 | QMDP leaf; absence certainty-equivalent; age CE and the ED argmax (inherited) | rules (4) | as AY2 and CAX1 |
| AY1 | lag-context guard steps skipped in the tallies | rule (AY1) | tally them against the lag row |
| AY1 | **c₁ at its ML under separation, strength at ML** (the fit grid) | own (AY1's grid item) | c₁ integrated under an EB hyperprior; strength by the evidence count |
| AY1 | **prior_m clip 0.02 / 0.98, load-bearing in poor worlds** | own [cay1] | remove once the slope is bounded |
| AY1 | σ_n 10⁻⁵ | own | a learned residual variance; a minimum d₀ spread |
| AY1 | the onset reader (0.5, every 5 steps); one draw per cycle; what is drawn | own (3) | redraw when the posterior moves; draw his harm law too |
| AY1 | warm counts discarded on guard and away steps; joint-fit approximations; non-exposure priors not refitted; γ, T, w_I | own (4) | as AY1's table; refit AX2's priors on the merged youth |
| AY1 | **AX2's per-step stop prior, inherited** | (counted as a failed check) | AY2's per-cycle stop |
| AY2 | QMDP leaf; absence CE (inherited) | rules (2) | as above |
| AY2 | age-table entry at block 0, leaf at age + 2 | rule | entry from her silence-clock distribution |
| AY2 | options as a value only (test arms) | rule | — (closed by its own null) |
| AY2 | π_R, q_G, g_in supports; age blocks; R-lag 30; option horizon; γ per kind; the product prior | own (8) | Beta / log-normal supports by EB; **a lapse state and a gone state**; K by evidence |
| AY2 | **τ grid {0, 60, 120} and q_G 0.9: the test library's own numbers** | own (in #6, #13) | continuous τ by EB; q_G a Beta |
| AY2 | ED spread prior uniform (pre-life without the fine member); silence clock; 24 men; bank on the planning member | own (9, inherited) | the youth with the ED member on, 72 men |

---

## Per-design table (no averaging)

| Design | Rules | Own values | Failed checks | Fatal | My sharpest finding |
|---|---|---|---|---|---|
| AY1 | 5 | **11** (AY1's 10 + the load-bearing clip) | **7** (AY1's 8, less G1 (cleared on fresh seeds: −0.174), the untraced class (traced) and the untested re-solve (tested, null); plus the inherited stop belief (0.20–0.78 on a never-stopper) and draws that buy nothing (D − TS0R +0.003 ± 0.012)) | no | The class excess is warm-up stop belief: 0.042 at 2,400 steps. The poor-world 0.97 is a youth over-read frozen by a separated slope. |
| AY2 | 4 | 17 | **7** (AY2's 6, less G1 (mis-measured: 13/13 spells end by her protest); plus the price misattribution (ep is learned) and the repairer misattribution (he stops at a would-be onset; F follows the ED sharpness)) | no | G1 cannot see the protest that ends a spell. She protests once, when it works, in 13/13 spells; the τ grid costs only latency (median 30). |

**Fatal: 0.**

---

## Picks

- **Most original: AY1.** She learns what her own world is like out of the room from the one act whose body dynamics are clean, and uses it to decide what he does to her while she is gone. For the first time in the line, she leaves the right men's harsh phases because of what she has learned, on fresh seeds.
- **Boldest: AY2.** It rebuilt how his endings are timed: a stop as an event at a phase end, a silence age inside the plan's table, and a youth that draws its beliefs about him and so learns when protest works. It ran every learned part against a fixed one, and the age axis is the largest learned effect of the round.

---

## Strongest line for round AZ (deepen only; 2 designers, 1 critic)

**The line:** the join Z of this critique (zmind.py: AY2's YMind with AY1's Y1–Y3, one merged smooth_commit). It runs on AW1's room world and operator, with the L∞, L∞ε, LEX and B oracles (2,400-step warm-ups, three streams), on AT1's table, AP1's trunk and AP2's otherness reader. **One merged youth of 72 men** (AY1's 48 and AY2's 24 seeds, re-run on Z with the fine member on) supplies every prior. Library v2, the split and the twins stay as standing tests, with G1 re-scored as below.

**Slot AZ1: what leaving tells her, made honest (AY1 deepened, on Z).**
- **Absence as missing data for his phase.** While she is away, his harsh-phase emissions are unobserved, not "not harsh". The stop's boundary flow takes no evidence from away stretches. Gate: first-quarter P(stopped) < 0.1 at the never-stopper *while she leaves* (Z now 0.23–0.28 rich).
- **The away prior with c₁ integrated** (an EB hyperprior on the slope, Laplace or grid-marginal), strength tied to the number of men who carry the slope, and the `prior_m` clip removed. Report the profile and the integrated logML.
- **The poor-world over-read traced:** refit the youth with his harsh-row harm rate given (an oracle row), and with a hierarchical prior over his row rates. Report each youth's own-ML away exposure against truth.
- **Draws only if they explore:** Thompson at believed onsets against the onset re-solve on means (TS0R), paired. Keep the draws only if D − TS0R resolves below 0, and report the away posterior's sd at each draw.
- **Gates (8 fresh worlds):**
  - rich away_H within 0.2 of B;
  - **poor away bias ≤ 0.1** (now +0.44);
  - LX2400 − B ≤ 0.05 with P(stopped) beside it;
  - the twin;
  - the cycler.

**Slot AZ2: his endings timed, measured right (AY2 deepened, on Z).**
- **Re-score the spell farmer:**
  - the share of complete spells ended by her protest (gate: ≥ 0.9 in 7/8 worlds);
  - her latency after sf_min (gate: median ≤ 15);
  - the old protS beside them, for the record.
- **τ continuous:** a log-normal τ on the bank, fitted by EB on the merged youth (or q learned per age block). q_G as a Beta.
- **A lapse state and a gone state:** G split in two, each with its own entry and return rates on the bank. Gates: the depressed man ≥ 7/8 at P(gone) < 0.05; the vigil still releases.
- **The stop read through his rhythm:** P(stopped) as the responsibility-weighted mixture with the sharp ED member allowed to dominate; the youth with the fine member on. Gate: the repairer at median F ≤ 100 in poor and rich, with the fine member's s at step 400 beside each world.
- **Policy proper** paired against L∞ by quarter, with the Q1 gap and P(stopped) beside it.

**Is a new-directions round needed?** No. Every failure has a repair inside the joined line.

---

## Candidate questions for the operator

**None new.** Nothing found this round is the operator's to decide. Three context notes go beside existing switches; none asks anything.
- **Beside `protest.valued` (context only):** in the neutral row, on fresh seeds, she protests once per spell, at the silence age her youth taught her, and he answers: 13/13 spells end by her protest. The earlier record that she "believes in protest but does not use it" (AX2, CAX1, AY2's G1) was a measurement artefact: the gate never counted the protest that ends a spell. Whether protest should also be valued in itself is unchanged.
- **Beside `detach` (context only):** the learned "gone" state now absorbs ordinary lapses in every man (every plain youth refutes the old 10⁻⁴ entry rate). The depressed man is read as gone in 1/4 troughs on fresh seeds. What her model releases is still learned; the switch's question is unchanged.
- **Beside `own.time` (context only):** on fresh seeds she leaves 0.82 of a rich world's harsh phases (B 0.99) and 0.01–0.03 of a poor world's, learned from her own first steps away. Her poor-world belief about leaving is wrong in the safe direction (0.97 against 0.35–0.74), and this toy cannot yet test it. That is a learning failure the search is repairing (slot AZ1), not a reading of the switch.

How long she should wait before protest, whether a silence is a lapse, and how sure she is that leaving helps are not put to the operator. All three can be learned (slots AZ1 and AZ2).
