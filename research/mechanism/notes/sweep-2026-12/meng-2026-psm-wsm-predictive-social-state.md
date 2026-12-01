# Meng et al. 2026: "PSM-WSM: Predictively Sufficient Multimodal World Social Modeling"
Citation: Chunlei Meng, Zhenyu Yu, Pengbin Feng, Jacqueline J. Pang, Jiabin Luo, Chih-Ting Liao, Zhaolu Kang, Chun Ouyang, Zhongxue Gan. "PSM-WSM: Predictively Sufficient Multimodal World Social Modeling." arXiv:2611.25835v1 (19 Nov 2026). Link: https://arxiv.org/abs/2611.25835 (the HTML title reads "PSM-WM").
Read: arXiv v1 HTML, §3 (Eqs. 1–11), §4.2 setup, Table 1, §4.4 and Table 2 (state-centric metrics). Later sections read by headings only.
Topic: 4 — world models and latent prediction (social interaction)

## Idea in plain words
The paper builds a latent "social state" for multimodal conversations (text, voice, video) whose job is to make the past unnecessary for predicting the near future of the interaction. A belief encoder turns the history into a Gaussian state with uncertainty, regularised toward N(0, I). The state must predict a frozen encoder's representation of the next few turns (a JEPA-style target), and it evolves by a mixture-of-Gaussians transition conditioned on an "interaction event" inferred from the history, so several possible futures are kept rather than averaged. To roll out on its own, it also learns to predict the next event from the state. Beyond accuracy, they measure whether the state really summarises the history: how much prediction improves when the raw history is given in addition to the state.

## Core equations
Predictive-state principle (Eq. 1) and its information form:
$$p(F_{t+1:t+k}\mid H_t,E_t)\approx p(F_{t+1:t+k}\mid S_t,E_t)\quad\Longleftrightarrow\quad I(F_{t+1:t+k};H_t\mid S_t,E_t)\to0$$
$H_t$ multimodal history (language, acoustic, visual); $S_t$ latent state; $E_t$ observable event context; $F$ future trajectory over horizon $k$.

Belief and future-latent prediction (Eqs. 2, 4):
$$q_\phi(S_t\mid H_t)=\mathcal{N}(\mu_t,\sigma_t^2),\quad \mathcal{L}_{\rm belief}=D_{\rm KL}(q_\phi\|\mathcal{N}(0,I)),\qquad \mathcal{L}_{\rm pred}=d\big(g_\theta(S_t,E_t),\,\psi(F_{t+1:t+k})\big)$$
$\psi$ frozen pretrained future encoder; $g_\theta$ predictor.

Event-conditioned stochastic transition (Eq. 5) and dynamics loss (Eq. 6):
$$p_\theta(S_{t+1}\mid S_t,E_t)=\sum_{m=1}^M\pi_m(S_t,E_t)\,\mathcal{N}\big(\mu_m(S_t,E_t),\sigma_m^2(S_t,E_t)\big),\qquad \mathcal{L}_{\rm dyn}=-\log p_\theta(S_{t+1}\mid S_t,E_t)-\lambda_e\log q_\omega(E_t\mid S_t)$$
Rollout: $\hat E_{t+h}\sim q_\omega(E\mid\hat S_{t+h})$, $\hat S_{t+h+1}\sim p_\theta(\cdot\mid\hat S_{t+h},\hat E_{t+h})$.

Total (Eq. 11): $L=L_{\rm belief}+\lambda_1L_{PS}+\lambda_2L_{\rm trans}+\lambda_3L_{\rm event}+\lambda_4L_{\rm roll}$, with $L_{\rm roll}=\sum_{h=1}^H\gamma^{h-1}d(\hat Z_{t+h},Z^F_{t+h})$.

State-centric diagnostics: Predictive Closure Gap (full-history probe minus state-only probe), Residual History Gain RHG (state+history minus state-only), Future Latent Retrieval (Recall@1, MRR).

## What it can do that earlier methods could not
- Small gains on future-interaction prediction (weighted F1): Hi-EF 75.76, IEMOCAP 68.61, MELD 69.97 vs best world-model baseline 74.91 / 68.15 / 69.62 (DreamerV3 74.80 / 68.02 / 69.52; V-JEPA 74.10 / 67.85 / 68.95).
- The useful contribution is the evaluation: on MELD, RHG (how much raw history still helps after the state, W-F1 points) is 2.35 for MISA, 1.74 BYOL, 1.22 RSSM, 0.66 ModularAgent, 0.61 PSM-WM; predictive closure gap on MELD 0.61 vs 0.96 for the best baseline. This directly measures whether a recurrent state is a sufficient summary.
- The paper does not specify precisely what $F$ is on each dataset in the parts I read (labels vs representations); treat numbers with care.

## Compute at inference
Recurrent belief update plus an $M$-component mixture transition per step; cost depends on the multimodal encoders (shared across methods, not specified in what I read). Constant memory in the state. No test-time backprop.

## Relevance here
- Rich internal state: "the state should make the history redundant for predicting the interaction" is a testable definition of a good internal model of the partner; PCG/RHG are cheap probes (train two small heads, with and without raw history) that the project can run on its own state to check it is not leaking work to a history buffer.
- Event-conditioned mixture transitions keep alternative futures (the partner may laugh or withdraw) instead of averaging; relevant to the multimodality of partner responses and to the persistence-barrier problem (averaged predictions collapse to persistence).
- Caveat: offline, label-level conversational datasets; marginal gains; not a dyadic, frame-rate face/voice model.
