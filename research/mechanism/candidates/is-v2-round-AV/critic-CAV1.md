# Critic CAV1, round AV: mathematics, ML and the M1 budget; novelty and richness at the level of attention, whole-system coherence, the Principles and the affective angle

I am critic CAV1, the round's only critic under the operator's cut of 2026-12-03, and I designed nothing in this round. I read the round-AV 00-brief.md; AV1-one-setting.md and AV2-learned-rhythm.md; the summary at the top of report.md and Report 69; critic-CAU1.md, whose form and tests I follow; and problem-internal-state-v2.md, with the sixth decision's critique rules, the learning rule of 2026-12-02, the attention-level richness bar and both 2026-12-03 decisions.

**Re-runs.**
- My scripts and copies are in /tmp/claude-0/cav1/. I copied each designer's code before running anything: av1c/ from AV1 and av2c/ from AV2. Only paths were re-pointed. Both library copies hash to 03a23c1c… (AS3's v2); AV1's mind to 2e39f551… and AV2's to f72bd10a…, as each designer hashed them.
- I only read the designers' folders. I ran numpy only, on four processes at most, downloaded nothing, used no real data, and wrote nothing in the repository except this file.
- **Hashes before results.** prereg.txt 34977cdb… with x2.py 63e3e183… and x45.py 6d3ef9a4… at 07:17:03Z, before any run; x45.py re-hashed after change c1 (below), still before any result; x3.py, x1.py, x6.py and x_ana.py hashed before each was run (prereg.sha256).
- **Seeds:** 10700–10716, never run by anyone (AV1 10500–10523, AV2 10600–10617, CAU1 10420–10439).
- **Compute:** 128 lives plus world-only checks: X2 532 s and X4/X5 1,454 s, run side by side on two processes each, about 25 min wall.

| # | Script [cav1] | Question | Size |
|---|---|---|---|
| X1 | x1.py, x1b.py (AV1's fit.pkl, analysis only) | **Is AV1's γ identified?** S1 split into loss/b̂, KL and −information, each fitted with AV1's per-kind-variance surrogate; leave-one-life-out; the shape of the γ term; a dummy-coded γ profile | 160 lives (AV1's) |
| X2 | x2.py (AV1's code as hashed) | **Is the 0.995 edge real, and what lies past it?** γ ∈ {0.98, 0.995, 0.999} at T 0.003, w_I 0.1, paired per life | 48 lives |
| X3 | x3.py (world only) | **Is AU1's analytic oracle law wrong?** Measured against analytic, in AQ3Him (AU1, CAU1, AV2) and in AV1's room world | 64 world runs |
| X4 | x45.py (AV2's code) | **The two joined:** AV2's mind at AV1's setting (T 0.003, γ 0.995). Model class, policy proper, guard, learned against fixed | 64 lives, 8 worlds |
| X5 | x45.py | **Is AV2's slow forgiveness the stop hazard?** The repairer at ρ_R 10⁻⁴ and 10⁻³; the spell farmer at AV1's setting | 16 lives |
| X6 | x6.py, x6b.py (AV2's T_H.pkl) | **What is AV2's L − LCLK made of?** L's learned lengths; the gap by quarter of life | AV2's 112 lives |

**Counting rule** (operator, 2026-12-02), as CAU1:
- each hand-coded behaviour rule, and each hand-set value standing in for learning, counts like a failed check;
- I give rules / own hand-set values / failed checks per design;
- a designer's failure that my re-run clears is not counted;
- innate body physics, test parameters and forms Principle 6 requires are listed as forms, not counted;
- nothing is averaged across designs.

---

## The findings first

1. **AV1's per-kind-variance posterior is stable, but it does not identify γ. Paired fresh lives do: the 0.995 "edge" is a real optimum from above, and only weakly from below [cav1 X1, X2].**
   - **What places the MAP.** I split S1 into its three terms and fitted AV1's own per-kind surrogate to each (pooled 32 lives):

     | part of S1 | MAP (T, γ, w_I) | γ marginal at 0.995 |
     |---|---|---|
     | S1 (AV1's) | (0.003, 0.995, 0.1), mass 0.42 | 0.94 |
     | loss / b̂ alone | (0.003, 0.995, 0.1), mass 0.23 | 0.91 |
     | KL alone | (0.03, 0.95, ·) | 0.00 (all on 0.95) |
     | −information alone | (·, 0.95, 0.5) | 0.00 |

     - The information term is −0.01 nats per step in every γ column, against 15–21 for loss/b̂ and 1.1–1.4 for KL. **The "one objective" fit is in practice a loss fit with a KL penalty.** The −information term does no work in the score; w_I is placed only by what returns do for her loss.
   - **Why γ sits on the edge.** The surrogate's γ² coefficient is negative (−0.40 ± 0.34). A concave quadratic has its minimum on a vertex of the box, so a 0.94 marginal on 0.995 is what the surrogate's form produces from a monotone trend of about one SE.
     - Dummy-coded (each γ its own effect, per-life effects, per-kind variance): 0.995 − 0.95 is −0.35 ± 0.35 in S1 and −0.0071 ± 0.0055 in loss. **No γ contrast in the fit data is resolved.**
     - Within lives, the γ slope is negative in 22/32 (sign test p ≈ 0.03), with a heavy-tailed mean of the other sign.
     - Leave-one-life-out keeps the MAP in 31/32 drops. Stability across lives is real, but it is the stability of the surrogate's vertex.
   - **Fresh paired lives (X2: one life run at three γ, T 0.003, w_I 0.1; 4 kinds × 2 seeds × poor/rich = 16 lives per γ; 90 % paired t):**

     | contrast | S1 | loss (S0) | keep-on | returns |
     |---|---|---|---|---|
     | 0.999 − 0.995 | **+6.33 [+4.10, +8.56], 16/16 worse** | **+0.102 [+0.066, +0.138], 16/16** | +0.130 (16/16) | −0.0018 |
     | 0.995 − 0.98 | −1.13 [−3.65, +1.39], 5/16 worse | −0.019 [−0.059, +0.021], 5/16 | −0.008 | −0.0014 |

     - **Past the edge is clearly worse.** At γ 0.999 she keeps on twice as much (0.28 against 0.15), mostly with the harmer and the cycler (loss 0.50 against 0.33, and 0.96 against 0.77). The posterior's "horizon longer than 200 steps" is wrong: the optimum is at or below 0.995.
     - **Below, it is not resolved:** 0.995 beats 0.98 in 11/16 lives, CI including 0.
   - **So the setting is half identified:** γ is bounded above near 0.995 and is somewhere in about 0.98–0.995. T 0.003 is placed by loss (its marginal moves only between 0.001 and 0.003). w_I is weakly placed (marginal 0.57 at 0.1).
   - **What would identify it:**
     - paired lives (one life at every candidate cell, common random numbers), which remove the between-life spread that is 3–7× the cell effects;
     - a surrogate that cannot force a vertex: a GP, or a monotone-then-convex form in the horizon log(1/(1 − γ));
     - a γ grid that brackets the optimum (0.98, 0.99, 0.995, 0.998);
     - lives at least several horizons long (2,400 steps for a 200-step horizon);
     - her body's γ̂ (0.97–0.99) as the prior's centre, so the fit has something to shrink to.
   - Counted against AV1: one failed check (the 0.94 marginal and "the posterior wants a horizon longer than 200 steps" are artefacts of the quadratic). The edge failure AV1 counted is cleared by X2 from above, so I do not add a second.
2. **AV1's oracle-law finding is right about AV1's world and wrong about AU1's law. The cause is the interface AV1 changed [cav1 X3].**
   - Measured with her table act uniform, harmres h = 1, 4 seeds × poor/rich, 4 copies each:

     | interface | warm per bid, his warm phase (measured / AU1 analytic) | harm per bid, harsh phase | quiet warm |
     |---|---|---|---|
     | **AQ3Him** (AU1, CAU1 and AV2 run on it) | **0.93–0.96 / 0.95** (8/8 within 0.02) | 0.12–0.18 / 0.15 | 0.03–0.06 / 0.05 |
     | **AV1's LifeWorld (room=True)** | **0.53–0.64** | — | 0.13–0.17 |

   - AQ3Him's own docstring says it uses the library's numbers "with no face channel and no lag": answers land on the address step, all warm. AV1 moved the line onto the full LibPartner. There:
     - 30 % of answers land a step late (0.21–0.30 of quiet or guard steps after a bid are warm);
     - 10 % of answers are not warm;
     - the unprompted act also fires on an unanswered address step (AV1's p3);
     - **his answer rate falls when she has been away:** a bid after < 10 % absence in the last 50 steps was answered 0.45–0.78, after ≥ 30 % absence 0.40–0.58, higher in 8/8 worlds (small n on the low side). This is the library's warmth term `wh`, which decays while she is away and recovers while she is present.
   - **What it means for the three-way splits.**
     - **AU1's, CAU1's and AV2's splits stand as measured.** Their oracles were given the right law for the world they ran in.
     - **AV1's own split is the one without a defined oracle.** In AV1's world the per-step law depends on her policy, through the lag and through `wh`. "The oracle knows the law" has no policy-free meaning there. That is AV1's own closing sentence in §5.4, and it is right.
     - AV1's statement that "AU1's split carried the same mismatch, and its L − B half should be read with it" is wrong. Counted as one failed check.
     - AV1's mind runs on AU1's EB prior, fitted in AQ3Him, in a world whose bids are answered warm 0.55–0.6 of the time, not 0.95. AV1 lists this in its prereg; I count it as an own value (a prior out of its world).
   - **Does policy proper need a new definition? Yes, for the joined world from now on.** My proposal:
     - **L∞ (the self-limit oracle):** her own mind, with every learned value set to its large-sample limit under her own policy. Warm-start it from K long lives with the same man, then freeze the learning. Then policy proper is design − L∞: the cost of learning within her own model class. It is well defined in any world, lags and `wh` included.
     - **B (the generative oracle):** plan on the man's true generative state (phase, lag queue, `wh`), not on a per-step law. Then L∞ − B is the model-class cost, and "he answers late" and "he cools while I'm away" are visibly in it.
     - Until B is built, report design − L∞ and design − S, and drop L − B.
3. **AV2's model-class failure is mostly learning time, and the prior-mode error belongs to the design, not to L [cav1 X6, on AV2's own data].**
   - At the end of the life L's top member, (64, 64), sits at (D_w 119, D_h 72) in 16/16 worlds: harsh length right, warm length 8 % short (the grid straddles 130).
   - **By quarter of life (16 worlds, mean ± SE):**

     | quarter | L − LCLK | design − L |
     |---|---|---|
     | 1 | +0.037 ± 0.013 | +0.015 ± 0.013 |
     | 2 | +0.021 ± 0.007 | +0.012 ± 0.008 |
     | 3 | +0.029 ± 0.012 | −0.008 ± 0.011 |
     | **4** | **+0.002 ± 0.006** | **+0.013 ± 0.006** |

   - **At AV2's setting (T 0.03), in the last quarter the model-class gap is under ε.** The +0.022 is mostly what learning his lengths costs over a 1,200-step life. *At AV1's setting it is not (finding 5): there the late gap stays near +0.024, and the grid's 8 % miss on his warm length is what a near-greedy planner pays for.* AV2's LCLK is given his true lengths *and* a clock member, so it merges CAU1's LLEN and LCLK steps. The gate as labelled measures sample complexity, not the model class.
   - **The prior-mode misreads are the design's:** its top member's harsh length is 29–41 in 4/16 worlds (L's never). With her learned exposures her open steps in his harsh phase are few, and the population prior's mode of 30 wins. That cost sits in policy proper, which in the last quarter is +0.013 ± 0.006, still above ε.
   - Counted: one failed check for the attribution in AV2 §3 ("L − LCLK is mostly grid resolution and a population prior centred on short harsh phases").
4. **AV2's oracles do not share the setting it says they share.** In `Agent.night()`, the law arms (L, LCLK) take γ from her true body and ignore `gamma_fixed`. At AV2's own setting, design plans with her learned γ̂ and L with her true γ, a small mismatch. At any fixed γ (AV1's), the split would compare different discounts. I patched it for X4 (change c1). Counted as one failed check against the interface claim of §12.
5. **The two joined: AV2's mind at AV1's setting (T 0.003, γ 0.995, uniform default; oracles at the same γ) [cav1 X4, X5; 8 fresh worlds].**

   | gate | AV2 at T 0.03 (AV2's 16 worlds) | AV2 at AV1's setting (my 8 worlds) |
   |---|---|---|
   | model class L − LCLK, slope | +0.022 [+0.014, +0.031] | **+0.026 [+0.017, +0.034], 8/8: FAIL**; last quarter +0.024 [+0.001, +0.048] |
   | policy proper design − L, slope | +0.008 [+0.000, +0.016] | **−0.021 [−0.033, −0.010], 2/8: formally PASS, not credited** |
   | total design − LCLK, slope | +0.030 | **+0.005 [−0.009, +0.018]** |
   | guard-exposure bias | +0.100 | **+0.109 [+0.096, +0.122], 8/8: FAIL** |
   | guard in his harmless harsh phase (h 0), design / L | 0.50 / 0.20 | **0.60 / 0.06** |
   | rich leaving, L − design | +0.09 | +0.16 [+0.10, +0.21] (PASS, < 0.33) |
   | design − FIXN loss (h 1) | −0.004 | −0.006 [−0.027, +0.014]: tie |
   | design − QMDP loss / abs bias | −0.005 / −0.001 | −0.008 [−0.027, +0.012] / **+0.008 [+0.001, +0.015]**: tie; the leaf is slightly *worse* on bias |
   | repairer, never forgiven | 4/12 | 2/6 (ρ_R 10⁻⁴); **0/6 at ρ_R 10⁻³** |
   | spell farmer, protests in spells | 0.00 | 0.00 in 4/4; P(gone) max 0.92–0.98 |

   - **The total harm gap closes at the join** (+0.005, CI including 0), and her loss at h = 1 is 0.146 against L's 0.150. But L is no longer a bound: it addresses into his harsh phase 5.9 times per 100 against her 3.2 and lands 10.0 harms per 1,000 against her 7.9. This is the same symptom AV1 met, in a world where the law is right (AQ3Him). **So a "known law" oracle stops being a bound once the planner is near-greedy, whatever the world:** her biased-high exposure makes her over-cautious in exactly the direction the depth-2 tree and the QMDP leaf under-price. This is a second reason for the L∞ oracle of finding 2, which shares her learned limits and her planner.
   - **The T 0.03 hypotheses, one by one:**
     - *The model-class gap is an artefact of T 0.03?* No. It is a learning-time cost at T 0.03 (finding 3) and becomes a grid cost at T 0.003, where a near-clock planner pays for the 11-step drift per cycle of D_w 119 against 130. Repair: an adaptive length grid around the posterior's mode, or explicit-duration members (a pmf on the integers).
     - *Guard-exposure bias and the dead leaf are artefacts of T 0.03?* No. At T 0.003 the bias is unchanged (+0.109) and the leaf still ties QMDP. The premium of an open step is not below the softmax's resolution; it is below the leaf's horizon. One hyper-coordinate updated by one Bellman step cannot value a run of open steps whose answer pays off over many phases.
     - *"Every learned value ties its fixed version" is an artefact of T 0.03?* No, on 8 worlds. It is an artefact of the test: the member set and the leaf change her bidding into his harsh phase (−2.0 and −1.3 per 100 in the means) without moving loss beyond its 0.02 spread. Loss on 8 worlds cannot see these values; their own gate metrics can.
     - *Slow forgiveness is the stop hazard?* Partly. ρ_R 10⁻³ (my hand probe, not a repair) clears every "never" and lifts P(stopped) in the second quarter from 0.07 to 0.40, but median F stays about 400 (104–617). The rest is AV2's second cause: the stop state shares his warm law's counts, which carry the edge credits of his old harsh phases.
     - *The q prior at its edge is the spell-farmer failure?* No. At both settings the no-cycle member's absorbing "gone" explains the spell, so q is never consulted (AV2's J24). The edge is the prior's honest answer to a pre-life with almost no protests (1.3 % of acts), not a fit artefact.
   - **Guarding a harmless man is worse at the join** (0.60 against L's 0.06). AV1's kind habit cannot touch it (it is belief); AV2's leaf does not buy the open steps that would correct it. It is now the line's clearest unexpressed feeling: "nothing is wrong now, I can lower my guard".
6. **Nothing is fatal.** Every objection below has a repair that keeps the design's core.

---

## AV1. One setting: one operator, one objective in nats, a kind habit, (T, γ, w_I) as one posterior

### Strongest form
- **One value form everywhere.** V = −T log Σ W exp(−Q/T) is a parameter of the table, the tree, the options, the root and every oracle. With W uniform it is AU1's softmin; with W her habit it is AU2's KL-control. This is the first time the whole line runs on one operator.
- **One world.** AU1's body with AU2's made things behind the full room library. Harm now reaches her inside a keep-on, so J21 is closed in the world, not only in the planner.
- **The habit repaired in the right place.** π₀ over what he sees (present-and-quiet, bid, protest, away, making), conditioned on her need. Guard and quiet are one kind, so CAU1's J23 lock cannot form by construction. AV1 then showed that the residual guarding (0.87, 0.77 post-hoc) is belief, not habit: all three habits guard alike, and design − L is the whole of it. That is a clean negative result and it moves the work to the right place (guard-step information).
- **The fit is honest.** It was preregistered, it failed its stability check, and AV1 said so before running a variance model that made it stable. The posterior's three prices are interior in T and w_I, and their departure from b̂ (T 0.19 b̂, w_I 6 b̂) is read correctly: the instrumental value the depth-2 tree and QMDP leaf cannot see.
- **The oracle-law audit** found a real defect in the joined world (finding 2), even though it misplaced the blame.
- **Gates that pass at the post-hoc setting:** the vigil (4/4 and 8/8), the cycler against the tuned rule (−0.39), H1 (keep-on in his harsh phase falls with harm, −0.15), H1w, B5s, returns alive (3/4).

### Objections, each with a repair
- **O1. γ is not identified by the fit (finding 1).** The quadratic is concave in γ; no dummy-coded γ contrast is resolved; the 0.94 marginal is a vertex. On paired fresh lives the upper edge is a real optimum (0.999 worse by +0.10 loss, 16/16), and 0.98–0.995 is unresolved. One failed check [cav1].
  - *Repair (learned):* the paired-life fit of finding 1 (every cell on the same life), a GP or shape-constrained surrogate in log horizon, a bracketing γ grid, 2,400-step lives, and γ̂ from her body as the prior's centre. The fit stays a population posterior learned from her pre-life; only its design changes.
- **O2. The score's information term is inert.** −0.01 nats per step against 15–21 for loss. w_I is therefore placed by its effect on loss, which is the right thing, but the "one objective in nats" is not yet doing what it says. Not counted (AV1 states S1's exchange rate is its own choice, and lists it).
  - *Repair:* measure information in the same units the planner prices it (expected reduction in her loss-relevant posterior entropy over the horizon, not one step's mutual information), or drop the term from the score and say the fit is on loss + KL.
- **O3. The KL term pulls the fit the other way.** KL alone puts all mass at T 0.03 and γ 0.95. The MAP T is where loss and KL balance, so T's placement depends on weighting KL at one nat to one nat of loss/b̂. Listed by AV1 (b̂ as exchange rate). Counted in its table.
  - *Repair:* fit the exchange rate as a fourth coordinate, or score the KL at T/b̂ as the planner prices it.
- **O4. The oracle-law blame is misplaced (finding 2).** The analytic law is right in AQ3Him; it is AV1's switch to the room library that made every per-step law policy-dependent. One failed check [cav1].
  - *Repair:* define the oracles as in finding 2 (L∞, generative B). Give her model a lag carry-over (warmth on the step after an address credited to that address) and a presence-dependent answer rate, so "he answers late" and "he cools while I'm away" are learnable. Refit the EB prior in the room world.
- **O5. Her prior is from another world.** AU1's EB prior expects bids answered warm 0.95; her world answers 0.55–0.6. Counted as an own value [cav1].
  - *Repair:* refit the EB pre-life in the room world (AU1's procedure, unchanged; about 15 min).
- **O6. Commitment depends on the setting, and the twin fails at both.** B5 passes at the prereg setting and fails post-hoc; B5s the reverse; the never-needy twin is 0.07 and 0.13. Her keeping on is need-driven: the options' value is relief while making, not the making. X2 adds that at γ 0.999 keep-on doubles and loss rises by 0.10, mostly with the harmer and the cycler: a longer horizon buys commitment that is not good for her. Counted by AV1.
  - *Repair:* the made thing's own value (I_made, returns) priced in the fitted w_I; the twin scored at the identified setting with the paired design; B5b (the breaker) needs his breaking in the options' hurt, as AU2 carried hurt.
- **O7. Guard in a harmless man's harsh phase (0.87 / 0.77) is belief.** AV1 is right; this is AV2's job (the compressed leaf). Counted by AV1 (habit (b)).
- **O8. Compute was twice the asked hour.** Counted by AV1.

### Novelty
- **New at the level of attention: her habits are habits of how she shows herself to him, conditioned on her own need.** "When I need him I ask; when I don't, I don't think of it." She has no habit of guarding, only of being quietly there. That is a real attentional distinction: what is habitual is the outward kind, not the inner stance.
- Borrowed: KL-control with a learned default, hierarchical defaults, empirical-Bayes hyperparameter fits, response-surface fitting. The joining of all of them on one body-coordinate table with harm inside options is new to the search.

### Attention, the dyad, and what she cannot feel
- **She can hold:** "he does not answer, so I stop asking" (vigil 8/8); "I keep making with him, but not while he is harsh" (H1 post-hoc); "I tend what we make, and finish more than he breaks" (B5f).
- **She cannot hold:** "I made this for its own sake" (twin 0.07–0.13); "this man breaks things" (B5b); "he is harmless when harsh"; **"he answers late"** and **"he cools when I go away"**, which her world now does and her model has no slot for; "I'm torn" at T 1e-4 (near-greedy), partly restored at T 0.003.
- **Principle 6 holds.** The habit counts her kinds, not his expressions; every pull fades at d ≤ θ̂.
- **Principle 10 holds in form;** information is priced by a fitted w_I, but the score's information term is inert (O2).

### Cost (last)
- About 35 ms a decision at 4-way load; one log-sum-exp per backup with weights; 50 habit counts. Far inside the M1.
- The paired-life fit I propose costs the same lives as AV1's LHS (each life at 5 cells) but spends them on contrasts.

## AV2. His rhythm learned: per-regime stages by evidence, a population length prior, "he has stopped", the slow layer, a belief-compressed leaf

### Strongest form
- **The shape of his clock is learned.** Members are pairs (n_w, n_h), the 0.95 cap is gone, and member weights come from type-II ML over her pre-life, then BMA per man. The evidence picks (64, 64) at harmres (0.83) and makes (64, 8) the population's commonest member: "his good spells run long and loose, his bad ones short and exact." That is CAU1's O1 and O2 met in form.
- **"He has stopped" exists.** P(R) reaches 0.9 at the repairer; AU1 never forgave, and AV2 forgives 11/12 at AU1's bar.
- **Policy proper falls** from AU1's +0.026 to +0.008 (inconclusive), and to zero in rich worlds. Rich-world under-leaving is closed (gap 0.09 against 0.33).
- **Information value is in the plan, in her own currency.** The compressed coordinates (does protest end it; does my guard keep out more than I think) are Bayes-adaptive middle tables, not a bonus. Principle 10 is honoured in the strict form.
- **Honest reporting:** a bug found after the first hash, every block rerun on fresh seeds, the buggy pre-life named and not hidden, the population's resemblance to the gate partners named as the round's largest risk.

### Objections, each with a repair
- **O1. The model-class gate measures learning time at T 0.03 and grid resolution at T 0.003 (findings 3 and 5).** L learns his harsh length right in 16/16; LCLK is also given his lengths. The attribution to the prior's mode is wrong: those misreads are the design's (4/16), inside policy proper. One failed check [cav1].
  - *Repair (learned):* report LLEN (true lengths, learned clock) between L and LCLK, as CAU1 did; score the gate on the last half of life beside the whole; an adaptive grid refined around the length posterior's mode, or explicit-duration members with a pmf on integer lengths whose hyperprior is the population prior.
- **O2. The law arms ignore `gamma_fixed` (finding 4).** One failed check [cav1].
  - *Repair:* one line in `night()`; every arm reads the setting from one place.
- **O3. "Gone" has no exit, so a lapse that protest would end reads as an ending (AV2's J24; X5 at both settings).** This is the structural cause of the spell farmer (0 protests, P(gone) 0.92–1.00) and of the three deep troughs. Counted by AV2 (spell farmer, depressed man). I add one own value: the absorbing gone state with its fixed hazard 10⁻⁴, kept beside a new stop state, is a hand-set structure deciding who she hopes for.
  - *Repair (learned):* make "gone" a regime with a learned return hazard and an act-conditioned exit (the same q form as the harsh stage), fitted from her pre-life, in which some silent men come back. "Gone", "lapse" and "low" then differ by learned rates, not by construction, and protest at a long silence carries the information value the leaf already knows how to price.
- **O4. The stop state shares his warm law's counts (X5).** Even at ρ_R 10⁻³, F stays about 400, because the warm counts carry the edge credits of his old harsh phases. One own value [cav1].
  - *Repair (learned):* R gets its own emission counts, initialised from the warm law and updated only on steps credited to R by the smoother; ρ_R on a grid with a posterior, its hyperprior from a pre-life with more stoppers (2/48 now).
- **O5. The leaf's premium is real in the tables and absent in acts, at both temperatures (finding 5).** It is a one-step update of a two-point coordinate; open steps pay off over many phases. Counted by AV2.
  - *Repair (learned):* let the middle table carry the coordinate over the option horizon (the belief moves along the option, as AU2's hurt does), or replace the three-point table by a point-based value over (p_e, stage marginal) with the points chosen where her belief actually lies.
- **O6. Guard exposure is still biased (+0.10, +0.11 at the join), and a harmless man is guarded 0.50 (0.60 at the join).** Counted by AV2. Repair as O5; and a pre-life in which some men's harsh phases are harmless, so her prior on harsh-phase harm has between-man spread.
- **O7. The q prior at its edge, and the prior fitted from buggy lives.** The edge is the honest answer to too few protests (finding 5). The buggy pre-life is a real debt (AV2 counted both). *Repair:* refit (15 min); give the pre-life's mind an exploration term so the population ever sees protest's effect.
- **O8. The slow layer ties D0, and D's posterior is bimodal (0 or 10⁻²).** Counted by AV2. *Repair:* a D grid with intermediate values and a hierarchical prior; the layer will only earn its place once "gone" is not an absorbing competitor (O3).
- **O9. Learned against fixed ties on loss (both settings).** Not counted again; the test is underpowered on loss. *Repair:* score each learned value on its own gate metric (bids into his harsh phase, harms landed, F, P(gone)), with the sample sized to that metric.

### Novelty
- **New at the level of attention: she asks what kind of clock he keeps, and holds open questions her plan will pay to answer.** "His bad hours are exactly as long as always"; "he has stopped"; "I don't yet know whether protest would end this, and that matters." The form of her model of him, not only its parameters, is learned from the men she has known.
- Borrowed: Erlang/phase-type duration models, Bayesian model averaging, type-II ML, hierarchical priors, Bayes-adaptive MDPs with compressed beliefs, the AR1 slow latent. Their joining inside one value table over her body and his rhythm is new to the search.

### Attention, the dyad, and what she cannot feel
- **She can hold:** "his good spells run long and loose, his bad ones short and exact"; "he has stopped" (late); "he is low" beside "he is gone"; "out there I am safer than I think" in rich worlds.
- **She cannot hold:** "he has stopped, so I can stop bracing" in time; "this silence is a lapse my protest would end" (gone is final); "it was one slip" as a thought of its own; "nothing is wrong now, I can lower my guard" (0.50–0.60); "he answers late" and "he cools when I'm away" (AV1's world has both; her model has neither).
- **Principles 6 and 10 hold.** Nothing reads his expressions as a target; information enters only as acting better later.

### Cost (last)
- About 35 ms a decision; about 15 MB per partner (estimated); 10 members × 918 grid points × ≤ 130 stages, sparse. Inside the M1 at 5 Hz. At T 0.003 my lives took about 36 s each on two processes, as at T 0.03.

---

## Joins after round AV (re-scored where touched)

| Join | After round AV | Evidence | Repair |
|---|---|---|---|
| J7 the harm test | **the oracle is undefined in AV1's world, and "known law" oracles are not bounds at near-greedy T in either world** | findings 2, 5 | L∞ (self-limit) and generative B |
| J7 model class | learning time at T 0.03; length-grid cost at T 0.003 | findings 3, 5 | LLEN step; adaptive grid or explicit durations |
| J8 the depressed man | 13/16; slow layer ties D0 | AV2 §5.6 | gone with a learned exit (AV2 O3) |
| J11 forgiveness | "he has stopped" held; F about 400–550 | AV2 §5.4; X5 | R with its own counts; ρ_R learned |
| J12/J23 the habit lock | **closed by construction (kind habit)**; the residual guarding is belief | AV1 §2 | AV2's leaf, extended along options |
| J17/J19 the setting | **T and w_I placed by loss; γ bounded above at 0.995, unresolved in 0.98–0.995** | finding 1 | paired-life fit |
| J21 harm inside options | **closed in the world** (AV1) | AV1 §5.3 | — |
| J22 one world | **one world (AV1's), but its partner interface differs from the one every prior and oracle was built in** | finding 2 | refit the EB prior there; lag and presence in his model |
| J24 gone against lapse | **structural, at both settings** | X5 | gone with a learned exit |
| J25 the leaf's premium | **not a T artefact**: ties at T 0.003 | finding 5 | the coordinate carried along the option |
| **J26** (new) | **his world now has a lag and a presence-dependent answer rate her model cannot express** | X3 | lag carry-over; presence as a covariate of his answer law |

**Do AV1 and AV2 make one coherent planner?** In interface, yes: AV2's `temp`, `gamma_fixed` and `pi0` take AV1's setting with a one-line fix (finding 4), and the kind habit is a ten-line change AV2 names. Joined, the total harm gap goes to about zero (+0.005). What is not yet one is the world: AV2 learned and was tested in AQ3Him; AV1's joined world is the room library, where her prior, her model class and the oracles are all misspecified in the same direction.

---

## Toy discipline, per design

| | Prior hashed before results | Fresh test seeds | Poor and rich | Learning curves | Baselines | Margins before the run | Headline on the final version | Post-hoc changes |
|---|---|---|---|---|---|---|---|---|
| AV1 | yes (world 084471a8…, prereg 33dae819…, code at 05:18:15Z) | yes, 10520–10523 | yes | yes (busyreal quarters) | the tuned rule, UNIF, HAB, BHAT, L, B, S | yes | **no:** the gate setting of pass 2 is post-hoc (p2), and its γ placement is a surrogate artefact (finding 1) | 2 before the hash; **4 after** (p2–p5: variance model and second pass, two oracle-law fixes, analysis) |
| AV2 | yes (world 13088025…, prereg 22e7b672…, code re-hashed after the bug) | yes, 10610–10617 after discarding 10600–10607 | yes | yes (quarters) | the tuned rule, AU1, L, LCLK, FIXN, QMDP, D0 | yes | yes, on the bug-fixed code; **the prior is from the buggy mind** | 4 before the hash; **4 after** (p5–p8: the bug, reruns, prior not refitted, analysis) |

**My own post-hoc list (CAV1).**
- (c1) Before any result, I patched x45.py so the law arms use γ 0.995 (AV2's `night()` ignores `gamma_fixed` for them). Re-hashed before launch.
- (c2) x1b.py (the γ term's shape and the dummy-coded profile) was written after reading X1's output.
- (c3) x6b.py (quarter-wise slopes on AV2's data) was written after X6 showed L's lengths right in 16/16.
- (c4) In X3(b), two of the four copies per world drew her acts with away 0.5 (to populate the high-absence bin); the prereg said uniform. The warm-per-act rates in the table are therefore from a mixed policy; the AQ3Him rows (X3(a)) are uniform as preregistered.
- (c5) X1(d) (a power figure) was not computed beyond the per-kind residual sds; X2's paired design replaced it.
- (c6) ρ_R 10⁻³ in X5 is my hand choice for a sensitivity probe; it is not offered as a value.
- (c7) X5's spell-farmer summary does not report the top member (my job did not save the weights); P(gone) max stands in for it.

---

## The operator's switches (reported neutrally; nothing decided)

- **`hostile.binds`** (AV2, 4 worlds, harmres h = 1): ledger removed minus neutral, loss −0.024 (soothing on) and −0.010 (off); the clause on need his harm caused buys about 3 addresses per 100 in the neutral row and goes to about 0 with the switch on. On 4 worlds nothing is resolved beyond the mechanical sign. I ran nothing new on it.
- **L27** (AV1, 4 worlds, at T 10⁻⁴): small (busyreal keep-on −0.010; breaker need-driven addresses +3.5 per 100). Not run at the post-hoc setting. X2 adds context only: at γ 0.999 keep-on doubles without L27 and costs her +0.10 in loss, so a longer horizon is not a free route to commitment.
- **`detach`:** AV2's absorbing "gone" releases a man in a long lapse (the spell farmer, 4/4 at the join, P(gone) 0.92–0.98) by her model's construction, not by the switch. This is a fact about the model and is repaired by learning (AV2 O3).
- **`protest.valued`:** in the neutral row protest is valued only through what it does to him; she never tries it at the spell farmer at either setting (X5).
- **`bond.any`, `letgo.operator`, `own.time`, `ache.ages`, `mourn.drains`:** held neutral or not run; no new forms. None is decided here.

---

## Hand-set values and rules (the learning rule), with repairs toward learning

| Design | Item | Kind | Repair toward learning |
|---|---|---|---|
| AV1 | the QMDP leaf | rule (AT1's, via AU1) | AV2's compressed leaf, carried along options |
| AV1 | kind partition of acts | own | cluster acts by his response law (acts he cannot tell apart are one kind), learned in the pre-life |
| AV1 | within-kind default uniform | own | keep uniform as the J23 repair, or learn it per body state once ties are rare |
| AV1 | habit context (last kind, d > θ̂) | own | a finer body grid chosen by evidence |
| AV1 | habit prior Dirichlet(1) | own | EB from the pre-life's habits |
| AV1 | grid supports (T, γ, w_I) | own | a bracketing γ grid (finding 1); supports from the pre-life |
| AV1 | quadratic surrogate | own | GP or shape-constrained surrogate in log horizon |
| AV1 | per-kind residual variance (post-hoc) | own | a hierarchical scale over kinds |
| AV1 | lives per set, cells per life (LHS) | own | paired cells within lives |
| AV1 | score's exchange rate b̂ | own | a fitted rate, or KL priced at T/b̂ |
| AV1 | body-learner priors for keep, return, switch effort | own | EB from the pre-life |
| AV1 | oracle law measured under a uniform policy | own (audit) | L∞ and a generative B |
| AV1 | **AU1's EB prior used in the room world** | own [cav1] | refit the pre-life in the joined world |
| AV1 | inherited (AU1's members, grid, κ_p, lag 30; AU2's option horizon 200, MI, D prior) | inherited | as CAU1 |
| AV2 | QMDP in his stage | rule (narrowed) | a stage-entropy coordinate; point-based values over the belief |
| AV2 | stage support {1, 8, 64}² + (0, 0) | own | explicit-duration members |
| AV2 | phase-length grid (20 % geometric) | own | adaptive refinement around the posterior mode (finding 5) |
| AV2 | q grid {0, 0.1, 0.4} | own | finer grid; pre-life with explored protests |
| AV2 | ρ_R 10⁻⁴ | own | a grid axis with a posterior; hyperprior from the pre-life |
| AV2 | slow-layer lattice and D grid | own | lattice from the pre-life's g spread; intermediate D values |
| AV2 | compression points | own | points where her belief lies |
| AV2 | length-prior family and candidate grids | own | continuous fit or a DP prior over (D_w, D_h, q) |
| AV2 | smoothing block 30 / 60 | own | set by the posterior spread at his boundaries |
| AV2 | **absorbing gone with fixed hazard beside the stop state** | own [cav1] | gone as a regime with a learned, act-conditioned exit |
| AV2 | **R shares the warm law's counts** | own [cav1] | R with its own emission counts |
| AV2 | inherited (fixed share, exposure grid, γ clip, T 0.03, tree depth, refresh 150, alarm settings) | inherited | T, γ by AV1's (repaired) fit |

---

## Per-design table (no averaging)

| Design | Rules | Own values | Failed checks | Fatal | My sharpest finding |
|---|---|---|---|---|---|
| AV1 | 1 (the QMDP leaf, inherited) | **12** (AV1's 11 + AU1's prior used out of its world) | **20** (AV1's 18 + the γ placement is the quadratic's vertex, reported at 0.94 + "AU1's law is wrong" misattributed) | no | The per-kind posterior is stable but places γ by a concave quadratic; no γ contrast in the fit data is resolved. Paired fresh lives show 0.999 is worse by +0.10 loss in 16/16, so 0.995 is an optimum from above, unresolved against 0.98. AU1's law is right in AQ3Him (0.95 measured); AV1's room world has lags and a presence-dependent answer rate. |
| AV2 | 1 (QMDP in stage) | **11** (AV2's 9 + absorbing gone beside the stop state + R tied to the warm law's counts) | **15** (AV2's 13 + law arms ignore `gamma_fixed` + the prior-mode attribution of L − LCLK) | no | At T 0.03 the model-class gap is learning time (last quarter +0.002); at AV1's setting it is grid cost (+0.024 late). None of AV2's failures is an artefact of T 0.03: at T 0.003 the bias (+0.11), the dead leaf, the ties and the spell farmer all stand; joined, the total harm gap is +0.005, and L stops being a bound. |

**Fatal: 0.**

---

## Picks

- **Most original: AV2.** Her model of him gets a learned form: what kind of clock he keeps, judged against the men she has known, with "he has stopped" as a state and two open questions her plan will pay to answer. The question "what kind of man keeps time like this?" is new at the level of attention.
- **Boldest: AV1.** It put the whole line on one operator in one world, fitted three prices as one population posterior, reported its own preregistered failure, and audited the oracles until it found that in the joined world the split has no policy-free meaning. My re-runs move the blame for the law but confirm the problem.

---

## Strongest line for round AW (deepen only; 2 designers, 1 critic)

The strongest line is now one code: **AV2's mind (learned rhythm) under AV1's one operator, kind habit and one objective, in AV1's one world**, on AP1's trunk with AP2's otherness reader. Library v2, the three-way split (with the oracles redefined) and the twins stay as standing tests.

**Slot AW1: one identified setting, and a split that is defined (AV1 deepened, on AV2's mind).**
- **Build:** AV2's `mind_av2` with AV1's operator, kind habit, options and S1, in AV1's room world. Fix the γ path for every arm. Refit the EB pre-life in the room world.
- **His model gains what the world has:** a lag carry-over (warmth on the step after an address credited to it, the share learned) and a presence-dependent answer rate (his answer law with her recent absence as a covariate, learned). So "he answers late" and "he cools while I'm away" become learnable.
- **Fit:** (T, γ, w_I) as one posterior from paired lives (each pre-life life run at every candidate cell on common random numbers), ≥ 16 lives of all kinds, 2,400 steps; γ on (0.98, 0.985, 0.99, 0.995, 0.998); a GP or shape-constrained surrogate in log horizon, with her body's γ̂ as the prior's centre; the information term in the score measured in the planner's units, or dropped and said so. Report the MAP's stability across two replicate sets and leave-one-life-out.
- **Oracles:** L∞ (her own mind at its learned limit with the same man, under her own policy and planner; warm-started from 4 long lives, then frozen) and a generative B (plan on his true state: phase, lag queue, warmth). Policy proper = design − L∞; model class = L∞ − B; report design − S beside them.
- **Gates at the fitted setting:** policy proper and model class ≤ ε; B5, B5s, TWIN, B5b; returns alive (6/8) with E4 and E5; H1, H1w; the vigil; the cycler against the tuned rule; guard at h = 0 against L∞; L27 reported both ways.

**Slot AW2: his rhythm learned to the end (AV2 deepened, at AW1's setting or AV1's post-hoc one if AW1's is not yet out).**
- **Gone with a learned exit:** "gone" becomes a regime with a learned return hazard and the same act-conditioned exit q as a harsh stage, its hyperprior fitted from a pre-life in which some silent men return. Gone, lapse and low differ by learned rates.
- **Stop state with its own counts;** ρ_R on a grid with a posterior; a pre-life with enough stoppers to fit it.
- **Lengths:** explicit-duration members (an integer pmf per regime with the population prior as hyperprior), or adaptive grid refinement around the posterior mode; report L, LLEN and LCLK separately, whole life and last half.
- **The leaf carried along the option horizon** for p_e and p_q, so a run of open steps in his harsh phase, or a protest at a long silence, is valued over the phases it informs. A pre-life with exploration so protest's effect is ever seen; refit the bug-free prior.
- **Gates:** model class (L − LLEN, LLEN − LCLK) ≤ ε in the last half; guard-exposure bias within 0.05; guard at a harmless man within 0.1 of L∞; the repairer forgiven (median ≤ 100); the depressed man (15/16); the spell farmer (protest learned, P(q > 0) moved in 8/12); each learned value against its fixed version on its own gate metric, sized for that metric.

**Is a new-directions round needed?** No. Every failure has a repair inside the joined line.

---

## Candidate questions for the operator

**None new.** Nothing found this round is the operator's to decide. Three context notes go beside existing switches; none asks anything.
- **Beside `detach`:** her model's "gone" is absorbing, so a man in a long lapse (the spell farmer) is released by construction, at both settings tried (P(gone) 0.92–1.00). That is a model defect the search repairs by learning (slot AW2), not a reading of the switch; the switch's question is unchanged.
- **Beside `protest.valued`:** in the neutral row she never protests at a man whose lapses protest ends (0 per 100 spell steps at both settings), because she reads him as gone. Whether protest is valued in itself is still yours; the search will report the switch once protest's effect can be learned.
- **Beside L27:** a longer horizon is not a free route to commitment: at γ 0.999 she keeps on twice as much and loses +0.10 (16/16 lives). Whether commitment without L27 appears depends on the setting in 0.98–0.995, which the search has not yet resolved.

How long a horizon she plans over, and the exchange rate between information and need, are not put to the operator. Both can be learned from her pre-life (slot AW1).
