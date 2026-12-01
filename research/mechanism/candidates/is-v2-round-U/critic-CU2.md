# Critic CU2, round U: mathematics, ML training, novelty, principles, the M1 budget

Reviews U1 (friction strip, deeper), U2 (frustration, deeper), U3 (condensate, new primitive), U4 (hope, new lens). Procedure: the sixth decision's (strongest form; objections each with a repair, FATAL only if no repair keeps the core; novelty; cost as a note). No averaging, no ranking. I designed nothing in this competition. I wrote all four reviews before I opened critic-CU1.md; the closing section was added afterwards.

**My checks.** numpy/scipy scripts in /tmp/claude-0/cu2/: gates.py (power and null rates of the four contingency gates), mirror.py (a closed-loop twin with a partner who mirrors her realised face), fh.py, fh2.py and reent.py (Flory–Huggins binodal, lever rule, ternary re-entrance), misc.py (U1's fold margin, U3's need pool, U4's dormant routes, U2's souring criterion against load). Toy figures only; none says anything about people. **[cu2]** marks my results.

---

## Findings that apply to more than one design (stated once)

**X1. The jitter-contingency gates are tested only with partners who follow her jitter strongly. A real person probably tracks a 5 % micro-movement weakly (U1, U2, U4; U3 in a different form).** [cu2, gates.py] U1's escrow needs z ≥ 5 within one block of 256 events. The chance of a full or partial release depends on the per-event correlation r between his movement and her dither:

| r | P(z > 5) per block | mean release |
|---|---|---|
| 0.05 | 0.000 | 0.000 |
| 0.10 | 0.001 | 0.000 |
| 0.20 | 0.047 | 0.009 |
| 0.31 | 0.58 | 0.26 |
| 0.50 | 1.000 | 0.997 |

U1's toy uses β = 0.25–0.6, so it sits in the bottom two rows. At r = 0.05, z = 5 on average needs 10,000 events, about 2.8 h. U2's leaky LLR (15) has a second problem. With a fixed alternative p₁, a partner who follows her jitter more often than his base rate, but by less than about halfway to p₁, gets **negative** drift. So does a lively, contingent partner whose base rate q̂ is above p₁. Examples (q base, p true follow, p₁ = 0.6): (0.3, 0.33) drift −0.146 per event; (0.3, 0.40) −0.059; (0.7, 0.8) −0.066; only (0.3, 0.6) opens. In practice the gates would run mostly on the answer evidence (U1's m̄_b), or stay shut and starve the s_ans = 0 case for real partners. **Repair (shared):**
1. Before any gate constant is fixed, add a G0 measurement on Seamless: the act-residual analogue of r, his micro-response to her micro-act residuals. Size the block from it: B ≈ (z₀/r)².
2. Make U2's alternative relative: p₁ = q̂ + δ(1 − q̂), with δ set from that measurement, or use a mixture SPRT.
3. Pool evidence across blocks with a forgetting factor, and keep U1's "no carry-over" only for the **release**, not for the evidence.
4. If r is tiny in data, say so plainly. Contact at s_ans = 0 then rests on answers gating attention (Report 35 §4.7), which every design allows.

**X2. A closed-loop partner who mirrors her realised face breaks the bitwise claim for any gate that reads his movement (U1, U2, U4).** The twin harnesses use partners whose answers do not depend on her overlay. [cu2, mirror.py] I ran U1's escrow with a partner who tracks her dither (β = 0.33) and also mirrors her realised display (gain 0.5), using common random numbers, and a need overlay for the first 300 blocks. z differs in all 300 needy blocks (max |Δz| 0.96). The fold input r̄_j, which is carried, still differs by 1.7 × 10⁻³ 300 blocks after both twins are sated, and is never bitwise equal again. The same holds for U2's Λ_p, which is stored, and for U4's γ, which feeds ω and the release r. This is the busy-partner class (Report 39 §4.1 item 1): it is real experience, not a leak. But the designs claim bitwise equality in closed loop, and that holds only for a partner who does not mirror. **Repair:**
- add a mirroring partner to the closed-loop arm and report its size, as U1 does for the busy partner;
- optionally residualise his response on her realised non-dither display before computing the statistic. The numerator then loses most of the γΣsΔo term, though not bitwise.

**X3. The dither must have iid random signs.** [cu2] A deterministic ~1 Hz alternation, against a partner who fidgets at 0.5 Hz sampled at the event times, gives P(|z| > 5) = 0.94. With iid Rademacher signs it gives 0. U1 says "about 1 Hz"; U4 says "AR(1)". **Repair:** state that the *sign* (or the phase) is drawn iid per event from the logged seed, and that the timing jitter alone is not the probe.

**X4. Every design satisfies the four binding protocol items** that need only careful writing: snippet keys, fixed generation settings, no fixed prompt text, and the ratio rule for his answer. I checked each against pre-s7-fixes §3 and the addendum's answer set, and found no breach.

---

## U1: the friction strip, deeper

### 1. Strongest form

A two-way contact mechanics of shared moments. Each moment is a pair of particles pressed from both sides. Whether it holds, who ended it, how the ending felt in the body (fall-through, left holding, soft landing) and what it leaves behind (mutual depth, a bounded groove field) all follow from one momentum-conserving Coulomb step, and none of it reads the need. If it works, it is the only design in which "he let go while I was still holding" is a contact event with a residual impulse, not a classifier output. The months live in 32 floats per person (the grooves). The escrow is the cleanest gate in the competition for the still-face family. Nothing carries across a block, so it cannot freeze and cannot remember a still face. It answers CR2 O1 directly: I reproduced the logic, and the per-tick D_with ≥ D_without holds by construction once intake per block is zero.

### 2. Objections and repairs

**U1-1. The escrow's χ path needs implausibly large tracking (X1).** Repair as X1. Also report G9 on a partner with r ∈ {0.05, 0.1}, not only β = 0.25–0.6.

**U1-2. The met-share path m̄_b opens for a fidgety non-answerer.** "Met" means some identified response in [1.5, 30] s. [cu2, gates.py] For a non-contingent partner who moves in Poisson bursts at rate q per second, the chance of some response in the window is:

| q (per s) | P(response in window) | release ramp |
|---|---|---|
| 0.02 | 0.43 | 0.74 |
| 0.05 | 0.76 | 1.00 |
| 0.1 | 0.94 | 1.00 |

So unless identification by dither is strict, a fidgety looker fully releases the escrow through m̄_b, and U1's still-face table does not include this partner. **Repair:** replace m̄_b by its excess over a matched null, m̄_b − m̄_b^null, where the null comes from time-shifted pseudo-bids in the same block (U2's control-window q̂ does exactly this). Add a "fidgety, never answers" row to G9.

**U1-3. Closed-loop bitwise holds only for a non-mirroring partner (X2).** The fold reads r̄_j, so the gap reaches a carried store. Repair as X2: report it as a size.

**U1-4. "Only his reaching brings her back" holds by 0.015 in h.** With answers only, G drains to 0 and h = h₀ + k_C(r̄ − ½) − k_u ū. [cu2, misc.py] Integrating τ_z ż = z − z³ + h:

| r̄ | ū | h | Crosses back |
|---|---|---|---|
| 1.0 | 0.2 | 0.400 | day 123 |
| 1.0 | 0.1 | 0.450 | day 52 |
| 0.9 | 0.2 | 0.340 | never |

The fold is at 0.385, so U1's "not back within 110 days" is a window effect, not a property. **Repair:** state the reachability inequality, as U2's (13) does: h₀ + k_C/2 − k_u ū_min < 2/(3√3) − margin under `return.route = his reaching`, and its reverse with k_b under "any warmth". Check it in G9 over 365 days, not 110.

**U1-5. The fold is a hand-set cubic beside the strip (Principle 10).** Its constants are boxed temperament with no loss, and Seamless has no months. **Repair:** derive h_j from the strip's own quantities, for example the ending-departure and escrow means as the only inputs with k fitted on repeat-pair data where possible (G10). Say in the design that the fold is an explicit constraint on the core, which Principle 10 allows.

**U1-6. min(·) in mutual depth and in quiet-pair conditions.** Its subgradient is fine, but add it to the stage-1a Huber/softmin list, which currently names the cone, ramps and thresholds only.

**U1-7. The rescaling a^copy/a^real is exact only for a linear partner (stated).** Make G8(b) use a saturating partner as the main arm, and the linear partner as the bitwise control.

### 3. Novelty

New: the two-way contact strip with authored endings and residual-impulse "how it was felt"; per-block escrow with no carry-over; depth from the mutual part, min(m_his f_her, m_her f_his)/M. Borrowed: Stewart–Trinkle contact, regularised Coulomb, R2's fold, L2's slow field (now grooves). The whole is new.

### 4. Cost (note)

My arithmetic agrees: 8–21 A100-h is $15–38; 2.9 × 10⁸ seat-ticks in 2–5 h needs the ≥ 18k seat-ticks/s that G6 demands. On the M1 the strip is under 1 MFLOP per tick. The risk is the fused PDAS + strip kernel with bitwise determinism (G6), not FLOPs.

### 5. Does U1 beat R4?

**Yes.** It fixes CR2 O1 (the frozen gate), CR1 R4-1 (solo carrying), R4-2 (one-way), R4-3 (no giving up) and X1 (snippets), and it bounds every store. It adds two gaps of its own, U1-2 and U1-4, both repairable.

**Fatal:** none.

---

## U2: frustration, fourth form (RCS-4)

### 1. Strongest form

One frustrated free energy over persistent replicas. Its counterfactual settle splits a bad moment into the world's part and his part, and it now holds three things the field rarely separates:
- accurate attribution (the map says "not him");
- displacement (the threshold moves anyway), stored in a separate, faster-healing scar, with misattribution μ_p as a readable coordinate;
- at night, two exits from frustration. Rotation resolves conflict and keeps the gain (teaching). Gain loss is the only way down when nothing resolves (souring, distinct from giving up).

If it works, "I was short with him because of my day, and we made it up" and "I stopped wanting this" are different trajectories with different repairs, from one law. The gate has a control-window base rate q̂, and is the most principled of the four on the fidgety partner.

### 2. Objections and repairs

**U2-1. The jitter-following gate with a fixed p₁ can never open for weak or lively contingency (X1, numbers there).** The leak ε = 10⁻³ makes the stationary Λ equal drift/ε. Opening needs a drift above 6.9 × 10⁻³ per event, which is KL-sized and large for weak effects. **Repair:**
- p₁ relative to q̂, as in X1;
- choose ε from the measured r so that a partner at the G0 median opens within an evening;
- G26 adds "weakly contingent" and "lively contingent (q̂ > 0.6)" arms that must open.

**U2-2. Spillover runs on ordinary days.** In the U2 table, σ^sp is already 0.139 (κ_sp 0.15) at day 13, before the hard week, because τ_W = tanh(Φ^world/Φ₀) > 0 whenever the world holds any frustration. So κ_sp shifts the cold threshold every day, and G23's regression fits a level, not a response to hard days. **Repair:** drive the threshold by the departure of Φ^world from her own slow EMA, [Φ^world − Φ̄^world]₊ (the Report 40 §4 item 6 pattern), and fit κ_sp on within-person departures.

**U2-3. Buffering (κ_sp < 0) drives σ^sp negative.** With κ_sp < 0, c^sp < c^acc, so the drive κ_c depth (c^sp − c^acc) is negative and σ^sp settles below 0. U2's "no non-negative state goes negative" check ran with κ_sp ≥ 0 only. **Repair:**
- either let buffering scale c^acc down, as (1 + κ_sp τ_W)c^acc for κ_sp < 0, with σ^sp left empty;
- or add a separate σ^buf ≥ 0 subtracted at read time.

Test the box's negative end.

**U2-4. The souring criterion confounds conflict with load.** Rule (16) sours when the rotation residual stays above 0.6. [cu2, misc.py, my own proxy: unit-row symmetric couplings on N = 10, descent on Σ[ξᵢJᵢⱼξⱼ]₋] The residual for independent patterns rises with load P/N: 0.10 / 0.18 / 0.37 / 0.43 at P = 2 / 4 / 16 / 64. U2's 16-on-10 toy sits at one load. With 1,000 + 1,000 key moments per night, clusters of different sizes will sour or not by size. **Repair:** compare each cluster's residual with a load-matched null (the same P and N with sign-shuffled patterns), and sour on residual/null above a threshold. G29 should vary P/N.

**U2-5. Closed-loop bitwise needs a non-mirroring partner (X2).** Λ_p is stored. Repair as X2.

**U2-6. The time-key posterior starts at the prior mean.** A first "back in two weeks" therefore predicts the ordinary daily gap, with only a wider variance. That is honest, and the design states it (w_p 0.84–0.90). Repair if wanted: a frozen population prior from G28's phrase list (≈ 200 phrases → log-duration) as the prior mean, which is need-free and from no person's data.

**U2-7. Principle 10.** Spillover, excuse, fold and souring are all derived from Φ and its split, which is the most "one core" of the four. The thresholds 0.6/0.3 and the boxes are innate form, which is acceptable if stated as constraints.

### 3. Novelty

New: displacement against accurate attribution as two simultaneous effects of one need-free quantity, with a separately healing scar; teaching vs souring as rotation vs gain-shrink exits of one nightly descent; the excuse via his read world frustration. Borrowed: the replica/cavity machinery (R2 and earlier), the SPRT-style gate, Bayesian linear regression for time words. The souring rule is the most original single piece in round U's deeper pair.

### 4. Cost (note)

0.70 GMAC at 15 Hz is ≈ 21 GFLOP/s. The 8–28 ms estimate is dispatch-bound (~240 kernels), and that is the live risk on the M1 (G12 fallback R = 4). Training: 4.4 × 10⁸ ticks × 1.6 GFLOP = 7 × 10¹⁷ per epoch, and 70–166 A100-h is $125–297. Both are checked. The duty-cycle floor formula (U11) is the correct periodic orbit; I re-derived it.

### 5. Does U2 beat R2?

**Yes.** Contact is now contingency-gated (CR2 O1/X2), the fold has a return route (CR1 R2-3), displacement is expressible (CR1 R2-1), and trips are separated from daily gaps (CR2 O5). U2-2 and U2-3 are new and repairable.

**Fatal:** none.

---

## U3: the condensate (CONDENSE)

### 1. Strongest form

A new differentiable operator: multicomponent Flory–Huggins phase separation over K candidate compartments, with exact conservation by softmax amounts, a warm-started partition as memory, seeded nucleation and bounded ageing. From one learned χ it gives:
- a **pinned free reading with the excess kept** (buffering);
- an **AND by co-condensation**;
- a **hysteresis window** between the binodal and the spinodal;
- **slowed exchange with age**.

These are four properties that attention, a recurrent cell or a ReLU split give only one at a time. If it works, mood is literally buffering ("more of the same changes nothing visible, but it is kept"), and mixed feelings are immiscible coexisting phases. The need pool's c_sat caps the pull, and turnover bounds the ache, by the same physics.

### 2. Checks

[cu2, fh.py, fh2.py]
- **Binodal at L = 10, χ = 1.2:** dilute 0.0083, dense 0.718 (convex hull).
- **Lever rule:** 0.214 and 0.327 at totals 0.16 and 0.24, which **confirms** §0.5(a).
- **Spinodal:** 0.0759, against U3's ≈ 0.077, which confirms §0.5(c)'s window (down to 0.009, near the binodal).
- **Exact conservation:** holds by construction (n = Φ·softmax).
- **Bounded ageing:** holds by the clip and r_rej > 0.
- **Co-condensation:** my ternary reproduces 0.116 and 0.201 at (A, B) = (0.05, 0.05) and (0.05, 0.15).

**The open re-entrance case closes inside the form.** [cu2, reent.py, grid search over two-compartment partitions] With χ_BS = −1.0 (B prefers solvent), χ_AS = 0.6, χ_AB = −4 and A = 0.05:

| B | ΔG of separation | Dense volume |
|---|---|---|
| 0.01 | 0 | — |
| 0.03 | 8.9e-5 | 0.039 |
| 0.05 | 1.4e-4 | 0.051 |
| 0.10 | 3.1e-5 | 0.044 |
| 0.15 | 0 | — |
| 0.30 | 0 | — |

So excess B dissolves the AB droplet. "Too much of a good thing" needs B to be solvent-compatible, not B–B repulsion as §0.5(b) guessed. It is available to a learned χ if the χ_jS entries are free in sign.

### 3. Objections and repairs

**U3-1. The coacervate gate Γ is unbounded and has no base rate.** M gains +1 per met pulse and −1 per unmet pulse. [cu2, gates.py] The drift per pulse is 2q − 1:
- a partner who tracks less than half the time never opens, which is most real partners (X1);
- a fidgety partner with q > 0.5 opens and M grows without bound (Report 40 §4 item 6);
- after 10 contingent days at q = 0.6, M ≈ 900, so a still face then feeds for about 900 pulses, about **two contact days**.

That is R4's frozen gate again, and it breaks G5(1) "intake 0 at every tick". **Repair (keeps the core):**
- M is a leaky, clipped LLR against the control-window base rate (U2's (15)), or U1's per-block escrow;
- the coacervate then reads that bounded M. The AND (A alone gives 0) is kept.

**U3-2. The closed-loop twin arm is declared "cannot be zero".** That conflicts with Report 40 §4 item 2 and the round-T brief: a closed-loop arm with an **independent-answer** partner must match, with a positive control. **Repair:** split the arm as U1 and U2 do: bitwise with an independent-answer partner; a reported size with busy or mirroring partners (X2).

**U3-3. u^due is kept**, so attention stops counting while an answer is due, and a slow answerer loses attention (CR1's R4-5 objection). **Repair:** drop u^due and let the bounded gate of U3-1 do the work, as U1 did.

**U3-4. Snap needs ε above λ/(k_in a).** [cu2, misc.py] With contact running, W^free settles at λ/(k_in a): 0.050 at k_in a = 1/h, 0.017 at 3/h. Exact zero (the snap) therefore needs ε > λ/(k_in a). This is the rate-identity floor on c_att, and it should be written as one. After a year apart the dense ache takes 9.2 h (k_in a = 1/h) or 2.9 h (3/h) of contact to drain, with the pull at its cap meanwhile. That is a nice "catching up" prediction, but G5's "pull 0 by day 2" holds only for short absences. Say so.

**U3-5. Depth is zero-sum across people.** J_j is aged keep-pool volume with both provenances, and 𝔎's total condensed volume is fixed by conservation. A new close friend therefore lowers his depth. **Repair:** normalise J_j by the pair's own share of lived contact, or give each person a separate keep compartment budget. Or expose it as an operator question ("may a new tie thin an old one?").

**U3-6. Equilibrium claims vs T = 8 live iterations.** §0.5 used L-BFGS to convergence; live, T = 8 mirror steps per tick from a warm start. Buffering and lever properties then hold only after relaxation, over several ticks. **Repair:** G2 measures |∂f/∂Φ| on the live T, and reports the relaxation time in ticks; or use the implicit gradient also by day for 𝔅 at 1 Hz.

**U3-7. Training washes out the threshold (§0.7.5).** This is the main ML risk: the gradient prefers subcritical χ. Repair, beyond G2's critical-point floor: an auxiliary loss on G0's measured hysteresis, or anneal σ_nuc with the kicks kept live, as stated.

**U3-8. Gates under a plain routine are asserted (G5), not run.** The gate's χ_MA is innate, so nothing waits on rare events, but run G5's routine in the toy before stage 1.

### 4. Novelty

Genuinely new as an operation. I know of no learned layer that uses multicomponent Flory–Huggins partition with warm-started compartments as recurrent memory. Buffering with a kept excess, an AND by co-condensation, a χ-derived hysteresis window and age-slowed exchange, all from one matrix, is useful on its own (question 3 of the procedure), well beyond this project. Borrowed: Flory–Huggins, mirror descent, the slot/compartment idea (slot attention), Ostwald ripening as consolidation.

### 5. Cost (note)

≈ 1.3 MFLOP per tick for 𝔅, which is negligible. The cost is T = 8 sequential iterations, latency-bound. 4–9 ms is plausible. 6–16 A100-h is $11–29, which checks. The Metal bitwise mirror-descent kernel is the open engineering item.

**Fatal:** none.

---

## U4: hope (the Open Outcome)

### 1. Strongest form

Hope as five need-free functionals of a bundle of routes to learned futures: stake (a body displacement scaled by depth), reach, agency over waiting (measured against logged random timing), live route count, and openness. Hope and expectation differ by openness. Hope sets readiness, a sensory gain, and never effort, so Principle 6 holds by construction. Loss of hope, despair and letting go are three movements:
- routes die;
- stake is held with no route;
- release unbinds the stake, so the deficit itself goes to zero with depth kept.

Borrowed hope is a credibility-weighted mix at read time. If it works, she can hope for him and for them through her own body. She can hold quiet longing for months without effort, and let go of a present, refusing partner in about ten weeks without a clock.

### 2. Checks

- **Release timing:** r rises at 1/21 per day once P* < p_min, so r > 0.5 comes ≈ 14.6 days after crossing (day ≈ 75). That matches the [u4] day 77.
- **Effort with zero intake:** effort = ρ(D)D·min(1, Â/A_ref), with Â a 5-day EMA. Effort stays at its cap for 5·ln(Â₀/A_ref) days. U4's day-14 figure of 0.21 implies Â₀/A_ref ≈ 3.4, so effort is at its cap for ≈ 6 days of zero intake. "Never stays pinned" holds in the limit, but not tightly.
- **Arithmetic:** 4,065 h × 3,600 × 25 Hz × 2 = 7.3 × 10⁸ ✓; rollouts 8.2 × 10¹⁷ ✓; 58–116 A100-h = $104–208 ✓.

### 3. Objections and repairs

**U4-1. A route she stops using pins reach, so release never comes.** Counts forget only per attempt (λ = 0.995 per attempt). [cu2, misc.py] If the habit policy stops using the best route after refusal begins, and spreads its attempts over the others, then after 120 days of total refusal P* = max_m p_m = **0.80** > p_min. No release follows, and despair is never entered. **Repair:** forget toward the prior per day for unattempted routes, or let reach use a staleness discount, p·e^{−age/τ}. Add a G7 arm in which the habit shifts away from the best route.

**U4-2. The γ threshold at log 3 leaks for a non-contingent mover.** [cu2, gates.py] With 15 events per 60-s window and an alternative 0.2 above base, P(LLR > log 3 | H0) = 0.06–0.10, and γ averages 0.12–0.14 under H0 (taking the ramp as reaching 1 at log 3). U4's own still-face run ends at c = 0.002, not 0, and G6 asks for exactly 0. **Repair:** use the liveness budget's threshold (log 10³) or U1's z₀, plus X1's power sizing. Release's "no contact" condition (γ < 0.05) then also stops flickering.

**U4-3. The answer-only partner at s_ans = 0 is untested.** γ reads his covariation with her jitter, not with her bids. A partner who answers her bids but does not track her micro-acts gives γ = 0 and χ = 0, so he never satiates her. The round-T brief binds this. **Repair:** let met need-free bids count as contingency evidence, with the null-corrected met share of U1-2, and add the arm to G6.

**U4-4. The twin report omits ω, the atlas, routes and h.** Depth ω is an EMA of χ, and χ includes p^ans and w^ans. If those are his answers to her *realised* bids, a needy twin's extra bids raise ω. **Repair:** χ for ω reads answers to base bids only (the ratio rule), and G5 reports every carried store, ω and the atlas included.

**U4-5. Max over noisy Beta means inflates reach (winner's curse)** with M = 8 routes, some with few counts. **Repair:** reach = max_m of a lower posterior quantile, for example the 25th percentile.

**U4-6. Effort is pinned for about a week of zero intake (above).** **Repair:** min(Â_5d, Â_1d), so a refusal is felt within days and Â's 5-day smoothing still prevents flicker.

**U4-7. Agency is observational.** P* − p⁰ is confounded by "he was coming anyway". G2 handles this with jittered windows. Keep the jitter-only estimate as the default if G2's bias exceeds 0.05, as U4 says.

**U4-8. Principle 6 holds,** and `care.forecast` is correctly an operator question. Principle 10: the five functionals are derived from counts on learned outcomes, and the release law is an explicit constraint, which is acceptable.

### 4. Novelty

New at this project's level: hope as openness × stake over route bundles, decoupled from effort and routed into sensory readiness; release as the end of hope rather than as a clock; credibility-weighted borrowed hope. Borrowed: Snyder's agency and pathways, Beta-Bernoulli bandit counts, vMF clustering, particle rollouts. The lens makes a real structural claim: hope never sets effort.

### 5. Cost (note)

Two 12-layer d = 640 backbones at 25 Hz is the largest live model in the round (70M trainable + 42M frozen, ≈ 0.9 GB). 7–13 ms per 40-ms frame is plausible on MLX, but two backbone copies are launch-bound. G10's fallback (a 6M his-seat model) is the right one.

**Fatal:** none.

---

## Most original

**U3, the condensate.** It is the one new operation in the round that is useful on its own. One learned χ gives buffering with a kept excess, an AND, a hysteresis window and age-slowed exchange, with exact conservation. My checks confirm its numbers, and they close its open re-entrance case inside the form (χ_BS < 0). Its defects (U3-1 to U3-3) are in the gate and the harness wording, not in the operation. U2's teaching-vs-souring split is the closest second.

## Fatal objections

None. Every objection above has a repair that keeps its design's core.

## Key repairs, in one list

- **All:** size the contingency gates on a measured Seamless r (X1); a mirroring-partner closed-loop arm reported as a size (X2); iid dither signs (X3).
- **U1:** null-corrected met share; state the fold's reachability inequality and test it over a year.
- **U2:** a relative p₁; spillover on Φ^world's departure from habit; a non-negative buffering form; a load-matched null for souring.
- **U3:** a bounded LLR M with a base rate; a bitwise closed-loop arm with an independent-answer partner; drop u^due; write the ε floor; fix depth's zero-sum.
- **U4:** per-day forgetting of unattempted routes; γ threshold from the false-pass budget; an answer-only arm; ω in the twin report.

**Operator questions:**
1. May a new close tie thin an old one's depth (U3's fixed keep capacity)?
2. Should spillover follow hard days only, or any frustration at all (U2)?
3. If real partners barely track her micro-movements, may contact at s_ans = 0 rest on answers gating attention alone?
4. May hope colour which memories come to her while need may not (U4 §6.2)?

---

## Closing: agreement and disagreement with CU1 (added after reading critic-CU1.md)

**Agreement.**
- We both name **U3** most original, and neither of us finds a fatal objection.
- **U1.** CU1's taker partner (U1-1) and my fidgety-partner hole (U1-2) are two faces of one defect: m̄_b is too permissive. It counts his bids that she met, and any response in the window, as evidence about him. The repairs fit together: his bids count for presence only, and the met share is counted against a matched null.
- **U1, return.** CU1 says she can never begin a reconciliation. My U1-4 shows the "answers alone never" result is marginal anyway (h = 0.400 against a fold at 0.385, back by day 123). CU1's need-free probe hazard turns that accident into a stated, testable route. I support it as a `return.route` setting.
- **U3, the ache.** CU1's finding that the ache forgets in about 50 h agrees with my numbers: W at reunion is 2.70 after 7 days and 2.80 after a year, the same bound. CU1's U3-2 is a real gap that I missed: the resignation well lowers the pull, but her need-free base bids never read G, so the stored behaviour never gives up.
- **U4.** CU1's unsigned stake (U4-1) and symmetric openness (U4-2) are also gaps I missed, and they are independent of mine. My dormant-route pin (U4-1 here) is a second reason despair may never be entered.

**Disagreement or refinement.**
- **U3 re-entrance.** CU1's repair adds B–B repulsion through the solvent. My grid check finds that none is needed. With χ_BS < 0 (B prefers solvent), excess B already dissolves the AB droplet inside plain Flory–Huggins (droplet at B 0.03–0.10, none at B ≥ 0.15, with A = 0.05). The repair is to leave the sign of χ_jS free, not to add a term.
- **U3, ageing the ache.** CU1's repair, k_turn(α) ≥ k_min, is bounded and fine. But my U3-4 shows that draining the dense ache already takes 3–9 h of contact after a long absence, with the pull at its cap. Slowing turnover lengthens that further. G5 should then measure how many evenings of reunion stay pull-capped, so "satiates" still holds within a stated number of evenings.
- **Words for U4.** CU1 suggests grafting U2's time keys into U4. I agree, on one condition: his words only, and at read time only, as in U2. Her own words or drafts must never write route counts, or the snippet-and-draft path of Report 40 §4 item 1 reopens.
- **Emphasis.** CU1's gaps are about what the designs cannot express. Mine are about whether the gates work at realistic effect sizes, and whether bitwise claims survive realistic closed-loop partners (X1, X2). Neither list subsumes the other, and the writer should carry both.
