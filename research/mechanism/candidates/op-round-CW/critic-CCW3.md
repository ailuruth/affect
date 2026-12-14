# Critic CCW3 on round CW: the goal, the Principles, hand-coding, breadth, seams, and IS-9 per tick, per need and per path (CW1–CW6)

Critic CCW3, round CW (deepening; full pace), 2026-12-14. Angle (00-brief.md, Critique): hand-coding (anything that names a situation, behaviour, emotion category or mental-state category counts), breadth of what could emerge, fit to brief.md's Principles (emotion from a rich learned state, reading the other through her own body, learning by living, Claude's reinterpreting and regulating role), seams, and the IS-9 satiation constraint per tick, per need and per path. I was asked to look hardest at five places: CW2's filling of unheard parts from the need-free forecast; CW3's party weights; CW4's counterfactual selves reading their own words; CW5's need-free clock; and CW6's labelled window, whose span depends on an undecided reading.

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| CW1 the join written once with round CV's parts | 2 | 3 | no |
| CW2 her senses at the edge of the family | 2 | 3 | no |
| CW3 beliefs about beliefs where her act reads them | 1 | 2 | no |
| CW4 frames in the purification chart | 1 | 3 | no |
| CW5 what lasts, on a need-free clock | 1 | 2 | no |
| CW6 held, fed and forgotten, and the labelled window | 1 | 2 | no |

**Read.**
- Round CW's 00-brief.md (binding) and problem-core-operation.md.
- brief.md: Goal, Long-term goal (S4–S6), Principles 1–10.
- problem-internal-state-v2.md: the constraints carried from IS-9 (exactly zero at satiation, per-person baselines, the presence gate, **the own-voice echo masked from intake**, the rate identity).
- constraints.md §1–3 (K9, K10, K12, K13).
- report.md: the summary after round CV, Report 98 and the open-questions list with its context notes.
- Round CV: critic-CCV3.md in full (my predecessor's IS-9 audit, its §8 sentences, its §10 notes and its CW slots); CCV1's and CCV2's findings as Report 98 gives them.
- Round CU's 00-brief.md for the list of fields used so far.
- All six round-CW designs: CW1, CW2, CW4 and CW5 in full; CW3 and CW6 in the sections that carry the operation, its IS-9 statements, its wire, its count and its switch table.

**No validation was run.** Four short equation checks (X1–X4, §11) are in /tmp/claude-0/ccw3/checks.py, with output in checks.out. Each evaluates a formula on fixed numbers or a scalar Gaussian update. None models her, a partner or a scenario.

**Reading of IS-9 used throughout.** The binding text: every effect of a need is exactly zero when that need's present deficit is zero. The operational reading of the line (CCU3 §0; CCV3 §0): per tick, per need and per path, the act at t depends on a past need only as class-1 information, as consequences in the world, or through class-2 blocks. Two sentences from round CV are now in every design's grammar: a gate reads the body's deficit, and a block is class 2 only if its estimand is defined, and its sites are weighted, as in a never-needy life with the same world. This round's serious findings are about the places those two sentences still do not reach:
- what a learning site takes from an imputed value;
- what a block learns when its only sites are gated;
- whose conduct a write-copy block is fitted on;
- what the speech call's context carries.

---

## 1. Summary

| Design | Join count with it in place (§9) | Serious objection(s), one line each |
|---|---|---|
| **CW1** | 2 / 2; 8 folded, 14 apart | **(S1) Two IS-9 claims that hold only under the public-record reading, stated as unconditional.** Prop. W‴ lists three corners at every-need satiation but not the speech call's context, which Clause V composes from the voiced record, so her need-changed past words reach the chain draw's drafts within Claude's window. Prop. UN(b) tests a turn's word against "the twin's word", which off 𝒜 exists only under the reading that her voiced words are world (CW6 §0.1 shows the recursion). **(S2) Imputation read as data by learning sites** (shared with CW2): his law's sites and the lift read ζ^b, whose occluded span is filled from her predictive; counted as observations, the fill adds precision and information age without data, in proportion to how much she talked over him (X2: 121 against 201) |
| **CW2** | 2 / 2; 8 folded, 14 apart | **(S1) The echo mask is a carried constraint, and the ladder breaks it by design.** Intake receives up to ε_tol + δ̂ of her own voice per emission window (Q2, Q7(a) "up to the Q2 tolerance"), and that relieves her body. A same-sign leak sums linearly over emission windows (X3). **(S2) The fill reaches learning** (the slot's question): "every law's site on b" and the lift's exafference tape read ζ^b, so the need-free forecast that fills what she did not hear is learned from as if heard |
| **CW3** | 2 / 2; 8 folded, 14 (15) apart | **(S1) Party weights and write-copy blocks fitted on her needy conduct, then read by her act.** a_{ij} (her own row a_{0c} included), β̃, ψ, P_b and ε_b are fitted in the write copy, on her actual letters and on windows her need shaped. Prop. NB concedes the bias under misspecification and refuses reweighting, so the site-weight half of the class-2 sentence fails for blocks the act copy reads |
| **CW4** | 2 rules; 2 kinds by its reading of the sentence (3 under the stricter test); 8 folded, 15 apart | **(S1) Her counterfactual selves never hear what they say.** Clause U reads every vertex's own utterances through the nonselective average, and CW4 replaces the host's literal route and twin word letters with it. So the content of her own words, which is where Claude reinterprets (Principle 4), reaches no vertex and therefore no cost her act reads |
| **CW5** | 2 / 2; 8 folded, 14 apart | **(S1) A block that learns only under need can never be revised by a jump.** On the need-free clock such a block's age never advances, so (HAZ^ν) injects zero mass (X1: π = 0 exactly at q = 0, at any elapsed time), while its gated sites keep adding precision. §3.4(d)'s "stays young, so it stays revisable" is false: young with zero exposure means no mass. Lessons learned under need lock in |
| **CW6** | 2 / 2; 8 folded, 14 apart | **(S1) The reference is undefined until an undecided reading is set.** Clause LW's label is one window under (P) and the chain of windows under (S); CW6 writes both and runs neither. Which piece a draft enters is part of rule 1, so the operation is not yet one operation. The (S) label contains the (P) label, so (S) is exact under both readings and can be the reference without deciding anything, at a stated cost in reach (X4) |

**Hand-coding.** None in any mechanism. I searched all six designs for situation, behaviour, emotion and mental-state words (smile, laugh, warmth, trust, attachment, comfort, soothe, protest, repair, leave, return, absence, grief, reward, belief, desire, and others). Every hit is:
- a switch name (`protest.valued`, `mourn.drains`);
- a marked illustration (CW1 §8: "she hears less of his warmth", marked "Illustration only");
- a switch's content in a switch table (CW2 §11: "whether warmth she provoked counts");
- a citation (Ng, Harada and Russell's "reward" in CW2's sources);
- or ordinary prose ("leaves the window", "return path", "belief" as the class-1 reader).

Three near cases are recorded as minors: CW3's gloss "stakes" for gate widths; CW4's "five provenance classes", which the file never defines; CW6's held/fed/forgotten names on reads, which CW6 itself flags under K13.

**Breadth.** Two designs narrow what could emerge by a structural sign or a typing, not by a name:
- CW2's K typing (her command may never lower a cost) rules out every self-generated relief through her own body;
- CW4's Clause U removes the content of her own words from every counterfactual self.

Both are repairable inside the count (§3.3 m1, §5.2).

---

## 2. CW1: the join written once with round CV's parts

### 2.1 Strongest form
CW1 is the most complete join the line has written. Every serious objection of round CV against its six parents has a row in its ledger, and none of the repairs adds a rule or a kind.
- **The body.** CV2's program twin replaces the learned body rows, so model error has no door into the twin.
- **The senses.** (INV) with L ≥ the echo-tail bound removes her voice after offset. (OBS) makes intake read only the data share. Prop. EDGE turns out-of-envelope windows into occlusion.
- **The gates.** (GATE) reads the body's deficit.
- **The pair.** The pair column is CV3's resolvent with Σ_δ structural, certified in the act copy by Prop. Ñ.
- **What lasts.** ℛ♯ runs on one age axis and books hazard data from need-free sites only.
- **The certificate** is semi-contraction with a Schur complement on the neutral nodes.
- **Claude's wire.** (UNION) carries Claude's drafts into window-union pieces off 𝒜, and Clause V keeps every live context the voiced record.

From the Principles' side, its best property is Clause ♮‴(e): *beliefs may impute; satisfiers may not.* That sentence makes Principle 6's "the partner's signals satisfy" a typing rule, and it closes CCV3's S1 on CV1 exactly (C3: data-share mean 0.0012 against the posterior's 0.153).

### 2.2 Serious objections

**(S1) Two IS-9 statements that hold only under the public-record reading, written as unconditional.**
- *Prop. W‴.* At γ ≡ 0 and 𝔞 = 0, it claims u_t = 𝔉(u^{(1)}_t) with "the never-needy self's act law … on every path, at every horizon", with three stated exceptions: plant carry, occlusion and the family's edge.
  - The chain draw's word content comes from the drafts of the live speech call.
  - Clause V composes that call's context from the voiced record. Within Claude's window, the voiced record holds words that an earlier open need changed.
  - So at every-need satiation, past need still shapes the drafts the chain draw selects among, until those words leave the window. On 𝒜 the context is the twin's, so the corner is empty there.
  - CW4 states this as its residual 4 (𝔠_j, "admissible exactly under the reading that her voiced words are public record"). CW6 states it as the (P)/(S) fork. CW1's W‴ omits it, and its line audit (§5.1) has no row for word content.
- *Prop. UN(b).* D_s compares her word at r with "her twin word at r".
  - Off 𝒜 the twin's word exists only if it is read as the need-free selection from the *actual* batch at r. That is CW6's reading (P), under which her earlier voiced words count as world.
  - Under the strict reading (S), the batch at r was drawn from a context holding earlier need-shaped words of hers. A need j that shaped a word before r, and was closed by r, is then absent from U_s although it shaped σ's context.
  - CW6 §0.1 makes the same point against its own parent. CW1's union inherits it unstated.

**Repair (keeps the core; no rule, no kind).**
- Add exception (iv) to W‴: *Claude's context window: her need-changed voiced words in the speech call's context, until they leave the window; empty on 𝒜; admissible exactly under the public-record reading.* Add the matching row to §5.1, with CW4's read (the spread of selections across batches whose contexts differ only in those words).
- Make (UNION) carry the label of the call that produced each word in the window (CW6's (S) label). It is a superset of the present U_s, so it is exact under both readings. Its reach cost is stated in X4.
- E14 stays the K9 row that empties the corner. Nothing is decided.

**(S2) Imputation read as data by learning sites (shared with CW2's S2; §8.1).**
- (ROUTE) sends ζ^b to "beliefs …, his law's sites, the lift x^b". On the occluded span, ζ^b is her need-free predictive (the prior's share).
- A learning site that reads that value as an observation gains precision without data. X2, a scalar Gaussian site at the fixed point where the fill equals the posterior mean:
  - the mean is unchanged (0.6613 both ways);
  - the precision is 201 instead of 121 at 40 % occlusion;
  - the information counted is 1.25×, 1.67× and 2.50× the true information at 20 %, 40 % and 60 % occlusion.
- Occlusion grows with how much she sounds, and how much she sounds is need-tilted. So need makes his blocks over-confident, and ℛ♯'s information age, which reads site precision, ages them faster: they become stayers sooner and revise later.
- That is a class-2 block whose sites are not weighted as in a never-needy life. It fails the sentence CW1 itself wrote as (d′).

**Repair.** Learning sites read the data share only, with the observed mass as their weight. Equivalently, they use the expected sufficient statistics with the imputation's covariance, so the information they book is the observed information (the missing-information principle: Orchard and Woodbury 1972; Louis 1982). Beliefs keep the full posterior (class 1). This is one more row in (ROUTE)'s table, the same typing as (OBS) extended from satisfiers to learners: *beliefs may impute; satisfiers and learners may not count the imputation as data.*

### 2.3 Minor objections
- **(m1) (UNION) ignores onsets.** D_s holds turns whose *word* differs from the twin's. A need that changed only when she spoke leaves the window's drafts unlabelled, although the context's timing (turn order, overlaps) is in the voiced record. *Repair:* add onsets to D_s, as CW6's f_r = (sel_r, on_r) does.
- **(m2) Her voice in intake inside the envelope.** Prop. EDGE(b) leaves up to ‖S_bP_W‖·ε_det of her content in his part, and (OBS) passes the data share to intake. That is a bounded breach of the carried echo mask. *Repair:* CW2 S1's repair: on windows where her emission lies within the support, intake takes the top rung and receives nothing; beliefs keep the selected family.
- **(m3) A declared lossless subspace per class (C2, Prop. SEMI(n2)).** Declaring in advance which directions of a class have no restoring force ("such as a co-referential common value") pre-shapes what lasts, and is close to deciding which conventions can form. *Repair:* read lossless directions from what the join carries, as CW6's unit rows (b) and (d) do: the null space of a block's inflow and the pair coupling's fixed vector. Nothing then needs declaring.

### 2.4 Seams
- (GATE)'s indicator form and CW2's multiplicative gain form are both exact at zero deficit. CW2's is continuous (CW2 §10 item 9). The join should take CW2's form.
- CW1's hazard repair books gated sites as no exposure, but still lets them age and inject. CW5 removes them from age and injection as well. The join must pick one; §9 says which.
- CW1's ψ_c row (his memory as mover–stayer) is CW5's reference (§5.1 there).

---

## 3. CW2: her senses at the edge of the family

### 3.1 Strongest form
CW2 answers the round's frontier with three separate instruments, one per kind of edge:
- **support** for the tail (C2: 1.69 → 10⁻¹⁵);
- **a nested family ladder** routed per window by a leak predictor learned where her misfit is visible, her solo windows. Its corners are CV1's flag and CV2's projection (Q2(d));
- **a rank threshold from declared physics**, so occlusion scales with loudness and P is continuous at silence (Q4).

It then splits the split into two readers with different admissibility, *inference may impute; satisfaction may not* (Q7). It shows that the access corner left in the body runs contains no learned model (Q5(b)). On integrating directions it erases that corner at every joint clip, by coalescence under common inputs (Q6). Read against the Principles, Q6 is the line's best structural fact this round: **satiation erases the difference between her and her never-needy self on the need it satiates.** IS-9's "exactly zero" is then a property of the body's own clip, not only of the gate. The gate's form μ = 1 − exp(−c·e^v) is exact at zero deficit for every learned value, and continuous (Q8).

### 3.2 Serious objections

**(S1) The carried echo mask is broken by design, by a declared amount.**
- problem-internal-state-v2.md carries from IS-9: *"The own-voice echo is masked from intake — required."*
- Under CW2, intake reads ζ^{obs} = S_bP_τo. Q2 bounds her image in it by ε_tol + δ̂_τ per window. Q7(a) says relief never comes from her own voice "up to the Q2 tolerance". Q9 books it as an exception.
- So her own voice relieves her body by up to ε_tol per emission window, and the slot's "satisfiers reach her only from the world" fails by the design's own statement.
- The leak is a function of her emission, which need shapes: louder and longer when needy. It feeds her actual body (the gates' argument) and both body runs. On an integrating coordinate a same-sign leak sums: X3 gives 0.10, 1.0 and 10 after 10, 100 and 1 000 emission windows at ε_tol = 0.01. It stops only at a joint clip (Q6) or a restoring force.
- "Below the sensor's noise" bounds each window, not the sum, and relief is a sum.

**Repair (keeps the ladder and both readers).** Give intake its own rung rule: on every window whose extended support holds any emission of hers, intake takes rung R (it receives nothing from that window, and m^b = 0). Beliefs and his law keep the ladder (class 1, with the leak booked in A1, as now).
- This is the echo mask exactly, and it costs intake only on windows she sounds in or just after, which (OBS) already thins.
- Q7(a) then holds with no tolerance, and the ladder's ε_tol becomes a belief-side approximation only.
- The cost is stated: while she talks, and for L_R + ℓ̄ samples after, she is not relieved by him at all. Under the masked rung that is physics, not a choice.

**(S2) The fill reaches learning (the slot's question, "filling of unheard parts from the need-free forecast").**
- §2.3 routes ζ^b = S_bPo + (I − S_bP)ŝ_b to "every law's site on b" and to "the lift's exafference tape".
- *Sites.* As in CW1 S2 and X2, the fill counted as data inflates his blocks' precision and information age in proportion to occlusion, which her emission sets. The class-2 sentence fails on the site-weight half.
- *The lift.* The exafference tape drives x^b, the run of her own body in his place (Principle 3). On occluded spans it is driven by her forecast of him. Her model of his bodily state then evolves through her expectation wherever she talked over him, and by the projector sequence that is exactly where her need made her louder.
- The lift is a belief (class 1), so this is not an IS-9 breach. But x^b is the one place where she reads him "through her own body", and it should not run on her own forecast more when she was needier.

**Repair.**
- Learning sites read (ζ^{obs}, m^b), or the expected statistics with the imputation covariance, so the booked information is the observed information (Louis 1982).
- The lift's exafference tape takes ζ^{obs} with its observed mass, and the lift's own predict fills the gap. Its predict is the need-free physics of her body in his place, not a regression toward her forecast.
- Beliefs that are only read (p, p⁰, p^∅) keep ζ^b.

No rule or kind is added: the change is two rows of §2.3's routing.

### 3.3 Minor objections
- **(m1) The non-relief typing of K is global.** §1.3 types ⟨∇c_k, Kψ(u)⟩ ≥ 0 for every need k. Her command may deplete her body and never relieve any need. That rules out, for every need at once, any relief she produces with her own body (a slow exhale, a self-directed movement), and so any regulation of her own body variables that could be learned by living. IS-9 does not need it: her actual body enters the act only at present (Clause (c)), and the twin runs the twin command. *Repair:* make the typing per need, declared from the innate body's physics. The social need's cost is not lowered by K, which is what Principle 6 requires. A need whose physiology admits self-relief keeps it, booked in Prop. B's corner.
- **(m2) Satisfiers are innate and fixed; only anticipation is learned.** d is declared, and V_θ only scales how an open deficit is felt. Principle 6 says the partner's signals satisfy the bond need and "are learned from by living, the way other needs' satisfiers are". Under CW2, which observed coordinates relieve is never learned. *Repair:* a learned map from observation to relief, a program on the observation read with its own range bound, fitted on the twin body's cost path (L3's site). It satiates (clip), it is zero at zero observed mass, and the rate identity holds by the range bound (Q7(c)). Or state plainly that "learned satisfiers" is read as learned anticipation, beside Principle 6.
- **(m3) Third-party forecasts in b's intake.** ζ^{b,obs} subtracts Σ_{j≠b} a_jŝ_j for other parties. With two or more others present, her forecast of party c enters b's intake through ŝ_c's error. *Repair:* the joint data share. Project out all predicted party means only in beliefs. In intake, use the joint observation per party, the oblique projection onto b's span along the others' spans, with no means.

### 3.4 Seams
- CW2's Q6 (erasure at the joint clip) is what CW6's Prop. LK needs for the occlusion leak into fed body coordinates, which CW6 calls a fed neutral sum with no lifetime bound. The two should be read together (§7.3 m2).
- CW2 §8 ties Q6 to "whether 𝒳_𝔅's upper edge lies in S_k", a declaration of the innate body. That is honest, but it makes a property of IS-9's reading depend on a body declaration. It belongs in C2 with its argument, as CW2 put it.

---

## 4. CW3: beliefs about beliefs where her act reads them

### 4.1 Strongest form
CW3 makes the copy her act reads a type space in its own right: the type space of the need-free reader, whose information never held her letter gap. Every interim map of that copy comes from one joint law (IR♮). So:
- CV3's exact two-party norm now holds in the act copy (Prop. W♮);
- with any number of parties, the order operator is a contraction under a common prior;
- its resolvent is bounded by the numerical abscissa, which is the spectral radius under the additive reversibilisation of the weighting (Prop. NA). The circulation in who weighs whom rotates orders of belief and never amplifies them.

The gap's prior is structural: her body program's Jacobians times her need-free command spread. No block measures how far need moved her (Prop. NB). Prop. ONE says honestly where the bound reaches 1 and why: contraction-bounded blocks, the meet, and prior mismatch. Principle 3 is at its fullest here: every party is read through her own perceive, carry and choose, at that party's pose.

### 4.2 Serious objection

**(S1) The party weights and the write-copy blocks are fitted on her needy conduct, and her act reads them.**
- Prop. NB lists a_{ij} and β̃ as "the slopes of party laws on the consensus columns … each party's law". §2.8 puts their sites, with those of ψ, P_b, ε_b and the gate widths, in the **write copy**, which reads her actual letters ℓ and access from the actual configuration.
- *Her own row.* For i = 0, "each party's law" is her own law, and its write-copy sites are her actual, need-tilted acts. γ^{0c}, built from a_{0c}, enters 𝒜^♮ and therefore every read in (R). So her act at zero deficit reads a weighting fitted on what she did while needy.
- *The others' rows and ψ, P_b, ε_b.* Prop. NB's note concedes that these sites sit on windows whose inputs her needy conduct shaped. It argues ignorability under correct specification, and under misspecification "the best approximation under the design she ran; that is booked in A1, not reweighted, because a reweighting … would itself be a function of her need and would fail the site-weight half of the test".
- That last step is the objection. The line already admits site weights that remove need (CV1's line: "a site weight except to remove need"), and CW2 uses exactly that: π_hab(u^•)/π_act(u^•) on L1′ and L3. By refusing it, CW3 leaves a class-2 block, read by her act, whose sites are weighted as in her needy life. That is the half of the class-2 sentence CW3 adopted in §2.3 and then waived.

**Repair (keeps TR whole).**
- Her own row a_{0·} and β̃'s fit on her side: fit them on the chain draw (the habit's need-free proposals in the act copy), never on her accepted acts.
- Others' rows, ψ, P_b and ε_b: weight each write-copy site by the clipped ratio of the habit's law to the actual law of her emissions that shaped that window's access, as CW2's L1′ does. Those weights read need only to remove it, which the line permits. The clip's bias is booked in A1, as in CW2.
- Under correct specification this changes nothing in expectation (CW3's own argument). Under misspecification it makes the best approximation the never-needy design's.

### 4.3 Minor objections
- **(m1) The party set 𝒫_t in the act copy is read from the actual split.** §2.1 defines 𝒫_t as the parties the split attributes letters to in the window, and Γ_t's softmax renormalises over 𝒫_t. Attribution depends on occlusion, which her emission sets. Access (A) in copy ♮ reads J̄^♮, but the support of Γ_t does not. *Repair:* in copy ♮, take 𝒫_t from p^∅'s configuration marginal (J̄^♮), as access already does. The write copy keeps the actual attribution.
- **(m2) Glosses.** "Stakes" for gate widths and "explaining away stakes against carry" (§2.3–2.4, §4) are mental-state glosses on coordinates. *Repair:* "the party's open gate widths" and "the party's carried estimate", as CW3 already did for "the gap latent".

### 4.4 Seams
- CW3's (G) on word rows is CW1's Σ_δ = Σ^e. On command rows it is wider: persistence comes from her program. CW1's version is CW3's restricted to word rows.
- CW5 §5's table still lists τ_Δ/τ_δ and φ_δ as learned blocks under ℛ♯^ν. CW3 (and CW1) removed them (CW5 m2).
- CW3's Prop. ONE(c), the meet as a neutral direction, is CW6's unit row (d).

---

## 5. CW4: frames in the purification chart

### 5.1 Strongest form
CW4 decides the count without amending the line's definition of a kind.
- It stores no coherence matrix. It stores the root's probability vector w and one unit aspect row per configuration, and ρ = D_w^{1/2}EEᵀD_w^{1/2} is a read: a purification, written as a Burer–Monteiro factorisation.
- What separates a framed construal from the classical rows is then one exponent: transport at weight √w with a signed operator instead of w with a nonnegative one.
- It compares neutralities like for like (Prop. N). At the only level where framed and classical routes differ, frame-martingale neutrality, classical virtual evidence commutes and displaces nothing, while the framed route displaces by a predictable Δw bounded by information (KB^ω). That is the information–disturbance trade-off on a non-evidential route, booked under the drift's existing cap.
- The cube's vertex bodies are CV2 program runs. No context anywhere holds an unvoiced turn, and residual 4 (the act's drafts from the voiced record) is stated honestly as admissible exactly under the public-record reading.

### 5.2 Serious objection

**(S1) Her counterfactual selves never hear what they say, and the host's route for her own words is replaced by that silence.**
- Clause U: "A vertex T reads every utterance of its own … through the nonselective step." §7.2: "Her counterfactual lives are shaped by the fact of having spoken, never by words she did not say." §9: CW4 "replaces in the host … (LIT♮′) as the r = 1 linearised corner of the cube, and the host's twin word letters at the reference (Clause U, which needs no call)".
- At r = 2 with |𝒦| > 2, the actual life is not a vertex. (ACT^M) reads Q_k on vertex laws only. So the *content* of her own utterances construes nothing in any state her act's costs read. Only their occurrence, onset and provenance class do, through the average over 𝔓.
- Under Principle 4, Claude writes her words, names, and reinterprets. In the join, CU4's order-one corner and (LIT♮′) were where a reinterpreted exchange reached her state. Clause U removes that channel for her own words, at every vertex, including where the vertex's word equals what she said.
- It also narrows what could emerge. The functional literature on labelling one's own state in words (affect labelling) is exactly content of her own words acting on her state. The operation could no longer come to do anything of that kind.
- CW4 rejects AG per vertex because membership "would itself be one bit per call that depends on whether a need recently shaped her words". The line has typed that bit as class 1 since CV6 (membership of 𝒜, a need-chosen garbling), and CW4 accepts class-1 membership elsewhere (§2.4: evidence on every vertex identically; Theorem Z″(iii)).

**Repair (keeps the chart, (HALF), (KB^ω) and the count).**
- Vertex T reads its own utterance *selectively* when its word and onset at that turn equal what she voiced, and its context is the voiced record's (AG per vertex: the actual batch's need-free selection under T's tilts agrees). It reads through (UNREAD) otherwise.
- Membership is class 1, as everywhere in the line. Theorem Z″(ii) holds per vertex, because agreement is decided on the vertex's own coins against an existing batch.
- No call and no context is added, so the slot's "no transcript the person never heard" still holds.
- State (LIT♮′) as kept beside the cube at r = 1, not replaced, until the cube's selective reading is in place.

### 5.3 Minor objections
- **(m1) "Five provenance classes" are undefined in the file.** θ is pooled across them, and vertex coins decide an utterance's class (§2.7). If a class is defined by who produced a content (her, him, Claude's draft, replay, a third party), it names no situation. If by what the content is about, it would. *Repair:* define them in C2, by source only.
- **(m2) Learning by living is thin, and conceded.** Prop. Id′: at K10's scale "her life switches a population-fitted frame family on or off and tunes its scale. It does not build frames." That is honest. It also means the one bias CW4 adds is borrowed. *Repair:* report 𝔴_θ per class as an S6 ablation prediction (frames earned in her life against frames borrowed), and let q, k carry a per-person refinement block under ℛ♯ (CW5) so that her life can move the generator, not only its scale.
- **(m3) Prop. Kind(e)'s parity argument.** It claims a stricter kind test would also move the host's x^♮. But x^♮ is a run of a declared program (a point), not a per-configuration block written by transport, and the line counts runs as carried statistics. The parity is not exact. *Repair:* leave the kind test to the round (CCW1's angle), and keep CW4's two statements of the count side by side (2 by its reading, 3 by the stricter one), as CW1 does.

---

## 6. CW5: what lasts, on a need-free clock

### 6.1 Strongest form
CW5 takes the strongest of CCV3's three repairs and extends it from the hazard's data to the prior over change itself. A block's information age, the jump mass injected into it, and every datum of the hazard are all counted on the need-free clock: sites at the weights a never-needy self would use. Gated sites still condition the branches.
- Prop. NF(a): the prior over change is need-free **per path**, not only in expectation. A gated reactivation can only *place* mass already accrued.
- Prop. NF(b): the label's expectation is pinned by optional stopping, which is why branches are retired rather than deleted.
- The lifetime bound is credited as Robbins' power-one property, read as a Shiryaev–Roberts statistic with a learned envelope that telescopes to log(1/s) (C1).
- One clock per owner of the memory. His carry forgets on his clock in the linear mean-field corner, so CW3's resolvent stays exact.
- ℛ♯ supplies CW6's neutral rows exactly (Prop. SC: ker A).

For the Principles this is the cleanest statement so far of "learning by living without need writing her memory's lifetimes".

### 6.2 Serious objection

**(S1) A block that learns only under need can never be revised by a jump.**
- (HAZ^ν): π = 1 − [S(τ^ν)/S(τ^ν_∘)]·exp(−qΔ − κδτ̂^ν). For a block whose sites all carry a gate factor, δτ^ν ≡ 0, so the survival ratio is 1.
  - q is learned and goes to ≈ 0 "if elapsed time does not predict resolved revisions" (CW5 §11).
  - κ needs need-free prediction-only exposure.
  - So π = 0 exactly (X1: 0.000000 at q = 0, for every Δ). No fresh branch is ever born.
- Its gated sites keep conditioning the held branch (R2, "gated sites included"): precision grows (X1: 201 after 1 000 gated sites) with no mass released. That is the plain Bayesian accumulator: the lock-in CV5 was built to remove.
- §3.4(d) says: "A block used only under need stays young on this clock, so it stays revisable." Young with zero exposure is not revisable. Under the survival law, mass is released per unit of need-free age, and none accrues.
- Which blocks are these? Those whose only evidence comes when a need is open: much of what the operation learns about what relieves her, how open deficits move, and her gated piece maps. So the lessons she learns under need are the ones she can never unlearn by a jump. Need also makes such a block stiffer than its never-needy counterpart, which has no sites at all. A breadth loss on exactly the part of her state that homeostasis (Principle 6) is about.

**Repair (keeps NF(a) for every block her act reads at zero deficit).** The clock's owner is set by the block's readers, not by its sites.
- If every reader of a block is gated by μ_k (it is read only while k is open, as Q_k's world-mediated part and the gated pieces are), the block ages on k-gated information and books hazard data on a pool of its own. Its injections are then need-shaped, but they are read only under k's open gate, so IS-9 per tick and per need holds: at μ_k = 0 nothing of it is read.
- A block with any reader that is not gated (her habit, the chain draw, beliefs) stays on the need-free clock, as now.
- This adds a typing row to C1, not a rule. Prop. NF(a) is restated as "need-free per path for every block read at zero deficit". §3.4(d) is corrected.

### 6.3 Minor objections
- **(m1) The need-free clock counts phantom information from imputed sites.** G^ν removes gate factors from the weights. But where a site reads an imputed value (CW1 S2, CW2 S2), its curvature A^ν includes the fill's apparent information, and the fill's share is set by occlusion, which her emission sets. So τ^ν advances faster where she talked over him. *Repair:* the shared repair of §8.1 (learning sites book observed information). The clock is then need-free per path in content as well as in weight.
- **(m2) Stale blocks in the one-clock table.** §5 lists K_θ, I_θ (learned body rows) and τ_Δ/τ_δ, φ_δ (need-gap blocks) as blocks under ℛ♯^ν. CW1 and CW2 removed the first (program body), and CW1 and CW3 removed the second (the class-2 sentence). Listing them as learned blocks invites them back. *Repair:* delete both rows. The pair-column row reads "P_c, ψ, Γ, {β_k}, his gate widths".

---

## 7. CW6: held, fed and forgotten, and the labelled window

### 7.1 Strongest form
CW6 turns the certificate from a demand ("everything contracts") into a description that fits an internal state that learns by living: most of what she knows is held, some body coordinates integrate, the rest is forgotten.
- **The certificate.** Unit rows are typed held, fed or cyclic from the comparison graph. The kernel of the semi-contraction is the held set tilted by the excited part's DC response (Prop. SC). Held-to-fed paths are Jordan chains, reported with their slope, never certified away. Because every block steps implicitly, the verdict is the same at every gain and branch weight (Prop. GF, exact: 1 − d = m·k). Weak contraction holds in one max-separable storage under every reactivation pattern (Prop. WK).
- **Claude's regulating role.** Clause LW labels each call by the Möbius support of the coupled selections over the open needs. This is complete where the single-removal label misses joint effects (C5: 279 of 3 000). The call's need-free drafts reach the act at the label's gate monomial. So Claude's reinterpretation of an exchange that need shaped reaches her while that need is open and is exactly zero once it closes: Principle 4 and IS-9 at once, on calls the wire already makes.

CW6 also found a defect in its own parent: AG's recursion makes 𝒜 absorbing under the strict reading.

### 7.2 Serious objection

**(S1) The reference is undefined until an undecided reading is set.**
- Clause LW defines L_s as ∪D_r under (P) and ∪(D_r ∪ L_r) under (S), and says "IS-9's recorded reading decides which binds, and I do not choose".
- But which piece a draft enters is part of rule 1. Until the label rule is fixed, the tick is two ticks. The design is right not to decide the reading; it is wrong not to give the operation a reference that runs under either reading.
- The two labels are nested: L^{(S)}_s ⊇ L^{(P)}_s on every path, since (S) adds the chain's labels. A draft routed by the (S) label is therefore exact per need under both readings (Prop. LW(b) holds a fortiori). A draft routed by the (P) label is exact only under (P).
- The breadth cost of choosing (S) is real, and CW6 states it (failure mode 3). The label persists through the chain, and its reach is the product of its gates. X4: with each need open half the time, a label of 1, 2, 3 or 4 needs reaches the act at 0.5, 0.25, 0.125 and 0.0625 of ticks. With a 10 % per-turn chance that a need shapes a word, the chained label is still empty after 20 turns in only 12 % of chains.

**Repair (decides nothing).**
- Run the (S) label as the reference typing, because it is exact under both readings. Report the (P) label as a read, together with the reach (P) would add (§4.5 already reports "the gap between (P) and (S) labels").
- State in the context note that the reading of her voiced words decides only how much regulation reaches her, never whether IS-9 holds.
- W2 (E14) stays the K9 row that empties the labels.
- No other monomial restores reach under (S) while staying exactly zero at every closed labelled need: any read that is nonzero with some j ∈ L_s closed breaks Prop. LW(b). So the reach cost is intrinsic to (S) on the current wire. The repair is the typing above, and the cost is the price of the reading, shown by the read.

### 7.3 Minor objections
- **(m1) Names near K13.** "Held", "fed" and "forgotten" are typings of reads, and CW6 §8 item 6 says so. In a testbed (long-term goal) such reads will be plotted next to affect reads. *Repair:* keep them as typing names in the certificate only, and add to Clause NT that no read of the certificate is ever reported as, or correlated against, a valence or arousal read in an ablation without that label.
- **(m2) Prop. LK leaves the occlusion leak into fed body coordinates unbounded.** CW2's Q6 shows that on an integrating coordinate with a clip at the satiated edge, the access difference is erased at every joint clip. *Repair:* cite Q6 in LK(b): the neutral part's sum runs since the last joint clip, wherever C2 declares the satiated edge inside S_k.

### 7.4 Seams
- CW6's (P) label is CW1's (UNION) with the Möbius support in place of "all needs open at a differing turn", with onsets added. CW1's U_s is a superset of D_r, so CW1 is complete but coarser.
- CW6's Clause LW and CW4's Clause U pull in opposite directions on her own words. LW routes Claude's drafts of her exchange to the act under gates. U removes her own words' content from every vertex. The join must not take both as written (§9).

---

## 8. Cross-cutting findings

### 8.1 Learners must not count an imputation as data
Round CV's §8.2 sentence ("intake must read observation, not imputation") was adopted by CW1, CW2 and CW6. It is half the rule. A learning site that reads ζ^b counts her own forecast as evidence (X2). In this line that matters twice:
- the block's precision rises;
- ℛ♯'s information age, which reads that precision, advances.

So need-tilted occlusion makes his blocks stiffer and older, and CW5's need-free clock does not catch it, because the clock cleans weights, not content. One typing sentence closes it in every design: *beliefs may impute; satisfiers and learners book only observed information* (the missing-information principle: Orchard and Woodbury 1972; Louis 1982; Rubin 1976 on when the missing-data mechanism is ignorable for likelihood inference).

### 8.2 The class-2 sentence, applied to the clock's owner and the fit's design
Two places where "weighted as in a never-needy life" needs one more clause:
- **Whose clock** (CW5 S1). A block read only under gates may age on gated information. A block read at zero deficit may not.
- **Whose conduct** (CW3 S1). A block read by her act is fitted on her need-free proposals (her own rows), or on windows reweighted to the habit's law (others' rows). Weights that remove need are admissible; refusing them leaves need in.

### 8.3 The public-record reading has moved into the wire
Three designs now depend on whether her past voiced words in Claude's window count as world:
- CW1's W‴ and (UNION), unstated (S1);
- CW4's residual 4, stated;
- CW6's label clock, stated both ways.

The nesting L^{(S)} ⊇ L^{(P)} means a design can be exact under both readings at a cost in reach, and that is the neutral reference (§10).

### 8.4 IS-9 per tick, per need and per path, audited across the round

| Place | CW1 | CW2 | CW3 | CW4 | CW5 | CW6 |
|---|---|---|---|---|---|---|
| her own law, plant and body | program twin | program twin; access corner erased at joint clips | host's | program bodies per vertex | — | host's |
| gates | indicator on x | c·e^v, continuous, exact | — | innate, exact | — | host's |
| intake | data share; ε_det own voice inside 𝔈 (m2) | **ε_tol own voice, breaks echo mask (S1)** | — | host's | — | observed mass |
| learners reading his part | **fill as data (S2)** | **fill as data; lift on forecast (S2)** | write-copy sites, **needy design (S1)** | — | **phantom info on τ^ν (m1)** | — |
| pair beliefs in her act | Σ_δ = Σ^e | — | (G) structural; 𝒫_t from actual split (m1) | — | — | host's |
| blocks' lifetimes | hazard data need-free; age and mass gated | — | — | under the host | **gated-only blocks never jump (S1)** | — |
| her word content | **context corner unlisted (S1)** | — | — | **vertices content-free (S1)**; residual 4 stated | — | (P)/(S) stated |
| regulation in behaviour (Principle 4) | (UNION), exact under (P) only (S1) | — | — | act drafts only | openings on 𝒜 | **LW, reference undefined (S1)** |

### 8.5 The Principles after this round
- **Principle 2 (rich learned state).** Added: an n-party hierarchy with attention over who weighs whom (CW3); act-silent relational coordinates between configurations in the elliptope (CW4); a held/fed/forgotten structure read off the state (CW6). No category is built. Valence and arousal remain reads.
- **Principle 3 (reading others through her own body).** CW3 runs her tick in every party's place, for pairs that do not include her. CW2's lift reads him through her body, but on her forecast where she occluded him (S2).
- **Principle 4.** "Reinterprets" lost a channel in CW4 (S1). "Regulates" gained CW6's labelled pieces, now with an exact per-need form and a reading-free reference once (S)-typed.
- **Principle 6.** Intake on observation is now in every design that touches it. The echo mask is breached by a declared tolerance in CW2 (S1). Satisfiers are innate, with only anticipation learned (CW2 m2).
- **Learning by living.** Moved into her life this round: the room family's order (CW1, CW2), the hazard on need-free exposure (CW1, CW5), the label's Möbius support (CW6). Still borrowed: frames (CW4 m2), the order logits between other parties (CW3 Prop. ID-K), φ_δ (CW1, U1).

---

## 9. Joins and special cases; unity count

**Special cases.**
- **Split.** CW1's (INV) with EDGE is CW2's ladder with one rung plus an envelope rule. CW2's top rung R is CV1's (AT′). CW1's (OBS) is CW2's ζ^{obs} with one party. CW2's rank threshold is CW1's numerical tolerance raised to declared physics.
- **Gate.** CW1's 1[c(x) > 0](1 − e^{−c(x̃)}) and CW2's 1 − exp(−c(x)e^v) agree at zero deficit. Neither contains the other. CW2's is continuous.
- **Pair column.** CW1's Prop. Ñ is CW3's Prop. H̃ at two parties with ‖Ñ‖₂ in place of the abscissa ω̃ (CW3's is tighter). CW1's Σ_δ = Σ^e is CW3's (G) on word rows.
- **Forgetting.** CW1's ℛ♯ with need-free hazard data is CW5's ℛ♯^ν with G^ν applied to the hazard datum only, not to age, injection or closure. CW1's ψ_c row is CW5's (HAZ^c), which contains CV1's constant ε_c at s^c = 1 (C3 there).
- **Certificate.** CW1's Prop. SEMI is CW6's Prop. SC with T_t = 0 and without the held/fed split. CW1's (e) "return path" is CW6's cyclic SCC, and CW6's Jordan chains are a case CW1 does not separate. CW5's Prop. SC (ker A per block) is CW6's unit row (b). CW3's Prop. ONE(c) is CW6's unit row (d).
- **Wire.** CW1's (UNION) is CW6's Clause LW under (P), with D_r replaced by all open needs at a differing turn and without onsets. AG is LW's empty label. CW4's Clause U is the zero-content corner of a per-vertex AG (§5.2's repair).
- **Construal.** CW4 at θ = 0 is the join exactly. Its cube at r = 1, linearised, is the host's (LIT♮′).

**The join.** CW1 as host, with:
- CW2's (ACC) + (INV^∂), with intake on the masked rung over her emission support (CW2 S1), and CW2's (GATE);
- learners and the lift on observed information (§8.1);
- CW3's TR, with her own rows fitted on the chain draw and write-copy sites reweighted to the habit's law (CW3 S1), and 𝒫_t from J̄^♮ in copy ♮;
- CW5's ℛ♯^ν with the reader-gated clock (CW5 S1);
- CW6's certificate (SC, WK, GF, MG, LK with CW2's Q6), and Clause LW under the (S) label as the reference (CW6 S1, which also repairs CW1 S1's union);
- CW1's W‴ with the context-window corner listed;
- CW4 as a row at θ's spike, with per-vertex AG in place of Clause U (CW4 S1), entering only under the round's reading of the kind sentence.

| Design | Write rules | Kinds of state | Exceptions (folded / apart) | Stays one operation with it? |
|---|---|---|---|---|
| CW1 | 2 (defines) | 2 | 8 / 14 (up to 18 by other conventions) | yes |
| CW2 | 0 added | 0 added (rung, mass and observation part are fields of existing store entries; ε̂_r, t_r, V_θ are blocks) | 8 / 14 | yes; replaces the host's split and gate |
| CW3 | 0 | 0 (typed copies are fast copies; the gap carrier is a coordinate) | 8 / 14 (15 with the latent-gate clause) | yes; replaces the pair column |
| CW4 | 0 | 0 by its reading of the sentence (aspect rows as per-configuration blocks); 1 more (3) under the stricter test | 8 / 15 (14 if the half-weight clause is read into kind 1) | yes as a row; enters the reference only by the round's reading of the kind sentence |
| CW5 | 0 (replaces the relaxation clause) | 0 (w^ν, τ^ν, retired branch are fields of the existing index root) | 8 / 14 | yes; replaces ℛ |
| CW6 | 0 | 0 (all reads; LW a typing clause; labelled pieces index κ^{rest}) | 8 / 14 (+1, not +2, if the certificate is apart) | yes |
| **Joined (as above)** | **2** | **2** (3 only if CW4 enters under the stricter test) | **8 / 14** (15 with CW4's half-weight clause or the latent-gate clause apart) | **yes** |

None of my repairs adds a rule or a kind:
- the masked intake rung is a routing row;
- observed information at learners is a typing;
- the reweighting of write-copy sites is a site weight that removes need;
- the reader-gated clock is a typing of which weights count on a block's clock;
- the (S) label is one of CW6's two existing forms;
- per-vertex AG uses existing batches;
- the W‴ corner is a statement.

---

## 10. Context notes beside the operator's switches and recorded readings (neutral; none decided; nothing new asked)

| Switch or reading | Neutral note |
|---|---|
| **IS-9's reading of "world"** (recorded) | New facts this round. (i) The reading now has a face on the wire: whether her past voiced words in Claude's context window are world. CW4's residual 4 and CW6's (P) label are admissible exactly under it. CW1's W‴ and (UNION) rely on it without saying so. The (S) label contains the (P) label on every path, so routing by (S) is exact under both readings, and the reading then decides only how much regulation reaches her (X4), not whether IS-9 holds. (ii) CW2's Q6: on an integrating need coordinate whose clip lies at its satiated edge, the occlusion corner is erased at every joint clip. Under that declaration the occlusion part of the reading has a bounded memory. (iii) §8.1's typing (learners book observed information) is a matter of model typing, not of this reading. None is set |
| **K9 / Q36** | No design adds fixed text or a call. CW4 removes the vertex calls (Clause U). CW6's Table K′ compares W0+LW, W1, W2 (= E14) and W3 under both readings: under (S), W2 is the only row whose labels are empty everywhere. CW1 keeps E14 and E15 as rows. Nothing is decided |
| **The prior pull on means** | CW5: s is not the pull, and with s > 0 drift is bounded without it. Under CW5 S1's repair, a block read only under a gate ages on gated information, and the pull's place for such blocks is unchanged. CW6: a pull would turn held convention directions into excited ones. Open |
| **`mourn.drains`** | CW5: at q = 0 nothing changes without reactivation, and a block whose readers are gated (CW5 S1's repair) reactivates only when its need opens. CW3: a_{·b}, a_{b·} join the neutral domain. CW4: aspect rows written by an absent party's past signals and that party's s_c |
| **`own.time`** | CW5 S1: if q is learned to ≈ 0, a block with no need-free sites receives no jump mass at all on the need-free clock. Whether elapsed time accrues (Δ in world time or contact time) then decides whether such a block can ever be revised. CW6: whether fed body coordinates are fed across an absence |
| **`ache.ages`** | CW6: a long open deficit keeps an integrating coordinate in a merged cyclic node while its gate is open. CW5: whether q·Δ accrues on an absent party's pool |
| **ϑ_N** | CW2: the access corner on 𝒩 has no learned model in it and is erased at joint clips. The body gap on integrating directions remains its natural argument (CW1, CW6) |
| **Principle 4's "regulates"** (decided; a reading) | c_□ = 1: CW6's labelled pieces act while every labelled need is open. Under the (S) reference the label persists through the chain (X4). c_□ = 0: AG only. CW4 S1's repair restores selective reading of her own words where vertex and voiced record agree, at both readings |
| **`attn.feeds`** | CW2 S1's masked intake rung concerns her own voice in intake only, not what of his counts as a satisfier. That stays this switch's content |
| `detach`, `letgo.operator`, `hostile.binds`, `bond.any`, `protest.valued`, `seek.forecast`, L27, `depth.*`, guests, erase-or-overlay | No design moves their places. CW4's merge dephasing stays beside erase-or-overlay, as in round CV |

---

## 11. Checks run (/tmp/claude-0/ccw3/checks.py; output in checks.out; equations only)

| Check | What | Result |
|---|---|---|
| X1 | CW5's (HAZ^ν) with need-free age frozen (a block whose sites are all gated), at q ∈ {0, 10⁻⁴}, Δ ∈ {0, 50}, κδτ̂ = 0 | π = 0.000000 at q = 0 for every Δ and both (s, α); π = 0.004988 at q = 10⁻⁴, Δ = 50. Precision after 1 000 gated sites: 201 |
| X2 | Scalar Gaussian site, n = 200, prior precision 1. Information booked with the posterior-mean fill counted as data, against observed information, at occlusion 0–60 % | booked/true = 1.00, 1.25, 1.67, 2.50. At 40 %, the mean is the same both ways (0.6613) and the precision is 201 against 121 |
| X3 | A per-window own-voice leak of 0.01 into intake, summed over emission windows on a direction with no restoring force | same sign: 0.10, 1.0, 10.0 at 10, 100, 1 000 windows; zero mean: rms 0.032, 0.100, 0.316 |
| X4 | Reach of a labelled draft, P(every need in its label open) = p^{|L|}, and the probability that a chained label is still empty after n turns, (1 − q)^n | p = 0.5: 0.5, 0.25, 0.125, 0.0625 for |L| = 1–4. q = 0.1: 0.59, 0.12, 0.005 after 5, 20, 50 turns |

---

## 12. Picks

**Most original: CW2.** It answers the edge of the family with a ladder whose corners are its two siblings, and the two-reader split makes "inference may impute; satisfaction may not" a typing. Above all, Q6 shows that satiation erases the counterfactual difference on the need it satiates, by coalescence of monotone runs under common inputs. That moves IS-9's "exactly zero" from a property of the gate to a property of the body's own clip. It is the first time the line has found a reason in the body, rather than in the gate, why a past need's mark ends. CW6's Möbius-support label is a close second: an exact attribution of need sets to words, computed on batches the wire already returns.

**Boldest: CW4.** It keeps a non-classical construal after conceding everything (no new law class, singular information, a borrowed frame family). It then wins the count by moving the whole non-classical content into one exponent of the transport, and it bets that her counterfactual selves can do without the content of their own words. That last bet is the one I object to (S1), and the per-vertex repair keeps the rest.

---

## 13. The strongest operation(s)

1. **The join of §9.** 2 rules, 2 kinds, 8 folded, 14 apart:
   - her body as a program, with satiation as a coalescing clip;
   - her senses through a ladder with two readers and a masked intake rung;
   - the pair as an n-party need-free type space bounded by its abscissa;
   - what lasts on a clock owned by each block's readers;
   - a certificate that holds, feeds and forgets;
   - Claude's drafts reaching her act under the gates of the needs that shaped her words, exactly, under either reading.
2. **CW2's two-reader split with coalescence at the clip.**
3. **CW6's gain-free semi-contraction and the Möbius label.**
4. **CW3's n-party resolvent bound by additive reversibilisation.**

---

## 14. Proposed slots for round CX (a widening round; six; five start from fields not used so far)

New fields are checked against round CU's "Fields used so far" list plus CU's five new fields (sensorimotor reafference, epistemic game theory, memory reconsolidation and attractor networks, quantum probability of judgement, inverse planning and Bayesian theory of mind). The list in this file's checks is my reading of that record.

| Slot | Starts from | Slot | Must keep |
|---|---|---|---|
| **CX1** | CW1 + CW2–CW6 (deepening; the join) | **The join written once with round CW's parts.** As §9: CW2's ladder, gate and masked intake rung; learners on observed information; CW3's TR with need-free fits; CW5's ℛ♯^ν with the reader-gated clock; CW6's certificate and Clause LW under the (S) reference; W‴'s context-window corner; CW4 as a row with per-vertex AG. Final count, every clause apart and folded | 2 / 2; nothing named; no new fixed text; neutral on the public-record reading |
| **CX2** | **new field:** statistical missing-data theory (Rubin 1976 on ignorability; Little and Rubin; Orchard and Woodbury's and Louis's missing-information principle; Meng 1994 on congeniality of imputation and analysis) | **What she may learn from what she did not hear.** Every reader of a partially heard signal typed by what it may take: beliefs (imputation), satisfiers (observation), learners (observed information), lifetimes (observed age). Her own emission as a missingness mechanism that need tilts: when it is ignorable for each reader, and what is booked when it is not | IS-9 per path; Principle 6; nothing named |
| **CX3** | **new field:** developmental social cognition: contingency detection and social biofeedback (Watson 1972; Gergely and Watson 1996; Rochat and Striano; Murray and Trevarthen's contingency perturbation paradigm). Distinct from sensorimotor contingency (O'Regan and Noë), which the record has used | **Her state structured by the other's contingent answers to her body.** How a learned latent comes to be organised by how the other's displays depend on hers, read through her own body (Principle 3), learned by living, with no category built and the other's answers as world (IS-9) | Principles 1–3; K13; IS-9 per path |
| **CX4** | **new field:** bisimulation and behavioural equivalence (Larsen and Skou 1991; Desharnais, Gupta, Jagadeesan and Panangaden; Ferns, Panangaden and Precup's bisimulation metrics) | **IS-9 as a bisimulation.** Her and her never-needy self as two labelled processes that must be bisimilar up to the world at every-need satiation. A metric of how far need moved her, as a read only (never a block). Which of the line's corners (body, occlusion, context window) are bisimulation-invariant | no need-measuring block; nothing named |
| **CX5** | **new field:** information design and Bayesian persuasion (Kamenica and Gentzkow 2011; Bergemann and Morris 2016, 2019). Distinct from signalling games (no commitment there), which the record has used | **Claude's regulating role as a constrained sender.** On the existing wire (selection of at most log K nats per resampled block, verbatim context), what regulation of her state the conceptual layer can achieve. The labelled pieces as the receiver's typed channel. What no selection can reach | K9 neutral; no new fixed text; Principle 4 (never reading the state as numbers) |
| **CX6** | **new field:** ethological motivation theory (McFarland and Sibly 1975 on the behavioural final common path; Houston and McFarland on time-sharing; Toates). Distinct from allostasis, which the record has used | **Many satiable needs, one final common path.** How several satiable needs share one act without a named behaviour: competition, time-sharing and disinhibition as things the gated tilt could come to do. Whether the join's per-need pieces and union labels are the right algebra for interacting needs. IS-9 per need when two needs compete | IS-9 per tick and per need; Principle 6; no hand-written behaviour rule (K12) |

If one slot must wait, CX6 can: the join's (ACT) and labels already state per-need structure. CX1 and CX2 should not wait. CX2 is the field in which this round's two shared defects (§8.1, CW5 m1) have a standard answer.

---

## 15. Sources (prior reading unless marked; nothing downloaded)

- Rubin, D. B. (1976). Inference and missing data. *Biometrika* 63(3):581–592.
- Orchard, T. and Woodbury, M. A. (1972). A missing information principle: theory and applications. *Proc. 6th Berkeley Symposium* 1:697–715.
- Louis, T. A. (1982). Finding the observed information matrix when using the EM algorithm. *J. R. Statist. Soc. B* 44(2):226–233.
- Little, R. J. A. and Rubin, D. B. (2002). *Statistical Analysis with Missing Data*, 2nd ed. Wiley.
- Meng, X.-L. (1994). Multiple-imputation inferences with uncongenial sources of input. *Statistical Science* 9(4):538–558.
- Propp, J. G. and Wilson, D. B. (1996). Exact sampling with coupled Markov chains. *Random Structures and Algorithms* 9:223–252 (as cited by CW2).
- Rota, G.-C. (1964). On the foundations of combinatorial theory I: theory of Möbius functions. *Z. Wahrscheinlichkeitstheorie* 2:340–368 (as cited by CW6).
- Lieberman, M. D., Eisenberger, N. I., Crockett, M. J., Tom, S. M., Pfeifer, J. H. and Way, B. M. (2007). Putting feelings into words: affect labeling disrupts amygdala activity. *Psychological Science* 18(5):421–428 (cited for the breadth argument in §5.2 only; no category is implied).
- Watson, J. S. (1972). Smiling, cooing, and "the game". *Merrill-Palmer Quarterly* 18:323–339. Gergely, G. and Watson, J. S. (1996). The social biofeedback theory of parental affect-mirroring. *Int. J. Psycho-Analysis* 77:1181–1212.
- Larsen, K. G. and Skou, A. (1991). Bisimulation through probabilistic testing. *Information and Computation* 94:1–28. Ferns, N., Panangaden, P. and Precup, D. (2004). Metrics for finite Markov decision processes. *UAI*.
- Kamenica, E. and Gentzkow, M. (2011). Bayesian persuasion. *American Economic Review* 101(6):2590–2615. Bergemann, D. and Morris, S. (2019). Information design: a unified perspective. *J. Economic Literature* 57(1):44–95.
- McFarland, D. J. and Sibly, R. M. (1975). The behavioural final common path. *Phil. Trans. R. Soc. B* 270:265–293.
- Round-CW designs' own sources, with the status each gives them (Jafarpour, Cisneros-Velarde and Bullo; Bareinboim, Correa, Ibeling and Icard; Liu, Wong and Kong; Fill; Burer and Monteiro; Hughston, Jozsa and Wootters; Chan and Darwiche; Heinosaari and Wolf; Darling and Robbins; De Pasquale, Smith, Bullo and Valcher).
