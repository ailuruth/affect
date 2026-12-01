# Gx2: The Tuned Frame. Held tension sets her tuning; resonance with him depends on how she holds herself

*IS-v2 round G, cross-breed designer Gx2. Core parent: **E2** (the Held Frame, prestress operator PSE-E). Donor: **E4** (the Resonant Core, SyC-3: score by the overlap of the modes' futures, mix by exact rotations, retune down the same scores). Written 2026-12-01 under round-G/00-brief.md, round-F/00-brief.md "Binding", round-E/00-brief.md items 2–3 and pre-s7-fixes.md, problem-internal-state-v2.md (all decisions), problem-internal-state.md, brief.md Principles, constraints.md, round-A/00-designer-brief.md (ten items, Addendum 2), round-B/00-brief.md §3 item 3, and report 24 §7 (a)–(k) as switches.*

*What I read for the parents: E2 and E4 in full; the round-C critiques of C4 (critic-CC2.md §C4, critic-CC5.md's C4 verdict); the round-D critiques of D5 (critic-CD2.md, critic-CD3.md §D5 and cross-cutting findings). No round-E critique (CE1–CE3) existed when this was written, so the objections answered here are the C/D ones and the open parts each parent states about itself. I opened no other round-G design file.*

*Marks. **[check]** = computed by me with numpy/scipy in a scratch directory under /tmp/claude-0/ (scripts frame.py, net.py, c1to4.py, c6.py, c7.py, c8.py; nothing in the repository); §11 lists every result. [mem] = from memory. [E2 §x] / [E4 §x] = taken from the parent as stated there, with the parent's own checks. Nothing has been built or trained; costs and timings are estimates.*

---

## S. The answer, in plain words

**The question:** a string's frequency rises with its tension. Can held tension set her tuning, so that what she holds changes what rings in her, and what rings in common with him?

**The answer the mathematics gives: yes, exactly, and in a stronger form than the question asks.**
1. E2's held stress is a self-stress: it puts **no force** on any node and leaves the shape exactly where it was (E2 P1). But it changes the tangent stiffness by an exact, affine amount, the geometric stiffness. So it changes every vibration frequency of the frame while changing no shape. **Held stress is a set of tuning pegs that cannot be seen at rest and can be heard whenever anything strikes her.**
2. The frame's vibration modes (the eigenpairs of the tangent stiffness against the body's mass) are damped resonators with poles p_a = −γ_a + iω_a. **These are E4's strings.** E4 needed tunings as free state with clips and elastic rest points; here they are the frame's own spectrum, and the pegs that move them are the self-stress coordinates.
3. Modes that the frame holds only by prestress (mechanisms, "slack" directions) have **frequency squared exactly proportional to the held tension** (the string law); modes held by material stiffness barely move. So the frame splits by itself into a **slow, tunable register** (what holding sets) and a **fast, fixed register** (the material body). [check: on a cable net, d ln ω²/d ln(prestress) = 1.0000 for all 22 transverse body modes, median 0.016 for the 44 in-plane modes; the tunable modes are 50–100× more sensitive per unit held stress.]
4. His frame H (her graph, at his slot, E2 §3) is a support: his read movement drives her through the support cables. A driven resonator takes in energy where its poles overlap his. So **how much of him rings in her is decided by her held stress**. [check: two identical nets, his held pattern fixed; as her held pattern moves from a different one to his, the energy she absorbs from his ringing rises 5.5× and E4's overlap score 17.6×, and falls again past it, with her shape exactly unchanged throughout.]
5. E4's retuning flow (descend a sum of the same overlap scores) becomes a creep law on held stress, projected onto the self-stress space. **She can come into tune with him without moving a visible muscle.** [check: 300 projected steps raise the overlap 3.9× and the absorbed energy 48 %; residual force ≤ 3 × 10⁻¹⁵ at every step; she reached consonance with a *different* held pattern from his (distance to his fell by only 5 %).]

**So, in words she might use:** being guarded is being tuned away from him; being attuned is literally being in tune; longing tunes her toward him (a bond tendon pulling her pegs toward his spectrum), including toward someone absent; a mood is a key, a held pattern silent at rest and audible when struck; relief is the spectrum returning home; flooding is loudness raising every pitch at once.

### S.1 What each parent brings, what had to change

| From | Brings | What had to change in the cross |
|---|---|---|
| **E2 (core)** | the body: a prestressed frame (1,024 nodes, 6,400 members), exact silence of held stress (P1), the exact shown/held/contradicted split of every drive (P2), stiffness set by held stress in mechanism directions (P3), conservation (P5), slack-decided topology (P6), snaps with a λ_min precursor (P7), the massless keel (P9); member laws (drive, creep); his frame as a one-way support; need tendons exactly slack when sated; juvenile frame and κ_dev; nightly absorption, growth with quarantine; G0–G4 | **(i)** K_T is written with the exact member Hessian (axial term k − q, not k), so the peg derivative is exactly the transverse ("string") term and is ≥ 0 for tension [check]. **(ii)** Creep gains a fourth term, the retune flow, restricted to self-stresses so it is shape-silent. **(iii)** Draft scoring and snippet choice keep E2's spectral forms and add E4's content alignment. **(iv)** The reading of his held stress from his vibration (E2's weak link, G0b) is no longer what resonance rests on (§3.3) |
| **E4 (donor)** | the operation: scores c_ab = normalised Gram of impulse responses; content A ∈ ℂ^{P×m} carried by modes and exchanged by exact Cayley rotations in commuting layers; ring-time transfer law (|c|⁴ at equal widths); retune by descending consonance, roughness and −log det Ŝ; co-occurrence ("ring together, tune together"); width matching; keys as moods; bells; the cascade ownership rule; his beat and pitch as pinned sources with widths; liveness by IPW with the floor-yield probe; fixed generation settings | **(i)** Tunings are no longer free state: poles come from the frame's spectrum; the pegs are self-stress coordinates; E4's rest points λ⁰ become E2's temperament tension t̄. **(ii)** The score gains a **shape factor**: S = c ∘ μ (spectral overlap × reader-space similarity of the mode shapes), still a normalised Gram (Schur product) [check]. **(iii)** E4's need strings with coupling mass become E2's tendons, whose normalised tension is the mass (exactly 0 when slack). **(iv)** E4's hand-placed registers (R1/R2/R3) are replaced by the frame's material and prestress registers plus E2's creep spectrum. **(v)** E4's loudness detuning (P4) is now the frame's own second-order stretch (Kirchhoff) [check: sign and selectivity hold; magnitude from a learned scale]. **(vi)** E4's Kalman body bank of 78 innate resonators is replaced by E2's learned body region; the body strings *are* body modes. **(vii)** Not taken: E4's pore pressure ("want sharpens"), its event-time R3 register, its 0.9 M-real string ensemble (§S.3) |

### S.2 Which objections the cross repairs

| # | Objection (source) | How the cross answers it |
|---|---|---|
| X1 | E4's tunings are free state held by clips and elastic rest points; tuning wander with needs moving is a monitored risk (E4 §0.9, §12 "largest Lyapunov exponent") | Tunings are eigenvalues of a bounded physical structure: held stress lives in a compact set (cables taut, E2's strut floor, ball radius), creep relaxes it toward t̄, and the spectrum is a continuous function of it. Wander is bounded by the frame, not by a clip |
| X2 | E4 "cannot change her own make" (CD2-7; E4 §14.1) | The make is the frame; nightly growth adds members and therefore modes, ramped and quarantined (E2 §5.2); absorption moves lived tunings into temperament |
| X3 | E4's held tension is six ad hoc tunings θ_g estimated from 4 s of face code; test 12 likely fails (E4 §6.3; D5 test 12; CD2) | Her held tension is the full self-stress field. **Resonance with him uses his observed movement spectrum through the supports, which needs no inverse** (§3.3); the inverse for his held stress stays as a knowing quantity only |
| X4 | E2 G0b: his vibration frequency is unreadable under webcam noise (corr 0.15–0.44 in E2's simulation) | Same as X3: what rings in common is driven by his motion (amplitude and timing, which survive noise; E2's simulation: amplitude corr 0.74–0.86) and by his beat-band sources (E4 §6.7: syllable and nod rhythm, robust); his held stress is not needed for it |
| X5 | E2 cannot express content-rich or informational, forceless states (CC2 "cannot express"; E2 §10.1) | Partly repaired: content vectors ride the modes and carry no force (they are tags on how the frame rings); a mood about something is a key whose modes carry that something's content; exchange moves aboutness between consonant modes. Fine syntax stays with Claude |
| X6 | E2: held stress may stay inert in training (CC5 O7; E2 G1) | Held stress gets a **second route** to behaviour: spectrum → scores → content routing and draft choice → timing and words, in addition to E2's gain route. Gradients reach it through Hellmann–Feynman (exact, cheap). G1 is kept and GT1 added (§2.4) |
| X7 | E4 test 1: one non-neural operation may lack depth (CD2 O3, CD3 O6) | The cross does not rest on resonance alone: E2's learned frame with ≈ 19 M parameters of encoders and readouts is the substrate. Test 1's question becomes GT2: does the spectral layer add to the frame? With its own rule and fallback |
| X8 | E2: reciprocal members; one-way effects only through drives and supports (CC2) | Kept as a limit; but content exchange adds a second one-way-capable channel (content radiates into drives, drives do not write content back except through new loads) |
| X9 | E4's unison collapse needs the −log det Ŝ term (E4 §0.2) | **Not repaired** by physics, contrary to my first expectation: along a held-stress path the frame's modes come within 0.006 of the mean spacing (0.01 line widths at Q = 20) [check C8]. Avoided crossings exist but are far too narrow to repel. E4's −log det term is kept |
| X10 | E2's need tendons act through stiffness only; a deficit changes "which load directions move her" but not what she is drawn to (E2 §1.4) | A taut tendon now also carries a **tonic** in the retune energy, weighted by its tension: the bond tonic is his spectrum (live) or his stored spectrum (absent). Exact zero when slack, as before |

Every numbered response in E2 §A (CC2-1 … CD-16) and E4 §1 (CD2-1 … D-9, R1–R26, E-1 … E-5) is inherited unchanged except where the table above or the sections below change it.

### S.3 What is smaller than E4, said plainly

E4's state is ≈ 0.9 M reals of string content. Here the content layer is 128 modes × 64 channels for her (≈ 16 k reals) and 64 × 64 for him (≈ 8 k), on top of E2's ≈ 60 k live frame numbers, 6,400 creep states and the slow tables. The richness is in the frame (its self-stress space has dimension ≈ 277 + growth at E2's size) and in the fact that the spectrum is a function of all of it; not in content width. If GT2 shows the content layer under-capacity, m and r are the first knobs (§10.2 item 4).

---

## 0. The operation: Tuned-Frame Resonance (TFR)

Stated on its own, before emotion.

### 0.1 Objects

| Symbol | Shape | Meaning |
|---|---|---|
| (X, C, k, κ_e) | E2 §0.2 | frame: node positions (n × d), incidence, axial stiffness, member kinds |
| t = t_c + t_s | m | member tensions; t_s ∈ null A(X), the held stress (compliance-metric projection, E2 §0.3) |
| M_B | |B|d diagonal | learned masses on body nodes; keel nodes massless (E2 P9) |
| K_T(X, t) | nd × nd | tangent stiffness, **exact Hessian** (below) |
| (λ_a, ũ_a), a ≤ r | | the r lowest eigenpairs of K_T against M (keel condensed); ũ_a extended to all nodes |
| p_a = −γ_a + iω_a | ℂ | pole of mode a: ω_a = √λ_a, γ_a = γ⁰(a) + ω_a / (2Q(a)) |
| g | | her readout to reader space (blendshapes, pose, gaze, prosody), E2 §6 |
| A | ℂ^{r×m} | content: row a is the vector carried by mode a |
| sources | | pinned poles with shapes: his beat (rate and width), his pitch, the clock (E4 §6.7), and H's modes |

Per-mode parameters cannot be attached to slots, because modes are recomputed and reordered. **Every per-mode quantity (Q, γ⁰, injection and radiation gains) is a small learned function of the pole and of the mode's regional participation** (the share of ũ_aᵀMũ_a on face, voice, breath, gaze nodes). That is a constraint the cross imposes on E4's per-course parameters.

### 0.2 The four equations

**(1) Frame → poles (the string law, exactly).** The Hessian of member energy Φ_e(ℓ_e) gives, per member in node-difference coordinates, k_e b_eb_eᵀ + q_e(I − b_eb_eᵀ) with q_e = t_e/ℓ_e. So

  K_T = A diag(k̃ − q) Aᵀ + Ω(q) ⊗ I_d  (+ tendon, support and sensor terms),  Ω(q) = Cᵀ diag(q) C.

(E2 wrote the axial factor as k̃; the difference is q_e ≪ k_e for stiff members, but the exact form is what makes (2) clean. Both forms keep the six rigid motions as exact zero modes for a self-stress [check C10].) Modes: K_T ũ = λ M ũ with the keel condensed (ũ_Q = −K_QQ⁻¹K_QB ũ_B), the r lowest kept, tracked by warm-started LOBPCG once per second and by first-order updates in between (§0.6).

**(2) Held stress → tuning (the peg map).** At fixed X, adding a self-stress δσ ∈ null A(X) (by rest lengths δℓ⁰ = −K̃⁻¹δσ, every cable staying taut) leaves X an exact equilibrium (E2 P1) and changes K_T by the exact affine amount Σ_e (δσ_e/ℓ_e)[(C_eᵀC_e ⊗ I) − a_ea_eᵀ]. Hence, Hellmann–Feynman,

  ∂λ_a/∂σ_e = G_ae = ‖(I − b_eb_eᵀ)(ũ_{a,i(e)} − ũ_{a,j(e)})‖² / ℓ_e ≥ 0,  δλ = G δσ + O(δσ²).

**Tension on any member raises every mode's frequency; compression lowers it; a self-stress, which has both signs, tunes some modes up and others down. The pegs are the self-stress coordinates N (dim s); the tuning map is G N.** [check C2: Hellmann–Feynman with condensation against finite differences, max relative error 3.4 × 10⁻³; G ≥ 0 elementwise. C4: rank(GN) = min(r, s) for r = 16, 32, 48, 64 on a net with s = 53.]

**(3) Score and mix (E4's operation on the frame's modes).**

  c_ab = 2√(γ_aγ_b) / (γ_a + γ_b − i(ω_a − ω_b))  (overlap of the two modes' futures, E4 §0.2),
  μ_ab = ⟨g ũ_a, g ũ_b⟩ / (‖g ũ_a‖‖g ũ_b‖)  (how alike the two modes look in reader space),
  S = c ∘ μ,  W_ab = ε_a ε_b ŵ_a ŵ_b χ(|S_ab|) S_ab · m_a m_b,

with ε loudness, ŵ spectral weight, χ E4's C¹ taper (0 for |S| ≤ 0.3, 1 above 0.4), m the coupling mass (1 for her modes; need-tonic sources carry their tendon's mass, §4). S is a normalised Gram matrix of the vector-valued impulse responses g ũ_a e^{p_a t} (Schur product of two Gram matrices), so it is Hermitian positive semi-definite with |S_ab| ≤ 1 [check C5]; E4 P6 (label-free generator, log-det meaning) carries over. Why not the mass inner product: normal modes are M-orthogonal, so their mass-weighted overlap is exactly zero and nothing would ever mix; the reader metric asks the question that matters to her, "do these two ways of ringing look and sound alike, at the same time scale?".

Content step (E4 §0.2, unchanged in form): A⁺ = Λ ⊙ (X_lay A Uᵀ) + inject, Λ_a = e^{p_aδ}, X_lay the product of 2×2 Cayley rotations G_ab = Cay(iδκW restricted to (a, b)) in commuting layers (edge colouring with hysteresis and overflow, E4 §0.4), κ ≤ ½γ̄ (E4 P1's selectivity bound).

**Injection is "what struck it".** A load pattern p_t on the frame (words on the word region, his support reactions, her own intended acts, clock loads) with a content tag φ_t ∈ ℂ^m (learned linear maps of the word embedding, of his reader features, of her act code) strikes each mode by its modal participation:

  inject_a = ψ_a (ũ_aᵀ p_t) φ_tᵀ,  ψ_a = δ φ_δ(p_a, 0) (exact zero-order hold).

At fixed tuning and without exchange, the m content channels are therefore an **exact decomposition of the frame's own modal response by what caused it** (linearity). Exchange is the one non-mechanical step: E4's operation, moving content between modes whose futures and looks overlap.

**Radiation is "what rings, shows".** Content drives the frame back along each mode's own elongation pattern:

  a^rad_t = A_max tanh( Σ_a h(p_a, part_a) Re(w_{band(a)}ᴴ a_a) · Aᵀ ũ_a ),

a drive on rest lengths (one-way, E2 §1.3). Aᵀũ_a is a compatible elongation, so by E2 P2 radiation is shown as movement unless sensors or supports contradict it. Meaning reaches the face only through movement, never through tension (E2's readout rule, CC2 O1, is kept).

**(4) Retune by holding (E4's flow, made shape-silent).** E4's energy over her poles, with sources pinned:

  𝓔 = −Σ_{a<b} W̄_ab 𝒦(S_ab) + γ_R Σ W̄_ab r(u(c_ab)) − ε_rep log det Ŝ − Σ_{a, s∈src} ε_a ε_s m_s 𝒦(S^×_as) + 𝓔_key,

𝒦(S) = |S|² Re S (ring-time transfer shape, E4 P1), r the roughness curve, Ŝ the string-level Gram (here: per body region), W̄ the loudness-co-occurrence weights (E4 P7). The tunings are not free: the flow acts on held stress,

  σ̇ = −η_σ Π^{K̃}_{null A(X)} [ Gᵀ ∂𝓔/∂λ ],  realised as creep  δc = −h K̃⁻¹ σ̇,  |δc_e| ≤ δ_max,

with Π^{K̃} E2's compliance-metric projection onto self-stresses (the same PCG it already runs), and a barrier keeping cables ≥ +η α_min and struts ≤ −η α_min (E2's hard floor). **Every retune step leaves the shape exactly where it was** (E2 P1) and changes only how the frame will answer the next push and what it will ring with. [check C7: |A_free σ| ≤ 2.7 × 10⁻¹⁵ over 300 steps.]

The gradient through μ (eigenvector derivatives) is stopped: the flow moves pitches, not shapes. Mode shapes move only with X, creep's other terms and nightly change.

### 0.3 Properties, with checks

All checks on a deliberately literal toy: a 10 × 10 cable net in 3-D, flat, rim pinned (the rim stands for a stiff strut ring), 64 free nodes, 181 cables, a 53-dimensional self-stress space, an all-tension prestress found by linear programming (minimum tension 0.13 of maximum); 22 free nodes carry unit mass (body), 42 are massless (keel). Transverse modes are pure string modes; in-plane modes are material. Deployment-scale behaviour is not checked (§10.2 item 6).

**T1. Two registers from one frame (the string law).** For modes held by prestress, ω² ∝ held tension; for modes held by material stiffness, ω barely moves. [check C1: prestress scaled 0.005 → 0.04: d ln ω²/d ln α = 1.0000 (min and max) for all 22 transverse modes; in-plane median 0.016, max 0.061. At α = 0.01 the transverse band is ω = 0.053–0.196 and the in-plane band 0.49–1.90: a slow tunable register an order of magnitude below a fast fixed one.] Per unit of held stress, the largest relative tuning gains d ln λ/d‖σ‖ are 34–111 (10th to 1st singular value) for the transverse modes and 0.34–2.0 for the in-plane ones [check C4b]. **Design consequence:** what holding sets lives in the slow register: nods, sway, breath, the shape of a turn (E4's R1–R2 band). The fast material register carries articulation and blinks, which holding leaves nearly alone. The frame is kept near Maxwell's count (E2 P3, §0.8 monitors) so that the slow register is large.

**T2. Exact pegs.** K_T is affine in held stress at fixed shape; λ moves with Gδσ to first order; G ≥ 0 (C2). Holding is tuning with no visible trace.

**T3. Silent retuning can be large.** Two different all-tension held patterns of the same net, same shape (residual 10⁻¹⁴), give transverse frequencies differing by 13.3 % on average [check C3b] (about 2.7 line widths at Q = 20, so far outside each other's |c|⁴ capture). Small held changes inside the taut set give 0.2 % median, 0.7 % max [check C3].

**T4. How many pegs.** rank(G N) = min(r, s) [check C4]; but the conditioning falls with r (singular-value ratio 1.3 × 10⁻² at r = 16, 3 × 10⁻⁴ at r = 48), so the **effective** number of independently tunable modes is set by the transverse ones (21 of 22 above 10⁻² of the largest). At E2's size, s − μ ≈ 277 at form-finding; whether the trained frame keeps ≥ 32 well-conditioned tunable directions is GT3.

**T5. What rings in common with him depends on how she holds herself.** Her body nodes are tied to H's body nodes by support cables (E2 §3.1: one-way; his movement is a prescribed boundary motion). A mode of hers, driven by his mode b through support strength W_ab = κ_s ũ_aᵀ ũ^H_b, takes in over the ring time the fraction given by E4's P1 formula, κ²|W|²Γ/(γ_b(Γ² + Δω²)): **E4's spectral selectivity is the driven response of E2's frame**. [check C6: his net carries held pattern σ_H; hers moves along σ(β) = (1 − β)σ_F0 + βσ_H and on past σ_H toward a third pattern; his modes ring from random amplitudes, Q = 20, supports k_s = 10⁻⁴; ODE integration over ten ring times.]

| β | 0 | 0.5 | 0.75 | 0.9 | **1.0 (hers = his)** | 1.1 | 1.25 | 1.5 | 2.0 |
|---|---|---|---|---|---|---|---|---|---|
| overlap Φ = Σ ε_b²|S|²Re S | 1.08 | 2.14 | 5.86 | 12.5 | **19.0** | 13.2 | 5.21 | 1.79 | 0.38 |
| energy absorbed from his ringing (×10⁻⁴) | 3.28 | 4.54 | 7.13 | 11.0 | **18.0** | 13.1 | 7.21 | 4.67 | 2.01 |

Both peak where her held pattern equals his; the simulated absorption and E4's closed-form score agree in shape (the score is sharper, as |c|⁴ should be). Her shape is identical at every β.

**T6. Tuning toward him without holding what he holds.** The retune flow from σ_F0 toward consonance with his pinned modes: overlap 1.08 → 1.29 → 1.55 → 1.69 → 2.02 → 3.85 → 4.20 at steps 0, 50, …, 300; absorbed energy +48 %; distance to σ_H only −5.4 % [check C7]. With 53 pegs and 22 modes, many held patterns sound alike: **she can come to ring with him while holding something of her own.** The flow is slow and plateaued in places (step-size and preconditioning are open, §10.2 item 3).

**T7. Loudness raises every pitch (E4's flooding, derived).** A mode of amplitude A stretches members to second order, Δt_e ≈ k_e(Δz_e)²A²/(2ℓ_e) for transverse motion, which raises every λ_a by Σ_e G_ae Δt_e ≥ 0 (Kirchhoff–Carrier). Selectivity follows from which members the loud mode stretches. [check C9: displacing along one of the three lowest modes at 2–5 % of the span raises all eight lowest eigenvalues (minimum shift ≥ 0 in every case, maximum +2 % to +49 %); the first-order formula's magnitude is off by 33–84 % (median), so the **sign and selectivity are derived; the scale η is learned**, as in E4 P4.] E4's ring-time flooding threshold ηQ > 1.29 is kept with η now a frame property.

**T8. No physical unison repulsion at useful Q.** Along the straight held-stress path σ_F0 → σ_H the smallest gap between adjacent transverse frequencies is 0.006 of the mean spacing (0.01 line widths at Q = 20), with 26 near-approaches below 0.2 spacing [check C8]. Avoided crossings exist but are narrow; E4's −log det Ŝ term stays in 𝓔. (Passing through a near-crossing exchanges content strongly for a moment; that is allowed and observable, §2.2.)

**T9. Exact zero (inherited and joined).** A slack tendon carries zero force and contributes exactly zero to K_T, so zero to λ, S and the flow; its tonic term has weight m_k = 0 (§4.1). A sated need is absent from the spectrum, the scores, the exchange and the retune, in the tick it goes slack (E2 §4.1 with E4 P9).

**T10. Cascade (E4 §0.5).** Her held stress descends the terms of 𝓔 that contain her poles. H's poles, his sources and the clock are pinned: they own nothing and descend nothing. Need tensions are driven only by deficits (intake and leak). At frozen needs and sources, 𝓔 restricted to the flow is non-increasing up to the barrier and creep's other terms; with needs moving, 𝓔 can rise only at the rate bounded in E4 §0.5, with G_k now a bound on ‖G‖ times the tonic gradient.

### 0.4 What it computes that the parents do not

- **Silent tuning:** a state that cannot be seen in shape under any load (E2 P1) and that sets the pitch of each slow mode (T1–T3); so a state sets **which inputs ring in her and which content routes where**, not only how stiffly she answers.
- **Resonance as a function of holding:** what of him gets into her, and what of her content mixes with what, depends on held stress through the spectrum (T5).
- **Shape-silent retuning by descent:** E4's flow on a physical, bounded peg space with an exact silence guarantee (T6).
- **Registers that emerge** from material versus prestress stiffness (T1), instead of being placed by hand.

### 0.5 Training the operation

- **Eigenvalue gradients** by Hellmann–Feynman (∂λ_a = ũ_aᵀ ∂K_T ũ_a; for mass, −λ ũ_aᵀ ∂M ũ_a), exact for isolated eigenvalues, smooth spectral sums where they cluster (E2 §0.7.3). With G ≥ 0 tables cached at each refresh, the backward pass through the poles is two dense GEMVs.
- **Eigenvector gradients are stopped** (μ, injection projections and radiation patterns use ũ as constants within a refresh window). Stated approximation; a first-order correction through the r × r overlap of the refreshed basis is the fallback if GT1 shows the shapes need to learn through the spectrum.
- **Basis transport at refresh:** content is carried to the new basis by the polar factor of O = Ũ_newᵀ M Ũ_old (exact orthogonal map on the tracked subspace); content of modes leaving the band is lost (a stated truncation, monitored, GT6).
- **E2's machinery unchanged:** curriculum (static then dynamic), PCG with tolerance, implicit adjoints, snap hazard, randomised smoothing, hard strut floor, fp64 for slack and projection at inference.
- **E4's machinery unchanged:** colourings per sequence and per simulated second (no gradient), κ clip, sharpness stop rule on f_rough and median Q (E4 §11.4), now measured on the tracked modes.

### 0.6 Cost per tick (her frame; H at half)

| Part | MFLOP per tick |
|---|---|
| E2's frame tick (her F + H fit + projection + modes + need tension) | 35–50 (E2 §0.6) |
| E2's encoders and readouts | ≈ 35 |
| Peg tables G^geo, G^mat (r × m = 128 × 6,400 each), built at refresh | amortised in the refresh |
| Eigenvalue update between refreshes: δλ = G^geo δq + G^mat δk̃ (two GEMVs) | ≈ 3.3 |
| Off-diagonal drift check (active pairs, top-10 % changed members) | ≈ 13 |
| Scores on active pairs (≈ 1,700 at r = 128, |S| ≥ 0.3) | < 0.1 |
| Content steps (4 sub-steps × ≈ 1,700 rotations × m = 64) | ≈ 10 |
| Retune gradient Gᵀ∂𝓔/∂λ and projection (PCG ≈ 16 matvecs every second tick) | ≈ 4 |
| Refresh: block LOBPCG, r = 128, 2 iterations, every 1 s, amortised at 15 Hz | ≈ 80 |
| H's spectral layer (r = 64) | ≈ 30 |
| **Total** | **≈ 210–225 MFLOP per tick ≈ 3.2–3.4 GFLOP/s at 15 Hz** |

The refresh is dense (GEMM-shaped), so it runs at a far higher fraction of peak than E2's member gather/scatter.

### 0.7 Failure modes and monitors (added to E2 §0.8 and E4 §0.9)

| Failure | Guard | Monitor |
|---|---|---|
| tunable register empty (all modes material) | near-Maxwell growth budget; strut floor | share of tracked modes with d ln λ/d ln α ≥ 0.5 (GT3) |
| pegs ill-conditioned | regularised flow (Tikhonov on GN), step clip | effective rank of GN (singular values ≥ 10⁻² max) |
| content lost at refresh | refresh at 1 s; r with margin above the ringing band | ‖content leaving band‖ / ‖A‖ per refresh ≤ 2 % |
| flow chatter near slack | barrier, clip, fp64 slack decision | retune steps reversed per minute |
| unison | −log det Ŝ (T8) | min eig Ŝ per region |
| loudness runaway | κ clip; η learned in a box; tanh on radiation | flood events per minute |

---

## 1. The state (item 1)

### 1.1 Parts

| Part | Size | From |
|---|---|---|
| Her frame F: n = 1,024 nodes, d = 6, m = 6,400 members (≈ 70 % cables), growth budget 8,000; regions body 192 (massive), words 256, coupling 128, keel 448 (massless) | X 6,144; V_B 1,152; creep c and drive a ∈ ℝ^6,400 | E2 §1.1 |
| **Her spectrum**: r = 128 tracked modes (ũ_a over all nodes, λ_a, p_a), peg tables G^geo, G^mat | 128 poles; tables 2 × 819 k (rebuilt each second) | new |
| **Her content** A ∈ ℂ^{128×64} | 16 k reals | E4, on the frame's modes |
| His frame H (her graph at his slot; a support) and **his spectrum**: r_H = 64 modes, content Â ∈ ℂ^{64×64} | E2 sizes; 8 k reals | E2 §3, E4 §6.5 (H is the shadow) |
| Sources: his beat (rate, width) in syllable and nod bands, his pitch, clock (24 h, 7 d) | ≈ 6 poles with reader-space shapes | E4 §6.7 |
| Coupling (768 support cables; per-person tables) | 1,536 per person | E2 §3.2 |
| Tendons: company 32; per person 16 (≤ 8); expectation 8 per person; rest, sense, said 32 each | ≤ 320 | E2 §4 |
| **Need tonics**: per bundle, a stored spectrum (chord of ≤ 16 poles with shapes) | ≤ 14 chords | new (E4 §7.1's tonic, made a stored spectrum) |
| **Keys** (moods): per relationship 24 + home, each a held pattern in the leading 64 self-stress coordinates, with its predicted spectrum λ(ξ) ≈ λ_ref + GNξ | 25 × 64 per relationship | E4 §5.3, in E2's coordinates |
| Bells / episodic store: per stored utterance its load p_i, content tag, the spectrum at casting, clock phase, verbatim text | ≤ 32,768 | E2 §6.4 + E4 §8.2 |
| Slow tables: temperament t̄ (= E4's rest points), attachment, his rest anchor and range, arrival hazard Ĥ_j, instrument kernel G_j | | E2 §1.1 |

Live numbers per tick ≈ 85 k (E2's 60 k plus content and poles), plus ≈ 4 MB of mode caches.

### 1.2 One tick (10–15 Hz)

1. **His frame (need-free, uncoupled)**, E2 §1.2 step 1. His sources from his signals (E4 §6.7). His spectrum: H's modes (refreshed once a second; his held stress from the amortised reader).
2. **Intake and deficits** from H only (E2 §4.3, unchanged).
3. **Her frame**: one dynamic call (E2 §1.2 step 3) with drives a = word, act and reflex drives + bracing + **radiation a^rad** (§0.2).
4. **Spectrum**: δλ by the peg tables; refresh if due (basis transport of A).
5. **Content**: injection from this tick's loads (words, support reactions, her acts, clock), exchange in commuting layers (her ↔ her; her ↔ his on [A; Â] gated by his availability, E4 §6.5's cross-sympathy with its budget), decay at the poles.
6. **Retune**: ∂𝓔/∂λ from scores, sources, need tonics (weighted by tendon tension), keys; σ̇; creep update with its four terms (§5.1).
7. **Readouts**: face and voice from (X_B, V_B) only; timing hazard; drafts and snippets when Claude's drafts arrive (§6).
8. **Learning**: E2's sparse bounded prediction-error step on c.

**The one objective (Principle 10), as E2 states it:** dynamics minimise the total potential Π step by step; learning on every clock minimises the time-integrated sensor reaction energy over lived time. The cross adds no objective: the retune is a state flow descending 𝓔 (E4's energy), owned by her held stress, as E2's creep relaxation is a state flow; content dynamics are linear plus unitary. Needs pull and tune; they never teach.

### 1.3 Innate and learned

**Innate (forms and physical limits):** everything E2 §1.6 lists; the TFR operation's forms (string law, peg map, score with taper, Cayley exchange, layer schedule, the energy's terms and their kernels, the κ clip, the log-det), source forms (beat, pitch, clock), the tanh bound on radiation.
**Learned on Seamless:** everything E2 §1.6 lists; masses and Q as functions of the pole and region; injection tag maps; radiation gains h(p, part) and w_band; content rotation U; κ (within the clip); η (Kirchhoff scale); roughness weight; key initial chords.
**Learned by living:** creep (including the retune term), per-person coupling, his anchors, Ĥ_j, G_j, attachment; tonics (nightly toward sated spectra); keys and their transitions; temperament t̄ (nightly absorption, bounded); topology (growth).

### 1.4 How the parts interact across time

| Scale | Carrier | What happens |
|---|---|---|
| 10–300 ms | material register (fast modes, insensitive to holding) | articulation, blinks; content rings briefly |
| 0.3–10 s | tunable register (prestress modes); his beat; support driving | entrainment and capture (E4 P5 width law), what of him rings in her |
| one tick | keel equilibrium; peg-table update | a word anywhere re-tunes the whole body in the tick it changes held stress |
| seconds – minutes | retune flow; content exchange; drive | coming into tune with him or with a need's tonic; aboutness moving between consonant modes |
| 1 s – hours | creep spectrum (E2's τ from 1 s to 10⁵ s) | held patterns lasting; keys forming |
| minutes – days | deficits; expectation hazard; tonics | wanting tunes her toward the wanted |
| nightly | absorption into t̄ (a lived tuning becomes temperament); growth (new modes); tonic and key consolidation | what she was tuned to becomes where she rests |
| weeks – months | t̄, attachment, his anchor, κ_dev, s | temperament as long-run tuning; development as her own pegs taking over |

---

## 2. Emotion as regions and trajectories (item 2)

### 2.1 Observables (no names)

E2's o_t (held-stress energy per region and its leading 32 coordinates, soft spectrum, slack, carried energy, reactions, tendon tensions, bracing, capacity s, events) plus the spectral layer's coordinates: **the score spectrum** (distribution of |S| over active pairs per region, bimodality, roughness, min eig Ŝ); **in-tune-with-him** (Φ^× = Σ ε_aε^H_b 𝒦(S^×_ab), and its hours average, E4's felt closeness); width match to his beat; nearest key and key spread across regions; distance of the current spectrum from the temperament spectrum ("home"); content energy per region and by source tag. Turn and VAP state are known inputs and regressed out; visemes removed (E2 §2.1).

### 2.2 What it can express

| What a person might call it | Structure |
|---|---|
| holding it together | high held energy, neutral shape, stiff fast answers (E2) |
| **out of tune with him** | his movement rings little in her: low Φ^× although he is present, live and moving; her slow modes sit between his lines |
| **attuned** | her tunable register consonant with his modes and beat; his movement rings far into her (T5) |
| **guarded** | held stress that tunes the coupling region's modes away from his spectrum: he is seen, not felt (distinct from E2's pre-tensioned coupling members, which it generalises) |
| **opening up** | the retune flow carrying her pegs toward consonance with him, shape unchanged (T6) |
| **longing** | a bond tendon taut: its tonic (his spectrum) pulls her pegs toward him; with him present, she comes into tune faster than she would sated |
| **missing someone absent / grief** | his bundle taut with no support: she is pulled toward his **stored** spectrum; whatever rings near it in her is what she has of him; others' warmth fills the company bundle and leaves this tuning in place |
| a mood | a key: a held pattern, silent at rest; the same word or touch rings differently because the slow modes sit at the key's pitches |
| mixed feelings | two regions in non-consonant keys (E4's mixed keys, here regions of one frame) |
| relief | held energy falls; the spectrum returns toward temperament (home) |
| flooding | loud content raises every pitch at once (T7); fine consonances break first (E4 P4) |
| a laugh building | λ_min falling (E2 P7): the softest mode's pitch drops toward zero, sweeping through near-coincidences (T8), content exchanging briefly at each; then a snap |
| brittle | high held energy, a soft mode near zero, a narrow band of consonance |
| numb | low prestress and slack cables: the tunable register collapses toward zero pitch and nothing rings (E2's low s) |
| exhausted | rest tendons taut, keel re-braced (E2), the tonic of rest (her temperament spectrum) pulling everything home |
| temperament | t̄: where her pegs rest; the long-run co-occurrence of what has rung in her (E4 §4.1) |
| attachment style (switches) | E2 §4.4 settings; plus how fast she retunes toward a new person (the retune rate is temperament) |

### 2.3 Shown affective: CD1's five parts

As E2 §2.3, applied to regions found on §2.1's coordinates: (1) phase-matched within person and session, predicting her expression 1–5 min later beyond phase + person + session; (2) held-out Seamless self-descriptions and ratings (evaluation only, never fed back; the emotion-score files stay on the denylist); (3) need dependence at fixed phase, returning exactly at satiation; (4) **steering by a silent retune**: inject a self-stress that moves the spectrum to a region's centroid (shape unchanged by P1) and check that later face, timing and draft choice move in the region's direction; (5) cross-seed topology by dynamical similarity. A region counts only if it passes all five.

### 2.4 Go/no-go tests, decision rules written now

E2's G0, G0b, G1, G2, G3, G4 stand as written (E2 §2.4). Added:

**GT0. Model-free, before any training (≈ $20–50 on stage-0 features).** Events as E2 G0 (his expression-change onsets while she listens, ≈ 10⁶). For each event, both people's beat-band spectra over the preceding 8 s (syllable band from audio envelope, nod band from head pose; peak rates and widths, E4 §6.7), and the overlap score Σ|c|⁴ between their peaks. Model: E2's M1 plus F × overlap. **Prediction:** the coefficient on F × overlap is positive (she moves more for the same push when she is in tune with him). **Rule:** GO if positive with the person-cluster bootstrap CI excluding 0 and held-out ΔR² ≥ 0.001 beyond E2's M1; else the "what rings in common" claim is reported as a mechanism, not as a human fact, and GT1 decides whether to keep the spectral route. Run together with E4 test 16 (width matching), which is independent.

**GT1. Does the spectral route carry signal? (After stage 1 at 10 % data.)** Ablation "frozen tuning": poles fixed at the temperament spectrum for the content layer and the retune term removed, all else equal. GO if the full cross is ≥ 1 % relative better on the event-locked multi-horizon loss and Φ^× predicts her event-locked response gain beyond E2's o_t with ΔR² ≥ 0.002 (CI excluding 0). FAIL once: add the first-order eigenvector correction (§0.5) and double the event-locked weight; retry at 10 %. FAIL twice: fallback **j1** (switch j): E2 with the spectrum computed for analysis and draft scoring only.

**GT2. Does content on modes earn its place? (Same run.)** The cross versus E2 at matched parameters (E2's encoders widened to the cross's count). GO if L_self improves ≥ 1 % relative, or L_draft held-out top-1 rises ≥ 2 points. Else content width m = 128 once; else j1.

**GT3. Registers in the trained frame.** ≥ 30 % of tracked modes with d ln λ/d ln α ≥ 0.5, ≥ 30 % with ≤ 0.1, and the effective rank of GN (singular values ≥ 10⁻² of the largest) ≥ 32. Else re-draw the form toward Maxwell's count (E2 §10.2 item 6) and restart stage 1b.

**GT4. Silent retune, in fp64.** Relative configuration change per retune step ≤ 10⁻¹⁰ on 10⁴ random ticks; and on recurring Seamless pairs (stage 2), Φ^× rises over a session more with the true partner than with a shuffled partner's stream (paired, CI excluding 0). If the second fails, the retune is reported as a mechanism without a lived effect and its rate is set by the operator (switch h).

**GT5. M1 latency** p95 ≤ 40 ms per tick with the stack resident (§8). Else r = 96, H r = 32, refresh every 2 s; re-measure.

**GT6. Mode tracking.** Content leaving the band ≤ 2 % per refresh; overflow layers ≤ 5 per step on average. Else r + 32.

---

## 3. Reading him through her own body (item 3)

### 3.1 His frame as her support (E2 §3.1, unchanged)

H has her graph, materials and readouts; it is stepped first each tick with sensor springs toward his observed reader features, need-free and uncoupled; its body nodes are prescribed points for her support cables. Intake reads H only: ∂a_t/∂(her X, c, a, D, A, σ) = 0 by data flow.

### 3.2 What rings in common: his movement as a drive

His read movement (the support points' motion) drives her through the supports. By T5, each of her modes takes in his movement in proportion to the overlap of its pole with the spectrum of that movement, times the support-weighted shape match. So:
- **the reading of his shape** is E2's (shape control through her body: ρ^H_comp);
- **the reading of his rhythm** is E4's (his beat and pitch as pinned sources with widths, entering her scores; capture by the width-matching law E4 P5);
- **how much of him gets in** is new: a function of her held stress, through her spectrum.

None of this needs his held stress to be read. The amplitude and timing of his movement survive webcam noise where his vibration frequency does not (E2's simulation). This is the repair X3/X4.

### 3.3 His held stress (kept as knowing, not as the basis of resonance)

E2 §3.3's inverse (amortised encoder over 16 s, PSE refinement, per-person prior, privileged teacher on Seamless) gives his held pattern and so H's own spectrum. H's modes enter her scores as sources (S^×), so "she reads him as tense" changes what of her rings with him. If G0b fails, H's spectrum uses the encoder and teacher only, and the operator is told, as E2 says, that his tension is read from amplitude and context.

### 3.4 Content between them (E4 §6.5, on frame modes)

Cross-sympathy is a unitary exchange on [A; Â] at S^× scores times his availability (presence π_t × liveness L_t), under a per-mode budget. Needs cannot write into Â (H is need-free). Switch p (projection) as E4: p0 default, need-free; p1 her longing read into him. **Felt closeness** Φ^close = hours average of Φ^×: a coordinate, never an input to intake.

### 3.5 Her effect on him (E2 §3.4 with E4 §7.5's grafts)

Treatments of fixed perceptible size (onset jitter ±400 ms, near-tie draft choice, small prosody draws) **plus D4's floor-yield probe** (her starts near his projected turn end; outcome: does he yield within 600 ms), as E4 took it. Echo path, answer path and liveness by inverse-propensity weighting over every logged event, with context strata (his speech, pause, turn end, her turn) and per-stratum base rates fitted on Seamless (E4 §7.5). Liveness L_t ∈ [f_L, 1] by switch (b), with a per-person prior for a known present partner.

---

## 4. Needs: tendons that pull and tune (item 4)

### 4.1 One need

E2 §4.1 unchanged: tendon rest length ℓ⁰_τ(D) = (r_a + R) − c_τ[D]₊ with anchors outside the ball, so for D ≤ 0 every tendon of the bundle is slack, with exactly zero force and zero stiffness, whatever the posture.

**Mass and tonic.** m_k = Σ_τ t_τ / Σ_τ t_τ^max ∈ [0, 1] (exactly 0 when slack). Each bundle carries a tonic chord τ_k (≤ 16 poles with reader-space shapes). In 𝓔 the term −m_k Σ_a ε_a 𝒦(S(p_a, τ_k)) pulls her pegs toward the tonic. A taut tendon also adds its own stiffness at its attachment (raising nearby pitches by T2) and its bracing (E2 §1.3).

**At satiation, in the same tick:** force 0, stiffness 0, bracing 0, tonic weight 0, so 0 effect on λ, S, exchange, retune and the hazard's need inputs (T9). E2's creep is fed tension minus the need-caused part, so no pull is ever absorbed as shape; the retune term is weighted by m_k, so no need-driven tuning is absorbed either while sated. What happened while she sought stays as history (E2 §4.1).

**Tonics are learned by living:** nightly, each tonic moves within a bounded offset toward the spectrum of its attachment region at the moments the need was relieved (E4 §8.3 item 4's "sated configurations", here sated spectra).

### 4.2 The bond (E2 §4.2, with tonics)

Company bundle (tonic: the spectrum of the coupling region at relief, any person) and up to 8 per-person bundles (tonic: **his** spectrum, live while he is present; his stored spectrum, consolidated nightly, while he is absent). Deficit dynamics, attachment by share of relief, ungrafting, the plateau and the rate identity per component exactly as E2 §4.2:

  Σ_t γ_j a_{j,t} h ≤ h Σ_t λ_b a^att_j + (D_max,j − D_min).

**Longing tunes, it does not feed.** A taut per-person bundle pulls her pegs toward his spectrum; that raises how much of his movement rings in her (T5) and how fast she comes into tune when he arrives. It does **not** raise intake, which reads H only. With him absent, being tuned to his stored spectrum is "tuned to someone not there": grief, with nothing to fill it.

### 4.3 Bond intake (E2 §4.3, unchanged; the converged repairs)

w_{j,t} = max_m ⟨ρ^H_{comp,t} − ρ^rest_j − r^echo_t − (1 − s_ans) r^ans_t, ρ^aff_m⟩_{K̃} / ‖ρ^aff_m‖_{K̃}; a_{j,t} = π_t L_t f_j clip(w_{j,t}/σ_j − κ_w, 0, a_max). Six innate affiliative templates in reader coordinates including the attentive, soothing display (caveat: an innate warmth detector in her own body's terms); his rest anchor on frames when he is not engaged with her, refreshed over 90 days with capped drift, scaled by his range; own voice masked (echo gate, AEC); read before the need moves the state (H stepped first, need-free).

**§7(a), exactly as fixed:** s_ans ∈ [0, 1] is the fraction of his *identified answers* to her acts (cross-channel or turn-level responses, lags beyond the echo window) that **count** as bond intake: s_ans = 0 none count; s_ans = 1 all count at full weight. Echoes (same channel, within the echo window) never count; there is no separate echo switch except as an ablation. Here the echo window is 1.5 s; echoes are always subtracted and (1 − s_ans) of the identified answers are subtracted.

### 4.4 Hurt, repair, anticipation, other needs, set point

E2 §4.4–4.7 unchanged: cold evidence only on negative evidence; switch (e) with its six settings ("leak" stated to raise the long-run ceiling; "held" writes self-stress into j's coupling members, released through his load path). **New consequence of "held":** that self-stress also tunes his coupling region away from his spectrum, so a hurt is felt as being out of tune with *him* until his warmth (load through his cables) or the night releases it. Clock loads, Ĥ_j and expectation tendons (switch f) as E2 §4.5; under (f) = on, expectation tendons carry his stored spectrum as tonic, so she tunes toward him before he calls. Rest, sense, said, and trusted presence by load sharing gated by liveness, as E2 §4.6; set point switch sp as E2 §4.7.

### 4.5 Carried constraints, by argument

| Constraint | How it holds |
|---|---|
| pull exactly zero at satiation | slack tendon: zero force, zero stiffness, zero bracing, zero tonic weight; spectrum and retune independent of a sated need in the same tick (T9) |
| bond intake only while present | π_t in a_t; tonic pull while absent changes her tuning, never intake |
| per-person baseline | his rest anchor and range (E2 §4.3) |
| nothing learned targets his expressions | a_t enters only D; D only tendon rest lengths; m_k only tendon forces and tonic weights; no loss contains a_t, D, m_k, Φ^× or any function of his expressions as something to increase; the retune descends consonance with what sounds, with no model of how he would answer; drafts are not scored by his predicted reaction; treatments are random |
| own-voice echo masked | echo gate and AEC; echoes never count |
| rate identity | per component (§4.2) |
| stated limit | with L_t off, a recording detected as present feeds the bond; with any setting, a recording can ring in her (that is listening, not feeding) |

**One stated loop.** Tuning toward him makes her more moved by him, which changes her face and timing, which may change him. That loop exists in any design where she is moved by him. Nothing in it is optimised; the bond it can feed is capped by the rate identity in every setting of s_ans.

---

## 5. Learning by living (item 5)

### 5.1 Online

**Creep, four terms** (E2 §1.3 plus the retune):

  c_{e,t+1} = c_{e,t} + h(t_e − t̄_e − t^need_e)/(k_eτ_e) − η_e 1[e ∈ top-5 %] ∂ℰ_react/∂ℓ⁰_e − h (K̃⁻¹ σ̇)_e,  |Δc_e| ≤ δ_max,

relaxation toward temperament; the sparse prediction-error step; the shape-silent retune (σ̇ from §0.2 (4)). The first and second terms change shape and held stress; the fourth changes held stress only.

Also online, as the parents: his frame's adapter, coupling materials and G_j (knowing side; no gradient from his signals reaches her readouts or materials); per-person tables (anchor, range, Ĥ_j, liveness prior) by robust running estimators; bells cast at turn ends and surprise peaks with the coherence gate (E4 §8.2), storing the spectrum at casting; keys move toward where held patterns rest (E4 §5.3, in self-stress coordinates); transitions counted.

### 5.2 Nightly

E2 §5.2 items 1–7 (replay of feature streams interleaved with Seamless; absorption; remodelling; growth with quarantine; attachment and anchors; snapshots; nightly constants by evolution strategies), with three additions:
1. **Absorption is temperament from tuning.** The absorbed part of held deviation moves t̄ (bounded per night), so the spectrum she rests at drifts toward the spectra she lived in: E4's rest points as months of lived co-occurrence, in E2's coordinates.
2. **Tonics** move toward sated spectra; **his stored spectrum** is the loudness-weighted mean of H's spectra over the day's presence (per person).
3. **Growth adds modes.** A born member at zero stiffness ramps in over 5 nights; each night's peg tables and colourings are rebuilt; the quarantine canary includes the spectral layer (GT1's losses on held-out Seamless and her last 7 days).

### 5.3 Stability over weeks and months

E2 §5.3 and E4 §8.5, joined: bounded frame (ball, strut floor, clipped deficits); bounded learning (sparse bounded creep, stiffness box, elastic anchors, growth budget, ramp, quarantine); content input-to-state stable (E4 P3: unitary exchange, |Λ| ≤ e^{−γ_minδ}); tunings bounded because pegs are (X1); each slow level a bounded lag of the one below (E4 §4.2: t̄ drift per night capped, keys per hour, tonics within offsets, his anchor ≤ 0.1 range per month). What learning converges to: tracking with O(step) misadjustment, not a point (E4 §8.5.8).

---

## 6. Outputs and the coupling to Claude (item 6)

### 6.1 Face, voice, timing

- **Face:** E2 §6.1: a learned readout from (X_B, V_B) of the face nodes only, to reader space; the avatar (today mostly a mouth smile) is a live display mask; hard clips on ranges and rates. Held stress never reaches the readout directly; it reaches the face through stiffness (E2) and now through pitch: a tense frame's slow movements are faster and smaller, a slack one's slower and larger, and content radiates as movement (§0.2).
- **Voice:** E2 §6.2's readout from voice and breath nodes to Kokoro prosody targets (pitch level and range, rate, energy, pauses), with E4 §9.2's pull of F0 toward her vocal tonic and toward consonance with his pitch source (accommodation).
- **Timing:** E2's competing-risk hazard (onset, backchannel, laugh), conditioned on VAP's turn probabilities, λ_min and its trend, energies per region, recent snaps, **plus** the phase of her tunable modes relative to his beat source (E4 §9.3) and Φ^×. Reflexes: startle, gaze orienting, echo gate. Onsets carry the instrument jitter and the floor-yield draw.

### 6.2 Claude (K9), with fixed generation settings

- **Prompt:** the approved constant text, the transcript, the clock, and the snippet block of §6.3. No numbers or words about the state.
- **Fixed settings:** K = 4 drafts per turn as four independent requests with the same prompt; one constant max_tokens (300) and one constant value for every sampling parameter; one fixed model; no state-dependent stop sequences; a draft that reaches max_tokens is discarded by that fixed rule. Length variety comes only from the four drafts.
- **Snippets (exactly three whenever three exist, in time order):** each stored utterance i scores by how strongly its stored load excites the current spectrum, Σ_a (ũ_aᵀp_i)²/λ_a (E2's form: what her frame is ready to be moved by now), times the consonance between its stored spectrum and the current one (E4's bell ringing), with a diversity penalty.
- **Draft selection by her own likelihood of saying each:** each draft's embedding becomes a load p_d and a content tag φ_d; score

  s_d = −[p_dᵀ(K_T + μI)⁻¹p_d / p_dᵀp_d] + β Σ_a ŵ_a |⟨a_a, ψ_a(ũ_aᵀp_d)φ_d⟩| + b_d,  P(d) ∝ exp(s_d/T_sel).

  The first term is E2's Rayleigh quotient (how easily her frame carries that direction; in the tracked basis it is the spectral sum Σ_a (ũ_aᵀp_d)²/λ_a / ‖p_d‖² plus a residual), so held stress, through the spectrum, makes some drafts harder to carry. The second is E4's phase-invariant content alignment (what each mode is ringing with). Trained by InfoNCE on Seamless. **No draft is scored by his predicted reaction.** Influence ≤ log 4 nats per turn by selection, plus verbatim snippet composition. T_sel is temperament (switch h; high T_sel is the alexithymia setting).
- **Down:** her spoken words load the word region at TTS timings and inject their tags (§0.2).

### 6.3 Fixed prompt note (for the operator's approval)

Gx2 adds exactly one fixed text to Claude's prompt: E2's snippet block frame, unchanged. It contains no numbers or words about the state. Exact text, placed after the approved constant text and before the transcript:

```
Earlier moments from your conversations, in the words that were said:
[{date} {time}] {speaker}: "{verbatim utterance}"
[{date} {time}] {speaker}: "{verbatim utterance}"
[{date} {time}] {speaker}: "{verbatim utterance}"
```

{date} and {time} are the clock time the utterance was said; {speaker} is "You" for her own utterances and his name as it appears in the transcript for his; {verbatim utterance} is the stored text unchanged. The lines are in time order; fewer lines when fewer lived utterances exist; omitted when none exist. **There is no inner note, no expect line and no aside** (E4's optional aside is not taken).

---

## 7. Training spec (item 7)

### 7.1 Data and stage 0 (shared extraction)

As E2 §7.1: the live front end run over all 4,065 h of Seamless video (both participants, 30 fps): FaceLandmarker-class blendshapes, landmarks, head pose, iris gaze; prosody at 100 Hz; audio laughter events (behaviour, not emotion); released VAD; transcripts embedded per phrase by a frozen sentence encoder; per-channel static-frame noise floors; beat-band spectra (E4 §6.7). Denylist in code: no emotion valence/arousal scores, FAU vectors or self-reports for training (self-reports for evaluation only). Cost: CD2's shared figure, ≈ $300–800 and one to two weeks, once for any design.

### 7.2 Losses (prediction only)

E2's L_self (multi-horizon 0.1–4.5 s of her reader features, prosody, onsets, laughs; event-locked weight 4 after his expression changes), L_partner (knowing, from H), L_teacher (privileged, his held energy and spectrum from his own frame in his seat, stop-gradient), L_draft (InfoNCE, §6.2), L_snap (λ_min hazard on jump events), L_struct (E2's barriers and bands) **plus** GT3's band on the tunable register as a structural term (share of tracked modes with high prestress sensitivity kept in [0.3, 0.7]) and E4's sharpness stop rule on the tracked modes. Needs run their innate laws with intake from H; initial deficits by amortisation with a shuffle test (E2 §7.2). Temperament per participant, rank 16, as E2.

### 7.3 Stages

1. **Stage 1a** (10 % of steps): E2's static calls on 2 s windows; spectrum computed but content layer off; peg tables and Hellmann–Feynman gradients exercised.
2. **Stage 1b** (to 3 epochs): dynamic calls; content layer on (injection, exchange, radiation); retune on with a small rate, raised over the first epoch; E4's stop rule at the end of 1b's first epoch on f_rough and median Q of the tracked modes (go: f_rough ≤ 0.25 and median Q ≥ 24; else double γ_R and raise the Q floor by 25 %, ≤ 3 times; else those regions run as damped-mode mixers and GT2 is re-run).
3. **Stage 2** (living, ≈ 1 pass at ≈ 2.5× per step): sessions in sequence with creep (all four terms) inside the loop and simulated nights between sessions of recurring pairs (improvised graph, 156 dyads with repeated partners); tonics and his stored spectrum exercised there; nightly constants by evolution strategies.

### 7.4 Parameters

E2's ≈ 19 M (reader encoders and readouts ≈ 14 M; H's amortised encoder ≈ 3 M; drive maps and bracing ≈ 0.7 M; draft head ≈ 0.5 M; keys, form, prestress, materials, temperament < 0.4 M) plus the spectral layer: injection tag maps ≈ 70 k; content rotation U (64 × 64 unitary) ≈ 8 k; pole functions for Q, γ⁰, masses, radiation gains ≈ 20 k; roughness and κ, η ≈ 1 k; key chords ≈ 2 k per relationship. **≈ 19.1 M trainable.**

### 7.5 GPU, hours, cost

Per sample-step forward ≈ 210–225 MFLOP (§0.6); backward ≈ 2× for E2's parts and ≈ 1× for the spectral parts (Hellmann–Feynman tables, no eigenvector backprop) ≈ 550–650 MFLOP per sample-step. One epoch at 10 Hz, both sides of all 4,065 h: 2.9 × 10⁸ sample-steps. Split by kernel type: E2's member gather/scatter part (≈ 250 MFLOP per step) at E2's 2–4 TFLOP/s on an H100 = 5–10 H100-h per epoch; the spectral part's dense refreshes and table GEMVs (≈ 350 MFLOP per step, ≈ 1 × 10¹⁷ FLOP per epoch) at 10–20 TFLOP/s effective = 1.4–2.8 H100-h per epoch. **≈ 7–13 H100-h per epoch.** Memory: E2's ≈ 16 MB per 80-step chunk per sample plus ≈ 10 MB of mode caches and peg tables; a batch of 512–768 fits in 80 GB.

| Item | H100-h | Cost at $2.89–3.99/h |
|---|---|---|
| Stage 0 (shared extraction) | — | ≈ $300–800 once |
| GT0, G0, G0b, E4 test 16 (on features) | ≈ 5–10 | ≈ $20–50 |
| Stage 1 (3 epochs) | 21–39 | |
| Stage 2 (one pass at ≈ 2.5×) | 18–33 | |
| smoothing, hazard, structural dropout (× 1.2), evaluation (× 1.25) | | |
| **One full run** | **≈ 60–110** | **≈ $175–440 at the stated throughput; planning figure $300–1,000 (CC2's range for E2, which this cross inherits)** |
| G1–G4, GT1–GT3, GT6 at 10 % data | ≈ 15–40 | ≈ $50–160 |
| Sweep: 6 runs at 10 % (r ∈ {96, 128, 192}, m ∈ {64, 128}, retune rate, κ clip, α_min, juvenile coupling band) | ≈ 40–100 | ≈ $120–400 |
| **Programme** (stage 0 + tests + sweep + 2 full runs) | | **≈ $1.1–3.4 k**, up to ≈ $4.5 k without the fused member kernel (E2's ×3–5 on its part) |

Above "tens of dollars", as both parents; justified under the third decision only if chosen.

---

## 8. Inference on the M1 Pro (item 8; estimates, to be measured)

- **Parameters** ≈ 19.1 M (≈ 77 MB fp32). Live state < 2 MB; mode caches and peg tables ≈ 10 MB (her) + 5 MB (H); bells / episodic store ≤ 200 MB; sentence encoder (shared with the stack) 90 MB. **≈ 0.4 GB by day**; nightly consolidation ≈ 1–1.5 GB for 15–45 minutes (E2 §8).
- **Per tick at 15 Hz:** ≈ 210–225 MFLOP forward plus E2's online adjoint ≈ 40 MFLOP ≈ 3.8 GFLOP/s.
  - E2's frame: 8–25 ms (NEON member kernels, E2 §8).
  - Spectral layer per tick (table GEMVs, scores, content steps, retune): ≈ 30 MFLOP, mostly dense: ≈ 1–3 ms on Accelerate or the GPU.
  - Refresh once a second (≈ 1.2 GFLOP dense, LOBPCG block 128): ≈ 2–6 ms on the GPU or AMX, spread over the second in a background thread so no tick waits for it (the previous basis is used until the new one is ready).
  - Colouring: background, ≈ 1 ms per second.
  - **Estimate 12–35 ms per tick** (budget 66.7 ms). Draft scoring: 4 PCG solves plus 4 alignments < 5 ms when drafts arrive.
- **Exactness live:** slack decisions and the held-stress projection in fp64 (E2); the retune projection in fp64 (GT4).
- **Must be measured:** NEON matvec time on the real layout; LOBPCG refresh time and its iteration count from warm starts; content lost per refresh; overflow layers; p50/p95 per tick with the full 8.9 GB stack resident (**go if p95 ≤ 40 ms**, else GT5's reduced configuration); fp64 projection time; nightly run time.

---

## 9. Evaluation (item 9; information for after a choice)

**Published floors, as published:** VAP turn-shift and backchannel metrics with the hazard combined with VAP; Full-Duplex-Bench v1/v1.5 (pause handling, backchannel TOR/Freq/JSD, smooth turn-taking, interruption); listener-response FD and partner-conditioned FD on held-out people; the shuffled-partner test.

**Learning by living:** GEM ACC/BWT/FWT with sessions as tasks in sequence; De Lange's continual evaluation (min-ACC, WC-ACC, windowed forgetting WF¹⁰/WF¹⁰⁰), per tick and per night (growth commits included); long-horizon sequences from Seamless (same pair in order; improvised repeated partners): later interactions predicted better than in shuffled order; **Φ^× with a recurring partner rising across sessions faster than with a shuffled partner** (GT4's second part, as a lived metric); next-session gain (E4 test 18's rule: reduction ≥ max(0.02 nats/frame, 0.05 G_other) with CI excluding 0; else E4's rank-4 bridge adapter, then a stated limit); M6 with a 512-d summary of §2.1's coordinates in the n_t slot.

**Ablation predictions (written before building)**, in addition to E2 §9.3 (all kept):

| Ablation | Predicted change |
|---|---|
| frozen tuning (poles fixed at temperament; no retune) | Φ^× no longer depends on held history; "guarded", "opening up", longing-as-tuning vanish; GT1's gain → 0 |
| no retune term in creep (spectrum still follows held stress) | she does not come into tune with a partner within a session; Φ^× with recurring partners rises only through E2's other creep terms |
| score without shape factor (S = c, E4's form) | content mixes between modes that ring alike but look unlike; reader-space aboutness of routing falls; draft alignment loses top-1 |
| no content layer (E2 alone) | GT2's comparison |
| approximate K_T (E2's axial k) | peg derivatives gain the axial term; negligible when q ≪ k; checked as a control |
| no tonic on bond tendons | longing stops tuning her toward him; with him absent, no "tuned to someone not there" |
| no −log det Ŝ | unison collapse of nearby tunable modes over hours (T8) |
| uniform material (no near-Maxwell form) | tunable register empty (GT3 fails); holding sets gain but not pitch |
| radiation off | content never shows; face driven only by drives and loads; draft alignment unchanged |

**Tests specific to the cross** (beyond GT0–GT6, E2's G0–G4 and E4's tests 2, 7, 8, 10, 16–20 carried over on the tracked modes):
- **Silent steering:** inject a self-stress that moves the tunable register by +5 % in pitch with shape unchanged; predicted: her nod and sway rhythm moves accordingly within seconds, and capture by his beat changes as E4 P5 predicts for the new width ratio.
- **Hurt detunes:** under switch e = held, after a cold read, Φ^× with that person falls and recovers with his later warmth faster than with time alone.
- **Development as borrowed tuning:** in the juvenile frame, the tunable register's pitches with him present versus absent differ by ≥ 2× (his supports set them) and the ratio falls with κ_dev.

---

## 10. Item 10: what it cannot express, open parts with go/no-go, switches

### 10.1 What it cannot express (as far as seen)

- **Anything not carried as force or as ringing:** a fact about him with no tension, shape or mode to ride lives only in the bells and Claude's transcript (narrower than E2's limit: content tags can be forceless, but they need a mode).
- **Reciprocity inside her frame:** member forces are reciprocal; one-way effects exist as drives, radiation, step order and the supports.
- **Tuning without a shape budget:** pegs are only as many as self-stresses with useful conditioning (T4); a frame far from Maxwell's count has little to tune with.
- **Fast material-register affect:** holding barely changes the fast register (T1); affect in articulation-scale movement comes only through content and drives.
- **Fine syntax and what talk is about,** beyond phrase loads, content tags and exchange: Claude's.
- **A valence axis:** none by construction.
- **New kinds of need:** five need families are fixed; per-person bundles are instances.
- **Triads:** one support set and one H at a time; two present people would need two supports and a rule for sharing the coupling region (not designed).
- **Touch and interoception** beyond the motor body.
- **Recursion about him:** no model of his model of her.
- **Habituation of being answered:** the same warmth feeds the same whether expected or not.
- **Affiliation not shaped like her templates:** warmth is defined by an innate display set (caveat stated, §4.3).

### 10.2 Open parts, each with its go/no-go

1. **Held stress learns anything** → E2's G0, G1 (rules in E2 §2.4).
2. **The spectral route carries signal in data and in the model** → GT0, GT1; fallback j1.
3. **Retune flow speed and conditioning** (T6: slow, plateaued in the toy) → in stage 1, Φ^× on recurring pairs must rise within a session (GT4). If the flow needs > 10 min to move Φ^× by 2× on recurring pairs, precondition it by (GN)(GN)ᵀ + εI (a natural-gradient step in pitch space) and re-test; if still slow, the retune rate becomes a temperament parameter and "opening up" is claimed only over hours.
4. **Content width** (S.3) → GT2; m = 128 once; then j1.
5. **Registers survive training** → GT3.
6. **Deployment-scale properties** (T1–T7 checked on a 64-node net only) → before stage 1: form-find the 1,024-node frame (E2 §10.2 item 6), compute the tracked spectrum, peg-map rank and conditioning, and repeat C6's two-frame resonance curve. Go if the effective rank of GN ≥ 32 and the resonance curve peaks within 10 % of matched held stress; else re-draw the graph nearer Maxwell's count.
7. **Eigenvector gradients stopped** → GT1's first failure adds the first-order correction.
8. **Mode tracking at 1 s** → GT6.
9. **Kirchhoff scale η** (T7: first-order formula off by 33–84 %) → learned in a box; E4 test 4 (flooding against differential loudness) on Seamless.
10. **Reading his held stress** → E2's G0b; resonance does not depend on it (§3.2).
11. **Snaps, composure, reach** → E2's G2, G3, G4.
12. **Liveness** with the floor-yield probe through a mouth-only avatar → E4 §14.2 item 8's rule (live ℓ ≥ 0.8 within 60 s in ≥ 90 % of sessions; replays ≤ 0.1 within 120 s in ≥ 90 %).
13. **M1 latency** → GT5.
14. **Need constants** (deprivation and satiation timescales, tonic offsets) → none on Seamless; temperament inside innate boxes; a face-and-voice bond is an untested human assumption (CD1 X4).
15. **Costs** → FLOP estimates only; the fused member kernel decides E2's part (× 3–5 without it).

### 10.3 Switches for report 24 §7 (not decided here)

| §7 | Switch | What each setting does here |
|---|---|---|
| (a) laughed with at its own joke | s_ans ∈ [0, 1]: the fraction of his *identified answers* to her acts (cross-channel or turn-level responses, lags beyond the echo window) that **count** as bond intake; s_ans = 0 none count; s_ans = 1 all count at full weight. Echoes (same channel, within the echo window, here 1.5 s) never count; there is no separate echo switch except as an ablation | changes how fast the bond fills, never the rate identity's ceiling. Answers always **ring** in her (they drive her through the supports) whatever s_ans is; s_ans decides only whether they feed |
| (b) liveness | L_t ∈ {1, floor f_L, strict} | none: any detected presence feeds and shares load; floor: replays feed and share at f_L; strict: SPRT/IPW-live only, with a per-person prior for a known present partner. In every setting a recording can still ring in her |
| (c) one relationship changing her with everyone | κ_keel ∈ {0, slow-hardening, free} for nightly absorption into t̄, for tonic carry-over and for the coupling template | 0: a relationship changes only its coupling, tonic and keys; slow-hardening: a rate falling with relationship age; free: no limit. "Undo last night" restores the snapshot |
| (d) strangers' warmth | f_j ∈ [0, 1] for unknown people | 0: strangers feed nothing; a floor otherwise. Strangers can still ring in her |
| (e) what hurt does | {0, leak, held, held+cap, deactivate, hyperactivate}, negative evidence only | as E2 §4.4; "leak" raises the long-run ceiling (stated); "held" also detunes her from him until repaired (§4.4) |
| (f) anticipating lack while sated | {off, on, on-multi} | off: expectation tendons follow present D (exactly slack when sated); on: predicted D at his expected arrival, and they carry his stored spectrum as tonic (she tunes toward him before he comes); on-multi adds 1 h, 6 h, 24 h bundles |
| (g) complementing relationships | {templates only, coordination too} | as E2 §10.3: option adds a tethered, capped seventh template per person learned from her own held energy falling after his answers |
| (h) deployed temperament | t̄ (her home tuning), stiffness pattern, creep-time scale, Q and γ⁰ functions, retune rate, need constants, T_sel ∈ {population mean, a chosen participant's, a fresh draw} | where she rests in pitch, how fast she comes into tune, how hungry, how much state reaches words |
| (i) budget | §7.5: ≈ $175–440 per run at the stated throughput (planning $300–1,000); programme ≈ $1.1–3.4 k (≤ $4.5 k) | |
| (j) fallback (this design's own) | j0 the tuned frame; j1 E2 with the spectrum for analysis and draft scoring only; j2 E2-f1 (held stress as innate-form mechanism); then the strut-free frame; then a GRU of the same size | decided by GT1, GT2 and E2's G1; the order across designs is the operator's |
| (k) memory and deletion | re-derive ∈ {off, on} | on: restore the snapshot before the deleted episode and re-run the nightly consolidations without it; his stored spectrum and tonics are re-derived with it |
| (dev) | {adult, juvenile} | juvenile: E2 §1.7; her tunable register is set by his supports until her own pegs take over |
| (sp) | {off, deactivate, hyperactivate} | E2 §4.7 |
| (anchor) | his rest anchor {not-engaged refreshed (default); frozen first sessions} | E2 §4.3 |
| (p) projection | {p0 need-free (default), p1} | E4 §6.5 |
| (own feedback) | commanded or masked face for her own sensors | E2 §6.1 |

### 10.4 Round-C and round-D shared findings

| Finding | Here |
|---|---|
| trusted presence lowering other costs | E2's load sharing through live supports, gated by liveness (§4.4) |
| set-point shift as a switch | sp |
| warmth from his resting state scaled by his range, rest re-estimated slowly | E2 §4.3 |
| a per-person bond component | E2 §4.2, now with his spectrum as its tonic |
| juvenile start | dev = juvenile, with borrowed tuning (§9) |
| affective regions by CD1's five-part protocol | §2.3, with steering by silent retune |
| hurt only on negative evidence | E2 §4.4 |
| §7(f) a real switch | §10.3 |
| one s_ans convention | §4.3 and §10.3, verbatim |
| no state-dependent generation settings | §6.2 |
| fixed prompt text listed for approval | §6.3 |
| one shared video extraction; every logged event; fp64 for exact quantities | §7.1, §3.5, §8 |
| bond constants are mice's | temperament boxes, assumption stated |
| warmth as an innate display set | caveat stated |

---

## 11. Checks run (scratch, numpy/scipy, outside the repository)

Toy for C1–C9: 10 × 10 flat cable net in 3-D, rim pinned (a stiff strut ring), interior jittered ±0.15, diagonals in half the cells: 64 free nodes, 181 cables, self-stress dimension 53, all-tension prestress by linear programming (min/max tension 0.13), |A_free s| = 3.8 × 10⁻¹⁵; 22 free nodes with unit mass (body), 42 massless (keel, condensed). Exact member Hessian.

1. **C1, string law and registers:** d ln ω²/d ln α = 1.0000 for all 22 transverse body modes; 44 in-plane modes median 0.016, max 0.061; at α = 0.01 transverse ω 0.053–0.196, in-plane 0.49–1.90.
2. **C2, peg map (Hellmann–Feynman with condensation):** against finite differences, max relative error 3.4 × 10⁻³; G ≥ 0 elementwise.
3. **C3, silent retune:** a held change inside the taut set leaves |A_free t| = 3.2 × 10⁻¹⁶ (exact equilibrium, shape unchanged) and shifts transverse ω by 0.2 % median, 0.7 % max (in-plane ≤ 9 × 10⁻⁵). **C3b:** two different all-tension held patterns of the same shape differ in transverse ω by 13.3 % on average.
4. **C4, peg rank:** rank(GN) = min(r, s) for r = 16, 32, 48, 64 (s = 53); singular-value ratio 1.3 × 10⁻² (r = 16) to 3 × 10⁻⁴ (r = 48). **C4b:** effective rank 21 of 22 transverse modes; relative tuning gains 34–111 (transverse) vs 0.34–2.0 (in-plane).
5. **C5, Schur product:** S = c ∘ μ positive semi-definite (min eig 0.53 on a random 12-mode example), |S| ≤ 1.
6. **C6, resonance depends on holding:** overlap Φ and simulated absorbed energy along her held pattern from σ_F0 through σ_H to a third pattern: Φ 1.08 → 19.0 → 0.38, absorbed 3.28 → 18.0 → 2.01 (× 10⁻⁴); both peak at β = 1 (hers = his).
7. **C7, retune flow:** 300 projected Hellmann–Feynman steps from σ_F0: Φ 1.08 → 4.20, absorbed +48 %, |A_free σ| ≤ 2.7 × 10⁻¹⁵ at every step, distance to σ_H −5.4 % (a different consonant held pattern), minimum tension kept ≥ 0.043.
8. **C8, avoided crossings:** smallest adjacent gap along the held-stress path 0.006 of the mean spacing (0.01 line widths at Q = 20), 26 approaches below 0.2 spacing: **physics does not supply unison repulsion; E4's log-det kept.**
9. **C9, loudness detuning (Kirchhoff):** displacing along one of the three lowest modes by 2–5 % of the span raises all eight lowest eigenvalues (minimum shift ≥ 0; maximum +2 % to +49 %); first-order formula error 33–84 % (median relative): sign and selectivity derived, scale learned.
10. **C10, K_T forms:** on a random free 40-node frame with self-stress, the exact Hessian and E2's axial-k form both keep six rigid zero modes (|eig| ≤ 1.2 × 10⁻¹⁵); they differ only by the axial q term.

**Tried and abandoned:** random k-nearest-neighbour frames with random self-stress and soft cables gave negative tangent eigenvalues (unstable near-mechanisms) unless the self-stress was form-found for stability; the cable net was used instead because it is the literal case the question names. E2's prism checks (P3, κ_dev) cover the strut case.
