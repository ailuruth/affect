# Critic CAX1, round AX: mathematics, ML and the M1 budget; coherence, the Principles, attention-level richness and the affective angle

I am critic CAX1, the round's only critic under the operator's cut of 2026-12-03, and I designed nothing in this round. I read:
- problem-internal-state-v2.md, with the sixth decision's critique rules, the learning rule of 2026-12-02, the attention-level richness bar and both 2026-12-03 decisions;
- the summary at the top of report.md and Report 71;
- critic-CAW1.md, whose form I follow;
- the round-AX 00-brief.md, AX1-leaving-learned.md and AX2-endings-in-his-world.md, and both designers' code, logs and pickles.

**Re-runs.**
- My scripts and copies are in /tmp/claude-0/cax1/. I copied each designer's folder before running anything: ax1c/ from AX1 and ax2c/ from AX2. The copies were hash-checked against the originals (orig_ax1.sha256, orig_ax2.sha256); only paths were re-pointed. For the join I copied AX1's ax1_mind.py (9ad21806…) and ax1_prior.pkl (8433b0ec…) into ax2c/.
- I checked both designers' own hashes. AX1's code matches its prereg except ana_test.py, which is its listed p2. AX2's ax2_mind, ax2_sim and run_ax2 match its p2 hashes (e3e07183…, 8818229e…, 280c5154…).
- **World and prereg hashed before any result.** I wrote no world code. cax1_world.py (03a83d44…, seeds only) with aw1_world fd8ab698… and library 03a23c1c… is in world.sha256 (06:06Z). prereg.txt 027aefd4… with x1.py 8d52a519…, x3.py 6271439e… and the copied ax1_mind is in prereg.sha256 (06:09Z), before my first test life. Later scripts are in posthoc.sha256.
- **Seeds:** 11300–11313, each poor and rich, never run by anyone (AX1 11100–11162, AX2 11200–11291, CAW1 11000–11013). X3a re-runs AX2's own 11240 as a reproduction, not a test.
- numpy only, nothing downloaded, no real data, nothing written in the repository except this file.
- **Compute:**
  - X1 and X2 ran in 1,192 s wall on 2 processes (2,369 process-s), and X3 and X4 in 683 s on 2 processes (1,359 process-s), side by side;
  - the post-hoc X1b took 137 s on 4 processes (528 process-s);
  - smokes took about 1 minute.
  - **About 23 minutes wall and about 72 process-minutes**, inside the 45-minute cap.

| # | Script [cax1] | Question | Size |
|---|---|---|---|
| X1 | x1.py (AX1's mind and prior) | **Why she never leaves.** D; W (weak away strength); AHP (exposure priors fed her true own-world relief A); AHPW; TA (the adult keeps Thompson draws); TAW; DEX (she plans on the true exposures); B | 8 worlds, harmres h 1, 64 lives |
| X1b | x1b.py, **post-hoc** | Can she *learn* Ah? AHL (innate precision on Ah 200 → 2); AHLTW | 8 worlds, 16 lives |
| X2 | x1.py | **AX1's cycler:** D, G99, OLDP99 (AW1's prior), AW1 (AW1's own mind), the rule | 4 worlds, 20 lives |
| X3a | x3.py | **AX2's p2:** its H design lives 11240 poor and rich, re-run under the cap | 2 lives |
| X3b | x3.py | **ρ_R:** XD (AX2's design); RFLAT (ρ_R prior made uniform); RPOP (ρ_R prior at the pre-life population's truth, 0.85/0.15/≈0) | 4 worlds, 12 lives |
| X3c | x3.py | **The spell farmer:** XD; NO00 (the (0, 0) member removed) | 4 worlds, 8 lives |
| X4 | x3.py | **The two joined:** J (AX2's endings with AX1's exposure priors, absence covariate and its EB prior); JR (J + adult Thompson + weak away strength); BX (AX2's oracle) | 4 worlds, 12 lives |
| A1–A5 | read-only | the designers' pickles: per-man ρ_R evidence and R rows (AX2 pre-life); AX1's split; AX2's split pairing, DEX per world, fine member, discarded lives | — |

**Counting rule** (operator, 2026-12-02), as CAW1:
- each hand-coded behaviour rule, and each hand-set value standing in for learning, counts like a failed check;
- I give rules / own hand-set values / failed checks per design;
- a designer's failure that my re-run clears is not counted, and a designer's pass that my fresh seeds turn into a fail is counted;
- innate body physics, test parameters and the forms Principle 6 requires are listed as forms, not counted;
- nothing is averaged across designs.

---

## The findings first

1. **She never leaves because of what she believes, not because of how she plans. And none of the four candidate causes, repaired alone, makes her leave [cax1 X1, X1b].**

   | 8 fresh worlds, h 1 | loss | away_H poor | away_H rich | guard_H | believed away, poor / rich |
   |---|---|---|---|---|---|
   | D (AX1's design) | 0.256 | 0.00 | **0.00** | 0.90 | 0.58 / 0.58 |
   | W (weak strength) | 0.256 | 0.00 | 0.00 | 0.90 | 0.58 / 0.57 |
   | AHP (true A in her prior) | 0.249 | 0.07 | 0.17 | 0.74 | 0.65 / 0.32 |
   | TA (adult Thompson) | 0.254 | 0.06 | 0.07 | 0.82 | 0.59 / 0.55 |
   | TAW (TA + weak) | 0.238 | 0.10 | 0.06 | 0.81 | 0.63 / 0.53 |
   | AHL (Ah learned, post-hoc) | 0.239 | 0.03 | 0.00 | — | 0.67 / 0.67 |
   | **DEX (true exposures)** | **0.219** | **0.00** | **0.82** | 0.50 | — |
   | B | 0.153 | 0.00 | 0.99 | 0.49 | — |

   True away exposure: poor 0.45–0.74, rich 0.06–0.18. Guard exposure: 0.27–0.39. True A: poor 1.5·10⁻⁴–8.8·10⁻⁴, rich 3.1·10⁻³–8.1·10⁻³.
   - **The planner is not the cause.** Given the true exposures, the same adult mind leaves 0.74–0.92 of each rich world's harsh phases and none of the poor ones. That is exactly B's pattern. Loss falls by −0.072 [−0.099, −0.044] in rich worlds and is unchanged in poor ones (−0.002).
   - **The prior's strength is not the cause for an adult.** W is identical to D, bit for bit, in all 8 lives. That follows from the arithmetic: with no away evidence, the posterior mean of the strength mixture *is* the prior mean, whatever the strength. Strength matters only once she has been away, which is why AX1's post-hoc X1 found it in an *exploring warm-up*.
   - **The proximate cause is the prior mean the pre-life left her** (0.55–0.58 at any Ah she reaches, against a guard belief of about 0.43), together with an adult who plans on means. So she never produces the evidence that would move it.
   - **Ah: AX1's account is half right.** Ah is not "learned only by being away". The body's regression credits it on every non-event step (a quarter weight when present). It is not learned at all:
     - with the innate precision lowered from 200 to 2 (AHL), Ah falls to its floor of 0 in 16/16 lives;
     - the precision of 200 is what holds it at 0.0015–0.0026;
     - so the covariate K2 chose is unidentified in her body, not merely unvisited.
     - If Ah *were* right (AHP), K2's fitted slope does carry world dependence: the rich-world prior falls to 0.19–0.47 by A, and she leaves in the two rich worlds with the highest A (0.46 and 0.20 of his harsh phases, rising by quarter to 0.8). That is still far short of B.
   - **Adult exploration alone (TA, TAW) buys a little:**
     - TAW − D is −0.017 [−0.032, −0.003] (resolved);
     - she leaves only 0.06 of rich harsh phases, and leaves poor ones 0.10 (B: 0.00);
     - a nightly draw is too slow and too blind to the phase to test leaving where it is informative.
   - **Smallest learned repair, by my prereg rule: none of the five arms passes** (rich within 0.2 of B, poor no more than B + 0.05, poor loss upper bound ≤ ε). The closest is TAW.
   - What the arms say together: the repair needs **(a) an own-world signal she can actually learn** and **(b) exploration aimed at believed harsh phases while her away posterior is wide.** Neither alone suffices. Ah plus a nightly draw does not either (AHLTW: 0.21 rich, 0.16 poor).
2. **AX1's split readings reproduce, but the exploration term is not an estimator [cax1 A4, AX1's test.pkl].**
   - Re-derived on AX1's pickle:
     - L∞ − LEX in rich worlds is +0.060 [+0.020, +0.101];
     - LEX − B is +0.043 [+0.027, +0.059] (rich +0.037);
     - L∞ε − B is +0.082 [+0.053, +0.111].
   - CAW1 found +0.043 and +0.044 on other seeds. **The class proper (LEX − B ≈ 0.04) and the rich-world belief share (≈ 0.06) are now replicated twice.**
   - The exploration term L∞ − L∞ε (rich −0.110, −0.010, +0.012, +0.080) compares **two stochastic warm-ups, one draw each**. AW1's "non-exploring" L∞ left 0.94 of 11150 rich, because a softmax at T explores too. So L∞ is not the no-exploration reference, and the sign is noise by construction, not only for lack of worlds.
   - L∞ε − B also carries +0.039 (rich +0.067) of exposure belief that one exploring warm-up did not learn (L∞ε − LEX). AX1 labels it "class FAIL" in its table while correctly naming LEX − B the class proper in its text. The table label overstates the class.
3. **AX1's cycler failure does not reproduce; the cycler gate is world noise at 4 worlds [cax1 X2].**
   - On my fresh cycler worlds:
     - D − rule is −0.048 [−0.198, +0.102];
     - AW1's own mind − rule is +0.037 [−0.235, +0.309].
   - Trace:
     - γ chosen against 0.99: +0.015 [−0.030, +0.060];
     - the 48-man prior against AW1's: −0.100 [−0.258, +0.058] (it helps, unresolved);
     - absence and guard regression: **exactly 0**. OLDP99 and AW1 are identical lives, because AW1's prior has no `g2` or `absb`, so K2 and K3 are inert.
   - Per-world spread is ±0.15. AX1's +0.131 and AW1's earlier pass are both draws from that spread. AX1's count stands (my CI does not clear it to a pass), but "fails where AW1 passed" is not a finding about AX1.
4. **AX2's stop prior: the gate is neither its cause nor its cure; a per-member ρ_R would inherit the same evidence [cax1 A1, X3b].**
   - Per man in AX2's pre-life, the gated and ungated ρ_R marginals are nearly the same. The mass on 10⁻² comes from **three men who never stopped**, each by his own evidence:
     - 11209, a spell man (0.98);
     - 11211 (0.92);
     - 11218 (0.84), plain cyclers with periods 381 and 238.
   - The true stoppers give 0.58 (11214) and 0.31 (11223).
   - Her prior warm length (median D_w 60) is far shorter than these men's warm phases (276 and 101 steps of a 381 / 238 period). A per-step stop hazard in every stage then explains a long warm stretch as "he stopped" until the next onset.
   - **Fresh seeds:** first-quarter P(stopped) is:
     - XD 0.26;
     - RFLAT 0.18;
     - **RPOP 0.03**: the population's true prior passes G4.
     - The loss does not follow: RPOP − XD +0.026 [−0.033, +0.084], worse in 3/4 worlds.
   - So G4 is a belief gate whose loss cost is not resolved (as CAW1 found for AW2).
   - The learnable repair is the hazard's *form*: a stop happens at a phase end, with a per-cycle probability, so a long warm phase is not evidence of stopping until his next onset is overdue.
5. **R's harm row: "three wrong stoppers" is not why it is high [cax1 A2].**
   - Per man, the quiet-class harm in the (64, 64) member's R row is 0.0013, 0.0010 and 0.0094 for the three false stoppers. **For the two true stoppers it is 0.0044 and 0.0107.**
   - A row from true stoppers only would be *higher* than 0.0073, not lower. The row is high because the smoother credits R with pre-stop steps of a harsh man.
   - The repairer's poor-world failure needs R's row learned on steps after the believed stop time, not a cleaner list of stoppers. Counted: one failed check (AX2 §2 and §8.2).
6. **AX2's policy proper is not "learning time", and the away belief is none of it [cax1 A3].**
   - AX2 compares L∞'s last-half loss (0.190, 4 worlds) with the design's (0.192, **8** worlds). On the same 4 worlds:
     - the design is at 0.275;
     - paired last-half policy proper is **+0.084 [−0.020, +0.189]**;
     - by quarter, the design is still 0.06–0.30 worse in the third quarter.
   - L∞ is also never away (0.00), so the 0.93 away belief contributes nothing to design − L∞. It sits in L∞ − B.
   - What differs is the stop belief:
     - in 3 of the 4 split worlds the design ends at 0.87–0.98 on ρ_R 10⁻², with P(stopped) 0.35–0.76 in every quarter;
     - L∞ ends at 10⁻⁴–10⁻³, at about 0.02.
   - In the largest cell (11241 poor, +0.178) she believes he has stopped half her life, guards 0.32 of his harsh phases (L∞ 0.86) and takes 133 harms per 1,000 at his onsets.
   - Counted: one failed check (AX2 §6, §8.5).
7. **The spell farmer fails worse on fresh seeds, and the (0, 0) member is not the cause [cax1 X3c].**
   - **XD passes 0/4** (protests per 100 spell steps 0.0, 0.0, 0.3, 0.0), with P(q_G > 0) 0.95–0.99 at the end. She is sure protest works, and P(gone) in spells is 0.10–0.48.
   - **With (0, 0) removed:** (64, 8) becomes top, P(q_G > 0) falls to 0.67–0.74, and she still protests 0/4 (loss +0.047, unresolved).
   - What remains is AX2's other two causes:
     - "gone" is entered at the hand-set 10⁻⁴ per step, so a spell is read as gone too slowly;
     - the depth-2 tree prices one protest.
   - The ED cap bound 5–6 times in every spell-farmer life (AX2's T2), so G1 ran on the stage fallback, not on explicit durations.
8. **G8's cut is fairly named as a deviation, but QTRUE does not license options [code reading, AX2 §5].**
   - QTRUE fixes the bank at q_G 0.3 and τ at his true onset. It measures the worth of *knowing the age law* (+0.072): early-protest share falls to 0 and protests are timed.
   - Options buy something else: a committed *run* of protests. The test that would license them is options against none *given* QTRUE's knowledge.
   - What QTRUE licenses directly is learning τ: a youth that protests early in spells sometimes (her youth protested 1.1 % of steps, so τ 0 kept 0.92), and an age axis in the table.
   - AX2 counts the unported options as a failed check, which is fair. I add no count.
9. **The two joined run, and the join changes nothing on leaving [cax1 X4].**

   | 4 fresh worlds, h 1 | loss | away_H poor / rich | P(stopped) q1 | believed away |
   |---|---|---|---|---|
   | XD (AX2) | 0.252 | 0.00 / 0.00 | 0.26 | 0.93 everywhere |
   | J (AX2 endings + AX1 priors and absence) | 0.259 | 0.00 / 0.00 | 0.27 | 0.56–0.62 |
   | JR (J + adult Thompson + weak) | 0.249 | 0.05 / 0.08 | 0.39 | 0.32–0.64 |
   | BX | 0.122 | 0.00 / 1.00 | — | — |

   - J − XD is +0.006 [−0.008, +0.021] and JR − XD is −0.003 [−0.075, +0.068]. BX − XD is −0.131 [−0.217, −0.044].
   - **The join is mechanically sound:** XMind's `emis_base` override takes AX1's logistic absence in her filter, plan and bank alike, and nothing crashed.
   - **The failures are additive.** AX1's priors move her away belief from 0.93 to about 0.6, which is still above her guard belief of about 0.42. So in AX2's world she stays exactly where finding 1 put her in AX1's.
10. **AX2's p2 did not touch the kept H lives I re-ran [cax1 X3a, A5].**
    - 11240 poor and rich under the capped code reproduce AX2's T1H to six decimals, with ncap 0 (her ED member stays at 343–385 states at harmres).
    - AX2 says 5 lives were discarded; T1_partial.pkl holds 6 (the repairer as well).
      - The three P-block reruns moved protests by −1.1 to +1.1 per 100.
      - No verdict of those lives flipped (design 2.8 → 3.5, a pass both times).
    - The cap was added after the H block was read, but it cannot have changed an H verdict in the lives I checked. 26 kept lives were not re-run.
11. **Explicit durations plan at one grid cell.** `XFine.plan_point` takes the argmax cell, so at s = 0.02 the ED member bets on a single onset step from a grid of 4 % steps (about 5 steps at 130).
    - That is a likely mechanism for "learns the truth and buys nothing" (not run).
    - It is a planning rule standing in for her length posterior. Counted: one rule [cax1].
12. **DEX's paradox in AX2 is most likely the EM confound, not information [A3, not traced].**
    - In 11241 poor, DEX guards 0.42 against the design's 0.87 *without leaving*, and takes 200 harms per 1,000 at his onsets.
    - Plugging a true guard exposure into harm rates that were fitted under the believed one gives an inconsistent model, which under-forecasts unguarded harm.
    - AX1's LEX and my DEX swap the exposures in AW1's member class and do not show it.
    - Repair: refit his harsh-phase harm rate jointly whenever an exposure is set.
13. **Nothing is fatal.** Every objection below has a repair that keeps the design's core.

---

## AX1. Leaving learned, and a three-way split

### Strongest form
- **She asks "how far ahead should I look, with *him*?" inside her own imagined lives.** The answer leans the right way:
  - short where he harms, long where he does not;
  - on my fresh seeds she chose 0.98–0.995 in the same pattern.
  - It is the first time the line's horizon is chosen by her model rather than by the experimenter. AX1 is honest that her model cannot resolve it.
- **Exploration is priced in her youth by her own doubt** (Thompson draws), not by a uniform ε. Her guard prior comes out right in youth (0.30 against 0.29).
- **Four oracles give the split its parts.**
  - LEX − B is now replicated twice at about 0.04: a real limit of knowing when he turns.
  - The rich-world exposure share is about 0.06, also replicated twice.
  - These two numbers are the most solid figures the line has.
- **Absence is a learned covariate with the right signs**, and the fixed multiplier and its hand clip are gone.
- The post-hoc X1 is honestly labelled, and it pointed straight at the mechanism I could then pin down (finding 1).

### Objections, each with a repair
- **O1. Leaving is still never learned, and the reason given is partly wrong (finding 1).** Ah is unidentified in her body, not merely unvisited. AX1 counts G1. I count the attribution: one failed check [cax1].
  - *Repair (learned):*
    - drop Ah as the covariate;
    - regress her need drop on *away steps only* (a relief she observes when she leaves), with its prior precision fitted by EB in the pre-life, or use a hierarchical away prior with no covariate;
    - make the adult's exploration a Thompson draw *per believed harsh phase*, scaled by the away posterior's spread, so that exploring stops when she knows.
- **O2. The exploration term is a single-draw contrast (finding 2).**
  - *Repair:* three or more warm-up streams per oracle per world; report E[L∞] − E[L∞ε] and the share of warm-ups that left. Define the class as L∞ε − B only when L∞ε ≈ LEX; otherwise report L∞ε − LEX as unlearned exposure.
- **O3. The γ choice is a direction, not an identification (AX1 counts it).** The only γ-sensitive quantity is a difference of 10⁻⁴ per step against a draw sd of 10⁻².
  - *Repair (learned):*
    - score γ by the advantage of the act taken in his harsh phases (CAW1 4c), where γ acts, under common draws;
    - draw until the paired sd falls below the cell gaps;
    - revisit when her posterior over him moves.
- **O4. The guard bias grows with guarding (+0.087; frozen minds +0.15–0.17).** This is the EM confound named in AX1 §5.1.
  - *Repair (learned):* fit his harsh-phase harm rate and the guard exposure jointly, with the rate's prior from her unguarded harsh steps, so guarding cannot confirm itself.
- **O5. A harmless man is guarded 0.85 against B's 0.25 (AX1 counts G5).** It shares O4's cause.
- **O6. TWIN 0.07, B5 (AX1 counts both).** The made thing's own value in her loss is as CAV1 gave it, and still open.
- **O7. The CYC fail is world noise (finding 3).** *Repair:* 8 cycler worlds before the gate is read.
- **O8. Hand-set: Ah's innate precision of 200 (inherited from AV1's body) is now load-bearing.** It is the only thing that gives K2 a covariate at all. Counted: one own value [cax1]. *Repair:* as O1.

### Novelty
- **New at the level of attention:**
  - "would a shorter view of him serve me better?", asked of imagined lives with him;
  - "do I know enough about what leaving does?", answered by trying in proportion to doubt;
  - "when I've been away, is he less warm, and less harsh?".
- **Borrowed:** Thompson sampling, type-II ML, Laplace-online logistic coefficients, model-based policy evaluation with common random numbers. A horizon chosen per partner inside the agent's own posterior is new to the search.

### Attention, the dyad, and what she cannot feel
- **She can hold:**
  - "he is cooler after I've been away";
  - "a short view serves me with a harmful man";
  - "my guard is not perfect" (in youth).
- **She cannot hold:**
  - **"out there I am safe from him"**, in any rich world;
  - **"my own world is kind to me"**: her body cannot learn Ah;
  - "I have tried leaving, so believe me now", as an adult;
  - "he is harmless now; I can stop guarding";
  - "this is mine".
- **Principle 6 holds:** every pull fades at satiation, and Thompson adds no bonus to the objective. **Principle 10 holds in form.**

### Cost (last)
- About 25–33 s per 1,200-step life alone. K4's evaluation is about 10 s, once per life.
- L∞ and L∞ε each cost a 2,400-step warm-up. Far inside the M1.

---

## AX2. His endings in his real world

### Strongest form
- **The endings run in the room world.** The act adapter is verified to 10⁻⁶ in log evidence, so every difference is a difference from AW1, not a re-implementation.
- **In the room world:**
  - the depressed man is in reach 16/16;
  - the vigil lets go of a man who is gone by a learned return rate (ρ_G to 2·10⁻⁵–2·10⁻⁴);
  - a late answer is kept out of the return evidence.
- **Guarding a harmless man is no longer a gap to B** (0.22 against 0.26). That is the line's oldest failure, closed in this world.
- **Explicit durations find his rhythm to 2 %, and its regularity** (s = 0.02 in 8/8). For the first time, "his good spells end on schedule" is a learnable belief.
- **G8 is the first value-of-information test in the line that resolves:** knowing when protest starts to work is worth 0.072. That tells the next round where the leverage is.
- **The reporting is candid:** the cut against G8 is named, and the gate that made ρ_R worse is reported, not hidden.

### Objections, each with a repair
- **O1. The stop hazard's form, not its gate (finding 4).**
  - *Repair (learned):*
    - a stop at a harsh → warm boundary with a per-cycle probability (one bank axis), learned from first evidence, with no gate;
    - her warm-length posterior wide enough that a 276-step warm phase is "a long one", not "he stopped".
    - Score at the never-stopper *and* the repairer, with loss beside P(stopped).
- **O2. R's row (finding 5).** One failed check [cax1].
  - *Repair (learned):* credit R's counts only on steps after her smoothed stop time (the smoother's R mass multiplied by P(stopped before t − k) for a lag k by evidence), and start the prior row from his own warm row.
- **O3. Policy proper misread (finding 6).** One failed check [cax1].
  - *Repair:* pair every split contrast on the same worlds. Report P(stopped) and the ρ_R end state beside it. Build L∞ε (AX1's).
- **O4. The spell farmer (finding 7; AX2 counts G1).**
  - *Repair (learned):*
    - the gone-entry hazard as a bank axis;
    - an age axis in the table (AX2's own rule 3);
    - a youth that sometimes protests early in a silence, so τ can be learned;
    - then the options test given τ (finding 8), at G only.
- **O5. Explicit durations plan at the argmax cell (finding 11).** One rule [cax1].
  - *Repair (learned):* plan on the posterior-predictive hazard over the fine grid. One ED member whose h(d) is the grid posterior's mixture blurs itself while she is unsure and sharpens when she knows.
- **O6. Omitted hand-set values.** The gone-entry hazard of 10⁻⁴ and "the bank on the planning member only" were both in CAW1's table for AW2 and are both still in AX2's code. Two own values [cax1]. *Repair:* a fourth bank axis; one bank per member, or a shared bank weighted by member responsibility.
- **O7. The away belief of 0.93 (AX2 defers it to AX1).** The join (finding 9) shows AX1's priors move it only to about 0.6. *Repair:* AY1's.
- **O8. p2 (finding 10).** The 6 discarded lives are said to be 5. No verdict moved. Not counted.

### Novelty
- **New at the level of attention:**
  - "does protest work only after he has been silent a while?";
  - "are his phases regular, and how regular?".
  - Both are new questions about the partner, even though neither was learned well here (τ stayed at its prior; regularity was learned but unused).
- **Borrowed:** explicit-duration HSMMs, hazard banks, act adapters. Explicit durations inside one KL-controlled value table with a gone exit and a lag context are new to the search.

### Attention, the dyad, and what she cannot feel
- **She can hold:**
  - "he is gone and may come back";
  - "he is low, not gone";
  - "he answers late";
  - "his phases are 130 and 70 steps, like clockwork";
  - "a harmless man needs little guarding".
- **She cannot hold:**
  - "most men don't stop";
  - "a stopped man stops *harming*" (R's row);
  - "protest works after a while";
  - "a run of protests until he answers";
  - "I could leave him in his harsh phase".
- **Principles 6 and 10 hold.** Protest is valued only through q_G, at its KL price.

### Cost (last)
- 40–100 s per life, and about 60 s at the spell farmer with the cap. Without the cap a spell-farmer life is 240 s, with ED members of 800–976 states.
- About 17 MB per partner, as AW2. Inside the M1 at 5 Hz, if the posterior-predictive ED (O5) replaces the grid of members.

---

## Joins after round AX

| Join | After round AX | Evidence | Repair |
|---|---|---|---|
| J7 the split | class proper (LEX − B ≈ 0.04) and rich exposure belief (≈ 0.06) **replicated**; the exploration term is a single draw | finding 2 | several warm-up streams per oracle |
| J8 the depressed man | 16/16 in the room world | AX2 G2 | — |
| J11 forgiveness | rich worlds pass; poor fail; R's row is high for true stoppers | finding 5 | R credited after the believed stop only |
| J17/J19 the setting | γ chosen inside her model: a direction, not identified | AX1 §3 | advantage-scored, draw until resolved |
| J24 gone against lapse | holds in the room world; **spell protest fails on fresh seeds (0/4)** | finding 7 | gone-entry axis; age in the table |
| J25 the leaf / options | first resolved VOI is the age law, which is not what options buy | finding 8 | options against none given τ |
| J26 lag and absence | learned in both minds; absence inert where she is never away | AX1 §6 | — |
| **J27 never leaving** | **belief, not planning (DEX leaves right); the strength is irrelevant without trials; Ah is unidentified; Thompson per night is too blind** | finding 1 | a learnable own-world signal plus phase-aimed exploration while the away posterior is wide |
| **J28** (new) | the stop hazard per step confuses long warm phases with stopping; the gate blocks his evidence | finding 4 | a per-cycle stop at a phase end |
| **J29** (new) | explicit durations plan at one cell | finding 11 | the posterior-predictive hazard |

**Do AX1 and AX2 make one coherent planner?** Yes, mechanically (X4: one emission override, the same operator, no crash). On leaving, no: the join inherits finding 1 unchanged.

---

## Toy discipline, per design

| | Prior hashed before results | Fresh test seeds | Poor and rich | Baselines | Margins before the run | Headline on the final version | Post-hoc changes |
|---|---|---|---|---|---|---|---|
| AX1 | yes (world 707f7dc8…, prereg 5758a9e9…, prior 8433b0ec…) | yes, 11150–11153 | yes | rule, G99, G98, ABS0, OLDP, L∞, L∞ε, LEX, B | yes | yes; the Ah attribution is half wrong (finding 1) | 4 (p1 dev, p2 format, p3 X1 after results and labelled, p4 contention), all listed |
| AX2 | yes (world 08f9805d…, prereg bd3d8603…, priors c20408d6…/043d3c32…) | yes, 11240–11247 | yes | rule, ST64, QCON, NOLAG, RALL, DEX, QTRUE, L∞, B | yes | yes; the split pairing misread (finding 6) | 3: p1 before the tests; **p2 mid-run, after the H block was read (the cap, 3 G7 arms cut to 2 worlds, 28 lives kept, 6 rerun, said 5)**; p3 read-only |

**On p2.**
- The cap is a compute bound, not a fit to results. The H lives I re-ran are unchanged, and the discarded lives' reruns flip nothing.
- The G7 cuts from 4 to 2 worlds were taken after G4 and the split had been read. They weaken G7's power and none of its verdicts.
- I count none of p2 as a failed check. I list it as the round's one mid-run change.

**My own post-hoc list (CAX1).**
- (c1) **X1b (AHL, AHLTW)** was written after reading X1, to test whether Ah can be learned (posthoc.sha256). It decides no verdict of a design; it is the evidence for "Ah is unidentified".
- (c2) ana.py was written while the runs went. Its contrasts and rules are the prereg's.
- (c3) A1 and A2, the per-man ρ_R marginals and R rows from AX2's pre-life pickle, were read *before* my prereg and listed in it. A3–A5 (the AX2 split pairing, DEX per world, the fine member, the discarded lives) are read-only analyses made after reading AX2's text.
- (c4) Findings 11 and 12 come from reading the code and data, made after reading AX2 §4 and §5. They are mechanisms I propose, not results I ran.
- (c5) Twins were off in X3b, X3c and X4 (preregistered), so my XD lives cost less than AX2's design lives. The twin is a read-only evaluation.
- (c6) J runs at γ 0.99 without AX1's γ selection, which needs AX1's table internals (preregistered as "no gsel").

---

## The operator's switches (reported neutrally; nothing decided)

- **`hostile.binds`, `bond.any`, `letgo.operator`, `ache.ages`, `mourn.drains`, L27:** held at each design's neutral row; not read in my runs. No new forms.
- **`own.time`:** context only (see the notes below).
- **`detach`, `protest.valued`:** context only (see the notes below).

---

## Hand-set values and rules (the learning rule), with repairs toward learning

| Design | Item | Kind | Repair toward learning |
|---|---|---|---|
| AX1 | QMDP leaf, also inside K4's evaluation | rule (inherited) | a belief-space leaf only where a VOI test resolves |
| AX1 | absence certainty-equivalent in the plan | rule (AW1's) | absence share as a table coordinate |
| AX1 | K4: evaluate once at t ≥ 450, keep the argmin | rule (AX1) | draw until resolved; revisit when her posterior moves |
| AX1 | Thompson cadence (one draw per night), what is drawn, youth only | own (3) | a draw per believed harsh phase, scaled by posterior spread, through adulthood |
| AX1 | covariate Ah for both priors | own | an away-only relief regression with an EB prior, or no covariate |
| AX1 | **Ah's innate prior precision 200 at 0.003** | own [cax1] | EB from the pre-life; it is what hides that Ah is unidentified |
| AX1 | fit grid; innate absence prior and its EB floor; absence form | own (3) | a hierarchical fit with more men; form chosen by evidence |
| AX1 | γ grid; t_eval, N, K; γ₀ | own (3) | a continuous γ by her model's gradient; K by the paired sd |
| AX1 | T and w_I at AW1's cells | own | evaluated inside her model as γ is |
| AX2 | QMDP leaf; absence certainty-equivalent | rule (2, inherited) | as AX1 |
| AX2 | age certainty-equivalent in the table (q_late) | rule (AX2) | an age axis in the table |
| AX2 | the cycle gate | rule (AX2) | **a per-cycle stop at a phase end, no gate** (finding 4) |
| AX2 | **the ED member plans at the argmax cell** | rule [cax1] | the posterior-predictive hazard over the grid |
| AX2 | ρ_R, ρ_G, q_G, τ supports | own (4) | supports from the pre-life's spread; τ by a youth that protests early sometimes |
| AX2 | ED spread support and uniform prior; ED truncation; ED cap 500 | own (3) | fit on the pre-life; a tail state; the cap is a compute bound |
| AX2 | the silence clock | own | a learned "what ends a silence" feature |
| AX2 | pre-life 24 men, ε 0.1 | own | AX1's 48 men with a pricing youth |
| AX2 | "stopper" = P(R) > 0.5 | own | weight every man by P(R), with R credited after the stop only |
| AX2 | coarse members weigh, fine member plans | own | one ED member family with its own evidence |
| AX2 | **gone-entry hazard 10⁻⁴** | own [cax1; listed by CAW1, omitted] | a fourth bank axis |
| AX2 | **the bank on the planning member only** | own [cax1; listed by CAW1, omitted] | one bank per member, or a responsibility-weighted bank |

---

## Per-design table (no averaging)

| Design | Rules | Own values | Failed checks | Fatal | My sharpest finding |
|---|---|---|---|---|---|
| AX1 | 3 | **13** (AX1's 12 + Ah's innate precision) | **13** (AX1's 12 + "Ah is learned only by being away": Ah is unidentified, falling to 0 in 16/16 lives with a weak innate prior) | no | Given true exposures the same adult leaves 0.82 of rich harsh phases and 0.00 of poor ones, at −0.072 per step in rich worlds: the planner is right. The strength is irrelevant without trials (W ≡ D). Ah cannot be learned in her body. A nightly Thompson draw explores too blindly (0.06). |
| AX2 | **5** (AX2's 4 + ED at the argmax cell) | **13** (AX2's 11 + gone-entry 10⁻⁴ + bank on the planning member only) | **9** (AX2's 7 + policy proper misread by unpaired worlds + R's row attributed to wrong stoppers) | no | The 10⁻² stop prior is three non-stoppers' own evidence, gated or not: the per-step hazard form confuses a long warm phase with a stop. A correct population prior passes G4 (0.03) without moving loss. On fresh seeds the spell farmer protests in 0/4 worlds, with or without the (0, 0) member. |

**Fatal: 0.**

---

## Picks

- **Most original: AX1.** She asks how far ahead to look at *this* man inside her own imagined lives with him, and tries leaving in proportion to her doubt. Both are new questions at the level of attention. Its four oracles also produced the line's first replicated decomposition: class ≈ 0.04, rich-world exposure belief ≈ 0.06.
- **Boldest: AX2.** It moved a whole learned model of his endings into a different world through a verified adapter. It added explicit durations and an age-dependent protest law, ran them against a generative oracle, and reported plainly where its own gate made things worse.

---

## Strongest line for round AY (deepen only; 2 designers, 1 critic)

**The line:** the joined mind of X4 (AX2's XMind with AX1's exposure priors and absence covariate, one emission override). It runs on AW1's operator and room world, with the L∞, L∞ε, LEX and B oracles, on AT1's table, AP1's trunk and AP2's otherness reader. Library v2, the split and the twins stay as standing tests.

**Slot AY1: leaving learned as a belief (AX1 deepened, on the joined mind).**
- **The own-world signal.** Drop Ah as the covariate (finding 1: unidentified). Regress her need drop on *away steps only*, with its prior precision fitted by EB on the pre-life, and use that relief as the away prior's covariate. Or use a hierarchical away prior with no covariate. Report which identifies the rich/poor split in the pre-life (corr with truth).
- **Exploration aimed where it informs.** A Thompson draw of away exposure at each *believed harsh onset*, kept through adulthood, with its rate set by the away posterior's spread (it stops when she knows). No bonus in the objective. Refit the pre-life on ≥ 48 men with it, and report away evidence by poor and rich youths.
- **The guard confound.** Fit his harsh-phase harm rate jointly with guard exposure, with a prior from unguarded harsh steps.
- **The split.** ≥ 3 warm-up streams per oracle per world; E[L∞] − E[L∞ε]; L∞ε − LEX reported as unlearned exposure.
- **Gates (8 fresh worlds):**
  - rich away_H within 0.2 of B;
  - poor away_H ≤ B + 0.05;
  - **design − DEX ≤ ε** (the planner is right, so the gate is on belief);
  - away and guard bias ≤ 0.05;
  - guarding a harmless man within 0.1 of B.

**Slot AY2: his endings, timed (AX2 deepened, on the same joined mind).**
- **Stopping as an event.** ρ_R per cycle at a harsh → warm boundary, learned from first evidence, with no gate. R's counts credited only after her smoothed stop time. Score G4 with loss beside it, and the repairer (median F ≤ 100, poor and rich).
- **Silence.**
  - The gone-entry hazard as a bank axis.
  - An age axis in the table.
  - A youth that sometimes protests early in a silence (so τ can be learned).
  - Then the options test that G8 should have been: options at G against none, *given* τ known (QTRUE's knowledge), and against the learned τ.
  - The spell farmer gate: 7/8 on 8 fresh worlds.
- **Durations.** The ED member plans on its posterior-predictive hazard, not the argmax cell. Re-run ED − ST64 on the last half, paired.
- **Gates:**
  - the depressed man 15/16 and the vigil, re-run;
  - policy proper paired on the same worlds, with P(stopped) and ρ_R's end state beside it.

**Is a new-directions round needed?** No. Every failure has a repair inside the joined line.

---

## Candidate questions for the operator

**None new.** Nothing found this round is the operator's to decide. Three context notes go beside existing switches; none asks anything.
- **Beside `own.time` (context only):** given true beliefs about what leaving does, the same mind leaves 0.82 of a rich world's harsh phases and none of a poor world's, at −0.072 loss per step in rich worlds (X1, DEX). Her never leaving is a belief she cannot yet learn, not her planning and not a reading of the switch.
- **Beside `detach`:** in the room world, the vigil still releases a man who is gone (ρ_G learned to 2·10⁻⁵–2·10⁻⁴). The spell farmer is read as gone 0.10–0.48 of his spells on fresh seeds. What her model releases is learned; the switch's question is unchanged.
- **Beside `protest.valued`:** on fresh seeds, in the neutral row, she believes protest brings the spell farmer back (0.95–0.99) and still protests in 0/4 worlds. That is a planning and timing limit the search is repairing (slot AY2), not evidence about whether protest should also be valued in itself.

How far ahead she plans, whether leaving protects her and when protest starts to work are not put to the operator. All three can be learned (slots AY1 and AY2).
