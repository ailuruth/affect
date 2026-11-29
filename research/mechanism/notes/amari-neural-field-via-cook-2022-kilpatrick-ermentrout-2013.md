# The Amari lateral-inhibition neural field, read through two restatements (Cook et al. 2022; Kilpatrick & Ermentrout 2013)

## Citations and exactly what was read
- **Target, not read:** S. Amari, "Dynamics of pattern formation in lateral-inhibition type neural fields," *Biological Cybernetics* 27:77–87, 1977. The Springer page was not reachable from this session. Two hosts holding review restatements were also refused by the proxy: Coombes 2005 (*Biol. Cybern.*) at core.ac.uk, and Bressloff 2012 (*J. Phys. A* 45:033001) at Imperial's SPIRAL. Neither review has an arXiv version I could find. **Amari's own existence and stability theorems are therefore not reported here.** That includes his conditions, stated through the integrated kernel, for when a localized bump exists and is stable on the line.
- **Read 1:** B. J. Cook, A. D. H. Peterson, W. Woldman, J. R. Terry. "Neural Field Models: A mathematical overview and unifying framework." *Mathematical Neuroscience and Applications* 2:2, 2022 (doi:10.46298/mna.7284; arXiv 2103.10554v4). Read: abstract, overview, §3.1 "Principles of neural field models", §3.2 "Origins of neural field theory" (Wilson–Cowan derivation; Amari equations 3.18–3.21; the Wilson–Cowan ⇔ Amari transformation; Fig. 5 caption). Not read: §2, §3.3 onwards, the unifying framework (§4), applications, discussion.
- **Read 2:** Z. P. Kilpatrick, B. Ermentrout. "Wandering bumps in stochastic neural fields." arXiv 1205.3072v1 (2012; published in *SIAM J. Appl. Dyn. Syst.* 12, 2013). Read in full: §1 and §2.1–2.2 (bump existence and stability). Read for results, with equations only partly legible in the text extraction: §2.3–2.5 (noise-induced wandering, extinction near a saddle-node) and §3 (input-driven pinning, Ornstein–Uhlenbeck position, switching between attractors). Not read: §4 (heterogeneous weights) beyond the abstract and introduction, and the discussion. The paper works on a *ring* with a *cosine* kernel. It notes that it departs from "the method of construction of Amari", which presumes a Heaviside nonlinearity.

## The mathematical object
**The Amari equation (Cook et al. eq. 3.19).** Populations a are layers by cortical depth, each containing excitatory and inhibitory cells. Their signs are folded into the spatial kernels: "close [excitatory] … and long-range [inhibitory]" interactions, i.e. lateral inhibition. The equation is

  µ_a ∂_t u_a(x,t) = −u_a(x,t) + Σ_b ∫_Ω w_ab(x − X) f_b[u_b(X,t)] dX + q_a(x,t),

with
- u_a the mean membrane potential at sheet position x;
- w_ab a homogeneous (translation-invariant) kernel;
- f_b a sigmoid, or its Heaviside limit;
- q_a external input;
- µ_a a population-specific time constant.

The integral form (3.18) has temporal kernel ψ_a(t) = µ_a⁻¹e^{−t/µ_a}Θ(t). Amari takes a *sum of sigmoids*, whereas Wilson–Cowan take a *sigmoid of a sum*. The two coincide under a change of variables only when every population has the same time constant (eqs. 3.20–3.21; Fig. 5).

**The assumptions Cook et al. flag** (each is something the engine would inherit):
- the sheet is a continuous 2-D medium, "functionally two-dimensional";
- connectivity is spatially homogeneous and random, which they call "a significant assumption, as … non-local connectivity … appears to follow fundamentally non-random trends";
- conduction is infinitely fast;
- synaptic rise is instantaneous.

**Bumps (Kilpatrick & Ermentrout §2, ring model).** They study ∂_t u = −u + ∫_{−π}^{π} w(x − y) f(u(y)) dy, with w = cos(x − y).
- A stationary solution is U(x) = A cos x (choosing the even solution).
- With Heaviside f(u) = H(u − θ), self-consistency gives A = √(1+θ) ± √(1−θ) and half-widths a± = cos⁻¹[(√(1+θ) ∓ √(1−θ))/2].
- The wide bump is stable. The narrow bump is unstable and acts as the separatrix between the wide bump and the rest state U = 0, so the field is **bistable** between "on" (a localized bump) and "off".
- The two branches meet in a saddle-node at θ = 1.
- Linear stability reduces to a 2×2 problem. The essential spectrum is λ = −1. Translation symmetry gives a **zero eigenvalue**, which makes the bump marginally stable to shifts: the field is a line attractor of positions.

**Noise, input and heterogeneity** (§2.3–3, read for results):
- *Wandering.* With noise, the bump's position diffuses. Its variance grows linearly in time, with an effective coefficient D(ε) derived asymptotically. Multiplicative noise also changes the mean width.
- *Extinction.* Near the saddle-node, noise extinguishes the bump. The mean time to extinction is fitted, not derived, as b·exp(γ|θ − θ_SN|).
- *Pinning.* A stationary input I(x) = I₀cos(nx) breaks the translation symmetry. "An arbitrarily weak input will pin the bump" (n = 1). The position then becomes an Ornstein–Uhlenbeck process whose variance saturates at D(ε)/2κ, with mean-reversion rate κ given by the odd-perturbation eigenvalue.
- *Switching.* On long time scales, noise can carry the bump across an unstable-bump separatrix to another input peak.
- *Heterogeneity.* Spatially periodic heterogeneity in the weights also pins bumps to a finite set of positions (abstract and introduction).

## What it offers the engine
- **What the state is.** A field u(x, t) over an innate sheet, whose only learned object is a *translation-invariant kernel* w (one function, not a matrix), plus a pointwise nonlinearity and time constants. The parameter count is independent of the number of sites. Richness comes from the number of sites and the geometry. This is the formal sense of "composition and richness from the field's structure rather than parameter count".
- **How emotion could form in it.**
  - Lateral inhibition gives *localized, self-sustaining* activity (bumps) that persists without input: bistable on/off. That is a candidate for an episode outlasting its cause.
  - Wandering under noise gives slow drift of where the state sits.
  - Input pins the state to the input's peak. Inputs are thus *where*-signals that the field's own dynamics elaborate into a shape set by w.
  - Distance from the saddle-node (θ against θ_SN) controls how long an episode survives noise, exponentially. A single innate dial would set lability against persistence.
- **Reading the other.** If the partner's perceived face is projected as an input q onto the face region of the same sheet, the field's own kernel elaborates it, just as it would elaborate the agent's own face afference. A weak input still pins a bump (Kilpatrick & Ermentrout §3), so even attenuated vicarious input selects *which* pattern the field adopts.
- **Learning from little data.** One kernel is shared across the sheet, as in convolution. Whatever is learned about interaction at one site applies everywhere. This holds *only* if the sheet is homogeneous.

## What it cannot do
- **Homogeneity is the whole engine.** The zero eigenvalue, wandering, and the clean existence results all come from translation invariance. A body sheet (face, chest, gut, limbs) is not homogeneous: different afferents, different neighbours, different meanings. Kilpatrick & Ermentrout show that heterogeneity *pins* bumps to discrete sites. So on a real body sheet the attractors would be a finite set of regional patterns fixed by the anatomy. That is close to a discrete set of learned attractors in an RNN, and the continuous-symmetry machinery is lost.
- **One bump is one locus.** Rich, multi-region patterns (Nummenmaa's chest plus limbs plus head) need multi-bump or input-shaped solutions, which these restatements do not cover.
- **The theory is not a learning theory.** Nothing here says how w is learned from data.

## Relation to existing repo notes
- [mordvintsev-2020-neural-cellular-automata.md](../../mordvintsev-2020-neural-cellular-automata.md): NCA is a learned, discrete, nonlinear version of the same object: a local, weight-shared update on a sheet that maintains a set-point pattern. The Amari field is the analysable linear-kernel core of it.
- Line attractors in the repo ([nair-2023-vmhvl-line-attractor.md](../../nair-2023-vmhvl-line-attractor.md), [vinograd-2024-causal-line-attractor.md](../../vinograd-2024-causal-line-attractor.md)): the bump's position manifold is a line attractor that arises from *spatial symmetry* rather than from tuned recurrent weights. This one ties persistence to geometry.
- [kappen-2005-path-integrals-symmetry-breaking.md](../../kappen-2005-path-integrals-symmetry-breaking.md): a different symmetry-breaking mechanism (in control, through noise), with the same moral. Choices appear when a symmetric landscape loses symmetry.
