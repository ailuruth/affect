# Andrews 2026: "Local Synaptic Rules Can Implement a SIGReg Gradient Without Backpropagation"
Citation: Martin Andrews. "Local Synaptic Rules Can Implement a SIGReg Gradient Without Backpropagation." arXiv:2607.21622v1 (3 Jul 2026). Link: https://arxiv.org/abs/2607.21622
Read: arXiv v1 HTML, §2 (STDP, SIGReg/weak-SIGReg, flashlight homeostasis, Eqs. 1–11), §3 (Eqs. 12–18), §4 (synthetic clustering, MNIST Table 1), §6 discussion (depth, temporal contiguity, STDP−). Appendix verification not read.
Topic: 4 — world models and latent prediction (cheap online anti-collapse)

## Idea in plain words
The paper shows that a temporal-prediction loss plus a covariance-only version of SIGReg can be minimised by purely local learning rules, with no backpropagation. The prediction part ("my activity now should align with my activity one step later") has a gradient that is exactly the potentiation half of spike-timing-dependent plasticity: presynaptic input now times local gain now times postsynaptic activity one step later. The anti-collapse part is implemented by a fixed population of random-projection neurons ("flashlight" neurons, like cerebellar granule cells) that each measure the variance of one random projection of the layer and send back a homeostatic signal proportional to (variance − 1), plus lateral inhibition proportional to their pairwise covariances. Summed, these give the exact gradient of prediction + λ·||Cov(f) − I||². Consecutive moments of a natural stream serve as the positive pairs, so no augmentation or labels are needed.

## Core equations
Layer and local gain (Eq. 1): $h_i=\sigma(\sum_j W_{ij}x_j+b_i)$, $\alpha_i=h_i(1-h_i)$.

Prediction loss with stop-gradient target (Eq. 4) and its gradient = STDP⁺ (Eqs. 2, 5, 13):
$$\mathcal{L}_{\rm pred}=-\mathbb{E}[h_t\cdot \mathrm{sg}(h_{t+1})],\qquad \Delta W^+_{ij}=-\frac{\partial\mathcal{L}_{\rm pred}}{\partial W_{ij}}=\mathbb{E}[\alpha_i(t)\,x_j(t)\,h_i(t{+}1)]$$
$x_j(t)$ presynaptic input; $h_i(t+1)$ postsynaptic propensity one step later (a calcium trace).

Weak SIGReg with fixed random projections $f=hA^\top$, $A\in\mathbb{R}^{M\times C}$ unit rows (Eqs. 6, 9–11):
$$\mathcal{L}_{\rm Weak}=\|\mathrm{Cov}(f)-I\|_F^2=\underbrace{\sum_m(\mathrm{Var}f_m-1)^2}_{\text{var-hom}}+\underbrace{\sum_{m\ne m'}\mathrm{Cov}(f_m,f_{m'})^2}_{\text{lateral}}$$

Retrograde signals to encoder unit $i$ (Eqs. 14–15), with $\hat f=f-\mathbb{E}f$, $V_m=\mathbb{E}\hat f_m^2$, $C_{mm'}=\mathbb{E}\hat f_m\hat f_{m'}$:
$$\frac{\partial\mathcal{L}_{\rm var\text{-}hom}}{\partial h_i^{(n)}}=\frac4N\sum_m(V_m-1)\hat f_m^{(n)}a_{mi},\qquad \frac{\partial\mathcal{L}_{\rm lateral}}{\partial h_i^{(n)}}=\frac4N\sum_m\Big(\sum_{m'\ne m}C_{mm'}\hat f^{(n)}_{m'}\Big)a_{mi}$$

Three-factor rule and combined update (Eqs. 12, 16–17):
$$\Delta W_{ij}\propto\alpha_i\,\delta_i\,x_j,\qquad \Delta W^++\lambda\,\Delta W^{\rm hom}=-\frac{\partial}{\partial W}\big(\mathcal{L}_{\rm pred}+\lambda\mathcal{L}_{\rm Weak}\big)$$
$\delta_i=h_i(t+1)$ for STDP⁺; $\delta_i=-\partial\mathcal{L}_{\rm Weak}/\partial h_i$ for homeostasis (a slow, population-averaged signal).

## What it can do that earlier methods could not
- Gives an exact local-rule implementation of a SIGReg-family objective: no weight transport, no global error, no labels, and no negative pairs or memory bank (collapse is prevented by the homeostatic term, not by contrast). (The paper's §5 compares to prior biologically plausible methods; I did not read that section closely.)
- Results are modest: two-layer [256,128] net on class-contiguous MNIST stream gets 87.3% ± 0.4 linear probe (raw pixels 92.5%); without homeostasis 18.5% (collapse); random order 86.5%, so temporal contiguity adds only 0.8 points over whitening alone. Synthetic task: cluster separation 2.49 with ordered stream vs 0.83 random. Adding STDP⁻ with non-negative weights hurts (59–70%). A third layer costs 2.4–2.9 points (once a layer whitens, the next sees no structure).
- Note: only second moments are matched (weak variant), not full Gaussianity; minibatches were reshuffled before each update so the covariance estimate spans classes.

## Compute at inference
- Forward pass is a plain sigmoid layer; learning is local and can run every step: STDP⁺ costs $O(Cn)$ per step (outer product), homeostasis needs running estimates of $M$ variances and $M^2$ covariances of fixed projections, $O(MC+M^2)$ per step, no stored activations, no backward pass.
- For $C=256$, $M=256$: ~130k multiply-adds per step for the homeostatic signal; trivially 10 Hz on a CPU.

## Relevance here
- Learning by living: the most direct answer found to "a principled anti-collapse objective cheap enough to train online": prediction-of-next-moment as a Hebbian trace and anti-collapse as a homeostatic variance set-point, both running continuously on one stream. The homeostatic term is literally a set-point regulator on representation variance, which fits the project's homeostatic framing of internal state.
- Mechanism hint: the running $V_m$ and $C_{mm'}$ estimates are exponential averages, so the time constant of homeostasis is a free knob (slow homeostasis vs fast prediction), a two-timescale scheme.
- Caveats: shallow nets only (depth hurts), weak-SIGReg is VICReg-like and can admit shortcut solutions that the full characteristic-function test excludes; performance is below raw pixels on MNIST; the gain from temporal contiguity is small. Treat as a proof of possibility, not a ready encoder.
