# Candidate 2: character reading (a mood is a way of answering events; the other is read by the character of how his face answers them)

Status: **drafted** (2026-11-29). Not yet critiqued.

Built from two independent sketches that reached the same idea without seeing each other: [sketch-operator.md](sketch-operator.md) (reading by characters: trace invariants of event-response operators) and [sketch-neuromodulation.md](sketch-neuromodulation.md) (modulator-space reading through conjugacy invariants). The common brief is [sketch-brief.md](sketch-brief.md). This file fixes one version, answers the weaknesses both sketches found, and states what goes to critique. Full derivations stay in the two sketches; where this file differs, this file holds.

Read for it (in the original, by the sketch authors): Ostrow et al. 2023, DSA (arXiv 2306.10168, §2.2, eq. 5–6, §8–10); InputDSA (arXiv 2510.25943, §2.2–2.3, eq. 8–10, §5); Drensky, *Computing with matrix invariants* (arXiv math/0506614, Thm 2.5, 2.7, 3.4); Costacurta et al. 2024, NM-RNN (PMC11291173, §3–3.2, App. A); Rabinowitz et al. 2018, ToMnet (arXiv 1802.07740, §2.1–2.2). From notes: bollt-2018, godara-2026, rutledge-2014, will-2017, kuppens-2010, hendel-2023. Not read, and nothing rests on them: Procesi 1976 (O(n) invariants with transposes), Afsari & Vidal, indirect inference (Gouriéroux 1993), Stern 1985.

---

## 1. Plain-language intuition

Two ideas, one object.

1. **A mood is a way of answering.** The agent's slow state does not sit beside its body as a number. It decides *how* the agent's body answers what happens between the two people:
   - how fast its face reacts when he finishes a sentence;
   - how long a reaction lingers;
   - whether a second remark compounds the first;
   - whether warm words and teasing draw the same movement.

   Mathematically, the body's response to shared events is a representation of those events as operators on the agent's expression space. The slow state picks the representation.
2. **He is read through the agent's own way of answering, never through his muscles.** The parts of a representation that do not depend on coordinates are its *character*: traces of products of the operators. The agent fits how *his* face answers the same events, keeps only the character, and asks which of its own moods would make its own body answer with that character. That mood, in the agent's own coordinates, is its reading of him.

A character cannot tell which of his channels moved, and within a window it cannot see held levels. So on this route a copy of his face is not capped but impossible, for every value of every learned parameter. What it keeps is everything about his responsiveness that survives any recoding of his channels.

## 2. The object

**Clocks.** His and the agent's expression streams at 10 Hz. Windows W = 60 s, hop 2 s. Slow state at 2 Hz.

**Shared events** e(t) ∈ ℝ^m, m = 8. T-typed only:
- a frozen projection of the words as delivered, his and the agent's, through the population reader / Λ;
- who-is-speaking indicators.

The agent's own display onsets are excluded, because the echo makes them partly his (L4). Event values are content of the last utterance and time since it, never counts or rates (T1, L6).

**The estimator Ê** is one fixed procedure, applied identically to any expression stream s ∈ ℝ^q with the same e. It is sketch-operator §2:
1. Centre the window and whiten symmetrically with its own covariance.
2. Reduce to r = 3 dimensions.
3. Fit by ridge regression the input-bilinear model Δz̃ = (L_0 + Σ_j e_j L_j) z̃ Δt + B e + c.
4. Return the **character** χ(s; e):
   - traces of all words of length ≤ ℓ in {L_j, L_jᵀ};
   - BᵀB;
   - the reduction's singular values.
5. Compress with a fixed PCA fitted on the agent's own characters, to F = 64.

**The agent's body as a representation.** Slow state z ∈ ℝ^24; fast motor modes x ∈ ℝ^16; own display y = Dec(x).

  ẋ = (A_0(z) + Σ_j e_j A_j(z)) x + B(z) e + σξ,

with A_0 = −(SSᵀ + εI) + (K − Kᵀ), S and K affine in z (dissipative for every z), and A_j, B affine in z. So z ↦ ρ_z, a representation of the event algebra on the agent's own body.

The neuromodulation sketch's restriction is adopted as a variant: z may act only on decay rates, rotation rates and input gains of a fixed modal basis (type rule M). That is the switch `char.body = {free, modal}`, because the modal form makes the self-consistency claim (P3) easier to meet and the free form is richer.

**The agent's own affect** is χ_self = χ(y_shadow; e), its own character, computed in the partner-free shadow.

**Slow dynamics** take the affine, forgetting form the human data support (index, order-effects group; Rutledge 2014, Will 2017):

  z_{k+1} = Γ z_k + U_b Δb_k + U_e ē_k + u_I 𝓘_k,

- Γ diagonal, time constants 2 s to 6 h;
- Δb the change in the agent's own body drives;
- ē the window-mean event;
- 𝓘 the satiable information drive (below).

**Reading him.**
- **His state in the agent's coordinates:** ẑ_his = Ψ(χ(u; e)), where u is his stream (17 AUs, laughs; head and gaze while D70/D95 allow).
- **Ψ** is an MLP F → 64 → 24 trained **only on the agent's own body**: sample z, simulate the agent's own y under recorded event sequences, apply Ê, fit Ψ(χ_self) ≈ z. This is the inversion of the agent's own generative model in coordinates both bodies share.
- **Per-partner expectation:** χ̄_his, an exponential mean over contact time (τ ≈ 3 h), and the surprise PE_his = χ(u; e) − χ̄_his. This is the per-partner-expectation form Rutledge and Will measured, in coordinates that survive a camera or tracker change.

**Where the reading goes.** Only two places:
- the agent's care need N̂ = N(ẑ_his), its own need readout evaluated at his inferred state (the build core's 𝒟_p);
- the information drive 𝓘 = ‖PE_his‖², satiable.

**No term writes ẑ_his into z.** In character space an identity map exists, and that would be attunement-copy.

**Typing rule (R).** His stream enters this core only through χ(u; e). The build core's Π̃ and its capped routes stay as they are, for knowing his static expression (§5).

**Objective.** The build core's J = E∫[𝒟(b) + 𝒟_p(N̂)] dt, with the offline likelihood of §6 as a self-prediction constraint.

## 3. Properties, each with an argument

**P1 (Theorem R: exact invariance for every parameter value).** For all P ∈ GL(p) and every window-constant offset q, χ(Pu + q; e) = χ(u; e). Hence, under (R), every quantity downstream of this route is unchanged by u ↦ Pu + q, for every value of A_j, Dec, Ψ, Γ, U and χ̄.
- *Argument:* each step of Ê is equivariant.
  - Centring removes q.
  - Symmetric whitening turns P into an orthogonal matrix.
  - The reduction is O-equivariant up to R ∈ O(r).
  - Ridge regression maps L_j ↦ R L_j Rᵀ and B ↦ RB.
  - Traces of words, BᵀB and singular values are O(r)-invariant (sketch-operator §3).
- *Check:* synthetic only, 2×10⁻⁵ relative.

**P2 (copy is outside the route's function class).** For every parameter value, the route's response to "his lip corner follows f(t)" equals its response to "his brow follows f(t)" and to "his lip corner follows −f(t)".
- So the channel-specific transfer of this route, and its transfer of held levels within a window, is exactly zero, not capped.
- This is a statement about this route only. The given per-expression bound still covers the whole agent.

**P3 (self-consistency).** Ψ(χ(y_own(z); e)) = z on the training distribution of the agent's own body: reading its own output returns its own state.
- Where ∂χ/∂z is rank-deficient (Marder's degeneracy, neuromodulation sketch §7.5), the reading is a set, and P3 holds only on the identified subspace.
- The offline fit adds a rank penalty on ∂χ/∂z, as in neuromodulation §2.6.

**P4 (completeness, partly unread).** Every polynomial reader with the GL-invariance of P1 is a polynomial in traces of words of the estimated operators: the first fundamental theorem for simultaneous conjugation (Drensky Thm 2.5; length bound Thm 2.7).
- So χ is the most informative copy-proof reading available from this estimator.
- *Caveats:*
  - the transpose letters for O(r) rest on Procesi 1976, not read;
  - with ℓ = 3 the set is complete only for r = 2; r = 3 needs ℓ = 6.

**P5 (no correspondence and no calibration).**
- Reading a new person needs no (his face, my state) pairs, no estimated map between bodies and no per-person calibration.
- A reading exists after the first window.
- Per person, only χ̄_his is learned, over hours.

**P6 (time scales from structure).**
- Reflex and echo: unchanged, 30 Hz.
- The way of answering: the fast operators, seconds.
- The reading: a 60-s window.
- Mood: z, with Γ from 2 s to 6 h.
- The relationship: χ̄_his, hours.
- Temperament: the offline fit and nightly Ψ refits on own data only.

## 4. The capability, and the honest novelty question

**Capability claimed.** The agent infers the other person's state in its own state coordinates:
- from a minute of his face and the shared words;
- with no paired data, no correspondence and no calibration;
- exactly unchanged under any mixing, permutation, sign flip, rescaling or offset of his channels;
- so that this route cannot carry a channel or level copy for any parameter value, now or after learning;
- and the reading is complete among such readers (P4).

**Why existing methods cannot have it, structurally.**
- **Correspondence readers** need a correspondence and default to the identity where data contain mimicry: the build core's Π̃, Hebbian/ASL mirrors, functional maps, Koopman intertwiners (Bollt 2018), dynamics cycle-consistency, TCN and XIRL. Invariance cannot be added after the fact to a reader whose inputs are not invariant.
- **Learned other-embeddings** are not in the agent's own body coordinates and include copy features: ToMnet's e_char, DialogueRNN's listener state, the build core's H_id.
- **DSA and InputDSA** are O(n)-invariant only, return a scalar distance rather than a reading in one system's states, and in InputDSA's case assume additive input (§5: "may not be able to approximate the effects of multiplicative input").
- **NM-RNN** modulates its own dynamics as z does here, and reads nobody.

**Honest reduction.** Both sketch authors judged this a recombination:
- Ê is InputDSA with multiplicative input and whitening;
- χ is the classical invariant generators;
- Ψ is indirect inference on one's own simulator;
- ρ_z is a bilinear system scheduled by a slow state, or NM-RNN in the modal variant.

What would make it count under the README test is the *combination*: zero channel and level transfer for all parameters, completeness, multiplicative events, and inversion into one's own state coordinates. No single prior reader has it, and it is exactly the property this project's no-copy problem asks of a reading of the other. The shape is RoPE's (rotations plus one exact identity): a known computation with a new guarantee, not a new computation like attention.

**Author's view.** It clears the README test only if (i) the critics find no prior reader with all four properties, and (ii) T1 below shows the restricted reading actually carries information about him. If (ii) fails, there is nothing to defend.

## 5. Answers to the weaknesses both sketches found

1. **Blind to how his face looks** (smile vs frown with the same dynamics).
   - *Answer:* accepted, and it sets the candidate's place. Character reading is the core's reading of *how he is responding*, not of *what he shows*. Knowing what he shows stays with Π̃ and its counted, capped routes (Q20: allow knowing).
   - The candidate does not claim to remove Π̃. It claims that the part of perception that drives the agent's mood can be made copy-proof by construction.
   - Whether that part carries enough is T1 and T2.
2. **Attunement is the copy that remains.** Through care and information, his state moves the agent's mood, so the agent's face co-responds to the events he responds to.
   - *Answer:* this is common-cause correlation, not channel transfer. It enters only through 𝒟_p (a body need) and 𝓘, never as z ← ẑ_his.
   - The ledger measures what remains. A critic should check whether U_b and the care weight act as a class-level flat-to-attuned dial (Q18).
3. **His tempo reaches the agent's timing** (neuromodulation §7.2).
   - *Answer:* in the free variant, z does not set reply latency or speech rate directly; those stay with the build core's turn-taking model.
   - In the modal variant (neuromodulation), timing is a counted route, and it is visible in the shadow (his face neutral, so χ is undefined and ẑ_his falls back to the prior).
   - Default: free variant, no timing route.
3b. **Event circularity.** The agent's own words are drafted under z, which depends on ẑ_his, so his face shapes the events.
   - *Answer:* second order, and it passes through the shadow, where his stream is neutral.
4. **Noise.** 60-s windows with about 10 events give noisy operators; characters of noisy matrices are biased.
   - *Answer:* the same estimator is applied to the agent's own simulations, so the bias cancels to the extent the agent's noise model matches his.
   - Ψ is trained with the estimator in the loop.
   - T1 tests whether anything survives the noise.
5. **Claude.** Nothing new: drafts' event embeddings are pushed through ρ_z and scored by the agent's own predicted body change (L5); snippets are keyed on the shadow's χ_self (L2). This candidate does not claim the Claude coupling.

## 6. Learning, and how it fits

- **Offline, on Seamless, no labels.**
  - Fit A_j(z), B(z), S, K, Dec, Γ and U_e on *listener phases* of training people, with the listener's face as "own body", maximising the likelihood of that face given the transcript events; Ψ serves as the amortised encoder. The speaker's face is never a target.
  - Then Ψ is retrained on the agent's own innate display, once its own decoder exists (D127, the agent's own scale).
- **Living.** χ̄_his, minutes to hours. Nightly, Ψ is refit on the agent's own states and outputs only (L4).
- **Interfaces.**
  - Π̃, the fast echo, the gates, the ledger and the safety net are unchanged.
  - The character route replaces nothing on the knowing side. It adds ẑ_his as the care need's argument and PE_his as the information drive.
  - Switches: `char.enabled`, `char.body ∈ {free, modal}`, `char.words_len ℓ ∈ {2, 3}`, `char.multiplicative ∈ {on, off}`.
- **Budget.** One Ê per 2-s hop: SVD and ridge on 600 × 23, plus about 600 traces of 3×3 products. Under 1 ms; about 0.1 M parameters.

## 7. Tests (sketch-operator §6 and neuromodulation §6, merged; to be sealed in the hand-off after critique)

All on person-disjoint held-out Seamless data.
- **T0, audit (by construction, not evidence).** Random GL map, offset, permutation, sign flips on held-out speaker streams: ẑ_his changes by < 10⁻⁴ relative; an equal-size channel-level encoder changes by O(1).
- **T1, the claim.** Ψ is trained only on listener phases of training people, then applied to speaker phases of held-out people, each recoded by its own random P.
  - Targets, T-typed and after the window: the population reader's output on his next utterance, and his latency to the next turn.
  - Surrogates: partner swap at matched conversation phase, shuffled events, phase-randomised streams.
  - **Prediction:**
    - information gain over every surrogate in ≥ 60 % of held-out speakers (p < 0.01);
    - median ≥ 25 % of what an unrecoded channel-level encoder carries;
    - identical with and without P.
  - **Failure:** no gain over partner swap. The mechanism is empty.
- **T2, structure.** Replace χ by its two lowest invariants (tr Σ_W, tr L_0). Prediction: the T1 gain drops ≥ 50 %. Failure: no drop, meaning only "how much and how fast" matter.
- **T3, multiplicativity.** Set L_{j≥1} = 0 (additive input, InputDSA's form). Prediction: the T1 gain drops ≥ 30 %. Failure: no drop, meaning the mechanism is InputDSA plus inversion.
- **T4, the engine in the listener's seat (L7).** Judge z, not the face.
  - (a) z couples to his later words beyond surrogates; the coupling vanishes when (R) is lesioned and when his face is held neutral.
  - (b) Copy audit: swapping his lip-pull and brow-lowerer leaves this route's partner-caused output exactly unchanged; a held lip-pull offset changes it by at most a one-window transient; Π̃ as control does change.
- **T5, self-consistency and dimensionality.**
  - Steer the agent's own z along each axis; reading its own output recovers z (median error < 0.1 per standardised axis on the identified subspace).
  - The participation ratio of ẑ_his across held-out humans is ≥ 2.
  - Failure: a one-dimensional model loses < 5 % of held-out likelihood (a single dial).

## 8. Weak points (author's, before critique)

1. **It is a route, not the whole core.** It does not by itself make emotion emerge or couple Claude in a new way; it reorganises how the other enters the mood. Whether that is "at the centre" is for the critics.
2. **Slow.** Minute-scale reading; fast reading stays with the echo and Π̃.
3. **Level leaks** through saturation, and one-window transients on level steps (T4b measures them).
4. **Non-semisimple dynamics.** Characters see only the semisimplification.
5. **Flattery of dynamics** (Principle 6). N(ẑ_his) could favour moving his *dynamics class* toward satisfied; draft scoring excludes care (L5), but care feeds the drives.
6. **Data.** Seamless pairs are short and mostly single-session; χ̄_his across sessions cannot be tested offline.
7. **Completeness rests partly on an unread source** (Procesi 1976).

---

## Critiques and answer (recorded 2026-11-29T19:35:40Z)

Two independent critics who did not write the design:
- **Novelty and reduction:** [critique-character-reading-novelty.md](critique-character-reading-novelty.md).
- **Concrete failures and argument checks:** [critique-character-reading-failures.md](critique-character-reading-failures.md).

Both ran scratch numpy checks on synthetic streams (algebra, not evidence about faces).

**Findings accepted.**
1. **The estimator reads tracker noise.** After whitening every direction has unit variance, so the variance-ranked rank-3 reduction keeps the fastest-changing directions, which are sensor jitter.
   - Cosines with the true signal subspace: 0.12, 0.06 and 0.06.
   - The true dynamics explained by the reduced coordinates: 0.00 at every noise level from 0.002 to 0.2.
   - Characters of a real face differ from pure noise by less than two noise draws differ from each other.
   - Fix: rank by predictability (canonical variate analysis or slow feature analysis), which keeps the invariance and recovers 0.96–1.00.
2. **Held levels reach the route.** Action-unit intensities have a floor at zero, so exact GL invariance fails on real streams.
   - A held smile on 3 of 17 channels moves χ by 0.28 of the distance between two different systems.
   - With the predictive fix, a level step dominates the reduced coordinates for about 30 overlapping windows and reads as inertness.
   - So P2 is false at the sensor floor.
3. **Invariance holds only with the events fixed.** In the live loop the events depend on his face channel by channel: the turn hazard reads his AUs, and draft choice reads C_F.
   - The agent's own words also drive its display through B(z)e and A_j(z).
   - The shadow holds T values and the draft choice equal in both runs, so the ledger misses any part of his face that travels through the words.
   - §5 item 3b was wrong.
4. **Completeness (P4) is false.** χ omits the mixed invariants BᵀW(L)B.
   - Exact counter-case: the same traces and the same BᵀB, but a lingering reaction in one case and a fleeting one in the other (response norm 0.61 vs 0.0003 at 1 s). That is the design's own first example.
   - Compression to 64 dimensions cannot be injective on a 105-dimensional quotient.
   - χ is the wrong half of the classical complete set (Markov/Fliess, Petreczky & Vidal). T3 is therefore weaker than InputDSA, not equal to it.
5. **The novelty claims are wrong.**
   - InputDSA App. G.1 already builds GL-invariant eigenmode–input features.
   - Whitening to reduce GL to O is Euclidean alignment in BCI transfer (He & Wu 2019).
   - Inversion through one's own simulator is Yoshida & Man's own-decoder recipe plus semi-automatic ABC (Fearnhead & Prangle).
   - Copy exclusion by an invariant input is the repository's own symmetry-typing result, with the largest group.
   - Each guarantee comes from one stage: a conjunction, a new key space under Q9.
6. **Principle 6.**
   - Care evaluated at N(ẑ_his) uses how his face answers the agent's words. That undoes the build core's imputation of his face at the default act and its crediting of care only from separated reports.
   - The information drive ‖PE_his‖² rewards making his reactions to the agent unpredictable: pass 7, Proposition 1(a).
7. **A whole-face expressiveness dial beyond the ledger.** z sets gains on every own display with time constants up to 6 h, past the 300-s scan.
   - A transfer of reactivity has no level slope, so the ledger cannot see it.
   - U_b, the care weight and u_I each act as such a dial.
   - It breaks L3 (a memory-integrated gain) and build-core claim T1 (his tempo reaches the agent's decay rates).
8. **Estimation budget.** There are 108 coefficients per window against about 10 distinct event values.
   - Even with the true latent observed, the estimated invariants correlate with the true ones at only 0.85 (tr L₀), 0.45 (tr L_j) and 0.33 (length-3 words).
   - So the character is "how fast he settles" plus noise.
9. **Tests.**
   - T1 can pass on articulation locked to his own speech, because every listed surrogate destroys that alignment.
   - T1 also tests the Ψ fitted on human listeners, not the runtime Ψ trained on the agent's own body.
   - T2's tr Σ_W is constant after whitening.
   - Sharper controls are proposed in the failures critique: events-only and own-words readers, an alignment-preserving surrogate, the listening phase, dropping the mouth channels, his face from another window.
10. **Not at the centre.** The 24-dimensional reading reaches the agent as a few numbers, drives no voice, and its mood dynamics are fitted once and never learned by living.

**Answer: dropped as a core candidate.**
- **Novelty fails:** the combination is a conjunction of existing stages.
- **The guarantee that motivated it does not hold on real sensors:** floored AUs break it, and so do closed-loop events.
- **Two of its uses reopen Principle 6.**

What is the design's own is a typing decision: put the invariance group on his side alone, so channel copy is impossible on a route while his response to the agent's words still comes through. It is kept as a possible component only, with the predictive reduction. Its test needs the sharper controls above, and its guarantee holds only approximately on floored sensors.

**Lessons carried forward (L9–L15; L1–L8 are in dyadic-map-memory.md).**
- **L9.** Whitening plus variance-ranked reduction selects noise. Reductions must rank directions by predictability.
- **L10.** Floored, bounded sensors (AUs ≥ 0) break exact invariances. Held levels leak into dynamic features, so no invariance claim on action units is exact; only bounds are.
- **L11.** A route's invariance holds only with its other inputs fixed. In the live loop the T events depend on his face (turn hazard, draft choice), and the shadow holds T equal, so routes through the agent's own words are invisible to the ledger. A new design must count closed-loop routes through T.
- **L12.** Care or curiosity evaluated on how his face responds to the agent is an approval route (pass 7, Prop. 1(a)).
- **L13.** A slow state that scales all own displays is a whole-face expressiveness dial. With time constants beyond 300 s it is outside the ledger. Name it, bound it, and keep it off the memory-integrated side (L3).
- **L14.** Windowed system identification at conversational event rates (about 10 events a minute) supports one or two dynamic invariants, not dozens.
- **L15.** The pattern across both candidates: every route that makes the agent's state depend on him has, so far, either been an existing method or reopened a copy or approval route. Novelty has to come from somewhere other than how he is read.
