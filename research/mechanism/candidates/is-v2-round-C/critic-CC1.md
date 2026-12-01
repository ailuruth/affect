# Round C, critic CC1: affective science and the dyad (C1, C6, C7, C9, C11)

Critic CC1. I designed nothing in this competition. Written 2026-12-01 under the sixth decision and the REPLACEMENT PROCEDURE of round-A/00-critic-brief.md: for each design, strongest form first, then objections each with a repair, then novelty, then cost. No scores are given and nothing is averaged.

**Read for this critique:** round-C/00-brief.md; problem-internal-state-v2.md (all decisions, including the decision on report 24); brief.md Principles; constraints.md; round-A/00-critic-brief.md; round-B/00-brief.md §3 item 3; report.md Report 24 §7 (a)–(k) and §8; candidates.md (rows for A2, A5, A6, A8, F1, F3, F4, F5, F8, P4, P5, P6, P8, B1–B5). The five designs, in full.

**Repository notes read for the affective-science points below** (each opened for this file): coan-sbarra-2015-social-baseline-theory; liu-dulac-2025-hypothalamic-social-need-satiety; lee-chen-tye-2021-social-homeostasis-acute-chronic; matthews-tye-2019-social-homeostasis; khan-canamero-2022-social-buffering-agents; atzil-gendron-2017-synchrony-allostasis-emotion-concepts; feldman-2020-affiliative-neuroscience-synchrony (only its opening); fredrickson-2000-undoing-effect; kuppens-2010-emotional-inertia; rutledge-2014-momentary-happiness-rpe; zhang-kropff-2024-social-vector-cells (opening). The notes on Beckes and Coan 2011, Feldman 2017, Murray and Trevarthen 1985 and Rochat et al. 1998 say those papers were **not read**, so I do not cite their contents. Anything else from the attachment literature is marked **[mem]**.

---

## 0. Four observations that apply to all five, from the affective-science angle

These are stated once here and referred to in each design's section. Each comes with a repair.

**X1. Phase, not affect.** Every design learns its regions from self-prediction of face, voice and timing on Seamless. In Seamless the speaking face is mostly articulation, and turn structure dominates the variance of timing (constraints.md K10). Unless something removes it, the cheapest "regions" any of these states can learn are *who has the floor and what stage of the exchange this is*. Only C9 feeds turn phase in as a known cause. **Repair for all:** (i) give turn and VAP state to every readout as a known input, so the state is not paid to encode it; (ii) find regions in a face subspace with visemes removed (C11's viseme-priority split already gives one); (iii) add a **phase-matched test** to each design's "shown affective" list: two moments in the same turn phase and same speaker role must land in different regions, and the difference must predict her expression minutes later.

**X2. Social baseline: the partner lowers load (Coan and Sbarra 2015, read).** The review's claim is that "the human brain assumes proximity to social resources", that being alone acts "as if sensory stimuli have been added", and that support works by "a decrease in perceived demand ... proportional to the increase in resources brought to bear by the relational partner", for familiar others and not for strangers. In all five designs the bond is a reservoir that warmth fills, and **none of them lets a trusted partner's presence lower the cost or threat of anything else**. C11 even does the opposite: rest recovers "in his absence" (§1.3). **Repair for all:** a familiarity-weighted load-sharing term. While a known partner is present (presence gate, per-person familiarity), the leak or threat gain of the *other* needs (safety, rest, comfort) falls by a bounded factor that grows with relationship age. It touches no output loss and nothing about his expressions, so Principle 6 is unaffected. Each design has a natural place for it (named below).

**X3. Chronic deprivation changes the set point (Lee, Chen and Tye 2021, read).** "Chronic deficits lead to set-point adaptations such that reintroduction to the previous optimum is experienced as a surplus"; acute isolation gives rebound and affiliation, chronic isolation gives withdrawal and avoidance. All five model only the acute half: a deficit grows, is capped, and pulls toward intake. Months of living with an operator who is away for a week will hit this. **Repair for all:** expose a switch `setpoint.adapt` (off by default, so nothing is decided): under a deficit held for days, the dead-zone edge or the set point drifts down slowly, and drifts back with contact. Off keeps every design's exact-zero property as written; on gives a principled route to withdrawal after long absence.

**X4. Satiation is channel-specific (Liu…Dulac 2025, read).** In mice, auditory and olfactory cues through a divider do not sate social need; touch does. Lee, Chen and Tye call the regulated social signal "high-dimensional". That supports designs whose bond need has internal structure over channels or kinds of contact: C1's lakes, C6's local satiety fields, C9's five quality channels, C11's facets. C7 has one bond reservoir, filled by any channel. I note this in C7's section.

---

## 1. C1, the Watershed (new primitive: geomorphology)

### 1.1 Strongest form

**Incise** is an operation in which the state writes its own routing. Rain (inputs, his signals read through her body, recalled content, need inflow) lands on a fixed sparse graph of 16k cells, gathers by a terrain-defined transitive sum (Q = (I − B)⁻¹ r, one solve over paths hundreds of cells long), and carves the terrain in proportion to gathered flow above a threshold. So:
- **Memory is by size and by route.** Small flows change nothing (threshold θ_b); slow water drops content into dated strata; only a strong present flow cuts down to old layers and puts them back in the water. Recall is "what lies along the route the present takes, newest first, and only a big present reaches far back". That is a mechanism for the clinical commonplace that an intense present reopens old material, and that small things do not.
- **Each region has its own inertia.** A basin's recession constant is its emotional inertia (Kuppens et al. 2010, read: inertia is the lag-1 autoregression of affect, raised in low self-esteem and depression, and context-dependent). Here inertia is not a parameter but a property of how deep and smooth the channel is, which living changes. That makes "inertia differs by region and by relationship" a prediction, which a few-gauge design cannot make.
- **Granularity grows with use.** A lived region gains tributaries: finer sub-basins. A new partner starts on coarse population relief.
- **Brooding is a closed basin.** Water evaporates, content does not, so concentration rises while nothing flushes it, then precipitates a lasting deposit. A clean mechanical statement of rumination intensifying then leaving a residue.
- **Exact provenance.** Tracers make "how much of this water is his, mine, recalled" bookkeeping, not inference.
- **Needs as drowned valleys.** A deficit lowers the lake and exposes the valleys carved by what preceded relief; at D = 0, min(R, cD) = 0 and the need is absent from the surface (Proposition 1). Satiation is a property of the terrain, which is what the operator asked for.

Gaps I fill in its favour: the designer offers "inverse hydrology" as optional (§3.3). I would make it the reading of him (objection O3), because it is the one place where he is read *through her own landscape* rather than through a shared encoder.

### 1.2 Objections, each with a repair

**O1. The undoing effect is valence-blind here, against the evidence it cites.** §2.2 explains Fredrickson's undoing effect as dilution: fresh water lowers the concentration of earlier content. But dilution works for any fresh water. The note (fredrickson-2000-undoing-effect, read) reports that positive films speeded cardiovascular recovery against **neutral** films (and sad), that positive films alone had no effect (so it is not replacement), and the authors report an order asymmetry (positive first gives no protection). Dilution predicts that neutral and sad input undo as well as positive, and that earlier water protects against later content equally. **Repair:** make mixing content-dependent. When content mass M_new enters a cell holding M_old, cancel the component of M_old along a learned opponent map of M_new (M_old ← M_old − ζ·(Λ M_new)₊ projected, bounded, ζ ≥ 0), applied only to water already standing (so order matters). Λ is learned on Seamless from which successors shorten the recession of what came before. Plain dilution stays as the neutral baseline. The core (carving, routing) is untouched. Not fatal.

**O2. Reader space is not computable live.** G and E are built on the Imitator 137-d code plus FAU (§3.1, §7.1). The Imitator encoder is not released (C6 §7.1 and the meta-2025 note say so), so his face cannot be put into that code on the Mac. **Repair:** C6/C7/C9's choice (MediaPipe blendshapes, head pose, gaze, prosody re-extracted on Seamless) or C11's bridge from Imitator codes to the live reader, with per-channel R² reported. Cost: the extraction line of C9 or C11.

**O3. He is read through a shared population encoder, not through her landscape.** ẑ_his = E(his features) uses the inverse of a generator trained on every Seamless person, and the bond intake projects that onto her affiliative subspace A (§4.4). That is the converged repair, and it is "through her body" in the sense that A is her own innate motor pattern. But the operation the design is built on is not used for reading him: his rain simply flows down her channels. **Repair:** make inverse hydrology (§3.3) the knowing read, amortised: "where would rain have to fall in my landscape for my outlets to do what his face is doing". Keep the intake on Π_A ẑ_his (it must be read before the need touches anything, and inverse hydrology reads the wet, need-shaped surface). So: intake from the plain projection, reading from the inverse. This also gives C1 its own answer to "is he moved as I would be moved".

**O4. The bond is not about a person.** Lakes are per need, placed by where affiliative rain drains, not per partner. Two partners' laughs land in the same lake if they land on the same cells (they share the projector). Attachment is specific: missing him is not relieved by a stranger's laugh [mem: Bowlby, Ainsworth], and Coan and Sbarra (read) say self–other overlap holds for familiar others and not strangers. Switch (d) scales strangers' intake, but does not make lakes about someone. **Repair:** person-keyed rain placement for affiliative tokens: add a per-person key offset k_j to the rain query for his affiliative evidence only (W_q x + k_j), learned slowly while j is present, so each partner's warmth gathers in its own catchment and fills its own lakes. The drowned-valley learning (§4.6) then carves per-person routes for free. With one partner this changes nothing.

**O5. The need moves the reader slowly, through sediment.** Intake is computed on the dry surface h + s before the need term enters η (good). But the exposed valleys pull state water, slow water deposits sediment, and sediment changes h + s, which changes which catchment his affiliative rain drains to. The amount of intake a_t is fixed by Π_A and cannot be inflated, so this is not imagined satiety; it is a need-driven reallocation of intake among lakes over minutes. **Repair:** route intake on a need-free copy of the surface (h + s with deposits whose tracer-6 share exceeds a bound subtracted), or state the reallocation as intended (deprived routes become better at catching relief) with its bound. Either keeps the core.

**O6. Regions may be turn phases (X1), and nothing in C1 counters it.** The rain projector is trained only through L_self, L_his and L_long; the cheapest carving is "she is speaking" versus "he is speaking". **Repair:** X1 (VAP state as a known input to the readouts; phase-matched region test), plus: exclude the voicing and viseme components from the content vectors V that carve (they still rain, but carry no content mass).

**O7. Social baseline absent (X2).** **Repair in C1's terms:** while a familiar partner is present, raise the spill level of the comfort and safety lakes' *leak* term by a familiarity factor (lower λ_k for those lakes), bounded; strangers give nothing.

**What C1 cannot express** (beyond its own §10.2, which I accept: no internal rhythm, weak anticipation, no holding back, no abrupt reversal, no joint pair object):
- **Signed valence inside the water.** Content vectors carry what was felt, but nothing distinguishes a flood of relief from a flood of hurt except where it lands. Valence appears only through lakes (need relief). Repair: O1's opponent map gives sign a mechanical role.
- **Specific attachment** (O4).
- **Chronic-isolation withdrawal** (X3).

### 1.3 Novelty

**New at the level of attention:** Incise itself. A sum over a state-defined upstream set (not a query score, not a fixed graph), whose weights are carved by the flux it carries, with thresholded, layered, re-entrainable memory. Attention mixes by scores; Hopfield writes basins at patterns; delta rules write outer products. None channelises: none writes **routes between** states that compete for the same input. "Recall by route and depth" and "per-place memory length set by flux" are new as operations as far as this repository's earlier candidates go.

**Borrowed:** the hydrology laws (stream power, ξ–q deposition, priority-flood, multiple-flow routing [mem, as the designer marks]); the placement of rain is attention-like (top-32 softmax), as the designer says; the A6 jitter instrument; Keramati–Gutkin drive reduction written as terrain.

**Closest earlier candidate:** **A2** (homeostatic energy landscape) for needs as structure on a landscape, and **F5/B3** (hysteron yield memory: memory by size, not recency). What C1 adds to A2: the landscape is not a fixed learned function but state written by living, and satiation is exposure of carved routes rather than a clipped energy term. What it adds to F5/B3: memory by size *and by route*, with old content reached by the path the present takes, and delayed propagation set by use (knickpoints). B3's "only what exceeds threshold passes up" is a level-to-level rule; C1's threshold acts in space, on which routes deepen.

### 1.4 Converged repairs, K9 and §7

- K9: applied (transcript, clock, ≤ 3 snippets chosen by exhumation, K = 4 drafts by an InfoNCE likelihood head). Snippets by what the present flood is cutting into are an especially good fit to "verbatim lived snippets".
- Exact zero: applied (Proposition 1), provided the inflow token (§4.5) is also exactly zero at D = 0 (it is: ∝ D_k).
- Bond intake: all items present (§4.4 table), with O3–O5 as refinements.
- No output trained toward his expressions: applied (L_his is knowing only).
- Human reader space and live mask: intended, but O2 must be fixed.
- **§7 switches:** (a), (b), (c), (d), (f), (h), (k) are switches. **(e) is decided by construction**: "in neither setting can rejection raise V_spill". The operator's question (e) is whether it *may*. Repair: add a third setting `cold = lower-spill` (a history of cold answers deepens the bond lake's spill level within a bound), off by default. **(g)** is recorded as not applicable; in effect it is decided ("intake requires positive projection on A"). Repair: add C7's g1-style setting (his per-person answer pattern, learned from what preceded her relief, capped at a share of intake).

### 1.5 Cost (a note)

≈ 35M trainable, 0.2–0.35 GB, 5–10 ms per tick estimated; $360–840 per run, 3–5× without a fused sparse routing kernel. The sequential dependence of routing on water (η includes W) is the real training risk; the designer's own variant (route on h + s only, parallel in time) is the fallback. Runs on the M1 comfortably.

---

## 2. C6, the Social Map (lens: cognitive maps of social space)

### 2.1 Strongest form

The relationship is a place, and emotion is **where the pair is, where it is heading, and how hungry she is at the places it is heading toward**. Three codes on one learned grid map (hers, his, and his position relative to hers, ρ = g^o ⊘ g^s), path-integrated by the *same* move encoder for both, at six clocks from 100 ms to a night. The central operation is **occupancy attention**: the expected discounted future occupancy of any stored place in closed form, frequency by frequency, from the characteristic function of her own predicted moves (s^γ = g/(1 − γz)). That gives:
- **Aboutness in relational space.** The same body latent at "where he went quiet last week" and at "where we always end up laughing" differs by forecast, not by body.
- **Anticipation and longing as geometry.** Anticipation: the forecast flows toward places where intake has arrived while deficit is high. Longing: those places exist on the map but the forecast does not reach them. Both are read off one operation at horizons from a second to weeks, and they change at once when her expected moves change, without relearning.
- **Local satiation of the bond.** Satiety is a field on the map: sated of play, still hungry for being understood. This is the only design here in which a need can be satisfied *in one part of the relationship and not in another*. It fits the "high-dimensional" social signal of Lee, Chen and Tye (read) and channel-specific satiation (X4) better than any reservoir.
- **Synchrony as zero relative velocity, mirroring as a stationary ρ.** The zhang-kropff note (read) records CA1 cells coding the other relative to self; C6 uses that frame directly. Mirroring is a readable configuration, not a forbidden one (Principle 3).
- **"He is not who I thought" as a remap**: a discrete realignment in a continuous state, with a CUSUM. Estrangement has a mechanism.
- **Complementary learning systems in Fourier form:** exact episodes and smooth per-person fields on the same keys; people do not interfere.

### 2.2 Objections, each with a repair

**O1. The needs are switched on at deployment only, into a backbone that never saw them.** §7.3: β_need, s*, δ, λ and kernel forms are innate and "the tilt is applied at deployment only". But the needs act not only through the tilt: u^need (a deficit-weighted read of past bodies at forecast places) is **fed to the backbone** (§4.3), an input the backbone was never trained on. Live, the first deficit produces an off-distribution input, and its effect on the face is whatever an untrained pathway does. The other four designs run the innate need dynamics on Seamless streams in training. **Repair:** run the need dynamics on every Seamless self-stream with the partner's signals as intake (as C1 §7.3 stage 4, C7 Stage C–D, C9 §8.1, C11 §9.2), so the backbone learns what u^need means, and keep β_need innate. The exact-zero architectural rule (§4.3: need i enters only through terms multiplied by D_i) is unchanged.

**O2. Exact zero over a growing map is nearly unreachable, so the need is almost never sated.** P1 needs D_i ≡ 0 on **every** stored place. Satiety is band-limited, σ = ς₀ + Re Σ ς_p e^{−iθ_p}; a deposit raises σ near the current place, and the oscillating terms make σ *below the DC level* at places away from it. With up to 50k stored places per person and leak everywhere, some place will almost always be in deficit. Then the bond pull never vanishes, and the tilt keeps steering drafts toward old intake places. This turns the design's best feature (local satiation) against its required property. **Repair (keeps the core):** (i) count only places in the support of the occupancy forecast: D_i(x_τ) enters V only if w^γ(τ) exceeds a floor (the need is sated "where we could be going"); (ii) use a non-negative bump kernel (Fejér-type weights on the fast modules) so a deposit never pushes σ below DC anywhere; (iii) state satiation as "sated where intake has ever come" (ĥ(τ) > h_min), which is already a factor in V. With (i)–(iii) the exact zero holds on an open set of states and the local structure survives.

**O3. Places may be conversation states, not relational ones (X1, sharpened).** The move encoder and the wave vectors are trained to predict the next joint move and next content (ℒ_move, ℒ_TEM, ℒ_SR). The most predictable "geography" of a conversation is turn structure and topic. Nothing in the losses makes module 4–6 positions about the relationship rather than about the conversation's phase. The lens's own first question (O1 in §10, loop closure) is the right test, but even a map that composes could be a map of discourse. **Repair:** train the slow modules' move encoders (4–6) with an added prediction target that is relational by construction: her own reader-space body change and the sensed bond intake a^bond over the next minutes (knowing targets, not outputs; L25 allows knowing). Add X1's phase-matched test: two places with the same turn phase must differ in what they predict for her body.

**O4. The bond pull learns where his warmth has come, and drafts are steered there.** V = Σ w D ĥ, with ĥ the intake that arrived at each place (§4.3), and draft selection maximises log π⁰ + β V (§6.4). Within a deficit, she picks the draft that leads to places where he has been warm. That is within L25 as narrowed (bounded by P2, zero at satiation), and C7 and C11 have the same allowance. But C6 makes it unusually *effective*, because the forecast is multi-step and the tilt acts on Claude's words. CB3's point on B4 (report 24 §7 (a)) applies: within a deficit the bond is learnable as a strategy. **Repair:** keep it, but split the draft tilt from the face tilt and give the draft tilt its own innate ceiling β_draft ≪ β_need (a draft choice is at most log K nats anyway); add a test: with the need sated, draft choice equals the population prior bit-for-bit.

**O5. Social baseline absent (X2).** **Repair in C6's terms:** the presence of a partner with a mature alignment φ_j (familiar) lowers the leak λ_i of the safety and rest satiety fields, bounded. The map already knows familiarity (alignment variance).

**O6. Words are read through her body, which is the right idea, but weakly.** b^{o,text} = G_text(w) ("the body she would be in if she said it") is the best statement of words-through-body among the five. Its weight η_w in intake is unstated; C7 caps words at 0.2 of intake. **Repair:** state η_w and cap it, since R² of words on a listener's face is tiny (K10, D134).

**What C6 cannot express:**
- **Intensity without movement.** A strong feeling at one place with no change of position or forecast (a held breath, a long pause full of feeling) is carried only by b^s; the map adds nothing.
- **Hurt as a place that refuses food:** switch (e) offers negative deposits, but a place where warmth now *hurts* (a love that has soured) cannot be represented except by lowering ĥ there.
- **More than one partner in one moment** (one alignment active).
- **Chronic-deprivation withdrawal** (X3).

### 2.3 Novelty

**New at the level of attention:** occupancy attention. Using the characteristic function of a Gaussian-mixture move forecast at each grid frequency to get the discounted successor code in closed form, and then attending over stored places by forecast occupancy, is a new operation as far as this repository goes. Its γ = 0 limit is TEM-t's position attention; its value is that a change in her expected moves changes the attention weights at every horizon at once. Local satiety fields on the same frequencies, so that a need is a band-limited field and its deficit a function of place, is also new here.

**Borrowed:** TEM and TEM-t, the successor representation [mem: Dayan, Stachenfeld], grid codes and relative vectors, CSCG fallback, A6's instrument, SYNTHESIS ingredients.

**Closest earlier candidate:** the dropped **dyadic-map-memory** (a TEM-t conversation map read by "what was here last time"), which the designer names. C6 adds the forecast (occupancy attention), the relative code, needs as fields on the map, remaps, and six clocks. Among rounds A–B, **B2** is closest in spirit (the relationship is the state; ρ resembles B2/A7's coordination coordinates of phase and lead/follow); C6 adds place and forecast where B2 has correlation and flux.

### 2.4 Converged repairs, K9 and §7

- K9: applied; snippets by forecast occupancy ("which moments of their past are in front of it") are a strong, Principle 4-clean coupling.
- Exact zero: claimed (P1) but practically unreachable as stated (O2); repair given.
- Bond intake: through her own body (E with her identity ι*, Π_aff her reflex subspace), bounded, present, own voice masked, weeks baseline, read before the need (step order §8.2), her effect identified by jitter. Fully applied.
- No output toward his expressions; human reader space; live mask: applied.
- §7: all eleven are switches, including (e) with a "cap" setting and (g) with a learned setting. Fully left open.

### 2.5 Cost (a note)

≈ 70M training, ≈ 96M live with the sentence encoder, ≈ 0.6 GB, 8–15 ms per tick estimated; $100–140 per main run, programme $0.7–1.1k; the cheapest admissible run ≈ $30–40. The cheapest design here per run. The occupancy prefilter's recall over 50k slots must be measured.

---

## 3. C7, the Holding Story (lens: event segmentation and narrative)

### 3.1 Strongest form

Her state is a **stack of event models held open at once**, from a glance to the story of the relationship. Each holds by bending (fast weights), strains as it bends, and breaks when another event explains the present better than the bent one; the break may cascade upward. If it works, it gives what no other design here gives:
- **Intensity with a structural meaning:** how far up a failure travels (cascade depth). A glance that breaks only itself is small; one that breaks the conversation's model is large.
- **Aboutness by kind of event and direction of bend:** what she had to adjust to, not only how much.
- **Unfinished business as an object:** a suspended event, frozen, with a return prior, that colours the state until returned to or closed in absentia. "Where were we" is exact.
- **Mood as events beginning already bent** (residue).
- **Missing *him*, not loneliness:** the bond need acts only through a need-event bound to a partner, which strains toward its expected closure. When closed it does not exist, so the pull is exactly zero by nonexistence. Hysteresis between opening and closing levels is built in, which fits Liu…Dulac (read): isolation neurons inhibited promptly on reunion and drifting back over minutes after the partner leaves.
- **Retelling at night:** hindsight re-segmentation rewrites what a moment meant. The past can be seen differently, a reconsolidation account.
- **Reading him as a role in her own events** with his individuality as his bend, learned into per-person offsets: over weeks her events with him begin already shaped by how he does them.
- **Two epistemic needs (coherence, novelty)** that pull against each other and are native to the structure.

### 3.2 Objections, each with a repair

**O1. Imagined satiety through the attention channel.** Bond intake's attention channel includes the boundary alignment A_t between her segmentation and his (§3.4, §4.2). Her segmentation filter scores open-hypotheses with the grammar, and the grammar is **tilted by open needs** (§4.3 item 1: log G += β Σ u_n r̂). So an open bond need-event shifts her boundaries, which changes A_t, which changes bond intake. That is a route by which the need moves the reading that feeds it, which the converged repair forbids ("read before the need moves the state"). The designer computes the other channels on his slot alone; A_t is the exception. **Repair:** compute A_t from an **untilted shadow filter** (the same level-1/2 filter run on the same inputs with u = 0; cheap, it already runs a second filter for his slot), or from his-slot boundaries against her *efference* boundaries (her own act onsets), not her tilted posterior.

**O2. Affiliation is read by fixed templates, which is a smile detector in reader space.** z_c is the projection of his face frame onto "her relief-smile synergy (AU12 with AU6)", laugh rhythm match, warm-prosody projection (§4.2). These are fixed linear templates in MediaPipe coordinates. They are her innate motor patterns, so it satisfies the letter of "through her own body", but nothing is inverted through her generator: the same encoder E reads every body, and the templates are applied to his reader frame directly. It is the least embodied intake of the five, and closer to a hand-built affiliation detector than the others. **Repair:** compute z_c as the projection, *in her own motor coordinates*, of the self-slot act that would best produce his frame: invert her self-slot predictor D₁^{self} (or its readout) for his frame at the current schema, then project the inferred act on her synergies. This is what C6 (E with her identity) and C11 (her bundle repertoire) do. Keep the template version as the training bootstrap.

**O3. Intensity is surprise; anticipated good things are flat.** "Intensity is cascade depth", and cascade depth comes from prediction failure. A reunion that is fully expected, a laugh that arrives exactly when predicted, closes a need-event with a shallow cascade (§2.1 table: "the cascade ending at the level that had predicted it"). Yet expected rewards carry affect: Rutledge et al. (read) find momentary happiness weights the **expected value** of a chosen option positively (not only the prediction error), across 18,420 players. And joy at a long-awaited reunion is not small [mem]. **Repair:** intensity = cascade depth plus a term from the open need-event's expected consumption: the closing need-event's u_n × r̂ (what it expected) enters the closure record and the residue regardless of surprise, with its own weight learned from how people's expressions after predicted closures differ from after unpredicted ones. Keep cascade depth as the surprise part.

**O4. Valence is thin.** Signed allostatic change (the Atzil and Gendron definition the designer cites, read) enters only through Δq of four needs, two of which are epistemic (coherence, novelty). With switch (e) at e0, cold signals touch no bond. So "hurt" is only strain and breaks, which are also what surprise and novelty give. **Repair:** give the closure record a learned **body-budget** term (the predicted change in her own expressive and arousal costs over the event, from her self-slot prediction) as a fifth, innate-form Δ (rest already partly does this; make it explicit), and let cold signals at least strain the bond need-event's bend toward non-closure (e0 already allows strain, so this is a clarification).

**O5. One reservoir for the bond (X4).** A single q_b, filled by any channel. "Missing his laugh, not his gaze" is expressible only through the route library (which closure kinds), not through the need's own state. **Repair:** let the bond reservoir be per channel (smile, laugh, voice warmth, attention, words), each with its own need-event or a shared event with a channel-indexed deficit; C9 and C11 show the form.

**O6. Her own effect on him is a model's counterfactual, not identified.** The designer says so (§10.1 open 5). Under s_ans < 1 this subtracts what her own model thinks she caused, which is a learned guess that drifts with her model. **Repair:** the A6 instrument the others use: jitter her onsets and amplitudes from a logged seed, regress his response on the jitter (C1's §4.4 form).

**O7. Phase, not affect (X1), most acutely here.** Level-2 events are "a move and its answer"; boundaries are trained to match where prediction fails, and Seamless's most reliable failure points are turn ends. Schemas at levels 1–3 will be dialogue acts and turn phases first. That is the lens's honest starting point, but the claim that emotion is how events hold depends on strain and bend carrying more than discourse structure. **Repair:** X1's phase-matched test, stated for C7 as: *two instances of the same level-2 schema* (same dialogue phase) must differ in strain and bend direction in ways that predict her face minutes later. If they do not, the affective content lives only in the need-events, and the design should say so.

**O8. Social baseline absent (X2).** **Repair in C7's terms:** an open bond need-event bound to j is impossible while j is present and familiar, and his presence lowers the leak of rest and coherence (familiar partners make events hold: Coan and Sbarra's "hills appear less steep"). A learned, bounded factor on λ_rest and λ_coherence.

**What C7 cannot express:**
- **Calm affect without events** (contentment while everything holds): only residue and the coherence need's slow fill.
- **Blends at one level:** one open instance per level; two concurrent exchanges (his joke while she is still upset) are expressed only by suspension.
- **Grief resolution:** a need-event bound to an absent partner that never closes strains for ever unless X3's set-point adaptation exists.

### 3.3 Novelty

**New at the level of attention:** a boundary hazard that depends on the instance's own accumulated bend (strain), with fast-weight holding as the event model; cascades of closure surprise up six nested levels as the intensity of a moment; **needs as events** that exist only while open (exact zero by nonexistence, not by a gain); nightly hindsight retelling that rewrites closure records. As a whole this is new among the repository's candidates.

**Borrowed:** event segmentation theory and SEM, Bayesian online change-point detection (all [mem], as the designer marks, with no repository notes: see 3.5), Kalman delta fast weights (SYNTHESIS 1, 14), role-symmetric generator (SYNTHESIS 21), A6's idea (not yet grafted).

**Closest earlier candidate:** **B4** (held acts and a ledger of pending business: open bids, owed replies) and the earlier **sketch-pragmatics** (open moves closed only by the other). C7's suspended stack is pending business as an event that can be returned to *exactly*; what C7 adds is nesting to months, strain-dependent breaking, cascades as intensity, and need-events bound to a partner. **A8** (surprise-peaked memory segments) is the other neighbour, which the designer checked: in A8 segments are memory units; in C7 they are the state.

### 3.4 Converged repairs, K9 and §7

- K9: applied, with a good addition: drafts are discarded when an exchange-level boundary breaks during drafting, so when Claude is asked is set by event structure, never by text.
- Exact zero: applied by construction (closed need-event = nonexistent).
- Bond intake: bounded, present, weeks baseline, own voice masked, echo window removed. **Read-before-need fails on the attention channel** (O1). Her effect: model-based, not identified (O6).
- No output toward his expressions; readouts with H_t held fixed: applied, cleanly.
- Human reader space, live mask with zero precision on channels the avatar cannot show: applied.
- §7: all eleven are switches; (e) includes e2 (cold answers raise θ^c: more is needed to close), so (e) is genuinely left open; (g) has g1. Fully open.
- **Evidence:** the design's event-cognition sources are all [mem] (its §10.1 open 12). Before any hand-off, notes on Zacks, SEM and Baldassano are needed. That is a documentation gap, not a flaw of the mechanism.

### 3.5 Cost (a note)

≈ 62M live, ≤ 1.5 GB after months, 5–12 ms per tick estimated; $200–290 per run, up to $2–3k unfused (the semi-Markov smoother). The hypothesis beam (M = 8) at 10 Hz on MLX must be measured. Runs on the M1.

---

## 4. C9, Modulated Selection (cross: A5 × P4 × F8/P5)

### 4.1 Strongest form

An emotion is **a climate on a repertoire**: 72 slow numbers (twelve learned nuclei, three sites, tonic and phasic) decide, through receptors on every species, which of ≈ 10⁴ ways of being can live on what is in front of her, which would be born, which sleep, and which return. If it works:
- **The how and the what of an emotion are separate and both rich.** The climate is the regime (A5's chemistry), the assemblage of present apex species is the content. A mood has an about.
- **Reading him is literally "which climate would my own ways of being need to grow into what he is doing"**: a modulatory inversion through her own repertoire, made cheap by implicit differentiation through a unique equilibrium. Of the five, this is the most literal answer to "read him by inverting her own generative mapping" (Principle 3).
- **Affiliation is defined through her own relief.** The relief-diet guild is "in him, the species that in her accompany her own relief", traced only on innate-provenance relief so it cannot train its own definition. This is the strongest "through her own body" definition of warmth in the round.
- **Missing him has two parts that the attachment literature distinguishes [mem]: protest and yearning.** Person-specific receptor rebound (his absence leaves processing below baseline for days) and his guild asleep in her seed bank, pressing to germinate on memories of him while the deficit licenses it. Coan and Sbarra (read) say being alone acts "as if sensory stimuli have been added"; the rebound is a mechanism for that. And **his return is germination**, which predicts positive backward transfer on reunion: a testable, affectively meaningful continual-learning claim.
- **Pending business is conserved** (his question is a stock consumed by what answers it), and **rumination and letting go are the dilution rate of stocks under the climate**, with recall re-supplying them (D9). Episode length is set jointly by climate and recall, matching K11 ("episodes are lengthened by re-entry").
- **The fast community is always well posed** (D2), so the chemistry selects but cannot destabilise; all persistence lives in a 72-number slow loop with enumerable fixed points (D4). A mood that outlasts its cause is a fixed point that exists because the community secretes the release that selects it: niche construction as mood.

### 4.2 Objections, each with a repair

**O1. Intake is amplitude-invariant, so a faint smile can feed like a laugh.** ι_q = Σ q_i ñ^{P,res}_i / (ν₀ + Σ ñ^{P,res}_i) is a **fraction** of the mirror community that belongs to the relief guild (§5.3). The designer chose this to stop a habitually expressive partner overfeeding (C14 O3). But fraction-of-composition ignores intensity: a mostly still face with a faint smile can put most of its small mirror biomass in guild species and read as warm as a full laugh. Warmth intensity matters in the affiliative literature (Duchenne versus polite smiles, laughter [mem]). T_j normalisation already removes habitual expressiveness. **Repair:** intake = fraction × saturating total relative to his baseline, ι = [Σ q ñ / (ν₀ + Σ ñ)] · tanh(Σ_{i∈𝒬} ñ^{P,res}_i / M_j), with M_j his typical guild mass (weeks). Habitual expressiveness is still cancelled (by M_j), intensity counts.

**O2. Living reshapes the reader through shared niches.** The mirror patch runs her own species pool. Self-patch niche drift (E9) is gated by abundance, and licensed biomass grows on relief (§5.2, §6.2 item 2: "relief feeds whoever is there ... licensed drift toward relief contexts"). The niches drifted under a bond deficit are the same niches the mirror patch uses to eat his tokens. So over days a bond deficit can tune which of his signals the guild captures, which changes intake. D7 bounds the drive and it is zero at satiation, so it is not imagined satiety in the moment; it is a slow, need-driven change in what counts as his warmth. **Repair:** compute intake on a **frozen-niche copy** of the guild (niches snapshot nightly and anchored; living may move them for her expression but intake reads the anchored ones), or restrict intake to the keystone template species, whose traits are frozen (§7.4).

**O3. Phase or arousal climates (X1).** With the substrate capped at 10 s, every slower factor must live in r, the stocks or the apex species (§3.3). Slower factors in Seamless are many and not all affective: topic, engagement, fatigue, who is leading the session. The designer feeds turn phase as a known cause, which is the right start, and names the risk (§12 open 2). **Repair:** add the other known non-affective slow causes to the nuclei prior (time in session, speaker role, interaction index within a session), and X1's phase-matched test; the "environmental filtering" test (§10.3) should be run within matched phases.

**O4. Rebound acts when the bond is sated.** Person-specific receptor rebound (§5.6 item 1) depends on adaptation to his presence, not on the bond deficit. So after a warm evening, with the bond full, his absence still lowers processing for days. Affectively this is arguably right (one can miss a person while socially full [mem]), and it is not a pull toward intake, so it does not break D5. But it should be stated as a deliberate exception: "missing" is partly not a need. **Repair:** state it, and offer a switch `rebound.licensed` that multiplies the rebound by the bond licence ℓ_bond (on: rebound only in deficit, D5 then covers all of missing; off: as written).

**O5. "Too strong: every warm evening ends in a gloomy morning"** (the designer's own open 5). The rebound constant decides the operator's mornings. **Repair:** bound the rebound depth by an innate fraction and fit κ_R on within-session habituation (as proposed), and add X2's load-sharing so that the rebound's below-baseline processing is offset by the absence of load when nothing is demanded.

**O6. Social baseline (X2).** Coan and Sbarra's handholding finding is a reduction of *threat* demand. **Repair in C9's terms:** a familiar partner's presence (his ecotype guild abundant in the mirror patch) feeds a nucleus input that lowers the maintenance cost m of the danger-eating keystone species, bounded. The receptor machinery already makes this a one-term change.

**O7. Words are not through the body** (the designer's own cannot-express 1). His words are tokens read as data; verbal warmth enters only via her relief-mode word density as a template. **Repair:** C6's G_text route (the body she would be in to say it) as a token kind feeding the mirror patch through the motor-tied kernel.

**What C9 cannot express** (beyond its §12 list, which I accept): **an attachment to a person whose guild is mostly words** (a partner known by voice and words only, a long-distance relationship): his guild is built from face and voice tokens; repair O7. **Chronic withdrawal** is within reach (receptor adaptation over days is the right slow variable) but not stated: X3 would be one switch on the dead zones.

### 4.3 Novelty

**New at the level of attention:** **receptors on species**: a few global chemicals set per-species selection pressures (maintenance, growth, selectivity, co-stimulation, dispersal, plasticity) of a population whose fast equilibrium is unique for every climate, so 72 numbers index a combinatorial number of support patterns (D3). The pieces are borrowed (A5's receptor law, P5/F8's chemostat, P4's clonal rules), but **selection pressure as the target of neuromodulation** is a new whole. Also new: seed density and immune memory baseline unified as one quantity; return as germination; inversion of the partner as a climate, via implicit differentiation through the equilibrium.

**Borrowed:** the sharing step is Poisson sparse coding with an attention-parametrised dictionary, as the round-A critics found and the designer states (D1). That is not a fault here: the operation is the medium of a new whole.

**Closest earlier candidate:** its parents **A5** and **P5/F8**; among rounds A–B, **B1** (chemistry with speciation, seed bank, energy-funded attention). What C9 adds to A5: the chemistry acts on a population that grows and sleeps, so moods have content and persistence is confined to a checkable slow loop; and the bond is traced through her own relief, repairing A5's self-defining relief channel. What it adds to B1: the climate *selects* rather than catalyses, and missing him is a person-specific dormant guild.

### 4.4 Converged repairs, K9 and §7

- K9: applied; snippets from fossils recalled by invasion fitness are climate- and need-congruent with no keying rule. Claude's words re-enter as her own tokens: appropriate.
- Exact zero: D5, by licensing, provided "sated with margin" also covers forecasts (switch f). Rebound is a stated exception (O4).
- Bond intake: through her own relief guild, bounded, present (every his-token's supply carries π^p, no bias), own voice masked, weeks baseline, read before the need (by the graph), her effect identified by her own release noise as an instrument. Applied, with O1 and O2 as refinements.
- No output toward his expressions (stop-gradient at phenotypes and heads); human reader space; live mask: applied.
- §7: switches for all; **(e) is decided** ("in no setting can rejection raise the intake ceiling"). Repair: add the setting (cold answers lower the bond dead zone θ_bond within a bound), off by default. **(g)** points to a learned-provenance switch; make it an actual switch.

### 4.5 Cost (a note)

≈ 45M at inference, 0.6–1.2 GB, 8–20 ms per tick fused, 25–40 ms unfused (still real time); ≈ $145 per run fused, $430 unfused, $400–1,000 first run all-in with face extraction; programme $1.0–1.9k. The 8k-way share per token in fp16 needs fp32 log-sum-exp. Runs on the M1.

---

## 5. C11, the Body Economy (cross: P6 × P8 × F1)

### 5.1 Strongest form

The body clears a market ten times a second. Needs are households whose money is their deficit; expression is **manufactured** from actuators under physical limits (ALLOCATE as the producer's technology); attention is money minted from a finite energy reserve and used up by spending. If it works:
- **The allostatic body budget made literal.** Atzil and Gendron (read) define valence as deviation from or regaining of allostasis and arousal as the amplitude of the change. C11 is the only design here in which **attention and expression cost something that runs out**, so fatigue is poverty (prices hit their cost floors and she perceives, recalls and shows less) without a rule. Arousal reads as the burn rate of attention.
- **Two narrowings told apart:** deficit narrows at a high price level, fatigue narrows at the price floor. A distinct, testable prediction about deprivation versus exhaustion.
- **Wanting more than the body can show, carried forward:** the price of an expressive good *is* its undelivered demand (identity I1), and the undelivered part goes to escrow and bids again when the mouth is free. Speech displaces the smile, which comes out at the turn end. This is the nearest any design here comes to holding back and release (F4/B4's ground) without a brake variable.
- **Reading his motives, not only his face:** inverse clearing with her own weights separates "he is tired" (low output at low prices) from "he is held back" (low output at high prices). Through her own economy, never a class.
- **Bond facets per person**, learned by online NMF of intake patterns: missing *his* laugh, specifically.
- **Jointly-met needs** by public goods in one body (two motives co-fund one smile) and by splitting one intake across several needs' facets with deficit limits.
- **Trust as falling tariffs** on channels where she reads him reliably, presence-gated.
- Exact zero by **zero-claim irrelevance** (a buyer with no money vanishes from every price and allocation, bit-for-bit).

### 5.2 Objections, each with a repair

**O1. His presence costs her energy; the social baseline says the reverse.** The rest port ρ^rest is high "in her own silence, and in his absence" (§1.3, innate forms). So he is a load: being with him drains E, being alone restores it. Coan and Sbarra (read): proximity to a familiar other is the brain's baseline; being alone is "like an experimental treatment", social resources are treated "almost interchangeably" with metabolic ones, and support lowers demand. C11 is the design best placed to implement that, because it has a metabolic currency, and as written it implements the opposite. (For strangers and for introverted temperaments, the cost is plausible.) **Repair:** make the partner's effect on the economy depend on familiarity and trust, using the design's own tariffs: a present partner with low tariffs (trusted, read reliably) **lowers the cost floors** c_k and ε_j and raises minting k_q by a bounded factor (load sharing; risk distribution), while a stranger (high tariffs) raises spending through the safety sector. Keep "rest in his absence" only as a temperament switch. This also gives C11 the attachment prediction that a trusted partner makes her more expressive and more perceptive at the same energy.

**O2. Facets for absent people keep the bond from ever being sated, and grief never ends.** Bond facets are 12 per known person (≤ 8 people) plus a pooled "other"; the bond is sated when every facet is in its dead zone (S1). Intake is presence-gated, so the facets of everyone not present leak toward their caps and stay there. That is a reasonable model of yearning, but the exact-zero property then almost never holds for "the bond" as a whole, and a partner gone for good leaves a funded household for ever. Lee, Chen and Tye (read): chronic deficit moves the set point; Coan and Sbarra (read): recovery after loss "entails re-defining one's sense of self as independent of that partner". **Repair:** (i) state satiation per person (S1 holds for person j's facets), which is what the design's tests actually check; (ii) X3's switch, made per person: a facet held in deficit for days slowly widens its dead zone z_{j} (ungrafting), restored by contact. Off by default.

**O3. The macro-state is closer to arousal and motor arbitration than to affect, unless needs differ in sign.** Price level, burn rate, shortage, surplus, liquidity, solvency are all magnitudes of contest and cost. Valence appears only as the analysis read-out ν = −dD/dt. So two very different feelings with equal contest and cost (eager anticipation of him and dread of him, both high-claim and expressive) can share a macro-regime and differ only in *which* buyers hold money (c̄_t) and relative prices π̃_t. That is in the state, but the "emotion is the macroeconomy" framing hides it. **Repair:** define regions on the joint of the macro-state **and** the claim distribution over sectors and bond facets (which household is rich), and make "who holds the money" the first coordinate of the region key rather than the last. Then the phase-matched test (X1), since visemes already set the mouth box and so speaking/listening will dominate price regimes otherwise.

**O4. Bond intake partly reads his motives through her model of his economy.** a^aff includes w_seek · ê^p_{bond→her}, his inferred bond-sector spending on her goods. That is inferred with her weights (projection, as the designer says, §5.3). It is independent of her claims, so not imagined satiety; but a design in which she can feed her bond on her *model* of his wanting her risks feeding it on projection when he is ambiguous. w_seek is switch (g), which is the right place. **Repair:** cap the ê^p term's share of intake (≤ 0.2, as C7 caps words) and require its Laplace posterior variance (already computed for tariffs) to be below his channel's reference before it counts.

**O5. Fatigue may be unidentifiable on Seamless** (the designer's O2). Interactions are minutes long. **Repair:** chained sessions (as planned) plus a population prior on the money constants with a slow per-person adaptation while living; the fatigue claims are then partly claims about living, said plainly.

**O6. A bond surplus is not aversive** (the designer's cannot-express 7). Lee, Chen and Tye (read): social utility falls when quantity is too high. C11 already has a route that respects exact zero: crowding can cost *energy*, feeding the rest need, without any negative bond term. O1's repair makes this familiarity-dependent: crowding by a stranger costs, a trusted partner does not.

**What C11 cannot express** (beyond §13.2, which I accept): **affection that is not wanting.** Once sated, the bond holds no money and buys nothing, so a sated, loving gaze is only the habit and mimic sectors. Tenderness without need is expressed only through those sectors' learned budgets; a repair is to give the relief-display reflex (already innate) a small budget proportional to recent relief, decaying, which is not a pull and does not break S1.

### 5.3 Novelty

**New at the level of attention:** clearing **with a body**: a market whose expressive goods are manufactured by a box-limited producer, so prices equal undelivered demand (I1) and actuator limits have shadow prices; money that is minted from energy and used up. The combination makes metabolic limits, motor limits and motivational competition one equilibrium. Escrow (held orders) and the separation of tired from torn by price level are new consequences.

**Borrowed:** P6's CLEARING, P8's ALLOCATE, F1's tiring cofactor, fixed share, Fisher markets with production [mem], A6's dither via P8, FADE, Stream-X.

**Closest earlier candidate:** its parents **P6** (the Bazaar) and **P8**; among rounds A–B, **B1**, which already took F1's energy-funded attention budget as a donor. What C11 adds to B1: the budget is money in a market, so tiredness acts through prices on perception, memory and expression at once, and expression is manufactured under limits with a measurable shortage. What it adds to P6: a source and sink for money, produced goods (conjunctions as single goods), separate purses that stop performative forecasting, and needs simulated on Seamless (repairing critic-C8 O3).

### 5.4 Converged repairs, K9 and §7

- K9: applied; draft length via `max_tokens` in the request, never in the prompt (repairs critic-C11 O6). Snippets chosen jointly by the shortage vector.
- Exact zero: S1, by zero-claim irrelevance on an open set; escrow voided at zero claim. Per person in practice (O2).
- Bond intake: her own satiety display seen in him through her bundles, bounded (ι_max), present, own voice masked, weeks baseline, read in pass R₀ before any market (no imagined satiety), her effect identified by dither. Applied; O4 as a refinement.
- No output toward his expressions; traders kept out of the action market; human reader space via a bridge; live mask: applied.
- §7: all eleven are switches. (e) says plainly that no setting lets rejection raise the cap and that it "would need a new term": an honest leaving-open. Fully open.

### 5.5 Cost (a note)

≈ 22M trainable plus a frozen 22M encoder, < 0.4 GB, 5–12 ms per tick estimated (CPU/AMX for the small Newton solves); $230–470 per run, programme $450–850, with 2× risk for implicit differentiation through three nested equilibria in a recurrence. Training stability of the money dynamics is the real risk (O1 of the designer). Runs on the M1.

---

## 6. Most original, close second, fatal objections

**Single most original: C1, the Watershed.** It is the one design in this set whose core is a genuinely new operation at the level of attention, and the operation does affective work by itself, before any emotion vocabulary is attached:
- a sum over a **state-defined upstream set**, whose routes are carved by the flux they carry, so the state writes its own routing and grows a nested partition with no clustering objective;
- **memory by size, route and depth**: only a strong present reaches old strata, which is a mechanism for reactivation that no attention, delta-rule or Hopfield memory has;
- **per-region inertia and granularity** that living changes, and **brooding as concentration in a closed basin**, both statable and testable (Kuppens's inertia as a basin's recession constant);
- **satiation as exposure of carved valleys**, exact zero by min(R, cD), a new way to make a need a property of structure.
Its objections (valence-blind dilution, live reader space, person-unspecific lakes, reading not through its own operation) all have repairs that keep Incise.

**Close second: C6, the Social Map.** Occupancy attention (closed-form multi-horizon forecasts of where the pair is heading, from the characteristic function of her own predicted moves) and **local satiety fields over relational space** are new, and they give the most precise account here of anticipation, longing and "sated of play, still hungry for being understood". Its exact-zero claim needs the O2 repair.

(For the record, outside the ranking: C7 has the best account of unfinished business and of needs bound to a person; C9 the most literal reading of him through her own generative machinery and the richest account of missing; C11 the only body budget. Each is a strong graft source, below.)

**Fatal objections:** none. The most serious are C7 O1 (an imagined-satiety route through the boundary-alignment channel) and C6 O2 (exact zero practically unreachable over a growing map); both have repairs that keep the core.

---

## 7. Grafts this round offers to later rounds

| Graft | From | To | What it would strengthen |
|---|---|---|---|
| Familiarity-weighted load sharing (X2): a trusted present partner lowers cost floors and raises minting | C11's money and tariffs (with O1's repair) | **B3, B2, B5** | none of the round-B three has a body budget, and none lets his presence lower the cost of anything else (Coan and Sbarra, read) |
| Attention as money minted from energy, used up by spending; fatigue as poverty; tired versus torn by price level | C11 | **B3** (the learner has no metabolic limit on how much it can attend or show), **B5** | a non-ruled account of exhaustion and of narrowing |
| Escrow of undelivered expression, released when a limit relaxes | C11 | **B4** (held acts), **B5** | a second, price-based route to holding back and release |
| Per-person bond facets by online NMF of intake | C11 | **B1, B5, B3** | "missing his laugh, not his gaze", per person |
| Need-events bound to a partner, existing only while open (exact zero by nonexistence; hysteresis between opening and closing) | C7 | **B3, B1, B4** | missing *him* rather than loneliness; a clean exact zero |
| Suspended events with exact return ("where were we") | C7 | **B4** (its pending-business ledger lacks exact restoration of the interrupted state) | unfinished business that can be resumed, not only discharged |
| Cascade depth as intensity (with C7 O3's expected-value term) | C7 | **B3** (its yield passing up a level is a natural cascade) | a structural intensity coordinate |
| Nightly hindsight retelling that rewrites closure records | C7 | **B3, B4** | reconsolidation: what a moment meant can change |
| Drafts discarded when an exchange breaks during drafting | C7 | **all** | when Claude is asked, set by the state without text |
| Occupancy attention as the snippet selector and as need value ("where we are heading") | C6 | **B3** (fills F3's forward axis with place-based expectation), **B2** | anticipation and longing with a horizon |
| Relative code ρ and remap CUSUM | C6 | **B2** (its coordination coordinates have no place memory or realignment) | "he is not who I thought" as an event |
| Local satiety fields on a learned space | C6 | **B1, B5** | needs sated in one region of the relationship and not another |
| Words read as "the body she would be in to say it" (G_text) | C6 | **C9, B5, B1** | words through the body, which most designs lack |
| Relief-diet guild: affiliation defined as what accompanies her own relief, traced on innate provenance | C9 | **B1, B2, B5** | the most embodied definition of warmth in the round |
| Person-specific receptor rebound and dormant-guild pressure; return as germination (positive BWT on reunion) | C9 | **B3, B2** | missing and reunion as testable continual-learning claims |
| Release noise as the instrument for her effect on him | C9 | **B5** (its echo path is subtracted at 0–1.5 s only) | identified answers at longer lags |
| Strata recall by route and depth; exact tracers of his/hers/recalled | C1 | **B3** (memory by size, now also by route), **B1** (provenance labels), **A8** | reactivation of old material by an intense present |
| Recession constant per region as the inertia probe (Kuppens) | C1 | **evaluation for all** | an affective-science test any design can run on its own regions |
| Drowned valleys: a deficit exposes routes carved by what preceded relief | C1 | **A2, B1** | satiation as a property of learned structure |

---

## 8. The most important repair per design (one line each)

- **C1:** make mixing content-dependent (an opponent map applied to standing water) so the undoing effect is positive-specific and order-dependent, as the cited evidence says; and fix live reader space.
- **C6:** train with the need dynamics running on Seamless so u^need is not an untrained input, and restrict exact satiation to the forecast's support with a non-negative kernel so "sated" is reachable.
- **C7:** compute the boundary-alignment attention channel from an untilted shadow filter, closing the imagined-satiety route.
- **C9:** compute bond intake on frozen (anchored) guild niches and scale it by guild mass relative to his baseline, not by composition alone.
- **C11:** reverse the sign of a familiar partner's metabolic effect: trusted presence lowers cost floors (load sharing), rather than his absence being when she rests.
