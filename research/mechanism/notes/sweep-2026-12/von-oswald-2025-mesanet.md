# von Oswald et al. 2025: "MesaNet: Sequence Modeling by Locally Optimal Test-Time Training"
Citation: Johannes von Oswald, Nino Scherrer, Seijin Kobayashi, Luca Versari, Songlin Yang, Sarthak Mittal, Maximilian Schlegel, Kaitlin Maile, Yanick Schimpf, Oliver Sieberling, Alexander Meulemans, Rif A. Saurous, Guillaume Lajoie, Charlotte Frenkel, Razvan Pascanu, Blaise Agüera y Arcas, João Sacramento. "MesaNet: Sequence Modeling by Locally Optimal Test-Time Training." ICLR 2026. arXiv:2506.05233v2 (5 Jun 2025, rev. 3 Jun 2026). Link: https://arxiv.org/abs/2506.05233
Read: arXiv v2 HTML: abstract, §1–3 (Eqs. 1–10), §4.1, §5 (test-time compute), §6, App. I (state tracking). Appendix C/D derivations skimmed.
Topic: 1 — new sequence and memory primitives beyond softmax attention

## Idea in plain words
Linear attention, Mamba, xLSTM and DeltaNet can all be read as a small linear model (key → value) that is trained online by one gradient step per token. The Mesa layer instead keeps that linear model at the exact optimum of a ridge-regression loss over everything seen so far (with forgetting), at every step. It only needs two running sums — a value–key cross-covariance G and a key covariance H — and answers a query by solving one linear system (H+Λ)q* = q with conjugate gradient. Because the solve is iterative with a stopping tolerance, the layer spends more compute on hard, ill-conditioned moments and less on easy ones. It stores a new association in one shot, whereas the delta rule needs repeated presentations.

## Core equations
Test-time objective and its closed-form optimum (Eqs. 4–6):
$$\hat\Phi_t=\arg\min_\Phi\ \tfrac12\sum_{t'\le t}\zeta_{tt'}\|v_{t'}-\Phi k_{t'}\|^2+\tfrac12\mathrm{Tr}(\Phi\Lambda\Phi^\top),\qquad \Delta e_t=\hat\Phi_tq_t=G_t(H_t+\Lambda)^{-1}q_t$$
$k,q\in\mathbb{R}^{n_a}$, $v\in\mathbb{R}^{n_v}$ keys/queries/values; $\zeta_{tt'}=\prod_{s=t'+1}^{t}\gamma_s$ cumulative forgetting; $\Lambda$ diagonal positive regulariser (learned, static); $\Phi$ the linear key→value map.

State recursions (Eq. 8) and output (Eq. 7):
$$G_t=\gamma_tG_{t-1}+\beta_tv_tk_t^\top,\qquad H_t=\gamma_tH_{t-1}+\beta_tk_tk_t^\top,\qquad o_t=G_t\,\mathrm{linsolve}(H_t+\Lambda,\,q_t)$$
$\gamma_t\in[0,1]$ forget gate, $\beta_t\in[0,1]$ input gate (both functions of the token); $G_t\in\mathbb{R}^{n_v\times n_a}$, $H_t\in\mathbb{R}^{n_a\times n_a}$. With 0 CG steps ($q^*=q$) the layer is exactly gated linear attention (GLA).

Comparison rules (from §2): GLA = one gradient step on $-v^\top\Phi k$ (Hopfield energy) with weight decay; DeltaNet = one step on $\tfrac12\|v-\Phi k\|^2$ evaluated on the latest token only.

## What it can do that earlier methods could not
- Optimal (least-squares) linear associative memory with forgetting at every step; one-shot storage; a second-order online learner versus DeltaNet's first order.
- 140M/440M/1B MesaNets on SlimPajama reach lower validation perplexity than Mamba-2, xLSTM, DeltaNet, Gated DeltaNet and match a same-backbone Transformer on average (Table 2; Hawk-Mesa hybrid surpasses it). MesaNet is best among RNNs on global reasoning, in-context learning and in-context recall benchmarks, still behind Transformers on recall.
- All RNNs (MesaNet included) beat Transformers on early tokens of a sequence and fall behind later — a finding about where recurrent memories help.
- Adaptive test-time compute: condition numbers of $H+\Lambda$ are bimodal across heads; a stopping tolerance ε=1e−4 matches 30 fixed CG steps while averaging ≈9 steps.
- State tracking: needs a trick (large Λ plus γ∈(−1,1), which turns it back into GLA) to solve parity; the authors call this "rather a bug than a feature" — the optimal-regression memory does not by itself give state tracking.

## Compute at inference
Recurrent, constant memory: state = $G$ ($n_v\times n_a$) plus $H$ ($n_a\times n_a$), e.g. 2 × 128×128 per head. Per token: two rank-1 updates plus $k$ CG iterations, each a matrix–vector product with $H$: $O(k\,n_a^2+n_vn_a)$; roughly $k$ times the FLOPs of GLA/Mamba-2 (≈ k−1 times DeltaNet). Decode is memory-bound so wall-clock is near other linear models on H100/TPU. No backprop at test time; the inner "training" is a linear solve. They suggest Sherman–Morrison recursion at inference when γ≈1 (O(n_a²) per step, no CG).

## Relevance here
- Learning by living: this is the cleanest "fit the person so far" primitive — the agent's internal map from its own state/context (keys) to the partner's responses (values) is always the ridge-regression optimum over the discounted lifetime, one-shot, with bounded memory.
- H_t is a covariance of what the agent has experienced: its eigen-structure is a free "familiarity / novelty" signal (a new key in a poorly-covered direction gives a large $(H+\Lambda)^{-1}$ gain). The CG iteration count is itself a measurable "effort" signal.
- Cheap at our scale: with $n_a=32$–64 and 10 Hz, even a direct Cholesky solve is fine; no CG needed.
- Caveat: assumes the mapping is static apart from exponential forgetting (no explicit volatility); see hejabi-2026-voltic.md for the Kalman version that separates change from noise.
