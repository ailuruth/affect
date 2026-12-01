# Dao & Gu 2024: "Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality" (read in the original, 2026-12-01)

Citation: T. Dao, A. Gu. "Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality." ICML 2024. arXiv:2405.21060. https://arxiv.org/abs/2405.21060

What I read: arXiv PDF, text-extracted: §1–2 (overview), §3 (semiseparable matrices, Defs 3.1–3.2, Lemma 3.3, Prop 3.4, Thms 3.5, 3.7), §4.3 (structured masked attention, Def 4.2), §5 (duality: Cor 5.1, Thm 5.2), Thm 6.1 statement, §7.1–7.2 (Mamba-2 block, head patterns, Prop 7.2), §8.1 TP equations. Not read: §6 algorithm details, §9 experiments in detail, §10, appendices (proof of Thm 5.2 etc.).

## What it is (exact)
- Selective SSM (eq. 2): h_t = A_t h_{t−1} + B_t x_t, y_t = C_tᵀ h_t; A_t ∈ ℝ^{N×N}, B_t, C_t ∈ ℝ^N, applied per channel of a head of dimension P.
- **Matrix form (eq. 3, Def. 3.2):** y = M x with M_{ji} = C_jᵀ A_j A_{j−1} ⋯ A_{i+1} B_i (j ≥ i), 0 otherwise. M is the "sequentially semiseparable" (SSS) matrix.
- **SSD layer** = selective SSM with **A_t = a_t I (scalar times identity)** and head dimension P ∈ {64, 128}. Then M = L ∘ (C Bᵀ) with **L = 1SS(a): L_{ji} = a_j a_{j−1} ⋯ a_{i+1} (j ≥ i), 0 (j < i)**, a_t ∈ [0, 1] input-dependent. The output Y = (L ∘ C Bᵀ)·X is exactly masked kernel attention with Q = C, K = B, V = X, no softmax.
- 1-SS scalar recurrence (eq. 7): y_t = a_t y_{t−1} + x_t.
- In fast-weight terms (state H_t ∈ ℝ^{N×P}): H_t = a_t H_{t−1} + B_t x_tᵀ, y_t = H_tᵀ C_t (linear attention with a scalar input-dependent forget factor).
- Parametrisation/discretisation unchanged from Mamba (Remark 1): a_t = exp(Δ_t A), Δ_t = softplus(·), A < 0 scalar per head.
- **Structured masked attention (Def. 4.2):** Y = contract(TN, SN, SP, TS → TP)(Q, K, V, L) for any structured L; quadratic mode = (L ∘ QKᵀ)V; linear mode uses fast multiplication by L. Linear attention: L = causal 1's; RetNet: L_{ij} = γ^{i−j}.
- Mamba-2 block: A, X, B, C, (Δ) produced in parallel from the block input (like Q, K, V); short conv; SSD; gate by SiLU(z); **extra normalisation (GroupNorm/RMSNorm) before the output projection, added because "instabilities were prone to arising in larger models"**; B, C shared across heads (multi-value attention pattern, Prop. 7.2 says Mamba-1's S6 is P = 1 with this pattern).

## Results and conditions
- **Thm 3.5.** An SSM with state size N is identical to multiplication by an N-semiseparable matrix in SSS form. Def 3.1: lower-triangular M is N-semiseparable iff every submatrix on/below the diagonal has rank ≤ N. Lemma 3.3 / Prop 3.4: SSS ⇔ semiseparable.
- **Thm 3.7.** Any SSM of state size N on length T can be computed in O(TN) time (after preprocessing).
- **Cor. 5.1.** 1-SS structured masked attention is a diagonal SSM whose diagonal is a scalar multiple of the identity.
- **Thm 5.2.** Any structured masked attention that is an autoregressive process of bounded order must have a semiseparable mask L ("efficient autoregressive attention is general semiseparable SMA").
- **Thm 6.1.** SSD with N = P: O(TN²) training FLOPs, O(TN) inference FLOPs, O(N²) inference memory, dominated by matmuls.
- Stated trade-off: scalar-identity A slightly lowers expressivity vs. Mamba's diagonal A in return for matmul-friendly training and larger N. Associative recall (MQAR) is described as hard for SSMs; Mamba-2 reported better than Mamba-1 there (I did not read the numbers).

## Relevance to the internal-state design
- **Attention duality is exact and gives a readable memory.** The state H_t = Σ_{i≤t} (Π_{k=i+1}^{t} a_k) B_i x_iᵀ is a decayed outer-product associative memory; reading y_t = H_tᵀ C_t = Σ_i L_{ti} (C_tᵀ B_i) x_i is attention over the agent's own lived history with weight = similarity × accumulated forgetting. For an affective agent: "how much does the current situation (C_t) resemble earlier situations (B_i), discounted by everything that happened since" is computed exactly, in O(NP) per tick.
- **Boundedness:** with a_t ∈ [0, 1] and ‖B_t x_tᵀ‖ ≤ K, ‖H_t‖ ≤ a_t‖H_{t−1}‖ + K ⇒ ‖H_t‖ ≤ K/(1 − a_max) if a_t ≤ a_max < 1 (my derivation). Needs a_max < 1 (A < 0 and Δ_t bounded below) for a uniform bound; with a_t → 1 the additive (Hebbian) update grows linearly. This is the gap the delta rule closes (see yang-2024-deltanet, yang-2025-gated-deltanet notes).
- **Mask L as a learned, data-dependent "positional" structure:** L_{ti} = exp(Σ_{k=i+1}^t Δ_k A); cumulative log-forgetting Σ Δ_k is an internal clock that runs fast during salient events and slow otherwise — an affect-relevant notion of subjective time.
- Limit: purely additive write (no erase of a specific association, no correction): interference grows with the number of stored items; scalar a_t forgets everything uniformly.
- Cost: N = P = 64, H heads: per head per tick 2·N·P MACs ≈ 8k; trivial at 10 Hz.

## Sources
- arXiv:2405.21060 PDF, https://arxiv.org/pdf/2405.21060 (downloaded 2026-12-01).
