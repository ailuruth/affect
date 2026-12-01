# Hasani, Lechner, Amini, Rus & Grosu 2021: "Liquid Time-constant Networks" (read in the original, 2026-12-01)

Citation: R. Hasani, M. Lechner, A. Amini, D. Rus, R. Grosu. "Liquid Time-constant Networks." AAAI 2021. arXiv:2006.04439. https://arxiv.org/abs/2006.04439

What I read: arXiv PDF, text-extracted: §1 (model, motivation), §2 (fused ODE solver, Algorithm 1), §3 (BPTT vs adjoint), §4 (Theorems 1–2), §5 statements of Theorems 3–5 and Table 2, Appendix proofs of Theorems 1 and 2. Not read: proofs of Theorems 3–5, experiment section details.

## What it is (exact)
- **LTC ODE (eq. 1):** dx/dt = −[1/τ + f(x(t), I(t), t, θ)] x(t) + f(x(t), I(t), t, θ) A. Derived from dx/dt = −x/τ + S(t), S(t) = f(x, I, t, θ)(A − x) — a conductance-based synapse model (leak + input-gated drive towards reversal potential A).
- **Liquid time constant:** τ_sys = τ / (1 + τ f(x, I, t, θ)) — input- and state-dependent.
- **Fused (semi-implicit) Euler step (eqs. 2–3):** x(t_{i+1}) = x(t_i) + Δt F(x(t_i), x(t_{i+1})) with the linearly appearing x replaced by x(t_{i+1}), giving
  **x(t + Δt) = [x(t) + Δt f(x(t), I(t), t, θ) ⊙ A] / [1 + Δt(1/τ + f(x(t), I(t), t, θ))]** (element-wise). Algorithm 1 applies it L times per input step; e.g. f = tanh(γ_r x + γ I + µ) (but the boundedness theorems assume f sigmoidal in (0,1)).
- Trained by vanilla BPTT (adjoint rejected for numerical error in reverse mode).

## Results and conditions
- **Thm 1 (bounded time constant).** For neuron i with M inputs, f a bounded, monotonically increasing sigmoid with 0 < f < 1 and weight W_i: τ_i/(1 + τ_i W_i) ≤ τ_sys,i ≤ τ_i. (Proof: substitute the extreme values of f into eq. 1 and read off the linear ODE's time constant.)
- **Thm 2 (bounded state).** On a finite interval [0, T]: min(0, A_i^min) ≤ x_i(t) ≤ max(0, A_i^max). Proof (appendix) inserts x = M = max(0, A^max) and shows dx/dt ≤ 0 there using positivity of f and "positive weights", via an explicit-Euler approximation of the derivative; similarly for the lower bound. (The proof is informal: it implicitly assumes x(0) lies in the interval and relies on the Euler approximation.)
- **Thm 3 (universal approximation).** For any C¹ autonomous ODE ẋ = F(x) with bounded rollouts on [0, T] from a compact set D, and ε > 0, there is an LTC whose output u(t) satisfies max_t |x(t) − u(t)| < ε.
- Thms 4–5 bound trajectory-length growth of neural ODEs, CT-RNNs and LTCs (expressivity measure); Table 2: LTC computational depth (e.g., 9.19 tanh, 56.9 ReLU, 81.0 hard-tanh) ≫ CT-RNN (≈4–5) ≫ neural ODE (≈0.6–1.3), n = 100 tries, width 100, T = 100.
- Complexity per sequence O(L × T), same order as an LSTM of equal width.

## Relevance to the internal-state design
- **Exact invariant set for the discrete update (my derivation from eq. 3, stronger than the paper's Thm 2):** with f ∈ [0, F_max], τ > 0, Δt > 0, eq. 3 is
  x⁺ = w₀·x + w_A·A + w_0′·0 with w₀ = 1/D, w_A = Δt f/D, w_0′ = (Δt/τ)/D, D = 1 + Δt/τ + Δt f; the weights are non-negative and sum to 1. So x⁺ is a convex combination of x, A and 0: **every box containing 0, A and x(0) is forward-invariant, for any input and any Δt** (unconditionally stable, unlike explicit Euler). Also |x⁺ − x̃⁺| ≤ |x − x̃|/(1 + Δt/τ) for two states under the same gate values, i.e. contraction with factor 1/(1 + Δt/τ) < 1 when f does not depend on x (f state-dependent requires a Lipschitz bound on f).
- **Affect reading:** each unit is a conductance-like integrator pulled towards a learned "reversal" affect A with an input-gated conductance f (salience) and a leak to 0 (baseline) with time constant τ. This is a biologically grounded, bounded valence/arousal unit; τ_sys shrinks under strong input (fast reactions to strong events, slow relaxation otherwise), bounded by Thm 1.
- Same structural form as Mamba's Theorem 1 gate (convex combination of old state and target), but in continuous time with explicit Δt — handles irregular ticks on the M1 by plugging the true elapsed Δt.
- Cost at 10 Hz: one fused step = one f evaluation (N×(N+M) MACs) + elementwise ops; L = 6 unfolds typical; N = 128 neurons ≈ 100k–600k MACs per tick. Fine on CPU.
- Limits: no associative memory, no online-learning rule (BPTT offline); Thm 2's proof is approximate for the ODE, and the paper's f in Algorithm 1 is tanh (can be negative), which voids the sign argument — use a sigmoid f if we rely on the bound.

## Sources
- arXiv:2006.04439 PDF, https://arxiv.org/pdf/2006.04439 (downloaded 2026-12-01).
