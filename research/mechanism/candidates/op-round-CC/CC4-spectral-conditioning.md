# CC4: Spectral conditioning on a learned transfer operator

Designer CC4, round CC (core operation; a new-start slot), 2026-12-14. Starting field: operator theory. That means Koopman and transfer operators, conditional mean embeddings and kernel Bayes rules, and the variational approach to Markov processes.

**Binding sources read.** 00-brief.md (round CC); problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md; constraints.md §1–3. I skimmed critic-CCB1.md §1, §2.1, §4.4 and §6, and the opening of CB1, only to know what the evidential mobility flow (EMF) is. The design was built from operator theory, not from EMF. §10 says where it ends close to EMF and what this field adds.

**No validation was run.** Six identity checks of equations (§13) are in /tmp/claude-0/cc4/chk.py and chk2.py. There was no simulation, no scripted partner, no gate and no benchmark.

---

## 0. The operation in one paragraph

Her experience is lifted into a space of observables, φ(z) ∈ R^d. Her slow state is a **posterior over the linear operator K that carries these observables one tick forward**. That is a Bayesian, online estimate of her own Koopman operator, conditioned on what she is doing. Her fast state is a **Gaussian belief over the current lifted observables**, which includes a latent block that no sensor sees.

The operation is one step, defined once, with two halves:
- **Predict by a spectral function of the operator.** Each half has its own spectral function.
- **Update by Gaussian (Schur) conditioning** on whatever is presented.

Applied to the operator, the step is a recursive least-squares write. Its forgetting is not one scalar. It is a **learned function of the operator's own canonical spectrum**, so what persists is decided by how persistent each mode has proved to be.

Applied to the fast state, the same step does four jobs:
- it filters what she perceives;
- it predicts over any horizon (powers and resolvents of K, through the functional calculus);
- it reads another person through her own operator;
- it acts, by conditioning her next output on her body's set point, presented with a precision that vanishes at satiation.

Needs never enter the write.

What persists is spectral:
- time scales are estimated eigenvalues;
- moods and episodes can come to sit in slow modes and almost-invariant sets;
- temperament can come to sit in the top canonical subspace that the operator learns not to forget.

The outer objective is the online **whitened** prediction residual. That is the variational (VAMP-2) score of Markov-process theory, computed through the carried state. It cannot collapse, and it ranks directions by predictability, not variance (constraints K7).

---

## 1. Objects and shapes

**Ticks.** Index t counts ticks at the sensor rate while she runs (10–30 Hz). When she resumes after an absence, one **gap tick** carries the elapsed world time Δ_t > 0. On ordinary ticks Δ_t = one tick.

**Experience.** z_t = (b_t, o_t, p_t, w_t), with an availability mask e_t. The channels are typed signals (constraints §1), not situations:
- b_t ∈ R^{n_b}: her innate body variables, with innate set points b*;
- o_t: her own face and voice features, plus an efference copy of her last motor command;
- p_t: his face and voice features (F-typed);
- w_t: a frozen embedding of the words (T-typed, both speakers).

Masks carry typing, missing channels and the own-voice echo.

**Her motor input.** a_t ∈ R^{n_a}: her motor command at tick t (face, voice and timing commands). It is an *input* to the dynamics, not an observable.

**The lift (learned; structural shape argued in §11).**

  φ_θ(z_{t−w:t}) = [ 1 ; b_t ; φ̃_θ(z_{t−w:t}) ] ∈ R^{d_o}

- The constant 1 makes means part of the second moments.
- b_t enters **raw** (an identity block), so every body deficit is exactly a linear observable.
- φ̃_θ is a deep feature map over a short window w (Hankel or time-delay coordinates). Its sub-maps for o and for p are **weight-tied**: his face and voice are lifted by the same function as her own (Principle 3).

**The full observable vector.** u ∈ H = R^d, with d = d_o + d_ℓ. Its first d_o coordinates are the lift. The last d_ℓ coordinates form a **latent block** h, which no sensor observes. Π_O is the projection onto the coordinates observed at a tick (from e_t); Π_b onto the body block; Π_o onto her own-output block.

**Input features (learned).** ψ_θ(a) = [1 ; W_a a ; ψ̃_θ(a)] ∈ R^r, with ψ_0 ≡ 1.
- The affine part W_a a is what the act read needs in closed form (§2.5).
- ψ̃ adds nonlinear dependence on the input.

**The operator.**

  K = [K^{(0)}, …, K^{(r−1)}] ∈ R^{d × rd},  K(a) := Σ_j ψ_j(a) K^{(j)} ∈ R^{d × d}.

That is a bilinear (input-affine) Koopman operator: the action modulates the operator.

**Slow state (the operator posterior; a matrix-normal–inverse-Wishart).**
- 𝒮_t = (K_t, Λ_t, Ψ_t, n_t), with K_t ∈ R^{d×rd}, Λ_t ∈ Sym⁺(rd), Ψ_t ∈ Sym⁺(d), n_t > d + 1.
- K | R ~ MN(K_t, R, Λ_t^{-1}), and R ~ IW(Ψ_t, n_t). P_t := Λ_t^{-1}.
- Prior: (M_0, Λ_0, Ψ_0, n_0). The mean M_0 is a **learned** population operator (her innate dynamics, §5).

**Fast state.**
- ℱ_t = (m_t, S_t), with m_t ∈ R^d and S_t ∈ Sym⁺(d): a Gaussian belief over the current u.
- On observed coordinates S_t is zero, because the lift is a deterministic function of what was sensed. On the latent block, and on any missing channel, it is not.

**Derived quantities (computed from 𝒮_t; not extra state):**
- ψ̄_t: the running mean of ψ(a_t). Its decay ρ_0 is defined below. K̄_t := K_t(ψ̄_t) is the operator under her own habitual inputs.
- G_t := [Λ_t]_{00} ∈ Sym⁺(d): the ψ_0-block of the information. It equals the forgotten second moment of the regressor m, plus the prior.
- R̂_t := Ψ_t/(n_t − d − 1): the residual (process) covariance.
- Ĉ_t := K̄_t G_t K̄_tᵀ + R̂_t: the model-implied second moment of the next observables.
- The **whitened operator** Ǩ_t := Ĉ_t^{−1/2} K̄_t G_t^{1/2}, with SVD Ǩ_t = U diag(s) Vᵀ. Its singular values s_k ∈ [0, 1] (check C5) are the **canonical correlations between present and next observables**: the Koopman singular values of the variational approach to Markov processes (VAMP).
- An eigendecomposition K̄_t = W diag(λ) W^{-1}, used for the functional calculus in §2.3.

---

## 2. The operation, defined once

### 2.1 The primitive: spectral predict, then condition

For any Gaussian belief N(μ, Σ) over a vector X, the operation takes three arguments:
- a linear predictor Φ, always a **spectral function of the current operator**;
- a process term Q;
- a set of linear presentations (H, o, Ω), each a matrix, a value and a precision.

It returns:

  (𝒫) μ⁻ = Φ μ,  Σ⁻ = Φ Σ Φᵀ + Q
  (𝒰) μ⁺ = μ⁻ + Σ⁻Hᵀ (H Σ⁻ Hᵀ + Ω^{-1})^{-1} (o − H μ⁻),  Σ⁺ = Σ⁻ − Σ⁻Hᵀ (H Σ⁻ Hᵀ + Ω^{-1})^{-1} H Σ⁻

(𝒰) is Schur conditioning of a joint Gaussian, and so the Kalman update (check C3). For a lifted model it is the kernel Bayes / kernel Kalman rule in finite dimension.

Everything below is this one primitive, applied at two levels. The levels differ only in which object X is, which spectral function Φ is, and which presentations are made. The step is **𝒪 = 𝒰 ∘ 𝒫**.

### 2.2 Level A, the operator: the write, with spectral forgetting

Here X = vec(K), with covariance R ⊗ P (the matrix-normal form is preserved).

**(𝒫_A), predict: forgetting along the canonical modes.** The mean is kept: K⁻ = K_{t−1}. The information is transported by a spectral function of the operator itself:

  T_t := G^{−1/2} V diag( (1 + q_θ(s))^{1/2} ) Vᵀ G^{1/2} ∈ R^{d×d},  D_t := (I_r ⊗ T_t)^{-1}
  Λ⁻ = D_tᵀ (Λ_{t−1} − Λ_0) D_t + Λ_0
  n⁻ = ρ_0 (n_{t−1} − n_0) + n_0,  Ψ⁻ = ρ_0 (Ψ_{t−1} − Ψ_0) + Ψ_0,  ρ_0 := 1/(1 + q_θ(0))

The pieces:
- **q_θ : [0,1] → R_{≥0} is a learned scalar function of canonical correlation.** It is the plasticity of a mode as a function of how predictable that mode has proved to be.
- Constant q gives exactly the scalar exponential forgetting of RLS and online DMD, with ρ = 1/(1+q) (checks C2 and C6). The operation strictly generalizes it.
- Λ⁻ ⪰ Λ_0 always holds (C6). Forgetting relaxes toward the prior and never below it, so the classical covariance windup of RLS without persistent excitation is bounded by P_0 = Λ_0^{-1}.
- The residual covariance is forgotten at the rate of a mode with zero canonical correlation, q_θ(0). The residual is, by definition, the part of the next observables that the present does not predict. That ties R's memory to the same learned function, with no new constant.

**(𝒰_A), update: condition on the transition that happened.**
- The presentation is the observed transition. The regressor is x_t := ψ(a_{t−1}) ⊗ m_{t−1}⁺ ∈ R^{rd}. The target is y_t := m_t⁺ (observed blocks = φ(z_t) exactly; the latent block is its filtered value).
- With P⁻ = (Λ⁻)^{-1}, the update is standard Bayesian linear regression (RLS):

  k_t = P⁻ x_t / (1 + x_tᵀ P⁻ x_t)
  ε_t = y_t − K⁻ x_t
  K_t = K⁻ + ε_t k_tᵀ
  Λ_t = Λ⁻ + x_t x_tᵀ
  Ψ_t = Ψ⁻ + ε_t ε_tᵀ/(1 + x_tᵀ P⁻ x_t)
  n_t = n⁻ + 1

**Missing channels.** A missing channel's target rows are imputed by their predicted mean, so those rows have zero innovation. Only the shared P shrinks, which is a small, known optimism.

**Variance of the filtered target.** When the latent block's filtered variance is not negligible, use the expected sufficient statistics: Λ_t += (ψψᵀ) ⊗ S_{t−1}⁺. That is online EM with filtering.

**Cost of the transport.** T_t needs the SVD of a d×d matrix and a transport of Λ. Both are done every k ticks, with q_θ compounded over the k ticks. The spectrum moves slowly; k is a compute choice (§11).

### 2.3 Level B, the fast state: filter and predict through the functional calculus

Here X = u, the current observables. The predictor is a spectral function of the operator, conditioned on her input:

  Φ_B = f(K_t(a)),  f(K) := W diag(f(κ(λ))) W^{-1}

- κ(λ) := λ · min(1, 1/|λ|) maps the spectrum into the closed unit disc. This is a structural choice, argued in §11: the Koopman operator of a stationary process is a contraction on L²(μ).
- f is drawn from **one learned family**:

  f_{c}(λ) = λ^{c}     (a fractional power; principal branch, |λ|^c e^{ic·arg λ})
  r_{γ}(λ) = (1 − γ)/(1 − γλ)   (a normalised resolvent: the discounted future, the successor representation)

**The filter (every tick), with real presentations.**
- Φ_B = f_1(K_t(a_{t−1})) = κ-projected K_t(a_{t−1}).
- Q = R̂_t.
- The presentation is (Π_{O,t}, φ_{O}(z_t), ∞) on the observed blocks. With infinite precision, the observed blocks are set exactly.
- The latent block is updated by Schur conditioning through the predicted cross-covariance S⁻_{h,O}. That is the only way the latent block learns anything about what was sensed.

**Gaps.**
- At a gap tick Φ_B = κ(K̄_t)^{c_θ(Δ_t)}.
- **c_θ : R_{>0} → R_{≥0} is a learned monotone function of elapsed world time**, with c_θ(one tick) = 1.
- The process term uses the same exponent: Q = Σ_{k<⌈c⌉} K̄^k R̂ K̄^{kᵀ} (a Lyapunov sum, truncated in closed form through the eigenbasis).

Three regimes are reachable by learning, not set:
- c ≡ 1 during the gap: no ticks during absence, so nothing changes (an opportunity clock);
- c(Δ) = Δ/tick: every mode decays by |λ|^{Δ}, which is exponential in world time (a world clock);
- c(Δ) ∝ log(1 + Δ/τ): each mode decays as (1 + Δ/τ)^{log|λ|} (check C7). **That is a power law in world time, with a per-mode exponent equal to the log-modulus of that mode's estimated eigenvalue.**

So the operation does not choose between exponential and power-law forgetting across absences. It contains both, and a mode's persistence across a day is read from its eigenvalue.

**Reads over any horizon, with no presentation.**
- Ŷ_t^{(j)} := f_j(K̄_t) m_t⁺, for a bank of M learned members f_j of the family above (M ≈ 4–8, §11).
- A resolvent read Π_b r_γ(K̄) m_t is, by the Koopman (Bellman) identity, the **discounted expected future of the body observables** under her habitual inputs (check C4).
- These are the multi-horizon predictive state. A predictive state representation is exactly this: a state made of predictions of future observables. Here they are read out of a state that is the operator.

### 2.4 Level B, reading the other through her own operator

- The presentation puts his lifted face and voice, φ_o(p_t), into **her own** output block Π_o. This is possible because the lift is weight-tied.
- It is conditioned on the stationary joint covariance of her own observables, Σ_stat := G_t (the ψ_0 block), with no prediction (Φ = I):

  û_t^{←p} = μ_G + G_{·,o} (G_{o,o} + Λ_0^{(o)})^{-1} (φ_o(p_t) − μ_{G,o})

- Its body and latent blocks are what her own state is, by her own history, when her face and voice look like this. That inverts her generative mapping (Principle 3; Yoshida and Man's inversion), done by the same Schur step.
- The read enters the next tick's lift as one more typed channel (an "attributed" block). Whether, when and how strongly it predicts anything is left to the operator.

### 2.5 Level B, the act: condition her next input on the satiated future

Here X = a_t.

**The habit prior** is the predictor with no need:
- â_t := the efference-copy block of Π_o K̄_t m_t⁺, with covariance Σ_a from the predicted covariance.
- She does, by default, what her own operator predicts she does.

**The presentations:**
- for each horizon read f_j, the predicted body after acting now and then behaving habitually,

  β_j(a) := Π_b f_j(K̄_t) K_t(a) m_t⁺,

  which is **affine in a** because ψ is affine in a;
- presented at value b*, with precision

  Ω_{j,t} := diag( ω_{θ,j}( |b_t − b*| ⊘ σ̂_b ) ).

  **ω_θ is learned and monotone, with ω_θ(0) = 0.** σ̂_b is the body's own running spread, a statistic of the state.

**The result** is the Schur step:

  a_t = â_t + Σ_a Jᵀ (J Σ_a Jᵀ + Ω_t^{-1})^{-1} (b* − β(â_t)),  J := ∂β/∂a (stacked over j).

- When every deficit is zero, Ω_t = 0. The second term vanishes **exactly**: the pull fades to zero at satiation (the IS-9 constraint).
- The need pulls in proportion to how much her own operator says an action now moves the body later (J), and against how certain her habit is (Σ_a).
- **Pseudo-presentations (needs) are never written.** Level A conditions only on transitions that happened, x_t → y_t. A need moves her output and, through lived consequences, her operator. It never moves the operator directly.

### 2.6 One tick, in order

1. Level-B filter: (m_{t−1}⁺, S_{t−1}⁺) → (m_t⁺, S_t⁺), using K_{t−1}(a_{t−1}) and z_t.
2. Level-A write: transition (x_t, y_t) into 𝒮. Every k ticks, the spectral transport (𝒫_A).
3. Level-B reads: horizons Ŷ^{(j)}, the attribution û^{←p}, the act a_t.

Outputs are a_t and any readout of (m_t⁺, Ŷ_t, 𝒮_t) (§8).

---

## 3. What it can represent

**R1. Nonlinear dynamics, linearly.**
- If span(φ, h) contains a finite Koopman-invariant subspace, K is exact on it, and every prediction is exact in expectation.
- Otherwise the batch limit is the Galerkin (EDMD) projection of the Koopman operator onto that span. It converges as data accrue, for q → 0 (Korda and Mezić 2018, EDMD convergence).
- Because φ̃ is learned and the latent block is filtered, the span is trained toward invariance (§5).

**R2. Content-dependent, history-dependent transitions.**
- K_t is a nonlinear function of the whole history (it contains a matrix inverse of the second moments). The fast step is linear in m, but which linear map applies depends on everything she has lived.
- This is the sense in which linear attention is nonlinear in its sequence, made exact. With linearly independent keys, the regularised inverse retrieves without crosstalk.
- The bilinear term Σ_j ψ_j(a) K^{(j)} makes her own action select the dynamics. It is the selective transition of Mamba, but the transition is **estimated from her experience**, not projected by trained weights.

**R3. Multistability without a nonlinearity in the read.**
- The indicator function of a basin of attraction is a Koopman eigenfunction with eigenvalue 1. Indicators of almost-invariant (metastable) sets are eigenfunctions with eigenvalue near 1.
- So a lift can hold several coexisting attractors and slow switches between them inside a linear operator.
- Their number is read from the spectral gap. Their memberships come from PCCA+ on the leading eigenvectors (Deuflhard and Weber 2005). Neither is set.

**R4. Time scales as estimated quantities.**
- Each persistence |λ_k| and frequency arg λ_k is estimated from her experience and moves when experience changes.
- Across gaps, persistence obeys c_θ (§2.3).
- What survives a day is decided by the spectrum. No per-variable time constant is set anywhere.

**R5. Any-horizon and any-observable anticipation in one read.**
- f(K) for powers and resolvents gives the expected future of every observable at once, at any horizon or discount, from the current belief.
- Attention needs depth that grows with the horizon to compose a transition with itself. Here composition is the functional calculus.

**R6. Structure over people, relationships and topics, as a field of operators.**
- The lift carries continuous features of who is present and of what is being said.
- The operator's columns over those coordinates, and the ψ-modulated family K(a), form a learned field of transition operators over a learned space.
- The dynamics in the presence of one partner can differ from the dynamics with another without a slot, table or label for either. They differ because the feature coordinates differ.

**R7. Uncertainty as state.**
- The MNIW posterior gives, at no extra cost, the predictive covariance of any read and the **information gain of an action on the operator**: ½ log(1 + x(a)ᵀ P x(a)).
- The operation computes this but does not use it in the act read (§12 says where it could).

**What it cannot represent, stated as limits:**
- **L1. No winner-take-all recall of one past episode.**
  - The primal read is a Gaussian conditional: linear in the presented evidence, and it averages.
  - A sharp, discrete recall of one afternoon among many similar ones is not available in the primal form.
  - The dual (kernel) form is: with a stored dictionary of N past lifts, the read becomes Σ_s α_s(q) φ(z_{s+1}) with α = (G_N + λI)^{-1} k_N(q). That is attention with a linear solve in place of the softmax. It costs O(N²).
  - The operation is defined in both forms. The primal is the default (§11).
- **L2. No multimodal predictive density.**
  - In finite d, f(K)m is a mean embedding of the future, not a density.
  - Two incompatible futures are represented as their embedded mixture. A characteristic kernel would separate them only as d → ∞.
- **L3. Non-normal transients.** For non-normal K, ‖f(K)‖ can exceed max |f(λ)| by up to cond(W) (§7).

---

## 4. Inductive bias, and why it fits an internal state

1. **What persists is what proved predictable.**
   - The forgetting function q_θ acts on canonical correlations.
   - Modes in which the present strongly predicts the next tick are the candidates to be kept; modes that are noise are the candidates to be let go.
   - Whether persistent modes are in fact protected is **learned** (q_θ need not be decreasing). The bias is only that plasticity is indexed by predictability. This is the operator-theory reading of "spectral structure as what persists".
2. **Directions are ranked by predictability, not variance.** The objective is the VAMP score (§5). That is constraints K7, met by the objective itself rather than by a reduction attached afterwards.
3. **Linear in observables, nonlinear in states.**
   - All content dependence sits in the lift and in the history-dependent estimate.
   - The step itself is conditioning, which is cheap, exact and composable.
   - This is the bet of Koopman theory: a rich lift buys linear structure, and linear structure buys a spectrum, a calculus and closed-form inference.
4. **One geometry for perceiving, predicting, reading the other and acting.** All four are Schur steps in the same second-moment geometry. A feeling-like region of m (§8) is therefore, at once:
   - something she perceives (filtered);
   - something she expects (horizon reads);
   - something she attributes (through the tied lift);
   - something that moves her output (through J).
5. **The innate start is an operator, not a rule table.** M_0 is the population transfer operator learned offline. Living updates depart from it at a rate set by evidence. That is how very little personal data can matter (K10): one person's hours update a structured prior; they do not train from zero.

---

## 5. How it learns

**Two timescales of learning, one of which is the operation itself.**
- *Inner (living):* Level A. No gradient and no learning rate. The step size is the posterior covariance P, and forgetting is q_θ.
- *Outer (offline on recorded dyads and session sequences; slowly during living):* θ = (φ̃, ψ, W_a, q_θ, c_θ, the f_j parameters, ω_θ, M_0, Λ_0, Ψ_0).

**Objective: the online whitened prediction residual.**

  𝓛_pred(θ) = Σ_t (1/|O_{t+1}|) ε̃_{t+1}ᵀ (Π_O Ĉ_t Π_Oᵀ)^{-1} ε̃_{t+1},

  ε̃_{t+1} := φ_O(z_{t+1}) − Π_O K_t(a_t) m_t⁺,

with K_t the **online** estimate carried through the sequence.

Its batch, stationary limit is the VAMP-2 score:
- tr(C₁₁^{-1} R) = d − ‖C₁₁^{-1/2} C₁₀ C₀₀^{-1/2}‖_F² (check C1, exact to 1e-15).
- Minimising the whitened residual of the optimal linear predictor is maximising the sum of squared canonical correlations (Wu and Noé 2020; the objective of VAMPnets, Mardt et al. 2018).

Two properties follow:
- **No collapse.** The score is invariant to invertible linear transforms of the lift. Shrinking or duplicating features gains nothing.
- **Anchors.** The body block is raw, so the residual on the body is always in the loss. That pins the lift to what her needs are made of.

**Gap pairs.** Cross-session gaps in the recorded session sequences (same pair; minutes to an hour apart) give gap ticks. They train c_θ, and the M_0 part under gaps, through the same residual.

**The living score.** It trains the act read's ω_θ and f_j, and is the only non-predictive term:

  𝓛_live(θ) = Σ_t ‖(b_{t+1} − b*) ⊘ σ̂_b‖²

- This is homeostatic, not maximising. It is zero at the set point and has no term in his expressions (Principle 6).
- It exists only in living, or in replay of lived sequences. Offline, ω_θ keeps its prior (§12).

**Credit over time.**
- The outer gradient flows through the carried state. K_t depends on every past (x_s, y_s) through Λ_t and the K recursion.
- Offline, the recursion is unrolled in chunks, with the dual form of RLS (as the Mesa layer and test-time-training layers do). Within a chunk the gradient is exact, and the carried (K, Λ) is passed between chunks.
- Across sessions in a sequence, the carried state is passed with gradients truncated after N_s sessions (a learning hyperparameter).
- This is how q_θ gets credit. Forgetting a mode too early raises the residual many ticks or sessions later, and the unrolled recursion sees it.

**Stability.**
- *Write:* Λ_t ⪰ Λ_0 at every step (C6), so P_t ⪯ P_0 and there is no windup. The MNIW form is closed under both 𝒫_A and 𝒰_A. With q_θ bounded and the input persistently exciting, K_t tracks a slowly varying operator with a per-mode effective window of about 1/q_θ(s_k).
- *Filter:* Φ_B is κ-projected (spectral radius ≤ 1). R̂ ⪰ Ψ_0/(n − d − 1) ≻ 0. So S_t stays bounded whenever the latent block is detectable through the observed blocks. If it is not, its covariance converges to its prior level, which is honest ignorance.
- *Convergence under held input:*
  - with a stationary ergodic input and q → 0, K_t converges to the EDMD Galerkin limit;
  - with q > 0 it converges in distribution to a neighbourhood of that limit, whose width scales with q_θ;
  - the fast state converges to the stationary Kalman filter of the current operator.
- *Act:* a single Schur step with a positive-definite inner matrix. No iteration, no divergence.

---

## 6. Cost

Proposed sizes: d_o ≈ 192, d_ℓ ≈ 64, so d = 256; r = 4, so rd = 1024; M = 6 horizon reads; spectral step every k = 30 ticks.

**State:**

| Part | Size | Memory |
|---|---|---|
| K | 256 × 1024 | 1 MB |
| Λ and P (both kept) | 2 × 1024² | 8 MB |
| Ψ, S, G | d² each | small |

That is about 10 MB in total, well inside the 3 GB live budget.

**Per tick:**

| Step | Cost |
|---|---|
| RLS rank-one update | O((rd)²) ≈ 2–3 M multiply-adds |
| Filter | O(d³) ≈ 17 M |
| Act | O(d² n_a) |

**Every k ticks:**
- SVD and eigendecomposition: O(d³) ≈ 17 M each;
- information transport and its inverse: O((rd)³) ≈ 1 G.

Amortised, that is about 40 M flop per tick, or about 1.2 G flop/s at 30 Hz. The M1 Pro GPU runs it comfortably.

**Offline training.** Seamless is about 20 k interactions × 4 min × 30 Hz ≈ 1.4·10⁸ ticks.
- The dominant inner cost is O(T (rd)²) ≈ 1.5·10¹⁴ multiply-adds forward. Backward and the periodic cubic steps bring it to about 10¹⁵ flop.
- That is hours on one A100 or H100 class GPU, about tens of dollars per run, within problem-internal-state-v2's compute rule.
- Chunked unrolling with checkpointing bounds activation memory at O(chunk · rd).

**Dual (episodic) form:** O(N²) per read with an N-sample dictionary, sparsified by approximate linear dependence (Engel, Mannor and Meir 2004). It is an option, not the default.

---

## 7. Failure modes, each with its repair

| Failure | Mechanism | Repair inside the operation |
|---|---|---|
| F1. Spectral pollution | EDMD's finite-section spectrum contains spurious eigenvalues that are not in the Koopman spectrum. Slow-looking modes that are artefacts would be "kept" | Residual DMD (Colbrook and Townsend 2024): each eigenpair's residual ‖(K − λ)w‖ in the Ĉ metric is computable from the same statistics. Weight f by a learned decreasing function of the residual, so that an eigenvalue earns persistence only by being a true one |
| F2. Ill-conditioned eigenbasis | Non-normal K̄: W^{-1} is unstable, and f(K) has transient growth | Compute the functional calculus by a Schur decomposition (Parlett recurrence), and do the forgetting in the canonical (SVD) basis, which is orthogonal by construction (that is why 𝒫_A uses Ǩ's SVD and not K's eigenvectors) |
| F3. Predictable but irrelevant features | The VAMP score rewards any slow, predictable feature, such as lighting or camera drift | The raw body block always carries residual. Optionally, weight the score per block by a learned weight normalised to a fixed total. This is still unnamed. Irrelevance is a real limit of a purely predictive objective (§12) |
| F4. Latent-block identifiability | Online EM on a latent block has gauge freedom (any invertible transform of h) and can be dead at start (zero cross-covariance) | M_0 (learned offline) breaks the symmetry. The gauge is harmless, because all reads are gauge-invariant (conditionals). The whitened objective removes scale collapse |
| F5. Rare inputs | ψ_j columns for rare actions are poorly estimated. Gap pairs are rare in living (a few per day) | The prior M_0 carries them. The posterior covariance says how little is known, and the act read's Σ_a shrinks the pull through J accordingly. Living adds evidence slowly. This is a property, not a bug, but it means cross-day structure is mostly innate for weeks |
| F6. Missing-target optimism | Imputed target rows still shrink the shared P | Separate P per channel group (block-diagonal across output groups), at k times the memory |
| F7. Averaging (L1) | Specific episodes blur | Dual form with a sparsified dictionary; or a mixture of operators indexed by PCCA+ membership. The second is a structural extension, flagged, not taken here |
| F8. Linear-Gaussian act | The act read is one Schur step through a first-order (act-now) Jacobian. Plans that need a sequence of unusual inputs are not found | Iterate the read over a short horizon of inputs (a linear-quadratic program in the lifted space, as in Koopman model-predictive control). It is still conditioning, but costs more. Left as room |

---

## 8. Breadth: what could emerge

Everything in this section is an **illustration** of what the operation could come to do after learning from data. None of it is a part of the mechanism.

- *Illustration (mood as a slow mode).* A run of inputs excites a mode with |λ| close to 1. Its coordinate in m then outlasts the inputs and colours every horizon read and the act's habit prior, until it decays at its estimated rate. With c_θ logarithmic, it decays across a night as a power law.
- *Illustration (anticipation).* A resolvent read of the body block can show a deficit coming before the body variable moves. The act then responds to a predicted need. That is allostasis, as a read, not as a rule.
- *Illustration (person-specific dynamics).* The same perceived features lead to different next-tick predictions in the presence of different people, because the operator's columns over person features have been written by different transitions.
- *Illustration (mirroring).* With tied lifts, if recorded dyads carry p → o transitions, her habit prior will move her face toward his. Nothing adds or prevents it (Principle 3).
- *Illustration (discrete-seeming states).* A spectral gap after the third eigenvalue would yield three metastable sets in m. That looks like a few recurring "states" with switching rates, though no state was named. Their number can change as she lives.
- *Illustration (temperament).* If q_θ learns to protect high-s modes, the top canonical subspace becomes the slowest-moving part of her: a temperament that survives restarts (S6), because it lives in 𝒮, not in θ.

**Readouts, not variables (Principle 2).**
- A valence-like quantity can be read as −d/dt of Σ_j ‖Ω_j^{1/2}(β_j(â) − b*)‖²: the rate at which her predicted deficits are falling.
- An arousal-like quantity can be read as the whitened innovation norm ‖Ĉ^{-1/2} ε̃‖.
- Neither is used by the operation.

---

## 9. Against existing operations, in the original

**Softmax attention** (Vaswani et al. 2017).
- o = Σ_s softmax(qᵀk_s) v_s is a Nadaraya–Watson kernel smoother with an exponential kernel (Tsai et al. 2019, the kernel view of attention).
- It is unwhitened and averages by normalised weights.
- Spectral conditioning's dual form replaces the normalised kernel weights with kernel-ridge weights (G_N + λI)^{-1}k_N(q). That is the conditional mean embedding (Song et al. 2009), consistent for E[v | k = q], where Nadaraya–Watson is only locally consistent.
- **What attention cannot do in one layer:**
  - apply a function of its own memory to the query (K^n, (I − γK)^{-1});
  - carry a posterior covariance that says what it does not know;
  - be read from any block toward any other.
- The recent finding that trained transformers forecast dynamical systems by **implicitly** estimating a transfer operator in context (arXiv 2602.18679, 2026) is consistent with this: attention can learn to approximate what this operation does explicitly, at the cost of depth.

**Linear attention / fast weights** (Katharopoulos et al. 2020; Schlag, Irie and Schmidhuber 2021).
- S = Σ v_s φ(k_s)ᵀ, read Sφ(q). This is the cross-covariance C_{vk} without (C_kk + λ)^{-1}: a conditional mean embedding with no whitening, so it has crosstalk.
- Here (k, v) = (current lift ⊗ input, next lift). The memory is **square**: it maps the space into itself, so it can be iterated and spectrally decomposed.
- A fast-weight memory stores associations; this one stores its own dynamics.

**Delta rule, DeltaNet, gated DeltaNet, Longhorn, Mesa / test-time regression** (Schlag et al. 2021; Yang et al. 2024; Liu et al. 2024; von Oswald et al. 2023, 2025).
- The Level-A update is RLS: the delta rule with matrix step P, which is the Mesa layer's optimum and Longhorn's online-regression view.
- Gated DeltaNet's scalar decay α_t is the special case q_θ ≡ const (C2).
- **New against them, in combination:**
  1. the regression is self-supervised on time-lagged pairs of one lifted stream, so the memory is a Koopman estimate;
  2. forgetting is a **learned function of the memory's own canonical spectrum**, not a scalar or input-gated decay;
  3. the memory is read through a functional calculus, not only applied once to a query;
  4. the memory is a posterior (MNIW), and its uncertainty is used in the act.

**State-space models** (S4, Gu et al. 2022; Mamba, Gu and Dao 2023; LRU, Orvieto et al. 2023).
- h_{t+1} = Āh_t + B̄x_t. Ā is a trained parameter: HiPPO-initialised in S4, input-discretised in Mamba.
- After training, Ā never changes with experience. The time scales are fixed by training or chosen by an input gate.
- Here the transition is **estimated from her own lived transitions and keeps changing**, and its eigenvalues are the time scales.
- Orvieto et al. justify linear recurrences by a Koopman argument (a linear recurrence plus a readout MLP approximates nonlinear dynamics). This operation performs that Koopman estimation online instead of freezing it.
- An SSM's hidden state is the latent block's analogue. Here that block is filtered with an estimated cross-covariance, not driven by a fixed B̄.

**Memory networks / NTM** (Weston et al. 2015; Graves et al. 2014).
- Slots with differentiable addressing. There are no slots here. Addressing is the Schur conditional, and episodic specificity lives only in the dual form (L1).
- What NTMs have that this lacks: discrete, sharp, writable locations.

**Hopfield networks.**
- The classical Hebbian matrix Σξξᵀ is C₀₀. The asymmetric sequence rule Σξ_{s+1}ξ_sᵀ (Sompolinsky and Kanter 1986; Kleinfeld 1986) is C₁₀.
- **K = C₁₀C₀₀^{-1} is exactly the pseudo-inverse sequence rule** (Personnaz, Guyon and Dreyfus 1985; Kanter and Sompolinsky 1987) without the sign nonlinearity, in a learned lift.
- Hopfield gets attractors from the nonlinearity. This operation gets them as eigenvalue-1 and near-1 eigenfunctions of a linear operator on observables (R3), with transition rates between them readable from the spectrum.
- Modern Hopfield networks (Ramsauer et al. 2021) are softmax attention, covered above.

**Predictive coding** (Rao and Ballard 1999; Friston 2005).
- The Level-B filter is predictive coding in its exact linear-Gaussian form: the Kalman filter, as the optimal precision-weighted prediction-error update.
- Precisions are estimated (R̂, S), not set.
- The Level-A write is predictive coding's weight learning made second order (RLS instead of a Hebbian error × state gradient).

**Active inference** (Friston et al. 2017; Smith, Parr and Friston 2019).
- Action fulfils predictions under prior preferences. The act read is this in a lifted linear-Gaussian model: preferences are pseudo-observations at b* with precision ω_θ(deficit), and the action is the posterior mean of the input.
- Different from standard active inference:
  - the preference precision vanishes at satiation by construction (ω(0) = 0);
  - the epistemic term (information gain about K) is available in closed form (R7) but is not in the read.

**This field's own standard operations:**

| Operation | Source | What it is | What this adds |
|---|---|---|---|
| DMD, EDMD, kernel EDMD | Schmid 2010; Williams, Kevrekidis and Rowley 2015; Williams, Rowley and Kevrekidis 2015 | Batch least-squares estimates of the Koopman operator on a dictionary or in an RKHS | Online and Bayesian estimation, conditioning on inputs, spectral forgetting, use as a sequence state |
| Online DMD | Zhang, Rowley, Deem and Cattafesta 2019 | Rank-one RLS update of the DMD operator with **scalar** exponential forgetting (the "weighting factor"); WORK-DMD (2025) with random Fourier features | Exactly q ≡ const. The canonical-spectrum forgetting and everything at Level B are new against it |
| Bayesian DMD | Takeishi et al. 2017 | Batch posterior over modes | Here the posterior is conjugate and recursive |
| DMD with control, bilinear Koopman, Koopman MPC | Proctor, Brunton and Kutz 2016; Surana 2016; Goswami and Paley 2017; Peitz, Otto and Rowley 2020; Korda and Mezić 2018 | The K(a) = Σψ_j(a)K^{(j)} form and MPC over it | Here the operator is learned online, and the act is a one-step conditioning with a satiable precision, not a cost-minimising controller |
| Conditional mean embeddings, kernel Bayes rule, kernel Kalman rule | Song et al. 2009; Fukumizu, Song and Gretton 2013; Gebhardt, Kupcsik and Neumann 2019 | The Schur primitive in an RKHS | Here it is applied to a learned finite lift, with the operator itself as a filtered object |
| Predictive state representations / two-stage regression | Boots, Siddiqi and Gordon 2011; Hefny, Downey and Gordon 2015 | State as expected future features | The horizon reads are a PSR computed by the functional calculus instead of regressed separately |
| VAMP and VAMPnets | Wu and Noé 2020; Mardt, Pasquali, Wu and Noé 2018 | Batch canonical decomposition and its score as a training loss | The score is computed **online, through a carried, forgetting estimate**, and the same canonical correlations control forgetting |
| Koopa | Liu et al. 2023 | Fits operators on local windows for non-stationary forecasting | A feed-forward forecaster, not a carried state; no forgetting law |
| KARL | Rozwood et al. 2024 | Uses Koopman operators for the Bellman continuation (values as Koopman observables) | The resolvent read of body observables is the same identity; KARL optimises reward, while here the pull is a satiable, deficit-precision conditioning |
| PCCA+ / almost-invariant sets | Deuflhard and Weber 2005; Dellnitz and Junge 1999 | Metastable sets from eigenvectors | Used here only as a readout (R3) |

**What I claim as new, cautiously.** I found no prior work with these, alone or together:
- **(N1)** RLS forgetting indexed by the estimator's own canonical (Koopman singular) spectrum through a learned function q_θ(s), with the residual's forgetting tied to q_θ(0). Directional and matrix forgetting in RLS exist (Goel and Bernstein; Lai and Bernstein's subspace-of-information forgetting), but they forget along the regressor's excitation, not along the dynamics' predictability.
- **(N2)** A learned spectral clock c_θ(Δ) that turns one estimated eigenvalue into exponential, frozen or power-law decay across irregular gaps.
- **(N3)** One conditioning primitive used for the write, the filter, horizon reads, reading another through tied lifts, and a satiable act. Its predict half is always a spectral function of the same operator.
- **(N4)** The VAMP score as the outer loss of a carried, online-estimated operator, so that representation learning and forgetting share one quantity.

Each ingredient has an ancestor. Critics should check N1 and N2 hardest. They are the claims that, if they hold, put real content into "spectral structure as what persists".

---

## 10. Closeness to the evidential mobility flow of rounds CA/CB

**I end close to EMF on three points, and say so:**
1. **The write.** CCB1 asks CC1 to make RLS/Kalman (the Mesa step) EMF's default latent step. My Level-A write is that step, applied to the whole lift.
2. **The act.** "Her output descends the surprise of the current key plus the set point, presented with precision equal to the deficit in body units" (CB1) is, in a linear-Gaussian model, the same as my act read: the Schur posterior of the input under a set-point pseudo-observation with deficit precision. My ω_θ is the "learned monotone g with g(0) = 0" that CCB1 §6 asks CC2 for.
3. **The dichotomy.** Needs are read, never written. I reached it from operator theory: pseudo-observations condition the *fast* belief but are not transitions, and only transitions enter Level A. It is CB1's split.

**What operator theory adds:**
- **A1. A spectrum.**
  - EMF's state is a set of items with counts. Its time scales are per-item clocks (CB2: hazard posteriors on mass and drift volatility on content).
  - Here the time scales are **eigenvalues of one estimated operator**, shared across content. They come with frequencies (oscillation, phase) and with metastable sets.
  - Persistence is a global spectral property of what she has lived, not an attribute stored per item.
  - The power law across gaps (CB2) reappears in N2 as a consequence of the functional calculus under a logarithmic clock. It is not a Gamma mixture of rates.
- **A2. Composition of her dynamics with itself.**
  - Because the memory is a transfer operator, powers and resolvents of it are reads (R5).
  - EMF reads items by surprise. It has no object whose iterate is a prediction at a horizon.
  - The need's pull through r_γ(K̄) is a discounted future deficit (a Bellman pullback). EMF's act presents the set point now.
- **A3. A collapse-free outer objective with a theory behind it.** CCB1 found EMF's tempered outer loss degenerate and its one-objective claim not well posed (S3). The whitened residual is the VAMP score: invariant to the lift's parametrisation, collapse-free, and equal to a variational principle for the leading singular functions of the transfer operator.
- **A4. Forgetting that is a spectral function of the state** (N1). This replaces EMF's per-item retention and CB2's clock pair with one learned function on [0,1].

**What EMF has that this lacks.** Discrete, addressable items, and mixture-level explaining away (CB2's factors). This operation averages in its primal form (L1). The two could meet: a mixture of spectral-conditioning operators indexed by PCCA+ membership would be EMF's items made into operators. I do not build it.

---

## 11. Every constant, classified

**Learned parameters** (outer loop, offline and then slowly in living):

| Constant | Role |
|---|---|
| φ̃_θ | Deep lift (weights tied across her own and his face and voice) |
| ψ̃_θ, W_a | Input features |
| q_θ : [0,1] → R_{≥0} | Plasticity as a function of canonical correlation. A small monotone-free spline or MLP |
| c_θ : R_{>0} → R_{≥0} | Gap clock. Monotone, with c(1 tick) = 1 |
| γ_j ∈ (0,1) and c_j > 0 | Parameters of the M horizon reads |
| ω_{θ,j} | Deficit precision per horizon. Monotone, ω(0) = 0 |
| M_0 | Population (innate) operator |
| Λ_0 = λ_0 I, Ψ_0 = ψ_0 I | Prior information and noise scales. Two learned scalars |
| Residual-filter function (F1 repair) | Decreasing |

**State, estimated (not constants):** K, Λ, Ψ, n, m, S, G, R̂, Ĉ, ψ̄, σ̂_b, the spectrum.

**Learning hyperparameters:**
- outer learning rate and schedule;
- chunk length for unrolling;
- N_s, the number of sessions through which gradients pass;
- the outer-loop rate during living.

**Given (innate body, Principles 2 and 6):** b* (the set points) and the identity of the body variables. They are not the search's to set. They enter only as the presentation value at Level B.

**Argued structural choices:**

| Choice | Argument |
|---|---|
| Lift contains 1 and raw b | Means become second moments. Every deficit is exactly a linear observable, so satiation (Ω = 0) is exact rather than approximate. And the body anchors the objective (F3) |
| Weight-tied lifts for her own and his face and voice | Principle 3: he is perceived in the coordinates of her own body. Without tying, the attribution read (§2.4) has no meaning |
| Window w (≈ 1–2 s) for φ̃ | Time-delay (Hankel) embedding: Takens and Koopman practice (Arbabi and Mezić 2017; Brunton et al. 2017). It gives the lift local derivatives; longer memory belongs to the latent block and 𝒮 |
| Sizes d_o, d_ℓ, r, M | Capacity, chosen for the M1 budget (§6). The brief asks for hundreds to thousands of dimensions; d = 256 with a d × 1024 operator posterior meets it in the operator, not in a vector |
| ψ affine in a (plus ψ̃) | Makes the act read one closed-form Schur step (§2.5). A nonlinear ψ would need an iterated read (F8) |
| κ, the contraction onto the unit disc | The Koopman operator of a measure-preserving (stationary) process is an isometry on L²(μ), and a contraction for dissipative ones. An estimate outside the disc is estimation error, and iterating it would diverge |
| Forgetting in the canonical (SVD) basis, not the eigenbasis | The SVD basis is orthogonal (in the G metric), so the transport is a congruence and keeps Λ ⪰ Λ_0. The eigenbasis of a non-normal K is not, and would not |
| Residual covariance forgotten at q_θ(0) | The residual is the zero-correlation part by definition, so no new constant |
| Spectral step every k ticks | Compute only. The spectrum of a posterior over 10⁵ ticks of evidence moves little in k = 30 |
| MNIW conjugacy | Keeps the write closed-form and the uncertainty available (R7). The alternative, a point estimate, loses the act's Σ_a shrinkage and the information-gain read |
| n_0 = d + 2 | Smallest degrees of freedom with a finite IW mean |
| Primal form by default, dual as an option | Cost. L1 says what the primal loses |

**No hand-set behavioural constant, threshold or table appears.** No term, block or prior names a situation or behaviour. The channels are typed signals (constraints §1). The body and its set points are the innate part that the Principles allow.

---

## 12. Where the operation leaves room for the operator's switches

From a neutral reading, these are the places a switch would act. None is decided here.

- **The first long absence.**
  - Before any gap of hours to days has been lived, c_θ is only extrapolated beyond the gaps seen offline (minutes to an hour).
  - Whether its prior beyond that range is flat (opportunity clock: the state waits unchanged), linear (world clock: everything but the slowest modes fades) or logarithmic (power law) is a prior on c_θ's extrapolation.
  - That is the place for clock-related switches (own.time, ache.ages and the like).
- **Whether established structure can be let go.**
  - If q_θ(s → 1) → 0, modes she has found highly predictable become effectively permanent. If q_θ(1) > 0, nothing is.
  - The asymptote of q_θ near s = 1 is where detach, letgo.operator and mourn.drains-type switches would act. The data pick an interior shape, but the extreme is untested by any recording of long relationships.
- **Which operator prior a partner-specific column starts from.**
  - Columns over person features start at M_0 (population). Whether a new person's dynamics borrow from M_0 alone, or from the operator learned with earlier partners, is the prior covariance between person-feature columns.
  - That is the place for bond.any-type switches.
- **What a need may pull on.**
  - ω_θ shapes, per horizon, whether a deficit pulls on near or far futures and how steeply. That is where protest.valued-type switches would act.
  - Whether the epistemic term ½log(1 + x(a)ᵀPx(a)) enters the act read (curiosity) is a structural switch I leave open. Adding it makes the act a one-step optimisation, not pure conditioning.
- **Whether attribution may enter the operator's write** (§2.4). If attributed blocks are written as transitions, his state as she reads it shapes her dynamics. If they are only read, it does not. That is where hostile.binds-type switches would act.
- **What offline data cannot supply.** 𝓛_live exists only in living. Before living, ω_θ is at its prior.

---

## 13. Identity checks (not validation)

Files: /tmp/claude-0/cc4/chk.py and /tmp/claude-0/cc4/chk2.py. Random matrices only: no data, no simulation of any partner.

| | Check | Result |
|---|---|---|
| C1 | Whitened residual of the optimal linear predictor equals d − VAMP-2 (uncentered moments) | 4.811948488543696 vs 4.811948488543695 |
| C2 | Canonical-basis inflation with constant q equals scalar covariance inflation P(1+q) | True |
| C3 | Kalman update equals Schur conditioning of the joint Gaussian | True |
| C4 | Resolvent pullback (I − γKᵀ)^{-1}g equals the discounted series Σγ^k(Kᵀ)^k g | True |
| C5 | Singular values of Ǩ = Ĉ^{-1/2}K̄G^{1/2}, with Ĉ = K̄GK̄ᵀ + R, lie in [0,1] | max 0.998 |
| C6 | Information-form transport D^T(Λ−Λ_0)D + Λ_0 with constant q equals ρ(Λ−Λ_0) + Λ_0, and stays ⪰ Λ_0 | True, True |
| C7 | λ^{log(1+Δ)} = (1+Δ)^{log λ}: a power law in Δ | True |

One check failed, and the design was corrected for it. A first draft also transported the information-weighted mean η = KΛ by D, which is **not** mean-preserving (chk2 printed False). §2.2 now keeps K⁻ = K (a Kalman random walk) and transports only Λ. Reversion of K toward M_0 in forgotten directions (an OU form) is possible, but it needs the data-only estimate and an extra inverse. I leave it as an option.

---

## 14. Sources (read in the original where reachable; abstracts otherwise)

**Field: Koopman, transfer operators, kernel embeddings**
- Williams, Kevrekidis and Rowley 2015 (EDMD); Korda and Mezić 2018 (EDMD convergence; Koopman MPC)
- Zhang, Rowley, Deem and Cattafesta, *Online dynamic mode decomposition for time-varying systems*, SIADS 2019 (arXiv 1707.02876)
- WORK-DMD (arXiv 2510.15404)
- Wu and Noé, *Variational approach for learning Markov processes from time series data*, J. Nonlinear Sci. 2020 (arXiv 1707.04659)
- Mardt, Pasquali, Wu and Noé, *VAMPnets*, Nat. Commun. 2018 (arXiv 1710.06012)
- Song, Huang, Smola and Fukumizu 2009 (conditional mean embeddings); Fukumizu, Song and Gretton 2013 (kernel Bayes rule); Gebhardt, Kupcsik and Neumann 2019 (kernel Kalman rule)
- Hefny, Downey and Gordon 2015; Boots, Siddiqi and Gordon 2011 (predictive state representations)
- Proctor, Brunton and Kutz 2016; Surana 2016; Peitz, Otto and Rowley 2020 (control and bilinear Koopman)
- Colbrook and Townsend, CPAM 2024 (residual DMD)
- Deuflhard and Weber 2005 (PCCA+); Arbabi and Mezić 2017; Brunton et al. 2017 (Hankel and HAVOK)
- Liu et al., *Koopa*, NeurIPS 2023 (arXiv 2305.18803)
- Rozwood et al. 2024, KARL (arXiv 2403.02290)
- *Transformers for dynamical systems learn transfer operators in-context*, arXiv 2602.18679 (2026)

**Sequence models and memories**
- Tsai et al. 2019 (kernel view of attention); Katharopoulos et al. 2020; Schlag, Irie and Schmidhuber 2021
- Yang et al. 2024 (DeltaNet, gated DeltaNet); Liu et al. 2024 (Longhorn); von Oswald et al. 2023 and 2025 (Mesa)
- Gu et al. 2022 (S4); Gu and Dao 2023 (Mamba); Orvieto et al. 2023 (LRU)
- Ramsauer et al. 2021; Personnaz, Guyon and Dreyfus 1985; Kanter and Sompolinsky 1987; Sompolinsky and Kanter 1986
- Rao and Ballard 1999; Smith, Parr and Friston 2019

**RLS forgetting**
- Goel and Bernstein 2018–2020 (variable-direction and matrix forgetting)
- Lai and Bernstein 2024, SIFt-RLS (arXiv 2404.10844)

---

## Hand-back

**Core equations.**
- **Primitive.** 𝒪 = 𝒰 ∘ 𝒫, where:
  - 𝒫: μ⁻ = Φμ, Σ⁻ = ΦΣΦᵀ + Q, with Φ a spectral function of the learned operator;
  - 𝒰: Schur conditioning on presentations (H, o, Ω).
- **Level A (her operator, the slow state; MNIW posterior over K ∈ R^{d×rd}, K(a) = Σψ_j(a)K^{(j)}).**
  - Λ⁻ = Dᵀ(Λ − Λ_0)D + Λ_0, with D = (I ⊗ G^{-1/2}V diag(√(1+q_θ(s)))VᵀG^{1/2})^{-1}, where s and V are the canonical correlations and singular vectors of Ĉ^{-1/2}K̄G^{1/2};
  - then an RLS update on the lived transition (ψ(a_{t−1}) ⊗ m_{t−1}, m_t).
- **Level B (the fast belief over lifted observables plus a latent block).**
  - Filter: Φ = κ(K(a)), or κ(K̄)^{c_θ(Δ)} across gaps.
  - Horizon reads: f_j(K̄)m, with f_j ∈ {λ^c, (1−γ)/(1−γλ)}.
  - Attribution: his tied lift presented in her own output block.
  - Act: a = â + Σ_aJᵀ(JΣ_aJᵀ + Ω^{-1})^{-1}(b* − β(â)), with Ω = ω_θ(|b − b*|/σ̂), ω(0) = 0.
- **Outer loss:** the online whitened residual, which is the VAMP-2 score, plus a homeostatic living term.

**New against the closest prior work** (online DMD with scalar forgetting; Mesa, Longhorn and gated DeltaNet; VAMPnets; the kernel Bayes and Kalman rules; Koopman MPC):
- forgetting as a learned function of the estimator's own Koopman singular spectrum (N1);
- one learned spectral clock that yields frozen, exponential or power-law decay across gaps from each estimated eigenvalue (N2);
- one conditioning primitive for write, filter, horizon reads, reading the other through tied lifts, and a satiable act, whose predict half is always a spectral function of the same operator (N3);
- the VAMP score as the outer loss of a carried, forgetting estimate (N4).

It is close to EMF in its write (RLS), its act (deficit-precision completion) and its dichotomy, and says so (§10). It adds a spectrum (time scales, frequencies and metastable sets as estimated eigenstructure), self-composition through the functional calculus, and a collapse-free objective.

**Constants by class:**
- **Learned:** φ̃ (tied), ψ, W_a, q_θ, c_θ, γ_j and c_j, ω_θ, M_0, λ_0, ψ_0, the residual filter.
- **Learning hyperparameters:** rates, chunk length, session truncation N_s.
- **Structural (argued in §11):** constant and raw body in the lift, tying, window w, sizes, affine ψ, contraction κ, canonical-basis transport, residual forgetting at q(0), step period k, MNIW, n_0 = d + 2, primal default.
- **Given:** b*.

**Main open weaknesses:**
- **L1.** Averaging: no sharp episodic recall in the primal form. The dual form is attention-like and costs O(N²).
- **F1/F2.** Spectral pollution and non-normal ill-conditioning. They are repairable with residual DMD and a Schur-form calculus, but they bear directly on what is "kept".
- **F3.** A purely predictive objective rewards irrelevant slow features.
- **F5.** Rare inputs and gaps leave cross-day structure mostly innate (M_0) for weeks.
- **F8.** The act is a one-step, first-order conditioning.
- **Latent block.** It is online EM, with a gauge and a cold-start dependence on M_0.
- **Novelty to check.** N1 and N2 are the claims a critic should check hardest against the RLS-forgetting and DMD literature.
