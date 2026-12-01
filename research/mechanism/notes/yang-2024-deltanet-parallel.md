# Yang, Wang, Zhang, Shen & Kim 2024: "Parallelizing Linear Transformers with the Delta Rule over Sequence Length" (read in the original, 2026-12-01)

Citation: S. Yang, B. Wang, Y. Zhang, Y. Shen, Y. Kim. "Parallelizing Linear Transformers with the Delta Rule over Sequence Length." NeurIPS 2024. arXiv:2406.06484. https://arxiv.org/abs/2406.06484

What I read: arXiv PDF, text-extracted: §2.1–2.2 (linear attention, DeltaNet), §3.1 (WY reparametrisation), §3.3 (architecture, normalisation and eigenvalue argument), §3.4, §4.1–4.2 (synthetic, LM text), §5.1–5.3 (Table 2 unifying recurrences, limitations). Not read: §3.2 chunkwise algorithm in detail, appendices.

## What it is (exact)
- Linear attention: S_t = S_{t−1} + v_t k_tᵀ, o_t = S_t q_t.
- **DeltaNet:** S_t = S_{t−1} − β_t (S_{t−1} k_t − v_t) k_tᵀ = **S_{t−1}(I − β_t k_t k_tᵀ) + β_t v_t k_tᵀ**, o_t = S_t q_t, β_t = σ(W_β x_t) ∈ (0, 1).
- **Online-regression reading (stated in §2.2):** L_t(S) = ½‖S k_t − v_t‖², S_t = S_{t−1} − β_t ∇L_t(S_{t−1}). Footnote: this is Widrow's LMS. By contrast linear attention is one gradient step on the linear loss L_t = −⟨S k_t, v_t⟩.
- Retrieval reading: v_t^old = S_{t−1}k_t, v_t^new = β_t v_t + (1 − β_t)v_t^old, S_t = S_{t−1} − v_t^old k_tᵀ + v_t^new k_tᵀ. β = 1 replaces the old value; β = 0 leaves S unchanged.
- **Feature map/normalisation (§3.3):** k_t = SiLU(W_K x_t)/‖SiLU(W_K x_t)‖₂, same for q. Block: Llama-style, short convs on q/k/v, RMSNorm before output projection "for stable training".
- **WY / pseudo-value form (eq. 3):** S_t = Σ_{i≤t} u_i k_iᵀ with u_t = β_t(v_t − Σ_{i<t} u_i (k_iᵀ k_t)); lets DeltaNet be computed like linear attention with values u.

## Results and conditions
- **Stability condition (§3.3, verbatim content):** "For stability, it is crucial to ensure that the norm of each eigenvalue of the transition matrices does not exceed one. The eigenvalues of I − β_t k_t k_tᵀ are 1 with multiplicity d − 1 and 1 − β_t‖k_t‖² with multiplicity 1." With L2-normalised k and β ∈ (0,1): eigenvalue 1 − β ∈ (0, 1). With β = 1, I − kkᵀ is an orthogonal projection: "erasing information in one subspace while preserving the other d − 1 subspaces". Schlag et al.'s L1 normalisation also gives 0 ≤ 1 − β‖k‖² ≤ 1.
- General associative-RNN class (§5.1): S_t = S_{t−1} • M_t + v_t k_tᵀ, o_t = S_t q_t; DeltaNet uses structured M_t = I − β_t k_t k_tᵀ (generalised Householder), a special case of DPLR M_t = D − a_t b_tᵀ. Table 2 lists the recurrence of ~17 models in this form (Mamba-2: S_t = γ_t S_{t−1} + v_t k_tᵀ; mLSTM: S_t = f_t S_{t−1} + i_t v_t k_tᵀ with normaliser max{1, |z_tᵀq_t|}; Gated DeltaNet: S_t = S_{t−1} α_t (I − β_t k_t k_tᵀ) + β_t v_t k_tᵀ).
- Numbers: MQAR (seq 512, 64 KV pairs): DeltaNet perfect in the hardest setting without convolution; beats Mamba at low model dimension. MAD average 71.8 (Transformer 74.5, Mamba 69.3, GLA 60.0); fuzzy recall best. LM at 340M/15B and 1.3B/100B: DeltaNet beats Mamba and GLA in perplexity and zero-shot; on recall-intensive tasks better than GLA at 340M but worse at 1.3B (state-size scaling). Ablation: L2 norm ≫ L1 norm; SiLU best feature map. 3B/1T tokens: slightly below a same-recipe Transformer.
- Stated limitations (§5.3): training slower than GLA; length generalisation limited, "we speculate … because DeltaNet lacks explicit decay factors"; remedy pointed to Gated DeltaNet.

## Relevance to the internal-state design
- **The cleanest "learning by living" associative memory with a stability proof in two lines.** Each tick: key k_t = situation embedding (unit norm), value v_t = the affective appraisal to associate, β_t = how much this moment should teach. Update is one SGD step on ½‖S k_t − v_t‖². Transition I − β k kᵀ has spectral norm max(1, |1 − β|) = 1 for β ∈ [0, 2] and unit k, so ‖S_t‖₂ ≤ ‖S_{t−1}‖₂ + β_t‖v_t‖ — and more strongly, in the direction k_t the error contracts: (S_t k_t − v_t) = (1 − β_t)(S_{t−1}k_t − v_t). (The first is my one-line consequence of the stated eigenvalues; the second is exact algebra.)
- **What is and is not bounded (my derivation):** the read-out at the written key is a convex combination, S_t k_t = (1 − β_t)S_{t−1}k_t + β_t v_t, so the value stored at the current key never leaves the segment between the old prediction and the target. But a uniform bound on ‖S_t‖ is not implied by the eigenvalue condition alone: the spectral-norm bound above only gives linear growth ‖S_t‖₂ ≤ ‖S_0‖₂ + Σ_s β_s‖v_s‖, and a two-dimensional example (S_{t−1} = R·u(k + y)ᵀ/√2, y ⊥ k, v = Ru) gives ‖S_t‖₂ > ‖S_{t−1}‖₂ for β ∈ (0,1). Components orthogonal to all recent keys never shrink (no forgetting). For a proof of uniform boundedness, add a decay α_t ≤ α_max < 1 (Gated DeltaNet note), which gives ‖S_t‖_F ≤ α_max‖S_{t−1}‖_F + β‖v‖.
- **Targeted forgetting** (β = 1 erases exactly the k-subspace) maps onto reappraisal: revising how one feels about a specific person/situation without touching others.
- Cost at 10 Hz: per head, read S q (d_v d_k) + update (2 d_v d_k) MACs; d_k = d_v = 64, 8 heads ≈ 100k MACs per tick. Memory 8·64·64·4 B = 131 kB.
- Limits: no decay ⇒ saturation in long sessions (S-NIAH-2/3 in the Gated DeltaNet note); eigenvalues in [0,1] ⇒ no state tracking unless β ∈ (0, 2) (grazzi-2024 note).

## Sources
- arXiv:2406.06484 PDF, https://arxiv.org/pdf/2406.06484 (downloaded 2026-12-01).
