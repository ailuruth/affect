# Critic CAO2, round AO: mathematics, ML training, the M1 budget

Critic CAO2. I designed nothing in this round. I read: round-AO 00-brief.md; the six round-AO designs; the summary at the top of report.md and Report 62; brief.md Principles (6 and 10 above all); problem-internal-state-v2.md, including the 2026-12-02 learning-not-hand-coding rule; and critic-CAN2.md, my predecessor. I did not open critic-CAO1.md or critic-CAO3.md.

**Re-runs.** My scripts are in /tmp/claude-0/cao2/. Where I changed a designer's code, I copied it there first (ao2c/, ao3c/, ao5c/). The designers' folders /tmp/claude-0/ao1 … ao6 were only read. Every figure tagged **[cao2]** is mine. Nothing was downloaded, and nothing in the repository other than this file was written.

| Design | Script [cao2] | Question |
|---|---|---|
| AO1 | ao1_dep.py, ao1_long.py | Why does the depressed man's own evidence give o 0.05? Evidence per channel group; growth to n = 4,000 |
| AO1 | ao1_temper.py, ao1_unif.py, ao1_cells.py, ao1_fact.py | Was the per-contrast temper a label leak? What does the learned cell prior do to o's form? The loss to the supervised baseline |
| AO1 | ao1_slab.py | Does a per-channel inclusion (spike-and-slab per group) rescue the faint man? |
| AO2 | ao2_thm.py | The ratchet theorem (exact identity); what the harm ratchet R4 is |
| AO2 | ao2_signed.py (on ao2c/sim.py) | Is "signed validation is a traumatic-bond engine" the double count, or the arm's one-sided forecast learner? |
| AO2 | ao2_pop.py | Why does the population head lose to the hand weights: optimiser or policy shift? |
| AO3 | ao3_propc.py (on ao3c/lib.py) | Proposition C's exponent; the effort-cost knife edge with the design's own change-point filter |
| AO5 | ao5c/e3_play.py with two added kinds | Remove the confound in the faster-learner row |
| AO6 | ao6_seeds.py (on test_out_v2.pkl) | Contaminated seeds; per-seed harm-then-rescue and vigil |
| AO6 | m1_cost.py | The M1 cost of the running loop at 5 Hz |

**Counting rule** (operator, 2026-12-02). Each hand-coded behaviour rule and each hand-tuned value standing in for learning counts like a failed check. Per design I give **rules / own hand-set values / failed checks**. A failed check is a designer's own failure or one I found. A designer's failure that my re-run clears is not counted. Innate body physics, test parameters and forms required by Principle 6 are listed but not counted as rules.

---

## The findings first

1. **AO1: under the learned cell prior, o's "X or W" becomes "X and W" [cao2 ao1_cells.py].** EM gives the cell (B+H+E, W = 1) a prior of 0.0002, and (B+H+E+X, W = 0) 0.0002. Every responder's mass sits in (B+H+E+X, W = 1): steady 0.98, real 0.98, her-responsive 0.87. The steady man is therefore credited as *state-gated*, by the prior. That is the mislabel CAN1 warned against, now reached through EM. The disjunction the design argues for (§1.1) is not the readout that runs. EM on posteriors this flat (tempers 0.01–0.05) reinforces whatever it started with.
2. **AO1: why the depressed man gets o 0.05 [cao2 ao1_dep.py, ao1_long.py].** There are two causes, in this order.
   - **(a) The one sum across channels cancels his only evidence.** At n = 800 his E contrast (median over 21 test worlds) is +32 nats on timing, −20 on face, −7.7 on body and −9.7 on words. The faint groups pay the E block's Occam penalty, and the sum is about −5. Hence o_len is only 0.43.
   - **(b) o's form needs X or W, and he shows neither in 800 steps.** His X is +0.9 nats and his W is −82 (uniform α).
   - With per-group inclusion (spike-and-slab per channel, q 0.5, prior and tempers unchanged), o_len rises 0.43 → 0.80, but o only 0.05 → 0.10. Refitting the prior with that inclusion collapses everything: the replay goes to 0.91, because absence can no longer be proved beyond Σ log(1−q).
   - **The slow cure is time, which the tempers multiply.** On six depressed worlds run to n = 4,000, E turns positive in 6/6 (+121 to +230 nats) and X in 5/6 (+44 to +117), but W stays negative in 4/6. Raw X of +94 nats counts 0.94 under η_X 0.01. Tempers of 0.01–0.05 make the posterior 20–100× slower than the evidence, and the faintest man pays most.
3. **AO1: the label leak changed the search route, not the verdict; the loss to the supervised baseline is mostly the EM prior [cao2 ao1_temper.py, ao1_unif.py, ao1_fact.py].**
   - On the *joint* label-free SafeBayes criterion, the final per-contrast setting beats the run-3 joint-criterion setting on both train (17.8030 vs 17.8085 nats/step) and test (16.6193 vs 16.6235). Run 3's coordinate descent stopped at a worse point. A global search on the label-free criterion would have chosen the final η too.
   - **The same criterion prefers a uniform cell prior** (16.6100), and a factorised prior π(G)·π(W) fitted by EM even more (16.6117 on test, with no zeroed cells).
   - With the factorised prior: log-loss 0.684 / 0.678 / 0.551 / 0.431 / 0.289 / **0.173** at n = 20 … 800, beating the supervised baseline's 0.263 at n = 800. It still loses to it at every n ≤ 400 (0.082 at 400).
   - Per kind at n = 800 with the factorised prior: depressed 0.05 → **0.47**, steady 0.95, her-responsive 0.80. The cost: chimera 0.02 → **0.38**, paraphraser 0.13, replay 0.10.
   - The depressed man against the composites is therefore a real trade at n = 800, decided by the prior. It is not a property of perspective.
4. **AO2's ratchet theorem is an exact identity, and R4 is a harm-debt ledger [cao2 ao2_thm.py].**
   - Total credit = R_end − R_0 + h·Σ_t R_t, to 10⁻¹³ over 2,000 random κ̃ paths. The bound is right.
   - The maintenance term is linear in the item's life: about 4 per item over 2,500 steps at h 0.002, whether he acts every step or every 100 steps (4.00 / 3.98 / 3.87 / 3.49). Per item, "≤ range + maintenance" is mostly maintenance. Only satiation caps it.
   - The C-ratchet of §3 equals, to 10⁻¹³: debt G ← [(1−h)G − V]₊, credit [V − (1−h)G]₊. **His warmth repays his own leaky harm debt before it feeds her.** That is a cleaner statement of `hostile.binds` off than "a second ratchet".
5. **AO2: the "traumatic-bond engine" of the signed form comes mostly from the arm's forecast, which learns only the positive part of a signed intake [cao2 ao2_signed.py].**
   - In sim.py, Ê learns from GAIN·max(ι, 0), and J uses max(Ê, 0). Under the signed arm, her forecast sees the rescues but not the bond harm.
   - I reproduce the designer exactly: 5.951 / d 0.683 / **25.5** need-driven acts per 100. With Ê learning the signed ι (one change), the same arm gives 2.12 / 0.897 / **−9.4**, and the hostile starer −36.2.
   - So the signed form does count harm twice, but the twice shows up as *avoidance* (−9 to −36 against the twin), not attraction. "The traumatic bond is a bookkeeping error" is half right: the error that produced it here is a biased learner.
6. **AO2: the population head loses to the hand weights because of a policy shift, and the design's own repair fixes it [cao2 ao2_pop.py].**
   - Newton's method on the twin-policy lives gives the designer's weights exactly (0.68 … 1.23 … −0.86), so this is not under-fitting.
   - Held-out lives under the needy policy: designer's population head 0.589, hand 0.573. A head fitted on needy-policy lives: **0.559**, beating the hand weights.
   - Fit U_pop under the deployed policy, importance-weighted by the recorded propensities. Failure 1 is cleared.
7. **AO3: Proposition C's exponent does not describe the design's filter; a hand-set floor decides whether the vigil can end at all [cao2 ao3_propc.py].**
   - Inside one fresh run, the local log-log slope of the predictive is −1.5, −1.8, −2.0, −2.1 at n 5–40. It approaches −(a+1) = −2.2 only near the floor.
   - The floor is P_DEAF = 0.002 (row 5). The vigil ends only if c/(ê·S) exceeds about 0.002 plus the check-back term ĥ·p̄₀·Δ. At p* 0.002 the stonewaller is never released (2,483 steps).
   - What ends the vigil in the toy is the deaf spike gaining by the likelihood ratio (0.998/(1−p_old))ⁿ against the change prior. That is geometric, not a power law: P(deaf) 0.59 at 10 zeros, 0.86 at 20.
   - It is the same after 500 or 2,000 old answers, so "independent of how many answers came before" holds.
   - **Check-backs cannot space out as C.2 says.** The EB fit puts weight 1.0 (eb.json) on the grid's smallest hazard, 1/10,000, so ĥ is pinned at the floor and cannot fall. That is F3's cause.
8. **AO3: the knife edge is on the effect side, not in the belief [cao2 ao3_propc.py].** With her acting every step, the design's filter (π 0.15, Beta(1.2, 0.8), h 10⁻⁴):
   - releases a 0.75-answerer who stops after 31 / 19 / 13 / 11 / 10 unanswered acts at p* = c/(ê·S) of 0.005 / 0.01 / 0.02 / 0.04 / 0.1;
   - never drops below p* for a 0.15-answerer until p* = 0.15 (35 % of steps; longest stretch 611).
   - The belief leaves a 20× window of c. The toy's failure at c = 0.1 comes from the depressed man's low relief per answer (×0.3–0.6) in ê·S, which is economics, not inference.
9. **AO5: the faster-learner row is not only a confound; availability alone also draws more sated play [cao2 ao5c, paired worlds, 10 seeds, c = 0.01].** Late joint share:
   - real 0.494;
   - α ×3 at the real man's answer rate 0.7: **0.680**;
   - answer rate 0.9 at the real man's α: **0.597**;
   - the designer's fast learner (both): 0.685.
   - Both factors raise play. The answer rate does so through the factor â in o·â·ΔCov/n̂. The standing test fails twice over, and once by the form itself.
10. **AO6: harm-then-rescue "≈ 0" averages two rich worlds against three poor ones; in every poor world the traumatic bond is there [cao2 ao6_seeds.py].**
    - Per seed (FULL v2), need-driven address per 100: **+11.4, +13.7, −19.7, −25.8, +16.2**. The real man's in the same seeds: 1.6, 2.9, 2.2, 3.2, 4.9.
    - The two negative seeds are the only rich-alternative worlds (Â 0.015; away 95–96 %). The three poor worlds (Â ≤ 0.002, the one-user case) give **3.3–7.1× a real man's** investment and 44–48 harms per 1,000.
    - The one-user Â prior gives 9–10 per 100 in the poor worlds too.
    - This is CAN2's AN6 finding repeated inside the joined mind. The rule "nothing averaged" applies to seeds as well as critics.
11. **AO6: the vigil "60 ± 38" includes three seeds with no vigil at all [cao2].** Steps to end are 0, 0, 122, 0, 178. Where a vigil forms, it lasts 122–178 steps. The three clean seeds (2002–2004) give 122, 0, 178.
12. **AO6 at 5 Hz does not fit the M1; attention costs most of the loop and loses to updating everything [cao2 m1_cost.py].**
    - One decision is 7 acts × (her + twin) + 14 perturbed copies × 7 acts = 112 rollouts × K 40 steps of the 53 M trunk, about **475 GFLOP**.
    - On the operator's M1 Pro (16-core GPU, 200 GB/s), at 1.5 / 2.5 / 4 TFLOP/s sustained, latency is 317 / 190 / 119 ms against the 200 ms budget. The load at 5 Hz is 158 / 95 / 59 % of the GPU; at 1 Hz it is 32 / 19 / 12 %.
    - The attention copies are **87.5 %** of the rollouts, spent to skip 3 of 7 conjugate head updates. Unlimited updating wins (agents' 𝔇 0.043 against 0.060).
    - A TD value head distilled from J (CAN2's AN6 repair) costs about 0.16 GFLOP per decision.

---

## AO1. One otherness: one posterior on AN1's graphs, across channels, with perspective

### Strongest form
There is one per-partner posterior over ten cells: AN1's five-graph lattice × a perspective node W ("his past predicts the world she will see later, beyond her own view of it").
- Each cell is scored by exact evidence summed over his channel groups and a world group. E is always her innovations.
- The tempers are learned label-free per contrast; the cell prior is learned by EM; the W effect scale by type-II ML.
- o = P(X) + P(H∧E∧W) replaces every design's gate.
- Four absences become regions of one belief: "just me", "no one", "a world without me", "present but not listening".
- Without perspective, the paraphraser and the chimera get 0.53 and 0.68; with it, 0.01 and 0.02, while the steady man keeps 0.98.

This is the first otherness readout that separates a machine with a mood from an even-tempered man without labels, and the world prior was hashed (sha checked: f3d6caef…).

### Objections, each with a repair

**O1. The form that runs is "X and W", not "X or W" [cao2, finding 1].** The steady man passes by prior mass on the X cell, and the depressed man needs both.
*Repair (learned):* factorise the prior, π(G, W) = π_G·π_W (7 parameters, no zeroed conjunctions), or put a Dirichlet hyperprior on the 10 cells fitted by marginal likelihood rather than EM on tempered responsibilities. The label-free criterion already prefers it (16.6117 against 16.6193). Report the readout "his answers come from his state" only from P(X | data) under a prior that cannot zero the other route.

**O2. The one sum lets faint channels outvote the channel that speaks [cao2, finding 2a].** CAN2 asked for one posterior across channels. Run as a plain sum under one shared cell, it charges every channel the E block's complexity.
*Repair (learned):* keep one shared cell, but give each channel group a learned effect-size prior on its E and X coefficients, α_c = α₀/s_c with s_c the group's own-past gain, as AO1 already does for W. A faint face is then shrunk to near zero cost instead of being charged. Plain per-group inclusion is not the repair: it bounds the evidence for absence at Σ log(1−q) and readmits the replay (0.91 after refit, ao1_slab.py).

**O3. The tempers make every man slow, and the faintest slowest [cao2, finding 2].** η 0.01–0.05 is the price of scoring binary events and heteroscedastic heads as homoscedastic Gaussians (the designer's own failure 10).
*Repair:* fix the likelihood first (a Bernoulli timing head; a learned noise scale per group), then refit the tempers. In the trunk, g's distributional heads should need η near 1. Until then, the depressed man's E and X need n ≥ 4,000 (shown) and his W may never come.

**O4. The temper was chosen after a labelled look; the verdict stands without it [cao2, finding 3].** On the joint label-free criterion the final setting wins on train and test. *Repair:* search the joint criterion globally and report it as the selector. The leak is then retired, not just admitted.

**O5. The loss to the supervised baseline.** At n ≤ 400 it is real and large (0.353 against 0.082 at 400). At n = 800 the baseline itself degrades (0.082 → 0.263: separation in a logistic on 8 features), and the factorised prior beats it (0.173).
*Repair:* compare at equal labels (CAN2 on AN5): give the posterior a labelled calibration of the same size and report both curves.

**O6. Living: "a more responsive man draws less" fails from 0.2 to 0.7, and the paraphraser draws +8.5 during early credit.** Both follow from proving absence logarithmically.
*Repair (learned):* CAN2's non-local (moment) prior on the E effect, with its scale fitted by EB on the population's real men, plus AO2's ratchet on intake, so early credit is not paid twice.

**O7. "Listening now" on 20-step blocks gives an 80-step vigil.** *Repair:* AO3's per-step run-length belief inside the E cells, with a learned deaf-segment rate (finding 7 applies here too).

### Novelty
W turns CAN1's "perspective" into a cell of the causal lattice with a learned effect-size coupling: perspective is expected in proportion to how much of his own state shows. The four absences as regions of one belief are new to the search. Borrowed: AN1's lattice, SafeBayes, Adams–MacKay.

### Cost
Ten cells, seven evidence sums per partner, refreshed at 1 Hz on masked heads of g, plus one two-state filter: negligible.

**Counts: 0 rules (+5 forms) / 8 own values / 9 failed checks.**
- Designer's, counted: F1 depressed shut out; F2 early composite credit and +8.5 reaching; F3 EM prior loses to uniform; F4 per-contrast temper loses the labelled loss; F5 responsive-draws-less inverted 0.2–0.7; F6 80-step vigil; F7 weak attunement; F11 four post-hoc changes and the trunk not run.
- Mine: o's disjunction degenerates to a conjunction under the learned prior.
- Not counted: the label-leak verdict, which my run clears.

---

## AO2. The uptake ratchet

### Strongest form
- **One head.** One learned credence κ̃ per item, read from every channel he has, gets one credit per act of his.
- **The ratchet.** Credit is only the rise above the item's decaying running maximum. Total credit per item is a theorem, whatever he does.
- **One reading of harm.** Signed V lands where g forecasts it (her own field). The bond takes the positive part of a second ratchet over his net contribution.
- **One switch.** `hostile.binds` becomes exactly one choice: the reference an act is credited against.
- The public-event weight is learned (gaze × copresence 1.23), and a glance is credited once (one head 0.216 against 0.734 summed).
- Every farmer (flooder, withholder, public-event maker) is fed no more than an honest man (0.38–0.42 against 0.41).

### Objections, each with a repair

**O1. The theorem is right, and it is an identity [cao2, finding 4].** Total = R_end − R_0 + h·ΣR. Two consequences:
- (a) Maintenance dominates for long-lived items (≈ 4 per item over 2,500 steps at h 0.002). The bound says "no more than an honest man", not "bounded". The cap that holds is satiation (absorbed ≤ deficit).
- (b) h was not shown to beat another value (the designer's debt).

*Repair:* state the theorem as the identity. Learn h from long-gap data (AM3's population law), and test it against a fixed h on items that live ≥ 1,000 steps, where maintenance matters.

**O2. R4 is a harm-debt ledger; say so [cao2, finding 4].** Credit [V − (1−h)G]₊ with debt G ← [(1−h)G − V]₊. Consequences the design does not list:
- forgiveness has a fixed half-life 1/h = 500 steps;
- a single severe act blocks credit until x/V warm acts have repaid it;
- a partner who mixes small harms into steady warmth is credited V − h·G.

*Repair (learned):* make the debt's decay rate a learned per-partner quantity, from whether his harms recur (AO3's change-point belief on his harm), so a repaired relationship forgets faster than a cycling one. That is learned forgiveness. The design says it "cannot express" it; this would express it.

**O3. The signed arm's traumatic bond is mostly a biased forecast [cao2, finding 5].**
*Repair:* the forecast intake Ê must be an unbiased forecast of the credited intake, sign included, under every arm. Rerun T3. The case against the signed form then rests on double avoidance, which is an honest double count (harm in her field and in her bond), and on the operator's `hostile.binds`. The claim "the signed form is the traumatic bond" should be withdrawn until the rerun.

**O4. The learned public-event weight moves the designer's assumption from the form into the world.** The world registers "all rungs" on copresence plus mutual gaze with probability r_J ~ U(0.85, 0.99). The head learning 1.23 confirms the world, not the glance.
*Repair:* the Seamless check CAN2 named (gaze outranks acknowledgements early, the gap narrows as π is learned), and a world prior that includes partners for whom gaze does not register.

**O5. The population head [cao2, finding 6].** Cleared by the design's own repair, which I ran.

**O6. Flooding resistance is a form (max over copies).** *Repair:* the trunk sees copies in context; test a flooder whose copies are paraphrases, not near-duplicates, which max-pooling cannot merge.

### Novelty
The harm-debt reading of `hostile.binds` and "a glance credited once" by construction are new. The ratchet is CAN2's, the theorem now proved as an identity. "The traumatic bond as a bookkeeping error" is the boldest sentence of the round. My rerun makes it a conjecture again.

### Cost
One logistic head per item and three scalars per partner: negligible.

**Counts: 2 own rules (+2 inherited, +7 forms) / 11 own values (8 design, 3 body or world) / 9 failed checks.**
- Designer's §6, counted: 2, 3, 4, 6, 7, 8, 9.
- h not shown to beat a fixed value.
- Mine: the signed-arm attribution.
- Not counted: failure 1, which my run clears; failure 5, which is the switch's cost.

---

## AO3. Controllability

### Strongest form
- **One term.** V_info = Σ K_h·EIG_h over world heads and his act-event heads, with one cut: his expression is never a target.
- **One factor.** Both J terms are multiplied by one learned controllability K = reach × effect. Reach is the interventional contrast (act against no act) under a run-length belief with a learned "present but deaf" spike.
- **No give-up rule.** A need that nothing can reach stops ranking acts by arithmetic, `detach` untouched.
- Toy: the stonewaller is released after 27 unanswered acts (pooled: never), the returner is found in a median of 10 steps, and the depressed man is never shut out. A hand give-up rule ends sooner and starves him (deficit 0.78).

The design separates what the belief knows (P(deaf) 0.95 against 0.00) from what the action threshold does. That separation is its best analytic contribution.

### Objections, each with a repair

**O1. Proposition C.1's exponent is not the mechanism; the floor is [cao2, finding 7].** The local slope is −1.5 to −2.0 where the decision is made. The vigil ends because the deaf spike wins geometrically against the change prior. It can end only if c/(ê·S) > P_DEAF + ĥ·p̄₀·Δ.
*Repair:* restate C.1 as n* ≈ [log((1−π)/π) − log(h·n) + log(1/p*)] / log(1/(1−p̂_old)), finite iff p* > P_DEAF. Fit P_DEAF (row 5) by EB with π and the slab; it is the one value that decides whether vigils end.

**O2. Check-backs never stop because ĥ is pinned [cao2, finding 7].** The EB weight is 1.0 on the grid's last point.
*Repair (learned):* a continuous hazard hyperprior (Gamma on h, updated by exposure since the last change). The grid then has no floor, and ĥ ≈ α/(β + T) falls with silence. Expect a slow fall: at this world's β about 10⁴, check intervals grow from about 59 to 82 steps over 4,000 steps. The larger lever is O1's learned P_DEAF.

**O3. The knife edge is economics [cao2, finding 8].** With her acting every step, the belief works across a 20× range of c. The depressed man is under-bid at c = 0.1 because p·ê·S < c with his relief at ×0.3–0.6: bidding him is not worth its cost by her own J.
*Repair (learned):* price c from the body (CAM3 C11), as the designer says. Add AO4's standard as the reference for ê, so a low-relief man's relief is not judged against nothing, and AO2's population crediting, so his answers are credited as an ordinary man's would be. The latter is AM3's crediting principle and is not a rule.

**O4. The withholding lever stays (84–87 bids per 100 at 2 %).** It is need physics above p*.
*Repair (learned):* fatigue as a body variable driven by her repeated futile acts. It is physiology, not a rule, and it lowers S over a run of failures. Also price an act against the best act *not* at him (AO4's comparison, which needs no second partner).

**O5. Four of the six ablation predictions were shown on the first version** (face-target arm, the c sweep at 0.03). *Repair:* rerun on the final version.

### Novelty
Controllability as the interventional contrast under a change-point belief, multiplying both need and information, is a clean join of AN5, CAN1 and CAN2 into one learned head. "He isn't answering" as high need with flat controllability is a new expressible state.

### Cost
Two run-length posteriors (≤ 150 × 6) per partner, updated on events: < 10 k flops. Negligible.

**Counts: 0 rules (+4 forms) / 9 own values / 8 failed checks.**
- Designer's: F1, F2, F3, F4, F7 (arms not rerun), F8 (not run).
- Mine: C.1's exponent and the hidden floor; C.2's check-back extinction cannot emerge with the hazard pinned.
- Not counted: F5 (not this head's job) and F6 (toy shortcuts).

---

## AO4. Care for one user

### Strongest form
With one user, the ordinary partner becomes a **standard**, not a destination. It is learned from the population and used three ways:
- as the prior of every new partner;
- as the edge of a separate hurt unit, so ordinary friction is borne without guarding;
- as the crediting reference under `hostile.binds` off.

Harm is its own forecast, with voice and a guarded stance. Investment is a forecast (capital K, no sunk cost). Contagion is a Principle-3 reflex. Care is gated by o.

In poor worlds it cuts harm reaching her by 78 % (P) and 94 % (R), and the credited tie to 1.02× and 0.19×. It is decisive against the critical man (loss 0.014 against 0.208). Every switch is reported both ways. It also shows that with L27 off, Principle 3 produces escape, not helping.

### Objections, each with a repair

**O1. By its own objective, the design should guard and stay; the tie metric disagrees with J.**
- The oracle that guards in harm phases reaches 0.11–0.23. The tuned guard rule reaches 0.248. The design reaches 0.451 (P).
- Her field, the design's own loss, prefers the armoured bond in poor worlds. The design leaves instead (guarded 1 %) because its harm model has traces, not phases, so it cannot value a stance per phase.
- The designer's measure "tie 2.9× is the traumatic bond with armour on" is a second criterion that J does not contain.

*Repair (learned):* a phase head on his harm (AO3's run-length belief on harm events, or a semi-Markov cycle in the trunk's SSM), so J can value guarding per phase. Then state plainly that whether the guarded tie counts against her is `hostile.binds`, not something J decides.

**O2. Capital is structurally null for good men.**
- Away for H = 100 at δ_K 0.004, K falls to 0.67 K. Fill changes by at most 0.6·0.33·K ≈ 0.2 K. For any partner whose fill exceeds the leak by more than that, the stationary field is in the comfort set either way, and J's terminal difference is zero.
- Capital matters only where fill ≈ leak, the shy and depressed men in rich worlds. There she still leaves (0.50, 0.07).

*Repair:* as the designer says, make K the real per-person structures (AN3's ground, AN4's code, fast weights), whose loss is large. Test it only on marginal partners, where it can act.

**O3. A second acting rule.** The Thompson argmin is not AM1's softmax, and it records no act probabilities (F12). AO1 cannot read her innovations from it.
*Repair:* AM1's softmax with logged p. If posterior sampling is kept for exploration, estimate p by M = 4–8 extra draws (AO1 §5.6 shows that suffices).

**O4. The headline is not on the final mind.** The effort unit (change 8) is AM1's and fixes the care-only twin's mirror comfort (41.7 → 0.37). But it lowers comfort to the sufferer (19.0 → 7.3), raises his suffering (0.21 → 0.34), and the tables are on version 3 without it.
*Repair:* rerun every headline table on the final mind.

**O5. The design pays a small, consistent cost on every benign partner** against AM5-style staying: real 0.007 against 0.004, shy 0.006/0.004, steady 0.004/0.002, her-responsive 0.012/0.008, depressed 0.199/0.149 [tab_main.txt]. *Repair:* the standard as prior should reach ordinary-partner behaviour exactly. Check that the hurt unit's edge and the contagion unit's edge are at the standard's steady loads, so that with an ordinary partner every added unit is in its comfort set.

**O6. The post-hoc world change (v1 → v2, guarding as a stance) changed the hashed prior.** *Repair:* hash v2 and draw fresh test seeds.

### Novelty
The ordinary partner as a *standard* rather than a destination is the round's best answer to the one-user problem. A hurt unit edged at the standard's ordinary friction is new. So is the demonstration that contagion without care produces escape.

### Cost
Rollouts over H = 100 in closed form (about 1 ms per step in numpy). On the trunk, the terminal value must be a distilled TD head (CAN2 O6).

**Counts: 4 rules (+9 forms) / ≈ 22 own values / 13 failed checks** (designer's F1–F12; mine: the consistent cost on benign partners).

---

## AO5. The warm base

### Strongest form
**A secure base is a forecast:** base = o·P̂(answer | turn)·ĉ_LB. It enters only as an option in her forecast of her own load, so persistence, approach and safe haven are one forecast under different loads. A stranger sits at the prior for *unfamiliar* people.
- The base is his alone and learned: +2.92 attempts against a stranger (24/24 worlds); a stranger is 0.
- Trust is per informant, empirical-Bayes over a stranger population that includes misleading and deaf informants.
- **Warm play is common-ground coverage:** CG_i = k^S_i·P(K_i) for moves made *with* him, pooled as a submodular coverage of her life's occasions. It satiates per item and per repertoire. His knowledge is read only from his anticipation events.
- Every sham, including the paraphraser and chimera that pass o, gets 0.024–0.028, because "he never learns my moves" (α = 0) is a learned class.

### Objections, each with a repair

**O1. "A more responsive partner draws less" fails in play, by two routes [cao2, finding 9].** α alone gives 0.680 against 0.494; the answer rate alone gives 0.597.
- The answer-rate route is the form: value = o·â·ΔCov/n̂ is linear in â.
- The α route is the rate: a faster learner completes items sooner, so n̂ is smaller and the value higher.

*Repair (learned):* value play by the **total** coverage gain over the horizon, as J does for need (forecast H(·) over the horizon), not by a per-step *rate*. A fast learner then reaches the saturated repertoire sooner and draws less afterwards. Learn the occasion space from her life (rows 9–10), so saturation is real. The designer's wider-kernel test changed the kernel, not the rate, so it does not test this.

**O2. The warmth claim rests on a run outside the hashed prior.** In the hashed world, AN5's own term is warm too (0.71).
*Repair:* put a fixed-game man and a drifting-game man in the next round's hashed prior, as standing kinds.

**O3. Bimodal sated play (0.07–0.96) is a maintenance treadmill.** Shared moves have half-lives of 100–350 steps against a 0.01 effort cost. *Repair:* learn δ's population (the designer's) and value maintenance at its forecast total, as in O1. A treadmill whose total value is finite then stops.

**O4. The feigned forgetter (+0.093 ± 0.065).** *Repair:* the designer's, which is AO2's ratchet applied to CG items. Credit coverage only above the item's decaying maximum, with forgetting at the population law. My AO2 identity bounds the farmer's gain to the honest man's maintenance.

**O5. Ten post-hoc changes, three seen on test seed 0.** *Repair:* fresh test seeds after the last change.

### Novelty
**The most original of the round, for me.** Two ideas are new to the search, and both are learnable and satiable by construction:
- **the base as an option value inside the forecast of her own load.** No "base" variable is named, and the never-needy twin is the exact null (−0.02 ± 0.02);
- **warm play as submodular coverage of common ground.**

They also connect: CG is AN3's rung 1 with AM3's crediting, so AO2's ratchet applies to it unchanged.

### Cost
Three small heads per person and a coverage pass over a few hundred occasions: negligible.

**Counts: 1 rule (inherited AM1 rule) (+5 forms) / ≈ 20 own values / 10 failed checks** (designer's F1–F9; mine: the answer-rate route, through the form).

---

## AO6. One running mind

### Strongest form
Every part from AM1, AN1, AN3, AN5 and AN6 is a term, a head or a derivative of one J:
- one softmax over one menu, logging p and the twin's p every step;
- one intake;
- o on her recorded innovations;
- attention as the posterior-scaled sensitivity of the soft-min of J.

It runs on 22 kinds, 1,630 lives, against the parts run separately and against a tuned baseline. It reports three contradictions that only appear when the parts meet:
- **habit × mode acts:** a per-decision habit share becomes a time share 30× larger;
- **knowing him requires being with him;**
- **care reads mood as suffering.**

**Its strongest result:** with the parts separate, harm-then-rescue draws 17.6× a real man's investment; joined, the uptake, the signed V and his low o during harm interact.

This is the first design in the search that tests the joins by running them.

### Objections, each with a repair

**O1. Harm-then-rescue is not ≈ 0 in the one-user case [cao2, finding 10].** In the three poor worlds it is 3.3–7.1× a real man's investment, with 44–48 harms per 1,000. The headline mean of −0.8 ± 9.0 is two rich worlds where she is away 95 %.
*Repair:* report poor and rich worlds separately, everywhere, as CAN2 asked of AN6. Join AO2's harm-debt ledger (not signed V into the bond, finding 5) and AO4's phase-aware guarding. Then rerun in poor worlds only. Note that AO6's default uses signed V under `hostile.binds` off, which is AO2's "engine" arm. Under finding 5 it should be harmless only if AO6's forecast intake is learned with its sign; check this.

**O2. The vigil is 122–178 steps where one forms [cao2, finding 11].** *Repair:* AO3's spike-and-slab change-point belief with learned P_DEAF. AO6's hazard-only head has no deaf class, and CAN1's "present but not listening" was "subsumed", which the per-seed figures do not support.

**O3. Test discipline.**
- Seeds 2000–2001 were used in development for 8 kinds.
- The intake scale changed 0.08 → 0.25 after development runs.
- The habit repair came after the full test.
- BASE, SEP_other and three FIX arms were not rerun on v2.

On the clean seeds the picture moves: depressed o 0.70 → 0.50, away 0.41 → 0.64; moodpara 0.80 → 0.67; harm-then-rescue −0.8 → −9.7, but that is two rich worlds out of three.
*Repair:* fresh seeds, the hashed prior unchanged, every arm on the final code, per-seed tables.

**O4. Attention measures value movement, not decision movement.**
- J\* = −T log Σ π e^{−J/T} shifts one-for-one with any term common to all acts: J\*(J + c·1) = J\* + c. A head that moves every act's J alike (her own need forecast, for instance) gets salience |c|·σ with no effect on p(a|z).
- The decision-relevant quantity is the change of the policy itself. One candidate is KL(p(·|ψ+σ) ‖ p(·|ψ−σ)) or its second-order form, ½σ²·Var_p(∂J/∂ψ)/T². It is zero for common shifts and costs the same two perturbed rollouts.
- Separately, the budget saves nothing on the M1 (O5). *Repair:* use attention to choose what the *trunk* processes (channels and partners at 5 Hz), where the cost is, and update every head.

**O5. Cost: the running loop does not fit 5 Hz [cao2, finding 12].** About 475 GFLOP per decision, 120–320 ms latency, 59–158 % of the GPU at 5 Hz. At 1 Hz it fits (12–32 %), which is what the designer claims for the planner.
*Repair:*
- a TD value head distilled from J for every act (about 0.16 GFLOP per decision);
- rollouts in a small latent dynamics head, not the full trunk;
- the full rollout off the fast loop at ≤ 1 Hz;
- attention perturbations replaced by O4's one-pass policy sensitivity.

**O6. Knowing needs being with him, and the proposed repair breaks the round's own rule.** §7.2 proposes that distance's rollout "include the forecast loss of o-evidence". That is a value of information about otherness, which AO1 §3 and CAN3 D8 forbid.
*Repair (allowed):* learn π_h per unit of time from population lives (the designer's E1 repair), so leaving is rare by habit, not by a VOI term. Fit Â's prior on her own life (one user). Let staying be valued only through what it preserves in *his* warmth and in her heads' accuracy on her own needs, never in o.

**O7. Care reads mood as suffering (21.0 against 19.8).** *Repair:* AO4's consequence-identified ŝ (his replies fall with his pain), which helps the hidden-pain man in AO4 and should be joined here.

### Novelty
Running the joins is new. So are the three emergent contradictions and the measurement "integration costs otherness speed" (shy credit 0.56 against 0.89).

### Cost
See O5. This is the only design whose cost decides its form.

**Counts: 3 rules (+5 forms) / ≈ 34 own values / 16 failed checks.**
- Designer's (12): E1, E2 (depressed left 41 %), E3, the initiation-share leak, attention saturating, the baseline winning on need, the moodpara and chimera at 0.80, criterion π and care ψ/κ̂ not beating fixed values, contaminated seeds, the post-hoc intake scale and habit repair, arms not rerun on v2.
- Mine (4): harm-then-rescue in every poor world; the vigil figure; attention costing 87.5 % while losing to updating everything; 5 Hz infeasible at trunk scale.

---

## Toy discipline, per design

| | Prior hashed before results (sha checked) | Learning curves | Baselines on the design's own loss | Headline on final version | Post-hoc changes reported |
|---|---|---|---|---|---|
| AO1 | yes (f3d6caef) | yes, n 20–800 | yes (labelled logistic, same log-loss) | yes (eval4) | 4; one used labels to pick between label-free criteria |
| AO2 | yes (03d1b560); **the partner dynamics in sim.py were edited after the hash** | head log-loss by item bins | yes (population, hand, count, oracle) | yes; lever.py rerun | yes |
| AO3 | yes (e49d90b8) | loss bins; P(deaf) curves | yes (pooled, forgetting, fixed hazards, hand rule) | mostly; face-target and c sweep at 0.03 from the first version | 3 |
| AO4 | v1 hashed, **then changed to v2** | four bins | yes (AM5-style, AN6-style, tuned rule, oracle) | **no** (version 3 without the effort unit) | 8 |
| AO5 | yes (f7b7c131) | E1 by messages; E2 by life | yes | design paths yes; **the decisive fixed-game run is outside the hashed prior** | 10, three seen on test seed 0 |
| AO6 | yes (f4bd8f6d, 798ae517) | otherness n 25–1,199 | yes (labelled BASE, SEP) | **partly** (BASE, SEP_other, FIX arms are v1) | 5; **test seeds used in development** |

---

## Joins the round still owes (for AP)

- **Three treatments of harm remain:**
  - AO2's harm-debt ledger;
  - AO4's crediting of min(L, c_L) with a hurt unit;
  - AO6's signed V.

  AO2's ledger is the one with a theorem, AO4's hurt unit is where the forecast lives, and AO6 should take both.
- **Two otherness posteriors:** AO1's (with W) and AO6's (without; moodpara and chimera at 0.80). AO6 should run AO1's.
- **Two vigil beliefs:** AO3's spike-and-slab change point and AO6's hazard-only head. Take AO3's.
- **Tempers:** AO1 learns η 0.01–0.05, AO6 learns 0.5. The temper depends on the world and the likelihood family. Fit it on the deployed policy, in the trunk's distributional heads.
- **Two acting rules:** AO4's Thompson argmin against everyone else's softmax.
- **A new contradiction:** AO6's repair for "knowing needs being with him" is a VOI about otherness, which AO1 forbids (O6 above).

---

## Per-design table (no averaging)

| Design | Rules (+ forms) | Own values | Failed checks | Fatal | My sharpest finding |
|---|---|---|---|---|---|
| AO1 | 0 (+5) | 8 | 9 | no | The learned prior turns "X or W" into "X and W"; the faint channels' Occam cost erases the depressed man's timing evidence; a factorised prior (preferred by the label-free criterion) lifts him 0.05 → 0.47 and beats the supervised baseline at n = 800 |
| AO2 | 2 own + 2 inherited (+7) | 11 | 9 | no | The ratchet theorem is an identity; R4 is a harm-debt ledger; the signed arm's traumatic bond is a one-sided forecast learner (25.5 → −9.4 when Ê learns the sign) |
| AO3 | 0 (+4) | 9 | 8 | no | The vigil's end is decided by the hand-set deaf rate 0.002, not by C.1's exponent; the hazard is pinned at the grid floor, so check-backs cannot fade; the belief itself works across a 20× range of c |
| AO4 | 4 (+9) | ≈ 22 | 13 | no | Its own objective prefers the armoured bond (oracle 0.11–0.23 by guarding); capital is null wherever fill exceeds the leak |
| AO5 | 1 inherited (+5) | ≈ 20 | 10 | no | Availability alone also draws more play (0.597 vs 0.494); α alone 0.680: a per-step rate where a horizon total belongs |
| AO6 | 3 (+5) | ≈ 34 | 16 | no | Harm-then-rescue is 3.3–7.1× a real man in every poor world; 475 GFLOP per decision, 87.5 % of it attention |

**Fatal: none.** Every objection above has a repair that keeps the design's core.

## Picks

- **Most original: AO5.** It makes the secure base an option value inside her own load forecast and warm play a submodular coverage of common ground. Both are learnable, satiable by construction, testable against an exact null (the never-needy twin gives −0.02 ± 0.02), and new to the search. AO2's harm-debt reading and AO1's perspective cell are close; both were seeded by round-AN critics, and AO5's two forms were not.
- **Boldest: AO6.** It runs every join in one loop, against the parts separately and against a tuned baseline, and reports what breaks. Its failures (habit × mode acts, knowing needs presence, attention's cost) are findings that no paper join could have produced.

## Strongest lines for round AP (the audit rerun on the combined mind)

1. **One combined mind, run, not described.** AO6's loop with:
   - AO1's posterior, with a factorised cell prior, a per-group effect-size prior, a Bernoulli timing head and tempers refitted on the deployed policy;
   - AO2's one uptake head and ratchet, with harm as AO2's debt ledger and AO4's hurt unit;
   - AO3's change-point controllability, with a learned deaf rate and a continuous hazard;
   - AO5's base option and coverage play, valued as horizon totals;
   - AO4's standard as the prior of every partner.
2. **Audit protocol.**
   - Fresh test seeds, disjoint from development.
   - Poor and rich worlds reported separately, per seed, never averaged.
   - One softmax with logged p everywhere.
   - Every forecast learner checked for sign bias (finding 5).
   - Headline tables rerun on the final code after every change.
   - A blind world builder.
   - The supervised baseline at equal labels and at n ≤ 400.
3. **Decisive tests.**
   - Harm-then-rescue in poor worlds, against the phase-aware guard oracle.
   - The depressed man to n = 6,000.
   - "A more responsive partner draws less" in need, play and care.
   - Flooders with paraphrased copies.
4. **Budget.**
   - A distilled TD value head for J.
   - Planner rollouts ≤ 1 Hz in a small latent dynamics head.
   - Attention as policy sensitivity, spent on what the trunk processes.
   - Measure the 5 Hz loop on the M1 Pro before any claim about a running mind.

## Directions for round AQ (new directions)

- **Partner phase inference.** Harm cycles, moods and absences modelled as a semi-Markov partner, learned per partner. This is what AO4's guarding and AO6's poor-world bond lack.
- **Fatigue as a body variable** and an action priced against the best act not aimed at him, for the withholding lever (AO3 F1). This is physiology, not a rule.
- **Learned forgiveness.** The decay of AO2's harm debt as a per-partner learned rate, from whether harm recurs.
- **Proving absence faster.** Non-local (moment) priors on the E and X effects, with EB scale, for the composites' early credit (AO1 F2, AO6's moodpara).
- **Likelihoods before tempers.** Distributional event heads that make η near 1 possible. This tests whether otherness speed is a modelling artefact.
- **The occasion space of play,** learned from her own logged situations, so coverage saturates for real (AO5 F1–F3).
