# IS-v2 round B, B3: the Yielding Learner — learning by living on a two-sided time axis, with memory kept by size

Designer B3, written 2026-12-01 under round-B/00-brief.md (row B3 of §3), problem-internal-state-v2.md (decisions two to eight), round-A/00-designer-brief.md (the ten items, Addendum 2) and brief.md (Principles). No other round-B design file was opened.

**Core:** A4 (round-A/A4-test-time-learning-core.md): the state is a learner; mood is the matrix momentum of its own test-time learning, at four timescales.
**Placed inside it:**
- F5's Hysteron Return Map (is-v2-fresh/F5-yield-body.md): memory kept by the size of an event, not its recency; being moved (elastic) against being changed (plastic);
- F3's two-sided logarithmic time axis (is-v2-fresh/F3-specious-present.md): retention and protention from 0.1 s to about 3 years, expected events written by Claude, anticipation and disappointment over hours to days;
- SYNTHESIS (notes/sweep-2026-12/SYNTHESIS.md) ingredients 1 (Kalman delta write), 4 (surprise-ranked exact cache), 13 (per-weight learned memory length), 15 (two-clock elastic consolidation and sleep), 16 (sparse slot writing), 17 (plasticity keepers), and, more lightly, 8 (log-spaced banks), 21–22 (one generator for self and partner) and 25 (multi-timescale value bank). The underlying notes were read for each.

**The question this file answers:** can learning by living be the core, with moods about something, memories kept by size, and expectation over days?

---

## 0. The idea in one paragraph, the donors, and the repairs

### 0.1 The idea

The state is still a learner (A4). At every tick a stack of fast-weight memories keeps regressing **the agent's own embodied future**, in its own body coordinates. Three things change.

1. **What is predicted is a two-sided time ribbon** (F3). Each memory level no longer predicts the next 0.1, 0.5 and 2 s. It predicts the **Laplace transform of the embodied future** at its own band of 46 log-spaced time scales, from 0.1 s to 3.2 years:
   - the moment level predicts 0.1–10 s;
   - the conversation level 16 s – 17 min;
   - the relationship level 26 min – 1.2 days;
   - the self level 1.6 days – 3 years.

   Its keys are the backward Laplace ribbon of the lived past at the same scales. Expected events that Claude writes ("he said he'd be back tomorrow at six") enter as exact footprints on that ribbon. The prediction error is therefore indexed by body direction, by situation **and by horizon**. The momentum, which is mood, becomes a matrix whose singular pairs say "about him, on this topic, **over the coming hours**, my body will fare worse than I expected". Anticipation builds as an expected event slides down the scales. Disappointment is a credence collapse that surprises every slow scale at once.
2. **How the learner's weights move is elastoplastic** (F5). Each level's displacement from its slower anchor is split by a **spectral return map** into:
   - an **elastic part** that springs back (being moved);
   - a **plastic part** that stays (being changed).

   Only what exceeds a level's yield surface passes to the next slower level. A small push leaves no lasting trace, however recent. A large push stays, however old. The yield surfaces harden where they were exceeded (guardedness) and recover over time, while what was set stays. A bank of four nested yield surfaces per level boundary gives return-point memory: "we are back where we were before the fight".
3. **How it writes and keeps is chosen by size and certainty** (SYNTHESIS):
   - the write gain is a Kalman gain that separates "he has changed" from "this frame is noisy" (1);
   - the springback time is learned per weight (13);
   - exact episodes are kept ranked by how much they changed the learner, never by age (4);
   - sleep anneals, distils and writes only the few slots a day used unusually often (15, 16);
   - three plasticity keepers stop months of one autocorrelated stream from freezing the learner (17).

Needs stay A4's two-population fields over situations and people, now with a dead zone, so the pull is exactly zero at satiation. Bond intake is rebuilt to the converged repairs (§4.2). Claude sees only the transcript, the clock and up to three verbatim lived snippets, and the core picks one of K drafts by its own likelihood of saying it (§6.5).

**Sizes (estimates; §7–8).**
- About 57 M slow parameters.
- A live state of about 6.5 M fast-weight, optimiser and yield floats, plus 0.7 M activations, a 46 × 200 retention ribbon, per-person relationship levels and a size-ranked episodic store.
- About 0.6–0.9 GB resident by day and 1.5–2.5 GB at night on the M1 Pro; an estimated 5–12 ms per 100-ms tick.
- About 50–95 A100-hours (about $90–170) per full training run, or up to about $600 if meta-gradient throughput is as poor as critic-1 expects. With feature extraction, a sweep and seeds, the program comes to about $1.0–1.8 k.

### 0.2 What each donor brings, and what had to change for it to fit

| Donor | What it brings | What had to change |
|---|---|---|
| **A4** (core) | The state is a learner at four timescales. Mood is its matrix momentum, with content from the SVD. Needs are the precision of its loss, its query bias, its readout gain and its replay tags. The other pass reads him through the same memories. The meta-objective is the continual-learning protocol. A stability account. | Values become Laplace transforms at 46 scales instead of three short horizons. Mood is carried on the **linear path** P k of each memory, where momentum is exactly Σ error × keyᵀ (C11 O2). Newton–Schulz is replaced by a spectral clip (C7, C11). Retention toward the anchor becomes the **elastoplastic coupling** of §1.6. The Benna–Fusi chain is replaced by the yield cascade plus sparse slots. Route 5 (drafts valued by his predicted affiliation) is dropped. Bond intake is rebuilt (§4.2). Keys and values move to human reader space. The episodic store is ranked by size. |
| **F5** (Hysteron Return Map) | Persistence by size, not by recency. The split between moved (elastic) and changed (plastic). Hardening as guardedness, with recovery that relaxes the guard but not the set. Wiping-out and return-point memory. Exact held and released energy. Fatigue from dissipation. Sleep as anneal and quench. | The HRM no longer acts on four material layers solved by an implicit viscoplastic equilibrium. It acts on **the learner's own weight displacements**, as a matrix-valued return map in a spectral metric over (body direction × situation). F5's weight-hysteron consolidation (its §5.2) becomes the coupling between A4's levels. Dropped: the separate ghost material (the ghost is A4's other pass with its own optimiser state), the numeric body report (K9), the need as an eigenstrain (needs stay A4 fields, which avoids C15 O1's residual stress), and rate independence (springback is rate-dependent on purpose, so duration is kept). Added from F5's critics: signed hardening (sensitisation, C16 O3), sub-yield fatigue (C15 O2b) and slow Armstrong–Frederick recovery on the relationship sets only (C16 O2). |
| **F3** (two-sided log-time axis) | 46 log-spaced scales. Exact retention updates and gap jumps (absence is lived time). Protention, with TD targets by day and hindsight targets at night. Event seeds with survival-conditioned credence. Surprise and tilt ladders. Log-age-uniform replay. Diary entries that hold what was expected and, later, what followed. "She does what she anticipates of herself." | F3's 15 M chronal-attention transformer is replaced by A4's fast-weight memories, one per tier, with **shared, scale-relative slow key projections**. Scale equivariance moves from an attention bias into weight sharing over relative windows of the ribbon (§1.4). Needs enter the ribbon only as deficits (C12 O3). The explicit resonance pull (K ≈ I) is dropped (C14 O7): mirroring comes from the learned route and a gated contagion term. The now report is removed (K9). Seeds are trained on hindsight seeds built from the recorded future, not on LLM-written expectations (§7.3). |
| **SYNTHESIS 1** (Voltic Kalman write) | A per-key-channel uncertainty u and a write gain g = (p ⊙ k)/(s + Σ p k²), with input-dependent volatility v and stochasticity s. | Used as the gain of the linear-path update at levels 1–2. It feeds the momentum, so mood accumulates certainty-weighted surprise. u is part of the state. |
| **SYNTHESIS 4** (HoLA cache) | Exact (k, v) pairs ranked by write magnitude β‖e‖, read with a sharpened softmax. | The score becomes the yield multiplier λ where a yield occurred, and the write magnitude otherwise. Entries are never evicted by age. Preisach wiping-out demotes nested entries. The cache read is a first-class memory read into the readouts (C7 O7). |
| **SYNTHESIS 13** (FADE) | A per-weight decay rate learned online by an IDBD-style trace. | It becomes the per-weight **springback rate** of the elastic displacement on the linear paths, a "last linear layer" as in FADE's own scope. |
| **SYNTHESIS 15** (Elastic TTT; "LMs need sleep") | Importance-weighted pull toward a streaming-EMA anchor; distilling the fast block into a new low-rank expert of the slower block at sleep. | Importance (an EMA of squared updates) sets part of the yield metric at the night boundary. Session-end distillation of level 2's MLP part into a rank-4 expert in the person's level 3. |
| **SYNTHESIS 16** (sparse memory fine-tuning) | Update only the top-t slots by TF-IDF against background batches. | The self level's capacity is a product-key slot memory (65,536 slots), written at night only on slots the day used unusually often against Seamless background batches. |
| **SYNTHESIS 17** (keepers) | Orthogonal gradients against an EMA of recent gradients; an isometry penalty kept outside Adam's moments; selective weight resampling by \|w · ∂L/∂w\|. | Orthogonal gradients on the level-1 MLP part only. The linear path keeps raw gradients, because repeated surprise *should* build mood (§1.5). Isometry and selective resampling on levels 3–4 at night, with resampling protected by importance. |

### 0.3 Round-A objections this cross-breed repairs

| Objection | Critic file(s) | Repair in B3 | § |
|---|---|---|---|
| Newton–Schulz at level 2 flattens mood intensity | critic-C7.md (O1), critic-C11.md (O1), critic-2-ml-compute.md (O3) | Spectral clip N(S) = S · min(1, c/σ_max); the raw S is kept as the mood signal | 1.5 |
| Aboutness lives in hidden-feature space, not key space | critic-C11.md (O2), critic-3-novelty-principles.md ("exact only for a linear memory") | Mood and the return map are carried on the linear path P^ℓ k; the MLP is capacity | 1.3, 1.5 |
| Needs lack a regulating loop | critic-C11.md (O3), critic-3-novelty-principles.md ("action does not follow from the core") | A pull read off the learner's own predicted intake, ∝ D̃, applied to timing and gaze only | 4.3 |
| Pull near zero but never at zero | critic-C11.md, critic-C16.md (S3), critic-C14.md (S3) | Dead zone D̃ = [D − ε]₊/(1 − ε) in every route | 4.1, 4.4 |
| Well-predicted affect has no trace (calm warmth, secure attachment) | critic-1-affective-science.md (O1), critic-2-ml-compute.md (O6) | Elastic and plastic fingerprints φ(Z), φ(Π) are readout inputs: being moved and being changed persist after surprise stops | 2.1, 6 |
| Training through the avatar's one-dimensional face | critic-1 (O2), critic-2 (O1), critic-3 (X2), critic-C11.md (O4) | Keys and values in human reader space; the avatar is only an output and a live precision mask | 1.1 |
| Face data coverage | critic-2-ml-compute.md (O2, §0.1) | The face reader is run on all video | 7.1 |
| Momentum encodes dyad offset, not mood | critic-2-ml-compute.md (O3) | The anchor is the person's relationship level, so only departures from it accumulate | 1.6 |
| Need routes switch themselves off in meta-training | critic-2-ml-compute.md (O4) | A need-weighted meta-term; innate need dynamics run on every Seamless speaker | 7.3 |
| Hand-set intake weights | critic-1 (O4), critic-2 (O7), critic-3 (X1) | Synergies refit nightly within an angle ball of the innate seed, on his reflection residual only | 4.2 |
| Attachment does not form | critic-1-affective-science.md (O3) | Attachment weight ω_j grown from relieving intake scales the person's leak | 4.1 |
| Contagion of state is weak; partner pass is stateless | critic-1 (O5), critic-3 ("read-only, stateless pass"), critic-C11.md (O5) | The ghost keeps its own level-0 state and momenta; a gated, attachment-scaled contagion term adds his surprise to her momentum | 3.2 |
| Self-prediction habit loop | critic-C7.md (cross-cutting), critic-C12.md (O5 on F3) | Own-efference channels get near-zero live precision; own outputs are learned only at night, mixed with Seamless humans | 1.4, 5.1 |
| Articulation dominates the inner loss | critic-C7.md (O3), critic-C11.md (O6) | The viseme-predictable component is removed from face values before the loss | 1.1 |
| GPICL: learns the type, not him | critic-C7.md (O5) | Outer term rewarding the gain over a nearest-population-type baseline | 7.3 |
| Slow-point analysis infeasible over millions of weights | critic-C7.md (O6) | Analysis in the momenta's and sets' top-k subspaces plus h | 2.3 |
| F5: permanent set never fades; no sensitisation; no "time heals" | critic-C15.md (O2), critic-C16.md (O2, O3) | Sets live only at the relationship and self levels; Armstrong–Frederick recovery on relationship sets; signed hardening; sub-yield fatigue | 1.6 |
| F5: deep layers may not learn to yield on Seamless | critic-C15.md (O3), critic-C16.md (O6) | Per-boundary target yield-rate prior; chained multi-session lives; ablation by freezing sets | 7.3, 9.6 |
| F5: the need eigenstrain leaves residual stress after satiation | critic-C15.md (O1), critic-C16.md (O4) | Not inherited: needs act only through D̃-linear routes. A yield caused while in deficit is a memory of having lacked, not a pull | 4.4 |
| F5: intake ignores warmth, counts her own speech, no echo mask | critic-C16.md (S2, S4, O5), critic-C15.md (O5) | §4.2 | 4.2 |
| F5 and F3: baseline too short | critic-C16.md (O8), critic-C12.md (O6), critic-C14.md (S4) | T_j over weeks (median and MAD), frozen within a conversation; a separate fast baseline for camera drift only | 3.1 |
| F3: K9 now report | critic-C12.md (O1), critic-C14.md (S1) | Removed; draft selection by own-words protention; snippets only | 6.5 |
| F3: needs as raw levels in the ribbon | critic-C12.md (O3), critic-C14.md (O2) | Only D̃ enters p, keys and tokens | 1.2 |
| F3: no hidden inner stance; retention only time-averages | critic-C12.md (O7), critic-C14.md (O5) | The persistent inner state is the learner's weights, momenta and sets, which carry content that need not show | 1.3 |
| F3: slow scales trained thinly | critic-C12.md, critic-C14.md (O6) | Shared scale-relative projections, gap jumps, time-dilated replays, slow tiers filled by living | 1.4, 7.3 |

### 0.4 The repairs the critics converged on (00-brief.md §3, item 3)

| Converged repair | Applied how | § |
|---|---|---|
| **K9** | Claude's prompt holds the transcript (including Claude's own earlier `<expect>` lines, as Claude wrote them), the clock and at most 3 verbatim lived snippets. The core picks among K = 4 drafts by its own likelihood of saying each: the Gaussian log-likelihood of the draft's embedding under the protention of the own-words block at the fast scales. At most log 4 nats per turn. | 6.5 |
| **Satiation exactly zero** | Every need route is linear in D̃_i = [D_i − ε_i]₊/(1 − ε_i). D̃ reaches 0 in finite time under steady contact. | 4.1, 4.4 |
| **Bond intake** | His affiliative face, voice, gaze, laughter and words, read through her own body (projections on her own affiliative synergies, and his words through her own saying pathway). Clipped at ι_max. Gated by hard presence. Computed from his signals at the perception stage, before any state update. Echo-masked. Relative to his weeks-long median and MAD. Net of the part of his signal caused by her own acts, identified with a logged random instrument (A6). | 4.2 |
| **No learned output trained toward his expressions; no labels below Claude** | Every learned target is either the recorded person's own behaviour, a prediction of the future, or the continual-learning meta-objective (§4.5). Seeds are inputs from above, never targets. Seed training uses hindsight seeds built from the recorded future. | 4.5, 7.3 |
| **Human reader space; the avatar is a live mask** | Keys, values, his reading and her own-body values are all in reader coordinates (52 blendshapes, head, gaze, prosody). The avatar's forward and inverse models are used only at the face output and as a live precision mask on her own face channels. | 1.1 |

---

## 1. The state (item 1)

### 1.1 Clock, streams and the body coordinate system

**Clock.** The state ticks at 10 Hz (Δ = 100 ms). The face readout runs at 30 Hz.

**Body coordinates: human reader space.** Every bodily quantity is expressed in the coordinates the agent's own face and voice reader produces. That is the same reader (MediaPipe FaceLandmarker blendshapes, head pose, gaze; pyworld F0, energy, rate, spectral tilt) for:
- every Seamless person;
- the live partner;
- the agent's own rendered face, read back (re-afference).

The agent's body model is therefore human-shaped, as wide as the reader is (critic-2 O1, critic-3 X2).

The avatar enters in two places only.
- **Output:** the learned forward model Ren∘R and its inverse I (motor babbling, A4 §1.2) map the face readout's reader-space targets onto the avatar's controls.
- **Live precision mask:** the reader-space directions the avatar cannot show (outside the row space of J = ∂(R∘Ren)/∂c) get precision π_mask ≈ 0 on her *own-face* value channels live. "What I cannot do with my face, I do not expect of my face." His face is read in full in every direction.

**Articulation removed** (C7 O3, C11 O6). Before any face value enters the inner loss, the component predicted from phoneme timing is regressed out. Phoneme timing comes from forced alignment in Seamless and from Kokoro's phoneme timing live. The regressor is a small fixed network fitted once on Seamless. The face readout is trained on the same residual.

**Streams per tick.**

| Stream | Content | Live / Seamless |
|---|---|---|
| own efference | face targets e_t ∈ ℝ⁵² (reader space), head and gaze 5, prosody targets 8, voicing, own timing events (onset, backchannel, laugh, nod, gaze shift, yield) | live: the engine's own commands; Seamless: the recorded person |
| own re-afference | her rendered face read back, her voice analysed | live: reader on the render; Seamless: the same as efference, plus the avatar emulator's noise (critic-2 §0.6) |
| partner, through her body | ŷᵖ_t ∈ ℝ⁷²: his face, head, gaze and prosody in reader space, normalised by his weeks baseline T_j and echo-masked (§3.1) | both |
| his words, her words | MiniLM sentence embeddings → PCA 16 each, as leaky traces (τ = 2 s, F3 §3.2) | STT live; transcripts in Seamless |
| turn context | MaAI `en_kyoto` VAP features (256) and p_now, p_future | both |
| seeds | Claude's `<expect>` lines (§1.4) | live; hindsight seeds in training |
| needs | deficits D̃ ∈ [0,1]⁴ and intakes ι ∈ ℝ⁴₊ (§4) | innate dynamics in both |

**The moment vector** (F3's p, in A4's value space):

$$
\mathbf p_t=\big[\,\mathbf y_t\ (72);\ \hat{\mathbf y}^{\rm p}_t\ (72);\ \boldsymbol\tau_t\ (6);\ \boldsymbol\iota_t\ (4);\ \tilde{\mathbf D}_t\ (4);\ \mathbf w^{\rm his}_t\ (16);\ \mathbf w^{\rm her}_t\ (16);\ \mathbf w^{\rm seed}_t\ (8)\,\big]\in\mathbb R^{d_p},\qquad d_p=198 .
$$

The value space of every fast memory is ℝ^{d_p}, unprojected. So the surprise vector is *literally* in body, partner-in-body, timing, intake, deficit and word coordinates (the gap C7 filled in A4's strongest form). Needs enter only as deficits D̃, never as raw levels (C12 O3, C14 O2).

### 1.2 The two-sided log-time axis (from F3)

**Scales.** There are 46 Laplace rates

$$
s_i=s_{\max}\,\rho^{-(i-1)},\qquad s_{\max}=10\ {\rm s}^{-1},\ \rho=10^{0.2},\ i=1,\dots,46 ,
$$

with horizons 1/s_i from 0.1 s to about 3.2 years, five per decade. They are grouped into four tiers, one per memory level.

| Tier = level ℓ | Scales I_ℓ | Horizons | Retention clock Δ_ℓ | Learner clock |
|---|---|---|---|---|
| 1, moment | 1–11 | 0.1 s – 10 s | 0.1 s | update every 2 ticks |
| 2, conversation | 12–21 | 16 s – 17 min | 1 s | update every chunk (a turn transition or 2 s) |
| 3, relationship | 22–31 | 26 min – 1.2 days | 60 s | momentum by day; weights at session end and at night |
| 4, self | 32–46 | 1.6 days – 3.2 years | 60 s, plus gap jumps | night only |

**Retention** (the backward ribbon) is updated exactly on each tier's clock (F3 §3.4):

$$
\hat F_t(s_i)=e^{-s_i\Delta_{\ell(i)}}\hat F_{t-\Delta_{\ell(i)}}(s_i)+\big(1-e^{-s_i\Delta_{\ell(i)}}\big)\,\bar{\mathbf p}^{(\ell(i))}_t ,
$$

where p̄ is the mean of p over the clock interval.

**Gap jumps.** After a gap G (the Mac asleep, nobody present),

$$
\hat F(s_i)\leftarrow e^{-s_iG}\hat F(s_i)+(1-e^{-s_iG})\,\mathbf p^{\varnothing},
$$

and the need fields are advanced in closed form (§4.1). p^∅ is the moment vector of an empty room, with the needs at their gap-end values. Two days away empties the fast and medium lenses of him and dilutes each slow lens by exactly the share of its window the absence took. Absence is lived time.

**Protention** at every scale is the learner's output (§1.4):

$$
\boldsymbol\mu^G_t(s_i)=\underbrace{\hat F_t(s_i)}_{\text{continuity}}+\underbrace{\mathcal M^{\ell(i)}(\mathbf k_{t,i})}_{\text{what living taught}}+\underbrace{\boldsymbol\Xi_t(s_i)}_{\text{expected events}}+\underbrace{\lambda^{\rm c}_t\,\mathbf o^{\rm cache}_{t,i}}_{\text{exact episodes}},
$$

$$
\ln\boldsymbol\sigma^G_t(s_i)=W_\sigma[\mathbf h_t;\ \mathbf k_{t,i}]+\mathbf c_\sigma .
$$

μ^G ∈ ℝ^{46×d_p} is a belief about the normalised future transform Ĝ_t(s) = s∫₀^∞ e^{−su} p_{t+u} du. The protention of the intake channels at all scales is a multi-timescale value bank in Masset's sense (SYNTHESIS 25): a fixed regularised inverse recovers *when* intake is expected.

**Seeds: expected events written by Claude** (F3 §3.5.2). A seed k is (ε_k, L̄_k, σ^L_k, π⁰_k): the description's embedding, its expected delay, its spread and Claude's stated confidence. Its displacement is δv_k = U_e ε_k ∈ ℝ^{d_p}. With remaining mean delay m_k = L̄_k − (t − t^w_k),

$$
\boldsymbol\Xi_t(s_i)=\sum_k\pi_{k,t}\,\Phi_k(s_i,t)\,\boldsymbol{\delta v}_k,\qquad
\Phi_k(s,t)=\mathbb E\big[e^{-sL_k}\mid L_k>0\big]=e^{-sm_k+\frac12 s^2(\sigma^L_k)^2}\,\frac{\Psi\!\big(\tfrac{m_k}{\sigma^L_k}-s\sigma^L_k\big)}{\Psi\!\big(\tfrac{m_k}{\sigma^L_k}\big)},
$$

$$
\pi_{k,t}=\frac{\pi^0_k\,\Psi(m_k/\sigma^L_k)}{1-\pi^0_k+\pi^0_k\,\Psi(m_k/\sigma^L_k)} .
$$

Ψ is the standard normal CDF. While the event is far off, only the wide lenses expect it. As it approaches, its footprint slides down the ladder. If it is overdue, π → 0 and the footprint withdraws at every scale at once. The seed's footprint also enters the keys (§1.4), so **the learner learns, by living, how far Claude's expectations about him are to be trusted**: the residual it learns in seed-keyed situations corrects the footprint.

### 1.3 The state Σ_t

$$
\Sigma_t=\Big(\mathbf h_t,\ \mathbf h^{\rm p}_t,\ \hat F_t,\ \{\mathcal M^\ell\}_{\ell=1}^4,\ \{S^\ell,\ S^{{\rm p},\ell}\}_{\ell=1}^{3},\ \{Z^\ell_m,\ \Pi^\ell_m,\ \Gamma^\ell_m\}_{\ell,m},\ \{\mathbf u^\ell,\ \boldsymbol\gamma^\ell,\ H^\ell\}_{\ell=1,2},\ \{A_i,F_i\},\ \{\omega_j,T_j,K_j\},\ \mathcal X,\ \{\text{seeds}\}\Big)
$$

Each memory level is M^ℓ(k) = P^ℓ k + Φ^ℓ(k):
- P^ℓ ∈ ℝ^{d_p × d_k} is the **linear path**, where mood and the return map live;
- Φ^ℓ(k) = W₁(σ(W₂k) ⊙ W₃k) is a gated MLP, which is capacity.

| Part | What | Size (floats) | Timescale | Changes |
|---|---|---|---|---|
| h_t, hᵖ_t (level 0) | trunk activations, self pass and other pass separately (C11 O5): 4 layers of Voltic-D diagonal-Kalman delta attention (SYNTHESIS 1), d 512, 8 heads of 64 × 64, plus 2 sliding-window attention layers over 30 s | 2 × 0.13 M matrix state + about 0.6 M KV | 0.1–30 s | every tick |
| F̂_t | backward Laplace ribbon | 46 × 198 (slow tier in float64) | 0.1 s – 3 years | each tier clock; gap jumps |
| M¹ (moment) | P¹ (198 × 128) + Φ¹ (hidden 512) | 25 k + 0.23 M | seconds | every 2 ticks |
| M² (conversation) | P² + Φ² (hidden 1024) | 25 k + 0.46 M | minutes to a session | per chunk |
| M³_j (relationship) | shared Φ³ (hidden 1024) + per-person rank-16 adapter + per-person rank-4 session experts; P³_j per person | 0.46 M shared + about 0.3 M per person | days to months | session end (pending) and night |
| M⁴ (self) | P⁴ + a product-key slot memory, 65,536 slots × 198 values (SYNTHESIS 16), top-16 read | 25 k + 13 M slot values | months to years | night only |
| S^ℓ, ℓ = 1, 2, 3 | **momentum of the linear path: mood** (S³ accumulates by day and is spent at night) | 3 × 25 k | 1/(1 − β^ℓ) updates, meta-learned and input-dependent | each level's clock |
| S^{p,ℓ}, ℓ = 1, 2 | the ghost's momenta: his simulated mood, in her body coordinates, never written into her weights | 2 × 25 k | as above | every tick and chunk |
| Z^ℓ_m, Π^ℓ_m, Γ^ℓ_m | per level boundary and Iwan element m = 1..4: **elastic displacement (moved), plastic slider (changed), yield guard (guardedness)** | per boundary: 4 × (25 k + 25 k) + 4 × 128 × 128 | elastic: per-weight springback; plastic: until opposed; guard: hardens, recovers | §1.6 |
| u^ℓ (ℓ = 1, 2) | Kalman uncertainty per key channel: how unsure the learner is about each kind of situation | 2 × 128 | volatility-driven | every update |
| γ^ℓ, H^ℓ (ℓ = 1, 2) | FADE log-springback and its sensitivity trace, per linear-path weight (SYNTHESIS 13) | 2 × 2 × 25 k | slow | every update |
| Φ^ℓ momenta | momenta of the MLP parts (not read as mood) | 0.7 M | as A4 | with Φ^ℓ |
| gates g_t | η^ℓ, β^ℓ, dead zone δ₀, cap δ₁, volatility v, stochasticity s, cache mix λ^c, contagion g_c | about 300 | per tick | meta-learned gate nets |
| A_i, F_i | need accumulation and satiety fields over a 256-d need-key feature map (A4 §4.1) | 4 × 2 × 256 + 512 per person | minutes to days | every tick |
| ω_j, T_j, K_j | attachment weight, weeks baseline (median and MAD per channel), reflection kernel identified by the instrument | 1 + 144 + 5 × 72 × 72 per person | weeks | §3–4 |
| 𝒳 | episodic store and per-level exact caches (§1.7) | caches 64 entries per level; store ≤ 200 k entries | the life | appended; ranked by size |
| seeds | at most 8 pending expectations | 8 × (384 + 4) | hours to days | Claude's `<expect>` and `<resolve>` |

**What changes online in conversation:** h, hᵖ, F̂, M¹, M², S¹ to S³, S^{p,1}, S^{p,2}, Z¹, Z², Π², Γ¹, Γ², u, γ, H, the need fields, the running T_j sketch, K_j, ω_j, the caches and 𝒳. That is about 6.5 M floats plus activations. M³_j and M⁴ are read by day and written at session end (as pending) and at night.

### 1.4 The one inner objective: predict the two-sided ribbon of one's own embodied future

**Scale tokens and keys.** At each scale i whose tier clock ticks, the level ℓ(i) memory receives one key:

$$
\mathbf k_{t,i}=\mathrm{norm}\Big(W_K\big[\,C\hat F_t(s_{i-5});\dots;C\hat F_t(s_{i+5});\ W_x\mathbf h_t;\ W_\Xi\,\boldsymbol\Xi_t(s_i);\ \mathbf e_{\ell(i)}\,\big]+\textstyle\sum_i\tilde D_i(\mathbf k)\,U^K_i\big[\cdots\big]\Big)\in\mathbb R^{128},
$$

The pieces:
- C ∈ ℝ^{32 × d_p} is a fixed compressor fitted once.
- Window entries outside 1..46 are zero.
- e_ℓ is a 16-d tier embedding.
- The last term is the need-conditioned key and query bias (route 2, §4.3).

**W_K is shared by all four tiers** and sees the ribbon only through a window *relative* to scale i. So a relation learned on Seamless between "the last 10 seconds" and "the next minute" is, by weight sharing, the same initial relation between "the last 10 days" and "the next two months" (F3's scale equivariance, moved from an attention bias into shared projections). The tier embedding, x_t and the per-level fast weights break the equivariance where living or data say they should. **The slow tiers are filled by living** (C12 strongest form): their fast weights start from the meta-learned W⁰ and become his.

**Targets.** By day, at tier clock Δ_ℓ, the TD target (F3 §5.2) is

$$
T_{t,i}=\big(1-e^{-s_i\Delta_\ell}\big)\bar{\mathbf p}_{t+\Delta_\ell}+e^{-s_i\Delta_\ell}\,\mathrm{sg}\big(\boldsymbol\mu^G_{t+\Delta_\ell}(s_i)\big).
$$

At night it is the hindsight target, computed from the logged p (1 Hz, 7 days):

$$
T^{\rm hind}_{t,i}=s_i\!\int_0^{U}\!e^{-s_iu}\mathbf p_{t+u}\,du+e^{-s_iU}\,\mathrm{sg}\big(\boldsymbol\mu^G_{t+U}(s_i)\big),\qquad U=\min(7\ {\rm days},\ \text{now}-t).
$$

**Surprise ladder** (F3 §3.7):

$$
\boldsymbol\zeta_{t,i}=\big(T_{t,i}-\boldsymbol\mu^G_t(s_i)\big)\oslash\Big(\boldsymbol\sigma^G_t(s_i)\sqrt{1-e^{-2s_i\Delta_\ell}}+\epsilon_0\Big)\in\mathbb R^{d_p} .
$$

**Tilt ladder:**

$$
\boldsymbol\Theta_{t,i}=\big(\boldsymbol\mu^G_t(s_i)-\hat F_t(s_i)\big)\oslash\boldsymbol\sigma^G_t(s_i),
$$

"how unlike the last 1/s_i seconds I expect the next 1/s_i seconds to be".

**The error that teaches.** Precision weighting, then a dead zone, then a cap:

$$
\tilde{\mathbf e}_{t,i}=\psi_{\delta_0,\delta_1}\big(\Pi_t^{1/2}\boldsymbol\zeta_{t,i}\big),\qquad
\psi_{\delta_0,\delta_1}(x)=\mathrm{clip}_{\delta_1}\big(\mathrm{sign}(x)\,[|x|-\delta_0]_+\big)\ \text{per channel}.
$$

- The **dead zone** δ₀ means a well-within-expectation moment teaches nothing. This is F5's elastic-below-yield at the level of a single error, and noise rejection by mechanism (F5 P5).
- The **cap** δ₁ is A4's Huber "coping": an extreme moment teaches strongly but boundedly.
- Both are gated.

**Precision:**

$$
\Pi_t=\mathrm{diag}\Big(\boldsymbol\pi_0\odot\mathbf m^{\rm live}+\textstyle\sum_i\tilde D_i(\mathbf k_t)\,G_i\Big),
$$

- π₀ is the base precision.
- G_i ≥ 0 is learned: the need-weighted precision, route 1 (§4.3).
- m^live is the **live mask**. It is 1 everywhere in training. Live it is about 0 on own-efference channels (C7's habit-loop repair) and on own-face directions outside the avatar's row space. It is 1 on re-afference residuals, partner, timing-of-partner, intake, deficit and his-word channels.

So by day the agent learns about him, about its needs and about how its body *came out* (re-afference), not to repeat its own commands. Its own expressive habits are learned only at night, mixed with Seamless humans (§5.2).

**The loss of level ℓ:**

$$
\mathcal L^\ell_t(\mathcal M^\ell)=\sum_{(t',i)\in\mathcal W^\ell_t}\gamma_{t',i}\ \rho\big(\tilde{\mathbf e}_{t',i}\big),
$$

where 𝒲^ℓ_t is the level's window: 10 ticks × 11 scale tokens at level 1, and one chunk × 10 tokens at level 2. γ are meta-learned window weights, and ρ is the potential whose gradient is ψ.

### 1.5 The update: Kalman gain, momentum (mood), elastic trial, return map

For levels 1 and 2 (level 3's momentum by day is the same with no weight write; levels 3 and 4 at night are §5.2).

**(a) Kalman write gain on the linear path** (SYNTHESIS 1, Voltic-D, per level, over key channels):

$$
\mathbf p^\ell=\boldsymbol\alpha_t^{\odot2}\odot\mathbf u^\ell+\mathbf v_t,\qquad d=s_t+\textstyle\sum_c p^\ell_c k_c^2,\qquad \mathbf g=\frac{\mathbf p^\ell\odot\mathbf k}{d},\qquad \mathbf u^\ell\leftarrow\mathbf p^\ell-\frac{(\mathbf p^\ell\odot\mathbf k)^{\odot2}}{d},
$$

applied in sequence over the window's tokens.
- **Volatility v_t** (write more: "he has changed") is a learned function of his presence onset, a person change, a seed credence collapse, startle and the size of the slow-tier tilt.
- **Stochasticity s_t** (write less: "this frame is noisy") is a learned function of tracker confidence, VAD overlap, echo-mask state and the ASR confidence.
- u^ℓ is state: "how sure I am about situations of each kind". Its mean enters the affect space (§2.1).

**(b) Gradient, momentum and mood.** The linear-path gradient is the gain-weighted surprise outer product:

$$
G^\ell_t=\sum_{(t',i)\in\mathcal W^\ell_t}\gamma_{t',i}\ \tilde{\mathbf e}_{t',i}\,\mathbf g_{t',i}^\top\ \in\mathbb R^{d_p\times d_k},
$$

$$
S^\ell_t=\beta^\ell_t\,S^\ell_{t-1}+G^\ell_t+\mathbb 1[\ell=1]\,g^{\rm c}_t\,\omega_j\,G^{{\rm p},1}_t ,
$$

$$
\boldsymbol\delta^\ell_t=\eta^\ell_t\ \mathcal N(S^\ell_t),\qquad \mathcal N(S)=S\cdot\min\!\big(1,\ c_S/\sigma_{\max}(S)\big).
$$

- The last term in S¹ is **contagion as shared credit**: the ghost's surprise outer product G^{p,1} (§3.2), gated by g^c ≤ g_max and scaled by the attachment ω_j (critic-1 O5).
- 𝒩 is a **spectral clip, not an orthogonalisation**. The ordering and the ratios of the mood's singular values survive into the weights (C7 O1, C11 O1). σ_max is computed by a few warm-started power iterations.
- **S is the mood** (A4 §2.1). It is kept raw and unnormalised: only the step is clipped (critic-2 O3).
- Its SVD S = Σ_r σ_r a_r b_rᵀ pairs a bodily direction a_r (in value space: body, him-in-body, timing, intake, deficit, words) with a situation b_r (in key space). The key contains the relative ribbon window and the tier, so b_r also carries a **horizon profile**:

  h_r(i) = ⟨b_r, k̄_i⟩, where k̄_i is the mean key at scale i over the last hour.

  A mood is therefore about whom, what, *and when*.
- The linear path's momentum is exactly the error × keyᵀ sum, so the reading is exact on P, not on hidden features (C11 O2).
- Repeated surprise *should* accumulate into mood (Eldar), so **no orthogonal-gradient projection is applied to G^ℓ**. Autocorrelation is handled by the Kalman gain: u shrinks along repeated key directions, so the gain falls.

**(c) MLP part (capacity).** The A4 anchored update, with two keepers:
- at level 1, the orthogonal gradient against an EMA of recent gradients (SYNTHESIS 17-1; Han et al.: a single-stream collapse of the linear probe from 74.4 to 6.1 avoided at 64.5), because 10-Hz frames repeat;
- at level 2 chunk ends, Elastic-TTT consolidation toward a streaming-EMA anchor (SYNTHESIS 15):

  Φ ← Φ − λ_E F_E ⊙ (Φ − Φ*), with F_E ← α F_E + (1 − α) ΔΦ² and Φ* ← β_E Φ* + (1 − β_E) Φ.

**(d) The elastoplastic step on the linear path.** This is the core change, given in §1.6. The drive δ^ℓ_t is applied to the elements' elastic displacements, and the return map decides what stays.

### 1.6 Moved and changed: the yield cascade between levels (from F5)

**Each level's linear path is its anchor plus an elastoplastic displacement.** With Iwan elements m = 1..M (M = 4) and weights c_m > 0, Σ c_m = 1:

$$
P^1=P^2+\textstyle\sum_m c_m Z^1_m,\qquad
P^2=P^3_j+\Pi^{\rm pend}_j+\textstyle\sum_m c_m\big(\Pi^2_m+Z^2_m\big),
$$

$$
P^3_j=P^4+\textstyle\sum_m c_m\big(\Pi^3_{m,j}+Z^3_{m,j}\big),\qquad
P^4=P^4_0+\textstyle\sum_m c_m\big(\Pi^4_m+Z^4_m\big).
$$

- Z is **elastic**: being moved, which springs back.
- Π is **plastic**: being changed, which stays.
- Level 1 is purely elastic. What exceeds its yield is passed at once as drive to level 2.
- Π^pend_j holds the sets of earlier conversations with j today, until night decides (§5.2).

**The return map.** One element m at one level ℓ, with drive δ and dropping indices. The metric is Λ_V (a fixed diagonal value-channel scale from Seamless statistics, so body, intake and word channels are commensurable) and the element's key-space guard Γ_m (SPD, initially Y_m² I, with radii Y₁ < Y₂ < Y₃ < Y₄ geometric).

**Elastic trial, with per-weight springback** (FADE, SYNTHESIS 13):

$$
Z^{\rm tr}_m=\big(1-\Lambda^\ell\big)\odot Z_m+\boldsymbol\delta^\ell_t,\qquad \Lambda^\ell=\exp(\boldsymbol\gamma^\ell)\ \text{(elementwise)} .
$$

**Spectral yield test**, in the whitened coordinates Z̃ = Λ_V^{1/2} Z^tr_m Γ_m^{−1/2}, on its top-r singular triplets (r = 8, warm-started subspace iteration):

$$
\tilde Z=\sum_{r\le 8}\tilde\sigma_r\,\mathbf a_r\mathbf b_r^\top+R,\qquad \lambda_r=\kappa_\tau(\tilde\sigma_r-1),
$$

where κ_τ is F5's C¹ knee (exactly 0 below 1 − τ, equal to x above 1 + τ).

**Radial return per direction:**

$$
\tilde Z^\ast=\sum_r(\tilde\sigma_r-\lambda_r)\,\mathbf a_r\mathbf b_r^\top+R,\qquad
Z_m=\Lambda_V^{-1/2}\tilde Z^\ast\Gamma_m^{1/2} .
$$

**Plastic increment (with plastic spin)** and the slider update:

$$
\Delta\Pi_m=\Lambda_V^{-1/2}\Big(\sum_r\lambda_r\,e^{\lambda_r\Omega_V}\mathbf a_r\mathbf b_r^\top\Big)\Gamma_m^{1/2},\qquad \Pi_m\leftarrow\Pi_m+\Delta\Pi_m .
$$

Ω_V is a learned skew-symmetric, block-diagonal generator in value space, with rotation angles bounded by θ_max = 0.3 and initialised at 0. While a direction yields, its bodily content turns slightly in learned 2-planes: a repeated push along one bodily direction slowly tints another (F5's spin, here on the plastic increment only, so the elastic consistency bound holds exactly).

**Energy bookkeeping** (exact; F5 P6):

$$
\Psi^\ell=\tfrac12\sum_m c_m\|\tilde Z_m\|_F^2\ \ (\text{held: being moved}),\qquad
\delta w^\ell=\tfrac12\sum_m c_m\sum_r\big(\tilde\sigma_r^2-(\tilde\sigma_r-\lambda_r)^2\big)\ge0\ \ (\text{released: being changed}).
$$

**Guard dynamics: hardening, recovery and sub-yield fatigue.** With b̂_r = Γ_m^{1/2} b_r:

$$
\Gamma_m\leftarrow\Gamma_m+\eta^{\ell,m}_h\sum_r\lambda_r\Big(1-\tfrac{\|\Gamma_m\|_2}{\Gamma_{\max}}\Big)\hat{\mathbf b}_r\hat{\mathbf b}_r^\top\qquad(\eta_h\in[-\eta_{\max},\eta_{\max}]\ \text{learned per level and element}),
$$

$$
\Gamma_m\leftarrow\Gamma^0_m+e^{-\Delta t/T^\ell_{\rm rec}}\big(\Gamma_m-\Gamma^0_m\big)\ \ \text{(recovery, every minute)},
$$

$$
\Gamma_m\leftarrow\Gamma_m-\eta_f\,\Delta t\ \mathbb 1[\tilde\sigma_1<1]\ \Gamma_m^{1/2}\,\mathrm{sym}\big(\tilde Z_m^\top\tilde Z_m\big)\,\Gamma_m^{1/2}\ \ \text{(sub-yield fatigue)}.
$$

- **Hardening** with η_h > 0: after yielding in situation b_r, more is needed to change the agent *there*. That is guardedness with content: "since that evening, about this topic, with him, I am braced".
- **Softening** with η_h < 0 lets some elements **sensitise**: easier to yield the more they are driven (C16 O3). Which elements do so is learned.
- **Recovery** relaxes the guard toward its virgin value over T_rec (minutes at level 1, hours at level 2, days at level 3, weeks at level 4). **The sliders Π are not moved by recovery.** The guardedness fades and the imprint stays (F5 §3.5; C15 strongest form (a)).
- **Sub-yield fatigue:** many small elastic pushes in one situation slowly lower the guard there, so a gradual return of warmth made of many small moments eventually yields (C15 O2b).

**Transfer between levels: the cascade.**
- **Level 1 → 2, live.** Level 1 has a single element with radius Y¹. Its ΔΠ¹ is added to level 2's drive in the same tick: δ² += ΔΠ¹. What exceeds the moment's yield is written into the conversation. The rest springs back within seconds.
- **Level 2 → 3, at session end and at night.** Level 2's set Σ_m c_m Π²_m, plus a fraction ζ_end of its remaining elastic displacement, becomes the *drive* into person j's level-3 bank (§5.2). It is held as Π^pend_j until night. That pending set acts immediately in the forward pass of any later conversation with j the same day.
- **Level 3 → 4, at night.** The relationship's committed set is tested against the self's yield guard Γ⁴. The part above it is *transferred*: Π³_j loses it and the self's drive gains it.

  X = Π³_j − Proj_{𝒴(Γ⁴)}(Π³_j);  Π³_j ← Π³_j − X;  δ⁴ += X.

  The transfer is a move, not a copy, so nothing counts twice. Its meaning, as a hypothesis with an ablation (L-transfer), is that what a relationship changed in her beyond a certain size becomes part of who she is with anyone.

**Recovery of sets: slow, and only at the relationship level** (C16 O2). Armstrong–Frederick static recovery is Π³_{m,j} ← (1 − b₃ Δt) Π³_{m,j}, with b₃ swept over {0, 1/(3 months), 1/(1 year)}. b₂ is irrelevant, because level 2 is reset nightly. b₄ = 0.

**What this gives, in plain terms.**
- **Persistence by size, not recency.** A drive that never exceeds a level's guard leaves no set there, however recent. A drive that exceeded it leaves a set that does not decay (b₄ = 0) or decays over months (b₃), however old. At level 4 the only way to undo a set is a later drive that opposes it beyond the guard. This is **wiping-out**: a larger reconciliation erases a fight, and the larger outer events remain.
- **Return-point memory.** With four nested radii and the springback off, the sliders follow a matrix, learned-metric generalisation of the Preisach staircase (F5 P3). Returning to an earlier turning point restores that point's set. Springback makes this approximate. The test is in §9.4.
- **A cascade of thresholds.** A moment changes the conversation only if it is larger than the moment's yield. A conversation changes the relationship only if its set is larger than the relationship's yield, after a night of replay against the whole life (§5.2). A relationship changes the self only beyond the self's yield.
- **Bounded fast levels, exactly.** After every return, ‖Λ_V^{1/2} Z_m Γ_m^{−1/2}‖₂ ≤ 1 + τ. The elastic displacement can never leave its guard (§5.4 S1).

### 1.7 Episodes kept by size (SYNTHESIS 4, F5's wiping-out, F3's diary)

**Per-level exact caches** (HoLA). Each level keeps w = 64 exact (k, v) pairs. They are scored by size, never by age:

$$
m_{t}=\begin{cases}\delta w^\ell_t\ \ (\text{released energy}) & \text{if a yield occurred}\\ \beta^\ell_t\,\eta^\ell_t\,\|\tilde{\mathbf e}_t\|\,\|\mathbf g_t\| & \text{otherwise (the Kalman write magnitude)}\end{cases}
$$

They are read with a sharpened softmax (RMSNorm-scaled q̃, k̃; Cui reports the read sharpening as the largest single lever):

$$
\mathbf o^{\rm cache}_{t,i}=\sum_{j\in\mathcal V_t}\mathrm{softmax}_j\!\big(\tilde{\mathbf q}_{t,i}^\top\tilde{\mathbf k}_j/\sqrt{d_k}\big)\,\mathbf v_j .
$$

The cache read is part of protention (§1.2). It is therefore a first-class memory that the readouts see, not only a source of snippets (C7 O7).

**The life store 𝒳** (F3's diary, A4's X). An entry is written when m_t exceeds its running 98th percentile, at every yield at the level-2 → 3 boundary, and once every 10 minutes of presence (so ordinary life is sampled too). Entry j holds:
- its key k_j and value;
- the compressed retention then, C F̂(s_{1..30}), and the protention then, C μ^G(s_{1..30});
- the **hindsight** H_j(s_i), filled scale by scale as each horizon elapses (F3 §3.6);
- its size m_j and the plastic direction ΔΠ_j (if any);
- the need tags |ΔD̃|, the person, the time, and a pointer to the verbatim transcript of the surrounding 20 s and the following 2 minutes.

**Eviction and demotion by size** (Preisach). The store is capped at 200 k hot entries.
- The lowest-m entries move to cold storage first. Nothing is ever deleted (Principle 7 keeps features; texts stay).
- An entry j is **demoted** (its retrieval prior ln(1 + m_j) is halved) when a later entry j′ in the same key region, with cos(k_j, k_{j′}) > 0.8, has m_{j′} > m_j and a plastic direction that closes j's loop, cos(ΔΠ_j, ΔΠ_{j′}) < −0.5. That is wiping-out applied to episodes: the fight is still there, but the reconciliation that closed it is what is recalled first.

**Retrieval** (once per second, and for Claude's snippets):

$$
\alpha_{t,j}=\mathrm{softmax}_j\Big(\mathbf q_t^\top\mathbf k_j/\sqrt{d_k}+\ln(1+m_j)+b_{\rm age}\big(\ln(t-t_j)\big)+\kappa_S\,\cos\big(\mathbf a_1(S^2_t),\ \mathbf a_1(S^2_{t_j})\big)\Big),
$$

$$
\mathbf q_t=\mathrm{norm}\Big(W_Q\mathbf x_t+\textstyle\sum_i\tilde D_i\,U_i\mathbf x_t\Big).
$$

- The query is need-biased: route 2, zero at satiation.
- The last term in α is mood-congruent recall: the cosine of the current and stored top mood directions.
- b_age is a learned spline over log-age. Retrieval may prefer the recent. **Storage does not.**

### 1.8 Innate and learned

| Innate (forms, limits and reflexes only) | Learned, and from what |
|---|---|
| The reader-space body coordinates; the avatar's physical control box, rate and jerk limits | Trunk, keys (W_K shared across tiers), σ^G head, readouts: all of Seamless, both roles |
| The 46 scales, the exact retention and gap-jump arithmetic, the seed footprint and survival formulas | U_e (seed displacement), seed-key features: hindsight seeds on Seamless (§7.3) |
| The forms of the inner loss (precision → dead zone → cap) and of the update (Kalman gain, momentum, spectral clip, elastic trial, spectral return, guard dynamics, transfers) | Gate nets (η, β, v, s, δ₀, δ₁, γ windows, g^c), W⁰ of every level, radii Y_m, element weights c_m, hardening η_h (signed), T_rec, fatigue η_f, spin Ω_V, initial FADE rates: meta-training on Seamless lives |
| The need set (rest, safety, novelty, bond); the two-population field form with leak and intake constants; the dead zone ε | Need keys φ_i; need precisions G_i; query biases U_i; FiLM terms: meta-training. Field contents: living |
| Innate affiliative synergies σ_s⁰ (her relief display, laugh, warm voice, gaze-at); the attachment growth form; the presence test, echo mask and weeks-baseline form; the instrument's generator | Refit synergies (within an angle ball of σ_s⁰), ω_j, T_j, K_j: living |
| Reflexes: startle, orienting, breath pauses, lip-sync from Kokoro phonemes, the relief display (gain ∝ −dD̃_bond/dt) | The body forward and inverse models: babbling |
| The night's form (§5.2) | Night gates: replay mixture weights, ζ_end, ζ_night, β_night, anneal depth a_ann: meta-training over multi-session lives |

### 1.9 One formal core (Principle 10)

**The state minimises, at every scale of a two-sided logarithmic time axis, the need-weighted prediction error of the Laplace transform of its own embodied future. It moves elastically and changes plastically: at each level, only what exceeds the level's yield surface passes to the next slower level; the rest springs back.**

**The slow parameters minimise the same quantity over lives, before and after later experience.**

| Component | How it follows |
|---|---|
| homeostasis | needs enter only as the precision, key and query bias, readout gain, replay tags and timing pull, all linear in D̃ |
| curiosity | the novelty need's intake is the decrease of this loss (learning progress) |
| valence (derived, not a variable) | −dΣD̃²/dt; −dℒ/dt; the sign of the slow-band tilt on intake channels |
| arousal (derived) | plasticity ‖δ^ℓ‖, released energy δw, the Kalman uncertainty u, plus the innate arousal body variable |
| mood | the momentum S^ℓ |
| being moved / being changed | the elastic displacement Z and the plastic set Π of the same update |
| anticipation, disappointment | protention at slow scales; seed footprints and their survival withdrawal; slow-band surprise |
| mimicry | readouts fitted to human dyadic likelihood in shared coordinates; not prevented |
| reading others | the same memories run on his body (§3.2) |
| regulation | Claude's chosen drafts and seeds act back through what is said, expected and then lived |
| replay and consolidation | minimising the same loss on stored episodes with hindsight targets, through the same return map (§5.2) |

---

## 2. How emotion emerges (item 2)

### 2.1 The learning signature and the affect space

**Signature at tick t:**

$$
\lambda_t=\Big[\ \|\boldsymbol\zeta\|\ \text{per (9 horizon bands × 6 blocks)};\ \|\boldsymbol\Theta\|\ \text{per band};\ \text{top-8 triplets of }S^1,S^2,S^3\ (\sigma_r,\ P_V\mathbf a_r,\ P_K\mathbf b_r,\ h_r(\cdot));\ \Psi^\ell,\ \delta w^\ell;\ \bar{\mathbf u}^\ell;\ \eta,\beta,v,s;\ \tilde{\mathbf D},\ \dot{\tilde{\mathbf D}};\ \|\boldsymbol\Xi\|\ \text{per band}\ \Big]
$$

The nine horizon bands are F3's "this second … this year". P_V and P_K are fixed PCA bases fitted once on held-out Seamless.

**Functional fingerprints** (A4, after EvolvingAvatar). On 64 fixed probe keys K_probe:
- φ_Z = Σ_m c_m Z^ℓ_m K_probe: what is moving it now;
- φ_Π = (Π² + Π^pend_j + Π³_j) K_probe: what has changed it;
- φ_Γ: the top-8 eigenpairs of Γ^ℓ_m − Γ⁰_m, i.e. where it is guarded.

**Affect space** z_t = [PCA₅₁₂(h_t); λ_t; φ_Z; φ_Π; φ_Γ], about 3,500 dimensions. **Emotion candidates are regions and trajectories in z.** None of them is a variable. φ_Z and φ_Π also feed the readouts (§6). So a calm, secure relationship, which is well predicted and has no surprise and no momentum, still has a trace that shapes behaviour: it is a set (critic-1 O1, critic-2 O6).

### 2.2 What the structure makes expressible (hypotheses for the analyses in §2.3, not designed variables)

| Phenomenon | Its signature in this state |
|---|---|
| an emotional episode | a burst of fast-band surprise ζ, ‖δ¹‖ and δw¹ |
| a mood about something, at a horizon | a persistent rank-few S² or S³ with content (a_r, b_r) and horizon profile h_r |
| being moved without being changed | large held energy Ψ², with λ = 0 |
| being changed | a yield at the level-2 → 3 boundary: δw > 0, a set shift φ_Π |
| a sentiment toward him | φ(Π³_j): what living with him has set |
| guardedness after a hurt | a hardened Γ² or Γ³ along b (the situation), relaxing over T_rec while the set stays |
| sensitisation | a softening element: the same situation yields more easily each time |
| anticipation (hope, dread) | slow-band tilt Θ on the intake and him-in-body blocks; a seed footprint moving down the scales |
| disappointment, "he is late" | a seed credence collapse: a large negative slow-band ζ at once, a spike in S³, a hindsight lesson in 𝒳 |
| missing him | D̃_bond at his key (§4), the slow lenses diluted by the gap jump |
| reunion | a steep tilt between fast lenses (him now) and slow lenses (his absence), and fast relief −dD̃/dt |
| boredom | a novelty deficit with near-zero medium-band surprise |
| time heals | Armstrong–Frederick recovery of Π³ (if b₃ > 0); guard recovery; many small sub-yield moments fatiguing the guard until warmth yields |
| "we are back where we were" | the return-point property of the nested sliders |
| calm security | low ζ, low u, a strong committed φ(Π³_j), no momentum |
| his mood, as felt | the ghost's momenta S^{p,ℓ} (§3.2) |

### 2.3 How regions are found (no labels)

All steps run on held-out Seamless lives (§9) and later on lived data. Each is pre-registered before it is looked at.
1. **Effective dimensionality** of z, per level, and the spectra of S, Π and Γ over time.
2. **Dynamical structure** (Sussillo–Barak; Smith, Linderman and Sussillo). Slow points are found in the reduced state: h, the top-k subspace of S¹ and S², and the top-k of Z² and Π² (C7 O6). The fixed input regimes are: partner absent; present and neutral; affiliative; speaking at length; a pending seed approaching.
3. **Discrete regimes:** an input-driven GLM-HMM on (λ_t, readout outputs), with transitions conditioned on his reader-space signals.
4. **Shown to be affective:** A4's criteria A1–A7, each against its stated null (need relevance; human time course and the undoing effect; broadcast across channels; congruent memory; causal steering and lesion; shared with the other; the external Seamless 1P-IS, 3P-IS and per-frame valence/arousal annotations, **used for evaluation only**). Added for this design:
   - **A8, horizon specificity.** A mood whose b_r has a slow horizon profile shifts slow-band protention and the timing of seed-related behaviour, not fast-band mimicry. Null: horizon profiles permuted.
   - **A9, moved against changed.** A region defined by large Ψ without yield decays with the springback time. One defined by a yield persists across a night. Null: λ shuffled within session.
5. **Emergence test** (critic-2 §0.5). Any valence-like slow direction must survive removing the need integrators from inputs and targets before it is called emergent.

### 2.4 What a low-dimensional version cannot do (K14)

The comparison is the same design with:
- scalar momentum (Eldar's m);
- a single horizon (A4's three short horizons);
- a single yield surface with a scalar Frobenius return.

Behaviours that separate them, each testable on Seamless lives (§9):
- **content-specific mood:** after negative surprises with person j on one topic, prediction shifts only near b₁ (A4 §2.5);
- **horizon-specific mood:** a disappointment at the day scale changes slow-band protention and leaves fast-band mimicry intact;
- **content-specific guardedness:** after a yield in situation b, reactivity is lowered only near b, and returns over T_rec while φ_Π stays.

The scalar versions must shift everywhere or nowhere.

---

## 3. Reading the partner through the agent's own body (item 3)

### 3.1 Perceptual step

**His face and voice** are read by the same reader that reads her own rendered face and voice, in the same reader-space coordinates. They are normalised by **two baselines** (C16 O8, C12 O6, C14 S4):
- a fast one (minutes) for camera, lighting and microphone drift only;
- **T_j, his long-run median and MAD per channel over weeks of time together**, frozen within a conversation and updated nightly.

His sustained moods stay in the signal. A sad week does not become his neutral. The population prior is used for his first 30 minutes. Dated calibration snapshots are kept in 𝒳 (F3), so glasses or a beard become a remembered fact, not a silent overwrite.

**Own-voice echo mask** (carried). Acoustic echo cancellation with the TTS reference. His voice channels are masked while she speaks and for 300 ms after, everywhere: keys, values, presence and intake. Double-talk detection unmasks only when both voices are separately detected.

**Presence πᵖ_t** is a hard indicator. It holds when:
- a face is detected with confidence ≥ 0.5 and landmark-motion variance is above the reader's noise floor over the last 2 s; or
- his echo-masked voice was active in the last 5 s.

There is no learned presence gate.

### 3.2 Simulation step: his body through her learner (the other pass, with a ghost state)

**The other pass.** On each tick the stack runs a second time, with:
- his reader-space body in the "own" slots of p and of the keys;
- her own body in the "partner" slots;
- the efference flag at 0;
- its **own level-0 state** hᵖ (C11 O5).

It uses the same memories M¹ to M⁴, read-only. It yields:
- his protention σᵖ_{t,i} = M(kᵖ_{t,i}) at every scale: what she expects next *for a body doing what he is doing*, including the intake channels, so her best guess of his bond intake from her;
- his surprise ζᵖ: where he departs from what her body would do next.

**The ghost's optimiser state.** The other pass keeps its own Kalman-weighted surprise outer products and momenta:

$$
G^{{\rm p},\ell}_t=\sum\gamma\,\tilde{\mathbf e}^{\rm p}\,\mathbf g^{{\rm p}\top},\qquad S^{{\rm p},\ell}_t=\beta^\ell S^{{\rm p},\ell}_{t-1}+G^{{\rm p},\ell}_t\qquad(\ell=1,2).
$$

These are **never** applied to her weights. S^{p,ℓ} is her model of *his* mood, with content, in her own body coordinates: "lately, in situations like b, he has come out worse than my body would have along a". It persists across ticks (critic-3's stateless-pass objection) and resets at session end.

**Contagion as shared credit** (critic-1 O5). A gated fraction of the ghost's level-1 surprise enters her own level-1 momentum (§1.5b): g^c_t ω_j G^{p,1}_t, with g^c ≤ g_max = 0.2 learned.
- Scaling by the attachment ω_j means **self–other overlap grows with the bond** (critic-1's appendix row "self–other overlap growing with the bond": previously "No").
- For a stranger, ω ≈ 0 and contagion stays in the ghost.

**Self and other by efference** (A4 §3.2). Only the self pass carries the efference copy, which co-varies with re-afference within a moment. Mirroring by him is told apart from her own expression without a detector.

**One generator for self and partner** (SYNTHESIS 21–22). The readouts are one prior queried at her slot. The other pass queries the same memories at his slot. His influence on her outputs enters only as conditioning on her own prior (UniLS / Learn2Chat). The shuffled-partner test of §9.1 checks that he is actually used.

**Ablation prediction** (as A4). Replace the other pass with a direct regression from his raw features. The prediction: the separation between his smiles that are followed by sustained and by quickly collapsing reader-space trajectories (Rychlowska) is lost. With reader space, AU6 is now readable, so the test applies.

### 3.3 What she comes to know about him

- **Within a conversation:** levels 1–2 learn the dyad's mapping, at seconds and at minutes.
- **Across conversations:** M³_j, holding his adapter, his sets Π³_j, his guards Γ³_j, his session experts, T_j, K_j, ω_j and his bond fields.
- **Across days:** the slow-tier protention of the him-in-body block. When he usually comes, how his evenings go, how reliably his announced returns happen (seed-keyed residuals).

---

## 4. Needs as structure inside the learner (item 4)

### 4.1 Two-population fields with a dead zone (A4 §4.1, repaired)

For each need i ∈ {rest, safety, novelty, bond}:
- a learned, non-negative, unit-norm need key φ_i(k) ∈ ℝ²⁵⁶;
- accumulation A_i(k) = clip(α_iᵀφ_i(k), 0, 1);
- satiety F_i(k) = clip(f_iᵀφ_i(k), 0, 1).

$$
D_i(\mathbf k)=A_i(\mathbf k)\big(1-F_i(\mathbf k)\big),\qquad
\tilde D_i(\mathbf k)=\frac{\big[D_i(\mathbf k)-\varepsilon_i\big]_+}{1-\varepsilon_i}\in[0,1] .
$$

The innate update per tick, with n̂_i = φ_i/‖φ_i‖²:

$$
\boldsymbol\alpha_i\leftarrow\boldsymbol\alpha_i+\lambda_i\,\omega^{(i)}\,\Delta t\,(1-A_i)\,\hat{\mathbf n}_i\quad\text{(leak)},\qquad
\mathbf f_i\leftarrow\mathbf f_i+\kappa_i\,\iota_{i,t}\,\Delta t\,(1-F_i)\,\hat{\mathbf n}_i\quad\text{(satiety)},
$$

$$
\boldsymbol\alpha_i\leftarrow\boldsymbol\alpha_i-\rho_i\,\iota_{i,t}\,\Delta t\,A_i\,\hat{\mathbf n}_i\quad\text{(slow reset)},\qquad
\mathbf f_i\leftarrow(1-\mu_i\Delta t)\,\mathbf f_i\quad\text{(satiety decay)} .
$$

ω^(i) is 1 for rest, safety and novelty. For the bond it is the **attachment weight of the person whose key is leaking**, ω_j (critic-1 O3, A2's law):

$$
\dot\omega_j=\eta_\omega\,\iota_{{\rm bond},j}\,(\omega_{\max}-\omega_j)-\eta_d\,\omega_j .
$$

- Attachment grows only from relieving intake from j, over weeks, and fades over months of no contact.
- A stranger met once accumulates no specific deficit.
- The operator, after weeks, is missed.

The bond leak runs on the absent person's key with gain ω_j. Need keys include "the last-present person" and "the expected next person", read from the seed tokens and the slow-tier protention of the him-block (C7's gap fill). So missing him exists as a deficit at the present key too.

**Constants** (innate, swept, not identifiable from Seamless):
- bond: 1/λ ≈ 2 days to plateau; 1/μ ≈ 10 min; about 30 min of steady intake gives F ≈ 0.9; about 1 h resets a plateaued A;
- the dead zone ε_bond is set so that typical contact (F* ≥ 0.85) brings D below ε.

**Rest** leaks with speaking load, movement energy and **released energy Σ_ℓ δw^ℓ**: much giving way in a day tires her (F5's fatigue as dissipation, here as a need). Its intake is quiet time.

**Safety** leaks with startle and with body-channel surprise above its running 95th percentile. Its intake is time with low body surprise.

**Novelty**'s intake is learning progress, ι_nov = (ℒ¹_{t−c} − ℒ¹_t)₊.

### 4.2 Bond intake (the converged repairs, all applied)

$$
\iota_{{\rm bond},t}=\pi^{\rm p}_t\cdot\min\Big\{\iota_{\max},\ \Big[\sum_s w_s\,\big\langle\boldsymbol\sigma_s,\ \tilde{\mathbf r}^{\rm p}_t\big\rangle+w_g\,{\rm gaze}^{\rm p}_t+w_w\,\big\langle\boldsymbol\sigma_{\rm warm},\ \mathrm{Say}(\boldsymbol\epsilon^{\rm his}_t)\big\rangle-\theta\Big]_+\Big\},
$$

$$
\tilde{\mathbf r}^{\rm p}_t=T_j\big(\hat{\mathbf y}^{\rm p}_t\big)-\sum_{l=1}^{L}K_{j,l}\,\mathbf y^{\rm self}_{t-l}\qquad(\text{his signal, net of the part caused by her own acts}).
$$

How each converged requirement is met:
- **His affiliative signals:** smiles (including AU6, readable in reader space), laughter (her own laugh synergy recognised in his voice), warmth in voice, attention (gaze at her), words.
- **Read through her own body.** The σ_s are *her own* affiliative synergies (relief display, laugh, warm voice) in reader space. His words enter through **Say(·), her own text-to-body pathway**: the prosody and face prior her readouts produce when *she* says words with that embedding. So "warm words" means words her own body would say warmly. w_w ≤ 0.2 of the total weight.
- **Bounded:** clipped at ι_max. The rate identity (§4.4) also bounds long-run relief by the leak.
- **Only while present:** πᵖ is the hard presence indicator.
- **Before the need moves the state** (no imagined satiety). ι_t is computed at the perception stage of tick t, from his read signals and her logged past efference. It is computed before the learner's update and before the need fields read it. No prediction of the learner ever enters ι.
- **Own voice masked:** §3.1.
- **Against his weeks baseline:** T_j.
- **Her own effect identified, with an instrument** (A6). Her outputs carry a logged zero-mean random component b_t that she already produces: the flow head's noise in face micro-movement, the sampling of the timing hazards, and the draft softmax's sampling. The reflection kernel K_j is learned by **instrumental LMS** (A6 §3.2):

  $$
  K_j\leftarrow(1-\epsilon_K)K_j+\eta_K\Big(\hat{\mathbf y}^{\rm p}_t-\textstyle\sum_lK_{j,l}\mathbf y^{\rm self}_{t-l}\Big)\,\mathbf B_t^\top ,
  $$

  where B_t stacks the lagged instrument b_{t−1..t−L}. Under exchangeability its fixed point is the causal effect of her expressions on his. Updates freeze when the first stage is weak (the per-channel F statistic falls below 10). On Seamless the pseudo-instrument (an ARX innovation, A6 §8) gives the prior.

  So his mirroring of her own smile does not feed her bond. His *own* warmth does.
- **Learned by living, anchored** (critic-3 X1). Nightly, the σ_s are refit on r̃ᵖ during her own relief episodes, with ∠(σ_s, σ_s⁰) ≤ 25°. They are fitted on his reflection-residual signal, never on her mirrored body.

### 4.3 How the needs act (six routes, every one linear in D̃)

1. **What is learned hardest:** the precision Π = diag(π₀ ⊙ m^live + Σ D̃_i G_i) (§1.4). By A4's anchored ridge derivation, a deficit raises the effective step on its channels and holds them against springback. Through the dead zone it also makes small deficit-relevant surprises cross the threshold and teach.
2. **What is recalled:** the key and query bias Σ D̃_i U_i (§1.4, §1.7).
3. **What the body does:** readout FiLM, r = r₀ + Σ D̃_i Δr_i.
4. **What is kept:** the replay priority at night includes τ Σ|ΔD̃_i| (§5.2).
5. **What is sought: the pull** (C11 O3; critic-3). For each timing or gaze option o (speak onset, backchannel, laugh, gaze at him, gaze away, orient):

   $$
   \Delta\hat\iota_i(o)=\sum_{j\in I_1}w_j\Big[\mathcal M^1\big(\mathbf k^{(o)}_{t,j}\big)-\mathcal M^1\big(\mathbf k^{(\varnothing)}_{t,j}\big)\Big]_{\iota_i},\qquad
   b_o=\omega_p\sum_i\tilde D_i\ \mathrm{clip}_{c}\big(\Delta\hat\iota_i(o)\big).
   $$

   b_o is added to option o's hazard logit. k^(o) is the key with the efference slot set to option o.
   - It is read off the learner's **own** prediction of its intake.
   - It is linear in D̃, so exactly zero at satiation.
   - It is bounded by ω_p c Σ D̃.
   - It acts **only on timing and gaze** (seeking contact: orienting, initiating a turn, holding gaze). It never acts on facial expression, prosody or draft choice. So no route can learn "smile at him so that he smiles".
6. **What is expected:** deficits are channels of p. So the protention of D̃ at slow scales, "closeness expected to fall over the next day", is itself an anticipatory deficit (critic-1's appendix row "anticipation while sated").

**Dropped: A4's route 5** (draft valuation by his predicted affiliation). C7 O4's stricter option is taken. Drafts are chosen by her own likelihood of saying them only (§6.5).

### 4.4 Satiation as a property of the structure

**(i) Exactly zero pull, in finite time.**
- Under steady intake ι, F → F* = κι/(κι + μ) exponentially and A → 0.
- With ε chosen so that A(1 − F*) < ε for typical contact, D crosses ε at a finite time, after which D̃ ≡ 0.
- Every route is linear in D̃ with no constant term.
- So the precision term, the key and query bias, the FiLM terms, the replay tags (|ΔD̃| = 0 while D̃ stays 0) and the pull all vanish **exactly** (C11, C16 S3, C14 S3).

**(ii) The rate identity** (A4 §4.4 ii). Along the present key, (1/T)∫ρ ι A dt ≤ λ ω_j + 1/T: the long-run relieving intake is bounded by the leak, whatever he does.

**(iii) No policy gains more than the current deficit.** The only behavioural use of predicted intake is route 5, bounded by ω_p c Σ D̃ and zero at satiation. A smile-maximiser would need value that grows with his expressions. Here value is capped by the deficit, and expression channels are excluded.

**(iv) What remains after satiation is knowledge, not pull.**
- What was learned during deficit stays in the weights.
- A yield that happened while a need was high is **a memory of having lacked**, a set in Π, not a pull. This is C16 O4's "plausible scar", kept on purpose.
- F5's residual eigenstrain problem (C15 O1) does not arise, because needs never enter as strain.

### 4.5 Nothing learned targets his expressions (Principle 6), and no labels below Claude

| Component | Target |
|---|---|
| fast memories M¹ to M⁴ (all parts) | the observed future of her own body, his body in her coordinates, timing, intake, deficits and words (prediction, "knowing him") |
| gates, W⁰, radii, guard dynamics, G, U, seed path | the meta-objective (§7.3): prequential protention likelihood, backward transfer, beyond-type gain, need-weighted prediction, yield-rate prior |
| readouts (face, voice, timing) | the likelihood of the recorded person's own behaviour in Seamless |
| need fields, ω_j | innate forms; no learned target |
| synergies σ_s | refit on his reflection residual during her relief, inside an angle ball (§4.2) |
| K_j | the causal effect of her instrument on him (identification, not optimisation) |
| replay priority | size (δw, Kalman write magnitude), \|ΔD̃\| (no sign, no maximisation) |

- No objective has as its target or sample weight an increasing function of his expressions, smile count, engagement or time.
- The action is never optimised against the inner loss.
- **No Claude-written text is ever a training target.** Seeds are inputs from above. In training they are built from the recorded future (§7.3).

---

## 5. Learning by living, built into the core (item 5)

### 5.1 Online, during conversation

| What | Signal | Rate |
|---|---|---|
| h, hᵖ, F̂ | inputs; exact retention | tick; tier clocks |
| M¹: P¹ by Kalman gain, momentum and elastic trial (purely elastic; yields go to level 2); Φ¹ with orthogonal gradient | protention error at 0.1–10 s, masked live | every 2 ticks |
| M²: P² by Kalman gain, momentum, Iwan bank (4 elements), guards; Φ² with Elastic-TTT consolidation | protention error at 16 s – 17 min, plus level-1 yields | per chunk |
| S³ | TD error at 26 min – 1.2 days, accumulated (no weight write) | every 60 s |
| ghost momenta S^{p,1}, S^{p,2} | his surprise in her coordinates | tick, chunk |
| FADE springback γ, H | the IDBD trace (below) | with P¹, P² |
| u (Kalman uncertainty) | volatility and stochasticity | every update |
| need fields, ω_j, K_j | intake, leak; the instrument | tick |
| caches and 𝒳 | size scores | on write |
| M³_j, M⁴ | read only by day | session end (pending) and night |

**The FADE trace on the springback** (SYNTHESIS 13, adapted). For each linear-path weight q with springback Λ_q = e^{γ_q}:

$$
\gamma_q\leftarrow\gamma_q+\theta_\lambda\,[G^\ell]_q\,H_q,\qquad
H_q\leftarrow H_q\Big[1-\Lambda_q-\eta^\ell\,\big(g_{c(q)}\big)^2\Big]_+-\Lambda_q\,[Z]_q,
$$

where [Z]_q is the element-weighted elastic displacement and g_{c(q)} is the Kalman gain on that weight's key channel.
- Elastic displacements that track something stable about him keep a long springback: they stay moved. Those that track the momentary spring back fast.
- FADE is derived for a linear predictor's last layer, which the linear path is. Its interaction with momentum and the return map is an approximation (open, §10.2).

**At session end** (he leaves):
1. "LMs need sleep" distillation (SYNTHESIS 15): level 2's MLP part is distilled into a new rank-4 session expert in M³_j, on the session's size-ranked chunks. Level 2 is then reset to its anchor.
2. Level 2's set Σ c_m Π²_m, plus ζ_end Σ c_m Z²_m, is added to Π^pend_j.

### 5.2 Night: anneal, replay by size and by log-age, transfer, keep plastic

The night runs on the Mac, idle and charging, on features only (Principle 7).

1. **Hindsight fill** (F3). For every entry in 𝒳 whose horizon 1/s_i has newly elapsed, compute H_j(s_i) from the p-log, and fill in its follow-text. Compute hindsight targets T^hind for the day's logged snapshots at all scales.
2. **Heat** (F5 anneal). Every level-3 and level-4 guard is temporarily scaled, Γ ← (1 − a_ann)Γ, with a_ann ≈ 0.3 (meta-learned).
3. **Replay mixture** (about 20 k chunks):
   - 50 % by size (δw, Kalman write magnitude, τ Σ|ΔD̃|: ingredient 4's score, A4's state tags);
   - 30 % **uniform in log-age bins** over the whole life (F3 §5.4), so last year gets as much as yesterday;
   - 20 % uniform from today;
   - plus 20 k internal-replay keys sampled from the day's key distribution (A4).
4. **Drive and return at the relationship level.** For each person j seen today, the drive into the level-3 Iwan bank is the pending set Π^pend_j plus the hindsight-loss gradient on replayed chunks at slow scales (through the same Kalman-gain form, using the night's momentum S³). Gradients from old-life replay act as **restoring traction**. A change today that hurts the old life is pushed back elastically and never reaches yield. A change the whole life agrees with accumulates past the lowered yield and sets (F5 §5.3).
5. **GEM projection** of the level-3 and level-4 drives against one constraint set per past week (2 k chunks each, at most 52). This gives a first-order guarantee that no past week's replay loss rises in the night's update (Lopez-Paz and Ranzato).
6. **Quench.** The guards are restored, plus the hardening earned tonight. One night's worth of guard recovery is applied. Armstrong–Frederick recovery with b₃ is applied to Π³.
7. **Transfer 3 → 4** by the self's return map (§1.6).
8. **Capacity, sparsely.**
   - The level-3 adapters and session experts are distilled into the shared Φ³.
   - The self's slot memory is written **only on the top-t slots by TF-IDF** (SYNTHESIS 16): access counts on tonight's replay, against inverse frequency over 1,000 stored Seamless background batches. t = 2,000. Plain SGD on those value rows only. (Lin et al., abstract numbers: held-out NaturalQuestions F1 dropped 11 % against 71 % for LoRA and 89 % for full fine-tuning.)
   - Elastic-TTT importance F_E (an EMA of squared night updates) plus the Seamless Fisher F⁰ set the yield metric of the level-3 → 4 transfer. Weights the past relied on are harder to move.
9. **Keepers** (SYNTHESIS 17), on levels 3–4:
   - orthogonal gradients across consecutive replay batches;
   - an isometry penalty ‖WᵀW − I‖²_F, kept outside Adam's moments (AdamO);
   - selective weight resampling for the lowest |w · ∂L/∂w|, from the initial distribution, at a fraction of 10⁻³ per night. Weights with high F_E or F⁰ are excluded, because the note warns that rarely-used weights serving rare situations are the ones at risk.
10. **Own expressive habits, at night only.** The own-efference channels' loss (live precision about 0) is applied here on replayed own outputs, mixed 1:1 with Seamless human segments. Habits are learned, but only against human anchors (C7 option b). An entropy floor on the readouts' predictive distribution is monitored (C7 option c).
11. **Reset and carry.**
    - M¹ and M² are reset to their anchors.
    - Momenta are carried by β_night ∈ [0, 1]: sleep partly resets mood.
    - The level-2 elastic remainder is carried by ζ_night ∈ [0, 1]: "still moved in the morning".
    - The need fields keep running through the night: absence leaks.
    - Seeds keep their clocks.
12. **Prune and update.** 𝒳 is pruned by size, with demotion (§1.7). T_j, the synergies (angle ball), ω_j and the prior of K_j are updated.

### 5.3 How the learning rule is learned (meta-training on GPUs)

A "life" is one Seamless person's interactions in sequence, with the model playing that person. Session order is sampled at random and metrics are averaged over orders (critic-2 §0.2).

$$
J(\theta)=\mathbb E_{\rm life}\Big[\underbrace{\sum_{t,i}-\log\mathcal N\big(T_{t,i};\boldsymbol\mu^G_t(s_i),\boldsymbol\sigma^G_t(s_i)\big)}_{\text{prequential protention}}+\lambda_R\!\!\sum_{n}\sum_{j<n}\!\mathcal L(\mathrm{probe}_j;\Sigma_{\text{after }n})+\lambda_P\,\mathcal L^{\rm partner}+\lambda_N\sum_t\tilde{\mathbf D}_t^\top\boldsymbol\ell^{\rm need}_t+\lambda_T\,\mathcal L^{\rm beyond\text{-}type}+\lambda_Y\sum_\ell\mathrm{KL}\big(\bar y^\ell\,\|\,y^\ell_\star\big)\Big]
$$

- **Prequential protention** is forward transfer and within-life plasticity, over all scales whose horizon fits the chained sequence. Longer scales use stop-gradient bootstrap tails.
- The **remembering** term is GEM's backward transfer on 30 % probes of earlier interactions (OML's remember set, within the life).
- The **partner** term is the other pass's likelihood of his next reader-space move.
- The **need-weighted** term (critic-2 O4) weights each channel's error by the deficit, the inner loss's own form, so the need routes cannot switch themselves off.
- The **beyond-type** term (C7 O5), on repeat-pair lives, rewards the gain on session n + 1 over a nearest-population-type baseline.
- The **yield-rate prior** (C15 O3) is a KL from each boundary's mean yield frequency ȳ^ℓ to a target y^ℓ_⋆: 10 % of chunks at the level-1 → 2 boundary, 1 % of sessions' sets crossing level 2 → 3, and 0.1 % of nights crossing level 3 → 4. It is annealed off over the last epoch, so the data decide in the end.

**Truncation** follows A4: full backprop through inner updates within an interaction, with chunked parallel forms; stop-gradient on levels 1–2 after two interactions; one differentiable night.
- The spectral return map is differentiated through the r = 8 subspace iteration and the knee κ_τ. τ is annealed from 0.3 to 0.02.
- Degenerate singular values are handled by the knee and by a small eigengap floor (open, §10.2).

**Horizon.** The learned rule is trusted within its meta-training horizon: one session, and about 12 sessions on repeat-pair lives. Beyond that, the rule's *form* (return map, transfers, night) is fixed and analysable, and only its learned constants carry over. This is A4's split.

### 5.4 Stability against forgetting over weeks to months

**S1. Bounded elastic state, exactly.**
- After every return, ‖Λ_V^{1/2} Z_m Γ_m^{−1/2}‖₂ ≤ 1 + τ.
- The guards are bounded by Γ_max and by recovery toward Γ⁰.
- Momentum steps are bounded by η_max c_S.
- The need fields are bounded by their clips.
- The fast levels cannot leave a known radius of their anchor. This is stronger than A4's contraction bound, because it holds per element and per direction.

**S2. No daytime stability gap in the committed slow levels.**
- M³_j's committed part and M⁴ take no steps by day.
- The pending set Π^pend_j is a separate buffer that affects only conversations with j today.
- Continual evaluation of committed slow probes should show min-ACC equal to its night-start value (de Lange).

**S3. What was only moved goes home.** Elastic displacement decays by per-weight springback. At night level 2 resets, except ζ_night.

**S4. The forgetting law is by size.**
- A committed set at level 4 does not decay (b₄ = 0). At level 3 it decays only by b₃ (months, or never).
- What is lost is what never exceeded a guard: sub-yield experience, which survives only as MLP capacity that was replayed, or in 𝒳.
- An old set is erased only by a later, larger, opposite drive (wiping-out). That is the intended relational semantics, not interference: an unrelated new drive projects onto other directions (b_r) and leaves old sets untouched. Each direction yields only along itself.

**S5. Interference across weeks and people.**
- Per-person level-3 banks isolate people.
- GEM projection guards past weeks.
- Sparse slot writes protect the self's capacity (SYNTHESIS 16).
- Restoring traction in the anneal opposes changes the past disagrees with.

**S6. Shakedown.**
- For a bounded, recurring family of experiences, and with η_h > 0 on an element, the guards grow until they enclose the family's drives. Plastic dissipation is then finite and the sets stop changing (Melan–Koiter, by analogy). She adapts, then holds.
- A genuinely new kind of experience lies outside the shakedown domain and yields again. She learns something new.
- With softening elements (η_h < 0) this does not hold for those elements. A global innate cap ‖Λ_V^{1/2}Π^ℓ‖₂ ≤ Π_max, a limit on how far any level can be set, keeps the sets bounded. This is stated, not proven.

**S7. Plasticity is kept.**
- Guard recovery prevents permanent hardening from freezing a direction. That answers F5's open item 2, element saturation.
- The keepers (step 9 of §5.2) act on capacity.
- Monitored by Lyle's plasticity probe P(θ), effective rank, dormant fraction, and the per-boundary yield frequency.

**S8. No reliance on the learned rule beyond its horizon** (§5.3).

**S9. What learning converges to.**
- Within a level, for a stationary partner, the Kalman-gain update tracks the ridge point of A4's §4.3 with misadjustment set by v and s.
- Across levels, the honest limit is a stationary distribution and tracking.
- The plastic sets are path-dependent by design. They converge for a stationary family by shakedown, and otherwise record the dominant history.

---

## 6. Outputs (item 6)

All readouts read

$$
r(\Sigma_t)=\big[\mathbf h_t;\ \boldsymbol\mu^G_t(s_{1..11})\ \text{(near protention)};\ \boldsymbol\mu^G_t(s_{12..31})\ \text{pooled};\ \sigma^{\rm p}_t;\ \lambda_t;\ \varphi_Z;\ \varphi_\Pi;\ \tilde{\mathbf D}\ \text{(FiLM only)}\big].
$$

### 6.1 Face

**She does what she anticipates of herself** (F3 §3.8). The mean plan for the next second is the Post–Widder inverse of her own-body near protention:

ŷ_{t+τ_r} = Σ_{i ≤ 11} Λ_{ri} μ^G_t(s_i)[own body], with Λ initialised from the k = 2 stencil and fine-tuned.

A conditional flow-matching head (3 M, 4-step distilled) adds detail. It is trained on the articulation-residual reader-space face of Seamless people. Its noise is the logged instrument b_t.

**Output path.** Reader-space targets → the avatar inverse I onto controls. Innate lip-sync from Kokoro phoneme timing is added. Innate reflexes are added: startle, orienting, and the relief display with gain ∝ −dD̃_bond/dt. The result is projected onto the control box with rate and jerk limits.

**What is and is not learned live.**
- Her own expressive channels are not learned live (live mask). Her face therefore changes with living through the state it is conditioned on, not by cloning itself.
- Mirroring may emerge from the human likelihood. It is neither encouraged nor blocked.

### 6.2 Voice

- A per-phrase head (1 M) sets six prosody targets (F0 level and range, energy level and range, rate, pause scale) from r(Σ) and the phrase's text embedding. It is trained on Seamless audio.
- The targets are written into Kokoro's F0, energy and duration curves, or through WORLD, within the voice limits, and checked after rendering.
- Breath pauses are an innate reflex. Kokoro's own text-to-prosody statistics are discarded for these channels.
- The same text-conditioned pathway, run on *his* words, is Say(·) in §4.2.

### 6.3 Timing

A competing-risk discrete hazard at 10 Hz over speak onset, yield, backchannel (vocal, nod), laugh, face move and gaze shift.
- **Inputs:** VAP's p_now and p_future, r(Σ), and his anticipated voicing as felt in her body: the inverse Laplace of the him-block protention (F3).
- **Trained** by likelihood on Seamless events.
- **The deficit pull** b_o (route 5, §4.3) is added to the logits of timing and gaze options only.
- **Claude prefetch** fires when she expects him to stop within 0.6 s (F3). That changes when Claude is called, not what it reads.

### 6.4 Innate reflexes and physical limits

As in §1.8. No hand-written behaviour rules beyond them.

### 6.5 Coupling to Claude (K9)

**Claude's prompt holds exactly three things:**
1. **The transcript.** This includes Claude's own earlier `<expect>` lines, verbatim, as Claude wrote them.
2. **The clock:** date, time of day, time since the last conversation. These are facts about the world, not about the state.
3. **At most 3 verbatim lived snippets** from 𝒳, retrieved with the state-formed query of §1.7: need-biased, mood-congruent, ranked by size and by the learned log-age spline. Each is shown as quoted past dialogue with its date and follow-text. There are no scores, no α, no credences and no names of anything.

**Selection.** Claude writes K = 4 drafts. Each draft's sentence embedding (PCA 16) is scored by the Gaussian log-likelihood under her **own-words protention at the fast scales**: "what she was already expecting to say" (C12's native scorer for F3, which is also A4's "does this sound like me now"). A softmax with fixed temperature picks one, at most log 4 = 1.39 nats per turn. No term values his predicted reaction (route 5 dropped, §4.3).

**Downward channels** (Claude's output; allowed under K9):
- `<say>`, the text;
- `<expect when=… spread=… confidence=…>description</expect>`, which creates a seed (§1.2). At most 8 are pending, and the oldest lapse first;
- `<resolve id=… as=fulfilled|cancelled/>`.

Claude has no channel that sets the face, the prosody or the needs.

**What Claude never sees:** numbers, need names, region names, credences, surprise or tilt, or any label. Its words act on the state through meaning (his and her word channels), through her saying them (efference), and through the expectations it places on her time axis.

---

## 7. Training spec (item 7)

### 7.1 Data and one-off extraction

**Seamless Interaction, all of it:** 4,065 h, 64,739 interactions, 4,284 people. It is processed on a cloud VM in the dataset's region. Raw video never leaves the VM.

**The reader on all video** (critic-2 O2). MediaPipe blendshapes, head pose and gaze at 15 fps for every participant (about 440 M frames; at about 7 ms per frame on CPU, about 850 CPU-h, plus decoding, about 2,500 CPU-h), upsampled to 30 Hz for the face head. Released Imitator/FAU codes are kept as auxiliary targets where present.

**Prosody** (pyworld F0, energy, rate, tilt), VAP features, transcripts → MiniLM PCA, VAD, laugh events: about 30 L40S-h, embarrassingly parallel. Forced phoneme alignment for the articulation regressor.

**Avatar babbling:** about 200 k control vectors rendered headless and read back. About 1 L40S-h.

**Lives:**
- one life per person, about 4,300 (each interaction appears in two lives);
- long lives from the 195 V00 repeat actor pairs (up to 12 sessions) and from V02 participants with many sessions;
- **pseudo-lives** (F3 §6.3): a participant's sessions concatenated with **gap jumps**, and **time-dilated** versions with gaps stretched 10–1,000× (C14 O6), so the slow tiers see absence and return;
- a person-disjoint test split never seen in training.

**Innate need dynamics run on every Seamless speaker** (round-A summary repair). Bond intake comes from the recorded partner through §4.2's form, with the pseudo-instrument. Initial deficits are randomised per session, so the need routes are exercised.

**Cost:** about $300–600 one-off (VM, about 26 TB of storage for a few days, CPU and L40S time). The project's 700-h subset is a 6× cheaper pilot.

### 7.2 Architecture sizes (slow parameters θ)

| Block | Parameters |
|---|---|
| input encoders and fusion | 6 M |
| level 0: 4 Voltic-D layers + 2 SWA, d 512 | 14 M |
| shared scale-relative key projection W_K, W_x, W_Ξ, σ^G head, compressor C | 2 M |
| gate nets (η, β, v, s, δ₀, δ₁, γ, g^c, λ^c), G, U, need keys | 4 M |
| meta-learned initial fast weights W⁰ (levels 1–4, MLP parts and P) | 9 M |
| self-level slot memory keys (product keys 2 × 256 × 64) and initial values (65,536 × 198) | 13 M |
| return-map constants: Y_m, c_m, η_h, T_rec, η_f, Ω_V; Λ_V | < 0.1 M |
| seed path U_e and seed-key features | 0.5 M |
| readouts: face flow 3 M, voice 1 M, timing 1 M, Post–Widder Λ, cache projections 1 M | 6 M |
| articulation regressor; body forward and inverse models | 3 M |
| **total θ** | **≈ 57 M** (MiniLM 22 M is shared with the live stack) |

### 7.3 Phases, losses and hours

| Phase | Trains | Loss | Data | A100-h (est.) |
|---|---|---|---|---|
| D: body | articulation regressor, avatar forward/inverse | MSE | Seamless alignment; babbling | ≈ 1 |
| A: trunk, keys, readouts | encoders, level 0, W_K, σ^G, readouts; inner rule with hand-set gates and large radii (mostly elastic) | prequential protention NLL at fast and medium scales; readout likelihoods; both roles; sessions chained with gap jumps | all of Seamless, 3 epochs (≈ 293 M agent-ticks per epoch) | 8–15 |
| B: meta-train the inner rule | gates, W⁰, G, U, radii, c_m, η_h, T_rec, η_f, Ω_V, FADE initial rates | J(θ) of §5.3 without nights | all lives, 3 epochs | 20–40 |
| C: nights and long lives | night gates, a_ann, ζ_end, ζ_night, β_night, transfer thresholds, slot memory | J(θ) with one differentiable night per life | multi-session lives, pseudo-lives, time-dilated lives, 6 epochs | 12–25 |
| E: seeds | U_e, seed-key features | protention NLL with hindsight seeds | chained sessions and pseudo-lives | 3–5 |
| eval | — | §9 | test lives | 5–8 |
| **per full run** | | | | **≈ 50–95 A100-h** |

**Seeds without labels below Claude** (E). A hindsight seed is built from the recorded future:
- pick a later segment at true delay L;
- embed its **verbatim** words as ε_k;
- give it a jittered L̄_k, a spread σ^L_k and a random π⁰_k;
- add decoy seeds from other sessions that never occur, so the model learns the shape of an expectation failing.

Seeds are inputs. The only loss is the protention likelihood of what actually happened. No Claude-written appraisal is a target. Live seeds are Claude's *descriptions*, not verbatim future speech, so there is a distribution shift. An optional bridge is offline event paraphrases of the real future segment (descriptions of what was said, never of feelings), used as inputs only (open, §10.2).

**Per-tick training cost (estimate).**
- About 0.15 GFLOP forward (two passes, about 32 scale tokens per second amortised).
- About 1 GFLOP with inner updates (Kalman write, return maps every chunk).
- About 2.5 GFLOP with meta-gradients through them.
- At 5–10 % MFU on an A100 (small-chunk TTT and subspace iterations run poorly on GPUs), that is about 7–13 h per phase-B epoch.

**GPU and cost.**
- One 8×A100 80 GB node at about $1.79 per GPU-h (RunPod-class pricing in notes/gpu-cost-and-mac-inference-2026.md) gives about 7–12 h wall clock.
- **About $90–170 per full run.** Critic-1 expected A4's meta-gradient throughput to be 2–4× worse than stated. With that caution, up to about $600.
- An H100 node is about 1.7× faster at roughly 1.5× the hourly price.
- **Sweep:** 24 phase-B configurations on a 20 % subset, about 6 A100-h each, ≈ $260. Plus 3 seeds of the chosen run, ≈ $300–500.
- **Program total including extraction: about $1.0–1.8 k.**

**Swept:** element count M ∈ {1, 2, 4}; radii ratio ∈ {2, 3, 5}; η_h sign freedom on or off; b₃ ∈ {0, 1/3 mo, 1/yr}; ζ_night ∈ {0, 0.5}; dead zone δ₀; β_max ∈ {0.9, 0.99}; bond 1/λ ∈ {12 h, 2 d, 5 d}; ε_bond; ω_p ∈ {0, 0.5, 1}; g_max ∈ {0, 0.1, 0.2}.

**Tuning protocol:** Mai et al. 2022 (D^CV on held-out training persons; D^EV single-pass with frozen hyperparameters).

---

## 8. Inference spec (item 8; M1 Pro 16 GB, about 3 GB for the state model)

**Memory.**

| Item | Size |
|---|---|
| θ in fp16 | ≈ 115 MB |
| levels 1–2 fast weights, momenta, Iwan elements, guards, FADE traces, ghost momenta (fp32) | ≈ 30 MB |
| level 3 for the present person (+ pending) and level-4 linear path and guards | ≈ 15 MB |
| level-4 slot memory values (fp16) | ≈ 26 MB |
| retention ribbon, seeds, need fields | < 1 MB |
| episodic store 𝒳 (hot keys in RAM, bodies and texts memory-mapped) | ≤ 300 MB |
| p-log (1 Hz, 7 days) on SSD | ≈ 55 MB per day |
| GEM weekly constraint sets (disk) | ≤ 160 MB |
| activations and KV caches (two passes) | ≈ 10 MB |

**Day resident ≈ 0.6–0.9 GB. Night peak ≈ 1.5–2.5 GB.** The whole live stack was measured at 8.9 GB without the state, so it stays under 12 GB.

**Compute per 100-ms tick (estimates).**

| Item | MFLOP per tick |
|---|---|
| level 0, self pass (about 30 M active) | 60 |
| level 0, other pass | 40 |
| scale-token keys and memory reads, both passes (11 fast tokens per tick; medium and slow amortised) | 20 |
| level-1 update every 2 ticks (110 token pairs × forward and backward through 0.25 M) | 80 |
| level-2 update per chunk, amortised (20 tokens, Iwan return on 4 elements, r = 8 subspace iterations, guards) | 10 |
| Kalman uncertainty, FADE traces, ghost outer products, caches, need fields | 10 |
| timing pull (6 counterfactual level-1 reads) | 3 |
| **total** | **≈ 0.22 GFLOP per tick ≈ 2.2 GFLOP/s** |

The 30-Hz face flow head (4 steps) adds about 1–2 ms per frame.

**Latency.** Estimated 5–12 ms per tick under MLX on the M1 Pro's GPU, dominated by kernel launches over about 200 small kernels. The level-2 chunk update and the S³ accumulation run asynchronously between ticks. On CPU, 25–50 ms. Both fit the 100-ms budget.

**Night.**
- 20 k replayed plus 20 k internal-replay chunks, with hindsight targets at all scales, × 2 passes on levels 3–4: ≈ 60–150 TFLOP, about 4–12 minutes on the GPU.
- Return maps, GEM QP (< 1 s), sparse slot write, keepers: about 1–2 minutes.
- **About 20 minutes in all.**

**What must be measured on the Mac before relying on it:**
1. ms per tick, p50 and p95, with the whole stack live (Kyutai, Kokoro, VAP, the avatar), MLX against PyTorch MPS;
2. the jitter of the asynchronous level-2 update;
3. resident memory against the 12 GB ceiling;
4. the avatar's row space in reader coordinates, i.e. the live mask's rank;
5. the numerical stability of fp32 subspace iterations on near-degenerate spectra;
6. night duration after a 3-hour day;
7. the instrument's first-stage strength at natural-looking noise levels;
8. the echo canceller's residual on Kokoro through laptop speakers.

---

## 9. Evaluation (item 9)

Everything uses published protocols as published, with stated deviations, on person-disjoint test lives. Under the fourth decision these results are information for after the operator's choice, not selection.

### 9.1 Published benchmarks

- **Full-Duplex-Bench v1, v1.5 and v2**, on the whole cascaded stack. Arms: (a) VAP-only timing; (b) the state with no living (W⁰); (c) the state after living through the benchmark's earlier items (v2 multi-turn). Metrics as defined: TOR, backchannel frequency and JSD, latencies, v1.5 behaviour classes, v2 examiner scores.
- **VAP evaluation protocol** (VAP 2022 §3, `events.py`): SHIFT/HOLD, SHIFT prediction, backchannel prediction, SHORT/LONG balanced accuracy, with thresholds chosen on validation. Arms: VAP alone, VAP + state (frozen), VAP + state (lived).
- **Partner-use test** (DyaPlex, SYNTHESIS 21): Δ_User from shuffled against matched partners, on the face head.
- **Sufficiency probe** (PSM-WSM, SYNTHESIS 20): RHG = perf(S, raw history) − perf(S) for predicting his next move. A sufficient state drives it toward 0.

### 9.2 Established continual-learning protocols, on Seamless lives

**Performance measures:**
- (i) held-out log-likelihood per onset event of the person played;
- (ii) per-tick NLL of own prosody and face;
- (iii) NLL of his next reader-space move;
- (iv) protention NLL per horizon band.

**Task** = one interaction (within-session lives) or one session (multi-session lives). Domain-incremental, no task ID.

**Protocols:**
- **GEM's R matrix** (Lopez-Paz and Ranzato 2017): ACC, BWT, FWT. Stated deviation: b̄ is the frozen W⁰ model, so FWT is the personalisation gain. Columns are evaluated every 30 s of lived time.
- **CLEAR** (Lin 2021): streaming next-domain R_{i,i+1}, in-domain accuracy, and the iid arm with 70/30 probes.
- **Continual evaluation, the stability gap** (de Lange 2023): ρ_eval = 30 s of lived time. min-ACC, WC-ACC, WF¹⁰/WF¹⁰⁰, WP¹⁰/WP¹⁰⁰. Pre-registered:
  - (a) committed slow-level probes show no daytime gap (S2);
  - (b) the full-state gap at session start is largest for the least similar consecutive sessions;
  - (c) the gap is smaller with the elastoplastic coupling than with A4's linear retention to the anchor.
- **Online CL metrics** (Mai 2022): A_T, F_T, BWT⁺, FWT, run time per lived hour.
- **Continual World** (Wolczyk 2021): AUC forward transfer, forgetting, and **the repeat test** (replay a life's first sessions at its end; a good consolidator relearns faster).
- **Plasticity:** Lyle's P(θ_t) − P(θ₀) every night; Dohare's effective rank and dormant fraction.
- **Regime switch** (Wang, Shi and Fox, Fig. 2, on real data): a mid-session partner switch.

### 9.3 Long-horizon lives built from Seamless sessions in sequence

- **L1, repeat-pair lives:** 30 held-out actor pairs, up to 12 sessions.
- **L2, multi-partner lives:** per-person level-3 isolation, generalisation of bond fields, ω_j growth.
- **L3, stress lives:** one test person meets 100–300 strangers' sessions in sequence, with nights. This is months of updates (a stated proxy for interference and capacity, not for one relationship).
- **L4, calendar-gap lives:** L1 with simulated idle days or weeks. Absence must not erode committed sets. Bond deficits rise and plateau as designed.
- **L5, time-dilated anticipation lives:** chained sessions with gaps stretched 10–1,000×, and hindsight seeds placed on true later events, plus decoys. Measures:
  - protention NLL per band as the event approaches;
  - whether the readouts' timing and prosody shift toward the event's footprint as L shrinks (anticipation in behaviour);
  - the size and time course of slow-band surprise when a seeded event fails (disappointment), against a no-seed arm.
- **L6, size against recency:** in L3 lives, regress each early interaction's probe retention (its BWT entry) on its age and on the size of its yield (δw). **Pre-registered prediction:** for interactions that yielded at the level-2 → 3 boundary, the age coefficient is near 0 and the size coefficient positive. Under the L-yield ablation (A4's linear coupling) the age coefficient is negative.

### 9.4 Emotion-region and mechanism tests

- A1–A9 of §2.3, pre-registered.
- Cross-seed universality of the region topology: 3 seeds, compared by fixed-point topology and dynamical similarity analysis (Ostrow 2023).

**Hysteresis tests**, on held-out lives with replayed segments:
- **H1, moved against changed.** Replay a segment twice at 0.5× and at 2× its original surprise scale (by mixing with neutral frames). Prediction: the 0.5× version leaves no level-3 set after the night; the 2× version does.
- **H2, guard dissociation.** After a yield in situation b, reactivity (‖δ²‖ to a probe in b) is lowered, and returns over T_rec. φ_Π stays. Null: a matched sub-yield episode.
- **H3, repetition.** Ten repetitions of a sub-yield segment leave no level-3 set, unless sub-yield fatigue was learned to act. If it was, the number of repetitions needed is reported.
- **H4, return-point.** A segment, its opposite, and the segment again: the set returns to its first value within a stated tolerance, with springback off as a unit test and on as the measured case.

### 9.5 Satiation tests

- **(a) Structural, exact:** the finite-difference effect of each need on every output is exactly 0 wherever D̃_i = 0. This is a unit test of the code, not evidence.
- **(b)** The timing pull's magnitude tracks D̃_bond and is zero at satiety. An upward drift at fixed D̃ falsifies the Principle 6 claim.
- **(c)** The rate identity on logs.
- **(d)** Mirroring does not feed intake: with K_j active, intake during his pure mirroring of her logged dither is ≤ 10 % of intake during his own initiations. This is the replay arm of A6's contingency acceptance tests.

### 9.6 Ablation predictions (Principle 5), each written before building

| Lesion | Predicted change |
|---|---|
| L-yield (A4's linear anchored coupling instead of the return map) | L6's size effect disappears and age dominates; H1–H4 fail; BWT on early large-yield interactions drops |
| L-Iwan (M = 1) | return-point memory (H4) fails; sets track only the latest dominant excursion |
| L-harden (η_h = 0) | H2's lowered reactivity disappears; shakedown fails, so sets drift on recurring material in L1 lives |
| L-recover (T_rec = ∞) | guards saturate; plasticity probes degrade over L3 lives |
| L-spin (Ω_V = 0) | cross-channel set changes after repeated one-channel yields shrink (a weak prediction; spin is an open part) |
| L-Laplace (A4's three short horizons) | A8 fails; L5 shows no anticipation or disappointment structure; slow-band protention NLL drops to the continuity baseline |
| L-seed (no seeds) | L5's anticipation signature disappears, while ordinary slow-band protention stays |
| L-Kalman (scalar η) | slower adaptation after a partner switch; more overwriting on noisy frames (tracker dropouts) |
| L-FADE (fixed springback) | personalisation gain (FWT) drops on L1 lives |
| L-sizecache (recency cache instead of size-ranked) | snippet-based recall of the largest early events fails in L3 lives (HoLA's recency-cache control: 0.24 against 0.58 on its needle task) |
| L-sparse (dense night writes on the self level) | BWT on L3 lives worse |
| L-keepers | plasticity probe, effective rank and dormant fraction degrade over L3 lives |
| L-mom (β = 0) | emotion durations shrink to the surprise timescale; A2 and A4 fail |
| L-scalar (scalar momentum) | content- and horizon-specific mood disappear |
| L-other (direct regression) | sustained against collapsing smile separation lost |
| L-contagion (g^c = 0) | her momentum no longer follows his surprise, and the ω_j dependence of that following disappears |
| L-instrument (K_j = 0) | intake during his mirroring rises (§9.5 d) |
| L-transfer (no level 3 → 4 transfer) | gains from one relationship transfer less to new partners in L2 lives |
| L-tag (uniform replay) | per-person FWT across sessions drops (brief S6) |

### 9.7 The M6 harness

- n_t slot: a 64-d in-fold PCA of z_t, centred per person without leakage.
- All M6 arms, controls and statistics as sealed.
- The living arm: S1-lived against S1-fresh.
- Q3b with the need-formed query.

---

## 10. What this design cannot express, and what is open (item 10)

### 10.1 Cannot express (or only partly)

1. **Contingency as liveness.** The instrument discounts her own effect on him. It does not make a replay, a television or a third party in view fail the presence test. Those still feed the bond, bounded by the rate identity. A6's full liveness test is not included.
2. **Surplus and set-point adaptation** (critic-1's appendix). Satiety beyond the setpoint has no value, and chronic deficit does not move the setpoint. Hysteresis is applied to the learner, not to the need fields.
3. **Words are read through the body only weakly.** His words enter as embeddings and keys, and through the capped Say(·) pathway in intake. There is no embodied simulation of meaning.
4. **Recursion.** There is no model of his model of her. The ghost's momentum is his mood as her body would have it, not his beliefs.
5. **Hysteresis of mood itself.** Mood (momentum) is a recency object. Lasting change lives in sets. A bistable *mood* exists only if sets create it, not as an attractor switch of S.
6. **More than one other person at a time.** One other pass, one "him". A second person on camera enters as him. Per-person levels exist across time, not within a scene.
7. **Rate independence in sets.** A set records how far a drive went, not how long it lasted. Duration lives in momentum and springback. A long, mild, sustained situation changes her only through sub-yield fatigue or through its replayed size at night. This may underweight "a hard month made of ordinary days".
8. **The meaning of the slow scales** comes mostly from living. Seamless gives hours. Pseudo-lives are a weak stand-in for one relationship.
9. **The avatar's body limit on output** (a mouth smile today). Reading is now full-width. Showing is not.
10. **Controllability** (anger against sadness, per Emanuel and Eldar) is not computed. It may appear through the efference slot in keys.
11. **Capacity.** Fast memories hold about d_k · d_v associations. Specific months-old moments survive through sets, slots or 𝒳, not through the MLPs.
12. **Interpretability.** Regions are found by analysis and may not be stable across seeds.

### 10.2 Open parts, stated plainly

1. **The spectral return map under meta-gradients.** Subspace iteration through near-degenerate singular values may give unstable gradients. The fallback is a per-key-block radial return: keys clustered into 16 situation blocks, with a Frobenius return per block. It keeps the content of yields at block resolution and needs no SVD.
2. **FADE with momentum and return.** The springback trace is derived for a plain linear predictor. Here it is an approximation whose stability is untested.
3. **Iwan bank sizes and radii.** M = 4, the radius ratio and c_m are guesses to be swept. Whether nested surfaces learn distinct roles, or collapse to one, is unknown.
4. **The level 3 → 4 transfer** ("what a relationship changed in me beyond a size becomes me") is a hypothesis with one ablation and no data that can test it before months of living.
5. **Guard balance.** Hardening, softening, recovery and sub-yield fatigue compete. Their constants are not identifiable from Seamless (sessions are minutes long). The yield-rate prior sets the scale. Living sets the rest.
6. **Spin.** Whether value-space spin captures "one feeling tinting another", or only adds noise, is open. It is initialised at 0 and ablated.
7. **Seeds.** There is a distribution shift between training seeds (verbatim future speech) and live seeds (Claude's descriptions). The contract of how many seeds, how confident and when to resolve is a prompt-level question. Whether event paraphrases are needed is open.
8. **Kalman volatility and stochasticity** are amortised from inputs. Whether they separate "he changed" from "noisy frame" on this data, as they do on Voltic's MQAR, is untested.
9. **Do the sets learn affect, or dyad offsets?** The anchor removes the relationship's mean, but sets may still record mostly person-type adjustments. The A-criteria and L6 are the tests.
10. **The night's interplay** between restoring traction, GEM projection and annealing may be redundant or conflicting. The ablations separate them.
11. **The instrument's strength.** Natural-looking noise may not identify K_j within a session. Updates then freeze and discounting rests on the Seamless prior.
12. **Energy bookkeeping as affect.** Held and released energy are exact quantities of the update. Whether they behave like felt tension and relief is a hypothesis.
13. **Cost.** Throughput of meta-gradients through return maps is the uncertain number. The program estimate assumes 5–10 % MFU.
