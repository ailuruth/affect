# Internal-state candidates, round 6: IS-8 = IS-7 with the round-5 critique's fixes (2026-12-01)

**Answers:** critique-internal-state-round-5.md (§E: blocking 1–3, non-blocking 4–10).

**Base:** IS-7 (internal-state-round-5.md), on IS-6 and IS-5. Those hold wherever this file does not replace them.

**Check:** analysis/is5-checks/value6b.py (new). It is synthetic, so it checks the method, not people.

**The operator's Q-IS1 and Q-IS2 are still open** (report 16). Option (b) is written as the default, and (a) and (c) are one switch away.

---

## 1. The value, rebuilt so the ceiling and the fading pull hold for the learned function (blocking 1)

**Form.** For each need i, the agent learns its **expected discounted future drive**

  W_i(x) = c_i D_i(δ_i) + δ_i^{p−1} · softplus(u_{i0} + u_iᵀ φ_i(s)) ≥ 0,

with c_i ≥ 0, and sets

  V(x) = Σ_i [D_i(δ_i) − ((1−γ)/γ) W_i(x)].

This is Keramati's telescoped identity, V = D(δ₀) − ((1−γ)/γ) Σ_{τ≥1} γ^τ D(δ_τ), with W_i approximating the sum.

**What it gives.**
- **The ceiling holds for the approximator.** W_i ≥ 0 gives V ≤ D(δ) for any parameters, not only for the true value.
- **The pull fades.** The situation-dependent part of W_i carries the factor δ_i^{p−1}. At δ_b = 0 the bond part's dependence on s vanishes **exactly**, so no situation is worth seeking for the bond when sated.
- **The sign is free.** φ_i(s) enters inside the softplus with a free sign, so situations that bring relief **lower** the predicted future drive, as they should. Round 6's first attempt constrained the sign and got the sign wrong in deficit.

**Checked** (value6b.py, rebuilding the round-5 critique's td.py world: one bond need, a persistent "warm partner engaged" bit, γ horizon 600 ticks, TD(0.99) on W, 600k ticks). ΔQ(seek − other) at s = 0:

| Deficit | Learned ΔQ | Monte Carlo truth |
|---|---|---|
| δ_b = 0 (sated) | **4·10⁻⁹**, i.e. 0 to precision | ≈ 6·10⁻¹³ |
| δ_b = 0.05 | +2.1·10⁻⁵ | |
| δ_b = 0.3 | **+1.29·10⁻⁴** | +0.95·10⁻⁴ |

So the round-5 failure (−2.6·10⁻⁴ at every deficit) is gone: right sign, right order of size, zero when sated.

**The transition model.** φ_i(s) is a low-dimensional readout of s (d_φ = 8 per need), learned with W. The transition model predicts it one step ahead under each option, as an **extra value block of the memory heads**. They already predict Δc^p, Δe64 and Δδ, so φ_i is added to the values (n_v ≈ 130 + 32). **Cost:** 32 more value rows, about 8 k multiply-accumulates per tick.

**Two timescales.**
- TD learns W online (step 0.01 normalised, λ = 0.99).
- **The policy reads the nightly-consolidated W, frozen during the day.** Each day is then on-policy evaluation of a fixed policy, where Tsitsiklis and Van Roy apply modulo slow feature drift. At λ = 0.99 their error factor is about 61, not 601. The days form an approximate policy iteration whose per-day step is bounded by the clip.
- **Principle 10:** V is the amortised, bootstrapped estimate of G at T_h → ∞ with discount γ, and TD is that approximation's learning rule. It is stated as an approximation, as the nightly merge is.

**τ_V** is fixed once, from **simulated living under the sealed need constants** (§6, MT-2), and sealed. It is not taken from day 1, and not recomputed nightly.

**The composable statement** (critique B1.3): across a day, Σ_choices |tilt_b| ≤ (L/2) · #{choices while δ_b > ε}. Bond-driven seeking happens only during the deficit window. At the sealed constants with one 1-h conversation a day, that is about 20 minutes. **MT-10 is restated:** the tilt share while δ_b > ε against while δ_b ≈ 0, with option (a) as the null.

**MT-6 is corrected.** Under (b) the agent **prolongs** contact while δ_b > 0, and does not at δ_b ≈ 0. That is permitted bounded drive reduction (L25 as narrowed). The sealed prediction is "prolonging only in deficit", plus a sibling measure: its yield rate against δ_b. **Under (a), no prolonging.**

**Beliefs.** V is learned from real trajectories, so it does include the real effect of the agent's acts on P(live) and θ_dz. That residual is bounded by the clip and measured by MT-6's sibling.

**The expected-surprise term is dropped** (non-blocking 8). G and V are the expected-utility limit of expected free energy, as round 3 asked, and §5 of IS-7 removed the predictability incentive everywhere.

## 2. Liveness: sparse, larger probes; a per-session latent; honest detection delay (blocking 2)

**The onset definition** (critique B2.1). His onset for a probed yield is **the first onset in (t_c, t_c + J + W]**, measured from the **chosen** time t_c, with W = 1.5 s. Onsets inside the hold interval are included. A replay's slope is then 0 (the critique's check: 0.03, with 0.00–0.01 judged live).

**What a delayed yield is, physically** (B2.4).
- A probe delays **every turn-final cue together**: the final word's offset (the TTS output is held), the prosodic completion, and the face's gaze-yield.
- Silence added after the last word is **not** a probe.
- Acts made after the agent knows j (a re-yield, a filler, a gaze shift) are excluded from the test.

**Sparse, larger probes** (B2.3).
- 1 in 10 yields is probed, at j ~ U(0, 600 ms). That stays under the 700-ms "meaningful delay" line (stivers-2009) and leaves 90 % of yields untouched.
- **Evidence per probed yield**, in closed form for the Gaussian gap model d = w·j + μ + σ·N: I(d; j) ≈ ½ log(1 + w² var(j)/σ²), with var(j) = 0.03 s².

| Gap sd σ | w = 1 | w = 0.5 | w = 0.25 |
|---|---|---|---|
| 0.3 s | 0.144 nats | 0.040 | 0.010 |
| 0.45 s | 0.068 | 0.018 | 0.005 |

- **Probes needed to reach log-odds 3** (about 95 % against a 50 % start; from 0.95 it takes less): **about 21 at σ = 0.3, w = 1**, about 75 at w = 0.5, and hundreds at w = 0.25.
- A 30-minute conversation has 100–200 answered yields, so 10–20 probes.
- **So: a reactive partner is established within about one to two conversations; a projective one within several; a strongly projective one is not established from timing at all.** Stated plainly.

**The latent** (B2.3).
- **λ is per session:** it switches only at session boundaries, with a prior P₀(live) taken from the person's history, starting at 0.95.
- The per-probe likelihood uses **w as a per-person parameter**, with a prior from the live pilot (L-pilot below).
- Evidence accumulates within the session, with no pull back toward "live" inside it. That removes the h_RL/e floor that capped detection in IS-7.
- Quiet listening (no probes answered) leaves P(live) where it was.

**What L3 now claims, narrowed.**
- A replay of at least 30 minutes is detected within the session **for reactive partners only**.
- The primary L3 test is the **1-s delay probe** (Murray and Trevarthen; Rochat, Neisser and Marian), whose prediction is about the bond intake's sensitivity to contingency.
- Until P(live) falls, a replay feeds the bond at P(live) times the live rate. Stated, not hidden.

**The cost of the jitter** (B2.5). MT-9 is replaced by a **live measure:** the agent's turn-final hold on probed yields, against unprobed ones, and his overlap rate against j. Full-Duplex-Bench is unaffected except that P(live) falls during its static inputs, which is reported.

**L-pilot** (measurement spec): from Seamless, the gap distribution (σ) per person. From the first living sessions, a w estimate per person. Together they give the sealed per-person prior for w.

## 3. Safety: startle that ignores speech and laughter (blocking 3)

**The detector.**
- A **broadband impulsive transient**: a rise time under 10 ms, a spectral flatness above 0.5 (noise-like, not voiced), and a peak more than +15 dB above **his own running speech envelope** (the 90th percentile over the last 60 s).
- Speech onsets and laughs are voiced, with rise times of about 20–50 ms, so they mostly fail the rise-time and flatness tests. Claps, bangs and drops pass.

**Sealed rate.** The detector's firing rate on Seamless train audio (speech-only dyads) must be **≤ 1 per hour**, or its thresholds are tightened before sealing.

**Living measure:** the agent's yield and laugh-elicitation rates against δ_s. The prediction is no relation.

## 4. Non-blocking fixes (4–10)

- **(4) Rest.** Intake ι_r = 1 when the agent is not speaking, and 0 while it speaks. Motion energy is removed from rest, so expressive motion is not penalised. Its leak λ_r = 1/(2 h of the agent speaking) applies only while speaking. So rest rises in conversation and recovers in listening. m (motion) excludes the dither and the reflexes.
- **(5) Hazard.**
  - The learned per-person deviation is **two-dimensional**: a gap shift Δμ and a scale ratio, on the onset log-rate in continuous time. It is clipped at |Δμ| ≤ 300 ms and scale ∈ [0.7, 1.4]. So per-person timing can be learned (a 100-ms shift is well inside), and the window bound becomes these two numbers.
  - **Trajectory bound:** over any session, the hazard's deviation from day 1 is described by those two numbers alone.
  - MT-4 is measured at window level.
- **(6) κ_b.**
  - In â units: κ_b = λ_b · 72 / E[⟨w_b, â⟩ | median warm, live, present contact], with the expectation taken under the day-1 prior. It is **checked in the daily simulation** (MT-2), with the sealed target that 1 h of median contact clears δ_max.
  - **Laughter:** his laughter enters a as a vocal-warmth emission (prosody features, with no laugh detector). Its loading is learned.
  - **The between-person consequence** of T_j's long-run baseline goes to the operator (report 17): a reliably warm partner and a reliably cool one feed the bond equally in the long run.
- **(7) The LRU.** Worst-case gain √((1 + r)/(1 − r)) = 44.7 at r = 0.999. That is the bound used in P1. Round 5's 22.4 was the stationary-variance figure. It is non-selective (input-independent λ). It is trained nightly with the other slow parameters.
- **(8) The expected-surprise term:** dropped (§1).
- **(9) MT-9:** replaced (§2).
- **(10) Remaining items:**
  - novelty prior precision P₀ = 10⁻² I;
  - μ is calibrated nightly from sd(b) at the current δ and the median query margin;
  - the 3-step settle convergence is checked in MT-2;
  - the 0.5–3 Hz dither's first stage is simulated in MT-2;
  - the ablation of L is named "option (a)";
  - the L4 effect size: a δ-dependence above the shuffled-bias null at ≥ 3 SD, at the sealed weeks;
  - **citations to read in the original before hand-off:** Tsitsiklis and Van Roy 1997, Gordon 2000, Perkins and Precup 2002, plus round 4's list. That is reading round 8, small.

## 5. What hand-off needs

1. A critique of IS-8 with no blocking items.
2. The operator's answers to Q-IS1 and Q-IS2, written in.
3. Reading round 8: the few citations, read in the original.

Then the derivation (P1–P4 as restated across rounds 3–6), the training spec (round 5 §8 with this round's changes) and the measurement spec (MT-1, MT-2, MT-4 to MT-10, L-pilot, L1–L4) go to research/mechanism/to-test/ as one consolidated document.
