# Critic CCL2 on round CL: originality against prior work, and expressivity

Critic CCL2, round CL (widening), 2026-12-14. My angle (00-brief.md, Critique table): originality against prior work, read in the original. For each design I ask three things:
- what is genuinely new;
- which claims must be narrowed;
- how expressive the operation is against attention, SSMs, delta-rule and Kalman memories, Hopfield networks, predictive coding, active inference, and the source field's own standard operation.

The main thread is unity: one operation, defined once.

**Read first, as the brief binds:** round CL's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); the summary, Report 87 and the open-questions list of report.md; CL1–CL6 in full (CL6 §§0–3, 5.8–7 closely, the rest by heading); critic-CCK2.md in full, critic-CCK1.md and critic-CCK3.md where the designers cite them.

**Method.** I checked the prior-work claims the brief names and searched for pre-emption of every claimed novelty. Source status is marked three ways:
- **"text"**: I read the passage itself this round;
- **"record"**: a bibliographic record, abstract or search summary only;
- **"prior reading"**: not re-checked this round.

One paper's PDF (Kent, Frady, Sommer and Olshausen) was converted to text in /tmp/claude-0/ccl2/ so that its initialisation and probabilistic statements could be searched. Nothing was downloaded into the repository and no experiment was run. This file is the only file written.

**Grades.**
- **Fatal:** no repair keeps the core.
- **Serious (S):** a claimed novelty or a load-bearing statement is pre-empted or misread, or two designs contradict each other, so that a claim must be narrowed, cited or restated.
- **Minor (m):** a missing citation or a framing to correct, with no effect on the core.

---

## 1. Summary

| | CL1 reads that compose | CL2 the state as one code | CL3 contingency kernel | CL4 reciprocal tick | CL5 Stein tilt | CL6 the join written once |
|---|---|---|---|---|---|---|
| Fatal | none | none | none | none | none | none |
| Serious / minor | 3 / 3 | 3 / 3 | 2 / 3 | 2 / 3 | 2 / 3 | 2 / 2 |
| Closest prior found | **Furlong and Eliasmith 2022, 2023** (VSA bundles as quasi-probability; SSP similarity as a density kernel; record); Frady et al. 2021 VFA (record, via CL1); **Hersche et al. 2023 NVSA** (probability mass functions as weighted bundles, marginalised by binding in superposition; prior reading); MemN2N, TPR-RNN; DNC temporal links; **induction heads** (Olsson et al. 2022) and the one-layer lower bound (Sanford, Hsu and Telgarsky 2024) | **Sims 2003** and the multivariate LQG inattention solution (Fulton 2017, record); Tanaka et al. 2017 (via CL2); **Arumugam and Van Roy 2021, 2022** (rate–distortion learning targets; value-equivalent lossy models; record); Tishby–Polani 2011, Ortega–Braun 2013, Genewein et al. 2015, Grau-Moya et al. 2019 for the habit as Blahut–Arimoto; ECVQ; **Kulhavý and Zarrop 1993** (stabilised forgetting with bounded information) for the cap | **Stoytchev 2011** (learned efferent–afferent delay from motor babbling, self vs other; record); **Gold and Scassellati 2005/2009** (self-recognition from action–reaction delay; record); Watson 1994; closed-loop identification's instrument (Söderström and Stoica; Ljung); **Breazeal et al. 2005**, **Boucenna et al. 2014** (expression recognition learned by being imitated; record), Watanabe, Ogino and Asada 2007; MOSAIC | **Camerer, Ho and Chong 2002** (sophisticated EWA: modelling the other as an adaptive learner, strategic teaching); LOLA, M-FOS; **Nikolaidis et al. 2017** (human–robot mutual adaptation with a bounded-memory model of the human's adaptation); **D-stability** (Enthoven and Arrow 1956; Arrow and McManus 1958) and **timescale-separation stability** (Fiez and Ratliff 2021, record; Chasnov et al. 2019) | **Choe and Ramdas 2024** (anytime-valid comparison of forecasters by bounded score differences; record); **Henzi and Ziegel 2022**; **Martinez-Taboada and Ramdas 2025** (sequential KSD by betting; record); Altamirano et al. 2023 (via CL5); WoLF (via CL5); **Student-t filters with learned ν** (Lange, Little and Taylor 1989; Ting, Theodorou and Schaal 2007; Agamennoni, Nieto and Nebot 2012; Roth et al. 2013) | the critics' citations of round CK, carried; for Theorem R′, the averaging and stochastic-approximation lemma (a 1/n step that also damps errors injected at 1/n stays bounded; Robbins–Siegmund style) |
| What survives as new | **V4**: a linear, prior-weighted first sweep with phases drawn from the noise kernel is the exact Bayes marginal (not stated in Frady et al. 2020 or Kent et al. 2020, text-checked); belief-valued hops with conjugate relation blocks scored jointly by the next observation; the copy field rooted at her own deviations | one price per nat across perception, store, learned blocks and superseded content, gated exactly to zero at satiation; the horizon law C6; the guaranteed minimum separation C8(b); eviction as the rate-zero endpoint of a graded allocation | the self–other line as a typed edit of the commit, identified only by her draw, with the mirroring confound stated exactly; the lift clause (C6); the pull between reading him through herself and releasing his face, through M_t; correspondence stated as unidentifiable under strict K4 | **the (adapt) component of the commit's null**; the other's precision as a read of her own record (under linearisation); the identification lift C3 bounded by his memory; mean-held forgetting cannot stabilise the dyad (C4(d)) | **misfit as a conjugate score-matching tilt of the agent's own running predictive**, exact for mixtures; S3 with S4 as a pair inside a precedence grammar of structural edits, so that unnormalised edits can be committed; the three-route division (shape, proportions, bias) | the objection ledger closed; Theorem R′'s statement that need must stay off parameter rows *because* evidence-driven injections and contraction share one 1/n⁺ scale; the release in coupling form |

### Round-wide findings

1. **The join still counts 2 write rules and 2 kinds of state with every CL design** (§9.3). Four cross-design contradictions must be settled, and each has a repair:
   - **(a) Where content leaves the store.** CL2 puts it in rule 1, as the Lagrangian allocation. CL6 puts it in rule 2, as a commit at the store's shadow price μ_𝒮. Read side by side, **CL6's eviction is already CL2's Lagrangian**: it has a price and a threshold but no null and no false-commit error. Repair: one price (CL2's μ_t, which also prices perception and blocks). Count the final removal wherever the operator's count convention prefers. CL2's argument (deletion is not a hypothesis) is the better reading of the field.
   - **(b) The floor.** CL2's Prop. C4 restores contraction by a budget-derived precision cap. CL6's Theorem R′ proves the run's parameter rows uniform with **no** floor. Both cannot be needed. R′ makes C4's motivation moot. What remains of the cap is a pure budget effect, and its cost lands on the load (CL2's own weakness 3).
   - **(c) Which misfit block and which test increment.** CL6 keeps CK3's 𝔪 and the log-loss test (U*), and names heavy tails as exception 12. CL5's Prop. S3 shows that this exception removes every valid rate, and S4 replaces it. CL5's 𝔰 contains 𝔪's continuous part at m ≡ 1.
   - **(d) What the commit's null holds.** CL6's null holds the misfit edit. CL4 adds (adapt). CL5 changes the increment. All three compose: the null is a set of model components, and the increment is the one bet.
2. **Three designs root the other at her own term independently.** CL1 (copy embedding u_c = Δ_c), CL2 (a person costs only how he differs from her) and CL3 (the copy's face emission is her own self-view kernel T + δ) all land on CCK3's θ_c = θ_self + Δ̄ + Δ_c, which CL6 adopts. This is the round's clearest convergence, and it is Principle 3 written at three levels: retrieval, coding and perception.
3. **The gap against attention, after CL1** (§8). CL1 closes it in the **MemN2N / TPR-RNN sense**: learned (affine) query, value and offset maps, and bounded composition within a tick. It does not close it in the **transformer sense**: no nonlinear maps between hops, one query per head per tick rather than parallel composition at every position, and recall still does not feed learning. CL1's V5 has a known analogue in transformers: one attention layer cannot express induction, and two can (Olsson et al. 2022; Sanford, Hsu and Telgarsky 2024). CL1 should cite it, since it states the same limit for the field it is measured against.
4. **R′ and the closed loop.** CL6's Theorem R′ is proved for a world that does not learn from her. CL4's C4(d) shows that against a learning other, mean-held forgetting supplies no damping, and the stability condition is joint. So R′ is uniform in the drift rates but **not** uniform in what the other does. CL6 should state that scope.
5. **Most of the round's "new" claims are placements of standard tools,** as last round's were. What survives is listed per design. The pre-emptions this round are sharper than CL's designers expected in two places: CL5's test (Choe–Ramdas, Martinez-Taboada–Ramdas) and CL3's lag rule (Stoytchev; Gold–Scassellati).

### 1.1 Citations the brief asked me to check

| Claim | Status | Verdict |
|---|---|---|
| CL1: a resonator's first sweep with priors is the exact Bayes marginal (Frady, Kent, Olshausen and Sommer 2020; Kent et al. 2020) | **text** (Kent et al., arXiv 1906.11684, full text searched; Frady et al., arXiv 2007.03748, initialisation and clean-up passages) | **Not stated in either.** Frady et al. initialise each estimate as the *unweighted* superposition of its codebook, x̂(0) = Σᵢxᵢ, and describe the clean-up as "a measure of confidence for whether each element in the codebook is a factor". Kent et al. show the composite estimate is "an approximate superposition of all the possible factorizations, with the weight for each of these determined by the coefficients", and analyse bitflip noise by marginalising over percolated flips, but nowhere state a Bayes-marginal reading. **CL1's reading holds only for a variant:** prior-weighted bundles, linear clean-up (no sign), phases drawn from the noise kernel's spectral law, an additive (phase) composite. The resonator as published uses sign or OLS clean-up and bipolar codes, so its first sweep is not the marginal. The closest stated precedent is Hersche et al. 2023 (NVSA, prior reading): PMF-weighted bundles marginalised by binding in superposition, with discrete codes. Restate V4 accordingly (CL1-S2). |
| CL1: multi-hop memory networks (Sukhbaatar et al. 2015); Schlag and Schmidhuber 2018 | prior reading | Correctly cited. MemN2N composes by adding the read value to the query (u^{k+1} = u^k + o^k); TPR-RNN chains n ⊗ r → e unbindings. CL1's split ("keys chain, values add") differs from both and is closer to DNC's temporal links generalised to learned lags. |
| CL2: Tishby; Wyner–Ziv; Matějka–McKay; policy compression | record for Tishby and Matějka–McKay (as CL2); prior reading for Wyner–Ziv | Statements as quoted are right. **The use of Wyner–Ziv is not** (CL2-S1): side information known at both ends is conditional rate–distortion (Gray 1972), and side information known only at the decoder yields WZ's gain only through binning, which CL2's store does not do. |
| CL4: Foster–Young, Foster–Vohra, Hart–Mas-Colell, Zanone–Kelso, Fudenberg–Lanzani–Strack | record (FLS's abstract confirmed: "when the agent believes the outcome distribution is exogenous, every uniformly strict Berk-Nash equilibrium has positive probability of being the long-run outcome for any initial belief") | Quoted correctly. **Applied wrongly in C6** (CL4-S1): the join does not believe outcomes exogenous; its model has his response to her act. |
| CL4: LOLA, M-FOS | prior reading | Correct as the "optimise through" contrast. The closer precedent for *belief* about another learner is sophisticated EWA (Camerer, Ho and Chong 2002). |
| CL3: sensorimotor contingency and social biofeedback sources | record (Stoytchev 2011; Boucenna et al. 2014; Gold and Scassellati) | Field sources are quoted faithfully. The robotics precedents for the two central claims are not cited (CL3-S1, S2). |
| CL5: WoLF, IMQ-weighted score matching, Stein betting tests (Matsubara et al.; Altamirano et al.; Gorham–Mackey) | record (Martinez-Taboada and Ramdas, AISTATS 2025; Choe and Ramdas, Operations Research 2024); via CL5 for WoLF | WoLF, Matsubara and Altamirano are quoted correctly. **Sequential Stein tests by betting exist** (Martinez-Taboada and Ramdas), and so does **anytime-valid comparison of forecasters by bounded score differences** (Choe and Ramdas; Henzi and Ziegel). CL5's S4 is their composition (CL5-S1). |

---

## 2. CL1: reads that compose by binding

### 2.1 Strongest form
Code each belief by its characteristic function at N random frequencies, drawn from the inverse of a learned metric. The join's own operations become VSA's operations:
- mixture becomes bundling;
- the independent sum becomes binding;
- the independent joint becomes binding over separate frequency blocks;
- the expected kernel becomes similarity;
- the gate's posterior becomes cleanup.

Then the read becomes a chain of up to H content-addressed hops inside one tick. Each hop maps the previous hop's returned *belief* by a learned affine relation, gates the store with it, and returns the stored belief k positions later. Values add into the predict through a learned matrix gain Γ_r. The next observation scores the whole tuple by one Bayes step, so hop credit needs no backpropagation. At H = 1 with the identity relation it is CK5's read exactly. The code is used only as a certified index and as a proposal (V4). It never enters the denotation, so N is a computational constant. Count 2/2.

### 2.2 Prior work
- **V1 (the belief code as a VSA homomorphism).**
  - Each item is classical, as CL1 says.
  - The *joint* reading (a bundle of fractionally bound codes as a distribution, similarity as a kernel density, binding of FPE codes as vector addition) is Furlong and Eliasmith's line: "Fractional binding in VSAs as quasi-probability statements" (CogSci 2022, record), "Modelling neural probabilistic computation using VSAs" (Cognitive Neurodynamics 2023, record), and "Bridging cognitive architectures and generative models with VSAs" (AAAI 2023, record). Their bundles are of *samples* (kernel density estimates).
  - CL1's step is to code *Gaussian beliefs* by their characteristic functions, so that an uncertain binding blurs every entry by |c(r)_n| < 1 (V1(e)) and similarity is the probability product kernel. That kernel is Jebara, Kondor and Howard 2004 (prior reading), with the uncertain-input Gaussian kernel of Girard et al. 2003.
- **V4 (§1.1 above).** Unstated in the resonator papers. The reading is correct for the variant CL1 defines, and it is the convolution theorem in random-Fourier coordinates. Closest: Hersche et al. 2023's probabilistic abduction in superposition.
- **Composition.**
  - MemN2N (multi-hop, learned per-hop embeddings) and TPR-RNN (chained unbinding) are the closest ML forms, as CL1 says.
  - DNC's temporal link matrix is CL1's lag relation with k = ±1.
  - **Induction heads** (Olsson et al. 2022, prior reading) are exactly V5's "find the match, take what followed, match that": a previous-token head composed with a matching head. Sanford, Hsu and Telgarsky (2024, prior reading) prove that one layer cannot do it, which is V5's separation stated for attention.
- **Belief-valued queries scored by an expected kernel:** probabilistic attention (Gabbur, Bilkhu and Movellan 2021) and Bayesian attention modules (Fan et al. 2020) are the closest attention forms. Neither carries the hop tuple as a posterior scored by what follows.

### 2.3 What survives
1. **V4,** restated for its variant: the exact marginal from one linear, prior-weighted unbind-and-clean-up pass, with the absolute crosstalk error as its limit. I found it stated nowhere in the resonator line.
2. **Hops whose outputs are beliefs, with relations as conjugate blocks** (MNIW query and value maps, Dirichlet lags and rebindings, an inverse-Wishart metric), learned from the next observation's tuple posterior. MemN2N and TPR-RNN learn point embeddings by gradient. Here credit is one Bayes step.
3. **"Keys chain, values add,"** with values as innovations under the current laws, so composed recall fades as the laws learn (CK5's R4 extended across hops). No multi-hop reader I know has a consolidation law.
4. **Role rebinding over a field whose embedding is her own deviation Δ_c,** so unlived combinations of lived parts are scored in her own generative coordinates.

### 2.4 Expressivity
- Against the join: reach within a tick (V5), learned affine maps and lags, unlived recombinations.
- Against the field's standard operation: no superposed trace and no nested roles, both stated by CL1. The resonator's iteration is not used, so CL1 does not inherit its N² operational capacity.
- Against attention: §8. Composition is a single recurrent reader with depth ≤ H_max. Attention composes at every position in parallel, with nonlinear maps between layers.

### 2.5 One operation?
Yes: 2 write rules, 2 kinds of state. The hop and relation indices are sample sites of the configuration, the relation blocks are blocks of 𝒬⁺, the codes are store entries or computational reads, and V4 is a projection proposal. Adds two caps (H_max, |ℛ|_max), the lag range K and N. No denotational exception.

### 2.6 Objections and repairs
- **CL1-S1 (V1 is largely prior).** The reading "a bundle is a distribution, similarity is a density kernel, FPE binding is addition" is Furlong and Eliasmith's, with Frady et al.'s VFA. *Repair:* cite them, and narrow V1 to (i) Gaussian beliefs coded by characteristic functions with the uncertainty blur V1(e), and (ii) the statement that a CG filter's carried point *is* a bundle of bound codes and a mixture gate over beliefs *is* cleanup. The core is untouched.
- **CL1-S2 (V4 holds for a variant, not "a resonator's first sweep").** Published resonators initialise with the unweighted codebook superposition and clean up by sign or OLS on bipolar codes. *Repair:* name the variant (prior-weighted bundles, linear clean-up, phasor codes with phases drawn from the noise kernel's spectral law, additive phase composite), and cite Hersche et al. 2023 as the closest discrete precedent. Then V4 stands as new, and the claim "the resonator's iteration is a scheme between belief propagation and mean-field" should be marked a conjecture: no derivation is given.
- **CL1-S3 (the attention gap is closed only in the memory-network sense).**
  - The maps are affine, and the key side is the stored belief itself, so there is no key map acting on content.
  - One query per head per tick.
  - No nonlinearity between hops, except through the configuration index.
  - Recall still does not feed learning.

  *Repair:* state the closure exactly, as in §8 below. Name the in-family route to nonlinear relations: relation blocks conditioned on the configuration index e, which gives piecewise-affine relations with conjugacy kept per cell, at no new rule (CL3 uses the same device for T). Cite Olsson et al. and Sanford et al. beside V5.
- **CL1-m1.** Credit "keys chain, values add" against MemN2N's additive query update and DNC's links, as above.
- **CL1-m2.** Cite Jebara et al. 2004 and Girard et al. 2003 for V1(d)'s expected kernel over uncertain inputs.
- **CL1-m3.** Merges of stored positions (CK5, CL2 C7, CL6 §3.3) destroy the within-window offsets that β(ι ⊕ k) reads. Repair: a merged position keeps its successor link to the prototype of the merged successors, or merges are confined to window ends. State which.

---

## 3. CL2: the state as one code

### 3.1 Strongest form
Her whole state is a lossy description of her lived record, decoded by her own later ticks, with her laws as side information. Its distortion is the need-gated regret of her decisions (forecast log loss, the act's regret, the level of need's free energy), and its rate is the information it holds beyond what the laws supply.
- One innate stock C and one dual price μ_t drive one Lagrangian re-encoding, applied after the Bayes step.
- On Gaussian atoms the re-encoding is reverse water-filling in the decision metric.
- The same water level sets four things: the living sensor's per-direction SNR (perception); graded, direction-wise ageing of stored stretches, with eviction as its rate-zero endpoint; merges of stored positions by Lloyd's condition; and a precision cap on learned blocks.
- Superseded content is priced by one distortion weight ω_er.
- The act and the habit are read as online Blahut–Arimoto.

Count 2/2, with eviction moved into rule 1.

### 3.2 Prior work
- **Perception by a rate-limited sensor followed by a Kalman step, with precision allocated by decision weight.** This is Sims 2003 (prior reading). For the static multivariate LQG tracking problem it reduces to reverse water-filling in the loss metric (Fulton 2017, record; Maćkowiak and Wiederholt 2009, prior reading). Tanaka et al. 2017 is the sequential form, as CL2 says. CL2's step is the need gate, which makes the decision metric zero at satiation.
- **Decision regret as distortion for an agent's internal model.** Arumugam and Van Roy 2021 (ICML, record) compute a learning target by Blahut–Arimoto under a regret distortion. Their 2022 paper (record) computes a value-equivalent lossy compression of the environment model by rate–distortion. Both are the closest ML precedents for (D) and are not cited.
- **The habit as the policy's marginal (C9).** Blahut–Arimoto for policies is Tishby and Polani 2011, Ortega and Braun 2013, Genewein et al. 2015 and Grau-Moya et al. 2019, whose prior is learned as the policy's marginal (all prior reading). C9 is a reading, as CL2 itself says.
- **The precision cap (CAP).** Bounding a recursive estimator's information matrix from above is stabilised forgetting with an information bound in adaptive estimation (Kulhavý and Zarrop 1993, prior reading). CL2's step is that the bound is the dual of a stock shared with perception and memory.
- **Memory as lossy compression under a generative model.** Nagy, Török and Orbán 2020, as CL2 cites. Task-relevant distortion in perceptual memory is Bates and Jacobs 2020 (Psych. Rev., prior reading), which Nagy et al. left open and which CL2 lists only as prior reading.
- **Merging by ECVQ codebook reduction.** Chou, Lookabaugh and Gray, as cited.

### 3.3 What survives
1. **One price across kinds of state:** a nat of perception, of an old stretch, of a law's precision and of superseded content traded at one exchange rate, with the distortion gated exactly to zero at satiation (C2(a)) and sign-blind (C2(b)). I found no precedent that joins perception, episodic store and parameter precision under one dual.
2. **C2(c)'s honest statement** that need's trace after satiation is in what is missing, not in what is kept.
3. **The horizon law C6** under a fixed stock and power-law reads (horizons summing to 2C/d). It is new as stated, though it rests on a stationary flow.
4. **C8(b):** a priced store has a guaranteed minimum key separation, which turns the merge line into a recall reliability bound.
5. **Eviction as the endpoint of a graded, direction-wise allocation,** in place of an event.

### 3.4 Expressivity
The code produces no beliefs and adds no kind of content (CL2 says so). Its expressive gain is in *which* of the join's states she occupies. Two lives with the same evidence and different needs keep different directions. That is a real, need-shaped, low-dimensional-ablation-sensitive difference (CL2 §8), and it is the brief's "need selects what it perceives, remembers" stated as one optimisation. Against the field's standard operation (Blahut–Arimoto, ECVQ, sequential RD), CL2 is a greedy, one-step, operational Lagrangian, not the R(D) bound, as it says.

### 3.5 One operation?
Yes: 2 write rules, 2 kinds. μ_t and μ^in_t are reads. CL2 names five exceptions (base-layer growth, greedy encoding, hull, two duals, K4 shadows). The placement of eviction in rule 1 contradicts CL6 (finding 1(a)) without changing the count.

### 3.6 Objections and repairs
- **CL2-S1 (Wyner–Ziv is misnamed twice).**
  - Side information (a), her laws, is known at encoding too. That is conditional rate–distortion (Gray 1972), not WZ. C5(a)'s numbers are conditional-RD numbers. They coincide with WZ only in the jointly Gaussian case, where WZ has no rate loss.
  - Side information (b), the cue at recall, gives WZ's gain only through binning. CL2 stores a key at cue resolution, which is a distortion-saturation argument (C5(c)), not a WZ code.

  *Repair:* rename (a) conditional coding and (b) "keys no finer than the decoder's cue". Keep C5. If a WZ store is wanted, it is a different store (binned keys that decode only with the cue), and that would change CK5's read.
- **CL2-S2 (perception, the distortion and the habit are pre-empted).** Sims 2003 and multivariate LQG inattention give the water-filled sensor; Arumugam and Van Roy give regret-distorted learning targets and value-equivalent lossy models; Tishby–Polani, Ortega–Braun and Grau-Moya et al. give the policy as Blahut–Arimoto with a learned marginal. *Repair:* cite them, and narrow "what I believe is new" to items 1–5 of §3.3.
- **CL2-S3 (C4 contradicts CL6's Theorem R′).** CL6 proves that the parameter rows contract uniformly with no floor, because evidence-driven injections and contraction share the scale 1/n⁺. So the cap does not restore something the join lacks. It imposes a variance floor where the budget binds, and that floor stops curiosity's load from satiating (CL2's weakness 3). *Repair:* drop "restores contraction" and keep (CAP) as a budget effect only. Compute the load on the uncapped evidence count, CL2's own preferred repair, so that the cap never feeds curiosity. Cite Kulhavý and Zarrop.
- **CL2-m1 (the living sensor moves coarse belief).** Need choosing the SNR of the living copy shrinks living means toward the predictive in low-weight directions (C3(d)). That is the field-standard reading of attention (Sims; precision as attention, Feldman and Friston 2010), and it departs from CK4's conserved coarse moments, which CL6 keeps. From my angle CL2 is right that this is the field's line. Whether it is the brief's line is CCL3's call. *Repair:* report both rows, as CL2's own fallback (identity sensor) allows.
- **CL2-m2 (eviction's placement).** See finding 1(a). *Repair:* CL6's shadow price μ_𝒮 *is* CL2's μ_t restricted to the store, so adopt one price. The placement is a counting convention, not a difference of operation.
- **CL2-m3.** One-step greedy encoding with irreversible drops (weakness 1) is the weakest point, and Tanaka et al.'s multi-step log-det program is the field's own repair on Gauss–Markov atoms. Name it as the deepening route.

---

## 4. CL3: the contingency kernel and the like-me read

### 4.1 Strongest form
One learned object: what her own exogenous draws move, at which lag, on which channel, now including a **self-view** (her rendered face through the same innate face encoder that reads anyone's face). It is read three ways:
- **The line.** A latent group's side (hers or the world's) is a structural edit tested by the commit, identified only by an instrumented response within the external loop latency ℓ_ext. The mirroring confound (her act follows his face, so he looks like her) is shown and removed by the instrument (C1).
- **The format.** A percept in a shared format splits into what she caused, what she could have produced (the posterior-expected inverse Γ̄ of her self-view kernel, invariant to sensor recoding, with gain growing as she learns herself), and a residual she cannot produce.
- **The other.** A copy of her own term whose face emission is her own T + δ, so he is read through her lived body under every K4 reading.

Count 2/2. It adds a sensor, an edit type, a hardware constant and a typing clause.

### 4.2 Prior work
- **Self vs other by temporal contingency, with the delay learned.**
  - Stoytchev (Robotica 2011, record) learns the robot's efferent–afferent delay from motor babbling and then classifies visual stimuli as self or other by it.
  - Gold and Scassellati (2005; 2009, record) do Bayesian self-recognition from the delay between action and reaction.
  - Watson (1994, prior reading) states the "perfect contingency" detector.

  CL3's ℓ_ext rule is this, with the delay as a hardware bound instead of a learned peak.
- **The mirroring confound and its instrument.** In closed-loop identification, an input that reads the output is correlated with the noise, and an external reference or dither is the instrument (Söderström and Stoica 1989; Ljung 1999, prior reading). CF1, CJ4 and CK1 already import it. C1 is its application to the self–other line, correctly worked.
- **Reading another's face through one's own, learned by living.** Breazeal, Buchsbaum, Gray, Gatenby and Blumberg (Artificial Life 2005, prior reading) bootstrap a mapping from human expressions onto the robot's own by imitation games, and read the other's state through the robot's own motor system. Boucenna, Gaussier, Andry and Hafemeister (Int. J. Social Robotics 2014, record) show a sensorimotor architecture learns expression recognition **only if the partner imitates the robot**. That is CL3's weakness 1 as a theorem of their model. Watanabe, Ogino and Asada (2007, prior reading) is social biofeedback in a robot. MOSAIC is cited by CL3.
- **C2 (invariance to recoding)** is the invariance of the generalised-least-squares estimator to a nonsingular transformation of the observations, with the noise transformed alike. It is elementary.
- **C3's uncertainty shrink** is the ridge an uncertain forward operator induces (errors in the operator; total least squares in Bayesian form).

### 4.3 What survives
1. **The side of a latent group as a typed edit of the commit,** carried as an index cell, split by the misfit trigger where a group is needed on both sides. The robotics precedents classify stimuli; none puts the line inside a structural grammar with an anytime-valid test.
2. **The line identified by her exogenous draw,** valid however strongly her act reads his face, with the rate 1/M_t² stated. It joins the line to the release (M_t).
3. **The lift clause (C6):** learning perception must not silently widen a K4 reading. It is genuinely new, and needed the moment perception is learned.
4. **The self-view as the face's echo,** with T learnable by plain regression under every reading, and so deliberate self-exploration open under (iii).
5. **The correspondence problem stated as unidentifiable under strict K4,** and confounded with his copying gain under lax. This agrees with Boucenna et al.'s model and is a useful negative result for the brief's S4.

### 4.4 Expressivity
Against the join: a learned line, a body-format percept and an encoder-invariant read. Against the field's standard operations (contingency detectors, forward–inverse pairs, Philipona's count): probabilistic and online, with coordinates as well as a dimension. Against attention and SSMs: as CL3 §8 says, nothing in those operations knows which inputs it caused. That is a real expressive difference for an agent, not a scale difference.

### 4.5 One operation?
Yes: 2/2. Its exceptions narrow CL6's exception 7 (perception offline) and add E3 (errors in variables for û) and E4 (Gauss–Newton for a nonlinear κ).

### 4.6 Objections and repairs
- **CL3-S1 (lag-based self detection is prior).** Stoytchev 2011, Gold and Scassellati, and Watson's perfect-contingency detector. *Repair:* cite them, and narrow the claim to items 1–2 of §4.3, the typed edit identified by her draw. Consider learning ℓ_ext as they do: a Dirichlet over the lag of the instrumented response's onset, with the hardware value as a lower bound. That removes one hand constant and keeps the core.
- **CL3-S2 (the like-me read has robot precedents that also solve correspondence the way CL3 says cannot be done under strict K4).** Breazeal et al. 2005 and Boucenna et al. 2014 learn the map from the partner imitating the robot. That is exactly CL3's lax-only route. *Repair:* cite them, state that CL3's weakness 1 is their model's condition (the partner must imitate), and state the S4 consequence plainly. Under (i)–(iii), the her-face to his-face correspondence is innate (δ_F = 0) or population-borrowed, never lived.
- **CL3-m1.** C2 is GLS invariance. Say so, and keep the reading. It holds only when the noise model R is learned in the sensor's own coordinates, and to first order for nonlinear recodings, as stated.
- **CL3-m2.** C3's gain curve is the uncertain-operator ridge. The developmental order (self before other) is a correct consequence; cite Asada et al. and Nagai et al., as done.
- **CL3-m3.** The ρ² and ρ²_< reads are Watson's sufficiency index only. Watson's necessity index (how often the stimulus was preceded by her act) is not written. In the linear-Gaussian form it is the share of the group's innovation variance explained by the instrumented lagged act, a read. Add it, or say why sufficiency suffices.

---

## 5. CL4: the reciprocal tick

### 5.1 Strongest form
The other's learning about her is a slow stalk group ϑ_c of her fast layer. Its law is her own write rule under the port swap, driven by her own emitted acts. Under linearisation at her means, his precision about her is a deterministic recursion over her record, so only his means are believed. Three consequences follow:
- **(a)** The commit's null gains an (adapt) component, without which the central condition fails at every rate whenever he adapts to her (C2).
- **(b)** His slow trace of her acts lifts part of CJ5's and CK5's unidentified kernel, within lags of his memory (C3).
- **(c)** The dyad's slow flow has Berk–Nash rest points, stable for every rate ratio iff Re μ < 1 − (Im μ)²/4. Mean-held forgetting supplies no damping (C4).

Count 2/2 plus one exception: the level-1 learner is first order.

### 5.2 Prior work
- **Modelling the other as an adaptive learner, and forecasting one's effect on his learning.** Sophisticated EWA (Camerer, Ho and Chong, J. Econ. Theory 2002, prior reading): sophisticated players believe others learn by adaptive EWA and can "strategically teach". This is the econ precedent for (R) and for §3.4's long-lag forecast. LOLA and M-FOS are the ML precedents, as CL4 says. In human–robot interaction, Nikolaidis, Hsu and Srinivasa (IJRR 2017, prior reading) model the human's adaptability to the robot as a bounded-memory adaptation process inferred online.
- **Stability of coupled learners at different speeds.**
  - In economics, stability of an adjustment process for every positive diagonal speed matrix is **D-stability** (Enthoven and Arrow 1956; Arrow and McManus 1958, prior reading).
  - In ML, Fiez and Ratliff (2021, record) characterise stability of gradient learning as a function of the timescale ratio τ, with a finite τ*. Chasnov et al. (2019) treat general-sum continuous games.
  - CL4's parabola is the D-stability boundary for two scalar speeds and a block-rank loop gain. I re-derived it: on λ = iω, Re μ = 1 − e(Im μ)²/(1 + e)², whose envelope over e is at e = 1. It is correct, and CL4 rightly calls it elementary.
- **Berk–Nash, self-confirming equilibrium, Nachbar.** Quoted correctly.
- **Friston and Frith's duet** is cited. Konvalinka et al. 2010 is cited.

### 5.3 What survives
1. **The (adapt) component of the commit's null:** fitted in hindsight, computable as a 1-D maximisation over memories because his inputs are her own acts, with precedence on her draw's image. I found no anytime-valid structural test that carries the other's adaptation in its null.
2. **The other's certainty as a read of her own record** (under the stated linearisation). Sophisticated EWA and I-POMDPs carry the other's beliefs as latent. CL4 shows the precision half needs no inference.
3. **C3:** a learning partner identifies *more* of her own direct effect than a fixed one, bounded by his memory. It is a genuinely useful identification fact and new as stated.
4. **C4(d):** mean-held forgetting changes speed, not target, so it cannot stabilise a dyad. A prior's pull on means can. This sets a scope on CL6's Theorem R′ (finding 4).

### 5.4 Expressivity
New joint states: the other's learned state about her, the stability type of the current relation, and relative coordinates with a sign (HKB's mode as a parameter separate from strength). CL4 honestly states that a bifurcation driven by a continuous control parameter is out of reach in the CG family (Lauritzen's condition), and that only critical slowing and growing variance are visible. Against the field's standard operations: fictitious play (exogenous other), calibrated learning (randomised forecasts, not used), HKB (a fixed law, here learned on a slow layer).

### 5.5 One operation?
Yes: 2/2. (R) is a law of the box, ϑ_c a stalk group, P_c a read, (adapt) a null component. It removes one handler (level 2's fixed precision per epoch) and adds one exception.

### 5.6 Objections and repairs
- **CL4-S1 (C6 misapplies Fudenberg–Lanzani–Strack).** FLS's "any initial belief" result concerns an agent who believes the *outcome distribution is exogenous*, that is, independent of her action. The join's model is not that agent: her model includes his response to her act (CJ5's through-him effect). It books only his *slow change* as action-independent drift. *Repair:* restate C6 as follows. A model that treats the other's adaptation as action-independent drift is misspecified along an endogenous direction, so FLS's general result applies (only uniform Berk–Nash points are limits, and every uniformly strict one is reachable from *some* prior). Their "positive probability from any prior" strengthening does not apply. The core of C6, that exploration must not vanish (Fudenberg–Kreps), stands.
- **CL4-S2 (modelling the other as a learner of one's own kind is prior).** Sophisticated EWA, LOLA and M-FOS, and Nikolaidis et al.'s bounded-memory human adaptation. *Repair:* cite them, and narrow "what I believe is new" to items 1–4 of §5.3. Keep the sharpest difference, which CL4 already draws: (R) is used for belief and attribution, never optimised through.
- **CL4-m1 (C4's scope).** The parabola holds for one scalar speed per party. The join's speeds are per block (ε_H differs across blocks, and his q_c is a block too). With matrix speeds, the right condition is D-stability of the block-scaled Jacobian, not the parabola. *Repair:* state the parabola as the scalar-speed case and cite D-stability and Fiez–Ratliff for the general form.
- **CL4-m2 (C1(b) depends on the linearisation).** His precision is a function of Φ_c evaluated at her means of his fast state. With Φ evaluated at his actual latent state, P_c is random. CL4 states the linearisation. The "read, not a kind" count depends on it, which should be said beside the count.
- **CL4-m3.** Foster–Vohra is used correctly to say what C5 does *not* give (calibrated forecasts). Keep that honesty, and drop "read through Foster–Vohra and Foster–Young" as a description of C5's moments: they are CJ5's instrument moments, and the reading adds nothing formal.

---

## 6. CL5: the Stein tilt

### 6.1 Strongest form
Her model's misfit is one conjugate Gaussian block 𝔰 over the coefficients of a log-tilt of her own *running* predictive (a mixture), written by score matching against her model's score through a weighted Stein operator, with no normaliser anywhere. Its Stein innovations are martingale differences under her model for every test field, mixtures included (S1). From 𝔰 she reads:
- a learning weight, the world's learned score over hers. It is exactly Bayes in a Gaussian world and the IMQ form under Student-t tails.
- finite temperatures under any tails (S7).
- a structural test that bets on bounded weighted-Hyvärinen differences, valid with no tail condition (S4).

The join's log-loss test has *no* valid positive rate under polynomial tails (S3). Unnormalised (energy-based) edits become legal structure. CK3's atom is kept, because no functional of her own predictive sees an absorbed bias (S6(c)). Count 2/2 plus a currency seam.

### 6.2 Prior work
- **Sequential, anytime-valid comparison by bounded proper-score differences.** Choe and Ramdas, "Comparing sequential forecasters" (Operations Research 2024, record): e-processes for the average score difference of two forecasters, assuming bounded or predictably bounded score differentials, valid at stopping times, with no distributional assumption. Henzi and Ziegel (Biometrika 2022, prior reading) give e-values for forecast dominance. S4's skeleton is theirs: a bounded, proper score difference with predictable bets is a supermartingale under "the null forecaster is no worse".
- **Sequential Stein tests by betting.** Martinez-Taboada and Ramdas, "Sequential kernelized Stein discrepancy" (AISTATS 2025, record), build test martingales from Stein kernels evaluated at points, without assuming a uniformly bounded kernel. That is goodness of fit to one model, not comparison of two.
- **The learned weight.** m² = (ν + 1)/(ν + r²) is the classical IRLS/EM weight of Student-t regression with ν estimated (Lange, Little and Taylor 1989, prior reading), and the weight of variational Student-t Kalman filters with learned degrees of freedom (Ting, Theodorou and Schaal 2007; Agamennoni, Nieto and Nebot 2012; Roth et al. 2013, prior reading). WoLF fixes c. The t-filters learn it. CL5's route to the same weight (a score-matching tilt of her own predictive) is different, and the integration-by-parts term is not in the t-filters.
- **Conjugate online generalised Bayes with a DSM loss and an IMQ-type weight** is Altamirano, Briol and Knoblauch 2023, as CL5 cites.
- **Score matching of a correction to a base model** (tilted exponential families with a base measure) is standard in score-matching density estimation. What moves here is the base measure, every tick.

### 6.3 What survives
1. **Misfit as a conjugate score-matching tilt of the agent's own running mixture predictive,** whose innovations are exact martingale differences for that mixture. This also repairs a fault in CK3 (the Gaussian reading of a mixture innovation), which CL5 points out and I confirm.
2. **S3 with S4 inside the join:** a structural test with precedence nulls, a confidence-set nuisance and composite alternatives, using a weighted-Hyvärinen increment made bounded by a *predictable* weight cap. Choe–Ramdas compare two fixed forecasters on a bounded score. CL5 composes their device with Hyvärinen propriety to test **unnormalised** edits. That composition I found nowhere.
3. **The tilt edit:** energy-based emission corrections as legal, testable structure.
4. **The three-route division** of self-knowledge (shape by perceiving, proportions by remembering, bias by acting). It is a clean reading of S6, and the proportion blindness it inherits is Wenliang and Kanagawa's.

### 6.4 Expressivity
Against the join: tails, skew and joint tails per stream; bounded influence; finite temperatures; a valid test under heavy tails. Against the field's standard operation (a batch KSD test of a fixed model), it is a running self-check of a changing model, learned as a block that sets learning and commitment. Against predictive coding: a Student-t generative model gives the same weight by inference, while CL5 learns it from data and keeps it out of perception until a commit.

### 6.5 One operation?
Yes: 2/2. It replaces CK3's continuous part, the learning-copy loss and the test increment. It keeps the atom and adds one currency seam. If §7.3's split (log-loss increments for index edits) is adopted, a second, typed exception follows.

### 6.6 Objections and repairs
- **CL5-S1 (the test's device is prior).** Choe and Ramdas (bounded score differences, e-processes), Henzi and Ziegel, Martinez-Taboada and Ramdas (Stein by betting). *Repair:* cite them, and narrow item 3 of CL5's "new" list to the composition named in §6.3 item 2. Prop. S4's proof is unaffected.
- **CL5-S2 (the learned weight is the Student-t filter's weight).** *Repair:* cite Lange–Little–Taylor and the variational t-filters, and narrow item 2 to: the weight is read from a score-matching tilt of her own predictive, so it needs no t-likelihood, keeps the integration-by-parts correction (consistency under asymmetry, ablation row 5), and reaches the temperatures and the test through the same block.
- **CL5-m1 (S3's scope).** S3 bites only under misspecification. If the truth is a fixed member of the null, the log-loss test stays valid whatever its tails. CL5 says this in S4's well-specified case. It should also say it beside S3, so that CL6's Prop. T is read as limited, not refuted.
- **CL5-m2 (the currency seam is milder than stated).** E-values are unitless, so F, ρ and κ_er keep their meaning. What changes is the null's notion of "closer" (weighted Fisher instead of KL), and CL5 states that. Its consequence for the projection's error identity (K1, in nats) should be named: the commit and the projection can disagree on which structure is closest.
- **CL5-m3 (proportion blindness, repair named).** The perturbed-KSD repair (Liu, Duncan and Gandy 2023) with her own predict kernel as the invariant kernel is the field's repair. It would keep one increment and avoid §7.3's typed split. Name it as the preferred route for CM.

---

## 7. CL6: the join written once

### 7.1 Strongest form
Every round-CK settlement in one text, with an objection ledger against all three CK critiques, two derived results, and a final count:
- **Theorem R′:** the run's error recursion is uniform in time and in learned drift rates with no stored floor, because a block contracts its errors at exactly the rate it learns (Lemma G), and every evidence-driven error it receives is at most one tick's share (Lemma S).
- **The release in coupling form.**
- **The count:** 2 rules, 2 kinds, 17 named exceptions.

### 7.2 Prior work
- Theorem R′'s mechanism (a recursion ϑ_t ≤ (1 − 1/n)ϑ_{t−1} + u_t with n·u_t bounded stays bounded) is the standard averaging lemma of stochastic approximation: a 1/n step that also damps errors injected at 1/n (Robbins–Siegmund style; Kushner and Yin, prior reading). Its use here, with Lemma S's data-processing bound on the injection through a v-structure, is a placement. Lemma S's v-structure inequality is elementary and correctly proved.
- Everything else carries round CK's citations, now credited in the ledger and in §7, as CCK2 asked.

### 7.3 What survives
1. **The ledger itself:** every serious CK objection answered or repaired in one place, with no contradiction left except those this round's other designs open.
2. **Theorem R′'s corollary (ii):** need must stay off parameter rows *because* a fixed allowance does not scale with 1/n⁺. That turns CCK1's repair into a derived requirement.
3. **The release as a coupling bound** conditioned on the tape.
4. **The honest count** with every exception named.

### 7.4 Expressivity
Unchanged from round CK by design. Its §7 table is correct and now cites the critics' precedents. Its statement of the attention gap (no learned maps, no composition, no recall that feeds learning) is the one CL1 answers.

### 7.5 One operation?
2/2 with 17 exceptions. It meets CCK1's four conditions.

### 7.6 Objections and repairs
- **CL6-S1 (R′'s scope is the open loop, and exception 12 is not minor).**
  - CL4's C4(d) shows that with a learning other the slow flow is joint, and mean-held forgetting supplies no damping. R′ is uniform in her drift rates, not in the other's adaptation.
  - CL5's S3 shows that under polynomial tails the log-loss test (U*) has no valid rate. CL6's exception 12 ("heavier tails need a read 𝔪 does not learn") therefore removes the test's validity outright, rather than weakening it.

  *Repair:* state R′'s scope (exogenous world, or a learning other inside a region where C4's condition holds). Take CL5's increment for continuous emission edits, which retires exception 12.
- **CL6-S2 (eviction is labelled a commit but is a Lagrangian allocation).** §3.3's eviction has a price and a shadow price μ_𝒮, but no null and no false-commit error, so "a statistic crosses a price" is satisfied only formally. *Repair:* adopt CL2's single price (μ_𝒮 = CL2's μ_t restricted to the store), and either keep the final removal counted in rule 2 by convention or move it to rule 1 with CL2's argument. The count is 2/2 either way. State the convention once.
- **CL6-m1.** Cite the averaging lemma beside R′, and narrow its claim to the placement and corollary (ii).
- **CL6-m2.** Exception 7 (perception offline) can be narrowed by CL3 at no rule cost. Say so in the ledger's forward pointers.

---

## 8. Expressivity of the round against the standard operations, and whether CL1 closes the gap against attention

| Capability | Softmax attention (stacked) | MemN2N / TPR-RNN | SSMs (S4, Mamba) | Delta-rule / Kalman memories | Modern Hopfield | The join (CL6) | The join + CL1 |
|---|---|---|---|---|---|---|---|
| Learned query and key maps | yes, linear per layer, with nonlinear maps between layers | yes (embeddings) | input-selected gates | learned key and value projections | learned projections in Hopfield layers | metric only | **yes, affine per relation**; the key side is the stored belief itself |
| Learned value map | yes | yes | yes | yes | yes | scalar γ | **yes, matrix Γ_r** |
| Composition within a step | yes, depth × positions, nonlinear | yes, H hops, additive query | no (fixed-state recurrence) | linear hops compose into one map | iteration to a fixed point | no | **yes, H_max hops, one query per head**; nonlinear only through the configuration index |
| Induction-type "match, take the sequel" | two layers (Olsson et al.); one cannot (Sanford et al.) | with temporal encoding | no | no | sequence Hopfield variants | only by stickiness (k = 1) at a later tick | **yes, one tick, learned lags** |
| Uncertain queries scored by an expected kernel | no (probabilistic attention: partly) | no | no | Kalman variants: precision-weighted | no | yes | yes, per hop |
| Credit without backpropagation | no | no | no | partly (closed-form writes) | no | yes | **yes, over hop tuples** |
| Recall that feeds learning | yes (in context) | yes | n/a | yes | yes | no (R5 cut) | **no** |
| Parallel scale | yes | yes | yes | yes | yes | no | no |
| Knows which inputs it caused | no | no | no | no | no | partly (instrument) | partly; **CL3 adds the learned line** |
| Heavy-tailed robustness and a valid test | no | no | no | no | no | no (S3) | no; **CL5 adds it** |

**Verdict on CL1.** CL1 closes two of CCK2's three named gaps (learned maps, composition within a tick) **in the memory-network sense**: affine relations learned by conjugate Bayes, a bounded recurrent chain, and an induction-type sequel found within one tick, which neither MemN2N nor the join had with learned lags. It does not close them in the **transformer sense**:
- no nonlinear maps between hops;
- no per-position parallel composition;
- the third gap, recall that feeds learning, is untouched.

What CL1 adds that attention lacks is real: belief-valued queries, a posterior over the hop tuple scored by what follows, and composed recall that fades as the laws learn.

The cleanest remaining step is piecewise-affine relations conditioned on the configuration index. They add nonlinearity at no new rule and are the analogue of the MLP between attention layers.

---

## 9. Joins and special cases

### 9.1 How the six join
- **CL6 is the host.**
- **CL1** replaces CK5's `sample_recall_h` inside CL6's predict, so CL6's read is CL1 at H = 1 with the identity relation. Its relation blocks are class rec; removal from the store reaches every hop's domain through CL6's §3.3.
- **CL2** replaces CL6's projection criterion (R*) by its Lagrangian form with one dual (C1(b): CL6's constrained form is CL2 at the binding budget's dual), and gives CL6's μ_𝒮 one price shared with perception and blocks. CL2's (CAP) should be kept as a budget effect only (CL2-S3).
- **CL3** replaces CL6's static side typing κ by a learned, committed side, narrows exception 7, and adds the self-view sensor and the lift clause to the typing.
- **CL4** adds (R) as a stalk group of the fast layer and (adapt) to the commit's null.
- **CL5** replaces 𝔪's continuous part and the test's increment, and keeps the atom.

### 9.2 Special cases
- **CL6 ⊂ CL1** (H = 1, ℛ = {identity}, Γ = γI).
- **CL6's (R*) = CL2's (CODE)** at the binding budget's dual (CL2 C1(b)). CL6's eviction shadow price is CL2's μ_t restricted to the store.
- **CL6's learning and test ⊂ CL5** at m ≡ 1 with a single Gaussian predictive and location edits (CL5 S5).
- **CL6 ⊂ CL4** at adaptation gain zero (q_c's gain learned near 0).
- **CL6 ⊂ CL3** at the static typing with an innate lift and the population prior for the copy's face.
- **CL1's copy embedding, CL2's person code and CL3's copy emission** are three faces of the one rooted tie θ_c = θ_self + Δ̄ + Δ_c (finding 2).

### 9.3 Unity count, per design, with the join

| Design with the join | Write rules | Kinds of state | Exceptions added (relative to CL6's 17) |
|---|---|---|---|
| CL1 | 2 | 2 | none to the denotation; caps H_max, \|ℛ\|_max, K and the constant N |
| CL2 | 2 | 2 | CL2's five (base-layer growth, greedy encoding, convex hull, two duals, K4 shadows); eviction moves rule (a convention) |
| CL3 | 2 | 2 | E3 (errors in variables for û), E4 (Gauss–Newton); exception 7 narrowed |
| CL4 | 2 | 2 | one (first-order level-1 learner) |
| CL5 | 2 | 2 | one currency seam; exception 12 removed; a typed split only if §7.3 is chosen over the perturbed-KSD route |
| CL6 | 2 | 2 | (17) |
| **All six together** | **2** | **2** | roughly 17 − 1 (12) + 5 + 2 + 1 + 1, so about **25 named exceptions**, provided the four contradictions of finding 1 are settled |

The count holds. Its cost has moved into the exception list, which grows by about a third if every CL part enters. CM should keep the count and shrink the list.

---

## 10. Picks, strongest operations, and slots for round CM

**Most original: CL1.** Its V4 (a linear, prior-weighted first sweep is the exact Bayes marginal) is a mathematical identification the resonator papers do not state, which I checked in their texts. It is the only result this round that says something new about the *source* field, not only about the join. Its belief-valued, conjugately learned composition is new against MemN2N and TPR-RNN. CL4's (adapt) null is a close second.

**Boldest: CL2.** It rewrites the whole state as one code under one price, moves every exit from the store into rule 1 against the previous settlement, lets need choose the living sensor (moving coarse belief, against CK4's line), and claims to restore the floor CK1 removed. Two of those claims are wrong or redundant (CL2-S1, S3). The single price across kinds of state is the round's largest structural proposal.

**Strongest operations:**
- **The host: CL6.**
- **The strongest additions:**
  - **CL5's misfit block and test increment.** They remove a validity hole (S3) that the join cannot otherwise close.
  - **CL1's composed read.** It is the only answer to the attention gap.

  CL4's (adapt) null is the strongest small addition, because it keeps the commit valid against the one kind of world the brief is about, another learner.

**Slots for round CM (deepening; up to six):**

| Slot | Starts from | Task |
|---|---|---|
| CM1 | CL6 + CL1 | **The composed read in the join.** Restate V1 and V4 with their precedents (Furlong–Eliasmith; the named resonator variant; Hersche et al.). Add piecewise-affine relations conditioned on the configuration index (nonlinearity at no new rule). Give the chain's reliability per hop in high-probability form. Say whether composed recall may feed learning anywhere without breaking R5, or state the gap as final. Settle merges against offsets (CL1-m3). |
| CM2 | CL6 + CL5 | **One misfit block beyond the Gaussian family.** 𝔰 replaces 𝔪's continuous part, with the atom kept. One test increment: weighted Hyvärinen with the perturbed-KSD repair for proportions, in preference to a typed split. State S3 and S4 with their precedents (Choe–Ramdas; Martinez-Taboada–Ramdas; t-filters). State the consequence of the commit and the projection using different divergences. |
| CM3 | CL6 + CL2 | **One price.** CL2's μ_t as the dual of the projection and the store's shadow price. Eviction placed once, with the counting convention stated. Keep (CAP) as a budget effect only, with the load on uncapped evidence. Replace the WZ labels. Use Tanaka's multi-step program as the repair of greedy, irreversible drops on Gaussian atoms. Report both living-sensor rows. |
| CM4 | CL6 + CL4 | **The dyad in the join.** (adapt) in the null under CM2's increment. C4 restated as D-stability for block speeds. C6 restated after FLS (CL4-S1). The scope of Theorem R′ in closed loop, and whether a prior pull on means (C4(e)) is needed anywhere. The habit's spread as the condition for open exploration, with no value chosen. |
| CM5 | CL6 + CL3 | **Perception and the line learned by living.** The self-view, the retype edit and the lift clause in the join. ℓ_ext learned with the hardware value as a bound (CL3-S1). Watson's necessity index as a read. The correspondence result stated against Breazeal et al. and Boucenna et al. |
| CM6 | CL6 | **The join written once again, with the list shrunk.** Merge whichever of CM1–CM5 enter. Keep 2/2. Every exception named, and where possible removed (for example 12 by CM2, part of 7 by CM5). Theorem R′'s scope stated (CL6-S1). |

---

## 11. Sources checked this round

**Text:**
- Kent, Frady, Sommer and Olshausen, *Resonator networks outperform optimization methods at solving high-dimensional vector factorization*, arXiv 1906.11684 (full text, converted in /tmp/claude-0/ccl2/; searched for initialisation and probabilistic statements; §2 superposition passage; Appendix J marginalisation over bitflips).
- Frady, Kent, Olshausen and Sommer, *Resonator networks for factoring distributed representations of data structures*, arXiv 2007.03748 (ar5iv; initialisation x̂(0) = Σᵢxᵢ; clean-up as "a measure of confidence").

**Record (abstract, listing or search summary):**
- Furlong and Eliasmith, CogSci 2022 (compneuro.uwaterloo.ca page); Cognitive Neurodynamics 2023; AAAI 2023.
- Fudenberg, Lanzani and Strack, Econometrica 89(3), 2021 (abstract wording confirmed).
- Fiez and Ratliff, arXiv 2009.14820 (abstract).
- Choe and Ramdas, *Comparing sequential forecasters*, Operations Research 72(4), 2024 (arXiv 2110.00115).
- Martinez-Taboada and Ramdas, *Sequential kernelized Stein discrepancy*, AISTATS 2025 (PMLR 258).
- Stoytchev, *Self-detection in robots: a method based on detecting temporal contingencies*, Robotica 2011.
- Boucenna, Gaussier, Andry and Hafemeister, Int. J. Social Robotics 6, 2014.
- Arumugam and Van Roy, ICML 2021 (PMLR 139:373–382); arXiv 2110.13973; arXiv 2206.02072.
- Fulton, *Mechanics of linear quadratic Gaussian rational inattention tracking problems*, FEDS 2017-109.

**Prior reading, not re-checked:** Hersche et al. 2023 (Nature Machine Intelligence, NVSA); Olsson et al. 2022 (induction heads); Sanford, Hsu and Telgarsky 2024; Jebara, Kondor and Howard 2004; Girard et al. 2003; Gabbur, Bilkhu and Movellan 2021; Fan et al. 2020; Sims 2003; Maćkowiak and Wiederholt 2009; Tishby and Polani 2011; Ortega and Braun 2013; Genewein et al. 2015; Grau-Moya et al. 2019; Kulhavý and Zarrop 1993; Bates and Jacobs 2020; Gray 1972; Gold and Scassellati 2005, 2009; Watson 1994; Söderström and Stoica 1989; Ljung 1999; Breazeal, Buchsbaum, Gray, Gatenby and Blumberg 2005; Watanabe, Ogino and Asada 2007; Camerer, Ho and Chong 2002; Nikolaidis, Hsu and Srinivasa 2017; Enthoven and Arrow 1956; Arrow and McManus 1958; Chasnov et al. 2019; Henzi and Ziegel 2022; Lange, Little and Taylor 1989; Ting, Theodorou and Schaal 2007; Agamennoni, Nieto and Nebot 2012; Roth et al. 2013; Kushner and Yin.

---

## 12. For the operator

Nothing is put to you. Two facts are noted beside open places, for context only.
- **Erasing or overlaying:** CL2's one weight ω_er and CL6's one lever κ_er reach the same four retention paths in opposite parameterisations (weight vs threshold). Either keeps the question open; neither chooses.
- **Principle 3:** three designs (CL1, CL2 and CL3) independently root every other at her own term, at the levels of retrieval, coding and perception. CL3 finds that under the strict K4 readings the correspondence between her face and a human face can never be learned by living, only assumed or borrowed. That bears on Long-term goal S4 and is a fact, not a question.
