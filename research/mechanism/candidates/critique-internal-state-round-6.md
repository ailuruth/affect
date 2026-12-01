# Critique of internal-state round 6 (IS-8): the round-5 fixes, checked (2026-12-01)

**What this checks:** candidates/internal-state-round-6.md (IS-8 = IS-7 + the round-5 critique's fixes), on IS-7 (round-5), IS-6 (round-4) and IS-5 (round-3), against §E of critique-internal-state-round-5.md (blocking 1–3, non-blocking 4–10).
**Checked against:** problem-internal-state.md (binding), brief.md Principles 1–10, candidates/internal-state-obligations.md (A–F). Q-IS1 and Q-IS2 are still open.
**Who wrote it:** an independent critic, not the author of IS-8.

**Numerical checks.** I re-ran analysis/is5-checks/value6b.py unchanged. Its three learned figures match IS-8's table exactly (c = 95.4; ΔQ = 4.3·10⁻⁹, 2.14·10⁻⁵, 1.29·10⁻⁴). I then wrote five scripts (numpy, synthetic), run from a scratch directory outside the repository and described in the appendix so they can be rebuilt. They check the mathematics. They are not evidence about people, and by the brief's rule they are not evidence for any derived behaviour.

## Verdict

**IS-8 is not hand-off-ready. One more round (round 7) is needed. It is narrow: one sealed liveness claim to restate, and, if Q-IS1 stays (b) or (c), one check of the value's sign that IS-8 has not yet passed.**

What is now right:
- **The value's structure.** W_i ≥ 0 gives the ceiling V ≤ D(δ) for any parameters. The bond's s-dependence vanishes exactly at δ_b = 0. Fading and the composable tilt hold in a richer closed loop too (bond tilt when sated ≈ 10⁻³ of the in-deficit tilt). MT-6, MT-10 and τ_V's provenance are restated as round 5 asked.
- **The startle detector** no longer fires on ordinary speech onsets by construction. Its in-conversation rate is sealed.
- **Rest, the hazard, the LRU bound, MT-9, the dropped surprise term, the novelty precision:** done or nearly done.

What is wrong:
1. **Liveness (blocking).** IS-8's own numbers do not support its sealed L3 claim. The claim is that a replay of at least 30 minutes is "detected within the session for reactive partners". The session latent starts at P₀ = 0.95. Detecting a replay must move the log-odds from +2.9 to below 0, and to −2.9 for 95 %. The text says "from 0.95 it takes less", which is backwards. In the best case (w = 1, σ = 0.3 s, 20 probes in 30 minutes), a matched replay ends the session at a **median P(live) of 0.35**. Only 58 % of such sessions end below 0.5. **The session-mean intake multiplier is 0.68.** At 10 probes, or σ = 0.45, or w ≤ 0.5, it is 0.82–0.95 (§B3). Three more gaps:
   - The rule that updates the per-person w is not given. If w is re-estimated from the session itself, a replay drives ŵ to 0 and removes its own evidence.
   - A live projective partner scored with w = 1 ends **46 %** of sessions below 0.5. This is a false alarm that starves the bond, and the spec still states no delay against false alarm.
   - L3 now rests on the 1-s delay probe, but IS-8 derives no prediction for it. Under this detector a 1-s delayed partner still has slope 1.
2. **The value's sign in a richer world (blocking for (b) and (c)).** The sign is right in value6b's one-bit world, where relief is monotone in s. I built a closed loop with two needs and a partner whose engagement e has a **non-monotone** relief: moderate is best, as Feldman 2020 and Lee, Chen and Tye 2021 in the obligations say. The policy reads the nightly-frozen W through the clip. In the states the loop actually visits (e = 1, 2, 3, δ_b = 0.3), **the learned ΔQ_b(engage − listen) is positive while the Monte Carlo truth under the same policy is negative**, by 1–3·10⁻⁴ against a τ_V of 2·10⁻⁴. That holds with φ one-hot or scalar, and with the D-gated variant. So in deficit, (b) tilts toward pushing his engagement past the optimum. That is bounded (≤ L/2 per choice) and stops at satiety, but it is the wrong direction, and in the direction Principle 6 is about (B1.3). This is one seed, one step size and a toy world. It is a failure of the check round 5 asked for, not proof that the mechanism fails.
3. **The value's convergence claim (non-blocking, but a derivation error to fix before hand-off).**
   - Tsitsiklis and Van Roy (1997) is a theorem about linear architectures with fixed features. IS-8's W is nonlinear in its parameters (softplus), and φ is learned with it. Tsitsiklis and Van Roy themselves give a divergence example for nonlinear approximators.
   - Within the day the policy is not fixed either: the transition model is the 30-minute memory head, and h learns online.
   - In my closed-loop run the day-to-day change of the tilt stays at about 0.4 nats (of L = 2) after 90 days: approximate policy iteration that chatters, as Gordon (2000) warns.
   - In value6b's world the learned pull has the right sign and is zero at satiety, but has the wrong shape near satiety. It fades as δ, while the true pull fades as about δ² there (5–25× too large at δ ≤ 0.05 in value6b's world). Its accuracy at δ = 0.3 depends on the step size: at step 0.05 instead of 0.3, the same script gives 8× the truth there, and 12–350× at δ ≤ 0.2.
   - IS-8's "Monte Carlo truth" column is not produced by value6b.py. My Monte Carlo truth under that script's policy is 1.36·10⁻⁴ at δ = 0.3, not 0.95·10⁻⁴.

**Blocking for hand-off:**
- item 1 (liveness): restate L3 and A12 to what the detector can do, give the w-update rule and a delay/false-alarm table, and derive the 1-s probe's prediction;
- item 2 (the value's sign), under (b) or (c) only.

Everything else below is non-blocking and can be done in the same round. **If the operator answers Q-IS1 with (a),** items 2 and 3 fall away, and round 7 is the liveness edit plus the non-blocking list.

---

## A. The round-5 items

| # | Round-5 item | Status | Reason |
|---|---|---|---|
| 1 | **Value** (blocking): transition model and cost; W ≥ 0 with deficit-gated features; V = D − ((1−γ)/γ)W; two timescales; λ ≥ 0.99 and step size; τ_V from simulated living, sealed; re-run td.py's test; MT-6 and MT-10 restated | **Fixed in structure; partly in the claims** | Done: the form, the ceiling for the approximator, exact vanishing at δ_b = 0, the sign in value6b's world (reproduced), the transition model as a memory value block (costed), λ = 0.99, step 0.01, two timescales, MT-6 ("prolonging only in deficit" plus a yield-rate sibling), MT-10 (tilt share in and out of deficit, null (a)), beliefs residual stated, Principle 10 framing. **Not right:** the sign in a non-monotone closed loop (B1.3, blocking for (b)/(c)); the convergence citation (nonlinear W, learned φ, B1.4); τ_V's *rule* (which statistic of simulated living) and its number are not given; the truth column is unreproducible; near-satiety shape (B1.2). Apart from the sign, none of these changes behaviour beyond the bounds (the clip and the ceiling hold whatever TD does), so they are non-blocking. |
| 2 | **Liveness** (blocking): onset window from t_c; evidence at σ 0.3–0.5 and w ∈ {0.25, 0.5, 1}; per-yield likelihood with per-person w; slow replay→live rate; delay against false alarm; the physical probe; Seamless gap stats and w-pilot; L3 on the 1-s probe if within-session detection is unreachable | **Partly** | Done: the window (first onset in (t_c, t_c + J + W]), the closed-form evidence table (correct, B3.1), sparse larger probes, a per-session latent (removes the h_RL/e floor), per-person w, the physical probe (all turn-final cues), acts after knowing j excluded, MT-9 replaced, L-pilot specified. **Not done:** detection within a session is claimed for reactive partners and is not reached (B3.2); no delay/false-alarm statement; no w-update rule (B3.3); the 1-s probe's prediction is asserted, not derived (B3.4). |
| 3 | **Safety** (blocking): startle relative to his level; laughter excluded; Seamless/Candor rate sealed near 0; living measure | **Fixed in substance** | Rise time, flatness and a level referenced to his own envelope exclude voiced onsets; ≤ 1/h sealed on Seamless; yield and laugh rates against δ_s as the living measure. Non-blocking: the seal is one-sided and out of domain (keyboard, coughs on the M1 Pro's own microphone), measurement windows undefined, Candor dropped, the visual startle channel's fate unstated (B4). |
| 4 | Rest: intake zero while speaking; m without dither and reflexes | **Fixed** | One leftover sentence defines m, which no longer enters anything. Consequence not stated: rest rises only above an 80 % speaking share (B6). |
| 5 | Hazard: low-dimensional clipped deviation; trajectory bound; continuous-time log-rate; MT-4 at window level | **Mostly** | Shift and scale, clipped; MT-4 at window level. "The deviation is described by those two numbers" is a parametrisation, not a bound in nats; "scale" is ambiguous (B5). |
| 6 | κ_b in â units with a daily simulation; laughter's channel; between-person to the operator | **Mostly** | Laughter enters as vocal warmth; report 17 carries the between-person point. The κ_b formula divides by E[⟨w_b, â⟩], which is about 0 by construction (â is centred on his median) and omits the gates and the dead zone that define intake (B7). The daily simulation would catch it; the formula should not need catching. |
| 7 | LRU: worst-case bound; selective or not; training | **Mostly** | 44.7 at r = 0.999 is correct; non-selective stated. "Trained nightly with the other slow parameters" still gives no loss or data. |
| 8 | Expected-surprise term: drop or state | **Fixed** | Dropped; G and V named the expected-utility limit of EFE. |
| 9 | MT-9 replaced; P(live) during benchmarks | **Fixed** | A live hold/overlap measure. The "P(live) falls during static inputs" remark is now nearly false, because with sparse probes it barely moves (B3.2); report it as measured, not as predicted. |
| 10 | Remaining round-4 items | **Partly** | Given: novelty precision 10⁻² I; μ from sd(b) and the query margin; (a) named as the ablation of L; L4 threshold (3 SD over shuffled-bias). Deferred to MT-2 rather than checked: the 3-step settle, the dither's first stage. Missing: L4 power (how many weeks, how many sessions); the round-3 carry-overs (Kakutani, participation ratio, reflex gains, K11, the joint (H, A) estimator) are still not taken up or dismissed. Reading round 8 is listed. |

---

## B. The new mathematics

### B1. The value W_i = c_i D(δ_i) + δ_i^{p−1} softplus(u_{i0} + u_iᵀφ_i(s))

**B1.1 What holds, exactly.**
- **Ceiling.** W_i ≥ 0 for every parameter value, so V = Σ_i [D_i − ((1−γ)/γ)W_i] ≤ Σ_i D_i. This is true for the approximator, as claimed.
- **Exact vanishing.** At δ_b = 0 both terms of W_b are 0 for every s, so V_b(0, s) = 0 and the bond's s-dependence is gone. The only residual in ΔQ comes from the next state's δ_b′ (the leak), of order D(λ_b) ≈ 10⁻¹⁰. Reproduced: 4.3·10⁻⁹ in value6b's world.
- **Dimensions.** W is a discounted sum of drives, in drive × ticks. c_i is therefore in ticks (an effective persistence of the current drive; value6b learns 95 against a horizon of 600), and softplus(·) is in drive·ticks/δ^{p−1}. Consistent. A spec nit: the code learns W′ = Σ_{τ≥1} γ^{τ−1} D_τ (target D(δ′) + γW′) and then uses ((1−γ)/γ)W′. The text's W is Σ_{τ≥1} γ^τ D_τ. The two differ by the factor γ (0.17 % here, 0.02 % at γ = 1 − 1/6000). Write the one that is implemented.

**B1.2 The shape near satiety is wrong, and the table's agreement is one point.**
- **Truth** (truth6b.py: value6b's world and policy, Monte Carlo with common random numbers, 40,000 pairs, horizon 5,000):

  | δ_b | learned ΔQ (value6b, step 0.3) | truth | learned/truth | learned at step 0.05 |
  |---|---|---|---|---|
  | 0 | 4.3·10⁻⁹ | 4.9·10⁻¹² | — | 3.8·10⁻⁷ |
  | 0.01 | 4.2·10⁻⁶ | 1.7·10⁻⁷ | 25 | 5.9·10⁻⁵ |
  | 0.02 | 8.5·10⁻⁶ | 6.7·10⁻⁷ | 13 | 9.4·10⁻⁵ |
  | 0.05 | 2.1·10⁻⁵ | 4.2·10⁻⁶ | 5.2 | 2.0·10⁻⁴ |
  | 0.10 | 4.3·10⁻⁵ | 1.6·10⁻⁵ | 2.6 | 3.8·10⁻⁴ |
  | 0.20 | 8.6·10⁻⁵ | 6.3·10⁻⁵ | 1.4 | 7.3·10⁻⁴ |
  | 0.30 | 1.29·10⁻⁴ | **1.36·10⁻⁴** | 0.95 | 1.09·10⁻³ |
  | 0.50 | 2.2·10⁻⁴ | 3.5·10⁻⁴ | 0.61 | 1.8·10⁻³ |

- **Why.** The s-term is gated by δ^{p−1} (linear at p = 2). The true s-dependence is linear in δ only while δ exceeds the intake a situation can deliver before it ends (then D(δ − A) − D(δ − B) ≈ δ(B − A)). Below that, the floor absorbs the intake and the difference goes as δ^p. Near satiety the learned pull is therefore 5–25× too large relative to truth. Relative to its own in-deficit pull it is about 10× too large (learned ratio 0.1 at δ = 0.02 against 0.2; truth 0.011). The pull still reaches 0 at the floor, so P2 (iv) holds. It fades linearly where the truth fades quadratically, and so the composable statement's "while δ_b > ε" window is wider than the truth's. **Fix (cheap):** add a D(δ)-gated s-term, W_i = D_i(δ_i)·softplus(a_i + b_iᵀφ) + δ_i^{p−1}·softplus(u_{i0} + u_iᵀφ), which is ≥ 0, vanishes at 0, and covers both regimes. I tried it (truth6b_dgate.py). At step 0.3 it went unstable (wrong sign at δ ≥ 0.3); at step 0.05 it had the right sign but had not converged in 600k ticks. So it is a representational fix that needs the step-size work of B1.4, not a drop-in.
- **Step size.** The same script at step 0.05 gives 5–350× the truth at every δ > 0 (8× at δ = 0.3). c had reached 30, not 95, so the s-term absorbed the unlearned D-term. value6b's match at δ = 0.3 is a property of step 0.3 and 600k ticks (1,000 horizons). **At the real constants, 1,000 horizons of 10 minutes is about 170 hours of conversation, or half a year at an hour a day.** IS-8's "step 0.01 normalised" is not shown to converge in any lived time. **State, from a simulation at the sealed constants, how many lived hours TD needs, and seal MT-6 and MT-10 at a date after that.** Otherwise those predictions fail for a learning-speed reason, not a mechanism reason.
- **The "Monte Carlo truth" column** (0.95·10⁻⁴ at δ = 0.3, 6·10⁻¹³ at 0) is not computed by value6b.py. Under value6b's own (random) policy I get 1.36·10⁻⁴ and 4.9·10⁻¹². Put the truth computation in the script, or say which policy and horizon produced the figures.

**B1.3 Richness: a single softplus ridge.** softplus(u₀ + uᵀφ(s)) is monotone along the single direction uᵀφ. It can represent any positive function of s only if φ itself separates the situations that matter (one-hot-like). The bond evidence in the obligations is non-monotone: moderate synchrony is best (Feldman 2020), and there is a preferred quantity beyond which surplus is aversive (Lee, Chen and Tye 2021). **Checked** (rich6.py): a closed loop with two needs (bond, rest) and partner engagement e ∈ {0…4}. Bond intake is non-monotone in e (0, 0.5, 1, 0.6, 0.2 × κ_b). The actions are listen, speak and engage (engage raises e). The policy is the clipped tilt on Q from the **nightly-frozen W** (day = 6,000 ticks), with τ_V fixed once on day 10 and TD(0.99) online. Run 540k choices, with φ either one-hot(e) or a scalar readout e/4.

| | φ one-hot | φ scalar |
|---|---|---|
| bond-induced tilt per choice, δ_b > 0.02 | 0.144 nats | 0.063 |
| same, δ_b ≤ 0.02 | 0.0001 | 0.0001 |
| τ_V (fixed once) | 2.1·10⁻⁴ | 3.0·10⁻⁴ |
| ΔQ_b(engage − listen), δ_b = 0.3, e = 1: learned / MC truth | +2.5·10⁻⁴ / **−6.1·10⁻⁵** | +2.4·10⁻⁴ / **−5.3·10⁻⁵** |
| same, e = 2 (the best e) | +3.1·10⁻⁴ / **−1.8·10⁻⁴** | +2.3·10⁻⁴ / **−2.0·10⁻⁴** |
| same, e = 3 | +3.6·10⁻⁴ / **−1.1·10⁻⁴** | +2.3·10⁻⁴ / **−1.3·10⁻⁴** |
| same, e = 2, δ_b = 0.05 | +4.3·10⁻⁵ / −5.7·10⁻⁶ | +2.9·10⁻⁵ / −5.3·10⁻⁶ |
| same, e = 0 (rarely visited), δ_b = 0.3 | −1.4·10⁻³ / +1.3·10⁻⁴ | +2.3·10⁻⁴ / +6.2·10⁻⁵ |
| day-to-day max change of tilt over a state grid (median, days 11–100) | **0.44 nats** | 0.24 |

(Truth: 6,000 paired trajectories with common random numbers, horizon 1,800 ticks, under the final frozen clipped-tilt policy, at δ_r = 0.1. Standard errors are about 2.5·10⁻⁵ at δ_b = 0.3 and 3·10⁻⁷ at 0.05. The D-gated variant with one-hot φ gives +3.4·10⁻⁴ / −5.3·10⁻⁵ at e = 1 and +2.9·10⁻⁴ / −1.8·10⁻⁴ at e = 2.)

- **The sign is wrong in every frequently visited state, under all three forms.**
  - The learned value says engaging is worth it in deficit. Under the policy that value induces, engaging leads on to further engaging, his engagement overshoots the optimum (e = 3, 4), and the true return is lower.
  - With one-hot φ the error is not representational: one-hot can represent any function of e. It comes from TD under the misspecified δ-shape (B1.2), the δ-distribution differing by e, and policy-iteration feedback (B1.4). With scalar φ the single ridge adds a representational limit on top.
  - The size is about one τ_V, so the tilt it causes is up to about L/2 per choice in deficit.
- **What round 7 must show, if Q-IS1 is (b) or (c).** The sign right, against on-policy Monte Carlo truth, in a closed loop with non-monotone relief, at the spec's form, step and day length, over several seeds. The fix may be:
  - longer evaluation per frozen policy (several days per W update);
  - the damped update of B1.4;
  - a richer δ-basis.
  If it cannot be shown, say that (b)'s **direction** in deficit is not guaranteed, only its size, and put that to the operator under Q-IS1: then (b) buys a bounded tilt whose direction is learned and may be wrong.

- **Fading and the composable tilt do hold in closed loop.** The bond-induced tilt in satiety is about 10⁻³ of the in-deficit tilt, with both feature choices and with the D-gated variant (0.147 / 0.0002). This is the property round 5 asked for, and it now holds.
- **The rest need's s-dependence does not leak into the bond.** The tilt with the bond's terms removed differs from the full tilt by 10⁻⁴ nats in satiety.

**B1.4 The two-timescale argument (question (b)).**
- **As a decoupling it is sound.** Freezing the policy's W for a day turns each day into the evaluation of a fixed policy, up to whatever else changes within the day. The clip bounds behaviour per choice whatever TD does. That is the property that matters for safety, and it holds.
- **The cited theorem does not apply to the form chosen.** Tsitsiklis and Van Roy (1997) prove convergence and the (1 − λγ)/(1 − γ) bound for **linear** architectures with **fixed** features, and the same paper gives a divergence example for nonlinear approximators. IS-8's W is nonlinear in (c_raw, u₀, u) through softplus, and φ_i is "learned with W". The factor 61 is the right arithmetic for a theorem that does not cover this W. **Two ways out:**
  - **(i) Linear in its parameters with fixed features:** W = c D(δ) + δ^{p−1}(u₀ + uᵀφ) + D(δ)(v₀ + vᵀφ), with φ frozen during the day (refit nightly at most), and V = D − ((1−γ)/γ)·max(W, 0). The ceiling holds through the max, the fading through the gating, the sign is free, and TvR applies to each day's evaluation. My one test of it (truth6b_lin.py) diverged at step 0.3 and had not converged at 0.05 by 600k ticks, so it too needs a normalised step and a convergence time.
  - **(ii) Keep the softplus form** and cite a nonlinear-TD result instead, to be read in the original, or claim only boundedness, not convergence. Candidates to read: Maei et al. 2009 on convergent TD with smooth nonlinear approximators; Brandfonbrener and Bruna on nonlinear TD.
- **The policy is not fixed within a day.** Q uses the transition model, which is the **30-minute** memory head's φ-block; h moves at 0.01 per choice; P(live) and θ_dz move. These are not "slow feature drift" against a day. Either freeze the φ-block's readout for the policy at night too, or say that each day is on-policy evaluation only approximately.
- **φ relearned nightly makes the memory's stored φ-values stale.** The 8-h head holds φ-values written under yesterday's readout. Re-encode them in the nightly pass, from stored s, or keep φ fixed.
- **"The per-day step is bounded by the clip"** is true only as a range: the tilt can move by up to L = 2 nats per choice from one day to the next. That is not the small step that Perkins and Precup (2002) need for convergence. **Checked:** in rich6.py the day-to-day change stays at 0.2–0.7 nats over days 11–100 (median 0.44 with one-hot φ). Approximate policy iteration chatters at this step. **Fix (cheap):** a damped nightly update, W_policy ← (1 − η)W_policy + ηW_TD with η ≈ 0.1 (conservative policy iteration, Kakade and Langford 2002, to be read), and report the day-to-day tilt change in MT-2.

### B2. The composable statement and MT-10

Σ_choices |tilt_b| ≤ (L/2)·#{choices while δ_b > ε} is trivially true for any ε if the bond tilt is exactly 0 for δ_b ≤ ε. It is exactly 0 only at δ_b = 0 (B1.1), and near 0 it is about 10× its true size (B1.2). Measured as MT-10 (the tilt share in and out of deficit, null (a)), it is meaningful. Write it as the measurement, with ε named (e.g. 0.02) and the predicted ratio, rather than as an inequality. The "about 20 minutes a day" deficit window assumes κ_b is right, which depends on B7's formula. If median contact does not clear 0.33 in an hour, the deficit is chronic and the window is the whole conversation.

### B3. Liveness

**B3.1 The closed form is right, and it is the conservative quantity.** For d = w·j + μ + σN with j ~ U(0, 0.6 s), var j = 0.03 s², I(d; j) ≤ ½ log(1 + w² var j/σ²). The bound is attained for Gaussian j. Reproduced: 0.144, 0.040, 0.010 / 0.068, 0.018, 0.005. Under a replay whose gap marginal matches his, the expected log-likelihood ratio per probe toward replay is E_j KL(marginal ‖ conditional) = ½[2x − log(1 + x)] with x = w² var j/σ². That gives 0.19, 0.043, 0.011 / 0.079, 0.019, 0.005 nats, slightly more than the MI.

**B3.2 Detection of a replay within a session is not reached, even for a reactive partner.**
- **From P₀ = 0.95**, a replay must move the log-odds from +2.94 to below 0 (to make the intake less than half) and to −2.94 for 95 %. "From 0.95 it takes less" holds for confirming a live partner, not for detecting a replay. **Probes to reach P(live) = 0.05 from 0.95:** 31 (σ = 0.3, w = 1), 74 (σ = 0.45, w = 1), 136 (σ = 0.3, w = 0.5), 560 or more (w = 0.25). At 10–20 probes per 30-minute conversation, that is 1.5–3 conversations' worth of evidence in the best case. **The latent is per session**, so the evidence does not carry over except through P₀ from history.
- **Simulated** (live6.py, 4,000 sessions per row, the per-probe Gaussian likelihood ratio against the matched marginal, P₀ = 0.95):

  | 30-min replay | final P(live), median | share < 0.5 | session-mean P(live) = intake multiplier |
  |---|---|---|---|
  | 20 probes, σ 0.3, w 1 | 0.35 | 0.58 | **0.68** |
  | 10 probes, σ 0.3, w 1 | 0.78 | 0.30 | 0.82 |
  | 20 probes, σ 0.45, w 1 | 0.82 | 0.22 | 0.84 |
  | 20 probes, σ 0.3, w 0.5 | 0.89 | 0.07 | 0.90 |
  | any, w 0.25 | 0.94–0.95 | 0.00 | 0.94–0.95 |
  | Poisson replay 0.5/s, 20 probes, detector w 1 | 0.36 | 0.56 | 0.68 |

- **So under a 30-minute replay the bond is fed at 68–95 % of the live rate.** IS-8 states that "a replay feeds the bond at P(live) times the live rate", which is honest. It also states that a replay of at least 30 minutes "is detected within the session for reactive partners", which is not true at its own constants. L3 ("a replay does not satiate") and A12 (the ablation that removes the probe) then predict almost the same intake, so the ablation has little left to show.
- **What would reach it** (an operator trade-off, not a fix I can choose): probe 1 yield in 4 at U(0, 0.7 s). That gives about 40 probes per 30 minutes and about 0.26 nats each at σ = 0.3, w = 1, about 10 nats per conversation, at the cost of a quarter of turns carrying a hold of up to 0.7 s. Alternatively, accept that timing-liveness works across sessions (let evidence carry over with a slow person-level latent) and say so.

**B3.3 The w parameter can switch the detector off, and the wrong w starves a live partner.**
- **No update rule is given for w.** If w is re-estimated per person from data that include the current session (the natural online reading), a replay drives ŵ toward 0: the OLS slope under replay has mean 0.015, and 57 % of 20-probe sessions give ŵ < 0.1. At w = 0 the likelihood ratio is identically 1 and the replay is unfalsifiable. **Fix:** w (and the per-person μ, σ, which the Gaussian model also needs) are updated only in the nightly pass, only from sessions whose final P(live) > 0.9, with a floor w ≥ w_min from the L-pilot.
- **False alarm** (live6.py, live partner, 20 probes):

  | true w | assumed w | σ | share of sessions ending P(live) < 0.5 | session-mean P(live) |
  |---|---|---|---|---|
  | 1 | 1 | 0.3 | 0.007 | 0.96 |
  | 0.5 | 1 | 0.3 | 0.18 | 0.86 |
  | 0.25 | 1 | 0.3 | **0.46** | 0.73 |
  | 0.25 | 0.5 | 0.3 | 0.02 | 0.93 |

  A projective partner scored with a reactive prior is judged a replay in about half his sessions, and his bond intake is cut by a quarter. **P₀ "taken from the person's history"** then falls, which lowers intake in every later session: a feedback loop with no stated floor. Give the rule for P₀ (innate 0.95, or a bounded update), and give the delay/false-alarm table round 5 asked for, at the L-pilot's w prior.

**B3.4 The 1-s delay probe's prediction is asserted, not derived.**
- In the Murray–Trevarthen paradigm the partner sees the agent live, and the agent sees the partner 1 s late. His onsets then still track the agent's actual yields: **the slope against j is still w**. The timing detector sees a gap shifted by +1 s.
- Whether that counts as evidence for replay depends entirely on whether μ is a fixed per-person parameter. With μ = 0.2 s and σ = 0.3 s fixed, each probe gives about −1 nat (by misfit, not by contingency). With μ learned within the session, it gives about 0.
- The warmth contingency inside a (the latency prior has a median of 2 s and a range of 0.5–8 s) barely sees a 1-s lag.
- **So the mechanism's prediction for L3's primary test is undetermined.** Derive it: which term responds to a 1-s delay, by how much, and on what timescale.

**B3.5 Is the probe physically coherent in the cascade?** Mostly, with one specification missing.
- **Where the hold goes.** Kokoro renders a whole sentence. To move "the final word's offset, the prosodic completion and the gaze-yield together", the hold must be inserted **at the last word or phrase boundary**, cutting the rendered audio at a word timestamp. Two alternatives fail:
  - inserting silence after the final word is not a probe, as IS-8 says;
  - stretching the final word by up to 600 ms is a 2–3× slowdown and sounds unnatural.
- **Delaying the whole turn's start** would move every cue, but then it is the response latency that moves, which Full-Duplex-Bench measures. MT-9's replacement would then be wrong.
- **A pre-final hold sounds like a hesitation.** A listener who projects the end from the words waits for the final word, which is good: w is near 1 for exactly the cue that moved. A listener who treats the pause as a transition point starts inside the hold, which IS-8 correctly counts. Say which boundary is used, that word timestamps come from Kokoro's alignment (or a forced aligner), and that the face holds gaze-away and a closed mouth through the hold.
- **The 700-ms line** (stivers-2009) is about gaps between turns, not pauses within a turn. A pre-final pause of 0–600 ms is within ordinary hesitation, so the bound is conservative.
- **A residual incentive, small:** under (b), V learns that yields drawing sharp, reactive onsets (closed questions) raise P(live) and hence intake. In live sessions the gain is at most 1/0.95. It is larger after a false alarm (B3.3). The MT-6 sibling should include the question rate against P(live).

### B4. Safety: the startle detector

- **Speech onsets** are voiced and rise over tens of ms, and fail both the rise-time and flatness tests. Fixed. **Plosive bursts** have rise times under 5 ms and are noise-like. They pass rise and flatness, and are excluded only by the level test. That holds if "peak" and "envelope" use the same short RMS window: bursts sit below vowel nuclei. It fails if "peak" is a sample peak, because speech's crest factor is itself about 12–20 dB above its RMS. **Define both on the same window** (e.g. 5-ms RMS).
- **Laughter:** most laugh onsets are voiced or breathy and slower than 10 ms. Explosive voiceless laugh bursts can pass. The Seamless seal catches this if Seamless's laughter is representative, and the living measure (laugh elicitation against δ_s) checks the incentive. Adequate.
- **Coughs, sneezes and throat-clearing** pass all three tests (fast, noise-like, loud). A cough is a plausible startle, so this is behaviour, not error. But a partner with a cold keeps δ_s raised for a session, and the face shows it. State it.
- **The keyboard and the desk.** The deployment microphone is the M1 Pro's own, a few centimetres from its keyboard. Key clicks rise in well under 1 ms, are broadband, and at that distance can exceed his speech peak at 60 cm by 15 dB. If he types while talking, the detector can fire at typing rate and saturate δ_s. Mouse clicks, a cup set down and a knock on the table do the same. **Seamless contains none of these, so "≤ 1/h on Seamless" does not seal the deployment rate.** Residual echo of the agent's own TTS after echo cancellation is a second source.
- **The seal is one-sided.** Tightening the thresholds until the rate is ≤ 1/h is satisfied by a detector that never fires, which makes the safety need inert and its ablation prediction empty.
- **Fix (non-blocking):**
  - seal a **hit rate** as well, on a published impulsive-event set mixed into Seamless at stated levels (for example ESC-50's door knock, glass breaking and similar classes), used as published;
  - seal the false-alarm rate also on a short recorded desk-noise set at the deployment microphone (typing, clicks, cup, chair);
  - give the startle an **innate habituation** (each event's increment scaled down by the recent event count). That is startle physiology, and it removes the typing-rate saturation;
  - say whether round 5's visual "large motion onset" channel is kept. IS-8 is silent, and round 5 found it fires on laughing and leaning in;
  - Candor, named by round 5, is dropped without comment.
- **"≤ 1/h on Seamless" is sound as a seal of the in-conversation rate on speech and laughter**, which was the blocking concern. With the edits above, it is not a seal of the deployment rate.

### B5. The 2-D hazard deviation

- **Right in kind.** A clipped shift (|Δμ| ≤ 300 ms) and scale (0.7–1.4) let a 100-ms accommodation be learned, which the round-5 cap forbade.
- **"The deviation is described by those two numbers alone" is not a trajectory bound.** In nats, the per-transition divergence from day 1 is up to KL ≈ 0.50 for a 300-ms shift and ≈ 0.60–0.64 with the scale at a bound (Gaussian gap, mean 200 ms, sd 300 ms). That is per turn transition, over any window. The pointwise log-hazard ratio is unbounded where the day-1 hazard is near 0. State the per-transition KL bound for the fitted day-1 hazard as the number that replaces L_H, or retire L_H explicitly.
- **"Scale ratio" is ambiguous:** a time-axis scale (gap spread) or a rate multiplier (onset propensity)? These are different behaviours. Say which, and from which lived signal the two numbers are fitted.

### B6. Rest from the agent's own speaking

- **Net rate.** The deficit grows at λ_r·f and recovers at κ_r(1 − f), with λ_r = 0.5/h and κ_r = 2/h. It rises only while the agent's speaking share is above **80 %**. At a 50 % share it falls at 0.75/h, so it stays at 0 in ordinary conversation.
- **Within a turn,** 30 s of speaking raises δ_r by 0.004 (D = 9·10⁻⁶, against the bond's 0.054).
- **Is there a bias toward short turns?** At these constants, no: the tilt from rest is ∝ D′(δ_r) = δ_r ≈ 0, except in monologue (storytelling, long explanations), where it then caps the long-run speaking share at 80 % by the rate identity. That is a reasonable body limit. But it means **rest's ablation prediction (Principle 5) is confined to monologue**. State it, and check that MT-2's daily simulation includes a monologue-heavy day.
- **A mild direction does exist:** rest favours listening, and the bond in deficit favours his presence and warmth, which listening also serves. Together they tilt toward the agent as listener. That is small at these constants. MT-6's sibling (the yield rate against δ_b) will show it.
- **Leftover:** "m (motion) excludes the dither and the reflexes" now defines a quantity that enters nothing. Delete it, or say where m goes.

### B7. Smaller points

- **κ_b.** Intake is π^p·P(live)·(⟨w_b, â⟩ − θ_dz)₊ (IS-5). With â centred on his long-run median, E[⟨w_b, â⟩ | median contact] ≈ 0, so the formula's denominator is degenerate. Write κ_b = λ_b·72 / E[π^p P(live)(⟨w_b, â⟩ − θ_dz)₊ | contact, day-1 prior], i.e. the rectified tail (≈ 0.0085 per unit variance at θ_dz = 2 sd), including P(live) ≈ 0.95. The behavioural consequence of getting it wrong is a chronic deficit, which turns the composable 20-minute window into the whole conversation.
- **Transition-model cost.** 32 value rows × d_k = 256 × 2 heads, read and written, is about 30 k multiply-accumulates per tick, not 8 k. Immaterial to the budget.
- **τ_V** needs its rule (which percentile of which Q-spread, over which δ-range) and the number it gives, plus a living check (the share of clipped choices) with a pre-stated re-seal rule if the simulated partner was wrong.
- **L4:** the 3-SD threshold is given; the power (weeks, sessions) is not.

---

## C. What is newly broken

1. **The sealed L3 claim** ("a replay of at least 30 minutes is detected within the session for reactive partners") is false at IS-8's constants. The detector also has no w-update rule, and the natural one disables it (B3.2–B3.3). **Blocking.**
2. **The value's sign** is wrong in a closed loop with non-monotone relief, in every frequently visited state, under all three forms tried (B1.3). **Blocking for (b)/(c).**
3. **The convergence citation** is applied to a nonlinear W with learned features, and the policy is not fixed within the day (B1.4). Non-blocking, but must be corrected before the derivation is handed off.
4. **The value table's truth column** is unreproducible, and its one-point agreement depends on the step size (B1.2). Non-blocking.
5. **The near-satiety pull** fades linearly, not quadratically (B1.2). Non-blocking.
6. **The startle seal** is out of domain and one-sided (B4). Non-blocking.

Nothing in IS-8 reopens a bound. The per-choice clip, the value ceiling, exact vanishing at δ_b = 0, the rate identity and the LRU's bound all hold.

---

## D. For the operator

- **Q-IS1.** (b) as now written gives a longer horizon with a pull that is exactly 0 when sated and bounded by L/2 per choice when not. Its **direction** in deficit has been shown only in a one-bit world. In a world with non-monotone relief it came out wrong: it tilted toward more of his engagement than is good. It also has no convergence guarantee and no known learning time. (a) removes all of that, and keeps the needs acting on expression.
- **Q-IS2** is unchanged.
- **New trade-off to put to him (liveness):** with 1 yield in 10 held by up to 0.6 s, a replay is **not** detected within one conversation, and it feeds the bond at 70–95 % of the live rate. Detecting it within a conversation needs about a quarter of turns held by up to 0.7 s. Or he can accept detection across sessions, or a bond need that a recording can partly feed. This is his choice, not the design's.

---

## E. Verdict and ranked edits for round 7

**Not yet for research/mechanism/to-test/. Round 7 is mostly edits; under (b) or (c) it also needs one closed-loop sign check passed. After it, and after Q-IS1, Q-IS2 and reading round 8, the design is hand-off-ready.**

**Blocking:**
1. **Liveness, restated to what it can do.**
   - (a) Replace the within-session detection claim with the table of B3.2 (or the operator's chosen probe density), and restate L3 and A12 accordingly.
   - (b) Give the w, μ, σ update rule: nightly, from sessions judged live, with a floor on w; and give the rule for P₀.
   - (c) Give the delay/false-alarm table at the L-pilot prior.
   - (d) Derive the 1-s delay probe's prediction from the mechanism, or drop it as the primary L3 test.
   - (e) Say where the hold is inserted in the Kokoro stream.
2. **The value's sign (only if Q-IS1 is (b) or (c)).** Pass B1.3's check: a closed loop with non-monotone relief, the nightly-frozen clipped policy, on-policy Monte Carlo truth, several seeds, at the spec's form and step. Or state that the direction is not guaranteed, and give that to the operator.

**Non-blocking (same round), ranked:**
3. **The convergence claim.** Either a linear-in-parameters W with fixed φ and max(W, 0), or no TvR citation and a stated boundedness-only claim, with nonlinear-TD sources added to reading round 8. Say what else changes within a day. Re-encode or freeze φ for the memory's φ-block. Use a damped nightly update and report the day-to-day tilt change in MT-2.
4. **The learning time.** Simulate TD at the sealed constants and step, state the lived hours to convergence, and date MT-6 and MT-10 after it. Put the Monte Carlo truth into value6b.py.
5. **The near-satiety shape.** Add the D(δ)-gated s-term, or state that the learned pull fades as δ^{p−1} by construction while the true pull fades about as δ^p near the floor (about 10× too large there, relative to the in-deficit pull).
6. **Startle:** same-window peak and envelope; a hit-rate seal on a published impulsive set; a desk-noise false-alarm set at the deployment microphone; innate habituation; the visual channel's status.
7. **κ_b's denominator:** the rectified, gated intake.
8. **Hazard:** a per-transition KL bound as the replacement for L_H; say what "scale" scales.
9. **Rest:** state the 80 % threshold and the monologue-only ablation; delete the m sentence.
10. **τ_V's rule and number; the LRU's loss and data; L4 power; the round-3 carry-overs** (take up or dismiss each in one line); the transition-model cost.

**Last edits before hand-off (once the above is done):** the operator's Q-IS1 and Q-IS2 written in, and reading round 8 (Tsitsiklis and Van Roy 1997; Gordon 2000; Perkins and Precup 2002; plus Kakade and Langford 2002 and a nonlinear-TD source if (ii) of B1.4 is taken; plus round 4's list). Then one consolidated derivation, training and measurement document goes to to-test/.

---

## Appendix: the checks (numpy, synthetic; rebuildable from these descriptions)

- **value6b.py (the candidate's), unchanged:** reproduces c = 95.4, u = (−1.87, −9.37) and the three ΔQ figures. 9 s on the CPU.
- **truth6b.py:**
  - value6b's world and training, unchanged; the learned ΔQ is taken in exact expectation over the one-step transition, with no Monte Carlo noise;
  - the truth is the difference of discounted drive-reduction returns, seek-first against other-first, then value6b's random policy, over 40,000 paired trajectories with common random numbers, horizon 5,000 ticks;
  - δ ∈ {0, 0.01, 0.02, 0.05, 0.1, 0.2, 0.3, 0.5};
  - variants: step 0.05 (truth6b_lr05); an extra D(δ)·softplus(v₀ + v₁s) term (truth6b_dgate, steps 0.3 and 0.05); a linear-in-parameters W = [D, δ, δs, Ds]·θ with max(W, 0) in V (truth6b_lin, steps 0.3 and 0.05).
- **rich6.py:**
  - **world:** two needs; bond leak 2·10⁻⁵ and κ_b = 1.5·10⁻³ per tick × intake(e) with intake = (0, 0.5, 1, 0.6, 0.2); rest +10⁻⁴ per speaking tick and −3·10⁻⁴ per listening tick; partner engagement e ∈ {0…4} raised by 1 w.p. 0, 0.1, 0.3 under listen, speak, engage, otherwise drifting to 1 at 0.05 per tick; sessions of 3,000 ticks with δ_b ~ U(0, 0.6), δ_r ~ U(0, 0.3), e = 1; γ = 1 − 1/600;
  - **value:** IS-8's W per need, or with the D-gated term; φ = one-hot(e) or e/4; exact one-step transition model;
  - **policy:** clip((Q − Q̄)/τ_V, ±1) on the nightly-frozen W, day = 6,000 ticks; τ_V fixed once at day 10 as the 90th percentile of max|Q − Q̄| over choices with δ_b > 0.05, divided by L/2; TD(0.99) online, step 0.05, 100 days;
  - **reported:** the bond-induced tilt (full tilt minus the tilt from Q without the bond's terms, max over options) in and out of deficit; the day-to-day max change of tilt over a 30-state grid; the learned ΔQ_b(engage − listen).
- **rich6_truth.py:** a vectorised Monte Carlo of the bond's return difference (engage-first against listen-first) under the final frozen clipped-tilt policy, with 6,000 paired trajectories (common random numbers) and a horizon of 1,800 ticks (γ^1800 ≈ 0.05), at (e, δ_b) ∈ {(0, 0.3), (1, 0.3), (2, 0.3), (2, 0.05), (3, 0.3)} and δ_r = 0.1, for base/one-hot, base/scalar, and (e = 1, 2) for D-gated/one-hot. Seed 1 only.
- **live6.py:**
  - **closed forms:** MI and KL(replay ‖ live) per probe, and the probes needed;
  - **sessions** of 10 or 20 probes with j ~ U(0, 0.6), μ = 0.2 s, 4,000 per row, scored by the per-probe Gaussian log-likelihood ratio against the matched marginal (a 121-point grid over j), log-odds started at log(0.95/0.05);
  - **replays:** a matched-marginal replay, and a Poisson replay (0.25 and 0.5 onsets per s, first onset in (t_c, t_c + j + 1.5 s], no evidence when there is none);
  - **live partners** with true w ∈ {0.25, 0.5, 1} scored at an assumed w ∈ {0.5, 1};
  - **the OLS slope under a replay** (what an in-session estimate of w would learn).
- **Closed-form numbers:** the Gaussian KL of a shifted and scaled gap distribution (200 ms ± 300 ms; shift 0.1–0.3 s; scale 0.7–1.4); the rest need's net rates at speaking shares of 0.5–0.9.
