# CA1: Evidential re-entrant attention (ERA)

Designer CA1, round CA (core operation). Starting angle: attention's read/write structure.
Status: one operation, defined once, with its equations and reasoning. No validation of any kind. The only numerical work is a sanity check of three identities (§4), run in /tmp/claude-0/ca1/.

---

## 0. The idea in one paragraph

Attention reads: a query picks out stored items by their keys and mixes their values. It never writes. Its memory is the list of past tokens, appended by position. Fast-weight and delta-rule memories write, but into one matrix that every write touches, and their read is a single conditional mean. ERA starts from an exact identity: **softmax attention is the posterior over the components of a Gaussian mixture, given an observation of the key coordinates only.** The generalisation is to let one operation take *any* partial observation of a stored item: key coordinates, value coordinates, or both, each with its own precision. It returns the posterior over items, fills in every unobserved coordinate, and, when the observation is real evidence, writes back by one conjugate Bayesian step weighted by that posterior. Everything else follows from applying that one operation to different presentations: what just happened, what she expects, the other's signals placed in the coordinates of her own body, and her body's set point. The state is the memory: its means, precisions and evidence counts. The only recurrence is the memory reading itself.

---

## 1. Objects

**Joint space.** Each stored item lives in R^D = R^{d_k} × R^{d_v}: a key block 𝒦 (where an item is addressed from) and a value block 𝒱 (what the item holds). Coordinates are indexed by c.

**Content (value block) is raw, typed sensor and body space; it is not learned.** At tick t the content vector u_t ∈ R^{d_v} concatenates typed blocks (constraints.md §1):

| block | type | contents (dimension is indicative) |
|---|---|---|
| y | own F | her own face (AUs), head, gaze: about 60 |
| a | own F | her own prosody: about 10 |
| y^H | partner F | his face, head, gaze: about 60 (same AU coordinates as y) |
| a^H | partner F | his prosody: about 10 |
| w^H, w | T | his words and her words, each a frozen sentence encoder reduced by a fixed projection to 64 |
| τ | timing | who is speaking, onsets: about 4 |
| b | body | the innate body variables (given by the brief; about 8) |

So d_v ≈ 280. Each block carries an availability mask m_t ∈ {0,1}^{d_v}: a channel that is missing, unreliable, or contaminated (for example, her own voice echoing in his microphone channel) has mask 0.

**Context.** c_t ∈ R^{d_c} concatenates the current raw input x_t (the same features as u_t, plus frozen identity descriptors of face and voice, which serve only as context and are never stored as content), the body b_t, and the previous tick's read-outs R_{t−1} (§3). Keys are a learned linear image of context: q_t = W c_t ∈ R^{d_k}.

**Memory (the state).** H heads; head h has its own memory M^h with N slots. For slot j:

- μ_j ∈ R^D, the mean (key part μ_j^𝒦, value part μ_j^𝒱);
- s²_j ∈ R^D_{>0}, per-coordinate variance (λ_j = 1/s²_j is the precision);
- n_j > 0, the slot's evidence count (its prior mass);
- ν_j ∈ R^D_{≥0}, per-coordinate evidence counts;
- ρ_j ∈ (0,1), the slot's retention per tick, shared within a timescale group g(j) ∈ {1..G}.

**Presenter.** The single input type of the operation: P = (o, π, ω), with
- o ∈ R^D, an observation of a joint item;
- π ∈ R^D_{≥0}, its precision per coordinate. π_c = 0 means coordinate c is unobserved. π is a tempering exponent on the likelihood: 1 means "as reliable as a stored sample", below 1 means weaker;
- ω ∈ [0,1], how much the presentation counts as evidence for writing. ω = 0 is a pure read.

---

## 2. The operation (defined once)

ERA(M, P) → (R, M′). For one head (head index dropped):

**(E1) Evidence per slot.** The tempered Gaussian log-likelihood plus log mass:

ℓ_j = log n_j + Σ_c π_c [ ½ log λ_jc − ½ λ_jc (o_c − μ_jc)² ]

**(E2) Posterior and log-evidence.**

r_j = exp(ℓ_j) / Σ_i exp(ℓ_i),  L = log Σ_i exp(ℓ_i) − log Σ_i n_i

L is the log-evidence of the presentation under the memory (up to a constant in π): how well the state explains what was presented.

**(E3) Read.** Every coordinate, observed or not:

ô_c = Σ_j r_j μ_jc,  v̂_c = Σ_j r_j (s²_jc + μ_jc²) − ô_c²

Unobserved value coordinates give **completion** (pattern completion of content from the cue). Unobserved key coordinates give **inversion**: the context that would have produced the observed content. Two summary scalars are read as well: H(r), the posterior entropy (how many items explain the presentation), and, when the presentation observes both blocks, the evidence shift D = KL(r ‖ p), where p is the posterior computed from the key block alone (how far the content moved her away from what the context had selected).

**(E4) Write (only if ω > 0).** One conjugate, forgetting-weighted step of online EM, for every slot j and coordinate c:

n_j ← n_0 + ρ_j (n_j − n_0) + ω r_j
ν_jc ← ρ_j ν_jc + ω r_j π_c
g_jc = ω r_j π_c / (ν_jc + ν_0)   (ν_jc already updated, so 0 ≤ g_jc < 1)
μ_jc ← μ_jc + g_jc (o_c − μ_jc)
s²_jc ← max( s²_min,c , s²_jc + g_jc [ (1 − g_jc)(o_c − μ_jc^old)² − s²_jc ] )

The last two lines are the exact weighted running mean and variance (weighted Welford; checked numerically, §4). With ρ_j < 1 the weights decay exponentially, so the estimates are exponentially weighted.

That is the whole operation: score every stored item by how well it explains a partial observation, normalise into a posterior, read every coordinate from the posterior, and write the observation into the items in proportion to their responsibility and in inverse proportion to how much evidence they already hold.

**What forgetting does and does not do.** Only counts decay (n_j toward the floor n_0, ν_j toward 0). Means and variances are not erased. A slot that is no longer presented loses prior mass, so it stops being recalled from weak cues, and it becomes plastic again (its gains rise), but its content stays and can win again when a presentation fits it well (E1's likelihood term). Forgetting is dormancy plus regained plasticity, not deletion.

---

## 3. Composition over time

The operation is applied at a fixed tick (10 Hz; faster features are averaged into the tick). Each head applies ERA to five presenters per tick. They differ only in which coordinates they observe and whether they write. Together they are the "projections" of this operation, in the way Q, K and V projections are how attention is applied. None of them refers to a situation.

Order within tick t, head h (writes first, then reads on the updated memory):

1. **Sensed (writes).** What happened, addressed from the context before it happened:
   P^s_t = ( [q_{t−1} ; u_t], [π_𝒦 1 ; π_𝒱 ⊙ m_t], 1 ).
   Its posterior r^s_t says which stored items explain the transition. Its L^s_t is the log-evidence of experience, and D^s_t is the evidence shift.

2. **Re-entrant (writes with learned weight).** What she expected for now, bound to the context she is now in:
   P^r_t = ( [q_t ; ô^p_{t−1}], [π_𝒦 1 ; π_re 1], ω_re ).
   With ω_re = 0 this presenter does nothing. With ω_re > 0, expectation itself leaves a trace, and content recalled under one context is rebound to another.

3. **Prediction (read).** P^p_t = ( [q_t ; ·], [π_𝒦 1 ; 0], 0 ). This is exactly attention with Gaussian keys (§4). Its ô^p_t is her expectation of u_{t+1}, with uncertainty v̂^p_t.

4. **Own-coordinate (read; may write with learned weight).** The partner's F-typed blocks placed in the coordinates of her own F-typed blocks:
   P^m_t = ( [q_t ; Γu_t], [π_𝒦 1 ; π_𝒱 ⊙ Γm_t], ω_mir ),
   where Γ is the fixed routing y^H → y, a^H → a (zero elsewhere). Completion of the unobserved blocks (her body b, her timing, her words) is what her own memory says goes with *her* making that face and voice. This is Principle 3 (reading the other by inverting her own generative mapping) stated as one presenter. No separate inverse model is built.

5. **Preferred (read only, ω = 0).** The innate set point b* of the body variables, presented on the body block with precision proportional to the deficit:
   P^b_t = ( [q_t ; b* on 𝒱_b], [π_𝒦 1 ; κ ⊙ |b* − b_t| on 𝒱_b, 0 elsewhere], 0 ).
   Its posterior selects the items, among those addressable from now, whose content lies toward the set point. Its key read k̂^b_t (inversion) is the context that leads there, and its value read ô^b_t is the rest of what goes with it. At satiation (b_t = b*) its value precision is exactly zero, so P^b_t reduces to P^p_t and the need's effect on everything downstream is exactly zero. The IS-9 constraint "pull fades to zero at satiation" is therefore a structural identity of the operation, not a tuned property.

**Read-out vector and the recurrence.** R_t = concat over heads of [ô^p_t, v̂^p_t, ô^m_t on non-partner blocks, ô^b_t, k̂^b_t, L^s_t, H(r^s_t), D^s_t, L^b_t]. Then c_{t+1} = [x_{t+1}, b_{t+1}, R_t] and q_{t+1} = W c_{t+1}. **There is no other recurrent state**: no RNN cell, no hidden vector carried besides R_t. Fast dynamics (sub-second to minutes) are the loop memory → read → query → memory. Slow dynamics are the slot writes. Expression, voice, timing, and the coupling to Claude are downstream read-outs of c_t and are not part of the operation.

**General form.** All five presenters are instances of P_i = (A_i z_t, Π_i(z_t), ω_i), with z_t = [q_{t−1}, q_t, u_t, R_{t−1}, b*, b_t]: a fixed routing A_i, a precision Π_i that is learned or innate, and a write weight. §13 argues the five routings. A designer who wants fewer devices can let the A_i be learned. I do not, because the own-coordinate routing must mean "her own body" (Principle 3) and the preferred routing must be innate (Principle 6).

---

## 4. Exact relations to existing operations (checked numerically)

**(a) Softmax attention is ERA's read with key-only observation.** Take key variances s² = 1, equal masses, normalised keys and query, π_𝒦 = β, π_𝒱 = 0. Then ℓ_j = −½β‖q − μ_j^𝒦‖² + const = β⟨q, μ_j^𝒦⟩ + const, so r = softmax(β q·K) and ô^𝒱 = rV. Without normalisation it is L2 attention (Kim et al., 2021). Numerical check: difference 2·10⁻¹⁶.

**(b) Causal softmax attention over a sequence is ERA with writes routed by position.** Suppose every sensed presentation is written with gain 1 into a fresh slot of its own (assignment by index, not by posterior), with no forgetting. Then the memory is the KV cache and the prediction read is causal attention. **Attention writes by position. ERA writes by content (the posterior).** That one change turns an O(T) cache into an O(N) state that merges each new experience into the items that explain it.

**(c) Gated linear attention / fast weights are ERA's low-precision limit.** For small key precision π (centred keys of equal norm), p_j(q) ≈ (1/N)(1 + π a_j·q) with a_j = μ_j^𝒦 − μ̄^𝒦. So the read is linear: ô(q) ≈ μ̄^𝒱 + π C q, where C = (1/N) Σ_j μ_j^𝒱 a_jᵀ is a fast-weight matrix. A write with responsibilities ≈ prior and gains κ r_j changes the read at any other query q′ by

Δô(q′) ≈ (κ/N)[(u − ô(q)) − π C q′] + (κπ²/N)(u − μ̄^𝒱)(q′ᵀ Σ_a q),

that is, C ← (1 − κ/N) C + (κπ/N)(u − μ̄^𝒱)(Σ_a q)ᵀ and μ̄ ← μ̄ + (κ/N)(u − ô(q)). This is a decayed outer-product write with mean-centred values and a key-covariance-preconditioned key: gated linear attention (GLA/RetNet/Mamba-2 type), with the error-correcting (delta-rule) term appearing only at the next order in π. Numerical check (N = 4000, π = 0.05): relative error 1.1·10⁻⁵. So the whole family of fast-weight memories is the regime where ERA's items are indistinguishable. Raising precision moves from "one blurred linear map" to "many separate items".

**(d) Modern Hopfield retrieval** is ERA's read with an autoassociative observation (key = value space, read fed back as the next observation). Iterating the prediction read through the context loop with no sensed input is a Hopfield-like iteration over the slot means.

**(e) Online EM for a Gaussian mixture** (Cappé and Moulines, 2009) is ERA with a constant key, ω = 1 and π = 1. The conjugate gains with forgetting are its stochastic-approximation step sizes.

---

## 5. Against existing operations

| operation | what it reads | what it writes, and how | where ERA differs (what ERA can do that it cannot) |
|---|---|---|---|
| Softmax attention (Vaswani et al., 2017) | values by key match | nothing (appends tokens by position) | writes by content; fixed-size state; reads keys from content (inversion); multimodal predictive read with uncertainty; slot-specific learned temperatures |
| Linear attention, fast weights, DeltaNet, Gated DeltaNet (Katharopoulos et al., 2020; Schlag et al., 2021; Yang et al., 2024) | one matrix, Wq | a rank-one write touching the whole matrix | its low-precision limit (§4c). ERA's writes are local to the responsible items, so interference is bounded by posterior overlap, not by key inner products. It represents several incompatible associations for one cue (a mixture, not a mean) |
| Titans, TTT layers (Behrouz et al., 2024; Sun et al., 2024) | an MLP memory | gradient step on a fixed associative loss, with surprise and momentum | ERA's inner step is closed-form conjugate Bayes, with per-item, per-coordinate step sizes from evidence counts (consolidation emerges: used items harden). Its observation can be any partial joint vector, so the same memory does prediction, completion, inversion and goal-directed reading |
| S4, Mamba (Gu et al., 2021; Gu and Dao, 2023) | C h_t | linear (diagonal) recurrence h ← Āh + B̄x; Mamba's Δ depends on the input | ERA's update is nonlinear in the state: which part of the state changes depends on what the state already holds (content-addressed routing with competition). The price is that it cannot be computed by a parallel scan |
| Memory networks, NTM, DNC (Weston et al., 2014; Graves et al., 2014, 2016) | content-addressed read | NTM: erase/add weighted by the *read* attention, with vectors chosen by a controller; DNC: usage-based allocation | ERA's write weighting is the *posterior* (it includes how well each item predicted the content), and the added vector is the observation itself at a Bayes-optimal gain. There is no controller and no allocation rule: new items are recruited because a broad, low-count item explains an outlier better than a sharp one |
| Modern Hopfield networks (Ramsauer et al., 2020) | attractor retrieval | patterns fixed, or learned slowly | §4d. ERA adds keys distinct from values, per-coordinate precision, and in-state writes that deepen the attractors that are visited |
| Kanerva Machine (Wu et al., 2018) | linear-Gaussian distributed memory | exact Bayesian update of the memory matrix | that update is linear-Gaussian (one mode per address). ERA's is a mixture: each item separately, with a competitive posterior |
| Probabilistic Transformers, probabilistic attention (Movellan and Gabbur, 2020; Gabbur et al., 2021) | attention as MAP inference in a Gaussian mixture | inference-time adaptation of keys and values in one forward pass, from annotator-supplied values | **the closest prior work for the identity in §4a.** They use it for interactive correction within one image. ERA makes the mixture a persistent state with forgetting-weighted counts (prior mass, consolidation, dormancy), drives it with typed partial-observation presenters, uses its read-outs as the sequence model's only recurrence, and trains the outer maps by backpropagating through the writes |
| Transformer-MGK (Nguyen et al., 2022) | mixture of Gaussian keys | none | it is a static architectural change; nothing is written |
| Slot Attention (Locatello et al., 2020) | inputs competed for by slots (softmax over slots) | GRU update, slots reset every example | same normalisation axis. ERA's slots persist across days, and the update is conjugate rather than a learned RNN |
| ART (Carpenter and Grossberg, 1987); BAM (Kosko, 1988) | top-down match, resonance | winner-take-all learning when vigilance is met; recruitment on mismatch | ERA is a soft, differentiable, heteroassociative and probabilistic version. "Vigilance" is replaced by the competition between a sharp item's likelihood and a broad item's, which is learned through precisions, not set |
| Predictive coding (Rao and Ballard, 1999; Friston, 2005) | predictions | precision-weighted prediction errors drive state and weights | ERA's write is a precision-weighted prediction error (g(o − μ)), but over a *discrete set of items with a competitive posterior*, not a continuous latent in a fixed hierarchy. Uncertainty about *which* item applies (H(r)) is first-class |
| Active inference (Friston et al., 2017; Smith, Parr and Friston, 2019) | posterior over states; preferences as priors over outcomes | — | the preferred presenter is a preference prior over the body with deficit-scaled precision. It enters by the *same* operation as perception, and at satiation it is exactly zero. ERA has no expected-free-energy planner; an epistemic term could be read from the same quantities (expected KL(r ‖ p)), which leaves room |
| Latent-cause models of memory (Gershman, Blei and Niv, 2010; Gershman, Monfils, Norman and Niv, 2017) | — | CRP prior over causes with a temporal kernel; a small prediction error updates the old cause (modification), a large one creates a new cause (new learning) | **the closest prior work in cognitive science.** ERA's E1+E4 is a differentiable, keyed, amortised approximation of it: forgetting-weighted counts are the temporal CRP prior (n_0 its concentration), and the posterior decides between modifying an old item and recruiting a new one. ERA adds addressing by learned keys from a rich context, partial observation, a sequence model built on top, and gradient-trained outer maps |
| Online neural mixtures for continual learning (Lee et al., 2020, CN-DPM; Jordan and Jacobs, 1994, HME) | gated experts | experts expanded or trained by gradient | ERA's experts are single Gaussian items updated in closed form at every tick. They are cheap enough to hold thousands, and to learn from one exposure |

**What I take to be new, stated plainly (the critics judge):** (i) one operation whose single input is a *typed partial observation of a joint item*, with prediction, completion, inversion, reading the other in her own coordinates, and goal-directed selection all as precision masks of that one input; (ii) a write that is the conjugate, posterior-weighted, forgetting-weighted EM step, so that consolidation (hardening with use), dormancy without erasure, and recruitment without an allocation rule are consequences of the count algebra; (iii) satiation as the zero of a precision; (iv) a sequence model whose only recurrence is its memory's own read-outs, trained by backpropagation through the memory's writes.

---

## 6. Expressivity

**The read is a conditional mixture.** Conditioned on a key observation, the predictive read is p(u | q) = Σ_j p_j(q) 𝒩(u; μ_j^𝒱, diag s²_j^𝒱): a gated mixture of experts with N anisotropic Gaussian experts. As N grows it approximates any smooth conditional density, in the sense of mixture density networks. Attention, linear attention, SSMs and fast-weight layers output a point (a conditional mean). ERA outputs a distribution: a mean, a per-coordinate variance, and a posterior over items whose entropy says how many distinct outcomes the context supports. *An internal state that must hold incompatible expectations for one context at the same time* is inexpressible as one mean, and native here.

**Per-item receptive fields.** Key-block variances are written in state, so each item learns how narrow a context it answers to, coordinate by coordinate. The attention temperature is not one global β but a learned, anisotropic field over items. Value-block variances do the same for content: each item learns which channels it predicts well. That is the "rank directions by predictability" rule of K7, as a statistic the state keeps.

**State size and effective dimensionality.** Per head: N(2D + 1) + N·D counts ≈ 1024 × (3 × 330 + 1) ≈ 10⁶ numbers. With 8 heads, about 8·10⁶. This is a large state, but its richness is structural: N items × typed coordinates × timescale groups, all sharing three learned maps (W, the precisions, the retentions). The effective dimensionality is set by how many items carry mass and how separated their means are. Both are learned from experience, not fixed.

**What a low-dimensional version cannot do (stated as derivations, not tests).**
- N = 1 per head: the memory is one running Gaussian, an exponentially weighted Kalman-like average. Any new contingency for a context *overwrites* the old one. With N ≥ 2, a large error recruits a second item and the old item survives with decaying mass, so the old contingency can come back when its cues reappear (E1's likelihood beats its lost mass). So "overlay with possible recovery" versus "overwrite" is decided by N and the precision scale. This is a structural ablation prediction.
- π → 0 (low precision): §4c. The state is effectively one linear map. All items blur, interference becomes global, and bimodality vanishes.
- Remove the value block from the posterior (key-only writes, as attention or NTM would weight them): the write no longer depends on whether the item predicted the content, so new contingencies are written into the old item. The latent-cause separation is lost.

**Dynamics.** The loop c → q → read → c is a nonlinear map through softmax posteriors over a memory that itself moves. Without sensed input it has fixed points near item means (Hopfield regime) and itinerant paths between items, when the read of one item makes another's key the best match (the item graph is implicit in key/value geometry: item j's value, through W, points at item i's key). With input, the attractors are re-shaped tick by tick by writes. So the state has two coupled landscapes: a fast one (which item region the loop is in) and a slow one (where items are and how much mass they carry). "Emotion as regions and trajectories" (problem-internal-state-v2.md §4) would be regions of this slot field and paths of this loop. Nothing in the operation names them.

---

## 7. Inductive bias, and why it fits an internal state

1. **Experience is chunked into items.** Content is kept as items with their own statistics, not superposed. This fits the evidence that affective memory is episodic and cue-bound, and that new learning overlays rather than erases (extinction and renewal; Bouton, 2004), which the latent-cause account explains and ERA inherits.
2. **Expectation-relative writes.** The gain multiplies (o − μ): nothing is stored except as a deviation from the item that explains it. K11's "affect updates are affine and expectation-relative, with forgetting" is the shape of E4.
3. **Evidence hardens items.** A gain of 1/(count) is the Bayes-optimal running estimate. Well-used items move slowly (stable temperament-like structure), and fresh or dormant items move fast (plastic). The stability-plasticity trade-off is a property of the count algebra, not a schedule.
4. **No abrupt resets.** Every change is a convex step with gain below 1, and masses decay smoothly (K11).
5. **Missing data is native.** Unavailable channels have π = 0, so training on data without a body channel, without audio, or with masked echo needs no imputation. (Seamless has no interoception: body coordinates are simply unobserved offline.)
6. **The other is read in her own coordinates.** The own-coordinate presenter is the same operation with a routing (Principle 3).
7. **Needs act as precision, not as reward.** A need changes *what is selected* (posterior), in proportion to the deficit and to zero at satiation (Principle 6: homeostasis, satiable). It never changes what is written: preferred presenters have ω = 0.

The bias it does *not* have: a prior toward low-dimensional, smooth, linear state dynamics. That is deliberate, given the operator's experience that low-dimensional attempts fail.

---

## 8. Learning

**Two levels, one quantity.** The log-evidence L of what is presented is:
- what each write ascends locally (E4 is a stochastic EM step on −L for the sensed presenter);
- the outer training objective (below);
- through the preferred presenter, the action-relevant score of a context.

**Inner learning: by living, every tick, in closed form.** The slot writes. No gradient, no replay buffer required, one-exposure learning (a fresh item takes most of one observation's content when ν_0 is small). This is where "learning by living with one person, a few hours a day" happens. It is sample-efficient because it is conjugate.

**Outer learning: offline, on Seamless, on GPUs.** Parameters θ (§12) are trained by

J(θ) = E_sessions Σ_t −log p_θ(u_{t+1} ⊙ m_{t+1} | q_t, M_t) = E Σ_t −[L^s_{t+1} − L^𝒦_{t+1}],

that is, the masked negative conditional log-likelihood of the next content, which equals the sensed presenter's log-evidence minus its key-only part. It is computed with the memory *as written by the inner rule* up to t. Gradients flow through the writes (truncated BPTT over the write chain, as in TTT, DeltaNet and Titans). Credit over time therefore has two routes:
- **Gradient credit** (within the truncation window, about one minute): how W, the precisions and the retentions should be set so that the writes made now help predictions later.
- **Structural credit** (beyond the window, up to months): carried by the memory itself. An item written today is retrieved in a month by content. That needs no credit assignment, only that the parameters make good items. The outer loss trains *the learner*, the inner rule *learns*.

The initial slot field (the innate items μ⁰, s²⁰ for a learned set of N_0 items, the rest broad free items) is part of θ. It is a population prior over recorded people, which is allowed as source (ii) of K4b. It is not any one person's data. Free items are exchangeable, so N can be enlarged at live time by adding broad items.

**What the outer objective is not.** It predicts everything presented, including his face. Prediction is not maximisation: nothing scores her choices by a change in his expressions, and the operation contains no choice-scoring term at all (Principle 6; L25).

**The body term and the preference gains κ.** Seamless has no body, so κ (deficit → precision) cannot be learned offline. κ is innately initialised. During living it is adapted by the body's own surprise under the set point, −log p̃(b_{t+1}) ∝ ‖b_{t+1} − b*‖²_Ω, through whatever downstream policy reads k̂^b and ô^b. Together with the content term this is a single free-energy-type objective whose prior includes innate preferences (as in active inference). But the body part acts only through the downstream action read-outs, which are not part of ERA. **This is the weakest-specified piece of the learning story (§14).**

**Stability.**
- (S1) Means stay in the convex hull of their initial values and the presented observations: every step is a convex combination with g ∈ [0,1).
- (S2) Variances are bounded: s′² = (1−g)s² + g(1−g)e² ≤ max(s², e²) for bounded observations (AUs and prosody are floored and bounded, K7), and floored by s²_min.
- (S3) Masses are bounded: n_j ∈ [min(n_0, n_j^init), n_0 + 1/(1−ρ_j)].
- (S4) Interference is local. After a write, the read at another query q′ changes by at most Σ_j p_j(q′) g_j ‖o − μ_j‖ ≤ max_j‖o − μ_j‖ · Σ_j p_j(q′) r_j ω π/ν_0, which is proportional to the overlap ⟨p(q′), r⟩ of the query's prior with the write's posterior. In a linear memory the same quantity is proportional to ⟨q′, q⟩ for every write. So experiences that no item shares cannot disturb each other. This is the continual-learning argument, the same one as for mixtures of experts and ART.
- (S5) Forgetting does not erase content (§2), so capacity loss is graceful: dormant items are recycled only when a new observation fits a low-count item better than everything else.
- The outer gradients pass through softmaxes and 1/(ν + ν_0). They need clipping, log-parametrised precisions and ν_0 bounded away from 0, all standard.

---

## 9. Cost

**Inference (M1).** Per head per tick: 5 presenters × N × D × about 8 flops ≈ 5 × 1024 × 330 × 8 ≈ 13.5 MFLOP; with 8 heads, about 110 MFLOP per tick; at 10 Hz, about 1.1 GFLOP/s. State: 8 × 1024 × (3 × 330 + 2) floats ≈ 8.1·10⁶ ≈ 33 MB in fp32. Maps W^h: about 8 × 48 × 7000 ≈ 2.7·10⁶ parameters. This is far inside the roughly 3 GB state budget. N can be raised to 8–16k items per head before it matters.

**Training (cloud).** The update is nonlinear in the state, so there is no parallel scan. Training is sequential in time and parallel across sessions and heads. Exact per-tick training: Seamless ≈ 20,000 interactions × 4 min × 600 ticks/min ≈ 4.8·10⁷ ticks; forward + backward ≈ 3 × 110 MFLOP per tick-sample ≈ 1.6·10¹⁶ FLOP per epoch. The kernels are small and sequential, so I assume about 10% utilisation on an H100: about 4–6 h per epoch, and about 20 epochs ≈ 100 GPU-hours ≈ US$200–300. That is above "tens of dollars", with a stated reason (this is the main model). Memory: a per-sample state of 33 MB with gradient checkpointing every 50 ticks over a 600-tick window ≈ 0.4 GB per sample, so a batch of about 64 fits on 80 GB. Cheaper alternatives: train with N = 256 per head (free items are exchangeable, then enlarge at live time), or **chunked approximation** (posteriors within a chunk of C ticks computed against the memory at the chunk start, writes summed: mini-batch EM; exact at C = 1), which restores most of the parallelism. C is a learning hyperparameter.

---

## 10. Failure modes (and what in the operation bears on each)

1. **Posterior saturation in high dimension.** With D ≈ 330 Gaussian coordinates, log-likelihood differences are large, so r becomes one-hot. That gives winner-take-all, no blending, and brittle reads. Bearing: the precisions π are tempering exponents and are learned, so the outer loss can set the effective temperature. Heads can specialise on channel subsets (per-head π_𝒱), which cuts the effective dimension. If that is not enough: per-block normalisation of the likelihood (divide each block's term by its dimension), as an argued structural change.
2. **Mass collapse (rich get richer).** Items with mass win weak cues, receive the writes, and gain more mass. Bearing: the retention ρ < 1 bounds masses (S3), and n_0 gives every item a floor. Collapse is still possible if ρ is learned near 1 for all groups. The log-spaced groups keep some fast items.
3. **Dead items.** The classic mixture problem: broad items never win. Bearing: a broad item wins outliers by construction (a wide Gaussian beats a sharp one far from its mean). If the content has no outliers relative to the sharp items, there is nothing new to recruit for, which is correct.
4. **Self-confirming expectation.** With ω_re large, the re-entrant presenter writes her expectation as if it had happened, which can lock an item in place. Bearing: ω_re and π_re are learned from 0 by prediction loss, which penalises self-confirmation when it hurts prediction. Whether it would emerge at a human-like level is unknown. The operator may want to constrain it (§13).
5. **Key drift.** Key means move toward recent contexts, and W is frozen at live time, so items drift in key space. Bearing: this is the "rebinding" that §11 describes. It is a failure only when it makes items unreachable. Variance growth on the key block (S2) widens a drifting item's field rather than losing it.
6. **Joint EM versus conditional objective.** The inner rule fits the joint density of (context, content). The outer loss scores the conditional. Inner writes spend capacity modelling the distribution of contexts. Bearing: π_𝒦 is learned. Alternative inner rule: the conditional-likelihood gradient for keys, Δμ^𝒦_j ∝ (r_j − p_j)(q − μ^𝒦_j)λ, an "attention-error" write. I keep joint EM for its closed form and conjugate gains, and leave this choice open.
7. **Slow timescales are not learnable from the data.** Seamless pairs give at most about 30 minutes of the same pair. Retentions for groups slower than the truncation window get no gradient. Bearing: their initial log-spaced values are then structural, not learned (§12). This is a real gap.
8. **Words in raw content.** A 64-dimensional frozen text embedding sits in a likelihood next to AUs, and diagonal Gaussians in an embedding space are crude. Bearing: per-channel precisions learned. Possible repair: words only in context (keys), never in content.
9. **Sequential training cost** (§9).

---

## 11. What breadth could emerge (illustrations only; none is a part of the operation)

*Each item below is a possible consequence of learning with ERA, marked as an illustration. None is a term, item or presenter of the mechanism, and none is claimed to happen.*

- *Illustration: overlay and return.* A context whose consequences change gets a second item, because the large error goes to a broad item. The first item keeps its content and loses mass. When cues close to the first item's contexts return, it can win again. Old expectations come back after new learning, without being erased, as renewal and spontaneous recovery do in humans.
- *Illustration: modification versus new memory.* A small deviation is written into the existing item (it updates); a large one starts a new item. The same experience reshapes an old memory or forms a new one depending on how surprising it is, as in Gershman et al. (2017).
- *Illustration: rebinding of old content to a new context.* With ω_re > 0, content recalled under the present context is written with the present key. An old expectation then becomes reachable from, and coloured by, a new situation. That resembles reappraisal and also its distortions.
- *Illustration: persistent mood-like regions.* With little input, the loop c → q → read stays near a region of items whose values point, through W, back at their own keys. A slowly drifting self-sustained state that biases what is predicted, completed and encoded would follow.
- *Illustration: arousal- and valence-like read-outs.* The evidence shift D^s (how far the content moved her from what the context selected), the predictive variance v̂^p, and the change in the preferred presenter's log-evidence L^b (whether the current region of items lies toward or away from the set point) are generic outputs of the operation, from which valence- and arousal-like axes *could* be read out (Principle 2), not set.
- *Illustration: ambivalence.* The prediction read carries two separated items with comparable posterior for one context: two incompatible expectations held at once, with H(r) high. A mean-field memory cannot hold this.
- *Illustration: reading the other through her own body.* When his face, routed into her own face coordinates, best matches items she formed while her own body was in some state, the own-coordinate read completes that body state. A bodily reading of him, with no inverse model trained, which gets more specific as she lives.
- *Illustration: person-specific baselines.* If context carries identity descriptors, items separate by person whenever outcomes differ by person. His deviations are then measured from items that are his (the IS-9 per-person-baseline constraint, emerging).
- *Illustration: habituation and sensitisation.* Repeated content sharpens an item's variance, so the same input later gives a smaller evidence shift. A rare large deviation from a sharp item gives a large one.
- *Illustration: need-dependent salience.* A deficit raises the posterior of items whose body content lies toward the set point, so their keys (k̂^b) and the rest of their contents get read out. What she seeks and notices shifts with the need and returns to neutral when it is met.

---

## 12. Every constant, by class

**Learned (outer, offline by backprop through the writes; frozen at live time unless noted)**

| constant | role |
|---|---|
| W^h ∈ R^{d_k × d_c} | context → key, per head |
| π_𝒦^h > 0 | key-block observation precision (the attention temperature), per head |
| π_𝒱^h ∈ R^{d_v}_{>0} | value precision per channel per head (which channels each head attends to as evidence) |
| π_re^h, ω_re^h ∈ [0,1] | re-entrant precision and write weight (initialised 0) |
| ω_mir^h ∈ [0,1] | own-coordinate write weight (initialised 0) |
| ρ_g for groups within the training window | retentions (log-parametrised) |
| n_0^h, ν_0^h | prior mass (CRP-like concentration) and prior evidence (how far one observation can move a fresh item) |
| s²_min,c | per-channel variance floor (initialised from sensor noise) |
| μ⁰, s²⁰ for N_0 innate items; broad prior for free items | the innate slot field (population prior) |
| κ ∈ R^{d_b}_{≥0} | deficit → preference precision; innately initialised, adapted **only by living**, through the body term |

**Hyperparameters of learning**

Outer optimiser and learning rate (Adam, about 3·10⁻⁴), batch size (about 64), truncation window (about 600 ticks), checkpoint interval, chunk size C for the chunked approximation (1 for exact), gradient clip, epochs (about 20), and N used during training if smaller than at live time. **The inner rule has no hyperparameters of its own**: its step sizes are evidence ratios.

**Structural choices (each argued)**

| choice | argument |
|---|---|
| Joint key/value items, observed partially | §4a: this makes attention a special case. It is the minimal object on which reading by key, by value, and both are one operation |
| Diagonal Gaussian items | the cheapest family with per-coordinate precision, which is needed for learned receptive fields and predictability ranking (K7). Full covariance costs D² per item. Correlations are represented by more items instead |
| Tempered likelihood with presenter precision π | the only way partial observation, unreliable channels and missing data are one mechanism (π = 0 ⇔ unobserved) |
| Mass = forgetting-weighted count, decaying to n_0 | the temporal CRP prior of latent-cause models. It gives smooth, reset-free change (K11) and dormancy without erasure |
| Conjugate 1/count gains | the Bayes-optimal running estimate. Stability-plasticity follows without a schedule |
| Value block = raw typed sensor and body coordinates | (i) a likelihood over a learned embedding collapses (shrink the embedding, gain likelihood); (ii) "her own body's coordinates" must be literal for the own-coordinate routing to mean Principle 3; (iii) interpretability of item contents for ablation (Principle 5) |
| Key lag of one tick in the sensed presenter | items store transitions (context → what came), so the prediction read is a forecast and the evidence shift is expectation-relative |
| Own-coordinate routing Γ = identity between same-type partner and own F-blocks | Principle 3 and K7 (both faces in the same AU coordinates). If Γ were learned it could drift away from meaning "her own body" |
| Preferred presenter: set point b* on the body block, precision κ ⊙ \|b* − b\|, ω = 0 | the precision is linear in the deficit, so the need's effect is exactly zero at satiation (IS-9 constraint) and monotone in the deficit; \|δ\| is the lowest-order such form (δ² would also vanish, but is flatter near satiation: a learnable alternative). ω = 0 because a memory that wrote its wishes would predict its wishes, which destroys the evidence it reads from |
| Retention groups G = 6, log-spaced initial time constants (about 1 s to about 30 days); groups slower than the training window remain at that initialisation | multi-timescale coverage from reflex to temperament (brief). Their slow values cannot be fitted on the available data (§10.7), so they are stated as structure, not claimed as learned |
| N = 1024 items per head, H = 8, d_k = 48, tick 10 Hz | capacity and cost (§9). N can grow at live time (exchangeable free items). The tick rate matches the slowest face dynamics worth storing, with faster reflexes outside the operation |
| Frozen sentence encoder and fixed projection for words; frozen identity descriptors only in context | prevents collapse; identity enters addressing, never content |
| Body set points b*, body variables | given by the brief (the innate body); not chosen here |

---

## 13. Fit with the binding constraints, and where operator switches have room

**Typing (constraints.md §1–2).** F-typed partner signals and T-typed words enter as content blocks with masks, and as context. Her own outputs are content (so her memory is built from her own acts too). The body is a content block, unobserved offline. The own-voice echo is a mask (π = 0), so masking from intake is native. Presence: when he is absent his blocks are masked, so nothing from him is written. Claude (K9) is never given state as numbers or words. ERA's only room for Claude is downstream: the posterior over items could *select* among verbatim transcript spans associated with items (selection and composition of context only). That is left open, not designed here.

**Principles.** P1: no labels (raw features only). P2: nothing in the operation is an emotion variable; valence and arousal could only be read out (§11). P3: the own-coordinate presenter. P6: homeostatic, satiable (§3.5), and nothing maximises his expressions. P10: one quantity (the log-evidence) serves as inner rule, outer loss and action-relevant score. The body term in learning is the stated seam (§8, §14).

**Room for the operator's switches (neutral; none decided).** The operation exposes a small number of generic knobs at which several open switches would act if the operator chose to set them:
- **Whether reading him through her own body writes into her own memory:** ω_mir (0 = read only, learned otherwise). This bears on how far his states can become her own learned states.
- **Whether expectation and recall leave traces of their own:** ω_re, π_re. This bears on re-entry, rumination-like persistence and own-time questions (`own.time`).
- **Whether things that are no longer presented age, drain or persist:** the retentions of the slow groups and the floor n_0. Content is never erased by forgetting, only masses and plasticity change. This is where questions like `ache.ages`, `mourn.drains`, `detach` and `letgo.operator` would be set.
- **Which body coordinates may pull selection, and with what weights:** κ. With κ per coordinate, whether an item that serves one coordinate while lying away on another is selected depends on the relative weights. A switch such as `hostile.binds` would act here.
- **Which channels may write at all:** masks on π_𝒱 by source (for example, whether a channel counts as evidence while a given condition holds). This is where `bond.any` or `protest.valued`-type choices about what feeds what could be expressed.

---

## 14. Open weaknesses (stated plainly)

1. **No action in the operation.** ERA builds and reads the state. Choosing face, voice, timing and words is downstream, and the body term that should shape κ and those read-outs during living is specified only in outline. A critic may fairly say the homeostatic half of Principle 10 is attached, not derived.
2. **Slow retentions are structural, not learned.** No gradient reaches timescales beyond about one minute, and the data has no same-pair history beyond about 30 minutes.
3. **High-dimensional posterior saturation** may make the mixture behave as hard clustering unless the learned tempering does its job (§10.1).
4. **Joint versus conditional mismatch** in the inner rule (§10.6). The alternative attention-error write exists but loses the closed form.
5. **Self-confirmation through re-entry** is possible, and whether ω_re lands at a sensible value is unknown.
6. **Training is sequential** (no scan) and costs about US$200–300 for the exact version, or less with the chunked approximation, whose bias is uncharacterised.
7. **The body coordinates are unobserved in all offline data.** Everything bodily (the own-coordinate completion of the body, the preferred presenter's selection) is learned only by living, from one person. The inner rule is sample-efficient, but the outer maps W and π were never trained on body data, so the keys that address bodily items come from features trained without the body.

---

## Sources read for the comparisons
- Movellan and Gabbur, Probabilistic Transformers, arXiv 2010.15583 (2020); Gabbur, Bilkhu and Movellan, Probabilistic Attention for Interactive Segmentation, NeurIPS 2021, arXiv 2106.15338; Nguyen et al., Transformer with a Mixture of Gaussian Keys, arXiv 2110.08678. (Checked by web search for this round.)
- From prior reading, cited as above: Vaswani et al. 2017; Katharopoulos et al. 2020; Schlag, Irie and Schmidhuber 2021; Yang et al. 2024 (Gated DeltaNet); Behrouz et al. 2024 (Titans); Sun et al. 2024 (TTT); Gu et al. 2021 (S4); Gu and Dao 2023 (Mamba); Weston et al. 2014; Graves et al. 2014, 2016; Ramsauer et al. 2020; Wu et al. 2018 (Kanerva Machine); Locatello et al. 2020; Carpenter and Grossberg 1987; Kosko 1988; Rao and Ballard 1999; Friston 2005; Friston et al. 2017; Smith, Parr and Friston 2019; Gershman, Blei and Niv 2010; Gershman, Monfils, Norman and Niv 2017; Bouton 2004; Cappé and Moulines 2009; Jordan and Jacobs 1994; Lee et al. 2020 (CN-DPM); Kim, Papamakarios and Mnih 2021 (L2 attention).

---

## Hand-back

**The operation.** A memory of N joint (key, value) Gaussian items with evidence counts. One input type: a partial observation (o, π, ω). One step:
ℓ_j = log n_j + Σ_c π_c[½ log λ_jc − ½ λ_jc (o_c − μ_jc)²], r = softmax(ℓ), read ô = Σ r_j μ_j for every coordinate, and if ω > 0 write n_j ← n_0 + ρ_j(n_j − n_0) + ωr_j, ν_jc ← ρ_j ν_jc + ωr_jπ_c, μ_jc += (ωr_jπ_c/(ν_jc + ν_0))(o_c − μ_jc), plus the matching variance step.
Applied each tick to five presenters (sensed, re-entrant, prediction, partner-in-own-coordinates, preferred set point with deficit-scaled precision). Its read-outs are the only recurrent state.

**What is new against its closest prior work** (Movellan and Gabbur's probabilistic attention; latent-cause models; Titans/TTT): attention as the key-only case of one partial-observation operation, made into a persistent state with conjugate, forgetting-weighted, posterior-weighted writes (consolidation, dormancy without erasure and recruitment from the count algebra); prediction, completion, inversion, reading the other in her own coordinates and need-driven selection as precision masks of the same operation; satiation as the exact zero of a precision; a sequence model whose only recurrence is the memory reading itself, trained through its writes. Proven special cases: softmax attention exactly; gated linear attention as the low-precision limit (checked numerically); Hopfield retrieval; online EM.

**Constants.** *Learned:* W^h, π_𝒦, π_𝒱, π_re, ω_re, ω_mir, ρ_g within the window, n_0, ν_0, s²_min, the innate item field, κ (by living only). *Learning hyperparameters:* optimiser, learning rate, batch, truncation, checkpointing, chunk size, clip, epochs (the inner rule has none). *Structural, argued:* joint diagonal-Gaussian items, tempered partial observation, count-based mass and gains, raw typed content, one-tick key lag, identity own-coordinate routing, deficit-linear preference precision with ω = 0, six log-spaced retention groups, N/H/d_k/tick.

**Main open weaknesses.** Action and the body term are outside the operation, and only outlined. Slow retentions cannot be learned from the data. Posterior saturation in high dimension. Joint-EM versus conditional-objective mismatch. Possible self-confirmation through re-entry. Sequential training. Bodily structure is learned only by living, under maps trained without the body.
