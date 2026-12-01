# Liu et al. 2026: "Emotional Preferences as Goal-Priority Regulation"
Citation: Shiqi Liu, Yihua Tan, Hu Fu, Guanyu Qi. "Emotional Preferences as Goal-Priority Regulation." arXiv:2608.27072v1 (27 Aug 2026). Link: https://arxiv.org/abs/2608.27072
Read: arXiv v1 HTML §3 (method, all equations), §4.3–4.7 (Table 3), §5.2–5.3 (Theorem 5.2), App. I.4. Proof appendix E not read.
Topic: 6 — interoception, homeostasis, allostasis, neuromodulation, active inference

## Idea in plain words
The paper makes "emotion" a learned map from the current state to a weight vector over a few named sub-goals. First, a multi-objective RL controller (Envelope Q-learning) is trained to act well for *any* weighting w of its objectives (e.g. achievement vs energy, plus safety in the larger environment); it is then frozen. Second, an outer actor–critic learns a function e_θ(s) that outputs the weighting to use now, trained only on a high-level goal (survive: +1 per step alive). The learned weighting switches with context (low energy → energy priority), changes gradually, and persists over several steps — properties the authors read as an operational "emotional preference". A theorem bounds how far this two-level agent can fall short of the unrestricted optimum: the gap is proportional to how badly the frozen repertoire can represent the optimal action distribution, amplified by the horizon γ/(1−γ).

## Core equations
Inner preference-conditioned controller (Envelope Q-learning, frozen after stage 1):
$$U(s,a,\mathbf w)=\mathbf w^\top\mathbf Q(s,a,\mathbf w),\qquad \pi_{\mathbf Q}(s,\mathbf w)=\arg\max_{a}\ \mathbf w^\top\mathbf Q(s,a,\mathbf w),\qquad \mathbf w\in\Delta^{m-1}$$
$\mathbf Q(s,a,\mathbf w)\in\mathbb R^m$ vector of expected discounted returns of the $m$ sub-objectives $\mathbf r=(r_1,\dots,r_m)$; $\mathbf w$ preference on the simplex.

Outer "emotional preference" generator, trained by DDPG on the high-level goal:
$$\mathbf w_t=\mathbf e_\theta(s_t)=\mathrm{softmax}(g_\theta(s_t)),\qquad a_t=\pi_{\mathbf Q}(s_t,\mathbf w_t)$$
$$y_t=r_G(s_t,a_t)+\gamma_{\mathrm{out}}(1-d_t)\,Q^{\mathrm{out}}_{\bar\psi}\big(s_{t+1},\mathbf e_{\bar\theta}(s_{t+1})\big),\qquad \mathcal L_{\mathrm{critic}}=\mathbb E\big[(Q^{\mathrm{out}}_\psi(s_t,\mathbf w_t)-y_t)^2\big],\qquad \mathcal L_{\mathrm{actor}}=-\mathbb E\big[Q^{\mathrm{out}}_\psi(s_t,\mathbf e_\theta(s_t))\big]$$
$g_\theta$ MLP; $r_G=1$ while alive, 0 at termination; $d_t$ termination flag; bars are soft-updated target networks ($\bar\theta\leftarrow\tau\theta+(1-\tau)\bar\theta$). The outer input is the current state only (no memory).

Optimality-gap bound (Theorem 5.2):
$$\|\boldsymbol\Delta\|_\infty\le\frac{\gamma_{\mathrm{out}}}{1-\gamma_{\mathrm{out}}}\,\|\mathbf P^{\mathrm{phy}}\|_\infty\,\epsilon_{\mathrm{rep}}\,\|\mathbf v^\ast_{\mathrm{all}}\|_\infty,\qquad \epsilon_{\mathrm{rep}}=\sup_s\inf_{p\in\mathcal C_s}\|\Pi^{\mathrm{ideal}}(s,:)-p\|_1$$
$\boldsymbol\Delta=\mathbf v^\ast_{\mathrm{all}}-\mathbf v^\ast_{\mathrm{mix}}$ value gap between the unrestricted optimum and the best preference-regulated policy; $\mathcal C_s$ the set of action distributions at $s$ reachable by mixing the repertoire's policies; $\mathbf P^{\mathrm{phy}}$ transition matrix.

## What it can do that earlier methods could not
- Learns *state-dependent* objective weights from a single scalar goal, where MORL usually fixes w or takes it from the user, and where hand-designed rules (weights from energy level or battery availability) are brittle. Basic environment, 200k episodes: learned preference 14.97 survival steps vs best fixed weight 12.88 and handcrafted 11.81–14.53; it also keeps collecting fruit (1.37) where the direct survival optimiser collects almost none (0.09).
- Gives a formal reason why an "emotion = priority selector over existing skills" architecture can be near-optimal: the gap vanishes as the repertoire covers the optimal policy.
- Caveat the authors report: a policy trained directly on survival survives longer (16.00 vs 14.97 basic; 16.26 advanced) — the preference layer buys interpretable, multi-goal behaviour, not survival per se.

## Compute at inference
One MLP forward for $\mathbf w_t$ plus one forward of the preference-conditioned Q-network over |A| actions: O(network size) per step, microseconds. Stateless in the current version (no recurrence). No test-time learning.

## Relevance here
- Rich internal state: a clean operation for "affect sets priorities among existing competences": a small learned simplex vector (softmax head) that weights named sub-objectives, trained by a slower outer goal. It is close to dynamic-C in Grimbly et al. 2026 but learned rather than hand-written.
- Learning by living: the two-stage split (repertoire first, then priority regulation) suits a companion that cannot afford to relearn skills online; only the low-dimensional w-generator would adapt to the person.
- Caveats: objectives are named and hand-chosen, so this is not emergent affect in the project's sense; 3×3 grids; outer actor sees only the present state, so "temporal persistence" comes from state persistence, not from memory.
