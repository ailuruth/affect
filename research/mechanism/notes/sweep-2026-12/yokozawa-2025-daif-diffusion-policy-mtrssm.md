# Yokozawa et al. 2025: "Deep Active Inference with Diffusion Policy and Multiple Timescale World Model for Real-World Exploration and Navigation"
Citation: Riko Yokozawa, Kentaro Fujii, Yuta Nomura, Shingo Murata. "Deep Active Inference with Diffusion Policy and Multiple Timescale World Model for Real-World Exploration and Navigation." arXiv:2510.23258 (v1 27 Oct 2025; HTML version read is the latest). Link: https://arxiv.org/abs/2510.23258
Read: arXiv HTML §III (Eqs. 1–17), §IV-A–IV-H, results text for baseline comparison and RSSM ablation.
Topic: 6 — interoception, homeostasis, allostasis, neuromodulation, active inference (deep active inference with diffusion policies)

## Idea in plain words
A real TurtleBot navigates by camera to a goal image. A diffusion policy, trained by imitation on teleoperated data, proposes many candidate action sequences; a two-timescale recurrent state-space world model (MTRSSM: a slow and a fast RSSM level built from MTRNN cells) imagines the consequences of each; each candidate is scored by expected free energy — epistemic value (how much an imagined observation would move the fast posterior away from its prior, i.e. how much it would help self-localise) plus extrinsic value (feature distance between imagined frames and the goal image) — and the lowest-EFE sequence is executed. The extrinsic weight is a time-increasing precision, so the robot first explores to localise and then goes to the goal. The diffusion policy acts as a learned prior over plausible plans, and EFE as the posterior reweighting: $P(a\mid o)\propto P_0(a\mid o)\exp[-G(a)]$.

## Core equations
Diffusion policy (Eqs. 6–8): standard DDPM over the action sequence $\mathbf a_t=a_{t-1:t+T_F}$ conditioned on $\mathbf o_t=o_{t-1:t}$,
$$\mathcal L_{\mathrm{DP}}=\mathrm{MSE}\big(\epsilon_k,\epsilon_\theta(\mathbf o_t,\mathbf a_{t,k},k)\big),\qquad \mathbf a_{t,k}=\sqrt{\bar\alpha_k}\mathbf a_{t,0}+\sqrt{1-\bar\alpha_k}\epsilon_k$$

MTRSSM world model (Eqs. 9–13):
$$d^h_t=f^h_\phi(d^h_{t-1},s^h_{t-1};\tau^h),\quad d^l_t=f^l_\phi(z^l_{t-1},s^h_t,a_{t-1};\tau^l),\quad \hat s^{h,l}_t\sim p^{h,l}_\phi(\cdot\mid d^{h,l}_t),\quad s^h_t\sim q^h_\phi(\cdot\mid d^h_t,d^l_t),\ s^l_t\sim q^l_\phi(\cdot\mid d^l_t,o_t)$$
$d$ deterministic, $s$ stochastic states; superscripts h (slow, large time constant $\tau^h$) and l (fast, small $\tau^l$); trained by a two-level β-weighted ELBO (KL at both levels + reconstruction of $o_t$ and of $d^l_t$ from the slow level).

EFE per candidate (Eq. 15) and selection (Eqs. 16–17):
$$\mathcal G_\tau(\mathbf a_t)\approx-\frac{1}{MN}\sum_{i=1}^M\sum_{j=1}^N\Big\{D_{\mathrm{KL}}\big[q^l_\phi(s^l_\tau\mid d^l_\tau,\hat o^{i,j}_\tau)\,\|\,p^l_\phi(s^l_\tau\mid d^l_\tau)\big]-\frac{1}{\sigma_\tau^2}\mathrm{MSE}\big(f(\hat o^{i,j}_\tau),f(o_g)\big)\Big\}$$
$$\mathbf a_t^\ast=\arg\min_{\mathbf a_t}\mathcal G(\mathbf a_t),\qquad P(\mathbf a_t\mid\mathbf o_t)\propto P_0(\mathbf a_t\mid\mathbf o_t)\exp[-\mathcal G(\mathbf a_t)]$$
$M$ slow-state samples × $N$ fast-state samples per step; $\hat o$ decoded imagined observations; $f$ a CNN feature encoder; $o_g$ goal image; $1/\sigma_\tau^2$ time-decaying variance → rising extrinsic precision.

## What it can do that earlier methods could not
- Unifies exploration (self-localisation under perceptual aliasing) and goal-reaching on a real robot without a hand-coded switch. 36 real trials: success 75% vs Only-Extrinsic 53%, FlowNav 50%, NoMaD 8.3%; collisions per trial 0.81 vs 1.00 / 1.31 / 2.86. Replacing MTRSSM by a single-timescale RSSM drops success to 64%.
- Uses a diffusion model as the *prior* over plans and EFE only as a reranker — avoids enumerating action trees (the cost problem of Fountas 2020 [repo: fountas-2020-deep-active-inference-mc.md]).

## Compute at inference
~5 s per decision on an RTX 3090 (authors' figure), dominated by EFE evaluation: (#candidates) × horizon × M × N world-model steps, each with an image decode and a posterior re-inference, plus K reverse-diffusion steps per candidate batch. Recurrent world model, constant memory. No test-time backprop. Far too slow for a 10 Hz loop as published; see Fujii & Murata 2025 for a 30× cheaper variant.

## Relevance here
- Rich internal state: the "learned generative prior over plans × exp(−EFE)" pattern is the clearest current template for adding an affect-shaped preference to an imitation-trained behaviour generator (e.g. a listener-face or utterance proposal model): sample candidates from the learned prior, score them by imagined consequences on the agent's own state and partner model, pick one.
- Learning by living: the time-varying precision $1/\sigma_\tau^2$ is a hand-set schedule; in our setting it would be a state variable (uncertainty about the partner → more epistemic weight).
- Caveats: world model and policy trained offline on 30k teleoperated steps; no online learning; scoring by decoded pixels is expensive.
