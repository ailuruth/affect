# Critic CC3: C3, C5, C6 and C8 (IS-v2 round C). Angle: novelty and principles

Written 2026-12-01 by a critic who designed nothing in round C and reviewed nothing earlier in this competition.

**Read for this review:**
- round-C/00-brief.md;
- problem-internal-state-v2.md (all decisions, especially the sixth and the decision on report 24);
- brief.md (Principles);
- constraints.md (K1–K16 as annotated; L25, and "L25 as narrowed" as used in to-test/internal-state.md and the round-1/2 rules critiques);
- round-A/00-critic-brief.md (REPLACEMENT PROCEDURE);
- round-B/00-brief.md §3 item 3;
- candidates.md (rounds A and B);
- report.md report 24 §7 (a)–(k).

**Reviewed in full:** C3-braid-dyad.md, C5-fault-mechanics.md, C6-social-map.md, C8-coupled-fix.md.

**For C8's parentage:**
- A7, as described in critic-C10.md and critic-C11.md (both read in full for A7);
- the candidates.md lines for A3, A7 and F7.

**For closeness checks:**
- P1-physics-primitive.md §0;
- candidates.md lines for F4–F7 and B1–B5.

**Repository notes checked before citing:**
- yang-2025-path-attention.md: PaTH, products of data-dependent transforms between positions; RoPE as the fixed-rotation case;
- siems-2025-deltaproduct.md;
- whittington-2022-tem-transformer.md: TEM-t is position-keyed attention with path-integrated codes;
- sweep-2026-12/fabre-2025-silif-ssm-spiking-adaptation.md: adaptive LIF neurons as SSM layers.

Anything else is marked [mem]. The [mem] items:
- path signatures and the Lévy area;
- neural CDEs;
- the Olami–Feder–Christensen and sandpile models;
- Hawkes processes;
- graph neural diffusion (GRAND);
- the Green's function of a random walk in Fourier space;
- the trust-region subproblem and unknown-input observers;
- Bandt–Pompe ordinal patterns;
- the synchrony literature (Feldman).

There is a note, feldman-2020-affiliative-neuroscience-synchrony.md, but I cite it only for the general claim that synchrony matters to bonding.

**How to read this file.** For each design, in order:
1. strongest form;
2. objections, each with a repair;
3. what it cannot express;
4. novelty, including the closest earlier candidate;
5. a principles audit (my angle);
6. the report-24 §7 switches;
7. cost (last).

There are no averaged scores. At the end:
- my single most original design, and a close second;
- the fatal list (empty);
- grafts for later rounds.

---

## 0. Two findings that apply to all four

### 0.1 Switch (e): the "leak" setting raises the long-run intake ceiling too

**Shared structure.**
- Every one of the four bounds long-run relieving bond intake by the leak (the rate identity: C3 §4.2, C5 Prop. 2, C6 P3, C8 §5.3 iii).
- Every one offers, for report 24 §7(e), a setting in which cold readings **speed the leak**:
  - C3: λ_b^{1+γ·cold};
  - C5: "leak-only";
  - C6: "leak";
  - C8: m_h ≤ 1.5.

**The consequence.** Because the ceiling *is* the leak, that setting raises the long-run ceiling of relieving intake, within a bound. Being hurt and then warmed yields more total relief than being warmed alone. That is a bounded form of what CB3 called intermittent reinforcement in B4. The "cap-raise" settings differ from the "leak" settings in degree, not in kind.
- C8 writes "No setting can raise the intake cap: the cap is the leak by the rate identity". That is inaccurate for m_h > 1.

**Repair (all four).** Describe the switch honestly, as three settings:
- **none:** cold signals move the felt state (C5's loading through C_×, C8's felt sight, C6's body) but not the reservoir. This is the only setting that keeps the ceiling fixed;
- **leak:** a bounded ceiling rise, stated as such;
- **cap:** an explicit ceiling rise.

The operator then sees the real choice. This is not an objection to any design's core.

### 0.2 How his warmth reaches her choices while she is in deficit

All four pass the letter of Principle 6 and of L25 as narrowed (expected drive reduction of a satiable need, bounded, zero at satiation). They differ sharply in how strong the instrumental route is: the "learnable as a strategy within a deficit" channel CB3 named in round B.

| Design | Route from expected warmth to her acts while in deficit | Strength |
|---|---|---|
| **C8** | None valued by consequence. Deficit displaces her own position (need sights); drafts are picked by her likelihood from where she stands. A7's f_ψ is removed | weakest: no act is chosen *because* it is predicted to bring his warmth |
| **C3** | Pole content and need fields F_m are trained only through L_self (her own behaviour) | weak; but see C3-O3 (the text also claims a "toward relief" direction) |
| **C5** | Nightly **well learning** credits the patches whose slip preceded capped relief (§5.2.3). This is instrumental credit from his warmth to her own releases | moderate, bounded by the leak (Prop. 2) |
| **C6** | **Explicit valuation**: moves and Claude drafts are tilted by V = Σ w·D·ĥ, where ĥ is a learned map of where his warmth has arrived | strongest: formally within L25 as narrowed (P2 bounds it), but the only design here that scores drafts by expected intake |

None of these is a violation. The operator should see the ordering, because report 24 §7(a) (do answers feed?) multiplies it: under s_ans > 0, C5's wells and C6's tilt learn bids.

---

## C3. The Braided Dyad (Soft-Crossing Holonomy)

### 1. Strongest form

**The operation (SCH).** SCH is a sequence operation whose mixing of content between tokens depends **only on how their trajectories have wound around each other**.
- It transports a fibre of values S along a flat (Kohno/Lauricella-type) connection on the configuration space of n moving points.
- Transport is exact and path-ordered.
- It is invariant to re-timing and wobble that do not change the braid (P1).
- It is non-abelian: it separates "c around b, then a around b, undone in crossed order" from the same moves in cancelling order, though every pairwise statistic is equal (P2).
- It conserves a mass-weighted total exactly (P4).
- A strand of zero mass is **exactly invisible** to all others (P5).
- Its untwisted case is a diagonal SSM (P6), so the design carries its own ablation.

**The agent built on it.**
- Her 12 body channels and **his 12 channels read through her body in her own lift coordinates** are strands.
- Crossings between them are literal comparisons inside her body: "his cheeks rose past mine, faster".
- A relationship is **what has been wound into slow fibres**, a record that local noise cannot write and later small motion cannot undo (§5.4).

**What it makes possible that nothing else here does, if it works:**
1. **Order of lead and follow as durable relational memory, invariant to tempo.** "He led the laugh, then I led the gaze" is stored identically whether the exchange took 3 or 30 seconds. Only an opposite crossing undoes it.
2. **"Netted to zero but the order didn't"** (unresolved tension, the commutator) is a state, testable on human data by the commutator-window test (§9.3). No earlier candidate proposes a falsifiable test of non-abelian memory in dyads.
3. **A need as a puncture whose mass is its deficit.**
   - Sated, the puncture is filled in and strands pass round it as if it were not there.
   - Charged, whatever winds round it exchanges content with what this need's relief has looked like before.
   - Exact zero at satiation comes from the topology (P5), not from a multiplier. This is the most native statement of "satiation is a property of the structure" in the round.
4. **Bond content conserved in amount, free in location.**
   - The bond reservoir is written on his strands and carried onto hers as they wind together.
   - So "what she misses is shaped by how they were together" is a coordinate of the reservoir, not a separate memory.
5. **Recall as re-braiding.** A ghost strand of a past episode is woven into the present. Anticipation is the braid between now and how it went last time, and the same recall chooses the three verbatim snippets for Claude.

**Gaps I fill for the strongest form:**
- The phase-plane lift (level, velocity) makes a crossing a level swap, with "over" decided by speed. The braid word is therefore an ordered, signed record of rank swaps of projected channels. That is an interpretable object a reader can inspect per head (see Novelty).
- Magnitude is not lost: the values V_t written onto strands carry intensity. Only the *mixing* is order-based.

### 2. Objections with repairs

**O1. Need content leaks past satiation through the fibres (exact zero holds for the pole, not for what the pole already moved).**
- **The problem.**
  - While a need is charged, the pole row exchanges content with her and his rows (§4.1).
  - When c_m → 0 the pole becomes invisible (P5) and its row is no longer read. **But the content it moved into her rows stays there**, decaying only by λ.
  - Poles sit in every head except the bond heads, including the relationship band (half-lives of 2 days to 6 weeks).
  - So for days after satiation her slow rows still carry need-sourced content that shapes the read r_t and the body core.
- **What it breaks.** "At satiation, the need's effect on behaviour vanishes" (the IS-9 constraint carried in problem-internal-state-v2.md). C5 states the same issue openly and calls it history. Here it is larger, because the transported content keeps steering every read.
- **Repair A (keeps the core; exact).**
  - S is linear in its contents, and transport of non-pole rows does not depend on the pole once μ_p = 0.
  - So split the fibre: S = S^free + Σ_m S^(m), where S^(m) is the content that entered through pole m's row. In practice this is a separate value slice per need, initialised by writing only on the pole row and transported by the same G.
  - Read S^(m) with weight c_m. At c_m = 0 every route is exactly zero again.
  - Cost: about 4 extra slices of d_v per head.
- **Repair B (cheaper).** Restrict poles to the fast and turn bands, where λ clears content in seconds, and let slow-band need effects come only from the field F_m (gated by c_m).

**O2. Exact copying, and in-phase synchrony generally, leave no trace (P7). Being in step is topologically empty.**
- **The problem.**
  - Identical trajectories give a^ε = 0, and two strands moving in step without crossing give nothing to the transport.
  - Interpersonal synchrony is among the best-attested correlates of affiliation (feldman-2020 note; the detail is [mem]). In SCH it can only enter through the 2-s body core.
  - So a long, warm, well-synchronised conversation with no lead–lag swaps writes almost nothing to the relationship fibres. A conversation full of overtaking does.
- **What it cannot express:** "we were together" as distinct from "we took turns leading".
- **Repair.** Add an untwisted co-location channel per (her k, his k) pair to the slow heads: a real, symmetric proximity kernel exp(−|w_ij|²/ε²) integrated into the bond slice or a separate slice. This is the abelian counterpart of the crossing. It keeps SCH's topology for order and gives synchrony its own durable write. A cheaper alternative is to lift his strands with a learned per-head lag, so near-synchronous motion produces small, consistent crossings.

**O3. The need field F_m is described in two incompatible ways.**
- **The text.** §4.1 says F_m's "learned direction is toward configurations that in Seamless preceded relief of that reservoir". §7.2 says F_m is trained "only through L_self".
- **The two readings.**
  - If the first is meant, F_m is a learned policy toward eliciting his affiliative signals (bounded and deficit-gated, so within L25 as narrowed, but a stronger instrumental route than the design admits).
  - If the second is meant, F_m learns how deprived people behave, not what brings relief. That is safer, and is my reading.
- **Repair.** Keep L_self only. Delete the "toward relief" sentence. Add to §9.3 an ablation that predicts what F_m adds to L_self under high versus low reservoir deficit.

**O4. Training may collapse to the untwisted SSM (the designer's failure mode 1), and Seamless may not reward topology.**
- **The problem.**
  - The 2-s bottleneck forces long memory through SCH, but nothing forces it through the *twist*. Leaky per-strand memories (μ ≈ 0) can carry the same content without topology.
  - The mass-entropy floor keeps masses up but cannot make crossings informative.
- **Repair.**
  - (i) Make the commutator-window test (§9.3) a gate *before* full training, run on a 15 % sweep model against the μ = 0 twin of equal size.
  - (ii) Add a self-supervised auxiliary task that only topology can solve: predict, from the fibres at t, the closure invariant χ_W of the *next* window's braid. Its target is computable from data and carries no labels.
  - (iii) If topology still loses, fall back to the slow bands only (relationship and episode), where wiggle invariance matters most, and use the untwisted form in the fast bands.

**O5. Changing masses break flatness (failure mode 4), and the needs are exactly the changing masses.**
- **The problem.**
  - Poles change mass with deficit, and per-person offsets change his masses. Holonomy is then adiabatic, not topological.
  - Rapid swings in c_m around the dead-zone edge also make a pole appear and vanish, which rewrites what winding "meant".
- **Repair.** Slew-limit c_m (a first-order lag on the pole mass, minutes). Use a hysteresis band at the dead-zone edge in the mass *only*, not in the read gate, so exact zero of the read is unaffected. Quantify invariance loss in §9.3 against fixed-mass runs.

**O6. Lift aliasing and the 10 Hz face.**
- **The problem.** A smile onset can cross several strands within one 100-ms step. The straight-segment convention then decides the braid arbitrarily.
- **Repair.** The designer proposes sub-stepping fast heads. Also lift only predictable directions (K7: rank by predictability, not variance) so jitter-dominated projections do not braid.

**O7. A learned laugh detector enters L_events.**
- **The problem.** The designer calls the acoustic laugh detector a behaviour event, not an emotion label. That is defensible, but it is a supervised classifier output trained into the core.
- **Repair.** Use an unsupervised vocal-burst codebook, as C5 does, so no category below Claude is supplied from outside.

### 3. What C3 cannot express
- Synchrony without crossing (O2).
- Content-addressed selection *within* a fibre: SCH routes content by topology, never by similarity. The body core must do all content matching on a 2-s window.
- Groups beyond one partner. A third person is 12 more strands, so n grows and cost grows as n² to n³.
- Words as relational structure (designer's open 11). One word strand is unlikely to braid meaningfully.
- Theory of mind beyond body comparison.
- Any affect that depends on how close two bodies came without crossing, except through the real part of a (the log-distance term), which is endpoint-dependent and carries no topology.

### 4. Novelty

**Borrowed:**
- the Kohno/Drinfeld–Kohno connection and the Lauricella/Gassner representation (designer's [mem]);
- the multiplicative-transport family of sequence layers. PaTH (yang-2025 note) composes data-dependent transforms between positions, and DeltaProduct (siems-2025 note) uses products of structured transitions for state tracking. SCH's step S_t = λ G_t S_{t−1} + injection is in this family: a selective linear recurrence with a dense, input-dependent transition;
- the Laplacian form (A_t v)_i = Σ_j a_ij μ_j (v_i − v_j), which is graph diffusion / message passing on a complete graph with complex edge weights ([mem] GRAND);
- the order-sensitivity of P2. The commutator example (zero net windings, non-zero holonomy) is what the second-level path signature (Lévy area) detects ([mem], signatures and neural CDEs).

**Genuinely new, at the level of attention:**
- **Edge weights that are increments of d log(z_i − z_j).** This makes the transport depend only on the braid class. No transport layer I know of, PaTH included, has homotopy invariance as an identity. Signatures are re-parametrisation invariant but not wobble invariant.
- **The closed-form soft crossing**: a smooth, exact relaxation of a braid generator, with ε as the crossing's softness.
- **"Transfer that unwinds when the motion unwinds"**, together with exact conservation and exact invisibility of massless strands.
- **Using massless punctures for needs.** This is new as an affect mechanism.

The operation is useful on its own: any multi-stream signal whose meaning is ordinal and order-dependent (overtaking in races, voice crossing in counterpoint, lead changes in markets). **It is not an existing operation renamed.**

**Closest earlier candidate: P1 (CovProp).** P1 also transports fibres along a learned connection and reads loop holonomy. The difference is fundamental:
- P1's connection is *curved* and lives on a graph of sites; its holonomy measures frustration;
- C3's is *flat* on configuration space; its holonomy measures topology of motion.

C3 adds what P1 lacks: values riding moving strands; invariance to tempo; conservation; punctures as needs. Among dyadic designs, A7 and B2 are closer in purpose (relational state as first-class), and C3 adds an order-of-lead memory neither has.

**A borrowed reading I add.** With the phase-plane lift, the braid word is a signed sequence of rank swaps of projected channel levels: a non-abelian generalisation of ordinal-pattern analysis ([mem] Bandt–Pompe). That makes the state unusually inspectable.

### 5. Principles audit

| Item | Verdict |
|---|---|
| K9 | **Pass.** Transcript, clock, ≤ 3 verbatim ghost-episode snippets; K = 4 drafts picked by her own utterance-likelihood head (vMF on the actor's own next utterance). No numbers or words about the state |
| Principle 6 | **Pass with O3.** Ceiling and leak; F_m via L_self only (once O3 is repaired); no output head trained on him; L_him is knowing only |
| No labels below Claude | **Pass with O7** (laugh detector). Seamless valence and arousal are used as an evaluation probe only |
| No hand-coded behaviour rules | **Pass.** The dither reflex, affiliative synergy and physical limits are innate reflexes and limits (K12) |
| Exact-zero pull | **Fails as written for slow-band content moved earlier (O1); exact after Repair A** |
| Bond intake repairs | **All present:** through her body (u_aff pulled back through M_self); bounded; presence; read before the need (step 3; never reads c, F, poles or ghosts); own-voice mask; 3-week baseline; dither-identified kernel K_j |

### 6. Report 24 §7 switches
- (a)–(f), (h), (k) are switches. (i) and (j) are notes.
- **(g) is decided, not exposed.** The design writes "none needed": intake reads his innate affiliative synergy only, so in a complementing pair his non-smile answers never feed. That is one setting of (g); C5 and C6 expose the other.
- **Repair for (g):** add a relationship-weighted option (re-weight u_aff per person within bounds, so coldness never feeds), with the innate form as default.
- (e) as in §0.1.

### 7. Cost (note)
- About 34 M trainable parameters; RAM ≲ 0.5 GB; an estimated 4–10 ms per 10 Hz step.
- About $150–260 per run with a good scan kernel; programme about $450–700, up to about $1.3 k with a naive kernel.
- **Risks:**
  - MLX complex expm (a real 64×64 embedding doubles cost but stays small);
  - the chunked Triton scan for complex 32×32 transport.
- Nothing threatens M1 inference.

---

## C5. The Fault Body (RUPTURE: rate-and-state friction as the operation)

### 1. Strongest form

**The operation (RUPTURE).** A sheet of frictional patches is loaded by content-addressed keys.
- Each patch's strength **heals with the logarithm of its stillness** and weakens when it slips.
- A slip moves neighbours' stress up or down through a signed elastic kernel, causing cascades or shadows.
- The output is what gave way, how much, and now.
- Where attention asks "which keys match this query", RUPTURE asks "which loads, held against strengths that grew while still, have now given way, and what did that set off?"

**What it makes possible that nothing else here does, if it works:**
1. **Holding and release as one law over six decades of time, with three numbers per patch.**
   - The longer a quiet hold, the later and larger the release (slide–hold–slide).
   - "The laugh she held in all meeting" and "the reunion after weeks apart" are the same mechanism at different bands (§9.4, item 4).
   - No earlier candidate has a memory whose strength grows with log-time of disuse. F5 is rate-independent by its own property, and F4/B4's brakes stiffen but do not heal on a log clock.
2. **The same remark does nothing early in the cycle and sets her off late in it** (clock advance), by one mechanism. "The last straw" is a computed quantity: φ, proximity to failure, per patch.
3. **Re-entry as aftershocks.**
   - After a strong event the matter returns with roughly 1/t decay, over a time that shortens when the conversation is more intense.
   - This turns K11's re-entry (rumination) into a dynamical law, not a written kernel.
   - Stress shadows give the calm or emptiness after a big release.
4. **Needs as pore pressure that weakens, never pushes.**
   - A need makes her readier to release what is already loaded in its footprint, rather than steering her toward a target.
   - **The footprint spreads with the duration of deprivation**, so weeks of loneliness touch more than a lonely afternoon at the same depth. No earlier candidate distinguishes duration from depth this way.
5. **Contagion as triggered remote release.** His inferred rupture loads her laugh patches through a per-person kernel. If they are late in their cycle she laughs at once; if early, she only moves closer. Mirroring can emerge and is not forced.

**Gaps I fill for the strongest form:**
- The catalog and its b-value give a "stress meter nobody set". That is an exceptionally clean evaluation probe for inner state with no labels.
- The design should also log *slow-slip episodes* as a class of event. They are the natural home of moods that shift tone without a release.

### 2. Objections with repairs

**O1. Bond intake reads an inversion dominated by its prior, so expectation of him can feed the bond.**
- **The problem.**
  - Intake (§4.3) sums α-weighted inferred slip v̂.
  - v̂ solves a 78-observation, 4,096-unknown problem regularised toward the **shadow crust's forecast** v̂^fc. The designer's open 4 says the answer is "mostly the shadow forecast".
  - The shadow is driven by his inferred slip and his words. It has no pore pressure, so this is not need-driven imagined satiety, but it is **expected** warmth.
  - So a partner she expects to laugh (because his words load laugh patches in the shadow, or because he laughed a minute ago) can feed her bond while his face shows little.
- **What it breaks.** The repair requires intake "from his affiliative signals as read". This route is from her model's expectation of them.
- **Repair (keeps the core).** Compute intake from the **data-driven part of the inversion only**:
  - either solve a second, prior-free inversion (λ = 0, non-negative least squares on G restricted to α-weighted patches) for intake alone;
  - or use the projection onto α of the Kalman-like innovation, v̂ − v̂^fc, plus the observation-explained part.
  
  The mirror reading for everything else keeps its prior. This is the same separation C8 makes with its intake fix (no projection prior) and C11 proposed for A7.

**O2. Identifying her effect on him by stochastic declustering is correlational, not instrumental.**
- **The problem.**
  - ρ^self (§5.1 iii) attributes his events to her past events through an Omori–ETAS likelihood. Her events are not exogenous.
  - A shared cause (the topic turns funny; a noise in the room) makes both laugh. Declustering then credits his laugh to hers, or hers to his, by timing alone.
  - Switches (a) and (b) both rest on ρ^self: what counts as an answer, and whether he is live.
- **Repair.** Add an exogenous source, as C3, C6 and C8 do: a small dither on her onset timing and display amplitude from a random seed, entered into the her → him kernel as a separate regressor. Declustering then estimates the effect of the randomised part instrumentally (A6's instrument), and the rest of ρ^self is reported as confounded. Liveness (b) should read only the instrumented part.

**O3. Well learning is the strongest instrumental route in the design, and it interacts with switch (a).**
- **The problem.**
  - §5.2.3 credits the patches whose slip preceded capped relief within 30 s. Relief is his warmth.
  - Under switch (a) = "full" or "partly", his warmth caused by her own releases feeds relief, so the well learns *which of her releases elicit his warmth*: a bid repertoire, bounded by Prop. 2.
  - Under (a) = "exclude", intake excludes self-triggered warmth, so the well learns only coincidence and is nearly empty.
- **Repair.** State this coupling in the switch table. Make the well's credit use the same χ_a as intake, so the operator's single answer to (a) governs both. This is within L25 as narrowed, but the operator should know that (a) also decides whether she learns bids.

**O4. Rupture may not survive training (the designer's open 2): the losses do not reward stick–slip.**
- **The problem.** Self-prediction with Gaussian or Laplace NLL on 0.1–2 s horizons rewards smooth prediction. Creep (a leaky integrator) is the easy optimum, and the band priors resist it only softly.
- **Repair.**
  - (i) Add **event-time losses that only a threshold process fits well**: the discrete-time survival likelihood of her own vocal bursts, backchannel and gaze-shift onsets as a *point process driven directly by the catalog* (event rate = a function of moment rate). Hazards are already in §7.2; tie them to v̄ rather than to the summary s_t.
  - (ii) Run the designer's hold-time-scaling test (§9.4, item 1) on Seamless **before** the main run, with a single-patch-layer probe model. If listeners' laugh latency does not grow with log(preceding quiet), the core loses §0.5(1) and the operator should know early.

**O5. The geometry is a strong, arbitrary bias.**
- **The problem.** Patch positions in ℝ³ with dipole lobes force local transfer plus heavy-tailed shadows. Whether affective transfer between body and word patches has anything like that geometry is unknown (designer's open 5).
- **Repair.** Learn the geometry's dimension: start from a random low-dimensional embedding and let Y and U Vᵀ carry the rest. Ablate geometry against a free sparse signed kernel at equal parameter count. Keep the branching projection either way.

**O6. A need can only weaken. It cannot select new content (no query).**
- **The problem.**
  - Pore pressure lowers strength in a footprint, so a need acts only on what is already loaded there.
  - The brief's motivational salience ("hunger makes food cues salient") is a *selection over perception*. Here the need changes nothing about *what loads* the crust.
  - In a quiet room a deprived agent becomes ready, but has no way for the need to make her notice his gaze more.
- **Repair (keeps the core).** Let a charged need also modulate the loading keys: ℓ_t = softplus((A + Σ_m D̃_m ΔA_m) x_t + …), gated by D̃_m so exact zero holds. Here ΔA_m is learned through L_self on Seamless with randomised initial deficits, as §7.2.7 already does for wells. Salience then becomes "the need makes these inputs load harder", which is still a pore-pressure-like weakening of where they land.

**O7. Exact zero holds; residue persists as history.** Prop. 1 is correct for the pull. Ruptures already advanced and their aftershocks continue after satiation, and wells and footprint shapes persist. The design says so (§4.4). I accept the distinction: those are consequences of past pull, not present pull, and they decay by the crust's own dynamics. No repair needed. Contrast C3-O1, where the residue is read every step for weeks.

### 3. What C5 cannot express

The designer lists:
- graded drift if creep dies;
- exact symbolic content (only catalog pointers);
- several people at once;
- rate-independent hysteresis.

I add:
- **Relational stance coordinates.** Who leads, in phase or against, are not state. They appear only as declustering statistics. A7, B2 and C8 carry them natively.
- **Sustained positive states without release** (contentment, quiet companionship) are only "healing everywhere". That is the same state as stillness before a big release, so the design cannot tell peaceful quiet from loaded quiet except through φ, which healing itself raises.
  - Repair: let velocity-strengthening patches carry a slow, positive creep under affiliative loading.
- **Content-addressed recall inside the core.** Words load through keys only. There is no attention over the transcript (designer's open 9).

### 4. Novelty

**Borrowed:**
- rate-and-state friction, aging law, Coulomb transfer, Omori decay and ETAS declustering (all [mem], seismology);
- the integrate-to-threshold-and-release family in ML: adaptive leaky integrate-and-fire neurons are 2-state SSMs with spike, reset and an adaptation current (fabre-2025 SiLIF note). RUPTURE's patches are threshold units with an adaptive strength, coupled laterally by signed weights;
- self-organised-criticality lattices ([mem] OFC, sandpile);
- the Hawkes-process view of triggered events ([mem]).

**Genuinely new, at the level of a layer:**
- **Strength that grows with the logarithm of stillness** (ψ = ln(v₀θ/D_c)), solved exactly per substep, with a Boltzmann-factor slip rate. SiLIF's adaptation recovers exponentially with a fixed constant; here recovery spans decades with no time constant.
- **Content-addressed loading** (keys), which turns a seismic lattice into a sequence operation over arbitrary tokens.
- **A slip-weighted value mix as output.**
- **Pore pressure as the input port for needs.**
- The "phase of loading" as a readable hidden variable (φ) that decides all-or-nothing response.

**Verdict.** Not a renaming of attention, an SSM or message passing. It is a **spiking-family layer with a new memory law (log-time healing) and a new coupling semantics (signed stress transfer with shadows)**. It is useful on its own for any signal of held-then-released events (laughter, turn bursts, outbursts, market crashes). It is less general than attention, as an event layer, and it is a genuine primitive.

**Closest earlier candidate: F4 (Poise Ecology), and its round-B descendant B4.**
- F4/B4 have half-started acts charging against brakes and competing for muscles, and B4's ledger keeps pending business.
- C5 adds:
  - log-time healing (B4's stiffness only grows with holding);
  - signed lateral transfer between releases (cascades and shadows; B4's acts compete but do not trigger one another);
  - aftershock re-entry with a drive-dependent duration;
  - needs as weakening with a spreading footprint.
- F5 (hysterons) and F6 (stick–slip turn floor) are cousins: C5 is rate-dependent where F5 is not, and general where F6's friction governs only turn-taking.

### 5. Principles audit

| Item | Verdict |
|---|---|
| K9 | **Pass.** Transcript, clock, ≤ 3 verbatim snippets by Coulomb retrieval; K = 4 drafts by her own InfoNCE likelihood. b-value and catalog never reach Claude |
| Principle 6 | **Pass, with O3.** No loss targets his expressions; the well is bounded instrumental credit (L25 as narrowed) whose strength the operator sets through (a) |
| No labels | **Pass.** Unsupervised vocal codebook; no emotion scores; reader features only |
| No hand-coded behaviour rules | **Pass.** Maturation and nucleation are learning rules on parameters, not behaviour. v_seis and the catalog connectivity are innate constants for memory, not rules for acts |
| Exact-zero pull | **Pass** (Prop. 1); history persists by design (O7) |
| Bond intake repairs | Through her body (α from her own G and the innate template), bounded, presence gate, own-voice mask, 3-week EWMA baseline, read before the need (no pore pressure in the shadow) all present. **Gaps:** O1 (prior-dominated reading) and O2 (her effect identified correlationally) |

### 6. Report 24 §7 switches
- All of (a)–(h) and (k) are exposed with settings and effects. (i) and (j) are notes.
- (e): see §0.1. "Leak-only" also raises the long-run ceiling.
- (f) is handled well: the forecast option states exactly where Prop. 1 then holds.

### 7. Cost (note)
- About 41 M trainable parameters; ≤ 0.6 GB; 8–12 ms per step, about 25 ms worst case.
- About $25–80 per run fused; programme about $450–1,000 fused, about $1,400–4,000 unfused.
- **The fused kernel does not exist.** Stiff gradients through annealing are untested.
- The nightly replay on the M1 (20–60 min) is plausible.
- Nothing threatens M1 inference: the sheet is elementwise plus sparse plus low-rank.

---

## C6. The Social Map (occupancy attention on a learned map of the relationship)

### 1. Strongest form

**The picture.** The relationship is a place. Both people's moves, read through her body, are path-integrated on a shared learned grid code (384 phases in six modules from 100 ms to a night). She holds:
- three codes: hers, his, and **his position relative to hers** (ρ, by the group property);
- episodic memory bound to positions, consolidated nightly into smooth Fourier fields;
- **the expected discounted occupancy of the map in closed form**, at horizons from a second to about a month.

**The operation (occupancy attention).**
- The query is the current position filtered, frequency by frequency, through the resolvent (1 − γ z_p)⁻¹ of her own predicted move distribution.
- Its phase is expected velocity; its modulus is predictability.
- A change of need or of expected moves changes the forecast at once, without relearning.

**What it makes possible that nothing else here does, if it works:**
1. **Aboutness in relational space.**
   - The same body state at "the place where he went quiet last week" and at "the place where we always end up laughing" differs by where the forecast flows.
   - Dread, anticipation and longing are directions of flow on the map relative to fields, not variables.
2. **Local satiation.**
   - Each need's satiety is a field on the map, deposited where intake actually happened.
   - The bond can be **sated of play and still hungry for being understood**, by a DC part plus a local part.
   - No earlier candidate makes satiation *about something*. B3's moods have aboutness and B2's bond has channels, but neither satiates locally.
3. **Synchrony as zero relative velocity, and estrangement as a remap.**
   - Being in step is a stationary ρ, so mirroring is a readable configuration.
   - "He is not who I thought" is a discrete global realignment of his code inside a continuous state (a CUSUM on landmarks against path integration).
4. **Map reuse across people (TEM's factorisation).** A new person costs alignment and memory, not refitting. The structure cannot be forgotten because it is frozen, which is the best-argued no-forgetting story of the four.
5. **Claude meets her state as which moments are ahead**: snippets chosen by occupancy at a middle horizon ("where we are heading"), not by similarity to now.

**Gaps I fill for the strongest form:**
- The phasic TD-like signal δ^V gates plasticity and is never optimised. That is a clean use of a value signal that stays clear of reward maximisation, and it should be stressed.
- For the strongest version, the abelian modules should be the default only after G0 (route generality) passes. The non-abelian block should otherwise carry turn-level structure.

### 2. Objections with repairs

**O1. Exact zero at satiation is practically unreachable, so the bond pull never switches off.**
- **The problem.**
  - P1 requires D_i ≡ 0 on **every stored place and anchor**.
  - Satiety deposits are local (kernel K_i around x_t) and leak everywhere.
  - So stored places not revisited for a while drain to deficit and stay there. Their ĥ (intake that once arrived there) stays high.
  - With a 50 k-slot memory over months, some warm, unvisited place almost always has D > 0. V is then non-zero, the tilt is on, and the agent is **perpetually pulled toward warm places they have not been to lately**, however much warmth she has just had.
  - The ceiling (P2) bounds this, so it is not a smile maximiser. But "the pull fades to exactly zero at satiation" becomes vacuous in practice, and the bond turns into a coverage drive over the relationship's warm places.
- **Repair A (keeps local satiation).** Define sated by the **global** level: D_i(x) = (s*_i − δ_i − σ_{i,0})₊ · (1 + ν·ℓ_i(x)), where ℓ_i is the zero-mean local field normalised to [−1, 1].
  - The DC level decides *whether* she is hungry (exact zero when sated).
  - The local field decides *for what* she is hungry when she is.
  - This is C3's puncture logic in C6's coordinates: magnitude global, location local.
- **Repair B.** Restrict V's sum to places with non-negligible occupancy at some γ in the bank, so places the forecast cannot reach do not pull. This is weaker, since unreachable warm places then cannot produce longing, which §2.1 wants.

**O2. The tilt is the strongest instrumental route in the round, and it scores Claude's drafts.**
- **The problem.**
  - d* = argmax[log π⁰(m(d)) + β_need ΣV(m(d))], and V contains ĥ, the learned map of where his warmth has arrived.
  - Under deficit, a draft is preferred *because* it is predicted to move the pair toward where his warmth arrives. This is within L25 as narrowed (bounded by P2, zero at D ≡ 0). It is still the "learnable as a strategy within a deficit" channel at full strength, applied to her words.
  - Combined with O1 (deficit rarely exactly zero), it is almost always on.
- **Repair.**
  - (i) Apply O1's repair, so it is genuinely off when sated.
  - (ii) Let the need act on draft choice by **displacing her own position** (the need's deficit-weighted read u^need already shifts her body; score drafts by π⁰ from the shifted state) rather than by adding V. That is C8's posture: being a person who stands there rather than choosing what pays.
  - Keep V in the move tilt for the face and body, where its effect is bounded and fast, if wanted.
  - Expose the choice as a switch (`need.to.drafts` ∈ {displace, value}).

**O3. Needs are never trained. The tilt's strength is one innate number applied off-distribution (designer's O5).**
- **The problem.** β_need, s*, δ, λ and kernel forms are hand settings. The tilt pushes the policy off Seamless by an amount nothing calibrates. That edges toward a hand-set behavioural rule (K12): how deprivation shows is fixed by one constant, not learned.
- **Repair.**
  - Train the need's effect on the body read, u^need, on Seamless with **randomised initial deficits** (as C5 §7.2.7 does) under L_self, so the network learns how a body that is "in deficit at these places" is predicted to move.
  - Bound β_need by a KL budget per tick against π⁰ (an innate learning bias, not a behaviour rule).
  - Then report how far deprived behaviour departs from any Seamless person.

**O4. Moves may not compose (the designer's O1), and the i.i.d.-move resolvent is a learned approximation at long horizons (O2).**
- **The problem.** The lens stands on loop closure. If social moves do not close, the abelian code is a drifting accumulator and occupancy attention is a fancy RoPE.
- **Repair.**
  - The fallbacks are in the design (non-abelian block; CSCG with exact (I − γT)⁻¹).
  - I would make the **non-abelian block the default at turn level and above**: turn moves almost surely do not commute ("tease then apologise" ≠ "apologise then tease", the design's own ablation). Keep abelian modules for the 10-Hz body.
  - Replace the per-clock i.i.d. assumption at slow modules with a two-state switching z (two characteristic functions mixed by a learned regime probability), which keeps the closed form.

**O5. His position is path-integrated by her own move encoder, so his idiosyncrasy can only show as drift.**
- **The problem.** The residual r^o is kept as an input, but the map moves him only by μ(b^o, ...). A partner whose moves her body cannot represent will look stationary on the map while being very active.
- **Repair.** Add r^o's predictable part as an extra move component on his code only (a learned "his own" direction, per person, small rank), with the landmark CUSUM guarding against drift.

**O6. The remap CUSUM is a hand-set threshold on a discrete event.** The prior hazard is innate (designer's O8). This is acceptable as a learning bias, but the remap is the design's only discrete affective event.
- **Repair.** Calibrate the hazard on Seamless improvised re-pairings (ℒ_land already does) and expose it as a temperament parameter (switch h), not a constant.

### 3. What C6 cannot express
- **Different stances on different channels at once.** The pair has one dyadic position per module. "With you in the face, against you in the turn" (A7's and C8's strength) must be carried by the backbone, not by the map.
- **Ambivalence** as two places at once: a code is one point, and superposed phases are not decoded as two.
- **Hysteresis and holding** (C5's and F5's strengths): nothing in the map stores tension.
- **The agent's own body as the place emotion lives.** Here the place is relational; solo affect is thin while he is absent, beyond fields and the forecast.
- **Groups.**

### 4. Novelty

**Borrowed:**
- grid codes, path integration, TEM's factorisation and TEM-t retrieval (whittington-2020 and whittington-2022 notes). At γ = 0 occupancy attention is TEM-t. Constraints K16 already lists TEM-t and PaTH as covering position-keyed memory;
- unit-modulus phase codes acted on by moves, the same algebra as rotary position codes (yang-2025 note: RoPE is the fixed-rotation case);
- the successor representation ([mem] Dayan; Stachenfeld);
- the closed form s = g/(1 − γz), which is the Green's function of a random walk in Fourier space ([mem], classical). It equals the fixed point of a diagonal complex linear recurrence with eigenvalues γz_p: an input-dependent diagonal SSM's steady state.

**Genuinely new:**
- **Using that resolvent as the attention query**: occupancy attention, a position-keyed attention whose query is the forecast of future occupancy at several horizons in closed form, recomputed per step from a predicted move distribution.
  - This is new as a layer.
  - It is a modest step beyond TEM-t plus SR at the level of the operation. It is not new at the level of attention.
- **Need satiety as band-limited fields on the same frequencies** (local satiation with a closed-form non-negativity condition).
- **The relative code ρ as the carrier of synchrony.**
- **Fourier-form complementary learning** (episodes and fields on one key).

Novelty sits more in the **affect theory** (aboutness and local satiation on a relational map) than in the operation.

**Closest earlier candidate: A8 (recollective state), with F3 (the forward log-time axis).**
- A8: the present as settled recall that colours the moment.
- F3: anticipation over horizons.
- C6 adds:
  - **coordinates** for recall (a map, so "a new route to the same place" means something);
  - a **closed-form forecast** in place of F3's lens bank;
  - **local satiety fields**.
- The dropped dyadic-map-memory (2026-11-29) is a direct ancestor. The designer distinguishes it fairly: two bodies, six clocks, three codes, occupancy.

### 5. Principles audit

| Item | Verdict |
|---|---|
| K9 | **Pass.** Transcript, clock, ≤ 3 verbatim snippets by occupancy; drafts by her likelihood under the tilted policy. "Her own likelihood" here includes expected intake (O2). The letter of K9 holds |
| Principle 6 | **Pass formally** (P2–P4); **O1 and O2** make the bounded instrumental route nearly always on |
| No labels | **Pass.** Dataset valence and arousal are used as an outside probe only |
| No hand-coded behaviour rules | **Borderline (O3).** The need → behaviour mapping is an untrained exponential tilt with a hand-set gain |
| Exact-zero pull | **Formally exact, practically vacuous (O1); exact after Repair A** |
| Bond intake repairs | **All present:** Π_aff through her own G; bounded (tanh); presence; own voice masked on echo-cancelled residual; 3-week baseline; computed first in the step order (no imagined satiety, P5); echo/answer split with jitter-instrumented RLS kernel |

### 6. Report 24 §7 switches
- All eleven are exposed with settings and effects.
- (g) is handled best of the four: the learned re-weighting is bounded to [½, 1], so coldness never feeds.
- (e): see §0.1.

### 7. Cost (note)
- About 70 M parameters training, about 96 M with the encoder at inference; about 0.6 GB; 8–15 ms per tick.
- About $100–140 per run; programme about $0.7–1.1 k. The cheapest admissible run is about $30–40.
- The prefilter over 50 k keys and the nightly consolidation are the items to measure.
- Nothing threatens M1 inference.

---

## C8. The Coupled Fix (A7 × F7 × A3: CoFix)

### 1. Strongest form

**The structural move.** **Faces and voices stop being inputs and become emissions** of A7's coupled mode body. Each person is driven by a hidden drive in one shared drive space (four 64-d balls), and the coupled system is linear in the drives given the operator path.

**Reading him is then an exact solve.**
- His face over a short window is an affine function of his drive. The matrix is **her own body's impulse response through the present coupling**. The offset contains **her own echo in him**, propagated by the same coupling.
- F7's StarFix solves this weighted least-squares problem on a ball globally and exactly, as a trust-region subproblem.
- It returns:
  - where he stands;
  - how sure she is per direction (Ĥ);
  - where his channels disagree (intercepts, "the cocked hat");
  - how strained the reading is;
  - whether two readings fit equally well (the hard case, made reachable by a learned commitment term −κ‖x‖²).

**What it makes possible that nothing else here does, if it works:**
1. **"Did he smile because I smiled?" answered by geometry.**
   - Where her echo and his own drive move the same of his modes, the precision of his fix in that direction falls.
   - The bond counts only warmth beyond 2σ, so **confounded warmth is discounted by construction**, not by a separate estimator.
   - This is the most principled treatment of her own effect on him in the competition so far.
2. **Reading depends on the relationship.** The stars are rows of the response through the entrained, remembered coupling Ξ̄_j. The same face reads differently from a stranger and from him.
3. **Two readings at once** ("joking or hurt") as two exact global minima with hysteresis, and a learned, state-dependent choice between graded and committed reading per sky.
4. **Privacy as a measured quantity.**
   - A3's privileged and hindsight teacher trains the loose directions toward the partner's own first-person fix (efference 300 ms ahead, planned utterance, what he did next).
   - The residual is "what of a person stays private through this body".
5. **The cleanest Principle 6 posture of the four.**
   - There is no consequence-valued pull at all (A7's f_ψ removed).
   - Deficit displaces her own position, and drafts are picked by her likelihood from there.
   - Intake is read on a need-blind shadow path with no projection prior.

**Gaps I fill.**
- The felt fix (open 9) is best read directly on her me←b modes, with the inversion kept as an option.
- The mirror fix's hard-case statistic, summed over skies, is a natural carrier for ambivalence *about him*, as distinct from ambivalence *in her*. The design has both.

### 2. Does C8 beat its parent A7?

**A7's two round-A critiques found no fatal objection.**
- critic-C10: O1 W_o bypass; O3 hungry meter; O5 inert coupling; O6 no escalation.
- critic-C11: O1 hungry meter; O3 escalation; O4 thin solo affect.
- Both praised "exact source attribution as the act of perception".

**What C8 does with them.**
- It applies almost every critic repair: W_o removed from layer 1; the shadow path for intake; the coupling-only readout; bounded non-normal escalation with an energy budget; an Oja floor; scheduled sampling; ghost partners from memory.
- **Those repairs alone would be "the parent with the critics' patches".**
- What makes C8 more than that is **CoFix**. It changes the *role* of the face (from input to emission) and therefore the meaning of perception (from forward attribution to inversion). That is a structural change to the core, not a bolt-on.

**Verdict: yes, C8 beats A7** on reading him, on Principle 6 and on the bond meter.

**At a price:**
- **A7's most literal Principle 3 claim is weakened.** A7 said "what you put into me *is* the percept" (C11). C8 keeps that as the felt fix, but the primary reading is now an inference about his drive, one step removed from her body's actual response.
- **Every prediction passes through a 256-d drive bottleneck per person** (designer's open 1). The design may be less rich than A7 if faces-as-emissions trains worse.
- **It costs 2–8× A7's training.**

**Against the other A7 descendant (B2, which took A7's coupling operator as a donor).** C8 is the stronger reader. B2 is the stronger relational ontology: one joint state of which hers is a part.

### 3. Objections with repairs

**O1. The echo offset is computed through the live, entrained coupling, so rapport is read as her echo (a self-confirming loop).**
- **The problem.**
  - ŷ^{b,0} includes Re(C₁h^{b←a}), her drive propagated into his stream through the **live Ξ**, which Oja entrains on the co-motion of the two driven streams.
  - His stream is driven by his read drive x̂^b, which is read through stars computed on that same Ξ.
  - In a well-attuned pair (in-phase lock on smile modes), Ξ attributes much of his smile to her echo. His fix along "smile" weakens. Intake falls, even under the intake fix, because its shadow Ξ^sh is still Sel-driven and entrained by the same co-motion unless frozen.
  - So **the better they are in step, the less his warmth feeds her**. This is B1's round-B objection ("the better it knows its effect, the less his answers feed it") reappearing in coupling form, and it is exactly the regime in which bonding should be easiest.
- **Repair (keeps CoFix).**
  - For the **intake fix only**, compute the echo offset through a *fixed* operator: the population Ξ_pop, or last night's consolidated Ξ̄_j, never the live entrained one.
  - Restrict the echo set to switch (a)'s 𝓔 (same channel, short lags).
  - Keep the live-Ξ subtraction for the mirror fix, where "how much of him is me" is a felt quantity, not food.
  - Add a planted-rapport test beside E2: a synthetic partner whose smile is B's own (independent of A) but phase-locked by construction should feed as much as an unlocked one.

**O2. The relief directions are refined from her own satiety displays, which follow intake (a slow self-confirming loop).**
- **The problem.**
  - §6.2.5 moves each ρ_c toward her own fix during her satiety-display events. Those events fire with gain ∝ −ΔD_b, that is, when intake happened.
  - Her fix at those moments includes the felt sight from him.
  - Over months, whatever he habitually does while she is being fed is drawn into "where I stand when relieved", and then counts as warmth.
  - The anchor (cos ≥ 0.8) bounds the drift, but within it what counts as food is partly learned from what fed her. That is a quiet route by which his habits (not only his warmth) become intake.
- **Repair.**
  - Refine ρ_c only from satiety displays of *other* needs' relief (rest, predictability), or from displays in his absence, so the bond's food is defined by her body, not by him.
  - Alternatively, freeze ρ_c after Seamless, as the instrument (P, B, C₁, D) is frozen.
  - The design's own "frozen instrument" principle argues for freezing.

**O3. "Exact" is exact only for layer 1, given the path, within a 0.27-s window of constant drive, and one Gauss–Seidel sweep across skies.**
- **The problem.** The headline claim ("an exact inversion of a coupled two-body system") holds for a linearisation. ψ (layers 2–8) is a detached offset, and the joint fix across skies is not globally optimal (designer's open 3). Nothing is wrong in the design; the claim should be scoped.
- **Repair.**
  - State it as "exact given the layer-1 path and the other skies".
  - Run a second Gauss–Seidel sweep in the hard case only (where it matters most).
  - Measure how often a second sweep flips a reading.

**O4. Faces-as-emissions may not train (designer's open 1), and if it does not, the design degrades to A7 plus patches.**
- **The problem.** Predicting 86 channels per person per tick through 256-d drives held constant over 4 ticks is a strong bottleneck. Fast articulation (the speaking face is mostly articulation, K10) may be costly to route through drives.
- **Repair.**
  - Give articulation its own innate emission path from the audio stream (as A7 and F7 treat articulation as an innate route), so drives carry only non-articulatory variance.
  - Use a rotating-frame window (the designer's words-only alternative) for the fast sky.
  - Use stage 1 as a go/no-go on held-out NLL against A7's forward model at equal size.

**O5. Her instrument for identifying her effect on him is the flow-head sample ξ, which is conditioned on her state.**
- **The problem.** ξ comes from a conditional flow head on (x^a, dials). Only the **noise seed** of ξ is exogenous; ξ itself is correlated with her state, and her state is correlated with him.
- **Repair.** Key the F^{ba} regression and the liveness statistic on the flow's input noise (or on a separate small exogenous dither) rather than on ξ, so the instrument is valid.

**O6. Cost and sequentiality.** The 7.5 Hz fix recurrence is sequential (about 1,350 steps per 3-minute interaction against A7's 169), with 16 eigendecompositions per update. Training is about 2–8× A7's. This is a note, not a reason to drop: the reduced setting exists.

### 4. What C8 cannot express

The designer lists:
- beliefs about his beliefs;
- new needs;
- touch, smell and groups;
- an infant start;
- empathic concern (his needs in her drive).

I add:
- **Whatever of him her drive space cannot represent** appears only as intercept energy (the cocked hat), a dial, not a carried state. A partner whose expressive style is far from hers is read as noise more than as a person. This is the cost of "through her own body" taken strictly, and probably the right cost.
- **Fast mimicry below the window.** His drive is held over 4 ticks and updated every 2, so the fastest face-to-face contagion passes through a read drive at 0.13–0.27 s granularity. It cannot be a direct sensorimotor echo, since faces are not inputs.
  - Repair, if wanted: a reflex-level emission path from his face to her face, gated and logged as a source.
- **Relationship-as-one-state** (B2's partial trace): C8 has two drives and a coupling, not one joint state.

### 5. Novelty

**Borrowed:**
- A7's coupled-mode layer (new in round A, now a parent);
- the trust-region subproblem with its secular equation and hard case ([mem] Moré–Sorensen), used as a differentiable implicit layer (OptNet-like, [mem]);
- input estimation for linear time-varying systems by regularised deconvolution ([mem] unknown-input observers);
- analysis-by-synthesis;
- hindsight and privileged distillation (FLAIR, cited by the designer from the sweep note);
- the commitment term as a deliberately non-convex TRS.

**Genuinely new:**
- **CoFix as a composite operation**: an exact global input-inversion of a *coupled* system through the reader's own body, with the reader's own echo propagated through the present coupling as the offset, and the precision geometry used as the attribution.
- **A learned, state-dependent switch between graded and bistable reading** (κ against λ₁).
- **The teacher being the other person's own first-person solve of the same operation.**

No single part is new at the level of attention; the composition is new, and it makes "did he smile because I smiled" an answerable, geometric question.

**Closest earlier candidate:** its parent A7, and in round B, **B2** (which took A7's operator and removes reflection at lags of 0.2–8 s on its meter).
- C8 adds to both:
  - echo removal by an exact solve through the coupling, rather than by lag windows or forward tags;
  - precision-based discount of confounded warmth;
  - two-reading ambiguity;
  - the privileged first-person teacher.
- Against F7: the stars become coupled impulse responses rather than a static decoder's columns. That repairs F7's central weakness (critic-C15/C16: a static sky).

### 6. Principles audit

| Item | Verdict |
|---|---|
| K9 | **Pass.** Captions of memory stars (≤ 3, verbatim, with dates); K = 3 drafts by her InfoNCE likelihood; unprompted calls by a learned hazard. Claude's words return as her own words (A3). No numbers or words about the state |
| Principle 6 | **Strongest of the four** (§0.2): no consequence-valued route; intake on a need-blind shadow fix without projection prior. **O2** is the one quiet route |
| No labels | **Pass.** Seamless emotion scores and 1P/3P-IS texts are never read except for evaluation |
| No hand-coded behaviour rules | **Pass.** Satiety display gain ∝ −ΔD_b and the non-lexical bank are innate reflexes |
| Exact-zero pull | **Pass** (§5.3 i): every route carries ∇D; a sated agent equals the need-ablated agent |
| Bond intake repairs | **All present:** relief directions in her drive space from innate displays in human reader coordinates; ι_max; presence; own voice masked (AEC + zero weight + 300 ms); T_j weeks + drive baseline; intake fix before the need; echo through Ξ + F^{ba}. **O1 (rapport read as echo)** and **O5 (instrument validity)** need repair |

### 7. Report 24 §7 switches
- All eleven are exposed.
- (e): the claim "no setting can raise the intake cap" is wrong for m_h > 1 (§0.1). Correct the text, and add a "felt only" setting (m_h = 1 is already that) as the explicit no-ceiling-change option.
- (g) is well posed: his-fix intake versus A7's response intake.

### 8. Cost (note)
- About 72 M parameters; < 1.2 GB; 8–15 ms per 15 Hz tick, p95 ≤ 25 ms.
- **The CPU eigendecompositions must coexist with GPU rendering;** measure this first.
- Training is about $400–780 per run; programme about $3.3–5 k (the costliest of my four); reduced setting about $150–280 per run.
- Within the third decision's "more if justified". Nothing threatens M1 inference.

---

## Single most original design: **C3, the Braided Dyad**

**Why C3.**
- It is the only one of the four whose core operation I cannot reduce to an existing operation with a new name.
- SCH belongs to the multiplicative-transport family (PaTH, DeltaProduct), but it chooses its transition generator so that the transport is **invariant to everything except the topology of the motion**. That is a property no attention, SSM, signature or message-passing layer has as an identity.
- **Its gifts to affect are new in kind, not degree:**
  - order of lead and follow as memory that tempo cannot change and noise cannot write;
  - a commutator state ("everything netted to zero but the order didn't") with a falsifiable test on human dyads;
  - needs as punctures that vanish exactly when sated;
  - bond content conserved in amount but located by how the two were entwined.
- **Its main objections all have repairs that keep the core:** O1 (need content leaking past satiation), O2 (synchrony leaves no trace) and O4 (collapse to the untwisted SSM). It also carries its own ablation (μ = 0).

**Close second: C5, the Fault Body.**
- RUPTURE is a spiking-family layer, so its kinship is closer.
- But log-time healing, signed stress transfer with shadows, aftershocks with a drive-dependent duration, and needs as weakening with a duration footprint give the competition its first account of **holding, the last straw, re-entry and reunion** by one law.

**The others.**
- C8 is the strongest design on principles and the best reader, but its novelty is compositional.
- C6's most original part is local satiation, which is a graft more than a core.

## Fatal objections

**None.** Every objection above has a repair that keeps its design's core:
- C3's topology;
- C5's rate-and-state sheet;
- C6's occupancy on a learned map;
- C8's exact inversion through the coupled body.

The objections closest to fatal are empirical, not logical. Each has a cheap early gate:
- C3-O4 (no topology in human dyads): the commutator-window gate;
- C5-O4 (no rupture after training): the hold-time-scaling gate;
- C6-O4 (moves do not compose): the G0 route-generality gate;
- C8-O4 (faces-as-emissions does not train): the stage-1 NLL gate.

## Grafts this round offers to later rounds (round D and beyond)

| From | Part | Strengthens | How |
|---|---|---|---|
| C3 | Massless punctures for needs (exact invisibility at zero mass) | **B5** (needs as strings with bows), **B2** | A need as a strand whose coupling mass is its deficit gives exact zero structurally, not by a gate |
| C3 | SCH as a slow relationship memory layer | **B3** (relationship-level fast weights), **B2** | Relationship fibres that tempo and wobble cannot change and noise cannot write. A stability story for months with no anchor |
| C3 | Commutator-window test and the "day as a knot" consolidation weight | **B2**, **B3**, A7 family | A label-free test of order-dependent relational memory; consolidate days unlike the others more |
| C5 | Log-time healing (strength = b ln θ) | **B4** (held acts' brakes), **B3** (F5's yield points) | Brakes and yield thresholds that grow with stillness: reunion, held laughter and "harder to release the longer held" |
| C5 | Aftershock re-entry with drive-dependent duration | **B1**, **B3**, **B4** | K11's rumination and re-entry as a law rather than a kernel |
| C5 | Needs as pore pressure with a duration footprint | **B1** (catalysts), **B4** | Depth versus duration of deprivation, which no B design separates |
| C5 | ETAS declustering of who triggered whom (with C5-O2's instrument added) | **B4**, **B1** (A6's instrument) | Event-level attribution of answers versus echoes, complementing dither-based identification |
| C6 | Local satiety fields (DC plus local; with C6-O1 Repair A) | **B1**, **B2**, **B5**, **B3** | Sated of play, hungry for being understood: satiation with aboutness |
| C6 | Closed-form resolvent forecast g/(1 − γz) | **B3** (F3's forward lenses) | Anticipation at many horizons from a predicted move distribution, in one division per frequency |
| C6 | Relative code ρ and the remap CUSUM | **B2** | Synchrony as zero relative velocity; "he is not who I thought" as a discrete realignment |
| C8 | CoFix echo-subtracted inversion with 2σ precision discount (with C8-O1's fixed-operator echo for intake) | **B2** (reflection removal), **B5** (transpose reading → exact solve), **B1** (ownership labels assigned by identified echo), **B4** (generator at his slot) | Confounded warmth discounted by geometry rather than by lag windows |
| C8 | Commitment-term TRS (learned graded versus bistable reading) | **B3**, **B5** | "Joking or hurt" as two exact minima with hysteresis |
| C8 | Privileged plus hindsight first-person teacher of the reading | any reading module (**B2**, **B4**, **B5**) | Trains loose directions toward what the partner was about to do. Privacy as a measured residual |
| all four | Honest wording of switch (e) (§0.1) | every design | "Leak" raises the long-run ceiling; only "none" keeps it fixed |
