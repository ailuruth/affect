# Zhang et al. 2026: "Frozen in a Frame: The Velocity Blind Spot in JEPA World Models"
Citation: Tinghe Zhang, Chunyu Liu, Yu Leon Liu, Zerui Zhao, Jiaheng Chen, Yucheng Xiao, Jiaxing Li, Yunlong Wang, Alex Lamb. "Frozen in a Frame: The Velocity Blind Spot in JEPA World Models." arXiv:2610.04585v1 (3 Oct 2026). Link: https://arxiv.org/abs/2610.04585
Read: arXiv v1 HTML, abstract, §3–6 (Proposition 1, Corollaries 1–2, TI-JEPA design, RateIdent protocols), §7.5 (comparison with a recurrent RSSM-style aggregator). Remaining experiment tables and appendices skimmed only via abstract numbers.
Topic: 4 — world models and latent prediction

## Idea in plain words
Next-frame JEPA world models (LeWM and relatives) encode one frame into one embedding and train the predictor to hit the next single-frame embedding. A single still frame shows where things are but not how fast they move, so no encoder of a single frame can carry velocity, however powerful. Then the best possible predictor averages over all velocities consistent with the current pose: two states with the same pose and opposite velocity get the same prediction, and a goal image cannot say "arrive and stop". The fix (TI-JEPA) splits the latent into a pose code from the current frame and a motion code computed from finite differences of pose codes over a short window, and makes the predictor output both. The motion head has no bias, so a frozen input gives exactly zero motion code.

## Core equations
Proposition 1 (data-processing argument): with instantaneous rendering $o_t=g(q_t)$ and single-frame encoder $z_t=E(o_t)$,
$$z_t=h(q_t)\ \text{a.s.},\ h=E\circ g\ \Rightarrow\ z_t\perp\dot q_t\mid q_t$$
$q_t$ configuration (pose); $\dot q_t$ its velocity. Corollary 1: the population-optimal predictor is $\mathrm{pred}^\star(z,a)=\mathbb{E}[z_{t+1}\mid z_t=z,a_t=a]$, averaged over velocity.

TI-JEPA latent and predictor (§5, notation simplified):
$$q_t=E_q(o_t),\qquad v_t=\mathrm{MLP}_{\text{bias-free}}\big(q_t-q_{t-1},\,q_{t-1}-q_{t-2}\big),\qquad (\hat q_{t+1},\hat v_{t+1})=P(q_t,v_t,a_t)$$
window $k=3$; $P$ strictly memoryless (sees only $(q_t,v_t,a_t)$); loss on both $\hat q_{t+1}$ and $\hat v_{t+1}$; SIGReg applied to $q$ only, with a separate soft variance floor on $v$ (SIGReg on the joint latent collapsed to a degenerate fixed point in their ablation).

Three identifiability-restoring constructions (§4): encode a multi-frame window; structured target $z=(q,v)$ with $v$ an explicit finite difference (TI-JEPA); or predict the transition $\Delta z_t$ instead of $z_{t+1}$.

## What it can do that earlier methods could not
- Diagnoses a structural blind spot of every single-frame-target JEPA world model: on official LeWM checkpoints (PushT, Reacher, Cube, TwoRoom) linear velocity probes sit at or below chance while position probes reach $R^2\approx0.95$.
- With the split latent, a stop-at-goal planning task improves strongly: 55% lower final distance on Pendulum, 64% on CartPole (seed-robust, p ≈ 1e−10 and 1e−15), reproduced at official ViT-tiny scale and on real dm_control Reacher images (branch separation ~38x the baseline's).
- Against a same-footprint recurrent (GRU) aggregator, TI-JEPA matches or beats rollout accuracy on two of three environments and keeps pose and motion separately probeable, unlike an RSSM belief state.

## Compute at inference
One encoder pass per frame (pose codes of the previous two frames are cached), a small bias-free MLP on two differences, one predictor pass. Constant memory (a 3-frame cache), recurrent-free, no test-time backprop.

## Relevance here
- Faces, heads and voices are second-order signals: the affective meaning of a smile depends on whether it is rising or fading, of pitch on its slope. A world model of the partner trained on single-frame embeddings will be blind to this and its surprise signal will confuse "same expression, different direction". Use (pose, motion) or predict $\Delta z$.
- Reading the partner through its own body: an explicit motion code in the same units as the pose code is what a body-based simulator would need to compare "how my face would move" with "how theirs moves".
- The bias-free motion head guaranteeing exact zero for stillness is a cheap invariant worth copying for any "change" channel in the internal state.
