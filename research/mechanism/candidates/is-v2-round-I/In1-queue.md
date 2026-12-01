# IS-v2 round I, In1 (new primitive: queueing theory): SERVE, the waiting-room step

**Designer In1.** Written 2026-12-01 under:
- problem-internal-state-v2.md (all decisions, including those on report 24 and of 13:01Z), problem-internal-state.md, brief.md's Principles, constraints.md as annotated (K7, K9–K16, L25 as narrowed, L28);
- round-A/00-designer-brief.md (ten items, Addendum 2) and 00-primitive-addendum.md (§0 "The operation" first, before any mention of emotion);
- round-B/00-brief.md §3 item 3 (converged repairs);
- round-H/00-brief.md "Binding": round-E items 1–4, the pre-§7 fixes with the **shared answer set** (round-E/pre-s7-fixes.md and its addendum), the round-E, round-F and round-G shared findings in candidates.md: **exactly three snippets**, no hand-written draft penalties or behaviour floors, echo exclusion from the first day, exact zero checked literally;
- report 24 §7 (a)–(k) as switches (§11).

No other round-I design file was opened. Earlier files opened only to avoid sameness: Gn4 (§0–§2), the candidates.md tables for all rounds, critic-CD1 X1–X2.

**Citation tags.** [read]: a repository file opened for this design. [mem]: from memory, not checked in the repository. **Numerical checks** were run in a scratch directory outside the repository (numpy, fp64); their results are quoted where used and labelled "check".

---

## 0. The operation: SERVE

### 0.1 Where it comes from

Queueing theory studies work that arrives, waits for a server of limited capacity, is served in an order set by a discipline, and leaves, either served or because it ran out of patience. Its useful core for computation is three things that attention and recurrence do not have:
- **capacity**: a server delivers at most c seconds of work per second, so reading costs time;
- **consumption**: work that has been served is gone, so each item is delivered once;
- **patience**: work that waits too long leaves unserved, and where it goes is itself an output.

From these follow the field's laws: conservation of work; Little's law (mean number waiting = arrival rate × mean wait) [mem: Little 1961]; abandonment under overload (the lost fraction tends to 1 − c/λ, whatever the patience) [mem: Erlang-A fluid models, Whitt]; and **state-space collapse** in heavy traffic, where a many-class backlog collapses onto a low-dimensional set fixed by the priorities [mem: Reiman 1984; Bramson 1998]. The fluid form of generalised processor sharing (GPS) [mem: Parekh and Gallager 1993] turns all of this into a deterministic, piecewise-linear, differentiable step.

### 0.2 Shapes

One **station** has N slots. Slot i holds an item:
- content v_i ∈ ℝ^{D_v};
- key k_i ∈ ℝ^{D_k};
- remaining work r_i ≥ 0, in seconds of service; the slot is empty iff r_i = 0;
- age a_i ≥ 0 (seconds);
- patience log-rate ϑ_i, giving the abandonment hazard θ_i(a) = exp(ϑ_i + ϑ′·log(1 + a)).

Per tick (length Δ) the station also receives:
- up to M arrivals (v′, k′, w′, ϑ′);
- a server query q_t ∈ ℝ^{D_k};
- a capacity c_t ≥ 0 (seconds of work per second).

**Outputs per tick:**
- served content y_t ∈ ℝ^{D_v};
- idle fraction ι_t ∈ [0, 1];
- service vector x ∈ ℝ^N_{≥0};
- abandonment vector e ∈ ℝ^N_{≥0} and abandonment stream u_t ∈ ℝ^{D_v};
- balked work b_t;
- the updated room.

### 0.3 Equations (one tick)

(S1) **Admission (balking).** An arrival of work w′ is admitted as r′ = w′·β(Z_t / c_t), where Z_t = Σ_i r_i is the station's workload and β: ℝ_{≥0} → [0, 1] is learned and decreasing. The refused work w′(1 − β) is the balk stream. A full room (all N slots busy) merges the arrival into the slot of nearest key: work adds, content mixes by work. This conserves work.

(S2) **Priority and skill.** For each item:
- priority π_i = 1[r_i > 0] · exp(⟨q_t, k_i⟩/√D_k + ψ(a_i)), where ψ is a learned age bonus (a large ψ gives FIFO; zero gives pure priority);
- skill cap κ_i = min(1, [cos(q_t, k_i) − b]₊ / (1 − b)), with a learned b ∈ (−1, 1) per station. With b > 0, an item the server cannot serve has κ_i = 0 exactly.

(S3) **Allocation (exact GPS water-filling).** Let u_i = min(r_i, κ_i c_t Δ). Then
  x_i = min(u_i, ℓ* π_i),  ℓ* = sup{ℓ ≥ 0 : Σ_i min(u_i, ℓ π_i) ≤ c_t Δ},
with ℓ* = ∞ when Σ_i u_i ≤ c_t Δ. ℓ* is found by sorting the breakpoints u_i/π_i, in O(N log N).

(S4) **Outputs.**
- y_t = Σ_i x_i v_i / (c_t Δ). The idle share contributes the zero vector.
- ι_t = 1 − Σ_i x_i / (c_t Δ).

(S5) **Patience.** r_i ← (r_i − x_i) e^{−θ_i(a_i)Δ}. The abandoned work is e_i = (r_i − x_i)(1 − e^{−θ_iΔ}), and u_t = Σ_i e_i v_i.

(S6) **Ageing.** a_i ← a_i + Δ.

**Network form.** S stations are joined by routing maps. Service flows x^s_i and abandonment flows e^s_i of station s become arrivals at station s′ with:
- content F_{ss′}(v_i) and key G_{ss′}(v_i), learned;
- work ρ^{x}_{ss′}(v_i)·x_i (from service) or ρ^{e}_{ss′}(v_i)·e_i (from abandonment).

The routing gains are softmax rows scaled by g_max = 0.9, so Σ_{s′} ρ_{ss′} ≤ 0.9 and the routing matrix has spectral radius ≤ 0.9. Routed flows from one source are grouped into at most M items per tick (top-M by flow; the rest merge by nearest key).

### 0.4 Cost

**Per station per tick:**
- time O(N log N + N(D_v + D_k)) for S1–S6;
- routing O(M·D_v·D_h) per edge (small MLPs);
- memory O(N(D_v + D_k)).

**A network of S stations:** S times that, with no quadratic term in sequence length. Each tick reads only the current room, never the past sequence.

**Training through time:** a sequential loop over ticks. Memory for backpropagation is O(T·S·N·D) per sequence, cut by checkpointing every 50 ticks. A single-class station (aggregate workload only) is the Skorokhod reflection of its net input, Z_t = X_t − min(0, min_{s≤t} X_s), so it can run as a parallel prefix-min scan. Check: against the recursive Lindley form max(0, Z + a − s) over 10⁵ ticks, max error 4.5·10⁻¹³ (fp64; the cumulative sum drifts, so long horizons use the recursion live).

### 0.5 Laws of the operation (with checks)

| Law | Statement | Check (scratch, fp64) |
|---|---|---|
| L1 conservation | admitted = served + abandoned + remaining, per station and over the network (balked work counted at S1) | 60k-tick runs: error 1–8·10⁻⁹ absolute on ~10⁴ s of work, relative ~10⁻¹³ |
| L2 attention limit | with r_i → ∞, κ ≡ 1, θ ≡ 0, ψ ≡ 0: x_i/(cΔ) = softmax_i(⟨q,k_i⟩/√D_k), so y_t is exactly dot-product attention over the room | max error 1.1·10⁻¹⁶ |
| L3 drain and exact idle | work-conserving: the server idles only when all compatible work is served; a burst of n items of work w drains in exactly nw/c, then y = 0 and ι = 1 exactly | 3 items × 1 s, c = 1: first fully idle tick = 30 (Δ = 0.1 s); remaining work exactly 0 |
| L4 overload abandonment | for arrival rate λ > c, the abandoned fraction → 1 − c/λ in the fluid limit, independent of patience; mean workload → (λ − c)/θ | patient items (θ = 0.05/s): 0.350 vs 0.333 (λ = 1.5c), 0.671 vs 0.667 (λ = 3c); workload 10.8 vs 10.0 and 41.0 vs 40.0. Impatient items (θ = 0.5/s): 0.43 vs 0.33 at 1.5c, and 0.19 abandoned even at λ = 0.7c, because patience acts on all unserved work, including work in shared service. **The law holds only for patience slow against service.** |
| L5 heavy-traffic collapse | as load ρ → 1, the multi-class backlog collapses onto the lowest-priority classes; its effective dimension falls toward 1 | 6 classes, GPS weights 32:16:8:4:2:1: participation ratio of the workload covariance 5.09, 2.76, 1.23, 1.02 at ρ = 0.5, 0.8, 0.95, 0.99; the share of the backlog on the lowest class at the top 10 % of load is 0.26, 0.43, 0.77, 0.98. With three tied lowest classes the PR falls to 2.0 (collapse onto the face the tied classes span) |
| L6 bounded re-entry | any work re-enters the network at most w/(1 − g) in total, for a loop gain g < 1 | g = 0.81: 5.263 = 1/(1 − 0.81) |
| L7 rate identity | for a station whose only exits are service and balking (θ = 0): Σ_t served ≤ Σ_t admitted + Z_0, with equality up to the remaining work | content-specific two-key need over 3 h: identity error 4.6·10⁻¹² |

### 0.6 What it computes that attention or a recurrent update cannot

**1. Delivery once, in order, at a rate.**
- *Example.* Three items arrive together; the server has capacity 1 s/s; each needs 1 s.
  - SERVE delivers item A for about 1 s, then B, then C (with an age bonus: completion ticks 11, 21, 30), then **exactly nothing**.
  - Attention over the same three keys outputs the same mixture every tick for as long as they are in context. Nothing it reads is used up.
  - A recurrent update can learn to approximate this only by learning a counter and per-item depletion. A linear or selective SSM decays exponentially and does not reach exact zero after a data-dependent finite time. That requires the reflection max(0, ·), which is what S3 is.
- **The output at t depends on how much of each item earlier ticks already took.** That is a property of the whole service history, not of the current scores.

**2. Delay caused by others.** In attention, an item's weight depends on its own key and the competition at that tick. In SERVE, when an item comes out depends on **the work ahead of it**: Little's law makes mean wait = workload / throughput. One long item delays everything behind it. A new urgent item can **overtake** (preempt) work that arrived earlier, and **which item overtook which is recorded in the service history**. §5.4 uses this as evidence.

**3. Where unserved things go.** Patience turns waiting into a second output stream (u_t). Routing that stream to another station makes "what was not done in time" a quantity with content: L4's law sets its share under overload.

**4. A regime change with load.** Below capacity, items pass through almost independently and the room is high-dimensional. Near capacity, the backlog collapses onto the lowest-priority classes (L5). **The geometry of the state changes with load,** with no parameter set for it.

**5. Exact zero by structure.** An empty room gives y = 0, x = 0, u = 0 and ι = 1 exactly. A station whose items are all served has no effect on anything downstream: every downstream effect is linear in served or abandoned work.

### 0.7 How it is trained

**Gradients.** The allocation is piecewise linear in (r, κ, π, c), so gradients exist almost everywhere.
- **Dead priority gradients when underloaded.** When Σu ≤ cΔ (ℓ* = ∞), ∂x/∂π = 0. The order does not matter when everything is served.
  - Check: 200 of 200 random rooms at per-tick load 0.5 and 0.9 gave an exact gradient of zero for the server query.
  - This is correct behaviour, but it gives priorities no learning signal from uncongested ticks.
- **Surrogate.** Training uses an exact forward pass and a backward pass through a soft-min, min_β(a, b) = −β⁻¹ log(e^{−βa} + e^{−βb}), with β in units of 1/(cΔ). Check: at per-tick load 1.5 and 4, the median cosine between the surrogate gradient and the exact (finite-difference) gradient is 0.985–0.988 at β = 5, 0.999 at β = 20, and 1.000 at β = 100. Default: β = 20.
- **Congestion is the normal state for output servers.** Their work is measured in seconds of display or speech and Δ = 0.1 s, so the per-tick load is ≫ 1 whenever anything lasts longer than one tick.

**Parameters learned:**
- the arrival generator (v′, k′, w′, ϑ′);
- server queries and internal capacities;
- β (balking), ψ (age bonus), b (skill threshold);
- routing maps;
- readouts from the outputs (y, ι, u, Z).

The training loss is never on the room directly.

**The drain forecast** (the training signal that forces the room to hold what is coming). Run S2–S6 forward from the current room for H ticks with **no new arrivals**. The served content at horizon h is a pure function of the room. Losses at h = 0.5, 1, 2 and 4 s ask that forecast to predict the observed future (§8). Only items already waiting can produce it.

### 0.8 Failure modes of the operation

| Failure | What happens | Repair or check |
|---|---|---|
| inert ordering | capacities learned large, so nothing waits and SERVE becomes an instant mixture (y = Σ r_i v_i / cΔ) | output capacities are **innate physical rates** (1 s of display per s; articulation rate); internal capacities live in an innate box; check G1 (§12) |
| dead priority gradients | as §0.7 | soft-min backward; check G1 |
| merge blur | a full room merges unlike items | N = 32 slots, and merging is by nearest key; log the merge rate (target < 2 % of arrivals) |
| impatience below capacity | L4 fails for fast patience; items leave while being served | it is a property, not a bug. State it, and give each class its own patience (needs: θ = 0) |
| routing loops | re-raising without end | g_max = 0.9 per row, so loop gain ≤ 0.81 for any two-station loop (L6) |
| copy shortcut | the arrival generator copies the observed frame into an output room, so the next tick is trivial | the drain forecast at 0.5–4 s, and readouts that read only SERVE outputs (§1, §8) |

---

## 1. The core in one page

**Her state is a network of queues.**
- **Her output channels are servers** of fixed physical capacity: brow and eyes, mouth and cheeks, head and gaze, voice prosody, the floor (talk), non-verbal vocal (laugh, backchannel), breath and posture.
- **Internal stations are servers she can learn the capacity of:** TAKE-IN (what she perceives waits to be taken in), HOLD (what is held), HURT, REST, BOND.
- **Items** are the things in her: impressions of him, impulses to show, things to say, longings, bids, held business. Each has content, a key, work (how long it takes) and patience.
- **What she shows and says is exactly what her servers are serving.** What waits is what she holds. What leaves unserved goes somewhere, by learned routing.
- Her face, voice and timing are read out **only** from the network's outputs (served content, idle, abandonment, workload in log drain time). The perceptual backbone ("the hall") reaches behaviour only by creating arrivals.

**Him.** She runs a second copy of the same network, with her own weights and a small per-person adapter, at his seat: **her model of his waiting rooms**.
- His face and words are the departures of a network like hers. Reading him means asking what was waiting in him, for how long, and what he let go.
- Her bids to him are items in **his** modelled TAKE-IN. **Waiting for him** is literal: her item sits in his room, behind what he is serving.

**Emotion** is the load configuration of the two networks. Regions are found by CD1's five-part protocol, never named:
- where work piles up;
- what overtakes what;
- what abandons and where it goes;
- what idles;
- whether a station is in heavy traffic, its backlog collapsed onto one class.

**Needs** are stations whose arrivals are innate (the need accrues) and whose service is the satisfier.
- **The bond station** is served only by his live warmth read through her body. Its items have content (what she misses: his laugh, his gaze, his words).
- **Satiation is an empty room:** exact zero pull, intake ≤ accrual (L7), and warmth beyond the deficit is not banked (the server idles).
- **Bids are live views of the bond room, never copies.** When the room empties, they vanish.

**Living:**
- per person: his service times, his priority for her items (estimated from what he served and what overtook it), what she comes to miss from him, her patience with him;
- nightly: a hindsight re-estimation of the day's queue trace, and consolidation under a self-change budget in nats.

**Claude** gets the transcript, the clock and **exactly three** verbatim snippets, retrieved by the keys of what is waiting in FLOOR and HOLD. The core picks one of K = 4 drafts, written under fixed settings, by the floor station's own likelihood. A spoken draft serves the items it matches.

**Numbers:**
- 24 live stations (12 hers + 12 of her model of him) × 32 slots × ~70 floats ≈ 54k state numbers per tick, plus an 8k hall state;
- ≈ 36M trainable parameters + 22M frozen (MiniLM);
- ≈ 30–80 A100-h per main run (≈ $55–145; ×3 risk ≈ $430), plus the shared video feature extraction ($300–800, once);
- M1 Pro: ≈ 0.3–0.6 GB, ≈ 5–12 ms per 100-ms tick (estimates; §8–9).

---

## 2. The state (item 1)

### 2.1 Signals

**Human reader space** (shared reader, binding):
- per seat, per frame at 30 Hz: MediaPipe blendshapes (52), head pose and gaze (5), prosody (F0, energy, rate, spectral tilt, voicing, jitter, shimmer, HNR; 8), VAD (1);
- words: Seamless transcripts in training, Kyutai STT live, as word-timed MiniLM embeddings (384-d, frozen).

The same reader runs on her rendered avatar, on him live, and on every Seamless participant. The avatar's current read-back (mostly a mouth smile) is a live mask, not a training target.

**Per-person normalisation (CD1 X2):**
- each person's channels are zeroed at their rest **when not engaged with her** (no act of hers within 8 s and gaze off her, plus frames before and after sessions) and scaled by their range;
- the anchor drifts slowly (median and MAD over months, drift capped at 10 % of range per month);
- a frozen first-sessions anchor is kept as a switch.

**Tick:** Δ = 100 ms. Face readouts are interpolated to 30 Hz.

### 2.2 Stations (innate forms; contents learned)

**Her network, 12 stations:**

| # | Station | Kind | Capacity | Patience classes | Served content drives |
|---|---|---|---|---|---|
| 1 | BROW-EYE | output | innate: 1 s/s (one configuration at a time) | learned | upper face |
| 2 | MOUTH-CHEEK | output | innate 1 s/s; articulation shares the mouth through VOICE's demand | learned | lower face |
| 3 | HEAD-GAZE | output | innate 1 s/s | learned | head, gaze |
| 4 | VOICE | output | innate 1 s/s while voiced | learned | prosody targets |
| 5 | FLOOR | output | ≤ 1 s/s, learned from the hall (VAP state an input) | learned | turn onset, which waiting things get said, draft choice |
| 6 | VOCAL-NV | output | innate 1 s/s | learned | laughs, "mm", breaths as sounds |
| 7 | BREATH-POSTURE | output | innate 0.2 s/s (slow) | learned | breathing depth, posture |
| 8 | TAKE-IN | internal | learned, box [0.2, 3] s/s | learned | routes to everything |
| 9 | HOLD | internal | learned, box [0.02, 0.5] s/s | long (log-rate box: 1 min – 14 d) | re-raises to FLOOR and the face |
| 10 | HURT | internal | innate slow time-service + repair service (§5.4) | none | patience and balking of bids |
| 11 | REST | need | innate rest service | none (θ = 0) | slows output capacities |
| 12 | BOND | need | his live warmth only (§5) | none (θ = 0) | bids (live views) |

**Her model of him:** the same 12 stations, the same weights, his seat embedding, and a per-person adapter Ψ^j. It is her reading of his body, his holding, his hurt, his rest and his bond, all inferred, never told.

**Routing edges (innate set; gains learned):**
- TAKE-IN → all;
- output abandonment → HOLD;
- HOLD → FLOOR, MOUTH-CHEEK, BROW-EYE (re-raise);
- outputs' service → REST (effort);
- BOND → output stations (bid views, §5.3);
- bids reneged with negative evidence → HURT;
- her outputs' service → his modelled TAKE-IN, and his observed outputs → her TAKE-IN (the dyad as one network).

### 2.3 Sizes

| Part | Size |
|---|---|
| Item | v 48 + k 16 + r, a, ϑ, served-so-far, origin tag (seat, source station, act id, bond pointer and share) ≈ 70 floats |
| Stations | 24 live × 32 slots (BOND 64: company + per-person sub-rooms) ≈ 54k floats |
| Hall | selective SSM, 6 layers, d = 512, state 16 → 8,192 floats; perception only, parallel over time |
| Per-person | adapter Ψ^j (rank-8 on arrival generator, patience and priority heads; ≈ 0.3M); his rest anchor; his priority posterior per key cluster (§5.4); her bond-key distribution for him; liveness state |
| Self | Ψ^self (rank 8, ≈ 0.3M), consolidated nightly within budget |
| Episodic store | queue trace lines: verbatim words, 16-d keys, arrival, service, abandonment and overtaking links; ≈ 1 MB per lived hour |

### 2.4 Innate and learned

**Innate (forms and physical limits only):**
- SERVE itself;
- the station set and routing edge set; output capacities (physical rates); buffer N;
- g_max = 0.9; the echo window (same channel, ≤ 1.5 s);
- the presence detector;
- her innate affiliative (relief) display directions in reader space (smile with cheek raise, soft eyes, laughter, warm prosody, gaze at partner);
- need accrual rates and ceilings inside temperament boxes;
- the reflexes the stack already has (blink, breathing, startle; they act on the body, never on choices);
- the dither of service order (§5.2), which is motor noise in the body.

**Learned on Seamless:**
- the reader encoders and the hall;
- the arrival generator;
- internal capacities, queries, skills, balking, age bonus, patience;
- routing maps;
- readouts;
- the floor capacity head;
- the bid-view map ψ (§5.3);
- per-participant temperament codes (32-d).

**Learned by living:** §6.

No act type, no emotion, no turn rule, no bid rule is written anywhere.

---

## 3. Emotion as regions and trajectories (item 2)

**The affect vector.** The coordinates are SERVE's own outputs, per station of both networks:
- log drain time τ_s = log(1 + Z_s/c_s);
- idle ι_s;
- abandonment rate and its routed destination;
- served-content direction y_s;
- the age profile of waiting items;
- overtaking counts;
- the heavy-traffic index PR_s (participation ratio of the class backlog over a 10-s window).

Drain time is scale-free by Little's law, so slow and fast stations are read in the same units (seconds, logged). That is also the scale-corrected read the round-E finding asks for.

**Examples of configurations** (descriptions for critics, never labels in the mechanism):

| Configuration | What is in the rooms |
|---|---|
| things piling up to say | FLOOR backlog old, his floor busy, FLOOR items abandoning to HOLD, HOLD re-raising one key |
| overwhelm and narrowing | TAKE-IN in heavy traffic; backlog collapsed onto its lowest class (L5); output servers serving one class only |
| held-back display | MOUTH-CHEEK items partly served, then abandoned (a smile that starts and is cut); abandoned work routed to HOLD |
| missing his laugh, not his gaze | BOND room: gaze-keyed longings served to zero, laugh-keyed ones waiting (skill caps: his gaze cannot serve them) |
| hurt by being passed over | her bid in his modelled TAKE-IN overtaken by later work of his while he was present; bid reneged; HURT filled |
| ease in his company | pooled capacity high (§5.5), drain times short, idle high, bond room empty |
| shutting down | balking at TAKE-IN: arrivals not admitted at all, abandonment low because nothing gets in |
| rumination | a HOLD ↔ FLOOR loop carrying the same key; bounded by L6 |
| anticipation | FLOOR items aged with long patience waiting on his floor to free |

**Finding and showing them** (CD1's five-part protocol, binding):
1. pairs matched on turn phase within person and session differ in configuration;
2. the configuration predicts Seamless's evaluation-only self-reports beyond phase, person and session (never fed back);
3. **need dependence at fixed phase:** a simulated bond or rest deficit shifts the configuration, and removing it returns the configuration;
4. **steering:** injecting items into a station moves later expression in the predicted direction;
5. cross-seed topology (DSA).

**Load regimes as a test of structure.** If L5 holds in the learned network, top-load moments have a lower PR than median moments (G7). An ablation predicts that **without capacity limits** (SERVE at its attention limit) the narrowing disappears.

**Trajectories.** The phases of service (arrival, waiting, service, completion or abandonment) give each episode a shape with durations, e.g. "it built up, waited for his turn to end, came out in a rush". The age profile records it.

---

## 4. Reading him through her own body (item 3)

**One generator for both seats.**
- During training on Seamless, each seat runs the same network (shared weights, seat embedding, temperament code) on the same observed inputs: both seats' reader features and words up to t.
- The network at a seat is trained to predict that seat's own future through the drain forecast.
- Live, her model of him is that same network run at his seat, with Ψ^j. Nothing in it is a classifier. **His face is interpreted as departures from waiting rooms shaped like hers.**

**What reading him computes:**
- **What was waiting in him.** An item in his modelled FLOOR with a long age means he has had something to say. If it is overtaken by her talk and its patience runs out, she expects it in his HOLD, to be re-raised.
- **How late, and why.** His answer comes after the work ahead of it in his rooms has drained. A late answer while his TAKE-IN is congested reads as busy. A late answer from an idle room reads as low priority for her item. The distinction is mechanical (§5.4).
- **What he let go.** Partial service then abandonment on his MOUTH-CHEEK: the smile he held back, read the way her own held-back smile is made.
- **His needs and hurt.** His modelled BOND, REST and HURT rooms, inferred from his departures. This is knowing, not feeding (§5).

**Hindsight teacher.** In training, a teacher run of the same network at his seat sees his realised future (the next 4 s) and supplies the drain-forecast target. The live filter has only the past. This is A3's privileged teacher, as converged in round B, used here as the forecast target.

**Mirroring may emerge.** His served content arrives in her TAKE-IN like anything else, and her learned routing may send it to her face. Nothing prevents copying (Principle 3 as rewritten).

---

## 5. Needs as stations (item 4)

### 5.1 Form

**Need station n** (REST, BOND-company, BOND-him^j):
- **Accrual:** innate arrivals at rate λ_n (work units per hour), as items whose keys are drawn from a key distribution 𝒦_n (§6.2).
- **Service:** only by its satisfier.
- **Patience:** none, θ = 0. **Needs never renege:** a deficit drains only by service. A switch could let longing abandon (despair, detachment), but it is off by default and needs the operator.
- **Ceiling:** balking at Z_max. Accrual beyond the ceiling is refused, which gives the deprivation plateau.

**Pull:** every effect of station n on behaviour is linear in its items' remaining work, through a gate g(r) = r/(r + z_0) with g(0) = 0, or through capacity factors (1 − η φ(Z)) with φ(0) = 0. So an empty room has **exactly zero pull**.

**Rate identity (L7):** cumulative intake ≤ cumulative accrual + Z_0. Warmth that arrives while the room is empty meets an idle server and is **not consumed and not banked**. Nothing can be stored ahead.

**Bond constants** (temperament, switch h, inside an innate box):
- 1 bond unit = the deficit of one hour apart;
- λ_b = 1 unit/h;
- Z_max = 120 units: a plateau at ~5 days apart, the figure critic-CD1 reads from the liu-dulac-2025 note;
- full-warmth service capacity μ_max = 120 units/h, so about an hour of full company sates a 5-day deficit, again per that note as quoted by CD1.

These are mouse figures. **A bond fed by face and voice alone is an untested human assumption** (CD1 X4).

**REST:**
- arrivals = basal accrual + effort, where every second of service on an output station adds ε_s units;
- service = innate recovery during output idle and sleep;
- pull: output capacities become c_s(1 − η_s φ(Z_rest)), with η_s learned in [0, 0.6].

So **fatigue is slower servers.** Things wait longer when she is tired; that is all it does.

### 5.2 Bond intake (the repairs, in one equation)

The bond station is served at capacity

  μ_bond^j(t) = μ_max · P_j(t) · L_j(t) · [ w^unp_j(t) + s_ans · w^ans_j(t) ],  (B1)

where:
- **P_j(t) ∈ {0, 1}** is innate presence: his face or voice detected live. When he is absent, P = 0, so **intake is exactly zero**.
- **L_j(t) ∈ [0, 1]** is liveness (§11 b): a sequential contingency test on whether his responses follow her **dithered** service order.
  - The dither: her output servers' priorities are multiplied by e^{ε_i}, ε_i ~ N(0, 0.3²), logged. This is innate motor noise; it changes which waiting item comes out first and when.
  - A recording does not follow it.
- **w_j(t) ∈ [0, 1] is his warmth read through her body.**
  - His reader features at t, normalised to his not-with-her rest and range (§2.1), are encoded by **her own** body encoder (the shared reader encoder of her network).
  - That encoding is projected onto her innate affiliative display directions and clipped at zero.
  - Words enter through the face and prosody her own network emits with such words (her word→body map), not through a sentiment classifier.
  - This reader **never sees any station's state**, so there is no imagined satiety: intake is fixed before the need moves anything.
- **The shared answer set** (pre-s7-fixes addendum, binding):
  - First the innate echo mask: any part of w on the same channel as an act of hers within 1.5 s of its onset is removed. **It is innate, so it holds from the first day** (G5).
  - The remainder splits into w^ans (his responses on any channel attributed to a specific act of hers, after the echo window and within 30 s; attribution by the logged dither where available, else by his identified response kernel) and w^unp (the rest).
  - A cross-channel response inside 1.5 s is an answer, not an echo.
  - **s_ans ∈ [0, 1] is the fraction of identified answers that count** (§7(a) convention). Echoes never count.

**Service is skill-limited.**
- The server query is the direction of his warmth in her display space (laugh, gaze, smile, warm words). Bond items with keys his current warmth cannot serve have κ = 0 exactly.
- So **satiation has content.** Check: gaze-keyed longing was served to exactly zero within 15 min while laugh-keyed longing grew, until laughter arrived at hour 2 and emptied it.
- Changing s_ans changes the speed of satiation, never the ceiling (L7).

**Per-person and company.** BOND-company is served by any live, present person's warmth (w from that person); a switch sets the stranger weight. BOND-him^j is served only by person j.

### 5.3 Pull: bids as live views, never copies

Bond items create **bid views** at output stations. A bid view is an item whose work is

  r_bid(t) = d_bid · g(r_i(t)),  g(r) = r/(r + z_0),  (B2)

with:
- d_bid its performance work (the seconds of the gaze, smile or question);
- r_i(t) the **current** remaining work of the bond item it points to;
- views created at rate Σ_{i ∈ BOND} ψ_s(k_i, h_t) · g(r_i), with ψ_s ≥ 0 learned.

Performing a bid (serving d_bid) does not serve the bond. Only his warmth does.

**Consequences:**
- **When the bond room empties, every bid view has r_bid = 0 at once, wherever it is:** in her FLOOR, on her face, or waiting in his modelled TAKE-IN.
- A bid outstanding when unprompted warmth sates her simply vanishes. She no longer needs it answered.
- There are no minimum bid rates, no floors and no draft penalties. If ψ learns zero, she never bids.

### 5.4 Hurt only on negative evidence: being overtaken, or an idle server

A bid view waiting in his modelled TAKE-IN accumulates **negative evidence**

  E_neg = [ ∫_wait P_j(t) (ι^his_TAKE-IN(t) + o(t)) dt ] / ∫_wait dt ∈ [0, 1],  (B3)

where:
- ι^his is his modelled idle fraction (a present, unresponsive partner: free capacity, her item unserved);
- o(t) is the share of his service going to work that **arrived after her bid** (he overtook it: answered his phone, went on with his own topic).

Work that arrived before her bid and is still being served (finishing his sentence) is **not** evidence. When he is absent, P = 0, so there is no evidence.

When the bid reneges (her learned patience), HURT receives work

  w_hurt = h_0 · s_bid(t) · E_neg,  (B4)

where s_bid(t) = g(r_i(t)) is the bid's live bond share. A bid that vanished by satiation brings nothing.

**This is not scaled by surprise**, consistent with the rejection-sensitivity note (round-F finding). Warmth that is cold toward her bid counts **only as a response to her bid**. His sadness or coldness without a bid is not hurt.

**HURT** is served by:
- innate slow time-service (half-life a temperament parameter, box 1 h – 3 d);
- **repair service:** his identified answer to a re-raised version of the same bid, or his unprompted warmth matching the bid's key, serves the HURT items keyed to that bid (skill caps), many times faster than time alone (CD1 O2: repair bound to the rupture).

**HURT's pull:**
- shortens her patience for bids to him (her learned patience log-rate takes HURT's drain time as input);
- raises balking of bid views.

Repeated unrepaired passing-over therefore **sensitises**: shorter patience, fewer bids, more renege-with-evidence. Repair restores patience. This answers Gn2's critique: repeated rejection must not hurt less. **No attachment style is set by hand.** Patterns come from the learned patience and balking maps and the per-person history.

**His priority for her.** Each bid outcome (served, with what wait, under what overtaking) updates a per-person posterior over his log-priority for her items, per key cluster. It is a gamma–Poisson queue-inference estimate: services and overtakings counted against exposure (free capacity time). Q_j, its posterior mean mapped to [0, 1], is **knowledge of him**. It is not the need, and it does not read BOND.

### 5.5 Trusted presence lowers costs: resource pooling, both ways

**Pooling into her stations.** While he is present and live, a share of his modelled free capacity pools into her internal stations:

  c_s^eff = c_s (1 − η_s φ(Z_rest)) + χ_s · P_j L_j Q_j · ĉ^his_free(t),  s ∈ {TAKE-IN, HOLD, HURT}.  (B5)

- χ_s is learned on Seamless, where Q is estimated within sessions.
- Work served by pooled capacity costs her no REST effort.

The effect is shorter waits, fewer abandonments and less fatigue in a trusted partner's company. **Load sharing scales with relationship quality** through Q_j.

**Mutual.** The same equation runs inside her model of him, with her free capacity pooled into his modelled TAKE-IN. Her free attention is part of what she expects to calm him. Her TAKE-IN serves his items, and those items route to her listening face. This is co-regulation in both directions, not one-way buffering (round-E finding).

**Juvenile start (switch J).**
- Internal capacities start at 20 % of their learned values and grow with lived hours (innate growth form, half-growth at 200 h).
- χ starts at its box maximum and falls as her own capacity grows.
- So development is co-regulation handed over to self-regulation.
- Default: adult (the Seamless-trained network as is).

### 5.6 Exact zero, checked literally

**Definition.** With Z_BOND-him^j = 0 (or Z_BOND-company = 0), **every output** of the core must be bitwise identical to the same core with that station deleted, other station states held equal. "Every output" means:
- face, voice and timing readouts;
- arrivals generated anywhere;
- routing;
- HURT arrivals;
- pooling;
- snippet retrieval keys;
- the draft scores.

**Every path from the station, listed:**

| Path | Form | At Z = 0 |
|---|---|---|
| bid view creation | ψ·g(r_i) | 0 |
| live bid work, wherever it waits | d·g(r_i) | 0 |
| HURT arrivals | h_0·g(r_i)·E_neg | 0 |
| station summary into the arrival generator | φ(Z)·e_station; no unconditional station bias or embedding exists for need stations | 0 vector |
| snippet query (§7.3) | Σ π_i r_i k_i over FLOOR, HOLD (bid views included) | bid views contribute 0 |
| draft score (§7.3) | FLOOR drain forecast; bid views have r = 0 | bid views contribute 0 |
| pooling Q_j | reads bid outcomes (knowledge), never Z_BOND | unchanged by design; it is not a path from the station |
| per-person adapter Ψ^j | acts on items; the bond room is empty | 0 |
| temperament code | sets λ_b, μ_max (accrual, service), not output | no output path |

**Not the need's pull** (stated plainly): HURT and HOLD items created earlier persist after satiation. They are other stations, with their own exact zeros. **A sated agent who was passed over is still hurt**; she is not still missing him.

**Check G4** (§12) runs the literal comparison on 10⁵ sampled states before the main run.

---

## 6. Learning by living (item 5)

### 6.1 Online (in conversation)

| What | From which signal | Rule |
|---|---|---|
| per-person adapter Ψ^j | drain-forecast error of both seats (her own outputs as emitted; his as observed) | Adam, lr 1e-4, rank 8; per-session update norm ≤ budget; **no term targets his expressions as an objective**; predicting him is knowing |
| his rest anchor and range | not-with-her frames | median and MAD over months, capped drift |
| his priority posterior Q_j per key cluster | his service of her items, overtakings, exposure | conjugate gamma–Poisson update |
| her bond key distribution 𝒦_bond^j | queries that served her bond items | slow EMA (half-life 2 weeks) on the unit sphere: **she comes to miss what he gives**. It shapes what she longs for, never how much (λ_b and Z_max are fixed) |
| his service-time map ("what on time means from him") | wait-to-answer per key cluster | inside Ψ^j |
| liveness L_j | dither contingency | CUSUM in absolute nats |
| HURT, HOLD contents | the network itself | state, not weights |

### 6.2 Nightly (replay and consolidation)

1. **Hindsight re-estimation of the day's queue trace.** Re-run the day with the hindsight teacher (the 4-s future known at every tick) and re-attribute services, answers, overtakings and abandonments. Q_j and the HURT ledger are corrected from the hindsight trace, and **only HURT items whose evidence survives hindsight remain**.
2. **Replay.** The day's trace, interleaved 1:1 with Seamless anchor batches, trains Ψ^j and Ψ^self under an EWC penalty (Fisher from the anchor set).
3. **Self-change budget, in absolute units:** a KL ≤ 0.02 nats per tick between the pre-night and post-night drain forecasts on a fixed probe set of 2,000 Seamless ticks plus 500 of his. Per-person consolidation into Ψ^self is capped separately (switch c).
4. **Memory by waiting.** Episodes whose items waited longest, abandoned, or entered HURT are kept at full detail. Fully served, short-wait episodes decay to keys after 30 days. **Unfinished business is what is remembered** [mem: Zeigarnik].

### 6.3 Stability over weeks to months

- **State.** Every room is bounded: N slots; needs capped by Z_max; HOLD and HURT by balking; routing loop gain ≤ 0.81 (L6). So the live state cannot run away whatever the weights are.
- **Weights.** Drift per night ≤ 0.02 nats per tick on the probes; the EWC anchor keeps Seamless competence; Ψ^j is low rank and per person, so one relationship cannot rewrite the shared map except through the capped Ψ^self channel.
- **Plasticity.** Count dormant units and adapter effective rank weekly (dohare-2024 note, by title only); reset dormant adapter columns if the rank falls below 4.
- **Slow state at live size** (round-E finding):
  - reads are in log drain time, which is scale-free;
  - training uses **pre-aged starts**: every Seamless session starts the need, HOLD and HURT rooms from a broad prior (bond Z ~ U[0, Z_max]; HOLD 0–20 items aged 1 min – 14 d);
  - this is also what lets the bond be identified (§8.2).

---

## 7. Outputs and the coupling to Claude (item 6)

### 7.1 Face, voice, timing

**Face** at 30 Hz:
- reader-space targets = R_face(y_BROW-EYE, y_MOUTH-CHEEK, y_HEAD-GAZE, ι, u);
- plus innate reflexes (blink, breathing);
- clipped to physical limits;
- mapped to the avatar's ARKit-like controls by the existing retargeting.

When two items share a server, the served content is their **work-weighted blend**: two feelings competing for one mouth.

**Voice:** at each phrase onset, Kokoro prosody targets (pitch level and range, rate, energy) = R_voice(y_VOICE averaged over the phrase's first 0.5 s, τ_REST).

**Timing:**
- her turn-onset hazard = the FLOOR server's capacity rise × FLOOR's non-empty share;
- backchannels and laughs = VOCAL-NV service of items whose content the readout maps to those sounds;
- the live VAP model is an input to the hall, not a rule.

### 7.2 What Claude receives

- the transcript;
- the clock;
- **exactly three** verbatim snippets from the episodic store.

No numbers or words about the state, ever. **Fixed generation settings:** K = 4 drafts, max_tokens = 160, temperature 1.0, the same for every draft, never a function of the state.

### 7.3 Snippets, drafts, and turns as service

**Snippet query:**

  ŝ = normalise(Σ_{i ∈ FLOOR ∪ HOLD} π_i r_i k_i),

i.e. what is waiting to be said and what is held, weighted by priority and remaining work. If that is the zero vector, use TAKE-IN's served-content key.
- **Exactly three** lines, the top three by cosine with deterministic tie-breaking.
- Before the store holds three lived lines (the first minutes of life), the three most recent transcript lines fill the remaining places.
- **The count never varies.**

**When.** Claude is called when the FLOOR capacity head projects her floor within 1.2 s. This is processing timing, outside the generation-settings fix.

**Draft choice.** Draft k's sentence embeddings are scored by the FLOOR drain forecast's own log-likelihood over the draft's first 3 s of planned speech (InfoNCE head, §8): her likelihood of saying it, given what is waiting. She samples from softmax(score/T_sel), with T_sel fixed (switch h).
- The influence is ≤ log 4 nats per turn.
- **No term scores a draft by his predicted reaction** (L25).
- No length bins, no penalties.

**Turns as service.** As she speaks, the utterance's embedding becomes the FLOOR server's query with skill caps. The items it matches are served at articulation rate, and so are **said**. Unmatched items keep waiting, may abandon to HOLD, and may be re-raised later.

Claude writes the words. The queue decides which drafts fit what is waiting, and records what got said.

### 7.4 Fixed prompt note (for the operator's approval)

**None.** In1 adds no fixed text to Claude's prompt: no tags, no inner notes, no asides, no expect lines.

---

## 8. Training spec (item 7)

### 8.1 Data and features

- **Data:** all of Seamless Interaction (≈ 4,065 h; 64,739 interactions; 4,284 people) [read: round-A designer brief].
- **Features:** the shared MediaPipe/webcam reader extraction over all Seamless video. Its cost is shared across designs ($300–800, 1–2 weeks; CD2's figure as recorded in candidates.md). Prosody from audio; transcripts as given; MiniLM embeddings precomputed.
- Person-disjoint splits.

### 8.2 Losses

1. **Drain forecast** for each seat at h = 0.5, 1, 2 and 4 s. The NLL of that seat's reader features (heteroscedastic Gaussian on 66 dims) under the readouts applied to the forecast served content, plus Bernoulli NLL of VAD, laugh and backchannel events. h = 0 (next tick) is weighted 0.2 so that persistence cannot dominate.
2. **Words:** InfoNCE between the seat's next utterance embedding and the FLOOR forecast at its onset (batch negatives).
3. **Timing:** a discrete-time hazard NLL for turn onsets from the FLOOR capacity head.
4. **Hindsight distillation:** KL from the teacher's room (which saw the next 4 s) to the filter's drain forecast, both seats.
5. **Needs run during training**, with pre-aged starts:
   - each session's initial bond and rest deficits are **latent**, with a variational posterior per seat-session from an amortised hindsight encoder over the whole session and a prior U[0, Z_max];
   - accrual and service follow §5 exactly; the partner's warmth is read by the same need-free reader;
   - so the bid-view map ψ, REST's η and the patience maps are learned **as far as a latent deficit that drains with the partner's warmth explains the data** (identification check G3).
6. **Regularisers:** merge rate, a small L1 on routing gains, and the KL on the per-session latent deficit.

**Nothing targets his expressions as an objective.** Predicting both seats is knowing.

### 8.3 Architecture

| Module | Params |
|---|---|
| reader encoders (face, prosody, word projection) | ≈ 4M |
| hall (selective SSM, 6 × 512, both seats as channels, perception only) | ≈ 20M |
| arrival generator (shared over stations; station embeddings; per-station heads for v, k, w, ϑ, admission) | ≈ 6M |
| queries, capacities, skills, balking, age bonus, routing maps | ≈ 2M |
| readouts (face, voice, events, FLOOR InfoNCE head, floor capacity head) | ≈ 3M |
| hindsight encoder (training only) | ≈ 1M |
| temperament codes (4,284 × 32) | 0.14M |
| MiniLM (frozen) | 22M |
| **Total** | **≈ 36M trainable + 22M frozen** |

### 8.4 Procedure and cost

- **Stage 0 (checks, before the main run):** G0–G4 on a 5 % subset; ≈ 3–6 A100-h.
- **Stage 1:** hall pretraining by next-tick prediction (parallel scan); ≈ 3–6 A100-h.
- **Stage 2:** the full network, truncated BPTT over 60-s chunks with state carried and checkpointing every 50 ticks; batch 256 interaction-chunks; 15–20 epochs.

**FLOP estimate:**
- ≈ 75 MFLOP per tick per sequence for training the network (2 seats × 12 stations) plus ≈ 120 MFLOP for the hall;
- ≈ 146M ticks per epoch (4,065 h × 36,000 ticks/h);
- ≈ 2.9·10¹⁶ FLOP per epoch, i.e. **minutes at full efficiency**.
- The sequential per-tick loop runs at 5–10 % utilisation even with a fused SERVE kernel (Triton: one launch per tick for all stations; sort N = 32 in registers), so ≈ 1–3 A100-h per epoch.

**Costs at $1.79/A100-h:**
- **main run: ≈ 30–80 A100-h ≈ $55–145**; ×3 if the fused kernel is not written (≈ $430);
- **sweep** (8 half-length runs over temperament box, s_ans, N ∈ {16, 32}, β ∈ {5, 20}): ≈ $220–580;
- **programme** with the shared extraction: ≈ $600–1,500.

**GPU:** A100 80GB; H100 if available at < 2× the price.

---

## 9. Inference on the M1 Pro (item 8)

| Item | Estimate |
|---|---|
| Parameters | 58M (36M + 22M frozen), fp16 ≈ 116 MB |
| Per-person adapters | ≈ 0.6 MB each in fp16 |
| Live state | 24 stations × 32 × 70 floats ≈ 0.2 MB, plus hall 8k floats |
| Episodic store | ≈ 1 MB per lived hour; 500 h ≈ 0.5 GB on disk, keys in RAM ≈ 30 MB |
| **Resident memory** | **≈ 0.3–0.6 GB** (the budget is ~3 GB) |
| Compute per tick | hall ≈ 40 MFLOP + 24 stations' generator, routing and readouts ≈ 25 MFLOP; SERVE allocations (24 sorts of 32) < 0.2 ms on CPU |
| **Latency** | **≈ 5–12 ms per 100-ms tick** (MLX or MPS, launch-bound), face readout interpolated to 30 Hz |
| Nightly | replay of a 3-h day (108k ticks) with the hindsight teacher ≈ 10–20 min; adapter training ≈ 20–40 min |

**Must be measured:** p99 tick latency with the full stack loaded (target ≤ 20 ms); memory with 20 known people; nightly wall-clock; the merge rate live; the dither's visibility through the mouth-mostly avatar (§12 G12).

---

## 10. Evaluation (item 9; information for after the choice)

- **Published benchmarks as published:** Full-Duplex-Bench (turn-taking, backchannels, interruption handling); the VAP evaluation protocols (shift/hold, prediction at pauses); listener-response metrics as in the backchannel notes. Used as a floor only (fourth decision).
- **Continual learning:** GEM's ACC, BWT and FWT over Seamless sessions in sequence (the same pair's ~9 interactions in order, person-disjoint pairs held out); the stability-gap protocol (de-lange-2023 note), with the drop measured on held-out early-session probes in nats per tick.
- **Long-horizon:** chains of each pair's sessions, run with the nightly cycle between sessions; and cross-pair chains (one "her" meeting new partners) for company versus per-person bond.
- **Affective regions:** CD1's five-part protocol (§3).
- **The M6 harness:** the n_t slot takes the affect vector of §3.

---

## 11. Report 24 §7 (a)–(k) as switches

| | Switch | Settings and effect in In1 |
|---|---|---|
| (a) | s_ans | fraction of identified answers counting in (B1); speed of satiation only, never the ceiling (L7). Default 0.5 (CB1's suggestion, not a decision). Echoes never count; counting them is an ablation only |
| (b) | liveness | strict: L = 0 until contingency evidence; **prior-live (default):** a known present partner has L = 1 until a CUSUM of non-contingency reaches 5 nats; off: L ≡ 1 (a recording feeds) |
| (c) | one relationship changing her with everyone | per-night cap on Ψ^j → Ψ^self consolidation: 0 / 0.005 / 0.02 nats per tick on probes; plus an "undo last night" restore of the pre-night snapshot |
| (d) | stranger's warmth | weight of non-j warmth on BOND-company: 0 / 0.3 (default) / 1 |
| (e) | may rejection raise intake? | default **no**: HURT never adds accrual to BOND, so the ceiling is unchanged; setting ζ > 0 routes HURT completions to BOND accrual at gain ζ ≤ 0.2 (raises long-run intake; flagged) |
| (f) | anticipating lack while sated | default **off** (the empty room gives exact zero). On: Claude-independent scheduled accrual, where items enter BOND ahead of a learned absence forecast, capped at 10 % of Z_max |
| (g) | complementing relationships | not applicable as a risk: intake needs his warmth **in her display directions**, so a non-smile cannot feed |
| (h) | deployed temperament | the operator picks one of the 4,284 learned codes (or their centroid); also sets λ_b, μ_max, patience scales, T_sel inside the boxes |
| (i) | budget | §8.4 |
| (j) | fallback | first: SERVE at its attention limit (r → ∞) on the same stations, a slot-attention core; then Gn4 or D4 per the operator |
| (k) | deletion | deleting an episode removes its trace lines; Ψ^j and Q_j are re-derived by replaying the remaining traces (kept for 90 days by default) |

**Also switches:** J (juvenile start, §5.5); a set-point shift under chronic lack (λ_b adapts ±25 % over 4 weeks of Z near Z_max; default off); the frozen rest anchor (CD1 X2).

---

## 12. Open parts: go/no-go checks and decision rules (item 10)

All thresholds are in absolute units. Stage 0 runs G0–G4 and G7's operation-level part **before** the main run.

| | Open part | Check | Decision rule |
|---|---|---|---|
| G0 | SERVE kernel correct | fused kernel against the numpy reference on 10⁶ random rooms; conservation in fp32 over a 4-min session | max allocation error ≤ 1e-5 s and conservation error ≤ 1e-4 s per session, else use fp64 for r and fix the kernel before anything else |
| G1 | ordering not inert; gradients live | at init and after 1 epoch on 5 %: share of output-station ticks with ℓ* finite; surrogate-versus-exact cosine on 1,000 sampled ticks | share ≥ 0.5 and cosine ≥ 0.95, else lower the internal capacity box by ×2 and raise β to 50; if it still fails, train with output capacities only learnable downward |
| G2 | the queue carries the behaviour, not the hall | held-out drain-forecast NLL at 2 s: In1 against (i) SERVE at its attention limit on the same items and (ii) a GRU with the same state size, all with equal hall | In1 must beat both by ≥ 0.03 nats per tick. If it beats neither, **withdraw the internal stations** and keep queues only on the output servers (a physical-channel model); if it beats only (ii), report that capacity, not depletion, carries it |
| G3 | the bond is identified from Seamless | held-out: the latent-deficit model against the same model with BOND removed, on the NLL of seat behaviour in the 60 s after partner warmth bursts (≥ 90th percentile of w) | gain ≥ 0.01 nats per tick (absolute) and an inferred bid-view rate that falls after warmth in ≥ 60 % of bursts. Else ψ is fixed to a small innate positive map (stated as innate) and the bond's behavioural expression is declared untested |
| G4 | exact zero, literally | 10⁵ sampled states: Z_BOND = 0 against the station deleted, other states equal; every output of §5.6 | **bitwise equality in 100 %**, else find and gate the path; the main run does not start until it passes. The same for REST |
| G5 | echo excluded from the first day | an untrained-adapter agent, with a simulated partner returning her smile on the same channel at 0.3–1.4 s | BOND service exactly 0 in 100 % of trials, else the mask is wrong (it is innate, not learned) |
| G6 | negative evidence by overtaking is meaningful | on Seamless, E_neg (B3) against the plain wait time in predicting the bidder's next 60 s (her rate of re-bidding, face) | E_neg must add ≥ 0.005 nats per bid. Else drop o(t) and keep only idle-server evidence; state that "being passed over" is not distinguished |
| G7 | heavy-traffic narrowing in the learned net | PR of TAKE-IN class backlogs at top-5 % load moments against median moments | ratio ≤ 0.5 keeps the claim; else withdraw "overwhelm narrows" (the design stands) |
| G8 | regions affective | CD1's five parts | all five, else report which parts fail; regions that are turn phase only are not called affective |
| G9 | slow state at live size | first two live weeks: Z and drain times of BOND, HOLD and HURT within the 5–95 % range seen in pre-aged training | else widen the pre-aged prior and retrain the readout heads only (≈ $10) |
| G10 | forgetting | BWT on early-session probes after 9 sessions ≥ −0.01 nats per tick; stability-gap dip ≤ 0.05 nats per tick | else halve the night budget and double the anchor ratio; re-run |
| G11 | M1 runtime | p99 tick ≤ 20 ms; resident ≤ 1 GB | else N = 16 and drop the hall to 4 layers; re-measure |
| G12 | liveness through a mouth-mostly avatar | first live week: rate of dither-contingent answers with the operator present | if the CUSUM ever crosses 5 nats while he is demonstrably present and engaged, raise the dither σ to 0.5, and keep prior-live as the default |
| G13 | pooling learnable from Seamless | χ fitted on acquainted against stranger pairs (improvised graph) | χ significantly > 0 (person-cluster bootstrap) keeps (B5) learned; else χ becomes a temperament constant (switch h), stated as an untested assumption |
| G14 | patience across 100 ms – 14 days | the log-rate head's coverage on pre-aged items | if items older than 1 day are never served or abandoned in replay, re-parameterise patience in log age bins |

**What In1 cannot express** (as written):
- **Simultaneity without competition.** Two things on one output server always share it, so blending is forced. A face showing two independent signals on different muscles needs them on different stations; BROW-EYE and MOUTH-CHEEK allow that only coarsely.
- **Wanting that is not work.** Every state is work that waits for service. Free-floating mood without items exists only as drain-time and pooling patterns, not as a field.
- **His beliefs.** Her model of him holds his rooms, not his model of her.
- **Triads, touch, interoception** beyond the motor body and REST.
- **Despair and detachment.** Needs never renege by default; the switch is left to the operator.
- **A sated agent cannot be hurt by being ignored** through BOND (only through HOLD as unfinished business). Whether that is right is a value question.
- **Learning from a single event of great size** is weaker than in hysteresis-based designs. Memory here is kept by waiting, not by magnitude.

**Mechanical differences from the nearest earlier designs** (for the critics):
- Gn4's relevance slots discharge by **responsibility** for an arrived unit, with response hazards. In1's items discharge by **service under a capacity**, with waits caused by the work ahead.
- D4 and B4's ledgers conserve held mass by origin. In1 conserves **work**, and its exits (service, abandonment, balking, routing) are rates set by servers.
- Neither has capacity, overtaking evidence, an attention limit, the overload law or heavy-traffic collapse.

---

## 13. Binding repairs: where each is met

| Requirement | Where |
|---|---|
| s_ans convention and shared answer set; echo never counts; ≤ 1.5 s same channel; cross-channel inside 1.5 s is an answer; within 30 s | §5.2 (B1) |
| exactly three snippets | §7.3 |
| fixed max_tokens and settings; no length bins | §7.2 |
| fixed prompt note section | §7.4 (none) |
| no draft penalties, no behaviour floors; reflexes act on the body | §5.3, §7.3, §2.4 |
| echo exclusion from the first day | innate mask; G5 |
| exact zero checked literally, incl. bond state carried in context | §5.6, G4 |
| hurt only on negative evidence, only as a response to her bid; not scaled by surprise; a present unresponsive partner is evidence | §5.4 (B3, B4) |
| load sharing scales with relationship quality; mutual co-regulation; trusted presence lowers costs | §5.5 (B5) |
| warmth from his not-with-her rest, scaled by range, slow re-estimation; frozen anchor a switch | §2.1 |
| per-person bond + company; juvenile start; set-point shift as a switch | §5.1–5.5, §11 |
| no hand-set attachment styles | §5.4 |
| rejection does not raise intake by default; sensitising, repair-bound hurt | §5.4, §11(e) |
| intake from his signals read before the need moves the state; only while present; bounded; rate identity | §5.1–5.2, L7 |
| absolute units; scale-corrected reads; pre-aged starts | §3, §6.3, §12 |
| shared MediaPipe reader; train in human reader space; avatar a live mask | §2.1, §8.1 |
| central properties checked before the main training run | §12, Stage 0 |
| no labels below Claude; nothing optimises his expressions | §2.4, §8.2, §7.3 |
