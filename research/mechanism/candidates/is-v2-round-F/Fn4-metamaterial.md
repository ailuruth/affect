# Fn4: The Folded Body. An internal state built on the Crease Step (mechanical metamaterials and origami)

*IS-v2 round F, new-primitive designer, field: mechanical metamaterials and origami (multistable unit cells, sequential snapping, counting in mechanical lattices, flat-folding layer order, topological floppy modes, transformable lattices, directed aging and physical learning). Written 2026-12-01. Follows round-F/00-brief.md; round-E/00-brief.md items 2–3 (binding: the §7(a) convention, the fixed prompt note section, fixed generation settings, the round-C and round-D shared findings); problem-internal-state-v2.md (all decisions); problem-internal-state.md; brief.md Principles; constraints.md as annotated; round-A/00-designer-brief.md (ten items, Addendum 2) and 00-primitive-addendum.md (§0 first); round-B/00-brief.md §3 item 3 (converged repairs); report 24 §7 (a)–(k) as switches (§10.3).*

*Citations. Repository notes are named by file (research/mechanism/notes/). Works from the metamaterials literature are cited from memory and marked [mem]; none has a note here and each must be checked before it is relied on. "Scratch check" marks a small numpy computation run in this session outside the repository (not committed); the numbers are given so a critic can rerun them.*

---

## 0. The operation: the Crease Step

### 0.1 The picture it comes from

A sheet of paper with a crease has two resting shapes, flat and folded, with a hump of bending energy between them. Push gently and it bends back; push past a threshold and it **snaps** to the other shape and stays there with no further effort. Mechanical metamaterials build lattices of such multistable cells (bistable beams, Kresling cylinders, Miura and waterbomb vertices) and find four things that are useful as computation:

1. **Snapping is a barrier crossing with a closed form.** The shape of a bistable cell under a load F is the minimum of a tilted double well. The barrier to the other state shrinks as F grows and vanishes at a critical load F_c, where the cell must snap (a saddle-node). Below F_c, with any noise at all, it snaps at a rate that falls exponentially with the barrier (Kramers). So how long a fold holds is set **exponentially** by one number: seconds and years come from the same cell with barriers a few units apart.
2. **Coupled cells snap in programmed sequences.** If each cell's load depends on its neighbours' states, a single pushed cell can trigger a chain of snaps (a transition wave, a domain wall that travels and stops at a pinning site). With non-reciprocal coupling and two kinds of cell, a lattice under a repeated push advances by exactly a fixed number of cells per push: it **counts** (sequential snapping and mechanical counting in interacting hysterons: Bense and van Hecke 2021; Kwakernaak and van Hecke 2023; Keim, Paulsen, Zeravcic, Sastry, Nagel 2019 on memory formation in matter [mem]). The count does not decay and does not depend on how hard each push was, inside a band.
3. **Folds stack, and a stack opens only from the top.** In flat-folded origami, a later fold lies on top of the earlier folds it overlaps. An earlier crease cannot open while a later, overlapping one holds it down (the layer-ordering constraints of flat foldability: Bern and Hayes 1996 [mem]). Folds that do not overlap are independent. A folded body therefore stores **an order**, and gives its history back only in reverse order, and only where the pieces overlap.
4. **Soft directions can be topological and switchable.** In a Maxwell lattice (as many constraints as degrees of freedom) the zero-energy ("floppy") deformation is localised at one edge, and which edge is a topological property of the lattice geometry (Kane and Lubensky 2014 [mem]). A deformation entering at the soft edge passes through the lattice as a lever of gain ρ per cell; the opposite direction has gain 1/ρ. A soft twist of the lattice can carry it through ρ = 1 and **flip** which side is soft (transformable topological metamaterials: Rocklin, Zhou, Sun, Mao 2017 [mem]).

And one thing about learning: lattices **learn by being driven**. Under repeated imposed strain, bonds that carry stress age and soften, so the material comes to produce the trained response ("directed aging": Pashine, Hexner, Liu, Nagel 2019 [mem]); and a local contrastive rule between a free and a lightly clamped state trains a physical network without backpropagation ("coupled learning": Stern, Hexner, Rocks, Liu 2021 [mem]; equivalent in the small-nudge limit to equilibrium propagation, Scellier and Bengio 2017 [mem]).

The operation below makes these four things one differentiable layer. Its distinctive outputs are not "a new hidden vector" but: **which cells are folded** (a pattern held without decay), **how close each is to snapping** (its barrier, a precursor), **which snapped this step** (events), **what content was folded in and what was released by unfolding**, and **which way the lattice is soft**.

### 0.2 Signature (one Crease Step, one tick Δt)

A Crease layer owns N creases grouped into S sheets. A sheet has D layers of W creases (layer 0 is the sheet's **outer edge**, where external loads enter; layer D−1 its **inner edge**). Each crease i has a key k_i ∈ ℝ^{d_k}.

| Quantity | Shape | Meaning |
|---|---|---|
| **inputs** | | |
| x_t | d_x | the current input (any vector: features, another layer's output) |
| v_t | S × d_v | the payload offered to each sheet this tick (what a fold made now would hold) |
| g_t^in | S × W | loads entering at each sheet's inner edge (from another layer or a controller) |
| **state** (carried) | | |
| q | N | fold occupancy: P(crease folded) in the training form; σ ∈ {0, 1}^N at inference |
| P | N × d_v | payloads held by the creases |
| Λ | N × k_c (sparse) | covering: Λ_ji > 0 means crease i lies on top of folded crease j (top-k_c coverers per crease) |
| **parameters** (learned; slow) | | |
| a_i > 0, b_i, k_i | N, N, N × d_k | barrier scale, bias (rest tilt), key |
| J | sparse N × N | coupling between creases (non-reciprocal; within a sheet, along layers and between adjacent layers) |
| A_{s,ℓ}, B_{s,ℓ} | W × W | inward and outward layer maps of sheet s (orthogonal) |
| h_s, κ_s, ρ⁰_s | W_h, 1, 1 | hinge readout setting sheet s's polarisation |
| W_x, ω, τ_o, π, ν, P_max | | load map, overlap threshold and width, pinning strength, attempt rate, load ceiling |
| T | 1 | temperature (annealed in training; fixed at deployment) |
| **outputs** | | |
| q′ (or σ′) | N | new fold pattern |
| u, d | N | fold flux and unfold flux this tick (snap events) |
| μ | N | margin: the barrier toward the other state, in units of T (nearness to snapping) |
| θ | N | the continuous shape of each crease inside its well (closed form) |
| R | S × d_v | payload **released** by unfolding this tick |
| e | S | energy dissipated by snaps this tick, per sheet |
| ρ | S | polarisation of each sheet (inward lever gain per layer) |

### 0.3 Equations

**(i) The unit cell.** Every crease has the tilted quartic double well (θ = −1 flat, θ = +1 folded):

  U_i(θ; F) = (a_i/4)(θ² − 1)² − F θ,  F_c,i = 2a_i / (3√3).

For |F| < F_c the three stationary points are, in closed form (the trigonometric solution of θ³ − θ − F/a = 0),

  θ_k = (2/√3) cos( (1/3) arccos(F/F_c) − 2πk/3 ),  k = 0, 1, 2,

sorted as θ_lo < θ_sd < θ_hi. The barriers are

  ΔE⁺(F) = U(θ_sd) − U(θ_lo)  (flat → folded),  ΔE⁻(F) = U(θ_sd) − U(θ_hi)  (folded → flat),

set to 0 beyond F_c (resp. below −F_c). Near the saddle-node ΔE⁺ ≈ c (F_c − F)^{3/2} with c ≈ 1.01 for a = 1.
*Scratch check:* the closed form matches a dense numerical scan of U to 10⁻¹¹ at F ∈ {0, 0.1, 0.2, 0.3}; ΔE⁺/(F_c − F)^{3/2} = 1.021, 1.014, 1.013 at F_c − F = 10⁻¹, 10⁻², 10⁻³.

**Gradients without root-finding** (envelope theorem; ∂U/∂F = −θ at a stationary point):

  ∂ΔE⁺/∂F = θ_lo − θ_sd < 0,  ∂ΔE⁻/∂F = θ_hi − θ_sd > 0,  ∂ΔE/∂a_i = [(θ_sd² − 1)² − (θ_min² − 1)²]/4.

*Scratch check:* ∂ΔE⁺/∂F by finite differences equals θ_lo − θ_sd to 10⁻¹¹ at F ∈ {−0.3, 0, 0.2, 0.35}.

**(ii) Loads.** The load on crease i at tick t has five parts:

  F_i = λ_i + b_i + Σ_j J_ij m_j + π Σ_{c ∈ cov(i)} Λ_ic + γ_i,

with m_j = 2q_j − 1 (or 2σ_j − 1) and:
- **External load, entering at the outer edge, transmitted inward as a lever.** At layer 0 of sheet s: λ⁰_s = P_max tanh( K_s W_x x_t / √d_k ), K_s the keys of the sheet's outer creases. At layer ℓ:

  λ^ℓ_s = P_max tanh( ρ_s^ℓ A_{s,ℓ} λ⁰_s  +  ρ_s^{−(D−1−ℓ)} B_{s,ℓ} g^in_s ).

  The first term is the zero mode of a polarised Maxwell chain entering at the outer edge (amplitude ratio ρ_s per layer); the second is the same chain driven from the inner edge, which by the same zero mode has ratio 1/ρ_s per layer. So **the inward gain across the sheet times the outward gain is exactly 1** (the lever identity of a floppy mode: what the chain lets in deep from outside, it lets out weakly from inside, and conversely). The tanh is the geometric limit of a real chain (and the band that keeps counting exact, §0.5).
- **Polarisation set by folds.** ρ_s = exp( κ_s ⟨h_s, m_{H(s)}⟩ + ρ⁰_s ), where H(s) is a small set of the sheet's own creases (its hinges, at layer ⌊D/2⌋). When hinge creases snap, ρ_s can cross 1 and the sheet's soft edge flips: a fold changes *which way the world gets in*.
- **Coupling** J: sparse, non-reciprocal (J_ij ≠ J_ji allowed), so snap order can be programmed and a sheet need not be a gradient system.
- **Pinning by covering** π Σ Λ_ic (> 0, toward folded): a crease that something lies on cannot open until its coverers open (iii, v).
- γ_i: loads written by the host mechanism (needs, reflexes; §4).

**(iii) Snapping as a rate (the differentiable treatment).** Each crease, at load F_i, crosses to the other well at the Kramers rate

  r_i⁺ = ν exp(−ΔE⁺_i(F_i)/T),  r_i⁻ = ν exp(−ΔE⁻_i(F_i)/T),

which equals ν (a sure snap within ~1/ν) beyond the critical load and falls exponentially inside the bistable band. Over a tick:

  u_i = (1 − q_i)(1 − e^{−r_i⁺Δt}),  d_i = q_i (1 − e^{−r_i⁻Δt}),  q_i′ = q_i + u_i − d_i.

That is a two-state master equation per crease with mean-field neighbours: smooth in every parameter, exact in the limit of independent creases, with exact gradients from (i). **At inference** the same rates are sampled: σ_i flips iff ξ_{i,t} < 1 − e^{−rΔt}, with ξ_{i,t} uniform draws that are **logged** (they are the randomness in her own acts that later identifies what he does because of her, §4.5). The continuous shape θ_i is the closed-form minimum of the well the crease is in, so a crease bends smoothly under load and jumps only when it snaps.

**(iv) Payload write and release.** A crease folding now takes in the sheet's offered payload; a crease unfolding gives its payload back:

  P_i′ = P_i + (u_i / max(q_i′, ε)) (v_{s(i),t} − P_i),  R_s = Σ_{i∈s} d_i P_i.

At inference: P_i ← v_t on a fold; R_s = Σ of the payloads of creases that opened this tick. Each crease also stores a pointer to the time it folded (for the host: a transcript span, §6.4).

**(v) Covering write and erase.** When crease i folds, it lies on every folded crease j of its sheet it overlaps:

  Λ_ji ← Λ_ji + u_i O_ij q_j,  O_ij = sigmoid( (⟨k_i, k_j⟩/√d_k − ω) / τ_o ),

kept as the top k_c coverers of j. When i unfolds, its covering is lifted from everything it covered: Λ_ji ← Λ_ji (1 − d_i/q_i); when j unfolds, its own row clears.

**(vi) Outputs.** Margin μ_i = ΔE^{toward other}_i / T; dissipated energy per sheet e_s = Σ_{i∈s} (u_i + d_i)·[U_i(θ_old-well) − U_i(θ_new-well)]₊; polarisation ρ_s; flux u, d; release R.

**(vii) Long gaps in one step.** With external loads off, each crease's rates are constant between internal snaps, so a gap of length g (night, days apart) is advanced exactly per crease by q′ = q_∞ + (q − q_∞) e^{−(r⁺ + r⁻) g}, q_∞ = r⁺/(r⁺ + r⁻), in a few log-spaced substeps to let coupled snaps resolve. Days cost the same as a tick.

### 0.4 Cost

Per tick, for N creases, S sheets of D × W, payload d_v, k_c coverers, nnz(J) couplings:
- load map O(S W d_k + d_x d_k); layer maps O(S D W²);
- barriers and rates O(N) (three cosines, a few products);
- coupling O(nnz(J)); covering O(N k_c); payloads O(N d_v).

Memory: N(2 + d_v + k_c) numbers of state. For the configuration of §1 (N ≈ 12k, d_v = 64, k_c = 8): about 0.9 M numbers of state, about 3–5 MFLOP per tick. Sequential in time (a nonlinear scan); parallel across creases and across a batch.

### 0.5 What it computes that attention or a recurrent update does not

Each with a concrete example; each runs inside one layer of fixed size.

**(a) Counting events, exactly, without decay and independent of their size.** A sheet whose creases alternate between a kind that folds while a pulse is on and a kind that folds when it goes off, with one-way coupling from each crease to the next, advances by exactly two creases per pulse and holds the count indefinitely.
*Scratch check:* chain of 10, a = 1, J = 0.45, odd bias −0.45, even bias +0.1, even pulse gain −0.55, T = 0.012, ν = 5. Langevin simulation (overdamped, noise): folded count after pulses 1–5 = 2, 4, 6, 8, 10. Mean-field master equation (iii): occupancy after pulses 1–4 = [1 1 0 …], [1 1 1 1 0 …], … exactly 2 per pulse. The count is exact for pulse sizes 0.6–1.0 (≥ 1.2 over-advances; ≤ 0.4 triggers a runaway wave), hence P_max saturates loads inside the band.
A leaky recurrent state sums *magnitude* and decays; to hold a count for a month at 30 Hz a gate must sit within 10⁻⁸ of 1, below fp16 and bf16 resolution. Attention can count only what is in its window, and learned parallel shortcuts to counting fail when counts leave the training range (liu-2022-transformers-shortcuts-automata.md: parity trained at one rate degrades as the count of 1s moves out of range; recurrent solutions stay exact).
*Example:* "the third time he has cut her off" is a fold that happens on the third event of a kind, whether the first two were large or small, and is still there next week.

**(b) Ordered release by overlap.** Content folded later on top of overlapping content must be released first. *Scratch check:* crease A folded, crease B folded later with overlap 1, π = 0.3, T = 0.012. A release load of −0.45 on A alone for 60 s leaves A folded (q_A = 0.983); the same load on both opens B at 0.13 s and A after it at 0.24 s.
Attention retrieves by similarity whatever the order of writing; a stack (neural stacks, Grefenstette et al. 2015 [mem]) is one total order. Here the order is a **partial order by content**: things that do not overlap are independent; things that do are last-in-first-out.
*Example:* a cold reply in the morning (fold A), then an argument about the same plans in the evening (fold B on top). Repair of the evening (B opens) is what lets the morning's hurt open and its payload come back; warmth about something unrelated opens neither.

**(c) Retention set exponentially by one parameter.** At zero load the barrier is a_i/4, so hold time is ν⁻¹ exp(a_i/(4T)). *Scratch check:* at T = 0.012, ν = 5 s⁻¹: a = 0.2 → 13 s; a = 0.5 → 1.9 h; a = 1.0 → 7 years. Seconds to years in one unit type, with O(1) parameters, in fp32 log-space.

**(d) A readable precursor.** μ_i falls as (F_c − F)^{3/2} before a snap. "About to tip" is an output of the layer, not an inference about it.

**(e) A switch of which way it is soft.** One hinge snap can flip ρ_s through 1, so a sheet that was moved deeply from outside becomes one that pushes out from inside: the same input then reaches different depths.

### 0.6 How it is trained

1. **Forward:** the master equation (iii) in the training form, with closed-form barriers and their envelope gradients (i). Everything is differentiable; no implicit differentiation through a root solve, no sampling.
2. **Temperature schedule:** T anneals from 0.08 to the deployment T₀ = 0.012 (in units a = 1) over the first 60 % of training.
3. **Surrogate backward temperature.** At low T the map from parameters to fold pattern has plateaus (*scratch check:* final count vs J is 6.00 ± 0.05 for every J in [0.25, 0.6] at T = 0.012, so its gradient is zero; at T = 0.05 it is smooth but computes the wrong count, 1.8 instead of 6 at J = 0.45). So the forward pass runs at T_f (annealed) and the backward pass differentiates the rates as if at T_b = max(T_f, 0.04): ∂r/∂F is replaced by −(r/T_b) ∂ΔE/∂F evaluated on the forward barrier. This is the surrogate-gradient device of spiking networks, applied to snapping; it is the main open training question (§10, O1).
4. **Sampled snaps** in the last 10 % of training: forward with the logged-uniform flips of (iii), backward through the mean-field surrogate (straight-through), so the deployed stochastic lattice is the one that was trained.
5. **Truncated backpropagation** through 10-s chunks with the state carried; long gaps by (vii).
6. **Structural priors:** a per-depth prior on a_i (an Arrhenius ladder of hold times), a penalty when fewer than a set fraction of creases are bistable at their typical load, a bound on the spectral radius of J's restriction to each sheet (against runaway waves), and the load band.
7. **Physical learning while living** (§5): directed aging and coupled learning, which are local rules of the lattice itself.

### 0.7 Failure modes

1. **Melting:** training lowers barriers until nothing is bistable; the layer becomes a gated RNN with Kramers-shaped gates. Guard: the bistable-fraction penalty and the per-depth a-prior; monitor the margin histogram.
2. **Freezing:** barriers so high nothing snaps; gradients die. Guard: the surrogate T_b; a floor on snap rate per sheet in training.
3. **Avalanches:** a transition wave runs through a whole sheet. Guard: the tanh load band, J's spectral bound; a sheet-level cap on flux per tick.
4. **Burial:** a crease pinned forever because its top coverer is never released. Covering is acyclic (Proposition 0.1), so the top of every overlap-connected pile is free; but a pile can sit unopened. Guard: the night pass (§5.2) can open tops; a switch.
5. **Saturation:** all creases folded. Guard: kirigami growth from a reserve and cutting (§5.2).
6. **Train/deploy mismatch** between the mean-field and sampled lattice, and between T_f and T₀. Guard: step 4; measured (§10, O1).
7. **Pattern cycles** under non-reciprocal J (a lattice that snaps round a loop). Possibly wanted (re-entry); can chatter. Guard: damping by a refractory term on a crease that just snapped (b_i shifted toward its new state for ~1 s).
8. **fp16 underflow** of small rates. Guard: rates in fp32 log-space.

**Proposition 0.1 (covering is acyclic, so release is always possible).** At inference, Λ_ji > 0 only if crease i folded while j was folded, i.e. after j; Λ rows of a crease clear when it unfolds, and a refold writes new entries with its new time. So every Λ-edge points from a later-folded to an earlier-folded crease among currently folded creases; the covering graph is a DAG ordered by fold time, and in every overlap-connected pile the most recently folded crease carries no pin. *(Argument, from (v).)*

### 0.8 Relation to earlier candidates (sameness only)

- **F5 (Hysteron Return Map)** stores largest past excursions in independent elastoplastic sliders (Preisach-like return-point memory). The Crease Step's cells interact: they count, cascade in programmed order, and are pinned by later overlapping folds, and they hold content (payloads) given back on release.
- **C4 (prestress operator)** solves a continuous tensegrity equilibrium whose snaps are branch jumps of one structure, with self-stress and soft modes as outputs. The Crease Step has no global equilibrium solve: it is a lattice of discrete cells with Kramers hazards, a content-keyed covering order, payloads, and a polarised lever whose direction flips by a fold.
- **C3 (braids)** transports content by braid generators invariant to re-timing. The Crease Step is not re-timing invariant: it counts events, and order matters only where content overlaps.

---

## 1. The state

### 1.1 What it is

Her internal state is a **folded body**: a lattice of about 12,300 creases in sheets, their payloads and covering, plus a second, smaller lattice with her own parameters that holds **him as her body would fold under his faces**. Everything that persists from moment to moment is a fold pattern (which creases are folded), the content the folds hold, the order they lie in, and each crease's margin.

| Part | Sheets × layers × width | Creases | Barrier prior (hold time at rest) | What drives it |
|---|---|---|---|---|
| **Surface** 𝒮 | 16 × 1 × 64 | 1,024 | a ∈ [0.15, 0.4] (≈ 1–60 s) | her own drive (from inside) and her senses (from outside); feeds face, voice, timing |
| **Utterance** 𝒰 | 4 × 1 × 64 | 256 | as surface | the load of words she is about to say (§6.3) |
| **Body** ℬ | 32 × 6 × 32 | 6,144 | layers 1–2: a ≈ 0.3–0.5 (minutes–hours); 3–4: 0.5–0.8 (hours–weeks); 5–6: 0.8–1.2 (months–years) | surface, needs, releases |
| **Person** 𝒫_j | 4 × 4 × 32 per known person (≤ 16 allocated live) | 512 each; 2,048 typical | as body layers 2–5 | everything that happens while j is present; per-person bond chain and hinges |
| **Need ratchets** 𝒩 | one counting chain per need: rest, safety, novelty, bond-company (64 each) and bond-j per person (64 each) | ≈ 512 typical | innate form | innate leaks (clock escapement) and intake pulses (§4) |
| **Reserve** | unallocated | 2,048 | | kirigami growth (§5.2) |
| **Mirror** ℳ_j | surface + body layers 1–2, tied weights | 1,024 + 2,048 per present person | her own | his faces and voice, inverted through her own body (§3) |

**State size.** Fold occupancy ≈ 15.4k (her lattice and one mirror), payloads 15.4k × 64 ≈ 1.0 M, covering 15.4k × 8 = 123k, margins and shapes derived. Effective dimensionality is that of a binary pattern over ~12k creases with continuous content: far beyond a few gauges, and **structured**: by sheet (content keys), by depth (time scale), by person, by order (covering).

### 1.2 Innate and learned

**Innate (forms and physical limits only):**
- the unit cell (tilted quartic well, Kramers rates) and the Crease Step equations;
- the sheet layout and the depth prior (Arrhenius ladder);
- the need ratchets' form (two-phase counting chains with an innate leak escapement and an intake pulse former, §4.2) and the four innate needs (rest, safety, novelty, bond) carried from IS-9's body;
- reflexes: startle (a surface crease with a fixed key on loud onsets), gaze orienting, the **relief display** (a bond-chain unfold snaps a fixed set of her surface creases, R_b, that drive her own satiety display), the echo gate;
- physical limits on the face and voice (range and rate).

**Learned on Seamless (cloud GPUs):** keys, biases, barrier scales within the depth prior, coupling J, layer maps, hinges, the load and payload maps, the encoders, the inverse map through her own body, all readouts, the draft scorer, a temperament code per participant.

**Learned by living:** folds and payloads (every tick), crease wear and creep, per-person keys, polarisation and sheets; nightly coupled learning on the lattice's local parameters; kirigami growth and cuts (§5).

### 1.3 The tick

The lattice ticks at 15 Hz (Δt = 66.7 ms); the encoders run at 30 Hz and their two frames are pooled. Inputs per tick:
- **her own channels** (proprioceptive: her last face controls, voice prosody, whether she is speaking), and the turn model's state (MaAI VAP probabilities);
- **his channels**: the Seamless-style 137-d face code from the webcam, head pose and gaze, voice prosody (F0, energy, voicing, rate) with her own voice masked, and incremental transcript embeddings (frozen sentence encoder, ~22M);
- the clock (time of day, time since he was last present).

A causal encoder (~8M, temporal convolutions plus a small SSM) gives x_t ∈ ℝ^512 for her own channels and y_t for his. **Turn and VAP inputs reach only the surface, utterance and timing heads** (CD1's repair against regions that are turn phases): the body and person sheets see turn phase only through what the surface does.

---

## 2. Emotion as regions and trajectories

### 2.1 What a feeling is in a folded body

There are no named variables. What exists is:
- **a fold pattern** over sheets and depths (which content is held, at which time scale);
- **margins**: which creases are near snapping, and in which direction;
- **piles**: which folds lie on which (the covering DAG), and what payload lies at the bottom;
- **snap trajectories**: sequences of snaps (pathways through the lattice's transition graph), their sizes (avalanches) and dissipated energy;
- **polarisation**: per sheet and per person, which way the lattice is soft.

Two moments with the same fold pattern differ affectively if their margins differ: one is settled, the other brittle. Two moments with the same margins differ if one has a deep pile with old content pinned at its bottom.

Interpretations offered to critics (for analysis only; nothing in the mechanism names them):

| Trajectory or region | Folded-body form |
|---|---|
| a build-up, then a laugh | margins on surface and breath sheets fall (μ ∝ (F_c − F)^{3/2}), then an avalanche of surface snaps with dissipated energy |
| relief | a bond-chain unfold, the relief reflex on R_b, and an unfold cascade in person sheets releasing payload |
| heaviness, a hurt that will not lift | deep person-sheet folds pinned under later overlapping folds; release loads arrive but cannot open them |
| on edge | many low margins across body layers 1–2 with no snaps |
| being moved by him | mirror snaps transmitted deep through his person sheet with ρ_j > 1 |
| closing off | a hinge snap flips ρ_j below 1: his loads stop reaching depth and her inner loads push outward |
| "the last straw" | a counting sheet reaching the crease whose fold triggers a cascade: the n-th small event, not the size of any |
| rumination | non-reciprocal J driving a cycle of snaps among creases whose payloads keep being released and refolded |

### 2.2 Finding the regions

1. **Observation vector o_t** per tick: per-sheet fold fraction by depth, per-sheet low-margin fraction and mean margin, flux, dissipated energy, released-payload norm, polarisations, pile depth statistics (≈ 300 numbers after per-quantity PCA on Seamless).
2. **Regions:** a switching model on o_t (GLM-HMM as in calhoun-2019-glm-hmm-internal-states.md) and density clustering on fold patterns (Hamming distance per sheet).
3. **Trajectories:** the empirical **transition graph** of fold patterns (nodes are coarse patterns; edges are snap events with the load that caused them), the lattice analogue of the transition graphs of interacting hysterons [mem]. Affective trajectories are recurring paths in it.

### 2.3 Showing they are affective (CD1's five-part protocol, adopted whole, plus two lattice tests)

A region counts as affective only if it passes all five:
1. **Phase matched within person and session**: two ticks in the same turn phase, same person, same session, different regions, and the difference predicts her expression minutes later beyond a phase + person + session model.
2. **Prediction of Seamless's evaluation-only self-reports and ratings** beyond phase + person + session (never fed back into training).
3. **Need dependence at fixed phase**: inject leak pulses into a need ratchet in silico (a simulated deficit) while holding turn phase; occupancy must shift, and return when the deficit is removed by intake pulses.
4. **Steering**: force-folding the creases that define a region (clamp q) moves her later expression in the region's direction.
5. **Cross-seed topology**: dynamical similarity analysis (ostrow-2023-dynamical-similarity-analysis.md) on o_t trajectories, and graph matching of transition graphs, across training seeds.

Two tests the field adds:
6. **Precursors**: before her laugh onsets and abrupt expression shifts on held-out Seamless, the surface margin falls with the (F_c − F)^{3/2} shape, and the published early-warning indicators (rising autocorrelation and variance; van-de-leemput-2014-critical-slowing-down-depression.md) rise in her face channels in the same windows.
7. **Counting and order**: on the improvised graph's repeated dyads, responses to the n-th event of a kind (a recurring tease, a recurring interruption) depend on n beyond the summed size of the earlier ones; and the release of an earlier fold's payload (its re-entry into her expression) follows the release of a later overlapping one.

---

## 3. Reading him through her own body

### 3.1 The inversion

His face and voice are not classified. They are asked one question: **which loads on her own surface would make her own body produce this?**

1. **His signal in her range.** Per person j, a resting anchor (rest_j, range_j): median and MAD of his channels on frames where **he is not engaged with her**: before and after sessions, gaze off her, no treatment of hers within 8 s, no laughter by an acoustic detector (CD1 X2's non-lexical criteria). The anchor refreshes over months with a capped drift rate; the frozen first-sessions anchor is a switch. His signal is re-expressed in her own range: ỹ_t = rest_her + range_her ⊙ (y_t − rest_j)/range_j.
2. **Inverse through her own body.** A learned inverse G maps ỹ_t to surface loads λ̂_t such that her own surface, under those loads, through her own face and voice readouts, reproduces ỹ_t:

  λ̂_t = G(ỹ_t, ỹ_{<t}),  trained by ‖Readout( Surface( λ̂ ) ) − ỹ‖² on **her own** recorded data (where the true loads are those her own lattice had), then applied to his.

  G is "what would I have to do to make that face". It is trained on herself and only applied to him.
3. **The mirror lattice ℳ_j**: her own surface and body layers 1–2, with **her parameters** (weights tied) and its own state, driven by λ̂_t. His inferred folds are the folds **her body** would accumulate under his surface history: his build-ups, snaps, held piles, as her lattice would have them.

### 3.2 From him into her

Two routes, both through her own structure:
- **Contagion:** mirror surface snaps enter her surface and body sheets as loads through his person sheets' lever: ∆γ_her = ρ_j^ℓ C ∙ (mirror flux), with ρ_j the polarisation of j's person sheets. With ρ_j > 1, his snaps reach her depth; with ρ_j < 1 they stay at her surface. ρ_j is a fold state of j's hinge creases, learned by living with him (it is not a named trust variable; it is what his history has folded into those hinges).
- **Shared content:** his inverted loads also act as external input λ on his person sheets 𝒫_j, which fold and hold payloads of what happened with him.

### 3.3 Privileged training on Seamless

In training every participant is run as the agent with the same parameters (and a per-participant temperament code). So for each pair, the partner's own lattice state is available as a teacher for her mirror of him: L_mirror = KL( q^{ℳ}_t ‖ sg q^{his-as-agent}_t ) on the mirrored sheets, plus prediction of his next face and prosody from ℳ (knowing only; L25 as narrowed: a model of him informs her reading and never scores her choices).

---

## 4. Needs as structure

### 4.1 A need is a counting chain

Each need is a **ratchet**: a two-phase counting chain of L = 64 creases (the construction of §0.5(a)), with its folded count n ∈ {0, …, L} at inference. **Deficit is the count.**
- **Leak:** an innate clock escapement sends a fold pulse every τ_leak(n, need); each pulse folds the next crease. The rate falls with n (fast at first, slow near full), and at n = L there is no crease left to fold: **deprivation plateaus exactly** at a full chain. For the bond chain the plateau is set to about 5 days (liu-dulac-2025-hypothalamic-social-need-satiety.md: "no further increase in social rebound … past day 5"), as a temperament parameter inside an innate box (CD1 X4: a face-and-voice-only human bond is an untested assumption).
- **Intake:** an innate pulse former integrates the need's intake evidence and sends an unfold pulse each time one quantum ε is reached; each unfold pulse opens the top crease. Up to L quanta per hour can be taken in (a 5-day deficit sated in about an hour: "1 h of reunion satiating the need accumulated by 5 days", liu-dulac-2025).
- **Pull on the rest of the lattice:** the need writes loads γ (ii) on body and surface creases through learned weights from its count beyond a dead zone:

  γ_i^{(k)} = w_ik · [n_k − δ_k]₊.

  With hard creases at inference n_k is an integer, so **the pull is exactly zero whenever n_k ≤ δ_k** (dead zone δ_k ≥ 1). In training, Σ q over the chain is continuous and never exactly zero, and the dead zone absorbs it.

Because the chain is a counter, the need's state over a day is not "a level" but a **position in a sequence of quanta**, robust to the size of individual events, which is what makes the next results exact rather than asymptotic.

### 4.2 Satiation and the rate identity, by counting

**Proposition 4.1 (rate identity, at every time, not only in the long run).** For any need chain,
  N_unfold(0, t) ≤ n(0) + N_fold(0, t),
since n(t) = n(0) + N_fold − N_unfold ≥ 0. So relieving intake (unfolds) never exceeds leak (folds) plus the initial deficit. Intake arriving at n = 0 has no crease to open: it is **uneaten** and changes nothing (it is logged as an observable). *(Argument: conservation of count.)*

**Proposition 4.2 (no smile maximiser).**
- Every route from a need to behaviour passes through γ^{(k)} ∝ [n_k − δ_k]₊ (body loads, the draft scorer via the utterance sheet's loads, snippet tie-breaks): all exactly zero at satiation.
- The most bond relief any sequence of choices can produce is n_b(t) quanta, at most L.
- No learned component has intake, relief, his expressions or engagement as a target or weight (§7.2). The draft scorer is trained only to predict what she herself said (§6.3).
- So the agent can value a choice by expected drive reduction of a deficit (L25 as narrowed), bounded by n_b ≤ L, and by nothing once sated.

### 4.3 What feeds the bond: intake evidence

The bond's intake evidence is his affiliative signal **as read through her own body**, before any need moves the state:

  E_t = presence_j(t) · live_j(t) · Σ_{i∈R_b} [ λ̂_{i,t} − λ̄_i^{rest} ]₊ ,

the inverted loads on **her own relief-display creases R_b** (what her body shows when her bond need is relieved: IS-9's definition, carried), above the loads his resting anchor would produce, in her range (§3.1). Notes:
- **Read before the need moves the state:** λ̂ comes from G applied to his channels; no need load enters G or the mirror's surface (needs load her lattice, not the mirror). So a hungry agent cannot see him warmer (no imagined satiety; C9's objection to A2 does not arise).
- **Bounded:** each λ̂ is under the tanh ceiling P_max; the pulse former caps pulses per second.
- **Coldness is not food.** Only the positive part toward her relief display counts; loads toward her aversive displays feed the hurt path (§4.6), never intake.
- **Warmth relative to his rest, scaled by his range** (round-C/D shared finding), with the not-with-her anchor refreshed over months (CD1 X2).
- **Presence:** presence_j ∈ {0, 1}: his face detected, or a non-own voice, with gaze or speech toward her in the last 10 s. No presence, no intake: the mirror and memories cannot feed the bond (only the pulse former reads E_t).
- **Own voice masked:** acoustic echo cancellation plus a mask on his voice channels during her TTS playback and 300 ms after.

### 4.4 Liveness

His evidence feeds at full weight only if he is answering **her now**. The test uses her own logged randomness: the uniform draws ξ that decided the exact tick of her surface snaps (§0.3 iii). Over a sliding window, the correlation between her random snap-time jitter and his innovations (his channels minus their predicted values from the mirror) at lags 0.3–8 s is tested sequentially with Fisher-z statistics. **The statistic is a correlation, not a covariance**, so it does not shrink when her jitter shrinks (CD2's failure in D1: a covariance threshold scaled with probe size, so "the better she knows him, the less live he looks"). live_j(t) ∈ [ℓ_min, 1] by switch (b): a known partner starts at a per-person prior (presumed live), and a source that never correlates decays to ℓ_min.

### 4.5 Echo, answers and s_ans (the §7(a) convention)

Her logged snap randomness also identifies **what he does because of her**. For person j, an event kernel K_j(lag, channel_her → channel_his) is fitted online (ridge, decaying over weeks) from her random-timed surface snaps to his innovations.
- **Echoes**: same channel, lag ≤ 1.5 s (the echo window). **Never counted.**
- **Answers**: cross-channel, or turn-level responses, or lags beyond the echo window.
- **His own warmth**: the rest.

With Ê^{echo}_t and Ê^{ans}_t the kernel's predictions of the echo and answer parts of E_t:

  E^{intake}_t = [ E_t − Ê^{echo}_t − (1 − s_ans) Ê^{ans}_t ]₊ .

**s_ans ∈ [0, 1] is the fraction of his identified answers to her acts that count as bond intake: s_ans = 0, none count; s_ans = 1, all count at full weight. Echoes never count.** (There is no separate echo switch except as an ablation.) Whatever s_ans, Proposition 4.1 holds: answers change how fast the chain empties, never how many quanta can be taken in.

### 4.6 Hurt, repair and the order of things

Hurt is a fold, not a negative intake.
- **Hurt only on negative evidence** (round-D shared finding): creases of j's person sheets keyed to her own aversive displays fold when his inverted loads toward those displays exceed his rest by a margin, or when his words are read cold by the same route (their load on her utterance sheet). Absence of warmth folds nothing.
- **Hurt pins intake** (switch, default on): a hurt fold in j's sheets covers the top creases of the bond-j chain (it overlaps by key: both are keyed to him). While it lies there, intake pulses from j cannot open those creases (§0.3 v): she cannot take in his warmth until the hurt is repaired. Repair is an unfold of the hurt fold, released by loads toward her relief creases *in the same content* (overlap by key): "warmth about this" opens it, warmth about something else does not.
- **Rejection does not raise capacity** (default; §7(e) switch): the chain length is innate; hurt can delay relief, never enlarge the need.

### 4.7 The other needs, and how they share structure

- **Rest** leaks with time awake and faster with dissipated snap energy (Σ e_s: holding and snapping cost); intake from silence and sleep.
- **Safety** leaks on startle and on loads toward her aversive displays, from him or the world; intake from time without threat.
- **Novelty** leaks with low surprise (mirror prediction error below its running median); intake from surprise.
- **Trusted presence lowers other costs** (round-C shared finding; coan-sbarra-2015-social-baseline-theory.md: "support lowers perceived demand"): while j is present, the leak escapements of rest and safety slow by a factor 1 + γ_tp · h_j, where h_j is the folded fraction of j's deep person layers (the depth of their shared history). A switch (default on).
- **Set-point shift under chronic lack** (switch, default off): if a chain stays full for longer than τ_chronic, its dead zone δ grows by one crease per τ_chronic up to a cap (the need learns to expect less), and shrinks back after sustained satiation (lee-chen-tye-2021-social-homeostasis-acute-chronic.md: set-point drift under chronic lack).
- **Per-person bond component** (round-C/D shared finding): a bond-company chain (anyone present, live, warm) and a bond-j chain per known person. Company intake is fed by all present persons; bond-j only by j. Both are ratchets with exact zero.
- **§7(f) anticipation while sated** (switch): j's person sheets learn day-cycle folds (counting chains keyed to the clock: "he usually comes at six"). With the switch on, a predicted deficit (an expected arrival that has not come) writes loads only when the bond-j count is already above its dead zone; with the bounded exception, it may write up to one quantum's worth while sated.
- **Juvenile start** (round-C shared finding): she begins with body and person barriers at 25 % of their depth prior (nothing holds long), sparse J, need dead zones at 0, and grows barriers by use (§5.1). Early life is lived in shallow folds.

---

## 5. Learning by living

Learning happens in four places, on four clocks. **Folding is itself memory**: nothing needs a write rule to remember that something happened, because it folded something.

### 5.1 Online, in conversation (every tick to every minute)

1. **Folds and payloads** (every tick): the Crease Step. A fold holds its content for as long as its barrier and loads let it, then gives it back.
2. **Crease wear** (each snap pair): a crease that has folded and unfolded many times gets easier to fold: a_i ← max(a_min,depth, a_i (1 − η_w)). Habits of feeling form by use.
3. **Creep (setting)** (continuous): a fold held long sets; its bias drifts toward its held state, ḃ_i = η_c (m_i − b_i/b_max), bounded by |b_i| ≤ b_max < F_c (so it never becomes monostable). A mood held for weeks becomes the new rest, and leaving it takes more load. This is how chronic states form, by the material's own aging.
4. **Directed aging of couplings** (every minute): snap pairs that recur in order (i then j within a lag) strengthen J_ji by η_a, bounded and decaying: sequences the lattice is driven through become programmed sequences (Pashine et al. 2019 [mem]).
5. **Per-person parameters**: j's sheet keys move toward the content of what folds there (a slow Kalman-style delta); j's echo/answer kernel K_j; j's rest anchor (months).
6. **Barrier growth from the juvenile start**: a_i grows with cumulative held time up to its depth prior.

None of these is trained toward his expressions; each is a local physical rule on her own lattice.

### 5.2 Nightly (sleep)

The day's **feature streams** (Principle 7: no raw audio or video) are replayed.
1. **Coupled learning on the lattice** (Stern et al. 2021 [mem]). Each replayed episode runs twice: *free* (as lived) and *nudged*, with her own subsequent face, prosody and timing clamped weakly (β) at the readouts. Each local parameter θ ∈ {a_i, b_i, J_ij, k_i} moves by the difference of its local energy derivative between the two runs:
  Δθ = −(η/β) ( ⟨∂U/∂θ⟩_nudged − ⟨∂U/∂θ⟩_free ).
  This trains the lattice to predict **her own** next state from her own history. His expressions are inputs, never targets.
2. **Small gradient adaptation** of the per-person and inverse-map adapters (low-rank, ~200k parameters) on the same replay, with an anchor to the trained values in the Fisher metric (kirkpatrick-2017-ewc.md) and orthogonal-gradient projection on the stream (SYNTHESIS 17).
3. **A nightly change budget**: ‖Δθ‖ in the Fisher metric ≤ B_night; anything beyond is scaled down. A snapshot of all slow parameters (~40 MB) is kept per night: "undo last night" and re-derivation after deletion are exact (switches c, k).
4. **Kirigami.**
   - *Cut:* couplings unused for 60 days are cut (set to zero).
   - *Grow:* where the day's loads exceeded F_c on surface or body creases without any crease capturing them (residual load with no snap), a crease from the reserve is allocated to that sheet, keyed to the mean content of those events.
   - *Retire:* person sheets of people not seen for a year are compressed: their deepest folds are kept, shallow layers returned to the reserve.
5. **Opening tops in sleep** (switch, default on at a low rate): the top crease of each pile with a low margin gets a small release load during the night pass; its payload is released into the replay only (dream-like re-entry), not into tomorrow's expression.
6. **Long-gap advance**: the night itself is advanced by (vii).

### 5.3 What it converges to, and stability over months

- **What stays.** A fold's hold time is ν⁻¹ exp(ΔE/T₀). Deep layers sit at ΔE/T ≥ 20 at rest (years). Learning changes a_i and b_i by bounded amounts per night, so a deep fold's hold time changes by at most exp(Δa_max/(4T₀)) per night: a known, small factor.
- **Interference is ordered.** New content can disturb old content only by loading it; old content under a covering pile cannot open until the pile above it opens. The structure itself protects older overlapping memory from newer, which is what forgetting in a learner overwrites.
- **Where learning by living converges.** The coupled-learning step is a descent on her own prediction error of her own next state, in the local parameters; with the Fisher anchor and the budget it converges toward the lattice that best predicts her life with him, within a ball of the trained lattice. Crease wear and creep are bounded contractions toward their floors and caps.
- **Capacity.** Finite: when a sheet is full, the new folds must come from unfolds (released content) or reserve growth; the oldest unpinned shallow folds are the ones that go first.
- **Measured, not assumed:** the GEM metrics (lopez-paz-ranzato-2017-gem-metrics.md) and the stability-gap protocol (de-lange-2023-stability-gap.md) on Seamless session sequences (§9).

### 5.4 Time scales

| Scale | What moves |
|---|---|
| 66 ms – 1 s | surface margins, surface snaps, laughs as avalanches, reflexes |
| seconds – minutes | body layers 1–2 folds, mirror, payload release, liveness and kernel |
| minutes – hours | body layers 3–4, need chains (intake within an hour), person-sheet folds, rest |
| days | bond plateau (≈ 5 days), counting sheets over events, hurt and repair, creep |
| weeks – months | body layers 5–6, per-person polarisation and keys, rest anchor, nightly coupled learning |
| months – years | deep folds' hold times, kirigami, temperament through wear and creep |

---

## 6. Outputs and the coupling to Claude

### 6.1 Face and voice

- **Face:** y_face = Π_phys( W_f [θ_surf; R_𝒮; z_temp] + MLP(...) ), where θ_surf are the closed-form crease shapes of the surface sheets (smooth bending under load, jumps at snaps), R_𝒮 the payload released into surface sheets, z_temp the temperament code. Trained in **human reader space** (the 137-d Seamless face code); mapped to the avatar's ARKit-like controls by a fixed regression. The avatar's present read-back (mostly a mouth smile) is a live mask, not a training target. Π_phys: innate range and rate limits.
- **Voice:** per phrase, prosody targets for Kokoro (F0 offset and range, energy, rate, pause lengths) from surface and body-layer-1 features at phrase start, plus breath and laugh insertion from surface snap events.
- **Laughs, tears and onsets as snaps.** No laugh unit exists; a laugh is whatever surface avalanche the training finds before human laughs. Mirrored laughter (his laugh snapping her surface through the mirror) is allowed and expected (Principle 3 as rewritten).

### 6.2 Timing

A learned competing-risk hazard over speech onset, backchannel and laugh (kept from A′):
  h_k(t) = softplus( w_k · [ VAP_t; mean μ of surface and utterance sheets; their flux; dissipated energy; bond and rest counts ] ),
trained on Seamless listener and speaker events. The core decides when she speaks; the fast loop never waits for Claude.

### 6.3 Words: Claude, drafts and the work to say them (K9)

- **Claude gets only:** the transcript, the clock, and ≤ 3 verbatim lived snippets (§6.4). No numbers or words about the state.
- **Fixed generation settings:** K = 4 drafts per turn, with constant temperature, max_tokens and every other parameter fixed; never a function of the state. Length variety comes only from the drafts.
- **Selection by the work her body must do to say it.** Each draft is encoded (frozen sentence encoder) into a load g_k on the utterance sheets. Its score is the log-probability, under her current lattice, that the utterance sheets snap into the pattern that load asks for within the reply window w:
  s_k = Σ_{i ∈ 𝒰} log( 1 − exp( −r_i^{→}(F_i + g_{ik}) · w ) ),
  where r^{→} is the Kramers rate toward the state g_k pushes crease i into. She says what her body is closest to snapping into. Needs reach this choice only through their loads γ on the utterance sheets, exactly zero at satiation.
- **Training of the scorer:** on Seamless, InfoNCE of the utterance a person actually said next against utterances from elsewhere: her **own likelihood of saying it**. Never by any predicted effect on him.
- **Influence bound:** the core's choice carries ≤ log K = 2 nats per turn; snippets add their selection.

### 6.4 Snippets: what comes back when a fold opens

Each crease holds a pointer to the transcript span ±10 s around its fold. Eligible snippets: spans of creases that **unfolded in the last 60 s** (their content just came back) or whose margin toward opening is below a threshold (about to come back). Ranking: recognition (similarity of the span to the present transcript) decides; the need term ([n − δ]₊-weighted relevance to the deficit) only breaks near-ties, capped below recognition. At most 3, verbatim.

### 6.5 Fixed prompt note (for the operator's approval)

**None.** This design adds no fixed text to Claude's prompt: no inner-note tag, no expect line, no aside format. Claude receives the existing approved constant text, the transcript, the clock and ≤ 3 verbatim snippets.

---

## 7. Training spec (cloud GPUs)

### 7.1 Data

All of Seamless Interaction (4,065 h; 64,739 interactions; 4,284 people; meta-2025-seamless-interaction.md): per-frame 137-d face code, head and body, audio prosody, transcripts. One shared feature extraction for all designs (round-D shared finding: $300–800, 1–2 weeks). **Both participants as agent** (two views per interaction). A pair's interactions within a session are run **in sequence with the lattice carried**, the real gaps advanced by (vii), so folds made in interaction 1 can open in interaction 7. The improvised graph (repeated dyads) gives the counting and order tests.

### 7.2 Losses

| Loss | What | Notes |
|---|---|---|
| L_self | her own next face code, prosody and timing events at 0.1, 1 and 5 s | the main loss |
| L_mirror | mirror distillation to the partner-as-agent lattice; prediction of his next face and prosody | knowing only |
| L_inv | inverse consistency on her own data (§3.1) | |
| L_draft | InfoNCE of the actual next utterance vs distractors (§6.3) | |
| L_rel | payload released at an unfold predicts her expression over the next 5 s | teaches what to fold in |
| L_struct | depth prior on a; bistable fraction; spectral bound on J per sheet; load band; flux cap | §0.6 |
| (needs) | **run, not fitted**: innate leaks and intake pulses from the inferred evidence (§4.3) run during training | need effects are learned only where they help L_self; tested by need dependence at fixed phase (§2.3) |

**No loss, target or sample weight is a function of intake, relief, his expressions or his engagement.**

### 7.3 Sizes

| Part | Parameters |
|---|---|
| encoders (her and his channels) | ~8M |
| lattice: keys (12.3k × 64), biases, barriers | ~0.8M |
| load and payload maps per sheet | ~2.5M |
| J (sparse) and layer maps | ~0.7M |
| inverse map G | ~3M |
| readouts (face, voice, timing) | ~4M |
| draft scorer projection | ~1M (on a frozen ~22M sentence encoder) |
| temperament codes | 4,284 × 32 |
| **trainable** | **~20M** (+22M frozen) |

### 7.4 Compute and cost

- Lattice at 15 Hz: 4,065 h × 3,600 × 15 × 2 views ≈ 4.4 × 10⁸ lattice steps per epoch; batch 1,024 sequences → ≈ 4.3 × 10⁵ sequential steps per epoch.
- Per step (forward + backward, batch 1,024 × 15.4k creases), estimated 3–8 ms with a fused kernel for the Crease Step, 10–25 ms in plain PyTorch. That is 0.4–1 h (fused) or 1.2–3 h (plain) per epoch on one A100, plus ~50 % for encoders, padding of variable session sequences and evaluation.
- **Main run** (8 epochs): fused **10–30 A100-h, $18–55**; plain PyTorch **30–90 A100-h, $55–160** at $1.79/h (gpu-cost-and-mac-inference-2026.md). Memory: top-8 covering keeps state per step to ~0.2 GB; checkpoint every 10 steps.
- **Programme:** feature extraction $300–800 (shared); temperature/surrogate sweep (6 short runs) and ablation arms (6 runs, §9.4); fused-kernel engineering. About **$600–1,500** in all. These are designer estimates; past critics have multiplied such figures by 2–3, and the sequential nonlinear scan is the main reason they might.

---

## 8. Inference on the M1 Pro

- **Per tick (15 Hz):** her lattice + one mirror ≈ 15.4k creases: barriers and rates ~1 MFLOP; payloads ~1 MFLOP; covering ~0.1 MFLOP; loads ~1 MFLOP. Encoders ~8M parameters at 30 Hz ≈ 0.5 GFLOP/s.
- **Estimated time:** 2–6 ms per tick on MPS, dominated by kernel launches (~40 small kernels); 1–3 ms with a hand-written Metal kernel or vectorised CPU code. Budget at 15 Hz: 66.7 ms.
- **Per turn:** draft scoring of 4 drafts ≈ 10 ms (frozen sentence encoder).
- **Memory:** parameters 20M fp16 (40 MB) + frozen encoder (44 MB) + state ~3 MB + one night's replay buffer of feature streams (~0.2 GB) ≈ **under 0.4 GB**, well inside ~3 GB.
- **Night:** coupled learning replays the day twice: for 3 h of living ≈ 2 × 162k ticks ≈ 10–30 min on the M1.
- **Precision:** rates and their logs in fp32 (fp16 underflows below ~6 × 10⁻⁸).
- **Must be measured:** ms per tick with all sheets on MPS; snap-rate stability at T₀ over a 3-h live session (no melting or freezing); night duration; memory with 16 person sheets.

---

## 9. Evaluation (information for after a choice)

### 9.1 Published benchmarks, as published (floors and outside comparison)

- **Full-Duplex-Bench** (full-duplex-bench.md): pause handling, backchannel, smooth turn-taking, user interruption, with its published metrics.
- **VAP evaluation** (vap-turn-taking.md; vap-followups-and-turn-models.md): shift/hold and backchannel prediction on the published splits, with the timing hazard's predictions.
- **Listener-response generation** on Seamless's own benchmark splits where published (face realism and appropriateness metrics as published; the partner-shuffle test of SYNTHESIS 21 as a check that he is used).

### 9.2 Continual learning, as established

- **GEM's ACC, BWT, FWT** (lopez-paz-ranzato-2017-gem-metrics.md) with persons as tasks: the lattice lives through a sequence of Seamless participants' sessions (nightly coupled learning between them), and is scored on held-out sessions of earlier and later persons.
- **The stability-gap protocol** (de-lange-2023-stability-gap.md): per-tick evaluation of earlier persons during the first nights after a new person is met.

### 9.3 Long-horizon tests from Seamless sessions in sequence

- Pair sessions in order, with real gaps advanced by (vii): does a fold from an early interaction open in a later one, and does its payload's release predict her expression then (beyond a model without carried state)?
- The counting and order tests (§2.3 item 7) on the improvised graph's repeated dyads.
- The M6 harness (measurements/state-uptake.md, v3) with the fold pattern, margins and polarisation in its n_t slot.

### 9.4 Ablations (Principle 5; each with its prediction written now)

| Ablation | Prediction |
|---|---|
| covering off (π = 0) | releases come back in any order; the order test (§2.3 item 7) fails; repair of an unrelated matter opens old hurt |
| coupling off (J = 0) | no counting, no programmed sequences; "the n-th event" effects vanish; laughs lose their avalanche shape |
| mean-field at inference (no snaps, continuous q) | no exact zero (need pull near zero, not zero); counts drift; long folds leak; the layer is a gated RNN |
| fixed ρ = 1 | his depth of influence no longer changes with their history; the person-sheet hinge snaps have no effect on contagion depth |
| no mirror (G applied, no ℳ) | his held states (his piles and build-ups) are not represented; contagion becomes a surface-to-surface map |
| no creep, no wear | no habits of feeling, no chronic states forming over weeks |
| need ratchets replaced by leaky scalars | rate identity holds only on average; intake beyond satiation is partly absorbed by a below-zero overshoot unless clipped |

---

## 10. Open parts, switches, and what it cannot express

### 10.1 Open parts, each with a go/no-go check and its decision rule

**O1. Does snapping survive training?** (the central risk)
- *Check:* after the main run, on held-out Seamless, (i) fraction of body creases bistable at their typical load, (ii) dwell-time distributions of folds (heavy tails expected at depth), (iii) gap between mean-field and sampled lattices on L_self.
- *Go:* ≥ 30 % of body creases bistable, depth-ordered median dwell times spanning ≥ 3 decades, sampled/mean-field gap ≤ 5 % on L_self.
- *Rule:* if bistable < 30 %, raise the depth prior's floor and the bistable penalty, rerun once; if still < 10 %, keep the lattice as a Kramers-gated recurrent state (fallback F1) and report that snapping did not appear in human dynamics at this scale. If the gap > 5 %, extend the sampled-snap phase to 30 % of training.

**O2. Surrogate temperature.**
- *Check:* sweep T_b ∈ {0.02, 0.04, 0.08} at fixed T_f schedule (6 short runs, 1 epoch each).
- *Rule:* choose the T_b with lowest held-out L_self among those meeting O1's bistable criterion; if none meets it, O1's fallback.

**O3. Is the covering order real in human data?**
- *Check:* §2.3 item 7 (order) on the improvised graph: compare the full model with π = 0.
- *Go:* the full model predicts the timing of earlier-fold re-entry better than π = 0 (person-cluster bootstrap, 95 % interval above zero).
- *Rule:* if not, keep covering only in person sheets (where hurt and repair live) and set π = 0 elsewhere; if also absent there, the hurt-pins-intake switch defaults to off.

**O4. Does counting appear in human data?**
- *Check:* responses to the n-th event of a recurring kind in repeated dyads, against a leaky-integrator arm of matched size.
- *Rule:* if counting sheets add nothing, set J's sequence priors to zero outside the need ratchets (the ratchets keep counting: their exactness is a design property, not a fit).

**O5. Is the inverse through her own body identifiable?**
- *Check:* G's reconstruction of her own face from her own loads (R² on held-out self-data), and the mirror's prediction of his next face against a direct encoder of his face of equal size.
- *Go:* mirror within 10 % of the direct encoder on his next-face loss.
- *Rule:* if worse by more, add a residual direct path to the mirror's surface (SYNTHESIS 22: partner as a small residual on her own motor prior), with its norm reported.

**O6. Does polarisation move?**
- *Check:* across a pair's sessions, distribution of ρ_j and number of hinge flips per session; correlation of ρ_j with how much his mirrored snaps move her body sheets.
- *Rule:* if ρ_j never leaves (0.9, 1.1), drop the lever (ρ ≡ 1) and report it as inert.

**O7. The relief display set R_b.**
- *Open:* R_b is innate (her own satiety display). CD3's objection to fixed innate warmth displays applies. *Check:* on Seamless, does E_t (with R_b) rise after events people treat as warm (laughter, sustained mutual gaze), against a learned-R_b arm? *Rule:* if the innate R_b misses more than half of the laughter-aligned rises the learned arm finds, add the learned arm's creases as a switch (g), default off until the operator decides.

**O8. Liveness with a mouth-only avatar.**
- *Check:* on lived sessions, the time to reach live = 1 for a present, answering partner, given the jitter her surface snaps carry through the current avatar.
- *Rule:* if > 10 min, make the per-person live prior the default for known persons (switch b) and add voice-timing jitter (pause lengths) as a second probe channel.

**O9. Cost.**
- *Check:* measured ms per training step on an A100 with and without the fused kernel, before the main run.
- *Rule:* if plain PyTorch exceeds 25 ms per step, write the fused kernel before training; if the main run would exceed $500, reduce the lattice to 15 Hz → 10 Hz and body width 32 → 24.

### 10.2 Things the design leaves partly specified

- The down-count. The scratch check (§0.5 a) verified counting up only. Opening the top crease on an intake pulse needs a second, reverse-coupled two-phase path (each crease also loaded by its successor's state, gated by the unfold pulse). Its inequalities are the mirror image of the up-count's, but they have not been checked numerically. Also open: the order of application when an intake pulse and a leak pulse arrive in the same tick (leak first is the current choice). Propositions 4.1–4.2 rest on the count being exact, not on this construction; if the reverse path proves fragile, the ratchet's count can be kept as an exact integer register updated by the pulses, with its creases set from the register. That loses only the lattice form of the need.
- How person sheets for strangers are allocated (on first presence; reclaimed if never seen again within a month).
- Night-pass rates (opening tops, kirigami thresholds) are set by hand at first; they are temperament parameters, not behaviour rules, but are not learned.

### 10.3 Report 24 §7 as switches

| Question | Switch | Settings and effect |
|---|---|---|
| (a) answers she provoked | s_ans ∈ [0, 1] (§4.5) | fraction of his identified answers to her acts that count; echoes never; changes emptying speed, never the number of quanta (Prop. 4.1) |
| (b) liveness | live ∈ {off, floor ℓ_min, strict}; per-person live prior {on, off} | off: a television of him feeds the bond; floor: replays feed at ℓ_min; strict: only correlated answering feeds |
| (c) one relationship changing her with everyone | cross-sheet covering and creep ∈ {0, slow-hardening, free} | 0: person-sheet folds never cover or set body creases; slow-hardening: allowed at a rate falling with relationship age; free. "Undo last night" = restore the snapshot |
| (d) a stranger's warmth | f_str ∈ {0, 0.25, 1} | weight of a non-known person's evidence on the company chain; bond-j chains exist only for known persons |
| (e) may rejection raise capacity | chain extension {off (default), on} | on: a hurt fold on j's sheet adds a crease to the bond-j chain (capped); off: hurt only pins (delays) intake |
| (f) anticipation while sated | {dead zone applies to predicted deficit (default), bounded exception (≤ 1 quantum)} | §4.7 |
| (g) complementing relationships | intake reference ∈ {her own relief display R_b (default), learned per-person relief creases} | default: a pair that answers smiles with non-smiles does not feed through the non-smile; learned: it can |
| (h) deployed temperament | z_temp ∈ {population mean, a chosen participant's code} | the operator's choice |
| (i) budget | lattice width and tick rate (O9) | |
| (j) fallback | own fallback: the Kramers-gated recurrent state (O1); then any shortlisted design | |
| (k) deletion | re-derive {off, on} | on: restore the snapshot before the deleted episode and re-run the nights since; creases whose payload pointers fall in the deleted span are opened with their payload zeroed |
| — | hurt pins intake {on (default), off} | §4.6 |
| — | trusted presence lowers costs {on (default), off} | §4.7 |
| — | set-point shift under chronic lack {off (default), on} | §4.7 |
| — | anchor {not-with-her, refreshed (default); frozen first sessions} | §3.1 |
| — | opening tops in sleep {low rate (default), off} | §5.2 |

### 10.4 What it cannot express

- **Graded, continuous moods without folds.** Anything below a snap is the shape θ inside a well and the margins; a slow continuous drift that never crosses a barrier is held only as creep and margins. If human mood is mostly smooth drift, the lattice spends most of its structure on events that do not happen (O1 tests this).
- **Feelings with no event structure.** Counting and ordering presuppose discrete events; diffuse, eventless states (fatigue that builds without episodes) live only in the rest chain and creep.
- **Ownership labels** (whose feeling is this) are not native: a fold's payload carries content, not origin, apart from which sheet (her body or j's person sheet) it is in.
- **Triads, touch, interoception beyond the motor body** (CD1 X6).
- **Words' meaning beyond their load on the utterance sheets**: the lattice knows what was said only through the frozen encoder's embedding and the spans its folds point to.
- **Unlimited history**: capacity is finite; old shallow folds go first, and kirigami growth is capped.
