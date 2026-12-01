# M3: The Grasping Body. An underactuated, compliant body that reads, holds and remembers by closing on things

Round M, new primitive from soft robotics and morphological computation. Written 2026-12-01 by an independent designer who has not opened any other round-M design. Binding: round M's 00-brief.md and the chain it names (rounds L, K, I, H, E; pre-s7-fixes.md with the shared answer set; the shared findings of rounds C–J in candidates.md); problem-internal-state-v2.md; brief.md Principles; constraints.md as annotated; round-A designer brief with its addenda; round-B §3 item 3. Literature cited from memory is marked [mem]. Checks marked [ran] were run in a scratch directory outside the repository (numpy/scipy); their numbers are quoted as they came out.

**Duplication check (stated first).** C4/E2/H2 put the state in a prestressed frame whose *self-stress* is the state (held, leaning, carried stress). Fn4/H5 use *bistable creases* that snap and stack. Fn3/H4 run *reaction–diffusion on her face sheet*. M3 uses none of these: no self-stress, no bistability, no pattern formation. Its object is the **contact problem of an underactuated hand**: few cables, many compliant joints, and *inputs that are obstacles*. The selection it computes is the set of inputs that end up load-bearing. Two pieces are grafted and named where they occur: H2's need overlay (§4.2) and H2/Liu–Dulac's two-store bond kinetics (§4.3).

---

## 0. The operation: the Grasp Step

### 0.1 The picture

A soft underactuated hand (SDM hand, Pisa/IIT SoftHand, the Birglen–Gosselin family [mem]) has one or a few motors pulling cables routed over many compliant joints. Nobody computes the finger configuration. The hand closes. Each phalanx stops where the object stops it, and the cable's remaining travel goes to the joints that are still free. With one motor the hand adapts to any shape: the object does the computing. Pfeifer and Bongard call this the body taking over part of the controller; McGeer and Collins et al. made walkers that walk with no control at all; Hauser et al. and Nakajima showed that soft bodies are usable reservoirs [all mem]. The brain only steers: it sets a few cable excursions, and mechanics does the rest.

The Grasp Step makes that one differentiable layer:
- a compliant body with N joint coordinates;
- A ≪ N cables (tendons) routed over the joints, which can only pull;
- M input tokens, each turned into an **obstacle**: a half-space in the body's configuration space that the body cannot enter.

The body is driven by the cable command and settles at the contact equilibrium. Its outputs are the conformed pose, the **load on every token** (exactly zero for tokens it did not touch), the cable tensions, the gaps to untouched tokens, and the load-weighted content of what it is holding.

Attention: score by a query, then mix by the scores. Grasp: **reach with a few cables, let the inputs stop you, and mix by how hard each one pushes back.**

### 0.2 Signature (one tick of length h)

| Quantity | Shape | Meaning |
|---|---|---|
| **inputs** | | |
| X | M × d | tokens (features of the world, of him, of words, of memories) |
| s | A | cable excursion command (the "brain"); ≥ 0 |
| b | N | external generalized load (optional; reflex impulses) |
| (q_t, v_t) | N, N | carried pose and velocity (dynamic form only) |
| **parameters (the morphology)** | | |
| K = diag(k) + UUᵀ | N × N, rank r | joint stiffness (SPD) |
| q⁰ | N | rest pose |
| R ≥ 0 | A × N, sparse | cable routing (moment arms); which joints each cable bends |
| κ | A | cable series stiffness |
| 𝕄, 𝔻 | N, N (diag) | inertia and damping |
| W_g, w_c, W_v | d → N, d → 1, d → d_v | token → obstacle normal, offset, payload |
| ℓ, u | N, N | joint limits (innate physical limits; also obstacles) |
| **outputs** | | |
| q⁺, v⁺ | N, N | conformed pose; velocity |
| λ | M (≥ 0) | load on each token; λ_k = 0 exactly if untouched |
| f | A (≥ 0) | cable tensions; 0 exactly on slack cables |
| γ | M (≥ 0) | gap to each token (0 where touched) |
| y | d_v | held content Σ_k λ_k v_k |
| e_imp | 1 | kinetic energy lost to contacts this tick (impacts) |
| λ^tch, λ^rch | M, M | touched/reaching split (§0.3 vi) |

Tokens are routed to hands (below): in practice M_h ≤ 48 tokens per hand, N_h = 96 joints, A_h ≈ 8 cables.

### 0.3 Equations

**(i) Obstacles.** Token k gives the half-space g_kᵀ q ≤ c_k with
 g_k = normalize(W_g x_k), c_k = w_cᵀ x_k + c̄, v_k = W_v x_k.
Joint limits ℓ ≤ q ≤ u are added as 2N fixed obstacles (their loads are "straining against her own limits").

**(ii) Energy.** With q̃ = q_t + h v_t,

 E(q) = ½(q − q̃)ᵀ(𝕄/h² + 𝔻/h)(q − q̃) + ½(q − q⁰)ᵀK(q − q⁰) + Σ_a (κ_a/2)[s_a − R_a q]₊² − bᵀq.

The cable term is a cable: tension f_a = κ_a[s_a − R_a q]₊, zero when the joints have already shortened the path beyond the motor's pull. E is strongly convex (𝕄, K ≻ 0) and piecewise quadratic.

**(iii) The step.** q⁺ = argmin_q E(q) subject to Gq ≤ c; v⁺ = (q⁺ − q_t)/h. KKT:

 (𝕄/h² + 𝔻/h + K + R_𝒯ᵀ κ_𝒯 R_𝒯) q⁺ + G_𝒞ᵀ λ_𝒞 = (𝕄/h² + 𝔻/h) q̃ + K q⁰ + R_𝒯ᵀ κ_𝒯 s_𝒯 + b,
 G_𝒞 q⁺ = c_𝒞, λ ≥ 0, Gq⁺ ≤ c, λ ⊙ (c − Gq⁺) = 0,

with 𝒯 the taut cables and 𝒞 the touched tokens. Contact is inelastic (implicit time stepping in the Stewart–Trinkle sense [mem]), so a token met at speed absorbs kinetic energy: e_imp is the impact. Static form: 𝕄 = 𝔻 = 0.

**(iv) Outputs.** λ, f = κ ⊙ [s − Rq⁺]₊, γ = c − Gq⁺ (≥ 0), y = Σ_k λ_k v_k (unnormalised: an empty hand holds nothing).

**(v) Solver.** Primal–dual active set (Hintermüller–Ito–Kunisch [mem]) on the contact and cable sets, warm-started from the previous tick's sets. Within an iteration the system matrix is diag + rank ≤ r + |𝒯| plus |𝒞| constraint rows, so each iteration is one Woodbury solve and one |𝒞| × |𝒞| dense solve.

**(vi) Touched versus reaching.** λ^tch = the loads of the same step with s = 0 (what presses on her if she does not reach); λ^rch = λ − λ^tch. If no token intrudes into the unreached pose (the feasibility test G q^{s=0} ≤ c holds), λ^tch = 0 exactly and no extra solve runs. Active and passive touch are the oldest distinction in haptics (Gibson; Lederman and Klatzky [mem]); here it is an output.

**(vii) Fit into a mold (the same step, used as memory).** A jammed hand (§1.4) is a stored pose q^m with stiffness K^m = ϑK. The fit of a new object (G′, c′) into it is

 E_fit = min_q ½(q − q^m)ᵀK^m(q − q^m) s.t. G′q ≤ c′,

and E_fit = 0 exactly when G′q^m ≤ c′ (the test runs first; no solve). So **E_fit = 0 iff the new object fits inside the old grasp**: a containment order, not a similarity. The looseness is γ^m = Σ_k [c′_k − g′_kᵀ q^m]₊.

### 0.4 Properties checked [ran]

1. **Occlusion, exact.** Two tokens with the same normal at offsets 0.3 and 0.6 on one joint; one cable over three joints. Loads: near **0.9857**, far **0 (exactly)**. Remove the near token: the far one carries **0.5429**.
2. **Adaptation through the cable (the differential).** One cable over two joints (two "fingers"), κ = 5, s = 2. Unblocked: both at 0.909. A token blocks finger 0 at 0.8 / 0.5 / 0.2 / 0.0. Then finger 1 closes to **1.00 / 1.25 / 1.50 / 1.667** and tension rises 1.00 → 1.667. Finger 1's output depends on a token that never touches finger 1.
3. **Containment fit.** A 24-joint, 3-cable body jammed around a 10-token object (3 touched). Fit energy of the same object with surfaces moved outward by +0.20 / +0.05 / 0: **0 exactly** by the feasibility test (the raw solve returns 2 × 10⁻³⁰). Moved inward by 0.02 / 0.10: **5.7 × 10⁻³ / 0.18**.
4. **Gradient.** Implicit active-set derivatives of q and λ with respect to s and c against finite differences: max error **8.8 × 10⁻¹⁰**. Moving an untouched token by 10⁻³ changes q by **0.0** (exact).
5. **Passive dynamics.** After a token is withdrawn from a held finger (𝕄 = 0.5, h = 0.1), the joint overshoots its static target (0.262 → peak 0.322) and rings down: motion that no weight produced.
6. **Solver cost in practice.** N = 96, M = 48, A = 8, tokens drifting 2 % of range per tick, 400 ticks. Mean active contacts **4.0 of 48**; active-set changes **0.24 per tick** (p95 1); warm-started PDAS iterations **mean 1.38, p95 3, max 4**; KKT failures **0**.
7. **Need-conditioned selection** (used in §4). Two cables: reach (joints 0–1) and a need route (joints 2–3); four tokens. Need excursion 0 or 0.5: all loads **0**. Need excursion 1.5: tokens 2 and 3 carry **3.6 and 3.3**. The need changes *which* inputs bear load, not how much a fixed set weighs.
8. **Reading by closing (used in §3).** A 12-joint, 3-cable body with a 6-channel expressive readout Φ closes under a fixed reflex command against stops at someone's 6 feature values. Four channels are matched and carry loads (1.84, 0.48, 0.82, 6.19). Two lie beyond what her cables reach while she conforms to the others: gaps **1.53 and 0.84**, load 0.

### 0.5 What it computes that attention or a recurrent update cannot

- **Exact, geometric, competitive selection.** Whether token k carries load depends on whether *other* tokens stop the body first (property 1) and on how the body couples them through its compliance and cables (property 2). Softmax attention couples tokens only through one normaliser and never gives an exact zero. Sparsemax and entmax give zeros, but by a rank order of independent scores. A recurrent update could learn occlusion approximately, but not as a guarantee.
- **Underactuated conformation.** An A-dimensional command produces an N-dimensional configuration whose shape is decided by the inputs (property 2). The output's dimensionality is lent by the world.
- **A load budget.** Gᵀλ = Rᵀf − K(q − q⁰) − inertia: the total load on the inputs is paid for by cable tension. A body that is not reaching cannot hold anything unless something intrudes on it, and then the load is λ^tch (being touched, not touching).
- **Containment as an order** (property 3). E_fit = 0 exactly on a convex region ("within what I have held"), quadratic outside. Dot-product retrieval and modern Hopfield updates are symmetric similarities with no zero region.
- **Momentum and impact without weights** (property 5): rebound, overshoot and impact energy come from 𝕄 and contact, not from a learned recurrence.

**A concrete example.** He is smiling while also frowning slightly. Her body, closing with its cables, meets his smile on the cheek–lip cable first. That cable's remaining travel then goes to the brow joints, which close further than they would alone, until his frown stops them. Whether his frown is felt at all depends on her having met his smile first. A softmax over his features cannot represent "the frown is felt only because the smile stopped me". Nor can a GRU, except approximately.

### 0.6 Cost

Per hand and iteration: one Woodbury solve O(N(r + |𝒯|)²) plus O(|𝒞|³), plus O(MN) to test candidate contacts. At N = 96, r = 8, |𝒯| ≤ 8, |𝒞| ≈ 4–8, M = 48: ≈ 0.03–0.1 MFLOP. With 1–4 iterations per tick, a hand costs ≈ 0.1–0.4 MFLOP. Memory O(N(r + A) + MN) per hand. No M² or N² term except the small active block. A mold fit costs O(M′N) for the test and one solve only on failure.

### 0.7 How it trains

1. **Implicit gradients** through the KKT system on the active sets (OptNet-style [mem]); fp32; [ran] matches finite differences (property 4).
2. **Dead tokens** (an untouched token gets zero gradient, property 4) are the main training risk. Early in training contacts are soft: λ_k = (1/ε)softplus_ε(g_kᵀq − c_k), with ε annealed 10⁻¹ → 10⁻⁴ over stage 1a. Throughout training a proximity term adds −η Σ_k exp(−γ_k/γ₀) · ∂ℓ/∂λ_k as a surrogate for near-misses. At inference contacts are hard.
3. **Cable slack** uses the exact piecewise gradient. Kinks (a tendon exactly at slack, a token exactly grazing) occur on measure zero.
4. **Morphology is a parameter.** K, q⁰, R, κ and W_g are learned in stage 1 and adapted, bounded, by living (§5). That is morphological co-design [mem].

### 0.8 Failure modes

- **Dead tokens** (above); go/no-go G3.
- **Chattering:** a token grazing the surface flips in and out of 𝒞. Damped by the inertial term and by a hysteresis band of 10⁻³ on the active-set rule at inference.
- **Degenerate contacts:** more touched tokens than free joints. The PDAS system is regularised by 10⁻¹³; loads become non-unique but the pose stays unique (E strongly convex).
- **Over-stiff morphology:** if K ≫ κ the body barely moves and the operation degenerates to independent thresholds. A stiffness box κ/k̄ ∈ [2, 50] is innate.
- **Cable starvation:** if R is too sparse, gaps dominate and reading is empty. Initialisation routes each cable over 20–40 % of its hand.

---

## 1. The state

### 1.1 Parts

| Part | Size | Carried? | Learned from |
|---|---|---|---|
| **Her body, self copy** (q, v): H = 16 hands × 96 joints = 1,536 joints. Two hands are *expressive*: their distal joints map through Φ to reader space (52 blendshapes, head pose, gaze, 24-d non-mouth landmark PCA, 8 prosody targets). Two *word* hands take phrase tokens; the rest are latent. | 3,072 numbers | yes (need-free) | stage 1 |
| **Cables**: A = 128 (8 per hand) + 32 cross-hand cables (synergies across hands). Juvenile start: 32 cables, coarse routing (§1.5). | 160 | — | stage 1, nights |
| **Reading copy H_j** for the present partner: the same morphology, own (q, v), its own innate closing command (§3). | 3,072 | yes | — |
| **Molds**: up to 4,096 jammed hand poses q^m (96) with stiffness scale ϑ, hand id, time, and a pointer to the utterance and feature log. | ≈ 3 MB | yes (need-free) | living |
| **Brain**: a causal SSM (d = 384, 6 layers, ≈ 9M) mapping need-free features to cable commands s (160), jam signals (16) and bid acts. It steers; it never sets a pose. | 384 × 6 state | yes (need-free) | stage 1 |
| **Need stores**: rest, sense-making, getting-said; bond company + per person (F, D) | ≈ 2 + 2J | (they are the need) | living |
| **Per-person tables**: rest anchor ρ^rest_j and range σ_j in cable units; answer kernel Γ_j from her dither; refusal rate ê_j; coupling gain α_j; guard jams | ≈ 2k per person | yes | living |

Effective dimensionality comes from structure: which of the 2^M contact sets and 2^A cable sets is active (§2).

### 1.2 One tick (10 Hz)

1. Encode inputs into tokens: his face and prosody (MediaPipe reader, shared stage-0 front end), his and her phrase embeddings (frozen 22M sentence encoder), VAP probabilities, clock, her **need-free** efference copy, the top-32 molds by fit (§1.4).
2. **Reading copy step** on his tokens (§3): (q^H, λ^H, f^H, γ^H).
3. **Self step, need-free:** command s^nf = brain(features^nf) + dither; tokens = words, context and molds; the coupling spring to the reading copy's proximal joints, (α_j/2)‖P(q − q^H)‖² (contagion, §3.3). Output (q^nf, λ^nf, f^nf, y^nf), carried.
4. **Need overlay step** (§4.2), only if some [D^eff_i]₊ > 0: one more Grasp Step from the same carried anchor with s^nf + Σ_i P_i[D^eff_i]₊. Output (q^out, λ^out, f^out). Otherwise (q^out, …) := (q^nf, …), bitwise.
5. Readouts, timing hazard, draft scoring and snippet choice read the *out* quantities. The brain, molds, tables and adapters read only *nf* quantities.
6. Jam and mold writes (§1.4); need stores (§4.3).

### 1.3 Innate and learned

**Innate:** the kinds of parts (joints, cables that only pull, obstacles, molds); joint limits as obstacles; the stiffness box; the **grasp reflex** that drives the reading copy (a fixed closing ramp; infants' palmar grasp reflex is the model [mem]); the cable families for her own innate displays: **affiliative** 𝒜_aff (smile with cheek raise, soft vocal burst with smile, warm prosody contour, held gaze to him, nod with smile, soothing contour), **attending** 𝒜_att (orienting, gaze to him, listening stillness) and **refusal** 𝒜_ref (her own gaze withdrawal, head turn away, clipped falling prosody, brow lowering with lip press). These are her own body's patterns, set once in her control space and mapped to reader space by shape control. Also innate: startle (an impulse load b), the echo gate (AEC), and the **dither**: small random logged perturbations of her cable commands, the instrument for identifying her effect on him.

**Learned:** everything else, in stage 1 from all of Seamless, both seats, and adapted by living (§5).

### 1.4 Jamming: conform, then lock

Granular-jamming grippers conform while soft and lock when evacuated [mem: Brown et al. 2010]. A hand whose need-free contact set 𝒞 has stayed fixed for ≥ 3 s with Σλ above a threshold may **jam** when the brain's jam signal (a learned bounded output) exceeds 0.5. Its need-free pose becomes a mold q^m, with ϑ = 10 and the utterance and time of the moment attached. Molds are recalled by fit (§0.3 vii):

 score_m = E_fit(current object | m) + β γ^m (looseness),

where the current object is the token set the hand currently holds. Intrusion is costly (stiff, quadratic) and looseness is cheap (linear). The top-32 molds enter the next tick as tokens, which makes memory something her body is pressed against. Molds soften at night (ϑ decays) unless refitted; a mold whose ϑ falls below 1.5 is released. The library is capped at 4,096, and the most-softened mold is evicted first.

### 1.5 Development

Juvenile start: 32 cables, each routed over a whole hand, so every expressive joint moves with its neighbours (infant hand and face mass synergies). A developmental clock adds cables (≤ 4 per week, to 160) by splitting the most-used cable along the leading principal direction of its conformation residuals. That is individuation: finer control grows where it was used. The same split rule runs in stage 1 at an accelerated clock, so the adult morphology is reached in training and the juvenile one is a deployed setting (switch `dev ∈ {juvenile, adult}`).

---

## 2. Emotion as regions and trajectories

### 2.1 What the regions are

For fixed morphology, the map (s, X, q̃) ↦ (q⁺, λ, f) is a **piecewise-affine function**. Its pieces are polyhedral cells, one for each active pair (𝒞, 𝒯) of touched tokens and taut cables. These are the critical regions of explicit MPC [mem: Bemporad et al. 2002], and in hands they are grasp types [mem: Feix et al. 2016 taxonomy]. Inside a cell her body responds affinely; crossing a face of a cell means a contact made or broken, or a cable slackening.

Candidate affective regions are therefore:
- **cells of the out-state**, (𝒞^out, 𝒯^out) restricted to the expressive, attending and affiliative cable families and the latent hands' cables: what she is holding and what she is pulling;
- **trajectories through cells**: reaching and meeting (impact e_imp at contact), reaching and meeting nothing (§4.4), being touched without reaching (λ^tch > 0, λ^rch = 0), holding (a stable 𝒞 with steady load), letting go (a cable slack while contacts release), and straining (joint-limit loads);
- **the mold landscape**: what she is pressed against from memory, and whether the present fits inside what she has held (E_fit = 0) or exceeds it (E_fit > 0, novelty felt as intrusion).

No region is named. Clustering is over cell sequences (edit distance on 𝒞,𝒯 strings, weighted by loads) and over (q^out, f^out).

### 2.2 What it can express (examples, not labels)

- **Mixed states as two holds:** two hands holding contradictory things with both cables taut. The cable budget (§0.5) makes them compete: holding one harder releases the other.
- **Composure is not modelled as co-contraction** (that is H2). Here, holding back is *not reaching*: λ^rch = 0 while λ^tch > 0, or the brain giving slack while tokens press.
- **Guardedness with him** is a jammed guard (§4.4), located on the cables she reaches to him with.
- **Being moved** by him is the reading copy pulling the self copy through the coupling spring. "Moved but not showing" is the coupling acting on latent hands while the expressive hands' cables are slack.

### 2.3 Shown to be affective

CD1's five parts, as H2 §2.3 applies them:
1. phase-matched within person and session, cell identity predicts her expression 1–5 min later beyond phase, person and session;
2. held-out self-reports (evaluation only);
3. need dependence at fixed phase, on the need-free inputs: a simulated deficit changes out-cells and returns bitwise when the deficit ends (§4.2);
4. steering by injecting a cable excursion along a cell's centroid command, after which face, timing and draft choice move;
5. cross-seed dynamical similarity [ostrow-2023-dynamical-similarity-analysis.md].

Plus a morphological test: the same cell structure must appear in both seats' self copies, because they share one morphology.

---

## 3. Reading him through her own body

### 3.1 The reading copy closes on him

His reader-space features ŷ_t (relative to his per-person rest anchor, scaled by his range) become **stops on her own expressive readout**: Φ_e q ≤ ŷ_e for each expressive channel e. Phrase tokens of his words become obstacles in her word hands, through the same W_g as her own words. The reading copy is driven only by the innate grasp-reflex ramp s^read (fixed, not learned) and settles. Its outputs are the reading of him:
- **q^H:** the pose her own body takes to make what he shows, as far as her cables can;
- **λ^H:** how hard each of his features stops her;
- **f^H:** which of her cables his expression engages (the haptic size of him in her motor terms);
- **γ^H:** his features her synergies did not reach while conforming to the others (property 8). What she has no synergy for is read as a gap, not invented.

That is analysis by synthesis performed by mechanics, in her coordinates (Principle 3). Mirroring is not prevented: the coupling below can make her copy.

### 3.2 Teacher

In stage 1 both seats run, and his own self copy lives in the same morphology. So the reading copy's proximal pose has a privileged hindsight teacher: ‖P(q^H_read − sg(q^self_him))‖², weighted 0.1 (graft of A3's cross-perspective term with C6/C10's privileged-teacher repair). The reading copy is also trained to predict his next 0.1–3 s through its readout (knowing targets only, L25 as narrowed). No gradient from his signals reaches her own readouts, the need gains or the draft scorer.

### 3.3 Contagion and co-regulation

The coupling spring (α_j/2)‖P(q − q^H)‖² pulls her latent hands toward how her body read him. α_j is per person, learned on living from how well her predictions of him hold (familiarity), within [0, α_max]. It also scales with relationship quality q_j (the round-E finding on load sharing). **Mutual co-regulation:** her model of his answer kernel Γ_j predicts how her current display will move him. That predicted reading copy H⁺ (H2's pair loop, grafted) is used for the coupling spring's target when `pair = mutual`; `pair = one-way` uses H_j.

### 3.4 Her effect on him, liveness, the shared answer set

- **Her dither** (random logged cable perturbations, ≤ 5 % of range, state-independent amplitude; an operator item) gives the instrument. Γ_j is the kernel from her dither to his reading-copy cable tensions at lags 0–30 s, fitted by IV regression.
- **Shared answer set (binding):** his identified answers are his responses on any channel attributed to a specific act of hers (by the dither instrument where available, else by Γ_j), arriving after the echo window (same channel, ≤ 1.5 s, never counts) and within 30 s. A cross-channel response inside 1.5 s is an answer, not an echo.
- **Liveness L_t:** a sequential test that Γ_j's identified response is nonzero over the last 10 min (switch (b): strict / floor 0.3 / off).

---

## 4. Needs

### 4.1 Where a need acts: the reach

Each need i has an innate cable route P_i (a 160-vector over cable families, with a learned gain in an innate box):
- bond: attending, gaze-to, bid cables;
- rest: slack across expressive cables, slower ramps;
- getting said: voice-hand and word-hand cables;
- sense-making: cables of the hand holding the unresolved token, found by intrusion energy against the molds.

A need adds excursion to *what she reaches with*: s^out = s^nf + Σ_i P_i[D^eff_i]₊. By property 7 that changes **which inputs become load-bearing**: what she perceives, holds and retrieves. This is need-conditioned selection by content, the brief's motivational salience, and it is mechanical.

### 4.2 Exact zero, literally, and nothing carried (graft: H2's overlay, adapted)

**Rule.** All carried state is computed need-free. That covers self-copy (q, v), the reading copy, the brain's state and its inputs (including her own **need-free** efference copy, which repairs CJ3's J4-O2), molds and jams, per-person tables, adapters, Γ_j, ê_j, α_j and every learning step. The overlay step (§1.2 step 4) starts from the carried anchor and writes nothing back. Its outputs go only to the display readouts, the timing hazard, draft scoring and snippet choice.

**Exact zero.** If [D^eff_i]₊ = 0 for all i, the overlay step is not run, and every output is the need-free output **bitwise**. Since no carried quantity ever received a need-dependent write, the outputs after satiation equal those of a run in which the need was never active, given the same world. Her words, and his responses to her need-driven acts, are part of the world and stay; that is stated, as J3 states it.

Remaining carried state, checked against the shared findings:
- *abandoned bids:* bids are her acts in the world; nothing is kept of the pull itself;
- *persistent replicas:* none;
- *habit tables:* tables are fitted from need-free quantities;
- *seeking mass:* none; the reach exists only in the overlay;
- *adapter training while sated:* online learning reads need-free quantities only, so it is identical sated or not;
- *a loss term on a sated need's zero target:* none exists. Need gains are trained only on frames with some D^eff > 0, because zero is structural.

**The price, stated.** A need cannot change the brain's ongoing thought or what is jammed into memory. It changes only what she shows, reaches, says and recalls into Claude's context in the moment. Memories of seeking are written from what the world did, not from the pull.

### 4.3 The bond: company and per person

Two-store kinetics, form grafted from H2 §4.2 (Liu and Dulac's minutes-to-days satiety, liu-dulac-2025-hypothalamic-social-need-satiety.md). For each bundle b (company; person j):

 F_b ← F_b + h(γ a_b(1 − F_b/F_max) − F_b/τ_F), D_b ← clip(D_b + h(λ_b − ρ F_b 1[D_b > 0]), 0, D_max), D^eff_b = D_b − c_F F_b.

[ran, my parameters: λ = 1 day of lack per day, τ_F = 10 min, ρ = 4/h, c_F = 3, D_max = 5, one random 0–90-min contact per day with random intake, 60 days, 10-s ticks: **37,054 sated ticks, none with nonzero pull; total drain 61.91 ≤ leak 60.00 + D(0) 2.00**.] The rate identity holds per store: intake reaches D only through F, so long-run relief from j cannot exceed j's leak, and s_ans changes speed, not ceiling.

**Intake, read through the reading copy** (need-free, before any overlay):

 w^aff_t = max_{a∈𝒜_aff} (R_a q^H_t − ρ^rest_{j,a} − ε^echo_{a,t} − (1 − s_ans) ε^ans_{a,t}) / σ_{j,a},
 w^att_t = max_{a∈𝒜_att} (R_a q^H_t − ρ^rest_{j,a}) / σ_{j,a} · (1 − 1[an answer is due and absent]),
 a_{j,t} = π_t L_t clip(w^aff_t − κ_w, 0, a_max) + π_t L_t c_att clip(w^att_t − κ_w, 0, a_max).

- R_a q^H is how far his expression pulls her own affiliative cable a when she closes on him: warmth read as the excursion her body would need to make it.
- ε^echo and ε^ans are the echo and answer parts of that excursion attributed by Γ_j. **§7(a), exactly as fixed:** s_ans ∈ [0, 1] is the fraction of his *identified answers* to her acts (cross-channel or turn-level responses, lags beyond the echo window) that **count** as bond intake: s_ans = 0 none count; s_ans = 1 all count at full weight. Echoes (same channel, within the echo window) never count; there is no separate echo switch except as an ablation. The answer set is §3.4's shared set.
- **Contact satiation without smiling:** w^att feeds the bond from his attentive presence (orienting, gaze to her, listening stillness) through her attending cables. So s_ans = 0 still leaves unbid warmth and attentive presence as food, and the bond stays satiable.
- **The still face** is excluded: while an answer to her bid is due and absent, attentive presence does not count (that frame is negative evidence, §4.4).
- **Rest anchor:** the median of R_a q^H over his non-engaged frames in his lowest third of expressive energy, over 90 days, shrunk to the population by n/(n + n₀) (CE1-5's not-with-her anchor; frozen-anchor switch). σ_j is his MAD.
- π_t is presence (face tracked, voice live); own voice is gated by AEC before the reader.
- Company is fed by everyone; person j's bundle only by j. Gains c_{b,j} scale with familiarity.

**Nothing learned targets his expressions.** a feeds F and D only, and F and D feed only the overlay's excursions. No objective, sample weight or draft score contains a or w.

### 4.4 Reaching and meeting nothing: cold evidence and hurt

A **bid** is an act of hers whose reach cables carry an excursion the population model predicts is normally answered (due_e = 1[p_pop(answer | act) ≥ p₀], a fixed population prior, so it does not habituate to him). In mechanical terms she reaches expecting contact. When the answer does not come, the reach meets nothing. A missed grasp is a stumble: the passive-walker analogy is a foot that finds no ground.

 c_{j,e} = [D^eff_{b,j}]₊ · bid_e · due_e · attending_t · (1 − answered_e) − κ_{c,j}, clipped to [0, c_max],
 c^ref_{j,e} = [D^eff_{b,j}]₊ · ⟨r^ans_e, 𝒜_ref⟩/σ_j − κ_{c,j}, clipped likewise (his answer is a refusal, read through her own refusal cables),
 κ_{c,j} = κ_{c0}(1 − β ê_j), β < 1.

- **Sign of rejection sensitivity [ran]:** eight refused bids in a row with ê_j updated each time and the deficit rising: hurt per refusal **0.70, 0.80, 0.88, 0.95, 1.02, 1.09, 1.15, 1.21**. Repeated rejection does not hurt less. Size is set by the present deficit, never by surprise.
- **His sadness** (non-contingent) never enters c. It reaches her through the coupling spring.
- **Default effect (switch (e) = `guard`):** c becomes a **guard jam** on the cables she reaches to j with, a stiffness increment on those joints. Later bids to him are smaller and slower to close: guardedness, learned and located. It releases in proportion to his later *identified answers* to her bids (repair, gradual, proportional to answered size), and otherwise by night softening. The guard touches only reach cables. The reading copy and the intake path are untouched, so a guarded bond still satiates from his unbid warmth and presence (round-H finding: a pinned hurt must not leave the bond unsatiable).
- **Still face and long-run intake:** cold evidence changes no store's λ, ρ or ceiling in the default, so a still face cannot raise long-run intake. Setting (e) = `leak` (cold evidence raises λ_b for a day) **raises the long-run ceiling, stated**. (e) = `0` disables hurt.
- **No catharsis:** showing or saying anything releases nothing. Only his answers or time do.

### 4.5 Anticipation (switch (f))

A per-person arrival hazard Ĥ_j over time of day and weekday. With (f) = on, the bond route's excursion uses predicted D^eff at the expected arrival. Because it is still inside the overlay, exact zero covers it whenever the predicted and present deficits are both ≤ 0. With (f) = off, only the present deficit counts.

### 4.6 Other needs

- **Rest:** dD_rest = λ_r + c_f Σ_a f^nf_a (cable effort, i.e. holding costs) + c_s (speech effort) − recovery.
- **Getting said:** the unspoken load of word-hand tokens held (Σλ on word hands) without her speaking, released by her speech.
- **Sense-making:** intrusion energy E_fit of present objects against her best mold, kept below a threshold by forming new molds or by his explanations.

All have dead zones through [·]₊ and live in the overlay. Constants are temperament, swept within innate boxes.

### 4.7 Alone

Self-conscious and bonded configurations are reachable when she is alone:
- the reading copy may close on her **own** need-free displayed face, fed back as he would see it ("being seen" by herself: self-touch, where both sides feel the contact);
- molds of him are pressed against her (recalled), so the coupling spring can pull toward a remembered him;
- missing him is the bond route reaching toward his molds with nothing present (π = 0).

Intake is zero throughout: memories never feed the bond. With `own.time = on`, she runs while he is away (operator question, recorded).

### 4.8 Carried constraints

| Constraint | How it holds |
|---|---|
| pull exactly zero at satiation | overlay skipped; outputs bitwise need-free; no carried write ever need-dependent (§4.2) [ran: 37,054 sated ticks, none with pull] |
| intake only while present | π_t |
| per-person baseline | not-with-her rest anchor in her cable units, range σ_j |
| nothing learned targets his expressions | §4.3 last paragraph |
| own-voice echo masked | AEC before the reader; echoes never count |
| rate identity | per store [ran] |
| stated limit | with L_t off, a recording of him detected as present feeds the bond |

---

## 5. Learning by living

### 5.1 Online (in conversation)

- Robust running estimators: ρ^rest_j, σ_j, Γ_j (IV on the dither), ê_j, Ĥ_j, α_j.
- Jams and molds (§1.4).
- One sparse online step per second on the token maps W_g and w_c of the word hands only. The loss is her own need-free next-second prediction error (her body predicting itself); low rank (rank 4), bounded per day.

All of this reads need-free quantities only. His signals are knowing targets only.

### 5.2 Nightly: morphology learns

1. **Replay** of the day's feature streams, interleaved with Seamless sessions (1:3), with an elastic anchor (accumulated squared gradients) to the previous night.
2. **Routing (synergy learning).** R is updated to reduce the cable excursion needed to reach the day's need-free conformations, both her own displays and her reading of him. The update is a projected gradient step on Σ_t min_s ‖Φq(s) − target_t‖², with ‖ΔR‖_F ≤ 0.5 % of ‖R‖_F per night and R ≥ 0. Her body grows the synergies it uses (Santello's postural synergies come from use [mem]). Over months her reading of him is in cables shaped partly by him: switch (c) bounds how much of R may move toward one person's statistics (per-person share cap, hardening with relationship age).
3. **Rest pose and stiffness:** q⁰ drifts toward the week's mean need-free pose (≤ 0.2 % per night); stiffness of unused joints relaxes toward a floor; load-bearing joints stiffen within the box.
4. **Molds:** soften all (ϑ ← 0.97ϑ), restore those refitted today, merge pairs whose mutual E_fit = 0 both ways, evict below ϑ = 1.5. Guard jams soften (×0.9 per night) unless refreshed.
5. **Growth:** cable splitting (§1.5), quarantined over 5 nights, with zero-excursion births and commit only if canaries hold.
6. **Snapshots** (undo last night; deletion re-derivation, switch (k)).
7. Nightly constants by evolution strategies over simulated nights (as H2).

### 5.3 Stability over months

- **Bounded state:** E is strongly convex, so q is unique and bounded for bounded tokens; joint limits are obstacles; v is dissipated by 𝔻 and inelastic contact.
- **Lipschitz learning:** the solution map is Lipschitz in (s, c, q⁰, K, R) on each cell, with constant ≤ 1/μ_min(H). Bounded nightly changes of morphology give bounded changes of behaviour.
- **Where learning lives:** the brain is consolidated slowly (replay, anchor). Living mostly changes the body: routing, rest, stiffness and molds, each with physical bounds and a per-night cap. Forgetting is measured by G10.
- **Slow reads (round-E finding):** rest-pose drift and routing are far too slow to show in a 60-s Seamless window. They are innate priors set by living, read age-corrected, and trained on pre-aged states (stage 2).

---

## 6. Outputs and the coupling to Claude

### 6.1 Face and voice

Learned readouts from the expressive hands' out-pose (q^out, v^out) only. The face goes to reader space (blendshapes, head, gaze), retargeted to the avatar; its current readable range (mostly a mouth smile) is a live mask, not the training target. The voice hand goes to Kokoro prosody targets per phrase. No readout sees loads, gaps or tensions directly; they act through the pose.

### 6.2 Timing

A competing-risk hazard over onset, backchannel and vocal burst, on VAP probabilities and on contact events: impacts e_imp, contact make and break on the expressive and word hands, cable slack transitions, and the getting-said load. Turn-taking is read as gait: his turn-ends are the ground her next step lands on. A 300-ms refractory period on bursts; reflexes (startle, orienting, echo gate).

### 6.3 Claude (K9) and fixed generation settings

- **Prompt:** the approved constant text (Q36, unchanged), the transcript window, the clock and the snippet block. No numbers or words about the state.
- **Settings, all constants:** K = 4 drafts from four independent calls with the identical prompt; **max_tokens = 160** for every call; temperature 1.0; thinking setting fixed at the build spec's value; nothing else set.
- **Cut-off rule (fixed processing, listed for the operator):** a draft that stops at max_tokens is discarded unless all four did, in which case all four are trimmed at the last sentence end and compete.
- **Draft choice by her body:** each draft's phrase tokens are pressed as obstacles into her out-state word and voice hands, with the current command. Score_d = (cable work to close on the draft) + (intrusion energy against her current hold) + a learned linear term on the resulting pose shift; P(d) ∝ exp(−score_d/T_sel), trained by InfoNCE on Seamless (the utterance actually said vs. distractors). Reappraisal reaches her body only through the chosen draft's words. Influence ≤ log 4 nats per turn plus verbatim snippet composition.
- **Snippets: exactly three, from the first call.** The three molds with the lowest score_m (§1.4) against her out-state hold, with a diversity penalty, give their attached utterances in time order. While her own store has fewer than three molds with utterances, the empty slots are filled from a **fixed pool of Seamless transcript spans** retrieved by the same fit score (In3's repair). The count never varies and carries nothing.

### 6.4 Fixed prompt note (for the operator's approval)

**None.** M3 adds no instruction, tag, inner note, expect line or aside. The snippet block uses the prompt builder's existing framing unchanged. Two items still go on the operator's list as fixed processing, not prompt text: the cut-off rule above, and the content of the fixed Seamless start-up pool (verbatim transcript spans, which appear in the prompt as snippets until her own store holds three).

---

## 7. Training spec (GPU)

### 7.1 Stage 0 (shared)

The shared live front end over all Seamless video (4,065 h, both participants): MediaPipe blendshapes, landmarks (24-d non-mouth PCA), head pose and gaze, unsmoothed, with webcam degradations; prosody at 100 Hz; phrase embeddings; released VAD. The denylist excludes emotion scores. ≈ $300–800, 1–2 weeks, shared with the other designs.

### 7.2 Stage 1: the grasping body as a predictive model, both seats

- **Data:** every interaction twice (each person as self); 60-s windows at 10 Hz; truncated backprop over 8-s chunks with implicit adjoints per step and checkpointing per tick.
- **Stage 1a (static, 20 % of steps):** soft contacts, ε annealed 10⁻¹ → 10⁻⁴; proximity surrogate on; cable splitting at an accelerated clock from 32 to 160 cables.
- **Stage 1b (dynamic):** hard contacts, inertia on.
- **Losses:**
  - her next 0.1 / 0.5 / 1 / 3 / 5 s of face, prosody and onset events (multi-horizon NLL) from need-free readouts;
  - the reading copy's prediction of his next 0.1–3 s (knowing);
  - the hindsight teacher ‖P(q^H − sg(q^self_him))‖², weight 0.1;
  - draft InfoNCE (her actual next utterance among 15 distractors, scored by §6.3);
  - mold usefulness: snippets chosen by fit predict the next minute's words better than random molds (contrastive, weight 0.05);
  - a jam-signal auxiliary.

  Needs are absent in stage 1 (Seamless has no observed deficits).
- **Sizes:**

| Part | Parameters |
|---|---|
| morphology (K, q⁰, R, κ, Φ) | ≈ 0.5M |
| token maps (W_g, w_c, W_v) | ≈ 1.2M |
| brain SSM | ≈ 9M |
| encoders | ≈ 4M |
| draft scorer | ≈ 1M |
| **total** | **≈ 16M trainable + 22M frozen sentence encoder** |

### 7.3 Stage 2: living, trained

- Sequences of the same people's sessions (the improvised repeat pairs: 156 dyads, 2-core 66 people) with pre-aged stores, molds and tables.
- Need gains, P_i boxes, T_sel, the timing hazard, guard and jam constants; ES over simulated nights for the nightly constants.
- Need gains are trained only on frames with some D^eff > 0.

### 7.4 Compute

- **Per seat-tick:** 16 hands × 2 copies (self, reading) × 1–4 PDAS iterations ≈ 0.1–0.4 MFLOP each, plus the token tests. That is ≈ 15–60 MFLOP forward, ≈ 4× with the implicit backward. The brain adds ≈ 6 × 9M FLOP.
- **Per epoch:** 146M ticks × 2 seats ≈ 2.9 × 10⁸ seat-ticks, so ≈ 2–7 × 10¹⁶ FLOP for the body and 1.6 × 10¹⁶ for the brain.
- **Efficiency:** batched small solves run inefficiently on GPUs. Assumed 1–3 TFLOP/s effective fp32 on an A100 with a fused batched Woodbury/PDAS kernel, and 0.2–0.5 TFLOP/s without one.
- **Main run** (3 epochs stage 1 + stage 2 at 20 % of an epoch's ticks):
  - with the fused kernel: ≈ 15–60 A100-h, **≈ $30–110 at $1.79/h**;
  - without it: ×5–8, **≈ $150–850**.
- **Go/no-go programme** (G1–G5 at 10 % data, 4 short runs): ≈ $40–200.
- **Sweep** (temperament ranges, cable counts 96/160, ε schedules; 6 runs at 30 %): ≈ $100–500.
- **Programme total excluding stage 0:** ≈ $200–1,500 depending on the kernel. Hours and dollars are estimates; G6 measures them before the main run.

---

## 8. Inference on the M1 Pro

- **Parameters:** 16M (64 MB fp32) + 22M frozen encoder. Molds ≈ 3 MB; per-person tables ≈ kB. Solver workspaces < 10 MB. **State model total < 0.4 GB** (≤ 3 GB budget).
- **Per 10-Hz tick:**

| Item | Cost |
|---|---|
| self need-free step | 16 hands |
| reading copy | 16 hands |
| overlay | 16 hands, only when a need is active |
| touched split | at 2 Hz, mostly skipped by the feasibility test |
| hands total | ≈ 48 × 1.4 PDAS iterations × ≈ 0.1–0.4 MFLOP ≈ 7–27 MFLOP |
| mold tests | 4,096 × 48 × 96 ≈ 19 MFLOP, a few exact fits |
| brain | ≈ 18 MFLOP |
| sentence encoder | per phrase, not per tick |

  ≈ 60 MFLOP per tick, 0.6 GFLOP/s.
- **Estimate:** 3–8 ms per tick with a batched MLX/Metal or Accelerate kernel. The sandbox's numpy, which is not representative, took 7.7 ms for one batched round of 48 dense 96 × 96 Cholesky solves. The Woodbury form avoids dense factorisation.
- **Must be measured:** p95 per tick, PDAS iteration tails on live webcam input, and the time of a burst of contact changes at laughter onsets (G7).

---

## 9. Evaluation (information for after a choice)

- **Published, as published:** Full-Duplex-Bench and VAP evaluation as a floor for timing and listener response; GEM's ACC/BWT/FWT and the stability-gap protocol over Seamless sessions in sequence per person.
- **Long-horizon:** sessions in sequence with nightly morphology updates; per-person specificity (her reading of j in R vs. of others) as a held-out probe.
- **Ablations derived from the equations:**
  - **fully actuated (A = N):** no adaptive conformation, so the occlusion- and transfer-dependent effects of §0.5 vanish;
  - **soft contacts at inference:** no exact zeros, so held content leaks from untouched tokens, retrieval loses containment, and exact zero of λ^tch fails;
  - **no inertia:** no impact events, so the timing hazard loses contact-onset precursors;
  - **no reading copy (direct feature input):** contagion through the coupling spring disappears, and the gap structure (what she cannot reach) cannot be measured;
  - **no molds:** snippets by kNN;
  - **frozen routing:** no growth of synergies with living, and per-person specificity in R is zero by construction.

---

## 10. Item 10: what it cannot express, and what is open

### 10.1 What it cannot express

- **Graded attention to many things at once.** Loads are sparse (≈ 4 of 48 tokens touched, property 6). Diffuse, weak awareness of a whole scene exists only through gaps γ and the brain's inputs, not as load.
- **Needs shaping ongoing thought or memory.** This is the price of the literal exact zero (§4.2): a need cannot change the brain's state or what is jammed.
- **Order and timing structure of sequences** beyond what the brain and the inertia carry. The operation itself is per tick.
- **Expressions outside her synergies** are read as gaps with no content until routing grows toward them. A juvenile body reads him coarsely by construction.
- **Symmetric similarity in memory.** Recall is containment plus looseness. Two moments that are alike but where neither fits inside the other are recalled only through looseness, weakly.
- **Words as more than half-spaces** in word hands. Meaning beyond what her body predicts of itself stays with Claude.

### 10.2 Open parts, each with a check and a rule written now

**G0 (model-free, before stage 1; the differential exists in people).** Claim: when one expressive channel is occupied, coupled channels take the remaining drive. Test on stage-0 features: her non-mouth response (cheek, eyes, brows; z-scored) to his laughter onsets while she is articulating (speaking, mouth occupied) vs. silent, at matched laughter intensity, matched word context and person. Mixed model with a person-cluster CI. *Order:* first released V00 features (≈ $5), then stage-0 features.
**Rule:** GO if the ratio is > 1 with CI excluding 1 and ≥ 1.10 → cross-channel routing within the expressive hands is initialised dense. Null → routing initialised block-diagonal (mouth vs. non-mouth); the "differential in the face" claim is withdrawn and the operation is kept for latent hands. Ratio < 1 with CI excluding 1 → antagonist cable pairs between mouth and non-mouth are added and the reversed sign is reported.

**G1 (after stage 1a at 10 % data; does the body compute?).** Body + brain (16M) against a brain-only SSM with the same total trainable parameters and inputs, on held-out persons' multi-horizon NLL.
**Rule:** GO if the body is better by ≥ 0.005 nats per frame (CI excluding 0). Tie within ±0.005 → GO only if G2 passes. Worse by > 0.005 → fallback F1: the body becomes a readout prior (the brain drives poses directly through a learned map; contacts kept for reading and memory). Claims for "the body computes" are withdrawn; the operator is told.

**G2 (do hard contacts carry information?).** Same checkpoint. Inference with hard contacts vs. soft contacts (ε = 10⁻²), on NLL and draft-choice accuracy; plus five-part item 1 on out-cells.
**Rule:** GO if hard is no worse than −0.002 nats and the cell index predicts 1–5-min expression beyond phase, person and session at ΔR² ≥ 0.002 (the words → listener-face R² of D134), CI excluding 0. Fail → soft contacts are the default (exact zeros of loads and fit lost; exact zero of *needs* is unaffected, since it rests on the overlay), and claims in §0.5 are reported as training-time structure only.

**G3 (dead tokens).** Over a validation epoch, the share of tokens per hand never in contact.
**Rule:** < 30 % → GO. ≥ 30 % → proximity weight ×2 and ε anneal doubled; retry. Fail twice → offsets reparametrised relative to the current pose (c_k = g_kᵀq_t + softplus(w_cᵀx_k)), recorded.

**G4 (reading through her body).** On held-out persons: R² of P q^H_read against his own self copy ≥ 0.3; and λ^H, γ^H, f^H improve prediction of his next 1–3 s beyond his features alone by ≥ 0.002 nats per frame.
**Rule:** both → GO. Teacher R² fails → teacher weight ×3, retry once, then report reading as "her body's response to him" without the inversion claim. Prediction gain fails → contagion coupling α_max halved, and reading claims are limited to the intake path.

**G5 (containment retrieval).** Snippets by mold fit vs. kNN on mold poses, scored by next-minute word prediction (InfoNCE) on held-out sessions.
**Rule:** fit ≥ kNN − 0.01 nats → GO. Worse → snippets by kNN; molds stay for sense-making intrusion only.

**G6 (solver and training cost, before the main run).** On the trained morphology with real token streams: warm PDAS p95 ≤ 4 iterations, KKT residual ≤ 10⁻⁵ (fp32), fused kernel ≥ 1 TFLOP/s effective on an A100.
**Rule:** iterations fail → cap at 6 plus 20 projected Gauss–Seidel sweeps, recorded. Throughput fails → hands 16 → 12, ticks at 5 Hz in stage 1b, and the budget restated before launch.

**G7 (M1).** State model p95 ≤ 15 ms per 10-Hz tick, including laughter-onset bursts.
**Rule:** fail → reading copy at 5 Hz; then 12 hands; then 8 hands (re-run G1 at that size).

**G8 (exact zero, literal).** A need taut for 1 h, then satiated. Outputs and hashes of all carried state are compared with a run where needs were disabled from the start, given identical world inputs.
**Rule:** bitwise equal over 10,000 ticks → pass. Any difference → find the write and remove it; no deployment until it passes.

**G9 (needs live in simulation).** 60 simulated days from recorded sessions with and without inserted still-face episodes. Long-run intake must not rise (difference ≤ 0, CI including or below 0); with s_ans = 0 the bond must still reach D^eff ≤ 0 on days with ≥ 30 min of attentive contact; hurt per refusal non-decreasing over repeated refusals at fixed deficit.
**Rule:** any failure → that path is repaired before stage 2 ends; c_att is raised if s_ans = 0 starves.

**G10 (months: morphology learning without forgetting).** Streams of sessions per person (repeat pairs) with 30 simulated nights of routing, rest and mold updates; BWT on earlier held-out pairs' predictive NLL.
**Rule:** BWT ≥ −0.005 nats per frame → GO. Worse → per-night routing cap halved; still worse → routing frozen after stage 1, and living changes only molds, rest pose and tables (claims about growing synergies withdrawn).

### 10.3 Switches (report 24 §7 and later questions; not decided here)

| Switch | Settings and effect |
|---|---|
| (a) s_ans | the convention above; changes satiation speed, not ceiling |
| (b) liveness | strict / floor 0.3 / off. Off lets a recording feed the bond |
| (c) one relationship changing her body | per-person share cap on routing change, hardening with relationship age; off = no cap |
| (d) strangers' warmth | company bundle fed (default) or person bundles only |
| (e) hurt | 0 / guard (default; no ceiling change) / leak (raises the long-run ceiling, stated) |
| (f) anticipation | off / on |
| (g) complementing relationships | the attending path keeps feeding when his warmth is non-mirroring. Option: c_att = 0, so only affiliative cables feed |
| (h) temperament | stiffness box position, κ/k̄, T_sel, coupling α_max: one deployed setting the operator chooses |
| (i) budget | §7.4 |
| (j) fallback | F1 in G1, then a matched SSM |
| (k) deletion | nightly re-derivation from snapshots without the deleted span |
| own.time | she runs while he is away (§4.7) |
| dev | juvenile / adult morphology at deployment |
| pair | mutual / one-way coupling |
| dither | amplitude ≤ 5 %, state-independent (operator item) |
