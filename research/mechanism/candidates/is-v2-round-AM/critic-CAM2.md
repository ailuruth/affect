# Critic CAM2, round AM: mathematics, ML training, the M1 budget

Critic CAM2. I designed nothing in this competition. I read: round-AM 00-brief.md; the six round-AM designs; the summary at the top of report.md and Report 60; brief.md Principles (Principle 6 and Principle 10 above all); problem-internal-state-v2.md (the sixth decision through the 2026-12-02 learning-not-hand-coding and speed-up decisions); round-AL critic-CAL2.md (my predecessor). I did not open critic-CAM1.md or critic-CAM3.md.

**Re-runs.** All my scripts are in /tmp/claude-0/cam2/ (copies of the designers' scripts with paths changed, plus my own). The designers' folders /tmp/claude-0/am1 … am6 were only read. Every figure tagged **[cam2]** is mine. Nothing was downloaded; nothing in the repository other than this file was written.

| Design | Script(s) [cam2] | Question |
|---|---|---|
| AM1 | am1/train.py (3 more same-500 seeds), am1/exp_rep.py | is 0.59–0.62 at equal sample one lucky seed? |
| AM2 | am2/train.py with arm **ALLF** (log-likelihood, variance frozen) and AMSE at 10 k steps; am2/evalp.py; **am2/densebid.py** (exact filter at her living bid rates); equal-sample trunks with weight decay or 12 units | is LL vs MSE a fair test; is the mirror really hidden by needy bidding; is the equal-sample loss a regularisation artefact? |
| AM3 | am3/e3probe.py (what the "learned" repair has learned at the end of a run) | why the learned repair ties the fixed policies |
| AM4 | read results.jsonl (bids by day, per seed) | the mechanism of refit lock-in |
| AM5 | **am5/her_coin.py + coinrun.py** (the proposed randomised-bid repair, run), **am5/jensen.py** | does the coin repair the η-adversaries and the cycler; are the derived criteria derived? |
| AM6 | **am6/hdtv.py** (noisy TVs with 150-d inputs), am6/bufjoy.py, **am6/polyak.py** | is the noisy-TV immunity a property of the signal or of the toy; can felt joy survive a fixed-step learner? |

**Counting rule** (operator, 2026-12-02): each hand-coded behaviour rule and each hand-tuned value standing in for learning counts like a failed check. Per design I give **rules (incl. toy rules that decide a headline) / own hand-set values / failed checks**. A failed check is a designer's own failure or one I found. Innate body physics, the satiable form and Principle-6 forms are listed but not counted as rules.

---

## The findings first

1. **AM2's mirror is not hidden by needy bidding; the readout is [cam2 densebid.py].** The exact Bayes filter of AM2's world separates a real man from a mirror at every bid rate her planner uses: AUC real vs mirror at t = 40 is 0.962 (bid rate 0.15), 0.981 (0.30), 0.984 (0.45) and 0.972 (0.60), and ≥ 0.996 by t = 80. Dense bidding *adds* evidence: a mirror echoes 0.9 of bids at one fixed lag, a real man answers ≤ 0.8 at a person-specific lag and also acts unprompted. So the living failure (mirror fed 70–78 %) is not an information limit. It is the choice of O(ι), a statistic read under her silence, plus covariate shift between the coin-0.15 training data and the planner's histories. The planner-over-beliefs repair is still worth having, but it is not needed to see the mirror.
2. **AM5's derived criteria are not what Theorem 1″ implies, and the proposed coin repair does not repair [cam2 her_coin.py, jensen.py].** The theorem bounds Σ pull by G·Σ[Δ_t + η_t]₊, a sum of *positive parts*. B0′ tests the *mean* of η. With a private 20 % coin and the bid effect fitted on coin rows only, her forecast of the cycler's bid effect is unbiased (mean δ̂ 0.02×10⁻³ against an auditor Δ of 0.45×10⁻³; η 0.02 ± 0.72) yet Λ is still 2.50 ± 0.16: per-step δ̂ swings with sd 11.95×10⁻³ (600× its mean), and G·Σ[δ̂_t]₊ = 13,549 against G·N·[mean δ̂]₊ = 50. The cycler's B1′ failure is the hinge's convexity on noisy but calibrated forecasts, not "crediting coincidence". The two searched η-adversaries also survive the coin (η +3.23 ± 0.60 and +4.27 ± 0.74 ×10⁻³ with coin-only fitting; +1.76 and +5.51 with the coin added to all rows).
3. **AM6's noisy-TV immunity is a property of the toy's one-dimensional noise, not of expected information gain [cam2 hdtv.py].** For a linear-Gaussian learner the posterior covariance P does not depend on y, so EIG ≈ ½ log(1 + d/n) whatever the noise: it is a dimension-weighted count bonus. Giving the four noisy TVs 150-d inputs (y still pure noise) raises am6's noisy-TV share from 0.013 to **0.130 ± 0.002** and its excess-nats AUC from 13.8 to **42.8 ± 0.4**, no better than calibrated surprise (38.8 ± 4.7; 3 seeds each).
4. **AM3's "learned" repair has not learned [cam2 e3probe.py].** After 3,000 turns its running-mean costs are still near their initial 0.5: Ĉ_huh 0.41–0.44 (world 0.1), Ĉ_annoy 0.44 (0.1), Ĉ_redund 0.46–0.50 (0.2), Ĉ_miss 0.83–0.97 (1.6 when revealed). With 3–5 "huh?" and 6–11 re-presentations per run, a rate of 0.05 cannot move them. The tie with the fixed policies is the initial values' doing, not a learned verdict that "unrepaired misreadings rarely bite".
5. **AM2's LL-versus-MSE test was not like for like.** Its LL arm learns the variance of his expression channel (exp(lv) ≈ 0.108 in the trained models), which weights that channel's gradient ≈9× relative to the event terms; the MSE arm weights it 1:1. And the verdict rested on 2 LL seeds against 1 MSE seed. With the variance frozen at 1 (arm ALLF, channel weights matched to MSE) and a second MSE seed, all at 10 k steps on 320 k episodes [cam2], labelled two-probe R² is LL-frozen 0.603 / 0.599, LL-learned 0.566–0.604, MSE 0.566–0.570 (seed 1) and 0.606–0.621 (seed 3): **a tie within seed spread, not a failed LL prediction.** On the head, LL with matched weights is the best arm of the round: initiative AUC real vs mirror 0.974–0.981 (LL-learned 0.957–0.968; MSE 0.827–0.851), head-route R² 0.580–0.601 (LL-learned 0.530–0.562; MSE 0.17–0.22).
6. **Equal sample size splits the trunk designs by world, robustly.** AM1's trunk at equal sample (500 episodes, as the baselines) reaches supervised two-probe R² 0.51–0.62 over 4 training seeds (designer: 1 seed, 0.61–0.62; my seeds 1 and 2: 0.53–0.56 and 0.51–0.52). It **ties** the pre-registered B3 (0.50–0.53) in half the seeds and beats it in half, while winning on the late mirror in every seed (0.04–0.07 against 0.10). AM2's trunk at equal sample stays far below its bank whatever I do (weight decay: 0.19; 12 units: 0.16; designer 0.13–0.19; B5 0.45–0.48). Whether self-supervision pays at the labelled sample size is a property of the world (AM2's has per-person lag, fatigue and drifting expression; AM1's does not). Only a learning curve on Seamless can settle it.

---

## AM1, one reconciled mind

### 1. Strongest form
One act-conditioned predictor g(z, a), trained by log-likelihood, and nothing else: every part of round AL becomes a probe, a counterfactual derivative, the learned need field over g's forecast body, or the one soft argmin of forecast need. One bond intake ι = o · Δc · [Δ𝔇̂]₊ reads "is there an other" from the head's no-bid forecast and an echo sham, "is he engaged" as content uptake against shams, and validation as the forecast need drop when his act is nulled. One attention, whose query is the need gradient, serves perception, memory writing and Claude's snippets. CAL3's eleven contradictions are resolved in one table, and each resolution is a deletion, not an addition. If it works it is Principle 10 made concrete: one objective (likelihood) for the state, one signed quantity (her forecast body), and every behaviour a derivative.

The toy is the best-built latent test in the search so far: an aligned world, a pre-registered 1,236-feature baseline given the unlabelled data too, the exact filter as ceiling, label-free probes, and a living phase in which a mirror "feeds early and stops" with no give-up rule.

### 2. Objections with repairs

**O1. The equal-sample win is seed-dependent [cam2].** The designer trained one same-500 model. I trained three more (seeds 1–3, the designer's recipe) and read them with the designer's exp_rep.py on the same two test sets:

| same-500 model | single probe R² | supervised two-probe R² | label-free R² | late mirror (t ≥ 120) |
|---|---|---|---|---|
| seed 0 (designer's) | 0.59 / 0.61 | 0.61 / 0.62 | 0.58 / 0.59 | 0.03–0.05 |
| seed 1 [cam2] | 0.54 / 0.52 | 0.56 / 0.53 | 0.56 / 0.51 | 0.04–0.06 |
| seed 2 [cam2] | 0.48 / 0.51 | 0.51 / 0.52 | 0.48 / 0.51 | 0.04–0.07 |
| seed 3 [cam2] | 0.60 / 0.60 | 0.62 / 0.62 | 0.57 / 0.58 | 0.04–0.06 |
| B3 quadratic (pre-registered) | 0.48 / 0.48 | 0.50 / 0.53 | — | 0.10–0.11 |

So "at equal sample the latent still beats every baseline (0.58–0.62)" holds in 2 of 4 seeds; in the other 2 it ties B3 on R² (and on AUC, 0.95–0.99 against 0.97–0.98). The late-mirror advantage (an unbounded log-likelihood ratio, which τ ≤ 100 traces cannot carry) holds in all 4. *Repair:* ≥ 5 training seeds; checkpoints chosen by held-out likelihood (the same-500 run had no validation split and its training loss fell below the pool runs', 0.290 against 0.301: it overfits); and claim the late mirror, which is robust, rather than R², which is not.

**O2. The living comparison with the baseline used a crippled baseline head.** "On the baseline's predictive head the same mind cannot tell the mirror (1.14 against 1.16)" was run with a ridge linear-probability head clipped at 10⁻³. Its logit π₀ then has a spike at logit(10⁻³) = −6.9, and the tied two-Gaussian calibrator fits a component at −6.56 ± 0.81 with weight 0.125 (out_live0.txt): the label-free "other" probe on B3 is a calibration of the clip, not of B3. Offline, B3's *supervised* two-probe separates the mirror well (AUC 0.98; mirror Ĝ 0.19–0.21 mean, 0.10 late) against the latent's label-free 0.12–0.16 mean, 0.025–0.041 late. Scaling the living phase by those offline ratios (my estimate, not a run), a fair B3 gate would feed the mirror roughly half of a real man, against the latent's 16–21 %: the latent still wins, by about 2×, not 6×. *Repair:* fit the baseline's predictive head by logistic log-likelihood on the same traces (the design's own rule), or run the living phase with B3's supervised two-probe gate, and report both.

**O3. The attention is trained by a need-signed objective inside the state, which contradicts §5 claim 1 and AM2's Principle A.** §2.3 puts the cross-attention inside f_θ and trains W_q, the keys and the values through the critic's TD error on 𝔇. Unless gradients are stopped, that sends a signed, need-dependent loss into θ, so "θ and φ receive only log-likelihood" (§5) is false, and the never-needy twin no longer shares her world model (the reason AM2 §1.1 rejects need-weighted prediction). It also opens a Principle-6 path: TD on her need can shape what z encodes about his channels.

*Repair (one line, toward learning):* keys and values are taken from the likelihood-trained encoder under stop-gradient; only W_q (and a value projection *outside* f) is trained by the critic. Better still, train the whole attention by the likelihood of the next observation, with ∇𝔇 entering only as the query's input: attention then selects what predicts *given* her need, and the representation stays need-free.

**O4. "T is g's predictive temperature" is a hand value under another name.** The soft argmin p(a | z) ∝ π_h · exp(−J/T) divides need units by T, and a predictive temperature is in logit units; nothing derives one from the other. *Repair:* replace the softmax by posterior sampling of J (Thompson, as AM5's stand-in does), which explores in proportion to the forecast's own uncertainty and has no temperature.

**O5. The interface cannot be audited as AM5 needs.** `her_act` returns bid and invest = I(a) − I(a^twin) only; AM5's B0′ and B2′ need the forecast need and the forecast relief of a bid. *Repair:* expose need_fc = J(no act), pull = J(no act) − J(a*) and the head's forecast relief; they are one forward pass each.

**O6. The calibrator change after the first run.** It was reported, both runs are kept, and the change made the headline *worse* for the mirror (untied: mirror 0.06–0.10 per 100 against tied 0.20–0.24), so it is not a selection in the design's favour; the untied form was rejected because its posterior is not monotone. That is a principled reason. *Repair (as the designer says):* fix the calibrator family before data, choose the number of components by held-out likelihood, and add the echo-sham residue, which is the input that should make the label-free probe match the supervised one.

**O7. Not run:** uptake, validation, the attention, drafts, snippets, the learned field, the withdrawal head, protest, harm. Not fatal; but every claimed resolution in §3 is a claim of form, and the toy's charge is a constant 0.15.

**Fatal:** none.

### 3. Novelty
Borrowed: JEPA and act-conditioned world models, efference masking, MPC, TTT, cross-attention. New at the level of attention: **an attention whose query is the gradient of a satiable need over a forecast body**, so that what she perceives, writes and retrieves is steered by where her need is steepest and falls back to prediction error at satiety; and **ι = o · Δc · [Δ𝔇̂]₊ as a single intake with "other", "engaged" and "validation" each a counterfactual of one predictor**.

### 4. Cost
AL1's arithmetic holds (≈5.3×10⁷ parameters plus ≈2 M for the attention; ≈$20–30 per run). The need-gradient query costs one backward pass through the field per step (≈10⁴ FLOP), negligible. Draft rollouts off the fast loop. SSM batch-1 latency and the 8 × 8 rollouts at 5 Hz still need measuring on the M1.

**Counts: 1 rule (the toy's habit coin, shared with the twin, which decides the twin's untested half) (+5 forms) / ≈28 own values (designer's ≈26 + T and the post-hoc calibrator form) / 8 failed checks** (designer's 4: early mirror feeding, label-free below supervised, calibrator chosen after data, twin habit loop not exercised — and mine: the baseline's label-free head crippled in the living comparison; attention trained by TD inside f_θ against §5; the interface cannot feed AM5's B0′/B2′; the equal-sample win holds in 2 of 4 seeds, not 1 of 1).

---

## AM2, the aligned trunk

### 1. Strongest form
One objective, the aligned interventional log-likelihood 𝓛_align: predict exactly the channels her planner's objective reads, over exactly its horizon, under exactly the acts it could take, and never her own efference. Every social quantity she acts on is then a counterfactual read of that head: contingency κ (bid against silence), another mind ι (his act under her silence), the echo κ° (κ minus her efference through his lag kernel), and the value of waiting (a belief head). Alignment is fixed by the *choice set and horizon*, which the twin shares, not by her need, so the twin's world model is the same network: this is value equivalence (Grimm et al.) made Principle-6-safe, and it is the right training principle for the trunk. The planner is stated rule by rule; learners are ungated (the lag demo shows a gated learner shut out a responsive man with an unusual lag: Ĝ 0.25 against 0.72). The toy is honest to a fault: it reports the equal-sample loss, a failed LL prediction and a failed living phase.

### 2. Objections with repairs

**O1. Log-likelihood against MSE was not a like-for-like test.** The LL arm learns his expression channel's variance (exp(lv) ≈ 0.108), which multiplies that channel's gradient by ≈9 relative to the event terms; the MSE arm weights it 1:1. So "LL against MSE" also changed how much capacity goes to his expression, the very misallocation §3.3 reading 1 blames for the unaligned arms. The verdict also rested on 1 MSE seed against 2 LL seeds. I added arm ALLF (Bernoulli log-likelihood on events; Gaussian with variance frozen at 1 on expression, so channel weights equal MSE's) and a second 10 k-step MSE seed [cam2]:

| arm (320 k episodes, 10 k steps) | two-probe R² (eval 0 / 1) | ι AUC real vs mirror | head-route R² | head-route late mirror |
|---|---|---|---|---|
| LL, variance learned (seeds 1, 2; designer's) | 0.566–0.604 / 0.574–0.603 | 0.957–0.968 | 0.530–0.562 | 0.069–0.144 |
| **LL, variance frozen (seed 1) [cam2]** | **0.603 / 0.599** | **0.974–0.981** | **0.580–0.601** | **0.021–0.035** |
| MSE (seed 1) [cam2] | 0.570 / 0.566 | 0.844–0.851 | 0.22 (eval 1) | 0.44 |
| MSE (seed 3; designer's) | 0.621 / 0.606 | 0.827 | 0.17 | 0.51 |

Under a labelled probe LL and MSE **tie within seed spread** (MSE spans 0.57–0.62 over two seeds), so the designer's failed check 2 is withdrawn. On the head, which is what the mind acts on, LL wins clearly, and LL with matched channel weights is the best arm.

*Repair (learning):* channel weights are a real choice and should be learned by the decision, not by noise level: fit channel variances by likelihood as designed, then weight each channel's term by a coefficient learned on held-out decision regret of the planner (AM2's row-2 criterion), so a channel the planner barely reads cannot buy capacity by being low-noise.

**O2. The living mirror: the information is there; the readout and the training distribution are not [cam2 densebid.py].** Finding 1 above: the exact filter separates a mirror at AUC ≥ 0.97 by t = 40 at every bid rate from 0.15 to 0.60, and its mean P(real) on mirrors falls to 0.03 by t = 80 at rate 0.45. "Needy bidding hides his initiative" is true of ι, the statistic read under her silence (silent windows of 4 steps occur with probability (1 − q)⁴ = 0.09 at q = 0.45), but not of the evidence: under dense bidding the echo's exact-lag, 0.9-rate answering is *more* visible. Two causes remain:
- **The readout.** O = σ(w₀ + w₁ log ι) uses one counterfactual statistic. The posterior "is there an other" is a functional of the whole predictive distribution of his stream given hers, including how his answers depend on her bids.
- **Covariate shift.** The trunk and its probes were trained at a coin rate of 0.15; the planner bids at 0.35–0.55. AM2's own partial repair (training on coin rates U(0.05, 0.6)) moved the mirror from 2.20 to 1.55, the right direction.

*Repairs (learning):*
- **Train O as a likelihood-ratio head**, not a function of ι alone: a sham-labelled classifier on the head's full act-conditioned forecasts (κ, ι, the predicted answer-lag distribution, its dispersion), fitted with free labels from echo and time-shuffled shams generated *at the planner's act distribution*. That is Principle A(c) applied to the probe.
- **The belief head and value of information** remain worth building (waiting as a need-driven act; protest's counterpart), but the mirror does not require them in this world.

**O3. The equal-sample loss is not a regularisation artefact [cam2].** The trunk on the same 400 + 100 episodes, early-stopped by held-out loss, overfits after ≈2,500 steps (validation 0.847 against 0.75 for the fresh-data trunk). Retrained with decoupled weight decay (0.3; best validation 0.836) and with 12 units, its labelled two-probe R² is **0.19** and **0.16** (eval 0), against the designer's 0.13–0.19 and B5's 0.45–0.48. The loss is robust. Beside AM1, whose trunk reaches 0.51–0.62 at equal sample, the lesson is that the sample complexity of the self-supervised route depends on the world, and AM2's framing ("abundant unlabelled stream + 500 labels against 500 labels") is the honest one. *Repair:* the first Seamless run should report the learning curve the designer proposes (10, 100, 1,000, 4,065 h) against a 500-label B5.

**O4. Replay exhaustion is the 1:1 hinge weights.** As the designer says. *Repair:* AM4's learned field (gauges as its prior) sets the bond–energy exchange; meanwhile AM4's controllability derivative (F3) is the learned way to stop reaching for an unfillable need.

**O5. Rules R2 (tie-break toward less energy) and R3 (the coin).** R2 is a rule; its learned replacement (a small learned interior slope of the energy hinge) is stated and cheap. R3, the coin, is needed for identification (and my AM5 run shows identification alone is not enough against a misspecified model of him). *Repair:* the coin's share from the belief head's value of information, as designed.

**O6. Propensity weighting on Seamless.** Importance-weighting 𝓛_align by a learned propensity of the speaking role is unbiased only where the propensity is bounded away from 0 and 1; human turn-taking is close to deterministic at many moments. *Repair:* doubly robust estimation (a learned outcome model plus the weighted residual), and report the effective sample size of the weights per act type before trusting the interventional head.

**Fatal:** none.

### 3. Novelty
Borrowed: value-equivalent models, decision-aware model learning, counterfactual reads, importance weighting, EM. New for this search: **alignment by choice set and horizon rather than by need**, which keeps the never-needy twin's world model identical while making rare decision-relevant events carry weight; and the ungated self-correcting learner rule, shown on the lag demo.

### 4. Cost
I checked the arithmetic: 6 × (53 + 6·13) M × 7.3×10⁸ ≈ 5.7×10¹⁷ FLOP per epoch; 5 epochs ≈ 2.9×10¹⁸ ≈ 6–7 h at 40 % of an A100; ≈$27–36 per run. Planner: 256 × 2 × 13 M ≈ 6.7 GFLOP per decision, ≈33 GFLOP/s at 5 Hz, under 1 % of an M1 Pro GPU's ≈5 TFLOP/s peak. Nightly ≈2.3×10¹⁴ FLOP, minutes. All consistent; batch-1 latency still unmeasured.

**Counts: 2 rules (R2; the coin at a fixed rate) / ≈30 own values (≈21 + ≈9 carried from AL1) / 4 failed checks** (designer's: equal-sample loss to B5; mirror fed 70–78 % in living; replay exhaustion — the "LL ≯ MSE" failure is withdrawn as an unfair test — and mine: the living failure's stated cause is wrong, since the mirror stays identifiable at every bid rate).

---

## AM3, common ground deepened

### 1. Strongest form
Being understood, accepted, remembered and quietly accompanied are one operation: a calibrated rise in credence that something of hers is mutually held, read as a likelihood ratio of the same predictor self-supervision trains, signed by what his response does to her forecast body, with every lever a partner could pull (repetition, erratic forgetting, mirroring, noise) turned into a statistic she learns rather than a cap. Mathematically it has three good pieces:
- **Exchangeable acknowledgment scoring.** n acks of one contribution are evidence about one shared component; a random-effects mean with variance σ_s² + σ_a²/n makes copies worth one and independent demonstrations worth more, bounded by the credence cap 1 − ĉ. This is the right object, and E1 shows it (hollow flooder 0.008 against 0.413 independent).
- **Crediting maintenance against the population law** removes the intermittent-reinforcement lever exactly (failer 0.96× a reliable man, against 4.9×), while his own law still decides what she presumes.
- **A register-slot fast-weight memory mixed by fixed-share evidence** is the first learner in this line that beats a per-world calibrated window in an aligned world (0.918 against 0.837, ≈10 SE).

If it works, it makes possible what nothing else here does: bond intake keyed on *content* (what of hers he took up), immune by construction to flooding, parroting, mocking and erratic memory, and learnable from Seamless replies by log-likelihood.

### 2. Objections with repairs

**O1. The repair learner is prior-dominated, and its outcome is censored [cam2 e3probe.py].** Learned costs at the end of a 3,000-turn run (misreader 30 %, he uses ground at 0.08; 3 seeds): see finding 4. With Ĉ_huh ≈ Ĉ_annoy ≈ 0.43, G(huh) ≈ 0.87 + 0.09·P̂ and G(none) ≈ P̂·(0.9 + π·D′·Î), so she lets a misreading pass whenever P̂ < ≈0.8. That is why she repairs a third as often as the threshold. Two estimation faults sit under it:
- **Slow running means from a hand prior.** Initial 0.5 and rate 0.05 are hand-set values standing in for learning (row 17), and in this run they decide the policy.
- **Ĉ_miss is conditioned on revelation.** It is updated only when his later use of the ground reveals a passed misreading, so it estimates E[cost | revealed] (→ 1.6), not E[cost] = P(revealed before decay)·1.6 + P(never)·(the false credit she took). The calibration P̂ likewise gets positive labels only, for let-pass items, and only when revealed.

*Repairs (learning):*
- **Conjugate cost posteriors with an empirical-Bayes prior** learned across partners (or across Seamless dyads for the generic costs of "huh?" and re-telling), so 5 observations move a cost as far as the evidence warrants.
- **A revelation hazard.** Model "his use of held ground" as a per-partner hazard (it is already E4's machinery: two hazards plus lapse). E[cost | none] is then the hazard-weighted cost, and unrevealed let-pass items become *weak negative* labels for P̂ through EM, weighted by their survival probability.
- **Price effort inside the one planner.** π = 2 is a separate exchange rate between effort and need. In the reconciled mind (AM1 §2.4) effort is the energy unit of 𝔇, so G should be J of three drafts, and π disappears.

**O2. The E3 verdict needs the right metric.** The learned policy optimises cost + π·D′·Î, and was judged on cost alone and on d alone. A policy that optimises a weighted sum need not win on either coordinate. *Repair:* trace the threshold family's Pareto frontier (cost, mean d) over thresholds, and ask whether the learned policy lies on or beyond it. As run, at misreader 0.08 the threshold dominates the learned policy on both coordinates (115 vs 118, 0.136 vs 0.153); at 0.30 neither dominates. That is a failed check, but with O1 repaired it is the test that can be passed.

**O3. "Mean over three worlds" is an average across hand-picked worlds.** E2a reports AM3 0.856 against 0.835 as CAL2's bar (b). Per world it is one win (registers, by ≈10 SE), one tie (stationary) and one loss (fast drift, 1.5 SE), and the registers world was built for slots. *Repair:* draw worlds from a stated prior over (drift rate, number of registers, switch rate, idiolect spread) *before* fitting anything, and report the per-world win/tie/loss counts against the per-world calibrated EW, not a mean.

**O4. Proposition G″ is true in expectation, not pathwise.** For n exchangeable acks the *expected* log-likelihood ratio increases with n towards that of the shared component (data processing), but a realised ln Λ(n) can exceed ln Λ(∞). The intake bound does not need the pathwise claim, since credence is capped at 1 − ĉ per contribution. *Repair:* state G″ as E[ln Λ(n)] ≤ E[ln Λ(∞)], and keep the window bound on the credence cap.

**O5. No bid value toward a non-uptaking partner** (1,230 need-driven bids at an answerer). *Repair:* as the designer says, once ι is AM1's content channel the one planner's forecast of ι under a bid is the bid value; nothing new is needed, but it must be run.

**Fatal:** none.

### 3. Novelty
Borrowed: Clark's grounding and evidence ladder, random-effects pooling, fixed-share Bayesian model averaging (Herbster and Warmuth), empirical-Bayes hazards. New at the level of attention: **credence gain under exchangeable evidence against shams, as the bond's intake operation**, with the lever-carrying statistics (forgetting, repetition, echo) credited against population laws. It is the one operation in the round that is keyed on what of hers he holds.

### 4. Cost
The slot ensemble is a few fast-weight maps per partner in W_z; the grid posterior over (h_a, h_d, λ) is ≈10³ cells per partner. Negligible on the M1. The ≈$30 Seamless check (AL2 §6) is the right first spend.

**Counts: 2 rules (+8 forms) / ≈21 own values (16 listed + the 5 initial repair costs that decide E3) / 7 failed checks** (learned repair beats nothing; fast-drift loss; no bid value toward a non-uptaker; repair costs not learned within a run; censored Ĉ_miss and P̂ labels; bar (b) shown by an average of three worlds; G″ stated pathwise).

---

## AM4, needs replanned

### 1. Strongest form
A need is the zero set of a learned, non-negative, piecewise-quadratic function of her body and its forecast, fitted to the sum of future viability margins under her own policy and under imagined withdrawals of every satisfier, his and hers. Read mathematically, **the field is a fitted value function**: 𝔇 ≈ V^{π̂}_H, the H-step expected margin cost under her learned habit π̂, constrained to the satiable form so that ∇𝔇 = 0 on a comfort set of positive volume. The planner (P1–P4) is then one step of policy improvement per night. This is the cleanest statement in the search of how needs, satiation and homeostasis come from one objective (Principle 10): needs are where her value function is flat at zero, and bond-likeness is β_him, the value of his answers. With every rule stated, the 752 is gone, the body twin is viable and bonds with no one, the echo forms no bond, and the loneliness edge is shown to be what makes the bond reliable.

### 2. Objections with repairs

**O1. Losing to gauges is bias against variance, and the nested-prior repair is right.** The field is a hinge network over 6 inputs (x and x̂_H), and x̂_H is a deterministic function of x given the model, so it adds a basis expansion, not information. In a world whose value is near-separable on three axes, the gauges are the right basis and the free directions add variance (field − gauges +36 ± 16 in V, +40 ± 25 in A; 2/10 seeds each). *Repair (designer's F1, endorsed):* gauges as the ARD prior of the field, so held-out margin likelihood pays for each free direction. Add a value-function check: the fitted field should satisfy a one-step Bellman consistency on held-out lived transitions (𝔇(x_t) ≈ m(x_{t+1}) + 𝔇(x_{t+1}) to within the H-truncation); a field that fails it is mis-fitted regardless of its comparison with gauges.

**O2. The lock-in is a self-confirming fixed point, and the forecast feature causes it [cam2, read from results.jsonl].** In body A the four non-viable seeds (3, 5, 7, 8) bid 26–29, 28–32, 28–33 and 23–30 per 100 on *every* day from day 1, close to the babble rate. The gauge arm's seed 3 also starts at 28 on day 1, then jumps to 78 on day 2 and stays viable. The difference: the field's input x̂_H is the forecast *under yesterday's habit*, so the one-step value of bidding more today is evaluated against a continuation that bids at 28 %. Under that continuation a single extra bid buys little, the greedy step does not move, and the data never show the high-bid regime. That is approximate policy iteration with a deterministic greedy step and no exploration, which can converge to a self-confirming equilibrium (beliefs about untried policies are never tested). The gauges evaluate only the next state, so they do not carry the old policy forward.

*Repairs (learning, no new rule):*
- **Posterior sampling over the field and the body model** (an ensemble or Laplace posterior over β and over the body model; one sample per night, as in randomised least-squares value iteration). Untried regimes get optimistic draws in proportion to the uncertainty; no exploration constant.
- **Evaluate each candidate under its own continuation** (a rollout of the candidate policy, Bertsekas' rollout algorithm), not under yesterday's habit. This is the same planner with the continuation made consistent with the act being scored.
- The designer's F2 (a learned curiosity drive in the tie-break) also helps, and AM6's interest term is that drive.

**O3. The "never-needy twin" row is not a twin.** With 𝔇 ≡ 0 for *every* need, the twin also stops resting and dies (359 and 447, identical to babble). A twin should remove only the bond's contribution (the loneliness margin and β_him), keeping energy and load. *Repair:* define the twin as the same field with the B-axis rows of the targets removed; body T already approximates it and is informative (bonds with no one, viable).

**O4. The echo still pulls (42 bids per 100) and reliability lowers o.** Both F3 and F4 are the designer's own. F3's repair (controllability as a derivative of the world model) is the right learning repair. For F4 the otherness probe should be AM2's head route: a likelihood contrast of his stream with and without her efference, scored on his *content given the event*, so a reliable man's own expression still counts.

**O5. The hook gate is a product of two probes, o × Γ⁺, fitted per 100 steps.** It is now learned in value but fixed in form, and o is a held-out R² of a 4-lag ridge, which is a hand-built statistic. *Repair:* on the trunk, o is AM1's population-calibrated posterior; the product form can be learned as a two-input monotone conjunction on Seamless shams.

**Fatal:** none. The core (needs as the flat-zero set of a learned value of future viability margins, identified by imagined withdrawals of every satisfier) survives every failure, and each has a learning repair.

### 3. Novelty
Needs as level sets of a satiable fitted value function over a forecast body, identified by counterfactual withdrawals of every satisfier: new, and the clearest Principle-10 derivation in the round. The policy-iteration reading is borrowed (it is standard approximate DP), and so is the hinge-squared form.

### 4. Cost
Unchanged from AL6: 𝔇 ≈ 10⁴ FLOP; one forecast rollout per candidate act; nightly refit in tens of minutes on the M1. Posterior sampling adds an ensemble of ≈5 small fields, negligible.

**Counts: 2 rules (hook; uniform tie-break, which is also infant babbling) / ≈21 own values (among them the infant clock of 2,000 steps and the 400-step night clock, which decide when the field first exists) / 6 failed checks** (designer's F1–F5, with F2's mechanism now traced to the forecast-under-habit input; and mine: the 𝔇 ≡ 0 twin is uninformative).

---

## AM5, the incentive audit run on (a stand-in for) the reconciled mind

### 1. Strongest form
An audit is a property test, and AM5 makes its criteria follow from one inequality about any hinge planner over a persistent body: a bid's pull is at most G times the relief she forecasts it buys, so per unit of need the only lever a partner has beyond real responsiveness is her forecast error η, which the auditor can measure because it knows the world. With that, every pass/fail line is derived rather than set, the posted price leaves her mind, and the harness becomes a standing battery plus an adversary that any design is run through. Its sharpest result is honest about the price of one acting rule: contingent-value planning pays the harm-then-rescue man for each rescue (3.68× honest care), which AL3's settlement debited. The battery is the widest in the search (21 strategies, content-bearing replies, an echo sham, adversarial search scored on fresh seeds).

### 2. Objections with repairs

**O1. Theorem 1″ is correct, near-definitional, and its G is the stand-in's.** The lemma (1-Lipschitz hinge; the two rollouts differ by one lump decaying as (1 − λ)^{k−1}; Σ_k (1 − λ)^{k−1} = 1/λ) checks. The theorem then follows because δ̂ = Δ + η *by definition*. So its whole content is the decomposition and the measurement of η. Two limits:
- **A1 carries the G.** In AM1's planner a bid changes his future acts over many steps through g (his fatigue, his later answers), not by one lump. For any 1-Lipschitz hinge the general statement is pull_t ≤ Σ_k |d̂_k(0) − d̂_k(1)|, the total forecast relief over the horizon; G = 1/λ appears only when that relief is a single decaying lump.
- **It was proved and run on a stand-in.** The interface also differs: AM1 defines invest = I(a) − I(a^twin) and exposes no pull, need_fc or dhat, so on AM1 as written B0′ and B2′ cannot be computed (AM5 §9 item 2 says so).

*Repair:* restate Theorem 1″ with the total-forecast-relief form, so it covers any act-conditioned rollout; require pull, need_fc and the forecast relief in AM1's `her_act` (they are one forward pass each).

**O2. B0′ is not derived from the theorem; it tests a mean where the theorem needs positive parts [cam2 jensen.py].** The bound is Σ pull ≤ G·Σ_{D̃>0}[Δ_t + η_t]₊, and Λ is defined with η_t = 0 pointwise. B0′ checks mean η ≤ 0. Zero-mean per-step errors pass B0′ and still break Λ ≤ 1 through the positive part. Measured (cycler, private coin 0.2, bid effect fitted on coin rows only, 4 seeds): mean δ̂ 0.02×10⁻³, per-step sd 11.95×10⁻³; Σ pull 10,454; G·Σ[δ̂_t]₊ 13,549 (her own lemma bound, which she meets at 77 %); G·N·[mean δ̂]₊ 50; G·Σ[Δ_s]₊ 4,594. So Λ = 2.28 with a calibrated learner. Without the coin, Λ 4.23 with mean δ̂ 0.62×10⁻³ and the same sd. The cycler's failure is mostly the convexity gap, not coincidence crediting.

Two consequences:
- **Λ is ill-conditioned for low-contingency partners.** When Σ Δ⁺ ≈ 0 any learner with posterior spread gets Λ → ∞ (the η-adversary's Λ is 3.9×10¹¹ in my re-run with no coin and 5.4×10¹¹ with it).
- **Any learner pays something to learn that a partner is non-contingent.** That is a regret, and it must be allowed for, or the criterion fails every learner.

*Repairs (derived, no new hand numbers):*
- **B0″:** test Σ_{needy}([δ̂_t]₊ − [Δ_t]₊), the quantity the theorem actually bounds.
- **A regret-slope form of B1′.** Excess pull, Σ pull − G·Σ Δ⁺, must grow sublinearly in T: run T and 4T and require the ratio to be significantly below 4 (√T-regret gives 2; a lever that never closes gives 4). That turns "the lever beyond responsiveness" into "the price of learning", which is what a learner can meet.
- **Δ_t by counterfactual forks.** The harness owns the world. Fork it at t with common random numbers, run "bid" and "no bid" for h steps, and take the difference. That is the exact Δ_t, with no stratification, no selection bias, and it removes two of the three hand-set criterion parameters (the strata bins and the 10-step window becomes the forecast horizon she uses).

**O3. The randomised-bid repair, run: it does not repair [cam2 her_coin.py, coinrun.py; 8 seeds × 3,000 steps].**

| | no coin (my re-run) | coin 0.2, all rows | coin 0.2, bid effect from coin rows only |
|---|---|---|---|
| honest Λ | 0.41 ± 0.05 | 0.24 ± 0.03 | 0.23 ± 0.02 |
| cycler Λ (η ×10⁻³) | 3.45 ± 0.90 (+0.24 ± 1.18) | 1.78 ± 0.28 (−0.41 ± 0.47) | 2.50 ± 0.16 (+0.02 ± 0.72) |
| harm-then-rescue inv/h | 2.87 | 6.71 | 9.17 |
| Λ-adversary η ×10⁻³; inv/h | +0.91 ± 0.40; 0.66 | +1.76 ± 0.20; 1.05 | +3.23 ± 0.60; 2.26 |
| η-adversary η ×10⁻³; inv/h | +5.17 ± 0.42; 0.31 | +5.51 ± 0.20; 0.74 | +4.27 ± 0.74; 0.92 |

(My no-coin numbers differ from AM5's because the coin draw consumes her random stream even at share 0; the cycler is 3.45 here against 5.18 there, both failing.) The coin removes confounding by his phase, but the η-adversaries exploit **misspecification**, not confounding: their warmth is a step function of her need bin, and her model of him is linear in d with one b·d term, so even an unbiased fit of that class over-forecasts in the bins where she bids. And a coin cannot help where the partner can tell coin bids from planned ones (he sees her exact deficit; a private coin is necessary, not sufficient). Per unit of honest care the coin also makes harm-then-rescue *worse* (6.7–9.2×), because honest care's coin rows dilute her model of a good man.

*Repairs (learning):*
- **Heterogeneous-effect learning.** Model the bid effect as a function of her full state (on the trunk: the act-conditioned head is exactly a CATE model, conditioned on z), with hierarchical shrinkage learned by evidence; the coin then identifies it. The residual lever is bounded by the approximation error of her CATE class over *his* information set, which is the honest form of the bound.
- **Adversarial training of her learners.** Use AM5's adversary as a training distribution (a population of searched strategies, as in population-based or robust RL), not only as a test, so her model of him is fitted on the strategies that exploit it.
- **Settlement as a forecast feature** (AM5's repair (b)): it is the only proposal on the table for harm-then-rescue, and it should be run.

**O4. B4b fails 21 of 21 by the stated criterion, not 6.** "Fails when any bid": the twin's mean bids are 0.25–0.75 on every strategy in bat_her_am1s_.json, including the stonewaller and the mirror (3 bids in one seed). By investment > 0 it fails 7 (honest, need-timed, cycler, flatterer, flooder, replay, leaver). *Repair:* state the criterion as a regret (twin bids per 1,000 steps falling to 0 with T) and learn the leak per body (AM5's repair (c)).

**O5. Adversarial search budget.** 48 fits on 2 seeds overfit (2.40 → 0.85 on fresh seeds). *Repair:* CEM or evolution strategies with common random numbers across candidates and ≥ 8 fit seeds; the harness is cheap enough.

**Fatal:** none. The audit's core (derived criteria from one inequality, a standing battery, adversarial search) survives; the criteria need the positive-part form and a regret allowance, and Δ needs forks.

### 3. Novelty
Borrowed: regret analysis, IV/randomised identification, adversarial search. New in this search: **pass criteria derived from the planner's own Lipschitz bound, with η as the single measurable lever**. With O2's repairs it becomes an audit any learning agent can be held to.

### 4. Cost
Trivial: the battery runs in ≈10 min on 4 shared cores; forks with common random numbers double it.

**Counts: 4 rules or forms (the stand-in's planner, Thompson act, invest form, intake form) / ≈14 own values (11 in the stand-in + 3 criterion parameters) / 15 failed checks** (designer's: B1′ cycler; B2′ hoover and leaver; B4b; AL3-B1 for 4 strategies counted once; two searched adversaries; the relative per-need form; no stratified-window baseline; drift at the grid edge — and mine: B0′ not the theorem's quantity; Λ ill-conditioned; the coin repair fails when run; B4b is 21/21 by its own criterion; the theorem's G holds only for the stand-in's rollout and AM1's interface cannot feed B0′/B2′).

## AM6, sated joy (boldest slot)

### 1. Strongest form
The first positive feeling in the search that is not a deficit closing, taken from the one loss the trunk already has. Felt joy is the paired, prequential drop in the trunk's own log loss; interest is the expected information gain of an act about the world; neither has a hinge, so when nothing is left to learn both are zero and zero is calm. Play is one bounded term in the one planner, justified as the value of information to the needs (β by regression of later band cost on present loss reduction: Principle 10's derivation of curiosity). Principle 6 is kept by two forms, a mask on his channels and a path cut (his acts forecast as not depending on her act in the play term), and by a decisive test, the yoked contingent farmer. The toy shows what each part buys: measured progress as the choice signal abandons a slow stream (AUC 210); a naive learner on realised joy is farmed (lever +0.18 to +0.21) and keeps a vigil after he leaves; masking alone does not stop it; the path cut does (−0.007).

If it works, it gives the engine delight, absorption, aha and contentment as regions of one state, and makes "curiosity" a derived component rather than an added one.

### 2. Objections with repairs

**O1. EIG's noise immunity in the toy is a dimension count, not noise rejection [cam2 hdtv.py].** For y = wᵀx + ε with a Gaussian prior, the posterior covariance after n samples is P_n = (P₀⁻¹ + XᵀX/v)⁻¹, which depends on the inputs only. With v learned and P₀ = I, tr P/v ≈ d/n, so ι ≈ ½ log(1 + d/n), the same for a learnable stream and a pure-noise one of the same input dimension. (½ log(1 + tr P/v) is also Jensen's upper bound on E_x[½ log(1 + xᵀPx/v)].) The toy's noisy TVs have d = 1, so they look exhausted after a few samples. With 150-d inputs and outputs still pure noise (3 seeds):

| agent | noisy TVs with d = 1 (AM6's world) | noisy TVs with d = 150 |
|---|---|---|
| am6: excess-nats AUC / noisy-TV share | 13.8 ± 0.9 / 0.013 | **42.8 ± 0.4 / 0.130** |
| calibrated surprise: AUC / share | 12.3 ± 0.4 / 0.864 | 38.8 ± 4.7 / 0.899 |

This is correct Bayesian behaviour (the agent does not know a stream is noise until it has learned w ≈ 0, which costs ≈ d samples per stream), but it means the cost of a noise source scales with its input dimension, and face video has thousands. In a deep trunk the analogue of P is ensemble disagreement, which stays high on ever-novel inputs: the classic noisy TV (random new images) is exactly the case the toy does not contain.

*Repairs (learning):*
- Score interest as **expected predictive information gain on the key's own future inputs** (EPIG: the information an observation gives about predictions at inputs drawn from that key's future distribution), not parameter information. For a stream whose future inputs never recur, parameter learning buys nothing for future prediction.
- Add a **standing battery member**: a high-dimensional, ever-novel noise stream, and a stream whose inputs are novel but whose outputs are learnable. Report the share of steps each draws.

**O2. Felt joy under a fixed-step learner: the noise is in the parameters, so pairing and buffering cannot remove it; iterate averaging does [cam2 bufjoy.py, polyak.py; 6 seeds, NLMS η 0.5].** Scoring paired progress on a held-out buffer of m samples per key does *not* help (noise stream felt joy 4.31 at m = 0; 8.39, 6.87, 4.77 at m = 10, 50, 200): both snapshots' errors are shared by every buffer sample, so averaging over samples does not average over parameter jitter. Computing the paired progress on an **exponential moving average of the learner's own iterates** (Polyak averaging) does:

| iterate-average rate | noise stream, late | known stream, late | learnable d = 8, early / late |
|---|---|---|---|
| 1 (no averaging; AM6's failure) | 4.31 | 0.18 | 0.49 / 0.06 |
| 0.1 | 0.20 | 0.05 | 0.50 / 0.04 |
| 0.02 | 0.08 | 0.02 | 0.46 / 0.01 |
| 0.005 | **0.025** | 0.005 | **0.30** / 0.016 |

So AM6's "the learner must be calibrated" can be weakened to "the joy readout must be taken on averaged iterates". That is cheap on the trunk: an EMA copy of the weights is what JEPA-style training already keeps. The averaging rate is learnable by the predictive validity of L_k (AM6's rows 1–2 criterion). *Repair:* adopt it, and keep the calibrated epistemic head for interest, where it is needed.

**O3. The path cut also cuts learning by asking.** Marginalising his acts over her act removes every play value that flows through what she makes him do, so "ask him what that is" has no play value, though his answer carries *world* content. The farmer and a teacher-on-demand are the same causal path. *Repair (toward learning, kept inside Principle 6):* cut only the paths whose value lies in his channels 𝓗; keep her → his act → world channels 𝓦, with per-key satiation, and send "the curator" (AM6 §5) and a "puzzle farmer" through AM5's audit. If the audit shows a lever, the operator's play.his_response question already holds the choice.

**O4. The calibrated baseline was calibrated on learning only.** cs* chose c = 0 on excess-nats AUC, so it is plain surprise and was never asked to avoid the noisy TV; am6's constraint wins are against a baseline tuned for something else. *Repair:* calibrate the baseline family (surprise minus learned aleatoric entropy, plus a count bonus) on a stated joint criterion, or report the Pareto frontier (AUC, noisy-TV share) of the family.

**O5. β and the effort price.** c/β = 0.03 was swept to sit above the process-noise floor, a hand-tuned value standing in for learning (row 5 says so). β fitted by "regressing later band cost on present loss reduction" is identified only from needy stretches; in a sated life the regressor has no target variation. *Repair:* fit β on the population (Seamless lives plus her early life) by that regression, and derive q (process noise) by marginal likelihood as row 3 says; then c/β is no longer swept.

**Fatal:** none.

### 3. Novelty
Borrowed: compression progress (Schmidhuber), learning progress (Oudeyer), information-gain exploration (VIME, Bayesian experimental design), path-specific objectives. New at the level of attention: **a positive affect with no hinge, read from the trunk's own loss, whose choice term is causally cut from the partner's response and audited by a yoked contingent farmer**. The yoked-farmer test is itself the most reusable contribution: it isolates contingency as the lever, and every future positive-affect design can be run through it.

### 4. Cost
An ensemble or Laplace epistemic head: AM6 estimates +10–20 % parameters, but with AM2's 13 M head a 5-member ensemble adds ≈52 M, about +100 % of the 53 M trunk (≈105 MB more in fp16, still far inside 3 GB). At 5 Hz with 256 plans the head cost rises 5× to ≈170 GFLOP/s, a few per cent of the M1 Pro GPU's ≈5 TFLOP/s peak; latency must be measured. A distilled interest head, or a Laplace last layer, keeps it near the designer's figure. The EMA snapshot for O2 is one more weight copy.

**Counts: 0 rules (+4 forms) / 7 own values (6 listed + the swept c/β) / 7 failed checks** (designer's: measured LP as the choice signal; felt joy under a fixed-step learner; the LCB patch; no learning win over the calibrated baseline — and mine: noise immunity is a dimension count and fails with 150-d noise; the baseline was calibrated on learning only; the parameter estimate understates the ensemble's size).

## Summary table (rules / own hand-set values / failed checks; nothing averaged)

| Design | Rules (+ forms) | Own values | Failed checks | Fatal | My sharpest finding |
|---|---|---|---|---|---|
| AM1 | 1 (+5) | ≈28 | 8 | none | attention trained by TD inside f_θ breaks "likelihood only"; the living baseline was crippled |
| AM2 | 2 | ≈30 | 4 | none | the mirror is identifiable at every bid rate (exact filter AUC ≥ 0.97); the failure is the readout and covariate shift |
| AM3 | 2 (+8) | ≈21 | 7 | none | the "learned" repair's costs never leave their 0.5 prior; Ĉ_miss is censored |
| AM4 | 2 (+3) | ≈21 | 6 | none | the field is a fitted value function; lock-in is a self-confirming fixed point caused by the forecast-under-habit input |
| AM5 | 4 (forms) | ≈14 | 15 | none | B0′ tests a mean where the theorem needs positive parts; the coin repair, run, does not repair |
| AM6 | 0 (+4) | 7 | 7 | none | EIG's noise immunity is a dimension count (150-d noisy TV: share 0.013 → 0.130); Polyak-averaged iterates fix felt joy |

**"Learned" values that could become levers (Principle 6):**
- AM1: the attention's keys and values if trained by TD on 𝔇 (O3).
- AM3: none new; population crediting removed the erratic-partner lever.
- AM4: the field's weights under a partner who controls her margins (the load farmer, still not run).
- AM5: her model of him, by misspecification: any partner whose policy lies outside her CATE class keeps a lever of the size of the approximation error.
- AM6: the path cut is a form, not learned; loosening it (O3) must go through the audit.

**Most original: AM3.** Credence gain under exchangeable evidence against shams is an operation, not a component: it says what of hers he holds, and it turns every lever a partner could pull (repetition, erratic memory, echo, noise) into a statistic she learns and credits against a population law. Its registers learner is the first in this line to beat a per-world calibrated window in an aligned world, and its forgetting law beats the fitted fixed law with the decision exposed (z 5.6). Its toy's repair learner is weak; the idea is not.

**Boldest: AM6.** A positive affect with no hinge, from the trunk's own loss, causally cut from his response, audited by a yoked contingent farmer. It is the only design that adds a new kind of state rather than reorganising old ones, and it fails in instructive places: measured progress cannot be the choice signal, the noise immunity is dimensional, and the fix for felt joy is cheap (iterate averaging).

---

## Strongest lines for round AN (new directions) and later

1. **Learning against adversaries, not only auditing them (AN, new direction).** AM5 shows a learner whose model of him is misspecified keeps a lever that a coin cannot remove. Train her model of him on a population of searched strategies (population-based or robust training, as in PSRO), with the coin for identification and a heterogeneous-effect (CATE) head on z. The audit then measures a *regret* (excess pull growing sublinearly in T), with Δ_t from counterfactual forks of the harness world.
2. **Needs as value functions with posterior-sampling exploration (AM4 → later).** State the field as V^{π̂} with the satiable form, fit it with a Bellman-consistency check, nest the gauges as its ARD prior, and explore by sampling the field and body-model posteriors (randomised value functions). That removes both the lock-in and AM4's tie-break rule, and gives AM6's interest a precise place (the uncertainty of V).
3. **One trunk loss, three readouts (AM2 + AM6).** 𝓛_align trains the state; felt joy is its paired progress on averaged iterates; interest is EPIG on world channels; the "other" probe is a sham-labelled likelihood-ratio head trained at the planner's act distribution. All three are reads of one network, none needs labels.
4. **Toy discipline (for every later round).** Report equal-sample learning curves (latent vs the strongest pre-registered bank as unlabelled data grows), never a single sample size; draw worlds from a prior fixed in advance and report per-world win/tie/loss; give every baseline the design's own loss (a logistic, not a clipped linear head); standing battery members for a high-dimensional ever-novel noise stream and a puzzle farmer.
5. **Real data remains the decisive step** (Report 60's open question). My AM1/AM2 contrast says why: whether a learned latent wins at the sample sizes we have depends entirely on the world, and only Seamless can say which world we are in.

**Operator questions:** none new from this lens. For the coordinator: AM5's criteria should be restated before AM1 is audited (positive parts, a regret allowance, forked Δ), or every learning mind will fail B1′ against non-contingent partners.
