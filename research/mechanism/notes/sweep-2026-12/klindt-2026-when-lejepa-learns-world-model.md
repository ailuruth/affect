# Klindt, LeCun & Balestriero 2026: "When Does LeJEPA Learn a World Model?"
Citation: David Klindt, Yann LeCun, Randall Balestriero. "When Does LeJEPA Learn a World Model?" arXiv:2605.26379v2 (25 May 2026). Link: https://arxiv.org/abs/2605.26379
Read: arXiv v2 HTML, §3 (world and learner), §4 (spectral analysis), §5 (Thms. 1–4 with proof sketches), §6.2–6.5 (latent-distribution sweep, pixel RL trajectories, bound check, planning, unknown dimension). Appendix proofs (Lean-verified) not read.
Topic: 4 — world models and latent prediction (theory of collapse prevention / identifiability)

## Idea in plain words
The paper asks when an encoder trained with LeJEPA (make two related views' embeddings close, while forcing the embeddings to be standard Gaussian) actually recovers the true hidden variables of the world, up to a rotation. They model the world as independent hidden variables that drift from one view to the next with additive noise (two video frames, two time steps). If the hidden variables are Gaussian and the drift is linear (an Ornstein–Uhlenbeck process), then any nonlinear distortion in the encoder lowers the correlation between consecutive embeddings, so the best solution is exactly a rotation of the true latents, and the learned latent dynamics is the true OU transition. Conversely, among all such additive-noise worlds, only the Gaussian gives this linear recovery; for other distributions you get recovery only up to a monotone warp. They also show approximate versions and that linear-orthogonal recovery makes latent planning exactly as good as planning in the true state.

## Core equations
Gaussian world (Eq. 1): Ornstein–Uhlenbeck transition between views
$$z'=\rho z+\sqrt{1-\rho^2}\,\eta,\qquad z,\eta\sim\mathcal{N}(0,I_N),\ \eta\perp z$$
$z\in\mathbb{R}^N$ true latents; $z'$ the next view; $\rho\in(0,1)$ view correlation (persistence).

Learner (Eqs. 2–3): $h=f\circ g$ ($g$ unknown renderer, $f$ encoder)
$$\min_h\ \mathbb{E}\|h(z')-h(z)\|^2\ \ \text{s.t.}\ \ h(z)\sim\mathcal{N}(0,I_N)\quad\Longleftrightarrow\quad \mathcal{L}(h)=2N-2\sum_i\mathbb{E}[h_i(z')h_i(z)]$$

Spectral bound (Eq. 4, Hermite expansion, Mehler's formula):
$$\mathbb{E}[h_i(z')h_i(z)]=w_1\rho+w_2\rho^2+w_3\rho^3+\dots\le\rho$$
$w_d$ fraction of $h_i$'s variance in degree-$d$ Hermite polynomials; equality iff $h_i$ is linear.

Theorem 1: $\mathcal{L}(h)\ge 2(1-\rho)N$, equality iff $h(z)=Qz$, $Q\in O(N)$; then $h(z')\mid h(z)\sim\mathcal{N}(\rho\,h(z),(1-\rho^2)I_N)$.
Theorem 2: if every whitened minimiser is linear, $z$ must be Gaussian (an affine eigenfunction of the transition operator forces a linear score $(\log p)'$).
Theorem 3 (approximate): with alignment slack $\delta$ and whitening error $\|\mathrm{Cov}(h)-I\|_F\le\varepsilon$,
$$\min_{Q\in O(N)}\mathbb{E}\|h(z)-Qz\|^2\le D+(\varepsilon+D)^2,\qquad D=\frac{\delta}{2\rho(1-\rho)}$$
Theorem 4: with $h=Qz$ and rotation-invariant costs, optimal plan and value in the learned latent equal those in the true latent.

## What it can do that earlier methods could not
- Turns the empirical LeJEPA recipe into a guarantee: alignment + Gaussianity = linear identifiability, with the learned transition equal to the true OU dynamics. Earlier identifiability results for contrastive learning (InfoNCE) and nonlinear ICA used different assumptions; here the regulariser's Gaussian target is shown to be the unique choice that makes the recovered latent linear.
- Practical diagnostics: training loss predicts identifiability (bound verified across runs, Fig. 4a); the true latent dimension can be read from the participation ratio $(\sum\lambda_i)^2/\sum\lambda_i^2$ of the embedding covariance.
- Limits reported honestly: on DMC Reacher pixel trajectories from RL episodes (non-Gaussian, anisotropic persistence, angle wrapping) total linear $R^2$ never exceeds 0.5, versus 0.95 when the same renderer is fed OU-sampled states.

## Compute at inference
Theory paper; inference is an encoder pass. The diagnostic (participation ratio) needs the covariance of a window of embeddings, $O(Kd^2)$ once.

## Relevance here
- Rich internal state: the model world in this theory is exactly the project's default affect dynamics (OU, mean-reverting with persistence $\rho$). If the partner's hidden affective variables behave like an OU process, an encoder trained with alignment between consecutive moments plus SIGReg would recover them up to rotation, and the learned predictor is $\hat z'=\rho z$ (persistence). This connects to the repo's persistence-baseline finding (arxiv-sweep "Persistence Barrier" 2611.05896): under this theory, copying the last state times $\rho$ is the optimal predictor, not a failure.
- Reading the partner through its own body: if the agent's own state and the partner's are both OU in a shared SIGReg space, linear maps (rotations) relate them, which is the cheapest possible "simulate the other with my own dynamics".
- Caveat: real face/voice dynamics are not Gaussian (bursts, turn-taking switches), so expect only monotone-warp identifiability; Theorem 2 says this is unavoidable, not a training failure. DSReg (2610.09457, screened) extends to recovering individual latents up to permutation.
