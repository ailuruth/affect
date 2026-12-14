# Critic CCP2 on round CP: originality against prior work, and expressivity

Critic CCP2, round CP (deepening), 2026-12-14. My angle (00-brief.md, Critique table): originality against prior work, read in the original (ML, neuroscience, physics, mathematics). For each design I ask what is genuinely new, which claims must be narrowed or credited, and how expressive the operation is against attention, SSMs, delta-rule and fast-weight memories, memory networks, Hopfield networks, predictive coding and active inference, and its own field's standard operation.

## Summary table

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| CP1 the join written once with round CO's parts | 1 | 4 | no |
| CP2 censored conditioning on calibrated cells | 2 | 3 | no |
| CP3 the identified lived chart | 2 | 3 | no |
| CP4 one upward port, three rows | 2 | 3 | no |
| CP5 the mirror slot | 2 | 3 | no |
| CP6 slow scales of the join, corrected | 3 | 2 | no |

**Most original: CP4. Boldest: CP5.** (Seconds: CP5 for originality; CP3 for boldness.)

**Read, as the brief binds:** round CP's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md and constraints.md §1–3 (K4, K4b, K7, K9, K13 with the 2026-12-01 annotations; IS-9 as carried); report.md (the summary, Report 91, the open-questions list). Round CO: CO6 (the host) by its summary, objects and count; critic-CCO2.md in full (my predecessor); critic-CCO1.md §§1–2 (Z1–Z8), 9–11; critic-CCO3.md's summary and CP slots. CP1–CP6 in full.

**Repository searched before calling anything uncredited.** Already in this search's record and relevant here: Ortega et al. 2021 (rounds CE, CO); model collapse (Shumailov et al., *Nature* 2024, credited to CN2 by critic-CCN2); Berger and Boos's confidence-set nuisance and universal inference (CK2, critic-CCK2); Roeder et al.'s linear identifiability (CL3); West and Harrison's DLM discounting (CC1, critic-CCC2, CK1), but not their multi-process models or monitoring; Raileanu et al.'s self-other modelling (is-v2 round A critics); Kilner, Friston and Frith (notes, CH1); **CH1's Prop. 7, the copied wire with γ_hab, "his expressions written into her repertoire", pooled by her own evidence** (round CH). Not found anywhere in the record: Harrison and Stevens 1976 (multi-process models), Gordon and Smith 1990, Rao, Shon and Meltzoff, Buchholz et al. 2023, Kivva et al. 2022, Kunin et al. 2021 outside a screening note.

**Method and source status.** "Record": abstract, listing or search summary, this session. "Text": the passage itself, this session. "Prior reading": not re-checked. **Checks.** One short script, /tmp/claude-0/ccp2/check.py (output check.out), evaluates three closed forms on fixed numbers: Q1, the sensitivity of a two-basin chain's stationary law to a kernel change against its exit probability; Q2, the mean and variance of two unbiased forms of the port's recall-row weight; Q3, the censored ray mean against a Huber clip. None is a model of her. No dataset or code was downloaded.

**Grades.** Fatal: no repair keeps the core. Serious (S): a claimed novelty or a load-bearing statement is pre-empted or misread; two designs contradict each other; or a reading changes what the design delivers. Minor (m): a missing credit or a framing to correct, with no effect on the core.

---

## 1. Round-wide findings

1. **Every CP design enters the join at 2 write rules and 2 kinds of state** (§8.3). Exceptions stay at 8 when folded; with every clause apart, CP1's 13 plus at most three more (CP4's summable-recall condition, CP5's switching and small-gain conditions, CP2's long-run intake booking).
2. **Three pre-emptions are in this search's own record and were not caught.**
   - **CP5's core**, the habit learned from his emissions through her own body by pooling in one copy hierarchy, has a precedent in **CH1 Prop. 7** (γ_hab, "his expressions written into her repertoire", Principle 3's copy, the correspondence problem solved by her own anatomy, a dyadic small-gain term). CP5 goes further, but does not cite it.
   - **CP3's composite null over charts** is the **Berger–Boos confidence-set nuisance** of universal inference, credited in round CK.
   - **The tape clause on every coordinate (CP1) and CP6's class N1** are the one-agent case of **model collapse** and of the Pólya urn, credited to CN2 by critic-CCN2.
3. **Two outside pre-emptions are sharp.**
   - **CP2's source-typed tails** (outliers rejected against level shifts followed, chosen by persistence) are **Harrison and Stevens's multi-process dynamic linear models** (JRSS-B 1976; record), with transient and level-change classes as scale-inflated observation and system noise, and West and Harrison's monitoring by sequential Bayes factors.
   - **CP3's step I1** (two charts with equal likelihood under a Gaussian location family with varying means are affine) is **linear identifiability**: iVAE with sufficient statistic T(z) = z and the past as auxiliary, Roeder, Metz and Kingma 2021 (in record), and Buchholz et al. 2023 (record: identification of the nonlinear mixing up to an invertible linear map from Gaussian latents across interventions).
4. **Two load-bearing statements fail as written, and each repair strengthens its design.**
   - **CP4's argument for a mixture of reads** ("a query shift is nonlinear in the weight, so no likelihood ratio can correct it") is wrong for CP1's form, which weights the hop's output, not its query. Both are exact in mean. The real advantage of CP4's form is variance: it is the control-variate version (Q2: variance 1.6 against 7.6).
   - **CP4's Prop. I** claims a controlled direct effect of her words, "with his reply as the mediator", identified because his latent m_c is "in the filter". A filtered latent is not an observed confounder; the mediator–outcome confounding through m_c is unmeasured, so only the total effect is identified by her own randomisation.
5. **New contradictions and seams between designs.**
   - (a) **CP1 against CP2: ignorability of the coarsening at B_in < ∞.** CP1's level reads p⁰'s raw PIT (with a posterior draw J′); at B_in < ∞ the living copy does not observe it, so by CP2's Lemma M CP1's Prop. CB(a) ("exact Bayes, so martingales") fails for the living copy there. CP2's ring index repairs CP1.
   - (b) **CP1 against CP5: the habit.** CP1 freezes it (U3 unmet) and keeps ϑ_N by a self-normalised batch estimator with O(1/M) bias; CP5 gives it a living source and keeps ϑ_N by a one-sample difference that is unbiased and needs no batch. CP5's (N) dominates CP1's (H).
   - (c) **CP5 against CP6: the neutral taxonomy is not exhaustive.** CP6 says neutral directions have "exactly three sources" (N1 self-referential, N2 symmetric, N3 data-free). CP5's L2(a) gives a fourth: at loop gain κ = 1 two learners each learning only from the other carry a neutral, diffusing convention. It is neither N1 (no block learns from its own draws) nor N2 nor N3.
   - (d) **CP1 against CP3: the floor's form.** CP1 declares a bin (dequantisation) likelihood at the sensor's resolution; CP3 a Gaussian floor pushed through the chart's Jacobian. Both cure manifold overfitting; the join needs one, and CP3's identification uses deconvolution, which is stated for additive noise.
6. **What is genuinely new this round** is concentrated in two places: CP4's production ratio, one cancellation that nulls her own signals as evidence, removes need from a first-moment row by an exact weight, and makes her signals ignorable; and CP5's self slot, which turns Principle 3's inversion into a learning rule with her own draws typed out. CP1, CP2, CP3 and CP6 are deepenings whose new content is mostly correct placement, as their slots ask.

---

## 2. CP1: the join written once with round CO's parts

### 2.1 Strongest form
CO6 with every round-CO part in place and every CO serious objection answered. One tick: chart at a declared resolution, censoring by one need-free coarsening, gates from p⁰, a two-row word port (garbling F, likelihood-weighted recall R into the next prior only), the act exact on continuous coordinates and by the restricted h-transform on timing with its plug-in bias bounded by concavity, and no block with a site observing its own draw. Five forced statements, of which two are sharp: one coarsening map for all copies and configurations (the CCO1/CCO2 per-J event is not one event in observation space), and open windows as Prop. W's bad windows. Count 2/2, 8 folded, 13 apart, U3 named honestly.

### 2.2 Prior work
- **Censoring.** Heitjan and Rubin 1991 and the Tobit Kalman filter are credited. Lewis, MacEachern and Lee 2021 (restricted-likelihood Bayes) and Miller and Dunson 2019 are credited by CP2, not CP1.
- **Theorem S′.** Forgetting of the initial condition under a Doeblin condition is filter stability (Atar–Zeitouni; Chigansky; van Handel 2009; Rebeschini–van Handel), in this search's record since round CI. CP1 cites only CO6.
- **The tape clause.** "A site whose expected score is zero carries zero information and adds only noise" is the one-agent Bayesian form of model collapse and of the Pólya urn (Shumailov et al. 2024; credited to CN2 by critic-CCN2), and the habit scoring its own draws is neutral drift (Wright–Fisher; Kimura).
- **The tilt site (H).** A self-normalised reweighting of habit draws by acceptance weights, distilled into the habit, is reward-weighted regression and the E-step of KL-regularised policy iteration (Peters and Schaal 2007; Abdolmaleki et al. 2018, MPO; prior reading; MPO is in this search's record).
- **(MSS)** and the concave plug-in bound are credited (Costa–Fragoso–Marques). The downward bias of a minimum of estimated costs is the optimiser's curse (Smith and Winkler 2006; prior reading).

### 2.3 What survives as new
One need-free coarsening shared by every exact copy; open windows identified with Prop. W's bad windows; the recall row confined to q⁻_{t+1} with the stopped-sequence weight; the count with every clause apart. These are correct settlements, appropriate to the slot.

### 2.4 Expressivity
Against attention, SSMs and memories, CP1's table is now framed as CCO2 asked (what the state exposes, not which analysis applies) and is right. Its own limit is U3: at the reference row her manner is the population's.

### 2.5 Objections and repairs
- **CP1-S1 (serious; seam with CP2): Prop. CB(a) fails for the living copy at B_in < ∞.** CP1 drives α^c by p⁰'s PIT on the raw innovation at a posterior draw J′. At B_in < ∞ the living copy conditions on a garbling y, not on o, so the next partition depends on information it never conditioned on. Heitjan–Rubin's ignorability then does not apply on the living copy's filtration (CP2's Lemma M).
  *Repair:* take CP2's ring index as the calibration statistic and put it in every copy's observation. J′ is withdrawn, and Prop. CB(a) holds on every copy at every B_in.
- **CP1-m1:** credit filter stability (van Handel and others, in record) for Theorem S′, and model collapse and neutral drift for the tape clause's rationale.
- **CP1-m2:** the tilt estimator (H) is reward-weighted regression with an O(1/M) self-normalisation bias, and it needs a dedicated batch. CP5's (N), accepted draw minus first proposal, is unbiased, needs no batch and is identically zero at satiation. *Repair:* adopt (N).
- **CP1-m3: row R as written is high-variance.** "That hop's contribution to the predicted mean is multiplied by L_t" weights the baseline recall too. CP4's form weights only the word-driven shift and is the control-variate version, equally unbiased (Q2: means 4.99 and 5.01 against 5.00; variances 7.6 and 1.6). *Repair:* weight the shift V[b + A^w f] − V[b], not V[b + A^w f].
- **CP1-m4:** Prop. CB(g)'s "Masreliez–Martin is no longer a case" overstates. Beyond the cap the censored mean moves along the ray by E[R | R > ϱ], a Huber clip at ϱ shifted by about 1/ϱ (Q3: 3.135 against 2.84 at the reference cap). *Repair:* say the mean map is a Huber ψ-filter to O(1/ϱ); the difference from Masreliez–Martin is exact weights and covariances and the calibrated cap.

### 2.6 One operation?
Yes. 2 rules, 2 kinds; 8 folded, 13 apart.

---

## 3. CP2: censored conditioning on calibrated cells

### 3.1 Strongest form
Every exact copy receives each group's observation as a point inside a calibrated cap, or as a ray cell beyond it, and conditions exactly. So weights and means are martingales under switching with no symmetry assumption (Prop. 1). The partition is read from p⁰'s predictive, and the ring index is observed by every copy (Lemma M), which is the gap CP2 finds in CO4 and in the critics' repair. Other results:
- one extreme moves belief by at most the world's tail quantile in model units plus ζ (Prop. 2(c)); the cap is a budget of nats (Prop. 2(d));
- an open stretch lasts at most ⌈1/α*⌉ ticks (Prop. 3(c));
- ACI's telescoping gives Prop. W's sliding-window condition on every path (Prop. 4);
- after a commit, tails are scale configurations typed by source (sensor: the datum is rejected; transition: the latent follows), chosen by a persistence cell; the same operation runs on durations, with hyperexponential tails.

Its credit list (Tobit KF, Lewis–MacEachern–Lee, Miller–Dunson, Heitjan–Rubin, Dawid, O'Hagan–Pericchi, Fox, Feldmann–Whitt, adaptive clipping, gating) is the best of the round.

### 3.2 Prior work
- **The typed tail (§3.3–3.4, novelty item 4).** Harrison and Stevens, "Bayesian forecasting", JRSS-B 38 (1976) (record): multi-process models, mixtures of DLMs whose components include an outlier (transient) class with inflated observation variance and level- and slope-change classes with inflated system variance. The posterior over classes decides, from the following observations, whether a far point was an outlier or a change. West and Harrison's monitoring and intervention (sequential Bayes factors against a heavy-tailed alternative) and Gordon and Smith 1990 (multi-process KF for outliers against level shifts in biomedical series) are the same structure (prior reading). CP2's "one filter in which the outlier/change distinction is learned by evidence" and its persistence cell are this model and its monitoring statistic, committed at a fixed price.
- **Lemma M (novelty item 1).** A data-collection mechanism that depends only on observed data is ignorable: Rubin 1976, and the sequential form in Gelman et al.'s *Bayesian Data Analysis* (ignorable designs) and in monotone/sequential coarsening at random (Gill, van der Laan and Robins 1997) (prior reading). Its converse, which CP2 states (a partition chosen by a statistic the copy did not observe is not ignorable), is the same theory.
- **Prop. 2(d)**, KL(q⁺ ‖ q⁻) ≤ −log P(cell), is the standard cost of conditioning on an event. **Prop. 4** is Gibbs–Candès's own telescoping proof applied to windows.

### 3.3 What survives as new
- Exact Bayes on a **self-chosen**, ACI-calibrated coarsening in a switching filter, with the design condition that every copy observes the statistic that chose its partition. The finding that CO4 and the CO critics' repair violate it is new and useful.
- The cap read as a nats budget equal to the rarity the calibration memory certifies.
- ACI's any-sequence identity as a deterministic sliding-window condition for a stream error bound.
- Harrison–Stevens's two classes as committed, anytime-valid edits with censoring kept as a model-free outer layer at every stage.
- The duration form for the timing race.

### 3.4 Expressivity
CP2's §9.1 is right that no standard operation bounds an input's effect by its calibrated rarity under the receiving model while staying exact Bayes, and that a delta rule or SSM update inherits Props. 1–4 by placing (CEN) in its observation model. The behavioural reach is narrower than "not a clip", though. Before a commit, the mean map beyond the cap is a Huber clip shifted by about 1/ϱ (Q3). What censoring adds over a ψ-filter is exact weights and covariances, and so the martingale, not a different influence shape.

### 3.5 Objections and repairs
- **CP2-S1 (serious): novelty item 4 is pre-empted** by Harrison and Stevens's multi-process DLMs and West and Harrison's monitoring (also Gordon and Smith 1990).
  *Repair:* credit them. Narrow the claim to the commit of the class structure by e-processes at a fixed price, the persistence cell as a finite-cell form of the monitor's Bayes factor, censoring as the outer layer before and after the commit, and the duration form. State that the post-commit model is a class II multi-process model.
- **CP2-S2 (serious): Lemma M, stated as novelty item 1, is ignorability of adaptive designs and sequential CAR.**
  *Repair:* credit Rubin 1976, sequential CAR (Gill, van der Laan and Robins 1997) and the BDA treatment. Keep as new the finding that CO4's posterior-draw PIT and the per-J critics' cell violate it, and the ring index as the minimal statistic that restores it.
- **CP2-m1:** say beside Prop. 2 that the pre-commit mean map is a Huber ψ to O(1/ϱ) (Q3), so the behavioural difference from Masreliez–Martin is in weights and covariances.
- **CP2-m2:** credit the KL-of-conditioning bound and Prop. 4's telescoping to their sources; they are tools, correctly used.
- **CP2-m3:** restricted-likelihood Bayes (credited) conditions on a fixed insufficient statistic, so its posterior is exact for that statistic. CP2's statistic is history-dependent. Say that Lemma M is exactly the condition under which Lewis et al.'s exactness carries over sequentially.

### 3.6 One operation?
Yes. 2/2; 8 (9 if the intake booking is counted apart).

---

## 4. CP3: the identified lived chart

### 4.1 Strongest form
- A coupling-flow chart per channel group, a block conditioned by the tick's own predictive with a declared Gaussian floor pushed through the Jacobian. The site is then bounded below on every channel (Prop. W; manifold overfitting cured without a fitted constant).
- Identification in three steps that use the tick's own law: I1 affine from Gaussian predictives with varying means and any covariance, the residual separated fibrewise; I2 the white innovation from lag covariances (Ho–Kalman); I3 signed permutation and scale from committed precision splits, with unsplit coordinates forming **profile classes** carrying O(k).
- The residual is typed unidentified and nothing is stored there. Graph and chart are tested jointly by a composite null over the chart's credible set, with removal at the same price; sparsity is demoted to an explicit late edit. Only another party's productions are sites.
- Prop. S: weakly identified directions wander by the same zero-drift, non-decaying-gain mechanism as the habit.

### 4.2 Prior work
- **I1 (novelty item 1, first half).** With the past as auxiliary and the Gaussian sufficient statistic T(z) = z, iVAE's theorem (Khemakhem et al. 2020) gives identification up to an affine map. The non-factorial (full-covariance) case is the linear-identifiability result for conditional exponential families (Roeder, Metz and Kingma, ICML 2021; in record, CL3), and identification up to an invertible linear map from Gaussian latents under interventions with nonlinear mixing is Buchholz et al., NeurIPS 2023 (record; their Theorem 3). Kivva et al. 2022 (prior reading) identify a deep generative model with a Gaussian-mixture prior up to affine maps without auxiliary data. "Two charts are affine because log-density differences between means are linear in z" is the core lemma of this line.
- **Profile classes.** The block indeterminacy that remains when joint-diagonalisation eigenvalues coincide is multidimensional ICA and independent subspace analysis (Cardoso 1998; Theis 2006; prior reading).
- **The composite null over charts (novelty item 2).** Maximising over a confidence set for the nuisance and adding its miscoverage is Berger and Boos 1994, and its e-value form is universal inference (Wasserman, Ramdas and Balakrishnan 2020). Both are credited in this search's record (CK2, critic-CCK2).
- **Provenance typing (novelty item 3).** Never letting a generator's own outputs train the representation beneath it is the standard guard against model collapse and self-consuming loops (Shumailov et al. 2024, in record; Alemohammad et al. 2023, prior reading).
- Credited correctly: NCTRL, TDRL, LEAP, BISCUIT, Pham–Cardoso, Ho–Kalman, Faurre, Loaiza-Ganem, the distal teacher, the normalizing Kalman filter.

### 4.3 What survives as new
- **The profile-class reading**: what is identified about her coordinates is a read of rule 2's committed splits, so identification grows with her life.
- **Prop. S**: identification as the condition for a lifelong store's meaning, with the weakly identified wander derived. This is new to the CRL literature, which tests identification on recovery, not on memory, as CCO2 found for CO3.
- The chart as one more nuisance coordinate of an existing anytime-valid structural commit, with removal at the same price (a placement).
- The K4 table with the new cost: prosody frozen under the strict readings in the reference echo row.

### 4.4 Expressivity
CP3's table is right. Attention's QK maps, Mamba's projections, linear attention's feature map and Hopfield patterns are trained without identification, so a lifelong memory keyed in them has no guaranteed stable meaning. The chart is the only learned input map in the line whose coordinates are a fact about her life where her life separates them. Its limit, stated honestly: nonlinearity is an instantaneous per-group bijection under switching linear-Gaussian dynamics, with cross-group news as linear innovation edges only.

### 4.5 Objections and repairs
- **CP3-S1 (serious): I1 is the known linear-identifiability step,** not a re-derivation the literature lacks.
  *Repair:* credit iVAE with T(z) = z, Roeder et al. 2021 and Buchholz et al. 2023, and cite I1 as their lemma applied to the tick's predictive. Narrow novelty item 1 to I3's profile classes read from committed splits and to I2's restriction of the diagonality bias to the white part.
- **CP3-S2 (serious): the composite null is Berger–Boos, and as specified it lacks the coverage Prop. G(a) needs.** Prop. G(a)'s validity rests on "the true chart lies in 𝒞^φ_t at every t". 𝒞^φ_t is a Laplace credible set from q(φ), which has no time-uniform frequentist coverage, least of all before identification, where a Bernstein–von Mises argument fails. Berger–Boos needs a confidence set; anytime validity needs a confidence sequence.
  *Repair:* take 𝒞^φ_t to be the prior–posterior-ratio confidence sequence {φ : q_t(φ)/p₀(φ) ≥ 1/β}, which has time-uniform coverage 1 − β under the model (Wasserman–Ramdas–Balakrishnan, in record). Book β with ρ_c in Ville's bound. Credit Berger–Boos, and narrow item 2 to the chart as nuisance.
- **CP3-m1:** credit ISA and multidimensional ICA for profile classes.
- **CP3-m2:** credit model collapse and self-consuming loops for provenance typing; narrow item 3 to its statement for a frozen language model's output.
- **CP3-m3 (seam with CP1):** one floor form for the join. A Gaussian floor gives CP3's deconvolution step directly. CP1's bin likelihood is not additive independent noise, so the deconvolution step would need restating. *Repair:* adopt CP3's floor in the join and read CP1's resolution δ_c as its scale.

### 4.6 One operation?
Yes. 2/2; 8, 9 with B4 apart, 10 with the CL5 line apart.

---

## 5. CP4: one upward port, three rows

### 5.1 Strongest form
Every signal is read pragmatically (its producer's law: evidence, exactly null on her own latents) and literally (the shared lexicon, transported from its production time through the recall's own affine image). The literal reading has one entry: any read of a belief (the sensor's need-free metric A, the speech gate S, the recall gate R in the predict) is replaced by a mixture of that read at her belief and at each signal's literal belief. The weight is gate mass × λ (12 learned strengths, each with a spike at zero) × the **production likelihood ratio** L_σ at zero need.
- Because the mixture is linear in the reads, L removes need from every first moment exactly (Prop. L); A moves no mean and bounds the act effect by √(2B_in) (P2′); R moves forecasts by a learned and, it claims, causal weight (Props. R, I).
- Both sides of the interpretation dispute are learnable. Pair agreement on calibrated causes gives reliability Σp³/Σp² (P6′).
- The precedent chain is Reali–Griffiths's Wright–Fisher with release as memory, with a Beta(εN/2, εN/2) stationary law (Prop. U) and access correction against self-fed lock-in.

### 5.2 Prior work
- Credited: Ortega et al., corollary discharge, RSA, Kamenica–Gentzkow, Pinsker, Griffiths–Kalish, Reali–Griffiths, Ren et al., Wright, Kimura, Rubin, Robins, Pearl, self-consistency, mixtures of experts, Rocchio, CHAI, off-policy evaluation.
- **Prop. L** is per-decision importance sampling (Precup, Sutton and Singh 2000; prior reading) applied to her own production. That a ratio corrects only a read linear in it is the standard limitation.
- **Transport (LIT→).** The principled kernel for "the latent at t_σ given the latent now" is the join's own backward (smoother) kernel. CP4 instead reads the recall gate's matching kernel as a generative transport, which is a modelling choice, not a derivation.
- **Prop. R(e)**, "the conceptual layer can move valence before evidence, never need-free arousal", stands against affect-labelling findings of reduced arousal and amygdala response (Lieberman et al. 2007; Torre and Lieberman 2018, prior reading). CP4 places this as a prediction, correctly.

### 5.3 What survives as new
- **The production ratio doing three jobs from one cancellation**: null evidence (Prop. N), the exact need-removing weight on a first-moment row (Prop. L), and ignorability of her signals given her history (the total-effect part of Prop. I). I found no precedent for using a self-produced signal's known production law in all three roles at once. It is the round's most original move.
- **The literal mixture** as the single entry of Principle 4's upward route, with three rows of different, stated first-moment classes.
- Calibrated pair agreement (the cause by calibrated draws, the instance by the tilted batch).
- Access-corrected precedent: removing the frame's self-feeding from the transmission chain, which iterated-learning results do not address.

### 5.4 Expressivity
Against attention: an autoregressive transformer cannot separate who produced a token from what it says, so its own tokens are evidence and context alike. The port separates them by producer and lets content act only through reads. Against multi-query retrieval: a mixture of gate laws keeps multimodal recall, where query averaging retrieves between keys. Against predictive coding: attenuation is a precision that can move means, while row A is a garbling that cannot. The row-R mixture raises the number of reachable recall laws per tick to n_Σ + 1 components without adding state.

### 5.5 Objections and repairs
- **CP4-S1 (serious): Prop. I's direct-effect claim is not identified.** Her words are randomised given H_t, so the **total** effect of f_σ on later observations is identified (no unmeasured confounding of the exposure; Rubin, Robins). The controlled direct effect "with his reply as mediator" also needs no unmeasured mediator–outcome confounding. His latent m_c confounds his reply and her later observations, and m_c is filtered, not observed. Conditioning on a posterior summary does not block that path.
  *Repair:* claim the total effect only. Or state the direct effect as a model-based quantity, valid under the join's model of m_c, with sensitivity to that model booked in A1. Or use separable (interventional) effects (Stensrud et al. 2022, in record), which need only her own randomisation and a stated decomposition.
- **CP4-S2 (serious; contradiction with CP1): the argument for a mixture of reads rests on a false claim.** §2.4 says a query shift admits no exact likelihood-ratio correction. That holds when the ratio multiplies the shift inside the query. CP1 multiplies the hop's output, so CP1's row R is exact in mean too (Wald). What separates the two forms is variance and multimodality: CP4 weights only the word-driven part (a control variate; Q2: variance 1.6 against CP1's 7.6, both unbiased), and a mixture keeps several recall modes.
  *Repair:* restate §2.4's first reason as variance reduction (weight V[b^lit] − V[b], not the whole read). Keep the second reason (multimodal recall) and the parameter count (one scalar per producer and modality, against d_q·d_f for a free A^w).
- **CP4-m1:** credit per-decision importance sampling for Prop. L.
- **CP4-m2:** state that 𝒯_{e→t} borrows the gate's matching kernel. Report the smoother's backward kernel as the principled row and the gate kernel as its cheap surrogate, booked in A1.
- **CP4-m3:** set Prop. R(e) beside the affect-labelling arousal findings as a sided prediction (already nearly done); say which read (A^γ on the living copy) the testbed should use to test it.

### 5.6 One operation?
Yes. 2/2; 8 (9 with summable recall apart).

---

## 6. CP5: the mirror slot

### 6.1 Strongest form
The habit stops being a block. It is the self slot of one party-slotted act law Λ_θ(du | a, X), the same law through which she forecasts and reads every other party. Its only living sites are the other parties' emissions, scored as marginal likelihoods through her own production maps: plant and chart for face and voice, her chain template for timing, her word law and recall for composition.
- **(LIFT)**: the score is the expected command her body would have issued to make what he made (Fisher's identity). Her own draws are tape on every coordinate.
- **M1**: nothing is learned in the null space of her body; it is frozen. **M3**: need is kept out of the target by an exact Poisson-estimated design weight (DW). **M4**: no wander from nothing. **M6**: never from Claude.
- On timing, (PTH) draws an exact soft policy improvement by Poisson thinning on coupled path pairs, removing CO5's Jensen gap given the previous policy.
- **Prop. F**: a common quadratic contraction makes the fast pair stable under any switching. **L1–L2**: a small-gain read for two learners learning manner from each other, with neutral (κ = 1) and multistable (κ > 1) conventions.

It is the only design that answers the round's main defect.

### 6.2 Prior work
- **In this search's own record: CH1 Prop. 7** (round CH). There θ¹_b = θ_b + Δ_b for blocks including the habit maps; γ_hab writes "his expressions into her repertoire (imitation through Principle 3's copy)"; his face is lifted by the inverse of her own plant ("the correspondence problem solved by her own anatomy"); and γ_hab adds a term to the dyad's small gain. The pooling there was set by "copy him as far as copying predicts her own lived data". CP5 reads CO2's copy hierarchy, but not CH1.
- **Bayesian imitation through one's own forward model.** Rao, Shon and Meltzoff, "A Bayesian model of imitation in infants and robots" (2007; record): the observer infers the action behind a teacher's observed transition by inverting its own body-babbled forward model, then imitates. Grimes, Rashid and Rao do the same in a dynamic Bayesian network with the teacher's observations as evidence. This is (LIFT)'s posterior over commands, minus the marginal-likelihood score. BCO (credited) is its point-estimate ML form.
- **Using one's own policy to model another.** Raileanu et al. 2018 (self-other modelling; in record from round A) run their own policy network with the other's goal in the goal slot to infer that goal. Baker, Saxe and Tenenbaum's inverse planning does the same with a planner. This is CP5's "forecast and read" use of the party slot.
- **Neuroscience.** MOSAIC and HAMMER, Kilner–Friston–Frith, associative sequence learning (Heyes) and Ray and Heyes are credited. Keysers and Gazzola's Hebbian account of mirror neurons, learned from self-observation (prior reading), is the neural form of "the correspondence is learned from her own seeing-while-doing", which is CP3's anchored chart.
- **Switched systems** (credited): CQLF under arbitrary switching (Liberzon) and coupled Lyapunov conditions (Costa et al.). **Exact algorithms** (credited): Beskos–Papaspiliopoulos–Roberts; Fearnhead et al.

### 6.3 What survives as new
- **Her own draws typed out of the shared law's learning**, so the self slot learns only from other bodies and is frozen where her body cannot read. CH1 let her lived data set the pooling; Rao et al. and BCO learn from self-exploration and demonstrations alike.
- **One law used three ways** (act, read, learn) with the learning **through** the self's production maps as a marginal likelihood, so Principle 3's inversion is also the learning rule.
- **An exact, nonnegative Poisson estimator of the need-free design weight** from the act's own tape.
- **An exact draw of a restricted soft policy improvement** on event times via path-pair differences.
- **The dyadic small-gain read** with neutral and multistable conventions, as a statement about two learners' manners.

### 6.4 Expressivity
- **What it adds.** Against attention (which imitates whatever its stream contains, its own outputs included), SSMs and fast weights, CP5 adds a parameter set evaluated per actor, learned only through the self's body, with the self's samples excluded.
- **Against predictive coding.** Kilner et al. read others through one's own model, and CP5 also learns that model's act law from them.
- **The expressive cost.** Her individuality Δ_0 has no living site by construction, so in every state she acts "as he would in her state, plus an innate offset". With one partner, her manner can only become his. CH1's rule could represent "she copies him only as far as it predicts her"; CP5 cannot.
- **Exactness and compute.** (PTH)'s exactness holds only when e^{4B} path pairs are affordable. Under strong open needs the fallback (plug-in HJB) runs, so CO5's Jensen gap returns exactly where need is high.

### 6.5 Objections and repairs
- **CP5-S1 (serious): novelty items (i)–(ii) overlap CH1 Prop. 7** (own record) and Rao–Shon–Meltzoff's Bayesian imitation through one's own forward model, and the "read" use is self-other modelling (Raileanu et al., in record).
  *Repair:* credit all three. Narrow (i) to the exclusion of her own draws together with the frozen null space, and (ii) to the marginal-likelihood site through production maps learned from her own draws as instruments. State what CP5 changes from CH1: the pooling is no longer set by her own lived data, because those data are now tape.
- **CP5-S2 (serious; expressivity): no learned individuality, and the copying strength is not learned.** Δ_0 has no living site, and the pooling width τ²_pop is borrowed. With one partner, every informed direction of her manner converges to his (failure 1 says so). The operation cannot represent a learned degree of copying, which is the very quantity Principle 3's "mirroring may emerge" leaves open.
  *Repair (no new rule or kind):* learn the hierarchy's widths (between Θ^self and each Δ_a) by type-II marginal likelihood on the parties' own emissions. How alike parties are is then learned, and copying strength becomes a read. With guests, Θ^self is separated from Δ_c by data. State plainly that her individual offset Δ_0 is innate by construction, and add a row with CH1's rule. Its information would come from her lived state transitions, not her draws, so the tape clause holds.
- **CP5-m1:** credit Keysers–Gazzola for the self-observation route to the correspondence, beside Heyes.
- **CP5-m2:** state the fraction of need-open ticks on which (PTH)'s fallback runs as the honest scope of "exact on timing coordinates".
- **CP5-m3:** Prop. F(a) is the arbitrary-switching (CQLF) special case of CP1's polytopic (MSS), and F(d) is (MSS) in continuous time. Write one certificate for the join.

### 6.6 One operation?
Yes. 2/2; 8, with the habit block removed (the join loses a block).

---

## 7. CP6: slow scales of the whole join, corrected

### 7.1 Strongest form
𝒜 on the whole join, corrected as asked:
- Σ̄ as a martingale-increment variance with the cross term, and a linear-Gaussian closed form T(1)ST(1)ᵀ that shows (GK) wrong in size and in which direction is noisier;
- slow eigenvalues from the full Jacobian with the loop term, which can change the sign of a slow mode (Prop. J);
- reads at the barycenter against reads averaged over the lift;
- a taxonomy of neutral directions (N1 self-referential, N2 symmetric, N3 data-free; diffusing or frozen), and the habit's slow law under each settlement row, with S6 read row by row;
- Prop. U, one data-processing bound on what any outside-kernel change leaves;
- the tail level's slow wander inflated by the extremal index;
- a table of slow reads measurable from one person's horizon.

### 7.2 Prior work
- Credited correctly: Kushner–Yin, Benveniste–Métivier–Priouret, Meyn–Tweedie, Kokotović, Hairer–Majda, Perdomo et al., Leadbetter, the SGD-diffusion line, Kulhavý–Zarrop, Sussillo–Barak, Kuppens.
- **(TF)** is the long-run variance as the spectral density at zero frequency (Hannan; the Newey–West estimand; prior reading). The loop term of Prop. J is Schweitzer's perturbation of a stationary law through the fundamental matrix (1968; prior reading).
- **The taxonomy (novelty item 1).**
  - N1 is the one-agent case of model collapse and the Pólya urn (in record, CCN2), and neutral drift in population genetics.
  - N2 is symmetry-induced flat directions, along which SGD noise diffuses while the gradient is orthogonal to the orbit (Kunin et al. 2021, "Neural mechanics"; Tanaka and Kunin 2021; prior reading; a screening note in the repository).
  - N3 is the trivial no-data case.

### 7.3 What survives as new
- The **classification as a design instrument**: the stated rule that a diffusing direction is frozen only by removing its noise (typing data as tape, fixing a gauge) and made contracting only by adding information, never by an invented drift. It ties the settlement rows to S6 precisely.
- The habit's slow law under each row with the upgrade mark computed.
- The extremal-index inflation of the calibration level's wander.
- The measurability table.

### 7.4 Expressivity
𝒜 is an analysis, as CCO2 found for CO1. CP6's rewritten comparison (what the state exposes to 𝒜) is right. It exposes posterior concentrations, so learned temperatures; typed sites, so the neutral classes; present-gated need terms, so IS-9 at every level. A closed-loop transformer or Mamba has a transfer operator, but none of these labels.

### 7.5 Objections and repairs
- **CP6-S1 (serious): the taxonomy's N1 and N2 are pre-empted in substance.**
  *Repair:* credit model collapse and the Pólya urn (in record) and neutral drift for N1, and symmetry-induced diffusion (Kunin et al.) for N2. Narrow item 1 to the classification as an instrument with its remove-noise or add-information rule.
- **CP6-S2 (serious; contradiction with CP5): "exactly three sources" is false once CP5's mirror slot is in the join.** At κ = 1 in a direction (CP5 L2(a)), each of two learners learns only from the other's emissions with unit loop gain. The averaged drift is zero along that direction and the noise is positive, so it diffuses, yet no block learns from its own draws (not N1), no symmetry acts (not N2), and data reach it (not N3).
  *Repair:* add **N4, co-referential**: a cycle of sites whose averaged loop gain has eigenvalue 1, so information circulates without a restoring reference. Frozen only by breaking the cycle; contracting by any outside source or by the prior pull. Put it in §3.3 and in row (c) of §3.4. S6 on such directions is then "a mark shared by the dyad", as CP5 says.
- **CP6-S3 (serious): Prop. U's bound is exponentially loose exactly where S6 lives.** (U₀) uses Cho–Meyer with κ "of the order of the mixing time" of the whole kernel. For a metastable chain the mixing time is the inter-basin exit time, so ‖δμ‖ can scale like d/p_exit (Q1: sensitivity 2.5, 25, 250, 2.5·10³ at exit probabilities 10⁻¹ to 10⁻⁴). The bound then says nothing about temperament basins, which is its purpose.
  *Repair:* state (U₀) per basin, with the quasi-stationary law and the restricted chain's mixing time inside a basin. Treat moves between basins by perturbing exit rates (Prop. U(ii) already has the form). Say that near a fold or across basins only (ii)'s exponent is informative.
- **CP6-m1:** credit (TF) as the spectral density at zero and Prop. J's loop term to Schweitzer's perturbation formula.
- **CP6-m2:** the barycenter read (Bar) is the law of total variance (checked); call it so and drop "new".

### 7.6 One operation?
Yes. 2/2; 8 (9 with the prior pull on and counted).

---

## 8. Joins, special cases, and the count

### 8.1 How the six join
**CP1 is the host**, and every other design is a deepened part of it:
- **CP2 ⊃ CP1 §2.5.** CP1's censoring is CP2 without the ring index and without typed tails; CP2's ring index repairs CP1-S1.
- **CP3 ⊃ CP1 §2.1 and Prop. X.** Take CP3's Gaussian floor (CP3-m3).
- **CP4 ⊃ CP1's port.** CP1's row F is CP4's rows A and S (the frame on the sensor and the speech query). CP1's row R is CP4's row R with a free A^w and output weighting, which CP4 reports as its "unstructured word key" row; the control-variate form should be the join's (CP1-m3, CP4-S2).
- **CP5 fills CP1's U3.** CP1's Prop. H is CP5 with the party slot removed: CP6's row (a). CP5 is CP6's row (c). CP5's (N) replaces CP1's (H) (CP1-m2).
- **CP6 ⊃ CP1 §4.1.** It reads any version of the join; with CP5 in place it needs N4 (CP6-S2).

### 8.2 Special cases
- CP2 with α^c ≤ 0 for ever is CO6's exact conditioning. With fixed limits, one configuration and the per-coordinate row, it is the Tobit Kalman filter. After a sensor- or transition-source commit, it is a Harrison–Stevens class II multi-process model with a censoring outer layer.
- CP3 with the chart frozen at the identity is CO6; with one configuration, no tape and no commit, the normalizing Kalman filter; with one configuration, a linear chart and R = I, linear SFA.
- CP4 at λ ≡ 0 is the join with no upward route; at λ^S = λ^R = 0 with query mixing on S, CO2; with a free A^w and query shift, CO6's word key.
- CP5 at τ_pop → ∞ (no pooling) is CP1's frozen habit. With the person latent dropped from φ, it learns his average manner and applies it everywhere. With one configuration and linear-Gaussian maps, it is a Bayesian behavioural-cloning-from-observation learner with a fixed inverse model.
- CP5's Prop. F(a) is CP1's (MSS) under arbitrary switching; F(d) is (MSS) in continuous time.
- CP6's row (a) is CP1's Prop. H; row (c) is CP5; its L1 is CP5's small-gain condition with Perdomo's sensitivity as the general form.

### 8.3 Count per design with the join (CP1 as host)

| With the join | Write rules | Kinds of state | Exceptions (folded / apart) |
|---|---|---|---|
| CP1 | 2 | 2 | 8 / 13 |
| CP2 | 2 | 2 | 8 / +1 (intake booking) |
| CP3 | 2 | 2 | 8 / +2 (B4; the CL5 line, shared with CP2) |
| CP4 | 2 | 2 | 8 / +1 (summable recall) |
| CP5 | 2 | 2 | 8 / +2 (Prop. F and L1 conditions; both reads); the habit block removed |
| CP6 | 2 | 2 | 8 / +0 (reads); +1 with the prior pull on |
| **All six** | **2** | **2** | **8 folded; about 16 apart** |

None of the repairs proposed here adds a rule or a kind:
- CP1-S1 adds an observed statistic;
- CP2-S1 and S2 are credits;
- CP3-S2 replaces a set inside the existing infimum;
- CP4-S1 narrows a claim, and S2 changes a weight's argument;
- CP5-S2 learns a width already in the hierarchy;
- CP6-S2 adds a class to a read, and S3 restates a read.

---

## 9. Expressivity of the round against the standard operations

| Capability | Softmax attention | SSMs (S4, Mamba) | Delta / fast weights | Memory nets / NTM | Modern Hopfield | Predictive coding / active inference | Join + CP parts |
|---|---|---|---|---|---|---|---|
| One extreme input's effect bounded by calibrated rarity, exact Bayes on what is kept, opening on clusters | no | no | no | no | saturates by geometry | precision from squares | **yes (CP2); mean map Huber-like** |
| Outlier against change decided by evidence | no | no | no | no | no | via t-priors, untyped | **yes, as a committed multi-process model (CP2)** |
| Input coordinates identified, with what is not identified typed | no | no | no | no | no | rarely | **yes, read from committed splits (CP3)** |
| Own outputs null as evidence; their content acts through reads with an exact need weight | no (snowballing) | no | no | no | no | attenuation as precision | **yes (CP4)** |
| Manner learned from another body through one's own, own samples excluded | imitates its stream, own outputs included | no | no | no | no | reads others through own model (Kilner) | **yes (CP5)** |
| Exact act law on event times under need | no | no | no | no | no | no | **given the previous policy and compute (CP5)** |
| Slow levels, neutral classes, upgrade marks as reads | closed-loop analysis only | closed-loop analysis only | no | no | energy minima | built-in levels | **yes (CP6), per basin after CP6-S3** |
| Scale | yes | yes | yes | yes | yes | limited | no |

---

## 10. Picks, strongest operations, slots for round CQ

**Most original: CP4.** Its production ratio gets three jobs from one cancellation of a self-produced signal's known law: null evidence, the exact weight that keeps need out of a first-moment row, and ignorability of what she said. I found no precedent for all three together. Its literal mixture makes Principle 4's upward route one entry point with stated first-moment classes per row. Its weakest claims (the direct effect; the query argument) are narrowings, not its core. CP5 is second: typing her own draws out of a shared act law is new even against CH1 and Bayesian imitation.

**Boldest: CP5.** It removes the habit as a block, makes acting, reading and learning one law, claims that her manner is learned by living through her own body, and draws a soft policy improvement exactly on event times. What it costs is stated (narrow teacher, bridge-dependent face lift, compute), and its overlap with CH1 is partial. CP3 is second.

**Strongest operations.**
1. **CP1 as host, with CP2's ring index (CP1-S1)**: the join is consistent and its censoring exact at every intake budget.
2. **CP5's mirror slot** in place of the habit, with learned pooling widths (CP5-S2): it closes U3, the round's main defect, at zero added rules.
3. **CP4's port** in its control-variate form, with the total-effect claim.
4. **CP2's typed tails**, credited to Harrison–Stevens.
5. **CP3's chart** with a confidence-sequence nuisance.
6. **CP6's reads** with N4 and per-basin Prop. U.

**Slots for round CQ (deepening; six):**

| Slot | Deepens | Task |
|---|---|---|
| CQ1 | CP1 + CP2–CP6 | **The join written once with round CP's parts:** CP2's ring index on every copy; CP3's Gaussian floor as the one floor; CP4's three-row port in control-variate form replacing CP1's two rows; CP5's mirror slot replacing the habit, with (N) as ϑ_N's place; one switching certificate (CP1's MSS ⊇ CP5's F); the final count with every clause apart |
| CQ2 | CP5 | **How much she copies, learned:** hierarchy widths by type-II likelihood across parties; Δ_0's status argued; CH1's "copy as far as it predicts her" row under the tape clause; credit to CH1, Rao–Shon–Meltzoff, BCO, self-other modelling, Keysers–Gazzola; the composition lift made well posed; κ = 1 conventions |
| CQ3 | CP2 | **Tails as a committed multi-process model:** Harrison–Stevens classes and West–Harrison monitoring against the persistence cell; Lemma M credited to sequential CAR; U2(b) (non-radial shape) by per-coordinate or learned-direction cells; the latency form joined to CP5's path thinning |
| CQ4 | CP3 | **Identification with coverage:** the chart nuisance as a prior–posterior-ratio confidence sequence; I1 credited to linear identifiability; profile classes as ISA, with what a class rotation edit costs; cross-group charts against innovation edges |
| CQ5 | CP4 | **What her words do, causally:** total effect identified by her randomisation; direct and separable effects with latent m_c; the smoother's backward kernel as the transport; row S given a site or argued siteless; the arousal prediction sided |
| CQ6 | CP6 | **Slow scales with the mirror slot:** N4 (co-referential) in the taxonomy; Prop. U per basin with quasi-stationary laws; the dyad's convention drift and its upgrade mark; which reads one person's horizon can measure |

---

## 11. Sources checked this session

**Record (abstract, listing or search summary):**
- Harrison and Stevens, "Bayesian forecasting", JRSS-B 38(3), 1976 (multi-process models; DLM with Kalman recurrences); a Census Bureau working paper describing their mixtures as allowing for outliers and abrupt level or slope changes.
- Buchholz, Rajendran, Rosenfeld, Aragam, Schölkopf and Ravikumar, "Learning linear causal representations from interventions under general nonlinear mixing", NeurIPS 2023 (arXiv 2306.02235): identifiability of the mixing up to an invertible linear map (Theorem 3), Gaussian latent SEM.
- Rao, Shon and Meltzoff, "A Bayesian model of imitation in infants and robots", in *Imitation and Social Learning in Robots, Humans and Animals*, Cambridge UP, 2007 (forward model learned by body babbling, inverted by Bayes to infer the teacher's actions); Grimes, Rashid and Rao (DBN imitation with the teacher's observations as evidence).

**In this search's record (repository):** CH1 Prop. 7 (round CH); critic-CCN2 (model collapse, Shumailov et al. 2024); CK2 and critic-CCK2 (Berger and Boos; universal inference); CL3 (Roeder et al.); is-v2 round A critics (Raileanu et al.); round CI onward (filter stability, van Handel); round CC and CK (West and Harrison discounting).

**Prior reading, not re-checked:**
- Statistics: Rubin 1976; Gill, van der Laan and Robins 1997; Gelman et al., *Bayesian Data Analysis* (ignorable designs); West and Harrison 1997 (monitoring); Gordon and Smith 1990; Precup, Sutton and Singh 2000; Berger and Boos 1994; Wasserman, Ramdas and Balakrishnan 2020; Stensrud et al. 2022; Smith and Winkler 2006; Schweitzer 1968; Hannan.
- Representation learning: Khemakhem et al. 2020; Roeder, Metz and Kingma 2021; Kivva et al. 2022; Cardoso 1998; Theis 2006.
- Learning dynamics and imitation: Kunin et al. 2021; Tanaka and Kunin 2021; Peters and Schaal 2007; Abdolmaleki et al. 2018; Alemohammad et al. 2023; Raileanu et al. 2018; Baker, Saxe and Tenenbaum 2009.
- Neuroscience and psychology: Keysers and Gazzola 2014; Lieberman et al. 2007; Torre and Lieberman 2018.
- Everything the designers list as read, taken as they report it.

---

## 12. For the operator

Nothing is put to you, and no switch is decided. Two facts are placed beside open items, for context only.
- **Beside "may need-driven acts be remembered" and the recorded prior pull on means.** With CP5's mirror slot as written, how much her manner comes to resemble his is fixed by a borrowed pooling width, and her own offset from him is innate. CP5-S2's repair makes the copying strength learned from how alike people are. Neither touches ϑ_N or the prior pull.
- **Beside K9/Q36 and Principle 4.** Under CP4 as repaired, what Claude's words do to her later experience is identified as a total effect, by her own random draft choices. How much of it runs through his replies is a model-based split, not an identified one.
