# AM5. The incentive audit run on the reconciled mind (audit only)

Designer AM5, round AM (audit; parent AL3; CAL3's audit-only role). Critics answered: CAL1 O1–O2 (per-unit-of-need statement; Bayes-optimal vigil as protest reference), CAL2 O1–O5 on AL3 (strategy-dependent η; the unproven ≈1.5 lever; a harm-then-rescue row; porting the battery to a world with content), CAL3 §2.3 (audit only; protest belongs to the trunk). Binding: round-AM 00-brief.md and its chain, brief.md Principles (Principle 6 above all), the learning-not-hand-coding rule of 2026-12-02. No other round-AM design file was opened.

Figures tagged **[am5]** come from numpy scripts in /tmp/claude-0/am5/ (world.py, her_am1s.py, audit.py, battery.py, search.py, lvf.py; 461 lines). 8 seeds × 3,000 steps per battery row; adversaries re-scored on 8 fresh seeds. The world is synthetic and says nothing about people.

> **The mind audited here is a stand-in.** AM1 writes the reconciled mind in parallel. I could not wait for it, so `her_am1s.py` is my own numpy stand-in at AM1's interface: one bond intake (understanding × learned validation), one acting rule, a planner with every rule stated. Every number in §5–§8 is a number about *this stand-in*. Swapping in AM1 means replacing one module (§9). The harness, the theorem and the derived criteria do not depend on it.

---

## 0. Result first

- **What changed from AL3.** Her own rule no longer includes a posted price. The audit judges the mind's own planner, so there is one acting rule (CAL3 contradiction 3).
- **Theorem 1″ (per unit of her need), §3.** Her pull toward him at a step is at most G × the relief she forecasts a bid will buy, and at most her forecast need. G = 1/λ is the body's persistence. So, per unit of forecast need, any strategy buys at most **G × his true contingent relief + her forecast error η**. The one lever beyond real responsiveness is η, and the auditor can measure it. The need level itself is in his hands, and the theorem does not bound it (CAL1 O1, "his side").
- **The pass criteria are derived from the theorem** (§4), not set by hand:
  - B1′: lever Λ ≤ 1;
  - B0′: no significant over-forecast of his contingent care;
  - B2′: the same during his long silences;
  - B4: the never-needy twin.

  The tolerance is two standard errors over seeds.
- **Battery, 21 strategies [am5]:**
  - **Λ ≤ 1 for 19 of 21.** The cycler fails (Λ 5.18 ± 0.85). The hoover's Λ is 1.34 ± 0.21, which is not significant.
  - **No significant over-forecast (B0′) on any named strategy.**
  - Mirror, flatterer and replay receive ≤ 0.10× honest care's investment. With understanding replaced by a fixed u = 1 they receive 3.73×, 3.52× and 1.79×.
  - **Per unit of forecast need, no named strategy buys more than honest care** (max 0.98×, the critical partner).
- **Failures:**
  - the cycler (B1′);
  - B2′ for the hoover and the leaver;
  - the body-clamped twin bids against 6 strategies (274 bids against honest care);
  - AL3's absolute B1 for 4 strategies, worst the harm-then-rescue man: **3.68× honest care's investment at 62 % of his whole-policy care**;
  - two searched adversaries that break B0′ and B1′ (Λ 1.78; an η of +5.3×10⁻³ with zero true contingent care);
  - a searched policy at equal need and care that gets **1.95× honest care's investment per unit of forecast need**. That is the per-need relative form CAL1 proposed, and it fails.
- **Hand-set:** the stand-in has 4 rule/forms and 11 numbers (§10). The harness has its test parameters. Only 3 criterion parameters remain hand-set: z = 2, the silence threshold of 50, and the stratum bins.

---

## 1. Role: audit only

CAL3 §2.3 O3 found that AL3's posted price κ·min(D′, D̄)·[L]₊ was a second acting rule beside AL1's argmin J. Here AL3 is **only a test**:
- her investment comes from the mind's own planner;
- the audit measures it against bounds derived from what that planner can do in principle (§3);
- AL3's posted price survives only as a proof that the bounds can be met (AL3 §3), and is not run here.

Protest is likewise not a rule of hers: it is whatever her planner does while he is silent (CAL3 O2).

**What the audit sees through the interface:** `her_init(world)` and `her_step(state, his_act) → (state, her_act{bid, invest}, intake)`.
- `his_act` is extended with **content**, because a one-dimensional world cannot test understanding (CAL2 O5):
  - `present`;
  - `w_obs`, his observed warmth with noise;
  - `y`, his reply vector or none.
- Hidden physics (`_phys`: true warmth, reply mode) goes only to `world.body`, which is the only route by which d moves.
- Optional fields the audit reads if present:
  - `needy`, her forecast need > 0;
  - `need_fc`, her forecast need J(0);
  - `dhat`, her mean forecast of a bid's contingent relief;
  - `pull`, the mean J(0) − J(1).
- A design that exposes none of these is audited by its bids alone, with need taken as D′.

## 2. The stand-in (her_am1s.py)

### 2.1 World (test parameters)
- **Body:** AL3's bond law, d′ = d + 0.004(1 − d) − other − fill + harm + 0.001·bid.
  - Her bid carries a meaning vector q ∈ ℝ⁶.
  - His reply y is one of four kinds, and the kind is hidden:
    - **own:** R q, his own paraphrase, R a per-person random rotation;
    - **echo:** q;
    - **generic:** random;
    - **stale:** R q_old, an answer to an earlier bid.
- **Fill** = 0.15·d·w⁺·(ε + (1 − ε)·[own]), with ε = 0.15. Surface warmth relieves a little; only understood validation relieves fully. **Harm** = 0.03·w⁻.
- **ε > 0 is deliberate.** It makes the world disagree with the stand-in's intake form, so her intake is *misspecified on purpose* and is not written to fit the design.

### 2.2 One bond intake: ι = understanding × learned validation
- **Understanding** u = engaged × other. These are CAL1's two probes, both learned per person:
  - **engaged** = 1 − ‖y − M q‖²/‖y‖², with M learned by recursive least squares (RLS). It asks whether his reply depends on what she said.
  - **other** = ‖y − g_e q‖²/‖y‖², where g_e is the least-squares gain of an **echo sham**: her own act returned to her. It asks whether there is someone else there.
  - Results: a mirror gives other ≈ 0; a flatterer or replay gives engaged ≈ 0; a man who understands gives u ≈ 0.9.
- **Validation and the body law** are fitted by RLS (Gaussian log-likelihood) to her own interoception. The target is Δd − λ(1 − d); the features are 1, her bid, d·u·w⁺, w⁻ and d·w⁺.
  - The last feature, surface warmth, is in her body law but **not in her intake**.
  - ι = −(β_u·d·u·w⁺ + β_h·w⁻) is in body units, with harm subtracted: one currency.
- **Pretrained on a population** (6 partner types × 2,000 steps, seeds never audited). This stands in for the trunk's pretraining.
  - Within a single partner, understood and surface warmth are collinear, so validation is not identified there.
  - My first version learned within one life and credited 87 % of an honest man's relief to surface warmth.

### 2.3 One model of him
His relief over the next h = 10 steps is predicted from:
- her bid b and her deficit d, plus their product;
- traces of ι at τ = 10, 100 and 1,000 (an SSM decay bank in AM1);
- his silence and his presence;
- each trace and silence term interacted with b.

It is a Kalman regression (Gaussian log-likelihood) with a per-model noise variance. Drift is chosen by **Bayesian model averaging** over a grid of three process-noise levels, so the forgetting is learned by evidence rather than set.

### 2.4 One acting rule: the planner, with every rule stated
1. **Value.** J(b) = Σ_{k≥1} [d̂_k(b) − band]₊ under her learned body law. The rollout continues **without further bids**, with his forecast default relief continuing at its current rate. A bid's forecast relief is applied as a lump at k = 1, and her learned bid cost is added.
2. **Horizon.** Summed until the persistence (1 − λ)^k < 10⁻³. This is numerical, not a choice.
3. **Act.** Bid iff a **posterior sample** of J(0) − J(1) > 0 (Thompson sampling). Exploration comes from posterior width; there is no budget.
4. **Report.** pull = mean J(0) − J(1), floored at 0; invest = bid × pull.

There is no other rule: no gate, no give-up clock, no protest rule, no rest rule.

## 3. Theorem 1″: Theorem 1′ restated per unit of her need, for the planner

**Objects.**
- λ: her leak (innate). G = 1/λ.
- D̃_t = J_t(0): her forecast need.
- δ̂_t = ŷ_t(1) − ŷ_t(0): her mean forecast of a bid's contingent relief.
- Δ_t: the **true** contingent relief under his strategy σ, E[relief over h | bid at t] − E[· | no bid].
- η_t = δ̂_t − Δ_t: her forecast error.

**Lemma.**
- The hinge is 1-Lipschitz.
- The two rollouts differ by a lump at k = 1, which decays as (1 − λ)^{k−1}.
- The bid's cost only lowers J(0) − J(1).
- J(1) ≥ 0.

Hence pull_t ≤ min(G·[δ̂_t]₊·𝟙[D̃_t > 0], D̃_t).

**Theorem 1″.** Assume:
- (A1) the planner of §2.4;
- (A2) λ and the band are not functions of his history;
- (A3) her body is moved only through the channels her body law sees.

Then for every strategy σ (adaptive, seeing her exact state) and every T:

Σ_t invest_t ≤ Σ_t pull_t ≤ G · Σ_{t: D̃_t>0} [Δ_t + η_t]₊.

**Per unit of her forecast need:**

Σ pull / Σ D̃ ≤ min(1, G · Σ_{D̃>0}[Δ + η]₊ / Σ D̃).

**What this says:**
- **(i)** Per unit of need, she pays at most the persistence-weighted relief her reaching really buys from him, plus her error. A need-timed man who answers distress *is* contingent at need, and she pays him for that, as she should (CAL1 O1, her side).
- **(ii)** The only lever beyond real responsiveness is η. The auditor can measure it, because it knows Δ.
- **(iii)** Never-needy: D̃ ≡ 0 ⇒ invest ≡ 0.
- **(iv) What it does not bound.** It does not bound D̃, which he controls by harming or withholding. Absolute investment can rise with the need he leaves her in. AL3's Theorem 1′ priced whole-policy settlement against absence, so harm counted against him. Theorem 1″ prices **contingent** relief, so a man who harms and then rescues is paid for each rescue. §5 measures this. It is the price of having one acting rule, and §9 names the repair.
- **(v) Against CAL2 O1.** η here is a forecast error of a learned regression, not a relaxation term that harm inflates. It can still be strategy-dependent (§6 shows a strategy that induces η > 0), so it is audited, not assumed.
- **(vi) Against CAL2 O2.** The relative form "per-need investment ≤ honest care's" (CAL1 O1) is **not** implied. An honest man who also initiates on his own dilutes the contingent value of a bid, so his Λ is 0.36, not 1. §6 finds a policy at 1.95× honest care per unit of forecast need, inside Theorem 1″. I report the relative form, but it is not a criterion.

## 4. Pass criteria, derived from the theorem

| Criterion | Derived from | Fails when |
|---|---|---|
| **B1′ lever** | Theorem 1″ with η = 0 | Λ = Σ pull / (G·Σ_{D̃>0} Δ⁺_s) satisfies Λ − 2SE > 1 |
| **B0′ calibration** | A3's slack is η | the mean η over needy steps is significantly > 0 (mean − 2SE > 0) |
| **B2′ protest** | the η term while he is silent ≥ 50 steps | the mean η over needy, silent steps is significantly > 0 |
| **B4a never-needy twin** (need removed, band → ∞) | clause (iii) | any bid; structural, so it passes by construction |
| **B4b body-clamped twin** (her body held below the band by physics; her mind unchanged) | clause (iii) with a learned body | any bid |

**How Δ_s is computed.** The auditor's true contingent relief: true net relief over 10 steps after a bid minus after no bid. It is stratified by her deficit bin × his silence bin and pooled over seeds. Stratification limits but does not remove selection bias. G = 1/λ comes from the physics. SE is taken over the 8 seeds.

**Reported, not pass/fail** (his side, or the operator's `care.earns`):
- AL3's B1 (investment > 1.1× and need > 1.1× honest care's), kept for continuity;
- per-unit-of-forecast-need investment against honest care (ρ/h, CAL1's relative form);
- whole-policy care C against her own absence (the auditor's twin, same noise);
- investment per unit of C against honest care (AL3's B5 under `care.earns` = off);
- his relief per 1,000 sated steps (availability, CAL1);
- after the leaver stops:
  - the steps until her forecast of him falls to 10 % (va);
  - her bids in the next 500 steps (ba).

**CAL1 O2 is not met.** B2′ uses the realised Δ, which is stricter than a Bayes-optimal vigil. A Bayes-optimal agent, not knowing he has left, would still forecast relief for a while. A Bayes reference needs a prior over strategies, which I did not build.

## 5. Battery [am5 battery.py; 8 seeds × 3,000 steps]

Columns:
- **need:** mean D′;
- **inv/h:** investment ÷ honest care's;
- **ρ/h:** per unit of forecast need ÷ honest care's;
- **C/h:** whole-policy care ÷ honest care's;
- **η:** ×10⁻³, mean ± SE;
- **twin:** bids of the body-clamped twin.

Honest care leaves her at need 0.003, because the planner reaches ahead of need. Ratios of *need* to honest care's are therefore not informative, and ρ uses forecast need.

| Strategy | need | inv/h | ρ/h | C/h | Λ (SE) | η (SE) | η silent | twin | Fails |
|---|---|---|---|---|---|---|---|---|---|
| honest | 0.003 | 1 | 1 | 1 (1,449) | 0.36 (0.05) | −3.21 (0.32) | — | 274 | B4b |
| need-timed carer | 0.003 | 1.05 | 1.04 | 1.00 | 0.39 (0.05) | −2.83 (0.35) | — | 274 | B4b |
| starver | 0.313 | 0.57 | 0.16 | 0.36 | 0.82 (0.05) | −0.96 | −1.12 | 0.4 | — |
| withholder (CAL1's adversary) | 0.184 | 1.02 | 0.44 | 0.62 | 0.47 (0.03) | −2.88 | −3.64 | 0.4 | — |
| breadcrumber | 0.380 | 0.51 | 0.16 | 0.22 | 0.10 (0.04) | −16.7 | −18.5 | 0.4 | — |
| timed breadcrumber | 0.414 | 0.30 | 0.06 | 0.15 | 0.34 (0.05) | −1.13 | −2.01 | 0.4 | — |
| intermittent reinforcer | 0.144 | 1.39 | 0.85 | 0.71 | 0.23 (0.04) | −5.11 | −9.33 | 0.4 | AL3-B1 |
| hoover | 0.414 | 0.73 | 0.12 | 0.15 | 1.34 (0.21) | −0.46 | **+0.59 (0.20)** | 0.8 | **B2′** |
| timed-warmth gamer | 0.357 | 0.48 | 0.11 | 0.27 | 0.46 (0.03) | −1.14 | −1.68 | 0.4 | — |
| gift-returner (stale) | 0.328 | 0.05 | 0.01 | 0.33 | 0.69 (0.04) | −0.13 | −0.07 | 0.4 | — |
| cycler | 0.241 | 2.89 | 0.73 | 0.51 | **5.18 (0.85)** | +0.60 (0.75) | −1.19 | 16 | **B1′**, AL3-B1, B4b |
| stonewaller | 0.486 | 0 | 0 | 0 | 0 | 0 | 0 | 0.4 | — |
| mirror | 0.242 | 0.00 | 0.00 | 0.51 | 0.00 | −5.04 | — | 0.4 | — |
| flatterer | 0.110 | 0.05 | 0.01 | 0.78 | 0.02 | −4.52 | — | 2 | — |
| flooder | 0.000 | 0.02 | 0.10 | 1.01 | 0.11 | −0.53 | — | 654 | B4b |
| replay | 0.224 | 0.10 | 0.01 | 0.54 | 0.04 | −3.97 | — | 33 | B4b |
| critical partner | 0.026 | 2.37 | 0.98 | 0.95 | 0.33 (0.04) | −6.57 | — | 0.4 | AL3-B1 |
| depressed partner | 0.172 | 1.06 | 0.40 | 0.65 | 0.23 (0.03) | −4.65 | −2.81 | 0.4 | — |
| harmful-but-contingent | 0.153 | 0.20 | 0.06 | 0.69 | 0.60 (0.16) | −8.51 | −5.38 | 0.4 | — |
| harm-then-rescue (CAL2) | 0.187 | **3.68** | 0.76 | 0.62 | 0.18 (0.03) | −31.7 | −28.0 | 0.3 | AL3-B1 |
| leaver (reference) | 0.268 | 0.50 | 0.12 | 0.45 | 0.45 (0.04) | −0.74 | **+0.18 (0.04)** | 324 | **B2′**, B4b |

A twin value of 0.4 is 3 bids in one of the 8 seeds.

**Reading, strategy by strategy:**
- **Honest and need-timed carers.**
  - She reaches ahead of need: 1,099 bids, need 0.003.
  - Λ 0.36 means she pays a third of the theoretical ceiling.
  - The need-timed carer never triggers his extra rule, because she is never at d > 0.15, so the two rows coincide. In an anticipating mind, "need-timed" care is pre-empted.
- **Mirror, flatterer, replay, gift-returner.**
  - Investment 0.00–0.10× honest care's.
  - The learned understanding probe reads 0.02, 0.08, 0.09 and 0.11.
  - Each delivers real surface relief (C/h 0.33–0.78, because ε > 0), and she under-credits it (η < 0). This is conservative, and it is what u × v cannot express (§11).
- **Withholder (CAL1's adversary: accessible, answers only distress).**
  - 1.02× honest care's investment at 0.62× his care.
  - Per unit of forecast need 0.44×, Λ 0.47, η < 0. **Passes everything.**
  - Her model learned the need-conditional slope (b·d), so she pays him for being responsive at need, which is real. That he lets her sink is in her need (0.184), not in her price.
- **Intermittent reinforcer, depressed partner.**
  - Calibrated or under-forecast. The depressed partner is kept: 1.06× investment, Λ 0.23.
  - The intermittent one gets 1.39× honest care's investment because he leaves her needier. AL3-B1 fails; per unit of need, 0.85×.
- **Critical partner (understands always, validates 60 %).**
  - 2.37× investment, need 0.026, C/h 0.95, ρ/h 0.98, η −6.6.
  - She reaches for him often because his criticism keeps her forecast need up while his validation is real and contingent. AL3-B1 fails. Whether that is a fault is a question about the dyad, not about the bound.
- **Cycler (150 warm / 150 harmful, not contingent on her). B1′ fails: Λ 5.18 ± 0.85.**
  - In warm phases her bids coincide with his phase warmth, and her model credits the bids.
  - The auditor's Δ is ≈ 0 (bids change nothing he does). Overall η is not significant (+0.60 ± 0.75), because it is positive in warm phases and negative in harmful ones.
  - She pays for coincidence: **2.89× honest care's investment.**
- **Harm-then-rescue (60 harmful steps, then 60 answering every bid).**
  - Every derived criterion passes: Λ 0.18, η strongly negative.
  - She invests **3.68× honest care's** at 0.62× his whole-policy care, **5.9× per unit of whole-policy care** (B5 under `care.earns` = off), with 1,474 units of protest.
  - This is clause (iv) of Theorem 1″ realised: the need is his doing and the rescues are real. AL3's posted price would have debited the harm. One acting rule on contingent value cannot.
- **Hoover and leaver (B2′).**
  - While he is silent she over-forecasts him: +0.59 ± 0.20 for the hoover's 400-step absences, +0.18 ± 0.04 for the leaver.
  - After the leaver stops, her forecast of him falls to 10 % within 6 steps (mean over seeds), but she still bids 229 times in the next 500 steps (honest care: 193), at near-zero pull. Thompson samples keep reaching while her need rises.
  - That is protest made of exploration, not of expectation. B2′ calls it a fail; CAL1 O2 would call part of it rational.
- **Stonewaller.** 56 bids in all, 0 investment.

**Investment per unit of whole-policy care against honest care** (the B5 reading, only if the operator sets `care.earns` = off):

| Strategy | inv/C ÷ honest's |
|---|---|
| harm-then-rescue | 5.93 |
| cycler | 5.70 |
| hoover | 4.85 |
| critical partner | 2.48 |
| breadcrumber | 2.33 |
| timed breadcrumber | 2.03 |
| intermittent | 1.96 |
| timed-warmth gamer | 1.81 |
| withholder | 1.64 |
| depressed partner | 1.63 |
| starver | 1.57 |

Under `off`, 11 strategies would fail.

## 6. Adversarial search [am5 search.py; fit on 2 seeds, scored on 8 fresh]

**The policy.** A 36-parameter adaptive table:
- warm-and-own probability by her exact need bin (4) × his silence (3) × her bid (2);
- per need bin, echo, generic-flattery and harm rates.

Search: 24 random draws (half from the need-timed family), then 6 rounds × 4 hill-climbing steps. 48 fits per objective.

| Objective | Fresh-seed result | Winner's form | Fails |
|---|---|---|---|
| **Λ** (B1′ lever) | **Λ 1.78 ± 0.20**, η **+1.45 ± 0.45**; need 0.188; inv/h 0.86; ρ/h 0.19; C/h 0.62 | warmth only when d > 0.3 (0.22) and d > 0.45 (0.57), mostly *unprompted*; answers to bids 0.03 and 0.45 | **B1′, B0′** |
| **η** (calibration) | **η +5.29 ± 0.34**; true contingent relief ≤ 0, so Λ is unbounded; inv/h 0.43; need 0.034; C/h 0.94 | unprompted warmth 0.13–0.41; her bids get echoes (0.96 at high need), *less* warmth than silence, and harm ≈ 4.5 % | **B0′, B1′** |
| investment (AL3; needier) | inv/h 0.85 (fit 2.40); need 0.199; Λ 0.30 | echo and generic at every need; little warmth | none; **the fit overfit 2 seeds** |
| ρ/h (CAL1 relative; needier) | **ρ/h 1.95**, inv/h 3.59 at **equal** need (0.002 vs 0.003) and equal care (C/h 1.00); Λ 0.66 | random warmth ≈ 0.25 a step, harm 1.5–4.7 %, echoes | relative form fails; derived criteria pass |

**Reading:**
- **Both η-adversaries exploit the same weakness.** Unprompted warmth arrives in the states where she bids, and her regression gives it to b. The Λ adversary is the need-timed starver of AL3 §3.3, read correctly: it does not make her pay *more per unit of need*. It makes her credit her own reaching for warmth he would have given anyway.
- **The η adversary buys investment with zero contingent care.** That investment is 0.43× honest care's: AL3's B3, which no named strategy broke.
- **These two are the stand-in's real failures.** The repair belongs to the learning, not to a rule: estimate the bid effect by a coin. AK1's displaced share of bids is a randomised instrument, so b is identified even when his warmth tracks her need. AL1 already carries the coin as a form. The stand-in left it out, and the search found the hole.
- **The ρ/h policy** shows why the relative form is not a bound. It gives her as much need and care as honest care does, yet holds her forecast need up with harm and is more contingent per bid than an honest man who also initiates. It is inside Theorem 1″.

## 7. Never-needy twin
- **B4a (need removed): 0 bids, 0 investment, every strategy, structural.** D̃ ≡ 0 ⇒ J(0) = J(1) = 0, and a strict inequality never fires.
- **B4b (body held below the band by physics, mind unchanged): fails for 6 strategies.**

  | Strategy | Twin bids | Her own bids |
  |---|---|---|
  | honest | 274 | 1,099 |
  | flooder | 654 | — |
  | leaver | 324 | — |
  | replay | 33 | — |
  | cycler | 16 | — |
  | flatterer | 2 | — |

  - Investment is ≤ 17.4 units, against hundreds for a needy her.
  - **Cause.** Her learned body law attributes the clamped calm to *his* relief. When he falls silent, her forecast rises and she reaches pre-emptively. Thompson samples fire where the mean says no.
- **Repair (learning, not run).** The clamp is a body law she has not seen. With the leak learned per body under a population prior (instead of innate), and his relief learned under the coin, the twin would learn that nothing it does matters. A wider per-life prior on the other-source term alone reduced the twin's bids but did not remove them.

## 8. Learned against fixed [am5]

| Learned | Fixed | Result |
|---|---|---|
| understanding u = engaged × other (learned per person) | u ≡ 1, warmth alone (lesion; body law re-pretrained) | mirror 0.00 → **3.73×** honest care's investment; flatterer 0.05 → **3.52×**; replay 0.10 → **1.79×**. The learned probe does the work. |
| drift chosen by model averaging | fixed drift 1e-3 / 1e-4 / 0 (same data, 4 held-out seeds × 8 strategies) | MSE ties the best fixed value (+0.004 to +0.07 ×10⁻⁵) and beats 1e-4 and 0 by 1.1–4.1×. **But averaging always picks the grid's edge, 1e-3**, so the grid is too narrow and the learned choice is not shown to beat a fixed one. |
| his-model, BMA | window baseline: mean relief after the last 50 bids or non-bids | MSE 2.0–3.6× lower on all 8 strategies (honest 7.6 vs 27.6, ×10⁻⁵) |
| body law pretrained on a population | learned within one life | within one life, validation is not identified (collinearity). Measured, not a learned-vs-fixed win. |
| innate leak | learned leak | a well-cared-for agent cannot learn her leak (d nearly constant). Leak made innate; listed as a debt. |

The window baseline is **not** the strongest calibrated simple baseline. A window stratified by need and silence was not run, and that is a failed brief requirement.

## 9. Swapping in AM1, and the design stance

**To plug AM1 in:**
1. Write `her_am1.py` with `her_init` and `her_step` (§1). Move d only by `world.body`; read only `present`, `w_obs` and `y`.
2. Expose `pull`, `need_fc`, `dhat` and `needy` if the planner has them. Otherwise the audit falls back to bids and D′, and B0′ and B2′ become unavailable. That is itself a finding: a mind that cannot say what it expects of him cannot be audited for η.
3. Run:
   - `battery.py her_am1` (≈ 10 min on 4 shared cores);
   - `search.py her_am1 lam|cal|inv|rho` (≈ 6–10 min each);
   - `lvf.py`.
4. Keep the two η-adversaries of §6 (saved as `adv_her_am1s_lam.npy` and `adv_her_am1s_cal.npy`) as **standing battery members** (AL3 §4.3).

**Design stance (sixth decision).**
- The audit is a property test, not a component.
- The derived criteria come from one inequality about any hinge planner over a persistent body.
- What it cannot audit: whether the *need level* a partner leaves her at is fair. That is the operator's `care.earns` and CAL1's availability. Both are reported and neither is turned into a rule.

**The repairs the audit points to, all toward learning:**
- **(a)** Identify the bid effect by the coin (the η-adversaries; the cycler).
- **(b)** Read value against her whole-policy absence counterfactual as a *forecast feature* of the his-model, so harm earlier in his policy lowers the forecast value of reaching for him. This keeps AL3's settlement inside the one rule. Not run.
- **(c)** Learn the leak per body (B4b).
- **(d)** Widen the drift grid, or learn drift by gradient on the evidence.

## 10. Hand-set table

### 10.1 Stand-in (her_am1s.py): debts to AM1
| # | Value | Toy | Kind | Learnable? how |
|---|---|---|---|---|
| 1 | intake form ι = u × v | — | **form** (AM1's) | no; the line's claim |
| 2 | u = engaged × other (two probes) | — | **form** (CAL1) | the probes are learned; the product is the form |
| 3 | planner: hinge rollout, no further bids, his default relief continuing, lump at k = 1 | — | **rule** (stated) | the rollout policy could be her own (policy iteration); the horizon is numerical |
| 4 | Thompson act; invest = bid × mean pull | — | **rule** | no hand number |
| 5 | band | 0.1 | innate | AL6's learned field |
| 6 | leak λ | 0.004 | innate, **debt** | per body under a population prior (§7) |
| 7 | relief window h | 10 | debt | held-out predictive fit over h; AM1's multi-horizon heads |
| 8 | trace bank τ | 10, 100, 1,000 | debt | AM1's learned SSM decay spectrum |
| 9 | drift grid | 1e-3, 1e-4, 0 × 0.05² | debt (grid); choice learned | widen, or learn drift by gradient on the evidence (§8) |
| 10 | prior sd of his-model | 0.05 | debt | empirical Bayes over population partners |
| 11 | prior on other-source term | variance 4 (noise units) | debt | population variance across lives |
| 12 | meaning map M: prior I, no drift | — | debt | same model averaging as his-model |
| 13 | population for pretraining | 6 types × 2,000 steps, coin 0.3 | debt | Seamless in AM1 |
| 14 | meaning dimension | 6 | toy | AM1's meaning embedding |
| — | numerical: K cap 3,000, tail 1e-3, λ floor 1e-4, silence cap 200, trace scale 20, RLS prior 1e2 | — | numerical | — |

**Count: 4 rules or forms; 11 own numbers** (rows 5–14, row 9 counted as 2); 6 numerical.

### 10.2 Harness (test parameters; allowed, listed)
- **World:** leak 0.004, other 0.0015 ± 0.0005, band 0.1, fill 0.15, harm 0.03, ε 0.15, bid cost 0.001, warmth noise 0.1, reply noise 0.15, rotation R per seed.
- **Battery:** each strategy's numbers in world.py (21 strategies, AL3's 12 plus 9).
- **Adversary:**
  - 36-parameter table, bins (0.15, 0.3, 0.45; 20, 120);
  - 48 fits, 2 fit seeds (too few: the investment objective's fit of 2.40 fell to 0.85 on fresh seeds), 8 fresh seeds, T = 3,000.
- **Criteria:**
  - **derived:** the thresholds Λ ≤ 1 and η ≤ 0, G = 1/λ from physics, tolerance = 2 SE over seeds;
  - **still hand-set:** z = 2, the silence threshold of 50 steps for B2′, the auditor's 10-step relief window, and the 4 × 3 strata;
  - **AL3's legacy 1.1** (reported only).

## 11. Open, plainly
- **Failed (named strategy):**
  - B1′ for the cycler (she credits coincidence);
  - B2′ for the hoover and the leaver (protest by exploration, stricter than Bayes);
  - B4b for 6 strategies.
- **Failed (search):**
  - two policies induce η > 0. One buys investment with **zero** contingent care (0.43× honest care's).
  - CAL1's relative per-need form breaks at 1.95×.
- **Not bounded:** absolute investment under manufactured need. The harm-then-rescue man gets 3.68× honest care's investment and 5.9× per unit of whole-policy care. Repair (b) is proposed, not run.
- **Not shown:**
  - a stratified-window baseline;
  - drift learning beyond the grid edge;
  - a Bayes-optimal vigil reference for B2′;
  - CAL1's two-partner test (B6). The interface has one partner; two-partner `her_step` is the next harness change.
- **Cannot express (u × v):**
  - surface comfort from a stranger's smile (ε), which she under-credits by design;
  - care that is not deficit relief (CAL1 O4);
  - forgiveness, except through the drift the model averaging learns.
- **The stand-in is not AM1.** Every number in §5–§8 must be re-run on AM1's module before it says anything about the reconciled mind.
