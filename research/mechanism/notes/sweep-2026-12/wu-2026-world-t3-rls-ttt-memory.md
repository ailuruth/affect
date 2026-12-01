# Wu, Li et al. 2026: "World-T3: Test-Time Training as Persistent Memory for Real-Time Video World Models"
Citation: Junyi Wu, Zekun Li, Chenhongyi Yang, Chen Guo, Lingchen Yang, Yongan Zhang, Xinyi Zhang, Hongbing Hu, Bartek Rymkowski, Srinath Sridhar, Yan Yan, Xijie Huang. "World-T³: Test-Time Training as Persistent Memory for Real-Time Video World Models." arXiv:2610.17434, submitted 2026-10-12. Link: https://arxiv.org/abs/2610.17434
Read: arXiv HTML: abstract, §1, §2 (related work on TTT-as-memory), §3.1–3.2 (block-causal context, Test-Time Memory Consolidation: eqs. 1–6, outer-loop learning), App. C.1/C.4 configuration fragments and the latency paragraph. Results tables not read in detail; no ablation of the RLS rule against a gradient write was located in what I read.
Topic: 2 — Fast weights and test-time training (learning while running)

## Idea in plain words
An interactive, camera-controlled video world model (built from Wan2.2-5B) must show the same scene when the camera comes back to a place it has seen. Attention only covers a short window, so older blocks of generated video are written into a small fast-weight memory in each transformer layer as they leave the window. The memory is keyed by camera pose and stores content features. The new element is the write rule. Camera trajectories are smooth, so successive pose keys are nearly collinear, and a plain gradient/delta write keeps reinforcing the same directions. World-T3 instead keeps the exact ridge-regression solution over all past writes with recursive least squares (RLS): it tracks the inverse key-covariance matrix and writes only the part of each new key that is not already covered. The result is independent of the order of observations, with constant memory and per-step cost.

## Core equations
Write = weighted ridge regression over everything written so far, anchored to a learned base readout:
$$\min_{W_2}\ \sum_{i\le j}w_i\,\big\|v_i-W_2\phi_i\big\|^2+\lambda\,\big\|W_2-W_2^{(0)}\big\|_F^2,\qquad \phi_j=\mathrm{gelu}(W_1k_j)$$
- $k_j=\varphi_K(\Pi_{e_j})$: key from the camera raymap of evicted block $e_j$; $v_j=\varphi_V(h_{e_j})$: value from its clean hidden state; $W_1$: fixed (outer-learned) key feature map; $W_2$: the fast readout matrix; $w_j$: learned per-write weight; $\lambda=10^{-3}$; $W_2^{(0)}$: learned base readout (prior).

Online exact solution (RLS), one step per eviction per layer:
$$g=\frac{P\phi}{w^{-1}+\phi^\top P\phi},\qquad W_2\leftarrow W_2+\big(v-W_2\phi\big)g^\top,\qquad P\leftarrow P-g\,\phi^\top P,\qquad P_0=I/\lambda$$
- $P_j=\big(\sum_{i\le j}w_i\phi_i\phi_i^\top+\lambda I\big)^{-1}$: inverse regularised key covariance; $g$: gain vector. $(v-W_2\phi)$ is a delta-rule prediction error, and $P\phi$ whitens the key against what memory already spans.

Read and inject:
$$m_b=W_2\,\mathrm{gelu}(W_1k_b),\qquad h_b\leftarrow h_b+\gamma\odot W_{\mathrm{out}}m_b$$
- $k_b$: key of the *target* camera pose; $\gamma$: learned per-channel gate. All of $W_1$, $W_2^{(0)}$, $\varphi_K$, $\varphi_V$, $w$, $\gamma$ are trained through the recursion with the ordinary video-diffusion loss (outer loop).

## What it can do that earlier methods could not
- Persistent scene memory at constant cost: authors report first place on all six revisit-consistency measures against five recent video world models, and 20.6 FPS at 1280×704 on one B200 with live memory updates (4-step distilled generator). It is the only compared model above 16 FPS.
- Compared with gradient-descent/delta-rule TTT writes (TTT layers, Titans, LaCT), RLS gives the exact least-squares solution at every step and is order-invariant. It addresses the failure where correlated keys make repeated writes redundant. Compared with explicit 3D maps, frame retrieval or token buffers, storage does not grow with rollout length.

## Compute at inference
- Per write, per layer: $O(d_\phi^2+d_\phi d_v)$ for the rank-1 updates of $P$ ($d_\phi\times d_\phi$) and $W_2$ ($d_v\times d_\phi$). Per read: one small MLP forward. No backprop at test time; closed-form updates.
- State per layer: $W_2$ and $P$; constant in sequence length. $P$ is quadratic in key-feature size, so key features must stay small.
- RLS without forgetting gives every past write equal weight forever; there is no forgetting factor in eq. 3 (the learned weights $w_i$ are per-write scalars).

## Relevance here
- Learning by living, write rule: RLS is the principled answer when the stream is highly autocorrelated, which a 10 Hz face/voice stream is. Consecutive frames are near-duplicates, so a naive Hebbian/delta write overcounts them. Tracking $P$ makes each write count only for its novel part. It is cheap if keys are low-dimensional (e.g. an affect/context code of 32–128 dims).
- Keying the memory by a *structured* variable (here camera pose) rather than by content is the transferable idea. For the project, key by the agent's own internal/interaction state (e.g. turn phase × own affect) and store the partner's response features, giving "what this person does when I am in state X" as a regression memory.
- Caveat: no forgetting factor, so for months-long use one would add an RLS forgetting factor (standard: scale $P$ by $1/\rho$ each step) or periodic reset. Covariance blow-up with a forgetting factor needs care.
- Caveat: very heavy generator; only the memory module is relevant here.
