# Liu et al. 2026: "Temporally Centered SIGReg Improves LeWorldModel Representations for Robot Policy Learning"
Citation: Chang Liu, Fei Suo, Yanzhou Jin, Zeyu Ping, Yusuke Iwasawa, Yutaka Matsuo, Yaonan Zhu. "Temporally Centered SIGReg Improves LeWorldModel Representations for Robot Policy Learning." arXiv:2607.26924v3 (29 Jul 2026). Link: https://arxiv.org/abs/2607.26924
Read: arXiv v3 HTML, abstract, §3 (Eqs. 2–4, Monte Carlo analysis), §4 (Eq. 5, why it works), §5.2 Tables 1–2. Appendix A not read.
Topic: 4 — world models and latent prediction (anti-collapse objective)

## Idea in plain words
In LeWorldModel the SIGReg term asks every random 1-D projection of the latent to look like N(0,1), so it gives each direction a fixed variance budget of about one. Split each latent into a slow part (its average over a short time window) and a fast part (the deviation from that average). The prediction loss prefers a small fast part, because fast changes are hard to predict, so the slow part takes almost all of the variance budget and the fast part is squeezed. The result is a latent that does not collapse but still loses fine, fast information (the gripper opening, in their robots). The fix is to apply SIGReg only to the fast residuals: the slow part is then free to have any scale, and the residual is forced to keep unit variance in every direction while the prediction loss still pushes it to be predictable.

## Core equations
Temporal decomposition (Eq. 2):
$$\bar z_t=\frac1{|\mathcal{W}_t|}\sum_{s\in\mathcal{W}_t}z_s,\qquad r_t=z_t-\bar z_t$$
$z_t$ latent; $\mathcal{W}_t$ local temporal window (4 frames in their setup); $\bar z_t$ persistent component; $r_t$ centered residual.

Projected view and the competition (Eqs. 3–4), along direction $w$: $x=w^\top z_t=c+\varepsilon$, $c=w^\top\bar z_t$, $\varepsilon=w^\top r_t$; with $\mathrm{Cov}(c,\varepsilon)=0$, $\mathrm{var}(x)=\mathrm{var}(c)+\mathrm{var}(\varepsilon)$, so the Epps–Pulley term (favouring $\mathrm{var}(x)\approx1$) and the prediction term ($\approx\mathrm{var}(\varepsilon)$) jointly push to $\mathrm{var}(c)\approx0.6$, $\mathrm{var}(\varepsilon)\approx0.2$ in their Monte Carlo study ($\mathcal{L}_{\rm Raw}=\mathrm{var}(\varepsilon)+0.09\,\mathcal{L}_{EP}(x)$).

TC-LeWM objective (Eq. 5):
$$\mathcal{L}_{\rm TC}=\mathcal{L}_{\rm pred}+\lambda\,\mathcal{L}_{\rm SIGReg}(\mathcal{R}),\qquad \mathcal{R}=\{r_t\}$$
Anti-collapse is kept: if $z$ is constant within a window, $r_t=0$ and every projection of $\mathcal{R}$ is degenerate, heavily penalised.

## What it can do that earlier methods could not
- Same encoder, predictor and cost as LeWM; only the population SIGReg is applied to changes. On LIBERO, average policy success from frozen-world-model features rises from 63.6% to 83.8% (Goal suite 53.4 → 88.4, 1.66x); single-task LIBERO-Long average 26.1 → 50.1. Beats Diffusion Policy from scratch (72.4) and fine-tuned OpenVLA (76.5) without external pretraining; still below π0.5 (96.9).
- Restores decodability of fast state (robot and gripper dynamics) that raw LeWM suppresses, which is a failure mode no earlier JEPA anti-collapse term addressed: non-collapse with selective variance starvation of fast features.

## Compute at inference
- Training-time change only; inference identical to LeWM. The residual needs a window mean, $O(|\mathcal{W}|d)$ per step, which online is just an exponential moving average of the latent.
- Constant memory; no test-time backprop.

## Relevance here
- Faces and voices carry affect largely in fast deviations (a brief smile, a prosodic rise) riding on slow baselines (identity, lighting, mood). Raw SIGReg would spend the variance budget on the slow part; applying the anti-collapse term to $z_t-\bar z_t$ is a one-line change that protects fast, socially informative dynamics.
- Rich internal state: the split $z=\bar z+r$ is a natural two-timescale state (slow "mood/context" and fast "reaction"), each with its own regulariser; the same trick could be used on the agent's own affective latent (regularise the fast reaction channel, let the slow baseline drift).
- Caveat: the persistent component $\bar z$ is no longer regularised, so its collapse across episodes is not prevented by this term (the paper relies on prediction to keep it informative); in a single long stream, a separate slow-timescale regulariser may be needed.
