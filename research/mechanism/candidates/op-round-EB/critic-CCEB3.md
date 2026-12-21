# Critic CCEB3: the goal and the principles (round EB)

Critic CCEB3, round EB, 2026-12-21. Angle: learned versus derived (a hand law hidden in a parametrisation, a training device or a discretisation counts), named situations or categories, breadth of what could emerge from Seamless and what is structurally impossible, fit to brief.md's Principles, honesty of ingredient provenance, and switch handling. Standing checklist for every design: K4, ϑ_N, `own.time` / `mourn.drains`, the round-AB singular evening, nothing decided, no fixed Claude text.

Read: op-round-EB/00-brief.md; problem-core-operation.md (the 2026-12-13 decision and the operator decision of 2026-12-21); brief.md (Goal, Principles); report.md's summary, open-questions list and Report 126; EA1–EA3 and critic-CCEA1..3; the X-file entries spot-checked in §8; EB1–EB6 in full. No git, no data, no training, no simulation, and no private check: every argument below is written out in the text.

## Summary

| | Equations | Against its EA parent | Out? | Serious | Minor |
|---|---|---|---|---|---|
| **EB1** elastoplastic map made exact | 3 lines, 3 assignments | **Shorter** than EA3 under the strict count (4 assignments → 3; clip + shrink → clip). About the same in symbols | No | 2 | 5 |
| **EB2** store of lived futures, recomputed | 3 lines | **Longer** than EA2: line (1) grows from about 88 to 164 symbols, about +32 % for lines (1)+(3), as the designer reports. The only operation in the round whose main lines got longer | No | 2 | 6 |
| **EB3** map of lived futures | 3 lines, 3 assignments | **Shorter** than EA3 (4 → 3 assignments). About as long as EA2 and less dense (no five-operation set line) | No | 2 | 5 |
| **EB4** store and map joined by learned replay | 3 lines, 3 assignments | **Shorter** than either parent taken alone: EA2's present-state line and EA3's elastic half are both gone, and the join of two parents still fits in three | No | 2 | 5 |
| **EB5** two-seat SSM with a plastic surprise map | 3 lines | **Longer** than EA1 by about a quarter in characters (234 against 187, the designer's count). Lines (2) and (3) shorter; line (1) and the where-clauses longer | No | 2 | 4 |
| **EB6** shared harness and handles | Exempt (a specification; two loss formulas) | — | — | 2 | 4 |

- **No design names a situation, a behaviour or an emotion category in its mechanism.** I searched all six files for the vocabulary of the old line (leave, return, protest, repair as a behaviour, mourn, smile, escalation, co-regulation and others). Such words appear only as switch names, in prose about what training could reach (EB5's "escalation", "co-regulation"), or as the word "repair" for a critic's fix. No design builds a device for any of them.
- **No design proposes fixed text for Claude.** Every design names handles and decides none of `send_snippets`, K9, Q36 or K4.
- **K4 and ϑ_N are now configurations in every design**, trained across their range in EB1, EB3, EB5 and EB6, and on 25 % of streams in EB2. This closes the round-EA finding that all three decided K4 by construction.
- **Three checklist items still lean.** `own.time` and `mourn.drains` are merged into one row everywhere, and in three designs an absence answer is fixed by something other than a configuration: a discretisation order (EB1, EB3), a trained default of eight replays per gap (EB4), or a floor that is really an untrained shift (EB5). Fixed data clips sit at the singular evening (EB1, EB4, EB5). EB6's handle list leans on `seek.forecast`. Each has a repair below. **Nothing here decides a switch.**
- **Most promising: EB3. Boldest: EB4.** Training picks: **EB3, EB4, EB5**, with EB1 trained for free as EB3's nesting baseline and EB2's core claim covered by EB4's store-only nesting (§7).

## Standing checklist

| | K4 | ϑ_N | `own.time` / `mourn.drains` | Singular evening | Fixed Claude text | Anything decided? |
|---|---|---|---|---|---|---|
| EB1 | open: `his_write` s^• per channel group, sampled in training | open: `self_target_mix` | **leans**: one row for both; held elastic content is lost over a gap by the order of operations (EB1 S1) | open: `innovation_bound` c_δ sampled {∞, 4, 2}; **but** the ±6 SD data clip stays at c_δ = ∞ (G3) | none | no, after the repairs |
| EB2 | open: `K4_reading`, masked on 25 % of streams | open: `need_acts_stored` | one row for both (G1); learned δt_gap (G2) | open: `mass floor`; κ can learn → 0 | none | no |
| EB3 | open: `k4_write` sampled {0, ½, 1} | open: `need_acts_stored` | **leans**: as EB1 (EB3 S1); one row (G1); learned δt_gap (G2) | open: no cap | none | no, after the repair |
| EB4 | open: `K4_reading` | open: `need_acts_stored`, `self_values` ξ sampled | **leans**: replay while he is away is trained at 8 steps per gap (EB4 S1); one row (G1) | open; the ±5 SD clip (G3) | none | no, after the repair |
| EB5 | open: three readings sampled 0.5 / 0.3 / 0.2 | open | **leans**: ε is an additive, untrained shift described as a floor (EB5 S1) | open: ν learned, ν_min configured, "off" offered; ±8 SD guard (G3) | none | no, after the repair |
| EB6 | open: `k4_reading` sampled, `w_other_face`; his words not covered (m3) | `self_write` sampled | gap range trained only to 10 min (EB6 S2) | — | none | **leans on `seek.forecast`** in §7.2 (EB6 S1) |

---

## 0. Objections shared by several designs (counted once in each design's tally where marked)

### G1. `own.time` and `mourn.drains` are merged into one configuration row (minor in each; EB1–EB5)

Every design writes one `absence_clock` row "(`own.time`, `mourn.drains`)". The record keeps them apart:
- CCF3 found that one constant deciding both is a default to undo;
- CCI3 placed `mourn.drains` on "every memory and coefficient specific to him, at every level", which is narrower than how her whole state ages while he is away (`own.time`).

A single clock answers both at once: stopping it means nothing about him drains, and running it means everything ages.

**Repair (no new equation; two configuration rows):**
- `absence_clock` (own.time): which Δt the decays, ages and hazards see on gap steps (raw, warped, stopped). As written.
- `partner_drain` (mourn.drains): an extra decay factor applied on gap steps only to content specific to him. Each design already has the place:
  - EB1 and EB3: the per-partner plastic part of `partner_maps`;
  - EB2 and EB4: records and episodes tagged with the partner (a recorded field, like T_j);
  - EB5: W, which holds only surprise about him.
- Default: none. Neither row is set.

### G2. A learned gap length fits a fiction (minor; EB2, EB3, EB4, EB5)

Seamless does not record the order or the spacing of a session's interactions. A learned scalar δt_gap therefore learns one absence length for an order that the iterator invented, and every hazard, decay and transfer rate co-adapts to that one value. Live, the configured clock then sends the trained rates to gaps they never saw.

**Repair:** use EB6's sampled gap (a wide log-uniform range, see EB6 S2) with the gap flag and log δt as inputs, as EB1 already does (to 1 h). Keep "learned scalar" only as an arm. Report how much the carry gain depends on the sampled range.

### G3. Fixed data clips sit at the singular evening (minor; EB1, EB4, EB5)

- EB1 clips targets at F = 6 SD, EB4 at 5 SD, EB5 at 8 SD on z-scored inputs.
- These are written as data cleaning, and EB1 and EB4 use them in their boundedness arguments.
- But the round-AB question is whether one especially singular moment may be kept. CCL3 placed bounded influence beside it. A fixed clip is a bounded influence that no configuration removes: EB1's `innovation_bound` = ∞ and EB5's ν = ∞ ("off") still leave the clip in force.

**Repair:** make the clip level part of the existing `innovation_bound` / surprise-cap row (tracking-glitch level by default, ∞ allowed). Log the share of clipped entries per channel. Where boundedness needs a bound, use the configured one, or argue it from the decay alone (EB1 §4.5's leakage term already gives one).

### G4. Coded turn phase as an input (minor; EB2, EB6)

- EB1, EB3 and EB5 give turn phase as continuous live channels (`vad_live`, `stt_word_emits`). That is the CCEA3 EA3-m3 repair.
- EB2's p and EB6's κ_t bring back one-hots computed by hand from the live VAD: `who_live`, `floor_live` (the last sole speaker) and the seconds since the floor changed. They are causal and they are not emotion labels, so Principles 1 and 2 hold. But they are a hand-built theory of the exchange (what a "floor" is) fed into every entrant, and EB6 imposes them on the baselines too.

**Repair:** κ_t holds the continuous `vad_live` of both people plus a stated causal convolution over the last few seconds of them (learned). The coded live one-hots become an evaluation arm, and the offline ones stay T4 covariates only.

### G5. A write target is an input (minor; EB2, EB3)

- In EB2 the stored value Y_j, and in EB3 the write target Y, are computed **inside the live forward pass**. They are not only loss targets.
- Both include channels that exist only offline: EB2 includes `speech` and `word_onsets`; EB3's f includes a "speech share" that is also an encoder input.
- Live, those values must come from live streams. So what the store or map holds in training is not what it would hold live, and in EB3 the encoder also reads an offline stream.

**Repair:** values and write targets use only live-parity channels (`vad_live`, `stt_word_emits`). The offline `speech` and onsets remain loss-only targets. EB4 already does this: its values are face, head and voice only.

### What is no longer shared

Round EA's G1 (a forecaster is not yet her state) is answered in all five operations with no new equation:
- a bottleneck: VIB, a KL on the state, or EB6's shared code;
- turn phase given as input;
- the her-seat head named as a habit prior π₀, with the term that living rewrites named in each design (EB1 and EB3: M − W₀; EB2: the store; EB4: the store and W; EB5: W);
- valence claimed only through a future body port;
- affect reads defined on the operation's own quantities, never as fitted probes.

Round EA's G2 (no handle to Claude) is answered in all six. I do not count either again.

---

## 1. EB1, the elastoplastic map made exact

### Equation count
**3 lines, 3 assignments (M, S, the read). Shorter than EA3.**
- M̄_t, δ and U_t are named sub-expressions written inside line (1), the way QKᵀ is inside attention.
- The plastic part is implied (P = M − W₀ − S) and never assigned.
- The where-list is long (β has four factors), but each factor is a projection through a named primitive.

### Strongest form
- The size split is now defined. Sparse non-negative unit keys make entry (d, j) "body channel d after context slot j", so the elastic/plastic split is per association and not an artefact of a basis.
- The write is per second (ZOH). The seats cannot reflect (Σβ < 1).
- **κ lets the data choose, per association, between "size decides what lasts" and "count decides what lasts".** That was my EA objection, and it now stands as a pre-registered test: ablations (a)–(c), and the criterion that drops the split if they show nothing.
- Gated DeltaNet sits inside at two settings. A linear two-timescale model with transfer sits inside at a third, so "two lifetimes" is separated from "size decides".
- It is the cheapest entrant and has a chunkwise form.
- From my angle it is the cleanest trained operation in the round. Nothing in it presumes a situation, and every rate is a head of the context.

### Serious objections

**S1. The order of operations decides what is lost over an absence (`own.time`).**
- §4.6 says it plainly: at a long gap λ ≈ 0, so the transfer κλS ≈ 0, and "what was held but not consolidated before a gap is lost. That is a property of the discretisation."
- In the continuous two-rate system the design approximates (dS/dt = −(r_λ + r_κ)S, dP/dt = r_κ S − r_γ P), the same gap moves a fraction r_κ/(r_λ + r_κ − r_γ) of S into P.
- So whether held content consolidates or vanishes while he is away is fixed by where (1 − κ) and λ sit in line (2), not by the learned rates and not by the `absence_clock`. The effect is small at the initial rates (about 1 %) but can grow as large as the learned κ rate becomes relative to λ.

**Repair (no new line):**
- Use the exact ZOH of the linear 2 × 2 block that §7 already writes for the chunk form: T_t = exp(Δt · [[−r_γ, r_κ], [0, −(r_λ + r_κ)]]). It is a closed-form 2 × 2 matrix exponential, a where-list projection.
- Apply the clip after that exact step.
- Within a frame nothing changes to first order. Across a gap, what consolidates is then set by the learned rates and by the operator's clock.

**S2. Breadth: the map holds only next-frame associations.**
- The write target is f_t: the body 0.1 s after a context.
- Everything that lasts about a pair is therefore an association of a context with the next frame. Minute-scale expectation can only be extrapolated by the decoder from the read code.
- The Goal asks for a state that persists across turns and days. What persists here is how each context is followed in the next 100 ms.
- This is not a hand law, but it is the narrowest reach of the round.

**Repair:** EB3's delayed write is exactly this operation with the target replaced (EB1 §13 says so). Train EB1 as EB3's n_H = 1 nesting (§7), so the data decide whether the reach matters.

### Minor objections
- **m1. Provenance and the singular evening.** The bounded-influence factor min(1, c_δ/|δ|) is Huber's clip of influence. X3 B11, which EB1 cites, uses the Student-t weight and records (R91 CO4) that censoring, not clipping, keeps the step Bayes. EB1 says "Huber form, not Student-t", which is honest. **Repair:** use B11's form with ν learned per channel, as EB5 does, with "off" = ν → ∞; plus G3.
- **m2. `gamma_rate_bounds` is a "clamp in the γ head" during training, at values that are not stated.** Whatever range training uses is trained into the weights at the place of `own.time`. **Repair:** state that training uses no clamp (or a wide one), and that the operator's bounds apply live only, like ε in EB5 once repaired.
- **m3. Mirroring is learned, but nothing measures it.** One map, written by both seats, lets her manner drift toward his. The role bit in the encoder lets the keys of the two seats occupy disjoint slots, so how much drift happens is learned, not built in (Principle 3, D171). **Repair:** report the slot overlap between the seats' keys over a session as a label-free read, and add the ablation "seats forced into disjoint slots".
- **m4.** G1 (absence clock merged).
- **m5.** G3 (the 6-SD clip).

### Breadth
- **Can emerge:** partner- and context-specific associations that outlive a conversation; consolidation by size, by count, or both, chosen per association; drift of her manner toward his (learned, not fixed); contingency through the cross innovation.
- **Structurally impossible:** recall of one episode; minute-scale expectation in the state itself (S2); branches.

---

## 2. EB2, the store of lived futures, made trainable

### Equation count
**3 lines. Longer than EA2: about +32 % symbols in lines (1)+(3), all of it in line (1).**
- The designer reports this honestly and gives the cause: the read is written as three matrix products, the log-mass in closed form, and the value renormalised over the known part of the future.
- Line (3) carries a trailing definition of L̄. It is a named sub-expression (the bound of line (1)'s logit), not a fourth assignment.

### Strongest form
- Every lived moment is kept as a raw record, and **its key, precision, hazard, birth gate and recovery are recomputed under the current weights.** So what lasts learns from recalls at any age (∂ℓ/∂κ_j = −a_{j,t}). This is "learned, not derived" at its most literal: survival, use and sharpness have no rule, only gradient from later reads.
- Values reach 51 s and fill in as they are lived.
- The learned seat map A^○ removes the self-projection I objected to in EA2 (S1). Mirroring is now an identity start that training keeps or leaves.
- The read is bounded (mass can only fall, use stays below c̄), so no slot wins every read.
- Branches are kept per block.
- The handle to Claude (the words that followed the recalled moments) is the most literal "state changes what Claude sees" in the round, and still selection only.

### Serious objections

**S1. The main line got longer, against the direction of 2026-12-21.**
- The brief asks critics to check first whether a revision made the equations longer.
- EB2 is the only operation whose main lines grew. The growth is the expanded quadratic, which is implementation, written into the equation.

**Repair (same operation, shorter line):**
- Write the logit with the precision-weighted distance as a named primitive, −½‖q^s_t − k_j‖²_{π^s_t ⊙ Λ_j}.
- Name the age-dependent log-mass b_j(a) = log σ(g_j) + log w_j − κ_j a in the where-list.
- Leave the three matrix products to the pseudo-code, where they already are.
- Line (1) then returns to about EA2's length (the designer's 292-symbol variant, or shorter).

**S2. Breadth: nothing consolidates, and live capacity decides what survives.**
- What she keeps over weeks is at most N_max episodes. The rest is evicted by reachable logit.
- A regularity met a thousand times in small doses is kept only as many separate records competing for slots. It is never one association.
- Learning by living cannot form a general association beyond the store. θ is frozen live.
- This is what CCEA3 called structurally impossible in EA2. EB2 states it as a limit, which is honest, but it is a limit on the Goal (persistence across days) and not only on cost.
- A related point: the gates never saw capacity pressure, because training evicts nothing and live eviction starts at 4,096.

**Repair:** either declare EB2 the episodic half of EB4 (§7) and drop the claim of lasting association, or sample N_max in training as EB4 does ({∞, 4096, 512}), so that standing and hazard learn under the regime live capacity imposes. The first is the cleaner answer.

### Minor objections
- **m1. Fixed bounds on what a memory can become.** c̄ = 2 nats caps how much reading can strengthen a moment, the precision caps are 10, κ̄ is 1 s⁻¹, and mass can only fall with age. Each is a stability device, not a behavioural law. Together they still say by hand that no moment can grow in standing with time, and that reading strengthens it at most e² times. **Repair:** keep the caps, and make c̄ a learned scalar below a configured ceiling, so the data set how strongly use can count.
- **m2. The seat map A is a per-channel 2 × 2 mix.** His channel c can be read only against her channel c (and his own). The recalled components cannot learn, for example, that her head turn predicts his voice onset. **Repair:** A^s = diagonal 2 × 2 blocks + a low-rank cross-channel term UVᵀ (a projection), initialised at 0.
- **m3. Provenance: B13.** "Births at zero weight" (X3 B13: zero weight and zero slope, a ramp) is cited for log σ(g) ≤ 0, which is a learned birth mass, possibly near 1. That is not a zero-weight birth. **Repair:** cite it as "kin to".
- **m4.** G4 (coded turn one-hots in p).
- **m5.** G5 (offline speech and onsets in live values).
- **m6.** G1, G2.

### Breadth
- **Can emerge:** one-shot expectation out to 50 s; strengthening or habituation by use (sign learned); heavy-tailed retention (κ → 0 is reachable); reading him through her lived outcomes with a learned map; branches; completion of absent coordinates.
- **Structurally impossible:** a general association formed from many moments (S2); state-free retention, since everything lasting is an episode.

---

## 3. EB3, the map of lived futures

### Equation count
**3 lines, 3 assignments. Shorter than EA3; about as long as EA2 and less dense.**
- M̄_t is defined after a comma on line (1), and U_t is a named sub-expression, as in EB1.
- The delayed-key matrix K^r_t is data (keys recomputed from a ring), not an equation.
- The identity in "Honest count" (plastic part = shrink + ζ·clip) checks by substitution.

### Strongest form
- **Her state is literally her expectation of the next minute for both people, written from what actually followed.**
- One target tensor serves the loss (looking ahead, offline) and the write (causally, when a bin closes). The one new primitive is a delayed, per-row key in a fast-weight write.
- It is a successor-feature map written in the forward pass by Monte-Carlo targets, read in two seats, split elastically and plastically, with a learned leak.
- It nests EB1 (n_H = 1) and Gated DeltaNet with future values, so the decisive comparisons are inside it.
- It runs at fixed cost: 116 k numbers of map, about 5 M multiply-adds per frame.
- From this critic's angle it has the most of what the Principles ask, for the least derived structure:
  - expectation as the state (Long-term goal);
  - persistence that the loss can only reward by keeping something across conversations;
  - his future in her body's coordinates;
  - no named situation, and no hand rule on what lasts beyond the yield, which ζ and the nesting test.

### Serious objections

**S1. The same order-of-operations answer to `own.time` as EB1.**
- Line (2) applies the leak to clip(λS + U). At a long gap λ ≈ 0, so the plastic part gains nothing from what was held, and the elastic part is gone.
- In the continuous system, a fraction ≈ r_ζ/(r_λ + r_ζ − r_γ) of S would have moved.

**Repair:** as EB1 S1. Use the exact 2 × 2 ZOH of (S, W) over Δt, then the clip. One where-list projection.

**S2. A moment's future reaches the map only through slot averages, and branches are lost (breadth).**
- One write moves a slot by β·k_j of the error and overwrites what it held. Two different futures after the same context are averaged.
- What follows a rare, singular moment is pooled with ordinary ones, unless a slot is free for it.
- The designer states this (§3 table). From my angle it matters because the singular-evening question needs a place where one moment can stand apart. In EB3 that place exists only if training dedicates a slot.

**Repair:** none inside EB3's three lines without losing the fixed cost. Train it against EB4 (whose episodes keep single moments), and let the data decide. Report the per-slot write count and the entropy of k^∘ as label-free reads, so a slot held by one moment is visible.

### Minor objections
- **m1. ζ after the clip in EB3, κ before it in EB1.** EB1's plastic part takes κE + shrink((1 − κ)E). EB3's takes shrink(E) + ζ·clip(E). These are two different consolidation laws for the same idea, and the nesting (EB3 with n_H = 1 = EB1) is exact only if they agree. **Repair:** pick one form for both. EB3's is cleaner: the excess is the yield, and ζ moves only what is held.
- **m2. Seat-relative rows.** His seat writes his future into the rows that, read with her key, drive her own act. How much of this happens is learned through the keys (the role bit e_r lets the seats' keys separate), and the decoder residual can move his read. **Repair:** as EB1 m3, report the seat overlap of slots and add the disjoint-slot ablation.
- **m3. No internal clock.** c is an MLP of the present (and of the map's prior read). The state-set speed of internal time (X2 I13), which EA1 and EA2 had, is absent. **Repair:** join J-B (§7), or a stated diagonal recurrence inside c as a configuration.
- **m4.** G5 (the "speech share" channel).
- **m5.** G1, G2.

### Breadth
- **Can emerge:** minute-scale expectation of both people as the state; persistence across conversations, through size, recurrence and slow decay; habituation as the delta rule's vanishing error; extinction when an expected future does not come (the same subtraction); drift toward his manner (learned).
- **Structurally impossible:** exact one-shot recall; branches within a slot (S2); internal time (m3).

---

## 4. EB4, a store and a map joined by learned replay

### Equation count
**3 lines, 3 assignments (o, 𝓜, W). Shorter than either parent alone.**
- Line (1) carries standing inline: min(0, w_b · z − age · κ). It is a clipped projection of stored scalars, not a recurrence.
- Line (2) is a set update (decay of nothing, an increment of R, birth, top-b eviction), lighter than EA2's.
- Replay weights ρ and addresses a_j are where-list softmaxes.
- The top-64 read truncation is an approximation, stated and to be measured.
- Nothing hidden.

### Strongest form
- **The most learned design of the round.** Nothing in it says that size (EA3), age or use decides what lasts. Which moments are kept (standing), which are replayed (a content-addressed replay query), how much each replay moves the map (η) and how long the map holds (γ) are all trained heads.
- Consolidation is **inside the forward pass**, as a state written from a content-selected past. Live, with θ frozen, she still consolidates. Learning by living stays inside the three lines.
- Episodes and consolidated columns compete **in one softmax**. Whether a specific lived moment or a general expectation answers the present is decided by content.
- The nestings are exact and pre-registered: store only, map only, transfer at eviction, random replay.
- It answers both parents' main gaps: EA2 had no consolidation, EA3 had no episodes. Its handle (pointers into recorded time) is as literal as EB2's.

### Serious objections

**S1. What happens while he is away is trained to one answer (`own.time`).**
- Between interactions there are n_gap = 8 input-free steps, over a learned δt_gap, in which replay keeps writing the map.
- That is CF2's "replay while she is off", recorded beside `own.time` as a third possibility.
- `gap_steps` is a configuration, which is right. But η, γ and the replay query are trained only at 8, so the setting 0 (her state does not run while he is away) is an untrained regime. The design's own ablation predicts it is worse.
- The configuration is then not neutral: one setting is the one the weights were fitted to.

**Repair (no new line):**
- Sample n_gap ∈ {0, 1, 8, 32} per gap in training, and give the count (or a flag) to c, as EB1, EB3 and EB5 do with their write factors.
- Use EB6's sampled gap length instead of a learned one (G2).
- Every setting of the switch is then trained.

**S2. Store dropout trains η at a hand-chosen lesion rate.**
- On 25 % of later interactions the episode half of the read is masked. That is the only way the loss can see what the map holds beyond the store.
- It is a sound training device, but live the store is never lost this way (unless `store_persistence` is off).
- So the learned amount of consolidation is fitted to a lesion rate the designer chose. Set it to 50 % and η rises; set it to 5 % and η falls (the design's own prediction for "dropout off").
- This is a behavioural quantity, how much she consolidates, set by a training constant.

**Repair:** tie store dropout to a real live regime, the configuration `store_persistence` (whether episodes survive restarts and upgrades):
- sample the dropout probability per stream;
- give "store reliability" to c as an input;
- live, the operator's `store_persistence` sets that input.

How much she consolidates is then conditioned on a stated configuration, not on a training constant.

### Minor objections
- **m1. The state-set clock is lost.** The designer names this as the main omission and gives the repair (a stated diagonal recurrence inside φ, as a configuration). I agree, and add only that without it EB4 has no arousal-like read of internal speed.
- **m2. Provenance: B13.** "Births at low weight" (X3 B13: zero weight and zero slope) is cited for a standing initialised at −3 that can be anything after training. A born episode can win a read at once. **Repair:** "kin to", or initialise the birth gate so that new standing ramps (B13's ramp, written as min(0, w_b · z) − c₀ e^{−age/τ_b} with learned c₀ and τ_b, a projection).
- **m3. Births per frame** remain rate-dependent (the designer's own note). `birth_ticks` is the configuration. Fine as stated.
- **m4.** G1 (one clock for both switches). Here the place for `partner_drain` is a tag on episodes plus a per-partner W, if `partner_maps` is added. **Repair:** add that row.
- **m5.** G3 (the 5-SD clip).

### Breadth
- **Can emerge:** "the second time" from one episode; consolidation by repetition (many nearby episodes replayed into the same columns); consolidation of single surprising moments, if the replay query learns to prefer them (ε_j is in its logits); forgetting of consolidated expectations at learned per-row rates; competition between a specific memory and a general expectation for the same read.
- **Structurally impossible:** internal time (m1); size-dependent lifetimes, which are dropped on purpose and are EB1's claim; branches (EB2's mixture).

---

## 5. EB5, the two-seat SSM with a plastic surprise map (EA1 rebuilt)

### Equation count
**3 lines. Longer than EA1 by about a quarter in characters, the designer's count.**
- Lines (2) and (3) are shorter: the normalised gain replaces ZOH's (e^{Δλ} − 1)/λ, and the smooth write replaces the clip with creep.
- Line (1) is longer (the Student-t weight, and G reads φ(δt)).
- The where-clauses carry the new state-set gates Γ and k, which CCEA3 asked for.
- C̃ is a reparametrisation of a weight, computed from θ, not from the state. Each line has one main assignment, plus named sub-expressions (r, a, Δ, Γ, k).

### Strongest form
- **The only operation in the round with a stable, coupled two-seat dynamical system.** It has damped rotating modes (tempo, holding), an internal clock set by the state, evidence only as surprise about the other with a learned Student-t weight, and an ∞-norm contraction argument for the pair.
- **The silent part is now truly silent and trainable.** W is read only by the drive of line (2), never by a decoder or a gate. It changes how she responds, never what she shows directly. That is X1 S3's property, kept honestly this time.
- W is a content-addressed linear-attention memory of "the surprises that followed moments like this", keyed by her own state.
- **Every switch-adjacent constant of EA1 is now a configuration,** and K4's three readings are trained.
- From my angle the size law of EA1's bank is gone: retention is set by the state (Γ), and repetition accumulates. The bank survives only as an ablation arm that lets the data decide.

### Serious objections

**S1. The "floor" ε is an additive, untrained shift, and §9 describes its effect backwards (`own.time`, `mourn.drains`).**
- The damping is ε + softplus(b_κ), and the retention rate is ε_W + softplus(·). A configured ε > 0 therefore **adds** to every mode's rate. Every mode forgets faster, and the slowest modes change most in relative terms.
- §9 says "the floor only slows forgetting below the trained rates". That is the opposite of what the equation does, and it is not a floor.
- Training uses ε = 0, so any live ε > 0 shifts every trained rate.
- At exactly the place of `own.time` / `mourn.drains`, the configuration does something other than what the operator would read in the table.

**Repair (no new line):**
- Write the rate as max(ε, softplus(·)): a true floor that leaves faster modes untouched.
- Or sample ε in training and give it to c, like the other configurations.
- Correct the sentence in §9.
- Same for ε_W.

**S2. What living keeps is only surprise about him. Her own habits cannot be rewritten by living.**
- W's value is P(μ ⊙ e^s), and e^s is the innovation about the *other* person.
- In her seat, W keeps how he surprised her after moments like this. It never keeps anything about her own acts.
- §7 names W as "what rewrites the habit prior by living". It does, but only through the drive that his surprises cause. A regularity of her own expressive life (how she has come to answer such moments) has no place to be kept.
- The Long-term goal asks for expressions acquired by living. Under ϑ_N, whether need-driven acts are remembered as hers is exactly the open question this would sit beside. EB5 answers it "no place" by construction.

**Repair (no new line):**
- Add the other seat's innovation, which is surprise about her and is already computed in the seat of him, to the value: P[μ ⊙ e^s ; s_self · e^{s̄}].
- s_self is the existing `self_write` / ϑ_N-adjacent factor, sampled in training.
- At s_self = 0 the design is as written. At s_self > 0 her own surprising acts can be kept.

### Minor objections
- **m1. The extra term L_next trains G, the in-loop guess.** It is EB5's own term outside EB6's common loss. That is fine, but the comparison must use the common L_pred only, as EB5 says.
- **m2. The coupling ceiling 0.9** is a training default. Live values above it are unseen. **Repair:** state it as an architecture constant, not a configuration, or sample it.
- **m3.** G2 (learned α_gap).
- **m4.** G3 (the ±8-SD guard stays at ν = ∞).

### Breadth
- **Can emerge:** entrainment to a tempo; state-set internal speed; coupling eigenstructure between the seats (co-regulation or amplification as structure of C̃, never written in); expectation of his surprises acquired within and across conversations; extinction when an expected surprise does not come; context-dependent retention.
- **Structurally impossible:** exact recall of an episode; keeping her own acts (S2, until repaired); minute-scale futures as stored values (W holds next-frame surprise, keyed by state).

---

## 6. EB6, the shared harness and the handle to Claude

Exempt from the three-equation rule. The two loss formulas are a specification.

### Strongest form
- **One proper score for every entrant, through one shared stochastic code and decoder,** so the head is never what is compared. Turn phase is given, so the bottleneck pushes it out of the code.
- InfoNCE is on the real run only. Strict live parity is checked by a leak test before training.
- The session cache, the stream iterator and frame-rate dropout are specified to the shape.
- β is chosen on the GRU alone, so no candidate tunes it.
- The decision rule (beat your own nesting baseline at 2–30 s on k ≥ 2 by more than two seed SDs) is pre-registered.
- **The handles to Claude go only through interfaces that already exist under approved text:** draft score, snippet relevance, timing. Each is a function from the state to one number an interface already takes, with no text and no number shown to Claude.
- K4's readings are sampled in training. `w_other_face` keeps the population-pretraining reading of K4 scorable both ways.

### Serious objections

**S1. §7.2 leans on `seek.forecast` and L27.**
- R1-habit is offered, and a draft score from the forecast of his face, voice or words after the draft is "excluded deliberately ... Principle 6 forbids optimising his expressions".
- But `seek.forecast` ("may she choose acts by forecasting his effect?") and L27 ("valuing her acts by their effect on him") are open switches in their own right. The record keeps them apart from Principle 6: CCE3 placed a neutral "on" and "off" form, and later rounds refined the off form.
- A satiable, bounded effect score is not the same as maximising his expressions.
- Listing only the off form, with an argument against the on form, decides the switch for the Claude route.

**Repair:**
- Keep R1-habit as the form that is independent of the switch.
- Add one row, "R1-effect: a draft score by her forecast of his response; sits at `seek.forecast` / L27; not proposed, not wired".
- Do not argue either side.

**S2. Gap lengths are trained only up to 10 minutes (`own.time`).**
- `gap_dt` is log-uniform on [10 s, 600 s]. The absence clock that every candidate offers, and EB1's own gap sampling (to 1 h), go beyond it. Everything past 10 minutes is extrapolated by the trained rates.
- Because κ_t carries the gap flag and log δt to the decoder, the decoder may also learn a gap effect of its own that no configuration controls.

**Repair:**
- Sample log δt_gap over [10 s, 1 day]. A gap step costs one step whatever its length.
- State that rates beyond session scale are extrapolated, and that the clock is the operator's.
- Remove the gap flag from the decoder's κ_t (keep it in the core), so that any effect of absence passes through the state, where the configuration acts.

### Minor objections
- **m1.** G4 (coded `who_live` and `floor_live` in κ_t, imposed on every entrant).
- **m2. "No horizon set is fixed in any entrant's shape" (§1.1) is not true of EB2, EB3 and EB4,** whose stored values or rows are binned. **Repair:** say that the common loss is continuous and that binned stores are each candidate's `reach` configuration.
- **m3. K4 and his words.** `w_other_face` weights his face, head and voice in the loss, and `text_target` adds his words as a target. Under the original K4, the word clause has two readings (CCH3, CCI1). **Repair:** a `w_other_words` row, scored both ways.
- **m4. R2-code stores the code μ_{t_j} beside each transcript line.** That is new recorded data in the engine, bounded by the existing retention settings only if they cover it. **Repair:** say that it falls under `feature_retention_days` and `keep_slot_snippets`, or under a row of its own.

---

## 7. Picks, joins and nestings, training

### Most promising: EB3
- It is the design where **her state is her lived expectation**, written from what actually followed, for both people, up to a minute ahead, at fixed cost.
- That is the most direct reading of the Long-term goal ("a state ... learned by living") that is still short. The one new primitive (delayed per-row keys) is simple, and its value is cleanly testable.
- It nests EB1 and Gated DeltaNet, so one training run with its nestings answers three questions:
  - does the delayed write matter (EB3 against EB1);
  - does the yield matter (against Gated DeltaNet with future values);
  - does the leak matter (ζ = 0).
- Its derived structure (the yield) is a hypothesis with its own ablation, not a law.
- Its two serious objections are repaired by one where-list projection (S1), or are a stated trade that the comparison with EB4 decides (S2).

### Boldest: EB4
- Consolidation as a state written from a content-selected past by learned replay inside the forward pass, with episodes and consolidated columns competing in one softmax.
- It is the most "learned, not derived" claim in the round: nothing says what lasts. It is also the hardest to train, the only one that needs a training device (store dropout) for its central term to get gradient, and the one most exposed to the `own.time` switch (replay while he is away).

### Special cases and joins (each at most three equations)
- **EB1 = EB3 with n_H = 1**, exactly once the consolidation forms agree (EB3 m1), and up to the key map (ReLU-normalised versus softmax-simplex).
- **Gated DeltaNet ⊂ EB1 ⊂ EB3**, at τ → ∞ or τ = 0 with κ = ζ = 0.
- **EB3 without the yield ≈ EB4's map-only nesting** (a FIFO ring with replay fixed to the slot whose last bin just closed).
- **EB2's core ≈ EB4's store-only nesting** (η ≡ 0), less EB2's per-coordinate precision, its present-state SSM and its block mixture.
- **EA1's bank = EB5's arm 3′.** EB5's line (3) is EB1's map with τ = ∞, κ = 0, values P e and keys from the state.
- **Join J-B (proposed): EB5 with a map of lived futures as its silent part.**
  - Lines (1) and (2) are EB5's.
  - Line (3) becomes W_t = Γ ⊙ W_{t−1} + diag((1 − Γ) ⊙ m ⊙ [Y_t − (W_{t−1} ⊙ K_t)𝟏]) K_t, EB3's delayed write without the yield, with W read only by the drive.
  - Three lines. It gives EB3 the internal clock and coupled seats it lacks (EB3 m3), and gives EB5 minute-scale expectation and a write that keeps her own futures too (repairing EB5 S2 without the extra factor).
- **A four-line temptation to refuse:** EB4 with EB3's elastoplastic map needs a fourth line for S. EB4 already gives the elastic job to the store, so the join is not needed.

### Training on the home desktop (2–3 picks)
1. **EB3**, with EB1 as its n_H = 1 nesting and Gated DeltaNet with future values: the fixed-state line.
2. **EB4**, with its store-only and map-only nestings. These also cover EB2's central claim at lower cost, and EB3 without the yield: the episodic and consolidation line.
3. **EB5**, with its scannable arm: the only dynamical-system line, with a state-set clock and coupled seats, different in kind from the other two. If the budget allows only two, train J-B in its place once written, or drop EB5.

**EB2 is not picked for the first runs.** It is the slowest entrant (8–15 h per epoch). Its distinctive parts beyond EB4's store (per-coordinate precision, block mixture, present-state SSM) can be added to EB4's store half if the store-only nesting proves its worth. This is a cost judgement, not a verdict against it: it is not out.

All three run under EB6's harness, after its repairs (S1, S2, G4).

---

## 8. Provenance spot checks

| Claim | Checked against | Result |
|---|---|---|
| X1 S8: values filled in by what followed (EB2, EB3, EB4) | X1 S8: "values written later, as each horizon passes" | Holds. EB3 uses it in a map, which it says. |
| X3 A7: stored records, keys recomputed (EB2, EB3, EB4) | X3 A7: "store raw windows; keys recomputed when θ changes" | Holds. EB4's pointers into the stream are A7's R112 form. |
| X3 B11: bounded influence (EB1, EB5) | X3 B11: Student-t weight; "censoring, not clipping, keeps the step Bayes" | EB5 holds. EB1 uses a Huber clip and says so (EB1 m1). |
| X3 B13: births at zero weight (EB2, EB4) | X3 B13: zero weight and zero slope, a ramp | **Stretch** in EB2 and EB4 (EB2 m3, EB4 m2). EB3 cites it as "kin", correctly. |
| X2 I19: consolidation gated by change (EB1, EB4) | X2 I19: a slow state takes up the fast in proportion to ‖ΔW_fast‖ | EB4 cites it as "kin to, not I19", correctly. EB1's κ reads c, which reads δ: also kin. Both are honest. |
| X3 B9 (EB1) | X3 B9: learned shrinkage, a width, not a gain | Cited as "kin to", and B9's global release is said not to be reproduced. Holds. |
| X1 U1 (EB5): fast weights without momentum | X1 U1: "fast-weight write with momentum (mood as the momentum of learning)" | The momentum, which is U1's point, is dropped. EB5 says so ("without the momentum line"). Holds. |
| R117 DO3 carried to futures (EB2) | CCEA3 EA2-m2 | Now marked "by analogy". Closed. |

I found no invented citation. The EB designers mark recasts and analogies more carefully than round EA did.

---

## 9. Slots for round EC

EC is the third round since the restart (EA, EB, EC), so **at least half its designers start from new fields or viewpoints.** Six designers and three critics, before 2026-12-23 03:00 KST.

| Slot | Kind | Task |
|---|---|---|
| **EC1** | deepening | **EB3, the map of lived futures, made exact across absences.** The exact 2 × 2 ZOH for (S, W) (S1). One consolidation form shared with EB1 (m1). `absence_clock` and `partner_drain` as separate rows, with a per-partner plastic part (G1). Live-parity write targets (G5). The seat-overlap read and the disjoint-slot ablation (m2). A per-slot write count as the read of singular moments (S2). |
| **EC2** | deepening | **EB4, the store and map joined by learned replay, with its switches trained.** n_gap sampled and given to c (S1). Store dropout tied to `store_persistence` as an input (S2). The state-set clock restored as a stated recurrence in φ (m1). A B13 ramp at birth (m2). `partner_drain` on tagged episodes and a per-partner W. Equation count unchanged. |
| **EC3** | deepening, join | **J-B: EB5 with a map of lived futures as its silent part.** EB5's stable coupled seats and state-set clock, with line (3) replaced by EB3's delayed write (no yield), read only by the drive. ε as a true floor (EB5 S1). Compared against EB5 and EB3 under EB6. |
| **EC4** | **new field: cellular neuroscience of plasticity** | **A tag-and-capture operation** (synaptic tagging and capture, Frey and Morris 1997; behavioural-timescale plasticity, Bittner et al. 2017). A write leaves a decaying tag on an association. A later learned, content-free or content-addressed signal captures tagged entries into a lasting part, so that what lasts is decided after the fact by what came next, not by the write's size or by replay. At most three equations, learned and unnamed. Compared with EB1's yield, EB3's delayed write and EB4's replay, which are the three existing answers to "what decides what lasts". |
| **EC5** | **new field: dynamical systems and fluid dynamics** | **An online Koopman operator as her state.** A learned lift of both people's features. The state is a linear operator on that lift, written each frame by recursive least squares with learned forgetting (online DMD). The read is the operator applied to the present, at any horizon, by its powers. What can emerge: tempo, damping and the coupling between the people as eigenstructure that changes by living. Compared with SSMs (a fixed operator), DeltaNet (RLS without precision) and EB5. |
| **EC6** | **new field: rough paths and controlled differential equations** | **The state as a learned projection of the dyad's path signature**, updated exactly by Chen's identity over any elapsed time, with learned fading (log-signature and neural-CDE line: Lyons; Kidger et al. 2020; Morrill et al. 2021). Order effects and cross-person lead-lag terms arise from the iterated integrals, which no diagonal SSM gives and which every EA and EB critic listed as missing. At most three equations, learned, compared with S4 and Mamba, linear attention and EB5. |

**Critics:** the same three angles. The principles critic's standing checklist gains three items for this line:
- `own.time` and `mourn.drains` as **two** rows;
- `seek.forecast` / L27 for any handle that scores her acts;
- data clips as well as caps under the singular evening.

The new-field slots (EC4–EC6) must say what of the trained operation's state could reach Claude, deciding nothing, and must make K4 and ϑ_N configurations from the start.
