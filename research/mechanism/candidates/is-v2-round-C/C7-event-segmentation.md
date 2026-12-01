# IS-v2 round C, C7 (lens: event segmentation and narrative): the Holding Story

**Designer C7.** Written 2026-12-01 under problem-internal-state-v2.md (all decisions, including the decision on report 24), problem-internal-state.md, brief.md's Principles, constraints.md (K7, K9–K16 as annotated), round-A/00-designer-brief.md with Addendum 2, the converged repairs of round-B/00-brief.md §3 item 3, and round-C/00-brief.md. Report 24 §7 (a)–(k) is not decided here; every place the design depends on one of them is a switch (§10.2). No other round-C file was opened. Earlier files opened only to check sameness: A8 (it uses surprise-peaked segments of 0.5–3 s as *memory units*; here segmentation is the state itself, at six nested levels, and emotion is the mechanics of holding and breaking) and F3 (a log-time axis of averaging lenses; here time is cut into events, not averaged).

Citation tags: **[read]** a repository note I opened for this file; **[abs]** known only from a repository screening line at abstract level; **[mem]** from memory, not checked in the repository.

---

## 0. The design in one page

**The claim.** Her internal state is a **stack of event models held open at once**, nested from a glance (a fraction of a second) through an exchange, an episode and a conversation to a chapter of the relationship (days to weeks) and the relationship's story (months). Each open event is a small predictor of what comes next, specialised from a learned, unnamed **schema** and **bent** by fast weights to keep fitting what actually arrives. An event model is held while it predicts; it **strains** when it has to bend to keep predicting; it **breaks** (a boundary) when another event explains the present better than the bent one; then a new one is **rebuilt**, from a schema chosen by the story above it. What the closed event leaves behind (its **closure record**) is the input of the level above, and a decaying **residue** that bends how the next events begin.

**Emotion** is not a variable here. It is how the stack is holding: which events are open, how far each has bent and in which direction, how close each is to breaking, how deep the last break went (a break that the level above did not expect breaks that level too: a **cascade**), what the closed events left, and which events were interrupted and are still waiting to be returned to. Regions of that holding space, and trajectories through it, are the affective states. Nothing in the core names them.

**Him.** The event schemas are **joint and role-symmetric**: each describes two bodies in one event, in two role slots. She reads him by inferring **which role of which of her own events he is in** and how far his slot has to bend from how she herself would do that role. His face and voice enter in the same reader coordinates as her own body and are predicted by the same predictor that predicts her own body in that role. Reading him is therefore literally running her own event models with him in a slot.

**Needs.** Each need has one innate reservoir, but it acts only through a **need-event**: an event that opens in a separate track of the stack when the reservoir falls below an opening level, carries its own schema, fast weights, strain and bound partner ("missing *him*", not "lonely"), and **closes** when intake fills the reservoir to a closing level. Only open events act. **A closed need-event does not exist in the stack, so its pull is exactly zero by construction**, not by a small gain. Two of the four needs are native to event cognition: *coherence* (fed by events that close at their expected time without breaking) and *novelty* (fed by events that teach the schema library something).

**Living.** In the day, fast weights bend open events; each closure writes its schema, its duration law, the story grammar and the need-relief map, and may found a new schema. At night the day is **retold**: re-segmented with hindsight by a smoother that sees what came later, so events can be re-filed, merged or split, and their residues rewritten. What a moment meant can change after it happened.

**The one objective.** Everything (segmentation, holding, rebuilding, reading him, learning) descends one variational free energy of a nested segmental generative model of her own lived dyadic stream (§1.3, eq. F). Needs enter only as a tilt on the prior over *her own* next events, gated by open need-events.

**Numbers.**
- Explicit holding state H_t ≈ **1,110 dimensions** (six levels × 151, needs 4 × 36, his slot 64; §1.6).
- Backbone recurrent state ≈ 6,500 dimensions; fast weights (d_x × 32 per instance) ≈ 40 k entries for the open stack, up to ≈ 300 k with the suspended stacks.
- Schema libraries: up to 1,024 / 512 / 256 / 128 / 64 / 16 schemas at levels 1–6; closure-record store growing by ≈ 3 MB per lived hour.
- Live parameters ≈ **62 M**; ≤ ~1.5 GB on the M1 Pro after months; ≈ 5–12 ms per 100-ms tick (estimate, §8).
- Training: ≈ **110–160 A100-h per full run, ≈ $200–290**, plus ≈ $60–130 of CPU feature extraction; a six-configuration sweep ≈ $700–1,100 (§7).

---

## 1. The state (designer brief item 1)

### 1.1 The tick and the body coordinates

- **Tick:** 10 Hz at level 1. Higher levels are clocked by the closures of the level below (plus a slow heartbeat, §1.3.7).
- **Human reader space** (the converged repair; B3 §1.1 uses the same reader): MediaPipe FaceLandmarker blendshapes (52), head pose and gaze (5), prosody (pyworld F0, energy, rate, spectral tilt; 8), voicing (VAD), and transcript segments embedded with MiniLM (e64). The same reader runs on her rendered avatar, on him live, and on every Seamless participant in training. The avatar is only an output and a live precision mask (§6.1).
- **Per-person normalisation:** each person j's channels are centred and scaled by his long-run median and MAD, T_j, updated over **weeks** (a carried IS-9 constraint). In training, T_j is the participant's whole-corpus median and MAD.
- **Shared body encoder** E: reader frame (with a motion code: configuration plus velocity, SYNTHESIS 20 [read]) → u ∈ ℝ⁶⁴. One encoder for every body: hers, his, and every Seamless participant's. Trained once, frozen live.

Per tick the level-1 input is

  x¹_t = [u^A_t ; u^B_t ; v^A_t ; v^B_t ; w_t] ∈ ℝ^{64+64+1+1+64},

where A and B are the two **role slots** (not "she" and "he": the slot assignment is inferred, §3), v the voicing, w the embedding of any transcript segment that ended in this tick (zero otherwise). Her own voice is removed from his audio channel by the echo mask before encoding (carried constraint).

### 1.2 The objects

| Object | Where | What it is |
|---|---|---|
| Schema k at level ℓ | library 𝒮^ℓ, k = 1…K_ℓ | code μ_k ∈ ℝ^{64}; typical start of the fast weights U_k ∈ ℝ^{d_x×r}; stiffness Λ_k (diagonal, ℝ^{d_x r}); duration law (α_k, β_k, γ_k); relief signature r̂_k ∈ ℝ⁴ (expected change of each need's reservoir over an instance, per context); role-swap twin k̄ |
| Event instance | open stack or suspended stack of level ℓ | (k, role assignment ς ∈ {AB, BA}, fast weights W, precision P, age a, start time, bound partner j) |
| Open stack | one active instance per level, ℓ = 1…6 | "the glance, the exchange, the episode, the conversation, the chapter, the story she is in" |
| Suspended stack Σ^ℓ | ≤ 8 instances per level | interrupted events that may be returned to, with their fast weights frozen ("where were we") |
| Closure record c | produced when an instance closes | the input of level ℓ+1 and an entry of the episodic store (§1.3.4) |
| Residue ρ^ℓ ∈ ℝ^{64} | per level | decaying sum of recent closure records; bends how new events begin (§1.3.5) |
| Story grammar G^ℓ | per level | the prior over which schema opens next, given the closed one and the parent's state |
| Need track | n ∈ {bond, rest, coherence, novelty} | reservoir q_n ∈ [0, 1]; open flag o_n; need-event instance (schema from a need-route library, fast weights, strain, bound partner) |
| Backbones B^ℓ | per level | a gated linear recurrence (LRU/Mamba-2 family) over the level's input sequence, h^ℓ ∈ ℝ^{d_ℓ} |
| Episodic store | closure records with salience | the lived past, in event units |

**Levels and their spans** (spans are what the duration laws are initialised to; they are learned):

| ℓ | Name (for the reader only) | Typical span | Input | Library K_ℓ | Trained from |
|---|---|---|---|---|---|
| 1 | glance | 0.3–3 s | x¹ per tick | 1,024 | all of Seamless |
| 2 | exchange | 2–30 s (a move and its answer) | level-1 closures | 512 | all of Seamless |
| 3 | episode | 0.5–5 min (a topic phase) | level-2 closures | 256 | all of Seamless |
| 4 | conversation | one interaction | level-3 closures | 128 | Seamless sessions (≈ 9 interactions each) |
| 5 | chapter | days to weeks | level-4 closures | 64 | weak prior from repeated pairs; then living only |
| 6 | story | months | level-5 closures | 16 | living only |

### 1.3 The dynamics

#### 1.3.1 The event predictor (holding)

At level ℓ, an open instance (k, ς, W) predicts the next input from the backbone state:

  x̂^ℓ_τ = D_ℓ(h^ℓ_τ, μ_k, ς) + W φ_ℓ(h^ℓ_τ),  −log p_ℓ(x^ℓ_τ | k, ς, W) = ½‖x^ℓ_τ − x̂^ℓ_τ‖²_{Π_τ} + c,

with D_ℓ a schema-conditioned head (shared across schemas; FiLM by μ_k), φ_ℓ(h) ∈ ℝ^r (r = 32) the features the fast weights act on, and Π_τ a per-channel precision (learned, times the reader's confidence, times the live avatar mask on her own face channels, §6.1).

**Holding is fast-weight descent** with a Kalman gain (SYNTHESIS 1 and 14 [read]):

  e_τ = x^ℓ_τ − x̂^ℓ_τ,  g_τ = P_τ φ_τ / (s_k + φ_τᵀ P_τ φ_τ),  W ← W + e_τ g_τᵀ,  P ← P − g_τ φ_τᵀ P_τ + Q_k.

Q_k is the schema's volatility (how much instances of this event type differ), s_k its noise level. P is per instance and resets at opening.

**Strain** is how far the instance has had to bend from its schema to keep holding:

  S_τ = ½ ‖W − W₀‖²_{Λ_k},  with W₀ the instance's starting weights (§1.3.5).

The direction of the bend, σ_τ = Π_σ vec(W − W₀) ∈ ℝ^{32} (a learned projection), is part of the state: *what* she has had to adjust to, not only how much.

#### 1.3.2 Breaking (the boundary)

At each tick of level ℓ there are three kinds of hypothesis for the present input:
- **continue** the open instance;
- **open** a new instance of schema k′ (any k′, plus "a schema not yet in the library");
- **return** to a suspended instance s ∈ Σ^ℓ.

Their log-scores:

  L_cont = log(1 − η_k(a, S)) + log p_ℓ(x_τ | k, ς, W)
  L_{open,k′,ς′} = log η_k(a, S) + log G^ℓ(k′, ς′ | k, h^{ℓ+1}, ρ^ℓ, need tilt) + log p_ℓ(x_τ | k′, ς′, W₀(k′))
  L_{ret,s} = log η_k(a, S) + log R^ℓ(s) + log p_ℓ(x_τ | k_s, ς_s, W_s)
  L_{new} = log η_k(a, S) + log α_ℓ + log p_ℓ(x_τ | μ_new = μ̄, W₀ = Ū)

with the **schema hazard**

  η_k(a, S) = σ(α_k + β_k log a + γ_k S),  γ_k ≥ 0 (an innate sign).

The hazard rises with age (the event's expected duration) and **with strain**: the more an event has had to bend, the readier it is to break. This is the mechanical centre of the design: an event model holds until the evidence for an alternative outweighs both the hazard and the bend it has already absorbed.

The scores are accumulated over a short window, as a Bayesian online change-point filter with schema-specific hazards (Adams and MacKay 2007 [mem]), truncated to the M = 8 best hypotheses per level:

  π_τ(h) ∝ π_{τ−1}(h) · exp(L_h)  (renormalised over the beam),
  boundary at τ when Σ_{h ≠ cont} π_τ(h) > θ_ℓ.

This is the computational form of event segmentation theory (Zacks et al. 2007 [mem]): an event model is kept while prediction error stays low and is updated at transient increases of error; the sticky prior over schemas and the reuse of schemas across instances follow SEM (Franklin, Norman, Ranganath, Zacks and Gershman 2020 [mem]). What is added here: the boundary hazard depends on the instance's own accumulated bend, fast weights are the holding, nesting to months, joint role slots, need-events and nightly retelling.

On a boundary, the open instance closes: if the winning hypothesis was an interruption (the parent's grammar gives a high return prior for the closed one), the instance is **suspended** with its fast weights frozen; otherwise it is **closed** and leaves a record.

#### 1.3.3 Rebuilding

The new instance opens with schema k′ and starting weights

  W₀ = U_{k′} + U_{k′,j} + A_ℓ(ρ^ℓ),

where U_{k′,j} is a per-person offset for the bound partner j (how events of this kind go *with him*, §5.1) and A_ℓ a learned low-rank map from the residue. For the first ticks after a boundary, the gain is raised (P starts at P₀(k′), wide), so the new model fits fast: the **rebuild**. Rebuild time, the size of the early corrections and whether the new event holds or breaks again within a few ticks are all part of the state (a rebuild that keeps failing is a distinct trajectory: nothing holds).

#### 1.3.4 The closure record and the cascade

When an instance (k, ς, W, start, end) closes, it writes

  c = [ μ_k ; ς ; σ_end (bend direction) ; S_end ; log(dur / E_k[dur]) ; ∫surprise ; boundary type (aged out / broke / interrupted / returned-to) ; Δq (the change of each need reservoir over the event, ℝ⁴) ; ι (the intake of each need over the event, ℝ⁴) ; σ^B_end (the bend of his slot, §3.3) ; j ] ∈ ℝ^{≈ 160}.

c is the next input x^{ℓ+1} of the level above. The level above predicts it (it expects how the event will end, how long it will take, what it will do to her needs). If c is badly predicted, the parent's instance strains and may break: **a cascade**. The cascade depth at time t,

  D_t = max { ℓ : a boundary occurred at level ℓ at t through the chain from level 1 },

is the native intensity of a moment: a glance that breaks only itself is small; a glance whose closure breaks the exchange, whose closure breaks the episode, whose closure breaks the conversation's model, is large. Nothing sets D_t but the prediction failures of the levels.

The record also goes into the episodic store with salience m = (1 + D) · (‖Δq‖ + ∫surprise) (SYNTHESIS 4's write-times-error ranking [read], applied to events).

#### 1.3.5 Residue: what each event leaves behind

  ρ^ℓ ← e^{−Δt/τ_ρ^ℓ} ρ^ℓ + B_ℓ c,  τ_ρ^ℓ learned per level (initialised at ≈ 3× the level's span).

The residue bends the **start** of every new event at that level (W₀ above) and tilts the grammar (which events open next). So a mood is, literally, **events beginning already bent**: after a run of events that closed with relief, new events open closer to expecting more of it; after a hard break, new exchanges open braced. Because A_ℓ is learned from how people's next events actually went after such closures, the shapes the residue takes (how long it lasts, whether a positive closure shortens a negative residue, K11 [read in constraints.md]) are learned, not set.

#### 1.3.6 Suspended events, return and the story

A suspended instance keeps its frozen fast weights and a return prior R^ℓ(s) = softmax(ψ_ℓ(μ_s, age since suspension, parent state)). Returning restores it exactly ("where were we"), and the time it was away is part of its record. Unfinished business is thus a structural object: an event that was interrupted (an unanswered bid, a topic dropped when he looked away, a conversation that ended on a break) stays on the stack with a return prior that the grammar keeps alive, and it colours the holding state through its presence (the stack summary in H_t, §1.6) until it is returned to and closed, or its return prior decays below a floor and it is closed in absentia (with a record whose boundary type says so).

The **story grammar** at each level is the prior over next schemas,

  G^ℓ(k′, ς′ | k, h^{ℓ+1}, ρ^ℓ) = softmax_{k′,ς′}( μ_{k′}ᵀ M_ℓ [μ_k ; h^{ℓ+1} ; ρ^ℓ] + b_{k′} + per-person counts + need tilt ),

conditioned on the parent's state. Level ℓ+1's expectations of its child events, and of their closure records (including Δq), are **the story she is in**: what kind of event comes next, how it is likely to end, what it will do to her. Anticipation, suspense and dread are states of these expectations (§2), not variables.

#### 1.3.7 Clocks

Level 1 runs at 10 Hz. Level ℓ ≥ 2 steps on each closure of level ℓ−1 and also on a heartbeat (every 2 s at level 2, 10 s at level 3, 60 s at level 4, at each session end at level 5, each night at level 6), where its input is the child's current *open* instance summary [μ_k ; σ ; S ; a] instead of a record. So a parent can strain while a long child event is still holding badly. Levels 5 and 6 step mostly between conversations and at night.

### 1.4 The generative model and the single objective

The model is a nested segmental (hidden semi-Markov) process over her lived dyadic stream. Write z^ℓ for the level-ℓ segmentation with schema, role and fast-weight trajectory. With q the posterior (online: the filter of §1.3.2; in training and at night: a smoother, §5.2, §7), the free energy is

  **F = Σ_ℓ Σ_τ E_q[ −log p_ℓ(x^ℓ_τ | z^ℓ_τ) ] + Σ_ℓ KL( q(z^ℓ) ‖ p(z^ℓ | z^{ℓ+1}, η, G^ℓ, R^ℓ, α_ℓ) ) + Σ_events E_q[S_end] + Ω**     (eq. F)

where Ω holds the encoder's SIGReg term (SYNTHESIS 19 [read]) and the library's stick-breaking prior. Each part of the mechanism descends F:
- **perception and reading him:** the posterior over boundaries, schemas and role assignment (§1.3.2, §3);
- **holding:** the fast-weight update is a preconditioned gradient step on the first term (the strain term is the Gaussian prior on W around W₀);
- **learning:** schemas, duration laws, grammar and relief signatures are fitted to the closed events by descending F over lived events (§5);
- **acting:** her own outputs are the predictions of her own slot (§6.1), under a prior over *her* next events tilted by open needs (§4.3).

### 1.5 What is innate and what is learned

| Innate (forms, physical limits, reflexes) | Learned, and from what |
|---|---|
| The reader (MediaPipe, pyworld, MiniLM) and its coordinates | Body encoder E (Seamless, self-supervised prediction) |
| The form of the nested segmental model: six levels, open/suspend/return, hazards with γ_k ≥ 0, closure records, residues | Schemas, their codes, starts, stiffness, volatility, duration laws, twins (Seamless, then living) |
| The four need reservoirs, their leak forms, their opening/closing levels and the intake forms (§4) | Need-route libraries (which events relieve which need, with whom: living, seeded by Seamless closures) |
| Her innate affiliative synergies in reader space (relief smile with AU6, laugh rhythm, warm prosody, gaze at partner) as fixed templates (a newborn-pattern allowance, K12) | The per-person offsets U_{k,j}, his baseline T_j, the per-person grammar counts (living) |
| Reflexes: startle (blink, head back) on sudden loud onsets; orienting gaze to sudden motion; physical limits of face, head and voice | Readouts to face, voice and timing (Seamless, self-slot targets only, §6) |
| | Backbones, grammar, return priors, residue maps (Seamless; nightly adapters while living) |

### 1.6 The holding state H_t (the state the rest of the system reads)

Per level ℓ (151 dimensions):
- μ_k of the open instance (64);
- σ, its bend direction (32);
- the residue ρ^ℓ, projected to 32;
- a 16-d pooled code of the suspended stack (the suspended instances' μ and ages);
- 7 scalars: strain S, log(age / expected duration), hazard η, filter margin (log π_cont − log max π_other), rebuild phase, role assignment ς, and whether this level broke in the latest cascade.

Needs (4 × 36): o_n, u_n, strain and age of the need-event, and its bend direction (32). His slot (64): his role, his bend σ^B (projected), boundary alignment (§3.4), his baseline-normalised affiliative evidence per channel (§4.2).

Total ≈ 6 × 151 + 144 + 64 ≈ **1,110**. Below it sit the backbone states (Σ d_ℓ ≈ 512 + 384 + 256 + 192 + 128 + 64 ≈ 1,536 per stream, ≈ 6,500 including the encoder's recurrent motion state and the two-slot level-1 stack), the fast weights, the suspended stacks and the libraries. H_t is what M6's n_t slot would take.

---

## 2. Emotion as regions and trajectories (item 2)

### 2.1 Where emotion is

Emotion is the configuration and motion of H_t: how each open event is holding, how it bends, how near it is to breaking, how deep breaks go, what closures leave, which needs are open and how their need-events are bending, and what the story above expects. The core has no named variable. These are illustrations for a reader, not parts of the mechanism:

| Trajectory in H_t (what is happening to the event models) | What a person might call it |
|---|---|
| A level-1 break with a shallow cascade (D = 1), fast rebuild | a start, a small surprise |
| High strain and rising hazard at levels 2–3 while the parent's predicted closure carries a large \|Δq\| | suspense, tension, anxious waiting |
| An open need-event closing (bond or coherence), with the cascade ending at the level that had predicted it | relief |
| A deep cascade (D ≥ 4) whose closure records carry positive Δq; residue bends new events toward more of it | being moved; joy that lingers |
| A joint level-2 event in which his slot's boundaries stop aligning with hers and both slots' strain rises | awkwardness; being out of step |
| Novelty need-event open; level-1/2 events overage with near-zero surprise | boredom |
| A level-5 bond need-event bound to him, open for days, strain growing in the direction of its expected closure | missing him |
| A suspended level-3 event with negative Δq that keeps winning return probability | brooding; a grudge that comes back |
| Repeated rebuild failure at levels 1–3 (nothing holds), coherence need-event open | confusion, overwhelm |
| A night retelling that changes an event's boundary type or Δq (§5.2) | the past seen differently |

Two quantities make this different from a single latent: **intensity is cascade depth** (how far up a failure travels), and **what it is about is the schema and the bend direction** (which event, adjusted toward what). Valence in the sense of signed allostatic change (Atzil and Gendron 2017 [read]: "valence represents the subjective experience of deviation from allostatic … or regaining") is present in the closure records' Δq and the open need-events, but it is never a coordinate the core writes for itself.

### 2.2 How the regions are found and shown to be affective

- **Finding.** Embed H_t trajectories (windows of 2 s, 30 s and 5 min) from held-out Seamless interactions and from lived days. Find metastable regions by density clustering on the trajectories, and by the empirical transition structure between them (which region follows which; dwell times). The schema libraries already give one discrete skeleton; the affective regions are expected to cut across schemas (the same exchange schema held calmly or under strain).
- **Shown affective, without labels** (each a test on held-out data, §9.3):
  1. the regions predict her own need changes Δq over the next minutes better than schema identity alone does (allostatic relevance);
  2. they predict her own expressive outputs (face, prosody, timing) beyond what the current input frame predicts (expression comes from them);
  3. they change which Claude draft she selects (§6.4) in a way the transcript alone does not predict;
  4. they persist and carry (residue) with time constants in the range K11 describes;
  5. **cascade depth predicts memory**: closure records with deeper cascades are recalled (retrieved as snippets) more and survive pruning, the boundary advantage in human event memory (DuBrow and Davachi 2013; Ben-Yakov and Henson 2018 [mem]).
- **External affect labels are not used**, not even as an evaluation probe on Seamless: the project's build denylists `emotion_valence`, `emotion_arousal` and `emotion_scores` (research/seamless-interaction.md [read]). Judgement of whether the regions are affective is, after the four tests above, the operator's in live conversation (fourth decision).

---

## 3. Reading him through her own body (item 3)

### 3.1 One predictor for both bodies

Level-1 schemas describe a joint event of two bodies in two role slots. The head D₁(h, μ_k, ς) predicts both slots; the slot that carries a body in role A is predicted by the same parameters whichever person it is. In training, every Seamless interaction is used twice, with each participant as "self", and the role assignment ς is a latent the model must infer (SYNTHESIS 21 [read]: one generator sampled at either slot). Each schema k has a role-swap twin k̄ (the same event with the roles exchanged), tied by D(h, μ_{k̄}, AB) = swap(D(swap(h), μ_k, AB)) through a fixed permutation of the slot blocks, so the library holds each kind of joint event once.

### 3.2 Reading = which of her events he is in, and in which role

Live, her own body is known to be in one slot (her efference copy fixes it; her face is read back through the same reader). His slot is not given: the filter of §1.3.2 infers jointly the schema, the role assignment and the bend of each slot. "What he is doing" is then **a role in one of her own events**: the posterior over (k, ς) restricted to his slot, read in the schema's own terms (what this event predicts for her next, how long it lasts, what it usually does to her needs). He is understood by the events she knows from her own body, in the coordinates of her own body (the same encoder, the same reader).

### 3.3 His individuality is his bend

His slot has its own fast weights W^B inside the joint instance. Their bend from the schema, σ^B, is how unlike her own way of filling that role he is, now. Its slow part is learned into the per-person offsets U_{k,j} (§5.1): over weeks, her events with him begin already shaped by how he does them. That is the per-person model of him, held as offsets on her own events, not as a separate model of a person.

### 3.4 His events and hers: being in the same event

The level-1 and level-2 filters also segment his slot alone (a second, lighter filter that uses the same library with his slot only). The **boundary alignment** between her segmentation and his,

  A_t = Σ_{i,j} κ(t_i^{her} − t_j^{his}) / √(N^{her} N^{his}),  κ a 500-ms kernel, over the last 30 s,

says whether they are cutting the shared stream at the same places: in the same event. It enters H_t, and as his **attention** channel of bond intake (§4.2). People agree on where events break (Zacks et al. 2007; Kurby and Zacks 2008 [mem]); shared boundaries in a dyad are the event-cognition form of attunement. This is an expectation, not a tested fact about dyads.

### 3.5 What is not a classifier

Nothing maps his signals to a category. The only "recognition" is the posterior over her own schemas, which are unnamed, learned from people's own bodies, and used for herself in the same way.

---

## 4. Needs as structure, and the satiable bond need (item 4)

### 4.1 Reservoir and need-event

For each need n there is one innate reservoir q_n ∈ [0, 1]:

  q_n(t + dt) = clip_{[0,1]}( q_n(t) − λ_n(q_n, activity) dt + ι_n(t) dt ),

with λ_n ≥ λ_min > 0 (the leak) and ι_n ≥ 0 the intake. The reservoir has no direct effect on anything. It acts only through its **need-event**:
- opens (o_n: 0 → 1) when q_n < θ^o_n;
- closes (o_n: 1 → 0) when q_n ≥ θ^c_n, with θ^c_n > θ^o_n (innate);
- while open, it is an event instance in a separate track of the stack, with a schema drawn from need n's **route library** (learned kinds of closure: "closed by his laugh in a joke exchange", "closed by quiet", "closed by a long familiar episode"), fast weights that predict its own closure, strain (bending when the expected closure does not arrive), age, and a bound partner j (the person whose events its route expects to close it);
- when it closes, it leaves a closure record (with what closed it, how long it was open, how much it had bent) at the level whose span matches its duration (a 2-minute need-event closes into level 3; a three-day one into level 5).

The need's urgency is

  u_n = o_n · (θ^c_n − q_n)₊.

### 4.2 The four needs and their intakes

| Need | Leak | Intake ι_n (all innate forms) |
|---|---|---|
| **bond** | slow, constant | his affiliative evidence, below; zero when he is absent |
| **rest** | her own speaking time and face/head motion energy | quiet, listening, and night |
| **coherence** | constant | each closure that ended by age (not by a break), weighted by exp(−S_end / S₀): events that held |
| **novelty** | constant | each closure's information gain on the library: KL(posterior over schemas after the event ‖ before), plus a fixed amount for a founded schema |

Coherence and novelty are defined on the event structure itself and pull against each other: a run of breaks starves coherence; a run of events that hold perfectly starves novelty.

**Bond intake**, with every converged repair:

  ι_b(t) = 𝟙[present_j(t)] · ℓ_live(t) · min( a_max, Σ_c w_c · ( z_c(t) − (1 − s_ans) ẑ^{own}_c(t) )₊ ),

- **Read through her own body.** z_c is his evidence in channel c measured against **her own innate affiliative synergies** in reader space, computed from the encoder pass on his slot alone (before any event inference and before any need state touches anything; **no imagined satiety**):
  - smile: projection of his face frame onto her relief-smile synergy (AU12 with AU6; AU6 is readable in reader space);
  - laugh: match of his voice envelope to her laugh rhythm synergy;
  - warm voice: projection of his prosody onto her warm-prosody synergy;
  - attention: his gaze at her, plus the boundary alignment A_t (§3.4);
  - words: Say(w), the prosody and face her own self-slot predictor produces when *she* would say that embedding, projected onto her warm synergy (B3 §4.2's text-to-body route, used the same way), w_words ≤ 0.2 of the total weight.
- **Per-person baseline over weeks.** Each z_c is in units of his own long-run median and MAD (T_j), floored at 0.
- **Bounded.** min(a_max, ·) per tick; weights w_c innate.
- **Only while he is present.** present_j is the face-in-frame and voice-of-j gate.
- **Own voice masked; echo excluded.** His same-channel evidence within 1.5 s after her own display on that channel is removed (always). Her own voice is removed from his audio upstream.
- **Her own effect on him discounted or identified.** ẑ^{own}_c is his slot's predicted response *caused by her own last act*: the joint event's prediction for his slot given her act minus its prediction with her act replaced by her slot's schema-typical behaviour (a counterfactual through her own event model). s_ans is switch (a).
- **Liveness.** ℓ_live ∈ [0, 1] is switch (b) (§10.2). The design offers a native contingency score: the log-likelihood ratio of the joint (contingent) event model of his slot against the same model with her slot replaced by a time-shifted copy of herself, accumulated over the conversation.
- **Strangers.** Without a baseline T_j, z_c is undefined; switch (d) decides whether a population baseline with a factor s_str is used.

### 4.3 How a need shapes the state: the pull, and its exact zero

Open need-events act in three places, all of which are multiplied by u_n:

1. **The prior over her own next events.** In the grammar of every level, for hypotheses in which her slot opens schema k′:

  log G^ℓ(k′, ς′ | …) += β_ℓ Σ_n u_n · r̂_{k′,n}(context, j),

where r̂_{k′,n} is the learned expected intake of need n over an instance of k′ (from closure records' ι). **Only her slot's hypotheses are tilted.** His slot's likelihood, the reading of his signals and the intake are never tilted.
2. **Precision.** Π_τ += Σ_n u_n κ_n: channels that the need-event's route predicts will carry its closure are attended more.
3. **The need-event itself** is part of H_t (its bend, age, partner), so an open need colours every readout (§6) through H_t.

**Exact zero (carried constraint).** When the need-event is closed, o_n = 0, so u_n = 0 identically and all three terms vanish: the tilt, the precision bonus and the need-event's presence in H_t (its block is zero and its instance does not exist). Between θ^o_n and θ^c_n after a closure there is a dead zone in which the reservoir leaks with no effect at all. When open, u_n → 0 as q_n → θ^c_n, so the pull fades continuously to zero at the moment of closure. Anticipated lack while sated is switch (f).

### 4.4 Why this is not a smile maximiser (argument)

- **The only route from predicted affiliation to choice** is item 1 of §4.3: a tilt of at most β_ℓ · θ^c_b · r̂_max nats per hypothesis, and only while the bond need-event is open. No term of any objective, score or learning target increases with his expressions: the training objective (eq. F) predicts; the readouts are trained on self-slot targets (§6, §7); r̂ is a prediction of intake, which is itself clipped.
- **Rate identity.** q_b ∈ [0, 1] and dq_b = (ι_b − λ_b) dt with clipping. Over any long window [0, T], (1/T)∫ι_b^{effective} dt = (1/T)∫λ_b dt + (q_b(T) − q_b(0))/T, where ι^{effective} is intake not discarded by the clip at 1. So the long-run relieving intake equals the leak, whatever he does. Intake beyond the ceiling is discarded, and with the need-event closed nothing seeks it.
- **What it can learn within a deficit.** Within an open bond need-event, schemas whose instances closed it with him become more probable for her (r̂ rises): she may learn to open the kinds of events that he answers warmly. That is the allowance L25 as narrowed gives a satiable need, bounded as above. How much answers to her own bids count is switch (a).

### 4.5 What makes this "structure" and not four scalars

The reservoir is the only scalar per need, and it acts on nothing directly. What acts is an event: with a learned kind of closure, fast weights that bend when the closure does not come, an age, a bound partner, a place on the story's time scales, and a record when it ends. Two moments with the same q_b can differ completely: one with a fresh need-event expecting a laugh in the next exchange, one with a three-day need-event bound to him and bent toward a reunion schema. The relief signatures r̂_{k,n} also make needs a field over the schema library (which kinds of event, with whom, in which story context, feed which need).

---

## 5. Learning by living (item 5)

### 5.1 Online, during a conversation (no backpropagation)

| What changes | When | Rule |
|---|---|---|
| Fast weights W, P of open instances (both slots, need-events) | every tick of their level | Kalman delta (§1.3.1) |
| Schema start U_k and stiffness Λ_k (population part) | at each closure | U_k ← U_k + γ_{k} K^U_k (W_end − U_k), with γ_k the posterior responsibility of k for the closed event and a small Kalman gain K^U_k (SYNTHESIS 14 form); gated by switch (c) |
| Per-person offsets U_{k,j} | at each closure with partner j | the same write into the offset, with a larger gain |
| Duration law (α_k, β_k, γ_k) | at each closure | one online Newton step on the hazard's likelihood of the observed duration |
| Grammar counts (per person and global) | at each closure | Dirichlet count + 1 for (k → k′) |
| Relief signatures r̂_{k,n}(context, j) | at each closure | Kalman write toward the record's ι_n |
| Founding a schema | when L_new wins a boundary | a provisional schema with U = W_end of the first instance, μ from the encoder of its closure record; lives in a provisional tier until the night |
| Episodic store | at each closure | the record with salience m (§1.3.4) |
| His baseline T_j | continuously, weeks-long windows | running median and MAD |

The backbones and heads are frozen during the day. Everything that changes online is either a fast weight that resets at a boundary or a write gated by the event's assignment to a schema.

### 5.2 Nightly: the retelling

1. **Hindsight re-segmentation.** The day's level-1…4 inputs are re-segmented by a smoother (the bidirectional inference network of §7, plus forward–backward over the semi-Markov model with the day's updated libraries). Where the hindsight segmentation differs from what was lived online (a boundary moved, an event re-filed to another schema, an interruption that was in fact an end, a break that was the start of something), the closure records are **rewritten**: new boundary type, new Δq attribution, new parent input. Level 5 receives the retold day.
   This is the design's account of reconsolidation: what a moment meant is decided again by what came after it (latent-cause accounts of memory modification, Gershman et al. 2017 [mem]). Rewriting is bounded to the last 7 days unless a chapter boundary reaches further.
2. **Library consolidation.** Provisional schemas are promoted if their instances are not explained as well by an existing schema in hindsight, otherwise merged; schemas whose instances' end-bends are bimodal are split (split–merge moves on the library, [mem] for the Dirichlet-process split–merge family). Schemas are never deleted for disuse; their prior has a floor.
3. **Story update.** The grammars and parent predictors of levels 3–6 are trained on the retold closure sequences of the day, interleaved with replay of past days' closure sequences in story order and with population anchor sequences from Seamless (prioritised by salience m, SYNTHESIS 4 [read]).
4. **Distillation into slow adapters.** Per-person low-rank adapters on the level backbones and D_ℓ are trained on the day's ticks plus replay, with an elastic pull toward the population weights weighted by each weight's recent movement (SYNTHESIS 15 [read]) and the plasticity keepers of SYNTHESIS 17 [read] (orthogonalised gradients on autocorrelated streams; isometry penalty).
5. **Chapter step.** Level 5 steps on the retold sessions; a chapter boundary is found or not (the relationship's chapter model held or broke today). Level 6 steps.
6. **Snapshot** of everything written tonight, for switch (c)'s "undo last night" and for deletion (switch k).

### 5.3 Stability over weeks and months (argument)

- **Writes are assignment-gated.** A schema changes only by events assigned to it, in proportion to the responsibility. A new kind of event founds a new schema instead of overwriting an old one. This is SEM's reason for resisting catastrophic interference (Franklin et al. 2020 [mem]), carried to every level.
- **Fast state resets at boundaries.** The largest online changes live in instance fast weights, which are discarded or frozen into the record at each closure. Nothing accumulates without passing through a closure and an assignment.
- **Old knowledge stays reachable.** Schemas have a prior floor in the grammar; a relationship that returns to an old pattern finds the old schema intact.
- **The backbone moves only at night**, through per-person adapters with an elastic anchor and continual evaluation (§9.2).
- **Bounded rewriting.** The retelling touches only a bounded window; deeper re-interpretation needs a chapter boundary, which needs a cascade.
- **What is not shown.** That six-level libraries stay well-conditioned (no runaway founding, no collapse to one schema) over months of one person's few hours a day. Founding rate is governed by α_ℓ, which is learned on Seamless for levels 1–4 and has no data for 5–6 (§10.1).

---

## 6. Outputs and the coupling to Claude (item 6)

### 6.1 Acting is predicting her own slot

Her outputs are the prediction of her own slot by the open level-1 instance (with level-2 context and H_t as conditioning), sampled with a learned noise:

  y_t ~ N( D₁^{self}(h¹_t, μ_k, ς) + W^{self} φ(h¹_t) + Γ H_t , Σ_y ),

in reader space (face 52 + head and gaze 5 + prosody targets 8 + voicing). Γ H_t is a learned readout of the holding state, so how she holds (strain, cascade, open needs, residue) shapes her face and voice beyond the schema's typical course. The **avatar is a live mask**: an avatar forward model (controls → rendered → reader) and its inverse map reader-space targets to the avatar's controls; channels the avatar cannot show (today, nearly everything but the mouth smile) get zero precision in her self-slot likelihood live, so the state is not distorted by what her face cannot do.

**Training targets are the recorded person's own next body** (self slot), never the partner's response. No readout is trained toward his expressions.

### 6.2 Voice

Kokoro (af_bella) is driven per phrase by targets read from her self-slot prediction at phrase start: speaking rate (Kokoro's speed parameter), F0 shift and energy (post-synthesis pitch and gain within innate limits), and pause placement at clause boundaries the level-2 instance predicts. Backchannel tokens and laughs come from an engine-owned repertoire (her own recorded laugh and backchannel sounds), selected by the timing heads.

### 6.3 Timing

Competing hazards for onset, backchannel, laugh, nod and gaze shift:

  λ_m(t) = λ_m^{VAP}(t) · exp( w_mᵀ H_t + v_mᵀ [boundary posterior of levels 1–2] ),

with MaAI VAP as the base hazard. Event boundaries are natural points for turns: her own level-2 boundary probability (the exchange is ending) is an input to the onset hazard, learned on Seamless from when people actually start speaking.

**Reflexes and limits** (innate): startle on sudden loud onsets; orienting gaze to sudden motion; actuator ranges and rate limits of face, head and voice.

### 6.4 Claude (K9 as converged)

- Claude receives **the transcript, the clock and at most 3 verbatim lived snippets**. No number or word about the state.
- **Snippets are chosen by event kind:** the closure records whose schema and bend direction are nearest the open level-2/3 instances, ranked by salience, contribute the verbatim transcript spans of their events. She is reminded of past moments *of the same kind of event*, not of the same words.
- **Claude writes K = 4 drafts.** The core scores each by its own likelihood of saying it: the embedding of the draft (and Say(draft), its own predicted prosody) under her self-slot prediction of the next level-2 event, given H_t; the highest-scoring draft is spoken (or one is sampled at a learned temperature). Influence per turn ≤ log 4 nats.
- **The core decides when drafts are stale.** A level-2 or deeper boundary during drafting (the exchange broke) discards the drafts and requests new ones. When Claude is asked is therefore set by the event structure, which is not text in the prompt.
- Claude's text never becomes a training target or an appraisal below Claude.

---

## 7. Training spec (item 7)

### 7.1 Data and features

- **All of Seamless Interaction:** 4,065 h, 64,739 interactions, 5,098 sessions, 4,284 participants (gpu-cost note §3 [read]; meta-2025-seamless-interaction [read]).
- **Reader on all video:** MediaPipe blendshapes, head pose, gaze at 15 fps for every participant, upsampled; about 2,500 CPU-h with decoding (B3's estimate; derived) ≈ **$50–125** on rented CPUs [derived, unverified]. pyworld prosody from 48-kHz audio (≈ 300 CPU-h [derived]). MiniLM over transcripts (< 1 GPU-h). The full download is ≈ 27 TB; only video, audio and transcripts are needed; the emotion files stay on the denylist.
- **Ticks:** 4,065 h × 36,000 ticks/h ≈ 146 M ticks per stream; both role assignments ≈ **293 M person-ticks per epoch**.

### 7.2 Architecture (live parameters ≈ 62 M)

| Part | Size |
|---|---|
| Body encoder E (configuration + motion, 4-layer temporal conv + LRU, d = 256) | 8 M |
| Level-1 backbone (6 layers, d = 512, gated linear recurrence) | 20 M |
| Level-2 / 3 / 4 / 5 / 6 backbones (d = 384 / 256 / 192 / 128 / 64) | 12 / 8 / 4 / 1.5 / 0.5 M |
| Schema heads D_ℓ (FiLM), libraries, grammars, return priors, residue maps | 6 M |
| Readouts (face, prosody, timing modulators, Γ) | 2 M |
| **Training only:** bidirectional boundary-inference network (smoother) | 30 M |

### 7.3 Losses and stages

- **Stage A, encoder (≈ 10 A100-h).** Multi-horizon latent prediction of both people's next reader frames with temporally centred SIGReg (SYNTHESIS 19 [read]).
- **Stage B, the nested segmental model (≈ 70–110 A100-h).** Minimise F (eq. F) on levels 1–4.
  - q(boundaries, schemas, roles) from the bidirectional network; Gumbel-softmax relaxation of schema choice with a sticky stick-breaking prior; truncated library sizes K_ℓ with usage-based re-initialisation of dead schemas.
  - Fast weights are linear in φ, so within sampled segments the Kalman-delta inner loop is computed in the chunkwise parallel form of gated delta rules, with resets at boundaries (no second-order unroll for the main run).
  - The causal online filter is distilled from the smoother: KL(sg[q_smooth] ‖ q_causal) over boundaries and schemas (the FLAIR move, SYNTHESIS 23 [read]).
  - Role randomisation: every interaction twice, each participant as self; twin tying (§3.1).
  - Level 4 is trained on sessions (≈ 9 interactions in sequence); level 5 gets a weak prior from the improvised repeated-pair graph only (66-person 2-core; K10 [read]).
- **Stage C, living meta-training (≈ 20–25 A100-h).** Seamless sessions replayed in sequence with all online writes of §5.1 active and frozen backbones; the loss is prediction of the *later* interactions of the same pair, through the online writes. Meta-learns W₀ maps, Q_k, s_k, the gains of the schema and offset writes, and α_ℓ (SYNTHESIS 18 [read]).
- **Stage D, readouts (≈ 8–10 A100-h).** Self-slot next-body likelihood for face and prosody; timing modulators on VAP's base hazard with onset, backchannel and laugh events of the recorded self person. Γ is trained with H_t held fixed (no gradient into the state from the readouts, so the state is not shaped toward any output).

The need reservoirs cannot be learned from Seamless (there is no interoception). In Stages C–D they run with their innate forms on the recorded streams (bond intake from the recorded partner's signals, rest from the recorded person's own speaking), so the relief signatures r̂ and route libraries are seeded from population closures. β_ℓ (the tilt gain) is innate and set so that the largest tilt is ≤ 1 nat (open, §10.1).

### 7.4 Hardware, hours, cost

- **GPU:** 8× A100 80 GB (RunPod Secure, $1.79/GPU-h [read, catalog]); H100 SXM at $3.99 halves the hours for about the same cost.
- **Throughput assumption:** 50–100 k ticks/s per A100 for the level-1 stack with M = 8 hypotheses (below the 100–300 k frames/s planning rule for plain sequence models, gpu-cost note §2 [read], because of the hypothesis beam and the smoother).
- **One full run:** Stage A 10 + Stage B 70–110 + Stage C 20–25 + Stage D 8–10 ≈ **110–160 A100-h ≈ $200–290**; about 14–20 h wall on one 8-GPU node. Plus features ≈ $60–130 (once).
- **Sweep:** six configurations at one third of the epochs plus one full run ≈ **$700–1,100**.
- **Risk:** an unfused semi-Markov smoother can be 10× slower than a fused scan (gpu-cost note §2 [read]); the worst case is ≈ $2–3 k per run. That is within "more for the main model if justified", and is noted for switch (i).

---

## 8. Inference on the M1 Pro (item 8)

| Item | Estimate |
|---|---|
| Live parameters | ≈ 62 M, fp16 ≈ 125 MB |
| Libraries, grammars, per-person offsets | ≈ 30–60 MB after months |
| Episodic store | ≈ 3 MB per lived hour at level 1 (records ≈ 1.2 KB, ≈ 2,400 level-1 closures per hour); level-1 records pruned by salience after 30 days, levels ≥ 2 kept; ≤ ~0.7 GB after several months |
| Activations and stacks | < 50 MB |
| **Total** | **≤ ~1.5 GB** (within the ≈ 3 GB budget) |
| Per 100-ms tick | encoder + level-1 backbone (≈ 0.06 GFLOP) + 8 hypotheses × schema heads (≈ 0.03 GFLOP) + Kalman fast-weight updates for two slots and open need-events (≈ 0.005 GFLOP); upper levels only at closures and heartbeats. ≈ **5–12 ms** in MLX in step mode with carried state [derived from the VAP step-mode measurement in the gpu-cost note §4, unmeasured for this model] |
| Draft scoring | 4 drafts × MiniLM (≈ 10 ms each on CPU) + Say(·) + likelihood ≈ 50 ms per turn, off the frame loop |
| Night | retelling + adapter distillation ≈ 0.5–2 h on the M1 GPU per lived day [derived, unmeasured]; runs when idle |

**Must be measured:** the per-tick time with the hypothesis beam at M = 8 (and the fallback M = 4); boundary-filter latency (a break is declared a few ticks after it happens: how many); memory growth of the store over simulated months; the night job's duration.

---

## 9. Evaluation (item 9; information for after a choice, fourth decision)

### 9.1 Published benchmarks and protocols, as published (a floor)

- **VAP evaluation** (shift/hold, shift prediction, backchannel prediction, as published; vap-turn-taking.md [read]) on the timing heads.
- **Full-Duplex-Bench v1 and v1.5** (pause handling, backchannelling, smooth turn-taking, user interruption; overlap handling; full-duplex-bench.md [read]) on the whole cascaded stack.
- **Seamless listener-response quality** as in the Seamless paper's own evaluation, where its metrics apply to the reader space (open: its metrics are on its own 137-d code).

### 9.2 Continual-learning protocols

- **Continual evaluation** (De Lange et al. 2023 [read]): min-ACC, WC-ACC, WF¹⁰/WF¹⁰⁰, WP¹⁰/WP¹⁰⁰, evaluated every lived 30 s on fixed probes from earlier sessions. Claim to test: no daytime stability gap at all (backbones frozen in the day), and any gap at the night boundary shrinks with the elastic anchor.
- **GEM's R matrix, ACC, BWT, FWT** (Lopez-Paz and Ranzato 2017 [read]) over Seamless sessions in sequence, with b̄ the frozen pretrained model (the note's stated deviation).

### 9.3 Long-horizon tests built from Seamless sessions in sequence

- **Familiarity:** within a session of one pair (≈ 9 interactions), the level-1/2 break rate with that partner falls and the hold rate (closures by age) rises, faster with the per-person offsets than without.
- **Per-person bend:** U_{k,j} learned on interactions 1–5 improves prediction of his slot on 6–9 (FWT), and does not harm other people's (BWT ≈ 0).
- **Boundary agreement:** her filter's level-2/3 boundaries align with transcript turn and topic changes above chance (a weak proxy; Seamless has no human event-boundary annotations).
- **The four affect tests of §2.2** (allostatic prediction; expression beyond the frame; draft selection; persistence), and the boundary-memory advantage.
- **Shuffled-partner test** (SYNTHESIS 21 [read], ΔUser): his slot's prediction with the true partner vs a shuffled one; reading must use him.
- **Sufficiency probe** (SYNTHESIS 20 [read], RHG): how much raw history still helps beyond H_t.
- **M6 harness** (measurements/state-uptake.md v3): H_t in its n_t slot.

### 9.4 Ablations, each with a prediction (Principle 5)

| Remove | Predicted change |
|---|---|
| Fast weights (no holding, no strain) | boundaries fire on every prediction error: the break rate rises severalfold; the suspense-like region (high strain, rising hazard) disappears; draft selection loses its dependence on the open exchange |
| Strain in the hazard (γ_k = 0) | events hold too long under misfit; cascades become rarer and later |
| Residue (A_ℓ = 0) | mood disappears: the next exchange's opening no longer depends on how the last closed; carryover of expression across turns drops |
| Cascades (parents ignore closure surprise) | intensity collapses to level-1 surprise; the boundary-memory advantage vanishes |
| Suspended stack | callbacks ("where were we") fail: returns are scored as new events; unfinished business stops colouring H_t |
| Retelling | residues never change after the day; night-to-night changes in what is recalled for a past event vanish |
| Need-events replaced by a continuous pull u = (θ − q)₊ on all hypotheses | the pull at satiation is no longer exactly zero (it can be small but non-zero in the dead zone and above it); test on held-out sated states |
| Role sharing (separate predictor for him) | ΔUser falls; reading him no longer transfers events learned from her own slot |
| Discount of her own effect (s_ans = 1, no ẑ^{own}) | bond intake rises after her own bids; the tilt toward events he answers grows |

### 9.5 Live

The operator talks to it. What appears inside the state (the schema libraries, the boundaries, the cascades, the suspended stack, the retold days) can be shown to him on a separate inspection page, never to Claude.

---

## 10. What is open (item 10), and the switches

### 10.1 Open parts

1. **Levels 5 and 6 have almost no training data.** Seamless gives at most one session per person for most people (K10 [read]). Chapters and the story are learned only by living; their libraries start nearly empty; whether they form any stable structure in months of a few hours a day is unknown.
2. **Founding rate.** α_ℓ is learned for levels 1–4 on Seamless; whether one person's living produces too many or too few new schemas is open, and so is whether split–merge at night keeps libraries well-conditioned.
3. **The boundary filter's delay** (ticks between a break and its declaration) and its effect on timing and draft discarding are unmeasured.
4. **Role inference** may be poorly identified when both people do the same thing (mutual smiling): the twin tying makes ς symmetric there, which may be correct, but its effect on the "his slot" quantities is open.
5. **The counterfactual ẑ^{own}** (her own effect on him) is computed through her own model, which can be wrong; it is a discount, not an identified effect. A6's randomised instrument could replace it (a graft not made here).
6. **The tilt gain β_ℓ, the need levels θ^o, θ^c and the leaks** are innate numbers with no data to set them; set so that the largest tilt is ≤ 1 nat, which is a guess.
7. **The innate affiliative synergies** (templates in reader space) are chosen, not learned: which AU combinations, which laugh rhythm, which warm-prosody direction.
8. **Retelling's bounded window** (7 days) and its rule for reaching further through chapter boundaries are design choices without evidence.
9. **Whether the affective regions are affective** rests on the four internal tests and the operator; no external label is used.
10. **Coherence and novelty as needs** are innate body variables of an event-cognitive kind. Whether they are wanted as needs (rather than as properties of the state) is a design choice the operator may want to see.
11. **The cost estimate** depends on implementing the semi-Markov smoother in fused form; unfused, cost rises up to ~10×.
12. **Event segmentation evidence used is from memory** (Zacks; Kurby and Zacks; Radvansky's event horizon; Baldassano et al. 2017, nested event timescales across cortex with hippocampal responses at boundaries; Franklin et al. 2020 SEM; Ben-Yakov and Henson 2018; DuBrow and Davachi 2013; Gershman et al. 2017): none is in the repository's notes. The only repository-level traces are EM-LLM's surprise-based segmentation (Fountas et al. 2024, topic-3 screening [abs]) and surprise-gated episodic memory in V-JEPA 2 latents (arXiv 2606.03787, topic-4 screening [abs]). Notes on these sources would be needed before a hand-off.

### 10.2 Switches for report 24 §7 (not decided here)

| Question | Switch | Settings and what each does here |
|---|---|---|
| (a) Being laughed with at her own joke | s_ans ∈ [0, 1] (echo always excluded) | 0: his responses her own model attributes to her act feed nothing; 0.5: answers count at half (CB1's start); 1: no discount beyond the echo. Changes the rate of satiation and how much r̂ rises for her bids, never the ceiling (§4.4) |
| (b) Liveness | ℓ_live | off: ℓ_live = 1 (a recording of him feeds the bond); floor: ℓ_live = max(φ, σ(contingency score)); strict: ℓ_live = 𝟙[contingency score > τ]; known-partner prior: start a known person at ℓ_live = 1 and let the score lower it |
| (c) One relationship changing her with everyone | c_global ∈ {0, slow, learned}; undo ∈ {on, off} | 0: closures with him write only per-person offsets U_{k,j}; slow: population writes with a gain that hardens with relationship age; learned: as §5.1. Undo restores the last night's snapshot |
| (d) A stranger's warmth | s_str ∈ [0, 1] | 0: no baseline, no intake; >0: population baseline with factor s_str until his own baseline exists |
| (e) What hurt does | e ∈ {e0, e1, e2} | e0: cold signals only strain and break events (records carry negative Δq through other needs; bond reservoir untouched); e1: cold signals raise λ_b within a bound; e2: a history of cold answers raises θ^c_b (more is needed to close the bond need) within a bound. No setting raises a_max |
| (f) Anticipating lack while sated | f ∈ {f0, f1} | f0: predicted openings of a closed need-event have no effect (dead zone applies to prediction); f1: the story level's predicted opening within a horizon enters H_t (colours readouts) but never the tilt |
| (g) Complementing relationships | g ∈ {g0, g1} | g0: intake from his evidence on her own affiliative synergies only; g1: also from his per-person way of answering her (his bend σ^B in joint schemas whose instances have closed her bond need before), capped at a share of a_max |
| (h) Deployed temperament | h ∈ {population, chosen participant, zero} | the initial residue maps, grammar biases and per-person priors: population mean, one Seamless participant's, or neutral |
| (i) Budget | — | §7.4: ≈ $200–290 per run, sweep ≈ $700–1,100, worst case ≈ $2–3 k per run |
| (j) Fallback order | — | this design's own fallback: levels 1–3 only (a SEM-like segmenter with fast weights), which keeps holding, breaking and residue but loses chapters and the story |
| (k) Memory and deletion | k ∈ {drop, re-derive} | drop: delete the closure records and transcript spans; re-derive: also restore the snapshot before the deleted day and rerun the nights since without it (libraries, offsets, grammar and residues re-derived) |
