# Critic CCJ2 on round CJ: originality against prior work, and expressivity

Critic CCJ2, round CJ (deepening), 2026-12-14. My angle (00-brief.md, Critique table): originality against prior work, read in the original. I ask what is genuinely new in each design, and how expressive it is against attention, SSMs, delta-rule memories, Hopfield networks, predictive coding, active inference and each field's own standard operation. The round's main thread is unity: one operation, defined once.

**Read first, as the brief binds.** Round CJ's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); the summary, Report 85 and the open-questions list in report.md; CJ1–CJ6 in full; critic-CCI2.md in full; critic-CCI1.md and critic-CCI3.md as the designers quote them.

**Method.** I checked the citations the designers lean on, especially those cited from memory or second-hand (the brief names CJ6's Boyen–Koller, Rebeschini–van Handel and Douc et al.; CJ5's Van den Hof et al. 2013 read through a thesis; CJ2's MDL statistics read through Fukushima and Yamanishi). For every claimed novelty I searched for pre-emption, including 2024–2026 work. "Record" means I saw a bibliographic record, an abstract or a search summary only. "Text" means I read the passage itself. "Prior reading" means I did not re-check it this round. Nothing was downloaded into the repository and no code was run. One paper's text (Rebeschini and van Handel 2015) was fetched to /tmp/claude-0/ccj2/ to read its assumptions. Only this file was written.

**Grades.**
- *Fatal:* no repair keeps the core.
- *Serious (S):* a claimed novelty or a load-bearing statement is pre-empted or misread, or two designs of the join contradict each other, so a claim must be narrowed, cited or restated.
- *Minor (m):* a missing citation or a framing to correct, with no effect on the core.

---

## 1. Summary

| | CJ1 projected tick | CJ2 edit test | CJ3 present-gated need | CJ4 provenance typing | CJ5 his effect, one loss | CJ6 emission Gram |
|---|---|---|---|---|---|---|
| Fatal | none | none | none | none | none | none |
| Serious / minor | 3 / 3 | 2 / 4 | 2 / 3 | 2 / 3 | 3 / 2 | 2 / 3 |
| Closest prior found this round | Augmented-state (joint) Kalman / EKF parameter estimation, which carries the state–parameter cross-covariance (Ljung 1979); m-projection onto a Bayesian network (Koller–Friedman); ADF/EP (Minka; Heskes–Zoeter); semi-modular inference (Carmona–Nicholls 2020); **Kalman Linear Attention** (Shaj et al., ICML 2026) and **Kalman Delta Networks** (Bui, Huang and Ying, arXiv 2609.07816, 2026); probabilistic attention with online key and value adaptation (Gabbur, Bilkhu and Movellan, NeurIPS 2021) | R-BOCPD (Alami et al. 2020, read by CJ2 in text); MDL change statistics (Yamanishi–Fukushima, IEEE TIT 2018, record); **latent-cause memory modification** (Gershman, Monfils, Norman and Niv, eLife 2017): update the old memory or form a new one by inferring whether the cause is the same; generalized universal inference with a learning rate under misspecification (Dey, Martin and Williams, arXiv 2402.00202, JRSSB 2026); memoized birth and merge moves (Hughes–Sudderth 2013) | Zone MPC (Grosman et al. 2010); KL-regularised rollout and policy improvement; **Todorov's linearly solvable control**, where −log E_passive e^{−cost} is the value and its gap from the passive value is the gain of control; Huys–Dayan 2009 (read by CJ3 in text) | Gradual release and declassification (Askarov–Sabelfeld 2007, record; Sabelfeld–Sands 2009); reactive and interactive noninterference; **the agent's own injected noise as the learning signal** (node perturbation, Fiete–Seung 2006, record; REINFORCE); IV-based RL (Li, Luo and Zhang 2021, record); **controllable and noncontrollable latent branches in world models** (Iso-Dream, Pan et al., NeurIPS 2022, record) | Network identifiability (Bazanella–Gevers–Hendrickx CDC 2019 and Hendrickx–Gevers–Bazanella TAC 2019, read by CJ5 in text; Van den Hof et al., Automatica 49(10):2994–3006, 2013, record verified); **local network identifiability by generic rank with partial excitation** (Legat–Hendrickx, CDC 2020; path-based 2021, record); **transmission channel analysis / dynamic mediation** (Wegner, Lieb, Smeekes and Wilms, arXiv 2405.18987, record); **commensurate priors** for possibly biased evidence with a learned borrowing variance (Hobbs et al., Biometrics 2011; Bayesian Analysis 2012, record) | Dobrushin comparison with blocks (Rebeschini–van Handel 2014); their 2015 remark that comparison theorems separate temporal from spatial mixing (text); **M-matrix tests for interconnected systems** (Araki 1975; Šiljak, vector Lyapunov functions; record); Dobrushin-type convergence conditions for loopy BP (prior reading); factorial HMMs and explaining away (Ghahramani–Jordan 1997, record) |
| What survives as new | the carried DAG mixture family with parameter projection delayed to window close, read with a semi-modular ledger into one state; soundness of the handler laws under the numerics, with its one condition (factorwise pruning); the act at a predictable centre with its rank-one gap; κ_I isolated | the precedence null (least edit first; her own act before the world) and Prop. 5; the partial-mutation grammar with tied variants under one e-process; F as what a false commit erases; the erase/overlay line in quantitative form, with an error rate | the gate and the cost as one innate function (exact per-need zero); the controllability/narrowing split of the cumulant in closed form; the exit-probability-weighted Gramian; the undiscounted, influence-survival horizon as a per-decision read | the act's seed typed ⊥ so that the instrument of causal learning and the security argument are one object; the proof that a shadow-centred residual is biased; K4's readings as cut placements in one term; "only reading (iii) needs a shadow"; the signature domain for `mourn.drains` | the exact kernel count with one excitation point and shared poles (J1); the kernel is the direct/through-him split (J2); the explanation of CCI1's 150 (J3); which levers help and which provably cannot (finer clock, her own input design) | the per-tick comparison composition Γ_t = (I − C_t)⁻¹Δ_t, with time paced by evidence and floors; the interaction computed from the emission Gram, with the closed form \|cos θ\| < 2/(H − 1); one matrix for forgetting of the start, contents and retention; compensation sets |

**Round-wide findings.**

1. **The join is reachable as written, at two write rules and two kinds of state, but four design pairs contradict each other on details the join needs fixed.**
   - CJ1 drops the act's fixed point (probing valued at the habit's mean). CJ3 keeps CH5's centring at the act's own mean, v_t(u; μ_{p*}).
   - CJ1 forgets learned content along the e-geodesic λ ← e^{−hq}λ, with a **stored floor** q⁰. CJ6 uses Kulhavý–Kraus regularised forgetting toward the prior's precision with the mean held, and **withdraws** the stored margin.
   - Under K4 reading (iii), CJ5 takes its instruments from the shadow ("keeps (M) valid"). CJ4 shows that a shadow-centred residual is a biased instrument (its check C1: slope 1.34 against 0.70) and uses the seed ξ instead.
   - CJ6 counts the join as three rules (the fast condition and (W) apart, plus the act's fixed point). CJ1 makes the fast condition and the parameter write the two marginals of one joint Bayes step (J1(e)) and removes the fixed point.

   None is fatal. Each has a one-line repair (§9). With them, the join's count is **2 write rules and 2 kinds of state** (§9.3).
2. **The sequence-model comparison has moved under the designers' feet.** Kalman filtering as a parallel sequence layer (Kalman Linear Attention, ICML 2026) and precision-weighted delta-rule memory (Kalman Delta Networks, arXiv 2609.07816, September 2026) now exist. So "a write whose rate is set by how certain the memory already is" is no longer what separates the tick from DeltaNet or MesaNet. What does separate it (§8) is:
   - tangent keys, so credit is given through hidden state without backpropagation through time;
   - a switching posterior over causes;
   - tempering against misspecification;
   - per-block learned forgetting rates;
   - an act that reads the precision.
3. **Three designs bring standard results from fields the line had not drawn on; their novelty is the placement, and two placements are deep.**
   - CJ4 takes information-flow typing from programming-language security.
   - CJ5 takes network identifiability from system identification. Its result (J1–J2) is, as far as I can find, a new identification statement.
   - CJ6 takes Dobrushin comparison from statistical mechanics.
4. **The agent's own randomness as its causal instrument recurs** (CJ2 Prop. 5, CJ4 Prop. 3, CJ5 group 1). It has a long precedent:
   - in learning: node perturbation (Fiete and Seung 2006), REINFORCE, IV-RL;
   - in closed-loop identification: the external reference used as an instrument (Gilson and Van den Hof 2005, cited by CJ5).

   The designs should cite it once, as one shared principle. What is new is what each does with it: precedence (CJ2), typing (CJ4), an exact identifiability count (CJ5).
5. **Expressivity moved this round in one place only.** CJ2's tied partial variants enlarge the structural class: a growing tree of regimes that share coordinate groups. CJ5 adds a representation, exact zero-information directions, not dynamics. CJ1, CJ3, CJ4 and CJ6 leave the function class of the CB–CI line unchanged. They add guarantees, unity and reads. The standing gap against attention, verbatim content-addressed recall at scale, is untouched by every design (§8).

### 1.1 Citations the designers gave, checked

| Citation | Who | What I found |
|---|---|---|
| Rebeschini and van Handel, Ann. Appl. Probab. 25(5):2809–2866, 2015 | CJ6, CJ1 | Text read (assumptions). Theorem 2.1 requires local transition densities ε ≤ p_v ≤ ε⁻¹ with **ε > ε₀**, a threshold; §2.3.1 says "mixing in space and time are treated on the same footing" and that the two can be separated with the comparison theorems of their 2014 paper. CJ6's description ("close to i.i.d. in time") is right for this paper, but CJ6 omits that the same authors point to separating time from space, which is CJ6's own move (CJ6 S2) |
| Rebeschini and van Handel, J. Stat. Phys. 157, 2014 (arXiv 1308.4117) | CJ6 | Record: generalised comparison theorems with block influences (Dobrushin–Shlosman, Weitz), applied to filtering in high dimension. Correct as CJ6 uses it |
| Rebeschini and van Handel, EJP 20, 2015 (phase transitions) | CJ6 | Not re-checked; consistent with Remark 2.2 of the AAP paper (threshold phenomena) |
| Boyen and Koller, UAI 1998; Douc, Fort, Moulines and Priouret, SPA 2009; Douc, Moulines and Ritov, EJP 2009 | CJ6, CJ3 | Prior reading; CJ6's uses (contraction of factored projections; local Doeblin sets and coupling) are the standard ones. No misreading found |
| Van den Hof, Dankers, Heuberger and Bombois, Automatica 49(10):2994–3006, 2013 | CJ5 | Record verified (DOI 10.1016/j.automatica.2013.07.011): consistent module estimation in networks by direct, joint-IO, two-stage and IV methods with external excitation. CJ5 read it through Dankers's thesis ch. 4 and says so; the proposition numbers are the thesis's, as CJ5 states. Content consistent |
| Bazanella, Gevers and Hendrickx, CDC 2019; Hendrickx, Gevers and Bazanella, TAC 64(6), 2019 | CJ5 | Read by CJ5 in text; I found nothing that contradicts its use of Thms III.2 and IV.3 |
| Alami, Maillard and Féraud, ICML 2020 | CJ2 | Read by CJ2 in text, with equation numbers; consistent with CCI2's record |
| Yamanishi and Fukushima, IEEE TIT 2018; Fukushima and Yamanishi arXiv 2011.09465 | CJ2 | Record verified: the MDL test with NML code lengths and non-asymptotic Type I and II errors. CJ2's Prop. 1(c) reading is fair |
| Carmona and Nicholls, AISTATS 2020 (PMLR 108:4226–4235) | CJ1, CJ4, CJ5 | Record verified: an influence-indexed family between Bayes and the cut, within loss-based generalised Bayes. CJ1's "one denotation with Bayes at η = 1 and cut at η → 0" is the paper's claim; CJ1's form (independent learning copies) is its own rendering (CJ1 m1) |
| Askarov and Sabelfeld, IEEE S&P 2007, 207–227 | CJ4 | Record verified: attacker knowledge constant between release events, enforced by types and effects. CJ4's use is correct |
| O'Neill, Clarkson and Chong, CSFW 2006; Bohannon et al., CCS 2009 | CJ4 | Not found by my search (record not seen); cited consistently with prior reading |
| Huys and Dayan, Cognition 113, 2009 | CJ3 | Read by CJ3 in text (three notions of control). CJ3's narrowing (E^{ctrl} as the nearest relative of χ, not χ itself) is fair |
| Grosman et al., J. Diabetes Sci. Technol. 2010 | CJ3 | Record (as CCI2) |
| von Oswald et al., MesaNet, arXiv 2506.05233 (ICLR 2026) | CJ1 | Record verified: locally optimal test-time training, chunkwise parallel, solved by conjugate gradient each step. CJ1's description (exact exponentially weighted ridge regression) is fair |
| Wang, Shi and Fox 2025 (test-time regression) | CJ1 | Prior reading (as CCI2) |

---

## 2. CJ1: the one projected tick

### 2.1 Strongest form
- Her state is a point of one carried family 𝒬 plus a store 𝒮. 𝒬 has learned blocks as root parents, a conditional-Gaussian mixture of fast causes regressed on them, and the act's tilt family.
- One tick is one Bayes step of one semi-modular program over fast causes, parameters and act jointly, then one m-projection back onto 𝒬. That single step produces:
  - Kalman updates, RTRL tangents, CH2's certificate and CH2's deflation;
  - Boyen–Koller and the guarded merge.

  The tangent is a coordinate of the state (Ψ = Cov(x, θ)Cov(θ)⁻¹). The projection's error is exactly the parameter posterior's multi-information.
- The ledger is a term of the program (learning copies at information-matched, previous-window temperatures), not a cut outside it.
- The act is one Bayes step at a predictable centre, with no fixed point, and its rank-one mis-valuation is stated.
- CI2's handler laws are shown to hold for the run actually computed, with one condition: factorwise pruning inside rollouts.
- Count: two write rules, two kinds of state, eight exceptions named.

This is the most complete written operation of the line.

### 2.2 Prior work
- **The tangent as a coordinate.**
  - The joint (augmented-state) Kalman filter and the EKF used as a parameter estimator (Ljung, IEEE TAC 24(1):36–50, 1979; record) carry the state–parameter cross-covariance P_{xθ}. Ψ = P_{xθ}P_{θθ}⁻¹ is that object in regression form. Its predict and condition (Ψ′ = ĀΨ + ∂f/∂θ; Ψ⁺ = (I − KH)Ψ) are the augmented filter's cross-covariance recursions divided by P_θθ.
  - Ljung's analysis is exactly about the missing ∂K/∂θ term that CJ1 adds "where H or R depend on θ".
  - m-projection onto a Bayesian-network family as family-wise moment matching is Koller and Friedman ch. 8 (cited).
  - KL(p ‖ ∏ p_b) = multi-information is Watanabe's total correlation (1960), elementary.
- **The step.** ADF/EP (Minka 2001; Heskes and Zoeter 2002; cited), projection filters (Brigo, Hanzon and Le Gland; cited), the BLR, BONG and CVI (cited). CJ1 cites all of them and calls the step a recovery.
- **The ledger.** Semi-modular inference (Carmona and Nicholls 2020; record verified), cuts (Plummer 2015), information-matched η (Holmes and Walker; Lyddon et al.; cited).
- **Sequence-model comparison (§6).**
  - **Kalman Linear Attention** (Shaj et al., arXiv 2602.10743; ICML 2026, PMLR 306; record): an exact Kalman filter as a sequence-mixing layer, reparameterised in information form so it runs as an associative scan, carrying belief uncertainty.
  - **Kalman Delta Networks** (Bui, Huang and Ying, arXiv 2609.07816, 2026; record): associative memory as a linear-Gaussian state-space model whose Kalman gain weights each delta-rule write by accumulated evidence and observation reliability. The delta rule is recovered by replacing the tracked covariance with an isotropic surrogate.
  - **Probabilistic attention** (Gabbur, Bilkhu and Movellan, NeurIPS 2021; record; Movellan and Gabbur 2020, prior reading): dot-product attention as MAP inference in a mixture, with EM adaptation of keys and values at inference time.

  CJ1 cites none of the three. Its §6.2–6.3 claims ("values updated by the query", "the precision is read") must be narrowed against them (S2).

### 2.3 What survives
1. **The carried DAG mixture family** read into one state with the parameter projection delayed to window close. The ingredients are known. Their composition, in which the switching fast layer's regression on every block lives in the same projected point as the blocks' posteriors, so that CH2's deflation is the Schur complement of the same projection, is not something I found stated.
2. **The ledger as the agent's own semi-modular term,** with the collapsed run likelihood as the suspect module and predictable temperatures.
3. **J5: soundness of CI2's laws for the projected, tempered, pruned run.** The finding that joint-weight beam pruning breaks the discard law, and that factorwise pruning restores it, is new and useful. I found no statement of it in the work on inference transformers (Ścibior et al. 2018) or on handlers.
4. **The act without a fixed point,** with the exact rank-one gap (J3(c)).
5. **κ_I** as the one need-to-information exchange rate, with V^𝔊 fixed at weight 1 by preposterior analysis.

### 2.4 Expressivity
- Per tick: a softmax over **forecast** keys with Mahalanobis similarity and a carried prior, gating Kalman value updates, plus a precision-weighted regression of each generator on its tangent. Over time: the ADF class of a switching, input-driven, multi-clock model with parameters filtered jointly.
- Against KLA and KDN, the tick adds:
  - a switching posterior over laws (KLA and KDN have one linear-Gaussian memory);
  - keys that are **tangents** through a hidden state, not projections of the input;
  - tempering;
  - per-block forgetting learned from innovations;
  - an act that reads the precision.
- KLA and KDN have parallel scans and training at scale. KLA's information-form associative scan is worth noting for CJ1's cost: the fast layer's per-component update is of the same Möbius type and could be parallelised the same way across a stored stretch in replay.
- Against Mamba: CJ1 §6.4 is accurate (a random-step discretisation, a condition step, switching).
- **Lost:** verbatim recall; learned key projections; depth.

### 2.5 One operation?
**Yes: 2 write rules (the tick; the structural commit) and 2 kinds of state (q; 𝒮).** This is the cleanest count of the line. It holds as long as η, the Schur complements and the merges are reads or projections (they are), and as long as replay is the tick on stored data (EP site replacement, the same map). CJ1's first-listed weakness (inside a window the parameter law is not of product form) is an exception of the computation, not a third rule.

### 2.6 Objections and repairs
- **S1 (serious): "the tangent is the regression coefficient" (J1(b)) is the joint/augmented-state Kalman filter's cross-covariance in regression form, and "the projection error is the multi-information" (J1(d)) is the total-correlation identity.** §8.2 item 1 lists both as new.
  - *Repair:* cite Ljung 1979 (EKF as a parameter estimator, and the gain-derivative term), the augmented-state filter (Jazwinski 1970 or Anderson and Moore, prior reading) and Watanabe's total correlation. Narrow item 1 to the composition stated in §2.3(1): a switching mixture over components, block marginals delayed to window close, and the semi-modular read.
- **S2 (serious): §6's comparisons omit Kalman sequence layers and probabilistic attention.**
  - KLA (2026) and KDN (2026) already have a write whose rate is set by tracked certainty, and an explicit belief uncertainty.
  - Gabbur et al. (2021) already read attention as mixture inference with keys and values adapted at inference time.
  - So the §6.5 row "DeltaNet … cannot learn each direction at a rate set by how certain that direction already is" is true of DeltaNet but no longer distinguishes the tick from the field.
  - *Repair:* add a row for KLA and KDN. Restate what the tick adds over them, in the five points of §2.4. Cite Gabbur, Bilkhu and Movellan beside §6.2.
- **S3 (serious, join): CJ1's forgetting form contradicts CJ6's.**
  - CJ1 J4: λ ← e^{−hq}λ toward the flat base, with a **stored floor** q⁰ > 0 so that the start is forgotten exponentially.
  - CJ6 §2 and §5.2: Λ ← (1 − hq)Λ + hqΛ⁰ with m held (Kulhavý–Kraus regularised forgetting, which relaxes precision toward the prior's precision, not toward zero). CJ6 **withdraws** the stored margin, because stability does not need it.
  - These are two different predicts. Both are in Kulhavý's family, and both keep means. They differ in where certainty relaxes to (zero versus the prior's precision) and in whether the start must fade exponentially.
  - *Repair:* the join must carry one. On originality grounds both are prior art:
    - West–Harrison discounting and Kulhavý–Zarrop's exponential forgetting for CJ1;
    - Kulhavý–Kraus 1996 for CJ6.

    The argued choice is a structural one for the join's writer. CJ6's form has the property CJ1 needs for its capacity statement (a stationary precision I/q + Λ⁰ above the prior, never collapsing to zero in silence), without a stored floor. I recommend that CK state it once with both readings' consequences. Neither touches an operator switch.
- **m1:** J2(a) says the learning copies are "independent programs given the data". Carmona and Nicholls's η-SMI couples an auxiliary copy of the shared parameter through the cut module; it is not a product of independent posteriors. CJ1's rendering is its own. Say so, and cite the 2022 variational meta-posterior paper (Carmona and Nicholls, arXiv 2204.00296, cited) for the scalable form.
- **m2:** J5's argument is "by inspection" for (a) and (d). Cite Ścibior, Kammar and Ghahramani 2018 as the frame (cited), and call J5 a soundness argument, not a proof, until the projection's interaction with tempering is written out.
- **m3:** the act's predictable centre is the "certainty-equivalent probing" of dual control (Åström and Wittenmark; prior reading). Cite it beside J3(c).

---

## 3. CJ2: one edit test

### 3.1 Strongest form
- Every structural move is one kind of event: a block mutation in force since some tick.
  - **Additive edits** are children of a cause, free on some typed coordinate groups (content, her command columns, volatility) and tied on the rest.
  - **Subtractive edits** are merges.
- Each (edit, start) cell is tested by one statistic against the continuing structure mixed with every **preceding** edit: those that change fewer groups, or that change only what her own act does.
- At η = 1, D̄ = 0 the statistic is R-BOCPD's restart ratio and the sequential, prequential MDL change statistic (shown by reading both papers).
- Tempered at η = ½ and widened by the ledger's Rényi misfit, it stays an e-process. This gives a time-uniform false-commit bound and a delay bound with Lai's lower bound.
- Merges erase, priced by what they erase.
- Hazards are learned from lagged soft counts.
- Self-caused changes are nulls for world edits (Prop. 5).
- The erase/overlay line is derived as Δ²_min ∝ (log A/η + R)/n_i.
- It adds one rule (the priced projection) and no kind of state.

### 3.2 Prior work
- **The statistic.** CJ2 shows it is Alami et al.'s restart ratio and Yamanishi's MDL change statistic in sequential form, and it claims neither as new. Correct.
- **The erase/overlay line.** Gershman, Monfils, Norman and Niv, *The computational nature of memory modification*, eLife 6:e23763, 2017 (record): old memories are modified when old and new observations are inferred to come from the same latent cause, and a new memory forms when no existing cause predicts the data adequately. That is CJ2's qualitative line, with latent-cause inference as its criterion. Gershman, Blei and Niv (2010; cited by CJ2 among latent causes) is its root. CJ2 cites the latent-cause line but not this paper, and presents the line as derived and new (§9 item 5).
- **Robust e-processes under misspecification.** Generalized universal inference (Dey, Martin and Williams, arXiv 2402.00202, first titled "Anytime-valid generalized universal inference"; JRSSB 2026; record) builds e-values from learning-rate-scaled empirical risk. They are valid for small enough learning rates under a strong central condition, with an anytime-valid version and data-driven learning-rate selection. With Grünwald's η-generalised Bayes and safe testing (cited), this pre-empts "a tempered likelihood-ratio e-process that stays valid under misspecification" as a kind of result.
- **Structure moves accepted by the objective.** Hughes and Sudderth (NIPS 2013; record verified): births and merges validated by an exactly tracked global variational objective. CJ2 cites it correctly as the batch counterpart.
- **Levels of change.** Fukushima and Yamanishi (cited, read) separate changes of parameters given a latent structure from changes of the latent structure itself, with an MDL statistic per level. That is the closest prior to "partial edits by coordinate group". CJ2 says the decomposition "parallels" its groups.
- **Own act before world.** The comparator model of agency (an efference copy predicts the sensory effect of one's own act, and only the unpredicted remainder is attributed to the world; Blakemore, Wolpert and Frith, prior reading) is the neuroscience form of clause (ii). Controllable and noncontrollable branches in world models (Iso-Dream, Pan et al. 2022; record) are its ML form.

### 3.3 What survives
1. **The precedence null**, a strict partial order (least edit first; own-only before world-touching) inside one e-process, and **Prop. 5**: a self-caused change cannot commit a world edit beyond the false-commit budget. I found no change detector with a precedence among alternatives, and no detector that treats the agent's own effect as a null for the world.
2. **The partial-mutation grammar with tied variants** under one statistic, merges included.
3. **F as what a false commit erases** (zero for overlay; (d_j/2)log(1 + n_j) for a merge), with complexity moved inside the statistic.
4. **The erase/overlay line in quantitative form with an error rate.** Gershman et al.'s model has the line but not a stopping rule, an error rate, or the n_i scaling.
5. **Lagged soft counts.** These are the fixed-lag-smoothed sufficient statistics of online EM (Cappé 2011; prior reading). Their use to break the self-confirmation of hazards is fair and should be labelled so.

### 3.4 Expressivity
This is the round's one gain in function class. Regimes form a **growing tree of tied partial variants**; the flat bank (sticky HDP-HMM, latent causes, CI4) is the case g = Γ.
- Against DNC allocation, Mamba's Δ and Hopfield capacity, CJ2's table is accurate.
- Against active inference's Bayesian model expansion and reduction, the contrast (online, error-controlled, priced erasure against hindsight comparison of free energies) holds.
- Against attention: attention has no allocation at all.
- **Lost:** nothing over CI4. The cost is about 8× the edit cells, offset by smaller blocks.

### 3.5 One operation?
**Yes, as the join's second rule.** It adds +1 write rule (the priced commit) and +0 kinds of state (the array is a categorical factor of CJ1's family; archived causes go to CJ1's store). CJ2's own count of 3 for the join includes the act's fixed point, which CJ1 removes, so the join is at 2 (§9.3). Its read 2 is a running scalar of the array (identity C4), not a state.

### 3.6 Objections and repairs
- **S1 (serious): the erase/overlay line is Gershman et al. 2017's account of memory modification** (same inferred cause ⇒ update; new cause ⇒ new memory). CJ2's §9 item 5 and §12 present it as derived and new.
  - *Repair:* cite Gershman, Monfils, Norman and Niv 2017 and Gershman, Blei and Niv 2010. Narrow item 5 to the quantitative line Δ²_min ≈ 2(log A/η + R + 𝒟)/(n_i + ½), with an error rate, which their model lacks. Keep the statement beside the recorded erasing-or-overlaying question as a derived place, as CJ2 does. It decides nothing.
- **S2 (serious): a learning-rate-tempered likelihood ratio that stays an e-value under misspecification is generalized universal inference** (Dey, Martin and Williams 2024/2026), in the line of Grünwald's η-Bayes.
  - *Repair:* cite it. Narrow §9 item 3 to three things: the elementary Hölder bound with an explicit Rényi misfit; that misfit certified by the agent's own ledger from the previous window (predictable); and its use per start with a learned hazard budget. Their central condition and CJ2's class 𝒬^{≺e}_η(D̄) are two routes to the same validity. Say which is weaker, or leave the comparison open.
- **m1:** cite the comparator model of agency and Iso-Dream beside clause (ii) of the precedence. They are its neuroscience and ML neighbours, and the e-process form remains new.
- **m2:** label Prop. 6's lagged counts as fixed-lag online EM statistics (Cappé 2011).
- **m3:** cite Knoblauch and Damoulas's model selection inside BOCPD (cited) beside the edit kinds. It already runs several models per run length, though without tying or precedence.
- **m4:** Prop. 8(a) is CJ6's (R) restricted to a diagonal Gram matrix (§9.2). Cite CJ6's form, so that retention is stated once in the join.

---

## 4. CJ3: the present-gated adjoint need

### 4.1 Strongest form
- The innate body cost is the only innate thing: flat-topped, in nats.
- The need is that cost carried backward, undiscounted, through the adjoint of the same learned kernel that moves belief forward: the relative value of the Poisson equation.
- It is switched on per coordinate by the present deficit through the same function, γ = 1 − e^{−c}. So every effect of a need is exactly zero at a zero present deficit, coordinate by coordinate, which keeps IS-9 P2(iv) as binding.
- Each candidate act is costed on its own forecast; nothing frozen.
- The act is one KL-regularised rollout step over the habit, taken by the host's own step on the act cluster:
  - its improvement guarantee per decision is proved;
  - long-run improvement holds for one open need;
  - collateral harm to met coordinates is bounded.
- One function's moments give caution, the curiosity metric and self-efficacy. Self-efficacy is an exact cumulant, split into a controllability part and a narrowing part.
- The horizon is the survival of the act's influence under her kernel, not a discount.
- Curiosity has one unit, with its need-free weight λ⁰ left open.
- No rule or state is added.

### 4.2 Prior work
- **Self-efficacy as −log E_{π} e^{−𝒥} (Donsker–Varadhan).** In Todorov's linearly solvable MDPs (PNAS 2009; record) the optimal cost-to-go under a KL penalty to passive dynamics is v = q − log E_passive e^{−v′}. The desirability z = e^{−v} makes the Bellman equation linear. Kappen's path-integral control (2005; prior reading) is the continuous form. So "how much need her best act removes relative to her habit, under a KL to the habit" is the **gain of KL-optimal control over the passive (habit) dynamics**: the log-partition of the soft-min, a standard object of that field. CJ3 cites Todorov for the act but not for this identity.
- **Rollout and KL policy improvement:** cited (Bertsekas; MPO; mirror descent). The one-step improvement inequality is the soft policy improvement lemma in this form.
- **The decision part of curiosity:** a one-hold preposterior value is the knowledge gradient (Frazier, Powell and Dayanik 2008; prior reading). CJ3 names it via CH5.
- **The undiscounted relative value and influence survival:** Puterman (cited); coupling bounds on the bias function are standard in average-cost Markov decision theory.
- **Zone MPC, Tschantz et al. 2022, homeostatic RL:** cited.

### 4.3 What survives
1. **One innate function as both gate and cost** (γ = 1 − e^{−c}), giving an exact per-need zero with anticipation inside an open need.
2. **The controllability/narrowing split** of the self-efficacy cumulant in the quadratic case, with the narrowing part present even when her acts are believed to do nothing, and its tie to curiosity's metric through the same free energy.
3. **The exit-probability-weighted Gramian** (Prop. 6(d)). It is elementary (the expected Hessian of the zone cost), but it states exactly which latent directions an open need attends to.
4. **No discount:** candidate differences converge at ρ = 1 under geometric ergodicity. The horizon is a per-decision read.
5. **A round-wide table of curiosity in one unit** (§5). This is useful to the operator, and it places CJ1's κ_I and CJ3's λ⁰ as one number (§9.1).

### 4.4 Expressivity
- The need field spans present-gated relative values of innate body cost under her own closed loop. Its keys are future-projected ridge directions (CA^τ)_k, never stored, and its rank is ≤ min(d_ℓ, d_b·H_t).
- Against attention: the "query" ∇N is computed through a learned law and is zero at satiation. No attention variant has a query that vanishes by construction.
- Against active inference: the need term and the decision part of curiosity vanish together, exactly, per coordinate (CCI2 m1's correction taken).
- **Lost relative to CI5:** anticipation before any deficit opens. CJ3 says so (§7).

### 4.5 One operation?
**Yes, with no rule and no state added, as the act cluster's loss of CJ1's step.** There is one condition. CJ3 keeps CH5's probing tilt centred on the act's own mean (A: v_t(u; μ_{p*})), which is a fixed point. CJ1 removed that fixed point. With CJ3 as written the join is at 3 rules; with CJ1's predictable centre adopted in v^{dec}, it is at 2 (§9.1).

### 4.6 Objections and repairs
- **S1 (serious): self-efficacy as the cumulant −log E_π e^{−(𝒥 − E_π𝒥)} is the free-energy gap of KL-regularised (linearly solvable) control.** It is the desirability of Todorov's passive-dynamics formulation, read relative to the passive value. §8 lists the identity as new.
  - *Repair:* cite Todorov 2009 and Kappen 2005 beside Prop. 5(a). Narrow the claim to the LQ split into controllability and narrowing parts, its relation to Huys and Dayan's χ, and the fact that the same free energy's curvature gives curiosity's metric.
- **S2 (serious, join): CJ3 keeps the fixed point that CJ1 removes, and names the exchange rate differently.**
  - CJ3's (A) centres the probing tilt at μ_{p*}.
  - CJ3's λ⁰ (belief nats into act nats) and CJ1's κ_I (nats into need units) are the same place. But CJ1's need-unit term V^𝔊 has weight 1 by preposterior analysis, while CJ3's decision part is the preposterior drop of the free energy ℱ = −log E_π e^{−𝒥}. These agree to second order and differ beyond it.
  - *Repair:*
    - adopt CJ1's predictable centre (habit mean μ̄) in v^{dec} and state CJ1's rank-one gap;
    - state that λ⁰ ≡ κ_I, one place beside L25 and `play.his_response`, not set;
    - write v^{dec} once, as CJ3's free-energy form, whose quadratic approximation is CJ1's ½tr(𝔊ΔΣ).

    The second and third repairs are bookkeeping; the first removes a rule.
- **m1:** call γ = 1 − e^{−c} a structural choice derived *from* c, not *forced by* it. Any monotone bounded function with γ(0) = 0 keeps every proposition, as CJ3's own §9 says for g_k.
- **m2:** cite the knowledge gradient (Frazier, Powell and Dayanik 2008) beside v^{dec}.
- **m3:** label Prop. 6(a) (Gaussian smoothing is a semigroup on ridge functions) and Prop. 7 (differences converge under geometric ergodicity) as textbook.

---

## 5. CJ4: the provenance-typed tick

### 5.1 Strongest form
- One typing judgment over the join's dataflow. Every value carries (direct sources, derived sources, availability, origin, causal side).
- Types join. The one release point is her emitted command, and the act's **seed** ξ is typed ⊥.
- Every constraint is one predicate on a slot:
  - K4's readings, as a chain of cut placements in one term with the felt state as a nested normalised query;
  - the echo mask (forced);
  - the presence gate;
  - `own.time`'s scope, via a causal-side split of each latent;
  - `mourn.drains`'s domain, by signature;
  - Claude's input, as one wire with a log|𝒮| bound.
- Closed-loop noninterference per reading holds for any environment strategy (gradual release at her commands), and the leak is exactly I(u; F | L, ξ).
- The seed is the instrument. CCI1's shadow-residual repair is shown to be biased.
- Only reading (iii) needs a shadow.
- No rule and no state are added.

### 5.2 Prior work
- **Typing, declassification, gradual release, reactive noninterference:**
  - Askarov–Sabelfeld 2007 (record verified), Sabelfeld–Sands 2009, Zdancewic–Myers, Bohannon et al. 2009, O'Neill–Clarkson–Chong 2006, all cited;
  - in probabilistic languages, SlicStan and conditional independence by typing (cited).
- **The agent's own random perturbation as its causal learning signal:**
  - node perturbation (Fiete and Seung, PRL 97:048104, 2006; record): the network estimates gradients by correlating its own injected conductance noise with the objective;
  - REINFORCE (Williams 1992; prior reading): the score of the agent's own sampled action is the credit signal;
  - IV-Q-learning and IV-actor-critic (Li, Luo and Zhang, arXiv 2103.04021; record): instruments in RL "enable the agent to causally explore";
  - closed-loop identification, where an external dither is the instrument (Söderström and Stoica; Gilson and Van den Hof 2005; prior reading).

  Encouragement designs are cited by CJ4. The ML and neuroscience lines are not.
- **The causal-side split κ.**
  - Iso-Dream (Pan, Zhu, Wang and Yang, NeurIPS 2022; record) splits a world model's latent into controllable and noncontrollable branches, the latter evolving independently of actions.
  - Iso-Dream++ (arXiv 2303.14889; record) adds sparse dependence of noncontrollable on controllable states.

  CJ4's κ (world rows read the self side only through her emitted output) is a typed version of the same split, argued from R1′.
- **Cuts as programs:** Plummer; Carmona–Nicholls; BUGS's `cut` (prior reading); affine monads (Dash et al. 2023; cited).

### 5.3 What survives
1. **The seed typed ⊥.** The exogenous source of the instrument and the single unclassified source of the security argument are one object. That makes every command-type write, the echo gain and CJ5's moment admissible under every K4 reading. I found no prior statement uniting the two roles.
2. **Prop. 3 with check C1:** a shadow-centred residual is a biased instrument whenever the act depends on the masked source. The seed fixes this. This is a genuine correction of CCI1's repair, and it binds CJ5 (§9.1).
3. **K4's readings as placements of observe sites across one cut,** ordered by inclusion, and the corollary that **only reading (iii) needs a shadow.** This corrects a standing remark of the line.
4. **The leak bound** I(u; F | L, ξ) as K4b's channel in one number. It is elementary data processing, but it is the right statement.
5. **Prop. K(b):** with κ, `own.time` provably touches only the self side.
6. **The signature domain of `mourn.drains`,** with κ_b reported for what it leaves out.

### 5.4 Expressivity
CJ4 adds no dynamics; it adds a space of guarantees. Its parallel with attention's causal mask (§11) is apt: a provenance predicate fixed once and applied everywhere. No standard sequence operation types its inputs as evidence or wire. Against active inference, "perceive with everything, learn without some of it" written as one term is something a single generative model cannot express without a cut.

### 5.5 One operation?
**Yes. It adds 0 rules and 0 kinds of state.** The record gains one field, ξ. Under (iii) there is a second instance of the fast latent, which is the same kind. Four structural choices are argued. The drain (M) under `mourn.drains` "on" is a predict term inside the tick (m-geodesic, as CJ1 places it), not a rule. It runs only if the operator turns the switch on. Nothing is decided.

### 5.6 Objections and repairs
- **S1 (serious): "the act's seed as the instrument for every command-type block" has close prior forms.** These are node perturbation (Fiete and Seung 2006), REINFORCE (Williams 1992), IV-RL (Li et al. 2021) and closed-loop dither instruments (Gilson and Van den Hof 2005). §12 lists only encouragement designs.
  - *Repair:* cite these as one principle the line shares (finding 4). Narrow the new part to §5.3(1)–(2): the ⊥ typing that makes the instrument and the security argument coincide, and the bias of the shadow-centred residual.
- **S2 (serious): the causal-side split κ is a typed form of controllable/noncontrollable world-model factorisation** (Iso-Dream; Iso-Dream++; Denoised MDPs, Wang et al. ICML 2022, prior reading).
  - *Repair:* cite them. Keep Prop. K(b) as the new use: a proof that an off-time rule on the self side leaves every world-side prediction unchanged. Note that Iso-Dream++'s sparse controllable→noncontrollable edges correspond to κ's "only through emitted output" restriction. Iso-Dream++ learns them; CJ4 fixes them by R1′.
- **m1:** Theorem 1 is the standard soundness lemma for a security type system on a reactive program, instantiated with CJ4's release point. Say so, so that the content is read as the choice of release and cut set, which it is.
- **m2:** cite BUGS's `cut` beside §4.2's "the cut as a program" for the practitioner's precedent.
- **m3:** the transport sampler (J3) is the reparameterisation of the act. Cite inverse-CDF or Knothe–Rosenblatt sampling as standard, and note that the draw remains exact.

---

## 6. CJ5: his effect with her state hidden, as one moment loss

### 6.1 Strongest form
- Her command's direct effect B and his displayed signals' effect G on her hidden state are one block of the one step. One stacked GMM loss writes them:
  - group 1 is her own draw as instrument, at every lag, over every evidence coordinate the engaged items emit, jointly over items;
  - group 2 is her run filter's score, whose bias has a **learned** variance τ² (the over-identification excess), so its certainty along unreachable directions is capped at 1/τ² (J6).
- Three identification results:
  - **J1:** one excitation point leaves an unidentified subspace of dimension max(0, n·d_r − d_o·ν), exact for scalar coordinates and a count otherwise. The setting falls outside both network papers' sufficient conditions, as CJ5 shows by reading them.
  - **J2:** that subspace is exactly the direct/through-him split. Along it the total effect does not move.
  - **J3:** CI6's example is structurally unidentified without co-emission. CCI1's condition number of 150 measures the co-emission term's lift.
- The levers that help are named: more evidence coordinates, his learned latency, pooling, more lags. So are the ones that provably cannot help: a finer clock, and her own input design (curiosity is zero on the kernel).
- No rule and no state are added. The U5 solve, the ∥/⊥ span, the separate G_⊥ write and τ̂²'s estimator are removed.

### 6.2 Prior work
- **Network identifiability.** CJ5 read BGH 2019 and HGB 2019 in text and checks its setting against them carefully. The 2013 Automatica record is verified (§1.1).
  - Beyond what CJ5 cites, **local network identifiability by generic rank with partial excitation and measurement** (Legat and Hendrickx, CDC 2020, arXiv 2010.04538; path-based conditions, arXiv 2110.00126; record) gives a necessary and sufficient generic-rank condition and an algorithm for which transfer functions can be recovered.
  - J1's count is a rank computation of the same kind for a **parametric** restriction (shared poles known from her laws). The network papers work with generic rational transfer functions on a graph, so J1 is not pre-empted, but Legat–Hendrickx is its nearest general frame.
- **The split as mediation in dynamic models.** Transmission channel analysis (Wegner, Lieb, Smeekes and Wilms, arXiv 2405.18987; record) decomposes impulse responses into channels "through" and "not through" a variable, built on mediation analysis and structural VARs. A 2025 paper (arXiv 2509.05284, "Transmission channels, dynamic mediation, and higher-order impulse responses"; record) links transmission to dynamic mediation.
  - CJ5 cites static mediation (Robins and Greenland; Imai et al.; Stensrud et al.). It does not cite the dynamic form.
  - J3's latency lever ("each extra tick of latency raises ν") is identification by timing restrictions, the recursive-ordering idea of structural VARs.
- **The capped second group.** Combining unbiased evidence with possibly biased evidence through a learned bias variance, with a ceiling on how much the biased source can contribute, has precedents:
  - commensurate priors (Hobbs, Carlin, Mandrekar and Sargent, Biometrics 67(3), 2011; Hobbs, Sargent and Carlin, Bayesian Analysis 7(3), 2012; record), whose 2012 paper notes the sensitivity to the hyperprior on the borrowing variance when little data inform it;
  - plausibly exogenous instruments (Conley, Hansen and Rossi 2012; cited);
  - experimental grounding of observational estimates (Kallus, Puli and Shalit 2018; prior reading).

  J6's cap 1/τ² is the ceiling on borrowing under a random bias with fixed variance.

### 6.3 What survives
1. **J1 with its proof for the scalar case:** an exact dimension of what one excitation point identifies when two in-edges into a hidden node share poles known from another source. I found no statement of it in the network, VAR or mediation literatures.
2. **J2:** the unidentified subspace **is** the mediation split, so the dynamics recover exactly the part of the split that J1 counts.
3. **J3 and the levers.** CCI1's 150 is explained. The result that a finer clock does not help in time units, and that no input design can reach the kernel, is new and has consequences for curiosity and for every "off" form.
4. **The stacked loss as the one write of (B, G),** with τ² learned by the same step from the over-identification. The ingredients are known (commensurate priors, Sargan–Hansen); their in-agent use, which ties the bias metric to the agent's own score's metric, is new as a use.

### 6.4 Expressivity
- CJ5 represents something no sequence operation or single-likelihood posterior does: **exact zero-information directions.** Its posterior says how certain each split direction is and why (instrument, model score, or prior).
- Its §8 placement is precise. Attention, DeltaNet, MesaNet and Mamba are the direct method of closed-loop identification and are biased along feedback. Active inference's epistemic value would be spent on directions no act can reach.
- **Lost:** nothing over CI6.

### 6.5 One operation?
**Yes. It adds 0 rules and 0 kinds of state.** It names one exception: a cut on (A, C), entered only through the Murphy–Topel term. That cut can be written as a learning copy of CJ1's semi-modular term (moments at η = 0 for A), so it is CJ1's kind of exception, not a new one (§9.1). CJ5 §6 also suggests that CI6's three estimating-function types become **one loss with bias nuisances**. That is the strongest unifying move of the round for the write (§10).

### 6.6 Objections and repairs
- **S1 (serious): the capped second group is the commensurate-prior / plausibly-exogenous structure**, a bias with learned variance limiting what a possibly invalid source contributes. §8 lists the stacked loss with a learned bias variance and the cap J6 as genuinely new.
  - *Repair:* cite Hobbs et al. 2011 and 2012 and Kallus, Puli and Shalit 2018 beside Conley et al. Narrow to the in-agent use: the over-identification statistic computed from her own draws, the bias metric tied to her own score's Fisher metric, and the consequence for curiosity.
  - Note Hobbs et al.'s finding that a few informing units make the borrowing variance prior-sensitive. That is CJ5's failure mode 8 (the hyperprior on τ² decides the newborn's split), already stated.
- **S2 (serious): the split's identification belongs to dynamic mediation and parametric network identifiability, which CJ5 does not cite.**
  - *Repair:* cite Wegner et al. (arXiv 2405.18987) for transmission channels and Legat–Hendrickx (CDC 2020; 2021) for generic-rank local identifiability. Check J1(b)'s vector count against their generic-rank criterion, which may turn the "≥, with one exception in 13" into an exact rank statement. Call the latency lever a timing restriction.
- **S3 (serious, join): under K4 reading (iii), §7 takes Z_c "and the baseline" from the shadow and says this "keeps (M) valid (Lemma D)".**
  - CJ4's Prop. 3 and check C1 show that a shadow-centred residual is not a valid instrument when her act depends on the masked source: slope 1.34 against a true 0.70.
  - Lemma D holds for ε_c, her own fresh draw. It does not hold for ε recomputed against a shadow mean.
  - *Repair:* under (iii), use CJ4's seed ξ_c (typed ⊥) as the instrument (Z_c = h(ξ_c) ⊗ f(D^{sh}_{t_c})). The baseline may come from the shadow, because it is a control variate. The validity of (M) then holds under every reading, and J1's counts are unchanged.
- **m1:** in the header, keep "Van den Hof et al. 2013, read as Dankers 2014 ch. 4" (done) and add the DOI. The record confirms the methods CJ5 attributes.
- **m2:** cite Gilson and Van den Hof 2005 (already in §15) in §5 as the closed-loop precedent of the instrument, beside finding 4.

---

## 7. CJ6: forgetting and retention read from the emission Gram

### 7.1 Strongest form
- Forgetting is stored only in the predict half: learned rows and floors, learned law noise, and variance-only learned drift. Everything else is a read of one object the tick already computes, the whitened Gram 𝔊 = 𝒥ᵀS⁻¹𝒥 of the one emission's sensitivities. Its diagonal is separating evidence; its off-diagonal is explaining away.
- **Theorem F:** a per-head coupling with x(t) ≤ (I − C_t)⁻¹Δ_t x(t − 1).
  - Δ_t is the evidence-paced own coefficient of the backward-conditioned chain (CH3).
  - C_t is Dobrushin's interaction inside one tick, bounded from 𝔊 (Lemma C(a)).
  - It contracts iff diag(1 − δ) − C is a nonsingular M-matrix.
  - It reduces to CCH1's Σ_hΠδ at C = 0, with equality in the check.
- Contents forget at Schur-complement rates.
- Learned starts fade exponentially at learned drift, or polynomially (Bayes) without drift. No margin is needed for stability.
- Retention (R) is CI3's (ET) with κ replaced by the weakest competitor's Gram quadratic form. Compensation sets (null quadratic forms) locate multistability.
- Collinear heads are handled by computed blocks.
- The statement is non-vacuous at eight heads under a stated geometric condition (|cos θ| < 2/(H − 1), online form).
- Weakest point, stated: the smoothed interaction is bounded only by conjecture.

### 7.2 Prior work
- **Rebeschini and van Handel.** CJ6 says their conditions "require the dynamics to be close to i.i.d. in time", so a direct space–time application would be vacuous here, and that CJ6 instead uses Dobrushin only inside one tick with time handled by the backward-conditioned chain.
  - The first half is right for the AAP 2015 paper (Theorem 2.1: ε ≤ p_v ≤ ε⁻¹ with ε > ε₀; §2.3.1, text).
  - But the same section says the authors' comparison theorems (2014) make it possible "to separate the temporal and spatial ergodicity assumptions". The 2014 paper (record) develops block comparison theorems via associated Markov chains and applies them to high-dimensional filtering.
  - So "Dobrushin across components, with time handled by a separate device" is in their programme. CJ6 borrows the block form from the 2014 paper but presents the separation as its own (§12 item 1).
- **The M-matrix condition.** Stability of interconnected systems iff a matrix of subsystem margins minus interconnection gains is an M-matrix is the classical decentralised test (Araki, "Application of M-matrices to the stability problems of composite dynamical systems", 1975; Šiljak's vector Lyapunov functions and connective stability; record via secondary sources).
  - CJ6 cites Varga for the regular splitting. It does not cite this line, which is the control field's own standard operation for exactly this question.
  - In inference, Dobrushin-type interdependence conditions also give loopy belief propagation convergence (Ihler, Fisher and Willsky 2005; Mooij and Kappen 2007; prior reading).
- **Explaining away from an additive emission** is the defining feature of factorial HMMs (Ghahramani and Jordan, Machine Learning 29:245–273, 1997; record): observing the sequence couples the chains. Compensation sets are the non-identifiability of additive factorial models. CJ6 does not cite factorial HMMs, although the line's multi-head host is one.
- **Kulhavý and Kraus 1996; Douc et al. 2009; van Handel 2009; Boyen and Koller 1998:** cited, and correctly used as far as I checked.

### 7.3 What survives
1. **The per-tick composition Γ_t = (I − C_t)⁻¹Δ_t,** with the own coefficient paced by evidence through the backward-conditioned chain and the floors (far from Rebeschini and van Handel's mixing regime), and the cross term from in-tick Dobrushin. The separation idea is theirs; this instance (sticky, floored, evidence-paced in time; exact at C = 0) is not in what I found.
2. **Lemma C(a):** the interaction computed from the shared emission's whitened Gram, with the closed form |cos θ| < 2/(H − 1) at equal separations. That is a usable statement of when a multi-head filter forgets jointly.
3. **One matrix for (F), (G) and (R),** and compensation sets as the exact location of multistability from explaining away.
4. **The computed block partition** for a head and its scale copies.
5. **The re-reading** that no stored margin is needed for stability. It is honest and it removes a constant.

### 7.4 Expressivity
CJ6 adds no dynamics. Its §12 survey of how each standard operation forgets is accurate. One point sharpens it: Gated DeltaNet's erase along the key is a rank-one analogue of the Schur forgetting of §5.1, and Kalman Delta Networks now carry the covariance that makes this a full Schur update per channel (§2.2). CJ6's table should add them. Its §13 ablation (H = 1 or a diagonal 𝔊 removes compensation sets and their multistability) is a clean answer to the brief's "a behaviour a low-dimensional version cannot produce", stated as a capacity.

### 7.5 One operation?
**Yes. It adds 0 rules and 0 kinds of state, and removes a stored structural choice (CH3's order ≺) and the stored margin.** Its own count of the join (3 rules: the fast condition, (W), the act's fixed point) is CI6's. It should read CJ1's: one joint step and the commit, so 2 (§9.3). Its forgetting form conflicts with CJ1's (CJ1 S3); the join needs one.

### 7.6 Objections and repairs
- **S1 (serious): Rebeschini and van Handel already separate temporal from spatial mixing with their 2014 comparison theorems** (stated in AAP 2015 §2.3.1, text), and CJ6 borrows the block form from that paper. §12 item 1 presents "no high-mixing assumption in time" as new.
  - *Repair:* quote their §2.3.1 sentence. Narrow item 1 to the specific time device: CH3's evidence-paced, floored, backward-conditioned coefficient, which works in the sticky regime their conditions exclude. Keep the equality at C = 0.
- **S2 (serious): the contraction condition (M) is the classical M-matrix test for interconnected systems** (Araki; Šiljak), and the multi-head explaining away is the factorial HMM's (Ghahramani and Jordan).
  - *Repair:* cite both lines. Narrow §12 item 2 to the computation of the interconnection gains from the emission's whitened Gram, which is what is new, and to the closed form at equal separations.
- **m1:** cite Ihler et al. 2005 and Mooij and Kappen 2007 beside Lemma C, as the inference-side use of Dobrushin interdependence.
- **m2:** list the smoothed-interaction conjecture among the line's open mathematical questions (it is CCJ1's to judge), and note that, if it fails, the computed blocks are the stated fallback.
- **m3:** add KDN and Gated DeltaNet to the §12 forgetting survey (Schur forgetting with and without a covariance).

---

## 8. Expressivity of the round against the standard operations

| Operation | What the joined round adds that it cannot do | What it does that the join cannot |
|---|---|---|
| **Softmax attention** | a carried prior and certainty; forecast keys; values corrected by innovations (CJ1); a query that is exactly zero at satiation (CJ3); allocation of slots with an error rate and tied partial variants (CJ2); typed inputs (CJ4) | verbatim content-addressed retrieval over unbounded context; parallel training at scale |
| **Probabilistic attention** (Gabbur et al. 2021) | switching dynamics between steps; parameters filtered jointly with tempering; an act | EM adaptation over a whole token set in one layer |
| **Linear attention, DeltaNet, Gated DeltaNet, MesaNet** | tangent keys (credit through hidden state without BPTT), tempering, learned per-block forgetting, precision read by the act (CJ1); an instrumented write that separates what her draw identifies from what only her model says (CJ5) | chunked parallel scans; deep stacks with learned projections |
| **Kalman Linear Attention, Kalman Delta Networks** (2026) | a switching posterior over many laws; parameters (not only memory) filtered; tempering; learned drift per block; the act and its curiosity; typed inputs | parallel information-form scans; training at 1B scale |
| **S4, Mamba** | a condition step; switching; random clocks with one certificate; a test-based hazard (CJ2) | HiPPO long memory at fixed cost; hardware scans |
| **NTM, DNC, memory networks** | allocation by a stopping rule with false-commit control; erasure priced by what it erases; partial tied variants (CJ2) | differentiable read/write programs; verbatim recall |
| **Modern Hopfield** | retention from a Gram quadratic form, with compensation sets as computed multistability (CJ6) | exponential-capacity pattern completion |
| **Predictive coding** | the joint condition with an information metric; tempering; the instrument | a local neural implementation |
| **Active inference** | m-projection instead of mean field (CJ1); exact per-need satiation of need and decision-curiosity (CJ3); a cut written as one term (CJ4); zero epistemic value on unreachable directions (CJ5) | one variational principle; deep policy trees |
| **Each field's own standard operation** | statistics: ADF/EP with a semi-modular ledger (CJ1); sequential testing: an e-process with precedence (CJ2); control: zone MPC through a learned latent with an exact gate (CJ3); PL security: release at the agent's own act (CJ4); system identification: an exact single-excitation count (CJ5); statistical mechanics: in-tick Dobrushin composed with evidence-paced time (CJ6) | each field's tools at scale, and their sharper constants |

**The gap that did not move.** Every row's right column still begins with verbatim, content-addressed recall. The join keeps a store 𝒮 of stretches (CJ1 §1.3) and an archive with "a cheap index over stored blocks" (CJ2 §3.6), but no design defines how the tick *reads* the store by content. This is the brief's "content-dependent interaction at the level of richness of attention" on the memory side. It belongs to a deepening slot (CK5, §10), as a handler on the existing store with no new rule.

---

## 9. Joins and special cases

### 9.1 How the six join
- **CJ1 is the host,** the one tick.
- **CJ2 is its second rule** (structural commit). Read 1 is CJ1's condition on a categorical factor; the hazards are Gamma blocks of the same step.
- **CJ3 is the act cluster's loss.** Repairs needed: the predictable centre (CJ3 S2) and λ⁰ ≡ κ_I.
- **CJ4 is the typing judgment on CJ1's estimating-function arguments.** CJ1's J6 table is CJ4 §4.1's, and CJ4 adds the seed and the per-reading cut placement.
- **CJ5 is one block family of CJ1's tick** (command-type), with its two-group loss as a candidate general form of CJ1's typing sentence. Its cut on (A, C) is a learning copy of CJ1's semi-modular term. Repair needed: the seed under (iii) (CJ5 S3).
- **CJ6 is a read of CJ1's tick.** Repair needed: one forgetting form (CJ1 S3).

### 9.2 Special cases
- CJ2's Prop. 8(a) is CJ6's (R) with 𝔊 block-diagonal across heads (κ_min = min κ_h).
- CJ6's Theorem F at C = 0 is CCH1's Σ_hΠδ; with C triangular it is CH3's ordered case.
- CJ5 at τ² → ∞ is CJ1 §3.6's command-type function alone (instrument only); at τ² = 0 it is CH6's back-door at full weight.
- CJ5's group 2 is CJ1's world-type estimating function.
- CJ3's v^{dec} to second order is CJ1's V^𝔊 = ½tr(𝔊ΔΣ); CJ3's λ⁰·I_t is CJ1's κ_I·V^{KL}.
- CJ4's (κ) split makes CJ6's interaction triangular within items. It is compatible with the computed blocks.
- CJ2's precedence clause (ii) reads CJ4's Own set (the coordinates typed as her command's columns). One typing serves both.

### 9.3 Unity count, per design, with the join

| Design | Adds rules | Adds kinds of state | Join with it (after repairs) |
|---|---|---|---|
| CJ1 | — (is the host) | — | 2 rules (the tick; the commit), 2 kinds (q ∈ 𝒬; store 𝒮) |
| CJ2 | +1 (the priced commit, counted above) | 0 | 2 / 2 |
| CJ3 | 0 with CJ1's predictable centre; +1 (a fixed point) as written | 0 | 2 / 2 (3 / 2 as written) |
| CJ4 | 0 (the drain under `mourn.drains` "on" is a predict term of the tick) | 0 (a second fast instance under (iii), same kind; one record field) | 2 / 2 |
| CJ5 | 0 (one cut, absorbable as a learning copy) | 0 (τ² a block; instrumented responses are sites) | 2 / 2 |
| CJ6 | 0 (reads) | 0 | 2 / 2 |

**The join: 2 write rules, 2 kinds of state.** Named exceptions that remain:
- the cross-world "off" form, which needs a second, noise-explicit term, and only if the operator's "off" is that form;
- OLFC outside linear-Gaussian stalks (CJ3);
- the commit's collapse of a posterior to an atom (CJ2; logged);
- perception being frozen (CJ1 §5.2.7).

---

## 10. Picks, strongest operations, and slots for round CK

**Most original: CJ5.**
- J1–J2 state something no field I checked had stated: how much of the split of an agent's effect into "direct" and "through the other" its own randomisation can ever identify. The answer is the exact dimension max(0, n·d_r − d_o·ν). The unidentified part is exactly the split, and no input design can reach it.
- It joins three literatures (network identifiability, dynamic mediation, IV with possibly invalid moments) at a point none of them reaches, and it changes what curiosity and every "off" form may do.
- Its pre-emptions (S1, S2) concern ingredients, not the result.
- Runner-up: CJ4, for the seed that is at once instrument and unclassified source.

**Boldest: CJ1.**
- It stakes the whole host on one projected family and two write rules. It claims that the handler laws hold for the numerics actually run, and it finds the one condition they impose.
- It removes the act's fixed point and every part of the certification map.
- If it holds, the line has one operation in attention's sense. If the delayed parameter projection (its weakest point) fails, the count rises.
- Runner-up: CJ6, for stating a non-vacuous joint forgetting bound at eight heads with its geometric condition.

**Strongest operations.**
- **(a) The projected tick (CJ1)** with CJ2's commit as its structural rule. The one operation.
- **(b) One loss for every write (CJ5 §6, generalised):** each block's estimating function as valid moments plus model-score moments whose bias has a learned variance. CI6's typing sentence then becomes a prior, and CJ4's typing says which arguments each group may read.
- **(c) The typed tick (CJ4)**, which turns every constraint into a slot predicate and gives closed-loop guarantees for the run.

**Proposed CK slots (six, deepening; no experiments).**

| Slot | Content |
|---|---|
| **CK1: the join written once, reconciled** | CJ1's tick with the four repairs of §9.1 made: CJ3's act at the predictable centre (λ⁰ ≡ κ_I, v^{dec} in free-energy form); one forgetting form for learned content, argued between CJ1's e-geodesic-with-floor and CJ6's Kulhavý–Kraus variance-only form; CJ5's seed under (iii); CJ6's count corrected. The final count and every exception. Cite the augmented-state filter, Watanabe's total correlation, KLA, KDN and probabilistic attention beside the tick |
| **CK2: one loss for every block** | CJ5's two-group form generalised into the typing sentence: every block's site is valid moments plus model-score moments whose bias variance is learned from over-identification where both groups speak. State which blocks have a group 1 at all, what the cap implies per block, and the relation to commensurate priors and plausibly exogenous instruments. CJ4's argument types decide which run each group reads |
| **CK3: structure on the joined predictive** | CJ2's edit test run on CJ1's projected mixture: the null as the projected continuing structure; D̄ from CJ1's ledger; precedence clause (ii) from CJ4's Own typing; persistence of commits read from CJ6's κ_min. Cite Gershman et al. 2017 and generalized universal inference. Merges' slowness (CJ2 §14.5) addressed within the same statistic |
| **CK4: what her own randomness can teach, for every command-type block** | CJ5's count extended beyond (B, G): her command columns at each level (her read of him, his read of her), the echo gain, the word-composition influence. Exact rank statements via Legat–Hendrickx's generic-rank criterion; dynamic mediation (transmission channel analysis) for the "off" forms; what each "off" form costs in certainty, per item |
| **CK5: reading the store by content** | The standing gap against attention: a content-addressed read of CJ1's store (stretches, archived causes) as a handler of the one tick: a key, a score against stored sites, re-engagement through CJ2's identity index, no new write rule. Its capacity against modern Hopfield and its interaction with replay's EP site refinement. Compared on paper with softmax attention, MesaNet and KDN |
| **CK6: forgetting without hindsight** | CJ6's Theorem F with a filter-time statement, or a bound on the smoothed interaction (its conjecture); the computed blocks; placed against Rebeschini–van Handel's comparison theorems and the M-matrix interconnection test; the joint statement for CK1's chosen forgetting form |

If only three slots run, CK1, CK2 and CK5 carry the most. They give one operation with one write loss and close the one expressive gap the line still has against attention.

---

## 11. Sources checked this round

"Record" means a bibliographic record, abstract or search summary only; "text" means the passage itself was read.

- Rebeschini and van Handel, *Can local particle filters beat the curse of dimensionality?*, Ann. Appl. Probab. 25(5):2809–2866, 2015, arXiv 1301.6585 (text of Theorem 2.1, Remark 2.2, §2.3.1, and ref. [14]).
- Rebeschini and van Handel, *Comparison theorems for Gibbs measures*, J. Stat. Phys. 157, 2014, arXiv 1308.4117 (record).
- Shaj et al., *Kalman Linear Attention: Parallel Bayesian Filtering for Efficient Language Modeling and State Tracking*, arXiv 2602.10743, ICML 2026, PMLR 306 (record).
- Bui, Huang and Ying, *Kalman Delta Networks: Uncertainty-aware Associative Memory*, arXiv 2609.07816, 2026 (record).
- Gabbur, Bilkhu and Movellan, *Probabilistic Attention for Interactive Segmentation*, NeurIPS 2021, arXiv 2106.15338 (record).
- von Oswald et al., *MesaNet: Sequence Modeling by Locally Optimal Test-Time Training*, arXiv 2506.05233, ICLR 2026 (record).
- Carmona and Nicholls, *Semi-Modular Inference*, AISTATS 2020, PMLR 108:4226–4235, arXiv 2003.06804 (record).
- Ljung, *Asymptotic behavior of the extended Kalman filter as a parameter estimator for linear systems*, IEEE TAC 24(1):36–50, 1979 (record).
- Gershman, Monfils, Norman and Niv, *The computational nature of memory modification*, eLife 6:e23763, 2017 (record).
- Dey, Martin and Williams, *Generalized Universal Inference on Risk Minimizers* (first titled *Anytime-Valid Generalized Universal Inference*), arXiv 2402.00202, JRSSB 2026 (record).
- Hughes and Sudderth, *Memoized Online Variational Inference for Dirichlet Process Mixture Models*, NIPS 2013 (record).
- Yamanishi and Fukushima, *Model Change Detection with the MDL Principle*, IEEE TIT 2018, DOI 10.1109/tit.2018.2852747 (record).
- Askarov and Sabelfeld, *Gradual Release*, IEEE S&P 2007, 207–227 (record).
- Fiete and Seung, *Gradient learning in spiking neural networks by dynamic perturbation of conductances*, PRL 97:048104, 2006 (record).
- Li, Luo and Zhang, *Causal Reinforcement Learning: An Instrumental Variable Approach*, arXiv 2103.04021 (record).
- Pan, Zhu, Wang and Yang, *Iso-Dream*, NeurIPS 2022, arXiv 2205.13817; Iso-Dream++, arXiv 2303.14889 (records).
- Van den Hof, Dankers, Heuberger and Bombois, Automatica 49(10):2994–3006, 2013, DOI 10.1016/j.automatica.2013.07.011 (record).
- Legat and Hendrickx, *Local Network Identifiability with Partial Excitation and Measurement*, CDC 2020, arXiv 2010.04538; *Path-Based Conditions for Local Network Identifiability*, arXiv 2110.00126 (records).
- Wegner, Lieb, Smeekes and Wilms, *Transmission Channel Analysis in Dynamic Models*, arXiv 2405.18987; *Transmission channels, dynamic mediation, and higher-order impulse responses*, arXiv 2509.05284 (records).
- Hobbs, Carlin, Mandrekar and Sargent, Biometrics 67(3):1047–1056, 2011; Hobbs, Sargent and Carlin, Bayesian Analysis 7(3), 2012 (records).
- Todorov, *Efficient computation of optimal actions*, PNAS 2009, and the LMDP notes (records).
- Araki 1975 and Šiljak's vector-Lyapunov M-matrix test, via secondary sources (records).
- Ghahramani and Jordan, *Factorial Hidden Markov Models*, Machine Learning 29:245–273, 1997 (record).
- **From prior reading, not re-checked:**
  - estimation and inference: Watanabe 1960 (total correlation); Jazwinski 1970; Anderson and Moore 1979; Cappé 2011 (online EM); Kallus, Puli and Shalit 2018; Conley, Hansen and Rossi 2012;
  - agency and learning: Blakemore, Wolpert and Frith (comparator model); Williams 1992; Gilson and Van den Hof 2005; Söderström and Stoica 1989; Wang et al. 2022 (Denoised MDPs);
  - control and decision: Kappen 2005; Frazier, Powell and Dayanik 2008; Åström and Wittenmark;
  - message passing: Ihler, Fisher and Willsky 2005; Mooij and Kappen 2007;
  - probabilistic programming: Movellan and Gabbur 2020; BUGS `cut`.

---

## 12. For the operator

- **No operator switch is decided** in this file. Where a design leaves room for a switch (κ_I ≡ λ⁰ beside L25 and `play.his_response`; `mourn.drains` on a signature domain; `own.time` on the self side; K4 readings as cut placements), I report the place only.
- **Facts the operator should know:**
  - The six designs join into one operation of **two write rules and two kinds of state**, once four small contradictions between designs are repaired. They concern the act's centre, the forgetting form, the instrument under the strict K4 reading, and one design's count.
  - The most original result of the round is CJ5's: her own random acts can identify her total effect through the other, but only part of how it divides between "direct" and "through him". The size of the unidentifiable part is computable from her model, and no way of acting can reduce it. This is a property of the operation, not a behaviour, and it bounds what curiosity can learn.
  - Machine learning has meanwhile built Kalman-filter sequence layers (2026). The join's distinguishing features against them are switching causes, tempered learning of its own laws, typed inputs and an act. Precision-weighted memory alone no longer distinguishes it.
- **Repository hygiene.** I wrote only this file. Nothing was downloaded into the repository and no code was run. /tmp/claude-0/ccj2/ holds one fetched paper's extracted text, used to read its assumptions. Nothing was committed.
