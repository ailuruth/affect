# C6. The Social Map: emotion as position, velocity and expected occupancy on a learned map of the relationship

Round C, lens designer (the cognitive map of social and relational space). Written 2026-12-01. Follows round-A/00-designer-brief.md (ten items; Addendum 2), the round-B converged repairs (round-B/00-brief.md §3 item 3), and leaves report 24 §7 (a)–(k) open as switches (§11).

Sources used. Repository notes, read for this file: whittington-2020-tem, whittington-2022-tem-transformer, dorrell-2023-actionable-representations, zhang-kropff-2024-social-vector-cells, park-2021-social-hierarchy-grid, forli-yartsev-2023-bat-collective-hippocampus, george-2021-cscg, liu-dulac-2025-hypothalamic-social-need-satiety, gpu-cost-and-mac-inference-2026, meta-2025-seamless-interaction, sweep-2026-12/SYNTHESIS.md (ingredients 1, 3, 4, 12, 13, 15, 19, 20, 21, 24, 25) and sweep-2026-12/masset-2025-multi-timescale-rl-dopamine. **From memory, not read here, marked [mem]:** Stachenfeld, Botvinick & Gershman 2017 (the hippocampus as a predictive map; grid cells as eigenvectors of the successor representation); Dayan 1993 (the successor representation); Behrens et al. 2018 (cognitive maps for flexible behaviour); Tavares et al. 2015 (hippocampal tracking of a two-dimensional "power × affiliation" social space; **its axes are exactly what this design refuses to hand-code**); Momennejad et al. 2017 (the SR in human planning); Fyhn et al. 2007 (grid realignment during hippocampal remapping); Bellmund et al. 2018 (cognitive spaces). The repository index records Stachenfeld 2017 and Behrens 2018 as not read (blocked).

Non-duplication check. The earlier candidate dyadic-map-memory.md (dropped 2026-11-29) put a TEM-t conversation map moved by T-typed events under the old copy guards, with "what was here last time" as its readout. This design differs in what the map *is* (a map of the relationship moved by both people's bodily moves read through her own body, at six clocks from 100 ms to a night), in carrying three codes on one structure (her, him, and his position relative to her), and in its central operation (§0): the expected future occupancy of the map in closed form, used as the attention weight and as the substrate of needs.

---

## 0. The core in one page

**The picture.** The relationship is a place she lives in. Every moment of a conversation moves the pair somewhere on a learned map: a laugh shared, a correction, a long silence, his leaning back, her teasing. The map's dimensions are not named. They are the frequencies of a learned grid code, fitted on 5,098 Seamless sessions so that path-integrating the pair's moves predicts what comes next. Each partner gets the same map, realigned per person. On the map she holds:
- **where she is** (her own code g^s), **where he is** (g^o, path-integrated from his moves as read through her own body), and **where he is relative to her** (ρ = g^o ⊘ g^s, phase by phase);
- **where they have been**: a per-person episodic memory bound to positions, consolidated each night into smooth fields over the map;
- **where they are going**: the expected discounted occupancy of the map, at horizons from a second to weeks, computed in closed form from her own predicted moves;
- **what she is hungry for, and where**: each need's satiety is a field over the map, deposited where intake actually happened and leaking everywhere; the bond need is satiated *locally* (sated of play, still hungry for being understood) and *globally* through the field's mean.

**Emotion** is not a variable. It is the joint configuration of position, velocity, expected occupancy and need fields. Longing: the occupancy forecast flows away from the places where intake has come, while the bond-satiety field there is low. Anticipation: occupancy flows toward them. Being lost with him: path integration and landmarks disagree. Estrangement: his code must be globally realigned (a remap). Being in step: his relative position ρ stands still. These are names a reader might give; the system has none.

**The operation (occupancy attention).** Let a code be P unit-modulus complex numbers g_p = e^{iθ_p}, p = 1…P, with learned wave vectors k_p ∈ ℝ^{d_m}. A move m ∈ ℝ^{d_m} acts by g_p ↦ g_p e^{i k_p·m}. Let π_t be her predicted distribution of the next moves, a mixture of C Gaussians (w_c, μ_c, Σ_c). Its characteristic function at each wave vector is exact:

  z_{t,p} = Σ_c w_c exp( i k_p·μ_c − ½ k_pᵀ Σ_c k_p ),  |z_{t,p}| ≤ 1.

If the next moves were drawn i.i.d. from π_t, the expected code after n steps is g_{t,p} z_{t,p}^n, so the discounted successor code is

  s^γ_{t,p} = Σ_{n≥0} γ^n E[g_{t+n,p}] = g_{t,p} / (1 − γ z_{t,p}).

For any stored position τ (a memory key g_τ), the expected discounted occupancy of the neighbourhood of τ is

  o^γ_t(τ) = (1/P) Re Σ_p conj(g_{τ,p}) s^γ_{t,p} = Σ_{n≥0} γ^n E[ K(x_{t+n} − x_τ) ],  K(Δ) = (1/P) Σ_p cos(k_p·Δ).

Occupancy attention reads any stored content v_τ with weights from this forecast:

  OccAttn^γ_t(v) = Σ_τ softmax_τ( β_o o^γ_t(τ) ) v_τ.

At γ = 0 it is position-keyed attention (TEM-t's read-out). As γ grows, the query is the current position filtered, frequency by frequency, through the resolvent (1 − γ z_p)⁻¹ of her own predicted moves: **the phase of z_p is the expected velocity along that frequency, its modulus is how predictable the moves are, and |1 − γ z_p| small means "we will stay around here"**. A bank of γ at six clocks gives a forecast from about a second to about a month. A change of need, or of her expected moves, changes the forecast at once, without relearning (the property Masset/Sousa ascribe to a time-by-magnitude map reweighted by utility; masset-2025 note). The cost is P complex divisions per γ plus one score per stored position.

Everything else (needs, reading him, outputs, Claude, learning) is built on this operation and on the three codes.

---

## 1. The state

### 1.1 Spaces

| Block | Symbol | Size | Clock | Learned from |
|---|---|---|---|---|
| Her body latent | b^s_t | 256 | 10 Hz | Seamless (population generator), then her own living |
| His body latent, read through her body | b^o_t = E(y^o_t; ι*) | 256 | 10 Hz | inversion of her generator (§3) |
| Move codes (her, his, dyadic) | m^s_t, m^o_t, m^d_t | 64 each | per module clock | learned move encoder μ |
| Abelian map codes (her, his, us) | g^s_t, g^o_t, g^d_t ∈ (S¹)^P | P = 384 phases each (768 reals each) | six module clocks | frequencies k_p learned on Seamless, then frozen |
| Non-abelian map codes | G^s_t, G^o_t, G^d_t ∈ ℝ^{64} | 64 each | turn clock | learned so(64) generators (switch `map.order`) |
| Relational vector | ρ_t = g^o_t ⊘ g^s_t (ρ_p = g^o_p conj g^s_p) | 384 phases | derived | — |
| Move forecasts | z^{(·)}_{t,p} for her, his, joint relative | 3 × 384 complex per clock | derived each step | backbone heads |
| Successor codes | s^{γ,(·)}_{t,p} | 3 codes × 384 × 4 γ per clock | derived | — |
| Need satiety fields | ς_{i,p}, i = 1…N_n (≈ 5) | N_n × (384 complex + 1 DC) ≈ 3,850 reals | 10 Hz | innate form; intake innate; per-person |
| Backbone recurrent state | h_t | 12 layers × 768 × 16 ≈ 147k | 10 Hz | Seamless; fast adapter online |
| Per-person slow state | φ_j (alignment), base_j (median, MAD), K_j (his response kernel), ĥ_{i,j} (intake field), C_j (content field) | ≈ 0.1–0.2 M reals per person | nightly + slow online | living |
| Episodic memory | M_j: slots (key: three codes compressed to 192; value: b^s, b^o, intake, need deficits, transcript pointer) | ≤ 50k slots × ~700 | 2 Hz writes, novelty-gated | living |

**Fast state per tick ≈ 160k numbers** (backbone 147k; maps, forecasts, fields and latents ≈ 15k). Per person ≈ 0.15 M numbers of consolidated field. Episodic store up to ≈ 35 M numbers (≈ 70 MB in fp16).

### 1.2 The six modules and their clocks (the map's scales are its time scales)

The P = 384 frequencies are split into six modules of 64, with module-specific clocks, a learned scale ratio between modules (initialised non-harmonic, ≈ √2 apart, following Dorrell's "harmonic tussle" argument; dorrell-2023 note), and their own move encoders:

| Module | Clock | Move fed | Restoring drift |
|---|---|---|---|
| 1, 2 | 10 Hz | frame-level moves (both bodies, prosody) | yes (circular OU toward a learned home phase) |
| 3 | per turn | turn-level moves (who spoke, words embedded, how it ended) | weak |
| 4 | per topic/episode segment (≈ 30–120 s) | aggregated moves | none |
| 5 | per interaction | interaction-level aggregated move | none |
| 6 | per night | the day's net relational displacement (§5.3) | none |

Phase update for module r at its clock tick κ:

  θ_{p}(κ+1) = θ_p(κ) + k_p·m^{(r)}_κ − a_r sin( θ_p(κ) − θ^home_p ) + ε,  ε ∼ 𝒩(0, σ_r²),

with a_r ≥ 0 learned (a_r = 0 for modules 4–6). The fast modules return toward home: the dissipation the TEM note demands of affect ("affective dynamics decay"), kept apart from the slow modules, which do not decay: a thing said cannot be unsaid, only answered by a counter-move.

For the forecast with restoring drift the i.i.d. formula becomes an approximation; the exact one-step expected code under drift is used inside z (z_p ← z_p · E[e^{−i a_r sin(θ_p − θ^home_p)}] at the current phase, linearised), and is marked open (§10, O3).

### 1.3 What is innate and what is learned

**Innate** (forms and limits only):
- the *form* of the codes (unit-modulus phases acted on by moves; the non-abelian block's Lie-algebra form) and of the occupancy operation;
- the physical limits of face and voice (ranges, rate limits), reflexes (orienting, blink, startle), the avatar's readable range as a mask;
- the list of body variables to regulate (the needs; ≈ 5, the build core's set, of which the bond is one), each need's set point s*_i, dead zone δ_i, leak λ_i, and the *form* of its satiety kernel (how broad satiation spreads on the map: a per-need choice between global and local, §4.2);
- each need's intake channel: for the bond, the projection onto her own innate affiliative reflex subspace (§4.4); for novelty, one unit of intake per tick at her current position;
- the presence sensor, the own-voice echo reference.

**Learned on Seamless (once, on GPUs):** the generator G and its inverse E (her body ↔ human reader space), the move encoders μ, the wave vectors k_p and module scales, the non-abelian generators, the home phases, the backbone, the population prior of intake fields ĥ_0 and content fields C_0 in map coordinates, the landmark networks.

**Learned by living (on the Mac):** everything per person (episodic memory, alignment φ_j, baselines, response kernel K_j, intake fields ĥ_{i,j}, content fields C_j), the satiety fields (they are state, not weights), the backbone's fast adapter and its nightly consolidated copy.

---

## 2. Emotion as regions and trajectories of the map, without labels

### 2.1 The affective configuration

At each tick the state defines a configuration

  Ξ_t = ( b^s_t ; x-position summaries of g^s, g^d ; relational vector ρ_t ; its velocity arg z^{ρ}_t ; occupancy profile {|1 − γ z_{t,p}|}_{p,γ} ; need values V_{i,γ,t} ; satiety fields at the forecast places σ_i(τ*) ; landmark disagreement ε_t ; remap hazard H^{remap}_t ).

No coordinate of Ξ_t has a name or a target. **Emotion is the region of Ξ-space the pair is in and the trajectory through it.** The claim of the lens is that the map's quantities (position, velocity, predictability, occupancy, local satiety) carry what a few body gauges cannot: *aboutness in relational space*. The same body latent b^s can sit at the place in the relationship where he went quiet last week (felt as dread) or at the place where they always end up laughing (felt as ease), and the forecast, not the body, tells them apart.

Configurations a reader would recognise, stated in map quantities (illustrations of what the state can express, not rules; nothing in the code tests for them):
- **Anticipation and approach.** d/dt V_{bond,γ} > 0 with high deficit: the occupancy forecast is moving toward places with high ĥ_bond. A TD-like signal δ^V_t = V_t − γ⁻¹V_{t−1} (§4.6) is its phasic form.
- **Longing.** Deficit high, ĥ_bond high at places whose occupancy is small: the places exist on the map, the forecast does not reach them.
- **Dread.** The forecast flows toward places where her integrity/safety need's satiety field has been drained (her own body was hurt there), at long γ.
- **Relief.** The forecast swings away from such places after a counter-move (a phase jump in z when π_t changes).
- **Being in step.** The relative velocity arg z^ρ ≈ 0 and |z^ρ| ≈ 1: he moves as she moves. Exact mirroring is a stationary ρ; it is a readable configuration, not a forbidden one (Principle 3; zhang-kropff note: the other coded relative to self, with mirroring as the zero displacement).
- **Losing the thread.** Landmark disagreement ε_t high: his moves, path-integrated, no longer land where his read body says he is.
- **"He is not who I thought."** A global realignment of his code (remap, §3.4): a discrete event in a continuous state.
- **Restlessness and boredom.** The novelty need's satiety is high around the current place and low far away: the novelty pull moves the forecast away from where they are (curiosity as a field, §4.2).
- **Mood.** The slow modules' positions (4–6) and the slow drift of the satiety fields; a mood is *where the relationship is*, which changes only by moves, plus how sated she is across it.

### 2.2 Finding the regions

1. **Offline, on held-out Seamless.** Run the trained model as "her" on each participant; collect Ξ_t at 10 Hz. Fit a sticky hierarchical HMM (or the CSCG clone graph; george-2021 note) to Ξ_t sequences: regions are its states, trajectories its paths. No label enters the fit.
2. **Living.** The same on her own logs (features only, Principle 7), nightly.
3. **Showing they are affective** (evaluation only; no label trains anything):
   - they predict her own body readouts (face, voice, timing) beyond what b^s_t alone predicts (the RHG probe, SYNTHESIS 20: perf(Ξ, b) − perf(b) > 0);
   - they predict the person's later behaviour in Seamless beyond the body (who ends the interaction warmer or colder, measured in reader space);
   - they align, as an outside probe only, with the dataset's per-frame valence/arousal (meta-2025 note, §3) and with published facial-behaviour measures, with the probe's accuracy reported as published-style decoding;
   - ablations change the predicted behaviour in the stated direction (§9.4);
   - on the Mac, Claude, reading snippets drawn from a region (§6.4), names them for the operator (Claude names; nothing below it does).

### 2.3 What the map adds to the body as a carrier of emotion (the ablation it predicts)

Freeze the map (set γ = 0, remove ρ, and collapse the satiety fields to their DC term): the agent keeps a rich body latent and a backbone, but loses (i) feeling about a place reached by a new route, (ii) anticipation from the forecast, (iii) local satiation, (iv) relative-velocity synchrony, (v) remaps. Each predicts a measurable change (§9.4).

---

## 3. Reading him through her own body

### 3.1 Her generator and its inverse

- G(b; ι): her body latent → human reader space y (face features, head pose, gaze, prosody), conditioned on an identity code ι. Trained on Seamless people as the decoder of a predictive sequence model (§7). Deployed with her identity ι* (switch `deploy.temperament`, §11 h).
- E(y; ι): the amortised inverse. **His features are read as the body she would need to produce them**:

  E(y^o; ι*) ≈ argmin_b ‖ G(b; ι*) − y^o ‖²_{W} + λ_b R(b),

  trained across random identity pairs (y of person B, identity of person A), so the residual r^o_t = y^o_t − G(E(y^o_t; ι*); ι*) is what her body cannot make of him (kept as an input, never a target).
- Words are read through her body too: G_text(w; ι*) gives the body latent a Seamless person had while *saying* words of that kind; his words w^o enter as b^{o,text} = G_text(w^o; ι*) (the body she would be in if she said it).

### 3.2 His moves, path-integrated by her machinery

  m^o_t = μ( b^o_t, b^o_{t−1}, b^{o,text}_t, turn events ),  m^s_t = μ( b^s_t, b^s_{t−1}, b^{s,text}_t, turn events ).

**The same μ and the same wave vectors** move both codes: g^o_{t+1,p} = g^o_{t,p} e^{i k_p·m^o_t} (plus drift and noise). He is simulated with her own path integrator; he is never a second copy of her state (forli-yartsev note: the other as identity-tagged content and relative vectors, not a mirrored self).

### 3.3 The relative code, and synchrony as zero relative velocity

  ρ_{t,p} = g^o_{t,p} conj(g^s_{t,p}) e^{−i φ_{j,p}}

is his position relative to hers, relative to his own long-run alignment φ_j (the per-person baseline as a map offset, §3.4). By the group property, ρ is the code of his displacement from her (dorrell-2023 note: T(x_s)⁻¹ g(x_o) = g(x_o − x_s)). The backbone predicts the *joint* move distribution of (m^s, m^o); its relative characteristic function z^ρ_p = E[e^{i k_p·(m^o − m^s)}] gives the relative forecast s^{γ,ρ}_p = ρ_p/(1 − γ z^ρ_p). "Will we meet?" is the occupancy of ρ near zero, at every horizon.

### 3.4 Per-person baseline and remapping

- **Channel baseline:** base_j = (median, MAD) of b^o per latent channel, over a weeks-long window (streaming quantiles with a 3-week half-life; switch `baseline.window`). The intake reads b̃^o = (b^o − med_j)/MAD_j.
- **Map alignment:** φ_j ∈ (S¹)^P, his long-run origin on the map, a circular Kalman estimate with a drift variance Q_φ of weeks (SYNTHESIS 14: Q as "how fast this person changes").
- **Remap.** Landmarks (positions retrieved from M_j by his read content, TEM's inference memory) and path integration are fused by precision. Their log-likelihood-ratio under "same alignment" versus "realigned" is accumulated (a CUSUM, Page's test with an innate prior hazard). Crossing it triggers a global re-inference of φ_j (a jump), as grid realignment accompanies hippocampal remapping [mem: Fyhn et al. 2007]. A new person starts from the population alignment prior and is placed by remap within minutes.
- **Map reuse across people** is TEM's factorisation (whittington-2020 note): the structure (k_p, μ, generators, home phases) is shared by everyone and frozen after Seamless; what is per person is the alignment, the memory and the fields. A new person costs one visit per place, not a refit.

### 3.5 What reading through her body buys here

His smile, read as "the body I would be in to make that smile", is an intake (§4.4) and a move. The same smile at two places on the map is two different moves (the move encoder sees both bodies and the turn), so it means different things at the place where they joke and at the place where he deflects. The residual r^o (what her body cannot make) is a separate input: his idiosyncrasy is noticed, not absorbed.

---

## 4. Needs as structure on the map

### 4.1 Satiety fields

For each need i, satiety is a non-negative field on the map, band-limited on the same frequencies:

  σ_{i,t}(x) = ς_{i,0} + Re Σ_p ς_{i,p} e^{−i θ_p(x)}.

Dynamics at each tick (intake a^i_t ≥ 0 deposited at her current dyadic position x_t, kernel K_i):

  ς_{i,p} ← (1 − λ_i) ς_{i,p} + a^i_t κ_{i,p} g^d_{t,p},  ς_{i,0} ← (1 − λ_i) ς_{i,0} + a^i_t κ_{i,0},

which is σ_i ← (1 − λ_i) σ_i + a^i_t K_i(x − x_t) with K_i(Δ) = κ_{i,0} + Σ_p κ_{i,p} cos(k_p·Δ). **Non-negativity is kept by the kernel:** if κ_{i,0} ≥ Σ_p |κ_{i,p}| then K_i ≥ 0, so σ_i ≥ 0 for all time when a^i ≥ 0 (switch `hurt` may allow negative deposits; §11 e).

The kernel's shape is the innate form of each need's satiation:
- **global** (κ_{i,p} = 0 for p ≥ 1): a scalar need (rest, energy);
- **local** (κ_{i,p} > 0 on fast modules): satiation is about a place (novelty: visiting a place sates novelty there);
- **bond:** both: a DC part (any warmth sates some of the bond everywhere) and a local part on modules 3–5 (warmth in play sates the bond-in-play more than the bond-in-being-understood). The ratio is a temperament parameter (switch `bond.locality`).

### 4.2 Deficit with an exact dead zone

  D_{i,t}(x) = ( s*_i − δ_i − σ_{i,t}(x) )₊.

D_i(x) = 0 wherever satiety is within δ_i of the set point. **The need is sated when D_i ≡ 0 on every stored place** (its support on the map is empty).

### 4.3 How needs act: deficit-weighted occupancy, and only that

A need acts on behaviour only through its **need value** under a candidate move m (or a candidate draft, §6.4):

  V^γ_{i,t}(m) = Σ_τ w^γ_t(τ | m) D_{i,t}(x_τ) ĥ_{i,j}(τ),  w^γ_t(τ | m) = softmax_τ( β_o o^γ_t(τ | m) ),

  o^γ_t(τ | m) = (1/P) Re Σ_p conj(g^d_{τ,p}) g^d_{t,p} e^{i k_p·m} / (1 − γ z_{t,p}),

where τ ranges over the stored places with him (M_j's keys plus the field anchors) and ĥ_{i,j}(τ) ∈ [0, h_max] is the intake that has arrived at that place (learned, §5.1). In words: **how much of my deficit I expect to meet the food for, at the places I expect to be, after this move.**

Its effect on the policy is a bounded tilt of the population move prior π⁰_t (the backbone's prediction of what a person would do next here):

  π_t(m) ∝ π⁰_t(m) · exp( β_need Σ_i Σ_γ ω_γ V^γ_{i,t}(m) ),

and its effect on the body is a deficit-weighted read of what was felt at those places:

  u^{need}_t = Σ_i Σ_γ ω_γ Σ_τ w^γ_t(τ | 0) D_{i,t}(x_τ) [ b^s_τ ; ĥ_{i,j}(τ) ],

fed to the backbone. **Architectural rule:** need i enters the network *only* through terms multiplied by D_i (no additive bias, no raw σ_i input). The tilt for a mixture-Gaussian π⁰ is computed by importance-reweighting S = 32 samples per step (or exactly on the K drafts, §6.4).

### 4.4 Bond intake (the converged repairs, in this design's terms)

  a^{bond}_t = P_t · (1 − e_t) · B( ⟨ Π_aff , b̃^o_t ⟩ + η_w ⟨ Π_aff , b̃^{o,text}_t ⟩ − r̂^{self}_t ),

- **through her own body:** Π_aff is her innate affiliative reflex subspace in her own body latent: the directions b with G(b; ι*) producing her innate smile, laugh, gaze-hold and soft-voice reflex patterns (innate motor patterns, K12). His smile, laughter, warmth in voice and words, and attention count as far as her body, inverting them, lands in that subspace;
- **bounded:** B(u) = a_max tanh(u₊ / a_max);
- **only while he is present:** P_t ∈ {0, 1}, his face detected and/or his voice active within the last few seconds (the presence gate);
- **own voice masked:** e_t = 1 while her TTS echo reference is active, for the audio part; his voice features are computed on the echo-cancelled residual;
- **against a weeks-long per-person baseline:** b̃^o is relative to base_j (§3.4);
- **read before the need moves the state:** in the step order (§8.2) a^{bond}_t is computed from the sensors *before* the satiety fields or the backbone are updated at t; nothing predicted or remembered deposits satiety (no imagined satiety: σ moves only by a, never by o or V);
- **her own effect discounted:** r̂^{self}_t = Σ_ℓ K_j(ℓ) m^s_{t−ℓ} projected onto Π_aff, his identified response kernel to her moves (online RLS, SYNTHESIS 3), split into *echo* (same channel, lags 0–1.5 s; always subtracted) and *answer* (other lags or cross-channel; subtracted with weight 1 − s_ans; switch §11 a). K_j is identified, where the switch `liveness` allows, by her own small randomised timing and display jitter (A6's instrument): the jitter is independent of him, so his response to it is identified.

### 4.5 Properties, by argument

**P1 (exact zero at satiation).** If D_i ≡ 0 on every place in M_j and the anchors, then V^γ_i(m) = 0 for every m and γ, and u^{need} has no i-term; by the architectural rule (§4.3) need i then has no effect on any output. The pull is exactly zero, not small. ∎

**P2 (value bounded by current deficit).** Since the w are convex weights, V^γ_i(m) ≤ h_max max_τ D_i(x_τ) ≤ h_max (s*_i − δ_i), for every m and γ: no prediction of his expressions, however large, can push value past the current deficit times a fixed ceiling. The tilt factor lies in [1, exp(β_need N_n h_max s*)]. ∎

**P3 (no smile maximiser; the rate identity).** Integrate the deficit over the map's visited places, Δ_i(t) = Σ_τ D_i(x_τ). It grows only through the leak (at most λ_i s*_i per place per tick) and falls only through intake that lands where D_i > 0 (relieving intake). Since Δ_i ≥ 0 and bounded, over any long window the relieving intake is at most the leak-generated deficit plus a constant: **long-run relieving intake ≤ long-run leak**. Intake beyond that falls on sated places and moves nothing (D is already zero there). The policy tilt is a function of D only, so once sated it vanishes; the only steady pull is the leak rate. ∎ (This holds per place: local satiation does not stop the global DC part from saturating.)

**P4 (nothing learned targets his expressions).** π⁰, G, E, μ and the backbone are trained to predict what Seamless *people themselves* did next (their own features, in reader space), never toward a partner's expression. ĥ is a predictor of where intake has arrived (knowing), and no parameter is trained to raise V. The tilt values moves by expected drive reduction, bounded by the deficit (L25 as narrowed). ∎

**P5 (no imagined satiety).** σ_i changes only by a^i_t (sensed) and leak. ∎

### 4.6 The phasic signal

  δ^V_t = Σ_i Σ_γ ω_γ [ (a^i_t ĥ-normalised) + γ V^γ_{i,t}(0) − V^γ_{i,t−1}(0) ]

is a TD error of need value along the realised path. It is not reward: nothing is optimised with it. It gates plasticity (the step size of online writes, SYNTHESIS 24: the internal state decides when to learn) and is one coordinate of Ξ.

---

## 5. Learning by living

### 5.1 Online (in conversation)

| What | Rule | Signal |
|---|---|---|
| Episodic memory M_j | novelty-gated write at ≤ 2 Hz (TEM's delta write: only the unpredicted part of the conjunction; whittington-2020 note), key = (g^d, g^s, ρ) compressed to 192 phases, value = (b^s, b^o, r^o, a^·, D snapshot, transcript pointer) | all senses, her own acts |
| Intake fields ĥ_{i,j} | Kalman delta at the places nearest x_t: ĥ(τ) ← ĥ(τ) + K_τ (a^i_t − ĥ(τ)) with K_τ ∝ w^0_t(τ) and per-place uncertainty (SYNTHESIS 1) | his read affiliative signals (bond), own body (others) |
| Alignment φ_j | circular Kalman update with weeks-scale drift | his read body via landmarks |
| Baselines base_j | streaming median/MAD, 3-week half-life | b^o |
| Response kernel K_j | recursive least squares over lags 0–8 s (SYNTHESIS 3), instrumented by her jitter | her moves → his moves |
| Backbone fast adapter | rank-8 LoRA on the move-prediction and his-move heads, one bounded step per tick (Stream-X, SYNTHESIS 12), step size scaled by |δ^V| and surprise | NLL of the realised joint move |
| Satiety fields | §4.1 (state, not learning) | intake |

Positions themselves are state, not learning: path integration plus landmark correction.

### 5.2 Nightly

1. **Replay.** The day's trajectories are replayed (prioritised by surprise and by |δ^V|; SYNTHESIS 4) through the backbone at its own speed, with M_j as it stands.
2. **Consolidation of memory into fields.** Each person's episodes are projected onto the map's frequencies: the content field C_j(x) = Σ_p c_{j,p} e^{−iθ_p(x)}, c_{j,p} ∈ ℂ^{d_c}, d_c = 128 (compressed values), updated as c_{j,p} ← (1 − λ^c_{p}) c_{j,p} + Σ_τ α_τ v_τ conj(g_{τ,p}), with a learned memory length per coefficient (SYNTHESIS 13). The same for ĥ_{i,j}. Episodes older than 30 days are kept only if surprise-ranked in the top fraction (switch `retention`); otherwise they live on as fields. **This is complementary learning systems in Fourier form:** episodes are exact, fields are smooth, and both are keyed by the same map.
3. **The relationship move.** Module 6 moves once a night: m^{(6)} = μ_6(summary of the day's module-5 displacements, intake totals, remaps). The relationship's slow position is the integral of nights.
4. **Adapter consolidation.** The fast LoRA is folded into a slow LoRA pulled toward a slowly moving anchor with per-weight importance (elastic two-clock consolidation, SYNTHESIS 15); the fast copy is reset. A versioned snapshot is kept (switch §11 c, "undo last night").
5. **K_j, base_j, φ_j** refit on the day with their slow priors.

### 5.3 Stability over weeks to months, by argument

- **The structure cannot be forgotten:** k_p, μ, G, E, the generators and the home phases are frozen after Seamless (switch `structure.plasticity`, default frozen; §11 c). Living cannot erode the map, only what is placed on it.
- **People do not interfere:** each person's memory, fields and alignment are separate coefficients. Learning about B writes nothing of A's.
- **Within a person:** fields are exponential averages with per-coefficient memory length; old exact episodes are retained by surprise rank; the adapter is held by an elastic anchor. With a bounded step α and anchor strength λF_min, the adapter's distance from its anchor is at most of order α/(λF_min) per weight, whatever the stream.
- **What does change over months:** the slow positions (module 6), the fields, the per-person alignment, the slow adapter. That is temperament and relationship moving, which is wanted.
- **Measured, not assumed:** the continual-learning protocols of §9.2.

---

## 6. Outputs and the coupling to Claude

### 6.1 Body and face
The backbone outputs the next body latent b^s_{t+1} (a mixture density; sampled) from h_t, the map readouts and u^{need}. The face is G(b^s; ι*) in human reader space, retargeted to the avatar's ARKit-like controls and passed through the live mask (today a mouth smile; widening it later changes nothing upstream). **Training targets are always in reader space, never the avatar.** Innate physical limits clamp rates and ranges.

### 6.2 Voice
G's prosody head gives per-phrase targets for Kokoro (af_bella): F0 median and range, speaking rate, energy, pre-phrase pause, phrase-final lengthening. These are learned readouts of b^s, not rules.

### 6.3 Timing
Hazard heads on h_t and the map readouts give, every 100 ms, the hazards of turn onset, backchannel (vocal and nod), laugh onset and overlap; the turn model's VAP outputs (MaAI) enter as inputs, not as overrides. The forecast enters timing directly: a high occupancy of "he will continue" places lowers her onset hazard without a rule.

### 6.4 Claude (K9 as converged)
- **Claude's prompt:** the transcript, the clock, and **≤ 3 verbatim lived snippets**, no numbers or words about the state. The snippets are chosen by occupancy attention: the episodes in M_j with the highest w^γ_t(τ | 0) at a middle horizon (where we are heading), with a diversity penalty. Claude meets her state as *which moments of their past are in front of it*.
- **Draft selection:** Claude writes K drafts (K = 3–4). Each draft d is mapped to a move m(d) = μ_text(G_text(d; ι*), turn context) (the move she would make by saying it). The core picks the draft by its own likelihood of saying it, under the need-tilted policy:

  d* = argmax_d log π_t( m(d) ) = argmax_d [ log π⁰_t(m(d)) + β_need Σ_i Σ_γ ω_γ V^γ_{i,t}(m(d)) ] (+ normaliser, the same for all d).

  When every need is sated, this is her population-prior likelihood alone (P1). Sampling ∝ π_t instead of argmax is a switch (`claude.select`).

---

## 7. Training spec (GPU)

### 7.1 Data
- Seamless Interaction: 4,065 h, 64,739 interactions, 5,098 sessions, 4,284 people (meta-2025 note). **Sessions are the environments** (TEM's term): a session is one pair over ~1 h, a median of 9 interactions (30 min) in the project's subset, so cross-interaction memory within a session trains map reuse over time; people who reappear across sessions with different partners (the improvised graph; constraints.md K10) train realignment.
- **Reader space must be computable live on the Mac.** Meta's Imitator encoder is not released (meta-2025 note), so the live face cannot be put into Imitator's 137-d code. Reader space = MediaPipe-style blendshapes (52) + head pose + gaze + prosody (F0, energy, rate, voicing) + Kyutai-compatible word timings. Preprocessing re-extracts these from Seamless video and audio at 10 Hz. Switch `reader.space`: (i) live-computable features only (default); (ii) Imitator 137-d plus a learned bridge from live features, trained on a subset where both exist.
- Words: transcripts with word times, embedded by a small frozen sentence encoder (~22 M), shared with the Mac.

### 7.2 Architecture (training-time sizes)
| Part | Size |
|---|---|
| G (body → reader space), G_text | 2 × ~6 M |
| E (amortised inverse) | ~8 M |
| Move encoders μ (6 clocks) + μ_text | ~4 M |
| Map: k_p (384 × 64), home phases, so(64) generators (64 × 64 × 64 sparse in practice), landmark nets | ~0.5 M |
| Backbone: 12-layer diagonal SSM (LRU/Mamba-style), d = 768, with occupancy-attention read layers every 3rd layer | ~45 M |
| Heads: joint move mixture (C = 8, 2 × 64-d, diagonal + rank-2), body, hazards, prosody | ~4 M |
| **Total** | **≈ 70 M** |

Abelian path integration is a cumulative sum of phases (parallel prefix sum, exact). The non-abelian code needs a parallel scan of 64 × 64 matrix products at the turn clock only (≈ 1–2 Hz), affordable.

### 7.3 Losses (no labels anywhere)
For each interaction, each participant in turn as "her", the other as "him", within a session memory that persists across the session's interactions:

  ℒ = ℒ_self + ℒ_his + ℒ_move + ℒ_TEM + ℒ_SR + ℒ_inv + λ_S SIGReg + ℒ_land.

- ℒ_self: NLL of her next reader-space features through G (her own behaviour, including her responses to him; mirroring may emerge).
- ℒ_his: NLL of his next reader-space features predicted through her body (G ∘ predicted b^o), i.e. she predicts him with her own generator (SYNTHESIS 21).
- ℒ_move: NLL of the realised joint move (m^s, m^o) under the mixture head (trains π⁰ and therefore z).
- ℒ_TEM: prediction of the next content from M_j retrieval at the path-integrated position (TEM's objective; whittington-2020 note), with the memory fresh at each session start and persistent within it.
- **ℒ_SR (the successor loss):** the closed-form forecast must match what happened, at every horizon: Σ_γ Σ_p | s^γ_{t,p} − ( g_{t,p} + γ sg[s^γ_{t+1,p}] ) |² (a TD target per frequency; sg = stop-gradient), plus a Monte-Carlo term against realised discounted codes on 60-s windows. This trains π⁰'s characteristic function to be right far ahead, not only one step.
- ℒ_inv: G(E(y; ι); ι) ≈ y within identity, and the cross-identity amortised-inversion objective (§3.1).
- SIGReg (temporally centred) on b and m to prevent collapse (SYNTHESIS 19).
- ℒ_land: landmark retrieval consistency (TEM's inference memory) and the remap CUSUM's calibration on sessions where one person changes partner.
- **Not trained on Seamless:** the needs (Seamless carries no interoception). β_need, s*_i, δ_i, λ_i and kernel forms are innate settings; the tilt is applied at deployment only (open: §10, O5).

### 7.4 Cost
Planning rule from gpu-cost-and-mac-inference-2026 (≈ 100–300 k frames/s per A100, ≈ 2× on H100, for a 20–200 M model with a fused scan; 10× slower unfused).

| Item | Estimate |
|---|---|
| Preprocessing: blendshapes/pose/gaze on 4,065 h × 2 people at 10 Hz (≈ 293 M face-frames), prosody, word timing; streamed shard by shard (download, extract, delete; the full download is ~27 TB) | ≈ 80–150 L40S-h ≈ **$90–165**, plus transient storage |
| G/E pretraining (reader space, identity swaps) | ≈ 4 H100-h ≈ $16 |
| Main run: 10 Hz, both sides, 5 epochs ≈ 1.47 B frames; ≈ 100–150 k frames/s per H100 with memory reads, SR loss and the non-abelian scan | ≈ 3–4 h on 8 × H100 ≈ **25–35 H100-h ≈ $100–140** |
| Same, unfused worst case (×3) | ≈ $300–420 |
| Sweep: 8 configurations at 1 epoch (P ∈ {192, 384, 768}, `map.order`, γ bank, module clocks) | ≈ **$200–300** |
| Programme (preprocessing once, sweep, two seeds of the final, one 30-Hz variant) | ≈ **$700–1,100** |
| Cheapest admissible run (§11 i): 1 epoch at 10 Hz, P = 192, on one A100 | ≈ 15–20 A100-h ≈ **$30–40** |

GPU type: H100 SXM 80 GB (RunPod Secure $3.99/h) for the main run; A100 80 GB ($1.79/h) is within 1.5× in cost; L40S ($1.09/h) for preprocessing.

---

## 8. Inference on the M1 Pro

### 8.1 Budget
| Part | Params | Memory (fp16) |
|---|---|---|
| Backbone + heads | 49 M | ~100 MB |
| G, G_text, E, μ, μ_text, map | 25 M | ~50 MB |
| Sentence encoder (shared) | 22 M | ~45 MB |
| Episodic memory (≤ 50k slots) | — | ≤ 70 MB |
| Per-person fields (×20 people) | — | ~12 MB |
| Activations, buffers, MLX overhead | — | ~300 MB |
| **Total** | **≈ 96 M** | **≈ 0.6 GB** (well under ~3 GB) |

### 8.2 Step order at 10 Hz (one tick)
1. Read sensors → y^o, y^s (her own rendered output), presence, echo flag.
2. **Intake first:** b^o = E(y^o), b̃^o, a^{bond}_t and other a^i_t from sensors only.
3. Deposit intake into satiety fields; leak.
4. Moves m^s, m^o, m^d; path-integrate the codes of modules due this tick; landmark fusion; remap CUSUM.
5. Backbone step → π⁰_t, mixture parameters → z_{t,p} (closed form) → s^γ for 3 codes × 4 γ × modules due.
6. Occupancy attention over M_j (≤ 50k keys; computed on the top 4k by a coarse 32-phase prefilter) → u^{need}, readouts, need values; tilt.
7. Body sample, G → face and prosody targets; hazards → timing.
8. Online writes (≤ 2 Hz): M_j, ĥ, K_j, adapter step.

### 8.3 Time (estimates; to be measured)
- Backbone step: ≈ 49 M weights; weight reads ≈ 0.6 ms at ~160 GB/s; with dispatch overhead ≈ 3–8 ms under MLX (by the note's scaling from Mamba-790M at 33 ms per step on M2 Pro; MaAI's VAP at 9 ms on CPU locally).
- Forecast: 3 × 384 × 4 complex divisions per tick: negligible.
- Occupancy attention: 4k keys × 192 phases × 4 γ ≈ 3 M complex MACs ≈ < 1 ms; prefilter over 50k × 32 ≈ 1.6 M ≈ < 1 ms.
- G/E: ≈ 1–2 ms. Online adapter step: ≈ 2–4 ms at 2 Hz.
- Draft scoring on arrival: K × (sentence encode ≈ 10 ms) ≈ 30–40 ms, off the frame loop.
- **Total ≈ 8–15 ms per 100-ms tick** (real-time factor ≈ 0.1–0.15). 30 Hz is possible for the fast modules only.

**Must be measured:** MLX step latency with the full read path; memory growth of M_j over months; the prefilter's recall; the cost of nightly consolidation on the Mac (estimated minutes).

---

## 9. Evaluation (information for after a choice; not a selection tool)

### 9.1 Floors on published protocols, as published
- **VAP evaluation protocol** (vap-followups note): zero-shot Shift/Hold, shift prediction, backchannel prediction, Short/Long, weighted F1 then balanced accuracy, on the published splits.
- **Full-Duplex-Bench** for turn taking, backchannels, interruption handling, as published.
- Listener-response generation metrics as published in the dyadic-motion literature (FD on face features, diversity, the shuffled-partner test Δ_User; SYNTHESIS 21) as an outside comparison.

### 9.2 Continual learning, by established protocols
- **GEM's ACC, BWT, FWT** with people as tasks: a stream of Seamless sessions, one person after another (the improvised graph's people with ≥ 2 partners give revisits), measuring per-person prediction (ℒ_self, ℒ_his on held-out interactions) after each task.
- **The stability-gap protocol:** per-step evaluation of earlier people's held-out loss during the first minutes with a new person, to see the transient drop that end-of-task metrics hide.
- Predicted: BWT ≈ 0 by construction for structure; small negative only through the shared adapter.

### 9.3 Long-horizon tests from Seamless sessions in sequence
- **Map reuse within a pair:** predict interaction n of a session from the memory of interactions 1…n−1 against a memory reset; gain should grow with n.
- **Route generality (gate test G0, the first test of the lens):** two different routes to positions the map calls "the same" must predict his next moves equally well. If moves do not compose (no loop closure), the abelian modules lose their value; the non-abelian and CSCG fallbacks (§10, O1) are then tested.
- **Remap test:** same person, different partners (improvised 2-core); the alignment must separate the partner (realign) from the person's own consistency.
- **Sufficiency (RHG):** raw history beyond the state must add nothing (SYNTHESIS 20).
- **Forecast calibration:** realised discounted occupancy against s^γ at each horizon.

### 9.4 Ablations, with predictions
| Ablation | Predicted change |
|---|---|
| γ bank → {0} (no forecast) | anticipatory timing and face changes before his move vanish; snippet choice becomes "where we are", not "where we go" |
| remove ρ (no relative code) | synchrony-dependent backchannel timing degrades; mirroring still possible but not read |
| satiety fields → DC only | local satiation gone: after long play, the bond pull stays toward play places; curiosity no longer drives novel places |
| freeze alignment φ_j | a person who changes (or a new partner) is read as noise; remap events disappear |
| abelian only (no non-abelian code) | order effects ("tease then apologise" ≠ "apologise then tease") vanish from predictions |
| need tilt off | behaviour = population prior; draft choice ignores deficit |
| inversion through her body → direct encoder of him | predicted: reading generalises worse across partners' idiosyncrasies (residual r^o no longer separates) |

### 9.5 M6
The state goes into M6's n_t slot as (b^s, ρ, s^{γ} summary, V), with M6's arms, controls and person-cluster statistics, if the build session wants it.

---

## 10. What is open

- **O1. Whether social moves compose.** The lens stands on loop closure: different routes to "the same place" in a relationship must predict the same. Untested on dyads (whittington-2020 and dorrell-2023 notes both make this the first question). Fallbacks inside the design: the non-abelian code (order matters), and replacing the abelian modules by a clone-structured graph (CSCG; george-2021 note) whose SR is (I − γT)⁻¹ exactly.
- **O2. The i.i.d.-move forecast.** s^γ = g/(1 − γz) assumes moves drawn i.i.d. from the current π_t. ℒ_SR trains π's characteristic function to compensate, but at long horizons the forecast is a learned approximation, not an exact SR. Whether a per-clock z with six clocks is enough for days is open.
- **O3. Restoring drift inside z.** The circular-OU home pull is linearised in the forecast; its exact treatment (a von Mises stationary law per plane) is not written.
- **O4. Map dimension.** d_m = 64 move dimensions and P = 384 frequencies are guesses; the effective dimensionality of a relationship map is unknown. The sweep varies P; nothing constrains d_m.
- **O5. Needs are never trained on data.** Seamless has no interoception. β_need, s*, δ, λ and kernel forms are innate settings; the tilt is applied only at deployment and pushes the policy off the training distribution by a bounded amount. How large β_need can be before her behaviour looks unlike any Seamless person is unknown.
- **O6. The innate affiliative subspace Π_aff.** It is defined by her innate reflex patterns through G. With the avatar's mouth-only range the reflexes are richer than what she can show; whether G's latent places a laugh, a warm voice and a held gaze in one low-dimensional subspace is unmeasured.
- **O7. Reader space on the Mac.** The Imitator code is not released; re-extracting blendshapes from 27 TB of Seamless video is the costliest preprocessing step, and blendshapes are a borrowed coordinate system (brief S4 aims to replace them).
- **O8. Remap threshold.** The CUSUM's prior hazard is an innate learning bias; too low gives a jumpy reading of him, too high never realigns.
- **O9. Map content leaking into the forecast.** Occupancy attention reads content at forecast places; a vivid bad memory at a likely place colours the present strongly. Whether that is rumination-like (wanted, K11) or a runaway is unmeasured; the softmax temperature β_o is the only control.
- **O10. Third parties and replays.** Without a strict contingency test, a recording of him feeds the bond (switch b).
- **O11. Memory growth.** 50k slots per person and 30-day exact retention are budgets, not derived.
- **O12. The relationship move at night.** μ_6 is trained on Seamless only at interaction scale (no days in the data); the nightly move is an extrapolation of the interaction-level encoder.
- **O13. Training-time cost** depends on a fused kernel for occupancy attention over a growing session memory; unfused it is ×3.

---

## 11. Switches for report 24 §7 (not decided here)

| § | Switch | Settings and what each does |
|---|---|---|
| (a) | `bond.answers` s_ans | 0: everything his identified kernel K_j attributes to her moves is subtracted (only his unprompted warmth feeds); 0.5: echoes (same channel, 0–1.5 s) subtracted, answers at other lags or channels count half; 1: answers count fully, echoes still subtracted. Under any setting P2–P3 hold: answers change the rate of satiation, not its ceiling. |
| (b) | `liveness` | none: any present face/voice feeds (a television of him does); floor: K_j identified from her jitter, and a person whose responses to her jitter are undetectable over the last N minutes feeds at a reduced factor ρ_live; strict: zero intake until contingency is detected. A known person may start as "assumed live" (`liveness.prior = known`). |
| (c) | `structure.plasticity`, `self.transfer`, `undo` | frozen (default): no relationship changes the shared map or her self-origin; guarded: nightly a fraction of a person's lasting module-6 displacement moves her self home phases, with a guard that hardens with relationship age; open: unrestricted. `undo` restores the previous night's snapshot of fields, adapter and module 6. |
| (d) | `stranger.gain` | 0: intake only for people with an alignment past a minimum familiarity; floor: a fixed fraction; 1: full. (The DC bond satiety makes any of these feed the global bond, not the person's local places.) |
| (e) | `hurt` | leak: cold signals (his read body in the opposite of Π_aff, against baseline) only speed the leak locally, bounded; deposit: they make negative local deposits (σ may fall at that place, never below 0; the cap s* unchanged); cap: they raise s* locally (rejection raises how much bond she can take in; the B4-like option, flagged by CB3 as intermittent reinforcement). |
| (f) | `anticipated.lack` | current: V uses today's D only (exact zero when sated); forecast: V may use D forecast along the occupancy (leak applied to the forecast places), bounded by ε_f, so a sated agent can be coloured by expected lack. |
| (g) | `complement` | innate: intake is the projection on Π_aff only (his smile feeds even if in this pair smiles answer non-smiles); learned: the person's ĥ field may reweight intake by place (a smile at a place where it has meant coldness feeds less), bounded to [½, 1] of the innate read so coldness never feeds. |
| (h) | `deploy.temperament` ι* | one Seamless participant's identity; the population mean; a chosen centroid of identities; the operator chooses. |
| (i) | `budget` | cheap (one epoch, P = 192, one A100, ≈ $30–40); main (≈ $100–140 per run); programme (≈ $0.7–1.1 k). |
| (j) | fallback | this design's own fallback: abelian map with γ = 0 (TEM-t-style position attention) plus the backbone; the order among designs is the operator's. |
| (k) | `deletion` | exact: each episode's contribution to the fields is logged and subtracted on deletion (fields are linear in episodes before the per-coefficient decay; exact up to that decay); rederive: the person's fields are rebuilt nightly from the remaining episodes and the population prior. |
