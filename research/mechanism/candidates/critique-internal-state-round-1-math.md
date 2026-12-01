# Critique of internal-state round 1: the mathematics (2026-12-01)

**What this checks:** candidates/internal-state-round-1.md (IS-1 P1–P4, and IS-2), against problem-internal-state.md and candidates/internal-state-obligations.md.
**Who wrote it:** an independent critic, not the author of the candidates.

**The test applied to every derivation:**
- Is it correct?
- Does it really constrain the design, as the operator asked ("the mathematics must constrain the design, not decorate it")?

**Numerical checks** were run from a scratch script outside the repository. The figures quoted below come from it:
- the delta-rule mean fixed point;
- the read when heads are summed;
- the positive-part bias;
- the closed-loop bias of the mirror-return regression.

## Verdicts at a glance

| Derivation | Verdict | One line |
|---|---|---|
| P1 boundedness | **holds with fix** | The bound is right up to a √n_b factor. The delay does not matter. "Input-to-state stable" is not justified and is false for δ. W is not covered. 𝒞 must be convex. |
| P2 (i) value ceiling | **holds, but decorative as written** | Under one-step valuation the ceiling is trivial. The telescoping matters only for learners that use discounted returns. |
| P2 (ii) rate ceiling | **holds with fix** | It is an inequality, not an equality, and it bounds *relieving* intake, not *sought* intake. It says nothing about which channel fills the need. |
| P2 (iii) mirror-return discount | **fails as stated** | The regression is biased under feedback (simulated Ĥ = 1.40 against a true 0.3). The "share" form is not the residual. The positive part adds a noise floor of intake. The window is shorter than h_v. There is no voice-echo path model. |
| P2 (iv) fading pull | **holds with fix** | Correct for p_b > 1, but p_b > 1 is not *forced* by satiation (the floor already satiates), and p_b near 1 barely fades. |
| P3 online fixed point | **holds with fix** | The algebra is right (confirmed numerically to 0.1 %), but the ridge reading omits a 1/α factor. It is a regression only for heads whose horizon is ≫ d_k/β ticks. **Summing independently trained heads inflates the read** (simulated slope 1.74 with 3 heads). |
| P3 Brouwer | **holds with fix** | The map and the compact set are right. Continuity needs soft retrieval and soft hazards, plus an assumed continuous stationary law of the human-in-the-loop chain. |
| P3 Borkar for W | **fails as cited** | The online step is constant (no Robbins–Monro), W and M are not coupled as written, and the regime (decaying or constant) is never chosen. |
| P4 identifiability | **holds with fix** | ẑ^p is identified only as a projection onto the avatar's reachable manifold (domain gap). U is not identifiable from Seamless, because its input ĝ is unobserved there. |
| IS-2 energy | **holds with fix (CCCP), fails in detail** | CCCP and monotone descent survive the linear tilt. Ramsauer's [0, 2M²] bound and theorems 3–5 do not. The tilt has the **wrong sign**. The energy has **no input term**. |

---

## P1. Boundedness and "input-to-state stability"

**The Frobenius bound with the delayed update is correct in form.**
- With k′ = k_{t−h_v}, ‖k′‖ = 1 and β ∈ (0, 1], ‖I − βk′k′ᵀ‖₂ = 1. So ‖M_{t−1}(I − βk′k′ᵀ)‖_F ≤ ‖M_{t−1}‖_F.
- ‖v_t k′ᵀ‖_F = ‖v_t‖₂.
- **The delay is irrelevant to the bound:** it uses only ‖k′‖ = 1, whichever tick the key came from. The bound even survives β ∈ (0, 2), because the operator norm is still ≤ 1.
- **One correction.** v is clipped *componentwise* to [−V, V] in ℝ^{n_b}, so ‖v‖₂ ≤ V√n_b, not V. The bound is sup_t ‖M_t^{(h)}‖_F ≤ α_h^t ‖M_0‖ + βV√n_b/(1 − α_h).

**The bound is vacuous for the slow heads, and nothing should rest on it.**
- At 10 Hz a "days" head has 1/(1 − α) ≈ 10⁶ ticks, so the bound is about 10⁶ βV.
- The useful size statement is the P3 mean, which is ≤ β‖C_vk‖/(1 − α) for the same reason.
- That is fine for boundedness. But no downstream claim should use the P1 number as a scale, for example a temperature or a clip.

**"Each part is Lipschitz, so the system is input-to-state stable" is a non sequitur, and false for δ.**
- Lipschitz continuity does not imply ISS.
- δ is a saturated pure integrator, with no contraction. Two δ trajectories under the same intake never converge unless one hits a clip. Under zero intake, δ goes to δ_max, not to an equilibrium the inputs perturb gracefully.
- What is true:
  - **(a)** the whole state is uniformly bounded whatever the inputs (bounded-input, bounded-state by saturation and normalisation), which is stronger than needed for boundedness;
  - **(b)** M and z are **exponentially incrementally stable for a given key/value/target sequence** (moduli α_h and ρ);
  - **(c)** in **closed loop** the keys and values are functions of the state, through acts, drafts and the partner. So (b) does not give incremental stability of the closed loop. Behaviour can be multistable or even chaotic while staying bounded.
- Say (a)–(c) instead of "ISS". It is the honest claim and it constrains the design as much as the false one did.

**The posture stays in 𝒞 only if 𝒞 is convex and z_0 ∈ 𝒞.**
- A convex combination of two points of a non-convex set can leave it. Coupled blendshape limits, or joint face–prosody limits, need not be convex.
- **Fix:** take 𝒞 to be a box or a polytope.
- The convex update does not enforce rate limits. It gives |z_t − z_{t−1}| ≤ (1 − ρ)·diam 𝒞, which satisfies an actuator rate limit r only if (1 − ρ)·diam 𝒞 ≤ r. Otherwise project onto 𝒞 ∩ B_∞(z_{t−1}, r). That set is convex, so the invariance argument still holds.

**W, U and the hazard are not covered.**
- **W.** The nightly delta rule is LMS **without decay**. With a constant η and bounded, non-persistently-exciting regressors, it is exposed to classical parameter drift: an undecayed gradient law driven by a bounded disturbance can drift in poorly excited directions (adaptive control's reason for σ-modification).
  - P1 needs either a leak on W, which the Benna–Fusi chain gives **only if** its last variable leaks, or a projection.
  - State which one is used.
- **U and the hazard.** Their parameters cannot unbound the state, because Π_𝒞 and the probabilities are bounded. But ĝ enters the draft score through D_i(δ_i + ĝ_i). **The score must clip δ + ĝ to [0, δ_max]**:
  - otherwise D is evaluated off its domain, since δ^p with δ < 0 and non-integer p is undefined;
  - and P2 (i)'s per-choice ceiling D(δ) holds only with the clip.
- **Units.** v is in σ-units, so the score must use δ + σĝ.

**Does anything in the closed loop escape the bound?**
- **In magnitude, no.** Draft selection outputs an index, the hazard outputs a probability, keys are normalised and values clipped.
- **What escapes is the satiation guarantee, not the state bound.** See P2 (iii) and the "other channels" point under P2 (ii).

**Verdict: holds with fix.**

---

## P2. Bond satiation

### (i) The value ceiling

- **The telescoping identity is correct:** Σ_{t≥0} γ^t (D_t − D_{t+1}) = D_0 − (1 − γ)Σ_{t≥1} γ^{t−1} D_t ≤ D_0, for bounded D and γ < 1.
- **But IS-1 does not value choices by discounted returns.** It values each draft by the **one-step (h_v-horizon) predicted drive reduction**, Σ_i [D_i(δ_i) − D_i(δ_i + ĝ_i)].
  - For that valuation the ceiling is immediate: D(δ) − D(clip(δ + ĝ)) ≤ D(δ), with no telescoping needed.
  - The telescoping becomes load-bearing only if some learner in IS-1 uses a multi-step return: the hazard's onset policy, U's "successful regulation" target, or a future planner. None of these is specified. Say which learners are one-step, and apply (i) to the others explicitly.
- **What the ceiling buys is that drafts tie once they would over-satiate.** Any draft whose predicted relief reaches δ_b scores exactly D_b(δ_b). The agent therefore has **no preference among levels of partner expression beyond the deficit**. That is the real content of "no runaway", and it is correct.
- **What it does not buy is a bound on how strongly the agent prefers eliciting drafts *while in deficit*.**
  - The per-choice ceiling ≤ log K nats is not a constraint: every choice among K options carries at most log K nats.
  - The real bound is the softmax temperature τ. The log-odds tilt toward the most bond-relieving draft is ≤ [D_b(δ_b) − D_b((δ_b + ĝ_b^{worst})₊)]/τ ≤ D_b(δ_max)/τ.
  - **Fix:** choose τ ≥ D_b(δ_max)/L for a stated maximal tilt of L nats. This is the line that actually constrains the design. Today τ is unspecified.

**Verdict: holds.** It needs the τ line and a statement of which learners are multi-step.

### (ii) The rate ceiling with the floor clip

**The summation has two clips, not one.**
- With U_T ≥ 0 for what the **top** clip absorbs (leak arriving at δ_max):

  δ_{b,T} − δ_{b,0} = λ_b T − κΣι_tΔ + C_T − U_T.

- So (1/T)(κΣιΔ − C_T) → λ_b − lim U_T/T.
- **Relieving intake ≤ λ_b, with equality iff the fraction of time at δ_max goes to 0.** With an absent or unresponsive partner it is strictly below λ_b.
- Write it as an inequality. That is the direction that matters anyway.

**It bounds relieving intake, not sought intake.**
- Raw intake κΣι can be arbitrarily larger than λ_b T. The floor absorbs the surplus, which has zero value: the agent is **indifferent** to it, not averse.
- So "how much affiliation the agent seeks is bounded by its body" is true only in the sense that relieving intake is bounded and surplus carries no value. **Indifference is weaker than C5's evidence, which says surplus is aversive** (Lee, Chen and Tye 2021: a preferred quantity, with surplus aversive).

**Does the agent value time in deficit, and does that create an incentive to elicit faster or harder?** Answered quantitatively:
- **Under the one-step valuation actually used:**
  - The marginal value of extra predicted intake is κh D_b′(post-state).
  - In a responsive dyad, δ_b hovers near the leak-per-horizon scale λ_b h, because relief is quick. The tilt toward eliciting drafts is then ≤ D_b(λ_b h)/τ = (λ_b h)^{p}/(pτ), which is small and **falls** as responsiveness rises.
  - With a withdrawn partner the tilt rises to its cap, D_b(δ_max)/τ. This is the real social risk: **pestering a sad partner for smiles.** The design limits it in two ways, which should be stated as such:
    - by τ;
    - by extinction, because M learns that no draft relieves, so ĝ_b equalises across drafts and the *differential* pull vanishes.
- **Under any discounted multi-step learner:**
  - The optimum minimises Σγ^t D_b(δ_t). The difference between "top up continuously" and "let δ rise to δ̄ and then refill" is ≤ D_b(δ̄)/(1 − γ).
  - So there is an incentive to keep affiliation **flowing at rate λ_b**, a trickle. There is no incentive to raise its level.
  - The incentive is second-order near satiation, (δ̄)^p, and bounded by D_b(δ_max)/(1 − γ).
- **So the answer:** yes, there is an incentive to elicit sooner and more intensely *within* a deficit episode. It is bounded by D_b(δ_max) per choice, or by D_b(δ_max)/(1 − γ) per discounted horizon. It shrinks with partner responsiveness and never extends past satiation. That is compatible with Principle 6, but the bound must be **written with τ**, not with log K.

**The rate ceiling says nothing about *which* signals fill the need.**
- That is Metoyer's result: the cap held and the agents wireheaded anyway.
- If any self-caused signal leaks into ι_b, the ceiling still holds, but the need is relieved by the leak. The agent becomes "satisfied, not bonding".
- (ii) is therefore **orthogonal** to gaming. All the anti-gaming weight is on (iii), which is open.

**Other needs reading the partner are not covered.**
- Safety, novelty and rest each have "a fixed function of signals in the agent's own coordinates". If any of them reads ẑ^p (a calm partner face for safety, a surprising expression for novelty), that need is a second, uncapped-by-λ_b route to valuing his expressions.
- The total partner-driven relieving intake is ≤ Σ over partner-reading needs of λ_i.
- State which needs read the partner, and apply (ii)–(iii) to each.

**Baseline-relative intake creates a contrast incentive.**
- ι_b is measured against c̄^p, his slow running baseline. A partner made neutral for a while, then warmed, gives more intake.
- A one-step valuer does not plan this. But a multi-step learner (above) would, and M can learn "after a lull, relief" associations.
- **Fix:** freeze c̄^p over days, or set it from a population neutral posture rather than minutes of his own history. Hedonic adaptation to a uniformly warm partner (sustained warmth absorbed into c̄^p) is a second reason to slow it.

**Verdict: holds with fix.**
- State it as an inequality, about relieving intake.
- Add the τ bound and the other-needs bound.
- Consider a two-sided drive with mild surplus aversion. It makes the rate statement hold for *raw* intake, because the agent then avoids, rather than ignores, surplus. Its risk must be stated: the agent may cool when he is warm and it is sated. Choose the surplus exponent and coefficient so the aversion is weak.

### (iii) The mirror-return discount

This is the load-bearing part of satiation, and it fails as written for five separate reasons.

**1. Ĥ is biased under feedback, so "P3 gives Ĥ → H" is false.**
- P3 gives convergence to the regression C_{ẑ,z}C_{zz}^{−1}. That equals H only if e^{aff} is uncorrelated with the agent's lagged posture.
- In IS-1 it is not:
  - the agent's posture responds to his affiliation, via ĝ and A₀'s satiety display;
  - his affiliation is autocorrelated over seconds.
- This is the textbook closed-loop identification bias. In a minimal simulation (his affiliation AR(1) with ρ = 0.95; the agent responds to him with gain 0.6; true H = 0.3), **OLS gives Ĥ = 1.40**.
- **The bias discounts genuine affiliation, worst in mutual, synchronous warmth**: the healthy ~30 % matching that Feldman describes.
- **Fix:** identify H with an instrument the partner cannot cause:
  - a small, known motor dither added to z inside the physical limits (innate motor noise), with Ĥ estimated by cross-correlation of his posture with the dither. In the same simulation the dither instrument gives **Ĥ = 0.296**;
  - or use only posture changes whose cause is internal (efference of A₀ driven by the agent's own need changes uncorrelated with him).

**2. The "share" form is not the residual the result claims.**
- ι_b = ⟨ẑ^p − c̄, e_sat⟩₊(1 − r̂) with r̂ a "share explained" is ill-defined: r̂ can be < 0 or > 1.
- And ⟨a⟩₊(1 − r̂) ≠ ⟨a − Ĥ∗z⟩₊.
- The stated result ("estimates ⟨e^{aff}, e_sat⟩₊") follows only from the **subtractive** form, ι_b = ⟨ẑ^p − Ĥ∗z − c̄^p, e_sat⟩₊.

**3. "Unbiased in the limit" is false because of the positive part.**
- E[(x + ε)₊] > x₊ for any noise ε. For zero affiliation and Gaussian reader noise of s.d. σ_ε along e_sat, the intake floor is σ_ε/√(2π) ≈ 0.40 σ_ε per tick.
- That is a drive-independent K̂ bias: Keramati's Eq. 10 failure, satiation by noise.
- If κ·0.40σ_ε ≥ λ_b, **the bond need never builds**.
- **Fix:** smooth before rectifying (σ_ε shrinks as 1/√window). Then apply a dead zone at a few σ, or subtract the known bias.
- MS-1 should report the noise-only intake rate against λ_b.

**4. The window is too short, and the kernel is linear.**
- H has support ≤ 1 s, but h_v (the horizon over which relief is credited to the situation, and over which U learns "posture changes followed by relief") can be longer.
- Any mirror or contagious return arriving in (1 s, h_v] is credited as genuine. Smile return and laughter contagion often take a beat.
- **U is exactly the learner that will find this.** It learns posture changes that were followed by relief, which is Metoyer's self-fill learned by the motor map.
- **Fix:**
  - the support of Ĥ must be ≥ h_v and learned;
  - his mirror return is context-gated and nonlinear (Hess and Fischer), so a linear Ĥ leaves a nonlinear self-caused residual. Use a small nonlinear return model, still trained with the instrument.

**5. The voice channel has no stated path model, and an echo route exists.**
- r̂^{voice} is named but not modelled.
- More concretely, imperfect acoustic echo cancellation puts Kokoro's own warm prosody into his microphone. The reader then reads the agent's own warmth as his.
- That is Metoyer's detector-reads-own-output case (§(c)).
- **Fix:** subtract the efference copy before the reader, compute voice intake only when he is the active speaker (his VAD on, the agent silent), and put an own-echo sham probe in MS-1.

**What is deliberately not discounted is defensible, but must be bounded by τ.**
- Words, jokes and acts at longer latency are not discounted. That is bonding, as the candidate says.
- But IS-1's draft score is *literally* a function of his predicted face, passed through D. So the only thing separating it from K4b's forbidden "scoring by predicted effect on his face" is the D(δ) wrapper.
- Under narrowed L25 that is allowed **only because the tilt is bounded**: the τ line in (i).
- The flattery residual should be reported against that bound, not against log K.

**Verdict: fails as stated.** It holds with fixes 1–5, and it remains the open hard part. P2 (ii) does not rescue it.

### (iv) Fading pull

- Correct in substance. With the one-step score, the derivative is κh D_b′(post-state), evaluated at clip(δ + ĝ), not at δ. It goes to 0 as the post-state goes to 0, iff p_b > 1.
- **Two corrections.**
  1. **p_b > 1 is not forced by satiation in IS-1.**
     - With the floor clip and no drive-independent bonus, p_b = 1 gives a constant pull that drops to zero when the post-state reaches 0. That is satiating, just not graded.
     - Keramati's n > m argument concerns a bonus T, which IS-1 does not have. It would acquire one only through a biased K̂, such as the noise floor in (iii) 3.
     - The honest reasons for p_b > 1 are:
       - graded deprivation potentiation (Keramati Eq. 7);
       - robustness to a residual K̂ bias, which gives bounded overshoot rather than runaway.
  2. **Fading needs p_b ≥ 2 to be meaningful.** D′ = δ^{p−1}: with p = 1.2, D′(0.01) = 0.40, so the pull has barely faded at 1 % deficit. With p = 2 it is 0.01.
- **Missing obligation (C5, Keramati's corrected Eq. 8).** IS-1's drive is additively separable, Σ_i δ_i^{p_i}/p_i, so ∂r_b/∂δ_j = 0. There is **no cross-need inhibition**: a tired or unsafe agent values contact exactly as much as a rested one. Keramati shows cross-inhibition needs the outer root, D = (Σ δ_i^n)^{1/m} with m > 1. Liu…Dulac show the bond need suppresses feeding. Either adopt the outer root, which keeps P1, P2 (i) and P2 (ii) unchanged, or state that need interaction is left to learning.

**Verdict: holds with fix.**

---

## P3. What learning by living converges to

### The mean fixed point

**The algebra is correct.**
- E[M_t] = αM̄(I − βC_kk) + βC_vk. So M̄[(1 − α)I + αβC_kk] = βC_vk, giving M̄ = βC_vk[(1 − α)I + αβC_kk]^{−1}.
- With i.i.d. unit keys, the time-averaged simulated M matches this to 0.1 %.

**But the ridge reading drops a factor.**
- M̄ = (1/α)·C_vk[λ_r I + C_kk]^{−1}, with λ_r = (1 − α)/(αβ). That is (1/α) × ridge. The simulation confirms the ratio 1/α exactly.
- The factor is negligible for slow heads and 11 % for α = 0.9.

**It is a regression only for some heads.**
- For unit keys in d_k = 256, tr C_kk = 1, so typical eigenvalues are ≈ 1/d_k.
- Least squares needs λ_r ≪ λ_min(C_kk), i.e. a horizon 1/(1 − α) ≫ d_k/β ticks: about 500 ticks (50 s) at β = 0.5.
- The seconds and minutes heads are therefore **shrunk kernel sums** (recency-weighted linear attention), not least-squares predictors.
- Say so. The interpretation "best linear prediction" holds for the hour and day heads only.

**Misadjustment is not small at the β the candidate allows.**
- For normalised LMS with step β, the excess MSE is ≈ β/(2 − β). That is 33 % at β = 0.5 and 100 % at β = 1.
- If the slow heads are to be read as regressions, choose β ≲ 0.05 for them.

**Independence is badly violated, so use averaging theory instead.**
- At 10 Hz, keys are autocorrelated over seconds: e64 over several seconds, smooth postures.
- The targets v_t = δ_t − δ_{t−h_v} overlap across h_v consecutive ticks (an MA(h_v − 1) process).
- And v_t depends on acts chosen with M during (t − h_v, t], so it is not independent of M_{t−1}.
- The correct tool is averaging for state-dependent Markov noise (Benveniste–Métivier–Priouret; Kushner–Yin). That gives the same mean equation, with C_kk(M) and C_vk(M) taken under the M-induced stationary law. But it needs **small steps**.
- So: small β for any head whose limit is claimed. Fast heads get no limit claim.

**The heads are summed but trained independently, so the read is inflated.**
- Each head runs its own delta rule toward v, while ĝ = Σ_h M^{(h)}k + Wk.
- At convergence every head and W each approximate E[v | k], so the read approaches (H + 1)·E[v | k] minus the shrinkage of the fast heads.
- In simulation with three heads (α = 0.9, 0.99, 0.999), the regression slope of the summed read on the true value is **1.74**.
- This inflates predicted relief, and hence valence, arousal and draft tilt. It also makes "the limit is the least-squares predictor" false for the quantity IS-1 actually uses.
- **Fix:** either
  - train all heads on the **shared residual**, e = v − Σ_h M^{(h)}k − Wk (one delta rule on the summed memory, à la a multi-timescale chain; its fixed point is then a jointly regularised regression and must be re-derived); or
  - read a learned convex mixture of heads.

**The target depends on δ, which is not in the key.**
- v = Δδ includes the leak and the floor: when sated, an affiliative situation yields v ≈ +λh, because the floor absorbs the intake.
- The key has no δ, so M regresses an average over deficit levels. **Affiliative situations are learned as "doing little" in proportion to the time spent sated.** In a good relationship the agent's prediction of what his warmth does decays.
- The regression target is also non-stationary whenever the δ distribution drifts.
- **Fix:** store the **predicted intake** (κΣι over the horizon, before the clip, a body quantity that does not depend on δ) as the value. Compute Δδ through the innate dynamics at read time: δ′ = clip(δ + λh − σĝ_intake).
  - This is exactly Keramati's form, r = D(H) − D(H + K̂).
  - It removes the leak bias, and it makes the stationary-statistics assumption tenable.
  - The values remain "changes in its own body".

**A side correction on attention.**
- "A decayed outer-product memory *is* masked linear attention" (SSD) holds for the additive update, not for the delta rule. DeltaNet is a regression with implicitly orthogonalised keys.
- Normalising φ's output also breaks the random-feature estimate of the exp kernel, and linear attention has no softmax normaliser.
- The claim "approximates softmax attention over the lived past" should be dropped or qualified.

### Brouwer

**The map and the set are right.**
- Take F: M ↦ β C_vk(π_M)[(1 − α)I + αβ C_kk(π_M)]^{−1} on the ball ‖M‖_F ≤ βV√n_b/(1 − α).
- F maps the ball into itself: ‖C_vk‖_F ≤ V√n_b, and the inverse has norm ≤ 1/(1 − α).
- The ball is compact and convex.

**Continuity needs more than "the policy is a softmax".** Everything through which M changes the key and value law must be continuous in M:
- snippet retrieval, today a ranking (top-k is discontinuous, so sample ∝ softmax instead);
- hazard onsets, if thresholded;
- U, which is frozen on this timescale, so that one is fine.

**It also needs an assumption.**
- The closed-loop process (agent, partner, Claude's drafts) must have a unique stationary law for every M, depending continuously on M. For example, a uniformly ergodic Markov representation whose kernel is continuous in M.
- That is an **assumption about the human**, not a property of the design. State it as such.
- If stationary laws are not unique, use Kakutani on the set-valued map.

**What it gives:** the existence of a self-consistent mean, not convergence to it, not stability, and not uniqueness. That is correctly hedged in the candidate. The constraint it adds (soft retrieval, soft hazards) is worth writing into the design.

### Borkar for the nightly W

The citation fails on three counts:
1. **The theorem needs Robbins–Monro steps on both scales.** The online heads have constant β.
2. **W and M are not coupled as written.** W's target is not specified as a residual after M, so there is no fast-to-slow structure to apply it to. If W learns its own error on replayed (k, v), W with η_n = 1/n is a one-timescale stochastic approximation of a strongly convex quadratic. Its limit is the replay-weighted regression, needing only C_kk^{replay} ≻ 0 (or a ridge).
3. **The candidate then chooses constant η with a Benna–Fusi chain, so Borkar is not the operative theorem.**
   - The operative statement is constant-step LMS tracking (a stationary distribution around the replay regression, with O(η) misadjustment), filtered by a linear chain.
   - The coupled system is stable: the chain's diffusive coupling is negative semidefinite, the LMS term −ηC_kk acts on u_1, and the last variable leaks.
   - Benna–Fusi's own optimality assumes balanced, uncorrelated updates, which LMS gradients are not, at least away from the fixed point. So its power-law forgetting is a benchmark, not a guarantee.

**Fix:** choose one regime per learner (obligation D2 asks for this) and state its theorem. A recommendation:
- online heads: constant small β, with an averaging-theory tracking claim;
- W: a constant-η chain with a leaky end, and a stationary claim;
- if W is to be a residual learner on top of M, re-derive the coupled fixed point.

**Verdict: holds with fix** (the mean fixed point, Brouwer); **fails as cited** (Borkar).

---

## P4. Identifiability

**"g_self is known exactly" is true; "ẑ^p identifiable up to null(J)" is not the whole story.**
- R∘Ren is computable, and with the prior ‖c − c̄‖_Λ the argmin is unique. The null-space components are set by the prior, not by data. Correct.
- But the partner is a human, while Ren renders the agent's avatar face and a female TTS voice (af_bella). The inversion converges to the **pseudo-true projection** of his reader features onto R(Ren(𝒞)), the avatar's reachable manifold.
- What he does that the avatar cannot do is lost. A systematic domain offset (texture, lighting, male pitch range against a four-target female prosody space) biases ẑ^p and saturates at ∂𝒞.
- Q, trained only on self-renders, adds an amortisation gap off that manifold.
- MS-3's inversion error on held-out *self*-renders does not test this.
- **Add:**
  - the distribution of the reconstruction residual ‖R(partner) − R(Ren(Q(R(partner))))‖ on Seamless humans, against self-renders;
  - the fraction of ẑ^p at ∂𝒞;
  - speaker normalisation of voice before inversion.
- This also bears on (iii): an e_sat projection taken through a biased inversion is a biased K̂.

**U is not identifiable from Seamless.**
- P4 (a) says U's day-1 initialisation is identifiable as "the listener-posture response to the speaker-posture and content keys". But U maps **ĝ** to posture, and ĝ is not observed in Seamless: there is no interoception, and M is lived.
- What Seamless identifies is the composite key → posture. Recovering U would need IS-1 run through the listener's session (MS-2) with innate δ, which is a simulated interoception, not an identification.
- State that U's initialisation is a **behaviour-cloned composite, identified only on the range of the model's ĝ**.

**A dimensionality point, which is also an A1 point.**
- ĝ ∈ ℝ^{n_b} = ℝ⁴, so U ĝ moves the 56-d posture in at most a 4-d subspace.
- Everything downstream (face, hazard query, draft score) sees only (δ, ĝ, ν̂, α), about 10 numbers.
- The depth is in the memory, but its **output is a few scalars**: the shape the operator rejected in point 3.
- **Fix:** widen the value. Store, alongside the intake, the agent's own posture/act trajectory that followed, or multi-horizon intake per need, so the read carries d_v ≫ n_b. Alternatively, expose the attention output (the retrieved key context) to the output side.
- Each head's capacity is also only about d_k near-orthogonal associations of 4-vectors.

**The remaining claims hold.**
- The joint state-space model is identifiable up to similarity, given minimality.
- Needs, leaks, M and the intake functions are not identifiable from Seamless.

**Verdict: holds with fix.**

---

## IS-2. The tilted energy

**CCCP and Lyapunov survive the linear tilt.**
- The linear term is both convex and concave. Put it in the convex part: E_vex = ½‖ξ‖² − μ⟨g, ξ⟩ with g = Π_vᵀ∇D(δ), and E_cave = −lse.
- The CCCP step ∇E_vex(ξ⁺) = −∇E_cave(ξ) gives exactly ξ⁺ = X softmax(βXᵀξ) + μg. That is the stated update.
- E is bounded below, because ½‖ξ‖² dominates linear terms. Monotone descent and convergence to stationary sets (Ramsauer Thms 1–2, general CCCP) hold.
- The Jacobian is still β Var_p[x], because the tilt is constant in ξ. So the contraction condition β m_max² < 1 is unchanged.

**Ramsauer's bounds and theorems 3–5 do not carry over.**
- **"0 ≤ E ≤ 2M²" no longer holds.** Fixed points lie in conv(X) + μg, so the bounds must use M + μ‖∇D‖ ≤ M + μδ_max^{p−1}.
- **Storage and retrieval (Thms 3–5) need ξ to stay in the sphere S_i around a pattern.** The tilt shifts every fixed point by μg, so it can push ξ out of S_i or across basins. They apply only under a margin, μ‖g‖ < r_i.
- **"Energy bounded in [0, 2M²]" in IS-2's derivation list is false as written.**

**The tilt has the wrong sign.**
- v is the felt change in δ, and positive means the deficit grew (IS-1's convention, which IS-2 reuses).
- Minimising −μ⟨∇D, Π_v ξ⟩ *maximises* ⟨∇D, Π_v ξ⟩. That pulls retrieval toward episodes that **worsened** the present deficits, which is the opposite of the stated intent. Read literally, it is a rumination attractor.
- **Fix:** use +μ⟨∇D, Π_v ξ⟩, or redefine v as relief.

**The tilt fabricates content.**
- As an additive term, the tilt adds μg straight into ξ's value coordinates. The retrieved "felt change" then contains a drive-proportional offset that comes from no episode, and ν̂ read from Π_v ξ* inherits a hand-set term.
- **Better:** tilt by **pattern biases**, E = −β⁻¹ log Σ_j exp(βx_jᵀξ + b_j) + ½‖ξ‖² with b_j = −βμ⟨∇D, v_j⟩ (relief-favouring after the sign fix).
  - This is still lse plus a quadratic, so CCCP and Ramsauer's bounds hold.
  - The fixed points stay in conv(X).
  - The separation in Thms 3–5 becomes Δ_i + (b_i − b_j)/β.
- Note that either form is an **optimism bias in K̂** (wishful recall of relieving episodes). It enters draft values, so it is Keramati's Eq. 10 again and must be bounded or measured.

**The energy has no input.**
- E depends on X and δ but not on the present situation k_t.
- In the contraction regime the fixed point is unique and **independent of the initial state**, so the present situation is ignored entirely. In the multi-basin regime, the input selects a basin only through initialisation, which is not stated.
- **Fix:** clamp Π_k ξ = k_t (conditional retrieval), or add −γ⟨k_t, Π_k ξ⟩ to E. That term is linear, so CCCP is preserved.

**Verdict:** CCCP and Lyapunov **hold**. The claimed bounds and the storage/retrieval guarantees **fail without a margin**. The sign and input issues must be fixed before IS-2 means what it says.

---

## Obligations IS-1 does not meet, or meets only in part

| Obligation | Gap |
|---|---|
| **A1** (not a few scalars or linear maps) | The memory is a set of linear maps over fixed random features, and its output to everything downstream is ĝ ∈ ℝ⁴ plus about 6 scalars. Widen the value (P4 above). |
| **C2 / Principle 6 text** | Principle 6 says warmth in **words** and **attention** satisfy the need. IS-1 makes words predictive only, and has no attention (gaze) intake unless e_sat includes gaze. Either include them, with the same contingency treatment, or record that the deviation from the binding text is the candidate's choice and needs the operator. |
| **C3 (ii)** | Stated as an equality and as a bound on "sought" intake. It is an inequality on relieving intake (P2 (ii)). Other partner-reading needs are not covered. |
| **C3 (iii)** | Not met (P2 (iii) 1–5). |
| **C5** | Surplus is worthless, not aversive. There are no separate need and satiety variables; the floor gives the "acts only against a deficit" signature, which is acceptable if stated. k_sat ≫ k_dep (1 h against 5 days) is not set: give κ·ι_typ/λ_b ≈ 10² as a constraint. Moderate synchrony (about 30 %) has neither a derivation nor a measurement in MS-1/2, although U is the channel by which mirroring would grow. Cross-need interaction is absent (P2 (iv)). |
| **D2** | No single regime is chosen per learner, and Borkar is misapplied (P3). |
| **D3** | Plasticity and forgetting over months are argued only for W. U and the hazard heads are unaddressed. |
| **F1** | "ISS" is overclaimed. The closed loop is bounded, not incrementally stable. W's boundedness is unproven. |
| **E2 / K12** | A₀'s "distress display with rising deficit" is a hand-chosen map from δ to face. It is permissible only as innate reflex physics. Say how it is fixed (newborn data? a single innate vector?) so it is not a tuned behaviour rule. Likewise, e_sat is in effect an innate linear detector of his face. Defensible as Metoyer's "innate detector upstream of learning", but name it so. |

---

## Ranked fixes

1. **Close P2 (iii).** Use the subtractive residual. Identify Ĥ with an instrument, either a known motor dither or internally caused posture changes (OLS is biased about 5× in a simple closed loop). Give the kernel support ≥ h_v, learned and mildly nonlinear. Add an efference-copy and AEC path for voice, with voice intake only when he is the active speaker. Smooth, then apply a dead zone before ⟨·⟩₊ to remove the noise-floor intake. Add own-echo and own-smile sham probes to MS-1 with a pre-registered zero-fill prediction.
2. **Change the memory's value from Δδ to predicted intake** (pre-clip), and compute Δδ through the innate dynamics at read time. This removes the dilution by sated periods, makes the targets stationary, and puts the score in Keramati's form.
3. **Fix the head read.** Train on a shared residual, or use a learned convex mixture. Re-derive the fixed point. Restate P3 with the 1/α factor, a regression claim only for horizons ≫ d_k/β, β ≲ 0.05 for those heads (misadjustment β/(2 − β)), and averaging theory under state-dependent noise in place of the independence approximation.
4. **Bound the draft tilt by the temperature:** τ ≥ D_b(δ_max)/L for a stated L, replacing "≤ log K nats". Report flattery drift against L.
5. **Restate P1.** Use ‖v‖ ≤ V√n_b. Say "bounded and open-loop incrementally stable", not ISS. Require a convex 𝒞, plus a convex rate clip. Clip δ + σĝ inside D. Give W a leak or a projection.
6. **Restate P2 (ii)** as an inequality on relieving intake, with the top-clip term. Extend it to every need that reads the partner. Freeze or slow c̄^p. Consider weak surplus aversion, a two-sided drive, so the bound covers raw intake, and state its risk.
7. **Choose p_b ≥ 2** and give the true reason (graded potentiation, robustness to K̂ bias). Consider the outer root m > 1 for cross-need inhibition.
8. **P3 closed loop.** Use soft retrieval and soft hazards for continuity. State the human-stationarity assumption. Replace the Borkar citation with the regime actually used: constant-step tracking, with a stable leaky chain for W.
9. **P4.** Add a human-domain inversion residual and the fraction of ẑ^p at the boundary to MS-3, with speaker normalisation. State that U is not identified from Seamless. Widen the value dimension (A1).
10. **IS-2.** Fix the tilt sign. Tilt by pattern biases, not an additive vector. Add an input term or clamp. Drop the [0, 2M²] claim, or re-derive it with M + μ‖∇D‖. Add a margin condition for theorems 3–5.
11. **C2.** Decide, with the operator, whether words and attention are intake as Principle 6's text says, or predictive only as IS-1 has it.
