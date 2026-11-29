# Bramburger, Brunton & Kutz 2021: Deep learning of conjugate mappings

Bramburger, J. J., Brunton, S. L. & Kutz, J. N. "Deep Learning of Conjugate Mappings." *Physica D* 427:133008 (2021). arXiv:2104.01874v2 (13 Jul 2021). https://arxiv.org/abs/2104.01874

**What I read (2026-11-29):** from the arXiv v2 PDF as extracted text, §1 (introduction), §2.1–2.2 (Poincaré maps, conjugacies), §3 (architecture and the five losses) and the conclusion. Skimmed only: the Rössler, Lorenz, Kuramoto–Sivashinsky and Mackey–Glass sections. Results numbers from those sections are not reported here.

## The exact object

**Conjugacy.** Maps f: X → X (a Poincaré map of the data) and g: Y → Y (a *chosen simple* map, e.g., a low-degree polynomial or logistic-type map) are conjugate if a homeomorphism h exists with g ∘ h = h ∘ f, i.e., f = h⁻¹ ∘ g ∘ h.

**Network.** An autoencoder, with h as encoder and h⁻¹ as decoder, plus a sparse polynomial library for g, all learned together. The losses:
1. **conjugacy/invertibility:** ‖x_n − h⁻¹(h(x_n))‖;
2. **prediction:** ‖x_{n+s} − h⁻¹(g^s(h(x_n)))‖ over several steps;
3. **latent mapping:** ‖h(x_{n+1}) − g(h(x_n))‖, over s steps;
4. elastic-net regularisation;
5. **attractor stretching:** forces the image of h to span [0, 1]^d. Without it, "If the image of h is very small then Loss 3 will also be small, even if the latent mapping g is inaccurate". It also "works to make the choice of g unique by fixing the extremal values", because any linear rescaling of the latent gives another conjugate g.

## Key results (as read)

- It recovers a quadratic (logistic-type) conjugate for the Rössler Poincaré section, a Hénon-type map for Lorenz, and simple quadratic maps for Kuramoto–Sivashinsky and Mackey–Glass sections.
- It uses the conjugate to locate unstable periodic orbits and seed shooting methods.
- The headline is that "the enforcement of topological conjugacies is the critical neural network regularization". Numerical errors in the example sections were not recorded.

## What it offers the engine

- **The one-sided version of the hypothesis.** One system is data (the partner), and the other is a dynamics family the engine owns (its own body model). Learning h so that h(x_{n+1}) ≈ g_self(h(x_n)) uses partner data only, with g_self fixed. This is the most data-economical form: no partner operator needs to be estimated.
- **The trivial-solution warning, explicit.** Shrinking the image of h makes the latent-mapping loss small for free. The engine's analogue: mapping all of the partner onto the agent's own resting state is an exact conjugacy onto a fixed point. It must be excluded by a coverage constraint, which here is "stretching".
- **Scale non-uniqueness, explicit.** Linear rescalings of the latent give equally good conjugates, so a normalisation is needed to make the solution unique. This is the same per-mode gain freedom as in Bollt et al. Theorem 3.

## What it cannot do

- It needs one long trajectory on a chaotic attractor and a well-sampled Poincaré section. That means abundant data, not a few hours of a partner.
- **Target maps are hand-chosen simple families.** Matching to the agent's own learned, high-dimensional body dynamics is a different and harder problem.
- **Exact conjugacy only.** No noise, inputs or semiconjugacy.

## Relation to repo notes

- `bollt-2018-matching-dynamical-systems-koopman.md`: same goal, with an explicit construction in place of a learned one.
- `lusch-2018-deep-koopman.md`: same group and the same autoencoder idea, with g linear (Koopman) instead of a sparse nonlinear map.

## Verdict

**Background.** It contributes two engineering facts any intertwiner learner in the engine must respect: a coverage constraint against the collapse onto an invariant set, and a normalisation for the free rescalings.
