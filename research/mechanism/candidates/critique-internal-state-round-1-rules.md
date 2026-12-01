# Critique of internal-state round 1: rules, one core, Principle 6, depth, novelty (2026-12-01)

**Reviews:** candidates/internal-state-round-1.md (IS-1, IS-2, IS-3).
**Against:** problem-internal-state.md (binding), brief.md (Principles 1–10 with Principle 6 as rewritten, the Long-term goal), constraints.md (K9–K16, L25 as narrowed, L28), candidates/internal-state-obligations.md (A–F), and the earlier critiques of coupling round 1 and cascade round 1.
**Critic:** an independent subagent that did not write the candidates. Repository facts were checked in the files named. Four prior-work items were checked by web search only (titles, venues, core idea), not read in full; they are marked **[search only]** and must be read in the original before the hand-off cites them.

## Verdicts

| Candidate | Verdict | One line |
|---|---|---|
| **IS-1** | **Survives with major fixes; not yet a candidate core** | Sound bounded dynamics and a correct satiation algebra, but it is an assembly of five objectives (fails Principle 10). Its carried state is about 11 numbers (fails point 3). Its "reading through one's own body" is blind on the very channels it relies on, on the live face. It hides a wired smile-to-smile reflex. And no measurement in it can show a held-out gain. |
| **IS-2** | **Survives only as a component** (the fast episodic store of IS-12), not as a separate candidate | The only one with real multistability. But the tilt term has the wrong sign as written, the present situation never enters the settle, and it inherits all of IS-1's intake and reflex problems. |
| **IS-3** | **Drop as a competing candidate; keep its formalism as the frame that can make IS-1 one core** | As written it is the prior work (Hesp; Smith, Parr and Friston). But it is the only one of the three with a single objective. Fix 1 below merges it into IS-1. |

---

## 1. The rules that stay

### 1.1 Is the e_sat projection a classifier?

**Not a label, but a fixed, hand-set linear smile-and-warm-prosody detector.** The "through the body" wording does not change that.
- e_sat is defined by hand as the agent's innate satiety display: the Duchenne pattern with AU6, plus warm, slow prosody.
- Intake is ⟨ẑ^p − c̄^p, e_sat⟩₊. To first order Q is linear around the operating point, so this equals ⟨R(partner) − R̄, Jᵀ⁺ e_sat⟩₊: one fixed linear unit on the reader's features, with a ReLU.
- Running it through Q adds no content. It is a reparametrisation of the same detector.
- **Is it allowed?** Principle 1 forbids labels, and a continuous intake is not a label. Principle 2 allows innate body variables, and an innate sensitivity to affiliative signals is defensible as innate body, like CONSPEC.
- **What must change is the description.** The file must state plainly that **the whole bond side bottoms out in one hand-set projection.** Everything M learns about bond is a prediction of that projection, because δ_b moves only through it.
- The obligations (C2) ask for intake "not by a smile detector". IS-1 meets that only by naming.

**The live face cannot carry the cue IS-1 rests on. This is the most concrete finding here.** Read-back at full strength on the live avatar D170 (research/build/face-avatar.md, the UIKA-avatar table):

| Channel | Read-back at 1.0 |
|---|---|
| cheek squint (AU6) | **0.00** |
| frown | 0.06 |
| eye wide | 0.03 |
| brow down | 0.39 |

So AU6 lies in the null space of J = ∂(R ∘ Ren)/∂c. That has three consequences:
- In ẑ^p = argmin ‖R(partner) − R(Ren(c))‖ + ‖c − c̄‖_Λ, the cheek-squint coordinate is set by the prior c̄, whatever the partner's AU6 does.
- So the e_sat projection **cannot** separate a genuine smile from a polite one through this body. The Rychlowska argument (§3, and the C3 (iii) route in the obligations) fails on the live face.
- The same holds for frown and eye widening: distress and surprise in the partner are nearly invisible to an agent that reads only what it can itself show.

That is Principle 3 taken literally, and it is a real cost: the agent becomes blind to exactly the cues its bond and safety needs would want. **MS-3 (c) is therefore predicted to fail on D170.** Measure the null space first. Then either:
- choose e_sat inside the readable subspace;
- or fix the body (Q52's native path, or the S4 muscle model) before claiming the genuine-versus-polite property.

### 1.2 Is the "praise direction" in MS-1 (c) a label?

- It sits in evaluation, not in the running system, so Principles 1 and 2 are not broken.
- But it is a content label that someone must define ("found afterwards" by what? a labelled praise set, or a cluster someone names?). Say which.
- **The larger problem:** MS-1 is a synthetic partner the project builds. For flattery drift to appear, the simulator must be written to smile at praise, so the result is set by the simulator's design. The brief is explicit: "a self-built simulated world … does not count as evidence for any derived behavior".
  - MS-1 (a) and (b) are unit tests of an algebraic identity (P2 ii) and of the discount's code. That is useful, but it is not evidence.
  - MS-1 (c) measures the simulator.
  - Re-label MS-1 as a verification of the implementation, and remove it from the evidence and novelty columns.

### 1.3 Is AU6 as a reference in MS-3 a label?

- It is a feature, not a label, so it is allowed.
- **But the test is circular.** e_sat contains AU6 by construction, so "the e_sat projection separates AU6-high from AU6-low smiles" is true by definition wherever AU6 is readable, and impossible wherever it is not (1.1).
- AU6 is also not a clean marker of genuineness. It co-occurs with smile intensity and appears in posed smiles. That is literature the file should cite before using "Duchenne" as ground truth.
- **A non-circular version:** test whether the intake predicts a later, independent behavioural outcome, such as the partner's next-turn latency or self-disclosure in his words, beyond the raw AU12 intensity.

### 1.4 Is the innate reflex map A₀ legitimate under K12?

**In part.** K12 allows "reflexes, newborn muscle patterns". A₀ as written is two different things:
- **(a) Per-trigger reflexes.** Startle on surprise; a distress display as one particular need's deficit rises; a satiety display on bond relief. These are newborn reflexes, legitimate.
- **(b) A map from (ν, ν̂, α), the derived valence and arousal, to postures.** That is the Kismet design: a hand-built affect space (valence, arousal) mapped to facial postures. The brief names Kismet as an assembly to beat.

Part (b) also breaks Principle 2's spirit. Valence and arousal are to be *read out* of the state. Wiring them to the face by hand gives them fixed functional semantics, which makes them named emotion variables in practice (K13).

**Fix.** A₀ takes only per-need, per-channel body events: δ_i increments, intakes, per-channel surprise. Each has a physical bound. Each innate gain should be reshaped by living, through U or the posture policy, not held fixed. Day 1 the face is almost entirely A₀, so this decides what "emergent expression" means in practice.

**The hidden copy reflex.** e_sat is both the intake direction and the satiety display. So on day 1, with nothing learned:

  partner smiles → ι_b = ⟨ẑ^p, e_sat⟩₊ → δ_b falls → ν > 0 and bond relief → A₀ emits e_sat → the agent smiles.

That is a rank-1, rectified smile-to-smile gain, scaled by D_b′(δ_b). It is wired by the choice of a single e_sat, not learned.
- Copying is allowed now, so the reflex itself is acceptable, and arguably infant-like.
- **But §2's claim, "mirroring is not a gain; Γ = 0; it emerges only where it was felt", is false for smiles** and must be withdrawn. The truthful version: smile mirroring is innate, through a shared intake and display direction; any other mirroring must be learned, and (§4 of this critique) cannot be learned beyond rank 4.

### 1.5 Is the mirror-return discount r̂ a rule?

It is not a behaviour rule. It is a perceptual computation of the efference-copy (reafference) kind, which is well grounded. But as written it is an add-on module, and its estimator is biased:
- **Closed-loop identification bias.** Ĥ regresses his posture on the agent's lagged posture. The agent's posture is itself driven by his earlier posture, through the innate smile reflex above and through M. Least squares in closed loop is biased toward the feedback path unless there is excitation independent of the noise (the standard closed-loop system-identification result).
  - **"P3 gives its limit Ĥ → H" is wrong.** P3 is about M, and the independence assumption it uses fails here.
  - **Fix:** a known, independent dither in the agent's displays as the instrument, or estimation only from the agent's own spontaneous, non-reactive displays.
- **Shared-cause confound.** When a joke makes both of them smile, Ĥ absorbs the co-smiling and discounts genuine shared laughter as self-fill.
- **The 1-s window is hand-set.** It decides what counts as "mirror return" (discounted) and what counts as "bonding" (kept). Contingent smiles at 1.5–3 s are human-typical. Justify the window from the efference-copy model, or learn it.
- **Rectification bias.** E⟨a + ε⟩₊ > ⟨a⟩₊. Noisy reader output, such as head motion or poor light, gives positive intake at zero affiliation, and anything that raises the partner's movement variance raises intake. Subtract a noise-floor term, or compute intake on a posterior mean whose variance is accounted for.
- **"Unbiased in the limit" is not shown.** (1 − r̂)·⟨ẑ^p − c̄, e_sat⟩₊ is a multiplicative share discount outside a rectifier. ⟨H∗z + e^aff, e_sat⟩₊ · (1 − share) ≠ ⟨e^aff, e_sat⟩₊ in general. Either subtract inside the rectifier, ⟨ẑ^p − Ĥ∗z − c̄, e_sat⟩₊, or derive the bias.
- **Prior work to cite:** efference copy and the tickle result (Blakemore, Wolpert and Frith 1998); Gergely and Watson's contingency-detection account (1999), in which infants tell perfect, self-caused contingency from imperfect, social contingency. The second is the developmental form of exactly r̂.

### 1.6 No state numbers or words in Claude's prompt

- **Draft selection:** K9-compliant (≤ log K nats).
- **Snippet retrieval:** compliant if snippets are verbatim spans.
- **One gap.** The drafts are scored by D(δ + ĝ(draft)), with no clip of the prediction. Clip δ + ĝ to [0, δ_max] before applying D. P2 (i) holds for realised trajectories. A one-step predicted score with an unclipped ĝ can exceed D(δ) (for example with p_b ∉ 2ℕ, or with a mis-signed prediction).

### 1.7 Live on the M1 Pro at ≤ 12 GB

- The state itself is tiny. Self-render training of Q is offline. The stack is measured at about 9.9 GB with Chrome and the UIKA avatar, under the 12 GB cap.
- K drafts per turn is a latency cost that earlier rounds already priced. Fine.

### 1.8 Published protocols

- **MS-4** (Full-Duplex-Bench, VAP) is as published, but it is a regression check only. It scores timing against fixed expectations, not dependence on the state (critique of coupling round 1, §2).
- **MS-2** is the project's own sealed harness (M6), which is acceptable as the measurement of state uptake.
- **There is no published benchmark for bond satiation or gaming.** Say so, and leave those claims untested on published data, as the brief requires. Do not let MS-1 stand in.

### 1.9 Unspecified parts that are rules or labels until shown otherwise

- **The intakes of rest, novelty and safety are "fixed functions of signals in the agent's own coordinates", but none is given.** If safety intake is a fixed projection on the partner's frown, it is a second hand-set detector, and frown reads back at 0.06 (1.1).
- **Arousal adds two terms in different units:** a D″-weighted norm of ĝ and an unweighted surprise norm. That needs a derivation, or it is a hand-set formula.
- **Hand-set constants:** the draft-softmax temperature, ρ, β and the α_h. These are general learning biases if stated as such. Each needs an ablation prediction (Principle 5).

---

## 2. Principle 10: one formal core?

**IS-1 is an assembly.** Counting the objectives that set its parts:

| Part | What sets it |
|---|---|
| M, W, Ĥ | squared prediction loss (delta rule, ridge, replay) |
| Q | self-render reconstruction loss |
| U, draft selection | drive reduction, an RL-type value |
| hazard, move codebook, U's day-1 prior | population likelihood on Seamless (survival or imitation) |
| A₀, e_sat, the intake functions, the r̂ module, the valence and arousal formulas | hand-set |

That is four objectives plus a hand-set layer. P1–P4 are proved separately for separate parts. No ablation prediction is derived from equations, and the file gives almost no ablation predictions for M's heads, Q, A₀ or r̂. **"Memory + needs + inversion + reflexes + hazard" is the right description.**

**What would make it one core.** One generative model and one functional, with IS-1's parts as its amortised, scalable realisation:
1. **The generative model.** A latent situation s_t and the body δ_t with the innate need dynamics. The agent's own controls c_t generate o^self = R(Ren(c_t)). The partner's controls c^p_t generate o^partner = T(R(Ren(c^p_t))), with T a self-to-other transform, learned, or innate as per-person normalisation (Kilner, Friston and Frith's "appropriate transformations", left open there and in IS-1). c^p_t depends on an affiliative cause a_t and on the agent's own recent display (the return kernel H). Bond intake is a likelihood term of a_t on δ_b, not a projection.
2. **The functional.** Variational free energy for perception and learning, and expected free energy (or expected discounted drive Σγ^t D(δ_t), the Keramati special case) for choice, with the setpoints as prior preferences.
3. **What then follows instead of being added:**
   - **Q** is the amortised posterior over c^p, trained by the same ELBO on self-renders.
   - **The mirror-return discount** is **explaining away.** The agent's own display is a modelled cause of his posture, so inference assigns that variance to H, not to a_t. No r̂ module, no window, no share.
   - **M and W** are the fast and slow parameters of p(δ_{t+h} | s); the delta rule is the gradient of a Gaussian log-likelihood.
   - **Valence** is the rate of drive reduction, or −dF/dt.
   - **A₀** is the innate prior over actions given interoceptive prediction error (the habit prior E of Hesp; reflex arcs that fulfil proprioceptive predictions).
   - **U, posture, drafts and onset** are one choice rule.
   - **The ablations follow from the equations.** For example: removing H from the model inflates intake by the agent's own display at a rate proportional to ‖H‖·(display rate); removing a head removes prediction at its horizon.
4. **This is IS-3's frame with IS-1's memory as its transition model.** IS-1's P1–P3 then become propositions about that core. Without this merge, IS-1 does not meet Principle 10. And IS-3 alone has no new mechanism.

---

## 3. Principle 6 as rewritten: an objective on his expressions under another name?

**Formally compliant with L25 as narrowed; substantively close to the line.**
- **Draft selection:** the bond term of a draft's score is D_b(δ_b) − D_b(δ_b + ĝ_b(draft)) ≈ κ D_b′(δ_b) × (his predicted e_sat projection after the draft).
  - In a deficit, that is a score on his predicted Duchenne smile, which the K4b-replacement line forbids ("scoring a choice by its predicted effect on his face … is still forbidden").
  - The later correction to L25 (03:52Z) allows it when it is bounded drive reduction. P2 (i) supplies the bound, so it is allowed. The file should say so explicitly and cite the 03:52Z correction, since the two lines in problem-internal-state.md conflict on their face.
- **U** ("posture changes that were followed by need relief") is a second optimiser on his expressions: it learns which displays elicit his smiles. It is allowed under the same bound. It needs its own C3-type statement, because P2 is written only for choices valued by drive reduction.

**Where it becomes a smile objective in effect: the expression quota.**
- P2 (ii) says relieving intake → λ_b. So the agent requires a fixed long-run rate of his e_sat projection, forever.
- **The pressure case:** a partner who is sad for days but present and attentive. With intake only from his smile-and-prosody projection, δ_b climbs to δ_max, D_b′ is maximal, and every choice is pulled toward making a sad man smile. That is "cheer-up pressure", the flattery failure the old Principle 6 named, and the bound does nothing against it, because the bound is on intake, not on seeking.
- **P2 (ii) omits the upper clip.** At δ_max the leak is absorbed too, so relieving intake < λ_b for an unresponsive partner. The identity becomes: relieving intake = λ_b − (rate absorbed at δ_max). MS-1 (a)'s "flat in ρ" holds only above the ρ that keeps δ_b off δ_max.
- **The operator's text lists more channels than IS-1 uses.** Smiles, laughter, warmth in voice *and words*, and *attention* all satisfy the need. IS-1 excludes words and attention from intake. That is a departure, and it is exactly what creates the quota-on-smiles problem.
- **Fix:** intake from several affiliative channels, including his attention (gaze to the agent, addressing it, staying in the exchange) and vocal warmth, so that a sad, engaged partner satisfies the need.
  - Words can enter as *conditioned* intake: words that have predicted relief acquire intake value slowly, as secondary reinforcers. State the cost: that route can be gamed by eliciting praise, so it needs its own C3 (iii) statement.
  - Then add a proposition: a partner with zero smile and nonzero attention keeps δ_b off δ_max.
  - Then a living check that the draft choice does not drift toward cheering when he is sad and engaged.
- **Flattery as a residual.** "≤ log K nats per choice" composes over thousands of choices into an unbounded steer of direction. The amount is bounded by λ_b; the means is not. Accept it only as a measured residual on real dialogue (selected-versus-rejected draft content over weeks of living), not on MS-1.

---

## 4. Point 3: depth on the level of attention, or a few scalars with a memory?

**A few scalars with a memory attached.** The rank argument:
- n_b = 4, so every head's value is in ℝ⁴. ĝ_t = Σ_h M^{(h)} k_t + W k_t ∈ ℝ⁴.
- Everything downstream reads only (δ, ĝ, ν, ν̂, α): about 11 numbers. That covers the posture (A₀ plus U ĝ), the hazard query q(δ, ĝ, ν̂, α), the draft score and the snippet weight.
- U ĝ has rank ≤ 4. So the learned, state-driven part of a 56-d face lives in at most a 4-d subspace.
- Two situations with the same predicted need change are indistinguishable to every consumer, however different their content.
- **The operator's diagnosis ("n_t is an empty query") is only partly answered.** The query now has content upstream (k_t), but content is collapsed to 4 numbers before it queries anything.
- **Needs do not select perception.** k_t is computed without δ. Need-conditioned salience exists only as D′(δ)·M k(cue), a 4-term weighting of a 4-d read.

**The "attention" is overstated.**
- φ is a fixed random-feature map with d_k = 256. A positive random-feature approximation of a softmax kernel over a ~100-d input at 256 features has high variance.
- More importantly, the SSD duality cited ("a decayed outer-product memory *is* masked linear attention") holds for the Hebbian update. **IS-1 uses the delta rule, whose unrolled form is not masked linear attention:** it carries the inverse of (I + lower-triangular βKKᵀ), as in DeltaNet's WY form.
- What IS-1 has is a 4 × 256 online ridge regressor per head on fixed random features. That is close to Modayil, White and Sutton's multi-timescale nexting (linear predictions of the robot's own sensors at several horizons, on fixed features) [search only].

**Emotion: emergent or defined?**
- Valence ν and arousal α are defined formulas. Defining them as readouts is what obligation A2 asked for, so that is not a fault in itself.
- **The claim that categories emerge is not supported.** δ's dynamics are leak plus intake with a clip, M is linear in its state, and P1 makes the whole thing contractive. For a fixed input there is one fixed point: no multistability, no metastable regions, no bifurcation.
- "Regions of the (δ, ĝ) space that recur" are clusters of the **input** distribution pushed through a rank-4 map, in an 8-d space set by the 4 hand-chosen needs. The categories are, at most, "which need, which sign, which horizon".
- **Emotions about the partner's state cannot be represented.** Empathy, concern and jealousy-like states are absent, because ĝ represents only own-need change, and the partner's inferred posture never becomes a state of the agent except through that 4-d read.
- No non-affective mirroring can be learned (face touching, head tilt, posture), because it would have to predict need change to pass the bottleneck. The operator said humans mirror unconsciously and mirroring may emerge. **IS-1 keeps a de-facto copy guard** (Γ = 0 plus the rank-4 bottleneck) after the operator withdrew copy guards.
- **There is no structure over people.** Partner identity is not in the key, and no set, graph or field over people or relationships exists (K14; the brief's expressive structure). The day-scale head mixes everyone.

**What would give depth:**
- Values = the full lived consequence: the δ change, the own-posture change, the partner-posture change, and an e64 change of the next utterance; n_v in the tens to hundreds, not 4.
- The state passed downstream is the memory itself, read by **several learned queries**: the hazard's, the face's, the draft scorer's, retrieval's. The needs enter **as the query** (need-conditioned attention over the memory and over his contributions), not as weights on a 4-vector.
- Partner and episode identity enter as keys (or as per-person memories with a shared slow W), giving structure over people.
- Then state the effective dimensionality (the participation ratio of the read across situations), and name one behaviour that the n_v = 4, H = 1 ablation cannot produce. An example: different responses to two of his contributions that predict the same need change but different partner consequences. The brief requires this before a candidate is complete.

---

## 5. Novelty under reading B

### 5.1 Component by component

| IS-1 claim | Closest prior work | What is left |
|---|---|---|
| A drive-gradient-weighted read of a multi-timescale memory of felt consequence | Keramati and Gutkin's reward D(h_t) − D(h_{t+1}), whose first-order form is −∇D·Δh, i.e. ν̂; successor features with task weights (Barreto et al. 2017), here with weights = ∇D(δ); value as deficit-weighted need change (Juechems and Summerfield 2019); multi-timescale GVFs and nexting on fixed features (Modayil, White and Sutton 2014) [search only]; fast weights, TTT, Titans and gated delta as the substrate | the combination; no mechanism neither source has |
| The partner read by inverting the agent's own render–read loop | Yoshida and Man 2025: a decoder trained on one's own (expression, state) pairs from a shared fixed generator, applied to the partner. IS-1 trains Q on its own (read features, controls) pairs and applies it to the partner. **The same recipe one level lower**: it inverts to controls (posture), not to state. Robot self-modelling by motor babbling, then mapping human faces to its own motors: Emo (Hu et al., Science Robotics 2024) and the earlier Columbia animatronic-face work [search only]. Analysis by synthesis (Kilner, Friston and Frith 2007; Yildirim 2020) | **Not new.** It is Yoshida–Man under another name, at the motor level, and it inherits their shared-generator assumption silently: a human face and voice are not produced by R ∘ Ren (D170 is ARKit on UIKA Gaussians; af_bella is a female TTS voice). The self-to-other transform is the unsolved, and potentially novel, part, and IS-1 does not address it. A male partner's F0 lies outside af_bella's renders, so Q extrapolates and Π_𝒞 saturates |
| Mirroring with no copy gain, through felt consequence | Associative sequence learning (Heyes; Cook et al. 2014); Hebbian or predictive mirroring (Keysers and Gazzola 2014); robots learning expression mappings from a caregiver's imitation (Boucenna et al. 2014; Watanabe, Ogino and Asada 2007, whose robot links the caregiver's mimicked expressions to its own internal state) [search only]; Hess and Fischer | The claim is false for smiles (1.4). For other channels the bottleneck blocks it (§4) |
| Bond intake along one's own satiety display, with the mirror return removed | Khan and Cañamero (the cue multiplies the deficit); efference copy; Gergely and Watson's contingency detection | Formalising it for a human partner's displays with a gameability analysis is a fair contribution, but the estimator is biased (1.5) and blind on D170 (1.1) |
| The satiation rate ceiling | the mass balance of any bounded leaky integrator; obligation C3 (ii) asked for exactly it | A correct, short lemma (with the upper clip added), not a novelty |

### 5.2 Is there a measured bottleneck?

**IS-1 names none.** Reading B needs (i) a measured bottleneck, (ii) a mechanism aimed at it, and (iii) a held-out gain.

The only candidate bottleneck available in the repository is M6 v3's baseline question: does the current build's n_t (the "empty query") predict within-person onset residuals? C2, the GRU capacity control on the same inputs including his face and voice, shows whether that information is in the inputs at all. **That run should come first.** The bottleneck is measured only if the present n_t fails Q3a/Q3b while C2 succeeds.

### 5.3 Do MS-1 to MS-4 establish a held-out gain?

**No.**
- **MS-1:** a self-built world. A unit test, not evidence (1.2).
- **MS-2 (M6):**
  - **Non-inferiority is not novelty.** M6's pass rule asks only S1 − C2 > −m/2. Reading B needs **superiority over C2** on held-out people.
  - **IS-1's own ablations are missing**, and each is needed to attribute a gain to the mechanism:
    - n_b = 1 and H = 1 (the scalar version);
    - ĝ ≡ 0 (needs only);
    - raw reader features in place of ẑ^p in the key;
    - memory without the drive weighting;
    - a plain leaky integrator of the e_sat projection.
  - **A leakage confound.** δ_b is a smoothed projection of the speaker's smile, and the smile group is where minute-scale face coupling exists in Seamless. Without the leaky-integrator arm, a gain may be smile tracking, not a felt-consequence state.
  - **Q3b** (a need-formed query against a constant one) is the right test of the attention claim. With a rank-4 query it is also the most likely to come out null; pre-register what a null means for IS-1.
  - **Session length.** Sessions run a median of about 30 minutes per pair, so the hour and day heads and W are not tested at all.
- **MS-3:** (a) is an engineering check. (b) at equal width: with an ARKit avatar read by an ARKit-style reader, Q is close to a per-channel rescaling, except on the null space, where it **drops** channels. The prediction is that agent coordinates do no better, and on frown, eye widening and AU6 worse. (c) is circular (1.3).
- **MS-4:** a regression check only.

**What would establish a held-out gain:**
- The M6 baseline first.
- Then IS-1 (after fixes 1–3 below) in the n_t slot, with **S1 − C2 > 0** and **S2 − C1 > m_b** on held-out people.
- Each IS-1 ablation above losing its specific, pre-derived share.
- The satiation and gaming claims declared untestable on published data and moved to a sealed living protocol, reported as such.

---

## 6. IS-2 and IS-3 in detail

**IS-2.**
- **The tilt has the wrong sign as written.** Values are deficit changes (v = δ_t − δ_{t−h}), so relief is negative v. Minimising E = … − μ⟨∇D, Π_v ξ⟩ maximises ⟨∇D, Π_v ξ⟩ and favours episodes that *raised* the deficits. Flip the sign or redefine v as relief.
- **The present situation never enters.** The settle has no external field from k_t and no initial state from k_t, so retrieval ignores the present. Add an input-field term −⟨Π_k ξ, k_t⟩, or initialise ξ at [k_t; 0].
- **K11 tension.** Metastable basins give hysteresis, and K11 records that hysteresis has not been demonstrated in daily affect. Either cite evidence for it, or keep β in the contracting regime outside the slow categories.
- **The merge and the growth.** k-means is a hand-picked merge, a general bias but one that sets what it converges to. Growth runs to about 36,000 episodes per hour of living at 10 Hz.
- **Inheritance.** IS-2 inherits e_sat, A₀, Q and r̂, with all of §1's problems.
- **Its strength:** genuine multistability, and an energy that could sit inside the single functional of fix 1. Keep it as the fast episodic store of IS-12. Its basins are the only route among the three to the "emergent category" claim.

**IS-3.**
- The prior-work baseline, honestly labelled.
- The Tschantz equivalence ("−dF/dt equals drive-reduction reward for a homeostatic agent") is asserted without a page reference. Check it in the original before it carries the merge in fix 1.
- Its value is the frame, not a separate candidate.

---

## 7. The fixes that matter most, ranked

1. **One core (Principle 10).** Re-derive IS-1 as amortised inference and control in one generative model (IS-3's frame, IS-1's memory as the transition model, IS-2 as the episodic store). Inversion, the self-caused return (as explaining away), intake (as a likelihood), valence, reflexes (as a prior policy) and every choice then follow from one functional. Derive the ablations from it.
2. **Lift the rank-4 bottleneck.** Use high-dimensional values (own body, own posture, partner posture, the next utterance), several need-formed queries reading the memory itself, and per-person and episode structure. State the effective dimensionality, and name a behaviour the n_v = 4, H = 1 ablation cannot produce.
3. **Make reading through the body able to see.** Measure J's null space on D170 now: AU6, frown and eye widening read back at about 0. Choose e_sat inside the readable subspace, or fix the body first. Add the self-to-other transform (normalisation, or learned), or the inversion of a human face and a male voice is extrapolation.
4. **Bond intake beyond smiles.** Add his attention and vocal warmth, with words as conditioned intake with its own C3 (iii). Prove that a sad, engaged partner keeps δ_b off δ_max. Add the upper clip to P2 (ii), and clip predicted δ + ĝ in the draft score. State that the draft score and U are allowed under the 03:52Z L25 correction.
5. **A₀ honest and narrow.** Per-need, per-channel reflexes only; no (ν, ν̂, α) → face map. Withdraw "mirroring is not a gain": smile mirroring is wired through the shared e_sat.
6. **Mirror-return estimation.** Explaining away in the model (fix 1), or else: a dither instrument for closed-loop identification, the shared-cause confound handled, the window justified, subtraction inside the rectifier, and the noise-floor bias removed. Cite efference copy and Gergely and Watson.
7. **Measurement for reading B.** Run the M6 baseline first. Require S1 > C2 (superiority) and S2 > C1 on held-out people, with IS-1's ablations and a leaky-integrator smile arm. Re-label MS-1 as an implementation check. Replace MS-3 (c) with a non-circular test. Declare satiation and gaming untestable on published data.
8. **Complete the specification.** The rest, novelty and safety intakes; arousal's units; IS-2's sign and input field; a Principle 5 ablation prediction for every constant.
9. **Cite and differentiate:** Yoshida–Man 2025 (state that IS-1's inversion is their recipe at the motor level); Emo and the Columbia self-modelling faces; Watanabe, Ogino and Asada 2007; Boucenna et al. 2014; Modayil, White and Sutton; successor features; Juechems and Summerfield; Heyes' ASL; DeltaNet's WY form in place of the SSD claim. Read the [search only] items in the original first.

## Sources checked by search only (to be read in the original before citing)

- Hu et al., "Human-robot facial coexpression", Science Robotics 9(88), 2024: https://pubmed.ncbi.nlm.nih.gov/38536902/
- Watanabe, Ogino and Asada, "Mapping facial expression to internal states based on intuitive parenting", J. Robotics and Mechatronics 19(3):315–323, 2007: https://www.fujipress.jp/jrm/rb/robot001900030315/
- Modayil, White and Sutton, "Multi-timescale nexting in a reinforcement learning robot", arXiv 1112.1133; Adaptive Behavior 22, 2014: https://arxiv.org/abs/1112.1133
- Boucenna, Gaussier et al., "A robot learns the facial expressions recognition and face/non-face discrimination through an imitation game", Int. J. Social Robotics 6:633–652, 2014: https://doi.org/10.1007/s12369-014-0245-z
