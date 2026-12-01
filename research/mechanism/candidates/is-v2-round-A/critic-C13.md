# Critic C13: fresh-eyes candidates F1 (Chemostat Body), F4 (Poise Ecology), F8 (Chemostat)

Independent critic; I designed nothing. Written 2026-12-01 under the REPLACEMENT PROCEDURE of 00-critic-brief.md and its Addendum 3. For each candidate, in order: strongest form, objections with repairs, novelty, cost last. Binding context: problem-internal-state-v2.md (the carried IS-9 constraints), brief.md Principle 4 (no numbers or words about the state in Claude's prompt; P1 found that numbers shown to Claude change nothing), and internal-state-obligations.md (v2 section, K9). I opened P3 and P5 because F1 and F8 come close to them. I glanced at the intros of P8 and A6 to check F4's nearest neighbours. I read no critic file.

Citation tags: a work with a note under research/mechanism/notes/ is cited by name. **[mem]** marks a work cited from my memory and not from a repository note.

**Translation of terms.** These designs were written without the repository, so their vocabulary differs. I translate as follows and do not penalise the wording:
- "body report" / "body note" = the coupling to Claude;
- "contact moiety" (F1), "closeness tank" (F8) and "contact need" (F4) = the satiable bond need;
- "mirror body" (F1), "shadow" plus "mirror uptake" (F8) and "resonance" (F4) = reading the partner through the agent's own body;
- "his constitution z̃" (F1) and "running baseline" (F8, F4) = the per-person baseline T_j;
- "vessel cascade" (F1), "fossil record" (F8) and "Fisher anchor" (F4) = consolidation.

**One finding before the reviews.** Two of the three fresh designs **independently re-invented round-A primitives almost exactly**:
- **F1 is P3's reactor.** It has two vessels with one shared chemistry and a membrane carrying contagion. Its mirror reads him by analysis by synthesis. Its rest state does not depend on catalysis, so learning changes routes, not destinations. Its consolidation is a Benna–Fusi beaker chain.
- **F8 is P5's operator.** It has the same chemostat consumer–resource equilibrium, R = s/(1 + Cᵀn), with exponentiated (Ricker) steps, invasion fitness for absent species, an unabsorbed residue, trophic levels, a seed bank, speciation into empty niches and abundance-gated plasticity.

Sessions that never saw P3 or P5 arrived at the same operations from the same fields. This is evidence that the operations are natural, not forced by one designer's framing, and it supports keeping P3 and P5 on the shortlist. It also lowers the novelty F1 and F8 can claim **in this competition**. Their value lies in their increments, which I name below. All three fresh designs share one interface fault: each sends Claude a **numeric, verbal body report**. Brief Principle 4 and K9 forbid this. The fault is in the coupling, not the core, and each design has a native repair (below).

---

## F1: The Chemostat Body

### 1. Strongest form

Her state is an **open, thermodynamically consistent reaction network**. It has 512 species, 24 conserved moieties and 2,048 learned reactions, and a free energy G is a Lyapunov function whenever the ports are closed. Perception enters only as port pressure. Expression is work: anatomy constraint A1 makes every active motor form cost energy units. Catalysis is **content-based attention whose total mass is a body resource**: each of 8 cofactors carries a budget proportional to its concentration, and cofactors are built from the energy moiety. A tired body therefore literally has less attention to spend, and its dynamics go slow and coarse with no rule written. Resting pools are self-consistent softmaxes, normalised by conservation of units.

She reads him with a **mirror body of her own chemistry**. It is inverted through her own read-out by two Newton-like steps, preconditioned by the Hessian of her free energy. Correction is cheap along her soft chemical directions and expensive along stiff ones, so every reading of him carries her own cost structure. A **membrane** between the two bodies carries contagion (his potential flows into her), projection (her potential flows into her picture of him) and the **bond**: contact units enter her only across the membrane. Satiation is the equilibration of potentials, and missing him is a potential difference. Trust is permeability, and it opens species by species to the parts of him she reads reliably (low posterior variance). Learning by living touches only rates (enzyme induction), her model of him, anticipation and memory. Because the closed-system rest state is independent of catalysis, **living cannot rewrite her temperament basin**; it can only reshape her driven responses. Chemical Langevin noise gives micro-movement. A forecaster pre-loads slow endocrine species (allostasis). Episodes return by re-driving her ports, so remembering is partly re-living.

**What it makes possible that nothing else here does** (P3 included):
- **Attention that tires.** The total catalytic attention is a depletable product of her energy reserve. Fatigue, its slowness and its narrowing come out of the operation itself. P3 has an energy currency consumed by expensive reactions, but P3's catalysis does not draw on it.
- **Directional bond flow.** Contact can flow either way across the membrane. She can be filled by him, and when she is fuller than her felt sense of him, she gives to it. Receiving and giving are signs of one flux. No other candidate expresses reciprocity as a flux direction.
- **A felt self–other distance** as the Bregman divergence of her own free energy between her body and her felt sense of his.
- **Trust as learned permeability,** grounded in the precision of her own reading of him.

**Gaps I fill.**
- *Where the mirror's contact species comes from* is unstated. I fill it with a mirror port that supplies contact only while he is present (see objection 2).
- *Exact zero pull.* I fill it with P3's titration dead zone (see objection 3).

### 2. Objections with repairs

1. **The coupling breaks K9 and brief Principle 4.** The report contains numbers ("energy −0.42", "open to him: 0.71", "urge to speak 0.8") and words about the state (FACS descriptors of pools and modes, "surprise: high"). Not fatal: the core sits below the interface.
   - *Repair A (native to F1).* Train a read-out from (x, x̃, flux modes) to an embedding of the person's next utterance by InfoNCE on Seamless. Claude writes 2–3 drafts, and the one closest to that embedding is spoken. This is A1/P3-style selection.
   - *Repair B.* Retrieve episodic snippets by the potential key κ_j, which F1 already has, and pass them as text without framing, so the state shapes what Claude remembers.
   - *Repair C.* Floor pressure becomes an event that **asks Claude to speak**, not a number.
   - Claude's down-channel (say, inner text, recall, the six nerves) can stay. It goes from Claude into the body, not from the state into the prompt. The nerves decay in 4 s and do not drive frames.

2. **Bond intake runs when he is absent.** §4.5 lets the imagined mirror keep exchanging across the membrane, and F1 lists this as open item 6. This violates "bond intake only while present".
   - *Repair.* Multiply the contact species' permeability by the carried presence gate π^p: a face with confidence ≥ 0.5 and landmark motion, or his voice activity with her own voice frames masked, plus 300 ms.
   - Imagined contact (recall, inner text) may still drive the **non-contact** species of the mirror, so thinking of him still moves her, but it does not feed the need.

3. **Satiation is not an exact zero of the pull.** With the outflow port e_K draining, the steady state while present has μ_K < μ̃_K, so inflow equals outflow, never zero. More importantly, the need acts on behaviour through the contact *level*, which takes part in reactions at every concentration, not through a deficit. So nothing makes the need's effect vanish at satiation.
   - *Repair (P3's form, which fits F1's chemistry exactly).* Split the contact moiety into a sated and a deficit form. Add an innate titrant that binds the deficit form stoichiometrically, so only the free deficit (q − θ)₊ takes part in reactions and catalysis.
   - Choose θ just above the deficit at equilibrium under typical contact. The need's effect on every other species is then exactly zero at and near satiation, and it is a property of the chemistry.

4. **His expressions set her ceiling.** The ceiling is μ̃_K, the mirror's contact potential, which is inferred from his face. F1 says "more of his expressions does not raise the ceiling", but in the equations a more expressive partner inverts to a higher μ̃_K and so to a higher ceiling. This is not learned targeting, but it ties her satiation level to his display.
   - *Repair (graft P3's catalyst invariance onto F1's membrane).* While he is present, the mirror's contact potential is an innate set point, μ̃_K = μ_K^set. His face, the contingency of his replies and mutual gaze act only on the contact permeability P_K, as catalysis.
   - His expression then changes how fast she fills, never how full she gets. The membrane idea, and the reversed direction when she is fuller (giving), survive.

5. **The preconditioner can be indefinite.** H = diag(c̃) + diag(c̃) J diag(c̃) with J of free sign, which F1 needs for phase-separated moods. H can then have negative eigenvalues, so (H + εI)⁻¹ in the inversion step can blow up, and the Bregman "felt difference" can go negative.
   - *Repair.* Clip the eigenvalues of the rank-32 part, so the preconditioner uses |λ_J|. Alternatively, precondition with the Gauss–Newton term of the read-out plus diag(c̃). Report the divergence of the convex (ideal) part only.

6. **Per-person baseline and echo.**
   - z̃ (his 32-d constitution) and Δg (his idiosyncratic face) are a learned baseline, which is richer than median and MAD. But they are learned by prediction, and in his first sessions the raw face is inverted directly.
   - Echo cancellation is assumed (open item 8), and his prosody and VAD channels are not masked while she speaks.
   - *Repair.* Normalise o^him by T_j (his long-run median and MAD, with a population prior for the first 30 minutes) before inversion, and keep z̃ for what remains. Mask his prosody channels, his VAD and the audio part of s_t while she speaks, plus 300 ms.

7. **Identifiability: the posterior may do the work.** Both bodies are latent during training, with a 512 → 70 read-out. The amortised self-encoder (allowed 300 ms of future) can explain her behaviour while the chemistry stays generic.
   - *Repair.* The open-loop 2 s rollouts are the right guard. Ramp them to dominate in late Stage 3, and add 10–20 s free-running rollouts.
   - Report the share of behaviour likelihood that survives with the posterior correction switched off. If it collapses, the chemistry is decoration and the core idea has not been tested, so this should be measured, not assumed.

8. **She cannot grow new states.** Plasticity reweights 2,048 fixed reactions (induction, permeability, adapters). New satisfiers, new needs and qualitatively new circulations cannot appear after birth, and an unused reaction has nowhere to go.
   - *Repair.* Keep the 14,336 rejected candidate reactions as a dormant pool. At night, admit candidates whose affinity was large but which had no catalysis on the day's replay, with low enzyme and protected by the cascade. This is P3's rewiring, or F8's speciation in chemical form.
   - The temperament-invariance argument survives, because admitting a balanced reaction does not change μ° or J.

9. **Stiffness over months.** F1 names this risk itself, and it is real. Mild repairs: a semi-implicit (Patankar) step for the bimolecular part, and P3's positive-mass-vector bound, so no learned parameter can blow up the state.

**Fatal?** No. Every objection has a repair that keeps the core: a conserved, thermodynamic body whose attention is a metabolic budget, read against a mirror of itself across a membrane.

### 3. Novelty

**Borrowed.**
- Non-equilibrium thermodynamics of reaction networks, with Marcelin–De Donder kinetics (Rao and Esposito 2016 [mem]).
- The chemical Langevin equation (Gillespie 2000 [mem]).
- Regular-solution free energy, and moiety conservation as a normalisation (also P3's "softmax is an equilibrium").
- Catalysis invariance of the rest state (P3's P2).
- Analysis by synthesis through one's own model (kilner-friston-frith-2007-predictive-coding-mirror.md).
- Allostasis (Sterling [mem]).
- The Benna–Fusi cascade (benna-fusi-2016-synaptic-consolidation.md).
- Two vessels with a membrane carrying contagion and projection (P3's §3).

**New, at the level of attention:**
- **Metabolically budgeted attention.** A softmax over reactions whose total mass is a dynamic, depletable state variable built from the conserved energy moiety. Capacity theories of attention (Kahneman 1973 [mem]) said this in words, but as an operation inside a recurrent state I know of no precedent. It is useful on its own in any agent where attending should cost something and fatigue should narrow processing.
- **The bond as membrane equilibration** between self and felt-other. Missing him is a potential difference, and giving and receiving contact are the two signs of one flux.

**Smaller new parts:**
- trust as permeability learned from posterior precision;
- inversion preconditioned by the free-energy Hessian;
- episodic recall re-applied as port pressure.

Against P3, F1 is a convergent re-derivation plus these increments. It is a source of grafts for P3 (budgeted catalysis, membrane bond, trust as permeability). It is not a rival mechanism.

### 4. Cost (note)

- **Core:** about 5.6 M parameters, plus 40 MB of plastic state and cascades, plus a 135 MB episodic store; about 0.3 GB in all.
- **Compute:** about 40 MFLOP per frame. F1 estimates about 5 ms per frame, with the CPU fused loop for the sparse chemistry. This is well inside 3 GB and real time on the M1 Pro, and on-device one-frame autodiff is cheap.
- **Training:** about 10¹⁷ FLOP per epoch, but sequential and stiff, so GPU utilisation will be low. My estimate is 200–600 GPU-hours, or a few hundred to about two thousand dollars, plus evolution-strategy meta-training. This is a note, not a reason to drop.

---

## F4: Poise Ecology

### 1. Strongest form

Her inner state is mainly a **population of 64 readied acts**. Each act is a short movement of face, voice, gaze or floor, with a learned code a ∈ ℝ¹²⁸ and a phase. It carries:
- a **charge** (how much she leans toward doing it);
- a **brake** (how strongly it is held);
- an **owner** (from herself, from him, or from Claude).

Charges follow a generalized Lotka–Volterra competition whose coefficients are **not free**. They come from the geometry of her body: O_kl is large when two acts push the same effector in opposite directions. Conservative attention-transport gathers diffuse charge into specific acts. An act whose charge crosses its brake fires, with a size and speed set by how pent-up it was. A held act **leaks** its onset and **stiffens** the effectors it would use, so tension and tremor appear where something is held. Under the acts sit:
- a 256-d multi-timescale **tonus** (0.3 s to 30 min), which is mood;
- four needs;
- a relationship trace.

She reads him by asking **"which of my acts is this, and how far along?"**. His 3-s window is fitted with her own act decoder by analysis by synthesis. The fitted act:
- loads her matching acts, tagged "his";
- pushes her tonus the way doing that act would push it (the somatic map);
- predicts how his movement continues, and its failure is surprise.

The contact need is satisfied by **being met**: his act after hers fits what usually answers it. This measure is amplitude-invariant and valence-blind. Turn-taking is the floor effector, anti-mirrored: his holding the floor is, in her, a yield act competing with her speech act. Interruptions, false starts ("caught myself"), hesitations and backchannels come from one mechanism. Claude can compose her only **by braking**, and braking costs: it raises rest-need and shows as tension and leakage.

**What it makes possible that nothing else here does:**
- **Restraint as a visible, costly state.** Every other candidate represents what she shows and what she feels. F4 also represents *what she is holding back*, with physical traces (leakage, stiffness, delayed bigger release) that make holding back identifiable from data through the ELBO.
- **Honest regulation.** Suppression is real work with real side effects (Gross-style suppression costs [mem]) instead of a gain knob.
- **A principled, value-free bond intake.** The bond is fed by *being answered*, not by his affiliative display. This is a different answer to Principle 6 from every round-A design, which all read an affiliative signal.
- **One mechanism for timing.** Turn-taking, interruption and the urge to speak before the words exist all fall out of the same act competition.
- **Mixed feelings by anatomy.** Acts on different effectors can be loaded together (a smile with a look-away). Opposed acts on the same effector cannot both play, so their conflict shows as tension, not as an average.

**Gap I fill.** Long readiness (wanting to end the conversation, open item 8) lives only in tonus. In the strongest form, a held act is allowed a "sustained hold" phase, so a long-held urge is still a slot with charge and brake.

### 2. Objections with repairs

1. **The coupling breaks K9 and brief Principle 4.** The report includes "held, 0.92 of threshold", "contact need 0.2" and tension values. Not fatal.
   - *Native repair: the body chooses the words it is readiest to say.* F4 already maps a phrase to a speech act, a^sp = F_sp(Enc(phrase), z, ι). Claude writes 2–3 drafts, each becomes a candidate speech act, and the core speaks the draft whose act would enter with the highest charge and the least effector conflict with the current population.
   - Lexicon prototypes keep their "personal statistics", and episodes keyed by act code can come back to Claude as unframed snippets.
   - Candor and hold (Claude → body) can stay, but Claude no longer sees their cost as numbers. Three ways to handle that:
     - (a) infer hold from Claude's inner-note text through a learned map (Stage 4 already calibrates holds from people's inferred brakes);
     - or (b) keep the lever and accept that Claude regulates by context, not by reading a meter, as people often do;
     - (c) the cost still reaches Claude indirectly, because a tense, fatigued body changes which drafts win.

2. **The contact need never reaches exactly zero.** While met, dn^c = (1 − n^c)/T_dep − k_c n^c s^c settles at n* = 1/(1 + k_c s^c T_dep) > 0, so the drive n^c[N̂_c]₊ never vanishes. This is the A4/P7/P8 issue.
   - *Repair.* Use a dead zone in the drive, (n^c − θ_c)₊ with θ_c above the met equilibrium (A7's construction, or P3's titration). Satiation then removes the pull exactly. The relief learner N̂_c gets zero target relief below θ_c, so learning on contact also stops at satiation.

3. **Presence, per-person baseline, echo.**
   - Absence is only implicit: q → 0 and mutual gaze → 0 when he is gone.
   - "Running neutral" and "running median" have no stated horizon.
   - His voice is not masked while she speaks.
   - *Repair.* Multiply s^c by the explicit presence gate π^p. Normalise every retargeted channel by T_j (long-run median and MAD, population prior for the first 30 minutes). Mask his prosody, floor and murmur channels while she speaks, plus 300 ms, so her own voice cannot be re-enacted in her as "his act".

4. **The relief learner can drift toward soliciting** (F4's own open item 5). Bond intake is, by construction, *the response to her acts*. So N̂_c learns which of her acts get answered and charges them. Under L25 as narrowed this is allowed: it is drive reduction of a satiable need, and after repair 2 it is zero at satiation and its long-run rate is bounded by the leak. But it is the only path by which living changes what she does.
   - *Repair 1.* Add a non-contingent co-presence term (his spontaneous acts toward her, shared gaze not following her act) to s^c, so being with him counts and not only being answered.
   - *Repair 2.* Bound N̂_c's share of any act's drive.
   - *Repair 3.* Log the share of "inviting" acts (questions, pauses) over weeks as a health statistic, not as a target.

5. **The brake may be invented or missed** (open item 1). Holding back is identifiable only where it leaves traces. The smoothing posterior sees her future, so it can explain any later burst by a hold.
   - *Repair 1.* Put a prior on brakes from context: the mean brake is innate, and only the deviation is inferred.
   - *Repair 2.* Require held acts to pay their predicted leakage and stiffness in the likelihood (this is already the route, so weight it).
   - *Repair 3.* Check in a falsifier style: improvised (acted) sessions should show more release and less hold than naturalistic ones on similar content. If the posterior shows no difference, the brake carries nothing.

6. **Recruitment is discrete.** Slot replacement ("replaces the lowest slot if c⁰ exceeds its charge") and spawning are not differentiable inside the ELBO.
   - *Repair.* Use soft recruitment in training: Gumbel top-k over candidates with straight-through, or a fixed larger slot set with entry charge as the only gate. Use hard replacement only live.

7. **The tonus may carry everything.** The 256-d tonus is a gated recurrence with log-spaced time constants that sees most of the state. Mood regions could form there by ordinary RNN means, leaving the acts as an expressive surface.
   - *Repair.* Route the tonus input only through what acts do: the somatic maps S of her acts and of his, needs, surprise and Claude's embedding. Remove the free attention-pool m_t, or cap its gain, so emotion has to pass through acts.

8. **He has no slow state in her model.** She reads his current act, its phase and its continuation, but she keeps no model of his tonus. "He has been low all evening" exists only as contagion in *her* tonus.
   - *Repair.* Add a mirror tonus z̃ driven by S(his acts) with the same cell. This is F1's mirror-body idea in miniature, and it costs about 0.75 M parameters.

9. **Smaller points.**
   - His mannerisms can take over her lexicon (open item 6). Repair: weight recruitment by provenance, and cap the share of "his" prototypes per effector.
   - Some constants (abort ratio 0.3, brake jump 1.5, speech-time mouth scale 0.6) are mechanism constants, not behaviour rules. Make the first two learned within bounds.

**Fatal?** No.

### 3. Novelty

**Borrowed.**
- Leaky competing accumulators with lateral inhibition (Usher and McClelland 2001 [mem]).
- The affordance-competition hypothesis: several potential actions specified in parallel, competing and biased (Cisek 2007 [mem]).
- Competitive queuing (Grossberg 1978; Bullock 2004 [mem]).
- Action readiness (Frijda 1986 [mem]).
- Nonverbal leakage (Ekman and Friesen 1969 [mem]).
- Stiffness from co-contraction (impedance control, Hogan 1984 [mem]).
- Phase-indexed movement primitives (dynamic movement primitives, Ijspeert and Schaal [mem]).
- Analysis by synthesis (kilner-friston-frith-2007-predictive-coding-mirror.md).
- Online EWC (kirkpatrick-2017-ewc.md).
- Generative replay (shin-2017-deep-generative-replay.md).

**Nearest in round A.**
- P8's control allocation shares "items competing for limited effectors". But P8 solves a QP for a demand. It has no held, charged, braked state with traces.
- A6's ownership operator shares the "whose is this" tag. In F4 that is only a slot attribute.

**New, at the level of attention:**
- **The charge-against-brake population** as an operation. Each slot has charge, brake, phase and owner. The competition coefficients come from the decoder's own effector geometry, and conservative transport is the attention. Held slots emit observable leakage and impedance. As a layer, it is an action-selection operation in which *suppressed* candidates are first-class, observable state. That is useful outside emotion, for example in robots whose suppressed intentions should be legible.
- **Contact satisfied by contingency of reply in act-code space,** amplitude-invariant and valence-blind.
- **The anti-mirrored floor** as a shared resource of the pair.

No round-A candidate makes withheld action a state variable. This is the most original of my three.

### 4. Cost (note)

- **Core:** about 17.8 M parameters, under 0.2 GB.
- **Compute:** about 0.9 GFLOP per frame, which F4 puts at 2–5 ms on the M1 Pro. Easily inside 3 GB and real time. The per-turn adapter steps run on a background queue.
- **Training:** F4 quotes "a few thousand GPU-hours". Its own FLOP count (2–4 × 10¹⁸ per epoch, 10–20 epochs) suggests a few hundred H100-hours at realistic utilisation, plus face tracking over the corpus, so roughly $1–10k. That is above round-A norms, but the operator allows more for the main model when it is justified. A note, not a reason to drop.

---

## F8: Chemostat (ecology)

### 1. Strongest form

The core is a **food web of Chemostat layers**. Each layer is a consumer–resource community whose equilibrium maximises a concave dual. Its per-capita growth is that dual's gradient, and its Ricker update is exponentiated-gradient ascent. Perception is **food**: his face, voice and words, her proprioception, Claude's reply and private line, need deficits, surprise and metabolites are resource tokens with supply. Several thousand nameless "tendencies" compete for them. The structure has these parts:
- **Layers.** Producers (fast) are eaten by grazers, which are eaten by a slow climax community, the mood.
- **Metabolites.** Secreted by-products feed other species. This produces **succession** (a residue of alarm feeds a later tendency), allelopathy, and bistability with hysteresis.
- **Perception tied to expression.** His mirrored face region is food for exactly the species whose own **face value vector** would make that movement on her: uptake is weight-tied to her output.
- **The shadow.** A community of her own species, fed by the world as he receives it, predicts his next frame, and its errors become surprise food.
- **Closeness.** The tank fills on what she **consumed** of him ("being moved by him"), saturates, and its emptiness is itself food.

Living is ecology:
- active species slide toward his uneaten food (character displacement);
- learning is gated by existence;
- empty niches found at night found new species;
- unused tendencies go dormant in a seed bank and bloom again when their food returns;
- protection grows with lifetime biomass (the fossil record).

**What it makes possible that nothing else here does** (beyond P5, which it re-derives):
- **State-dependent contagion as an outcome of competition.** The same face of his washes through her **unabsorbed** when her community is dominated by something else. The unabsorbed fraction is itself a sensation ("you see it but it does not move you"). P5 has the residual. F8's tie of mirror uptake to her output values makes "it moves me" mean "it feeds the tendencies that would make it on me".
- **Succession and allelopathy through cross-feeding** (non-convex, with alternative stable states and hysteresis). P5 keeps global stability by construction and gets multistability only through the body loop. F8 trades the guarantee for richer inner dynamics.
- **Facial feedback as competing food.** Her own expression and his compete for the same consumers, so what she feels is mixed by competition, not by addition.
- **"On the verge."** The invasion fitness of absent species names the states she is close to entering.

### 2. Objections with repairs

1. **The coupling breaks K9 and brief Principle 4.** The note contains numbers ("inner brows pulling up, 0.4"), named tank levels ("closeness") and ecological statistics. Not fatal, and F8 holds the best native repair of the three.
   - *Repair.* The state embedding h_t is **already trained by InfoNCE to sit near the words people say next from such a state** (L_echo). Use it for draft selection: Claude writes 2–3 drafts, and the one closest to h_t is spoken.
   - Keep the "echoes" as state-keyed snippet retrieval (lived utterances first, then Seamless utterances, filtered), passed as plain text without the framing "people said this when their body was like this".
   - The turn head's end-of-turn operating point stays as the event that asks Claude to speak.

2. **The pull does not reach exactly zero, and intake runs when he is absent.**
   - The deficit supply α(1 − u)^γ vanishes only at u = 1, but with leak the tank settles at u* = ρφ/(ρφ + λ) < 1 while he is present.
   - His tokens' supply is softplus(α‖e‖ + b), which is positive even when he is absent, so φ_close is not exactly zero in his absence.
   - *Repair.* Make the deficit supply a dead zone, σ = α[(u_set − u)₊]^γ, with u_set below the sated equilibrium, and multiply the supply of every token in 𝒦_him by the presence gate π^p.
   - Then P5's argument (S1) applies verbatim, because every term in token k carries its supply as a factor. At satiation the web's vector field is identical to that of a web without the need, so the pull is exactly zero, as a property of the structure. The rate identity already holds: the (1 − u) fill factor gives absorbed ≤ leak in the long run.

3. **The per-person baseline is too short, and echo is unmasked.**
   - His normaliser μ^him, σ^him has a 10-min half-life, so a sustained mood of his (an hour of sadness) is adapted away as "baseline". The carried constraint asks for his long-run median and MAD.
   - His voice tokens and ASR are not masked while she speaks.
   - *Repair.* Normalise by T_j (long-run, population prior for the first 30 minutes). If a short-horizon change signal is wanted, add it as a separate token alongside T_j. Mask his prosody, his ASR words and his VAD while she speaks, plus 300 ms.

4. **Appraisal alignment imports Claude's labels below Claude.**
   - In Stage 0, Claude writes first-person private lines for Seamless participants from transcripts. At night, an InfoNCE term aligns the state embedding with Claude's private lines.
   - Claude's lines may contain any emotion word, so this trains the core to place states where Claude's appraisal vocabulary puts them: a soft text-label target below Claude.
   - *Repair.* Keep ι only as **input food** (top-down appraisal reaching the body, which is allowed). Drop it as a training target. Keep L_echo, which is self-supervised against the person's own actual words.

5. **Weight tying can bend her expression toward perception.** Because mirror uptake uses V^f, gradients from the shadow and from the eco terms flow into her own face values. Her expression could be distorted to make perception easier.
   - *Repair.* Stop gradients from the perception path into V^f, or let them through at a small fixed weight. P5 stops the mirror loss at the phenotypes for exactly this reason. The tie stays in the forward pass, so the "own body" constraint holds.

6. **Exclusion limits richness and expression.**
   - Competitive exclusion bounds the number of coexisting producers per patch by roughly the 64 resource tokens (more with λ > 0). The active state is therefore hundreds of species, not 6,144.
   - Two readings of the *same* cue tend to exclude each other, so ambivalence about one face is hard to express (it is easy across different cues).
   - *Repair.* Raise λ₁ to allow more coexistence on shared tokens. Split his face tokens finer (per channel group and per time scale), so more independent resources support more simultaneous readings. Count active species honestly when stating dimension.

7. **Non-convex webs can wander.** Cross-feeding loses P5's global stability. Over months, a free-running web could settle in a corner never seen in training.
   - *Repair.* Keep secretion row sums ≤ 0.5 (already there). Add a contraction check during sleep: run a perturbation-growth estimate on replay, and shrink D or ν when the estimate exceeds a bound. Also keep the dreams on ancestral Seamless data (already in the replay mix).

8. **Smaller points.**
   - The tank wiring is a design commitment, not a behaviour rule (accepted).
   - The 300 ms turn latch is a mechanical limit.
   - The speciation reserve fills over years. Repair: merge never-lived founders into their nearest relative, which F8 already proposes.

**Fatal?** No.

### 3. Novelty

**Borrowed.**
- MacArthur's consumer–resource model and its minimisation principle (MacArthur 1970 [mem]; Marsland, Cui and Mehta 2020, "minimum environmental perturbation" [mem]).
- The Ricker map (Ricker 1954 [mem]).
- Cross-feeding consumer–resource communities (Goldford et al. 2018 [mem]).
- Holling type II predation [mem].
- Adaptive dynamics and character displacement [mem].
- Seed banks [mem].
- EWC-style anchoring (kirkpatrick-2017-ewc.md).

The operator's dual, Σ w s log(1 + Cᵀn) − mᵀn, has the shape of a Poisson/KL-NMF objective, the same closeness critics C8 and C9 found for P5. **Against P5 the operator is the same.** R = s/(1 + Cᵀn), the exponentiated flow, invasion fitness, the residual, the seed bank, speciation into empty niches, abundance-gated plasticity and self/other communities of one species pool all appear in P5.

**New relative to P5:**
- **Metabolite cross-feeding** that turns the web non-convex, giving succession, allelopathy and autocatalysis, and **chemical memory** held by no single species;
- **mirror uptake weight-tied to the output value vectors**, so perceiving a movement is defined by the weights that would make it;
- **facial feedback as a competing food source**;
- **fossil anchoring proportional to lifetime biomass,** times Fisher;
- **multi-patch lenses with dispersal** as the multi-head analogue;
- a **state-to-words embedding** trained on people's next words (which, once repurposed, gives the K9-compliant coupling).

Like F1, F8 is a convergent re-derivation plus grafts. Its increments are best placed into P5: cross-feeding, output-tied uptake and facial-feedback food.

### 4. Cost (note)

- **Core:** about 5.2 M parameters, under 0.4 GB including anchors and the echo bank.
- **Compute:** about 1 GFLOP per frame, 3–6 ms per frame on the M1 Pro as F8 estimates it. Real time and well inside 3 GB.
- **Training:** about 100–300 H100-hours by F8's own estimate, plus evolution-strategy meta-training of the living rule. Roughly $300–1,500. A note.

---

## F1 versus F8: what each has that the other lacks

The two share only a name. F1 is chemistry (thermodynamics of a body). F8 is ecology (competition for evidence).

| | F1 has, F8 lacks | F8 has, F1 lacks |
|---|---|---|
| What is conserved | **The body's reserves.** Moieties are fixed, expression costs energy, and fatigue reduces attention. | **The evidence.** A cue eaten by one tendency is gone for others: explaining away, an unabsorbed residue, abstention. |
| Stability | A free-energy Lyapunov function when closed, and a rest state invariant to learning (temperament protected) | None globally (by design). In return: succession, allelopathy, hysteresis |
| Reading him | **An inverse problem.** Find the posture of her chemistry that would make his face, preconditioned by her own Hessian; per-species trust as permeability. | **Forward simulation.** A shadow fed with the world as he receives it, plus output-tied uptake; surprise as food |
| Bond | **Flux across a membrane** between self and felt-other, in both directions (receiving and giving) | A **saturating tank filled by what she consumed of him**, whose emptiness is food |
| Growth | None after birth: fixed reactions, only rates move (objection F1-8) | **Speciation, seed bank, dormancy, revival**: new states for new kinds of moments |
| Memory | Episodes re-applied as port pressure (remembering is partly re-living); an allostatic forecaster | A fossil record, chemical memory in long-lived metabolites |
| Claude coupling (after repair) | Needs a new read-out to utterance embeddings | Already has h_t trained on next words |

**A graft both ways:**
- F8's speciation in chemical form (admitting dormant balanced reactions) would fix F1's inability to grow.
- F1's metabolic budget (total uptake capacity per patch drawn from an energy pool) would give F8 a body that tires.

---

## Single most original candidate: **F4, Poise Ecology**

- F1 and F8 each re-derive a round-A primitive (P3 and P5 respectively). Their increments are real and worth grafting, but the core operations already exist here.
- F4's core has no counterpart in the round-A set. It makes *what she is holding back* a first-class state, with charge, brake and phase, and gives it observable consequences: leakage, stiffness, a delayed and bigger release, the after-hold on abort. Regulation by braking carries a real cost.
- Its competition coefficients come from body geometry.
- It reads him as "which of my acts is this, and how far along".
- It feeds the bond by being answered rather than by his display.

## Fatal objections

**None.**
- All three send Claude a numeric, verbal body report, which breaks K9 and brief Principle 4. It is repairable in each through draft selection by a state read-out and unframed state-keyed snippets. F8 and F4 already contain the needed read-out (F8's h_t; F4's phrase-to-speech-act map).
- All three need the carried dead zone for an exact zero pull, an explicit presence gate, a long-run T_j and own-voice masking.
- F8 also needs its Claude-written appraisal lines removed as a training target.
- F1 also needs its bond ceiling decoupled from his display.
