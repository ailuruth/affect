# Fn1: Vortex Dyad — a state the two of them stir (IS-v2 round F, new primitive; field: vortex dynamics)

Designer: independent round-F designer (new-primitive group). Written 2026-12-01. Binding: round-F/00-brief.md; round-E/00-brief.md items 2–3; problem-internal-state-v2.md (all decisions); problem-internal-state.md; brief.md Principles; constraints.md (as annotated); round-A/00-designer-brief.md (ten items, Addendum 2) and 00-primitive-addendum.md; round-B/00-brief.md §3 item 3; report 24 §7 as switches.

Numerical claims marked **[checked]** were run in numpy in a scratch directory outside the repository (/tmp/claude-0/vortex/; scripts t1–t5, described where used). Memory citations are marked [mem].

---

## §0 The operation: INDUCE (Biot–Savart induction with stirring, merger and probes)

### 0.1 What it is, in one line

A set of tokens lives as **point vortices** in P independent two-dimensional discs. Each token carries a signed **circulation** per disc and a payload ("dye"). Tokens do not attend to each other; **each moves the others**: token j sets every other token i moving **perpendicular** to the line between them, at a speed proportional to Γ_j and inversely proportional to the distance. Inputs enter only as **impulses** (forces), each of which creates a vortex *pair* of zero net circulation. Reading is by **probes**: fixed points that sample the velocity, the vorticity and the dye that the flow has carried to them. Because the motion is Hamiltonian with Kirchhoff's form, **the total circulation, the linear impulse and the angular impulse are conserved exactly**, whatever the learned parameters are. Only explicit terms (drag, annihilation, pinned sources) break them, and each break is a stated, counted quantity.

### 0.2 Inputs and outputs (shapes)

| Symbol | Shape | Meaning |
|---|---|---|
| Z | ℂ^{N×P} | position of each of N vortex slots in each of P unit discs |
| Γ | ℝ^{N×P} | circulation per slot per disc (signed) |
| σ² | ℝ_+^{N×P} | squared core radius (Lamb–Oseen core) |
| D | ℝ^{N×d} | dye: a payload carried with the material (content and provenance) |
| ℐ_t | M impulses, each (ξ ∈ ℂ^P, J ∈ ℂ^P, d₀ ∈ ℝ^d, σ₀² ∈ ℝ_+^P) | stirring this step (from a learned encoder) |
| B | K pinned vortices: (μ ∈ ℂ^P fixed, Γ^B ∈ ℝ^P set from outside) | sources the system cannot move (used for needs, §4) |
| Q | ℂ^{R×P} | probe positions (learned, fixed) |
| α, ν | ℝ_+^P | per-disc drag rate and core-diffusion rate |

Output: the updated (Z, Γ, σ², D), and a reading Y ∈ ℝ^{R×P×4 + R×d + P×6}:
- at each probe and disc: velocity (2), vorticity (1), local strain (1);
- at each probe: dye (d), pooled over discs;
- per disc: six invariants and structure counts (§0.3, §2.1).

### 0.3 Equations

Per disc p (index p dropped), on the unit disc with the wall as a streamline (Milne-Thomson circle theorem: each vortex j has an image of circulation −Γ_j at 1/z̄_j).

**Induction (Biot–Savart, regularised).** With the complex conjugate velocity w = u − iv,

  dz̄_i/dt = Σ_{j≠i} Γ_j / (2πi (z_i − z_j)) · (1 − e^{−|z_i − z_j|²/(σ_i² + σ_j²)})
       − Σ_j Γ_j / (2πi (z_i − 1/z̄_j)) · (1 − e^{−|z_i − 1/z̄_j|²/(σ_i² + σ_j²)})
       + Σ_k Γ^B_k [same two terms for pinned vortex k and its image].

This is Kirchhoff's system Γ_i ẋ_i = ∂H/∂y_i, Γ_i ẏ_i = −∂H/∂x_i with

  H = −(1/8π) Σ_{i≠j} Γ_i Γ_j [log r_ij² + E₁(r_ij²/s_ij²)] + (image and pinned terms),

so the Gaussian core gives the exact kernel derivative (d/dr of log r² + E₁(r²/s²) = (2/r)(1 − e^{−r²/s²})) **[checked: velocity equals the H-gradient]**.

**Integrator.** Implicit midpoint, z^{n+1} = z^n + Δt·v((z^n + z^{n+1})/2), solved by a fixed number of fixed-point iterations. Implicit midpoint conserves every quadratic invariant exactly: Σ_i Γ_i z_i (linear impulse, in the free plane) and Σ_i Γ_i |z_i|² (angular impulse, also in the disc). **[checked, t4: 40 vortices, 5,000 steps; impulse drift 1e-13, angular impulse relative drift 5e-14, H relative drift 1.4e-4]**

**Stirring (an impulse makes a pair).** Each input impulse (ξ, J) creates, in each disc p, a pair of vortices

  z_± = ξ^p ± (i J^p / |J^p|) ℓ^p/2,  Γ_± = ± |J^p| / ℓ^p,  ℓ^p = c_ℓ σ₀^p,

so Σ Γ z over the pair is exactly i·J^p: the fluid's linear impulse rises by the applied impulse (Kelvin's impulse theorem in discrete form), and **the net circulation added is exactly zero**. A pair travels on its own at speed |Γ|/(2πℓ), perpendicular to its axis, in the direction of J. Both new slots get dye d₀ and core σ₀². Slots are recycled: a new pair takes the two slots of least |Γ|, and their old content is first merged into the nearest same-sign slot (below), which conserves circulation and impulse.

**Merger and annihilation (the only change of topology).** For each pair (i, j) in the same disc, overlap ω_ij = exp(−|z_i − z_j|² / (c_m (σ_i² + σ_j²))).
- Same sign: the weaker gives δ = η_m ω_ij Γ_j Δt to the stronger, and the stronger's centre moves to the circulation-weighted centroid: z_i ← (Γ_i z_i + δ z_j)/(Γ_i + δ), Γ_i += δ, Γ_j −= δ. **Σ Γ and Σ Γ z are unchanged exactly.**
- Opposite sign: both lose δ = η_a ω_ij min(|Γ_i|, |Γ_j|) Δt in magnitude. Σ Γ is unchanged; impulse falls by δ|z_i − z_j| (the counted dissipation).
- Dye mixes in proportion to circulation moved: D_i ← (|Γ_i|·D_i + δ·D_j)/(|Γ_i| + δ), summed over discs.

**Dissipation.** Γ ← Γ e^{−α_p Δt} (drag; breaks Kelvin at a stated rate); σ² ← min(σ² + 4ν_p Δt, σ²_max) (core spreading, which keeps Γ and only softens the vortex). Discs with α_p = 0 are **Kelvin discs**: circulation there changes only by creation, merger and annihilation.

**Probes (reading).** At probe q in disc p:
- velocity w(q) = the induction sum evaluated at q (the probe has no circulation, so it does not act);
- vorticity ω(q) = Σ_j Γ_j/(πσ_j²) e^{−|q − z_j|²/σ_j²};
- dye c(q) = Σ_j |Γ_j| g_j(q) D_j / (Σ_j |Γ_j| g_j(q) + ε), g_j(q) = e^{−|q − z_j|²/σ_j²}.

The dye read is a kernel attention whose **keys are positions that the values' own circulations have moved**. That is the whole difference from attention, and §0.5 says what it buys.

**Per-disc invariants and structure (also outputs).** H_p; enstrophy Z_p = Σ Γ²/σ²; angular impulse A_p; participation ratio of |Γ| (how many structures carry the circulation); fraction of slots in **travelling pairs** (nearest neighbour of opposite sign, mutual) versus **orbiting groups** (same sign within 3σ); and, where provenance is in the dye (§1), the density of **mixed pairs** (a travelling pair whose two vortices came from different sources).

### 0.4 Cost

- Induction: O(N² P) pair terms per evaluation, ×2 for images, × substeps × fixed-point iterations. About 50 flops per pair-term with images.
- Merger: O(N² P) for overlaps (shared with induction).
- Probes: O(R N P).
- Memory: O(N P) state; O(N² P) transient if not fused (one fused kernel streams it).
- At N = 320, P = 48: 4.9 M pair-terms; ≈ 0.25 GFLOP per evaluation.

### 0.5 What it computes that attention or a recurrent update cannot

Each item is a property of the operation itself, true for any learned stirring encoder and readout.

1. **The sign product of two inputs decides whether they travel or circle, with no parameters.** Two vortices of the same sign orbit their common centre at Ω = (Γ₁ + Γ₂)/(2π d²); two of opposite sign translate together at |Γ|/(2π d), perpendicular to their axis. **[checked, t1: both speeds equal theory to machine precision]** A joint motion appears that neither input has alone: a lone vortex does not move. Attention mixes values but never moves its keys; a recurrent update can learn a rotation, but not one whose rate and kind are set by the *product* of two tokens' signed strengths and their separation, with conserved invariants under any learned weights.

2. **An internal rhythm with a threshold, made by two pairs.** Two coaxial travelling pairs (four vortices) **leapfrog**: the rear pair narrows, speeds up and passes through the front one, over and over. Below a width ratio of about 0.17 (Love's 3 − 2√2) they do not leapfrog; the inner pair escapes ahead and they separate for good. The period grows without bound as the ratio nears the threshold. **[checked, t2: ratio 0.10 and 0.15 escape (separation −127 and −44 after t = 300); 0.20 leapfrogs with period ≈ 70; 0.30 period ≈ 17; 0.50 period ≈ 5.7]** No oscillator is specified; the rhythm, its period and its breakdown are consequences of two pairs' strengths and widths.

3. **Partner exchange on collision ("reconnection").** Two pairs meeting head-on, even off-centre, swap partners: each new pair has one vortex from each source and leaves at an angle set by the offset. **[checked, t3: offsets 0, 0.3, 0.8, 1.5; in every case A+ ends paired with B− and A− with B+]** With provenance in the dye, the operation **makes mixed-source structures by collision**, which then travel as one.

4. **An exact ledger of everything pushed in.** In a free plane, linear impulse equals the sum of all applied impulses minus the counted annihilation loss. In the disc (the wall takes up linear impulse), the same holds for angular impulse Σ Γ|z|²: it changes only by each new pair's Γ(|z₊|² − |z₋|²), by annihilation, and by drag, all counted. Total circulation of the stirred field is exactly zero forever (pairs add zero; merger and annihilation conserve it; drag scales it). No learned weight can make the state drift in these quantities. A recurrent state has no such ledger unless it is added by hand.

5. **Coarsening: many small events become a few large lasting structures.** Same-sign merger moves circulation to larger structures, conserving Σ Γ and Σ Γ z, as in decaying two-dimensional turbulence (the inverse cascade; Carnevale et al. 1991's punctuated scaling with point vortices and merger rules [mem]). **[checked, t5: 200 vortices of ±0.5; after t = 60 there are 102 structures, mean |Γ| 0.98, max 4.5; Σ Γ unchanged]** This is used as nightly consolidation (§5.3).

6. **Content-dependent capture by a pinned source.** A pinned vortex of strength Γ^B sweeps free structures around it at angular speed Γ^B/(2π r²). A travelling pair passing it is deflected one way or the other depending on the pair's **orientation** (which is the direction of the impulse that made it, i.e. its content). Setting Γ^B = 0 makes its effect on every other token exactly zero. Used for needs (§4).

**A concrete contrast.** Feed the same two impulses, one from each of two sources, into (a) a softmax attention layer, (b) a GRU, (c) INDUCE. Flip the sign of one impulse. In (a) the mixed value changes sign in proportion; in (b) whatever was learned happens; in (c) the system goes from a pair that leaves (two sources moving together, away from where they started) to a pair that circles in place, and the probes see either a passing front or a steady rotation for as long as no third thing intervenes. The difference is qualitative, it is set by the operation, and it persists without input.

### 0.6 How it trains

- **Gradients** flow through the unrolled implicit-midpoint steps (fixed number of iterations, differentiated as unrolled; or by the implicit-function theorem on the midpoint equation). Every term is smooth: the Gaussian core removes the singularity; merger and annihilation are soft overlaps; slot recycling is a hard argmin, treated as a straight-through choice (the gradient goes to the merged-into slot).
- **Chaos.** Point-vortex systems with N ≥ 4 are chaotic in general. Training uses windows of ≤ 8 s (200 steps at 25 Hz) with **multiple shooting**: each window starts from the field the model itself produced (detached), so gradients never cross more than one window. Two regularisers keep the learned regime usable: a penalty on the finite-time Lyapunov exponent above a target λ* (estimated by a tangent vector propagated alongside, one extra JVP per step), and drag rates α_p learned within an innate box.
- **Precision.** fp32 for positions and circulations (fp64 for invariant audits); the rest in bf16.
- **What learns.** The stirring encoder (where pairs are made, their impulse and dye), the core sizes, drag and diffusion rates within boxes, probe positions, pinned-source sites, and the readouts. The law of motion itself has no weights.

### 0.7 Failure modes

1. **Inert flow:** the encoder learns impulses so small, or drag so fast, that pairs never interact and the field becomes a decaying buffer of dye (attention over a leaky memory). Detect: the induction-off ablation changes losses < 1% (O2 below).
2. **Runaway chaos:** gradients explode, readouts see noise. Detect: FTLE above λ*; repair by drag and λ* penalty.
3. **Escape and wall-trapping:** pairs run to the wall, split, and creep along it; in a disc they never leave, but the interior can empty. Detect: interior circulation fraction; repair by a learned wall drag.
4. **Collapse:** three vortices with Σ 1/Γ = 0 and zero angular impulse can collapse self-similarly; the core stops the singularity, but cores then merge abruptly. Harmless numerically; counted.
5. **Slot exhaustion:** too many small pairs. Repaired by recycling through merger (conservative).
6. **Permutation:** slots have no order; nothing in the readouts may depend on slot index (probes and invariants are symmetric by construction).

---

## 1. The state

### 1.1 What it is

| Part | Shape | Timescale | Written by |
|---|---|---|---|
| **Self field** Ω_S | N_S = 320 slots × P_S = 48 discs (positions, Γ, σ²) + dye 320 × 32 | discs with drag lifetimes log-spaced 0.3 s … 30 days; 8 of them are Kelvin discs (α = 0) | online stirring (drag discs); nightly consolidation only (Kelvin discs) |
| **Relationship field** Ω_j, one per known partner j | 128 slots × 16 discs + dye 128 × 32 | lifetimes 1 min … 90 days; 4 Kelvin discs | while j is present; nightly |
| **Pinned need constellations** | K = 5 constellations, each with a site μ_k ∈ ℂ^{P} and pattern a_k ∈ ℝ^{P}, ‖a_k‖ = 1 | — | innate forms, learned sites and patterns |
| **Need deficits** n_k | 5 (rest, sensory comfort, novelty, company, him_j) + one n_{him,j} per known partner | seconds to days | body dynamics (§4) |
| **Fast weights** | rank-8 adapters on the stirring encoder (≈ 0.2 M) and per-partner reading adapters A_j (≈ 0.1 M each) | minutes to nights | online (§5.1) |
| **Episodic cache** | surprise-ranked moments: feature streams (Principle 7: features, not raw audio or video), field signatures, transcript spans | days to months | online, pruned nightly |

**State size.** The field state is about 61 k (self: 320 × 48 × 4) + 10 k dye + 8 k + 4 k (one relationship field) ≈ **85 k numbers**, plus ≈ 0.3 M fast weights and the cache.

**Dye.** 32 dimensions: 29 learned content dimensions from the stirring encoder, and 3 fixed **provenance** coordinates (hers, his, words-from-the-room), which mix only by the merger law. A structure with mixed provenance is one made of both of them.

### 1.2 What is innate and what is learned

- **Innate (forms and limits only):** the law of motion (§0.3); the disc geometry; the existence of five body variables to regulate with their deficit dynamics' forms (§4); the newborn display seeds for affiliation in her own motor space (§4.3); reflexes (startle, orienting, blink, breathing); the face's and voice's physical limits (range, rate); boxes for drag, diffusion, merger rates and λ*.
- **Learned from Seamless (§7):** her body model (forward G and inverse R, one body for all people); the stirring encoder; core sizes; probe and need-site positions; drag and diffusion within boxes; readouts to face, voice, timing and draft choice; the per-participant temperament vectors.
- **Learned by living (§5):** the field itself, the fast adapters, the per-partner reading adapters, the widened affiliation directions, the per-partner rest anchors, and nightly consolidated weights.

### 1.3 One formal core (Principle 10)

The core is one forced, dissipative Hamiltonian system, the vortex gas, plus one objective for what learns: **predict her own body's future** (her motor codes, her onsets, her need deficits) and, for knowing only, **his next read act** (§7.2). Everything below is a part of that system or a constraint on it: needs are pinned sources in the same Hamiltonian; reading him is stirring by his read acts with his provenance; memory is the field (Kelvin discs) and its nightly coarsening; outputs are probes. No module sits beside the field.

---

## 2. Emotion as flow regimes (no labels)

### 2.1 Where emotion lives

Emotion is **the state of the stirred fluid**: which structures exist, how they move, and what they carry. The signature at time t is

  Φ_t = (per disc: H_p, Z_p, A_p, participation ratio, travelling fraction, orbiting fraction, mixed-pair density, leapfrog phase; per probe: velocity, vorticity, strain, dye),

about 1,100 numbers, plus the trajectory of Φ over windows of 1 s to days. No coordinate is named.

The operation suggests regimes that **may** turn out affective. They are hypotheses for the analysis, not variables:
- **Preoccupation:** content captured in orbit around a need site (orbiting fraction high at need probes).
- **Agitation:** many small fast pairs, high enstrophy, short lifetimes.
- **Settled mood:** a few large slow co-rotating structures in slow discs; low enstrophy, high energy.
- **Exchange:** her pairs and his pairs leapfrogging in the same discs, with a period near the turn rhythm.
- **Disengagement:** pairs escaping to the wall; few mixed pairs.
- **Being moved by him:** his-provenance pairs colliding with hers and leaving as mixed pairs (partner exchange, §0.5 item 3).
- **A lasting change of heart:** a Kelvin-disc structure cancelled by a counter-rotating one consolidated over several nights. In a Kelvin disc **nothing else can remove it**: circulation there leaves only by annihilation.

### 2.2 How regions are found and shown affective

1. Fit the trained model on held-out Seamless; collect Φ trajectories.
2. Find regions with no labels: density clustering on Φ windows, and dynamical similarity across seeds (Ostrow DSA [mem]).
3. Apply **CD1's five-part protocol** (round-D shared finding), which a region must pass to count:
   - matched turn phase **within person and within session**, with VAP state as a known input and visemes removed;
   - prediction of Seamless's evaluation-only self-descriptions and ratings beyond phase + person + session (never fed back);
   - **need dependence at fixed phase:** occupancy shifts with a simulated deficit (raise n_k, which raises the pinned Γ) at held turn phase, and returns when it is removed;
   - **steering:** injecting the region's characteristic structure (adding its vortices) moves later expression in the region's direction;
   - cross-seed topology (DSA).
4. Additionally for this design: **phase-free structure test.** Turn and VAP tokens are allowed to stir only the 8 "exchange discs" (§3.4). If interior discs carry regions that pass the five parts, they are not turn phase by construction.

---

## 3. Reading him through her own body

### 3.1 One body

- **Her body model.** A motor code m ∈ ℝ^48 (face, head, voice prosody), with a forward model G: m → observed features (Seamless's 137-d face code, prosody: F0, energy, voicing, rate) and an amortised inverse R: features → (m̂, uncertainty). G and R are trained on all Seamless people as **one body** (§7.1), in human reader space. The avatar's controls are a retargeting of m; the avatar's current live face (mostly a mouth smile) is a mask at render time, not a training target.
- **Reading him.** His features pass through R with his per-partner adapter A_j: m̂^him_t = R_{A_j}(obs^him_t). That is: **which of her own acts would make what she sees.** A_j learns his idiom by analysis-by-synthesis, minimising ‖G(m̂^him) − obs^him‖² (a knowing loss, §5.1).

### 3.2 His read acts stir the same fluid as her own acts

The stirring encoder S (one network) maps an act and its context to impulses:

  ℐ_t = S(Δm_t, m_t, context_t) for her acts (provenance "hers"), S(Δm̂^him_t, m̂^him_t, context_t) for his read acts (provenance "his"),

with the impulse magnitude driven by **change** (force is the rate of change of momentum): an act stirs as it starts, peaks and ends, not while it is held. His smile, read as the smile she would make, makes the **same pairs in the same places** her own smile would, tagged his. So:
- **Mirroring** (he does what she does) puts same-sign pairs together: they merge and reinforce;
- **complementing** (he answers with a different act) puts differently oriented pairs together: they collide, exchange partners or leapfrog;
- **ignoring** puts nothing there.

These three are different flows by the operation, before any learning.

His words (transcript, with word times) stir through a word path of S from a frozen text encoder, with provenance his; her words stir with provenance hers when she speaks them (her own voice is removed from his audio by echo cancellation and never read as his; §4.4).

### 3.3 His state, as her body would have it

The **his-provenance sub-field** (circulation weighted by the "his" dye coordinate) is read by the **same readouts** that drive her own face and voice. That reading answers "what would my body do if I had what he has". It is a conditioning input to her readouts and to snippet retrieval, and is trained only by the knowing loss on his next read act (§7.2). It never scores a choice (L25).

### 3.4 Exchange discs and turn-taking

Eight discs are **exchange discs**: turn and VAP tokens stir only there, and S is free to align her pairs and his pairs along one travel axis. When both speak in alternation, their pairs can leapfrog (§0.5 item 2). The **leapfrog phase** (the signed lead of her pair over his along the axis) is a probe feature for the timing readouts. The operation then predicts something no rule states: when one side dominates (width ratio below ≈ 0.17), the pairs separate and the rhythm breaks; the exchange recovers only if a new pair of the right width is made. Whether this is how the learned model uses the exchange discs is open (O3).

---

## 4. Needs as pinned sources; the satiable bond

### 4.1 Structure

Each need k is a **pinned constellation**: in every disc p, a vortex fixed at μ_k^p with circulation

  Γ^B_{k,p}(t) = κ_k(t) · (n_k(t) − θ_k)₊ · a_k^p,

with its image. It induces a swirl on every free structure (§0.3). Its effects:
- **capture:** structures near the site are carried round it and stay near the need's probes (preoccupation, salience);
- **selection by content:** a travelling pair is drawn in or deflected away depending on its orientation, i.e. on the impulse that made it (§0.5 item 6), which S learned from content. That is hunger making food cues salient, as a flow;
- **release on satiation:** when n_k ≤ θ_k, Γ^B = 0, the swirl is gone, and captured content drifts on with the rest.

**Exact zero (carried constraint P2 iv).** Need k reaches behaviour only through Γ^B_k (κ_k and n_k enter nowhere else; need probes sit at fixed positions and read the field, which does not depend on n_k except through Γ^B_k). If n_k ≤ θ_k then Γ^B_k = 0 and **every trajectory, every probe and every output is identical to one in which need k does not exist**. This is exact, not near zero.

The residue of captured content after satiation is the field's own memory (a mood about what was wanted), not the need's pull.

### 4.2 The five needs and their deficits

ṅ_k = λ_k(t) − ι_k(t), n_k clipped to [0, n_max,k], intake cut so that ι_k ≤ λ_k + n_k/Δt.

| Need | Leak λ_k (innate form, learned weights) | Intake ι_k |
|---|---|---|
| rest | her speaking time, field energy (arousal) | quiet, low enstrophy, night |
| sensory comfort | loudness, overlap, his abrupt motion | calm input |
| novelty | low prediction error of her own body (predictability) | surprise on new content |
| **company** (bond, general) | constant leak λ_c (temperament box) | any present, live partner's warmth (§4.3) |
| **him_j** (bond, per person; round-C shared finding) | constant leak λ_{h,j} | partner j's warmth only |

**Trusted presence lowers other costs (round-C shared finding).** κ_k(t) = κ_k · (1 − ρ_k τ_j present_j) for k ∈ {rest, comfort, novelty}, ρ_k ≤ 0.5, τ_j ∈ [0, 1] a trust level that rises with cumulative bond intake from j, τ_j = 1 − exp(−∫ι_{h,j} dt / C_τ). His presence softens the other needs' swirl; it never removes a need and never touches the bond's own κ.

**Set-point shift under chronic lack (switch, round-C shared finding).** θ̇_k = ε_θ (n̄_k − θ_k) within [θ_min, θ_max], n̄_k a weeks-long mean. Off by default; on, chronic lack raises the threshold (she needs less to stop pulling, and the swirl at a given deficit is smaller).

### 4.3 The bond's intake

All carried constraints, and the converged repairs, apply.

**Warmth, read through her own body, against his resting state.** For channel c (smile, laugh burst, warm prosody, gaze at her, and his words by learned association, below):

  w_{c,t} = ⟨m̂^him_t − r_{c,j}, e_c⟩ / s_{c,j},

- e_c: an affiliation direction **in her own motor space**: an innate newborn seed (her own lip-corner pull, laugh burst, soft voice, mutual gaze), widened by living: e_c = e_c^seed + Δ_c with ‖Δ_c‖ ≤ 0.5‖e_c^seed‖, where Δ_c is learned by co-occurrence of his read acts with seed warmth (Hebbian, bounded). His words enter the same way: a word-embedding direction learned only by co-occurrence with his seed warmth, capped at a fraction of the face/voice channels. Nothing learns from what his face does next.
- r_{c,j}: **his rest when not engaged with her** (CD1 X2): frames before and after sessions, with gaze off her and no act of hers within 8 s; refreshed over months with a capped drift rate. The frozen first-sessions anchor is a switch setting. s_{c,j}: his range (MAD) on the same frames. So warmth means "warmer toward me than he is when not with me": level-sensitive (CC5) and not tied to the acquaintance stage.
- Computed on the **need-free path**: R, A_j and e_c never see n or the field's pinned sources. Intake is read before the need moves the state (no imagined satiety).

**Spontaneous, answer and echo (the §7(a) convention).** Her own small randomised variation in timing and display (an instrument; A6) identifies a response kernel K_j(τ) of his channels to her acts. His warmth splits into
- **echo**: same channel within the echo window (1.5 s) of her act — **never counts**;
- **answer**: cross-channel or turn-level, or same channel beyond 1.5 s — counts at s_ans;
- **spontaneous**: the residual — counts fully.

  w^eff_{c,t} = w^spont_{c,t} + s_ans · w^ans_{c,t},  s_ans ∈ [0, 1] the fraction of his identified answers that count (0: none; 1: all at full weight).

**Intake.**

  ι_{h,j}(t) = present_j(t) · L_j(t) · ι_max · tanh( Σ_c β_c [w^eff_{c,t}]₊ ),
  ι_c(t) = max over present live partners j of the same, times a stranger factor f_s (switch d) for partners with τ_j below a floor.

- present_j: he is in frame or audible, not a voice in a recording she is playing.
- L_j ∈ [0, 1]: liveness (switch b), a sequential test that his answers follow her randomised variation.
- Own voice: removed by echo cancellation; frames where her voice dominates are masked from intake.

**Hurt only on negative evidence (round-C/D shared finding).** v_{j,t} = Σ_c [−w_{c,t} − h₀]₊ (colder than his not-with-her rest by more than h₀ ranges). Default (switch e): hurt only **speeds the leak**, λ_{h,j} ← λ_{h,j}(1 + χ_h min(v, v_max)); n_max and ι_max never change. Absence of warmth is not hurt.

### 4.4 Satiation as a property of the structure (the derivation the operator asks for)

1. **Exact zero.** §4.1: at n ≤ θ the bond's swirl is zero and nothing else carries the deficit into behaviour.
2. **Rate identity.** Over any interval [0, T], ∫ι = ∫λ − (n(T) − n(0)) − (clip losses at n_max) ≤ ∫λ + n(0). Long-run intake ≤ leak: s_ans, hurt and learning change **how fast** she is sated, never **how much** she can take in.
3. **No objective on his expressions.** No loss in §7 or §5 has his future face, smile count, engagement or time as a target to raise. His next read act is predicted only for knowing (L25), and the predicted value never scores a choice. Drafts are chosen by her own likelihood of saying them (§6.4). The only route by which his warmth acts on her choices is the pinned swirl, which is bounded by κ(n − θ)₊ and is exactly zero when sated. **So a smile maximiser would need a pull that persists at satiation; there is none.** Within a deficit she can be drawn toward content that preceded warmth (it is what a need is), bounded by the leak.
4. **What remains true of any design without a full contingency test:** a replay or a third party can feed the bond if liveness is lenient (switch b).

### 4.5 Anticipated lack while sated (§7(f), a real switch)

A second pinned constellation for each bond need, at the same site, with Γ = κ_f (n̂_{t+H} − θ)₊ a, where n̂ is the deficit predicted H = 1 day ahead from the clock and his schedule as lived. Switch f: off (default: predicted deficit gets the dead zone too, so a sated agent is not coloured by tomorrow), or on with κ_f ≤ 0.3 κ.

---

## 5. Learning by living

### 5.1 Online (during conversation)

1. **The field** is the first learner: every act of hers and his stirs it; slow discs keep what was stirred for days to weeks; mixed pairs record what was made together.
2. **Per-partner reading adapter A_j** (knowing): analysis-by-synthesis, one bounded streaming step per second (SYNTHESIS 12), minimising ‖G(R_{A_j}(obs)) − obs‖² plus a prior to the population R.
3. **Stirring adapter ΔS** (rank 8): bounded streaming steps on her own predictive loss: the readouts predict her own **need deficits** 2–30 s ahead (interoception: what will happen to her body) and his next read act (knowing). Her own next act is not an online target (in deployment it is her readout's own output, so the loss would be self-fulfilling).
4. **Affiliation widening** Δ_c and the rest anchors r_{c,j}, s_{c,j} (§4.3).
5. **Episodic cache:** a moment is stored when her own body's prediction error ranks in the day's top fraction (SYNTHESIS 4); it holds the feature streams, the field signature and the transcript span.

### 5.2 Writes are separated by timescale

Online stirring writes **only drag discs** (lifetimes up to 30 days in Ω_S, 90 days in Ω_j). **Kelvin discs are written only at night**, from consolidated structure, under a per-night budget. So a single conversation cannot change the Kelvin discs, and nothing written there decays: it leaves only by annihilation against later consolidated counter-structure.

### 5.3 Nightly replay and consolidation

1. **Replay** of the day's stored feature streams (not raw media) through the field with current weights.
2. **Field consolidation by inverse cascade.** The slow drag discs and the day's replayed structure are run for T_c of simulated time with merger radius c_m raised and a scale-selective drag ∝ 1/σ² (hyperviscosity: small structures die, large ones live). The coarsened structures above a circulation floor are written into the Kelvin discs at their positions, within budget B_K (Σ|Γ| written per night). This is §0.5 item 5 used as memory: the day's many small events become a few large lasting ones; detail is lost first.
3. **Weights:** fast adapters are folded into slow weights by two learners on two clocks toward a slowly moving anchor (SYNTHESIS 15), with plasticity keepers (SYNTHESIS 17) and 10% rehearsal batches from a fixed Seamless subset (population skills such as timing must not drift).
4. **Relationship to self (§7(c), switch):** structures in Ω_j's Kelvin discs older than A_c with mixed provenance transfer a fraction ρ_c of their circulation into Ω_S's Kelvin discs through a learned site map. Default ρ_c small, with a guard that hardens with relationship age (CB1).
5. **Self-change budget and undo:** the night's change in Kelvin-disc circulation and in weight distance from the anchor are each capped; the previous seven nights' snapshots are kept (switch k: "undo last night").

### 5.4 Stability over weeks to months (argument)

- **Field.** The stirred field's net circulation is zero at all times (pairs only). Per disc, Σ|Γ| is capped by recycling (merger conserves; annihilation reduces). In a disc with cores, H is bounded for bounded Σ|Γ|. Drag discs forget at their stated rates. Kelvin discs change only at night, by a capped amount, and lose circulation only by annihilation; so their content after months is the integrated consolidated circulation, bounded by the cap, with the oldest weak structures merged first. Over months the slow discs' configurations will wander chaotically even unstirred (open, O8); readouts that matter for temperament should rest on invariants (H, Z, A, participation, provenance mix), which do not wander.
- **Weights.** Anchor-elastic two-clock consolidation plus rehearsal; stability measured by the stability-gap protocol and BWT (§9).
- **Juvenile start (round-C shared finding).** At first meeting, Kelvin discs are empty and their nightly write budget is zero; it ramps up over the first 30 days (B_K(t) = B_K·min(1, t/30 d)). Adapters start at a high learning rate that anneals. The agent therefore begins as all fast discs and population prior, and grows its lasting structure from living.

---

## 6. Outputs and the coupling to Claude

### 6.1 Face

y_t = clamp_innate( m₀ + H_face(Φ_t, m_t) ), where H_face is a two-layer cross-attention from 8 output queries over the probe readings plus an MLP (≈ 3 M), producing her motor code m, retargeted to the avatar's ARKit-like controls. Innate range and rate limits only. Trained in human reader space on what the Seamless person (in the agent's role) did next (§7.2).

### 6.2 Voice (prosody targets for Kokoro af_bella)

Per utterance, from Φ at the planned onset: Kokoro speed ∈ [0.85, 1.15], gain, inter-clause pause lengths, and a post-synthesis pitch shift within ±2 semitones (innate limits). These are TTS settings, not Claude's.

### 6.3 Timing

For move k ∈ {onset, backchannel, laugh, yield}:

  log λ_k(t) = log λ_k^VAP(t) + c_k tanh(h_k(Φ_t)),

with c_k an innate physical bound and λ^VAP the population turn model (MaAI VAP). The leapfrog phase (§3.4) is among h_k's inputs. Backchannels and laughs are pre-rendered Kokoro clips selected by a small head.

### 6.4 Claude (K9)

- **Prompt:** the transcript (normalised words only), the clock, and **≤ 3 verbatim snippets** of earlier transcript, selected by the field: the dye read at the need probes and the exchange discs is the retrieval key against stored episode signatures. Snippets are inserted as earlier transcript lines with their original speaker prefixes and timestamps.
- **No numbers or words about the state** appear anywhere in the prompt.
- **Drafts:** K = 4 drafts per turn under fixed generation settings. The core picks one by **her own likelihood of saying it**: score_k = ⟨E(draft_k), W_s Φ_t⟩ (E a frozen text encoder), softmax over k, sampled. Influence ≤ log 4 nats per turn. Drafts cut mid-sentence by the fixed max_tokens are discarded before scoring. No score involves predicted effect on him.

### Fixed prompt note (for the operator's approval)

**None.** This design adds no fixed text to Claude's prompt. Snippets appear as earlier transcript lines in the transcript's existing format; there is no inner-note tag, expect line or aside.

### Fixed generation settings

Model, temperature, top_p, max_tokens and stop sequences are **constants set at build time**, identical for all four drafts and never a function of the state. Length variety comes only from the four drafts and the core's choice among them.

---

## 7. Training spec (GPU)

### 7.1 Data

Seamless Interaction: 4,065 h, 64,739 dyadic interactions, 4,284 people. Per frame (resampled to 25 Hz): the 137-d face code, head/body pose, prosody features from audio (F0, energy, voicing, rate), word-timed transcripts, and offline VAP states. The shared video and audio feature extraction (round-D shared finding) is used: $300–800, 1–2 weeks, once for all designs. Person-disjoint splits.

### 7.2 Stages and losses

**Stage 1, one body.** Motor-code autoencoder: R (encoder) and G (decoder = her forward model), m ∈ ℝ^48, SIGReg on m (SYNTHESIS 19); configuration/motion split (SYNTHESIS 20). ≈ 12 M params. **≈ 20 A100-h.**

**Stage 2, the field.** Each interaction is used twice, each person once in the agent's role ("her") and once as partner ("him"). Inputs: her motor codes (teacher-forced own acts), his read codes R(obs^him), both transcripts, VAP states. Need deficits are computed from the data by the innate forms of §4.2 (bond from his warmth by §4.3; rest from session time and her speaking; novelty from her prediction error; comfort from loudness and overlap), so the pinned sources are live during training. Per-participant temperament vectors h_person ∈ ℝ^16 (setting drag, diffusion, κ_k, λ_k multipliers within their boxes).

  L = L_self + L_time + L_int + 0.5 L_know + L_draft + L_reg

- L_self: mixture-density NLL of her own motor code at +0.2, 0.5, 1, 2 s from the readouts;
- L_time: hazard NLL of her onsets, backchannels, laughs, yields;
- L_int: prediction of her own need deficits at +2, 10, 30 s;
- L_know: NLL of his read code at +0.2 … 2 s from the his-provenance readout (knowing only);
- L_draft: contrastive: her actual next utterance against 3 others from the same and other sessions, scored by ⟨E(·), W_s Φ⟩;
- L_reg: SIGReg on Φ; FTLE penalty above λ*; slot-usage entropy; interior circulation floor.

No loss targets his expressions as something to raise. No labels; Seamless's self-reports are evaluation-only.

Sizes: stirring encoder S (4-layer transformer over the step's input tokens, d = 384) ≈ 7 M; readouts ≈ 5 M; reading adapters and heads ≈ 1 M; frozen text encoder ≈ 22 M (not trained). Trainable total ≈ **25 M**.

Compute: training uses RK2 (2 evaluations per step) instead of 3-iteration midpoint, since exact conservation matters less in short windows; ≈ 0.52 GFLOP forward per step for both fields, ≈ 1.6 GFLOP forward+backward. Steps per epoch: 4,065 h × 3,600 × 25 × 2 roles ≈ 7.3 × 10⁸. ≈ 1.1 × 10¹⁸ FLOP per epoch. At an achieved 10 TFLOP/s fp32 on a fused Triton kernel (elementwise-heavy; open), **≈ 32 A100-h per epoch; 3 epochs ≈ 95 A100-h.**

**Stage 3, living pretraining.** Seamless sessions of the same pair in sequence (median 9 interactions per pair session): the inner loop runs the online adapters and a simulated night between interactions; the outer loop trains their learning rates, the consolidation constants (c_m, T_c, B_K) and the meta-learned starting point (SYNTHESIS 18) to predict interaction k + 1. **≈ 20 A100-h.**

### 7.3 Cost

- Per run: ≈ 135 A100-h ≈ **$240** at $1.79/h; **$300–450** with debugging and restarts.
- A sweep of 6 (N ∈ {256, 384}, P_S ∈ {32, 48, 64}, λ*, temperament boxes): **$1.8–2.7 k.**
- Plus the shared feature extraction ($300–800), once.
- GPU: A100 80 GB (fp32 field; memory per window is small, so 1 GPU per run, 4 runs in parallel).

---

## 8. M1 Pro inference estimate

- **Per step (25 Hz):** both fields, 2 substeps × 3 midpoint iterations: ≈ 1.6 GFLOP; other networks ≈ 50 MFLOP. At an achieved 1–1.5 TFLOP/s on the M1 Pro GPU (MLX, fused kernel; open), ≈ 1.1–1.6 ms of arithmetic; with kernel launches **≈ 5–12 ms per 40 ms frame**.
- **Per turn:** embedding 4 drafts with the frozen encoder ≈ 10–20 ms, off the frame loop.
- **Memory:** weights 25 M fp32 ≈ 0.1 GB; frozen text encoder ≈ 0.09 GB; field state < 1 MB; transient pair buffers ≤ 0.1 GB fused (≈ 0.3 GB unfused); episodic index ≈ 0.05 GB in memory (streams on disk). **≈ 0.4–0.6 GB**, inside the ~3 GB budget.
- **Must be measured:** the fused induction kernel's speed on the M1 Pro GPU; fp32 drift of invariants over a 3-hour live session (audit in fp64 offline); latency from his frame to stirring (R + A_j + S) under load with STT and TTS running.

---

## 9. Evaluation (after the operator's choice; information only)

**Published, as published:**
- Full-Duplex-Bench (turn-taking, backchannel, interruption, pause handling) as a floor.
- VAP evaluation (shift/hold, prediction of upcoming speech) on held-out Seamless.
- Continual learning: GEM's ACC, BWT, FWT over Seamless sessions in sequence; the stability-gap protocol (de Lange 2023) at every nightly consolidation.
- M6 harness (measurements/state-uptake.md v3), with Φ in the n_t slot.

**Long-horizon tests from Seamless sessions in sequence:** stitched sequences of one pair's interactions with simulated nights; measure relationship specificity (Ω_j predicts that partner's next interaction better than another partner's Ω), BWT on earlier partners, and Kelvin-disc circulation retention.

**Property audits:** exact zero (bond n ≤ θ ⇒ outputs bit-identical to need removed); rate identity over 90 simulated days; invariant drift; s_ans sweep (speed changes, ceiling does not).

**Ablations, with predictions written now (Principle 5):**

| Ablation | Predicted change |
|---|---|
| Induction off (stirring and dye kept, positions frozen) | the field becomes a leaky dye buffer: L_self at +1–2 s worse; regions lose "exchange" and "being moved" trajectories |
| Biot–Savart replaced by symmetric attraction (a gradient flow) | no travel/orbit distinction; mirroring and complementing become the same flow; leapfrog phase loses its predictive value for floor transfers |
| Provenance coordinates removed | his-state readout and mixed-pair density vanish; relationship specificity falls |
| Kelvin discs replaced by drag discs | relationship-specific predictions decay with the drag lifetime instead of persisting; BWT across weeks worse |
| Nightly cascade off (copy without coarsening) | Kelvin discs fill with small structures; slot exhaustion; specificity noisier |
| Pinned sources zeroed | need dependence at fixed phase disappears (fails CD1 part 3) |
| Exchange discs merged into interior | regions become turn phase (fail CD1 part 1) |

---

## 10. Open parts, with go/no-go checks and decision rules

| # | Open part | Check (after choice, on the build) | Decision rule |
|---|---|---|---|
| O1 | Trainability through chaos | on 1% of Seamless, train stage 2 for 2 A100-h; FTLE of the trained field and loss curve | go if FTLE ≤ λ* = 0.5/s and L_self within 10% of a parameter-matched GRU core; else raise the drag floor and shorten windows to 4 s; if still worse, freeze the law's rates and train only S and readouts; if that fails, fall back (switch j) |
| O2 | Is the flow used (not inert)? | induction-off ablation on held-out | go if L_self at +1–2 s worsens ≥ 3%; else add an auxiliary loss on Φ 2–5 s ahead and retry once; if still < 3%, the operation is decoration: stop |
| O3 | Leapfrog as turn rhythm | leapfrog phase predicting floor transfers beyond VAP alone on held-out | ≥ 1 point of balanced accuracy over VAP: keep exchange discs; else keep them as a plain stirred region and drop the claim |
| O4 | Nightly cascade keeps him specifically | stitched pair sequences: specificity with and without coarsening | keep the cascade if specificity is not worse and slot use falls; else consolidate by copying top-|Γ| structures |
| O5 | Kelvin discs over months | 90 simulated days: invariant-based readouts' drift vs probe-based | if probe readings in Kelvin discs drift > their between-partner spread, read Kelvin discs only through invariants |
| O6 | Warmth directions widening | Δ_c learned on held-out pairs; does it stay within the cap and keep seeds dominant? | if Δ_c saturates at the cap in > 30% of partners, halve the cap |
| O7 | The fused kernel's speed (M1 and A100) | microbenchmark at N = 320, P = 48 | if > 12 ms per frame on M1: P_S → 32 or one substep; if A100 achieved < 5 TFLOP/s, budget doubles (still < $1 k per run) |
| O8 | Chaotic wandering of slow discs | unstirred slow discs over 30 simulated days; region occupancy stability | if regions change without input faster than over 1 week, add weak drag (α ≈ 1/90 d) to Kelvin discs, giving up exact Kelvin there |
| O9 | Whether the 137-d code can be computed on avatar renders (retargeting) | try the extractor on renders | if not, retarget through ARKit blendshape reads only |
| O10 | Liveness with a mouth-only avatar | sequential test's power at the avatar's current range | if power < 0.8 within 5 min, use the per-person prior "known and present ⇒ live until evidence" (switch b) |

### Report 24 §7 as switches (what each setting does here)

| Switch | Settings and effect in this design |
|---|---|
| (a) s_ans | fraction of his identified answers that count (0 none, 1 all); echoes never. Changes the speed of satiation, never the ceiling (§4.4 item 2). Suggested start 0.5 is CB1's, not a decision. |
| (b) liveness | strict (L = 0 for replays; risks starving a real partner through a mouth-only avatar) / per-person prior (known and present ⇒ L = 1 until evidence) / off (replays feed) |
| (c) relationship → self | ρ_c = 0 (relationships never change who she is with everyone) / small with an age-hardening guard (default) / larger |
| (d) stranger warmth | f_s = 0 (strangers feed nothing) / small floor (default 0.3 into company only, never into him_j) |
| (e) hurt | speeds leak only (default; n_max, ι_max fixed) / off / "rejection raises capacity" (ι_max grows with recent hurt; the rate identity still caps long-run intake at the leak). The last is available as a switch only |
| (f) anticipated lack while sated | off (default; dead zone on predicted deficit) / on with κ_f ≤ 0.3κ (§4.5) |
| (g) complementing pairs | his warmth is read on fixed affiliation directions, so a pair that answers smiles with non-smiles feeds only through what is warm in the answer; switch: also count identified answers on any channel at s_ans (warmth not required), or not (default) |
| (h) deployed temperament | one of the 4,284 learned temperament vectors, a mean, or a chosen point in the box: the operator chooses |
| (i) budget | $300–450 per run, $1.8–2.7 k sweep, plus shared extraction |
| (j) fallback | O1's ladder; then any other design (this one is not a fallback for another) |
| (k) deletion | delete a moment's streams and cache entry; consolidated structure is re-derived by replaying the remaining days from the last snapshot before that moment (feasible because nights are replayable and capped) |

### Round-C and round-D shared findings, where each lands

| Finding | Here |
|---|---|
| trusted presence lowers other costs | κ_k(1 − ρ_k τ_j) for non-bond needs (§4.2) |
| set-point shift as a switch | θ_k drift (§4.2), off by default |
| warmth from his resting state, scaled by his range, rest re-estimated slowly | not-with-her rest anchor, months refresh, frozen anchor as a switch (§4.3) |
| per-person bond component | him_j beside company (§4.2) |
| juvenile start | empty Kelvin discs, ramped write budget (§5.4) |
| regions by CD1's five-part protocol | §2.2, plus exchange-disc separation |
| hurt only on negative evidence | v_j below his rest by h₀ (§4.3) |
| §7(f) a real switch | §4.5 |
| one s_ans convention; fixed prompt note; fixed generation settings | §4.3, §6.4 |

### Relation to earlier candidates (sameness check only)

A7 and C8 couple the two bodies by a linear (complex 2×2) operator per mode pair; D5 rotates oscillator phases by coherence; F2/D2 hold a joint matrix state whose partial trace is hers. Here the state is a gas of point sources whose interaction moves positions perpendicular to separation, under Kirchhoff's Hamiltonian, with creation only in zero-circulation pairs, merger/annihilation as the only topology change, and reading through moving-key probes.
