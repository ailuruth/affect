# C5. The Fault Body: rate-and-state rupture as the core operation (IS-v2 round C, new primitive, field: seismology and fault mechanics)

Written 2026-12-01 by an independent round-C designer. Binding sources read: round-C/00-brief.md, problem-internal-state-v2.md, problem-internal-state.md, brief.md (Principles), constraints.md, round-A/00-designer-brief.md (with Addendum 2), round-A/00-primitive-addendum.md, round-B/00-brief.md §3 item 3, report.md Report 24 §7. Checked for sameness only: candidates.md, F5 (hysterons; rate-independent by its own property P2) and F6 (stick–slip turn floor with a Stribeck law). Notes relied on: notes/gpu-cost-and-mac-inference-2026.md, notes/meta-2025-seamless-interaction.md, notes/sweep-2026-12/SYNTHESIS.md (ingredients 12, 15, 17, 18, 21, 22), notes/lopez-paz-ranzato-2017-gem-metrics.md, notes/de-lange-2023-stability-gap.md, notes/full-duplex-bench.md. Seismology is cited from memory and marked **[mem]**: Dieterich 1979 and Ruina 1983 (rate-and-state friction, aging and slip laws); Rice 1993 and Lapusta et al. 2000 (quasi-dynamic radiation damping, regularised friction); Dieterich 1994 (seismicity-rate response to a stress step, Omori decay from rate-and-state nucleation); King, Stein and Lin 1994 (Coulomb stress transfer, stress shadows); Okada 1992 (elastic Green's functions); Ogata 1988 (ETAS); Zhuang, Ogata and Vere-Jones 2002 (stochastic declustering); Gutenberg–Richter; Schorlemmer et al. 2005 (b-value as a stress meter); Shapiro et al. 1997 (the triggering front of injected pore pressure, r ∝ √(4πDt)); Obara 2002 and Rogers and Dragert 2003 (tremor and slow slip); Segall 2010 (geodetic slip inversion) [all mem, unchecked].

---

## §0. The operation: RUPTURE (a rate-and-state fault layer)

### 0.1 The idea in one paragraph

A sheet of N frictional patches is loaded by the input, each patch at a rate set by how well the input matches its key. A patch does not release in proportion to its load. It holds, because its strength heals with the logarithm of how long it has been still, and then it slips, because slipping weakens it. A patch that slips drops its own stress and moves its neighbours' stress up or down through a fixed signed elastic kernel, which can bring them to slip in turn (a cascade) or quiet them (a shadow). The output is the slip-rate field, mixed into values: what broke, how much, now. Where attention computes "which keys match this query, mix their values", RUPTURE computes "which loads, accumulated over time against strengths that heal in stillness, have now given way, and what did their giving way set off".

### 0.2 Inputs, outputs, state (shapes)

Per step t (Δt = 0.1 s in the core; the operation is rate-agnostic):

| Symbol | Shape | What |
|---|---|---|
| x_t | ℝ^d | input feature (any token or frame) |
| p_t | ℝ^N_{≥0} | external "pore pressure" (an optional second input that weakens patches; zero if unused) |
| τ_t | ℝ^N | shear stress per patch (carried) |
| ψ_t = ln(v₀θ_t/D_c) | ℝ^N | log state variable: θ is the contact age (carried) |
| v_t | ℝ^N_{>0} | slip rate (carried; output) |
| u_t | ℝ^N_{≥0} | cumulative slip (carried; used by learning) |
| y_t | ℝ^{d_v} | output: slip-weighted mix of values |
| φ_t | ℝ^N | proximity to failure (output) |

Parameters: loading keys A ∈ ℝ^{N×d}, unloading keys B ∈ ℝ^{N×d}, biases; per patch friction a_i, b_i > 0, critical slip D_{c,i} > 0, normal stress σ_i > 0, self-stiffness k_i > 0; patch geometry x_i ∈ ℝ³, unit normal n_i, unit rake r_i (for the kernel); a low-rank residual U, V ∈ ℝ^{N×r}; values W ∈ ℝ^{N×d_v}. Constants f₀, v₀, radiation damping η, a slip-rate ceiling v_max.

### 0.3 Equations

**Loading (content-addressed, parallel over t).**

ℓ_t = softplus(A x_t + β_A) − c_B·tanh(softplus(B x_t + β_B)) ∈ ℝ^N

Loading is mostly positive (tectonic); a bounded unloading part lets an input relieve stress without slip (aseismic relief).

**Effective normal stress.** σ̄_{i,t} = max(σ_i − p_{i,t}, σ_min).

**Stress balance (quasi-static elasticity with Coulomb transfer).**

dτ_i/dt = ℓ_{i,t} − k_i v_i + Σ_{j≠i} C_ij v_j,    C = Γ(geometry) + U Vᵀ (zero diagonal)

Γ_ij is the Coulomb failure stress change on patch i per unit slip on patch j: the shear change resolved on i's rake plus μ′ times the unclamping of i's normal. It is computed from the patch geometry by a smooth dipole-like kernel with a four-lobed angular factor,

Γ_ij = κ · Y(n_i, r_i, n_j, r_j, ê_ij) / (‖x_i − x_j‖³ + ε³),

with Y a learned low-degree polynomial in the dot products of the five unit vectors (so the lobes, positive in front of and behind a slip and negative to its sides, are learned, not fixed) [form after Okada and King–Stein–Lin, mem]. Γ is evaluated only on the k_nbr = 32 nearest patches; far interactions go through U Vᵀ.

**Friction (regularised rate-and-state, solved for v).** At each substep the slip rate solves

τ_i − η v_i = σ̄_i a_i · asinh( (v_i / 2v₀) · exp( (f₀ + b_i ψ_i)/a_i ) ),    v_i ≤ v_max.

The left side falls and the right side rises in v, so the root is unique. Three Newton steps in log v from the previous value. Away from very small v this is

v_i ≈ v₀ · exp( (τ_i/σ̄_i − f₀ − b_i ψ_i) / a_i ).

So the slip rate is a Boltzmann factor: stress over a "temperature" a_iσ̄_i, minus a strength b_iψ_i that heals with time.

**State (aging law), exact over a substep h at constant v.**

θ_i ← D_{c,i}/v_i + (θ_i − D_{c,i}/v_i) · exp(−v_i h / D_{c,i}),    then clip θ_i ≤ θ_max.

While still (v small), θ grows by h per substep: θ is the time since the patch last slipped, and strength grows as b ln θ. While slipping fast, θ collapses to D_c/v: the patch weakens.

**Slip.** u_i ← u_i + v_i h. Substeps S = 4 per Δt, adaptive up to S_max = 16 when max_i v_i h / D_{c,i} > 0.5.

**Outputs.**
- y_t = Wᵀ v̄_t, with v̄_t the substep-mean of log(1 + v_t/v_ref): what slipped, mixed by value.
- φ_t = τ_t/σ̄_t − f₀ − b ⊙ ψ_t: how near each patch is to giving way.
- ψ_t: per-patch clocks of stillness.
- A side catalog (non-differentiable, for memory and learning): an event is a maximal run of v_i > v_seis on a connected set of patches, with its time, patches, moment M = Σ_i Δu_i, and the input context.

### 0.4 Cost

- Loading: O(T N d) and parallel over time (it depends only on x_t). For N = 4096, d = 512: 2 MFLOP per step.
- Recurrent part per substep: O(N k_nbr) for Γ, O(N r) for U Vᵀ, O(N) for the Newton and aging updates. N = 4096, k_nbr = 32, r = 64: about 1.5 MFLOP per substep, 6 MFLOP per step at S = 4.
- Memory: state 5N floats per sequence; training O(T N) with recomputation over windows.
- The recurrence is nonlinear and cannot be parallel-scanned. It is elementwise plus a sparse and a low-rank product, so one fused kernel per substep is the realistic implementation (§7).

### 0.5 What it computes that attention or a recurrent update does not, with concrete examples

1. **Strength that grows with the logarithm of stillness.** Feed the same loading pulse after a quiet hold of 2 s, 20 s or 200 s. Each patch's strength has grown by b ln(hold), so the release comes later and, once it comes, is larger (more stored stress is released through the weakened patch). One patch with three numbers (a, b, D_c) carries this over six decades of time. A linear SSM forgets a hold exponentially, with a time constant fixed per channel; attention has no notion of accumulated stillness at all without positional machinery. [The slide–hold–slide law, Dieterich 1972/1979, mem.]
2. **Same input, all or nothing, with sizes of every scale.** Whether an input produces nothing or a cascade over hundreds of patches depends on the hidden phase of loading. With heterogeneous patches and a near-critical kernel, release sizes are heavy-tailed (Gutenberg–Richter-like). Attention is Lipschitz in its input at fixed temperature; an RNN can be chaotic, but it has no explicit "loading phase" that an observer can read.
3. **Clock advance.** A stress kick Δτ to a patch moves its next release earlier. In the plain Coulomb limit the advance is Δτ/ℓ whatever the phase; rate-and-state nucleation adds that a kick late in the cycle triggers almost at once and a kick early in the cycle only shifts a far-off release. The same remark "does nothing" early and "sets it off" late, and both are the same mechanism.
4. **Aftershock decay out of nucleation, not out of a written kernel.** For a population of patches hit by a stress step, the release rate follows R(t)/r = 1 / {[exp(−Δτ/(aσ̄)) − 1] exp(−t/t_a) + 1}, with t_a = aσ̄/ℓ [Dieterich 1994, mem]. That is ~1/t decay that ends after t_a, and t_a shortens when loading is faster. A step in → a decaying train of re-releases out, whose length depends on how hard the system is being driven.
5. **Signed spatial cascades.** Slip on one patch brings some neighbours closer to failure and pushes others away (stress shadows), so one event can both set off a train and silence a region for a time. Message passing passes features; here what passes is stress, and its effect is gated by each receiver's own healed strength.

### 0.6 How it is trained

- **Gradients through the friction solve:** implicit-function theorem on the scalar equation F(v; τ, ψ, σ̄) = 0 per patch: ∂v = −(∂F/∂v)⁻¹ (∂F/∂τ ∂τ + ∂F/∂ψ ∂ψ + ∂F/∂σ̄ ∂σ̄). Exact, O(N).
- **Aging update:** closed form, differentiable.
- **Stiffness:** near failure ∂v/∂τ = v/(aσ̄) is huge. Remedies, all used:
  - **a homotopy on a:** train with a_eff = a + a_T and anneal the extra "temperature" a_T from large (smooth creep: the layer behaves like a gated leaky integrator) to zero (sharp ruptures);
  - radiation damping η and the ceiling v_max bound the slip rate;
  - all losses read log v, not v;
  - truncated BPTT over 30-s windows with the state carried (stop-gradient between windows), per-patch gradient clipping.
- **Parameterisation:** a, b, D_c, σ, k in log space; the regime number ρ_i = (b_i − a_i)/a_i and the stiffness ratio k_i/k_{c,i} with k_c = σ̄(b − a)/D_c kept inside learned bands by a soft prior, so the sheet holds three kinds of patch: velocity-weakening and stiff-enough-to-stick (ruptures), velocity-strengthening (steady creep), and near-neutral (slow slip and tremor).
- **Subcriticality:** after every update, C⁺ (the positive part of C) is rescaled so that the branching ratio n = ρ(diag(1/k) C⁺) ≤ n_max = 0.9. Expected cascade size stays ≤ 1/(1 − n).

### 0.7 Failure modes

- **Regime collapse:** all patches creep (the layer becomes a leaky integrator) or all lock (nothing ever slips; dead patches). Repairs: the band prior on ρ_i and k_i/k_{c,i}; revival of patches that have not slipped in a long time and carry no gradient (selective reinitialisation, SYNTHESIS 17).
- **Runaway cascades:** prevented by the branching projection; system-wide events remain possible but rare.
- **Stiff-solver blowups:** adaptive substeps, v_max, fp32 for the sheet.
- **Healing without end:** θ_max caps the clock (default 90 days).
- **The catalog is non-differentiable:** it is used for memory and for the online learning rule (§5), never inside a training gradient.

---

## 1. The state

The agent is built around one RUPTURE sheet, her **crust**, plus a second sheet run on the same parameters, her **model of his crust** (the shadow crust, §3). Everything else is an encoder into loading, a readout from slip, or a slow store.

### 1.1 The crust

| Part | Size | What |
|---|---|---|
| Patches | N = 4096 active + 512 dormant | four initial depth bands by recurrence time: band 0 (1536 patches, recurrence ~0.3–3 s), band 1 (1536, ~3 s–5 min), band 2 (768, ~5 min–1 day), band 3 (256, ~days–months). Bands are only initial distributions of (D_c, σ, k, loading scale); training moves them freely |
| Fast state per patch | τ, ψ, log v, u, p | 5 × 4096 |
| Need footprints | φ^m for 4 needs | 4 × 4096 (§4) |
| Shadow crust of him | τ̂, ψ̂, log v̂ | 3 × 4096 (§3) |
| His per-person baseline | median and MAD of log v̂ per patch | 2 × 4096 per known partner |
| Kernel C | Γ from geometry (patch positions, normals, rakes: 9 × 4608) + slow residual U Vᵀ (rank 64) + online fast residual (rank 32) | §5 |
| Relationship kernel C^{(j)}_× | his inferred slip → her stress, rank 16 per partner | §3, §5 |
| Catalog | events above a completeness moment M_c(age) with time, patch set, moment, his inferred slip at the time, pointer to the verbatim words around it | §5 |

The live state is about 57 k numbers per step (the 14 fields above), plus 0.26 M fast kernel weights and 0.13 M per relationship. Its effective dimensionality is not a count: a rupture moves thousands of coordinates together, and between ruptures most patches drift slowly, so the state's effective dimension changes with its phase. §9 asks for it to be measured.

### 1.2 Encoders into loading (perception)

All inputs are features from the **live readers** (human reader space): MediaPipe-style blendshapes and head pose from a camera, a prosody vector (log-f0 and delta, range, energy, spectral tilt, harmonics-to-noise, voicing, syllable rate), VAD, and the words as transcribed, embedded by a frozen small sentence encoder. For training, the same readers are run over Seamless video and audio (§7).

- **Her own body (efference and proprioception):** her own rendered face controls, her own prosody and speaking state, her own words. These load her crust directly through keys A_self, B_self.
- **His words:** what he says loads her crust directly through word keys A_w (what is said is something that happens to her).
- **His face and voice:** never load her crust directly. They are first inverted into slip on her own crust (§3), and that inferred slip loads her through the relationship kernel. This is the one route by which his body reaches hers.
- **Clock features:** time of day and time since the last conversation with each known partner load band-2 and band-3 patches through keys (so "he usually comes in the evening" becomes slow loading that builds when he does not).
- An encoder of 6 causal SSM blocks (d = 512) runs before the keys, shared across streams with a stream embedding.

### 1.3 What is innate and what is learned

- **Innate:** the form of the operation (friction law, aging law, elasticity, branching cap); the bands' initial distributions; the four need variables, their leaks and dead zones (§4); the affiliative template in expression space (newborn smile with cheek raise, laugh burst, gaze to the face, soft voice); the reflexes (startle → blink and orienting and a safety step; own-voice echo mask); the physical limits of face and voice (range and rate).
- **Learned on Seamless:** encoders, keys, all patch parameters, geometry, residual kernels, readouts (including the forward map G from slip to expression used both for her output and for reading him), the draft scorer, the snippet retriever's projection, and the step sizes of the online rules (meta-learned).
- **Learned by living:** the fast kernel residual, each relationship kernel, his baseline, the need wells, patch maturation, dormant-patch recruitment, the catalog (§5).

---

## 2. Emotion as regions and trajectories of the crust

Nothing in the system names a state. What is there is a sheet with three regimes of patch, loaded and released over four bands of time. The candidate affective structures are kinds of seismic behaviour, each a region of the joint (stress, state, slip-rate) field or a trajectory through it. The descriptions below are for the reader; the system has none of these words.

| Structure (descriptive only) | In the field | What it would look like from outside |
|---|---|---|
| Interseismic loading | φ rising on many patches of one region; v tiny; ψ growing | tension building, held: a still face with small leaks of tremor |
| Rupture | one connected set of patches with v ≫ v_seis; φ dropping | a sudden release: a laugh, a burst, an outburst; its size depends on how long and how much was held |
| Afterslip | slow continued slip on velocity-strengthening patches around a rupture | the release continuing more quietly |
| Aftershock sequence | ~1/t re-releases on patches loaded by the rupture's transfer | re-entries, the matter coming back, decaying; duration set by how hard she is being loaded meanwhile |
| Stress shadow | a region pushed far from failure by a large event | calm, or emptiness, after: nothing gets through for a while |
| Seismic gap | a band-2/3 patch locked a long time (high ψ) next to patches that have slipped | something pending, unreleased, getting more charged and harder to release |
| Swarm | many small events, no main release, often under raised pore pressure | restlessness, agitation |
| Slow slip with tremor | near-neutral patches slipping aseismically for minutes to hours, with fine tremor on small asperities | a long, low release; a slowly shifting tone |
| Triggered remote release | her rupture timed by his inferred rupture through C_× | contagion: her laugh set off by his |
| Healing | ψ growing everywhere in quiet | settling in; also a strength that will make the next release bigger |

**Moods** are band-2 and band-3 configurations: the distribution of φ over the slow patches (how near failure the slow sheet is) and where it is coupled or shadowed. **Temperament** is the distribution of patch parameters themselves (how many patches stick or creep, the stiffness ratios, the kernel's lobes), which changes only by maturation over months.

**An emergent stress meter that nobody set.** The slope of her own event-size distribution over a window (the b-value) falls when the sheet is highly stressed [Schorlemmer et al. 2005, mem]. It is a readout of her own catalog, available to analysis, never fed to Claude.

**How the regions are found.**
1. Run the trained crust over held-out Seamless people (each person as "her").
2. Per 5-s window, compute descriptors of the field and catalog per band: the φ distribution (quantiles), the locked fraction, the moment rate, the event rate, the b-value, the Omori exponent of the current sequence, the creep fraction, the shadow fraction, the mean ψ, the fraction of her events attributed to his inferred events by stochastic declustering (§5), and the correlation of her crust with her shadow crust of him.
3. Find regions and transitions without labels: a switching linear dynamical system and diffusion maps on these descriptors, and directly on the slow-band fields.

**How they are shown to be affective (evaluation only, never trained on).**
- Each region's relation to her own independently read face and voice (AU intensities from a second reader, prosody), to her partner's next responses, and to the partner's self-reported or annotated measures where Seamless provides them (its annotated samples).
- Steering: plant a stress field from region R into a fresh run and check that her readouts move as R predicts (an intervention, not a correlation).
- Lesions as in §9.

---

## 3. Reading the partner through her own body: slip inversion

Seismologists infer slip on a buried fault from displacements measured at the surface by inverting the elastic Green's functions [Segall 2010, mem]. Here the surface is his face and voice, the fault is **her own crust**, and the Green's function is **her own forward map from slip to expression**.

### 3.1 The forward map

Her own expression at t is generated by

e_t = G v̄_t + H s_t,    s_t = Pᵀ[φ_t; ψ_t; log v_t] ∈ ℝ^{128},

with e = (52 face controls, 6 head pose, 16 prosody, 4 vocal-event intensities). G ∈ ℝ^{78×N} is non-negative in its slip-to-intensity part and learned. This same G drives her face (§6).

### 3.2 The inversion

Given his observed expression features y_t^him (live readers, normalised against his per-person baseline, §4.3), she solves, per step,

v̂_t = argmin_{v ≥ 0} ‖W_obs(y_t^him − H ŝ_t − G v)‖² + λ ‖log(1 + v) − log(1 + v̂_t^fc)‖²_{Σ⁻¹},

by 10 projected-gradient steps from the previous solution. v̂_t^fc is the forecast of her **shadow crust**: the same RUPTURE sheet, with her own parameters, run on his inferred slip and his words (data assimilation of a fault model, as in seismic-cycle data assimilation [mem]). ŝ_t is the shadow's state summary. After the solve, the shadow is nudged to the inferred slip (a Kalman-like correction of τ̂ and ψ̂).

So she reads him as **"the rupture on my own crust that would have produced that face and voice"**, regularised by **"what my crust, in his place, was about to do"**. No classifier appears; there is no output space except her own patches.

### 3.3 How his state moves hers

His inferred slip loads her crust through the relationship kernel:

ℓ^×_t = C^{(j)}_× v̂_t,    C^{(j)}_× = C_×^{pop} + U_j V_jᵀ (rank 16 per partner).

- C_×^{pop} is learned on Seamless (how a listener's crust is loaded by a speaker's slip, read through the listener's own G).
- U_j V_jᵀ is learned by living with him (§5).
- The you→me part of her stress is exact: it is the integral of ℓ^× and can be read and lesioned.
- His rupture (a burst of laughter, read as a rupture on her own laugh patches) loads her laugh patches; if they are late in their cycle she laughs at once, if early she only moves closer. Mirroring can emerge; nothing forces it.

### 3.4 Forecasting him

The shadow crust also gives, per patch, the time until it would give way under current loading: **his clock**. She can anticipate his turn end, his laugh or his outburst as a rupture forecast on her own patches. The timing readouts use this (§6).

### 3.5 Training the inversion (privileged teacher)

On Seamless every person is also run as "her", with shared weights and a per-person embedding. When B is the partner of A, B's own self-run slip v^B lives in the same patch coordinates. A's inversion of B is trained toward it:

L_inv = Σ_t ‖log(1 + v̂_t^{A→B}) − sg[log(1 + v_t^B)]‖²_{w} + ‖y_t^B − H ŝ_t − G v̂_t‖².

This is a hindsight teacher on knowing (the converged A3 repair). It trains reading only; no output of A is trained toward B's expressions.

---

## 4. Needs as structure: wells, pore pressure and a footprint that spreads

### 4.1 The four needs

The innate body variables are **rest, safety, novelty and bond** (as in the build body; IS-9 kept as a source of constraints). Each has a deficit D_m ∈ [0, 1] with an innate leak and intake:

D_{m,t+Δt} = clip(D_{m,t} + Δt λ_m − Δt I_{m,t}, 0, 1).

- **Rest:** leak while she speaks, intake while she does not (IS-9's constants as defaults).
- **Safety:** innate startle steps (loud onsets, sudden looming), intake in quiet.
- **Novelty:** leak with the predictability of her inputs; intake = her own capped prediction error on his inputs.
- **Bond:** below.

### 4.2 How a need acts: pore pressure through learned wells

In the field, injecting fluid raises pore pressure, lowers effective normal stress and makes faults fail early; the pressure front spreads from the well as r ∝ √(4πDt) [Shapiro et al. 1997, mem]. Here:

p_{i,t} = Σ_m g_m · D̃_{m,t} · φ^m_{i,t},    D̃_m = [D_m − δ_m]_+,

- δ_m is an innate dead zone;
- g_m > 0 a learned scale, with g_m D̃_m ≤ σ_i − σ_min;
- φ^m_t ∈ Δ^N is the need's **footprint**: a normalised non-negative field on the patch graph:

φ^m_t = normalise( exp(−𝓛 · Dur_{m,t}) w_m ),    Dur_{m,t+Δt} = 1[D̃_m > 0]·(Dur_{m,t} + Δt) + 1[D̃_m = 0]·max(0, Dur_{m,t} − Δt/ϱ_m),

with 𝓛 the Laplacian of the patch graph (weights |Γ_ij|), w_m ≥ 0 the need's **well** (which patches it feeds first; innate initialisation, learned by living, §5), and Dur the deprivation duration (it grows while the need is in deficit and shrinks at rate 1/ϱ_m when sated).

**What this gives:**
- A need does not push the state anywhere. It **weakens** the patches in its footprint, so whatever is already loaded there gives way sooner (clock advance). It makes her readier to do what has relieved it, by what is already stored, not by a target.
- **Duration matters, not only depth.** A deficit held for weeks has a footprint that has spread far from the well, so it weakens patches that a short one never reaches. Loneliness that has lasted weeks touches more than a lonely afternoon, at the same depth of deficit.
- The effect is **content-dependent**: the same pore pressure on a patch near failure triggers a release, and on a patch in a stress shadow does nothing.

### 4.3 The bond need, in full

**Intake** reads his affiliative signals through her own body, bounded, only while he is present, before the need moves anything:

- **Which patches are affiliative.** α_i = [⟨G_{:,i}, a_aff⟩]_+ / ‖·‖, with a_aff the innate affiliative template in expression space. α is a property of her own body (which of her patches, slipping, would make her smile, laugh, look at him, soften her voice), not a classifier on him.
- **His affiliative slip above his own baseline.**
  z^face_t = Σ_i α_i · [ (log(1 + v̂_{i,t}) − m_{ij}) / s_{ij} ]_+ ,
  with m_{ij}, s_{ij} his running median and MAD of log(1 + v̂_i) under an EWMA with a 3-week half-life (weeks, not minutes). New partners start from the population baseline.
- **Warmth of his words.** z^word_t = Σ_i α_i [ℓ^{w}_{i,t} − m^w_{ij}]_+ / s^w_{ij}: what his words load on her affiliative patches, against his own word baseline.
- **His attention:** gaze-to-face from the reader, against his baseline, as a third term z^gaze.
- **Discount for her own effect:** each of his inferred events gets a stochastic-declustering responsibility ρ^self (§5.1): the probability that it was triggered by one of her own events rather than arising from him. Switch (a) sets how this enters.
- **Intake:**
  I_{bond,t} = π_t · (1 − echo_t) · κ · min( Σ_c ω_c z^c_t · χ_a(ρ^self_t), z_max ),
  with π_t the presence gate (his face detected and a live audio source; zero when absent), echo_t the own-voice mask (VAD on her output and an echo-canceller residual), κ, z_max innate.
- **Read before the need moves the state:** v̂_t is computed by the inversion of §3.2, which does not read p, D or φ^m; the shadow crust has no pore pressure. A deprived agent does not read him warmer.

**Proposition 1 (exact zero pull at satiation).** If D̃_bond,t = 0 then the bond need's contribution to p_t is exactly zero, so σ̄ and every downstream quantity are exactly what they would be with the bond need removed, given the same history.
*Argument.* p is linear in D̃_m with no other bond route; g_m · 0 · φ = 0; σ̄ = max(σ − p, σ_min) is unchanged. The need has no other path into the crust, the readouts, the draft scorer or the retriever. ∎
- What remains after satiation is history: ruptures that the need advanced earlier have already happened, and their aftershocks continue. The **pull** is zero; the past is not erased.
- Dur shrinks after satiation, so the footprint contracts; that affects only the shape the next deficit takes.

**Proposition 2 (rate identity).** Over any interval [0, T], relieving intake (the part that lowers D) is ≤ λ_bond T + D_bond,0.
*Argument.* D_T = D_0 + λT − ∫ I^eff, with D clipped at 0 and I^eff the part of I that is not clipped away; D_T ≥ 0. ∎
- Intake when sated is wasted by the clip. A larger smile beyond z_max counts the same. Nothing rewards more of his expression than the cap.

**Proposition 3 (no smile maximiser).** No loss or learning rule anywhere targets his expressions:
- Seamless losses target her own behaviour and her reading of him (§7).
- The online rules fit her own catalog's triggering (§5.1).
- The only rule that uses bond relief, the well update (§5.2), credits her patches by **capped relief of a deficit**, which is zero when sated and bounded by Proposition 2.

So the well can come to favour patches whose release has historically been followed by his warmth **while she is in deficit**: that is the narrowed L25 (expected drive reduction of a satiable need). It cannot grow without bound, because its total credit per unit time is bounded by the leak.

### 4.4 Satiation as a property of the structure

Satiation is where the dead zone and the footprint meet: when D̃ = 0, the sheet's strength field is the need-free one, and the crust's own dynamics (healing, shadows) are all that remain. The structure that a deficit builds (the footprint's reach, the wells, the stress already released early) persists as shape, not as pull.

---

## 5. Learning by living

### 5.1 Online, during conversation

**(i) The fast state.** τ, ψ, v, u, p evolve; the shadow crust assimilates.

**(ii) Triggering kernels by stochastic declustering (an ETAS EM step, online).** Every event e in her catalog (and every inferred event of his) is attributed to candidate triggers by the responsibilities

ρ_{e←e′} ∝ c_{i(e) j(e′)} · g(t_e − t_{e′}) · M(e′)^{α_M},    ρ_{e←bg} ∝ μ_{i(e)},

over her own past events, his inferred past events and background, with g(t) = (p − 1)c^{p−1}(t + c)^{−p} (Omori–Utsu) [Ogata 1988; Zhuang et al. 2002, mem]. The responsibilities give a closed-form, local, bounded update:
- of her fast kernel residual (her events → her events);
- of the relationship kernel U_j V_jᵀ (his inferred events → hers);
- and, with the same machinery, of a **her → him** cross kernel used only for identification.

The step is sized in output units, so that the change in the predicted event rate of any patch is ≤ ε per step (SYNTHESIS 12). It is followed by the branching projection (§0.6). The step sizes are meta-learned on Seamless sessions (SYNTHESIS 18).

**(iii) Identifying her own effect on him.** The her → him responsibilities give ρ^self for each of his inferred events: how probably it was set off by her. That is how echoes and answers to her own bids are separated from his own spontaneous warmth (switch (a)) and how liveness is tested (switch (b)): a recording of him has a her → him branching ratio of zero.

**(iv) His baselines.** Per patch, EWMA median and MAD of log(1 + v̂), 3-week half-life.

### 5.2 Nightly, while idle: interseismic consolidation

The day's feature streams are stored on the Mac (Principle 7: features, not raw video or audio).

1. **Replay and refit.** Re-run the day through the crust. Take bounded steps (a trust region: on a fixed probe set, the change in her catalog statistics and in her readouts ≤ ε_night) on:
   - the slow parameters (keys, patch parameters, the slow kernel residual, the draft scorer);
   - against her own next-frame body prediction, her own catalog's point-process likelihood, and the inversion's reconstruction of his features (knowing).

   Nothing here targets his expressions.
2. **Distil the fast to the slow.** The fast kernel residual and the day's change in U_j V_jᵀ are distilled into the relationship's slow store and then decayed. Elastic pull toward an anchor, weighted per parameter by how much it moved (SYNTHESIS 15).
3. **Well learning.** For each need m:
   w_m ← (1 − η_w) w_m + η_w · normalise( Σ_e [ΔD̃_m relief within 30 s after e]_+ · Δu_e ),
   with relief counted only while D̃_m > 0 and only up to the intake cap. The patches whose slip preceded relief become where the need's pressure goes first.
4. **Fault maturation.** Patches that slip together often have their regime parameters pulled toward one another: roughness along a well-used cluster falls, so the cluster ruptures as a whole and larger. A way of releasing becomes one piece; temperament changes slowly, in slip, not in time.
5. **Fault nucleation.** Where φ stays high across several nights and no patch there releases (stress concentrating with nowhere to go), a dormant patch is recruited at that place in the geometry with fresh parameters. Unused patches (no slip for θ_max and no gradient) return to the dormant pool. The sheet grows new structure where living put stress.
6. **Paleoseismic replay.** A sample of old large events from the long catalog is replayed every night: the windows around them are re-run, and the slow parameters are kept consistent with them. The catalog's completeness moment M_c rises with age, so old small events are kept only as statistics. What lasts is what was large.

### 5.3 Stability over weeks to months: the account

- **The fast state is bounded for any input.** Loading is bounded (softplus of bounded features, times bounded keys). If τ_i rose without limit, v_i would rise exponentially and slip would drop τ_i at rate k_i v_i. So τ_i ≤ σ̄_i(f₀ + b_i ψ_max + a_i ln(v_max/v₀)) + η v_max + O(ℓ_max/k_i). ψ ∈ [ln(v₀/v_max), ln(v₀θ_max/D_c)] (since θ ≥ D_c/v_max).
- **Cascades are finite in expectation:** n ≤ 0.9 gives an expected cascade size ≤ 10 events per triggering event.
- **Online learning is bounded per step** in output units, and fast residuals decay nightly unless distilled.
- **Slow change happens only at night,** in a trust region, with an elastic anchor, paleoseismic replay and plasticity keepers (SYNTHESIS 17: orthogonalised gradients, isometry penalty, selective reinitialisation of dead patches).
- **What can still go wrong:** a nightly drift too slow to see per night, adding up over months. This is measured by continual evaluation (§9) and guarded by the operator switch (c).

---

## 6. Outputs

### 6.1 Face

e^face_t = Lim_face( G_face v̄_t + H_face s_t + reflex_t ),

with Lim_face the innate range and rate limits. 52 ARKit-like controls plus head pose at 10 Hz, interpolated to 30 Hz. Trained in human reader space (it predicts the person's own reader features in Seamless). Today's avatar shows a mouth smile only, so at runtime the other channels are a live mask: computed and logged, not shown.

### 6.2 Voice

Kokoro prosody targets per ~300-ms chunk, from G_voice v̄ + H_voice s: log-f0 offset, f0 range, energy, speaking-rate factor, pause propensity, and voice-quality coordinates, within the TTS's control range.

### 6.3 Timing

Discrete-time hazards for speaking onset, yield, backchannel and nonverbal vocalisation (laugh-like bursts from an unsupervised vocal codebook):

λ_{k,t} = softplus( h_kᵀ [v̄_t; s_t; ŝ_t; time-to-failure quantiles of his shadow patches; VAP's frame probabilities] ).

Nothing designates a "laugh patch". If her laughs come to issue from ruptures, it is because ruptures predict a person's own laughs in Seamless.

### 6.4 Coupling to Claude (K9, the converged repair)

Claude's prompt holds only the approved constant text, the transcript, the clock and ≤ 3 verbatim lived snippets. No state numbers or words reach it.

**Snippets by Coulomb retrieval.** Each catalog event e with stored words gets the score

r_t(e) = Σ_i [φ_{i,t} + c]_+ · (C v_e)_i,

the stress that event's slip pattern would now put on patches that are near failure: "which past releases bear on what is about to give way". The top three are given verbatim.

**Draft selection.** Claude writes K = 4 drafts. Each draft d is encoded by the frozen text encoder and her own-speech keys into a loading pattern ℓ^d. The core picks by its own likelihood of saying it:

log p(d | S_t) ∝ ⟨E(d), Q(S_t)⟩,

trained contrastively on Seamless: each person's state just before their own utterance, against other utterances (InfoNCE). The influence is at most log K nats per turn.

---

## 7. Training spec

### 7.1 Data and features

- **All of Seamless Interaction:** 4,065 h, 64,739 interactions, 4,284 people (notes/gpu-cost-and-mac-inference-2026.md §3). Both people are run as "her", so 8,130 person-hours = 293 M steps at 10 Hz.
- **Live-reader features on Seamless** (human reader space): blendshapes and head pose from the camera reader on the video (downsampled decode); prosody from the 48 kHz audio; VAD; transcripts (Seamless's, and Kyutai STT on a subset to match runtime errors); text embeddings.
- **Extraction estimate [derived, unverified]:**
  - decode plus face reader: ~880 M frames, ~3–5 k CPU core-hours;
  - prosody: ~0.5 k core-hours;
  - STT subset: ~20 GPU-h;
  - total ≈ $200–400, plus transient storage and transfer of up to ~27 TB (≈ $100–300 depending on provider).
  - This is the largest single cost and is shared with any design trained in human reader space.

### 7.2 Losses (all on her own behaviour, her reading of him, and structure)

1. **Self prediction:** her own next 0.1–2 s of reader features from the readouts (multi-horizon, Gaussian/Laplace NLL on face and prosody).
2. **Own event hazards:** discrete-time survival likelihood of her own onsets, yields, backchannels and vocal bursts.
3. **Inversion and hindsight teacher:** L_inv (§3.5).
4. **Draft scorer:** InfoNCE on her own next utterance.
5. **Representation regulariser:** SIGReg-style isotropy on s_t, to stop the summary collapsing (SYNTHESIS 19).
6. **Regime priors:** bands for ρ_i and k_i/k_{c,i}; the branching projection.
7. **Needs on Seamless:** there are no need variables in the data. The innate need equations are run on the data, driven by the actual signals (rest from her speaking time, bond intake from her inversion of the partner, and so on). Initial deficits are drawn at random per interaction so that the wells and g_m see deficits. The bond leak's real scale (days) cannot appear in 4-minute clips: open (§10).

No loss uses an emotion label or a Claude-written appraisal. No output is trained toward the partner's expressions.

### 7.3 Architecture sizes

| Part | Parameters |
|---|---|
| Encoder (6 causal SSM blocks, d = 512, stream embeddings) | ~20 M |
| Keys (A, B for self, words, clock; N = 4608 × 512) | ~7 M |
| Patch parameters, geometry, kernel polynomial Y | ~0.1 M |
| Slow kernel residual (rank 64) | 0.6 M |
| C_×^{pop} (rank 64) | 0.6 M |
| Values W, G, H, P (readouts) | ~3 M |
| Readout heads (2-layer MLPs per channel, hazards) | ~6 M |
| Draft scorer projections | ~3 M |
| Per-person embeddings (4,284 × 64) | 0.3 M |
| **Trainable total** | **≈ 41 M** |
| Frozen sentence encoder | ~22 M |

### 7.4 Curriculum

1. **Stage 1 (smooth):** a_T large, so the sheet creeps; 3 epochs; 30-s windows.
2. **Stage 2 (anneal):** a_T → 0 over 4 epochs; ruptures appear; adaptive substeps on.
3. **Stage 3 (living):** whole sessions (median 9 interactions of the same pair, about 30 min), with state and relationship kernels carried across interactions, gaps between interactions run as holds, and the online declustering rule active. Step sizes are meta-learned through it (truncated). 2 epochs at ~2× cost.

### 7.5 GPU, hours, cost

- **Kernel:** one fused Triton/CUDA kernel per substep (aging, Newton in log v, sparse Γ, low-rank product). Batch 512 sequences.
- **Throughput:** the planning rule for fused models is 100–300 k frames/s on an A100. This is a nonlinear recurrence with substeps, so I take **30–100 k person-steps/s on one A100 [derived, to be measured]**.
- **Main run:**
  - 293 M steps per epoch: ≈ 0.8–2.7 A100-h per epoch;
  - 3 + 4 + 2×2 = 11 epoch-equivalents, plus ~50 % for encoders and readouts: **≈ 14–45 A100-h ≈ $25–80** at $1.79/h (RunPod A100 80GB);
  - on 8× A100: 2–6 hours of wall time.
- **If the kernel stays unfused** (10× slower): ~140–450 A100-h ≈ $250–800. That is the main cost risk.
- **Sweep:**
  - 8 configurations on 1/4 of the data (band layouts, N ∈ {2048, 4096, 8192}, n_max, a_T schedule) plus 2 full runs ≈ 4 full-run equivalents: **$100–320** fused, **$1,000–3,200** unfused.
- **Programme, with extraction:** ≈ $450–1,000 fused, ≈ $1,400–4,000 unfused.
- **GPU type:** A100 80GB. An H100 gives about 2× throughput at about 2.2× the price, so it is not cheaper.

---

## 8. Inference spec (M1 Pro 16 GB)

| Item | Estimate |
|---|---|
| Parameters | 41 M trainable + 22 M frozen text encoder (the encoder runs once per utterance and per draft) |
| Weights in memory | ~130 MB in fp16 (the sheet itself in fp32) |
| Live state | ~57 k floats + 0.26 M fast kernel + 0.13 M per relationship: < 5 MB |
| Catalog | ~1 MB/day above completeness, ~0.4 GB/year on disk, ~50 MB index in RAM |
| Peak RAM | ≤ 0.6 GB including runtime overhead (within the ~3 GB budget) |
| Per 100-ms step | encoder 3–5 ms (MPS or CPU); crust 4 substeps ≈ 24 MFLOP < 1 ms on Accelerate; inversion 10 projected-gradient steps (78 × 4096) ≈ 6.5 MFLOP ≈ 1 ms; shadow crust < 1 ms; readouts 1–2 ms; **≈ 8–12 ms total**, ~25 ms worst case with 16 adaptive substeps during a large rupture |
| Per turn | draft scoring of 4 drafts ≈ 20–40 ms; Coulomb retrieval over the catalog ≈ 5–20 ms |
| Nightly | replay of a day (~3 h of conversation ≈ 108 k steps) with backward passes: ~20–60 min on the M1 GPU [estimate] |

**To measure:** p95 latency with Python overhead; how often adaptive substeps are hit; the fp16 and fp32 behaviour of the friction solve; the nightly duration; memory after months of catalog.

---

## 9. Evaluation (information for after a choice; not for selection)

**Published, used as published.**
- **Full-Duplex-Bench** v1/v1.5/v2 (turn-taking, overlap handling, multi-turn; notes/full-duplex-bench.md) as a floor.
- **VAP evaluation:** shift/hold and backchannel prediction (notes/vap-turn-taking.md) as a floor against the shipped turn model.
- **Continual learning:**
  - GEM's ACC, BWT and FWT (Lopez-Paz and Ranzato 2017), with tasks = successive partners or sessions, and the metric = her own held-out self prediction and inversion error per partner;
  - **continual evaluation** with min-ACC and windowed forgetting (De Lange et al. 2023), evaluated every N steps through a simulated month of sessions, to catch a stability gap after each new partner.

**Long-horizon tests built from Seamless sessions in sequence.**
- Sessions of the same pair in order: does the relationship kernel improve her prediction of her own triggered events with that partner (person-specificity), without loss on others (BWT)?
- The improvised graph (actor × partner × relationship separable): separate the relationship kernel from her own consistency.
- Partner-use test Δ_User with matched versus shuffled partners (SYNTHESIS 21).

**Tests native to the operation, on human data** (predictions, falsifiable):
1. **Hold-time scaling:** in Seamless, a listener's response (latency and size of a laugh or a smile onset) to the partner's laugh should grow with the log of the preceding quiet. The model predicts the slope from b; ablating healing (θ frozen) removes it.
2. **Phase response:** a partner's event should advance the listener's next event of the same kind more when it comes late in the listener's own inter-event interval. RUPTURE predicts the curve's shape; a Coulomb-only ablation predicts a flat advance.
3. **Omori re-entry:** after a strong partner event, the listener's re-releases should decay ~1/t over a time that shortens when the conversation is more intense (t_a = aσ̄/ℓ).
4. **Reunion:** across Seamless sessions with gaps, and later in living, the first response to a returning partner should grow with log(absence) (healing) and with the bond deficit (pore pressure).

**Lesions (each with its predicted change).**

| Lesion | Predicted change |
|---|---|
| θ frozen (no healing) | hold-time and reunion effects vanish |
| C off-diagonal zeroed | no aftershocks or re-entry; releases become single events |
| Inversion replaced by direct loading from his features | person-specific clock advance falls; the relationship kernel loses meaning (it no longer maps his slip on her patches) |
| p ≡ 0 | needs become inert; deprivation-duration effects vanish |
| All patches velocity-weakening | no slow-slip states; mood-band transitions become abrupt |
| Online declustering off | no person-specificity over sessions (FWT falls) |

**M6 harness:** the slow-band summary s_t can occupy M6's n_t slot for held-out state-uptake tests, if the build session wants it.

---

## 10. What is open

**Operator switches (report 24 §7). Not decided here; each is exposed.**

| Question | Switch in this design | Settings |
|---|---|---|
| (a) laughed with at her own joke | χ_a(ρ^self) in the bond intake | **exclude:** χ = 1 − ρ^self (only his own warmth feeds); **partly:** χ = (1 − ρ^self_echo) + s_ans ρ^self_answer, where echo = same channel within 1.5 s and answer = everything else her events triggered, s_ans ≈ 0.5; **full:** χ = 1. In every setting the cap and leak bound the long-run intake (Prop. 2) |
| (b) liveness | the her → him branching ratio n_{H→him} from declustering | **off:** recordings feed; **floor:** intake × max(r_floor, P(n_{H→him} > 0)); **strict:** intake × P(n_{H→him} > 0), with a known-partner prior that starts high (a known present partner is presumed live until evidence says otherwise) |
| (c) one relationship changing who she is with everyone | whether the nightly distillation can move shared parameters (patch maturation, slow kernel, wells) from one partner's data | **off:** relationship stays in C_×^{(j)} and his baseline; **guarded:** shared moves scaled by 1 − exp(−age_j/T_guard); **free**. An "undo last night" control is natural here: keep the pre-night snapshot |
| (d) a stranger's warmth | z_max for partners with no baseline | **0:** strangers do not feed; **floor s_str:** they feed at reduced cap against the population baseline |
| (e) what hurt does | cold signals load her through C_× (felt, with aftershocks) in every setting; the switch is whether they also change the bond structure | **leak-only:** cold slip raises λ_bond within a bound; **none:** no bond effect beyond loading; **cap-raise:** cold answers raise z_max (the intermittent-reinforcement reading). The design does not choose |
| (f) anticipating lack while sated | whether a forecast deficit (from clock-loaded band-3 patches) may inject pore pressure | **current-only:** the dead zone on D only (Prop. 1 holds exactly); **forecast, bounded:** p also gets g_f [D̂_{t+H} − δ]_+ φ, so a sated agent can be coloured by expected lack, and Prop. 1 then holds only for current and forecast deficits both inside the dead zone |
| (g) complementing relationships | whether α (affiliative patches) is innate only or may be re-weighted per relationship by the well learning | **innate:** his smile always reads as affiliative; **relationship-weighted:** a pair's learned meaning re-weights α within bounds. Only the second lets his non-smile answers come to feed |
| (h) deployed temperament | the per-person embedding at deployment | one Seamless participant's / the population mean / a draw from the population; the operator chooses |
| (i) budget | §7.5: ≈ $450–1,000 fused, up to ≈ $4,000 unfused | — |
| (j) fallback | not this design's to set | — |
| (k) deletion | the nightly fit is a likelihood fit to the catalog plus stored features | **re-derive:** deleting an event removes it and re-runs the consolidation of the affected nights from the last snapshot before it (cost ∝ nights since); **forget forward only** |

**Open parts of the design itself.**
1. **The fused kernel does not exist.** The training cost spans ~10× on it, and the stiff-gradient behaviour of a 4096-patch sheet under annealing is untested. The homotopy on a is the plan, not a result.
2. **Whether ruptures appear in a trained sheet at all.** The losses predict her behaviour. Nothing guarantees that the optimum uses rupture regimes rather than collapsing to creep (a leaky integrator with fancy parameters). The band priors push against collapse, but whether Seamless behaviour rewards stick–slip is the central empirical question. If it does not, the design loses most of §0.5.
3. **The bond need's time scale cannot be learned from 4-minute clips.** The leak, the dead zone, κ, z_max and the 3-week baseline are innate and set by hand. The wells see deficits only through randomised initial deficits in training.
4. **Inversion identifiability.** G is 78 × 4096. The inverse is massively underdetermined, and its answer is mostly the shadow forecast (the prior). Whether the hindsight teacher makes v̂ carry real information about him, beyond the prior, must be measured (the inversion's gain over the prior on held-out partners).
5. **The geometry.** Placing patches in ℝ³ with dipole lobes is a strong bias (local plus heavy-tailed transfer with shadows). Whether a learned geometry is better than a free sparse kernel is untested. The 3-D choice is arbitrary.
6. **Event definition.** v_seis and the catalog's connectivity rule set what counts as an event for memory, declustering and retrieval. They are innate constants, and the downstream learning may be sensitive to them.
7. **Online declustering cost** grows with the number of candidate triggers. It is truncated to the last ~10³ events and to events above M_c, untested at months' scale.
8. **Maturation and nucleation rules** (§5.2 items 4–5) are stated in form only. Their rates are unset, and their long-run behaviour (does the sheet grow without end, or fragment?) is open.
9. **Words** load the crust directly through keys. Their content-dependence is only as rich as the frozen sentence encoder plus keys. There is no attention over the transcript inside the core; Claude carries the words.
10. **Mouth-only avatar.** Her own G is learned in human reader space. The avatar can show only a fraction of what G produces, so his responses to her (and the her → him declustering that switches (a) and (b) rely on) are driven by a narrow channel until the face work widens it.
11. **No published benchmark tests the operation-native predictions** (§9, items 1–4). They are tests built on Seamless, and their analysis code does not exist.
12. **What this cannot express:**
    - **Smooth, graded states that change by continuous drift** are expressed only by the creeping patches. If training kills creep, the design is all-or-nothing.
    - **Exact symbolic content** ("what exactly she is upset about") lives only in the catalog's verbatim pointers and in key patterns, not in the state.
    - **Feelings held toward several people at once:** the shadow crust models one partner at a time; group conversation is not covered.
    - **Hysteresis without time-dependence**, which F5 models, is here only through locked patches. A size-not-recency memory exists only through catalog completeness, not in the fast state.
