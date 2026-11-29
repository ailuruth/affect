# Zhang, Hoang, Taniguchi & Horii 2026: unsupervised emotion categories from face, voice and simulated interoception, aligned between two agents by a naming game

Zhang, Z., Hoang, N. L., Taniguchi, T. & Horii, T. (2026). "Emergent Communication for Co-constructed Emotion Between Embodied Agents via Collective Predictive Coding." arXiv:2605.09522v1 (10 May 2026), formatted for *IEEE Trans. Cognitive and Developmental Systems*.

**What I read (2026-11-29):** the arXiv PDF, text-extracted, read in full: abstract, introduction, related work, model (PoE-MVAE, Metropolis–Hastings naming game, Inter-GMM+MVAE, Algorithms 1–2, Table I), experimental setting, core-affect generation (Eq. 7, Figs. 3–5, Table III), results (Table II, Figs. 6–7), discussion, limitations, conclusion. Appendix A (VAE architecture) was not in the extracted text.

## Exact setup
- **Data:** RAVDESS speech videos (posed by 24 actors, eight emotion categories). Agent A sees the 12 male actors, agent B the 12 female actors. Per sample: 35 OpenFace action units × 109 frames (3,815 dims), MFCC + Δ + ΔΔ (60 × 345 frames, 20,700 dims), and a 2-D "core affect" trace × 345 frames (690 dims). Each sample is replicated seven times with different core-affect starting points.
- **"Interoception" is simulated:** an Ornstein–Uhlenbeck process dX = θ(μ − X)dt + σdW in valence–arousal space, **whose target mean μ is set from the sample's emotion label** (e.g. Happy (0.9, 0.5), Fearful (−0.8, 0.7), Sad (−0.7, −0.5); Table III gives θ and σ per emotion).
- **Model per agent:** a product-of-experts multimodal VAE (latent z, 9-D) with a Gaussian mixture over z (K = 9 components). Two agents exchange one discrete sign per stimulus; the listener accepts with the Metropolis–Hastings ratio r = min(1, P(z_Li | μ, Λ, w_Sp)/P(z_Li | μ, Λ, w_Li)); accepted signs act as pseudo-labels for the next GMM and decoder update. Controls: no communication (r = 0) and all-acceptance (r = 1). Ten runs per condition.
- **Evaluation** uses the RAVDESS labels: ARI between emergent signs and labels, Cohen's κ between agents, Davies–Bouldin score, TopSim between latent spaces, recall heat maps.

## What emerged, with numbers
- Vision + audio only (no core affect), no communication: ARI 0.14 / 0.17 (agents A/B). Adding core affect: 0.28 / 0.21. With the naming game: **0.41 / 0.35**, κ 0.51 (vs ≈ 0 without communication). All-acceptance is worse than no communication (ARI ≤ 0.17, DBS ≥ 10).
- Communication changes the **symbols, not the latent geometry**: TopSim does not differ between naming game and no communication. The channel carries log₂ 9 ≈ 3.2 bits per stimulus.
- Asymmetric bodies (B's arousal gain set to ¼): B's ARI goes from 0.09 to 0.20 with communication, and the largest recall gains are for the high-arousal categories (anger +22 points, fear +16). A's categories are reshaped, not uniformly improved (ARI 0.41 → 0.34). κ stays 0.39–0.49 across the asymmetric conditions.

## Labels: where they enter
- No label is used as a training target, as the authors stress. But the **interoceptive channel is generated from the label**: core affect relaxes towards a label-specific attractor. The finding that "the introduction of any core affect yielded substantially better ARI" is therefore partly the label leaking in through the simulated body. The face and voice channels alone reach ARI ≈ 0.15. On posed data this is weak structure.

## What it implies for an engine where emotion must emerge
- **Structure:** categories emerge as mixture components over a fused latent of exteroception and the body. A body channel that differs systematically between situations sharpens categories a lot. The categories are only as good as the body's differentiation: emotion-specific attractors make categories, and a flat body (vision + audio) barely does.
- **Social training signal:** a selective acceptance rule (Metropolis–Hastings) aligns category *names* between bodies that differ, while each agent's latent stays its own. This is the cleanest computational statement I have read of "the word is shared, the body state is private". It bears on the Principle-6 worry that a partner's signals overwrite the agent's state. In this model they cannot reach z, only the labels attached to it.
- **Data scale:** small (half of RAVDESS speech per agent, 12 actors, each clip replicated ×7; the paper does not state the clip count), because the structure was in effect put into the interoceptive channel.
- **Not a mechanism for emergence of the state itself:** core affect is given (OU attractors placed by hand at circumplex coordinates). What emerges is the categorisation of an already valenced body. It does not show valence emerging.

## Limits
- Posed actor data; simulated, label-driven interoception; one discrete sign per stimulus; two agents; no persistence or behaviour; categories are evaluated only against the labels they are meant to rediscover.

## Relation to repo notes
- research/barrett-constructed-emotion.md: this is an explicit instantiation of category formation from interoception plus exteroception, and shows how much the body channel carries.
- research/russell-2003-core-affect.md: core affect enters as a hand-placed circumplex, so the model presupposes the valence–arousal plane it is meant to explain.
- research/mechanism/candidates/character-reading.md L10–L12: the symbol and latent split is a typing decision, partner → names only. That is the kind of route split the critiques ask for. Unlike that candidate, the partner here cannot move z at all.
