# CC3: Transport, reweigh, create. Her state as a measure moved by one unbalanced-transport proximal step

Designer CC3, round CC (new start; field: optimal transport and gradient flows on measures). Written 2026-12-14. Bound by 00-brief.md, problem-core-operation.md, brief.md (Goal, Long-term goal, Principles), problem-internal-state-v2.md and constraints.md §1–3. I read the CA/CB critics only to know what has been tried. The design starts from transport, not from the evidential flow. §12 says where it ends up close to that flow and what transport adds.

No validation was run. The only computations are five identity checks of equations used below (§14), in /tmp/claude-0/cc3/check.py.

---

## 0. The operation in one paragraph

Her state is a finite nonnegative measure μ on a learned content space X = R^d. Positions in X are content, and mass is how much of that content she holds. Each tick, the present (every typed input item now available, her own efference, and her body's deviations from set point) is also a measure, ν_t, with mass equal to duration × a learned rate. One learned free energy F_t[μ] scores how well her state accounts for the present. Its main term is an entropic unbalanced optimal-transport cost between μ and ν_t, under a learned cost c_θ. The operation moves μ by **one proximal (JKO) step of F_t in the Hellinger–Kantorovich (Wasserstein–Fisher–Rao) geometry, taken from the state's own prediction, with the step length equal to the real elapsed time**:

  **μ_t = argmin_μ  F_t[μ] + HK²_δ(μ, μ_t⁻) / (2Δt),  μ_t⁻ = (Φ^{Δt}_{b_θ})_# μ_{t−1}.**

Here Φ_{b_θ} is the flow of a learned mean-field velocity field (the non-gradient, predictive part). The one step does three things, and all three come from the single argmin:
- it **transports** mass toward what it explains (a Sinkhorn cross-attention write);
- it **reweighs** mass multiplicatively by how much of it the present used;
- it **creates** mass where the present is unexplained, and destroys mass that a present channel shows to be absent.

The threshold between modifying held content and creating new content is not set. It is the cone geometry of HK, a distance πδ, together with a demand threshold 2δ²/Δt that the same argmin produces. Her act is a minimisation of the same F_t over her own efference atom. Its first-order condition is attention over her state, with Sinkhorn potentials as biases. The outer loss is the same F, scored at the predicted state before the update.

The analogue of attention: attention moves information between tokens through a normalised coupling. This operation moves **mass**, through a coupling normalised softly on **both** sides, and it may create or destroy that mass. Her state is what is left behind.

---

## 1. Objects (shapes and spaces)

| Symbol | Space | Meaning |
|---|---|---|
| X | R^d, d ≈ 32–128 | the learned content space. Nothing in it is named |
| μ_t = Σ_{i≤n} m_i δ_{z_i} | M_+(X); z_i ∈ R^d, m_i ≥ 0; n ≤ n_max | her state, a finite measure. A particle with m_i = 0 is an empty slot. The operation is defined on M_+(X); particles are its discretisation (§4.3) |
| T | finite set of channel types | his face/head/gaze/prosody (H_F), his words (H_T), her own face and voice (O_y), her own words (O_w), body (B). Typing follows constraints §1 |
| U_τ | R^{d_τ} | the feature space of type τ, after a learned type encoder |
| ν_t^τ = Σ_{a} w_a δ_{u_a} | M_+(U_τ) | the present measure of type τ. Atoms are the items of that type in the tick. Mass w_a = Δt·ω_τ for an exteroceptive item (ω_τ is a learned rate) |
| ν_t^B = Σ_k Δt·g_θ(\|δ_k\|/σ_k) δ_{e_θ(k, sgn δ_k)} | M_+(U_B) | body atoms. δ_k is the deviation of innate body variable k; g_θ is learned, monotone, with g_θ(0) = 0; e_θ is a learned embedding of (variable, side) |
| A_t ⊆ T | | the channels available now (sensor present). An unavailable channel contributes no term (§2.1) |
| Δt | R_+ | the real time elapsed since the last tick, which may be irregular, from tens of ms to days |
| θ | | all learned parameters (§10) |

Principle 1 holds: every atom is a continuous feature, never a label. Principle 2 holds: δ_k are innate body variables, and no emotion variable exists anywhere. Principle 4 holds: nothing in this file gives Claude μ (see §11 for the port).

---

## 2. The free energy F_t

  F_t[μ] = Σ_{τ∈A_t} U_τ[μ ; ν_t^τ]  +  ½ ∬ W_θ(x,y) dμ(x) dμ(y)  +  ∫ V_θ(x) dμ(x).

This is one learned functional on measures, written in three parts the way attention is written with Q, K and V. Each part is argued.

### 2.1 Explaining the present: typed entropic unbalanced transport

For each available type τ:

  U_τ[μ; ν] = min_{π ∈ M_+(X×U_τ)}  ∫ c_τ dπ + ε_τ KL(π | μ⊗ν) + ∫ρ^s_τ d(KL-density of π₁ | μ) + ∫ρ^in_τ d(KL-density of π₂ | ν),

with the generalised KL(a|b) = ∫ (a log(a/b) − a + b), and with spatially varying relaxation weights inside it: ρ^s_τ(x) on the state side and ρ^in_τ(u) on the input side. The learned cost is

  c_τ(x, u) = ½ ‖G_τ(x) − u‖²_{Λ_τ},

where G_τ : X → U_τ is a learned decoder (what content x predicts a type-τ item to look like) and Λ_τ ≻ 0 is a learned precision.

**Why per-type plans, summed.** One plan over all types would make a particle split its mass between explaining his face and explaining his words. Separate plans let one particle be fully used by several channels at once, so **binding across channels is co-explanation.** A particle that explains in several channels grows in each (§3).

**Why only available channels.** For a channel with no sensor, U(μ, 0) = ∫ρ^s dμ would be a uniform rent that destroys mass for lack of a sensor. Dropping unavailable channels separates **absence of evidence** (no term) from **evidence of absence**: the channel is on, the expected content is not in it, and state mass at x pays ρ^s_τ(x). This is a fact about sensors (constraints §1 typing), not about a situation.

**Discrete form (what runs).** For particles (m_i, z_i) and atoms (w_a, u_a), with C_ia = c_τ(z_i, u_a), and writing κ_i = ρ^s_i ε/(ρ^s_i + ε) and κ_a = ρ^in_a ε/(ρ^in_a + ε), the Sinkhorn fixed point is

  f_i = −κ_i log Σ_a w_a exp((g_a − C_ia)/ε),  g_a = −κ_a log Σ_i m_i exp((f_i − C_ia)/ε),
  π_ia = m_i w_a exp((f_i + g_a − C_ia)/ε).

This is the scaling algorithm of Chizat, Peyré, Schmitzer and Vialard (2018), with pointwise ρ.

### 2.2 The state acts on itself

  W_θ(x, y) = κ − k_θ(x, y),  with 0 ≤ k_θ ≤ (1 − η₀) κ,

where k_θ is a learned affinity kernel (a small network, symmetric, bounded) and κ > 0 is learned. Under the reweighing part of the flow, the first variation κ μ(X) − ∫k(x,·)dμ means two things:
- all mass competes for one budget (crowding, a global divisive normalisation);
- content that the state itself supports through k is sustained against loss (self-excitation).

Under the transport part, −∇_x ∫k(x,y)dμ(y) is aggregation. The bound k ≤ (1−η₀)κ makes ½∬W dμdμ ≥ ½η₀κ μ(X)², so F is coercive in total mass. Argued structural choice: without it, the self-excitation in the Fisher–Rao part can grow mass without limit.

### 2.3 Holding cost

V_θ(x) ≥ 0 is a learned potential: what it costs to hold a unit of mass at content x when nothing explains it. In a long silence V and W alone govern the state (§5.5).

### 2.4 The first variation (the quantity that drives everything)

Let s^τ(x) = dπ^τ₁/dμ(x) be the **matched fraction** of state mass at x in channel τ. By the dual optimality, s^τ = exp(−f^τ/ρ^s_τ). The envelope theorem on the primal gives

  Ψ_t(x) := δF_t/δμ(x) = Σ_{τ∈A_t} [ ρ^s_τ(x)(1 − s^τ(x)) + ε_τ(ν_t^τ(U_τ) − s^τ(x)) ] + κ μ(X) − ∫k_θ(x,y)dμ(y) + V_θ(x),

and, for particle positions (Danskin),

  ∂F_t/∂z_i = Σ_τ Σ_a π^τ_ia ∇_z c_τ(z_i, u_a) + m_i ∇_x(κμ(X) − ∫k dμ + V)(z_i),

so the force per unit mass is ∇Ψ restricted to particles: (1/m_i)Σ_a π_ia ∇c = s_i E_{a∼π(·|i)}[∇_z c(z_i, u_a)].

Both identities were checked to 6 digits against finite differences of a converged discrete UOT (§14, checks 1–2). The term ε ν(U) is a uniform rent per unit state mass, proportional to the present input mass. It comes from the product reference μ⊗ν and is kept because it is exact.

**The demand field.** Ψ is defined everywhere on X, not only on the support of μ. At a point x where μ has no mass, the dual condition solved pointwise gives

  s^τ(x) = S^τ(x)^{ε/(ρ^s+ε)},  S^τ(x) = Σ_a w_a exp((g_a − c_τ(x, u_a))/ε)

(checked to 15 digits by inserting a 10⁻⁹-mass probe; §14, check 3). An unexplained input atom has a large g_a, because its marginal is unmet. So S peaks at the preimages under G_τ of what the present contains and her state does not yet explain. This field is "what would be matched if she held content here". It is a readable field over the whole content space.

---

## 3. The geometry: Hellinger–Kantorovich (WFR)

Paths of measures obey ∂_s μ + ∇·(μ v) = μ r. I take the action

  HK²_δ(μ₀, μ₁) = inf ∫₀¹ ∫ ( |v|² + δ² r² ) dμ_s ds

(Kondratyev, Monsaingeon and Vorotnikov 2016; Chizat et al. 2018; Liero, Mielke and Savaré 2016/2018; the normalisation here is mine). Three facts are used:
- **Gradient flow.** The HK gradient flow of F is ∂_t μ = ∇·(μ∇Ψ) − δ⁻² μΨ: mass moves down ∇Ψ, and grows or decays at rate −Ψ/δ².
- **√-mass is Euclidean in the reweighing part.** For pure growth at a point, r = ṁ/m, and with q = √m the action is 4δ²∫q̇², so the Hellinger part of HK² is 4δ² Σ(√m − √m′)².
- **The cone threshold.** Between two Dirac masses, HK²_δ(m₀δ_x, m₁δ_y) = 4δ²(m₀ + m₁ − 2√(m₀m₁) cos(min(|x−y|/(2δ), π/2))). So mass is **never transported farther than πδ**. Beyond that it is cheaper to destroy it where it is and create it where it is needed.

The last fact is the design's **derived novelty boundary**. Content within πδ of held content is a modification, made by moving mass. Content farther away is a new creation, made by birth. δ is learned (§10).

---

## 4. The operation

### 4.1 Continuous law (what the step discretises)

  ∂_t μ = −∇·(μ b_θ[μ]) + ∇·(μ ∇Ψ_t) − δ⁻² μ Ψ_t.

The second and third terms are the HK gradient flow of F_t (dissipative). The first term is a learned McKean–Vlasov velocity, the predictive part, which is in general not a gradient:

  b_θ[μ](x) = h_θ(·) ∫ exp(⟨Q_θx, K_θy⟩) V_θ(y) dμ(y) / ∫ exp(⟨Q_θx, K_θy⟩) dμ(y),

a mass-weighted self-attention vector field (logits include log m_j). This is the field whose flow is studied as the continuous-depth transformer (Sander et al. 2022; Geshkovski, Letrouit, Polyanskiy and Rigollet 2023). Here it runs in lived time, not depth. h_θ is a bounded learned gain, so |b| ≤ b_max.

### 4.2 The discrete step (the operation proper)

For a tick with elapsed time Δt:

  (P) predict:  μ_t⁻ = (Φ^{Δt}_{b_θ})_# μ_{t−1}  (positions flow under b_θ for time Δt; masses unchanged).
  (U) update:  μ_t = argmin_{μ ∈ M_+(X)}  F_t[μ] + HK²_δ(μ, μ_t⁻)/(2Δt).

This is the JKO scheme for the HK gradient flow (Gallouët and Monsaingeon 2017 give the splitting form), applied from the predicted measure, so the whole is a predict/correct filter on measures. **The step length is the real elapsed time.** This is an argued structural choice: an implicit step is stable for any Δt. A gap of a day is one step, and as Δt → ∞ the update tends to argmin F_t, her resting configuration under that present. Nothing about the gap is hand-scheduled. An overall time scale is not a separate constant, because scaling F is equivalent to scaling Δt and the scale of F is learned through Λ_τ, ρ, κ and V.

### 4.3 Particle realisation (the stationarity system of (U))

On particles, the JKO stationarity in the W/FR splitting approximation is

  (z_i − z_i⁻)/Δt = −∇Ψ_t(z_i)                    (implicit Euler, transport)
  √m_i = √m_i⁻ · 2δ² / (2δ² + Δt Ψ_t(z_i))           (implicit Hellinger step, from 4δ²(q−q⁻)/Δt = −2qΨ).

It is solved by K_i fixed-point sweeps (K_i = 1–3), re-solving Sinkhorn warm-started each sweep. With one sweep and explicit Ψ this is the **conic particle gradient descent** of Chizat (2022) and the particle system of Yan, Wang and Rigollet (2024).

**Births are derived from the same argmin.** Place a small mass η at x at distance > πδ from all held mass. By §3 its HK cost from nothing is 4δ²η, so the change in the JKO objective is η(Ψ_t(x) + 2δ²/Δt) + o(η). U is jointly convex in its first argument, so Ψ_t(x; η) increases in η, and:

  **mass is born at x iff Ψ_t(x) < −2δ²/Δt, and the born mass η* solves Ψ_t(x; η*) = −2δ²/Δt** (a monotone 1-D root; a few bisection or Newton steps).

The same threshold appears in the mass step: where Ψ < −2δ²/Δt the linearised Hellinger step has no positive solution, which means existing mass there grows until Ψ rises to the threshold. Candidate birth sites are the minima of Ψ. By §2.4 these lie near G_τ-preimages of unexplained atoms, so candidates are x_a = E_τ(u_a) (a learned amortised inverse with G_τ∘E_τ ≈ id), refined by one descent step on Ψ. This candidate set is an argued structural choice: it is where the first variation can be most negative.

**Capacity.** When births exceed n_max, the measure is projected to n_max atoms by optimal W₂ quantisation of μ (a few Lloyd steps on the mass-weighted support). This is the OT-native compression, and it is a structural choice. Empty slots are recycled.

**Continuity.** η* → 0 continuously at the threshold, and a zero-mass particle affects nothing. So births do not make the operation discontinuous in θ or in the input, apart from which slot receives a birth, which has no effect.

---

## 5. What the one step does, read off the equations

### 5.1 Mass is a leaky integral of explained experience, in √-coordinates

Take one particle and one atom, cost 0 and ε → 0. The plan is p = √(mw) (§14, check 4; for ε > 0 it is (mw)^{(ρ+ε)/(2ρ+ε)}). So s = √(w/m), and the continuous law gives

  d√m/dt = −(ρ^s/(2δ²)) (√m − √w).

**√m is an exponential moving average of √(experience mass), with time constant 2δ²/ρ^s(x) at that content** (closed form checked against integration; §14, check 5). With a mismatch cost c, p = √(mw)e^{−c/(2ρ)}, which discounts the input. At steady state m = w, so the state's mass predicts the present's mass per tick. That is why the predicted measure can be scored directly against the next present (§7).

### 5.2 Time scales are a field over content, and content can move along it

ρ^s_τ(x) and V_θ(x) are fields. Particles in regions of small ρ^s (or V, during silence) decay slowly. The flow carries a component −∇ρ^s(x)·(1 − s(x)) in ∇Ψ, so **unmatched mass both decays and slides toward slower-decaying content.** The spectrum of time scales is the distribution of ρ over the occupied support. A broad spread gives an aggregate decay that is a mixture of exponentials, which is heavy-tailed. The time scales are learned, located in content, and the state can move between them.

### 5.3 Two signed surprises, structurally distinct

Per tick and channel there are two quantities:
- **unexplained present mass:** N_t = ν(U) − π₂(U), which births and growth answer;
- **unmatched held mass:** A_t = Σ_i m_i(1 − s_i) in an available channel, which ρ^s destroys.

Attention, SSMs and likelihood-based filters fold these into one error. Unbalanced transport keeps them apart, because they are its two marginal defects. They are readouts, not variables. Affect readouts (Principle 2) may learn from them; nothing sets them.

### 5.4 Two-sided competition (explaining away in a coupling)

An input atom's mass is shared among the particles that match it: the g-side normalisation, which with ρ^in → ∞ becomes column-stochastic. A particle's capacity to explain is bounded by its mass, softly through ρ^s: the f-side. Softmax attention normalises over keys only. Slot attention normalises over slots only. Here both sides are normalised, softly. When one particle explains an atom, another particle's share of it shrinks. That shrinking is explaining away, done by mass conservation rather than by a posterior.

### 5.5 Long gaps

With no exteroceptive channel available, Ψ = κμ(X) − ∫k dμ + V (plus the body term). Mass survives only where self-support ∫k(x,·)dμ exceeds κμ(X) + V(x). The large-Δt limit of (U) is the minimiser of this functional: a set of self-sustaining clusters, structurally the bump attractors of Amari-type neural fields, which arise here as the Fisher–Rao part of an interaction energy. Which content survives a long absence, and in what shape, is therefore learned (k, V, ρ). It is not set.

### 5.6 Needs: exact satiation, and salience by transport

A body atom's mass is Δt·g_θ(|δ_k|/σ_k), with g_θ(0) = 0. On the satiated set (all δ_k = 0) the body term equals its value at satiation, U_B[μ; 0] = ∫ρ^s_B dμ, which is independent of δ. So **the need's effect on F, on the update and on the act is exactly zero at satiation**: the IS-9 constraint, held by the measure, not by a gate. Away from satiation, need mass pulls state mass toward the content that the learned c_B relates to that need (transport), and feeds that content's mass (reweighing). The fed particles then take larger shares of matching exteroceptive atoms (§5.4). So **a need changes what is perceived through the coupling**, which is need-conditioned salience in the brief's sense, with nothing named.

---

## 6. Reading out and acting

Her output channel o (face actuators, voice parameters) is an atom y with mass Δt·ω_o. The act is

  y_t = argmin_{y ∈ Y} U_o[μ_t ; ν_t^o + Δt ω_o δ_y],  Y = the innate physical box.

Its first-order condition, with quadratic c_o and π depending on y, is the fixed point

  y = Σ_i α_i(y) G_o(z_i),  α_i(y) = softmax_i( log m_i + f_i/ε − ½‖G_o(z_i) − y‖²_{Λ_o}/ε ),

with f_i = −ρ^s log s_i. That is **attention over her state, with the query being the act itself.** Iterating it is mean shift, which is mode-seeking. It is also the retrieval step of a modern Hopfield network (Ramsauer et al. 2021), with two differences:
- each stored pattern carries a mass prior log m_i;
- each carries a Sinkhorn bias f_i/ε, which down-weights content already fully used in that channel and up-weights content held but not yet expressed.

Between incompatible modes the fixed point picks one rather than averaging.

**Through her own body (Principle 3), as an argued structural choice.** His face atoms (H_F) and her face efference (O_y) are costed through the same decoder, G_{H_F} = G_{O_y}, in her own face coordinates. A particle created to explain his face is then, by construction, content her act read can return in her face. Mirroring can therefore emerge, and is neither required nor prevented. This shares a map; it names no situation.

**Other readouts** are linear or attention functionals ∫φ_θ dμ of the measure, and the two surprises of §5.3. Valence and arousal, if read, are learned readouts of these (Principle 2).

---

## 7. Learning

### 7.1 Objective: the same function, scored before the update

  L(θ) = Σ_t Σ_{τ∈A_{t+1}} S_τ( μ_{t+1}⁻ , ν_{t+1}^τ ) + L_act,

where S_τ is the debiased unbalanced Sinkhorn divergence built from U_τ (Séjourné, Feydy, Vialard, Trouvé and Peyré 2019), evaluated at the **predicted** state μ_{t+1}⁻, that is, before the present is allowed to move it. The inner step minimises F_{t+1} starting from μ_{t+1}⁻, and the outer loss scores F_{t+1}'s explaining term at μ_{t+1}⁻. **One function has two uses.** The outer loss trains b_θ (where to carry the state), the cost (what content predicts what), ρ, V, k (what to keep), δ (when to create) and the rates.

L_act, offline, is S_o between her act atom and the recorded listener's output in dyadic data (population imitation, constraints K4b(ii)). No term scores, targets or maximises his face, smile, engagement or time (Principle 6). Predicting his face is not optimising it.

### 7.2 Credit over time

- Gradients of U with respect to masses, positions and cost parameters are closed form at the Sinkhorn optimum (envelope/Danskin; §2.4), so there is no backpropagation through Sinkhorn iterations.
- Gradients through (U) use the implicit function theorem on the stationarity system of §4.3, or unroll the K_i ≤ 3 sweeps. Births are differentiable through η*(θ) (implicit root).
- Across ticks, truncated BPTT over windows of L ticks with carried state, as in CB. Credit reaches far back through slow particles (small ρ), because their gradients pass through near-identity maps: in √m coordinates the Jacobian is (1 − Δt ρ/(2δ²)).
- **Learning by living** happens on two levels. The inner step is learning: the state is the memory, and it changes by the operation itself. Slow θ updates on her own replayed feature streams use the same L (Principle 7: features only), with replay buffers drawn by HK distance between stored state snapshots. That is a natural geometry for choosing diverse replay, and it is optional.

### 7.3 Stability

- **Per tick:** F_t(μ_t) + HK²(μ_t, μ_t⁻)/(2Δt) ≤ F_t(μ_t⁻). The update never increases F.
- **Held input, b = 0:** F is non-increasing along the iterates and bounded below (U ≥ 0 when c ≥ 0, ½∬W ≥ ½η₀κM², V ≥ 0). Iterates have bounded mass and accumulate at stationary points. U is convex in the linear sense but not geodesically convex in HK, so uniqueness is not claimed. Multistability is a feature (§5.5).
- **With drift:** the increase over a tick is bounded by Δt·b_max·∫|∇Ψ|dμ, which is finite because ∇c is bounded on bounded supports.
- **Total mass:** dM/dt ≤ −δ⁻²[η₀κM² + (ρ_min + εν(U))M − (ρ_max + ε)π(X)]. Since π(X) grows sublinearly in M for fixed ν (for ε → 0 the single-atom case gives π = √(Mw)), M is ultimately bounded, with the bound growing sublinearly in present mass. This is an argument, not a proof.

---

## 8. What it can represent, and its inductive bias

**Expressivity.**
- **The state is a measure, not a vector.** It can hold any number of contents at once, each with an amount, and with spread across particles as graded uncertainty. Multimodal expectations are literal: two clusters. A fixed-size vector or a moment sketch cannot do this beyond its dimension (§9). Continuous functionals of measures are approximable by attention-type readouts (Furuya, de Hoop and Peyré 2024 show transformers are universal maps on measures). So readouts lose nothing in principle.
- **Dynamics span** three things: per-content leaky integration with content-located rates (§5.1–5.2), which is a diagonal SSM whose channels move, appear and vanish; mean-field nonlinear circulation (b_θ, transformer-flow class); and multistable self-sustained configurations (W). Under held input the dissipative part is a gradient flow. All non-gradient behaviour is in b_θ and in the changing present.
- **Effective dimensionality** is n_max·(d+1) and varies in use, because the number of live particles is itself state. The low-dimensional ablation the brief asks about is n_max = 1 (one particle, one mass): it cannot hold two incompatible expectations, so its act cannot choose between modes. Mode-seeking becomes averaging.

**Inductive bias, and why it fits an internal state.**
- **Conservation with accounting.** Content does not appear or vanish freely. It moves (cost |v|²), or it is created or destroyed (cost δ²r²), and the geometry prices each. An internal state that persists across days should change by the least movement that accounts for experience: the JKO principle.
- **Locality in content.** Small changes of content are transport, large ones are creation. This is a single learned scale, πδ, not a rule.
- **Amount matters.** Probability-based states (posteriors, attention weights) are normalised and cannot say "how much". An intensity measure can, which is closer to the PHD filter's intensity than to a belief (§9).
- **Rich structure from geometry, not parameter count.** The coupling, the cone and the potentials are parameter-free given c, ρ and δ. This matters with K10's scarce data.

---

## 9. Against existing operations, in the original

| Operation | What it is | What transport-reweigh-create adds, or cannot do |
|---|---|---|
| **Softmax attention** (Vaswani et al. 2017) | Read: row-softmax of QKᵀ, then mix V. A KV cache holds every token at equal weight | A one-sided normalisation is the first Sinkhorn half-iteration (Sander et al. 2022). Here the coupling is two-sided and unbalanced, so each item is explained once in total, and that settles how much each content holds. The cache is replaced by a compressed measure with created, destroyed and moved mass. **Cannot** look up a specific past token verbatim once it has been merged into a particle. **Weaker** at exact order |
| **Sinkformers** (Sander, Ablin, Blondel and Peyré 2022) | Doubly stochastic self-attention; attention as a discretised Wasserstein flow over depth, tending to the heat equation as particles grow | The same mathematics, with three differences: across lived time rather than depth; **unbalanced**, so mass is created and destroyed (Sinkformers conserve it); and **cross-measure**, transporting the state toward the present rather than tokens among themselves. Self-attention survives as the predictive drift b_θ |
| **Linear attention / fast weights / delta rule** (Katharopoulos et al. 2020; Schlag et al. 2021; Yang et al. 2024) | State S = Σ v φ(k)ᵀ (a fixed linear moment of the token measure); the delta rule corrects S toward v at k | Linear attention keeps a d_k×d_v moment of a measure. This keeps the measure (up to quantisation), so reads can be nonlinear in content: mode-seeking, competitive, occupancy-corrected. Two measures with equal moments are indistinguishable to linear attention and distinct here. The position update s_i J_Gᵀ(ū_i − G(z_i)) is a delta-rule correction per particle, gated by matched fraction. **Cost:** O(n·A) per tick instead of O(d²) |
| **SSMs** (S4: Gu et al. 2022; Mamba: Gu and Dao 2023) | Linear recurrence with (input-dependent) diagonal rates, exact ZOH discretisation for irregular Δ | In √-mass this is a diagonal leaky integrator (§5.1). The rates are located in content and **channels move, are born and die**, which a fixed-width SSM cannot do. Mamba also handles irregular Δt exactly for its linear part. The difference here is the large-Δt limit to the minimiser of a nonlinear F (§4.2). **Weaker:** no HiPPO-style exact history projection |
| **Memory networks / NTM** (Weston et al. 2015; Graves et al. 2014) | Slots with content addressing; erase/add writes by hand-designed gates | Write, erase and allocate are one argmin: transport, the unmatched defect and births at the cone threshold. Allocation (NTM's usage-based allocation, DNC) is derived from the geometry, not designed |
| **Modern Hopfield** (Ramsauer et al. 2021) | Energy −lse(βXᵀξ) + ½‖ξ‖²; retrieval ξ ← X softmax(βXᵀξ) | The act read is exactly a Hopfield or mean-shift retrieval with mass and Sinkhorn biases (§6). Stored patterns here have masses, move with use, and are created and destroyed by one rule. Hopfield storage is a separate Hebbian or fixed matrix |
| **Slot attention** (Locatello et al. 2020); OT slot attention (Zhang et al. 2023, MESH) | Softmax over slots (inputs compete for slots); MESH uses entropic OT with tie-breaking | Closest per-tick read/write. Slots are reset per input, fixed in number and massless. Here particles persist across time, carry mass, and their number is state |
| **OTKE** (Mialon, Chen, d'Aspremont and Mairal 2021) | Set embedding by OT plan onto a learned reference measure | The reference is fixed and learned. Here the "reference" is her state, and the plan moves it |
| **Predictive coding / active inference** (Rao and Ballard 1999; Friston 2010) | Latent descends Gaussian prediction error; beliefs as normalised distributions, updated by variational free energy | Predict/correct here as well, but on an **unnormalised intensity**, in HK geometry, with errors weighted by a coupling. Bayes reweighing is a Fisher–Rao flow (Lu, Lu and Nolen 2019; Chen et al. 2023). This operation's reweighing is multiplicative in the matched fraction, which saturates and is competitive. It is not Bayes' rule, and it equals no posterior. Gain: amount, and the two separate surprises. Loss: no calibrated posterior semantics |
| **PHD filter** (Mahler 2003) | Propagates an intensity measure of a random finite set with survival, birth, detection and clutter: D⁺ = (1−p_D)D + Σ_z p_D g D/(κ + ∫p_D g D) | The **closest classical relative**. Its (1−p_D) term is my unmatched-mass defect, its birth intensity is my creation, and its per-measurement normalisation is my input-side normalisation. Transport adds: position transport with the πδ modify/create boundary; soft two-sided normalisation; learned cost and relaxation fields; an implicit step in real time; differentiability. PHD's births are a prior intensity. Mine are derived from the argmin |
| **OT particle filters** (Reich 2013, ETPF; Corenflos et al. 2021) | OT moves particles to the posterior (resampling as transport) | Balanced, probability-normalised, and used inside Bayes. Here the measure is unbalanced and transport is the update itself |
| **JKOnet** (Bunne, Meng-Papaxanthos, Krause and Cuturi 2022); WFR mixture learning (Yan, Wang and Rigollet 2024); conic particle descent (Chizat 2022); Waddington-OT (Schiebinger et al. 2019) | Learn an energy whose JKO flow fits population snapshots; WFR particle flows for NPMLE and sparse measures; unbalanced OT for growth | The field's own standard operations, used here as ingredients. **New in this design:** the JKO step as a **recurrent state update** driven by a changing, typed present measure; the present's mass as duration × rate; the predictive non-gradient drift; per-type plans for binding; content-located relaxation fields as time scales; births derived from the HK cone threshold, giving a 2δ²/Δt demand threshold; the act as minimisation of the same F |

I searched for a recurrent or sequence model whose state is a measure updated by unbalanced transport with births and deaths, and found none. Neural dynamic-UOT solvers and DeepRUOT (2024) learn growth/death dynamics from snapshots, not a recurrent state. I do not judge the novelty further (rule of the sixth decision).

---

## 10. Constants by class

| Constant | Class | Note |
|---|---|---|
| Encoders E_τ, decoders G_τ, precisions Λ_τ | learned | define c_τ and the birth candidates |
| ε_τ (entropic temperature per type) | learned (lower-bounded) | doubles as attention temperature |
| ρ^s_τ(x), ρ^in_τ(u) (relaxation fields) | learned (networks, ≥ 0) | the time-scale field and novelty price |
| k_θ (affinity), κ (crowding) | learned, with k ≤ (1−η₀)κ | |
| V_θ(x) ≥ 0 (holding cost) | learned | |
| δ (HK length) | learned (global; a field is an option) | sets both the πδ boundary and the Fisher–Rao rate δ⁻² |
| b_θ: Q, K, V, h_θ | learned | predictive drift |
| ω_τ (experience rates) | learned | |
| g_θ (need → mass; monotone, g(0)=0), e_θ, σ_k | g, e learned; σ_k is the body's own innate spread | g(0)=0 is structural (exact satiation) |
| readout φ_θ | learned | |
| η₀ | structural (small margin, e.g. 0.05) | only makes coercivity strict |
| n_max | compute choice | capacity; enforced by W₂ quantisation |
| K_s Sinkhorn iterations, K_i sweeps, Lloyd steps | learning/inference hyperparameters | warm starts make these small |
| window L, optimiser, learning rates, ε annealing | learning hyperparameters | |
| **Structural (argued):** measure state; HK geometry; entropic UOT with KL relaxations; per-type plans over available channels only; W = κ − k; implicit step with step = Δt; births at E_τ-preimages refined on Ψ; act as argmin of the same F; shared face decoder; outer loss = Sinkhorn divergence at the predicted state | structural | argued in §2–7 |

No constant names a situation or behaviour.

---

## 11. Cost

Per tick: Sinkhorn O(K_s · n · A_τ · d) per type; drift O(n²d) (or linear-attention O(nd²)); births O(A·d); quantisation only on overflow. With n = 512, A ≈ 20 per type, d = 64 and K_s ≈ 10 (warm start), this is a few MFLOP per tick, well inside the M1 budget at 25–50 Hz. Memory is n(d+1) floats plus θ (tens of millions of parameters at most). Training uses BPTT with closed-form OT gradients, about the cost of a small transformer with an extra Sinkhorn loop on cloud GPUs.

**Port to Claude, as room only.** A measure can be passed to selection without numbers, by a learned score over K drafts, ∫φ(x, draft)dμ, as in K9. This file does not decide the coupling.

---

## 12. Failure modes (stated plainly)

1. **Clustering collapse.** Attractive W-flows and transformer flows cluster to a few Diracs (Geshkovski et al.). If k dominates, the state becomes a handful of particles and loses graded content. Repair levers are learned (κ, ρ), but the collapse is a real attractor.
2. **Weight degeneracy.** As in particle filters, mass may concentrate on few particles. The n_max = 1 regime is reached by drift, not design.
3. **Birth churn.** Noisy inputs that lie farther than πδ from held content create particles every tick, and capacity is spent on noise. This depends on learning δ large enough and ρ^in small for noisy channels.
4. **ρ fields degenerate.** If ρ^s → 0 everywhere, nothing is ever destroyed and the state is stale. If ρ^s → ∞, the state is amnesic. The outer loss sees only the prediction window L, so very slow regions get little gradient. This is the same horizon gap as CB2's clocks.
5. **Order.** A measure is orderless. Temporal order inside the state exists only if b_θ and the positions encode it, for example a learned age direction in X. A transformer with positional codes has this for free.
6. **High-dimensional transport.** Entropic OT's sample complexity degrades with d (Genevay et al. 2019). X must stay moderate, with a learned cost doing the work.
7. **Encoder/decoder inconsistency.** If G∘E ≠ id, births land off the demand minima. They are refined by one step, but can be wasted.
8. **The wish problem (CB1's dichotomy, here).** Body atoms pull state mass toward needed content, so the state can come to hold what is needed as if it were expected. The outer loss penalises this only to the extent that predicted perception suffers. The design does not separate an expectation region from an intention region structurally; it leaves that to learning through the typed costs. CCB1's argument that a single-energy flow cannot let a need only select applies here too. Unbalanced transport offers one structural option: body atoms with ρ^s_B = 0 and a reweigh-only plan (no transport term for B). I note it and do not take it.
9. **Offline data has no body.** Seamless gives no δ, so g, e and ρ_B learn only by living, from little data.
10. **Non-uniqueness of the argmin.** U is not geodesically convex, so two inner solvers can pick different minimisers. The warm-started fixed point is what is defined.

---

## 13. Breadth: what could emerge (illustrations only; none is a part)

*Illustration.* **Habituation and dishabituation.** Repeated, matched content saturates at m = w and s ≈ 1. Unexplained mass N_t ≈ 0, and the act read's Sinkhorn bias stops favouring it. A small change within πδ is absorbed by transport (low N). A change beyond πδ produces a birth (a jump in N).

*Illustration.* **Expected but absent.** A channel is on and the content the state expects does not appear. Unmatched mass A_t rises, and that content loses mass at ρ^s(x) while sliding toward slower regions (§5.2). If the channel itself goes off, nothing is destroyed by ρ: absence of evidence differs from evidence of absence by construction.

*Illustration.* **Partner-specific structure.** Different partners' features occupy different regions of X under the learned cost, and each region's mass and positions track that partner's typical features, a moving baseline. A partner read relative to his own baseline (an IS-9 constraint) could come out of the matched fraction s within his region. Nothing per-person is built.

*Illustration.* **Need-shaped perception.** With δ_k ≠ 0, the need's mass feeds content that c_B learned to associate with relief, and that content captures more of the matching exteroceptive atoms. At satiation this stops exactly.

*Illustration.* **Mood and temperament.** Slow-ρ, self-sustained clusters (§5.5) persist through gaps and bias every coupling and every act read. They are "what she is when nothing happens", and they are learned.

*Illustration.* **Mimicry without a copy rule.** Through the shared face decoder, a particle born from his face can be returned by her act read in her own face, when nothing competes with it.

---

## 14. How close this is to the evidential mobility flow (CA/CB), and what transport adds

**Close.** CB1's items carry a count (mass) and a mean (position). Its count step adds responsibilities, which is Fisher–Rao-like reweighing. Its mean flow moves means, which is Wasserstein-like. CB2's per-item clocks set per-item decay. My particle system (§4.3) has the same skeleton: masses and positions, updated by a growth term and a transport term, under one function used for both the inner step and the outer loss. If my particles were lifted to Gaussians (Bures–Wasserstein particles) and the cost were set to −ε log of an exponential-family likelihood, the result would come near CB1's item flow. I say so plainly.

**What the field adds:**
- **A coupling instead of responsibilities.** CB's responsibilities normalise per input, one-sided. Mine normalise both sides softly. That gives the explaining-away and capacity effects of §5.4, and the two distinct surprises of §5.3, which a mixture likelihood merges.
- **A geometry with a derived novelty boundary.** HK's cone fixes when to move and when to create (πδ, and 2δ²/Δt). CB has no allocation geometry: new items come from a prior or a separate allocation.
- **An implicit step in real time.** Any gap, including days, is one stable step whose large-Δt limit is argmin F.
- **Time scales as a field over content that mass can move along** (§5.2). CB2's clocks are attached to items and do not move.
- **Amount, not evidence.** The state is an intensity, with no claim to be a posterior. The PHD analogy (§9) is the right reading.
- **Satiation and channel absence held by measure algebra:** zero mass means zero term.

---

## 15. Where the operation leaves room for the operator's switches (neutral; nothing decided)

- **What happens to held content no longer met during a long absence:** this is set by whether its channel is available (ρ^s acts) or unavailable (only V and W act), and by the learned fields. That is the place for `mourn.drains`, `ache.ages` and `letgo.operator`. The operation can do either.
- **Which clock the step uses:** Δt as world time, or as time with channels available (`own.time`). The step is defined for any monotone clock. I do not choose.
- **Whether a social need's atoms may be matched by any partner's content:** this is a property of the learned cost c_B (`bond.any`).
- **Whether matched aversive content gains mass:** matching feeds mass regardless of sign, unless V or k learn otherwise (`hostile.binds`). `detach` and `protest.valued` sit with ρ^s_B and the wish problem (§12.8).

---

## 16. Open, said plainly

- The global mass bound (§7.3) is argued, not proved. The stationarity system of §4.3 is the splitting approximation of the true HK-JKO.
- Whether the b_θ drift needs a mass-change companion (a predicted growth field r_θ) is left open. As written, the predictive part moves content but does not anticipate its amount.
- Lifting particles to Gaussians would give within-particle uncertainty at the price of moving toward CB1. Not done.
- The coupling to Claude is only a port.

---

## Checks and sources

**Identity checks** (/tmp/claude-0/cc3/check.py; random discrete measures, converged scaling algorithm):
1. δF/δm_i = ρ(1 − s_i) + ε(ν(U) − s_i): finite difference agrees to 6 digits on all particles; s_i = e^{−f_i/ρ} holds.
2. ∂F/∂z_i = Σ_a π_ia ∇_z c: agrees to 9 digits (Danskin).
3. Zero-mass probe: s(x) = S(x)^{ε/(ρ+ε)}: agrees to 15 digits.
4. Single particle and atom, c = 0: p = (mw)^{(ρ+ε)/(2ρ+ε)}, giving √(mw) as ε → 0. Agrees to 12 digits after convergence. An under-iterated run at ε = 10⁻³ did not converge; this is noted as a warning that small ε needs log-domain or annealed Sinkhorn.
5. d√m/dt = −(ρ/(2δ²))(√m − √w) (here ρ/δ² = 0.8): Euler integration (step 10⁻⁴) matches the closed form to 4 digits.

**Sources (read as abstracts or known in the original):**
- Jordan, Kinderlehrer and Otto 1998 (JKO).
- Kondratyev, Monsaingeon and Vorotnikov 2016.
- Chizat, Peyré, Schmitzer and Vialard 2018 (unbalanced OT, WFR, scaling algorithms).
- Liero, Mielke and Savaré 2018 (HK, the cone).
- Gallouët and Monsaingeon 2017 (JKO splitting for WFR).
- Séjourné et al. 2019 (unbalanced Sinkhorn divergences).
- Genevay et al. 2019 (sample complexity).
- Chizat 2022 (conic particle gradient descent).
- Yan, Wang and Rigollet, Ann. Statist. 52(4), 2024 (WFR particle flows for Gaussian mixtures; arXiv 2301.01766).
- Sander, Ablin, Blondel and Peyré, AISTATS 2022 (Sinkformers; arXiv 2110.11773).
- Geshkovski, Letrouit, Polyanskiy and Rigollet 2023 (transformers as interacting particles).
- Furuya, de Hoop and Peyré 2024.
- Bunne, Meng-Papaxanthos, Krause and Cuturi, AISTATS 2022 (JKOnet; arXiv 2106.06345).
- Schiebinger et al. 2019 (Waddington-OT).
- Mahler 2003 (PHD filter).
- Reich 2013 (ETPF).
- Corenflos et al. 2021.
- Mialon et al. 2021 (OTKE).
- Locatello et al. 2020; Zhang et al. 2023 (slot attention and OT costs).
- Ramsauer et al. 2021 (modern Hopfield).
- Lu, Lu and Nolen 2019 (birth–death sampling).
- Amari 1977 (neural fields).
- Neural dynamic-UOT and DeepRUOT (arXiv 2409.13188, 2410.00844) as the nearest learned-growth work found.
