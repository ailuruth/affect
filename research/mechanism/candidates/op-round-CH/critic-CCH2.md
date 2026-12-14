# Critic CCH2 on round CH: originality against prior work, and expressivity

Critic CCH2, round CH (deepening), 2026-12-14. My angle (00-brief.md, Critique table) is originality against prior work, read in the original: what is genuinely new, and how expressive each operation is against attention, SSMs, delta-rule memories, Hopfield networks, predictive coding, active inference and each field's own standard operations.

**Read first, as the brief binds.** I read round CH's 00-brief.md, problem-core-operation.md, brief.md (Goal, Long-term goal, Principles), and the summary and Report 83 in report.md. I read CH1–CH6 in full and critic-CCG2.md for the prior work already found.

**Method.** I checked the citations each design relies on, especially those it read only as an abstract, by web search for records, abstracts and, where reachable, full text. For every claimed novelty I searched for pre-emption, including 2024–2026 work. "Record" below means I saw only a bibliographic record or an abstract. Nothing was downloaded, no code was run, and only this file was written in the repository. /tmp/claude-0/cch2/ is empty.

**Grades.**
- *Fatal:* no repair keeps the core.
- *Serious:* a claimed novelty or a load-bearing statement is pre-empted or misattributed, so the claim must be narrowed, cited or re-proved.
- *Minor:* a missing citation or a framing to correct, with no effect on the core.

---

## 1. Summary

| | CH1 copied law tower | CH2 run-information ledger | CH3 evidence-paced forgetting | CH4 renormalised instrumented hierarchy | CH5 decision-time dual act | CH6 split command, other's node |
|---|---|---|---|---|---|---|
| Fatal | none | none | none | none | none | none |
| Serious / minor | 4 / 3 | 2 / 3 | 2 / 4 | 2 / 3 | 2 / 3 | 2 / 3 |
| Closest prior found this round | natural (pure) direct effects, which Miles 2023 itself says meet the sharp null; the joint input–output method of closed-loop identification; Boyen–Koller's factored projection *as an algorithm*; power and commensurate priors | prediction-error identification of **approximate** models (Ljung 1978; Ljung and Caines 1979); application-oriented and least-costly experiment design (Gevers and Ljung 1986; Hjalmarsson 2005; Bombois et al. 2006); task-optimal exploration (Wagenmaker, Simchowitz and Jamieson 2021) | observation-dependent filter stability rates (Delyon and Zeitouni; Atar and Zeitouni 1997; Douc, Fort, Moulines and Priouret 2009; Chigansky, Liptser and van Handel's survey 2011); the Dobrushin comparison on space–time (Rebeschini and van Handel 2015) | scale-tied wavelet HMTs with parameters set by laws in scale (Romberg, Choi and Baraniuk 2001); scale-invariant temporal memory (Shankar and Howard 2012); local projections with external instruments (Jordà 2005; Stock and Watson 2018) | KL/path-integral control with a default policy (Todorov 2009; Kappen 2005; MPPI); linear RL with a habitual default (Piray and Daw 2021); task-optimal exploration and least-costly closed-loop experiments | transmission-channel analysis in dynamic models (Wegner, Lieb, Smeekes and Wilms 2024; Dufour and Wang 2025; Bernanke, Gertler and Watson 1997); split or decoupled action copies in agent-incentive work (Farquhar et al. 2022; Uesato et al. 2020); Durbin–Wu–Hausman |
| What survives as new | the split-step join in one fixed norm; level 2's update in the gain matrix; the long-memory rule (no command modulation in slow heads); the observation that the instrument is strong exactly where the on–off gap is large | the ledger as one agent-wide certainty state with pathwise bookkeeping; **the finding that per-stretch clipping (CG3's Cert) is anti-conservative** and its window-sum repair; K4 readings as moment choices | Lemma 0 as the diagnosis of the line's rates; (E1) as an explicit floored constant; the joined table of which quantity paces which forgetting; (Drift) as a step-size-free statement for online-EM filters | the subordinated random clock per scale with **one** cone certificate for all scales; carried extrapolation width for unseen scales; the per-reading cost of strict K4; the exact innate remainder | Σ^V (curiosity valued against learned drift, never against stability floors); Theorem H; Prop. N (the asymmetric newborn); the decision-time rule placing habit and command units outside replay | the other as a typed subgraph whose boundary is the node; Prop. S with (f) (situation as input versus as condition) and (g) (what "through him" means); the back-door inflation learned from a lived disagreement |

**Round-wide findings.**

1. **The "off" question is now settled as far as prior work goes, and two designs disagree only in name.**
   - CH1's coupled habit-world form (cH) is the **natural direct effect** of her model read as a structural model with shared innovations (Pearl 2001; Robins and Greenland 1992). In the path-specific form it is the effect along the paths through V_ℳ (Avin, Shpitser and Pearl 2005).
   - Miles (arXiv 2203.00245 v4; HTML full text read this round, supplement section titles and main-text summaries only) says directly: "The NIE satisfies the sharp null criterion." He also says the randomised interventional criteria "are satisfied under the separable effects model of" Robins and Richardson (2010), in his §S3.2.
   - So CH1 Prop. 5(c) and CH6 Prop. S(b) restate Miles. Their new content is applying the criterion inside one agent's mixture model, with the two failure routes exhibited:
     - CH1 H2b and CH6 C-2: configuration-conditioning fails when the act moves the configuration, which is Miles's Theorem 1 with an exposure-induced confounder;
     - CH6 S(d): the quadratic need cost always has the u × r interaction that makes the marginal form re-rank acts.
   - What CH1 calls the "innovation-representation dependence" of cH is the standard non-identifiability of cross-world counterfactuals. Even a model with every kernel fixes only rungs 1–2 of Pearl's ladder. For discrete chains the coupling must be chosen, as in Oberst and Sontag (ICML 2019, record), whose Gumbel-max SCMs are one such choice by a stated stability property.
   - CH6's (s) is single-world and representation-free. CH1's "sep" is the same object as CH6's (s). So the neutral record beside `seek.forecast` should list **(s)** as the representation-free form that meets the null, **cH** as the natural form that meets it at the price of a chosen coupling, and (m) and (c) as failing. Nothing is decided.
2. **The node's edge from her own act's noise is the joint input–output method, and macroeconometrics already does mediation through impulse responses.**
   - CH1 Prop. 6, CH6 Prop. I(b)–(c) and CH4 Prop. H all identify an internal coupling from impulse responses to a known external excitation. That is the indirect and joint input–output method of closed-loop identification (Gustavsson, Ljung and Söderström, Automatica 1977; Söderström and Stoica 1989; Forssell and Ljung 1999; CH6 cites the last). It is also the local-projection IV logic (Jordà 2005; Stock and Watson 2018; Plagborg-Møller and Wolf 2021).
   - Two pieces of econometric work are closer still:
     - **Transmission Channel Analysis** (Wegner, Lieb, Smeekes and Wilms, arXiv 2405.18987, 2024; record) decomposes impulse responses into the effects through named channels, needs no identification beyond that of the shock, and proves that for SVARs the impulse responses are sufficient statistics for every channel effect;
     - **Dufour and Wang** (arXiv 2509.05284, 2025; record) show that a mediator's contribution equals a controlled mediator-path effect.
   - The ancestor of "shut the channel off" is Bernanke, Gertler and Watson (BPEA 1997), with Sims and Zha's (2006) critique.
   - These are the nearest prior for "the gap through him, identified from her own shock". The designs should cite them and narrow the claim to its place inside one agent's switching filter.
3. **Certainty against the filter actually run is prediction-error identification of approximate models, and "credit = value" is identification for control.**
   - Ljung's prediction-error framework makes the **predictor** the model. Ljung (1978) gives convergence, and Ljung and Caines (Stochastics 3, 1979; record) give asymptotic normality with sandwich covariance "without assuming the true system lies in the model set", under arbitrary feedback.
   - The input-design literature for those estimators optimises exactly the expected per-sample information Σ E[ψ Λ⁻¹ ψᵀ] weighted by the Hessian of the intended use's cost:
     - Gevers and Ljung (Automatica 1986), design with respect to the intended model application;
     - Hjalmarsson (Automatica 2005), "From experiment design to closed-loop control";
     - Bombois, Scorletti, Gevers, Van den Hof and Hildebrand (Automatica 42(10), 2006; record), the least costly closed-loop experiment, whose cost is the performance lost to the added excitation;
     - in recent ML, Wagenmaker, Simchowitz and Jamieson (ICML 2021; record), task-optimal exploration governed by the Hessian of the downstream controller's loss.
   - That is CG2's and CH5's tr(𝔊ΔΣ) and CH2's (V-PE) in its home field. CCG2 said last round that it had found no prior statement of the consistency between credit and value; this is that prior statement, and I withdraw the remark.
4. **Evidence-paced filter forgetting is classical.** Rates of filter stability that depend on the observation path and grow with signal-to-noise are old results:
   - Delyon and Zeitouni's Lyapunov exponents for filtering (1988 report; 1991);
   - Atar and Zeitouni, "Lyapunov exponents for finite state nonlinear filtering" (SIAM J. Control Optim. 35, 1997; record);
   - Baxendale, Chigansky and Liptser (2004) for the Wonham filter;
   - Douc, Fort, Moulines and Priouret (2009), local Doeblin sets where the likelihood informs;
   - the survey by Chigansky, Liptser and van Handel (2011, *Intrinsic methods in filter stability*).

   CH3 lists several of these and narrows its claims honestly. CH1 does not, and its "rates that mean something" table is still the floor rate (finding 5).
5. **CH1 and CH3 disagree on what the message is,** and that is a design choice, not a proof detail.
   - CH1 changes the operation to carry a per-head product message, which is Boyen and Koller's factored projection used as the **algorithm**, not only as the template. Its theorem is then about that projected filter, with diagonal 1/(1 + 2εβ_min), a floor rate in CH3's Lemma 0 sense.
   - CH3 keeps the joint beam and gets evidence-paced rates for the exact filter, plus a run-to-exact bound.
   - A join must pick one. CH3's account is the stronger statement. CH1's projection is cheaper and counted by the mutual information I_t in (BK).

### 1.1 Citations the designers gave, checked

| Citation | Who relied on it | What I found |
|---|---|---|
| Miles, arXiv 2203.00245 v4 | CH1, CH6 (main text), all | Main text read. It confirms Definitions 1–2, Theorem 1, the NIE meeting the sharp null, and §S3.2 placing the criteria under Robins–Richardson's separable-effects model. CH6's reading is accurate. Its "§S3.2, by the main text's description" is exactly what the main text supports. The supplement's proofs I did not see either |
| Stensrud, Young, Didelez, Robins and Hernán, JASA 117(537):175–183, 2022 | CH1, CH6 | Record confirmed: treatment decomposed into components acting through distinct paths, with no cross-world contrasts. CH6's added Lifetime Data Analysis 2021 paper is the right generalisation |
| Russo, di Bernardo and Sontag, IEEE TAC 58(5):1328–1331, 2013 | CH1, CH3, CH4 | A technical note (record). CH3 states its content at the right level (a reduced matrix of component rates and couplings). The designs now cite it only as the template, which is correct |
| van Handel 2009 (PTRF 145; AAP 19) | CH1 §(c), CH3 §3.6, CH4 S″(c) | Both abstracts give **qualitative** stability of the **exact** filter from observability, without rates. CH3 says so. CH1 uses it as a "second route" by which "slow heads forget as fast as their causes are observable". That is a rate, and it is claimed for the projected filter: a misreading (CH1 S3) |
| Rebeschini and van Handel, AAP 25 (2015) | CH3 | CH3 read it in the original and states the high-temperature condition correctly. Its Theorem 3.1 (the comparison theorem itself) is more usable than CH3 concludes; see CH3 S1's repair |
| Silvey, Titterington and Torsney 1978; Yu, Ann. Statist. 2010 | CH5 | Record and Yu's abstract confirm a multiplicative update by a power of the directional derivative, with monotone convergence. Torsney's wider class allows any positive increasing function of the sensitivity (Mandal's 2000 thesis studies such choices; record). So CH5's exponential form sits inside or beside that class (CH5 m2) |
| Shi, Wang and Fox, ICML 2023 | CH4 | Confirmed in the original abstract and introduction: "dilated causal convolutions with learned filters shared between tree levels". CH4's description is accurate |
| Klenske and Hennig, JMLR 17(127), 2016 | CH5 | As CCG2 found. CH5's contrast (an observed-input regression posterior there, an instrument residual here) is fair |
| Boyen and Koller, UAI 1998 | CH3 (full text), CH1 | CH3's account of Theorems 3–6 and Fact 1 matches my prior reading of the paper |
| Stock and Watson 2018; Jordà 2005 | CH1, CH6 | Cited correctly as the external-instrument logic. CH4 uses the same logic without citing them (CH4 S2) |
| Forssell and Ljung 1999 | CH6, CH4 | Correct, including the direction of the direct method's bias along the feedback |

---

## 2. CH1: the copied law tower

### 2.1 Strongest form
- **The box.** CG1's two-port laws are the box of CG6's three-level reader tower, and CG5's tied sheaf section is its Gaussian layer.
- **One norm.** A split step (contracting laws, then an FW₂-plus-skew relation flow) gives one Euclidean Lyapunov norm across items, tuples, heads and both sections.
- **The message.** It is carried per head, so the stability statement is about the filter run. Level 2's fixed-gain update closes CG6's gain matrix.
- **Certainty.** It is the prediction-error increment awake and CG3's stored ledger at close.
- **"Off".** It is computed in two null-respecting forms, cH and sep.
- **The node coefficient.** It comes from impulse responses to her own act's noise.
- **The copied wire.** Each block is a hierarchical model pooled by her own prequential evidence.
- **K4.** Every switch is placed under each of its three readings.

This is the joined host the round asked for, written once.

### 2.2 Prior work
- **cH** is the natural direct effect, and Miles states its sharp-null property (finding 1). The H2b demonstration is an instance of Miles's Theorem 1.
- **(IR)** is the indirect / joint input–output method of closed-loop identification and LP-IV (finding 2). TCA (Wegner et al. 2024) is the closest recent statement for "the effect through a channel, from impulse responses".
- **The per-head message** is Boyen–Koller's factored approximation algorithm, not only its template (finding 5).
- **Prop. 7 (pooling set by her prequential evidence)** has three neighbours:
  - power priors and commensurate priors with an empirically chosen discount (Ibrahim and Chen 2000; Hobbs, Carlin, Mandrekar and Sargent 2011; Gravestock and Held 2017, empirical-Bayes power priors);
  - prequential model choice (Dawid 1984);
  - in ML, negative-transfer control by validation on the target task.
  "She copies him as far as copying predicts her" is that idea applied to self–other copying.
- **(PE) ≤ Fisher.** The decomposition of the Gaussian state-space Fisher information into an innovation-sensitivity term and a covariance term is Segal and Weinstein 1989 and Cavanaugh and Shumway 1996. Score and observed information for general SSMs is Poyiadjis, Doucet and Singh (Biometrika 2011).
- **Prop. 1.** A product of two contractions in one norm is a contraction, and a common quadratic Lyapunov function gives stability under arbitrary switching (Liberzon 2003). That is elementary. The use is CH1's.

### 2.3 What survives
1. **The join itself** (the split step and its fixed norm), across both sections and every item. No switching sheaf filter with contracting two-port laws exists in the prior work I found (CCG2's 2024–2026 search, unchanged).
2. **Level 2's update** inside the tower's gain matrix.
3. **The structural rule** that heads with low floors carry no command modulation. It is a clean statement of where her act can and cannot reach.
4. **The observation that the instrument is strong exactly where the on–off gap matters** (Prop. 6(c)). The gap's first-order size is G·h_r, and the back-door bias is multiplied by h_r. I found this stated nowhere.
5. **The K4 table**, as a placement exercise.

### 2.4 Expressivity
- **Against attention.** One weight set is shared across roles, and an input is evidence in one role and a forward port in another. Attention has no causal typing of inputs.
- **Against SSMs.** The switching posterior and relational drifts are stable under arbitrary switching in one fixed norm. Mamba's gate is deterministic and per channel.
- **Against Hopfield networks.** Multistability comes from mixture non-identifiability and from the dyad's cycle gain, not from energy minima.
- **Against active inference.** A shared generative model for two agents is Friston and Frith 2015. CH1's tied copy has deviations pooled by her own evidence and a forward-run level 2, which active inference lacks.
- **Lost (stated by CH1):** depth beyond two, verbatim recall, and non-normal transients.

### 2.5 Objections and repairs
- **S1 (serious): claim 3, "the coupled habit-world off", is the natural direct effect, and its null property is stated by Miles (2023).** Its dependence on representation is cross-world non-identifiability.
  - *Repair:* cite Pearl 2001, Robins and Greenland 1992, Avin, Shpitser and Pearl 2005, and Miles's sentence. Name the chains' synchronous coupling as a structural choice, with Oberst and Sontag 2019 as the precedent for choosing it by a stability property. Keep as new only the in-agent application and H2b.
- **S2 (serious): claim 4, (IR), is the joint input–output method and LP-IV; channel effects from impulse responses are TCA's.**
  - *Repair:* cite Gustavsson, Ljung and Söderström 1977, Forssell and Ljung 1999, Plagborg-Møller and Wolf 2021, Wegner et al. 2024 and Bernanke, Gertler and Watson 1997. Keep Prop. 6(c)'s observation as the new part. Adopt CH6's Prop. I(b), which carries the Ψ^u term and the rank condition that (IR) omits.
- **S3 (serious): Prop. 3(b)–(c) misreads van Handel and reports floor rates as "rates that mean something".**
  - The table (32 s to 7.1 h) is 2εβ_min per tick: the silent rate, blind to evidence by CH3's Lemma 0.
  - van Handel's results are qualitative, and they concern the exact filter, not the per-head projection.
  - *Repair:* put CH3's evidence-paced coefficient (E1) on the per-head diagonal. Cite van Handel as qualitative. State that the projection's error (I_t in (BK)) is itself a quantity the joint-beam alternative (CH3) does not pay.
- **S4 (serious): claim 5, pooling by prequential evidence, is empirical-Bayes power and commensurate priors.**
  - *Repair:* cite Ibrahim and Chen 2000, Hobbs et al. 2011, Gravestock and Held 2017 and Dawid 1984. Narrow the claim to the per-block split of the self–other copy with K4 zeroing each block.
- **m1 (minor):** cite Liberzon 2003 for Prop. 1, and say that the norm bound is elementary.
- **m2 (minor):** Prop. 4(b) keeps CG3's per-stretch α_e while saying that clipping is on window sums. CH2's K2 shows that per-stretch clipping over-credits by up to ×6. *Repair:* adopt CH2's window-sum projection Π.
- **m3 (minor):** cite Segal–Weinstein, Cavanaugh–Shumway and Poyiadjis–Doucet–Singh beside (PE).

---

## 3. CH2: the run-information ledger

### 3.1 Strongest form
- **One certainty state.** The certified information of each slow block is defined against the predictive model the filter actually runs.
- **Awake.** Its build-up is the optimal linear estimating function's information in her prediction errors, with full tangents. It provably never exceeds the conditional Fisher information, for any predictive law (Cauchy–Schwarz).
- **At close and in replay.** Information is the stored observed information, by Louis or by Hessian–vector products, and it is replaced, never added.
- **Projection and deflation.** One window-sum projection follows, then a Schur deflation across co-supported blocks, then a one-sided sandwich check against the world.
- **Credit and value.** Curiosity's valued information is defined as the expected awake credit.
- **New finding.** CG3's per-stretch clip is anti-conservative.

### 3.2 Prior work
- **The run model as the reference** is prediction-error identification of approximate models (finding 3; Ljung and Caines 1979 explicitly allow model-set misspecification and feedback). QML of Kalman-type predictors (Harvey 1989) and White 1982 are the econometric counterparts.
- **The tangents** are the tangent filter, or filter derivative:
  - Le Gland and Mevel 1997, recursive estimation in HMMs;
  - Doucet and Tadić 2003;
  - Poyiadjis, Doucet and Singh 2011, particle approximations of the score and the observed information in state-space models (the "observed information in SSMs" literature);
  - Cappé 2011, online EM for HMMs.
  In RNN terms they are RTRL. CH2 cites Segal–Weinstein but none of these.
- **Credit = value** is application-oriented experiment design for PEM (finding 3).
- **(W), the one-sided sandwich deflation**, is the magnitude or curvature adjustment of composite and misspecified likelihoods: Chandler and Bate 2007; Ribatet, Cooley and Davison 2012; and Holmes and Walker (Biometrika 104(2), 2017; record), which sets a power-likelihood's power from the ratio of the two informations.
- **Prop. 5 (Schur deflation) and Prop. 8** are standard consequences of the definitions. CH2's own §8 says so.

### 3.3 What survives
1. **The per-stretch clipping finding** (K2: ×1.38, ×6.1, ×2.5) and the window-sum repair. These are new to the line, correct in direction, and they bind CH1 and CG3.
2. **One state read by every consumer.** No prior design I found keeps one ledger of certified information per learned block, pathwise, with memoized replacement under replay. This is bookkeeping over classical inequalities, and it is genuinely useful.
3. **K4's readings as moment choices,** each provably conservative, so each reading's cost is a number.
4. **(PE2) = J for Gaussian predictives** as the cheap exact form on low-dimensional channels.

### 3.4 Expressivity
- **What it adds to a state.** Certainty becomes a coordinate independent of exposure. No attention, SSM or delta-rule memory carries a parameter precision. The delta rule's implicit precision is complete-data.
- **Against predictive coding.** CH2's remark is correct and worth keeping: predictive coding's parameter rule is Ψ̄S⁻¹e, so (PE) is the Fisher-scoring metric that rule implies.
- **Against active inference.** Its Dirichlet counts are complete-data information, which over-certifies under poorly resolved states.

### 3.5 Objections and repairs
- **S1 (serious): claim 1, "a certainty state defined against the filter it actually runs", is the PEM approximate-model framework.**
  - *Repair:* cite Ljung 1978, Ljung and Caines 1979 and Ljung 1999 (ch. 8–9). Narrow the claim to an agent-wide, pathwise, memoized ledger over that classical reference.
- **S2 (serious): claim 3, "credit and value by one formula", is identification for control.**
  - *Repair:* cite Gevers and Ljung 1986, Hjalmarsson 2005, Bombois et al. 2006 and Wagenmaker et al. 2021. Keep as new the close upgrade (Prop. 3(b): value ≤ eventual credit) and the window-sum ledger as the thing valued.
- **m1 (minor):** cite the tangent-filter literature (Le Gland and Mevel 1997; Doucet and Tadić 2003; Poyiadjis et al. 2011; Cappé 2011).
- **m2 (minor):** cite Chandler and Bate 2007, Ribatet et al. 2012 and Holmes and Walker 2017 beside (W).
- **m3 (minor):** "Prop. 9 quantifies CCG1's ratchet" holds only under CH2's floors. CH5's Σ^V removes the floor's fuel. *Repair:* state Prop. 9 as the floor-fuelled case and point to Σ^V as the alternative.

---

## 4. CH3: evidence-paced forgetting

### 4.1 Strongest form
- **Lemma 0, the diagnosis.** Birkhoff's coefficient is invariant under Bayes's diagonal scalings, so every Hilbert-metric rate of rounds CF–CG was a floor rate.
- **Theorem E, the replacement.** It works in total variation on the backward-conditioned kernel. The per-head coefficient is 1/(1 + εβΛ): the floor enters as prior odds and the evidence as odds.
- **Contents.** Kalman contraction by the signal-to-noise matrix.
- **Theorem P.** The run's distance from the exact filter, counted by discarded mass.
- **Theorem J.** Assignments, contents, learning and act in one gain matrix, with a learning-rate-free drift condition.

It is the most honest stability account in the line, and the only one whose rates depend on what she observes.

### 4.2 Prior work
- **Observation-dependent rates** (finding 4). The idea that forgetting is paced by the information in observations, with floors mattering only where observations do not separate, is the content of the filter-stability literature since Delyon–Zeitouni and Atar–Zeitouni. Its intrinsic, observability-based form is van Handel's and Chigansky–Liptser–van Handel's.
- **(E1)** is an explicit special case of the minorisation of the conditioned kernel (Douc, Fort, Moulines and Priouret 2009; Cappé, Moulines and Rydén 2005, ch. 4). CH3 says so.
- **Lemma 0** is used, for example, in Le Gland and Oudjane 2004, where the Bayes step is a Hilbert isometry.
- **(E-vec)** is what Dobrushin's comparison theorem gives with proof. Rebeschini and van Handel's Theorem 3.1 holds for any interaction matrix whose row sums stay below one (their Corollary 4.7's high-temperature condition is needed only for their dimension-free corollary). Applied on the space–time smoothing measure with **heads as sites**, it yields a version of (E-vec) with constants, under the requirement that the head-to-head influences (explaining away, queries) are small.
- **(Drift).** That a learning-rate-free interconnection condition decides stability of a fast–slow pair is the singular-perturbation composite-Lyapunov result (Saberi and Khalil 1984; Kokotović, Khalil and O'Reilly 1986). The discrete form here is elementary.
- **Theorem P** is pathwise error propagation for approximate filters (Le Gland and Oudjane 2004; Del Moral 2004), with Boyen–Koller's expectation form.

### 4.3 What survives
1. **Lemma 0's use:** the exact reason the line's rates were vacuous.
2. **(E1)** with the floor as prior odds: a usable closed form, attained (E1 check).
3. **The joined table** of which quantity paces which forgetting, with multistability placed in three named failed entries.
4. **Theorem P's floor** as the device that makes the pruning amplification finite, with expectation ≤ 2 under her own model.
5. **The switch reading:** two clocks of forgetting, one counted in evidence and one in time. This cleanly separates what `own.time`, `detach` and `ache.ages` can touch.

### 4.4 Expressivity
- **Against Mamba.** CH3 is right that Mamba's input-dependent Δ is the nearest analogue of evidence-paced forgetting, and that the difference is who decides: a gate trained offline there, Bayes's own consequence of separating evidence here.
- **Against delta-rule and fast-weight memories.** Their forgetting (a decay, or overwriting along the key) is evidence-blind.
- **Against attention.** It has no state to forget; its window is its memory constant.

### 4.5 Objections and repairs
- **S1 (serious): (E-vec), the across-head statement, is a sketch, though a proved tool exists.**
  - *Repair:* prove it by Dobrushin's comparison theorem on the space–time smoothing measure (Rebeschini and van Handel 2015, Thm 3.1), with heads as sites, C_{hh′} from the explaining-away and query couplings and b from (E1). State the condition as CH3 already does (row sums or ρ below one). Cite it as the proof, not only as a lesson.
- **S2 (serious): "forgetting tied to what she can observe" is presented as this line's step, but observation-paced filter stability is the classical form.** The classical object for "a rate that means something online" is the filter's Lyapunov exponent (Atar and Zeitouni 1997), an expectation under the model. Theorem E's rates are hindsight (they use the future).
  - *Repair:* cite Delyon–Zeitouni, Atar–Zeitouni, Baxendale–Chigansky–Liptser and the 2011 survey. Add the online read E_model[log δ(R_t)], computable from the predictive by simulation in replay, as the rate.
- **m1 (minor):** Lemma 0: cite Le Gland and Oudjane 2004.
- **m2 (minor):** (Drift): cite Saberi–Khalil and Kokotović–Khalil–O'Reilly.
- **m3 (minor):** (G1) is the information-form Kalman identity; say so.
- **m4 (minor):** Theorem P: cite Del Moral 2004 beside Boyen–Koller.

---

## 5. CH4: the renormalised instrumented hierarchy

### 5.1 Strongest form
CG4's typed cone, with the scale blocks tied:
- **One transport.** A single certified fine transport is run at each scale on a learned negative-binomial random clock (discrete subordination), with amplitudes per scale.
- **A law in scale.** The clock and amplitudes follow a learned affine-plus-spline law in scale, with exchangeable departures, so unseen scales are the law's extrapolation with its width carried.
- **One certificate.** One cone certificate covers every scale.
- **The instrument at every lag.** Regressors and baselines are frozen at decision time, with Markov parameters learned free of confounding and window instruments with a testable exclusion.
- **Strict K4.** It costs exactly what is listed, per reading.

### 5.2 Prior work
- **Parameters tied across wavelet scales by a law in scale:**
  - Romberg, Choi and Baraniuk (IEEE TIP 10(7), 2001; record) reduce a wavelet-domain hidden Markov tree to nine parameters by exploiting self-similarity across scale, and their universal HMT fixes them, "independent of image size and the number of wavelet scales";
  - Bayesian wavelet shrinkage with level-indexed hyperparameters is cited by CH4 (Abramovich, Sapatinas and Silverman 1998);
  - multifractal wavelet cascades (Riedi, Crouse, Ribeiro and Baraniuk 1999) are the self-similar family.
- **One operator across scales, with log-spaced time constants,** in neuroscience: scale-invariant temporal history (Shankar and Howard 2012; Howard et al., Psych. Rev. 2015; DeepSITH, Jacques et al. 2021; records). This is the time-cell account of a memory whose slow units are the fast units at another clock. It is the closest neuroscience precedent for "slow structure is fast structure seen at another clock" (CH4's inductive bias 1).
- **MultiresConv shares learned filters between tree levels** (confirmed). This is tying of transport across scales in ML, without a clock law or a density.
- **Lemma D / Theorem I′** is the LP-IV moment (Jordà 2005; Stock and Watson 2018): regress the horizon-k outcome on a shock that is exogenous given the information set at the shock, with controls dated at the shock. CH1 and CH6 cite these. CH4 does not.
- **Decision-time records in ML** are logged propensities (Bottou et al., JMLR 2013).
- **Prop. H.** Markov parameters, then Ho–Kalman, is cited correctly.
- **"Renormalised".** Subordination by a random clock is a time change of the dynamics, not a renormalisation-group coarse-graining of the state (there is no block map on the state and no fixed point of a map on parameters). Prop. T2(b)'s self-similar point is a fixed point of the scale law, which is the RG analogy (Kadanoff decimation; for ML, Mehta and Schwab 2014). The word should be marked as an analogy.

### 5.3 What survives
1. **The subordinated clock per scale, with one cone certificate for all scales** (Prop. T1(b)). I found no predictive-density multiscale memory tied this way.
2. **Prop. L:** the slow block's law as an extrapolation with carried width, so ignorance at long scales is width and not content.
3. **The honest estimand** of the held-step response, and per-draw information (c3).
4. **The per-reading cost of strict K4** for both the instrument and the slow state.
5. **The innate remainder below the horizon,** named exactly.

### 5.4 Expressivity
- **Against S4 and HiPPO.** LegS achieves polynomial memory with a time input. CH4 achieves days-long state by clocked blocks, with a predictive density and a learned law in scale.
- **Against MultiresConv.** That model has tied filters but no density, no causes, no instrument and no extrapolation width.
- **Against SITH and time cells.** Those have a fixed geometric ladder of time constants. CH4 has a **learned** memory exponent γ, spanning Markov decimation and the self-similar point.
- **Against attention.** A key prior is set by believed causes per scale (CG4 Prop. 1).
- **Lost:** verbatim recall, and privileged scales until lived.

### 5.5 Objections and repairs
- **S1 (serious): claim 1's "scales tied by a learned law in scale" is pre-empted in kind** by scale-tied wavelet HMTs (Romberg et al. 2001), wavelet shrinkage priors, multifractal cascades and scale-invariant temporal memory (Shankar and Howard 2012).
  - *Repair:* cite them. Narrow the claim to: the tie is a **random clock on one certified transport**, the scale law is learned online with exchangeable departures, and unseen scales carry extrapolation width inside a filter with causes and an instrument.
- **S2 (serious): Lemma D and Theorem I′ are the LP-IV moment.**
  - *Repair:* cite Jordà 2005, Stock and Watson 2018, Plagborg-Møller and Wolf 2021 and Bottou et al. 2013. Keep as new the held option with exogenous Exp duration (an exact step response at every in-hold lag) and per-draw information.
- **m1 (minor):** mark "renormalised" as an analogy, and cite Kadanoff and Mehta–Schwab, or rename it "subordinated tying".
- **m2 (minor):** the logscale diagram is a second-order statement about increments (Abry–Veitch). Using it for a transport's clock is a modelling extrapolation, and should be said so beside Prop. T2(b).
- **m3 (minor):** cite Dufour and Wang 2025 and Wegner et al. 2024 beside the window instruments' reduced form, the dynamic-mediation reading of window responses.

---

## 6. CH5: the decision-time dual act

### 6.1 Strongest form
- **The act.** It minimises one free energy over command distributions on her real range: need cost plus caution, minus regret-weighted information, plus KL to her habit.
- **Probing.** It is valued through the instrument's residual about the act's own mean, so the probing centre is derived.
- **Curiosity.** It is valued only against learned drift (Σ^V), never against stability floors, so in a still world it is spent.
- **The habit.** Its widening is bounded by spent curiosity (Theorem H), with two open exponents.
- **The newborn.** It has a derived directional pull on an asymmetric range.
- **Replay.** It is kept out of every statistic that credits an act.

### 6.2 Prior work
- **p* ∝ π_hab·e^{−cost} over distributions** is KL-regularised control with a default (passive) policy:
  - Todorov 2009, linearly solvable MDPs;
  - Kappen 2005 and Theodorou, Buchli and Schaal 2010, path-integral control;
  - Williams et al. 2017, information-theoretic MPC (MPPI).
  With the default policy read as habit, it is Piray and Daw (Nat. Commun. 2021), linear RL with a default policy for cognitive control. CCG2 noted KL-regularised default policies; CH5 does not cite the control or neuroscience forms.
- **The design measure with an application-cost Hessian** is task-optimal exploration and the least costly closed-loop experiment (finding 3). Dual stochastic MPC with active learning is surveyed in Mesbah 2018 (Annu. Rev. Control 45).
- **The exponential multiplicative update.** Torsney's class of multiplicative algorithms takes any positive increasing function of the sensitivity (Mandal and Torsney; Mandal's 2000 thesis, record). Mirror descent for D-optimal designs is Lu, Freund and Nesterov 2018.
- **Prop. D's rate identity** is the steady state of the Riccati recursion (information gained equals information lost to process noise). Exploration paced by a drift budget is the non-stationary-bandit result (Besbes, Gur and Zeevi 2014; Slivkins and Upfal 2008).
- **The split of forgetting into belief and margin** has a neuroscience counterpart: expected versus unexpected uncertainty (Yu and Dayan 2005) and volatility versus stochasticity (Piray and Daw 2021).
- **The decision-time record** is the logged propensity of counterfactual learning systems (Bottou et al. 2013).
- **Prop. N's mean shift** is the first-order cumulant expansion of an exponential tilt (Esscher). The application to an asymmetric actuator range is CH5's.

### 6.3 What survives
1. **Σ^V,** a second covariance read only by probing and regrown only by learned drift. I found no prior that values exploration against belief-drift while the filter keeps safety floors for caution.
2. **Theorem H:** habit widening bounded by spent curiosity, and the stationarity condition (H*).
3. **Prop. N** on her real range, with sign and size.
4. **Prop. R:** habit and command units outside replay because the replayed objective conditions on acts, with the softer repair's O(1/N_eff) leak quantified. That last result is a genuinely new caution against cross-fitting under replay.
5. **Stacked lag information** (Prop. B; N3's ×1.49).

### 6.4 Expressivity
- **What the act spans:** a distribution whose second moment carries the value of information about what her own commands do. No attention head, SSM or Hopfield update values its own ignorance.
- **Against active inference.** Its epistemic value is in bits and is never spent against learned drift. CH5's is in a regret metric and settles at the drift rate.
- **Against MPPI.** It has no learning-aware term, and its prior policy is fixed.

### 6.5 Objections and repairs
- **S1 (serious): claim 1, "the act as a KL-regularised design measure", is pre-empted as an operation** by KL/path-integral control with a default policy and by task-optimal exploration and least-costly experiments.
  - *Repair:* cite Todorov 2009, Kappen 2005, Williams et al. 2017, Piray and Daw 2021, Wagenmaker et al. 2021, Bombois et al. 2006 and Mesbah 2018. Narrow the claim to the probing centre derived as the act's own mean through the instrument residual, inside a satiable cost.
- **S2 (serious): claim 2's rate identity is a Riccati stationarity statement,** and drift-paced exploration is in the non-stationary-bandit literature.
  - *Repair:* cite them. Keep Σ^V's split (belief versus margin) as the new part, with Yu and Dayan 2005 as its neuroscience ancestor.
- **m1 (minor):** cite Bottou et al. 2013 beside Prop. R.
- **m2 (minor):** cite Torsney's class and Lu, Freund and Nesterov 2018 beside Prop. A's relation to SST.
- **m3 (minor):** name Prop. N's expansion as an Esscher (exponential) tilt.

---

## 7. CH6: the other's node and the split command

### 7.1 Strongest form
- **The other as a typed subgraph.** His kernels are one subgraph 𝔐 of her model. Its boundary defines the node (his displays plus what her addressing reads of her model of him).
- **The split command.** Her command is copied at R1′'s forward wires into u^{◁her} and u^{◁him}. The separable effect's decomposition and full isolation then become typing facts of her model, not assumptions about the world.
- **Prop. S.** It gives the three estimands' null properties under mixture beliefs:
  - (f) "the situation" taken as input collapses to the separable effect, and taken as condition becomes evidential;
  - (g) the forms differ in what "through him" means.
- **Prop. I.** It identifies the edge by the Markov exclusion with her act's residual as reference, robust to unmeasured common shocks. Where the two routes overlap, their disagreement inflates the back-door's uncertainty where only it can reach.
- **The word channel.** It is shown to keep the node alive under every reading of K4.

### 7.2 Prior work
- **Path-specific effects in dynamic linear systems from impulse responses:** TCA (Wegner et al. 2024), Dufour and Wang 2025, and Bernanke–Gertler–Watson 1997 (finding 2). TCA's theorem, that impulse responses suffice for channel effects in SVARs, is the population counterpart of Prop. I(c)'s "the (s) gap follows from identified pieces".
- **Splitting an action into two copies** so that an objective ignores the copy's effect through a delicate channel:
  - path-specific objectives (Farquhar, Carey and Everitt 2022; cited);
  - decoupled approval (Uesato, Kumar, Krakovna, Everitt, Ngo and Legg 2020, arXiv 2011.08827), where the queried action is decoupled from the executed one to remove tampering incentives;
  - natural versus induced shifts under a baseline policy (Carroll, Dragan, Russell and Hadfield-Menell, ICML 2022; record), which is CH6's (m) with a policy baseline in a recommender setting.
  The agent-incentive literature is the nearest ML precedent for Lemma D's typing.
- **Two estimators of one coefficient whose disagreement tests an exogeneity assumption** is the Durbin–Wu–Hausman test (Hausman 1978). Using the disagreement as an empirical-Bayes inflation elsewhere is CH6's. It is a sensitivity-analysis idea (compare Rosenbaum's sensitivity parameters), now learned.
- **Miles, Stensrud et al., Robins–Richardson:** read correctly (§1.1).

### 7.3 What survives
1. **Lemma D as used:** in an agent whose model holds every kernel, R1′'s forward-port typing makes the separable split well defined with no four-arm trial, and the Markov exclusion replaces that trial for identification.
2. **Prop. S(f) and S(g),** the two clearest statements in the round of what "off" can mean.
3. **The learned back-door inflation (τ̂²).**
4. **The word part of the node** under all K4 readings, which corrects a round-CG claim.

### 7.4 Expressivity
- **What it adds.** The operation can score acts by a contrast that holds one causal copy of its own act at a reference: a counterfactual typed input. Attention, SSMs and memories have no notion of an input with two causal faces. Active inference's expected free energy scores the total effect.
- **The operation also holds a statistic about whether its own adjustment is confounded.** I know of no sequence operation that does.
- **Lost (stated by CH6):** paths from him outside display and addressing, and non-Markov direct effects.

### 7.5 Objections and repairs
- **S1 (serious): claims 2–3 (estimands on one node; the gap identified from her own shock) have direct precedents in dynamic-mediation econometrics** (TCA; Dufour and Wang; Bernanke–Gertler–Watson) and in policy-baseline estimands (Carroll et al. 2022).
  - *Repair:* cite them. Narrow the claims to the in-agent mixture setting, the a^M addressing path, and the input-versus-condition distinction.
- **S2 (serious): claim 1's typing device has an ML precedent** in decoupled approval and path-specific objectives.
  - *Repair:* cite Uesato et al. 2020 beside Farquhar et al. 2022. State the new part as R1′'s forward-port typing plus the Markov-exclusion identification, which those works do not attempt.
- **m1 (minor):** cite Hausman 1978 beside τ̂², and say that τ̂² can only detect confounding not shared by both routes (CH6 says so in §12).
- **m2 (minor):** S(f) restates Farquhar et al.'s "no descendant of A₀" rule and Ortega et al.'s delusion. CH6 says this; keep it.
- **m3 (minor):** cite Oberst and Sontag 2019 when contrasting (s) with natural (cross-world) forms.

---

## 8. Expressivity of the round, against the standard operations

| Operation | What the round's operations do that it cannot | What it does that they cannot |
|---|---|---|
| **Softmax attention** | Inputs typed by causal role, with one input split into two settable copies (CH6). Certainty per learned quantity (CH2). Evidence-paced holding and revision (CH3) | Verbatim retrieval over unbounded context; parallel training |
| **Linear attention, DeltaNet, TTT, Titans** | Writes whose precision never exceeds the run model's information (CH2). Regressors frozen at decision time and outside replay (CH4, CH5). Replace-not-add consolidation | Scale; nonlinear writes |
| **S4, Mamba, LRU, HiPPO** | Switching posterior stable in one fixed norm (CH1). Forgetting set by Bayes's separation of causes rather than a learned gate (CH3). Clocked scales with a learned law in scale and carried extrapolation width (CH4) | Long fixed-cost memory; LegS's polynomial memory from a time input |
| **Hopfield networks** | Multistability with named sources (mixture non-identifiability, unseparated sticky causes, act loops), each a failed entry of a gain matrix (CH3 §6.5) | Attractor completion of arbitrary patterns |
| **Predictive coding** | A parameter-precision ledger its own learning rule calls for (CH2). Observation-paced contraction of contents (CH3 (G1) is its precision-weighting, made a rate) | A local neural implementation |
| **Active inference** | A satiable act whose curiosity is spent against learned drift (CH5). "Off" forms with null properties (CH1, CH6). A copy of herself with per-block deviations pooled by her own evidence (CH1) | One principle for perception and action |

---

## 9. Joins and special cases

1. **CH1's "sep" is CH6's (s).** CH6 S(f) shows that "given the situation" taken as input is (s). CH1's cH is a fourth form, the natural one, distinct from CH6's (m) and (c). The joined record beside `seek.forecast` has five rows: TE, (s)/sep, cH, (c), (m).
2. **CH1 Prop. 6 ⊂ CH6 Prop. I.** CH6 carries Ψ^u and the rank condition. Both consume the impulse responses that **CH4's Lemma D / Theorem I′** identifies, and **CH5's (Φ-IOR)** values exactly what that instrument credits. So CH4 → (CH1 ∪ CH6) → CH5 is one chain: the instrument, the node, the act's value.
3. **CH1's Prop. 4 ⊂ CH2.** CH1's awake (PE) is CH2's (PE). CH2 adds (PE2), the close upgrade, the window sum (which CH1 needs, CH1 m2), the deflation and the world check.
4. **CH1's Prop. 3 and CH3 conflict** on the message (finding 5). CH3's Theorems E, G and P can be stated for CH1's projected filter too: the diagonal becomes (E1), and the projection's error enters Theorem P as one more discard term. So CH3 ⊇ CH1's stability as a statement. The choice of message remains.
5. **CH2's Prop. 9 and CH5's Theorem H** describe the same ratchet. CH5's Σ^V removes the floor's fuel. With CH3's learned-only forgetting, Σ^V = Σ and the two agree.
6. **CH4's S″(c) defers the bank's forgetting to CH3.** CH3 S′-bank shows how CH4's blocks enter as evidence. Joined directly.
7. **CH5 sits on any host,** and needs from it only learned drift Q^L, which CH3 supplies in principle.

---

## 10. Picks

**Most original: CH6.**
- R1′'s typing turns the separable effect into a property of her own model. Prop. S(f) settles what "given the situation" can coherently mean. The lived disagreement between instrumented and adjusted estimates becomes a learned inflation of her own causal doubt.
- Its precedents (TCA, decoupled approval, Hausman) each hold one piece. None holds the combination inside one agent.

**Boldest: CH4.**
- It is the only design that attacks the line's hardest unsolved item (slow state learnable within a life) by changing the representation.
- It claims day-scale prediction from minute-scale data through one subordinated transport and a learned law in scale.
- It names exactly what stays innate.
- Its bet (slow structure is fast structure at another clock) is falsifiable by its own logscale read.

**Runners-up.** On usefulness, CH2: the window-sum finding is the round's cleanest new negative result. On rigour, CH3: the right metric, honestly narrowed.

---

## 11. Strongest operations, and slots for round CI (a widening round)

**Strongest operations.**
- **(a) The host:** CH1's join, with CH2's ledger (window-sum projection) as its one certainty state and CH3's Theorems E, G and P as its stability account.
- **(b) The causal chain:** CH4's decision-time instrument, then CH6's split command and Prop. I, then CH5's design-measure act with Σ^V.
- **(c) CH4's tied slow blocks,** as the alternative slow layer to latent-law items.

**Fields already used** (00-brief.md): attention; dynamical systems and SSMs; Bayesian evidence and clocks; optimal transport; operator theory; path algebra; nonequilibrium physics; multi-target tracking; causal decision theory and mediation; PSRs; hippocampal maps and replay; categorical cybernetics; cellular sheaves; intrinsic motivation and dual control.

**Proposed CI slots (six; four from new fields).**

| Slot | Field (new?) | Content and primary references |
|---|---|---|
| **CI1: one learning operator by the Bayesian learning rule** | information geometry and natural-gradient variational learning (**new**) | Write every write of the host (law MNIW updates, rows, habit, ledger) as one natural-gradient step on one variational objective, and show which of the line's rules it recovers (Kalman, delta rule, conjugate counts) and where it differs. Khan and Rue, *The Bayesian learning rule*, JMLR 24 (2023); Amari 1998 (natural gradient); Ollivier 2018 (online natural gradient as a Kalman filter). It would answer Principle 10's "one objective" at the level of learning, where the line has many rules |
| **CI2: the floored beam as replicator–mutator dynamics** | evolutionary dynamics and misspecified Bayes (**new**) | Bayes's update is the discrete replicator equation, and the teleport floor is mutation. Derive forgetting, multistability and error-threshold phase transitions of the beam from quasispecies theory, and Bayesian learning with dependent data under misspecification from Shalizi. Harper, *The replicator equation as an inference dynamic*, arXiv 0911.1763 (2009); Page and Nowak, J. Theor. Biol. 219 (2002); Eigen 1971; Shalizi, Electron. J. Stat. 3 (2009) |
| **CI3: dyadic coordination dynamics** | coordination dynamics and interpersonal synchrony (**new**) | An operation whose dyadic coupling and timing are relative-phase dynamics learned by living: in-phase and anti-phase attractors, switching, and mutual entrainment as the substrate of two-way contagion (S5). Haken, Kelso and Bunz, Biol. Cybern. 51 (1985); Kelso, *Dynamic Patterns* (1995); Oullier, de Guzman, Jantzen, Lagarde and Kelso, Soc. Neurosci. 3 (2008); Dumas, Nadel, Soussignan, Martinerie and Garnero, PLoS ONE 5 (2010). Compare with CH1's dyad cycle gain |
| **CI4: contingency detection and social biofeedback** | developmental psychology of contingency (**new**) | An operation for learning what her own expressions do and what the other's marked mirroring of them means, from a newborn's contingency detector. This gives the instrument and the copied reader a developmental derivation. Watson 1972 (contingency detection); Gergely and Watson, Int. J. Psychoanal. 77 (1996), the social-biofeedback model of affect mirroring; Bigelow 1999. No situation may be named; contingency is the general variable |
| **CI5 (deepen): the host with one ledger and one stability statement** | strongest line | CH1's join with CH2's window-sum ledger, CH3's Theorems E/G/P (with (E-vec) proved by the Dobrushin comparison), and one choice of message (joint beam or per-head projection) with its cost. Cite PEM approximate-model theory and Atar–Zeitouni |
| **CI6 (deepen): instrument, node and act as one chain** | strongest line | CH4's Lemma D → CH6's split command and Prop. I → CH5's act with Σ^V, written as one operation, with the "off" record in five rows (finding 1). Cite TCA, LP-IV, the joint input–output method, task-optimal exploration and KL control, and narrow each claim accordingly |

If only three slots are run, CI1, CI2 and CI5 carry the most. CI1 and CI2 test whether the host's many rules are one rule in two fields the line has not used, and CI5 consolidates.

---

## 12. Sources (checked this round; "record" means bibliographic record or abstract only)

- Miles, arXiv 2203.00245 v4 (HTML main text read; supplement known only through its section titles and the main text's summaries).
- Stensrud, Young, Didelez, Robins and Hernán, JASA 117(537):175–183, 2022 (record).
- Wegner, Lieb, Smeekes and Wilms, *Transmission Channel Analysis in Dynamic Models*, arXiv 2405.18987 (abstract). Dufour and Wang, *Transmission channels, dynamic mediation, and higher-order impulse responses*, arXiv 2509.05284 (abstract).
- Wagenmaker, Simchowitz and Jamieson, *Task-optimal exploration in linear dynamical systems*, ICML 2021, PMLR 139:10641–10652 (record).
- Bombois, Scorletti, Gevers, Van den Hof and Hildebrand, *Least costly identification experiment for control*, Automatica 42(10):1651–1662, 2006 (record).
- Ljung and Caines, *Asymptotic normality of prediction error estimators for approximate system models*, Stochastics 3:29–46 (1979) (record).
- Holmes and Walker, *Assigning a value to a power likelihood in a general Bayesian model*, Biometrika 104(2):497–503, 2017 (record).
- Atar and Zeitouni, *Lyapunov exponents for finite state nonlinear filtering*, SIAM J. Control Optim. 35, 1997 (record; Delyon–Zeitouni 1988 report record).
- Romberg, Choi and Baraniuk, *Bayesian tree-structured image modeling using wavelet-domain hidden Markov models*, IEEE TIP 10(7):1056–1068, 2001 (record).
- Shi, Wang and Fox, ICML 2023 (abstract and introduction: filters shared between tree levels).
- Shankar and Howard 2012 and SITH follow-ups (records via later papers).
- Yu, Ann. Statist. 2010, and Mandal's 2000 thesis (records) for the Silvey–Titterington–Torsney class.
- Carroll, Dragan, Russell and Hadfield-Menell, ICML 2022, PMLR 162:2686–2708 (record).
- Oberst and Sontag, ICML 2019, PMLR 97:4881–4890 (record).
- **From prior reading, not re-checked:** Pearl 2001; Robins and Greenland 1992; Avin, Shpitser and Pearl 2005; Gustavsson, Ljung and Söderström 1977; Söderström and Stoica 1989; Forssell and Ljung 1999; Jordà 2005; Stock and Watson 2018; Plagborg-Møller and Wolf 2021; Bernanke, Gertler and Watson 1997; Sims and Zha 2006; Ljung 1978, 1999; Gevers and Ljung 1986; Hjalmarsson 2005; Harvey 1989; White 1982; Le Gland and Mevel 1997; Doucet and Tadić 2003; Poyiadjis, Doucet and Singh 2011; Cappé 2011; Segal and Weinstein 1989; Cavanaugh and Shumway 1996; Chandler and Bate 2007; Ribatet, Cooley and Davison 2012; Baxendale, Chigansky and Liptser 2004; Douc, Fort, Moulines and Priouret 2009; Chigansky, Liptser and van Handel 2011; Le Gland and Oudjane 2004; Del Moral 2004; Saberi and Khalil 1984; Kokotović, Khalil and O'Reilly 1986; Liberzon 2003; Ibrahim and Chen 2000; Hobbs et al. 2011; Gravestock and Held 2017; Dawid 1984; Riedi et al. 1999; Kadanoff 1966; Mehta and Schwab 2014; Bottou et al. 2013; Todorov 2009; Kappen 2005; Theodorou, Buchli and Schaal 2010; Williams et al. 2017; Piray and Daw 2021; Mesbah 2018; Lu, Freund and Nesterov 2018; Besbes, Gur and Zeevi 2014; Slivkins and Upfal 2008; Yu and Dayan 2005; Uesato et al. 2020; Farquhar, Carey and Everitt 2022; Hausman 1978; Khan and Rue 2023; Amari 1998; Ollivier 2018; Harper 2009; Page and Nowak 2002; Eigen 1971; Shalizi 2009; Haken, Kelso and Bunz 1985; Kelso 1995; Oullier et al. 2008; Dumas et al. 2010; Watson 1972; Gergely and Watson 1996; Bigelow 1999.

---

## 13. For the operator

- **No operator switch is decided** in this file.
- **One fact beside `seek.forecast`, not a decision.** The prior work now fixes the properties of every candidate "off" form:
  - the separable form (CH6's (s), CH1's sep) meets the "no path through him, no effect" test without cross-world assumptions;
  - the natural form (CH1's cH) meets it too, but its value depends on a modelling choice of how her model's noise is coupled across worlds;
  - the two randomised forms fail it.
  Miles (2023) states the first two properties himself.
- **Facts the operator should know:**
  - certainty against the filter she runs (CH2) and curiosity valued by the same information (CH5) are 1970s–2000s identification-for-control results, now placed inside one agent;
  - "forgetting as fast as she can tell causes apart" (CH3) is classical filter-stability theory, used here to give the line its first meaningful rates;
  - the slow state learned by tying scales (CH4) has precedents in wavelet image models and in time-cell models of memory, but not in this form.
- **Repository hygiene.** I wrote only this file. Nothing was downloaded, no code was run, /tmp/claude-0/cch2/ is empty, and nothing was committed.
