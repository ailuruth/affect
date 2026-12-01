# IS-v2 round A, P3 (chemistry): the catalysed reaction step, and a two-vessel reactor as the internal state

Designer P3, written 2026-12-01. Field: chemistry (reaction networks, catalysis, equilibria).
Follows 00-designer-brief.md and 00-primitive-addendum.md, both Addenda 2. No other candidate or critic file was opened.

**The idea in one paragraph.** Chemistry has an operation that machine learning has not used as a layer: a set of quantities that react with each other, under mass action, with a free energy that can only fall, and with catalysts that change **how fast and by which route** the mixture moves but provably **not where it comes to rest**. I state this as a differentiable operation, Rx (§0). Its equilibrium contains softmax attention and entropic optimal transport as special cases, and it adds what they lack: finite budgets that deplete and regenerate, several conserved totals at once, products of concentrations (coincidence), a separation of "route and speed" (catalysis) from "destination" (potentials), and, when driven by fuel, cycles, switches and oscillations. The internal state is then built as **two vessels with the same learned chemistry**: one is the agent, the other is "the agent's own chemistry clamped to what the partner shows". A membrane between them carries contagion. Needs are **conserved pools that leak** (fuel-driven) and are **refilled by catalysed reactions**; the partner's affiliative signals are the **catalyst** of bond refilling, so by catalyst invariance they can speed satiation but can never push the agent past its set point. Learning by living changes **enzyme levels** (rates) online and **potentials** (where things settle) only at night, which gives a thermodynamic account of stability: a day of living can change how the agent responds, not the landscape it rests on.

---

## §0. The operation: Rx, the catalysed reaction step

Stated on its own, before any use.

### 0.1 Inputs and outputs

| Symbol | Shape | Meaning |
|---|---|---|
| x | ℝ₊^S | concentrations of S species (the state); kept strictly positive |
| Z | ℝ^{n×d} | catalytic context: n tokens (anything: words, retrieved items, sensory tokens) |
| h | ℝ^S (sparse) | potential field: an input that shifts species' potentials (where things settle) |
| f, D | ℝ₊^S, ℝ₊ | feed composition and dilution rate (an open, stirred reactor, "CSTR" form) |
| Δt | scalar | step length |
| **output** x′ | ℝ₊^S | the new concentrations |
| **also** J, σ | ℝ^R, ℝ₊ | net reaction fluxes (useful features) and the entropy production |

**Parameters.**
- Reactant and product stoichiometry Y⁻, Y⁺ ∈ ℝ₊^{R×S}, sparse (at most m nonzeros per row; molecularity ≤ 2 per side here, coefficients in (0, 2]). N = (Y⁺ − Y⁻)ᵀ ∈ ℝ^{S×R} is the stoichiometric matrix; ν_r = Y⁺_r − Y⁻_r is reaction r's direction.
- Standard potentials μ° ∈ ℝ^S.
- Base log-rates ρ ∈ ℝ^R.
- Catalysis: G catalytic sites with keys w_g ∈ ℝ^d and free-site energies β_g; a sparse site-to-reaction incidence U ∈ ℝ₊^{R×G}; optionally, catalyst **species** e with incidence C ∈ ℝ₊^{R×E} and saturation constants K_e.

### 0.2 Equations

(1) chemical potential: μ = ln x + μ° − h

(2) log-propensities: a⁺ = Y⁻ μ, a⁻ = Y⁺ μ  (so e^{a⁺_r} = ∏_i (x_i e^{μ°_i − h_i})^{Y⁻_ri}, mass action)

(3) binding of context to catalytic sites (competitive, with a free-site term):
θ_gj = exp(⟨w_g, W_q z_j⟩/√d) / ( e^{β_g} + Σ_l exp(⟨w_g, W_q z_l⟩/√d) )

(4) rate coefficient (the catalysis):
κ_r = e^{ρ_r} · ( ε_r + Σ_e C_re · x_e/(K_e + x_e) + Σ_g U_rg Σ_j θ_gj )

(5) net flux, **one coefficient for both directions**:
J_r = κ_r ( e^{a⁺_r} − e^{a⁻_r} )

(6) extent with a positivity limiter: ξ_r = Δt J_r ℓ_r, where ℓ_r = min over the species i that r consumes of min(1, (1 − ε) x_i / (Δt Σ_{r′} consumption of i by r′)).

(7) update: x′ = x + N ξ + Δt D (f − x)

(8) entropy production: σ = Σ_r J_r (a⁺_r − a⁻_r) ≥ 0.

Implementation detail: J_r is computed in log domain as κ_r e^{max(a⁺,a⁻)} (1 − e^{−|a⁺−a⁻|}) · sign, with μ clipped above; x is floored at ε inside ln.

### 0.3 Properties (derivations)

**P0. Positivity and exact conservation.** The limiter keeps x′ > 0. For any left null vector l of N (lᵀN = 0, a "conserved moiety"), lᵀx′ = lᵀx when D = 0, exactly, at every step, whatever the parameters. A network can carry many such totals at once.

**P1. Free energy can only fall (closed, undriven case: h constant, D = 0).** With G(x) = Σ_i x_i (μ_i − 1), in continuous time
dG/dt = Σ_r J_r ⟨ν_r, μ⟩ = −Σ_r κ_r (e^{a⁺_r} − e^{a⁻_r})(a⁺_r − a⁻_r) ≤ 0,
because (eᵃ − eᵇ)(a − b) ≥ 0. So G is a Lyapunov function for every parameter setting (thermodynamic consistency by construction, because both directions share κ_r and the potentials are shared across reactions).

**P2. Catalysis invariance.** J = 0 for all r with κ_r > 0 iff Nᵀμ = 0. That condition does not contain κ. So the equilibrium does not depend on catalysis: not on Z, not on catalyst species, not on ρ. It is the unique minimiser of the convex G over the compatibility class {x > 0 : Lx = Lx₀} (L spanning the conserved moieties): the Lagrange condition is μ = Lᵀλ, i.e. Nᵀμ = 0. **Context and catalysts choose the route and the speed; potentials and conserved totals choose the destination.**

**P3. Two known operations are equilibria of Rx** (checked numerically on toy networks in a scratch script, with random catalysts; synthetic, not evidence about people):
- **Softmax attention.** n species, unimolecular reactions i ⇌ j for all pairs, μ°_i = −s_i, total 1. Equilibrium: Nᵀμ = 0 forces μ equal across species, so x*_i = e^{s_i}/Σ e^{s_j}: the attention weights. Σ_i x*_i v_i is attention's output.
- **Entropic optimal transport.** Species x_ik, exchange reactions x_ik + x_jl ⇌ x_il + x_jk (which conserve row and column sums), μ°_ik = C_ik/ε. Nᵀμ = 0 forces μ_ik = α_i + β_k, so x*_ik = e^{α_i} e^{β_k} e^{−C_ik/ε} with the marginals fixed: the Sinkhorn plan.

What Rx adds beyond these equilibria: the **finite-time kinetics** (the trajectory, chosen by catalysts), **higher-order complexes**, **several overlapping conserved totals**, and, when driven (below), **non-equilibrium steady states**.

**P4. Driven regime.** With a time-varying h, exchange with reservoirs, feeds, or fuel-coupled reactions, the network is open. Then it can hold non-equilibrium steady states (NESS) with net cycle currents, several stable states under the same input (autocatalysis, e.g. A + X ⇌ 2X, the Schlögl form), sustained oscillation (Brusselator form), ultrasensitive switches (zero-order and titration), and kinetic proofreading. σ in (8) measures how hard it is driven. **Catalysis does shift NESS** (only equilibria are catalyst-invariant); so in the driven regime catalysis is a full computational input, while the undriven rest state stays catalyst-invariant.

**P5. Boundedness for all parameters and inputs.** If every reaction conserves a positive mass vector m (mᵀN = 0, m > 0; enforced by projecting product coefficients), then M = mᵀx obeys dM/dt = D(mᵀf − M) plus bounded reservoir exchange, so M stays bounded, and with positivity each x_i ≤ M/m_i. No learned parameter can make the state blow up.

### 0.4 Cost

Per step: (2), (5), (7) are O(R·m) gathers, exps and scatters; (3) is O(G·n·d); (4) is O(nnz(U) + nnz(C)). Memory O(S + R) for the state and fluxes, plus O(R·m) for the sparse stoichiometry. A step is linear in the number of reactions; R = 10⁵ reactions with m = 4 is about 3 MFLOP per step at batch 1. K steps per tick are sequential. Training by backpropagation through time stores x per tick and recomputes the substeps (checkpointing).

### 0.5 What it computes that attention or a recurrent update does not (by construction)

A recurrent network can approximate any of these; Rx has them **for every parameter value**, as structure.

1. **Depletion and regeneration with exact budgets.** A stimulus that feeds a reaction from a finite pool p (regenerated at rate g) has a response proportional to p. Repeating the same stimulus k times at interval τ gives p_{k+1} = p_k(1 − φ) + (p₀ − p_k(1 − φ))(1 − e^{−gτ}): habituation and recovery, with the total fixed by a conserved moiety. Attention over a window of ten identical tokens gives the tenth the same weight as the first unless position is encoded; a gated RNN can learn decay but nothing makes the budget exact.
2. **Route and destination separated.** Example: a "laugh" token binds a catalytic site that speeds the route A → B → C. It changes how quickly the state gets to C and whether it passes through B, but (undriven) C's level at rest is fixed by potentials. A gate in a recurrent update changes both, unless specially constructed.
3. **Coincidence by mass action.** e^{a⁺_r} = ∏ x_i^{y_i}: a reaction fires only when all its reactants are present (a multiplicative AND in concentration, a sum in log space), and fires less as they deplete.
4. **Several coupled allocations at once.** One relaxation moves a joint allocation under several totals (the OT example), and at finite time sits between the current allocation and the equilibrium along a route set by catalysts.
5. **Driven multistability and rhythm with a thermodynamic meter.** Under fuel, cycles carry current and σ > 0; switching off the drive returns the network to its unique catalyst-invariant rest.

### 0.6 Training

- **Gradients:** ordinary backpropagation through (1)–(7). ∂J_r/∂μ is κ_r(e^{a⁺}Y⁻_r − e^{a⁻}Y⁺_r); log-domain evaluation keeps it finite. The limiter's min is differentiated by subgradient (active only near depletion).
- **One-step parameter sensitivity is local:** ∂x′/∂ ln κ_r = ξ_r ν_r exactly for one step (with the limiter inactive). This gives the cheap online rule in §5.
- **Stoichiometry (discrete support):** dynamic sparse training. Coefficients are continuous (2·sigmoid); support is periodically rewired: reactions with low lifetime |J| are pruned and re-seeded with random complexes (or by Gumbel-softmax over reactant choices). Mass balance is restored by projecting product coefficients.
- **Rates and potentials:** log-parameterised; ρ clipped to [ρ_min, ρ_max] so the fastest reaction stays below 1/(2Δt) per unit propensity.
- **No special estimator is needed.**

### 0.7 Failure modes

- **Stiffness.** Rates spanning many orders make explicit steps unstable; the limiter prevents negativity but can stall reactions (silent bias). Repairs: rate caps, substeps, a semi-implicit (Patankar-type) step.
- **Exp overflow and dead gradients.** High stoichiometry or large μ explode e^{a}; depleted species have ln x → −∞. Repairs: molecularity ≤ 2, μ clipping, floors.
- **Relaxation forgets.** An undriven network relaxes to a point fixed by potentials, so memory exists only in slow species or under drive.
- **Dead reactions and dead catalysts.** κ ≈ 0 never recovers by gradient. Repair: rewiring.
- **Identifiability.** Species can be permuted; potentials can be shifted along conserved moieties (μ° → μ° + Lᵀc changes no affinity); a reaction can be split into two with an intermediate. Every claim about the learned network is up to these.
- **Unreadable networks.** A learned network of 10⁵ reactions need not be interpretable; flux-mode analysis (§2) is the tool, with no guarantee.

---

## §1. The state: two vessels with one chemistry

### 1.1 What the state is

The internal state is the concentration vector of an open, driven reaction network split into **two vessels** separated by a **membrane**, updated by Rx at a 15 Hz tick with K = 4 substeps (Δt ≈ 16.7 ms).

- **The self vessel V_s** is the agent. Its soma drives the avatar's face, voice and timing.
- **The other vessel V_o** has **the same chemistry** (the same stoichiometry, potentials, rates and catalytic sites for every shared block). Its soma is clamped to what the partner shows, mapped into the agent's own body coordinates. It is "my chemistry, if my face and voice did what his do".
- **The membrane** carries T transport reactions X^o ⇌ X^s for selected species. Transport is a reaction, so its permeability is a catalysis (route and speed), and its equilibrium is set by the potentials of the two forms, which differ by a learned self/other offset (a gain asymmetry).

### 1.2 Blocks and sizes

| Block | V_s species | V_o species | Role (form innate, content learned) |
|---|---|---|---|
| P, receptor | 512 | 512 (shared) | species exchanged with observation and proprioception reservoirs; take the feed of sound and words |
| M, soma | 512 | 512 (shared) | expressive and motor species: face controls, prosody, gaze/head, timing species, as push-pull pairs plus hidden soma species |
| I, interior | 1,536 | 1,536 (shared) | no assigned role; rates spread from tens of ms to days, so it holds both fast reactions and slow "mood" species |
| E, enzymes | 256 | 256 (shared) | catalyst species: produced and degraded by reactions, they set the rates of reaction groups (the network controls its own kinetics) |
| H, needs | 512 | 176 | conserved need pools (§4). In V_s: bond per person slot (8 persons × 16 facets × 3 species = 384), three other needs (3 × 16 facets × 2 = 96), an energy currency pair (32). In V_o: one generic person slot (his apparent needs) |
| **total** | **3,328** | **2,992** | **6,320 species** |

- **Reactions:** R = 98,304 per vessel (shared for the common blocks), molecularity ≤ 2 per side, coefficients in (0, 2], mass-balanced; plus innate need reactions (§4); T = 1,024 membrane reactions.
- **Catalytic sites:** G = 1,024, d = 64, up to n = 16 context tokens per vessel.
- **Derived features at every tick:** fluxes J (2 × 98,304), the entropy production σ, membrane fluxes. These are not extra state, but readouts and analyses may use them.

### 1.3 Ports: how the world enters

Rx has three input ports, and the design gives each a meaning.

1. **Exchange (chemostat) port: observation and proprioception.** For a receptor or soma species i bound to an observed channel o_i (normalised, signed), the reaction X_i ⇌ reservoir has flux κ^ex_i (e^{μ_i} − e^{μ°_i + o_i}). This pulls ln x_i toward the observed value. **The exchange rate κ^ex is itself catalysed**, by context tokens and by enzyme species: attending to a channel speeds its uptake but does not change what it reads. Missing channels have κ^ex = 0 (the species then runs free: prediction).
   - V_s: own executed face controls (the engine's read-back), own prosody (from the TTS output), own speaking state.
   - V_o: the partner's face, mapped into own face-control coordinates (§3), his prosody in own prosody coordinates, his voice activity.
2. **Feed port (CSTR inflow): what enters.** A learned, nonnegative transduction maps sound (Mimi latents) and words (token embeddings) into a feed composition f_t, with dilution D. Words and sounds therefore add matter, and can shift the steady state.
3. **Catalytic port: tokens Z.** Up to 16 tokens per vessel: the last words heard and said (embeddings), and the snippets retrieved for Claude. They bind catalytic sites, (3)–(4), and change routes and speeds.

### 1.4 One tick

1. Sensors: features at 15 Hz. His features are normalised by his per-person baseline T_j (§3); his voice frames are masked while the agent speaks, plus 300 ms.
2. Rx on V_o (K substeps) with its exchange port clamped to him; Rx on V_s (K substeps) with proprioception and the membrane coupling (the membrane reactions are included in both vessels' substeps, integrated jointly).
3. Innate need reactions inside the same substeps (§4).
4. Readouts from V_s soma: face controls, prosody targets, timing hazards (§6).
5. The online learning step (§5).

### 1.5 What is innate, what is learned, from what

**Innate** (only forms, physical limits and reflexes):
- the operation's form (mass action, shared κ for both directions, the free energy);
- the two-vessel layout, the membrane, block sizes;
- the need pools' forms: which species, leak rates, set-point ratios, titration thresholds, facet counts, person slots (§4);
- the satiety-display pattern d* (§4);
- the presence sensor, the own-voice mask, per-person normalisation;
- reflexes and physical limits of face and voice (§6).

**Learned on Seamless Interaction (all of it, prediction only):** stoichiometry and support, potentials μ°, rates ρ, catalytic sites, enzyme incidences, membrane permeabilities and self/other offsets, exchange rates, feed transductions, readouts, the couplings of need pools to the rest of the network (to the extent Seamless identifies them).

**Learned by living:** person-specific and global rate offsets online; potentials, stoichiometry and readouts nightly (§5).

---

## §2. Emotion as regions and trajectories of the reactor

No emotion variable exists. The claim is that affect appears as **where the driven reactor settles, which cycles carry its flux, and how it moves between them**.

### 2.1 What the regions are

- **Steady-state regions.** Under a given drive (needs, partner input, words), V_s has one or several NESS. Autocatalytic loops give several stable states under the same input, so the same smile from him can leave the agent in different states depending on history (hysteresis: a mood).
- **Flux modes.** Every steady flux vector of a reaction network decomposes into elementary flux modes: minimal cycles and pathways. Which modes carry the flux, and in what mixture, is a **kind** of state, not only a location. Two states can sit at similar concentrations and run different cycles (the same face, different inner process).
- **Slow manifolds.** Interior species with slow rates (minutes to days) change little within a conversation; they set which NESS are available. They are temperament and mood.
- **Thermodynamic coordinates** (properties of any state, never variables in the design):
  - the free energy held in the need pools above their satiation regions, G_H(x), and its rate −dG_H/dt (the sign of need change: valence-like, as in Tschantz et al. 2022 and Atzil and Gendron 2017);
  - the entropy production σ (how hard the reactor is being driven: arousal-like);
  - the membrane flux (how much of him is crossing into the agent: contagion).

### 2.2 How the regions are found (no labels)

1. **Fixed-point search** (the Sussillo, Maheswaranathan, Smith–Linderman–Sussillo toolkit in the notes): freeze drives at values sampled from lived and Seamless data; minimise ‖F(u; drive)‖² over log-concentrations u; cluster the fixed points; linearise to read time constants and slow directions.
2. **Flux-mode discovery:** nonnegative matrix factorisation of the steady-projected flux vectors J_t over all lived and held-out Seamless ticks. Its factors are the recurrent cycle mixtures.
3. **Trajectory classes:** sequences of (NESS, flux mode) visits, clustered by a hidden semi-Markov segmentation.

### 2.3 How they are shown to be affective

- **Need dependence.** A region's occupancy depends on the need pools beyond a shuffled-pool null.
- **Prediction of both bodies.** Regions predict later behaviour of both people (his laughs, gaze aversion, pauses) on held-out Seamless sessions beyond the surface features at entry.
- **External probes, evaluation only.** Correlation with Seamless's released per-frame valence and arousal values, and with human ratings of the avatar. These are classifier-derived values and are used only after training, never inside it.
- **Steering.** Shift μ° along a region's slow direction, or catalyse a flux mode. Measure the change in face, voice, timing and Claude's draft selection (§6). Human raters judge the change.
- **Hysteresis.** Replay identical input after two different histories; affective regions should differ where the autocatalytic structure says they will.

---

## §3. Reading the partner through the agent's own body

**Mechanism: analysis by synthesis as conditional relaxation.** V_o is a copy of the agent's own chemistry. His face and voice, mapped into the agent's own body coordinates, are clamped onto V_o's soma through the exchange port. The rest of V_o (receptors, interior, enzymes) then relaxes under the agent's own reactions. That configuration **is** the read: "what my chemistry does when my body does what his does". Nothing classifies him. A Lagrangian reading: with the soma clamped, the undriven part of V_o relaxes toward the minimiser of the agent's own free energy G conditional on the clamped species. That is inference by the agent's own model (Kilner, Friston and Frith 2007: no separate inverse model).

**His face in own coordinates.** The agent's face readout B_f maps soma to face (§6). His face code e^p (Imitator 137-d on Seamless; live, the same code family from the engine's reader) is normalised by T_j and mapped to soma potentials through **the same readout**, o^o = B_f⁺ ẽ^p (pseudo-inverse restricted to the soma). One matrix serves both directions. When the engine gets its own inverse face model (S4), that model replaces B_f⁺ here.

**His voice in own prosody coordinates.** F0 in semitones relative to his long-run median, his energy and rate relative to his baseline, entered through the same prosody species the agent's own voice uses.

**Per-person baseline (carried constraint).** Every partner channel is normalised by T_j: his median and MAD per channel over all his past sessions, consolidated nightly, with the population prior for his first 30 minutes. (Chemically this is robust perfect adaptation, as in receptor methylation; here it is kept as the explicit statistic the carried constraint names.)

**Contagion as transport.** Membrane reactions X^o ⇌ X^s move part of his simulated state into the agent's own vessel. Their permeability is catalysed by context (words, relationship enzymes, the agent's own state), so contagion strength is set by context and relationship and can differ by channel. Copying is not prevented (operator decision): if transport carries soma species, mirroring emerges. Transport is bidirectional, so the agent's own state also colours how it reads him (projection).

**Self and other kept apart.** The two forms of a transported species have different potentials (a learned offset), so at equilibrium they are not equal: a gain asymmetry in a shared mechanism (Gallese 2014).

**His person-specific chemistry.** V_o carries per-person fast rate offsets δρ^{(j),o} (§5). Over months the agent's model of him becomes **its own chemistry with his kinetics**, not a separate model.

**What is not read through the body.** His words enter both vessels as catalysts and feed. They are not passed through the agent's body. His gaze is part of the face and head channels, so it is.

**A testable consequence (Rychlowska 2014).** Replacing V_o's interior with a direct linear read of the clamped soma should erase distinctions that depend on the time course of a smile (genuine versus polite), because those distinctions live in the interior's kinetic response, not in the soma snapshot.

---

## §4. Needs as structure inside the reactor

### 4.1 The form of every need: a leaking pool refilled by a catalysed reaction

A need n is a **conserved moiety** spread over facets c (and, for bond, person slots j):
- a deficit form q_{nc} and a sated form b_{nc}, with q + b = T_{nc} (conserved);
- **leak** b_{nc} + F → q_{nc} + W, with fuel F and waste W held by reservoirs: in effect irreversible, first order, rate λ_{nc} (innate; facet time constants spread log-uniformly);
- **intake** q_{nc} ⇌ b_{nc}, **with no uncatalysed rate**; its catalyst is the need's satisfier. Its equilibrium ratio b/q = K^sat_{nc} = exp(μ°_q − μ°_b) is innate: the set point;
- **titration**: a titrant of total θ_{nc} binds q stoichiometrically (the tight-binding limit), so the free deficit is
q^free_{nc} = (q_{nc} − θ_{nc})₊,
with θ_{nc} innate, a little above the equilibrium deficit q^eq = T/(1 + K^sat).

**How a need acts on everything else**, only through q^free:
- **allosterically:** q^free shifts the potentials of soma and interior species, h_k += Σ_c W^H_{kc} ln(1 + q^free_{nc}/K_H). This is the thermodynamic linkage of ligand binding: it changes where those species settle;
- **catalytically:** q^free species are catalysts in the enzyme incidence C, so a deficit speeds the routes that take up matching signals (need-conditioned salience: hunger makes food cues fast).

W^H and the catalytic incidences are learned (§5). The forms are innate.

**The needs.**
- **Bond:** person slots j = 1…8, 16 facets each, leaks from 2 minutes to 5 days. The plateau of the slowest facet matches the roughly 5-day plateau of the need in Liu…Dulac 2025.
- **Energy (body budget):** a currency pair E ⇌ E′. Speaking and large expressions are coupled reactions that consume E. Regeneration is catalysed by low soma activity. Because consumption is mass action in E, a depleted budget slows exactly the expensive reactions: fatigue as chemistry, not a rule.
- **Safety:** threat inputs (the startle reflex, large prediction errors) convert the sated form to the deficit form; predictable, calm input catalyses recovery.
- **Novelty:** the pool leaks toward deficit with time (boredom); intake is catalysed by prediction-error flux from V_o (surprise satisfies it, satiably).

### 4.2 The bond need in detail

**The catalyst.** Intake for person j and facet c is catalysed by the affiliative catalyst α_t:
κ^in_{jc}(t) = k_c · α_t · 1[j = j*(t)],
α_t = π_t · softplus(⟨d*, m̂^o_{t+τ}⟩ − θ_α), restricted to the facet's channels,
- π_t: the presence gate (carried, as in IS-9: a face with confidence ≥ 0.5 and landmark motion above the noise floor in the last 2 s, or his voice activity in the last 5 s, with the agent's own voice frames masked, plus 300 ms);
- j*(t): the present person (face and voice recognition, a sensor);
- d*: the innate **satiety display** in the agent's own soma coordinates (lip-corner raise, cheek raise, softened voice, relaxed gaze), the same pattern the agent's own satiety reflex produces (§6);
- m̂^o_{t+τ}: V_o's own prediction of its soma a moment ahead (τ ≈ 0.5 s).

**α is a channel current, not a pool.** When π_t = 0 it is exactly 0, so intake is exactly 0.

"Affiliative" therefore means: **he shows, in my body's coordinates, what my body shows when my bond need is being fed**, or my chemistry predicts he is about to. Because V_o learns by prediction (§5), his idiosyncratic affiliative signals become fast routes to that prediction. His particular laugh or tone comes to catalyse bond intake: **his affiliative signals are learned from by living**, without any objective on them.

**The satiety reflex (innate).** In V_s, the intake flux Φ^in = Σ_c κ^in_c (q_c − b_c/K^sat_c) shifts the soma potentials along d*: h_M += g_s · Φ^in · d*. In steady state Φ^in equals the leak λb, so a sated agent shows a small, content display whose size is set by its leak, not by him.

### 4.3 The carried constraints, shown

**(i) Satiation is a region, and the pull is exactly zero in it.** Define Σ_bond = {x : q_{j*c} ≤ θ_{j*c} for all c}. Inside Σ_bond, q^free = 0, so the allosteric shift ln(1 + 0) = 0 and the catalytic contribution is 0, exactly. The need has no effect on any reaction, readout or selection. The zero is exact in the titration limit chosen as the innate form; a finite binding constant would leave a residual of its size.

**(ii) The partner cannot push the agent past its set point (catalyst invariance, P2, applied to intake).** Intake has net flux κ^in (q − b/K^sat). That is positive only while b < K^sat q, so b ≤ b^eq = T K^sat/(1 + K^sat) is invariant for **every** value of α. His expressions enter only κ^in. They change **how fast** the agent reaches b^eq, never **where** b^eq is. Under leak λ the steady deficit is
q_ss = T (λ + kα/K^sat)/(λ + kα + kα/K^sat) → q^eq as kα → ∞.
So the agent enters Σ_bond iff kα exceeds λ(T − θ)/(θ − (T − θ)/K^sat). For T = 1, K^sat = 4 and θ = 1.1 q^eq, that is about 31 times the leak rate. Below it, lukewarm warmth leaves a residual deficit (expressible: "not enough"). Above it, more warmth does nothing.

**(iii) Rate identity.** d/dt Σ_c b_c = intake − leak. Since 0 ≤ b ≤ T, the long-run average intake equals the long-run average leak exactly. Relieving intake can never exceed the leak in the long run.

**(iv) Bond intake only while present.** α = 0 when π = 0, and intake has no uncatalysed rate. Imagining him (V_o free-running when he is absent) produces no α, because α is gated by π, not by V_o.

**(v) Own-voice echo masked.** His voice channels into V_o, the voice term of π, and therefore α, are masked while the agent speaks, plus 300 ms.

**(vi) Per-person baseline.** T_j normalisation before the exchange port (§3); bond pools are per person slot.

**(vii) Nothing learned targets his expressions** (Principle 6; L25 as narrowed). The only losses anywhere (§5, §7) are prediction likelihoods of both bodies' next signals, own prosody, turn activity and own next utterance. Prediction of him is knowing, which L25 permits. No loss, weight or sample weighting uses intake, q, b, α, G_H or any function of his expressions as a value. d* is innate. There is no value function and no policy optimiser in the design, so nothing can learn to elicit his smiles. The deficit biases behaviour only through q^free, which vanishes in Σ_bond.

**(viii) The closed loop cannot run away.** The loop is: agent warmth → his smile → α → intake → satiety display → his smile. Its gain into the bond pool ends at b^eq by (ii), and the deficit's push on behaviour ends at Σ_bond by (i). Any residual display is proportional to the leak.

**(ix) The available pull is bounded by the present deficit.** The free energy that can drive bond-coupled behaviour is G_H(x) − min over Σ_bond of G_H, which is nonincreasing under intake and raised only by the innate leak. No sequence of his expressions increases it. This is the chemical counterpart of the Keramati–Gutkin and Laurençon bound ("no policy earns more than the current drive").

**Stated limit (carried).** A replay, a television, a video call or a third party's warmth can feed the bond need: π has no contingency test. A biased estimator of affiliation (saccharin, in Keramati and Gutkin's eq. 10) can change only the **speed** of satiation, never its ceiling, by (ii). An open option, **contingency proofreading**, is left unbuilt: α would be produced through a chain of n intermediates with discard reactions, one step catalysed by the agent's own recent act. Sustained affiliation contingent on the agent would pass; flickers and non-contingent sources would be attenuated exponentially in n.

---

## §5. Learning by living, built into the core

### 5.1 What changes, when

| What | Symbol | When | Signal |
|---|---|---|---|
| global rate offsets | δρ ∈ ℝ^R (per vessel) | online, every tick | prediction error, local rule below |
| person-specific rate offsets ("the relationship as kinetics") | δρ^{(j)}, δρ^{(j),o} | online while j is present | the same |
| enzyme species levels | x_E | continuously, by the reactor's own dynamics | none (state) |
| per-person baselines T_j | | online accumulation, nightly consolidation | his feature statistics |
| potentials μ°, stoichiometry, catalytic sites, membrane offsets, transductions, readouts, need couplings W^H | Θ_slow | nightly replay | prediction loss on replayed days plus a Seamless anchor |
| innate forms (§1.5) | | never | |

### 5.2 The online rule: a three-factor local update on rates

The one-step sensitivity ∂x′/∂ ln κ_r = ξ_r ν_r (§0.6) gives, with an eligibility trace,
ε_r(t) = γ_e ε_r(t−1) + ξ_r(t),
δρ_r ← δρ_r − η · clip( ε_r(t) · ⟨ν_r, g_t⟩ ),
- g_t = ∇_x L_t: the gradient of this tick's prediction loss (the next frame of his face and voice through V_o's soma; the next own proprioception through V_s's soma; next voice activity) with respect to the concentrations;
- the trace approximates ∂x_t/∂x_τ by γ_e^{t−τ} I.

In words: **a reaction is catalysed more if its recent flux moved the state in the direction that would have reduced prediction error.** The cost is O(R·m) per tick, the same as a forward step. Updates are normalised per tick (LaCT-style) and clipped.

### 5.3 Consolidation as communicating vessels (Benna–Fusi)

Each fast offset is the first beaker of a chain of L = 6 beakers with geometrically growing volumes (Benna and Fusi 2016), so the chain is itself a small diffusion network:
C_k du_k/dt = g_{k−1}(u_{k−1} − u_k) − g_k(u_k − u_{k+1}), with u₁ = δρ,
- time constants from about 10 minutes (beaker 1) to about 30 days (beaker 6);
- beaker 6 drains into the nightly-consolidated ρ.

Memory decays like t^{−1/2} for a constant plasticity rate. The agent neither freezes nor forgets abruptly.

### 5.4 Nightly replay

1. **Replay set:**
   - today's stored feature streams (both bodies, features only: Principle 7);
   - a reservoir sample over all earlier lived days with mixing r_n (Shin et al. 2017; r_n = 1/n approximates joint training on everything lived);
   - a Seamless anchor sample (keeps the chemistry human-general).
2. **Train Θ_slow** by backpropagation through time on the same prediction losses, with an EWC-type anchor whose accumulated Fisher decays (Kirkpatrick 2017, with the decay the notes call for).
3. **Bounded movement of the landscape:** ‖Δμ°‖_∞ ≤ 0.05 per night (in units of RT). Where the agent rests moves slowly by construction.
4. **Rewiring:** reactions and catalytic sites with low lifetime flux are pruned and re-seeded (continual backprop in chemical form; Dohare 2024), to keep plasticity.
5. Consolidate T_j and the person slots.

**Where it runs:** on the Mac by default. Or, since Principle 7 lets the operator upload his own recordings, as a cloud job (about $1 per night by the §7 rates). Which one is open (§8).

### 5.5 Stability against forgetting over weeks to months

1. **Thermodynamic separation (from P2).** Online learning changes only rates. Rates do not move the undriven equilibrium of either vessel. So **a day of living cannot change the agent's rest configuration**, its catalyst-invariant temperament. It changes how the agent responds while driven (the NESS, which depend on kinetics), which is what a relationship should change. Only nightly, bounded changes to μ° move the landscape.
2. **Power-law retention** of rate changes through the beaker chain.
3. **Replay mixing** over all lived days plus the Seamless anchor.
4. **Bounded state** for all parameters (P5): no state blow-up after months of updates.
5. **Plasticity maintenance** by rewiring.

**What learning by living converges to** (argument, not proof). With Robbins–Monro steps the two-timescale results (Borkar; Deb and Bhatnagar) would give convergence to a locally stable minimiser of the replayed prediction loss. With constant plasticity, which this design uses so it can track a changing partner, it gives a stationary regime in the Benna–Fusi sense: a recency-weighted fit with power-law memory. When the agent's acts shape its own data, the limit is only an internally chain-transitive set.

---

## §6. Outputs

### 6.1 Learned readouts from the V_s soma (log-concentrations m_t, plus soma fluxes)

**Face:** c_t = Π_box(B_f m_t + b_f), with rate limits.
- B_f is trained on Seamless to predict the person's own next face code (Imitator 137-d). A fixed bridge maps Imitator space to the avatar's ARKit-like controls.
- The bridge is open (§10). It is a borrowed coordinate until S4. Until D173 the avatar's readable range is a mouth smile, a stated body limit.

**Voice:** Kokoro prosody targets per utterance chunk: speed, pitch offset, pitch range, energy, and a blend between style vectors of the chosen voice.
- Trained to predict the person's own next-utterance prosody (F0 median and range in semitones, rate, RMS) on Seamless.

**Timing:** hazards for turn onset, backchannel, laugh and yield.
- Learned logits from timing species, added to MaAI VAP's outputs.
- Trained with the published VAP objective (future voice activity of both speakers, 2 s horizon) plus event likelihoods on Seamless.

### 6.2 Innate reflexes and limits

- **Startle and orienting:** a sudden loud onset or a large motion turns the head and widens the eyes within 150 ms. It bypasses the reactor and is fed back through proprioception, and it also converts safety-pool species.
- **The satiety display** (§4.2).
- **Blink and breathing rhythms.**
- **Lip sync** from the TTS phonemes.
- **Physical limits:** the box and rate limits of the face controls, and Kokoro's prosody ranges.

### 6.3 Coupling to Claude (no numbers or words about the state in its prompt)

1. **Draft selection by the state's own predicted utterance.**
   - A readout B_w maps V_s (soma and interior) to a predicted embedding ŵ_t of the agent's own next utterance. It is trained on Seamless transcripts by contrastive prediction of each person's next utterance (InfoNCE).
   - Live: Claude writes N = 3 drafts in parallel (forks with different snippet sets). The draft whose embedding is closest to ŵ_t is spoken.
   - The state chooses the words that fit it, by what a person in that state says next, not by any predicted effect on him.
2. **Snippets.** Past lived utterances (text only), retrieved with ŵ_t as the query, go into the forks' context. The state shapes what Claude remembers, not what Claude is told about the state.
3. **When Claude is asked:** by the turn hazards.
4. **Claude's words come back** as catalytic tokens and feed into both vessels. Reinterpretation acts first as catalysis (it speeds or reroutes recovery) and, through the feed, can shift the steady state while the words persist: regulation by the conceptual layer without a channel that carries numbers.

---

## §7. Training spec

### 7.1 Data

Seamless Interaction, all of it with face features (V00/V02 per seamless-interaction.md): 4,065 h, 64,739 interactions, 4,284 people. Per person and frame, at 15 Hz:
- Imitator 137-d;
- upper-body and head pose (about 60-d from SMPL-H);
- Mimi latents (512-d at 12.5 Hz, resampled), computed from the audio;
- F0 and energy;
- word-token embeddings (a small frozen text encoder, 384-d) at word onsets;
- utterance embeddings for B_w.

**Preparation:** Mimi and F0 over about 8,100 stream-hours, about 8–15 A100-h. Download and storage of the audio and feature subsets (not the 27 TB of video) is the real cost: about $30–80.

### 7.2 Model

| Part | Parameters |
|---|---|
| Reactor stoichiometry (98,304 × 4 indices and coefficients, shared by both vessels) | 0.8 M |
| Rates ρ, potentials μ°, enzyme incidence, catalytic sites (1,024 × 64 + W_q), membrane | 0.6 M |
| Innate need reactions | 0 learned (forms innate); W^H couplings 0.1 M |
| Transductions (feed, exchange maps, token projections): two small causal encoders, 4 layers, width 384, over the sensory features | 2 × 6 M |
| Readouts (face, prosody, timing, B_w) | 3 M |
| **Total** | **about 17 M**; the state is 6,320 species and about 197,000 reactions |

The richness sits in the reaction structure, not in the parameter count (brief.md asks for structure over parameters because lived data are scarce).

### 7.3 Losses (no emotion labels; nothing scores his expressions as a value)

1. Next-frame Gaussian negative log-likelihood of each person's face and pose, at +1 tick and +1 s: V_s soma for the "self" person, V_o soma for the other.
2. Prosody negative log-likelihood per utterance chunk.
3. The published VAP objective for both speakers.
4. Next-utterance InfoNCE for B_w.
5. Mimi-latent prediction, 4 frames ahead (cosine, stop-gradient target), for richness.
6. Light L1 on stoichiometric coefficients; a flux-sparsity term.

**Role symmetry:** each interaction is used twice, with the roles of self and other swapped. During training V_s is teacher-forced on its own person's past face (proprioception), and V_o on the other's.

**Need pools on Seamless:**
- They evolve under the innate forms, with α computed from V_o.
- Initial deficits per interaction are drawn from a prior (open: or inferred from the first 10 s).
- Their couplings W^H are learned only to the extent they help predict the person's own behaviour. Only the fast facets (minutes) can be identified from 2–10 minute interactions; slow facets are learned by living.

### 7.4 Optimisation and hardware

**Optimisation:**
- truncated backpropagation through time over 20 s windows, with state carried across windows within an interaction;
- batch 64 dyads; checkpointing per tick (x stored per tick, substeps recomputed);
- AdamW 3e-4 for dense parameters, separate rates for ρ and μ°;
- rewiring every 2,000 steps;
- 5 epochs.

**Kernel:** a fused Triton kernel for one Rx substep (gather, log-domain flux, limiter, scatter) and its backward. Without it, PyTorch scatter-add runs 3–5× slower.

**Throughput estimate:**
- about 0.4 GFLOP per substep per vessel at batch 64, mostly irregular memory access: about 1.5 TFLOP/s effective on an A100;
- with sequential-latency floor of about 0.45 s per batch, about 3–4 h per epoch;
- 5 epochs: **15–20 A100-h, about $27–36 per run** at $1.79/h (fused). Unfused: $80–180.

**Sweep:** 8 configurations (R, K, catalytic sites, two-vessel versus one-vessel ablation) at 2 epochs each, plus a full run: about 76 A100-h, **about $140**.

**Total with data preparation: under about $300.**

---

## §8. Inference spec (M1 Pro)

**Per tick (15 Hz, 66.7 ms budget), batch 1:**
- 2 vessels × 4 substeps × 98,304 reactions: about 0.8 M reaction evaluations, about 25 MFLOP plus gathers and scatters, with about 3 MB of parameters reused across substeps;
- the online rule: one more O(R·m) pass;
- the encoders: about 24 MFLOP.

**Estimates:**
- **Reactor:** 2–6 ms per tick with an MLX or Metal custom kernel, or multithreaded C. 10–20 ms in plain numpy.
- **Learning:** 1–3 ms.
- **Encoders:** under 1 ms.
- **Draft embedding:** 3 × about 20 ms per turn, off the tick.
- **Total:** about 5–25 ms per tick.

**Memory:**
- parameters about 70 MB fp32;
- beaker chains 6 × (R + 8R) × 2 vessels × 4 B, about 42 MB;
- traces, buffers, the snippet store and the small text encoder (about 30 M parameters, 120 MB);
- **total under 0.5 GB**, against the 3 GB allowance.

**Must be measured:**
- per-tick latency and jitter of the fused substep on the M1 at batch 1;
- fp16 versus fp32 stiffness at batch 1;
- the nightly consolidation's wall time on the Mac for one lived day (or its cloud cost);
- whether K = 4 substeps is enough at the learned rates;
- the total stack memory with the reactor included.

---

## §9. Evaluation (as information for after the choice; not for selection)

### 9.1 Published floors

- **Full-Duplex-Bench**, through its published harness on audio: pause handling, backchannel, smooth turn-taking, user interruption.
- **The VAP evaluation protocol as published:** zero-shot Shift/Hold, shift prediction, backchannel prediction, Short/Long, weighted F1 then balanced accuracy. Compare the reactor-conditioned VAP with MaAI alone.
- **Listener response:** backchannel timing F1; the GLARE protocol on Seamless.

### 9.2 Continual learning on Seamless sessions in sequence

Pairs recur up to 12 sessions; time is compressed, with consolidation nights between sessions, and the reports say so.
- The agent "lives" as one participant: V_s is teacher-forced on that person, with online learning on.
- The **GEM score matrix** R_{i,j} = held-out prediction score on session j after living through session i, giving ACC, BWT and FWT. The frozen Seamless-pretrained reactor is the FWT baseline.
- **CLEAR's next-session score** as the headline lived number.
- **De Lange's continual evaluation** at tick-window granularity (min-ACC, WC-ACC, WF, WP), to expose stability gaps at each partner change.
- **Several session orders.**
- **Planted probes:** swap the partner mid-sequence; splice in another pair's session; reverse one person's prosody baseline.
- **Design-specific measures:**
  - person-specific divergence of δρ^{(j)} and its held-out gain on that person (relationship specificity) against BWT on others;
  - **whether the undriven rest state stays fixed across days** (P2's prediction) while driven responses change.

### 9.3 Other measurements

- **M6 (v3):** V_s log-concentrations (or their top principal components) in the n_t slot, with its arms, controls and person-cluster statistics.
- **Need checks on recorded sessions:**
  - the bond pools' trajectories;
  - q^free = 0 inside Σ_bond;
  - α = 0 when absent;
  - the echo mask;
  - the rate identity over long replays.
- **State inspection:** fixed points, flux modes, hysteresis and steering (§2).
- **Ablations, predictions written before building** (Principle 5):
  1. Catalytic port removed (tokens only as feed): context-dependent variability of timing and listening face falls, while mean levels stay.
  2. V_o replaced by a direct linear read of his features: the genuine-versus-polite smile distinction falls, and mimicry latency changes.
  3. Membrane closed: contagion (his state moving the agent's soma) disappears; the read of him stays.
  4. Fast offsets frozen: relationship specificity in §9.2 disappears; ACC on new people is unchanged.
  5. Titration removed: a nonzero pull at satiation; the agent keeps leaning in after a warm hour.
  6. Fuel removed (closed reactor): multistability and hysteresis disappear; one NESS per input.

---

## §10. What it cannot express, and what is open

### 10.1 Cannot express

- **Signed quantities natively.** Concentrations are positive, so every signed channel needs a push-pull pair or a potential offset. This doubles some blocks.
- **Instant jumps.** Every change goes through finite rates. Startle is handled by an innate reflex outside the reactor.
- **Rich dynamics without drive.** Near a closed, detailed-balanced equilibrium, the linearisation is self-adjoint in the free-energy metric: no oscillation and no transient amplification. Rhythm, switching and moods exist only while the reactor is driven by fuel, needs or input.
- **Fast change of temperament.** By design, a day cannot move the rest configuration. A sudden, lasting change of the agent's resting disposition within one day (for instance after a single shocking event) cannot be expressed. It only shows as a driven response until nights move the potentials.
- **Aversive social surplus.** The bond pool caps at b^eq, so "too much attention is unpleasant" (Lee, Chen and Tye 2021) is not expressed. Adding a surplus pool would be a change of form.
- **Specific episodic recall inside the state.** Slow species hold gist, not episodes. Specific memories live only in the text snippet store outside the operation.
- **Word meaning.** Words enter as catalysts and feed through a learned embedding, not through the body. Meaning lives in Claude.
- **Contingency.** Replays and third parties can feed the bond need (unless the proofreading option is built).
- **The avatar's readable range** limits what proprioception can report back: a mouth smile, until D173.

### 10.2 Open parts

1. **Learning stoichiometry at 98,304 reactions by gradient and rewiring.** Whether it finds a useful sparse network, or collapses into a few dominant reactions, is unknown.
2. **Numerics.** Stiffness, the limiter's bias, and long backpropagation through time through mass-action exponentials. A semi-implicit step may be needed, at the cost of a sparse linear solve.
3. **Whether Seamless's 2–10 minute interactions teach anything about the slow pools and slow interior species.** The design assumes those are learned by living.
4. **The initial need state per Seamless interaction:** a prior or an inferred latent.
5. **The Imitator-to-avatar bridge.** It is borrowed coordinates until S4.
6. **Whether one shared chemistry for self and other is right when the agent is not human.** Its body (avatar, Kokoro) differs from the people it was trained on.
7. **The online rule's diagonal eligibility approximation.** It may be too crude for multi-second credit.
8. **Interpretability.** Whether flux modes come out as stable, few and meaningful.
9. **Where nightly consolidation runs** (Mac or cloud), and its cost.
10. **Contingency proofreading** (§4.3): specified in form, not designed.
11. **Fused kernels** for the GPU (Triton) and the M1 (MLX or Metal): needed for the stated cost and latency, not yet written.
