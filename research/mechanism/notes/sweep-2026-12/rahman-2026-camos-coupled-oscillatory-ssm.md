# Rahman, Hammouda & Maass 2026: "CAMOS: Coupled Oscillatory State-Space Model for Multimodal Clinical Time-Series"
Citation: Maxx Richard Rahman, Mostafa Hammouda, Wolfgang Maass. "CAMOS: Coupled Oscillatory State-Space Model for Multimodal Clinical Time-Series." arXiv:2609.39484, Sep 2026. Link: https://arxiv.org/abs/2609.39484
Read: arXiv v1 HTML, §4.2–4.4 (coupled oscillators, Gershgorin budget, availability gating, Thm. 5, Prop. 6, Thm. 7), §6 results and ablations.
Topic: 7, differentiable operations from physics turned into layers (coupled oscillator SSM)

## Idea in plain words
Each input modality gets its own bank of second-order oscillators (as in LinOSS), and the banks are coupled through springs inside the differential equation. The springs between two modalities are switched on only when both modalities are observed at that step ("availability gate"), so a missing modality is cut out of the dynamics entirely and just keeps ringing on its own. Stability for every one of the 2^M on/off patterns is guaranteed by a "Gershgorin budget": each oscillator's own stiffness must exceed the sum of its couplings. The authors prove that any ordinary linear SSM fed masked/zero-filled inputs can only represent missingness additively, so it cannot encode "these two were present together", whereas the gated coupling can.

## Core equations
Per modality $k$ (bank of $d$ oscillators):
$$ z_k' = -A_k y_k + \sum_{j\ne k} C_{kj}\, y_j + B_k \tilde u_k,\qquad y_k' = z_k \quad\Rightarrow\quad y'' = -P\,y + B\tilde u,\; P = A - C $$
- $y_k,z_k\in\mathbb{R}^d$ position/velocity; $A_k=\mathrm{diag}(\alpha_{k,r})$ stiffness; $C_{kj}=\mathrm{diag}(c_{kj,r})$ cross-modal coupling (channel $r$ of modality $k$ couples only to channel $r$ of modality $j$); $\tilde u_k$ encoded input of modality $k$.

Budgeted, symmetric parameterization (no projection step):
$$ \alpha_{k,r}=\mathrm{softplus}(\hat\alpha_{k,r}),\quad \sigma_{k,r}=\sum_{l\ne k}|\hat c_{kl,r}|,\quad c_{kj,r}=\frac{(1-\epsilon)\min\{\alpha_{k,r},\alpha_{j,r}\}}{\max\{\sigma_{k,r},\sigma_{j,r},\delta\}}\,\hat c_{kj,r} $$
guaranteeing $\sum_{j\ne k}|c_{kj,r}|\le(1-\epsilon)\alpha_{k,r}$, hence $\mu I\preceq P(a)\preceq L_P I$ for every availability pattern $a$ (Lemma 2), $\mu=\epsilon\alpha_{\min}$.

Availability gating (both stiffness and forcing), with $a^n\in\{0,1\}^M$:
$$ P_n = A - D_{a^n} C D_{a^n},\qquad f^n = \sum_k a_k^n\, \iota_k B_k \tilde u_k^n $$
so the coupling between $k$ and $j$ is multiplied by $a_k^n a_j^n$.

Implicit (backward-Euler) step on irregular gaps $\Delta t_n$:
$$ x^n = \mathcal{T}_n x^{n-1} + \mathcal{T}_n F_n,\quad \mathcal{T}_n=\begin{pmatrix} S_n & -\Delta t_n P_n S_n\\ \Delta t_n S_n & S_n\end{pmatrix},\quad S_n=(I+\Delta t_n^2 P_n)^{-1},\; F_n=(\Delta t_n f^n, 0) $$
Eigenvalue moduli $(1+\Delta t_n^2\nu_i)^{-1/2}<1$ for every gap and pattern (Prop. 6). Energy $E_n=\tfrac12(\|z^n\|^2 + y^{n\top}P_n y^n)$ (no input) obeys $E_N \le E_0\exp(2\gamma V_N/\mu)$, $V_N$ = number of availability switches, $\gamma$ = coupling norm (Thm. 7): growth is charged only to modality on/off transitions, never to sequence length; energy is non-increasing while the pattern is constant.

## What it can do that earlier methods could not
- Thm. 5: in S4, S5, LRU, LinOSS, D-LinOSS with masked inputs, the output is degree-one multilinear in availability indicators, so joint presence/absence interactions must be rebuilt by the readout. CAMOS represents them in the recurrence (closed-form $[S_n]_{12}\propto g\,c$ with $g=a_1a_2$).
- Exact isolation: an unobserved modality has exactly zero influence on the others and evolves under its own stiffness.
- Stability uniform in the gap length; the symplectic IMEX scheme of LinOSS would diverge once $\Delta t^2\nu>4$.
- ADNI (4 modalities, half the PET/CSF missing): 3-year landmark AUPRC 0.8687 vs 0.7689 (DrFuse) and 0.7389 (LinOSS-IMEX); zero-shot to OASIS-3 AUPRC 0.7894 vs 0.4185. Ablations: removing coupling raises forecast MAE ~8%; coupling without gating is worse than no coupling; IMEX instead of implicit raises MAE 25–40%.

## Compute at inference
Channel factorization turns the coupled system into $d$ independent $M\times M$ blocks: per step $O(dM^3)$ for the Cholesky solves (with M = 2–4 modalities this is tiny, e.g. d=128, M=3: ~3.5k flops) plus input/output projections. Recurrent, constant memory, no test-time backprop; exact associative scan for training. A dense $C_{kj}$ would cost $O(d^3M^3)$, and low-rank coupling does not survive the scan.

## Relevance here
- Directly matches the project's sensing: face, voice and (later) body streams drop out independently (face turned away, silence, occlusion). Gated coupling lets the internal state learn cross-modal bindings only from co-observed moments and protects the state from garbage during dropouts.
- Rich internal state: a principled way to couple an own-body oscillator bank with a partner-driven bank (two "modalities": self and partner), with coupling that switches on only when the partner is perceived; energy bound gives a guarantee that switching contact on/off cannot blow up the state.
- Caveat: tested on slow clinical visits (years apart), not on 10 Hz audio-visual streams; coupling is restricted to the same channel index across modalities.
