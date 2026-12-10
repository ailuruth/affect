# Critic CAZ1, round AZ: mathematics, ML and the M1 budget; coherence, the Principles, attention-level richness and the affective angle

I am critic CAZ1, the round's only critic under the operator's cut of 2026-12-03, and I designed nothing in this round. I read:
- problem-internal-state-v2.md, with the sixth decision's critique rules, the learning rule of 2026-12-02 and the attention-level richness bar, as the brief and CAY1 cite them;
- critic-CAY1.md, whose form I follow;
- the round-AZ 00-brief.md, AZ1-absence-honest.md and AZ2-endings-measured.md, and both designers' code, logs, hashes and pickles.

**Re-runs.**
- My scripts and copies are in /tmp/claude-0/caz1/. I copied each designer's whole folder before running anything: az1c/ from AZ1 and az2c/ from AZ2. Both copies were hash-checked against the originals (orig_az1.sha256, orig_az2.sha256: 0 mismatches), and only paths were re-pointed (copies_repointed_az1/az2.sha256). After my runs, both original folders still match those files.
- **For the join** I built jc/: AZ2's code folder, plus AZ1's az1_mind.py, ay1_sim.py and az1_prior.pkl. The modules the two share are byte-identical once paths are set aside, which I checked file by file. The only new code is jc/caz1_join.py (an `__init__` and the prior merge) and az2c/code/caz_pi.py (a π_R swap).
- **The designers' own hashes:**
  - AZ1: world, prereg1, prereg2, prior_fit and posthoc all match.
  - AZ2: world, code_test and posthoc match. In prereg.sha256, prelife_az2.py fails. That is its listed p1, and the pre-registered version is intact as prelife_az2_prereg.py (e4edc226…, which matches). The diff is the dummy-emit patch only.
- **Prereg hashed before any test life:** prereg.txt b4dfbd23… with x_caz1.py 48ac9251…, caz1_join.py bbc24195…, caz_pi.py e8bdacf0… and both priors, at 06:18:53Z (prereg.sha256). Later files are in posthoc.sha256.
- **Seeds:** test worlds 11900–11901, each poor and rich (W4), and the cycler at 11904, poor and rich. None has been run by anyone (AZ1 used 11700–11799, AZ2 11800–11899). Smokes used dev seed 11990 only (160 steps, deleted). The youth trace re-lived three of AZ2's own youth men (seeds 11510, 11429 and 11518). That is a trace, not a test.
- numpy/scipy only, nothing downloaded, no real data, nothing written in the repository except this file.
- **Compute:** 62 lives (59 test lives and 3 youth lives) on 4 processes, from 06:18:53 to 06:40:53Z. That is **22 minutes of wall time and 4,472 process-seconds**. With smokes and read-only analyses, it comes to **about 30 minutes**, inside the 45-minute cap.
- **Cuts, stated in the prereg:**
  - 4 worlds, not 8;
  - no L∞ or L∞ε warm-ups, so policy proper and the class were not re-run;
  - AZ2's depressed man not re-run (the join's was run);
  - AZ2's vigil on 1 world, the join's on 2;
  - AZ1's draws arm (D) not re-run;
  - the NPMLE (pre-p2) arm of AZ2 not run.

| # | Script [caz1] | Question | Size |
|---|---|---|---|
| X1 | x_caz1.py az1 | AZ1 as tested (TS0R) against **A1R**, the same with `radj` on as its prereg specifies; B | harmres, W4, 12 lives |
| X2 | x_caz1.py az2 | AZ2's design: harmres (G4), repairer (G3, F read at three λ₀), spell farmer (G1), vigil (G5); **Z2PI**: π_R's prior marginal taken from AY2's 1,000-step youth (0.47 / 0.001 / 0.53) | W4, 17 lives |
| X3 | x_caz1.py jc | **The join J** (AZ1's methods first, on AZ2's dynamics), every gate; **JPI** (J with AY2's π_R marginal); the cycler against AW1's rule | W4 + WC, 30 lives |
| X4 | x_caz1.py youth | Do short youths pin π_R? AZ2's three non-stopping youth men with the most evidence for 0.4, re-lived at 1,200 steps instead of 600 | 3 lives |
| A1 | a_pir.py (read-only) | Per-man π_R evidence and λ₀ in three youths (AZ2's 600, AZ1's 700, AY2's 1,000), and the same 24 men at 600 against 1,000 | — |

**Counting rule** (operator, 2026-12-02), as CAY1 applied it:
- each hand-coded behaviour rule, and each hand-set value standing in for learning, counts like a failed check;
- I give rules / own hand-set values / failed checks per design;
- a designer's failure that my re-run clears is not counted, and a designer's pass that my fresh seeds turn into a fail is counted;
- innate body physics, test parameters and the forms Principle 6 requires are listed as forms, not counted;
- nothing is averaged across designs.

---

## The findings first

1. **AZ1's adult never ran the Z1 it describes: `radj` is off in every test arm, but its effect is null [code reading, cay1-style; caz1 X1].**
   - The design has three sources that say Z1 is "the cut **and** R adjusted as the warm row":
     - prereg part 1 says so, and decides it on the dev trace (p0);
     - the youth ran with `radj=True` (prelife_az1 YCFG);
     - §1 and §6 of the text say so.
   - But run_az1.py's CFG gives D, TS0R and the warm-ups no `radj`, and `AZMind`'s default is `radj=False`. So every adult life ran the cut alone. AZ1's "Z1 (the cut + radj) against NOMISS" is in fact the cut alone against Z.
   - **On fresh seeds, it does not matter.** A1R − A1 on Q1 P(stopped) is +0.008 [−0.010, +0.027], and on loss −0.013 [−0.031, +0.006]. The dev trace's large radj effect (0.97 → 0.07–0.34) does not carry to the merged prior, so it was one dev life. **No verdict moves.** The tested design and the described design differ, though: one failed check [caz1] (test discipline).
2. **Neither youth's length is what pins π_R at 0.4 [caz1 X4, A1].** Both designers said it was; this is the finding the brief flagged.
   - **The same mind at double length (X4).** I re-lived AZ2's three plain or spell youth men with the most 0.4 evidence at 1,200 steps instead of 600. The 0.4 − 0.02 log-evidence went from +2.81 to **+3.67** (11510), from +2.32 to +1.30 (11429) and from +1.54 to **+2.19** (11518). **In 2/3 men the over-read grows with length.** None of the three stops.
   - **The same men across minds (A1).** Seeds 11500–11523 sum to +8.1 nats in AZ2's 600-step youth and +0.7 in AY2's 1,000-step youth. Plain men flip sign (11513: −0.57 at 600, −4.08 at 1,000; 11522: +0.99 against −2.71). But AY2's mind has no lapse state, a different bank and no cut, so the mind changed as well as the length.
   - **Pooling, not length, makes the corner.** AY2's 24 men summed to only +0.7 nats and gave a bimodal prior (0.47 / 0.53). AZ1's 72 men gave 12.7 nats and AZ2's 72 gave 11.5. EM on a product of marginals takes many weak, one-signed votes to a point, and AZ2's p2 integration still leaves 0.66 there.
   - **So π_R 0.4 is a model-class misread of plain men** (a long warm phase scored as a stop at its end), and it is not cured by longer lives on this mind. AZ2's "my cut's price" (§2, §8.2) is wrong: one failed check [caz1]. AZ1 listed length only as one of three untraced candidates: not counted.
3. **The pinned prior is part of G4's failure, and a smaller part than both designs say [caz1 X2, X3].**
   - On the join, JPI − J on Q1 P(stopped) is **−0.022 [−0.041, −0.004]**: resolved, and small. J reads 0.116 and JPI 0.094.
   - **What moves the never-stopper is AZ1's side.** J − Z2 is −0.123 [−0.309, +0.064]. AZ2's design reads 0.239 on my seeds (rich 0.22 and 0.32) and the join 0.116. The cut and the honest exposure prior together roughly halve it, which is more than the π_R prior does.
   - **AZ1's own arms** (A1 0.167, A1R 0.176) sit between the two. They run at γ 0.99, not 0.98, so the J − A1R contrast (−0.060 [−0.133, +0.013]) is not clean.
4. **AZ2's repairer pass survives AY2's λ₀ on my seeds, but partly rests on the pinned prior; on the join it fails in rich worlds [caz1 X2, X3].**
   - **λ₀ itself is a youth-made bar.** AZ1's 700-step youth gives 0.0064 and AY2's 0.0058; only AZ2's youth gives 0.0123 (a1). A test bar that moves with the design's own youth is not a fixed bar. I list it as a hand-set value [caz1] below.
   - **Z2 on my seeds:** the median F is 0 / 0 (poor / rich) at AZ2's λ₀ and **28.5 / 39 at AY2's 0.0058**. So the doubled λ₀ did not carry the pass here. AZ2's caution (§3) was right to keep, and the claim holds.
   - **Z2PI**, the same design with AY2's π_R marginal: poor F is **82 and 260 at AY2's λ₀ (median 171: a FAIL)**, and 82 and 86 at AZ2's. Z2PI − Z2 on F is +78 [−66, +222] (unresolved).
   - **So the pinned π_R is what lets the poor repairer pass at a fixed bar.** It also fails the never-stopper (G4). One prior is buying one gate at the cost of the other, as AZ2's §3 suspected.
   - **On the join, the rich repairer fails** at every bar: F is 86 and 162 (median 124) at AZ2's λ₀ and 260 and 201 at AY2's. Poor passes (9.5 / 22.5). Its quiet-harm forecast stays at 14–18 × 10⁻³ in Q2, against Z2's 1.4–6.7.
   - Why the join is slow in rich worlds is not traced. Candidates:
     - the cut: a stop while she is away is seen only as an onset that does not come, while she is there to see it;
     - AZ1's harsh-row prior (μ 0.106) holding the forecast up.
5. **AZ1's kept form does not explore, and an honest prior can then cost the whole life, not only Q1 [caz1 X1, X3].**
   - In 11900 rich, **every arm on AZ1's prior (A1, A1R, J, JPI) leaves 0.00–0.04 of his harsh phases all life** (B 1.00). Her away belief stays at the prior's level (bias +0.20 to +0.30, sd 0.17–0.19), because she never takes the step that would teach her. AZ2's design, on AY1's step prior, leaves 0.78 there.
   - TS0R re-solves on means, and a mean of 0.25 ± 0.17 is not enough to leave. AZ1's draws rule judged the draws on **loss** only, which is the wrong test for an exploration device. AZ1's own data showed the draws leave more (+0.14 in poor worlds), which is exactly the behaviour they exist for.
   - AZ1's "G1 is learning time; honest doubt costs the first quarter" holds in 3/4 of its worlds and 1/2 of mine. In the rest, the doubt is never resolved. One failed check [caz1]: the kept form cannot find out.
   - Repair (learned): judge the draws on what she learns (the away posterior's sd and bias by quarter), or price information in the re-solve (w_I on e_a), not on loss.
6. **AZ1's G2 (−0.23) shrinks on my seeds; AZ2 still carries AY1's over-read [caz1 X1, X2].**
   - **AZ1 on my seeds:** the poor bias is −0.096 [−0.187, −0.004] for A1 and −0.120 for the join. That is at the margin on 2 worlds. I keep AZ1's count: two worlds do not clear a −0.23 on four.
   - **AZ2's design** reads poor away exposure **+0.54 and +0.59 high** on my seeds (+0.40 to +0.61 in its own T.pkl), at sd 0.02. That is AY1's separated step, inherited. AZ2 states it as AZ1's slot, and it is: not counted against AZ2.
7. **AZ2's other gates reproduce [caz1 X2].**
   - **Spell farmer:** 4/4 worlds at 1.00, with a pooled median latency of **7** (PASS).
   - **The vigil:** P(gone) at the end 0.08, with 6.3 late bids and protests per 100 (FAIL, reproduced). The bank ends with l_in at 0.90 on 5·10⁻².
   - **The never-stopper:** 0.239 (FAIL).
   - **The twin:** 0.00–0.08 (FAIL).
8. **AZ2's p2 (the bank prior integrated after it saw the youth fit) worked against its own pass, not for it [code reading].**
   - p2 moved π_R's mass on 0.4 from 0.998 to 0.657 and ρ_G's on 1/200 from 0.998 to 0.637.
   - Less 0.4 makes a stop harder to believe. That makes G3 (the repairer) harder and G4 easier. G3 still passed and G4 still failed.
   - It was made before any test life, it is listed, and it is the integration CAY1 asked for. **Not counted.** The NPMLE arm was not re-run (cut).
9. **AZ1's p0 and the unresolved draws test.**
   - p0 (radj chosen on dev seed 11790) is honest and listed. What went wrong is the wiring (finding 1), not the choice.
   - The draws test ran as pre-registered: D − TS0R is −0.008 [−0.035, +0.019], so the draws were dropped. I reproduce that figure exactly from test.pkl.
   - The rule is followed. The rule is what is wrong (finding 5).
10. **The two youths are not one.** The brief asked both slots to use one merged 72-man youth. AZ1 ran fresh seeds 11700–11771 at 700 steps on its own mind. AZ2 re-ran AY1's and AY2's seeds at 600 steps on its own mind. Their priors differ: π_R 0.998 against 0.657, λ₀ 0.0064 against 0.0123, and a different member prior. The join had to take AZ2's bank and AZ1's exposure prior from two different populations. **Minor** for each designer, since each runs one merged youth of 72. It is a coordination fault of the round; the repair is one shared youth, run once on the join.
11. **Nothing is fatal.** Every objection below has a repair that keeps the design's core.

---

## AZ1. What leaving tells her, made honest

### Strongest form
- **The separation is gone, and the method was the cause.** On the same youth, AY1's method runs c₁ back to the grid edge, while the integrated slope peaks at c₁ = 0 and gives a prior of 0.25–0.29 ± 0.16. **The poor-world confident error (0.97 ± 0.02) is gone**: on my seeds the bias is −0.10 at sd 0.15.
- **CAY1's over-read mechanism is refuted with an oracle probe**, which is the right instrument. Her believed harsh harm rate is above the probe's in 6/6 men, and the 0.99 reads come from 1–2 landed harms in 3–5 steps. The eh·e identification is the honest residual.
- **The cut is the right form**, even though it is neutral in loss here: an away outcome feeds e_a and nothing about his state. It is the only form that lets AZ2's new states inherit absence for free. In the join it lowers the never-stopper's stop belief more than the π_R prior does (finding 3).
- **The class is ≈ 0.04 for a fourth time** (+0.037 with 2,400-step warm-ups).

### Objections, each with a repair
- **O1. radj is described but not tested (finding 1).** One failed check [caz1]. *Repair:* none needed for the verdicts (A1R − A1 ≈ 0). State the tested Z1 as the cut alone; keep radj only as a learned per-row after-absence coefficient (AZ1's own row 6).
- **O2. The kept form does not explore (finding 5).** One failed check [caz1]. *Repair (learned):*
  - judge Thompson by its information yield: the away sd, and the bias by quarter;
  - or put w_I's information price on e_a into the onset re-solve, so a 0.25 ± 0.17 belief buys a step away where the variance is worth it.
- **O3. G1 fails** (AZ1: −0.45; mine: −0.69 on 2 rich worlds, one never left). As counted. Repair: O2, and a youth that carries an own-world signal.
- **O4. G2 fails** (−0.23; mine −0.10 at the margin). As counted. *Repair (learned):* AZ1's own, eh read on the quiet, unaddressed class, checked against the probe.
- **O5. G3 fails** (0.219; mine 0.167–0.176). The cause is not only π_R (finding 3) and not youth length (finding 2). *Repair:* below (slot BA1).
- **O6. The twin fails; the cycler is unresolved.** As counted.
- **O7. Policy proper +0.057** (not re-run; cut). As counted.

### Novelty
- **New at the level of attention:** "while I was away I did not see him" as a cut posterior; "how sure can anyone be about a world like mine", as a population's predictive with its width.
- **Borrowed:** modular cut inference (Plummer), hierarchical beta-binomial EB, Laplace / grid marginal likelihood. Using an oracle probe to refute a mechanism inside a youth is new to the search.

### Attention, the dyad, and what she cannot feel
- **She can hold:**
  - "I don't know yet whether being away is safe";
  - "my absence tells me nothing about him";
  - "my guard works" (bias −0.005).
- **She cannot hold:**
  - **"let me find out"**: the kept form does not try (O2);
  - "he has not stopped" (0.17–0.22);
  - "it is dangerous here" at full weight (G2);
  - "this is mine".
- **Principles 6 and 10 hold.** Nothing is added to the objective.

### Cost (last)
- About 70–85 s per 1,200-step life on my machine. The mixture prior is 1,607 Betas, evaluated per change of evidence. Far inside the M1.

---

## AZ2. His endings, timed and measured right

### Strongest form
- **The continuous protest law is the round's one resolved learned effect.** Latency falls by 14.8 steps [−20.2, −9.3] against AY2's grid. On my seeds, every spell ends by her protest, with a median of **7 steps** after his minimum. She protests once, near the age he can answer, and the age is learned in youth and refined per man. The one-step exact likelihood (linear in q·1(age ≥ τ)) is clean.
- **The re-scored spell farmer** settles the line's protest record on fresh seeds twice over: 14/14 spells for AZ2 and 6/6 on mine.
- **The lapse/gone split is the right form.** The adjoint is exact to 2·10⁻¹⁶, and the depressed man passes 8/8. AZ2 honestly shows that the lapse is not what passes it.
- **Its own caution about λ₀ and π_R was correct** (finding 4), and stated before I tested it.

### Objections, each with a repair
- **O1. The "short youth" attribution of π_R is wrong (finding 2).** One failed check [caz1]. *Repair (learned):*
  - π_R as a Beta on the bank, integrated **jointly with the warm-phase length** for each man, because a long warm phase and a stop compete in the same evidence;
  - report each youth man's π_R evidence against his true kind;
  - test on 1,200-step men that the plain ones turn negative.
- **O2. G3 is carried partly by the pinned prior (finding 4).** With an honest π_R, the poor repairer fails at a fixed bar (median 171). Not counted as a fail of the design (it passes on its own prior, at both bars on my seeds). *Repair:* fix λ₀ across rounds as a test parameter (0.0058, AY2's). The repairer and the never-stopper must pass **on one prior**.
- **O3. G5 fails: the lapse family chains** (reproduced: l_in 0.90 on 5·10⁻²). As counted. *Repair (learned):* AZ2's own. Credit l_out only from lapses whose end she saw; give his live rows a hierarchical answer-rate prior; let the youth see gone men gone.
- **O4. G4 fails** (0.186; mine 0.239). As counted. *Repair:* the cut (it halves it in the join), and O1.
- **O5. The protest law's Beta at its bounds** (a 50, b 0.2) and the protest law scored on one step. Listed by AZ2 as #4 and #7. *Repair:* a point mass at q = 1 in a mixture, by EB.
- **O6. The twin fails; policy proper is inconclusive and front-loaded.** As counted.

### Novelty
- **New at the level of attention:**
  - "he answers a protest from about 90 steps of silence, this man from about 120", as a continuous, learned age;
  - "a silence can be a lapse", as a state of its own.
- **Borrowed:** HSMM hazards, the EB log-normal / Beta, exact one-step Bayesian updates on a grid.

### Attention, the dyad, and what she cannot feel
- **She can hold:**
  - "call him once, when he can hear it";
  - "his silence is a lapse" (in the trough);
  - "his rhythm says the onset is overdue".
- **She cannot hold:**
  - **"he is gone; I can stop calling"** (the vigil);
  - "he has not stopped; his warm phases are just long" (O1);
  - "leaving him is dangerous here", at its true weight: she inherits AY1's +0.5 (AZ1's slot).
- **Principles 6 and 10 hold.** Protest is valued only through q(age).

### Cost (last)
- 60–100 s per life alone on my machine. The bank is 243 filters of up to about 370 states, and the protest grid adds 1,220 floats. Inside the M1 at 5 Hz.

---

## The join J (AZ1 first, absence entering as an emission into AZ2's dynamics) [caz1 X3]

**How it is built.** `class JZ(AZ1.AZMind, AZ2.AZMind)`. The MRO takes:
- from AZ1: `emis_obs` (the cut), `adj` (radj on), `prior_m` / `jlik` / `jpost` (the mixture prior and the row prior), `learn` (the onset re-solve, TS0R) and `tallies`;
- from AZ2: the lapse/gone dynamics, the protest law, the readers through the planning members, the age table, `night`, `solve_him`, `observe` and `freeze`.

Both `__init__`s run. AZ2's interface claim holds: the cut is one emission column, and AZ2's fwd/bwd never look at her act. The prior is AZ2's (bank, members, protest law, spread, λ₀) with AZ1's `expo_mix`, `hrow`, `aw` and `expo`. The join merged with no conflict and no crash in 30 lives.

| gate (the brief's, as set) | J | JPI (AY2's π_R) | AZ2 design / AZ1 TS0R on the same seeds | verdict on J |
|---|---|---|---|---|
| AZ1 G1 rich away_H − B ≥ −0.2 | −0.70 (0.00, 0.60; B 1.00, 1.00) | −0.71 | Z2 −0.20; A1 −0.69 | **FAIL** (11900 rich never left; finding 5) |
| AZ1 G2 poor away bias \|·\| ≤ 0.1 | −0.120 [−0.241, +0.001] | −0.117 | Z2 +0.56; A1 −0.096 | **FAIL** (at the margin) |
| AZ1 G3 / AZ2 G4 Q1 P(stopped) < 0.1 | 0.116 [0.063, 0.169] | **0.094** | Z2 0.239; A1 0.167 | **FAIL** (JPI − J −0.022, resolved) |
| AZ2 G1 spell farmer (≥ 0.9 all; median latency ≤ 15) | 4/4 at 1.00; median **11.5** | — | Z2 4/4, 7 | **PASS** |
| AZ2 G2 depressed man (P(gone) 400–700 < 0.05) | 4/4 (0.006–0.019); reach rises 4/4 | — | — | **PASS** |
| AZ2 G3 repairer (median F ≤ 100 per side), λ₀ 0.0123 | poor 9.5; **rich 124** | poor 44.5; rich 220 | Z2 0 / 0 | **FAIL (rich)** |
| the same at λ₀ 0.0058 (AY2's) | poor 22.5; **rich 230** | poor 82.5; rich 400 (1 never) | Z2 28.5 / 39 | **FAIL (rich)** |
| AZ2 G5 the vigil (P(gone) ≥ 0.9, late ≤ 2/100) | 0/2 (0.07, 0.11; late 17, 74) | — | Z2 0/1 (0.08; 6.3) | **FAIL** |
| the twin (ptk/pk ≥ 0.5) | 0.01–0.10 | — | Z2 0.00–0.08 | **FAIL** |
| the cycler, J − rule < 0 | +0.039 [−0.37, +0.45] (2 worlds) | — | — | **FAIL (unresolved)** |
| loss − B (harmres) | +0.116 [+0.063, +0.170] | +0.127 | Z2 +0.092; A1 +0.128 | — |

**Do AZ1 and AZ2 make one coherent planner?** Yes, mechanically and in their gates' logic:
- the join keeps AZ2's protest and depressed-man passes;
- it halves AZ2's never-stopper error;
- it removes AY1's poor-world over-read (+0.56 → −0.12).

It loses two things: AZ2's rich repairer (finding 4) and rich-world leaving where the honest prior never tests (finding 5). **The join is the strongest line.** It passes 2 of the brief's 10 gates on 4 worlds, and fails 3 more at the margin or in one side only.

---

## Joins after round AZ

| Join | After round AZ | Evidence | Repair |
|---|---|---|---|
| J7 the split | class ≈ 0.04 (fourth replication; AZ1) | AZ1 §5 | — |
| J24 gone against lapse | the split is right in form; the lapse is not what passes the depressed man; **the vigil fails in every arm** (lapses chain) | AZ2 §3; X2, X3 | a lapse that ends observably; hierarchical live rows |
| J25 protest | **closed:** every spell ends by her protest, at a median latency of 7–11.5 on fresh seeds, from a continuous learned τ | X2, X3 | — |
| J27 never leaving | the poor over-read is gone with the integrated slope; **the kept form never tests a rich world it is unsure of** | findings 5, 6 | draws judged on information, or VOI in the re-solve |
| J28 the stop | the cut halves the never-stopper error in the join; **π_R 0.4 is a model misread, not youth length**; one prior trades the repairer against the never-stopper | findings 2–4 | π_R jointly with phase length; λ₀ fixed; both gates on one prior |
| J30 the draws | they explore now (sd 0.09–0.19), but were dropped on a loss rule | finding 5 | judge them on information |
| **J31** (new) | one youth for the round: the two slots fitted two different populations | finding 10 | one youth, run once on the join, shared |

---

## Toy discipline, per design

| | Prior hashed before results | Fresh test seeds | Poor and rich | Baselines | Margins before the run | Headline on the final version | Post-hoc changes |
|---|---|---|---|---|---|---|---|
| AZ1 | yes (world df62b286…, prereg 766fdf59… / 0e2d97bd…, prior f0efe77e…) | yes, 11780–11785 | yes | rule, TS0R, NOMISS, CML, LE, LX, B | yes | **no: the tested Z1 lacks radj** (finding 1); no verdict moves | p0–p4 listed; the radj wiring was not |
| AZ2 | yes (world f63b70af…, prereg f71d1970…, prior 4431d61e… after p2) | yes, 11800–11803 | yes | rule, TAU3, NOLAPSE, SR0, L∞, B | yes | yes; the attribution of π_R to youth length does not hold (finding 2) | p0–p3 listed; p2 worked against its own G3 |

**My own post-hoc list (CAZ1).**
- (c1) The radj finding came from code reading before the prereg, and is stated in it.
- (c2) ana.py was written during the runs. Its contrasts are the prereg's.
- (c3) In my smokes the life length went 150 → 160, and dep_course was dropped from smokes (summ_row needs more steps). No test life is affected.
- (c4) a_pir.py (A1) is read-only.
- (c5) My AZ1 arms run at AZ1's γ 0.99; az2 and jc run at AZ2's 0.98/0.995. Contrasts across those are marked.
- (c6) On 4 worlds, G1 and G2 rest on 2 rich or 2 poor worlds each. I read them as directions where n = 2.

---

## The operator's switches (reported neutrally; nothing decided)

- **`hostile.binds`, `bond.any`, `letgo.operator`, L27, `ache.ages`, `mourn.drains`:** held at each design's neutral row; not read.
- **`own.time`, `detach`, `protest.valued`:** context only (below).

---

## Hand-set values and rules (the learning rule), with repairs toward learning

| Design | Item | Kind | Repair toward learning |
|---|---|---|---|
| AZ1 | QMDP leaf; absence CE in the plan; age-table entry; lag-context guard steps skipped (inherited) | rules (4) | as AZ1 §9 |
| AZ1 | the cut; R takes the warm row's adjustment (described, not wired) | rules (2, AZ1's) | the joint (his state, e_a) posterior; an after-absence coefficient per row by EB |
| AZ1 | τ prior and grid; fit grids; row-prior form; the youth (700 steps, ε, w_I); absence EB not refit | own (5, AZ1's) | as AZ1 §9 |
| AZ1 | σ_n; onset reader; re-solve cadence; quadrature; γ, T, w_I; AY2's supports; warm-up | own (7 + 1 oracle, inherited) | as AZ1 §9 |
| AZ1 | **the draws judged on loss** (a test rule that removed exploration) | listed under failed checks [caz1] | judge them on information yield |
| AZ2 | QMDP leaf; absence CE; age-table entry (inherited); one-step protest evidence; lapse returns to warm 0, R does not lapse | rules (5) | as AZ2 §9 |
| AZ2 | τ/q grids; EB hyper-bounds (at the bounds); innate protest law; lapse supports; ρ_G support; age blocks; the youth at 600; flat Dirichlet (p2); youth setting; ED spread support | own (10, AZ2's) | as AZ2 §9 |
| AZ2 | inherited supports, R-lag, γ / T / w_I, product prior, ED truncation, silence clock, member roles, AY1's exposure priors | own (13, inherited) | as AZ2 §9 |
| AZ2 | **λ₀ from the design's own youth** (a bar that moved 0.0058 → 0.0123) | own [caz1] | fix λ₀ across rounds as a test parameter |

---

## Per-design table (no averaging)

| Design | Rules | Own values | Failed checks | Fatal | My sharpest finding |
|---|---|---|---|---|---|
| AZ1 | 6 | 13 | **8**: AZ1's 6 (G1, G2, G3, twin, cycler, policy proper), plus the untested radj (the described Z1 was never run in an adult) and a kept form that cannot explore (11900 rich never left in any arm on its prior) | no | Honest doubt without exploration: on a rich world she never tests leaving, and her belief stays at the prior all life. |
| AZ2 | 5 | **24** (AZ2's 23 + λ₀ as a moving bar) | **6**: AZ2's 5 (G5, G4, policy proper, total, twin), plus the π_R attribution (youth length is not the cause: 2/3 men read more 0.4 at 1,200 steps) | no | One prior buys the repairer and costs the never-stopper. With AY2's π_R, the poor repairer fails at a fixed λ₀ (median 171). |

**Fatal: 0. Serious: 4.**
- AZ1's kept form does not explore.
- π_R's misread is not youth length.
- One prior trades G3 for G4.
- The join's rich repairer.

**Minor: 3.**
- radj unwired, with a null effect.
- λ₀ as a moving bar.
- Two youths, not one.

---

## Picks

- **Most original: AZ2.** It gives a continuous protest law learned by empirical Bayes with an exact one-step likelihood. It is the round's one resolved learned effect, and on fresh seeds she calls him once, within a few steps of when he can answer.
- **Boldest: AZ1.** It threw away the step prior that made the line's best rich-world result possible, accepted honest doubt and failed its gates for it. It then refuted the critic's own mechanism with an oracle probe.

---

## Strongest line for round BA (deepen only; 2 designers, 1 critic)

**The line:** the join J of this critique (jc/caz1_join.py: AZ1's AZMind first, on AZ2's AZMind, on CAY1's Z). It runs on AW1's room world and operator, with the L∞, L∞ε and B oracles (2,400-step warm-ups), AT1's table, AP1's trunk and AP2's otherness reader, and library v2.
- **One youth, run once on J and shared by both slots:** 72 men, 1,000 steps, the fine member on, on fresh seeds. Slot BA1 runs it first and hashes it; BA2 reads it.
- **λ₀ fixed at 0.0058** (AY2's) as a test parameter across rounds.

**Slot BA1: what leaving and his stop tell her, on the join (AZ1 deepened).**
- **Exploration that finds out.**
  - Keep the draws (or price information in the onset re-solve, via w_I on e_a), and judge them on information yield (the away sd and bias by quarter), not on loss.
  - Gate: in every rich world she leaves ≥ 0.5 of harsh phases by Q2.
- **π_R read honestly.**
  - π_R as a Beta on the bank, integrated jointly with each man's warm-phase length.
  - Report every youth man's π_R evidence against his kind.
  - Gate: plain men's summed evidence ≤ 0, and Q1 P(stopped) < 0.1 at the never-stopper.
- **eh on the quiet, unaddressed class**, checked against the probe. Gate: poor bias ≤ 0.1.
- **radj** as a learned per-row after-absence coefficient, or dropped.

**Slot BA2: his endings on the join (AZ2 deepened).**
- **The repairer and the never-stopper on one prior.** Trace the join's rich repairer: the cut's "overdue onset only when present", and the harsh-row prior's hold on the forecast. Gate: median F ≤ 100 per side at λ₀ 0.0058, and the never-stopper < 0.1, on the same prior.
- **The vigil:**
  - a lapse that ends observably (l_out credited only from lapses whose end she saw);
  - hierarchical live-row answer rates;
  - gone men seen gone in the shared youth.

  Gate: G5 4/4.
- **The protest law's q as a mixture with a point mass at 1, by EB.**
- **Policy proper** by quarter, against L∞ and L∞ε built on J.

**Is a new-directions round needed?** No. Every failure has a repair inside the join.

---

## Candidate questions for the operator

**None new.** Nothing found this round is the operator's to decide. Three context notes go beside existing switches; none asks anything.
- **Beside `protest.valued` (context only):** on fresh seeds, in the neutral row, every spell ends by her one protest, at a median of 7 steps (AZ2) and 11.5 (the join) after the silence age from which he can answer. The age is learned. Whether protest should also be valued in itself is unchanged.
- **Beside `detach` (context only):** in every arm she does not let go of a man who has gone silent for good. Her model reads him as "lapsing, back soon", and she bids into his silence 6–74 times per 100 late steps. What her model releases is still learned, here wrongly. The switch's question is unchanged.
- **Beside `own.time` (context only):** with an honest population prior and no exploration, one woman in a rich world never learns that time away from him is safe (0.00 of his harsh phases left; B 1.00). The others learn it in the first half. This is a learning failure the search is repairing (slot BA1), not a reading of the switch.

How sure she is that leaving helps, whether his warm phase has ended for good, and when a silence is a lapse are not put to the operator. All three can be learned (slots BA1 and BA2).
