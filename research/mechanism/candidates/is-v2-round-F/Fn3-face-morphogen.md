# Fn3: Face Morphogen. A growing sheet whose patterns are her feelings (IS-v2 round F, new direction; field: developmental biology, reaction–diffusion)

Designer Fn3, written 2026-12-01. New-primitive designer: §0 states the operation before any mention of emotion. Binding: round-F 00-brief.md; round-E 00-brief.md items 2–3 (§7(a) convention, fixed prompt note section, fixed generation settings, round-C and round-D shared findings); problem-internal-state-v2.md; problem-internal-state.md; brief.md Principles; constraints.md as annotated; round-A designer brief (ten items, Addendum 2) and primitive addendum; round-B §3 item 3 converged repairs; report 24 §7 (a)–(k) as switches (§11).

Numerical checks were run in a scratch directory outside the repository (/tmp/claude-0/fn3/rd3.py, rd4.py; 1-D only). Their results are quoted where used. Memory citations are marked [mem].

---

## §0. The operation: the Morphogen Step on a growing sheet

### 0.1 In one sentence

Inputs are deposited as sources onto a sheet with a geometry; a shared local reaction (activators and inhibitors) and species-specific diffusion then let the sheet **choose** a spatial pattern, by amplifying those of the sheet's own eigenmodes whose growth rate the inputs make positive; the sheet can grow, and growing changes which patterns it can hold without changing a single weight.

Attention scores tokens by a query and mixes by the scores. The Morphogen Step scores the **sheet's own spatial modes** by a context-dependent growth rate (the dispersion relation) and lets the unstable ones saturate into a pattern. The input tilts the competition; the sheet decides.

### 0.2 Objects and shapes

| Symbol | Shape | What |
|---|---|---|
| G = (V, E) | M nodes | a sheet: a triangulated surface or graph, with reference edge weights w_ij (cotangent or graph weights) and lumped node masses m_i |
| g | M, positive | the growth field: local linear scale of the sheet (g ≡ 1 adult) |
| L_g | M × M, sparse, symmetric negative semidefinite in the mass inner product | the Laplacian of the grown sheet: (L_g u)_i = (1 / (m_i g_i²)) Σ_j w_ij (u_j − u_i) (on a 2-D surface cotangent weights are scale-free, so growth enters only through the masses); for uniform growth L_g = L_1 / g² |
| U | M × C | the field: C species per node, partitioned into activators 𝒜 and inhibitors ℋ |
| Z | M × p | node code: slow species the reaction may read but the step does not move (positional values, cell fate) |
| X | N × d | the inputs ("sources"), tokens of any kind |
| D | C, ≥ 0 | diffusion constant per species |
| κ | C, > 0 | decay per species |
| ρ | C, ≥ 0 | production capacity per species |
| θ | — | weights of one shared node reaction Ψ_θ, independent of M and of g |

### 0.3 The equations (one step of size τ)

1. **Deposit (positional addressing).** Each input chooses where on the sheet to land by matching a positional query to the sheet's positional values P (a block of Z):

   π_n = softmax_i( −‖P_i − q(x_n)‖² / T_p + log m_i ) ∈ Δ^M,  S = Σ_n π_n ⊗ softplus(W_v x_n) ∈ R^{M×C}.

   Inputs that already live on the sheet (a field defined node by node) are deposited node to node with no addressing (π_n = a one-hot or a fixed mask).

2. **Reaction (shared, local, sign-structured).** At every node i,

   R_i = ρ ⊙ Ψ_θ(u_i, z_i) − κ ⊙ u_i,  Ψ_θ : R^{C+p} → [0, 1]^C,

   where Ψ_θ is a small MLP whose first layer is **sign-constrained in u**: nondecreasing in every activator, nonincreasing in every inhibitor (weights on u_𝒜 ≥ 0, on u_ℋ ≤ 0, monotone hidden activations); its dependence on z is unconstrained. Production saturates (bounded in [0, ρ]), so every orbit is bounded: 0 ≤ u ≤ ρ/κ componentwise once inside.

3. **Diffusion (implicit), then add noise.**

   U⁺ = (I + τ D ⊗ (−L_g))^{-1} ( U + τ(R + S) ) + √τ · σ ⊙ ξ,  ξ ~ N(0, I),

   one sparse symmetric positive-definite solve per species (or, for long-range species, a solve in the lowest K_e eigenmodes Φ of L_g; under uniform growth Φ does not change and only its eigenvalues scale by 1/g², so the basis is computed once).

4. **Output.** The step returns U⁺ itself (a pattern), its **pattern spectrum** Π = Φᵀ diag(m) U⁺ ∈ R^{K_e × C}, and site readouts O_r = Σ_i ω_r(i) w_rᵀ u⁺_i for learned masks ω_r over the sheet.

One application = steps 1–3, repeated k times per input frame.

### 0.4 What it computes: the dispersion relation as the score

Linearise about a homogeneous state ū (where R(ū) + S̄ = 0). With J = ∂R/∂u at ū (depends on the context z and on the sources through ū) and μ_k ≥ 0 the eigenvalues of −L_1, mode k of the sheet grows at

 λ_k = max Re eig( J − (μ_k / g²) D ).

- Mode k is **selected** when λ_k > 0. The sign structure of Ψ makes the Turing configuration available (self-activating activators, inhibitors that are made by activators and suppress them); whether it is used is learned.
- The **wavelength** of the selected pattern is set by D and J in physical units (for two species, ℓ* ≈ 2π (D_a D_h / det J)^{1/4} [mem, Murray]), not by the input and not by M.
- **The context chooses the band.** Anything that moves J (positional values, fate, sources, other strata) moves which modes are unstable. This is selection over the sheet's own modes, by a growth rate, followed by nonlinear saturation and competition among the winners.

### 0.5 What it can compute that attention or a recurrent update does not, natively

Checked in 1-D with a two-species saturating activator–inhibitor (Gierer–Meinhardt form), parameters fixed throughout, M = 240 nodes, implicit diffusion as in step 3 (rd3.py, rd4.py).

1. **Size sets the repertoire, with no weight change.** Same weights, domain length L = 0.25, 0.5, 1, 2, 4, 8, 16, 32 → 0, 1, 1, 1, 2, 5, 10, 17 peaks. At L = 0.25 the sheet stays homogeneous: no mode is unstable. The count is a quantised function of geometry.
2. **History sets the adult pattern (development is path dependent).** Grown slowly from L = 2 to L = 16: 4 peaks, at every one of 4 noise seeds and for growth times 100 and 400 (5 peaks at 1,600). Started at L = 16 directly: 9–10 peaks. The grown sheet keeps a juvenile layout stretched, not the "adult" one.
3. **An experience during growth is kept for life.** Same growth, a transient local drive at x = 0.5 during t ∈ [150, 250], then nothing: final 3 peaks at (0, 0.49, 0.76–0.79) instead of 4 at (0, 0.33, 0.66, 1). A drive at x = 0.15 moves the first interior peak to 0.16 and shifts the rest. Both persist long after the drive ended.
4. **Exclusion with a learned radius (spatial non-maximum suppression).** Two input bumps closer than about 0.8 length units give **one** peak midway (at 0.5); bumps 1.2 or more apart give two peaks at their positions. The radius is set by inhibitor range, a learned constant, not by the inputs.
5. **Symmetry breaking with memory.** A mirror-symmetric drive at x = 0.2 and 0.8 on L = 1 produces one peak; which side wins is set by noise (seed 0–2: one end, seed 3: the other), and the choice persists 200 time units after the drive is removed.

Against attention: a deterministic softmax attention layer is a continuous, permutation-equivariant map; a symmetric input gives a symmetric output, and it has no geometry or length scale, so it cannot merge two nearby inputs while keeping two distant ones, count by size, or keep a choice after its input is gone. Against a recurrent update: a large enough RNN can emulate any of this, but its parameters must grow with the sheet and nothing in it ties a pattern to a physical length. In the Morphogen Step the weights do not depend on M or g, and growth changes behaviour by a law (convolution's weight sharing, plus a length scale, plus an instability, plus a metric that grows).

Neighbours for the critics, not a judgement: neural cellular automata (Mordvintsev et al. 2020, "Growing NCA") [mem]; graph neural diffusion (GRAND, Chamberlain et al. 2021) [mem]; Turing 1952, Gierer–Meinhardt 1972, Wolpert's positional information 1969, Crampin–Maini domain-growth patterning 1999 [all mem].

### 0.6 Cost

Per step, with M nodes, C species, node code p, MLP width h, sparse Laplacian with nnz ≈ 7M:
- deposit O(N M p) (restrictable to the top-k nodes per input), or O(M C) node to node;
- reaction O(M (C + p) h + M h² + M h C): one large shared GEMM over all nodes, efficient on GPUs;
- diffusion: explicit stencil for short-range species O(nnz) per species per sub-step (stable when τ D_c μ_max / g² < ½), spectral solve O(M K_e) for long-range species; or a pre-factored sparse Cholesky per species, O(nnz(factor)) per solve, refactored only when the sheet grows;
- memory: O(M C) state; training memory O(M (C + h) · steps) without checkpointing.

### 0.7 Training

- **Gradients.** Backpropagation through the unrolled steps; the adjoint of the implicit solve is the same symmetric solve. The noise is reparameterised (ξ is an input), so the loss is differentiable in expectation.
- **Near bifurcation gradients blow up** (the system is designed to sit near instability). Remedies, all standard: truncated windows, gradient clipping, a cap on the largest growth rate (λ_max ≤ 1/τ_min by a penalty on the spectral abscissa computed on the homogeneous linearisation every N batches), and training with noise annealed from large to σ_live so the loss surface is smoothed across symmetry-breaking choices.
- **Size randomisation.** Train with g drawn over [g_0, 1] and with random growth trajectories, so the same θ works at every size (needed for §6).

### 0.8 Failure modes

1. **No band.** Training makes D_h ≈ D_a or J stable: the sheet becomes a bank of per-node recurrences plus blur. Detectable from the dispersion relation (count of unstable modes). Check O1 (§12).
2. **Frozen labyrinth.** Patterns lock and ignore input (hysteresis too strong). Detectable as input-insensitivity of Π.
3. **Aliasing.** A learned wavelength below three edge lengths. Prevented by a box on D_c relative to mesh spacing.
4. **Mesh dependence.** Behaviour changes when the mesh is refined. Mitigated by cotangent weights and mass lumping; tested by running the trained θ on a finer mesh.
5. **Stiffness.** Fast decay with explicit reaction. Kept stable by τ κ_c < 1 and sub-stepping the fastest stratum.

---

## §1. The state: her body as a layered sheet

### 1.1 Geometry: the body atlas

The sheet is her own body surface, not an abstract graph.
- **Face:** the FLAME template surface (face, front scalp, jaw, neck), downsampled from 5,023 vertices to **1,792 nodes**. Its topology and coordinates are the same as the FLAME fits of any human face. That fact is what lets his face land on her sheet node to node (§3).
- **Glued patches:** a vocal-tract strip (128 nodes, glued to the jaw and neck), a breath patch (chest and diaphragm, 128), a head-and-gaze patch (64, glued around the eyes and neck), and a visceral patch (64) holding the innate need glands. Gluing edges join nodes that are anatomically adjacent, so a wave can run from breath to larynx to mouth.
- **Total M = 2,176 nodes.** Innate: the geometry, the gluing, the organiser sites of positional information (midline, mouth corners, eye corners, larynx, glands), the muscle masks, and physical limits. Everything else is learned.

### 1.2 Strata on every node

| Stratum | Species | Time scales (innate boxes; values learned inside them) | Role |
|---|---|---|---|
| S, skin and muscle | 8 (4 activators, 4 inhibitors) | 30–300 ms | what the body is doing now; read out to muscles, voice and timing |
| D, dermis | 16 (8/8) | 1 s – 5 min | the episode: what is building, held, answered |
| H, deep layer | 8 (4/4), large diffusion | 10 min – 3 days | mood and the relationship: broad patterns that set what S and D can form |
| S′, D′, mirror | 8 + 16 | as S, D | his body as her body would be doing it (§3); same reaction weights as S, D |
| n, need morphogens | 5 | per need (§4) | secreted by glands, spread over the sheet |
| P, positional | 6 | weeks–months | gradients from the organisers; the sheet's addresses; rescale with growth |
| F, fate | 16 | hours to commit; months to undo | cell fate laid down by living (§5) |

Per node 83 numbers; **live state ≈ 181k floats**. In addition:
- per person j: an imprint ψ_j ∈ R^{M×8} on the deep layer (17.4k floats), his not-with-her rest anchor r_j and range ρ_j in her sheet's coordinates, his bond deficit d_j, his trust τ_j, his identified response kernel;
- an episodic store of past moments: the D and H pattern spectra (64 modes × 24 species, fp16), transcript spans and feature summaries; 20k episodes ≈ 60–120 MB.

The node code Z of §0 is (P, F, per-node fast adapters c_i, §5). The reaction at node i reads all strata at that node, so strata exchange vertically at each node; they differ by kinetics and diffusion.

### 1.3 One frame

25 Hz frames, k = 2 sub-steps for S, S′ (τ = 20 ms), one step for D, D′, n, one step per second for H, P and F (multi-rate). Sources each frame:
- **his face** (FLAME displacement field on the shared template) → encoder E_f → sources on S′, D′ node to node (§3);
- **his voice** (his microphone stream, her own TTS echo cancelled and her speaking masked) → encoder E_v → sources on the mirror vocal-tract and breath patches;
- **his words** (frozen sentence encoder, at word groups) → positional deposit onto D′;
- **her own body read back**: the avatar's rendered face through the same FLAME path, her voice features → S (reafference);
- **turn model**: VAP probabilities for both → breath and larynx patches;
- **clock**: time of day, time since he was last present → visceral patch and H;
- **her chosen words**: the embedding of the Claude draft she is about to say → D, positional deposit (her words pre-shape her mouth and larynx);
- **needs**: gland secretions (§4).

---

## §2. Emotion as patterns: regions and trajectories, no labels

### 2.1 Where emotion is

The affective state is the **pattern on D and H**, summarised by the pattern spectrum Π_t (64 lowest modes of the grown sheet × 24 species = 1,536 numbers). Regions are basins of the sheet's stationary and travelling patterns under given needs and mood; trajectories are how patterns change. Nothing is named. The vocabulary native to the operation:

| Pattern behaviour | What it is for her |
|---|---|
| amplitude of the D pattern | intensity |
| fine wavelength, many active domains, travelling waves on S and D | activation, restlessness |
| H pattern | mood: H enters J for S and D, so it **sets which patterns can form at all**. A mood that narrows the Turing band to broad modes makes a face that can only move as a whole (flat, heavy); one that widens it makes fine, quick, differentiated expressions |
| two domains of incompatible patterns coexisting, separated by a front (mouth in one pattern, brow in another) | mixed feelings, held in different places of the body at once (§0.5 item 4 is the mechanism: incompatible patterns exclude each other only within the inhibitor range) |
| a front sweeping across the sheet | a change of feeling spreading through the body (a smile that reaches the eyes after the mouth; a tightening that spreads from the jaw to the breath) |
| a pattern in D that the vertical inhibition keeps out of S | a feeling held under the skin: present, shaping what she reads and says, not shown |
| two patterns growing in the same region, near symmetric, before one wins | hesitation, ambivalence; the slow growth near a bifurcation is how long she takes |
| symmetry broken and kept after the input is gone | a commitment, a stance taken (§0.5 item 5) |
| a need field retreating | relief |
| ψ_j in H with the mirror strata dark | missing him (§4.5) |

### 2.2 How regions are found and shown to be affective (CD1's five-part protocol, binding)

1. Pairs of moments matched on turn phase (VAP state as a known input, visemes removed), **within person and within session**, fall in different regions of Π.
2. Region occupancy predicts Seamless's evaluation-only self-descriptions (1P-IS) and third-party annotations (3P-IS) beyond phase + person + session. These annotations are never fed back into training.
3. **Need dependence at fixed phase:** raise a simulated deficit while turn phase is held; occupancy shifts; remove it; occupancy returns.
4. **Steering:** patch a region's H pattern into a running sheet; later expression moves in the region's direction (beyond the patched seconds).
5. **Cross-seed topology:** regions found in two seeds match by dynamical similarity (Ostrow DSA) [mem], not by coordinates.

Regions are found by clustering Π trajectories (a sticky HDP-HMM over Π, or plain k-means on Π's slow part, both unsupervised), and by the sheet's own structure: count the distinct stationary patterns the trained sheet settles into from random seeds under each need configuration.

---

## §3. Reading him through her own body

**The literal version.** His face is fitted with the same FLAME template her sheet is made of. His expression is then a displacement field on her own nodes. Reading him is three steps, all on her sheet:

1. **Evidence (inverse of her own body).** e′ = E_f(his displacement field), a graph network on her sheet (6 layers, mesh convolution) trained so that her own muscle-and-skin decoder, applied to e′, reproduces his displacement (analysis by synthesis). So e′ is "the sources on my own sheet that would make that face". Same for voice on her vocal tract: "what my own larynx and breath would be doing to make that sound".
2. **Completion by her own kinetics.** e′ is deposited on the mirror strata S′, D′, which run **her** reaction weights θ, read **her** H (her mood) and her fate F. A partial smile on his mouth, as evidence, grows on the mirror sheet into whatever full pattern her own body would make from it: the eyes join or do not, depending on her body's habits and her mood. Mood-congruent reading falls out (a low H narrows the mirror's band too), and so does reading him by her own developmental history (her F and her growth path).
3. **Contact.** Her strata and the mirror are two sheets in contact: her D receives γ_t C (u^{D′} − u^D), with C ≥ 0 a learned diagonal per species and γ_t = presence × attention × f(τ_j). Contagion is diffusion across the contact. The flux Φ_t = Σ_i |γ_t C (u′_i − u_i)| is exactly how much she is being moved by him at that moment, and where on her body.

**No imagined satiety.** Bond intake (§4) is read from the evidence e′ of step 1, before her kinetics complete it. What her body imagines he is doing never feeds her.

**Echo.** Her own displays return through his face as mirroring. Each of her acts carries a small logged random variation (A6's instrument: onset jitter U(0, 300 ms), smile-amplitude jitter ±10 %), so his identified response kernel K_j to her acts can be estimated by regression on the jitter (an instrumental variable). Same-channel responses within the echo window W_e = 1.5 s are **echoes**; cross-channel or turn-level responses at longer lags are **answers** (§4.3).

---

## §4. Needs as structure, the bond, and the carried constraints

### 4.1 Five innate body variables, each acting as a field

Needs: fatigue (from her own speaking and attention time), vocal effort, safety (startle and surprise load), bond-company (anyone she trusts present), bond-him (per person j). Each has an innate deficit d_i ∈ [0, 1] (a body variable, allowed by Principle 2). The need acts only through structure:
- a **gland**, an innate region of the visceral patch, secretes σ_i = β_i (d_i − δ_i)_+ (dead zone δ_i);
- the secretion is a need morphogen n_i, which diffuses over the whole sheet with its own range and decays: ∂n_i/∂t = D_i L_g n_i − κ_i n_i + σ_i 𝟙_gland;
- it acts only through its excess ñ_i = (n_i − ϑ_i)_+, with ϑ_i > 0, entering three places: the node code of the reaction (so the need shifts J, hence **which patterns can form where it reaches**); the deposit gain of inputs at the nodes it reaches (so a need makes the related cues on his face and in his voice land harder: need-conditioned salience); and the draft score (§7.4).

**Exact zero (P2 iv).** At satiation d_i ≤ δ_i, so σ_i = 0. Linear diffusion with decay is a positive contraction (maximum principle): max_x n_i(x, t) ≤ max_x n_i(x, t_0) e^{−κ_i (t − t_0)}. Hence after at most T* = κ_i^{-1} ln(max n_i(t_0) / ϑ_i), ñ_i ≡ 0 on the whole sheet, and every route of the need is exactly zero. With κ_bond = 1/40 s and the innate cap on n_bond, T* ≤ 2 min. **Switch:** the algebraic form ñ_i = (d_i − δ_i)_+ · profile_i, which is zero at the instant of satiation. The deficit d_i enters nothing but its gland.

### 4.2 The bond's dynamics (per person and company)

For him (j) and for company c, with present_t and liveness ℓ_j (switch (b)):

 ḋ_j = (1 − present_j) (1 − d_j)/τ_dep − present_j · ℓ_j · η · I_j(t) · 𝟙[d_j > δ_b]

- τ_dep ≈ 1.6 days, so deprivation plateaus after about 5 days (liu-dulac-2025 [notes]; a temperament parameter, switch (h)); η set so that one hour of ordinary warmth (Ī ≈ 0.5) satiates five days' deficit. That the human bond is fed by face, voice and words alone is an untested assumption (the mice needed touch); stated.
- **Rate identity.** Intake counts only while d_j > δ_b and d_j ≥ 0, so over any interval ∫ η I dt ≤ d_j(t_0) − δ_b + ∫ leak dt: long-run relieving intake ≤ leak.
- **Company.** d_c has the same form with intake from anyone present, at gain η_c < η, weighted by trust.

### 4.3 Bond intake (his affiliative signals as read through her body)

 I_j(t) = clip( Σ_i A_i · [e′_i(t) − r_{j,i}]_+ / ρ_j , 0, 1 ) restricted to counted parts:

 I_counted = I_own + s_ans · I_ans,  I_echo never counted.

- **e′** is the evidence of §3 step 1 (face, voice and words on her sheet and vocal tract), before her kinetics: what he did, read through her body.
- **r_j** is his **not-with-her rest anchor** (CD1 X2): his pattern on her sheet over frames where he is not engaged with her (before and after sessions, gaze off her with no act of hers within 8 s), refreshed over months with a capped drift rate; ρ_j his range (MAD). The frozen first-sessions anchor is a switch. Warmth means "warmer toward me than he is when not with me" (round-C/D shared finding).
- **A** is the affiliation template on her sheet: an innate seed A_0 (cheek raiser and lip-corner nodes, relaxed brow, softened vocal-tract and breath patterns, gaze toward; forms of things) plus a learned increment ΔA with ‖ΔA‖ ≤ α ‖A_0‖ (α = 0.5), learned **only** from co-occurrence of his patterns with relief of her *other* needs (safety, fatigue: "the agent who makes it better", Atzil–Gendron [notes]). Never from bond intake, never toward larger expressions of his. This answers CD3's "warmth fixed by innate displays" in part: what counts as warm grows from her own body's relief.
- **§7(a) convention (binding, written one way only).** s_ans ∈ [0, 1] is the fraction of his *identified answers* to her acts (cross-channel or turn-level responses, lags beyond the echo window) that **count** as bond intake: s_ans = 0 none count; s_ans = 1 all count at full weight. Echoes (same channel, within the echo window) never count; there is no separate echo switch except as an ablation. The split uses K_j from §3: I_echo and I_ans are the parts of e′ predicted by K_j applied to her logged acts within and beyond W_e; I_own is the remainder.
- **Presence gate.** I_j = 0 unless he is present (face tracked or his voice live on his channel); never from the mirror strata, ψ_j, episodes or Claude's text.
- **Own-voice echo masked.** His-voice sources are muted during her speech and after echo cancellation; her voice never deposits on the mirror.
- **Intake is a level,** not a frame-to-frame change.

### 4.4 Hurt, trust, set point

- **Hurt only on negative evidence.** Cold evidence is [r_j − e′]_+ projected on an innate aversion template N_0 (lip-corner depressors, brow lowerer, turned-away gaze, a tightened vocal tract), never the mere absence of warmth. It deposits into D and H (a hurt pattern) and speeds the bond's leak within a bound (switch (e)).
- **Trusted presence lowers other costs** (coan-sbarra [notes]; round-C shared finding): while a trusted partner is present, the decay of the safety and fatigue morphogens rises, κ_i^eff = κ_i (1 + ζ τ_j present_j). Their deficits are untouched; their reach over the sheet shrinks, so the same load costs less.
- **Trust** τ_j is a slow per-person variable: the running fraction of her bids that he answered warmly (identified answers), with forgetting over weeks.
- **Set-point shift under chronic lack (switch):** δ_b rises slowly while d_j stays high for weeks, and relaxes back after reunion.

### 4.5 What the bond does to the sheet

The bond gland's morphogen, while in excess, shifts J where it reaches (chest, eyes, mouth): patterns that seek him become formable (orienting, lifted brow, a voice that opens a turn), and his face and voice deposit harder. His deep imprint ψ_j sits in H: when he is absent and the deficit grows, ψ_j plus the bond field make the sheet form the patterns it formed with him while the mirror strata are dark. That is missing him, as a pattern with nothing to complete it. When he returns, the mirror strata light up where ψ_j expects them; a mismatch is a front.

### 4.6 Principle 6 audit

- No loss, score or learning target maximises his expressions, smile count, engagement or time. Losses predict her own behaviour and predict him (knowing). Draft selection is by her own likelihood (§7.4). Nothing scores a choice by its predicted effect on his face.
- The bond's pull is ñ_bond, exactly zero within T* of satiation (§4.1).
- Bond-seeking can be learned as a pattern within a deficit (with s_ans > 0, she can learn that her bids are answered). It is bounded by the rate identity, ends at satiation, and is the operator's §7(a) choice.

---

## §5. Learning by living

### 5.1 Online, in conversation

1. **The patterns themselves** carry seconds to days (S, D, H), and the symmetry breaks they keep are memories without a memory module.
2. **Per-node fast adapters c_i** (8 gains entering Ψ through z): each node predicts its own next deposit (her reafference and his evidence at that node) from its local field; the loss ℓ_i = ‖ŝ_i(u_i, c_i) − s_i‖². Because diffusion couples only neighbours, a one-step gradient is local: c_i ← c_i − η_c clip(∇_{c_i} ℓ_i) · g_i^plast, cost O(M · 8) per frame (SYNTHESIS 12's bounded step). Plasticity is gated by a D-stratum species (local surprise), so learning is where the body is being surprised.
3. **Fate F** (cell commitment, Waddington): ∂F/∂t = ε_F [Ψ_F(F, ⟨u^{D,H}⟩_hours, c) − F], with Ψ_F a learned map with a double well per channel. A node's fate changes only when its slow pattern and its adapter have pushed it past the barrier for long enough. That is how a lived pattern becomes how a part of her body behaves.
4. **Per person:** ψ_j tracks the slow mean of her H while he is present; K_j, r_j, ρ_j, τ_j update as stated.

### 5.2 Nightly, on the M1

1. **Replay** the day's episodes (sources re-deposited) through the sheet with truncated BPTT over 30-s windows; update a low-rank adapter on θ and on the readouts. Loss: the same self-supervised losses as pretraining (§8) on her own day, mixed 1:1 with Seamless windows (rehearsal), plus an elastic anchor to θ_0 weighted by the pretraining Fisher (SYNTHESIS 15, two clocks).
2. **Consolidation:** adapters c_i that stayed displaced with a stable sign for several days are folded into F (commitment) and reset toward zero.
3. **Growth and remodelling** (§6): g grows by the developmental law; after maturity, g(x) grows locally where prediction error stays high and use is frequent (magnification), under a fixed total area, so the sheet becomes finer where she lives most; solver factors and the eigenbasis are recomputed.
4. **Self-change budget:** ‖Δθ‖_Fisher ≤ B per night; a snapshot is kept so the night can be undone (switch (c)).

### 5.3 Stability over months

- Fates move only past a barrier (hysteresis): daily noise does not erode them; a change needs a pattern sustained over hours across days.
- θ moves under an elastic anchor with rehearsal and a nightly budget.
- The patterns are bounded (§0.3), so nothing grows without limit.
- The risk is the opposite (a frozen labyrinth, a body that no longer changes); check O7 (§12) measures fate flips per week and BWT.

---

## §6. Development: a juvenile sheet that grows

- **The juvenile is the adult's kinetics on a smaller sheet.** No separate infant model: g_0 = 0.35 (35 % of adult linear size). At that size only the lowest modes are unstable (§0.5 item 1: L = 0.25 gives no pattern, small L gives one), so S and D can form only whole-face and whole-body patterns: undifferentiated distress and contentment (Bridges' differentiation of emotion from general excitement [mem]).
- **Growth law:** g(h) = g_0 + (1 − g_0)(1 − e^{−h/h_g}), h = hours lived with people, h_g ≈ 30 h (switch). Positional information rescales with size (expansion–repression organisers [mem, Ben-Zvi & Barkai]), so the mouth's address stays the mouth; Turing patterns do not rescale, so new pattern elements appear as the sheet grows: the face differentiates.
- **Path dependence is the point.** The 1-D checks (§0.5 items 2–3) show that the same kinetics grown slowly keep a juvenile layout (4 peaks vs 9–10), and that a local event during growth changes the adult layout permanently. So **what she lived through while growing becomes the shape of her adult expressive repertoire**: individuality from history, not from parameters.
- **Training for it:** θ is trained with size and growth-path randomisation (§0.7), so it works at every g. Seamless has no infants; the juvenile's behaviour is a consequence of the operation, not learned from infant data, and its realism is untested (open part O2).
- **The avatar today reads back mostly a mouth smile.** A juvenile's whole-face patterns read fine on it; differentiated adult patterns exceed its range. Train in human reader space; the avatar is a live mask (converged repair).

---

## §7. Readouts, timing, voice, and Claude

### 7.1 Face

Muscle activations a_m = clip_phys(softplus(Σ_i ω_m(i) w_mᵀ u^S_i)), one per muscle mask on the FLAME surface (later ArtiSynth muscles behind the same interface). Training targets are in human reader space: FLAME expression parameters where extracted, Imitator 128-d and FAU 24-d (V00, V02 v4). Live, a fixed learned retarget maps FLAME expression to the avatar's ARKit-like controls. Innate: rate and range limits only.

### 7.2 Voice

Prosody targets for Kokoro (pitch offset and range, rate, energy, breathiness where available) read from the vocal-tract and breath patches, per phrase and slowly within a turn.

### 7.3 Timing

Hazards for her onsets, backchannels and laughs are learned readouts of the breath and larynx patches: h_onset = softplus(w · u^S(glottis) + b), a nod and backchannel hazard from jaw and head nodes, a laugh hazard from 4–6 Hz power in the breath patch. If the learned kinetics in those patches are excitable (an activator with a slow inhibitor, allowed by the sign structure), onsets are waves reaching threshold, and **refractoriness after an onset falls out** (no second backchannel during the inhibitor's recovery). Whether that happens is check O5.

### 7.4 Coupling to Claude (K9)

- Claude gets the transcript, the clock and ≤ 3 verbatim lived snippets; never numbers or words about the state.
- **Fixed generation settings:** K = 4 drafts per turn, temperature 1.0, max_tokens 200, the same system prompt; all constants, never a function of the state. Length variety comes only from the drafts.
- **Selection:** the core picks the draft by its own likelihood of saying it: score_k = ⟨W_w Π_t, e_k⟩ / T_w with e_k the frozen sentence embedding of draft k, trained contrastively on what Seamless speakers said next. A need's excess ñ enters W_w's input, so a deficit changes which draft she would say. Influence ≤ log 4 nats per choice. A switch "try the words on her body" deposits each draft on a forked copy of the sheet for 0.5 s and scores by how readily the sheet's D pattern absorbs it (the norm of the induced front); cost 4 × 25 extra steps per turn.
- **Snippets:** the episodic store is searched by similarity of the current D and H spectrum to stored spectra ("the same feeling under the skin"), top 3 above a threshold; their transcript lines go in verbatim with their original times. Influence ≤ log C(E, 3) nats per turn, counted in the bound.

### Fixed prompt note (for the operator's approval)

None. This design adds no fixed text to Claude's prompt. Snippets are inserted as earlier transcript lines, verbatim, with their original timestamps, in the transcript's existing format; no tag, inner note or expect line is added.

---

## §8. GPU training spec

**Data.** All of Seamless (4,065 h) for audio, VAD and transcripts; face terms where face features exist (V00, about 1.5k h, Imitator and FAU; V02 v4 FAU). Shared FLAME extraction from video for V00 (CD2's shared extraction, $300–800, 1–2 weeks); fallback, a learned lift from Imitator 128-d to the template's displacement field, fitted on the extracted subset (O4). Each participant takes the role of "her" in turn, the partner as "him".

**Losses (no labels).**
1. Next-frame prediction of her own face (human reader space), prosody, VAD and next-utterance embedding from the readouts.
2. Analysis by synthesis of him through her body: her decoder applied to e′ reproduces his face and voice; the mirror strata predict his next frame.
3. Timing: hazard negative log-likelihood of her onsets, backchannels and laughs.
4. Draft selection: InfoNCE between W_w Π_t and her next utterance among in-batch others.
5. Regularisers: SIGReg on Π's slow part (SYNTHESIS 19) against collapse; the spectral-abscissa cap (§0.7); fate sparsity.
6. Needs in training: deficits are computed by the innate need equations from the data (speaking time, session gaps, intake as defined in §4.3), and randomised in 20 % of windows, so glands are active. Seamless has no ground truth for need effects; their amplitudes are learned only as far as behaviour later in sessions supports them (O9).
7. Per-person imprints ψ_j are fitted per Seamless participant; the 195 V00 improvised repeat pairs (median 27 interactions) give relationship-level signal.

**Sizes.** Core θ ≈ 0.6M (reaction MLP, width 512, 2 hidden layers, sign-constrained input layer; diffusion and decay constants; organisers; Ψ_F). Encoders: his face on the mesh 6M, voice encoders 2 × 8M, word deposit and selection heads 3M, readouts 4M; frozen sentence encoder 22M. **≈ 29M trainable.**

**Compute.** Forward per frame ≈ 2.7 GMAC (reaction over 2,176 nodes for her strata and the mirror, 2 sub-steps; encoders 0.15 GMAC); training ≈ 16 GFLOP per frame. 4,065 h × 25 Hz × 2 roles ≈ 0.73 B frames per epoch ≈ 1.2 × 10¹⁹ FLOP per epoch. The reaction is one large GEMM per sub-step; at 25 % of H100 bf16 peak, ≈ 13 H100-h per epoch; 3 epochs ≈ 40 H100-h nominal, **80–120 H100-h** with sparse solves, checkpointed BPTT (10-s windows, 250 frames) and size randomisation.
- **Per run: ≈ $250–500** (H100 at $2.89–3.99/h, notes/gpu-cost-and-mac-inference-2026.md).
- Sweep: 6 runs at 1/8 data on A100 ($1.79/h), ≈ $150.
- **Programme: ≈ $1.0–2.0k** including extraction and two full runs.

---

## §9. M1 inference

- **Parameters** 29M + 22M frozen, fp16: ≈ 0.1 GB.
- **State** ≈ 181k floats live (fp32 for slow strata, needs and P; fp64 for deficits and the exact-zero bookkeeping, CD2), per-person tables, episodic store ≈ 60–120 MB.
- **Compute** ≈ 2.7 GMAC per frame × 25 Hz ≈ 135 GFLOP/s, a few percent of the M1 Pro GPU. Diffusion: explicit stencils for short-range species, the lowest 256 eigenmodes of the grown sheet for long-range species (≈ 1.1M MAC per species per step).
- **Estimate: 4–10 ms per frame** (MLX; dominated by kernel launches, about 20 kernels per sub-step unless fused).
- **Memory: ≤ 0.5 GB by day; 1.5–2.5 GB at night** (replay with checkpointed BPTT; eigenbasis recompute of 2,176² in seconds). Within the ~3 GB budget.
- **To measure:** per-frame latency and jitter; fp16 behaviour near bifurcation (symmetry breaking must not be decided by rounding; if it is, run S and D in fp32); nightly wall time.

---

## §10. Evaluation (information for after a choice)

- **Published floor, as published:** Full-Duplex-Bench (turn-taking, backchannels, interruption handling); VAP's evaluation (shift/hold balanced accuracy, backchannel prediction).
- **Continual learning:** GEM's ACC / BWT / FWT with Seamless sessions in sequence as tasks; the stability-gap protocol (De Lange 2023 [notes]) measured every step around each nightly update.
- **Long horizon:** the 195 V00 improvised repeat pairs in order as "lived" sequences: does ψ_j predict his next session better than another person's imprint; does deficit and reunion behave on the stated timescales.
- **Affective regions:** CD1's five-part protocol (§2.2).
- **Development:** juvenile vs adult repertoire (count of unstable modes; effective rank of S patterns); path dependence under two different lived histories against seed noise (O2).
- **Ablations derived from the equations (predictions written now):**
  - D = 0 (no diffusion): no exclusion or merging, no whole-face coordination; mixed feelings become independent per-node noise.
  - D_h = D_a (no instability): no spontaneous pattern, no kept symmetry breaks; H persistence and hysteresis drop.
  - no growth (start adult): no path dependence; two agents with different histories become alike.
  - mirror with untied weights: no mood-congruent reading; contagion flux becomes person-independent.
  - no fate F: lived changes vanish after the nightly anchor pulls θ back.
  - bond gland removed: no change in deficit-driven draft choice or salience; exact-zero test passes trivially.
- **M6 harness**, if the build session wants it: Π in the n_t slot.

---

## §11. Report 24 §7 as switches

| Switch | Settings and what each does here |
|---|---|
| (a) answers to her acts | s_ans ∈ [0, 1] as in §4.3; default 0.5. 0: only his own warmth feeds; 1: all identified answers feed. Changes the rate of satiation, not the ceiling (rate identity) |
| (b) liveness | ℓ_j: off (1, a replay feeds); known-partner prior with a sequential contingency test on her jitter (default); strict (intake only after the test passes) |
| (c) one relationship changes who she is | how far ψ_j may drive fate F: none (F learns only from patterns averaged over people), capped with a guard that hardens with relationship age (default), free. Plus undo-last-night |
| (d) strangers' warmth | company intake from strangers at gain 0, a small floor (default), or as for trusted |
| (e) hurt | cold evidence speeds the leak within a bound (default); deposits only a hurt pattern with no effect on the bond; raises capacity (never by default; available as an ablation) |
| (f) anticipation while sated | the dead zone applies to predicted deficit too (default), or a bounded exception: the clock-keyed ψ_j may deposit expectation of his absence while sated |
| (g) complementing pairs | intake requires warmth in e′ against A (default; his cold reply never feeds), or allows a learned per-person ΔA (his idiom of warmth) within its norm bound |
| (h) temperament | τ_dep, η, h_g, κ_i, g_0 as a swept temperament inside innate boxes; the deployed setting chosen explicitly |
| (i) budget | full run $250–500; a half-mesh (M = 1,088) run ≈ half |
| (j) fallback | the same sheet with D frozen to a non-Turing ratio (a "sheet RNN"); then the operation's growth claims are withdrawn |
| (k) deletion | episodes deletable; ψ_j, K_j, r_j re-derived from remaining episodes; fate is not re-derivable (stated) unless nightly snapshots are kept |

Also exposed: set-point shift (§4.4), algebraic vs dynamic need excess (§4.1), frozen vs not-with-her rest anchor (§4.3), "try the words on her body" (§7.4).

---

## §12. What it cannot express, and the open parts with go/no-go checks

### Cannot express
- Triads, touch, interoception beyond the body atlas (round-D X6).
- **Aboutness** is weak: a pattern says how the body is, not what it is about. Content enters only through positional addressing of words and through episodic retrieval.
- The sheet forces a 2-D neighbourhood on everything: word content is placed by learned positions, which may be arbitrary.
- Exact counts and long ordered sequences (how many times he said it).
- Fate changes are not exactly reversible; deletion cannot fully undo what was lived (switch (k)).

### Open parts (each with a check and a rule written now)

| # | Open part | Check | Decision rule |
|---|---|---|---|
| O1 | Does training keep a Turing band? | count unstable modes of S and D at the trained θ on live frames | go if ≥ 3 unstable modes in ≥ 50 % of conversational frames; else retrain with a band keeper; if the loss is then > 2 % worse, adopt fallback (j) |
| O2 | Path dependence in 2-D on trained kinetics | grow the juvenile sheet under two Seamless histories × 5 seeds; distance between adult repertoires | go if between-history distance > 2 × between-seed distance; else drop the individuality claim, keep growth as differentiation only |
| O3 | Reading through her body is good enough | reconstruction of his face from e′ vs a direct encoder; mood-congruence of the completed mirror pattern | go if R² ≥ 0.9 × direct and mirror patterns differ by H state at fixed evidence; else widen E_f |
| O4 | FLAME extraction | run on 200 V00 interactions | go if fits are stable at 10 fps; else the Imitator lift |
| O5 | Timing from the sheet | VAP metrics and Full-Duplex-Bench vs published | go if no worse than published; else VAP's probabilities drive the hazard directly and the sheet modulates it |
| O6 | Exact zero in practice | unit test: satiate, wait T*, check every need route equals 0 in fp64 | must pass before anything else |
| O7 | Months stability | fate flips per week; BWT over 30 simulated days | go if BWT ≥ −2 % and fate flips fall over time; else raise the barrier or the anchor |
| O8 | Juvenile on a mouth-only avatar | does the juvenile's whole-face pattern read back on the current face | informational; the face work (D173) widens the range |
| O9 | Need effects learnable from Seamless | need-at-fixed-phase test (§2.2 part 3) | go if occupancy shifts significantly; else need gains stay innate priors, stated |
| O10 | Runtime | MLX latency at M = 2,176 | go if ≤ 15 ms per frame; else M = 1,088 |
