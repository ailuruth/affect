# Cai et al. 2026: "ECHO: Dyadic 3D Facial Motion Generation with Asymmetric Deterministic Articulation and Stochastic Reaction"
Citation: Zhuoqiang Cai, Yujie Sun, Chaoyue Niu, Hongyun Yu, Zhiwen Chen, Chengfei Lv, Fan Wu. "ECHO: Dyadic 3D Facial Motion Generation with Asymmetric Deterministic Articulation and Stochastic Reaction." arXiv:2609.05506v1, 29 Aug 2026. Link: https://arxiv.org/abs/2609.05506
Read: arXiv v1 HTML, §1, §3–4 (problem, method, training objectives) in full, §5 setup, main table, state-wise and ablation prose, user study.
Topic: 5, generative models of dyadic face-to-face interaction

## Idea in plain words
When a person speaks, their face is mostly determined by their own speech; when they listen, many different faces are plausible. ECHO splits the generated face into a deterministic "anchor" predicted from full-resolution self audio plus a heavily low-passed version of the partner's audio, and a stochastic residual produced by flow matching that only models what the anchor misses. Noise is injected only early in the flow integration and decays to zero, and the residual is scaled per FLAME group (expression, jaw, neck) with learned gains, constrained so jaw stays most conservative and neck most free. A codebook of real listening "prototypes" is used only during a short fine-tuning stage to pull generated listening windows toward real listener patterns. The benchmark is built from about 120 h of Seamless Interaction with recovered FLAME coefficients.

## Core equations
Anchor from self audio and low-frequency partner context:
$$f^{s}=E_{\text{aud}}(a^{s}),\ f^{o}=E_{\text{aud}}(a^{o}),\ c^{o}=P(f^{o}),\qquad b=\mathrm{AN}_{\theta_A}(f^{s},c^{o})$$
$a^s,a^o$: self and other audio; $E_{\text{aud}}$: shared HuBERT encoder (intermediate layers for the anchor); $P$: non-parametric down-then-up-sampling (low-pass) of the partner features; $b\in\mathbb R^{T\times54}$: anchor trajectory (50 expression, 1 jaw, 3 neck coefficients).

Residual flow (rectified flow in a standardised residual space):
$$x_\tau=(1-\tau)x_0+\tau\,\mathcal Z(y^{s}-b_{\text{ref}}),\qquad \mathcal L_{\text{flow}}=\mathbb E\big\|v_\tau-(\mathcal Z(y^{s}-b_{\text{ref}})-x_0)\big\|_2^2$$
$v_\tau=\mathrm{VF}_{\theta_V}(x_\tau,\tau;f^{s}_d,c^{o}_d,b)$; $x_0\sim\mathcal N(0,I)$; $\mathcal Z$: residual standardisation; $b_{\text{ref}}$: detached anchor; $f_d$: deeper HuBERT features.

Sampling with annealed early noise:
$$x_{\tau+\Delta\tau}=x_\tau+v_\tau\Delta\tau+\eta_0(1-\tau)^{p}\sqrt{\Delta\tau}\,\epsilon_\tau$$
$\eta_0$: initial noise strength (0.8); $p$: decay power (1.2). The paper also mentions a temporal OU coefficient 0.98 on the injected noise.

Fusion with group-wise gains and their ordering prior:
$$\hat y=b+[\alpha_e\hat r^{e},\alpha_j\hat r^{j},\alpha_n\hat r^{n}],\qquad \mathcal L_{\text{ord}}=\max(0,\alpha_j-\alpha_e)+\max(0,\alpha_e-\alpha_n)$$
$\hat r=\mathcal Z^{-1}(x_1)$; learned values after training: $\alpha_{\text{exp}}\approx0.99$, $\alpha_{\text{jaw}}\approx0.64$, $\alpha_{\text{neck}}\approx0.99$.

Training-only prototype regulariser on valid listening windows:
$$\mathcal L_{\text{proto}}=\frac{\sum_k w_k\big\|\mathrm{Enc}_{\text{MM}}(\tilde Y_k)-\mathrm{sg}\big(Q(\mathrm{Enc}_{\text{MM}}(Y_k))\big)\big\|_1}{\sum_k w_k+\epsilon}$$
$Y_k$: ground-truth listening chunk; $\tilde Y_k$: generated chunk; $Q$: frozen VQ codebook (512 codes); $w_k$: activity weight (0 outside valid listening windows).

## What it can do that earlier methods could not
- Deterministic regressors (UniTalker, DualTalk) give zero diversity and collapse to mean listening; fully stochastic ones (DiffPoseTalk) jitter the jaw. ECHO keeps stochasticity only where it belongs.
- Seamless-derived test, audio-only inputs: against the strongest input-matched stochastic baseline ProbTalk3D, FD 7.51→2.80, P-FD 1.61→0.59, SID 2.34→4.06. Real-time factor 0.017 (ProbTalk3D 0.012, DualTalk 0.035).
- State-wise LISTEN metrics: listener-mode distribution mismatch (Mode-JSD) 0.165→0.128; transition mismatch (Trans-JSD) 0.233→0.196.
- Ablations: no anchor gives FD 13.5 (the worst); no partner audio gives FD 3.59; no annealed noise drops SID 4.06→1.79 and *worsens* FD to 5.01. So the early noise helps realism, not only diversity.
- User study (30 people): interaction realism 2.59→3.77 against UniTalker.

## Compute at inference
- HuBERT on two streams, one anchor pass, and 4 RK4 steps of the residual Transformer (16 velocity evaluations) per segment. RTF 0.017 on an RTX 4090, so a few ms per second of audio.
- It is segment-level and offline (the whole dual audio segment is visible). It is not causal and not recurrent. No test-time backprop. Motion Memory is not used at inference.

## Relevance here
- **Rich internal state / expression:** "deterministic anchor + stochastic residual with per-channel gains" is a cheap operation for driving a face from an internal state. Speech-locked channels (jaw) get small residual gain, social channels (neck, brows) get large gain. The gains could become state-dependent (for example arousal scaling $\alpha_n$).
- **Reading the partner:** the partner enters only through a low-passed context $c^o=P(f^o)$; ablation shows it matters. It is a cheap partner channel that is robust to crosstalk.
- The ordering prior $\mathcal L_{\text{ord}}$ is a soft way to encode "which channels may vary freely" without fixing values.
- Caveats: offline segment model; would need a causal anchor and a streaming flow for 10 Hz use. Evaluated only on its own Seamless split. The listening prototypes come from VAD-derived states.
