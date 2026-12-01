# Critique of internal-state round 2 (IS-4): the mathematics (2026-12-01)

**What this checks:** candidates/internal-state-round-2.md (IS-4): §7 P1–P4, the claims of §§1–6 and the ablations A1–A6 of §8. It is checked against the round-1 math and rules critiques, internal-state-obligations.md and problem-internal-state.md.
**Who wrote it:** an independent critic, not the author of the candidate.
**The test, as before:** is each derivation correct, and does it constrain the design?

**Numerical checks** were run from scratch scripts outside the repository (numpy):
- the multi-head fixed points, under the update as written and under the gradient form;
- step-size stability and the P1 sum bound;
- the dither instrument under feedback and under partner inertia, and its sample size;
- the sign of the episodic tilt, and whether the undamped settle step descends.

The figures quoted below come from those scripts.

## Verdicts at a glance

| Item | Verdict | One line |
|---|---|---|
| §2 memory update (as written) | **fails** | It subtracts the prediction twice: the Householder factor and an explicit residual. It shrinks the read by H/(H+1) (one head: ½), and it diverges for (H+1)β ≥ 2. |
| P1 memory bound | **holds with fix** | The per-head bound is right because the clip decouples the heads. The sum bound is wrong (counterexample: 0.73 against a claimed 0.20). The clip only hides a step-size instability. |
| P1 episodic settle | **holds with fix** | Bounded below and coercive, yes. But the new tilt is not linear, so the undamped step is not CCCP (it raised E in 3.7 % of steps). The radius bound is missing a factor β. |
| Tilt sign | **fails: still wrong** | With −μ and Δδ > 0 meaning "the deficit grew", minimising E favours episodes that **raised** the deficit. Simulated: +0.50 under the tilt as written, −0.55 with the sign flipped. Round 1's error is unchanged. |
| P2 (i) temperature | **holds with fix** | G is a sum over the horizon, so τ ≥ max D/L is short by a factor Σγ^τ (10–100 ticks). |
| P2 (ii) rate identity | **holds**; the "pays" claim **holds with fix** | The identity with both clips is right. The surplus cost is paid per unit of time in surplus, not per unit of intake: it is second order near the setpoint and zero at the floor. The "cools when he is warm" risk is not stated. |
| P2 (ii′) sad, engaged partner | **holds with fix** | The comparison argument is fine, but it must be stated for â and needs w_b ≥ 0. The attention channel has no self-caused term, so talking fills it. |
| P2 (iii) unbiasedness | **fails as stated** | A posterior mean is shrunk, not conditionally unbiased. The positive-part bias survives at 0.40·sd(â). A prior mean ā_j > 0 fills the need when he is absent. The split between A s and B a is not identified. |
| P2 (iii) instrument | **holds with fix** | The moment with σ_ζ²I is biased by feedback (H₂ 0.121 against a true 0.100). It needs the measured Cov(c, ζ) and a joint fit with A. "Below visibility" puts relevance at risk. Identification takes hours. |
| P2 (iv) fading pull | **holds** | It needs the post-state D′ and the stated cooling risk. |
| P3 multi-head fixed point | **fails** | Under the gradient form the sum is a ridge with Λ = [β Σ_h (1−α_h)⁻¹]⁻¹, set by the **slowest** head. The heads share the mean in proportion to their horizons. "Λ_eff = diag over heads", "set by the fastest head" and "slow heads fit the residual" are all wrong. |
| P3 single head with 1/α | **fails for IS-4's update** | It is right only for round 1's update. The gradient form gives no 1/α; the written form gives ½. |
| P3 regime and Brouwer | **holds with fix** | The step condition is Σβ = Hβ < 2 (≲ 0.1 for a regression reading). The multi-basin settle is discontinuous, so it needs Kakutani, unless ξ* feeds nothing. |
| P4 readable subspace | **holds with fix** | It is the row space of J (null(J)^⊥), not "the range of J". H's population initialisation is **not** identified from Seamless (closed loop; OLS 4× biased). |
| §1 one functional | **holds with fix** | Write the policy as a latent with prior ∝ E·exp(−G/τ) inside F. G is the expected-utility limit of EFE, not a special case. The tilted settle is a third objective. |
| §1 novelty as intake | **holds with fix** | It satiates, by the rate identity. But the memory holds point estimates, so its KL is undefined. A state-KL is noisy-TV surprise. It is not EFE's epistemic term. |
| A1–A6 | A1 **holds with fix**, A2 **does not follow**, A3 **fails as stated**, A4 **holds (small)**, A5 **holds with caveat**, A6 **holds** | See §8 below. |

---

## The memory update in §2 subtracts the prediction twice

As written:

  M_t^{(h)} = α_h M_{t−1}^{(h)}(I − βkkᵀ) + β e_t kᵀ, with e_t = v_t − Σ_{h′} M_{t−1}^{(h′)} k.

**This is not the shared-residual delta rule.**
- The factor (I − βkkᵀ) already subtracts head h's own prediction, because M(I − βkkᵀ) + βvkᵀ = M + β(v − Mk)kᵀ.
- The explicit residual e subtracts the summed prediction a second time.
- So the update is gradient descent on ½‖v − Sk‖² + ½Σ_h‖M^{(h)}k‖²: squared error **plus a per-head output penalty**.

**What that does to the fixed point:**
- In the eigenbasis of C_kk, with all α_h → 1, the read is (H/(H+1)) × the regression. One head gives ½.
- **Simulated (d_k = 16):** one head at α = 0.999 gives slope 0.49 on the true map; the derived formula matches to 0.4 %.
- **Stability:** along k the sum's error map is 1 − (H+1)β, so it diverges for (H+1)β ≥ 2.
  - With 4 heads at β = 0.5, the unclipped simulation overflowed.
  - With the residual clipped at E = 3, the state stays bounded (P1), but the MSE is 15 against a noise floor of 0.27. **Bounded and useless.**

**Fix.**
- Use the gradient form, M^{(h)} ← α_h M^{(h)} + β e kᵀ.
- Or, in the Householder form, give head h the leave-one-out residual e^{(−h)} = v − Σ_{h′≠h} M^{(h′)}k.
- Then the sum is the predictor. Clipping e changes the loss to a Huber loss (an M-estimator, biased for skewed Δδ) but does not break the shared-residual property.

**The step condition must be stated.**
- In the gradient form the sum's effective step is Hβ, so the condition is Hβ < 2.
- At β = 0.5 with H = 4: simulated MSE 2.24, or 8× the noise floor.
- At β = 0.1: 0.315, about 17 % misadjustment.
- "β ∈ (0, 1]" is therefore not admissible. Use **Hβ ≲ 0.1** wherever P3's regression reading is claimed.

---

## P1. Uniform boundedness

### The memory

**The per-head bound is correct, in either form.**
- With the residual clipped componentwise at E, ‖β e kᵀ‖_F ≤ βE√n_v, and ‖α_h M(I − βkkᵀ)‖ ≤ α_h‖M‖.
- The clip **decouples the heads for the bound**, so the shared residual does not matter.

**The sum bound is wrong.**
- ‖Σ_h M^{(h)}‖ ≤ Σ_h‖M_0^{(h)}‖ + βE√n_v/(1 − α_max) omits all heads but one.
- **Counterexample:** H = 4 equal heads, α = 0.5, β = 0.1, a fixed key, and v large, so that e = E at every tick. The sum converges to 0.727·E, against a claimed bound of 0.200·E.
- **Correct:** Σ_h[‖M_0^{(h)}‖ + βE√n_v/(1 − α_h)] ≤ H·βE√n_v/(1 − α_max) + Σ‖M_0‖.

**What the clip does and does not show.**
- It makes boundedness hold whatever the step. That is exactly why P1 cannot be read as "the memory works".
- The step condition above is the stability condition that actually constrains the design. P1 should cite it.

### The episodic settle

**The tilt is now a nonlinear term.**
- −μ⟨D′, Π X softmax(βXᵀξ)⟩ = −μ bᵀp(ξ), with b_j = ⟨D′(δ), Δδ_j⟩.
- It is neither convex nor concave. Its gradient is −μβ X(diag p − ppᵀ)b.

**What survives:**
- E is still **bounded below and coercive**: |bᵀp| ≤ max|b_j|, and the lse term grows at most linearly.
- So a descent scheme exists:
  - a gradient step with step size ≤ 1/Lip;
  - or a DC split that puts ρ‖ξ‖² on both sides, with ρ ≳ μβ²M²·range(b), which gives a damped CCCP step.

**What does not survive:**
- The natural undamped fixed-point step, ξ⁺ = Xp + q + μβX(diag p − ppᵀ)b, **is not CCCP**.
- Simulated: it raised E in 365 of 10,000 steps over random β ∈ [1, 20] and μ ∈ [0, 3].
- The candidate does not state its step. State it.

**The stated radius is missing β.**
- It reads ‖X‖ + ‖q‖ + μ‖Π X‖‖D′‖.
- At a fixed point, ‖ξ*‖ ≤ M + ‖q‖ + μβ·M·max_j|b_j − b̄|. The gradient carries β, and β is large in the sharp-retrieval regime the basins need.
- In one instance the stated radius happened to hold (2.0 against 12.5). It is not derived.

### The tilt sign is still wrong

**Following the signs:**
- v_t = [Δδ_t/σ_δ; …], and δ is a deficit, so **Δδ > 0 means the deficit grew**.
- D′(δ) > 0 in deficit. So b_j > 0 marks an episode that worsened the present deficits.
- Minimising E = … − μ bᵀp(ξ) with μ > 0 **maximises** bᵀp: retrieval moves toward worsening episodes.

**This is round 1's term with the same sign.** Round 1's critique asked for +μ; IS-4 kept −μ and wrote "corrected" beside it.

**Simulated** (40 random episodes, β = 3, 300 random present situations), mean retrieved ⟨D′, Δδ⟩:
- −0.05 with no tilt;
- **+0.50** with the tilt as written (μ = 0.5);
- −0.55 with the sign flipped.

So, as written, §2's settle is a rumination attractor, and the text beside it says the opposite.

**Fix: bias the patterns, not the readout.** Use E = −β⁻¹ lse(βXᵀξ + c) + ½‖ξ‖² − ⟨q, ξ⟩ with c_j = −βμ⟨D′(δ), Δδ_j⟩.
- This is relief-favouring.
- It is still lse plus a quadratic, so plain CCCP, Ramsauer's bounds with a margin, and fixed points in conv(X) + q all hold.
- It is cheaper than the expected-score form: one less pass over X.

### Two more P1-adjacent gaps

- **ξ\* feeds nothing as written.** The situation read s_t uses a one-step retrieval X softmax(βXᵀ[q; 0]), not the settled ξ*. So the basins of §5 do not enter s_t, and they decide nothing.
  - State what reads ξ* (snippets? s_t?).
  - Whatever reads it inherits the tilt's optimism bias (or, as written, its pessimism bias) in predicted Δδ, which is Keramati Eq. 10 again. That bias must be bounded (μ·range(b) ≤ a stated value) or measured.
- **Dimensions.** s_t is a sum of an n_v ≈ 130 vector and a (d_k + n_v) ≈ 386 vector, while the table says d_s = 64–128. Fix the projections.

**Verdict on P1: holds with fix.** Correct the sum bound, state the step condition and the settle's step, and fix the radius.

---

## P2. Bond satiation

### (i) The temperature bound

- G(π) = E Σ_{τ≥t} γ^{τ−t} D(δ_τ) is a sum over the horizon. Two options can therefore differ by up to max D · Σ_{τ<h} γ^τ:
  - 10–30 ticks for posture and onset;
  - about 50–100 ticks for drafts, whose horizon is the next turn.
- τ ≥ max D/L bounds the tilt to L only for a one-tick G.
- **Fix:** τ ≥ (Σ_{τ<h} γ^τ)·max D / L.
- Better, use a Lipschitz bound, which is far less conservative: |G(a) − G(a′)| ≤ Σγ^τ D′_max |δ_τ(a) − δ_τ(a′)| ≤ D′_max κι_max Δ Σγ^τ τ.

**Why the choice of bound matters.**
- Typical draft differences in G are orders of magnitude below the worst case.
- So a τ sized by the worst case makes the bond need nearly inert on choice. The mathematics constrains, perhaps too much.
- **State the typical tilt,** not only the cap.

**Two smaller points.**
- The bound is on the **total** G over all needs, not on "every need's" tilt.
- It excludes the habit prior's log-ratio.

### (ii) The rate identity and "eliciting beyond λ_b pays"

**The identity is correct.**
- δ_{b,T} − δ_{b,0} = λ_bT − κΣι_bΔ + C^−_T − C^+_T, with the signs as written.
- Relieving intake = λ_b − C^+_T/T + o(1).

**"A policy that elicits more than λ_b of intake per unit time pays for it" needs care.**
- Raw intake exceeds relieving intake by exactly C^−_T, which accrues **only at the floor**.
- At the floor, extra intake costs nothing at the margin.
- So the two-sided drive charges for **time spent in surplus**, D_b(δ) = |δ|^p/(p r_s), not for intake. That charge is **second order** near the setpoint: an overshoot ε costs ε^p/(p r_s).
- So the cost does not bound raw intake per unit time. It makes surplus states dispreferred, by at most L nats per choice.
- Say this. It is weaker than "pays for it", and it is still enough for C5's "surplus aversive".

**The risk round 1 asked for is unstated.**
- Below the setpoint, ∂G/∂ι_b < 0. A sated agent prefers choices that **lower his warmth**: looking away, cooling.
- Bound it: by r_s and δ_s, and by L.
- Predict it, as A4's mirror image: what a sated agent does when he warms further.

**Other partner-reading needs are not covered.**
- Novelty intake (information gain) and safety intake (absence of surprise) both read him.
- Each is a separate route to valuing his expressions, capped by its own λ_i.
- Apply (ii) and (iii) to each, as round 1 asked. For novelty, the specific risk is **provoking** unpredictable reactions.

### (ii′) The sad, engaged partner

**The comparison argument is right as far as it goes:** if κ_bι_b ≥ λ_b at every tick, then δ_b is non-increasing. **Three fixes:**
1. **State it for â, the inferred cause.**
   - The condition is κ_b⟨w_b, â_t⟩ ≥ λ_b, and â depends on how strongly gaze and e64 load on a, relative to a face channel that says "no smile".
   - If a's face and attention components are not separate coordinates, the posterior compromises.
2. **The monotonicity needs w_b ≥ 0** componentwise.
3. **The attention channel is self-fillable.**
   - The gaze emission is p(· | a, s), with no efference term.
   - Listeners look at speakers, and "being addressed" and "staying in the exchange" respond to the agent's own talk.
   - The keys contain c and his e64, **not the agent's own words or speech activity**. So nothing in the model can explain away gaze drawn by the agent talking, and the dither (a posture instrument) does not identify it.
   - The sad-engaged guarantee and the anti-gaming claim (iii) therefore pull in opposite directions on this channel.
   - **Fix:** put own speech activity and own words in the keys. Add an own-act term to the gaze and e64 emissions, or count attention intake only while the agent is silent.

### (iii) "Not self-fillable": explaining away and the instrument

**The property is invariance, not unbiasedness.**
- In the linear-Gaussian model, the posterior mean is â = (prior part) + K B⁺(c^p − Σ H_τ c_{t−τ} − A s_t), where K is the gain.
- With the AR(1) prior, E[â | a] = K a + (1 − K)(prior prediction) ≠ a. **"E[â_t | a_t] = a_t" is false.** What holds is calibration, E[a | â] = â.
- **What makes it non-self-fillable is ∂â/∂c_{t−τ} = K B⁺(H − Ĥ) = 0 when Ĥ = H.** Restate the claim that way. (iii)'s residual is then proportional to the instrument's error ‖H − Ĥ‖.

**The positive-part bias is not gone.**
- For a = 0, â is a random variable with sd σ_â, so E⟨w_b, â⟩₊ = 0.40·σ_{⟨w,â⟩}.
- Inference shrinks σ by the gain, which reduces the bias but does not remove it.
- And if a ∈ ℝ_{≥0} is enforced in inference (§2 says ℝ^{d_a}_{≥0}), the posterior is truncated, and its mean is strictly positive at a = 0.
- **The constraint is severe under C5.**
  - With fast satiation, κι_typ/λ_b ≈ 120 (one hour against five days).
  - The noise-floor intake must satisfy κ·0.40·σ < λ_b, i.e. **σ_{⟨w,â⟩} ≲ ι_typ/48, about 2 % of typical intake.**
  - Otherwise the need never builds.
- **Fix:** a dead zone of a few σ, or subtract the known floor. MT-2 and L1 should report the noise-only intake against λ_b/κ.

**The prior mean fills the need in his absence.**
- a is AR(1) around a slow per-person mean ā_j. With no informative observations (he is out of frame, occluded, or silent), â relaxes to ā_j.
- So ι_b → ⟨w_b, ā_j⟩, which for a warm partner is of order ι_typ: about 100× the leak.
- Then **"δ_b plateaus at δ_max under absence" is false.** The bond need is satisfied by expectation.
- **Fix:** a presence/evidence latent with a = 0 under absence, or intake from the evidence alone, ⟨w_b, E_q a − E_prior a⟩.

**The split between A s_t and B a_t is not identified.**
- s_t is built from keys that include his own posture and words. a_t is autocorrelated.
- So A s_t can absorb the predictable part of his affiliation, and â becomes the **innovation**. That gives two effects:
  - a reliably warm partner yields little intake: habituation;
  - G then favours intermittent, surprising warmth. That is round 1's contrast incentive, back through A.
- **Fix:**
  - in the c^p emission, let A see only agent-side and content keys, not his posture or affiliation history;
  - or constrain A to be orthogonal to a's predictive subspace;
  - and state the remaining equivalence in P4.

**The instrument's moment condition is wrong under feedback.**
- E[(c^p_t − Ba_t − As_t)ζ_{t−τ}ᵀ] = Σ_{τ′} H_{τ′} E[c_{t−τ′}ζ_{t−τ}ᵀ]. For τ′ < τ, c*_{t−τ′} responds to his posture, which already contains Hζ_{t−τ}.
- So the right-hand side is not H_τσ_ζ²I.
- **Simulated** (true H = (0.20, 0.10, 0.05), agent gain 0.6):
  - the moment as written gives (0.197, **0.121**, **0.075**);
  - OLS gives (0.84, 0.41, 0.24);
  - IV with the **measured** cross-covariance, Ĥ = Ĉ_{c^p ζ}Ĉ_{cζ}⁻¹ (block-triangular with diagonal σ_ζ²I, so it is invertible), gives (0.197, 0.098, 0.049).
- The agent knows both c and ζ, so the fix costs nothing. Note also that a_t is unobserved, so the moment must be written without Ba_t. That is valid only if ζ ⊥ a at all lags.
- **His own inertia is a second confound.**
  - With his posture AR(0.7), unmodelled, both instruments return his total impulse response (0.19, 0.23, 0.21), not H.
  - That is the right quantity for explaining away **only if** A s_t does not also carry his inertia. Otherwise it is counted twice.
  - **Estimate (H, A) jointly**, with ζ-lags as instruments for every regressor that contains ζ: c, and s_t through the key's c.

**"Below the reader's visibility" puts relevance at risk.**
- If he does not perceive ζ, E[c^p ζ] = 0 and Ĥ_IV → 0. Explaining away then removes nothing, and A1's self-fill returns at full size.
- Mimicry is thresholded and context-gated (Hess and Fischer). Subliminal faces evoke EMG-level mimicry (Dimberg, Thunberg and Elmehed 2000), which a video reader will likely not resolve.
- So the IV identifies the kernel **at dither amplitude**. Explaining away needs it at **display amplitude**.
- **Required:**
  - a first-stage relevance check;
  - an amplitude-linearity assumption, stated as such;
  - or a dither amplitude in the readable range. Then "below visibility of intent" is a claim about intent, not perception: say which.
- **A definitional consequence.** Whatever is visible enough to identify H is also visible enough to move his **affiliation** within τ_H. The IV identifies the total ≤ 2 s response of his posture to the agent's, by any route. So genuine affective responses under 2 s are explained away by construction. τ_H = 2 s is that boundary, and it is hand-set.

**Sample size.** In the simulation, one hour at 10 Hz, H₁ = 0.2:

| Dither sd, relative to his posture sd | Ĥ₁ (mean ± sd) |
|---|---|
| 24 % | 0.203 ± 0.017 |
| 8 % | 0.187 ± 0.050 |
| 2.4 % | 0.124 ± 0.183 (useless) |

- That is for a scalar, 3-lag kernel. H as written is 56 × 56 × 20 lags.
- **Fix:**
  - give H a low-dimensional structure: per channel, in the readable subspace, with a few lag basis functions;
  - state the identification time per partner at the chosen σ_ζ;
  - report (iii)'s residual self-fill, about ‖H − Ĥ‖/‖H‖ of A1's effect, during that time.

**Two more points.**
- The dither is clipped at the box, so near ∂𝒞 it is correlated with c*. Dither only where c* is interior.
- **Initialising H from Seamless** imports the closed-loop OLS bias, about 4× in the simulation. On day 1 genuine warmth would be heavily explained away. See P4.

### (iv) Fading pull

- **Correct.** With G multi-step and the clip, the derivative is Σγ^τ D_b′(δ_τ)·1[not clipped], which is close to D_b′ at the post-state.
- Its sign change below the setpoint is the cooling risk in (ii). State it there.
- **Still open from round 1:** cross-need interaction. Is D still additively separable? Keramati's outer root, or "left to learning", must be chosen.

---

## P3. What learning converges to

**Derived for the gradient form,** M^{(h)} ← α_h M^{(h)} + β e kᵀ.
- In the mean, (1 − α_h)M̄^{(h)} = βR, with R = C_vk − S̄C_kk, a residual correlation **common to all heads**.
- So M̄^{(h)} = βR/(1 − α_h). With T = Σ_h(1 − α_h)⁻¹:

  S̄ = C_vk (C_kk + Λ I)⁻¹, Λ = 1/(βT), and M̄^{(h)} = [(1 − α_h)⁻¹/T] S̄.

**What this means:**
- The ridge is set by the **sum of the horizons, dominated by the slowest head.** It is not set by the fastest.
- The heads are **proportional to one matrix** in the mean, sharing it in proportion to their horizons.
- **Simulated** with α = (0.9, 0.99, 0.999, 0.9999): shares (0.001, 0.009, 0.09, 0.90), exactly as predicted; the sum matches the ridge to 1 %.
- So the claims "set by the fastest head's leak" and "slower heads fit the residual at their own horizons" are wrong.
- In the transient, the opposite happens: **fast heads take up new residual first, and decay back as the slow heads absorb it.** The fast heads hold "his deviation from the long-run model". That is a useful reading, and it is the true content of multi-timescale here.
- "Λ_eff = diag over heads of …" is dimensionally meaningless: Λ is d_k × d_k.

**The single-head claim.**
- **Gradient form:** M̄ = C_vk(C_kk + (1 − α)/β·I)⁻¹, with **no 1/α**.
- **Form as written:** M̄ = βC_vk[(1 − α)I + (1 + α)βC_kk]⁻¹, about ½ × the ridge (simulated 0.49).
- The (1/α) formula belongs to round 1's update only.

**The regression condition is βTλ_min(C_kk) ≫ 1,** i.e. Σ horizons ≫ d_k/β.
- Within a 30-minute Seamless session (1.8·10⁴ ticks), the hour and day heads are far from their fixed points.
- So MT-1 tests the transient, not P3's limit. Say so.

**Regime and Brouwer.**
- Misadjustment scales with the effective step Hβ. Require Hβ < 2 always, and Hβ ≲ 0.1 for the "regression in the mean" reading.
- Brouwer needs continuity. The settle with several basins is discontinuous in the parameters at basin boundaries. If ξ* feeds the loop, use Kakutani on the set-valued map. If ξ* feeds nothing (see P1), Brouwer stands.
- **The target still depends on δ, which is not in the key** (round 1, fix 2). The values now carry both Δδ and ι̂. State that G's predicted δ is computed from ι̂ through the innate dynamics. Otherwise the dilution by sated periods remains.

**Verdict: fails as written.** It holds after the update fix and the re-derivation above.

---

## P4. Identifiability and the readable subspace

- **The readable subspace is in control coordinates.** It is null(J)^⊥, the row space of J = ∂(R∘Ren)/∂c. "The range of J" lives in feature space.
- **The body-limit statement is right and constrains the design.**
  - e_sat must lie in the readable subspace.
  - T_j's per-channel affine map sends a human AU6 onto an agent range that reads back as [0, 0], so that channel carries nothing.
- **T_j's running median and MAD are a baseline.**
  - Unless they adapt over days, they reintroduce hedonic adaptation: his steady warmth becomes his median.
  - They also reintroduce round 1's contrast incentive.
  - State the timescale, or freeze T_j's location parameter across a session.
- **H's population initialisation is not identified from Seamless.**
  - Both people respond to each other, so the observational conditional is the closed-loop regression. In the simulation it is 4× too large.
  - Initialise H at 0 or from a small experimental prior. Or treat the Seamless estimate as an upper bound and let the dither correct it.
  - The same caution applies to A.
- **Add the A s / B a equivalence** (P2 iii) to the stated equivalence classes.

**Verdict: holds with fix.**

---

## §1. One functional?

**F + G is one functional only if the policy is a latent of p_θ.**
- Give it the prior p(π) ∝ E(π)·exp(−G(π)/τ), and include q(π) in F (Friston et al. 2017, process theory).
- Then the softmax over choices is q(π), τ is the policy precision, and the habit prior E is in p_θ.
- **Write that line.** Without it, F and G are two objectives, as in most active-inference papers.

**G is the expected-utility limit of EFE.**
- With preferences p̃(δ) ∝ e^{−D(δ)}, EFE's risk is E[D] − H[q(δ | π)].
- The entropy term and the ambiguity term are dropped. Say "the limit", not "the special case".

**The tilted episodic settle minimises a third function, E.**
- E is not F: it is need-biased inference.
- It is one functional only if the tilt is recast as a preference-weighted prior over retrieval inside F. Then it is an optimism prior, and it must be bounded (P1).

**Novelty as intake.**
- **It satiates.** The rate identity holds for any need with ι ≥ 0, and KL ≥ 0.
- **But the fast memory holds point estimates,** so "the KL from the memory's prior read to its posterior" is undefined.
  - Use a Kalman/RLS delta rule with a covariance per head, about 65k entries at d_k = 256: affordable.
  - Then use **parameter** information gain, which fades as the memory learns.
- A **state** KL equals surprise under irreducible noise: the noisy-TV problem. It then mirrors safety's "absence of surprise", making the two one preference over surprise. That is acceptable, but say it.
- Valued through D′_nov, this is **satiable curiosity, not EFE's epistemic term,** which is never satiated. Say which.

---

## §8. Do the ablation predictions follow?

**A1, remove H from the model.** Holds with fix.
- "Σ H_τ c_{t−τ}/B" should read K B⁺ H∗c.
- §4's reflex fires when **ι_b rises**, not on realised relief. So the reflex loop (own smile → his mirror → ι_b → reflex smile) has gain g ∝ r_reflex·⟨w_b, B⁺He_sat⟩ and is **not gated by satiation**.
- The effect is ∝ ‖H‖·rate/(1 − g), and it runs to the box limit for g ≥ 1.
- Even with H in the model, the residual gain is g(1 − Ĥ/H).
- **Fix:** trigger the satiety reflex on realised bond relief, −dD_b/dt > 0. That is zero at and below the setpoint.

**A2, n_v → 5 and one head.** Does not follow.
- Choice minimises G = E ΣD(δ). Two contributions with the same predicted Δδ trajectory get the same G, so **the same choice under the full model too**.
- The 130-d values affect behaviour only through predicted δ, reflexes, the habit prior and snippets.
- A loss on M6's Q3b is a data-processing statement about a **learned readout** of n_t, not a consequence of IS-4's choice rule. Restate it that way.
- Split the ablation. By P3, a single head with a matched total horizon has the same mean as several heads, so "one head" predicts only a tracking loss.
- **This is also the structural point:** the choice interface is again about five predicted need trajectories.

**A3, δ out of the queries.** Fails as stated. The tilt still depends on D′(δ), so the basins still depend on δ. Set μ = 0 as well, or predict the residual δ-dependence.

**A4, one-sided drive.** Holds, but the effect is small: the suppression it removes is at most D_b(−δ_s)/τ = δ_s^p/(p r_s τ) per choice. Size δ_s and r_s so that MT-2 can see it.

**A5, attention and words removed.** Holds, with a caveat. If the face is uninformative, â shrinks to ā_j > 0, and the need can stay filled from the prior (P2 iii). The prediction holds only after the presence/evidence fix.

**A6, T_j removed.** Holds qualitatively.

---

## Smaller points

- **The keys lack the agent's own words.** A draft "enters as an own-words observation", but the keys carry only his e64. Either e64 means any segment (say so), or drafts cannot be evaluated by the transition model.
- **Compute.** The episodic settle at N = 10⁴, d = 386, 3 steps costs about 3dN per step, about 35 M MAC per tick, not 12 M. The fast memory costs about 0.4 M, not 0.13 M. Both still fit.
- **The guarantees are stationary.** "Constant plasticity … stationary guarantee" with the Benna–Fusi chain is fine.

---

## Ranked fixes

1. **Flip the episodic tilt and move it into the patterns.** Use c_j = −βμ⟨D′, Δδ_j⟩ inside the lse. State the CCCP step, say what reads ξ*, and bound the optimism bias (μ·range(b)).
2. **Fix the memory update.** Use the gradient form M^{(h)} ← α_h M^{(h)} + βekᵀ, or a leave-one-out residual. Require Hβ < 2 (≲ 0.1 for the regression reading). Correct P1's sum bound to Σ_h. Re-derive P3: Λ = [βΣ(1 − α_h)⁻¹]⁻¹, shares ∝ horizons, no 1/α.
3. **Restate (iii) as invariance,** ∂â/∂c = KB⁺(H − Ĥ). Then:
   - keep the noise floor under λ_b/κ (σ ≲ 2 % of ι_typ) with a dead zone;
   - gate a by presence/evidence, so that absence builds the need;
   - keep his own history out of A s_t in his posture emission.
4. **Instrument.** Use IV with the measured Cov(c_lags, ζ_lags), jointly with A. Check relevance and state amplitude linearity. Give H a low-dimensional structure and state the identification time (about ±25 % after one hour at 8 % dither). Do not initialise H from Seamless OLS. Dither only in the interior of 𝒞.
5. **Close the attention and words self-fill.** Put own speech and own words in the keys, with own-act terms in the gaze and e64 emissions, or count attention intake only while the agent is silent. Apply (ii)–(iii) to novelty and safety.
6. **Temperature:** include the horizon sum, or use a Lipschitz bound. Report the typical tilt alongside the cap.
7. **Reflex** on realised relief, not on ι_b. Then derive the loop gain, and A1's 1/(1 − g).
8. **§1.** Write the policy prior inside F. Call G the expected-utility limit of EFE. Recast or bound the settle's tilt as a prior.
9. **Novelty:** give the memory a covariance and use parameter information gain. Call it satiable curiosity.
10. **Ablations:** restate A2 (readout, not choice) and split it; set μ = 0 in A3; add the loop gain to A1 and the prior-mean caveat to A5; size A4.
11. **Minor:**
    - the row space of J in P4;
    - the dimensions of s_t;
    - own words in the keys;
    - T_j's timescale;
    - Kakutani if ξ* feeds the loop;
    - the cooling risk of the two-sided drive;
    - cross-need interaction;
    - the compute recount.
