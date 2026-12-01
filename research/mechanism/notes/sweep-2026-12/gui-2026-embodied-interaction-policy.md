# Gui et al. 2026: "Embodied Interaction Policy: A Unified Model for Full-Duplex Human–Robot Interaction"
Citation: Youqiang Gui, Yunfei Liu, Lijian Lin, Ye Zhu, Jianan Wang, Cheng Peng, Yu Li. "Embodied Interaction Policy: A Unified Model for Full-Duplex Human-Robot Interaction." arXiv:2611.27327v1, 20 Nov 2026. Link: https://arxiv.org/abs/2611.27327
Read: arXiv v1 HTML, §1, §3.1–3.4 (architecture, two-stage training, playback-synchronised streaming) in full, §4 setup and results prose, App. A.2 (Seamless episode construction).
Topic: 5, generative models of dyadic face-to-face interaction

## Idea in plain words
EIP attaches a trainable motion "expert" (380M parameters, flow matching, in the style of π0) to a **frozen** full-duplex audio interaction model (AIM, based on Qwen2.5-3B). Every 400 ms the interaction model ingests the user's audio and decides "silent" or "respond", and the motion expert produces the next 400 ms of robot motion. The coupling is Mixture-of-Transformers joint attention: in every layer, the motion tokens attend to the interaction model's tokens, under a chunk-causal mask. Motion is therefore driven by the interaction model's evolving internal context, not by its final text or audio. A "vocal token" tells the motion expert whether the robot is speaking and what emotion label the response carries. Two KV caches keep the motion causal with respect to *played* speech: a decoding cache runs ahead to generate the reply, and a committed cache only receives tokens once their audio has actually played. Listening behaviour is learned from Seamless Interaction episodes retargeted to the robot.

## Core equations
Policy step on a shared 400 ms clock:
$$(\hat{\mathbf s}_t,\hat{\mathbf a}_t)=\pi_{\text{EIP}}(\mathbf x_t,\mathbf q_t,\mathbf h_{t-1}),\qquad \mathbf h_t=F_{\text{per}}\big(\mathbf h_{t-1},E_{\text{aud}}(\mathbf x_t)\big),\quad d_t=F_{\text{dec}}(\mathbf h_t)\in\{\langle\text{silent}\rangle,\langle\text{response}\rangle\}$$
$\mathbf x_t$: user audio chunk; $\mathbf q_t$: robot state; $\mathbf h_t$: interaction context (KV state of the frozen model); $\hat{\mathbf s}_t$: 400 ms speech chunk (empty if silent); $\hat{\mathbf a}_t$: 12 frames of 30 Hz motion ($N=20$ joints on the Astribot S1).

Motion expert (flow matching, $K$ Euler steps) over a chunk $[\mathbf Q_t;\mathbf v_t;\mathbf A^\tau_t]$:
$$\mathbf a^{\tau+\delta}_t=\mathbf a^{\tau}_t+\delta\,\mathbf v_\theta\big(\mathbf Z^{(0)}_t,\mathbf h_t\big),\qquad \mathbf Z^{(0)}_t=[\mathbf Q_t;\mathbf v_t;\mathbf A^{\tau}_t]$$
$\mathbf Q_t$: state tokens; $\mathbf A^\tau_t$: noisy action tokens; attention inside a chunk is ordered $\mathbf Q\to\mathbf v\to\mathbf A$; cross-chunk motion attention is masked; motion sees interaction context only up to chunk $t$.

Vocal token:
$$\mathbf v_t=\mathcal E_{\text{spk}}(d_t)+\mathcal E_{\text{emo}}(m_t),\qquad m_t\in\{\text{happy, sad, angry, surprise, normal, urgent}\}\ (\text{none if silent})$$
$m_t$ additionally FiLM-modulates the last four motion blocks (Stage II).

Stage I, per behavioural phase:
$$\mathcal L_r=\mathbb E\Big[\tfrac{1}{|\mathcal M_r|}\textstyle\sum_{t\in\mathcal M_r}\big\|\mathbf v_\theta(\mathbf a^\tau_t,\mathbf q_t,\tau\mid\mathbf h_t,\mathbf v_t)-(\mathbf a_t-\boldsymbol\epsilon_t)\big\|_2^2\Big],\qquad \mathcal L_{\text{I}}=\mathcal L_{\text{spk}}+2\,\mathcal L_{\text{lis}}+\mathcal L_{\text{idle}}$$
$\mathcal L_{\text{lis}}$ uses Seamless Interaction listening episodes (real partner audio, retargeted target motion); speaking and idle use co-speech data.

## What it can do that earlier methods could not
- Cascaded embodied agents (RoboGesture: ASR–LLM–TTS plus a gesture generator; ProAct) are turn-based and react only after the turn ends. EIP moves with the conversation: it reacts to coughs or breaking objects, switches to listening on barge-in, and modulates gestures by response emotion.
- Against a matched cascade (same data, backbone and conditioning, but motion conditioned on response-speech features from a separate encoder): average interaction success 76.7%→91.7% (RoboGesture 18.3%), with emotion-aware motion 55%→95% and the other two scenarios about equal; warm-start latency 1.99 s→1.35 s (RoboGesture 3.78 s); RTF 0.952→0.804 (all measured on an RTX A6000; 20 synthetic speech samples per scenario, success judged by humans).
- Layer-wise joint attention beats broadcasting only the final interaction layer (FGD 61.21) and the cascade (65.39). Joint training of state and emotion instead of two stages gives FGD 90.73. User study: average score 3.11 (vanilla) → 5.22 (Stage I) → 5.98 (Stage II).

## Compute at inference
- Per 400 ms: one step of a frozen 3B interaction model plus $K$ Euler steps of a 36-block, 768-wide motion expert attending to the interaction model's per-layer KV. Deployed on an RTX 5090; RTF 0.804 measured on an RTX A6000. An MPC collision filter and a jerk-limited trajectory generator run at 50 Hz downstream. No test-time backprop.

## Relevance here
- **Reading the partner / coupling to the dialogue process:** "the hidden states of an interaction model are already the right context for motion" is an empirical claim with an ablation behind it (layer-wise > final-layer > cascade). For the project this argues for driving the body from the internal state of whatever model listens, rather than from its output text.
- The **committed vs decoding KV cache** split is a general rule: any process that must stay causal with respect to *what has actually been expressed* (played audio, displayed face) should read only a committed cache. That matters when a slow planner runs ahead of a 10 Hz state.
- Caveats: needs white-box access to the interaction model (not possible with a black-box LLM API; contrast BASE, Yang 2026, in this folder). The emotion is a 6-class label of the robot's own response, not a state; there is no partner face input ("future work").
