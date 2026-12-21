# Critic CCEI3: goal and principles, round EI

Critic: CCEI3. Angle: goal and principles. Date: 2026-12-21.

Read for this review:
- the round brief (00-brief.md);
- EI1 (code base v4), EI2 (harness v8), EI3 (dyadic coupling), EI4 (continuous-time events), EI5 (internal models of the other) and EI6 (persistence across timescales);
- problem-core-operation.md (both operator decisions);
- brief.md (repository root; Principles 1 to 10 and S0);
- report.md (the open list, the context notes for rounds EA to EH, Report 133);
- critic-CCEH3 (in full), CCEF3 (G1 to G5) and CCEG3 (H1 to H3);
- EH1 §7 and §8, and EB6 §2.3 (the contents of κ_t).

This review decides no operator switch and proposes no fixed text for Claude. A ruling below says only whether a design leans on a switch, and which repair makes it neutral.

---

## 1. Equation count (first)

The operator's cap is three display lines. Tokens are counted with the round's counter (len.py). Each design is measured against its stated footing: EI1 against EH1; EI2 is exempt; EI3 to EI6 against the shortest EH design covering the same ground.

| Design | Lines | Tokens | Footing | Change | Within the cap? |
|---|---|---|---|---|---|
| EI1, base S / C | 3 | 273 / 354 | EH1-S / EH1-C | 0 % (identical) | yes |
| EI1, vol / td-spread / td-C | 3 | 278 / 257 / 193 | EH1 | 0 % | yes |
| EI1, cause | 3 | | EH1-cause | −0.7 % | yes |
| EI1, vol × td | 3 | | EH1 vol + td | +2.0 % | yes |
| EI1, cause × td | 3 | 310 | EH3 | +3.7 % | yes |
| EI1, all blocks with EH3 hosted | 3 | | EH1 | +1.0 % | yes |
| EI2 (harness v8) | none | none | exempt | none | exempt |
| EI3, coupling | 3 | 307 | EH1-C (354) | −13 % | yes |
| | | | EH1-S (273) | +12 % | |
| | | | td-C (193) | +59 % | |
| EI4, events | 3 | 283 | EH4-C (223 in EI4's count) | +27 % | yes |
| | | | td-C on EI1's footing (193) | +47 % | |
| | | | EH1-S | +4 % | |
| EI5, inverse models | 3 | 384 | EH1-S | +41 % | yes, but the largest growth in the round |
| | | | EH4-C | +72 % | |
| EI6, chain, primary | 2 | 231 | EH1-S (246 by len.py) | −6 % | yes |
| | | | EH5-V | −2 % | |
| EI6, with momentum | 3 | 282 | EH1-S | +15 % | yes |

Every entrant is within three lines.

- **EI5** pays most for its ground: three slots and paired generator and inverse heads. That price is defensible only if Principle 3 is actually served (see §2.5).
- **EI6's primary form** is the only entrant that is shorter than its footing and still nests it exactly (EH1-S is the chain at m = 1).
- **EI4's growth** is the closed-form compensators. Those are the price of a point-process likelihood, not added vocabulary.

---

## 1a. Summary table

| Design | Learned or derived | Named categories smuggled in? | Principle claims, checked | Serious | Minor |
|---|---|---|---|---|---|
| EI1 | learned (L_total) | no | P4, P5, P6 hold | 1 | 3 |
| EI2 | exempt | none in the losses; κ_t's contents unstated | table faithful; no defaults | 0 | 4 |
| EI3 | learned; Kalman form derived | "partner" enters as a reset category | P3 weak: holds as stated; P2 weak: holds | 1 | 3 |
| EI4 | learned; event marks learned | no; "event" is a learned threshold, not a named act | P2 partial: holds; P10 "strongly": overclaim | 2 | 3 |
| EI5 | learned; inverse tied to self | no; "his expectation of her" is a slot, not a category | P3: overclaimed against the file | 1 | 3 |
| EI6 | learned; chain form derived (Benna–Fusi) | no; "valence-like" probe labelled as a probe | P2: probe only, labelled; holds | 0 | 5 |

---

## 1b. Standing checklist

| Item | EI1 | EI2 | EI3 | EI4 | EI5 | EI6 |
|---|---|---|---|---|---|---|
| K4: corrected word clause (met at factor 1), shares (0.4, 0.2, 0.4), both (iii) forms | yes | yes | yes | yes | yes (W5/W6 closed by P3, not by K4: minor) | yes |
| ϑ_N | no effect | row present | no effect | no effect | no effect, confirmed; G is the first possible site | no effect |
| own.time / mourn.drains / partner_drain | rows | rows | the new-partner reset decides it (serious) | rows | his slots only; drain_expectation sub-row | drain_depth sub-row (label it) |
| Singular evening and keep criterion | yes | 𝒞₀ = 55 cells | compared only at "ages" (label it) | yes | yes | yes |
| Erasing or overlaying, cause_birth | v = ½ + ½ z_A | span [10⁻⁴, 1] plus diagnostic | overlay not representable (labelled) | erase only (labelled) | erase only | write_depth (§2.6) |
| seek.forecast routes | R1–R6 | R1–R9 | two routes, guarded | counterfactual event, guarded | doors D1–D5, guarded | four routes, guarded |
| Permanence floor, prior pull, joint row | pull_means code path | §5.9: five cells | pull off ≡ a = 1, drawable | r̄ ≡ 0, drawable | β only | π_pull = 0, drawable |
| omission.stings | no place | placeholder | no place | placement fixed by construction (serious) | no place | no place |
| No term rewards his expressions | yes | yes | yes | yes | yes | yes |
| Nothing decided; no Claude text | §8 table maps no-place switches (serious) | yes | yes | yes | yes | yes |
| H1 rate log at every level | yes | required | "off" only | yes | yes | "off" only |
| G1 (no per-moment weight reads the moment's own size at "off") | yes | test present | yes | marks route (serious) | yes | yes (stated coupling via h) |

---

## 2. Per design

### 2.1 EI1: code base v4

**Strongest form.** EI1 is the freeze.
- Every line EH1 owns is unchanged.
- Every repair the EH critics asked for is delivered as code:
  - the leave-one-out guard;
  - the z_f normaliser, level-free (identity 16);
  - the outlook keep form;
  - vol × td as one module;
  - hold_stat decided by fidelity;
  - the pull_means code path, which raises on "pull off with floor > 0";
  - the floor's live columns.
- No objective term rewards his expressions. No Claude text appears.
- It is the one entrant that could be trained tomorrow.

**Objections.**

1. **Serious: the §8 configuration table maps switches that the record gives no place onto existing rows.**
   - The mappings:
     - hostile.binds → K4 readings;
     - bond.any → a K4 factor slot;
     - detach → key_detach;
     - letgo.operator → keep.decay and the floor;
     - L25/L27 → the dilute level and the keep code;
     - protest.valued → the K4 word clause, "bound at 1 by the brief", which is a misattribution: the brief binds no such thing;
     - attn.feeds → rate-input rows;
     - omission.stings → the gap replay budget;
     - ache.ages and the habit exponents → keep.decay.
   - The conflict: EH1 §8.1, EH6 and EI2 §6.11 all say "no place in any setting here". A mapping presents an existing row as that switch's realisation. That quietly answers the switch, because whatever the row's level is becomes the switch's answer. L27 (valuing her acts by their effect on him) placed on the dilute level is the clearest case.
   - *Repair:* restore EH1 §8.1's no-place list verbatim and point to EI2 §6.11 as the source of truth. The current mapping text can stay in an engineering appendix, headed "candidate placements, not realisations; each awaits its switch".

2. **Minor: the §7 "G5 table" relabels G1 to G5.**
   - It reads G2 as "retention ≥ floor", G3 as "dilute bounds the write", G4 as "hold freezes" and G5 as "response to his rate".
   - It also reads H1's forgetting-rate heads as "his rate".
   - *Repair:* cite CCEF3's definitions, and restore EH1 §7.1's size-against-persistence table as the G5 column.

3. **Minor: the hold_stat tie-break.**
   - A tie goes to "deviation kept, labelled engineering tie-break". EI2 keeps both statistics drawn ½ / ½.
   - Rule 11 says "per keep code if the winner differs by level" but does not say both stay.
   - *Repair:* defer to EI2 §11.2: a level-dependent result keeps both.

4. **Minor: encoding.**
   - The overlay value v = ½ + ½ z_A equals EI2's 0.5 + (log10 A + 4)/8.
   - EI1 lacks EI2's diagnostic cell (10⁻⁶, value 0.25).
   - *Repair:* add the diagnostic cell.

**Serious objections: 1.** All four repairs keep EI1 short, learned and unnamed.

### 2.2 EI2: harness v8 (exempt from the count)

**Strongest form.** A faithful switch table.
- §6.11 gives "no place" wherever the record says so, and placeholders for the new fields.
- §5.9 draws the joint (pull, floor) row as five cells at 0.2 each.
- §11.2 sets Rule A's 𝒞₀ at 55 cells, with every tie-break labelled engineering and "level-dependent → keep both".
- §14's entry template carries the rows "no term rewards his expressions" and "no mark or input head reads the turn labels".
- No default is labelled anywhere.

**Objections.**

1. **Minor: the z_f normaliser.**
   - §4 excludes "held and kept frames". That makes the normaliser's scale depend on the keep code, and so leaks the keep switch into every level's inputs.
   - *Repair:* adopt EI1's level-free form (identity 16).

2. **Minor: the cross-family slice (§10).**
   - The slice is fixed at "floor none with pull on (cell 2)". This is a mild lean toward pull on.
   - *Repair:* score cells 1 and 2 side by side. They are matched at floor none, so this costs one extra evaluation, not a training run.

3. **Minor: pooling under keep-set cells.**
   - Under keep-set cells the floor and pull are pooled, despite the statement "never pooled over floor levels". This follows CCEH3's own repair, so it is consistent, but the sentence contradicts it.
   - *Repair:* label it "pooled over (pull, floor) inside keep-set cells; split reported", or add the dimension.

4. **Minor: κ_t's contents are never stated.**
   - Since EB6 §2.3, κ_t has carried `who_live` and `floor_live` one-hots computed from live VAD. These are hand-derived turn categories, which CCEA3 accepted as known inputs.
   - EI2's "never inputs" covers only the offline loader labels (who, floor, silence_kind, bc_a, bc_b).
   - *Repair:* state κ_t's contents in §14, and label the one-hots "hand-derived turn categories, accepted as known inputs (CCEA3)". Alternatively, add an engineering arm that replaces them with continuous vad_live.

**Serious objections: 0.**

**Rulings on EI2.**
- *"The final set of picks is the operator's" is genuinely the operator's.* brief.md S0 records that the operator chooses the core from the candidates, and that experiments come after he picks designs to build (Q16). That is an existing recorded decision point, not a new question and not a switch. The cut order (§12.6) stays engineering, and the operator can override it.
- *The joint (pull, floor) row is neutral in comparison.* Cells 1 and 2 are matched at floor none. "Pull off with floor > 0" being undefined is acceptable as a stated fact of these parametrisations, because the floor acts through the pull's target. Each entrant needs that label in its entry.
  - EI3, EI4 and EI6 can draw the row in full.
  - EI5 can draw pull off on β only; z must be labelled "not implemented".
- *EI3, EI4 and EI6's claim that pull "off" is trainable here holds.*
  - EI3: a = 1 is a random walk.
  - EI4: r̄ ≡ 0.
  - EI6: π_pull = 0 is an exact line attractor (I4), with an engineering range guard.
  - In these entrants, H4's "off is outside every trained entrant" stops being true once they are trained. Until then, the label stands.

### 2.3 EI3: dyadic coupling

**Strongest form.** The coupling between the two people is the state.
- The design has three lines:
  - (1) a per-bin time-varying-parameter (TVP) coupling matrix Γ, updated by a Kalman filter;
  - (2) its joint certainty Σ;
  - (3) a read with actor and partner parts (APIM).
- Every term has a published lineage in dyadic psychology and macro-econometrics: Ferrer & Helm 2013, Butler 2011, Primiceri 2005, Koop & Korobilis 2013.
- It is 13 % shorter than EH1-C. It nests EH1-C or the slot by two flags. Pull off is a random walk, which is stable.

**Learned or derived.** The Kalman form is derived. The noise covariances and the projection P are learned. That is acceptable under the operator decision: the form gives structure, and every number is trained.

**Named categories.** "Coupling" is a learned matrix, not a named behaviour. "Partner" enters only through the reset (below).

**Principle claims.**
- P3, weak form: holds as stated. One shared projection P puts him in her coordinates; it is not an inversion of her generator.
- P2, weak: holds.
- P6: nothing is maximised. Holds.

**Objections.**

1. **Serious: the new-partner reset.**
   - The forward pass resets the whole state at `inp.reset | cfg.new_partner(inp)`.
   - A new partner therefore wipes the coupling, and with it what the record leaves to partner_maps, mourn.drains and the detach-like forgetting. The code decides those rows.
   - *Repair:* reset only at a life's birth. New partners go through the partner_maps row, at equal shares and with no default: either one state carried across partners, or per-partner states stored and restored by tag.

2. **Minor: the H1 rate log is kept at "off" only.**
   - *Repair:* log it at every level. At dilute levels it is bounded by the ±2ℓ clip; at "off" it is unbounded.

3. **Minor: aux_coupling.**
   - The arm is called "never adopted by loss", and is also listed under Rule A.
   - *Repair:* keep one statement. Put it under fidelity items, outside Rule A.

4. **Minor: keep rows comparable only at "ages".**
   - *Repair:* label the other cells "not comparable in EI3".

**Provenance.** The citations are consistent with the sources as recorded. "Kuelz, Boyd and Butler 2022" is unverified; mark it so until checked.

**Serious objections: 1.**

### 2.4 EI4: continuous-time events

**Strongest form.** Time between moments is a quantity, not a frame count.
- Events are learned (a convolution, squared, thresholded by the stream's own percentile at a fixed rate bank), not named.
- The state flows between events and jumps at them, as in a continuous-time LSTM (CT-LSTM; Mei & Eisner 2017).
- Non-arrival is evidence through closed-form compensators.
- Pull off r̄ ≡ 0 is stable, so the five-cell row can be drawn.
- κ_t carries only time features; the turn fields are never read.

**Named categories.** "Event" is not named. Its threshold is the stream's own percentile, and its head is trained only by the forecast loss. That passes.

**Principle claims.**
- P2 partial (total intensity as an arousal-like reading): holds as a readout.
- P10 "strongly" is an overclaim. The objective is L_harness + λ_PP·L_PP, and the factorisation is not exact. One formal core, yes; "strongly", no.

**Objections.**

1. **Serious S1: omission.stings is fixed by construction.**
   - Non-arrival enters training evidence (−Λ) and beliefs (log Λ in the read). It enters the written state only through the autonomous flow, "never by a write".
   - The record's stance rows "written state" and "compensator in the write" are unrepresentable. The architecture therefore leans to beliefs and evidence only. That answers part of the switch by construction.
   - *Repair (no new line):* add a learned non-arrival mark, an indicator that fires when the Λ accumulated since the last event of a kind exceeds its own percentile. Draw it ½ / ½ as the "written-state" level. If that is declined, label the levels "not representable in EI4" in EI2's table. In either case, draw the exposure choice (MAR against all session time) as a row, not as two gate runs settled by loss.

2. **Serious S2: G1 through the marks.**
   - Gates i and ī read which of the 16 marks fired. A larger moment crosses more marks, so at "off" the per-moment write gain reads a coarse size of the moment. It can learn a redescending function of that size.
   - TE14 perturbs the event's statistic, not the moment's features, so it misses this.
   - *Repair:* at "off" (and at dilute levels) the gates read only ε̄ (whether any event fired) and the state. The mark identities go only to the candidate (content) head. TE14′ perturbs the moment's features.

3. **Minor: the response-curve log (§8.7).**
   - "His λ after her events" must be computed from realised events only, never by injecting an event. Injection is the seek.forecast route that TE12 guards.
   - *Repair:* say so.

4. **Minor: P10 wording.**
   - *Repair:* "one core; two-term objective".

5. **Minor: the detach placement.**
   - EI4 gives detach no place. EI2's placeholder puts it near "his answers", and EI3 gives it a placement.
   - *Repair:* EI2 v9 records all three placements as candidates, deciding none.

**Provenance.** Accurate: Mei & Eisner 2017 (arXiv:1612.09328); Kidger et al. 2020 (arXiv:2005.08926).

**Serious objections: 2.** Both repairs keep EI4 at three lines.

### 2.5 EI5: internal models of the other

**Strongest form.** The first entrant that takes Principle 3 literally.
- Her generator G_k is paired with a learned inverse Ẽ_k, as in MOSAIC (Wolpert and Kawato). His frames are read through her inverse into z^•.
- inverse_grad = self: his frames never train G, Ẽ or β.
- A third slot z^⋄ holds his expectation of her, in his seat. This is the first second-order state in the competition.
- The seek.forecast doors (D1 to D5, including the second-order door and the planning loop through G) are listed and guarded with a taint check.
- partner_drain acts on his slots alone.

**Named categories.** The slots are roles in the computation, not named emotions or acts. That passes.

**Objections.**

1. **Serious: the Principle 3 claim against the file.**
   - §2 claims "His frames enter her state only through the inverse of her own generator".
   - But the context c^∘ reads his raw frames y^•_{t−1}. Those set Z^∞, A, κ, ϖ and log p for her slot, and D_θ also reads c.
   - His raw features therefore reach her state and the read outside the inverse. The claim is the design's reason to exist, so this is serious.
   - *Repair:* correct the wording. Add an arm `ctx_other = inverse` (the context sees him only through z^• and ê^•), and report it beside the share of his influence that passes through the generator path. Neither arm is a default; Principle 3's strong form is the arm.

2. **Minor: W5/W6.**
   - These are closed by Principle 3's definition, not by K4.
   - *Repair:* label them so in the W table.

3. **Minor: the pull-off cell is partial.**
   - Pull off is implemented on β only.
   - *Repair:* label z as "not implemented".

4. **Minor: the separable direct effect.**
   - The note that "the separable effect would be a cut on one input" (z^⋄) claims something about the record's direct-effect form.
   - *Repair:* check it against the record (rounds CF to CH) before anyone relies on it, and label it unverified until then.

**Ruling on ϑ_N.** No effect is confirmed: G generates her features, not her acts. EI5's G is the first site where ϑ_N could act. That is a placement fact, not a decision.

**Provenance.** Accurate:
- MOSAIC, Neural Computation 13(10):2201–2220;
- Wolpert, Doya & Kawato 2003, Phil. Trans. R. Soc. B 358:593–602;
- Rabinowitz et al. 2018 (arXiv:1802.07740);
- Baker et al. 2017, Nature Human Behaviour 1:0064;
- Gmytrasiewicz & Doshi 2005, JAIR 24:49–79.

**Serious objections: 1.**

### 2.6 EI6: persistence across timescales

**Strongest form.** EI6 replaces the single trace with a Benna–Fusi chain (m = 6).
- The chain uses a compartmental Metzler generator and matrix_exp, with write depth b.
- The primary form is two lines, 6 % shorter than EH1-S, and nests it exactly.
- The floor is a uniform leak (exact, I3). Pull off is an exact line attractor (I4).
- It is the cheapest way yet to give "larger lasts longer" a mechanism with published support:
  - Fusi, Drew & Abbott 2005;
  - Benna & Fusi 2016;
  - Kaplanis 2018;
  - Nair 2023, where r² = 0.77 across 14 animals is cited correctly.
- G1 is met: β, b and G_β h_{t−1} are all decided before the moment arrives.

**Principle 2.** The momentum probes v (valence-like: predicts minus the change of her own normalised surprise, after Eldar 2016 and Joffily & Coricelli) and a (arousal-like) are trained on stop-gradient h and only logged. Nothing reads them.
- That is compatible with Principle 2: valence is read out, not set.
- But the sign is a hand-chosen target, predictability, and the file admits this is weak.
- *Ruling:* the probe is labelled "a probe, not a valence". It must not be called her valence anywhere downstream.

**Objections.**

1. **Minor, close to serious: write_depth.**
   - write_depth {top, all, learned} is mapped as overlay ↔ top and erase ↔ all.
   - `top` is overlay by time: old content is blended and comes back through back-flow. The record's overlay keeps the old content apart. So the mapping is approximate.
   - *Ruling:* write_depth is not a new operator question. It is an entrant-specific realisation under the existing erasing-or-overlaying switch, so it is engineering in form and the operator's only through that parent switch.
   - *Repair:* label it "sub-row of erasing or overlaying; `top` approximates overlay (blend and return, not kept apart)". Keep the equal shares and the recovery-share diagnostic.

2. **Minor: drain_depth.**
   - drain_depth {all, top} is a placement sub-row of mourn.drains. "All" is the neutral scope; "top" is narrower, because back-flow undoes it.
   - *Repair:* label it as a sub-row with no default.

3. **Minor: the yield.**
   - At "off", the yield makes larger moments last longer (G5). The file states this.
   - *Repair:* carry it into the G5 column.

4. **Minor: h's feedback into the gains.**
   - G_β h_{t−1} is decided before the moment. But h reads past surprise sizes, so a coupling from size to later plasticity exists. It is stated.
   - *Repair:* log it next to H1.

5. **Minor: the H1 log is at "off" only, and the data line is inconsistent.**
   - *Repair:* log H1 at every level. Fix the data line ("face channels (23) … speech, words and the rest") to the 65 live channels.

6. **Note on initialisation.** The deep levels' rates are set by initialisation and then learned. That is learned, not derived; no ruling is needed.

**Provenance.**
- Accurate: Fusi, Drew & Abbott 2005 (Neuron 45:599–611), whose source was read as the abstract; Benna & Fusi (arXiv 1507.07580); Nair 2023; Kaplanis 2018; Mastrogiuseppe & Ostojic 2018.
- Eldar 2016 was read through a summarising tool. Say so in the source note.

**Serious objections: 0.**

---

## 3. Rulings

| # | Ruling | Effect |
|---|---|---|
| 1 | EI1 §8 maps no-place switches onto rows | Leans on hostile.binds, bond.any, detach, letgo.operator, L25/L27, protest.valued, attn.feeds, omission.stings, ache.ages, habit exponents. Neutral once the no-place list is restored |
| 2 | "The final set of picks is the operator's" | Genuinely his (S0, Q16). Not a new question; the cut order stays engineering |
| 3 | Joint (pull, floor) row | Neutral. Drawable in EI3, EI4 and EI6; β only in EI5 (label it). "Off with floor > 0" undefined, labelled |
| 4 | Pull "off" is trainable in EI3, EI4 and EI6 | True by their parametrisations. H4's label stands until one of them is trained |
| 5 | EI3's new-partner reset | Decides partner_maps and mourn.drains by code. Neutral with a reset at birth only plus the partner_maps row |
| 6 | EI4 and omission.stings | Leans to the beliefs and evidence levels. Neutral with a non-arrival mark drawn ½ / ½, or labels "not representable" |
| 7 | EI4 and G1 | Fails at "off" through the marks. Repaired by gates that read only ε̄ |
| 8 | EI5 and Principle 3 | Claim overstated. The `ctx_other = inverse` arm makes the strong form testable |
| 9 | ϑ_N | No effect in all six; EI5's G is the first possible site |
| 10 | write_depth, drain_depth | Sub-rows of existing switches, not new questions; labelled, at equal shares |
| 11 | EI6's valence-like probe | A probe, not a valence; Principle 2 compatible |
| 12 | κ_t | Hand-derived turn one-hots, accepted as known inputs; must be stated in the harness |
| 13 | Objective | No entrant has a term that rewards his expressions |

---

## 4. Picks

**Most promising: EI1 (code base v4).**
- Its single serious item is a table, not a mechanism.
- It is the freeze every other entrant is hosted in or measured against.
- Fixing §8 makes it neutral on every switch.

**Boldest: EI5 (internal models of the other).**
- It is the first entrant to make Principle 3 a mechanism rather than a projection, and the first to carry a second-order state.
- Its serious item is repairable by one arm. Its cost (+41 %) is the price of that ground.
- Runner-up for boldest is EI6. It is bolder per token, but it deepens persistence rather than opening new ground.

---

## 5. Joins (at most three equations each)

1. **EI6's chain hosted in EI1 (`second = chain`).**
   - EH1-S is the chain at m = 1, so the join is EI6's two lines plus EI1's read, which makes three.
   - This is the most economical join in the round.
2. **EI5's `key = inverse` inside EH1.**
   - Her keys for his frames come from Ẽ applied to his frame, so his frames enter only through the inverse. This is per frame, in three lines.
   - It tests Principle 3's strong form at EH1's price, without the third slot.
3. **EI4's J-a.**
   - EH1 with learned writer times: writes happen at events, and the flow runs between them. Three lines.
   - Carry the G1 repair (gates read ε̄ only) with it.

EI3 nests EH1-C and the slot by two flags. It needs no join, only the reset repair. Coupling × inverse (EI3 + EI5) is refused until it is shown in three lines.

---

## 6. Training picks (from all rounds since EA)

1. **EI1 / EH1, in both the C and S forms, with EH2 inside.** This is the frozen base. It carries every operator row, and EI2 v8 prices it.
2. **EH4-C (td-C), hosted.** It is the cheapest continuous-time footing, and EI4's J-a can be scored against it later.
3. **EI6's chain as a hosted `second = chain` arm.** It is cheap, nests EH1-S exactly, and makes "larger lasts longer" testable. EH5-P stays as the second-wave alternative if the chain is not taken.

The final set of picks is the operator's (S0, Q16).

---

## 7. Slots for round EJ (a deepening round)

**Six-designer version:**
1. EI1 v5: the freeze, with the §8 no-place list restored, the G labels corrected, the hold_stat tie deferred to EI2 and the diagnostic cell added.
2. EI2 v9:
   - enters EI3 to EI6's rows;
   - the z_f level-free form;
   - κ_t stated;
   - the slice scored at cells 1 and 2;
   - write_depth and drain_depth as labelled sub-rows;
   - the three detach placements as candidates.
3. EI5 deepened: the `ctx_other = inverse` arm, the hosted `key = inverse` join, and a check of the separable direct effect against the record.
4. EI6 deepened inside EI1: the chain as host arm, H1 logged at every level, and the yield's G5 column.
5. EI4 deepened: the G1 gate repair, the non-arrival mark or the not-representable labels, the exposure row, and J-a.
6. EI3 deepened: reset at birth only, the partner_maps row, and a read of the coupling through the inverse (only if it fits in three lines).

**Two-designer version:**
1. EI1 v5 together with the EI2 v9 reconciliation.
2. EI5 hosted as `key = inverse` inside EH1 (first choice), or EI6's chain inside EI1 (alternative).

---

## 8. Context notes for existing open switches

None of these asks the operator anything. No new question is added.

- **Permanence floor.** EI6 realises the floor as a uniform leak (exact). Its live half-life, one-month and one-year columns are present in EI1 §8 and EI2 §5.8.
- **Prior pull.**
  - The joint (pull, floor) row is drawable in EI3 (a = 1), EI4 (r̄ ≡ 0) and EI6 (π_pull = 0), and in EI5 on β only.
  - "Off with floor > 0" is undefined in these parametrisations.
- **Erasing or overlaying.** EI6 adds a depth form (write_depth). There, `top` approximates overlay by blend and return, not by keeping the old content apart. EI3, EI4 and EI5 represent erase only.
- **omission.stings.**
  - EI4 gives it its first architectural place: in evidence (−Λ) and in beliefs (log Λ). The written-state levels are absent unless the non-arrival mark is added.
  - Exposure (MAR against all session time) is a further dimension of its placement.
- **mourn.drains and partner_drain.**
  - EI6 adds drain_depth as a scope sub-row.
  - EI5 drains his slots only, with a drain_expectation sub-row.
  - EI3's reset currently decides this by code until it is repaired.
- **seek.forecast.**
  - The new routes are:
    - EI4: the counterfactual event of hers;
    - EI5: doors D1 to D5, including his expectation of her and the planning loop through G;
    - EI6: the depth head at a counterfactual context, and the probes.
  - All are guarded, under the existing label "encodes no act path; broader than off; not the record's direct-effect form". EI2 v9's R7 to R9 should name them.
- **K4.** In EI5, W5/W6 are closed by Principle 3's definition, not by K4. The word clause is met at factor 1 in every entrant.
- **ϑ_N.** Still no effect anywhere. EI5's generator is the first site where it could act.
- **detach.** Three candidate placements now exist: EI3 ("his answers"), EI2's placeholder (near "his answers"), and EI4 (none). None is chosen.
- **κ_t.** The `who_live` and `floor_live` one-hots are hand-derived turn categories, accepted as known inputs. This is recorded for completeness, not reopened.
- **Claude.** No entrant proposes fixed text for Claude. Principle 4 holds: Claude reads no numbers.

---

No experiments, training, simulations or data access were run for this review. No operator switch is decided, and no fixed text for Claude is proposed.
