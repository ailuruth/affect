# Behrouz, Razaviyayn, Zhong & Mirrokni 2025: "It's All Connected: A Journey Through Test-Time Memorization, Attentional Bias, Retention, and Online Optimization" (read in the original, 2026-12-01)

Citation: A. Behrouz, M. Razaviyayn, P. Zhong, V. Mirrokni. "It's All Connected: A Journey Through Test-Time Memorization, Attentional Bias, Retention, and Online Optimization." arXiv:2504.13173v1 (17 Apr 2025). https://arxiv.org/abs/2504.13173 (the "Miras" framework; models Moneta, Yaad, Memora).

What I read: the arXiv v1 PDF, text-extracted. I read §3 (Def. 3.1, the FTRL and Learning–Retaining viewpoints, Prop. 3.2, Remarks 1–4), §4 (how existing models fit), §5.1–5.4 (alternative attentional biases and retention gates, the Moneta/Yaad/Memora equations, parallel training), the §6 text and the ablation (Table 4 values legible). Not read: Appendix B proofs and the table numbers for the LM and NIAH comparisons (garbled).

## What it is / protocol (exact)
- **Def. 3.1:** associative memory M : K → V, learned by M* = argmin_M L(M(K); V). L is called the **attentional bias**.
  - Remark 2: this is meta-learning. "the attentional bias is optimized in the inner-loop and all other parameters ... (e.g., linear projections, convolutions, etc.) are optimized in the outer-loop."
- **FTRL viewpoint:** W_t = argmin_{W∈𝒲} Σ_{i≤t} ℓ̂_i(W; k_i, v_i) + (1/η_t) R_t(W). The sum is the "Attentional Bias" and the regulariser the "Memory Stability" term. Online GD (Eq. 5) is the special case of linear ℓ̂ and quadratic R (Eq. 7).
- **Learning–Retaining viewpoint (the paper's main lens):**
  **W_t = argmin_{W∈𝒲} ℓ̃_t(W; k_t, v_t) + Ret_t(W, W_{t−1}),  Ret_t = (1/η_t) D_t(W, W_{t−1}) + (1/α_t) G_t(W)**
  - D_t is "Local Retention", a premetric that keeps W near W_{t−1}. G_t is "Global Retention", which controls memory size.
  - η_t is "a meta in-context learning rate, where larger values of η_t leads to learning more from new concepts, while allowing higher forgetting of previously learned concepts."
  - Prop. 3.2: with D = the Bregman divergence of h_t(W) = Σ_{i<t} ℓ̂_i + R/η, the two viewpoints coincide.
- Remark 3: "there is no memory erasing or forgetting process ... but the model might decide to not retain the past state of the memory". They therefore rename forget gates "Retention Gates".
- **Four design choices:** (1) memory structure, which may be constrained, e.g. "within an L2 ball to avoid infinite values or unstable training"; (2) attentional bias; (3) retention regulariser; (4) memory algorithm (GD, momentum, Newton, non-parametric).
- **Existing models as instances:**
  - Hebbian, with ℓ̃ = −2⟨Mk, v⟩ and Ret = ‖M − αM_{t−1}‖²_F: M_t = αM_{t−1} + v kᵀ (Eq. 8). This covers LA, RetNet and Mamba2 (data-dependent α_t).
  - Delta, with ℓ = ‖Mk − v‖² and the same retention: M_t = α(I − η_t k kᵀ)M_{t−1} + v kᵀ (Eq. 9, as printed). This covers DeltaNet, Gated DeltaNet and RWKV-7.
  - Titans: ℓ2 MLP objective with D = ‖W − W_{t−1}‖², G = ‖W‖², and GD with momentum.
  - Softmax attention: the non-parametric Nadaraya–Watson solution with no retention.
- **New attentional biases:**
  - ℓ_p (Eqs. 10–11): W_t = W_{t−1} − p η_t Sign(Wk − v) ⊙ |Wk − v|^{p−1} kᵀ. p = 1 gives the "value-less associative memory" (Eq. 12).
  - Huber: three variants (Eqs. 13–16). The mixture is W_t = W_{t−1} − η_t ∇ℓ₂ if ‖M(k) − v‖ ≤ δ_t, else W_{t−1} − η_t δ_t ∇ℓ₁. It is motivated as "Memory with Coping Mechanism", i.e. robustness to "extreme events".
  - Robust-to-value-shift (Eq. 17): a worst case over ‖δv‖ ≤ Δ, giving the loss ½‖e‖² + Δ‖e‖ + ½Δ².
- **New retention gates:**
  - f-divergence on a scaled simplex: W_t = W_{t−1} ⊙ g(−ζ_t − η_t ∇ℓ) (Eq. 18). The KL plus entropy version gives **W_t = c·Softmax((1 − λ_t) log W_{t−1} − η′_t ∇ℓ)** (Eq. 21).
  - Elastic net, which mixes soft and hard forgetting: W_t = S_γ(λW_{t−1} − ζ∇ℓ), with S_γ the soft threshold (Eq. 22). An FTRL variant is Eq. 23.
  - L_q-norm stability and Bregman/mirror descent, e.g. a sigmoid-bounded memory W_t = σ(ln(W/(1 − W)) − η∇ℓ), which keeps entries in (0, 1).
- **Models** (all use a memory MLP M(x) = x + LN(W₁σ(W₂x)) with 4× expansion and GELU; Llama-style backbone; channel-wise low-rank η_t, δ_t, α_t; chunked parallel training with b = 16 or 64):
  - **Moneta**, (p, q) = (3, 4): A_t = α_t A_{t−1} − η_t ∇ℓ_p(W_{t−1}), W_t = A_t / ‖A_t‖_q^{q−2} (Eq. 24).
  - **Yaad**: **W_t = α_t W_{t−1} − η_t ∇ℓ₂ if ‖M(k_t) − v_t‖ ≤ δ_t, else α_t W_{t−1} − η_t δ_t ∇ℓ₁** (Eq. 26). Its retention is (1/2θ_t)‖W − W_{t−1}‖² + (1/β_t)‖W‖², which the authors say is equivalent to the Titans forget gate.
  - **Memora**: **W_t = Softmax(α_t log W_{t−1} − η_t ∇ℓ₂(W_{t−1}))** (Eq. 27). Inside a chunk it uses the linear version and the nonlinear one at chunk boundaries.
- **Learned at test time:** only W (the memory MLP weights). Everything else, including the networks producing η_t, α_t and δ_t, is trained by next-token prediction (FineWeb-Edu or C4, 4K context, 120M–1.3B parameters, 15–100B tokens).

## Results and conditions
- Text claims:
  - "All of our variants outperforms all the baselines including Transformer++, modern linear recurrent models and hybrid methods" on LM and common-sense tasks.
  - They scale better with training context 2K→32K.
  - On S-NIAH (RULER) they outperform the baselines "with a considerable margin", and Moneta is best on the synthetic-noise passkey variant.
- Ablations:
  - p in ℓ_p: no monotone trend; p = 3 is best and p = 4 worst.
  - q (retention norm) "can change the scaling pattern when increasing the context length ... a powerful retention gate can improve the memory management".
  - **Yaad component ablation (Table 4, avg LM accuracy):** full 53.98; − retention gate 50.63; − input-dependent δ 52.19; − ℓ2 part 52.86; − ℓ1 part 53.04; linear memory 51.57. Removing retention is the largest single loss.
- **Stability/forgetting statements:**
  - Retention is framed as "Memory Stability" (FTRL) and as the term that "regularizes the changes in W to make the learning dynamics stable and to retain previously learned knowledge".
  - Bounded-by-construction memories: simplex (Memora), sigmoid box, L2 ball, q-norm normalisation (Moneta).
  - For training stability they use smooth surrogates, Sign(x) ≈ tanh(αx) and |x| ≈ √(x² + ε).
  - No convergence or regret theorem is given for the gated, data-dependent dynamics. Prop. 3.2 is an equivalence, not a stability result.

## Relevance to the internal-state design
- **The stated account of stability we need can be written in Miras form (our proposal):**
  - Fast weights: W_t = argmin ℓ̃_t(W) + (1/η_t)‖W − W_{t−1}‖² + (1/α_t)‖W − W̄‖².
  - Here W̄ is the nightly-consolidated slow weights rather than zero. The global retention then pulls toward what was consolidated, not toward amnesia.
  - The GD solution is W_t = (1 − α̃_t)W_{t−1} + α̃_t W̄ − η̃_t ∇ℓ.
  - This is the Miras retention gate with a non-zero anchor, and it has the same form as EWC/online-EWC's quadratic anchor (kirkpatrick-2017-ewc.md) once ‖·‖ is Fisher-weighted.
  - This gives one equation that both learns by living (ℓ̃), stays near yesterday (D), and stays near the consolidated self (G).
- **Bounded memories give a trivial uniform bound on the state**, which is a requirement of the two-timescale SA arguments in borkar-two-timescale-sa.md. Memora's softmax-on-simplex and Moneta's norm projection are examples. A simple choice for us: an L2-ball projection after each update.
- **Huber/Yaad "coping" attentional bias:**
  - For an affective agent living with one person, rare extreme episodes (a fight, a shock) produce huge ℓ2 gradients. Under plain TTT these would dominate W.
  - With Huber, gradient magnitude is capped at δ_t‖k‖ beyond the threshold.
  - Whether the agent *should* learn strongly from extreme events is a design decision: affect theory suggests salient events should be learned more, not less. The δ_t gate makes that decision explicit and learnable instead of accidental.
- **Evaluation:** Miras, like Titans and Atlas, is evaluated only within one context (perplexity, NIAH). Nothing measures retention once W is reset or after the stream moves on. For our use the retention gate's value has to be shown with BWT/forgetting (lopez-paz-ranzato-2017-gem-metrics.md) and worst-case min-ACC over a sequence of sessions (de-lange-2023-stability-gap.md).

## Sources
- arXiv:2504.13173v1 PDF, https://arxiv.org/pdf/2504.13173 (downloaded and read 2026-12-01).
