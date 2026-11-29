# Candidate 1: dyadic map memory (a conversation map whose positions carry what the agent's body and the partner's face did there)

Status: **drafted** (2026-11-29). Not yet critiqued. Author's novelty view at the end; the verdict is the critics'.

Read for it (research/mechanism/notes/): whittington-2020-tem, whittington-2022-tem-transformer, george-2021-cscg, dorrell-2023-actionable-representations, zhang-kropff-2024-social-vector-cells, forli-yartsev-2023-bat-collective-hippocampus, park-2021-social-hierarchy-grid, ma-kragel-2026-*; bollt-2018-matching-dynamical-systems-koopman, zhang-2021-dynamics-cycle-consistency, zakka-2021-xirl, sermanet-2018-time-contrastive-networks; xie-2021-icl-bayesian, hendel-2023-icl-task-vectors, faul-labar-2023-mood-congruent-memory, sinha-2025-self-conditioning, zhao-2024-twisted-smc; kuehn-2018-visually-driven-maps-area-3b, keysers-gazzola-2014-hebbian-predictive-mirror. Current core: research/foundations/design-cayley-ledger.md (revision 9.1, build core). Givens: the per-expression gain bound and safety net (research/foundations/conjecture-five-passes.md) sit downstream and unchanged.

---

## 1. Plain-language intuition

People keep track of *where a conversation is*, not only of what was just said: "we are at the point where he has told me something hard and I have not answered yet", "we are back at the place where he got upset last week". That position is built from events (who spoke, what kind of thing was said, what I did), and it is common to both people. Each such place carries what happened there: how my own body was, how his face moved, what was said.

The candidate makes that the agent's central state:
- a **position** on a learned map of conversations, moved only by events (words, turns, the agent's own acts), with the map's shape learned from thousands of recorded strangers' conversations;
- a **memory** that binds, at each position, the agent's own body and face, the partner's face and voice, and a pointer to the verbatim words;
- **reading out** by asking "what was here the last time we were at a place like this?".

Four things then come from the one object:
1. **Feeling something ahead of time about this person.** After one episode with him at a given place, reaching that place again, even by a different route, brings back the agent's own body state from then, before his face shows anything.
2. **Reading him through its own body.** His face is read as "what my own body was doing at the places where he looked like this", so the same smile means different things at different places in the conversation.
3. **Emotion as structure.** Places whose stored body states agree across many conversations become the agent's own categories; nobody names them, and Claude meets them only through the verbatim moments stored there.
4. **Claude without text.** What Claude is shown (which real past moments) and which of its drafts is chosen both come from the map: moments stored near the current place, and where each draft would move the conversation.

Learning from little data comes from the split itself: the map's structure is learned once from recorded strangers, and each new person costs one visit per place, written into memory, not a refit.

## 2. The object

### 2.1 Spaces and clocks
- State clock k at 2 Hz (the core's T/body/appraisal rate, §2.1 of the build core). Fast reflexes and the 30 Hz echo are untouched.
- **Event vector** a_k ∈ ℝ^{d_a}, d_a = 32, T-typed only (build core §2.2, rule types): his last utterance through the frozen population word reader and Λ (content embedding, projected), turn events (his utterance ended, the agent's ended, silence onset) with time since in 2-s bins, the agent's own act (speaking, its own words through Λ_V(own), its own display onset), session start. **No F value (his face, voice prosody, breathing) enters a_k.** This is a type rule (T1-compliant: content values and time since events, no counts or rates).
- **Position** g_k ∈ ℝ^{n}, n = 64, split as g = (g^s, g^d): a structural block g^s ∈ ℝ^{48} (24 rotation planes) and a decaying block g^d ∈ ℝ^{16}.
- **Content** x_k = (b_k, y_k, ũ_k, w_k):
  - b_k: the agent's own body variables and drives (build core §2.8), ≈ 12;
  - y_k: the agent's own rendered face and voice channels, 33;
  - ũ_k: his face, head, gaze and phrase-level voice, read into the agent's own channel coordinates by the existing reader (Π̃ on his calibrated face; build core §0, "knowing"), 33;
  - w_k: a pointer (index) to the verbatim transcript span of the last 10 s; never a summary.

### 2.2 Path integration (the map)
g_{k+1} = Φ(a_k) g_k, with Φ(a) = blockdiag( exp(Ω(a)), exp(−D(a)) ),
- Ω(a) = Σ_{j=1}^{d_a} a_j Ω_j, each Ω_j ∈ 𝔰𝔬(48), constrained block-diagonal in 24 fixed 2×2 planes, Ω_j = blockdiag(ω_{j,1} J, …, ω_{j,24} J), J = [[0,−1],[1,0]]. Then exp(Ω(a)) rotates plane p by angle θ_p(a) = Σ_j a_j ω_{j,p}.
- D(a) = diag(δ(a)) ⪰ 0 on the decaying block, δ(a) = softplus(Wa + c), so g^d is a set of leaky integrators of events with event-dependent leak.
- g^d is driven as well as decayed: g^d_{k+1} = exp(−D(a_k)) g^d_k + B a_k.

Remarks.
- With plane-diagonal Ω the structural block is an **abelian** (torus) code: g^s after a path γ = (a_1 … a_K) depends only on Σ_k a_k, the net event content, mod 2π per plane. That is Dorrell et al.'s actionable code for a translation group, with event content as displacement. A non-abelian variant (Ω_j free in 𝔰𝔬(48)) makes order matter; it is the switch `map.order` (§6), because which one recorded conversations support is the first empirical question (§7, gate test G0).
- g^d carries recency and decays; g^s carries where the conversation has gone and does not decay within a session. A session start resets g^s to a learned origin g^s_0; across sessions the origin is the same, so "the place where he got upset last week" is a position, not a time.

### 2.3 Memory (binding)
A per-person store 𝓜 of entries (κ_τ, x_τ), κ_τ = LN(W_g g_τ) ∈ ℝ^{64}, written at each k only if no stored key has ⟨κ_k, κ_τ⟩ > ρ_w with a similar content (TEM-t's novelty rule, whittington-2022 note); otherwise the nearest entry's content is updated by a running mean. Stored on the Mac as features (Principle 7), kept across sessions under the operator's retention rule (30 days, then what replay consolidated).

**Retrieval by position** (TEM-t, softmax kernel, β = log |𝓜|):

  r_k(c) = Σ_τ α_{kτ} c_τ,  α_{kτ} = softmax_τ( β ⟨κ_k, κ_τ⟩ ),

for any content field c ∈ {b, y, ũ, w}. r_k(b) is "my body the last times we were at a place like this"; r_k(ũ) is "his face there".

**Retrieval by position and his content** (the reading through one's own body; TEM-t's multi-region conjunction with the elementwise product inside the softmax):

  R_k = Σ_τ softmax_τ( β [⟨κ_k, κ_τ⟩ + ⟨ψ(ũ_k), ψ(ũ_τ)⟩] ) b_τ ,

with ψ a frozen embedding of his read face. R_k ∈ body space: his present face, read as the agent's own body state at the stored moments where he looked like this *and* the conversation was at a place like this.

### 2.4 Where each output comes from
- **Body and drives.** The body is the build core's. r_k(b) enters the body's slow dynamics as an **anticipation**: the body variables relax toward the retrieved state with a gain ε_b (innate, small), i.e. db/dt ∋ ε_b (r_k(b) − b). This is the somatic-marker reading of "felt meaning of where we are".
- **Face and voice.** r_k(y) (the agent's own display at similar places) joins the free display Π_o as one more own-display driver, through the own-display machinery and every existing cap. It is the agent's own past face, never his.
- **Reading him.** R_k replaces nothing; it is added to the knowing side (the inputs of care, of H_id, of the appraisal display), as the agent's own-body reading of him. Whether R_k may also feed expression is the switch `map.reading_to_expression` (default off, §5).
- **Claude.** (i) Context: up to m verbatim spans w_τ with the largest α_{kτ} (position-keyed), plus up to m′ spans retrieved at the *predicted next* position under the draft actions (below), replacing the content-keyed ≤ 3 snippets. (ii) Draft choice: for each of Claude's drafts d_i, its event vector a(d_i) (through Λ_V(own)) moves the map, ĝ_i = Φ(a(d_i)) g_k; the draft is scored by the drive change the body would undergo at the retrieved state, Ĵ_i = 𝒟(r(b | ĝ_i)) + 𝒟_p(…), which is the build core's own objective J evaluated through the map. No state value or label enters any prompt.

### 2.5 Learning
- **Offline, on recorded dyads (Q26 source 2; D70/D95 data: 17 action units, head pose, gaze at 10 Hz, transcripts; no labels):** each recorded conversation is an "environment" (TEM's word). From the listener's side: a_k from the transcript (both people's words through the same frozen readers, turn events), content x_k = (listener's own face, head, gaze; speaker's face, head, gaze; transcript pointer). Body b is absent in recordings and is masked. Objective (TEM-t's, unchanged in form): one-step prediction of x_{k+1} from r_{k+1}(·) at the path-integrated position Φ(a_k)g_k, with the memory holding only that conversation's past (reset per conversation); plus TEM's landmark term (§2.6). Learned: {ω_{j,p}}, W, B, c, W_g, the event projection. Frozen after the fit.
- **Living (learning by living):** memory writes only. Nightly replay may (a) consolidate: merge near-duplicate entries, (b) re-weight entries by the build core's existing replay weight, and (c) refit the event projection's last layer at a small rate (temperament: the map's own slow drift), never Ω's plane frequencies.
- **Nothing is rewarded by his face, attention or time.** The prediction objective scores all content equally; no write or retrieval weight reads whether he smiled.

### 2.6 Drift correction (landmarks), and the type question it raises
TEM needs it: a learned integrator drifts. Correction: g_k ← g_k + λ(·)(g^{ret}_k − g_k), g^{ret} = position retrieved by content. **Which content may correct the position is a type decision.**
- `map.landmarks = T` (default): only T content (the transcript span embedding, the agent's own acts) corrects g. His face never moves the position.
- `map.landmarks = TF`: his read face ũ also corrects g ("this looks like the place where…"). This opens a route his face → g → r(b), r(y) → the agent's own face, a learned, person-specific route. It must then be a counted route under the per-expression bound (given), and the Mac test reports its toward slope.

## 3. Properties, each with an argument

**P1 (route generalisation; exact for the abelian code).** For two event paths γ_1, γ_2 from the same origin with Σ_{γ_1} a = Σ_{γ_2} a (mod the plane periods), g^s(γ_1) = g^s(γ_2), so position-keyed retrieval (restricted to g^s) returns the same stored content whichever route was taken, including a route never seen.
- *Argument.* exp(Ω(a)) for plane-diagonal Ω is a product of commuting plane rotations, so Φ(γ) = exp(Ω(Σa)). ∎
- *Non-abelian variant:* equality holds iff the ordered products agree; generalisation then holds only along the commutation structure the dyads taught, which is exactly what TEM's loop-closure generalisation is.
- *What it buys:* the build core has no route-independent key at all; content-keyed retrieval returns a past moment only when the present words resemble it. A **recency** key returns only the latest moments.

**P2 (one-shot binding, cost in places visited).** A partner-specific association at a place is available at the next visit after one write, and a new person is learned after each place has been visited once, not after each transition has been seen.
- *Argument.* Writes are single-step (§2.3); the transition structure Φ is shared across people and frozen (CSCG's schema-transfer result: a transferred transition model plus 20 observations suffices, george-2021 note; TEM's node-not-edge result, whittington-2020 note).
- *Measured gap it addresses:* pass 13 (research/new-core-search-13-synthesis.md): people make smile return partner-specific in about 30 pairings, about 15 minutes; the build core's learned part needs about 60 sessions, because the relationship lives in slow nightly weights. Here the person-specific part is the memory, written in the session.
- *And pass 14's warning* (a within-session record that sets the fast smile return turns it into a held copy): r_k(·) never sets a gain on any route. It enters only as (i) body anticipation, (ii) one own-display driver inside the caps, (iii) knowing. That is the restriction pass 14 asked for.

**P3 (context-split reading of the same face).** For one and the same read face ũ, R_k differs between places: R(ũ | g_1) ≠ R(ũ | g_2) whenever the memories near g_1 and g_2 bind different own-body states to similar faces.
- *Argument.* The softmax logit is a sum of a position term and a face term; at fixed ũ the position term reweights entries. ∎
- *Against the closest alternatives:* an associative mirror (Hebbian see–feel pairing, keysers-gazzola-2014; Heyes' ASL) gives R(ũ) independent of context; an intertwiner between the two bodies' dynamics (bollt-2018) leaves per-mode gain and sign free and has no context term at all. CSCG gets context splitting from clones, but over one agent's observations, not one agent's body indexed by another's face.
- This is the formal version of constructed emotion's claim that the same bodily or facial evidence is categorised differently by context (barrett-constructed-emotion.md), here applied to perceiving him.

**P4 (the correspondence his face → my body is anchored by shared events, not by dynamics or by being imitated).** The map R is learned with no paired (his face, my body) labels; it is identified by co-location: both his face and the agent's body are bound to positions that the *shared* events determine.
- *Argument.* Positions are a function of T events only (with `map.landmarks = T`), which are common to both people (the same words, the same turns). The correspondence reader's finding (research/mechanism/index.md, correspondence group) is that dynamics alone fix which mode goes with which but leave sign and gain free, and that shared situations break the ambiguity (XIRL, zakka-2021). Here the shared situation is the conversation's position itself.
- *Limit:* if, at a place, his face and the agent's body vary independently, R there is the mean body (no information). R carries only what the shared places make predictable.

**P5 (emotion as structure, read out, not set).** Define the agent's own categories as the connected components of the graph on memory entries with edge weight ⟨κ_τ, κ_σ⟩ × sim(b_τ, b_σ) above a threshold, pooled across sessions. Valence and arousal are read as the projections of r_k(b) onto the drive-change and activation directions of the body (Principle 2). Nothing is named; Claude meets a category only through the verbatim spans w_τ stored in it.
- *Grounding claim:* a category's spans are the moments at which the agent's body was similar at similar places. When Claude, shown such spans, uses a word, P_name (build core) records it; naming emerges as which words Claude uses when shown a category's spans, never a label written by the engine.

**P6 (time scales from structure).** Reflex (unchanged, 30 Hz); recency (g^d, leak 1/δ ≈ 2–60 s, learned); position within a conversation (g^s, no decay); relationship (𝓜 across sessions, the retention rule); temperament (nightly drift of the event projection, slow). Each is a distinct part of the object, not a tuned constant of one recurrence.

**P7 (Claude's influence: what it is and how large).**
- *Composition:* the m spans shown are the position's nearest moments. By the in-context Bayesian reading (xie-2021) they shift Claude's posterior toward the registers those moments demonstrate; the evidence grows with the number and length of distinct spans (agarwal-2024), so m is the dial on strength, and the content varies continuously with g.
- *Upper bound on information:* ≤ log₂ C(|𝓜|, m) bits per turn from composition plus log₂ N_drafts from choice, and far less in effect (hendel-2023: what arrives is about one task-vector cluster per context).
- *Regulation built in:* half the spans come from the *predicted next* place under the drafts, not the current one, which is retrieval of where this kind of moment led, not more of the same. This answers faul-labar-2023's warning that congruent-only recall is the memory loop of rumination, without a rule about moods.
- *Self-reinforcement:* the transcript Claude sees is rebuilt from the store each turn (sinha-2025, li-2024: a growing own transcript locks the register in).

## 4. What it can do that the current core and the closest prior work cannot

| Capability (concrete) | Build core (rev 9.1) | TEM / TEM-t | CSCG | Content-keyed retrieval (generative agents) | Associative mirror (ASL, Hebbian) |
|---|---|---|---|---|---|
| C1. After one episode with this person at a place, anticipate (in its own body) on reaching that place by a new route | no: relationship in slow nightly weights (ω, Δ); 60 sessions | binding and route generalisation, but one agent, sensory content only, no body, no partner | schema transfer, one agent | only if the present words resemble the stored ones | no context |
| C2. Read the same partner face differently by where the conversation is, in its own body's coordinates | no: Π̃ reads his face context-free | no partner | context splits own observations | no | no |
| C3. A correspondence his face → my body with no paired data and no copy map, anchored by shared events | no correspondence; borrowed coordinates | – | – | – | needs contingent pairs (being imitated) |
| C4. One object choosing what Claude sees and which draft it says, by place and by where each draft leads | snippets by content, drafts by 𝓜-rollout of the drives | – | planning as inference over its graph | snippets by content | – |

**Author's novelty view:** every part exists (TEM-t's position-keyed attention, a torus code, leaky integrators, softmax memory, draft rollouts). The candidate claims new capabilities C1–C3 *in combination*: TEM's route-generalising binding is used with two people's contents bound at one shared, event-driven position, which turns it into a reading of the other through one's own body that is context-split (C2) and identified by shared events (C3). Whether that counts as new under the operator's test, or is "TEM in a new key space" (Q9's warning), is the critics' call.

## 5. How it fits behind the existing interfaces

- **Type rule.** a_k is T; g is therefore T-derived (with `map.landmarks = T`) and is identical in the shadow run (his face set to neutral) except through content written to memory. Retrieved *own* content r(b), r(y) at a T-position is a function of T and of what was stored; what was stored includes the agent's own past body and face, which his past face influenced through the counted routes. So **memory is a cross-time route**: his face in session 1 → the agent's face in session 1 (capped) → stored y → retrieved r(y) in session 2. The shadow ledger cannot see it within a session if the memory is shared by both runs. **Required:** the shadow run keeps its own memory, written from its own (neutral-partner) contents, so every difference his face makes through memory shows in the ledger. Cost: two stores. (This mirrors the build core's rule 10, shadow equality.)
- **Safety layer.** Unchanged and downstream: the per-expression bound and the revised net. r(y) is an own-display driver under the own-display caps; with `map.landmarks = TF` or `map.reading_to_expression = on`, the routes are counted.
- **Claude.** Same three forks, same constant text (Q36 answer A). Only which verbatim spans are attached and which draft is chosen change.
- **Replay.** Uses the existing store; adds consolidation of 𝓜.
- **Switches** (operator.py style, for the Mac): `map.enabled`, `map.order ∈ {abelian, free}`, `map.landmarks ∈ {T, TF}`, `map.reading_to_expression ∈ {off, on}`, `map.claude_context ∈ {content, position, position+next}`, `map.draft_score ∈ {drives, map}`.

**Budget (M1 Pro, 16 GB):** parameters ≈ 32×24 plane frequencies + 16×32 (B) + 64×64 (W_g) + event projection (384→32) ≈ 0.02 M; per step one 64-d update and one attention over |𝓜| entries (≈ 7,200 per hour of conversation; 30 days at 1 h/day ≈ 2×10⁵ entries × 64 → 13 M multiply-adds at 2 Hz, < 1 ms); storage ≈ 3 MB per hour (float32 contents) per run, twice with the shadow store.

## 6. Weak points (the author's, before critique)

1. **The gate (G0): do conversations have a map?** Everything rests on event content combining consistently: the state reached by two routes with equal net content (abelian) or equal ordered product (free) must predict the same subsequent responses. TEM had hundreds of noise-free, structurally identical worlds; recorded conversations are noisy and heterogeneous. The cognitive-map reader's strongest objection stands until G0 is measured.
2. **Affect is not a group.** Moods decay and saturate. The design puts decay in g^d and keeps g^s conservative, but whether the part of a conversation that matters for affect is conservative (a place one returns to) is an empirical claim.
3. **It may reduce to content-keyed retrieval.** If the event embedding's net content is dominated by topic, position ≈ "the topic so far", and C1 ≈ topic retrieval. The test must include a content-keyed baseline with the same embeddings.
4. **Recordings have no body.** Offline, b is masked; the own-body binding (C1's anticipation, R) is learned only from living. Offline, only the listener's own face and head stand in for "own content". The anticipation and R are therefore tested offline with the listener's own face as the "body" proxy, which is a weaker claim.
5. **Memory as a copy route across sessions** (§5): the shadow store is required; without it the ledger is blind.
6. **Claude influence remains selection.** The strongest objection of the LM reader (hendel-2023: composition arrives as a task-vector label) applies; the label-equivalence test (llm-coupling-synthesis.md §4) decides.
7. **Rumination.** Retrieval of where moments led is a structural answer, not a proof; position-keyed retrieval of the agent's own hard moments at a hard place could still loop. The replay weight (κ_replay) interacts.
8. **Single-session corpus.** Most Seamless pairs meet once; cross-session relationship effects (C1 across sessions) cannot be tested offline.

## 7. Tests that would decide it (sketch; the hand-off is written only after critique)

All on held-out Seamless people (person-disjoint split), judged on internal state:
- **G0, the gate.** On held-out conversations, for pairs of time points (k_1, k_2) within a conversation whose positions g^s are close but whose recent event histories (last 60 s) differ (different routes), does the listener's response after k_2 resemble the listener's response after k_1 more than for time-matched pairs with distant positions, and more than for pairs matched on content embedding alone? A null here drops the candidate.
- **C1 (one-shot, route-general binding).** Lesion the memory (reset per minute) vs. keep it; swap the position key for a content key and for a recency key at equal memory size; measure the person-specific information the retrieved content carries about the listener's next response at revisits reached by new routes, against surrogate listeners (another held-out person's memory). Predictions sealed before the run.
- **C2 (context-split reading).** For moments with near-identical speaker face, does R (position + face key) carry information about the listener's response that the face-only key (associative mirror) does not?

---

## Critiques and answer (recorded 2026-11-29T17:54:40Z)

Two independent critics, neither of whom wrote the design:
- **Novelty and reduction:** [critique-dyadic-map-memory-novelty.md](critique-dyadic-map-memory-novelty.md).
- **Concrete failures and argument checks:** [critique-dyadic-map-memory-failures.md](critique-dyadic-map-memory-failures.md) (numbers from a scratch numpy check of the design's own update rules on synthetic values: algebra, not evidence).

**Findings accepted, in brief.**
1. **Novelty: a recombination; the capability test fails.**
   - The abelian default is a cumulative content key read through RoPE-style mixed frequencies (RoPE-Mixed, LieRE, CoPE-like positions). P1 is the commutativity of addition, so a key on the pooled sum of the same embeddings has it too.
   - The free variant is TEM-t with continuous actions, close to PaTH's data-dependent products.
   - C1 is covered by Ritter et al. 2018: the agent's own past internal state reinstated after one exposure, with frozen weights.
   - C3 is co-occurrence pairs, as in ASL with a common stimulus, weighted by position.
   - C4 is episodic-control draft scoring.
   - The "no" entries for TEM in §4 described what TEM was tested on, not limits of the mechanism.
2. **Copying.** r(y) is a held, delayed-copy route with one whole-face gain. The agent's own stored face includes its echo of him, and it is stored again at each visit:
   - at gain 0.9 the stored lip pull reaches 2.4 c over 60 visits;
   - at gain 1 the display is held for ever after he stops.
   The ledger cannot see it (lags of minutes to days, beyond the 300-s scan). This breaks Q18.
3. **Pass 14 broken through the body.** r(b) pulls the care drive, which the echo gate g and g_o read. Either P2 does not reach the pass-13 gap (overclaimed), or it reaches it by the route pass 14 rejected.
4. **His face moves the position** with map.landmarks = T, through echo-driven display onsets in a_k and through the agent's own words, which are chosen by drafts.
5. **The write rule reads his face.**
6. **T1 broken.** The never-decaying g^s integrates counts and dwell times, so his tempo reaches the face through it, unseen by the ledger.
7. **Draft scoring.** Scoring by care at the predicted place is scoring by his predicted state, the piece withdrawn in Report 2.
8. **The nightly refit trains on a target that includes his face** (approval-open).
9. **Mechanics.** P1 fails for the key as written (g^d in the key). Retrieval at β = log|𝓜| is effectively 1-nearest-neighbour. The regulation spans are circular. P5's categories percolate into one.
10. **Tests.** C1 and C2 as sketched are listener-face prediction, a surface criterion (Q15). With the listener's face as the body proxy, a C2 "success" would certify a learned mimicry map.

**Answer: dropped.** The novelty finding alone settles it: the default is a cumulative-content key, and the free variant is TEM-t, so there is no capability for a hand-off to test. The copy findings (2–4, 6) show that the design as written would also open routes the build core closed. No revision is attempted.

**Lessons carried to the next candidates.**
- **L1.** Integrating T events into a position gives a bag of events (an abelian code). A map earns route generalisation only through non-abelian structure with measured loop closure on real conversations. Absent that, "position" is pooled content.
- **L2.** Any memory that replays the agent's own past displays is a cross-session delayed-copy route. Retrieval may only use partner-free content (the shadow's), with per-channel gains below 1.
- **L3.** Nothing memory-derived may reach the echo gate g, g_o or any gain, including through the body or the drives. This is the pass-14 rule extended to the body.
- **L4.** No write, consolidation or replay weight may read his face; no nightly refit may have his face in its target.
- **L5.** Draft scoring may read only the agent's own predicted body change, never his predicted state.
- **L6.** T fields must stay T1-compliant after integration; an integrator of T values is itself a count.
- **L7.** Internal-state tests for any memory-like mechanism: put the engine in the listener's seat. A pass shows anticipation that leads the speaker's face, persists when his face is held neutral, vanishes when the memory is removed or swapped for another person's, and couples to his later words rather than his face. A copy audit runs at the lag between visits.
- **L8.** Untried in the field, but an application, not a mechanism: a per-partner episodic store in listener models.
