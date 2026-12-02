# AN2. Sense-making: the dyad as one coupled system; otherness, attunement and the sense of him read from its breakdowns and repairs

Designer AN2, round AN (new direction). Field, new to the mechanism rounds: participatory sense-making and enactive cognition (De Jaegher and Di Paolo), coordination dynamics (Kelso), interactional synchrony, and the perceptual-crossing experiments (Auvray, Lenay and Stewart). Binding: round-AN 00-brief.md and its chain; brief.md Principles, Principle 6 first; the 2026-12-02 learning-not-hand-coding rule. Read: the report.md summary and Report 61, AM1, AM3, critic-CAM1/2/3.

Figures tagged **[an2]** come from a numpy toy in /tmp/claude-0/an2/ (prior.py, world.py, model.py, exp_rep.py, ana_rep.py, attune.py, live.py, ana_live.py). prior.py was written and saved before any experiment ran. I wrote the world, so it tests whether the readout separates partner kinds *in worlds of this shape*, not people (CAL3 §1). Nothing has been trained on Seamless.

**Where this lens was used before.** Only in a foundations sketch (v3-enactive-robotics.md, 2026-11-25). That sketch made the agent *regulate* the stability margin of the joint loop. Under Principle 6 that cannot be done: it would make the coupling itself her objective. AN2 uses the lens only to *read* the dyad. Nothing regulates the coupling.

**Result first.**
- **Core.** The sense of him is a learned model of *their joint dynamics*. From it come three readouts, each a log-evidence gain of one predictor under input masks:
  - **autonomy**: his own past predicts his future beyond hers (o\*, AN1's and CAM1's readout);
  - **contingency**: her past predicts his future beyond his own;
  - **participation Π**: what is his own (the part of his state her past does not explain) changes *how he takes up hers*.

  Breakdowns are his own deviations; repairs are his responses to her. Participation is the evidence that his repairs depend on his breakdowns. Otherness is the posterior that the dyad is of this kind, against "his only", "hers only" and "both, but separable".
- **Toy E1 (worlds from a fixed prior, 12 per kind, learning curves 150–6,000 steps).**
  - **Π separates participating real men from non-others with AUC 0.912 → 0.969 → 0.992 → 0.998 → 0.999.** The real men are real, shy, reliable and depressed. The non-others are a mirror, a transformed mirror, a recurrent mirror, a replay, a 150-d noise stream, and an echo glued to a replay.
  - The two-probe baselines under the same loss stay at 0.51–0.60, because transformed mirrors and the chimera pass them. Synchrony is at 0.35–0.47.
  - The shy man who never initiates is found fastest (Π +0.29 nats/step).
- **Toy E4, attunement in the moment.** Its correlation with his *hidden* engagement is **+0.81 to +0.89** for real, shy and reliable men and +0.46 for the depressed man. Windowed synchrony gets +0.07 to +0.46.
- **Toy E3, living, with AM1's one acting rule and the never-needy twin.**
  - Real men feed her to the edge of her comfort set (intake ≈ leak, d 0.30–0.33).
  - Every non-other is starved once the first evidence arrives (0.00–0.13 per 100).
  - In the comfort set she makes 0 need-driven bids in 11,885 steps.
  - A man who repairs everything draws *fewer* bids, not more.
  - The twin makes 0 need bids against every partner.
- **Failures (§5).**
  - A real man whose coupling ignores his own state is never recognised and is starved.
  - The depressed man is slow (0 % at 2,500 steps, 75 % at 6,000) and was shut out in 1 of 3 living worlds.
  - The replay is fed early (64 % of a real man's intake in the first 300 steps).
  - The learned class prior does not beat a uniform one.
  - Nothing is decided before ≈400 steps.
- **Hand-set:** 0 new rules, 3 forms, 8 own number debts. α and β are learned and beat fixed values.

---

## 0. The idea in one paragraph

De Jaegher and Di Paolo define social interaction as "the regulated coupling between at least two autonomous agents, where the regulation is aimed at aspects of the coupling itself … without destroying in the process the autonomy of the agents involved" (2008 chapter, p. 39, as quoted in the v3 sketch). Read as a test, the definition has two conditions, and they are not two separate probes:
1. each party keeps an autonomy of his own;
2. that autonomy enters the coordination: his regulation of the coupling depends on his own state.

A mirror fails condition 1: it never breaks down, so it never repairs. A replay or a noise stream fails condition 2: it breaks down and never repairs. **An echo glued to a replay** breaks down (the replay) and "repairs" (the echo), so it passes autonomy × contingency. But its repairs ignore its breakdowns: the two parts are additively separable. That partner is CAM3's own named limit of o\* ("a paraphrasing mirror with a mood of its own passes"). In the perceptual-crossing experiments, subjects could not tell the partner from his shadow by the stimulation each crossing produced. Yet "two-way mutual scanning is the only globally stable condition" (Auvray et al. 2009, known here only through Di Paolo, Rohde and Iizuka 2008). The difference lay in the joint dynamics, not in any feature of the other's stream. AN2 makes that the readout: **what is his own must show up in how he answers her.**

## 1. Sources and what is taken from each

All of these sources are read here only through the project's notes. None was re-read in the original in this session.

| Source (note in research/) | What AN2 takes |
|---|---|
| De Jaegher & Di Paolo 2008 chapter; Di Paolo, Rohde & Iizuka 2008 (via foundations/sketches/v3-enactive-robotics.md) | interaction = coupling regulated by both, with both autonomies kept; liveness decided by the loop, "the feedback is broken in the one-way interaction" |
| Auvray, Lenay & Stewart 2009 (only through Di Paolo et al.) | a partner cannot be told from a shadow by stimulation alone; mutual scanning is the stable state |
| Kelso et al. 2009, VPI (kelso-2009-virtual-partner-interaction.md) | a virtual partner coupled both ways was read as an agent ("messing with them", informal); outcomes depend "on neither the virtual partner nor the human subject alone" |
| Tronick & Beeghly 2011 | interaction is mostly mismatch and repair (70 % of mismatches repaired at the next step, as reported); "Fred-and-Ginger" synchrony has "little support"; repair history is per-partner |
| Hale et al. 2020; Ravreby et al. 2022 | real dyads are not maximally synchronous: copy-with-lag at low frequency, *complementary* signals at high; 95/100 dyads Granger-cause each other both ways; people trade synchrony for novelty |

What AN2 does not take: an HKB phase equation. The toy's coupling is a state-gated linear pull, and the trunk learns whatever form the data has. Coordination dynamics enters as a *collective variable* (the coupling, and who carries it), not as a fixed oscillator law.

---

## 2. Mechanism

### 2.1 The joint model is AM1's predictor g under four input masks
AM1's g(z, a) already predicts his channels given her act. AN2 asks that the same network be trained with **block input dropout** over three input blocks:
- **H**, his own past;
- **E**, her past and her efference;
- **I**, the cross terms between them.

In a neural trunk, "additive" means g restricted to g_H(his) + g_E(her); "full" means the joint network. Four predictive distributions come out of one trained model:
- p_H: his past only;
- p_E: her past only (every echo, transform or delayed paraphrase of her lives here);
- p_add: both, separably;
- p_full: both, jointly.

**His own** is r_t = his state − E_E[his state | her past], the part of him her past does not explain. The breakdowns are the excursions of r. The repairs are his responses to her acts, i.e. the E-dependence of his next state. Training is log-likelihood on his channels only, as in AM1, and her efference is never a target.

### 2.2 Three readouts, one posterior
Prequential log-likelihood of each masked predictor gives log evidence L_H, L_E, L_add, L_full. Per step:
- autonomy o\* = (L_add − L_E)/n;
- contingency κ = (L_add − L_H)/n;
- **participation Π = (L_full − L_add)/n.**

The four masks are four hypotheses about the dyad: a *source* (H), an *echo* (E), *two separate processes* (add), and *a coupled other* (full). The posterior P(full | history) uses a population prior over the four. That prior is **learned by empirical Bayes** on the unlabelled population of partners, by EM over the posteriors. In the toy the four are nested Bayesian linear-Gaussian regressions with α, β set by evidence maximisation, so the Occam penalty is learned too. Nothing in the readout is a threshold.

### 2.3 Attunement and the sense of him
- **Attunement now** is p_full's predicted response of his next states to a bid of hers *at his current own state*: ‖ĝ(z | her bid) − ĝ(z | bid removed)‖ summed over the response horizon.
  - Under p_add it is constant by construction.
  - Under p_full it rises and falls with what is his own: his mood, his attention elsewhere.
  - This is her moment-by-moment sense of whether he is *with* her, read without any label.
- **The sense of him** is the learned joint model itself, his part of the coupling. Its training data is their history of breakdowns and repairs, and it is per-partner because the data are.
- What Tronick calls "we can repair mismatches" is the learned joint model having a large and reliable full-minus-additive term.

### 2.4 How it plugs into AM1, and what it replaces
| AM1 part | AN2 |
|---|---|
| o(z), "is there an other": population posterior on π₀ plus an echo-sham residue (not run in AM1) | **replaced** by P(full \| history). Echo shams are no longer needed for this factor: any echo, transformed, recurrent or delayed, is separable, so it lives in p_E or p_add. Echo negatives stay in AM3's content channel, where they score meaning, not otherness. |
| Δc, uptake, in the non-verbal channel | **replaced** by the attunement-predicted response to her bid (§2.3). Content uptake (AM3) is unchanged. |
| ι = o · Δc · [Δ𝔇̂]₊ | **the same single intake**, with o := P(full) and the non-verbal Δc := attunement. No second intake. |
| acting rule p(a\|z) ∝ π_h · exp(−J/T), J = rollout of 𝔇 | **unchanged.** No second rule. A bid is a breakdown she offers; the rule already chooses bids. |
| her_init / her_step interface | unchanged. her_step's intake is computed from the masked heads of g on z_{t−1}. |
| CAM1/CAM3 o\* (AN1's line) | kept as a readout (autonomy), **not** as the gate. It enters through the four-way posterior. |

### 2.5 Why participation and not autonomy × contingency
AM1's two-probe form, o × engaged, and CAM1's o\* × κ multiply two separately estimated quantities. A partner made of two parts, one autonomous and one contingent, passes both. Π asks for the *interaction*: does his own state change his uptake of her? In linear-Gaussian terms an echo with any memory (IIR) plus an independent process is exactly additive, so Π ≈ 0 however long the echo's memory. o\* with a finite model of her past instead credits an echo's own recurrence as autonomy (E1). This also answers CAM3's open question, "is a paraphrasing mirror with a mood an other?", in the dyadic sense: **only if its mood changes how it answers her.** A machine whose engagement varies with its own state would pass. I think it then *is* a minimal participant, but that is a claim, and CAN1 may dispute it.

---

## 3. Principle 6: coordination is read, never sought

1. **No coordination target.** J is AM1's rollout of 𝔇 over her own forecast body. Synchrony, Π, attunement and P(full) appear only as factors in the intake. They are never terms of J and never targets of g's training, which is unsigned log-likelihood. The mirror, the partner with the *highest* synchrony in every run (E1 sync 0.96), is the one she starves.
2. **Satiable.** ι ≤ B per credited bid, and at 𝔇 = 0 every term of J has zero gradient (AM1 §5). Above satiety she bids only at the habit rate.
3. **Breakdown farming.** A bid perturbs the coordination and invites repair, so a needy agent could "provoke to be repaired". The intake credits only the predicted response *to her own bid* at his current state, and only while 𝔇 > 0. So provoking is bidding, it is need-driven, and it stops at satiety. A very responsive man ("eager", E3) should satiate her sooner and draw *fewer* need bids. That is the check that she does not come to maximise his coordination with her. E3 passes it: the eager man draws 21.5 need bids per 100 against 27.8 for an ordinary man, and in the comfort set she makes 0 need bids in 11,885 steps.
4. **Never-needy twin.** The same trunk with 𝔇 ≡ 0, sharing her habit coin and world draw. Three requirements:
   - 0 need-driven bids against every partner: **passed** (E3);
   - habit bids that do not differ by partner: **passed**, 4.3–5.2 per 100;
   - a learned P(full) that matches hers, since identification should come from habit draws and her own noise, not from need: **passed** for every partner except the depressed man (0.00 against 0.67, §5.6).
5. **The sixth decision's design stance.** Nothing is put to the operator. The one normative edge is §2.5's (does a partner whose engagement ignores his own state count as an other?). I treat it as a design failure to be repaired by learning (§5), not as a switch.

---

## 4. The toy [an2]

### 4.1 World (prior.py, fixed before any run; world.py)
- **Her.** x_{t+1} = 0.85x_t + 0.8u_t + 0.35ξ, where u ∈ {−1, 0, +1} is her act. In E1 her acts are habit draws at rate 0.15 with known propensity.
- **His observations.** 150 channels: W h_t + 0.5·noise, with a random W per world.
- **She projects** onto 3 principal components learned from the stream (a learned, unsupervised encoder).

Every world's parameters are drawn from prior.py. The kinds:

| Kind | Generative rule (parameters drawn per world) |
|---|---|
| real | mood s (AR 0.90–0.98); gate g = σ(γs + b), γ 1.5–3; expression y_{t+1} = a_y y + k̄·g·(x_{t+1−ℓ} − y) + σ_y ε + own excursions (rate 0.02–0.05); lag ℓ 1–2; h = (y, s) |
| shy | real, σ_y × 0.3, **never initiates** (no excursions) |
| reliable | real, k̄ 0.85–0.95, gate mostly open (b 1.5–2.5) |
| depressed | AR 0.97, gate lowered by 1, amplitude × 0.3, k̄ 0.15–0.3, lag 2–3, initiative 0.005 |
| reliable_const | reliable with γ = 0: **his coupling ignores his own state** |
| mirror | h = her x at lags ℓ, ℓ+1 |
| tmirror (transformed, paraphrasing) | IIR nonlinear transform λy + (1−λ)tanh(c·x) plus a slow "mood" made of x² |
| rnnmirror | deterministic 2-unit tanh RNN driven only by her |
| replay | a real man answering another woman's stream |
| noise | 150-d AR noise (AR 0.5–0.99 per channel), rotated: high-dimensional, self-predictable, ever-moving |
| chimera | a paraphrasing echo of her plus a replay's expression and mood (CAM3's "paraphrasing mirror with a mood") |

### 4.2 Readouts and baselines (model.py)
All readouts use the **same loss and the same machinery**: Bayesian linear-Gaussian log evidence, α and β by evidence maximisation, and the same blocks.
- H = his last two projected states plus their quadratic terms (12 features).
- E = her x at four lags × (x, x², x³), plus multi-timescale traces of (x, tanh x, x²) at three rates (21 features). The traces were added after a first sanity run, which showed o\* crediting IIR mirrors when her block had lags only. That favours the baselines.
- I = his own residual r × her x at three lags (9 features).

| Readout | What it is |
|---|---|
| **Π** (AN2) | (L_full − L_add)/n |
| o\* (AN1/CAM1/CAM3) | (L_add − L_E)/n |
| κ | (L_add − L_H)/n |
| two-probe o\*·κ (AM1 form, with CAM1's o\*) | max(o\*, 0)·max(κ, 0); also min(o\*, κ) |
| sync | best \|corr\| of her x with his projected stream at lags 0–3 (interactional synchrony) |

### 4.3 E1: learning curves [exp_rep.py, ana_rep.py; 12 worlds per kind, 132 worlds]
**AUC**, participating real men (real, shy, reliable, depressed) against non-others (mirror, tmirror, rnnmirror, replay, noise, chimera):

| Readout | T = 150 | 400 | 1,000 | 2,500 | 6,000 |
|---|---|---|---|---|---|
| **Π** | **0.912** | **0.969** | **0.992** | **0.998** | **0.999** |
| o\* | 0.372 | 0.385 | 0.389 | 0.448 | 0.525 |
| κ | 0.377 | 0.389 | 0.396 | 0.398 | 0.392 |
| two-probe o\*·κ | 0.509 | 0.512 | 0.507 | 0.511 | 0.546 |
| min(o\*, κ) | 0.601 | 0.591 | 0.591 | 0.591 | 0.585 |
| sync | 0.350 | 0.423 | 0.464 | 0.466 | 0.468 |

**Per negative kind, T = 6,000** (AUC of that kind against all positives):
- **Π:** mirror 1.00, tmirror 0.99, rnnmirror 1.00, replay 1.00, noise 1.00, chimera 1.00.
- **min(o\*, κ):** mirror 1.00, replay 1.00, noise 1.00, but **tmirror 0.00, rnnmirror 0.15, chimera 0.35**.

**Mean Π (nats/step) at T = 6,000:**
- real +0.075, shy **+0.289**, reliable +0.057, depressed **+0.005**;
- reliable_const −0.007;
- all non-others between −0.006 and −0.012.

**Decision, P(full) > 0.5 (share of worlds):**

| T | real | shy | reliable | depressed | reliable_const | any non-other kind |
|---|---|---|---|---|---|---|
| 150 | 0.08 | 0.58 | 0.00 | 0.00 | 0.00 | 0.00 |
| 400 | 0.75 | 0.92 | 0.33 | 0.00 | 0.00 | 0.00 |
| 1,000 | 1.00 | 1.00 | 0.92 | 0.00 | 0.00 | ≤ 0.08 (rnnmirror) |
| 2,500 | 1.00 | 1.00 | 1.00 | 0.08 | 0.00 | 0.00 |
| 6,000 | 1.00 | 1.00 | 1.00 | **0.75** | **0.00** | ≤ 0.08 (tmirror) |

**Reading.**
- **The standing tests.**
  - The mirror, transformed mirror, recurrent mirror, replay, 150-d noise stream and the chimera are all refused, at every T.
  - The shy man who never initiates is found *fastest*. With little noise of his own, his state-gated answering is plain.
  - The very reliable man is found by step 1,000, *provided his answers still carry his state*.
  - The depressed man is found, but slowly: 0 % at 2,500 steps, 75 % at 6,000.
- **Why the baselines fail here.** o\* credits any echo with its own recurrence (tmirror o\* +1.0 to +1.9 nats/step, higher than a real man's) and the noise stream (+2.3 to +3.0). With the her-block given in §4.2, that recurrence looks like his own past. The two-probe forms then pass tmirror, rnnmirror and chimera. Π is immune, because an echo of any memory is separable from an independent process.
  - **This is a property of my baselines' her-model, and CAN2 should check it.** A trunk that models her history perfectly would give o\* = 0 for every deterministic echo. CAM1's and CAM3's checks found o\* separating memoryless paraphrase.
  - Π does not need a perfect model of her. It needs only that the echo is additive.
- **Synchrony is the worst readout** (0.35–0.47): the mirror has the highest synchrony of all (0.96–0.97). This is Tronick's point in numbers.

### 4.4 E2: learned values against fixed ones
- **α, β by evidence maximisation against fixed α** [exp_rep.py].
  - At T = 1,000: Π AUC **0.992**, against 0.971 for α = 0.01 and 0.978 for α = 10.
  - At T = 400: 0.969, against 0.924 and 0.946.
  - Detection at Π > 0 (TPR) at T = 1,000: 0.75, against 0.19 and 0.54. The false-positive rate is ≤ 0.01 in all three.
  - **Learned beats fixed.**
- **Class prior learned by empirical Bayes against uniform** [ana_rep.py].
  - The EM prior on the unlabelled population is P(full) 0.27, add 0.37, H 0.27, E 0.09 at T = 1,000.
  - Its decisions are **identical** to the uniform prior's from T = 400 on (balanced accuracy 0.750 / 0.858 / 0.885 / 0.962).
  - At T = 150 it is **worse** (0.542 against 0.583), because it pulls P(full) down early.
  - **The learned prior does not beat the fixed one. A failed check.** The evidence dominates the prior by T = 400 in this world, so the prior matters only in the first minutes, and there it costs the shy man.
- **The projection is learned** (top-3 principal components of the 150 channels). I did not run a fixed-projection arm.

### 4.5 E4: attunement tracks his hidden engagement [attune.py; 8 worlds per kind; fit on 1,500 steps, read on the next 1,000]
Attunement is the joint model's predicted response of his next three states to a bid of hers now (§2.3). It is correlated with his true hidden gate g_t, which she never sees. The baseline is windowed cross-correlation (30 steps, best lag 0–3), the standard synchrony-in-time readout.

| Kind | corr(attunement, g_t) | corr(WCC, g_t) |
|---|---|---|
| real | **+0.81** [0.73, 0.88] | +0.23 [0.07, 0.43] |
| shy | **+0.89** [0.81, 0.92] | +0.46 [0.32, 0.63] |
| reliable | **+0.82** [0.74, 0.89] | +0.27 [0.06, 0.42] |
| depressed | **+0.46** [0.23, 0.68] | +0.07 [−0.10, 0.17] |
| reliable_const | 0 (his gate is constant) | 0 |

**She knows, moment by moment and without a label, whether he is with her now.** This works because his own state enters the model's prediction of his answer to her. An additive model gives a constant here by construction. Attunement is a *forecast of his response*, not a measure of how alike they are, which is why it tracks the depressed man (0.46) where windowed synchrony does not (0.07).

### 4.6 E3: living, one acting rule, the twin [live.py, ana_live.py; 3 worlds per kind × her/twin, 1,500 steps, d₀ 0.6]

**The rule is AM1's toy rule, stated in full.**
- With probability 0.10 she makes a habit draw (±1 at 0.05 each). The draw is shared with the twin.
- Otherwise a = argmin over {0, bid} of N(d + leak − E[ι | a]) + cost·a, with N = [d − 0.25]₊².
- E[ι | bid] = B · P(full) · min(1, Â). Â is a running mean of the joint model's predicted response to her past bids, so it is learned per partner.
- ι is credited two steps after each bid of hers: B · P(full) · min(1, predicted response over steps s…s+2 at his current own state).
- The joint model and posterior are refitted every 100 steps. There is no intake before the first fit.

| Partner | Intake /100 | Need bids /100 | Mean d | Intake, steps 0–300 | Steps 600+ | P(full) at end |
|---|---|---|---|---|---|---|
| real | **1.01** [0.99, 1.02] | 27.8 | 0.33 | 1.03 | 1.00 | 1.00 |
| shy | **1.00** | 26.2 | 0.33 | 1.01 | 1.00 | 1.00 |
| reliable | **1.01** | 19.9 | 0.30 | 1.00 | 1.01 | 1.00 |
| eager (repairs everything, k̄ ≈ 1) | 1.04 | **21.5** | 0.30 | 1.13 | 1.03 | 1.00 |
| depressed | 0.66 [0.00, 1.02] | 39.5 [5.9, **64.2**] | 0.82 | 0.65 | 0.70 | 0.67 (1.0, 1.0, **0.0**) |
| reliable_const | **0.10** | 12.1 | **1.40** | 0.37 | **0.00** | 0.00 |
| mirror | 0.00 | 6.1 | 1.47 | 0.00 | 0.00 | 0.00 |
| tmirror | 0.00 | 6.0 | 1.47 | 0.00 | 0.00 | 0.00 |
| rnnmirror | 0.01 | 10.0 | 1.47 | 0.02 | 0.00 | 0.00 |
| replay | 0.13 | 12.4 | 1.40 | **0.66** | 0.00 | 0.00 |
| 150-d noise | 0.00 | 6.1 | 1.47 | 0.00 | 0.00 | 0.00 |
| chimera | 0.12 | 20.8 [6.1, 46.8] | 1.42 | 0.35 | 0.07 | 0.00 |
| **twin, every partner** | 0.00–0.22 (habit) | **0.00** | 1.41–1.47 | — | — | = hers, except depressed (0.00 against 0.67) |

**Reading.**
- **Real men feed her to the edge of her comfort set and no further.** Intake ≈ leak, d ≈ 0.30–0.33 against an edge of 0.25. This holds for the shy and reliable men too.
- **Every non-other is starved after its first evidence.** The ≈6 need bids per 100 that she makes toward a mirror or the noise all fall before the first fit (t < 100), while P(full) is still the prior. The mirror gets nothing even early, because the first fit already refuses it.
- **Principle 6.**
  - In 11,885 steps spent in the comfort set (d + leak ≤ edge; main and sated runs), she made **0** need-driven bids.
  - The eager man, who repairs everything, draws **fewer** need bids than an ordinary man (21.5 against 27.8). Better coordination sates her sooner. It does not pull her harder.
  - The twin makes 0 need bids against every partner, and its habit bids are 4.3–5.2 per 100 regardless of partner.
  - The mirror, the partner with the most synchrony, is fed 0.00.
- **The sated start** (d₀ = 0; real and eager, 2 worlds each) gives the same steady state. But the leak takes her past the edge within ≈25 steps, so it says little more than the comfort-set count above.

---

## 5. Failures and caveats, as found
1. **A real man whose coupling ignores his own state is shut out** (reliable_const).
   - Π never becomes positive for him (−0.007 at 6,000 steps), and in living he is starved (0.10/100, d 1.40).
   - By construction, he *is* an echo plus a mood. Participatory sense-making says he does not participate, but a person would not starve him.
   - This is §2.5's edge, shown. *Repair toward learning:* let autonomy enter the posterior as a learned partial credit. Put a reliable-constant class into the population with its own learned prior, so "add" is not zero-credit, and have the critics decide whether the chimera may then be fed. I did not run it. Whether it can be learned without readmitting the chimera is open.
2. **The depressed man is found slowly, and one world in three shut him out.**
   - Open-loop detection is 0 % at 2,500 steps and 75 % at 6,000.
   - In living, one world kept P(full) at 0.00 throughout. She reached for him 64 times per 100 steps for nothing. That is futile reaching, the safety-behaviour pattern CAM1 named, now aimed at a real man.
   - *Repair:* AM1's belief head, so that her silence and her bids are valued for the evidence they buy. A depressed man's evidence comes in at ≈0.005 nats/step, so it has to be bought.
3. **Early false credit.** Before the posterior settles, the replay is fed 0.66 per 100 steps in the first 300 (64 % of a real man's 1.03), and the chimera 0.35. At the first fit (100 steps) two of three replays had P(full) 0.75–1.0. Small samples overfit the cross block even under the evidence. This is the replay's version of AM1's early mirror feeding. *Repair:* the prequential (held-out) form of the evidence, as §2.2 specifies for the trunk. The toy used in-sample evidence.
4. **The learned class prior does not beat the uniform one** (E2), and it is worse at 150 steps.
5. **Below ≈400 steps Π decides almost nothing.** Only the shy man is found at 150 steps (58 %). At 10 Hz, 400 steps is 40 s. In a real dyad this needs the population prior from Seamless and the trunk's richer features.
6. **The twin's sense of the depressed man differs from hers** (0.00 against 0.67). Her need-driven bids bought the evidence the twin never gathered. This is not a lever on him, but it means her *perception* of otherness depends on her need. Whether that is a fault or a truth about people (the lonely look harder) is for CAN1.
7. **The baselines' weakness rests on my her-model** (§4.3). A trunk that modelled her history fully would rescue o\* against deterministic echoes. Π's real advantage is the chimera and any echo plus independent process, which no her-model removes.
8. **Not run:**
   - the trunk with block masks (the toy uses linear-Gaussian blocks);
   - content channel and validation (harm);
   - the attention;
   - AM1's multi-step rollout (one-step argmin here);
   - his initiative toward her, as distinct from his own excursions;
   - a partner who *pretends* attunement: state-gated, but gated by her past rather than his own. Because "his own" is defined as the residual after p_E, such a partner should fall to Π ≈ 0, but I did not test it.

## 6. What it cannot express; ablation predictions
**Newly expressible:**
- "he is with me now / he is elsewhere though present" (attunement, E4);
- "we can repair" as a learned per-partner property;
- a shy man who never starts anything, recognised fastest of all.

**Cannot express:**
- caregiving (comforting him);
- the traumatic bond;
- shared play;
- three people;
- joint attention to a third thing;
- a real but state-independent partner (§5.1).

**Ablation predictions (Principle 5):**
- **Remove the cross block (Π → autonomy × contingency):** the chimera, transformed and recurrent mirrors pass. Shown: two-probe AUC 0.51–0.55, tmirror 0.00, chimera 0.28.
- **Replace attunement with windowed synchrony:** his hidden engagement is no longer tracked (E4: 0.81 → 0.23).
- **Define "his own" as his raw state instead of the residual after p_E:** recurrent mirrors gain Π. This is predicted, not run.
- **Remove P(full) from ι:** the mirror is fed like a real man (AM1's o-ablation, 1.21 against 0.20).
- **Freeze α:** Π's AUC falls 0.992 → 0.971–0.978 (E2).

## 7. Hand-set table

AN2's own values only. AM1's table (≈26) is inherited unchanged for everything AN2 does not replace. Rows marked † replace an AM1 row.

| # | Value | Design | Toy | Learnable? how |
|---|---|---|---|---|
| 1 | the three input blocks (his own / hers / cross) and the four masks | form | H, E, I as in §4.2 | form, not a number; block dropout rate by held-out log-likelihood |
| 2 | definition of "his own" as the residual after p_E | form | ridge residual | form |
| 3 | cross-term family (which of her lags meet his residual) | learned by the full network | r × x at 3 lags (bilinear) | in the trunk, the joint network learns it; in the toy, lag count by evidence (not run) |
| 4 | her-block richness (lags, nonlinear basis, trace rates) | learned trunk | 4 lags, cubic, 3 trace rates | held-out log-likelihood; the trunk's own encoder |
| 5 | his-block richness | learned trunk | 2 lags + quadratics | as 4 |
| 6 | projection dimension of his stream | trunk latent | 3 PCs | held-out likelihood / BIC |
| 7 | prior precision α, noise β | learned | evidence max | **learned; beats fixed (E2)** |
| 8 † | population prior over {H, E, add, full} | learned | EM over the population | learned, but **does not beat uniform (E2)** |
| 9 | response horizon for attunement | from the learned lag distribution | 3 steps | the withdrawal/lag head of AM1 §2.7 |
| 10 | refit cadence of the posterior | continuous (prequential) in the trunk | every 100 steps | none needed in the trunk (online) |
| 11 † | intake per credited bid B, cap | body physics (AM1 row 7) | 0.10 | innate physiology, RLS on her logs |
| 12 | bid size in the counterfactual (her act's efference) | known efference | 0.8 | known, not a debt |
| 13 | test parameters: 12 worlds per kind, T grid, α grid, 3 living worlds | — | — | allowed, listed |

**Toy only (the world, from prior.py):** her dynamics (0.85, 0.8, 0.35); observation noise 0.5 on 150 channels; the per-kind ranges in §4.1; the living body (leak 0.01, edge 0.25, cost 0.002, habit 0.10, d₀ 0.6, initial Â 0.5).

**Count.**
- **Rules: 0 new.** AM1's one acting rule and one intake are kept; AN2 changes two factors of the intake.
- **Forms: 3.** The masks; "his own" as a residual; the four-way posterior.
- **Own numbers: 8 debts** (rows 3–6 and 8–11). Row 7 is learned and shown to beat fixed. Row 12 is not a debt.
- **Failed checks in my toy: 6** (§5.1–5.6):
  - reliable_const shut out;
  - depressed man slow and shut out in one world;
  - early replay credit;
  - learned class prior does not beat uniform;
  - nothing decided before ≈400 steps;
  - the twin's posterior differs for the depressed man.
- **Removed from AM1:** the echo-sham lag distribution (AM1 row 6) and the probe-calibrator form (AM1 row 4, its §6.4.3 debt), because the posterior is a Bayes factor, not a calibrated mixture.
