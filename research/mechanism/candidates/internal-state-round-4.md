# Internal-state candidates, round 4: IS-6 = IS-5 with local fixes (2026-12-01)

**Answers:** critique-internal-state-round-3.md and its nine ranked fixes; the critique says none of them needs a new design. **Base:** IS-5 (internal-state-round-3.md) holds wherever this file does not replace it.

**New numerical checks:** analysis/is5-checks/round4.py, plus the three earlier scripts. Every number below marked "checked" comes from those scripts. They are synthetic, so they are checks, not evidence about people.

---

## Fix 1. Per-choice habit bound, and the temperature

**What was wrong.** A KL ball KL(E‖E₀) ≤ L_E bounds an average, not a per-choice log-ratio. With two options the log-odds can grow without bound at KL ≤ 0.69 (the critique's counterexample).

**The replacement: a max-divergence (oscillation) constraint, enforced per option.**
- The learned habit prior is parameterised as log E(π) = log E₀(π) + h(π), with h(π) clipped to [−L_E, L_E] (h is learned by the free-energy gradient, then projected).
- The **onset hazard and the move codebook**, A′'s retained part (the second habit the critique found), are put under the same constraint. Their learned deviation from their day-1 population fit is clipped per option and per frame, at log-hazard ±L_H.
- **Bound.** For any two options a and a′:
  |log q(a) − log q(a′) − [log E₀(a) − log E₀(a′)]| ≤ L + 2L_E (habit) or L + 2L_H (hazard).
  Here L is the need tilt (below). This is a per-choice bound, not an average.

**The temperature, with the sum over needs:**
- D_max = Σ_i D_i(δ_max,i), and Γ_h = (1 − γ^{T_h})/(1 − γ);
- τ = Γ_h D_max / L.

**Typical tilt.** The critique's worked example puts the typical tilt at only 0.5–2 % of L, which leaves the needs nearly inert. **IS-6 sets L, not τ, as the design parameter, and seals a typical-tilt target:** at the median deficit of the most deficient need, the tilt is ≥ L/4. With p = 2 that needs δ_median/δ_max ≳ 0.5 in typical deficit. The training spec (§9) sets δ_max accordingly. Whether needs this strong are wanted is **for the operator** (report 16).

**The §1/§3 q(π) inconsistency.**
- §1's q(π) ∝ E exp(−G/τ − expected surprise) is the full form.
- §3 drops the surprise term, which is valid when the expected surprise is equal across options.
- IS-6 keeps the full form, and states that the surprise term is computed under **frozen beliefs** (Fix 2).

## Fix 2. The contingency gate, rebuilt: liveness from turn-taking, probed by unchosen jitter

**What failed.**
- λ_j was fixed per partner, so a replay of a known face satiated.
- There was no Occam term.
- Warmth-contingency misses calm partners. **Checked:** with exogenous probes and a proper Bayes factor (a Gaussian prior on Γ), a 1-sd warmth response is detected in 95 % of runs in 5 minutes. **0.3 sd and 0.1 sd are never detected**, and with the Occam term they read as evidence **for** replay (log BF median ≈ −5).
- An agent that times its chosen acts to a remembered replay can pass as live (log likelihood ratio 79).

**Replacement.**
- **Liveness is separated from warmth.**
  - λ_t ∈ {live, replay} is a **switching latent per session**, with switching hazard h_λ = 1/(30 min) and a prior P(live) = 0.95 at session start.
  - Its evidence is **conversational contingency**, not warmth: a live partner's speech onsets lock to the agent's **actual** turn-yields and backchannels.
- **The probe is unchosen.**
  - An innate jitter ζ^{yield} ~ U(±400 ms) is added to every yield and backchannel time. It is drawn after G has chosen, so G cannot time it.
  - The test regresses his onset times on the **jittered** yield times. A replay's onsets follow its own schedule and are uncorrelated with ζ^{yield}. A live partner's onsets lock to it.
  - **Expected evidence per yield** for a live partner: about KL(Bern(0.6) ‖ Bern(0.05)) ≈ 1.1 nats, from typical turn-taking rates (onset within 1 s of a yield). So **a handful of exchanges suffice, whatever his warmth.** To be checked on Seamless (MT-3, below).
- **The timing attack is closed.** The test uses only the jitter, which G does not choose, so timing chosen acts to a remembered replay gives no evidence.
- **Beliefs are frozen in G's rollouts.** P(live) and θ_dz are held at their current values when G evaluates options. The agent gains nothing by acting to change its own beliefs. The critique's "value from changing its own beliefs" is removed.
- **Warmth contingency stays inside a,** not in the gate. A calm partner who is live gives intake in proportion to his (small) warmth plus his attention and words. That is correct: calm warmth counts by its amount, not by passing a threshold test.
- **What L3 keeps.** The double-video test with a 1-s delay probe, and the Rochat, Neisser and Marian (1998) infant replication protocol as the reference design, to be read in the original before citing.

## Fix 3. Bounded episodic bias

**Bound:** μ · range(b) ≤ β · m_sim, where m_sim is the median similarity margin (1 − the second-best cosine) of the store.

**Checked** (round4.py, N = 200, d = 16, β = 8):

| μ · range(b) | retrieval accuracy |
|---|---|
| 0 | 0.99 |
| 2.8 (≤ β·m_sim = 3.0) | **0.97** |
| 5.6 | 0.82 |
| 11 | 0.42 |
| 22 (IS-5's setting) | 0.16 |

So within the bound, the present situation decides which episode is recalled, and the need bias only breaks near-ties.

**What reads the retrieval.**
- j* and ξ* feed Claude's snippets and the s_t read, and through s_t the hazard and form heads.
- They **do not** feed G's predicted δ directly: G uses the memory heads.
- If a later version lets ξ* feed G, an optimism term must be added to P2. That is stated, not done.

**A3 is restated.** Remove δ from q^{epi} **and** set μ = 0. The predicted effect is that the basin-occupancy dependence on δ falls to the shuffled-bias null.

**The basin criterion is no longer tautological.** Affective structure is claimed only where a basin's δ-dependence exceeds a **shuffled-bias null**: the same store with b permuted across episodes.

## Fix 4. The memory section, corrected

- **Small-step condition.** P3's fixed point holds for Σ_h β_h ≲ 0.1. At Σβ = 1.2 (IS-5's setting) a_memory.py was **58 % from the predicted fixed point**, and IS-5 did not report it. At 0.1 the gap is about 10 % (critique). The training spec uses Σβ_h = 0.08.
- **The key-width rule is withdrawn.** It was worse than full-width keys in every test.
- **Per-head steps instead:** β_h ∝ (1 − α_h), so that each head's effective horizon-weighted step is equal and the sum stays within Σβ ≤ 0.1.
- **The stability condition Σβ_h < 2 is a worst case** for exactly repeated keys. It is moot at Σβ = 0.08.

## Fix 5. Invariance restricted to its premises

**The claim.** ∂â_t/∂c_{t−τ} = 0 for τ ≤ τ_H holds when all of the following hold:
- the return is linear and not gated;
- Ĥ = H and Â = A;
- R ∘ Ren is inverted exactly on the readable subspace.

**Stated residues:**
- **A warmth-gated return** (he mirrors more when warm): 38 % of A1's self-intake survives in simulation (critique).
- **Gaze capture** by the agent's own expression is not modelled.
- **A s and B ā_j are equivalent intercepts.** His mean warmth can sit in either, so ā_j is fixed by the person-normalisation in T_j and A is constrained to zero mean per person.

**The instrument's conditions:**
- **first-stage relevance** (his posture must respond to the dither), checked online: if the first-stage F statistic is below 10, Ĥ is not updated;
- **amplitude linearity;**
- **dither interior to 𝒞** (not at the limits);
- **dither band-limited to 2–8 Hz,** above most deliberate expression.

**τ_H = 1 s is the stated boundary** between reflection (explained away) and warmth (kept). His genuine warmth within 1 s of the agent's own display is treated as reflection. The cost is stated, and it is the price of non-gameability. L3's delay probe measures it.

## Fix 6. Novelty and safety

- **Novelty uses the full, unnormalised precision** P^{(h)} = α_h P^{(h)} + k kᵀ, kept as a rank-32 plus diagonal approximation. The diagonal form missed rotated novelty.
  - ι_novelty = log det(I + kᵀ (P^{(h)})^{-1} k), the information a key adds. It habituates as P grows and refills as α_h decays it.
  - **The steady floor:** for a stationary key stream, ι_novelty → log(1 + d_k(1 − α_h)) per tick. The novelty leak λ_nov is set at that floor's intake, so that a stable, familiar world keeps the novelty need near, not at, zero.
  - **Self-fillability is stated:** the agent can raise novelty intake by changing topic. That is bounded by (ii) and by the per-choice bound, like the bond. It is a feature, curiosity, within satiation.
- **Safety intake** is the absence of large surprise: ι_safety = κ_s · exp(−F_t / F̄), where F̄ is the running median free energy. Large surprise (startle) raises the safety deficit, and calm restores it. No signal from him is singled out, so it is not partner-reading.
- **Needs that read him:** bond (through a) and safety (through F, which includes him). Σλ over these is reported in the training spec.

## Fix 7. The anchor and its limits

- **The KL ball on B:** KL(N(B, Σ_B) ‖ N(T_j(e_sat), Σ₀)) ≤ L_B, with L_B = 2 nats.
- **w_b is innate:** the weighting of a's channels in bond intake.
- **The anchor is a mouth-smile read today.** Through the avatar, the face channel reads back only a mouth smile (a full smile at 0.36; AU6 at 0.00). So **L1 (sad and engaged) depends entirely on the gaze and words emissions.** If they are learned weakly, L1 fails by construction. This is a knife edge, and it goes to the operator (report 16): improve the face's readable range, or accept that attention and words carry the sad-and-engaged case.
- **T_j, one definition:**
  - per channel, his running median and MAD over a window of **10 minutes**, mapped affinely onto the agent's channel range;
  - voice F0 in semitones relative to his session median;
  - updated online, and consolidated nightly per person.

---

## 8. Ablations (adds to IS-5's A1–A8)

| Ablation | Predicted effect |
|---|---|
| A9, L_E and L_H → ∞ (no per-choice habit bound) | tilted choices accumulate. The habit drift metric (MT-4) grows over living days |
| A10, μ above the bound | retrieval accuracy falls (the table above); snippets become need-driven rather than situation-driven |
| A11, θ_dz → 0 | intake from noise (the empty-chair test, MT-5), about 0.4σ per tick |
| A12, the yield jitter off | liveness cannot be tested, so a replay satiates after a session's prior (L3 fails) |
| A13, σ_ζ → 0 (no dither) | H is not identified, and A1's effect returns |
| A14, the latency prior narrowed to < 1 s | slow, calm partners' warmth is misattributed as reflection. Intake falls for them |

## 9. Training spec (constants, values and sources)

| Constant | Value | Source |
|---|---|---|
| Δ (tick) | 100 ms | the turn model's frame |
| needs | rest, safety, novelty, bond, vocal effort | innate (§6) |
| p (drive exponent) | 2 | P2 (iv), the smallest giving a fading pull |
| δ_max, λ_i, κ_i | λ_b = δ_max/(3 days); κ_b set so that 1 h of median contact clears δ_max (ratio ≈ 72) | Liu…Dulac (plateau about 5 days; 1 h satiates), scaled to a human day; **sealed before living** |
| H (memory heads), α_h | 4; horizons 10 s, 2 min, 30 min, 8 h | the timescales of a turn, a topic, a conversation, a day |
| β_h | ∝ (1 − α_h), Σβ_h = 0.08 | Fix 4 |
| d_k, n_v | 256, about 130 | P3's design condition: horizon ≫ d_k/β for the slow heads |
| T_h, γ | 30 ticks (3 s) for posture and onset; one turn for drafts; γ = 0.97 | the horizon of a reply |
| L, L_E, L_H | L = 2 nats, L_E = 1, L_H = 0.5 | sealed. The operator decides the strength of needs (report 16) |
| μ, β (episodic) | β = 8; μ from the bound μ·range(b) ≤ β·m_sim | Fix 3 |
| N (episodic) | ≤ 10⁴, appended at most once per 2 s of lived novelty above the floor, merged nightly | compute |
| θ_dz | 2 posterior sd | Fix 2 / IS-5 |
| σ_ζ (dither) | 5 % of each channel's range, band 2–8 Hz | Fix 5 |
| ζ^{yield} | U(±400 ms) | Fix 2 |
| liveness | h_λ = 1/(30 min); P₀(live) = 0.95 | Fix 2 |
| warmth latency prior | log-normal, median 2 s, 90 % range 0.5–8 s | Fix 2 and A14 |
| T_j window | 10 min | Fix 7 |
| ρ (a's AR) | 0.98 per tick (about a 5-s timescale) | Seamless (the autocorrelation of reader warmth-like channels), population prior |
| L_B | 2 nats | Fix 7 |

**Definitions.**
- s_t = [Σ_h M^{(h)} q^{mem} ; Xᵀ softmax(·)] ∈ ℝ^{n_v + d_k + n_v} (about 520).
- The value horizon h_v = 2 s, while the next-utterance value uses the next segment's e64 when it ends.

**Compute.** About 0.2 M multiply-accumulates per tick for the memory, about 12 M for the settle, and a few ms on the CPU. About 20 MB.

**Where it is fitted:**
- day-1 population priors (emissions, hazard, codebook, ρ, T_j's form) on Seamless train, in fold;
- everything else lived.

## 10. Measurement spec (adds to IS-5 §7)

- **MT-1** (M6 harness, IS-6 in the n_t slot), with **pilot power by planting** as M6's stage B does, before any real arm. Arms:
  - C2 and the generic online-memory arm (EvolvingAvatar);
  - A2, A3, A6;
  - the leaky integrator of his smile.
  - Superiority rows.
- **MT-3, liveness on Seamless:** the per-yield evidence for real dyads (live), against a time-shifted partner (replay), using the recorded yields with synthetic jitter added. It checks the 1.1 nats per yield and the detection time, offline.
- **MT-4, habit and hazard drift** (simulated living plus real living): the distribution of h(π) and of the hazard deviation over days, against L_E and L_H.
- **MT-5, the empty chair:** intake with nobody present, and with a still photo. The prediction is 0 (the presence gate, the liveness test and the dead zone).
- **MT-6, near session end:** does the agent prolong or end sessions as its bond deficit varies? The prediction is no systematic prolonging (frozen beliefs, P2 (ii)). Measured in living.
- **MT-7, the human-domain inversion residual:** the reconstruction error of his posture through T_j and the readable subspace, against an avatar-to-avatar baseline.
- **MT-8, the derived prediction "silent relief reflex while sated":** when δ_b is at the floor, his smile produces no satiety display (no relief, so no reflex). The face is quieter to his warmth when sated. A testable signature of the satiation design.
- **Living L1–L4** as IS-5, with L3 as in Fix 2.

## 11. Citations added

Forssell and Ljung (closed-loop identification); Blakemore, Wolpert and Frith (efference copy); Mattar and Daw (prioritised replay); Zhang and Berridge (incentive salience); Juechems and Summerfield; Heyes (associative sequence learning); Murray and Trevarthen, with Rochat, Neisser and Marian 1998 and Henning and Striano (the double video); the 03:52Z L25 correction. **All are to be read in the original before the hand-off cites them** (reading round 8, small).

## For the operator (report 16)

1. **How strongly should needs move choices?** L = 2 nats is the cap; the target is ≥ L/4 at a typical deficit.
2. **The sad-and-engaged case** rests on gaze and words while the face reads only a mouth smile. Improve the face's readable range, or accept it.
