# Elsayed, Lupu, Vasan, Mahmood 2024 (rev. 2026): "Streaming Deep Reinforcement Learning Finally Works"

Citation: Mohamed Elsayed, Elena Sorina Lupu, Gautham Vasan, A. Rupam Mahmood (author list of v3; v1 was Elsayed, Vasan, Mahmood). "Streaming Deep Reinforcement Learning Finally Works." arXiv:2410.14606 (v1 18 Oct 2024, v2 6 Dec 2024; v3 is a substantially revised manuscript, read here). Link: https://arxiv.org/abs/2410.14606
Read: arXiv v3 HTML: §2–6 (stream barrier, Stream-X recipe, non-stationary Ant, physical Ant robot, ESP32 microcontroller), App. B (pseudocode), App. E.5 (on-device details), and the appendix that compares v3 with v2 (ObGD vs StreamingOptimizer). Root paper of the streaming-deep-RL line; included because no note in the repo covers it.
Topic: 3 — Continual learning for one agent living with one person

## Idea in plain words
"Streaming" learning means: take one transition, make one update, throw the transition away (batch size 1, no replay buffer, no target network). Classical RL (TD, Q-learning, actor-critic with eligibility traces) worked this way with linear features, but with deep networks it fails; the paper calls this the "stream barrier" and shows that DQN, SAC and PPO reduced to a one-transition buffer stay near random even with per-task tuning over 30 configurations. Stream-X is a recipe of three additions around a classic eligibility-trace learner: (1) normalise the signals (running mean/variance of each input coordinate; divide reward by the running std of a discounted reward trace), (2) stabilise the representation (LayerNorm before every hidden activation; sparse initialisation, 95 % of weights zero at the start), (3) bound every single update with an optimiser that divides each coordinate of the increment by a decaying running maximum of its magnitude. With one fixed hyperparameter setting per algorithm it reaches performance close to batch methods and adapts to repeated, unsignalled changes.

## Core equations
Base streaming learner (TD-based variants; notation as in paper):
$$\delta_t = R_{t+1} + \gamma \hat v(S_{t+1};\mathbf w) - \hat v(S_t;\mathbf w),\qquad \mathbf z_t=\gamma\lambda\,\mathbf z_{t-1}+\mathbf g_t,\qquad \mathbf u_t=\delta_t\,\mathbf z_t,\qquad \mathbf w\leftarrow\mathbf w+\alpha\,\mathrm{Opt}(\mathbf u_t)$$
- $\delta_t$: TD error; $\mathbf z_t$: eligibility trace (decaying sum of recent gradients $\mathbf g_t=\nabla_{\mathbf w}\hat v$ or $\nabla \hat q$); $\gamma$ discount; $\lambda$ trace decay (credit spreads back $\sim 1/(1-\gamma\lambda)$ steps); $\mathrm{Opt}$ = identity gives the classic algorithms.

Signal normalisation (Eq. 1):
$$\bar O_i=\frac{O_i-\mu_i}{\sqrt{\sigma_i+\varepsilon}},\qquad \bar R=\frac{R}{\sqrt{\sigma_r+\varepsilon}},\qquad U_t=\gamma U_{t-1}+r_t$$
- $\mu_i,\sigma_i$: running mean and variance of input coordinate $i$; $\sigma_r$: running variance of the discounted reward trace $U_t$ (reset at episode boundaries); $\varepsilon$ small constant.

StreamingOptimizer (Eq. 3, v3):
$$\mathbf v_t=\max(\beta\,\mathbf v_{t-1},|\mathbf u_t|),\qquad \mathbf w_{t+1}=\mathbf w_t+\alpha\,\frac{\mathbf u_t}{\mathbf v_t+\varepsilon}$$
- element-wise; $\mathbf v_t$: decaying running max of the raw increment; $\beta\in[0,1)$ retained fraction (0.99995 on the microcontroller). Because $v_{t,i}\ge|u_{t,i}|$, each coordinate moves by at most $\alpha$ per step whatever the size of the TD error.

Earlier (v1/v2) "overshooting-bounded GD" (ObGD), reported in the v3 appendix:
$$\alpha_t=\frac{\alpha}{\max\big(1,\ \alpha\kappa\max(1,|\delta_t|)\,\|\mathbf z_t\|_1\big)}$$
- $\kappa$: overshooting-control parameter. v3 replaces it because the global $\|\mathbf z\|_1$ makes per-parameter steps shrink as $1/d$ in larger nets.

## What it can do that earlier methods could not
- Learns deep RL policies from a single stream with no buffer: on 58 Atari games and 50 continuous-control tasks, DQN/SAC/PPO with a one-transition buffer and classic deep Q-learning / incremental actor-critic stay near random (median normalised score), while Stream-Q and Stream-AC reach levels near the batch methods with one prescribed configuration across tasks (Fig. 1b; exact medians are in the figure, not quoted here).
- Unsignalled non-stationarity: in Ant with floor friction alternating 2.0 / 0.02 every 2 M steps (10 regimes), Stream-AC's return at the end of each regime matched or exceeded the previous visit to the same friction on all 8 revisits, rising by about 850 (high friction) and 1000 (low friction) from first to fifth visit; SAC (1 M replay) collapsed after the first switch and stayed low; PPO did not collapse but did not show this recovery-and-improvement pattern.
- Ran 11 hours on a physical quadruped in a lab whose appearance changed (people, robots, day/night) using frozen DINO features + MLP, improving heading tracking without resets.
- Learned Pong from pixels entirely on an ESP32-S3 (240 MHz, 512 KB SRAM): win rate about 45 % over the first 50 k steps, about 97 % over the last 50 k of 500 k steps; the persistent learning state (weights, trace, optimiser max, normalisation statistics) is about 70 KB for a 4,539-parameter network.

## Compute at inference
- Per step: one forward and one backward pass for a single sample, plus O(P) element-wise work for the trace, the running max and the normaliser (P = parameter count). State: weights + one trace vector + one running-max vector (3P numbers) + per-input mean/variance. Constant memory, recurrent in time, no replay.
- It is learning at test time: backprop on every step. For P around 10^5–10^6 this is far below a millisecond-scale budget on a Mac; the successor paper (Sharifnassab et al. 2026, App. E) estimates that one SAC update costs more than 100× the FLOPs of one streaming (Intentional) AC update, which uses the same streaming setup.

## Relevance here
- Learning by living: this is the cheapest known recipe for an agent that keeps learning value/policy/prediction heads from its one stream with the partner at 10 Hz, no replay store of the partner's data (also a privacy plus), and no task boundaries.
- The three ingredients are portable to any online predictor in the affect core (e.g. a head that predicts the partner's next facial/vocal state): per-coordinate input standardisation, LayerNorm + sparse init, and the bounded per-coordinate step $\alpha\,u/\max(\beta v,|u|)$.
- Caveat: the paper does not claim protection against forgetting of rarely revisited states; it shows fast re-adaptation. For months of life, pair it with a slow memory (sparse memory slots, consolidation) — see the other notes in this sweep.
- Caveat: v1/v2 and v3 differ in the optimiser; cite which one is used.
