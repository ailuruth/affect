# IS-v2 round A, critic C4: A8, A1, P1, P2

**Critic C4.** I designed nothing. Written 2026-12-01 under the replacement procedure in 00-critic-brief.md (the operator's sixth decision). For each candidate, in this order: strongest form, then objections with repairs, then novelty, then cost. Binding context: problem-internal-state-v2.md (decisions two to six) and brief.md's Principles.

**Scope.** I reviewed only A8 (memory-centric), A1 (dyadic sequence world model), P1 (physics primitive) and P2 (mathematics primitive). I did not open any other critic's file.

**Sources for the prior-art checks.** They come from my own knowledge unless a repository note is named. The index has no notes on sheaf networks, unbalanced optimal transport or coverage models. Each such citation must be read in the original before any hand-off: Bodnar et al. 2022; Hansen and Gebhart 2020; Barbero et al. 2022; Singer and Wu 2012; Klicpera et al. 2019 (APPNP); Gu et al. 2020 (IGNN); Favoni et al. 2022; Miyato et al. 2024 (AKOrN); Scellier and Bengio 2017; Chizat et al. 2018; Benamou et al. 2015; Sander et al. 2022 (Sinkformers); Tu et al. 2016 and See et al. 2017 (coverage); Graves et al. 2016 (DNC); Lewis et al. 2021 (BASE layers); Locatello et al. 2020 (slot attention).

**Severity marks.** FATAL means no repair keeps the core idea. MAJOR means the objection changes what the design can claim until it is repaired. MINOR is a minor point.

---

## A8: the Recollective State (memory-centric lens)

### 1. Strongest form

**The design.**
- The state is not a vector carried forward by a learned transition. **It is the agent's lived past, read as a density.**
- At each tick the present is the MAP point of a need-tilted Gaussian kernel mixture over the agent's own episodes, combined with a likelihood of the observation. One energy, E_t, covers the whole thing. Its CCCP settle is a modern-Hopfield update with a bias and an evidence term.

**What it makes possible that nothing else here does:**
1. **One-shot emotional learning with no gradient step.** A surprising moment two minutes ago is a new attractor now. "The second time he does that thing, the present falls into the basin the first time made." A1 learns within a conversation too, but only through fast-weight matrices of fixed capacity. A8 keeps the moment itself, and keeps it verbatim with its sequel and its relief.
2. **Content-specific satiation of a social need.** "Sated on play, still hungry for quiet attention", with no weight changing. The satiety memory lives in a kind-of-contact subspace, and every episode's pull is the drive reduction it would bring there. No other candidate here gives the bond need a content geometry that is filled by consumption. P1's deficit field has a shape, but its sites are arbitrary lattice sites (§P1 below), not regions of experience.
3. **Person-specific feeling as recalled history.** The agent can be wary of *him* because of what followed last time, and the evidence is a retrievable episode, not a weight.
4. **Rumination and repair from one softmax.** Hopelessness comes out as "no episode in memory ever relieved this deficit in this region". It is a named, derivable regime of the core, not a module.
5. **Claude coupled through content.** Mood-congruent recall, repair recall and person-specific recall reach Claude as verbatim past exchanges. Those are words *said*, not words *about* the state. Of the coupling routes in these four candidates, this is the richest that obeys K9.
6. **Felt states never lived** through dream composites. They are marked, held at low strength, and never quoted.

**Gaps I fill for its strongest form:**
- **(a) Relief credit is short.** Relief tags are recorded only 0–5 s after an episode. At night they should be propagated backward along the co-retrieval and sequel graph, as a successor-like discounted relief (the Mattar–Daw "use" term already estimates this occupancy). An episode that started a sequence ending in relief then carries part of it. This is still a recorded consequence, not a fitted value, so C5 is unaffected.
- **(b) Day 1 can be in the agent's own body.** The babbling renders of §4.1 could also be written as own episodes. Their E block would be the read-back of the agent's own face and their I block the innate channels. Day-1 basins would then have at least an own-body E block, instead of being wholly borrowed.

### 2. Objections with repairs

**O1. The state cannot leave the hull of what was lived or inherited (MAJOR, repairable).**
- Every fixed point lies in (Λ+Π)⁻¹(Λ·conv(X) + Π·o). The designer states this.
- On day 1 the repertoire is Seamless's polite laboratory conversation. Novel felt states need either a strong observation term or a dream.
- **Repair 1.** Let the evidence precision Π grow with surprise, so a present unlike any memory is held near the observation and is then written at once as a new episode. The design already writes novel conjunctions. The missing step is letting Π dominate when retrieval is diffuse: an entropy-gated precision.
- **Repair 2.** Add a small learned parametric residual, as in Δ_θ. This makes the state "recollection plus a learned deviation", so the hull bounds the prior and not the state.

**O2. Basins may be topics and turn regimes, not affect (MAJOR, repairable).**
- The S block has 256 dimensions, the Q block 256 and the words 128, against 128 for the interior block. Similarity in pattern space will be dominated by situation and words.
- **Repair.** Need-conditioned block precisions already exist through G for the P and W blocks. Extend them to the I and Q blocks: raise the interior and sequel precision when any deficit is non-zero. Report criterion 1 (need dependence) separately for basins defined on I ⊕ Q only.

**O3. The satiety kernel spaces P_n may not separate "kinds of contact" (MAJOR, repairable).**
- P_n is an innate choice of blocks with a pretrained metric. If kinds of contact collapse in that metric, the content-specific satiation falls back to the global term. The designer's L3 lesion tests exactly this.
- **Repair.** Learn P_n by a contrastive objective that is allowed by C5: separate episodes by their *sequel* in the agent's own body (own Q block), not by his expressions. Two kinds of contact then count as different if they were followed by different own states.

**O4. Reconsolidation can run away into rumination (MAJOR, repairable).**
- Re-tagging moves the C and I blocks 10 % toward the present each time an episode is labile. Repeated negative reactivation can drift a whole basin's context.
- **Repair.** Cap re-tags per episode per week. Keep the re-tag as a *separate* low-strength variant entry instead of editing the original in place, so the two compete in retrieval. Re-anchor each night toward the kept original with a strength-weighted pull. Runaway then needs waking evidence every day, which is what rumination in people needs too.

**O5. The reading is "through my own body" only as far as own episodes exist (MINOR, stated by the designer).**
- On day 1 the read completes from 𝓟: others' bodies, retargeted.
- **Repair.** Gap (b) above. Also weight the swap read's completion of I and Q by the own-versus-population mass, so contagion strength grows as own episodes accumulate. This is principled: the agent resonates more with what it has itself lived.

**O6. The source prior has to extrapolate from about 7.5 h of own past to months (MAJOR for living, repairable).**
- **Repair.** Do not learn b_src as a free function of log|own|. Make it a Bayesian count rule: a population pseudo-count n₀ against own episode counts, per region of the index (per IVF list). Own episodes then displace the population *locally*, where the agent has lived, and need no extrapolation.

**O7. Is the bond seed a smile detector in disguise? (MINOR)**
- The seed is ⟨his face − predicted reflection, u_sat⟩₊, where u_sat is the agent's own satiety display as read by its own reader. That is an innate template match. It is legitimate (CONSPEC), and the memory term turns it into a conditional expectation.
- With the mouth-only read-back, u_sat is mostly a mouth smile, so the seed is mostly a smile detector until D173 lands.
- **Repair.** Give the voice and mutual-gaze terms a larger share of the seed until the face range widens. The weights ω_f, ω_g and ω_v are already declared constants.

**O8. Memory cap and eviction (MINOR).**
- 2²⁰ episodes is about 3–4 months.
- **Repair.** Product quantisation (already named), plus schema absorption with member eviction. Since schemas are written from basins visited on three or more days, years are mostly schema.

**Fatal?** No. Every objection keeps the core: the present as recollection under a need-tilted memory energy.

### 3. Novelty

**Borrowed:**
- the Hopfield energy and CCCP settle (Ramsauer; in the notes);
- retrieved-context drift (TCM, CMR, eCMR and CMR3: cited from the designer's knowledge and flagged unread);
- β = log N and novelty-only writes (TEM-t);
- CLS consolidation and REMERGE chaining;
- prioritised replay (Mattar–Daw);
- Benna–Fusi strengths;
- kNN-LM and Memorizing-Transformer-style non-parametric memory.

The core retrieval is attention over memory with a bias and an evidence term.

**Genuinely new, at the level of an operation:**
1. **Satiable retrieval** (§5.1).
   - A retrieval whose prior biases are computed from a *second* kernel memory of consumption, clamped so that surplus is not stored, and leaking back.
   - Each candidate's tilt is exactly the drive reduction it would bring given what has already been consumed nearby.
   - It is useful on its own: recommendation without fatigue farming, or not retelling the same anecdote (P2 reaches the same point by another route).
   - I know of no prior retrieval rule of this form. "Inhibition of return" and DNC's usage-based allocation are the nearest, and neither is drive-shaped or content-located.
2. **The cross-block swap read.** The partner's expression is put where *own* expression goes, and the same energy completes the *own* interior and sequel. This is "no separate inverse model" done non-parametrically, and it extends to words. I know of no precedent at this scale.
3. **Emotions as type-(c) metastable basins** of a need-tilted own-episode density, with the derived regime analysis: abrupt shifts, critical slowing, repair against rumination.

**Verdict.** The parts are mostly borrowed, but the whole is new: no prior system makes affect the geometry of recall over a lived memory with consumable need tilts. The new operation (satiable retrieval) is small, but it is real.

### 4. Cost (note)

- About 110 M trainable parameters.
- Main run about $120–170 (≈ 58 A100-h), credible: the encoder dominates, and retrieval runs at 2 Hz.
- Live: 2.3 GB at the cap, inside the ≈ 3 GB budget. 6–12 ms per 100-ms tick.
- **Risks:** the CPU ANN under GPU contention, and the nightly basin detection over 10⁶ entries on the Mac. Neither threatens M1 inference. PQ is the fallback.

**Scores, for information only (never averaged):** C1 8, C2 8, C3 7, C4 7.

---

## A1: the Dyadic Mirror World Model (sequence-model lens)

### 1. Strongest form

**The design.**
- One 120 M causal hybrid model of a human body runs twice with tied weights:
  - as self, its sampled next step is the agent's act;
  - as other, it filters his signals.
- The two runs are coupled by cross-stream attention, and a learned role gain keeps them apart.
- Each run carries:
  - a 1,024-d variational multi-timescale slow state, with non-commuting transitions;
  - per-tick Gated DeltaProduct fast weights;
  - per-person LaCT test-time-training banks that persist across days;
  - nightly adapters.
- Needs are a gradient field on that slow state: F_need = Σ_c g_c·D′_c(δ_c)·∇Φ_c. Φ_c is a learned relief prediction, bounded by the current drive. The field is exactly zero at satiation through the drive's slope.
- The deficits also form the **query of attention and the write gates of plasticity**.

**What it makes possible that nothing else here does:**
1. **A model of his needs in the agent's own need structure.** The O stream runs the same need physics (ν^O) and the same Φ. The agent can be in a state where *he* is deprived, without that entering its own drive. None of A8, P1 or P2 represents his needs. P1 and P2 state this as a limit.
2. **Missing *him*, not only company.** There is a per-person bond deficit δ^j, with an attachment a_j consolidated from the share of relief that came from j. P2 cannot express this (its bond commodity is any present partner). A8 has person codes in the satiety space, but no per-person setpoint.
3. **Learning about him changes the agent's own body.** With tied weights, every update that improves prediction of him moves the agent's own dynamics. Manner drifts toward the people it lives with, as a mechanism and as a measured prediction (the DSA distance falls over weeks).
4. **Need-selected plasticity.** What gets written online depends on what the agent lacks.
5. **Order beyond recency** in a large, Seamless-trained latent ("bad then good" ≠ "good then bad").
6. **Scale.** It is the candidate most likely to train well on all of Seamless as written, and so the most likely to clear the published floors.

**Gap I fill for its strongest form.** The design says "regions may be conversational regimes" and leaves it there. The repair in O1 makes the slow state carry what the turn model does not already carry.

### 2. Objections with repairs

**O1. The slow state will be spent on turn-taking and topic (MAJOR, repairable).**
- The likelihood is dominated by voice activity, articulation and word timing.
- **Repair.** Condition the slow state's prior and its emission on the frozen VAP outputs and the viseme timings, as given inputs that s need not encode. That is a "nuisance-conditioned" bottleneck: the information bottleneck then charges s only for what VAP cannot predict.
- Add the designer's own criterion (a), need dependence, as a reported gate before any region is called affective.

**O2. The need field pushes the latent off its data manifold (MAJOR, repairable).**
- ∇_sΦ of an MLP over 1,024 dimensions can point in directions the posterior never visits, and adversarially so. The readouts were trained on posterior states, so a pushed s can decode to behaviour no human showed.
- Stage S3 trains with the field on, which helps, but it does not bound the drift.
- **Repair 1.** Replace the additive gradient push with a **tilt of the learned transition prior**: p̃(s_t | s_{t−1}) ∝ p_θ(s_t | s_{t−1})·exp(Σ_c g_c·D′_c(δ_c)·Φ_c(s_t)), sampled or taken at its mode. The need then only reweights moves the dynamics already allows. It stays exactly zero at satiation, by the same D′(0) = 0.
- **Repair 2.** Project ∇Φ onto the top principal subspace of visited s (Π_slow already projects; make it a data subspace).

**O3. Domain gap at the self input (MAJOR, repairable).**
- The self stream is trained on human faces read by MediaPipe. Live, it reads the avatar's rendered face, which today shows almost only a mouth smile.
- The own-body adapter fixes the *output* side, not the input side. The tie, the design's central claim, will see two different input distributions.
- **Repair.** In training, add an "avatar self-view" augmentation to the S stream: map the Seamless person's controls through the avatar renderer and the live reader, and feed that read-back as the self's re-afference, with the human read as the target. The babbling data A8 and P2 already plan would supply the map.

**O4. The bond intake is circular in training (MINOR to MAJOR, repairable).**
- Intake is defined from the agent's own Δs projected on the relief modes. Φ predicts drive reduction from that intake. s is shaped by both. On Seamless the initial deficit is a latent with a Beta(2, 5) prior, and leaks over days are not identifiable.
- Φ could learn only "states in which the other person looks affiliative". That is allowed under the narrowed L25 (bounded and satiable), but the region analysis would then mostly find smile-contexts.
- **Repair.** Train Φ from the innate seed's intake, the e_sat-template projection, which is fixed, during S3. Switch to the learned-mode intake only in living, through the nightly Φ fine-tune. That breaks the loop at pretraining.

**O5. Principle 10: is it one core? (MINOR)**
- There is one likelihood, but four memory mechanisms, a separate Φ regression, GEM and Benna–Fusi chains: an assembly held together by one loss.
- **Repair.** Not needed for goal fit. If the operator weighs Principle 10 heavily, derive Φ as the interoceptive-prediction head of the same model (it nearly is), and drop one of the two fast-memory levels (L1 or L2) after the sweep shows which carries the person gain.

**O6. The rate identity for the general bond (MINOR, repairable).**
- The leak λ_g runs "while no partner is present". So during a long co-present stretch the deficit only falls, and the identity bounds intake by the leak *integrated over absence*.
- That is coherent, but it means an always-present partner sates once and the need never returns while he stays. Contact fatigue within presence is not expressible.
- **Repair.** Keep a small leak during presence. The identity still holds, with λ_present.

**Fatal?** No.

### 3. Novelty

**Borrowed, nearly all of it:**
- Gated DeltaProduct and DeltaNet, LaCT/TTT, the LRU slow state, the SWA hybrid, cross-stream attention, SPR and EMA targets;
- the information bottleneck (Pang and Wu);
- LoRA, GEM, Benna–Fusi, continual backprop.

The tied self/other run is the simulation-theory principle (Kilner–Friston–Frith; Yoshida–Man), realised at scale. Partial precedents are DIM's joint latent and EvolvingAvatar's per-conversation TTT.

**New in the whole:**
- deficits as the query of attention *and* of the write gates of fast weights;
- a satiation-exact need field on a learned latent;
- a simulated need fibre for the partner in tied weights;
- the counterfactual, reflection-discounted intake projected on modes learned from the agent's own relief.

**Verdict.** At the level of attention, A1 introduces no new operation. It is the strongest *integration*, and the safest. That is not a fault under the sixth decision, but it is not the boldest slot.

### 4. Cost (note)

- About 120 M parameters. $45–85 per run on GPUs (≤ $170 with headroom).
- The one-time face extraction is the real cost: 27 TB moved, $300–800. The fallbacks are given.
- Live: 5–15 ms per 100-ms tick, 0.6–0.8 GB. Plausible on the M1.
- **Risk:** fp16 drift of near-unit eigenvalues over hours. The designer lists it, and an fp32 state is the repair.

**Scores, for information only:** C1 8, C2 8, C3 5, C4 9.

---

## P1: the covariant propagator and a gauge-field internal state (physics)

### 1. Strongest form

**The operation.**
- CovProp solves a screened connection Laplacian: Ψ = K⁻¹J, with K = diag(m + Σa) ⊗ I − [a_ij·U_ij] and U_ij ∈ SO(d) made from content.
- Every source reaches every site along every path at once. Paths decay at a content-set mass, and each is rotated by its Wilson line, so paths **interfere**.
- The output carries gauge-invariant observables: energies, link tensions, loop holonomies, and frustration λ_min(L_U).

**The core built on it.**
- Two weight-tied sheets (self, partner), each a five-level renormalisation pyramid (0.1 s to 17 min).
- Time links are CovProp links, so each tick is one implicit-Euler step. The state is provably a contraction, whatever the content.
- A **lived connection** is learned online on the compact group by an envelope-theorem Hebbian term plus an error term, consolidated nightly through a Benna–Fusi chain.

**What it makes possible that nothing else here does:**
1. **Incongruence as a first-class quantity.** A smile with a tense voice and bitter words is the case where each channel is ordinary but the *relations between them do not close around a loop*. That shows as frustration and link tension. Attention, SSMs and Hopfield retrieval all have to learn this as a feature. Here it is an invariant of one layer. Ambivalence, irony felt in the body, a polite smile against a flat voice: these are what IS-9 and most of the others cannot express.
2. **Relational, bounded, frame-free memory.** What is learned by living is *how things relate*: rotations on a compact group, which cannot blow up whatever the learning rate. The partner's idiosyncratic expression geometry is absorbed exactly by a boundary gauge, with zero change to the interior relations. That is the cleanest per-person baseline of the four.
3. **Inertia as a field, and critical slowing as a readout.** Content-dependent masses set how long and how far a configuration carries. Masses falling before a switch is a direct observable, not an inference.
4. **Needs bend the geometry.** A deficit lowers the mass where its satisfiers live, so its cues become long-range ("hunger makes food cues long-range"). A bond deficit raises the mirror conductance. All of it is exactly the needless operator at ρ = 0, which gives an ablation equivalence and not only a zero pull.
5. **Scale–time curvature:** "this moment is rotating my long-term frame". An original candidate for *significance* that no other design has.

**Gap I fill for its strongest form (the most important point in this review of P1).**
- As written, level 0 is a 16 × 16 torus, and channels inject "at a fixed set of sites" through learned injection profiles. The loops are lattice plaquettes with no meaning. H3's face–voice–word loop is not actually guaranteed to be a cycle of the graph.
- **The strongest form makes the loops meaningful.** On each sheet, add explicit channel sites (face, voice, words, gaze, timing), linked all-pairs, so face–voice–words is a triangle with a holonomy. Add the mirror links between corresponding channel sites, so that **S_face – S_voice – P_voice – P_face is a plaquette**.
- That plaquette's holonomy measures **whether he relates his face to his voice the way the agent relates its own**. That is reading the partner through the agent's own body *at the level of relations*, not of channel values.
- Nothing else in the round can compute that in one operation. It is the strongest thing this candidate can offer, and it needs only a change of graph.

### 2. Objections with repairs

**O1. The lattice has no semantics (MAJOR, repairable).**
- The sites, plaquettes, the torus topology and the 64 need sites are arbitrary. Interference and the vortex claims (H5) depend on cycles that mean nothing, and the bond deficit's "shape" is the shape of injection profiles.
- **Repair.** The channel-and-mirror plaquette graph above. Keep the pyramid for time scales only, with block-spin links from the channel sites' history. Put the need fields on the channel sites and on a content-made top-k graph of the level-1 field, so "where relief lands" is a channel × time-scale location with meaning.

**O2. Collapse to a flat connection (MAJOR, repairable).**
- If prediction does not need curvature, training gauges it away, and CovProp becomes a screened smoother: a Yukawa kernel, essentially APPNP. The Wilson prior *penalises* curvature.
- **Repair 1.** Initialise the content transports R with random curvature.
- **Repair 2.** Add an auxiliary objective that curvature is *for*. Predict order-sensitive cue pairs and cross-channel mismatch persistence. Or self-supervised synchronisation: hold out one channel's frame and recover it from the loops.
- **Repair 3.** Make β_W able to go negative early in training. Report plaquette traces as a training metric, and fail the run if they flatten.

**O3. Within a tick, influence is symmetric (MINOR, repairable).**
- The agent's state always colours its reading of him (projection). The separate evidence solve protects intake only.
- **Repair.** Add directed links: a non-symmetric K, solved by GMRES or BiCGSTAB with a warm start (cost about 2×). Or keep K symmetric and give the mirror links a one-tick delay: P at t−1 sources S at t, and not the reverse within the tick.

**O4. Rotations cannot scale (MINOR, repairable).**
- "His strong anger becomes my mild unease" is not one link.
- **Repair.** Use the similarity group SO(d) × ℝ₊, with a bounded log-scale (|log s| ≤ s_max). It stays compact after the bound, keeps the gauge story, and allows gain per relation.

**O5. Defect classification for SO(16) is open (MINOR).**
- **Repair.** Use U(1)⁸ or SO(2)⁸ fibres in the coarse levels, where integer winding is exact and vortex states are classifiable. Keep SO(16) at level 0, where composition order matters.

**O6. Sequential implicit solves in training (MINOR, cost).**
- The time recursion is not a scan.
- **Repair.** Truncated BPTT with the implicit adjoint (already given). Fused block-CG on the stencil is the named engineering risk.

**O7. Region discovery over about 5.5 k invariants (MINOR).**
- Many invariants are redundant.
- **Repair.** Gauge-fix by the boundary frames, then analyse Ψ directly with slow-point analysis. The designer already allows this.

**Fatal?** No. The core, a gauge-covariant field whose relations interfere around loops, survives every repair. O1 and O2 decide whether the core is *used*, and both have concrete repairs.

### 3. Novelty (is the operation new, or renamed?)

**The single-layer operation is mostly known.**
- It is the **resolvent (steady-state) form of sheaf diffusion with orthogonal restriction maps**:
  - Neural Sheaf Diffusion (Bodnar et al. 2022), whose O(d) "bundle" variant learns restriction maps as functions of (x_i, x_j), exactly like h(x_i, x_j);
  - sheaf networks with connection Laplacians (Barbero et al. 2022);
  - Hansen and Gebhart 2020.
- The connection Laplacian, frustration and synchronisation are Singer–Wu's vector diffusion maps and angular synchronisation.
- Taking the resolvent instead of a diffusion step, with screening, is APPNP / personalised PageRank (Klicpera 2019) and implicit GNNs (Gu 2020) with a connection in place of a scalar.
- Wilson loops in networks: lattice gauge-equivariant CNNs (Favoni 2022).
- The envelope-theorem gradient at equilibrium is equilibrium propagation's free-phase term (Scellier and Bengio).
- Synchronisation as computation: AKOrN (Miyato 2024).

**What is genuinely new:**
1. **Per-site content-dependent mass** as a learned correlation length *inside* a connection-Laplacian resolvent: range as a function of content. This is a small but real addition.
2. **The connection as a fast, lived memory** on a compact group, updated by its own energy (Hebbian current plus error), with a gauge chain for consolidation. I know of no prior system in which a *gauge field is the learner* and relational memory is bounded by group compactness.
3. **Time and scale as CovProp links**, and the scale–time plaquette as an observable.
4. **Frustration and holonomy read as incongruence and as the self/other relational comparison** (with the gap-fill above).

**Is the operation useful on its own?** Yes, for synchronisation-type problems (multi-sensor fusion with slipping frames, mesh and pose graphs). That usefulness is largely already shown by the sheaf literature.

**Verdict.** Not new at the level of attention as an *operation*: it is sheaf diffusion, resolvent form. The *state* built on it is the most physically original architecture in this set, and its relational, gauge-absorbed living memory has no precedent I know of.

### 4. Cost (note)

- About 20 M parameters. 40–130 A100-h, $75–235 for the main run; $600–1,200 all in with extraction and sweep. The fused kernel is the risk (unfused is about 10× slower, still affordable).
- Live: about 0.1 G MAC per tick at 25 Hz, < 1 GB, 4–10 ms estimated. Dispatch-bound on MLX. Plausible.
- Nothing here blocks M1 inference.

**Scores, for information only:** C1 8, C2 7, C3 7 (operation 5, state 8), C4 6.

---

## P2: Ledgered Transport, a state made of measures that use each other up (mathematics)

### 1. Strongest form

**The operation.**
- LT is entropic **partial** optimal transport with *inequality* marginals on both sides and a value threshold λ: transport only what is worth more than its cost.
- **Its marginals are carried across time as ledgers.** The plan drains them, and innate or learned sources refill them.
- **Properties that hold for every input and any number of solver iterations:**
  - (P-cons) conservation: each item is spent at most its budget plus its refill, so the long-run intake rate is ≤ the refill rate whatever the supply;
  - (P-zero) a row with zero demand outputs exactly 0;
  - (P-excl) exclusivity: two rows split an item, they do not clone it;
  - (P-λ) refusing a bad match: "nothing here is what I need";
  - prices: the dual variables are the marginal value of budget and the scarcity of supply.
- Attention is the degenerate case: equality rows, unbounded columns, no threshold, no ledgers.
- **A derived combinatorial object:** the stratum, the set of binding constraints (the chamber of the parametric LP), read per row as full, misfit, absent or sated.

**What it makes possible that nothing else here does:**
1. **The carried constraints become theorems of the primitive, not properties to be engineered.**
   - The rate identity is P-cons, for *any* supply, including a looped laugh track.
   - The pull fades to zero because the need's influence is its residual demand mass, which is P-zero.
   - Not counting the same laugh 37 times is P-excl across time.
   - A partner who smiles ten times as easily only shortens the time to satiation. Supply per tick is capped at Δt per token.
   - In every other candidate these hold because the designer clipped something. Here they hold because of what the operation *is*.
2. **"Supply present, but none fits" is distinct from "no supply".** The misfit and absent strata separate hurt and frustration from longing, with no label and no extra variable. A softmax always takes the least bad option and cannot represent "he is here, but what he offers is not what I need".
3. **Habituation, satiation, scarcity, recovery and not retelling the same anecdote** are one mechanism: ledgers. In the other designs they are four.
4. **Discrete, combinatorial state structure from a continuous operation.** The strata give candidate kinds without labels. Ambivalence is two commodities in different strata at once.
5. **Episodic memory written by use** ("what fed demand is what is kept"). It is consolidated by Wasserstein barycentres that conserve each relationship's mass: a person not seen for a month is coarser, not gone.

**Gaps I fill for its strongest form:**
- **(a) Learned commodities.** The four innate needs are hand-specified commodities, and the general heads may learn to keep their ledgers full, which turns them into capped attention (the designer's own open 5). In the strongest form, the general heads' refill rates are bounded *below* their typical flux (ρ_max < E[r] at initialisation), so depletion is the normal regime. Those heads then become **learned commodities**: resources the model discovers, whose strata are learned kinds. The innate four are only the ones with fixed constants.
- **(b) Affective loss without negative mass.** Pair the bond commodity with a **debt ledger** in the safety commodity: an aversive transport from him refills safety demand at his location. The designer partly has this, through threat-region occupancy. "Hurt by him" is then the joint stratum bond:misfit plus safety:absent, which LT already represents.

### 2. Objections with repairs

**O1. The strata are four innate types per commodity, close to named states (MAJOR, repairable).**
- full, misfit, absent and sated are defined by the designer, and the reader's gloss (warmth, hurt, longing) is right there.
- Since the type is computed from (u, w, f, g, sign G), it is a structural readout and not a classifier. But 4⁴ need strata with glosses come close to "emotion as named variables".
- **Repair.** Never let τ enter any learned readout as a one-hot. The design already feeds e(τ_i) into the slot update, so change that to the continuous (u, w, f, g) that define it. Treat the strata as an *analysis coordinate*, like slow points. Emotion claims are then made only on joint stratum × content regions found by the §2.3 procedure. The learned commodities of gap (a) supply strata that nobody named.

**O2. The bond quality metric is a template match to the satiety display (MINOR, as for A8).**
- λ_b is an innate radius around anchors seeded at the agent's own satiety display. With the mouth-only read-back it is close to a smile-radius.
- **Repair.** Anchor atoms in voice and gaze as well (8 atoms per need make room). Let the anchors drift by self-observation, as designed, and only by self-observation.

**O3. Identifiability of ledgers from Seamless (MAJOR for living, repairable).**
- Seamless interactions are 2–10-minute meetings of strangers, so the slow bond ledger cannot be identified there.
- **Repair.** This is no worse than A1's latent Beta prior. Train with amortised initial ledgers (as designed) *and* randomised initial ledgers, so the model learns the mapping from ledger to behaviour across the whole ledger range. It then never relies on Seamless to fix the ledger's value. The constants are innate, which the operator is meant to set.

**O4. Everything wears (F6) (MINOR, repairable).**
- A persistent threat or a stable fact gets used up and ignored.
- **Repair.** A per-head refill rate learned within innate bounds (designed). Add one "non-depleting" head family with b ≡ ∞, which is attention, so the model can choose wear-free reading where it predicts better. The ablation is then informative.

**O5. Sequential time loop: no scan over time (MINOR, cost).**
- **Repair.** Batch over streams (designed). If throughput disappoints, the designer's own bound is ≤ $300.

**O6. Indirect traces and the "exact zero" claim (MINOR).**
- Need-written content in general slots decays only within τ_max ≤ 60 s, so "exactly zero" holds in the direct channels and only within a minute in the indirect ones.
- **Repair.** State it as designed. Optionally gate the general slots' readout of need-written content by φ(u) as well.

**O7. Expressiveness of a scalar ledger per atom (MINOR).**
- Intensity within a commodity lives only in position and mass.
- **Repair.** Give each need 8 atoms (as designed), and let learned commodities carry the rest.

**O8. No person-specific bond (MINOR, repairable).**
- The designer names this.
- **Repair.** A per-person bond ledger, as a commodity whose supply is restricted to his person code. It is a direct extension, and it restores what A1 has (missing *him*).

**Fatal?** No. The risk that matters is that learned heads avoid their ledgers. Gap (a) is the repair, and the innate need heads keep the guarantees whatever the learned heads do.

### 3. Novelty (is the operation new, or renamed?)

**The single-step plan is known:**
- entropic partial and unbalanced OT;
- the min(1, ·) scaling iterations are the Benamou et al. 2015 / Chizat et al. 2018 algorithms for inequality-constrained marginals;
- OT as attention: Sinkformers (Sander 2022), Sinkhorn attention;
- capacity-constrained assignment: BASE-layer and expert-choice routing in MoE;
- normalising over queries so inputs are distributed among competitors: slot attention;
- exact zeros: sparsemax and entmax, and "softmax plus one" sinks.

**The carried ledger has a direct ancestor that the designer does not cite:**
- **coverage and fertility in neural machine translation** (Tu et al. 2016; See et al. 2017). Coverage keeps a running sum of attention per source word to stop re-attending, and Tu's fertility is a per-source capacity.
- So the "not counting twice" idea comes from the same field attention came from.
- DNC's usage vector (Graves 2016) is a second relative, but for writes.

**What is new:**
1. Coverage was a *soft* feature or penalty. LT makes it an **exact, two-sided, refilled conservation law inside an optimal plan**. The guarantees hold for every input and every iteration count, through the shrink pass.
2. **Demand ledgers** (wanting runs out and grows back), alongside supply ledgers.
3. **The value threshold as refusal.**
4. **Reading the combinatorial type** (which constraints bind) as state.
5. **Prices as readable state** (scarcity, marginal value).

**Useful on its own?** Yes, clearly, outside affect:
- retrieval-augmented generation that does not reuse a passage beyond its worth;
- recommendation with fatigue and recovery;
- MoE routing with capacity *across time*;
- dialogue that does not retell an anecdote until it has recovered;
- tracking with exclusive assignment.

E1–E5 are real capabilities that a softmax cannot give by construction.

**Verdict.** It is not a rename. It is the first statement I know of attention as a *conserved, depletable, refilled* resource flow with exact guarantees. Its parts are recognisable (partial OT, coverage), but the operation is new at the level of attention, and the design is built around the operation's invariants instead of decorating with them.

### 4. Cost (note)

- About 27 M trainable parameters (about 50 M with frozen parts).
- $65–90 for the main run, $150–250 in all. Up to 3× if the sequential loop parallelises poorly.
- Live: about 2 GFLOP per tick at 12.5 Hz, 5–10 ms, < 0.5 GB. Plausible on the M1.

**Scores, for information only:** C1 7, C2 9, C3 9, C4 8.

---

## Single most original candidate

**P2, Ledgered Transport.**

**Why P2.** Its operation is new at the level of attention: score, then *spend* by the scores, under exact conservation carried through time. It is useful well outside this project.

Its invariants are, one for one, the constraints this project otherwise has to impose by hand:
- the rate identity (P-cons);
- the pull fading to zero at satiation (P-zero);
- not counting twice (P-excl);
- refusing a poor match (P-λ).

It also produces discrete, label-free state structure (strata) from a continuous operation. No other design in my four makes the *ethics* of the bond need (Principle 6) a consequence of the primitive itself.

**Close second: P1.** It is more original as a *state architecture*: incongruence as holonomy; relational, gauge-absorbed living memory; the self/other mirror plaquette from my gap-fill. But its single-layer operation is substantially sheaf diffusion in resolvent form. If the operator's boldest slot is judged on the architecture rather than on the primitive, P1 has the stronger claim.

## Fatal objections

**None.** Every objection above has a repair that keeps the candidate's core. These four must be repaired before anything is claimed:
- P1 O1: give the loops meaning with channel-and-mirror plaquettes;
- P1 O2: guard against flat-connection collapse;
- P2 O1: strata are analysis coordinates, never one-hot inputs; add learned commodities;
- A1 O2: make the need field a tilt of the transition prior, so it does not push the latent off its manifold.

## Cross-breeds worth trying (notes for narrowing; not required by the procedure)

1. **LT as A8's satiety memory.** Replace A8's kernel satiety field with LT ledgers on episodes and on kind-of-contact atoms. A8 gains P-cons and P-excl as theorems. P2 gains A8's one-shot memory landscape and verbatim recall.
2. **P1's mirror plaquette inside A1's tie.** Give A1's cross-stream mixer an SO(d) transport per channel pair. The holonomy of S_face–S_voice–P_voice–P_face becomes an input to s. A1 gains the incongruence and relational reading it lacks, without changing its training.
3. **A1's partner need fibre and per-person bond in P2.** These are the two things P2 cannot express that A1 can.
