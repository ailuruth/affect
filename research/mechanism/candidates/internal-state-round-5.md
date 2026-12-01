# Internal-state candidates, round 5: IS-7 = IS-6 with the round-4 critique's fixes (2026-12-01)

**Answers:** critique-internal-state-round-4.md, its ranked fixes 1–9.
**Base:** IS-6 (internal-state-round-4.md), which IS-5 (round-3) underlies. Both hold wherever this file does not replace them.
**Checks:** analysis/is5-checks/round5.py (synthetic numpy; checks, not evidence).

**The operator's Q-IS1 (report 16) is open.** Option (b), a longer-horizon value with a capped tilt, is written as the default, switchable to (a) or (c) by his answer (§1).

---

## 1. The choice value (fix 1; default = Q-IS1 (b))

**The problem.** IS-6's one-step value G over 3 s moves choices by about 10⁻⁴ L. The cap was right; the value under it was too myopic.

**The value.** The agent learns a **homeostatic value** of its own needs:

  V(x) ≈ E[Σ_{τ≥0} γ_V^τ (D(δ_τ) − D(δ_{τ+1})) | x],

that is, discounted drive reduction (Keramati and Gutkin), with γ_V per tick set for an effective horizon of about 10 minutes (γ_V = 1 − 1/6000). It is learned by linear TD(λ) on the state features [s_t ; δ_t] online, consolidated nightly. Linear on-policy TD converges (Tsitsiklis and Van Roy 1997, to be read in the original before the hand-off cites it).

**The choice rule.**

  log q(a) = log E₀(a) + h(a) + clip((Q(a) − Q̄)/τ_V, −L/2, L/2) + const,

with Q(a) the one-step prediction plus γ_V V(next state) under the transition model. A choice that brings the agent toward relief later, such as warm contact, now gets its value.

**What still holds:**
- **The value ceiling,** V ≤ D(δ_0) for any policy and any γ_V < 1 (Keramati; Laurençon; Metoyer).
- **The rate identity** P2 (ii), unchanged: it is a property of the need dynamics.
- **The fading pull:** at δ_b = 0 the bond part of V is 0 and cannot be raised.
- **The per-choice bound:** |Δ log-odds| ≤ L + 2L_E. The need tilt is clipped at ±L/2 per option, so the difference between two options is at most L.

**The operator's switch:**
- (a) τ_V → ∞ (needs inert on choice; they still shape expression through s, δ and the reflexes);
- (b) L = 2 nats (default);
- (c) L = 4 nats.

**The expected-surprise term** from IS-5 §1 is clipped at ±L_S/2 per option, with L_S = 0.5. It is computed under frozen beliefs. The total per-choice bound is L + L_S + 2L_E.

## 2. Liveness, rebuilt so it cannot be gamed (fix 2)

**The statistic.**
- For each yield the agent chooses at time t_c, an innate, **causal, positive-only** jitter j ~ U(0, 200 ms) is drawn **after** the choice. The actual yield happens at t_c + j.
- His speech onset o is recorded. The test regresses (o − t_c) on j over the session's answered yields.
- **A live partner responds to the actual yield, so the slope is about 1. A replay follows its own schedule, so the slope is 0, whatever t_c the agent chose.** Choosing when to yield cannot move the slope, because the slope is measured against j, which is not chosen. That closes the critique's gaming route (slope 1.0 with chosen-yield locking).
- **Checked** (round5.py (2), reaction spread 0.3 s):

  | Answered yields | Live detected (z > 2.3) | Replay judged live |
  |---|---|---|
  | 30 | 0.34 | about 0.02 |
  | 100 | **0.81** | about 0.02 |
  | 300 | 1.00 | about 0.02 |

  With U(0, 400 ms): 0.85 at 30 yields, at twice the delay. **A typical 30-minute conversation has 100–200 answered yields.**

**What this gives:**
- **Liveness is established within about one conversation, not within minutes.** Stated plainly.
- **The jitter's cost:** a mean +100 ms on yields. This is reported on Full-Duplex-Bench's latency rows (MT-9).
- **Backchannels are not jittered:** they give no evidence, because he keeps talking.

**The switching latent.**
- **Asymmetric:** live → replay at h_LR = 1/(8 h); replay → live at h_RL = 1/(5 min).
- So **quiet listening** (no answered yields) **keeps P(live) high**. It drifts toward replay only at the slow h_LR, and it is restored by any answered yield.
- P₀(live) = 0.95 at session start.

**Scope, stated.** The agent cannot itself cause a replay. Replays matter only for the L3 test (an experimenter's double video) and for an adversarial partner. That is why detection within a session, not minutes, is acceptable. L3 uses replays of at least 30 minutes, and the 1-s delay probe.

**MT-3 is withdrawn.** Seamless recordings contain no jitter (critique). Liveness is tested only live (L3).

## 3. Memory: slow heads only; short timescales in a stable recurrence (fix 3)

**The problem.** At d_k = 256, a head needs horizon ≫ d_k/β_h. Heads of 10 s and 2 min cannot meet that with any Σβ ≤ 0.1. IS-6's step rule put 92 % of the step on them, and the memory then fitted about 10 % of the map.

**The replacement.**
- **The delta memory keeps two heads:** 30 minutes (β = 0.05) and 8 hours (β = 0.03), plus the nightly W (days).
- **Checked** (round5.py (1)): at d_k = 256 the sum fits **0.97** of the target map after 30 minutes. The head shares move toward the slow head over 8 hours (0.48/0.52 → 0.14/0.90), as P3 predicts.
- **Seconds-to-minutes context** comes from a **stable selective state-space recurrence** u_t (LRU-parameterised, |λ| < 1 by construction; notes/orvieto-2023-lru.md), d_u = 64, which takes the same inputs. It enters the keys, the queries and s_t.
  - **Bound:** the LRU's stationary norm ≤ ‖Bu‖/√(1 − r_max²), from its normaliser (Orvieto Prop. 3.3).
  - So P1 is unchanged in form.
- **Novelty is computed on the two slow heads only.** Its floor log(1 + d_k(1 − α_h)) is now valid, since both horizons ≫ d_k: 18000 and 288000 against 256.
  - The floor for the 30-minute head is log(1 + 256/18000) ≈ 0.014 per tick.
  - λ_nov is set at 1.5 × that floor's intake.

## 4. T_j: a slow baseline, so sustained warmth is kept (fix 4)

- **Location and scale are per person,** from **all of his past sessions:** median and MAD, consolidated nightly. They are not a 10-minute running window.
- Within and across sessions, a warm stretch stays warm relative to his own long-run baseline.
- **First session:** the population (Seamless) prior, with a 30-minute minimum before the personal baseline takes over.
- **Voice F0:** semitones relative to his long-run median.

## 5. Safety: no reward for making him predictable (fix 5)

**IS-6's error.** exp(−F/F̄) rewarded holding the floor and avoiding yields, i.e. withdrawal from an unpredictable partner.

**Replacement.** The safety deficit rises only with **innate startle events**: physical onsets in his audio and video (a sudden level jump above +12 dB within 50 ms, or a large visual motion onset). These are body-level, not him-level, and not surprise in general. It decays at λ_s toward 0, its innate recovery. **Its intake is time without startle.**
- Nothing he does by being unpredictable in content counts, so there is no incentive to make him predictable.
- His sudden loudness does count, as it would for any body.

## 6. Hazard: a window-odds bound (fix 6)

**Per-frame clip.** The learned deviation of the onset log-hazard from its day-1 fit is clipped per frame at ±L_H/W_on, with W_on = 30 frames (3 s).

**Window bound.** For any 3-s window, the cumulative hazard ratio against day 1 lies in [e^{−L_H}, e^{L_H}]. So P(onset in window) moves by at most a factor e^{L_H} from its day-1 value (this bounds probability and cumulative hazard, not log-odds).

**The two habit priors.** E governs drafts and posture targets; the hazard governs onset. They do not stack on the same choice.

## 7. Dither band (fix 8)

The dither is band-limited to **0.5–3 Hz**: below the 5-Hz Nyquist limit of the 10-Hz tick, and slow enough for his posture to respond. σ_ζ is 5 % of channel range.

## 8. Training spec, completed (fix 9)

| Item | Value | Source or reason |
|---|---|---|
| **needs** | rest, safety, novelty, bond. Vocal effort is merged into rest | fewer free constants |
| δ_max | 1 for every need (scale) | D_max = Σ_i D_i(1) = 4 × ½ = 2 |
| p | 2 | P2 (iv) |
| **rest** | λ_r = 1/(2 h of the agent speaking); intake ι_r = 1 − (own speaking fraction + own motion energy)/2 over the last 10 s; κ_r so that 30 min of quiet clears δ_max | innate. Its body tires when talking |
| **safety** | rises by 0.2 per startle event; λ_s recovery = 1/(5 min) | §5 |
| **novelty** | §3; κ_nov so that 10 min of new topics clears δ_max | habituation |
| **bond** | λ_b = 1/(3 days); κ_b so that 1 h of median warm, live, present contact clears δ_max (ratio ≈ 72) | Liu…Dulac, scaled |
| w_b | innate: face (e_sat projection) 0.4, voice warmth 0.2, gaze-when-not-speaking 0.2, words 0.2 | the operator's list of affiliative signals, equally split beyond the face |
| B's KL ball | KL(N(B, Σ_B) ‖ N(T_j(e_sat), Σ₀)) ≤ 2 nats; Σ₀ = 0.25² I in standardised units | Fix 7 of IS-6 |
| **E₀** | uniform over drafts; for posture targets, the innate reflex prior (per-need, per-channel reflexes as Gaussian targets) | innate |
| h | a per-option table over (draft cluster, posture-target cluster), learning rate 0.01, projected to [−1, 1] | L_E = 1 |
| L, L_S, L_H | 2 (Q-IS1 b), 0.5, 0.5 | sealed |
| γ_V, the TD(λ) λ | 1 − 1/6000 per tick; 0.9 | §1 |
| τ_V | the 90th percentile of \|Q − Q̄\| over day-1 replay, divided by (L/2) | the clip binds rarely |
| memory | two heads: 30 min (β = 0.05), 8 h (β = 0.03); d_k = 256; n_v ≈ 130 | §3 |
| recurrence u | LRU, d_u = 64, r ∈ [0.5, 0.999] | §3 |
| episodic | β = 8; patterns = [key ; value]; μ recomputed nightly from μ·range(b) ≤ β·m_sim; 3 damped CCCP steps per tick; N ≤ 10⁴ | IS-6 Fix 3; compute about 3 × 2·N·d ≈ 2.3 × 10⁷ multiply-accumulates per tick, about 5–10 ms on the CPU |
| H kernel | per channel, lags 1–10 ticks (τ_H = 1 s) | IS-6 Fix 5 |
| warmth latency prior | log-normal, median 2 s, 90 % range 0.5–8 s. It is the prior on the lag between the agent's acts and his warmth response in a's dynamics (the contingency kernel Γ inside a), **not** the liveness test | IS-6 |
| presence | π^p = 1 if face detected with confidence ≥ 0.5 in the last 2 s or voice activity in the last 5 s; P₀ = 0.5 | innate (a sensor fact) |
| liveness | §2 | |
| θ_dz | 2 posterior sd | |
| s_t | [Σ_h M^{(h)} q^{mem} (n_v) ; X_valᵀ softmax(·) (n_v) ; u_t (64)] ≈ 324-d | definition fixed |

**Fitted on Seamless (train, in fold), as day-1 priors only:** the emissions of a (with its scale fixed by w_b only once living ties a to δ_b), the hazard and codebook, ρ (a's AR), T_j's population prior. **Everything else is innate or lived.**

## 9. Measurements (changes)

- **MT-3** is withdrawn (§2).
- **MT-9 (published):** Full-Duplex-Bench v1 and v1.5 latency and backchannel rows, with and without the yield jitter. This states the jitter's cost.
- **MT-10:** the value's horizon. In simulated living, the share of choices whose tilt exceeds L/4 in bond deficit is predicted at ≥ 0.2 under (b) and about 0 under (a). Sealed.
- MT-1, MT-2, MT-4 to MT-8 and L1–L4 are as IS-6. L3 uses replays ≥ 30 min.

## 10. What remains open

- **Q-IS1 and Q-IS2** (report 16).
- **The TD convergence citation** must be read in the original before the hand-off.
- **The reaction spread in real turn-taking** (0.3 s was assumed) sets the liveness detection time. It is measured live.
