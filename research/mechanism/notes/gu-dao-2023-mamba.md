# Gu & Dao 2023: "Mamba: Linear-Time Sequence Modeling with Selective State Spaces" (read in the original, 2026-12-01)

Citation: A. Gu, T. Dao. "Mamba: Linear-Time Sequence Modeling with Selective State Spaces." arXiv:2312.00752 (v2, 2024; COLM 2024). https://arxiv.org/abs/2312.00752

What I read: arXiv PDF, text-extracted: §2 (SSM background), §3 (selection, algorithm, architecture, properties, init), §4.1 (synthetics), §4.6 ablation tables 7–9 text, App. C (proof of Thm 1). Not read: §4.2–4.5 in detail (language/DNA/audio scaling), App. B, D (kernel), E.

## What it is (exact)
- Continuous SSM (eq. 1): h′(t) = A h(t) + B x(t), y(t) = C h(t). Discrete (eq. 2): h_t = Ā h_{t−1} + B̄ x_t, y_t = C h_t. Convolution form (eq. 3): K̄ = (CB̄, CĀB̄, …, CĀ^k B̄, …), y = x ∗ K̄ (only for time-invariant parameters).
- **ZOH discretisation (eq. 4):** Ā = exp(ΔA), B̄ = (ΔA)⁻¹(exp(ΔA) − I)·ΔB.
- **Selection (Algorithm 2, "S6"):** per input channel d (D channels, state N per channel, A ∈ ℝ^{D×N} diagonal, time-invariant):
  B_t = s_B(x_t) = Linear_N(x_t), C_t = s_C(x_t) = Linear_N(x_t), Δ_t = τ_Δ(Parameter + s_Δ(x_t)), s_Δ = Broadcast_D(Linear_1(x)) (or low-rank Linear_D(Linear_R(x))), τ_Δ = softplus. Then Ā_t = exp(Δ_t A), B̄_t from (4), h_t = Ā_t h_{t−1} + B̄_t x_t, y_t = C_t h_t. Time-varying: computed by (parallel) scan only.
- A initialisation: real S4D-Real A_n = −(n+1) (default; better for language, Tb. 8), complex S4D-Lin A_n = −½ + n i. Δ bias initialised to τ_Δ⁻¹(Uniform[0.001, 0.1]).
- Block: expansion E = 2; input projection, short causal conv, SiLU, S6, multiplicative SiLU gate branch, output projection; optional LayerNorm; blocks stacked homogeneously with residual + norm.

## Results and conditions
- **Theorem 1 (gating = discretisation).** N = 1, A = −1, B = 1, s_Δ = Linear(x), τ_Δ = softplus ⇒ g_t = σ(Linear(x_t)), h_t = (1 − g_t) h_{t−1} + g_t x_t. Proof (App. C): Ā = exp(−softplus(z)) = 1/(1 + e^z) = 1 − σ(z), B̄ = 1 − Ā = σ(z). I.e. a convex-combination leaky integrator whose gate is set by the input.
- Mechanistic reading (§3.5.2, stated qualitatively): Δ → 0 ignores input and persists state; Δ → ∞ resets state to current input ("boundary resetting"); B_t gates what enters the state, C_t what leaves it. Making A selective is claimed redundant because A enters only via exp(ΔA).
- Stability is implied by the parametrisation (not stated as a theorem in this paper): Δ_t > 0 (softplus) and Re(A) < 0 give |Ā_t| = exp(Δ_t Re A) ∈ (0, 1) per entry for every input.
- Numbers: Selective Copying (Tb. 1) S4 no gate 18.3% → S6 no gate 97.0%; H3+S6 99.7%; Mamba+S6 99.8%. Induction heads (Tb. 2): 2-layer, trained at length 256, generalises perfectly to 2²⁰ = 1,048,576 (4000×), other methods ≤ 2×. Inference throughput 4–5× a Transformer of similar size. Ablations: Δ is the most important selective parameter (Tb. 7); real S4D-Real init perplexity 8.71–8.85 vs complex S4D-Lin 9.16 (Tb. 8); larger N helps strongly when selective.

## Relevance to the internal-state design
- **Input-gated, stable-by-construction leaky integrator.** Per channel: h_t = exp(−Δ_t a) h_{t−1} + (1 − exp(−Δ_t a))·b_t x_t (ZOH with scalar a > 0, B̄ simplified). For any Δ_t ≥ 0, a > 0 the multiplier is in (0, 1] and the update is a convex combination of h_{t−1} and b_t x_t (when B̄ = 1 − Ā, as in Thm 1); hence |h_t| ≤ max(|h_{t−1}|, |b_t x_t|): the state stays inside the convex hull of past drives. This is a clean invariant-set argument for boundedness, input-independent. (The invariant-set statement is my derivation from Thm 1's form, not a theorem of the paper.)
- **Event-driven timescale.** Δ_t is a learned function of the current percept: salient events (insult, laughter) can drive Δ large (fast update, near reset), neutral ticks small Δ (persistence). This is the affect "inertia vs. reactivity" knob, per channel, with A setting the per-channel base timescale: half-life at 10 Hz = ln 2/(Δ a) ticks.
- **Continuous-time reading** supports irregular sampling: set Δ_t = (elapsed seconds) × learned rate if ticks are dropped on the M1.
- Not an associative memory in the fast-weight sense (state is N×D vectors; recall is via B_t/C_t projections, trained offline); no online-learning rule. Diagonal positive-real Ā cannot alternate or count (see grazzi-2024, merrill-2024 notes).
- Cost per tick: O(D·N) for the scan plus the projections (≈ 3ED² per block); D = 256, N = 16, E = 2: ~0.4 M MACs/block, trivial on CPU at 10 Hz.

## Sources
- arXiv:2312.00752 PDF, https://arxiv.org/pdf/2312.00752 (downloaded 2026-12-01).
