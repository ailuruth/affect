# Eldar, Rutledge, Dolan & Niv 2016: mood as one global variable tracking reward momentum, which is worth having when rewards across sources are correlated

Eldar, E., Rutledge, R. B., Dolan, R. J. & Niv, Y. (2016). "Mood as Representation of Momentum." *Trends in Cognitive Sciences* 20(1):15–24. doi:10.1016/j.tics.2015.07.010. PMC4703769.

**What I read (2026-11-29):** the PMC full text through a fetch tool that returns structured notes with short quotes, in one detailed pass covering every section: Why do we have moods; causes; Box 1 (Rutledge model); consequences; the function of mood; Box 2 (learning algorithms); from function to dysfunction; concluding remarks; outstanding questions. An earlier session's direct download had hit a CAPTCHA (new-core-search-7-synthesis.md); the fetch tool got through. **Not read:** Supplementary Note S1, which holds the derivations behind Box 2. So the optimality claim below is the authors' statement, not checked by me. This is a short theory and review piece with no new simulations.

## The argument
- **Premises from data:**
  1. Mood moves with *unexpected* outcomes, not with accumulated wealth (Rutledge et al.; 18,420 smartphone players).
  2. Mood *biases how later outcomes are perceived*: after a $7 wheel-of-fortune win, less emotionally stable participants valued later rewards more, in mood, choice and striatal response (Eldar & Niv 2015; n = 28 per group, 13 per group for fMRI).
- **Why a mood at all:** standard RL learns each state's value independently, which "can be inefficient when rewards across states are correlated." If rainfall raises fruit on all trees, a forager should update all trees from one tree's surprise. Because "skills, resources, status, and mating partners" co-vary, "such interdependencies may be the rule rather than the exception."
- **Box 2, the computation:**
  - Independent states: v^s ← v^s + η(r − v^s).
  - Momentum tracker (= mood): m ← m + η′((r − v^s) − m), a running average of recent prediction errors from *any* state, with its own rate η′.
  - Mood-biased learning: v^s ← v^s + η(f·m + r − v^s). Every state's update is shifted by the shared m, with gain f.
  - In an environment with an underlying common trend, this is the authors' algorithm for tracking it; derivations are in Note S1, which I did not read.
- **Dysfunction from the same loop:** mood biases perception, which produces more surprise of the same sign, which moves mood further. With high f and fast mood relative to learning (η ≪ η′), the loop can oscillate without any external change (bipolar-like). Asymmetric learning from negative surprises gives persistent low mood. Mood "can reflect inference of momentum even when there is none in the environment."

## What it implies for an engine where emotion must emerge
- **This is the clearest normative reason for a *global* valenced state:** one variable shared by all value estimates is the right statistic when outcomes across domains share a common latent cause. Its globality is a *consequence of the environment's correlation structure*, not a design choice. Its persistence is set by η′ relative to the drift of that cause.
- **Translated to a body:** if every domain an agent cares about pays out through **one body** (all outcomes eventually move the same few regulated variables), then the outcomes are correlated by construction, and a single momentum variable over drive-reduction surprises is the learner's best shortcut. That gives a derivation path in which "a few broadcast state variables" follow from "a few regulated body variables". The broadcast count equals the number of independent latent trends in the body's fortunes. That is a candidate argument for the search, not a claim of the paper.
- **Training signal:** prediction errors of the agent's own value, pooled across all states. **Structure:** one (or a few) leaky integrators of pooled prediction error, whose output adds to *every* value update and therefore reorganises valuation everywhere. **Data scale:** none needed beyond ordinary RL; the variable is defined, not discovered.
- **Is it a mechanism or an objective?** A mechanism, but a designed one. The variable and its coupling f are written in. "Emergence" would require showing that a learner with free architecture, trained in correlated-reward environments, *develops* such a pooled variable. This paper does not do that, and I found no paper that does (see the hernandez-marcos note for the arXiv search).
- **Copy-route warning:** the same arithmetic predicts that a partner whose behaviour is a common cause of many of the agent's outcomes will drive the agent's mood. That is legitimate under this theory, but it is the route L12 worries about.

## Limits
- Normative proposal; derivations in a supplement I did not read; the human evidence is lab gambles and correlational field data (sports, weather); neural implementation open.

## Relation to repo notes
- mechanism/notes/rutledge-2014-momentary-happiness-rpe.md and mechanism/notes/eldar-niv-2015-mood-instability-feedback.md: the two empirical legs of this argument. The second supplies the f·m bias and the instability.
- mechanism/notes/kuppens-2010-emotional-inertia.md: inertia is η′ in this model's terms.
- emanuel-eldar-2023-emotions-as-computations.md (this folder): the generalisation from one momentum variable to three classes of computation.
- research/dulberg-2023-multiple-selves-modular-homeostasis.md: a contrasting result. When needs are separate, modular (per-need) value learning beats a monolithic one, so globality pays only where outcomes are actually correlated.
