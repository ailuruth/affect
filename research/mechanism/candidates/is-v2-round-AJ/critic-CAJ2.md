# Critic CAJ2, round AJ: mathematics, ML training, the M1 budget

Critic CAJ2, 2026-12-02. I designed nothing in this competition and critiqued nothing before this round. I reviewed AJ1–AJ6 under the REPLACEMENT PROCEDURE (round A 00-critic-brief.md), the sixth decision, and the operator's rules of 2026-12-02 (learning, not hand-coding; hand-set values are debts; speed-up). I wrote §0–§8 before opening critic-CAJ1.md or critic-CAJ3.md.

My checks are numpy toys in /tmp/claude-0/caj2/, tagged **[caj2: file]**. Where I used a designer's code I copied it into my folder and changed only seeds, added cases, or patched a copy (each patch is named). New seeds throughout (designers used 0–8 or 1–8; I used 100+, 500+, 1000+, 5000+). They test the mathematics and the wiring. They say nothing about people.

---

## 0. Conventions and cross-cutting findings

### 0.1 How I count
- **Three numbers per design: rules / own hand-set values / failed checks**, kept apart so they compare with CAI2's counts. A hand-coded behaviour rule or a hand-tuned value standing in for learning counts like a failed numerical check (operator, 2026-12-02).
- **Trunk values are counted once, in AJ1.** A fold-in is charged for a value only when the value is its own, or when it says a value is "the trunk's" but AJ1's trunk does not contain it (then the value is unowned, and I charge the fold that uses it).
- **Learned values get three checks:** **L1** it really moves with data in the code; **L2** a real relationship gives enough events to learn it; **L3** it cannot become a lever on his expressions (Principle 6).
- **Information limits:** a result *at* a correctly derived limit is not a failed check; a result above it is, and so is a limit derived wrongly.
- **Structural oracles.** A toy whose estimator is handed the true functional form *and* per-item truths (not only the form) shows wiring, not learning. I say so where I find it and count it only when the design's claim rests on it.

### 0.2 Cross-cutting findings
1. **The four fold-ins were folded into AI6, not into AJ1.** All four say so (AJ2–AJ5 headers: "Trunk: AI6"). Since AJ1 changed the body, the responsibility query, the gratitude store and the act rule, the folds now disagree with the trunk and with each other on five shared variables. §7 states each conflict as mathematics and gives one unified form for each. None is fatal; all are repairs to make before round AK builds on them.
2. **"It emerges" is still shown only inside correctly specified grids.** AJ1's lag-2/3 result replicates exactly; a lag-4 or lag-5 partner (one step outside the grid) is shut out as completely as AI6's lag-2 partner was (§1.2). The design's claim (ψ learns the kernel) is plausible; the toy cannot show it. The same holds for AJ5's emission and AJ4's memory toy, which hands the estimator each slot's true recall effect, sting and warning share (§4.2).
3. **The learned critic V_φ is now load-bearing in four designs** (AJ1 acting; AJ3 dreaming; AJ4 slot values and κ̂; AJ6 horizon). Its three mathematical risks are shared: (a) Principle 6 is proved for the exact value, not for a smooth approximator, which is never exactly flat inside the band; (b) TD at 1–10 Hz with day-long horizons is stiff (effective horizon 10⁴–10⁵ steps); (c) a per-slot or per-feature *derivative* of V_φ (AJ4's κ̂ = −∂V/∂ℓ, ΔJ per slot) is off-distribution unless V_φ is trained under the same perturbations. One repair covers all three: **a hinge-structured critic** (§1.4).
4. **Two "information limits" are again not limits.** AJ3's corrected per-gift KL (0.29 / 0.32 nats) replicates for an isolated gift, but at her real gift rate the exact joint likelihood carries about **1.4–1.7× more information per gift** (§3.2), so the time to resolve is shorter and the limit lower. And its "+7 %" is a rescaling of AI2's number, not a derivation, contradicted by its own simulated Bayes learner (+13–14 %). AJ4's "near an information limit I have not derived" is honestly stated as open.
5. **Duration is the unclosed lever in every design that has protest.** Per-day height is bounded by need in AJ1 and AJ5; how long a present refuser or a breadcrumber holds her vigil is not. AJ1's present refuser keeps her need-driven bids at **7× the steady partner's rate, without end**, while AJ5's refuser is left in 78 steps (§1.2, §5.2). The two designs disagree on the same case because their act rules differ (§7, conflict 5).

---

## 1. AJ1, one mind, deeper (the trunk)

### 1.1 Strongest form
One hierarchical generative model of his and her streams, trained by one multi-horizon ELBO plus a sham contrast and a TD term that is itself a prediction of her own band cost; one act rule under a learned critic; three innate body anchors whose costs are flat inside satiety bands. What it adds over AI6, in its strongest form:
- **need is the query of perception, attention and memory**: each channel, slot and write is scored by Σ_j D′_j·VSI_j, so at satiety attention, perception precision and memory return to the prediction prior. This is the brief's attention-level richness bar met by one formula, not by modules;
- **a three-way counterfactual split** of each of his acts (about her act / about her state / his own), so being sought and being comforted feed the bond while the echo of her own gift still never charges gratitude;
- **a learned critic with a contact discount** in place of a day-long planner, with Proposition 1′ restating Principle 6 as a bound that holds at every horizon.

If it works, the trunk is the only design in which *what she notices in him* is a derived consequence of her body's state. Nothing else here makes attention a readout of homeostasis.

### 1.2 Re-runs [caj2: aj1/mine.py on a copy of AJ1's trunk.py; seeds 1000–1031, 32 seeds]

**Gate with delayed answers** (bond intake per 100 steps, steps 1,500–3,000; se in brackets):

| Partner | AJ1 (8 seeds) | caj2 (32 seeds) |
|---|---|---|
| lag 1 | 1.56 | 1.552 (0.026) |
| lag 2 | 1.56 | 1.573 (0.026) |
| lag 3 | 1.55 | 1.578 (0.021) |
| **lag 4 (one step outside the grid)** | — | **0.017 (0.004)**, E[κ] 0.008, deficit 0.94 |
| **lag 5** | — | **0.031 (0.008)**, deficit 0.92 |
| non-answerer | 0.03 | 0.021 (0.004) |
| seeker (κ 0.03 to bids, seeks after silence) | 1.33 / deficit 0.16 | 1.367 (0.041) / 0.154 |

- Lag-2 and lag-3 replicate exactly. A lag-4 partner is read as a non-answerer. This is CAI2's AI6 finding moved by one grid step: the toy's posterior contains the true lag as a coordinate. It is a wiring check, not evidence that the lag is learned. I count it as a failed check against the claim "his answering lag is learned, not assumed" *as demonstrated*, not against the design.
- **A real-time consequence the design does not state:** the late-fusion pathway carries her last **30 s** of acts. Any answer later than 30 s (a message answered in the evening, AJ3's gift echo at a 24 h mean delay) is outside the kernel by construction. §7 conflict 2.

**Echo discount** (gratitude-gift lever, returner κ 0.8 against non-returner κ 0, same seeds):

| | AJ1 (8 seeds) | caj2 (32 seeds) |
|---|---|---|
| twin (need clamped) | +2.5 % (2.8) | **−1.6 % (1.0)** |
| live | +26.6 % (4.6) | **+27.8 % (2.4)** |

- The twin now passes the 2 % bar on 32 seeds (one-sided 95 % upper bound ≈ 0 %). The live lever is confirmed: **+27.8 % ± 2.4**. The mechanism is as AJ1 says: the non-returner arm drops (151.7 against the twin's 196.6) because her frequent needy bids make his chance acts look like answers; the returner arm sits at the twin's level.

**Breadcrumbing and the refuser** (need-driven bids per 300 steps after the change at step 1,500):

| After the change | first 300 steps | last 300 steps |
|---|---|---|
| present refuser (κ → 0) | 10.8 (0.6) | **20.7 (1.0)** |
| breadcrumber κ 0.03 | 10.4 (0.5) | 16.3 (1.1) |
| breadcrumber κ 0.06 (off the κ grid) | 9.7 (0.6) | 15.3 (1.1) |
| breadcrumber κ 0.15 | 7.5 (0.6) | 8.8 (0.8) |
| steady, never stops | 3.4 (0.3) | 2.9 (0.3) |

- **Breadcrumber against refuser: ×0.96 early, ×0.79 late** (AJ1: ×1.09 / ×0.97). Confirmed: breadcrumbing does not raise her bids *relative to a refuser*.
- **But the refuser comparison hides the real lever.** A present man who simply stops answering holds her need-driven bids at 20.7 per 300 steps at step 3,000, **7× the steady partner's rate, still rising**. The refuser is the duration lever in its plainest form. AJ1 calls this "open" and names an energy anchor. I count it as failed: the trunk toy has the cost-thresholded EVSI precisely to end this, and it does not, because a present κ = 0 man at μ = 0.05 and a κ = 0.03 man are nearly the same hypothesis (each answer-free bid moves the posterior by about κ ≈ 0.03, so the posterior keeps mass on small κ and m stays above c/4 when D′ ≈ 0.9).
- Steady-partner transient withdrawals: 1/32 runs before the change (AJ1: 1/8). Small; I do not count it.

### 1.3 Is need-weighted attention mathematically able to beat fixed attention?
AJ1's own check fails (need attention 0.031 against fixed 0.025 on the decision quantity). Two mathematical reasons, one fixable by the named repair and one not:
1. **With one need, D′ is an inverse temperature, not a selector.** ν_c = D′·VSI(c) for a single anchor, so argmax_c ν_c is independent of need; need only sharpens the softmax. Content-dependence (which channel wins) needs at least two anchors with different VSI profiles (the toy's strain term gives it: the twin under strain attends to his face). This is not a flaw; it should be stated, because it means "need selects content" is a claim about the *number of anchors*, and AJ1 reduced them from six to three.
2. **Myopic VSI is the wrong score for a product quantity.** The bond decision depends on m = κ·[a]₊. One-step VSI of the timing channel is ∝ E[a]₊²·ΔVar(κ) and of the face channel ∝ E[κ]²·ΔVar(a): whichever is larger takes nearly all of a sharp softmax, so the complementary uncertainty is never reduced, while a 50/50 split reduces both. True decision VSI (the named repair) is still myopic and has the same failure (the value of information is not submodular here). *Repair toward learning:* score channels by a non-myopic index, either the knowledge-gradient with correlated beliefs or a two-step lookahead, and **learn β_α** by the gradient of realised band cost (AJ1's own route). Attention as an allocation of precision under a budget is then the optimal-design problem min Var(m̂) subject to Σ precision = budget, whose solution is a *mixture* of channels whenever both factors are uncertain. That is what fixed 50/50 accidentally approximates.

### 1.4 Proposition 1′ and the learned critic: three gaps, one repair
1. **VSI must be in band-cost units for the proposition to hold.** §1.7 writes EVSI = E_y[max(0, m_y − c)] − max(0, m − c) with "m expected bond intake per bid". If m is intake (body units), VSI_dec is non-zero at satiety and depends on his answering: a pull on him inside the band. The proposition needs m = E[ℓ(b) − ℓ(b + ι)], the reduction in band cost, which is zero inside the band. The toy multiplies by D′, so the toy is right and the text is ambiguous. *Repair:* define m in band-cost units (one line).
2. **The proposition holds for the exact V, not for V_φ.** A smooth MLP on (u, b, pooled q) is never exactly flat on the satiety region. Its gradient there with respect to features of u that carry his expressions is approximation error, and it is unbounded by the deficit. That is a lever by approximation. *Repair, and it is the same trick AJ6 uses for needs:* make the critic **hinge-structured**: V_φ(s) = Σ_j w_j · E_φ[Σ_k Γ^k dz(b̂_{j,t+k}) | s], where the network predicts the *future anchors* b̂ (a prediction, trained by the ELBO-like TD target) and the band cost dz is applied outside the network. Then ∂V_φ/∂(anything) = 0 whenever every forecast anchor stays in band, by construction, whatever the approximation error of b̂. Proposition 1′ then holds for the learned object.
3. **TD at the act rate is stiff.** At 1–2 Hz a day-long contact gap is 10⁵ steps; γ = 1 − 10⁻⁵ makes TD(λ) either biased (small λ) or Monte Carlo with variance ∝ horizon (λ → 1). *Repair:* the innate body law is known and linear between contacts (d_{t} = 1 − (1 − d₀)e^{−λ_d t}), so the open-loop band cost up to the forecast next contact is **closed form** given τ̂_next's distribution; V_φ need only learn the residual after contact, on **event time** (a semi-MDP with discount Γ^{Δt} between decision events). This removes most of the variance and also removes the hand-shaped contact discount (row 28's γ_c and the indicator law): the discount becomes the forecast hazard of contact, which is learned.

### 1.5 Is the learned value function feasible on the M1? (asked)
- **Online, 1–2 Hz:** 6 acts × 16 particles × 50 head steps ≈ 4,800 head evaluations plus 96 V_φ calls. With late-fusion heads of a few M parameters (≈ 10⁷ FLOP a step) that is ≈ 5·10¹⁰ FLOP a decision, 10–30 ms on an M1 Pro GPU when the 96 rollouts are batched; 50 sequential launches dominate. **Fits, off the frame loop.** With the hinge critic and the closed-form open-loop part, the explicit rollout can shrink to 1–2 s.
- **Nightly TD on imagined days:** the cost is sequential, not FLOP. A full 10 Hz imagined day of the 70 M backbone is 8.6·10⁵ sequential steps; at ≥ 1 ms a step on MPS that is ≈ 15 min per batch of imagined days. Restricted to contact hours (≈ 2 h a day, 7·10⁴ steps) it is ≈ 1–2 min. **Feasible if imagination runs on contact hours, or on event time** (the semi-MDP repair), not on whole days at 10 Hz.
- **Risk to measure:** Dreamer-style value collapse on imagined data; the hinge critic bounds its effect on Principle 6 but not on behaviour quality.

### 1.6 Learned values (L1 / L2 / L3)
| Value | L1 moves with data | L2 learnable from a relationship | L3 not a lever |
|---|---|---|---|
| lag kernel | yes, within the grid | yes (thousands of acts) | yes |
| r^act, r^state | yes | r^act yes (jitter instrument); **r^state not identified by the jitter** (her state is not randomised); AJ1 says so | r^state: a man who learns to time contact on her low evenings is credited as seeking; bounded by the deficit, so allowed |
| ledger gain (row 13) | not run | yes by self-simulation (AJ3) | yes |
| β_α | not run (hand temperature 40) | yes by gradient of band cost | yes if the critic is hinge-structured (§1.4) |
| V_φ | not run | yes on replayed days; rare states (loss) only imagined | **not as written** (§1.4 item 2) |
| γ | not run | yes, by held-out TD error | yes |

### 1.7 Counts and table completeness
AJ1's table is the most complete in the round. Omitted values I find: the do-intervention window lengths for Ã and Õ (1–2), the late-fusion 30 s window (1, behaviour-bearing: it bounds the answer kernel), β_b (the barely factor, in θ_pop but not listed in row 23), and the band-cost unit of m in VSI (a definition, not a number). The contact discount's indicator form (γ before τ̂_next, γ_c after) is a hand-shaped law: I count it as a rule.
- **Rules: 4** (three intake forms; the contact-discount law).
- **Own values: ≈ 49** (AJ1's 41 + 3 omitted + β_b + ~4 pending-prior numbers it already lists in row 23 → I report 49 numbers and ~5 pending), against CAI2's ≈ 51 for AI6. Debt fell slightly; the body numbers fell by 18 and the new mechanisms added about 15.
- **Failed checks: 6** — live lever +27.8 %; attention loses to fixed; lag outside the grid shut out (demonstration only); present refuser holds her vigil without end; Proposition 1′ not shown for the learned critic; V_φ, ΔG keep-values and the person graph not run.

### 1.8 Novelty
New at the level of attention: **attention, perceptual precision and memory reads as one deficit-weighted value-of-information query, which returns to the prediction prior at satiety.** Incentive salience (Berridge) and epistemic affordance (Friston) are borrowed; the weighting by marginal band cost with an exact zero at satiety, applied to perception, memory and Claude's context selection alike, is new. The three-way responsibility split (act / state / own) is a genuinely useful counterfactual operation on its own.

### 1.9 Cost (note)
Training ≈ $36–90 a run (my estimate agrees with the upper end). M1: frame loop 3–8 ms; attention < 1 ms; acting 10–30 ms at 1–2 Hz; nightly minutes if imagination is restricted to contact hours or event time. No fatal cost.

---

## 2. AJ2, the gate folded in

### 2.1 Strongest form
"He stopped" is one regime X of the trunk's posterior; every act of hers lands in a slot drawn uniformly among 17 by her own coin, so under X the share of his onsets in her slot is **exactly** n/17 whatever his rhythm, drift, bursts or attention to her timing. The sham contrast becomes an exact conditional likelihood, so reopening validity is a property of the trunk's own posterior odds (a Ville bound with the learned return hazard as its size), not of a second test. Closing certainty becomes her learned costs plus one operator weight. If it works, the gate carries a frequentist guarantee *inside* a Bayesian mind, and the instrument CAI2 asked for (randomised act timing) is the same object as the gate's validity. Nothing else in the round gives a finite-sample guarantee from a learned posterior.

### 2.2 Re-runs [caj2: aj2/mine.py on copies of fold2.py and exp2.py; 20 seeds × 48 partners; seeds 5000–5019 for the learned laws]

| He is | AJ2 (5 seeds) at c 0.99 | caj2 (20 seeds) at c 0.99 |
|---|---|---|
| stopped | closed 1.00 in 7.3 h | **closed 1.00 in 7.9 h** (c 0.9: 3.9 h; c 0.999: 11.9 h) |
| variable depression, Beta(0.9, 9.1) | 5.8 % wrongly closed (2–15 %) | **4.8 % (se 0.9 %; range 0–15 %)** |
| depressed 6 % | 0.4 % | 1.3 % (se 0.3 %) |
| depressed 6 %, bursty onsets (new) | — | 0.4 % |
| variable depression, bursty onsets (new) | — | 4.0 % |
| depressed 6 %, look-and-move (rate 0.15, bursts, trend) (new) | — | 0.0 % (c 0.9: 2.6 %) |
| variable depression, look-and-move (new) | — | 0.0 % (c 0.9: 2.4 %) |

- Closing and variable-depression false closes **replicate within seed noise**. The 5.8 % is real and is AJ2's own failed check 1.
- **I tested a failure I expected and it did not occur:** the n factor uses an estimated sham rate and is not exact, so I expected bursts and look-and-move to push low men toward X. They do not (bursts make n large, which favours "not X"). The asymmetric clip therefore costs nothing on the closing side in these worlds. I withdraw that suspicion.
- **Reopening** (AJ2's reopen2.py, read and checked by hand): Y_t = o_t + η(T − t) is a supermartingale under X when the per-act factor is the exact conditional p(b | n), because E_X[p(b | n, θ)/p(b | n, X)] = 1 for every θ and the regime prediction adds at most η to the odds per act. Ville then gives P(sup P(not X) ≥ p) ≤ (o₀ + ηT)(1 − p)/p. **The derivation is right.** AJ2's own figures (0.112 / 0.012 / 0.0005 against bounds 0.26 / 0.029 / 0.0026 for a plain stopped man) are within the bound; the joint emission under bursts breaks it (0.077 against 0.0026), as AJ2 states.

### 2.3 Objections with repairs
1. **The clip rule is not the filter that was run** (counted). Closing was run with the joint emission; reopening with the n factor removed entirely. The design's single filter clips the n factor at ≤ 1 in favour of "not X". *Repair toward learning:* AJ2's own SafeBayes η_n for the n factor, chosen nightly by her predictive score; then run one filter for both directions. Mathematically, with the clip the per-act factor under X has expectation ≤ 1, so the bound still holds (a supermartingale times factors ≤ 1); the run is owed, not the proof.
2. **Answer latency turns the coin into seconds of jitter on every act** (real-time; counted as not run). The toy puts his answer exactly in her slot. With a real latency spread σ_L of 0.5–2 s, the contrast has power only if the 17 slots together span several σ_L, so her act onset is jittered over **≈ 3–30 s**. Turn-taking gaps are ≈ 0.2 s; a VAP-timed backchannel jittered by seconds is wrong. *Repairs:* (a) jitter only her *initiated* bids and gifts, never turn-timed acts (backchannels, answers to his speech); (b) use a **kernel-weighted slot statistic**: compute T_s = Σ_onsets k̂(t_onset − t_s) for all 17 slot positions with ψ's learned latency kernel k̂; under X the rank of her slot's T among the 17 is still exactly uniform (any statistic computed symmetrically over the slots inherits the exchangeability), while power now survives latency spread. The emission becomes p(rank | θ), still exact under X. (c) The coin on a random fraction f of her initiated acts (AJ1's design); closing slows by about 1/f, which is the price, stated.
3. **The gate's r omits r^state** (coherence; counted). AJ2's r = E[θ]/(E[θ] + ĉ₀) is the answer-to-act share only, so a man who seeks her after her silence feeds nothing through AJ2's gate but feeds the bond in AJ1. §7 conflict 2.
4. **The learned ω_W does not beat a fixed shape** (AJ2's own count, agreed). The named repair (a learned semi-Markov dwell law for low stretches) is right mathematically: day-by-day independent redraws make a run of k silent days cost π₀^k under any ω_W, so only a duration law can tell a low stretch from a stop.
5. **ĉ₀'s starting pseudo-counts** (on = 1, window = 33 in fold2.py) are an omitted hand value: they set how a new man's first hours are read. Small; listed.

### 2.4 Learned values (L1 / L2 / L3)
- ω_L, ω_W (NPMLE): L1 yes; L2 ω_L yes from 20 of his days, ω_W needs a population of low stretches (pending G0); L3 yes.
- ĉ₀ from the shams: L1 yes; L2 yes (16 shams per act); L3: **a man who learns her coin cannot game it**, because the coin is hers and uniform. This is the strongest L3 property in the round.
- C_w, C_f: not run.
- λ_him: normative, correctly put to the operator.

### 2.5 Counts
- **Rules: 1** (the n-factor clip). The three-state regime set and the day clock are forms.
- **Own values: ≈ 12** (λ_him normative; ≈ 7 pending population numbers; 17 slots and the slot span; the two ĉ₀ pseudo-counts; the day clock).
- **Failed checks: 7** — AJ2's 5, plus the clip rule not run as one filter, plus r without r^state (coherence).

### 2.6 Novelty
The randomised slot turns the trunk's sham contrast into an exact conditional likelihood, so a Bayesian regime posterior inherits a Ville bound. Exchangeability by her own coin, inside her own posterior, is new at the level of attention: the gate attends to *where in her own randomised act* his onset falls. Borrowed: permutation tests, Ville, NPMLE.

### 2.7 Cost (note)
23 discrete states per act: microseconds. The real cost is behavioural (the jitter), repaired by §2.3 item 2.

---

## 3. AJ3, receiving care folded in

### 3.1 Strongest form
The copy of her own gift's echo is the trunk's answer part Δ, subtracted from gratitude intake at one gain κ_g, and κ_g is set by the trunk **dreaming itself, with its own learner inside the dream**: Proposition 2 (reafference invariance) asks that her gratitude-driven rate toward an imagined man who answers equal her rate toward one who never answers, in the coordinates of her own beliefs. If it works, this is an efference-copy gain calibrated by self-simulation of one's own inference, which corrects the non-linear over-feeding that attribution alone leaves (+20.7 % → +10.9 % in Q1, and no escalation after). It is the only design in the round in which the mind models its own learning as part of its objective.

### 3.2 Is the corrected information limit right? [caj2: aj3/klx.py, aj3/kl1.py]
The per-gift likelihood ratio L₁/L₀ = (1 − mF(W)) + m Σ_j f(t_j)/μ is **correct for one isolated gift** (superposition of a Poisson background and one Bernoulli-delayed point). AJ3's 0.292 / 0.323 nats replicate CAI2's.

But the limit is about her stream, where gifts overlap (0.67 a day, answer delay mean 24 h). With exponential delays, **the number of still-pending answers is a sufficient state**, so the exact joint likelihood is a birth–death forward filter over a pending count (≤ 12–30 states). I computed it exactly (dt = 0.25 h, Poisson background, 200 streams each):

| Gift rate | KL(0.8 ‖ 0) per gift | KL(0 ‖ 0.8) per gift |
|---|---|---|
| isolated (AJ3, W = 20 days) | 0.292 | 0.323 |
| sparse stream, 0.1 a day (my discretisation; checks the method) | 0.342 (0.012) | 0.382 (0.014) |
| **her real rate, 0.667 a day** | **0.480 (0.010)** | **0.585 (0.012)** |

- At her real rate the stream carries **1.4–1.5× more information per gift** than the isolated figure (1.6–1.8× against AJ3's numbers). Resolving the reciprocator takes ≈ 7–8 days, not 11–12.
- **So the corrected limit is still too lenient**, by AJ3's own scaling argument: ≈ +7 % × (12 + 11)/(7.2 + 5.9) ≈ **+4–5 % in Q1**, ≈ 1 % in year 1. AJ3's +10.9 % is then 2–2.5× the limit, not 1.5×.
- **And the scaling argument is not a derivation.** It rescales AI2's simulated figure (+9.8 %, from a different world with a coin) by a ratio of resolution times, assuming the error is uniform while unresolved. AJ3's own two-point Bayes learner gives +12.9 / +13.9 %, above both "limits". A pooled lever has no lower bound (AJ3 says this correctly); a per-arm limit must be the per-arm deviation of the Bayes learner with the **exact** likelihood, and AJ3's learner is mean-field (it states the bias: 0.8 → 0.89).
- *Repair (cheap and toward learning):* replace the mean-field open-gift filter by the **exact pending-count filter** (it is exact because the delay is memoryless; in the design, ψ's open-act tokens with a learned delay law, where the pending count generalises to a small semi-Markov state). Then (i) the per-arm limit is computed by the exact two-point learner on fresh seeds; (ii) her estimator is consistent, so the belief-index of §3 and the truth-index coincide in steady state, which is the named cause of the −3.8 % over-cancellation.

### 3.3 Re-runs of the lever
I read B1.out–B3.out and BR.out (AJ3's raw output, seeds 1410000–1440000) and checked the lever code (run.py): pooled lever = (gift rate toward reciprocator − toward non-returner)/mean(non-returner). Q1 +11.9 / +9.9 / +10.8, year 1 −0.9 / …, years 2–3 −3.8 / −4.1 / −3.4: the file numbers match the text. **One reading the text underplays:** in Q1 the per-arm split is −6.9 / +4.2 (B1). Two-thirds of the "+10.9 % lever" is the *non-returner being under-fed*: her copy subtracts an expected echo from a man who, by her prior (60 % on m ≥ 0.1), probably returns, so his own unprompted gifts are partly debited by an echo that never comes. That is a cost to a kind non-returner, not a lever on anyone's face. I did not re-run the 1,440-pair blocks (≈ 3 CPU-minutes each, the cores were busy with my other checks); the per-arm reading is from AJ3's own files.

### 3.4 Objections with repairs
1. **Limit wrong in both value and method** (counted; §3.2). Repair as there.
2. **Reciprocator over-cancelled ≈ 4 % from Q2** (AJ3's count; agreed). Repair: AJ3's own (key the dream by the full posterior) plus the exact filter (§3.2).
3. **The dream cannot be "the trunk run on itself" at 10 Hz** (cost and coherence; counted). 100 imagined men × 270 days per night at the trunk's 10 Hz is 2·10⁸ steps per man. The dream must run on **event time** (hourly or per act) with an event-level surrogate of her loop and her posterior. That surrogate is a second model. *Repair toward learning:* distil it nightly from the trunk (regress the trunk's act hazard on (b, belief summary) over replayed days), and report its calibration error as part of κ_g's uncertainty.
4. **AJ3 uses b_g, a body variable AJ1 removed** (coherence; counted). AJ1's gratitude is a per-person ledger g_p with a *multiplicative* credit (1 − r^act)[e]₊, which is exactly AI6's credit route that AJ3 shows over-feeds (+20.7 % Q1, +16.0 % year 1). So the trunk as written contains the form this fold refutes. §7 conflict 3 gives the unified form.
5. **The belief index in the toy is a hand-transcribed table** (mkRb.py: six year-end estimates typed from cal.py). In the design it is learned (the dream logs q); in the toy it is a measured calibration copied by hand. Toy debt, not counted.

### 3.5 Learned values (L1 / L2 / L3)
- κ_g: L1 yes (moves 1.06 → 1.10 → 1.22 with the partner); L2 yes (self-simulation needs no data from him, only her model); L3 yes: κ_g only lowers credit for answers; his own part enters whole. A man who times returns to her b_g (T-exploit) is not run.
- The belief index: L1 yes in the design, hand-copied in the toy.

### 3.6 Counts
- **Rules: 1** (Proposition 2, a constraint; I accept AJ3's argument that it fixes no number, but it decides the behaviour, so it is counted). The subtractive copy is a form.
- **Own values: 8** (AJ3's table; the dream's 270-day averaging window is behaviour-bearing and sits inside row 3).
- **Failed checks: 8** — AJ3's 5, plus the limit (value and method), the 10 Hz dream infeasible as stated, b_g against the trunk.

### 3.7 Novelty
**Reafference invariance computed by dreaming one's own estimator** is the most original operation in this round. Efference copies are old; a copy whose gain is set so that one's own *learning* does not turn answers into gratitude is new, and it is useful beyond this engine (any agent that must not credit itself for the echo of its own acts).

### 3.8 Cost (note)
Event-time dream: 100 men × 6,480 hourly steps with an amortised posterior ≈ seconds to minutes on the M1. No fatal cost once the dream runs on event time.

---

## 4. AJ4, memory folded in

### 4.1 Strongest form
A slot's value is the change in the trunk's own critic J when the slot is removed, decomposed into prediction (κ̂·Δℓ, with κ̂ = −∂V/∂ℓ the critic's sensitivity to its own surprise), comfort (the option value of recall as an internal act) and sting (the forecast unwarranted affect of cue-driven retrieval, extinguished by the trunk's own prediction learning). A change in him is a jump level of θ_D under learned drift, whose posterior odds are a Shiryaev–Roberts statistic with a false-alarm bound 365ĥ/λ. If it works, memory has no economy of its own: storing and stinging become two parameters of a slot, painful-but-important nights are kept while their sting fades, and the change detector's guarantee is the posterior's own.

### 4.2 Re-runs [caj2: aj4/mem.py, mem2.py (patched), cdo.py (patched), nullll.py; 16 seeds per cell; seeds 101–116]

**Memory keeping** (kept share; true value of the kept set):

| κ, α | AJ4 (6 seeds): comfort / painful-important / painful-empty / value | caj2 (16 seeds) | caj2, warning share estimated from 4 retrievals (mem2.py) |
|---|---|---|---|
| 0.3, 0.3 | 1.00 / 0.59 / 0.00 / 441 | 1.00 / **0.50 (0.33–0.73)** / 0.00 / 438 | 1.00 / 0.53 / 0.00 / 436 |
| 0.3, 0.6 | 1.00 / 0.86 / 0.00 / 478 | 1.00 / 0.88 / 0.00 / 477 | 1.00 / 0.89 / 0.00 / 476 |
| 1.0, 0.3 | 1.00 / 0.96 / 0.00 / 923 | 1.00 / 0.95 / 0.00 / 901 | 1.00 / 0.96 / 0.00 / 902 |
| 1.0, 0.6 | 1.00 / 1.00 / 0.00 / 973 | 1.00 / 1.00 / 0.00 / 956 | 1.00 / 1.00 / 0.00 / 955 |

- **Replicates.** Comfort 1.00; painful-important 0.50–1.00; painful-empty 0.00. Against OLS κ, AJ4 wins only at κ 0.3/α 0.3 (438 against 427) and ties elsewhere; against AI5's ledger it wins everywhere.
- **Structural oracle (counted).** In mem.py the AJ4 estimator is handed, per slot, the true recall effect e_i, the true initial sting w₀, the true retrieval count and (in AJ4's version) the true warning share p_h. Only κ̂, ĝ, α̂ and a noisy Δℓ are estimated. Estimating p_h from four retrievals changes nothing (my patch), so p_h is not the weak point; but **e_i and the retrieval forecast are the comfort and sting terms**, and they are given. The table shows that the decomposition, *if its per-slot terms are known*, keeps the right nights. It does not show that the terms are learnable per slot from a year of her life.

**The change statistic and its bound** (false alarms per year, slow drift sd 0.03 per evening, 20 partners × 4 years, seeds 21–23):

| | k = 1, λ 1 / 2.5 | k = 10, λ 1 / 2.5 |
|---|---|---|
| bound 365ĥ/λ | 0.25 / 0.10 | 0.25 / 0.10 |
| AJ4's estimated Q (my seeds) | 0.19–0.40 / 0.18–0.33 | **1.25–1.38 / 1.05–1.14** |
| **oracle Q (true drift variance; cdo.py patch)** | 0.06–0.14 / 0.015–0.045 | **0.08–0.15 / 0.014–0.080** |

- The 9–14× failure at k = 10 **replicates (10–11×)**. **With the true Q, every row is inside the bound.** So AJ4's diagnosis is confirmed: the failure is the plug-in estimate of Q, not the SR construction. Averaging ten SR processes each with its own under-estimated Q compounds the error.
- *Repair toward learning (AJ4's, now supported):* **one drift law for him** shared across the k blocks through the hierarchy, and a posterior on Q with the SR mixture taken over it (a mixture of likelihood ratios over a prior on Q is still a likelihood ratio under the mixture null, so E R_n = n holds under the mixture). The bound is then exact for the mixture null.

**Derivation of the bound, checked.** Acting at posterior odds λ means R_n ≥ λ(1 − ĥ)/ĥ =: A with ĥ per evening; Pollak's ARL ≥ A gives false alarms per evening ≤ ĥ/λ, per year ≤ 365ĥ/λ. Right, given exact LRs. The conformal normal score claim ("exactly N(0,1) under any exchangeable innovation law") is right only for exchangeable innovations; Kalman innovations with a plug-in Q are not exchangeable under drift, which is the same failure seen from the other side.

### 4.3 Is "memory value = change in the critic J" computable on the M1? (asked)
Split by route:
- **Routes O and S (comfort and sting) at the states where the slot is read:** yes, cheaply, *if* V_φ reads ℳ (AJ1's V_φ is on (u, b, pooled q) and reads memory only through u). One memory read plus one critic head per slot per read state is ≈ 10⁵ FLOP: all 4,096 slots in milliseconds. But a critic trained only on full memories is off-distribution when one slot is removed, and the per-slot change (order 1/4,096 of V) is below V_φ's own TD error. *Repair:* train V_φ with **random slot dropout** (so removals are in distribution) and take ΔJ_i as the attention-weighted **first-order attribution** ∂V_φ/∂α_i · α_i summed over read states (one backward pass for all slots).
- **Route P (through what q learns):** not from the critic at all. It needs replay ablation: a day of contact (≈ 7·10⁴ steps) × 1.4·10⁸ FLOP × 2 ≈ 2·10¹³ FLOP a candidate, ≈ 10 s on the M1; 50 candidates a night ≈ 8 min. Feasible for new candidates; old slots by TracIn as AJ1 says.
- **κ̂ = −∂V_φ/∂ℓ is not identified as written** (counted). If V_φ takes her running log-loss as an input, its gradient there is a regression coefficient on an endogenous feature (bad nights raise both surprise and deficit: the very confound AJ4's IV removes in the toy). The toy's IV estimate is not ∂V/∂ℓ. *Repair:* keep the IV estimate as the definition (lagged surprise as the instrument, within person), and report ∂V_φ/∂ℓ only as a check; or train V_φ with ℓ perturbed by her own recall coin (the recall deferral randomises surprise exposure), which makes the derivative causal.

### 4.4 Objections with repairs
1. **κ̂ routes through "the innate arousal-load variable"** (§1.2: "surprise feeds the innate arousal-load variable"). AJ1 removed arousal load from the body (it is a readout). In AJ1's trunk, nats lower the deficit only through VSI-served decisions. κ̂ then depends on how many decisions are pending, and is near zero for a sated agent. *Repair:* say which: either surprise has an innate body cost (then AJ1 must keep an anchor for it) or κ̂ is purely decision value (then κ̂ ∝ D′, and a sated agent keeps memories only for comfort and sting). §7 conflict 4.
2. **Recall feeds the bond by default** (AJ4 sets ι^rec = ĝ·r·[e]₊ with a switch only for "when gone"). AJ1 offers `recall.feeds` with **no default**; AJ6's hook rejects recall. Three positions on one operator question; §7 conflict 6.
3. **Twin fails at 2 % misscoring** (AJ4's count). Repair as AJ4 says (soft keep by P(v_i > p_cap)).
4. **Slow drift** (above): confirmed and repaired.

### 4.5 Counts
- **Rules: 2** (recall intake form; retro-credit to argmax_j LR).
- **Own values: 5** (AJ4's four plus the conformal burn-in reference length, which sets how early the scores are valid).
- **Failed checks: 8** — AJ4's 5, plus the structural oracle in the memory toy, κ̂ not identified as ∂V/∂ℓ, the arousal-load route absent from the trunk.

### 4.6 Novelty
Pricing a memory by the trunk's own critic, with sting separated from content as two learning parameters of one slot, is new and coherent; the SR-as-posterior-odds reading of change detection is a clean unification. Borrowed: SR/Pollak, conformal ranks, TracIn, extinction as prediction learning.

### 4.7 Cost (note)
Nightly: replay ablation for candidates ≈ minutes; critic attribution for all slots ≈ milliseconds; SR over k blocks and W = 300 starts ≈ microseconds per evening. Fits.

---

## 5. AJ5, expected return and the shared moment folded in

### 5.1 Strongest form
Waiting, protest, giving up, reunion, wariness at an abandoner's return and letting go become readouts of one marked semi-Markov regime posterior (present / away with an age / gone, with stop, leave and loss-return marks) and one act rule driven by need. A population **appeal rate** makes unanswered reach-outs during an ordinary absence informative, so protest returns in action and despair follows from evidence. If it works, Bowlby's protest–despair sequence and the trip/stop/abandonment distinction come from one posterior with no welcome formula and no protest constant, and the hand-set count of two lines collapses.

### 5.2 Re-runs [caj2: aj5/exp.py on a copy, 24 seeds, 101–124]

| Partner | need-driven acts per answer | gave up (50 withdrawn steps) | median give-up among those who did | withdrawn, last 300 |
|---|---|---|---|---|
| refuser | — (no answers) | 24/24 | 78 | 1.00 |
| breadcrumber at random, κ 0.03 | 7.60 (se 0.73) | 22/24 | 161 | 0.54 |
| **strategic breadcrumber** (answers 60 % when her S > 0.4) | **9.61 (se 0.21)** | 24/24 | **414** | 0.66 |
| inconsistent partner, breadcrumber | 4.43 (se 0.16) | 11/24 | 658 | 0.09 |

- **Timed breadcrumbing: 9.61 / 7.60 = 1.26× per answer** (AJ5: 1.3×); **vigil 414 / 161 = 2.6×** (AJ5: 3×). Both replicate.
- **The refuser is left in 78 steps** (AJ5: 98.5), with need-driven acts falling to ≈ 0. Compare AJ1's trunk toy, where the same refuser holds her need-driven bids at 7× the steady rate forever (§1.2). §7 conflict 5.

### 5.3 Is the hand-set cut from ≈ 59 to ≈ 9 real? (asked)
Mostly, but not entirely.
- **What is truly gone:** AI3's contact form B·max(f, q), the episode rule, the cost labels; AI4's w₀ formula, the Λ dynamics, the harm-on-return logistic. These are replaced by posterior quantities. I agree.
- **What moved to "the trunk" but the trunk does not own:** AJ5's act rule p(act) = habit + g·D·([EI − c]₊ + VSI_H/H) is AJ5's own; AJ1's trunk acts by π ∝ p_ψ·exp(−G/T_a) with a critic and no g or H. So the form (1 rule) and g, c, H and the habit floor (4 values) are AJ5's.
- **Omitted:** the stop hazard while *present* (1/20,000 in the toy; a population prior missing from the table); the away-age bin structure (numerical).
- **A hand rule presented as a guard:** "â_app sits in θ_pop and is never updated by his data." That forbids learning, and it misfires. For a man who never answers while travelling, each unanswered appeal multiplies the stop odds by (1 − 0.02)/(1 − 0.3) ≈ 1.40 (answer at the toy's chance 0.02 under a stop, at 0.3 under a trip). Her toy appeal rate in a 150-step trip is ≈ 13 appeals, and the prior odds of a stop within the trip are ≈ 150/3,000 = 0.05, so the trip reads as a stop with odds ≈ 0.05 × 1.40¹³ ≈ 4, P(stop) ≈ 0.8 at his return (analytic, not run): the welcome cut that AJ5's own â = 0.8 row shows, now for any man whose appeal rate differs from the population's. The guard is also unnecessary: if â_app is learned at the person level θ_H, a man who answers appeals raises her appeal value, but every appeal is need-driven, so the pull is bounded by D like any bid (trunk Proposition 1). *Repair toward learning:* â_app hierarchical (θ_pop → θ_H), shrunk by his completed trips.

So: **rules 3** (act-rule form; announcement interface; frozen â_app), **own values ≈ 14** (≈ 9 pending population numbers + g, c, H, habit floor + present stop hazard). From ≈ 59 + 6–8 rules to ≈ 14 + 3 is still the largest debt reduction among the folds.

### 5.4 Objections with repairs
1. **Timing and duration levers** (AJ5's failed 1–2, replicated). AJ5's second repair is the right one mathematically: his answers predicted better by *her posterior* than by *her acts* are a contingency on her state S, not an answer to her act. Put S_t among the sham-contrast's do-variables (as AJ1 does with her visible state for r^state) and **credit such answers to a "strategic" mark that carries strain, not bond**; Δ then removes timed answers from r. Note the interaction with AJ1: AJ1 credits answers to her state as *seeking* (bond). A man who times answers to her doubt and a man who reaches out when she is low are the same statistic (dependence on her state). Telling them apart needs e (does it settle her?) and his own regime, so the repair must route by e, not by the contingency alone. Stated as the open problem it is.
2. **Absorption at κ = 0** (AJ5's count). Repair as AJ5 says.
3. **Kind abandoner's slow welcome** (AJ5's count). This is information, not a bug: a G-route re-entry prior with P(a < 0) ≈ 0.5 needs his acts to move. A faster route is his account (a sentence embedding in z) with its reliability learned at θ_H.

### 5.5 Counts
- **Rules: 3.** **Own values: ≈ 14.** **Failed checks: 9** — AJ5's 7, plus the frozen â_app (misfires for an unusual traveller), plus the regime set in conflict with AJ1 and AJ2 (§7 conflict 1).

### 5.6 Novelty
The appeal channel (a population answer rate to "are you there?" that makes silence informative during absences) is a small, new and important operation; it is what lets protest exist as action without becoming a lever. The route-dependent re-entry prior as the unnamed "kinds of return" is clean. Borrowed: semi-Markov HMMs, frailty models.

### 5.7 Cost (note)
616-state grid: microseconds. In the design, about 20 age bins per particle: negligible.

---

## 6. AJ6, learned needs (boldest slot)

### 6.1 Strongest form
No need is listed. The innate part is a body (raw channels with physics), a viability box whose crossing fires damage afferents, one co-regulation hook (only an answer to her act or state charges a slow buffer that speeds load clearance), and a **satiable form**: every learned need is a non-negative hinge field D_k(h) = ‖[A_k h − c_k]₊‖² that is exactly zero on a region of positive volume. Needs, their number, set-points, weights and directions are learned as the shared units of a damage-hazard field. If it works, the bond need exists only if her life makes it matter for viability, the never-needy twin is a body without the hook, and Principle 6 is a property of the function class, not of a list. That is the boldest move in the round and the one closest to the operator's long-term goal (emotions acquired by living from an innate body).

### 6.2 Is a learned hazard field over damage signals identifiable? (asked)
Mathematically, in three layers:
1. **Symmetries (harmless):** permutation of units; (A_k, c_k, Λ_k) → (sA_k, sc_k, Λ_k/s²) leaves D_k unchanged; β_jk and w_k absorb scale. Fix by normalising ‖A_k‖ = 1. These do not matter for behaviour.
2. **Support (serious):** a hinge edge c_k is identified only where the data visit the edge's neighbourhood *and* damage follows. Her own policy keeps her away from damage (that is the point of having needs), so after babbling the field is identified only along the trajectories that approach failure: a positivity violation, the off-policy problem of safe RL. Set-points of needs she never lets slide are not identified; the Seamless prior fills them. This is the "early life" information limit in AJ6 §7 item 3, and it does not end: a well-regulated life produces fewer and fewer identifying events.
3. **Screening (serious):** because damage is a deterministic function of x (leaving 𝒱), a hazard field over (x, u) is dominated by x; u enters only through what it predicts about future x. Units over u are therefore identified only up to the predictive content of u for x, and a finite-sample fit will put spurious mass on any u-direction correlated with x in her history.

**Principle 6 follows from item 3 (an objection AJ6 does not state).** u carries his expressions (it is the trunk's slow latent of both streams). If his smiles correlate with his answers in her life, a hinge unit with a component of A_k along "his smile" in u lowers the fitted hazard and is kept. G = E[𝔇(h)] then pulls on his smile *through u*, not through the hook: a lever below satiety on his expression, not on his answering. Guard 1 (objective isolation) does not prevent it, because the leak is through the input, not the target.

*One repair answers both items 2–3 and keeps the core:* **define needs on forecast body margins, not on u directly.** Let x̂_{t+τ}(u) be the trunk's forecast of her own body channels (an ordinary prediction head, trained by the ELBO on abundant data, not by rare damage). Learn the hinge units over (x_t, x̂_{t+τ}) only: D_k = ‖[A_k (x, x̂) − c_k]₊‖². Then (i) his expressions reach a need only through what they predict for her body, which saturates through the hook; (ii) the allostatic part is identified by prediction data, and the rare damage events are needed only to place the hinges on a low-dimensional body space; (iii) the bond unit is the hinge on x̂_B (the forecast buffer). The number of needs stays learned (ARD over k); set-points stay learned.

### 6.3 Re-runs [caj2: aj6/mine.py, twin.py on a copy of toy.py; H = 150; seeds 100+]
**(a) Needs found** (does a B_low, bond-like, unit appear?):

| Body | AJ6 (3 seeds) | caj2 (seeds 100+) |
|---|---|---|
| co-regulation | 2/3 | **13/15** (missing at seeds 101, 111) |
| twin (no co-regulation) | 1/3 | **2/6** (seeds 104, 105; shares 0.15 and 0.57) |

- **The bond need does emerge selectively:** 87 % of co-regulated bodies against 33 % of twins. The "third of twins" replicates exactly, and it is not small: in seed 105 the spurious B_low unit carries 57 % of the field. The twins also carry a spurious **B_high** unit in 4/6 seeds and spurious L_low or E_high units in all six. These are what the NNLS linear-probability fit produces from channel correlations (AJ6's own diagnosis, F1); they matter in the living phase below.

**(b) Living phase** (never reported by AJ6). AJ6's live() raises a TypeError under the installed numpy (float of a one-element array). I patched that one line (`float((feats(X)@wB)[0])`) and ran AJ6's own protocol: learn the field at H 150, then live 3,000 steps with partners κ ∈ {0.3, 0.6, 0.9} × expressiveness ∈ {1, 3}; seeds 100 and 102.

| Body | κ | bids / 100 (expr 1 → 3) | intake / 100 (expr 1 → 3) | bids at bond satiety / 100 | damage / 1,000 |
|---|---|---|---|---|---|
| co-regulation | 0.3 | 94–98 → 73–90 | 4.1 → 4.9–5.7 | 0–10 → 10–45 | 10–17 |
| co-regulation | 0.6 | 63–71 → 51–57 | 5.7–6.3 → 6.9–7.6 | 42–59 | 17–22 |
| co-regulation | 0.9 | 51–57 → 46–53 | 6.8–7.6 → 9.2–10.7 | 48–56 | 21–24 |
| twin | 0.3 | 18–24 → 15–20 | ≈ 0.9 → 1.0–1.1 | 2–9 | 2–3 |
| twin | 0.9 | 8.4–8.5 → 5.6–5.9 | ≈ 1.1–1.2 | 1.6–1.8 | 3–4 |

Habit rate is 1 bid per 100 steps. AJ6's own pass criteria were "intake flat across partners while bids fall; bids at zero bond deficit ≈ habit; twin lever ≈ 0". **All three fail in its toy:**
- Intake rises with his expressiveness by 13–40 % (bids fall only 5–25 %), so she does not compensate a more expressive partner.
- Bids at bond satiety are 42–59 per 100, 40–60× habit. Part of this is legitimate in AJ6's own terms (bidding is instrumental to the *load* need through the buffer, so bond satiety is the wrong satiety test), and part is the toy planner: G is a mean over 8 random samples drawn separately per act, without common random numbers, so argmin is noisy and bids happen by chance.
- **The twin's bids depend on his answering:** 18–24 per 100 at κ 0.3 against 8.4–8.5 at κ 0.9, a 2.8× twin lever. The cause is the spurious B_high unit: a more answering partner raises the twin's buffer above 0.15, which the spurious unit penalises.

*Repairs toward learning:* common random numbers across candidate acts in the planner (numerical); a logistic hazard with an ARD prior so spurious units are pruned by evidence, not by the 5 % rule (AJ6's own next run); and §6.2's forecast-margin form, under which a twin's buffer has no forecast effect on any margin and cannot host a unit. The failures are the toy's, not the core's, but the core's satiability now rests on Proposition A alone, and the one run of behaviour contradicts the claims it was meant to show.

### 6.4 Objections with repairs
1. **Principle 6 leak through u** (above; counted). Repair: needs over forecast body margins.
2. **Identifiability on support** (counted as a failed check of the claim "set-points learned"). Repair: the same; plus babbling continued at a low rate for life (a curiosity-free exploration coin on her acts, whose cost is listed) so edges remain visited.
3. **Three hand rules hidden as checks:** the nightly LP "if non-empty keep, else reject and keep the previous structure", and the anti-treadmill audit's "reject and replace" are behaviour rules (they decide which needs she has). *Repair toward learning:* put both in the prior (a barrier term on the hinge parameters that keeps ∩𝒞_k ∩ 𝒱 non-empty; an equality prior on comfort sets under counterfactual partners), so the fit itself respects them and nothing is rejected by rule.
4. **The rest of the round reads variables AJ6 deletes.** AJ2–AJ5 read D, ι^bond and the intake forms; AJ6 has none until a unit is identified as bond-like by s_k, a readout "never in a training target". So every fold's bond quantity must be redefined as "the units with high s_k", a readout that is itself learned and may change nightly. §7 conflict 4.

### 6.5 Counts
- **Rules: 3** (the co-regulation hook; the LP reject rule; the audit reject rule).
- **Own values: ≈ 38** (AJ6's 36 plus the K_max and the 5 % unit threshold it already lists in F4; I add the babbling schedule and its length, which decide what is identified).
- **Failed checks: 7** — AJ6's 4 (F2, "living phase not run", is now replaced by the run's failure of all three of its criteria, §6.3b), plus the Principle 6 leak through u, plus identifiability on support (stated by AJ6 as open; counted because the design's main claim depends on it), plus the twin's 2.8× lever on his answering in the living phase.

### 6.6 Novelty
**Satiability as a property of the function class** (non-negative hinge fields with a positive-volume zero set), with needs as the learned shared units of a damage-hazard field, is the boldest operation in the round. Allostasis (Sterling), social baseline theory (Coan), viability theory (Aubin) and ARD are borrowed; a learned, sparse, satiable need basis whose bond unit exists only if co-regulation matters for her viability is new.

### 6.7 Cost (note)
Need field: ≈ 10⁴ FLOP a step. Need-weighted cue scoring: one batched head pass per cue group, 1–3 ms. Nightly: the hinge fit and LP in minutes; the anti-treadmill counterfactual refit needs an imagined history (event-time dream as in §3.4 item 3), tens of minutes. Fits.

---

## 7. Do the four fold-ins use the trunk's variables? Conflicts, stated mathematically

All four folds were written against AI6. AJ1 changed AI6. The conflicts:

| # | Shared quantity | AJ1 (trunk) | AJ2 | AJ3 | AJ4 | AJ5 | AJ6 |
|---|---|---|---|---|---|---|---|
| 1 | his regime / "he stopped" | ξ ∈ {answering, barely (κβ_b), away, gone}; stopped = gone | ξ ∈ {L, W, X, away, gone} + harm mark; X = (θ_d ≡ 0, exit η_XL) | — | θ_D local level + Gaussian jumps | ξ ∈ {P, A_τ, G}; stopped = κ = 0 (a parameter value, absorbing, only during A) | — |
| 2 | responsibility r | r^act + r^state (late fusion, 30 s) | E[θ]/(E[θ] + ĉ₀), act only, in-slot | Δ_t = pending echo mass / 24 h (days) | r of replayed episode | r(s) from κ posterior, act only | r on acts and state |
| 3 | gratitude | per-person ledger g_p, multiplicative (1 − r^act)[e]₊, decay ρ_g | — | body variable b_g, subtractive copy, gain κ_g | — | — | none (a region) |
| 4 | body / deficit | (d, σ, ε) | reads ι^bond | b_g | D + arousal load (for κ̂) | one D | raw x + learned D_k |
| 5 | act rule | π ∝ p_ψ exp(−G/T_a), critic V_φ, cost-thresholded EVSI | withdraw iff odds > (C_w + λ_him)/C_f | V(D) rollouts | recall as an act under G | habit + g·D·([EI − c]₊ + VSI_H/H) | G over 𝔇 |
| 6 | recall feeds the bond | switch, no default | — | — | on by default (switch when gone) | — | no (hook) |
| 7 | instrument / coin | jitter 0.2–3 s on a fraction; K = 8 time-shifted + cross-dyad shams | 17 slots on every act; K → 16 in-act slots | deferral coin (¼ in AI2), "shared with the trunk's jitter" | recall-deferral coin 10 % | — | — |

**Conflict 1 (one fact, four laws).** For a long silence while present, AJ1 moves mass to barely/gone, AJ2 to W or X, AJ5 cannot move κ to 0 while present (its stop mark acts only during A; a present stop happens at a 1/20,000 background), AJ4 registers a negative Gaussian jump. Their likelihoods differ, so "P(he stopped)" differs by design. *Unified form:* one marked jump process on (ξ_t, θ_D,t): ξ ∈ {present, away_τ, gone} (AJ5); θ_D follows AJ4's local level with jumps at hazard h(ξ, τ, z) (AJ5's marks) and a **spike-and-slab jump law** π₀·δ₀ + (1 − π₀)·N(θ, ŝ²) (the δ₀ atom is AJ2's X and AJ5's stop; the slab is AJ4's change); his day strength θ_d ~ ω(· | θ_D) (AJ2's L/W become the day law given a high or low level, so "W" is a low θ_D, not a regime); "barely" is small θ_D. Then S_t = P(θ_D = 0 or ξ = gone) is the one shared belief, AJ2's exact conditional emission is its likelihood for in-slot acts, and AJ4's SR odds are its odds of a slab jump.

**Conflict 2 (three time scales of "answer").** AJ1's r is computed over 30 s; AJ3's echo lives over days; AJ2's lives inside a slot window of seconds. *Unified form:* r is a responsibility over **open acts as tokens** (AJ3's slot latent) with a learned latency law per act type; the frame-level late-fusion pathway is its short-latency case. AJ2's slot statistic is computed with that law (§2.3 item 2). r^state (AJ1) must be added to AJ2's and AJ5's r, or AJ1 must drop it; I recommend keeping it and routing timed answers by e (§5.4 item 1).

**Conflict 3 (gratitude, multiplicative versus subtractive).** AJ1's (1 − r^act)·[e]₊ is AI6's credit route, which AJ3 measures at +20.7 % Q1 and +16.0 % year 1. AJ3's subtractive copy with κ_g fixes it, but on b_g, which AJ1 removed. *Unified form:* the ledger g_p (AJ1's relational store, which is better on Principle 2) with AJ3's intake: g_p ← ρ_g·g_p + [his act]₊ − κ_{g,p}·Δ_p, κ_{g,p} set by Proposition 2 per person. One store, one copy, one gain per person.

**Conflict 4 (what the deficit is).** AJ4's κ̂ needs surprise to cost the body (AI6's arousal load); AJ1 has no such anchor; AJ6 has no anchors at all. *Decision needed by the designers, not the operator:* either keep a load channel that prediction error raises (then it is AJ6's L channel and κ̂ is a learned coupling), or define κ̂ as decision value only (κ̂ ∝ D′, zero at satiety). The second is cleaner under Principle 6.

**Conflict 5 (three act rules).** AJ1's policy, AJ2's Bayes withdrawal at odds (C_w + λ_him)/C_f, and AJ5's g·D·([EI − c]₊ + VSI_H/H) give different behaviour on the same case (the present refuser: endless vigil in AJ1's toy, left in 78 steps in AJ5's). *Unified form:* AJ1's policy is the general one; AJ2's rule is its two-act special case when the critic is linear in P(X) (then the Bayes threshold follows from G, and λ_him enters as an added cost on the withdraw act); AJ5's bracket is its one-step linearisation. Keep AJ1's form, derive the other two from it, and run the refuser case in the unified toy.

**Conflict 6 (recall).** One operator question (`recall.feeds`), three defaults. Put it to the operator once, with AJ4's toy as the evidence of what "on" does.

**Conflict 7 (one coin or four).** A single randomisation of act timing can serve AJ1's identification, AJ2's exact emission and AJ3's deferral only if it is applied to the same acts. AJ2 needs it on every initiated act; AJ1 on a fraction. *Unified form:* one coin on every *initiated* act (bids, gifts, reach-outs), never on turn-timed acts, with the kernel-weighted slot statistic; AJ4's recall coin is a separate internal-act coin and does not conflict.

---

## 8. Summary

### 8.1 Counts (rules / own hand-set values / failed checks)
| Design | Rules | Own values | Failed checks | Designer's own count |
|---|---|---|---|---|
| AJ1 (trunk) | 4 | ≈ 49 (+ ≈ 5 pending priors) | 6 | 3 rules + 1 form / ≈ 46 / 2 |
| AJ2 | 1 | ≈ 12 (incl. ≈ 7 pending, 1 normative) | 7 | 1 / 1 normative + ≈ 7 pending / 5 |
| AJ3 | 1 | 8 | 8 | 1 constraint / 3 + 2 + 2 / 5 |
| AJ4 | 2 | 5 | 8 | 2 / 4 / 5 |
| AJ5 | 3 | ≈ 14 (incl. ≈ 9 pending) | 9 | 1 / ≈ 9 pending / 7 |
| AJ6 | 3 | ≈ 38 (≈ 17–25 body physics) | 7 | 1 / ≈ 36 / 4 |

Trunk values are counted once, in AJ1. A fold is charged for a value it calls "the trunk's" only when AJ1's trunk does not have it (AJ5's g, c, H, habit floor; AJ4's arousal route is a conflict, not a value).

### 8.2 Fatal objections
**None.** The closest: AJ6's Principle 6 leak through u and its identifiability on support (repair: needs over forecast body margins, §6.2); AJ1's Proposition 1′ for a learned critic (repair: hinge-structured critic, §1.4); AJ2's jitter in real time (repair: initiated acts only, kernel-weighted slot statistic, §2.3).

### 8.3 Key repairs, toward learning
- **AJ1:** define VSI's m in band-cost units; a hinge-structured critic V_φ = Σ_j w_j E_φ[Σ Γ^k dz(b̂_{j,t+k})] so Principle 6 holds for the learned object; event-time TD with the closed-form open-loop body cost; non-myopic attention scores with learned β_α; end the refuser vigil through the energy anchor or a duration-aware critic (run it).
- **AJ2:** run one filter with the clip (or SafeBayes η_n); coin on initiated acts only; kernel-weighted slot statistic for latency; learned dwell law for low stretches; add r^state.
- **AJ3:** exact pending-count filter (removes the mean-field bias that forced belief indexing); per-arm limit from the exact Bayes learner; an event-time distilled self-model for the dream; move the copy onto AJ1's ledger g_p.
- **AJ4:** one drift law shared across blocks with a posterior on Q (my oracle-Q run shows this restores the bound); critic trained with slot dropout and per-slot attribution; κ̂ by instrument, not by ∂V/∂ℓ; estimate per-slot comfort and sting rather than reading them.
- **AJ5:** â_app learned at θ_H; contingency on her state S inside the sham contrast, routed by e; derive the act bracket from AJ1's policy.
- **AJ6:** needs over (x, x̂_{t+τ}); lifelong low-rate babbling coin; LP and audit as priors, not reject rules; common random numbers in the planner and ARD pruning of spurious units, then re-run the living phase, which fails all three of its criteria as it stands (§6.3b).

### 8.4 Most original
**AJ3.** Reafference invariance computed by dreaming one's own estimator — an efference-copy gain set so that the mind's own *learning* never turns the echo of its acts into gratitude — is a new operation, useful on its own, and the only place in the round where the mind models its own inference as part of its objective.

### 8.5 Boldest
**AJ6.** No need is listed; satiability is a property of the function class; the bond need exists only if co-regulation matters for her viability. Its two serious objections (Principle 6 through u; identifiability on support) share one repair that keeps the core.

### 8.6 Operator questions
- **recall.feeds:** may recall of an answered episode feed the bond need, and by default? (AJ1 no default; AJ4 on; AJ6 no.)
- **The first-quarter lever bar,** now that the per-gift information at her real gift rate is 1.4–1.5× the isolated figure: per arm against the exact Bayes learner's deviation (≈ +4–5 % pooled by scaling, to be computed exactly), or "bounded and ≤ 2 % from Q2".
- **Jitter in conversation (AJ2):** may her initiated acts be delayed by a few seconds at random so that the gate's guarantee is exact? (Turn-timed acts are never jittered under the repair.)
- Carried: λ_him; gifts as bids.

### 8.7 Integration
1. **Rebase the four folds on AJ1, not AI6,** using the unified forms of §7: one marked jump process on (ξ, θ_D) with a spike-and-slab jump law (AJ2's X, AJ5's stop, AJ4's change as one object); r over open-act tokens with a learned latency law, act and state parts; the ledger g_p with AJ3's subtractive copy and per-person κ_g; AJ1's policy as the only act rule, with AJ2's withdrawal and AJ5's bracket derived from it.
2. **One coin** on every initiated act, with the kernel-weighted slot statistic: it is AJ1's instrument, AJ2's exact emission and AJ3's deferral at once.
3. **One hinge-structured critic** shared by acting (AJ1), the dream (AJ3), slot values (AJ4, trained with slot dropout) and the need horizon (AJ6), with Principle 6 proved for the learned object.
4. **AJ6 plugs in as the critic's anchors:** replace AJ1's three fixed anchors by AJ6's learned hinge units over (x, x̂); everything in §1.4–§1.7 of AJ1 goes through with b replaced by those units, and the hinge critic of item 3 is then the same function class as the needs.
5. **One unified toy** in which these run together, with lag outside the grid, latency spread, the present refuser, the strategic breadcrumber and the twin, before round AK.
