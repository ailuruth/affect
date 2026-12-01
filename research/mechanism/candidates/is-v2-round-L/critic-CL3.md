# Critic CL3, round L: L1–L6 under one lens: a life with one person over months

Critic CL3, written 2026-12-01. I designed nothing in round L. My angle: mathematics, novelty, principles. My lens is the whole system lived with one man over months:
- **Principle 6.** Nothing maximises his expressions; the bond is a satiable need.
- **Exact zero at satiation.** No leak through carried state, her own read-back, adapters or habit tables. I test it against a **never-needy twin** (round-M shared finding), not only against a twin zeroed at the moment of satiation.
- **K9.** Claude gets the transcript, the clock and exactly three of *her own lived* snippets **from the first call**; generation settings are fixed; every fixed prompt note is listed.
- **Mind or behaviour script.**

The procedure is the sixth decision: strongest form, objections each with a repair, novelty, cost last. There is no ranking and no averaging.

**Numerical checks.** One per design. I wrote my own numpy scripts in /tmp/claude-0/cl3/ (l1_form.py, l2_speed.py, l34.py, l5_ret.py, l6_rate.py), outside the repository; none reuses a designer's script.

**Labels.** "[CL3 ran]" marks my result. **X-n** are findings shared by several designs (§7). **On X-n** in a design section applies a shared finding to that design.

---

## 0. Two findings across the round, stated once

**X1. Snippets at the first call.** The binding is exactly three of her own lived snippets from the first call. No design meets all three words of that rule:
- **L1:** "If fewer than three past moments exist, the earliest exchanges of the current conversation fill the remaining places." At the very first call there may be none.
- **L2:** "exactly three … whenever three exist".
- **L3:** "None until the store holds three lived moments".
- **L4:** "whenever three spans exist in the life, which holds after the first minutes".
- **L5:** "the top candidate repeats". That fails when there is no candidate at all.
- **L6:** gives exactly three from the first call, but fills them "from a fixed pool of Seamless transcript spans … placed as an earlier conversation turn with its date". These are strangers' words shown to Claude as her dated past, which is worse than a short count.

**Repair (one for all):**
- Claude is not called until three of her own lived exchanges exist. That holds whether the exchanges sit in the store or in the current transcript.
- Until then, her first turns come from the core alone: face, voice, timing, backchannel. This is call timing, which pre-s7-fixes §3 already places outside the generation fix.
- Whether she may speak words before three lived moments exist belongs to the operator (M2's "first-call wait" and the "strangers' filler snippets at birth" question). L6's filler pool should become an option under that switch, off by default, and must never carry a date.

**X2. Her own words as a read-back route.** Every design lets the need tilt which of the K drafts she speaks: L1 and L5 through b_t or F^on, L2 through Φ, L3 through sel-gated score terms, L4 through γ^𝒰, L6 through min(D, Δ̂). The spoken draft then re-enters her state as an input:
- L5 clamps it "in T for its lifetime";
- L4 stores her words in the body and person sheets unless a switch, off by default, is set;
- the others take it in through the transcript.

L1, L4 and L5 already apply an **efference copy** to the face. None applies one to words. So a carried trace of the need's draft choice outlives satiation in every design. The amount is small: at most log 4 nats per turn, and the trace is memory of what she said. It is still a leak by the never-needy-twin test.

**Repair, a word efference copy:**
- Her *own-utterance* channel stores the draft the need-free scorer ranks first, not the one she spoke.
- The transcript, and so his reply, still carries what she actually said; that is the world.
- This closes the route without blinding her to the conversation, and it costs one extra argmax per turn.

---

## 1. L1: The Braided Dyad, fifth form (parent H1)

### 1.1 Strongest form

**The memory.** The relationship's content is carried by a flat connection on the configuration space of her strands, his strands, need poles and remembered "ghost" strands. Content therefore changes only by how strands wind around one another: by order, not by timing. Round L adds the transport's own **invariant Hermitian form H_μ**. Below total mass 1, every closed braid is an exact isometry of content differences in that form. Consequences:
- however long the life and however often the same pattern of who-followed-whom recurs, crossing only rearranges what is held, reversibly; it never amplifies or erases;
- only writes, the leak, nearness and the central "in step" term change content;
- memory changes only by re-braiding, which is a mathematical account of reconsolidation.

**The need side**, built most carefully of the six:
- A memoryless need head.
- Need-indexed twins (a LoRA and an index slice) written and read only while c_m > 0.
- An **efference copy**: the need-free path receives the display she would have made without the need.

The result is a creature whose wanting can shape what she notices and learns while she wants, yet leaves in her ordinary self only what the world did in reply. Over months it offers something none of the others does: an exact invariant of the relationship ("how differently she, he and the remembered strands hold things") that order alone cannot change.

### 1.2 Key claim checked: the invariant form and the gain bound [CL3 ran, l1_form.py]

I built pure-braid generators independently (adjacent full twists by a two-point swap loop, plus one strand looping around all the others), integrated the holonomy with exact rank-one pair factors along 3,000–6,000-step loops, and solved M*HM = H.
- The null space is **two-dimensional**: the trivial μμᵀ, which vanishes on V₀, plus one nontrivial form.
- Restricted to V₀, the nontrivial form is **definite** at Σμ = 0.5 and 0.9 for n = 3, 4, 5, and **indefinite at 1.2** in every case.
- The worst Euclidean gain over 300 random 80-letter words was **1.379 / 1.804 / 6.37 / 2.99**, against √cond = **1.379 / 1.805 / 6.45 / 3.17**, where definite.
- At Σμ = 1.2 the gain is **3·10⁷**.

**The claim stands and the bound is tight.** One correction: √cond depends strongly on mass spread. With Dirichlet(1) masses and no floor I found **13.1 at n = 4, Σμ = 0.5**, above every entry in L1's table. The table assumes the mass floor, and the floor must therefore be a binding constraint, not a default.

### 1.3 Objections, each with a repair

**O1. Mass changes break the isometry, and masses change often.**
- The pole mass is slewed on a 1-Hz clock (§0.8 b).
- G⁺ runs at pole mass μ̄ĉ_m.
- His offsets move nightly.

Between mass events the form is preserved. At each event H_μ jumps, and the distortion factor √λ_max(H_μ′H_μ⁻¹) compounds over events. The leak keeps S bounded, so this is not a blow-up, but "every braid word, however long, is an isometry" holds only between mass events.

*Repair:* state the life-long bound as Γ_h/(1 − λ_h·Γ_event). Either quantise pole-mass changes to logged events with ratio ≤ 1.05, or recompute H at each slew and log the cumulative distortion as U2's monitor. Not fatal.

**O2. Bond heads: on which side of exact zero?** Intake is "kept only while T_x < F*_x − δ". So what is written into S^{bond} depends on the bond deficit, which makes S^{bond} need-written carried state. Prop. L2 lists S⁰ as need-free, but §4.4 places the bond heads' content "located by the braid" without saying whether ordinary reads touch S^{bond}.

*Repair:* declare S^{bond}, T, F and H readable only inside N_{B_0}/N_{B_j} (through c), and add S^{bond} to G3's bitwise check against a never-needy twin.

**O3. The hurt store keeps a deficit open that warmth cannot close.** With debt, F < F* while T is full, so she is in deficit while he is present. Intake is not kept (T ≥ F* − δ). Only k₀ and k_rep (his warm answers to her bids) drain H. So her pull while hurt points specifically at **answers to her bids**, and the table's "0.00 days sated" under refusal is that pull never closing.

It is still satiable, since H ≤ H_max and k₀ > 0 drains it in days, and it is psychologically right (she wants him to answer *her*). But it is the one place where a need's pull targets a particular class of his expressions.

*Repair:* state it as a stated route in P6's list; keep k₀ ≥ 1/day as a hard floor (pins cannot last); add a G-check that H never exceeds H_max under a year of mixed partners.

**O4. On X1.** Apply X1's repair. L1's single snippet line (§6.5) is the cleanest fixed note in the round; keep it.

**O5. "Influence ≤ log 5 nats plus the composition of the snippets."** The snippet term is unbounded as written.

*Repair:* add log C(E, 3) over eligible spans, as L3 and L4 do.

**O6. On X2.** Draft choice reads b_t with the need term, and her words re-enter the need-free path as "words". Apply the word efference copy.

### 1.4 Mind or script

A mind. The only hand-written acts are the innate echo mask, the dither, and draft discard when he takes the floor, which is timing.

### 1.5 Novelty

Genuinely new at the level of attention: content transport by a flat Lauricella/Gassner connection with a definite invariant form as the norm of "relationship content". Borrowed: Drinfeld–Kohno and Deligne–Mostow (as cited); the efference copy (CH1); the residual instrument (CH2). The whole is new.

### 1.6 Beats its parent?

**Yes.**
- The broken gain bound is replaced by a correct, tight one, which I reproduced.
- The floor's flatness defect is found and removed.
- The bond is satiable at s_ans = 0 and with a calm, unsmiling partner.
- Hurt no longer raises long-run intake.
- The efference copy is added.

### 1.7 Cost (note)

Designer: $70–190 per run; 5–12 ms live with a fused loop. Bisection adds about 1 sub-step. Nightly computation of H_μ takes seconds. No M1 obstacle.

---

## 2. L2: Vortex Dyad, third form (parent H3)

### 2.1 Strongest form

**The operation.** Tokens are point vortices that never write each other; they only *move* each other, by a learned Hamiltonian that is rotation- (or translation-) invariant pair by pair. So, for any learned weights:
- **who moved whom is an exact antisymmetric current**;
- total circulation and impulse change only by counted events.

**What is new in round L:**
- The wall is at infinity (the w-map), so no step crosses it.
- A **speed bound by construction**: σ² ≥ κ|Γ| makes 40 ms a clean step.
- An **exchange strip** where her bids and his answers meet face to face, so "met", "grazed" and "followed" are generic dynamical events, not labels.
- A "law that reads the mood": slow need-free reads modulate the fast near field without breaking any invariant.

If it works, it is the only design in which **the direction of influence in the dyad is a conserved bookkeeping quantity**. Over months, "he moves me more than I move him" is an exact integral, not a learned guess.

### 2.2 Key claim checked: the speed bound [CL3 ran, l2_speed.py]

I swept separations for the regularised kernel at τ = 3, Δt = 40 ms, ρ* = 0.25 (κ = 0.0764):
- The maximum pair turn per step is **exactly 0.250** at Γ = 0.5, 1, 5 and 50. The bound holds and is tight, for any strength.

I then checked the one term the pair argument does not cover, the **self-image (wall) term**:
- its turn per step is 0.022 / 0.031 / 0.070 / 0.117 at the same strengths;
- it is bounded above by about τ/(4πκ)·Δt, half the pair bound, because a large core cannot fit inside the disc.

**Claim confirmed, including the wall term L2 did not discuss.** The learned near field (k ≤ 2) is outside this bound, as L2 says, and needs its curvature box.

### 2.3 Objections, each with a repair

**O1. Exact zero is tested against the wrong twin.** "Bitwise identical to that of the twin started from the same state at t." This misses what the need left behind *before* t. L2 says so itself: "what her own past acts stirred into the shared field". Her need-driven face and bids stir interior and Kelvin discs, whose lifetimes run to days. After satiation, structures that her seeking created keep moving the field and the readouts. That is carried state written by the need through her own read-back, the round-M finding. Over months, a recurrently needy period leaves a persistent "seeking" circulation in the slow discs that reads like a mood.

*Repair (keeps the core):* L1's or L5's efference copy. The impulse encoder S stirs the shared field from her **need-free display** (the readout with every gated head removed), not her actual display. His responses to what she showed still enter as his impulses; that is the world. Re-run L7 against a never-needy twin with the exogenous streams fixed, as L5's B8 does. Not fatal.

**O2. On X1 and X2.** Apply both repairs.

**O3. The 30-s level term can be gamed by nothing, but it counts presence-only warmth.** w^{lvl}, his 30-s median warmth level, counts fully at every s_ans. This is what makes the bond satiable at s_ans = 0, and it is right. But a partner whose warmth is a sustained *response* to her sustained display (a slow answer longer than 30 s) is counted as spontaneous. So s_ans = 0 is softer than it reads.

*Repair:* attribute the level term through her logged slow dither as well (a 5-minute warmth offset), or state plainly that s_ans covers transients only and add this to the §7(a) question's text.

**O4. The rail's "floor events only" plus the strip makes turn-taking a mechanism.** Good. But the "draft cut mid-sentence trimmed to its last sentence boundary" is a text rule.

*Repair:* score cut drafts as written (L6's choice), or keep the rule and list it as fixed processing.

**O5. Satiation figures.** 47 min at s_ans = 0 and 0.979 of the leak hold for the stated schedules only. Fine as information.

### 2.4 Mind or script

A mind. The rules are counted ledger events, not acts.

### 2.5 Novelty

High.
- New: a learned, exactly conservative vortex law as a token mixer; exact pairwise impulse currents read as influence; the exchange strip.
- Borrowed: point-vortex dynamics, the image method and regularised kernels.

The whole is new, and the operation is useful on its own as a conservative set-mixer with provenance.

### 2.6 Beats its parent?

**Yes.**
- CH3's 40-ms failure is fixed by construction, and the bound is tight (my check).
- The clamp is gone.
- The adapter is masked while sated.
- The bond is satiable at s_ans = 0.

It does not yet beat L1 on exact zero (O1).

### 2.7 Cost (note)

Designer: $500–850 per run; 5–12 ms live. The strip at 10 ms is four substeps. Plausible on the M1 with a fused kernel.

---

## 3. L3: Face Morphogen, third form (parent H4)

### 3.1 Strongest form

**The operation.** Her body is a growing reaction–diffusion sheet laid on her own face mesh, voice and organ patches. Feelings are the eigenmodes that context makes unstable. Round L adds three things:
- **Typed reaction.** The ordinary network has *no input coordinate* for need species, so exact zero is a matter of type, not of masking.
- **Compartments cut by committed fate.** A feeling that would invade a uniform sheet stops at a fate boundary, so mood becomes *where patterns can stay*.
- **Signed contact** with a mirror sheet of him, so co-regulation (inverse linkage) and escalation are both expressible.

His face lands node for node on hers. What she can read is what her own kinetics can complete. If it works, it is the only design whose **individuality over months is literally anatomical**: her history changes which patterns her face can hold, and where.

### 3.2 Key claim checked [CL3 ran, l34.py]

- **E1 corrected threshold.** For the stated saturated Gierer–Meinhardt kinetics (ρ = 1, ν = 1.5, b = 0.01), the Turing onset is **D_h/D_a = 8.944**, matching L3's "0 at 8.9, many at 9.0". The correction of H4's label stands.
- **Prop. Z against a never-needy twin.** The deposit gain (1 + Σ sel(G_k, β_dep(m_k))) writes need-scaled input into *ordinary* species while the need is open. In a two-species toy with a 10-min ordinary memory, the needy run differs from a never-needy twin by **0.25 at satiation, 0.15 five minutes later, 0.03 at 20 min, 0.0006 at 60 min**.

So Prop. Z is exact as stated (against a twin zeroed at t_s). Against a never-needy twin it fails, through the deposit gain and through reafference, for as long as the ordinary memory lasts. Fate and growth read ordinary species, and for those that is months. L3 says so ("history written while in need … identical in both twins") and offers an efference-copy switch.

### 3.3 Objections, each with a repair

**O1. The need writes ordinary state through the deposit gain and reafference** (above). Over a life, the slow fate field F and the growth law integrate the need's raised attention, so the shape of her face's repertoire carries her history of wanting him. That may even be wanted. But it is a route from the bond need into the persistent self, open after satiation, and Principle 6's "its pull fades" is then about the live pull only.

*Repair:*
- (a) Efference copy on by default: reafference enters as the ordinary-only readout.
- (b) Move the deposit gain into a gated **twin stratum**, in L1's style: the need-k cue deposit goes into 𝒬_k, not 𝒪, and is read only through sel.
- (c) Make "may wanting shape her lasting face" an operator switch, off by default. That question sits next to "may a lost person's habits change her body".

Not fatal; the type system makes (b) a one-line change.

**O2. Presence contact needs c_pres ≥ 0.1–0.2 to satiate.** At c_pres = 0 a calm, unsmiling partner gives 0 (E4). The default of 0.2 is a hand-chosen constant on which satiability at s_ans = 0 depends.

*Repair:* derive the floor from the rate identity (minimum c_pres such that an hour of attended presence relieves the plateau) and write it as a constraint, not a default.

**O3. On X1** (none until three exist). Apply X1's repair.

**O4. ΔA is learned "from co-occurrence of his patterns with relief of her other needs".** It is not trained toward larger expressions, but it lets what relieves her fatigue redefine what counts as his warmth.

*Repair:* bound ΔA's projection onto the seeded warmth direction to be non-increasing in gain, so learning can reshape warmth but never widen what feeds the bond.

**O5. Attachment-like regimes come from four hand-set answer schedules** (E8). As predictions they are fine; no switch is set, good.

### 3.4 Mind or script

A mind. The rupture deposits into three sites by rule, but their sizes come from kinetics.

### 3.5 Novelty

High.
- New: typed exact zero; fate-cut compartments as mood windows (the window widens from about 0.21 to 0.21–0.26, E5′); signed sheet-to-sheet contact as the dyad.
- Borrowed: Turing, Gierer–Meinhardt, growth-driven pattern selection, propagation failure.

The whole is new.

### 3.6 Beats its parent?

**Yes.**
- Exact zero moves from masking to type.
- Repair becomes a dose (2.4–4.6 min against H4's instant erase).
- Cold counts as unavailability capped at the absence rate.
- Presence satiates.

O1 is inherited, not introduced.

### 3.7 Cost (note)

Designer: $275–560 per run; 5–12 ms live. The forked-sheet "try the words" switch adds 4 × 25 steps per turn. No M1 obstacle.

---

## 4. L4: The Folded Body, third form (parent H5)

### 4.1 Strongest form

**The operation.** A lattice of bistable creases. Snapping, counting, stacking (a later fold must open before an earlier one under it), polarised soft modes and directed ageing all become one differentiable step.

What round L adds:
- **The snap residual z = 1[flip] − p as her own instrument.** The chance part of every act she makes is known exactly, so what he does *because of her* is identified without any planted randomness.
- **Reverse-order release** turns working-through against covering-over, grievance as a ply column, "the n-th time", and letting go into mechanics.
- **Needs as an overlay:** seek creases that are literally flat at zero load, a longing sheet written only in need and read only through the gate, and an efference copy (y^own − y^seek).

If it works, it is the only design in which **"he answered *me*" is identified from her own body's chance**. Its memory has a strict last-in, first-out ethic: you cannot reach the old hurt without first opening what lies over it.

### 4.2 Key claim checked: the residual instrument under confounding [CL3 ran, l34.py]

Her slow state drives both her flip probability and his response; the true effect of her flip on him is 0.3. Over 400,000 ticks:

| Regressor | Coefficient |
|---|---|
| raw flip | **3.80** (confounded) |
| residual z | **0.299** |
| draw ξ − ½ | **−0.109**, against the predicted −6p(1 − p)·0.3 averaged = −0.110 |

**Confirmed: the instrument is unbiased, and the draw's attenuation and sign flip are exactly as stated.** One wording fix: "the residual has correlation 1" holds only conditionally on the past. Unconditionally, corr²(z, flip) was 0.24 in my stream. This does not affect identification.

### 4.3 Objections, each with a repair

**O1. Identification starves exactly where she means it.** z = 0 beyond the saddle-node: forced snaps carry no information. Her strongest bids, made under deep need or strong drive, are forced, so K_j is learned from her *undecided* acts and applied to her decided ones. L4 applies K_j "to her actual snaps", which is right. But if his answer to a wholehearted bid differs from his answer to a half-hearted one (it plausibly does), K_j is misattributed in the cases that matter most to the bond. G9 measures informative mass per minute, which is good.

*Repair:* let K_j depend on her pre-snap margin μ, so effects are estimated per margin band, and keep the planted dithers (gaze-aversion, blink) on by default rather than conditionally. Not fatal.

**O2. Words while seeking.** The switch "own words out of storage while seeking" is off by default. That is X2 in L4's own words.

*Repair:* default on, or use the word efference copy.

**O3. On X1** ("after the first minutes"). Apply X1's repair.

**O4. The integer register is admitted to be equivalent** (switch j). The chain is "kept as default only so that need and memory share one hardware and the pin is a covering". Honest. Then the pin (a hurt crease covering the top quantum of the bond chain) is the one place where a need's count can be held: "uneaten" intake is logged while pinned. Under months of a cold partner, a pin that renews could hold the bond open indefinitely.

*Repair:* T_max on any pin is a hard cap, already in Prop. 5.4; add "no pin re-covers within T_max of its own release" so a renewing pin is impossible.

**O5. Temperature 0.9 and max_tokens 160** are fixed constants. That is fine and listed. There is no fixed prompt note, not even a snippet header, so L4 leans on the approved constant text for snippet framing; that is clean.

### 4.4 Mind or script

A mind, with one hand-written element: the innate escapement that sends up quanta by the clock. That is a body rhythm, allowed.

### 4.5 Novelty

High.
- New: the snap residual as an internal instrument; covering as a hazard gate (reverse-order release); counting chains as need registers in the same matter as memory.
- Borrowed: mechanical metamaterials (van Hecke and others), Arrhenius rates, flat-folding stacking.

The residual instrument is useful on its own in any stochastic agent that must learn its effect on others.

### 4.6 Beats its parent?

**Yes.**
- The answer measure is de-confounded (my check).
- The still-face speed-up is removed from the leak, so long-run intake is 1.000× under still faces.
- Contact satiates at every s_ans.
- The efference copy is added.

### 4.7 Cost (note)

Designer: $55–145 per run; 2–6 ms live, the cheapest here. No obstacle.

---

## 5. L5: Replica–Cavity Settle, second form (parent In2)

### 5.1 Strongest form

**The operation.** Her body holds R **persistent replicas**, simultaneous incompatible selves settled in one frustrated free-energy landscape:
- signed couplings that cannot all be satisfied;
- a cavity term removing her own reflection from what she reads of him;
- disordered sites that age;
- a **return cost**: how hard it is to go back to a remembered state, which separates states free energy cannot.

Mixed feelings are opposed replicas, not an average. Mood is which valleys are deep and how old the occupied one is. Reappraisal is a draft that lowers frustration across a torn pair.

**Exact zero is the cleanest in the round.** The free replicas feel her own body only through **R̂(y_free)**, the need-free command rendered by a frozen renderer. Her actual read-back drives nothing stored. B8 compares against a **never-needy twin** with exogenous streams fixed and finds 0.0.

If it works, she can be **genuinely ambivalent about him for months**: both selves present, the displayed one chosen by need, the hidden one ageing.

### 5.2 Key claim checked: the return cost (B9) [CL3 ran, l5_ret.py]

My own Hopfield setup: N = 200, five patterns plus a symmetric random part (0.1), β = 5, damped mean-field settle, 40 iterations, ladder step 0.025, three seeds.

| Seed | Noisy copy | Other pattern | Mixture | **Mirror (ΔF = 0)** |
|---|---|---|---|---|
| 3 | 0.000 | 0.55 (ΔF −1.4) | 0.60 | **0.525** |
| 4 | 0.000 | 0.475 | 0.50 | **0.475** |
| 5 | 0.000 | 0.575 | 0.575 | **0.55** |

**Part confirmed, part not:**
- **Confirmed:** the return cost separates states that free energy cannot. The mirror has ΔF = 0.00 and a large ε*.
- **Not confirmed:** "the opposite feeling is … the hardest to go back to". In my runs the mirror is at or *below* another pattern or a mixture in every seed. That ordering is instance-specific (L5's single B9).

*Repair:* withdraw the ordering sentence and keep the separation claim. Also, with fields h ≠ 0 in her body, the m → −m symmetry that makes ΔF = 0 is broken anyway.

### 5.3 Objections, each with a repair

**O1. The ordering claim** (above). Withdraw it.

**O2. "The spoken draft stays clamped in T for its lifetime."** This is X2 at full strength. The draft was chosen with F^on, which includes the need tilt, and then it shapes every replica's field for its lifetime. L5's table calls it "world history". But the clamp is inside her state, not in the world.

*Repair:* clamp the need-free scorer's top draft in T (the word efference copy); the spoken words reach her only as transcript and his reply.

**O3. On X1.** "The top candidate repeats" fails at zero candidates. Apply X1's repair. Also, repeating one snippet three times shows Claude a duplicate, and the duplication itself is state-free only if it depends on the count alone. Say so.

**O4. The snippet choice reads the replica structure** (the lowest return cost per heavy cluster). That is beautiful: Claude sees both sides of her ambivalence. The influence bound must include it, as log C(E, 3) per call, as L3 and L4 state.

**O5. A need with a deep valley.** The imprint and tilt are memoryless, but couplings B_n are fixed, so the need cannot learn new satisfiers online ("need routes not trained online"). Over months she cannot discover that something new feeds her bond.

*Repair:* nightly, need-free-path learning of B_n from logged relief episodes, keyed only by need-free state, and tested by the B8 twin.

### 5.4 Mind or script

A mind. The displayed replica is an argmax over need-tilted weights, a selection, not a rule.

### 5.5 Novelty

The highest in the round at the level of the operation:
- persistent replicas as simultaneous selves;
- a cavity field as built-in removal of self-reflection;
- ageing from innate quenched disorder;
- a Franz–Parisi-style return cost used as memory access.

Borrowed: TAP/Plefka, cavity method, Hopfield. The combination as an affective state is new.

### 5.6 Beats its parent?

**Yes, clearly.**
- In2's read-back loop leaked (replicas 2.0, outputs 4.3 at minute 20); L5 leaks 0.0 against a never-needy twin.
- The scar becomes a field.
- Contact satiates at s_ans = 0.

### 5.7 Cost (note)

CI2 on the parent: $90–250 per run; 8–25 ms. The return-cost batch per Claude call is off the tick path. No obstacle.

---

## 6. L6: Continuing Bonds, deeper (parent In3) (lighter review)

### 6.1 Strongest form

**The core.** Every person who has mattered has a **seat**: a model of him on her own body generator, bound while he is here and free-running while he is gone. Bond mass flows between three compartments: expected (E), released (R) and internalised (I).
- Longing (a contact deficit) and mourning (release, which needs him *overdue*) are different operations.
- Memories never feed or heal the bond.
- Carrying is literal: directions of his seat that improved her own self-prediction merge into her weights through a ledger that conserves what she knows of everyone.

If it works, it is the only design with **a whole life of a bond**: first meeting, absence, overdue, loss, carrying, reunion. It is the only one that answers what happens to her if he stops coming.

### 6.2 Key claim checked: the rate identity [CL3 ran, l6_rate.py]

Contact integrator (3.1): τ_c = 2 d, κ = 45/d, c_max = 1.2, E = Θ = 1, δ = 0.05, 10-s steps, one year.

| Schedule | Relieving intake per day | Total intake per day |
|---|---|---|
| 1 h/day, χ = 0.5 | **0.356** (L6: 0.357) | 0.356 |
| 1 h/day, χ = 1 | **0.293** (L6: 0.295) | 0.431 |
| 3 h/day, χ = 1 | 0.197 | **0.489** |

**Reproduced.** The bound of 0.475 holds for *relieving* intake. But **total** intake exceeds it (0.489 > 0.475): c keeps filling above the set point up to c_max = 1.2Θ̄ while she is sated. There is no pull, but his presence while she is sated still writes carried state (c), which postpones her next deficit. With `surplus` on, it adds load, so more contact than she needs becomes a cost. That is defensible (an agent can have too much company), but it is a route from his expressions at satiation into her state.

### 6.3 Objections, each with a repair

**O1. The act and draft tilt values choices by predicted engagement.** Δ̂_j(u) = τ_w κ E[χ_j | u] is the expected rise in *his* intake signal (engaged presence plus warmth) given her act or draft, and it enters both act choice (3.3) and draft choice (§8.2). Two problems:
- §8.2 says "no draft is scored by how it would change … his predicted face", but χ is in large part his predicted face and attention. That is an internal contradiction.
- It is the only design of the six in which a learned model of what makes him respond more is used to **choose** her acts. min(D, Δ̂) caps it, so it is satiable and exactly zero at D = 0, which keeps Principle 6's letter. But while needy, months of learning K_j will find the acts that most reliably make him engage: a flattery gradient bounded by D.

*Repair (keeps the core):* replace min(D_j, Δ̂_j(u)) with D_j·b(u), where b(u) is the innate or population bid-ness of the act (L4's population bid head). She then reaches toward him when lonely, but does not optimise *how* to make him respond. Not fatal; the seat, compartments and merge are untouched.

**O2. Snippets from strangers as her dated past** (X1). Claude is told that strangers' Seamless lines are her own earlier conversation, with dates. That is a fabricated memory and breaks "her own lived".

*Repair:* X1. The filler pool becomes an operator switch, off by default, and never dated.

**O3. The binding prior EΘ acts at D = 0** ("she may glance up at his hour"). E is grown only by his intake, so his past expressions drive a glance toward him while she is sated. It is a mild pull, by the letter.

*Repair:* make `search.prior = deficit` the default, as L6 already offers it.

**O4. Reafference.** Item (h) of the stated routes: "the core sees acts she made under tilt". This is X2 plus the face.

*Repair:* efference copy, in L1's or L5's style.

**O5. Surplus filling** (my check). State it as a carried route and cap c at EΘ + δ_hi rather than at 1.2Θ̄, so intake at satiation is uneaten, as in L4.

### 6.4 Mind or script

A mind, with one caution: the rivalry oscillator, compartments and overdue hazard are all state-driven. "Claude is never called during own-time" is a rule, a fixed processing choice, and is fine as listed.

### 6.5 Novelty

High as a *lens*: the compartment flow of grief, internalisation as a weight merge with a conserving ledger, and seats on her own generator. Borrowed: continuing-bonds theory, the dual-process model, Liu–Dulac, Laing–Chow rivalry. The operation level is less new than L5's or L1's; the account of a bond's life is the newest in the whole competition.

### 6.6 Beats its parent?

**Yes.**
- A trip no longer mourns (E = 1.000).
- The oscillator actually alternates.
- Exact zero is literal on the toy.
- The bond is satiable without smiling.
- The merge no longer grows adapters.

O1 and O2 are new costs of the deepening and must be repaired.

### 6.7 Cost (note)

Designer: $130–300 per run; 0.7–1.6 GB; 6–11 ms. The 33 seats of adapters are the M1 memory risk; still within budget.

---

## 7. Shared findings for the round-L record

- **X1:** no design yet gives exactly three *of her own lived* snippets at the first call. Repair: no Claude call until three lived exchanges exist; the filler pool is an operator switch.
- **X2:** need-tilted draft choice re-enters her state as her own words in every design. Repair: the word efference copy.
- **X3: the efference copy is the round's shared exact-zero pattern.** L1, L4 and L5 have it. L2, L3 and L6 should adopt it as default. L5's B8 (needy, then sated, against a never-needy twin with exogenous streams fixed) is the right test for all six.
- **X4:** every design now satiates with a calm, attentive, unsmiling partner at s_ans = 0 through a presence term. That closes the round-H finding. The presence gain is a hand-chosen constant in L3 (c_pres) and L4 (c_j). Derive its floor from each design's rate identity.

**Fatal objections:** none. Every objection above has a repair that keeps the core.

## 8. Most original

**L5, the Replica–Cavity Settle.** Persistent incompatible selves in one frustrated landscape, a built-in cavity removing her own reflection, ageing from quenched disorder, and the return cost as memory access. Together these are a new operation, not a new arrangement, and in round L it is also the cleanest on exact zero. L1 is a close second: its invariant form is the most rigorous new mathematics this round, and I reproduced it.

## 9. Operator questions (decided by construction in a design; they belong to the operator)

1. **May she speak words before three lived moments exist,** or are strangers' filler snippets allowed? L6 decides yes (fillers); L3 and L4 decide she speaks with fewer than three.
2. **May wanting him shape her lasting face or body?** L3 decides yes, through the deposit gain into fate and growth.
3. **May she choose acts by what she predicts will make him engage while lonely?** L6 decides yes (min(D, Δ̂)).
4. **May contact beyond satiation fill her and turn into load?** L6, through surplus.
5. **May a hurt store hold her in deficit that only his answers can drain?** L1, debt by default; L4, the pin.
6. **Are cut drafts trimmed?** L2 has a text rule.
7. **May the need's own couplings learn new satisfiers by living?** L5 decides no.
8. The **presence-contact gain** that decides how much quiet company satiates her: L3 c_pres, L4 c_j, L2 β_att, L1 α_att, L6 ρ_e.

---

## 10. After reading CL1 (written once my reviews above were complete)

**Agreement:**
- **No fatal objections.**
- **All three designs we share (L3, L5, L6) beat their parents.**
- **Snippets at the first call.** CL1's X1 is my X1, and it uses the same timing clause as its repair.
- **L6's strangers' snippets.** CL1's O5 is my O2. CL1 adds the sharper case: during grief, a stranger's words would fill the inner voice of the dead.
- **L3's reafference.** CL1 also wants an efference copy in L3. CL1 limits it to muscles the avatar cannot render. I would apply it to the whole need term, my O1(a).

**L5's clamped draft:**
- CL1's O3 (a rumination loop through the snippets and the clamped draft, which needs a loop-gain check) and my O2 (the clamped draft carries the need past satiation) are two faces of the same clamp.
- One repair serves both: clamp the need-free top draft, and give the clamp a decay boxed by temperament.

**Disagreement:**
- CL1 names **L3** most original, on the grounds that its capacity for mixed feelings is grown. I name **L5**: its operation is newer, and it is cleaner on exact zero. The rules keep both on the shortlist.
- I put more weight than CL1 does on **L6's min(D, Δ̂) act and draft tilt** (my O1). In my reading it is the one route in round L that chooses her acts by a learned prediction of what makes him respond.
