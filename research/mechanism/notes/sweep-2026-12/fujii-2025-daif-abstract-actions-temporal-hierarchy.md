# Fujii & Murata 2025: "Real-World Robot Control by Deep Active Inference With a Temporally Hierarchical World Model"
Citation: Kentaro Fujii, Shingo Murata. "Real-World Robot Control by Deep Active Inference With a Temporally Hierarchical World Model." arXiv:2512.01924v1 (1 Dec 2025). Link: https://arxiv.org/abs/2512.01924
Read: arXiv v1 HTML §IV (Eqs. 3–11), §V-C computation-time comparison, §VI-B success rates, hyperparameter table.
Topic: 6 — interoception, homeostasis, allostasis, neuromodulation, active inference (amortised / scalable EFE)

## Idea in plain words
Deep active inference is usually too slow because every candidate action sequence must be rolled out step by step through the world model. Here three learned parts fix that. (1) A slow/fast hierarchical RSSM world model (MTRNN cells, categorical latents). (2) An **action model** that compresses a 50-step action sequence into a discrete "abstract action" with a 2-layer residual vector quantiser of 8 codes each — 64 abstract actions in total. (3) An **abstract world model** — an MLP trained on the world model's own imagined rollouts — that jumps directly from the current state and an abstract action to the slow state 50 steps later. Action selection then evaluates EFE for all 64 abstract actions in one batched MLP call, picks the minimum, decodes it into joint commands and executes. On a real arm (ball and lid manipulation) the robot switches between goal-directed and exploratory actions when the situation is uncertain (§VI-C; read only in outline).

## Core equations
Hierarchical world model (Eq. 3; slow s, fast f):
$$d^s_t=f^s_\theta(z^s_{t-1}),\quad s^s_t\sim q^s_\theta(\cdot\mid d^s_t,d^f_{t-1});\qquad d^f_t=f^f_\theta(s^s_t,z^f_{t-1},a_{t-1}),\quad s^f_t\sim q^f_\theta(\cdot\mid d^f_t,o_t)$$
plus priors $p^{s,f}_\theta(\cdot\mid d)$, a decoder $p_\theta(o_t\mid z_t)$ and a net $p_\theta(d^f_t\mid z^s_t)$ so that observations can be predicted from the slow state alone.

Action model (Eqs. 5–6): $A_t=\mathcal E_\phi(a_{t:t+h})$, $\hat A_t=\mathcal Q_\phi(A_t)=\sum_{i=1}^{N_q}c_{i,k}$, $\hat a_{t:t+h}=\mathcal D_\phi(\hat A_t)$, with loss
$$\mathcal L_\phi=\lambda_{\mathrm{MSE}}\|a_{t:t+h}-\hat a_{t:t+h}\|_2^2+\lambda_{\mathrm{commit}}\sum_{i=1}^{N_q}\big\|(A_t-\textstyle\sum_{j<i}\hat A_{t,j})-\mathrm{sg}(c_{i,k})\big\|_2^2$$
$h=50$, $N_q=2$ codebooks of $K=8$ codes (EMA-updated), so $K^{N_q}=64$ abstract actions.

Abstract world model (Eqs. 7–8): $\{\hat d^s_{t+h,n}\}_{n=1}^{K^{N_q}}=\mathcal W_\psi(z_t,\{\hat A_n\})$, trained by MSE against the slow states reached when the decoded sequences are imagined through the full world model.

EFE over abstract actions (Eq. 11):
$$\mathcal G(\tau)\approx-\mathbb E_{q_\theta(o_\tau,z_\tau\mid\hat A)}\big[\log q_\theta(s^f_\tau\mid z^s_\tau,o_\tau)-\log q_\theta(s^f_\tau\mid z^s_\tau)\big]-\mathbb E\big[-\gamma(o_\tau-o_{\mathrm{pref}})^2\big],\qquad q_\theta(z^s_\tau\mid\hat A)\approx q_\theta(s^s_\tau\mid d^s_\tau)\,q_\psi(d^s_\tau\mid\hat A)$$
First term: epistemic value (information gained about the fast state from the predicted observation); second: Gaussian preference around a goal observation with precision $\gamma=1/2\sigma^2$. Monte-Carlo estimates; $\arg\min$ over the 64 codes.

## What it can do that earlier methods could not
- Evaluating all candidate plans takes 2.37 ms vs 71.8 ms for sequential rollout of the same decoded sequences through the world model (the conventional deep-AIF way): ≈30× cheaper, and the cost no longer grows with plan length h.
- Over 70% total success on real ball and lid manipulation (164 trials), above the paper's baseline and ablations except on lid-opening (Table I).

## Compute at inference
Per decision: one batched MLP pass over 64 abstract actions (512 hidden), 64 slow-prior samples, decoder passes for the expected observations and fast-posterior entropies, Monte-Carlo averaged; reported 2.37 ms on GPU for the whole candidate set. One decision per h = 50-step chunk (training data were recorded at 5 Hz); recurrent world model filtering runs every step. Constant memory, no test-time backprop.

## Relevance here
- Rich internal state / 10 Hz budget: "learned discrete abstract acts + a jump model from (state, abstract act) to the slow state h steps ahead" is the cheapest form of EFE planning seen in this sweep. For a companion, abstract acts could be conversational/facial act codes (VQ over behaviour chunks), and the slow state could be the affect/relationship level of the world model.
- Reading the partner through its own body: the jump model is trained on the agent's own imagination, so it can be refit online from the slow states the agent actually reaches.
- Caveats: demonstrations define the action vocabulary (64 codes only); offline training; preferences are goal images; failures came from over-confident world-model predictions.
