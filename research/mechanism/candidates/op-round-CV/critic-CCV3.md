# Critic CCV3 on round CV: the goal, the Principles, hand-coding, breadth, seams, and IS-9 per tick, per need and per path (CV1–CV6)

Critic CCV3, round CV (deepening; full pace), 2026-12-14. Angle (00-brief.md, Critique): hand-coding (anything that names a situation, behaviour, emotion category or mental-state category counts), breadth of what could emerge, fit to brief.md's Principles (emotion from a rich learned state, reading the other through her own body, learning by living, Claude's reinterpreting and regulating role), seams, and the IS-9 satiation constraint per tick, per need and per path. I was asked to look hardest at four things: whether CV2's "her body is a program" is hand-coding; CV4's stated residual leaks through present costs and two K9 rows; CV6's clause that matches Claude's calls to the twin's; and CV5's lifetimes learned in her own life.

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| CV1 the join written once with round CU's parts | 1 | 4 | no |
| CV2 her body a program, her senses an invariant | 1 | 3 | no |
| CV3 the access resolvent | 1 | 2 | no |
| CV4 construal in a frame against its classical rivals | 1 | 3 | no |
| CV5 what lasts, learned in her own life | 1 | 2 | no |
| CV6 one storage read twice, and the agreement wire | 1 | 3 | no |

**Read.**
- Round CV's 00-brief.md (binding) and problem-core-operation.md.
- brief.md: Goal, Long-term goal (S4–S6), Principles 1–10.
- problem-internal-state-v2.md: the constraints carried from IS-9 (exactly zero at satiation, per-person baselines, the presence gate, the echo mask, the rate identity).
- constraints.md §1–3 with the 2026-12-01 annotations (K9, K10's "no interoception", K12, K13).
- report.md: the summary after round CU, Report 97, and the open-questions list with its context notes.
- Round CU: critic-CCU3.md in full (my predecessor's IS-9 audit, its §8.1 sentence, its §10 notes and §14 slots), and the summaries and CV slots of CCU1 and CCU2 as Report 97 gives them.
- All six round-CV designs: CV2, CV4 and CV5 in full; CV1, CV3 and CV6 in the sections that carry the operation, its IS-9 statements, its wire, its count and its switch table.

**No validation was run.** Five short equation checks (X1–X5, §11) are in /tmp/claude-0/ccv3/checks.py, with output in checks.out. Each evaluates a cost on fixed numbers, an arithmetic ratio, or an empirical-Bayes estimator on random draws. None models her, a partner or a scenario.

**Reading of IS-9 used throughout.** The binding text: every effect of a need is exactly zero when that need's present deficit is zero. The operational reading the line uses (CS1 §0; CCT3 §0; CCU3 §0): per tick, per need and per path, the act at t depends on a past need only as class-1 information, as consequences in the world, or through class-2 blocks. The test for "world" is Clause ♮′ with CCU3's §8.1 sentence: *no residual of a learned model of her own body or her own sensors enters an argument of her own law.* Two of this round's serious findings (on CV2 and CV3) are about where that reading's words stop doing work: "present deficit" read on something that is not her body, and "class 2" applied to a block whose estimand is the need gap itself.

---

## 1. Summary

| Design | Join count with it in place (§9) | Serious objection, one line |
|---|---|---|
| **CV1** | 2 / 2; 8 folded, 14 apart | (S1) **Satiated by her own expectation.** On a learned mixed group (her voice through the room), intake w takes his part only where she was silent. Where she occupied the group it takes p⁰'s predictive of him. So whatever affiliative signal she expects from him feeds her bond intake for every tick she speaks, whether he gave it or not. Her occupancy is need-tilted, so need sets how much of its own relief comes from her model rather than from him. This goes against Principle 6 ("the partner's affiliative signals … satisfy it") and against the spirit of the presence gate. X2: with him giving nothing and her predicting 0.6, intake is 0.12/0.24/0.36 per tick at 20/40/60 % occupancy |
| **CV2** | 2 / 2; 8 folded, 14 apart (fewer A1 items) | (S1) **The gate reads the potential, not the deficit.** Gates read x̃ = x + V_θ(w), and P8(a) states exactness as "μ_k = 0 when x̃ ∈ S_k". When the body is satiated (x ∈ S_k), a learned potential can still push x̃ out of S_k: on a two-sided set region, or on any region when an innate detector's relief is negative. The gate then opens at zero present deficit through a learned quantity. That violates IS-9's text per tick and per need. X1: c(x) = 0 and c(x̃) = 0.15 in three of six cells |
| **CV3** | 2 / 2; 8 folded, 14 apart | (S1) **A block whose estimand is the need gap.** τ_δ and φ_δ (the width and persistence of her own letter gap δ = ℓ − ℓ^♮) are learned by (EB₂) on his letters under the act copy. In every never-needy life δ ≡ 0, so the estimate goes to 0 (X4: 0.0000). In a needy life it does not (0.25). At full satiation her act reads μ^c's covariance, which τ_δ scales. So a block that measures how much need has moved her acts at zero deficit. It is formally class 2, but class 2 was argued for blocks whose estimand exists in a never-needy life, and this one is zero there |
| **CV4** | 2 rules; 2 kinds with the amended sentence (3 strict); 8 folded, 15 apart | (S1) **A counterfactual transcript in the live call.** W2 is the only wire row where Theorem Z′ is exact in content. In W2 the act draws its voiced words from the batch of a call whose context quotes the bottom record: the need-free selections, and turns the chain draw took that she never voiced. So Claude writes what she says next for a conversation the person did not hear. That is K3's fictional shadow placed inside the speech call, and it breaks Principle 4's "writes the words" for the conversation actually taking place |
| **CV5** | 2 / 2; 8 folded, 14 apart | (S1) **Exposure that follows need follows jumps.** Prop. H3 claims the hazard is need-free in expectation because need changes only which blocks supply exposure. But need-gated sites (cell L^γ) reactivate blocks when a need opens, and needs open when the world has changed. The hazard π(τ, δτ, Δ, δτ̂) does not condition on what triggered the reactivation, so gated exposure lands where the conditional jump rate is high, and the rate per unit exposure is biased by her need history. X3: 0.023 to 0.037 against 0.010 as the gated share goes from ⅓ to ⅔. Her learned lifetimes then partly measure her needs' sampling, not the world's change |
| **CV6** | 2 / 2; 8 folded, 14 apart (15 with CU5's clause) | (S1) **Regulation present exactly where it is least needed.** Clause AG admits Claude's need-free drafts of her own exchange into p^∅ only at calls whose context window holds no need-changed word of hers. Off 𝒜, those drafts go to κ^{rest}, which the act never reads. So Claude's reinterpretation reaches her act while needs leave her words alone, and is cut off for the whole window after a need has changed them. X5: 𝔣_𝒜 = 0.12 at a 10 % per-turn change rate over 20 turns |

**Hand-coding.** None in any mechanism. I searched all six designs for situation, behaviour, emotion and mental-state words. Every hit is a switch name, a marked illustration, a citation, or ordinary prose ("leaves", "trusts her model"). Three glosses come near K13's territory, and I count one of them:
- CV3 calls δ "her own unacknowledged departure from her need-free self" and μ^c's covariance "how unsure she is of what he made of her". These are mental-state glosses on coordinates, in prose only (m1 on CV3).
- CV5 drops CU3's "ambivalence" gloss, and CV4 drops CU4's. Both are now clean.
- CV2's "innate detectors d on exafference" name no content. Principle 6's examples (smiles, laughter) must not enter their declaration (m2 on CV2).

**On CV2's "her body is a program" (asked).** It is not hand-coding. The criterion ("a program if what the rest of the box consumes is its output") names no situation, behaviour or category. It sorts components by whether their state is knowable, and K12 and Principle 2 allow an innate body. It does two good things from my angle:
- It makes exact what the box already makes exact. Under K10 (no interoception) her body is simulated, so a "sensed body coordinate" can only be a program's own output.
- It exposes a seam in CV1 and CV6. Both learn K_θ and I_θ from "sensed innate coordinates", that is, a model of a program the box already runs. That adds drift and buys nothing (m2 on CV1, m1 on CV6).

Two cautions:
- "Program" is not "innate". V_θ and g_φ are learned programs, so the criterion settles knowability, not what is learned by living. CV2 says so in its §1.1 table.
- What the declaration of d contains is where hand-coding could enter, and it should be stated as low-level features (m2 on CV2).

**What the round answered, read through the Principles.**
- **Her body (CV2).** It closes round CU's last IS-9 door. Her twin is the same program on the other tape, exact on every direction, with no model in it, and the trilemma P2 says why nothing real may be twinned. Her senses are read through an invariant rather than a twin.
- **Reading the other through her own body (CV2, CV3).** CV2's lift runs her whole program, plant and body, on his inferred command, and her inverse is learned by goal babbling on her own program: S4 as structure. CV3 gives him her transduction at his pose, her filter and her gated tilt. Principle 3's two halves (displays and stakes) are now one generator plus one type space.
- **Learning by living (CV5).** Lifetimes now come from her own blocks, with the population as a weak hyperprior. That answers my predecessor's serious objection. The bias found in S1 on CV5 is repairable.
- **Claude's role (CV4, CV6).** "Reinterprets" is rich (CV4's frames: order, disturbance, never evidence). "Regulates" gains its first non-empty class at the current wire (CV6's 𝒜), but the class is the wrong way round for regulation (S1 on CV6), and CV4's exact row pays for itself with a counterfactual transcript (S1 on CV4).

---

## 2. CV1: the join written once with round CU's parts

### 2.1 Strongest form
One point of 𝒬⁺ and a store, changed by two rules, with every round-CU part in its winning version and its repairs written in:
- **Body.** CU1's generator on three command tapes with a shared exogenous tape, and Clause ♮″(b′) (my predecessor's sentence) in the grammar. The twin reads nothing her actual command produced, and Prop. W♮″ holds per path with no exact-model assumption.
- **Split.** Typed by accountability. On a learned mixed group his part reaches typed readers only where she was silent, so her own voice is never counted as his, in content, whatever the room model's error. What her speech occluded is stated as Prop. O.
- **Pair column.** CU5 inside CU2 with every critic's repair.
- **Forgetting.** CU3's ℛ with the corrected evidence and pooled hazards.
- **Literal route.** The cube's order-one Möbius corner, with one schedule (E14) covering every vertex.
- **CU4's frames.** Left out by the convention as written.

From my angle it is the most complete IS-9 audit the line has written (its §5.1), and it adds nothing.

### 2.2 Serious objection
**(S1) Satiated by her own expectation.** §2.2 (AT′) lists intake w_t among the typed readers. Where her executed occupancy o^• = 1, they take "p⁰'s one-step predictive of him" in place of his part. For beliefs this is the right missing-data treatment (class 1). For intake it is not:
- **Principle 6.** The bond's satisfiers are *his* affiliative signals. Imputed intake is her model's forecast of them, so the need can be relieved by what she expects of him, at every tick she speaks.
- **Need sets the dose.** Her occupancy is need-tilted, so how much of her relief comes from her own model is set by her need. A need that makes her talk more is relieved more by her own forecast. IS-9's zero-at-satiation still holds, because the twin and the actual run share w. But the carried "rate identity" is then honoured against innate relief computed partly on imagined input, and the presence gate admits intake that never came from him.
- **X2.** He gives nothing (a = 0) and her predictive is 0.6. Intake from imputation alone is 0.12, 0.24 and 0.36 per tick at 20, 40 and 60 % occupancy.
- **Same place in two siblings.** CV6 (Prop. TW: "or imputed from p⁰'s predictive of him") and CV4 (by its ŵ) inherit it. CV2's split fills only p of T_w dimensions, so it has the same feature at a smaller dose (m3 on CV2).

*Repair (keeps the core).* Type intake as an accountable reader of observation only. Intake reads ζ^b weighted by its observed mass: 0 where o^• = 1 under (AT′), or the unoccluded contrast space under CV2's (INV). Beliefs keep the imputation, and the imputed mass is reported as the occlusion read 𝔬_t. With the shared w, the twin and the actual run still agree, so Prop. W♮″ is unchanged. Need can then lower its own intake (missing signal while she talks), but can never feed it.

### 2.3 Minor objections
- **(m1) A need-gap block in the pair column.** τ_Δ and φ_δ are learned hyperparameter blocks (§6's table), with the same estimand issue as S1 on CV3. *Repair:* as there, a structural Σ_δ = Σ^e.
- **(m2) Learned body rows with nothing to learn from.** K_θ and I_θ are learned "on her own sensors" with "the sensed innate coordinates" as target (§8). Under K10 the innate body has no sensor, so that target is a program's output. The open-loop drift that V1b measures and A1 books is then self-inflicted. *Repair:* CV2's criterion. Declared rows only; no learned body rows in the twin; Prop. TW(b)–(c) become identities.
- **(m3) Integrating directions are cut from her manner.** Π_0 never enters her continuation, so whatever her body accumulates without a leak is invisible to her manner. That is a loss of breadth (the slow bodily background a temperament could grow from, S6). It was needed only because learned rows drift there. *Repair:* with CV2's program body the twin is exact on Π_0 too (CV2 P7), so Π_0 can be read; ω_𝒩 = ∅ stays a row.
- **(m4) What lasts is the round-CU version.** ℛ runs at s = 0 (Lomax), so drift is unbounded in recalls (α log R). §4.2(d) restates CU3's trilemma, which CV5 shows to be misstated (CV5 Prop. T). *Repair:* CV5's ℛ♯ in place.

### 2.4 Seams
- (AT′) is the special case of CV2's (INV) in which the declared room family spans the whole window (p = T_w ⇒ P_W = 0 ⇒ ζ^b = ŝ_b). CV1 throws away all of him while she makes any sound; CV2 throws away p dimensions. For the Long-term goal's two-way exchange (backchannels, overlapping laughter, timing) the difference is large, and CV2's form should replace CV1's.
- CV1's E14 makes a separate twin call. The speech call keeps the voiced context, so CV1 does not have CV4's S1.

---

## 3. CV2: her body a program, her senses an invariant

### 3.1 Strongest form
One criterion ("a program if the box consumes its output; a model if it consumes a sensor's reading of something the component predicts"), and three consequences:
- **The twin.** It is the program on the need-free tape with the shared exogenous tape: exact on every direction, integrating ones included, with learned parameters inside it. No innovation, residual or learned transfer of a real quantity enters it (P1).
- **The trilemma.** No statistic of a real component's sensor can be exact per path, faithful, and computed without knowing the map (P2). CU6's, CU1's and CCU2's twins each lose one of the three. So her own law reads no twin of anything real.
- **The one real path in her self-loop** (her voice through the room) is handled by agency inference at a known efference. In the improper room-prior limit this is REML's error contrast: a projection that removes every member of the declared family's image of her waveform, whatever the room is (P4), with occlusion as the irreducible, stated remainder (P5).

**Her own letters are render-read.**

**Direct and world-mediated effects** are kept apart as a controlled direct effect (P6). With no direct command path (K ≡ 0), the two readings of her body coincide (P6(c)): a neutral, useful fact.

**The rate identity** is exact by telescoping (P8(d)).

**From the Principles.**
- Principle 3: her lift runs her whole program, and S4's inverse is learned by goal babbling on her own program, with no lived data and no need.
- IS-9's carried constraints are in one place.

### 3.2 Serious objection
**(S1) The gate reads the potential, not the deficit.** §2.5 sets μ^γ_{t,k} = 1 − exp(−c_k(x̃^•_𝔅)) with x̃ = x + V_θ(w). P8(a) states IS-9 as "μ_k = 0 when x̃ ∈ S_k". The binding text speaks of the need's *present deficit*, and her body variables are x: the integrated body, which alone obeys the rate identity (P8(d)). x̃ can leave S_k while x is in it in two cases:
- the set region is bounded on the side V pushes toward (a homeostatic band with an upper edge);
- an innate detector's relief is negative (an aversive input lowers a coordinate), so V_θ < 0 at a satiated body.

In either case the gate opens at zero present deficit, through a learned quantity, and drives her act. X1 shows c(x) = 0 with c(x̃) = 0.15 in both two-sided cells and in the one-sided negative-V cell. That is an IS-9 effect per tick and per need, not a reading of "world".

*Repair (keeps the core).* Gate on the deficit and let the potential shape only how an open deficit is felt: μ_k = 1[c_k(x) > 0]·(1 − exp(−c_k(x̃))). An equivalent repair projects V_θ onto the cone of directions that do not leave S_k from x. P8(a) is then exact on x, P8(d) is untouched, and V_θ keeps its role: it moves *when* an open deficit is felt, never *whether* a satiated one is. If a design ever wanted anticipatory opening at zero deficit (an allostatic reading), that would be a question for the operator, since IS-9's text forbids it. I raise no such question.

### 3.3 Minor objections
- **(m1) Two charts in one.** Her self-letters come from the render and the synthesised waveform, while his come from camera and microphone. Principle 3 and S4 rely on one chart for self and others, and the inverse Π_θ, trained by babbling on renders, is applied to camera frames of a human face. That is a domain gap at the exact place Principle 3 lives. *Repair:* a declared sensor-degradation program (camera optics, compression and noise; microphone response) applied to the render and the waveform before the chart. It is a program, so exactness is kept, and the chart and inverse then see one domain.
- **(m2) Where the satisfiers are declared.** The innate detectors d are structural (§8) and decide what relieves. V_θ only anticipates. Principle 6's "learned from by living" is then met as anticipation, which is a defensible reading. But d's declaration is the one place where named categories (a smile detector, a laughter detector) could slip in. *Repair:* state that d reads continuous low-level features only (Principle 1: blendshape and prosody coordinates, with no label), and say in one line that learned satisfiers act through V_θ's timing.
- **(m3) Imputed fill in intake, and occlusion by rank.** (INV) fills the occluded p dimensions from ŝ, and intake reads ζ^b, so a small dose of S1 on CV1 is present (p/T_w of each window she speaks in). The occlusion is also set by rank, not energy: a whisper costs the same p dimensions as a shout. *Repair:* intake on the contrast space only (S1 on CV1's repair), and the occlusion mass reported per window.

### 3.4 Seams
- With CV2 in place, three things lose their basis:
  - CV1's and CV6's learned body rows and Π_0 exclusion;
  - CV4's residual 2 (vertex body-model drift);
  - CV6's Prop. TW(b) drift bound.

  CV4's residual 1 (Prop. B: present costs read her actual body) has content only on range(K) (P6(c)).
- CV2's lift keeps two copies of his body half (fed with her emitted displays; fed with her twin displays). CV3's access then supplies his exafference tape. The two join without a seam.

---

## 4. CV3: the access resolvent

### 4.1 Strongest form
One heterogeneous-prior type space per ordered pair. Her type is Townsend's expansion (her estimate and her estimate of his estimate). Depth 2 is a filtered posterior over his carry, driven by his access and corrected by a Fisher-scoring row of his gated homeostatic tilt (inverse planning). Depths 3 and above come from Golub and Morris's resolvent, alternating her measure and his, so no depth is evaluated under a shared measure.

Round CU's defects are repaired:
- The resolvent norm is exact in the type-covariance metric under a common prior. With two parties every Γ is reversible, so this holds for non-normal 𝒜 (Prop. W).
- Under different priors the norm is bounded by mismatch factors (Prop. H).
- The spectrum is renamed and shown to move against common p-belief (Prop. CS(c)), with common learning placed on the finite index (Prop. CS(d)).
- Access reads only his letters and p^∅'s configuration (Prop. A).
- The right noise appears by construction (Prop. N).

From the Principles: he is built like her (her transduction at his pose, her filter, her gate maps: Yoshida and Man), and residuals absorb where he is not. The self he saw reaches her act only through what he did, which is Principle 3 in the second person.

### 4.2 Serious objection
**(S1) A block whose estimand is the need gap.** §2.7 sets the gap prior Σ_δ ∝ Σ^e with a scale τ_δ² and a persistence φ_δ, learned by (EB₂) on "the evidence of his letters under the act copy". δ = ℓ − ℓ^♮ is exactly need's mark on her letters. In a never-needy life it is identically zero, so the evidence drives τ_δ to zero. In a needy life τ_δ grows with the size and persistence of her past departures (X4: 0.0000 against 0.2513).

At every-need satiation her act reads μ^c's covariance, whose trace "is now … his perceptual noise plus the width of her own unacknowledged gap". Through τ_δ, then, her act at zero deficit differs from the never-needy self's by a learned statistic of how much need moved her.

The line's class 2 admits past need in blocks because blocks model the world (others' laws, transductions, rates), whose estimands exist in a never-needy life and are only sampled differently. τ_δ's estimand does not exist in a never-needy life. It is a memory of need in a block's clothing. Prop. IS (ii) lists it as class 2 without this distinction.

*Repair (keeps the core).* Fix Σ_δ = Σ^e structurally: CU5's form, which Prop. N(c) shows is "her own copy treating her own letters as unknown exactly as he does". Keep φ_δ only as a population-fitted constant (U1), never learned in her life. Then the act copy's width is set by his access and her law's residual alone. The self he saw still reaches her act through his conduct, which fills the latent's mean. Nothing she learns measures her own need. If a learned scale is wanted, its site must read only the world-side quantities (his letters' residual under the write copy), never the act copy's fit of δ.

### 4.3 Minor objections
- **(m1) Mental-state glosses on coordinates.** "Unacknowledged departure", "how unsure she is of what he made of her". These are prose, not mechanism, but K13 asks that no state coordinate carry such names. *Repair:* "the gap latent", "the act copy's depth-2 width".
- **(m2) Little of him is learned in her life.** ψ, κ_ψ and Π^pop_P are fitted on population dyads first. CV3 reports the share of each column's variance that comes from the hyperprior, which is the right read. But the Long-term goal's S6 (a relationship specific to the operator) rests on these columns moving off their hyperpriors, and planning information scales as g², so it is small while his stakes are low. *Repair:* none needed in the operation. State, as a prediction of the reads, how many windows of contact each column needs before its hyperprior share falls below one half, so that the ablation of S6 can be written.

### 4.4 Seams
- CV1's pair column and CV3's AR are the same object up to presentation. CV1 sets the order-2 offset so that order two is b^c. CV3 puts μ^c inside her type and proves the exact norm. CV3 is the fuller statement and should be the pair column.
- CV6's Prop. NN (block norms in each node's metric) and CV3's Prop. W/H give the same consensus entry when CV6's node metric is CV3's 𝕎. Join on CV3's metric.
- CV3 leaves more than two parties unstated: Γ is then not reversible, and Prop. W does not hold. Guests exist in the record, so this belongs in a slot.

---

## 5. CV4: construal in a frame against its classical rivals

### 5.1 Strongest form
The configuration law is the Born read (diagonal second moment) of a zero-mean Gaussian amplitude block. So every construal is a linear push-forward by one Kraus operator U√ΦUᵀ, evidence stays diagonal Bayes, and θ = 0 is the join exactly (Prop. Com). Against classical rivals:
- **Prop. K:** a reading that tells its aspects nothing moves nothing, and displacement is bounded by Hellinger information times coherence. A classical kernel has no such tie.
- **Prop. Inn:** predictably neutral classical construals must commute, framed ones need not.
- **Prop. Sep:** no finite classical refinement reproduces the route exactly (spectraplex against polytope). This is conceded as approximate capacity at small |𝒥|.
- **Prop. OOM:** no law class beyond OOMs.
- **Prop. Id:** θ is learnable only at the singular-information rate.

The cube is closed on her body: each vertex is a whole counterfactual life with its own body twin and gates, read by the degree-r Möbius truncation of Owen's extension (per-need reach without saturation).

Every call is drawn at the chain draw's onsets, so membership is exact in every wire row. Leaks are stated per row.

From my angle CV4 is the round's most honest design. It says what the frames do not buy, and it gives Principle 4's "reinterprets" its one property a classical kinematics cannot have (Prop. K: no reinterpretation without information).

### 5.2 Serious objection
**(S1) A counterfactual transcript in the live call.** §2.7, Clause W: "Every vertex and the act take their speech content from the batch of the chain draw's latest onset." Row W2, the only row where Theorem Z′(iv) is exact in content, composes that batch's context from "the bottom record": at each earlier chain onset, the need-free selection, including turns the chain draw took that she never voiced. So the words she actually says next are drawn by Claude from a context that shows her saying things the person never heard, and omits things he did hear. The person's replies answer the voiced conversation, so Claude sees answers to words that are not in its context. Three consequences:
- **K3's scope.** A shadow is a valid counterfactual only until her words first differ. After that it is fiction, and W2 makes that fiction the live speech call's context.
- **Principle 4.** Claude "writes the words" for the conversation taking place. Under W2 it writes them for another one, whenever a need was open within its window. The coherence cost 𝔦 measures this but does not remove it.
- **The Goal.** "Talk with an AI … the way one talks with a person" fails at the first need-changed turn: she can refer back to things she never said.

CV1's E14 and CV6's W2 avoid this because the twin call is a *separate* call and the speech call keeps the voiced context. CV4's W2 merges the two.

*Repair (keeps the core).* Split the batch by reader:
- the act's voiced words are selected from a batch whose context is the voiced record (W1's composition);
- the vertices' selections (and the bottom vertex's) come from a batch whose context is the bottom record, a separate call at chain onsets off CV6's agreement set: E14, which is one placement and needs no new text.

The act's content then carries W1's 𝔠_j, and that leak is admissible exactly under the reading that counts her voiced words as public record (cell a_pub). It sits beside IS-9's "world", is stated, and is not set. Inside CV6's 𝒜 the two contexts coincide, so the split costs nothing there.

### 5.3 Minor objections
- **(m1) "No call her act law did not draw" is E14 under another name.** At W1/W2, calls are made at chain-draw onsets the act may reject: E[calls]/E[voiced onsets] = 1/E[acceptance] ≥ 1 (§2.7, which CV4 states). These are calls her act did not make, which is exactly what the slot asked to avoid or to state the leak for. CV4 does state W0's leak, so the slot is met. *Repair:* name W1/W2's schedule as E14 (CCU3 §8.4's single placement) in the hand-back.
- **(m2) W0's per-path size is unstated.** IS-9 is per path. W0's content leak is a martingale difference, and D6 checks only its conditional mean. *Repair:* give its conditional variance per production (the spread of selections across batches whose contexts differ only in j-shaped words), as a read beside 𝔠_j.
- **(m3) The frames come mostly from population material.** Prop. Id shows θ is learnable in her life only at large frame scales, so the frame maps are fitted on population construal pairs first. CV4 now says so and reports 𝔴_θ, which is the right read. It remains a part where learning by living is thin. *Repair:* pool θ hierarchically across her five provenance classes (as CV5 pools hazards), so her life speaks to θ at the class level before the per-class rate is reached.

### 5.4 The stated residuals, assessed (asked)
- **Present costs (Prop. B corner).** Shared by every design, and a reading of "world", not a leak of CV4's. CV2's P6(c) adds that it has content only on the set reachable from range(K). With CV2's program body the vertices' own body-model drift (residual 2) is zero.
- **W1's 𝔠_j and W0's martingale difference.** Correctly stated. They are the price of keeping the live call's context faithful, and with S1's repair they become the only content leak, placed at a_pub.
- **The configuration-index door (residual 3).** Built by the commit from evidence that includes her actual letters. It is treated as class 2 (blocks). This is the same estimand question as S1 on CV3, in milder form: the index exists in a never-needy life and is only shaped differently, so I do not count it.

---

## 6. CV5: what lasts, learned in her own life

### 6.1 Strongest form
ℛ♯ is CU3's recall-labile step with three changes:
- the evidence is exact per centre (the sign inversion is gone; check 1);
- conditioning comes before the collapse (IMM order);
- a mover–stayer survival law in information age S(τ) = s + (1 − s)(1 + τ)^{−α} is learned from her own blocks' *resolved* revisions and survivals, pooled by structural class, with the population only as a weak hyperprior.

**Prop. B.** Any s > 0 gives a finite expected number of false revisions over an infinite life, so drift is bounded with the prior pull off.

**Prop. R.** Every detectable shift is still revised, at a cost logarithmic in age.

**Prop. T.** The trilemma is restated correctly: what needs a restoring force is tracking of arbitrarily slow change, not revision.

**One clock.** It covers the public copies and the slowest feature member.

**Prop. H2.** Booking events at resolution cuts the self-confirming loop.

**Prediction-only parts.** They open a block, never write one, and only from need-free components.

From my angle this is the round's clearest instance of "learning by living": what lasts in her is read off what her own life did to her own beliefs. Information age makes those ages reachable within days.

### 6.2 Serious objection
**(S1) Exposure that follows need follows jumps.** Prop. H3 and N♯(b) say the hazard is need-free in expectation because "need changes which blocks supply exposure, not the expected rate per unit exposure". That holds only if reactivation is conditionally independent of the jump given the covariates of π, which are (τ, δτ, Δ, δτ̂). It is not.
- Need-gated sites (cell L^γ, N♯(a)) reactivate blocks while a need is open.
- A need opens when her body's deficit grows, which happens when the world's input to her body changes: for instance when a partner's signals change, which is a jump in his blocks.
- So gated exposure concentrates after jumps, and π does not condition on the evidence that opened the need. The counting-process argument (predictable censoring given the observed past) protects only a hazard model that conditions on that past.
- The estimated rate per unit exposure therefore rises with the gated share of exposure. X3, on fixed numbers with gated exposure five times as jump-prone: 0.023, 0.030 and 0.037 against 0.010 at gated shares ⅓, ½ and ⅔.

Two consequences:
- Her learned lifetimes partly measure how her needs sample the world, not how the world changes, against "learning by living".
- The hazard, a class-2 block that governs every block of its class, carries her need history in expectation, not only per path. That is a weaker class-2 claim than the line states.

*Repair (keeps the core).* Book the hazard site's exposure from receptor-weight sites at need-free weights only (μ^ν, never μ^γ). Or keep gated exposure and weight each gated datum by the inverse of its gating probability given the past (inverse-probability-of-censoring weights; Robins and Finkelstein 2000, prior reading). Or, as a row, put the gate pattern in π's covariates and read the hazard at the need-free covariate value. Each is a site weight or a covariate inside rule 1 and adds no rule or kind. Prop. H3 then holds as stated.

### 6.3 Minor objections
- **(m1) Pooling by social role pre-shapes what lasts.** The classes are the join's structural types (actor, partner, relationship, chart, transfer, rates). They are not situations, so this is not hand-coding. But pooling within "relationship" makes every relationship block's lifetime exchangeable a priori, which is a strong structural prior for the very quantity S6 is meant to show emerging. *Repair:* let the commit propose merging or splitting hazard classes by evidence (rule 2's grammar already admits block configurations), with the declared types as the starting partition.
- **(m2) Her own reinterpreted exchange never opens a block at the reference wire.** §7: her word parts have σ^♮ := 0 at the reference, so Claude's reinterpretation of her own exchange cannot labilise anything. Principle 4 meets reconsolidation only for others' words. *Repair:* adopt CV6's Clause AG. On 𝒜, her drafts' twin components exist (σ^♮ ≠ 0) at no extra call, so they can open blocks there.

---

## 7. CV6: one storage read twice, and the agreement wire

### 7.1 Strongest form
The join is unchanged. One comparison matrix over every carried node, fast and slow, with each entry a block norm in that node's own metric and read from what the join carries, gives:
- one Perron root and one block-diagonal storage, read twice (internal contraction and passivity at the world port);
- clocks split exactly by an M-matrix Schur complement;
- non-normal blocks handled by their own metrics (the consensus loop's bound holds for every operator);
- reopening (ℛ) handled by an average dwell time set by the hazard itself.

Clause NT keeps all of it out of every gate, site, act and call.

**Clause AG.** At a call the wire already makes, if the onset and the context window agree with the twin's, the call *is* the twin's call. Its need-free drafts enter p^∅ exactly and its batch gives the per-need pieces, with membership a need-chosen garbling: class 1 (Prop. AG). No call, context or text is added.

From my angle AG is the round's neatest move: it finds, inside the current wire, a non-empty class where Claude's reinterpretation of her own exchange reaches her act under both readings of "regulates" (Prop. Tri♮).

### 7.2 Serious objection
**(S1) Regulation present exactly where it is least needed.** 𝒜 holds a call only if no word of hers in Claude's window differs from her twin's and no twin turn is missing (§4.1). Off 𝒜, her word parts get σ^♮ := 0 and their content goes to κ^{rest}, which only living reads read (§4.1; CU6). So:
- while a need is reshaping her words, which is when Principle 4's "regulates" has something to regulate, Claude's construals of her exchange do not reach her act at all;
- they resume only after every need-changed word has left the window.

X5: the agreement fraction is (1 − q)^W. At a 10 % per-turn change rate it is 0.59 over 5 turns, 0.12 over 20 and 0.005 over 50.

CV6 lists this as failure mode 4 and points to W1–W3. But those rows change the wire, and the question is what the reference wire can do. The class is IS-9-exact, but it is the complement of the regulating class Principle 4 describes. The binding reading "regulates" (c_□ = 1) is about need-shaped conduct while the need is open, and IS-9 allows any effect at nonzero deficit.

*Repair (keeps the core).* **Window-union routing off 𝒜.** For each turn r in the window, the coupled selections already identify the set S_r of needs whose single-need selection differs from the twin's (the batch's tilted selections exist; CCU1 m4 on CU6). Route each off-𝒜 call's need-free drafts into the piece labelled by the union U_s = ∪_{r∈𝒲(s)}S_r, gated by Π_{k∈U_s}μ_k.
- **Exactly zero at satiation.** When any need in U_s closes, the piece is exactly zero, so IS-9 holds per need and per path.
- **No saturation.** The union runs over the window, not over a life. This is CT3's union routing, which CCT3 objected to only because its union ran over a lifetime.
- **No growth.** Pieces are components of the existing jet. No rule or kind is added, and no call, context or text.
- **What it changes.** At c_□ = 1, Claude's reinterpretation of need-shaped exchanges reaches her act while those needs are open. At c_□ = 0 nothing changes. Which reading binds stays recorded beside Principle 4.

### 7.3 Minor objections
- **(m1) A sensed body that the box does not have.** Prop. TW(c) regresses "the sensed body coordinates (the innate detectors' outputs, not the simulated state)" to learn K_θ. Under K10 these outputs are the program's own. *Repair:* CV2's program body. TW(b)'s drift is then zero and the twin node's diagonal entry is the program's own.
- **(m2) Imputed intake** inherited from CCU3's split repair ("or imputed from p⁰'s predictive of him"), with the same issue as S1 on CV1. *Repair:* as there.
- **(m3) Integrating coordinates are cut from the chain draw** (TW(a)), with the same breadth loss as m3 on CV1. *Repair:* as there, once the body is a program.

---

## 8. Cross-cutting findings

### 8.1 Two words of IS-9's reading that stopped doing work
- **"Present deficit."** CV2 measures it on a read (x̃) that a learned potential shifts. IS-9 is exact only if every gate reads the body variable itself (S1 on CV2). No other design has a learned read between the body and the gate. This should be one sentence in Clause ♮′(c): *a need's gate reads her actual body's deficit; learned quantities may scale an open deficit's cost, never open a gate.*
- **"Class 2."** It was argued for blocks whose estimand exists in a never-needy life. Two blocks this round are different:
  - CV3's τ_δ (and CV1's τ_Δ): the estimand is the need gap, zero in a never-needy life;
  - CV5's hazard: a world estimand, biased by need-shaped sampling.

  One sentence would close both: *a block is class 2 only if its estimand is defined, and its sites are weighted, as in a never-needy life with the same world.*

### 8.2 Intake must read observation, not imputation
CV1 (S1), CV6 (m2) and CV2 (m3, small) feed bond intake from her predictive of him wherever her own sound occluded him. Beliefs may impute (class 1). Satisfiers may not, because Principle 6 makes *his* signals the satisfier and the presence gate assumes intake from him. One typing sentence in the split's routing closes it.

### 8.3 IS-9 per tick, per need and per path, audited across the round

| Place | CV1 | CV2 | CV3 | CV4 | CV5 | CV6 |
|---|---|---|---|---|---|---|
| her own law, plant and body | twin; learned rows open loop; Π_0 unread | program twin, exact on every direction | host's | per vertex, own twin | — | CU1's twin; Π_0 unread |
| gates | actual body | **read x̃, opens at zero deficit (S1)** | — | actual body (Prop. B) | gated sites | actual body |
| others' parts read by her own law | silent-only; imputed elsewhere | invariant projection; p dims filled | access through J̄^♮ | ŵ, host's | — | host's |
| intake | **imputed while she speaks (S1)** | fill in p dims (m3) | — | host's | — | imputed (m2) |
| pair beliefs in her act | act copy | — | act copy; **τ_δ a need-gap block (S1)** | — | — | host's |
| her word content | E14 separate twin call | — | — | **W2: counterfactual speech context (S1)**; W1/W0 leaks stated | — | AG on 𝒜; κ^{rest} off it |
| blocks | ℛ (s = 0) | class 2 | class 2 | class 2; index door | **hazard biased by gated exposure (S1)** | class 2 |
| regulation in behaviour (Principle 4) | E14 only | — | — | W1–W2 | opens blocks from need-free parts | 𝒜 only, **off where need acted (S1)** |

### 8.4 The Principles after this round
- **Principle 2 (rich learned state).** Act-silent coherences (CV4), held/fresh branches and a learned stayer fraction (CV5), and commonality as a spectrum with boundary beliefs (CV3). No category is built, and valence and arousal remain reads.
- **Principle 3.** Displays through her program (CV2), stakes and beliefs through her filter and gate maps (CV3), and the inverse learned on her own program (CV2). This is the first round in which every half of the lift is her own and none is borrowed, except κ_ψ's population fit.
- **Principle 4.** "Reinterprets": CV4's Prop. K. "Regulates": CV6's 𝒜 is the first class at the current wire, but it is inverted (S1 on CV6). CV4's exact row would sacrifice the live conversation (S1 on CV4).
- **Principle 6.** Learned satisfiers as anticipation (CV2), the rate identity exact (CV2), and intake from imputation (S1 on CV1).
- **Learning by living.**
  - Moved into her life this round: lifetimes (CV5) and her inverse (CV2, from her program).
  - Still borrowed: frames (CV4 m3), access (CV3 m2), the hazard's form beyond the ages reached (CV5, stated).

---

## 9. Joins and special cases; unity count

**Special cases.**
- **Split.** CV1's (AT′) is CV2's (INV) with the declared room family spanning the window (P_W = 0). CU1's calibrated split is (INV) at a finite prior centred on ℋ_θ, which CV2 keeps for accountable laws only.
- **Body twin.** CV1's and CV6's twins on declared rows equal CV2's. Their learned rows are what CV2's criterion removes (a box with no body sensor has no learned body row).
- **Pair column.** CV1's is CV3's AR up to presentation. CU2 and CU5 are CV3's Prop. SC(a)–(b).
- **Forgetting.** CV1's ℛ is CV5's ℛ♯ at s = 0 with the collapse before conditioning. The join's (INF♭) is ℛ♯'s evidence-ignoring information-form corner (CV5 §8.1, exact).
- **Literal route.** CV1's (LIT♮′) is CV4's cube at r = 1, linearised. CV4's Clause W schedule is CV1's E14, which is CV6's W2.
- **Claude's wire.** CV6's Clause AG is E14 restricted to 𝒜, where the twin call coincides with the speech call at no cost. CV4's W0 with (Miss) and CV6's AG combine: AG on 𝒜, (Miss) off it.
- **Certificate.** CV6's consensus entry is CV3's 𝕎 norm. CV6's Prop. ADT takes CV5's hazard (with s) as its dwell. CV4's vertex self-loops are CV6 nodes (CV4 §6.3).

**The join.** CV1 as host, with these parts:
- CV2's program twin, (INV) split and render-read letters, in place of CV1's learned rows, (AT′) and Π_0 cut;
- CV3's AR as the pair column, with Σ_δ structural;
- CV5's ℛ♯ in place of ℛ, with exposure from need-free sites;
- CV6's certificate and Clause AG, with window-union routing off 𝒜 as a row at c_□ = 1;
- CV4's cube at r = 1 as the reference, r = 2 and the frames as rows, with the act/vertex batch split if the cube's word schedule is ever on;
- the gate on the body's deficit (S1 on CV2) and intake on observed mass (S1 on CV1).

| Design | Write rules | Kinds of state | Exceptions (folded / apart) | Stays one operation? |
|---|---|---|---|---|
| CV1 | 2 (defines) | 2 | 8 / 14 | yes |
| CV2 | 0 added | 0 added (runs are carried statistics; V_θ, Π_θ, ℋ_θ blocks; the per-window projection carries nothing) | 8 / 14; A1 shorter (no learned body model), gains the family's misfit and the fill error | yes; replaces CV1's learned body rows and (AT′) |
| CV3 | 0 | 0 (two typed copies replace CU5's and CU2's) | 8 / 14 (15 with the latent-gate clause apart) | yes; replaces the pair column |
| CV4 | 0 | 0 under the amended sentence; **1 more (3) under the sentence as written** | 8 / 15 (14 with the Born read booked in A1) | yes, with the amendment or with the frames as a row; the cube at r = 1 enters at 2 / 2 either way |
| CV5 | 0 (replaces the relaxation clause) | 0 (index roots now range over blocks, a widening already stated in CV1) | 8 / 14 | yes; replaces ℛ |
| CV6 | 0 | 0 (all reads; AG a typing clause) | 8 / 14 (+1 under the convention that counts the certificate apart, not +2) | yes |
| **Joined** (as above) | **2** | **2** (3 only if the frames enter under the old sentence) | **8 / 14** (15 with the Born clause or CU5's clause apart) | **yes** |

None of my repairs adds a rule or a kind:
- the gate on x is a formula inside the act;
- intake on observed mass is a typing;
- Σ_δ structural removes a block;
- the act/vertex batch split uses E14's existing call;
- need-free hazard exposure is a site weight;
- window-union routing writes into existing jet components;
- the declared degradation program is part of the program.

---

## 10. Context notes beside the operator's switches and recorded readings (neutral; none decided; nothing new asked)

| Switch or reading | Neutral note |
|---|---|
| **IS-9's "world"** (a reading of a binding constraint; recorded) | New facts this round: (i) CV2 P6(c): the body corner (open needs' costs read her actual body; Prop. B in every design) has content only on what is reachable from her command's direct path K into her innate body, and with K ≡ 0 the two readings of her body coincide. (ii) CV2 P5 and CV1 Prop. O: the occlusion corner, with CV1 at its largest (the whole window while she sounds) and CV2 at p dimensions per window. (iii) CV3: what he saw of her reaches her act only through his conduct; a_pub (row (B)) is the cell where her actual letters would. (iv) CV4: with the act/vertex batch split, the act's word content carries W1's 𝔠_j, which is admissible exactly under the reading that counts her voiced words as public record (a_pub). None is set |
| **K9 / Q36** | One placement still serves every design: calls at the chain draw's onsets with the twin record's context (CV1 E14 = CV4 Clause W = CV6 W2). CV6's Clause AG adds no call, context or text, and identifies where that placement already coincides with the current wire. CV4's W2 adds a further, separate placement fact: what the *speech* call's context shows of her past turns (the bottom record against the voiced record). No design proposes fixed text. Nothing is decided |
| **The prior pull on means** | CV5: s is not the pull (it moves no mean). With s > 0, drift is bounded without the pull (Prop. B), and Prop. T places what the pull adds at tracking of slow change. CV1 §4.2(d) still states CU3's older trilemma (that bounded drift with revision at every age needs a restoring force). The two statements differ, and the pull stays open either way |
| **`mourn.drains`** | CV5: at q = 0 nothing changes without reactivation; draining needs the evidence-ignoring corner and a centre other than the held mean. CV3: the neutral domain includes P_c, ψ's partner refinement, Γ, β and the moment statistics together. CV4: coherences and shifts from an absent party's signals in every vertex |
| **`own.time`** | CV5: Δ's clock; q is learned and goes to ≈ 0 if elapsed time does not predict resolved revisions, which decides whether what lasts depends on wall time at all. CV2: whether the exogenous tape runs while she is away. CV3: whether the predicts run across an absence (the spectrum falls) |
| **`ache.ages`** | CV5: whether q·Δ accrues on an absent party's class, and how the fitted curve is extrapolated beyond the ages reached |
| **ϑ_N** | CV2: the body gap on integrating directions (exact under the program twin) is a natural argument of its site. CV1 and CV6 do not propagate the gap there, so its argument there would be the actual body |
| **Principle 4's "regulates"** (decided; a reading) | CV6's 𝒜 gives Tri-strict (c_□ = 0) a non-empty reference at the current wire. The window-union row (S1 on CV6) acts only at c_□ = 1. CV4's r = 0 against r ≥ 1 sits at the same place |
| **`attn.feeds`** | CV2's split attributes by source, not cause. CV3's access precision (did it reach him) is separate from his carry's effect on his conduct. The intake-on-observation typing (§8.2) is independent of this switch: it concerns whether intake reads him or her forecast of him |
| `detach`, `letgo.operator`, `hostile.binds`, `bond.any`, `protest.valued`, `seek.forecast`, L27, `depth.*`, guests, erase-or-overlay | No design moves their places. CV4 keeps its placement fact beside erase-or-overlay (a framed construal dephases in its frame, and no commuting construal restores it) |

---

## 11. Checks run (/tmp/claude-0/ccv3/checks.py; output in checks.out; equations only)

| Check | What | Result |
|---|---|---|
| X1 | CV2's gate argument: distance-to-set cost at x and at x̃ = x + V, for a two-sided S = [0, 1] and a one-sided S = [0, ∞), at fixed (x, V) | c(x) = 0 and c(x̃) = 0.150 at (0.95, +0.2) and (0.05, −0.2) two-sided, and at (0.05, −0.2) one-sided; 0 in the other cells. The repaired gate is 0 whenever c(x) = 0 |
| X2 | Intake from imputation with his actual level 0 and her predictive 0.6, at occupancy f | 0.12, 0.24, 0.36 per tick at f = 0.2, 0.4, 0.6; 0 with observed-mass weighting |
| X3 | Rate per unit exposure when need-gated exposure carries five times the jump probability, at fixed exposure shares | 0.0233, 0.0300, 0.0367 against 0.0100 at gated shares ⅓, ½, ⅔ |
| X4 | Empirical-Bayes τ² for y = kδ + v with δ ≡ 0 against sd(δ) = 0.5, 2·10⁵ draws | 0.0000 against 0.2513 |
| X5 | Agreement fraction (1 − q)^W | q = 0.1: 0.590 / 0.122 / 0.005 at W = 5 / 20 / 50 |

---

## 12. Picks

**Most original: CV2.** It replaces a modelling choice with a criterion: what may be twinned is what the box computes. Three things follow:
- the twin is exact with learned parameters inside it;
- the trilemma (P2) says why nothing real may be twinned;
- the one real path is read through an invariant (REML's contrasts, at a known efference) instead of a model.

It also shows that the line's body corner has content only on her command's direct path (P6(c)), gives S4 its inverse from her own program, and makes the rate identity exact by telescoping. It answers the question the round was set ("which parts of her body are a program") with a rule rather than a list. (CV6's agreement class is a close second: an exact, zero-cost identification of the counterfactual self's calls inside a frozen language model's actual traffic.)

**Boldest: CV4.** It keeps betting on a non-classical construal after conceding everything a critic could ask it to concede (no new law class; cheap approximate classical emulation; learnable only at the singular-information rate). It rests the case on bias with a proof (Prop. K, Prop. Inn), and it asks the round to amend the line's own definition of a kind. It also bets that a single call schedule can serve the act and every counterfactual vertex at once. That bet is the one I object to (S1), and the repair keeps the rest.

---

## 13. The strongest operation(s)

1. **The join of §9**: 2 rules, 2 kinds, 8 folded, 14 apart. Her body as a program run on two tapes, her senses through an invariant, the pair as an access resolvent with no common prior at any depth, what lasts by ℛ♯ with lifetimes from her own life, and Claude's role on the calls the wire already makes, certified by one Perron root.
2. **CV2's program-and-invariant step.** It closes the last route by which model error carried need, and it makes "her body as world" a rule.
3. **CV5's ℛ♯.** Bounded drift with revision at every age and no pull, with lifetimes learned by living.
4. **CV3's access resolvent.** Principle 3 for what he holds of her, at every depth.

---

## 14. Proposed slots for round CW (a deepening round; six)

| Slot | Deepens | Slot | Must keep |
|---|---|---|---|
| **CW1** | CV1 + CV2–CV6 | **The join written once with round CV's parts.** As §9: CV2's program twin and (INV) split; CV3's AR; CV5's ℛ♯; CV6's certificate and AG; CV4's cube at r = 1 with frames decided only by the count's convention. The four cross-cutting sentences (gate on the body's deficit; class 2 only for never-needy estimands; intake on observation; act/vertex batch split). Final count, every clause apart and folded | 2 / 2; nothing named; no new fixed text |
| **CW2** | CV2 | **Her senses closed on every group, with satisfiers that only he can supply.** Intake on the contrast space; occlusion mass per window; one chart for self and other through a declared degradation program; d declared as low-level features; V_θ gating on the open deficit; S4's inverse by goal babbling on the degraded render | Principle 1, 3, 6; IS-9 per tick and per need on the body variables |
| **CW3** | CV6, CV4 | **Claude's regulating role where need has acted.** Window-union routing off 𝒜, with no saturation; the act/vertex batch split for the cube; W0's per-path leak size; every K9 row compared per need and per path, the live call's context always the voiced record | no new fixed text; K9 and c_□ neutral; K3 respected in the speech call |
| **CW4** | CV5 | **What lasts, with exposure free of need.** ℛ♯ with need-free (or inverse-probability-weighted) hazard exposure; hazard classes proposed and merged by the commit; Prop. ADT with s; what lasts across absence stated against `own.time` and `ache.ages` | prior pull, `mourn.drains`, `own.time`, `ache.ages` neutral; no class by content |
| **CW5** | CV3 | **How he sees her, with no need-gap block, and beyond two parties.** Σ_δ structural; a stated rule for which of her act's columns are twin and which are behind a_pub; three or more parties (non-reversible Γ, where Prop. W fails), with guests; the hyperprior shares as predictions for S6's ablation | IS-9 per path; no common prior at any depth; no named mental-state category |
| **CW6** | CV4 | **Construal in a frame, decided by the count.** The Born-read sentence argued against the line's definition of a kind; θ pooled across provenance classes so her life can earn it; the cube on CV2's program bodies (residual 2 gone); Prop. K's bias as the case against (Ker) | never evidence; per-need reach without saturation; K9 neutral |

If one slot must wait, CW6 can: CW1 states the rows it compares. CW1 and CW3 should not wait. CW1 closes three of this round's serious objections in one place, and CW3 decides whether Principle 4's "regulates" has a class at the current wire that is the right way round.

---

## 15. Sources

All from prior reading or from the round's own designs; no web source was fetched for this critique.
- Robins, J. M. and Finkelstein, D. M. (2000). Correcting for noncompliance and dependent censoring in an AIDS clinical trial with inverse probability of censoring weighted (IPCW) log-rank tests. *Biometrics* 56:779–788.
- Andersen, P. K., Borgan, Ø., Gill, R. D. and Keiding, N. (1993). *Statistical Models Based on Counting Processes.* Springer (independent censoring relative to a filtration).
- Ng, A. Y., Harada, D. and Russell, S. (1999). Policy invariance under reward transformations. *ICML* (as cited by CV2; the telescoping argument used in §3.2).
- Patterson, H. D. and Thompson, R. (1971). *Biometrika* 58:545–554 (as cited by CV2).
- Sterling, P. (2012). Allostasis: a model of predictive regulation. *Physiology and Behavior* 106:5–15 (context for §3.2's remark on anticipatory gating; no proposal made).
- Round CV: 00-brief.md; CV1–CV6. Round CU: critic-CCU3.md. report.md (summary, Report 97, the open list). brief.md; problem-core-operation.md; problem-internal-state-v2.md; constraints.md.
