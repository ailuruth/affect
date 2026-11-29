# Critique: dyadic map memory, concrete failures (independent critic, 2026-11-29)

Design critiqued: research/mechanism/candidates/dyadic-map-memory.md (drafted 2026-11-29). I did not write it. The standard is Q19: concrete failures, not rigour. A proof gap is reported only where it hides a failure. Binding context read: brief.md (Principles 1–10, Long-term goal); questions.md Q15, Q18, Q20, Q22, Q26, Q29 and its 2026-11-28 note, Q36, Report 2; conjecture-five-passes.md (the per-expression bound is a given, downstream); design-cayley-ledger.md §0–§2.14 (types, rule 10, shadow ledger §2.13), r5 §2.2 (the type rules T1 and E1, where Ω covers "the agent's own realised words, draft choice, retrieval, its own turn events"), spec A15 ("no counter, accumulator or event rate is a T field"); new-core-search-13-synthesis.md §3–§4 and pass 14 (§9); llm-coupling-synthesis.md; critique-6-design-cayley-ledger-agent.md (the state-selected line); DECISIONS D117–D118; the TEM-t and Faul & LaBar notes.

Numbers marked (calc) come from a scratch numpy check of the design's own update rules on synthetic values. They are algebra, not evidence about people. Each formula is given inline so it can be reproduced.

## Summary

- **Fatal to the abelian default's claim, not to the candidate.** With plane-diagonal Ω, the position g^s is a periodic function of the *sum of all events since session start*. So P1's "route invariance" means only invariance to reordering the same events, and position is "topic and counts so far" (weak point 3 holds by construction). It is also an accumulator in a T field, which the core's T1/A15 rule forbids (findings 5–6).
- **Serious (copying and the ledger).** Retrieving the agent's own past face r(y) into its display is an uncounted route. It works across sessions, it feeds itself, and its one unnamed whole-face gain runs the face from flat to a held, delayed copy of his past face at that place. The ledger cannot see it: the lag is days, and the ledger skips constraints while he sits at baseline (finding 1). His face also reaches the position despite `map.landmarks = T`, through "own display onset" and through the agent's own words (finding 3). The memory write rule reads his face (finding 4). r(b) reaches the echo gate through the drives and the agent's own face. So P2 either does not touch the pass-13 smile-return gap, or it touches it through exactly the route pass 14 rejected (finding 2). The shadow store can be built, but it is not enough (finding 11).
- **Serious (Principle 6, Report 2).** The map-based draft score needs 𝒟_p at the predicted place, which is his predicted state: the withdrawn "score drafts by how he would feel". Its r(b) part is a one-shot selection that is open to his words and his presence. Nightly refitting the event projection on a target that includes his face is a learned expressive route, approval-open by pass 7's Proposition 1(a) (findings 9, 10).
- **Fixable.** Landmark correction shrinks the torus to its centre (finding 7). Retrieval with β = log|𝓜| is effectively argmax, and one of its two terms swamps the other (finding 12). The running mean starves rare events and relationship change (finding 13). The "predicted next place" spans are circular and nearly equal to the current place (finding 14). P5's components merge into one giant component (finding 15). Tests G0/C1/C2 need different baselines, and an internal-state form rather than listener-face prediction (finding 18). No situation-specific rule was found (finding 17).

## Findings

### 1. r(y) is an uncounted, self-feeding, cross-session copy route with one whole-face gain (serious)

**Scenario.** Session 1: at position P (say, after he tells a story he enjoys), he smiles broadly. The fast echo puts G_LP u = 0.224 (0.64 c_LP, c_LP = 0.35) on the agent's lip pull, plus cheek raise and the laugh channels. That face is stored as y at P. From then on, every time the conversation reaches a place near P, r(y) returns that face. §2.4 adds it to Π_o "as one more own-display driver", with a gain the design does not name; call it γ_y. The face shown at P is then stored again at P (by running mean). So:

  m_{n+1} = m_n + (e_n + γ_y m_n − m_n)/n,  where m is the stored LP at P and e_n is the echo at visit n.

(calc, e = 0.224 for 60 visits): stored LP = 0.224 / 0.295 / 0.415 / 0.634 / 0.849 / 1.048 at γ_y = 0 / 0.25 / 0.5 / 0.75 / 0.9 / 1, which is 0.64 / 0.84 / 1.19 / 1.81 / 2.43 / 3.0 c_LP before saturation. If he then stops smiling at P (e = 0), the agent still shows γ_y m: 0.206 → 0.147 over the next 60 visits at γ_y = 0.5, 0.76 → 0.71 at 0.9, and 1.05 held for ever at 1.

**Why nothing stops it.**
- The free display is T-only by definition (design §2.7: "free display (T only)"). r(y) is not T: the stored y contains every partner-caused part of the agent's past face (echo, cone, appraisal). Adding it to Π_o breaks the free display's type.
- r(y) is not in the route table (§3.11), and it has no sup-gain bound. The counted total is already 0.974 c_k on LP with no slack (pass 14, C2).
- Within a session the ledger sees it only to the extent it correlates with his *current* face at lags 0–300 s. When he no longer smiles at P, his windowed deviation sits near baseline. Constraints with |π| < 0.10 RMS are skipped (§2.13, step 1), so the ledger does nothing. The reproduced face correlates with his face at lag "time since the last visit to P", which ranges from minutes to days, and the scan stops at 300 s.
- Lemma S\* bounds the across-session seam only for the ω process. Memory is a second across-session process with no bound.

**Against Q18.** γ_y is a single quantity, and it acts on every channel at once (the whole stored face). Turning it from 0 upward takes the agent from "no memory display" to a replay of his place-typical face at the counted share, and the self-feeding loop amplifies that by up to 1/(1 − γ_y). It cannot flip sign per channel. And copying of his past face *becomes a state the agent settles into* (the γ_y = 1 row never decays). That fails all four refined Q18 conditions.

**Fix (general).**
- Store for expressive retrieval only the partner-free part of the agent's face: the shadow's y (the face it would have shown at his baseline), never the factual y.
- Make r(y)'s gain per channel, named, inside the own-display mask, and < 1, so the self-loop stays bounded: stored ≤ e_T/(1 − γ_k), where e_T is the T-only part.
- Put r(y) in the route table as a T-display route, so it is type-equal in both runs and needs no ledger.

With that fix, r(y) carries the agent's own T displays at a place (its relief smile there), not his face.

### 2. Pass 14's warning is not respected: r(b) reaches the fast smile return through the drives and the agent's own face (serious)

**Scenario.** b_k includes the drives (§2.1: "body variables and drives"). The anticipation term db/dt ∋ ε_b (r(b) − b) therefore pulls the care drive 𝒟_p toward the value stored at places like this one. The echo gate g reads 𝒟_p(N_L) and V_own (core §2.1, gate inputs). The own-display gate g_o reads 𝒟_p(N_L) and the agent's own face. The agent's own face carries the newborn rows driven by b. So the memory sets, at every revisit, an input to the gain on the one-sided smile–laugh echo. That gain:
- varies within a session (memory is written in-session);
- holds after the words that caused it have passed (g^s does not decay);
- follows the relationship ("how my body was with him here").

This is the shape pass 14 rejected for ω^s in g (§9.1, §9.10 A-i): a partner-set, slowly varying gain on a channel that is not zero-DC after rectification. C6 there showed 0.41–0.70 c on LP at Claim O‴'s floor, against a declared R1g of 0.31 c.

**The dilemma for P2.** The pass-13 gap is *smile return*: Korb-type gating within about 30 pairings. The design says "r_k(·) never sets a gain on any route".
- If that is true, the memory cannot change smile return, and P2's "measured gap it addresses" is overclaimed: it changes only the agent's own displays and its anticipation.
- If it does change smile return, it does so through b → 𝒟_p/V_own → g, which is the rejected route, and only the safety net bounds it.

**Fix.** Choose explicitly.
- Either add a rule (call it 11″): *no input of g or g_o may be a function of 𝓜*. To keep that true through the body, the anticipation term must write a separate variable b̂ ("anticipated body") that drives J and the knowing side but is not read by g, g_o, the newborn rows or the face. Then P2 is restated as not reaching smile return.
- Or declare the route in R1g under A-i's operator decision, re-measure R1g with a memory input that follows his slow level, and accept the net as its only bound.

### 3. His face reaches the position although `map.landmarks = T` (serious)

**Route (a), "own display onset" in a_k.** He smiles, and the fast echo produces an agent smile 0.45 s later. If "the agent's own display onset" counts echo onsets (the text does not exclude them), that onset is an event in a_k and rotates g^s. Because g^s never decays, the position then carries a session-long count of how often the agent smiled, which is a count of his smiles. r(b), r(y) and the spans shown to Claude all follow it.

**Route (b), the agent's own words.** Under the core's own types (r5 §2.2), the agent's realised words, draft choice, retrieval and own turn events are **Ω**, not T. The draft choice is scored on his face through 𝒟_p(N̂_F) (pass 14 §9.3), and now also through R (finding 8). The spoken draft enters a_k through Λ_V(own) and moves the position *for the rest of the session*. In the core this Ω → T port (R50) is attenuate-only and acts on g at one turn. Here it is additive, and it is held.

**Consequences.**
- §5's claim "g is identical in the shadow run except through content written to memory" is false under route (a): with his face at baseline there is no echo onset, so the shadow's g differs.
- Route (b) is invisible to the ledger, because the shadow holds Ω at its factual value.
- Calling a_k "T-typed only" mislabels two of its fields.
- In the recordings, a_k comes "from the transcript" only. So the display-onset dimensions of the frozen Φ are never fitted offline but are used live: a train/use mismatch.

**Fix.** Remove display onsets from a_k, or restrict them to onsets of T-only displays (L_d, the Π₀ rows) after finding 1's fix. Declare the agent's own words in a_k as a new Ω → T port with its own bound, or restrict a_k to *his* words and turn events. Then state that the two people's positions are not the same object (see P4).

### 4. The write rule reads his face, and a pointer cannot be averaged (serious, fixable)

**Scenario.** §2.3 writes a new entry "only if no stored key has ⟨κ_k, κ_τ⟩ > ρ_w with a similar content". Content is (b, y, ũ, w). At a familiar place:
- If he is neutral (as before), the moment merges into the existing entry at weight 1/n.
- If he smiles (ũ dissimilar), a fresh entry is written at full softmax weight.

So moments when his face was unusual, which are mostly his smiles and laughs, are over-represented in memory. They are also over-represented in r(b), r(y) and in the spans Claude is shown. This contradicts §2.5's "no write or retrieval weight reads whether he smiled". It is not a reward, but it is a write weight set by his smile. Through finding 1's route it adds smiles at those places.

Two further breaks:
- Because whether a moment is merged or written depends on F, the stored b (a T field) becomes a function of his face. Rule 10's shadow equality for T then fails as soon as the two stores merge differently.
- w is "a pointer (index)". "The nearest entry's content is updated by a running mean" is undefined for w. Whichever span is kept, the other is lost, so the merge rule also decides which verbatim moments Claude can ever see.

**Fix.** Make the novelty test read the key and T content only (TEM-t's rule is "if no stored (g, x) pair is already similar", skip the write; it does not average). Keep a list of span pointers per entry, capped, newest first.

### 5. The abelian code is a bag of events: position = cumulative content plus counts, and an accumulator in T (fatal to the abelian claim; serious for the candidate)

**What g^s is.** For plane-diagonal Ω, θ_p = Σ_j ω_{j,p} (Σ_k a_k)_j. So g^s is 24 sinusoids of a fixed linear projection of the summed event vectors since session start. Before W_g, the inner product between two positions is Σ_p cos(θ_p(γ_1) − θ_p(γ_2)), a stationary kernel on the *difference of the two event sums*. It is a random-Fourier-feature kernel on cumulative content. Consequences:
- **Order is erased.** "My father died … I got the job" and "I got the job … my father died" reach the same g^s. For affect the order is what matters (good news after bad is not bad news after good). Only g^d keeps it, and g^d is what P1 drops (finding 6).
- **8 dimensions of event content never move g^s.** d_a = 32 inputs map to 24 angles, so the map a ↦ θ has a null space of dimension ≥ 8.
- **Revisits need cancelling events.** Utterance embeddings share a mean direction, and turn indicators are non-negative. Unless the learned projection gives some events displacements that cancel others ("answered" = −"asked"), the sum drifts with every event and the conversation never comes back to a place. Then every moment is a new place, and P2's "cost in places visited" equals cost in moments.
- **Cross-session "same place" means "same cumulative content since session start".** The origin is reset each session (§2.2). "The place where he got upset last week" is reached again only if the whole session so far nets to last week's sum. That happens near the origin (openings) and otherwise only by kernel similarity of the sums, which is content retrieval.
- **Noise.** Paraphrase and ASR noise accumulate as a random walk in phase. (calc) Per-utterance noise of 0.05 rad per plane gives a phase s.d. of 0.71 rad after 200 utterances (mean cos 0.78) and 1.41 rad after 800 (mean cos 0.37). After a few hundred utterances, cross-session keys at "the same place" are close to uncorrelated.
- **Type rule.** T1/A15: within a session every T value is a function of the last utterance(s) and the time since, or a filter of the latch sequence *with weights summing to ≤ 1*. "Counters, accumulators and event rates are forbidden in T." g^s weights every event by 1 and is a counter of events mod 2π. g^d, a leaky integrator of turn indicators, is an event-rate estimate. If a_k holds "his last utterance" at every 2-Hz step (the text allows this reading), Σa is weighted by how long each utterance stayed last. Then the position depends on his tempo, and Claim T1 ("tempo does not reach the face") fails through r(y) and r(b).

**Consequence.** For the default `map.order = abelian`, P1 is true but vacuous, and C1 reduces to retrieval keyed on cumulative content (weak point 3), plus a clock and a turn counter. The proposed content-keyed baseline ("the present words") is the wrong baseline. The right one is attention keyed by a linear projection of the *summed* embeddings (finding 18).

**Fix.** Only the free variant (`map.order = free`), or an abelian code with signed, learned displacements *and* a demonstration that revisits occur, can carry a claim beyond this. In either case the type rule needs an explicit extension: position may be a non-decaying function of the event *sequence* (not of event times), read only by retrieval, never by a gain. It also needs the tempo argument redone with a_k defined at event times only (no per-step fields).

### 6. P1 fails for the key as specified, and the offline objective pushes the map toward a recency key (serious)

**P1 vs §2.3.** P1 is stated for retrieval "restricted to g^s", but κ = LN(W_g g) uses the whole g = (g^s, g^d). Counter-case: the same events A, B in the orders A B and B A. g^s is equal, g^d differs (B recent versus A recent), so κ differs. With β = log|𝓜| and keys of norm² 64 (finding 12), a cosine gap of only 0.01 changes the weight ratio by 2,470 at |𝓜| = 2×10⁵ (calc: 12.2 × 64 × 0.01 = 7.8 nats). So the retrieved content differs.

**The objective chooses g^d.** Offline, the target is one-step prediction of x_{k+1} at 2 Hz from the same conversation's memory. Faces, head and gaze are strongly autocorrelated at 0.5 s, so the best key is "the most recent entries". Training will put W_g's weight on g^d, or make g^s a clock (θ_p ∝ elapsed time), so that the nearest key is the latest one. Either way the learned map is a recency kernel, and G0 tests positions that carry no structure. TEM avoids this by training on random walks over discrete worlds with no autocorrelated observations.

**Fix.**
- Use g^s alone as the key, and give g^d its own key with a separate temperature.
- Predict at event times (the listener's response 2–20 s after each utterance end, as L_d's fit does), not the next 0.5-s frame.
- Exclude entries from the last 30–60 s from retrieval during training.
- Report the learned W_g weight split between g^s and g^d.

### 7. Landmark correction collapses the torus (fixable)

**Scenario.** §2.6 corrects g ← g + λ(g^ret − g) in Cartesian coordinates. A convex combination of two points on a circle lies inside it, and rotations preserve radius, so nothing restores it. (calc, retrieved position on the current radius, phase error s.d. 1 rad): λ = 0.1 shrinks the mean per-plane radius to 0.47 after 20 corrections, 0.15 after 50 and 0.001 after 200. λ = 0.05 gives 0.38 after 50. Even with errors of s.d. 0.3 rad, λ = 0.1 reaches 0.45 after 200. As the radii fall, LN rescales W_g g, so g^d and noise dominate the key: the positions collapse together (living failure mode "collapse of all positions").

With `landmarks = T` there is a second problem. The landmark content is the same transcript embedding that drives the position, so each correction pulls g toward where similar words were said. That is content retrieval again (finding 5).

**Fix.** Correct phases, not coordinates (θ ← θ + λ wrap(θ^ret − θ)), or renormalise each plane after the correction. Use landmarks other than the drive signal, or state that `landmarks = T` adds no independent anchor.

### 8. R is not knowing-only as placed, and P4's identification fails when he mirrors the agent (serious)

**Placement.** §2.4 adds R to "the inputs of care, of H_id, of the appraisal display".
- The appraisal display is an expressive route (y_A). R contains ψ(ũ_k), his *current* face.
  - If R enters the selection α, it breaks pass 14's B-ii: the selection may read no F signal whose spectrum overlaps the band. Under the sign-following adversary, the windowed slope reached 1.02 per unit share against the 0.778 bound.
  - If R enters the partner factor itself, it is a DC-bearing partner level, and Lemma S(ii) admits no time-varying coefficient on it.

  So "default off" for `reading_to_expression` is contradicted by the default wiring.
- **Care.** R → C_F → J → draft choice (R18′) → own words → a_k → position, which is held for the session (finding 3b).

**P4 (anchored by shared events, "not by being imitated").** Every memory entry pairs his face and the agent's body at the same moment: (ũ_τ, b_τ). R is the contingency E[b | ũ, place]. That is the associative mirror's pairing, conditioned on place. When he mirrors the agent, which the Long-term goal's S5 aims at, ũ ≈ the agent's displayed face, which is a function of b through the newborn rows. Then R learns the inverse of the agent's own display from being imitated, the ASL route P4 says it avoids.

**Fix.**
- Route R to H_id and C_F only, never to α or the appraisal partner factor; or low-pass it at τ ≥ 20 s per B-ii.
- For identification, partial out the agent's own recent display. For example, bind ũ minus the shadow-predicted part of his face that follows the agent's own display, or use only entries where his face onset precedes any agent display onset.
- State P4 as holding only when he is not mirroring.

### 9. Draft scoring through the map reintroduces scoring by his predicted response, and makes approval selection one-shot (serious)

**The 𝒟_p term.** Ĵ_i = 𝒟(r(b | ĝ_i)) + 𝒟_p(…) leaves the care term unspecified. "J evaluated through the map" needs N̂ (his need) at the predicted place ĝ_i. The map can supply that only from retrieved partner content (r(ũ), R or r(w) at ĝ_i), which is *his state after the draft*. That is Report 2's withdrawn piece ("scored Claude's drafts by how you would feel"). It also breaks the reverse-appraisal T6 standard: "drafts that differ only in their predicted effect on her face get equal scores". **Fix:** evaluate 𝒟_p at the current state only, or drop it from the map score.

**The r(b) term.**
- The stored b at the place a draft leads to is the agent's body *after he responded* to a similar draft before. Its drops come from contact relief (his presence: the "time spent" Principle 6 names), from q̂ play relief (his amused words, which track his laughs by common cause; pass 14 §9.5), and from credited care.
- So the score prefers drafts that in the past kept him there and joking. It is satiable, like the core's rollout, but it is now **one-shot and person-specific**: one past episode at a place decides the ranking. The core's 𝓜-rollout learns this slowly, every night.
- **Mirror image: avoidance.** Places reached after the agent engaged with his grief stored a distressed body (care load, own distress row). Places reached after a change of topic stored calm. The map score then picks the subject-changing draft when he returns to the grief.

**Fix.** Score drafts only on the agent's T body under a predictor that excludes the contact and q̂ reliefs that his presence and amused words produce (as reverse-appraisal's K6 did for her state). Or keep the core's 𝓜-rollout and use the map for context only (`map.draft_score = drives`, as the default). Test the avoidance case explicitly.

### 10. The nightly refit learns an expressive route from his face (serious, fixable)

§2.5 (c) refits the event projection's last layer each night "at a small rate". The objective is TEM's one-step prediction of x, and x includes ũ (his face). The projection decides positions, and positions decide r(y) and r(b), which reach the face. A parameter on an expressive path is therefore trained by an objective that reads his features. By pass 7's Proposition 1(a) that is approval-open, and it falls outside Claim L's list of approval-closed learners. The parameters are also shared by the factual and shadow runs, so the shadow cannot see what his face taught them.

**Fix.** Freeze the projection after the offline fit (as the core freezes L_d and q̂). Or refit it nightly on T and own-T targets only (his words, the agent's T body, the shadow's y), with ũ removed from the target.

### 11. The shadow store can be built but is not sufficient (serious)

Two stores are cheap (≈ 3 MB/h each) and easy to keep. What still escapes:
1. **Ω held factual.** The shadow cannot call Claude, so it holds the spoken draft, the spans and the agent's words at their factual values (§2.13: "the shadow does not see T routes … the draft choice R18′"). Every route his face → store → draft choice or spans → the agent's words → a_k → position → r(·) is invisible (findings 3b, 8).
2. **Shared learned parameters** (finding 10).
3. **Parts uncorrelated with his current face**: the cross-session replay of finding 1 while he is near baseline, which the ledger skips. Lags beyond 300 s are outside the scan.
4. **The ledger's 30-min running budgets** restart their accounting within a session. Nothing accumulates across sessions.

**Cost not stated.** With separate stores the two runs' T state (b, through r(b)) diverges, which breaks rule 10. The ledger then counts part of the agent's own T displays (relief, distress rows) as partner-caused and may trim them.

**Fix.** Findings 1, 3, 4 and 10 remove most of the need: if retrieved expressive content is partner-free and the write rule reads only T, both runs' stores are identical by construction, rule 10 holds, and the single store is enough. What remains (spans and drafts) is then the core's R18′ channel, plus the held position move of 3b, which must be bounded or removed.

### 12. Retrieval is effectively argmax, and the two terms of R do not balance (fixable)

- **Argmax.** LN gives keys of norm² 64, and β = log|𝓜| is 8.9 at 7,200 entries (an hour) and 12.2 at 2×10⁵ (30 days). (calc) A cosine gap of 0.01 gives weight ratios of 294 and 2,470; a gap of 0.05 gives 10¹² to 10¹⁷. So r(·) is one past moment, it jumps between moments, and P7's "content varies continuously with g" is false. It also sharpens as memory grows.
- **One term swamps the other.** In R the position term spans ±β·64 ≈ ±780. If ψ is unit-normed, the face term spans only ±12.2. So R ≈ r(b) and the face is ignored (P3 holds only formally). If ψ is large, R becomes the context-free mirror. Nothing in the design sets the balance.
- **Duplicate spans.** At one write per 2-Hz step (the budget's 7,200 per hour), the top-m spans by α are m adjacent steps whose 10-s windows almost coincide, so Claude sees the same moment m times. That makes m, P7's "dial on strength", inert.

**Fix.** Use a learned temperature per term, with the logits normalised (TEM-t uses an elementwise product, not a sum), and choose spans with non-maximum suppression in time.

### 13. The running mean starves rare events and freezes the relationship, and the budget contradicts the novelty rule (fixable)

- A visit after n merged visits has weight 1/(n+1): 0.0099 after 100 and 0.001 after 1,000. "The place where he got upset last week", after 50 calm visits there, retrieves calm. A reconciliation after weeks of hurt at a place barely moves it. C1's one-shot claim holds only at new places.
- Q26 source 3 asks for the opposite: rare events made learnable fast.
- The budget (≈ 7,200 entries per hour) is one write per step, so the novelty rule, as costed, never merges.

**Fix.** Use a recency-weighted or count-capped update (e.g. a weight of at least 1/n_max), or keep separate entries and let replay consolidate them. Recompute the budget with the rule that is actually used.

### 14. Rumination and the "regulation built in" (serious, fixable)

- **Persistence, not loops.** g^s does not decay. Once he mentions his father's death in minute 2, every later key in the session carries that displacement. During thirty minutes of light talk about a film, retrieval keeps returning moments from past sessions in which the death had come up: r(b) pulls toward distress, and Claude is shown those spans.
- **Hard places stay hard.** The anticipation term moves each visit's b toward the stored b, and the running mean stores the result. The stored distress at a place outlives his recovery. The core's κ_replay = 4 distress weighting (pass 16: "risks dwelling on hard days") adds to this.
- **The regulation does not regulate.** The "predicted next place" is the current place plus one utterance's displacement, so its spans largely overlap the current ones.
- **The regulation is circular.** It needs Claude's drafts in order to choose Claude's context, but the drafts are written after the context. Both ways out break something: a second Claude call per turn breaks the ≈ 2 s turn budget, and using the previous turn's chosen draft makes the spans state-selected (finding 16).

**Fix.** Decay or windowing on the position key for cross-session retrieval, retrieval of where similar moments *led* (entries τ + Δ for a learned Δ of tens of seconds, which is TEM's successor reading and needs no drafts), and a bound on ε_b's fixed point (stored b must be written from the body *without* the anticipation term).

### 15. P5's categories percolate (fixable)

Connected components of a thresholded similarity graph are single-linkage clusters. As |𝓜| grows to 10⁵, chains of near neighbours link everything into one giant component at any threshold low enough to group across sessions. Raise the threshold and the components shrink to near-duplicates instead. Either way there is no stable set of categories. Also, nothing in §2.4 selects spans *by category*, so "Claude meets a category only through its spans" has no mechanism.

**Fix.** A density-based or nonparametric Bayesian clustering (the brief's direction), with span selection by category stated as a C4 channel under the label-equivalence test.

### 16. Claude coupling: admissible text, but little state reaches Claude, and one span set is state-selected (gap)

- **No state words or numbers enter any prompt.** Verbatim spans selected by a T-derived key are admissible under the synthesis criterion: the support does not depend on the state.
- **But position-keyed spans carry no body state.** The key is a function of the transcript plus what was stored, so "Claude without text" is mostly recall keyed on conversation history. Only the draft choice carries the agent's body (≤ log₂ N per turn).
- **The m′ "predicted next place" spans** are selected by the state-scored draft. They are state-selected context, admissible as verbatim text, but they need the label-equivalence and leakage tests (synthesis §4), which the design names but does not apply to them.
- **"The transcript Claude sees is rebuilt from the store each turn" (P7).** If that replaces the literal recent turns with position-nearest spans, Claude loses the last exchange. If it keeps them, the self-reinforcement argument does not apply.
- **Old spans arrive with no time marker.** Spans from past sessions (what he said last week) need one, or Claude will treat them as current.

### 17. Hand-coded rules (Q29 and the 2026-11-28 note): none situation-specific; four constants unnamed

ε_b (a body coupling constant), ρ_w and the 10-s span (engineering), the m/m′ split (a generic decision constant: it applies in every situation, reads no mood, and names nothing), β = log|𝓜| (generic) and the 30-day retention (operator) are all allowed categories under A15, provided each is entered in INNATE.lock with its category. The switches are type guards, which Q29 exempts.

The m′ split is justified as regulation, but it does not regulate (finding 14). That is a failed mechanism, not a disguised rule.

Unnamed constants that must be named and bounded: γ_y (finding 1), λ (§2.6), the "similar content" threshold of the write rule, and P5's edge threshold.

### 18. Testability on Seamless, and sharper tests (serious for the plan as written)

**Data.** D118: 17 AUs, head pose and gaze at 10 Hz, laugh channels at 30 Hz, transcripts, no audio. Mostly one session per pair.

**G0 as written is confounded.**
- Within one conversation, "close positions" in an accumulating code means close in time (finding 5), and listener faces are autocorrelated, so the test passes trivially.
- In a collapsed or recency map (findings 6, 7), every pair is "close".
- **Required:**
  - a minimum time separation (> 60 s) between the two moments of a pair;
  - a count of revisit pairs with that separation per conversation, as a gate before anything else;
  - the effective number of distinct positions (participation ratio of κ);
  - baselines at equal memory:
    - (a) a key from a linear projection of the *summed* embeddings (no torus);
    - (b) elapsed time since the session started;
    - (c) turn counts;
    - (d) recency;
    - (e) the present words.

  If g^s does not beat (a) and (b), the torus adds nothing.

**C1 and C2 as written are listener-face prediction scores**, i.e. REACT-style surface accuracy. Q15 allows them as a component's fit falsifier (as F15 and F23 are for the core's readers), never as the criterion.
- With the listener's own face as the "body", R is literally a map from the speaker's face to the listener's face. It will mostly learn listener mimicry, so C2 "succeeding" would certify a copy route, not reading through one's own body.
- C2 must test the *interaction*: does R beat the best additive combination of a position-only key and a face-only key? A plain "R beats face-only" can win on position alone.
- Within single sessions, "person-specific" cannot be told apart from "conversation-specific", because the surrogate memory also differs in topic. Use same-speaker, different-listener pairs, if Seamless reuses people, to get a speaker-specific test. Otherwise state that C1 across sessions is untested.

**A sharper internal-state test** (brief: steering, lesions, coupling beyond surrogates).
- Put the engine in the listener's seat.
- Feed it the recorded speaker's words, turn events and face, and record the engine's own b, y, J and draft choices. Its body exists, so no proxy is needed.
- **Prediction 1 (C1, anticipation).** At revisits (by finding 5's corrected definition), the engine's b changes *before* the speaker's face onset that followed the earlier visit. The change persists in a shadow with his face at baseline, which shows it comes from position, not from his face. It disappears with the memory lesioned, and shrinks with a surrogate memory or a cumulative-content key at equal size.
- **Prediction 2 (coupling beyond surrogates, on T only).** The engine's anticipatory b correlates with the speaker's *later words* (through the population reader) better than for surrogate pairs. This tests state against the partner's own later report, not against anyone's face.
- **Prediction 3 (copy audit).** The factual − shadow difference of the engine's face, computed against the speaker's face at the time of the *earlier* visit (lags of minutes), stays under c_k. This is the delayed-copy check that the 300-s ledger cannot do (finding 1).

Seal all three before the run.

## Argument checks P1–P7

| Property | Verdict | Why |
|---|---|---|
| **P1** route generalisation | **holds for g^s alone; wrong for the key as specified; vacuous for the abelian default** | Φ(γ) = exp(Ω(Σa)) is right, since plane-diagonal Ω_j commute. But κ = LN(W_g g) includes g^d, which depends on the route, and a 0.01 cosine gap is decisive at β = log|𝓜| (finding 6). For the abelian code a "route" is a reordering of the same events, so P1 means order-blindness, and position is cumulative content plus counts (finding 5). LN itself is harmless: same g, same κ. Landmark correction breaks the torus (finding 7) |
| **P2** one-shot binding | **gap, hiding failures** | Single-step writes are true. "Places" have no finite set in a continuous, drifting 24-torus, so the cost is per moment (finding 5). The running mean makes later visits cost 1/n (finding 13). The pass-13 gap is smile return, which the memory reaches only through b → 𝒟_p/V_own → g, the route pass 14 rejected (finding 2). "r never sets a gain" is false through the body |
| **P3** context-split reading | **holds formally; gap in practice** | A sum of logits reweights the entries by position. But at the stated scales one term swamps the other, so R is either position-only or a mirror (finding 12). Early on, with few entries per place, R is the context-free mirror |
| **P4** anchored by shared events | **wrong in the target regime** | Positions are not T-only (finding 3). Entries are contingent pairs (ũ, b). When he mirrors the agent (S5), R is identified by being imitated (finding 8). The two people's positions differ, since own-act and his-act fields are different features of a_k |
| **P5** emotion as structure | **gap** | Thresholded connected components percolate or fragment (finding 15). No span-selection mechanism by category exists. Valence and arousal as projections of r(b) are fine (Principle 2) |
| **P6** time scales from structure | **holds in form; gap** | Distinct parts carry distinct time scales. But the "relationship" scale acts only where cumulative content since session start matches, i.e. near openings, or by content similarity (finding 5). The "temperament" scale is the approval-open refit (finding 10) |
| **P7** Claude's influence | **bound holds; regulation claim wrong** | log₂ C(|𝓜|, m) + log₂ N is a valid upper bound (≈ 50 bits for m = 3 of 2×10⁵). The real content is less, and carries little body state (finding 16). The "half from the predicted next place" rule is circular and barely differs from the current place (finding 14). "Varies continuously with g" is false under argmax retrieval (finding 12) |

## What would make the candidate pass (not a redesign)

1. Store and retrieve only partner-free expressive content (the shadow's y, the T part of b). Then r(y) and r(b) are T displays and drivers, the two stores coincide, and rule 10 holds.
2. Rule 11″: no 𝓜-derived quantity reaches g or g_o, including through the body (a separate anticipated-body variable).
3. Restrict a_k to his words and turn events, plus T-display onsets; declare any own-word field as an Ω → T port with a bound.
4. Write rule on the key and T content only; a span list per entry.
5. Freeze the event projection, or refit it without ũ.
6. 𝒟_p at the current state only; no contact or q̂ relief in the map's draft score.
7. Phase-space landmark correction, a per-term retrieval temperature, temporal non-maximum suppression of spans.
8. Retrieval of where moments led (τ + Δ) in place of the circular predicted-next spans.
9. G0 against a cumulative-content key and an elapsed-time key, with revisit counts as a pre-gate, and the internal-state tests of finding 18.

With 1–6, the Q18 table has no whole-face quantity left on the memory path: what remains are per-channel gains on T displays under the own-display mask. Whether the abelian code then carries anything beyond cumulative-content retrieval is G0's question, and the analysis above predicts that it does not unless the learned projection produces cancelling events.
