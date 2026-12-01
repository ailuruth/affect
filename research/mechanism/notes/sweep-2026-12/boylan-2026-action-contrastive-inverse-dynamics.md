# Boylan & Hokamp 2026: "No Gaussian Required: Contrastive Inverse Dynamics for JEPA World Models"
Citation: Jack Boylan, Chris Hokamp. "No Gaussian Required: Contrastive Inverse Dynamics for JEPA World Models." arXiv:2608.17542v1 (19 Aug 2026). Link: https://arxiv.org/abs/2608.17542
Read: arXiv v1 HTML, abstract, §3 (Eqs. 1–5, why Action-NCE opposes collapse, why not inverse regression), §5 (what it does not solve). Result tables read via abstract and §4 headings only.
Topic: 4 — world models and latent prediction (anti-collapse objective)

## Idea in plain words
Instead of forcing the latent to have a prescribed shape (SIGReg's isotropic Gaussian), this paper gets anti-collapse pressure from the agent's own actions. Next to the usual forward predictor (current latent + action → next latent), a small training-only head looks at a pair of consecutive latents and must pick out which action, among all actions in the batch, produced that transition (InfoNCE classification). If the encoder collapsed to a constant, every transition would look identical and the head could do no better than chance, so its loss is stuck at log N; to lower it the encoder must keep whatever information distinguishes the effects of different actions. After training, the head is thrown away; the world model and planner are unchanged.

## Core equations
Forward task (Eq. 1) and inverse query (Eq. 2):
$$\hat z_{t+1}=\mathrm{fwd}_\phi(z_t,a_t),\quad \mathcal{L}_{\rm fwd}=\|\hat z_{t+1}-z_{t+1}\|_2^2,\qquad \hat a_i=\mathrm{inv}_\psi(z_i,z_{i+1})$$

Action-NCE over in-batch actions (Eq. 3) and total loss (Eq. 4):
$$s_{ij}=-\frac{\|\hat a_i-a_j\|_2^2}{\tau d_a},\qquad \mathcal{L}_{\rm NCE}=-\frac1N\sum_{i=1}^N\log\frac{e^{s_{ii}}}{\sum_{j=1}^Ne^{s_{ij}}},\qquad \mathcal{L}=\mathcal{L}_{\rm fwd}+\lambda\mathcal{L}_{\rm NCE}$$
$z_t=\mathrm{enc}_\theta(o_t)$; $a_j$ raw action blocks in the batch (no gradient to the encoder through candidates); $d_a$ action dimension; $\tau=0.1$, $\lambda=0.3$; $N=B(T-1)$ transitions. No SIGReg term.

Collapse barrier (Eq. 5): under a constant encoder every row of the classifier is identical, so with each action correct once,
$$-\frac1N\sum_i\log p_i\ \ge\ \log N$$
Contrast: inverse regression $\|\hat a_t-a_t\|^2$ only gives a variance-of-actions floor under collapse, which failed in 2 of 3 Reacher seeds.

## What it can do that earlier methods could not
- A distribution-free anti-collapse signal that needs no target network, stop-gradient, pretrained encoder, reconstruction, or prescribed latent geometry. Matches SIGReg (LeWM) on average over four standard pixel-control tasks; on the harder multi-object OGBench Visual Scene, 80.0 ± 2.0% success vs 58.0 ± 2.0% for SIGReg (consistent with the Gaussian geometry being a bottleneck there).
- Stated limitation: it only preserves state that separates actions; variables the agent's actions do not visibly affect (e.g. PushT block pose before contact) can be under-represented, where SIGReg's global variance pressure does better.

## Compute at inference
Zero added inference cost (head discarded). Training adds a small MLP and an $N\times N$ distance matrix per batch.

## Relevance here
- The agent's own actions (its speech, facial display, gaze, turn-taking moves) are known exactly. Making the encoder able to tell which of its own acts caused the observed change in the partner is an anti-collapse signal grounded in its own body and in contingency, rather than in a geometric prior. This is close to a computational definition of "what in the partner's face/voice responds to me".
- Combines naturally with SIGReg: Action-NCE covers action-relevant features, SIGReg covers the rest; their separate failure modes are documented here.
- Caveat for dyads: the partner's behaviour is only weakly and delayedly caused by the agent's acts and has its own drives, so in-batch action identification could be near chance for long stretches; the barrier then gives little gradient. Needs testing on interaction data.
