# Critic CAW1, round AW: mathematics, ML and the M1 budget; coherence, the Principles, attention-level richness and the affective angle

I am critic CAW1, the round's only critic under the operator's cut of 2026-12-03, and I designed nothing in this round. I read:
- problem-internal-state-v2.md, with the sixth decision's critique rules, the learning rule of 2026-12-02, the attention-level richness bar and both 2026-12-03 decisions;
- the summary at the top of report.md and Report 70;
- critic-CAV1.md, whose form I follow;
- the round-AW 00-brief.md, AW1-identified-setting.md and AW2-rhythm-to-the-end.md, and both designers' code, logs and outputs.

**Re-runs.**
- My scripts and copies are in /tmp/claude-0/caw1/. I copied each designer's folder before running anything: aw1c/ from AW1 and aw2c/ from AW2. Only paths were re-pointed.
- Hashes checked equal to the designers': library 03a23c1c… (both), aw1_mind ab574eba…, mind_aw2 3ef3374a…, aw1_world fd8ab698…, world_aw2 279acf4f…, aw1_prior.pkl ec6f2217…, prior_aw2.pkl dc0f7151…, AW1's setting.pkl b1ca6a64… (T 0.003, γ 0.99, w_I 0.03).
- **World and prereg hashed before any result.** I wrote no world code; both worlds are the designers' hashed files. prereg.txt 293091e8… with x2.py 70c3e228… and x3.py f532839d… at 06:33:35Z (prereg.sha256), before my first life. Later scripts are in posthoc.sha256.
- **Seeds:** 11000–11003 (X2) and 11010–11013 (X3), each poor and rich, never run by anyone (AW1 10800–10823, AW2 10900–10907, CAV1 10700–10716).
- numpy only, 4 processes, nothing downloaded, no real data, nothing written in the repository except this file.
- **Compute:** X2 279 s wall (1,081 process-s), X3 660 s wall (2,551 process-s), X1 analysis seconds. **About 16 min wall, about 61 process-minutes**, inside the 45-minute cap.

| # | Script [caw1] | Question | Size |
|---|---|---|---|
| X1 | x1.py (AW1's fit.pkl, analysis only) | **Is AW1's setting identifiable in this toy?** Contrasts in loss per step, power, regret bounds, her body's γ̂ against each life's best cell | AW1's 112 lives |
| X2 | x2.py (AW1's code, room world, AW1's setting) | **Does AW1's model-class gap come from exploration or from the class?** design, L∞, **LEX** (L∞ given the true exposures), **DEX** (design given the true exposures), **DPA** (design with a population-mean away prior), B | 8 worlds, harmres h 1, 48 test lives + 8 warm-ups |
| X3 | x3.py (AW2's code, AQ3Him, setting A) | **AW2's two prior failures and its options:** design, L, DEX, **APR** (away prior at the population mean), **APRR** (APR with ρ_R's prior marginal made uniform), **APRN** (APR without options) | 8 worlds, harmres h 1, 48 lives |
| X5 | — | AW2's mind in AW1's room world | **not run**: AW2's mind has 6 acts and AW1's world has 13. The adapter is a design task, not a critic's run. |

**Counting rule** (operator, 2026-12-02), as CAV1:
- each hand-coded behaviour rule, and each hand-set value standing in for learning, counts like a failed check;
- I give rules / own hand-set values / failed checks per design;
- a designer's failure that my re-run clears is not counted; a designer's pass or "inconclusive" that my fresh seeds turn into a fail is counted;
- innate body physics, test parameters and the forms Principle 6 requires are listed as forms, not counted;
- nothing is averaged across designs.

---

## The findings first

1. **AW1 read its own exposure tuple in the wrong columns. The mechanism it reports for the model-class gap is reversed [caw1, AW1's test.pkl, aw1_sim.py].**
   - `summ['ex']` is (guard, away) as her mind believes them; `summ['ex_true']` is (e_g, e_away) of the world. In the four h 1 test worlds:

     | world | believed guard | true e_g | believed away | true e_away |
     |---|---|---|---|---|
     | 10820 poor | 0.46 | 0.27 | 0.84 | 0.48 |
     | 10820 rich | 0.43 | 0.27 | 0.84 | 0.07 |
     | 10821 poor | 0.55 | 0.30 | 0.84 | 0.80 |
     | 10821 rich | 0.47 | 0.30 | 0.85 | 0.20 |

   - AW1 wrote that "guarding lets through 0.43–0.55 against a world value of 0.84" and that away was learned as "0.27/0.27/0.30/0.30". The 0.84 is her *away* belief, and the 0.27–0.30 are the world's true *guard* exposures. The room world draws e_g from U(0.2, 0.4) (av1_world.py, line 24).
   - **What is true:**
     - her guard exposure is biased *high*, by +0.16 to +0.26. This is the line's old bias, and it is larger here than in AW2;
     - **she believes going away barely protects her (0.84) in every world**, including rich worlds where away lets through 0.07–0.20.
   - My fresh worlds agree (X2, 8 worlds): guard bias +0.19 [+0.16, +0.22]; away bias +0.50 [+0.33, +0.66]; L∞ +0.17 and +0.59.
   - So the answer to the brief's question 2 starts from a corrected premise: **she does not over-trust guarding. She under-trusts leaving, and never tests it.**
   - AW1's §0, §5.4, §12 and §13 items 1–2 carry the error. Counted: one failed check.
2. **AW1's model-class gap is about one-third exposure belief and two-thirds class. In rich worlds it is half and half; in poor worlds it is all class [caw1 X2].**

   | 8 fresh worlds, h 1 | loss | away_H | guard_H | harms / 1000 |
   |---|---|---|---|---|
   | design | 0.159 | 0.00 | 0.90 | 15.4 |
   | L∞ | 0.157 | 0.00 | 0.89 | 14.9 |
   | **LEX** (L∞ + true exposures) | **0.138** | **0.42** | 0.48 | 11.1 |
   | DEX (design + true exposures) | 0.147 | 0.40 | 0.51 | 12.2 |
   | DPA (design + away prior at the population mean) | 0.164 | 0.43 | 0.44 | 15.5 |
   | B | 0.090 | 0.50 | 0.50 | 6.1 |

   | contrast (90 % paired t) | all 8 | poor 4 | rich 4 |
   |---|---|---|---|
   | L∞ − B (model class, level) | +0.067 [+0.045, +0.088] | +0.046 [+0.004, +0.087] | +0.088 [+0.078, +0.097] |
   | **L∞ − LEX (her exposure beliefs)** | +0.019 [−0.003, +0.041] | −0.006 [−0.040, +0.029] | **+0.043 [+0.037, +0.050]** |
   | **LEX − B (the rest of the class)** | **+0.048 [+0.038, +0.057]** | +0.051 [+0.027, +0.076] | +0.044 [+0.041, +0.048] |
   | design − L∞ (policy proper, level) | +0.002 [−0.013, +0.018] | −0.003 | +0.007 |
   | design − DPA | −0.005 [−0.027, +0.018] | **−0.029 [−0.042, −0.015]** | +0.020 [−0.018, +0.057] |

   - **By my preregistered rule the verdict is "mixed".** The exposure share is 28 %, not over half, and LEX leaves in his harsh phase in 4/8 worlds (all 4 rich, no poor).
   - **In rich worlds the exposure belief is half the gap.** Given the true exposures, her frozen mind leaves 0.84 of his harsh phase (B 0.99), and loss falls by 0.043.
   - **The other half, and all of the poor-world gap, is the class.**
     - In poor worlds B never leaves either: away is worse there.
     - B guards 1.00 of his harsh phase against her 0.88. It lands 8.8 harms per 1,000 against her 13.3, because it knows his phase and his pending answer.
     - That is CAV1's J26 seen from the other side: knowing *when* he turns harsh is worth more than any exposure.
   - **A population-mean away prior is not the repair (DPA).** She leaves in rich worlds (0.71) and gains +0.020 (inconclusive), but she also leaves in poor worlds (0.16), where away lets through 0.37–0.70, and loses −0.029 (resolved). The prior has to be conditioned on her world, as AV2's regression on her own-world relief A was, not merely be right on average.
3. **How the split should separate exploration from the class.**
   - L∞ learns under her own policy, so it inherits any act she never tries. By construction, L∞ − B cannot tell an exploration failure from a class limit. AW1 says so (§5.4), correctly.
   - **The repair is a third oracle, L∞ε:** the same warm-up life, but with information-priced exploration, or Thompson draws from her exposure posterior on the warm-up's acts. It is then frozen like L∞. The split becomes:
     - policy proper = design − L∞;
     - **exploration = L∞ − L∞ε;**
     - model class = L∞ε − B.
   - LEX is the upper bound of the exploration term (it knows the exposures outright). It costs one copy of the warmed mind, about 20 s per world.
4. **AW1's setting: not identifiable from 16 lives, and "flat" is not "indifferent" at the gates' scale [caw1 X1, on AW1's fit data].**
   - **Units.** One nat of SL is b̂ = 0.016 loss per step, nearly twice ε (0.009). AW1's "1.3 nats out of 16" is about 0.02 loss per step. The paired-contrast sd is 0.024–0.032 per step (0.074 for 0.995, from one life).
   - **Regret bound** (upper 90 % of each cell minus the best-mean cell, 0.98, in loss per step):

     | 0.985 | 0.99 (the gate cell) | 0.995 | 0.998 |
     |---|---|---|---|
     | +0.015 | **+0.018** | +0.050 | +0.012 |

     So **a flat posterior does not mean she would do as well anywhere in its range.** At gate precision the data allow a regret of up to 2× ε at the cell she was run at.
   - **Power** (80 %, two-sided 90 %, paired sd 1.93 nats): **255 paired lives for a 0.3-nat contrast; 74 for an ε-sized one (0.56 nats).** AW1's "about 100" is right in order and low by about 2.5× for its own 0.3-nat target. Dropping the cycler-rich outlier does not change the sd of the other contrasts.
   - **The optimum moves with the man.** Per-life slopes of loss on log horizon:
     - harm kinds prefer shorter horizons: harmbusy h 1 (+0.015, +0.006), real (+0.016, +0.014), cycler rich (+0.035);
     - silent (−0.006, −0.014) and busyreal poor (−0.013) prefer longer.
     - A one-way ANOVA by kind gives F 1.36, p 0.34; without the cycler, F 3.89, p 0.049 (post-hoc c1, so suggestive only).
     - **The pooled flatness is partly heterogeneity cancelling, not indifference.**
   - **Can the setting be read off her body? Not from these data.**
     - Her body's γ̂ is 0.986–0.993 per life. It is set by her body's physics and moves by 0.0002 across the planner's cells.
     - Its correlation with the life's best cell is r 0.01 (p 0.98).
     - The horizon that suits a life depends on *him* (harm wants a short one), and her body does not know him.
     - So "the setting from her body" is a prior centre, which is how AW1 used it, not an identification.
   - **What would identify it short of ~100 lives:**
     - **(a) model-based evaluation:** score each candidate γ inside her own learned model of each partner, with common random numbers over many imagined lives. It costs planner time, not world lives, and identifies the horizon her model believes best. A handful of paired world lives then checks it.
     - **(b) a horizon conditioned on the partner:** a learned γ per man, or per regime with a population hyperprior, since the optimum moves with the kind.
     - **(c) score only where γ acts:** her loss in his harsh phases and keep-on decisions, not the whole life; or the advantage of the act chosen, which removes the policy-free part of the variance.
   - The near-flatness is a finding only in a narrow sense: **within 0.98–0.998, in this world, the mean regret is ≤ 0.005 per step except at one life.** That supports "γ is not the lever"; it does not support "she does not need to know".
5. **AW2's two prior failures: the stop prior is an artefact and costs belief, not loss; the away prior is not what costs rich-world policy proper on fresh seeds [caw1 X3].**

   | 8 fresh worlds, h 1 | loss | away_H | guard_H | guard bias | P(stopped), first quarter |
   |---|---|---|---|---|---|
   | design | 0.194 | 0.00 | 0.87 | +0.070 | 0.34 |
   | L (known law) | 0.163 | 0.38 | 0.54 | 0 | 0.35 |
   | DEX (true exposures) | 0.197 | 0.25 | 0.64 | 0 | 0.33 |
   | **APR** (away prior mean 0.325) | 0.201 | **0.03** | 0.84 | +0.071 | 0.34 |
   | **APRR** (APR + flat ρ_R prior) | 0.200 | 0.03 | 0.87 | +0.071 | **0.12** |
   | APRN (APR without options) | 0.199 | 0.02 | 0.85 | +0.065 | 0.34 |

   - **The stop prior is a pre-life artefact.** Flattening ρ_R's marginal cuts P(stopped) in the first quarter at a man who never stops from 0.34 to 0.12 (−0.21 [−0.28, −0.15]). Loss at harmres is unchanged (−0.001). Its cost is in what she believes, and probably at the repairer (not run).
   - **The away prior alone does not explain rich-world policy proper.**
     - Rich worlds: design − L is +0.046 [+0.009, +0.082]; APR − L is +0.047. APR recovers −3 % of the gap.
     - With the mean-correct prior her away belief moves to 0.31–0.51, but her guard belief is 0.29–0.33, so away and guard look alike and she guards (away_H 0.01).
     - Even true exposures (DEX) recover only +0.009 [−0.031, +0.050] in rich worlds (about 20 %, inconclusive), with away_H 0.50.
     - AW2's own diagnostic (x_away.py, 4 worlds) used AV2's prior, which is *regressed on her world*. That prior is low in rich worlds, and that is a different mechanism from "fitted on more men".
     - Counted: AW2 §5.1's attribution ("rich-world policy proper is mostly the refitted prior") as one failed check.
   - **On fresh seeds, AW2's inconclusive results tighten:**
     - guard-exposure bias +0.070 [+0.053, +0.088]: **FAIL** (the lower bound is above 0.05). One failed check added.
     - design − L +0.031 [+0.012, +0.051]: above ε against the known-law oracle. Not counted, because AW2 already counts L∞ as not built and CAV1 showed L is no bound at T 0.003.
6. **One cause for "she never leaves in his harsh phase"? Yes for the act; no for the cost.**
   - **The act.** In both designs, in every fresh world, the believed away exposure is pessimistic and held by the prior: AW1 0.70–0.85 against truth 0.03–0.70; AW2 0.92 against 0.08–0.77.
     - Both pre-lives ran a near-greedy youth (T 0.003), in which away is about 1.6 % of acts, and away exposure can only be seen through harms emitted while she is away.
     - With true exposures, both minds leave in rich worlds (AW1 LEX 0.84 and DEX 0.79; AW2 DEX 0.50).
   - **The cost differs.** In AW1's room world the wrong belief costs 0.043 per step in rich worlds. In AW2's world true exposures buy 0.009 (inconclusive). AW2's rich gap to L is mostly L's law, not its exposures.
   - **The shared repair:** a pre-life whose youth tries leaving where leaving is informative, with an away prior regressed on her own world. That is one learning change, not two patches.
7. **AW2's options tie the version without them, and the cause is not shown to be the QMDP-in-stage leaf [caw1 X3].**
   - APR − APRN: loss +0.002 [−0.013, +0.017]; away_H +0.006; guard_H −0.009. A tie, as AW2 found.
   - **But within AW2's planner there is little to buy.** Knowing the exposures exactly is worth design − DEX −0.003 [−0.020, +0.015] (8 worlds) and APR − DEX +0.004 [−0.014, +0.023]. Even a perfect leaf, carried along a perfect option, could buy at most what DEX has, and DEX ties.
   - By my preregistered reading, **the tie is not the leaf's.** The information her options could gather (guard and away exposure) is not worth acting on in this planner and world.
   - The value is in what L knows and DEX does not: his per-phase law and her body (DEX − L +0.034 [+0.022, +0.045]). That is learning time and class, AW2's §3.
   - AW2's §4 arithmetic agrees: a 32-step open run in his harsh phase costs about 4 expected harms to move a 0.06-per-step difference.
   - What the leaf would matter for is untested: protest at an early silence (q_G as a function of the silence's age, AW2's two non-protesting worlds).
8. **Two of AW1's statements about its own mechanism do not match its code.**
   - **"The planner adds only P(unanswered)·λ_w, not the harm side."** `emis_plan` adds `u * lh[r]` to Ph as well, and λ_h in his harsh regime is 0.04–0.06 in all four test worlds. So the +3.9 addresses in his harsh phase are not a missing harm credit. A likely cause, not traced: routing quiet-after-address steps to `Nlag` lowers his plain quiet-harm counts in the harsh regime. Counted: one failed check.
   - **"Within this world, how far ahead she plans barely changes how she lives."** Finding 4: the regret bound is up to 0.05 per step and the per-kind slopes have opposite signs. Counted: one failed check.
9. **Nothing is fatal.** Every objection below has a repair that keeps the design's core.

---

## AW1. One identified setting and a split that is defined

### Strongest form
- **The split finally has a meaning.** One operator, one γ path, one room-world prior and one world, with two oracles that share everything except what they know:
  - **L∞** is her own mind after a full life with the man;
  - **B** plans on his true generative state, lag queue included, with its law checked cell by cell against the world (max |z| 2.4).
  - "Policy proper" and "model class" are now measurable quantities. My X2 ran both in fresh worlds without a hitch.
- **His model gains what his world does (CAV1 J26).** The late answer has its own counts and is learned (λ_w 0.33–0.46 against a true late share of 0.30). The absence calibration learns "he cools after my absences" (0.5–0.9).
- **The fit is done the way CAV1 asked:**
  - paired lives on common random numbers;
  - a convex surrogate that cannot force a vertex;
  - her body's γ̂ as the prior centre;
  - the information term dropped, and said so.
  - The non-identification is reported plainly, with the stability checks that show it.
- **Gates that pass:** B5, B5f, the vigil 4/4, H1, H1w, u1, GUARD as written, the cycler against the tuned rule (−0.20).

### Objections, each with a repair
- **O1. The exposure columns are misread (finding 1).** The reported mechanism, "she believes guarding works twice as well as it does", is the reverse of the data. She over-estimates guard exposure and badly under-trusts away. One failed check [caw1].
  - *Repair:* report both beliefs beside the truth. The model-class narrative becomes: "she never learns that leaving protects her, because she never leaves."
- **O2. The split cannot separate exploration from the class (AW1's own point; finding 2 measures it).** One third of L∞ − B overall, and half in rich worlds, is her exposure belief.
  - *Repair (learned):* the L∞ε oracle (finding 3). A pre-life and an in-life policy that price the information in an away step (a Thompson or information-weighted youth). An away prior regressed on her world (AV2's form), fitted from a pre-life that sees enough away.
- **O3. No setting is identified (AW1 counts it).** Finding 4 adds the scale (up to 2× ε of regret at the gate cell), the power (255 / 74 lives) and the heterogeneity by kind.
  - *Repair (learned):* model-based evaluation of γ inside her own learned model; a horizon learned per partner with a population hyperprior; scores on where γ acts.
- **O4. Two statements contradict the code or the data (finding 8).** Two failed checks [caw1].
  - *Repair:* trace the +3.9 harsh addresses to the lag routing. Fit `Nlag` per regime with its own prior strength and check that the quiet harm counts are unchanged by it.
- **O5. The absence term is a fixed multiplier, applied certainty-equivalently (AW1 counts the rule).** Three more things about it are fixed:
  - one ratio of two bins, applied to every address act in both of his regimes;
  - clipped against Ph by hand (min(Pw·k, 1 − Ph));
  - and that clip is what crashed pre-life seed 615 (AW1's p1).
  - Counted: one own value [caw1], the multiplicative one-ratio form.
  - *Repair (learned):* his answer law with her recent absence as a covariate, per regime (a logistic coefficient with a prior from the pre-life), and absence share as a coordinate of her table, so "if I go, he will cool" is a consequence she plans for.
- **O6. The pre-life youth is the gate setting with no exploration.** Away was 1.6 % of acts, so the room-world away prior is about 0.84 everywhere. AW1 lists the q edge and the guard prior's +0.07 but not this. Counted: one own value [caw1].
  - *Repair:* as O2.
- **O7. Commitment and returns (AW1 counts them):**
  - TWIN 0.06: keeping is need-driven;
  - B5b: she keeps more with the breaker;
  - ALIVE 2/4 at w_I 0.03.
  - *Repair:* the made thing's own value in her loss (I_made priced at the fitted w_I); B5b needs his breaking inside the option's hurt. Both are as CAV1 gave them and are still open.
- **O8. Over the hour by 16 minutes (AW1 counts it).**

### Novelty
- **New at the level of attention:**
  - "when he is quiet after I called, is that his answer, late?";
  - "does he cool when I have been away?";
  - "what does learning him cost me?", measured as design − L∞.
- **Borrowed:** an empirical-Bayes pre-life, CRN paired designs, shape-constrained surrogates, generative oracles. Joining them on one body table with one operator and an oracle that is her own frozen limit is new to the search.

### Attention, the dyad, and what she cannot feel
- **She can hold:**
  - "he answers late, sometimes";
  - "he is cooler after I've been away" (as a belief);
  - "I know him now" (L∞);
  - "guarding is pointless when he is kind" (H1w).
- **She cannot hold:**
  - **"out there I am safe from him"**: her away belief is 0.84 in every world, and she never tests it;
  - "if I go, he will cool" as a consequence in her plan;
  - "this is mine";
  - "how far ahead I care" as something her life has taught her.
- **Principle 6 holds:** every pull fades at d ≤ θ̂, and the habit counts her kinds. **Principle 10 holds in form;** the information term is out of the score, which is honest.

### Cost (last)
- About 20 ms per step with up to 3 member tables; L∞ costs one extra 2,400-step life per world. Far inside the M1.
- In my runs, a 1,200-step life took 13–26 s.

---

## AW2. His rhythm learned to the end

### Strongest form
- **Her model of his silences is learned, not built.** "Gone" has a way back: a spontaneous return ρ_G and an answer to protest q_G, with a 27-point hazard bank learned by evidence and a population pmf from a pre-life in which some silent men come back.
  - The spell farmer passes all three clauses: 3.5 protests per 100 spell steps, P(gone) 0.41 against AV2's 0.99.
  - The depressed man is in reach in 16/16 worlds.
  - The vigil still lets go of a man who is gone (ρ_G → 2·10⁻⁴).
- **"He has stopped" has its own counts**, and forgiveness is 328 steps faster than AV2's R (resolved).
- **His lengths are right to within 5 %** (the adaptive grid), and the residual model-class cost is correctly diagnosed as the 64-stage member's own dispersion. A (64, 64) member at D_w 130 has a warm-phase sd of about 11.7 steps (negative-binomial sum; I checked the arithmetic).
- **Each learned value is scored on its own metric**, as CAV1 asked. Three of four move their metric and two move loss. This is the first time the line's learned-against-fixed test has shown anything.
- **Honest reporting:** the two prior failures were found and named, not hidden, and not "repaired" by hand after the results.

### Objections, each with a repair
- **O1. The stop-hazard prior learned "every man stops" (AW2 counts it).** X3 confirms it is the pre-life fit: a flat ρ_R marginal cuts early P(stopped) at a man who never stops from 0.34 to 0.12. Loss at harmres is unchanged.
  - *Repair (learned):* fit ρ_R only on steps where a cycle is believed (AW2's own suggestion), or give the bank a hyperprior per member. Score it at the repairer and at harmres together.
- **O2. The away-prior attribution does not hold on fresh seeds (finding 5).** One failed check [caw1].
  - *Repair (learned):* the away prior regressed on her own world (the form AV2 had and AW2's fit set to slope 0), from a pre-life that sees away. Then test whether the rich-world gap is exposure belief at all; X3 says it is mostly L's knowledge of his law.
- **O3. Guard-exposure bias fails on fresh seeds:** +0.070 [+0.053, +0.088] against AW2's inconclusive +0.063. One failed check [caw1].
  - *Repair (learned):* the same exploring pre-life, and her prior on harsh-phase harm with spread between men (CAV1 O6), so that guarding does not confirm itself.
- **O4. Options tie, and the leaf is not shown to be the cause (finding 7).** AW2 counts the tie. I add that the experiment AW2 proposes next (a point-based leaf) would also tie, because knowing the exposures outright is worth nothing measurable in this planner.
  - *Repair:* before building a better leaf, test the value of information directly (the DEX contrast) for each open question. Keep options only where it is resolved. The candidate with value is q_G as a function of the silence's age (AW2's two non-protesting worlds).
- **O5. The repairer: median F about 340 (AW2 counts it).**
  - *Repair (learned):* O1, plus R's prior harm row from stoppers only (it carries 2.7 × λ₀ from the population's harsh men).
- **O6. A harmless man is guarded 0.58 against L's 0.04 (AW2 counts it).** It is unchanged since AU1. *Repair:* as O3.
- **O7. L∞ not built (AW2 counts it).** AW1's `Mind.freeze` takes AV2's member interface, and AW2's agent keeps it. *Repair:* port it; it is a few dozen lines.
- **O8. The π₀ split of ½ between an act and its option is a hand-set mixing weight.** Counted: one own value [caw1].
  - *Repair:* learn it as part of the habit (how often she commits to a run of one act), or let several horizons K compete under the one softmax with a uniform default over them.

### Novelty
- **New at the level of attention:** "**how do his silences end: by themselves, when I call, or never?**", answered from the men she has known and then from him. Lapse, low and gone differ by learned rates, not by construction. It is the clearest new question about the partner in two rounds.
- **Borrowed:** hidden semi-Markov hazards, Bayesian model averaging over a hazard grid, NPMLE population priors, refiltering on an adaptive grid. Joining them inside one value table is new to the search.

### Attention, the dyad, and what she cannot feel
- **She can hold:**
  - "he has gone quiet, and may come back, sooner if I call";
  - "he is gone, and calling does nothing";
  - "he is low, not gone";
  - "he has stopped", by the second quarter.
- **She cannot hold:**
  - "most men don't stop" (her youth taught her the opposite, a fitting artefact);
  - "out there it is safe enough" (0.92 for everyone);
  - "nothing is wrong now, I can lower my guard";
  - "protest works only after a while";
  - "his good spells end on schedule, give or take nothing" (only explicit-duration members can say that);
  - "he answers late" and "he cools when I'm away" (AW1's world has both; her world and model have neither).
- **Principles 6 and 10 hold.** Options pay the operator's own KL price and get no bonus.

### Cost (last)
- About 40–50 ms per step with the 27-filter bank and the fine filter; 45–64 s per 1,200-step life in my runs (AW1's mind takes 13–26 s).
- About 17 MB per partner (estimated). Inside the M1 at 5 Hz. The bank on every member would cost ×27 per member; the top-member restriction is a cost cut, listed.

---

## Joins after round AW

| Join | After round AW | Evidence | Repair |
|---|---|---|---|
| J7 the split | **defined** (L∞, generative B), but L∞ inherits her exploration failure | AW1 §4; X2 | L∞ε as a third oracle |
| J7 model class | AW1: one-third exposure belief, two-thirds knowledge of his phase and lag; AW2: learning time plus member dispersion | X2; AW2 §3 | exploring pre-life; explicit-duration members |
| J8 the depressed man | **16/16** (AW2) | AW2 §5.6 | — |
| J11 forgiveness | F about 340; the stop prior is a pre-life artefact | AW2 §5.4; X3 | ρ_R fitted where a cycle is believed |
| J17/J19 the setting | **not identified; the optimum moves with the man; flat ≠ indifferent at ε** | X1 | model-based γ evaluation; a horizon per partner |
| J24 gone against lapse | **learned** (AW2) | AW2 §5.5 | q_G as a function of the silence's age |
| J25 the leaf | the options tie, and there is no measurable value of information to buy | X3 | a value-of-information test before any new leaf |
| J26 lag and absence | **learned in AW1's model**; absent from AW2's world | AW1 §5.7 | port to AW2's members in the room world |
| **J27** (new) | **away exposure is never tested by either mind; the believed value is the prior's (0.84–0.92)** | findings 1, 6 | an exploring pre-life; a world-conditioned away prior |

**Do AW1 and AW2 make one coherent planner?**
- In interface, nearly: AW2 exports `cfg['temp']`, `gamma_fixed` and `pi0`; AW1 exports `freeze`, `OracleB` and the room prior.
- In world, not yet: AW2's gone regime and bank have never met a lag queue, and a one-step late answer looks like a very short "return".
- I did not run the join. That is the first job of slot AX2.

---

## Toy discipline, per design

| | Prior hashed before results | Fresh test seeds | Poor and rich | Learning curves | Baselines | Margins before the run | Headline on the final version | Post-hoc changes |
|---|---|---|---|---|---|---|---|---|
| AW1 | yes (world fd8ab698…, prereg bce5b7f0…, prior ec6f2217…, setting b1ca6a64…) | yes, 10820–10821 | yes | L∞ warm-up by quarter | rule, FIX, L27 arm, L∞, B | yes | yes, but the mechanism text misreads its data (finding 1) | 5 (p1 the floor, before results; p2 debug; p3 processes; p4 analysis script; p5 smokes) |
| AW2 | yes (world 279acf4f…, prereg 64206ae1…, prior dc0f7151…) | yes, 10900–10907 | yes | quarters | rule, L, LLEN, LCLK, GABS, RFIX, COARSE, NOOPT | yes | yes | 7 (p1–p4 before results; p5 analysis, p6 x_away, p7 no refit) |

**My own post-hoc list (CAW1).**
- (c1) The ANOVA of per-life γ slopes by kind in x1.py was added after reading X1's first output (posthoc.sha256). Its p 0.049 (without the cycler) is suggestive only.
- (c2) ana.py and ana3.py (the X2 and X3 summaries) were written while the runs went and are not in the prereg hash. The contrasts and the "mixed / exploration / class" rule are the prereg's.
- (c3) The exposure-bias confidence intervals for X2 and X3 were computed after the results.
- (c4) The λ_h check in AW1's planner (finding 8) is a code reading, made after reading AW1's §5.7.
- (c5) DPA and APR use a population mean (0.325) that I set from the library's draw ranges. It is a stand-in for an exploring pre-life, preregistered, not a value offered to the design.
- (c6) X5 (AW2's mind in AW1's room world) was preregistered as not run, for budget.
- (c7) Twins were off in X3 (read-only evaluations; preregistered), so my design lives differ from AW2's in no act but cost less.

---

## The operator's switches (reported neutrally; nothing decided)

- **`hostile.binds`, `bond.any`, `letgo.operator`, `own.time`, `ache.ages`, `mourn.drains`:** held neutral or not run in either design or in my runs. No new forms.
- **`detach`:** AW2's model now tells a lapse from an ending by a learned rate (P(gone) 0.41 in spells; 0.77–1.00 at a man silent for good). No switch was read.
- **`protest.valued`:** in the neutral row protest now emerges from what it does to him (AW2: 3.5 per 100 spell steps, 6/8 worlds).
- **L27** (AW1 §5.6, 4 worlds): on − off removes need-driven addressing of busyreal (−98 per life) at no resolved loss, keep or making cost.

---

## Hand-set values and rules (the learning rule), with repairs toward learning

| Design | Item | Kind | Repair toward learning |
|---|---|---|---|
| AW1 | the QMDP leaf | rule (inherited) | AW2's leaf, kept only where a value-of-information test resolves |
| AW1 | absence certainty-equivalent | rule (AW1) | absence share as a coordinate of her table |
| AW1 | **absence as one fixed ratio over all addresses and both regimes, hand-clipped against Ph** | own [caw1] | his answer law with absence as a per-regime logistic covariate, prior from the pre-life |
| AW1 | absence window 50, threshold 0.1, two bins | own (AW1) | a learned partition of her absence history |
| AW1 | calibration prior Gamma(2, 2) | own (AW1) | EB from the pre-life |
| AW1 | lag context (one step) and its prior strength | own (AW1) | lag length by evidence |
| AW1 | surrogate form, priors, fit design, score | own (AW1, 4) | model-based γ evaluation; a horizon per partner |
| AW1 | member pruning and table cap | own (cost) | — |
| AW1 | **pre-life youth at the gate setting, no exploration (away 1.6 %)** | own [caw1] | information-priced or Thompson youth; a world-regressed away prior |
| AW1 | inherited (AV1, AV2, line) | inherited | as CAV1 |
| AW2 | QMDP in his stage | rule (inherited) | a value-of-information test first (finding 7) |
| AW2 | option horizon K 32 | own | several K under the one softmax |
| AW2 | bank supports | own | supports from the pre-life's spread; q_G by the silence's age |
| AW2 | bank on the top member only | own | one bank per member |
| AW2 | fine-grid step and width | own | explicit-duration members |
| AW2 | gone entry hazard 10⁻⁴ | own | a fourth bank axis |
| AW2 | pre-life ε 0.1 | own | curiosity priced by her own information value |
| AW2 | inherited stage support; grids, lattice, compression, smoothing | own (2) | as CAV1 |
| AW2 | **π₀ split ½ between an act and its option** | own [caw1] | learned in the habit, or several K under a uniform default |

---

## Per-design table (no averaging)

| Design | Rules | Own values | Failed checks | Fatal | My sharpest finding |
|---|---|---|---|---|---|
| AW1 | 2 (QMDP leaf; absence certainty-equivalent) | **13** (AW1's 11 + the one-ratio absence form + the non-exploring pre-life youth) | **16** (AW1's 13 + the exposure columns misread + "no harm side" contradicted by the code + "γ barely changes how she lives" against a regret bound of 2× ε) | no | She does not over-trust guarding; she under-trusts leaving (believed 0.84, true 0.07–0.80) and never tests it. Given the true exposures, her frozen mind leaves 0.84 of his rich-world harsh phases. One-third of L∞ − B overall, half in rich worlds, is that belief; the rest is knowing his phase and lag. |
| AW2 | 1 (QMDP in stage) | **9** (AW2's 8 + the ½ option split) | **10** (AW2's 8 + guard bias FAIL on fresh seeds + the away-prior attribution not reproduced) | no | The stop prior is a pre-life artefact (flat ρ_R: P(stopped) early 0.34 → 0.12, no loss change). A mean-correct away prior does not make her leave and recovers nothing; true exposures recover 20 %. Options tie because there is no measurable value of information to buy, not because of the leaf. |

**Fatal: 0.**

---

## Picks

- **Most original: AW2.** Her model asks how his silences end, by themselves, when she calls, or never, and learns the answer as rates from the men she has known and then from him. Lapse, low and gone stop being constructions and become beliefs. That is new at the level of attention, and it moved three gates (the spell farmer, the depressed man, forgiveness).
- **Boldest: AW1.** It joined the line in one world on one operator, built the two oracles that give the split a meaning, and fitted the setting by the paired design CAV1 asked for. It reported plainly that nothing was identified. My re-runs reverse its mechanism text but confirm that the split now works as an instrument.

---

## Strongest line for round AX (deepen only; 2 designers, 1 critic)

**The line:** AW1's joined code (AV2's members under one operator, kind habit and options, in the room world, with lag and absence in his model, and the L∞ and B oracles), with AW2's learned endings (the gone exit, R's own counts, the hazard bank) ported in. AP1's trunk and AP2's otherness reader stay underneath. Library v2, the split (now three-way) and the twins stay as standing tests.

**Slot AX1: leaving learned, and a split that separates exploration (AW1 deepened).**
- **Build on aw1_mind.**
  - Refit the room-world pre-life on at least 48 men with a youth that prices information: Thompson draws from her exposure posterior, or AW2's information-valued choice, not uniform ε.
  - Make the away-exposure prior regressed on her own world (relief A), and fit the guard prior with between-man spread.
  - Fit ρ_R only where a cycle is believed, if AW2's bank is ported.
- **Absence:** replace the one-ratio multiplier with a per-regime logistic covariate in his answer law. Optionally add absence share as a table coordinate.
- **Oracles:** design, L∞, **L∞ε** (the warm-up with the same information-priced exploration, then frozen), LEX as an upper bound, and B. Report policy proper = design − L∞, exploration = L∞ − L∞ε, class = L∞ε − B, poor and rich separately.
- **The setting:** no new grid fit.
  - Evaluate γ ∈ {0.98, 0.99, 0.995} inside her own learned model (CRN imagined lives per partner).
  - Learn a horizon per partner with a population hyperprior.
  - Check with 8 paired world lives at two cells only.
- **Gates:**
  - away_H in rich worlds within 0.2 of B;
  - away in poor worlds no higher than B's plus 0.05;
  - guard-exposure bias and away-exposure bias ≤ 0.05;
  - L∞ − L∞ε ≤ ε;
  - GUARD at a harmless man against B, not only L∞;
  - B5, TWIN, ALIVE re-run at the chosen setting.
- 8 fresh worlds for every split contrast.

**Slot AX2: his endings in his real world (AW2 deepened, ported).**
- **Port AW2's gone exit, R's own counts and the hazard bank into AW1's `LMember`.**
  - The bank is fitted only on steps not routed to `Nlag`, so a late answer is not read as a one-step return.
  - Run in the room world at AX1's setting, or at AW1's if AX1's is not yet out.
- **Members:** explicit-duration members (an integer pmf per regime with the population log-normal as hyperprior) in place of the 64-stage member. Report L − LLEN and LLEN − LCLK over the last half.
- **Learned endings:**
  - q_G as a function of the silence's age (a two-segment hazard);
  - ρ_R fitted where a cycle is believed;
  - R's prior harm row from stoppers only.
- **Options:** keep only if a value-of-information test (the DEX-style contrast for each open question, 8 worlds) is resolved. Otherwise drop them and say so.
- **Gates (8 fresh worlds each):**
  - the spell farmer in 7/8 worlds (protest learned where it starts working);
  - the depressed man 15/16;
  - the repairer median F ≤ 100;
  - P(stopped) < 0.1 in the first quarter at a man who never stops;
  - the vigil;
  - guard at a harmless man within 0.1 of B;
  - each learned value against its fixed version on its own metric.

**Is a new-directions round needed?** No. Every failure has a repair inside the joined line.

---

## Candidate questions for the operator

**None new.** Nothing found this round is the operator's to decide. Four context notes go beside existing switches; none asks anything.
- **Beside `detach`:** AW2's model now tells a lapse from an ending by a learned rate. She keeps reaching a man whose silences end on protest (P(gone) 0.41), and lets go of a man silent for good (0.77–1.00). The switch's question is unchanged. What her model releases is now learned, not built.
- **Beside `protest.valued`:** in the neutral row, protest at a long silence now emerges from its effect on him (3.5 per 100 spell steps, in 6/8 worlds), and never at a man who is gone. Whether protest is also valued in itself is still yours.
- **Beside L27:** with L27 on, need-driven addressing of an attentive partner almost disappears (−98 per life) at no resolved loss, keep or making cost (AW1, 4 worlds). It is a fact about the switch's effect, not a recommendation.
- **Beside `own.time` (context only):** both designs' "away" is never tried in his harsh phase unless her beliefs are corrected. When they are, she leaves 0.8 of his rich-world harsh phases. That is a learning failure the search repairs (slot AX1), not a reading of `own.time`.

How far ahead she plans, and whether leaving him for a while protects her, are not put to the operator. Both can be learned (slots AX1 and AX2).
