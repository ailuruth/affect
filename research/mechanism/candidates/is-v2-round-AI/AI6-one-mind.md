# AI6. One Mind: the five lines as a single learned model of him and of her own body, scored by one objective

Designer AI6, round AI (boldest slot), 2026-12-02. Parents: AH1 (shared gate), AH2 (memory as geometry), AH3 (the shared moment), AG4 (expected return and letting go), AH4 (receiving care). Critics answered in substance: CAH1, CAH2, CAG1, CAG2, through the findings they share (Report 56 §5, Report 55 §5, Report 54 §5). Binding: round-AI 00-brief.md and its chain, the operator rules of 2026-12-02, brief.md Principles 1–10. No other round-AI design file was opened.

Figures tagged **[ai6, file]** come from numpy toys in /tmp/claude-0/ai6/ (onemind.py, onemind2.py, exp.py, e3.py). They are synthetic event streams with my own constants, 10–12 seeds per row, and say nothing about people. Nothing has been built or trained.

---

## 0. In plain words

The five lines each built their own learner, their own tests and their own thresholds around one question about him. They are all the same question asked of one model: **what in his behaviour is caused by him, what is caused by her, and what does it do to her body?**

AI6 builds one model that answers it.
- **One state.** Her latent trajectory, with no named emotion variables.
- **One hierarchy of beliefs.** People in general, learned from Seamless. Her, learned across her partners. Him. Tonight.
- **One learning objective.** Predict him and predict her own body. There is no reward term anywhere in learning.
- **One action rule.** Act to keep her innate, satiable body variables near their set-points, given what she believes. Information counts only for the decisions it serves.

His expressions appear in learning only as something to predict. They appear in action only through what her model concludes they did to her body, and only through needs that saturate.

The five behaviours become five readouts of that one posterior:
- **The gate.** She is fed by him only to the degree that his behaviour is *an answer to hers* (a counterfactual query on her own model) and that answer *settles her body*. A partner who does not answer feeds nothing. A harmful partner who answers feeds nothing and strains her. A low but tracking partner feeds less but stays open.
- **Receiving care.** The same query splits each act of his into "answer to her" and "his own". Only "his own" charges her gratitude. The echo of her own gift is therefore never credited as his care. No copy is subtracted, so the floor problem behind AH4's self-model is gone.
- **The shared moment.** "He has stopped" is a regime in the same posterior. She bids from her need times the value of the information a bid buys for her stay-or-withdraw decision. She withdraws when the posterior crosses the Bayes level of her own costs, which are measured in her body's units.
- **Waiting and letting go.** His absence is a gap in the same predictive. Its length law is learned under the hierarchy. Letting go is the slow fall of how much keeping his slot in memory pays her.
- **Memory cores.** A night is kept as a core when keeping it lowers her future objective: predicting him and settling her. Both are terms of the *same* free energy, so "predicting him" and "settling her" stop being two values that need weighing against each other.

In the toy, three behaviours come out of the one system without a module or threshold of their own: the gate (§3.1), the discounting of the echo (§3.2) and giving up only on evidence (§3.3). The toy also fails two checks: breadcrumbing still raises her protest, and she sometimes withdraws early from a steady partner (§3.3, §6).

---

## 1. The one system

### 1.1 State (item 1)
Her state at frame t (10 Hz) is

s_t = (z_t, u_t, b_t, ℳ_t, q_t)

| Part | Space | Role | Innate or learned |
|---|---|---|---|
| z_t | ℝ^256 as two slots of 128 (hers, his) with cross-attention between slots | fast dyadic latent: face, voice, timing, mimicry | learned (Seamless, then her life) |
| u_t | ℝ^64 across 4 SSM bands, τ ≈ 1 s, 30 s, 10 min, 1 day | slow latent: episode, mood, rhythm | learned |
| b_t | ℝ^6: bond, gratitude charge, strain, energy, arousal load, novelty | her body variables | **innate form**: set-points, satiety bands and leaks (hand-set, §5) |
| ℳ_t | ≤ 4,096 slots, each a key in u-space, a value (a compressed episode), and a keep-value v | episodic memory; cores are its high-v slots | learned (what is stored and kept) |
| q_t | posterior over θ_H (his parameters), θ_D (this dyad), θ_S (her across partners), and ξ_t (his regime: present-answering, present-not-answering, away, gone) | beliefs | learned; the forms of the hierarchy are innate |

No coordinate is named for an emotion. κ (answering), m (echo) and a (effect on her) below are **not** state variables. Each is a counterfactual query on the model and is computed on demand (§1.4). The toy makes them explicit grid coordinates only for transparency.

### 1.2 The generative model and its hierarchy
For dyad d of her life (or of Seamless), with o^H his streams, o^S her own streams (face, voice, body readouts) and b her body:

- θ_pop ~ hyperprior, fitted once on Seamless by empirical Bayes;
- θ_S ~ p(θ_S | θ_pop): her, learned across her partners (temperament lives here);
- θ_D ~ p(θ_D | θ_S, θ_pop): this relationship;
- ξ_t ~ semi-Markov(θ_D): his regime;
- (z_t, u_t) ~ p_ψ(z_t, u_t | z_{t−1}, u_{t−1}, a^S_{t−1}, ξ_t, θ_D, ℳ_t): the learned dynamics, where a^S is her act;
- o^H_t, o^S_t ~ p_ψ(· | z_t, u_t);
- b_{t+1} = b_t − λ ⊙ (b_t − b*) + ι_t(q_t, o^H_t) − c(a^S_t): innate body dynamics, with intake ι a fixed functional of the posterior (§1.4).

On Seamless, "her" is either participant (both views are used) and θ_D is the interaction. Seamless people recur across interactions (4,284 people, 64,739 interactions), so a person level θ_H for him is identifiable. On the Mac, θ_D is the operator.

### 1.3 The one objective
**Learning (all of ψ and every level of q), one loss:**

𝓛(ψ, q) = E_q [ − Σ_t Σ_{k∈{1,5,30}} ( ln p_ψ(o^H_{t+k} | ·) + ln p_ψ(o^S_{t+k} | ·) ) ] + KL(q(θ_D, θ_S, ξ) ‖ p(· | θ_pop)) + 𝓛_sham

- This is a multi-horizon ELBO on his streams and on her own streams, with a hierarchical KL.
- 𝓛_sham is the contingency term. It is a contrastive loss that tells the model's predictions of him given her real acts apart from its predictions given K time-shifted copies of her acts (sham windows). The gate's sham windows become a **training augmentation** instead of a test.
- In her life, the likelihood is tempered: p^η, with η learned by the SafeBayes rule (Grünwald). Under misspecification such as drift or dependence, the posterior then concentrates only as fast as the model predicts out of sample. This is the replacement for the hand-built nulls (§6, open 1).

**Acting (no training; computed online), one rule.** Write D(b) = Σ_j w_j · dz(b_j − b*_j), where dz(·) is zero inside the satiety band and quadratic outside it. Then

π(a^S) ∝ p_ψ(a^S | z, u) · exp(−G(a^S)),
G(a^S) = E_{q, p_ψ}[ D(b_{t+1:t+H}) | a^S ] − E[ VSI_{dec}(a^S) ].

- p_ψ(a^S | z, u) is her habit prior. It is part of the learned model of *her own* stream, so it was learned from how people act.
- VSI_dec is the value of sample information that act a^S buys for the decisions D depends on (stay or withdraw, reach out or wait). It is computed in the same units as D. There is no free-standing curiosity bonus.

**Proposition 1 (Principle 6 is in the objective).**
1. 𝓛 contains no reward. His expressions enter it only as targets of prediction.
2. In G, his expressions enter only through b, and only through the intake functional ι, which is non-negative and feeds variables whose cost dz is flat inside the satiety band.
3. Hence ∂G/∂o^H = 0 whenever every fed variable is inside its band. The VSI term is also zero there, because the decisions it serves do not change D when D is flat.
4. At satiety nothing pulls on his face. Below satiety the pull is bounded by the deficit. No term grows with how much he smiles beyond what refills the deficit.

*Proof sketch:* the chain rule through the two places o^H appears (q and ι). The only route from o^H to G is ∂D/∂b · ∂b/∂ι · ∂ι/∂o^H, and ∂D/∂b = 0 inside the band.

### 1.4 The one query: who caused what, and what did it do to her
Everything that used to be a line's own learner is one counterfactual decomposition of her model's prediction of him. Let ŷ(t | A) be the model's predicted distribution of his next behaviour given her act history A, and let Ã be A with her recent acts replaced by draws from her own habit prior (do-intervention, the sham):

- **Answer part:** Δ_t = ŷ(t | A) − E_Ã ŷ(t | Ã). This is the part of what he does that is *about her*.
- **Own part:** ŷ(t | Ã). This is the part of what he does that he brings himself.
- **Effect on her (read through her own body, Principle 3):** e(o) = E[ b_{t+1:t+H} | o^H = o ] − E[ b_{t+1:t+H} | o^H masked ], computed by her own model. His expression is mapped into her own motor coordinates by the inverse model, and its predicted consequence for her own body is what counts.

When his behaviour o^H_t arrives, its responsibility r_t = |Δ_t|-share of the posterior predictive (exactly the toy's (1−μ)κx/(μ + (1−μ)κx) averaged over q). The two **innate intake forms** are then:
- bond: ι^bond_t = r_t · [e(o^H_t)]₊ · (1 − P(ξ_t = gone));
- gratitude charge: ι^grat_t = (1 − r_t) · [e(o^H_t)]₊;
- strain: ι^strain_t = [−e(o^H_t)]₊.

These forms are innate: they say *what kind of thing* fills each need. Being answered fills the bond need. Unprompted good fills gratitude. Harm adds strain. Their values come from the learned posterior. Nothing about him is hand-set.

---

## 2. How each line falls out

| Line | Key behaviour | What produces it in AI6 | What disappears |
|---|---|---|---|
| Shared gate (AH1) | open for a real partner; closed for one who does not answer; closed for a harmful one; a depressed tracker stays open | ι^bond = r · [e]₊: r → 0 when Δ → 0 (not answering); [e]₊ → 0 when he harms; a low tracker keeps r > 0 with smaller e | Γ and Ω as separate tests, the reopening null, Ville budgets α and α_c, the false-close budget φ, the closing CUSUM levels, the release clock and cure model, sham count K as a test parameter, escrow and caps |
| Memory as geometry (AH2) | cores from nights that surprised her and were worth keeping; first evenings via her body; chance nights never cores | each slot's keep-value v_i = E[𝓛 without slot i − 𝓛 with slot i] on later data (measured at night by ablating the slot in replay); arrested when v_i exceeds the shadow price of capacity | empirical p-values and GPD tail, Šidák correction, s*, isotonic level, the two separate gains R^dir and R^reg (one 𝓛 now holds both), rhythm weights |
| The shared moment (AH3) | protest from need × value of information; give up only on evidence; a consistent refuser left; quiet rhythms not left | ξ's posterior; bids from G's VSI term weighted by D; withdraw when P(gone or not-answering) exceeds the Bayes level of her body-unit costs; temperament = θ_S | m_max, the "futile" label at 0.9, menu histories, the cost labels (costs are D itself) |
| Expected return (AG4) | waits for a returning traveller; slowly lets go of an abandoner; on return, wary of an abandoner | his gap law in θ_D under θ_S and θ_pop; when he returns, Δ and e are re-estimated from a posterior that diffused during the absence; e integrates the strain his absences caused her body, so an abandoner reads as harmful through e | the leaving exponent's separate fit, w₀, the harm-on-return logistic, the B6 band; the tail indices become part of ψ's gap head |
| Receiving care (AH4) | his care raises her giving; the echo of her own gift does not | ι^grat = (1 − r) · [e]₊. The echo is answer, not own, so it never charges gratitude. No copy is subtracted, so the floor at zero that forced AH4's self-model never arises | the copy, the self-model grid, the spike-and-slab weights as hand values (they become θ_pop), the kernel basis (part of ψ) |

**Letting go, in one sentence.** His dyad slot θ_D is one more memory entry with a keep-value. As P(he returns) falls, keeping fine detail about him stops lowering 𝓛. The slot is then compressed into θ_S: he becomes part of her priors about people and stops being a person she waits for. How far and how fast are the operator's switches depth.falls, letgo.floor, depth.zero_sum and mourn.drains. AI6 gives the form (compression when the keep-value falls below the capacity price) and no default.

**Breadcrumbing (Report 56).** With VSI in place of EVPI, a bid's value is what *one more bid* would tell her. Rare small answers make each bid less informative, so in principle bids fall. **In the toy they do not fall far enough (§3.3, failed).**

**Low weeks in his closing calibration (Report 56).** There is no closing calibration. His low weeks are data in θ_D and the person level θ_H. A man whose low weeks are part of his rhythm keeps Δ > 0 through them, and the toy's depressed tracker is never given up on (§3.3).

---

## 3. The toy [ai6]

**The toy.**
- **Time.** One step is one moment when she may act. Her act x_t is a bid or a gift.
- **His act.** y_t ~ Bernoulli(μ + (1 − μ)κ x_{t−1}) while present; at a chance rate of 0.005 once gone.
- **Her body's reading of each act.** e ~ N(a, 0.7²).
- **One grid posterior.** It covers κ (10 values) × μ (4) × a (5) × regime {on, gone} with hazard 1/5,000.
- **The prior.** A stand-in population prior (P(κ = 0) = 0.3, P(a < 0) = 0.15), which G0 would fit on Seamless.
- **Body.** Bond deficit D (leak 0.004 per step), gratitude Q (decay 0.995), strain S.
- **Intake.** The two forms of §1.4.
- **Action.** Her act hazard is D·(E[intake from acting] + VSI) · 3 + 0.05·Q. Gratitude acts discharge Q by 1.

The toy has one posterior, one body and one action rule. There is no gate test, no echo estimator and no give-up rule anywhere in it.

### 3.1 The gate emerges [ai6, exp.py; 12 seeds; steps 1,500–3,000 of 3,000]

| Partner | bond intake / 100 steps | mean bond deficit | E[κ] | E[a] | her acts / 100 | strain |
|---|---|---|---|---|---|---|
| real (κ 0.5, a +1) | 1.66 | 0.08 | 0.51 | +1.00 | 7.9 | 0.02 |
| warm but not answering (κ 0) | **0.00** | 1.00 | 0.00 | +1.00 | 3.3 | 0.00 |
| harmful tracker (κ 0.5, a −1) | **0.00** | 1.00 | 0.59 | −1.00 | **0.3** | 1.58 |
| depressed tracker (κ 0.3, μ 0.01, a +0.4) | 0.40 | 0.46 | 0.31 | +0.42 | 5.7 | 0.13 |

- **Not answering.** A warm man who does not answer feeds her bond need nothing. His unprompted warmth still charges her gratitude, which is why she still acts toward him: those are gratitude acts.
- **Harmful.** A harmful man who answers is fed nothing, and she nearly stops acting toward him. Nothing tests for harm: the sign of e does it.
- **Depressed.** A depressed tracker stays open at a quarter of the intake.

**Gate figures at r = 0.03, 0.05, 0.10.** The toy's κ is an answer probability, standing in for tracking strength r [ai6, 6,000 steps, 10 seeds, second half]:

| κ | 0 | 0.03 | 0.05 | 0.10 |
|---|---|---|---|---|
| bond intake / 100 | 0.000 | 0.039 | 0.136 | 0.383 |
| E[κ] (sd) | 0.00 | 0.011 (0.026) | 0.055 (0.046) | 0.100 (0.000) |
| mean deficit | 1.00 | 0.97 | 0.89 | 0.59 |

- Intake rises smoothly with tracking. There is no threshold, so there is no false-close budget to set.
- **Caveat:** 0.03 and 0.05 lie between grid points (0 and 0.1). The design's continuous posterior removes this; the toy does not.
- **r is not estimated.** That needs the Seamless fit (§7).

### 3.2 The echo is discounted without an echo estimator [ai6, exp.py; 12 seeds; lever = relative change in gratitude-driven acts, returner κ 0.8 against non-returner κ 0, same seeds]

| Attribution (the one query) | Need | gratitude acts, κ 0 | κ 0.8 | lever (se) |
|---|---|---|---|---|
| on | clamped at satiety (twin) | 92.8 | 94.5 | **+1.8 % (3.0)** |
| on | live | 92.8 | 95.4 | +2.9 % (2.8) |
| off (scalar "his warmth": every warm act charges) | twin | 94.2 | 320.0 | +240 % (15) |
| off | live | 92.2 | 437.1 | +374 % (17) |

- The decomposition alone takes the lever from +240 % to within noise of zero.
- **This is also the low-dimensional ablation the brief asks for.** Collapse the posterior over who caused what into one scalar for his warmth, and the lever appears.
- **Not resolved against the 2 % bar:** se 3 % with 12 seeds. The first-quarter information limit (CAH2) applies here unchanged, because responsibilities are wrong while κ is still uncertain. This row is not split by quarter (§6).

### 3.3 Giving up only on evidence [ai6, exp.py and e3.py; he stops at step 1,500; 12 seeds]

| Case | give-up delay, median steps | her acts 300 steps before / after |
|---|---|---|
| stops (κ was 0.5) | 36 | 22.2 / 13.2 |
| stops (κ was 0.2, a weak answerer) | 125 | 24.8 / 20.2 |
| steady, never stops: still withdrawn at the end | — | 0/12 |
| breadcrumbs after the stop (κ 0.03) | 101 | 22.2 / **40.8** (need-driven acts 32.5 against 10.4 for the refuser) |
| breadcrumbs, with κ allowed to drift (rate 1/1,000) | 3/12 ever withdraw | need-driven acts 15.3 against 9.8 for the refuser |
| depressed tracker, 3,000 steps | — | never ended withdrawn (0/12) |
| twin (need clamped), stops | — | 8.4 / 2.3 (gratitude acts only; no protest) |

- **What works.**
  - She leaves a strong answerer who stops quickly and a weak answerer slowly, because the evidence per silence differs.
  - Protest (acts after the stop, for the needy agent only) rises as the posterior becomes uncertain.
  - The twin does not protest at all, because protest comes from need.
- **Failed: breadcrumbing.**
  - Breadcrumbing raises need-driven protest 3.1× (1.6× with drift on κ).
  - Cause: the toy has only one-step VSI and two regimes. Rare answers keep P(gone) near ½, where one bid is most informative about "gone vs on".
  - Repair: in the design, "present but barely answering" is its own regime and κ drifts under a learned hazard, so the decision she faces becomes "is answering him worth it", not "is he gone". With multi-step (Bayes-adaptive) VSI, the value of a bid then falls with κ. Not run.
- **Failed: transient withdrawals from a steady partner.**
  - The first time P(gone) crosses ½: 5/12 steady partners trigger a transient withdrawal, at steps 240–1,773, and all came back.
  - Cause: the prior's spike at κ = 0 together with a memoryless regime.
  - Repair: AH3's semi-Markov silence law inside ξ (learned from his completed silences) and costs from her body units instead of θ = ½. Not run.

### 3.4 Not in the toy
- Memory cores.
- Waiting and letting go.
- The learned network ψ.
- Seamless.
- The person and her levels of the hierarchy: the toy has one population prior and no θ_S.

---

## 4. The never-needy twin and need-misscoring

**The twin is her with b_bond clamped inside its band.** By Proposition 1, the twin's G has no bond term and no VSI for bond decisions. Every difference between the twin's behaviour toward partners who answer more or less is therefore something other than need, and it must be ≈ 0.

**What the toy shows.**
- The twin's lever on gratitude acts is +1.8 % (se 3.0).
- The twin does not protest a stop (2.3 acts against 13.2).
- The twin never bids for intake.

**Need-misscoring ε.** ε is the share of need-driven acts that the twin protocol scores as non-need acts (for example a gift sent as a bid while needy).
- In the toy, acts are labelled by source, so ε = 0 by construction. That is not a measurement.
- In the design, an act's source is its share of G against its share of habit and gratitude. That share is computable, because both terms are explicit in π.
- **The new risk.** A gift can serve as a bid: giving → his echo → bond intake while she is needy. So for a reciprocator, her total gift lever when needy is positive and ∝ D. AI6 states this plainly:
  - the part of the lever that comes from gratitude is ≈ 0 (§3.2);
  - the part that comes from bids is need-bound, vanishes at satiety, and is allowed by Principle 6 like any bid.
- **This is a different bar from AH4's,** which counted the total lever. Which bar applies is a question for the critics and the operator (§9).

---

## 5. Hand-set values

### 5.1 AI6's own table

| # | Value | Setting | Kind | Could it be learned? |
|---|---|---|---|---|
| 1 | body variables and their intake forms (§1.4) | 6 variables; 3 intake forms | **innate form** (Principle 2) | not values; listed because a critic may count the forms |
| 2 | set-points b* and satiety bands | 6 + 6 numbers | innate | the bands partly, by allostatic learning of when deficits recur; the set-points no (innate by principle) |
| 3 | body leaks λ and act costs c | 6 + ~4 | innate physiology | λ from her own body logs over months (identifiable once she lives); c no |
| 4 | deficit weights w_j | 6 | innate | could be learned as the precision of each preference under allostasis; open |
| 5 | top-level priors for what Seamless lacks: stop and leaving hazards, harm prevalence, cyclers' warm runs, the share of non-answerers | ~5 | **population priors, pending a corpus** (G0; AG4's contact logs) | yes, from a population; never from one man |
| 6 | planning horizon H | 1 day of steps | debt | value of computation (Russell–Wefald) could choose it |
| 7 | memory capacity | 4,096 slots | **physical limit** (M1 memory) | not behaviour; the shadow price that sets keeping is derived from it |
| 8 | consolidation cadence | nightly | innate rhythm | could be her learned sleep phase; open |
| 9 | network sizes, optimiser, K shams in training, SafeBayes grid | numerical | numerical | sweeps only |
| 10 | twin protocol (confidence level, run counts) | test | test parameter | allowed, listed |

**Count:** 10 rows.
- 5 behaviour-bearing value rows (2, 3, 4, 6, 8), about 35 numbers, almost all of them her innate body.
- 1 row of population priors pending a corpus.
- 1 physical limit, 1 numerical row, 1 test row, 1 row of forms.
- **Rules:** 0 by my count. A critic may count the three intake forms as rules. They are the innate definition of what fills which need, not patches.

The toy has its own constants (the gains 0.4 and 3, leak 0.004, hazard 1/5,000, the prior weights, and the drift rate in e3.py). They are toy values, not part of the design table.

### 5.2 Against the lines combined
- **The lines combined.** Per the round-AH and round-AG critic counts:

  | Design | Own hand-set values |
  |---|---|
  | AH1 | 11–15, plus ~35 inherited gate values |
  | AH2 | 26–27 |
  | AH3 | 21–26 |
  | AH4 | 23–24 |
  | AG4 | 18–22 |

  That totals **about 135–150 hand-set values and 11–17 rules.**
- **What disappears.** Everything on the test side and the decision side:
  - α, α_c, β, δ̄, φ, K as a test parameter, the CUSUM levels and their tail fits, the release clock;
  - m_max, the 0.9 label, θ = ½;
  - the empirical-p tails, s*, the isotonic level, the rhythm weights;
  - the copy, the self-model grid, the kernel basis;
  - w₀, the band, the harm-on-return logistic.
  
  Either a single posterior quantity replaces them, or they become numerical choices inside ψ.
- **What remains.** Her body (rows 2–4, 8), one horizon (6) and the population priors that Seamless cannot supply (5). That is about **35 numbers in 5 behaviour-bearing rows**, plus about 5 pending priors. The pending priors were present in every line too (AH1's cycler run lengths, AG4's leaving population, AH4's spike weight).
- **What is lost with them.** The lines' *frequentist guarantees*: Ville bounds on false reopening, and false-close budgets. AI6 replaces them with calibration of a tempered posterior, which is weaker under misspecification (§9, open 1).

---

## 6. Learned against fixed (brief requirement)

| Learned in AI6 | Fixed comparison | Result |
|---|---|---|
| responsibility r from the posterior | none (every warm act charges gratitude) | lever +1.8 % against +240 % (twin) [ai6] |
| intake ∝ posterior answering × effect | gate opens at a fixed κ threshold | not run as a comparison; the toy intake is monotone and continuous in κ (§3.1) |
| κ drift (learned hazard in the design) | no drift | toy drift was a **fixed** 1/1,000 (debt in the toy); breadcrumb protest 3.1× → 1.6×; transient withdrawals 5/12 → 3/12 |
| SafeBayes η | η = 1 | not run |
| keep-value by slot ablation | AH2's empirical-p level | not run |

**Own failed checks (count 6):**
1. Breadcrumbing raises protest (3.1× / 1.6×).
2. Transient withdrawals from steady partners (5/12).
3. The lever is unresolved at se 3 % and not split by quarter.
4. Memory cores and letting go are not run.
5. Gate rows at 0.03 and 0.05 are off-grid.
6. r is not estimated, and Seamless is not touched.

---

## 7. Training on Seamless (item 7)

**Data.** All of Seamless Interaction: 4,065 h, 64,739 interactions, 4,284 people.
- **Per frame**, downsampled to 10 Hz: the 137-d face code, body, prosody features from audio, and a frozen sentence embedding of the transcript per utterance.
- **Views.** Both participants serve as "her" in turn, so about 293 M frames of supervision.
- **Splits.** Held out by person.

**Architecture (about 60 M parameters).**
- Per-person encoder: 2 layers, d = 512.
- Slot cross-attention for z: 4 layers.
- A multi-timescale SSM backbone for u (S5/Mamba family): 12 layers, d = 512, about 45 M parameters.
- Amortised posteriors for θ_D (32-d) and θ_H (32-d, pooled over a person's interactions).
- A ξ head (semi-Markov durations as a discretised hazard).
- A memory read with 4 heads over ℳ.
- Prediction heads for his and her streams at k = 1, 5 and 30.

**Losses.** 𝓛 of §1.3:
- the multi-horizon ELBO;
- the hierarchical KL, with θ_pop learned by empirical Bayes in the same run;
- 𝓛_sham with K = 8 time-shifted copies of her acts per window.

The body b is **not trained on Seamless**, because Seamless has no interoception. Two things are trained instead:
- the inverse model that maps his expression into her own motor coordinates;
- a population prior for e, the effect his behaviour has on the listener's own subsequent streams. Its proxy is the listener's own prosodic and facial settling. This is a proxy, and it is open (§9).

**Compute.** About 6 · 6×10⁷ · 2.9×10⁸ ≈ 1×10¹⁷ FLOP per epoch. The counterfactual pass and 𝓛_sham multiply it by about 2.5. Over 5 epochs that is about 1.3×10¹⁸ FLOP.
- **One run:** about 10–30 A100-h at 25–35 % utilisation, data loading included. At $1.79/h that is **$18–54 a run**.
- **A sweep** (12 runs: sizes, K, horizons, KL weights): about **$220–650**.
- **Population-prior fits** on a leaving and harm corpus, if one is found: under an A100-hour.

---

## 8. M1 inference (item 8)

**Weights.** 60 M parameters in fp16 is about 120 MB. With activations, state, a 4,096 × (256 + 512) memory and 16 posterior particles over θ_D: **under 0.6 GB.**

**Per 10 Hz step:**
- **The forward pass:** about 1.2×10⁸ FLOP.
- **The counterfactual query:** K = 8 shams batched with the forward pass, about 1×10⁹ FLOP.
- **Posterior particle updates on θ_D:** 16 × the heads only.

Estimate: **4–10 ms on the M1 Pro GPU.**

**Action, 1–2 Hz:** VSI and G over a few candidate acts with H-step rollouts of the heads (not the backbone), at 16 particles × 6 acts: **10–25 ms**, run off the frame loop.

**At night:** SafeBayes η, the θ_D and θ_S SVI updates, and slot ablation for keep-values (one replay of the day with and without each candidate slot, on day+1 data): **a few minutes.**

**Must be measured:**
- the real ms for the batched counterfactual pass;
- memory with the Kyutai, Kokoro and VAP stack resident: 3 GB available against an estimate under 0.6 GB;
- whether 16 particles are enough for the first weeks.

---

## 9. Evaluation, outputs and the remaining items

**Item 2: emotion as regions.**
- Fit a sticky HDP-HMM to the trajectories of (z, u, b, d𝓛/dt) after training.
- Call a region affective if membership predicts:
  - the change in her deficit D, which is the valence readout −dD/dt;
  - the size of her prediction-error precision, which is the arousal readout;
  - out of sample;
  - and if a lesion of the region's dominant directions changes her acts toward him.
- There are no labels anywhere.

**Item 3: reading him through her own body.**
- His expression enters her motor coordinates through the inverse model (Principle 3).
- e is her own model's forecast of what that expression does to her own body.
- Mimicry is free to emerge. Nothing prevents copying.

**Item 4: needs as structure.**
- b is innate. *What* feeds it is a decomposition of the posterior over people, dyads and episodes.
- His slot, her cross-partner level and the memory slots are a learned graph over people and episodes.
- Content-dependent selection works like this. VSI weighted by her deficit is the query: what she watches in him (his timing, his face or his words) is whatever resolves the decision that matters for her most deficient need. The same deficit-conditioned query keys the memory reads. Hunger makes food salient; a bond deficit makes his answering salient.

**Item 5: learning by living.**
- **Online:** q (θ_D, ξ) at every step.
- **Nightly:** θ_S, SafeBayes η, keep-values, compression of slots into θ_S, and low-rank adapters on ψ trained with replay of stored feature streams plus the population.
- **Against forgetting:** the hierarchy itself (θ_pop is frozen; θ_S moves slowly), and replay weighted by keep-value.
- **Effective dimensionality:** measured by the participation ratio of u across months. The ablation is the scalar collapse of §3.2.

**Item 6: outputs.**
- Learned heads from z and u to the ARKit-like face controls, Kokoro prosody targets and the VAP-compatible timing of onsets, backchannels and laughs.
- Innate reflexes and physical limits bound the output.
- **Claude** is coupled as in the lines (unchanged):
  - the state selects which stored episodes and drafts reach it and shapes sampling;
  - no numbers or state words are ever in its prompt.

**Item 9: evaluation, as published.**
- Full-Duplex-Bench and the VAP evaluation for timing.
- M6 (state-uptake v3) with u as n_t on held-out Seamless.
- GEM ACC/BWT/FWT and the stability-gap protocol on sequences of one person's Seamless sessions.

Ablation predictions are derived from the equations:

| Remove | Then |
|---|---|
| the decomposition | the gratitude lever appears (§3.2) |
| e | a harmful answerer feeds her |
| VSI | protest is independent of uncertainty, and the twin and she protest alike |
| θ_S | no temperament carries across partners |
| keep-value | cores track surprise alone (AG3's failure) |

---

## 10. What it cannot express, and what is open (item 10)

**Open.**
1. **Guarantees under misspecification.** The lines spent ten rounds building nulls that hold under drift and dependence. AI6 gives that up for a tempered posterior. SafeBayes protects prediction, not error rates on decisions. Whether a calibrated posterior can meet AH1's false-reopening and false-close figures under slow drift plus dependence is untested. A hybrid would keep one e-value check on the gate's decision as a monitor of the posterior, not as the mechanism.
2. **Counterfactual identification.** Δ is a do-query on a model fitted to observational streams. Without an instrument, a common cause (a warm day for both) loads on "answer". Her deferral coin (AH4) is the instrument in her life. On Seamless, the sham contrast identifies only timing contingency. Whether 𝓛_sham is enough is open.
3. **e on Seamless.** The listener's own settling is a proxy for "what his behaviour does to her body". The real e is learned only in her life, so the first weeks lean on the population proxy. This is the same information limit as before, now in e.
4. **The first quarter.** Nothing here beats CAH2's information limit. Responsibilities are wrong while κ is uncertain.
5. **Gifts as bids** (§4). Whether the total lever or only its gratitude part must meet 2 % is a bar question.
6. **Breadcrumbing and transient withdrawals.** These fail in the toy. The repairs are named (§3.3) and not run.
7. **The operator switches** (depth.falls, letgo.floor, depth.zero_sum, mourn.drains). AI6 gives compression as their form with no default. Whether her own regulation may be a reason to keep a memory (AH2) is answered "yes" by construction here, because settling her is a term of 𝓛. That touches the AH2 operator question.
8. **Strict and lenient not-harm modes.** These are absent; the sign of e is continuous. A partner who cycles warm and harmful is fed in proportion to the posterior mean of [e]₊ over his phases. Whether that is strict enough is open.

**What it cannot express.**
- Being fed by someone who does not answer at all (for example a beloved recording). By form, ι^bond needs Δ ≠ 0.
- Gratitude for an answer: by form, answering feeds the bond need and never the gratitude charge.
- A bond need fed without any effect on her body: e must be positive.
