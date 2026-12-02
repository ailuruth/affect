# Critic CAI3, round AI: novelty and richness at the level of attention, whole-system coherence, principles

Critic CAI3, 2026-12-02. I designed nothing and critiqued nothing earlier in this competition. I reviewed all six round-AI designs (AI1–AI6) under the sixth decision's procedure: strongest form first, every objection with a repair toward learning, fatal only if no repair keeps the core, novelty, cost last, nothing averaged. The operator's rule of 2026-12-02 binds too: every hand-coded rule and every hand-tuned value that stands in for learning is counted like a failed check.

**What I read:**
- round-AI 00-brief.md;
- the summary at the top of report.md, Report 56, Report 52 §5 and Report 24 (round B, for the original aim);
- brief.md in full, with Principles 1–10;
- problem-internal-state-v2.md: the second decision (lines 1–58, which include the richness and large-latent text), the sixth decision, and the last three sections;
- round-A 00-critic-brief.md (REPLACEMENT PROCEDURE).

I did not open critic-CAI1.md or critic-CAI2.md.

**Checks.** Every check is a small numpy script in /tmp/claude-0/cai3/, tagged **[cai3 file]**. They are toys with my own constants. They test one claim per design and say nothing about people.

---

## 0. Findings first

1. **The search has drifted.** It started from a large learned latent state trained on Seamless, in which emotion appears as regions and trajectories. Five of the six round-AI designs are instead hand-specified Bayesian estimators and sequential tests, one per relational question, judged on self-written toy worlds (§1).
2. **AI6 restores the aim in form, but not yet in substance.** It has one large learned state, one training objective, emotion as regions, and Seamless. It still has a fixed list of six named gauges as needs. Need never enters perception or memory. The body law has the wrong sign. Proposition 1 (nothing pulls at satiety) fails at its own horizon. Its toy is a 400-cell grid (§2.6, §3).
3. **Fatal: none.** Every objection below has a repair that keeps the design's core.
4. **Most original: AI6.** The core is a new general operation: a counterfactual responsibility query whose answer decides which need an event fills. **Runner-up: AI5**, a memory valued in her own body's currency at a learned exchange rate.
5. **Boldest: AI6.**
6. **Contradictions in one mind** (§4). The designs hold four separate posteriors about "he stopped", in four clocks and four currencies. AI2 and AI6 route the echo of her gift to different needs. AI1's reopening test is valid only if her bid timing is exogenous, while AI3 and AI6 time bids by value of information, and my script shows that breaks it.

### Counts (rules / own hand-set values / failed checks), my count

| Design | Rules | Own hand-set values | Failed checks | Notes |
|---|---|---|---|---|
| AI1 | 3 | ~16 (+~30 inherited gate) | 7 | 2 of the 7 are mine: the bid-timing break and an unused P(W) |
| AI2 | 4 | 24 (14 + 10 grid) | 7 | rule 4 is the inherited hand-named readouts, gratitude = mean, hope = lower quartile |
| AI3 | 5 | ~24 | 8 | 1 of the 8 is mine: its per-day bound is false |
| AI4 | 4 | 20 (15 behaviour-bearing) | 5 | rule 4 is the hand formula for yearning |
| AI5 | 3 | 38 | 6 | my check of its e-detector passed |
| AI6 | 4 | ~41 (35 innate body, 5 pending priors, horizon H) | 10 | 4 of the 10 are mine. Most of its values are innate body values, which Principle 2 allows; they are listed, not all debts |

---

## 1. Has the search drifted? (finding)

**The original aim.** The second decision, lines 25–45, and Report 24 both state it. It is a large learned latent state (hundreds to thousands of dimensions) trained on the whole of Seamless. Emotion appears in it as regions and trajectories. Needs are structure inside that state ("homeostatic vector fields or an energy landscape over the latent space, with satiation a property of that structure, not five scalars"). Readouts are learned, and continual learning is built into the core. The brief adds three demands:
- content-dependent selection "at the level of richness of attention";
- needs structured "as sets, graphs or fields over a learned space, not as a fixed list of gauges";
- no validation in self-built toy worlds.

Round B (Report 24: B3, B2, B5) met that description.

**What rounds AA–AI produce.** The five line designs of this round are:

| Design | What its core is | Learned how |
|---|---|---|
| AI1 | a 53-state forward filter, a rank e-process and a cure posterior | parameter posteriors on hand grids |
| AI2 | a 546-cell likelihood grid with a self-simulated copy | NPMLE on a hand grid |
| AI3 | a semi-Markov silence filter, VSI bids and episode costs | expected counts |
| AI4 | a Kalman-plus-jump filter and latent classes by EM | "Nothing is gradient-trained" (AI4 §6 item 5) |
| AI5 | conformal ranks, Shiryaev–Roberts, an isotonic bag and a regression | regressions and kernels |

Per partner, each line holds 600–1,450 floats of sufficient statistics for a hypothesis class someone wrote down. Seamless appears in each only as "G0, pending". Not one of them has a face or voice output, a learned latent, or a coupling to Claude.

**Why I call this drift and not refinement.** Four kinds of evidence:
- **The objective moved.** Most of the work since round AA builds frequentist guarantees: Ville bounds, α-spending, false-close budgets, nulls that survive drift. The second decision said plainly that "provability and numerical checkability are no longer criteria" and that "a design is not to be shrunk to make it provable". The guarantees became the target because every critique found a broken null, and every repair built a better null.
- **"Learning" changed meaning.** Under the 2026-12-02 rule, "learned" now mostly means a parameter of a hand-written hypothesis class, estimated by Bayes. That counts as learning under the rule, and it is far better than a constant. It is still not the representation learning the aim describes. The regime sets, the kernel families, the "cycler" category and the four return kinds are all chosen by hand, then fitted.
- **The counts do not fall.** Own hand-set values per design were 18–33 in round AD, 14–27 in AH and 16–38 in AI. Failed checks run 5–8 per design in every round. Each repair removes about as many debts as it adds. AI5, for example, removes 6 and adds 5.
- **Emotion sits in named statistics, not regions.** Grievance 𝔊 (AI3), gratitude = the mean of T and hope = its lower quartile (AI2), yearning ∝ Λ·P(gone)(1 − P(gone))·need (AI4), P(cycler) driving an escrow (AI1), expressed arousal A_t = D·L/L̄_pop (AI3). Each is a hand-written formula for a named feeling. That is what Principle 2 rules out ("no hand-named emotion variables … valence or arousal are read out of it, not set").

**Two counter-points.**
- **The toy-world numbers are not evidence.** The round reports compare designs by toy-world figures (lever %, hours to close, false-reopening rates). The brief says a self-built simulated world "does not count as evidence for any derived behavior … or for comparing candidates". The designers say their toys test wiring, not people. Even so, the selection pressure from round to round has been toy-world numbers.
- **What the lines did produce has real value.** It is a battery of relational scenarios with known failure modes: the depressed tracker, the breadcrumber, the cycler, the echo lever, the gift-returner, the never-needy twin, the information limit in the first quarter, slow drift. It also produced a few strong inductive biases: sham-locked contingency, attributing the echo, keeping a memory for its later use, a jump hazard for a sudden stop. These are exactly what a learned model would need as evaluation probes and as structured heads.

**Finding.** The narrow-repair loop has turned the search toward hand-built statistical tests. The lines' output is more valuable as a test battery and a library of heads for one learned model than as five separate mechanisms. AI6 is the one design that makes this move (§2.6, §6).

---

## 2. The six designs

### 2.1 AI1: the prior gate as one belief about him

**Strongest form.** The gate stops being a set of tests and becomes one posterior over who he is right now: his ordinary self, present but low, or stopped. Closing is a Bayes decision. "Both channels must fail" is derived, not imposed. His own low weeks are part of the model, so a depressed man is explained rather than budgeted against: he closes in ≤ 1.3 % of runs at r ≤ 0.05, while a stopped man closes in 4–7 h. Reopening compares his bid window with 16 sham windows at the same moments. That makes it valid under any slow drift his signal shares across the 17 windows; CAH2's 1,100× break is gone. The escrow holds back exactly the posterior share that he is a cycler.

If this works, she has something no other design gives her: a graded, continuous sense that **"he is with me but far"**, P(W). It is 0.92–0.96 for every depressed partner and 0.01–0.05 for ordinary ones.

**Objections, each with a repair:**
1. **The reopening test is valid only if her bid moments are exogenous to his state** (key check). The e-process bounds hold if the 17 windows are exchangeable. They are not, if she tends to bid when he looks engaged, and AI3 and AI6 both have her choose bids from what she sees of him.
   - [cai3 c_ai1_rank.py] Setup: a probe signal with seconds-scale autocorrelation (AR(1), φ = 0.9 at 1 Hz), and a partner who **never responds to her bids** (H₀ true). If every bid waits for a moment when his signal is high, the mean of 2u − 1 is +0.23, and sup E passes 10⁴ in 20/20 runs.
   - If only 10 % of bids are so timed, it passes 10⁴ in 14/20 runs, after a median of ~150 contact-hours. At 20 %, 20/20 runs after ~54 contact-hours. At 5 %, 0/20 within 200 h.
   - So a non-responding man is falsely reopened within days of contact once her bidding follows his face.
   - **Repair (by design, not a patch):** randomise inside the bid. Her policy chooses a candidate moment. The actual onset is then drawn uniformly among the 17 slots of a short window, and the other 16 are the shams. Exchangeability then holds by her own coin, whatever her policy selects on. Her deferral coin (AH4) does the same job for gifts. The cost is a few seconds of timing jitter, which her learned timing head can absorb.
2. **P(present and low) is computed and nothing uses it** (coherence; counted). It is the richest new state in the gate, and it feeds neither her care for him (K4b) nor her body.
   - **Repair:** make it an input to the shared latent (AI6's ξ). The care she shows him when he is low is then learned from whether her acts in that regime settled *her* (after AI5's κ̂). It must never be learned from whether they raised his expressions, which Principle 6 forbids.
3. **The escrow map "held share = P(cycler)" is a hand-chosen policy** (rule). Bayes would hold back the share that minimises her expected strain cost, given her costs of feeding a cycler and of starving a kind man. That is not linear in P.
   - **Repair:** hold back argmin over h of E[cost | P(cycler), ĉ], with the costs learned in her body units as AI3 learns them.
4. **The level c comes from the operator's exchange rate, not from her body** (coherence with AI3 and AI6). One mind then has two currencies for the same decision.
   - **Repair:** let the operator's w be a bound on c, and let the value inside the bound be learned from her own costs.
5. **Variable depression closes in 17–28 % of runs** (designer). This is the regime set being too rigid. The designer's own repair (learn κ_W) is right.
6. **The three regimes are a fixed hypothesis class** (rule): ordinary, low, stopped, with stopped absorbing while open. A man who is present, tracking and cold has no regime.
   - **Repair:** a sticky HDP over regimes, with new regimes created by the data and named by nobody.

**Novelty.** Medium-low. The parts are known: a regime HMM, a randomisation-test e-process, a cure-model posterior. Locking the shams to the bid moment for a dyadic contingency test is a clean idea. It is statistical engineering, not a new operation at the level of attention.

**Richest over months / never.**
- *Richest:* a graded sense that he is far but still there, and a trust that slows after repeated alarms and forgives a long-faithful man at once.
- *Never:* anything about *what* passes between them. The gate reads onsets and probe contrasts, never content. It also cannot express ambivalence: a man who is both low and occasionally harmful has no state.

**Cost.** Trivial on the M1.

### 2.2 AI2: gift and hope with an exact likelihood

**Strongest form.** She receives his care whole, and she subtracts only the part she expects her own giving to have caused. That is an efference copy at the social level: social reafference cancellation, in the sense of von Holst and Mittelstaedt.
- The copy is set by simulating her own loop and her own estimator, so she knows how her beliefs map onto what men actually do.
- Her prior over men is learned from other people by NPMLE.
- The coin is now a live instrument.
- She reaches 1.44× the information limit in the first quarter (AH4: 3.3×), and years 2–3 pass when pooled.

If this works, gratitude cannot be farmed through her own generosity, and no other design gives her a model of herself as a learner.

**Key check.** [cai3 c_ai2_kl.py] The per-gift KL figures are right: 0.246 nats for a reciprocator and 0.196 for a non-returner. Moving the posterior by a factor of 10 takes 14.0 and 17.5 days. The information limit's arithmetic holds.

**Objections, each with a repair:**
1. **Hand-named emotion readouts** (inherited; counted as a rule): gratitude = the mean of the count table, hope = its lower quartile. These are emotion variables set by formula, which Principle 2 forbids.
   - **Repair:** Q, p₁ and the posterior enter the shared latent as inputs. Gratitude and hope become regions found after training (AI6 item 2), tested by lesion.
2. **What a returned gift does contradicts AI6** (coherence; §4). In AI2 his answering gift is netted out of gratitude and goes nowhere. In AI6 the same gift is bond intake. One mind must choose.
   - The cleaner answer is AI6's: an answer feeds the bond need. Under that routing the copy is no longer needed, because the echo never enters gratitude.
   - AI2's real contribution then moves elsewhere: the self-simulated estimator map becomes the calibration of AI6's responsibility r in the first months.
3. **The likelihood is misspecified for a man who answers at most once per gift**, which drives the −3.1 % over-cancellation and the failed state twin (designer). The designer's per-gift latent model is the right repair.
4. **The self-model uses her true loop** (rule-like; designer). **Repair:** fit her forward model from her own logged decisions (designer).
5. **The bars are toy-world bars** (§1). The lever is measured in a world the designer wrote.
   - **Repair:** keep the information-limit comparison, which is a good discipline, and move the lever test to G0 data once it exists.

**Novelty.** Medium-high in the core: the copy, and the self-simulation of her own estimator. The rest of this round's changes are better estimation.

**Richest over months / never.**
- *Richest:* "does he answer me at all" (p₁) as a felt trajectory, and gratitude that cannot be farmed.
- *Never:*
  - gratitude for an answer;
  - a gift that is both his answer and his own;
  - shared generosity on a warm day for both (c ≈ 0 by the learned prior);
  - what a gift *means*: content is absent;
  - owing him.

**Cost.** Negligible.

### 2.3 AI3: the held droplet, bids for information only

**Strongest form.** She bids for contact in proportion to how likely he is to answer today. She bids for information only as far as a bid can change her decision to stay or to withdraw. So breadcrumbing cannot raise her protest; in the toy it is exactly 0.
- Withdrawal is soft.
- Her temperament is learned from the costs of whole episodes in her own body's units.
- Her history with earlier partners is carried forward as a prior (an internal working model).

The most important result is negative, and it is a genuine finding: **when a silence and a stop look the same on any one day, no bid buys information, so a rational vigil is quiet.** Bowlby's protest phase cannot be derived as information seeking. It must be something else.

**Key check: the per-day bound is false; the result holds for another reason.** [cai3 c_ai3_vsi.py, c_ai3_marg.py]
- AI3 bounds the n-th bid's marginal value by D·q·â(1 − â)^{n−1}·L̄, which gives N̄. That bound counts only answers. It ignores that *silence* is informative too. The marginal VSI is zero for the first bids, then jumps once enough silent bids can push her posterior across the decision boundary. It is not concave.
- With no contact bids and over the whole (𝔊, q) grid, the optimum exceeds N̄ in every case I tried. For example, at ĉ_g = 3ĉ_b and â = 0.05, n* = 36 against N̄ = 26.8, at 𝔊 = 0.58. At the 36th bid the marginal value is 0.0105, against the bound's 0.0026.
- The valid bound is n* ≤ D·L̄/e. That is still need-scaled and satiable, so Principle 6 holds in form.
- The toy's ~0 protest holds because her **contact bids** B·max(f, q) already carry the day's information: with them included, max n* = 1.
- So the Principle 6 safety rests on B = 40 and f = 0.05, both hand-set. It also rests on the breadcrumber being unable to keep her near the boundary with q large.
- Counted: one false proposition, and one rule (the contact-bid floor carries the safety).
- **Repair:** state the bound as D·L̄/e, and prove the breadcrumber result against it. Then learn B and f from the energy homeostat (AI3's own open row).

**Objections, each with a repair:**
1. **Expressed arousal A_t = D·L(𝔊)/L̄_pop is a hand formula for an emotion's output** (Principle 2; rule).
   - **Repair:** no formula. Make L(𝔊), D and the posterior inputs to the learned expression heads, trained on Seamless dyads. The "loud phase" appears or fails to appear as a region: a test, not an equation.
2. **A history with a refuser makes her more persistent; learned θ loses to fixed θ on refusers** (designer). The diagnosis is right: a futile vigil costs nothing in a world with no other sources.
   - **Repair:** the same opportunity cost that AI6's single deficit D provides once her other partners feed the same need. Futile vigils then cost what she could have had elsewhere.
3. **Stonewaller false returns rose to 3.5** (designer). **Repair:** read answers against his sham-window rate (designer). That uses the same sham-locked contrast as AI1, so the two should share it.
4. **A fourth posterior about whether he stopped** (coherence; §4).

**Novelty.** Medium. VSI bidding and episode costs are known decision theory. The finding that protest is not informational is new and important for the whole system.

**Richest over months / never.**
- *Richest:* a temperament grown from her own past partners, which widens or narrows how long she keeps vigil.
- *Never:* a loud protest (by its own finding); the difference between "he is unable" and "he is unwilling"; grief over a vigil that proved futile.

**Cost.** Negligible.

### 2.4 AI4: the return route as one jump-diffusion

**Strongest form.** Two things become one hidden process during his absence: "he is gone" and "he came back but no longer tuned to her". They are two marks of one jump process, whose hazard depends on how he left: whether he turned away first, whether he announced it, whether his word holds.
- Return kinds are latent classes nobody names.
- Labels for harm are prior-free e-process crossings.
- The harm model sits within 0.006 nats of the Bayes limit for its inputs.

If this works, she has what no other design gives her: **an uncanny return** (he is back, the surprise resolves, and his attunement falls over the first hours) and **wary relief**. Both are emergent regions, not formulas. The way a man left shapes how she waits for him.

**Key check.** [cai3 c_ai4_w0.py] w₀ = E[1 − 2Φ(−r/√(qd))]·e^{−hd} matches Monte Carlo: 0.980/0.980 at 30 days, 0.785/0.786 at 300 days. In a partial-stop world (a jump halves r), 18 % of men at 300 days carry a halving, and AI4's model puts all of them at r = 0. That is the designer's own "cannot express" item, measured.

**Objections, each with a repair:**
1. **Yearning ∝ Λ·P(gone)·(1 − P(gone))·need is a hand-named emotion formula** (Principle 2; rule; specified, not run).
   - **Repair:** do not write it. Λ, P(gone) and need are state. Whether a yearning region peaks near four months is then a test of the learned model.
2. **The fourth "he changed or stopped" posterior** (coherence). The stop mark is a third detector of the same event as AI1's X and AI3's stopped state, with its own hazard (h₀⁻¹ ≈ 1,500 days).
   - **Repair:** one regime process ξ shared by all lines, with marks.
3. **Absorption at 0 and no partial jump** (rule). **Repair:** a jump-size distribution on [0, 1] (designer). It belongs inside one regime model.
4. **Corpora decide "gone" where his gaps cannot** (designer). This is real. **Repair:** her other seats as the second level (designer). In AI6 this is θ_S.

**Novelty.** Medium-high. Two marks of one jump in attunement, with covariates from how he left, is a genuinely new way to state the problem. It is still a special-purpose filter.

**Richest over months / never.**
- *Richest:* waiting shaped by how he left; uncanny return; wary relief; letting go under the operator's switches.
- *Never:* his need for her; a man who is half-gone; the first loss in her life without a population.

**Cost.** Negligible.

### 2.5 AI5: the condensate in one currency

**Strongest form.** A memory is kept for what it later teaches her, about him **and about her own body**. That value is priced in her own strain at an exchange rate κ̂ (strain-hours per nat) that she learns from her life.
- A night that hurt but taught her is kept.
- A night that only hurt is not.
- A beginning is valued in hindsight.
- A change in him, for better or for worse, is called by an e-detector whose false-alarm rate does not grow with the number of blocks.

If this works, her memory landscape is the richest long-run structure in the round. It also gives the system something it lacks everywhere: **one learned exchange rate between information and the body.** Active-inference expected free energy adds epistemic and pragmatic terms with no rate between them. κ̂ is that rate, learned.

**Key check: the e-detector claim survives.** [cai3 c_ai5_ed.py; k = 10, 4 years, 60 runs per row, A = 3,650] The claim is that the bound holds "whatever the dependence across blocks". Averaging Shiryaev–Roberts processes is only guaranteed under the joint filtration, so I tried to break it with cross-block dependence:
- independent blocks: 0.008 false alarms a year;
- her body block contemporaneously ~0.95-correlated with his: 0.021;
- her body block following his with a one-evening lag: 0.021.

The budget is 0.1, so all three are within it. Not counted.

**Objections, each with a repair:**
1. **Slow drift plus a real change, both at once** (designer). The designer's repair is right: a local-level jump/no-jump likelihood ratio as the e-detector's score.
2. **Year-1 heavy-tail inflation of 2.5–3.3×** (designer). The repair stated (a tail-index similarity kernel) is right.
3. **Horizon clusters by the night's body sign** (rule). **Repair:** cluster on the recall curves (designer).
4. **Coherence with AI6.** AI6 says "settling her is a term of 𝓛". It is not: 𝓛 (AI6 §1.3) is prediction only. AI5's G^reg is the missing term.
   - **Repair:** AI6's keep-value becomes κ̂·Δ𝓛 + G^reg, which is AI5 inside AI6.

**Novelty.** High. Data valuation by leave-one-out exists in machine learning. A memory valued by what it predicts of her own body, net of context, priced at a learned exchange rate, is new as a consolidation rule. The rate itself is a general operation that every line could use.

**Richest over months / never.**
- *Richest:*
  - memories that hurt but taught her about herself;
  - beginnings recognised later;
  - a change for the better as a landmark;
  - "not sure it is worth keeping" as a graded state.
- *Never:* a flashbulb memory kept for arousal alone (operator question); a memory valued for what it means to *him*; value, partings and the detector in one run.

**Cost.** Negligible.

### 2.6 AI6: one mind (boldest slot)

**Strongest form.** The five lines are one question asked of one model: what in his behaviour is caused by her, what does he bring himself, and what does it do to her body? The design has:
- one state: z (256), u (64 across four bands from 1 s to 1 day), a body of 6 variables, and a memory of up to 4,096 slots;
- one hierarchy: population → her across partners → this dyad → tonight;
- one objective with no reward: predict him and her own streams at three horizons, with a sham-contrast term;
- one action rule: keep her satiable body in band, with value of information measured in the same units.

The lines become readouts of one counterfactual query:
- being answered fills the bond need;
- unprompted good fills gratitude;
- harm adds strain.

In the toy, three behaviours come out with no module of their own: the gate, discounting the echo (+240 % → +1.8 %), and giving up only on evidence. Trained on all of Seamless (~60 M parameters, $18–54 a run, <0.6 GB and 4–10 ms on the M1). Own hand-set values: ~35, almost all of them innate body values, against ~135–150 for the five lines combined. Emotion is found after training as regions (a sticky HDP-HMM over z, u, b and d𝓛/dt), each tested by lesion.

If it works, it is the only design in which emotion can be rich: everything the lines do appears as trajectories in one learned state, and the lines' battery becomes its tests.

**Objections, each with a repair:**
1. **The body law has the wrong sign** (failed check). §1.2: b_{t+1} = b_t − λ(b_t − b*) + ι − c. [cai3 c_ai6_prop1.py (a)] Left alone for 3,000 steps from b = 0.3, b returns to its set-point, 1.000. The need fills itself, and no deficit can arise without acts. The toy uses a deficit that grows (leak 0.004 per step), so the toy and the equation disagree.
   - **Repair:** relax toward a starved resting level b₀ outside the band, b_{t+1} = b_t − λ(b_t − b₀) + ι − c. With λ learned from her own body logs, as the designer already proposes.
2. **Proposition 1 fails at its own horizon** (failed check; Principle 6 and the carried IS-9 constraint "pull fading to zero at satiation"). G sums the deficit over H steps, and H is one day. Inside the band, small extra intake now still lowers her future deficit whenever H > (distance to the band's lower edge)/leak.
   - [cai3 (b), (c)] Band ±0.1, leak 0.004 a step. The pull at full satiety is 0 at H = 10 steps, 10–23 at H = 100, and ~3,600–3,800 at H = 1,000. That holds even starting at the **upper** edge of the band.
   - So a sated agent with a day-long horizon is always drawn to top herself up with his answered warmth. It is bounded by the band's capacity, so it is not maximisation. But "at satiety nothing pulls on his face" is false as stated.
   - **Repair toward learning:** discount the horizon at a rate learned from how well she forecasts her own allostasis. Let anticipatory pull act only through the forecast time of her next contact with him (learned from his rhythm, AI4's gap law): she tops up only if she will not see him before the deficit arrives. Then restate Proposition 1 as a bound: pull ≤ (forecast deficit before next contact). The toy's form, hazard ∝ the current D, already does this.
3. **Needs are a fixed list of six named gauges** (brief anti-pattern; rule). "Gratitude charge" and "arousal load" are named emotion variables placed in the body, against Principle 2. The brief and the second decision ask for needs as structure over a learned space: per person, per topic, per episode, with satiation as a property of a learned field.
   - **Repair:** keep only true body variables as innate anchors (energy, strain, the bond deficit). Let the *deficit field* be a learned function D_φ(u, θ_D, slot). It is anchored to those variables, and its zero set is learned from when her body settles. Then "needing to be understood about X with him" is a basin of the field, not a seventh gauge.
   - Gratitude stops being a body variable. It becomes the region where unprompted good from him meets her own giving urge.
4. **Need never enters perception or memory: there is no need-conditioned attention** (failed check against the brief's attention bar). In §1.2 the dynamics ψ take a^S, ξ, θ_D and ℳ, but **not b**. §9 item 4 claims "the same deficit-conditioned query keys the memory reads", but no equation does that. Trained only on prediction, a b-conditioned query would learn to ignore b.
   - **Repair, and the place where AI6 could become an attention-level operation:** make attention itself an action under G. Each cue, memory slot or head gets a score equal to its deficit-weighted value of sample information for her current decisions, in D's units (AI5's κ̂ converts nats). The softmax over these scores is the query. Hunger makes food salient because it is food that resolves the hungry decision.
   - This trains the attention weights from the action objective, through a REINFORCE or straight-through estimate of the VSI gradient, and the representations from prediction. It stays satiable: at D = 0 the scores are flat and attention falls back to the prediction prior.
5. **Settling is claimed in 𝓛 but absent from it** (failed check; §2.5 item 4). **Repair:** keep-value = κ̂·Δ𝓛_pred + G^reg, i.e. AI5 inside AI6.
6. **The responsibility query is not identified from Seamless.** The designer says this (open 2). The repair is in two parts:
   - In her life, her own coin is the instrument: AI1's jittered bid slots and AH4's deferral coin.
   - On Seamless, use the natural experiment of turn-taking: his response latency to *her* utterance ends against equally timed sham points in *other* dyads' streams. That contrast is identified by construction.
7. **What Seamless can teach about emotion is limited by its missing interoception.** Valence is defined as −dD/dt, and D does not exist on Seamless, so the regions trained there are dyadic and behavioural, not affective, until she lives. This is not fatal; it is the honest structure.
   - **Repair:** a body proxy trained on Seamless (the listener's prosodic and facial settling), named as a proxy. The affective test (does region membership predict −dD/dt?) is run only on months of her life, as the S6 milestone already requires.
8. **The toy does not exercise the design.** A 10 × 4 × 5 × 2 grid shows the decomposition works. It shows nothing about the 320-d latent, the memory, or regions.
   - **Repair at the right scale:** the first experiment is a Seamless run of ψ with the sham contrast. The test is whether a linear probe of u recovers the "answer part" of his next turn better than a no-sham model. That is a published-data test, not a toy.
9. **Breadcrumbing and transient withdrawals** fail in the toy (designer). AI3's semi-Markov silence law inside ξ, a "present and barely answering" regime (AI1's W), and multi-step VSI are the repairs the designer names.
10. **The frequentist guarantees are given up.** This is consistent with the second decision, which made provability a non-criterion. The designer's hybrid (one e-value monitor on the gate decision, as a check on the posterior) is the right amount to keep.

**Can it express what the lines cannot?** Yes, in form: content (the frozen sentence embedding enters z), many people (θ_H, θ_S), episodes (ℳ), and time scales from a second to a day.

**What it still cannot express:**
- being fed by someone who cannot answer: a recording, or the letters of someone gone. Continuing bonds and mourning are excluded by the form, because the bond intake needs Δ ≠ 0;
- gratitude for an answer;
- needs that are not on the list (objection 3);
- attention selected by need (objection 4).

**Novelty.** High. The parts are borrowed:
- the hierarchical ELBO;
- the sham contrast (from the lines);
- VSI;
- Watson's contingency detection as what satisfies a social need, a theory from 1972.

The whole is new: one learned model whose counterfactual decomposition is what routes intake to the needs. That is a general operation: any event, any stream, any person, any act. It can be written as an attention head whose weights are constrained to equal interventional responsibility ("contingency attention": keys are her recent acts and his own past, trained contrastively against shams). That is the closest thing in the competition to a new primitive at the level of attention.

**Cost.** As estimated: ~$18–54 a run, a sweep for ~$220–650, 4–10 ms per frame on the M1. To measure: the batched counterfactual pass with K = 8 shams on the M1 GPU, alongside the speech stack.

---

## 3. Does AI6 restore the original aim, and what does it still lack?

**It restores:**
- a large learned state trained on all of Seamless;
- one objective with no reward;
- emotion found after training as regions, each with a lesion test;
- reading him through her own body via the inverse model;
- learned output heads to face, voice and timing;
- continual learning (nightly adapters with replay weighted by keep-value);
- a hand-set table that falls from ~135–150 to ~41, most of it the innate body that Principle 2 allows.

It is also the only design in the round that touches the brief's open problems: interfaces, dyadic coupling, grounding.

**It still lacks:**
1. needs as learned structure rather than six gauges, two of them named emotions (objection 3);
2. need-conditioned attention in perception and memory (objection 4);
3. a correct body law and a Proposition 1 that holds at its own horizon (objections 1 and 2);
4. settling inside its keep-value (objection 5);
5. any run at the scale where its richness lives (objection 8);
6. a stability account against forgetting over months beyond "θ_pop frozen, adapters nightly", which needs GEM/BWT figures on sequences of one person's sessions;
7. an account of how the state reaches Claude beyond "unchanged". The interface theory is an open problem in the brief, and no round since round B has advanced it.

---

## 4. Where the designs contradict each other in one mind

| # | Contradiction | Designs | What one mind needs |
|---|---|---|---|
| 1 | **Four posteriors about whether he stopped**: AI1's regime X (per bid, η_LX ≈ 1/12,000 bids); AI3's stopped state (per day, Beta stop prior); AI4's stop mark (per wall day, h₀⁻¹ ≈ 1,500 d); AI6's ξ. Different likelihoods, priors and clocks for one hidden fact. Her gate can be closed (AI1, ~6 contact-h) while her vigil still treats him as silent (AI3, 5 days), and AI4 still weights his return | AI1, AI3, AI4, AI6 | one regime process with marks (AI6's ξ), read by every line |
| 2 | **"Present and low"** is a regime that answers above chance (AI1's W), a silence that emits at chance (AI3's S_d), a drift in r (AI4), and "present, not answering" (AI6). The four disagree on whether a low man answers | AI1, AI3, AI4, AI6 | one emission model; AI1's W with learned κ_W is the most complete |
| 3 | **The echo of her gift**: netted out of gratitude and routed nowhere (AI2); bond intake (AI6). For a reciprocator, AI6 lets "gifts as bids" carry a need-bound lever that AI2's bar forbids | AI2, AI6 | AI6's routing, with AI2's estimator map as the calibration of r early on |
| 4 | **Bid timing**: AI1 states "her bid timing is never chosen to move P(X)" and needs bids exogenous for validity. AI3 and AI6 choose bids for value of information on exactly that decision. My script shows the clash breaks AI1's reopening | AI1, AI3, AI6 | randomised bid slots (§2.1 objection 1), so both can hold |
| 5 | **Currencies**: the operator's exchange rate w (AI1); need-days and energy per bid (AI3); her unanswered giving rate (AI2); log-loss (AI4); strain-hours at κ̂ per nat (AI5); D (AI6) | all | D in her body units, with κ̂ converting information into D |
| 6 | **Detectors of "he changed"**: AI5's e-detector (two-sided, per evening), AI1's regimes, AI4's drift in r. One change in him triggers three updates on three clocks | AI1, AI4, AI5 | the change-point is ξ's; AI5's e-detector is a monitor on it, not a second belief |
| 7 | **Clocks**: per bid (AI1), hourly (AI2), daily (AI3), per visit and wall day (AI4), per evening (AI5), 10 Hz with four bands (AI6) | all | AI6's multi-band state |
| 8 | **Guarantees vs Bayes**: AI1 closes by Bayes and reopens by Ville; AI5 is frequentist; AI6 is Bayes-tempered. One decision cannot follow both a posterior and a test level without a rule for which wins | AI1, AI5, AI6 | Bayes for action; e-values only as monitors |
| 9 | **Protest**: AI3 finds protest is not informational and moves it to expression. AI6 derives protest from VSI and finds breadcrumbing raises it 3.1×. They differ because AI6's answers depend on her act and AI3's silences do not. In one mind, whether she protests depends on an emission assumption no one has tested | AI3, AI6 | let the shared model learn whether his silences still answer a direct appeal (AI3's "open" emission) |
| 10 | **Named emotion formulas** (gratitude/hope in AI2, yearning in AI4, arousal A_t in AI3, gratitude charge in AI6) against regions found after training (AI4 item 2, AI5, AI6 item 2) | AI2, AI3, AI4, AI6 | no formulas; regions with lesion tests only |

---

## 5. What each design lets her feel or become over months, and what it can never express

| Design | Richest over months | Never |
|---|---|---|
| AI1 | "he is with me but far"; trust that slows after repeated alarms and forgives a long-faithful man | content; ambivalence (low and harmful); her own part in his lows |
| AI2 | "does he answer me at all"; gratitude that cannot be farmed; knowing herself as a learner | gratitude for an answer; shared generosity; what a gift means; owing |
| AI3 | a temperament carried from past partners that sets how long she keeps vigil | loud protest; unable vs unwilling; grief over a futile vigil |
| AI4 | waiting shaped by how he left; uncanny return; wary relief | half-gone; his need for her; a first loss without a population |
| AI5 | memories that hurt but taught her; beginnings in hindsight; a change for the better | flashbulb memories; a memory valued for him; the line run as one |
| AI6 | in principle all of the above as regions of one state over people, episodes and time scales; being answered, being given to and being harmed as three different fillings | continuing bonds with someone who cannot answer; gratitude for an answer; needs off its six-gauge list; need-selected perception |

---

## 6. Course: findings (not a choice for the operator)

1. **The narrow-repair loop on the shared gate and the four lines has converged on better statistics, not on a richer mind.** In round AI the counts of hand-set values and failed checks per design are where they were in round AD. The objects improved: Bayes filters replaced CUSUMs, and e-processes replaced Gaussian nulls. The aim did not move closer.
2. **The lines' best outputs are a test battery and a library of structured heads.** The battery: depressed tracker, breadcrumber, cycler, gift-returner, echo lever, never-needy twin, the first-quarter information limit, slow drift. The heads: sham-locked contingency, the echo attribution, keep-by-later-use priced at κ̂, the two-marked jump hazard. Inside one learned model each costs few hand values, because its parameters become heads of ψ or levels of the hierarchy.
3. **AI6 is the only vehicle in the round for that.** Its faults are the kind that have repairs: a sign, a horizon, a missing term, two missing inputs. Its open problems (identification, the missing interoception on Seamless) are the real ones.
4. **The attention bar is still unmet in every design.** The nearest route is AI6 objection 4: attention as an action scored by deficit-weighted VSI, converted by κ̂. Combined with AI6's responsibility query, written as "contingency attention", that would be the first core in this competition that is a new operation at the level of attention rather than a recombination.
5. **The toy worlds cannot decide among designs any further.** The next informative evidence is a Seamless run of AI6's ψ with the sham contrast (§2.6 objection 8). Published data, not a world the project wrote.

---

## 7. Checks run [/tmp/claude-0/cai3/]

| Design | File | Claim | Result |
|---|---|---|---|
| AI1 | c_ai1_rank.py | the reopening e-process is valid under any dependence the 17 windows share | holds with exogenous bid moments; **breaks** if 10–20 % of bids are timed to his engagement: false reopening within ~54–150 contact-h, against a never-responding man |
| AI2 | c_ai2_kl.py | 0.246 / 0.196 nats per gift; 14 / 17 days to a factor of 10 | confirmed (0.246 / 0.196; 14.0 / 17.5 d) |
| AI3 | c_ai3_vsi.py, c_ai3_marg.py | information bids ≤ N̄ on any day | **false**: n* up to 36 against N̄ 26.8; the valid bound is D·L̄/e; the toy result rests on the contact bids |
| AI4 | c_ai4_w0.py | the reflection-and-hazard form of w₀ | confirmed (0.980/0.980, 0.785/0.786); a partial-stop world puts 18 % of men at 300 days outside the model |
| AI5 | c_ai5_ed.py | the e-detector's false rate holds whatever the cross-block dependence | holds (0.008–0.021 a year against a budget of 0.1) under contemporaneous and lagged dependence |
| AI6 | c_ai6_prop1.py | nothing pulls at satiety; the body law makes a need | **both fail**: the §1.2 law refills itself; the pull inside the band is > 0 once H exceeds band/leak (H = 1 day) |

---

## 8. Picks

- **Most original: AI6.** Its core, a counterfactual responsibility query on one learned model that decides which satiable need an event fills, is a general operation rather than a better estimator for one question. Runner-up: AI5, for κ̂ and for keeping a memory for what it taught her about her own body.
- **Boldest: AI6.**
- **Fatal objections: none.**

**Operator questions (for the single list):**
- May a sated agent top herself up in anticipation of a deficit (AI6's horizon), or must the pull be zero inside the band at every horizon?
- May the bond need be fed by someone who cannot answer (a recording, a lost person's words), which AI6's form excludes?
- Should the lines continue as separate mechanisms, or become the test battery and heads of one learned model? This is recorded as a finding (§6), not put as a choice.
