# Critic CAK2, round AK: mathematics, ML training and the M1 budget

Critic CAK2. I designed nothing in this competition, and I wrote this before opening critic-CAK1.md or critic-CAK3.md. Binding: round-AK 00-brief.md; problem-internal-state-v2.md (sixth decision; learning, not hand-coding; speed-up); brief.md Principles, Principle 6 first; the REPLACEMENT PROCEDURE of is-v2-round-A/00-critic-brief.md.

Every design gets the same four steps: strongest form, objections each with a repair toward learning, novelty, then cost. Hand-coded rules and hand-tuned values that stand in for learning are counted like failed checks. Nothing is averaged across designs or critics.

**Re-runs [cak2].** All re-runs are numpy, in /tmp/claude-0/cak2/ (ak1/ … ak6/), with absolute paths.
- For AK1–AK5 I copied the designer's toy, left its world and constants as they were, and added seeds, model retrains, baselines or diagnostics.
- AK6's scripts were not on disk (/tmp/claude-0/ak6/ was empty), so I wrote my own coupled-learner toy from §3 of the design.
- AK5's projection was checked with my own script (ak5/proj.py).

These are synthetic worlds. They test wiring and arithmetic, not people.

---

## Summary table

| Design | Fatal | Rules (incl. hand-structured forms) | Own hand-set values | Failed checks (designer's + mine) |
|---|---|---|---|---|
| AK1 one trunk | none | 4 + 1 form | ≈ 44 (+ toy C that decides the headline) | 8 |
| AK2 world model | none | 2 + 2 forms | ≈ 15 | 5 |
| AK3 incentive | none | 3 | ≈ 8 | 5 |
| AK4 common ground | none | 2 + 2 forms | ≈ 12 | 5 |
| AK5 theatre | none | 2 + 1 form (+1 toy disclosure rule) | ≈ 6 | 7 |
| AK6 coevolution | none | 2 forms + 1 unbounded habit loop | ≈ 12 | 5 |

**Picks.**
- **Most original: AK3.**
- **Boldest: AK2.** AK6 is a close second and holds the boldest slot.

---

## AK1. One trunk, with his regime as a learned latent

### 1. Strongest form
AK1 is the first trunk in which "he stopped", "he is low", "breadcrumbing" and "hoovering" are no longer states the design names. They are directions in a latent h, and h is trained only to predict his future acts.

One hinge-structured critic V_φ reads h. Its band cost dz sits outside the network, so ∂V/∂· = 0 whenever every forecast anchor stays in band. That makes Proposition 1′ hold for the learned object, not only for an ideal one. One act rule π ∝ p_ψ·exp(−G/T_a) replaces three withdrawal tests.

Fourteen contradictions are each settled by moving the quantity into a learned object, never by picking a parent's rule. Strongest new piece: the effect horizon is **derived** from the body's leak (H = 1/λ̂_d) instead of chosen. It is then refined by held-out fit. If it works, waiting, protest, giving up, keeping a low man and leaving a breadcrumber all fall out of one predictor plus one value function, with no gate, no regime count and no give-up rule. That is what CAJ3 asked for. To fill a gap: h's heads should be trained on event time (the semi-MDP the critic already uses), so A_H and P_H are comparable across lags.

### 2. Objections and repairs

**O1. The headline "learned latent needed" (8/8 against 1/8) does not survive retraining. It depends on one model instance and on a hand-set threshold.**

I retrained the 32-unit encoder and the linear readout with four new training seeds and ran 16 dyad seeds per model. I also ran the designer's own pickled model with 16 seeds.

| Model | MLP gives up on a stopped man (median steps) | Linear readout gives up (median) | Post-stop A_250 forecast, MLP / linear |
|---|---|---|---|
| designer's (m_x1) | 16/16 (180) | **5/16 (806)** | 0.060 / 0.135 |
| retrain 0 | 16/16 (0*) | 16/16 (106) | 0.040 / 0.062 |
| retrain 1 | 16/16 (311) | 14/16 (466) | 0.080 / 0.101 |
| retrain 2 | 8/16 (0*) | 15/16 (183) | 0.117 / 0.105 |
| retrain 3 | 16/16 (70) | 16/16 (620) | 0.053 / 0.078 |

\* A median of 0 means she was sated at the change. Then "gave up" is satisfied by a need term that was already zero, so the give-up metric does not measure protest in those runs.

- **Across retrains the linear readout gives up in 61/64 runs.** The designer's 1/8 (and my 5/16 on the same model) belongs to that model instance.
- **Mechanism:** give-up needs 8·D′·(A_250/0.5 − 0.15) < 0.01, that is A_250 < ≈ 0.075–0.08. Whether a readout's post-stop forecast lands below this hand-set line decides the row. The 0.15 is a calibration constant (row C in the toy list) tuned against one model.
- **What does replicate:** the linear readout holds a vigil 2–3× longer than the MLP (random breadcrumb 494–1,250 against 154–1,018 steps), and its held-out R² is lower in every retrain (A_250: 0.485–0.510 against 0.561–0.595).

Repair (learning):
- calibrate every readout on held-out completed stretches (isotonic, or a learned cost Ĉ) before comparing;
- learn the bid cost C from her energy anchor, as AJ1 row 17 already proposes, instead of fixing it at 0.15;
- report give-up only on runs needy at the change (D′ > 0 at step 1,500);
- then re-run the latent-against-linear contrast with ≥ 4 training seeds.

If the contrast survives calibration, it is the result CAJ3 wanted. If not, the representational claim rests only on the R² gap.

**O2. "The depressed man is kept" (withdrawn 0.08) varies 0.06–0.30 across retrains.**
- MLP: 0.069, 0.295, 0.062, 0.107, 0.075.
- Linear: 0.068–0.218.

The design's argument, that h reads his flat expression together with low-stretch dwell, is plausible. But in the toy it is not stable across training seeds.

Repair (learning): train h with a dwell-prediction head on completed stretches, as the design's own §1.2 asks. In the toy, add the "low stretch ends within 600 steps" target, so the recovery direction is supervised by prediction and not left to chance.

**O3. Hoover against seeker replicates in direction, not size.**
- Hoover 0.008–0.079 against seeker 0.33–0.64 (MLP).
- Linear readout: hoover 0.04–0.12 against seeker 0.45–0.66.

The separation comes mainly from the effect horizon, which works with either readout, and from the seeker answering her bids. The second is a property of the world, not of the mind. So this is evidence for the derived horizon, not for the latent.

Repair: the designer's own escrow (credit held and released as what follows is seen) also fixes the 18 % seeker cost.

**O4. The timed-breadcrumbing vigil of 1.21× is not systematic.** Timed against random, MLP: 0.96, 0.67, 0.75, 1.18, 1.04 across five models. That is good news for the design: no consistent lengthening. But the 1.21× should be reported as noise around 1, not as a residual to repair.

**O5. Principle 6 and the critic.** The hinge-outside-network argument is correct. I checked the contrast: a smooth 32-unit fit of a band cost has an in-band gradient up to 0.021, against exactly 0 for the hinge. So V_φ must keep dz outside the network in the build, and a test should assert ∂V/∂h = 0 on in-band forecasts.

Lever risk to check: **λ̂_d is learned from her own body logs, and it sets H, the window that decides what his acts are credited with.** λ̂_d is not a lever on his expressions, because it is fitted to her leak, not to his behaviour. Keep it out of any loss that contains intake.

**O6. Hand-set count.** About 44 numbers and 4 rules plus 1 form. Of these, 13 are numerical choices with no learner beyond "sweep". The toy constant C = 0.15 decides the headline (O1), so I count it as a value standing in for learning.

### 3. Novelty
- **New:** a derived effect horizon (H = 1/λ̂_d); and regimes as probes of a prediction-trained latent with a hinge critic over it.
- **Borrowed:** SSM bands, linear probes, the Shiryaev–Roberts mixture.

The whole is a reconciliation, not a new direction. That was its job.

### 4. Cost
- Training: ≈ 1 M added parameters; $36–90 a run as stated is plausible.
- M1: the critic at 10–30 ms per decision, off the frame loop, is plausible.
- Trainable on Seamless: h's heads, yes. Stops and breadcrumbers are rare there (row 20), so the probes need a population corpus or synthetic partners.

**Counts:** 4 rules + 1 form / ≈ 44 values / 8 failed checks.
- The designer's 6.
- O1: the latent claim does not replicate.
- O2: depressed withdrawal is unstable.

---

## AK2. The dyad world model: every named quantity is a probe or a derivative

### 1. Strongest form
One JEPA-style predictor of *the two of them*. Its target masks her own efference, so she never predicts herself. Every module of the lines becomes either:
- a **probe** of z (his smile, her load), or
- a **derivative of the predictor with respect to her own act**:
  - contingency κ = w·[g(z, a) − g(z, ∅)];
  - harm η likewise, on her load;
  - own initiative ω = w·g(z, ∅) − m.

The gate is a Jacobian. Giving up is that Jacobian decaying along a trajectory. Needs are hinges over body probes. Acting is planning in the latent. Principle 6 is kept by three checkable clauses:
1. the representation loss is unsigned in his channels;
2. the only signed objective is a hinge over her body;
3. any amortised critic is a sum of hinge heads.

To fill the gap the designer names: contingency should be a **distributional** quantity (the information his next move carries beyond her acts). That separates a mirror from a man, and it is the same derivative taken on a predictive distribution rather than a mean. If it works, this is the first design where the large learned state demonstrably does the gate's work. Every named variable becomes a probe that can be removed without changing behaviour.

### 2. Objections and repairs

**O1 (confirmed and strengthened): the learned gate separates real partners from photo, replay and absence, and a linear model with interactions does not.** I retrained the 2,032-parameter model over 10 seeds (designer: 3). I also added the fair linear baseline the design lacks: ridge on [window, a, a × window]. It is linear in its features but can express "my act matters in this context".

| κ, held-out mean | learned latent (10 seeds) | linear with a × window interactions |
|---|---|---|
| R warm | 0.443–0.522 | 0.338–0.362 |
| C cool | 0.235–0.303 | 0.351–0.361 |
| M mirror | 0.456–0.538 | 0.338–0.360 |
| H harmful | 0.079–0.385 | 0.443–0.463 |
| X stopper | 0.251–0.314 | 0.125–0.168 |
| S photo | −0.012 to +0.012 | 0.104–0.115 |
| P replay | +0.016 to +0.048 | **0.224–0.244** |
| A absent | −0.009 to +0.014 | ≈ 0 |

- The interaction model separates the photo partly (its constant voice gives it away) but **not the replay**, which it scores at 0.65× a cool man. The learned latent puts the replay at 0.03–0.10× a real man in every seed.
- His-smile probe R²: 0.87–0.97. k-means purity: 0.65–0.82.
- **This is the strongest replicated learned-beats-fixed result in round AK.**
- One weak seed: in seed 9 the harmful partner's κ fell to 0.08, so one harmful partner in ten would be under-fed by a contingency-only gate. That is a happier failure than the reverse.

**O2. Why the mirror is fed: by construction.** κ measures how much her act moves his forecast. A mirror maximises exactly that. ω failed (0.158 against 0.155) because a mean predictor cannot see that the mirror has no state of its own.

Repair (learning, as the designer says, made precise):
- Γ = clip(I(x^H_{t+1}; z^H_t | a_t, her past)/Ī, 0, 1). This is the predictive information his next move carries about a latent of his own, beyond her acts.
- Estimate it with a distributional predictor: a mixture-density or diffusion head on g. Take the variance of g's samples that her acts do not explain.
- It is zero for a mirror, a photo and a replay, and positive for a man with his own state.
- It is learnable on Seamless, because real listeners' backchannels carry their own state.

**O3. Why harm is not gated: wiring, not probe quality.** The design says the load probe "reads poorly". In my 10 seeds the held-out load-probe R² is **0.73–0.86**, so the probe reads well. η separates weakly (H 0.04–0.08 against R −0.004 to 0.045).

The real cause is in live.py. Intake is `raw·Γ` with raw = smile × presence, and harm enters **only the bid decision** (max(0, L + η − L_hi)), never intake. Even a perfect η would not stop the harmful man feeding her.

Repair (learning): one currency. Make the bond channel's intake gate the derivative of her **whole band cost** with respect to his act: ι = [−Δ_a ℓ(ẑ)]₊ with ℓ over all body probes, not his smile. Harm then nets out by the same Jacobian, with no added rule. This is AK3's settlement taken inside the world model.

**O4. "Intake equals the leak at every warmth level" is produced by the cap and the toy's baseline smile, not by the gate or the hinge.**
- Every present partner shows a baseline smile of 0.1 per step, which is twice the leak λ = 0.05. Even at warmth ×0.02 the fixed presence gate absorbs 4.97 per 100.
- With the leak raised so that the baseline cannot fill her:
  - λ = 0.15: intake rises with warmth, 5.3 → 7.3 → 11.1 per 100 at ×0.02/0.1/0.2, then is flat at 14.9–15.0 from ×0.4.
  - λ = 0.3: flat at 29.8 from ×0.8.
- So the hinge-need acting **does** keep intake fixed above satiation (Principle 6 holds), and below satiation warmth feeds the need, as it should.
- The toy's own table shows neither: its rows are all at the cap.

Repair: report the lever test at a leak the baseline cannot cover, and set the baseline smile below λ. Otherwise the twin and lever rows test the clip, not the mind.

**O5. No protest and no vigil.** This is the 6-step window. The repair the design states (learned SSM decay spectrum) is right. It should be shown with the SSM encoder in the toy before the design claims giving up as a trajectory.

**O6. Hand-coded parts.**
- Γ = clip(κ/κ̄, 0, 1) is a hand-structured form. Learn it as a monotone map fitted so that the twin lever is 0, as the design itself says.
- The bid rule "need-bid iff gain > c" is the planner's argmin with a hand-set cost c.
- The band edges are debts.

### 3. Novelty
- **New here:** "every module is a derivative of one predictor". The gate as the Jacobian of a self-supervised dyad predictor with an efference-masked target is genuinely new in this search.
- The efference-mask necessity, shown by a negative κ without it, is a real finding.
- **Borrowed:** JEPA, VICReg, TTT.

### 4. Cost
- Training on Seamless: 8–12 A100-h is plausible for a 50 M SSM at 25 Hz. Role-swapped pretraining is free data.
- Body probes need her life (not in Seamless).
- **M1:** the planner of 8 acts × 8 steps × 2 passes per 40 ms is the tight point. 2.6 GFLOP per step at 25 Hz is about 65 GFLOP/s sustained, near the edge for the M1 Pro GPU at batch 8 with MPS overheads.
- Repair: compute κ at 5 Hz, not 25 Hz (contingency changes slowly), or amortise κ with a small head distilled from the two-pass difference. Either brings it to < 2 ms.

**Counts:** 2 rules + 2 forms (Γ clip, efference mask) / ≈ 15 values / 5 failed checks.
- mirror;
- harm wiring;
- no vigil;
- replay search bids;
- the lever row tests the clip.

---

## AK3. Her as a mechanism: settlement, a posted price, reputation as a learned region

### 1. Strongest form
AK3 turns Principle 6 from a property checked against named strategies into an **incentive-compatibility theorem over every strategy of his, including adaptive ones that see her state.**
1. His acts are credited only by their settled counterfactual effect on her body.
2. Her person-directed investment is a fixed monotone function of her need times a lower confidence bound on a linear, unit-gain filter of settled effects.
3. Exploration comes from a budget he cannot renew.

Then investment is bounded by price × delivered care. Manufactured variance has a negative price, and cheap talk cannot enter the stake. Forgiveness becomes a trajectory through a reputation slot, slowed by dispersion, so it cannot be pumped.

To fill the gap: the slot's filter bank should be trained by a pinball loss on recurring people. The adversarial audit should become a standing test of the trunk, run nightly on imagined dyads, so every future change of the trunk is checked against the worst strategy found so far.

### 2. Objections and repairs

**O1. The theorem's statement has two errors. Its numbers are unaffected, but it should be restated.**
- **(a) Positive part and noise.** The proof uses E[R̂⁺_s] ≤ E[R_s]₊ + β from E[η_s | 𝓕] ≤ β. Both steps are wrong:
  - Jensen gives (E R)₊ ≤ E[R⁺], so the inequality runs the other way. A strategy that randomises each act between care and harm has E[R]₊ = 0 but E[R⁺] > 0.
  - Zero-mean noise has E[η⁺] = σ/√(2π) > 0, so E[η] ≤ β does not bound E[η⁺].
- **Correct form:** Σ E[R_s⁺] + Σ E[η_s⁺] (or + N_T·E|η|). A sharper form: since m is linear in R̂, Σ_t [m_t]₊ ≤ Σ_t (k ∗ R⁺)_t + Σ_t [(k ∗ η)_t]₊. The noise term then grows with time through the filter's averaging (≈ σ√(α/2)/√(2π) per step), not with his act count. So "noise farming" (many zero-effect acts) is not a lever. It is, however, the corrected theorem that shows this, not the stated one.
- **(b) "Exactly".** Clause (ii), "timed crumbs buy exactly what untimed crumbs of the same settled value buy", is only "at most the same bound". The realised vigil still depends on D′ at the crumb. In the toy, care itself is need-dependent (fill = 0.15·d), so timing raises the settled value r of a crumb.

**O2. My adversarial search, with need-timed care, scored on fresh seeds.** The designer's search fitted on 2 seeds and reported the maximum on those same seeds. That inflates by selection.

My search:
- 400 evaluations per run;
- 4 fit seeds, 3 search seeds;
- half the starting points from a need-timed family (warm only above a deficit bin);
- the winner re-scored on **16 fresh seeds**.

| Objective (ratio to honest) | fit seeds | fresh 16 seeds | bids/bound on fresh | max bids/bound anywhere |
|---|---|---|---|---|
| MI, AK3 as written (min(fast, slow)) | 1.93–2.39 | **1.84–2.01** | 0.059–0.079 | 0.471 (pure B_x, zero care) |
| vigil per care, as written | 1.44–1.51 | 1.46–1.48 | ≈ 0.098 | 0.471 |
| MI, slow mean only | 1.54–1.68 | **1.30–1.49** | 0.06–0.09 | 0.471 |
| his share of her intake | 1.73–1.85 | 1.73 | 0.002 | — |

- The worst need-normalised exchange index out of sample is **≈ 2.0×** (the designer's 2.67 and 4.04 are selection-inflated). The winning policies are need-timed: warm probability ≈ 0 below d = 0.25, moderate above.
- The share objective reaches 1.73× by **caring more everywhere**, with MI = 0, because she is sated and bids nothing from need. "Share of intake" is therefore not an incentive metric. A better carer should take a larger share. The brief's phrasing ("raise his expressions' share of her intake") is the wrong target, and AK3's investment-per-settled-care is the right one.

**O3. Does the 1.5–4× case violate the bound? No. It sits well within it.**
- Theorem 1 bounds Σ investment by (g/c)·D′_max·(care + prior) + B_x. On fresh seeds the adversaries reach 0.06–0.10 of it, and the honest carer ≈ 0.06.
- MI divides by *mean* need, while the bound uses *maximum* need. A strategy that concentrates care where D′ is high moves MI without moving the bound.
- So this is a mismatch between the theorem and the objective, not a broken theorem.

The pointwise version makes the lever explicit:

Σ_t D′_t [L_t]₊ ≤ Σ_s R̂⁺_s · (Σ_k k_k D′_{s+k}).

**Care is bought at the need that follows it.** A partner who delivers care just before her high-need stretches buys at that future need.

Repairs, toward learning:
- **(i) Slow-only reputation.** In my run, out of sample, it cuts MI to 1.30–1.49 and vigil per care to 0.79–1.04, at the cost of slower recognition of a change.
- **(ii) Read reputation with a learned lag Δ,** that is L_{t−Δ}, so fresh settlement cannot align with the moment of need. Fit Δ by the pinball loss. Not run.
- **(iii) Accept the remainder explicitly.** Investing more in someone who comes when she is low is a secure base. State the target as the pointwise bound and let the adversarial audit report the forward-need factor.

I would not use the designer's "settle absences against a population counterfactual" first. It credits him with what an imagined partner would have done, which is a value set by the population and steerable by nobody, but it makes reputation fall during his ordinary absences.

**O4. A3 (settlement accuracy) carries the whole theorem.** On Seamless the only settlement proxy is the listener's settling. Its β is unmeasured, and the design says so.

Repair: estimate β by the same content- and timing-shuffled sham that AK4 trains (the settled effect of shuffled acts should be 0). That gives a learned β with a confidence bound, and the theorem then carries it.

**O5. Learned against fixed: not shown (a failed brief requirement), and the slot is two EWMAs.** Repair (stated, cheap): fit the filter rates on Seamless recurring people by pinball loss and compare next-session settled-rate prediction against the fixed 50/600 windows.

**O6. Principle-6 check of the learned values.**
- The price g/c is learned from her own band cost with honest imagined partners.
- B_x must not depend on the current partner.
- z is fitted including the adversary.

None of these reads his expressions directly. But the risk is real: **if z is learned against her band cost, a partner population full of breadcrumbers will teach a large z, and a new honest partner will then start slowly.** That is the pessimism cost, made into a lever of the population. Keep z's training population fixed (Seamless plus the audit adversary), not her lived partners.

**O7. What it gives up.** Being sought by contingency (r^state) and EVSI toward a person. That is an operator-level change. A seeker who does nothing measurable is not credited.

### 3. Novelty
Most original in this round, from my lens.
- Principle 6 stated as incentive compatibility, with a proof over all his strategies.
- Variance with a negative price via a lower confidence bound (the opposite of the information-value lever every earlier design had).
- A standing adversarial audit.

Borrowed: posted prices, cheap talk, reputation in repeated play. The whole is new to the search, and it is the first design whose central claim can be falsified by search rather than by hand-picked partners.

### 4. Cost
- Training: < 2 A100-h beyond the trunk, except the PPO adversary (5–20 A100-h). Fine.
- M1: < 2 ms per second. Negligible.
- Seamless: the reputation cell has few recurring people (~40 sessions at the top). Most of its learning is in her life.

**Counts:** 3 rules / ≈ 8 values / 5 failed checks.
- the covariance gap;
- the theorem's misstatement (O1);
- learned-against-fixed not shown;
- the cell not built;
- PPO not run.

---

## AK4. Common ground: the rise in mutual credence is the bond's intake

### 1. Strongest form
The bond is fed by **being understood**, not by being answered. Intake is the positive rise of her credence that a meaning of hers is now mutually held. The credence comes from a likelihood ratio of a learned predictor of his next contribution, against a **content-shuffled sham with timing and prosody held**.

Satiation is per item and structural: a credence cannot exceed 1. Proposition G then bounds intake by the open ground, whatever he does.

His forgetting is learned from the outcomes of her own presumptions. Claude's drafts are chosen by audience design (presume, re-present, repair).

To fill a gap: Λ should be tempered (a learned η, as in AJ1's SafeBayes), which shrinks the 21 % flooding rate effect. The slot weight w_k should be AJ4's keep-value. If it works, it gives the bond a substrate that is content-dependent at the level of attention, which no other line has, and the content-shuffled sham is trainable on Seamless transcripts today.

### 2. Objections and repairs

**O1 (replicated). Merely answered against grounded.** With 24 seeds:
- grounder deficit 0.140 (sd 0.020), answerer 0.904 (sd 0.073);
- intake 22.4 against 1.9;
- mean credence 0.91 against 0.04.

The answerer is exactly the content-swapped partner: same timing, his own content. The learned predictor W (a 16×16 map learned only from grounded turns) is what separates them.

**O2. The learned forgetting rate is biased, and the fixed comparison was against strawmen.** 24 seeds:

| Her model of his forgetting | τ | cost (effort + failed presumptions) |
|---|---|---|
| learned | mean **184 ± 7** (median 174); true 150 | 32.4 ± 0.5 |
| fixed at the population prior 60 (its own start value, never updated) | 60 | **32.7 ± 0.6** |
| fixed at the true 150 (oracle) | 150 | 30.4 ± 0.5 |
| never forgets | ∞ | 39.3 ± 0.9 |
| forgets fast | 5 | 34.7 ± 0.8 |

- **The bias has a cause in the toy.** He forgets only at absence jumps. Her likelihood treats every elapsed clock unit, including ordinary turns, as forgetting time, so τ is pushed upward.
- **The learned law does not beat a fixed prior.** Against the fixed population prior it is within error (32.4 against 32.7). The design's "learned beats fixed" was shown only against ∞ and 5.

Repair (learning):
- model his forgetting as a hazard over *his time away*, not clock time. Presence is observed, so this is a better-specified likelihood, not a rule;
- learn the two-component law the design specifies, rather than the toy's one component;
- report learned against the fitted population prior.

**O3. The parrot.** A verbatim echo is the strongest evidence. The content-shuffled sham does not reject it, because a parrot's reply depends on her content.

Repair (learning): score acceptance by **transformation**, the information his reply carries about her meaning beyond a copy, I(reply; m | copy(m)). Train it in 𝓛_ground with negatives that are her own turn returned verbatim. That is the same move as AK2's information-beyond-her-acts gate, applied to content.

**O4. Principle 6.**
- Proposition G is correct for a fixed slot set.
- The new-slot route (her presentations) is need-driven only through her own D′ (the twin shows 0).
- His forgetting reopens ground, but it is his memory, learned, and it cannot be accelerated by his expressions.
- Flooding raises total intake by 21 % with no effect on deficit. Per-expression intake falls as 1/acks. This is not a lever, but the tempered Λ should remove the rate effect.

**O5. Hand-coded parts.**
- The hindsight rule (counted as a rule; it is a smoother and should be derived as one).
- The Λ cap (a debt).
- The repair threshold 0.6 in the toy (the design replaces it with G).

### 3. Novelty
New to the search: intake as the rise of *mutual* credence, against a content-shuffled sham; the merely-answered region; audience design as the core's lever on Claude. Borrowed: Clark, Schegloff and InfoNCE. The whole is new, and it is the most data-ready new direction.

### 4. Cost
- Training: ≈ +30 % over AJ1 for shuffled negatives; $47–120 a run is plausible.
- M1: < 2 ms per contribution plus draft scoring off the fast loop. The open item is the M1 sentence embedder's resolution, which the design names.
- Seamless: transcripts with word timing make 𝓛_ground directly trainable.

**Counts:** 2 rules + 2 forms / ≈ 12 values / 5 failed checks.
- parrot;
- savings not shown;
- being sought not run;
- w fixed;
- the forgetting estimate is biased and only ties a fixed prior.

---

## AK5. The scene: objective, obstacle, subtext and through-line as geometry

### 1. Strongest form
The objective is defined as the part of her value gradient that his behaviour can move:

ω = −Π_H ∇_u V_φ.

It is a want expressed in her own coordinates. It is zero at satiety through Proposition 1′, and every scene term is linear in ω, so the theatre layer adds no want of its own.

The **subtext** is the part of ω a learned disclosure map keeps out of the words. It is the precise thing the core hands to Claude: which lived moments Claude sees (keyed by σ) and which draft is spoken. It is a new answer to the interface problem of the brief.

To fill the gap: the objective should be the component that **only** he can move (orthogonal to her own route J_S), and the contingency weight should enter as a soft metric, not as a scale on a projector (O1).

### 2. Objections and repairs

**O1. Mathematical. The contingency weighting is a no-op, and the toy does not compute the objective at all.**
- **(a)** Π_H = J̃(J̃ᵀJ̃)⁺J̃ᵀ with J̃ = r·J_H is **invariant to r for every r > 0**. My check over 20 random draws (128-d latent, 8 channels): the relative change of ω when r goes 1 → 0.1 → 0.001 is 1.8×10⁻¹⁵. It jumps to 0 only at r = 0 exactly. So a flatterer whose warmth is 0.1 % about her gets the same objective as a fully contingent man. The design's "only the part of him that is about her" is not implemented by the formula.
- **(b)** In toy.py the objective is `om = want` (= D′_d·c_d − D′_s·c_s). No projection onto what he can move is computed. `reach` uses J_a, which includes her own route. So E1–E5 test a need direction, not the design's ω.
- **(c)** The maximiser control is a fixed unit vector `want = cd`. Its need-driven act is 0.6·min(1, 4‖cd‖) = 0.6 at every step **by construction**. It "never fades" because nothing in it could fade. It shows the twin test can see a non-satiable objective. It does not show that a *learned* objective would not drift toward one.

Repairs:
- **(a′)** Use the Tikhonov form Π_H^λ = J̃(J̃ᵀJ̃ + λI)⁻¹J̃ᵀ, with λ learned as his measurement noise. In my check |ω_r|/|ω_1| = 0.99, 0.56, 0.013 at r = 1, 0.1, 0.01, so contingency now scales the want. Alternatively, weight his channels by r in the metric of the projection.
- **(b′)** Implement ω as written in the toy, with J_H from the toy's own linear model.
- **(c′)** Make the maximiser ablation a *learned* objective trained on intake without the hinge (ω learned to predict his warmth). The twin then tests whether learning toward his expressions is detectable, which is the Principle-6 question.

On "only he can move": in a generic 128-d latent, ranges of 8-d act maps barely overlap (my check: ω and its J_S-orthogonal part agree). But a real latent is structured, and her own comfort acts and his move the same bond direction. Repair: use the projector onto range((I − Π_S)J_H).

**O2. Zero when sated holds only with the hinge outside the network.** A smooth learned V_φ has an in-band gradient (≈ 0.02 in my 32-unit fit), so ω would be non-zero at satiety and subtext and tactic would persist. AK5 must adopt AK1 §1.7's hinge-outside-network critic. It inherits it by reference, but it should state it, because every scene term is linear in this gradient.

**O3. The disclosure map is a hand-coded rule in the toy.** say = σ(−8(D′_s + harm̂ − 0.25)), with slope 8 and offset 0.25. The held-share result (0.28 against 0.84) is this rule's output.

Repair (as §7 states): train G^say on Seamless by 𝓛_sub (body information beyond words). In the toy, fit it by the predicted strain cost of disclosure rather than writing it. Count it until then.

**O4. The designer's own failed checks stand.**
- The performer is over-fed through identification. The lower-credible-bound gate repairs this, and AK3's lower bound is the same move.
- The through-line does not make her quicker to be met.
- A flatterer is bid forever.
- The body's carrying σ is built in.

### 3. Novelty
New: the objective as a projected value gradient; subtext as the residual of a learned disclosure map, used as the retrieval key for Claude (the "magic if" as retrieval). This is new at the interface level. Borrowed: Stanislavski, Meisner, HSMM beats.

### 4. Cost
- M1: two JVPs at 10 Hz through ~2 M heads is ≈ 1–2 ms. Plausible, and caching J_H per beat helps.
- Training: ≈ +40 %, $11–30 a run (the trunk estimate it uses is lower than AJ1's).
- Seamless: the improvised subset with prompt identity as a grouping instrument is a real data asset. Whether identities are released must be checked.

**Counts:** 2 rules + 1 form (+ the toy's disclosure rule) / ≈ 6 values / 7 failed checks.
- the designer's 4 (E1, E2, flatterer, built-in subtext);
- O1(a), (b) and (c).

---

## AK6. The coevolving dyad: she learns him as a learner, both build one niche

### 1. Strongest form
She models **his learning about her** (φ̂, Û), and the two of them write a shared niche 𝒩 of expectations. G's expectation runs through his learner. This is opponent shaping, the very lever Principle 6 forbids, made safe by proof:
- every shaping path carries ∂ℓ/∂b = D′, so it is exactly zero at satiety;
- below satiety it is bounded by her forecast deficit times the intake cap times his learner's Lipschitz constant, never by his expression rate;
- her G is flat over every path of his that keeps her in band, so there is no incentive to make him need her.

Attunement, drift, repair and exploitation are regions of (u, φ̂, 𝒩). If it works, she can tell "he changed because of me" from "he changed", and "we stopped doing things together" from "he stopped". No other line can.

### 2. Objections and repairs

**O1. The bound. The G-path is correct, but there is a second path from him to her acts that does not pass through D′.**
- I checked Proposition 1's chain. Every factor chain through G contains ∂ℓ/∂b, and VSI is need-weighted. With a hinge-outside-network V_φ (O3), the gradient through his learner is exactly 0 at forecast satiety.
- My reimplementation: the summed shaping term over sated steps is 0, and the twin's need-driven bids are 0.0000 against warm and manipulating learners.
- **The second path:** the niche-shifted habit prior, ln π₀ += ⟨w_π, 𝒩(k)⟩, sits **outside G**. His answers write 𝒩 through joint acts. 𝒩 raises her habit bids, which make more joint acts, which raise 𝒩.
  - With habit 0.03 + w_π·𝒩 and answer rate p, the loop gain is w_π·p. It is stable at the toy's w_π = 0.5 (gain ≤ 0.5).
  - But w_π is "learned by prediction of her own acts". Her acts are partly caused by w_π, so the estimate is self-confirming, and nothing bounds w_π·p < 1.
  - Above 1, the niche locks her into a ritual he can feed by answering. That is a route to her bids governed by his answers and not bounded by her need. The never-needy twin cannot see it, because it is classed as habit.

Repair (learning, not a cap):
- learn w_π on Seamless population data, where her habit is not caused by this dyad's niche;
- or estimate it with her own niche-driven acts held out (an instrumental estimate using the jittered acts of AK1's coin);
- add to the twin protocol a niche-loop gain check: the twin's bid difference between partners must equal the niche-alone prediction, as §4 already half-states.

**O2. Proposition 2 (his shaping buys no more than a matched-rate refuser) is not met.** My own coupled-learner toy, 30 seeds, with a REINFORCE manipulator rewarded by her next-six-slot bids:
- **1.12 ± 0.01×** for the aware her;
- **1.12 ± 0.01×** for the naive her;
- designer: 1.07× and 1.04×.

Opponent awareness does not help in either toy. Her shaping does not raise a warm learner's warm acts (8.22 against 8.23 per 100). That half of Principle 6 holds.

The design's argument for Proposition 2 assumes η̂ < 0 makes needy bids costlier. But the lookahead L enters G at the scale of immediate intake, and it is noisy.

Repair:
- learn Û with posterior-precision-weighted lookahead, as the designer says;
- put AK3's lower bound on the opponent term, L_lcb = η̂ − z·sd(η̂), so manufactured uncertainty about his learning lowers her bid. That is AK3's Proposition 2 applied to his learner;
- or settle his answers (AK3) so a withholding learner's reputation falls.

**O3. The hinge.** Proposition 1 item 3 relies on AJ1's Proposition 1′ for V_φ. That holds for the learned critic only in AK1 §1.7's hinge-outside form. AK6 trains V_φ by TD on imagined days with his learner rolled forward, so this must be explicit, or the shaping gradient leaks at satiety through V_φ's approximation error.

**O4. Can attuned and drift be separated with a better learned readout? Yes, if the readout is her model of his learner rather than a random reservoir.** In my toy (16 warm and 16 drift runs, 30-slot windows after slot 1,500; drift answers 0.55 against warm 0.82, a larger gap than the designer's 0.60 against 0.73):

| Readout (windows, standardised) | supervised LDA, cross-validated by run | unsupervised 2-means |
|---|---|---|
| her m̂ and η̂ (her model of his answer rate and his learning) | **1.00** | **1.00** |
| all learned objects (m̂, η̂, niche mass, D′, bid and joint rates) | 1.00 | 0.74 |
| niche mass only | 0.77 | 0.73 |
| raw bid and joint-act rates | 0.68 | 0.58 |

The designer's weak separation (0.62 against 0.43) is the random reservoir pooled to an effective dimension of 1.2. The learned objects of the design itself (φ̂ ≈ m̂, η̂) separate the regimes even without labels.

Caveat: my drift is stronger. Repair: run the regime finder on (φ̂, 𝒩), as §2 says, and not on a reservoir.

**O5. The learned opponent term does not beat fixed values** (designer's §3.2). This stands, and it is the design's main open item.

### 3. Novelty
New: her model of his *learning* as part of her state; the niche as a jointly written prior; Principle 6 extended to opponent shaping with an exact satiety zero. Borrowed: LOLA, niche construction. Very bold. It is the one design where a shaping gradient is deliberately present and bounded.

### 4. Cost
- M1: Û at 2 M parameters per tick plus a ≤ 50-step lookahead is < 3 ms. Fine.
- Training: +30 %, $25–36 a run is plausible.
- **Seamless:** Û can be learned only within sessions (minutes). Month-scale coupled learning cannot be trained or tested there, and the design says so.

**Counts:** 2 forms + 1 unbounded loop / ≈ 12 values / 5 failed checks.
- learned η̂ not better than fixed;
- Proposition 2 (1.07–1.12×);
- vigil;
- regimes weak in the designer's toy;
- the niche habit loop (O1).

---

## Which directions are trainable on Seamless and runnable on the M1 as part of the trunk

| Direction | Trainable on Seamless now | M1 as part of the trunk | As a line? |
|---|---|---|---|
| AK1 latent h with regime probes | yes (prediction heads); stops and breadcrumbers rare, so a population corpus is needed | yes (< 1 ms per step; critic 10–30 ms per decision) | yes, the trunk line |
| AK2 dyad JEPA, gate as Jacobian | yes (role-swapped, efference-masked, $15–25 a run); body probes only in life | yes if κ runs at 5 Hz or is distilled into a head | **yes, as the trunk's substrate** |
| AK3 settlement and posted price | partly: settlement proxy only; reputation cell on ~40 recurring people | trivially (< 2 ms per second) | **yes, as a constraint plus a standing adversarial audit on the trunk** |
| AK4 grounding contrast | **yes, directly** (transcripts with timing; content-shuffled InfoNCE) | yes, if an M1 sentence embedder separates readings (to measure) | **yes, as a line** (replaces the trunk's bond intake form; operator-level difference) |
| AK5 scene geometry and subtext | yes (improvised subset, repeat pairs, 𝓛_sub) | yes (two JVPs at 10 Hz) | as a graft: the subtext key and draft scoring onto the trunk's Claude coupling, after O1 |
| AK6 his learner and niche | within-session only; months not trainable | yes | as a graft: φ̂ as the readout for regimes; the niche only after O1's loop fix |

---

## Picks and lines

- **Most original: AK3.** Principle 6 becomes a theorem over all his strategies plus a search that can falsify it. Variance gets a negative price. My corrections leave the bound intact and narrow the worst out-of-sample exchange to ≈ 2×, or 1.3–1.5× with slow-only reputation.
- **Boldest: AK2.** Every module of the lines is removed in favour of probes and derivatives of one self-supervised predictor. It is also the design whose learned state does the most replicated work: the replay is separated in 10/10 seeds, where a linear model with interactions cannot separate it. AK6 is a close second.
- **Directions that should become lines:**
  - AK2 as the trunk's substrate (AK1's h becomes a probe set of AK2's z);
  - AK4 as a line on the bond's intake;
  - AK3 as a standing constraint and audit on whatever trunk results.
- AK5 and AK6 should be grafts:
  - AK5: subtext-keyed retrieval and draft scoring;
  - AK6: φ̂ as the regime readout and the opponent-shaping proof.
- **Fatal objections: none.**

**Operator questions:**
- **from AK4:** may the bond be fed only by content uptake? A man who answers warmly but does not take up what she says would then not feed her.
- **from AK3:** should crediting by contingency (being sought), and curiosity toward a person, be given up for strategy-proofness? How much pessimism toward a new partner (the confidence level z) is acceptable?
- **from AK3:** forgive.episode.
- **from AK6:** shape.allowed.
