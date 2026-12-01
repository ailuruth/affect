# Pae 2026: "Body-Grounded Perspective Formation and Conative Attunement in Artificial Agents"
Citation: Hongju Pae. "Body-Grounded Perspective Formation and Conative Attunement in Artificial Agents." arXiv:2605.16728v1 (16 May 2026). Link: https://arxiv.org/abs/2605.16728 . Base architecture from the same author: "Same World, Differently Given: History-Dependent Perceptual Reorganization in Artificial Agents," arXiv:2604.04637 (Apr 2026), and "Minimal Computational Preconditions for Subjective Perspective in Artificial Agents," arXiv:2602.02902.
Read: 2605.16728 v1 HTML §3–6 in full (Eqs. 1–9); 2604.04637 v1 HTML §3 (the g-update with AlphaNet, Eqs. 4–5) for the inherited parts. 2602.02902 abstract only.
Topic: 6 — interoception, homeostasis, allostasis, neuromodulation, active inference

## Idea in plain words
A small reward-free agent has a fast perceptual code z, a slow "perspective" latent g that carries history across episodes, and now a body: one scalar viability variable u that drifts slowly with where the agent is, which the agent senses only through a saturating readout σ(u). Three additions. (1) Fusion: exteroceptive and interoceptive codes are concatenated and g produces a positive-definite metric over this fused vector; the policy sees quadratic features z(M_g z)ᵀ, so g changes how body and world dimensions interact, not the input itself. (2) A body decoder learns, for every action, how much u would change if that action were repeated for k steps (an action-conditioned "tendency field"). (3) Conation: a detached softmax over those predicted body changes becomes a target distribution, and the policy is pulled toward it by a KL term. The ablations give a double dissociation: without the conative KL the agent learns the body field perfectly but does not act on it (top-right zone occupancy 38% vs 69%); without body→g routing it acts well but a body shock leaves almost no trace in g (PCA displacement 0.04 vs 0.25).

## Core equations
Interoceptive readout and body dynamics (Eqs. 1, 8):
$$\tilde b_t=\sigma(u_t),\qquad u_{t+1}=\rho_{\mathrm{aff}}u_t-c_{\mathrm{met}}-c_{\mathrm{move}}\mathbb{I}_{\mathrm{moved}}+\lambda_{\mathrm{aff}}A(i_t,j_t)$$
$u_t$ latent viability; $\sigma$ logistic; $A(i,j)$ affordance of the current cell (sigmoid ramp from +0.5 top row to −0.5 bottom); $\rho_{\mathrm{aff}}=0.995$, $c_{\mathrm{met}}=0.002$, $c_{\mathrm{move}}=0.001$, $\lambda_{\mathrm{aff}}=0.05$.

Perspective-induced metric over the fused state (Eqs. 2–3):
$$M_g=L_gL_g^\top+\epsilon I,\qquad \phi_g(z_t)=\mathrm{vec}\big[z_t\,(M_gz_t)^\top\big],\qquad s_t=\mathrm{State}\big(z_t,\phi_g(z_t),p_t,g_t\big)$$
$z_t=[z_{\mathrm{obs}};z_{\mathrm{body}}]$ fused exteroceptive+interoceptive code; $L_g$ lower-triangular matrix output by a network from $g_t$; $\epsilon$ jitter; $p_t$ efference copy of the previous action; $s_t$ policy-facing state.

Inherited perspective update (2604.04637, Eqs. 4–5; in 2605.16728 the body-prediction error is an extra GRU input):
$$\alpha_t=\bar\alpha+\tfrac{\Delta\alpha}{2}\tanh\big(\mathrm{AlphaNet}(z_t,p_t,g_{t-1},e_t)\big),\qquad g_t=(1-\alpha_t)g_{t-1}+\alpha_t\,\mathrm{LN}\big(\mathrm{GRU}(z_t\oplus p_t,g_{t-1})\big)$$
$e_t$ prediction-error statistics (one-step error and its short/long EMAs); $\alpha_t\in[0.03,0.30]$ a learned, state-dependent plasticity rate of the slow latent. Across episodes $g\leftarrow0.99\,g$.

Body tendency field and conation (Eqs. 4–7):
$$\hat\eta_t(a)\approx\mathbb{E}\big[u_{t+k}-u_t\mid a^{(k)}\big],\qquad v_t(a)=w_\eta\,\mathrm{sg}[\hat\eta_t(a)]+w_b\,\mathrm{sg}[\hat b_{t+1}(a)]$$
$$q_t(a)=\frac{\exp(v_t(a)/T)}{\sum_{a'}\exp(v_t(a')/T)},\qquad \mathcal{L}_{\mathrm{conative}}=D_{\mathrm{KL}}\big(q_t\,\|\,\pi_\theta(\cdot\mid s_t,\tilde b_t)\big)$$
$a^{(k)}$ = repeat action $a$ for $k$ steps (target computed by the environment, in $u$ coordinates, so it is not flattened by the sigmoid); $\hat b_{t+1}(a)$ predicted next readout; sg stop-gradient; $T$ conative temperature. Total loss $\mathcal{L}=\mathcal{L}_{\mathrm{base}}+\lambda_{\mathrm{body}}\mathcal{L}_{\mathrm{body}}+\lambda_{\mathrm{con}}\mathcal{L}_{\mathrm{conative}}$ (base = one-step observation prediction + reward-free actor term).

## What it can do that earlier methods could not
- Makes "being affected by the body" and "being moved to act by the body" separately switchable and measurable. 30 seeds per cohort: full and no-body→g agents occupy the jointly good zone 69–70% (chance 11%) and the bad zone 2.2%; no-conation agents 38% and 14.6%, although their $\hat\eta$ is equally well calibrated.
- A transient body shock (Δu = −0.08 per step for 20 steps, seen only through σ(u)) leaves a recoverable residue in g after the body has recovered: recovery-phase PCA displacement 0.25 (full) vs 0.04 (no body→g); the same inputs then get a different metric spectrum (p < .001), and displacement correlates with metric change (ρ = 0.76).
- Compared with HRRL (Keramati-Gutkin; Yoshida et al.), the body signal is not turned into a scalar reward; it shapes a geometry over fused states and a policy prior. Compared with Pae's own FiLM version (2604.04637), the metric couples interoceptive and exteroceptive dimensions explicitly.

## Compute at inference
Per step: small MLP encoders, one GRUCell (g ∈ ℝ¹² in the base model), a network producing $L_g$ (d(d+1)/2 entries for fused dimension d), a d×d matrix–vector product and a d² outer-product feature vector, |A| = 5 body-decoder heads. All O(d²) with d ≈ tens; microseconds. Recurrent, constant memory. No test-time backprop (the residue assay runs with frozen weights).

## Relevance here
- Rich internal state: the "action-conditioned body tendency" $\hat\eta(a)$ is a cheap, learnable object — for each candidate act, the predicted drift of an internal variable — that can stay latent or be routed into readiness. For us, $u$ could be any slow internal variable (energy, social need), and $a$ could include conversational acts.
- Learning by living: g is carried across episodes with decay and a learned, error-driven plasticity rate α_t; a body perturbation leaves a lasting change in how the same input is taken up — an operational "mood residue" mechanism.
- Reading the partner through its own body: the metric $M_g$ is a place where a partner-derived interoceptive estimate could be fused with exteroception so that the same face is processed differently under different own-body states.
- Caveats: 15×15 gridworld, scalar body, reward-free actor objective inherited and not specified here; the conation target is computed from environment-supplied counterfactual body change, which a real agent would have to learn from its own experience.
