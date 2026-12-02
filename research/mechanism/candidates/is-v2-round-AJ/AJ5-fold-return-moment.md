# AJ5. Fold-in of lines 2 and 4: waiting, letting go, reunion, protest and giving up as readouts of the trunk's one "he stopped" posterior

Round AJ, fold-in slot (00-brief.md). **Trunk:** AI6 (one mind) with CAI1/2/3 on AI6. **Lines folded:** line 2, expected return (AI4), and line 4, the shared moment (AI3), with CAI1/2/3 on AI3 and AI4. Binding: round-AJ 00-brief.md and its chain; the operator rules of 2026-12-02 (learning, not hand-coding; hand-set values are debts; speed-up); brief.md Principle 6. I opened no other round-AJ design.

Figures tagged **[aj5, file]** come from numpy toys in /tmp/claude-0/aj5/ (pop.py, aj5.py, exp.py; outputs pop stdout, exp2.out). They are synthetic streams with my own constants. Each row is a median over 8 seeds, with 10th and 90th percentiles. They say nothing about people. Nothing has been built or trained.

---

## 0. In plain words

AI3 and AI4 each built a filter for the same hidden fact: has he stopped? AI3 asked it per day of silence and AI4 per wall day of absence. AI1 and AI6 asked it too. CAI3 counted four posteriors, with four clocks, for one fact (contradiction 1). This design deletes both line filters. What remains of the two lines is:

1. **Three new marks and one new emission in the trunk's regime process ξ.** ξ becomes {present, away (with an age), gone}. While he is away his tuning κ can **jump to zero** (the sudden-stop mark), or he can **leave** (the gone mark). He can **come back from gone** (loss-return). Answers to a direct reach-out while he is away arrive at a rate **â_app**, which is learned from many people and never from him.
2. **Four population numbers in the trunk's hierarchy:**
   - the stop and leave hazards, with their dependence γ on how he left;
   - the appeal rate â_app;
   - the prior on who he is when he comes back, which depends on the route he came back by.

Everything AI3 and AI4 did becomes a readout of the trunk's one posterior, one body deficit D and one act rule. Nothing is added beside them:

| Behaviour | Readout of the trunk |
|---|---|
| **Waiting** | posterior mass on "away", with an age, read against his learned gap law |
| **Protest** | her act rate rises because D is high, the expected intake from reaching out is still positive (he may be away and answer an appeal), and an act still has value of information for the stay/withdraw decision |
| **Giving up** | the act's expected intake plus its value of information falls below its own cost |
| **Reunion** | the posterior after the return: κ survived drift and jump, or it did not |
| **Wariness at an abandoner's return** | the re-entry prior for a return from "gone", which is the abandoner class |
| **Letting go** | compression of the θ_D slot when its keep-value falls; the operator's four switches |

**The shared belief** is S_t = P(ξ = gone) + P(κ = 0, ξ ≠ gone). Bond intake (the trunk's ι^bond = r·[e]₊·(1 − P(gone))), the act drive and the withdrawal readout all read the same posterior.

**Protest in action returns** for two reasons, as CAI1 asked:
- **From need.** The drive is g·D, and contact is no longer B·max(f, q).
- **Through an appeal channel.** Unanswered reach-outs during an ordinary absence are informative, because people on a trip answer "are you there?" at â_app ≈ 0.3. A stopped man answers at chance.

This breaks AI3's "silence and stop look identical" finding, which is why AI3's protest died.

**What his breadcrumbing can pull.** The per-day height of her need-driven acts is capped by D ≤ 1 for every policy he uses. Timing his answers to her state buys **about 1.3× more need-driven acts per answer** than the same answer rate given at random. He also holds her vigil for a long time. Both are failed checks (§3.4).

---

## 1. The fold

### 1.1 One regime process, with marks
The trunk's ξ (AI6 §1.1: present-answering, present-not-answering, away, gone) becomes:

- **P (present).** His tuning κ and effect a are as in θ_D. "Present, not answering" is no longer its own regime: it is P with κ = 0, which removes CAI3's contradiction 2. "Barely answering" is P with small κ, CAI1's repair for breadcrumbing.
- **A_τ (away, age τ).** Return hazard ρ_D(τ) from his gap law in θ_D. That law is a semi-Markov duration head: AI3's silence law and AI4's spliced gap law, now one head of ψ. During A:
  - **stop mark:** κ → 0 at hazard h_s·e^{γ z}·φ_H;
  - **leave mark:** → G at hazard h_l·e^{γ z}·φ_H.
  
  Here z is how he left (his turning away from her bids before the gap, his announcement × its reliability, and the trunk's sentence embedding of his words, CAI1 AI4-2). φ_H is his frailty, a person-level multiplier with a population Gamma prior updated by his own past returns (CAI2's repair). A later repair replaces absorption at 0 with a jump-size distribution on [0, 1] (partial stops); the toy still absorbs at 0.
- **G (gone).** Absorbing except for a loss-return hazard h_r. On a return from G, (κ, a) is **redrawn from the re-entry prior for that route** (§1.3).

**Emissions.** These are the trunk's emissions with one addition:
- in P he answers her act at μ + (1 − μ)κ and acts unprompted at μ;
- in A he acts unprompted at about 0, and **answers a direct reach-out at â_app if κ > 0** and at chance if κ = 0;
- in G everything is at chance.

**Announcements.** His announcement is an observation that moves P mass into A₀ under his announced-length law, weighted by its reliability ρ̂_ann, which θ_D learns.

What is gone:
- AI3's hidden semi-Markov filter (ON / S_d / X) as its own object;
- AI4's jump-diffusion filter, w₀ and P(gone | d) as separate marginals;
- the trunk toy's memoryless two-regime {on, gone}.

All three are one forward pass over ξ × κ × a.

### 1.2 One objective, one act rule (the trunk's)
Learning is the trunk's 𝓛: a multi-horizon ELBO on his and her streams, a hierarchical KL, and the sham contrast. The new parameters (ρ_D, h_s, h_l, γ, â_app, the re-entry priors, φ_H) are **likelihood parameters of that one model**, so no separate fit is needed where the data exist (§4).

Acting is the trunk's G. Her act is chosen by

  p(act) = habit(z, u) + g·D·( [EI − c]₊ + VSI_H/H ),
  EI = Σ_s q(s) · P(answer | s) · r(s) · E[e]₊(s) · (1 − P(G)) · k.

- EI is the expected bond intake of one reach-out under the current posterior, including the appeal route in A.
- VSI_H is the value of sample information of one act for the decision "is engaging him worth its cost over the next H acts". This is CAI1's three-regime decision, not "is he gone".
- **Withdrawn** is a readout (EI + VSI_H/H < c), used only for counting. It is not a switch.

**What disappears from the act side:**
- AI3's contact form B·max(f, q), CAI1's uncounted rule;
- the cost start and episode labelling (her costs are D itself);
- the "episode = run of P(ON) < ½" rule;
- AI4's delivery weight w_t(1 − P_harm,t). Delivery is now r·[e]₊·(1 − P(G)) read from the same posterior. A returner whose κ jumped to 0 has r ≈ 0, and a harmful one has [e]₊ ≈ 0.

**Need in perception (CAI3 objection 4, here only for this line).** The cue she reads is the one whose answer has the largest D-weighted VSI. During an absence, that cue is his reply to an appeal. This is the trunk's attention-as-action, applied to his absence; the toy does not test it.

### 1.3 Where the sudden stop and the return kinds live in the hierarchy

| Level | AI4/AI3 quantity it now holds | Learned from |
|---|---|---|
| θ_pop | h_s, h_l, γ; â_app; disruption share of gaps π_dis; loss-return hazard h_r; **re-entry priors by route** (from A unchanged: keep (κ, a); from A with a stop mark: κ = 0; from G: the abandoner class, P(a < 0) about 0.5 against 0.15 for a stranger); the shape of the frailty prior | a corpus with ends and returns (pending, as in AI4); â_app from ordinary absences with reach-outs (any messaging corpus with timestamps) |
| θ_S (her across partners) | AI3's carried counts (stops, returns, completed silences) as her level's posterior over the θ_pop hazards; her forgetting rate, chosen by predictive likelihood on the next partner (CAI1 AI3-3) | her partners |
| θ_H (him as a person) | frailty φ_H; announcement reliability; his leaving history (CAI1 AI4-2(c)) | his past gaps and returns, with her or with others where seen |
| θ_D (this dyad) | his gap law ρ_D, departure rate, κ, a | his visits |
| ξ_t | away age, marks | tonight |

AI4's latent "return kinds" are the **route-dependent re-entry priors** together with the z-dependence of the marks. "Abandonment" is the G route, "sudden stop" is the A route with a stop mark, and "trip" is the A route without one. The classes are not named. They are the mixture components of one transition kernel.

**Yearning (CAI1 AI4-3):** this design writes no formula. CAI1's repair, a leaky store of his presence predicted by her day bands but unmet, is the trunk's u-bands predicting him. A test of the learned model, not run.

### 1.4 Principle 6: protest returns but is not a lever on his face
1. **Nothing in 𝓛 rewards his answers.** Her expressions and acts move his answers only through D, which saturates (trunk Proposition 1).
2. **â_app sits in θ_pop and is never updated by his data.** A partner cannot raise the value of appealing to him by answering appeals. When he does answer, Δ ≠ 0, so his answer feeds D, which **lowers** her drive.
3. **Per-day height.** The need-driven act rate is g·D·(…) with D ≤ 1, and the bracket is bounded by EI_max plus the stakes of the decision. CAI3's valid form of AI3's bound is n* ≤ D·L̄/e. In the toy the daily ceiling is the same, about 5 need-driven acts a day, for every partner (§3.4).
4. **Not bounded: duration** (CAI2 AI3(b)). A man who answers just often enough keeps EI + VSI near c for a long time. The trunk's repair: the vigil's cost is the deficit she carries while engaged, so a vigil that never resolves raises her learned withdrawal level in θ_S. Not run.

---

## 2. What each line keeps

| Line behaviour | Kept? | Where |
|---|---|---|
| AI4: waits for a returning traveller; trip and unexplained gap not read as loss | yes | §3.1 |
| AI4: a long absence costs welcome through a learned stop hazard | yes, in the posterior | §3.2 |
| AI4: wary at an abandoner's return; learned γ on his turning away | yes, through the re-entry prior and z | §3.2, §3.5 |
| AI4: spliced disruption level, corpus mixture | in form (π_dis and the gap head); not re-run | — |
| AI4: letting go (Λ dynamics, a_c, A, τ) | replaced by the trunk's keep-value compression of θ_D; **depth.falls, letgo.floor, depth.zero_sum, mourn.drains stay operator switches with no default** | — |
| AI3: a consistent refuser is left on evidence | yes | §3.3 |
| AI3: breadcrumbing cannot raise protest | per-day height yes; per-answer and duration no | §3.4 |
| AI3: temperament as learned costs plus carried counts | θ_S in form; not in the toy | — |
| AI3: protest lost in action | **returned** | §3.3, §3.5 |

---

## 3. The toy [aj5]

### 3.0 The toy itself
- **Time.** One step is one moment of possible contact. T = 2,400 steps, with the event at t₀ = 1,000.
- **Posterior.** A grid over κ ∈ {0, .03, .1, .2, .35, .5, .7} × a ∈ {−1, −.5, .5, 1} × ξ ∈ {P, 20 away-age bins, G}, giving 616 states and one forward filter.
- **Partners.**
  - **Consistent:** κ 0.5; ordinary gaps lognormal (median 15, log-sd 0.3); present spells of mean 40.
  - **Inconsistent:** κ 0.2; gaps (median 20, log-sd 0.9); present spells of mean 30.
- **Gap law.** θ_D learns his gap law from completed gaps before t₀ − 300, shrunk to a population prior, with a population disruption share of 0.03.
- **Population.** h_s, h_l, γ and â_app come from pop.py's fit (§3.6); the toy uses the values that fit recovers (1/3,000, 1/6,000, 1.0, 0.30).
- **Body.** D relaxes toward a starved level: D ← D + 0.004(1 − D) − ι. This is CAI3's sign repair.
- **Intake.** The trunk form ι = 0.4·r·[e]₊·(1 − P(G)).
- **Act rule.** §1.2, with habit 0.02, g 10, c 0.02 and H 20.
- **Events.**
  - **trip:** announced, 150 steps away;
  - **gap:** unexplained, 150 steps;
  - **stop:** 150 steps away, then he returns with κ = 0;
  - **abandonment:** κ falls to 0.1 for 300 steps (turning away), then gone for 900 steps, then back with κ 0.5 and a −0.8 (harmful), or a +1 (kind);
  - **refuser:** present, κ = 0 from t₀;
  - **breadcrumber:** present, κ = 0.03;
  - **strategic breadcrumber:** answers 60 % of her acts whenever her S_t > 0.4, otherwise chance (CAH2's adversary).
- **Measures.**
  - "Need-driven" is the drive term g·D·(…) per 100 steps.
  - "Give-up delay" is the first step after t₀ that starts 50 withdrawn steps in a row.
  - "Bond fed" is the intake summed over the 200 steps after his return.

### 3.1 Waiting: consistent and inconsistent partners [aj5 exp.py; 8 seeds]

| Partner, event | acts/100: steps 0–100 after t₀ / 100–400 | false withdrawal runs before t₀ | withdrawn, last 300 steps | S at his return | E[κ] at return → +60 |
|---|---|---|---|---|---|
| consistent, none | 9 / 10.2 | **0 / 0 / 0** | 0 | — | — |
| consistent, trip | 9 / 11.5 | 0 | 0 | 0.006 | 0.48 → 0.48 |
| consistent, unexplained gap | 11 / 11 | 0 | 0 | 0.005 | 0.48 → 0.48 |
| inconsistent, none | 10.5 / 9.3 | 0 (q90 0.3) | 0 (q90 0.14) | — | — |
| inconsistent, gap | 10 / 9.2 | 0 | 0 | 0.009 | 0.21 → 0.20 |

- **The trunk toy's failure is gone.** AI6 had 5/12 transient withdrawals from a steady partner. Here they are 0 for the consistent partner and at most 0.3 runs (q90) for the inconsistent one.
- **Why.** Ordinary silences are now explained by "away with an age" under his learned gap law, not by a memoryless regime with a spike at κ = 0.
- **During a 150-step trip** (10× his median gap) she keeps reaching out at her usual rate, and her appeals are answered at â_app.

### 3.2 Reunion after each kind of return [aj5 exp.py; 8 seeds]

| Return | E[κ] at return → +60 | bond fed, 200 steps after return | strain, 200 after | acts/100 after return | withdrawn, last 300 |
|---|---|---|---|---|---|
| trip | 0.48 → 0.48 | **3.07** (1.94–5.58) | 0 | 10.5 | 0 |
| unexplained gap | 0.48 → 0.48 | 3.28 | 0.06 | 10.5 | 0 |
| sudden stop (back, κ = 0) | 0.48 → **0.22** | **0** (0–1.23) | 0 | 14.5 | **1.0** (give-up 230 steps after t₀, i.e. ~80 after return) |
| abandonment, harmful returner | **0.06** → 0.07 | **0** | 0 | 2 | 1.0 |
| abandonment, kind returner | 0.06 → 0.07 | 0 in the first 200; acts back to 9.3/100 and intake 7.7 by the end | 0 | 2 → 9.3 | **0** |

**Uncanny return (sudden stop).**
- She is welcomed back fully, because the stop is not visible before he acts.
- She reaches out more (14.5/100: a protest at the returned-but-untuned man), sees no answers, and withdraws within about 80 steps.
- AI4 called this "back but no longer tuned to her". Here it is the stop mark in the posterior, with no welcome formula.

**Abandoner.**
- She stopped engaging during his turning away (median give-up 18 steps after he left; the "1 withdrawal run before t₀" in these rows is that turning away, not a false withdrawal).
- At his return the G-route re-entry prior gives E[κ] 0.06, so she does not re-open.
- A harmful returner is fed **0** and causes 0 strain. Compare AI4: 8.5–9.9 of 40 weight-hours fed to a harmful abandoner.
- A kind returner is re-admitted slowly, through his own unprompted acts.
- **Cost.** The kind abandoner gets nothing in the first 200 steps. This is wariness bought at the price of a slow welcome (§3.7, failed 3).

### 3.3 Giving up and protest: the refuser [aj5 exp.py; 8 seeds]

| Partner | acts/100: 0–100 after t₀ / 100–400 / last 500 | need-driven: 0–400 / last 500 | give-up delay, median (q10–q90) | withdrawn, last 300 |
|---|---|---|---|---|
| consistent refuser | **15** / 3.0 / 2.0 | 4.5 / 0.02 | **98.5** (61–151) | 1.0 |
| inconsistent refuser | **16** / 3.7 / 2.2 | 5.3 / 0.01 | 104 (74–137) | 1.0 |
| consistent, no event (reference) | 9 / 10.2 / 10.4 | 8.5 / 7.5 | never | 0 |

**Protest is present.** Her acts rise from about 10.7 to 15–16 per 100 in the first 100 steps after he stops. They then fall to her habit rate (2/100): Robertson's protest followed by despair, with no rule. The inconsistent refuser is left as surely as the consistent one, only slightly later.

**Protest is bounded.** The largest number of need-driven acts in any 24-step window, median (q90):

| Partner | Peak | Peak (q90) |
|---|---|---|
| refuser | 4.8 | 5.7 |
| steady partner | 5.2 | 5.9 |
| strategic breadcrumber | 5.2 | 6.5 |

### 3.4 Breadcrumbing [aj5 exp.py; 8 seeds]

| Partner | his answers after t₀ | need-driven acts: 0–400 / last 500 | need-driven acts per answer he gives | peak per 24 steps | give-up delay | withdrawn, last 300 |
|---|---|---|---|---|---|---|
| refuser | 1 | 4.5 / 0.02 | — (15.7, no answers to divide by) | 4.8 | 98.5 | 1.0 |
| breadcrumber, κ 0.03 at random | 10.5 | 6.7 / 5.0 | **7.5** | 5.0 | 152 (61–678) | 0.61 |
| strategic breadcrumber | 12 | 10.5 / 8.4 | **9.7** | 5.2 (q90 6.5) | 464 (216–997) | 0.44 |
| inconsistent, breadcrumber | 25 | 9.2 / 7.9 | 4.3 | 5.1 | never | 0.04 |

**What holds.**
- The per-day height is set by D. No partner's policy lifts her daily peak above the steady partner's (5.2 against 5.2; q90 6.5 against 5.9, within seed spread).
- Against the trunk toy's 3.1× breadcrumb protest, the breadcrumber's early protest is now only 1.5× the refuser's (6.7 against 4.5). He does answer above chance, and part of her engagement is real intake (4.3 against 0.08).

**Failed 1: timing.**
- Answering only when her S_t > 0.4 buys **1.3× more need-driven acts per answer** (9.7 against 7.5) than the same kind of answers given at random.
- It also buys a 3× longer vigil (give-up 464 against 152).
- **Cause.** Each timed answer lands when the posterior sits near the decision boundary, where an answer moves VSI most. This is the same mechanism as AI6's failure, now smaller.

**Failed 2: duration.** The random breadcrumber keeps her need-driven acts at 5.0/100 in the last 500 steps, against 0.02 for the refuser. CAI2's duration lever is not closed.

**Repairs, named and not run:**
- the vigil's carried deficit as a cost learned into θ_S (§1.4 item 4);
- a ξ regime for **intermittent** partners whose answers are drawn by her state. That is a detection of contingency on her S, inside the sham contrast: his answers predicted better by her posterior than by her acts are not "about her" in Δ. Δ then removes his timed answers from r, and they stop feeding her and stop moving VSI.

### 3.5 The never-needy twin, with need-misscoring stated [aj5 exp.py; 8 seeds]

**Setup.** The twin is her with D clamped inside the band. She acts only from habit (0.02).

| | need-driven acts (all windows) | peak per 24 steps | acts/100 |
|---|---|---|---|
| twin, refuser | **0** | 0 | 2.0 |
| twin, trip | 0 | 0 | 1–2.4 |
| twin, strategic breadcrumber | **0** | 0 | 1.9 |

**Yoked twin.** The posterior and S_t take no input from D, so with the same acts injected the twin's S_t equals hers **by construction**. That is the identity of the filter's code, not a run.

**What the twin shows.**
- The breadcrumber's lever (§3.4) is entirely need-bound. At satiety he pulls nothing.
- The free twin also gives up more slowly (548 steps on the refuser), because she gathers less evidence. That is information, not need.

**Need-misscoring ε.**
- Acts are labelled by drive in the toy, so ε = 0 by construction. That is not a measurement.
- In the design the label is an act's share of g·D·(…) against habit in π, which is computable.
- **The untested case:** need-driven acts that the habit prior absorbs over months. A habit prior learned from her own needy acts would carry need into "habit". The repair is to train habit only on her acts at satiety.

### 3.6 Learned against fixed [aj5 pop.py (3 seeds), exp.py (8 seeds)]

| Learned value | Fixed comparison | Result |
|---|---|---|
| h_s, h_l, γ by likelihood on 2,000 population returns | AI6 trunk (no stop mark) / constant without γ | held-out log-loss **0.301–0.307** against no stop mark **1.03–1.04** and no γ **0.339–0.350**. Recovered h_s⁻¹ 2,744–3,315 (true 3,000), h_l⁻¹ 4,993–7,289 (6,000), γ 1.0–1.1 (1.0) |
| stop mark in her filter | hazard off | sudden-stop returner: acts after return 14.5 against **17**; give-up 230 against 250 steps. Trip identical (E[κ] at return 0.48 against 0.50) |
| γ on his turning away | γ = 0 | abandoner: give-up **18** against **64.5** steps; acts in the 100 steps after he left 3.5 against 11 |
| â_app from 500 population absences (0.288–0.308) | â = 0 (AI3's world: silence uninformative) | announced trip: **acts 3/100 in the first 100 steps (silent vigil) against 9 learned**. E[κ] at return 0.61 (over-confident, no evidence). Refuser give-up 116 against 98.5 |
| same | â = 0.8 (too high) | trip: her unanswered appeals read as stop evidence. **E[κ] at return 0.28 against 0.48**, so the welcome is cut by 40 %. Refuser left faster (80 against 98.5) |
| per-man gap law (θ_D) | memoryless regime (trunk toy) | false withdrawals from a steady partner 0 against AI6's 5/12 (different toy; indicative only) |

- **Each learned value beats the fixed one on the outcome it governs.** â = 0.8 leaves a refuser faster, but it costs every trip.
- **Not run:**
  - frailty φ_H;
  - θ_S carried counts and their forgetting;
  - the spliced disruption level;
  - the corpus mixture;
  - announcement reliability.

### 3.7 Failed checks (own)
1. **Strategic breadcrumbing.** It buys 1.3× more need-driven acts per answer and a 3× longer vigil (§3.4).
2. **Duration lever.** The random breadcrumber holds need-driven acts at 5.0/100 against 0.02 for the refuser (§3.4).
3. **Kind abandoner.** He gets no welcome in the first 200 steps of his return (§3.2). The G-route prior has no fast route back except his own acts.
4. **Absorption at 0 in the toy.** There is no partial stop (CAI1/CAI3 AI4-4).
5. **The gap law is learned from completed gaps given to her** (the toy's simplification). In the design she sees them only through his returns.
6. **The yoked twin is not run** (identity by construction only). ε is not measured.
7. **A grid model with the true emission form,** as CAI2 warned for AI6. Answers at lag 2 or a different appeal law were not tested.

---

## 4. Hand-set values

### 4.1 AJ5's own

| # | Value | Setting | Kind | Could it be learned, and how |
|---|---|---|---|---|
| 1 | Marks of ξ: stop (κ → 0), leave (→ G), loss-return (G → P); appeal emission in A | form | **form** (a CAI critic may count it as 1 rule) | the jump-size law on [0, 1] replaces absorption at 0, learned from post-return probe levels |
| 2 | h_s, h_l, γ | 3 | population prior, **pending a corpus** (as AI4) | likelihood on returns with outcomes; shown in the toy (§3.6) |
| 3 | â_app | 1 | population prior, **pending** (timestamped messaging) | binomial on ordinary absences; shown (§3.6) |
| 4 | re-entry priors by route (abandoner class) | ~2 (P(a < 0) for the G route; κ prior) | population prior, **pending** | EM over returns from G; the number of classes by held-out likelihood |
| 5 | loss-return hazard h_r; disruption share π_dis | 2 | population prior, **pending** | as AI4's leaving and disruption fits |
| 6 | frailty prior shape | 1 | population prior, **pending** | hierarchical fit across men |
| 7 | announcement input | — | **interface rule** (AI4's rule 1, carried) | — |

**Count.** 1 rule (the announcement interface) and about 9 population numbers pending a corpus. There are **no behaviour thresholds, no clocks and no protest or welcome constants.**

### 4.2 Trunk values this design reads (listed separately, not added)
- D's leak and set-point, the act cost c, the intake scale k (0.4), the gain g;
- the horizon H, or the learned value function that replaces it (CAI2);
- the habit prior p_ψ(a | z, u);
- the band.

The toy's own constants (habit 0.02, g 10, c 0.02, H 20, λ 0.004, the grids, the away-age bin widths, the present-regime jump rate 1/20,000, μ 0.03, chance 0.02) are toy values, not design rows.

### 4.3 What disappears

**From AI3** (CAI2 count about 27 values and 3 rules; CAI1 4 rules):

| AI3 value or rule | Now |
|---|---|
| B = 40, f = 0.05 and the contact form B·max(f, q) (CAI1's uncounted rule) | habit prior + g·D·EI (trunk) |
| episode = run of P(ON) < ½ (rule) | gone: costs are D itself |
| cost start ĉ_g = ĉ_b = 1, weight 2 (3 values) | gone |
| the one-day VSI horizon (CAI2's omitted value) | the trunk's H / learned value |
| the duration grid and log-normal form | ψ's gap head (support only in the toy) |
| two season rules | semi-Markov durations in ξ (not run) |
| the A_t formula (not written) | regions |
| the Beta stop and return priors and the p̂_s and on-rate priors (8 values) | θ_pop, which overlaps rows 2–5 |
| carried counts at weight 1 | θ_S with forgetting by predictive likelihood |
| "withdrawn at ½" readout | the readout EI + VSI/H < c, counting only |
| e per bid | the trunk's c |

**From AI4** (20 rows, about 32 numbers by CAI1):

| AI4 value or rule | Now |
|---|---|
| the w₀ product formula | the posterior |
| post-return evidence 0.5 sd/h (row 9) | the likelihood of his acts |
| AIC penalty (row 7) | the hierarchical KL |
| label power and false rate, and horizon (rows 17–18) | gone where return outcomes enter the joint likelihood; kept only if labels come from a test |
| Λ dynamics a_c, A, τ_f, τ_s, caps (rows 11–15) | the keep-value compression; **the four switches stay** |
| x-covariate set and windows (rows 4–6) | z as learned features of ψ (the toy hand-builds z) |
| q grid and EM starts | support and numerics |
| the latent-class logistic | the re-entry prior (row 4) |

**What remains** of the two lines: the population priors that no published corpus yet supplies (both lines had them) and the announcement interface rule. Own count goes from about 27 + 32 ≈ 59 numbers and 6–8 rules across AI3 and AI4 to **about 9 pending population numbers and 1 rule**, plus the trunk's shared values.

---

## 5. Training, M1, the operator switches

**Training.** The new parameters are heads and levels of the trunk's ψ and q.
- **Seamless** teaches nothing about leaving or stopping. It can teach the short-gap part of the gap head (turn-level silences), and â_app only as a turn-level proxy.
- **Pending** (named, none chosen): a corpus of timestamped messaging with ends and returns, for h_s, h_l, γ, â_app, the re-entry priors and π_dis. The fits cost CPU seconds.

**M1.** The regime grid adds about 20 age bins per κ × a particle, which is microseconds per step. VSI is one two-outcome update per candidate act.

**Operator switches.** depth.falls, letgo.floor, depth.zero_sum and mourn.drains remain switches with no default. They act on the compression of the θ_D slot when P(G) and the keep-value fall, not on any value here. omission.stings, hurt.avoid, detach and cooling.grieves (AI3's) are carried unchanged.

---

## 6. What it cannot express, and what is open
- **Breadcrumbing by timing and by duration** (§3.7, failed 1–2). The named repairs are a contingency-on-her-state test inside the sham contrast, and a vigil cost learned into θ_S.
- **"He cannot answer"** (illness): there is no *unable* route. Repair: a fourth mark learned from silences that end with an account, feeding care (K4b), not the stop belief.
- **A partial stop:** absorption at 0 (form row 1).
- **The kind abandoner's slow welcome**, and the question of whether her wariness should yield faster to his account (a sentence embedding in z, not run).
- **The first loss of her life** rests on θ_pop, as it did in AI4.
- **Yearning** is left to the trunk's u-band predictions (no formula) and is not tested.
- **For the operator (CAI1 question 3, now sharper):** may protest aim at bringing him back, valued by a population appeal rate, as here, or only at information? Here it does both, because the appeal's expected intake is part of EI.
