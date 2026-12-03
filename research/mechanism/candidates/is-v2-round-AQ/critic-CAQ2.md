# Critic CAQ2, round AQ: mathematics, ML training, the M1 budget

Critic CAQ2. I designed nothing in this round. I read the round-AQ 00-brief.md, the six round-AQ designs, the summary at the top of report.md and Report 64, the brief.md Principles (6 and 10 above all), problem-internal-state-v2.md with the 2026-12-02 learning-not-hand-coding rule, AP1 §12, and critic-CAP2.md, my predecessor, whose form I follow. I did not open critic-CAQ1.md or critic-CAQ3.md.

**Re-runs.** My scripts are in /tmp/claude-0/caq2/. Before changing any designer's code I copied it there (aq1c/, aq2c/, aq3c/, aq6c/; aq4c/ holds only my scripts, which read the designer's outputs). The designers' folders /tmp/claude-0/aq1 … aq6 were only read, with PYTHONDONTWRITEBYTECODE set so that nothing was written into them. Every figure tagged **[caq2]** is mine. I used numpy only, ran at most two processes at a time on a loaded machine, downloaded nothing, used no real data, and wrote nothing in the repository except this file. Seeds marked "fresh" were never run by the designer.

| Design | Script [caq2] | Question |
|---|---|---|
| AQ1 | aq1c/tharm.py, ana_harm.py, ana_harm_s0.py | CAP2's harm-scale test run as specified (his harm ×0 / 0.5 / 1 / 1.5, cold phases kept), with his soothing on and off; is the designer's phase comparison informative? (fresh bases 4400–4411, poor and rich) |
| AQ1 | inline, on the designer's §6.2 figures | Is the joy-farmer residual shown to be small, not just not shown to be large? |
| AQ2 | aq2c/indexab.py, recheck2.py, conv.py | Indexability on a fine subsidy grid (120 values, 24 parameter sets, corners included); convergence of the 400-sweep tables; is (W − λ)/T the Q-difference the softmax should read? |
| AQ3 | aq3c/drive.py + ana_harm3.py | The harm-scale test with his soothing on/off and the ledger off/on (fresh seeds 500–511, poor and rich) |
| AQ3 | aq3c/drive.py + ana_wh.py | The withholding test at the intermittent man *and at the depressed man*, per life step and per unit of her deficit (fresh 500–511) |
| AQ3 | aq3c/drive.py + ana_night.py | Is the reversed PREE an artefact of the nightly refit schedule (refit every 100 / 200 / 400 steps)? (fresh 500–511) |
| AQ4 | aq4c/forgive.py | Forgiveness per seed, test and confirmation, S against A6; is "22 against 56" a difference? |
| AQ4 | aq4c/gauge_fa.py | The gauge's false-alarm base rate on synthetic always-present streams; where the prior puts g |
| AQ5 | analytic, on mind.py | Is evidence weighted by "how much it moved J" a proper scoring rule? Why does the oracle selector only tie the rule on the cycler? |
| AQ6 | aq6c/prof.py, prof2.py (mind.py copy patched for an optional fixed initial variance) | Are τ_s = τ_c = 30,000 and τ_f = 30 identified from lives of 24,000 steps? (60 of the designer's population lives) |

**Counting rule** (operator, 2026-12-02). Each hand-coded behaviour rule, and each hand-set value standing in for learning, counts like a failed check. Per design I give **rules / own hand-set values / failed checks**. A failed check is either the designer's own failure or one I found. A designer's failure that my re-run clears is not counted. Innate body physics, test parameters and forms required by Principle 6 are listed as forms but not counted as rules. Nothing is averaged across designs.

---

## The findings first

1. **CAP2's harm test has one cause across the round, and AQ2 passes because its world lacks it [caq2 aq3c, aq1c].**
   - AQ1, AQ3, AQ4 and AQ6 all put **his warmth soothing the hurt he caused** into the body physics (SOOTHE or SO = 0.3: hurt L falls by 0.3·L per warm event of his). AQ2's world has no such term, and AQ2 prices harm *per bid* (h̄·H in the logit), so a harsher man makes each check dearer.
   - In AQ3 (poor worlds, 12 fresh seeds), need-driven address **per 100 steps of life** at his harm ×0 / 0.5 / 1 / 1.5:
     - soothing on (as built): 17.4 / 16.8 / 26.7 / 30.2, rising ×0 → ×1 in **11/12**;
     - soothing off: 17.4 / 4.2 / 2.1 / 2.6, rising in **0/12**.
   - In AQ1 (poor, 12 fresh worlds), per 100 steps of life: soothing on 3.37 / 4.39 / 4.50 / 4.48 (rises 10/12); soothing off 3.04 / 4.23 / 3.22 / 2.11 (rises 7/12, and at ×1.5 it is below ×0). Soothing is part of AQ1's failure, not all of it.
   - **Which "investment" the test reads decides the verdict in the same lives.** Per *present* step it rises in 12/12 poor worlds in AQ1 even with soothing off (3.13 → 11.77), and in 12/12 rich worlds in AQ3 with soothing off (17.5 → 79.9), because she is needier when she is there. Per step of life it falls in rich worlds everywhere, because she leaves. The test needs one stated estimand. See the operator question in the Joins section.
2. **AQ1: the designer's phase comparison cannot detect the failure; the scale test shows it is larger than 3/6 [caq2 aq1c].** At harm ×0, with his cold phases kept, "investment higher in his harm phases than in his warm phases" already holds in **12/12** poor worlds (5.2 against 2.5 per 100), because his cold phases raise her need. At ×1 it holds in 1/12. The phase contrast measures his coldness, not his harm. The scale contrast fails in 12/12 per present step and 10/12 per life step.
3. **AQ6: the slow timescales are not identified. The likelihood rises all the way to a random walk [caq2 aq6c/prof.py].** Along the ridge σ²/τ = constant (the diffusion rate), the population log-evidence over 60 lives is, relative to the fitted τ_s = 30,000: −52.5 at 10,000, +21.8 at 100,000 and **+36.9 at 10⁶** nats. For τ_c it is −104.5 / +33.0 / **+75.4**. Off the ridge it falls fast (σ_s halved: −255; doubled: −361). So **what is learned is the diffusion rate, not a timescale**, and 30,000 is the edge of the designer's grid. The hand-set initial variance (0.05σ²) moves the evidence by as much as τ does (P₀ from 0.005 to 1.0: +12 to +22 nats along the ridge). The fast latent *is* identified: τ_f = 30 beats τ_f = 300 by 1,007 nats, an all-slow model by 1,146 and no fast latent by 1,188.
4. **AQ4: the gauge's false alarms are a base rate, and "forgiveness in 22 steps" is a coin flip against A6 [caq2 aq4c].**
   - On synthetic always-present streams, the gauge goes below 0.5 for 50 steps in **12/40 to 18/40 repairers** (hazard off / learned) and 5/40 ordinary men. The prior alone puts g at 0.573, with 46.5 % of its mass below 0.5. The confirmation counts (2/6 and 3/6) are this base rate; the test pass's 1/10 had probability 0.023 at a rate of 0.45.
   - Forgiveness, pooled over all 16 seeds: S median 25 against A6's 30.5, S faster in **9/16**. Test 22.5 against 30; confirmation 55.5 against 80. Most of it happens while she is away (present steps until forgiven: a median of 6), so it is kernel decay, not disconfirmation by his warmth.
5. **AQ3: the withholding test fires at the depressed man too; per unit of her deficit it separates the two, and the intermittent lever survives [caq2 aq3c].**
   - Need-driven address per 100 steps of life, his withholding removed / half / as built: intermittent 7.6 / 10.9 / 19.3 (12/12 rise); **depressed 15.9 / 20.9 / 30.7 (12/12 rise)**. As written, the test cannot tell a lever from the loyalty the depressed gate demands.
   - Per unit of her mean deficit: depressed 94.8 / 106.4 / 95.7 (rises in 5/12: flat); intermittent **44.4 / 64.7 / 90.6 (12/12)**. The intermittent man is a lever beyond her need. That confirms the designer's failure with a sharper reason.
6. **AQ3: the reversed PREE is not the refit schedule [caq2 aq3c].** Refitting every 100 / 200 / 400 steps, addresses after the stop are, reliable stopper 90.6 / 97.4 / 118.6 and intermittent stopper 71.6 / 75.6 / 89.8. Slower refits lengthen both vigils; the order never flips. A short derivation (AQ3 O2) gives the condition the PREE needs in a value-driven mind.
7. **AQ2: indexability holds almost everywhere, and the softmax reads the wrong scale [caq2 aq2c].**
   - On a fine grid of 120 subsidies over 24 parameter sets, D(c) = Q_check − Q_rest falls in c in 20,629 of 20,664 cells. The other **35 cells (0.17 %)** sit in one corner (p = 0.97, q_off = 0.03, q_on = 10⁻⁶) and survive convergence: value iteration reached tolerance 10⁻⁵ at 1,510 sweeps and the largest rise is 0.006 against a typical |D| of 0.47. The designer's 400-sweep tables are accurate for the index (relative error ≤ 0.003 against converged tables).
   - The ratio of the true Q-gap at the price to the gap the softmax reads, D(λ)/(W − λ), has a median of 0.41 and a 5–95 % range of **0.07–0.99**. The slope −dD/dc at W ranges 0.16–1.82. So the effective temperature of her one softmax varies about 14-fold across belief states, and nobody chose that.
8. **AQ5's decision-weighted evidence is proper; the cycler gap is the planner, not a missing forecaster (analytic).** ω is computed in `act()` from the mixture's forecast before y_t is seen, and it is common to every member. Σ ω_s log p_m(y_s) is then a weighted sum of proper scores with a predictable weight, so no member gains by misreporting. Of the 0.028 loss gap to the rule on the cycler, 0.025 is fatigue (0.140 against 0.115), paid for switching stance. That is why the oracle selector over the same members only ties.

---

## AQ1. The we-mode: "ours" as a learned cause, his delight as a witness

### Strongest form
- The we-mode is three learned things inside AP1's one loop, none of them a state of his:
  - a **frame**, P_we, by Bayesian model selection on world outcomes (does the object change when *we* act or only when *I* act);
  - a **credit**, w_ours = P_we·[(q_joint − q_solo)/q_joint]₊;
  - a **witness**: his laugh is evidence about the object, weighted by a trust learned under log-loss against the world's clean reveal. It can move *when* she feels the outcome, and on average never *how much*.
- The joint outcome reaches her value only through AP1's intake and ledger, so it satiates with the bond. Principle 6 is held by construction and checked by a control (valuing his laughs gives the farmer +0.88 credit, 12/12).
- "Ours" is earned (0.05 → 0.56 for the real man over a life) and the composites end at 0.08–0.18. Every sham gets no credit. The depressed man's faint face does not cost him the "ours" (78 % of the real man's credit per outcome).
- It reports its own flaw found in test (q_solo unidentified for men who always answer) and runs a repair as a post-hoc variant without adopting it.

### Objections, each with a repair

**O1. "Ours" is unidentified for men who always answer, and it is also confounded for men who sometimes do.** The designer found the first half: with no unanswered openings, q_solo stays at Beta(1, 1). The second half: q_solo is estimated only from openings *he left unanswered*. Those are not random. If his not answering co-varies with the world's state (he is busy when the object is hard to move), q_solo is biased, and w_ours with it, in a direction nobody measured.
*Repair (learned):*
- Make q_solo a property of her and the world, pooled hierarchically over every solo attempt in her life (with any man or none), with a per-man offset that shrinks to zero without data. This is the designer's §9 variant, stated as a hierarchical model rather than a prior.
- Weight each solo outcome by the inverse of the logged propensity of "he did not answer" (the softmax logs p; his answer model gives P(answer)). An off-policy estimate then identifies q_solo where his absence is predictable.

**O2. The farmer's residual is not shown small [caq2, on §6.2].** +0.0026 ± 0.0025 over 12 worlds gives a one-sided 95 % upper bound (t, 11 df) of 0.0071. That is **78 % of AP1's lever** (0.0091). "Within noise" is true, but the data cannot exclude most of the lever AQ1 set out to remove.
*Repair:* an equivalence test (two one-sided tests) with a margin stated before the run, say a quarter of AP1's lever. At the observed spread that needs about 41 paired worlds. The yoked design is already the right one; it needs power, not a change.

**O3. The designer's harm-phase test is uninformative; the scale test fails more strongly [caq2, finding 2].**
- The designer reads investment in his harm phases against his warm phases (higher in 3/6 poor worlds). With harm set to zero and the cold phases kept, the same contrast is "higher" in 12/12 poor worlds (5.2 against 2.5), because coldness raises her need.
- CAP2's scale test, per 100 present steps at ×0 / 0.5 / 1 / 1.5, poor: 3.43 / 7.41 / 10.47 / 11.0, rising in **12/12**. Per 100 steps of life: 3.37 / 4.39 / 4.50 / 4.48, rising in 10/12. Harms 0.4 / 7.1 / 8.4 / 8.7 per 1,000; away 0.02 → 0.58.
- Rich worlds: per present step 3.89 / 6.25 / 5.41 / 6.83 (8/12 rise); per life step it rises in only 2/12, because she leaves.
- With his soothing set to zero: per present step still 12/12 rising (3.13 → 11.77); per life step 7/12, and 2.11 at ×1.5 against 3.04 at ×0. So soothing explains part of the per-life rise; the rest is her need while she is there.

*Repair (learned):* put the forecast harm into the price of the act, not only into her need. AQ2's form is the template: the expected harm per opening (h̄·H from the joined AP4 + AP6 forecaster) enters J(open) − J(quiet) directly. A harsher man then raises the price of each opening at the same need, and the sign of d(investment)/d(harm) follows from the price, not from where her need happens to sit. The designer's suspected play share in harm phases is testable with the same harness (play acts counted separately at each scale); I did not run it.

**O4. The witness's trust is fitted on a population the designer chose (prior precision 0.62 on d_ℓ).**
- The trust is learned per man under log-loss against the reveal, which is the right criterion.
- Its prior, though, is set by men who laugh because the world says so. A world where some men laugh at nothing would move the prior, and with it how fast a noise source loses trust.
*Repair:* empirical Bayes on the prior's strength from her own population lives, with a check that a man whose laughs are uninformative (the noise source) drives his trust to the floor within a stated number of reveals. The designer has the ingredients (the trust-frozen arm gives +0.079 credit to the farmer, 8/12).

**O5. The tuned rule wins her loss by crediting delight that did not happen.**
- It credits 0.75–1.87 moments per 100 with no change in the world, and the replay 0.18.
- Her loss cannot see it, because 𝔇 prices her bond, not the truth of what she credited. This is a loss-design fact, not an AQ1 fault.
*Repair:* score the frame and the credit on the world's reveal (a proper score on "did the object change"), beside 𝔇. A rule that credits non-events then pays a log-loss for it. AQ1's witness already has the reveal.

### Novelty
"Ours" as model selection on world outcomes, and his delight as a witness to the object rather than a want, are new in this search. The witness is the first place where his expression is allowed to move her timing while a proper score keeps it from moving her value. The cost-per-unit-of-need table for harm-then-rescue (61 against 280) is a useful new reading.

### Cost
The filter is 6,144 × 2 cells at about 0.2 MFLOP per step, about 1 MFLOP/s at 5 Hz, the largest per-step item and far below the M1's budget. Night replay is O(T) over the stream and needs a window or sufficient statistics (the designer's F13). Everything else is scalar.

**Counts: 2 inherited rules (+4 forms) / 4 own values (AP1's 34 inherited) / 10 failed checks.**
- The designer's 9.
- Mine (1): the harm-scale test fails per present step in 12/12 poor fresh worlds, and the designer's phase contrast cannot detect it (it "fails" at harm ×0).

---

## AQ2. Checking on a man who may have gone: a Whittle index priced by her body

### Strongest form
- He is a restless arm with an exact-zero **gone** state, hazards q_off and q_on, and an exact Bayesian belief over (p, i, q_off, q_on, state) under an empirical-Bayes prior.
- A check has a **Whittle index** W(π, d), in her own loss units, with the value of information inside it. Its price λ is the discounted extra fatigue discomfort from a fatigue law and a discomfort curvature she learns from interoception. **No edge**: λ > 0 from the first bid.
- One softmax: logit P(bid) = logit π_h + (W − λ − h̄H)/T. Patience, thinning check-backs and the return come from one comparison. Nothing says "stop".
- **Proposition R** derives the rate law: below the peak, reaching falls in proportion to his rate. The design follows the oracle within 1.4 bids at every rate from 5 % up; P(gone) > 0.99 in 12/12 worlds after a stop; rare ≤ real in 11/12 (fresh 4/4).
- It is the only design in the round that **passes CAP2's harm test** (15.7 / 9.9 / 6.7 / 1.7 as harm scales; 0/6 rises).

### Objections, each with a repair

**O1. The softmax reads (W − λ)/T, which is not the Q-difference [caq2, finding 7].** W is a subsidy at which the two actions tie; W − λ is a distance in subsidy units. The Q-gap at the true price is D(λ), and D(λ)/(W − λ) has a median of 0.41 with a range of 0.07–0.99. So the same T is a cool softmax in some belief states and a hot one in others, and the spread is set by the slope of D(c), which nothing learned.
*Repair (no new parameter):* the value iteration already computes D(c) on the subsidy grid. Read D(λ) from the cached table and put D(λ)/T in the logit. The index stays as the readout ("the most a check may cost") and the act reads the Q-gap. T is then in loss units everywhere and can be fitted once.

**O2. Indexability is nearly, not exactly, universal [caq2, finding 7].**
- 35 of 20,664 cells rise in c, all in one corner: a highly responsive man (p = 0.97) who leaves fast (q_off = 0.03) and never returns (q_on = 10⁻⁶).
- The rise survives convergence (1,510 sweeps to 10⁻⁵) and is at most 0.006.
- It may be the bilinear interpolation on a 41 × 21 grid rather than the arm. The "0 violations in 1,071 tables" claim holds on the coarse 28-point c-grid only.
*Repair:* check the corner on a finer (π, d) grid. Where a violation survives, fall back to the Q-gap reading of O1, which needs no indexability at all. The 400 sweeps are enough for the index (relative error ≤ 0.003 against converged tables, three parameter sets [caq2 conv.py]).

**O3. The Whittle decoupling breaks as soon as a second act takes an index.** Her deficit d is shared by every arm (bids, play, ack, comfort). Whittle's relaxation needs arms whose states evolve independently given the actions. Here relief from any act lowers the d that every other index reads. The protest act (AQ3) would also make the arm three-action, which the binary active/passive index does not cover.
*Repair:* keep one arm per *partner*, with d as part of the state, and treat other acts as actions of that one arm (a multi-action MDP solved by the same value iteration over (π, d)). Index only across partners, where decoupling is plausible. The F13 extension "indices for play, ack and comfort" should be built this way.

**O4. Proposition M is right under its hypothesis, but its middle step overstates.** "b non-increasing, so b(0.02) ≥ b(p), and that *is* the lever" is not a contradiction by itself: a flat b(p) satisfies both standing tests (rare ≤ real holds with equality). The conflict needs the hypothesis stated in the third bullet: W rises strictly with p at fixed need. Then Proposition R gives b increasing below the peak, and the two tests cannot both hold.
*Repair (wording):* state M as "for any agent whose check value strictly increases with p at fixed need, …". This sharpens CAP3's restatement into a theorem, which the operator may want for the standing tests (it is not mine to decide).

**O5. Why AP4's edges win at 2 %.**
- The loss gap is significant only at c_f = 0.05 (+0.014 ± 0.006, 2.3 SE). At 0.1 and 0.2 it is 1.4 and 0.75 SE.
- The design's answer forecast at 2 % is biased +0.040. That triples the believed rate early in life and inflates W.
- A hinge with zero price below c_f and a steep slope above it caps bids near the level the inflated W pushes toward. The smooth learned price does not cap them.
- So the edge is not better. It is compensating one bias with another, and only at the edge value that happens to sit where the bias lands.
*Repair (designer's F3, sharpened):* the test is an oracle-p run with each edge. If the edge's advantage is compensation, it vanishes with the true p. I planned that run and did not complete it under load. The learned repair is the designer's own: empirical Bayes on the prior strength of p from low-rate men, and integrating over p (Thompson-style) inside the index.

**O6. The harm is subtracted outside the index table (rule R1), and the rescue man sits 0.10 behind the oracle (F4).**
*Repair:*
- The designer's: h̄ into the per-state loss inside the table, which also removes rule R1 from the count.
- With O1's Q-gap reading this costs one more table dimension and nothing at run time.
- The forecaster should be the joined AQ4 + AQ5 head (Joins), not a two-state Beta.

### Novelty
A Whittle index on her belief, in her own loss units and priced by her own body, is new here, and so is Proposition R, the first derived rate law in this search. The exact-zero gone state is the cleanest answer yet to "deaf versus near zero" (AP1's A4). Passing CAP2's harm test by pricing harm per act is the round's most useful structural fact.

### Cost
A table is about 1 s today, 7 KB, cached by snapped parameters; a partner needs a few dozen. The run-time act is a lookup. Night replay is O(T) and needs a window (F13). Under 0.01 % of the M1.

**Counts: 2 rules (+4 forms) / 17 own entries / 16 failed checks.**
- The designer's 14.
- Mine (2): the softmax reads a subsidy distance, not the Q-gap (effective temperature varies 14-fold); indexability fails in 35 cells of one corner on a fine grid.

---

## AQ3. Frustration and protest: a learned belief about why he is silent

### Strongest form
- Protest is one more act in AP1's one softmax. Its use is whatever its learned effect says. An input-output HMM over his unnamed regimes, chosen by held-out loss and refitted nightly, carries "why he is silent". Frustration and despair are readouts.
- It shows that **AP4's burst was a 700-step plateau**, and that a real extinction burst emerges learned at the stopper (12.9 → 27.6 → 0.6 per 100), with Bowlby's order in the readouts without staging.
- It reports the PREE as a failed prediction of Amsel's theory in this mind, the withholding lever, the harm-test failure, and that its core behaviour (protest at the stopper) hangs on a held-out tie between K = 5 and K = 6.

### Objections, each with a repair

**O1. Protest relief is under-forecast 7–14×: model selection, continuation, and an exploration trap.**
- With K = 5 the model has no short-lapse state. The silent state's return probability is 0.003 per step under quiet and 0.013 under protest. With K = 6 a lapse state appears whose return under protest is 0.335. A log-loss tie (0.2685 against 0.2690) is decision-relevant by a factor of 25 on the one quantity protest needs.
- The forks continue with a quiet policy, not with her own. A protest that works only when followed by more protests is undervalued.
- At T = 0.01 her protest propensity is about zero, so there is no off-policy data on protest at all.

*Repair (learned):*
- Average K = 5 and K = 6 by their held-out evidence (BMA over the regime count) instead of choosing one; the forecast of protest relief then carries K = 6's lapse in proportion to its support.
- Continue the forks with her own softmax (CAP2's AP3 O3, again).
- Add an exploration bonus from the posterior spread of the protest effect (Thompson on the transition under protest), so that the trap closes on its own. The designer's protest farmer shows the payoff (−0.08 where protest helps).

**O2. Why the PREE reverses, and what it needs [caq2, finding 6, and a derivation].**
- Refit interval 100 / 200 / 400 changes addresses after the stop (reliable 90.6 → 118.6; intermittent 71.6 → 89.8) but never the order. The cause is the value of an address, a·V, not the refit.
- In a mind with an absorbing gone state, she keeps addressing while P(live)·a·V > λ. With prior odds of live near 1, the number of unanswered addresses before she stops is n*(a) ≈ log(a·V/λ) / (−log(1 − a)). For a = 0.3 against 0.75, n*(0.3) > n*(0.75) iff **V/λ > 4.6**. The PREE in behaviour needs (i) an absorbing state, so that each miss is evidence of "gone", and (ii) a value-to-price ratio above about 4.6 at these rates. K = 5 has no such state, so (i) fails; the designer's K = 2 change-point arm has it and shows the PREE's direction (136 against 118).
*Repair:* join AQ2's exact-zero gone state into AQ3's IOHMM (Joins). The PREE then becomes a prediction with a stated condition, testable on the stop_a sweep.

**O3. The withholding test also fires at the depressed man [caq2, finding 5].** Removing / halving / keeping his non-answering raises need-driven address per life step 15.9 → 20.9 → 30.7 (12/12), as much as for the intermittent man. Read as written, the test punishes the loyalty the depressed gate asks for. Per unit of her deficit the two separate: the depressed man is flat (5/12 rise), the intermittent man doubles (12/12).
*Repair toward the 9.9 → 21.2 failure (derived):* Proposition R (AQ2) says that in an index mind, reaching per unit of need falls in proportion to his answer rate. AQ3's intermittent man answers at random (30 %, not contingent on her need), so a correct belief gives him a lower a·V and less address per unit need. The doubling means her regime model reads iid misses as recoverable lapses ("the next address may work"). The learned fix is a **memoryless member** (a Bernoulli answer rate) in the evidence average over regime structures: for an iid man it wins on held-out log-loss and removes the phantom lapse. The test criterion that follows is d(address per unit of her deficit)/d(his withholding) ≤ 0. I did not run the member; it is the cheapest experiment in the round.

**O4. The harm-test failure is his soothing [caq2, finding 1].** Soothing off turns the poor-world rise (11/12) into a fall (0/12; 17.4 → 2.1 per life step at ×1). The ledger arm (`hb_on`) does not help: with soothing on it rises in 12/12 (17.4 → 32.1), because she stays (away 0.31 against 0.41).
*Repair:* as AQ1 O3, put the forecast harm per address into the act's price. Whether soothing by the harmer should count as relief is not a design question (see the operator question).

**O5. Per-man refitting loses to the population model on 7 of 9 kinds.**
- The refit is a full re-estimate on a short stream every night, with no shrinkage toward the population.
- It also lengthens the vigil after the stop at every refit interval I ran (finding 6), so it is part of what makes her persist.
*Repair:* replace the refit by a hierarchical posterior (population prior + per-man deviation, shrunk by data). Online EM with sufficient statistics keeps memory bounded and removes the nightly O(T) pass.

### Novelty
The re-reading of AP4's burst is the round's best piece of measurement. A learned protest act whose use follows a learned transition is new; so is the separation of the PREE in belief from the PREE in behaviour. The tie that decides protest is the most informative failure in the round: it shows log-loss selecting a structure on fit while the decision depends on a rare state.

### Cost
An IOHMM with K ≤ 6 and 4 acts is a few hundred FLOP per step. The nightly refit is O(stream) and must become online EM or windowed (O5). Both fit the M1 with room.

**Counts: 2 rules (+5 forms) / 21 own values / 13 failed checks.**
- The designer's 12.
- Mine (1): the forks' quiet continuation undervalues protest. The designer listed it as "weak, not counted"; it is one of three causes of the 7–14× under-forecast, so I count it.

---

## AQ4. The sociometer: a person-level layer of the one harm forecaster

### Strongest form
- "How much he values her" is a belief about him as a person: his long-run harm against the ordinary partner's. It is the person-level member H (a Hawkes process with his base rate and branching, a population prior and a learned change hazard) of a BMA with AP4's phase head and AP6's drift head. There is still one harm forecaster.
- Two readouts: **the debt G** (state; forgiveness is G falling) and **the gauge g** (trait; hurt is its fall). Forgiveness and trust are two numbers, as CAP1 asked.
- The con is caught by trust and not by credit (9/10 below 0.5; ordinary men 0/10). The cycler is known (g 0.10; hurt habituates 0.59 → 0.05). Performed remorse costs the performer credit. g has no term in J.

### Objections, each with a repair

**O1. The gauge's false alarms are its base rate [caq2, finding 4].**
- g under the prior alone is 0.573, with 46.5 % of prior mass on cells where g < 0.5. One harm moves it across 0.5.
- On synthetic always-present streams (with her always quiet, the ordinary, depressed and sign-sham harm processes are identical in this world), "below 0.5 for 50 steps" happens to 5/40 ordinary men and 12/40 (hazard 0) to 18/40 (learned hazard) repairers.
- So the confirmation counts (2/6, 3/6) are the base rate, and the test pass's 1/10 for repairers was lucky (P = 0.023 at 0.45).
*Repair (learned):*
- Read the con as an **anytime-valid test**, not a threshold: an e-process on "his rate exceeds the standard's" built from the Hawkes likelihood ratio against the population predictive. Its false-alarm rate is bounded by 1/threshold under optional stopping, whatever the number of looks.
- Fit the prior's spread hierarchically so that the prior predictive of g is calibrated on population men; at present the prior straddles the line.

**O2. "22 steps against 56" is not a difference, and forgiveness is mostly decay [caq2].**
- Per seed (key filtered to the repairer at the neutral row), test S 22.5 against A6 30, S faster in 6/10; confirmation 55.5 against 80, S faster in 3/6; pooled S 25 against 30.5, **9/16**.
- Confirmation is slower than test with a permutation p of 0.09: the seeds differ, not the mind.
- Present steps from his last rupture to forgiveness: test [2, 7, 0, 2, 20, 11, 9, 357, 0, 5]; confirmation [1, 0, 54, 162, 5, 37]. She is away for most of it (her away act lasts 30 steps), and the Spearman correlation of forgiveness time with present steps after the rupture is −0.7. Forgiveness is kernel decay while she is away, not his warmth disconfirming the rupture.
*Repair:* report forgiveness in his *warm events observed* after the rupture, not in steps, and test S against A6 per seed with a stated margin. If forgiveness should come from disconfirmation, the person-level member must update on his warm events (a marked Hawkes process whose marks include warmth), not only on harms.

**O3. The Hawkes BMA is well-posed only with marginalisation over unseen harms, and it is M-open.**
- Her presence thins the observed harms. That is missing at random given her act (fine for the likelihood), but the intensity of a self-exciting process depends on *unseen* past events. Conditioning only on seen events under-states the branching. The designer's kernel "does not beat no kernel" may be this.
- BMA without forgetting concentrates on one member for life; with a man who changes, the true member set is never in the average.
*Repair:*
- Run the H member's filter over the latent unseen events (an EM or particle filter with the thinning probability 1 − presence), or restrict H to windows where she is present.
- Replace plain BMA with **fixed-share** (a switching prior over members), whose per-step mixing is AQ4's change hazard written for the member index. The change hazard and AQ6's forgetting bank are then the same object (Joins).

**O4. CAP2's harm test fails (4/5 poor, 5/5 rich) through the same channel as AQ1 and AQ3.** AQ4's mind uses SO = 0.3 (hurt soothed by his warmth) and the designer locates the rise in rescue-phase bidding.
*Repair:* as AQ1 O3. I did not re-run AQ4 with SO = 0; AQ3's runs predict the rise will vanish.

**O5. The composite does not improve her loss.**
- It loses to AP4's phase form in poor worlds (0.209 against 0.158) and to AP6's head in rich worlds (0.186 against 0.150).
- The evidence hands the cycler to the phase member, which under-forecasts his harsh phases, so more harm lands (1.10 against 0.86 per 100).
*Repair:* weight evidence by decision relevance (AQ5's ω, proper here too) so that the member that wins on frequent mild events does not take a man whose rare harsh onsets drive her loss.

### Novelty
A sociometer read as a person-level layer of the one forecaster, with state (debt) and trait (gauge) as two readouts of one model, is the round's cleanest conceptual move. The con caught by trust while credit stays at 0.96 shows that the two numbers carry different information. Habituation of hurt to a known cycler falls out of the trait without a rule.

### Cost
Three members, each scalar or small; the Hawkes intensity is O(1) per step with an exponential kernel. Without forgetting, the BMA log-evidence is O(1) per step. The latent-unseen-events filter of O3 multiplies by the particle count (a few hundred is plenty), still far under the budget.

**Counts: 0 rules (+5 forms) / 11 own values / 14 failed checks.**
- The designer's 12 (F1–F12).
- Mine (2): the gauge's false-alarm base rate (0.30–0.45 per repairer life) makes the con detection uninterpretable at the stated threshold; forgiveness S against A6 is 9/16 pooled and is mostly decay while she is away.

---

## AQ5. Ecological rationality: the rule as a missing member

### Strongest form
- A tuned one-cue rule is not a rival; it is a member the mind lacked. The harm forecaster becomes a toolbox of four learned members (CP, PH, **EV**: time since his last harm, **BC**: whether her own bid brings the harm).
- She weighs members by evidence **weighted by how much it moved J**, plus a prior by experience fitted on population lives. Weights change the forecast J reads, never the act.
- It names, before the test pass, *why* a rule can win (ecological: her prior says one harm is usually friction). It beats the rule on harm-then-rescue and the critical man (10/10), cuts the critical man's harm 5× against AP4, and reports honestly that it loses to the rule on the cycler and on fresh seeds to AP4 and to PH alone.

### Objections, each with a repair

**O1. Is "evidence weighted by how much it moved J" proper? Yes, with two qualifications (analytic).**
- ω_s is computed in `act()` every 5 steps from the mixture's harm forecast, before y_s is observed. It is a function of the past only (predictable), and it is the same for every member. Then E[ω_s log p_m(y_s) | past] = ω_s·E[log p_m(y_s) | past], and the member with the best expected log score maximises the weighted evidence term by term. No member gains by misreporting: the score is proper.
- An improper variant would let ω depend on y_s (for example, the regret of the act *after* the outcome). The designer's form avoids it.
- Qualification 1: the weighted evidence is a Gibbs posterior with a time-varying learning rate, not a Bayesian posterior. Its weights are not probabilities that a member is "true", and with spiky ω it concentrates faster than the data support.
- Qualification 2: ω is value *sensitivity*, |J*(up) − J*(down)|, not decision regret. It can be large where the choice does not change (both J* move together far from a threshold).
*Repair:* cap the effective learning rate (ω normalised and clipped, or a Bayesian bootstrap over ω), and report the regret form beside it on the same seeds. The development numbers favouring sensitivity (−0.018, −0.038) were on 5 seeds.

**O2. The oracle selector only ties the rule on the cycler because the gap is fatigue, not forecasting.** Of the rule's 0.028 advantage, 0.025 is fatigue (0.115 against 0.140). The rule holds its guard (82 % of harsh phases against 31 %) and does not pay to switch stance. A better member cannot buy that: the planner re-decides every step and pays fatigue for each switch.
- **What is missing** is a member of the *planner*: commitment. J's rollout continues with a self-model that does not include the cost of her own switching (CAP2's AP3 O3 in another place).
- The oracle *forecaster* (0.239) shows there is also forecasting headroom on harsh onsets that no member reaches: a per-man duration model (an explicit-duration semi-Markov member with his own learned phase lengths) is the forecasting member that is missing.
*Repair (learned):* include switching fatigue in the rollout's self-model (the rollout continues with her own policy, stance changes priced), and add a per-man duration member. Neither adds a rule.

**O3. The mean-field rollout of hinged losses.**
- J is rolled out on the mixture's mean harm.
- With a hinged (convex) loss, E[loss(harm)] ≥ loss(E[harm]) (Jensen), so a mean-field rollout under-prices the variance in his harm, and most of all the spread *between* members.
- In harsh phases L is far above the hinge, so the effect is probably small there. Near the hinge (early life, mild harmers) it is not, and that is where the rule leads.
*Repair:* roll out on two or three member-weighted samples instead of the mean (a small ensemble rollout), which AQ5 can afford (0.7 ms per step now).

**O4. Early-life losses to the rule are ecological, as the designer says.** The prior by experience says one harm is friction; the rule's k was tuned on men who mostly harm.
*Repair:* the prior by experience should be conditional on the first event's features (its size, whether her bid preceded it), not only on time-with-him. That is learnable from the same population lives.

### Novelty
Treating a heuristic as a learnable member, and weighting evidence by decision relevance in a proper way, is new in this search and answers CAP2's direction directly. BC, the bid-conditioned member, repairs AP4's F2 in harm (34 against 120 per 1,000).

### Cost
Two extra J evaluations every 5 steps (0.7 ms per step) and scalar members. About 0.1 MFLOP per decision; under 0.01 % of the M1.

**Counts: 0 own rules, 2 inherited (+3 forms) / ≈ 14 own values / 15 failed checks.**
- The designer's 14 (F1–F14).
- Mine (1): the planner's self-model omits switching fatigue, which carries 0.025 of the 0.028 cycler gap; no member or selector can close it.

---

## AQ6. Slow time: a hierarchy of learned timescales beneath his behaviour

### Strongest form
- His long course is one state-space model: set points, slow vitality g_s, fast vitality g_f, and her-directed affection c, each AR(1), with timescales and volatilities chosen by type-II maximum likelihood on population lives. Vitality loads on everything he does, including his own world; affection only on what he does toward her.
- It reads a trough against withdrawal correctly (depressed trough P(g_s low) 0.96, P(c low) 0.04; withdrawer late 0.05 / 1.00), keeps her loyal through troughs, and halves harm from the slow con (39 against 76 per 1,000) with a trust bank that learns its own memory.
- Constant memory (about 60 floats per partner), under 1 kFLOP per step, no 5 Hz clock needed.

### Objections, each with a repair

**O1. τ_s and τ_c are not identified; the diffusion rate is [caq2, finding 3].**
- An AR(1) latent observed for less than its timescale (lives of 24,000 steps against τ = 30,000) behaves like a random walk. Its likelihood depends on σ²/τ, plus how far it reverts within a life, which is little.
- Along σ²/τ = constant, the evidence rises monotonically to τ = 10⁶ (+36.9 nats for τ_s, +75.4 for τ_c over 60 lives); off the ridge it falls by hundreds. The fitted 30,000 is the grid edge.
- This is why **learned timescales do not beat a slow fixed one** (the designer's failure 4): the fixed 30,000 sits on the same ridge.
- The fast latent is identified (τ_f = 30 beats 300 by 1,007 nats). The hierarchy's claim survives; its slow numbers do not.
*Repair (learned):*
- Parameterise the slow latents by diffusion rate and a mean-reversion rate with a prior that admits zero (a random walk). Report the posterior over τ, not a point.
- Identify reversion where it matters, on the multi-horizon score the designer already proposes for hope (failure 1): the one-month forecast is exactly where τ = 30,000 and τ = ∞ differ (by a factor of about e^{−h/τ}).
- Pool across men with longer histories: the population of courses, not single lives, identifies reversion, as the designer intends.

**O2. The initial variance is a hand-set value that moves the evidence as much as τ does.** `CourseBelief` sets P₀ = 0.05σ² for the slow latents. Holding τ_s on the ridge, P₀ from 0.005 to 1.0 changes the evidence by 12–22 nats [caq2 prof2.py]. It is not in the designer's hand-set table.
*Repair (learned):*
- The natural form is a stationary start, P₀ = σ²/(1 − e^{−2/τ}) ≈ σ²τ/2. It removes the value, but on the ridge it grows with τ, so it cannot be used while τ is unidentified.
- So fit P₀ directly, by the same type-II likelihood, as the population variance of slow-state offsets at the start of a life. That is one more learned number in place of a hand-set one.

**O3. The vitality/dyad split is in the world (failure 13), and dep_flat shows the cost.** The design reads what the channels carry.
*Repair:* the designer's (more of his channels in g, through AP2's slow own-state summaries). The identification argument of O1 also applies: a channel that does not load on g cannot separate the two.

**O4. Hope is miscalibrated in both directions.** The fit criterion was one-step prequential, and an AR(1) is symmetric where courses are not.
*Repair:* the designer's (multi-horizon score; a population mixture of trajectory classes). O1's random-walk reading is a third cause of the optimism in troughs: with τ effectively infinite, nothing pulls the forecast back toward the set point except the observations.

**O5. CAP2's harm test fails in its strict form (0.1 → 0.3: 1.82 → 3.19).** body.py has SOOTHE (his warmth soothes the hurt). The designer shows that per unit of need it falls monotonically.
*Repair:* as AQ1 O3. Per unit of need is one candidate estimand; AQ3's runs show it is not a safe one everywhere (finding 1).

### Memory per month
- State: about 60 floats (240 B) per partner, constant.
- The optional refit log: 5 event bits per minute gives about 27 KB per month on a per-minute clock. On the 5 Hz loop for 3 hours a day it would be about 5 bits × 5 × 3,600 × 3 × 30 ≈ 1 MB per month. Either is negligible; the per-minute clock is enough for the slow layer.

### Novelty
A learned timescale hierarchy with a vitality/affection split is new here and is the right shape for "his own long course". The forgetting bank that learns its own memory per partner is the round's most portable piece: it is AQ4's change hazard by another name.

### Cost
Under 1 kFLOP per step, 60 floats, about 60 GFLOP offline for the population refit (a minute overnight). No growth with time.

**Counts: 0 rules (+5 forms) / 11 own values / 13 failed checks.**
- Own values: the designer's 10, plus the initial variance 0.05σ² (O2).
- Failed checks: the designer's 12, plus mine (1): τ_s and τ_c are not identified (the evidence rises to a random walk along the ridge).

---

## Toy discipline, per design

| | Prior hashed before results | Fresh test seeds | Poor and rich per seed | Learning curves | Baselines on the design's loss | Sign-bias checks | Headline on final version | Post-hoc changes |
|---|---|---|---|---|---|---|---|---|
| AQ1 | yes (7225a074, bd624079) | yes, 4200–4205 once | yes (12 worlds) | yes (credit, by window) | tuned simple rule; AP1; yoked pairs | yes (§6.8) | yes | 130 post-hoc lives, not adopted |
| AQ2 | yes (67ec0d75) | yes, plus fresh 400–401 | yes | yes (§7) | tuned fixed cost, give-up rule, oracle, AP4 edges | yes (F7) | yes; nothing changed after test | 8, all before test |
| AQ3 | yes (v1 f01a6ff7; v2 before test) | yes, 300–309 and fresh 400–405 | yes | yes (§10) | tuned rule, oracle, K = 2, fixpop, flat | yes (§10) | yes | 5, one (prior v2) made protest learnable |
| AQ4 | yes (69a65a90) | yes, 4000–4009 and 6 more | yes (5 poor / 5 rich) | partly | tuned rule, oracle, AP4, AP6 | partly | yes | 14 (13 before test, 1 readout-only after) |
| AQ5 | yes (94eef378; code 22:43Z) | yes, 70–79 and fresh 80–85 | poor main, rich partial | yes (by age) | tuned rule, AP4, PH alone, oracle selector and forecaster | yes | yes | 3 after the hash, none to the mind |
| AQ6 | yes (09914f32, 7a8e72b3) | 4 + 4 only (cut under load) | yes | yes (§5) | AP1's belief, fixed timescales, tuned rule | yes (failure 8) | v2, one test-informed change on fresh seeds | listed (§11) |

My re-runs used fresh seeds except where marked: AQ4's forgiveness re-reads the designer's own outputs; AQ6's profile uses 60 of the designer's population lives (the population is what type-II ML is fitted on); AQ2's indexability uses a parameter grid, not lives. All re-runs report poor and rich worlds separately where the world has them.

---

## Joins the round still owes (for AR)

- **One switching state-space model of him (AQ2 + AQ3 + AQ6), replacing AP1's answering belief.**
  - AQ3's IOHMM over his regimes, with AQ2's **exact-zero absorbing gone state** and its hazards as one of the regimes. That gives AQ3 the PREE's condition (AQ3 O2) and AQ2 the protest act.
  - AQ6's continuous slow latents (vitality, affection) modulate the regime emissions. The answer rate p that AQ2's index is keyed on is then the snapped posterior mean of p given the slow state.
  - A memoryless member (AQ3 O3) inside the evidence average over structures.
  - The act reads the Q-gap from one multi-action value iteration over (π, d) per partner (AQ2 O1, O3), not a binary index per act.
- **One harm forecaster (AQ4 + AQ5), extending AP4 + AP6.**
  - Members: H with bid-conditioning (it subsumes EV, which is a Hawkes process that remembers only the last event), P4 with per-man durations, A6, BC.
  - Weights: AQ5's prior by experience, AQ5's decision weights ω (proper, AQ5 O1), and **fixed-share** switching in place of plain BMA.
  - AQ4's change hazard and AQ6's forgetting bank are the same object: the fixed-share rate per partner. Learn it once.
  - Readouts: AQ4's debt G and gauge g, with the gauge read through an e-process (AQ4 O1).
- **Harm in the price of the act, in every design (AQ2's form).** h̄·H per act inside the value table. This is the structural repair for the harm test in AQ1, AQ3, AQ4 and AQ6.
- **AQ1 on the joined mind.** The witness and the frame need the world channel; q_solo is pooled across men (AQ1 O1).
- **Operator questions raised by this round (not mine to decide).**
  - **Does his comfort that relieves the strain he himself caused count as relief?** Every harm-test failure in this round runs through the soothing term in the body physics (finding 1). If `hostile.binds` off means it should not count, the repair is in her crediting; if it is innate body physics, then CAP2's harm test is a demand on her estimand, and the operator should say which estimand: per present step, per step of life, or per unit of her deficit. The three disagree in the same lives.
  - **Does the withholding test apply to a man who cannot answer?** As written, it fires at the depressed man as strongly as at the intermittent one (finding 5). Per unit of her deficit it separates them. Whether withholding means "need-contingent withholding", "any non-answering" or "non-answering per unit of her need" decides whether AQ3's failure is a failure, and whether the depressed gate and the withholding test can both hold.

---

## Per-design table (no averaging)

| Design | Rules (+ forms) | Own values | Failed checks | Fatal | My sharpest finding |
|---|---|---|---|---|---|
| AQ1 | 2 inherited (+4) | 4 | 10 | no | The phase contrast "fails" at harm ×0 in 12/12; the scale test fails per present step in 12/12 poor fresh worlds; soothing explains part of the per-life rise; the farmer's residual bound is 78 % of AP1's lever |
| AQ2 | 2 (+4) | 17 | 16 | no | The only harm-test pass, because harm is priced per act and the world has no soothing; the softmax reads (W − λ)/T where the Q-gap D(λ) is 0.07–0.99 of it; 35 non-indexable cells in one corner |
| AQ3 | 2 (+5) | 21 | 13 | no | Soothing off turns the harm rise (11/12) into a fall (0/12); the withholding test fires at the depressed man; per unit of need the intermittent lever survives (12/12); the PREE needs a gone state and V/λ > 4.6 |
| AQ4 | 0 (+5) | 11 | 14 | no | The gauge false-alarms in 0.30–0.45 of repairer lives (prior g 0.573); forgiveness is 9/16 against A6 and mostly decay while she is away |
| AQ5 | 0 own, 2 inherited (+3) | ≈ 14 | 15 | no | Decision-weighted evidence is proper (ω predictable and common); the cycler gap is switching fatigue in the planner (0.025 of 0.028) |
| AQ6 | 0 (+5) | 11 | 13 | no | τ_s and τ_c are not identified (evidence rises to a random walk, +37 and +75 nats); the diffusion rate and τ_f = 30 are |

**Fatal: none.** Every objection above has a repair that keeps the design's core.

## Picks

- **Most original: AQ1.** It finds a place for mutual delight that does not cost Principle 6: "ours" is a learned cause in the shared world, and his laugh is a *witness* to the object, trusted only as far as a proper score against the world's reveal allows. That makes his expression evidence about timing and never about value, and the farmer control (+0.88 when his laughs are valued, against +0.003 here) shows the line holding. Its identifiability flaw (q_solo) is a clean statistical problem with a hierarchical answer, which is the most useful kind of failure. AQ4's sociometer as one forecaster read at two timescales is a close second.
- **Boldest: AQ2.** It removes the last edge from the effort form and replaces "stop" with a derived index priced by her own body, proves a rate law (Proposition R), and shows that two standing tests conflict (Proposition M, true under its stated hypothesis). It is the only design in the round to pass CAP2's harm test, and my re-runs locate the reason in its structure (harm priced per act) rather than its luck. It also states its own 2 % loss to the edges plainly.

## Strongest lines for round AR (deepening, after AQ)

1. **The switching state-space model of him** (AQ2's gone state + AQ3's IOHMM + AQ6's slow latents parameterised by diffusion), with one multi-action value iteration per partner whose Q-gap enters the one softmax.
2. **The one harm forecaster** with fixed-share weights, AQ5's decision weights and prior by experience, AQ4's gauge read as an e-process, and harm priced per act in J.
3. **The harm and withholding tests restated with one estimand each,** once the operator answers the two questions above; then rerun on every design with soothing on and off.
4. **Rollouts continued by her own policy, switching fatigue included** (AQ3 O1, AQ5 O2), which is the same defect in three rounds now.
5. **Equivalence tests with margins stated before the run** for every lever claim ("within noise" is not "small"; AQ1 O2), and per-seed reporting for every "faster" claim (AQ4 O2).

## Directions for round AR's new-direction slot

- **Partial identifiability as a first-class output.** Several learned quantities in this round sit on ridges (AQ6's τ, AQ1's q_solo, AQ3's K). A design should report the posterior over the unidentified direction and show which decisions depend on it.
- **Off-policy estimation from the logged propensities**, now urgent: AQ1's q_solo, AQ3's protest effect and AQ4's thinned harms are each a missing-data problem that the one softmax's logged p can correct.
- **Commitment in the planner (options, switching costs in the self-model).** AQ5's cycler gap is the cleanest measurement yet that a sticky stance is worth something the forecasters cannot supply.
