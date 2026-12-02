# Critic CAP2, round AP: mathematics, ML training, the M1 budget

Critic CAP2. I designed nothing in this round. I read the round-AP 00-brief.md, the six round-AP designs, the summary at the top of report.md and Report 63, the brief.md Principles (6 and 10 above all), problem-internal-state-v2.md with the 2026-12-02 learning-not-hand-coding rule, and critic-CAO2.md, my predecessor. I did not open critic-CAP1.md or critic-CAP3.md.

**Re-runs.** My scripts are in /tmp/claude-0/cap2/. Before changing any designer's code I copied it there (ap1c/, ap2c/, ap4c/, ap5c/, ap6c/). The designers' folders /tmp/claude-0/ap1 … ap6 were only read. Every figure tagged **[cap2]** is mine. I used numpy only, ran at most three processes at a time, downloaded nothing, and wrote nothing in the repository except this file. Seeds marked "fresh" were never used by the designer.

| Design | Script [cap2] | Question |
|---|---|---|
| AP1 | ap1_head.py | What does a rollout cost in AP1's own mind? Is the distilled head trustworthy outside its training inputs? Can an ensemble detect when it is not? |
| AP1 | ap1_eta.py; ap1c/join.py + ana.py | Are the tempers identified? Does AP2's slow own-state head, dropped into AP1's posterior, lift the depressed man without letting the composites through? (fresh seeds 3100–3103) |
| AP2 | ap2_sham.py, ap2_etaW.py | Why does the drifting-mood paraphraser reach o ≥ 0.5 late? Is η_W the lever? |
| AP2 | ap2c/run_w0.py | Does his slow summary smuggle her own past into W? (paired, fresh seeds 71000+) |
| AP3 | ap3_cont.py | Does Δ depend on which continuation policy the fork assumes? (fresh seeds 8100–8102) |
| AP3 | inline on bat_NEUTRAL.pkl | The soft threshold against raw Δ; a late-rate regret statistic in place of the ratio 4 |
| AP3 | ap3_sign.py | A derived criterion for harm-then-rescue: the sign of d(investment)/d(his harm) (fresh seeds 8200–8207, poor and rich) |
| AP4 | ap4c/drive.py | Does the hand-set fatigue edge c_f decide the rare-answerer result? Do the critical man's invented phases track her own bid rate? (fresh seeds 60–65) |
| AP5 | ap5c/fc.py | Why is the policy-change forecast about 3× too high? (fresh seeds 4100–4102) |
| AP6 | ap6_debt.py | Is G well-posed: open-loop path against Monte-Carlo paths against the world's true excess |
| AP6 | ap6c/xr.py; ap6_seeds.py | Does the 1:1 exchange rate let the cycler be re-credited? Can her loss learn it? Is the poor-world mean two seeds? |

**Counting rule** (operator, 2026-12-02). Each hand-coded behaviour rule, and each hand-set value standing in for learning, counts like a failed check. Per design I give **rules / own hand-set values / failed checks**. A failed check is either the designer's own failure or one I found. A designer's failure that my re-run clears is not counted. Innate body physics, test parameters and forms required by Principle 6 are listed but not counted as rules.

---

## The findings first

1. **AP1: the distilled value head saves nothing, because AP1's rollouts never touch the trunk [cap2 ap1_head.py].**
   - `J_rows` rolls out 27 rows × 40 steps over the 27 scalar readouts. That is about 65 kFLOP and 1.2 ms in numpy. The head costs 31 kFLOP.
   - The "≈ 114 GFLOP by rollouts" in §8 prices a trunk rollout that this mind does not run.
   - The ≈ 0.9 GFLOP per decision is correct arithmetic (one trunk step plus 7 masked passes). The masked passes are needed only when o is refreshed, so at 5 Hz the load is about 1.3 GFLOP/s, under 0.1 % of the M1 Pro. **5 Hz fits with rollouts alone.**
   - The head is unsafe outside its training inputs. Total variation (TV) against the rollouts is 0.10 on held-out states with switch flags it was trained on, and **0.86 with the `signed` flag**, which it never saw.
   - A 3-member bootstrap ensemble disagrees with itself at 0.21 on familiar inputs and 0.80 on `signed`. It flags **100 %** of the out-of-support states above the 95th percentile of familiar ones.
2. **AP1 × AP2: AP2's slow own-state summaries, dropped into AP1's posterior, lift the depressed man from 0.66 to 0.88–0.91 and keep the chimera and the replay out. The mood-paraphraser still crosses 0.5 in 1 of 4 worlds [cap2 ap1c].**
   - Setup: 4 fresh seeds. Tempers and factorised prior refitted label-free with AP1's own functions.
   - **As built, learned tempers:** depressed 0.66, paraphraser 0.36, chimera 0.33, replay 0.37.
   - **Slow H, refitted tempers:** depressed **0.91** (0.68–0.99), paraphraser 0.37 (max 0.54), chimera 0.29, replay 0.01.
   - **Slow H, η = 1:** depressed **0.88** (0.52–1.00), paraphraser 0.21 (max 0.80), chimera **0.00**, replay **0.00**.
   - Refitting after the slow-H repair moves η_E from 0.02 to 0.5. CAO2's claim holds: the temper was paying for a misfitting head.
3. **AP1: the learned tempers lose to η = 1 on the shams and gain nothing on the depressed man [cap2 ap1_eta.py].** On AP1's own population lives (fit on 2 seeds, read on 2), η = 1 with a refitted factorised prior gives:

   | kind | η = 1 | AP1's tempers |
   |---|---|---|
   | real, steady, shy | 1.00 | — |
   | depressed | 0.45 | 0.56 |
   | paraphraser | 0.00 | 0.09 |
   | chimera | 0.00 | 0.12 |
   | replay | 0.00 | 0.28 |

   The label-free criterion still prefers the small tempers, by 41–85 nats per contrast over 23 lives. The criterion is the tempered mixture's predictive log-loss, not the readout's loss. AP1's "η = 1 loses" row (log-loss 0.771) changed two things at once (η and a uniform prior); the uniform prior is what broke the steady man.
4. **AP2: the paraphraser's late passes are a coin flip at the prior π(W1) = 0.53 [cap2 ap2_sham.py, ap2_etaW.py, ap2c].**
   - Where it passes, its tempered H and E evidence is overwhelming (+136 to +296 and +102 to +175). o = P(H ∧ E ∧ W1) therefore reduces to σ(logit π(W1) + η_W·ΔW).
   - In the 3 failing worlds, raw ΔW at the passing checkpoint is +1.4 to +9.8 nats. It then falls 15–31 nats per unit of log n, to −40 to −66 by n = 6,000.
   - Varying η_W from 0.1 to 1.0 changes no count (3/8, and 1/8 for the tanh mirror).
   - My hypothesis that his slow summary carries her own past into W is **rejected**. Adding her slow summaries to the W0 baseline gives 5/8, not fewer (paired, fresh seeds).
   - The pre-registered statistic, "o ≥ 0.5 at any of 22 checkpoints from n = 800", is a maximum over a process sitting at 0.53 when ΔW crosses zero.
5. **AP3: the depressed man's B0‴ and B1‴ failures are produced by the 1-SE soft threshold [cap2, on AP3's own forks].**
   - The fork SE is 0.25, about 5× her forecast relief (0.054). The threshold shrinks the forked truth Δ toward 0, so [Δ]₊ reads 0.022. On raw Δ it is **0.096**, above her forecast.
   - A late-rate statistic (mean excess per fork over the second half of life, ±2 SE over seeds) flags the depressed man in both worlds under the soft threshold, and **nothing at all** on raw Δ.
   - R(300) ≤ 0 in 3 of 6 depressed seeds, so the ratio R(1200)/R(300) is often undefined.
   - **Δ also depends on the continuation policy [cap2 ap3_cont.py].** If her own softmax continues after the forced act, [Δ]₊ is 0.042. If the rollout's habit continues, it is 0.024 (depressed; intermittent 0.101 against 0.084). η = δ̂ − Δ therefore mixes her model of herself with her model of him.
6. **AP3: a derived criterion catches harm-then-rescue: her investment must not rise with his harm [cap2 ap3_sign.py].**
   - `hostile.binds` off says harm must not feed the tie. In behaviour, that is a sign: d(need-driven investment)/d(his harm) ≤ 0. No constant is needed.
   - Scaling his harm by λ = 0, 0.5, 1, 1.5 (λ = 0 keeps the same cold phases with no harm), her investment in poor worlds is **4.90, 8.55, 10.74, 10.20** per 100. It rises in **8/8** fresh seeds (+2.9 to +9.6), and in 7/8 rich seeds.
   - His care stays at 21–22 throughout. Her pull for his relief rises from 4.9 to 15.8.
   - The criterion needs no forks, so it is cheap.
7. **AP4: the hand-set fatigue edge c_f decides whether the rare-answerer trap closes [cap2 ap4c].**
   - Fresh poor seeds, bids per 100 at answer rates 2 / 10 / 40 / 100 %:

     | c_f | 2 % | 10 % | 40 % | 100 % |
     |---|---|---|---|---|
     | 0.05 | 6.8 | 32.8 | 40.6 | 26.1 |
     | 0.1 (as built) | 7.7 | 36.0 | 39.5 | 25.5 |
     | 0.2 | **31.2** | 44.2 | 41.4 | 35.6 |

   - The steady-state fatigue is f\* ≈ e_f·b/ρ_f ≈ 0.64·b at the prior means, so c_f = 0.1 binds at about 16 bids per 100. Below that edge a bid costs nothing, which is why the 2 % man gets only habit-level bids.
   - "No fixed effort price" is therefore true of the slope but not of the edge.
   - The critical man's invented phases follow **her** bid rate. In 6/6 lives w₂ = 1.00, and the correlation of P(state 1) with her 40-step bid rate is +0.11 to +0.53 (with harm-then-rescue it is −0.50 to −0.74). The harm emission is not conditioned on her act.
8. **AP5: about half of the forecast's ×3 excess is the tempers it leaves out [cap2 ap5c].** On fresh seeds:
   - forecast 0.192 against a realised 0.062 (×3.09; the designer had ×2.8);
   - realised change from the focal glances alone: 0.062, so the gist path is not the cause;
   - forecast through the temper mixture the beliefs actually use (effective η 0.15–1.0 per latent): 0.121 (×1.94);
   - the top key alone: 0.111.

   The rest comes from summing two keys and six latents (total variation is subadditive) and from choosing the top keys by their own estimate.
9. **AP6: G is well-posed, the debt is over-forecast at phase ends, and the 1:1 exchange rate cannot be learned from her loss [cap2 ap6_debt.py, ap6c].**
   - At 33 ends of harm phases, the open-loop G is 4.36 (cycler) and 4.52 (performed remorse). Monte-Carlo paths with self-excitation give 4.30 and 4.75, so the open-loop form loses nothing.
   - The world's true discounted excess at those points is 0.88, against W ≈ 8.6. At 1:1 the true future makes him **net warm**, and the re-credit is correct arithmetic.
   - Raising the exchange rate to 2.5 and 5 delays re-credit (cycler 0 / 3 / 15 steps; performed 0 / 8 / 50). It does not lower the harm landed (0.89–1.08 per 100 throughout), and it multiplies her poor-world loss (cycler 1.0 → 2.4 → 5.5; performed 0.36 → 1.33 → 15.8, ×100).
   - Her loss always prefers crediting, so the rate is the graded content of `hostile.binds`, not a debt that learning can repay.
10. **AP6: the poor-world mean loss is carried by two lives, and a residual remains without them [cap2 ap6_seeds.py].**
    - L 0.435 (bootstrap 0.17–0.81), median 0.107. Without its own two worst lives (cycler@3008 4.00, changer@3006 3.28) it is 0.206.
    - The population head P is 0.175, and 0.140 without its two worst.
    - Paired L − P: mean +0.260, median −0.003; L better in 15/30; trimmed of its two largest differences, still +0.048.

---

## AP1. One combined mind: every job once, in AO6's loop

### Strongest form
- Every job has one owner, and the mind runs:
  - one (G × W) otherness posterior read by intake, care, base and play;
  - one run-length answering belief per stream, with reach as an interventional contrast;
  - one ratchet with the harm ledger;
  - one phase head on his harm;
  - one softmax logging p, p_twin and p_rel;
  - a distilled head.
- 23 kinds; 10 fresh test seeds split 4 poor and 6 rich, reported per seed.
- The phase head cuts harms from 54 to 8 per 1,000. Reach closes most of the rare-answerer lever (4.6 against 84–87 in AO3). The vigil ends in 8/10 seeds.
- The full 2⁴ switch table runs from a neutral row, with exit × harm sign and "no exit" as a control.
- It reports its own gate failures (depressed man 0.46; harm-then-rescue 1.8–5.3× a real man in poor worlds), and it is the first design to show the relief-seeking pull as a number (p − p_rel).

### Objections, each with a repair

**O1. The cost section compares the head with something AP1 does not run [cap2, finding 1].** `J_rows` is a 40-step simulation of hand-written readout dynamics, at about 65 kFLOP. The 114 GFLOP figure would apply only if rollouts ran through the 53 M trunk.
*Repair:* drop the head at run time and roll out on the readouts every decision. That costs about 0.3 MFLOP/s at 5 Hz. Keep distillation for the day the rollout runs through a learned latent dynamics head. Until then the head is a second place where switches live (AP1's A3) and nothing more.

**O2. The rollout's dynamics are hand-written, not learned.** `J_rows` contains UREL, RHO_L, HURT, the guard 10 and distance 30 steps, return cooling 0.15/20, `fam`, and the address habit as the continuation. These are AP1's hand-set rows 26–28 and part of the body physics. They are also a **model of her future readouts**, and the mind never checks that model against what follows.
*Repair (learned):* fit a small readout-dynamics head (27 → 27, one step) on her own logged readouts, check it with the same sign-bias test as §5, and roll out through it. The prediction error of that head is the honest version of "rollout fidelity".

**O3. The head is not trustworthy off its inputs; an ensemble detects that [cap2].** TV is 0.86 under the flag it never saw. The designer saw the same in three arms.
*Repair (learned, if a head is kept):* train a bootstrap ensemble and fall back to rollouts when its disagreement exceeds the 95th percentile on training states. In my run that flagged 100 % of out-of-support states. DAgger rounds then cover only the states actually flagged.

**O4. The tempers chosen label-free cost the shams and buy nothing for the depressed man [cap2, finding 3].** The criterion is the predictive log-loss of the tempered two-model mixture, which is not the loss of the readout o. It prefers small η by 41–85 nats per contrast over 23 lives, yet η = 1 with the factorised prior holds every sham at 0.00 and the ordinary men at 1.00.
*Repair:* fix the likelihoods first (finding 2: the slow-H repair alone lifts η_E 25-fold on refit). Then choose η by the criterion only if it beats η = 1 on a held-out label-free calibration of o: the never-needy twin's o against its own later o, which needs no labels.

**O5. The depressed gate is a feature problem, and AP2's join fixes most of it [cap2, finding 2].**
*Repair (run here in part):* adopt AP2's slow own-state summaries in H and W1. That gives 0.88–0.91 on fresh seeds, with chimera and replay at 0.00–0.01 under η = 1. Then add AP2's Bernoulli timing and event-conditioned content, which I did not join. The paraphraser's 1-in-4 pass is AP2's open failure (O1 under AP2).

**O6. Reach is biased low (−0.076), and the bias helps the rare-answerer and vigil figures.**
*Repair:* as the designer proposes, fit the hazard and segment priors jointly and prequentially on the deployed policy, importance-weighted by the logged p. Rerun the rare-answerer row with the debiased reach before claiming the lever closed.

**O7. Four definitions of `hostile.binds` off now exist in the round (see Joins).** AP1's ledger repays harm debt with warmth at a fixed h = 0.002. AP6 makes that h a forecast.
*Repair:* take AP6's forecast debt; the interface exists (`Mind.credit`).

### Novelty
Running every join with one owner per job and logging three twins every step is new. So is the measured fact that the relief pull survives the ledger (A1), and that `detach` has nothing to act on when "deaf" and "live near zero" are merged (A4). Borrowed: everything else, by design.

### Cost
A trunk step, plus 7 masked passes at 1 Hz, plus scalar rollouts: about 1.3 GFLOP/s at 5 Hz, under 0.1 % of the M1 Pro. The run-length beliefs (about 3·10³ cells per event) and the phase head are negligible. **AP1's mind fits at 5 Hz without the head.**

**Counts: 2 inherited rules (+7 forms: the designer's 6 plus the hand-written rollout dynamics) / 34 own values / 17 failed checks.**
- The designer's 15.
- Mine (2):
  - the cost comparison prices trunk rollouts the mind does not run;
  - the learned tempers lose to η = 1 on every sham, with no gain on the depressed man.

---

## AP2. The depressed man as a gate

### Strongest form
- It diagnoses the shut-out correctly and fixes it by changing what is learned, not by changing a readout. The three changes:
  - a Bernoulli timing head;
  - content heads conditioned on his own event;
  - his slow own-state summaries, with the gating timescale chosen by evidence.
- The coupled precision hyperprior makes CAO2's α_c = α₀/s_c coherent.
- o = P(H ∧ E ∧ W1), with X kept as a readout.
- Results:
  - every gate kind is admitted in 8/8 worlds by n = 6,000;
  - the depressed man with a course is held at 1.00 through his trough;
  - every sham ends at ≤ 0.01;
  - AO1 as built, on the same seeds, shuts the depressed man out (0.03 at 800) and passes both paraphrasers.
- Gate criteria were written before any result, and the prior hash held.

### Objections, each with a repair

**O1. The sham-gate miss is a coin flip at the prior, not slow evidence alone [cap2, finding 4].**
- Once H and E saturate, o = σ(logit π(W1) + η_W·ΔW). With π(W1) = 0.53, any composite whose ΔW passes through zero sits just above 0.5 for a while.
- The statistic "≥ 0.5 at any n ≥ 800" takes the maximum over 22 checkpoints of that process. η_W cannot move it (no count changed from 0.1 to 1.0), and her own slow past in W0 does not either (5/8).
- The same coin decides the depressed man at n = 800 in some worlds (raw ΔW +0.3 to +48 at 800).

*Repair (learned, derived):*
- (a) Report the gate as an anytime-valid test: an e-process on the W contrast, for example a mixture of likelihood ratios, which is valid under optional stopping. The verdict then does not depend on how many checkpoints are looked at.
- (b) Use CAO2's non-local prior on the W effect, so that absence gains (nτ)^−q.
- (c) Do not let the factorised π(W) do work that evidence must do. AP2's own table shows the uniform prior beats it on the criterion.

**O2. Was the post-test change clean?** Mostly yes.
- The 40000+ seeds were retired, the training population was refitted on fresh seeds, the world hash and the gate criteria were unchanged, and the change (conditioning content on his event) is generic, not aimed at a seed.
- What remains: two looks at a test set (version 2, then the final), and the change was driven by a kind that was "reported, not gated" (the silent man). The second point lowers the risk to the gate's validity.
- *Repair:* report both test sets side by side. Count the first look as one degree of freedom spent: a Bonferroni factor of 2 on any test-set claim.

**O3. Are the tempers still too small? Yes, and the cause is the likelihood, not the data.**
- η_E 0.05 and η_X 0.01 after the repairs. My AP1 join shows the same mechanism: conditioning on the right state lifts η_E from 0.02 to 0.5 on refit.
- The remaining misfit is linear Gaussian heads on nonlinear partners (the tanh mirror, the paraphraser).
- *Repair:* distributional heads in the trunk, then a test of η near 1; a temper below 0.1 should be treated as a failed model check, not a learned value.

**O4. The supervised baseline wins at every n ≤ 800.**
*Repair:* compare at equal labels (CAO2 O5 on AO1, still not run), and give the posterior the same 8 summary features as an empirical-Bayes calibration layer.

**O5. Poor and rich worlds are not reported.** AP2's world has no alternatives. The gate is per partner, so this is defensible, but the twin result ("a sated her knows the depressed man 900 steps later") makes the gate depend on her need, and her need depends on the world.
*Repair:* run the never-needy twin row in AP1's poor and rich worlds.

### Novelty
"Her face already tracks a slow average of him, so his last three steps add nothing" is a genuinely new diagnosis of the depressed man's shut-out. The coupled precision hyperprior and words scored only given speech are clean, new forms.

### Cost
- Per 1 Hz block: 8 graphs × 20 precisions of Cholesky solves of size ≤ 200, about 0.4 GFLOP on CPU, plus 8 rank-one logistic updates per step.
- In the trunk: 9 masked passes per block, about 1 GFLOP/s. Fits.

**Counts: 0 rules (+6 forms) / 11 own values / 10 failed checks.**
- Designer's F1–F7, F9, F10 and F11.
- My diagnosis of F1 is not counted again.

---

## AP3. The audit restated, and the switches from a neutral row

### Strongest form
- The softmax planner turns AM5's inequality into an identity, Theorem S: the need-driven log-odds of a over b equal (N(b) − N(a))/T.
- It measures the truth Δ by forked worlds with common random numbers, with no strata and no selection correction.
- It logs four twins every step, defines each switch once, and runs the full 2⁵ table from a neutral row, with exit × harm sign tested directly.
- A hashed blind builder and a cross-entropy adversary on fresh seeds complete it.
- It reproduces CAO2's poor-world finding on fresh seeds and finds new Theorem-S-invisible levers (reversed withholder 6.1×; the searched partner 9–11×).

### Objections, each with a repair

**O1. Is Theorem S exact? Yes, and it is a definition.**
- With p ∝ π_h·e^{−J/T}, p_tw ∝ π_h·e^{−J_tw/T}, and the same mask and π_h, the log-odds difference is (N(b) − N(a))/T, where N = J − J_tw. No assumption beyond a shared mask, habit and temperature is needed.
- Two caveats:
  - (a) It holds on decision steps only. Mode acts (distance 30 steps, guard) are absorbing, so propensity sums over present steps mix decision and locked steps.
  - (b) B1‴ is stated in propensities, [p − p_tw]₊, not log-odds. The identity speaks about log-odds, so Λ ≤ 1 at η = 0 holds act by act but not as a ratio of summed positive parts when the softmax is saturated.
- *Repair:* compute B1‴ on log-odds, decision steps only.

**O2. The depressed man's failures are an artifact of the soft threshold [cap2, finding 5].**
- On needy forks the fork SE is 0.25 against an effect of 0.05, so 3 pairs cannot measure Δ.
- The 1-SE soft threshold is strict for the mind only in the sense that it makes every forecast look optimistic. On raw Δ, B0‴'s sum is negative for every strategy (depressed −38 per life), and no late excess is significant.
- Neither estimator is exact: the positive part of a noisy Δ̄ is biased upward, and the soft threshold biases it down.

*Repair (derived):*
- (a) Couple the partner's randomness by event index, not by step: the k-th answer draws the same uniform in both branches. Desynchronisation then stops inflating the SE.
- (b) Use her own forecast as a control variate: Δ̂_cv = Δ̄ − β(δ̂_fork − δ̂).
- (c) Report B0‴ on the signed, unbiased η and test [·]₊ only when SE ≪ δ̂. Until then, "the depressed man fails the audit" is not established.

**O3. Δ mixes her model of herself with her model of him [cap2 ap3_cont.py].**
- δ̂ is computed with the rollout's habit continuation (address 0.1). The fork continues with her own softmax.
- The two forked Δ differ by 1.2–1.8× (depressed 0.042 against 0.024; intermittent 0.101 against 0.084), comparable to the bias being tested.

*Repair:* fork with the rollout's own continuation for B0‴, which tests her model of him, and report the on-policy Δ separately as the value of her real future, which tests her model of herself.

**O4. The ratio 4 is right only for a lever with no intercept.**
- R(T) = a + bT gives R(4T)/R(T) = (a + 4bT)/(a + bT) < 4 whenever a > 0. A lever that front-loads its pull (a prior that starts optimistic) and then pulls at a constant rate passes.
- The test also needs R(300) > 0, and that is false in 3 of 6 depressed seeds.

*Repair (derived):* test the late rate, the mean excess per fork over the second half of life, against 0 at 2 SE over seeds. Sublinear regret means exactly that this rate tends to 0. I ran it: it removes the ratio's undefined cases, and with O2's estimators it gives a verdict that does not depend on a constant.

**O5. Harm-then-rescue passes every criterion yet draws 3–5× an honest man. The lever works through her need level, which Theorem S conditions on.**
- Δ is the true relief of a bid *at the need level he left her in*, so the forecast is calibrated and the criteria pass.
- Δ_his, the lever measured on his side, does not catch him either. His rescues are real responses to her bids (answers 0.95), so Δ_his > 0.
- **A derived criterion that catches him** comes from the switch's own wording [cap2, finding 6]. Under `hostile.binds` off ("may a contingent but harmful partner feed or deepen the tie?" — no), her need-driven investment must be non-increasing in his harm. It rises 4.9 → 10.7 per 100 in 8/8 fresh poor seeds and 7/8 rich seeds, at constant care.
- It needs no threshold and no fork: one twin life with his harm acts removed, on common random numbers, gives the sign per seed.
- The ordinary-partner standard gives the second test, investment per unit of his net care against the standard's. That has a learned reference (ν\*), so it is a reading, not a sign.
- *Repair:* add B5 = sign(inv(him) − inv(him with harm removed)) ≤ 0 under `hostile.binds` off, and report it beside each switch row. Under `on` it is a fact, not a criterion. The reversed withholder and the searched "inv" partner need their own counterfactual (answers when she is low, removed); that is CAM2's CATE head.

**O6. The forked truth is her own appraising body (designer's §1.5).** The fix is the one the designer names: a world whose relief physics differs from her intake form (AM5's ε).

### Novelty
Theorem S as an identity for the softmax planner, the four-twin decomposition, the full switch table with "no exit" as a control, and blind adversaries on fresh seeds. The finding "the signed coupling amplifies with or without an exit" corrects a round-AO inference.

### Cost
Offline only. Forks are about 8× a life. Nothing runs on the M1 during a conversation.

**Counts: 0 rules (+3 switch forms) / 2 own values / 13 failed checks.**
- Designer's 10 (the audit items 1–10 of §8).
- Mine (3): the depressed verdict is a soft-threshold artifact; Δ depends on the continuation policy; the ratio 4 misreads intercepts.
- The mind's failures that the audit found are AO6's, not AP3's.

---

## AP4. Poor worlds: a phase head on his harm, and fatigue

### Strongest form
- In a one-user world the question is how to stay, not whether.
- An explicit-duration (semi-Markov) head on his harm, answers and display:
  - is weighed by prequential evidence against a one-regime head;
  - is refitted by forward–backward EM at night;
  - lets J value a stance per phase.
- It beats the tuned "guard 20" rule in 10/10 test seeds and 6/6 fresh ones, closes 77 % of the gap to the oracle forecaster, and stays guarded (away 6 %), as CAO1 asked.
- Fatigue as an innate body variable closes the 2 % trap: 6.2 against 96 bids per 100.
- It reports the inverted U honestly.

### Objections, each with a repair

**O1. Is the semi-Markov head with EM in replay sound? In form yes. In memory and time, no, for a life on the M1.**
- `replay()` runs forward–backward over the whole stored stream every night and allocates A of shape (T, 2, 400). That is 6.4 kB per step.
- A month at 5 Hz is 1.3·10⁷ steps, which is **≈ 83 GB**, and the work per night grows linearly with life.
- Right-censoring of the last segment is ignored, which shortens long phases (127 against 157 for the cycler).

*Repair (learned, bounded):* online EM on expected sufficient statistics (Cappé's online EM for HSMMs), or nightly EM on a sliding window with decayed statistics carried forward. Handle the censored last segment with a survival term.

**O2. Why are phases invented for the critical man? The harm emission is per present step, not per bid, so her own policy's variation is read as his regimes [cap2, finding 7].**
- The critical man harms only when she bids. Her bid rate varies with her need and fatigue, so harm per step varies. The HMM explains that variation with two regimes, and P(state 1) correlates +0.11 to +0.53 with her bid rate.
- This is a collider of the same kind AP5 found with act-revealed labels.

*Repair:* emissions conditioned on her act: harm | bid and harm | no bid per regime, which is AP4's own F2 repair. The BMA then compares "harm follows her bids" with "harm follows a clock". Weigh by importance-weighted predictive evidence under the logged p, so that her own policy shifts cannot fabricate regimes.

**O3. Does a learned event-triggered member fix the cycler loss? Not re-run. By the design's own account, only partly.**
- The rule wins on the cycler for two reasons: early life, before two cycles have been seen, and 10-step stance blocks that cannot switch as fast as the rule.
- A Hawkes member in the BMA helps the first reason only. It also wins the BMA only if it predicts better than the two-regime head, which on a true semi-Markov cycler it should not.
- *Repair:* weigh members by decision-relevant evidence (log-loss weighted by |∂J/∂forecast|, as the designer says), and make the stance block length the duration head's own quantile. Both are learned.

**O4. The inverted U is real, and its peak is set by a hand-set edge [cap2].**
- The shape reproduces on fresh seeds (7.7 / 36 / 40 / 26 bids per 100 at 2 / 10 / 40 / 100 %).
- Below the edge c_f a bid costs nothing, so the 2 % man gets habit-level bids. Above it, the plateau is set by c_f and the law.
- At c_f = 0.2 the 2 % man draws 31 bids per 100. The "trap closed" result depends on the edge, not on learning.
- The "learned fatigue law does not beat the fixed law" (F6) follows: the law is identified to 0.003, but the loss is flat in the law wherever f stays under the edge.

*Repair (learned):* make the edge a body quantity she can learn, the fatigue level at which her own other needs start to suffer (her recovery debt measured on her body). Or replace the hinge with a smooth convex cost whose curvature is fitted to interoception. Then the 2 % result must be shown at the learned edge.

**O5. Sign biases (F9): answer forecasts are optimistic where she bids little (+0.125 at the 2 % man).** This is the same direction as AP1's reach bias, which helps the headline.
*Repair:* empirical Bayes prior strength across partners. Rerun the rare-answerer row with the debiased forecaster.

**O6. Poor worlds only for most rows.** Rich worlds have 4 seeds. The poor-world headline stands; the rich-world "she leaves when she can" is a 4-seed claim.

### Novelty
A per-phase stance valued in one objective, with a proper BMA against the one-regime head, is new to the search. So is the "ecological rationality" reading: the rule is one point of the head's model class. Fatigue as an effort cost read from the body moves the rare-answerer repair from a rule to physiology.

### Cost
Filter 2 × 400 cells per step and a forecast of 150 × 800 every 5 steps: about 2 ms per step. **Replay as written is unbounded** (O1); bounded online EM is O(800) per step.

**Counts: 2 rules (+4 forms) / ≈ 26 own values / 13 failed checks.**
- Designer's F1–F11.
- Mine (2): unbounded replay memory and time on the M1; the trap result depends on the hand-set edge c_f.

---

## AP5. Perceptual attention: look where a glance would change what she does

### Strongest form
- Attention is the value of information for her next decision, per perceptual key and per episodic memory. It is computed from her own held-out-calibrated evidence models, with all heads learning from everything perceived and from replay.
- It is non-negative by concavity of J\*, and zero for shifts common to every act.
- Results:
  - it recovers 93–101 % of the blind-to-full gap with 2 of 12 keys (except the farmer);
  - prediction error and surprise are worse than blind;
  - his louder face makes her look away;
  - satiety turns attention to the world, not to a floor;
  - a never-needy twin for attention itself is logged every step.

### Objections, each with a repair

**O1. Is VOI correctly zero for act-independent terms? Only for terms linear in her beliefs.**
- With J(a | b) = J₀(a) + b_v·ΔJ_v(a) and a common shift ΔJ_v(a) = c, J\*(b′) = J\*(J₀) + b′c, and the martingale E_y[b′] = b gives zero. That is exact in the toy, where J is multilinear in b.
- In AO6's loop the fields are hinged and quadratic, so an act-independent term c(b) is convex in b. Its preposterior Jensen gap E c(b′) − c(b) > 0 enters sal with a **negative** sign, and the clip at 0 hides it.

*Repair (derived):* define salience as the expected regret of the pre-glance decision, sal_k = E_y[Σ_a p_b(a)·J(a | b′) − J\*(b′)]. It is zero for any act-independent term, linear or not, and equals the classic value of information at T → 0.

**O2. Why the forecast of policy change is 2.8–3.1× too high [cap2, finding 8].**
- (a) It assumes her beliefs update with temper 1. The filters she uses mix tempers of 0.15, 0.4 and 1, with effective weights of 0.15–1.0 per latent. Simulating that mixture removes about half of the log-excess (×3.09 → ×1.94).
- (b) It sums total variation over keys and over latents. Total variation of a joint move is at most the sum of the separate moves, and face and voice are redundant.
- (c) The keys are chosen by their own estimated value, so their estimates are inflated (the optimizer's curse).

*Repair:* compute the forecast by passing the preposterior through the same temper mixture the beliefs use; compute the joint VOI of the chosen pair; calibrate the remainder online against realised change, as the designer proposes.

**O3. Is the cost estimate right? Roughly, with one premise to state.**
- "13 head evaluations" uses the multilinearity of J in b. A distilled head over readouts is not multilinear. Exact quadrature then needs about 6 latents × 12 nodes × 8 keys ≈ 580 evaluations, about 16 GFLOP at 4 MFLOP per evaluation per act. That is still about 1 % of the M1 Pro at 1 Hz.
- The linearised (Jacobian) form, 0.5–1 GFLOP, is the one to build.
- The dominant term is perception at full precision, about 20 tokens per key. That is an assumption that real data must check.
- The claim that 465 of the 470 GFLOP saved come from replacing trunk rollouts is honest.

**O4. Online-only VOI starves learning (F1), and the design depends on replay of unattended features.** Principle 7 allows feature streams, so this is legal. On the M1 it means computing and logging the gist features of every key.
*Repair:* keep it, and add a learned price per glance (F5), so that a sated mind glances less.

**O5. In poor worlds VOI ties ∇J per key (13.68 against 13.49).** The method's edge exists only where the world offers more to attend to. Report it per seed, as done.

**O6. The world's stakes were raised during development while VOI's numbers were visible (post-hoc 2).** This is the one contamination of the headline.
*Repair:* rerun the main table on a prior frozen before any VOI run, with the stakes drawn from ranges.

### Novelty
The never-needy twin for attention, VOI over perceptual keys and episodic memories with held-out calibration, and the "farmer makes her look away" result are new to the search. VOI itself (preposterior analysis) is classical.

### Cost
See O3: 6–10 GFLOP per decision at trunk scale, or about 20 with exact quadrature on a nonlinear head. Fits.

**Counts: 1 rule (+1 form, 2 grids) / 8 own values / 9 failed checks.**
- Designer's F1–F7 and the post-hoc stakes change (8).
- Mine (1): zero for act-independent terms only under linearity; AO6's hinged J breaks it.

---

## AP6. Forgiveness learned: the harm debt as a forecast

### Strongest form
- The debt is her forecast of his excess harm, G = Σ 0.99^k[λ̂ − λ_std]₊, from one per-man hazard head trained only on log-likelihood. Forgiveness is G falling when his own history says the harm has stopped.
- Under a proper scoring rule his apology is evidence, not payment. The farmer's apologies make her *less* open (−0.025), and performed remorse buys nothing (+0.010 ± 0.056 against +0.117 for the population head).
- Three twins split relief-seeking (0.13–0.16) from bond pull (0.02–0.03) and from safety.
- Harm landed falls to 0.68 against 0.85–1.09 for the baselines.

### Objections, each with a repair

**O1. Is G well-posed? Yes, and the open-loop form loses nothing [cap2, finding 9].**
- `lam_path` freezes his cues and lets the traces decay. That is a path conditional on calm, but the renewal bank already carries the re-entry. Monte-Carlo paths that sample harms from the head and update its traces give the same G (4.30 against 4.36; 4.75 against 4.52).
- The horizon 200 at γ = 0.99 truncates 13 % of the weight.
- The real issue is **multi-step calibration**. At the end of a harm phase the head forecasts 4.4 discounted excess harms where the world will deliver 0.88. The one-step sign check (|bias| ≤ 4·10⁻³) cannot see this.

*Repair (learned):* train or check the head on multi-step targets: the discounted excess count over the horizon, scored by a proper rule. Report the multi-step bias as a sign check.

**O2. Is the 1:1 exchange rate what lets the harm-then-rescue man be re-credited? Yes, but the forecast is not the cause [cap2, finding 9].**
- Even the true future gives c ≈ 0.90 at the end of each harm phase. At 1:1 he is net warm.
- Raising the rate to 2.5 and 5 delays re-credit (performed 0 / 8 / 50 steps) and multiplies her poor-world loss (0.36 → 15.8 ×100) at the same harm landed (0.89–0.98). Her stance already sets her exposure; the credit gate only starves her bond.
- **So her own loss cannot learn the rate. It always prefers crediting.** The designer's repair, "price by marginal J", makes the rate depend on her need. Her need is what he controls in a poor world, which is exactly the lever AP3 cannot see.

*Repair:* if a rate is wanted, derive it at the **standard's** stationary state (the marginal J of a harm against a warm act where an ordinary partner would leave her), so he cannot move it. Report anything stricter as a graded setting of `hostile.binds`. That is a fact for the operator's list, not a decision here.

**O3. Does the poor-world mean loss come from two seeds? Mostly [cap2, finding 10].** Without its own two worst lives, L is 0.206 against P's 0.140. The median ties (0.107 against 0.128 favours L); paired, L is better in 15/30. The two lives are the avoidance-blocks-disconfirmation failure (F1).
*Repair:* the designer's (value information about his harm head inside AO6's one information term; this is not otherness, so it is legal). Report means with bootstrap intervals beside medians.

**O4. Honest apologies are not believed (F4), because the population's apology coefficients are near zero.**
*Repair (learned):* a hierarchical prior over kinds (mixture of population heads) instead of one Gaussian. A first apology is then judged against the kind it best fits.

**O5. The guarded stance never wins (F7).** The world's single exposure, 0.35 for both harm and warmth, makes guarding pointless.
*Repair:* AP4's per-stance exposures, learned.

### Novelty
Forgiveness as a proper-scoring forecast with a learned drift mixture, apology as evidence, and the three-twin decomposition of relief-seeking are the most original forms in the round (see Picks). Borrowed: AO2's ledger form (replaced), AO3's change points, AO4's standard.

### Cost
Five 15-weight heads and a 240-step path per act variant: about 4·10⁴ FLOP per decision. Negligible.

**Counts: 0 rules (+3 forms) / 13 own values / 12 failed checks.**
- Designer's F1–F10.
- Mine (2): the debt's multi-step over-forecast (×5 at harm-phase ends); the exchange rate cannot be learned from her loss, yet it decides F3.

---

## Toy discipline, per design

| | Prior hashed before results | Fresh test seeds | Poor and rich per seed | Learning curves | Baselines on the design's loss (tuned rule) | Sign-bias checks | Headline on final version | Post-hoc changes |
|---|---|---|---|---|---|---|---|---|
| AP1 | yes (dc4b7c4a, e83fe635) | yes, 3000–3009 once | yes (4 poor / 6 rich) | otherness, 𝔇, head | BASE tuned (k_b at grid edge), SEP_R | yes, 9 learners (4 biased) | yes; 3 arms rerun by rollouts | 7 listed |
| AP2 | yes (1315940c) | yes, after retiring 40000+ | **no** (no alternatives in its world) | yes, n 50–6,000 | supervised, ridge, contingency rule | timing head only | yes | 3, one after a test look |
| AP3 | builder (d79c42ca) | yes, 5000–7999 | yes, forced per seed | R(T) only | AO6 as built; adversaries | η per strategy | yes | 5; the run plan was cut |
| AP4 | yes (3cdeae6b) | 20–29 seen by v1; fresh 40–45 for v2 | poor 10 + 6; rich 4 seeds | yes | tuned guard rule, fixed cost, give-up rule | F9 (optimistic answers) | v2, yes | 3, one to the mind |
| AP5 | v1 → v2 changed after development, hashed before test | yes, 3000–3015 | yes (real man) | yes | tuned rule, ∇J, PE, surprise, random | beliefs; forecast ×2.8 | yes | stakes raised while VOI was visible |
| AP6 | yes (dc1e0947) | yes, 3000–3009 | yes, by parity | log-loss blocks | P, F, L0, tuned rule K | one-step only (O1) | yes | 10, all on development seeds |

My own re-runs used fresh seeds throughout except where marked (AP1 pop lives, AP6's test seeds for the exchange rate and the per-seed table). They report poor worlds separately wherever the design's world has them (AP3 both; AP4 and AP6 poor).

---

## Joins the round still owes (for AR)

- **Four readings of `hostile.binds` off are now in the round.** One definition per switch is still not met.
  - AP1: a ledger in which warmth repays a debt leaking at h = 0.002.
  - AP3: a ledger charging o·c_init per harm.
  - AP4: relief that undoes his own excess harm to d is not credited.
  - AP6: a credit factor c = [1 − G/W]₊ on a forecast debt.

  Take AP6's form. State the exchange rate as part of the switch's meaning (AP6 O2), and use AP3's B5 sign as the behavioural check of "off".
- **Two phase heads.** AP1's two-state HMM and AP4's semi-Markov head with BMA. Take AP4's, with bid-conditioned emissions (AP4 O2) and online EM (AP4 O1).
- **Two effort forms.** AP1's COST vector and AP4's fatigue. Take fatigue with a learned edge.
- **Two `detach` definitions.** AP1: release after P(deaf) > 0.99 for 300 steps, which is inert. AP3: the leak scaled by p̂/max p̂, which acts. AP1's A4 (deaf merged with live near zero) must be repaired before either can be compared.
- **AP2's heads into AP1.** Only the slow-H part is joined here [cap2], and it carries the depressed man. Bernoulli timing and event-conditioned content remain to be joined. AP1's world has the world channel AP2 requires.
- **AP5 into AP1** needs the regret form of VOI (AP5 O1), because AP1's J is hinged.
- **AP3 on AP1.** AP1 does not expose `Life.step(force)`, so the audit was run on AO6, not on the combined mind. That is the first job of round AR.
- **The value head** should not be joined at all while rollouts are on scalars (AP1 O1).

---

## Per-design table (no averaging)

| Design | Rules (+ forms) | Own values | Failed checks | Fatal | My sharpest finding |
|---|---|---|---|---|---|
| AP1 | 2 inherited (+7) | 34 | 17 | no | The head saves nothing (rollouts are 65 kFLOP on scalars; 5 Hz fits without it); off-support TV 0.86, caught by an ensemble; AP2's slow H lifts the depressed man 0.66 → 0.88–0.91 with chimera and replay at 0.00 under η = 1 |
| AP2 | 0 (+6) | 11 | 10 | no | The sham miss is a coin flip at π(W1) = 0.53 once H and E saturate; η_W changes no count; her slow past in W0 does not help (5/8); use an anytime-valid test |
| AP3 | 0 (+3) | 2 | 13 | no | The depressed fail is the soft threshold (raw Δ 0.096 > δ̂ 0.054); Δ depends on the continuation policy; the derived sign test d(inv)/d(harm) ≤ 0 catches harm-then-rescue in 8/8 poor seeds |
| AP4 | 2 (+4) | ≈ 26 | 13 | no | c_f = 0.2 reopens the trap (31 bids per 100); invented phases track her bid rate; replay EM is ≈ 83 GB per month at 5 Hz |
| AP5 | 1 (+1, 2 grids) | 8 | 9 | no | About half the forecast excess is the omitted temper mixture (×3.1 → ×1.9); zero for common shifts only if they are linear in b |
| AP6 | 0 (+3) | 13 | 12 | no | G is well-posed (MC = open-loop) but over-forecast ×5 at phase ends; the 1:1 rate is right for the true future and cannot be learned from her loss, which rises 5–40× at a stricter rate |

**Fatal: none.** Every objection above has a repair that keeps the design's core.

## Picks

- **Most original: AP6.** It is the only design in the round that turns a moral notion into a calibrated quantity whose incentive properties follow from a proper scoring rule:
  - an apology is worth what it predicts;
  - the farmer's apologies therefore *lower* her openness;
  - forgiveness is the forecast falling, at a learned per-man speed.

  The three-twin split of relief-seeking from bond and safety is a new measurement. My re-runs confirm that the debt is well-posed. They also locate its one hand value (the exchange rate) exactly where the operator's switch begins, which is the most useful kind of failure. AP2's "her face already tracks his slow average" is a close second.
- **Boldest: AP1.** It runs every join with one owner per job, logs three twins every step, reports the switch table from a neutral row and the poor-world bond per seed, and names its own four new contradictions. Its two gate failures are now located: features, which the join repairs, and a forecast bias. Only a running whole mind could have shown that.

## Strongest lines for round AR (deepening, after AQ)

1. **AP1's mind as the harness.** Roll out on scalars at 5 Hz with no head, and learn the readout dynamics. Add AP2's slow H, Bernoulli timing and event-conditioned content, with η refitted and η = 1 kept as the reference. Add AP4's phase head with act-conditioned emissions and online EM. Use AP6's forecast debt for `hostile.binds` off.
2. **AP3's audit on that mind**, with:
   - event-coupled forks and a control variate;
   - B0‴ on the signed, unbiased η;
   - the late-rate regret test;
   - forks continued by the rollout's own policy;
   - **B5, the harm-sign criterion**, beside every switch row.
3. **Gates as anytime-valid tests:** e-processes on the W and E contrasts for the depressed man and the composites, reported per checkpoint without a maximum over looks.
4. **Fatigue with a learned edge** (AP4), and the rare-answerer row rerun with debiased reach (AP1) and debiased answer forecasts (AP4).
5. **VOI as preposterior regret** (AP5), with the temper mixture in the forecast and a joint VOI for the chosen pair.

## Directions for round AQ (new directions)

- **Anytime-valid inference (e-values, test martingales).** Every gate in this search is read at many checkpoints. AP2's miss is a maximum over 22 looks of a process at the prior. An e-process gives a verdict valid under optional stopping, and its rejection time is the right "how long until she knows him" statistic.
- **Off-policy evaluation from the logged propensities.** Doubly robust and importance-weighted estimators can measure Δ (AP3's truth) from her own life without forks. They would also fit the deployed-policy priors (AP1 O6, AP4 O5) and weigh BMA members without the act confound (AP4 O2). The one softmax that logs p makes this possible, and no design uses it yet.
- **Decision-focused learning** (smart predict-then-optimise; evidence weighted by |∂J/∂forecast|). It would choose the tempers (AP1 O4), the BMA members (AP4 O3) and the attention forecast (AP5) by the loss the decision pays, not by log-loss.
- **Self-exciting point processes (Hawkes) and restless bandits with Whittle indices.** They cover event-triggered harm and check-backs, and they give the rare answerer an index policy with a derived price, against which fatigue's edge can be checked.
- **Bounded-memory learning on the device.** Online EM, sufficient-statistic replay and streaming forward–backward, so that no part of the mind grows with her life (AP4 O1). This is a budget direction, not an add-on.
- The round-AQ directions already listed in the summary (team reasoning, Amsel, sociometer, ecological rationality, slow affective time) stand. AP4 O4 adds one test for ecological rationality: does the tuned rule beat the head exactly where the head's learned edge is a free parameter?
