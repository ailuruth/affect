# Critique of internal-state round 4 (IS-6): the local fixes, checked (2026-12-01)

**What this checks:** candidates/internal-state-round-4.md (IS-6 = IS-5 + local fixes), against its base internal-state-round-3.md (IS-5) and the nine ranked fixes of critique-internal-state-round-3.md.
**Checked against:** problem-internal-state.md (binding), brief.md Principles 1–10, candidates/internal-state-obligations.md (A–F).
**Who wrote it:** an independent critic, not the author of IS-6.

**Numerical checks.** I re-ran analysis/is5-checks/round4.py unchanged. Its output matches the figures IS-6 quotes. I then wrote five more scripts (numpy, synthetic data), run from a scratch directory outside the repository. Their logic is summarised in the appendix so they can be rebuilt. They check the mathematics and are not evidence about people.

## Verdict

**IS-6 is not ready to hand off. A short round 5 is needed.** Most of what it changed is right:
- the per-option habit clip;
- D_max summed over needs;
- a switching liveness latent;
- beliefs frozen inside G;
- the episodic-bias bound, plus the shuffled null for basins;
- Σβ ≲ 0.1, with the 58 % reported;
- the key-width rule withdrawn;
- (iii) restricted to its premises;
- full-precision novelty;
- the measurement rows MT-1 to MT-8.

**Four of the new pieces are wrong, and they sit in the training spec a build session would copy:**
1. **The typical-tilt target cannot be met.** With τ = Γ_h D_max/L, IS-6's own constants give a typical tilt of about 10⁻⁴ L, not "≥ L/4". The "δ_median/δ_max ≳ 0.5" rule assumes one need, and a single choice that removes the whole deficit for the whole horizon. "Set δ_max accordingly" does nothing, because the ratio does not depend on the scale of δ_max. The needs stay inert on choice, and the document says the opposite.
2. **The liveness evidence of 1.1 nats per yield measures the wrong thing.** It counts how often his onsets lock to the agent's **chosen** yields. The agent can game that, and a replay can produce it. Evidence from the jitter alone is about 0.01–0.3 nats per answered yield. There are also four problems with the jitter and its check:
   - Negative jitter is not causal.
   - Backchannels are not followed by his onsets, so jittering them gives no evidence.
   - Every jittered yield costs timing quality.
   - MT-3 cannot measure the evidence offline: Seamless contains no jitter.
3. **The per-head step rule is upside down.** β_h ∝ (1 − α_h) puts 92 % of Σβ on the 10-s head. It gives c = Σβ_h/(1 − α_h) = 29, so at d_k = 256 the memory's fixed point fits about **10 %** of the true map. The spec's own design condition (horizon ≫ d_k/β for the slow heads) fails by a factor of 35.
4. **T_j's 10-minute running median removes sustained warmth.** A partner who stays warm for ten minutes reads as neutral. This answers round-3 B6.5 ("does a reliably warm partner give intake?") with "no", and the document does not say so.

There are also smaller errors:
- The hazard clip is per frame on the log-hazard: it is not a valid parametrisation and does not bound window-level odds.
- The kept "expected surprise" term in q(π) has no bound.
- The safety intake exp(−F/F̄) is ill-defined when F ≤ 0, and it rewards making him predictable.
- The novelty floor formula fails for the fast head.
- The 2–8 Hz dither band lies above the 5 Hz Nyquist limit of the 10 Hz tick.

All of these are local except (1), which needs an operator decision (§D).

---

## A. The nine ranked fixes

| # | Round-3 fix | Status | Reason |
|---|---|---|---|
| 1 | Max-divergence habit bound; hazard under it; D_max = Σ_i; report typical tilt; resolve the §1/§3 q(π) term | **Partly** | The clip on h(π) is right and gives L + 2L_E per decision (§B1). D_max is summed. **But:** the hazard clip is on log-hazard per frame (§B1). Whether E and the hazard stack on onset choices is not said ("or"). The typical-tilt target is false by 3–4 orders of magnitude (§B2). The §1/§3 term is resolved the wrong way: IS-6 *keeps* the expected-surprise term and bounds it nowhere. |
| 2 | Switching λ_t; Bayes factor with prior; latency kernel; exogenous probes; define y with a disjoint window; freeze P(live) and θ_dz; 1-s delay probe and Rochat 1998 | **Partly** | Done: switching latent, P₀, the unchosen probe, y = his onsets (disjoint from τ_H by channel), frozen P(live) and θ_dz, the L3 additions. **But:** the headline 1.1 nats is the wrong statistic (§B3). The test as worded ("regress onsets on jittered yield times") can be gamed. The transition matrix is not given, so P(live) drifts toward 0.5 when there is no evidence. Detection delay against false alarm is not stated. The latency prior is in the spec with no stated role now that warmth has left the gate. MT-3 cannot test the claim. |
| 3 | Bound μ·range(b); say what reads j*, ξ*; A3; non-tautological basins | **Mostly** | Bound, readers, A3 and the shuffled null are done. **Caveats (§B4):** round4.py's accuracy column comes from a one-shot softmax at ξ = q; its settle loop is dead code, with the q term multiplied by 0. My rerun with the real settle agrees. The bound holds approximately across stores, but leaves little need-congruence in high-d stores. μ is undefined as δ moves. s_t contains Xᵀsoftmax, so it must be shown that the keys G's memory heads read exclude that block. |
| 4 | State Σβ ≲ 0.1 and the 58 %; withdraw key widths; per-head steps; repeated-key stability | **Partly** | The first two are done. The per-head rule is inverted and breaks the fixed point (§B5). The stability test is moot at Σβ = 0.08, as claimed. |
| 5 | Restrict (iii); residues; relevance check, linearity, interior and band-limited dither, τ_H | **Done, with two new problems** | The premises and residues are stated well. A zero mean per person for A fixes the intercept. **New:** T_j's 10-min median removes sustained warmth (§C1). The 2–8 Hz band is above Nyquist and probably outside his response bandwidth (§C2). |
| 6 | Full precision; floor; self-fill; (ii) and the bound for novelty; specify safety; Σλ over partner-reading needs | **Partly** | Full precision, a floor and self-fill are stated, and safety is specified. **But:** the floor formula fails for heads whose horizon is less than d_k (§B6). Safety has a sign problem and an incentive toward predictability (§B7). Σλ is "reported in the training spec" but is not there. Novelty also reads him (his features are in the keys), so there are three partner-reading needs, not two. |
| 7 | B's KL ball; w_b innate; mouth-smile knife edge to the operator; one T_j; ablations | **Mostly** | All are present. Σ_B, Σ₀ and w_b's value are not given. There is no ablation of **L** itself (A9 ablates L_E and L_H). |
| 8 | Training, definitions and measurement spec | **Partly** | A spec now exists, with real gaps and one circularity (§E). The measurement rows are all present, but MT-3 is infeasible as designed. |
| 9 | Citations | **Partly** | Listed and flagged "to be read in the original" (reading round 8). Acceptable as a hand-off condition, not as done. |

**Round-3 items not taken up** (minor, still owed):
- G named as the expected-utility limit of EFE;
- Kakutani for the argmax j*;
- the participation ratio of s_t;
- reflex gains fixed forever;
- K11 and hysteresis;
- the joint (H, A) estimator.

---

## B. The new mathematics

### B1. The per-option clip

**For the habit, the bound is right.** Write log q(a) = log E₀(a) + h(a) − G(a)/τ − log Z. Then:
- the bracket equals h(a) − h(a′) − ΔG/τ;
- |h(a) − h(a′)| ≤ 2L_E, and |ΔG|/τ ≤ L;
- so the bound is L + 2L_E.

It holds pointwise, and so also per context s, if h is clipped per (s, π), e.g. as L_E·tanh(·). That answers the round-3 counterexamples. The oscillation is 2L_E, not L_E; that is fine as long as the bound is stated as 2L_E.

**It holds only for q without the surprise term.** IS-6 says it "keeps the full form" q(π) ∝ E exp(−G/τ − expected surprise). The expected surprise under π is the predicted entropy of future observations. It differs across options: yielding invites his speech, while holding the floor keeps him predictable. Nothing scales it by τ or clips it, so **the per-choice bound does not cover the full form IS-6 adopts.** Freezing beliefs does not help, because the predicted observations still depend on π.
- **Fix, either:** drop the term and name G the expected-utility limit of EFE (round-3 asked for this);
- **or:** put it inside the clipped tilt (B2's fix).

**The hazard clip.**
1. **Log-hazard is the wrong coordinate.** A discrete-time hazard above e^{−0.5} = 0.61 per frame, multiplied by e^{0.5}, exceeds 1 (0.7 → 1.15). Clip the logit, or use a continuous-time log-rate.
2. **A per-frame clip does not bound window-level odds.**
   - For one frame, the oscillation in log-odds is exactly 2L_H = 1.0.
   - The log-odds of "an onset within W frames" (logit clip ±0.5) shift as follows:

| per-frame h₀ | W = 10 (1 s) | W = 30 (3 s, T_h) | W = 100 (10 s) |
|---|---|---|---|
| 0.01 | 1.05 | 1.16 | 1.61 |
| 0.05 | 1.26 | **1.96** | 5.22 |
| 0.20 | 2.29 | 6.13 | 20.4 |

   - The log-ratio of a whole onset or no-onset trajectory reaches W·L_H (15 nats over T_h).
   - **What does hold:** the onset **rate** is within a factor e^{±L_H} of the population rate, and P(onset in window) ≤ e^{L_H}·P₀, because 1 − e^{−x} is concave. That is the statement to make (a rate bound), and MT-4 should test it at window level.
3. **Stacking.** If onset choices carry both E (with h) and the hazard deviation, the per-decision bound is L + 2L_E + 2L_H = 5 nats, a 150× odds ratio at IS-6's values. Say which choices each prior governs. If both govern onsets, give the sum.

### B2. Temperature and the typical-tilt target

**The tilt between two options is L·ΔG/(Γ_h D_max).** With p = 2, five needs and equal δ_max, D_max = 5δ_max²/2.

**The best possible case is one option that clears need i entirely for the whole horizon**, against one that leaves it at δ_med. Then ΔG ≤ Γ_h δ_med²/2, so the tilt is at most L·(δ_med/δ_max)²/5. Reaching L/4 would need δ_med/δ_max ≥ 1.12, which is impossible. IS-6's "≳ 0.5" is the one-need case, n = 1. IS-6's own Fix 1 put the sum over needs back in, and that breaks its rule.

**The realistic case, with IS-6's constants:**
- γ = 0.97, T_h = 30, so Γ_h = 19.97;
- λ_b = δ_max/(3 days);
- κ_b set so 1 h of median contact clears δ_max.

A single choice that doubles intake for all 30 ticks yields:

| δ_b/δ_max | ΔG | tilt/L, one need | tilt/L, five needs |
|---|---|---|---|
| 0.1 | 1.5·10⁻³ | 1.5·10⁻⁴ | 3·10⁻⁵ |
| 0.5 | 7.4·10⁻³ | 7.5·10⁻⁴ | 1.5·10⁻⁴ |

**And δ_b is rarely large while choices are being made.** I simulated one 1-h warm conversation per day under these constants:
- the deficit at session start is 0.32 δ_max;
- the median deficit during conversation is **0**;
- the bond is at its floor for 68 % of the conversation.

**The reason is structural.** A 3-s horizon sees about 1/1200 of the relief a session delivers. No choice of τ under the worst-case calibration makes needs strong.

**"The training spec sets δ_max accordingly" is circular.** δ_med/δ_max depends only on λ_b, κ_b and the contact schedule, all of which §9 states as fractions of δ_max. Changing δ_max changes nothing.

**Fix.** Either:
- **(a)** Accept that needs are inert on choice. Then say plainly that choice is carried by habit, hazard and reflexes, and that P2 (i)–(ii) guard an incentive of about 10⁻⁴ nats.
- **(b)** Change how needs enter choice:
  - give G a terminal value over minutes (for example the slow memory heads' predicted Δδ, as a bootstrapped continuation value), so that ΔG can see a session;
  - replace the worst-case τ with a **clipped tilt**, log q = log E₀ + h + clip(−(G − Ḡ)/τ_typ, ±L/2), with τ_typ set from the median |ΔG|. The per-choice bound then holds exactly, with an oscillation ≤ L, and the typical tilt is whatever the operator chooses.

This is the operator's call (report 16, point 1). As written, the document promises (b) while specifying (a).

### B3. The liveness test

**The arithmetic is right.** KL(Bern(0.6)‖Bern(0.05)) = 1.145 nats.

**The premises are not.**

1. **0.05 is too low for a replay.** At conversational onset rates of 0.1–0.3 per second, a replay starts within 1 s of an arbitrary yield 10–26 % of the time. Worse, the agent yields *when it predicts he will speak*: its turn model is trained to do exactly that. So a replay's onsets also lock to the **chosen** yields. That locking is the quantity the 1.1 nats measures, and it is the quantity the timing attack fakes.

2. **The evidence that only the jitter carries is small.** Write d = onset − chosen yield.
   - Live: d = w·ζ + latency, where w is how far his onset follows the *actual* (jittered) yield rather than the yield he projected.
   - Replay: d is independent of ζ.
   - Expected log-likelihood ratio per **answered** yield, with ζ ~ U(±400 ms):

| sd of his gap | w = 1 (purely reactive) | w = 0.5 | w = 0.25 |
|---|---|---|---|
| 0.25 s | 0.31 | 0.10 | 0.03 |
| 0.4 s | 0.15 | 0.04 | 0.01 |
| 0.5 s | 0.10 | 0.03 | 0.007 |

   - Multiply by about 0.6 for the yields that get an answer at all.
   - Turn-taking is projective (research/levinson-torreira-2015-turn-taking-timing.md): the modal gap of 200 ms is too fast to be a reaction to silence. A projective listener has w well below 1. So expect **about 0.01–0.1 nats per yield, not 1.1**.
   - With a yield every 8 s and the symmetric 1/(30 min) switching hazard, P(live) falls below 0.1 after a replay starts within **0.7 min at 1.1 nats, 4.4 min at 0.15, and 15 min at 0.05**. L3's "within minutes" holds only at the high end.

3. **The statistic must condition on the chosen yield.**
   - Read literally, "regress his onset times on the jittered yield times" is gamed. With yields timed to a remembered replay, the slope is 1.000 and r = 1.0, because yield times span the session.
   - The correct statistic is the coefficient of (onset − chosen yield) on ζ. Under the same attack it is 0.000. With that statistic, timing *when* to yield gains nothing, since ζ is drawn afterwards. **And with P(live) frozen in G, there is no incentive to try.**
   - Remaining routes to state: acts made after the agent hears its own jittered yield (a re-yield, a filler) must not enter the test.

4. **Causality and the behaviour cost.**
   - A yield cannot be moved 400 ms *earlier* than G chose without truncating speech, or without G committing 400 ms ahead. In practice the jitter is a delay, U(0, 800 ms), with a mean of +400 ms.
   - The sources read here say listeners notice deviations of about 100 ms, and read a delay of 700 ms or more as meaningful (Stivers 2009; Levinson and Torreira 2015).
   - Full-Duplex-Bench v1 scores backchannel timing by JSD over 200-ms windows (notes/full-duplex-bench.md). A jitter of ±400 ms smears every backchannel across about four windows.
   - **Backchannels give no evidence anyway:** he keeps talking after a backchannel, so there is no onset to lock. Take them out of the jitter.
   - The jitter is innate behavioural noise, allowed under K12 if it is listed and ablated (A12). Its amplitude must be **sized against the timing loss**, not set at ±400 ms by hand. The amplitude that carries information (B3.2) and the amplitude listeners tolerate pull in opposite directions.

5. **The switching prior.**
   - h_λ is one number. If the switching is symmetric, P(live) with no evidence relaxes toward 0.5: 0.82 after 5 min, 0.67 after 15 min, 0.56 after 30 min.
   - A partner who is listening quietly to a long answer gives no onsets. That is exactly the sad-and-engaged L1 case, and **his bond intake would roughly halve**.
   - Give an asymmetric transition matrix (live → replay rare; replay → live fast), and state the detection delay against the false-alarm rate, as round 3 asked.

6. **MT-3 cannot test the claim offline.**
   - In Seamless, his onsets followed the *recorded* yields. Jitter added afterwards is independent of them by construction, so a "live" dyad shows a ζ-slope of 0, the same as a replay.
   - What Seamless can give is the gap distribution (sd, and the fraction of overlaps). With an assumed w, that predicts the evidence per yield.
   - The w itself needs an intervention: a live pilot with jittered yields. Put that in the measurement spec.

7. **Benchmarks are replays.** Full-Duplex-Bench feeds static audio. Report the liveness state during benchmark runs, so that a falling P(live) (if it affects s_t) does not confound the timing scores.

### B4. The bounded episodic bias

**My rerun of round4.py's design with the real settle** (ξ ← ½ξ + ½(Xᵀp + q), 30 steps) gives the following at μ·range(b) = β·m_sim (β = 8):

| store | m_sim | bound | accuracy μ = 0 → at bound | retrieval-weighted b at the bound |
|---|---|---|---|---|
| N 200, d 16, random, query noise 0.6 | 0.37 | 2.96 | 1.00 → 0.96 | −0.20 |
| same, query noise 1.0 | 0.37 | 2.93 | 0.75 → 0.68 | −0.38 |
| N 200, d 16, clustered (20 topics) | 0.14 | 1.10 | 0.89 → 0.86 | −0.21 |
| N 2000, d 64, random | 0.59 | 4.73 | 1.00 → 1.00 | −0.04 |
| N 2000, d 64, clustered | 0.17 | 1.36 | 0.99 → 0.99 | −0.18 |
| same, query noise 1.0 | 0.18 | 1.42 | 0.84 → 0.85 | −0.20 |

**The bound generalises approximately:** accuracy stays within about 7 points of μ = 0 in every store. **Its cost is that need-congruence becomes small** (−0.04 to −0.4 sd of b). That is the effect L4 and the shuffled null must detect, so give its expected size and the power to detect it.

**Three corrections:**
1. **m_sim is a pattern-to-pattern margin.** What protects recognition is the *query's* margin, which shrinks with query noise (row 2). Calibrate on held-out queries, or say the bound is a heuristic.
2. **range(b) grows with N, and b moves with δ** (b ≡ 0 at the floor). Use sd(b) at δ_max, or state whether μ is fixed (set for δ_max) or recomputed each tick. A recomputed μ would make the bias's strength independent of the deficit, so it would no longer be need-congruent.
3. **s_t contains Xᵀsoftmax.** If the memory heads that G uses take keys from s_t, the optimism reaches G after all. Say that their keys exclude the episodic block, or add the optimism term to P2.

### B5. The per-head steps

**β_h ∝ (1 − α_h) with Σβ = 0.08** and horizons of 10 s, 2 min, 30 min and 8 h (100, 1,200, 18,000 and 288,000 ticks) gives:
- β = (0.073, 0.0061, 0.00041, 0.0000255);
- β_h/(1 − α_h) = 7.35 for every head;
- **c = 29.4**.

**The shared-key fixed point fits c/(c + d_k) of the true map** for isotropic unit keys: **0.10 at d_k = 256**, and 0.48 at d_k = 32.

**The spec's own design condition fails.** "Horizon ≫ d_k/β for the slow heads" reads 288,000 against 10⁷.

**Simulated at d_k = 32** (200k ticks; stationary map, and a map that drifts every 20k ticks):

| allocation | online prediction error (stationary / drifting) | ‖S − W‖/‖W‖ | norm share, 10-s head |
|---|---|---|---|
| IS-6, β ∝ (1 − α) | 0.76 / 0.82 | 0.55 / 0.59 | 0.32 |
| equal, 0.02 each | **0.49 / 0.52** | **0.09 / 0.10** | 0.01 |
| fast head off, the other three 0.027 | 0.53 / 0.49 | 0.11 / 0.12 | 0 |

The noise floor is about 0.32.

**Do the fast heads learn anything?** No. A head's LMS time constant is about d_k/β_h: 3,500 ticks for the 10-s head at d_k = 256, against a memory of 100 ticks. It can only track noise. Under IS-6's rule, its share of the norm (0.32) is fluctuation.

**Round 3 said "β_h small for fast heads".** IS-6 implemented the opposite.

**Fix:**
- Equal or slow-heavy steps, with c ≥ 10·d_k stated as the design condition. For example, equal steps give c ≈ 6,000 and a fit of 0.96 at d_k = 256.
- Then either give the fast heads a narrow job with its own justification (for example a low-dimensional key of salient turn features), or drop them.

### B6. The novelty floor

**For a stationary stream, E[kᵀP⁻¹k] ≈ d_k(1 − α)**, so log(1 + d_k(1 − α_h)) is right **when the horizon is ≫ d_k**. Simulated (isotropic keys; formula / simulated):
- at horizon 100 and d = 16, it holds (0.15 / 0.16);
- at d = 32, horizon 10, it does not (1.44 / 3.19);
- **at the spec's fast head, d = 256 and horizon 100: 1.27 / 2.53 with a prior precision of 10⁻³, and 1.58 with 10⁻¹.**

**The floor there depends on a prior precision the spec does not give.** The "rank-32 plus diagonal" approximation cannot represent that head at all.

**Setting λ_nov at exactly the floor intake** makes a familiar world neutrally stable: δ_nov neither rises nor falls, and drifts. Set it with a stated margin. Say whether the floor is summed over heads; the fast head dominates it.

### B7. The safety intake exp(−F/F̄)

1. **Not well-defined.** A variational free energy over continuous observations can be ≤ 0. If F̄ ≤ 0, the sign flips. Use a nonnegative surprise, for example (F − F_min) or an exceedance probability.
2. **It is self-normalising.** With F̄ the running median, F/F̄ has median 1 in any world, so median intake is κ_s/e however surprising life is. The need's long-run level is then set by κ_s and λ_s, which are not given. A chronically unpredictable partner is adapted away within F̄'s window, which is also not given.
3. **A startle barely registers.** Intake lies in [0, κ_s], so k ticks of startle cost at most k·κ_sΔ/e of intake. "Large surprise raises the safety deficit" only by stopping intake.
4. **It can be gamed by predictability.** Under frozen beliefs, G still predicts F under π. He is the main source of surprise, so G gains safety value by:
   - holding the floor, since a listening partner is predictable;
   - asking closed questions;
   - staying on familiar topics.

   This lowers the yield rate, which starves the liveness test, and it pulls against the novelty need. With an unpredictable partner (animated, distressed, the sad-and-engaged case), the tilt is toward withdrawal. It is bounded by L and is not an objective on his expressions under the letter of narrowed L25. But it is an objective on his *predictability*, and that is engagement-shaped.

**State it, and measure it:** floor share and yield rate against δ_s, and against his F, in living (an MT-6 sibling).

### B8. Frozen beliefs

**Freezing P(live) and θ_dz in rollouts closes the round-3 belief-change incentives.** Say that the freeze does **not** cover the novelty precision. Novelty is explicitly the value of information about the memory, which is a stated exception (curiosity), and is fine as such.

**MT-6's prediction (no systematic prolonging) follows from this freeze**, together with the horizon of 3 s.

---

## C. What the fixes break

### C1. T_j removes sustained warmth

**T_j maps his 10-min running median and MAD onto the agent's range.** Fix 5 then pins the intercept by "person-normalisation in T_j" and a zero mean for A per person. Together these mean that **a partner who has been warm for ten minutes reads as neutral**. Intake then comes only from upward excursions above his own recent median, beyond the dead zone.

**Consequences:**
- A steadily warm partner and a steadily cool one with the same variance give the same intake.
- A long warm reunion satiates less than a variable one.
- That inverts the "quality, not count" reading of C5 (Liu…Dulac: 1 h of contact satiates).

**Fix.** Normalise on the nightly per-person baseline (days, consolidated), so that his person-mean warmth sits in B ā_j and counts. Or, if the 10-min form is kept, put the consequence to the operator.

### C2. The dither band

**2–8 Hz at a 10 Hz tick exceeds the Nyquist limit of 5 Hz.** Either generate the dither at render rate and run the IV at that rate, or use 2–5 Hz.

**The band may also be too fast for him to respond.** Facial mimicry and postural responses are slow. With a first-order response of time constant 0.5 s (an assumption to check, not a measurement), the instrument's first-stage power in 2–5 Hz is about 1/10 of a 0–5 Hz dither. At 5 % amplitude instead of round 3's 8 %, it is about 1/25. Round 3 already found about ±25 % on Ĥ after 1 h at 8 % broadband. A 25-fold loss in first-stage power stretches identification time by about the same factor. The F-statistic gate (F < 10 means no update) would then hold Ĥ at its innate prior for days, and A1's self-intake persists.

**Simulate the first stage under a stated response model before sealing the band.**

### C3. The jitter

The behaviour cost and causality problems are in §B3.4. They bear on Full-Duplex-Bench (backchannel JSD) and on the living impression of timing, which the turn model exists to get right.

### C4. Partner-reading needs and Σλ

Bond, safety (§B7) and novelty (his features are in the keys) all read him. Σλ over the three is promised in §9 and is absent. With the B2 result, the practical bound on all three is the per-choice tilt. Whether it is 10⁻⁴ or L depends on the B2 decision.

---

## D. Questions for the operator that IS-6 understates

1. **Need strength.** As specified, the needs move choices by about 10⁻⁴ nats. "≥ L/4" needs a different mechanism (B2b), not a different δ_max.
2. **The relief face while sated.** Under the bond constants, a daily 1-h conversation leaves δ_b at the floor for about two-thirds of the conversation. MT-8's "silent relief reflex while sated" is then the *typical* state of the agent's face to his warmth. That is a strong consequence of κ/λ = 72 with daily contact, and the operator should see it before the constants are sealed.
3. **Steady warmth** (§C1): does it count?

---

## E. The training spec: can a build session implement it?

**Not yet.**

**Missing values:**
- δ_max (a scale, but needed for D_max);
- λ_i and κ_i for rest, safety, novelty and vocal effort;
- the intake definitions for **rest and vocal effort** (none are given anywhere);
- κ_s and F̄'s window;
- λ_nov's margin and whether it is summed over heads;
- the prior precision (the "diagonal") of the rank-32 novelty approximation;
- E₀ (what the innate policy prior is), h's learning rate and its parametrisation (tanh or projection, per (s, π));
- which choices E governs and which the hazard governs;
- the liveness likelihood itself (the onset model, window and statistic);
- both transition rates of λ_t;
- the presence latent's emissions and prior;
- w_b's value, Σ_B, Σ₀;
- whether μ is fixed or recomputed, and m_sim's cadence;
- the settle iteration count;
- H's kernel length, now τ_H = 1 s against IS-5's 20 ticks;
- the role of the warmth latency prior.

**Inconsistencies:**
- the dither band against the tick (§C2);
- s_t ∈ ℝ^{n_v + d_k + n_v} has three blocks but two components (say whether patterns are [key; value]);
- the compute figure of 12 M MACs for the settle is about 1.5 iterations at N = 10⁴ and d ≈ 386;
- MT-3 (§B3.6).

**One circularity.** The tilt target fixes δ_med/δ_max, δ_max is "set accordingly", and the ratio is scale-free, so the loop has no solution (§B2).

**Constants that contradict their own stated design conditions:** β_h (§B5) and the novelty floor (§B6).

---

## F. Verdict and ranked fixes for round 5

**Round 5 is needed. It is narrow, and is not a new design.**

1. **Need strength (operator).** Either declare needs inert on choice and strip the false target, or adopt B2(b): a continuation value over minutes plus a clipped tilt with τ_typ, which keeps the bound at L exactly. Drop the expected-surprise term from q(π), naming G the EU limit, or put it inside the clip.
2. **Liveness.**
   - Recompute the evidence from the jitter alone, as a function of gap sd and reactivity w (§B3.2).
   - Specify the statistic as the ζ-coefficient with the chosen yield as offset.
   - Make the jitter causal, remove backchannels from it, and size its amplitude against timing quality (Full-Duplex-Bench JSD and latency; the 100-ms sensitivity).
   - Use an asymmetric transition matrix, and state detection delay against false alarm.
   - Replace MT-3 with (a) gap statistics from Seamless and (b) a live jitter pilot that measures w.
3. **Memory steps.** Equal or slow-heavy β_h, the condition c ≥ 10·d_k, and the fast heads justified or dropped. Re-run a_memory.py at the spec values.
4. **T_j baseline.** Use a nightly per-person baseline so that steady warmth counts, or put the "steady warmth gives nothing" consequence to the operator.
5. **Safety.** A nonnegative surprise, F̄'s window and constants, and the predictability/withdrawal incentive stated with a living measure.
6. **Hazard bound.** Use logit or a continuous-time log-rate. Restate it as a rate bound (e^{±L_H}), say whether E and the hazard stack, and run MT-4 at window level.
7. **Novelty floor.** Valid only for horizon ≫ d_k. Give the prior precision, use the simulated floor for fast heads, and set λ_nov with a margin.
8. **Dither.** A band at or below 5 Hz (or the IV at render rate), with a first-stage power simulation under a stated response model.
9. **The spec gaps of §E,** an ablation of L, the episodic-bias effect size and power for L4, and the round-3 carry-overs (EU-limit naming, Kakutani, participation ratio, reflex gains, K11).

**What would make IS-7 hand-off-ready.** Items 2–9 are edits. Item 1 is one operator decision and a short re-derivation. After that, the derivations, the spec and MT-1 to MT-8 are close to what research/mechanism/to-test/ requires.

---

## Appendix: the checks (numpy, synthetic; rebuildable from these descriptions)

- **round4.py (the candidate's), unchanged:** reproduces IS-6's figures. Warmth-probe log BF: 11.3 at Γ = 1 sd, and −5.0 and −5.5 at 0.3 and 0.1 sd. Retrieval accuracy 0.99, 0.97, 0.82, 0.42, 0.16. Note that `xi` from its settle loop is never used: accuracy comes from argmax softmax(βXq − μb).
- **c1 (hazard and tilt):**
  - window log-odds under a per-frame logit clip of ±0.5, for h₀ ∈ {0.01, 0.05, 0.2} and W ∈ {1, 10, 30, 100};
  - ΔG for a choice that doubles bond intake over 30 ticks at IS-6's λ_b and κ_b, γ = 0.97;
  - a 10-day bond trajectory with one 1-h session per day.
- **c2 (liveness):**
  - d = w·ζ + 0.2 + s·N(0, 1) against a permuted d, with an exact Gaussian LLR;
  - the timing attack (yields at remembered onsets − 0.2 s), regressed literally against the ζ-coefficient;
  - HMM drift and detection time with symmetric hazard 1/18000 ticks and one yield per 80 ticks.
- **c3 (memory):** gradient-form multi-head memory, d_k = 32, n_v = 6, horizons as specified, 200k ticks, stationary and drifting (W ← 0.5W + 0.87·fresh every 20k ticks).
- **c4 (novelty):** P ← αP + kkᵀ (plus a tiny prior), mean log(1 + kᵀP⁻¹k) over the second half, against log(1 + d(1 − α)).
- **c5 (episodic):** random or clustered unit patterns, b ~ N(0, 1), β = 8, μ set at the bound, the real damped settle, 300 trials per row.
