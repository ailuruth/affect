# Critic CCEG3: goal and principles, round EG

**Angle.** The operator's decision of 2026-12-21 (at most three equations; learned, not derived; trained end to end on Seamless Interaction; no named situations or behaviours; every objection with a repair; comparison with attention, SSMs and memory networks; implementable), brief.md's Principles 1–10, provenance, and CCEF3's shared repairs G1–G5 checked in every file. Standing checklist: K4 with the corrected word clause and reading (iii)'s two labelled forms; ϑ_N; `own.time` and `mourn.drains`; what `partner_drain` acts on; the singular evening at every level and the keep criterion; erasing or overlaying and `cause_birth`; `seek.forecast` and its guard; the permanence floor; nothing decided; no fixed Claude text; whether EG6's table represents every switch faithfully and labels no default.

A **ruling** below says only whether a design leans on a switch, and which repair makes it neutral. No switch is decided.

---

## Equation count (first)

All counts are the files' own, checked against their written lines. "Longer/shorter" compares written length of the same lines with the EF parent.

| Design | Parent | Equations (parent → EG) | Longer or shorter | Where the length went |
|---|---|---|---|---|
| EG1 map-code-base v2 | EF1 | 3 → 3 | **longer**: C delta line +7 %; hosted cause +0.4 %, vol +1 %, td +0.5 %, td-C +10 % against EF1-C/slot | additive certainty line (2C) with leave-one-out; per-moment weights fixed at birth |
| EG2 one cause per moment | EF4 | 3 → 3 | **longer**: +9 % (135 against 124 tokens); +30 % against EE1-C/slot | carried posterior per moment in line (1); `cause_birth` levels |
| EG3 TD futures, calibrated | EF6 | 3 → 3 | **longer**: V +1 %; C main arm +10 %; A arm +19 % | (1 − γ²) in err_var; B(τ) ≥ 0; certainty line |
| EG4 HGF, step-keyed | EF5 | 3 → 3 | **longer**: +3 % (94 against 91) | κ²-weighted step; signed μ through tanh |
| EG5 familiarity or precision | EF2 | 3 → 3 per arm | **longer**: count arm +3.3 %, KDN arm +2.7 % | scale tie; tied process noise |
| EG6 harness v6 | EF3 | exempt | exempt | — |

Every entrant stays at three. Every entrant is longer than its parent, each by repairs the EF critics asked for; none grows a fourth line. EG3's A arm (+19 %) is the largest growth and is an arm, not the main form. **No design is struck on count.** Stored state that is not an equation (EG1's trackers, EG5's γ̄ running sums, EG2's carried posterior table) is counted the same way in every file: carried sums are bookkeeping under the cumulative-sum convention, provided they are listed as stored state (see EG5 ruling).

---

## Summary

| Design | Serious | Minor | Verdict |
|---|---|---|---|
| EG1 | 1 (H2) | 4 | **Most promising.** G1 is now met by construction; the remaining lean is the floor's levels (shared). |
| EG2 | 2 (overlay at A drifts; H2) | 3 | `cause_birth` is now neutral in training; "overlay at A" is a soft level that hardens live. |
| EG3 | 2 (key route absent from G5; H2) | 3 | **Boldest.** Guard is sound and labelled too broadly; the bootstrap key is not a weight but must be on the G5 row. |
| EG4 | 2 (log1p at "off"; H2) | 4 | log1p is a bound on one moment at "off"; the file's own fallback repairs it. |
| EG5 | 1 (tie on level-dependent results) | 3 | γ̄ is neutral on average and is stored state; "tie to KDN" is engineering only for a null at every level. |
| EG6 | 1 (H2, owned here) | 3 | Every switch on the open list has one row with all recorded levels and no default; three cells need repair. |

---

## Standing checklist

| Item | EG1 | EG2 | EG3 | EG4 | EG5 | EG6 |
|---|---|---|---|---|---|---|
| ≤ 3 equations, learned | yes | yes | yes | yes | yes per arm | exempt |
| Named situations or behaviours | none | none | none | none | none | none |
| G1 (no learned weight reads the written moment's own size at off) | **met** (weights fixed at birth; feeds only at learned) | met for line (1); rates see bin-0 innovation (H1) | met for gains; key reads present innovation (objection 2) | heads stored at t_i, met; log1p bound (objection 1) | met (gate reads context and c) | harness rule + invariance test |
| G2 (gate neutral = ordinary moment's gate) | replay d₁ = 1/(ν_d + 1) | n/a (evidence conserved) | n/a | n/a | γ̄ (ruling) | T-G2 |
| G3 (joint keep-with-cap) | yes | yes | yes | yes | yes | binds all |
| G4 (one keep code; keep.decay own bit) | yes; hold own bit | hold tied to `exempt` (H3) | hold tied to `exempt` (H3) | hold tied; provenance wording (m) | yes | one code |
| G5 (size → persistence column) | "C neutral at off" overstated (H1) | table present (H1) | "C neutral at the write" misstated (S) | present | present | column |
| K4 word clause (factor 1 meets w-L and w-V when nothing credits an act; 0 broader, labelled) | correct | correct | correct | correct | correct | correct |
| (iii)-kept / (iii)-excluded labelled | yes, ½/½ | yes | yes | yes | yes | yes (ruling) |
| ϑ_N | no effect | none | none | none | none | no effect |
| `own.time` | clock + `gap_replay` + budget | clock | clock; no TD on gap | clock | clock | row complete |
| `mourn.drains` / `partner_drain` object | his lived part; not drawn | his pool; scope labelled | (M, V) row-local; not drawn | (M, A); `drain_changeability` (ruling) | `drain_precision` "yes"; `drain_trained` arm | row complete, not drawn |
| Singular evening, every level scored; keep criterion | yes; common/own ½/½ | yes; own b̃ | yes; whole/present/common | yes | yes | rule 3 |
| Erasing/overlaying; `cause_birth` | held set + store | drawn 1/3 each (ruling) | erase only; overlay not representable (labelled) | overlay by A | coverage | row |
| `seek.forecast` and guard | T46 | C24 | §5.4 guard (ruling) | none | none | T-SF + handle row |
| Permanence floor | {0, 1/h, 1/10 min} (H2) | same (H2) | same (H2) | same (H2) | harness's (H2) | same (H2) |
| Nothing decided; no Claude text | yes | yes | yes | yes | yes | yes |

---

## 0. Shared objections (counted once per design where they apply)

**H1 (minor, every map entrant). Forgetting-rate heads see the present innovation through x at "off".** EG1's `build_x` carries bin-0 innovation × m and the summaries; EG2's x carries the bin-0 innovation of moment t − 1 and the last closing's birth mass; EG5's clock reads every frame. These are rates, not per-moment weights, so G1 is not broken. But a rate head can learn "forget faster after an unusual stretch", which is a size-to-persistence coupling at "off", and the G5 columns that say "neutral at off" (EG1 §7.1, EG3, EG2's table) say more than the code does. EG1 §7.1 itself states this ("reported, not removed"); the column does not.
*Repair:* write the coupling into each G5 column ("rates read present innovation; coupling learned, logged"); log the rate response to Z beyond the 99th percentile at "off" beside EF5's A log (EG6 §10). Masking the innovation from rate heads is an optional labelled arm, not required.

**H2 (serious, every entrant through EG6 §4.6). The permanence floor's levels lean toward "none".** Levels {none, 1 h, 10 min}: under the gap law training gaps run to a day, so every non-none level erases essentially everything lived across an overnight gap. Scored at every level, the floor's levels will all lose by a wide margin to "none", which reports the cost of erasing, not the cost of a floor. The operator would read the floor as unaffordable at any level, which is information that leans.
*Repair:* log-spaced levels that span the gap law, e.g. {none, 1/week, 1/day, 1/h} at equal shares (1/week ≈ none inside training, labelled so); keep_vs_floor drawn as now; the levels are the operator's, the harness only spans them. Each file copies EG6's row; the fix lives in EG6.

**H3 (minor, EG2, EG3, EG4 against EG1). Hold has two meanings.** EG1 has hold as its own bit with an accumulated-deviation criterion, and says hold is supported only for size and certainty (other settings raise, T45). EG2, EG3 and EG4 implement hold only under `keep.decay = exempt` and say it "works unchanged" for their lines. That couples two G4 bits and contradicts EG1.
*Repair:* EG6 owns one layout: hold is its own bit; where the hosted line cannot support it, the row is "not implemented" for that line (as EG1's T45 says), not folded into `exempt`.

---

## 1. EG1, map-code-base v2

**Strongest form.** The same three lines as EF1, now with G1 met by construction: every per-moment weight is fixed at the moment's birth from c and stored in the ring, so the written moment's own size cannot reach its weight; surprise feeds (w_g E, v_g ē) exist only at "learned". The additive certainty line removes the subtraction instability. Hold, store, replay budget, K4 phase, bias run and every coordinate drawn at equal shares make it the one entrant that represents almost every switch with an explicit row. It is learned throughout and names nothing.

**Ruling: G1 by weights at birth, feeds only at "learned".** Neutral. At "off" no learned quantity reads the written moment's size (V6 test); at "learned" the feeds are what "learned" means. The leftover derivative check ("≥ half at 1 SD beyond 10 SD") is redundant with V6 and harmless.

**Ruling: hold by accumulated deviation.** Neutral as a construction, because it is stated as always the accumulated deviation and labelled; see m1 for its quota.

**Ruling: "every switch coordinate drawn at equal shares".** Holds as written for ℓ (0.2 each), keep unset ½, criterion, keep.decay, hold, keep_vs_floor, r_min, ψ, ring_seconds, `gap_replay` budget, hosted rows; self/k4_write at (0.4, 0.2, 0.4) is CCEF3's corrected share. The K4 phase (last 20 %) with the bias run is not a lean: the bias run measures what the phase costs.

**Ruling: permanence-floor row.** One row, `keep_vs_floor` drawn, no default. Its levels carry H2.

**Objections.**
- **S1 = H2.** *Repair* above.
- **m1. Hold by percentile is a quota.** Top n_k entries by |M − W₀| ≥ κ_h percentile are held whether or not anything singular occurred, and the tracker computed over held entries ratchets upward. *Repair:* compute the percentile tracker over unheld entries only; label hold "broader than singular: a fixed tail share"; log the share held without a keep trigger (EG6 §10 already lists it).
- **m2 = H1.** §7.1's G5 column says C is neutral at off; the rate heads read inn0. *Repair* above.
- **m3. "Held permanent up to displacement"** should say what the floor does to held entries under each `keep_vs_floor` value. *Repair:* one sentence in the row.
- **m4. ψ under EE2's definition is owed** (EG6 [P-EG1]). *Repair:* adopt EE2's definition in the file.

**Serious count: 1.**

---

## 2. EG2, one cause per moment

**Strongest form.** A cause model in three lines: each moment carries a posterior over causes in a dense table, outcomes file into the chosen cause, and a new cause opens when the old ones fit badly. It is the only entrant whose revision behaviour (keep the old beside the new, or absorb) is itself an operation, so "erasing or overlaying" has a native lever. Evidence is conserved, so G2 is vacuous.

**Ruling: is `cause_birth` now neutral?** Yes, in training. Erase is reachable and exact (α_floor 10⁻⁶ and O built from context rows at bin 0 only, C17); overlay at A and learned are reachable; each is drawn at 1/3 for the stream's lifetime; every rule is scored at every level; the operator's α replaces the head (C22). EG6's T-CB tests the erase side.

**Ruling: is "overlay at A" a fair level?** Not quite. It is a soft level (a large fixed α: each unborn column weighs one lived second), not an exact side like erase, and its meaning drifts with the count mass: with r_min = 0 and months of life, counts grow without bound and the CRP prior hardens (the file says births become rare). Live, overlay at A slides toward erase. A level that drifts toward one side leans toward it.
- **S1.** *Repair:* a scale-free overlay, α = A_rel · (N_t + 1), so the probability of a new cause at equal fit stays constant over life; state in the row that erase is a construction and overlay is a level; report births per lived minute at each level over the long run.

**Other objections.**
- **S2 = H2.** *Repair* above.
- **m1 = H3.** Hold coupled to `exempt`.
- **m2 = H1.** Rates read bin-0 innovation and birth mass. *Repair:* G5 column says so; log.
- **m3. Own keep statistic b̃ is identical at every `cause_birth` level**; under erase it reads a different object (one cause absorbs). *Repair:* say so in the keep row; no change to the statistic.

**Serious count: 2.**

---

## 3. EG3, TD futures, calibrated

**Strongest form.** The state is a set of discounted futures learned by temporal difference: what she expects to follow, at several horizons, with calibrated error (the (1 − γ²) variance term) and a certainty line as main arm. It is the only entrant whose state is about the future rather than the past, which is the boldest reading of "learned, not derived", and it compares directly with successor representations. Gains come from c_{t−1}, so G1 is met for weights.

**Ruling: the `seek.forecast` structural guard.** Neutral as a test of present code (one door, fx-graph test, gradient probe, import lint, no external key method, handle row, note beside the switch). But it is broader than `seek.forecast = off`: it forbids any act-scoring path, including one that scores her own body, while the record's "off" is the separable or interventional direct effect, not "no path". *Repair (minor m1):* label the guard "encodes no act path; broader than off; not the record's direct-effect form", as EG6 §5.10 item 3 already says for the switch.

**Ruling: the learned bootstrap key routing around a singular moment (logged, not prevented).** Not a lean on the row, because the key is an index, not a weight: it selects where the future is read, not how much the moment counts. Prevention is not required. But the G5 column says C is "neutral at the write", and the key k_t is read from c_t, which carries i1, the present innovation: a large moment can move which future it bootstraps from, and so how long its effect persists.
- **S1.** *Repair:* add the key route to the G5 column; add an invariance diagnostic (the derivative of the write with respect to f_t through k_t against the direct route) beside the outlook-shift log; report at every level. No change to the operation.

**Other objections.**
- **S2 = H2.**
- **m2. self_write / k4_write drawn at (0.25, 0.25, 0.5)**: v5's shares, under which factor 0 gets half the streams of factor 1. *Repair:* (0.4, 0.2, 0.4) as EG6 §3.1.
- **m3 = H3.** Hold tied to `exempt`.
- Erase only, overlay not representable: labelled in the file; not an objection.

**Serious count: 2.**

---

## 4. EG4, HGF, step-keyed

**Strongest form.** A learned hierarchical Gaussian filter: associations with their own volatility, a κ²-weighted step checked against the original equations, signed modulation μ that can make volatility raise or lower learning, own intervals from ring key mass. It is the only entrant that learns how changeable each association is, and it keeps heads stored at birth (V6*, stricter than G1).

**Ruling: log1p error form at "off".** A bound on one moment, not a form. log1p(Z²) is the Cauchy (Student-t, ν = 1) loss; its influence redescends: the derivative at 10 SD is about 0.2 of that at 1 SD, so it fails the harness's own "half-derivative beyond 10 SD" check and caps how much one large moment changes volatility. At "off" that is the dilute side wearing the name off. Rule 5 compounds it: log1p replaces the squared form if the squared form fails the alive check at "off" (μ collapse, clamp share ≥ 1 %), which lets glitches at "off" choose the bound.
- **S1.** *Repair:* the file's own O5 fallback: the squared form at "off"; log1p only at "learned" and the dilute levels (or as a labelled arm); rule 5 triggers only on behaviour at non-off levels; off-level clamp share and A's response beyond p99 reported in G5 (EG6 §10 already logs it).

**Ruling: signed μ initialised at 0.** Neutral: both signs reachable through s_g · tanh(a_μ), the start is at neither, and μ ≥ 0 is an arm, not the default. Show the data's sign beside the switch.

**Ruling: `drain_changeability = yes` as the record's neutral scope.** Holds under per-partner maps (CCI3: every memory and coefficient specific to him). Under one map, the other-person rows also hold what his seat wrote about her, so "yes" drains a mixed object. *Repair (minor m1):* qualify the label: "neutral scope under per-partner maps; under one map, mixed (labelled)", as EG6 §5.9 does for EF1.

**Other objections.**
- **S2 = H2.**
- **m2. §8's keep row says "exempt: the touched entries enter EF1's held set"**, contradicting hold.py's accumulated criterion and the file's own line 610. *Repair:* one wording.
- **m3 = H3.** "Hold works unchanged" for volatility, against EG1's T45.
- **m4. τ under (i) is derived from keys built from c** (broader than (i)). *Repair:* label "(i), τ from c".

**Serious count: 2.**

---

## 5. EG5, familiarity or precision

**Strongest form.** Two arms in one family, decided by data: a convex count (familiarity) and KDN precision with tied process noise. The gate reads only key context and c, so G1 is met by construction; the dilute side is the shared data clip at ±2ℓ; K4 is drawn per stream lifetime. It is the cheapest serious memory-network entrant (central ≈ 32 GPU-hours).

**Ruling: the mean gate γ̄ at "off".** Neutral on average: it is the ordinary moment's gate (G2), computed over unflagged entries without gradient. Two cells need care. (a) The flag fires on the harness common statistic at any frame of the key moment **or** on the box; a box-only flag where the gate cannot see size overrides a gate that was already blind to size. *Repair (minor m1):* override only entries whose key moment is flagged; keep γ(context) elsewhere. (b) γ̄ is **stored state**: two cumulative sums carried across chunks (72 numbers). It is not an equation under the cumulative-sum convention, as EG1's trackers are not. *Repair:* list it as stored state in the state inventory.

**Ruling: "a remaining tie goes to the KDN arm".** Engineering when the two arms are null against each other at every level and keep code: something must be built, and the file labels the choice. It becomes a lean because rule 2 needs the same sign at every level: a level-dependent result (count wins at some levels, KDN at others) is then a "tie", and the tie-break hands KDN the levels where it lost.
- **S1.** *Repair:* split the two cases: a null at every level → KDN, labelled engineering; a level-dependent result → both arms kept and reported per level, as EG3's rule 2 does.

**Other objections.**
- **m2. `drain_trained` arm** (EE5's drawn drain) at the gate. Drawing a drain while the same partner returns teaches compensation (CCEE3). As a measurement it is fine. *Repair:* label "diagnostic, never adopted".
- **m3. Floor "levels are the harness's"**: carries H2 through EG6; and §7.9's prior-pull placement is useful (see context notes).

**Serious count: 1** (H2 counted under EG6, which owns the levels).

---

## 6. EG6, harness v6

**Strongest form.** One harness that tabulates every entrant as written, binds G1–G5 as harness rules with tests, keeps one keep code and one common statistic, one permanence-floor row, a K4 phase on born streams with a bias run, a cross-family slice, every level reported side by side with "headline" and "robustness" struck, and a §5.12 table that gives every open switch one row with its recorded levels and no default. Its §12 answers every EF critic objection with a repair and a location.

**Ruling: does the table represent every switch faithfully and label no default?** Yes, with three cells to fix. Each switch on the open list has a row; levels are as recorded; "no place" is used only where no entrant has a quantity to act on; §13 lists every switch as not decided. `cause_birth`'s training cell still reads "pending EG2's erase side": EG2 now supplies it (fill in).

**Ruling: permanence-floor levels {none, 1 h, 10 min}.** Lean toward "none" (H2). **S1.** *Repair:* log-spaced levels spanning the gap law, equal shares, `keep_vs_floor` drawn, slice value none (unchanged).

**Ruling: (iii)-excluded leaving out her recorded inputs as well.** Faithful: (iii) excludes her recorded data from what his model learns, and her channels in x_w are her recorded data; removing only her targets would let her data shape his read through conditioning, which is the narrower form. *Minor m1:* the "targets-only" form, named narrower and not drawn, should be labelled "narrower than (iii)-excluded" in the reading list so the cost of her context (his rows lose conditioning on her) is visible when the operator compares forms.

**Ruling: "the prior pull on means is the permanence floor" as a question.** Raised properly: the row says no operator row is wired, gives placement, and says whether the pull is the floor or a separate coordinate is not decided. One fact should sit beside it (*minor m2*): every entrant builds the pull in (relaxation toward W₀, Λ₀, A₀, V₀ at learned rates), so "off" is not represented; the pull and the floor act on the same rate from opposite ends (pull off ⇒ rate ≡ 0 on means, permanence forced; floor ⇒ rate ≥ r_min, permanence forbidden), so they are not the same switch, and EG5 §7.9 notes that removing the pull loses the non-expansion bound. *Repair:* write that fact into the row; no level drawn.

**Other objections.**
- **m3. `drain_trained` arm** in §5.9: label diagnostic, never adopted (as EG5 m2).
- [owed] cells for EG1's budget naming and EG3's shares follow from the objections above.

**Serious count: 1.**

---

## 7. The rulings, in one place

| Design | Question | Leans? | Repair to neutral |
|---|---|---|---|
| EG2 | `cause_birth` neutral? | no, in training | — |
| EG2 | overlay at A fair? | yes, drifts to erase live | α = A_rel (N_t + 1); erase labelled construction, overlay level |
| EG4 | log1p at off: form or bound? | bound on one moment | squared at off; log1p at learned/levels or arm; rule 5 off-level trigger struck |
| EG4 | signed μ at 0 | no | data's sign shown beside switch |
| EG4 | `drain_changeability = yes` | neutral under per-partner maps | label mixed object under one map |
| EG5 | γ̄ at off | neutral on average; stored state | flag on key moment only; list as stored state |
| EG5 | tie → KDN | engineering for a null at every level; lean for level-dependent | keep both arms when level-dependent |
| EG3 | `seek.forecast` guard | no, but broader than off | label "no act path; broader than off" |
| EG3 | bootstrap key around a singular moment | not on the row (index); G5 misstated | key route in G5; invariance diagnostic; log |
| EG1 | weights at birth; feeds at learned | no | — |
| EG1 | hold by accumulated deviation | no; quota | tracker over unheld entries; label |
| EG1 | equal shares | no | — |
| EG1/EG6 | floor levels | yes, toward none | log-spaced levels spanning the gap law |
| EG6 | (iii)-excluded without her inputs | no, faithful | label targets-only as narrower |
| EG6 | prior pull vs floor | raised properly | add "pull built in; opposite ends of one rate" |

---

## 8. Principle fit

- **Learned vs derived:** all five learn every weight; EG4's HGF form is a derived skeleton with learned heads, as EF5 was; EG3's discounts are learned.
- **Named situations:** none in any file. No emotion variable, no classifier (Principles 1–2).
- **Breadth:** EG1 covers the most rows; EG3 the most distinct object (futures); EG2 the only native revision lever.
- **Others read through own body (P3, D171):** unchanged from EF; partner rows are mirrored, not labelled.
- **Claude never reads numbers (P4):** no file wires a handle; EG3's R1-effect row is "not proposed, not wired".
- **Homeostasis, not reward (P6, D172):** no entrant scores acts; EG3 is one linear head away and the guard holds it there.
- **Provenance:** EG4's HGF equations checked against the original (Mathys et al. 2011, eqs. 30/32/34); EG3's TD and successor-feature lineage cited; EG2's CRP prior stated. EG4 §8's held-set wording is the only provenance slip found.

---

## 9. Picks and joins

**Most promising: EG1.** Three lines, G1 met by construction, every switch with an explicit equal-share row, the store tier optional. Its only serious objection is shared and fixed in EG6.

**Boldest: EG3.** A state of learned discounted futures is a different object from every other entrant and from the baselines; it carries the one design-level risk worth carrying (the key route) with a log.

**Joins (≤ 3 equations each):**
1. **EG2 inside EG1** (as EF4 inside EF1): cause posterior per moment hosted on EG1's line (1), C/slot shared. Three lines.
2. **EG2 with a TD target:** causes of discounted futures: EG3's target in EG2's filing line. Three lines.
3. **EG3-A = EG4 on TD:** volatility on the TD error. Three lines.
Refused: cause × volatility (four lines); volatility or cause with the store (four).

**Training picks from all rounds since EA:**
1. **EG1** (EF1 v2), with the bias run.
2. **EG2 inside EG1** (EF4's line hosted), with scale-free overlay.
3. **EG3-C** (EF6-C), the calibrated TD main arm.
EG5 stays the first second-wave slot; EG4 after its log1p repair.

---

## 10. Slots for round EH (deepening)

**Six designers:**
1. **EH1:** EG1 frozen as built; m1 (hold tracker over unheld entries), ψ by EE2, G5 column with H1; nothing new.
2. **EH2:** EG2 inside EG1 with scale-free overlay; an arm with EG3's TD target (join 2).
3. **EH3:** EG3-C deepened: key route in G5 with the invariance diagnostic; (0.4, 0.2, 0.4); guard labelled.
4. **EH4:** EG4 with the log1p ruling applied; hold as its own bit; EG3-A as join 3.
5. **EH5:** EG5 arm rule split (null → KDN; level-dependent → both); γ̄ on key-flagged entries.
6. **EH6:** harness v7: floor levels spanning the gap law; one hold layout; `cause_birth` filled; prior-pull fact; picks priced.

**Two designers:**
1. **EH1:** EG1 with the harness v7 items folded in (floor levels, hold layout, G5 columns), priced as the first wave.
2. **EH2:** EG2 inside EG1 with scale-free overlay (alternative: EG3-C, if the operator prefers the boldest over the second pick).

---

## 11. Context notes for existing open switches (nothing asked)

- **Permanence floor.** At {none, 1 h, 10 min} every non-none level erases across a night; the scored cost would be the cost of erasing. Levels that span the gap law would show what a floor costs at each scale.
- **Erasing or overlaying / `cause_birth`.** In EG2, erase is exact and overlay is a level whose meaning depends on how much she has lived; at fixed A it drifts toward erase over months.
- **Singular evening.** In EG4, the log1p form at "off" is a bound on one moment (a dilute level by another name); the squared form is the off form.
- **`mourn.drains`.** Under one map, any drain on his rows also drains what his seat wrote there about her (EG1, EG4); per-partner maps make the object his alone.
- **`seek.forecast`.** EG3's guard forbids any act path; the record's "off" form (the direct effect) is narrower than that and is not computable in any entrant yet.
- **Prior pull on means.** Every entrant builds it in; it and the floor act on the same rate from opposite ends.
- **K4 (iii).** The excluded form removes her channels from his read as well as her targets; it costs his rows the conditioning on her context.

---

No experiments, training, simulations or data access were run for this review. No operator switch is decided, and no fixed text for Claude is proposed.
