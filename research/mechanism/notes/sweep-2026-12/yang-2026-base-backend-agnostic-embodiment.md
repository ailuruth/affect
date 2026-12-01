# Yang, Jiang & Liao 2026: "BASE: A Backend-Agnostic Streaming Embodiment Layer for Full-Duplex Conversational Avatars"
Citation: Chenye Yang, Jin Jiang, Shengcai Liao. "BASE: A Backend-Agnostic Streaming Embodiment Layer for Full-Duplex Conversational Avatars." arXiv:2611.30388v1, 23 Nov 2026. Link: https://arxiv.org/abs/2611.30388
Read: arXiv v1 HTML, §1, §3 (embodiment layer, streaming continuation, DAHP) in full, §4.1–4.6 (quality, streaming-gap diagnosis, ablation, backends and latency, customisation, user study), §5 limitations.
Topic: 5, generative models of dyadic face-to-face interaction

## Idea in plain words
Most conversational avatars read the dialogue model's internal tokens or hidden states (MIBURI, EIP, DyaPlex), so they must be retrained whenever the dialogue model changes, and they cannot sit on a cloud voice API. BASE uses only the **speech the dialogue model emits** and the user's microphone. A state manager driven by voice activity switches Idle / Listening / Speaking / Barge-in / Proactive. A pretrained offline 2 s flow-matching gesture model is turned into a streaming one: it is fine-tuned to continue a 40-frame motion prefix by 20 frames, emits 10 frames each step, and blends the other 10 with the next window's prediction. The paper then shows that the remaining streaming quality gap comes from the model conditioning on its *own drifting history*, not from missing future speech. A training trick, Drift-Aware History Perturbation (DAHP), corrupts the ground-truth prefix with drift-like distortions and closes much of that gap in 50 minutes of fine-tuning.

## Core equations
Overlapped look-ahead ensembling across consecutive windows $k-1,k$:
$$\hat x_f=w_f\,x^{(k-1)}_f+(1-w_f)\,x^{(k)}_f,\qquad w_f=0.5\Big(1-\frac{f-f_0}{N}\Big)$$
$f_0$: first emitted frame of window $k$; $N=10$ emitted frames per 0.33 s stride. Initial noise is tied to absolute frame indices, so overlapping predictions differ only through newly arrived audio.

Drift-Aware History Perturbation on the conditioning prefix $x_{1:P}$ ($P=40$):
$$\tilde x_f=x_f+\big(T(x)_f-x_f\big)\cdot\min\Big(1,\frac{P-f}{8}\Big),\qquad f\le P$$
$T$: one of temporal resampling (factor in [1/1.4, 1.4]), mean-centred amplitude scaling ([1/1.3, 1.3]), or 4-frame-smoothed joint noise (std ≤ 0.05), applied with probability 0.75. The perturbation fades to zero over the last 8 prefix frames, and targets stay exact ground truth.

Streaming-gap diagnosis: replace the model's history with ground truth every $r$ seconds (keeping everything else streaming) vs give it 20 s of future speech.

## What it can do that earlier methods could not
- One embodiment layer drives five backends (PersonaPlex, FLM-Audio, MiniCPM-o 4.5, Gemini Live API, a Whisper–Qwen–CosyVoice cascade) without retraining, with role, voice, motion style and avatar set independently.
- BEAT2: streaming BASE FGD 0.342, on par with MIBURI (0.333), which reads Moshi's internal tokens. With speech in advance the same generator reaches 0.251. GestureLSM run in sliding windows reaches 1.504.
- Diagnosis: resetting history to ground truth every 1 s cuts FGD 0.464→0.158, while 20 s of future speech leaves it at 0.477. The gap is exposure bias. DAHP: 0.464→0.342 and transfers to GestureLSM (1.312→1.157). Training on self-rollouts by regression slows motion, and distribution-matching distillation makes it too fast; neither beats DAHP.
- 2AFC user study (17 people): BASE chosen about 80% of the time over MIBURI, offline windows, and BASE without DAHP.

## Compute at inference
- 97 ms median (101 ms p95) per window producing 333 ms of motion (RTF 0.29), 8 Euler steps with CFG 4, 1.9 GB GPU memory; renderer 6.6–12.2 ms per frame. The layer adds about 0.75 s latency on 80 ms-step backends. VAD barge-in cancels the reply 0.28 s after user onset; listening starts 0.15 s after onset. No test-time backprop.

## Relevance here
- **Coupling to a black-box language model:** the project's language side may be a closed API. BASE shows that an embodiment layer reading only emitted audio loses nothing measurable against one reading internal tokens. The same holds for any face/body layer driven by the agent's internal state plus the backend's audio.
- **Learning by living / self-generated history:** the clean experiment "reset my history vs give me more future input" isolates exposure bias. DAHP is a cheap, general fix for any autoregressive state or motion process that conditions on its own past: perturb the conditioning history in training with the specific drifts seen online, and fade the perturbation near the present.
- Caveats: listening behaviour is procedural or external and not conditioned on what the user says; turn-taking is VAD-based; body only; a stance "spring" is still needed for long sessions.
