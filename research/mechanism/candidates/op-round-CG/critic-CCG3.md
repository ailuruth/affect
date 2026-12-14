# Critic CCG3 on round CG: the goal, the Principles, hand-coding, breadth and seams (CG1–CG6)

Critic CCG3, round CG (deepening), 2026-12-14. My angle is the CCG3 row of 00-brief.md:
- the goal of problem-core-operation.md: one general core operation, with nothing named in it;
- hand-coding: anything that names or presupposes a situation or behaviour counts, including priors, losses, slots and gates;
- breadth: what could emerge after learning, and what cannot be represented at all;
- fit to brief.md's Principles: emotion from a rich learned state (P2), reading the other through her own body (P3), learning by living, Principle 10's single core;
- seams between parts, and whether a design quietly decides an operator switch.

**Read first, and binding:** round CG's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §1–3 with the 2026-12-01 annotations; the summary, Report 82 and the open-questions list in report.md; research/questions.md Q36 (the approved text, answer A, D104); all six designs in full; critic-CCF3.md (my own previous round) to check which seams closed.

The form follows critic-CCF3.md. Every objection carries a repair, and a design is called fatal only if no repair keeps its core. I worked independently of CCG1 and CCG2 and read neither. **Nothing was simulated, and I ran no checks.** Every statement is about the equations as written. One web search, to confirm one empirical source (§14). Where I touch the mathematics (CCG1) or prior work (CCG2), it is because the point bears on a Principle or a switch.

---

## 1. Summary

| | Fatal | Serious | Minor | Names a situation | Decides or narrows an open question implicitly |
|---|---|---|---|---|---|
| **CG1** run-stable law bank | 0 | **1.** (S1) His display v is a regressor of every lived law write. Under the reading of strict K4 that forbids any write rule to be a function of his face, the v-columns cannot be learned, the node is empty, and "off" = "on". The design says only "K4 as CF6", so the dependence of `seek.forecast` on the K4 reading is hidden | 5 | none | the "copying into her repertoire" option (Prop. H(d)) is set aside as "its own question", where Principle 3 (D171) already speaks |
| **CG2** need-metric dual act | 0 | **1.** (S1) The habit write undoes the need tilt and the caution tilt to the power ϑ, but **never** the probing tilt. By the design's own Prop. 1, probing is a piece of the same need objective, so this decides "yes" on the open question for the need-derived information part of her acts, at every ϑ | 4 | none | the above; curiosity about him at bond satiation under "on" (a reading at L25 / `play.his_response`, recorded both ways) |
| **CG3** replayed clone law bank | 0 | **1.** (S1) The `seek.forecast` node is a split of a latent dynamic part into "his" and "her body" coordinates **by what the offline map C sends them to**. Where C mixes, the node is not defined, so the switch's meaning is set by an offline perception map | 4 | none | none new; replay while she is not running is correctly left at `own.time` |
| **CG4** instrumented cone hierarchy | 0 | **2.** (S1) "Strict K4 no longer costs her causal learning" holds only under the narrow reading of strict K4 (his face not a target). Under the original K4 (nothing his face writes may enter a learning signal), IOR's regressors and baselines read his face through the bank and blocks, and its body outcomes include the part his face moves. (S2) The days-long blocks exist, but their content cannot be learned: block 20 fires once per ~14.5 h of session time, offline data are minutes long, so the slow state's law is its innate start | 3 | none | the K4 claim shifts the context the operator would decide strict K4 in |
| **CG5** dyadic sheaf mixture | 0 | **1.** (S1) His channels are glued **only** to his section y, so a context visible on him and on her is carried twice and joined by ρ. Under "off", y is held at habit and pulls her copy of shared contexts back, so "off" also strips part of her direct effect on shared contexts. The structure leans toward the co-effect reading of the switch | 4 | none | the above (a partial reading of `seek.forecast`'s scope by construction) |
| **CG6** copied reader | 0 | **2.** (S1) The reading fork is "label-free by construction" only in that no label is requested: its drafts are replies in her voice, so Claude's appraisal of him (and of her imagined reaction) enters below the language layer as evidence on M; and the fork is a new use of the approved text whose acceptability is the operator's (K9/Q36, D104). (S2) The copied wire's level-1 statistics write the **shared** θ (habit maps, laws, rows) under one gate γ_M, so his data can rewrite her own dynamics, not only her repertoire; and the gate is placed "beside K4" as if it were a new operator place | 3 | none | γ_M presented as an operator place where Principle 3 and K4 already cover it |

**No design names a situation or a behaviour in its mechanism.** Every behaviour is a marked illustration. This is the fifth round running. The two places closest to hand-shaping are structural priors that are argued, not named: CG5's per-cell agreement and lead–lag cross-edges (a built-in preference for same-cell coupling, i.e. mirroring and phase-locking, as the first relations available), and CG4's innate partition g of his channels under strict K4 (a designer's discretisation of his face). Both are minor (§6.5, §5.5).

**The round's main finding from my angle (§8.1): the `seek.forecast` seam narrowed but did not close.** Last round six designs had six "off" forms. Now all six use the randomised interventional direct effect (VanderWeele, Vansteelandt and Robins 2014), which is the repair CCF3 asked for. But the **node** it is defined on differs, in four kinds:
- his observed display on her actuator coordinates, as a lagged regressor of her laws (CG1's v, CG6's r);
- a latent split of an item's dynamic part by an offline emission map (CG2, CG3);
- a latent predictive block for him, or his raw channels as an index (CG4);
- a tied latent section that carries everything visible on him (CG5).

Each removes something different under "off". In CG1 and CG6 the removed amount rests on a coefficient G that only back-door adjustment identifies (CG6's own weakest point; CG4 Prop. 6(c) says the same of every split). In CG3 it rests on an offline map's sparsity. In CG5 it reaches into shared contexts. So the switch's neutral place is now well typed everywhere, but what it removes still depends on design choices that are not the operator's. One node definition for the whole line is the repair (§8.1, CH1).

**A second cross-cutting seam (§8.2): designers disagree about what strict K4 forbids.** CG4 lets his channels be an index with learned coefficients under "strict K4"; CG5 and CG6 forbid learning any coefficient on his signals under strict K4; CG1 does not say. The open question in report.md is whether *the original* K4 still binds: "no learning target, sample weight, write rule, replay weight, draft score, care or curiosity term may be a function of H_F, nor of anything H_F writes". Under that reading:
- the node is empty in CG1, CG5 and CG6, so `seek.forecast` has no effect (on = off);
- in CG5 his read state can never move hers (ρ stays at its prior): no route for mirroring or for his signals to feed her bond need, except offline-trained queries;
- CG4's instrument still works, but only on a shadow (partner-free) copy, and the cost CCF3 recorded returns in a smaller form.

The designers each claim K4 and `seek.forecast` are independent. In definition they are; in effect they are not. That is context for the operator, not a question (§13).

**Picks.**
- Most original: **CG6.** One box type used three times, with level 2 as her own inversion run forward as his update; a causal port rule that types her outputs as forward ports at every depth; and a three-way split of Claude's output (what the world calls for, what her recall adds, what she picks) on one encoder's coordinates, which puts her words in her command without a regressor.
- Boldest: **CG4.** It rebuilds the state below the bank as a hierarchy of per-scale Lorentz predictive blocks over an invertible transform, makes the tick one positive map, and adopts a typing rule ("no lived route without a known excitation") that makes every lived effect of her command an instrumented regression.

**Joins (§11).** CG6 = CG1's node + a copied reader M + a forward inversion N + the reading fork; CG1's (L2) and CG6's (N) are the same equation. CG5's tied section and CG6's M are the same object (her model, copied, ports swapped) in two hosts. CG2's act term and CG3's replay sit on CG1's host, each with the constraint CG1 states (R4 for tilts, §3.8 for replace-not-add). CG4's IOR is portable to every host and already adopted by CG5 and CG6. CG1's (CW), CG2's (FI), CG3's (Cert) and CG5's per-tick Louis increment are four forms of one correction.

**Strongest.** CG1 as host with CG6's diagram on it, CG4's instrument on every command route, CG2's term in the act (habit write repaired), CG3's replay. CG5 is the alternative relational state, and the most literal fit to Principle 3. CG4's scale blocks are the one answer to "state that lasts across days at a margin", and need a learnability repair.

**CH slots (§12):** six, in one line each in §12.

---

## 2. CG1: the run-stable law bank

### 2.1 Strongest form

CF6's bank, with five closed-form replacements, each answering a named round-CF fault:
- a floored beam, so that every run message is at finite Hilbert distance from every other, and Theorem R covers the filter actually run (boundedness by a cascade with no small gain; forgetting of which cause holds at the joint chain's Birkhoff rate; joint forgetting of assignment and content under a stated 2×2 small gain, with a counterexample and a local statement otherwise; the drawn act by TV coupling; silence with the hull corrected);
- a calibrated law write whose certainty is below Godambe and so below Fisher information;
- **his display v as a second input of every law**, on her own actuator coordinates through an innate anatomical correspondence R_self, from a zero-mean prior and learned only from lived transitions. His responses are thereby a node upstream of her body, and the self-read gets an exact port swap (his display in her command slot, her efference in his);
- `seek.forecast` "off" as the randomised interventional direct effect on that node;
- one exponent ϑ_H on the habit write, left open, with the sources of habit content named (innate prior; neutral drift, which converges to a random early limit; need-shaped acts at 1 − ϑ_H; outputs not drawn from p*; the world through her belief).

Its strongest contribution from my angle is honesty about what living can and cannot shape (Prop. H), and a node that makes "what he does changes her" a lived regression with no named need behind it (§1.3). Its R3 statement that distinct interpretations of the same experience are distinct attractors is the right reading of multistability for an internal state: memory, not instability.

### 2.2 Hand-coding table

| Element | Kind | Names a situation? |
|---|---|---|
| R_self (his features → her actuator coordinates) | innate, structural | no; it is Principle 3 at the level of coordinates |
| v at lag 1 in every law and row | structural typing | no; symmetric to her command slot |
| ε_b, ε_θ⁰, c_ℓ, P_h | structural paces and floors, surfaced | no |
| ϑ_H | open | no |
| frozen text encoder for 𝒱_A | structural, offline | no, but see m2 |

### 2.3 Breadth

What can emerge that CF6 could not: his display changing how one of her causes unfolds and what comes next, as far as living shows it; a repertoire that drifts once, early, into an individual signature; multistable readings of the same present. What cannot be represented: more than one other person (v is one slot; CG6's copy argument would extend it); his display acting on her other than linearly in her laws' regressors and log-linearly in her rows; any effect of his display at birth (m3).

### 2.4 Principles and seams

- P2 (rich learned state): met as in CF6, with the multistability statement made exact.
- P3 (reading through her own body): the port swap is now exact. v enters her own laws through her own actuator basis. Good.
- Learning by living: the habit's sources are named. At ϑ_H = 1 the repertoire changes only by early chance and by outputs not drawn from p*, which the design states.
- Seams: the node's existence depends on K4's reading (S1); the frozen encoder replaces Claude's reading of him (m2).

### 2.5 Objections

**S1 (serious; §8.2). The node, and so `seek.forecast`, exists only under one reading of K4, and the design does not say so.** The v-columns are written by (CW) with ψ(v) inside the regressor x. That write is a function of his face. Under the original K4 (constraints.md K4: no write rule may be a function of H_F), the v-columns stay at their zero prior, IDE = TE by Prop. J(d), and the switch has no effect. §12 says only "K4 as CF6. The back-door now also concerns the v-columns". So a setting of K4 silently empties another switch.
- *Repair (keeps the core):* add v's columns to the list of K4 places explicitly (as CG6 §14 does for G), and state in §12 that under the reading "no write may be a function of his face", the node is empty and σ is moot; under the reading "his face may be a regressor but never a target, score or weight", the node is lived and σ matters. Decide neither.

**m1. The copying option is set aside as "its own question".** Prop. H(d) writes "not built and not forbidden … its place is a third target stream … at a weight that would be its own question". Principle 3 is decided: "Preventing copying is not a goal … mirroring may emerge". Under lax K4 there is no operator question left here; under strict K4 K4 already answers it. *Repair:* treat the copy stream as a design question the search settles (by evidence, e.g. a learned shrinkage weight), with K4 as its only gate. CG6 §8.3 (iv) is the same object; see CG6 S2 for how to type it.

**m2. The frozen encoder decides what she can tell apart in his words, and its training data matter.** CCF3's option (a) asked for exactly this channel, and it is label-free in form. But a sentence encoder trained with sentiment, NLI or emotion supervision carries those labels' geometry into the state, which the Long-term goal ("not by training on emotion data") and the invention rule ("no labels anywhere below the language layer") speak against. *Repair:* state as a structural requirement that the encoder be trained self-supervised on text with no affect or inference labels, and list it beside CF6's offline perception maps (CCF3 §8.6).

**m3. No perceived-to-motor coupling at birth.** v's columns start at zero, so at birth his display drives none of her pathways. Principle 3 reads "perceived features drive the agent's own motor and affect pathways (mimicry)", and also "mirroring may emerge", which zero-start honours. Whether newborns imitate is contested (Oostenbroek et al. 2016 found no reliable neonatal imitation in 106 infants; Meltzoff et al. 2018 reanalysed the same data and argued for tongue-protrusion imitation). *Repair:* state "no innate coupling" as a structural choice with its argument, and name the alternative (an innate reflex coupling among source (iv)'s reflexes, under the face's physical limits) as the other structural option. Nothing here is an operator question.

**m4. The co-effect reading, as written, degenerates after learning.** §4.3(e) writes the alternative as "a restriction of the act's support to configurations whose his-part loading is null". After learning, almost every cause has some non-zero his-part loading, so the support becomes nearly empty: the alternative is in practice "she may count on nothing". *Repair:* if the alternative is kept beside the switch, write it graded (e.g. each configuration's weight multiplied by its share of variance not shown on his channels) and say that any such form needs a threshold or a share, which is itself a value. See §8.1.

**m5. Neutral drift as "temperament".** §10's illustration ("a temperament of expression that is hers alone, from early chance in her own acts") is honest but sits uneasily with the Long-term goal's S6 claim: a temperament and a relationship "specific to the operator", formed by living. An early random displacement is individual but not learned. *Repair:* none needed in the operation; state in the illustrations that the drift is individuating noise, not temperament formed by living, so that S6's ablation is not credited to it.

---

## 3. CG2: the need-metric dual act

### 3.1 Strongest form

CF6's filter, with the act scored by all three terms of wide-sense dual control derived from one need objective at weight 1 (deterministic need cost, caution for unknown command effects, probing as the expected squared step of her learning in the regret metric of her future regulation). Two corrections carry the weight:
- **Prop. M:** CF5 evaluated the probing metric at the mean body; the derivation needs the expectation over her predicted body law. That makes curiosity at a well-regulated rest a consequence (CCF3's CF5 S2), not an option.
- **Prop. 6:** at birth both caution and probing are even in her centred command, so the newborn's act has the habit's mean for every deficit and only its spread changes: wider at rest, narrower under a present deficit with unknown effects. That settles CF5 against CF6 by derivation.

(FI) credits each block with the observed-data information (Fisher's identity), so unseen spread earns nothing and ambiguity she creates earns less, and the same formula is used for information credited and information valued. Prop. G′: acts tried for what they teach become habit and so stop being worth trying.

From my angle this is the round's best answer to Principle 10's "curiosity must follow from the core": it does, with weight 1, a lifetime budget, and a developmental order nobody wrote (her own outputs first, then order and dwell where she has leverage).

### 3.2 Hand-coding table

| Element | Kind | Names a situation? |
|---|---|---|
| weights of 𝒥, 𝒞, 𝒱 | derived, 1 | no |
| ψ̄ at birth = innate rest mean | structural | no |
| plug-in rows in the act (no chain caution) | structural, argued by Prop. 6 | no, but see m3 |
| curiosity tilt kept in the habit write | structural, argued | no situation; but see S1 |
| block grouping, κ = λ_min | structural | no |

### 3.3 Breadth

New: acting to find out, at rest, in directions that bear on needs she may have; holding still where she cannot predict her effect under a present need; a periodic look at what matters and has not been sampled; renewed interest after an absence. Not represented: option value beyond one hold; curiosity about what bears on no possible need through any leverage (the design says so); curiosity in what she perceives as opposed to what she does (m1).

### 3.4 Principles and seams

- P6 (homeostasis, satiable): the need pull still fades to zero at satiation; 𝒱 is not a pull on any body variable and satiates by knowledge. Principle 6's text is met.
- P10: curiosity is derived from the core. Met.
- Seams: the habit write (S1); curiosity about him under each setting of `seek.forecast` and K4 (recorded neutrally in §13, both readings).

### 3.5 Objections

**S1 (serious). Keeping the probing tilt in the habit write decides part of the open question.** The open list asks "May need-driven acts be remembered as her acts?" (CCF3 §8.4 placed ϑ there). CG2's write (W) undoes 𝒥 + 𝒞 to the power ϑ and never undoes 𝒱. But Prop. 1 derives 𝒥, 𝒞 and 𝒱 as three pieces of **one** expected need cost: probing is the need objective's value of information. So at ϑ = 1 (the setting at which need-driven acts are not remembered), the need objective's information part is still written into her habit at full weight. Caution, which is the same expansion's second-order term, is undone; probing, its third, is kept. CCF3's own repair last round suggested that curiosity acts would let the repertoire grow at ϑ = 1. That was before CG2 showed that curiosity is need-derived, so it now needs its own place.
- *Repair (keeps the core):* write the habit at weight (Z_N e^{𝒥+𝒞})^{ϑ_N}·(Z_𝒱 e^{−𝒱})^{ϑ_𝒱}, both exponents open, and keep Prop. G′'s argument (curiosity writes are self-limiting; need writes are not) as **information** beside ϑ_𝒱. The repertoire is not frozen at ϑ_N = ϑ_𝒱 = 1: CG1's sources (neutral drift, outputs not drawn from p*) and CG6's (Claude's drafts) remain. Decide neither.

**m1. Curiosity selects what she does, not what she perceives.** The brief's expressive-structure rule asks that "what the agent needs and expects selects what it perceives, remembers and does". 𝒱 selects commands; it reaches perception only if gaze and attention are command coordinates. *Repair:* state whether gaze is in u (then perception is selected through Φ_k(u)); if not, say that perceptual selection is the bank's keys (offline) and that curiosity does not reach it.

**m2. An innate constant sets early curiosity.** Prop. M makes rest curiosity proportional to the spread of her predicted body law, which early in life is the innate process noise of the body prior (weakness 2). *Repair:* list that spread among the innate constants with its consequence (too little: incurious; too much: restless), as a pace.

**m3. The newborn's null directional pull is bought by a choice argued from its convenience.** §10 item 4: the exact Bayes predictive for rows would give an even but non-null effect on the occupation at birth, and through it a need pull from ignorance; CG2 keeps the plug-in "so that Prop. 6(a) holds". That is choosing a structural rule because it yields a wanted proposition. *Repair:* argue the plug-in on its own ground (the filter's G uses it, and the act forecasts with the filter's predictive) and state Prop. 6(a) as a consequence of that rule, with the exact-predictive alternative and its newborn behaviour beside it.

**m4. Strict K4 needs a learning sector the host lacks.** §3.7 computes 𝔊 "from the learning-sector belief" under strict K4. CF6 has no second body sector. *Repair:* define the shadow belief (her filter with his channels at neutral or masked) explicitly, as CG4 S1's repair would also need.

---

## 4. CG3: the replayed clone law bank

### 4.1 Strongest form

CF6's items become bindings of contentless **places** that carry only order (per-destination Gamma rates with loadings, lived modulation, a teleport stream), with clones of one item that differ only in what follows them. Contexts are a coordinate of the joint beam. One free-energy block step runs awake (CF6's tick, statistics added) and in replay (structured re-smoothing from the stored awake posterior, statistics replaced, monotone parameter steps, clone and context splits and merges only when the free energy falls, the open stretch last so its final marginal is her present belief). Three augmenting latents make the transition actually used exponential-family, so the descent holds for it. Missing information is stored per stretch and replaced with it, so certified information never exceeds what stored world data carry.

From my angle its strongest results are two repairs of Principle-level faults: **intensity is now apart from uncertainty** (Prop. 8: which place, how far the bound item is displaced, how sure of that displacement; CCF3's CF2 S1 closed), and **S6's tag ablation is derived on the joined host** (Prop. 11: removing tags removes context-specific content, not shared structure). Prop. 9's one-shot transfer of a familiar shape to new particulars is breadth the line did not have.

### 4.2 Hand-coding table

| Element | Kind | Names a situation? |
|---|---|---|
| places, items, clones, contexts | learned structure | no |
| ε_min, ε_B, κ_s, α_c, budgets | structural | no |
| need-tilted reoccupancy | imported (Mattar–Daw), from the act's own occupation | no |
| law shared across contexts | structural, argued | no |
| ϑ | open | no |

### 4.3 Breadth

New: the same shape of exchange recognised with someone new; the same expression read as two states because what followed differed (clones on dwell as well as destination); the present re-read after rest; consolidation lingering on what her needs make relevant; a clearly mild state distinct from a strong but unsure one. Not represented: smooth generalisation between places; re-smoothing of the clock; per-context laws (a person who moves differently needs new items, not a context offset of a law); curiosity in replay.

### 4.4 Principles and seams

- P2: much improved (Prop. 8).
- Learning by living: replay is the one place in the round where structure is learned by living, not offline (CCF3 §8.6's gap narrowed here).
- P3: the self-read is inherited from CF6 "through the satiation or ϑ-habit at each place", with the port swap not specified (m1).
- Seams: the node (S1); replay's E-step on over-certain widths while reads use certified ones (CCG1's domain; I note only that read-outs, hence felt state, use the certified posterior, which is right).

### 4.5 Objections

**S1 (serious; §8.1). The node is a split of a latent coordinate by an offline map.** §5.2: "in law items, the dynamic part z_ι's coordinates split by what C maps them to: z^M (his blocks) and z^b (her body)". C_h is trained offline (CF6's outer loss) and nothing makes it block-sparse. Where a coordinate of z loads on both his blocks and her body, it is neither "his response" nor "her body", and the edge z^M → z^b is not defined. So what "off" removes is set by an offline perception map, not by the switch.
- *Repair (keeps the core):* adopt the observed node (CG1's v, CG6's r): his displayed output as a lagged regressor of her laws and rows. It is defined whatever C is, and replay re-estimates its columns like any other lived statistic. Or constrain C to be block-sparse in z and state that as a structural choice.

**m1. The self-read's swapped role is not specified.** Inherited from CF6 m3. *Repair:* CG1 §3.7's swap (his display in her command slot, her efference in his) on places and items; replay re-places it, which is CG3's own contribution.

**m2. Need-shaped structure.** Under a sustained deficit, priority and so clone and context growth concentrate where her acts would lead (weakness 7). That is the `ache.ages` context the design records. *Repair:* none in the operation; keep the note at the switch, and add the uniform-priority ablation's prediction (already in §12) beside it.

**m3. Long-lived affect is memory, not state.** The discrete message forgets in about 3.6 hours (Prop. 6); what lasts across days lives in items, offsets and contexts, which are learned quantities. That meets "persists across days" only in the sense of learned memory that re-enters the present (Prop. 7). *Repair:* say so in the expressivity section; CG4's scale blocks are the line's only candidate for slow state proper (CH4).

**m4. Replay creates no habit content.** §5.3 says so (X4 under replay). With CG2's term in the act, curiosity acts become a source. *Repair:* the join (CH3), with CG2 S1's two exponents.

---

## 5. CG4: the instrumented cone hierarchy

### 5.1 Strongest form

One positive multilinear map per tick on a typed product cone: CF6's bank of causes in orthants, and per-scale Lorentz predictive blocks over an invertible causal Haar transform (each block touched only at its own scale's events), plus a node for him. The bank is the prior over the blocks' transports; the blocks' predictive densities are the bank's likelihoods: she observes through the predictive layer. Five results:
- the collapse identity (Prop. 1): the tick is Bayes for a defined model;
- the cone condition in exact convex form (Hildebrand's LMI after S_α) plus a cheap norm budget for command and cause parts;
- Theorem S′: one contraction for the filter run, bank–block coupling bounded by a cross-ratio Birkhoff lemma, coarse blocks provably harmless, failure set named (sticky causes that disagree about transport);
- **IOR on every route**: every lived effect of her command is a regression of observable outcomes on the known residual of her own held act, with history-measurable regressors, so the information count is exact and the estimate is unconfounded whatever else is wrong; with the typing rule "a route may carry a lived effect only if its emission has a known exogenous part";
- Theorem R: exact separations both ways (cones compress causes exponentially when predictions are rich; causes give power-law dwell and learning-in-state, which no finite predictive state gives).

From my angle the most valuable parts are the typing rule (it makes "learning by living" of her own efficacy causal by construction, on her words' route too) and the attempt to give **slow state at a well-conditioned margin**, the one gap CCF3 §8.5 found in every design.

### 5.2 Hand-coding table

| Element | Kind | Names a situation? |
|---|---|---|
| Haar transform, B ≈ 20 dyadic scales | structural, argued (invertible, no offline map deciding what is slow) | no |
| H-before-E₁ order in a tick | structural, argued | no |
| g, innate partition of his channels (strict K4) | innate | no situation, but a designer's discretisation of his face (m1) |
| P_m (self-read's evidential operators) from recorded others | offline | no (m2) |
| Σ_ρ injected perturbation of her influence on Claude | structural | no (m3) |
| ϑ, σ^off_b | open / innate at `own.time` | no |

### 5.3 Breadth

New: slow, unnamed expectation held across days with no single cause behind it; the same sight read differently because believed causes choose different transports; expectations that come round at a scale without a repeated cause; power-law holding of causes. Not represented: coarse-to-coarse dependence not mediated by causes; exact per-cause predictive states; effects of her words beyond ρ.

### 5.4 Principles and seams

- P2: richer than the line (scale-specific state), if the slow blocks can be learned (S2).
- P3: the self-read is port-swapped (CF1 S2 repaired). Its evidential part P_m comes from recorded others (m2).
- Learning by living: IOR makes it causal on every command route.
- Seams: the K4 claim (S1); learnability of slow blocks (S2); R4's dependence on an injected perturbation of the Claude coupling (m3).

### 5.5 Objections

**S1 (serious; §8.2). "Strict K4 no longer costs her causal learning" depends on which strict K4 is meant.** Theorem I(a) is right: with ε_c independent of everything she read, no back-door is open, whatever g contains. But two quantities in IOR are computed from a state that reads his face:
- the regressor G_t = ∂ĉ/∂(θ, ψ) is evaluated on the block states and the bank's message, which (under lax K4) are updated on his channels and (under CG4's strict K4) are indexed by them;
- the outcome's baseline ĉ(D_t; ψ̄*) is the same model's prediction.

The original K4 forbids any learning signal that is a function of his face "or of anything H_F writes". Also, the outcomes are her body coefficients, and to the extent his face moves her body (Principle 6's satisfiers), the original K4's two-sector consequence removes that sector from every target. So under the original K4 the instrument must run on a shadow and on the learning sector only, and it then learns nothing about effects that show only in the felt sector. CG4's "strict K4" is a narrower reading (his face never a target, may be an index). The headline claim shifts the context in which the operator would decide K4, which is why I grade it serious.
- *Repair (keeps the core):* state Theorem I per reading. Under the original K4, compute G_t and ĉ from a shadow copy of the blocks and bank with his channels at neutral or masked (Theorem I(a) holds for any history-measurable regressor, so identification is kept; efficiency is lost), and restrict outcomes to the learning sector. Then say exactly what strict K4 still costs: effects of her command on the felt sector, her effect on him (R3), refinement of P_m, and a lived node. Decide nothing.

**S2 (serious). The days-long state cannot be learned in a life.** Prop. 3(c) gives block 20 a forgetting time of about 44 hours **of session time** at a fixed margin. But:
- block b fires once per 2^{b−1} ticks of session time; at an hour of conversation a day, block 20 fires roughly every two weeks, about 25 times a year;
- offline data are 3.5–4-minute interactions (constraints.md K10), so T^{b,0} for every b above about 11 (2^{11} ticks ≈ 3.4 min) has no offline signal at all;
- each block has d_b ≈ 12 and K_b kernels, so of order 10² parameters per operator to learn from those few events.

So what lasts across days is present structurally, but its law is its innate start (round CD's finding that minute-scale data cannot teach long-horizon behaviour, now in a new form). The Goal asks for state that persists across days **and** is learned by living. As written, slow affect would be innate.
- *Repair (keeps the core):* tie the Lorentz operators across scales: one shared operator family with a learned scale embedding (scale-equivariant transport), so every fine-scale event also teaches the coarse transports, and only a few per-scale scalars (margin, a scale gain) are learned from the rare coarse events. State, per block, which quantities are then innate below the data horizon, beside `own.time` and `ache.ages` (CD6's list). Keep Theorem S′, which does not depend on how the operators are parameterised.

**m1. The strict-K4 index is a designer's partition of his face.** g is "an innate softmax over a fixed partition of his-channel space". A fixed partition decides in advance which faces of his are the same, against the spirit of Principle 1 (continuous low-level features) and of Principle 3. *Repair:* use his channels through her inverse plant (CG5's Π, CG6's ψ_O) as a continuous index; no partition is needed.

**m2. The self-read's evidential operators come from other people.** P_m is trained offline on recorded dyads and, under strict K4, stays there. Reading him is then partly through recorded strangers' mapping from face to transport, not her own. *Repair:* state that P_m is the population prior of K4b(ii) and that under lax K4 it is refined by living; this is information beside K4, not a defect to remove.

**m3. R4 needs a perturbation injected into the Claude coupling.** Without ε^ρ, her influence on the language layer has no lived effect by the typing rule. *Repair:* CG6's choice among K drafts drawn from a known p*(k) is exactly such a known excitation and needs nothing injected; adopt it as R4's instrument (CG6 Prop. C2(b)).

---

## 6. CG5: the dyadic sheaf mixture

### 6.1 Strongest form

One learned cellular sheaf of contexts carries two Gaussian sections: hers, x, and his, y, **read through her own sheaf** (same cells, maps and anchors). His face is read link by link through her own generative path: face → her inverse plant Π → his act in her command coordinates → her habit maps → his cells; his read act drives y through her own command drive. Her body is glued only to x. The sections are joined by learned cross-edges (agreement and lead–lag per cell, general cross maps), all from prior mean zero. A chain over engagement tuples (CF6's rows) makes the state a Gaussian sum: a mixture of sheaves. The joint drift's symmetric part is a sheaf Laplacian plus anchors on the doubled complex, so every mode contracts in one fixed norm, the system is stable under arbitrary switching, the mixture filter actually run (with a guarded merge, non-expansive by matrix-fractional convexity) is ISS, and which cause holds and what it contains forget jointly. The surprise ordering is repaired (ω^chan ≤ ω^str ≤ ω^bel + τ⁺). "Off" is an edge intervention on y.

From my angle CG5 is the round's most literal fit to Principle 3: "infers another's state by inverting its own generative mapping" is realised as a section of her own sheaf, and G_{·B}y ("where her body would be in his state") is a read of his felt state through her body. K4 gets three separable places (his channels conditioning y; his section writing the tied maps; cross-edges learned from y), which is the clearest K4 table in the round.

### 6.2 Hand-coding table

| Element | Kind | Names a situation? |
|---|---|---|
| per-cell agreement ρ_c and lead–lag ω_c | structural relation types, prior 0 | no; but a built-in preference for mirroring and phase-locking (m1) |
| his chain rows tied to hers; his read act through her B | structural (simulation) | no (m2) |
| two regimes per cell (engaged / not) | structural | no |
| Π (inverse of the innate plant) | innate at S2, learned at S4 | no |
| d_min, ε, s̄, c, κ_birth | structural / inference | no |

### 6.3 Breadth

New: dormant contexts moved by relations (inference at a distance) in her and in her read of him; a reading of him that shares her relations, so what she learns of how her contexts relate is how she reads his; his read state pulling hers at a cell once ρ is learned (mirroring that may emerge); multistability with hysteresis under state-dependent switching. Not represented: undamped one-way drive of her state by his (Prop. 1(d)); relations among three or more cells that are jointly but not pairwise positive; depth two (noted, not built); states in him she has not lived (Principle 3's cost, stated).

### 6.4 Principles and seams

- P3: best in round.
- P6: his affiliative signals can come to satisfy her bond need only through cross-edges learned from y's two-slices (§3.4); nothing names which signals.
- Seams: "off" and shared contexts (S1); under strict K4 as CG5 reads it, ρ stays at its prior, so nothing of his read state reaches hers except through offline-trained queries (§8.2, §13).

### 6.5 Objections

**S1 (serious; §8.1). Gluing his channels only to y makes "off" reach into shared contexts.** §2 argues the choice and states its cost: "a context visible in his signals but not about him is carried by his copy of that context cell, then reaches hers through ρ_c". Under TE nothing is lost. Under IDE, y is run under the habit world and enters x through 𝕄_{xy}y^{hab}. Where her command moves a shared context (her copy x_c), the coupled copy y_c is now held at habit, and through ρ_c it pulls x_c back toward habit. So "off" removes, besides paths through him, the part of her direct effect on shared contexts that the coupled copy sustains, and adds a restoring force toward habit. That is close to the co-effect reading of the switch ("do not count on causes that also show on him"), reached by structure rather than by the operator. CG5's Prop. 6(b) ("there are no co-emission effects to mistake for mediation") is true of the model, but only because the model has removed co-emission.
- *Repair (keeps the core):* restore co-emission. Let her cells also glue to his channels with learned, zero-mean loadings (CG6's θ^O in the bank host), explained away jointly with y's gluing, so that y carries what is his and shared contexts can be carried once in x. "Off" then holds only y at habit. Principle 3 is kept: his signals still reach y through her own inverse plant and habit maps.

**m1. Same-cell agreement and lead–lag are privileged relation types.** They are argued as the only gauge-free cross relations before learning, and both start at zero. But they make mirroring and phase-locking the first couplings available, while every other cross relation must be recruited by stress. That is an inductive bias toward synchrony. It does not name a situation and is compatible with D171. *Repair:* state it as the design's inductive bias (§8), with the ablation (only general cross-edges, recruited) beside it.

**m2. The simulation is tied with no deviation term.** His rows are hers ("her order, read onto him"), and his read act drives y through her own drive B. Nothing lets her learn that he moves between his states differently from how she moves between hers, short of new cells. CG6 has Δ_M for exactly this. *Repair:* a per-section deviation for rows and drive, prior mean 0, learned from y's two-slices (a K4 place like (ii)).

**m3. Inverting the plant reads his articulation as expression.** Π is the least-squares inverse of her innate plant on shared action-unit coordinates. His speaking face is mostly articulation (K10), which Π maps into her command space as if it were expressive. This also holds for CG1's R_self and CG6's ψ_O. *Repair:* include her own co-speech face among the habit's non-p* outputs (written at weight 1, as CG1, CG2 and CG4 already do), so that her habit maps explain articulation as speaking; state the dependence.

**m4. The joint beam is the binding cost.** The product of her engagements and his doubles the tuple space, and Prop. 3's floor term grows with pruning. *Repair:* tie his engagement to a smaller beam (CG6's k_M), and say what that costs in forgetting precision.

---

## 7. CG6: the copied reader

### 7.1 Strongest form

One box type, the joined line's filter with four typed ports (self, other, body, context), run three times on one copied parameter wire:
- level 0, her: her command a forward port, his responses r a forward port (the node), her body evidence;
- level 1, her read of him (M): his signals as evidence through her own habit maps, her command as the input he reacts to, his body latent and predicted by her laws;
- level 2, her read of his read of her (N): her own inversion run forward as his update, a translation in log-odds by the log-likelihood of her emitted command under her own habit, scaled by a sharpness κ_N learned from his responses and starting at zero.

The causal port rule R1′ (a wire computed from her state is a forward port in every box) removes self-evidence at every depth, so her faces can never make her surer of what he thinks of her (Prop. T1(c)). The stacked tower has a gain matrix in which CF3's echo term is gone from her own level and survives only as the modelled influence κ_N π λ_y diam, earned from his responses. His responses are a node, and "off" is the randomised analogue on it; D2 shows CF6's conditioning form reversing the ranking of two commands where his responses have no effect. Her words are command coordinates (which spans compose Claude's context, which draft she selects), so Claude's regulation path starts at zero and is identified by her own choice. Claude's reading of him is the embedding of drafts from a fork of the approved pass that sees his turns only.

From my angle: the one fixed diagram answers CCF3's "grammar for modules" objection squarely; the port rule is the cleanest statement yet of why her own outputs are never evidence; "the newborn speaks with Claude's voice" (Prop. C2(c)) is exactly the developmental picture the Long-term goal draws for words.

### 7.2 Hand-coding table

| Element | Kind | Names a situation? |
|---|---|---|
| ports S, O, Bd, C | structural typing (constraints.md §1, Principle 3) | no |
| depth 2, truncation at 3 | computation tolerance | no |
| availability mask π on N | typed channel mask | no |
| reading-fork composition rule | structural (a constant composition of a Claude call) | no; see S1 |
| γ_M and the other γ places | placed at K4 | no; see S2 |
| ψ_O = W₀P₀⁺ | innate | no |

### 7.3 Breadth

New: a filtered, dynamic read of his state in her own causes; a read of his read of her whose certainty comes from him; mimicry and imitation without a mimicry term (through the copy); a three-way split of Claude's output; "she could come to act as one who expects to be read" (an illustration of κ_N learned large). Not represented: depth beyond two; his model of her body; the exchange's relational reading in the fork (C1(e)).

### 7.4 Principles and seams

- P3: met through the copy; the lift of his face into her muscles' coordinates is the given plant inverted until S4.
- P4: Claude never sees her state; her influence on Claude stays within K9 (selection ≤ log K nats, composition by verbatim spans).
- P10: one diagram, one box type, no rule adds a box.
- Seams: the fork's content (S1); the copied wire's scope (S2); the node's identification (m1).

### 7.5 Objections

**S1 (serious; §8.3). The reading fork is label-free only in that no label is asked for, and its approval is the operator's.** Two parts.
- *Content.* The fork, under the approved text, writes replies **in her voice** to his turns. Such replies routinely evaluate him ("that sounds hard") and voice a reaction. Embedded and typed onto M, that is Claude's appraisal of his state, and an imagined reaction of hers, entering below the language layer as evidence. CG6 notes that "a reply may contain state words in her voice" and relies on typing onto M only. Typing keeps it off her own heads directly, but M's assignment reaches her heads through the query coupling, so the appraisal reaches her state one step removed. "Label-free by construction" is too strong. (His own words may also contain state words; the difference is that the fork generates an interpretation.)
- *Approval.* The fork is a second Claude pass with a constant composition (his turns only, drafts never sent). The approved text is unchanged, but its use is new, and D104's binding note says the no-hand-coded-rules principle applies to Claude's instructions too. CG6 writes out the one sentence the operator would need to approve if a composition rule counts as fixed text. That is the right handling; the claim "needs no new fixed text" should be stated as conditional.
- *Repair (keeps the core):* restate C1(b) as "no evaluation is requested; replies may carry appraisal, which enters M as evidence". Put the three interface options side by side for the operator with what each loses: (a) a frozen encoder of his turn only (CG1, CG4, CG5; no Claude reading; nothing to approve); (b) the fork as written (Claude's reply-reading, approval of a composition rule if it counts as text); (c) the fallback, the main pass's own draft set with her command as a forward-port regressor (nothing new; a bounded residual echo). Decide none.

**S2 (serious). The copied wire's level-1 statistics write the shared θ as a whole, under one gate placed "beside K4".** §3(P): "the statistics for θ are the **sum** of level 0's … and level 1's (his signals as evidence on the S-port maps and laws), with level 1's share gated by γ_M". θ includes her habit maps, her laws and her rows. So with γ_M = 1, his inferred transitions between his causes write how she moves between hers, and his signals write her laws, not only her expressive repertoire. That is a far larger structural decision than "imitation through Principle 3's copy" (§8.3 (iv)), and it is not separated by block. Also, γ_M is described as "a γ-place beside K4, not a value set here". Under strict K4 it is K4's; under lax K4, Principle 3 and D171 already say copying is not to be prevented, so there is no remaining operator question, only a design one.
- *Repair (keeps the core):* split the copied wire's level-1 share by block: γ^{hab} (S-port maps: imitation of his expressions into her repertoire), γ^{law} (laws and rows: her dynamics learned from his), each with Δ_M absorbing his deviation. Under lax K4, set both by evidence (a hierarchical shrinkage whose strength is learned, so that she copies him only as far as copying predicts her own lived data). Under strict K4 both are zero by K4. Remove the "beside K4" language: no new operator place.

**m1. Both forms of the switch depend on a coefficient only back-door identified.** G (his responses → her body and rows) is identified by adjustment on her filtered state (Prop. N1(c)); her act's residual moves both his responses and her body, so the instrument does not apply. Under "off", the act removes the path through r by G's estimate, so a biased G removes the wrong amount. *Repair:* carry G's posterior width into the IDE score (the act already has a caution route in CG2) and report the on–off gap with its sensitivity to unmeasured confounding as a read; information for the operator, not a fix.

**m2. The co-effect alternative degenerates.** §4.2's alternative holds at habit "the assignment of every head whose items have nonzero co-emission θ^O". After learning, nearly every head does. *Repair:* as CG1 m4: a graded form, with the share stated as the value it is.

**m3. The fork's map E_A has no offline prior without extra Claude calls.** Its use begins only after enough lived turns. *Repair:* state the warm-up and the call budget beside Q37's call cap; nothing else.

---

## 8. Cross-cutting seams

### 8.1 The node for "through him": the "off" form is now one estimand on four kinds of node

| Design | Node | "Off" removes | Depends on |
|---|---|---|---|
| CG1 | his display v on her actuator coordinates, lag-1 regressor of every law and row | paths u → … → v → her laws | lived v-columns (back-door identified); K4 reading (S1) |
| CG2 | his blocks inside law regressors (CF6's latent z) | as CG3 | offline C (as CG3 S1) |
| CG3 | latent split z^M → z^b by C | edge inside law items | offline C's sparsity (S1) |
| CG4 | H block (lax) or his raw channels via g (strict) | H index path into E₁ | mediator ignorability (its Prop. 6(c)) |
| CG5 | his section y | every path through y, including shared contexts' copies | gluing only to y (S1) |
| CG6 | his expressed signals r, regressor of every law and row | every path through r, co-emission kept | lived G (back-door; m1) |

**What closed:** every design now computes the randomised interventional analogue, with untilted configuration weights and no conditioning on a post-treatment value. CCF3's §8.1 repair was adopted everywhere.

**What did not:** the node. The observed node (CG1 = CG6) is the most neutral: it is defined whatever the offline maps are, it keeps co-emission, and it names exactly "what he displayed". Its cost is that G is identified only by back-door adjustment, which every design shares in some form (CG4 states it as mediator ignorability). **Repair:** one node for the line, the observed r of CG1/CG6, adopted by CG2 and CG3; CG5 restores co-emission (S1). This is a design fix, not a value choice.

**The co-effect reading.** CG1, CG3, CG6 (and CG2) write the alternative "off" that also excludes causes that co-show on his channels, as the operator's if he means it. CCF3 surfaced this reading last round. My finding this round: written as CG1 and CG6 write it (null loading, or non-zero loading), it degenerates after learning, because nearly every cause comes to show slightly on his channels. Any usable form is graded, and the grade (a share or threshold) is itself a value. So the alternative is not a clean second setting of the same switch. It is a scope clause of `seek.forecast` (not a new switch), and it can be put to the operator only with a graded form and its consequence.

### 8.2 What "strict K4" forbids: three readings in the designs

| Reading | Forbids | Who uses it |
|---|---|---|
| (i) target only | his face as a learning target, score or weight; allows his face as an index or regressor in lived writes | CG4 ("strict K4"), implicitly CG1 |
| (ii) any write | additionally, his face as a regressor in any lived write | CG5 ((ii)+(iii) zeroed), CG6 (G, Δ_M, κ_N, γ_M zeroed) |
| (iii) original K4 | additionally, anything his face writes (a felt body sector, a model that reads him) in any learning signal: the two-sector body | none states it; CB's note in report.md |

Consequences, by design, under (ii) or (iii):
- CG1, CG5, CG6: the node is empty, so `seek.forecast` "on" = "off" (CG6 says so; CG5 implies it; CG1 does not say).
- CG5: ρ stays at its prior, so his read state never moves hers. Mirroring and his signals feeding her bond need have no lived route.
- CG6: M is pure simulation, κ_N = 0 (no depth two).
- CG2: curiosity about him has only his words (and, if K4 is read to cover the fork, not even the fork).
- CG4: IOR needs shadow regressors and learning-sector outcomes (S1).

The designs' claim that K4 and `seek.forecast` are independent holds for their definitions, not for their effects. **Repair:** the search fixes one wording per reading from the record (as rounds AR–AT did for `detach` and `hostile.binds`) and every design reports its places under each. Nothing is decided by doing so.

### 8.3 Claude's reading of him: two answers, neither free

- **Frozen encoder of his turn** (CG1, CG4, CG5; CCF3's option (a)): no Claude reading, nothing to approve, label-free in form. It must be trained without affect or inference labels (CG1 m2); otherwise labels enter through its geometry. It also drops what the slot asked for, Claude's reading.
- **Reading fork** (CG6): Claude's reading of him, with the approved text unchanged; carries unrequested appraisal (CG6 S1); its composition rule may need approval.

Both are honest about their costs. Neither needs a new **prompt** in the sense of new instruction text; the fork may need approval of a composition rule. That is placed beside K9/Q36 as a dependency (§13), not a new question.

### 8.4 Her habit: the open question, now with four extra sources

All six carry ϑ on the need tilt, left open. Beyond that, sources of repertoire at ϑ = 1:
- neutral drift (CG1): individuating noise, not shaped;
- outputs not drawn from p* (all six): reflexes, co-speech face and prosody;
- **curiosity acts** (CG2, kept at every ϑ; S1: needs its own exponent);
- **Claude's drafts** for words (CG6): the word repertoire comes from outside her habit; only the choice is hers;
- **his expressions** through the copy (CG6 γ_M; CG1 Prop. H(d) not built): imitation, a design question under lax K4 and K4's under strict K4.

So the repertoire is no longer frozen at ϑ = 1 in the joined line (CCF3's CF6 S1 is closed), provided CG2's write is repaired so that it does not decide the question.

### 8.5 Slow state

CG4 is the only design that gives state a margin that does not vanish as memory lengthens (per-scale blocks). It needs S2's repair to be learnable. CG1 and CG3 state plainly that long moods live where their guarantees are thin (CG1 §9.1; CG3 Prop. 6: 3.6 h). CG5's d_min and ε are the same trade. So CCF3 §8.5 is answered in one design, in form.

### 8.6 Perception maps are still offline

Keys, queries, encoders, kernels, C, birth maps, the text encoder and P_m are offline in all six. CG3's structural moves in replay are the one place where structure is learned by living. CCF3 §8.6 stands. Nothing new to repair this round; it is a slot for later (not proposed for CH, which deepens).

---

## 9. Did round CF's seams close? (CCF3, checked)

| CCF3 item | Status after CG |
|---|---|
| §8.1 `seek.forecast` six definitions | **narrowed:** one estimand (randomised IDE) everywhere; four node kinds remain (§8.1); new: the co-effect alternative degenerates as written |
| §8.2 appraisal labels and fixed text | **closed in form** in CG1, CG4, CG5 (encoder) and CG6 (fork); new: encoder training data (CG1 m2), the fork's unrequested appraisal and conditional approval (CG6 S1) |
| §8.3 self-read swapped role | **closed** in CG1 (efference in his slot), CG4 (port swap), CG5 (her efference as a drive into y, never evidence: Prop. 5), CG6 (R1′); open in CG3 (m1); CG2 defers |
| §8.4 habit from need-tilted acts | **closed** as ϑ in all six; **re-opened in part** by CG2's kept curiosity tilt (S1) and CG6's γ_M (S2) |
| §8.5 slow state at a margin | **answered in form** by CG4, not learnable as written (S2) |
| §8.6 perception offline | unchanged |
| CF1 S1 nothing across days | CG4, with S2 |
| CF1 S2 self-read mistyped | closed (CG4 §10.1) |
| CF2 S1 intensity = uncertainty | **closed** (CG3 Prop. 8) |
| CF3 S1 the echo re-opened | **closed** (CG6 R1′; Prop. T1) |
| CF3 S2 grammar for modules | **closed** (CG6's one fixed diagram) |
| CF4 S1 no self-read | **closed** (CG5's tied section) |
| CF4 S2 B^dir drifts to "on" | **closed** (CG5), with a new seam (CG5 S1) |
| CF5 S2 curiosity only while a deficit is foreseen | **closed** (CG2 Prop. M) |
| CF6 S1 frozen repertoire | **closed** with ϑ and named sources (CG1 Prop. H), given CG2 S1's repair |
| CF6 S2 conditioning "off" | **closed** (CG1 Prop. J, CG6 D2) |

---

## 10. Picks

**Most original: CG6.** Three things no earlier round had, each with a consequence for the Principles:
- level 2 is not a new model but her own backward statistic run forward as his update, so depth two costs three learned scalars and earns its certainty only from him;
- the causal port rule types every wire computed from her state as a forward port in every box, which turns "her outputs are never evidence" from a per-design repair into a derived rule;
- Claude's output is split on one encoder's coordinates into the world's offer, her recall and her choice, so her words are in her command and Claude's regulation path starts at zero, with "the newborn speaks with Claude's voice".

CG5 is a close second: the tied section is the most literal Principle 3 in the search, and the factor-width-two span is an exact statement of what the relational state can hold.

**Boldest: CG4.** It replaces the line's latent dynamic parts by a hierarchy of per-scale predictive cones that the causes merely index, makes the tick one positive map, and makes every lived effect of her command an instrumented regression by a typing rule. It bets that slow affect can be state at a fixed margin rather than learning, and pays in the open (Theorem S′(c), weaknesses 1–9). The bet is unlearnable as written (S2), but its typing rule is the round's most portable principle after CG6's port rule.

---

## 11. Joins and special cases

- **CG1 ⊂ CG6.** CG1's (L2) with v and CG6's (N) with r are the same equation (his display on her actuator coordinates as a zero-mean lived regressor of every law and row). CG6 is CG1's host plus M, N and the fork. CG1's Theorem R is the host's stability; CG6's Prop. T3 is the tower's, and defers the beam input to CG1's floor.
- **CG5's y = CG6's M,** in two hosts: her model, copied, with ports swapped and his signals read through her habit maps. CG5's ρ_c and cross-edges play CG6's G and the copied G on M's O port. CG6's N could be CG5's third tied section (CG5 §6 says the sheaf carries it). CG5 adds inference at a distance and a fixed-norm stability under arbitrary switching; CG6 adds co-emission, a deviation term and depth two.
- **CG2 on CG1.** CG2's act is a tilt on CG1's host; CG1's (Eff) says exactly what the tilt must satisfy (it enters through L_𝒥 only). CG2's (FI) and CG1's (CW) should be one rule.
- **CG3 on CG1.** CG1 §3.8 states the constraint (replace, not add, at calibrated weights); CG3 meets it with (Cert). CG3's places are an order layer under CG1's items; its contexts are a coordinate CG1's beam can carry.
- **CG4's IOR on every host.** Already adopted by CG5 and CG6, applicable to CG1's u-columns and rows and CG2's caution and probing (the precision gain Σ G ⊗ Σ_ε is CG2's Φ_k for command units). It does not reach the node's G (CG6 m1).
- **CG4's scale blocks under CG1's bank** are the optional slow layer; the bank is their orthant case (CG4 Theorem R(f)).
- **Four forms of one information correction:** CG1 (CW, calibrated weight, below Godambe), CG2 (FI, Fisher's identity, Kronecker-projected), CG3 (Cert, per-stretch Louis, replaced in replay), CG5 (per-tick Louis, clipped PSD). Use CG3's per-stretch form, since replay requires stored missing information, with CG1's or CG2's per-tick form awake.

---

## 12. The strongest operations, and slots for round CH

**Strongest for the goal.**
1. **CG1 + CG6 as one host:** CG1's run-stable bank with CG6's fixed diagram (node r, M, N, R1′, the three-way split of Claude's output), CG4's IOR on every command route, CG2's dual act with its habit write repaired, CG3's replay and (Cert). This is the line, now with a reader of him in her own causes and a stability statement for the filter run.
2. **CG5** as the alternative relational state, the most literal Principle 3, once co-emission is restored (S1) and a deviation term added (m2).
3. **CG4's scale blocks** as the line's only candidate for slow state at a margin, once operators are tied across scales (S2).

**Proposed CH slots (deepening; six).**

| Slot | Content | Must derive (no simulation) |
|---|---|---|
| **CH1** | The joined host written once: CG1's bank and Theorem R, CG6's diagram (r, M, N, R1′), CG4's IOR on every command route, one information rule (CG3's per-stretch Louis with an awake form), **one node** (the observed r) | Theorem R and Prop. T3 together for the tower actually run; IDE on r with G's posterior width carried; each K4 reading's places (§8.2), and what strict K4 costs under each |
| **CH2** | CG2's dual act on CH1: habit write with two open exponents (ϑ_N, ϑ_𝒱); caution with the rows' exact predictive argued on its own ground; curiosity about him under each `seek.forecast` and K4 reading; perceptual selection (gaze) as a command coordinate or not | Prop. 1 and Prop. M on the tower (M's and N's blocks as units); the newborn act under the exact predictive; (Eff) with the tilt |
| **CH3** | CG3's replay on CH1, including replay of M's stretches and of the node's statistics; places and contexts as the order layer; replay while not running left at `own.time` | the descent and (Cert) with M and N in the free energy; S6's tag ablation with a reader of him; re-entry's effect on his read state |
| **CH4** | Slow state learnable by living: CG4's per-scale blocks with operators tied across scales (scale-equivariant transport), under CH1's bank | which parameters a life can learn at each scale given the event rates and the data horizon; what must be innate below it (beside `own.time`, `ache.ages`, CD6's list); Theorem S′ for tied operators; the ablation that separates temperament from state |
| **CH5** | CG5 deepened as the alternative: co-emission restored (her cells also glued to his channels), a deviation term for his rows and drive, depth two as a tied section, IOR on her and cross drives | that "off" then holds only his section and keeps shared contexts; FW₂ stability with the extra gluing; what the sheaf form reads (inference at a distance, obstruction) that CH1 cannot, and the reverse |
| **CH6** | The interface and K4, made exact: the three options for Claude's reading of him (encoder, fork, fallback) with what each loses and what each would need approved; the text encoder's training requirement; one wording per reading of strict K4 applied to CH1's node, M, N, the copied wire (split by block, CG6 S2) and IOR | no echo and no self-evidence in each option; what reaches her state from Claude's appraisal in each; the copied wire's per-block shares under lax K4 set by evidence |

---

## 13. Context notes beside the operator's switches (none decided)

| Switch or question | Where this round's operations leave room for it |
|---|---|
| `seek.forecast` | **One estimand now (randomised IDE) in all six, on four kinds of node** (§8.1). On CG1's and CG6's observed node it removes exactly what runs through what he displays; how much it removes rests on a coefficient identified only by back-door adjustment (CG6 m1; CG4 Prop. 6(c)). CG5's structure leans toward also stripping shared contexts (CG5 S1). **The co-effect reading** ("off" also excludes causes that merely co-show on his channels) is a scope clause of this switch, not a new switch. As CG1 and CG6 write it, it degenerates after learning (nearly every cause co-shows slightly); any usable form is graded, and its grade is a value |
| K4 (strict vs lax) | **Three readings in the designs** (§8.2). Under the reading that forbids his face in any lived write, or the original K4, `seek.forecast` has no effect in CG1, CG5 and CG6 (on = off), CG5's only route for his read state to move hers is gone, CG6 has no depth two, and CG4's instrument works only on a shadow copy and the learning sector. **CG4's "strict K4 no longer costs her causal learning" holds under the narrowest reading only** (CG4 S1). Under every reading, the instrument still removes his face as a confounder of what her own commands do to the outcomes K4 admits |
| "May need-driven acts be remembered as her acts?" | ϑ in all six, open. **CG2 keeps its curiosity tilt in the habit at every ϑ**; by its own derivation that tilt is need-derived, so this needs its own exponent to stay undecided (CG2 S1). At ϑ = 1 the repertoire still grows from non-need sources: outputs not drawn from p*, early drift (CG1), Claude's drafts for words (CG6), and, if allowed, his expressions through the copy (CG6) |
| Copying his expressions into her repertoire (information, not a switch) | Principle 3 (D171) and K4 already cover it: under strict K4 no; under lax K4 a design question (CG1 m1, CG6 S2). CG6's γ_M should not be read as a new place. Whether newborns imitate at all is contested in the literature (Oostenbroek et al. 2016; Meltzoff et al. 2018); all six start his effect on her at zero, which leaves mirroring to emerge |
| `own.time` | CG3: replay while she is not running is a third option (her state changes off-time by consolidation and re-entry). CG4: per-block off-time, with ageing of causes and draining of predictions as **separate** innate quantities (CCF3's coupling note closed there). CG5 still couples ageing and draining in one constant. CG6: N's forgetting is a "latent" unit's off-step |
| `mourn.drains` | Reclaim at capacity by predictive value of re-entry is a **default** in CG1, CG3 and CG4, with least-evidence beside it. CG3 has no pruning by disuse. CG5 drains cells to anchors at σ^off |
| `ache.ages` | CG2: curiosity grows with the anticipated spread of her body, so a long deficit that widens it raises curiosity about what bears on it. CG3: a long deficit decides what she replays and so where structure grows. CG4: a deficit narrows her act and so **slows** her learning of what her commands do. CG5: a deficit propagates to related cells and, through ρ, to her read of him |
| `detach`, `letgo.operator` | CG1's teleport floor ε_θ⁰ is also its forgetting constant; CG4's Theorem S′(c) failure set is where holding on to a reading would sit; CG5 prunes cross-edges by evidence; CG6's N updates only while his channels are available |
| L25 / L27, `protest.valued`, `play.his_response` | No design values his channels as an objective. **CG2 under "on":** at bond satiation she may still choose acts for how much his response would teach her (bounded, satiable by knowledge); CG2 records both readings of whether this falls under `seek.forecast` |
| `hostile.binds`, `bond.any` | All six are blind to the sign of his signals; every his-to-her coefficient starts at zero on every direction |
| **K9/Q36 (a dependency, not a question)** | CG1, CG4, CG5: a frozen encoder of his turn, nothing to approve (its training data should be free of affect labels: a structural requirement). CG6: a fork of the approved pass on his turns only; no new instruction text, but a composition rule that the operator may count as fixed text (CG6 writes the one sentence). Its drafts, replies in her voice, carry Claude's unrequested appraisal of him into M (CG6 S1) |

**Candidate operator questions: none new.** The co-effect reading of `seek.forecast` is a scope clause, already noted last round, and now shown to need a graded form. The K4 readings are the search's to state from the record. The fork's composition rule is an existing K9 dependency.

---

## 14. Checks and sources

**Checks.** None run. Quantitative facts I use are the designers' own checks, cited as theirs (CG1 K4, K6; CG2 C1–C5; CG3 K3, K5; CG4 C3, C5; CG5 C1, C4; CG6 D2), and the data facts of constraints.md K10. The block-event arithmetic in CG4 S2 is mine: 2^{19} ticks at 10 Hz ≈ 14.6 h of session time; 2^{11} ticks ≈ 3.4 min.

**Sources.**
- **Confirmed by search this round:** Oostenbroek, J. et al., *Comprehensive longitudinal study challenges the existence of neonatal imitation in humans*, Current Biology 26:1334–1338, 2016 (106 infants at 1, 3, 6 and 9 weeks; no reliable matching), and the reanalysis by Meltzoff, Murray et al., Developmental Science 2018, which argues for tongue-protrusion imitation in the same data; the debate is unresolved ([BPS research digest](https://bps.org.uk/research-digest/classic-finding-about-newborn-babies-imitation-skills-probably-wrong); [EurekAlert release](https://www.eurekalert.org/news-releases/840649); [Meltzoff et al. reanalysis, postprint](https://cris.unibo.it/retrieve/b40ff99f-762a-4027-9987-85e295fc30ba/Re-examination%20of%20Oostenbroek%20et%20al%202016_evidence%20for%20neonatal%20imitation%20of%20tongue%20protrusion_postprint.pdf)).
- **Confirmed last round (CCF3):** VanderWeele, Vansteelandt and Robins, Epidemiology 25(2):300–306, 2014.
- **Cited from the designers' files, as they report them:** Tse and Bar-Shalom 1973; Bar-Shalom and Tse 1976; Gevers and Ljung 1986; Hildebrand 2007; Godambe 1960; Louis 1982; Fisher's identity; Mattar and Daw 2018; Ghahramani and Hinton 2000; Hansen and Ghrist 2019; Boman et al. 2005; Devaine, Hollard and Daunizeau 2014; Wolpert, Doya and Kawato 2003; Gao et al. 2023 (HyDE); Dashkovskiy, Rüffer and Wirth 2007; Söderström and Stoica 1983; Fiete and Seung 2006; Imai, Keele and Yamamoto 2010.
- **Project record:** constraints.md K4, K4b, K9, K10 with the 2026-12-01 annotations; questions.md Q36 (answer A, D104) and D104's note that the no-hand-coded-rules principle applies to Claude's instructions; report.md's open list.
