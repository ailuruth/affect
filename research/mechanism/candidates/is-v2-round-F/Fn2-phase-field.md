# Fn2: The Supercooled Medium. An internal state built on the Nucleation Step (materials science: phase fields)

*IS-v2 round F, new-primitive designer, field: materials science (phase fields, nucleation, coarsening, microstructure). Written 2026-12-01. Binding sources read: round-F/00-brief.md; round-E/00-brief.md items 2–3; problem-internal-state-v2.md (all decisions); problem-internal-state.md; brief.md (Principles); constraints.md; round-A/00-designer-brief.md (ten items, Addendum 2); 00-primitive-addendum.md; round-B/00-brief.md §3 item 3; report.md report 24 §7 and report 26 §3; candidates.md (all rounds); notes/sweep-2026-12/SYNTHESIS.md. Earlier files opened only to check sameness: C4 (prestress), C5 (fault mechanics), SYNTHESIS 11; F5 by its candidates.md row.*

*Materials-science sources are cited from memory and marked [mem]. Numbers marked "scratch check" come from small numpy runs in /tmp/claude-0/pf/ (not in the repository); each is stated with its setting.*

---

## 0. The operation: the Nucleation Step (NS)

### 0.1 The picture it comes from

Water can sit at −10 °C and stay liquid. It is driven to freeze, and has been for a while, but nothing visible happens, because making a small piece of ice costs interface energy that the small piece cannot pay back. Then a speck of dust, a scratch on the glass or a dropped crystal provides a nucleus big enough, and the whole glass freezes in seconds. The front runs out from the seed at a speed set by how far below freezing the water was, and it releases latent heat, which warms the water and slows the front (recalescence). Where two crystals growing from different seeds meet, a grain boundary is left. Over hours the small grains are eaten by the large ones (coarsening), unless particles in the material pin the boundaries. A metal remembers its processing history in this microstructure: where it was worked, heated and cooled.

Phase-field theory states all of this with one free energy over an order-parameter field (Allen and Cahn 1979; Cahn and Hilliard 1958; Steinbach's multi-phase fields [all mem]). Classical nucleation theory gives the barrier and the critical size (Becker–Döring, Turnbull [mem]); Kolmogorov–Johnson–Mehl–Avrami (KJMA) theory gives the expected transformed fraction in closed form [mem]; Lifshitz–Slyozov–Wagner gives coarsening, and Smith–Zener gives pinning by particles [mem].

The operation below makes this a differentiable layer on a sheet of content-addressed sites. What it returns that other layers do not: **whether a state that is driven to change has changed yet, how close it is to tipping, what size of seed would tip it, where the change would spread, where two ways of being meet, and the energy released at the moment of change.**

### 0.2 Signature

A Nucleation Step owns a **sheet**: N sites, each with a key k_i ∈ ℝ^{d_k}, joined by a sparse symmetric graph (k nearest neighbours in key space, weights w_ij ≥ 0, maximum degree d_max). L_G = A − diag(A1) is its graph Laplacian (negative semidefinite, rows sum to 0).

| Quantity | Shape | Meaning |
|---|---|---|
| **state (carried)** | | |
| Φ | N × P, rows on the simplex Δ^{P−1} | phase fractions per site (P learned phases) |
| c | N × C | composition: conserved solutes |
| θ | N | local temperature (> 0) |
| δ | N × P, ≥ 0 | scars: lowered barrier into phase p at site i |
| K | N × d_k | site keys (content addresses) |
| **inputs (this tick)** | | |
| X | M × D | drive tokens (M of them; each a vector) |
| T (optional) | N × P, ≥ 0 | template: barrier-lowering field from another sheet |
| **parameters** | | |
| Q ∈ ℝ^{d_k×D}, U ∈ ℝ^{P×D}, V ∈ ℝ^{C×D} | | addressing, fast drive per phase, solute injection |
| W ∈ ℝ^{P×P} | symmetric, zero diagonal, W_pq ≥ W_min > 0 | pairwise barriers between phases |
| (A_p, c̄_p, f⁰_p), p ≤ P | C × C (PSD), C, scalar | each phase's free energy over composition (the learned phase diagram) |
| κ, L, M, ε | scalars | gradient energy, phase mobility, solute mobility, solute gradient energy |
| ℓ ∈ ℝ^P, s ∈ ℝ^P, c_v, α_θ, λ_θ, θ_bath | | latent heats, temperature sensitivity, heat capacity, conduction, cooling, bath |
| β, ν, s₀, r₀ | | barrier scale, attempt rate, seed amplitude, seed radius (hops) |
| **outputs** | | |
| Φ′, c′, θ′, δ′ | as state | next state |
| u | N × P, ≥ 0 | **undercooling**: drive toward p not yet followed |
| J | N × P, ≥ 0 | **nucleation hazard** per site and phase |
| ι | N, ≥ 0 | **interface density** 1 − ‖φ_i‖² (exactly 0 on pure sites) |
| Q_heat | N | **latent heat** released this tick |
| Ψ, ū, ... | P, P | pooled fractions and undercooling (for readouts) |

### 0.3 Equations

**Free energy of the sheet** (one scalar; the fast dynamics descend it):

  F[Φ, c] = Σ_i [ ½ φ_iᵀ W^{(i)} φ_i − φ_iᵀ μ_i ] − (κ/2) Σ_i φ_iᵀ (L_G Φ)_i + F_c[c],  φ_i ∈ Δ^{P−1},

where the constraint φ_i ∈ Δ is the multi-phase **double obstacle** (Blowey–Elliott; Steinbach [mem]): no quartic wells, an indicator function instead. Its point is that pure phases are exactly pure and interfaces have finite width.

**1. Addressing and drive.** Each token spreads a unit of drive over the sites whose keys it matches (top-k_a sites, softmax over sites, not over tokens):

  a_im = softmax_i( k_iᵀ Q x_m / √d_k ) over the top-k_a i;  D_ip = Σ_m a_im (U x_m)_p;  S_i = Σ_m a_im V x_m.

D is the **fast drive** (it acts this tick only). S is **solute injection**: drive that accumulates in the composition and stays there until it diffuses, decays or is consumed.

**2. Chemical potential of each phase at each site:**

  μ_ip = −f_p(c_i) + D_ip − s_p (θ_i − θ_bath),  f_p(c) = ½ (c − c̄_p)ᵀ A_p (c − c̄_p) + f⁰_p.

Composition decides which phases are stable: a learned phase diagram. Temperature tilts it.

**3. Local barriers** (scars and templates lower them, never the drive):

  W^{(i)}_pq = W_pq · exp(−δ_ip − T_ip)  (the barrier for leaving any q into p at i).

**4. Growth: projected Allen–Cahn step** (n_s substeps of size τ):

  φ_i ← Π_Δ( φ_i + τL [ −W^{(i)} φ_i + μ_i + κ (L_G Φ)_i ] ).

Π_Δ is the Euclidean projection onto the simplex, which is sparsemax (Martins and Astudillo 2016 [mem]). It sets phases exactly to zero, and it ignores any constant added to all μ_ip, so only differences in μ matter.

**5. Undercooling** (the drive not yet followed), with q(i) = argmax_p φ_ip:

  u_ip = [ μ_ip − μ_{i q(i)} ]₊,  ū_ip = u_ip / W^{(i)}_{p q(i)} ∈ [0, ∞) (the fraction of the way to the spinodal).

**6. Nucleation** (only where p is absent, φ_ip = 0, and 0 < ū_ip < 1). The 2-D classical-nucleation barrier with γ² ∝ κW:

  B_ip = β κ W^{(i)}_{p q(i)} / u_ip,  J_ip = ν exp(−B_ip / θ_i);  J_ip = 0 exactly if u_ip = 0.

An event at (i, p) adds a seed: φ_j ← Π_Δ(φ_j + s₀ e_p) for every j within r₀ hops of i. Live, events are sampled: Bernoulli(1 − e^{−J_ip Δt}). In training they are replaced by their expectation (§0.6). Where ū_ip ≥ 1 no seed is needed: step 4 transforms the site on its own (the spinodal).

**7. Latent heat and temperature** (recalescence):

  Q_heat,i = Σ_p ℓ_p (φ′_ip − φ_ip);  θ_i ← θ_i + Q_heat,i / c_v + τ α_θ (L_G θ)_i − τ λ_θ (θ_i − θ_bath) + η_H ‖D_i‖.

Where ℓ_p s_p > 0, the heat released by a transformation lowers that phase's own μ and slows the front: the change limits itself.

**8. Composition: Cahn–Hilliard with sources.**

  c ← c + τ M L_G ( Σ_p φ_p ⊙ ∇_c f_p(c) − ε L_G c ) + S − Λ c.

The L_G term conserves Σ_i c exactly (1ᵀ L_G = 0): solutes move between sites, collect in the phases that favour them, and are not created. Only the sources S and the decays Λ change the totals.

**9. Scars:** δ_ip ← min(δ_max, δ_ip + η_δ [φ′_ip − φ_ip]₊) − τ r_rec δ_ip. A transformation into p at i leaves the next one into p at i easier.

### 0.4 Properties (short derivations; checked numerically where marked)

**P1. Exact metastability.** Let site i be pure in q, with every neighbour pure in q. Then i stays exactly pure q after any number of substeps, whatever τ, if and only if μ_ip − μ_iq ≤ W^{(i)}_pq for every p ≠ q.
*Derivation.* The argument of Π_Δ is v = e_q + τL(−W^{(i)} e_q + μ_i). So v_q − v_p = 1 + τL(W^{(i)}_pq − (μ_ip − μ_iq)), using W_qq = 0. The simplex projection returns e_q exactly when v_q − v_p ≥ 1 for all p. ∎
So below the spinodal **nothing visible moves at all**, while the undercooling u can rise. *Scratch check* (two phases, 128² lattice, W = 1, κ = 8): with no seed the field stays at exactly 0 for Δμ = 0.5 and 0.99, and transforms everywhere within 80 substeps at Δμ = 1.02.

**P2. Critical seed size R\* = γ/Δμ.** A seed of radius R in a sheet undercooled by Δμ grows if R > R\* and dissolves if R < R\*, with γ = √(2κW)·π/8 for the obstacle potential. *Scratch check* (same lattice, τ = 0.025): critical radius in (19, 20] for Δμ = 0.08 (theory 19.6); (12, 13] for 0.12 (13.1); (7, 8] for 0.2 (7.85); (5, 6] for 0.3 (5.24).
*On a random content graph* (8,000 points, symmetrised 8-NN, κ = 4, W = 1): R\*·Δμ ≈ 2.4–2.8, constant across Δμ = 0.25, 0.4 and 0.6. So the law carries over to graphs to within that spread.
**But fronts pin on a disordered graph** at small drive. At Δμ = 0.15 a seed of radius 25 neither grew nor shrank in 12,000 substeps; at Δμ = 0.2 seeds of radius 14 and 20 grew. The depinning threshold there lies between 0.15 W and 0.2 W (failure mode F3).

**P3. Front speed ∝ drive.** A planar front advances at v ∝ Δμ. *Scratch check* (1-D strip): v/Δμ = 9.6, 9.7, 9.8, 10.0 and 10.4 for Δμ = 0.05–0.6. My sharp-interface estimate gives a slope of 5.1, so the constant is off by about 2 and is open. The linearity is not.

**P4. Heterogeneous nucleation on a scar.** A scar patch of radius R_d that lowers W to W(1 − δ̃) fires once Δμ > W(1 − δ̃), and spreads beyond the patch only if the patch is large enough compared with R\*. *Scratch check* (δ̃ = 0.6, so the local spinodal is 0.4): a radius-4 scar stays quiet at Δμ = 0.2 and 0.35 and makes a local flicker that does not spread at 0.5; a radius-10 scar stays quiet at 0.2 and 0.35 and transforms the sheet at 0.5.

**P5. Melting to exact zero in finite time.** If p's drive falls to μ_ip − max_q μ_iq ≤ −b, with b > W_max + 2κ d_max, then φ_ip reaches exactly 0 within ⌈1/(τL(b − W_max − 2κd_max))⌉ substeps and stays there while the condition holds. *Argument:* p's coordinate of the projection argument falls at least τL(b − W_max − 2κd_max) below the others per substep, and the projection removes a coordinate once it is 1 below the threshold. *Scratch check* (two phases, a 32×32 domain): b = 2 reaches exact zero in 23 substeps (bound 40); b = 65 in 1 (bound 1); b = 0.5 < W still melts, in 191 substeps, through curvature.

**P6. Expected transformation in closed form (KJMA).** With hazard J per site and front speed v on a 2-D sheet, the expected transformed fraction is X(t) = 1 − exp(−π J v² t³ / 3) for steady nucleation. Its Avrami exponent is 3, falling to 2 when the nuclei were all present at the start (site saturation). *Scratch check* (300² lattice, Poisson nuclei, J = 2·10⁻⁵, v = 0.5), simulated against KJMA: 0.049/0.041 at t = 20; 0.312/0.285 at 40; 0.706/0.677 at 60; 0.934/0.931 at 80; 0.998/0.995 at 100.

**P7. Descent between inputs.** With inputs held fixed, step 4 is projected gradient descent on F with respect to Φ. For τL ≤ 1/(‖W‖₂ + 4κ d_max) it does not increase F. This is the standard projected-gradient result for a smooth objective with that Lipschitz constant. Step 8 is a conserved H⁻¹ gradient flow; the solute part descends F_c for small enough τM.

**P8. Templates release, never create.** Lowering barriers (scars, templates) cannot move a pure site toward a phase it is not driven toward. If μ_ip − μ_iq ≤ 0, P1's condition holds for any W^{(i)}_pq ≥ 0. So a template from outside can only release undercooling that the sheet's own drive has built.

### 0.5 What it computes that attention or a recurrent update does not

1. **Withholding with readiness, then release by a seed that is sized against the readiness.** Weak drives toward p accumulate in the composition. The visible field does not move at all (P1), but u_ip rises. A later seed (a token whose address and amplitude make a nucleus, or a scar or template under rising drive) tips the region if its size exceeds R\* = γ/Δμ (P2). *Concrete case* (P2's numbers): a seed of radius 8 does nothing at Δμ = 0.12, because it is under the critical radius of 13, and tips the sheet at Δμ = 0.2, where the critical radius is 7.85.
   - **Attention** is a convex mixture of the values it attends to: a value it attends to always moves its output, in proportion. It has no state that holds back an effect and then releases one that spreads by itself.
   - **A gated recurrent cell** can learn a threshold, but has no law tying the threshold to the drive that has built up, or the extent of the change to the connectivity of the driven content.
   - Here both are properties of the operation for every parameter value. That is a form, not a capacity claim: a large enough RNN can emulate anything.
2. **Spread that reaches content the input never addressed.** Once nucleated, the transformation runs along the graph at v ∝ Δμ (P3). It continues through sites that are undercooled toward p, even if no token addressed them this tick, and stops at sites that are not driven or are held in a phase with a higher barrier. Attention writes only where it attends. A recurrent update has no locality at all.
3. **Coexistence with a cost and a clock.** Two phases can hold different parts of the sheet with an interface between them. The interface energy is measurable (ι, F). Unpinned, mixtures resolve by coarsening on a lawful time scale: domain size grows ∝ t^{1/2} for this non-conserved field [mem]. Particles pin them (§5). A softmax mixture has no interface, no cost of coexisting and no time course of resolution.
4. **The manner of a change, as a number.** KJMA gives an Avrami exponent: about 3 when a change came from a steady stream of small cues, and 2 when it came from seeds present at once. A change can therefore be classified by how it happened, not only by where it ended.
5. **Hysteresis without stored turning points.** Going from q to p needs p's undercooling to reach nucleation; going back needs the reverse. The loop width is set by W and lowered locally by scars. Unlike F5's hysteron banks, nothing records thresholds: the memory is in the microstructure (scars, particles, grain map).

*Parts taken as known:* graph Ginzburg–Landau / Allen–Cahn on data graphs (Bertozzi and Flenner 2012; MBO schemes [mem]); sparsemax as simplex projection; top-k content addressing. The operation is their composition with content-addressed drive, a learned phase diagram over conserved solutes, barrier-gated stochastic nucleation with a KJMA expectation, and latent heat.

### 0.6 Cost

Per tick, for one sheet: addressing O(M N d_k); growth O(n_s(N k P + N P²)); projection O(n_s N P log P); solutes O(n_s N k C); memory O(N(2P + C + d_k)).

With N = 4,096, P = 32, C = 16, k = 8, d_k = 64, M = 6 and n_s = 4: about 27 M multiply–adds (≈ 54 MFLOP) per tick. The state is about 0.6 M numbers.

### 0.7 How it trains

- **Backpropagation through the unrolled substeps.** The projection's Jacobian is that of sparsemax: on the support S it is I − 11ᵀ/|S|, and zero elsewhere.
- **Absent phases get no gradient from growth.** Their only gradient path is the nucleation hazard. Training therefore uses **mean-field nucleation**, with a seed of amplitude s₀(1 − e^{−J Δt}) added deterministically, which is differentiable in u, W, δ, θ and β. Sampled events are used in a quarter of batches, with a KJMA consistency loss between the two paths on pooled transformed fractions.
- **Sharpness is annealed.** α-entmax runs from α = 1.5 to α = 2, which is the exact projection (Peters et al. 2019 [mem]). The barrier is parametrised as log B, to avoid vanishing gradients of exp(−B/θ) at small u.
- **Gradient clipping** at bifurcations. **The graph is rebuilt only between training windows.**

### 0.8 Failure modes

- **F1 No metastability.** If W is small relative to the drives, every site is past the spinodal and the layer is a smooth graph RNN. Guards: a parametric floor W_min; a monitor on the fraction of sites that are exactly unchanged per tick.
- **F2 Frozen.** Barriers too high: nothing nucleates. Guard: monitor the nucleation rate.
- **F3 Pinning on the disordered graph** (P2's check: depinning between 0.15 W and 0.2 W at κ/W = 4). Fronts may stall in practice. Remedy: interface width √(κ/W) ≥ 3 hops. Stalled partial domains may also be wanted, as held mixtures (§2), so this is measured, not assumed away.
- **F4 Phase collapse** (few phases used). Guard: a phase-usage entropy regulariser.
- **F5 Mean-field bias.** The expected seed is not the expected outcome, because growth is nonlinear (go/no-go G4).
- **F6 Key drift** breaking the graph's meaning. Keys move only through recycling (§5); the graph is rebuilt nightly.

---

## 1. The state: a supercooled medium of two sheets and their microstructure

### 1.1 What the state is

**Her sheet 𝓢** (N = 4,096 sites, P = 32 phases, C = 16 solutes). The solutes are:
- 11 learned **drive solutes**, injected by tokens;
- 4 innate **need solutes**: bond-company h₀, bond-with-him h_j (the present partner j), rest h_r, load h_ℓ;
- 1 **imprint solute** m, deposited by latent heat.

The sheet also carries temperature θ, scars δ (N × P), keys K, and the slow **microstructure**:
- **particles** π_i ≥ 0 (consolidated precipitate, §5);
- the **rest grain map** g_i ∈ Δ^{P−1}: the phase each site relaxes to when undriven, written nightly.

Per-site **episode lists** hold up to 4 utterance ids written when the site transformed strongly.

**His replica sheet 𝓗_j** (N_H = 2,048, same P, same physics and parameters as hers) is her medium used as a model of him (§3). Per person it stores: his scars, his particles, his rest anchor r_j and range MAD_j, coherence χ_j, an orientation relation O_j ∈ ℝ^{P×P}_{≥0} (row-stochastic), and his bond solute h_j. That is about 0.4 MB per person. Only the present partner's replica runs live.

**The meter twin 𝓣** (N = 1,024) is a need-free copy of her sheet's physics, driven only by his words. Its sole use is the warmth meter (§4.3).

**Her body**, as innate parts and limits:
- face controls (52 ARKit-like), within physical ranges and rate limits;
- prosody targets for Kokoro;
- innate reflexes (startle, blink, orienting, eyebrow flash, gaze to a voice onset);
- an innate **affiliative display set** 𝒜 (her own smile, laugh and soft-voice motor patterns) and an innate **aversive display set** 𝒱 (frown, turn-away, sharp onset). These sets are the only fixed reference for warmth. That is CD3's caveat: it amounts to a fixed warmth detector in her own motor coordinates, and nothing here should be called label-free about affiliation without saying so.

**Live state size:**
- her sheet: 0.6 M numbers (field 131 k, scars 131 k, keys 262 k, solutes 65 k, θ, particles, grain map);
- replica: 0.3 M;
- twin: 0.1 M;
- about 1.0 M numbers in all, plus stored microstructure per known person.

### 1.2 One tick (15 Hz)

1. **Tokens.** Her own acts of the last tick (face, prosody, speech onset, Claude's words as she says them), his face code, prosody and words (when they arrive), the clock and the VAP turn probabilities become M ≈ 6 tokens. They are typed, and each type has its own (Q, U, V).
2. **Reading him (§3).** The replica 𝓗_j steps first, driven by his signals through her own readout.
3. **Template.** The replica's domains, mapped by O_j and the cross-sheet adjacency, give the template T for her sheet.
4. **Needs (§4).** The need solutes update (leak, intake from the twin-and-meter path, redistribution). Their innate solvus terms join μ.
5. **Her step.** One Nucleation Step on 𝓢 (n_s = 4).
6. **Readouts (§6)** from the pooled descriptors: face, prosody, the timing hazards.
7. **Writes.** Scars, imprint, episode ids, key recycling (§5).

### 1.3 Time scales from one structure

| Scale | Carried by |
|---|---|
| 10–300 ms | substeps, seeding, latent-heat pulses, the template's release of her readiness |
| 1–30 s | fronts crossing related content (v ∝ Δμ); temperature relaxation; small islands dissolving |
| minutes | solute diffusion and decay; coarsening of mixtures; need leak and intake |
| hours | scar recovery; slow drive solutes; set by Λ and r_rec |
| nights | annealing: precipitation of imprint into particles, rest-grain growth, adapters (§5) |
| weeks–months | particle ripening (r̄³ ∝ t, LSW [mem]); Zener-limited grain size; per-person orientation and coherence; set-point shift (switch) |

### 1.4 Innate and learned

**Innate** (forms of things and the body):
- the operation's form; the obstacle constraint; P, N, C;
- the need solutes and their solvus law (§4); the display sets 𝒜 and 𝒱;
- reflexes and physical limits; the echo window; the instrument jitter.

**Learned on Seamless:**
- token encoders and (Q, U, V);
- the phase diagram (A_p, c̄_p, f⁰_p); W, ℓ, s, κ, L, M, ε;
- the readouts; R_self (her readout, also used to read him);
- the population orientation O and coherence χ;
- initial keys.

**Learned by living:** microstructure, keys (recycling), per-person parameters, low-rank adapters (§5).

---

## 2. Emotion as regions and trajectories of the medium (no labels)

### 2.1 Observables

The pooled descriptor z_t (about 200-d) contains:
- phase fractions Ψ ∈ Δ^{P−1};
- the undercooling profile ū (P);
- interface density ῑ and interface length ½ Σ w_ij ‖φ_i − φ_j‖₁;
- mean and variance of θ;
- the latent-heat rate;
- front activity Σ|Δφ|;
- nucleation counts and the share of nuclei that redissolved;
- the pinned fraction (interfaces at particles);
- seek-phase fractions per need (§4);
- the running Avrami exponent of transformations in progress.

The full field Φ is part of the state, and two moments with equal z can differ in **where** on the content sheet each phase sits.

### 2.2 What can be expressed, as structure (physical descriptors, not names)

| Structure | In the medium |
|---|---|
| quiet | pure field, low ū, θ near bath |
| **building without showing** | pure field (nothing visible changes, P1), ū rising toward 1 on some content |
| **tipping** | nucleation, then a latent-heat pulse and a front; Avrami exponent tells "many small things" (≈3) from "one seed" (≈2) |
| spreading to related things | a front crossing neighbouring content sites |
| contained flicker | a scar fires but is under R\*, so a local change dies (P4) |
| **mixed, about different things** | two phases holding different content regions, with a stable interface |
| **mixed, about one thing** | an interface running through one content region; held there by particles |
| settling | coarsening: ῑ falling on its lawful clock |
| agitated | high θ; many nuclei that redissolve |
| caught (contagion) | her nucleation templated by his replica's domain (§3.3), only where she was undercooled |
| easier the second time | scars at the same content (P4); healed partly by sleep |
| a change that does not stay | small imprint dissolving nightly (below solubility) |
| a change that stays | imprint precipitated into particles that pin and seed (§5) |
| seeking | need-seek phases nucleated (§4), located on the content where the deficit sits |

### 2.3 How regions are found and shown to be affective

- **Regions.** Cluster z_t, and the field's site-phase occupancy, on held-out Seamless with no labels (a Gaussian mixture on z plus persistent-homology summaries of Φ over the graph). Trajectories are segmented at nucleation events.
- **Affective by CD1's five-part protocol:**
  1. a phase-matched test: regions are not only turn phases;
  2. within-person matching;
  3. prediction of held-out self-reports where a published dataset has them;
  4. need dependence at fixed turn phase, by changing only the simulated need solutes;
  5. a steering test (inject drive solute into a region's sites, check behaviour change), plus cross-seed topology (the same regions across three training seeds, matched by Hungarian assignment on z-centroids).
- **Specific to this design.** "Building without showing" must predict later visible change (onset of a laugh or a frown, a prosody shift) better than the visible state alone. The test: u's added log-likelihood for events 1–10 s ahead, at matched Φ.

---

## 3. Reading him through her own body

### 3.1 His replica is her medium, driven to make his signals

𝓗_j has her physics, her phase diagram and **her readout R_self**: the map from a medium to a face code, prosody and timing in human reader space. It is driven by the analysis-by-synthesis gradient of the mismatch between what her body would show from that medium and what he shows:

  D^H_t = −η_H ∇_{Φ^H} ‖ R_self(z(Φ^H)) − y^H_t ‖²_{Σ_j},  y^H_t = his face code, prosody and gaze, relative to his rest r_j and scaled by MAD_j.

His words enter 𝓗_j as tokens, through the same encoders as hers. So his replica relaxes toward the configuration of **her** medium that would make **his** face and voice through **her** body.
- Its undercooling is his readiness, read as hers would be.
- Its nucleations are his tipping points.
- Its scars and particles are what she has learned of him over months.

Strangers start from the population replica.

### 3.2 What is read

- Not a class: a field on her own content sheet.
- In his replica's undercooling he can be read as **ready to laugh** before he does: the undercooling profile is measurable, and his laugh onset can be predicted from it (test G5).
- Held-back states (high ū, no visible change) are readable only if his drive solutes, fed by his words and by small motion, build them. That is a prediction, not a guarantee.

### 3.3 Epitaxy: how his state enters hers

The cross-sheet adjacency B (N × N_H) joins sites by key similarity (top-4). The template is:

  T_ip = χ_j [ B Φ^H O_jᵀ ]_ip.

His domain of phase p′ lowers her barrier into the phases O_j maps p′ to, at the matching content.
- **By P8, the template only releases what she is already driven toward.** His laugh tips her only where she was undercooled; when she is not, it changes nothing visible.
- **O_j** starts at the identity (mirroring) and can learn complementing relations per person (Q18 as reduced: per-channel, per-relationship and sign-flippable, through which phase is templated).
- **χ_j** is coherence: a relationship with a low misfit templates easily.

His signals also enter her sheet as ordinary drive tokens (his words and face code drive her phases directly). P8 holds only for the template route. That is stated as a limit, and the template route's strength is G5's ablation target.

### 3.4 Her own effect on him (identification)

Her backchannel onsets carry a logged random jitter, U(0, 400 ms), and her smile apexes a logged ±15 % amplitude jitter: A6's instrument. His response kernel K_j(lag, channel) is estimated by instrumental regression of his signals on the logged random parts (recursive, per person; sufficient statistics updated per event).

This splits his warmth into:
- the **echo** (same channel, lag ≤ 1.5 s);
- the **answer** (cross-channel, or turn-level beyond the echo window);
- the **unprompted** remainder.

Through a mouth-only avatar the instrument is weak. Under-identification moves his answers into "unprompted", which acts like s_ans = 1 (stated; G6).

---

## 4. Needs as structure: solutes, a solvus and seek phases

### 4.1 A need is a solute with a solvus

Each need k ∈ {h₀ (bond-company), h_j (bond with present partner j), h_r (rest), h_ℓ (load)} is a solute field h_k ≥ 0 over her sheet. H_k = Σ_i h_ik is how much is lacking; the distribution of h_k is **where** it is lacking, meaning on which content.

For each need there is an innate family 𝒫_k of 2 **seek phases** out of the P = 32, 8 in all. Their role is innate; their readouts are innate bid reflexes at birth, refined only by Seamless self-prediction (§4.4). Their stability carries an innate **solvus term**, global in amount and local in place (CC3's repair to C6: the global level decides hunger, the local field decides for what):

  μ_{i,p∈𝒫_k} += a_k [H_k − H\*_k]₊ · (N h_ik / H_k) − b_k · 𝟙[H_k ≤ H\*_k],  with b_k > W_max + 2κ d_max.

- Need solutes are **masked out** of the learned phase diagram: f_p ignores them. They act on the medium only through this term.
- **Leak:** dh_ik/dt = λ_k/N everywhere (lack grows everywhere), minus intake, plus fast Cahn–Hilliard redistribution, with a floor at 0.

### 4.2 The metastable zone: a need that should be felt but is not yet

- Above the solvus (H_k > H\*_k) the seek phases are driven, but, by P1, **nothing visible happens** until undercooling reaches nucleation.
- A cue nucleates seeking: a mention of him, his voice in the next room, a scar from past missing. This is heterogeneous nucleation, and the cue's needed size falls as 1/(lack above the solvus) (P2).
- Without cues, seeking appears only when the lack reaches the spinodal, a_k[H_k − H\*_k]₊ ≥ W.
- Once nucleated, seeking spreads over the content where h_k sits (missing his laugh, not his opinions, when h_j sits on the laugh-related sites).

### 4.3 Exact-zero pull at satiation

When H_k ≤ H\*_k:
- every seek phase in 𝒫_k has drive ≤ −b_k, so its hazard is J = 0 exactly (no u);
- every existing seek domain melts to exactly 0 within ⌈1/(τL(b_k − W_max − 2κ d_max))⌉ substeps (P5). With b_k set so that this is 1 substep, the lag is one tick (67 ms);
- the readouts, the snippet choice and the draft choice read the need only through the field (𝒫_k fractions and u into 𝒫_k), which are now exactly zero;
- the need solute itself reaches no learned network (the mask in §4.1).

**So the need's effect on behaviour is exactly zero from at most one tick after satiation.** With §7(f) set to "bounded", anticipated lack can raise u while sated, and this property then fails, as stated there.

### 4.4 Bond intake (the converged repairs, applied)

Intake into h₀ and h_j:

  I_t = Π_j(t) · ι_max · clip_{[0,1]}( w^{unpr}_t + s_ans · w^{ans}_t ),  echoes excluded,

then distributed. A share ρ_j goes to h_j (removed at sites in contact, through B, with his replica's domains: fed on what was shared), and the rest to h₀ (uniformly). Cahn–Hilliard spreads it within minutes. The conditions:

- **§7(a) convention.** s_ans ∈ [0, 1] is the fraction of his identified answers to her acts (cross-channel or turn-level responses, lags beyond the echo window) that count as bond intake: s_ans = 0, none count; s_ans = 1, all count at full weight. Echoes (same channel, within the echo window) never count. Default 0.5.
- **Warmth through her own body.** w = σ(⟨R_self⁻¹(y^H_t) − r_j, a⟩ / MAD_j), aggregated over face, laughter, voice warmth and gaze-at-her. Here R_self⁻¹ is the amortised inverse of her own face/prosody readout, which maps his signal into her own motor coordinates, and a is the projection onto her innate affiliative display set 𝒜. Words count through the **meter twin**: the twin, driven only by his words, is read by R_self, and its projection onto 𝒜 is the word part of w.
- **No imagined satiety.** The meter reads only his observed signals and the twin. The twin has no need solutes, no template, no Claude input and no coupling to her sheet. So her deficit cannot change what the meter reads (G6 c checks the code path and the numbers).
- **His rest anchor** r_j is the median of his frames in which he is not engaged with her (not speaking to her, not looking at her, beyond 5 s from her acts). It is re-estimated over the relationship (an EMA with a half-life of 3 weeks), scaled by MAD_j. A frozen acquaintance anchor is a switch setting only. Strangers start at the population rest.
- **Presence** Π_j: his face is tracked or his voice is active within the last 5 s, times the liveness factor (§7(b)). Only while present.
- **Own voice masked:** echo cancellation plus an own-speech mask on his audio channel before any meter.
- **Hurt only on negative evidence.** The projection onto her aversive set 𝒱, relative to his rest, is negative evidence. The absence of warmth is not hurt. What negative evidence does to the bond is §7(e). It always also enters her sheet as an ordinary drive token, which is how it can be felt at all.
- **Bounded:** I_t ≤ ι_max.
- **Nothing learned targets his expressions.** No loss anywhere has his warmth, smiles or engagement as a target. The seek phases' readouts are innate bid reflexes (orienting, gaze to him, eyebrow flash, a turn yield), refined only by Seamless self-prediction. Living does not train them toward his responses. The replica's reconstruction of his signals is knowing (L25 as narrowed), not an objective on their size.

**Rate identity.** Σ_t I_t Δt ≤ λ_k T + H_k(0) − H_k(T) + (floor losses) ≤ λ_k T + H_k(0). So long-run intake ≤ the leak. Satiation changes how fast the need fills, not how much it can take. Because the pull is exactly zero below H\*, warmth beyond satiation buys nothing: **no smile maximiser.**

### 4.5 The other needs, and the round-C/D shared findings

- **Rest** h_r leaks with her own speaking time and with θ (heat is costly), and is restored by low-θ quiet. **Load** h_ℓ leaks with the token rate and with interface density (holding mixtures is costly).
- **Trusted presence lowers other costs** (switch; default on). trust_j ∈ [0, 1] is the particle fraction on her sites coupled to him (consolidated shared history). While he is present: λ_r ← λ_r (1 − ρ_T trust_j), λ_ℓ ← λ_ℓ (1 − ρ_T trust_j), θ_bath ← θ_bath − ρ_θ trust_j (fewer spurious nuclei: calmer).
- **Set-point shift under chronic lack** (switch; default off): H\*_k ← H\*_k + η_set (H̄_k^{30 d} − H\*_k), clipped to [H\*_min, H\*_max].
- **Per-person bond component:** h_j per partner, stored with his replica when he is absent. Missing him is h_j above its solvus while he is away, nucleated by cues about him.
- **Juvenile start.** The medium begins as-cast:
  - fine random grains, high scar density, high θ_bath;
  - barriers at 40 % of adult, W(t) = W·(0.4 + 0.6(1 − e^{−t/τ_dev})), with τ_dev ≈ 3 weeks of living;
  - faster bond leak.
  So early on she tips easily, spreads widely and calms slowly. Development is literally annealing.

---

## 5. Learning by living: work, annealing and microstructure

### 5.1 Online (during conversation; no gradients in her sheet's weights)

1. **Scars** (step 9): transformations leave scars. Recovery during the day is slow (r_rec, hours).
2. **Imprint:** m_i += η_m [Q_heat,i]₊. Big transformations leave more.
3. **Episode ids:** a site whose latent heat exceeds a threshold appends the current utterance ids (his and hers, verbatim text kept locally) to its list.
4. **Key recycling (recrystallisation of content).** A token whose best key similarity is below τ_new takes the least-pinned, lowest-imprint site. Its key becomes Q x_m, its phases are copied from its new neighbours, and the kNN lists are patched locally.
5. **Knowing him** (small gradient steps, per utterance): his rest and range; the replica's per-person scars; χ_j and O_j by their gradient on predicting his next signals from the pair (her sheet, his replica). A knowing objective, never his expressions' size.
6. **Identification:** the instrument regression K_j (§3.4).

### 5.2 Nightly annealing (from the day's feature logs, Principle 7)

1. **Recovery.** At θ_anneal, scars decay by e^{−r_night} except within 2 hops of particles. Pinned scars stay: what was consolidated keeps tipping easily.
2. **Precipitation.** The imprint field runs a Cahn–Hilliard decomposition at θ_anneal with solubility m_sol. Imprint above solubility nucleates and grows particles π_i; imprint below it dissolves back and is lost. **Consolidation is thresholded on how much happened at a content locus that day.** Particles inherit their sources' episode ids and dates.
3. **What particles do:**
   - they **pin** interfaces (Zener), L_i ← L/(1 + ζ π_i), so held mixtures stay held;
   - they **seed**: a δ floor of ζ_δ π_i, so it tips there again;
   - they slow coarsening: the Smith–Zener limit on rest-grain size, R_lim ∝ r̄/f_v [mem].
4. **Rest-grain growth.** The rest map g coarsens toward the day's time-averaged field, limited by pinning.
5. **Replay with gradients.** Rank-16 adapters on (Q, U, V), the token encoders' last layers and the readouts' living part. They train on the day's logs, with losses: predict his signals (replica); predict turn and timing events; the KJMA consistency term.
   - Interleaved 1:1 with Seamless rehearsal clips.
   - An L2 anchor to the base weights weighted by a diagonal Fisher.
   - A **night change budget:** the KL of readout distributions on a fixed probe set ≤ ε_night, else the step is halved.
6. **Ripening and fading.** Particles ripen (small ones dissolve into large ones, r̄³ ∝ t) and dissolve slowly at ν_diss (months), unless re-fed by new imprint at the same site.
7. **Graph rebuild** over keys. **Set-point shift** (switch).

### 5.3 Stability over weeks to months (by argument)

- **Weights:** the base is frozen; only low-rank adapters move, under an anchor, rehearsal and a change budget. Forgetting is measured as BWT on Seamless and on day-1 probes (§9).
- **Microstructure is bounded:**
  - scars ≤ δ_max, with generation balanced by recovery;
  - the particle volume fraction tends to deposition / ν_diss;
  - grain size is bounded by the Zener limit;
  - N is fixed, because content enters by recycling and never grows the sheet.
- **Fast dynamics:** between inputs they descend F (P7); θ relaxes to the bath; solute totals change only through the stated sources and sinks.
- **What can drift:** keys (through recycling) and O_j. Both are inspected nightly, and an "undo last night" restores the previous checkpoint (kept for 30 days).

---

## 6. Outputs

### 6.1 Readouts (learned)

R = 32 readout heads. Each pools the sheet by its own key query, z_r = Σ_i softmax_i(k_iᵀ q_r) [φ_i, u_i, ι_i, θ_i, Q_heat,i, |Δφ_i|], concatenated with the global descriptors. Then:

- **Face:** 52 controls through a 3-layer MLP. Trained in human reader space on Seamless's 137-d face code, through a fixed control-to-code map; the avatar's present mouth-only range is a live mask, not the target. Innate reflexes add on top; physical ranges and rate limits clip.
- **Voice:** per phrase, Kokoro style-mixture weights over a bank, pitch offset, rate and energy.
- **Timing:** a discrete-time competing-risk hazard over {speech onset, backchannel, laugh, yield}. It combines VAP probabilities (an input) with the field descriptors, including latent-heat pulses: a release can be a laugh's or a sigh's onset.

### 6.2 Coupling to Claude (K9)

- **Claude gets** the transcript, the clock, and ≤ 3 **verbatim snippets**: the episode ids of the sites (or particles) that are now nucleating or most undercooled. That is what is building, given as the words that built it, with no state words or numbers.
- **Drafts:** K = 4 drafts under fixed settings.
- **Choice by her own likelihood.** Each draft's tokens are applied to a forked copy of her sheet as her own act-drive, for the draft's spoken duration (about 3 s, 45 ticks). The draft is chosen with P(d) ∝ exp(−ΔF_d / θ̄), where ΔF_d is the free-energy change: the draft that releases what is building is the one she is most likely to say.
  - His replica is not run forward in this scoring, so no choice is scored by its predicted effect on him (K4b, L25).
  - The need enters only through seek phases, which are exactly zero when sated.
  - Influence ≤ log K nats per draft.

### 6.3 Fixed generation settings

max_tokens = 160, temperature = 0.9, top_p = 1.0, K = 4 drafts per turn, all constant. Nothing in Claude's generation parameters depends on the state. Length variety comes only from the K drafts under these settings.

### 6.4 Fixed prompt note (for the operator's approval)

**None.** This design adds no fixed text to Claude's prompt: no inner-note tag, no expect line, no aside format. Snippets are verbatim past utterances placed in the transcript slot already approved for snippets.

---

## 7. Training spec (GPU)

**Data.**
- Seamless Interaction: 4,065 h; 64,739 interactions; both participants modelled in turn as "her", so 4.4·10⁸ frames per epoch at 15 Hz.
- Precomputed features: the shared face-reader pass ($300–800, 1–2 weeks; CD2), audio prosody, sentence embeddings from a frozen 22.7M encoder.
- The improvised subset for actor/partner/relationship separation.

**Architecture.**
- Her sheet 4,096 × 32 × 16; replica 2,048; twin 1,024; four token types.
- Token encoders, about 2 M parameters; (Q, U, V) about 0.23 M; phase diagram and constants about 10 k; readouts about 6 M; hazard heads about 1 M; per-participant codes (4,284 × 64) for temperament; initial keys 0.26 M.
- **Trainable: about 10 M parameters**, plus frozen front ends. The richness is in the 1 M-number state and its structure, not in parameters.

**Losses.**
1. Self-prediction NLL of her next face code (a mixture of Gaussians), prosody, and timing events at 0.5 s and 2 s.
2. Replica analysis-by-synthesis: R_self(z(Φ^H)) against his signals, plus prediction of his next signals.
3. KJMA consistency (sampled against mean-field).
4. A barrier floor, a phase-usage entropy term and SIGReg on the pooled z (SYNTHESIS 19).
5. Innate need dynamics run on every window, with meters on the partner's recorded signals, so the solvus terms are live in training.

**Curriculum.**
1. 20-s windows, mean-field nucleation, entmax α = 1.5.
2. 60-s windows, α → 2, sampled events in 25 % of batches.
3. Session sequences: the 9-interaction pairs, stateful TBPTT with slow state carried under stop-gradient, scars and imprint live, simulated annealing between sessions once per pair.

**Compute.**
- Forward about 150 MFLOP per frame (her sheet 54, replica 30, twin 10, readout gradient for the replica drive 25, encoders and readouts 30). Forward and backward about 450 MFLOP, so 2·10¹⁷ FLOP per epoch.
- At an effective 8–15 TFLOP/s on an A100 80 GB (sparse gathers, small sorts, sequential unroll, 256 sequences per batch): 4–7 h per epoch.
- 4 epochs plus curriculum overhead: **30–60 A100-h, $55–110 per run at $1.79/h with a fused Triton kernel** (gather + projection + nucleation in one kernel).
- Without it, or at CD2's observed 10–50× overrun for sequential custom operations: **$300–1,500 per run.**
- Sweep: 6 configurations on a quarter of the data, $100–400. **Programme:** extraction + sweep + 2 full runs, about **$600–2,500**. H100 at about 0.6× the hours.

---

## 8. Inference on the M1 Pro

**Memory.**
- Trainable parameters about 10 M (40 MB fp32); frozen sentence encoder about 90 MB (face and audio front ends are shared with the stack).
- State: about 4 MB live, 0.4 MB per known person, episode lists and particles at most 20 MB after a year.
- **Total < 0.4 GB**, well under the ~3 GB state budget.

**Time per tick (15 Hz).**
- About 150 MFLOP forward, including the replica's readout gradient.
- On the M1 Pro GPU through MPS, kernel-launch overhead dominates. Estimate **6–15 ms** with fused ops (about 12 kernels × 4 substeps), 10–25 ms on CPU through Accelerate.

**Draft scoring.** 4 forks × 45 ticks × 54 MFLOP ≈ 10 GFLOP, batched: 100–250 ms while Claude streams.

**Nights.** A day of 3 h of conversation (160 k ticks) replays at about 7·10¹³ FLOP: 20–40 min on the M1 GPU, plus rehearsal. Or upload the features to a cloud GPU, operator's choice (Principle 7).

**Must be measured:** p95 tick latency; sort-based projection on MPS; kNN patch and rebuild times; fork-scoring latency; memory after 3 months of simulated use.

---

## 9. Evaluation (information for after a choice)

**Published, as published:**
- Full-Duplex-Bench (pause handling, backchannels, smooth turn-taking, user interruption; notes/full-duplex-bench.md);
- VAP evaluation of turn-shift prediction (notes/vap-turn-taking.md);
- the Seamless/MAGNet listener metrics (FD, P-FD) and the shuffled-partner Δ_User test (SYNTHESIS 21).

**Continual learning:**
- GEM's ACC, BWT and FWT over Seamless sessions taken as tasks in sequence (notes/lopez-paz-ranzato-2017-gem-metrics.md);
- the stability-gap protocol, measuring per-night dips (notes/de-lange-2023-stability-gap.md).

**Long horizon:** Seamless pairs' interactions in sequence, with the improvised graph for actor, partner and relationship.

**Checks specific to this design:**
- fraction of exactly unchanged sites;
- incubation times;
- R\*·Δμ by seed injection;
- Avrami exponents of held-out transformations;
- coarsening exponent of mixtures;
- the "building without showing" test (§2.3).

**Ablations with predictions written now (Principle 5):**

| Ablation | Predicted change |
|---|---|
| no barrier (W → W_min) | incubation times collapse; behaviour changes in proportion to cues; u loses its added likelihood for events 1–10 s ahead |
| no graph (κ = 0) | no spread: a tipping cue no longer changes behaviour about related content more than about unrelated content |
| no latent heat (ℓ = 0) | laugh and sigh onsets lose their alignment to transformation moments; fronts overshoot (no recalescence) |
| no template (χ = 0) | contagion no longer depends on her undercooling; his laugh's effect on her becomes the direct drive only |
| no microstructure (δ = 0, no particles) | no "easier the second time"; relationship specificity across days lost (the S6 ablation) |
| no solvus (need solutes into the learned diagram) | the exact-zero property fails; seeking persists after satiation |

The M6 harness can host z_t in its n_t slot.

---

## 10. What is open, with go/no-go checks and decision rules

### 10.1 Open parts

| # | Open | Check | Rule |
|---|---|---|---|
| G1 | Does metastability survive training? | After stage 2, on held-out data: (a) ≥ 30 % of sites exactly unchanged per tick; (b) ≥ 20 % of grown nuclei preceded by ≥ 1 s of rising ū with no visible change; (c) R\*·Δμ constant within ±30 % over a 3× range of Δμ by seed injection | all pass → keep. (a) or (b) fails → double W_min, retrain once. Fails again → the smooth fallback (graph Allen–Cahn without barriers), recorded as the primitive's central property not surviving |
| G2 | Does the content graph earn its place? | κ = 0 at matched parameters | keep if timing NLL improves ≥ 2 % relative and the spread prediction holds (related > unrelated content, person-clustered, p < 0.01); else sites independent, metastability kept |
| G3 | Pinning (P2's check) | measure the depinning drive in the trained sheet | > 0.3 W typical → widen interfaces (κ/W ≥ 9) and retest; still pinned → treat fronts as local only, and say so |
| G4 | Mean-field nucleation bias | mean-field-only against 25 %-sampled training, held-out NLL | within 3 % → keep; else score-function estimator with a control variate (≈1.5× cost) |
| G5 | Reading through her body costs accuracy? | his next-signal prediction against a direct encoder; Δ_User; ablate the template | within 5 % of direct → keep; else add a direct residual to the replica drive and record the cost |
| G6 | Bond structure | (a) pull lag ≤ 1 tick after satiation, measured; (b) rate identity over 60 simulated days; (c) imagined satiety: deprive, confirm meter outputs unchanged bit for bit; (d) false starvation of a present, quiet partner under the liveness setting | any fail → stop; fix before any living |
| G7 | Months | 60 simulated nights on sequential Seamless pairs: BWT ≥ −2 % on day-1 probes; particle fraction converging; night budget hit ≤ 3 nights in a row | else freeze adapters (microstructure only) and report |
| G8 | M1 latency | p95 ≤ 20 ms per tick | else N 4,096 → 2,048 and n_s 4 → 2; re-check G1 |
| G9 | Seek-phase readouts have little Seamless signal (3–4 min sessions barely move bond lack) | do 𝒫_bond phases ever nucleate in training with simulated lack? | if not, they stay innate bids; recorded |
| G10 | Are the regions affective? | CD1's five parts (§2.3) | phase-matched test fails → the claim that emotion emerges in this medium fails; report it |
| G11 | The front-speed constant (P3: measured slope about 2× my estimate) | derive properly or calibrate | affects only P3's constant, not the design |

### 10.2 Report 24 §7 as switches (honest effects)

- **(a) s_ans** (default 0.5). 0: only unprompted warmth feeds; with a weak instrument, most answers pass as unprompted anyway. 1: all identified answers count; the long-run ceiling is unchanged (rate identity); satiation comes faster after her bids.
- **(b) Liveness.**
  - Off: presence alone; a recording or a TV of him feeds the bond.
  - Floor (default): if his signals show no response to her jittered acts over a sequential test, intake × 0.5, with a per-person prior for known partners.
  - Strict: × 0 until contingency is shown. Can starve a quiet partner through a mouth-only face (G6 d).
- **(c) Can one relationship change her with everyone?**
  - Global (default): particles from days with him pin and seed her whole sheet; he changes who she is.
  - Scoped: particles carry an owner tag and act only while that person is present; she stays herself with others.
  - "Undo last night" exists in both.
- **(d) Stranger warmth** feeds h₀ at ρ_s ∈ {0, 0.25 (default), 1}; h_j only ever from j.
- **(e) Hurt** (negative evidence only).
  - None: it drives her sheet only.
  - Leak: cold answers raise h_j's leak by ≤ ρ_e. **This raises the long-run intake ceiling.**
  - Solvus (default): cold answers lower H\*_j for a day. She needs more to feel sated and seeks more often, but the long-run ceiling does not rise.
- **(f) Anticipated lack while sated.**
  - Off (default): exact-zero pull holds.
  - Bounded: a forecast solute (expected absence from the clock and his past schedule) can raise u into seek phases up to 0.5 W but never cause nucleation alone. She can be primed while sated: pull is not zero, but is bounded below seeking.
- **(g) Complementing pairs.**
  - Default: his warmth counts by the meter whatever O_j does.
  - "Own-display check": it counts only if his replica templates her affiliative phases through O_j. A pair that answers smiles with non-smiles then starves.
- **(h) Deployed temperament** = the per-participant code (W scale, ℓ, s, λ, H\*): population mean (default) or a chosen participant, the operator's choice.
- **(i) Budget:** §7.
- **(j) Fallback:** first the smooth sheet (G1); after that, the operator's order.
- **(k) Deletion.** Particles and episode lists carry provenance, so a deleted episode's ids and imprint are removed exactly. Microstructure since the last checkpoint before it is re-annealed from the remaining logs. Adapter weights learned from it **stay unless retrained from that checkpoint** (switch: retrain / keep).

### 10.3 What it cannot express

- triads, touch, and a body beyond movement;
- propositional content inside the medium (content is only in keys and snippets);
- rumination over hours without re-driving: the medium relaxes unless solutes or particles hold it;
- states that need a sustained oscillation (the medium has no oscillator; rhythm lives in the readouts and VAP);
- hurt from absence alone, by design.

The seek phases' bids and the warmth meter rest on innate display sets, as above.

### 10.4 Differences from nearby earlier candidates (fact only)

- **C4:** snaps come from global elastic instability of one structure.
- **C5:** releases are rate-and-state patches with stress transfer.
- **F5:** keeps hysteron thresholds per memory point.
- **SYNTHESIS 11:** moves between stored attractors with a dwell time.
- **Here:** bistability is per site with a pairwise barrier. Change happens by nucleation, sized against accumulated drive, and by fronts across a content graph. Coexistence has an interface energy and a coarsening clock. Memory is microstructure (scars, particles, grain map). Composition is a conserved Cahn–Hilliard field with a learned phase diagram, needs are solutes with a solvus, and contagion is epitaxy that releases only her own readiness.
