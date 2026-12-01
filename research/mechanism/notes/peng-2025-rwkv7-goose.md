# Peng, Zhang, Goldstein et al. 2025: "RWKV-7 "Goose" with Expressive Dynamic State Evolution" (read in the original, 2026-12-01)

Citation: B. Peng, R. Zhang, D. Goldstein, et al. "RWKV-7 'Goose' with Expressive Dynamic State Evolution." arXiv:2503.14456 (2025). https://arxiv.org/abs/2503.14456

What I read: arXiv PDF, text-extracted: Table 1 (recurrences), §1–2 extracts on the generalised delta rule, §4.1 time mixing (eqs. 1–19), Appendix C (Theorem 1 on eigenvalues/stability, full proof), Appendix D statements (Theorems 2–3, Lemmas 1–2). Not read: §4.2+ (channel mixing, output), training/evaluation sections in detail, Appendices E–L.

## What it is (exact)
- **Generalised delta rule (Table 1):** S_t = S_{t−1}(diag(w_t) + z_tᵀ b_t) + v_tᵀ k_t; RWKV-7 sets **z_t = −κ̂_t, b_t = κ̂_t ⊙ a_t**:
  **wkv_t = wkv_{t−1}(diag(w_t) − κ̂_tᵀ(a_t ⊙ κ̂_t)) + v_tᵀ k̃_t**, wkv_0 = 0 (eqs. 16–17); parallel form (eq. 18): wkv_t = Σ_i v_iᵀ k̃_i Π_{j>i}(diag(w_j) − κ̂_jᵀ(a_j ⊙ κ̂_j)).
- Per-channel quantities (eqs. 3–14): a_t = sigmoid(loramlp_a(x_t^a)) ∈ (0,1)^D ("in-context learning rate", vector); removal key κ_t = k_t ⊙ ξ (ξ learned, ≈ [−5.3, 9.4]), normalised per head κ̂_t = κ_t/‖κ_t‖₂ (eq. 15); replacement key k̃_t = k_t ⊙ lerp(1, a_t, α) (α "replacement rate booster"); **decay w_t = exp(−e^{−0.5} sigmoid(d_t)) ∈ (exp(−e^{−0.5}), 1) ≈ (0.545, 1)** ("in-context weight decay"), clamped "in favor of a smaller condition number for diag(w_t), which maintains better training stability"; value residual v_t = lerp(v_{t,0}, v_{t,l}, ν_t) for l ≥ 1; receptance r_t (query), gate g_t; token shift x_t^□ = lerp(x_t, x_{t−1}, µ_□).
- Transition (eq. 19): G_t = diag(w_t) − κ̂ᵀ(a ⊙ κ̂) = (I − κ̂ᵀ((a/w) ⊙ κ̂))diag(w) — a scaled, non-symmetric generalisation of the Householder-like DeltaNet transition; decays all subspaces (via w) and removes along κ̂ (via a).
- Models: RWKV7-World3 0.1B, 0.4B, 1.5B, 2.9B trained on a 3.119T-token multilingual corpus; claimed SoTA multilingual at 3B and matching 3B SoTA in English with fewer training tokens.

## Results and conditions
- **Appendix C, Theorem 1.** A = diag(w) − c κ̂ᵀ(a ⊙ κ̂), all entries of w in (u, 1) with u = exp(−e^{−1/2}) = 0.5452…, all entries of a in (0, 1), κ̂ a unit row vector, **c ∈ (0, 1 + u)**. Then: (1) A is similar to a symmetric matrix (B = diag(a)^{1/2} A diag(a)^{−1/2} = diag(w) − c(κ̂ diag(a)^{1/2})ᵀ(κ̂ diag(a)^{1/2})), hence diagonalisable; (2) all eigenvalues lie in (−1, 1); (3) at most one negative eigenvalue (Sylvester's law of inertia); (4) **if a_t is time-independent, ‖Π_{t=1}^T A_t‖₂ ≤ K = min(a)^{−1/2}** for all T (each B_t is a symmetric contraction, ‖B_t‖₂ ≤ 1, and the similarity transform is fixed). c = 1 in released models. Authors: "While our stability proof only holds for time-independent a_t, we do not observe any problems with time-varying a_t in practice."
- **Theorem 2.** With c = 2, RWKV-7 can solve an NC¹-complete problem (tracking swaps on 5 elements, Lemma 2; Lemma 1: transition can represent any swap matrix with κ̂ = (e_x − e_y)/√2, a = 1, w = 1). Beyond TC⁰ unless TC⁰ = NC¹.
- **Theorem 3.** For any regular language there is a 4-layer RWKV-7 that recognises it (factorising DFA transitions into elementary matrices, including a "copy" transition, Lemma 3).

## Relevance to the internal-state design
- **A ready-made, proven contraction certificate for a vector-gated delta-rule memory.** Theorem 1(4) is exactly the kind of statement a stability proof needs: under per-channel decay w ∈ (0.545, 1), per-channel learning rate a ∈ (0,1) fixed over time, unit removal key, the product of transitions is uniformly bounded by min(a)^{−1/2}. With bounded writes ‖v_tᵀk̃_t‖ ≤ W this gives ‖wkv_t‖₂ ≤ K·Σ‖·‖ — and with the strict eigenvalue bound and the fixed similarity transform, a geometric bound ‖wkv_t‖ ≤ K W/(1 − ρ) where ρ = sup ‖B_t‖₂ < 1 (my extension, needs sup over t of ‖B_t‖ strictly below 1, which holds when w entries are bounded away from 1). Design consequence: **if we want a proof, make a_t time-independent (learned per channel, updated only nightly) and let only w_t and the keys depend on the input**; or use the scalar-β Gated DeltaNet form, which has a direct norm bound.
- **Per-channel forgetting (vector w_t) and per-channel learning rate (vector a_t)** give each dimension of the affective memory its own timescale and plasticity — e.g. fast-forgetting arousal channels next to slow attachment channels — while retaining the online-regression reading (one corrected step towards v along κ̂).
- Negative eigenvalues (c > 1) buy alternation/permutation tracking (turn-taking, "whose move is it") at the cost of losing the a-fixed contraction margin as c → 1 + u.
- Cost at 10 Hz: per head (D/h = 64) about 3·64² MACs for the state update plus low-rank MLPs for gates: well under 1 M MACs per layer per tick.
- Limits: stability theorem excludes the time-varying a_t actually used; no capacity theorem.

## Sources
- arXiv:2503.14456 PDF, https://arxiv.org/pdf/2503.14456 (downloaded 2026-12-01).
