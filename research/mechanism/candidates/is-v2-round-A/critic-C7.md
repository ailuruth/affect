# IS-v2 round A, critic C7: A5, A4, P3, P4

Independent critic C7, written 2026-12-01. I designed nothing in this round. I did not open any other critic's file.

**Candidates reviewed:**
- two lens designs: A5 (neuromodulation) and A4 (test-time learning);
- two new-primitive designs: P3 (chemistry) and P4 (biology / immunity).

**Procedure:** the REPLACEMENT PROCEDURE of 00-critic-brief.md (the operator's sixth decision). For each candidate, in order:
1. the strongest form;
2. objections, each with a repair;
3. novelty;
4. cost, last.

Then my single most original candidate, and the fatal objections (there are none).

**Binding context read:**
- problem-internal-state-v2.md, decisions two to six;
- brief.md, Principles 1–10;
- the designer brief and the primitive addendum.

Where I checked a claim, I did the algebra myself. Those checks are marked **[checked]**.

---

## A cross-cutting objection, stated once (it applies to A5, A4 and P3; P4 already avoids it)

**The self-prediction loop.** In Seamless training, the self seat's future is *exogenous*: it is a recorded human. Live, the self seat's future is the agent's *own output*, and that output is produced by readouts of the same state that is learning to predict it. Any online rule that minimises prediction error on own-output channels can therefore lower its loss by making the output more predictable from the state. That is habit amplification: the agent clones its own behaviour, and expressive range shrinks over weeks.
- **A4** says so outright: "Claude's own words come back as own-words values in the inner loss. So the learner learns its own verbal habits."
- **A5** has the same loop: P^sh learns from the self seat's next-observation error.
- **P3** has it too: its online rate rule includes "next own proprioception through V_s's soma".
- **P4 avoids it.** It writes "L_self is trained on Seamless only… self-cloning its own behaviour would be a habit loop."

**Repair (any of the following, cheapest first):**
- (a) Live, set the base precision or loss weight of *own-efference* channels near zero. Keep the *re-afference residual* (read-back minus the efference prediction, which carries real body and render noise), the need channels and all partner channels.
- (b) Learn the own-output channels only at night, mixed with Seamless humans, as P4 does.
- (c) Add an entropy floor on the readouts' predictive distribution over lived days, monitored as a nightly metric.

None of these touches a core idea.

---

## A5: Neuromodulated dyadic state

### 1. Strongest form

A5 is the only candidate in my set where **an emotion is partly a way of learning**. Its processing metric 𝒢 includes the term J^Δ_rᵀ F_P J^Δ_r. So two states with the same face and voice are *different emotions* if the same next minute would teach them different things: "same face, different lesson" (§2.5c). If it works, it makes possible four things no other design here has together.

- **A tractable theory of mind at the level of "how", not "what".**
  - The partner is read as the 72-d setting of the agent's own chemistry that makes the agent's own substrate, in his seat, behave as he does (§3.3).
  - Inverting a 72-d modulator is cheap, and its identifiability can be checked through the rank of 𝒢 on the partner seat.
  - Inverting content, as A4 and P4 do with whole states, has no such handle.
  - "Feeling him" is then a literal operation: run my own body at his setting (the as-if rollout).
- **Missing him as a receptor state** (C7, the opponent-rebound derivation, **[checked]**: the deficit fraction is 1 − e^{−κ(μ₁−μ₀)}). Weeks with one person down-regulate the receptors his presence keeps busy, so his absence gives a below-baseline mode for days.
  - This is separate from the bond deficit.
  - No other candidate distinguishes "I need contact" (a deficit) from "I miss *him*" (withdrawal from a specific chronic exposure).
  - It is Solomon–Corbit's opponent process, and it falls out of one line of receptor dynamics.
- **Regionally mixed modes with few numbers.** Topographic release (C3) lets one chemical be high over voice and timing and low over the face. A blended state such as "warm voice, guarded face" is expressible without a content variable for it.
- **Bounded modulation by construction.** The receptor law (C1) is saturating and occluding, so |ψ| < s. No modulator can drive any site out of range. That is a cleaner guarantee than FiLM or hypernetwork modulation gives.

**Gap filled:**
- The design says roles of nuclei "differ between runs". The invariant 𝒢-geometry is the right answer, and I would make it operational. Report emotion regions only as 𝒢-isometry classes. Compare seeds by the Gromov–Wasserstein distance between their 𝒢-embedded region sets.
- That gives the operator a seed-stable object to inspect, which the design implicitly needs.

### 2. Objections with repairs

1. **The release latent may learn conversation phase, not affect** (the designer's open item 1). Turn state, speaking-versus-listening and topic boundaries are exactly the "slow, global, multi-channel" factors that the §2.3 argument says the bottleneck buys first.
   - *Repair:*
     - feed VAD state, the VAP projection and turn phase to the nuclei *prior* as known causes, so the KL charges nothing for them;
     - add a small mutual-information penalty between r and the turn state (an adversarial predictor);
     - put the vendor and session in the temperament code e.
   - *Check:* the M6 slot plus the Calhoun test inside fixed turn phases.
2. **A train/live gap in who drives r.**
   - In Seamless training, r comes from the posterior q_φ, which uses a 3-s lookahead.
   - Live, the self seat's r comes from the nuclei prior (C4). The substrate has mostly seen posterior-quality r.
   - *Repair:*
     - in a share of training chunks rising to 50 %, drive the self seat's r from the prior (C4), not the posterior: scheduled sampling for the chemistry;
     - distil the bidirectional posterior into the causal one with a KL, as already planned for the partner.
3. **The mode channel ι₅ feeds its own definition.**
   - ℛ^A is fitted to the agent's bond-relief episodes, and relief includes ι₅ itself.
   - So once ι₅ dominates (w₅ → 1), relief episodes are defined by "he is in the mode I am in when relieved", and ℛ^A drifts toward whatever modes co-occur with itself. That is a self-referential fixed point, and it can wander.
   - *Repair:*
     - fit ℛ^A only on relief carried by channels 1–4 (the innate bodily forms);
     - or cap w₅ ≤ 0.5;
     - or refit ℛ^A nightly with ι₅'s share of the relief subtracted.
4. **Nuclei learning uses relief from his signals as reward** (§5.2).
   - R_t includes bond drive reduction, so the release policy learns which of the agent's modes make *him* affiliative while in deficit.
   - S2 bounds the value by the current deficit, and S1 makes it zero at satiation. That fits Principle 6 as rewritten (a satiable need, learned from by living).
   - It is still the one learned component in A5 whose signal is his expressions, and the critique must name it.
   - *Repair (if the operator wants it stricter):* exclude ρ_bond from R_t for the live nuclei learning, and let bond couplings G_bond, G′_bond learn only in dreams, where "dream intake is never intake" holds. Alternatively, keep it, with a switch like A4's ω.
5. **Node perturbation on a 72-d release policy is very slow.**
   - Bond relief events are few per day and delayed by minutes. The variance of (R − R̂)·ε/σ² over a day of a handful of relief episodes will swamp the signal for weeks.
   - *Repair:* make the dreams (§5.3, 2a) the main credit route, since they give model-based gradients. Better still, differentiate R̃ through the simulated reservoirs with respect to G, G′ and H: the dream is a differentiable rollout of the agent's own model. Keep node perturbation only as the live correction.
6. **Two conflicting feelings on the same sites cannot coexist** (the designer's own limit 1).
   - *Repair that keeps the idea:* make release partly *content-addressed*. Let each nucleus's site positions ζ_ks shift with a 2-d offset predicted from ŝ_t, so a chemical can be released "where the partner model is" versus "where the self model is". Alternatively, raise S from 3 to 8 and let ARD prune.
7. **The innate receptor-adaptation constants** (τ_R, κ_R) decide whether every warm evening ends in a gloomy morning. Seamless cannot set them.
   - *Repair:* set κ_R from the human hedonic-adaptation and affective-contrast literature as a prior, and expose it as one of the few constants the operator tunes by living with it. That is legitimate under the fourth decision: judged first by the operator live.
8. **𝒢 is expensive and second-order.** It needs the Jacobian of the plasticity step with respect to r.
   - *Repair:* it is used for analysis, offline. Use forward-mode JVPs with 72 tangents and a Hutchinson estimate of the F_P term. It is not needed at runtime.

**Fatal:** none.

### 3. Novelty

**Borrowed:**
- low-dimensional modulators rescaling a large recurrent network (NM-RNN, Costacurta 2024; Doya);
- neuromodulated plasticity (backpropamine) and suppress-only gating (ANML);
- the gated-delta substrate;
- Benna–Fusi;
- Eldar's argument for a global mood factor.

**New, in my reading:**
- **(a)** the Michaelis–Menten receptor law with occlusion, as a universal bounded transducer for every modulated quantity, including plasticity and cross-seat reading;
- **(b)** topographic release on a learned sheet, which gives regionally mixed modes from 72 numbers;
- **(c)** receptor adaptation producing opponent rebound. I know of no ML architecture that has tolerance or withdrawal as a property of its modulation;
- **(d)** *modulatory inversion*: reading another agent as a setting of one's own modulators;
- **(e)** defining emotion regions by a pullback metric that includes *how the agent would learn*.

At the level of attention, A5 is a new **architecture class** rather than a new operation: "neuromodulated network" is not new, but (c), (d) and (e) are genuinely new mechanisms within it.

### 4. Cost (note)

- **Inference:** about 80 M parameters and 0.8 GFLOP per tick at 10 Hz, about 6–20 ms per tick estimated, with a peak under 1 GB. The partner inversion at 1 Hz costs about 10 GFLOP per second. Fine on the M1.
- **Training:** compute is about $70–100 per run. Extraction dominates, with FaceLandmarker over about 880 M frames at $250–600. A4's calibration-subset bridge would cut this. Not a concern.

---

## A4: The Living Learner

### 1. Strongest form

In A4 the state **is** a learner, and its value space is **the agent's own body plus its need intakes**. So the objects any optimiser carries become affective objects with content.
- the surprise e_t is a bodily direction;
- the momentum S is a *matrix* whose singular pairs (a_r, b_r) read as "lately, in situations like b_r, my body has fared worse than predicted along a_r".

If it works, it makes possible **content-specific mood**. A mood that is about *him on this topic* shifts prediction, recall and expression near b₁ and nowhere else.
- A scalar or global-factor mood cannot do this. That includes A5's modulators, which are deliberately contentless.
- A4 states the ablation that would show it (L-scalar, §2.5).

It also has the most complete continual-learning account in my set:
- the meta-objective *is* the forward- and backward-transfer protocol;
- a learned rule is used inside its horizon;
- beyond that horizon, an analysable fixed rule takes over: Benna–Fusi, GEM projection, and anchors to the slower self with a bounded radius (S1, **[checked]**: the contraction ‖W − W̄‖ ≤ η c/(1 − a_max)).
- Slow levels take no daytime steps, so the slow probes cannot show a daytime stability gap. That is a sharp, falsifiable prediction.

Needs are **two-population fields over situations and people**: D = A(1 − F) over a learned key.
- That gives per-person deficits that generalise by similarity: a close friend partly stands in for an absent one.
- It gives Liu–Dulac's after-effect: after a brief reunion, the deficit returns.
- It gives a deficit that is "about" someone.
- Its other pass yields, read-only, the agent's guess of *his* bond intake from the agent's own expressions. No other candidate in my set has even an implicit model of the partner's need.

**Gaps filled:**
- **Values.** The design projects values by a learned W_V into 192 dimensions. The "bodily direction" claim then depends on W_V not discarding body directions. The strongest form takes v = y directly for the body block. The body channels number about 150, so this fits d_v = 192. The surprise is then *literally* in body coordinates.
- **Absence.** The design leaves open how the bond need acts while he is absent and the present key carries no person code. The strongest form adds "the last-present person" and "the expected next person" (a calendar-free recency prior) to the need key. Missing him then exists as a deficit at the present key, not only at his.

### 2. Objections with repairs

1. **Newton–Schulz flattens the mood's magnitudes at level 2.**
   - NS-5 returns approximately the polar factor of S, with all singular values near 1. The *effect* of S² on W² is therefore an equal-weight push along all of S's top directions.
   - "A strong mood about b₁ and a faint one about b₂" become equally strong in their effect on the weights. The aboutness survives; the intensity ordering does not.
   - *Repair:*
     - at level 2, use a spectral-norm clip (scale S down only if σ_max > c), not orthogonalisation;
     - or apply NS to S − σ̄I and keep the magnitude ordering in a diagonal rescale.
   - Level 1 uses row normalisation, which keeps the ordering approximately.
2. **The self-prediction loop** (the cross-cutting objection) is worst here. The inner loss's values include own face, own prosody and Claude's own words. Use the repair above. For A4 specifically: keep re-afference and partner channels in the live inner loss, and move own efference channels to π₀ ≈ 0 live.
3. **The keys may be dominated by articulation** (the designer's own limit 12). Speaking faces vary mostly with phonemes, so the momentum's top directions may be "mouth shapes during my speech".
   - *Repair:*
     - feed Kokoro's phoneme timing (live) and the forced-aligned transcript (Seamless) as a known input to the key encoder;
     - fit values on the articulation-residual face, as the face readout already does (§6.1).
4. **Route 5 values drafts by predicted affiliation from him** when in deficit. It is bounded (S iii, **[checked]**: the value is ≤ ω Σ D_i, zero at satiety, log 4 nats per turn). Within Principle 6 as rewritten it is allowed. It is also the place where a sycophancy pressure would show.
   - *Repair (stricter option):* let route 5 act on *timing options only* (when to backchannel or laugh), not on Claude's drafts. The draft choice then rests only on "does this sound like me now". Or keep ω = 0 by default, as the design allows.
5. **Population-type learning** (GPICL's task-identification regime; the designer's own limit 9). Meta-training on 4,284 strangers can teach the inner loop to recognise *which kind* of person he is, rather than learning *him*.
   - *Repair:* add a stage-C outer term on repeat-pair lives that rewards the gain on session n + 1 *over a nearest-population-type baseline*. The adaptation the meta-objective buys is then specifically the beyond-type part.
6. **Slow-point analysis over 5.5 M fast weights is not feasible as stated.**
   - *Repair (the design half-says this):* do it in the momentum's top-k subspace plus h. The reduced state is k(d_k + d_v) + |h|, which is tractable.
7. **Capacity versus a rich life.** Fast memories hold on the order of d_k·d_v associations. Specific months-old moments survive only via X.
   - *Repair:* retrieval from X is already in the design. Make the read of X a first-class memory level: an attention read over X with the need-biased query, feeding the readouts, not only Claude's snippets.

**Fatal:** none.

### 3. Novelty

**Borrowed, and heavily:**
- the TTT, Titans, Atlas and Miras updates and Omega windows;
- LaCT's large-chunk updates and Muon;
- the multi-frequency levels of Nested Learning / HOPE;
- EvolvingAvatar, which already runs TTT on Seamless dyadic heads;
- Eldar's mood as momentum;
- OML's remember set;
- GEM and Benna–Fusi.

**New:**
- **(a)** making the TTT value space the agent's own body and need intakes, so that optimiser state is affect;
- **(b)** a *matrix-valued, content-bearing* mood as the optimiser momentum (Eldar's m made matrix-valued, with aboutness from its SVD);
- **(c)** needs as **precision** of the inner loss, plus query bias and replay tags, all linear in a two-population deficit field;
- **(d)** the meta-objective equal to the continual-learning protocol, with an explicit hand-over to a fixed rule beyond the meta-horizon.

The operation itself is not new. The *reading* of it is, and it yields new, testable behaviour (content-specific mood). Novelty at the level of attention: moderate. A4 is a strong reinterpretation of an existing operation.

### 4. Cost (note)

- **Inference:** about 45 M slow parameters, about 0.35 GFLOP per tick, 3–8 ms estimated, under 1 GB in the day and 2 GB at night. The Benna–Fusi hidden variables (40 M floats) are memory-mapped. Fine.
- **Training:** $55–100 per run is plausible. Small-chunk TTT has poor MFU, which the designer budgets for. The calibration-subset face bridge is the cheapest extraction plan in my set.

---

## P3: The catalysed reaction step (Rx) and a two-vessel reactor

### 1. Strongest form

**The operation.** Rx is mass-action kinetics with three properties:
- shared potentials, which make it thermodynamically consistent, so the free energy G can only fall when undriven (**[checked]**: (eᵃ − eᵇ)(a − b) ≥ 0);
- exact conserved moieties;
- a **catalytic port** to which context tokens bind (an attention with a free-site null). That port sets *rates* only.

Catalysis cannot move equilibria (P2), so Rx separates **route and speed** (set by context) from **destination** (set by potentials and conserved totals). Its equilibria contain softmax attention and Sinkhorn transport as special cases (P3, **[checked]**: both follow from Nᵀμ = 0). What Rx adds is the finite-time kinetics, budgets that deplete, coincidence by products of concentrations, and, under drive, multistability, oscillation and switches, with σ as a meter of how hard the reactor is driven.

**What it makes possible that nothing else here does.** **The main obligations of this problem become theorems of the operation, not gates added to it.**
- **A satiation ceiling no input can raise.** His affiliative signals are the *catalyst* of bond intake, so they change how fast the agent approaches b^eq, never where b^eq is.
  - **[checked]:** with leak, the steady ratio b/q = kα/(λ + kα/K) is less than K for every α, so b ≤ b^eq for all α.
  - This is stronger than "the pull is zero at satiation". Even a biased or gamed intake estimator (saccharin) can change only the *speed* of satiation, never its ceiling (§4.3 ii).
  - A5, A4 and P4 all need the intake estimator to be right to keep their guarantee. P3 needs it only to be non-negative.
- **"A day of living cannot move the agent's resting temperament."** Online learning changes only rates, and rates do not move the undriven rest state.
  - Stability becomes a thermodynamic property, not a regulariser.
  - A relationship changes how the agent *responds while driven* (its NESS), which is what a relationship should change.
- **"Same face, different inner process"** as flux modes: two states can sit at similar concentrations while different cycles carry the flux.
- **Fatigue as chemistry.** Expensive reactions slow as the energy currency depletes, by mass action, with no rule.
- **Habituation with exact budgets.**
- **Hysteresis (mood) from autocatalysis.**
- **Contagion as transport across a membrane** between the self vessel and a vessel running *the agent's own chemistry clamped to his body*. Its permeability is itself catalysed by context and relationship.

This is the candidate in my set closest to Principle 10's "one formal core". Homeostasis, satiation, the rate identity (exact here: average intake = average leak), stability, contagion and fatigue all follow from one operation's laws.

**Gaps filled:**
- **The stoichiometry.** The designer leaves open whether 98 k learned reactions can be found by gradient and rewiring (open item 1). The strongest form does not learn it from scratch. It tiles a **motif library** (push-pull pairs, futile cycles, titration, autocatalysis A + X ⇌ 2X, Brusselator, zero-order switches, transport) with *learned wiring among species* and learned rates and potentials, and uses rewiring only to re-target motifs. This keeps the chemistry's expressive forms and makes the search tractable.
- **The encoders' strength** is unspecified. The strongest form makes the feed and exchange encoders **frame-local** (no temporal context beyond about 200 ms). All memory must then live in the species, or the reactor could become a pass-through.

### 2. Objections with repairs

1. **The agent can feed its own bond through the membrane.**
   - α is computed from V_o's *prediction* of its own soma, m̂^o_{t+τ}. Membrane transport is bidirectional ("projection", §3).
   - So the agent's own satiety display (in V_s, driven by intake flux) leaks into V_o. It raises m̂^o along d*, which raises α, which raises intake. That is a self-soothing loop while he is present but neutral: the failure P4 explicitly guards against (its κ_need = 0).
   - It is bounded by the ceiling, so it cannot overfill, but it can satiate the agent on its own warmth.
   - *Repair:*
     - compute α from V_o's *clamped* soma (what he actually shows) plus the prediction made with the membrane flux into V_o set to zero (a stop-flow read);
     - or subtract the membrane-transported component from m̂^o before projecting on d*.
2. **No reflection (echo) discount for his mirroring of the agent's face.**
   - Only the own-voice mask is carried. If he returns the agent's smile, that is intake.
   - It is bounded by (ii) and (iii), but it biases the *speed* of satiation upward with a warm-faced avatar.
   - *Repair:* graft P4's reafference forward model F (his predicted presentation from the agent's last 1 s) and subtract its predicted d*-projection from α. Or build the "contingency proofreading" chain the designer specifies in form (§4.3).
3. **The stability claim is about a state the agent never visits while awake.**
   - "Rates do not move the undriven equilibrium" is true, but a conversing agent is always driven, by feeds, exchange and fuel-driven leaks, and the NESS *do* depend on rates.
   - The forgetting that matters is of driven responses.
   - *Repair (restate, then keep the mechanism):*
     - temperament = the undriven rest point, which is visited in quiet, absence and the night (testable: §9.2's "undriven rest state stays fixed across days");
     - the driven responses are protected by the beaker chains plus replay.
   - The thermodynamic separation is still real and valuable. It just covers the rest state, not everything.
4. **The bond's fast facets are always a little hungry in neutral talk.**
   - Entering Σ_bond needs kα ≈ 31× the leak (**[checked]** for T = 1, K = 4, θ = 1.1 q^eq).
   - With 2-minute facets, a few minutes of neutral conversation produce q^free > 0 on those facets. Some pull therefore persists through ordinary talk.
   - *Repair:*
     - scale the titration margin θ_c by facet, wider for fast facets;
     - or give fast facets small W^H, so they shape only speed and salience, not posture.
5. **Learning 98 k reactions by sparse training may collapse to a few dominant reactions** (the designer's open item 1). *Repair:* the motif library above; Gumbel top-k over reactant choices within typed motif slots; and a flux-entropy floor.
6. **Stiffness and long BPTT through exponentials.**
   - *Repair:* a semi-implicit Patankar-type step for fast reactions, which is positivity-preserving and unconditionally stable for the linear part; log-concentration as the stored variable; rate caps; truncated BPTT at 20 s, as planned.
7. **The face path is not the live path.**
   - Perception uses B_f⁺ on the Imitator 137-d code. Live, the engine reads ARKit-like blendshapes, not Imitator codes.
   - *Repair:* run MediaPipe on Seamless (A5's route) or fit a calibration-subset bridge (A4's route), and use the agent's render-and-read inverse once S4 exists. The designer already says so.
8. **Self-prediction loop on own proprioception in the online rate rule.** Apply the cross-cutting repair.

**Fatal:** none. Objection 1 is the most serious, and it has a one-line repair that keeps the idea.

### 3. Novelty

**Borrowed:**
- mass-action kinetics, detailed balance via shared potentials, and catalysis invariance (textbook chemistry);
- chemical reaction networks as computers (Hjelmfelt, Weinberger and Ross 1991; chemical Boltzmann machines, Poole et al. 2017; rate-independent CRN programming, Vasić et al.);
- learned mass-action networks from data (the "chemical reaction neural network" of Ji and Deng 2021 learns stoichiometry and rates under mass action);
- the gradient-flow structure of detailed-balanced kinetics (Mielke; Maas and Mielke);
- port-Hamiltonian and GENERIC-structured networks, where a learned dissipation separates "how fast" from "where";
- attention with a null slot (softmax-plus-one; attention sinks) in the catalytic binding;
- Benna–Fusi.

That softmax and Sinkhorn are equilibria is a correct and neat observation, but known in spirit: both are maximum-entropy I-projections under linear constraints.

**New:**
- **(a)** a *sequence-model layer* in which **context tokens bind catalytic sites and so set the mobility of a thermodynamically consistent mass-action flow without being able to change its rest point**. I know of no ML layer with "context changes route and speed, provably not destination" as an architectural invariant;
- **(b)** conserved moieties as exact budgets inside a learned state;
- **(c)** using the catalyst-invariance theorem to *derive* a satiation ceiling robust to biased intake;
- **(d)** two vessels sharing one chemistry, with a catalysed membrane for contagion.

**Is Rx useful on its own?** Yes, plausibly, beyond this project:
- budgeted allocation under several overlapping totals with controllable relaxation speed, such as mixture-of-experts routing with soft capacity as a conserved moiety, where context sets how fast the load rebalances, not where;
- exact-budget habituation in streaming;
- input-controlled multistable switches with a dissipation meter.

It is not a renamed attention. Attention is one of its equilibria, and the kinetics and the port are the additions.

### 4. Cost (note)

- **Inference:** 17 M parameters; 2 vessels × 4 substeps × 98 k reactions at 15 Hz is about 0.8 M reaction evaluations per tick, dominated by gather and scatter. It needs a custom Metal or MLX kernel to reach the estimated 2–6 ms. Even at 5× that it fits the 66-ms tick. Memory is under 0.5 GB.
- **Training:** the $27–36 per run estimate is, in my judgement, optimistic by 3–5×, because substeps are sequential and memory access is irregular. A Triton kernel is required. Even at $150 per run it is cheap.
- No cost objection survives.

---

## P4: Clonal Selection (CS) and an immune-repertoire state

### 1. Strongest form

**The operation.** CS is an attention-family operation in which:
- **reading consumes the read**;
- **the readers grow by what they read**.

Per antigen, a finite amount is shared by mass action over clones plus a null ("unbound"). This is a softmax over *readers*, biased by their log-abundance. Clones secrete in proportion to capture, expand only on capture × co-stimulation, are tolerised by self-only capture, and contract to a memory baseline that strong expansions raise. Captured amounts are removed from the pool.

**What it makes possible that nothing else here does:**
- **Pending business, structurally.**
  - A question he asked stays in the pool until something answers it. An unfamiliar thing stays *unbound* and feeds the free fraction, which is a natural novelty signal.
  - An answered question is gone, by conservation, with no "already answered" gate.
  - One joke gives one laugh-sized response, and a second joke gives another.
  - No other candidate represents "what he said that I have not yet dealt with".
- **Episodes with an immune time course.** Onset latency is set by memory, the peak by amount and co-stimulation, then contraction and refractoriness. Feelings as bounded episodes come from the operation.
- **Per-pattern secondary response, days later.** A relationship is "faster for *his* patterns", and the agent starts a meeting primed by their history (the per-person memory blend). That is relationship-specific priming, and it differs from both A4's weight drift and A5's chemistry.
- **Tolerance to one's own reflection.** Clones that bind his predicted reflection of the agent, presented as *self*, grow anergic. Mirroring is neither prevented nor mistaken for warmth, with no comparator.
- **Continual learning by births rather than overwrite.**
  - Novelty that nothing binds creates a clone.
  - A night's gradient moves only clones that captured that day (P0.3, a locality bound).
  - Per-clone plasticity falls with the depth of memory.
  - Of the four, this is the most biologically grounded account of lifelong learning without forgetting, and it is local and per pattern.
- **A need with shape.** The bond deficit is 16 slot forms (smile, laugh, gaze, warm voice and variants). A partner who smiles but never warms his voice leaves the warm-voice slots unmet. The forms mature toward *his* smile within an innate cone, so his affiliative signals are learned from by living, with a hard limit on drift.
- **Need-free self-soothing is impossible by construction** (κ_need = 0).

**Gaps filled:**
- **How antigens are formed** is underspecified: how many per tick, with what amount, and whether a continuing smile is one antigen or thirty per second.
  - The strongest form adds **merging by affinity**. A new antigen whose affinity to an existing slot's vector exceeds a threshold *adds its amount to that slot* instead of taking a new one.
  - The amount u comes from a learned, sparse salience (softplus with an L1 cost) on encoder events.
  - Then "respond to each thing once" holds for streams as well as events, and repeated identical stimuli habituate by depletion.
- **The simulated partner repertoire ã** needs its **own anergy τ̃**. Otherwise his presented states entered as "self" in ã would tolerise the *agent's* clones to his patterns. The design lists ã and m̃ as separate state but not τ̃; I assume a separate τ̃.

### 2. Objections with repairs

1. **The pull does not fade to *exactly* zero as written.** S1 requires δ_l = 0 for every bond slot, but the dynamics do not reach it.
   - The intake is ι_l ∝ δ_l (mass action), and the leak adds Δλ_l every tick.
   - So under steady warm intake the slot settles at δ* = λ_l/(κ_I π Σ_j q_j K) > 0 (**[checked]** from §4.1's update), and after each tick δ ≥ Δλ_l.
   - ℓ(δ) = δ/(δ + δ_½) is therefore small but never 0. The carried constraint ("at satiation, the need's effect on behaviour vanishes") is met only approximately.
   - *Repair (keeps the idea):*
     - a titration dead zone, ℓ(δ) = (δ − θ_l)₊ / ((δ − θ_l)₊ + δ_½), with θ_l above the equilibrium deficit under typical warm intake (P3's device);
     - or let intake over-fill a sated reserve that the leak drains first, with δ allowed to go negative and ℓ(δ₊), as A5 does.
   - Either gives an exact zero region with margin.
2. **Draft recognition may be noise** (the designer's own O9). Drafts enter as text antigens to clones that were trained mostly on body antigens.
   - *Repair:* add a contrastive objective on Seamless. The true next utterance of the person in the agent's role should be *captured more* by that person's current repertoire than distractor utterances (InfoNCE over capture). It is a prediction of one's own next words, allowed under L25 and the same objective P3 and A5 use. Selection then has a trained meaning: "the reply this state recognises as its own".
3. **Monoculture and dead clones over long training** (O1).
   - The counters (niche, cap, entropy floor, load balancing, bone-marrow replacement) are standard and appropriate.
   - *Further repair:* use the auxiliary-loss-free bias balancing of recent mixture-of-experts models, which adjusts a per-clone bias toward equal capture outside the gradient. It fits CS's additive log-abundance bias exactly.
4. **Sequential non-linear scan; no parallel training** (O2).
   - *Repair:* treat binding (step 2) as quasi-steady given a, and the growth (step 4) as a slow recurrence. Parallelise over ticks within 1–2-s chunks by a Picard or fixed-point iteration (DEER-style parallel non-linear RNN solvers), with 3–5 sweeps. Or accept the sequential cost, which is small at 25 M parameters.
5. **Composition is shallow** (the designer's own limit 5).
   - *Repair:* stack CS layers so that the secretions of layer n are antigens of layer n + 1, as the innate-to-adaptive path already does. Add a binding kernel over pairs of antigens (an outer-product affinity, so clones can bind *combinations*, like MHC plus peptide) for "what was said × how it was said".
6. **A residue in the bond estimator.** His warmth that F predicts from the agent's output is under-counted, and reflections beyond F's 1-s horizon are over-counted.
   - *Repair:* extend F's horizon to 3 s with a mixture over lags. This is a tuning question, bounded anyway by S3.
7. **The partner's needs are absent** (O10, the designer's own limit 4). A4 has an implicit read; P4 has none.
   - *Repair:* a read-only need pool in ã that *never* feeds valuation. It only enters the readouts as context, like A4's other pass. It is safe under Principle 6 because no selection uses it.

**Fatal:** none. Objection 1 is a real error in a stated proposition, and the repair is local.

### 3. Novelty

**Borrowed or close precedents:**
- **Normalising over readers per input, so readers compete for input:** slot attention (Locatello 2020) and Recurrent Independent Mechanisms (Goyal 2019, which also have a null input and competition among modules).
- **An additive per-expert bias steering routing:** recent mixture-of-experts load balancing.
- **Depleting what has been attended:** coverage and temporal attention in neural translation and summarisation (Tu 2016; Nallapati 2016, where attention is divided by its past sum). DNC's free gates release memory after reading.
- **Abundance growth:** replicator and Lotka–Volterra dynamics.
- **New categories when nothing matches:** ART (Grossberg's vigilance) and growing neural gas.
- **Clonal selection as an algorithm:** artificial immune systems (CLONALG, de Castro and Von Zuben 2002; Farmer, Packard and Perelson 1986). These are not differentiable and not used as a sequence layer.

**New:** the **coupling**, as one differentiable layer:
- the read weights become *persistent multiplicative state* (abundance) that grows by capture;
- the input mass is *conserved and consumed*;
- growth requires a *second signal*, with needs as licensing co-stimulation;
- self-kind capture induces *tolerance*.

No precedent has all four, and it is the combination that gives "pending business", "secondary response per pattern" and "births instead of overwrite".

**Is CS useful on its own?** Yes:
- streaming dialogue or event processing with obligations (pending versus answered);
- de-duplicated response to repeated stimuli;
- continual learning with per-unit plasticity and births;
- streaming detection with a novelty signal (the free fraction).

It is more than renamed slot attention, though its scoring and sharing step *is* slot-attention-style normalisation with a null. Its novelty lies in what happens after the read.

### 4. Cost (note)

- **Inference:** 25 M parameters and about 0.1 GFLOP per tick, 2–4 ms fused, under 400 MB. The cheapest in my set.
- **Training:** $36–63 per run, perhaps 2× optimistic for the sequential scan. Extraction is $50–300 (O4: audio without video). Fine.

---

## Information only: scores (not averaged, not used to drop)

| | C1 express and learn | C2 goal fit | C3 novelty | C4 train and run |
|---|---|---|---|---|
| A5 | 8 | 8 | 7 | 8 |
| A4 | 8 | 7 | 5 | 8 |
| P3 | 7 | 9 | 8 | 6 |
| P4 | 7 | 8 | 7 | 8 |

**What each cannot express (one line each, beyond the designers' own lists):**
- **A5:** content-specific mood. The chemistry is contentless by design, and content lives unstructured in the substrate. A4 has exactly what A5 lacks.
- **A4:** "missing *him*" as a withdrawal distinct from a deficit; regionally mixed modes. These come only implicitly through weights.
- **P3:** specific episodes inside the state. There are no signed quantities without push-pull pairs, and no instant change except by reflex.
- **P4:** the partner's needs, and deep composition (only mixtures, one level per layer). It has no continuous "mode" in A5's sense; mood is a baseline landscape.

---

## Cross-breed suggestions (brief, for the narrowing step)

- **P4's consumable pool plus reflection tolerance, inside P3.** It gives P3 the echo discount it lacks (objection 2) and a "pending business" store. P4's mass-action sharing is already chemistry: binding with depletion is a reaction.
- **A4's matrix momentum (content-bearing mood) as A5's substrate learner.** A5's chemistry then gates *which* parts of a body-coordinate learner write, and how much. That gives contentless "how" plus content-bearing "about", the two halves each lacks alone.
- **P3's catalyst-invariant intake as the bond mechanism in any of A4, A5 or P4.** It makes their satiation ceiling robust to a biased intake estimator, which none of them has.

---

## My single most original candidate: **P3 (the catalysed reaction step)**

**Why P3, among the four:**
- Its operation generalises two known operations as its equilibria: softmax attention and Sinkhorn transport.
- It adds a separation no existing layer has as an invariant: *context sets route and speed; it cannot set destination*.
- The design's central obligations then fall out of that one law, not out of gates:
  - a satiation ceiling his signals cannot raise, even through a biased estimator;
  - an exact rate identity;
  - a resting temperament that a day of living cannot move;
  - fatigue by depletion;
  - contagion as catalysed transport.

That is the strongest match to Principle 10 that I have seen in this set.

P4 is a close second. Its "reading consumes the read; readers grow by what they read" is a genuinely new attention-family operation with a concrete capability (pending business) that nothing else has. But its satiation is a conventional licence gate, and several of its parts have near precedents (slot attention, coverage, ART).

## Fatal objections

**None** among the four. The most serious objections, each with a repair that keeps the core idea:
- **P4:** the "exactly zero at satiation" proposition is false as written, because mass-action intake never empties a leaking pool. Repair: a titration dead zone or a sated reserve.
- **P3:** the agent can feed its own bond need through the bidirectional membrane. Repair: compute α from the clamped soma, or with membrane inflow stopped.
- **A4:** Newton–Schulz at level 2 erases the mood's intensity ordering. Repair: a spectral clip.
- **A5:** the mode channel defines its own relief region. Repair: fit ℛ^A on the innate channels only.
- **A5, A4 and P3:** the self-prediction habit loop. Repair: no live loss on own efference.
