# Internal-state candidates, round 7: IS-9, the first-build version (2026-12-01)

**Answers:** critique-internal-state-round-6.md.
**Base:** IS-8 (round 6) on IS-7, IS-6 and IS-5. Those hold where this file does not replace them.
**New check:** analysis/is5-checks/live7.py (synthetic).
**Written for the operator's Q-IS1 = (a)**, my recommendation since report 17. Option (b) is kept as a gated future experiment (§1). Q-IS1 and Q-IS2 are still open.

---

## 1. Choice under (a): needs shape expression and timing; choice stays with Claude and habit

**Under (a):**
- **The needs act through the state:**
  - s_t and δ_t feed the onset hazard's and the form heads' learned readouts;
  - δ feeds the episodic biases;
  - the reflexes fire on realised need changes.
- **Draft selection and posture targets** use E₀ + h (habit, clipped per option at ±L_E), **with no need tilt** (τ_V → ∞).
- **What the bond need changes:** the agent's face, voice, timing and recall. Not which words it picks or what it does to seek him.

**Consequence for Principle 6.** Nothing in the choice rule depends on predicted intake from him. The only path from his affiliation to the agent's acts is through the state's readouts, which are learned, and through the reflexes. That is the weakest coupling consistent with the operator's text, and it is why (a) is the recommended first build.

**(b) and (c) are kept as a gated experiment.** The value W is still learned (IS-8 §1), but offline, with no effect on behaviour. It may be switched on (b) only after a **closed-loop sign check on lived data**:
- over several seeds of simulated living fitted to the operator's own recorded sessions, the learned ΔQ must have the true sign in the often-visited states, against Monte Carlo on-policy truth;
- the IS-8 critique found the sign wrong in a non-monotone world, so this gate is necessary.

**The value's known limits under (b),** stated:
- the near-satiety pull fades as δ, while the truth fades as about δ² (5–25× too large at δ ≤ 0.05);
- the value's fit depends on the step size;
- learning takes about 170 lived hours at value6b's scale;
- MT-6 and MT-10 apply only once (b) is on, and are dated after that learning time.

**The convergence claim, restated** (reading round 8):
- within a day, with the policy fixed, linear TD(0.99) evaluation converges for fixed features (Tsitsiklis and Van Roy, Thm 1; error factor 61). The features here drift slowly and are not strictly fixed;
- across days, the weights converge to a bounded region (Gordon 2000), and to a point only if the clipped softmax is soft and Lipschitz with a small enough constant (Perkins and Precup; Melo, Meyn and Ribeiro), i.e. large τ_V.

## 2. Liveness: removed from the first build, with the reason (critique blocking 1)

**Checked** (live7.py: a per-session latent, P₀ = 0.95, 15 probes per 30-min session, j ~ U(0, 600 ms), w known from earlier sessions so a replay cannot switch the test off). The share of replay sessions judged a replay (P(live) < 0.1) within that session:

| Gap sd σ | w = 1 | w = 0.5 | w = 0.25 |
|---|---|---|---|
| 0.3 s | 0.21 | 0.00 | 0.00 |
| 0.45 s | 0.03 | 0.00 | 0.00 |

- **A live partner was never wrongly judged a replay** (0.000 in all cells).
- **A replay repeated over sessions, with evidence carried:** detected within 6 sessions 0.98 (σ 0.3, w 1, median 2 sessions); 0.73 (σ 0.45, w 1); 0.39 (σ 0.3, w 0.5); 0.04 (σ 0.45, w 0.5).

**Decision: drop the liveness gate and the yield probes from the first build.** Liveness from turn timing is a multi-session property, available only for reactive partners. It costs turn-taking quality on the probed yields. And it guards only against a replay, which **the agent cannot cause**: only an experimenter or an adversarial partner can stage one.
- **Bond intake is now** π^p · (⟨w_b, â⟩ − θ_dz)₊: presence and the dead zone only.
- **Stated limit: a replayed video of warmth satiates the bond need.** L3 and A12 are withdrawn as claims. L3 is kept as an **observation** (the double video), with the derived prediction below.
- **The derived prediction for the 1-s delay probe:** bond intake is **insensitive to a 1-s delay** of a live partner, because nothing in IS-9 tests contingency. This contrasts with infants' reported sensitivity (Murray and Trevarthen; Rochat et al.; both NOT READ in the original yet). It is testable and stated as a difference from infants.
- **For a later version:** the probe design of IS-8 §2 (hold at the last phrase boundary of the Kokoro output, all turn-final cues together, 1 in 10 yields, w carried across sessions from earlier ones only), with the table above as its expected performance.

## 3. Startle: same-window measurement, habituation, a two-sided seal (critique (d))

**The detector.**
- The peak and his speech envelope are measured **on the same 50-ms window**, against the 90th percentile of his envelope over the last 60 s.
- Rise time < 10 ms, spectral flatness > 0.5, +15 dB.

**Innate habituation.** A transient whose spectral shape is similar (cosine > 0.9) to any transient in the last 10 minutes produces a startle response scaled by exp(−n_similar/3). So typing on the Mac's keyboard, picked up by its own microphone, habituates within a few keystrokes. A single cough may startle, as it would for a body.

**The two-sided seal**, before living:
- the false rate on Seamless train speech ≤ 1 per hour;
- the false rate on a **desk-noise set** (typing, mouse, mug, chair) recorded on the operator's Mac ≤ 1 per hour after habituation;
- a **hit rate ≥ 0.8** on a set of sudden non-speech sounds (clap, drop, door), recorded the same way.

## 4. Smaller fixes

- **κ_b, rectified:** κ_b = λ_b · 72 / E[(⟨w_b, â⟩ − θ_dz)₊ | median warm, present contact], with the expectation under the day-1 prior. It is checked in MT-2's daily simulation.
- **The hazard bound in nats:** the 2-D deviation (|Δμ| ≤ 300 ms, scale ∈ [0.7, 1.4]) gives a per-transition KL from the day-1 gap distribution of at most about 0.64 nats (critique (e)). It is stated as a bound in nats.
- **Rest:** it rises only when the agent speaks more than about 80 % of the time. In ordinary conversation it stays near its setpoint and matters only in monologue. Stated, together with its ablation's limited reach.
- **The LRU's loss:** trained nightly by the same free-energy objective as the other slow parameters (its states feed the predictions of v).
- **L4 power** is computed in the stage-B-style planting pilot before L4 is sealed.
- **Round-3 carry-overs:** the instrument's first-stage threshold F ≥ 10, interior and band-limited dither, and τ_H = 1 s. These are in the hand-off spec.

## 5. Hand-off

If the critique of IS-9 finds no blocking item, the consolidated hand-off is written to research/mechanism/to-test/internal-state.md. It holds:
- the derivation (P1–P4 across rounds 3–7);
- the training spec (round 5 §8 plus rounds 6–7 changes);
- the measurement spec (MT-1, MT-2, MT-4, MT-5, MT-7, MT-8, L-pilot, L1, L2, L4, and L3 as an observation; MT-6 and MT-10 for (b) only).

It is **marked as waiting on Q-IS1 and Q-IS2**.
