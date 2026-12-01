# Niu, Chen et al. 2026: "What Test-Time Training Corrects in Latent World Models? A Slow-Fast Approach" (sft-JEPA)
Citation: Shuaicheng Niu, Guohao Chen, Kevin Z. Shen, Yunbei Zhang, Peilin Zhao, Yinan Zhang, Cyril Leung (NTU; UBC; Tulane; SJTU). "What Test-Time Training Corrects in Latent World Models? A Slow-Fast Approach." arXiv:2611.29453, submitted 2026-11-22. Project: sft-JEPA.github.io. Link: https://arxiv.org/abs/2611.29453
Read: arXiv HTML: abstract, §1, §2 (latent world model, MPC planning, AdaJEPA and JEPA-TTT as described here), §3.1 (action-fan probe, eq. 2) and the §3 findings as summarised in §1 and §3.5, §4 (sft-JEPA: windows, fast learner, slow learner), Tables 2–3. Appendix not read.
Topic: 2 — Fast weights and test-time training (learning while running)

## Idea in plain words
A robot plans with a frozen JEPA-style latent world model (predict the next latent from past latents and actions; choose actions whose predicted latent approaches a goal latent). When the world differs from training, it can learn at test time for free, because every executed action reveals the true next latent. This paper asks *what* such learning corrects. It splits the prediction error into a part shared by all candidate actions from a state (an "offset", which simply moves the planner's goal) and an action-dependent part. Within-episode TTT (AdaJEPA) mainly tracks the offset; that shift alone recovers 91% of its gain. Part of the offset is specific to an episode, and carrying it over hurts. The rest recurs, and the action-dependent error can only be learned from many episodes. Hence two learners: a fast one (last predictor block + final LayerNorm), updated after every action chunk and reset at the end of each episode; and a slow one (LoRA on all predictor layers), updated after each episode from a replay buffer of all past episodes and kept for good.

## Core equations
Latent prediction (action-conditioned predictor):
$$\hat z_t=f_\theta\big(z_{t-kL},\dots,z_{t-k};\ a_{t-kL},\dots,a_{t-k}\big)$$
- $z_t$: frozen-encoder latent of frame $t$; $a_t$: action chunk of $k$ steps starting at $t$; $L$: number of context latents.

Error anatomy from an action fan $G$ (9 actions from the same state):
$$e(a)=\hat z(a)-z^+(a),\quad \bar e=\frac{1}{|G|}\sum_{a\in G}e(a),\quad \mathcal{A}=\frac{1}{|G|-1}\sum_{a\in G}\|e(a)-\bar e\|_W^2,\quad \mathcal{C}=\|\bar e\|_W^2-\frac{\mathcal{A}}{|G|}$$
- $z^+(a)$: true next latent after action $a$; $\bar e$: offset (shared error); $\mathcal{C}$, $\mathcal{A}$: offset and action-dependent error energies; $\|\cdot\|_W$: the planner's weighted norm.

Shared training signal for both learners (encoder frozen, latents are fixed targets):
$$\ell(t,L;\theta)=\|\hat z_t-z_t\|^2$$
- Fast learner: after each executed chunk, a fresh Adam optimiser takes a few steps on *dense* windows (every frame of the newest chunk, every context length) plus a few replay windows from earlier chunks. It updates on top of the current LoRA and is reset each episode. Slow learner: LoRA (zero-initialised, Adam state kept); after each episode, the episode's windows go into buffer $\mathcal{D}$ and a few Adam steps are taken on windows drawn uniformly from $\mathcal{D}$. The planner always uses $\theta_0$ + LoRA + fast weights.

## What it can do that earlier methods could not
- Diagnoses what test-time learning fixes. Within-episode learning mainly removes the offset. Reusing the previous episode's shift costs 26 points of planning success relative to fitting it online, and a fast learner that is never reset loses 10–12 points. So persistent single-timescale TTT (JEPA-TTT) and reset-every-episode TTT (AdaJEPA) are each wrong for part of the error.
- Success rates (%), all-shape/condition averages. PushObj (CEM): frozen 39.2, AdaJEPA 65.0, JEPA-TTT 57.7, sft-JEPA 78.1. PointMaze (CEM): 74.2 / 76.0 / 77.2 / 82.8. RoboCasa zero-shot with DINO-WM: 16.7 / 19.3 / 28.2 / 41.7. OGBench with LeWAM under four arm shifts, Puzzle average: 13.7 / 30.5 / 25.5 / 51.2.
- Diversity beats steps: with the same 200 steps, a LoRA trained on 100 episodes has 23% lower error than one trained on a single episode.

## Compute at inference
- Fast learner: a few Adam steps through the last transformer block of the predictor after each executed action chunk (backprop needed, small). Slow learner: a few Adam steps through LoRA on the whole predictor once per episode, plus a growing replay buffer of latent windows (memory grows linearly with experience unless capped).
- The encoder is never updated, so stored latents remain valid targets forever.

## Relevance here
- Learning by living: the clearest 2026 evidence that test-time learning needs (at least) two timescales with *different reset rules*. A fast correction tracks today's context and is discarded at the episode boundary. A slow, replay-trained adapter keeps only what recurs. For the project: within-conversation fast weights (today's mood/energy of the partner, lighting, mic level) reset per encounter; a slow partner adapter consolidated after each encounter from a buffer of all encounters.
- Reading the partner through its own body: the offset/action-dependent split transfers directly. Run the agent's own dynamics model on the partner's signals, and attribute a constant bias (the partner is "shifted" from the self-model today) separately from responses that depend on what the agent does (contingency).
- Keeping the encoder frozen so stored latents stay valid targets is a practical rule for a months-long replay buffer.
- Caveat: robot-control benchmarks with short episodes (≤20 chunks); episode boundaries are given, whereas in a lived stream they would have to be detected (e.g. a new conversation).
