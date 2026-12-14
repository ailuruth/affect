# DA5: Synthesis attention through her own generator. Perception is one operation: hypotheses about every source in the scene are proposed, each is rendered by her own generator, and each is weighted by how well its rendering explains what the sensors received, corrected by how it was proposed. The weight is softmax attention whose keys are synthesised rather than stored, plus one correction term, −log q. That term makes the read's estimand independent of the proposal. It is the field's oldest move (Yuille–Kersten: bottom-up cues propose, top-down synthesis verifies), stated for her. Three things follow. The proposal may be amortised and trained on anything need-free in its conditional law, and that is exactly what may be amortised; the weight never may. Need may tilt where hypotheses are sought (a query), never what they are worth (a weight). And the shared observation space for his face and hers is her muscle space, read through declared biomechanics, with his anatomy, his voice's range, pose and light as nuisance that she learns by living. CU1's responsibility split, CV2's REML projection and CZ6's light-transport span are three corners of the operation. It enters the join inside the tick's perceive step: 2 write rules, 2 kinds of state, no new clause. Nothing named.

Designer DA5, round DA (widening; full pace), 2026-12-14. Slot (00-brief.md, DA5 row): *new: inverse graphics and analysis-by-synthesis (generative scene models, amortised and iterative inversion, Yuille–Kersten). Reading him through a generative model of her own. A shared observation space in which his face and body are explained by her own generator, learned by living. Say what may be amortised. Credit CU1's and CV2's self/world splits.*

**What I read.** This round's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles 1–10, the perception directions in Foundations); problem-internal-state-v2.md (the carried IS-9 constraints); constraints.md §1–3 with the 2026-12-01 annotations (K4/K4b replaced: his signals may be learned from, and nothing may maximise his expressions); report.md: the summary after round CZ, Report 102, the open-questions list. Round CZ: CZ1 §§3–4 (the count and its convention), CZ6 §3.8 and Prop. OWN, all three critiques' summaries and DA slots, and CCZ3 §7 (CZ6 S1) in full. Round CU: CU1 §§0–5 in full. Round CV: CV2's statement. The A2 clause as defined in CN1.

**Primary sources checked this session (web search, no downloads).** Yuille and Kersten (2006), *Vision as Bayesian inference: analysis by synthesis?*, Trends Cogn. Sci. 10(7):301–308: bottom-up cues make proposals that top-down comparison with the image verifies, and analysis by synthesis is not a required part of Bayesian inference. Tu, Chen, Yuille and Zhu (2005), *Image parsing*, IJCV 63(2):113–140: data-driven MCMC, discriminative proposals inside a reversible chain whose invariant law is the generative posterior. Tschantz, Millidge, Seth and Buckley (2023), *Hybrid predictive coding: inferring, fast and slow*, PLOS Comput. Biol. 19(8):e1011280: an amortised feedforward guess initialises iterative predictive-coding inference. The nearest prior work is this last paper. It has no proposal correction, so its read depends on what the amortiser learned. Other sources are cited from prior reading and marked so in §13.

**Checks.** /tmp/claude-0/da5/checks.py → checks.out. There are four checks of identities, none modelling her, a partner or a scenario. D1: SA with stored unit keys reduces to softmax attention (difference 4·10⁻¹⁶). D2: the multiple-importance read's estimand does not move under a proposal tilt (0.702, 0.700, 0.698 against a true 0.7). D3: flat-prior marginalisation of a linear nuisance depends on the data only through the REML projection. D4: the Jacobian of a Lambertian render in source radiance is albedo times transport (CZ6's span), to 2·10⁻¹⁰.

---

## 0. The field's idea, stated for her, in six statements

1. **Perception is inversion of a generator.** A scene is a composition of sources: her own display and voice, his face and voice, the light her screen throws, the room. A sensed frame is explained by the source parameters that would render it. Reading him is inferring those parameters (Helmholtz; Halle and Stevens 1962 for speech; Mumford 1992; Kersten, Mamassian and Yuille 2004; Yuille and Kersten 2006).
2. **Two ways to invert, and the field's answer is both.** Iterative inversion (search, MCMC, gradient refinement) is exact in the limit and slow. Amortised inversion (a trained encoder, the Helmholtz machine, Yildirim et al. 2020's efficient inverse graphics) is fast and carries an amortisation gap (Cremer, Li and Duvenaud 2018). Data-driven MCMC joins them: the amortised encoder proposes, and the generator verifies. The verifier's correction removes the proposer from the estimand.
3. **Her generator is hers.** Its expressive core is her own plant: muscles or action units, then declared biomechanics to face geometry, then her voice program. These are declared programs (CV2) or innate structure (S4's muscle model). His face is read as what *her* muscles would have to do, through *his* anatomy, to make the image the camera got. His anatomy, his voice's range, pose and light are nuisance sources. They are learned by living, per person.
4. **One operation, defined once: synthesis attention (SA).** For each hypothesis, the logit is the log likelihood of the observation under the hypothesis's rendering, plus its log prior, minus the log density of how it was proposed. The output is the normalised weighted set of hypotheses. Softmax attention is the corner in which hypotheses are a stored set, the renderer is a lookup and the proposal is uniform.
5. **The −log q term is the point.** It makes the estimand (the posterior) independent of the proposal. So the proposal may be amortised, trained on need-shaped exposure, and tilted by present need, and none of this moves what is believed, only how precisely it is believed. That gives two answers in one form: what may be amortised (the proposal, never the weight), and how need may shape attention in the present without shaping what lasts (need may choose where hypotheses are sought, never what they are worth: CZ2's key/query sentence, in perception).
6. **The join's three splits are corners of SA.**
   - CU1's responsibility split (AT) is SA with linear-Gaussian sources and an exhaustive proposal over activity configurations.
   - CV2's REML projection is SA marginalising a linear room nuisance under a flat prior.
   - CZ6's light-transport span is SA's generator linearised in her radiance at fixed geometry.

   The operation replaces the join's perceive step and the lift's posterior-mean inversion. It adds no rule and no kind.

---

## 1. Objects

**Observation.** o_t = (o^cam_t, o^mic_t), the declared low-level sensor features at tick t: camera pixels at low resolution, or a frozen self-supervised patch map; the microphone's waveform frames. No label (Principle 1), no borrowed face coordinates (S4).

**Sources.** J = {self, b ∈ present parties, light, room}. A hypothesis is a joint configuration h = (h_self, h_b, h_light, h_room) ∈ 𝓗.

**Her source is not inferred.** h_self = (u^•_t, ℓ_t, her waveform) is her emitted command, her screen radiance and her synthesised waveform. All are known exactly from efference (CV2: her body is a program). Its slot in 𝓗 is a Dirac point. This is where CV2's and CU1's "the self is known, the world is not" enters.

**His source.** h_b = (û_b, s_b, θ_b):
- û_b ∈ U is a command in *her* command space: muscles or action units, and voice controls (f0, intensity, spectral and articulatory controls of her synthesiser).
- s_b is his identity: rest geometry and albedo on the face; vocal-tract scale, f0 baseline and range, and timbre on the voice.
- θ_b is pose and gaze geometry.

**Light and room.** Ambient illumination (low-order spherical harmonics) and the room's acoustic path (a linear filter family, as in CV2).

**Generator 𝔊 = composition of declared and learned maps:**

  geometry_b = m(û_b; s_b),   image = Γ_ψ(geometry_b, albedo(s_b), θ_b, L_amb + Σ_r T_r(geometry_b, θ_b) ℓ_r) + (her reflections, which are declared paths at known ℓ),
  waveform at mic = 𝒱(û_b^voice; s_b^voice) ∗ h_room + 𝒱(u^•voice) ∗ h_room^self,   (GEN)

- **m(·; s)** is the declared muscle-to-geometry map (S4's ArtiSynth surrogate), applied to an anatomy morphed by s. It is innate structure, and the same map drives her own face (§2.4).
- **Γ_ψ** is the camera-side renderer: projection, a Lambertian or learned-BRDF shading, and a learned residual. Its declared part is projection and light linearity (Debevec et al. 2000). Its learned part ψ is fitted by living.
- **𝒱** is her voice program (declared). His voice is her program run on his commands with his speaker nuisance.
- The only thing shared by his reading and her display is U → geometry and U → voice. That is the **shared observation space**: her body's command space, seen through declared physics (§2.4).

**Proposals.** A finite family {q_c}:
- q_prop(h | x_{t−1}): the propagated component. Particles carried from t−1 are moved by the dynamics of his law (the join's world block for b) and by her efference copy for her own source. This is the top-down prediction.
- q_φ(h | o_t, z_t): the amortised component (bottom-up). z_t is need-free context from p⁰.
- q_k(h | o_t, z_t), k ∈ needs: need-tilted components (§2.3). Present only while need k's gate is open.

**Prior.** π(h | X_{t−1}) = his law's predictive over (û_b, θ_b) × his identity block's posterior over s_b × the light and room blocks, all read from p⁰ (need-free; CU1 §1.4).

**Carried statistic.** P̂_{t} = Σ_i w̄_i δ_{h_i}, the label-∅ weighted particle set (K₀ particles) for each present party and for light and room. This is the representation of the lift block's latent state (CU1's x^b), not a new kind of state.

---

## 2. The forward map

### 2.1 Synthesis attention (SA), defined once

Given o, a generator 𝔊, a prior π, a proposal family {q_c} with allocation (K_c)_c and K = Σ_c K_c:

  h_i ~ q_{c(i)}(· | o, z),
  ℓ_i = log p(o | 𝔊(h_i)) + log π(h_i) − log q̄(h_i | o, z),   q̄ := Σ_c (K_c/K) q_c,
  w̄_i = softmax_i(ℓ_i),   SA(o) := Σ_i w̄_i δ_{h_i},   (SA)

The parts per source are ζ^j := Σ_i w̄_i 𝔊_j(h_i), the expected rendering of source j. q̄ is Veach and Guibas's balance heuristic for multiple importance sampling (prior reading). It is the deterministic mixture, so any component may be dropped or added without changing the estimand.

**Refinement (iterative inversion).** Optionally, M Metropolis-adjusted Langevin moves per particle on log p(o | 𝔊(h)) + log π(h). They leave SA's target invariant, so they sharpen the read without changing the estimand. The reference is M = 0 or 1 at live rate and larger in replay.

**Likelihood.** Per pixel and per frame, a Student-t with learned scale (heavy tails are robust to occlusion and to the residual's misfit). On audio, the CV2 family with the room path integrated out (§2.5).

### 2.2 Over time

The carried P̂_{t−1} is moved by q_prop and mixed with q_φ. Weighting is by (SA), then systematic resampling when the effective sample size falls below K₀/2. This is a particle filter with learned proposals: neural adaptive SMC (Gu, Ghahramani and Turner 2015) and variational SMC (Naesseth et al. 2018; Le et al. 2018; Maddison et al. 2017), prior reading. Only label-∅ particles are carried (§2.3). Her own source needs no particles: it advances by her declared program on u^• (CV2's actual run).

### 2.3 Need as a query on where to look (the content-dependent step)

Need k may add K_k fresh particles from a tilted component:

  K_k ~ Binomial(K_need, γ_k,t),   q_k(h | o, z) ∝ q_φ(h | o, z) · (|σ_k(h) − σ̂_k| + ε),   (TILT)

- γ_k,t is the join's gate for need k (zero exactly at zero present deficit; CZ1 §3's table).
- σ_k(h) is the join's learned intake read for need k, evaluated on the hypothesis's rendered parts. It is a block of the join (CU1's I_θ front end). Nothing is named here: it is whatever the intake map has learned.
- σ̂_k is its current estimate under the label-∅ read.
- This shape is not chosen. It is the classical minimum-variance importance density for estimating E[σ_k] (Kahn and Marshall 1953, prior reading), with q_φ in place of the posterior and ε as a defensive floor (Hesterberg 1995).

**Typing of the tilted particles.**
- They carry label {k}.
- They enter the act's present read (the MIS pool over all components): the act reads the same posterior, more precisely where need k is asking.
- They never enter P̂_t (not carried), and never a record site (RK: a {k}-labelled datum reaches only readers whose label contains k, and under the reference no learned block reads them at all).
- At γ_k = 0, K_k = 0 surely, so the act's read is the label-∅ read exactly.

**Prop. Q (need is a query in perception, never a weight).**
- (a) For every allocation (K_c), the estimand of (SA) is the posterior p(h | o) ∝ p(o | 𝔊(h)) π(h). It does not depend on the tilt (D2).
- (b) At zero present deficit of need k, the act's read is identical on every path to the read with need k absent.
- (c) No past value of need k reaches the carried P̂, any record or any block through (TILT).

*Argument.*
- (a) The balance-heuristic weights divide by the mixture actually sampled, so Σ_i w̄_i f(h_i) is consistent for E_post[f] for every allocation with Σ_c K_c q_c > 0 wherever the posterior is. The defensive q_φ component ensures this.
- (b) is the gate's exact zero.
- (c) is the typing above. ∎

At finite K the precision of the act's read depends on γ_k. That is a present effect of an open need, which IS-9 allows.

**What this gives that a weighted read cannot.** Motivational salience in the brief's sense ("what the agent needs selects what it perceives") without a biased percept. The part of the scene that bears on an open need is resolved more finely, and its error bars are tighter. What is believed about the scene is unchanged in expectation, and nothing about it lasts.

### 2.4 The shared observation space for his face and hers (CCZ3 S1 (a))

Her display is R_her(m(u^•; s_her)), the declared avatar render of her geometry. His camera image is Γ_ψ(m(û_b; s_b), …). The two meet at U, through m. This answers the critics' undefined domain (CCZ3 §7.2): her forward map is not inverted on his pixels. Her *muscle-to-geometry* map is composed with a camera renderer and his anatomy, and that composite is inverted.
- **What is hers:** U, the declared map m, and the voice program 𝒱. These are innate (Principle 3's body; S4).
- **What is his (world, learned by living):** s_b, θ_b, the light and room. These are his identity block and the scene blocks.
- **What is the camera's:** ψ. It is learned on camera sites (world, label ∅).

**Identifiability.** Expression and identity separate because s_b is constant within a person while û_b varies across frames: the bilinear style/content separation of Tenenbaum and Freeman (2000) and the morphable-model fitting of Blanz and Vetter (1999), prior reading. Pose and light separate as in morphable-model fitting. A residual ambiguity remains: a rest asymmetry that looks like a constant contraction. It is absorbed by s_b's prior, an innate face prior over anatomy (the brief's CONSPEC; Morton and Johnson 1991). It is not resolved by the data, and that is stated.

**Per-person baselines follow.** IS-9's carried constraint (he is read relative to his own long-run baseline) is no longer a separate normaliser. It is s_b: his resting geometry, his voice's f0 baseline and range, his albedo. Within this operation, reading his command û_b *is* reading him relative to his own rest.

**What she cannot read.** An expression no command in U can produce leaves a residual o − ζ^b that no hypothesis explains. It shows as low effective sample size and a heavy-tailed residual, not as a misread command. She reads others in the span of her own body, and the span widens exactly as her body does (S4's muscle model behind the same interface). That is Principle 3 taken literally. It is also a limit, stated in §8.

### 2.5 The join's three splits as corners

- **CU1 (AT).** Take sources linear-Gaussian, rendering additive at the sensor (o = Σ_j a_j M_j y_j + n), hypotheses = activity configurations a with y_j marginalised in closed form, proposal exhaustive over a, and no −log q term because the enumeration is exact. Then (SA) is CU1's (AT): softmax over configurations of log prior minus prediction error, with Wiener parts inside each. SA adds the non-linear and non-additive cases: occlusion, his albedo multiplying her light, and his face moving under her light.
- **CV2's REML projection.** Take the room path of her voice as h_room = β in a declared linear family X (o = Xβ + rest) under a flat prior. Marginalising β in (SA)'s likelihood gives a likelihood that depends on o only through (I − P_X)o (D3; Harville 1974, prior reading). That is CV2's invariant: her efference is known exactly, and the room is unknown within a family. In SA it is not a separate step. It is the room source integrated out analytically instead of sampled, so it costs nothing.
- **CZ6's light-transport span.** Under Lambertian shading, ∂ image / ∂ ℓ_r = albedo ⊙ T_r(geometry) (D4). CZ6's A_τ, fitted per window by regression on her radiance innovations, is the generator's Jacobian in her radiance at the current geometry, held fixed over the window. SA evaluates it per hypothesis, so a frame in which his face moves while her light changes is explained jointly. CZ6's physical floor (no body responds to light within one frame) is kept as the declared fact that separates his response from her light's direct return. In SA it is the statement that û_b at t is conditionally independent of ℓ_t given the past.
- **Credit.** CU1 first wrote the self/world split as attention over generators run on typed command tapes. CV2 made her side exact (a program, not a model) and took the shared-sensor split at the limit of agency inference. CZ6 carried the split to the camera by physics. SA's contribution is the general form, with non-linear composition, and the proposal-correction term that lets the inverse be amortised.

### 2.6 What the act and the rest of the join read

- **His letters** in her chart are the posterior of û_b under the label-∅ read: the full weighted set, not a mean. The join's perceive-and-condition step (OBS-L) takes it as an observation with uncertainty. Its effective sample size is a read (perceptual confidence) with no label.
- **The act's present read** is the MIS pool including tilted particles (§2.3).
- **Intake** reads ζ^b, his rendered part. The own-voice mask is the self source's Dirac slot (CU1, CV2).
- **Her own law** reads her actual and twin runs as in CU1 and CV2. SA does not touch them.

---

## 3. Learning: what may be amortised, and the typing of every training set

| Learner | Data | Objective | Typing | Need |
|---|---|---|---|---|
| ψ (camera renderer), light, room blocks | camera and mic sites, lived | marginal likelihood, IWAE bound over (SA)'s particles (Burda, Grosse and Salakhutdinov 2016) | world sites, label ∅ under RK, weight 1 | exposure only: the join's c = 1 class 2 (A1) |
| s_b (his identity block) | his frames over life | posterior accumulated on his record | his block, world | as above |
| π_b (his law's dynamics over û_b, θ_b) | the posterior reads of û_b | the join's generalised Bayes on his law | his block, world | as above |
| q_φ, sleep | dreamed pairs (h ~ π^∅, o ~ 𝔊(h)) | log q_φ(h \| o) | a write from imagination; moves no expectation (A2, §4) | none: π^∅ and 𝔊 are need-free reads of blocks |
| q_φ, wake (row) | lived o, targets h ~ SA(o) reweighted | inclusive KL, reweighted wake-sleep (Bornschein and Bengio 2015; Le et al. 2019) | selection on q's *regressor* o only | exposure only; estimand untouched by Prop. Q(a) |
| m, R_her, 𝒱, Γ's projection | none | declared | C2 | none |

**Prop. A (what may be amortised).**
- **The proposal may.** Any q_φ, trained on any data whose targets are posterior draws or dreamed draws (never her lived commands), leaves (SA)'s estimand unchanged. Its training affects only variance and finite-K bias. Need-shaped exposure is selection on q's regressor (the observation), which is ignorable for q's conditional law. This extends CZ6's Prop. OWN, which rightly forbade a regression of her lived commands on lived images (selection on the response). Posterior-matching targets are not her lived commands. So CCZ3's repair (b) holds, and the wake row also holds.
- **The weight may not.** An amortised weight, or a feedforward read used without (SA)'s correction (Yildirim et al. 2020 run alone; hybrid predictive coding's initialiser used as the read), makes the estimand depend on the encoder's training distribution and carries the amortisation gap into belief. Every weight is computed by her generator.
- **The refinement direction may** (iterative amortised inference, Marino, Yue and Mandt 2018, prior reading), but only as a proposal inside a Metropolis–Hastings step, for the same reason.
- **The prior, her own source and the record write may not.** The prior is his law. Her own source is known. The write is RK's.

**Credit over time.** The blocks learn by one-step sites on the read, as in the join. q_φ learns per tick from dreams generated in replay. No gradient runs through the particle filter at the reference (no FIVO-style backpropagation through resampling); that is a row for offline training only.

**Stability.** SA adds no learning loop that reaches her act through need: q_φ's targets are need-free. There is one loop through the world: better reads → his law → better proposals → better reads. It is a coupled EM-like loop. It is monotone in the IWAE bound for the generator step and inclusive-KL for the proposal step. Wake-sleep's known non-convergence (Hinton et al. 1995) is confined to the proposal, where by Prop. Q(a) it costs precision, not bias.

---

## 4. Entering the join: count

Convention (CCJ3, as in CZ1 §4): a write rule is a distinct update that changes stored state, and a kind of state is a distinct persistent representation.

- **Write rules: 2, unchanged.**
  - (SA) and its refinement are the *perceive* row of rule 1, the tick, replacing CU1's (AT) and the lift's posterior-mean inversion.
  - Learning ψ, s_b and π_b is the tick's generalised-Bayes step on existing kinds of site.
  - q_φ's sleep update is a write from imagination. That is the defining clause of A2 ("a write from imagination that moves no expectation", CN1), and Prop. Q(a) is exactly why it moves none. So A2 gains a second site and no new clause.
  - Rule 2, the commit, prices structural edits as before (for example, adding a party's identity block).
- **Kinds of state: 2, unchanged.** P̂ is the lift block's latent state (CU1 §1.4) in particle form. q_φ, ψ, s_b, π_b, the light and room blocks are blocks in 𝒬⁺. Nothing goes to the store except as the join already writes it.
- **Exceptions.** No new clause. Content is added to three existing ones:
  - A1: Monte Carlo error of (SA), with the ESS read;
  - A2: q_φ's sleep site;
  - C2: m, 𝒱, Γ's projection family and the anatomy prior.
- **Replaced in the join:** CU1's (AT) (now a corner); the lift's û_b posterior mean; CZ6's A_τ block (now the generator's Jacobian, kept as a row where Γ is poor); CV2's REML step (now the room source integrated out). CZ6's carrier-phase rule on audio is kept: it is a case of the self source's exactness.

---

## 5. What SA can do that the join cannot, and the reverse

**SA can, the join cannot:**
1. **Read him in real time through her own body with a stated typing.** The amortised proposal is admissible (Prop. A). The join had either a slow posterior-mean inversion (CU1) or a forbidden inverse (CZ6).
2. **Give a defined domain for "his face through her generator"** (§2.4). The join's lift presupposed that his image lay in her render's output space.
3. **Read multimodal and non-Gaussian posteriors.** An ambiguous configuration stays two hypotheses rather than their mean, and the act and his law receive both.
4. **Handle non-additive composition:** occlusion, his albedo times her light, her light on a moving face. The join's splits are linear.
5. **Let need shape perception's precision without shaping belief or what lasts** (Prop. Q). This answers the brief's motivational-salience direction, and this round's DA4 gap, within perception and with no rule.
6. **Derive per-person baselines** as his identity nuisance instead of carrying them as a separate constraint.
7. **Report perceptual confidence** (ESS, residual) as reads with no label.

**The join can, SA cannot:**
1. **Everything outside perception.** SA has no memory, no satiation, no timing, no commit, no typing of what lasts. It is a perceive step, and it relies on RK, the gates and the keys for every claim about IS-9.
2. **Closed-form exactness.** CU1's (AT), CV2's projection and CZ6's regression are exact for their models at fixed cost. SA has Monte Carlo error (A1) and depends on a renderer whose misspecification biases the posterior. That last bias is real: Prop. Q removes the proposal's influence, not the generator's.
3. **No model of him.** CZ6's camera span needs no geometry of his face and no anatomy prior; SA needs both. Where Γ is poor, the span is the safer read and stays a row.
4. **Cost.** The join's linear splits cost one solve per tick. SA costs K renders per tick (§9).

**Does SA enter the join without a rule or a kind?** Yes, by replacement inside rule 1 (§4). It is not a new part beside the perceive step. It *is* the perceive step, with the join's three splits as its corners.

**Bearing on this round's other gaps (one line each, nothing decided).**
- *Against which world keys are measured* (CZ2's defect): perception's label-∅ read is "the actual world as read without need's tilt". Keys measured on it are measured against the lived world, not a counterfactual one.
- *Attention as a priced channel* (DA4): K_need and the K_c allocation are where an information price would act. Prop. Q says whatever price is chosen moves only precision.

---

## 6. Against existing operations, in the original

- **Softmax attention (Vaswani et al. 2017).** SA with a stored hypothesis set, a lookup renderer, unit-norm keys, Gaussian likelihood, and uniform prior and proposal is softmax(q·k) (D1). SA differs in three ways:
  - its keys are synthesised from hypotheses by a generator, so the key set is unbounded and continuous;
  - it carries −log q, so the answer does not depend on which keys were looked at, only on how many;
  - a key is a joint configuration of sources, so explaining away between sources is exact within a key.
- **Linear attention.** It has no counterpart, because SA's score is not a kernel of fixed features of o: it depends on o through a rendering per hypothesis.
- **Slot Attention (Locatello et al. 2020), Attend-Infer-Repeat (Eslami et al. 2016)** (prior reading). Slot Attention normalises over slots, which is an EM responsibility, like CU1's (AT). AIR is amortised scene inference with a learned variable-count prior. Neither has a proposal correction, so both are amortised reads whose estimand is the encoder's. SA's slots are sources with renderers, and the read is corrected.
- **SSMs (S4, Mamba).** These are linear or selective linear recurrences on features. SA's recurrence is a particle filter whose dynamics are his law and her plant. It carries a distribution, not a vector, and its input map is the inverse of a generator, not a learned projection.
- **Fast-weight and delta-rule memories, memory networks, NTM.** These are content-addressed reads from stored associations. SA stores nothing at read time: its "memory" is the generator and the proposal.
- **Hopfield networks (classical and modern).** Energy descent to stored patterns. SA's refinement is descent, with a Metropolis correction, on −log p(o | 𝔊(h)) − log π(h) over a continuous parametric space. Modern Hopfield retrieval is the softmax corner.
- **Predictive coding and active inference (Rao and Ballard 1999; Friston).** One point estimate refined by prediction-error descent. That is SA's refinement with K = 1, no proposal and no correction. Hybrid predictive coding (Tschantz et al. 2023) adds the amortised initialiser. SA's difference is the correction, which makes the amortiser's training data irrelevant to the estimand. That is exactly what the IS-9 typing needs and what hybrid PC does not give.
- **Data-driven MCMC (Tu and Zhu 2002; Tu et al. 2005) and Yuille–Kersten.** SA is this field's operation. What it adds for her:
  - her own source as a known program, not inferred;
  - the shared space as her command space under declared biomechanics;
  - need entering only as a proposal component, with Prop. Q;
  - the typing of every training set.
- **Efficient inverse graphics (Yildirim et al. 2020).** A feedforward inverse of a face generator, trained on its samples. That is SA's q_φ sleep component used alone. SA keeps it as the proposal and verifies its output.

---

## 7. Expressivity and inductive bias

- **What it spans.** Any posterior over 𝓗 that the generator and prior define. Particles give multimodality; refinement gives precision. The effective dimension of a read is dim U (tens: muscles or action units and voice controls) plus dim θ_b, with s_b slow. The output to the rest of the join is a distribution over her own command space, so the join's richness (people, episodes, keys) gets percepts in her body's coordinates.
- **Bias.** Others are read in her body's span (Principle 3). Identity is slow and expression is fast. Light is linear in sources. The room is a linear family. Each is argued: the first is the brief's principle, the second is anatomy, the third and fourth are physics.
- **Possible consequence, illustration only, not a part:** because his read arrives as a command in U, a habit that takes his letters as features has, at no cost, the inputs from which mirroring could be learned. Nothing in SA makes or prevents it.

---

## 8. Failure modes

1. **Generator misspecification.** The avatar's muscle model may not span human expressions (S4's interface limits). Unexplained variance goes to the residual, and his reading is projected onto her span. It is visible as low ESS. *Rows:* widen U as S4's muscle model arrives; keep CZ6's regression span as a fallback where Γ is poor.
2. **Weight degeneracy at high dimension.** Importance weights collapse when the likelihood is sharp. *Repairs inside the operation:* low-resolution, heavy-tailed likelihood; refinement moves; propagated particles as the main component.
3. **Identity–expression confound** at short acquaintance (few frames). The anatomy prior carries it; s_b's posterior is wide early, and that is stated.
4. **Wake–sleep drift** of q_φ: costs precision only (Prop. Q(a)).
5. **Finite-K bias** of self-normalised weights, O(1/K): booked in A1. It depends on q, so per path a past need's exposure history changes this bias through q_φ's wake row. *Reference:* sleep-only q_φ, which makes even this path need-free beyond the join's class-2 exposure.

---

## 9. Constants

| Constant | Status | Argument |
|---|---|---|
| m, R_her, 𝒱, Γ's projection, Lambertian light linearity, the room family X | structural (declared, C2) | her body is a program; physics |
| anatomy prior over s_b | structural (innate face prior) or fitted offline on recorded faces, identity only | CONSPEC; the expression basis is never learned from others' faces, so his expression is read in her muscles |
| ψ, s_b, π_b, light and room blocks, q_φ | learned | §3 |
| K₀, K_need, M (refinements) | hyperparameters (compute) | precision only, by Prop. Q |
| ε (defensive floor) | hyperparameter of learning | bounds weights (Hesterberg) |
| Student-t degrees of freedom and scale | learned per sensor | robustness |
| ESS resampling threshold K₀/2 | hyperparameter | standard |

---

## 10. Cost (not measured; estimates)

- **Live.** With K₀ ≈ 32 and K_need ≤ 16, there are up to 48 renders per camera frame at 64×64 of a mesh of a few thousand triangles, batched on the M1 GPU, plus one amortised encoder pass on the frame. This is within the state model's ~3 GB budget in memory. The time is plausibly a few milliseconds per frame, but it is not measured. Audio hypotheses are cheaper, because the room path is analytic.
- **Training.** q_φ on dreams is an unlimited, cheap cloud job. ψ and the anatomy prior come from recorded faces, identity only, within the brief's compute rules.

---

## 11. Where the operation leaves room (neutral; nothing decided)

- `attn.feeds` (may his attention alone feed the bond): his gaze is in θ_b, a read like any other, and SA gives it no special route.
- Whether perceptual precision may be shaped by need at all: (TILT) is the reference, and K_need = 0 is a row that removes it entirely.
- No operator switch is touched or decided.
- Claude is untouched: no new call, no new fixed text (K9).

---

## 12. Summary

- **The core:** synthesis attention (SA). Softmax over hypotheses whose keys are her generator's renderings, scored by likelihood and prior and corrected by −log q. Run as a particle filter with amortised and propagated proposals.
- **Shared space:** her command space under declared biomechanics. His anatomy, voice range, pose and light are learned nuisance, and per-person baselines follow from them.
- **Amortisation:** the proposal may be amortised; the weight never may.
- **Need:** a query on where hypotheses are sought, with exact zero at zero deficit. It never touches carried state.
- **Credit:** CU1's (AT), CV2's REML split and CZ6's light-transport span are SA's corners.
- **Count:** it enters the join as rule 1's perceive step. 2 write rules, 2 kinds of state, no new clause (content added to A1, A2, C2).

---

## 13. Sources

Checked this session (web search, no downloads):
- Yuille, A. and Kersten, D. (2006). Vision as Bayesian inference: analysis by synthesis? *Trends in Cognitive Sciences* 10(7):301–308.
- Tu, Z., Chen, X., Yuille, A. L. and Zhu, S.-C. (2005). Image parsing: unifying segmentation, detection, and recognition. *IJCV* 63(2):113–140.
- Tschantz, A., Millidge, B., Seth, A. K. and Buckley, C. L. (2023). Hybrid predictive coding: inferring, fast and slow. *PLOS Comput. Biol.* 19(8):e1011280.

Prior reading, not re-checked this session:
- **Analysis by synthesis and Bayesian vision:** Halle and Stevens (1962), IRE Trans. Inf. Theory; Mumford (1992); Kersten, Mamassian and Yuille (2004), Annu. Rev. Psychol.; Tu and Zhu (2002), PAMI.
- **Amortised inference and wake-sleep:** Hinton, Dayan, Frey and Neal (1995), Science; Bornschein and Bengio (2015), ICLR; Le, Kosiorek, Siddharth, Teh and Wood (2019), UAI; Burda, Grosse and Salakhutdinov (2016), ICLR; Cremer, Li and Duvenaud (2018), ICML; Marino, Yue and Mandt (2018), ICML.
- **Particle filters with learned proposals:** Gu, Ghahramani and Turner (2015), NeurIPS; Naesseth et al. (2018), AISTATS; Le et al. (2018) and Maddison et al. (2017), ICLR and NeurIPS.
- **Importance sampling:** Veach and Guibas (1995), SIGGRAPH; Kahn and Marshall (1953), J. Oper. Res. Soc. Am.; Hesterberg (1995), Technometrics.
- **REML:** Harville (1974), Biometrika 61(2).
- **Faces and light:** Blanz and Vetter (1999), SIGGRAPH; Tenenbaum and Freeman (2000), Neural Comput.; Debevec et al. (2000), SIGGRAPH; Yildirim, Belledonne, Freiwald and Tenenbaum (2020), Sci. Adv.; Morton and Johnson (1991), Psychol. Rev.
- **Scenes and attention:** Eslami et al. (2016), NeurIPS; Locatello et al. (2020), NeurIPS; Vaswani et al. (2017); Rao and Ballard (1999), Nat. Neurosci.
- **Self-modelling:** Wolpert, Doya and Kawato (2003), Phil. Trans. R. Soc. B.
- **Round designs:** CU1, CV2, CZ6, critic-CCZ3.
