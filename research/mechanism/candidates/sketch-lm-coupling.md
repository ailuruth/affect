# Sketch (LM-coupling lens): forked-contrast coupling, the agent hearing what its own state did to Claude

Lens: a language-model researcher (interpretability, decoding, in-context learning, agents). Problem: two-way coupling between the continuous state and a frozen black-box Claude (text in, text out, forkable sessions, several drafts, no logits), with no state numbers or words in the prompt and no behaviour rules. Written 2026-11-29. Nothing here has been run.

**Verdict first.** This is a recombination: sample-level classifier-free guidance plus a reafference comparator with a learned forward model of Claude. It is not a mechanism on the level of attention. One concrete capability survives (§3). In §4 I argue that, under these constraints, nothing structurally richer is available.

## 1. Plain-language intuition

When the agent is about to speak, Claude is asked twice in parallel forks of the same transcript. One fork sees the agent's memories, which its own state chose; the other sees only the conversation. The difference between the two sets of drafts is the one thing the engine can observe without logits: **what the agent's state did to how Claude thinks this turn**. The engine uses that difference twice.
- **Going out.** It speaks the draft that leans furthest along that difference, by an amount set by its needs. The direction is Claude's own reading of the agent's memories, not an external scorer's.
- **Coming back.** It splits its own words into three parts: what the conversation called for, what it expected its memories to do to Claude, and what Claude did with them that it did not expect. The second part is subtracted, as an animal subtracts the predicted feel of its own movement. Only the third part, Claude's reinterpretation, feeds back into the slow state.

So Claude can reframe the agent's mood, but the agent cannot talk itself into a spiral through its own echo.

## 2. The object

**Given.** The build core's state x_t and its shadow x̃_t, computed with his face set to his neutral (design-cayley-ledger §2.13). The total drive D(x) = Σ_j relu(|b_j − b_j*| − ε_j). The episode store 𝓔 of verbatim transcript spans: his words and the agent's own spoken replies, with no summaries and no displays. The constant instruction, the engine-written transcript h_t and three forks per turn (§6.5).

**Text features.** φ: text → ℝ^d (d = 16). It is the frozen encoder of the population word reader Λ, followed by a fixed PCA fitted offline on Claude replies to Seamless transcripts. It has no labels. Λ̃ is Λ's linear valence/need readout in φ-space.

**Per turn t, three steps.**

1. **Compose the context (admissible: verbatim, state-independent support).**
   - The retrieval key is q_t = W_q · enc(x̃_t), from the shadow state. It returns R_t ⊂ 𝓔, the m ≤ 3 spans with the largest q_tᵀk_i.
   - c_s = (instruction, h_t, R_t), and c_0 = (instruction, h_t).
   - Draw K drafts in each fork: D_s = {y_i} ~ π(·|c_s) and D_0 = {y_j⁰} ~ π(·|c_0). K = 4–8; this reuses the three existing forks plus one.

2. **Estimate the contrast.** Write μ_s and μ_0 for the means of φ over D_s and D_0, Σ̄ for a pooled within-fork covariance (slow, refitted nightly), and λ for shrinkage.

       w_t = (Σ̄ + λI)⁻¹ (μ_s − μ_0),    ℓ_t(y) = w_tᵀ (φ(y) − (μ_s + μ_0)/2)

   ℓ_t is the equal-covariance Gaussian estimate of log π(y|c_s)/π(y|c_0), the pointwise mutual information between the agent's memories and a reply.

3. **Guided selection (sample-level CFG).** The target is the CFG distribution

       π_γ(y) ∝ π(y|c_0) · r(y)^γ = π(y|c_s) · r(y)^(γ−1),    r = π(·|c_s)/π(·|c_0)

   By self-normalised importance sampling from D_s:

       P(y* = y_i) ∝ exp((γ_t − 1) ℓ_t(y_i)),    γ_t = min(γ_max, 1 + β D(x̃_t))

   β is the core's existing decision constant and γ_max = 3, Sanchez et al.'s empirical peak (§4). At satiety γ = 1: the agent speaks as Claude-with-its-own-memories, so the tilt vanishes (llm-coupling-synthesis §3.4). Under need, it leans along whatever Claude itself read into those memories. KL(P_{y*} ‖ π(·|c_s)) ≤ log K, as for any rule that picks one of K drafts.

**Read-back (Claude → state): a reafference comparator.** Let e_t = mean φ(R_t) − μ_0, the injected memories relative to what Claude would say anyway.
- **Forward model of Claude.** Δ̂_t = A e_t, with A = aI + UVᵀ (rank ≤ 4). It is fitted nightly by ridge regression on the day's pairs (e_t, μ_s − μ_0). It is the agent's model of "what my memories usually do to my speech".
- **Decomposition of the reply.**

      φ(y*) = μ_0  +  A e_t  +  ρ_t  +  σ_t
              (conversation) (predicted reafference) (Claude's reinterpretation) (selection)

  Here ρ_t = (μ_s − μ_0) − A e_t and σ_t = φ(y*) − μ_s.
- **Updates.**
  - (i) The slow own-words trace z (τ ≈ 10 min to hours) gets ż = −z/τ + η Λ̃(μ_0 + ρ_t + σ_t). The predicted reafference A e_t is never heard as news.
  - (ii) The gates read Claude's words through a typed guard: g_t = min(g(…, Λ_V(y*)), g(…, Λ_V(y⁰_nearest))), where y⁰_nearest is the null draft nearest μ_0, and likewise for g_o. Since g, g_o ≤ 1 are attenuate-only, anything the memories caused can only close a gate, never open one (L3).
  - (iii) z is read only by the retrieval key, by γ and by the free display Π_o under the own-display mask. It is never read by g, g_o, the ledger, the care drive the gates read, or any gain (L3, L6).

**Proposition (loop gain through Claude).** Linearise along one direction v of the slow state, m = vᵀz. Mood-congruent retrieval gives e ≈ k m v. Suppose Claude responds with μ_s − μ_0 = a e + ρ, where ρ = −b k m v + ξ and b ≥ 0 is Claude's regulation of what it is shown. Per turn, m_{t+1} = λ m_t + η vᵀ(heard input).
- Without the comparator (heard input Λ(y*)), the loop gain is λ + η k (a − b). The loop is unstable (rumination, a Perez-type attractor) whenever η k (a − b) > 1 − λ.
- With the comparator and A = a, the gain is λ − η k b < 1 for every echo a.

So the only Claude-dependent term left in the loop is Claude's regulation, and it is stabilising. When A misestimates a by ε, the gain is λ + η k (ε − b). The margin is ε < b + (1 − λ)/(ηk), and it is measurable.

**Objective.** No new objective. γ comes from J's drive D. A and Σ̄ are self-supervised predictors of Claude's own drafts. The retrieval key is the core's existing key, with input x̃.

## 3. The one new capability, and why the named methods cannot have it

**Capability.** In every turn, without logits and without putting the state into the prompt, the engine obtains an unbiased estimate of the causal effect of its own state on Claude's thinking, Δ_t = E[φ|c_s] − E[φ|c_0]. It then splits that effect into a predicted echo and Claude's unexpected reinterpretation ρ_t. Two things follow:
- (a) The selection pushes along Claude's own contrast direction w_t, not an engine-defined feature.
- (b) The feedback loop through Claude has a gain that excludes the echo, which is checkable as in the proposition.

**Checkable form.** On held-out data (§6):
- ‖Δ_t‖ exceeds the fork-noise floor;
- Δ_t is dose-dependent under steering of x̃;
- ρ_t is not predictable from e_t;
- the comparator-on loop's estimated spectral radius is < 1 where the comparator-off loop's is not.

**Why the four already considered cannot.**
- **Best-of-K by predicted drive change** and **the PCCA face–words rerank** score drafts from a single context with an external potential. They observe only samples of π(·|c_s). Under that, any split μ_s = μ_0 + Δ is consistent with the data, so Δ is unidentified. Identifying it needs samples under the intervention do(c = c_0) on the same transcript. Their potentials also tilt only along features the engine computes (drive change, or a latent fitted to faces). They cannot follow a direction such as "Claude brought up the walk they took last spring" that no engine feature encodes.
- **≤ 3 retrieved snippets** change c_s but give no read-back of what the snippets did.
- **Twisted SMC with an external potential.** Its log Ẑ measures the selection's pull (σ_t's analogue), not the context's effect (Δ_t), and its twist is external.
- **Structural point.** All four are observational with respect to Claude. Forked-contrast coupling (FCC) is interventional, and without an intervention the reafference comparator has no target.

## 4. Closest prior work, read in the original, and the reduction

- **Sanchez et al. 2023, "Stay on topic with Classifier-Free Guidance"** (arXiv:2306.17806; read §2.1–2.2, §3.1–3.4, §5).
  - Eq. 7: log P̂(w_i|w_<i, c) = log P(w_i|w_<i) + γ(log P(w_i|w_<i, c) − log P(w_i|w_<i)).
  - Eqs. 5 and 8 add a negative prompt c̄. In §3.4, c̄ is the default system prompt.
  - Results: a 75 % human preference for system-prompt adherence at γ = 3 (Fig. 5); chain-of-thought accuracy degrades above γ ≈ 1.5 (Fig. 3).
  - Logit-level throughout. My π_γ is exactly their Eq. 6 target, with c̄ = c_0.
- **Shi et al. 2023, context-aware decoding** (arXiv:2305.14739; read §2.2, §3.1–3.2).
  - y_t ~ softmax[(1+α) logit(y|c, x) − α logit(y|x)], with α = 0.5 for summarisation and α = 1 for knowledge conflicts.
  - The contrast is with versus without context, and it is also logit-level. My c_s/c_0 pair is their (c, x)/(x) pair, with c = the agent's memories.
- **Li et al. 2016, MMI for conversation models** (arXiv:1510.03055; read §4.2–4.3).
  - Eq. 9: argmax log p(T|S) − λ log p(T).
  - MMI-bidi (§4.3.2) generates an N-best list and reranks it. This is the closest to sample-level reranking by a contrast, but it scores with model probabilities.
- **Gao, Liang & Guestrin 2024, "Model Equality Testing"** (arXiv:2410.20247; read §3 and §4.1). They use MMD two-sample tests on LM samples alone, with a Hamming kernel. Power is 77.4 % at about 10 samples per prompt over 25 prompts. This is the black-box precedent for comparing two output distributions without logits, and it is the warning that one turn's K drafts are weak evidence.
- **Blakemore, Wolpert & Frith 2002** (read via research/blakemore-wolpert-frith-2002-awareness-of-action.md; von Holst & Mittelstaedt 1950 unreachable). The forward-model comparator "attenuat[es] the component that is due to self-movement". ρ_t is that comparator, with Claude as the plant and retrieval as the motor command.

**Reduction.**
- The selection is self-normalised-importance-sampling CFG with a classifier-style density ratio (LDA), computed from forks instead of logits. That is Sanchez/Shi/Li, moved to the black-box regime by a standard likelihood-free ratio estimate.
- The read-back is a reafference comparator with a learned linear forward model of the plant.
- The typed gate guard is the build core's attenuate-only logic applied to a new input.

A web search (2026-11-29) found no published sample-level, logit-free CFG for LLMs and no reafference read-back of an LM coupling. Absence of a hit is weak evidence, and each piece is standard. **Verdict: recombination.** What survives is a capability of the whole loop, not of any part: the interventional identification of Δ_t, together with a feedback loop whose gain excludes the echo. It is not new in kind.

**Why I think nothing beyond this exists under the constraints.** Every admissible handle on Claude falls into one of four groups:
- (1) which s-independent text is in the context, and in what order;
- (2) settings (effort, model, timing);
- (3) selection among drafts;
- (4) which forks exist.

By the data-processing argument (llm-coupling-synthesis §3.3), (1)–(3) bound I(S; reply) at H(C) + H(U) + log K per turn, and nothing raises that bound: forks multiply calls, not capacity into Claude. A new mechanism can therefore change only two things: the direction the bounded channel pushes, and what the engine learns from Claude.
- The four ruled-out methods cover external directions and observational learning.
- The remaining options are Claude-internal directions (contrast) and interventional learning (forks), and FCC uses both.

I could find no fifth resource. Claude's in-context representation of the agent's state is recomputed from text at every position (Anthropic 2026, via llm-coupling-synthesis §1.4), so no persistent internal variable exists to drive. A Transformer-level mechanism would need a graded vector added inside Claude, and the subscription forbids that.

## 5. Behind the existing interfaces

- **Face and voice.** They are unchanged and driven by the factual state x_t through the capped routes. Claude-side quantities (retrieval key, γ) use the shadow x̃_t, so his face never reaches Claude's content. This matches the build core, where Claude sees no face. Claude's words reach the face only through g, g_o (guarded) and through the slow trace z into Π_o, inside the own-display mask. The same state therefore causes both the face and the words (known-failures row 7), and the words feed back into it.
- **Reading him.** Unchanged (Π̃ through the agent's own body). The null fork is Claude's reading of the conversation without the agent's memories. It is deliberately not used as a reader of him, because it would be a reader outside the agent's body.
- **Naming and grounding.** ρ_t is what Claude made of the agent's state, recovered without any label in the prompt. P_name stays as it is.
- **Little data.**
  - The population Σ̄, the PCA and a population prior A_pop are fitted offline, by running Claude on Seamless transcripts with retrieved earlier spans.
  - Per person, A (at most 4·2·16 + 1 parameters) is refitted nightly from that day's turns (a few hundred pairs), with shrinkage to A_pop.
- **Rules.** Claude's instruction is unchanged and FCC adds no behaviour rule. γ's form is a general decision constant. The gate guard is a typed data-flow guard (Q29 extension: "guards on what data reaches what … are not behaviour rules").

## 6. Test on held-out Seamless (internal state, not face-matching)

**Setup.** The engine sits in the listener's seat on person-disjoint held-out conversations (D70: action units and transcripts only).
- At each listener turn end, the transcript is teacher-forced and the store is the same conversation's spans older than 60 s.
- Forks per turn, K = 8 each:
  - F_0, the null;
  - F_s, keyed on x̃_t;
  - F_s′, F_s with new seeds, for the noise floor;
  - F_sham, keyed on x̃ from another held-out conversation at matched elapsed time;
  - F_label, R_t replaced by the one-word description a blind Claude fork gives of R_t.

**T1, coupling beyond surrogates.** Pooled over turns, energy distance(D_s, D_0) exceeds energy distance(D_s, D_s′).
- Prediction: the partial correlation of Λ̃(Δ_t) with Λ̃ of the recorded listener's next utterance, controlling for Λ̃(μ_0), is > 0, and greater than the same statistic for Δ_sham. The CI comes from a speaker-level bootstrap.
- Failure: Δ_t is at the noise floor (draft collapse: the state does not change Claude's thinking), or it is no better than sham (not state-specific).

**T2, steering and lesion (E1/E2).** Add δ·v to x̃ along the first principal axis of its slow T part, with δ ∈ {−2, −1, 0, 1, 2} SD.
- Prediction: vᵀ-projected Λ̃(Δ_t) is monotone in δ, and the face output y moves along its own mapped axis in the same runs.
- Lesion (R_t = ∅): the face still moves and Δ_t falls to the floor.
- Failure: no monotone dose response, or the face and Δ_t move in uncorrelated directions.

**T3, label equivalence (llm-coupling-synthesis §4).**
- Prediction: the median cosine between Δ_label and Δ_t is < 0.7, and T1's partial correlation is lost under F_label.
- Failure: cosine > 0.9 with equal predictive value. In that case the channel is a label, and the "rich state" reaches Claude only as a word. The decomposition still works, but the richness claim is dead.

**T4, comparator.** Fit A on the first half of the turns and evaluate on the second half.
- Prediction: ρ_t is unpredictable from e_t (held-out R² ≈ 0), and â exceeds the stability margin of the comparator-off loop for a non-trivial fraction of speakers.
- Failure: A has no held-out predictive power (R² ≤ 0). The comparator then subtracts noise, and the proposition has no content.

## 7. Weak points

1. **Estimator noise.**
   - With K = 8 per fork in d = 16, μ_s − μ_0 has standard error about √(2/K)·σ per axis, and Gao et al. needed far more samples for 77 % power.
   - Per-turn w_t will often be noise, so the guidance then tilts at random, within log K.
   - Shrinkage to Σ̄ and pooling w over a few turns help, at the cost of lag.
2. **Cost and latency.** At least 2K drafts per turn on the subscription, which strains rate limits. The null fork can start at the predicted turn end, as the existing forks do.
3. **Still the capacity bound.** At most log K nats per reply from selection, and H(R) from retrieval. FCC improves how that capacity is aimed and read back, not how much there is.
4. **L5 as worded is broken.** "Draft scoring may read only the agent's own predicted body change." ℓ_t reads the agent's own context contrast: it reads neither his state nor approval, but it is not body change either. The rule would need widening, or ℓ_t would have to be composed with the drive-change score. This is for the operator or a critic to decide.
5. **Copy routes.**
   - Keying on x̃ closes his face → retrieval → words.
   - What is left: his words are in the store and in both forks. So the agent's later words can carry his past words' content through ρ into z and Π_o. That is a cross-session T route into an additive display, not a gate. It sits inside the own-display mask, but the ledger cannot see it, because the shadow keeps his words.
   - Keying on x̃ also means a silently sad face does not change what Claude says, only when it speaks. This is a real loss against Principle 3's aim, and it is the build core's current position, not an improvement on it.
6. **Amplification risks.**
   - CFG at high γ hurts reasoning (Sanchez Fig. 3), which is why γ is capped at 3.
   - If Claude reads memories warmly, guidance amplifies warmth, which moves toward sycophancy (synthesis §1.3). Claude's common prior does cancel between the forks.
   - Under need, the agent's speech leans furthest from what the conversation alone calls for. Nothing in the mechanism decides whether that is affect colouring speech or self-absorption.
7. **The forward model is linear.** If Claude's response to memories is strongly content-specific (non-linear in e), A captures little. ρ then carries the echo back in, and the stability claim degrades by exactly the misfit term ε.
8. **Not new.** See §4.
