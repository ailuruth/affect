# Critic CCEC3: the goal and the principles (round EC)

Critic CCEC3, round EC, 2026-12-21. Angle: learned versus derived (a hand law hidden in a parametrisation, a frozen stage, a fixed grid or a derived update counts), named situations or categories, breadth of what could emerge from Seamless and what is structurally impossible, fit to brief.md's Principles (does the state carry what the Principles ask of her, or only a forecaster?), honesty of ingredient provenance. Standing checklist for every design: K4, ϑ_N, `own.time` and `mourn.drains` as two rows, the singular evening (caps **and** data clips), `seek.forecast` / L27 in any handle, nothing decided, no fixed Claude text.

Read: op-round-EC/00-brief.md; problem-core-operation.md (the 2026-12-13 decision and the operator decision of 2026-12-21); brief.md (Goal, Long-term goal, Principles, the expressive-structure rules of the foundations phase); report.md's summary, open-questions list and Report 127; op-round-EB/critic-CCEB3.md in full; EC1–EC6 in full; the X-file entries spot-checked in §8. No git, no data, no training, no simulation, no private check: every argument below is written out in the text.

## Summary

| | Equations | Against its parent (EC4–EC6: the shortest EB design covering the same ground) | Out? | Serious | Minor |
|---|---|---|---|---|---|
| **EC1** map family as one code base | 3 lines, 3 assignments | Against **EB3**: state lines (1)+(2) about **9 % shorter**; all three about **5 % longer**, the whole growth being the shared harness head written out in (3) | No | 0 | 2 |
| **EC2** store and map joined | 3 lines, 3 assignments | Against **EB4**: same count; **about 7 % shorter** by symbols with standing named in the where-list, about 6 % longer with it inlined; the where-list is **longer** (late/replay split, exact decay). Same length as EB3 | No | 1 | 4 |
| **EC3** two-seat SSM that anticipates | 3 lines, 3 assignments (where-clauses written inline) | Against **EB5**: **about 26 % longer** (309 → 391 symbols, the designer's count); 22 % without the J-B ρ-term. All growth is repairs the EB critics asked for | No | 1 | 5 |
| **EC4** two-seat neural Hawkes over learned units | 3 assignments (flow, two jumps); Λ̂'s quadrature removable by configuration | Against **EB5** (the only fixed-size vector-state pair): **about 5 % shorter** (223 against 234, both in EB5's designer's convention; EC3's convention gives EB5 309, so compare only within one convention) | No | 2 | 6 |
| **EC5** two towers, window and compressive memory | 3 lines per layer (read, memory, clock), stacked in 3 layers with a standard residual block | Against **EB2** (its read is masked softmax attention): line (1) about as long; line (2) shorter than EB3's write; no yield line. Overall about EB2's length, shorter than EB3 and EB4 | No | 1 | 5 |
| **EC6** certainty-weighted map | 3 lines, 3 assignments (two forgetting sub-expressions after a comma in (1)) | Against **EB3** (and EB1 as its one-bin case): **not longer**; line (2) shorter than EB3's yield, line (3) shorter, the where-list shorter. About EB1's length | No | 0 | 5 |

- **No design names a situation, a behaviour or an emotion category in its mechanism.** I searched all six for the vocabulary of the old line (leave, return, protest, repair as a behaviour, mourn, smile, escalation, vigil, co-regulation). Such words appear only as switch names, in prose about what training could reach, or as "repair" for a critic's fix. EC4 goes further than the X-files: I29's named onset list (turn starts, backchannels, smiles, gaze shifts) is replaced by unnamed learned units. Its discrete units are the one place where categories exist; they are unnamed and fitted to reconstruct signals (EC4 S1 asks about who decides where the stream is cut, not about naming).
- **No design proposes fixed text for Claude, and none decides `send_snippets`, K9, Q36 or K4.**
- **Every design now has `own.time` and `mourn.drains` as two rows.** That closes CCEB3 G1. In two designs (EC1, EC6) the `partner_drain` row has no object under the default one-map setting (G3).
- **Data clips are now on the singular-evening row in all six,** closing CCEB3 G3 in form. But only EC1 samples the clip in training; the other five train at one clip level, so the "∞" setting is never seen (G1).
- **`seek.forecast` is listed, not used, in every design.** EC1 lists R1-effect at the operator's switch exactly as CCEB3 asked; EC3's wording leans slightly (EC3 m3).
- **Learned versus derived, the three questions the coordinator put:** EC4's frozen event units are **partly a hidden decision**: a hand-set unit rate and a reconstruction objective decide when the state is written (EC4 S1). EC5's lags are **not** a hidden hand-coding: they are a reach grid like EB3's bins, and their use is learned. EC6's Kalman prior is **not** a hidden hand-coding: it is a derived inference rule in the class of softmax or the yield's clip, and the data can turn it off continuously (Gated DeltaNet is reachable by Λ₀ and ω); its one built-in default (certainty falls only by forgetting) is a minor with a learned escape (EC6 m4).
- **Most promising: EC6**, trained inside EC1's code base, where certainty and the yield occupy the same state at the same size. **Boldest: EC4**, carried forward as its J-M join. **Training picks: the EC1/EC6 map family, EC2, EC3** (§7). **New three-line join proposed: J-C, EC2's ring and replay with EC6's certainty map in information form** (§7).

## Standing checklist

| | K4 | ϑ_N | `own.time` / `mourn.drains` | Singular evening (caps and clips) | `seek.forecast` | Fixed Claude text | Anything decided? |
|---|---|---|---|---|---|---|---|
| EC1 | open: `k4_write` per group (face, head, voice, **words**) sampled {0, ½, 1} | open: `need_acts_stored`; `self_write` sampled | two rows; `partner_drain` has no object with one map (G3) | open: c_δ ∈ {∞, 8, 4, 2} **and the clip drawn with it**: the only design that trains the "off" side | R1-effect listed at the operator's switch, not wired | none | no |
| EC2 | open: `k4_reading` sampled as EB6 | open: `need_acts_stored` | two rows; drain acts on tagged episodes (object present) | `data_clip` on the row, **fixed in training** (G1); **FIFO ring keeps a moment exactly only under "keep everything"** (EC2 S1) | not proposed, the operator's | none | **leans** (S1), no after the repair |
| EC3 | open: three readings sampled 0.5 / 0.3 / 0.2; word clause not separable (G5) | open: row present; `self_write` sampled | two rows; drain on her other-block rows and the him-seat W (object present); **gaps trained only to 600 s** (m1) | cap and clip one row; clip fixed in training (G1) | not proposed, but called "Principle 6's territory" (m3) | none | **leans** slightly (m1, m3) |
| EC4 | open: `k4_reading` sampled, `w_other_face` both ways | **leans**: only `self_write` is offered "as ϑ_N"; no need-free/realised row and no need port (m1) | two rows; drain on his seat's deviations (object present); day-scale rates are initialisation with no configuration (m2) | clip in `innovation_bound`, fixed in training (G1) | not proposed | none | **leans** (m1), no after the repair |
| EC5 | open: `k4_write` sampled; **L_code** (his next semantic speech unit) not under any K4 weight (m2) | open: `need_acts_stored` | two rows; drain on his stream's window and M^• (the cleanest object of the round); **drain sampled on 25 % of training gaps without being an input** (m1) | ±8 SD clip on the row, ∞ only as an evaluation arm (G1) | not proposed | none | **leans** (m1) |
| EC6 | open: `k4_write` sampled; covers face and voice, words not stated (G5) | open: `self_target_mix` | two rows; drain only under `partner_maps` (G3) | ν sampled {∞, 8, 3}, clip at default (G1); **ω_min is a second, fixed cap on one moment's evidence in another row** (m1) | not used | none | no |

---

## 0. Shared objections (counted once in each design's tally where marked)

### G1. The data clip is on the singular-evening row but trained at one level (minor; EC2, EC3, EC4, EC5, EC6)

Each of these five now places the clip of standardised inputs or targets in `innovation_bound` (or `data_clip` beside it), as CCEB3 G3 asked. But each trains with the clip fixed at a tracking-glitch level (EC5: ±8 SD, with ∞ only as an evaluation arm). The operator's "∞" setting is then a value the trained weights never saw, so in practice the default decides the singular evening: a moment more extreme than any training moment arrives through a clip the operation was trained to expect. EC1 shows the repair: c_δ ∈ {∞, 8, 4, 2} SD with the clip drawn on the same draw, given to the encoder.

**Repair (no new line):** sample the clip level with the cap, per stream, including ∞ (frames flagged by the data QC entering as presence 0, as EC1 does), give it to the context, and log the clipped share per channel.

### G2. The gap range (minor in EC3; a note elsewhere)

CCEB3 EB6-S2 asked for gaps log-uniform on [10 s, 1 day]. EC1 states it. EC3 states [10 s, 600 s], the old range, so every rate is extrapolated beyond ten minutes, which is where `absence_clock` acts. EC2, EC4, EC5 and EC6 write "EB6 v2's range" without a number; Report 127 does not fix one.

**Repair:** state [10 s, 1 day] (plus 0 with probability 0.1, as EC1 does, so "stopped" is in distribution) in every design and in the harness; report how the carry gain depends on the range. Counted only in EC3, where the wrong range is written.

### G3. `partner_drain` has no object under the default (minor; EC1, EC6)

EC1 and EC6 give `mourn.drains` a row, but its object exists only under `partner_maps = per partner`, which neither trains. With one map the row "has no object and is unset" (EC1 §8). So choosing one map, which is the trained default, also forecloses the drain. EC3, EC4 and EC5 show the alternative: the map's rows are seat-ordered (self, other), so her seat's **other-person rows** hold what living taught her about the other person.

**Repair (no new line):** under one map, `partner_drain` acts on the lived part of the other-person rows, (M − W₀) restricted to them (and in EC6 also Λ − Λ₀ there), on gap steps only. State plainly that with one map this also drains what his seat wrote into those rows, because the map is shared. Default none.

### G4. The low-dimensional ablation (minor; EC2, EC3, EC4)

brief.md asks every candidate for "a behavior that a low-dimensional version of the same candidate cannot produce, demonstrated by ablating the structure". EC1 (K = 8), EC5 (d_φ = 8) and EC6 (K = 8) write it with a prediction. EC2, EC3 and EC4 do not.

**Repair:** EC2: K = 8 columns and N_ring = 600; EC3: n = 16 modes and K = 8 slots; EC4: D = 16 cells. Each with a prediction written now (for example: the carry gain vanishes on sessions whose contexts are diverse).

### G5. K4's word clause (minor; EC3, EC6; in EC5 through L_code)

CCEB3 EB6-m3 recorded that K4's word clause has two readings on record. EC1 gives `k4_write` a words group. EC3's K4 settings zero his face and voice rows, EC6's `k4_write` covers "rows holding his face and voice", and neither says what happens to his live word-emission row. EC5's L_code trains her state to predict his next Mimi codebook-0 frame (semantic speech units), outside any K4 weight.

**Repair:** a per-group factor with a words group, as EC1; in EC5, `w_other_words` (and `w_other_voice`) on his half of L_code, scored both ways.

### Fit to the Principles: what each state carries beyond a forecast

All six are forecasters of both people with a named habit prior, a bottleneck, and valence deferred to a body port. That is CCEB3's settled answer to round EA's G1, and I do not count it again. What differs is which of Principle 10's components have a place among the operation's **own** quantities, so that a later body port has something to attach to.

| | Others through her body (P3) | Need entry (P6) | Replay | Quantity curiosity or arousal could be built on | What living rewrites (named) | Part that changes processing, not display (P4's spirit) |
|---|---|---|---|---|---|---|
| EC1 | one map, two seats, seat overlap measured | q only | the closing moment's late write; no content-chosen replay | write sizes, innovation | W (plastic), S | none |
| EC2 | his seat reads her ring and map | q^● and q^ρ | **learned replay, also during absence** | ε, κ (episode share) | ring, M − W₀ | none |
| EC3 | tied seats plus bounded coupling C̃ | options listed, none chosen | late write | ‖e‖² | W, z | **W, read only by the drive** |
| EC4 | tied seats, role-relative marks | **none** (m1) | none | Λ̂ (expected and not come) | c̄ − c̄₀ | none |
| EC5 | tied towers, seat-relation vectors | q only | none (FIFO) | read entropy | M − M₀ | none |
| EC6 | tied seats, jointly solved | q only | late write | **information gain ½ Σ log(Λ_t/Λ̄_t) and the read's spread, native** | M − W₀ **and** Λ − Λ₀ | none |

EC6 is the only operation whose state holds how sure she is, per association, and the only one whose Bayesian surprise is a quantity of the operation rather than a read built after it. That is the nearest thing in the round to the active-inference principles the brief cites, and the reason it is my most promising (§7).

---

## 1. EC1, the map family as one code base

### Equation count
**3 lines, 3 assignments (M, S, the read). Against EB3: lines (1)+(2) about 9 % shorter, all three about 5 % longer.** M̄ and U are underbraced in place (CCEB2's repair to EB3's comma). γ, σ, χ, α are closed-form entries of one 2 × 2 matrix exponential, in the place of Mamba's Ā. The growth in (3) is the harness's H1 path and VIB written out, which EB3 hid in "Dec". Honest.

### Strongest form
- One code base trains EB1 (n_H = 1), both Gated DeltaNet arms, a two-rate model and EC1 itself by flags, so one run answers whether the late write, the yield and the size split each earn their place. That is the cleanest learned-versus-derived design in the round: every structural claim is an arm with a decision rule.
- The exact two-rate step answers CCEB3 EB1-S1 and EB3-S1 in their exact form: across a gap, what consolidates is r_ζ/(r_λ + r_ζ − r_γ), set by learned rates and the operator's clock, not by the order of factors. The static threshold removes the ratchet at gaps (§4.4: "nothing crosses the threshold during an absence").
- Every live-parity repair is in: a live speech row; no offline stream in x, Y or the ring; no noise on the state path; no coded turn one-hots in the core.
- The singular evening is handled without an equation and without a decision: sparsemax can give one moment one slot, every bin of its minute is written against that key, and the per-slot write count and mass are label-free reads. The cap and the clip are one row, sampled including ∞.
- `seek.forecast` is listed exactly as CCEB3 asked: R1-effect at the operator's switch, not proposed, not wired.

### Serious objections
None.

### Minor objections
- **m1. G3:** `partner_drain` has no object under one map.
- **m2. The whole absence is decayed at rates chosen by the last frame's context** (EC1 §11 obj. 1, the designer's own). The gap lengths in training are sampled fictions, so whatever the rate heads learn about "the frame before a gap" is learned from an order the iterator invented. This touches `own.time` without deciding it. **Repair:** as the designer proposes, an arm in which gap steps use the static biases only; report the carry gain both ways, and keep the default only if it wins.

### Breadth
- **Can emerge:** minute-scale expectation of both people from lived content; persistence across conversations by size, by consolidation and by slow decay, per association; mirroring and its absence (seat overlap); extinction by omission (the delta rule unwrites); a singular moment kept in its own slot if the encoder gives it one.
- **Structurally impossible:** exact recall of one moment; two branches kept apart in a slot; a spread from the state; an internal clock (an arm); certainty per association (EC6's).

---

## 2. EC2, store and map joined in three lines

### Equation count
**3 lines, 3 assignments (o, M, S).** The join of two parents stays at three, as CCEB1 drew it. Against EB4: same count, about 7 % shorter in symbols with standing in the where-list (CCEB3's convention for EB2), about 6 % longer with it inlined; the where-list is longer by two items, which the designer says. Against EB3: same count and length.

### Strongest form
- **Two learned answers to "what lasts" in one operation:** size (the yield) and content-chosen re-writing (replay), with the split learned per row group (π^L, π^R) and separated by arms A4, A5 and A3. Nothing says which moments, how often or how much.
- **"The map fills what the episodes do not yet know" is now what the read computes:** an episode's bin enters its block's softmax only once lived, and κ per block is a clean, label-free read of how much of her expectation at each horizon is one remembered moment against her consolidated life.
- Every CCEB3 objection to EB4 is met: n_gap sampled and given, store loss tied to `store_persistence` as an input, a lived-time weight in standing, B13 cited as kin, the two absence rows with a partner tag on episodes.
- The store-only arm is EB2's masked-attention form and A1′ trains as one attention layer, so EB2's central claim is tested cheaply.

### Serious objections

**S1. The FIFO ring answers the singular-evening question by construction, except as "keep everything".**
- The record's round-AB question is whether an especially singular evening may be kept permanently (AC2's keep-or-dilute switch). EB4's learned eviction could keep one exact moment for months. The join gives eviction up (§0.3), so a moment is kept exactly only while it is in the ring, and the only way to keep one moment for good is `N_ring = ∞`, which keeps every moment and grows without bound.
- After eviction a moment survives only as column entries, averaged with everything that shares its address. That is the "dilute" side.
- So the operator's switch has a "keep" setting only at the price of keeping all of life. This is not a hand law, but it is an absence answer fixed by the choice of primitive.

**Repair (no new line; an eviction policy of the ring primitive, as top-k is of a read):**
- A configuration `keep_singular`: ring eviction skips an entry whose learned standing at birth, or whose lasting write mass ‖shrink(λS + U)‖ summed over its late writes, exceeds an operator-chosen level; at most N_keep such entries. Default unset (pure FIFO). Neither the criterion's level nor N_keep is chosen here.
- The quantity it reads is learned (standing, write mass); only the level is the operator's, exactly like the cap.
- Arm A7 (EB4's learned eviction) stays the comparison that says what FIFO costs.

### Minor objections
- **m1. G1:** `data_clip` fixed at a tracking-glitch level in training.
- **m2. `store_persistence` is more than an engineering setting.** ψ is trained as an input, and the design predicts (§9) that with ψ ≡ 0 "π^R and g fall; κ rises; ‖W‖ is smaller". So whether the ring survives restarts sets how much she consolidates lived moments into lasting expectation, which sits next to `own.time`. **Repair:** say so in the configuration table beside `own.time`; and add an arm in which the ψ given to the context is sampled independently of the clearing actually applied, so the operator can set persistence and consolidation pressure apart.
- **m3. Two coefficients in standing are fixed by hand:** log(w_j / 0.1 s) enters with weight 1 and the precision normaliser with ½. These are small laws (lived time counts in proportion; the Gaussian normaliser at its textbook weight) inside a learned logit. **Repair:** learned scalar coefficients initialised at 1 and ½, logged.
- **m4. G4:** no low-dimensional ablation.

(The gap range is stated as "EB6's sampled range": write [10 s, 1 day], G2; not counted.)

### Breadth
- **Can emerge:** "the second time" (an exact recent moment recalled with its whole lived future); consolidation of chosen moments, including while he is away; size-dependent lifetimes; a learned trade between exact and consolidated recall per horizon; forgetting inside the ring by learned hazard.
- **Structurally impossible:** exact recall beyond N_ring (S1); one singular moment kept exactly alone; certainty per column (the J-C join below would add it); an internal clock (input-set arm only, honestly stated).

---

## 3. EC3, the two-seat SSM that anticipates

### Equation count
**3 lines, each assigning one new quantity (e, z, W), with where-clauses written inline.** About 26 % longer than EB5; the designer attributes every symbol of growth to a repair the EB critics asked for (separate gain, delayed keys, true floors, the J-B ρ-term). The count is honest; the length grew, and that is the trade the critics' repairs required.

### Strongest form
- **The only dynamical-system line**: two weight-tied seats coupled with an ∞-norm bound, a state-set clock, and a silent map that moves her state **before** the consequences of a moment arrive. W is read by nothing but the drive, which is the closest in the round to "the state changes how she processes, not what she shows" (X1 S3's property, honestly cited as such).
- The separate gain makes the main arm an integrator; extinction by omission and self-limiting writes follow from the form, not from a rule. One line serves both "store what was not predicted" (ρ = 0) and "store what happened" (ρ = 1, the J-B join), so the data choose.
- CCEB3's two EB5 objections are met: true floors that are sampled configurations, and her own rows written through `self_write`, so a regularity of her own expressive life can now be kept.
- Ba et al. 2016 and GLA are read in the original and compared equation by equation.

### Serious objections

**S1. Breadth: by default what lasts is anticipation of the next 2 s.**
- W's rows are bins (0, 0.1], (0.1, 0.5], (0.5, 2] s. Everything that persists about a pair in W is "what followed moments like this within two seconds". Minute-scale expectation can only be carried by the slow modes of z, which forget by time and hold no binding.
- This is the same narrowness CCEB3 counted as serious in EB1 (S2: next-frame associations only), at a slightly longer reach. The Goal asks for a state that persists across turns and days; the delayed write gives EC3 a reach, but the default spends it on turn-level anticipation (the designer says so: "W may learn mostly turn-level anticipation").

**Repair (no new line):** train the long-bin arm ((20, 100] and (100, 600] steps, to 60 s; R = 680, a 600-key ring, 1.6× W) as a paired default in the first runs, not as an ablation, with the decision rule choosing between 3 and 5 bins on 2–30-s L_pred at k ≥ 2.

### Minor objections
- **m1. G2:** δt_gap log-uniform on [10 s, 600 s]; every absence rate past ten minutes is extrapolated, while the retention floor ε_W is sampled down to 1/day. **Repair:** [10 s, 1 day] plus 0.
- **m2. G1:** the ±8 SD guard is on the cap's row but fixed in training; "off" is "evaluated before use", never trained.
- **m3. `seek.forecast` wording.** §8 calls a draft score by his forecast response "`seek.forecast` (L27), the operator's, and Principle 6's territory". The record keeps the switch apart from Principle 6 (CCE3; CCEB3 EB6-S1): a satiable, bounded effect score is not maximising his expressions. Placing it in Principle 6's territory leans toward "off". **Repair:** drop "and Principle 6's territory"; list R1-effect as a row at the switch, not proposed, not wired, as EC1 does.
- **m4. G4:** no low-dimensional ablation.
- **m5. G5:** K4's settings say nothing of his word-emission row.

### Breadth
- **Can emerge:** entrainment and a state-set tempo; coupling eigenstructure between the seats; anticipation of his surprises 0.1–2 s ahead, acquired within a conversation; extinction when an expected surprise does not come; her own expressive regularities kept (s_self > 0); retention that depends on context.
- **Structurally impossible:** exact recall of an episode; minute-scale bindings (S1, until the long bins); size-dependent lifetimes (the yield costs a fourth line); a read spread from the state.

---

## 4. EC4, the two-seat neural Hawkes process over learned units

### Equation count
**Three assignments: a closed-form flow and two jumps.** The flow is the exact solution of a two-rate linear relaxation, so it hides no solver. Λ̂, a three-point quadrature of the read, could be counted as a fourth line; the designer offers `compensator_input = off`, which leaves exactly Mei–Eisner's continuous-time LSTM with a slow target in three lines. **About 5 % shorter than EB5** in EB5's designer's character convention. (EC3 counts EB5 as 309 symbols in a different convention; the two percentages are not comparable across files.)

### Strongest form
- **A different kind of state:** written only when something changes, flowing in closed form between changes, defined at every real t, exactly invariant to read rate and jitter, costing nothing while nothing happens. Survival through stillness (δ, ε, by time) and through activity (f, f̄, by event content) are separate learned quantities, which no 100-ms entrant separates.
- **A trained density over time** for each person's next change, from both seats with one law: the Long-term goal's "the timing feels right" is something the state is trained to carry, with no latency, window or echo time written anywhere. I29's named onset list is removed.
- **Plain about what it is not:** §4 says that an event-time state carries no information a 100-ms state with the right inputs could not, except sub-frame input timing, and builds A0 (dense) and A1 (dense + native) to separate inductive bias from information. That is the honesty the 2026-12-21 direction asks for.
- Gaps are censored time, not silence; `absence_clock` and `partner_drain` act on the flow, with a clear object for the drain (his seat's lived deviations).

### Serious objections

**S1. A frozen stage, trained on another objective with a hand-set rate, decides when the state is written.**
- In EC4, only an event writes. An event is a change of the nearest prototype of a stage-0 vector quantiser, trained to reconstruct the signal (plus a coherence term), with `unit_rate` chosen by hand "to give about 2–6 unit changes per second per person per modality", and then frozen.
- So the answer to "which moments write her state" is fixed before the forecasting loss sees anything, by a reconstruction objective and a designer's rate. X2 I9, which EC4 cites, asked for exactly the opposite ("what counts as an event learned rather than named"); EC4 marks the change honestly, and freezes to stop the point-process term from choosing easy events. That reason is sound for L_pp, but it leaves the central claim (persistence through stillness versus activity) resting on an untrained segmentation.
- The Mimi precedent does not cover this: Mimi decides how content is coded, not when the state is written.

**Repair (no new line; training settings and arms):**
- Sample `unit_rate` over a grid in stage 0 (for example 1, 3 and 10 changes per second), train the gate on each, and report the result as a function of the rate; treat the rate as an arm, never as tuned for EC4.
- Make **A1 (frame events plus native events) decisive** beside A0: with every frame an event, the learned gates f, ι, f̄, ῑ decide what writes, and the native units add only timing. If A1 beats EC4, the frozen segmentation is not earning its place.
- Optionally, fine-tune the tokenizer encoders with L_pred only (never L_pp), so the forecasting loss can move unit boundaries while the point-process term still cannot choose its own events.

**S2. A 240-cell vector per seat does not meet the brief's expressive-structure requirement for what lasts.**
- brief.md asks for content-dependent interaction at the richness of attention and for needs and states structured over people, relationships, episodes and time "as sets, graphs or fields over a learned space". Over months, everything EC4 keeps about this partner is c̄ − c̄₀ in 240 numbers, written through gates; it holds no association retrievable by content (§5.2 says so).
- The Long-term goal's "a relationship specific to the operator forms over months" has, here, no place to form beyond one vector. This is the brief's own test of a sketch rather than a candidate.

**Repair (three lines kept): the designer's J-M join.** Replace the vector target c̄ by a matrix C̄ ∈ ℝ^{D×d_q} written at events by a delta rule, C̄_{i+1} = C̄₀ + e^{−ετ}(C̄_i − C̄₀) + ῑ ⊙ (z − C̄_i q) qᵀ, with the flow relaxing toward C̄_i q_i. Still closed form between events, still three lines, and the lasting part becomes a content-addressed map. Carry it forward as the design (§9, ED4).

### Minor objections
- **m1. ϑ_N is mislabelled and need has no entry.** §8 offers `self_write` "touching ϑ_N". ϑ_N is whether need-driven acts are remembered (need-free against realised act); `self_write` is whether her own acts write at all, which subsumes one setting but not the choice. And EC4 has no need port at all, so Principle 6's need-conditioned selection has nowhere to attach. **Repair:** a `need_query`-type port that enters only the gate input u (never c̄ directly), zero and frozen on Seamless; a `need_acts_stored` row for her own events' content, n/a on Seamless.
- **m2. Day-scale rates are initialisation, with no configuration.** ε is initialised log-spaced to 30 days and "not trainable at the slow end", so how her state ages over a long absence is the designer's initial spread. EC1, EC2 and EC6 give the operator a rate bound or floor for this; EC4 does not. **Repair:** an `slow_rate_bounds` row (floor and ceiling of ε, live only), beside `absence_clock`.
- **m3. G1:** the content clip fixed in training.
- **m4. G4:** no low-dimensional ablation.
- **m5. Provenance.** §4 attributes "an empty season preserves, a full one thins" to X2 I20; it is X2 I12's line. I20 is forgetting gated by time since his last event, read against his own rhythm, which EC4 does not have. EC4's per-event gates are kin to I12 (decay set by new experience) but conserve no total. **Repair:** cite I12 as "kin to" and drop I20.
- **m6. The count with Λ̂.** Accepted as three with `compensator_input` on, because Λ̂ is a quadrature of an existing read; the A4 arm is then the strictly three-line operation. Say this in the count, not only in the risks.

### Breadth
- **Can emerge:** response latencies and their distribution, both ways, at native timing; timed after-effects of single events (the delayed swing); different survival through stillness and activity; "expected and not come" as an input to the next jump; a singular event moving the target for good with no added device.
- **Structurally impossible:** many separate lived associations retrievable by content (S2, until J-M); writing what actually followed a moment into the state; drift inside a unit (A1 bounds its cost).

### The coordinator's question: are the frozen event units a hidden hand-coding?
Partly. They name nothing, and no unit is chosen, merged or labelled by hand (the designer invites an audit of this; nothing in the file does it). But freezing a reconstruction quantiser at a hand-chosen rate decides where her state is written, which is a behavioural law of the memory, fixed outside the end-to-end objective. S1's repair turns it into a measured arm.

---

## 5. EC5, two towers over a window with a compressive memory

### Equation count
**Three lines per layer (read, memory, clock), each assigning one quantity.** The clock is a scalar linear recurrence given a line on purpose, so that the absence rows are visible. Against EB2 (the nearest, its read being masked softmax attention): about the same length. **A note for the count:** the operation is stacked in three layers with a residual block between them (h ← h + W_o o; h ← h + MLP(LN h)). That block is a standard Transformer primitive, used by name, so I accept three lines, but the forward pass applies nine lines and two residual assignments per tick; CCEC1 should rule on it (counted as m5).

### Strongest form
- **The whole-session Transformer is an exact nesting at W = ∞, and normalised GLA at W = 0.** One trained family therefore measures, in the same weights' form, how much of attention's advantage a 76 k-number memory keeps. No EB design nests the upper envelope.
- **dGSLM's two shared-weight towers are X2 I2 / X3 A8 arrived at from speech engineering**, which is independent evidence that "one law in two seats" is the right structure. The seat relation is a content-dependent preference for one's own or the other's stream, with no seat identity.
- **Per-stream memories and clocks give the cleanest `mourn.drains` object of the round**: his stream's window entries and M^•, drained on raw elapsed time, so stopping `absence_clock` does not stop it and the reverse. Exactly CCEB3 G1.
- Exact recall of single moments of either person within 30 s, composition across layers, and training parallel over time, so gradient from a later interaction reaches an earlier interaction's writes.

### Serious objections

**S1. The lasting memory is never corrected, only diluted by time.**
- Beyond 30 s, M is written by FIFO eviction with an **additive** outer product (`memory_write = additive` by default) and decays only by its stream's clock. A lived association that later turns out wrong is never unwritten: a contradicting moment adds its own term beside it. What lasts is decided by age and by the present content of the gate, never by what the memory already holds (§9 says so).
- From my angle this narrows what can emerge in the only part that runs for months: extinction by omission (X2 I9's "unwriting"), which the map designs get from the delta rule, cannot happen in M; and over months the normaliser row accumulates old mass (§12 risk 3), so her lasting expectation tends to a long-run mean of everything evicted.

**Repair (no new line):** make `memory_write = delta` the default (Infini-attention's linear + delta form: the evicted value is written against M's own recall of its key, ṽ − M φ(k)/norm), with additive as the arm, and both trained. This makes EC5's line (2) EC2's arm A5′ (transfer at eviction) in two towers, which gives the comparison a clean place.

### Minor objections
- **m1. `partner_drain` is sampled on 25 % of training gaps but is not an input.** The operation then learns to rely less on M^• everywhere, because sometimes it is drained, and it cannot tell when. That shifts the default (drain = 0) toward weaker memory of him, a small decision at `mourn.drains`. **Repair:** put r_drain in c_t, as `self_write` and `k4_write` are; or do not sample it.
- **m2. G5:** L_code (his next codebook-0 frame) is outside every K4 weight.
- **m3. G1:** ±8 SD in training; ∞ only as an evaluation arm.
- **m4. Provenance of X2 I1.** The ingredients table cites I1 for "one memory and one clock per stream; exact additive split of the read by origin". I1's split is exact because its state is linear. EC5's numerator A splits additively by stream, but the read o = A/A_norm is a ratio and does not. **Repair:** say "the unnormalised read splits exactly by origin; the read itself does not"; cite I1 as kin.
- **m5. The residual block in the count** (above): state the per-layer forward pass as three lines plus the standard block, so the reader sees what is applied.

### Breadth
- **Can emerge:** exact "his token 1.3 s after hers" by content within 30 s; two-hop retrieval of what followed what followed; per-person fading rates; mirroring through the other-stream heads; a measured price for bounding the state.
- **Structurally impossible:** size-dependent retention; content-chosen consolidation; correction of lasting content (S1, until the delta default); per-association certainty; recall beyond 30 s above the fixed-state bound.

### The coordinator's question: are EC5's lags a hidden hand-coding?
No. The grid (0, 0.1, 0.5, 2, 10, 30 s) is a reach, like EB3's bins and EC1's doubling bins, and it is the `reach` configuration. Which lag a head's output is used for, which stream it reads, and how strongly, are learned. Each head is tied to one lag, which limits how reach can be reallocated, but that is capacity, not a law about behaviour.

---

## 6. EC6, the certainty-weighted map

### Equation count
**Three lines, three assignments (M, Λ, the read).** Line (1) carries Λ̄ and M̄ after a comma, the forgetting half of the same filter; Λ̄ is reused in (2). CCEB2 asked EB3 to underbrace such sub-expressions instead of a comma, and EC1 did; EC6 should too (a presentation point, not counted). The bracket is one exact Kalman update of two simultaneous observations under a diagonal prior. **Not longer than EB3,** about EB1's length; the where-list is shorter (τ, ζ, β and the seat softmax are gone).

### Strongest form
- **A third answer to "what decides what lasts", in the state itself:** each association's certainty decides how much a surprise writes and how long the write lasts. Lifetime grows with the logarithm of accumulated certainty, so many small confirmations protect an association with no threshold, no leak and no replay.
- **The read's spread comes from the state and is scored,** so calibrating the forecast calibrates the write gain. In the EB maps the write gain and the decoder's variance are separate heads that nothing ties.
- **A distinction no EB map can draw:** "never written" against "written and confirmed equal to the population" (Λ − Λ₀ against M − W₀). A familiar context is forecast narrowly for this partner, an unfamiliar one widely. That is "learned by living" in a form the read shows.
- **The Principles fit is the best of the round** (§0): Bayesian surprise per frame, information lost to forgetting, and the spread of her present forecast are quantities of the operation; precision is where a later need or body port could act. Nothing is named.
- **It costs nothing extra against EB3:** Λ has S's shape. Gated DeltaNet is nested exactly (Λ frozen); online EWC's running Fisher is line (2) at Λ₀ = 0; the information-form arm is a diagonal Mesa layer. Provenance is careful and to the original (Kulhavý; Kalman Delta Networks, with five stated differences; KLA; EWC and SI; Aitchison et al.).
- The gap is exact in elapsed time (two forgetting steps compose), so CCEB3's order-of-operations objections cannot arise.

### Serious objections
None.

### Minor objections
- **m1. ω_min is a second, fixed cap on one moment's influence, in another row.** π = s · m / ω with ω ≥ ω_min, so one moment's evidence is at most 1/ω_min. That is a bounded influence on a single moment, the singular-evening quantity, but it sits in `certainty_bounds` and is "fixed small" in training, while `innovation_bound` (ν, the clip) is sampled. CCEB3 G3: any cap or clip at the singular evening follows the same configuration. **Repair:** move ω_min onto the `innovation_bound` row (or cross-reference it there), sample it with ν including "no floor beyond numerical", and log the share of observations at the floor.
- **m2. G3:** `partner_drain` acts only under `partner_maps`, not trained.
- **m3. G1:** ν is sampled {∞, 8, 3}, but the data clip stays at its default.
- **m4. Certainty falls only by forgetting.** The form makes entrenchment the default: a partner who changes is met with confident old forecasts until ρ speeds up. The data can undo it (ρ reads the normalised innovation; Λ₀ and ω can make certainty irrelevant), so this is a learnable default, not a law. But it is the one behavioural tendency the Kalman form builds in, and it bears on how she meets a changed partner. **Repair:** keep the ablation "ρ without the normalised innovation" as decisive for this claim, give the slot forgetting head a per-slot normalised innovation (the innovation along k, already computed) rather than only the bin-0 aggregate in c, and report the change in forecast after a sustained shift in a partner's channels against the frozen-certainty baseline.
- **m5. G5:** `k4_write` covers face and voice; his word-emission row is not stated.

### Breadth
- **Can emerge:** repetition-based consolidation; per-association plasticity set by history; volatility-like speeding of forgetting under persistent surprise (learnable, not built); certainty fading over an absence while well-confirmed means hold; a calibrated spread of her expectation of both people; a narrow forecast for the familiar and a wide one for the new.
- **Structurally impossible:** a size split (ω can learn a size-dependent evidence weight, not a clip); replay raising certainty after the fact (J-C below adds it); branches within a slot; exact recall of a rare moment; contradiction lowering certainty directly (m4).

### The coordinator's question: is the Kalman prior a hidden hand-coding?
No. The Gaussian update is a derived inference rule, in the same class as softmax in attention or the clip in the yield: it fixes a form, not a behaviour in a situation. Its parameters (W₀, Λ₀, ω, ρ) are learned, and its consequences (gain by uncertainty, lifetime by log-certainty) are hypotheses the operation can switch off, continuously, toward the Gated DeltaNet nesting. The one built-in tendency is m4.

---

## 7. Picks, joins and nestings, training

### Most promising: EC6
- Of the round's operations it is the one whose state carries most of what the Principles ask beyond a forecast: how sure she is, per association; the information each moment gave; a read spread that shows the difference between the familiar and the new. Those are the quantities curiosity and arousal can later be built on, inside the operation, without a new component (Principle 10).
- It is short (not longer than EB3), learned (every rate, evidence weight and prior is a parameter or head), unnamed, and has no serious objection from my angle.
- **It should be trained inside EC1's code base:** the same layout, keys, ring, delayed rows and harness, with line (2) selectable as the yield (S, EC1) or certainty (Λ, EC6). At equal state size the comparison asks the clean question: does size, or does certainty, decide what lasts?

### Boldest: EC4
- A state in event time that is written only when something changes, defined at every real t, with a trained density of when each person acts next. It is the furthest from every EB design and the most honest about what it can and cannot carry.
- Carried forward **as its J-M join** (a lived map as the target the state relaxes to), which repairs its capacity (S2) within three lines and keeps everything that makes it bold.

### Special cases and joins (each at most three equations)
- **EB1 ⊂ EC1** (n_H = 1, self rows). **Gated DeltaNet ⊂ EC1** (τ = 0; τ = ∞, r_ζ = 0). A two-rate model ⊂ EC1 (τ = ∞).
- **Gated DeltaNet ⊂ EC6** (Λ frozen; with two seats, the jointly solved two-key delta rule). EC6 at n_H = 1 has EB1's layout. **EC1 and EC6 share layout and state size, S ↔ Λ.** Their join (M, S, Λ, read) is four assignments: refused. They are two settings of one code base instead.
- **EC2:** A1 = EB2 in masked-attention form; A1′ = one attention layer = a one-layer whole-session Transformer with future values; A2 ≈ EC1 with 7 bins and softmax addresses; A6 = Gated DeltaNet; A7 = EB4.
- **EC5:** W = ∞ is the whole-session Transformer (two towers, Forgetting-Transformer clock); W = 0 is normalised GLA. **With `memory_write = delta`, EC5's line (2) is EC2's arm A5′ (transfer at eviction, no yield) in two towers and three layers.** EC5 and EC2 are two answers to the same structure (exact recent items and a compressed map in one normaliser), differing in what moves into the map: age (EC5) or late and replayed writes (EC2).
- **EC3:** the J-B arm (ρ = 1) is EC1's GDN arm restricted to three bins, read only through the drive of a coupled SSM; EB5 ⊂ EC3 by flags.
- **EC4:** A0 is a continuous-time LSTM on the 100-ms grid; A2 is Mei–Eisner exactly; A5 is an event-driven selective SSM. Its own joins: J-E (EB3's map written only at events) and J-M (a lived map as target).

**Proposed join J-C: EC2's ring and replay over EC6's certainty map, in information form (three lines).**
- (1) **Read:** EC2's line (1), per block, softmax over lived episodes and the map's columns, with each column's value M_{b,k} = (η ⊘ Λ)_{b,k} and its standing term ½ 𝟏ᵀ log Λ_{b,k}, so a column competes with episodes by how much lived evidence it holds.
- (2) **Evidence-weighted sums:** η_t = ρ_t ⊙ η_{t−1} + (1 − ρ_t) ⊙ Λ₀ ⊙ W₀ + Σ_{j ∈ writers} diag(π_{t,j} ⊙ m_{j,t} ⊙ Y_j) a_j, with writers the moments whose bin just closed (EC2's late writes) and the R replayed episodes, π_{t,j} = s ⊙ m / ω scaled by the replay weight ρ_{t,j} for replayed ones.
- (3) **Certainty:** Λ_t = ρ_t ⊙ Λ_{t−1} + (1 − ρ_t) ⊙ Λ₀ + Σ_j diag(π_{t,j} ⊙ m_{j,t}) (a_j ⊙ a_j).
- This is EC6's own information-form arm (`mean_form = info`, a diagonal Mesa layer), exact for one-hot addresses, so EC2's addresses become sparsemax (its `address_map` arm). It gives EC6 what it says it lacks (replay raising certainty after the fact) and gives EC2 calibrated competition between episodes and columns. The yield is dropped; certainty takes its place.
- **Its own risk:** replaying a moment many times is pseudo-evidence and inflates certainty. The learned π for replayed writers can learn to be small; log the share of Λ contributed by replay, and keep A5 (uniform replay) and a no-replay arm.

### Training on the home desktop (2–3 picks, from EB and EC)
1. **The map family: EC1's code base with EC6 as its certainty setting.** One implementation trains EB1 (n_H = 1), Gated DeltaNet (two arms), the two-rate model, EC1 (the yield) and EC6 (certainty), at equal state. It answers four questions in one run: does the late write help, does the size split help, does certainty help, and which of size or certainty decides what lasts. Estimate: EC1's 40–45 GPU-hours plus about 10–15 for EC6 and its OU and per-slot baselines (frozen Λ is already the GDN arm).
2. **EC2,** with A1 (EB2's claim), A1′, A2, A4, A5 and A7 (EB4 as written). The episodic and consolidation line, and the only pick in which a singular moment can be kept exactly (after S1's repair). Its decision rule against A1 and A2 is pre-registered. Estimate 25–35 GPU-hours (2.2–4.5 h per epoch; A1′ cheap).
3. **EC3,** with its J-B arm, the long-bin arm (S1) and the scannable GLA arm. The only dynamical-system line, different in kind, and cheap (0.45–0.9 h per epoch). Estimate about 10–15 GPU-hours.

About **85–110 GPU-hours** in all, inside EB6's plan. **Not picked for the first runs, not out:** EC5 (its nesting of the whole-session Transformer is valuable, but its N-full arm is the harness's own baseline and its memory is EC2's structure with a weaker transfer; a second wave once S1 is repaired) and EC4 (stage 0's measured event rates come first; its J-M join should be written before it is trained). EB2 and EB4 are covered by EC2's arms, EB5 by EC3's flags, EB1 and EB3 by the map family.

All run under EB6's harness with the v2 amendments and G1, G2 and G5 applied uniformly.

---

## 8. Provenance spot checks

| Claim | Checked against | Result |
|---|---|---|
| EC6: memory that carries its own uncertainty, a floor on certainty (X1 U10) | X1 U10: "a diagonal Kalman step. Carried repair (CF4): Q > 0 so certainty has a floor" | **Holds.** Λ₀ in information form is CF4's floor, as EC6 says |
| EC6: evidence-counted gain (X3 B2) | X3 B2: "fast writing into new or uncertain slots and slow writing into well-evidenced ones" | **Holds**, here per association with a learned π |
| EC6: forgetting in the variance (X3 B6) | X3 B6: "only evidence moves means" | Cited as **kin**, and the difference (means move in proportion to lost certainty) is stated. Holds |
| EC4: point-process likelihood (X2 I29) | X2 I29: λ over "his onsets (turn starts, backchannels, smiles, gaze shifts)" | **Holds, and improves on the source:** the named onset list is replaced by unnamed units, and EC4 says so |
| EC4: event-gated write (X2 I9) | X2 I9: "with what counts as an event learned rather than named" | Marked "changed": the event is a frozen unit change. Honest; it is EC4 S1 |
| EC4: "an empty season preserves, a full one thins" (X2 I20) | X2 I12 has that line; I20 is forgetting by time since his last event, against his rhythm | **Misattributed** (EC4 m5). Kin to I12; I20 not used |
| EC5: origin split (X2 I1) | X2 I1: a linear state split by source, h = h^own + h^his exactly | **Stretch** for the normalised read (EC5 m4); exact for the numerator |
| EC5: forgetting gated by time since seen (X2 I20) | as above | Cited as **kin only**, the rhythm-relative form said to be left out. Holds |
| EC3: a silent part that changes response, not display (X1 S3) | X1 S3: a hidden half that sets the poles; "the property kept is 'state that changes response but not display'" | EC3 uses the property, not the pole form, and says "(its property)". Holds |
| EC1, EC2, EC6: values filled in by what followed (X1 S8) | X1 S8: keys at τ, values "written later, as each horizon passes" | Holds; in a map (EC1, EC6) as EB3, in a ring (EC2) as the source |

I found no invented citation. The new-field designers (EC4, EC5, EC6) list what they read in the original and what they cite only by name, which is the practice the brief asks for.

---

## 9. Slots for round ED (a deepening round)

### If ED starts before 2026-12-23 03:00 KST: six designers, three critics

| Slot | Kind | Task |
|---|---|---|
| **ED1** | deepening (most promising) | **The map family with two answers, one code base.** EC1's code base with line (2) selectable as the yield (S) or certainty (Λ, EC6), at equal state; the read's spread from Λ in the certainty setting; every EC critic repair (ω_min onto the singular-evening row, sampled; `partner_drain` on the other-person rows under one map, G3; the clip sampled, G1; a words group in `k4_write`, G5; underbraced sub-expressions; per-slot normalised innovation into the slot forgetting head, EC6 m4). One recipe, one forward pass per setting, memory and time per epoch, implement-ready. |
| **ED2** | deepening, join | **J-C: EC2's ring and learned replay over EC6's certainty map, in information form** (§7), three lines. Sparsemax addresses; `keep_singular` as the ring's eviction configuration (EC2 S1); `store_persistence` separated from consolidation pressure (EC2 m2); learned standing coefficients (m3); A7 and the yield setting as arms. State what the map converges to with replayed evidence and how replay inflates certainty. |
| **ED3** | deepening | **EC3 with the long bins.** The 5-bin layout to 60 s as a paired default (S1); gaps to 1 day (m1); the low-dimensional ablation (G4); R1-effect as a neutral row (m3); his word row under K4 (G5). Keep J-B and the main arm in one line, and the GLA scannable arm. |
| **ED4** | deepening (boldest) | **EC4's J-M: an event-time state relaxing toward a lived map,** three lines, closed form between events. The tokenizer repairs (`unit_rate` grid, A1 decisive, optional L_pred-only fine-tuning, S1); a need port into the gate input and a `need_acts_stored` row (m1); `slow_rate_bounds` (m2); the low-dimensional ablation. Say what the map holds that 240 cells could not. |
| **ED5** | deepening | **EC5 with a correcting memory.** `memory_write = delta` as the default at eviction (S1), additive as the arm; r_drain as an input (m1); K4 weights on L_code (m2); a one-layer setting that is exactly EC2's A5′ in two towers, so the two structures meet in one comparison. |
| **ED6** | deepening, specification | **Harness v3 and the home-desktop plan for the picks.** One table of configuration rows used identically by every entrant (the singular-evening row with every cap, floor and clip sampled including ∞; gaps [10 s, 1 day] plus 0; `absence_clock`, `partner_drain` and its object per entrant; K4 loss weights for face, voice, words and L_code-type targets; ϑ_N rows); the low-dimensional ablation per entrant; leak tests for the `lived`, `history` and native event tables; the GPU-hour schedule for the 2–3 picks with the decision rules fixed in advance. No candidate operation. |

### If ED starts after 2026-12-23 03:00 KST: two designers, one critic

| Slot | Kind | Task |
|---|---|---|
| **ED1** | deepening | As above: **EC1's code base with the yield and certainty settings,** implement-ready, with the shared configuration rows of ED6 folded in (they apply to the other picks unchanged). |
| **ED2** | deepening, join | As above: **J-C, EC2's ring and replay over EC6's certainty map,** with EC2's S1 repair. If it cannot stay at three lines, EC2 with its repairs instead, saying why. |

The single critic covers all three angles. EC3, EC4's J-M and EC5's delta memory wait for a later round; nothing in them is out.

---

Nothing was trained or run on data, no switch is decided, and no fixed text for Claude is proposed.
