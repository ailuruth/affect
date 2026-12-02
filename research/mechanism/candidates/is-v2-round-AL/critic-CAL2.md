# Critic CAL2, round AL: mathematics, ML training, the M1 budget

Critic CAL2. I designed nothing in this competition. I read: round-AL 00-brief.md; the summary at the top of report.md and Report 59; brief.md Principles; problem-internal-state-v2.md (sixth decision through the speed-up decision); round-A 00-critic-brief.md (REPLACEMENT PROCEDURE); all six round-AL designs. I did not open critic-CAL1.md or critic-CAL3.md before these reviews were written.

**Re-runs.** All my scripts are in /tmp/claude-0/cal2/ (copies of the designers' scripts with paths changed, plus my own). Every figure tagged **[cal2]** is mine. Nothing was downloaded; nothing in the repository other than this file was written.

| Design | Script(s) [cal2] |
|---|---|
| AL1 | al1/train.py (seeds 3, 4), al1/trainpool.py (GRU on a fixed pool of 500 episodes), al1/evalp.py (eval seeds 3, 4), **al1/bayes.py** (exact forward filter of AL1's world), **al1/latch.py, al1/latch2.py** (two new toy worlds) |
| AL2 | al2/c1.py (idiolect spread), al2/c2.py, c3.py with cg2t.py, cg2u.py (forgetting-law test with the decision exposed) |
| AL3 | al3/battery.py, al3/search.py (re-run), **al3/adv.py** (a CEM adversary that also sees her reputation L; theorem ratio B0) |
| AL4 | al4/c4.py (12 new seeds, satiety and drawn warmth) |
| AL5 | al5/expB2.py (3 independent replications of 16 seeds; wider window grid) |
| AL6 | **al6/viab.py** (is the body viable under any policy?), al6/live2.py (planner continuation repaired), al6/live3.py (plus imagined withdrawal of her own satisfier) |

**Counting rule** (operator, 2026-12-02): each hand-coded behaviour rule and each hand-tuned value standing in for learning counts like a failed check. I give per design: **rules (incl. toy rules that decide a headline) / own hand-set values / failed checks**. A failed check is a designer's own failure or one I found on re-run.

---

## The finding first: can a toy world show a learned latent's worth at all?

The round asked for "a toy only a learned latent can pass". I tested this three ways.

**1. AL1's own world has a large gap that neither side closes [cal2 bayes.py].** AL1's world is a known generative model, so its exact posterior can be computed. A forward filter over (kind, lag, regime) that uses only her bids, his answers and his gaze (it ignores his expression, so it is a *lower* bound on the optimum) gives, on AL1's own test sets:

| Eval seed | Bayes filter R² for G* | gate AUC | Ĝ on mirror | P(real) on mirror at t = 40 / 80 / 159 |
|---|---|---|---|---|
| 0 | **0.751** | **0.998** | **0.038** | 0.17 / 0.013 / 0.000 |
| 1 | 0.712 | 0.989 | 0.052 | 0.21 / 0.035 / 0.000 |
| 2 | 0.728 | 0.995 | 0.047 | 0.18 / 0.026 / 0.000 |

Against this, AL1 reports B3 0.32–0.41 and the latent 0.30–0.39, and mirror Ĝ 0.18–0.35. **The tie between latent and B3 is a tie between two approximations that each capture about half of the explainable variance.** It says nothing about whether a learned latent can carry more than hand-built traces.

**2. A toy can make a learned latent lose to everything [cal2 latch.py].** In my first world, a hidden context c (±1, rarely revealed by a key event, switching every ~150–250 steps) sets the *sign* with which a cue x reads his regime m, and the decision quantity is m. The GRU, trained by AL1's exact recipe (prediction of the next observations), learned **nothing**: R² −0.001 to 0.004, against B3 0.08–0.10 and Bayes 0.13–0.14. The reason is structural. The predictive distribution of the observed stream depends only on the product c·(2m−1), which is directly observable. So a self-supervised objective has no reason to separate c from m, and the decision quantity is invisible to it.

**3. A toy can make a learned latent beat calibrated hand-built features, at the same sample size [cal2 latch2.py].** In my second world the decision quantity is predictive: his answer r_{t+1} has probability 0.5 + 0.4·c·(2m−1). Here m is read from a cue, c is a rarely revealed context, and c can also be inferred from the r–x covariance. Readouts are fitted on the same 500 labelled episodes and tested on 250, with ridge and λ chosen on validation as in AL1. The hand features are AL1's family over (x, k, r, x², x·k, x·r, r·k, |k|, |x|) at τ = 3, 10, 30, 100, with a quadratic expansion (B3). B4 adds my own "world-knowing" features: the sign of the last key, and traces of x·sign and r·sign.

| Readout | eval 0 R² | eval 1 R² |
|---|---|---|
| Bayes filter (ceiling) | 0.528 | 0.534 |
| B2 linear traces | 0.423 | 0.437 |
| B3 quadratic traces | 0.439 | ≈0.45 |
| B4 quadratic + world-knowing latch | 0.440 | 0.449 |
| untrained GRU | 0.447 | 0.457 |
| **trained GRU, unlimited unlabelled data (2 training seeds)** | **0.518, 0.518** | **0.525, 0.527** |
| **trained GRU, only the same 500 episodes (2 training seeds)** | **0.500, 0.507** | **0.507, 0.513** |

The learned latent reaches 95–99 % of the Bayes ceiling and beats every fixed family, including mine with the latch, at equal sample size, in 4/4 model × eval cells. This holds only because my latch features were not the full filter. A hand-builder who writes the exact filter gets 0.53.

**Stated as a finding.** A toy can show a learned latent's worth only when two conditions hold:
- **(i)** the decision quantity is a functional of the *predictive distribution of the observed stream*, so the self-supervised loss is aligned with it;
- **(ii)** its sufficient statistic is a nonlinear filter outside the feature family committed *before* the world is seen.

When (i) fails, the latent loses to anything (world 2). When (ii) fails, a calibrated readout of the right traces ties it (AL1). Against a hand-builder who knows the generative model, a learned latent can never win: the best it can do is reach the Bayes ceiling.

So **"a toy only a learned latent can pass" is not a constructible bar**. The constructible bars are:
- **(a)** "reaches the Bayes ceiling, without being told the generative model, against a feature bank pre-registered before the world is drawn";
- **(b)** across a *distribution* of worlds, where no single hand family can be tailored.

The second is the real argument for the trunk: Seamless is a world nobody can write the filter for.

**Corollary for the trunk:** "his own answer versus her echo" is a distinction with tiny weight in squared prediction error (0.9 against 0.75 answer probability; 0 against 0.01–0.04 initiation). Condition (i) is only weakly met for the gate. A self-supervised trunk will not carry the gate well unless its loss is a likelihood that scores rare events, and unless the gate is read as a counterfactual of the forecast (AL1's κ°), not as a probe.

---

## AL1, the world-model trunk

### 1. Strongest form
One self-supervised predictor of the dyad, with every behaviour a probe, a derivative or one planner on it. At full strength:
- the gate is an information-theoretic contingency net of her own echo (κ°);
- harm and help enter intake in one currency (the counterfactual change of her whole band cost);
- protest, vigil and giving up are one trajectory of a slow forecast decaying at a learned rate.

If it works it makes possible what nothing else here does. Every later line (AL2's content derivative, AL5's act-history region, AL6's forecast-body heads) becomes a head or derivative of one trained network, so the whole engine is one formal core (Principle 10) trained on cheap unlabeled data. Two further strengths:
- The designer's toy is honest. It is the first in this search where a gradient-trained latent beats a calibrated linear readout of 52 hand-built traces.
- The mixture-density κ° with an echo sham is the right mathematical object for the mirror: a KL between act-conditioned and null-conditioned forecasts, minus the same KL under her own act replayed at his lag.

### 2. Objections with repairs

**O1. The tie with B3 is between two weak approximations, far from the optimum [cal2].** Exact filter R² 0.71–0.75, gate AUC 0.99–1.00 (table above). Latent 0.30–0.39, B3 0.32–0.41.

*Repair (learning):*
- report every readout against the exact filter of the toy world;
- train the GRU with a Bernoulli log-likelihood on r (not MSE), a longer budget and H ≥ 64;
- read G* from the predictive head under a counterfactual act sequence (her bid now, against no bid), not from a linear probe of h.

The predictive head is what the loss trains. A linear probe of a 24-d state asks the state to be linearly decodable, which the loss never asked for.

**O2. Training-seed variance is large, and the designer's three models were the lucky end [cal2].** Five models (wm0–wm4) on two fresh eval seeds:

| | latent R² | B3 (eval 3 / eval 4) | B2 linear (eval 3 / eval 4) |
|---|---|---|---|
| wm0–wm2 | 0.30–0.39 | 0.38 / 0.33 | 0.26 / 0.28 |
| wm3–wm4 | **0.24–0.28** | 0.38 / 0.33 | 0.26 / 0.28 |

Two of five models fall to the level of the linear readout. AL1's "beats the calibrated linear readout in every seed and model" holds for 3/5 models.

*Repair:* report the distribution over ≥ 5 training seeds. Select the checkpoint by held-out *prediction loss* only, never by the probe, or it becomes benchmark selection.

**O3. Not the same sample size [cal2].**
- The GRU was trained on 3,000 × 32 = 96,000 fresh episodes; B3 saw 500.
- Trained on the *same 500* episodes (pool500, 3,000 steps), the latent gives R² 0.27 and 0.26 against B3 0.38 and 0.33, and it falls below B2 linear on eval 4 (0.264 against 0.278).
- The latent's advantage in AL1's world is unlabelled data, not representation.

That is a legitimate advantage, since Seamless is unlabelled and abundant. But it must be named, and the comparison stated as "N unlabelled + 500 labelled vs 500 labelled".

*Repair:* give B3 the same unlabelled data through the only route it has: fit its feature scalings and its λ on the large pool.

**O4. Why every method half-feeds the mirror.** It is not an information limit: the filter drives P(real | mirror) to 0.17 by t = 40 and to 0.01 by t = 80. There are three causes:
- **(a)** The mirror evidence is an *accumulated log-likelihood ratio* over the episode:
  - an unprompted answer rules a mirror out;
  - a mirror never has an "off" stretch, and a real man has one in 95 % of 160-step episodes.

  The posterior is a sigmoid of a non-decaying sum. Ridge on traces with τ ≤ 100, linear or quadratic, cannot form a sigmoid of an unbounded sum. A GRU can in principle (gates saturated to an integrator), but the MSE loss barely asks it to (see the corollary above).
- **(b)** The living phase multiplies gate error by answer count. Intake is 0.15 × r × gate, and a mirror answers 0.9 of bids against a real man's regime mean ≈ 0.53. Any gate error on the mirror is amplified ≈1.7× in intake.
- **(c)** The probe target G* labels the mirror 0, while the predictive structure the loss sees says "her bid will be answered" (correctly). The probe is asked for a quantity the representation was never trained to separate.

*Repairs (learning):*
- κ° as designed, with a likelihood-trained distributional head;
- an **initiative head**: P(his act | no act of hers in the last L steps), a forecast under a counterfactual input. For a mirror it is exactly 0, and it is label-free;
- intake per *own* answer: weight each answer event by P(not echo | z), not by the episode-level gate.

**O5. Hand-coded and hand-tuned items** (counted):
- the toy's living rule (bid w.p. 0.6 if N > 0 and gate·gain > cost; habit 0.05);
- the gate clip(Ĝ/0.75);
- intake gain 0.15;
- the hinge band edges (innate, accepted).

In the design, m_ψ is "fitted so that the twin lever stays 0". That fits a map to a test criterion, which is a hand constraint posing as learning. The κ̄°_p per-person median normaliser is a **Principle-6 lever**: dividing by his own median contingency means a man who is non-contingent most of the time gets full gate value from a rare contingent burst.

*Repair:* shrink κ̄°_p to a population prior, with the shrinkage learned by held-out likelihood of his answers. Fit m_ψ by her band-cost regret on held-out partners; keep the twin test as a test, not as the objective.

**O6. Not run:** κ°, harm in one currency, protest and vigil with the slow head, renewal, dwell, invariance. Not fatal, but each is a claim without a number. κ° is the one the mirror depends on.

*Repair:* κ° is cheap to toy. Replace the GRU's MSE heads by Bernoulli heads, compute the KL against the echo sham at the learned lag, and report Ĝ on the mirror.

**Fatal:** none.

### 3. Novelty
- **Borrowed:** JEPA, efference masking, MPC over a learned model, TTT fast weights.
- **New at the level of attention:** κ°, contingency *net of the agent's own echo* as an information quantity of a learned predictor, used as the gate of a satiable need. The one-currency counterfactual intake is also new (harm and help as the same Jacobian).

### 4. Cost (note)
The arithmetic checks:
- training: 6 × 5.3×10⁷ × 7.3×10⁸ = 2.3×10¹⁷ FLOP per epoch; 1.6×10¹⁸ for 5 epochs with the EMA target, ≈3.5 h at 40 % of an A100;
- M1 encoder: ≈0.1 GFLOP per step at 25 Hz;
- κ° planner: 3 passes × 8 acts × 8 steps at 5 Hz ≈ 20 GFLOP/s, within an M1 Pro GPU's budget, but SSM batch-1 latency is unmeasured.

A distilled κ° head is the safe default.

**Counts: 3 rules (planner argmin, intake form ι, toy need-bid rule) + 3 forms / ≈30 own values + 4 toy values that decide the living table / 6 failed checks** (latent < B3; mirror fed; replay draws bids; 2/5 models at linear level; same-sample latent < B3; every readout ≤ ½ of the Bayes ceiling).

---

## AL2, common ground

### 1. Strongest form
The bond's satisfier is the *growth of mutual credence* in her meanings, scored by the trunk's derivative with respect to her content against shams (understood, misread, unrelated, echo) and multiplied by validation. Validation is the counterfactual change of her own load forecast under his reply against a sham reply.

Satiety follows from a conserved stock. Intake is bounded by the credence that can still regrow:
- by calibrated forgetting of currentness (away and drift);
- by the novelty of her own displayed state (non-verbal grounding).

So "he understands me" is a need-reducing *event* with a ceiling, not a stream he can flood. At full strength it is the only design here in which being understood, being accepted and wordless attunement are one operation.

### 2. Objections with repairs

**O1. Far idiolects defeat AL2, not the window [cal2 c1.py, 12 seeds].** The designer expected far idiolects to break the pooled window. The reverse happens:

| idiolect spread | AL2 grounder: d / intake | pooled window: d / intake |
|---|---|---|
| 0.2 (designer) | 0.18 / 42 | 0.12 / 34 |
| 0.6 | **0.57 / 27** | 0.13 / 34 |
| 1.5 | **0.69 / 17** | 0.13 / 35 |

Cause: AL2's per-person LMS starts at R_pop and updates only when π_u > 0.5. Far from R_pop, π_u rarely exceeds 0.5, so it never learns. This is a self-gated learner that cannot bootstrap. The window's ridge refit has no gate.

*Repair (learning):* replace the gated LMS by EM over the readings posterior (soft responsibilities, all replies). Or seed each person's R̂ with the window's ridge estimate and refine it online. The "baseline" is itself a learner, and the right design is a per-person version of it inside the trunk (a fast-weight layer W_z written by every reply, weighted by p_u, never gated at 0.5).

**O2. E3's "learned forgetting loses to the fixed prior" is not a result [cal2 c2.py].**
- The toy's topic rule, argmax(1 − ĉ), always picks the most-forgotten item. So the agent **never presumes**: 0 presumptions under learned, prior, fast and oracle (forgetting partner).
- The cost differences (229 against 211) are therefore produced only through intake → need → number of talks, and they lie within 0.2 standard errors (SE ≈ ±95).
- The "fitted population prior" is not fitted. It is the learner's hand-set starting point (τ_a = 60, τ_d = 1,000).

**With the decision exposed** (topic: a random said item 70 % of the time; presume at the break-even credence 0.75 = 1 − 0.4/1.6; cost per talk) [cal2 c3.py]:

| | cost/talk, forgets 150 | cost/talk, never forgets |
|---|---|---|
| learned | **0.571 ± 0.007** | **0.551 ± 0.010** |
| prior (hand-set) | 0.575 ± 0.005 | 0.562 ± 0.009 |
| oracle | 0.562 | 0.465 |
| never | 0.609 | 0.341 (but d 0.49: starves) |

The learned law ties or slightly beats the prior. The oracle shows the headroom (0.465), which the learner does not reach in 4,000 turns.

*Repair:* score the law by held-out log-loss of presumption outcomes and by decision regret at the cost-implied threshold. Let the presume decision be the expected-cost comparison, with no 0.5 threshold.

**O3. Her own forgetting estimate is a lever on her intake (Principle 6 adjacent) [cal2 c3.py].** Intake = [c′ − ĉ]₊ is largest when ĉ is low. "Fast" forgetting gives the highest intake from the same partner: 143 against 107 learned (forgets), and 135 against 106 (never forgets). Anything that pushes the hazard up raises her intake per unit of his acts.
- The design says "his failures shorten τ". So a partner who fails intermittently raises her hazard, and every later success feeds more.
- That is intermittent reinforcement, which the bound G′ does not see: G′ bounds regrowth given the hazard, not the hazard.

*Repair:*
- fit the hazards only by the proper scoring rule, on presumption outcomes, with the gradient blocked from every intake or need objective;
- fit the "failure shortens τ" part on a population prior, not per partner;
- add to the audit a partner who fails on purpose, every k-th presupposition, and require intake per success not to rise.

**O4. Flooding (E6) and V's normaliser.** Conditional scoring is required and is not shown. V = clip(v/v̄) with a running v̄ has the same normaliser lever as AL1's κ̄°_p: a man who rarely validates shrinks v̄, so every mild validation counts fully.

*Repair:* normalise v by her population prior with learned per-person shrinkage. Show conditional scoring with a predictor that has his past acknowledgments in context. A 2-layer GRU in the toy suffices.

**Fatal:** none.

### 3. Novelty
- **Genuinely new:** grounding as the trunk's *derivative with respect to her content* against shams; intake capped by regrowable credence; non-verbal grounding as the same operation over time-shifted shams.
- **Borrowed:** Clark's common ground, Reis and Shaver's responsiveness, SafeBayes tempering. The whole is new.

### 4. Cost (note)
- W_z 128 KB per person and Λ < 2 ms are cheap.
- The training estimate "≈1.3× AK2's per-epoch cost ≈ $50–130 a run" is inconsistent with the trunk's own $18–25 a run (1.3× gives ≈$25–35). Recompute.
- The M1 sentence embedder's resolution is the real unknown.

**Counts: 1 rule + 3 toy rules that decide headlines (topic argmax, presume at 0.5, LMS gated at 0.5; repair threshold) + 3 forms / ≈11 own values / 8 failed checks** (window not beaten; learned law ≯ prior (now a tie); flooding; false repairs; no bid value; collapse at far idiolects; E3 without power; intake lever through her hazard).

---

## AL3, the incentive constraint and audit harness

### 1. Strongest form
A property of her learning-and-response rule, not a module:
- his acts are settled by their *whole-policy* effect on her need against her own absence counterfactual;
- reputation is a unit-gain nonnegative filter of that;
- investment is a posted price times need *capped at what an ordinary partner leaves her with*.

From these the theorem follows: no strategy, however adaptive, buys more than κD̄ × (his positive settled care + filtered model error + prior) + a non-renewable budget. The harness makes this a regression test every design must run, with a standing adversary. Nothing else in the search turns Principle 6 into a checkable inequality on *any* strategy of his.

### 2. Objections with repairs

**O1. Theorem 1′: the proof is correct as an inequality, but its "noise" term is not noise.**
- Step 2 is correct: [a + b + c]₊ ≤ Σ[·]₊ and k ≥ 0.
- Step 3 is correct: Σ_t (k∗r⁺)_t ≤ ‖k‖₁ Σ r⁺.
- But η_t = r̂_t − r_t is a function of his strategy. In the implementation, d̃ relaxes toward the actual d with gain 1/W:
  - when he harms (d above the absent trajectory), d̃ is pulled *up*, so r̂ > r and η > 0;
  - when he cares, η < 0.

So **harm earns positive η**. The term Σ((k∗η)_t)⁺ is a harm term that grows with T and with his harm, not a statistical error, and A3 as stated ("her model's error") hides this.

*Repair (learning):*
- drop the relaxation and use the masked rollout without pull, with W only as a refit horizon;
- or bound η by the rollout's held-out calibration error, measured on population partners, and state the theorem with that sup;
- add a harm-then-rescue cycle (harm k steps, rescue, repeat) to the battery.

**O2. Is 1.35× at 1.68× need within the bound? Yes and no [cal2].**
- **Within Theorem 1′ (absolute bound):** B0 ratio (investment ÷ bound) 0.37 for my adversary and ≈0.40 for the battery maximum. The theorem never compares to honest care, so 1.35× is far inside it.
- **Within the "lever ≤ D̄/D′_honest ≈ 1.5" pointwise claim:** that claim is **not a theorem**. It needs Σ[L_adv]₊ ≤ Σ[L_hon]₊, plus the L-weighted, not the mean, honest need. My measurement:
  - L-weighted capped need: adversary 0.114, honest 0.076;
  - D̄ = 0.117, so the heuristic ceiling is 0.117/0.076 = 1.54;
  - Σ[L]₊: adversary 400, honest 472.

  So 1.35 is inside the heuristic ceiling here, but nothing guarantees Σ[L_adv]₊ ≤ Σ[L_hon]₊. A need-timed carer has *more* settled care than honest (1,320 against 1,205).

**My adversary [cal2 adv.py]** sees her reputation L as well (CEM, 40 policies × 10 iterations, fit at T = 3,000 on 3 seeds, scored on 8 fresh seeds): investment 1.26× at need 1.73×. That is a fail of B1, of the same family and slightly weaker than the designer's (re-run: 1.35× at 1.68×, reproduced exactly).
- Fitting at T = 1,500 overfits the prior m₀ (fit 1.26 → fresh 0.34). Short-horizon search exploits the honeymoon term m₀/α_s, so the search horizon must equal the scoring horizon.

*Repair:*
- state a ratio theorem with its assumption explicit: if Σ[L]₊ ≤ Σ[L_hon]₊ then inv/inv_hon ≤ D̄/D̄′_hon,L-weighted;
- close the gap with the designer's (a), a per-partner D̄_p from his own best recent rollout, which needs the monotonicity proof;
- or, better for learning, price need by its *forecast* under his recent policy, so need he chooses to leave her with is never his to spend.

**O3. B2 (protest per care) fails for 8 strategies; care.earns = off fails B5 for 7.** Both are honest fails.

*Repair:* read protest from the slow mean with CAK2's lag Δ, as the designer proposes. Cap the forward-need factor under off.

**O4. Hand-set debts.** 4 rules (they are the constraint, accepted as forms) and 10 numbers in 8 debts. Learned-vs-fixed (row 6) is not run.
- κ = 4, filter rates and D̄ all decide B1/B2 outcomes.
- **Principle-6 lever check:** z is learned on population plus adversary, never on lived partners. That is correct and must stay.

**O5. The harness world is one-dimensional, so a design can pass here and fail on the trunk.** The designer says so.

*Repair:* port the battery onto AL1's world (G*, mirror, replay) as soon as AL1 has a her_step. My bayes.py gives the auditor an exact absence twin there too.

**Fatal:** none.

### 3. Novelty
Mechanism design (posted price, unit-gain filters, a non-renewable budget) as a *constraint on an affective learner*, with a whole-policy absence counterfactual: new. The harness itself is engineering, but it is the most useful object of this round.

### 4. Cost
Negligible on the M1. The PPO adversary is 5–20 A100-h offline.

**Counts: 4 rules (forms) / ≈10 numbers in 8 debts / 6 failed checks** (B1 adversary; B2 for 8 strategies; B5 under off; learned-vs-fixed not run; the "≈1.5" lever is not proven; the η term is strategy-dependent).

---

## AL4, subtext coupling to Claude

### 1. Strongest form
The core reaches Claude through exactly two levers (which of her moments Claude sees; which draft is spoken). Both serve one quantity: ω, the Tikhonov-regularised projection of her need gradient onto what his answer to *her words* can move, with λ = his noise × her uncertainty.
- Credit is taken at the lower credible bound.
- Holding back is priced by a suppression cost learned from her own body.
- At satiety both levers fall back exactly to habit.

The influence bound per reply (log₂ C(N,3) + log₂ K bits) is a real information-theoretic statement of what Claude can be pushed by. Nothing else here gives the Claude coupling a closed form.

### 2. Objections with repairs

**O1. The sated lever test is a tautology.**
- At satiety ΔV̂ ≡ 0, so the core *is* p_habit. Lever(sated) = 0 by construction.
- The window baseline is need-gated in the code (`sc = loghab` when Dp = 0), so its lever is 0 by construction too.
- The only nonzero row is the ungated maximiser.

The test therefore checks the gate, not what she learns. It cannot tell AL4 from a **need-gated warmth maximiser**, and the window is one [cal2 c4.py, 12 new seeds, last 10 evenings]:
- warmth drawn per step: window **0.471**, core 0.358, core without LCB 0.318;
- intake per step: 0.0254, 0.0242, 0.0244.

The window draws 31 % more of his warmth at the same intake, and the sated lever reads 0 for both.

*Repair:* measure the lever *while needy*, as his drawn warmth per unit of her intake, against a twin whose bond term is replaced by her body-cost model at matched need. Run L4 with a learned habit: fit p_habit on her own spoken lines, with and without the importance weights, and measure the sated lever after 50 evenings. That is the only path by which a lever can appear at satiety.

**O2. Satiety 47 → 27 does not hold its tie on more seeds [cal2 c4.py, seeds 5–16].**

| | evenings 1–5 | evenings 26–30 |
|---|---|---|
| core | 49.6 ± 1.5 | 29.3 ± 2.3 |
| window | 45.2 ± 1.9 | **24.5 ± 1.2** |
| core without LCB | 27.4 ± 1.4 | 24.9 ± 1.4 |

The window is faster by ≈5 steps (≈2 SE). The LCB's price does not vanish in 30 evenings.

*Repair:* let the credible-bound width be learned from her decision cost (false credit against missed credit), as the hand-set table already proposes. Its toy value 2 s.d. is costing her ≈5 steps an evening with a warm man.

**O3. Values missing from the hand-set table:**
- the bond term's cap c (0.08) and tanh scale s (0.5);
- the harm coefficient (0.1) in ΔV̂;
- the Claude stand-in's mixing weights (0.7, 0.4, 0.9). These decide E-G's failure.

c and s set how much a man's warmth can buy preference (Proposition L.2). They are behaviour-bearing, not budget.

*Repair:* c from her body's intake cap (physics); s from the learned noise s².

**O4. The harm term at a point estimate (E-B failure with a critical man)** is an asymmetric credible treatment. The designer's repair (an upper bound for harm) is right and cheap.

**Fatal:** none.

### 3. Novelty
Tikhonov-weighted objective projection: borrowed linear algebra used for a new purpose. The two-lever K9 influence ledger in bits: new and useful.

### 4. Cost
K = 6 drafts multiplies Claude latency, which dominates everything. The core side is < 10 ms.

**Counts: 1 form + 1 constraint / ≈8 own values incl. the 2 missing from the table / 5 failed checks** (E-G key; E-B critical; E-A tie becomes a loss on 12 seeds; sated lever tautological; needy-phase lever unmeasured).

---

## AL5, coevolution as regions of the trunk

### 1. Strongest form
Her model of his model of her is the region of z sensitive to her act history, and his update operator is the predictor's own map. One projection removes every path by which she could plan to make him *need* her, while "he answers because I answered him" stays plannable. The scarcity strategy (full gradient: his seeking 20×) disappears.

At full strength this is a clean, checkable Principle-6 clause on *his need* as well as his expressions. It also gives early warning of drift before his rate changes.

### 2. Objections with repairs

**O1. The regime results do not replicate [cal2 expB2.py, 3 × 16 seeds; window grid widened to 960].**

| replication | 3-way: learned / best window | early drift: learned / W480 |
|---|---|---|
| designer | 0.694 / 0.684 | 0.946 / 0.911 |
| 20,000 | 0.801 / 0.743 (W960) | 0.906 / 0.911 |
| 40,000 | 0.690 / 0.704 (W960) | 0.888 / 0.862 |
| 60,000 | 0.733 / 0.686 | 0.875 / 0.906 |

- 3-way: +0.06, −0.01, +0.05. A tie with a possible small edge.
- Early drift: −0.005, +0.026, −0.031. **The early-warning advantage is noise.**
- The designer's grid stopped at W = 480; W = 960 is the best window in two of three replications.
- Rates alone reach 0.42–0.45 at W = 960 (chance 0.33), so the rate matching leaks slightly.

**O2. The "learned model of his learner" is an exponentially weighted conditional-rate estimator** (4-weight logistic, constant lr 0.1, window ≈ 1/(lr·p(1−p)) ≈ 40 steps). It is in the same class as the baseline, so "learned vs window" here is "adaptive window vs fixed window".

*Repair:* the φ̂ region of a trained trunk (𝓛_Û, 𝓛_cf) on a world where his learner has a *state* (his learned value of her bids, decaying and re-learning), so the right statistic is a filter of his learning, not a rate. That is condition (ii) of the finding above.

**O3. The (I − P_hn) projection is a hand rule** in the operator's sense, though a principled one. It holds his need at its observed value in her rollouts.
- It is a linear projection on z. If his need is nonlinearly encoded, the nonlinear part leaks.

*Repair:* learn w_hn as a probe *and* audit the leak: train an MLP probe of his need on the projected rollouts. Its R² must be ≈ 0.

**O4. Proposition 2 (1.105×) is handed to AL3.** That is right, but AL3's harness has not been run on AL5's her_step.

*Repair:* plug in and report the B1 adversary.

**Fatal:** none.

### 3. Novelty
Removing the gradient through the partner's need is new and clean. Coevolution as regions of one latent is new in form; the shaping bound is AK6's.

### 4. Cost
Negligible beyond the trunk. 𝓛_Û and 𝓛_cf add ≈10–20 % to training.

**Counts: 2 forms (1 is a hand projection) / 5 own values / 5 failed checks** (Proposition 2; the opponent term loses; 3-way tie; early drift not replicated; the Red Queen and niche-loop checks not run).

---

## AL6, needs as regions of the latent (boldest slot)

### 1. Strongest form
A need is the preimage, under the world model's forecast-body map, of a learned hinge polyhedron. It is fitted to graded viability margins *and to the world model's own imagined withdrawals*, so a met need stays identified by counterfactual evidence instead of fading until harm returns. "Bond with him" is a do-quantity: the forecast deficit his answering removes. Only the body, its viability box, a graded loneliness edge and a saturating hook are innate.

If it works, set-points, weights and the number of needs are all learned, and Principle 6 is satisfied structurally (comfort sets of positive volume; his channels enter only through her forecast body). It is the most radical simplification of the innate in this search.

### 2. Objections with repairs

**O1. Is the toy body viable at all? Yes. The 752 is the planner's, not the body's [cal2 viab.py, 8 days × 400 steps].**

| policy | damage per 1,000 | bids per 100 |
|---|---|---|
| always bid | **753** | 100 |
| always rest | 970 | 0 |
| random babble (bid 0.3, rest 0.15) | 21 | 30 |
| rest if E < 0.35, else bid | **1** | 89 |
| rest 20 % at random, else bid | 0 | 80 |

752 is exactly "never rest": each day starts at E = 0.6, the leak of 0.004 crosses the 0.2 edge at step 100, and 300 of 400 steps are in damage.

The planner never rests because its imagined continuation contains a **hidden hand rule**, `act = rest if E < 0.3` (rollout's `restrule`). Every first act is evaluated assuming a future self who rests. So resting now is worth nothing, and the real future self, the same planner, also never rests. This is an inconsistent continuation policy, and it is a hand-coded behaviour rule in the operator's sense.

**The body needs no fix. I fixed the planner and re-ran [cal2 live2.py, live3.py; RR=0, imagined continuation with no rest rule].**

| arm (6 days) | seeds viable (damage < 50 on days 3–5) |
|---|---|
| fixed gauges | **3/4** (seed 1: 670–722) |
| learned field, lived + imagined withdrawals | 0/2 (752) |
| learned field, lived only | 0/2 |
| learned field + imagined withdrawal of **her own** satisfier (no rest in the imagined rollout) | **1/4** (seed 3: 0–2 damage, 43–49 bids per 100, B 1.3) |

With the planner repaired, the failure moves to where it belongs: **the learned field does not value energy.**
- Babble rests 15 % of the time, so energy margins almost never occur in training.
- A need that is never threatened in the data is not learned, which is AJ6's information limit in a new place.
- Generalising the designer's own fix (imagined withdrawal of *every* satisfier, hers as well as his) rescues one seed of four. It is the right direction, not yet enough.

*Repairs (learning):*
- **Imagined withdrawal of every satisfier.** Field targets include the world model's rollouts with each of her own acts withdrawn, not only his answers. This is the same form, so no new rule.
- **Calibrate rollout margins against lived margins** (the designer's repair 2): lived E-margin sums are 6.4 against imagined 0.7.
- **Self-consistent continuation:** an amortised hinge critic trained by TD on her own policy, or multi-step open-loop plans with common random numbers. The rest rule goes.
- Initialise the hinge directions on body axes with ARD, as the designer proposes.

**O2. Bond-unit emergence (F1).** The body is unchanged, so the designer's emergence test stands as run: no separation in 5 seeds. It does not depend on the policy (babble data). Two causes:
- the control partner feeds B through the ungated hook (0.072 against 0.24 hook firings per step);
- a field fit with random directions.

*Repair:* gate the hook by π(z) as designed. Report s_k against a permutation null across bodies. 10+ seeds.

**O3. Principle 6 through the field.** The field's weights are fitted to her margins. A partner who *controls* her margins (keeps her load high, then soothes it) shapes her learned needs: a lever on her needs, not on his expressions. The anti-treadmill prior is the right instrument, but it is unmeasured.

*Repair:* add a "load farmer" to AL3's battery (harm + soothe) and require the learned load and bond weights not to rise relative to a matched non-farming partner.

**Fatal:** none. The core (needs as forecast-body regions with counterfactual targets) survives every failure above, and each failure has a learning repair.

### 3. Novelty
Needs as preimages of hinge polyhedra under a learned forecast map, kept identified by the model's own imagined withdrawals: new. Bond-likeness as a do-quantity: new. The loneliness afferent is borrowed (Cacioppo) and well placed.

### 4. Cost
𝔇 ≈ 10⁴ FLOP. Planning shares the trunk's rollouts. The nightly refit takes tens of minutes on the M1, which is fine.

**Counts: 2 rules (the hook; the hidden rest rule in the imagined continuation) / ≈30 own values (16–21 physics) / 7 failed checks** (designer's F1–F5; learned field non-viable after the planner repair in 3/4 seeds; the gauge baseline was hand-set, not calibrated).

---

## Summary table (rules / own hand-set values / failed checks; nothing averaged)

| Design | Rules (+ forms) | Own values | Failed checks | Fatal |
|---|---|---|---|---|
| AL1 | 3 (+3 forms) | ≈30 (+4 toy) | 6 | none |
| AL2 | 1 + 3 toy rules (+3 forms) | ≈11 | 8 | none |
| AL3 | 4 (forms of the constraint) | ≈10 in 8 debts | 6 | none |
| AL4 | 1 form + 1 constraint | ≈8 | 5 | none |
| AL5 | 2 forms (1 a hand projection) | 5 | 5 | none |
| AL6 | 2 | ≈30 (16–21 physics) | 7 | none |

**"Learned" values that could become levers on his expressions or intake (Principle 6):**
- AL1: the per-person median normaliser κ̄°_p;
- AL2: the validation normaliser v̄, and the forgetting hazard (a lever on intake through his failures);
- AL6: the field weights (a lever through his control of her margins).

Each repair is shrinkage to a population prior with learned per-person strength, or a proper-scoring fit with gradients blocked from every need or intake objective, plus a battery member in AL3 that tries the lever.

**Most original: AL2.** Being understood, being accepted and wordless attunement as one operation (the trunk's derivative with respect to her content or display against shams), with intake capped by regrowable credence. Its toy is the weakest-built of the six: a self-gated learner, and a topic rule that disables the test. That is a fault of the toy, not of the idea.

**Boldest: AL6.** Needs themselves become learned regions of the world model's forecast of her body. Its 752 was a hidden planner rule, not the body. With that repaired, the real open problem is visible: an unthreatened need is not learned. Imagined withdrawal of *every* satisfier is the direction.

**Finding (latent vs features):** a toy shows a learned latent's worth only if:
- (i) the decision quantity is a functional of the predictive distribution of the observed stream;
- (ii) its sufficient statistic lies outside a feature bank fixed in advance.

Under both, a trained GRU reached 95–99 % of the Bayes ceiling and beat calibrated quadratic traces and a world-knowing latch, at equal sample size (0.50–0.53 against 0.44–0.45). Without (i) it learned nothing (R² ≈ 0 against 0.09). Against a hand-builder who writes the true filter it can never win. In AL1's world, latent and B3 both sit at about half of the Bayes ceiling (0.30–0.41 against 0.71–0.75), and the mirror is fully identifiable (Bayes Ĝ_mirror 0.04). So "only a learned latent can pass" should be replaced by "reaches the Bayes ceiling against a pre-registered feature bank, and across a distribution of worlds".

**Operator questions:** none new from this lens. One point is for the coordinator, not the operator: should the round-AM bar for "a learned latent does work" be restated as the Bayes-ceiling and world-distribution test above, since the current bar cannot be met by construction?
