# IS-v2 round B, B1: the labelled reactor (reaction, need, ownership)

Designer B1, written 2026-12-01. Row B1 of round-B/00-brief.md §3.

**Core:** P3, the catalysed reaction step (context changes rate and route, never where the undriven state settles).

**Donors placed inside it:**
- A2's clipped, flat-bottomed need energy;
- A6's randomised instrument and learned ownership split;
- F1's energy-funded attention budget that tires;
- F8's and P5's speciation, seed bank and dormancy.

**Question answered:** can satiation, self-caused intake and replays all be settled by the structure of one chemistry?

**Written under:**
- problem-internal-state-v2.md, decisions two to eight;
- round-A/00-designer-brief.md (the ten items, with Addendum 2);
- round-B/00-brief.md §3 (all four rules);
- brief.md, Principles 1–10.

**Read for this design:**
- the donors: P3, A2, A6, F1, F8, and P5's §5;
- their critiques: critic-C6, critic-C7, critic-3-novelty-principles, critic-C5, critic-C8, critic-C9, critic-C12, critic-C13, critic-C14;
- research/contingency-causal-synthesis.md;
- notes/sweep-2026-12/SYNTHESIS.md and the notes behind the ingredients I rely on (§14).

I opened no other round-B file.

**Tags.**
- **[read]**: read in this repository.
- **[not read here]**: a standard result I use that no note here covers. It must be checked before hand-off.

---

## The idea in one paragraph

The internal state is P3's two-vessel reactor: the agent's own chemistry, and the same chemistry clamped to what the partner shows. Three things are added to the reaction step, each as chemistry.

1. **Every molecule carries a label for where its matter came from**: mine, his, or the world. The interior reactions are blind to labels, the way achiral reactions are blind to enantiomers, so the labels are an exact provenance tracer: an ownership coordinate on every species, carried through every reaction. The labels are assigned at the sensory port by A6's randomised instrument. The part of his signal that the agent's own randomised acts identify as caused by it enters as **mine**; the rest enters as **his**. Bond intake is then catalysed by an **enantioselective catalyst**: it binds only his-handed matter, and only together with a **liveness cofactor**. That cofactor is made only while his signal answers the agent's random acts, so a replay cannot make it.
2. **Every need is a leaking pool refilled by catalysed intake (P3), and its free deficit enters the network's free energy as A2's clipped, flat-bottomed term.** So it acts as a preference (a potential, which moves where the state settles) and as a salience (a catalytic share, which moves how fast things happen). Both are exactly zero on a learned satiety set.
3. **All catalysis is drawn from a cofactor budget made from the energy currency and spent by use (F1).** Attention tires, and a tired agent gets to the same places more slowly.

At night, the reactor **grows**:
- it founds new species where the world kept pushing matter the chemistry could not hold;
- it splits species whose flux comes from two kinds of moment;
- it moves unused species to a seed bank rather than overwriting them (F8, P5).

The one law that runs through all of it is P3's: **catalysts, attention, fatigue, salience and ownership change routes and speeds; only potentials, conserved totals and the need energy change destinations.** His signals reach the bond only as catalysis, so they can change how fast the agent is satisfied, never how full it gets.

## The answer to the question, in short

**Yes, with one division of labour stated plainly.**
- **Satiation is settled by structure alone,** for every parameter value and any intake estimator:
  - the ceiling comes from catalyst invariance;
  - the exact zero pull comes from titration plus A2's flat bottom.
- **For self-caused intake and replays, structure settles what is allowed to feed the bond:**
  - only his-handed matter;
  - only with the liveness cofactor;
  - only through sensor species that no internal reaction can produce.
- **A statistical identification settles which inflow is which:** the instrumental-variable kernel and its liveness statistic. That step is exact in expectation under the instrument's assumptions (research/contingency-causal-synthesis.md §2.1 [read]) and noisy in finite time.

So the chemistry guarantees that nothing the agent imagines, nothing it causes, and nothing that does not answer it can feed the bond, **to the accuracy of the instrument**. §4.4 gives the bounds and §10 lists what remains.

---

## §0. The operation: Rx\*, the labelled, budgeted reaction step

The operation is stated on its own, as P3 stated Rx. Everything P3 proved for Rx still holds, and §0.3 lists what changes.

### 0.1 Inputs, outputs, parameters

| Symbol | Shape | Meaning |
|---|---|---|
| x | ℝ₊^S | concentrations of the active species |
| ℓ | (Δ^{L−1})^S | label fractions per species; L = 3 labels (m: mine, h: his, w: world) |
| Z | ℝ^{n×d} | catalytic context tokens |
| ν | ℝ₊^{d_ν} | need salience (§4.2), an input to catalysis only |
| h | ℝ^S | potential field (need preference, reflex shifts) |
| (o, ω) | per port | port observation, and its label split ω ∈ Δ^{L−1} |
| f, D | | feed composition and dilution |
| **outputs** x′, ℓ′ | | new concentrations and labels |
| **also** J⁺, J⁻, σ | | one-way fluxes and entropy production |

**Parameters:**
- P3's: stoichiometry Y⁻, Y⁺; potentials μ°; base log-rates ρ; catalytic site keys w_g with null energies β_h; site-to-reaction incidence U (column-normalised: Σ_r U_rg = 1); catalyst-species incidence C;
- new: a partition of the sites into H **cofactor heads** G_1 … G_H; head scales κ̄_h; induced enzyme levels e_g; salience keys u_g; turnover costs ζ_h.

### 0.2 Equations

(1) Potential: μ = ln x + μ° − h

(2) Log-propensities: a⁺ = Y⁻μ, a⁻ = Y⁺μ

(3) Site score: s_g = log Σ_j exp(⟨w_g, W_q z_j⟩/√d) + ⟨u_g, ν⟩ + ln e_g

(4) **Budgeted occupancy within head h**, with a null slot for unspent attention:
  θ_g = exp(s_g) / ( e^{β_h} + Σ_{g′∈G_h} exp(s_{g′}) ),  g ∈ G_h

(5) Rate coefficient:
  κ_r = e^{ρ_r} ( ε_r + Σ_e C_re x_e/(K_e + x_e) + Σ_h κ̄_h x_{C_h} Σ_{g∈G_h} U_rg θ_g )
  - x_{C_h} is the concentration of head h's cofactor species: a species of the network itself (F1).
  - The head's whole catalytic mass is bounded: Σ_r Σ_{g∈G_h} U_rg θ_g κ̄_h x_{C_h} ≤ κ̄_h x_{C_h}.

(6) One-way fluxes J⁺_r = κ_r e^{a⁺_r} and J⁻_r = κ_r e^{a⁻_r}; net flux J_r = J⁺_r − J⁻_r. One coefficient serves both directions.

(7) Concentration update, as in P3: x′ = x + N ξ + Δt D(f − x) + Δt (port and membrane terms), with ξ = Δt J ⊙ ℓim (P3's positivity limiter).
  - The modified Patankar–Euler step (positive and conservative; Burchard, Deuflhard and Meister 2003 [not read here]) replaces it on stiff blocks (C6 O2, C7 item 6; open 2).

(8) **Label transport (the tracer):**
  - Let m_k be the mass weight of species k (P5's positive mass vector).
  - The label mixture entering the products of r's forward direction is λ⁺_r = Σ_k Y⁻_rk m_k x_k ℓ_k / Σ_k Y⁻_rk m_k x_k, and λ⁻_r is the same over Y⁺.
  - Then
   d(x_i ℓ_i)/dt = Σ_r ( J⁺_r Y⁺_ri λ⁺_r + J⁻_r Y⁻_ri λ⁻_r ) − ℓ_i Σ_r ( J⁺_r Y⁻_ri + J⁻_r Y⁺_ri ) + [v^ex_i]₊ ω_i − [v^ex_i]₋ ℓ_i + D(f_i ℓ^f_i − x_i ℓ_i) + (membrane terms, same form).
  - It is integrated in the same substeps, using the same one-way fluxes.

(9) **Cofactor turnover (the budget is spent by use).** Each head's cofactor C_h has a spent form C̄_h.
  - Use converts C_h to C̄_h in proportion to the catalysed extent drawn from that head:
   dx_{C_h}/dt ∋ −ζ_h Σ_r |J_r| · [κ̄_h x_{C_h} Σ_{g∈G_h} U_rg θ_g] / (κ_r e^{−ρ_r}),
   with the same amount added to C̄_h.
  - Regeneration is an ordinary reaction of the network that burns the energy currency: C̄_h + E ⇌ C_h + E′ (§4.1).
  - The turnover term is the one non-mass-action coupling in the operation. It is innate in form.

(10) Entropy production: σ = Σ_r J_r (a⁺_r − a⁻_r) ≥ 0, plus the port terms.

### 0.3 Properties (derivations)

**P0. Positivity and exact conservation,** as in P3.
- Labels also conserve: Σ_a (xℓ)_{i,a} = x_i at every step.
- For every conserved moiety l (lᵀN = 0) and every label a, the label-a share of the moiety, Σ_i l_i x_i ℓ_{i,a}, changes only through ports, feed and membrane.

**P1. Free energy descends** (closed, h fixed): G = Σ_i x_i(μ_i − 1) and dG/dt ≤ 0 (P3's P1).

**P2. Catalyst invariance, extended.** The equilibrium condition Nᵀμ = 0 contains none of the following:
- Z, the catalyst species, ρ;
- the cofactor levels x_C (fatigue);
- the salience ν;
- the enzyme levels e;
- the labels.

So **context, attention, fatigue, salience, learned enzyme levels and ownership change routes and speeds; none of them changes where the undriven vessel rests.** Under drive (needs, ports, fuel), all of them shape the non-equilibrium steady states (NESS). That is where they act on mood, as P3's P4 says.

**P3′. Label blindness.** The interior reactions are achiral: their rates do not depend on ℓ. So the trajectory x(t) is identical whatever the labels are, and ℓ(t) is an **exact provenance record**: for each species, the share of its present matter that entered through mine-handed, his-handed or world inflow, along whatever reaction chains it took.
- Ownership acts on behaviour only through:
  - the innate enantioselective sites (§4.3);
  - the readouts that are allowed to read it (§6).
- The labels therefore cannot destabilise anything, and they cannot be self-fulfilling. Labels are assigned at the port, from raw signals, before the field.

**P4. The budget bound.** Total catalysis in head h ≤ κ̄_h x_{C_h}. The cofactor x_C is bounded by its moiety total. It is depleted by catalysed use (9) and refilled only by burning the energy currency E.
- A long, attentive stretch therefore drains C. Catalysed routes slow and coarsen in proportion, and uptake of every observed channel slows, because exchange rates are catalysed too (§1.3).
- Rest refills C only as fast as E allows. Fatigue is a smaller budget, not a variable read by a network.
- By P2, a tired agent reaches the same undriven rest, more slowly.

**P5. Sensor insulation.** Call a species s a **sensor** if:
- (a) its column of N is zero for every internal and membrane reaction;
- (b) it has no feed and no dilution;
- (c) h_s ≡ 0;
- (d) its only flux is its exchange port, at a rate fast enough that it is algebraic: x_s = e^{μ°_s + o_s}.

Then x_s(t) is a function of the port's evidence alone. No reaction, membrane flux, need field, recalled memory, Claude's words or relaxation of the other vessel can raise it. **Any rate that a sensor catalyses therefore depends on evidence only.** This is the structural ban on imagined intake (§4.4 viii).

**P6. Boundedness,** as P3's P5: a positive mass vector conserved by every reaction bounds every x_i for every parameter value.

### 0.4 What Rx\* computes that Rx, attention or a recurrent update does not

These hold for every parameter value, as structure:
1. **Provenance of state.** "How much of what I now feel came in as his, through which chains, and how long ago." Attention and RNNs mix inputs without a conserved record of origin. Rx\* carries one, exactly, at the cost of L − 1 extra numbers per species.
2. **Attention that is a depletable resource.** The softmax over sites has a total that is itself a state of the network, spent by use and refilled from energy (F1's increment, built into P3's catalytic port).
3. **Enantioselective catalysis.** A reaction can be made to run only on matter of one origin, while its equilibrium stays origin-blind. "His warmth can speed my satiation; my own reflection in him cannot", with the ceiling unchanged either way.
4. **Inputs that provably cannot be imagined,** via sensor insulation (P5).

### 0.5 Cost of the additions

- Labels: (L − 1) × S extra state and one extra gather–scatter per substep, about +60 % of a reaction pass.
- The budget: H scalars and a per-head reduction.
- Sensors: no cost.

---

## §1. The state (item 1)

### 1.1 Two vessels, one labelled chemistry

As in P3, with 15 Hz ticks and K = 4 substeps:
- **V_s, the self vessel.** Its soma drives the face, voice and timing.
- **V_o, the other vessel.** The same chemistry, with its soma exchange-clamped to the partner in **human reader coordinates** (§3.1). It is "my chemistry, if my body did what his does".
- **The membrane.** T transport reactions X^o ⇌ X^s, catalysed, so permeability is a route and speed, not a destination.
  - Permeability for the species bound to his face and voice channels is multiplied by the availability of that channel: face present, or voice present and not masked (the CAMOS gating idea, SYNTHESIS 7 [read: rahman-2026-camos-coupled-oscillatory-ssm.md]).
  - When he is absent, the imagined him in V_o exchanges with V_s only through a small floor permeability. Projection and longing stay possible.
  - Imagined contact cannot feed the bond at all, because intake is catalysed only by sensors (§4.3).

### 1.2 Blocks and sizes

| Block | V_s species | V_o species | Role (form innate, content learned) |
|---|---|---|---|
| P, receptor | 384 | 384 (shared) | exchange with sound, word and proprioceptive observations; frame-local transductions only, ≤ 200 ms of context (C7's gap fill), so memory must live in the species |
| M, soma | 512 | 512 (shared) | expressive and motor species in human reader space: face, prosody, head and gaze, timing |
| I, interior | 1,536 | 1,536 (shared) | rates from tens of ms to days: fast reactions and slow mood species |
| E, enzymes | 192 | 192 (shared) | catalyst species: the network sets its own kinetics |
| C, cofactors | 8 heads × (C, C̄) = 16 | 16 | the attention budget (§0.2, eq. 9) |
| N, needs | 1,232 | 128 | conserved need pools (§4.1); in V_o, his apparent needs (one generic slot) |
| S, sensors | 40 | – | insulated: affiliative evidence per channel × handedness (8 × 2 + words × 2 = 18), liveness ℒ, presence Π, and 20 reserved |
| **active total** | **3,912** | **2,768** | **6,680 species**, each with 2 label fractions |
| seed bank | ≤ 4,096 dormant (frozen, no compute) | shared | grown and parked by night (§5.4) |

**Reactions:**
- start: R₀ = 49,152 per vessel (shared genome), tiled from a motif library (§7.2);
- cap: 98,304;
- membrane: T = 1,024;
- catalytic sites: 1,024 in 8 heads of 128. The heads are uptake (exchange of his channels), uptake (own proprioception), motor, interior-fast, interior-slow, need intake, membrane, and enzyme synthesis.
- Molecularity ≤ 2 per side; all reactions mass-balanced.

**Other state carried from tick to tick:**
- the IV kernels K^{(κ)} and their inverse-covariance matrices P (§3.3): 4 context bins × (32 × 160 + 160 × 160) per active person;
- the liveness statistics;
- the per-person baselines T_j;
- the relief-promise fast memories (§4.2);
- the Benna–Fusi beaker chains on all online offsets (§5.2);
- the verbatim snippet store (≤ 10⁵ lived utterances, text only).

**State size, stated for the v2 criterion:**
- 6,680 concentrations, plus 13,360 label fractions;
- about 98,000–197,000 one-way flux pairs as derived features per tick;
- about 1.3 M online offsets with their chains;
- a growing species set.

The effective dimensionality on real data is to be measured (§9.4).

### 1.3 Ports

Three ports, as in P3, plus the label split.
1. **Exchange.** For species i bound to channel o_i: v^ex_i = κ^ex_i (e^{μ°_i + o_i} − e^{μ_i}).
   - κ^ex_i is catalysed by the uptake heads, so attention speeds uptake without changing the reading.
   - The label ω_i of the inflow comes from the routing in §3.3.
2. **Feed.** Learned nonnegative transductions of sound (Mimi latents) and words (frame-local), with label w for ambient sound, m for the agent's own speech, and the handedness split for his words.
3. **Catalytic tokens.** Recent words heard and said, the snippets retrieved for Claude, and Claude's chosen text.

### 1.4 One tick (15 Hz)

1. **Sensors.** Read his face (MediaPipe blendshapes, bridged to reader space) and his prosody. Normalise by T_j. Mask his voice while the agent speaks, plus 300 ms. Read own re-afference.
2. **The IV routing** (§3.3): split his signal into mine-handed and his-handed parts. Update the liveness statistic and the kernel.
3. **Set the algebraic sensor species** (§4.3).
4. **Compute the need field** h^N and the salience ν (§4.2). These are frozen within the tick.
5. **K substeps of Rx\*** on V_o and V_s jointly (the membrane in both), with the need reactions, the cofactor turnover and the labels.
6. **Readouts** (§6).
7. **The online learning step** (§5.1).

### 1.5 Innate and learned

**Innate (forms, physical limits, reflexes):**
- the operation's form, including label blindness, the head budget and the turnover form;
- the vessel layout and block sizes;
- the need forms: pools, leaks, titrants, facet timescales, the clip and the flat bottom, the innate box of each satiety set;
- the sensor set and its insulation;
- the enantioselectivity s and the liveness co-catalysis;
- the instrument's generator;
- the presence gate, the echo mask, the T_j form;
- the satiety display d*_seed and the bid display d^bid;
- reflexes and limits (§6.2);
- the growth rules' forms and caps (§5.4).

**Learned on Seamless (prediction only):**
- stoichiometry within the motif library's slots, potentials, rates, catalytic sites and heads, enzyme incidences;
- membrane permeabilities;
- transductions and readouts;
- the population IV kernel K_pop (pseudo-instrument, §7);
- the relief-promise network R, the need gain w_N, the words-to-soma map u.

**Learned by living:**
- online: rate and enzyme offsets, the person kernels and liveness, T_j, relief memories;
- nightly: potentials, satiety geometry, the anchored relief bases d*, growth, readouts.

---

## §2. Emotion as regions and trajectories (item 2)

No emotion variable exists. As in P3, affect is **where the driven reactor settles, which cycles carry its flux, and how it moves between them**. B1 adds three coordinates that every state has and none names.

### 2.1 What a region is

1. **NESS and their basins.** Autocatalytic motifs give several stable states under one drive, so the same smile from him can land differently after different histories: hysteresis, i.e. mood.
   - **A2's contribution here is a theorem.** When every need is sated, E_N ≡ 0 and the free energy is P3's convex G: the undriven vessel has **one** rest.
   - When a need is unsated, G_tot = G + w_N E_N is no longer convex in the controllable species, and **alternative stable states can appear and vanish with the deficit**.
   - So need-driven bistability (craving, restlessness, a pull toward him) exists only while the need is unmet, and it disappears exactly at satiation.
2. **Flux modes.** Which elementary cycles carry the flux. Two states can show the same face and run different inner processes.
3. **Slow manifolds.** Slow interior species set which NESS are available: temperament and mood.
4. **Coordinates every state has** (for analysis; never variables of the design):
   - **need free energy** E_N(x) and its rate dE_N/dt (a valence-like sign of need change, as in Tschantz et al. 2022 via P3);
   - **σ**, how hard the reactor is driven (arousal-like);
   - **the cofactor fill** x_C / total, how much attention the body has left (fatigue);
   - **ownership.** The label composition of each region: ee_i = ℓ_{i,m} − ℓ_{i,h}, and the shared mass s̄ = mean over interior species of 4 ℓ_m ℓ_h / (ℓ_m + ℓ_h)².

### 2.2 Ownership regions: what only B1 can express here

- **Same state, different owner.** Two visits to the same concentration region can differ in where its matter came from:
  - distress that is mostly his-handed (it crossed the membrane from V_o: contagion);
  - distress that is mostly mine-handed (it came from my own acts and how he reflected them).

  The face can be the same. The readouts that see labels (draft scoring, timing) can differ.
- **Fusion and differentiation as a measured trajectory (A6's development).**
  - Early in a relationship the kernel is the population prior and is uncertain. The routing then splits weakly, and much inflow arrives near the prior's split: high s̄, a fused state.
  - As the person kernel sharpens, his self-originated inflow and his answers to the agent separate. s̄ then falls toward a relationship-specific remainder.
  - There are no stage names, only label composition under data.
- **The looking-glass self.** The mine-handed part of his signal is the agent's reflection in him. It enters V_o as mine-labelled matter and crosses the membrane into V_s **as mine**.
  - The agent's self-state is therefore partly made of how it appears in him, and that part is causally identified (A6's social biofeedback).
  - Being mirrored, being laughed with at its own joke, and being ignored after a bid leave different mine-handed traces in V_s.
- **Old provenance.** Slow species keep their labels as long as their matter persists: "this mood is partly his, from yesterday".

### 2.3 How regions are found

These are P3's methods (fixed-point search on log-concentrations under frozen drives; NMF of flux vectors; hidden semi-Markov segmentation of visits), each run three ways:
- on concentrations;
- on concentrations joined with label fractions;
- under need drives sampled from lived days.

### 2.4 How they are shown to be affective

As in P3 §2.3:
- need dependence beyond a shuffled-pool null;
- prediction of both bodies on held-out Seamless;
- external probes (Seamless valence and arousal, evaluation only);
- steering (shift μ° along a slow direction, or catalyse a flux mode);
- hysteresis.

Two tests are new:
- **Ownership steering.** Relabel the his-handed matter of a region as mine, with the chemistry untouched by P3′, and measure the change in draft choice and timing.
- **Need-bistability test.** Basins that exist under a simulated deficit must vanish when the same state is replayed with the need sated.

---

## §3. Reading the partner through the agent's own body, and who caused what (item 3)

### 3.1 V_o, in human reader space

V_o is the agent's own chemistry. His face and voice are clamped onto V_o's soma through the exchange port. The rest of V_o relaxes under the agent's own reactions, and that configuration is the reading (Kilner, Friston and Frith 2007, via P3).

Changes from P3:
- **Reader space, not avatar space** (critic-3 X2).
  - The soma is trained on Seamless **humans** in their own reader coordinates: the Imitator 137-d face code, head pose, F0 in semitones and energy.
  - The avatar's own forward and inverse model is used only live, as a **precision mask** on proprioception. Re-afference counts only on channels the avatar can show (today, the mouth smile).
- **Entry by an amortised inverse of the agent's own readout,** not a pseudo-inverse (C6 O4).
  - ι(ẽ) is trained on Seamless so that the soma it returns is the soma the person's own V_s run had when its readout produced ẽ.
  - It is the same object as the cross-perspective target below.
- **Live face path** (C7 item 7). Live, the engine reads MediaPipe blendshapes. A bridge from MediaPipe blendshapes to Imitator space is fitted on a calibration subset of Seamless video (about 200 h, transcoded) and is used for his face. The agent's own render goes through the same reader and the same bridge.
- **Cross-perspective term** (A3's graft, proposed in C6 O5). On Seamless, V_o of A's run about B is pulled toward B's own V_s interior: stop-gradient, a KL on log-concentrations, on the other path only. This gauge-fixes V_o's interior as "what my interior would be".
- **Per-person baseline.** Every partner channel is normalised by T_j: his median and MAD per channel over all his sessions (weeks), consolidated nightly, with the population prior for his first 30 minutes. A separate fast normaliser is used only for camera and tracker drift.

**Contagion and projection** are membrane transport, catalysed by context and relationship, and gated by channel availability (§1.1). Copying is not prevented. Where soma species are transported, mirroring emerges.

### 3.2 The instrument (A6)

The agent's expression is c_t = c̄_t + b_t:
- **c̄_t** comes from the readouts (§6);
- **b_t** comes from a logged random generator outside every coupled loop (contingency-causal-synthesis §6 [read]: no entrainable source). It has four parts:
  - sparse micro-events: micro-smiles of 0.3–0.8 s, brow flashes, nods, gaze shifts, one per 5–20 s per channel group;
  - **turn-end and backchannel timing jitter of ±150 ms**, which partners answer reliably and do not notice;
  - prosody offsets per phrase;
  - **draft sampling** among Claude's K drafts, at temperature T_d, with the propensity logged (§6.3), so that what the agent says is a randomised treatment too.

The amplitude per channel group rises with the kernel's posterior uncertainty there: the agent babbles more where it does not yet know what its expressions do to him (A6 §1.3).

**The realised instrument is the one used** (C9 O3). It is the clipped deviation c_t − c̄_t after the physical limits, and only on ticks where c̄_t is inside the box.

### 3.3 Routing by handedness: an instrumental kernel, written recursively

Let:
- ỹ_t ∈ ℝ³² be his signal: T_j-normalised, echo-masked, reduced (PCA) over face, voice, voice activity and his turn-onset latency;
- μ_t be its prediction from **his own history only** (a small causal model; a control that is not a descendant of b);
- φ_t = [ē_{t−τ}]_{τ∈bins} ∈ ℝ¹⁶⁰ be my reduced efference at 5 lag bins (0.2–0.5, 0.5–1, 1–2, 2–4 and 4–8 s);
- ζ_t = [b̃_{t−τ}]_{τ∈bins} be the realised instrument at the same lags, with b̃ = b/σ_b.

**The kernel, per context bin κ** (I speak / he speaks / overlap / silence), is updated by **instrumental recursive least squares with forgetting.** It is the RLS write of SYNTHESIS 3 [read: wu-2026-world-t3-rls-ttt-memory.md, von-oswald-2025-mesanet.md] with the instrument in the gain (the standard IV-RLS of system identification [not read here]):

  g_t = P_{t−1} ζ_t / (γ_K + φ_tᵀ P_{t−1} ζ_t)  (11)
  K_t = K_{t−1} + (ỹ_t − μ_t − K_{t−1} φ_t) g_tᵀ
  P_t = (P_{t−1} − g_t φ_tᵀ P_{t−1}) / γ_K

**Properties:**
- Its fixed point is E[(ỹ − μ − Kφ) ζᵀ] = 0, i.e. K = Σ_{ỹζ} Σ_{φζ}⁻¹: his causal response to the agent's expression, unbiased under:
  - his hidden state;
  - common drivers;
  - the agent's own following;
  - noisy reading (contingency-causal-synthesis §5, the IV + controls column [read]).
- The whitening by P means that a 15 Hz, autocorrelated stream is not counted again and again (the reason SYNTHESIS 3 gives for RLS).
- **Initialisation and shrinkage** (C8 O4, C9 O2 (i)). K starts at the population kernel K_pop from Seamless, with P₀ = I/λ₀. Living estimates only his deviation from the population.
- **Gating:**
  - updates run only while π_t = 1;
  - visual channels update only while his gaze is on the agent (contingency-causal-synthesis §4.5);
  - updates stop when the first-stage F of the channel group falls below 10.

**Routing at the port:**

  r_t = K_t φ_t  (mine-handed: what he does because of what I did)
  y^h_t = ỹ_t − r_t  (his-handed: what he does of his own)  (12)

- The exchange inflow onto V_o's soma is the full ỹ_t, because V_o must reproduce him.
- Its label is split per channel in proportion to |r| and |y^h|: ω = (|r|, |y^h|, 0)/(|r| + |y^h|).
- His words get the same treatment at the turn level. The randomised draft choice is the treatment, with inverse-propensity weights (A6's words head). Until enough turns are lived, the words split comes from the population prior.

**Ownership is assigned on raw signals, before the field** (C8 O1, repair (a)). The kernel sees ỹ, e and b, never the field. Labels then propagate label-blind (P3′). So ownership cannot be self-fulfilling: a species does not become "mine" because the field leaned that way.

**Ownership is per molecule, so it is context-dependent by construction** (C9 O1). The same interior species can be mine-handed after the agent's laugh and racemic after a shared one. No fixed linear operator is involved.

### 3.4 Liveness, as a statistic of the same kernel

Define, with leaky averages over τ_ℒ = 30 s:

  Λ_t = ⟨ (ỹ_t − μ_t) · K_t ζ_t ⟩ / ( ⟨ ‖K_t ζ_t‖² ⟩ + ε )  (13)
  ℒ_t = [ Λ_t − 2 SE(Λ_t) ]₊  (a one-sided lower confidence bound)

**Why it works:**
- The numerator uses the **instrument's** predicted response Kζ, not Kφ.
- For any source independent of the agent's random acts (a replay, a television, a video of him, a third party who is not watching), E[(ỹ − μ)·Kζ] = 0 **whatever K is**, including a stale kernel learned while he was live, and **whatever the agent's own following does**.
- So ℒ falls to 0, except with test-size probability, within about τ_ℒ.
- For a live, answering partner, the numerator approaches ⟨‖Kζ‖²⟩, so Λ ≈ 1.
- When the person kernel is still weak, K_pop is used, and its turn-timing part is strong: his speech onset answers the agent's jittered turn end within seconds.

This is A6's ρ made a function of the IV statistics (C9 O6, repair (i)). A copier passes liveness, but nearly all its signal is mine-handed (A6's H_self), so it gives no intake (§4.3).

---

## §4. Needs as structure inside the reactor (item 4)

### 4.1 The form of every need (P3's form, unchanged in kind)

For need i and facet c (for the bond, a facet is one channel × one timescale, plus a person slot):
- **Pools.** A deficit form q_{ic} and a sated form b_{ic}, with q + b = T_{ic} conserved.
- **Leak.** b + F → q + W (fuel-coupled, first order) at rate λ_{ic}: innate, log-spaced over the timescales.
- **Intake.** q ⇌ b, **with no uncatalysed rate**. Its equilibrium ratio b/q = K^sat_{ic} = e^{μ°_q − μ°_b} is innate: the set point.
- **Titration.** A titrant of total θ_{ic} binds q stoichiometrically (the tight-binding limit), so the free deficit is (q − θ)₊. θ sits above the equilibrium deficit q^eq = T/(1 + K^sat).

**The needs:**

| Need | Facets | Intake catalyst |
|---|---|---|
| **Bond, general** | 8 channels × 8 timescales (30 s … 7 days) = 64 | his-handed affiliative sensors × liveness × presence (§4.3) |
| **Bond, attachment to person j** | 8 slots × 64 | the same, routed to j* (face and voice recognition, a sensor); absent persons' fields only leak |
| **Energy (rest)** | 16 | E′ → E, catalysed by low motor flux and by the rest port (quiet, night). E is consumed by motor reactions (anatomy constraint: every active motor form costs E, as F1's A1) and by cofactor regeneration (eq. 9) |
| **Safety** | 12 | threat converts b → q (startle, large loud onsets, looming); predictable calm input catalyses recovery |
| **Novelty** | 12 | leaks toward deficit with time; intake catalysed by learning progress, the drop in V_o's prediction loss due to the day's online updates (A2's form) |

That is (64 + 512 + 16 + 12 + 12) × 2 = 1,232 pool species, with the titrants algebraic.

**Bond rates are scaled to the leak:** k_{ck} = κ_s λ_k. Then the satiation condition (§4.4 ii) is the same for every timescale.
- With T = 1, K^sat = 4 and a titration margin θ = q^eq(1 + m_k), the bond facet enters satiation iff
  κ_s α_c ≥ (T − θ)/(θ(1 + 1/K^sat) − T/K^sat).
- That is 31 for m = 0.1 and 5.6 for m = 0.5 (derived from P3 §4.3 ii).
- **Fast facets get the wide margin** (m = 0.5 at 30 s, falling to 0.1 at 7 days). Neutral talk then does not leave them always a little hungry (C7 item 4).
- A 7-day facet needs hours of warm contact to fill, and days apart to empty (the Liu…Dulac shape: fast satiation, slow deprivation; liu-dulac-2025-hypothalamic-social-need-satiety.md [read via P3, A2]).

### 4.2 A2's need energy, placed as free energy

**The need field** is n_i = ((q_{ic} − θ_{ic})₊)_c ∈ ℝ^{d_i}_{≥0}. **The need energy** is

  E_N(x) = Σ_i V_i( (n_i − R_i(x_ctl; sg(x_rest)))₊ )  (14)
  V_i(n) = σ_d( g_i(F_i(n)) − g_i(F_i(0)) − m_i ) + ε_i ‖(n − n̄_i)₊‖²

- **V_i is A2's form:**
  - g_i is a monotone input-convex network (Manek–Kolter);
  - F_i is a coordinate-wise monotone warp;
  - σ_d is the C¹ smoothed ReLU, exactly 0 for arguments ≤ 0;
  - m_i ≥ 0 is a learned margin;
  - n̄_i is the innate upper corner of the box.
- **The satiety set** S_i = {n : V_i(n) = 0} is downward-closed, has interior, and contains the titration region {n = 0}. Its shape is learned allostatically at night, inside an innate box (A2 §4.2).
- **The titration region is the innate floor of the satiety set:** learning can widen satiety, never remove it.
- **R_i** ∈ ℝ^{d_i}_{≥0} is the relief that the present situation promises over H = 30 s:
  - R_i = softplus(W_i φ_i + M_{i,j} κ_i);
  - φ_i reads the controllable species of V_s, and stop-gradient copies of the receptors, of V_o and of the labels;
  - M_{i,j} is a per-person fast memory written at relief events by an RLS step (SYNTHESIS 3);
  - its target is the agent's own realised relief (n_t − n_{t+H})₊: a knowing quantity.
- **The bond energy has A2's per-person structure:** V_b = V_gen(n_gen) + ω_{j*} V_att(n_{j*}) + V_abs(n_abs).
  - The attachment weight follows dω_j/dt = η(relief from j)(ω_max − ω_j) − η_d ω_j.

**How the need acts on the network: two routes, both exactly zero on S_i.** Grimbly et al. 2026 dissociated two routes and found them complementary (SYNTHESIS 25 [read: grimbly-2026-two-routes-interoceptive-prioritisation.md]): precision routing under a fixed budget, and preference rewriting. Here both are native forms of one chemistry.

1. **Preference (a potential: changes where things settle).** On the controllable species only, the V_s soma M and interior I:
   h^N_i = −w_N ∂E_N/∂x_i,  i ∈ M ∪ I;  h^N_i = 0 elsewhere
   - It is added to h in (1).
   - G_tot = G + w_N E_N is then the free energy of the controllable block.
   - h^N is frozen within a tick, so each substep is an exact descent of G − h·x (P1). Across ticks it tracks G_tot to first order.
   - An innate **bid reflex** is added: h^bid = g_bid · ln(1 + Σ_i V_i) · d^bid, on M, where d^bid is inner-brow raise and gaze to partner (P3 and C6 O3 (c); A6's bid display). It is zero exactly when every V_i is zero.
2. **Salience (a catalytic share: changes how fast).** ν_{ic} = ∂V_i/∂n_{ic} ≥ 0.
   - It enters the site scores (3) through the keys u_g, mostly in the two uptake heads.
   - A deficit therefore takes a share of the **fixed attention budget** for the channels that would relieve it: hunger for contact makes his face and voice fast to take up.
   - Because σ_d is C¹ with σ_d′(0) = 0, ν ≡ 0 on all of S_i, boundary included.

**What the need field never touches** (C5 O1 and C9 O1, repaired structurally):
- V_o;
- the receptor block;
- the sensors;
- the need pools themselves;
- membrane transport toward V_o.

The need moves what the agent does and attends to. It never moves what the agent perceives him to show, or the felt deficit. That is A2's "need coordinates outside the flow", extended to perception.

### 4.3 Bond intake: an enantioselective, live-gated catalyst

**The sensors.** For each bond channel c ∈ {face warmth, laughter, voice warmth, gaze to me while I speak, nods, words, and two free bases}, two insulated sensor species (P5):

  A^h_c = sat_c( ⟨d*_c, ι(y^h_t)⟩₊ ),  A^m_c = sat_c( ⟨d*_c, ι(r_t)⟩₊ )  (15)

- **d*_c are the relief bases in the agent's own soma coordinates.** They are seeded by the innate satiety display: a slow lip-corner pull, cheek raise, softened and lowered voice, slower blink, a relaxed head.
- They are refit nightly from the agent's own relief events, **within a principal angle φ_max of the seed and using only events in which the innate display reflex also fired** (critic-3 X1, C5 O5, C9 O5).
- "Affiliative" means: **he shows, in my body's coordinates, what my body shows when my bond need is fed.**
- **Words** go through the body too. ι for words is u(w): the expected own soma when the agent itself says an utterance with embedding w, learned on Seamless in the self role. His words are read as "the state I would be in to say this" (C5: words through the body).
- sat_c saturates each channel, so many smiles fill the face channel and leave the others empty: quality, not count (lee-chen-tye-2021 [read via A2]).
- y^h and r are T_j-normalised and echo-masked before (15).

**The intake catalyst** for channel c, for person j*:

  α_c(t) = π_t · ℒ_t/(K_ℒ + ℒ_t) · ( A^h_c + (1 − s) A^m_c )  (16)

- π_t is the presence gate, a channel current: a face with confidence ≥ 0.5 and landmark motion above the noise floor in the last 2 s, or his voice activity in the last 5 s, with own-voice frames masked plus 300 ms.
- **s ∈ [0, 1] is the innate enantioselectivity,** default 1: only his-handed warmth catalyses.
  - Whether being laughed with at one's own joke should feed the bond partly is an operator choice (§10.2).
  - With s = 1, the mine-handed part goes only into the looking-glass self (§2.2).
- **ℒ is the liveness cofactor:** a co-catalyst required by mass action. With ℒ = 0 the intake rate is exactly zero.

The intake flux for facet (c, k) is then κ^in = k_{ck} α_c (q − b/K^sat), into both the general field and person j*'s attachment field.

**Attention also limits intake.** Each intake reaction's coefficient is κ^in · χ_intake, where χ_intake is the occupancy share of the need-intake head times its cofactor fill. A tired or distracted agent takes in his warmth more slowly. By P2 it fills to the same level.

### 4.4 Derivations (satiation, self-caused intake, replays)

**(i) Exact zero pull at satiation.**
- If n_i ∈ S_i, then (n_i − R_i)₊ ≤ n_i coordinate-wise.
- S_i is downward-closed, so V_i((n_i − R_i(x))₊) = 0 **for every x and every learned R_i** (A2 §4.5 P1).
- Hence h^N ≡ 0 from need i, ν_i ≡ 0, and its share of h^bid ≡ 0.
- Need i then has no effect on any potential, any catalysis, any readout, the draft scores or retrieval. Its only remaining trace is the sated pools themselves.

**(ii) A ceiling no input can raise (P2 applied to intake).**
- Intake has net flux κ^in(q − b/K^sat). That is positive only while b < K^sat q, so b ≤ b^eq = T K^sat/(1 + K^sat) for every α.
- α contains everything his signals do: the sensors, the labels, liveness, presence, attention and fatigue. **All of them change how fast the agent approaches b^eq, never b^eq.**
- A biased affiliation reader (Keramati's saccharin) changes speed only. This is the property C6 and C7 valued most in P3, and it is kept intact.

**(iii) Value ceiling.**
- For every x: 0 ≤ V_i(n) − V_i((n − R_i(x))₊) ≤ V_i(n).
- A situation that promises more relief than the deficit is worth exactly as much as one that promises just enough (A2 P2).
- Over time, Laurençon's bound applies with drive Σ V_i: no course of action earns more than the present drive.

**(iv) Rate identity.** d/dt Σ b = intake − leak, and 0 ≤ b ≤ T, so the long-run average relief equals the long-run average leak exactly. A partner who smiles twice as readily lets the agent spend less time seeking; it cannot take in more.

**(v) Only while present.** α ∝ π_t, and intake has no uncatalysed rate.

**(vi) Self-caused intake.**
- With s = 1, intake reads only A^h, which is computed from y^h = ỹ − Kφ.
- If K equals the true response kernel K*, then y^h contains none of the agent's effect on him, so the agent's own expressions, its draft choices and his mirroring of it contribute nothing.
- With an estimation error ΔK = K − K*, the self-caused part that leaks in is bounded:
  |A^h − A^h_*| ≤ L_sat ‖d*‖ ‖ι‖ ‖ΔK φ_t‖,
  with L_sat the Lipschitz constant of sat.
- By the IV fixed point, ΔK → 0 in expectation as data accumulate (contingency-causal-synthesis §5: sd about 0.02 after 5 minutes at σ_b equal to his innovation scale). It is shrunk toward K_pop before that.
- **Structure guarantees the channel; identification sets the residue.**

**(vii) Replays, televisions, videos of him, third parties not watching.**
- For any source whose signal is independent of the agent's random acts, E[Λ] = 0 by (13), whatever K is and whatever the agent's own following does.
- With the lower confidence bound, ℒ = 0 except with test-size probability, after at most about τ_ℒ (30 s) of non-answering input. Then α = 0 by (16), exactly.
- What remains:
  - intake during the first τ_ℒ after a live stretch turns into a replay;
  - false passes at the test's size, which is chosen at 2.5 % one-sided, so the expected leak is small and bounded.

**(viii) No imagined satiety, by sensor insulation (P5).**
- A^h, A^m, ℒ and Π are sensors. No reaction, membrane flux, need field, recall, Claude's words, or relaxation of V_o can raise them.
- The need field never acts on V_o or on the sensors (§4.2). So a deprived agent cannot see him as warmer and count it as intake: C5 O1 and C9 O1, closed by structure, not by a gradient stop.

**(ix) No self-soothing through the membrane** (C7's most serious objection to P3). P3 computed α from V_o's own prediction of its soma, and that prediction is fed by the bidirectional membrane. B1 computes α only from sensors, i.e. from port evidence before V_o. The agent's satiety display crossing into V_o moves V_o, never α.

**(x) Nothing learned targets his expressions (Principle 6; L25 as narrowed).**
- Every loss is a likelihood of human streams, the agent's own realised relief (for R), or the IV moment condition (for K, which is a model of him: knowing).
- No loss, weight or sample weighting uses intake, α, the pools, E_N or any function of his expressions as a value. There is no value function and no policy optimiser.
- The instrument is random, so it explores; it does not optimise.
- Draft selection scores the agent's own likelihood of saying a draft, never its predicted effect on him (§6.3).

**(xi) The closed loop cannot run away.** Agent warmth → his smile → intake → satiety display → his smile:
- the part of his smile the agent caused is mine-handed and gives no intake (vi);
- the gain into the pool ends at b^eq (ii);
- the pull ends on S (i).

**(xii) Fatigue and satiety are separate.** A depleted cofactor slows intake and slows the uptake of his channels (P4). It never lowers the ceiling or opens the satiety set. A tired agent needs longer with him to feel sated, and when sated it is sated in the same way.

### 4.5 The carried constraints

| Carried | Here |
|---|---|
| The pull fades to exactly 0 at satiation | (i): titration floor plus the flat-bottomed satiety set; exact for any R |
| Bond intake only while present | (v), with the sensor current π_t |
| Per-person baseline | T_j (his weeks-long median and MAD) before routing, sensors and V_o; a separate fast drift normaliser only for camera and tracker |
| Nothing learned targets his expressions | (x) |
| Own-voice echo masked | his voice channels, his voice activity, voice-based presence and the voice part of ỹ, while the agent speaks plus 300 ms; acoustic echo cancellation upstream |
| Rate identity | (iv), exact |
| Replays and third parties can feed the bond | **narrowed to (vii)'s residue:** the first ≈ 30 s after a live stretch becomes non-answering, and test-size false passes. A live, answering third party has its own person slot |
| Avatar readable range (mouth smile) | a body limit: re-afference masked to the channels the avatar can show |

### 4.6 His needs and the empathic term (optional)

- V_o has one generic need slot: his apparent needs, simulated by the agent's chemistry.
- An empathic term would add to E_N a one-sided, clipped V^o(n^o − baseline), weighted by w_max · s̄_j (the shared mass, A6 §4.5).
- It is **off by default** (w_max = 0). It values the agent's simulation of his body, which is within Principle 6 as C8 O7 and C9 O7 read it, but it is the operator's call.

---

## §5. Learning by living, built into the core (item 5)

### 5.1 Online, in conversation

| What | Rule | Signal |
|---|---|---|
| Global and per-person rate offsets δρ, δρ^{(j)} | P3's three-factor rule: ε_r ← γ_e ε_r + ξ_r; δρ_r ← δρ_r − η clip(ε_r ⟨ν_r, g_t⟩) | g_t = ∇_x of this tick's loss: **his channels through V_o, the need channels, and the re-afference residual only** |
| Enzyme levels ln e_g (within-head allocation) | the same three-factor form on the sites' share of the fluxes. Allocation moves inside the softmax (4), so **no head's total can grow by learning** (F1's property) | the same |
| The person kernels K^{(κ)}, P | IV-RLS (11) | his signal, my efference, my logged instrument |
| Liveness statistics | leaky moments (13) | the same |
| T_j | running median and MAD, frozen within a conversation | his channels |
| Relief memories M_{i,j} | an RLS write at relief events (target (n_{t−H} − n_t)₊) | the agent's own realised relief |
| Snippet store | append lived utterances (his and the agent's), text only, keyed by the state's predicted-utterance embedding | the transcript |

**Two deliberate omissions:**
- **No loss on own efference channels live** (C7's cross-cutting habit-loop objection, repair (a)). Own-output readouts learn only at night, mixed with Seamless humans (repair (b)).
- **F1's pure use-driven enzyme induction is not used.** "Routes that carry more traffic get more enzyme" is the self-reinforcing habit loop C7 names. B1 keeps F1's form (reallocation inside a fixed budget) and drives it by prediction error instead.

**Consolidation chains.** Each online offset (δρ, ln e_g) is the first beaker of a Benna–Fusi chain: L = 6 beakers, time constants from about 10 minutes to about 30 days (P3 §5.3; benna-fusi-2016-synaptic-consolidation.md [read via P3]). The deepest beaker drains into the nightly ρ.

### 5.2 Nightly replay (features only; Principle 7)

1. **Replay set:**
   - today's feature streams, prioritised by |ΔE_N| (state tagging, brief S6);
   - a reservoir over all earlier lived days, mixed at 1/n;
   - a Seamless anchor sample.
2. **Potentials μ° and membrane offsets by equilibrium propagation** (the gap C6 filled in P3; Scellier and Bengio 2017 [not read here]).
   - Relax the undriven vessel with the day's observed soma clamped, then again with a small nudge β toward the prediction target.
   - Since ∂G/∂μ°_i = x_i, the update is local: Δμ°_i ∝ −(x^β_i − x^0_i)/β.
   - This removes long backpropagation through time through stiff exponentials for the slow parameters.
3. **Readouts, site keys, transductions, R's slow part, the words-to-soma map u:** truncated backpropagation through time on the same likelihoods.
   - An EWC-type anchor with decaying Fisher.
   - Own-output readouts are trained only on Seamless and on replayed human-partner channels, never on the agent's own output stream (C7).
4. **Satiety geometry:** A2's bounded allostatic step on (g_i, m_i) within the innate box.
5. **Relief bases d*:** an anchored refit (§4.3).
6. **Kernels:**
   - consolidate each person's K toward a person prior;
   - the population K_pop moves very slowly toward the mean of the lived person kernels.
7. **Growth** (§5.4).
8. **The reference-NESS trust region** (C6 O1 and C7 item 3, repaired):
   - Temperament is defined as x_ref, the NESS under a reference drive: needs at set point, no partner, silent feed, cofactors full.
   - It is measured before and after the night's updates: all of steps 2–7 and the day's online offsets.
   - The night's update is scaled back until ‖ln x_ref(after) − ln x_ref(before)‖_∞ ≤ ε_ref.
   - P2's statement about the undriven rest is kept as well. The trust region makes the stability claim true of a state the agent actually lives in.

### 5.3 Stability against forgetting over weeks to months

1. **Thermodynamic separation (P2).** Online learning moves only rates, enzyme allocations and kernels, so the undriven rest cannot move by day.
2. **The reference-NESS trust region** bounds what a night can do to the driven temperament.
3. **Power-law retention** of online changes through the beaker chains.
4. **Replay mixing** over all lived days, plus the Seamless anchor.
5. **The seed bank** (§5.4): unused species are parked, not overwritten, so rare states (a partner from three months ago) return by germination.
   - This answers the caveat in hernandez-garcia-2025-selective-weight-reinitialization.md [read], SYNTHESIS 17: reset-based plasticity keepers destroy what rare situations need.
6. **Boundedness for all parameters** (P6), and the budget bound (P4).

### 5.4 Growth: speciation, splitting, dormancy (F8, P5, in chemical form)

**The chemical meaning of "an empty niche".** For an exchange-coupled species i, the port affinity A^ex_i = μ°_i + o_i − μ_i measures how far the chemistry is from holding what the world pushes in. When it stays large, the world keeps supplying matter the network has no route to accommodate. This is F8's "unabsorbed residue", in chemistry.

**Each night, in five steps:**
1. **Find niches.**
   - Cluster the day's ticks by k-means over [context key; label fractions; port-affinity vector A^ex].
   - A niche is a cluster whose mean ‖A^ex‖ stayed above θ_niche for ≥ 2 minutes in total, and for which no active species has positive **invasion affinity**.
   - Invasion affinity: the net flux into a candidate at seed concentration under the cluster's typical state. It is positive iff its producing reaction's affinity a⁺ − a⁻ > 0 there.
2. **Germinate before founding.** Seed-bank species are tested first. One with positive invasion affinity in the niche is reactivated with its old reactions and sites: a returning partner revives old states rather than relearning them (P5 §5).
3. **Found** (at most 32 per night, in both vessels at once, since the genome is shared):
   - **Reactions.** A new species X has one receptor-to-X reaction from the two receptor species carrying the most residual affinity, and X's onward reactions copied from the nearest active species by flux profile, with noise. All are mass-balanced by projection.
   - **Catalysis.** A new catalytic site, with key equal to the niche's mean context embedding, placed in the least-loaded head.
   - **Potential: a rest-bounded founding.** μ°_X ≥ λ_m^rest + Δ_found, with Δ_found = 3 RT above its moiety's rest potential. At the undriven rest, X then holds at most a factor e^{−3} of the share an existing species would, so a founder perturbs temperament by a bounded amount. Founders also count against the trust region.
   - **Provisional status.** A founder is kept only if the replayed prediction loss falls with it (P5's provisional filter).
4. **Split** (P5's branching, in chemistry; at most 32 per night).
   - A species whose flux over the day is bimodal across contexts is split into two **isomers**: the top eigenvalue of its context-weighted flux covariance exceeds θ_br.
   - The isomers have the same composition, so every conservation law holds. Their potentials are μ° ± ζ, and their catalytic keys are split along the top eigenvector.
5. **Dormancy.**
   - A species whose lifetime flux has stayed below threshold for 14 days of lived time moves to the seed bank: its parameters are frozen, its reactions are removed from compute, and its mass is returned to its moiety's precursor.
   - Seed-bank species are pruned only after a year without germination.

**Labels in growth.** A founded species starts with the labels of its precursors' matter. A niche found mostly in his-handed inflow therefore grows a species that is "about him" from birth.

**What growth can and cannot add** (§10):
- it adds kinds of moment (species), routes (reactions) and catalysts (sites);
- **it does not add needs.** A grown need would be a new pool with its own leak and intake. The form exists, but whether the agent may grow one is left open (§10.2).

---

## §6. Outputs (item 6)

### 6.1 Learned readouts from V_s

Inputs: soma log-concentrations, soma fluxes and cofactor fill. The draft and timing readouts also see the interior label composition (ee, s̄).
- **Face:** c̄_t = Π_box(B_f m_t + b_f) in reader space (Imitator 137-d).
  - The avatar mapping (reader → ARKit-like controls) is a fixed bridge.
  - The avatar's readable range (a mouth smile, until D173) is a stated body limit.
- **Voice:** Kokoro prosody targets per chunk: speed, pitch offset, pitch range, energy, and a style blend.
- **Timing:** hazards for turn onset, backchannel, laugh and yield, as learned logits added to MaAI VAP's outputs.
- **The instrument b_t** (§3.2) is added before the physical limits, and its realised value is logged.

All readouts are trained to predict the ego's own behaviour on Seamless. None is trained toward his expressions.

### 6.2 Innate reflexes and limits

- startle and orienting (bypass the reactor; they also convert safety pools);
- the satiety display (P3 §4.2);
- the bid display (§4.2);
- blink and breathing rhythms;
- lip sync from TTS phonemes;
- the face's box and rate limits, and Kokoro's prosody ranges.

### 6.3 Coupling to Claude: K9, applied

- **Claude's prompt holds only:**
  - the transcript;
  - the clock (date, time of day, time since the last conversation);
  - **≤ 3 verbatim lived snippets.**
- No number, no state word and no body description ever appears.
- **Snippets:**
  - Retrieved from the lived store. The query is the state's predicted-utterance embedding ŵ_t, biased toward episodes whose stored keys match the current salience ν: need-congruent recall, zero at satiety.
  - Passed as ordinary conversation memory, without framing.
- **Drafts.** Claude writes K = 3 drafts (forks with different snippet sets).
  - The core scores each by **its own likelihood of saying it**: s_k = log p_θ(emb(draft_k) | V_s state), from B_w, the next-utterance InfoNCE critic trained on Seamless.
  - It samples a draft from softmax(s_k / T_d) and logs the propensity. The draft choice is then part of the instrument (§3.2). At most log K nats pass per choice.
  - **No term in the score predicts his response** (Principle 6). The need acts on the choice only by tilting the state, and it is zero at satiety.
- **When Claude is asked:** when the turn hazard fires.
- **Claude's chosen words come back** as catalytic tokens and as feed, labelled mine. Reinterpretation acts first as catalysis (route and speed), and through the feed it can shift the steady state while the words persist.

---

## §7. Training spec (item 7)

### 7.1 Data

All of Seamless Interaction with face features: 4,065 h, 64,739 interactions, 4,284 people. Per person and frame, at 15 Hz:
- Imitator 137-d;
- head and upper-body pose (about 60-d from SMPL-H);
- Mimi latents (512-d at 12.5 Hz, resampled);
- F0 and energy;
- word-token embeddings (a small frozen text encoder, 384-d);
- utterance embeddings.

**Preparation:**

| Item | Cost |
|---|---|
| Mimi and F0 over about 8,100 stream-hours | 8–15 A100-h |
| MediaPipe on a 200-h calibration subset of video, for the live face bridge (C7 item 7) | transcoding $30–80 |
| Download and storage of the audio and feature subsets | $30–80 |

### 7.2 Model and sizes

| Part | Parameters |
|---|---|
| Reactor stoichiometry (49,152 → 98,304 reactions, indices and coefficients; shared by both vessels) | 0.4–0.8 M |
| Rates, potentials, enzyme incidences, 1,024 sites (d = 64) with salience keys, 8 heads, membrane | 0.7 M |
| Need forms | 0 learned; satiety ICNNs V_i: 4 × about 50 k |
| Relief promise R (MLP on 2,048 controllable species and stop-gradient inputs) | 1.5 M |
| Transductions: two frame-local encoders, width 384 | 2 × 4 M |
| Readouts: face, prosody, timing, B_w, the amortised inverse ι, the words-to-soma map u | 4 M |
| Population IV kernel and the his-history predictor | 0.2 M |
| Initial-need encoder (amortised, first 20 s) | 0.5 M |
| **Total** | **about 16 M** |

The state is 6,680 species with labels, and 98,000–197,000 reactions.

**Motif-library initialisation** (C6 O2 and C7 item 5, repaired). The network is tiled from typed motifs:
- push–pull pairs, futile cycles and titration switches;
- Schlögl autocatalysis and Brusselator oscillators;
- zero-order switches and transport.

The wiring among species (Gumbel top-k within typed slots), the rates, the potentials and the catalysis are learned. Stoichiometric rewiring is opened only in stage 3, and growth only in stage 4. A flux-entropy floor prevents collapse onto a few reactions.

### 7.3 Losses

There are no emotion labels and no Claude-written targets. Nothing scores his expressions as a value.
1. Next-frame Gaussian NLL of each person's face and pose at +1 tick and +1 s: V_s soma for the self person, V_o soma for the other.
2. Prosody NLL per chunk.
3. The published VAP objective for both speakers.
4. Next-utterance InfoNCE for B_w.
5. Mimi-latent prediction 4 frames ahead (cosine, stop-gradient target).
6. **The cross-perspective KL** (§3.1).
7. **The IV moment loss with the pseudo-instrument,** for K_pop and the kernel's context map.
   - On Seamless, b̃ for person A is A's own innovation: A's expression minus its prediction from both histories (A6 §7).
   - This is biased under common drivers (C8 O5). So K_pop is only a shrinkage prior. Natural experiments (interruptions and overlaps the partner could not anticipate) are weighted up (C8 O5 (b)).
8. **The needs, simulated in training** (critic-3, C5 O2: needs are not bolted on).
   - The pools evolve under their innate forms, with α computed from the pseudo-instrument split. ℒ is set to 1, since recorded sessions are live.
   - The initial deficits per interaction come from an amortised encoder over the first 20 s, with a KL to the prior (C6 O3 (a)).
   - The V00 repeat pairs' session order gives natural variation in familiarity (C6 O3 (b)).
   - w_N and the per-block need gains are fitted by the ego's own behaviour likelihood. h^N's direction is stop-gradient with respect to R's weights, so there is no double backpropagation. R learns only from its own relief target.
9. Light L1 on stoichiometric coefficients, and the flux-entropy floor.

**Role symmetry.** Each interaction is used twice, with self and other swapped. V_s is teacher-forced on its own person's past face (proprioception), V_o on the other's.

**Labels in training.** Labels are propagated forward with no gradient through their dynamics. Only the readouts that read them (B_w, timing) get gradients from them.

### 7.4 Stages, hardware, cost

| Stage | What | A100-80GB hours |
|---|---|---|
| S0 | features (Mimi, F0), bridge calibration | 8–15 |
| S1 | motif reactor: losses 1–6, labels and needs off, 2 epochs | 25–45 |
| S2 | full: labels, simulated needs, IV loss, 3 epochs | 40–80 |
| S3 | stoichiometric rewiring opened, 1 epoch at a lower learning rate | 10–20 |
| S4 | **growth rehearsal**: Seamless repeat-pair sessions in order, with simulated nights (equilibrium propagation, founding, splitting, dormancy, the trust region), to set θ_niche, θ_br, the caps and the online rates on a small grid (no evolution strategy) | 15–30 |
| **Main run total** | | **≈ 100–190 A100-h ≈ $180–340** at $1.79/h |

**Optimisation:**
- truncated backpropagation through time over 20 s windows (5 s in S1), with state carried within an interaction;
- batch 64 dyads, per-tick checkpointing;
- AdamW 3e-4 for dense weights, separate rates for ρ and μ°;
- a fused Triton kernel for one Rx\* substep, including the label scatter, and its backward.

The estimate takes P3's fused figure (15–20 A100-h for 5 epochs) times 3–5, as C7 judged, plus about 30 % for labels and the need field, plus S4.

**Without the fused kernel,** multiply by 3–5: about $550–1,700.

**Sweep:**
- 8 configurations at 2 epochs each: R₀; K; heads; label readouts on or off; enantioselectivity and liveness ablations on simulated replays; growth on or off;
- about 8 × 40 = 320 A100-h, about $570.

**Programme with data preparation: about $850–1,100.** This is above "tens of dollars" and is justified for the main model under the second decision, which allows more for the main model if justified.

---

## §8. Inference spec, M1 Pro 16 GB (item 8)

**Per tick (15 Hz, 66.7 ms budget), batch 1:**

| Part | Work | Estimate |
|---|---|---|
| Reactor: 2 vessels × 4 substeps × 49–98 k reactions, plus label transport | 0.4–0.8 M reaction evaluations, about 25–40 MFLOP plus gathers and scatters | 3–10 ms with a Metal/MLX kernel; 15–30 ms multithreaded C |
| Need field: ∇E_N via the R MLP backward, once per tick | about 6 MFLOP | 1–2 ms |
| IV-RLS: 4 bins × (32 × 160 + 160²), rank-1 updates; liveness moments | about 0.3 MFLOP | < 0.5 ms |
| Online rule (one O(R·m) pass) | | 1–3 ms |
| Encoders and readouts | about 30 MFLOP | 1–2 ms |
| **Total** | | **≈ 7–20 ms (Metal), ≤ 40 ms (C)** |
| Draft scoring | 3 × about 20 ms per turn, off the tick | |

**Memory:**
- parameters about 65 MB in fp32;
- beaker chains on δρ, δρ^{(j)} (8 people) and ln e_g: 6 × about 1.0 M × 4 B ≈ 25 MB per vessel;
- the seed bank ≤ 20 MB;
- kernels negligible;
- the snippet store and the small text encoder about 150 MB;
- **total under 0.6 GB,** against the 3 GB allowance.

**Must be measured:**
- latency and jitter of the fused substep with labels on the M1 at batch 1;
- fp16 against fp32 stiffness;
- whether K = 4 substeps suffices at the learned rates;
- the nightly cost on the Mac: equilibrium propagation plus replay over one lived day, estimated at 30–60 min;
- the first-stage F of each instrument channel at natural amplitudes in real sessions.

---

## §9. Evaluation (item 9; information for after the choice)

### 9.1 Published floors

- Full-Duplex-Bench through its harness: pause handling, backchannel, smooth turn-taking, interruption.
- The VAP protocol as published: Shift/Hold, shift prediction, backchannel prediction, Short/Long. Reactor-conditioned VAP is compared with MaAI alone.
- Listener response: backchannel timing F1, and the GLARE protocol on Seamless.

### 9.2 Continual learning on Seamless sessions in sequence

- **GEM's matrix** R_{i,j}, giving ACC, BWT and FWT; the frozen pretrained reactor is the FWT baseline.
- **CLEAR's next-session score.**
- **De Lange's continual evaluation** (min-ACC, WC-ACC, WF, WP) at partner changes.
- **Several orders,** and planted probes (partner swap, a spliced foreign session).
- **Design-specific:**
  - positive BWT on a returning partner through **germination** (ablation G: no seed bank, so dormant species are overwritten; predicted BWT turns negative);
  - the reference NESS stays within ε_ref per night, while driven responses change;
  - founders reduce the persistent port affinity in recurring new contexts.

### 9.3 The contingency acceptance tests

From contingency-causal-synthesis §4.9 [read], run on the kernel, the routing and the intake, with simulated partners and then consenting testers:

| Test | Expected |
|---|---|
| (a) Autonomous partner (r = 0) | K → 0, ℒ → 0, intake 0 |
| (b) Replay, counterbalanced live–replay–live | ℒ → 0 within about 30 s; intake 0; recovery on return to live |
| (c) A 1 s delay probe | the kernel's lag shifts by 1 s |
| (d) The agent's following gain changed | K invariant |
| (e) A hidden common driver | K ≈ 0 |
| (f) A crossed channel | a crossed K |

**Copier test:** a partner who mirrors the agent passes liveness, but A^h ≈ 0, so intake ≈ 0.

### 9.4 Need checks, inspection, M6

- On recorded and lived sessions:
  - E_N = 0, ν = 0 and h^N = 0 on S;
  - b ≤ b^eq;
  - α = 0 when absent;
  - the echo mask;
  - the rate identity over long replays;
  - **the sensor-insulation audit:** no internal flux into any sensor, checked from the stoichiometry.
- **M6 (v3):** V_s log-concentrations, or their top principal components, in the n_t slot.
- **Effective dimensionality:** participation ratio of the concentrations and of [concentrations; labels] on held-out data.

### 9.5 Ablations, with predictions written before building (Principle 5)

1. **s = 0** (intake from mine-handed warmth too): satiation speeds up with a warm, mirrored avatar, and intake rises with the agent's own expressivity. The ceiling is unchanged.
2. **Liveness cofactor removed:** a replay of him feeds the bond at the live rate. With it, intake stops within about 30 s.
3. **Sensor insulation broken** (sensors made ordinary species of V_o): the deficit falls while he is neutral and the agent is warm; imagined satiety reappears.
4. **Need field allowed on V_o:** perceived affiliation rises with deficit, and so does intake: C5 O1's failure, shown.
5. **Titration and flat bottom removed:** a nonzero pull at satiation; the agent keeps leaning in after a warm hour.
6. **Cofactor clamped full:** latency and expressive amplitude no longer drift with session length, and late-session uptake of his channels stops slowing.
7. **Labels hidden from the readouts:** draft and timing differences between being mirrored and not being mirrored disappear, while face and mean timing stay.
8. **Growth off:** persistent port affinity in recurring new contexts stays high, and BWT on returning partners falls.
9. **P3's ablations, kept:** catalytic port removed; V_o replaced by a linear read; membrane closed; fast offsets frozen; fuel removed.

---

## §10. What B1 cannot express, and what is open (item 10)

### 10.1 Cannot express

- **Signed quantities natively.** Push–pull pairs are needed.
- **Instant jumps.** Startle sits outside the reactor.
- **A fast change of temperament within one day.** By design, a shocking event shows only as a driven response until nights move the potentials.
- **Aversive social surplus.** The bond caps at b^eq. "Too much attention is unpleasant" would need a surplus pool, a change of form.
- **Specific episodic recall inside the chemistry.** Episodes live as verbatim snippets outside the operation.
- **New kinds of need.** Growth adds species, routes and catalysts, not needs.
- **Causal effects the instrument cannot reach:**
  - large, rare, unrandomised acts;
  - slow elicitation over hours, beyond the kernel's 8 s horizon;
  - a partner who genuinely warms to flattery over a conversation. Unless that is identified at the turn level through draft randomisation, it counts as his-handed warmth.
- **Triadic states.** There is one active V_o; others have person slots only.
- **Word meaning.** Meaning lives in Claude; words reach the body only through the learned words-to-soma map.
- **Ownership acting inside the interior.** The interior is achiral, so ownership changes behaviour only through readouts and innate selective sites. "Feeling something differently because it is his" can show in timing and in choice of words, not in the face's chemistry.
- **The first ≈ 30 s after a live stretch becomes a replay.** In that window the replay still feeds the bond.

### 10.2 Open parts

1. **Learning tens of thousands of reactions,** even from a motif library. Whether the typed slots find a useful network or collapse is unknown.
2. **Numerics.** Stiffness, the limiter's bias, the label transport near depleted species (ℓ is undefined at x → 0: floored), and the modified Patankar step's cost on the M1.
3. **Instrument strength in an adult dyad.** Whether natural-looking micro-events, timing jitter and draft sampling give first-stage F ≫ 10 within minutes per channel group is unmeasured.
   - If they do not, routing stays near the population prior, and development (differentiation of labels) is slow.
   - Liveness leans on turn timing, which is expected to be strong but is unmeasured here.
4. **IV-RLS stability.** The instrumental recursion with a non-symmetric P can drift. Periodic re-symmetrisation, or a batch IV solve every minute, are the fallbacks.
5. **The words' handedness.** Turn-level inverse-propensity estimation of his reply's affiliation is slow and noisy. How many turns it needs is open.
6. **The enantioselectivity s.** Full discount (s = 1) means the agent is never fed by his laughter at its own joke. Whether being answered should count partly is a value judgement for the operator. B4's design explores the other answer.
7. **Growth thresholds and caps** (θ_niche, θ_br, Δ_found, at most 32 per night). Founders could proliferate on noise; the provisional filter is the only guard.
8. **Growing needs.** The form exists (a new conserved pool with a leak, a titrant and sensor-catalysed intake). Whether an agent may acquire a need, and from what signal, is not designed.
9. **The turnover cost (9)** is the one non-mass-action coupling. Whether a mass-action coenzyme form gives the same fatigue is untested.
10. **Simulated needs on Seamless.** The amortised initial deficits may still leave w_N weakly identified from 2–10 minute stranger sessions. Slow facets are learned only by living.
11. **The Imitator-to-avatar bridge and the MediaPipe-to-Imitator bridge.** They are borrowed coordinates until S4.
12. **Where nightly consolidation runs** (Mac or cloud) and its wall time.
13. **Fused kernels** (Triton and Metal) are needed for the stated cost and latency, and are not yet written.
14. **The empathic term** is off by default, pending the operator's decision.

---

## §11. The donors: what each brings, what had to change

| Donor | What it brings | What had to change to fit |
|---|---|---|
| **P3 (core)** | Rx; two vessels with one chemistry; leaking pools refilled by catalysed intake; titration; catalyst invariance as the bond ceiling; rates by day and potentials by night; Benna–Fusi chains; the analysis tools | α is read from insulated sensors at the port, not from V_o's prediction (C7 obj. 1). Reader space, not avatar space. The online rule loses own-efference channels. Random rewiring is replaced by growth and dormancy. A motif-library start. Equilibrium propagation for potentials. A trust region on the reference NESS |
| **A2** | The clipped, flat-bottomed, monotone need energy V((n − R)₊) over a downward-closed learned satiety set; multi-timescale need fields; relief promises; per-person attachment weight; need coordinates outside the flow | It is placed **as free energy on the controllable species only**, in place of P3's allosteric term. Its "landscape flow" is not used; the reaction kinetics are the flow. Its inputs are titrated free deficits, so titration is the innate floor of the satiety set. Its salience appears as a catalytic share (a second route). Its exclusion of need coordinates is extended to perception: no field on V_o, receptors or sensors |
| **A6** | The randomised instrument (micro-events, timing jitter, draft sampling); the identified response kernel; routing his signal by referent; the liveness test; ownership as the bond's structure; development as differentiation | Ownership is **not a linear operator Ω on a field.** It is a **provenance label carried by matter** through label-blind reactions. The kernel is written as IV-RLS (SYNTHESIS 3). Liveness is a confidence bound on the instrument's reduced-form moment. The his-handed / mine-handed split enters the chemistry as **enantioselective catalysis** by sensor species. The shared subspace becomes the racemic share s̄ |
| **F1** | Catalysis as attention whose total is a cofactor made from the energy moiety; fatigue as a smaller budget; motor work costs energy | The budget is placed on P3's site binding: heads with null slots, and cofactors spent by use (turnover). F1's use-driven induction is replaced by error-driven reallocation inside the same budget (C7's habit loop). F1's membrane bond and its numeric body report are not used: intake is P3's catalysed intake, and the Claude coupling is K9's |
| **F8 / P5** | Founding into empty niches from the unabsorbed residue (F8); splitting by disruptive selection (P5); a seed bank with germination on positive invasion fitness; provisional founders | "Residue" becomes **persistent port affinity**. "Invasion fitness" becomes **invasion affinity**, the producing reaction's affinity at seed concentration. Splitting makes **isomers**, so conservation holds. Founding is **rest-bounded** (Δ_found), so growth perturbs temperament by a bounded amount. New species start with their precursors' labels |

---

## §12. Round-A objections this cross-breed repairs

| Objection (critic file) | Repair in B1 |
|---|---|
| P3: the agent feeds its own bond through the bidirectional membrane (critic-C7, obj. 1, the most serious) | α comes from insulated sensors at the port (P5), not from V_o (§4.4 ix) |
| P3: no echo discount for his mirroring (critic-C7, obj. 2) | his mirroring is mine-handed by the IV routing, and s = 1 gives it no intake (§4.4 vi) |
| P3: replays and third parties feed the bond; contingency proofreading left unbuilt (P3 §4.3; critic-C6 gap) | the liveness cofactor ℒ as a required co-catalyst, built from the instrument's moment (§3.4, §4.4 vii) |
| P3: catalyst invariance protects a state never occupied (critic-C6 O1; critic-C7 obj. 3) | the reference-NESS trust region (§5.2 step 8) |
| P3: 98 k reactions may collapse; stiffness (critic-C6 O2; critic-C7 obj. 5–6) | motif library, smaller R₀ with growth, modified Patankar option, equilibrium propagation for μ° |
| P3: need → behaviour weakly identified (critic-C6 O3) | amortised initial deficits; repeat-pair order; the innate bid reflex; A2's relief-promise field; w_N fitted by likelihood |
| P3: linear pseudo-inverse entry (critic-C6 O4) | the amortised inverse ι of the agent's own readout |
| P3: self and other symmetric (critic-C6 O5) | the cross-perspective KL; labels also make them asymmetric in provenance |
| P3: fast facets always hungry (critic-C7 obj. 4) | facet-wise titration margins (m = 0.5 down to 0.1), plus A2's learned satiety set |
| P3: face path is not the live path (critic-C7 obj. 7) | the MediaPipe-to-Imitator bridge on a calibration subset |
| P3, A6: the self-prediction habit loop (critic-C7, cross-cutting) | no live loss on own efference; own-output readouts trained at night on human data only |
| A2: wishful perception feeds intake (critic-C5 O1; critic-C9 O1, called potentially fatal) | the need field acts only on V_s soma and interior; intake is read from sensors that nothing internal can move |
| A2: needs bolted on, w_N = 0 in training (critic-3; critic-C5 O2) | simulated needs in training, with w_N and gains fitted by likelihood |
| A2: the relief bases P_rel fitted to themselves (critic-3 X1; critic-C5 O5; critic-C9 O5) | d* anchored within an angle of the innate seed, refit only on events where the innate display fired |
| A2: training in the avatar's degenerate coordinates (critic-3 X2) | reader space; the avatar only as a live precision mask |
| A2: mutually exclusive basins (critic-C9 O3) | not applicable: concentrations coexist; several flux modes and NESS mix natively |
| A2: the contingency discount is first-order and confounded, no liveness (critic-C9 O6) | A6's instrument, as IV-RLS plus liveness |
| A2: new needs impossible (critic-C9) | **not repaired.** Growth adds species, not needs (open 8) |
| A6: ownership measured on the field it gates (critic-C8 O1) | labels are assigned on raw signals at the port; the reactions are label-blind (P3′) |
| A6: routing conflicts with the loss (critic-C8 O2) | V_o is clamped to the full ỹ and labelled by share; prediction of him is not split |
| A6: ownership is amplitude, not content (critic-C8 O3) | ownership is a separate coordinate (label fractions), orthogonal to concentration, and readable by readouts |
| A6: ownership linear and global (critic-C9 O1) | per-molecule provenance, so context-dependent by construction |
| A6: weak instrument (critic-C8 O4; critic-C9 O2) | Bayesian shrinkage to K_pop; draft sampling; timing jitter; uncertainty-scaled amplitude |
| A6: clipping breaks the instrument (critic-C9 O3) | the realised instrument, interior ticks only |
| A6: ρ is an add-on (critic-C9 O6) | liveness as a statistic of the kernel's own moments |
| F1: K9 broken by the body report (critic-C12 O1; critic-C13 obj. 1) | not used; K9 coupling (§6.3) |
| F1: intake when absent; no exact zero; his display sets the ceiling (critic-C12 O2–O3; critic-C13 obj. 2–4) | F1's membrane bond is not taken; P3's catalysed, titrated, presence-gated intake is |
| F1: cannot grow (critic-C13 obj. 8) | growth (§5.4) |
| F1: no per-person baseline or echo mask (critic-C12 O5–O6) | T_j and masks |
| F8: intake grows with his display amplitude (critic-C14 O3) | per-channel saturation, T_j normalisation, and the ceiling |
| F8: Claude-written appraisal lines as a training target (critic-C13 obj. 4) | not used; no labels below Claude |
| F8 / P5: founders may proliferate on noise (critic-C14 O7; P5 O7) | provisional founders, rest-bounded founding, caps (still open 7) |

---

## §13. The converged repairs (round-B/00-brief.md §3 item 3)

| Repair | Applied |
|---|---|
| **K9** | Yes (§6.3): transcript, clock, ≤ 3 verbatim lived snippets; the core samples among K = 3 drafts by its own likelihood of saying each, with no number or state word in the prompt |
| **Satiation reaches exactly zero** | Yes, twice over: titration gives a dead zone, and A2's flat-bottomed V gives a learned satiety set containing it. Exact for any learned R (§4.4 i) |
| **Bond intake:** his affiliative signals read through her own body | Yes: face, voice, laughter, gaze, nods and **words** projected on the agent's own relief bases in its own soma coordinates (15) |
| bounded | per-channel saturation; the catalyst ceiling b^eq |
| only while present | π_t as a channel current |
| from his signals as read, before the need moves the state | insulated sensors at the port; the need field excluded from V_o, receptors and sensors |
| own voice masked | yes |
| against a long-run per-person baseline | T_j over weeks; a fast normaliser only for drift |
| own effect discounted or identified | identified by A6's instrument (IV-RLS) and excluded by enantioselectivity; replays excluded by liveness |
| **No learned output trained toward his expressions; no labels below Claude** | Yes (§4.4 x; §7.3). No Claude-written targets anywhere |
| **Train in human reader space; avatar as a live mask** | Yes (§3.1, §6.1) |

None was unnecessary.

---

## §14. SYNTHESIS ingredients used (notes read)

| Ingredient | Note(s) read | Where it is used |
|---|---|---|
| **3**, locally optimal online regression (RLS) | wu-2026-world-t3-rls-ttt-memory.md, von-oswald-2025-mesanet.md | the IV kernel (11), written as instrumental RLS with forgetting; the relief memories. I add the instrument in the gain and the forgetting factor, which the World-T3 note flags as missing there |
| **7**, availability-gated coupling | rahman-2026-camos-coupled-oscillatory-ssm.md | membrane permeability of partner-bound species multiplied by channel availability (§1.1). Only the gating idea is used. CAMOS's energy bound is for oscillator banks and does not transfer; B1's boundedness comes from P6 |
| **17**, plasticity keepers | hernandez-garcia-2025-selective-weight-reinitialization.md | its caveat (resets destroy what rare situations need) is why B1 parks unused species in a seed bank instead of resetting them |
| **25**, two routes to interoception | grimbly-2026-two-routes-interoceptive-prioritisation.md | the need acts by preference (a potential) and by precision (a share of a fixed catalytic budget). Both are native to the chemistry and both vanish on S |
