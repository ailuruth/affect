# Balestriero & LeCun 2025: "LeJEPA: Provable and Scalable Self-Supervised Learning Without the Heuristics"
Citation: Randall Balestriero, Yann LeCun. "LeJEPA: Provable and Scalable Self-Supervised Learning Without the Heuristics." arXiv:2511.08544v3 (11 Nov 2025). Link: https://arxiv.org/abs/2511.08544
Read: arXiv v3 HTML, §1, §3 (Lemmas 1–2 statements), §4.1–4.3 (Defs. 2, Thms. 2, 4, 5, the PyTorch listing), §5.1–5.2 (Eqs. 6–9, Thm. 6), §6.1 defaults and §6.3 (Galaxy10). Appendix proofs not read.
Topic: 4 — world models and latent prediction (anti-collapse objective)

## Idea in plain words
A joint-embedding predictive architecture (JEPA) trains an encoder so that the embedding of one view of the data can be predicted from the embedding of another view (another crop, a masked version, the next frame). Prediction alone has a trivial solution: map everything to one constant point ("collapse"). Earlier methods avoided this with a pile of heuristics (teacher network updated by exponential moving average, stop-gradient, whitening, negative samples). LeJEPA argues the embeddings should follow an isotropic standard Gaussian (it proves this minimises worst-case downstream probe error) and enforces that with a cheap statistical test: project the batch of embeddings onto a few random directions and, along each direction, penalise the distance between the empirical characteristic function of the 1-D projections and that of N(0,1). This regulariser (SIGReg) plus a plain squared prediction loss is the whole method, with one trade-off weight.

## Core equations
SIGReg (Def. 2, Eq. 5), averaged over a set of random unit directions $\mathbb{A}=\{a_1,\dots,a_M\}$ resampled every step:
$$\mathrm{SIGReg}_T(\mathbb{A},\{f_\theta(x_n)\}_{n=1}^N)=\frac{1}{|\mathbb{A}|}\sum_{a\in\mathbb{A}}T\big(\{a^\top f_\theta(x_n)\}_{n=1}^N\big)$$
$f_\theta$ encoder; $x_n$ the $N$ samples of a minibatch; $a\in S^{K-1}$ unit direction in the $K$-dim embedding space; $T$ a univariate goodness-of-fit statistic against N(0,1).

Epps–Pulley statistic used for $T$:
$$EP=N\int_{-\infty}^{\infty}\big|\hat\phi_X(t)-\phi(t)\big|^2 w(t)\,dt,\qquad \hat\phi_X(t)=\frac1N\sum_{j=1}^N e^{\,i t X_j},\quad \phi(t)=e^{-t^2/2}$$
$X_j=a^\top f_\theta(x_j)$ projected samples; $w(t)$ Gaussian window ($e^{-t^2/\sigma^2}$, the code uses $e^{-t^2/2}$); integral by trapezoid rule on 17 knots in $[-5,5]$.

Gradient bound (Thm. 4) and minibatch bias (Thm. 6):
$$\Big|\frac{\partial EP}{\partial z_i}\Big|\le\frac{4\sigma^2}{N},\qquad \mathbb{E}[\hat L_N(\theta)]=L(\theta)+\frac1N\int w_s(t)\big(1-|\varphi_P(t)|^2\big)dt$$
$z_i$ one projected sample; bias of the loss and its gradient is $O(1/N)$ (they report it is harmless down to batch 16).

Total loss (Eq. 9), with prediction to the mean of the global views (Eq. 8):
$$\mathcal{L}_{\rm LeJEPA}=\frac{\lambda}{V}\sum_{v=1}^V\mathrm{SIGReg}(\{z_{n,v}\}_{n=1}^B)+\frac{1-\lambda}{B}\sum_{n=1}^B\frac1V\sum_{v'=1}^V\|\mu_n-z_{n,v'}\|_2^2,\qquad \mu_n=\frac1{V_g}\sum_{v=1}^{V_g}z_{n,v}$$
$z_{n,v}$ embedding of view $v$ of sample $n$; $V_g$ global views, $V$ all views; recommended $\lambda=0.05$, $V_g=2$, $V_l=8$. No stop-gradient, no EMA teacher, no predictor network needed in the image setting.

Coverage of directions (Thm. 5, informal): if $p_\theta$ has Sobolev smoothness $\alpha$, matching on $|\mathbb{A}|$ directions bounds the expected mismatch on all directions by $C(K,\alpha)\,|\mathbb{A}|^{-2\alpha/(K-1)}$; resampling directions each step makes even $|\mathbb{A}|=16$ beat a fixed set of thousands.

## What it can do that earlier methods could not
- Removes every anti-collapse heuristic of DINO / I-JEPA / V-JEPA (EMA teacher, stop-gradient, schedulers) and the quadratic-in-batch costs of contrastive and whitening losses; one hyperparameter. Reported stable across 60+ architectures (ResNets, ViTs, ConvNets) up to a 1.8B ViT-g.
- Training loss correlates with downstream linear-probe accuracy, so model selection needs no labels (Fig. 1, §6.2).
- In-domain pretraining on small datasets beats transfer from frontier models: on Galaxy10 (11k images) LeJEPA pretraining beats DINOv2/v3 and I-JEPA transfer in linear probe and fine-tuning (Fig. 12); works even on Flowers102 (1k images). ImageNet-1k ViT-H/14 linear probe 79%.
- Shows VICReg is the special case where $T$ only matches mean and variance (moment test), which admits shortcut solutions; the characteristic-function test does not.

## Compute at inference
- SIGReg is a training-time term only; inference is just the encoder.
- Training cost of SIGReg: $O(N\cdot M\cdot n_t)$ per step for batch $N$, $M$ directions, $n_t=17$ knots, plus one $N\times K$ by $K\times M$ matmul; linear in batch and in dimension, memory linear. For a 10 Hz agent with $K=256$, $M=256$, $N=64$ this is about 4M multiply-adds plus 0.3M complex exponentials per update, negligible next to any encoder.
- Needs a batch of samples to estimate a distribution: online use requires a buffer of recent embeddings (or the out-of-batch estimators of 2610.20158, screened). No backprop needed at test time.

## Relevance here
- Learning by living: a single scalar-weighted, heuristic-free anti-collapse term is the most plausible way to keep training the agent's perceptual/state encoder online on one person's stream without an EMA teacher drifting with it. Caveat: SIGReg is a population statistic, so online training needs a replay window of embeddings spanning varied moments (one person, one room means low diversity; LeWM reports SIGReg weakens on low-diversity data).
- Rich internal state: the isotropic-Gaussian target fixes the scale and geometry of the latent, which makes distances and surprise (prediction error) comparable across dimensions and over months; useful if the affective state is read out of, or lives in, a SIGReg-shaped space.
- The characteristic-function test is a generic, bounded-gradient way to impose any target marginal on a latent (any $\phi$ with closed form), e.g. a non-isotropic prior for affect dimensions; see das-chaudhari (2611.31216, screened) for why exact isotropy is too strict.
