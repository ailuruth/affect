# Critique of internal-state round 5 (IS-7): the round-4 fixes, checked (2026-12-01)

**What this checks:** candidates/internal-state-round-5.md (IS-7 = IS-6 + the round-4 critique's fixes), against IS-6 (internal-state-round-4.md), IS-5 (internal-state-round-3.md), and the ranked fixes 1–9 and §E spec gaps of critique-internal-state-round-4.md.
**Checked against:** problem-internal-state.md (binding), brief.md Principles 1–10, candidates/internal-state-obligations.md (A–F), report.md Report 16 (Q-IS1, Q-IS2 open).
**Who wrote it:** an independent critic, not the author of IS-7.

**Numerical checks.** I re-ran analysis/is5-checks/round5.py unchanged; its output matches every figure IS-7 quotes (memory fit 0.97; head shares 0.48/0.52 → 0.14/0.90; liveness 0.34 / 0.81 / 1.00 at 30 / 100 / 300 yields). I then wrote four scripts (numpy, synthetic), run from a scratch directory outside the repository and described in the appendix so they can be rebuilt. They check the mathematics and are not evidence about people.

## Verdict

**IS-7 is not ready to hand off. One more narrow round (round 6) is needed.** Its structure is right, and much of what it changed is correct:
- the clipped tilt (the per-choice bound now holds exactly, and the typical tilt is a choice, not an accident of τ);
- the expected-surprise term put under its own clip, giving a stated total L + L_S + 2L_E;
- the liveness statistic regressed on a causal, unchosen jitter with the chosen yield as offset; backchannels out of the jitter;
- an asymmetric switching prior, so quiet listening no longer bleeds P(live);
- slow memory heads only, with c = Σβ/(1 − α) ≈ 9,500 ≫ 10·d_k (fit 0.97, reproduced);
- the novelty floor now used only where it is valid, with a margin;
- E and the hazard assigned to different choices (no stacking);
- the dither band below Nyquist;
- most of the §E spec gaps filled.

**Three new pieces are wrong in ways a build session would copy, and one more is a spec error with a behavioural consequence:**
1. **The value has no specified transition model, and either reading of it breaks the claim.** Q(a) = r(a) + γ_V V(x′_a) needs a prediction of the next [s; δ] under each option. If it predicts the next s, a value linear in [s; δ] cannot represent the s × δ interaction that is the whole of bond value: the pull from s is the same at δ_b = 0 as at δ_b = 0.3, so **the fading pull (C3 iv) fails**, and in simulation TD even got its sign wrong (§B1). If it predicts only Δδ (all the memory heads give), the s-terms cancel and the "10-minute value" is the one-step relief times a learned constant, which τ_V then normalises away: **(b) would be (a) under another name.**
2. **The liveness test, as specified, cannot detect a replay and can be faked by its own bookkeeping.** (i) "Answered yield" is undefined; with the natural definition (his first onset after the actual yield), a replay gives a slope of **1.00**, the live signature (§B2.1). (ii) The detection table assumes a purely reactive partner (w = 1) with a 0.18-s gap sd; at the gap spreads the repository's own notes give (40 % overlaps, sd ≈ 0.4–0.5 s) and a projective listener (w ≈ 0.5), power at 200 yields is 0.06–0.27. (iii) The HMM that actually gates intake, with replay → live at 1/(5 min), forgets evidence in 5 minutes. Under a replay its P(live) floors at **0.21** with the candidate's own reaction model and **≈ 0.98** at realistic gap spread. Replay satiates; L3 fails by design.
3. **The startle detector fires on ordinary speech onsets and laughter.** A level jump of +12 dB within 50 ms is what every speech onset from silence is, and what a laugh burst is. Safety then rises 0.2 per yield he answers and per laugh, saturates, and under (b) its 10-minute value (up to D(1) = 0.5, ten times the bond's D(0.33) = 0.054) tilts the agent **against yielding and against making him laugh**. That is the withdrawal incentive fix 5 removed, returned at a larger size (§B5).
4. **The rest need never rises in conversation.** With the intake as written, the deficit grows only when the agent speaks continuously **and** moves a lot; when it does matter, it penalises expressive motion (§B7).

**Blocking for hand-off:** 1–3, plus the τ_V definition and MT-6's stale prediction (both part of the value fix). Everything else below is non-blocking and can be edited in the same round. **If the operator answers Q-IS1 with (a),** item 1 and its sub-items fall away (τ_V → ∞), and round 6 reduces to items 2–4 plus edits.

---

## A. The round-4 ranked fixes

| # | Round-4 fix | Status | Reason |
|---|---|---|---|
| 1 | Need strength: (a) inert, or (b) a continuation value plus a clipped tilt; drop the surprise term or clip it | **Partly** | The clip is right, and the bound per choice is exact (§B1.3). The surprise term is clipped (L_S = 0.5). **But:** the transition model that Q needs is unspecified, and both readings fail (§B1.1). Linear features [s; δ] break the fading pull. τ_V is defined on "day-1 replay", when V is not yet learned. The ceiling V ≤ D(δ₀) holds for the true V, not for the approximator. The frozen-belief closure (round-4 §B8) does not survive a model-free V. MT-6's "no prolonging" is now false by design. The surprise term rewards predictability, which §5 says it removed (§B1.6). |
| 2 | Liveness: evidence vs gap sd and w; ζ-coefficient statistic; causal jitter; no backchannels; amplitude vs timing; asymmetric matrix; delay vs false alarm; replace MT-3 | **Partly** | Done: the ζ-coefficient with the chosen-yield offset, causal U(0, 200 ms), backchannels out, asymmetric rates, MT-3 withdrawn. **Not done:** evidence as a function of gap sd and w (the table assumes w = 1, sd 0.18 s); the "answered" window (§B2.1, a fatal confound); how the session-pooled slope test feeds the per-yield HMM; delay vs false alarm for the HMM actually used (§B2.3, it cannot detect); Seamless gap statistics and the live w-pilot that were to replace MT-3; the physical meaning of a delayed yield (§B2.4); MT-9 measures a different latency. |
| 3 | Memory: equal or slow-heavy β, c ≥ 10 d_k, fast heads justified or dropped; re-run at spec values | **Fixed** | Reproduced. Caveats, non-blocking: the LRU bound is misquoted (§B3), the LRU's training is unspecified, and "selective" contradicts LRU (time-invariant). |
| 4 | T_j: nightly per-person baseline, or put "steady warmth gives nothing" to the operator | **Mostly** | Within- and across-session sustained warmth now counts relative to his long-run median. **Between persons it still does not:** every person's median maps to the same point, so a reliably warm partner and a reliably cool one give the same long-run intake. Combined with the 2-sd dead zone, this leaves κ_b's "median warm contact" undefined in units (§B4). |
| 5 | Safety: nonnegative surprise, F̄'s window, the predictability incentive stated and measured | **Replaced; new break** | Startle-only intake is cleaner and satiable. The detector as defined fires on speech onsets and laughter (§B5). No living measure is given. |
| 6 | Hazard: logit or continuous log-rate; a rate bound; stacking; MT-4 at window level | **Partly; over-corrected** | Stacking is settled. The window bound is true but loose (the actual bound is e^{±L_H/W}). The per-frame cap of 0.0167 freezes the hazard: a 100-ms shift in his gap needs per-frame log-ratios up to 0.78 (§B6). MT-4 is still not at window level. |
| 7 | Novelty floor: horizon ≫ d_k only; prior precision; margin | **Mostly** | Valid now (horizons 18,000 and 288,000 against 256); margin 1.5×. The prior precision and the rank-32 approximation are still not given. Whether the floor is summed over the two heads is implied, not said. |
| 8 | Dither ≤ 5 Hz, with a first-stage power simulation | **Partly** | 0.5–3 Hz is below Nyquist. No first-stage simulation. The band now overlaps deliberate expression, which was the old band's stated reason, so say what the dither looks like at 5 % of range. |
| 9 | §E gaps, an ablation of L, L4 effect size and power, round-3 carry-overs | **Partly** | Most §E values are given (table below). No ablation of L is listed (option (a) could serve, if named). No L4 effect size or power. Round-3 carry-overs (EU-limit naming, Kakutani, participation ratio, reflex gains, K11, joint (H, A) estimator) are not taken up. |

### The §E spec gaps

| Gap (round-4 §E) | Status |
|---|---|
| δ_max | **Given** (1; D_max = 2) |
| λ_i, κ_i for rest, safety, novelty | **Given**, but rest's are inconsistent with its intake (§B7) |
| Intake definitions for rest and vocal effort | **Given** (merged), flawed (§B7) |
| κ_s, F̄ window | **Moot** (safety replaced) |
| λ_nov margin; summed over heads | Margin **given**; summation implied |
| Prior precision of the rank-32 novelty approximation | **Not given** |
| E₀, h's rate and parametrisation | **Given** (per-option table over clusters, projected; rate 0.01) |
| Which choices E governs and which the hazard governs | **Given** |
| The liveness likelihood (onset model, window, statistic) | **Partly**: the statistic only. No window, no per-yield likelihood for the HMM |
| Both transition rates of λ_t | **Given**, but h_RL makes detection impossible (§B2.3) |
| Presence emissions and prior | **Given** (a sensor rule; say that "voice activity" is his, after echo cancellation) |
| w_b, Σ_B, Σ₀ | **Given**. Laughter, on the operator's list, has no channel (§B4) |
| μ fixed or recomputed; m_sim cadence | **Given** (nightly). Still range(b), not sd(b) at δ_max; the query-margin calibration is not addressed |
| Settle iteration count | **Given** (3). Not checked: round-4's check used 30 steps, and at damping ½ three steps leave 12.5 % of the initial error |
| H kernel length | **Given** (1–10) |
| Role of the warmth latency prior | **Given** (Γ inside a) |
| Dither vs tick | **Fixed** |
| s_t blocks | **Fixed** (≈ 324-d) |
| Compute figure | **Fixed** for the settle. The value's transition model is not costed |
| MT-3 | **Withdrawn**; its replacement (Seamless gap stats, live w-pilot) is not specified |
| The δ_max circularity | **Gone** with the clipped tilt, replaced by the τ_V question (§B1.4) |

**New spec gaps:** the transition model for V(x′); TD's step size and what "consolidated nightly" does; the LRU's training objective and data; the definition of "answered yield"; the physical form of a delayed yield; κ_b in units of â; the startle detector's reference level.

---

## B. The new mathematics

### B1. The homeostatic value with a clipped tilt

**B1.1 The transition model decides everything, and it is not given.** Q(a) = r(a) + γ_V V(x′_a) needs x′_a = [s′; δ′] under each option. Two readings:
- **(i) A model of the next s** (324-d, including memory reads and the LRU state). This is new machinery, not costed, and not in the memory heads' values. With it, a linear V(x) = w_sᵀ s + w_δᵀ δ + b gives
  ΔQ(a, a′) = Δr + γ_V [w_sᵀ (s′_a − s′_a′) + w_δᵀ (δ′_a − δ′_a′)].
  At δ_b = 0 the δ-term vanishes (intake is absorbed at the floor), but **the s-term does not depend on δ at all.** Whatever value TD attached to "states with a warm, engaged partner" while there was a deficit applies unchanged when sated. That is the critique's "seeking warm contact while sated because it predicts future relief", produced by the approximator, not by the true value.
- **(ii) Only Δδ is predicted** (what the memory heads provide): x′_a = [s; δ + Δδ̂(a)]. Then the s-terms cancel and ΔQ = Δr + γ_V w_δᵀ Δδ̂(a). That is the one-step relief plus the one-step deficit change times a learned constant. It sees no further than IS-6's G, and τ_V's percentile normalisation (B1.4) removes the constant. **The 10-minute horizon is then nominal, and (b) collapses to IS-6's myopic value, rescaled.**

**Checked** (td.py, time-compressed: γ horizon 600 ticks, one bond need, a persistent "warm partner engaged" bit s switched by a "seek" act, linear TD(0.9) on [1, s, δ], clipped-tilt policy):
- learned w = (0.0062, −0.0003, 0.052);
- ΔQ(seek − other) at s = 0 is **−2.6·10⁻⁴ at δ_b = 0, 0.05 and 0.3 alike**;
- the true ΔQ (Monte Carlo) is +1.7·10⁻⁴ at δ_b = 0.3 and ≈ 10⁻¹¹ at δ_b = 0.

So under (i), the linear value is **constant in δ** (no fading pull) and here even of the wrong sign; under (ii) it is myopic.

**Fix (needed for (b)).** Learn the value as an explicit function that vanishes with the deficit, and keep Keramati's ceiling by construction:
- learn, per need, the expected discounted future drive W_i(x) = E[Σ_τ γ^τ D_i(δ_{i,τ+1})] ≥ 0 (Keramati's SDD, Eq. 3), with features **gated by the deficit**, e.g. W_i = D_i(δ_i)·c_i + δ_i^{p−1}·u_iᵀφ(s) with u_i, c_i constrained so W_i ≥ 0;
- set V = Σ_i [D_i(δ_i) − ((1 − γ)/γ) W_i]. This is the telescoped identity V = D(δ₀) − ((1 − γ)/γ)Σ_{τ≥1}γ^τ D(δ_τ), so **V ≤ D(δ₀) holds for the approximator, not only for the true value**, and the bond part's s-dependence is ∝ δ_b^{p−1}, so the pull fades as P2 (iv) requires;
- specify the transition model as reading (i) restricted to what W reads (φ(s) may be a low-dimensional readout of s, predicted by the memory heads as an extra value block), and cost it.

**B1.2 The value ceiling and the fading pull, for the true V.**
- **The ceiling holds:** Σ_{τ≥0} γ^τ (D_τ − D_{τ+1}) = D₀ − ((1 − γ)/γ) Σ_{τ≥1} γ^τ D_τ ≤ D₀, for any policy and γ < 1. The matching floor is V ≥ D₀ − D_max.
- **"At δ_b = 0 the bond part of V is 0 and cannot be raised" is not exact.** At δ_b = 0 the bond part is −((1 − γ)/γ) Σ γ^τ D_b(δ_τ) ≤ 0, and acts that keep δ_b at the floor longer raise it toward 0. The size is tiny: over 10 minutes the leak raises δ_b by 10 min/3 days ≈ 0.0023, so D_b ≈ 2.7·10⁻⁶, against D(0.33) = 0.054 at a typical session start. **With the exact value the fading pull holds to about 10⁻⁴ of the in-deficit pull.** Say that, not "cannot be raised". The approximator is the problem (B1.1).

**B1.3 The clip: per-choice, and how it composes.**
- **Per choice it is exact:** |clip(x) − clip(y)| ≤ L for any x, y, so two options' log-odds differ from E₀'s by at most L + L_S + 2L_E. Whatever V converges to, or fails to converge to, behaviour per choice is bounded. That is the property that makes TD's convergence a quality question rather than a safety question.
- **It does not compose into a trajectory bound below n·L.** Over n choices the trajectory log-likelihood ratio against the untilted policy can reach n(L + L_S + 2L_E), and a 10-minute value tilts consecutive choices **in the same direction** (that is its purpose). What bounds the cumulative bond-driven seeking is not the clip but the duration of the deficit: with the exact value, the bond tilt is non-negligible only while δ_b > 0, about 20 minutes a day at the κ/λ = 72 constants with one 1-h session. **That composable statement, Σ_choices |tilt_b| ≤ (L/2)·#{choices while δ_b > ε}, is the one to state and to measure (MT-10).** It fails under the linear approximator of B1.1.

**B1.4 τ_V.** "The 90th percentile of |Q − Q̄| over day-1 replay, divided by L/2" has two problems:
- **On day 1, V is not learned** (TD with a 10-minute horizon after one day of living). The percentile then measures the one-step part, τ_V comes out small, and once V matures the clip binds on most choices: the tilt becomes a near-bang-bang ±L/2. If instead τ_V is recomputed nightly, the tilt is scale-free: a sated agent's residual Q differences (approximation noise) are rescaled to the same spread as a deprived agent's. Neither is stated.
- **MT-10 is then near-tautological.** If |Q − Q̄|/τ_V has its 90th percentile at L/2, a Gaussian spread puts 41 % of choices above L/4. "≥ 0.2" tests the shape of the distribution, not the horizon.
- **Fix:** fix τ_V once, from simulated living under the sealed need constants (not from day 1), as a number; seal it; and restate MT-10 as the composable statement of B1.3 (tilt share while δ_b > ε against while δ_b ≈ 0), with (a) as the null.

**B1.5 TD convergence in this closed loop.**
- **Tsitsiklis and Van Roy (1997) is for evaluating a fixed policy** on an ergodic Markov chain, with features fixed. Here the policy is a function of V itself (control, not evaluation), the partner changes between sessions, and the features include the memory and the LRU, which drift. The cited theorem does not apply as stated.
- **Even where it applies, the bound is weak at these constants.** Its error bound is ‖Φθ* − V‖_D ≤ ((1 − λγ)/(1 − γ))·‖ΠV − V‖_D. At γ = 1 − 1/6000 and λ = 0.9 the factor is **601**. At λ = 0.99 it is about 61; at 0.999, about 7.
- **Known behaviour:** linear SARSA-like control with a policy that responds to V can chatter without converging (Gordon 2000); convergence holds when the improvement operator is Lipschitz with a small enough constant (Perkins and Precup 2002). The clip gives Lipschitz constant 1/τ_V, which is not small if τ_V is small.
- **Fix, cheap:** two timescales. The policy reads the **nightly-consolidated** V, frozen during the day, while TD learns online. Each day is then on-policy evaluation of a fixed policy (Tsitsiklis–Van Roy applies, modulo slow drift), and the days form approximate policy iteration whose step per day is bounded by the clip. notes/konda-tsitsiklis-2004-two-timescale-rate.md is already in the repository. Use λ ≥ 0.99, and give TD's step size. Read Gordon 2000 and Perkins and Precup 2002 in the original before citing them (reading-round flag).

**B1.6 Smaller points about the value.**
- **Frozen beliefs no longer close the belief-change incentive.** V is learned from realised drive trajectories, which include the real effect of the agent's acts on P(live) and θ_dz. Freezing beliefs in the one-step model does not freeze them in V. The residual is bounded by the clip. State it, and give it an MT-6 sibling (yield rate against δ_b).
- **MT-6's sealed prediction is now wrong.** IS-6's "no systematic prolonging" followed from a 3-s horizon (round-4 §B8). With a 10-minute value, acts that keep him present are valued while δ_b > 0; that is permitted by narrowed L25 (bounded drive reduction), but MT-6 must predict **prolonging while δ_b > 0, none at δ_b ≈ 0**, not "none".
- **The expected-surprise term rewards predictability.** IS-5 §1's q(π) penalises the expected surprise of future observations, so holding the floor and closed questions are favoured, by up to L_S = 0.5 nats per choice. §5 removes exactly this incentive from safety and says so; §1 keeps it. Either drop the term (and name G/Q the expected-utility limit of EFE, as round 3 asked) or state the predictability bias and measure it with the same MT-6 sibling.
- **Principle 10.** A TD error is a second learning rule beside the one F. State V as an amortised, bootstrapped estimate of IS-5's G with T_h → ∞ under discount γ_V, and TD as the approximation, as IS-5 did for the nightly merge.

### B2. The liveness slope test

**B2.1 The "answered yield" selection makes a replay look live.** IS-7 regresses (o − t_c) on j "over the session's answered yields" and never defines "answered" or "his onset". The natural definition is his first onset after the agent's actual yield, within a window W. For a replay whose onsets are independent of the agent:
- given an onset in (t_c + j, t_c + j + W], o − t_c = j + (a variable independent of j), so **the slope is exactly 1**;
- **checked** (live.py (A), replay onsets Poisson 0.25/s): slope 1.01; judged live (z > 2.3) 0.34 at 100 yields and 0.87 at 300 (W = 1 s). At 0.5 onsets/s and W = 0.6 s: 0.84 and 1.00.
- With the window fixed to the **chosen** time, (t_c, t_c + J + W], the replay slope is 0.03 and 0.00–0.01 are judged live.

**Fix:** define his onset as the first onset in (t_c, t_c + J + W], with W fixed, and include onsets that fall inside the jitter interval (while the agent is still holding). The candidate's own simulation avoided the confound only because it drew replay onsets relative to t_c without any selection.

**B2.2 The detection table rests on an implausible reaction model.** round5.py's live partner is d = j + 0.2 + 0.3|N(0, 1)|: purely reactive (w = 1) with a gap sd of 0.18 s and no overlaps. The repository's notes say otherwise (levinson-torreira-2015: 40 % of transitions are overlaps; 70–82 % of transitions are within 500 ms, i.e. a spread of about 0.4–0.5 s; listeners plan ahead and launch on a go-signal). Round 4 asked for the evidence as a function of gap sd and w; IS-7 assumed the best case. **Checked** (live.py (B), J = U(0, 0.2 s), slope test z > 2.3):

| gap sd | w = 1 | w = 0.5 | w = 0.25 |
|---|---|---|---|
| 0.18 s (round5.py) | 0.80 / 0.99 / 1.00 | 0.27 / 0.47 / 0.94 | 0.08 / 0.10 / 0.34 |
| 0.30 s | 0.38 / 0.65 / 0.99 | 0.10 / 0.21 / 0.51 | 0.04 / 0.06 / 0.11 |
| 0.45 s | 0.14 / 0.27 / 0.78 | 0.07 / 0.06 / 0.23 | 0.03 / 0.03 / 0.08 |

(at 100 / 200 / 600 answered yields.) At realistic spreads, **"within about one conversation" holds only for a purely reactive partner**; for a projective one it takes several conversations or more. A go-signal listener has w near 1 only for the cue the jitter actually moves (B2.4), so w is the open quantity and needs the live pilot round 4 asked for.

A second consequence: **the test must be slope > 0 with w estimated, not slope ≈ 1.** A per-yield likelihood that assumes w = 1 would score a live, projective partner (w = 0.3) as evidence for replay.

**B2.3 The HMM that gates intake cannot detect a replay at these evidence rates.** The intake uses P(live) from a switching latent with h_LR = 1/(8 h) and h_RL = 1/(5 min). Evidence per answered yield is the mutual information I(d; j):
- **0.15 nats** under the candidate's own half-normal model (hl.py); 0.048 at gap sd 0.18 Gaussian; 0.018 at 0.3; 0.008 at 0.45; 0.002 at 0.45 with w = 0.5 (live.py (C)).
- With h_RL per yield ≈ 0.033 (one answered yield per 10 s), the posterior under a replay settles where the prior's pull back toward live balances the evidence: **P(live) ≈ h_RL/e**. **Computed** (live.py (C)): the replay floor is **0.21** at e = 0.15, **0.69** at 0.048, and **0.98–0.99** at realistic spreads. Intake under a replay is multiplied by that floor.
- **So under a replay the bond is fed at 20–99 % of the live rate. L3 ("replay does not satiate") and A12 fail by design.**
- The session-pooled slope test of §2 and the per-yield HMM are two different detectors; the document reports the power of the first and gates intake with the second, and never says how one feeds the other.

**Fix (non-unique):**
- make the evidence accumulate over the timescale it needs: h_RL of the order of h_LR (slow both ways, or a per-session latent that switches only at session boundaries). Quiet listening is already protected by the slow h_LR;
- feed the HMM a per-yield likelihood with w as a per-person parameter (prior from the live pilot), not a pooled z-test;
- consider fewer, larger probes (for example 1 yield in 10 delayed by U(0, 800 ms)): per-probe evidence scales as (w·sd_j/sd_gap)², about 16× per probe, i.e. about 1.6× the information of jittering every yield at 0–200 ms, with 10 % of yields affected. Size the probe against the 700-ms "meaningful delay" line (stivers-2009);
- state detection delay against false alarm for the detector actually used, at gap sd 0.3–0.5 and w ∈ {0.25, 0.5, 1}.

**B2.4 What is a "delayed yield", physically?** The agent's yield is perceived as the end of its speech and its turn-final cues (final lengthening, pitch, gaze). Silence added after the last word is not a delayed yield: it is the gap, and a go-signal listener launches on the end of speech at t_c, giving w ≈ 0 for live partners. A real delay must move **every** turn-final cue together: the end of the final word, the prosodic completion, and the face's gaze-yield (the face-led work makes the gaze a cue). Specify it. Also exclude acts made after the agent knows j (a re-yield, a filler, a gaze shift timed to t_c + j) from the test, as round 4 asked.

**B2.5 MT-9 measures the wrong latency.** Full-Duplex-Bench v1's latency is user turn end → model response start; v1.5's stop latency is model stop − user start on interruption (notes/full-duplex-bench.md). A jitter on the agent's own yields appears in neither. The jitter's cost belongs in a live measure (the agent's turn-final hold, and his overlap rate against the jitter), not in MT-9. Also, benchmark inputs are static, so P(live) falls during them; report it (round-4 §B3.7).

### B3. Slow heads plus the LRU

- **P1 holds in form.** The two heads are bounded by IS-5's per-head bound, and the LRU is bounded for bounded inputs with |λ| < 1 by construction.
- **The bound quoted is wrong.** "Stationary norm ≤ ‖Bu‖/√(1 − r_max²)" is Orvieto's Prop. 3.3 **expected** squared norm for white or constant input **without** the normaliser. It is not a worst-case bound, and with the normaliser γ = √(1 − |λ|²) the worst case (constant input, real λ) is √((1 + r)/(1 − r))·‖Bu‖ (notes/orvieto-2023-lru.md derives this). At r_max = 0.999 that is **44.7‖Bu‖**, against the 22.4 stated; without the normaliser, 1,000. Quote the worst case.
- **"Selective" and "LRU-parameterised" contradict each other.** The LRU is time-invariant (the note says so). If an input-dependent λ_t is meant, say so and use the per-step normaliser; the bound then holds with r_max = sup|λ_t|.
- **The LRU's training is unspecified.** It is in neither the Seamless-fitted list nor the lived list. A fixed random LRU (a reservoir) is innate and acceptable; a trained one needs its loss and data.
- **Does dropping the fast heads lose anything the obligations require?** No. Obligation A1 lists fast-weight memory and selective SSMs as sources of depth, not as requirements; D1 asks for a delta-rule memory of the partner, which the 30-minute head is. Round 4 showed the fast heads learned nothing at d_k = 256. What is lost is a **fast associative** binding (key → consequence within a turn), which the LRU, not being associative, does not replace. Say so as a stated limit.
- **The check:** at Σβ = 0.08 the LMS time constants (d_k/β ≈ 5,100 and 8,500 ticks) are below both horizons, so both heads learn within their windows. The check uses n_v = 8 and a stationary map; a drifting-map run at n_v ≈ 130 would close it (non-blocking).

### B4. T_j on a long-run baseline

- **Sustained warmth within and across sessions now counts.** Round-4 §C1 is fixed at that level.
- **Between persons it does not.** Every person's long-run median maps to the same point of the agent's range, and A has zero mean per person (IS-6 Fix 5), so ā_j is pinned. A reliably warm partner and a reliably cool one with the same spread give the same long-run intake. The relationship's own warming over weeks is also normalised away as his median rises. That may be acceptable, but it is the operator's round-4 §D question 3 ("Steady warmth: does it count?"), answered "only relative to himself" without asking. Put it in the operator note, or anchor location on the population (Seamless) and keep only the scale per person.
- **κ_b is undefined in units.** "1 h of median warm, live, present contact clears δ_max" needs a number in â units. With â centred on his median and θ_dz = 2 posterior sd, intake at his typical state is the rectified tail, e.g. E[(X − 2)₊] ≈ 0.0085 for unit variance. Whether a typical session clears 0.33 δ_max in 20 minutes, or never clears it (chronic deficit, hence chronic seeking under (b)), depends on a quantity the spec does not fix. Define κ_b against the population-prior â distribution, as a number, and check the daily trajectory in simulation before sealing.
- **Laughter**, on the operator's list of affiliative signals, has no channel in w_b (face, voice warmth, gaze, words). Say where it enters, or that it does not.
- **First session:** a 30-minute personal baseline sets his median from a first meeting. State it as a known bias.

### B5. Safety from startle

- **Satiable, yes.** δ_s rises by 0.2 per event and decays toward 0 at 1/(5 min); it is bounded and has no reward beyond 0.
- **The detector fires on ordinary conversation.** "A level jump above +12 dB within 50 ms" describes every speech onset from silence (speech is 30–40 dB above a room's floor, with an attack of tens of ms) and most laugh bursts; "a large visual motion onset" includes laughing and leaning in. At one answered yield per 10 s, δ_s saturates at δ_max within a minute of talk.
- **The incentive this creates is the one fix 5 removed, made larger.** Under (b), the 10-minute value of avoiding startle is up to D_s(1) = 0.5, ten times the bond's D(0.33) = 0.054, and the tilt normaliser τ_V is shared across needs. The agent is then tilted **against yielding** (his onsets startle) and **against making him laugh**, i.e. toward a quieter, more controlled partner. That is also an incentive on his expressions in the direction K4b forbids scoring, bounded but systematic.
- **Fix:** define the event relative to his own level (for example a jump of +12 dB above his running speech-level 95th percentile, not above silence), exclude his laughter by the same reference, and **seal the detector's rate on Seamless and Candor**: startles per hour in ordinary conversation should be about 0. Add a living measure: yield rate and laugh-elicitation rate against δ_s.
- **"Avoiding loud partners"** cannot mean choosing partners; it means calming him, which the measure above catches.

### B6. The hazard window bound

- **The stated bound is true but loose.** With every frame's log-rate deviation within ±L_H/W, the cumulative hazard over any window is within e^{±L_H/W} of day 1, not merely e^{±L_H}. What the per-frame cap of L_H/W does bound by L_H is the **trajectory** log-likelihood ratio over W frames (onset frames contribute ≤ L_H/W each; no-onset frames contribute ≈ −h(e^x − 1), small). State that, which is the meaningful quantity.
- **It freezes the hazard.** A per-frame cap of 0.0167 lets the onset rate move by at most 1.7 %. People accommodate their gap length to a partner (ten Bosch, in levinson-torreira-2015), and the turn-taking notes ask for per-person calibration by living (stivers-2009). A 100-ms shift of a gap distribution (mean 200 → 300 ms, sd 300 ms) needs per-frame log-hazard ratios up to **0.78** (computed). Under this cap the turn model cannot learn his timing at all.
- **Fix:** bound the deviation in a low-dimensional parametrisation (for example a time-shift and log-scale of the day-1 hazard, each clipped), so that the trajectory ratio over a window is bounded by L_H while the hazard can still move by a 100-ms shift; or raise L_H and state the trajectory bound. Use a continuous-time log-rate explicitly (the text mixes log-hazard and cumulative-hazard language). Run MT-4 at window level.

### B7. The spec's numbers

- **κ_b/λ_b = 72** is arithmetically right (3 days against 1 h). Its behavioural meaning depends on κ_b's units (B4).
- **w_b's split** (0.4 / 0.2 / 0.2 / 0.2) is innate and stated; fine, with Q-IS2 deciding whether 0.4 on a mouth-smile read is acceptable. Laughter is missing (B4).
- **Rest.** With dδ_r/dt = λ_r·(own speaking) − κ_r·ι_r, λ_r = δ_max/(2 h of speaking), κ_r = 2δ_max/h (30 minutes of quiet clears δ_max) and ι_r = 1 − (s + m)/2, the net rate is m − 0.5 δ_max/h while speaking continuously with motion energy m, and m − 1.25 at half speaking time. **The deficit rises only if the agent monologues and moves hard.** Where it does count, it penalises expressive motion, the reflexes included. Make intake zero while speaking (rest is recovered by quiet, not earned while tired), exclude the dither and reflexes from m, and check the daily rest trajectory.
- **τ_V's rule:** see B1.4.
- **D_max = 2, p = 2, Σβ = 0.08, d_k = 256, the head constants, the compute figure:** consistent.

---

## C. What is newly broken (summary)

1. The value's transition model, and the fading pull under a linear value (B1.1). **Blocking for (b).**
2. The liveness test: the "answered" confound, the best-case reaction model, and an HMM that cannot leave 0.2–0.99 under a replay (B2). **Blocking.**
3. The startle detector, and the withdrawal and anti-laughter incentive it brings back (B5). **Blocking.**
4. MT-6's prediction, now false by design (B1.6). **Blocking (a sealed prediction).**
5. τ_V defined on an unlearned value; MT-10 near-tautological (B1.4). **Blocking for (b).**
6. Rest's intake (B7); the hazard frozen by its cap (B6); MT-9 measuring the wrong latency (B2.5); the LRU bound misquoted (B3); the expected-surprise term's predictability bias contradicting §5 (B1.6). Non-blocking edits.

---

## D. For the operator

- **Q-IS1** is still the deciding question. (b) as written does not deliver a longer horizon (B1.1); (b) as fixed by B1.1 does, with a pull that fades as δ_b^{p−1}. If the operator chooses (a), most of the value's problems disappear.
- **Q-IS2** is unchanged.
- **Add to the operator note:** steady warmth counts only relative to his own long-run level, so a reliably warm partner and a reliably cool one feed the bond equally in the long run (B4). And: liveness from turn timing alone may take several conversations to establish for a projective partner (B2.2); a replay is then detected slowly. Both are trade-offs he should see.

---

## E. Verdict and ranked fixes for round 6

**Not ready for research/mechanism/to-test/. Round 6 is narrow: all items are edits or re-specifications, no redesign.**

**Blocking:**
1. **The value (if Q-IS1 = (b) or (c)).** Specify the transition model and cost it. Learn the per-need future drive W_i ≥ 0 with deficit-gated features and set V = D(δ) − ((1 − γ)/γ)W, so that the ceiling holds for the approximator and the pull fades as δ^{p−1}. Two timescales (policy on the nightly V). λ ≥ 0.99 and TD's step size. τ_V fixed from simulated living and sealed. Re-run td.py's test (ΔQ at δ_b = 0 against δ_b > 0) on the fixed form. Restate MT-6 (prolonging only while δ_b > 0) and MT-10 (the composable tilt share).
2. **Liveness.** Define the onset window from the chosen time. Recompute evidence for gap sd 0.3–0.5 and w ∈ {0.25, 0.5, 1}. Give the HMM a per-yield likelihood with w per person, and a replay → live rate slow enough to accumulate the evidence. State detection delay against false alarm for that detector. Specify what physically delays a yield. Put the Seamless gap statistics and the live w-pilot in the measurement spec. If detection within a session is not reachable, say so and let L3 rest on the 1-s delay probe.
3. **Safety.** A startle detector referenced to his own level, laughter excluded, with its Seamless/Candor rate sealed near 0; a living measure of yield and laugh rates against δ_s.

**Non-blocking (same round):**
4. Rest's intake zero while speaking; m excluding the dither and reflexes.
5. The hazard: a low-dimensional clipped deviation (shift, scale) so per-person timing can be learned; state the trajectory bound; continuous-time log-rate; MT-4 at window level.
6. κ_b as a number in â units, checked in a daily simulation; laughter's channel; the between-person consequence of T_j to the operator.
7. The LRU: the worst-case bound, selective or not, its training.
8. The expected-surprise term: drop it, or state its predictability bias and measure it.
9. MT-9 replaced by a live jitter-cost measure; P(live) reported during benchmarks.
10. Remaining round-4 items: the novelty prior precision; sd(b) at δ_max and query-margin calibration for μ; the settle at 3 steps checked; a first-stage simulation for the 0.5–3 Hz dither; an ablation of L (name (a) as it); L4 effect size and power; the round-3 carry-overs; Principle 10 framing of V; citations (Tsitsiklis–Van Roy, Gordon 2000, Perkins–Precup 2002) read in the original.

**What would make IS-8 hand-off-ready:** items 1–3 done and checked, with the operator's Q-IS1 and Q-IS2 answers written in. Items 4–10 are short. After that, the derivations, the training spec and MT-1 to MT-10 are at the level research/mechanism/to-test/ requires.

---

## Appendix: the checks (numpy, synthetic; rebuildable from these descriptions)

- **round5.py (the candidate's), unchanged:** reproduces every figure IS-7 quotes (11 s on the CPU).
- **live.py:**
  - (A) replay onsets as a Poisson process (0.25 or 0.5 per s), jitter j ~ U(0, 0.2 s), "answered" = first onset within W (0.6, 1, 2 s) of the **actual** yield, against W fixed to the **chosen** time; 100 or 300 answered yields; OLS slope of (o − t_c) on j and one-sided z > 2.3; 300 sessions per row.
  - (B) live d = w·j + 0.2 + sd·N(0, 1), w ∈ {1, 0.5, 0.25}, sd ∈ {0.18, 0.3, 0.45}, n ∈ {100, 200, 600}; power of the same test.
  - (C) I(d; j) per answered yield by Monte Carlo with the exact Gaussian conditional and the marginal averaged over j; a two-state HMM with h_LR = 10 s/8 h and h_RL = 10 s/5 min per answered yield, P₀ = 0.95, applying the expected log-likelihood ratio −e per yield under a replay; the posterior after 30 minutes and its floor, against h_RL/e.
- **hl.py:** I(d; j) for the candidate's own live model d = j + 0.2 + 0.3|N|, with the replay's d drawn from the matched marginal: 0.15 nats per answered yield.
- **td.py:** time-compressed closed loop (γ = 1 − 1/600, ticks of 1 s): one bond need with leak 2·10⁻⁵ and intake 1.5·10⁻³ per tick while s = 1; s persists w.p. 0.97 under "other" and becomes 1 w.p. 0.9 under "seek"; sessions restart every 3,000 ticks with δ_b ~ U(0, 0.6); linear TD(0.9) on [1, s, δ], step 0.002, 600k ticks, random policy for the first 50k then the clipped tilt (L = 2); ΔQ(seek − other) from the one-step model plus γV, against Monte Carlo returns.
- **Closed-form numbers:** the Tsitsiklis–Van Roy factor (1 − λγ)/(1 − γ) = 601 at γ = 1 − 1/6000, λ = 0.9; the LRU worst-case gain √((1 + r)/(1 − r)) = 44.7 at r = 0.999, against 1/√(1 − r²) = 22.4 stated; the per-frame log-hazard ratio for a gap distribution moved from mean 200 to 300 ms (sd 300 ms), maximum 0.78, against the cap 0.0167; the rest need's net rates from the §8 constants.
