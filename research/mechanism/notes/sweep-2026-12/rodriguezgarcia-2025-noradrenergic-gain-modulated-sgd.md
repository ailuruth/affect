# Rodriguez-Garcia et al. 2025: "Dynamic gain neuromodulation attenuates stability gaps during continual joint training"
Citation: Alejandro Rodriguez-Garcia, Anindya Ghosh, Srikanth Ramaswamy. "Dynamic gain neuromodulation attenuates stability gaps during continual joint training." arXiv:2507.14056 (v1 18 Jul 2025; latest HTML version read). Link: https://arxiv.org/abs/2507.14056
Read: arXiv HTML §2.1–2.4.1 (Eqs. 1–15, Lemmas 1–2, Corollary 1, Algorithm 1). Benchmarks in §2.5–2.8 and Methods skimmed.
Topic: 6 — interoception, homeostasis, allostasis, neuromodulation, active inference (noradrenaline-like global gain in deep nets)

## Idea in plain words
Each neuron's effective weights are its ordinary weights times a gain g. The gain sits at a tonic baseline and gets a phasic boost whenever the network's output becomes uncertain (high entropy of its softmax), then decays back. Writing gw = g₀w + (g − g₀)w shows that a gain burst automatically creates a "fast weight" component that vanishes as the gain decays, on top of the slow weights — a two-timescale learner with no extra parameters. Because the gradient on w is scaled by g, a burst also enlarges the effective step (α g²) exactly when the data have just changed, while in effective-weight coordinates the curvature is divided by g² (the loss looks flatter). In continual "joint training" (all old data kept, so the only loss is the transient stability gap) the noradrenergic gain-modulated SGD (NGM-SGD) has much smaller transient drops on old tasks at task switches than momentum SGD or Adam.

## Core equations
Gain-scaled effective weight and its fast/slow split (Eqs. 1–2):
$$W^{\mathrm{eff}}_{ij}(t)=g_i(t)\,w_{ij}(t)=\underbrace{g_{0,i}\,w_{ij}(t)}_{\text{slow}}+\underbrace{[g_i(t)-g_{0,i}]\,w_{ij}(t)}_{\text{fast}}$$

Dynamics (Eqs. 3–4, with the uncertainty drive of Eq. 15; Algorithm 1 uses one scalar g):
$$w\leftarrow w-\alpha\nabla_w\mathcal L,\qquad g\leftarrow\gamma g+(1-\gamma)g_0+\eta\,H,\qquad H=-\frac1B\sum_{j=1}^B\sum_l\pi_{j,l}\log\pi_{j,l}$$
$\alpha$ learning rate; $\gamma<1$ gain decay; $g_0\ge1$ tonic gain; $\eta$ phasic strength; $\pi_{j,l}$ softmax output of sample $j$, class $l$; $H$ mean predictive entropy (the "unexpected uncertainty" signal). In the toy version $H$ is replaced by $|\partial_gL|$.

Geometry (Eqs. 9–14, isotropic $G=gI$):
$$\nabla_w\tilde L=g\,\nabla_{W_{\mathrm{eff}}}L,\qquad \Delta W_{\mathrm{eff}}=-\alpha g^2\nabla_{W_{\mathrm{eff}}}L,\qquad H_w=g^2H_{\mathrm{eff}},\qquad \lambda_{\mathrm{eff},i}=\lambda_{w,i}/g^2$$

## What it can do that earlier methods could not
- Gives a two-timescale (fast/slow weight) learner from a single scalar per layer/neuron driven by the model's own uncertainty, with no task-boundary signal and no extra weight copy (contrast: Hinton–Plaut fast weights, Benna–Fusi [repo: benna-fusi-2016-synaptic-consolidation.md], NeuMoSync's EMA copy).
- On Split MNIST joint training the first task switch produces large transient old-task losses for momentum-SGD and Adam but only a small one for NGM-SGD, with lower post-switch effective curvature (Fig. 3); similar reductions of stability gaps are reported on further online task-agnostic benchmarks (§2.5–2.6, skimmed). The stability gap itself is noted in [repo: de-lange-2023-stability-gap.md].

## Compute at inference
One entropy and one scalar recurrence per step; forward pass unchanged except multiplication by g. Effectively zero overhead. Constant memory. It is an optimiser-side mechanism: it matters during online training, which is exactly the single-stream setting.

## Relevance here
- Learning by living: an "arousal = transient gain = transient plasticity" operation that is almost free: when the agent's prediction of the partner suddenly becomes uncertain, raise gain (and with it the effective learning rate), then let it decay. It protects old knowledge better than Adam/momentum at the moment of change.
- Rich internal state: the gain g is a natural, interpretable affect-like variable (noradrenergic arousal) that both changes the forward computation (sharper units) and learning; it could be shared between the face/voice encoder and the partner model.
- Caveats: classification benchmarks with entropy as the surprise signal; for regression/world models a surprise measure (prediction error or posterior entropy) must be substituted; joint-training setting isolates the stability gap and says nothing about forgetting without replay.
