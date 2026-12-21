# Critic CCEA3: the goal and the principles (round EA)

Critic CCEA3, round EA, 2026-12-21. Angle: learned versus derived (any hand law hidden in a parametrisation counts), named situations or categories, breadth of what could emerge from Seamless versus what is structurally impossible, fit to brief.md's Principles, whether the objective makes her state carry what the Principles ask or only makes a good forecaster, honesty of ingredient provenance, and switch handling.

Read: 00-brief.md; problem-core-operation.md (the 2026-12-13 decision and the operator decision of 2026-12-21); brief.md (Goal, Long-term goal, Principles); X1, X2, X3; EA1, EA2, EA3; report.md's top summary and its open-questions list (before Report 125). Spot checks of citations in report.md are listed in §5. One private algebra check in /tmp/claude-0/CCEA3/ (the sign in EA2's reduction to attention, and EA1's creep across a gap). It is not evidence. No git, no data, no training, no simulation.

**Summary.**

| | Equation count | Out? | Serious | Minor |
|---|---|---|---|---|
| EA1 two-seat innovation SSM with a hysteretic bank | 3. Passes under the projection convention. | No | 4 | 4 |
| EA2 store of lived futures | 3. Passes, but line (3) is dense, and the birth gate hides the objective's density inside the forward pass (minor m3; repairable at 3). | No | 4 | 5 |
| EA3 elastoplastic two-seat fast weights | 3 if the stacked line (2) counts as one vector update. A strict count gives 4. A one-line repair brings it to an honest 3. | No | 3 | 6 |

- **No candidate names a situation, a behaviour or an emotion category in its mechanism.** Words such as smile, escalation, co-regulation and dread appear only in prose about what training could reach, or in ablation predictions. None proposes fixed text for Claude.
- **All three decide one open switch by construction: K4** (whether his face and voice may be learned from). Two of them also lean on `own.time` / `mourn.drains`, ϑ_N or the round-AB singular-evening question. Each case is listed below with a configuration repair. Nothing here decides a switch.
- **Most promising: EA2. Boldest: EA3.**

---

## 0. Two objections shared by all three (counted once in each candidate's tally)

### G1. A good forecaster is not yet the state the Principles ask for (serious)

All three train one thing: a likelihood of both people's next features (plus a contrast). That objective rewards a state that carries whatever predicts the dyad. X1 §6 lists what Seamless holds:
- turn phase;
- each person's own style (about 56 % actor, 4 % partner for laughter);
- smile-muscle co-variation;
- words.

Three consequences follow, and the designers do not draw them:
- **Her own output is the population's next face.** The her-seat head is trained to predict a recorded human's next face, head and voice. Live, it drives her face. The brief names this as the prior work to beat ("the face nods because people nod there"). The Long-term goal asks for expressions acquired by living from an innate body. Round CC already recorded the same distance (CCC3): pretraining is allowed but sits apart from "acquires expressions by living". None of the three says what part of her act comes from living rather than from Seamless.
- **Valence has no source.** Seamless has no body variables, so Principle 6's satiable needs cannot be trained. All three say this honestly. What none says is the consequence for Principle 2. Without a body block, the only affect reads they offer are:
  - arousal-like reads: step size, surprise, the clock Δ;
  - a "linear probe fitted afterwards" for valence.
  A probe fitted to an external target is a classifier at evaluation time, not a read out of structure.
- **The state may be turn phase.** CC1's warning (X1 §6, T4) applies in full. Nothing in any of the three objectives stops the dominant learned structure being who has the floor.

**Repair (keeps each candidate at three equations; adds no equation, only training terms and statements):**
1. **Add X3 D3 (the predictive-sufficiency bottleneck) as one KL term on the state.** It makes predictive equivalence classes the place where unlabelled structure forms, which is Principle 2's "emergent structure". Without it, nothing pushes the state to organise beyond raw prediction.
2. **Give turn phase as a known input in every candidate.** Then run X1 T4's test that the same turn phase lands in different state regions as a stated evaluation. EA3 already gives turn as input, and EA1 has a turn-phase control. EA2 has neither.
3. **Name the her-seat head for what Seamless can make it: a habit prior π₀ (X3 C2).** State in each file which term rewrites it by living:
   - EA2: lived store values feed her own forecasts;
   - EA3: the plastic W written from her and his surprises;
   - EA1: nothing inside the operation (see EA1 S3).
4. **Define valence only through the body port** (X3 C4: the forecast drop of an innate deficit), once the operator attaches one. Until then, say plainly that what Seamless trains is perception, expectation and coupling, not valence. Replace "a linear probe fitted afterwards" with label-free reads of the operation's own quantities. The brief's Evaluation rules (lesions, steering, coupling beyond surrogates) then judge the internal state rather than face-matching.

### G2. How her state reaches Claude (Principle 4; minor in each)

None of the three says what its operation would offer to the coupling with Claude. Not deciding it is correct: it is outside the operation, and DX's slot on it was superseded. But Principle 4 requires that "the state reaches Claude only by changing how it processes". A candidate should name which of its own quantities a later coupling could use, without proposing text and without showing Claude numbers:
- EA1: the clock Δ and the innovation size;
- EA2: the store's read weights. If words were stored as recorded data, recall keyed by her state could select verbatim spans, as in round A's A1;
- EA3: the write sizes ‖E − λS‖ and ‖shrink(E, τ)‖.

**Repair:** one sentence per candidate naming the handle, with the coupling left to the operator's existing decisions.

---

## 1. EA1, the two-seat innovation SSM with a hysteretic bank

### Equation count

**Verdict: 3. It passes.**
- Line (1) holds two assignments: the read-out [μ̂, ŝ] = D_θ(h), and the innovation e. D_θ is a stated MLP, so naming its output is a projection in the sense that Q = XW_Q is. The innovation is the one real equation of the line.
- Line (2) carries λ and Δ inline. Each is one matrix product through one named primitive, the same convention as attention's projections.
- Line (3) carries v = W_p z inline, which is a projection.
- The clip with a straight-through backward pass is an implementation detail of training, not an equation.
- Nothing hidden adds a fourth line.

### Strongest form

One set of weights runs in two seats. His face and voice drive her own pathways through the seat of him (Principle 3, by tying), and the only evidence that moves her is a bounded, whitened surprise about the other (X3 B1). Her own acts are known input (X3 B3). The state sets its own clock, and a slow part sets how long modes last. It is the cheapest candidate: constant memory for months, and a direct Mamba-style ablation. Its ablation table is the most complete of the three (Principle 5).

### Serious objections

**S1. Fixed constants sit at the places of open switches.**
- **ε = 10⁻⁵ s⁻¹ is a hand-set floor on every mode's damping.** It means everything she holds decays with a time constant of at most about 28 h (private arithmetic). It is a fixed answer to `own.time` and `mourn.drains`: whether her state ages and drains while he is away.
- **The bank's creep is written as explicit Euler, p + δt κ (v − p).** Across a one-hour gap at the initial κ = 10⁻³ s⁻¹, δt κ = 3.6, so the step overshoots and only the clip catches it. Across any long gap, the "memory of the largest swings" is wiped by time. The file's claim, "overwritten only by a larger one, not by time", fails exactly where it matters.
- **c = 3 in c·tanh(·/c) is a fixed cap on the only evidence path.** That is a hand answer to the round-AB question of whether a singular event should be kept: CCL3 placed bounded influence beside that question. EA1 also cites X3 B11, which names censoring, not clipping (R91 CO4), as the form that keeps the step Bayes, and uses tanh.
- **K4 is only partly open.** EA1's "channels that count as evidence" configuration controls e. But his features still write her state through the seat of him (its u) and C. Under K4's strict readings, that is a write from his face.

**Repair (three lines kept):**
- Replace the fixed ε by a configured floor that may be 0. Write the creep exactly, as p + (1 − e^{−δt κ})(v − p). Put the absence clock (raw or warped δt, X3 B7) in the configuration list, as EA2 does.
- Make c learned per channel, c = softplus(c̃). Use B11's Student-t weight as written, with ν learned.
- Add a K4 configuration that masks his face and voice rows of the him-seat input from every live write, while leaving them in D_θ's conditioning.

**S2. The bank presumes that size decides what lasts.**
- Eq. 3 keeps, per learned direction, the largest excursion, with a constant radius r_k. What is learned is only which directions and how wide the band is. That one property (persistence by magnitude) is fixed for every context.
- Persistence by repetition, or by predictive use, cannot be expressed in p. A small swing repeated every few minutes never enters it.
- This is the "play operator that presumes what lasts" that the operator's rule targets: a structural prior that encodes a behaviour.

**Repair:** make the band and the creep heads of the state: r_t = softplus(W_r h + b_r), κ_t = softplus(W_κ h + b_κ). Both are projections, so there is no new line. Then the context decides whether a direction holds by magnitude, tracks (r → 0), or freezes. The clip remains as an inductive bias, not a law. The "no bank" ablation is kept, and a "constant r" ablation is added.

**S3. Learning by living is the weakest of the three.**
- Live, nothing in the operation changes except 1,152 filtered numbers, and 64 of them are the bank. Lasting associations ("this partner, in this context, does that") have nowhere to go.
- The file's "living adaptation" configuration is online SGD on part of θ. That is an optimiser outside the three lines, so in effect a hidden fourth operation.
- It also leaves "her" as the population (designer's objection 6).

**Repair:** replace the vector bank (eq. 3) with a plastic input map written by the innovation:
- W_t = γ ⊙ W_{t−1} + shrink(β e_t ũ_tᵀ, τ_t), with eq. 2's B replaced by B + W_{t−1}.
- That is still three lines (join J2, §4).
- Or declare EA1 the present-state component of a join, and drop the claim that it learns by living alone.

**S4 = G1.** The forecaster objection. EA1's state has no content-addressed selection over memories or acts (the brief's "Expressive structure"): what it expects selects only per channel, through ŝ. The G1 repair applies, plus join J2 or J3 for the missing content-addressed part.

### Minor objections

- **m1. The silent half is not silent.** h = [Re z; Im z; p] feeds D_θ (576 inputs), so p is read directly by the face. That contradicts §3 ("p is never read directly by the face") and the provenance claim for X1 S3, which is a state that changes response but not display. **Repair:** D_θ reads [Re z; Im z] (512 inputs), and Δ reads all of h.
- **m2. Fixed horizons {1, 5, 20, 50}.** They are fixed in the read-out's shape. **Repair:** pass τ to D_θ as a sinusoidal embedding and sample τ per batch over 0.1–60 s. This removes a hand choice of which futures count.
- **m3. Two overstatements: "rate-independent", and "the exact origin split".** The creep and the decaying v make the bank rate-dependent. The authorship split is exact only conditional on the realised gate sequence (said in §3, but not in §4's comparison). **Repair:** state both.
- **m4 = G2.** Name the handle offered to the coupling with Claude.

### Breadth

- **Can emerge from Seamless:** habituation to the predicted; tempo entrainment (complex modes); seconds-to-minutes carry-over; state-set speed; coupling eigenstructure between the seats.
- **Structurally impossible:**
  - recalling a specific past moment;
  - order beyond what the nonlinear loop gives (diagonal modes commute; the designer's objection 4);
  - partner-specific associations surviving a session, except as 64 extremes.

---

## 2. EA2, the store of lived futures

### Equation count

**Verdict: 3. It passes, with one hidden term to repair.**
- Lines (1) and (2) are clean. q, π, k, λ, κ and β are each one projection through a named primitive.
- Line (3) packs five operations into one set expression: decay, hazard, use, birth and top-N eviction. They act on one object, the store, so I count it as one line. A critic who counts operations could call it long.
- **The hidden term.** The birth gate reads ε_τ, "the per-person prediction loss the operation incurred". Live there is no training loss, so the forward pass must compute the objective's mixture density at τ. That is an unnamed function inside the operation (minor m3, with its repair).

### Strongest form

This is the most "learned, not derived" of the three. What lasts is decided by:
- a trained birth gate;
- a per-slot hazard;
- a signed use effect.

All three receive gradient only through later reads that lower the loss. Values are recorded outcomes, so a read is an anticipation traceable to the lived moments behind it. It reduces to attention, with the sign fix in m1.

His seat reads *her* store: "what followed when I was where he is now". That is Principle 3 by the outcomes of her own life, not only by tied weights. Its switch handling is the best of the three: store persistence, the long-gap clock, key refresh and both need ports are all configurations. Learning by living is literal.

### Serious objections

**S1. The recall branch builds self-projection in.**
- In the ○ seat, the second mixture component scores his actual future directly against her stored outcomes, N(Y^○; v_j, σ²_mem), with no learned map between the two.
- Training can only turn the branch down through ω. It cannot learn how his outcomes relate to hers.
- That is a structural law ("he will do what I did"), imposed in the read of the other. Principle 3 says mirroring may emerge and is not to be prevented. It does not say mirroring is to be fixed by construction.

**Repair:** score the recalled values through a learned seat map, N(Y^s; A^s v_j + a^s, σ²_mem), with A^s initialised at the identity and shared over slots. It is a projection, not a line. Mirroring is then what training keeps from the identity start, not what the read assumes. Add the ablation A^○ = I, frozen.

**S2. A fixed four-second horizon decides what a lived moment can hold.**
- H = 40 frames and five bins up to 4 s are hand choices of "the future of a moment".
- A consequence that unfolds over half a minute (how a conversation went after a moment) can never be stored as an episode. One-shot learning of slow consequences is therefore structurally impossible in the store.

**Repair:** X1 S8's original form, with values filled in progressively.
- A slot is born at the first bin.
- Later bins, log-spaced to about 60 s, are written as their horizons pass.
- Unfilled bins are masked as missing (X3 B8), exactly as absent faces already are.

This is the same line (3), with a mask on v. The horizon set becomes a configuration of reach, not a claim about what matters.

**S3. Switches decided by construction: K4 and ϑ_N.**
- His features enter keys and the stored values, and his recorded face scores the ○ recall. That decides K4 "off": his face is learned from.
- "Live, her generated features are fed back need-free" fixes ϑ_N at 0 for what the store holds. The open question is whether need-driven acts may be remembered as hers.
- The X-files promote I24 and K1 to "must be carried by every candidate" (X2 top-8 note). That turns a switch-adjacent placement into a constraint. EA2 inherits it.

**Repair:** two configuration rows.
- `K4_reading`: masks his half of v and his features in z from live writes, leaving them in the query as conditioning.
- `need_acts_stored`: a mix exponent between the need-free and the realised act in what is stored.

Neither is set.

**S4 = G1, with an EA2-specific twist.** Live, her face is driven only by the parametric half of ŷ. The recalled-futures mixture, which is EA2's main claim ("branches kept, not averaged"), is credited in training but never reaches what she does.

**Repair:** let the renderer configuration sample a branch from the full mixture live: choose the component by ω and r̃, then draw. This is an operator choice of how to act from the distribution, already the pattern in EA1. Add D3 and the turn-phase input from G1.

### Minor objections

- **m1. Sign error in the reduction to attention.** With λ = π = 1, the logit is b_j − ½‖q − k_j‖². To leave q·k up to a q-only constant, b_j must be **+½‖k_j‖²**, not −½‖k_j‖² as written. A private numeric check confirms that the written sign does not give softmax(qkᵀ). **Repair:** fix the sign. The claim then holds.
- **m2. Provenance stretch.** EA2 cites R117 DO3's finding as "the mean of branches can be a future that never happens". The finding in report.md (Report 117) is about inverting her body map: "the mean of the branches can be a command that does not produce the return". Carrying it over to futures is reasonable, but it is EA2's step, not the source's. **Repair:** say "by analogy".
- **m3. The birth gate's ε_τ.** **Repair:** use the diagonal-Gaussian log-density of the parametric component only (a named primitive), or ‖m ⊙ (f_τ − μ_τ)‖². Either keeps line (3) honest.
- **m4. Two hand priors in the bias dynamics.**
  - κ_j = softplus(·) > 0 strictly, so no lived moment can be kept indefinitely while time runs. The `mourn.drains` configuration can stop the clock, but the operation cannot learn to keep a moment.
  - The use-trace recovery ρ is one global scalar.
  **Repair:** κ_j = softplus(·) · σ(·), which can reach 0. Make ρ_j a projection of the key.
- **m5 = G2.** The store is the natural handle for the coupling with Claude: recall keyed by her state. Name it, and decide nothing.

### Breadth

- **Can emerge:**
  - one-shot expectation ("the second time");
  - habituation and strengthening by use, with the sign learned;
  - heavy-tailed persistence;
  - competition for capacity;
  - completion of occluded features;
  - reading him through her lived outcomes.
- **Structurally impossible as written:** consequences longer than 4 s held episodically (S2); learning how his outcomes map onto hers (S1); consolidation of many moments into a general association. There is no merge and no slow write, and 4,096 slots compete for months.

---

## 3. EA3, elastoplastic fast weights in two seats

### Equation count

**Verdict: 3 if line (2), a stacked update of (S, W), counts as one vector equation. A strict count gives 4.** The designer says so, but the offered repair ("store M and S, recover W") still writes two updates.

**A repair that is honest at 3.** Carry (E, W) as the state, with the elastic half implicit:
1. E_t = λ_t ⊙ clip(E_{t−1}, τ_{t−1}) + Σ_r β^r_t ⊙ m^r_t ⊙ δ^r_t k^{r⊤}_{t−1}
2. W_t = γ_t ⊙ W_{t−1} + shrink(E_t, τ_t)
3. Read, as before, with M = W_0 + W + clip(E, τ).

This is the same operation, with three display lines and no stacked line.

### Strongest form

- **It contains Gated DeltaNet as two exact special cases** (τ → ∞ and τ = 0). The decisive baseline is therefore a clean ablation. If the yield adds nothing, the file says it will be scored as Gated DeltaNet in two seats, which is honest.
- **Forgetting is per entry and set by the size of what was written.** No input-gated linear recurrence can express that.
- **Principle 3 at the level of learning.** One map, written by both people's surprises, is the map she forecasts and acts from.
- **Learning by living is literal.** Live, the forward pass writes the map. W_0 is the starting body.
- **The cross innovation δ^{r̄} enters the encoder,** which gives X2 I28's act residual for free.
- It is the smallest candidate (0.58 M parameters).

### Serious objections

**S1. The yield presumes that size decides what lasts.**
- The designer states the consequence as a feature: "repeated small deviations around a context are forgotten in seconds however often they occur".
- A small regularity of this partner, repeated every minute, can never reach the plastic half. Only W_0, trained offline over the population, could hold it.
- Persistence by repetition and by use is excluded by structure, and the separation λ ≪ γ that makes this so is set by initialisation.
- τ is learned and depends on content (better than EA1's constant radii). But no setting of τ lets a sub-threshold write accumulate plastically, except τ = 0, which removes the elastic half everywhere in that context.

**Repair:** add a learned consolidation leak, a head of c with ζ ≥ 0:
- W_t = γ ⊙ W_{t−1} + shrink(E_t, τ_t) + δt · ζ_t ⊙ clip(E_t, τ_t).
- Still one line.
- ζ = 0 is the pure yield. The ablation ζ = 0 against learned ζ then tests the magnitude prior on data instead of assuming it.

**S2. K4 is decided.**
- His innovation δ• writes the shared map, so his face and voice are learned from, into the very map she acts from.
- There is no configuration (the `self_write` row covers only her own seat).

**Repair:** a `K4_reading` configuration that sets β• to 0 on his face and voice rows for live writes, while δ• and his features stay in the encoder as conditioning. Under the strictest reading, his surprises then move what she reads but not what she keeps.

**S3. What writes her map in training is not what writes it live, plus G1.**
- On Seamless, her seat is a human. Her own surprises write the map, and the trained gates learn to use those writes.
- Live, the same writes are her own sampling noise, unless `self_write` < 1 (X3 B3, which EA3 cites but violates in its own seat by default).
- The weights are therefore trained for a regime the configuration may switch off.

**Repair (learned, short):** during training, sample the her-seat write factor s ∈ [0, 1] per sequence and give it to the encoder as one more input. Whatever value the operator configures, the gates were trained at it. Add the G1 repairs (D3; the her-seat head named as a habit prior that W rewrites).

### Minor objections

- **m1. The count.** Rewrite in the (E, W) form above.
- **m2. Chaining order.** Interactions are chained "in file-id order" and given a 30-s gap. The data spec says Seamless records no order within a session (seamless-spec §1.3, quoted by EA2), so file-id order is an unwarranted temporal order. **Repair:** a random order per epoch, as in EA2.
- **m3. Turn features.** `who` and `floor` are categorical derived features, kept while `bc_a` and `bc_b` are dropped for naming an act. They are not emotion labels (so Principle 1 holds), but they are coded categories of the exchange, fed in by hand. **Repair:** let the encoder read the continuous speech, VAD and word-onset channels, and keep the coded turn only as the T4 control.
- **m4. Provenance stretches.**
  - "X3 B9, the global release is the shared τ head": B9's release is a global lift of all buffers when many directions deviate together. EA3's τ is a rank-one outer product of per-seat heads, a different thing.
  - "X1 R2 reflection kernel, implicit": δ• is his surprise given both streams, not his move minus his learned echo of her.
  **Repair:** cite these as "kin to", not "is".
- **m5. ϑ_N.** The live her-seat write target is her need-free act, fixed. **Repair:** a configuration row (a mix between need-free and realised), not set.
- **m6 = G2.** Name the handle (write sizes) for the coupling with Claude.

### Breadth

- **Can emerge:**
  - partner- and context-specific associations: a mood that is about something (X1 U1);
  - return-point memory;
  - drift of her manner toward his (one map);
  - contingency, from the contrast and the cross innovation.
- **Structurally impossible as written:** recalling a specific episode; consolidation by repetition (S1); any order effect beyond the nonlinear yield (the delta rule's keys do give some order).

---

## 4. Picks and joins

### Picks

**Most promising: EA2.** From this critic's angle it is the most learned and the least derived:
- what lasts comes from trained gates and the use of each lived moment, not from a size rule;
- its switch handling is already nearly right;
- learning by living is literal;
- reading him through the outcomes of her own life is the strongest form of Principle 3 in the round.

Its two structural laws (the self-projection in the recall branch, and the 4-s horizon) are each repaired by a projection or a mask, inside the same three lines.

**Boldest: EA3.** It makes one new, falsifiable claim about an operation: forgetting by the size of what was written, entry by entry. Its decisive baseline (Gated DeltaNet) is an exact special case, so the data will say yes or no cleanly.

### Special cases

- EA3 with τ → ∞ (or τ = 0) is Gated DeltaNet in two seats.
- EA2 with λ = π = 1, b_j = +½‖k_j‖², no bias dynamics and no eviction is softmax attention.
- EA2's line (2) is EA1's line (2) without complex modes, seat coupling or innovation input.
- EA1 with Δ and λ from the input only is the Mamba-style ablation.

### Joins (each at most three equations)

- **J1, a complementary learning system: EA2's store plus EA3's plastic map (no elastic matrix).**
  1. EA2's read of the store.
  2. W_t = γ ⊙ W_{t−1} + shrink(Σ_r β^r m^r δ^r k^{r⊤}, τ_t) + δt · ζ_t ⊙ (that same write), with δ against (W_0 + W) k and the store read in c.
  3. EA2's write and forget.

  The store holds every lived moment its gates keep. The map takes in what is large or repeated (ζ). The read-out is Dec[(W_0 + W) k; (W_0 + W) q; m]. EA3's fast elastic matrix is dropped, because the store does its job: runs of small deviations live on as episodes. This join answers each parent's main gap: EA2's lack of consolidation, and EA3's lack of episodes.
- **J2, EA1 with a plastic input map.**
  1. EA1's read and surprise.
  2. EA1's SSM with B replaced by B + W_{t−1}.
  3. W_t = γ ⊙ W_{t−1} + shrink(β e ũᵀ, τ_t), replacing the vector bank.

  This repairs EA1 S3 and S2 together.
- **J3, EA2 with EA1's present state.**
  1. EA2's read.
  2. EA1's two-seat complex SSM, its drive extended by C m and its innovation e written inline.
  3. EA2's store write, with the birth gate reading ‖e‖² (which also repairs EA2 m3).

  EA1's bank is dropped.

---

## 5. Provenance spot checks (against the X-files and report.md)

| Claim | Checked against | Result |
|---|---|---|
| X3 A4: play operator from R114 DL2; learned creep from R115 DM2 | report.md Report 114 (DL2 "a learned Preisach memory of dominant extremes"; CCDL2 "repair: creep as a learned rate per channel"); Report 115 (DM2 "one creep rate") | Holds. |
| X2 I28: act residual, "raw +0.63, residual near 0, true 0.3 recovered as 0.311" (R36 L4) | report.md, Report 36 section ("her raw snaps read +0.63; the residual reads near 0; a true 0.3 is recovered as 0.311") | Holds. These are toy-stream numbers, as X2 says. |
| X2 I31: coin-shifted onset as the exact matched null (R46 X2) | Report 46 ("its coin-shifted onset is the round's one exact matched null for answers") | Holds. |
| X3 A9 / EA2: DO3's branch finding (R117) | Report 117: "the mean of the branches can be a command that does not produce the return" | X3 cites it correctly. EA2 restates it as being about futures (EA2 m2). |
| X3 B11: bounded influence from R89 CM1 and R88 CL5 | Reports 88–89 (CM1 "bounded influence on learning"; CCL2 "the weight is the Student-t filter's"; CCL3 "bounded influence touches the round-AB singular-evening question") | Holds. EA1 uses tanh rather than the Student-t weight (EA1 S1). The switch adjacency recorded by CCL3 is not mentioned by X3 or EA1. |
| X1 S3: silent half (C4 → E2 → H2) | Report 28 section ("held stress is now exactly invisible under any load") | Holds for X1. EA1's implementation reads the half directly (EA1 m1). |
| X2 / X1: I24 and K1 as constraints "every candidate must carry" | report.md open list: ϑ_N ("may need-driven acts be remembered as her acts?") is open | The X-files promote a switch-adjacent placement to a constraint. EA2 and EA3 inherit it as fixed (EA2 S3, EA3 m5). |

The X-files are otherwise careful: recasts are marked, toy numbers are flagged, and dropped items are listed by kind. I found no invented citation.

---

## 6. Slots for round EB (deepening; up to 6 designers and 3 critics)

| Slot | Task |
|---|---|
| EB1 | **EA2 deepened.** The learned seat map in the recall branch (S1). Progressive fill of values to about 60 s with masks (S2). K4 and ϑ_N as configurations (S3). Branch sampling live (S4). The attention sign fixed. The birth gate on a named density. |
| EB2 | **EA3 deepened.** The honest (E, W) three-line form. The consolidation leak ζ with its ablation (S1). `K4_reading` (S2). The her-seat write factor sampled in training (S3). Random chaining order. Continuous turn inputs. |
| EB3 | **Join J1, the complementary learning system** (EA2's store with EA3's plastic map) in three lines, with shapes, cost and the baselines of both parents. |
| EB4 | **EA1 deepened as J2 or J3.** The designer chooses whether EA1 becomes a plastic-input SSM (J2) or the present state under EA2's store (J3). Either way: learned c, ε as configuration, exact creep, a truly silent half, state-dependent radii. |
| EB5 | **The objective, shared by all candidates (G1).** One likelihood, plus contrast, plus the D3 bottleneck. Continuous horizons. Turn phase as known input with the T4 test. What each candidate's her-seat head is (a habit prior) and which term rewrites it by living. Label-free affect reads defined on the operation's own quantities, never on fitted probes. No new equation. |
| EB6 | **The read-out offered to the coupling with Claude (G2, Principle 4).** For each candidate, which internal quantity a later coupling could use to change how Claude processes, with no numbers or words shown to it, no new fixed text and no switch decided. At most one equation, outside the three. Optional if the coordinator prefers six deepening slots on the operations. |

**Critics.** The same three angles as round EA: mathematics; trainability and implementability; goal, principles and switches. The principles critic carries a standing checklist for this line, because these switches are where trained operations quietly land:
- K4;
- ϑ_N;
- `own.time` and `mourn.drains` (absence clocks and floors);
- the round-AB singular-event question (caps on influence).
