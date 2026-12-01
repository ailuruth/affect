# Dowling, Jeon, Savin & Park 2026: "Memory by Design: Bayesian Layers for Sequence Modeling"
Citation: Matthew Dowling, Hyungju Jeon, Cristina Savin, Il Memming Park. "Memory by Design: Bayesian Layers for Sequence Modeling." Preprint under review. arXiv:2605.31163v5 (29 May 2026, rev. 14 Oct 2026). Link: https://arxiv.org/abs/2605.31163
Read: arXiv v5 PDF (pdftotext): abstract, §1, §2 (Def. 1, Prop. 1, Eqs. 1–15), §3 (Props. 2–3, Def. 2), §4.1–4.3 text. Appendices not read; figure values only where stated in text.
Topic: 1 — new sequence and memory primitives beyond softmax attention

## Idea in plain words
Instead of writing a recurrence and then interpreting it, the authors first write down an explicit probabilistic "design model" of what the memory is (a latent key→value matrix that drifts) and how each token is evidence about it; Bayesian filtering then dictates the update. With a linear-Gaussian design model the exact filter — the Bayesian Layer — carries a memory mean and one shared dense key-space covariance. The covariance bends each write away from directions that are already well supported, so writing a new association with a key that overlaps an old one disturbs the old one less than the plain delta rule does. Resetting the covariance to a scalar times identity at every step gives exactly the delta-rule family (DeltaNet, GDN, KDA); a different design model, in which each token is evidence about a fresh write coefficient, gives exactly the additive family (linear attention, GLA, Mamba-2). So the paper makes the hidden assumptions of each popular layer explicit.

## Core equations
Bayesian Layer design model (Def. 1, Eq. 5): potentials
$$\Psi_t(S_{t-1},S_t;x_t)=\exp\Big[-\frac{\|S_t-A_tS_{t-1}\|_F^2}{2\ell_t^2}-\frac{\|v_t-S_t^\top k_t\|^2}{2r_t^2}\Big]$$
$S_t\in\mathbb{R}^{D\times m}$ latent memory; $k_t\in\mathbb{R}^D$ key, $v_t\in\mathbb{R}^m$ value, $A_t$ transition (diagonal or damped-rotation blocks), $\ell_t$ process noise (memory change), $r_t$ observation noise — all learned functions of $x_t$.

Exact recurrence (Prop. 1, Eqs. 9–13) and readout (Eq. 8):
$$\bar P_t=A_tP_{t-1}A_t^\top+\ell_t^2I,\quad u_t=\bar P_tk_t,\quad \beta_t=(r_t^2+k_t^\top u_t)^{-1}$$
$$M_t=(I-\beta_tu_tk_t^\top)A_tM_{t-1}+\beta_tu_tv_t^\top,\qquad P_t=\bar P_t-\beta_tu_tu_t^\top,\qquad y_t=M_t^\top q_t$$
$M_t$ posterior mean (the memory), $P_t\in\mathbb{R}^{D\times D}$ shared covariance, $u_t$ uncertainty-warped write direction, $q_t$ query; output variance $q_t^\top P_tq_t$ is available.

Covariance reset (Prop. 2, Eq. 16): replacing $\bar P_t$ by $\lambda_tI$ gives the delta rule $M_t=(I-\eta_tk_tk_t^\top)A_tM_{t-1}+\eta_tk_tv_t^\top$, $\eta_t=\lambda_t/(r_t^2+\lambda_t\|k_t\|^2)$.
Latent-input model (Def. 2, Prop. 3, Eqs. 17–18): $\phi_t\sim\mathcal N(0,\lambda_tI)$, $v_t\mid\phi_t\sim\mathcal N(\phi_t,r_t^2I)$, $S_t=A_tS_{t-1}+k_t\phi_t^\top$ ⇒ exact additive update $M_t=A_tM_{t-1}+\omega_tk_tv_t^\top$, $\omega_t=\lambda_t/(\lambda_t+r_t^2)$ (linear attention / GLA / Mamba-2).

Interference geometry (Eq. 15): "confusion" of a write at $k_A$ on readout at $k_B$ is $|k_B^\top\bar P_tk_A|/(k_A^\top\bar P_tk_A)\approx\rho\bar\sigma_B^2/(\rho^2\bar\sigma_B^2+(1-\rho^2)\bar\sigma_\perp^2)$; delta and additive rules have confusion fixed at the key overlap $\rho$.

## What it can do that earlier methods could not
- Keeps well-established associations intact while writing nearby ones: with key overlap ρ=0.98 and 64 distractor writes (beyond training), learned 2-layer recall stays at 65.0% (dense covariance) and 33.9% (diagonal), while delta-rule, linear attention and GLA fall to near zero (§4.1).
- MQAR at length 1,024 (trained ≤256): competitive with MesaNet and RWKV-7 at width 256, higher than them at width 128.
- WikiText-103 (14–17M models): swapping the recurrence of GDN or RWKV-7 for the Bayesian one improves recall of rare repeated token pairs at all distances with competitive perplexity; attention still best.
- Distilling 4 of 24 mixers of a pretrained 340M GDN into Bayesian Layers improves RULER retrieval over a continued-training control, at 2.5–2.7% held-out perplexity cost.
- Conceptual: one framework explaining when an update should be additive (evidence about new writes) versus corrective (evidence about stored associations).

## Compute at inference
Recurrent, constant memory: mean $D\times m$ plus covariance $D\times D$ per head; per token $O(D^2+Dm)$ (covariance predict/condition dominates when $D\ge m$). Diagonal variant $O(D+Dm)$. No backprop at test time.

## Relevance here
- Learning by living over months: the agent will re-encounter similar situations with the same person (highly overlapping keys). Dense covariance is the mechanism that lets repeated, well-supported associations ("when I tease, she laughs") survive new, similar-but-different ones, instead of being overwritten by the delta rule.
- Gives a design method for the project: state the assumed generative model of the partner/relationship first (what drifts, how noisy each cue is), then derive the update — instead of tuning gates. Distinguishes "observation noise" from "the relationship changed" (same split as hejabi-2026-voltic.md).
- At our scale ($D$ = 32–64 keys) the full covariance costs only a few thousand FLOPs per step at 10 Hz, so the exact filter is affordable and the parallel-training approximations are unnecessary.
- Caveat: small-scale evidence; readout ignores the posterior variance (available but unused) — an affective agent could use it.
