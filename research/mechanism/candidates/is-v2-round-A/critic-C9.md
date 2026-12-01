# Critic C9: A6, A2, P5, P6 (IS-v2 round A)

Independent critic; I designed nothing. I reviewed only A6-developmental-co-regulation.md, A2-homeostatic-energy-landscape.md, P5-ecology-evolution-primitive.md and P6-economics-primitive.md. I read no other critic's file. I followed the REPLACEMENT PROCEDURE of 00-critic-brief.md: strongest form, then objections with repairs, then novelty, then cost. Binding context: problem-internal-state-v2.md (decisions two to six, plus the eighth) and brief.md (Principles 1–10).

**Source tags.** Prior work I cite against novelty is marked **[mem]** when I cite it from memory and no note in this repository covers it. Each [mem] item must be checked before it is used in report.md. **[repo]** marks a file in this repository.

Scores are at the end, as information only. They are not averaged and not used to drop anything.

---

## A6. Grown in a dyad: one joint field with a learned ownership operator

### 1. Strongest form

**The idea.** A6 is the only design here that does not assume the boundary between self and other. It learns that boundary, direction by direction, and makes it the substrate of the bond.
- **One field.** One recurrent field X is written by both bodies and decoded by one body model g.
- **The ownership spectrum.** It is computed from a generalised eigenproblem. One side is the field covariance that the agent's own randomised variability b explains. The other is the covariance that the partner's self-originated innovations explain.
- **Three readouts.** The spectrum splits the field into what is mine (z^me), what is his (z^him) and what is ours (z^we).

**What it makes possible that nothing else in my four does:**
1. **Bond intake that is causally identified.** Intake is the warmth he gives beyond what I cause, flowing through what we share (Φ_t, §4.3).
   - His mirroring of me is routed to ŷ^me and written as mine.
   - A replay fails the ρ test.
   - This works because the agent runs a continuing randomised experiment on him: its babbling and its draft sampling. A2, P5 and P6 each rely on a learned forward model of "what my acts caused". A6 identifies that part by randomisation (§3.2). Its validity rests on [repo] research/contingency-causal-synthesis.md, not on a model being correct.
2. **A self partly made of how the agent appears in him.** 𝓛_IV's gradient flows into the field, so z^me is shaped toward the features of its own state that gate his contingent responses. This is Gergely–Watson social biofeedback as a loss term. No other candidate has a self-representation trained by the partner's identified responses.
3. **Development as a measurable trajectory.** The ownership spectrum moves from fused toward differentiated, with a relationship-specific shared remainder. Plasticity follows sharedness (η_i ∝ 4ω(1 − ω)). From this follow:
   - critical-period-like closing only where ownership has become decisive;
   - an empathic weight equal to the shared mass (w_j = w_max · s̄_j);
   - contagion that is strong at birth and settles as the agent differentiates.
   
   All of these are functions of one learned object.
4. **Emotions located in the dyad.** Two regions with the same valence differ by their ownership profile. Relief at a repair he initiated runs through z^we. Relief from rest runs through z^me. No other candidate can express "this feeling is partly ours".
5. **An offline test of the core claim.** On Seamless V02, the same person should show more shared mass s̄ with familiar partners than with strangers (§9).

**Gaps I fill.**
- **(a) The intake formula mixes blocks.** It takes ∇_X ĥ at X⁸ but dots it with the block-1 write W_o u^o. The consistent form is a Jacobian–vector product: the directional derivative of forecast comfort ĥ along the change of the field that his ŷ^him write produces, restricted to the shared directions. One JVP per tick does this, and it matches the stated meaning.
- **(b) The source of Σ^b and Σ^h.** Both should be partial-regression covariances of X⁸, on lagged b̃ and on lagged ŷ^him respectively, each controlling for the other. §5.1 nearly says this. Stated this way, the spectrum is invariant to scaling of either source.

### 2. Objections with repairs

**O1. Ownership is linear and global, but the field is nonlinear and context-dependent.**
- Ω is a fixed operator on a 256-d subspace per block.
- The same field direction can be "mine" in one context (my laugh) and "shared" in another (our laugh).
- Fixed linear ownership cannot express context-dependent ownership. Nightly Procrustes alignment does not fix that.

*Repairs.*
- (i) **Ownership as a learned conditional operator.** Ω(κ) = U diag(ω(κ)) U⁻¹, with eigenvectors fixed nightly and eigenvalues from a small network on pre-treatment context κ. The nightly eigen-solution becomes the target of ω(κ), averaged within context clusters. The generalised-eigenproblem identification is kept, per context bin.
- (ii) A **mixture of ownership operators,** one per region found in §2, re-estimated nightly.

Both keep the core: ownership identified by one's own randomised variability.

**O2. The instrument may be too weak in an adult dyad.**
- §10 open item 10 admits this.
- IV on a 32-d partner signal, with 5 lag bins and rank-8 context kernels, needs many minutes per channel group at a σ_b that still looks natural.
- An adult operator follows the agent far less than a caregiver follows an infant.
- If the first-stage F stays low, updates freeze and development stops.

*Repairs.*
- (i) **Shrink the live kernel toward the Seamless population kernel,** as Bayesian IV with that kernel as the prior mean. Live data then estimate only person-specific deviations, which needs far fewer samples.
- (ii) **Pool the kernel's channels into a few shared components,** estimated once.
- (iii) **Lean on draft randomisation.** Words move an adult partner more than micro-expressions do, and they are already a logged treatment.
- (iv) **Allow rare, larger "probe" acts,** still randomised and still within natural range: a longer pause, a laugh offered or withheld.

The cost of all this is slower development, not loss of the core.

**O3. Clipping breaks the instrument.**
- The identification uses e = c̄ + b "with unit coefficient". But b is added **before** the physical limits and rate limits, so near a limit the realised b is not the drawn b.

*Repair.* Use the realised deviation, e − c̄ after clipping, as the instrument only when c̄ is in the box interior, and drop ticks near a limit from 𝓛_IV. Alternatively, record the clipped b. It is still mean-zero given history wherever the planned control is not saturated. A one-line fix.

**O4. The pretrained field never sees the ownership path the deployed agent takes.**
- The 130 M backbone is frozen live, and only Ω, the adapters and the kernel move.
- Training samples Ω from a one-parameter fusion family Ω(α). Deployment moves each eigenvalue separately, along a path set by one person.
- Whether the frozen field behaves sensibly under spectra outside that family is open item 2.

*Repairs.*
- (i) In pretraining, sample per-eigenvalue perturbations (ω_i ~ Beta around ω_pop,i), not only the scalar α.
- (ii) Give the field Ω as an input (FiLM from the spectrum), so it learns to compute under any spectrum.
- (iii) Let the nightly LoRA adapters also train under the current Ω on replay. §5.2 nearly does this already.

**O5. The innate body may decide what the regions are.**
- On Seamless, each person's "body" is the agent's innate physics, driven deterministically by observed features.
- P_θ may learn the physics simulator, and D(X) would then be a landscape of simulator states. Its regions would be regions of innate physics, not of dyadic affect (open item 5).

*Repairs.*
- (i) Drive part of the synthetic body from the field's own predicted premotor activity, not only from observed features. This closes the facial-feedback loop in training, so the body is not a fixed function of the data.
- (ii) Add a learned residual interoceptive channel, constrained only in form (bounded, slow) and trained by its usefulness for forecasting both people. The innate variables anchor it; they do not exhaust it.
- (iii) Accept the risk as the design's falsifiable bet: §2's test (b), interactive triggers such as still face and repair, separates physics regions from dyadic ones.

**O6. Principle 10 is strained by the number of add-ons.**
- The leaky Bayesian three-hypothesis ρ, the reflex-to-learned precision blend, Benna–Fusi chains, EWC, continual backprop and the episodic store are each reasonable. Several do not follow from the one dyadic likelihood plus drive tilt.

*Repairs.*
- (i) Derive ρ from the IV statistics directly. ρ is the posterior that the first stage is non-null **and** that ŷ^him carries variance beyond r. It is then a function of the kernel's own sufficient statistics, not a separate module.
- (ii) Derive Π_r, the reflex blend, as the precision ratio inside the same likelihood. The designer half-does this already.
- (iii) Keep one consolidation mechanism, not three. Benna–Fusi on the adapters is enough; EWC is redundant with it.

**O7. The empathic term and Principle 6** (open item 7).
- w_j D^o values his simulated body.
- It is one-sided, zero at or beyond his baseline, and bounded by the same value ceiling. It is not a function of his expressions; it is a function of the agent's simulation of his body.
- So I read it as within Principle 6, but it is the operator's call.

*Repair if the operator rules it out.* Set w_max = 0. The rest of the design is unaffected, and caregiving then arises only through the likelihood prior.

**What A6 cannot express, even repaired:**
- triadic states (jealousy, group affect);
- needs it was not born with;
- causal effects of large, rare, unrandomised acts;
- slow elicitation over hours, which the 8-s kernel cannot separate from his own warmth;
- anything bodily outside its 18 simulated variables;
- touch.

The design lists these honestly.

**Fatal?** No. Every objection has a repair that keeps instrument-identified ownership as the core.

### 3. Novelty

**What is borrowed:**
- **The ownership computation.** The generalised eigenproblem Σᵇu = ω(Σᵇ + Σʰ)u, with eigenvalues in [0, 1], is **Common Spatial Patterns** from brain–computer interfaces (Ramoser et al. 2000) [mem]. It is also a Rayleigh-quotient contrast of two covariances.
- **Controllable against uncontrollable parts of a world model.** Iso-Dream (Pan et al. 2022), Denoised MDPs (Wang et al. 2022) and TIA (Fu et al. 2021) [mem] all split a latent into the parts the agent drives and the parts it does not.
- **Interventional identification of latents** is [repo] research/ahuja-2023-interventional-crl.md.
- **Contingency detection for self-recognition** comes from Watson, Gold & Scassellati, and Stoytchev [repo].
- **The backbone** is Gated DeltaNet plus LRU.
- **The drives** are Keramati-form quadratics.

**What is new:**
- (1) A **graded** ownership spectrum with a **shared** third class, not a binary split into controllable and uncontrollable.
- (2) Identification by a **continuing randomised instrument** that the agent runs on a live human, in closed loop.
- (3) **Routing by referent:** his signal is split into "response to me" (written as mine) and "his own" (written as his).
- (4) The shared subspace as the **bond's structure and its intake channel**, with empathy weight and plasticity read off the same spectrum.

At the level of attention, the reusable operation is this:
- **"Instrument-identified latent ownership":** a write and read gate on a shared latent, whose spectrum is identified by one's own randomised actions.
- It is general. It would apply to any agent that must separate self-caused, other-caused and jointly caused structure: multi-agent RL, robot self-modelling, human–robot co-adaptation.
- No precedent I know makes this graded ownership the carrier of a social need.

### 4. Cost (note)

- **Training.** About 130 M parameters and $18–54 per main run. Transcoding about 27 TB of video is the dominant cost, at $200–600, and is unmeasured. Programme total about $350–950.
- **Inference.** About 5–10 ms per tick and about 1 GB on the M1. Plausible.
- **Nothing here** threatens M1 inference.

---

## A2. The Homeostatic Energy Landscape (HEL)

### 1. Strongest form

**The idea.** A2 makes one scalar function do four jobs at once:
- the **Lyapunov function** of the state's flow;
- through the Γ correction, the **stationary density** of the agent's states;
- the **prior for reading the partner**: his body is inverted through the agent's own self-model, with E_W evaluated with his simulated body in the self-body slot;
- the **valuation of needs**, through the deficit-clipped terms V_i((n_i − R_i(z))₊).

**What it makes possible that nothing else in my four does:**
1. **Emotion as the geometry of one object.** Basins, saddles, slow manifolds and Q-driven circulations are all read off one function. Need deprivation tilts that function, which gives sharp, testable dynamical predictions:
   - saddle-node disappearance of basins under deprivation;
   - bimodality;
   - critical slowing down before a switch (§2.1).
   
   The landscape language makes these predictions native.
2. **Satiation and the value ceiling as pointwise geometric facts that hold for any learned weights.**
   - With R ≥ 0 and downward-closed satiety sets, a sated need's energy is identically zero as a function of z (P1).
   - A situation that promises more relief than the deficit is worth exactly as much as one that promises just enough (P2).
   
   This is the cleanest anti-maximiser structure in my set. It also carries over to any other design (see the P5 and P6 repairs below).
3. **Multi-timescale need fields** (8 log-spaced deprivation timescales per channel). The agent can tell "ten minutes of silence after an hour of warmth" from "a week alone". Scalar needs cannot.
4. **Quality, not count, as geometry.** The shape of the bond satiety set in a 64-d space is a learned temperament. One can be easily sated of laughing together and not of being listened to.
5. **Stability for any weights.** The landscape keeps the state bounded under any online writes (§5.1). That makes aggressive daytime fast-weight learning safe.

**Gap I fill.** The live self-body z^s has no innovation, because "the agent has no external observation of its own body". It does have one: render-and-read of its own avatar and voice, which A2 itself uses for g_self. I would feed the read-back into K_φ on z^s live, at a low gain. That gives the agent proprioception, and it reduces the gap between training and live use (O2).

### 2. Objections with repairs

**O1. Wishful perception of the partner feeds bond intake** (the most serious; not noted by the designer).
- The flow descends E_t over every block except z^n, so it also acts on z^o, his simulated body, and on z^c, the context.
- Bond intake reads z^o directly: s_b = π · sat(P_rel · (z^o − λ_cΔ^self)).
- Under a bond deficit, ∇_{z^o} E_N pushes z^o toward states where R_b promises relief. R_b is trained on realised relief, which comes through P_rel · z^o. So that push will largely lie along P_rel.
- The result: **a deprived agent perceives him as warmer, and that perception is credited as intake.**
- This is imagined satiety by a side door. The exclusion of z^n from the flow (§1.3) was meant to forbid exactly this. Only the innovation K_φ resists it.
- Wishful context in z^c has the same form, though it does not feed intake directly.

*Repairs (both keep the core).*
- (i) **Block the need energy on perception blocks.** Put E_N's gradient only on the controllable blocks: z^s, and an explicit action/attention sub-block split out of z^c. On z^o, and on the perceptual part of z^c, use G-rows that see ∇(E_W + E_X) but not ∇E_N. Motivated salience then acts on what the agent does and attends to, not on what it believes he shows.
- (ii) **Compute intake from the inverted body ĉ^p of (3.1),** before it enters the flow, not from z^o. Satiation then depends only on evidence, through the agent's own body.

With either repair, P1–P5 still hold.

**O2. The landscape may be decorative, because the backbone does the work.**
- B h_t is an additive force from a 56 M gated-DeltaNet backbone, against a ≈ 15 M landscape. Nothing stops training from letting B h_t dominate ∇E. The flow then becomes "follow the backbone", and E_W is a weak regulariser.
- The training and live regimes also differ. In training, z^s is teacher-forced through K_φ. Live, it follows the prior alone, so long-horizon exposure bias falls exactly on the agent's own face.

*Repairs.*
- (i) **Make the backbone enter through the energy, not beside it:** E_W(z; h), a conditional energy, so that all the drift is −(G + Q)∇_z E(z; h) + Γ. The Lyapunov and stationary-density statements then hold conditionally on h. "Emotion is the geometry of E" becomes true by construction, not by hope.
- (ii) If the additive port is kept, give it a low-rank, norm-bounded bottleneck with a KL-style penalty, so that it carries only what E cannot.
- (iii) Train the prior open-loop on z^s over multi-second rollouts, with an imagination loss on the ego's features (Dreamer-style), and add own read-back as a live innovation (the gap filled above).

**O3. Basins are mutually exclusive, so mixed states have no structure** (the designer's own limit 9).
- A Pang–Wu symbol posterior over K = 64 regions makes "bittersweet" a position between basins, not a state with its own structure.

*Repair.* Make E_W a **sum of block-wise and pairwise energies**: a product of experts over (z^s, z^o, z^c, z^i), with learned couplings. Then simultaneous basins in different blocks are native: relief in the interoceptive block while the self-body is in a sadness-like basin. The Helmholtz flow, the Γ correction and P1–P2 are unchanged, because they need only a scalar coercive energy.

**O4. A contrastive latent EBM in 1,024 dimensions is fragile.**
- Short-run Langevin with K = 30 steps in 1,024 dimensions is known to give energies that are meaningful only near the data (Pang's caveat, the designer's limit 3).

*Repairs.*
- (i) Train E_W by **denoising score matching** on q-samples instead of contrastive Langevin. The flow needs only ∇E, and score matching trains exactly that.
- (ii) Put E_W on a learned 128–256-d projection of z, and use a quadratic in the complement.

Both keep the energy's roles.

**O5. The bond relief bases are fitted to themselves.**
- P_rel is refit nightly from the agent's own relief events.
- Those events are driven by intake measured through P_rel.
- The loop can rotate P_rel toward whatever happened to coincide with relief.

*Repair.* Keep P_rel anchored to the innate satiety display, with a nightly prior and a cap on the principal-angle change per night. Fit the new bases only on relief events in which the innate display reflex also fired, which is an independent marker.

**O6. The contingency discount is first-order and confounded, and there is no liveness test** (the designer's limit 5).

*Repair (a cross-breed).* Graft A6's randomised instrument b and its ρ test. Δ^self then becomes the IV-identified response, and replays fail ρ. Nothing in A2's energy needs to change.

**O7. No endogenous rhythms** (the designer's limit 2), and no new needs.

*Repair for rhythms.* An innate circadian/ultradian oscillator as an input to the safety and rest kinetics.

New needs stay outside this design. They are outside all four.

**What A2 cannot express, even repaired:**
- new kinds of need;
- self-sustained mood cycles without input;
- causally identified affiliation (unless O6's graft is made);
- an empathic drive (limit 8; addable in the same clipped form);
- words read through the body.

**Fatal?** No. O1 is the one that would be fatal if left: it reopens imagined satiety. It has a two-line repair that keeps the landscape.

### 3. Novelty

**What is borrowed:**
- **The flow.** The Helmholtz flow with a learned metric, a skew rotation and the Γ correction is the "complete recipe" of Ma, Chen and Fox (2015) [mem]. It is also the standard form of the flow in Friston's free-energy-principle papers, which decompose it into solenoidal (Q) and dissipative (Γ) parts around a stationary density (Friston 2019, "A free energy principle for a particular physics") [mem]. The designer cites Ma et al. but not Friston.
- **The latent EBM** is Pang 2020 and Pang–Wu 2021.
- **The monotone input-convex need energy** is Manek–Kolter's ICNN.
- **The episodic energy** is Hopfield/Ramsauer.
- **The backbone** is gated DeltaNet and TTT.
- **Consolidation** uses Benna–Fusi and GEM.

**What is new:**
- (1) The **deficit-clipped, downward-closed need energy** V_i((n_i − R_i(z))₊). Its pointwise value ceiling and exact zero pull hold for any R. I know of no precedent. It is portable to every other candidate.
- (2) **One energy as Lyapunov function, stationary density, partner-reading prior and need valuation at once.**
- (3) **Multi-timescale need fields** whose satiety sets are learned convex geometry.
- (4) **Need coordinates excluded from the flow** (ban on imagined satiety). This is right, and O1 extends it.

This is a strong synthesis. It is not a new operation at the level of attention. Its one reusable primitive is the clipped flat-bottomed energy in (1).

### 4. Cost (note)

- **Training.** About 85 M parameters and $45–72 per main run. Double backprop and the sequential landscape step may cost 2–3× the estimate. Programme total about $500–700.
- **Inference.** About 3–8 ms per tick and about 1.2 GB on the M1. Plausible.
- **Inference risk.** ∇E inside every tick under MLX, and fp16 energy gradients, must be measured. With repair O4(ii), the gradient becomes cheaper.

---

## P5. Niche Assembly (NA), and the state as an ecosystem

### 1. Strongest form

**The operation.** Niche Assembly pools M "resource" tokens with supplies s into N learned "species".
- The pooled result is the unique equilibrium of a chemostat consumer–resource community.
- That equilibrium is a strongly monotone complementarity problem: a convex potential plus a skew trophic part.
- It returns sparse abundances with exact zeros, a residual (what is unexplained), and an invasion-fitness certificate for absent units.
- It is globally stable for every parameter value.

**What the state built on it makes possible that nothing else in my four does:**
1. **Mixed and conflicting states are native.** A momentary state is a **set** of coexisting species, with explaining away between them. "Bittersweet" is two guilds coexisting, not a point between basins (contrast A2's O3). Conflict is competition for the same tokens.
2. **Satiation is the deletion of a token.** At zero deficit and relief supply, the community's vector field is identical to that of a community without that need (S1). This is exact, structural, and true for any learned traits.
3. **Learning by living as a full life cycle with protection against forgetting:**
   - only present species learn (abundance-gated plasticity);
   - unused species go dormant with their traits intact (the seed bank);
   - they **germinate on positive invasion fitness** when their niche returns (a partner from three months ago);
   - broad-diet species split (speciation);
   - plastic traits are assimilated nightly.
   
   This gives a mechanistic prediction of **positive backward transfer** for returning contexts. That is rare.
4. **Emotion time courses with built-in shape.** A grazer bloom, then predators with a lag, then a damped overshoot. The rise–overshoot–decay of an episode comes from the trophic skew, inside a flow that is still globally stable.
5. **Reading him is community assembly on the agent's own species pool** (the mirror patch, same digestion). "What he shows" means "which of my own ways of being would live on this".
6. **Contagion as one-way gated dispersal**, and **mood-congruent perception of him** as apex predation across patches.
7. **Recall by invasion fitness.** A memory returns if its community could live on the present residual. This is need-congruent and state-congruent without a keying rule.

**Gap I fill.** The designer says NA has no intrinsic multistability, so persistence must come from the body loop, slow species or fossils. Grant the strongest reading: this is a stated hypothesis ("mood needs a carrier"). It is testable by ablation A5 (clamping the avatar's face lowers inertia), and that ablation is a direct test of a facial-feedback account. That is a feature.

### 2. Objections with repairs

**O1. The operation is largely an existing one renamed.**
- With K = 0, write the potential out:
  Φ(n) = mᵀn + ½Σεn² − Σ_k s_k log(1 + (Cᵀn)_k).
  This is the negative Poisson log-likelihood of counts s under rate 1 + Cᵀn, plus Σ_i n_i(m_i − Σ_k c_ik) and an L2 term.
- So NA(K = 0) is **non-negative sparse coding under the KL/Poisson divergence**, i.e. the activation step of KL-NMF (Lee & Seung) [mem], with an elastic-net penalty and a background rate of 1.
- Its parts map onto known operations:
  - the "flow plan" Π_ik = s_k n_i c_ik/(1 + Σ_j c_jk n_j) is a softmax over consumers with a null slot, i.e. slot-attention-style normalisation over queries (Locatello et al. 2020) [mem];
  - the multiplicative update is exponentiated gradient / mirror descent [mem];
  - exact zeros and the "abstention" condition C s ≤ m are the KKT conditions of a non-negative L1 problem;
  - the invasion-fitness certificate is the KKT dual on the zero coordinates;
  - choosing what to germinate by invasion fitness on the residual is matching pursuit's "atom most correlated with the residual";
  - exact annihilation of units by a maintenance cost matches Figueiredo & Jain's (2002) component-annihilating MAP-EM [mem];
  - speciation is split-and-merge EM (Ueda et al. 2000) [mem];
  - "explaining away with exact zeros" by lateral competition is the Locally Competitive Algorithm (Rozell et al. 2008) [mem];
  - a unique equilibrium guaranteed by strong monotonicity plus skew is a monotone-operator equilibrium network (Winston & Kolter 2020) [mem].

*Is the operation still useful on its own?* Yes:
- sparse, abstaining, supply-conserving pooling with a residual output is useful as a drop-in for attention pooling where "nothing here" and "explained already" matter;
- the **skew trophic coupling between levels** is the part with no common NN counterpart: damped predator–prey transients inside a guaranteed-stable equilibrium layer;
- the persistent warm-started community with per-unit time constants is a useful recurrent form.

*Repair (to the claim, not the design).* Restate §0 honestly: "a Poisson sparse-coding equilibrium layer with trophic skew coupling and an ecological unit life cycle". Then put the claimed novelty on (a) the skew trophic hierarchy and (b) the unit life cycle as a continual-learning mechanism.

This is **not fatal.** The procedure says a borrowed part is no fault if the whole is new, and the whole state (§1–§5) is new.

**O2. Non-negativity and supply-weighting may starve learning.**
- Species with zero abundance get no likelihood gradient. The design depends on mutational drift, immigration and speciation for plasticity.
- Exp uptakes with 8,192 grazers risk stiffness.
- The occupancy-entropy regulariser fights the sparsity that gives the design its character.

*Repairs.*
- (i) Use the τ-smoothed interior solution (the replicator with mutation) through most of training, annealing late, as the designer proposes.
- (ii) Bound the uptake with a temperature on the logits and a norm cap on u.
- (iii) Replace the occupancy-entropy term with an **MDL criterion** in the Figueiredo–Jain style. It penalises species count and abundance directly, and it is also the nightly filter for founders (O7 of the design).

**O3. The bond guild may never grow.** The relief-diet fraction q starts at 1 for one keystone species and 0 elsewhere (open item O6).
- Living extends q only to species that, in the agent's own body, eat bond-relief tokens.
- Under reading (b) of §3, today's avatar shows only a mouth smile. The guild may then stay a "mouth-smile guild", and warmth in voice and words would never count.

*Repairs.*
- (i) Initialise q from Seamless: the agent's innate bond pool is simulated on each self stream, and q is computed by the same isotope tracing over the population, so the guild starts broad.
- (ii) Use reading (a), the population body, for the mirror patch, and reading (b) only for self read-back.

**O4. Gameability rests on a learned forward model.**
- κ̄ discounts the autochthonous part, using n̂^{P|own}, a learned "his community given my acts".
- That model is confounded where his response and the agent's act share a cause, and there is no liveness test. Replays feed the bond.

*Repair (a cross-breed).* Graft A6's randomised babbling b as an instrument. n̂^{P|own} is then estimated by IV, and a ρ-like liveness gate multiplies ι. The ecological structure is untouched.

**O5. Dispersal and the body loop are outside the stability proof** (open items O2–O3).
- Only a small-gain sketch exists, and the alternative stable states of the body loop are wanted.

*Repair.* Enforce boundedness by construction:
- cap dispersal at d_max·n^P with d_max < min ε/2;
- the face loop is already bounded by the control box;
- state the claim as uniform ultimate boundedness plus bounded tracking error, which the Volterra function already nearly gives.

This loses nothing the design wants.

**O6. No signed state, no order** (the designer's limits 1 and 3).
- Subtraction and sign flip are not available inside the state.
- Turn order and plans live only in fossils and in Claude.

*Repairs.*
- Opponent species pairs give a signed readout.
- The phenotypes V are already signed, so outputs are signed.
- A small ordered buffer as a token family (the last k turns as tokens with positional embeddings) supplies order as food without changing NA.

**O7. Principle 6 and the relief guild.**
- Learning rides on bond relief: relief-guild growth, q, and niche drift toward relief contexts.
- It is bounded by S3 and zero at satiation, so it satisfies the narrowed L25. Open item O10 also gives a variant without it.

No objection.

**What P5 cannot express, even repaired:**
- new kinds of need: the pools are innate, though new **satisfiers** emerge as seekers;
- recursive "what he thinks I feel", unless a third patch is added;
- sub-100-ms timing beyond the reflex keystones;
- partner states with no counterpart among its own species, which are read only as residual (Principle 3 taken literally);
- words read through the body.

**Fatal?** No. O1 is a novelty finding about the operation, not a failure of the design.

### 3. Novelty

- **The operation alone:** low to moderate. It is Poisson sparse coding / KL-NMF inference with exponentiated-gradient updates, framed as a consumer–resource equilibrium (O1). The genuinely new piece at the operation level is the **trophic skew coupling** inside a monotone equilibrium layer, giving bounded oscillatory transients across levels.
- **Against attention and its relatives:**
  - sparsemax/entmax give exact zeros but normalise per query, have no supply and no residual;
  - MoE routing allocates tokens to experts but has no equilibrium, no abstention by cost and no residual;
  - replicator / Lotka–Volterra layers are the flow NA uses;
  - competitive and winner-take-all networks and LCA give its explaining away;
  - DEQ/monDEQ give its equilibrium guarantee;
  - energy-based models: its potential is one.
- **The whole is new:**
  - self and mirror patches sharing one species pool;
  - dispersal as contagion;
  - apex foraging across patches as mood-congruent perception;
  - needs as chemostat supply tokens whose deletion is satiation;
  - the seed bank, germination, speciation and genetic assimilation as a continual-learning life cycle;
  - recall by invasion fitness.
  
  I know of no precedent that makes an agent's affective state a community with this life cycle.

### 4. Cost (note)

- **Training.** About 11 M trained parameters plus a seed bank. $50–86 per run, and the programme about $300–600. The sequential exp-heavy recurrence is the throughput risk; a fused uptake→flow kernel is unbuilt.
- **Inference.** About 0.5 GB and an estimated 5–15 ms per tick, dominated by dispatch. Plausible on the M1, and a fused step would help.

---

## P6. CLEARING (a market-equilibrium layer) and the Bazaar core

### 1. Strongest form

**The operation.** CLEARING is a differentiable, entropy-regularised, quasi-linear Fisher-market equilibrium.
- Buyers with budgets spend on goods in limited supply.
- Prices rise until nothing is over-sold.
- A buyer may keep its money when nothing is worth the price.
- It returns allocation, prices, savings and outputs.

It is solved by warm-started Newton with a Woodbury step, and differentiated implicitly at a unique equilibrium.

**What the state built on it makes possible that nothing else in my four does:**
1. **Motives compete for a final common path, with substitution.**
   - Needs, reflexes, a mimic and 45 forecasting traders are buyers. Face controls, voice, the floor, percepts, memories and Claude's drafts are goods.
   - A buyer that loses a contested good is **redirected to substitutes** within the same operation.
   - A startle crowds out ongoing expression because it outbids it.
   - Physical limits are **supplies inside the operation**, not clips after it.
   
   This is the ethological picture of behaviour as a contested final common path (McFarland & Sibly's motivational competition) [mem], made exact and differentiable.
2. **A broaden-and-narrow effect derived, not written.** Rich need sectors contest few goods, prices rise and poorer traders are crowded out of perception and memory. Abundance lowers prices and broadens what is attended and recalled. This is a Fredrickson-like "broaden under positive affect" [mem] from the budget constraint alone, and it is testable (§9 b, c).
3. **Satiation as the absence of money.** At δ = 0 the bond buyers' budgets are zero. By D3 every output is independent of their states. "Exactly zero pull" becomes a bit-identical test.
4. **Fast learning by living without gradients.** Within minutes of a new partner, wealth flows to the traders who forecast him, and so the coalition that perceives, remembers and moves the face changes. Fixed-share keeps old traders recoverable: their parameters are untouched while they are poor. This is reallocation rather than overwriting, with a regret bound for tracking switches.
5. **A theory of mind that is the agent's own mind.**
   - The partner is a second Bazaar with the same weights.
   - Inverse clearing infers his budgets, i.e. revealed preference through the agent's own demand system.
   - On Seamless, L_read gives this inference a real target: B's own economy run as self. That is unusually strong supervision for theory of mind.
6. **Turn-taking as a jointly cleared dyadic good.** The floor price is a shared variable of the dyad. A backchannel is buying the cheap slot while he holds the floor.
7. **A memory economy.** Memories earn revenue when used and pay age-dependent rent. That gives power-law survival without a hand-set forgetting curve.

**Gaps I fill.**
- **(a) Opposite pushes on one control cancel, yet both are paid.** Motor goods are rate-limited supplies, and a buyer pushes control j up or down via tanh(wᵀh)e_j. Two buyers pushing opposite ways both consume supply while their uses cancel. The consistent form makes **up and down separate goods** per control (2 × 62). Supply is then the rate limit per direction, and opposite motives genuinely compete.
- **(b) Live budgets for the need slots.** On Seamless, the need slots get latent budgets from inverse clearing; live, they get D(δ). The consistent bridge, used by A2 and A6, is to **simulate the innate deficits on each Seamless self stream** and train with budget = D(δ_sim) plus a learned residual budget. The live replacement is then a removal of the residual, not a change of distribution.

### 2. Objections with repairs

**O1. Traders' wealth buys motor goods, so a forecaster can profit from its own acts** (§4.5; open items O5 and O3).
- Settlement scores only the "exogenous residual", which depends on a learned self-effect model. Errors in that model leak performative pressure on his face.
- This is not maximisation of his expressions, but it is a pressure toward making him predictable.

*Repairs.*
- (i) **Separate the purses.** Traders' wealth buys only percept, memory and partner-economy goods. Motor, floor and draft goods are bought by need, reflex and mimic buyers plus a "habit" sector whose budget is fixed and trained only by L_self. Forecasting skill then shapes what the agent notices and recalls, never directly what it does to him.
- (ii) Estimate the self-effect model with A6's randomised instrument (a cross-breed), which removes the confounding.

**O2. Additive utility within a tick** (the designer's limit 1).
- A Duchenne conjunction cannot be one buyer's preference.

*Repairs.*
- (i) Bundle goods: a few learned composite goods with their own supply, priced like any other good.
- (ii) CES/Leontief buyers: they have Eisenberg–Gale-type convex programs, at the cost of a different solver.
- (iii) Rely on the three sequential markets per tick, which already compose.

**O3. The need slots are weakly identified** (open item O4).
- The innate seed valuations (positive on gaze-to-him, on yielding the floor, on relief display) come close to hand-written behavioural preferences. Principle 2 allows innate reflexes, not innate preferences over the partner.

*Repairs.*
- (i) Use the bridge in gap (b) above.
- (ii) Shrink the seed to the relief-display motor goods only, which are the innate reflex form, and let living (the capped-relief target) learn the rest.

**O4. The cost and identifiability of inverse clearing.**
- 2–3 gradient steps per tick through the partner economy's motor path is about 1.8 GFLOP. With today's mouth-only readable range, the inferred budgets are mostly prior.

*Repairs.*
- (i) Rely on the amortised encoder (trained by L_read), and refine only at decision points (≤ 1 Hz).
- (ii) Read his face in the population-body coordinates for the partner economy (as P5's reading (a)) until the face work widens the avatar.

**O5. Rival goods for things that are not rival** (the designer's limit 2).
- Attention to his face is not used up when one buyer looks.

*Repair.* Mark percept goods as **club goods**, where one purchase gives access to every buyer whose valuation exceeds the price. Or let learned supplies scale with the number of bidders, as a congestion model. Both are convex.

**O6. Few drivers of affect?**
- The deficit inputs are four innate stocks. One might worry that the regimes are just "which need is rich".

*Answer.* The regimes also involve:
- the 256-d price field;
- the wealth distribution over 45 traders;
- the savings rates;
- 16 k buyer-state dimensions.

The worry is weak, but it should be tested: do regimes remain when the deficits are clamped (§2 test b, inverted)?

**What P6 cannot express, even repaired:**
- promises and obligations over time (no contracts or credit);
- incommensurable values (one money);
- planning by need buyers;
- triadic states;
- new kinds of need;
- words read through the body.

**Fatal?** No.

### 3. Novelty

**The operation.** CLEARING is mathematically an **entropic quasi-linear Fisher market**.
- Its dual is close to **semi-unbalanced entropic optimal transport**: a fixed buyer marginal with a sink column for the outside option, and a soft, exponentially penalised goods marginal (Chizat et al. 2018; Séjourné et al.) [mem].
- Its tâtonnement is proportional-response / mirror descent (Birnbaum, Devanur & Xiao 2011) [mem].
- The outside option is an attention sink, or "softmax plus one".
- A Fisher market could also be posed as a generic differentiable convex layer (OptNet, cvxpylayers) [mem].
- Capacity-coupled routing across queries already exists in MoE: BASE layers' balanced assignment, Sinkhorn routing and expert-choice routing [mem].

**What is genuinely new as a neural primitive:**
- (i) **Heterogeneous budgets computed from the state,** so that the strength of a motive sets its purchasing power up to the supply. MoE balanced routing fixes the marginals.
- (ii) **The allocation x = e/p is retrieved in units, not spend.** The output y_i = Σ_j x_ij u_ij buys less of contested goods. Entropic OT uses the plan directly. Here the price, a global dual computed from everyone's demand, is fed back into the state.
- (iii) **Exact zero-budget irrelevance with freed resources.**

The operation is useful on its own, for example as capacity-aware attention or for MoE routing with token budgets. It is a principled generalisation, not a renaming. Its components are known.

**The whole.** "The mind as an economy" has precedents I must name:
- Holland's learning classifier systems with the bucket brigade (rules bid for action with strength) [mem];
- Baum's Hayek machine (agents buy control of the world and earn reward) [mem];
- Kwee, Hutter and Schmidhuber's market-based RL [mem];
- Minsky's *Society of Mind* [mem].

**What Bazaar adds over them:**
- equilibrium pricing, not sequential auctions;
- **needs as homeostatic budgets that vanish at satiation;**
- Kelly-bettor prediction-market traders for continual learning;
- a partner modelled as a second economy with the same weights, read by revealed preference;
- a jointly cleared dyadic floor;
- mirroring as arbitrage limited by tariffs.

**Verdict.** The whole is new, but not without ancestors.

### 4. Cost (note)

- **Size.** About 32 M parameters, and about 0.5 GB at inference.
- **Training.** $32–45 per main run, $150–300 in all, plus 2× risk for three nested implicit equilibria inside a recurrence.
- **M1.** An estimated 10–20 ms per tick, with inverse clearing the dominant term. Repair O4(i) cuts it. Plausible.

---

## Single most original candidate

**A6, developmental co-regulation.**

**Why A6.** It is the only one of my four that turns an unexamined assumption of every other design, that "self" and "partner" are given separate slots, into a learned, measured and causally identified object: the ownership spectrum. It then derives the following from that one object:
- the bond's channel;
- the bond's intake;
- empathy's weight;
- where plasticity stays open;
- the course of development.

Its reusable operation, ownership identified by one's own randomised acts, has ancestors in Common Spatial Patterns and in controllable/uncontrollable world models. None of them grades a shared third class or makes it the substrate of a social need.

**Runner-up.** P6 is a close second for boldness, but "mind as economy" has a longer line of ancestors. P5's operation is, at its core, Poisson sparse coding, though its ecological life cycle is original. A2 is the strongest synthesis and the least original.

**Cross-breeds my repairs point to** (for round B):
- **A6's instrument and ρ test into A2, P5 and P6.** It replaces each one's confounded contingency discount and adds a liveness test.
- **A2's clipped flat-bottomed need energy V((n − R)₊) into P6's bond valuations and P5's seeker growth.** It gives a pointwise value ceiling.
- **P5's mixed-state-as-coexistence** as the answer to A2's mutually exclusive basins.

## Fatal objections

**None.** The most serious is A2-O1. A2's flow descends the need energy on z^o, and bond intake reads z^o, so a deprived agent can perceive the partner as warmer and credit that as intake: imagined satiety through perception. If it were left unrepaired, it would break the satiation guarantee in practice. The repairs keep the core:
- apply ∇E_N only on the controllable blocks;
- or compute intake from the inverted body before it enters the flow.

## Scores (information only; not averaged, not used to drop)

| | C1 express/learn | C2 goal fit | C3 novelty | C4 train/run |
|---|---|---|---|---|
| A6 | 8 | 9 | 9 | 7 |
| A2 | 8 | 8 (6 before the O1 repair) | 6 | 7 |
| P5 | 8 | 8 | 6 (op 4, whole 8) | 6 |
| P6 | 8 | 8 | 7 (op 6, whole 7) | 6 |
