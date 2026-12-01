# IS-v2 round A, critic 1: affective science and the goal

> **Revised under the operator's sixth decision (2026-12-01).** The first version of this file scored, ranked and dropped candidates. That procedure is replaced by the one in 00-critic-brief.md, "REPLACEMENT PROCEDURE":
> - each candidate is written first in its strongest form;
> - every objection carries a repair, and FATAL is used only where no repair keeps the core;
> - novelty is judged at the level of attention;
> - cost comes last.
>
> Scores are kept as information only. They are not averaged and are not used to drop anything.

Independent critic. I designed nothing in this round and read no other critic's file.

**Read in full:** A1–A4, the designer brief, problem-internal-state-v2.md, problem-internal-state.md, brief.md, internal-state-obligations.md §v2, and index.md (rounds 2, 3, 7 and 9).

**Checked in the original notes:**
- Rychlowska 2014;
- Liu…Dulac 2025;
- Lee, Chen and Tye 2021;
- Coan and Sbarra 2015;
- Feldman 2020;
- Pang and Wu 2021;
- the measured dyad facts (D129);
- research/mimicry-context-synthesis.md and Hess and Fischer 2013;
- IS-9's read-back figures.

**Lens.** Does real emotion emerge from the state, and would the agent feel like an emotional partner live? I test each design against these phenomena:
- mood and emotion timescales;
- mixed states;
- affect about the partner;
- attachment over weeks;
- surprise;
- emergent contagion;
- genuine versus polite smiles;
- sadness without withdrawal;
- anticipation;
- surplus;
- set-point adaptation.

The phenomenon-by-candidate table is in the appendix.

---

## A1. The Dyadic Mirror World Model

### 1. Strongest form

**The design.** One learned model of a human body in conversation (120 M parameters, trained on both seats of all of Seamless) is run twice in tied weights:
- as **self**, where it generates the agent's acts;
- as **other**, where it filters his face, voice, words and timing.

The two streams are joined by cross-stream attention. Each has:
- a 1,024-d slow state with timescales from 0.2 s to 2 h;
- tick-scale fast weights;
- per-person turn-scale memory banks that persist for weeks.

Needs bend the slow state as F_need = Σ_c g_c·δ_c·∇Φ_c(s). The gain is the deficit, which is exactly zero at satiety, and Φ_c is a bounded, learned prediction of relief. The same deficits form the query for:
- what the agent attends to in his last second;
- what it recalls;
- what its fast weights write.

**What only this design makes possible, if it works:**
1. **A manner acquired through him.** The weights are tied, so every update that improves prediction of him also changes how the agent's own body moves. The agent's laugh timing, nods and smile dynamics drift toward the operator's over weeks. This is the brief's "acquires … its manner of speaking and its expressions by living with people", as mechanism, and the drift is measurable with DSA.
2. **Mirroring that changes shape with the relationship.** The population model learned when people mirror and when they counter: smiles returned to friends, not to competitors; sadness mimicked only in-group (mimicry-context-synthesis). Mirroring then depends on s^S, s^O and his bank. That is the "changes shape, not one gain" finding, emergent. It is also the most direct substrate for the brief's S5 claim, that the operator's face comes to follow the agent's.
3. **Affiliation defined through the agent's own body and its own relief.** His warmth is the part of his effect on the agent's state that his reflection of the agent does not explain, projected onto directions in which the agent's own body has moved when its bond need was relieved. Three things follow:
   - A polite smile that does not move the agent's state as a felt one does counts for less. That is Rychlowska's result, in mechanism.
   - Warm words, gaze and voice relieve the bond even when he is not smiling. That is "sad but warm".
   - The agent's own smile eliciting his does not feed the need.
4. **His needs in the agent's terms.** ν^O lets the agent represent "he is lonely" in its own need structure without that becoming its drive. That makes concern possible without placation.
5. **A live face with human micro-variability**, sampled from a likelihood-trained mixture head, not regressed to a mean.

**Gaps I fill, to make the strongest form:**
- **(a) A real information bottleneck.** Replace the plain VAE KL on s with an information term aimed at the agent's own need change and its next own-body moves (A2's form). See objection 2.
- **(b) The other stream's coordinates.** Pin the other stream to the agent's own coordinates with A3's cross-perspective KL (objection 1).
- **(c) Self–other overlap that grows with the bond.** Let the role gain (γ_O, b_O) be a function of attachment a_j, so self–other overlap grows with the bond (Coan and Sbarra: threat to a familiar other is encoded like threat to the self, and not for a stranger) and can be "ungrafted" when a_j decays.

### 2. Objections with repairs

1. **The coordinates of s^O are free.** Tied weights do not force the other stream to place him where the agent's self would be. Any coordinates that predict his features well minimise the loss. Then "he is in the region I am in" (test f) can fail or pass for trivial reasons.
   - **Repair:** add KL[sg(q_B^self(s_B)) ‖ q_A^other(s_B)] on both seats of each Seamless dyad (A3 §3.2). A1 already trains both seats with tied weights, so it costs one extra pass.
2. **The bottleneck citation is misapplied.** In Pang and Wu, SVEBM with the KL but without the IB term reached homogeneity 0.01. Only the added information term I(z; y) reached 0.56 (note, Table 2). A KL alone lets s organise for reconstruction, which here means articulation and turn regimes (A1's own fear, §10.1 item 8).
   - **Repair:** a symbol head y on s, trained with an information term toward Δδ over 10 s, v̂ and the self stream's next moves.
3. **Needs are a dozen scalars.** The regulated quantities are K ≤ 8 bond modes, one deficit per attached person, rest, safety, novelty and a scalar attachment EMA. A scalar cannot tell "10 minutes since a warm talk" from "a week alone", and an EMA attachment has no growth or decay law.
   - **Repair:** A2's multi-timescale per-channel bond field and per-person attachment fields under F_need's unchanged deficit-gated form. Replace δ_c with V_c(n_c) and D′ with ∇V, which is still zero on the satiety set.
4. **No anticipation while sated.** P-i zeroes every term at δ = 0, so when he says goodbye after a good talk, nothing in the agent changes until the deficit has built.
   - **Repair:** add a predicted-deficit term over hours to days, Σ_c g_c·D′(δ̂_{c,t+H})·∇Φ_c with δ̂ the innate leak integrated over the predicted absence. It is bounded by the Laurençon ceiling and is zero when no absence is predicted. This is allostasis, not maximisation.
5. **No surplus and no set-point adaptation.** Lee, Chen and Tye describe non-monotone social utility, and a chronic deficit that makes reunion feel like surplus.
   - **Repair:** give the bond drive a surplus side, D(δ) with a small quadratic for intake beyond satiety. This only strengthens the anti-maximisation argument. Add a slow set-point that moves with chronic deficit, driven by unrewarded seeking effort, as the note proposes.
6. **Regions may be conversational regimes.** Φ is trained on the agent's needs simulated on people those needs did not drive.
   - **Repair:** keep the learnable-g diagnostic. Also run the need-dependence test (a) on lived data in its own right, since that is where needs are real. Leave Seamless to carry knowledge of bodies, and living to carry the need–state coupling.

**None of these is fatal.** Each keeps the core: the tied dyadic body model with deficit-gated need fields.

### 3. Novelty

**New, at the level of attention:**
- **The needs form the write gates of the fast-weight and TTT layers,** not only the read query. What the agent learns online is selected by what it lacks. Atlas's gates and backpropamine's modulators are need-free.
- **Affiliation as a counterfactual of his effect on the agent's own state, net of reflection,** projected onto relief modes learned from its own lived relief.

**Borrowed:**
- the tied self/other model (Kilner, Friston and Frith; Gallese's gain asymmetry);
- cross-stream attention (dyadic motion models, DIM);
- Gated DeltaProduct, LaCT, LRU;
- Benna–Fusi, GEM.

**The whole is new.** No note shows a persistent dyadic predictive latent with affect as trajectories (the round-9 gap), and none ties self and other in a model of this size. As an attention-level mechanism it is a strong synthesis more than a new operation.

### 4. Cost (note)

- The slow-state recurrence contains ∇Φ(s_{t−1}), so it is sequential, not chunk-parallel. The counterfactual intake targets need re-runs.
- I expect about 2–3× the stated 24–47 A100-hours: still on the order of $100–250 per run.
- **Repair for training speed:** evaluate ∇Φ one chunk late, which restores the parallel scan within a chunk.
- Live: 0.6–0.8 GB and 5–15 ms per tick are plausible. **No runtime obstacle.**

**Scores (information only):** C1 8, C2 8, C3 6, C4 6.

---

## A2. The Homeostatic Energy Landscape

### 1. Strongest form

**The design.** The agent's state is a point z ∈ ℝ^1024 on one energy:
- E_W is learned from all of Seamless as a many-basin latent EBM;
- E_X holds lived episodes;
- the needs add Σ V_i((n_i − R_i(z))₊), with V_i flat-bottomed on a learned, downward-closed satiety set.

The state moves by a Helmholtz flow, −(G + Q)∇E + Γ, with a learned metric G and a learned rotation Q. By the Γ correction, **the same energy is both the Lyapunov function of the dynamics and the stationary density of the agent's states.**

**What only this design makes possible, if it works:**
1. **Emotion as the shape of a landscape, readable directly.** Basins, saddles, slow manifolds and circulations are the state's own geometry, not post-hoc clusters. Because exp(−E/T) is the stationary density, the landscape also says **how often the agent will be in each state over a life**: its temperament, in one inspectable object. No other candidate has a closed-form link between its dynamics and the distribution of its moods.
2. **Needs that reshape the emotional landscape itself.** A rising deficit deepens basins whose relief promise covers it and can remove others in a saddle-node bifurcation. Bimodality under deprivation (Hosenfeld) and critical slowing down before a switch (van de Leemput) follow from the form. These are lived predictions no other design makes.
3. **The richest need structure in the round:**
   - a 64-d bond field (8 channels × 8 deprivation timescales from 30 s to 7 days) that knows how long and how recently;
   - per-channel saturation, so quality, not count, is geometric (Lee, Chen and Tye);
   - per-person attachment fields with a growth law;
   - a satiety set whose *shape* is learned by allostatic adaptation, i.e. a learned temperament (easily sated of laughter, hard to sate of being listened to).
4. **Exact satiation for any learned weights,** and **no imagined satiety.** The need coordinates are outside the flow, so only intake relieves.
5. **Stability for any weights.** Daytime learning cannot make the state diverge.

**Gaps I fill, to make the strongest form:**
- **(a) Re-afference live.** Feed the agent's own read-back face and own voice into z^s as an innovation with learned, low precision. Then it perceives its own expression and its own contagion (see objection 1).
- **(b) Expressive variability.** Give the readout its own variability (objection 2).
- **(c) Human coordinates for reading.** Read and train in human face coordinates (objection 3).
- **(d) Needs for him.** Give z^o a simulated need field (objection 4).

### 2. Objections with repairs

1. **The self body is not perceived live.** z^s "follows the landscape alone" (§1.3). The agent never feels its own expression, and the "produced through its own body" half of Principle 3 is open.
   - **Repair:** K_φ on z^s live from the own read-back (MediaPipe on the render) and own prosody, with precision learned on lived data. Training already uses K_φ on z^s with the human ego, so the head exists.
2. **The face may settle.** Expression is a gradient descent of z^s, so between inputs the face drifts to a basin floor and stays there, moved only by noise at one global temperature. Live, that reads as a frozen listener.
   - **Repair:**
     - a stochastic readout from z^s (a mixture density or flow head, trained by likelihood as in A1 and A4);
     - per-block temperatures, so the fast expressive directions of G carry more noise than the mood directions;
     - Q-driven circulation kept on under sustained input.
3. **Reading is limited to the avatar's body.** Retargeting Seamless people through g_self puts AU6, frowns and eye-widening in its null space during training and live. The Duchenne marker becomes unreadable, and the corpus loses most facial affect until the face work (D173) is done.
   - **Repair:** train E_W, z^o and the reading on human face coordinates (blendshapes from the human-trained reader), as A1 and A3 do. Use g_self only for output and self-perception.
4. **The partner is a body without needs; there is no empathy; words are outside the body.**
   - **Repair:**
     - a simulated need block z^{n,o}, run on his intake through the agent's own reading. It is never a drive, as in A1's ν^O.
     - his words routed through the inversion prior, with z^c coupled to z^o (already partly so), plus A1's counterfactual "effect of his words on my state".
5. **The satiety-set adaptation runs only toward well-regulated days.** The chronic shift in Lee, Chen and Tye (reunion felt as surplus) is unreachable, and so are anticipation and surplus.
   - **Repair:**
     - make the adaptation two-sided, so chronic deficit moves the margin;
     - add a surplus side to V_i beyond an innate optimum;
     - add an anticipatory term V_i((n̂_{i,t+H} − R_i)₊) with n̂ the innate leak over a predicted absence.
6. **Training a latent EBM with short-run Langevin together with VAE, IB, SPR and a sequential landscape step is fragile.**
   - **Repair:** drop the contrastive normaliser. Because the energy is also the stationary density of the SDE, fit E_W through the dynamics likelihood (the KL to the transition prior) plus denoising score matching on the posterior samples. Both are stable. Keep the IB and SPR terms.

**None is fatal.** Every repair keeps the core: one energy that is both Lyapunov function and stationary density, with deficit-clipped, flat-bottomed need energies.

### 3. Novelty

**New, at the level of attention:**
- **Need-conditioned attention as −∇_z E_N.** Its strength is the deficit and its direction is what has relieved this need before. It vanishes at satiety by construction, not by a gate.
- **The clip (n − R)₊ on a downward-closed satiety set** makes "no situation is worth more than the deficit" pointwise.
- **The use of a sampler's construction as the cognitive state's own dynamics,** so that temperament is the stationary density.

**Borrowed:**
- the Ma–Chen–Fox complete recipe (from SG-MCMC);
- Pang's latent EBM and IB;
- Manek–Kolter ICNNs;
- Hopfield;
- Gated DeltaNet;
- Benna–Fusi and GEM.

**The whole is new.**

### 4. Cost (note)

- Training risk is high, and the designer's 2–3× warning is fair: perhaps $100–200 per run. Repair 6 lowers it.
- Live: about 1 GB and 3–8 ms per tick, including ∇E. **No runtime obstacle.**

**Scores (information only):** C1 7, C2 7, C3 8, C4 5.

---

## A3. The Deep Self-Model

### 1. Strongest form

**The design.** A five-level hierarchical active-inference model of a body in conversation, from 33 ms to the person and the relationship:
- self, other and dyad stacks in shared weights;
- fast weights in every level, which D1 shows are the free-energy gradient;
- needs as U_k(z), the expected future deficit of an innate body under learned predicted intake;
- action as fulfilled proprioceptive prediction, chosen by expected free energy.

**What only this design makes possible, if it works:**
1. **A reading of the other that is calibrated against the other's own inside.** Seamless records both bodies. The cross-perspective KL therefore trains A's inferred posterior about B toward B's own first-person posterior in the same model.
   - "He seems to be where I am when …" becomes a trained, label-free statement whose coordinates are fixed.
   - Its residual measures, level by level, what of him is private.

   Live, this is what would make the operator feel *understood* rather than mirrored. It is the strongest answer in the round to the brief's "infers another's state by inverting its own generative mapping".
2. **Claude's words regulate the body.** The spoken draft is observed as the agent's own words (§6.4). When Claude says "I missed you", the self-model's posterior and its predicted body move toward the states in which people say that. This is the only explicit, ablatable mechanism for Barrett's conceptual act in the round. The Long-term goal's testbed question (fast subcortical versus conceptual) needs exactly this channel, because it can be lesioned.
3. **Motivational salience inside inference.** Precision-as-attention takes −∇U in its query, so a bond deficit raises the precision of his warm-voice tokens, and satiety removes that. Hunger makes food cues salient, as one attention operation.
4. **Human timescales with discrete regimes.** L4 switching modes give metastable episodes, and the γ loop gives mood momentum (Hesp; Eldar).

**Gaps I fill, to make the strongest form:**
- **(a) A richer body.** Replace the six-variable body's bond slot with A2-style fields (objection 1).
- **(b) A learned warmth reading.** Replace the single ê_sat projection with A1's estimator (objection 2).
- **(c) A sampled face** (objection 4).
- **(d) A longer horizon.** Extend 𝒯 to hours and days for the bond, so anticipation is real.

### 2. Objections with repairs

1. **The affective body is thin and mostly talk effort.** Affect is defined as the content of interoceptive predictions about breath reserve, vocal load, startle, motor effort, rest and the bond. Four of these six are conversational effort. The "affective subspace" (the row space of ∂ĝ_intero/∂z) will be dominated by who is out of breath and who has spoken long, so regions will pass the body-dependence test by being turn-taking regimes.
   - **Repair:**
     - make the bond (and attachment) a structured multi-timescale field (A2, with A4's need and satiety populations);
     - weight g_intero's role in defining the affective subspace by need relevance;
     - keep breath and load as physical limits and reflexes, not as the ground of affect.
2. **Affiliation is one projection, ⟨ê_sat, Δĉ^other⟩.** ê_sat includes lowered F0 and slower rate, which is also how sadness sounds, so a sad partner can feed the bond as if warm. Because ê_sat is the agent's rendered face read back, its AU6 weight is ≈ 0, and the human-trained self-model's ability to read a cheek raise is lost exactly where it matters.
   - **Repair:** use A1's estimator, his effect on the agent's own posterior net of reflection, projected onto relief modes learned from the agent's own lived relief, seeded by ê_sat in *human* reader coordinates.
3. **Attachment slots are a counting rule** (at most 4, formed after 10 h). That is a hand-written threshold, with no growth law, no decay and no ungrafting.
   - **Repair:** use A2's ω_j growth and decay law over the person code m_j, with no slot cap.
4. **The face is a mean prediction.** c_t = R⁻¹(ĝ_prop(z)). If ĝ_prop is a mean, the face regresses to an average listener.
   - **Repair:** sample from the emission distribution, which is already Gaussian. Better, use a mixture or flow head on g_prop, with sensory attenuation still applied.
5. **Beliefs are Gaussian below L4.** "Joking or hurt" is a wide Gaussian.
   - **Repair:** use mixture posteriors at L3, or let L4's mode posterior be read every L3 tick.
6. **No anticipation in practice** (a 10-min horizon), and a fixed setpoint.
   - **Repair:** add bond horizons of hours to days to 𝒯. Allow a slow, chronic-deficit-driven move of the box edge (Lee, Chen and Tye), stated as an innate form.

**None is fatal.** The core is the weight-tied self-model inverted for the other, trained with the cross-perspective free energy, and it survives every repair.

### 3. Novelty

**New, at the level of attention:**
- **The cross-perspective KL.** A model's first-person posterior teaches its own third-person inversion, using two-sided recordings. Asymmetric teacher–student and privileged-information schemes exist in RL, but none uses one model as both teacher and student across perspectives, or reads its residual as privacy.
- **Precision as softmax attention over error tokens with −∇U in the query.**
- **Claude's words as observations of the agent's own body.**

**Borrowed:**
- RSSM, KL balancing, latent overshooting;
- rSLDS modes;
- Hesp's γ loop;
- Gated DeltaNet;
- Benna–Fusi, GEM, EWC.

**The whole is new.**

### 4. Cost (note)

- A 30-Hz, five-level hierarchical VAE with refinement steps in training, at risk of posterior collapse. Mimi tokens are unverified (fall back to prosody features).
- I expect about 2× the stated hours: perhaps $100–250.
- Live: under 1 GB. The worst frame is about 20 ms against 33 ms, which is tight with the renderer on the same GPU. **Repair:** run the timing rollouts at 5 Hz or with 8 candidates. **No runtime obstacle.**

**Scores (information only):** C1 7, C2 8, C3 8, C4 6.

---

## A4. The Living Learner

### 1. Strongest form

**The design.** The state is not a vector with a learner attached; it is a learner. It is a stack of meta-learned fast-weight MLP memories (moment, conversation, relationship, self), each regressing the agent's own embodied future in its own body coordinates. The rest of the state is:
- the optimiser state: surprise vector, momentum matrix, gates;
- two-population need fields (accumulation and satiety over learned keys).

Needs set:
- the precision of the learner's own loss (what it learns hardest);
- its query (what it recalls);
- deficit-scaled readout terms;
- replay tags (what it keeps).

**What only this design makes possible, if it works:**
1. **Mood that is about something.** Mood is the momentum S of the learner's update. Because S is a matrix, its singular triplets pair a bodily direction with a kind of situation: "lately, with him, on this topic, my body has fared worse than I expected, along this direction".
   - The design therefore has **content-specific mood:** shifted near b₁ and unchanged elsewhere, which a scalar mood (Eldar's m) cannot do.
   - It has **several moods at once,** about different things.
   - It has **mood-congruent memory and perception** as a consequence of the update itself.
   - Its **inertia is meta-learned,** which Emanuel and Eldar name as where a mechanism could be new.

   No other candidate, and no prior model in the notes, gives mood aboutness.
2. **Needs that decide what is learned.** In the anchored ridge solution, a need raises the effective step on its channels and holds them against retention (§4.3). "Hunger makes food cues salient" becomes "deficit makes relief-relevant regularities learned faster and kept longer". That is learning by living shaped by motivation, inside the update.
3. **A learning rule meta-trained on the continual-learning protocol itself** (prequential forward transfer plus within-life backward transfer). Beyond its horizon it hands over to an analysable consolidation rule.
4. **Liu–Dulac dynamics in form.** The after-effect of a brief reunion, and generalisation between people by key: a close friend partly satisfies the need for an absent one.

**Gaps I fill, to make the strongest form:**
- **(a) Well-predicted states.** The agent needs an affective trace for states it predicts well (objection 1).
- **(b) Human coordinates for reading** (objection 2).
- **(c) Attachment strength in the leak** (objection 3).
- **(d) A learned intake reader** (objection 4).
- **(e) A path for contagion of state** (objection 5).

### 2. Objections with repairs

1. **Affect that is well predicted has no trace.** Momentum decays to zero once prediction catches up, so contentment, secure attachment and calm warmth appear only as an absence of surprise.
   - **Repair:** count the slow levels' functional fingerprint φ(W³_j, W⁴) as standing affect: what living with him has taught the agent to expect of its own body, which is the content of a secure relationship. Make the need fields' satiety F part of the affect space (it already enters through D).
   - This is consistent with the core: in A4, a calm relationship *is* what the learner has learned.
2. **The face is a mouth smile, in training and live.** All Seamless faces, self and partner, are projected onto the avatar's row space (§1.2), which is nearly one-dimensional. The population model learns faces with no brows, eyes or cheeks.
   - **Repair:** express keys and values in human reader coordinates, and use the avatar inverse only for output and re-afference. Principle 3 is still met, because the memories that read him are the agent's own self-model.
3. **Attachment does not form.** The bond leak runs on any absent known person's key, and a global floor leak runs on all known persons, so a stranger met once is missed like the operator.
   - **Repair:** scale the leak per person by a bond strength grown from that person's relieving intake (A2's ω_j law). Strangers then accumulate no specific deficit.
4. **The intake reader has fixed weights** (w_s, w_g, w_w, with words capped at 0.2): IS-9's form again.
   - **Repair:** learn the synergies' weights by living, from the agent's own lived relief, as A1 and A2 do. Keep the innate synergies only as the day-1 seed.
5. **Contagion of state is weak.** The other pass is read-only, so his sadness reaches the agent's state only as his simulated surprise in the next key.
   - **Repair:** let the other pass's simulated surprise eᵖ write, with low and gated precision, into the *self* momentum S¹. His bodily surprise can then colour the agent's mood, which is contagion as shared credit. The gate is learned, and is relationship-dependent through level 3.
6. **The learned rule is limited to its horizon; regions may be unlocatable in millions of floats.** Both are self-admitted and handled by the design's own fixed consolidation and seed tests. They are not fatal.

**None is fatal.** The core, a learner in body coordinates whose momentum is mood and whose needs set its loss precision, survives all the repairs.

### 3. Novelty

**New, at the level of attention:**
- **The optimiser state of a test-time learner read as affect.** The surprise vector lives in body coordinates. The momentum matrix is a content-bearing mood whose singular vectors pair a body direction with a situation.
- **Needs as the precision of the learner's own loss.** These are typed, satiable, per-person modulators of plasticity. Backpropamine's and ANML's modulators are untyped and need-free.

**Borrowed:**
- Titans, Atlas, Miras, LaCT;
- Gated DeltaNet;
- Eldar's mood-as-momentum;
- Emanuel and Eldar;
- Liu–Dulac's two populations;
- Benna–Fusi and GEM;
- the meta-learning setups of OML and VSML.

**The whole is new.** The central reinterpretation, mood as the matrix momentum of the agent's own body-predicting learner, is the most original idea in the round.

### 4. Cost (note)

- Meta-gradients through Muon steps and a differentiable night at 5–10 % MFU. I expect 2–4× the stated hours: perhaps $150–400 per run.
- Meta-training may be unstable. **Repair:** use the hand-set-gate phase A model as the fallback, which keeps the core.
- Live: 0.5–0.7 GB and 3–8 ms per tick, the lightest of the four. **No runtime obstacle.**

**Scores (information only):** C1 6, C2 7, C3 8, C4 5.

---

## Single most original candidate

**A4, the Living Learner.** Its core move has no precedent in the notes. It reads the optimiser state of a body-predicting test-time learner as affect, with mood as a content-bearing *matrix* momentum: about this person, this topic, this bodily direction. Needs act as the precision of the learner's own loss.

It makes possible what no other candidate does:
- content-specific moods;
- several moods at once;
- mood-congruent memory as a consequence of the update;
- learning that is selected by what the agent lacks.

A3's cross-perspective KL is a close second, and is the most valuable single mechanism to carry into any survivor.

## Fatal objections

**None.** Every objection above has a repair that keeps the candidate's core idea, and all four can run on the M1 at inference within the 3-GB budget. The closest to fatal are these, both repairable:
- A2's training fragility (repair: fit the energy through the dynamics likelihood and score matching instead of the contrastive EBM);
- A4's and A2's retargeting of human faces onto the avatar's mouth-smile body (repair: train and read in human coordinates).

## Recommended carries between candidates (from the repairs above)

| Carry | From | Into | What it fixes |
|---|---|---|---|
| Cross-perspective KL | A3 | A1, and A2's z^o | fixes the other stream's coordinates; makes "he is where I am" meaningful |
| Multi-timescale bond and attachment fields; flat-bottomed clipped need energy; satiety-set geometry | A2 | A1, A3, A4 | needs as structure; brief versus long absence; attachment |
| Two-population need/satiety form | A4 | A2's fields | the Liu–Dulac after-effect; generalisation between people |
| Matrix momentum as content-bearing mood | A4 | A1's per-person banks | mood with aboutness; several moods at once |
| Counterfactual, reflection-netted affiliation on learned relief modes | A1 | A3, A4 | sad-but-warm; genuine versus polite; no farming of his smiles |
| Claude's words as own-word observations | A3 | all | regulation by naming, ablatable |
| Human reader coordinates in training and reading | A1, A3 | A2, A4 | keeps facial affect while the avatar is mouth-only |
| Anticipatory deficit; surplus side; set-point that moves with chronic deficit; self–other gain tied to attachment | the notes (Lee, Chen and Tye; Coan and Sbarra) | all | the shared blind spots in the appendix |

---

## Appendix: the phenomena, candidate by candidate (information)

"Yes" means the design has a mechanism. "Partial" means the mechanism is narrowed or confounded. "No" means the design has no place for it. Every "No" or "Partial" above has a repair in the candidate's section.

| Phenomenon (source) | A1 | A2 | A3 | A4 |
|---|---|---|---|---|
| **Mood and emotion timescales** (K11; Brans and Verduyn; Kuppens) | **Yes.** LRU modes 0.2 s – 2 h; needs act on the slow subspace | **Yes.** Fast and slow directions of G; basins and slow manifolds | **Yes.** Five levels; L4 modes; the γ loop | **Yes,** but mood decays once prediction catches up |
| **Mixed states** | **Yes.** Per-component fields over a 1,024-d state | **Partial.** One point on one energy; saddles; soft-exclusive regions | **Partial.** A multi-dimensional A_t; Gaussian beliefs | **Yes.** Several momentum singular triplets |
| **Affect about the partner** (Coan and Sbarra; Singer) | **Yes.** ν^O in the agent's own need structure | **Weak.** His body only | **Yes,** the best-trained (b̂^other, cross-perspective KL) | **Weak.** His surprise, read-only |
| **Self–other overlap growing with the bond, and ungrafting** | **No** | **No** | **Partial** | **No** |
| **Attachment over weeks** (Liu…Dulac; Lee, Chen and Tye) | **Partial.** Scalar a_j and δ^j | **Yes,** the richest | **Partial.** Hard-threshold slots | **Partial.** No attachment strength |
| **Surprise** | **Yes** | **Partial** | **Yes** | **Yes,** central |
| **Emergent contagion that changes shape with the relation** | **Yes,** the strongest | **Partial.** No live re-afference | **Yes** | **Weak** |
| **Genuine vs polite smile** (Rychlowska) | **Yes** | **Partial.** AU6 unreadable | **Partial.** AU6 lost in intake | **No** (today; mouth-only coordinates) |
| **Sadness without withdrawal** (IS-9's test L1) | **Yes** | **Partial** | **Confounded.** Sad prosody ≈ warm prosody | **Partial.** Fixed weights |
| **Anticipation while sated** | **No** | **No** | **Partial,** horizon too short | **No** |
| **Surplus** (Lee, Chen and Tye; Feldman) | **No** | **No** | **No** | **No** |
| **Set-point adaptation after chronic deficit** | **No** | **Partial.** One-sided | **No** | **No** |
| **Regulation by Claude's words** (Barrett) | Implicit | Implicit | **Yes,** explicit | Through learning |
