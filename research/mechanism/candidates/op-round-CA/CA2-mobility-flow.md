# CA2: Mobility flow. One learned law of change over a token state, with content deciding what may change and how fast

Designer CA2, round CA (starting angle: dynamics). Written 2026-12-13. This file is bound by 00-brief.md, problem-core-operation.md, brief.md (Goal, Long-term goal, Principles), problem-internal-state-v2.md and constraints.md §1–3. It builds on no mechanism from rounds AT–BB.

No validation was run. The only computations were four numerical checks of identities used below (§9). They are in /tmp/claude-0/ca2/check.py.

---

## 0. The operation in one paragraph

Her state is a set of n vectors (tokens) Z = (z_1, …, z_n), each in R^d, together with her output channels y. One learned scalar function E_θ(Z, y; U) scores how well the state and the present moment fit together. The present moment U is the set of typed input vectors present now, plus her body's deviation from its set points. One learned state-dependent operator K_θ(Z, U) = J_θ − R_θ splits the response to that score into two parts. J is skew-symmetric: a lossless circulation that moves tension around without spending it. R is positive semi-definite and diagonal: each coordinate of each token has its own mobility, which sets how fast that coordinate may change. The mobilities are computed from content: what the token is, what in the present it is explaining, and what it attends to. The law of change is

  **dZ/dt = (J_θ(Z,U) − R_θ(Z,U)) ∇_Z E_θ(Z, y; U),  dy/dt = −Γ ∇_y E_θ + noise.**

There is nothing else. Attention appears inside ∇E as the gradient of a log-sum-exp interaction. Prediction appears because E is also an unnormalised negative log-likelihood of the next input given the state. Action appears because her outputs flow down the same E. Memory appears because tokens whose mobility is near zero keep their configuration and shape the landscape the fast tokens move in. Re-opening a memory appears because mobility depends on match with the present. Under held input the state can only settle, or circulate on a level set of E. The world, or her own output, is the only thing that can push it uphill.

The analogue of attention is this. Attention decides by content **what to read**. Mobility flow decides by content **what may change, how fast, and in which direction**, inside a single law with a Lyapunov function.

---

## 1. Objects (shapes and spaces)

| Symbol | Space | What it is |
|---|---|---|
| Z = (z_1…z_n) | R^{n×d} | the token state. Rows are interchangeable; the law is permutation-equivariant over them |
| y | Y ⊂ R^{d_y} (box of innate physical limits) | her output channels: face actuators, voice parameters, an onset propensity |
| U_t = {(u_a, τ_a)}_{a∈A_t} | u_a ∈ R^{d_u}, τ_a ∈ T | the typed input items present at time t, each already embedded by a learned type-specific encoder. A_t holds only the channels present now; an absent channel contributes nothing |
| δ_t | R^K, δ = 0 on the satiated set | her body's deviation from set point, given by the innate body (Principle 2: innate body variables; not learned and not an emotion variable) |
| θ | parameters | everything learned (§7) |

**Types (constraints §1).** T = {H_F (his face, head, gaze, prosody, breathing), H_T (his words as normalised-transcript chunk embeddings, with times), O_y (her own face and voice: efference), O_w (her own spoken words, embedded after they are spoken), …}. Claude's text enters only as O_w once spoken. Claude is never given Z (Principle 4); see §8 for where a coupling port is left. Body deviation δ is not an item of U. It enters by its own term (§2.4), because that term makes satiation exact.

---

## 2. The energy E_θ (the one scalar function)

E_θ(Z, y; U, δ) = E_self(Z) + E_int(Z) + Σ_{a ∈ A_t ∪ {y}} e(u_a, τ_a; Z) + E_tilt(Z; δ).

Writing it as four terms is a parameterisation of one learned function, as attention is parameterised by Q, K and V. Each term is argued in §6.

### 2.1 Self term (coercivity)
E_self = Σ_i φ(z_i), with φ(z) = (λ/2)‖z‖² + ψ_θ(z). Here ψ_θ is a small MLP with bounded output, |ψ| ≤ c_ψ.

### 2.2 Interaction term (the state acts on itself)
Let ν(x) = x / sqrt(1 + ‖x‖²/d) be a smooth feature map bounded by √d. Define q_i = ν(W_q z_i) and k_i = ν(W_k z_i). Then

E_int(Z) = −(1/β) Σ_i log Σ_{j≠i} exp(β q_i · k_j).

### 2.3 Explaining term (perception, expectation and efference in one form)
For every present item a, and for her own output y treated as an item of type τ_y:

e(u_a, τ_a; Z) = −(1/β) log Σ_i exp( β [ b_θ(z_i) − ½ ‖u_a − g_θ(z_i, τ_a)‖²_{Λ_τ} ] ).

g_θ(z, τ) = G_τ ν(W_g z) + c_τ is token i's prediction of what a type-τ item looks like. b_θ is a bounded learned log-weight, and Λ_τ ≻ 0 is a learned per-type precision. With β = 1 this is exactly the negative log of a mixture in which each token is one component, up to a constant: p(u_a | Z) ∝ Σ_i e^{b(z_i)} N(u_a; g(z_i, τ_a), Λ_τ^{-1}).

### 2.4 Interoceptive tilt (the body enters linearly in its own deviation)
E_tilt(Z; δ) = − Σ_k δ_k Σ_i ρ_{θ,k}(z_i), with each ρ_k bounded. Read as a density over δ, this is an exponential-family tilt with natural parameter Σ_i ρ(z_i) on an innate base measure.

### 2.5 Bounded below
Each term is bounded below for bounded δ: E_int ≥ −n(d + log(n−1)/β); e ≥ −(1/β) log n − max b; |E_tilt| ≤ ‖δ‖₁ n ρ_max; E_self ≥ −n c_ψ. So E is bounded below and coercive in Z. That is what the Lyapunov arguments in §5 need.

### 2.6 The gradient in closed form (what runs at inference; no autodiff needed)
Let a_ij = softmax_{j≠i}(β q_i·k_j) (attention of i over the other tokens). Let r_ai = softmax_i(β[b(z_i) − ½‖u_a − g(z_i,τ_a)‖²_Λ]) (the responsibility of token i for item a). Write J_q(z) for the Jacobian of z ↦ ν(W_q z), and likewise J_k and J_g. Then

∇_{z_l}E = λ z_l + ∇ψ(z_l)
  − J_q(z_l)^T Σ_j a_lj k_j  − J_k(z_l)^T Σ_i a_il q_i                (what l attends to; who attends to l)
  − Σ_{a} r_al [ ∇b(z_l) + J_g(z_l,τ_a)^T Λ_{τ_a} (u_a − g(z_l,τ_a)) ]  (responsibility × prediction error)
  − Σ_k δ_k ∇ρ_k(z_l)                                                 (body tilt, exactly 0 when δ = 0)

∇_y E = Σ_i r_{y i} Λ_y (y − g(z_i, τ_y)).

The finite-difference check of the explaining-term gradient is in §9.

---

## 3. The structure operator K_θ = J_θ − R_θ

### 3.1 Mobility (the dissipative part)
R_Z = diag(μ(Z,U)) ∈ R^{nd×nd}, with each token having its own vector of mobilities μ_i ∈ R^d_+:

μ_i = exp( (1 − s_i) ⊙ log μ_min + s_i ⊙ log μ_max ),  s_i = σ( ω_θ(z_i, ū_i, z̄_i) ) ∈ (0,1)^d,

where ū_i = Σ_a r_ai W_e u_a is what token i is explaining now, z̄_i = Σ_j a_ij z_j is what it attends to, and ω_θ is a small learned MLP. R_y = Γ = diag(γ) with γ > 0 learned.

So each coordinate of each token has a time constant 1/μ, anywhere between 1/μ_max (one frame) and 1/μ_min (months). Which one it gets is computed from content, at each moment.

### 3.2 Circulation (the conservative part)
J_Z has n×n blocks of size d×d:

J_ii = Σ_r χ_{θ,r}(z_i) S_r  (S_r learned skew-symmetric bases; χ_r learned scalar functions): rotation inside one token;
J_ij = (a_ij − a_ji) C  (i ≠ j; C learned symmetric): lossless exchange along asymmetries of attention.

J is skew: J_ii^T = −J_ii, and J_ji^T = (a_ji − a_ij)C^T = −J_ij. (Checked numerically, §9.) J_Zy = 0: Z and y are coupled only through E.

### 3.3 Why this split is general (a lemma)
Let f be any vector field with a Lyapunov function V, so that f·∇V ≤ 0, and let ∇V ≠ 0. Then f = (J − R)∇V with J skew and R ⪰ 0. Proof by construction: write g = ∇V. Take R = −(f·g)/‖g‖⁴ · g g^T, which is PSD because f·g ≤ 0. Let f_⊥ = f − (f·g/‖g‖²) g and take J = (f_⊥ g^T − g f_⊥^T)/‖g‖². Then J g = f_⊥ and −R g = (f·g/‖g‖²) g, so the two add to f. (Checked to 1e−16, §9.)

So the form (J − R)∇E costs no generality among fields that admit E as a Lyapunov function. Every inductive bias lies in how J, R and E are parameterised (§6), not in the form itself. A linear stable SSM is a special case: for any Hurwitz A, solve A^T Q + Q A = −I with Q ≻ 0. Then A = K Q with sym(K) = −½ Q^{-2} ≺ 0, so ż = Az is (J − R)∇(½ z^T Q z). (Checked, §9.)

---

## 4. The law over time

### 4.1 Continuous time
dZ = (J − R) ∇_Z E(Z, y; U_t, δ_t) dt,
dy = −Γ ∇_y E dt + sqrt(2 T_y Γ) dW_t, then clipped to the innate box Y.

Inputs are held between arrivals (zero-order hold). When no exteroceptive item is present, A_t = ∅ and the same law runs on the remaining terms. The state is never paused. During a gap of any length it changes itself under E_self, E_int, the efference term and the tilt, and mobility decides what moves.

### 4.2 Discrete step (frame interval Δ_k, which may be irregular; days are allowed)
Split Δ_k into S_k = min(⌈Δ_k/h_max⌉, S_max) sub-steps of length h = Δ_k/S_k. For each sub-step:

1. G = ∇_Z E(Z) in closed form (§2.6).
2. Circulation: Z ← Z + min(h, h_max) · J(Z) G. This is explicit. In continuous time it conserves E; explicit Euler raises E by O(h² L ‖JG‖²).
3. Dissipation, with a saturating step: z_i ← z_i − (μ_i h ⊘ (1 + μ_i h L̂)) ⊙ ∇_{z_i}E, re-evaluated after step 2.
4. y ← clip_Y( y − (γh/(1+γhL̂)) ∇_y E + sqrt(2T_yγh) ξ ).

The step in 3 never exceeds 1/L̂, so for an L̂-smooth E it always descends (descent lemma). A fast coordinate (μh ≫ 1/L̂) takes a full equilibrating step. A slow coordinate (μh ≪ 1/L̂) moves by about μh·∇E. Over the S_k sub-steps the slow coordinates' total displacement is therefore about μΔ‖∇E‖, which is correct, and long gaps stay cheap. Integrating J for at most S_max·h_max per interval is an approximation, named in §11. A discrete-gradient integrator (Itoh–Abe; McLachlan, Quispel and Robidoux 1999) would preserve exactly the property that E does not rise without input, for any h, at several times the cost. That is the reference integrator; the one above is the cheap one.

### 4.3 What is iterated, and what is composed
- **Over time:** one map Φ_Δ(Z, y; U, δ) applied at every arrival.
- **In depth:** none. There are no layers. The state is the only thing stacked, and it is stacked over time, through its own slow tokens.
- **An optional structural variant (not the default):** L copies of the flow with coupled energies (E = Σ_ℓ E^ℓ + Σ_ℓ E_int^{ℓ,ℓ+1}). This is still one law, because the coupling terms are of the same log-sum-exp form. It is left open.

---

## 5. Properties that follow from the form

**P1. Under held input, E never rises.** dE/dt = ∇E^T(J − R)∇E − Γ‖∇_yE‖² = −∇_Z E^T R ∇_Z E − Γ‖∇_yE‖² ≤ 0, whatever J's dependence on the state, because J is skew. (Numerical check, §9.)

**P2. Only changing input or noise injects energy.** In general dE/dt = −‖∇E‖²_R + Σ_a ∂_{u_a}E · u̇_a + ∂_δE · δ̇ (+ the y-noise term). Nothing inside her can drive the state uphill. The world, her body and the noise on her own output are the only energy sources.

**P3. Where the state ends up (LaSalle).** Under held input, the ω-limit set lies in the largest invariant set inside {∇E^T R ∇E = 0}. There the motion is purely conservative (J only) on a level set of E. Fixed points (moods that hold), conservative circulation (rhythms that persist) and limit cycles are all possible. For example, take E = (‖x‖² − 1)², a rotation J, and R ⪰ 0: the state goes to the circle and keeps rotating. So "settle unless conserved" is the operation's bias. Runaway is not possible.

**P4. No abrupt resets.** |ż_i| ≤ μ_max‖∇_iE‖ + ‖J‖‖∇E‖, and E is smooth with bounded inputs, so trajectories are Lipschitz in time. K11 (no measured abrupt resets in daily affect) holds by construction, not as a rule.

**P5. Updates are expectation-relative and affine.** The input-driven part of ż_l is Σ_a r_al J_g^T Λ(u_a − g(z_l,τ_a)): responsibility times prediction error, scaled by mobility. K11's "affect updates are affine and expectation-relative, kept per partner, with forgetting" is the form of the gradient here. Which tokens hold which partner's expectations is learned.

**P6. Exact satiation.** ∇_Z E_tilt = −Σ_k δ_k ∇ρ_k = 0 whenever δ = 0. On the satiated set, the body's pull on the state vanishes exactly, not approximately. This is the IS-9 property carried in problem-internal-state-v2.md, and here it follows from the linear entry of δ (§6). The rate identity holds in the same sense. The tilt can only inject energy at the rate ∂_δE·δ̇, so in the long run relief cannot exceed what the body's own leak creates.

**P7. Memory, recall and re-opening come from one law, not three modules.**
- **Memory:** a coordinate with μ ≈ μ_min keeps its value for about 1/μ_min while it still exerts forces through E_int and the explaining term on every other token. Slow tokens are therefore the weights of the fast tokens' landscape. The line between state and weights is a continuum, set by content (§10).
- **Recall:** a slow token that matches the present takes responsibility r_ai. Its predictions g then shape expectation (E on the next input) and action (∇_y E).
- **Re-opening:** μ_i depends on ū_i and z̄_i, so a learned ω can raise the mobility of exactly the tokens the present matches. That is reconsolidation as a possible learned consequence, not a part.

**P8. Long credit through slow coordinates.** The one-step Jacobian of a slow coordinate is I − μh·(Hessian block) + O(h)·J-terms ≈ I. Gradients pass through slow coordinates over long spans undamped. This is the same reason SSM poles near 1, and the LSTM's carousel, carry credit.

---

## 6. Structural choices, argued

| Choice | Why |
|---|---|
| **A set of tokens, not one vector** | Structure over people, topics, episodes and time should be sets over a learned space (brief, expressive structure; K14). Permutation equivariance means no token is named; what a token comes to stand for is learned. |
| **Gradient–skew form (J − R)∇E** | §3.3: it loses no generality among Lyapunov-stable fields. It also buys boundedness (P1–P3), the absence of resets (P4) and an energy budget (P2) for free. Affect is measured to decay and settle (K11), and a design that could run away would need a hand-set clamp. |
| **Mobility per coordinate, from content** | This is the core novelty. Time scales from reflex to temperament (brief) are produced by one law instead of a hierarchy of modules. Mamba's input-dependent Δ is the closest prior; here μ also depends on the match between stored content and the present (§8). |
| **A skew part J built from attention asymmetries** | Without J, a gradient flow under held input can only stop. Rhythm, sustained circulation, delay and phase need a conservative part. Building J from a_ij − a_ji (state-dependent) lets the state route tension along its own attention structure without spending it. |
| **Log-sum-exp interaction** | Its gradient is attention (Ramsauer et al. 2021). That gives content-addressed interaction at the richness of attention (K14) for free, together with a convex-dual memory reading (Krotov and Hopfield 2016). |
| **A bounded feature map ν** | Keeps E bounded below without a hand-set clamp on the state (§2.5). |
| **Explaining term = mixture likelihood** | The same E then serves as a generative model of input given the state (perception), of the next input (expectation), and of her own output (action as descent of E w.r.t. y, as in active inference; Friston et al. 2010). Competition through r_ai (each item explained mostly by few tokens) gives a slot-like division of labour (Locatello et al. 2020) without slots being named. |
| **Shared face coordinates across his face and her face** (G_{H_F,face} = G_{O_y,face} + learned residual) | Principle 3: others are read through her own body, and perceived features drive her own motor pathways. A token that explains his face is, through the same head, a prediction of her own face. Mirroring may therefore emerge through ∇_y E; whether it does, and how strongly, is learned through the residual and Λ. This is the only place where the typing of constraints §1 is fixed structurally. |
| **The body enters linearly in innate deviation** | This is what makes satiation exact (P6) and keeps needs inside the same E without naming any need. Which tokens couple to which body variable is learned through ρ. |
| **Fixed n** | Bounded memory and constant cost (M1 inference), like an SSM. Forgetting is then decided by competition and mobility, which are learned, and not by an eviction rule. Cost: finite capacity (§11). |
| **No depth** | One law. Depth comes back through time (slow tokens shape fast ones) and optionally through the coupled-energy variant (§4.3). |
| **Noise only on y by default** | Action as a sample from p(y | Z) ∝ exp(−E/T_y) (a Langevin policy). Noise on Z (T_Z > 0) is allowed, would make the state a sampler, and is left open. |

---

## 7. Learning

### 7.1 What changes with experience
- **The state (learning by living).** Z and y change only by the flow. There is no separate write rule, no gradient step on θ, and no store. Everything experience leaves behind lives in Z: in which tokens hold which configurations, at which mobilities. Z is saved and survives restarts as it is.
- **The law θ (slow, offline).** θ is trained on recorded dyads (Seamless) and then refined only in replay, at a small learning rate. Replay uses stored feature streams (Principle 7: features, not raw video or audio), mixed with recorded data as rehearsal.

### 7.2 Objective
The training objective is not E. E is the internal Lyapunov function and the generative score. The objective trains the flow to make E a good predictor of what comes next, and trains her action toward her body's set points:

L(θ) = L_pred + λ_h L_homeo.

- **L_pred (multi-horizon denoising score matching).** Let Z_t^- be the state after processing up to t−1. For horizons h ∈ H (log-spaced from 1 frame to the window length), roll the flow forward from Z_t^- with exteroceptive items withheld and her own outputs teacher-forced (she has her efference copy), giving Ẑ_{t+h|t}. For each item observed at t+h:
 L_pred += E_{σ,ε} σ² ‖ ∇_u e(u_a + σε, τ_a; Ẑ_{t+h|t}) − ε/σ ‖²
 (Vincent 2011: −∇_u e is trained to be the score of the noised conditional density). Through Ẑ, this trains every part of the law: E's shape, J, R and the mobility net ω. In living, δ is scored the same way through the tilt's log-likelihood.
- **L_homeo (living only; Principle 6).** L_homeo = Σ_h γ_d^h E[‖δ̂_{t+h}‖²_W] over imagined rollouts. In these, y follows the action flow and δ̂ follows the state's own tilt prediction. The term is satiable: it is zero on the satiated set. It is a cost on her body, never on his face.
- **What is never an objective.** No term rewards any change in his face, voice, attention or time. His signals appear only as things to predict (L_pred). That is learning from them, which the replaced K4 allows, and not optimising them, which Principle 6 forbids.
- **Offline imitation.** In Seamless, one recorded participant is taken as "self" (y = their recorded face and voice). L_pred on the type-O_y items is then score matching of her own outputs given her state. At inference, ∇_y E plus noise samples those outputs. Behaviour imitation and action are one term.

### 7.3 Credit over time
- **How:** backpropagation through the discrete flow over windows of W frames, with the state carried across windows (stop-gradient), and the multi-horizon targets inside each window. Because the flow uses ∇E, training needs second derivatives (Hessian-vector products; double backprop). The adjoint method of Chen et al. 2018 is an alternative with memory constant in W.
- **What carries it:** slow coordinates (P8). Credit that has to cross a window boundary is not learned by gradient. It is reflected only through whatever slow structure the objective rewards within windows.
- **Training on sessions in sequence:** Seamless sessions put about 9 interactions with the same pair in sequence, about 30 minutes in all (constraints K10). Training on whole sessions, with long horizons, rewards keeping per-pair structure in slow tokens. Time scales from hours to months cannot be trained from Seamless at all; μ_min extrapolates beyond what the data spans (§11).

### 7.4 Stability of learning
- **Of the forward pass:** P1–P4 hold for every θ, so no training state can make the forward pass diverge under held input. This is a property of the form, not of training.
- **Of gradients:** the step Jacobian has the shape I + h(J − R)H + h·(∂K)∇E. In locally convex regions of E (H ⪰ 0) the R-part contracts. Near saddles and bifurcations sensitivity can grow, as in any recurrent system. Gradient clipping and a penalty on the spectral norm of W_q, W_k and W_g are learning hyperparameters.
- **Against forgetting over weeks (continual learning):** the personalisation is held in Z, not θ. θ moves only in replay, with rehearsal. So the law her state obeys drifts slowly even while her state changes a great deal. This separation is the account of stability: what is learned by living is a state under a fixed law, and the law is consolidated slowly.

---

## 8. Against existing operations (from the original papers)

| Prior operation | Its form, as published | Relation | What mobility flow can do that it cannot |
|---|---|---|---|
| **Softmax attention** (Vaswani et al. 2017) | out_i = Σ_j softmax(q_i·k_j/√d) v_j; stateless; the KV cache grows with the sequence | One Euler step of the flow, with R = I, h = 1, J = 0 and E = E_int alone, is a symmetrised attention update (Ramsauer et al. 2021) | It has a state that persists and changes between inputs. Its cost and memory are bounded (fixed n, not a growing cache). It decides by content what may change, not only what to read |
| **Linear attention** (Katharopoulos et al. 2020) | S_t = S_{t−1} + φ(k_t) v_t^T; out = S_t^T φ(q_t) | Additive, never forgets, no autonomous dynamics | Forgetting and keeping per coordinate, by content; settling and circulating without input |
| **S4** (Gu, Goel and Ré 2022) | ẋ = Ax + Bu, LTI (HiPPO-initialised), discretised | The special case of quadratic E with constant J and R (§3.3; check §9) | Nonlinear, content-addressed interaction among state elements; time-varying, content-dependent poles |
| **Mamba** (Gu and Dao 2023) | Diagonal A; Δ_t, B_t and C_t computed from the input x_t | Closest for mobility: Δ_t is an input-dependent step size per channel. Zubić et al. (arXiv 2505.11602; abstract and summary read) cast selective SSMs in port-Hamiltonian/ISS terms | In Mamba, Δ depends on the input alone and the state channels do not interact. Here μ depends on the match between stored content and the present (r_ai, a_ij), and the tokens interact through E. That gives recall and re-opening of a particular stored item by content. Mamba also has no conservative part and no autonomous dynamics |
| **Fast weights, delta rule** (Schmidhuber 1992; Ba et al. 2016; Schlag, Irie and Schmidhuber 2021; Yang et al. 2024 (Gated DeltaNet)) | S ← S + β(v − S k) k^T (plus gates) | The special case where columns of S are tokens, E = ½‖S k_t − v_t‖² and mobility is constant: Ṡ = −β(Sk − v)k^T | A learned (not fixed regression) energy that couples the stored elements with each other. Mobility per element from content rather than one global β or α. Change between inputs |
| **Test-time training, Titans** (Sun et al. 2024; Behrouz et al. 2024) | Weights of an inner model updated by gradient steps on a self-supervised inner loss; Titans adds momentum, surprise gating and data-dependent decay | Closest for "the state learns by gradient flow". TTT is a gradient flow with R = ηI on a fixed-form loss | Here the inner energy is outer-learned, includes interaction among the stored elements (so the state changes itself without data), has a skew part, and has a mobility per element set by content. In Titans the surprise signal is a hand-designed gradient-norm term; here the size of ∇E is already the surprise, and what it may move is selected by μ |
| **Self-referential weight matrix** (Irie et al. 2022) | W generates its own keys, queries and learning rate, and writes itself by a delta rule | Closest for "a state that changes itself" | Here self-modification is a flow with a Lyapunov function (bounded, no runaway) and runs between inputs. Its rates are per element from content, rather than a delta write gated by one rate |
| **Memory networks, NTM, DNC** (Weston et al. 2015; Sukhbaatar et al. 2015; Graves et al. 2014, 2016) | A controller plus an external memory with addressed read and write heads (NTM/DNC: erase and add vectors, usage-based allocation) | Separate controller and store, with discrete write heads | One law: no controller–store split and no write head. Writing is the flow, allocation is competition in r_ai, and erasure is mobility |
| **Modern Hopfield, dense associative memory, Energy Transformer** (Hopfield 1982, 1984; Krotov and Hopfield 2016; Ramsauer et al. 2021; Hoover et al. 2023) | Fixed stored patterns, or (Energy Transformer) tokens descending one global energy E_att + E_HN, for a static input | Energy Transformer is the closest in form: tokens descend an attention energy | Energy Transformer has no input stream over time, no state carried over experience, no mobility (one τ for all), and no skew part. Its stored patterns are parameters. Here the "patterns" are slow tokens of the state itself, written by living, and re-opened by content |
| **Predictive coding, active inference** (Rao and Ballard 1999; Friston 2005; Bogacz 2017; Friston et al. 2010) | μ̇ = −∂F/∂μ with F a sum of precision-weighted prediction errors; action ȧ = −∂F/∂a | Special case: E = F (a Gaussian prediction-error energy), R = I, J = 0 (in generalised coordinates PC uses a fixed "Dμ" motion term, a fixed skew-like operator) | F is fixed by a generative model; here E is learned by score matching and contains a mixture over tokens (structure over causes). Mobility is per element from content, not a uniform inference rate. PC's states are inferred quantities that relax to the posterior; here slow tokens deliberately do not relax, which is how memory lives in the same dynamics |
| **Neural ODEs, CDEs, LTC/CfC** (Chen et al. 2018; Kidger et al. 2020; Rubanova et al. 2019; Hasani et al. 2021, 2022) | ż = f_θ(z) (driven by dX in CDEs); LTC: ẋ = −[1/τ + f(x,I)]x + f(x,I)A, an input-dependent time constant | General; a structured instance of a neural CDE | Guarantees (P1–P4) that a generic f lacks, plus token structure and content-addressed interaction. LTC has input-dependent time constants per neuron; here the time constant per coordinate comes from content match against stored tokens |
| **Port-Hamiltonian and GENERIC networks** (Greydanus et al. 2019; Zhong et al. 2020 Dissipative SymODEN; Desai et al. 2021; Lee, Trask and Stinis 2021; PHAST, arXiv 2602.17998 (abstract read)) | ẋ = (J − R)∇H + Gu, learned H, J and R, for physical systems and forecasting | The same form | They model given physical systems, with no token set, no attention-energy interaction, no mixture perception, and no mobility from content match. To my reading none uses the dissipation matrix as content-addressed memory control |
| **Lyapunov-stable learned dynamics** (Manek and Kolter 2019) | Project f̂ so that V̇ ≤ −αV | Imposes stability by projection | Here stability holds by form (§3.3), and V = E is also the likelihood and the action potential |
| **Particle view of transformers** (Geshkovski et al. 2023) | Tokens as interacting particles on a sphere; they cluster | Warns of collapse (§11) | Mobility gating and the explaining term counter clustering |

**What is new.** In the sources I checked I found no operation that has all three of the following:
1. a dissipation operator whose entries are computed from content match between stored state elements and the present, so that time scale is selected by content the way attention selects what to read;
2. a single energy that is at once the Lyapunov function of the state, the unnormalised likelihood of the next input, and the potential her outputs descend;
3. a learned skew circulation built from the state's own attention asymmetries.

Each piece has neighbours: Mamba's Δ, Energy Transformer's token energy, active inference's action as descent, port-Hamiltonian networks. The combination, and especially (1), is the claim. I did not judge whether it is enough.

---

## 9. Sanity checks of the equations (only checks of identities; no simulation)

In /tmp/claude-0/ca2/check.py (random instances):
- **Lemma §3.3:** residual ‖(J − R)g − f‖ = 1.4e−16; J skew to 0; min eig(R) = −1e−16 (PSD up to rounding).
- **Token J of §3.2:** skew to 0.0. For random diagonal μ > 0, ∇E^T(J − R)∇E = −∇E^T R ∇E (−2.3533 both ways), as P1 requires.
- **LTI inclusion:** for a random Hurwitz A, Q from A^TQ + QA = −I is PD and max eig sym(A Q^{-1}) = −0.06 < 0.
- **Explaining-term gradient (§2.6) against finite differences:** max error 6.5e−10.

---

## 10. Expressivity, inductive bias, breadth

### 10.1 What it can represent
- **Dynamics:** any field with E as a Lyapunov function (§3.3), given enough capacity in J, R and E. Under changing input it is a driven system with an energy budget (P2). Fixed points, circulation, limit cycles and multistability are all available (P3). Under held input, chaos is available only as conservative motion on a level set.
- **Memory:** content-addressed (through r_ai and a_ij), graded in time (μ ∈ [μ_min, μ_max] per coordinate), and interacting (slow tokens shape the landscape of fast ones). Capacity is that of n tokens of dimension d, plus the log-sum-exp interaction, whose storage is exponential in d for well-separated patterns (Ramsauer et al. 2021). That is an upper bound on retrieval, not on what is learned to be kept.
- **Effective dimensionality:** up to n·d (for example 256 × 128 = 32,768) state coordinates, with up to n·d independent time constants. A low-dimensional ablation has a definite form: n = 1, or μ shared across tokens, or J = 0. That would remove, respectively, content-addressed division of labour, content-selected persistence, and sustained circulation. Each is a prediction of what the ablation loses (Principle 5), stated from the equations and not tested.
- **Richness from structure, not parameter count:** θ is small (§12). The richness is in the n·d state, the attention-like interaction, and content-gated time scales.

### 10.2 Inductive bias, and why it suits an internal state
1. **It settles unless something conserves it.** Affect decays, on time scales from seconds to hours (K11); what persists must be held by low mobility or carried by circulation.
2. **Change is responsibility × prediction error × mobility** (P5). Expectation-relative, kept by whatever tokens bind the source.
3. **Time scale is chosen by content,** not by a fixed hierarchy.
4. **Feeling, perceiving and acting are the same descent:** her face moves toward what her responsible tokens predict of her own face (Principle 3; active inference).
5. **Needs enter as a tilt that is zero at satiation** (Principle 6, P6).
6. **No resets, no runaway** (P1–P4).

### 10.3 Breadth: what could emerge (all illustrations, none a part)
*Each item below is something the operation could come to do after learning from data. Nothing in §§1–7 names or encodes it.*

- *Illustration: a long absence of a channel.* Tokens that were responsible for that channel lose their responsibility. Whether they freeze (keeping the expectation) or drift back depends only on the mobility ω has learned for tokens in that condition. "Holding on" and "letting go" are both reachable, and neither is built in.
- *Illustration: mood-congruent perception.* A slow token that sits near some region deepens the wells nearby (through E_int and b). New inputs are then explained preferentially by tokens near it, and the same input is read differently in different slow states.
- *Illustration: re-entry and rumination.* With no input, fast tokens keep moving under E_int toward slow tokens, and circulation through J can carry them around a loop. An episode can be lengthened by its own re-entry (K11) without an input.
- *Illustration: per-person baselines.* If a token comes to bind one partner's identity features and his usual expression, prediction error is measured against that token's g, which is his baseline.
- *Illustration: mirroring.* Through the shared face head, a token that explains his face pulls her face (∇_y E). How strongly is learned, and so is whether it happens at all.
- *Illustration: rhythm and timing expectations.* A token rotating under J_ii keeps a phase, and its predictions g can come to anticipate when an input recurs.
- *Illustration: emotion as regions and trajectories.* Readouts such as the dissipation rate P = ∇E^T R ∇E (how much the state is being moved) and the rate of change of the tilt energy are native to the operation. In the spirit of Joffily and Coricelli 2013 (valence as the rate of change of free energy) they are candidates for where valence-like or arousal-like structure could be read. They are readouts, never set variables (Principle 2).

---

## 11. Failure modes (open; stated, not solved)

1. **Mobility collapse.** ω may learn all-high mobility (pure filtering, no memory) or all-low (a frozen state). Only the objective's long horizons push against the first. Possible repair: initialise s log-uniform across [μ_min, μ_max], and add an entropy bonus on the distribution of log μ (a learning hyperparameter, naming nothing).
2. **Re-opening erases.** Content-gated mobility is double-edged. A partial match can re-open a slow token and overwrite it (interference). Whether ω learns to require a sustained match is not guaranteed.
3. **Token clustering.** Attention-energy dynamics drive tokens to cluster (Geshkovski et al. 2023), which lowers the effective rank. The explaining term's competition counters this, but not provably. The effective rank of Z should be monitored once the design is built.
4. **Credit beyond the training window.** Time scales longer than Seamless sessions (about 30 minutes) are never trained. μ_min, and whatever ω does near it, extrapolate. How the state behaves over weeks is the least grounded part of the design.
5. **Approximate integrator.** Explicit circulation injects O(h²) energy, and circulation is truncated over long gaps (S_max·h_max). The discrete-gradient integrator fixes the first at higher cost. The second is a modelling approximation.
6. **Fixed capacity.** With n tokens, something must be overwritten when new content arrives. Which content is overwritten is learned, but the bound is structural. A growing variant (tokens added at a learned rate) is left open and would change the cost.
7. **Double backprop cost** and sensitivity near bifurcations (§7.4).
8. **The score need not use the state.** In principle E could explain inputs through a few generic tokens and leave the rest idle. The mixture form forces all input dependence through tokens, but not through many of them.
9. **Exact satiation depends on δ:** the innate body must define δ = 0 on the satiated set. That belongs to the body, outside this operation.
10. **No coupling to Claude here.** The operation offers readouts (r_ai, μ, P, tilt energy) to a coupling port. How they select context or drafts (K9) is not part of this design.

---

## 12. Cost

**Inference (M1 Pro).** With n = 256, d = 128 and a few input items per frame, one sub-step costs:
- two attention passes for ∇E_int: 2·n²d ≈ 8.4 M multiply-adds;
- Jacobian products: about 3·n·d² ≈ 12.6 M;
- applying J: n²d + nd² ≈ 8.4 M;
- the explaining term: negligible at this input count.

That is about 30 M multiply-adds per sub-step, roughly 60 MFLOP. At 25 Hz with 2 sub-steps this is about 3 GFLOP/s, a small fraction of the M1 GPU. The state is 128 KB and the parameters a few million. Within the roughly 3 GB state budget by orders of magnitude. All figures are estimates, not measurements.

**Training (cloud GPU).** About 20,000 Seamless interactions of about 6,000 frames each at 25 Hz is about 1.2·10⁸ frames. Per frame: forward ≈ 6·10⁷ FLOP, double backprop ≈ 4×, sampled multi-horizon rollouts ≈ 3× more, so ≈ 10⁹ FLOP per frame and ≈ 10¹⁷ FLOP per epoch. Recurrence over time limits parallelism to the batch dimension, and recurrent loops typically run at low utilisation. So the order is tens of A100/H100 hours for several epochs, tens to low hundreds of dollars. This is an estimate, not a measurement.

---

## 13. Constants, by class

| Constant | Class | Note |
|---|---|---|
| W_q, W_k, W_g, W_e, G_τ, c_τ, Λ_τ, ψ_θ, b_θ, ρ_θ, ω_θ, χ_θ, S_r, C, γ (Γ), the input encoders, the initial tokens Z_0 (her innate starting state) | **learned** | Z_0 is where any newborn structure lives, learned on recorded data |
| the shared-face residual (G_{H_F} − G_{O_y}) | **learned** (its existence is structural, §6) | |
| T_y (action temperature) | **learned** (or a hyperparameter if unstable) | |
| β (inverse temperature of log-sum-exp) | **learned** (scalar) | may be fixed at 1 if it trades off with ‖W‖ |
| λ (self-term curvature) | **structural**, small > 0 | needed only for coercivity |
| n, d, d_u, number of skew bases r | **structural** | capacity versus M1 cost. Argued as the analogue of width; the default is n = 256, d = 128 |
| μ_max | **structural** = 1/(frame interval) | nothing in the state needs to change faster than the sensors can report |
| μ_min | **structural** ≈ 1/(several months) | spans the brief's range up to temperament. Untrainable from Seamless (§11.4) |
| ν's bound √d, ‖·‖ in ν | **structural** | boundedness (§2.5) |
| linear entry of δ | **structural** | exact satiation (P6) |
| J_Zy = 0, noise only on y | **structural** | §6. Alternatives left open |
| h_max, S_max, L̂ (integrator) | **numerical hyperparameters** | L̂ can be estimated online from the curvature of E |
| horizons H, window W, λ_h, γ_d, W (homeostatic weights), noise levels σ in DSM, learning rates, clipping, replay mixture ratio | **learning hyperparameters** | |
| the body's set points and its deviation map δ(b) | **innate (given by the body, not this operation)** | Principle 2 |

No table of situation-specific values exists anywhere in the operation.

---

## 14. Where the operation leaves room for operator switches (none decided)

From a neutral reading, a switch could act without naming a situation at only three places:
- **The mobility bounds:** a floor or ceiling on μ for some learned class of tokens.
- **The conservative/dissipative split:** whether tension may circulate in J indefinitely, or must eventually dissipate. This bears on readings such as `ache.ages` and `mourn.drains`.
- **The innate body's deviation map δ:** which signals relieve which body variable, for example whether any partner's affiliative signals reduce a bond deviation, which bears on `bond.any` and `hostile.binds`.

`detach` and `letgo.operator` would, in this operation, be questions about what the mobility of partner-binding tokens is allowed to become. `L27` and `protest.valued` concern the objective (§7.2): whether any term may value her outputs by their effect on him. The operation as written has none. None of these is decided here.

---

## Hand-back

**The operation:**
- A set of n tokens Z ∈ R^{n×d} and her outputs y, under one law: Ż = (J_θ(Z,U) − R_θ(Z,U)) ∇_Z E_θ(Z,y;U,δ) and ẏ = −Γ∇_yE + noise.
- E_θ is one learned energy with four parts:
  - a log-sum-exp token–token interaction, whose gradient is attention;
  - a token-mixture likelihood of each present typed input and of her own output (perception, expectation and action in one form);
  - a body tilt, linear in innate deviation, so the body's pull is exactly zero at satiation;
  - a coercive self term.
- R = diag(μ) gives every coordinate of every token a mobility in [μ_min, μ_max], computed from content: what the token is, what it currently explains, and what it attends to.
- J is a learned skew circulation built from the state's own attention asymmetries.
- Under held input E never rises. The state settles or circulates and cannot run away. Memory is low mobility, recall is responsibility, and re-opening is content-raised mobility, all inside the one law.

**What is new against the closest prior work:**
- **Mamba's Δ:** the step size there is per channel and depends on the input only. Here the dissipation is per coordinate of interacting tokens and depends on match with stored content, so time scale is selected by content the way attention selects what to read.
- **Energy Transformer:** tokens descend one energy there too, but over a static input, with one time constant, no state carried over experience, no skew part, and patterns as parameters.
- **Active inference:** action as descent appears there, but on a fixed prediction-error F with uniform inference rates.
- **Port-Hamiltonian networks:** the same J/R form, but for physical systems. None uses dissipation as content-addressed memory control.
- **Together:** the combination of content-selected dissipation, one energy serving as Lyapunov function, likelihood and action potential, and attention-built circulation is the claim.

**Constants, by class:**
- **Learned:** all projections and heads, ψ, b, ρ, ω, χ, the skew bases, C, Γ, β, T_y and the initial tokens Z_0.
- **Structural (argued):** n and d, μ_max = the frame rate, μ_min ≈ months, λ > 0, the bounded feature map, the linear entry of the body deviation, the shared face head across his face and hers, and J_Zy = 0.
- **Learning and numerical hyperparameters:** horizons, window, DSM noise levels, λ_h and γ_d, learning rates, replay ratio, h_max, S_max and L̂.

**Main open weaknesses:**
- Mobility may collapse to all-fast or all-slow.
- Content-raised mobility can erase what it re-opens.
- Attention-energy tokens tend to cluster.
- Time scales beyond Seamless's roughly 30-minute sessions are never trained, so behaviour over weeks extrapolates.
- The cheap integrator is approximate for the skew part and truncates circulation over long gaps.
- Capacity is fixed at n tokens.
- Training needs double backprop.
- There is no coupling to Claude in the operation itself; it only offers readouts to a coupling port.
