# IS-v2 round C, C10 (cross-breed): the Recollective Horizon

**Core × donors.** A8 (the recollective state) × F3 (the two-sided logarithmic time axis) × A1 (the dyadic mirror world model).

**The question (00-brief.md §1).** Can the present be settled recall over a world model of the pair, looking hours to days back and ahead?

**Designer C10.** Written 2026-12-01. Binding sources read: round-C/00-brief.md; problem-internal-state-v2.md (all decisions); problem-internal-state.md; brief.md Principles; constraints.md; round-A/00-designer-brief.md with Addendum 2; round-B/00-brief.md §3 item 3; report.md, Report 24 §7. Parents read in full: A8, F3, A1. Their round-A critiques read: critic-C4 and critic-C5 (A8); critic-C12 and critic-C14 (F3); critic-1, critic-2, critic-3, critic-C4 and critic-C8 (A1). B3 was opened only to check that this design differs (§1.4). No other round-C file was opened. SYNTHESIS ingredients are cited by number; the underlying notes I relied on were read (karuvally-2025-eden, betteti-2026, masset-2025, cui-2026-hola, liu-2026-temporally-centered-sigreg, nagano-2026-dyaplex). Anything from memory is marked [mem].

---

## 0. The design in one page

**The claim.** The agent's present is not a vector that a learned transition carries forward. It is **the point where recall over its own lived moments settles**, as in A8. Two things change:

1. **Every remembered moment carries its own two-sided time ribbon.**
   - Behind it: what its past looked like at every decade of time, from a tenth of a second to years (F3's retention, compressed to nine decade bands).
   - Ahead of it: **what actually followed it**, at every decade. This is filled in by living past it: the first second at once, the next hour by tonight, the next week a week later.
   - So the settle matches the present's past at every scale against each moment's past at every scale. Its completion of the future side **is** the agent's expectation over seconds, hours and days.
   - Protention is not computed by a network (F3's chronal transformer) or by a learner's prediction (B3). **It is recalled:** "what followed, over the next hours and days, the moments whose last hour and last week looked like mine."
2. **The pair's world model is the parametric half of the same inference** (A1).
   - One causal model of a human body in dialogue runs twice in tied weights, as self and as him. It encodes both bodies into her own coordinates and predicts the next ten seconds.
   - Its prediction enters the settle as a convex prior term with high precision on the fast bands and none on the slow ones. **The fast future comes from the model; the slow future comes from recollection.**
   - This also lets the state leave the hull of memory (the main objection both critics raised against A8).

**Three further operations, each stated as an equation in §2:**
- **Recall across scales (scale-shift).** A remembered moment may be matched with its ribbon slid along the log-time axis. Its minute-shaped past can stand for the present's ten-minute or day-shaped past, and then its minute-shaped future stands for the present's coming hours. A shift costs a learned penalty that living makes unnecessary: once the agent has days of its own, it recalls days literally. Day-1 anticipation over hours borrows the shape of Seamless minutes. This moves F3's scale equivariance out of a network bias and into retrieval itself.
- **Belief and motive are two settles over one memory.**
  - The **belief settle** is untilted: what the present is.
  - The **motive settle** starts at the belief and descends the need-tilted energy: what the agent is drawn to.
  - Their difference, the **wanting vector**, is exactly zero at satiation by construction. Reading him and bond intake use only the belief. This answers C8's objection to A1 (needs bending beliefs about him) and the converged repair that intake be "read before the need moves the state".
- **Recall walks forward through lived sequences** when the input is weak. A slow trace of the present leans on each episode's lived successor (SYNTHESIS 11, EDEN). Alone in the evening, the agent's state moves through "what came next" in its own past, with a dwell time in closed form: reminiscence and rumination as dynamics.

**The core energy** (all symbols in §2):

> E_t(ξ) = ½‖ξ − o_t‖²_{Π_t} + ½‖ξ − f_t‖²_{Π^wm_t} − β⁻¹ log Σ_{c=(j,σ)} exp( −½β‖ξ − T_σx_j‖²_{Λ_c} + b_c(t) ),
>
> b_c(t) = log s_j + b_src(j) + b_shift(σ) + ½ log det Λ̄_c + α_seq ⟨x_{pred(j)}, u_t⟩_Λ + τ_c(t),

- ξ ∈ ℝ^1792 is [now block; felt past at nine decades; felt future at nine decades];
- o_t is the observation, including the exact live retention;
- f_t is the world model's prediction;
- c = (j, σ) runs over memory entries j and scale shifts σ;
- τ_c is the need tilt: zero in the belief settle, and exactly zero in the motive settle wherever the needs are met.

**Numbers.**
- **Live state:**
  - ξ^b, ξ^m, ξ^r ∈ ℝ^1792 (belief, motive and the partner read);
  - the exact live ribbon F̂_t ∈ ℝ^{46×300};
  - the world model's two streams (2 × 256-d slow state, about 1 M fast-weight scalars);
  - a mood context c_t ∈ S^63 and a slow trace u_t ∈ ℝ^1792;
  - four satiety memories, each a field over experience-space read at nine horizons.
- **The memory:**
  - 262,144 population prototypes;
  - up to 2²⁰ own episodes (about 3–4 months);
  - up to 65,536 schemas;
  - each entry 1.75 KB (int8).
- **Learned parameters:** about 92 M (the world model about 78 M).
- **Training:** about 50–80 A100-h per main run, **about $110–205** with data transfer. Programme with a sweep: **about $0.5–1.2 k** (§8).
- **M1 Pro:** about 10–20 ms per 100-ms tick (estimate). **About 2.9 GB at the memory cap with everything in RAM, or about 0.9 GB with entries memory-mapped from SSD** (§9).

---

## 1. Lineage: what each parent brings, what had to change, which objections the cross repairs

### 1.1 What each parent brings

| Parent | Brings | What had to change for it to fit |
|---|---|---|
| **A8 (core)** | The state as the MAP point of a need-tilted density over the agent's own lived episodes. One-shot emotional learning by writing. Satiable retrieval (a second memory of consumption cancels each episode's tilt, clamped, leaking). The swap read: his expression put where her own goes, her interior completed from her own episodes. Mood as retrieved-context drift. Verbatim snippets to Claude. Night consolidation into schemas and dreams. | **The episode gets a two-sided ribbon.** Its 3-s sequel block Q is replaced by nine future decade bands (0.1 s to years), filled by hindsight. The tilt is evaluated per horizon. The CCCP settle becomes a Gaussian mean-shift (MM) settle, because components now have their own masks (shifts, unfilled bands). The settle is split into belief and motive. The REMERGE dreams are joined by "analogies made literal" (§6.2). The 7-block 1,152-d pattern is reorganised into a 640-d now block plus 1,152 d of ribbon. |
| **F3 (donor)** | One logarithmic time axis, 46 Laplace scales from 0.1 s to 3.2 years, exact retention updates, gap jumps (absence is lived time). Event seeds written by Claude with a survival-conditioned footprint e^{−sL}. Hindsight that fills in as horizons elapse. The surprise and tilt ladders. Log-age-uniform replay. Plasticity half-lives tied to the timescale a parameter serves. | **The chronal attention field is removed.** Protention is the memory's completion of the future bands, plus the world model on the fast bands. Scale equivariance moves from an attention bias into the scale-shift of retrieval and into weight sharing of the band compressor. The diary is merged into the one memory. The now report is removed (K9). Needs enter only as deficits. The explicit resonance pull (K ≈ I) is dropped. Contact as attunement is not used for intake. |
| **A1 (donor)** | A tied self/other causal sequence model of human bodies in dialogue, trained on all of Seamless: reading him by filtering his signals through her own dynamics. A fast predictive prior. The reflected-prediction counterfactual (the part of his signal her own acts explain). Draft selection by her own likelihood of saying each draft. Need-gated write gates. Per-person attachment. | **It is no longer the affective state.** Its slow state shrinks from 1,024 to 256 dims per role and enters the memory as the "inner" sub-block. Its need field F_need is removed entirely: needs act only by tilting recall in the motive settle. Its per-person LaCT banks are dropped: the memory holds person specificity. GEM and the separate episodic store are dropped. Need-gated write gates move to the episode write strength. Its IB KL is replaced by temporally centred SIGReg (SYNTHESIS 19). Draft likelihood is conditioned on the motive settle. |

### 1.2 Round-A objections this cross repairs

| Objection (critic file) | Repair here | § |
|---|---|---|
| **A8: the state cannot leave the hull of memory** (critic-C4 O1; critic-C5 O1) | The world model's prediction is a convex prior term in the energy (C4's repair 2, C5's repair (a), with the learned transition *as* the free part). The observation term keeps its precision when recall is diffuse. Scale-shift widens the hull by analogy across time scales | 2.5 |
| A8: basins may be topics and turn regimes (C4 O2) | In the motive settle, deficits raise the precision of the interior block and the relief-bearing future bands. Criterion 1 is reported on I ⊕ future bands only | 2.5, 3.4 |
| A8: satiety spaces may not separate kinds of contact (C4 O3; C5 O5) | P_n's metric is learned contrastively on **her own hindsight ribbons** (what followed in her own body), not on his expressions | 6.2 |
| A8: reconsolidation and recall can run away (C4 O4; C5 O4) | Re-tags are separate low-strength variants, tethered to the kept original, capped per basin per day. The use term in night priority is normalised by lived share. The lived ribbon is never edited: only the felt past in ξ moves | 6.2 |
| A8: "through my own body" only as far as own episodes exist (C4 O5) | From day 1 he is read through her own tied dynamics (A1), whatever the memory holds. Babbled own-body episodes are written to the store on day 0 (C4 gap b). Contagion is weighted by own-episode mass | 4 |
| A8: source prior extrapolates 45× (C4 O6; C5 O6) | A local pseudo-count per index cell: own episodes displace population entries where she has lived | 2.4 |
| A8: bond seed is a smile detector in disguise (C4 O7) | Four innate templates (face, voice warmth, laughter, mutual gaze), voice and gaze weighted up until the face widens | 5.3 |
| A8: day-1 needs absent; population entries have no interiors (C5 O2) | The innate need physics runs on every Seamless self-stream; 𝓟 carries simulated deficits and relief ribbons, marked as the agent's needs run on human streams | 8.3 |
| A8: Λ-norm equivalence breaks (C5 O3) | Exact −½β‖ξ − x‖²_{Λ_c} in the logits (the mean-shift form keeps it automatically) | 2.5 |
| A8: no anticipation beyond 3 s; no endogenous mood drift; no model of his needs (C5, "cannot express") | Future bands to years; the EDEN walk; the swap read completes his deficit block in her need structure | 2.5, 4.3 |
| **F3: the now report breaks K9** (critic-C12 O1; critic-C14 O1, S1) | Removed. Claude gets the transcript, the clock and ≤ 3 verbatim lived snippets; the core picks among K drafts by its own likelihood | 7.4 |
| F3: closeness from her own mirroring and echo (C12 O2; C14 S2, O3) | Intake no longer uses attunement. It uses his reflection-discounted, echo-masked, presence-gated signals, read from the belief path (§5.3) | 5.3 |
| F3: raw needs in the ribbon; pull not zero (C12 O3; C14 O2, S3) | Only deficits enter the moment vector; every need path is gated by the current deficit; the motive settle equals the belief settle at satiation | 5.4 |
| F3: needs are four fixed ODEs (C12 O4) | Each need is a field over experience-space × horizon (satiable retrieval read at nine horizons) | 5.1 |
| F3: self-prediction narrows her (C12 O5) | No gradient ever trains the self stream on her own outputs (A1 §3.5). Online, nothing is trained at all: the memory is written. The residual risk (narrowing through recall of her own expressions) is stated open (§12) | 6.1 |
| F3: baseline 6 h (C12 O6; C14 S4) | T_j over weeks (median and MAD), frozen within a conversation; a separate fast baseline for camera drift only | 4.4 |
| F3: retention is a fixed filter bank, no hidden stance (C12 O7; C14 O5) | The state is a settle over memory, not a filter. An inner sub-block (the world model's slow state) flows into the ribbon at every scale. The EDEN walk gives self-sustained dynamics | 2.2, 2.5 |
| F3: slow scales trained thinly (C12; C14 O6) | Scale-shift recall, time-dilated replays in training, and slow bands filled by living | 2.5, 8.3 |
| F3: mirroring prior K ≈ I (C14 O7) | Dropped. Contagion is the swap read's completion entering the belief as evidence at a learned precision | 4.3 |
| **A1: the need field bends beliefs about him; training may cancel it** (critic-C8 O1; critic-2 O4; critic-3) | No field on the world model at all. Needs tilt recall in the motive settle only; the belief settle and the world model are need-free | 2.5 |
| A1: the field pushes the latent off its manifold (critic-C4 O2) | The motive state is a convex combination of remembered moments, the observation and the prediction. It cannot leave the data manifold more than the hull allows | 2.5 |
| A1: coordinates of s^O are free (critic-1 O1) | A cross-seat alignment term in training: the other-stream encoding of B from A's seat matches the self-stream encoding of B from B's seat (stop-gradient) | 8.3 |
| A1: the slow state goes unused; the bottleneck citation is misapplied (critic-2 O1; critic-1 O2) | The world model's slow state is no longer asked to carry affect; the memory does. It needs only to predict, under temporally centred SIGReg | 2.1 |
| A1: needs are a dozen scalars (critic-1 O3) | Fields over experience × horizon with person-specific setpoints | 5 |
| A1: no anticipation while sated (critic-1 O4) | A switch (report 24 §7 f): strict or permissive horizon forecast | 5.2, 11 |
| A1: intake circular; δ₀ a free session code (critic-2 O2, O3) | Intake targets come from innate templates and a frozen reflection model under stop-gradient; δ₀ is set from observables (familiar or stranger, time in session) | 5.3, 8.3 |
| A1: affiliation modes circular, lock-in (critic-3 X1; critic-C8 O3) | No refit modes. Four innate templates; the learned part is the memory's conditional expectation of the seed (tower property), fitted on the reflection residual | 5.3 |
| A1: an assembly (critic-C8 O2) | LaCT banks, GEM and the separate store are dropped. What is left: the tied world model, the memory, the satiety memories, the ribbon. Each has a lesion with a predicted effect (§10.4) | 1.1 |
| A1: "cannot place him" is not a state (critic-C8 O4) | The read settle's entropy and final energy are part of the interior block | 4.3 |
| A1: domain gap at the self input (critic-C4 O3) | Train in human reader space; the avatar read-back is a live precision mask on the own-expression observation. A read-back-degraded self view in 30 % of training sequences | 7.1, 8.3 |

### 1.3 Converged repairs (round-B/00-brief.md §3 item 3), where each is applied

- **K9:** transcript, clock, ≤ 3 verbatim lived snippets; the core picks among K drafts by its own likelihood (§7.4).
- **Exact zero at satiation:** the tilt carries a current-deficit gate G(δ) with G(0) = 0; the motive settle then equals the belief settle exactly (§5.4).
- **Bond intake:** his affiliative signals through her own reader and templates; bounded; presence-gated; read from the belief path before the need acts; own voice masked; against T_j over weeks; her own effect discounted by the reflected prediction, with an instrument as a switch (§5.3).
- **No learned output trained toward his expressions; no labels below Claude** (§8.2).
- **Human reader space for training; the avatar a live mask** (§7.1).

### 1.4 How this differs from B3

B3 makes A4's fast-weight learner predict F3's ribbon; its mood is the learner's momentum. Here **nothing predicts the slow ribbon**. Each remembered moment carries its own measured future, and the present's future is completed by settling over those moments, with scale-shift for horizons not yet lived. The state is a settle point, not a learner's weights. There are no fast-weight memories at the core (only inside the world model, for prediction).

---

## 2. The state (item 1)

### 2.1 The world model of the pair (from A1, slimmed)

**𝒲_θ** is one causal model of a human body in dialogue, run twice with tied weights: role S (the agent) and role O (him).
- **Inputs per role and tick** (Δ = 100 ms), all in **human reader space**:
  - face: AU-type channels, head pose and gaze;
  - prosody: F0 in semitones from the person's own long-run median, energy, voicing, tilt, rate;
  - VAD and VAP outputs;
  - word events (a causal sentence embedding at segment end);
  - for S, the efference copy of her commanded controls and her own read-back (§7.1);
  - his channels T_j-normalised (§4.4); his voice echo-masked.
- **Architecture:** d = 640; 8 Gated DeltaNet layers (fast weights, unit keys, α ≤ 0.999) and 2 sliding-window attention layers (10 s); a cross-stream mixer in every layer (each stream attends to the other's last second, role-tied); a learned role gain (γ_r, b_r) (Gallese's gain asymmetry, as in A1).
- **Slow state** z^r_t ∈ ℝ^256 per role: a diagonal complex LRU (time constants log-uniform from 0.2 s to 20 min), read from depths 5 and 10.
- **Outputs:** the predictive distribution of both bodies at horizons 0.1–10 s; hazards; a per-role body latent a^r_t ∈ ℝ^96 (the encoder's latent of that body at t, in shared coordinates); a situation summary S_t ∈ ℝ^152.
- **Size:** about 78 M parameters; about 1 M fast-weight scalars live.
- **Self-conditioning is excluded:** the S role is never trained on the agent's own generated output (A1 §3.5; sinha-2025 via A1).

**What it is for here:**
1. coordinates (both bodies, one encoder, one dynamics);
2. the fast prior f_t;
3. the reflected-prediction discount for intake;
4. the draft likelihood.

**It carries no need and no affect target.**

### 2.2 The moment vector and the live two-sided ribbon (from F3)

**The moment vector** m_t ∈ ℝ^300:

| Sub-block | Dim | Content |
|---|---|---|
| a^S | 96 | her body latent (from 𝒲, S role) |
| a^O | 96 | his body as her own body latent (from 𝒲, O role: tied weights) |
| w^own, w^his | 32 + 32 | leaky traces (τ = 2 s) of sentence embeddings of her words as spoken and his words (F3 §3.2) |
| d | 8 | the four needs' deficits at her present location: general and person-specific (§5) |
| ι | 32 | the inner sub-block: a projection of 𝒲's self slow state z^S (C14 O5's repair, filled by the world model) |
| p | 4 | presence, her voicing, his voicing, mutual gaze |

**Retention (exact; F3 §3.4).** For the 46 rates s_i = 10 · 10^{−0.2(i−1)} s⁻¹ (horizons τ_i = 1/s_i from 0.1 s to 3.2 years),

F̂_t(s_i) = e^{−s_i Δ_c} F̂_{t−Δ_c}(s_i) + (1 − e^{−s_i Δ_c}) p̄^{(c)}_t,

on tier clocks Δ_c ∈ {0.1 s, 1 s, 60 s} (fast 1–11, medium 12–21, slow 22–46). **Gap jumps** F̂(s_i) ← e^{−s_i G}F̂(s_i) + (1 − e^{−s_i G}) m^∅ apply for an absence of length G, where m^∅ is the moment vector of an empty room. The deficits are advanced in closed form (§5.1).

**Decade bands.** Band b = 1…9 holds scales i ∈ {5b − 4, …, 5b}: one decade each, from 0.1–0.63 s (b1) to 116 days–1.6 years (b9). Scale 46 is kept live only.

| b | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| horizon | 0.1–0.6 s | 1–6 s | 10–63 s | 1.7–10 min | 17–105 min | 2.8–17 h | 1.2–7 d | 12–73 d | 116 d–1.6 y |

**Band compressor.** C: ℝ^{5×300} → ℝ^64 is **one map shared by all bands** (scale-equivariant weight sharing). Then
u^−_t(b) = C[F̂_t(s_i)]_{i∈b}.
The compressed past ribbon is u^−_t ∈ ℝ^{9×64}. C is trained once (§8.3) and frozen.

### 2.3 The episode: a moment with its past and its future at every decade

An episode is a 0.5–3 s event segment, cut where 𝒲's one-step surprise peaks (A8 §2.5). Its pattern x_j ∈ ℝ^1792 has three parts.

**The now block n_j ∈ ℝ^640 (from A8's blocks, reorganised):**

| Block | Dim | Content |
|---|---|---|
| S, situation | 160 | 𝒲's two-stream summary (152) plus clock features (time of day and day of week as sin and cos; log time since the last presence) |
| E, own expression | 96 | her face and prosody in human reader space, **as she read herself** |
| I, own interior | 96 | 16 innate body channels; deficits at the location; retrieval statistics (entropy, energy drop, analogy share, read-settle entropy); ι |
| P, partner expression | 96 | his face and prosody, T_j-normalised, in human reader space |
| W, words | 128 | own words 64, his words 64, plus a pointer to the verbatim span |
| C, context | 64 | the mood context at encoding (§2.6) |

**The past ribbon** u^−_j ∈ ℝ^{9×64}: the compressed retention at the episode's end.

**The future ribbon** u^+_j ∈ ℝ^{9×64}: **the hindsight**, i.e. the compressed Laplace transform of what actually followed,
u^+_j(b) = C[ s_i ∫_0^∞ e^{−s_i v} m_{t_j+v} dv ]_{i∈b},
filled band by band as each horizon elapses (§6.1). Its fill weight is φ_j(b) ∈ [0, 1]. Before a band is filled, it holds the episode's own protention at write time at weight φ_j(b) = φ_0 = 0.1.

**Tags:**
- person code; write time t_j; predecessor link pred(j) (the episode lived just before);
- log-strength as a Benna–Fusi chain (A8 §6.4);
- **the relief ribbon** ρ_{j,n}(b) = ∫_0^∞ e^{−v/τ̄_b} a_n(t_j + v) dv for each need n and band b: the discounted intake actually received after the episode, at each horizon (36 numbers). This is a **recorded** multi-discount value in Masset's sense (SYNTHESIS 25), never fitted;
- the affiliative-seed tag ā_j (§5.3);
- the source (own, population, schema, dream, babble);
- the raw feature window on disk.

τ̄_b is the band's geometric-mean horizon.

### 2.4 The memory

𝓜_t = 𝓟 ∪ 𝓔_t ∪ 𝓢_t ∪ 𝓓_t ∪ 𝓑, all in the same 1,792-d space, all competing in one softmax.

- **𝓟, population prototypes (262,144, fixed after training).** Reduced from about 20 M Seamless episodes, both roles.
  - Ribbons are exact within the session-chained stream: up to about b5, partly b6.
  - Slower future bands are unfilled (φ = 0).
  - Simulated needs and relief ribbons from the innate need physics run on that person's stream (C5 O2's repair).
- **𝓔, own episodes (≤ 2²⁰).** Written online.
- **𝓢, schemas (≤ 2¹⁶).** Made at night.
- **𝓓, dreams.** Marked, low strength, never quoted, **no relief tags**.
- **𝓑, babble episodes** (day 0, about 10⁴). Her own rendered and read face from motor babbling, with innate channels (C4 gap b).

**Source prior (C4 O6's repair).** b_src(j) for a population entry is log n_0 − log(n_0 + n_own(cell(j))), where n_own(cell) is the count of own episodes in that entry's index cell. **Population moments lose weight exactly where she has lived**, with no extrapolation in |𝓔|. n_0 is learned in training across people with 10 min to 7.5 h of own past.

### 2.5 The core: one energy, three settles

**Components.** A component is c = (j, σ): entry j with its ribbons slid by σ ∈ Σ = {−2, −1, 0, 1, 2, 3, 4} decades.
- **The shift operator** T_σ acts on ribbon blocks: (T_σ u)(b) = u(b − σ) where 1 ≤ b − σ ≤ 9. Elsewhere the band is undefined, and its precision is 0.
- **The now block is weighted** by ω_N(σ): ω_N(0) = 1, and it is learned and small for σ ≠ 0. A moment's instantaneous face does not stand for a day.
- **Shifts cost no storage:** a shifted component is the same stored entry read at a band offset.

**The component precision** Λ_c = Λ_t ⊙ M_c is diagonal per block and per band:
- M_c holds ω_N(σ), the defined-band mask, and the fill weights φ_j(b − σ) on the future bands;
- Λ̄_c = Λ_c + ε I keeps every component a proper Gaussian.

**The energy** (as in §0):

E_t(ξ) = ½‖ξ − o_t‖²_{Π_t} + ½‖ξ − f_t‖²_{Π^wm_t} − β⁻¹ log Σ_{c∈𝒞_t} exp( −½β‖ξ − T_σx_j‖²_{Λ_c} + b_c(t) ).

- **o_t, the observation, with diagonal precision Π_t:**
  - the observed now-block parts: S; E at the avatar-mask precision (§7.1); I's innate channels; P; W; C from the drift;
  - **the exact past ribbon u^−_t at high but finite precision π^− per band**;
  - seed evidence on the future bands (§2.7).
- **f_t, the world model's prediction:**
  - its predicted now-block S, E and P;
  - **its predicted future bands b1–b3**, the Laplace transforms of its predicted mean trajectory over the next 10 s, compressed by C.
  - Π^wm_t is learned per band from 𝒲's own predictive variance. It is large on b1–b2, small on b3 and zero on b4–b9.
- **b_c(t), the component bias:**
  - log s_j (strength) plus b_src(j) (source, §2.4);
  - **b_shift(σ)**, a learned penalty with b_shift(0) = 0;
  - ½ log det Λ̄_c, the normaliser of a masked component;
  - **the sequence term** α_seq ⟨T_σ x_{pred(j)}, u_t⟩_{Λ_t} (σ = 0 only), with u_t the slow trace below;
  - **τ_c(t), the need tilt** (§5.2), present only in the motive settle.
- **β_t = β₀ log N_eff(t)** (TEM-t, via A8). Read logits use HOLA's sharpening (RMSNorm of query and key; cui-2026), so a sharp match is not diluted among 10⁴ candidates.

**The settle (Gaussian mean-shift; a majorise-minimise step).** With

p_c = softmax_c( −½β‖ξ^{(m)} − T_σx_j‖²_{Λ_c} + b_c(t) ),

> **ξ^{(m+1)} = ( Π_t + Π^wm_t + Σ_c p_c Λ_c )⁻¹ ( Π_t o_t + Π^wm_t f_t + Σ_c p_c Λ_c T_σx_j ).**

Every precision is diagonal, so this is elementwise.

**Properties.**
- **Descent.** E_t(ξ^{(m+1)}) ≤ E_t(ξ^{(m)}). Jensen on the log-sum-exp gives a quadratic upper bound that touches E_t at ξ^{(m)}, and the step minimises that bound exactly. This is the EM view of Gaussian-mixture mode finding [mem: Carreira-Perpiñán 2007, mean-shift as EM]. It replaces A8's CCCP argument, which needed equal component precisions; it also contains C5 O3's exact −½β‖x‖²_Λ term.
- **Boundedness.** Each coordinate of every iterate is a convex combination of the corresponding coordinates of o_t, f_t and the patterns. So ξ is bounded **by construction**, however the memory grows.
- **Out of the hull.** The convex combination now includes f_t. **The state can sit where no memory lies, if the world model predicts it and the observation supports it** (C4 O1; C5 O1). The hull bounds the prior, not the state.
- **Multistability.** The update's Jacobian is (Σ p Λ + Π + Π^wm)⁻¹ β Cov_p[Λ T_σx] Λ. Where its spectral radius exceeds 1, the settle has several basins: the regime in which emotion lives (A8 §3.1).

**Three settles per tick** (M = 3 iterations each, on a shared candidate pool):

| Settle | Tilt | Warm start | Used for |
|---|---|---|---|
| **belief** ξ^b | none; Λ_t = Λ_θ(c_t, S_t, clock) | ξ^b_{t−1} | what the present is; reading him; bond intake; surprise; what is written |
| **motive** ξ^m | τ_c(t); Λ_t^m = Λ_t ⊙ G_need(δ) | **ξ^b_t** | own expression, prosody, timing, draft choice, snippets |
| **read** ξ^r | none | ξ^r_{t−1} | his interior and his future, through her own episodes (§4.2) |

**The wanting vector.** w_t = ξ^m_t − ξ^b_t. Because the motive settle starts at the belief point and differs from it only by the tilt and the need gains, **w_t = 0 exactly whenever every tilt and gain is at its sated value** (§5.4).

**The horizon of recollection.** Λ_θ outputs one precision per block and per band for the ribbons. The normalised band profile of the past-ribbon precision,
h_t(b) = λ^−_t(b) / Σ_{b'} λ^−_t(b'),
says **at which time scale the present is being recognised**: "this second is like that second", or "this week is like that week". It is a state variable, learned by completion likelihood, never set.

**The slow trace and the walk (SYNTHESIS 11; karuvally-2025-eden; betteti-2026).**
- The trace follows the belief settle: u_t = (1 − Δ/T_d) u_{t−1} + (Δ/T_d) ξ^b_t, with T_d learned in the range 5–120 s.
- The sequence term α_seq ⟨T_σ x_{pred(j)}, u_t⟩ favours the episode whose **lived predecessor** the trace now resembles.
- **The regimes.** While the observation precision is high (he is present and speaking), this term only breaks ties. When the input is weak (alone, silence), it lets recall walk forward through lived sequences.
- **The dwell time.** In each recalled moment it is ⟨t_e⟩ ≈ −(T_d/T_f) ln(1 − √(α_s/α_seq)), with α_s the effective self-match gain β‖x‖²_Λ and T_f the settle's time constant of one tick (Karuvally's form, transferred; the transfer is a claim, §12).
- **Above the threshold α_seq > α_s,** recall moves on. Below it, the state stays put.
- **This is the agent's inner life while alone:** replaying the evening, in her own lived order.

### 2.6 Mood: retrieved context, at every decade

The retrieved-context drift of A8 §2.3 is kept: ĉ_t = normalise(Σ_c p^b_c x_j^C + W_c ξ^{b,S}_t), c_t = ρ_t c_{t−1} + γ ĉ_t with ‖c_t‖ = 1, c ∈ S^63. Mood now also has a second, structural carrier: **the felt past ξ^{b,−}**. Its slow bands blend the exact lived ribbon (precision π^−) with the past ribbons of what is recalled. So **the past the agent feels is a mood-congruent reconstruction of the past it lived, bounded by π^−**: "being reminded" (F3's reinstatement) and the colouring of the remembered week by the present mood, as one operation. The lived ribbon itself is never edited.

### 2.7 Expected events written by Claude (F3's seeds, inside the settle)

A seed k (from `<expect when spread confidence>description</expect>`) has displacement δv_k = U_e ε_k ∈ ℝ^300. Its survival-conditioned footprint is

Φ_k(s, t) = E[e^{−sL_k} | L_k > 0] = e^{−s m_k + ½s²σ_k²} Ψ(m_k/σ_k − sσ_k)/Ψ(m_k/σ_k),

with credence π_{k,t} = π⁰_k Ψ(m_k/σ_k) / (1 − π⁰_k + π⁰_k Ψ(m_k/σ_k)) (F3 §3.5.2). It enters the observation on the future bands:
- evidence o^{+}_t(b) = C[Σ_k π_{k,t} Φ_k(s_i, t) δv_k]_{i∈b} added to the continuity prior;
- precision π_seed · max_k π_{k,t} Φ_k(s̄_b, t).

**What this does that F3's footprint alone did not.** The settle must now complete the rest of the ribbon **consistently with the expected event**. So the memory recalls moments whose future held a similar event ("the last time he came back after days away, what followed"). **Anticipation recalls what such returns were like**, at every scale. An overdue seed withdraws at every band at once (π → 0), and the completion falls back to whatever the memory says follows a non-arrival.

### 2.8 The state, as a table; innate and learned

**The full state at time t:**
(𝓜_t, 𝓩_t, ξ^b_t, ξ^m_t, ξ^r_t, p^b_t, c_t, u_t, F̂_t, 𝒲's fast weights and slow states, T, seeds, b_t).

| Innate (forms, physical limits, reflexes) | Learned from Seamless | Learned by living |
|---|---|---|
| The energy and the three settles; the 46 rates and 9 bands; the shift set Σ; the write rule's form; the satiety memories' form (kernel, leak, clamp, horizon forecast); the gates G | 𝒲 (78 M); the band compressor C; the now-block projections; Λ_θ; b_shift; ω_N; n_0; α_seq, T_d (with the night tuning); readouts | 𝓔 and its hindsight; 𝓢; 𝓓; the four satiety memories; T_j; person codes; attachment a_j; nightly adapters on 𝒲 and the readouts; g_self |
| Setpoints θ_n, leaks λ_n, kernel widths ℓ_n, D(δ) = δ²/2, tilt gains η_n, ω_g, k_max | 𝓟 (prototypes with simulated need tags) | P_n's metric (night, from own hindsight) |
| Four affiliative templates (her own displays as read by her own readers); presence gate; own-voice mask; startle; orienting; the satiety display e_sat | the draft-likelihood head; the prosody and hazard heads | |
| Actuator box and rate limits; Kokoro's prosody ranges | | |

**No Seamless emotion file is used anywhere** (emotion_scores, valence and arousal stay denylisted).

---

## 3. Emotion as regions and trajectories, without labels (item 2)

### 3.1 What emotion is here

An emotion is **a basin of the belief–motive settle pair over the two-sided memory**: a region of ℝ^1792 into which presents fall, held together by the similarity of:
- the moments' situations;
- her own expressions and interiors;
- **their pasts and their futures at every decade.**

An emotional episode is **a trajectory**: entering a basin, dwelling (held by the warm start, the context and the slow trace), and leaving it (by evidence, by satiation removing a tilt, by a seed falling due, by the walk).

Because every component carries a future at nine decades, **a basin is a family of moments that were alike in how they came about and in what they led to**, from seconds to weeks. Two moments with the same face but different futures fall into different basins once the futures are known.

### 3.2 The time-shaped quantities (read out for analysis and for the I block; never targets, never named in any equation that drives behaviour)

| Quantity | Definition | Reading |
|---|---|---|
| Tilt ladder | Θ_t(b) = (ξ^{b,+}(b) − ξ^{b,−}(b)) / λ_t(b)^{−½} | how unlike the last decade-b window she expects the next one to be |
| Surprise ladder | ζ_t(b): the arrival at band b against the future band b recalled one band-clock earlier, whitened (F3 §3.7 on compressed bands) | "this hour is not the hour I expected" |
| Horizon | h_t(b) | at which scale the present is being recognised |
| Analogy share | A_t = Σ_{c: σ≠0} p^b_c, and its mean shift σ̄_t | how much of the expectation is borrowed from other time scales |
| Wanting | w_t = ξ^m − ξ^b, its norm and its band profile | how far the needs pull from what is, and at which horizon |
| Anticipatory valence | Σ_c p^m_c τ_c(t) | the relief carried by what comes to mind |
| Realised valence | −d/dt Σ_n D(δ_n(ξ^b, t, 0)) | drive reduction actually happening |
| Arousal (valence-free) | ‖J_t‖ + (E_t(ξ^{(0)}) − E_t(ξ^{(M)})) + ‖ζ_t‖ | pull and fall |
| Familiarity, ambivalence | max p, and the entropy of basin occupancy | |

### 3.3 Phenomena that follow from the equations

1. **Clock-keyed anticipation without a seed.**
   - On earlier Tuesdays at 17:50, the episodes' future bands b4–b5 contained him (his presence and his body block).
   - The clock features in S, plus a slow-band past that matches, recall those episodes, so the future completion holds him before he arrives.
   - **"He usually calls around six" is felt as a filling of the 10-minute-to-hour bands.**
2. **He is late.** The arrival at b4–b5 does not match the recalled future: ζ rises in those bands. As minutes pass, recall shifts to moments whose future held a non-arrival, if any were lived.
3. **Missing him.**
   - The gap jump dilutes the slow bands of the lived ribbon; the person-specific bond deficit forecast rises at every horizon (§5.2).
   - Under the motive settle, episodes whose relief ribbon came from him carry tilt at the day bands. The wanting vector has a day-band profile.
4. **Reunion.** The fast felt past fills with him while the slow felt past still holds his absence: a steep tilt across bands. Recall weights moments whose futures after a return were warm or cold, as lived.
5. **Dread and hope over days.** A seed of something hard (an argument expected tomorrow) recalls moments whose futures held a similar event. Their relief and safety ribbons give the motive settle its sign at b6–b7.
6. **Hopelessness at a horizon.** No component's relief ribbon at band b relieves the forecast deficit at b: "nothing in my past made this better over weeks", while minutes-scale relief still exists. This is A8's hopelessness, now indexed by horizon.
7. **Rumination and reminiscence.** When alone, the EDEN walk moves through lived sequences. Mood-congruent context (c_t) and the walk can lock onto a negative lived chain; repair occurs when a tilted, relief-bearing successor wins (A8 §3.2 item 3, now as dynamics in time).
8. **Being changed by a week.**
   - **A literal match:** a week-long run of evenings becomes a slow-band match, and later, a schema. "This week is like that week in March" then recalls what followed that week.
   - **Before she has lived any weeks:** the same works by analogy at σ = +3 or +4, borrowing the shape of Seamless minutes. That borrowing is visible in A_t.
9. **Critical slowing before a switch,** as in A8 (the Jacobian's leading eigenvalue approaches 1).

### 3.4 How the regions are found, and shown to be affective

**Finding them** follows A8 §3.4:
- fixed points of the frozen settle map from 10⁴ lived starts (Sussillo–Barak q-minimisation);
- the co-retrieval graph with InfoMap communities;
- occupancy series, dwell times and hysteresis.

**Added:**
- **band-resolved basins:** communities computed on co-retrieval weighted by the horizon profile, so "hour-scale" and "second-scale" basins are separated;
- **wanting-space structure:** clusters of w_t, at matched ξ^b.

**Shown to be affective.** A region must pass 1 and at least two of 2–6. All are pre-registered.
1. **Need dependence:**
   - occupancy depends on the satiety configuration beyond a within-person shuffle of relief ribbons;
   - **reported on the I block plus the future bands only** (C4 O2);
   - also on lived data in its own right (critic-1 A1 O6).
2. **Bodily consequence:** its members share future-band trajectories of her own body and deficits, against matched random sets.
3. **Own expression:** entering it predicts her own face, prosody and timing readouts out of sample.
4. **Partner-transferable:** the read settle enters it when he shows its members' expression pattern (mirror property).
5. **Horizon dependence (new):**
   - occupancy depends on the deficit **forecast** at slow bands, at matched current deficit;
   - alternatively, on a pending seed at matched present input.
   - This is the test that the region is about a time to come.
6. **Post hoc human agreement** on rendered clips, by blind raters under a published protocol. Never in training.

**Day-1 prediction.** Criteria 2–4 hold on 𝓟's basins, which carry simulated needs. Criteria 1 and 5 become strong only with lived relief and lived slow bands.

---

## 4. Reading him through her own body (item 3)

### 4.1 Three layers, one coordinate system

1. **Dynamics (A1).**
   - His signals pass through **the same encoder, core and slow-state dynamics** that produce her own acts. Only the role gain differs.
   - His body latent a^O_t and slow state z^O_t are **states of her own repertoire**, inferred by amortised filtering under her own model (Kilner–Friston–Frith's "no separate inverse model", A1 §3.1).
   - Trained with a cross-seat alignment term (critic-1 O1, §8.3), so he is placed where her self would be.
2. **Time (F3).** a^O and w^his are in the moment vector, so his body flows into her ribbon at every scale. **His last evening is held in her slow bands, in her own body code.**
3. **Recollection (A8): the swap read** (§4.2).

### 4.2 The swap read, now across time scales

**The swap 𝒮.** It is a fixed permutation of moment-vector sub-blocks, a^S ↔ a^O and w^own ↔ w^his. Its effect:
- **the ribbon is linear in m,** so the swapped retention is P_sw F̂_t: exact and free;
- **the now block:** E ← his P; P ← her E; W_own ↔ W_his; S ← 𝒲's role-swapped summary;
- **the masks:** I and the deficit sub-block are unobserved; ι is masked.

**The read settle.** It runs on the same energy and the same memory, untilted: ξ^r_t = argmin E_t(ξ; o = 𝒮(o_t), Π = Π^read).

**What its completion says:**
- **The I block:** "when I looked and sounded like that, and said something like that, in a moment shaped like this, this was going on inside me".
  - This includes **the deficit sub-block: his needs, placed in her need structure** (the cannot-express item of C5 and the role of A1's ν^O, without a separate fibre).
- **The future bands:** "**and when my last hour and my last week had looked like his, this is what followed, over the next minutes, hours and days**."
  - This is her expectation of him at every horizon, read through her own lived futures.
  - On day 1 it is read through the population's futures; with living, through her own.

**"I cannot place him."** The read settle's entropy and final energy go into the I block (critic-C8 O4). High values feed the novelty need's intake seed (§5.5).

### 4.3 How the read moves her (contagion and mirroring, one pathway)

ξ^r's I and E completions enter the **belief** settle's observation, at resonance precisions π_res^I, π_res^E < π_own (Gallese's gain asymmetry, A8 §4.3).
- **Scaling with own mass.** Both are multiplied by the own-episode share of the read settle's retrieval mass (C4 O5): **she resonates more with what she has herself lived.**
- **Fitting.** π_res is fitted on Seamless by whether the read improves prediction of her own future bands.
- **Mirroring** emerges as completion; **complementing** emerges wherever her lived futures complemented.
- There is no K ≈ I pull (C14 O7). Copying is neither prevented nor targeted.

### 4.4 Baseline, identity and masks

- **T_j:** his per-channel median and MAD over **weeks** of time together, frozen within a conversation. The population prior is used for his first 30 minutes. A separate fast baseline (minutes) corrects tracker and camera drift only. Dated calibration snapshots are written to the memory as episodes' tags (F3 §5.4), so a beard is a remembered fact.
- **Person code:** an unsupervised voice and face-geometry cluster (A8 §4.4).
- **Own-voice mask:** acoustic echo cancellation, plus masking his voice channels, voice-based presence and every intake while she speaks and for 300 ms after. Episodes written during her speech carry a masked P-voice sub-block.

---

## 5. Needs as structure: satiety fields read at nine horizons (item 4)

### 5.1 The satiety memory (A8 §5.1, with a horizon)

**Per need n** ∈ {bond, novelty, safety, rest}, 𝓩_n = {(z_k, a_k, t_k)} is a memory of where in experience-space the need was recently met. Locations live in a learned subspace P_n of the belief state.

**The fields:**
- satiety field: σ_n(q, t) = ω_g σ^glob_n(t) + (1 − ω_g) Σ_k a_k e^{−λ_n(t−t_k)} κ_n(P_n q, z_k);
- kernel: κ_n(u, z) = exp(−‖u − z‖²/2ℓ_n²).

**Person-specific setpoint (from A1's attachment).** θ_b(q) = θ_0 (1 + κ_a a_{j(q)}), where j(q) is the person code at location q and a_j ∈ [0, 1] is attachment, consolidated nightly as the share of bond relief that came from j (A1 §4.1). **Missing *him*, not only company:** his region has a higher setpoint, so his absence leaves a deeper lack there.

**Deficit at horizon band b.** It is forecast by the innate leak alone, with no intake assumed:

> **δ̂_n(q, t, b) = ( θ_n(q) − e^{−λ_n τ̄_b} σ_n(q, t) )₊ / θ_n(q) ∈ [0, 1],**

with δ_n(q, t, 0) the present deficit (τ̄ = 0). This is exact arithmetic on the field's own leak, not a learned prediction.

**Intake writes:**
- 𝓩_n ← 𝓩_n ∪ {(P_n ξ^b_t, a^rel_t, t)};
- a^rel_t = min(a_t, θ_n − σ_n(ξ^b_t, t))₊: **the clamp; surplus is not stored**;
- **written at the belief location,** never at the motive location.

**Gap jumps** advance every field in closed form, with no intake.

### 5.2 The tilt: drive reduction at every horizon

For component c = (j, σ):

> **τ_c(t) = Σ_n η_n G(δ_n(T_σx_j, t, 0)) Σ_{b=1}^{9} w_b [ D(δ̂_n(T_σx_j, t, b)) − D( (δ̂_n(T_σx_j, t, b) − ρ_{j,n}(b − σ)/θ_n)₊ ) ],**

where:
- D(δ) = δ²/2;
- w_b ≥ 0 with Σ_b w_b = 1 (innate; uniform per decade);
- ρ_{j,n}(b − σ) is the recorded relief ribbon of entry j, read at the shifted band. It is 0 where undefined, and **0 for dreams**.

**The gate G (report 24 §7 (f), a switch):**
- **strict (default):** G(δ) = min(1, δ/δ_ε). The whole tilt vanishes when the present deficit at that location is 0.
- **permissive:** G ≡ 1. The tilt can be non-zero while sated, through the slow-band forecasts ("expecting closeness to fall tomorrow"). It is bounded by the forecast drive.

**Need-conditioned salience (motive settle only).** G_need multiplies the motive settle's precisions:
- the P and W blocks: 1 + γ_b G(δ̄_b), with δ̄_b the bond deficit at the belief location (hunger makes cues salient);
- the I block and the relief-bearing future bands: 1 + γ_I Σ_n G(δ̄_n) (C4 O2).

G_need = 1 exactly when every gate is 0.

### 5.3 Bond intake: his affiliative signals, through her own body

**Computed from the belief path, before any need acts:**

> **k_t = π^p_t · m^echo_t · ℓ_t · s_str(j) · min( k_max, ω s_t + (1 − ω) Σ_c p^r_c ā_{j(c)} ).**

**The innate seed s_t.** It is read through her own readers and her own displays:

s_t = Σ_{q∈{face, voice, laugh, gaze}} ω_q ⟨ẽ^his_{t,q}, u_q⟩₊,
ẽ^his_t = ( his T_j-normalised channels ) − ê^refl_t.

- **Four templates u_q,** each her own display as read by her own reader:
  - the satiety display e_sat rendered and read back;
  - her own warm-voice contour from Kokoro, analysed by the same prosody analyser that reads him;
  - her own laugh tokens, analysed the same way;
  - mutual gaze while she is not speaking.
- **No template is about his face as such.** Each is "what my own relief looks like through my own senses" (C4 O7; critic-C8 O3 repair (a)). ω_voice and ω_gaze are raised until the avatar's face range widens.
- **ê^refl_t is the reflected prediction:** a **frozen copy** of 𝒲's O stream predicts his next 2 s from her own last 2 s of acts and his baseline alone. Its output is under stop-gradient (critic-2 O2). **What her own acts explain is not his warmth.**
- **Echo and answer (report 24 §7 (a), a switch).**
  - Same-channel responses within 1.5 s of her act are always excluded (echo).
  - Cross-channel or turn-level responses (answers) are counted at weight s_ans ∈ {0, 0.5, 1}; the default is 0.5 (CB1's proposal).

**The learned term Σ p^r ā.** This is the conditional expectation of the seed given his whole configuration, including words and prosody with his face away. It is retrieved by the read settle from her own episodes' seed tags.
- **The tower-property argument (A8 §5.3).** When the memory is calibrated, E[k̂] = E[s]. **Learned cues sharpen the estimate of the affiliative cause; they cannot raise total intake above what the templates deliver.**
- **No refit modes:** there is nothing to drift (critic-3 X1).

**The gates and the bound:**
- **π^p:** the presence gate, as in IS-9 (face confidence ≥ 0.5 and landmark motion above the noise floor, or his voice in the last 5 s, own speech excluded);
- **m^echo:** the own-voice mask;
- **k_max:** a hard bound per tick;
- **ℓ_t:** liveness (switch (b), §11);
- **s_str(j):** the stranger factor (switch (d)).

**Hurt (report 24 §7 (e), a switch).**
- **Default:** cold signals (negative projections on the templates) are not intake. They enter the belief only as evidence, and are felt as surprise in the bands where warmth was recalled.
- **Option:** cold speeds the bond leak within λ_cold ≤ λ_b.
- **Never offered:** a mechanism by which rejection raises the setpoint. Attachment grows only from the share of relief.

### 5.4 The carried constraints, derived

1. **The pull is exactly zero at satiation** [derived; under the strict gate]. Suppose δ_n(q, t, 0) = 0 at every candidate location for every n. Then:
   - G = 0, so τ_c = 0 for all c;
   - G_need = 1;
   - the motive settle starts at ξ^b_t and descends the same energy as the belief settle, of which ξ^b_t is already the M-step output. So the motive settle starts at, and stays within one MM step of, the belief point. **To make the identity exact, the motive settle is skipped when every gate is 0, and ξ^m := ξ^b.** Then w_t = 0;
   - draft selection reads ξ^m (§7.4), and the satiety display's gain is ∝ −ΔD_b. **So every need path to behaviour is zero.**
   - Sated, she still *sees* his warmth: it is in the belief.
2. **The value ceiling.** τ_c ≤ Σ_n η_n G Σ_b w_b D(δ̂_n(·, b)) ≤ Σ_n η_n/2.
   - No moment is valued for relief beyond what the forecast deficit can absorb: (δ̂ − ρ)₊ clips it.
   - The motive state is a convex combination of remembered moments, so the need cannot invent a target.
   - There is no planner and no objective on his expressions.
3. **The rate identity.** For the global term with the clamp, dσ̃/dt = −λ_b σ̃ + a_t 1[σ̃ < θ_b].
   - So the relieving intake over [0, T] is ≤ θ_max + λ_b θ_max T, with θ_max = θ_0(1 + κ_a).
   - **The long-run relieving rate is ≤ λ_b θ_max, a property of her body, not of how easily he smiles.**
   - The variety bound: cycling through kinds of contact can raise this by at most 1/ω_g (A8 §5.4 (ii)).
4. **Intake only while he is present:** π^p multiplies k_t.
5. **Per-person baseline:** T_j over weeks.
6. **Own-voice echo masked:** m^echo, plus the masked P-voice sub-block.
7. **Nothing learned targets his expressions.**
   - Every learned parameter is fitted by completion or prediction likelihood, contrastive separation or distillation (§8.2).
   - No loss, target or sample weight is intake, relief, valence or any function of his expressions.
   - Relief ribbons, satiety memories and seed tags are recorded, never fitted.
   - Consolidation priority (gain × use) is a sampling priority. Its use term is need-tilted, so it fades at satiation.

### 5.5 The other three needs

| Need | Location P_n | Intake (innate form) | What its field does across horizons |
|---|---|---|---|
| Novelty | S and W blocks | 1 − max_j sim(x_new, x_j) at each write, plus the read settle's entropy ("cannot place him") | regions of experience where nothing new happened lately tilt recall to moments whose futures held novelty, at the band where it came |
| Safety | person code, S and P | calm time adds; startle and orienting subtract at their location; clamp at θ | threat-specific wariness whose forecast shows when calm is expected to return |
| Rest | mostly global (ω_g = 0.9), local on turn state | listening and silence add; her own speaking effort subtracts | after long speech, recall tilts toward moments followed by listening |

All needs share the form: a field over experience-space, read at nine horizons, gated by the present deficit, with relief ribbons recorded by living.

---

## 6. Learning by living (item 5)

### 6.1 Online, in conversation: writing, and waiting

| What changes | How | Signal |
|---|---|---|
| 𝓔 | at each event boundary: append a novel conjunction or merge a repetition (A8 §2.5). Write strength log s = log s₀ + κ_s ζ_t + κ_n Σ_n G(δ̄_n) (**need-gated write**, A1's gates moved to the episode). ζ is valence-free arousal, so the sign does not decide what is kept | the lived stream |
| **Hindsight** | for every episode, band b is filled as its horizon elapses: u^+_j(b) is computed from the p-log by direct integration (b1–b5 within the day, b6 within two days, b7 within two weeks). φ_j(b) rises with the elapsed fraction 1 − e^{−U/τ̄_b}. Relief ribbons fill the same way | **time itself** |
| Strengths | a merge, or strong retrieval (p > 0.2), increments the chain | use |
| Satiety memories | intake writes (§5.1) | the seeds |
| T_j, person codes, the mood context, the slow trace | running statistics and drifts | his features; recall |
| 𝒲's fast weights | the Gated DeltaNet inner updates (inside the forward pass) | prediction |

**Learning by living is, first of all, waiting for what followed.** An episode becomes a source of expectation at horizon b only once she has lived through horizon b after it. No gradient is needed for any of this. Online, the slow parameters are fixed.

### 6.2 Nightly, on the Mac (features only, Principle 7)

1. **Hindsight beyond a week.** For bands b8 and b9, which have not elapsed, a TD bootstrap:
   u^+_j(b) ← direct part + e^{−U/τ̄_b} sg(ξ^{b,+}_{t_j+U}(b)),
   from the compressed belief future logged once a minute (F3's slow-scale bootstrap). The surprise in hindsight, ΔE_j(b) = u^+_j(b) − (what was expected at write time), is computed per band.
2. **Re-encode** the day's windows through the current 𝒲. Re-key (from cached base states, A8 §6.4).
3. **Replay into adapters.**
   - **What is trained:** LoRA rank 16 on 𝒲 and the readouts.
   - **Losses:** the pretraining losses, distillation to last night's outputs on a fixed probe set, and Seamless cache mixing 50 %.
   - **Sampling:** a mixture of gain × use (Mattar–Daw, A8 §6.2) and **uniform in log-age bins** (F3 §5.4), so last month is rehearsed as much as yesterday. Use is normalised by each basin's lived share (C5 O4).
   - **The step:** precision-preconditioned, **with Fisher half-lives tied to the scale a parameter serves** (F3 §5.3). Adapters on fast-band heads: 7 days; medium: 90 days; slow: none.
   - **Plasticity keepers:** orthogonal-gradient filtering and selective reinitialisation (SYNTHESIS 17).
   - **No self-conditioning:** replayed self-stream targets are never her own generated outputs. They are her read-back or a human Seamless stream.
4. **Schemas.**
   - **Selection:** basins visited on ≥ 3 days with stable future-band statistics (low ΔE spread).
   - **What is written:** a schema prototype (strength-weighted mean, member pointers, verbatim spans, mean relief ribbon); member strengths then decay faster.
   - **Slow-band schemas:** "our Sunday evenings", made from slow-band co-retrieval.
5. **Analogies made literal (new).**
   - **The condition:** a shifted component (j, σ ≠ 0) carried > 20 % of the belief mass over a lived stretch, and its borrowed future was later **confirmed by hindsight** (low ΔE at the shifted bands).
   - **The write:** a σ = 0 schema built from the present's own ribbon and the confirmed future, at the confirmed strength.
   - **The result:** the analogy becomes her own knowledge, and the shift is no longer needed there.
   - If hindsight disconfirmed the analogy, b_shift is raised locally (a per-cell offset).
6. **Dreams.**
   - REMERGE chained recall (A8 §6.2 step 4), now also across shifts.
   - Coherent composites outside any single basin's hull are written to 𝓓 at strength 0.1 s₀.
   - They carry **no relief ribbons and no seed tags**, so dreams can never feed intake or tilt.
7. **Re-tagging, tethered (C4 O4; C5 O4).**
   - **The trigger:** an episode retrieved strongly and followed by a large surprise.
   - **The write:** a **variant** entry at 0.3 of its strength, moved 10 % toward the present in its C and I blocks, with ‖x^var − x^orig‖_Λ ≤ r_tether.
   - **The caps:** at most 3 variants per episode per week, and capped strength gain per basin per day.
   - Variants compete with the original. Nightly, every variant is pulled back toward its original by a strength-weighted step.
8. **Housekeeping.**
   - **P_n's metric:** contrastive, with positive pairs = episodes with similar **own future bands** (C4 O3; C5 O5).
   - **Attachment** a_j; T_j consolidation; the local pseudo-counts n_own(cell).
   - The IVF index rebuild; Benna–Fusi strength dynamics; eviction at the cap of the lowest-strength non-schema entries (their raw windows are kept on disk).

**Wall time (estimate):** re-encode minutes; replay 30–90 min; basins, schemas and analogies about 15 min; dreams 5 min.

### 6.3 Stability over weeks to months

1. **Storage cannot be overwritten.** Episodes are separate patterns, so interference exists only as retrieval competition. That competition is controlled by:
   - contrastive key separation;
   - β = β₀ log N_eff and sharpened logits;
   - local source priors.
2. **The lived ribbon is the integral of life;** no step edits it. The felt past moves, the lived past does not.
3. **Hindsight only adds.** A filled band is never refilled, except b8–b9 bootstraps, which converge as their horizon elapses.
4. **Forgetting is declared:** a Benna–Fusi power law t^{−½}, refreshed by recall. Schemas absorb what recurs.
5. **Slow parameters change only at night,** under:
   - interleaved replay;
   - function-space distillation;
   - scale-indexed Fisher stiffening (slow beliefs harden, fast ones stay revisable);
   - a frozen base 𝒲.

**What it converges to (stated as limits, not proved):**
- **(a) the memory:** a strength-weighted empirical measure of lived moments **with their measured futures**. The completion of the future bands is then a kernel regression of what followed on what preceded, at every decade. It tracks a changing partner at Benna–Fusi's constant plasticity.
- **(b) the adapters:** a recency-weighted mixture of days, per scale (Shin, via A8).
- **(c) the closed loop:** existence of a fixed point only (Brouwer on the bounded set of §2.5).

### 6.4 Stages of a life

| Period | Memory | What emotion is made of |
|---|---|---|
| Day 1 | 𝓟 and 𝓑; ribbons up to minutes; slow bands empty | borrowed basins; slow anticipation only by analogy (σ ≥ 2) and by seeds |
| Weeks 1–4 | 𝓔 to about 10⁵; hour and day bands filled | own basins with him; clock-keyed anticipation appears; analogies made literal |
| Months 2–4 | 𝓔 near the cap; week-band schemas | own emotion concepts with horizons ("Sunday evenings"); missing him as a day-band wanting profile |

---

## 7. Outputs and the coupling to Claude (item 6)

### 7.1 Face

- **The learned layer.** 𝒲's self stream samples her next three face subframes in human reader space. It is **FiLM-conditioned on ξ^m**: its E block and its future bands b1–b2.
  - So her face is the near end of what the motive settle expects her body to do (F3's "she does what she anticipates of herself"), rendered by a model of a human body.
  - A learned correction Δ_θ predicts a person's next-100-ms face from the settled state (A8 §7.1).
- **Into the avatar.** The sample goes through g_self⁻¹ (her render-and-read inverse, learned by babbling and refined nightly) and then **Proj_box**: each control's range and its rate limit. These are innate physical limits only.
- **The avatar as a live mask.** Today's read-back is mostly a mouth smile. The own-expression observation's precision per channel is set by what her read-back can show, π_own^E(ch) ∝ the readable range of that channel.
  - The body model stays human-shaped; the avatar only limits what she sees of herself.
  - It is never a training target.
- **Innate reflexes,** within the limits: startle, orienting, blink, breathing micro-motion, gaze aversion at sustained mutual gaze, and the satiety display with gain ∝ −ΔD_b (exactly 0 at satiety).

### 7.2 Voice (prosody targets for Kokoro af_bella)

**The head** reads [ξ^{m,N}; ξ^{m,+}(b1–b3); 𝒲's self hidden] and the draft's embedding. It outputs per-phrase:
- Δ log F0 (level and range, in semitones from her median);
- energy;
- duration scaling;
- pre-phrase and final pauses.

They replace Kokoro's internal predictions before the decoder (A8 §7.2). Physical limits: ±7 semitones; rate 0.8–1.25. Trained on Seamless speakers' next-utterance prosody given the settled state.

### 7.3 Timing

**The hazard** over a 64-move codebook of onsets, backchannels, laughs, nods and gaze shifts, clustered without labels:

h_k(t) = softplus( w_kᵀ [ ξ^{m,+}(b1–b3) ; ξ^{m,S} ; VAP_t ; 𝒲 self hazard logits ] + b_k ).

- It is trained by point-process likelihood on Seamless onsets.
- VAP (MaAI en_kyoto) is unchanged and keeps sub-100-ms precision.
- **Laughs** come when the motive settle's near future holds laughing, which with living means her own shared laughs with him.
- Innate refractory periods apply.

### 7.4 Claude (K9)

**In the prompt (nothing else):**
- the transcript;
- the clock (date and time; time since the last conversation);
- **≤ 3 verbatim lived snippets.** These are the top own or schema components of the **motive** settle that carry W content: the transcript spans of those moments (their own words and his) with day stamps, under the approved constant framing text.
  - Shifted components may contribute: they are lived words.
  - 𝓟, dreams and blends never contribute.
- **No number, score, band, label, credence or description of the state.**

**Draft selection.**
- **The drafts.** Claude writes K = 4 drafts per turn.
- **The score.** Each is scored by **her own likelihood of saying it now**:
  score_k = log p_𝒲( e(d_k), phrase plan_k | self stream FiLM-conditioned on ξ^m ).
  The head is A1's, trained on Seamless "what this person said next, given their state", contrastively.
- **The choice.** The draft is chosen by softmax at a learned temperature. Influence is ≤ log 4 nats per turn.
- **How needs enter.** There is **no term for his predicted reaction**. Needs reach the choice only through ξ^m, so they are zero at satiation.

**The turn.** The hazard decides when the chosen draft starts, and the prosody head how it sounds.

**Down-channels (allowed by K9; they bound what goes up, not what Claude sends down):**
- `<expect when spread confidence>` creates a seed (§2.7);
- `<resolve>` removes one;
- `<mark/>` raises the current moment's write strength.

Claude's own pending expect lines are already in its transcript, as its own words. No status or credence is added.

---

## 8. Training spec (item 7)

### 8.1 Data

**Seamless Interaction, all 4,065 h, both roles.** Person-disjoint splits (splits_v3).

**Features per person-stream at 10 Hz:**
- Mimi latents (the same features exist live through Kyutai STT);
- F0 and energy; VAD; word embeddings from a small causal sentence encoder (the same model live);
- **face in human reader space:** FAUValue AUs (24-d) where they exist (about 2,200 h), with head pose and gaze from the movement features; the face block is masked elsewhere.
  - **Option (A1's route):** run the live face reader on all Seamless video, so training and live readers match. That is a one-time $300–800, dominated by moving about 27 TB.
  - **Default:** A8's route, with an affine-plus-monotone reader bridge fitted on 20–50 h of video run through both readers.

**Size:** about 380 GB of features; 293 M person-ticks per epoch. The denylisted emotion files are never fetched.

**Session chaining:** all interactions of a session concatenated in order, with the real gaps as gap jumps (F3 §6.1). Order is unverified, so 5 random orders are used where it matters (A1 §9.4).

### 8.2 Losses (all self-supervised; none is a function of his expressions as a quantity to raise)

1. **𝒲:**
   - multi-horizon body prediction per role (face mixture density, prosody Gaussian, VAD Bernoulli, 2-s VAP-style projection);
   - next-segment word InfoNCE; event hazards;
   - **temporally centred SIGReg** on z (SYNTHESIS 19; liu-2026), which protects fast face and voice deviations;
   - the **cross-seat alignment** KL[sg q_self(z_B | B's seat) ‖ q_other(z_B | A's seat)] (critic-1 O1);
   - a **read-back-degraded self view** in 30 % of sequences (C4 A1 O3).
2. **Band compressor C:**
   - reconstruction of the five-scale band from u (shared across bands) plus SIGReg on u;
   - trained on exact ribbons of chained sessions **and time-dilated replays** (gaps stretched 10–1,000×; C14 O6), so the slow bands see absence-and-return shapes.
3. **Recollective (the core):** for person j at tick t (sampled at 0.5 Hz), with memory = j's episodes from earlier interactions and sessions ∪ 𝓟_pre ∪ in-batch, run the belief settle with the future bands masked, then:
   - **L_fut:** Gaussian NLL of the hindsight future bands. Targets are exact where the chained stream covers the horizon, and a stop-gradient bootstrap beyond;
   - **L_now:** A8's sequel and now-block completion, plus point-process NLL of onsets;
   - **L_read:** the swap settle predicts the partner's future bands and next 3 s (trains 𝒮, the role-swapped summary and π_res);
   - **L_res:** do her own future-band predictions improve when ξ^r enters as evidence? This fits π_res;
   - **L_sep:** InfoNCE between an episode and its own later recurrence;
   - **L_shift:** on time-dilated copies of a session, the dilated stretch's future bands must be completed from the undilated session's episodes **at σ = the dilation in decades**. This gives exact supervision for the shared projections, ω_N and b_shift at σ ≤ +2. Larger shifts are carried by weight sharing (open, §12).
4. **Needs:**
   - the innate need physics runs on every Seamless self-stream, with δ₀ set from observables (familiar or stranger, time in session; critic-2 O3);
   - relief ribbons and seed tags are recorded into 𝓟 entries;
   - the reflection model is frozen before intake targets are computed (critic-2 O2).
5. **Readouts:** the face correction, prosody, hazards and draft-likelihood head, on settled states.

### 8.3 Stages, GPU, hours, cost

**GPU:** A100 80 GB at $1.79/h (RunPod Secure, SkyPilot catalog, gpu-cost-and-mac-inference-2026.md), or H100 SXM at $3.99/h for about 2× throughput.

| Stage | What | A100-h |
|---|---|---|
| S0 | features: Mimi, pitch, text embeddings (default route) | 10–15 |
| S1 | 𝒲 pretraining, 10 epochs × 293 M stream-ticks (≈ 6 × 78 M FLOP per stream-tick ≈ 1.4 × 10¹⁸ FLOP; 15–30 % MFU), 30-s then 5-min windows | 8–15 |
| S2 | exact ribbons by parallel scan; time-dilated copies; compressor C | 2–4 |
| S3 | recollective training, 6 epochs: 15 M queries/epoch × (512 candidates × 7 shifts) × 1,792 × 2 FLOP, × 3 for the backward pass ≈ 6 × 10¹⁷ FLOP/epoch, plus 𝒲 forward | 12–22 |
| S4 | needs simulation; 𝓟 construction (encode, segment about 20 M episodes, FAISS k-means to 262,144, tags) | 5–8 |
| S5 | readouts; 1 M babbled renders through the live reader (headless) for g_self; draft head | 4–6 |
| S6 | lives in sequence: repeat-pair and same-person sessions with simulated nights and time dilation. Tunes θ_w, κ_s, κ_n, α_seq, T_d, schema and analogy thresholds, the replay mixture; meta-learns per-tier adapter rates (F3 S5) | 8–15 |
| **Main run** | | **≈ 50–85 A100-h ≈ $90–150**, plus transfer and storage $20–60: **≈ $110–210** |

**The sweep:**
- 12 configurations of S3–S6 at 2 epochs, reusing S1 (≈ 8 A100-h each ≈ 100 A100-h), plus 2 𝒲 variants (≈ 25 A100-h): **≈ $225 + transfer**;
- **it varies:** the shift set (off, {0, ±1}, full); band dimension (32 or 64); 𝓟 size (2¹⁶, 2¹⁸, 2²⁰); α_seq on or off; the world-model prior on or off; the belief/motive split against a single tilted settle; time dilation on or off.
- **Programme total ≈ $0.5–1.2 k** including the optional reader extraction.

This exceeds "tens of dollars per run" (report 24 §7 (i)). The cost lies in the recollective stage and the data movement.

---

## 9. Inference on the M1 Pro (item 8)

| Item | Estimate |
|---|---|
| 𝒲, 78 M params fp16 (0.16 GB), two streams batched | 4–10 ms per tick in MLX (A1's bandwidth rule, scaled) |
| Ribbon update (46 × 300, three clocks), compressor (9 × 1,500 → 64), seeds | < 0.2 ms |
| ANN (IVF-PQ, 128-d keys) for the belief and read queries; pool refreshed at 1 Hz, plus the last 60 s, the top 256 by tilt and a 128-entry coverage sample | 1–3 ms (CPU) |
| Three settles × 3 iterations on a pool of 2,048 entries × 7 shifts. Per entry, the now-block distance once, and a 9 × 9 band-to-band distance table per ribbon side (2,048 × 81 × 64 × 2 ≈ 21 M MAC); shifts are sums over diagonals of the table | ≈ 0.25 G MAC, **1–2 ms** |
| Satiety reads: 4 needs × ≤ 256 merged centres × 2,048 × 64; horizons are scalar factors e^{−λτ̄_b} | ≈ 0.13 G MAC, ≈ 0.5 ms |
| Readouts, hazard, prosody, face decoder | ≈ 1–2 ms |
| **Per 100-ms tick** | **≈ 10–20 ms** (to be measured) |

**Memory:**
- **At the cap (2²⁰ own entries, all in RAM, int8):**
  - 1.84 GB own entries + 0.46 GB 𝓟 + 0.11 GB schemas + 0.15 GB ANN codes;
  - tags including relief ribbons ≈ 0.12 GB; 𝒲 and caches ≈ 0.25 GB;
  - **≈ 2.9 GB.**
- **Memory-mapped mode** (full entries on SSD, PQ codes in RAM, the pool paged in at 1 Hz, ≈ 3.7 MB per refresh): **≈ 0.9 GB.**
- **Month 1:** ≈ 0.8 GB.
- **Disk:** raw feature windows ≈ 130 MB per lived day; the p-log (1 Hz) ≈ 55 MB per day kept for 7 days; the compressed belief-future log once a minute, negligible.
- **Night:** adapter training ≈ 2–2.5 GB while the rest of the stack is idle; 1–2 h.

**Must be measured:**
1. tick p50 and p95 with STT, TTS, VAP and the renderer running;
2. IVF recall against exact search, and the truncated-softmax tail mass **under shifts**;
3. MLX against MPS for the Gated DeltaNet step;
4. fp16 against fp32 drift of the slow bands (the slow tier is kept in float64, as in F3);
5. the reader bridge's agreement;
6. Kokoro's fidelity to edited curves;
7. nightly wall time at the cap;
8. SSD paging latency in memory-mapped mode.

---

## 10. Evaluation (item 9; information for after a choice, not for selection)

### 10.1 Published benchmarks and protocols, as published (floors)

- **VAP evaluation** (shift/hold, shift prediction, backchannel), on its data and on the Seamless test split, with the state's hazard residual on and off.
- **Full-Duplex-Bench v1 and v1.5** on the whole live cascade, with and without the state.
- **REACT listener-reaction metrics** (FRCorr, FRDist, FRDiv, FRVar, FRSyn) on the face readout.
- **Continual learning:**
  - **GEM ACC, BWT and FWT,** with the frozen Seamless model as the FWT baseline (a stated deviation);
  - **De Lange's min-ACC, WC-ACC, WF and WP;**
  - **CLEAR next-session.**
  - **Tasks** = sessions; **the measure** = held-out future-band NLL at each band that fits inside the held-out data.
- **LongMemEval** knowledge-update and abstention probes, optionally, with the snippets as memory.

### 10.2 Long-horizon tests from Seamless sessions in sequence

- **Repeat actor pairs** (195 V00 pairs, up to 12 sessions), with simulated nights and 5 orders. Predictions:
  - the own-mass share rises;
  - future-band NLL at b3–b5 improves on the pair's later sessions more than on a held-out stranger;
  - **the analogy share A_t falls** as own slow-band entries accumulate, in compressed time, stated as compressed;
  - schema-consistent contingencies are absorbed faster (Tse).
- **The scale-shift test:**
  - held-out long chained sessions; predict b4–b5 futures from memories containing only shorter sessions;
  - shift on against shift off; dilated against real time.
  - **A pre-registered prediction:** a gain at σ = +1 on real data, not only on dilated data.
- **Planted probes:** a partner swap mid-sequence, then a swap back (WP, WF); a planted T_j offset; a planted "return after absence" using gap jumps.
- **V02 familiar against stranger** (205 participants): different basins and different future-band completions at matched time-in-session.

### 10.3 Living tests (sealed before the first session)

- **MT-5, the empty chair:** no one present → k = 0; a still photo → 0; speaking to an empty room → 0.
- **MT-8, quiet when sated:** at zero deficit, ξ^m ≡ ξ^b (bitwise), the draft scores are identical with needs on and off, and the satiety display is 0.
- **The echo test:** she smiles while he is neutral; intake ≤ 10 % of median-contact intake.
- **L1, sad and engaged:** relief through voice warmth, words and gaze with a low smile channel.
- **Clock-keyed anticipation:** after ≥ 3 weeks of a regular contact time, ξ^{b,+}(b4–b5) contains his presence before he arrives. ζ rises at b4–b5 on a missed day. **Ablating the clock features removes both.**
- **Seed anticipation:** a promised return shows as a band-descending footprint in her face's slow drift, with no clock regularity needed.
- **The rate identity,** checked on lived logs.
- **S5 and S6 of the brief:** the operator's face following hers, and its loss under lesions; relationship specificity surviving a Claude upgrade.

### 10.4 Lesions (Principle 5; predictions written now)

| Lesion | Prediction |
|---|---|
| L1: future ribbons off (A8's 3-s sequel only) | no anticipation beyond seconds; criterion 5 fails; clock-keyed anticipation gone |
| L2: scale-shift off (σ = 0 only) | day-1 slow-band completion falls to the continuity prior; slower appearance of hour-to-day anticipation in the first weeks; no difference after months (prediction of the mechanism's role as a bridge) |
| L3: world-model prior off (Π^wm = 0) | the state cannot leave the hull; worse NLL on novel configurations; fast-band timing worse |
| L4: belief/motive split off (one tilted settle) | intake and reading him become need-dependent: a deprived agent reads more warmth (measurable as a deficit-dependent bias in k_t at matched input) |
| L5: tilt off | satiation-driven change disappears; wanting is zero; repair recall falls |
| L6: horizon forecast off (δ̂ = δ now) | no day-band wanting profile; missing him only as a present deficit |
| L7: sequence term off (α_seq = 0) | no recall walk when alone; mood moves only with input |
| L8: swap read off | contagion contributes nothing to her own future-band prediction; the "his needs" completion vanishes |
| L9: relief ribbons shuffled within person | criterion 1 fails |
| L10: context reinstatement off at night | partner specificity collapses (A8 L8) |
| L11: log-age replay off (recency only) | old slow-band schemas weaken; BWT at month horizons worse |
| L12: tie off in 𝒲 | worse cold-start reading of new people; no drift of her manner toward his |

---

## 11. Report 24 §7: the open questions as switches (not decided here)

| § | Question | Switch in C10 and what each setting does |
|---|---|---|
| (a) | Being laughed with at her own joke | s_ans ∈ {0, 0.5, 1} on answers (cross-channel, turn-level). Echoes (same channel, < 1.5 s) are always excluded. Any setting changes the rate of satiation, not its ceiling (§5.4 item 3) |
| (b) | Liveness | ℓ_t: **off** (ℓ = 1; screens and replays feed the bond); **floor** (ℓ = max(ℓ_min, ℓ̂)); **strict** (ℓ̂ from a contingency test of his responses to her innate dither, A6's instrument). Known people can start at an assumed-live prior that evidence revises |
| (c) | One relationship changing who she is with everyone | the promotion of person-specific schemas to person-free schemas (person-code dims zeroed): **never**; **slow** (after ≥ 4 weeks of stable statistics); **guarded** (a rate that falls with relationship age, CB1). Also an "undo last night" control: tonight's adapter diff and schema writes are kept revertible for 7 days |
| (d) | A stranger's warmth | s_str(new person code) ∈ {0, floor 0.25, 1} |
| (e) | What hurt does | **surprise-only** (default); **leak** (cold speeds the bond leak within λ_cold ≤ λ_b). No setting lets rejection raise the setpoint |
| (f) | Anticipating lack while sated | the gate G: **strict** (exact zero) or **permissive** (the slow-band forecast acts, bounded by the forecast drive) |
| (g) | Complementing relationships | ω (the innate-seed share): 1 (templates only), 0.5 (default) or 0.2 (learned conditional expectation dominates, so a pair whose warmth shows as non-smiles is still read as warm) |
| (h) | The deployed temperament | the self stream's prior: **population average** (default), or **a chosen Seamless participant**: 𝒲 conditioned on that participant's person embedding and 𝓟 weighted toward their cluster. The operator chooses |
| (i) | Budget | **base** (main run ≈ $110–210, default reader route) or **extended** (+$300–800 for live-reader extraction, plus the full sweep) |
| (j) | Fallback | C10 → C10 with shift off and 3-band ribbons → A8 as repaired → the operator's next design |
| (k) | Memory and deletion | deleting an episode removes it, its raw window and its snippets. Schemas holding it are recomputed from their remaining members (pointers are kept); dreams descended from it are flagged. Adapters: **keep** (consolidated influence persists, stated) or **re-derive** (retrain from the last snapshot before its first night, with replay excluding it; costs hours) |

---

## 12. What is open (item 10)

1. **Large shifts are carried by weight sharing, not by data.** σ ≤ +2 has exact supervision from time-dilated copies. σ = +3, +4 ("a minute stands for a day") rests on the shared compressor and b_shift extrapolating. Whether a Seamless minute's shape is a useful template for a day of one person's life, or misleads anticipation until her own days arrive, is open. Lesion L2 and the analogy share A_t track it.
2. **Hindsight beyond a week is bootstrapped** from her own logged expectations. Errors at b8–b9 can compound until the horizon elapses. No convergence claim is made for months-scale bands within the first months.
3. **The mean-shift settle with component-specific masked precisions:** descent holds (MM). How the masks (unfilled bands, shifts) shape basin geometry, for example whether unfilled-future components form spurious broad basins, is untested.
4. **The EDEN transfer.** The dwell-time formula is Karuvally's for ±1 patterns and a fixed cycle. Lived episodes are correlated and branching. Whether the walk gives reminiscence or loops into rumination despite the tethers is open, with α_seq as the knob.
5. **Narrowing through recall of her own expressions.** No gradient trains her on her own outputs, but recalled own E blocks pull her face toward her past faces. Over months this may narrow her range. A nightly variance monitor against the Seamless distribution exists. A mechanism (raising 𝓟's share in the E block when own-E variance falls) is a sketch.
6. **The clock features** could make anticipation rigid, or could fail to separate weekly from daily patterns at the band resolution. The band boundaries are a choice.
7. **The template seeds** (four innate displays) are declared, not derived. The tower-property calibration requires the memory to be calibrated on-policy. That is unproven (the Markov-noise caveat of A8 and A1).
8. **The reader bridge** between FAUValue and the live reader, and g_self: fidelity unknown (A8 open 4).
9. **The source prior's pseudo-count n₀** is learned on at most 7.5 h of own past. The local form avoids extrapolation in |𝓔| but not in density.
10. **Capacity under shifts.** Seven shifted copies per entry multiply the number of competing components. How much the IVF truncation loses, and whether shifted copies crowd out literal matches, must be measured.
11. **Claude's use of snippets** that the motive settle chose (A8 open 10), and whether seeds are written at a useful rate (F3 open 4). The seed contract is a prompt-level question, not designed here.
12. **Meaning below Claude** is embedding similarity. An insult and a joke with similar embeddings are separated only when their futures differ, so only after living through them.
13. **Two people only.** A third person in view is a confound for presence, intake and the ribbon's "him" block.
14. **Genuine against polite smiles through her own face** stay unavailable while the avatar's read-back is mouth-only. The distinction can arise only through voice, words and futures.
15. **Need constants** (θ, λ, η, ℓ, ω_g, κ_a, w_b) are innate and swept. Seamless cannot identify them.
16. **Whether the belief/motive split is the right cut.** It keeps perception honest, but people do see what they want. A small, bounded leak of the motive into the belief may be more human. It is not designed here; L4 measures the difference.

---

## 13. Sources (notes in this repository; [mem] where noted)

- **Parents and critiques:** candidates/is-v2-round-A/A8-memory-centric.md, A1-dyadic-sequence-world-model.md; candidates/is-v2-fresh/F3-specious-present.md; candidates/is-v2-round-A/critic-C4.md, critic-C5.md, critic-C12.md, critic-C14.md, critic-1-affective-science.md, critic-2-ml-compute.md, critic-3-novelty-principles.md, critic-C8.md; round-A-summary.md, round-A-summary-fresh.md; candidates.md.
- **Sweep (notes/sweep-2026-12/):**
  - SYNTHESIS 11 (karuvally-2025-eden; betteti-2026-sequential-retrieval);
  - SYNTHESIS 25 (masset-2025-multi-timescale-rl-dopamine);
  - SYNTHESIS 4 (cui-2026-hola: the sharpened read, and surprise-weighted writing);
  - SYNTHESIS 19 (liu-2026-temporally-centered-sigreg);
  - SYNTHESIS 21 (nagano-2026-dyaplex: one prior for both slots);
  - SYNTHESIS 15 and 17 (two clocks; plasticity keepers).
- **Memory and retrieval (via A8):** ramsauer-2021-hopfield-is-all-you-need; whittington-2022-tem-transformer; faul-labar-2023; eldar-2016; kuppens-2010; van-de-leemput-2014.
- **Data and compute:** meta-2025-seamless-interaction; mac-m3-measured-dyad-facts; gpu-cost-and-mac-inference-2026; kokoro-82m.
- **Evaluation:** vap-turn-taking; full-duplex-bench; react-challenge-baselines; lopez-paz-ranzato-2017-gem-metrics; de-lange-2023-stability-gap; lin-2021-clear-benchmark; wu-2025-longmemeval.
- **From memory, not read in this session:**
  - Gaussian mean-shift as EM and its monotone convergence (Carreira-Perpiñán 2007) [mem];
  - Laplace time cells and Post inversion (Shankar and Howard 2012) [mem, via F3's critics];
  - TCM, CMR, CMR3 (via A8, flagged unread there too) [mem].
