# Critic C5, IS-v2 round A: A8, A2, P1, P2

Independent critic C5. I designed nothing and opened no other critic's file. Written 2026-12-01.

**Procedure.** I follow the REPLACEMENT PROCEDURE of 00-critic-brief.md (operator decision, sixth). For each candidate, in order:
1. strongest form;
2. objections, each with a repair;
3. novelty;
4. cost, last.

Then I name one most original candidate and list fatal objections.

**Binding context read:**
- problem-internal-state-v2.md, decisions two to six;
- brief.md, Principles 1–10;
- the v2 section of internal-state-obligations.md;
- 00-designer-brief.md and 00-primitive-addendum.md.

**Candidates reviewed:** A8 (memory-centric), A2 (homeostatic energy landscape), P1 (physics primitive), P2 (mathematics primitive).

**On prior-work comparisons.** Comparisons to sheaf networks, Sinkhorn/OT attention, NMT coverage, short-term synaptic depression, GENERIC/metriplectic networks and CMR3 come from my own knowledge. The repository has no notes on them (I checked notes/). They should be read in the original before any hand-off claims priority.

**Severity tags:** [major] = it changes what the design can express or whether a guarantee holds; [minor] = a local fix. No objection below is marked FATAL; §6 says why.

---

## 1. A8, memory-centric: the Recollective State

### 1.1 Strongest form

**What it is.** The state is the MAP point of a need-tilted kernel density over the agent's own lived moments, given the present. The update is one Hopfield/CCCP settle. Emotion is which family of past moments the present falls into, how sharply it falls, and how retrieved context (CMR-style drift) holds it there.

**If it works, it makes possible what no other candidate here does:**
- **One-shot emotional learning, in conversation, with no gradient step.** A surprising moment two minutes ago is a basin now. The second time he does that thing, the agent falls into the basin the first time made. A2 and P1 learn within a conversation only through fast weights that average. A8 learns from a single instance and keeps it distinct.
- **An inspectable, autobiographical state.** At any tick one can list *which past moments the present is* (p_t). Emotion is legible as "this feels like those times with him", without a label. The other three need a probe or a fixed-point analysis to say what a region is.
- **Person-specific feeling from relationship history.** "Wary of *him* because of what followed last time" is native: the person code plus the stored sequel.
- **Repair versus rumination from one softmax.** The need tilt competes with mood-congruent context. "Nothing in my past ever made this better" (no relieving episode in the candidate set) gives hopelessness as an emergent condition.
- **Reading him through the agent's *own* past body, including his words.** The swap puts his face, voice and words into the agent's own-expression and own-words slots, then completes the agent's own interior and sequel from memory. A2 and P1 read words only as context.
- **Words shaped by what comes to mind.** Claude receives verbatim recollections, never state words. This is the most natural Claude coupling of the four.

**Filling the designer's gap.** The design treats 𝓟 (others' episodes) as "borrowed past". In its strongest form, 𝓟's E blocks are retargeted into the agent's own control space through g_self⁻¹ (A2's Stage 2 does exactly this). Then "when *I* looked like that" holds literally from day 1, not only as own episodes accumulate.

### 1.2 Objections with repairs

**O1 [major]. The state cannot leave the hull of memory.**
- Every fixed point lies in (Λ+Π)⁻¹(Λ conv(X) + Πo). The designer says so.
- On day 1 the hull is Seamless's mild lab conversations: little grief, anger or fear. Dreams widen the hull only by recombining what was lived.
- So the agent cannot feel a configuration whose *interior* block was never stored. It can feel a novel blend, but not a novel interior.
- **Repair (a).** Add a small free latent block (say 128-d) to ξ. A learned transition, not memory completion, drives it, under the same energy as an extra convex term ½‖ξ^F − f_θ(ξ_{t−1})‖². This adds a "present that is not like any past" channel. It keeps the core, because the settle stays CCCP: the extra term is convex.
- **Repair (b).** Let the observation precision Π on the I block carry the live innate channels at high precision (already partly done), so the body can force the state out of the hull.

**O2 [major]. Needs barely act on day 1, and the population memory has no interiors.**
- 𝓟 entries have r = 0, except the bond seed. Their I blocks hold no needs.
- So need-structured emotion exists only after weeks. The designer states this as a prediction.
- It also means the day-1 agent is mostly a dyadic sequence model with retrieval.
- **Repair.** Run the agent's innate need dynamics on each Seamless self-stream, as A2, P1 and P2 all do with "simulated deficits". Store the resulting deficits and relief tags in 𝓟's I blocks. Day-1 basins then carry need structure (the agent's needs run on human streams), and living replaces them. The designer's caveat ("not claims about the humans' needs") carries over unchanged.

**O3 [minor]. The normalisation behind the Gaussian-mixture equivalence breaks when Λ varies.**
- §2.1 requires ‖x_i‖_Λ equal for all i.
- But Λ_t = Λ_θ(c, S) ⊙ G(δ̄) changes every tick: the need gain on P and W changes block weights.
- With unequal Λ-norms, the logits silently favour high-norm patterns in the up-weighted blocks.
- **Repair.** Put the exact term −½β‖x_i‖²_{Λ_t} into the logits. Λ is diagonal per block, so this is Σ_b Λ_b‖x_i^b‖², seven precomputed block norms per entry. That is cheap and exact.

**O4 [major]. Reconsolidation and congruent recall can run away (the designer's open point 3).**
- Waking recall strengthens what is recalled. Re-tagging moves C and I blocks toward the present. Night replay prioritises use.
- Together they form a positive loop. Mood-congruent recall → strength up → more recall is a rumination attractor of the *learning* dynamics, not only of the state.
- **Repair.**
  - Tether each episode's re-tagged blocks to its kept original: ‖x − x^orig‖_Λ ≤ r_tether.
  - Cap strength gains from retrieval per day, per basin.
  - Add a use-normalised term to the nightly priority, so that replay mass on any basin is bounded by its share of lived time. Mattar–Daw's gain term already decays with replay; make "use" decay too.
  - This keeps the core (memory as state) and bounds the loop.

**O5 [minor]. Content-specific satiation depends on P_n separating kinds of contact (open point 9).**
- If P_n does not separate "joking" from "quiet attention", the satiety field collapses to the global term.
- **Repair.** Learn P_n's metric by a contrastive loss on sequels: episodes with similar Q blocks (what followed) are close. This is "knowing", not a target on his expressions. L3 then tests it.

**O6 [minor]. The source prior must extrapolate 45× beyond the data (open point 1).**
- **Repair.** Parametrise the own-versus-population competition by *coverage*, not by count. Use the own-memory density at the query, e.g. the own share of retrieval mass in a held-out probe, so it is local: thin own basins lose where they are thin and win where they are dense. This needs no extrapolation in |𝓔|.

**What it cannot express (my list, beyond the designer's §11.1):**
- felt anticipation beyond a 3-s sequel (no rollout);
- states about his needs: his interior is completed as "what was in *me*", which is the point, but there is no explicit model of *his* deficits;
- graded intensity independent of familiarity: a strong but novel experience is written strongly, yet until it recurs it is one episode competing against families;
- endogenous mood drift without input or recall (c moves only by what is recalled).

### 1.3 Novelty

**Borrowed.**
- The modern Hopfield energy and CCCP settle (Ramsauer).
- Retrieved-context mood and emotional memory: TCM/CMR/eCMR, and above all **CMR3 (Cohen and Kahana 2022), a memory-based theory of emotional disorders**. The lens "emotion comes from what is recalled and how" is CMR3's, and A8 cites it.
- β = log N and write-only-novel-conjunctions (TEM-t).
- Value retrieval from episodic memory resembles Neural Episodic Control (Pritzel 2017).
- Generalised recall (REMERGE), Benna–Fusi strengths, and Mattar–Daw replay.

**New.**
- **"Satiable retrieval".** A retrieval bias equal to the drive reduction an item would bring, computed against a consumption memory over the same space, clamped and leaking. It is content-specific, history-dependent and self-extinguishing. It resembles diversity penalties (MMR, inhibition of return) but is need-indexed and has a rate identity. It is a genuine attention-level operation: a key-side bias that extinguishes itself by what the agent has consumed.
- **The swap read.** Partner content is placed into one's own slots, and the interior is completed from one's own episodes. It is a non-parametric inverse body model, new as stated.
- **Dreams that become basins** if waking later falls into them.

**Verdict.** The lens is borrowed (CMR3 plus Hopfield). The integration and satiable retrieval are new. It is a strong synthesis, not a new primitive.

### 1.4 Cost (note)

- About 110 M trainable parameters; about 58 A100-h, about $120–170 per main run.
- On the M1: 2.3 GB at the memory cap, which is the tightest of the four against the 3 GB budget; 6–12 ms per tick, plausible.
- The cap is reached after months. PQ on the S and Q blocks (8×, sketched by the designer) is the repair if the stack grows.
- Nightly consolidation of 30–90 min on the Mac is plausible.
- **No cost obstacle.**

---

## 2. A2, the Homeostatic Energy Landscape (HEL)

### 2.1 Strongest form

**What it is.** One scalar energy E_t over a 1,024-d learned latent with five wired blocks: needs, interoception, self-body, other-body, context. It has three parts:
- a Seamless-trained latent EBM E_W (a K-symbol mixture);
- an online Hopfield episodic term E_X;
- need terms V_i((n_i − R_i(z))₊) with **flat-bottomed, monotone, downward-closed** convex need energies.

The state moves by a Helmholtz flow: a learned metric G, a skew rotation Q, the Ma–Chen–Fox Γ correction, input ports, and noise at a state-dependent temperature.

**If it works, it makes possible what no other candidate here does:**
- **A rich continuous affective dynamical system with a guarantee that holds for any learned weights.**
  - The energy is at once the Lyapunov function, the input-free stationary density, and the need structure.
  - Living can reshape every term without the state diverging.
  - Every analysis tool for dynamical systems then applies directly: fixed points, saddles, slow manifolds, bifurcations under need tilt, critical slowing. Those tools are what the operator's direction 4 ("regions and trajectories") asks for.
- **Satiation as a geometric fact about a learned set.**
  - P1–P2 hold pointwise for *any* learned relief predictor R.
  - The *shape* of the satiety set is a learned temperament: "easily sated of laughing together, not of being listened to".
  - The multi-timescale need field (8 channels × 8 timescales) distinguishes "ten minutes of silence after an hour of warmth" from "a week alone". No other candidate here can.
- **Per-person attachment** (ω_j, n_att^(j)) with an innate growth law: a bond to *him*, which P2 lacks.
- **Circulation (Q).** Recurrent cycling between neighbouring states under an unrelieved deficit. The pure-density designs (A8 and P2) cannot express this.
- **Wishful *interoception* is structurally banned:** z^n is excluded from the flow.

### 2.2 Objections with repairs

**O1 [major]. Wishful *perception* is not banned, and it can feed bond intake.**
- Bond intake reads z^o: s_b = π · sat(P_rel(z^o − λ_cΔ^self)).
- Only z^n is excluded from the flow. If the gradient-plus-rotation flow acts on z^o (nothing in §1.3 excludes it), then −∇_{z^o}E_N pushes the *perceived partner* toward relief-promising configurations: he is seen as warmer than he is, and intake rises without him.
- The same holds in milder form for z^c: the need bends the agent's belief about the situation.
- Biasing perception by need is psychologically real (hunger biases perception). Letting that bias *count as intake* breaks the rate identity's spirit: the identity holds in n, but the intake that drives n is now partly self-generated.
- **Repair (keeps the core).**
  - Compute intake from the *evidence* e_body(ĉ^p) of (3.1), not from the flowing z^o. This is P1's separate evidence solve.
  - Also zero the E_N rows of the flow on z^o: stop-gradient of E_N into the other-body block. The rows of E_W stay, so the prior can still shape the reading.
  - E_N then acts on z^s (acts) and on z^c (attention), and its effect on what is perceived as intake is nil.

**O2 [major]. The need energy is switched on only live (w_N = 0 in training).**
- The learned dynamics have never been driven by ∇E_N. Live, w_N = 1 adds a force of arbitrary scale relative to E_W.
- Pang's caveat (the energy is meaningful only near data) means E_N can push z^s off the data manifold into regions where E_W is unconstrained, giving unnatural faces and prosody.
- **Repair.**
  - Add a training stage with w_N > 0: simulated needs on Seamless ego streams, with free-running z^s.
  - Fit a scalar w_N and per-block gains by the likelihood of the ego's own behaviour. P1 fits its need gains σ, γ, μ this way.
  - Add an on-manifold constraint: project ∇E_N through the learned metric G, made small in directions the posterior never visits (penalise G's diagonal by an off-manifold score).

**O3 [major]. Exposure bias: z^s is teacher-forced in training and free-running live.**
- Live, "the agent's expression is the descent of its self-body on E_t". In training, z^s gets the ego's body through the innovation.
- The prior transition is trained only one step ahead through the KL. Multi-step free running can drift.
- **Repair.** Use latent overshooting (PlaNet-style multi-step prior KL) plus scheduled sampling of z^s in the last epochs. Bound-checks come free from the energy.

**O4 [minor]. "One energy is the stationary density" fails once T depends on z.**
- With noise √(2T(z)Δ)G^{1/2}, the stationary law of the input-free flow is exp(−E/T) only for constant T.
- **Repair.** Absorb T into the metric (G̃ = T(z)G) and compute Γ from G̃. The Lyapunov property is unaffected.

**O5 [minor]. The P_rel refit can drift through self-confirmation.**
- The relief bases are refit nightly from the agent's own z^s during its relief events.
- Relief events are defined by intake through P_rel. With mirroring, the agent's body during relief contains the partner's typical expressions.
- So what he usually shows when the agent is relieved becomes "affiliative" by definition. That is a loop.
- **Repair.** Tether P_rel to the innate seed (‖P_rel − P_seed‖ ≤ r, as P2 tethers its anchors). Fit it from the reflex-driven component of z^s only, i.e. regress out the part of z^s predicted by z^o.

**O6 [minor]. EBM training inside a recurrent SDE is the main training risk.**
- The design uses short-run Langevin at 1,024-d with double backprop.
- **Repair.** Drop the contrastive term. The Γ-corrected transition likelihood already trains ∇E. Alternatively, use denoising score matching on posterior samples, which is stable and cheap. E_W's role as a Lyapunov function needs only ∇E, not its normaliser.

**What it cannot express (beyond the designer's honest §10.1):**
- One-shot specificity: E_X is kept deliberately shallow (contraction regime), so a single episode biases but never traps. "This is that moment again" is weaker than in A8.
- His needs as drives (the designer's item 8 offers the extension).
- Words read through the body.
- Arousal localised to one block (one temperature).
- Endogenous rhythm without input.

### 2.3 Novelty

**Borrowed.**
- Latent EBM priors with an IB (Pang 2020; Pang and Wu 2021).
- The Helmholtz/complete-recipe SDE (Ma–Chen–Fox 2015).
- Learned dynamics with a dissipative metric plus a skew part. This is close to GENERIC/metriplectic and port-Hamiltonian neural networks, e.g. GFINNs, which are not cited.
- ICNN Lyapunov functions (Manek–Kolter), gated DeltaNet and TTT, and Benna–Fusi.

**New.**
- The **deficit-clipped, flat-bottomed need energy** V((n − R(z))₊) over downward-closed satiety sets. Its two properties, zero pull at satiety for any R and no situation worth more than the deficit, hold pointwise in the energy. It is the cleanest structural answer to Principle 6 among my four.
- Its gradient −∇_{z^c}E_N as need-conditioned attention.
- A learned allostatic geometry of the satiety set.
- Multi-timescale need fields.

**Verdict.** Mostly a well-built synthesis of known parts. The need-energy construction is a real contribution, but not a new operation at the level of attention.

### 2.4 Cost (note)

- About 85 M parameters; $45–72 per main run; a $500–700 programme including ablations.
- On the M1: about 1.2 GB peak; 3–8 ms per tick, with ∇E via mx.grad to be measured.
- **No obstacle.** It is the cheapest and lowest-risk of the four to run.

---

## 3. P1, physics: the covariant propagator (CovProp) and a gauge-field state

### 3.1 Strongest form

**The operation.** Ψ = K(X)⁻¹J(X), the resolvent of a screened connection Laplacian whose rotations U_ij ∈ SO(d), conductances and masses are made from content.
- Every source reaches every site along every path at once.
- Each path is rotated by its Wilson line, and paths interfere.
- Range is set per site by a content-made mass.

**The state built on it.** A two-sheet (self, partner) renormalisation pyramid of 682 sites × 16-d fibers.
- Each tick is one implicit-Euler step of a covariant field equation.
- The connection itself is a fast relational memory on a compact group, learned by the operation's own Hebbian-plus-error rule.
- Needs are deficit *fields* over the level-1 sheet. They act by changing the geometry: a lower mass means a longer correlation length ("hunger makes food cues long-range"), and they also set the mirror conductance.

**If it works, it makes possible what no other candidate here does:**
- **Incongruence as a native geometric quantity.**
  - A smile with a tense voice and bitter words is a set of pairwise relations that do not close around a loop: frustration and holonomy.
  - It is not a blend of two vectors. "Each channel ordinary, the combination wrong" is computed in one layer and read as link tension.
  - Ambivalence and mixed states become *measurable* objects (λ_min of L_U, plaquette traces), not positions between basins.
- **Relations as first-class learned state.**
  - How his face relates to his voice, and how his configuration maps onto the agent's (contagion = identity, complementarity = rotation, counter-mirroring = flip), are stored and learned per link.
  - Living changes *relations*, not just contents. "With him, my concern answers his distress" is a learned transport.
- **The per-person baseline as an exact frame.** By gauge covariance, any change in his expression geometry that is a pure frame change is absorbed by the boundary gauge g_j with zero interior change. This is the most principled per-person normalisation in my four.
- **"This moment is changing my longer-term configuration" as scale–time curvature.** It is a readout for change of the slow state by fast events, which none of the others have.
- **A relational fast memory that cannot blow up** (compact group), with power-law retention via the Benna–Fusi chain on the Lie algebra.

### 3.2 Objections with repairs

**O1 [major]. H5 (category-like states as topologically protected defects) does not follow from a convex energy.**
- E_t(Ψ) is strictly convex in Ψ for given U, m, a and J (§0.3a). So each tick has a *unique* minimiser, and there are no metastable configurations of Ψ.
- Vortices are topologically protected only when an on-site nonlinearity fixes |ψ| (a Ginzburg–Landau or sigma-model potential). In a screened linear field, a frustrated loop just lowers |ψ|: the triangle example shows this.
- Multistability can still come from the closed loop Ψ_{t−1} → h_θ → U_t, m_t → Ψ_t, which is nonlinear. But the "contraction whatever the transports" claim (§1.2) then holds only for exogenous U. With U a function of Ψ_{t−1}, boundedness survives (the ISS norm bound does not need U fixed) but incremental contraction does not.
- That is *good* for emotion (attractors need non-contraction), but the stated stability claim and H5 should be corrected.
- **Repair (keeps the core).**
  - Add a quartic on-site term ¼λ_x(‖ψ_x‖² − v_x²)² at levels 2–4 only. The energy is then non-convex there: true symmetry breaking, protected defects, metastability.
  - Solve with a few Newton/CG steps warm-started from the last tick. The fast levels stay convex and contractive.
  - Alternatively, accept the closed-loop route and state the attractor claim on it, with fixed-point analysis of the full map, not of the solve.

**O2 [major]. Relations are only rotations (designer's §10.1).**
- "His strong anger → my mild unease; his mild sadness → my strong concern" (direction-specific gain) cannot be expressed in one link.
- **Repair.** Use general sheaf restriction maps: replace ‖ψ_i − U_ijψ_j‖² by ‖F_{i◁e}ψ_i − F_{j◁e}ψ_j‖².
  - K stays symmetric positive definite (K ⪰ m₀I), so existence, the bound and the solver are unchanged.
  - Parametrise F = U·diag(exp(s)) with |s| ≤ s_max to keep the memory compact.
  - Holonomy generalises to the sheaf's cohomology and frustration.
  - The cost is one diagonal scaling per link.

**O3 [major]. "Affiliative" is a template of the agent's own satiety display, and the display is a face display while the read-back is a mouth smile.**
- n_b is the S-sheet's response to the innate satiety source J^sat. Bond intake is the overlap of his evidence, transported, with n_b.
- In practice, until D173, n_b is mostly "the configuration of a mouth smile". Warm voice, attention and words reach it only through learned propagation.
- **What cannot be expressed now:** being sated by being listened to, or by his words, unless the field links them to the smile configuration.
- **Repair.**
  - Make the innate satiety display multi-channel: a warm vocal contour, a slowed blink, softened gaze and a contented vocalisation, each injected at its own sites. n_b then has support across channels.
  - Add **conditioned intake.** Features that reliably precede innate-template intake acquire a secondary overlap template n_b′, refit nightly. It is bounded by the same deficit field, so the rate identity (C6) is unchanged, because the leak bounds total relieving intake whatever the template.
  - A2's relief bases are the same idea.

**O4 [minor]. Symmetric within-tick influence means projection is unavoidable in the coupled field.**
- The designer names this and works around it for intake with the evidence solve.
- **Repair.** It is already sufficient for intake. For directed influence within a tick, use a non-symmetric K (asymmetric conductances a_ij ≠ a_ji) solved by GMRES or BiCGStab. This is a cost change, not a change to the idea.

**O5 [minor]. Collapse to a flat connection is the main training risk.**
- If the trained U is flat, interference is lost and CovProp is a screened smoother, essentially APPNP.
- **Repair.** Use a *negative* or target-holonomy Wilson term early in training, a holonomy-diversity regulariser, and the abelian U(1)⁸ arm as a sweep point to check that order matters. Monitor plaquette traces, as the designer plans.

**O6 [minor]. The need set is fixed at four, and his needs are not modelled.**
- **Repair.** By exchange symmetry, give the P sheet *inferred* deficit fields that the same dynamics drive from his evidence. They are modelled, not felt, and never an intake target. "He is lonely" becomes structure rather than only configuration.

**What it cannot express (net of repairs):**
- explicit three-way terms;
- abrupt internal switches without O1's repair;
- compositional meaning in words.

### 3.3 Novelty

**The operation against prior work.**
- **The U ≡ I limit** of K⁻¹J is APPNP/personalised-PageRank propagation, and the posterior mean of a Gaussian MRF. Solved to equilibrium, it is an implicit GNN (IGNN) or deep-equilibrium layer.
- **The connection Laplacian with O(d) maps** is exactly the sheaf Laplacian of an orthogonal sheaf:
  - Neural Sheaf Diffusion (Bodnar et al. 2022);
  - sheaf networks with connection Laplacians built from features (Barbero et al. 2022);
  - vector diffusion maps and synchronisation (Singer and Wu).
- **"Loop consistency" in one layer** is the known content of sheaf cohomology and synchronisation.

**What is new in the operation:**
- the *resolvent* (all paths, interference) rather than explicit diffusion steps;
- **content-made screening masses**, giving a per-site, content-dependent range;
- the **time link as a CovProp link** (an implicit-Euler, covariant recurrence that is provably bounded);
- the **Hebbian update on the group** derived by the envelope theorem, making the connection a fast relational memory that cannot blow up.

**Useful on its own?** Yes, for multi-sensor frame fusion with slip detection (the designer's example), heterophilous graphs, and anywhere relations carry nuisance frames.

**Verdict.**
- The operation is **largely an existing object (an orthogonal-sheaf resolvent) made content-dependent and stateful.** It is not merely a rename: masses, the time link and the group learning rule are additions.
- But its headline capability, holonomy and frustration, is sheaf networks' capability.
- **The application is the bold part:** incongruence = curvature, the per-person frame as gauge, the renormalisation pyramid for time scales, and needs as geometry. That is the most physically imaginative design I reviewed.

### 3.4 Cost (note)

- About 20 M parameters; $600–1,200 all in.
- The fused block-CG kernel is the engineering risk; an unfused version is about 10× slower in training only.
- On the M1: 75–100 M MACs per tick, under 1 GB, 4–10 ms estimated. Dispatch-bound; MLX against MPS must be measured.
- Stage 2's meta-gradient is open, but it is optional: fixed per-edge η is a fallback.
- **No obstacle at inference.**

---

## 4. P2, mathematics: Ledgered Transport (LT)

### 4.1 Strongest form

**The operation.** Attention is a transport plan that keeps one marginal (each query receives mass 1) and drops the other. LT changes this:
- it restores both marginals as *inequalities* (partial transport);
- it adds a value threshold λ, so "take nothing" beats "take the least bad";
- it carries both marginals across time as **ledgers**: demand a_t is drained by intake and refilled by its source, and supply b_t is drained by uptake and refilled by its source.

The one rule: **mass is destroyed only by being transported and created only by sources.** One entropic solve per step uses capped scaling updates. A shrink pass makes the inequalities exact after any number of iterations. Prices (dual variables) are free by-products.

**If it works, it makes possible what no other candidate here does:**
- **Principle 6 as a conservation law of the layer itself, for every head.**
  - Bond satiation and the rate identity (long-run intake ≤ refill, *whatever the supply*) are not added to the architecture: they are P-cons.
  - The same law gives **habituation** (supply ledgers: a laugh is counted once, E1), **competition** (two needs split a scarce item, and its price rises), and **sensory-specific satiety**, with one rule.
  - P-cons holds for any input sequence and any number of solver iterations, so it cannot be broken by training or out-of-distribution input (a 10-minute laugh track).
- **Wanting nothing, and "nothing here fits", as exact readable conditions.**
  - Softmax cannot output "nothing". LT can (P-zero).
  - **Misfit** (supply present but beyond λ) and **absent** (no supply) are different binding patterns.
  - That gives the frustration/hurt versus longing distinction structurally, from the operation's combinatorics. No other candidate here separates these two without a learned readout.
- **Emotion "kinds" from the LP's combinatorial type.**
  - Which constraints bind (row full, row sated, supply exhausted, threshold unmet) defines polyhedral strata.
  - Crossing a stratum boundary is a qualitative event.
  - Ambivalence is two needs in different strata at once.
  - Rupture and repair is a loop in the stratum graph.
- **Memory written by use.** What fed demand is what is stored. Recall ledgers deplete, so an anecdote is not retold until it recovers. **Recalling him is not being with him:** episodic items never supply the bond.
- **Self-expression as displacement interpolation** toward a transported target measure, rate-limited by the body.

**Filling the designer's gaps:**
- The designer worries that general heads may learn to keep their ledgers full (capped attention). In the strongest form that is a *feature*: each head chooses its regime, from depleting to effectively persistent, through learned refill. LT then strictly contains attention. Heads whose ledgers are never binding cost nothing beyond attention.
- The soft type τ should be read from the **dual prices and slack directly**: f_i > 0 means the row is full, g_j > 0 means the supply is exhausted, u_i > 0 with w > 0 and G < 0 means misfit. These are the LP's actual binding pattern, not designer thresholds (see O3).

### 4.2 Objections with repairs

**O1 [major]. Aversive input cannot remove bond mass (designer's own limit). Rejection therefore has no direct bond consequence.**
- An insult raises safety demand and moves him to "misfit", but the bond ledger's refill is constant. "Hurt by him" lives only in content.
- **Repair (keeps conservation).** Make the bond refill state-dependent and bounded: ρ_b(t) = ρ_b0 + κ_rej · (misfit flux on bond)_t, capped at ρ_b,max.
  - Rejection then *raises bond demand*: wanting him more, and hurt.
  - P-cons still bounds long-run intake by the long-run mean refill, which is ≤ ρ_b,max, an innate constant.

**O2 [major]. The bond need is not person-specific.**
- Longing for *him* exists only as episodic mass and content.
- **Repair.** Give each known person a bond-commodity ledger (a per-person demand measure) alongside the general one. A2 does this with n_att^(j) and ω_j.
- The rate identity then holds per person and in sum. With an attachment weight, the sum is bounded by the general refill plus Σ_j ω_j ρ_j ≤ ω_max-bounded.

**O3 [minor]. The strata taxonomy risks being a hand-named appraisal set inside the dynamics.**
- e(τ_i) enters the update MLP, and the four types are designer categories with thresholds.
- That sits close to Principle 2's "no hand-named emotion variables". They are not emotion names, but they are named appraisal-like states.
- **Repair.** Feed the raw binding signals (u, w, f, g, the sign pattern of G on the plan's support) into the update, not a 4-way softmax. Keep the named types for analysis only. Nothing is lost: the information is the same, and the names leave the dynamics.

**O4 [major]. Quality of affiliation is almost binary, and its reach depends on the smile-only self-read.**
- Bond supply per partner token per tick is capped at Δt·κ_other. Quality enters only through the λ_b threshold on cost to the anchors in the pullback metric.
- So intake ≈ presence time × the fraction of tokens within λ of the satiety-display anchors.
- The anchors sit at the agent's own satiety-display region. With today's mouth-only read-back, "within λ" is mostly "near a smile". Warm words and attention reach the anchors only through the bounded context shift P_c h (‖·‖ ≤ r_max).
- **Repair.**
  - (a) A multi-channel innate satiety display (vocal and gaze components), as for P1's O3.
  - (b) Let supply mass per token carry graded quality: b_j = Δt·π·κ·(1−ê)₊·q_j, with q_j a bounded function of cost within λ. Conservation is unaffected, because supply is still capped.
  - (c) Let r_max grow with lived evidence, as a tethered drift.

**O5 [major]. Need-to-behaviour effects are hard to learn from Seamless.**
- Ledgers are latent and unidentifiable from 2–10-minute stranger interactions (designer's OPEN 1). Their effect on behaviour is learned only as far as simulated ledger configurations correlate with recorded behaviour. A2 and P1 share this.
- In LT the *direct* routes (φ(u)-gated supply mass, P-zero) work without learning. So the need has a structural effect from day 1, but the *content* of that effect, i.e. what the state does with an unmet bond row, is weakly trained.
- **Repair.** Use a short living-meta-training stage on Seamless repeat pairs and V02 sessions in sequence (like P1's Stage 2), with ledgers carried across sessions and an outer loss on next-session self prediction. Or accept day-1 innateness and let nightly replay shape it, which is the design's position. Not fatal: the guarantees do not depend on it.

**O6 [minor]. Everything habituates (F6), including things that should not.**
- **Repair.** This is already in the design through learned refill. Add one innate class of "non-depleting" heads (b ≡ ∞, plain capped attention) for stable facts and persistent threats. Make the safety commodity's threat supply refill fast. LT with b = ∞ reduces to thresholded attention, so this is a setting of the same operation.

**O7 [minor]. Training is sequential over time, with min-cap subgradients.**
- **Repair.** The designer's smooth-min in training only. TBPTT of 125 ticks is adequate. Throughput risk is 2–3×, within budget.

**What it cannot express (net of repairs):**
- planning and counterfactual emotion beyond 25 ticks;
- third parties;
- graded intensity within an atom beyond mass and position;
- word meaning through the body beyond "how would I say this".

### 4.3 Novelty

**Against prior work.**
- **Entropic OT as attention.** Sinkformers (doubly stochastic attention) and Sparse Sinkhorn attention exist.
- **Partial and unbalanced entropic OT with capped scaling updates** is Chizat et al. 2018 and Benamou et al. 2015. The solver is known.
- **Column caps** exist in MoE routing: expert capacity, BASE layers' balanced assignment, Sinkhorn routing.
- **Column-wise competition** exists in Slot Attention.
- **A carried supply ledger** has two precursors:
  - the NMT **coverage vector** (Tu et al. 2016): attention accumulated per source word to stop over- and under-translation, but soft, a feature, not a constraint;
  - **short-term synaptic depression** (Tsodyks–Markram): resources used by transmission and recovering at a rate.
- **Hellinger–Kantorovich / WFR dynamics** give continuous-time mass creation and destruction.

**What is new: the carried two-sided ledgers inside the plan's constraints.**
- Attention's marginals become state that the plan drains and sources refill, with conservation exact by construction.
- It comes with the "want nothing / nothing fits" threshold and the stratification read from the LP's binding pattern.
- I know of no layer in which *both* marginals of the attention plan are depleting state with refill and an exact conservation law. It is not coverage (soft, one-sided, unconstrained), not MoE capacity (per step, not carried), and not Sinkhorn attention (equalities, no state).

**Useful on its own?** Yes, clearly, outside affect:
- retrieval-augmented generation that does not re-use the same passage;
- decoding with exact coverage;
- multi-agent and resource allocation layers;
- tracking-by-assignment with track budgets;
- any layer that should be able to attend to nothing.

**Verdict.** **The most attention-level operation of the four.** It is a strict generalisation of attention (attention is its stated degenerate case), and it adds four capacities attention lacks. The candidate's needs, satiation, habituation and episodic writing all *follow from the operation*. That is the closest any of my four comes to Principle 10's "one formal core".

### 4.4 Cost (note)

- About 27 M trainable parameters (about 50 M with frozen parts); $150–250 including the main run.
- If batch-parallel efficiency is poor, my estimate is up to about 2–3× the designer's A100-hours, still under about $300.
- On the M1: 2 GFLOP per tick at 12.5 Hz, under 0.5 GB, 5–10 ms. Dispatch-bound and plausible.
- **No obstacle.**

---

## 5. Single most original candidate: **P2, Ledgered Transport**

**Why P2 and not P1, the other strong contender:**
- **P2 introduces an operation whose defining property is new and is the goal's property.** Attention with carried, depleting, refilling marginals and exact conservation.
  - Satiation, the rate identity, habituation, "counting once", "wanting nothing" and "nothing here fits" are theorems of the layer, true for every input and every head.
  - It generalises attention strictly and is useful outside this project.
- **P1 is the boldest *application*.**
  - Incongruence as curvature, the per-person frame as gauge, the renormalisation pyramid: it is the most imaginative mechanism in my set, and I would keep it as the next "boldest" slot if one is open.
  - But its operation is, at core, the resolvent of an orthogonal-sheaf (connection) Laplacian. Sheaf neural networks already compute loop consistency and frustration. Its additions (content masses, the covariant time link, the group Hebbian rule) are real but secondary.
- **A8 and A2 are strong, well-integrated syntheses of known parts.**
  - A8's satiable retrieval and swap read are new.
  - A2's flat-bottomed deficit-clipped need energy is the cleanest structural answer to Principle 6 in my set.
  - Neither is new at the level of attention.

---

## 6. Fatal objections

**None.** Every objection above has a repair that keeps the candidate's core idea. The most serious, which a second critic should check:
- **A2 O1, wishful perception feeding bond intake.** Repaired by reading intake from the evidence, not from the flowing z^o, and by stopping E_N's gradient into the other-body block. If the designer insists that the flow acts on z^o *and* intake reads z^o, the rate identity's protection against self-generated intake is lost. Even then, the repair does not touch the core: energy, flow and need clip.
- **P1 O1, H5 and the stability claim.** A strictly convex per-tick energy has no metastable Ψ, so topological protection needs a non-convex on-site term. The claim of contraction "whatever the transports" holds only for exogenous transports. Repaired by a quartic term at the coarse levels, or by placing the attractor claim on the closed loop.
- **A8 O1 and O4, the hull limit and the recall–reconsolidation runaway.** Repaired by a free latent block and by tethers and caps on re-tagging and use-priority.

---

## 7. Grafts the repairs point to (information for cross-breeding)

- **LT inside A8.** Replace A8's satiable-retrieval bias with LT recall ledgers. This gives exact non-retelling and the misfit/absent distinction in retrieval, and A8's need tilt becomes the demand side.
- **P1's evidence solve inside A2.** Bond intake read from a partner-evidence pathway that the need flow cannot move (A2 O1).
- **A2's multi-timescale per-person attachment fields inside P2 and P1.** This fixes P2 O2 and gives P1 person-specific bond structure.
- **A2's retargeting of Seamless people into the agent's control space inside A8's 𝓟.** Day-1 "through my own body" becomes literal (A8 §1.1).
- **CovProp's mirror links as a transport *within* LT's cost.** The cost c(q, k) measured after a learned per-pair rotation gives complementarity (his distress → my concern) a structural place in P2.

---

## 8. Scores (information only; not averaged, not used to drop)

| | C1 express/learn | C2 goal fit | C3 novelty | C4 train/run |
|---|---|---|---|---|
| A8 | 8 | 8 | 6 | 8 |
| A2 | 8 | 8 | 5 | 9 |
| P1 | 7 | 7 | 7 | 7 |
| P2 | 7 | 8 | 9 | 8 |
