# Beck, Pöppel, Spanring, Auer, Prudnikova, Kopp, Klambauer, Brandstetter & Hochreiter 2024: "xLSTM: Extended Long Short-Term Memory" (read in the original, 2026-12-01)

Citation: M. Beck, K. Pöppel, M. Spanring, A. Auer, O. Prudnikova, M. Kopp, G. Klambauer, J. Brandstetter, S. Hochreiter. "xLSTM: Extended Long Short-Term Memory." NeurIPS 2024. arXiv:2405.04517. https://arxiv.org/abs/2405.04517

What I read: arXiv PDF, text-extracted: §2.2 (sLSTM, eqs. 8–17), §2.3 (mLSTM, eqs. 18–27), §4 opening and §4.1 formal-language text, §5 limitations. Not read: §2.4–2.5 block architecture details, numeric tables (extraction garbled), appendices (A.2 stabilisation proof, A.3 parallel form).

## What it is (exact)
- **sLSTM (scalar memory, memory mixing):** c_t = f_t c_{t−1} + i_t z_t; n_t = f_t n_{t−1} + i_t (normaliser); h̃_t = c_t/n_t, h_t = o_t h̃_t; z_t = φ(w_zᵀx_t + r_z h_{t−1} + b_z); **i_t = exp(ĩ_t)**; f_t = σ(f̃_t) OR exp(f̃_t); o_t = σ(õ_t); recurrent connections R_z, R_i, R_f, R_o (memory mixing within heads).
- **Stabiliser (eqs. 15–17):** m_t = max(log f_t + m_{t−1}, log i_t); i′_t = exp(ĩ_t − m_t); f′_t = exp(log f_t + m_{t−1} − m_t). App. A.2 claims replacing f, i by f′, i′ changes neither outputs nor loss gradients.
- **mLSTM (matrix memory, no mixing, parallelisable):** C_t = f_t C_{t−1} + i_t v_t k_tᵀ; n_t = f_t n_{t−1} + i_t k_t; **h̃_t = C_t q_t / max(|n_tᵀ q_t|, 1)**, h_t = o_t ⊙ h̃_t; q = W_q x + b_q, k = (1/√d) W_k x + b_k, v = W_v x + b_v; i_t = exp(w_iᵀx_t + b_i); f_t = σ(·) or exp(·); o_t = σ(W_o x_t + b_o). Same stabiliser as sLSTM.
- Rationale stated: covariance rule C_t = C_{t−1} + v k ᵀ (eq. 18, keys/values zero-mean after layer-norm) is "optimal (Dayan & Willshaw 1991) for a maximal separability of retrieved binary vectors, … maximal signal/noise ratio"; forget gate = decay rate, input gate = learning rate (fast weight programmer view).
- Notation xLSTM[a:b] = ratio of mLSTM to sLSTM blocks (e.g. [7:1]).

## Results and conditions
- No stability or capacity theorem in the main text; stability is engineered: normaliser n_t, lower bound 1 in the denominator, log-space stabiliser m_t.
- Formal languages (Delétang et al. tasks, 2-block models): "Models such as Transformers or State Space Models without memory mixing (no state tracking) cannot solve, e.g. regular grammars like the parity task"; sLSTM-containing variants solve state-tracking tasks (scaled accuracies near 1.0 on several; exact numbers not reliably extractable).
- MQAR: mLSTM matrix memory improves associative recall; LM on 15B and 300B SlimPajama tokens: xLSTM[1:0] and [7:1] best among compared methods (Llama, Mamba, RWKV-5/6, …) in the 15B comparison.
- Limitations stated: sLSTM not parallelisable; mLSTM kernels ~4× slower than FlashAttention/Mamba scan at the time; d×d memory cost; **"initialization of the forget gates must be chosen carefully"**; matrix memory can be overloaded at long context.

## Relevance to the internal-state design
- **Exponential input gate = unbounded salience weighting with explicit normalisation.** The ratio h̃ = c/n is a gate-weighted running average of z (sLSTM): c_t/n_t = Σ_s (i_s Π_{r>s} f_r) z_s / Σ_s (i_s Π_{r>s} f_r). With |z| ≤ 1 (φ = tanh), **|h̃_t| ≤ 1 for any gate values** (convex combination; my derivation). This is a clean way to let a single salient event dominate the affective average (i = e^{large}) without destabilising the state — "revising a storage decision" in the paper's words.
- mLSTM's read-out normaliser max(|nᵀq|, 1) bounds h̃ by ‖C q‖ when the query is weakly matched; C itself is a decayed Hebbian (covariance) memory — additive, no error correction (compare Gated DeltaNet). Boundedness of C needs f_t ≤ f_max < 1 and bounded i_t, which the exponential input gate does not guarantee without the stabiliser (the stabiliser rescales, but the paper's invariance claim is about outputs, not a norm bound on C).
- sLSTM's memory mixing (recurrent R) gives state tracking (parity etc.) that diagonal SSMs cannot — the same capability Grazzi et al. obtain by negative eigenvalues — but at the cost of a nonlinear, sequential recurrence (fine at 10 Hz on CPU, where we run sequentially anyway).
- Cost at 10 Hz: sLSTM with 4 gates, hidden 256: ~4·256·(256+in) MACs ≈ 0.5 M; mLSTM per head 3d² ≈ 12k for d = 64. Negligible.
- Limits: no proofs; exponential gating needs log-space care in float16/32 on device.

## Sources
- arXiv:2405.04517 PDF, https://arxiv.org/pdf/2405.04517 (downloaded 2026-12-01).
