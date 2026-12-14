# Critic CCC2 on round CC: originality against prior work, and expressivity

Critic CCC2, round CC, 2026-12-14. Angle (00-brief.md, CCC2 row): originality against prior work read in the original; what is genuinely new; expressivity against attention, SSMs, memories and each field's own standard operations.

Bound by problem-core-operation.md, this round's 00-brief.md, brief.md (Goal, Long-term goal, Principles), and the form of critic-CCB1.md. I worked independently of CCC1 and CCC3. Internal consistency (CCC1) and hand-coding (CCC3) are touched only where they change a novelty or expressivity verdict.

**No validation was run.** I ran no simulation, scripted partner, gate or benchmark. I made no numerical checks. The two papers I read in full text (Lee and Seo 2022, part II; Sarkar et al. 2026) were converted to text in /tmp/claude-0/cccc2/pdf/. Everything else was read as an abstract or a primary-source page. §9 lists what I confirmed this round and what is cited from prior reading.

---

## 1. Summary

| | CC1 evidential variational filter | CC2 factorial evidential posterior | CC3 unbalanced-transport state | CC4 spectral conditioning | CC5 lived-connection transport | CC6 driven landscape |
|---|---|---|---|---|---|---|
| Fatal | 0 | 0 | 0 | 0 | 0 | 0 |
| Serious | 2 | 2 | 1 | 2 | 2 | 1 |
| Minor | 4 | 3 | 3 | 2 | 3 | 5 |
| Closest prior (read this round) | Gated KalmaNet (arXiv 2511.21016); Kalman Linear Attention (arXiv 2602.10743); MesaNet; gamma frailty (Vaupel, Manton and Stallard 1979); VB adaptive Kalman filter (Särkkä and Nummenmaa 2009) | Expectation Truncation (Lücke and Eggert, JMLR 2010); Bayesian backfitting (D'Souza, Vijayakumar and Schaal 2004); additive factorial HMMs (Kolter and Jaakkola 2012) | PHD filter (Mahler 2003); proximal-recursion filters (Halder and Georgiou 2017–2019); WFR particle flows (Yan, Wang and Rigollet 2024; Chizat 2022); OSPA cutoff (Schuhmacher, Vo and Vo 2008) | online DMD (Zhang et al. 2019); Kalman-filter DMD (arXiv 1804.00143); recursive Koopman with covariance regulation (arXiv 2606.15317); SIFt-RLS (Lai and Bernstein 2024); planning as inference | linear NCDEs and SLiCE (Walker et al. 2025, eq. 4); recurrent fast-weight programmers (Irie et al. 2021); AntisymmetricRNN; 2026 holonomy preprints | Lee and Seo 2022 (Gibbs-invariant non-reversible metastability, part II); birth–death Langevin (Lu, Lu and Nolen 2019); particle-flow and feedback particle filters; Boltzmann learning |
| Novelty that survives | a **mixture** of competing filters with existence on two frailty clocks as a sequence state; Fisher-weighted volatility; FD-tied reversion | a proper predictive beam density whose prior read is multi-head attention; persistent, counted additive items; the act and the need's pairwise inhibition over joint assignments | a recurrent unbalanced intensity state with births derived from the HK cone (the 2δ²/Δt threshold); two separate signed surprises | **N1** (forgetting indexed by the operator's canonical spectrum) survives. N2 does not as stated. N3 and N4 are narrowed | a lived, point- and direction-keyed Lie-algebra 1-form (curvature written by surprise); the Finsler 𝔯/𝒟 split | **κ as a memory device** (lag = unabsorbed work); the landscape fitted to its own driven occupation with a coarse negative phase and a Poisson-fitted order |

**Picks.** Most original: **CC6**. Boldest: **CC5**.

**Strongest operation(s).** Still the evidential filter, **CC1 with CC2 as its composition layer**, for depth and closure. Its novelty is narrower than it says (§2.3). The strongest new-start line is **CC4 joined with CC5**: an estimated transport. CC4's Bayesian operator write is CC5's lived connection with a second-order write and an uncertainty (§8.2).

**Joins (§8).**
- CC2 is a layer on CC1 by construction.
- CC3 and CC6 are two members of one class: Wasserstein–Fisher–Rao flows on a measure state. CC6's κ and CC3's δ play the same role.
- CC4's Level B is a linear CDE whose generator is estimated online, which is CC5's lived half with an RLS write.
- CC1's latent item is CC4's operator at one item.

---

## 2. CC1: the evidential variational filter (EVF)

### 2.1 Strongest form

Her state is a bank of item posteriors. Every tick is one filter step of one generative model:
- **predict** pushes the items through a learned transition: survival on two clocks, OU reversion to the innate field at a rate tied to the item's own volatility by fluctuation–dissipation, Ma–Chen–Fox circulation on the latent, and a KL-barycentre gate;
- **update** is Bayes' rule as a unit mirror step in natural parameters;
- **test** is an exact ADF projection of the clocks.

All learned departures live in the transition, so no learned map can create certainty (Prop. 6). Two derived claims carry the round:
- the modern linear-time layers are this filter with the Fisher information discarded (Longhorn), first-order (DeltaNet), unsolved (GLA), frozen at steady state (S4) or with a frozen gain (Mamba);
- power-law survival is kept exactly under uninformative tests.

At its strongest, the design shows the CA/CB line can be written as an honest Bayesian filter with one exception, the ADF existence block.

### 2.2 Prior work, read this round

**The Kalman reading of modern layers is already published.**
- **Gated KalmaNet (GKA)** (arXiv 2511.21016, Nov 2025) grounds a sequence layer in the Kalman filter and computes the exact Kalman gain from the full error covariance. Under a steady-state assumption it reduces to online ridge regression. Its abstract states that **DeltaNet, Gated DeltaNet and Kimi Delta Attention approximate the Kalman recurrence under an identity error-covariance assumption.**
- **Kalman Linear Attention (KLA)** (arXiv 2602.10743, Feb 2026) runs the Kalman filter in information form as a parallel associative scan and carries explicit belief uncertainty, as a drop-in alternative to GLA and Mamba-style mixers.
- Neither is cited in CC1. MesaNet and test-time regression are.

**Existence clocks are gamma frailty.**
- Vaupel, Manton and Stallard (1979) introduced gamma frailty. Given survival with cumulative hazard H, a Gamma(α, β) frailty posterior is Gamma(α, β + H). Population survival is (1 + H/β)^{−α}, the Lomax power law, and a death adds one to the shape.
- CC1's (S1), Prop. 5(a) and Prop. 5(c) are exactly this conjugacy, one copy per clock.
- Survival on two time scales is the Lexis or multiple-time-scales problem of survival analysis (from prior reading). CC1 cites Kahana and Adler and Anderson and Milson, not the frailty literature where the update is textbook.

**Volatility learning with IG posteriors inside a Kalman filter is the VB adaptive Kalman filter** (Särkkä and Nummenmaa 2009, confirmed), extended to IW process-noise covariances (Huang et al. 2017, from prior reading). CC1 cites Behrens, Mathys and Piray–Daw instead.

**The rest.**
- Ma–Chen–Fox (2015) is confirmed and correctly used.
- Caron, Davy and Doucet (UAI 2007; arXiv 1206.5254, confirmed): time-varying DP mixtures via a generalised Pólya urn, with MCMC and SMC inference. It is correctly cited as the closest prior for born, dying and drifting components.
- Smith 1979, Kulhavý–Zarrop and West–Harrison (prior reading) are cited correctly. "Learned departures in the evolution step" is how DLM discount factors have always been placed.

### 2.3 What survives

1. **A mixture of competing filters**, each with existence and two-clock frailty, content-addressed by untied keys, used as a sequence state and trained through its own prediction-error decomposition. GKA and KLA are **one** filter. MesaNet is one regressor. Caron–Davy–Doucet is sampled and not a sequence layer. This is the real contribution, and §9.2 item 1 should be re-centred on it.
2. **The Fisher-weighted volatility EM** (k² weights). With it, nothing accrues at 10 Hz and the volatility learns only from gaps. VB-AKF has no such weighting. It survives as a variant.
3. **FD-tied reversion**: reversion rate = ½ν₀ × the item's volatility, with stationary law the innate item. The stretched exponential is the Laplace transform of the IG posterior. Small, but new in this use.
4. **Opportunity time as the key likelihood ratio ϖ.** New as a definition. Its reading of Mamba's Δ is an interpretation, not a result.
5. **Prop. 4 (every stable LTI SSM is a steady-state Kalman–Bucy filter)** is the inverse filtering problem, as the designer says. Its use is legitimate, but it is not a novelty.
6. **"The modern layers are this filter with the Fisher information discarded / unsolved / frozen."** Not new as a hierarchy: GKA states it for the delta family. New only where it extends further: GLA as "never solved", Mamba as a frozen gain over opportunity time, S4 as steady state.

### 2.4 Expressivity

- **Against attention.** The read is softmax attention for single-key items (CCB1 m3, now repaired by derived augmentation). The design adds completion of any coordinate and items that end and come back. It still cannot recall an arbitrary old token verbatim.
- **Against SSMs, GKA and KLA.** Per item it is at least GKA. Across items it is multimodal, which a single Gaussian filter (KLA, GKA) cannot be: two incompatible expectations are two items, not one widened Gaussian.
- **Against memories.** "Usage" becomes tested survival. That is a genuine semantic difference from DNC allocation.
- **Not represented:** composition (CC2's slot); cross-item latent covariance; and order, beyond what the latent rotation carries. CC5's non-solvable group tracking is out of reach, since the latent transition is a single dissipative generator per item.

### 2.5 Objections and repairs

**S1 (serious): the headline hierarchy is pre-empted.** §9.2 item 1 and §4.3 present "modern layers = the filter minus X" as the design's reading. GKA (2511.21016) states it for DeltaNet, Gated DeltaNet and KDA. KLA (2602.10743) gives the information-form Kalman layer with uncertainty.

*Repair:*
- Cite both.
- Restate the claim as what the mixture adds over one exact Kalman layer: multimodality, existence, per-item clocks and content-addressed competition.
- Derive one thing a single GKA or KLA filter cannot represent and the mixture can. A candidate is a bimodal one-step predictive under held context, which no single Gaussian filter gives.
- Say whether the item bank admits KLA's associative-scan form for training. Lazy prediction and per-item conjugacy suggest it does within a window, conditional on fixed responsibilities. This is a concrete thing to derive.

**S2 (serious): Prop. 5 and (S1) are gamma frailty, so "exact power-law survival on two clocks" is classical per clock.**

*Repair:*
- Name the frailty model and cite it (Vaupel et al. 1979; Hougaard's frailty texts, from prior reading).
- Keep as new only: the **two-clock** frailty with ending as dormancy rather than removal; the test by the item's own mixture likelihood ratio (A); and the exposure rewind as the representation of partial evidence.
- The rewind deserves its own statement: is "rewind u so that φ(u·e) = A*" the exact posterior's family or a further projection? Prop. 5 says the moment match plus the rewind keeps (α, β). Show what is lost when both clocks have non-zero exposure (CCC1 may already cover this).
- The mean-field diagnosis (VB loses the existence–rate correlation; EP/ADF keeps it) is correct and standard (Minka 2001). Present it as a reason, not a finding.

**m1: (V) is VB-AKF in another weighting.** *Repair:* cite Särkkä–Nummenmaa and Huang et al.; claim only the k² Fisher weighting and the two clocks.

**m2: "Bayes default in the update, learned doubt in the transition" (§9.2 item 1, first half) is DLM practice** (discounting in the evolution: Smith 1979; West and Harrison 1997). The designer cites both but still calls the principle new. *Repair:* claim its consequence (Prop. 6 for every θ inside a neural sequence state), not the principle.

**m3: the CB1/CB2 lineage leaves §9.1 thin on the frailty, VB-AKF and GKA/KLA neighbours, the three closest.** *Repair:* add them to the table.

**m4: "Mamba via opportunity time" is a reading.** *Repair:* keep it marked as one (§9.2 already flags items 4–5 as readings). Do not count it toward novelty.

---

## 3. CC2: the factorial evidential posterior

### 3.1 Strongest form

One normalised density over the next content:
- a gated hierarchical mixture of **additive** item contributions, one item per head, with a shared noise floor and per-item excess variability;
- its prior (key-only) read is exactly multi-head attention.

Given partial content, the tuple posterior is a Potts field whose coupling is minus the Gram matrix of contributions: explaining away, as LCA's inhibition.

The write is the exact marginal information share (A1) under that posterior. Its fixed point is backfitting.

A beam over tuples gives a bound whose gap is the posterior mass outside the beam, so coupling inside the beam is never penalised.

Two layers store exactly the interaction contrast (Frisch–Waugh–Lovell). The act runs over joint assignments, where the need induces pairwise inhibition between items that relieve the same deficit ("no double relief").

At its strongest, this is the first design in the line that can predict **out of the hull** of everything stored and can blame surprise on the least certain factor.

### 3.2 Prior work, read this round

- **Expectation Truncation** (Lücke and Eggert, JMLR 11:2855, 2010, confirmed) does EM for multiple-cause generative models with the posterior restricted to a preselected set of joint hidden-cause states. It gives a variational bound whose gap is the excluded posterior mass. Truncated variational EM generalises it (Lücke and coworkers, from prior reading). **CC2's §3.3 proposition is this.** The beam's "propose by mean-field score, rescore exactly" is ET's preselection.
- **Bayesian backfitting** (D'Souza, Vijayakumar and Schaal, ICML 2004, confirmed) gives backfitting a probabilistic EM form: each additive branch gets a hidden target, and the residual is shared among branches in proportion to their variances. CC2's (A1), "the count is an information share whose fixed point is backfitting", is this mechanism in conjugate natural parameters.
- **Additive factorial HMMs** (Kolter and Jaakkola, AISTATS 2012, confirmed) are additive per-chain contributions with a joint posterior and a structured approximation. That is the closest temporal additive model. Cooperative VQ, factorial learning (Zemel and Hinton 1994; Ghahramani 1995) and the IBP linear-Gaussian feature model (Griffiths and Ghahramani 2005, from prior reading) are the static cores, and CC2 names the first two.
- **Sanford, Hsu and Telgarsky** (arXiv 2408.14332, confirmed): a one-layer transformer needs hmp = Ω(n) for induction heads, while two layers need O(1) size. That is a **size** lower bound by communication complexity. CC2's Prop. 3 is a **representational identity at fixed items**: zero interaction contrast. The two are analogous but not the same kind of separation, and §5.2 should not present them as parallel results.

### 3.3 What survives

1. **The prior read equals multi-head attention exactly** (X7), and the posterior over joint assignments is an exact Potts field over **persistent, evidence-counted, content-addressed items written online**. No neighbour has the attention correspondence, persistence and counts together.
2. **The predictive beam.** A beam chosen from the gate alone gives a **proper density** for the outer loss. ET truncates the posterior for learning. A separate prior-chosen truncation that makes the training score proper is new as far as I found.
3. **The act over joint assignments and the need's pairwise inhibition (S2).** The algebra is a quadratic expansion, so it is not deep. But "a deficit selects a combination whose sum meets it, not every relieving item" is a property no prior act rule in this line has, and I found it nowhere else.
4. **The factorial dichotomy's corollary:** a one-energy variant writes the wish into the most mobile factors first. This is a genuine new consequence.
5. **The calibration reading of g's gradient.** The gradient itself is the Fisher identity (posterior minus prior expectation of the sufficient statistic). Reading it as "expected relief against realised relief" is new.

**Does not survive as new:** the beam bound (ET); the count algebra as backfitting (Bayesian backfitting); the additive generative core (cooperative VQ, factorial learning, additive FHMMs); the universality of two layers. The last is tabulation: with one upper item per cell, any table is reachable.

### 3.4 Expressivity

- **Against multi-head attention.** It contains it as the prior read and adds the posterior. The out-of-hull result (Prop. 1) is the cleanest expressivity statement of the round against independent heads.
- **Against transformers in general.** A transformer's output projection is also additive over heads, so it is not hull-bound either. The difference is not out-of-hull reads. It is that CC2's additivity is in a **density written by living**, with explaining away in the write.
- **Not represented:** order (none beyond the per-item filter); interactions above the second layer without more layers; continuous factor values (items are discrete per head, so a continuous magnitude needs many items or the latent block).

### 3.5 Objections and repairs

**S1 (serious): novelty claim 3 (the beam bound) is Expectation Truncation.**

*Repair:*
- Cite Lücke and Eggert (2010) and truncated variational EM.
- Keep as new only the **predictive** beam that makes the outer loss a proper density, plus its use for the act.
- Better still, use ET's known results on preselection quality to set m and k, instead of leaving them as budgets.

**S2 (serious): novelty claim 1's write is Bayesian backfitting, and the generative core is cooperative VQ / additive FHMM.**

*Repair:*
- Cite D'Souza et al. (2004) and Kolter and Jaakkola (2012).
- Re-centre claim 1 on what neither has: the attention-exact prior read; persistent items with per-item evidence and clocks (via CC1); online writes.
- Derive one property of the **online** conjugate share that batch Bayesian backfitting lacks. A candidate is protection of established factors against a single surprise, Σ_h P_h/V ≤ 1, under drift.

**m1: Sanford et al. is a size bound, not an identity.** *Repair:* call Prop. 3 an ANOVA identity of the additive model and the transformer result an analogy.

**m2: the ADF product projection drops the negative cross-covariance created by explaining away** (Boyen and Koller, acknowledged). This weakens "explaining away in the write". The write splits the surprise correctly once, but the next tick forgets that the two contributions trade off. *Repair:* keep a low-rank cross-precision only among items co-selected in the beam. That costs O(k·H²) per tick and keeps the trade-off.

**m3: "two layers are universal" is trivial as stated.** *Repair:* drop it as a claim, or replace it with a parsimony statement (how many upper items for an interaction of order s). That one has content.

---

## 4. CC3: unbalanced-transport state

### 4.1 Strongest form

Her state is an unnormalised measure on a learned space. Each tick takes one HK (WFR) JKO step of a learned free energy, starting from the state's own predicted measure, with step length equal to real elapsed time:
- the main term is typed entropic unbalanced OT between the state and the present measure;
- a crowding/self-excitation interaction W = κ − k;
- a holding potential V.

From the one argmin:
- **transport** (a two-sided Sinkhorn cross-attention write);
- **reweighing** in √-mass;
- **births**, wherever the first variation falls below −2δ²/Δt.

HK's cone fixes where modification ends and creation begins (πδ). The act is mean-shift attention with Sinkhorn biases. Two marginal defects (unexplained present mass, unmatched held mass) are separate surprises.

### 4.2 Prior work, read this round

- **The PHD filter** (Mahler 2003; prior reading) is correctly named the closest classical relative.
- **Filters as proximal (JKO-type) recursions.** Halder and Georgiou derive the Kalman–Bucy filter (CDC 2017; arXiv 1710.00064, Fisher–Rao proximal operators) and the Wonham filter (arXiv 1909.05827) as small-step limits of proximal recursions, all confirmed. Laugesen, Mehta, Meyn and Raginsky (2015) and the feedback particle filter treat the Bayes update as a gradient flow or transport (prior reading). **CC3 does not cite this line,** which is the closest prior for "the JKO step as a recurrent state update driven by a changing present".
- **WFR particle flows.** Yan, Wang and Rigollet (Ann. Stat. 52(4), 2024, confirmed) compute the Gaussian-mixture NPMLE by a WFR flow realised as interacting particles that update weights and locations, and note that EM is the Fisher–Rao special case. Chizat's conic particle descent is the same mechanism. Both are named.
- **Dynamic UOT learned from data.** WFR-FM (ICLR 2026, arXiv 2601.06810) learns velocity and growth fields from snapshots. That is not a recurrent state, which matches the designer's search.
- **The transport/creation boundary.**
  - The πδ cutoff is a theorem of HK (Liero, Mielke and Savaré), as CC3 says.
  - Multi-object filtering uses the same idea as a metric: OSPA (Schuhmacher, Vo and Vo, IEEE TSP 2008, confirmed) assigns at distance min(d, c) and charges c per unmatched object, so beyond the cutoff a mismatch counts as a cardinality error.
  - Partial OT (Caffarelli–McCann; Figalli, prior reading) is the continuous analogue.

### 4.3 What survives

1. **A recurrent state that is an unnormalised intensity, updated by one unbalanced JKO step from its own prediction**, with births derived from the argmin. That includes the **2δ²/Δt demand threshold**, which ties the creation threshold to elapsed time and is not in PHD, OSPA or the WFR flows. This is new.
2. **Two marginal defects as distinct surprises**, structurally unmerged. PHD has both terms (missed detection, clutter/birth), but not as a learned, differentiable state read-out. Partly new.
3. **Per-type plans so that binding is co-explanation.** A good structural argument, and new in this form.
4. **Content-located relaxation fields as time scales that mass can slide along** (§5.2). New as a reading of ρ^s(x).

**Narrowed:** "filter on measures by proximal step" (Halder–Georgiou); "derived novelty boundary" (a property of HK, OSPA's cutoff in spirit). Its use as an allocation rule survives.

### 4.4 Expressivity

- It holds **amount**, which no normalised posterior and no attention weight holds. Against linear attention it keeps the measure, not a moment (correctly argued).
- It is weak on **order**: a measure is orderless, as the designer says.
- It has **no calibrated uncertainty**: the reweighing is not Bayes.
- Against PHD it loses the per-measurement likelihood normalisation's semantics. It gains transport and differentiability.
- Its expressivity in the act is a Hopfield/mean-shift retrieval with mass and Sinkhorn priors. That is a real extension of the retrieval (an occupancy correction), but it is one-step.

### 4.5 Objections and repairs

**S1 (serious): the proximal-recursion filter line is missing, and with it part of the claimed novelty.**

*Repair:*
- Cite Halder–Georgiou and the feedback-particle-filter / gradient-flow-Bayes line.
- State the limit in which CC3's step **is** a known filter. In particular, derive whether, as ε → 0 and with a Gaussian-likelihood cost c = −log g, the reweighing part reduces to the PHD update D⁺ = (1 − p_D)D + Σ_z p_D g D/(κ + ∫p_D g D). The matched fraction s would then play p_D·g/(…).
- A clean reduction would turn the PHD analogy into a containment, which is worth more than the analogy.

**m1: the cone threshold is HK's, and OSPA/partial OT carry the same modify-or-count trade-off.** *Repair:* claim the allocation rule and the Δt-dependent demand threshold, not the boundary.

**m2: births at amortised inverses with W₂ quantisation on overflow are engineering choices beside a clean argmin.** *Repair:* state that the operation is defined on M₊(X) and that the particle births are its discretisation (the design half-says this). Then derive the quantisation's error in HK, not W₂, since the state's geometry is HK.

**m3: "explaining away by mass conservation" overlaps slot attention's normalisation and OT slot attention (MESH), which the design cites.** *Repair:* the two-sided soft normalisation is the difference. Give the limit (ρ^in → ∞, ρ^s → ∞) in which it becomes Sinkhorn attention (Sinkformers), and the limit in which it becomes one-sided softmax.

---

## 5. CC4: spectral conditioning on a learned transfer operator

### 5.1 Strongest form

Her slow state is an MNIW posterior over an input-affine Koopman operator on a learned lift, written by RLS on her own lived transitions. Its forgetting is a learned function q_θ of the estimate's own canonical correlations: modes that have proved predictable can be protected.

Her fast state is a Gaussian over lifted observables. One primitive (spectral predict, then Schur conditioning) does five things:
- filters perception;
- reads any horizon through the functional calculus (powers, normalised resolvents = successor representation);
- reads the other through tied lifts;
- acts, by conditioning the input on a set-point pseudo-observation with a precision that vanishes at satiation;
- spans gaps by a learned spectral clock c_θ(Δ).

The outer loss is the online whitened residual, whose batch limit is VAMP-2.

At its strongest, this is the only design in the round whose state is **its own dynamics**, so composition with itself is a read rather than depth.

### 5.2 Prior work, read this round

**N1 (spectral forgetting).**
- Online DMD (Zhang, Rowley, Deem and Cattafesta 2019, confirmed) uses a scalar weighting factor.
- RLS with multiple forgetting factors gives one per parameter (arXiv 1503.07338).
- Variable-direction forgetting forgets only in the singular directions of new information (arXiv 2003.03523).
- SIFt-RLS (Lai and Bernstein, arXiv 2404.10844, confirmed) forgets only in the regressor's information subspace, with covariance bounds.
- Covariance-regulated recursive Koopman learning (arXiv 2606.15317) handles windup in online Koopman RLS.
- Kalman-filter DMD (arXiv 1804.00143) puts process noise on the operator.

**None indexes forgetting by the estimator's canonical (Koopman singular) spectrum.** N1 survives.

**N2 (spectral clock).** A deterministic monotone time change of an estimated semigroup is a time change in the sense of Bochner subordination and operational time (prior reading). With c(Δ) = a·log(1 + Δ/τ), the per-mode power law follows by one line. The power law is assumed in c_θ's family, not derived. Learned time warps for irregular sampling are common in SSMs (S5's per-step Δ) and are CC5's own F1 repair.

**N3 (one conditioning primitive for filter, read, act).**
- Acting by Gaussian conditioning on desired future observations is planning as inference (Attias 2003; Toussaint 2009, prior reading), and in the linear-Gaussian case the LQG/Kalman duality.
- Kernel Bayes and kernel Kalman rules are named.
- What remains is that **the predict half is always a spectral function of the same estimated operator**, together with the reading of the other through tied lifts in the same Schur step.

**N4 (VAMP as the outer loss of a carried, forgetting estimate).** VAMPnets (Mardt et al. 2018) and Wu and Noé (2020) are batch. I found no online carried version. N4 survives as a combination. Note that the whitened residual is the quadratic part of the innovation likelihood (the prediction-error decomposition, Schweppe 1965) without its log-determinant. That makes it VAMP-like only because the whitening uses the model-implied covariance.

**Neighbours the design did not name:** the Koopman–Kalman and recursive-Koopman papers above, and SIFt-RLS by its paper (it is named, by its authors).

### 5.3 What survives

1. **N1**, the strongest originality claim of the round among the operator-theory ones.
2. **Forgetting the residual covariance at q_θ(0)**, "the rate of a mode with no predictability". A tidy tie, and new.
3. **N4** as a combination.
4. **Horizon reads by the functional calculus of a living estimate**, including the normalised resolvent of the body block as a discounted future deficit. KARL uses the Bellman identity offline with reward. Here it is a satiable act on a lived estimate, which is new in use.

**Does not survive as stated:** N2, and N3 in its general form.

### 5.4 Expressivity

- **Against SSMs.** An SSM whose transition is **estimated online from lived transitions** and keeps changing, with eigenvalues as time scales. That differs in kind from S4 and Mamba, and also from GKA and Mesa, which estimate an associative map, not dynamics. Online DMD has it without any of Level B.
- **Against attention.** It has no winner-take-all recall and no multimodal density (L1, L2, stated honestly). It is the weakest design of the round on episodic specificity.
- **Against Hopfield.** The pseudo-inverse sequence-rule identity (K = C₁₀C₀₀⁻¹) is correct and well used.
- **Against CC5.** CC4's fast state m_{t+1} = κ(K_t(a_t)) m_t is a product of input-selected matrices: a linear CDE driven by ψ(a). So CC4 contains the abelian-to-general input-driven product structure of CC5's slow half. It lacks areas (order within a tick) and point-dependent connections, and it has what CC5 lacks: a posterior over the generator (§8.2).

### 5.5 Objections and repairs

**S1 (serious): N2 does not survive as stated.** It is a deterministic time change of the semigroup with a log family that builds in the power law.

*Repair (this would make it new):*
- Make the clock **random**: a subordinator whose law is a posterior fitted from gap pairs. A Gamma-mixed exponential clock, for instance, gives per-mode Lomax decay with exponent set by the clock posterior and the mode's log|λ|.
- Then the power law is a consequence of uncertainty about how much "operational time" a gap contained, which joins CC1's frailty clocks to the spectrum. That is a genuinely new statement.

**S2 (serious): N3 is planning as inference / LQG duality in a lifted model.**

*Repair:*
- Cite Attias and Toussaint.
- Narrow N3 to "predict = spectral function of the one estimated operator" across all uses.
- Derive the one property that follows from it and from nothing else, for instance that the act's pull through r_γ(K̄) is invariant to the lift's gauge.

**m1: the honest naming of nearest RLS forgetting work could be sharper.** SIFt-RLS and variable-direction forgetting forget along **excitation**. N1 forgets along **predictability**. Say also that the two compose: q_θ(s) applied inside the information subspace. That would also bound windup without the Λ₀ floor.

**m2: the "power law" and "temperament as top canonical subspace" illustrations rest on q_θ learning to protect high-s modes.** Nothing in the objective within a 600-tick window rewards protection at day scales. This is the shared horizon gap: CC1, CC3, CC5 and CC6 all have it. *Repair:* state it as such, and as a switch site.

---

## 6. CC5: lived-connection transport (LCT)

### 6.1 Strongest form

Her state is an element of a block-lower-triangular matrix monoid: key frame, value frame, and the Hom block of content. Each stretch of experience acts by right multiplication with its transport under a connection, computed by a depth-2 Magnus step on the increment and Lévy area:
- a **signed** part in the reversible subalgebra (so ⊕ so) ⋉ Hom;
- an **unsigned** Finsler dissipation.

The connection has two halves:
- a **slow** half, learned by gradient;
- a **lived** half, written online by the transport's own prediction error as Lie-algebra corrections keyed by place and direction.

So surprise writes curvature where it happened. DeltaNet is exactly right composition in this group. Order is non-commutativity, retrace cancels writes but not forgetting, and credit decays exactly as retention.

At its strongest, the one-sentence summary is apt: *attention retrieves vectors and sums them; this retrieves transformations and composes them, and living writes the law of composition.*

### 6.2 Prior work, read this round

**Linear NCDEs and SLiCE.** In SLiCE (Walker et al. 2025, eq. 4, read in the HTML), the hidden state is h_t = h₀ + ∫ Σ_i A^i_θ h_s dω^{X,i}_s, with constant learned A^i, and in the experiments ω^X = X. Linear NCDEs are therefore **already driven by signed increments of the input path.** It follows that:
- retrace cancellation holds for them;
- loops give holonomy through [A_i, A_j] at the area level;
- Log-NCDE uses the bracket term exactly as (2.2) does.

CC5's statement that existing linear recurrences use "only a 0-form times dt" (§3.1) is true of Mamba, GLA and DeltaNet. **It is not true of linear NCDEs and SLiCE,** which the design itself names as closest.

**Fast weights on the transition.**
- Recurrent fast-weight programmers (Irie, Schlag, Csordás and Schmidhuber, NeurIPS 2021, confirmed) write the **recurrent** fast weight matrix online by a delta rule.
- Ba et al. (2016) fast weights and differentiable plasticity (Miconi 2018) are Hebbian or plastic recurrent dynamics (prior reading).
- TTT and Titans train an inner model online, as the designer says.

So "the law of state change written online" has ancestors. What they write is a matrix used at every step, not a 1-form keyed by place and direction.

**Skew plus dissipation.** AntisymmetricRNN (Chang et al., ICLR 2019: W − Wᵀ − γI), unitary and orthogonal RNNs, and port-Hamiltonian/LinOSS forms (prior reading) are the skew-minus-PSD split in recurrent nets.

**The 2026 holonomy preprints the designer flagged** (checked this round):
- arXiv 2601.05240 (Sung, "Robust Reasoning as a Symmetry-Protected Topological Phase"): a "Holonomic Network" with non-Abelian braiding for S₁₀ variable binding. Nothing is written online, as far as the abstract shows.
- Zenodo 18883346 (Davis, "Geometric Token Transport", Marcella): h_t = R_t h_{t−1} + x_t with input-computed rotations, **no dissipation** (spectral radius 1), and a connection fixed after training.
- Zenodo 18247940 ("Holonomy Transformer"): attention via parallel transport with holonomy costs.
- arXiv 2610.37656 ("Attention as Lattice Gauge Theory") and arXiv 2610.34945 (Sarkar, Mukherjee and Sato, read in full text): standard attention is the flat-connection sector, and relations must be supplied as transports. The second derives width bounds from representation theory, including commutator and lower-central-series caps for commutative and signature readouts.
- ICLR 2026 "Gauge-invariant representation holonomy" (Sevetlidis and Pavlidis, arXiv 2601.21653): a diagnostic, not an architecture.

None writes its connection online from prediction error. None splits signed transport from unsigned dissipation. **CC5's two core claims survive against them.** But the framing "attention is a flat connection and cannot represent holonomy" is now standard in this preprint cluster, and the cap results of 2610.34945 bear directly on CC5's §3.2 claims about which group a head can track.

### 6.3 What survives

1. **The lived half: an online-written, Lie-algebra-valued 1-form keyed by base point and direction, read linearly in the increment.** Surprise adds curvature at the place and direction of experience. RFWP writes a recurrent matrix. TTT writes an inner function. Neither writes a connection whose retrace is signed and whose loops leave a holonomy. This is new, and it is the design's core.
2. **The Finsler 𝔯/𝒟 split with 1-homogeneous dissipation**: retrace undoes content but not forgetting, and credit decays exactly as retention. The skew/PSD split is known; the length-homogeneous dissipation and its retrace argument are new.
3. **Retention as learnable rotation into protected directions.** A small but clean new reading.
4. **Point-dependent connection a(p) on a learned base.** SLiCE has constant A^i, so CC5's slow half is an inhomogeneous linear CDE, whose curvature includes ∂_i a_j − ∂_j a_i beyond the brackets. Partly new.

**Does not survive:** §3.1's containment as "LCT adds spatial components and areas". Linear NCDEs, SLiCE and Log-NCDE have both.

### 6.4 Expressivity

- **The strongest state-tracking expressivity of the round.** Non-solvable groups through so(n), n ≥ 3, per Merrill et al., Grazzi et al. and DeltaProduct.
- Sarkar et al. (2610.34945) add a caution: exact composition of a finite group needs width at least its smallest faithful representation, and a signature (abelian-level) readout is capped by the lower central series. The **readout** Ψ_θ(B q, Ỹ ν) and the class-function readouts in §9 therefore need the same check.
- **Weakest on uncertainty** (F4, honest).
- **No exact episodic recall**, as with linear attention.
- **Against attention:** composes, does not average.
- **Against SSMs:** contains them as the time component.
- **Against fast weights:** second-order memory.

### 6.5 Objections and repairs

**S1 (serious): the containment claim of §3.1 is stated against the wrong class.**

*Repair:*
- Rewrite §3.1 against linear NCDEs and SLiCE. They already have signed increments and areas.
- LCT adds three things: (i) a point-dependent connection (an inhomogeneous linear CDE, curvature beyond brackets); (ii) the parabolic algebra with the 𝔯/𝒟 split; (iii) the lived half.
- Give the curvature formula for (i) explicitly, separating its ∂a part (absent in SLiCE) from its bracket part (present in SLiCE).

**S2 (serious): the lived half has close ancestors that are not cited** (RFWP; Ba et al. fast weights; differentiable plasticity).

*Repair:*
- Cite them.
- Derive what keying by direction buys over RFWP's fast recurrent matrix: a sign under retrace, and holonomy around lived loops with no net increment.
- Show that an RFWP-style write is the special case d_s ≡ const, a 0-form lived half.

**m1: the 2026 holonomy cluster has reached "attention = flat connection".** *Repair:* cite 2610.37656, 2610.34945 and the Marcella and Holonomy Transformer preprints. Claim only what they lack: the lived write, dissipation and the split. Apply 2610.34945's width and readout caps to §3.2.

**m2: no uncertainty (F4).** In expressivity terms: it cannot weigh thin against thick evidence, which every CA–CC filter can. *Repair:* the invariant EKF, as the designer proposes, or §8.2's MNIW posterior over the lived generator. The second is more native, because the lived half is a regression target.

**m3: the antisymmetric/port-Hamiltonian lineage of the split.** *Repair:* cite AntisymmetricRNN and the unitary-RNN line. Claim the 1-homogeneous Finsler dissipation and the retrace argument.

---

## 7. CC6: the driven landscape

### 7.1 Strongest form

Her state is a weighted particle cloud on a learned landscape, with log-sum-exp wells and a non-reciprocal inter-well drive. Experience is a **protocol** that does work on the particles:
- a learned fraction κ_c per channel is absorbed at once by Feynman–Kac selection;
- the rest must be absorbed by overdamped Langevin transport with circulation and drive.

At κ = 1 she tracks the present exactly (Jarzynski/AIS). At κ = 0 she gets there only by moving. Unabsorbed work is stored as lag and erased at the landscape's relaxation spectrum, so time scales are Kramers times, exponential in learned barriers.

The landscape is fitted online to her **driven** occupation, with a Boltzmann-machine contrast whose negative phase is the free coarse chain, plus a Poisson-likelihood fit of inter-basin transitions. Its fixed point: her free dynamics reproduce where living held her and the order in which it moved her. Over long gaps the same generator runs in its metastable limit.

Work, surprise, dissipation (= KL from anticipated to new equilibrium) and entropy production are read-outs.

### 7.2 Prior work, read this round

**§3.6 is a theorem.**
- Lee and Seo ("Non-reversible metastable diffusions with Gibbs invariant measure", part I PTRF 2022 and part II J. Stat. Phys. 189:25, 2022) treat exactly the class dx = −(∇U + ℓ)dt + √(2ε)dW with Gibbs invariant measure, of which CC6's −(D + Q)∇E is an instance.
- Part II (read in full text, §3.2) builds the limiting chain from saddle weights ω_σ that are **symmetric** in the two wells. The auxiliary chain has rates r(i, j) = ω_{i,j}/m(i), and the paper states that this chain "is reversible with respect to m(·)". The limiting chain on the deepest valleys is its trace process, with symmetric β_{i,j}.
- So **the metastable chain of a Gibbs-invariant non-reversible diffusion is reversible, with the prefactor included.** Part I shows that the non-reversible part only speeds the transitions.
- Bouchet and Reygner (2016) give the corresponding prefactor. Landim, Mariani and Seo (ARMA 2019) give the variational principles.
- CC6's Laplace argument ("prefactor asymmetry only") is slightly wrong in the safe direction: there is **no** asymmetry in the coarse chain at all. The conclusion, that learned inter-basin order needs a genuinely non-gradient force, is right and is now cited rather than argued.

**Selection against transport.**
- Birth–death Langevin (Lu, Lu and Nolen 2019, confirmed) is the WFR gradient flow of KL: Fisher–Rao reweighting plus Wasserstein transport, with their ratio a free parameter.
- Filtering has the two pure ends: SIR (reweighting only) and particle-flow or feedback particle filters (transport only: Daum and Huang; Yang, Mehta and Meyn 2013), with hybrids that move particles and keep weights (Li and Coates 2017). All from prior reading.
- CC6's density equation (O) is a Fisher–Rao term −κ(Ẇ − ⟨Ẇ⟩)ρ plus a Fokker–Planck term. That is a WFR-type flow driven by a protocol. κ is the Fisher–Rao share, and it has the same job as CC3's δ.

**Still et al. (PRL 109, 120604, 2012).** Dissipation is proportional to the non-predictive information the state retains. The designer read it from the abstract and says so, and the use as an optional regulariser is sound.

**Other.**
- Bouchaud's trap model (1992; prior reading) is used correctly.
- Boltzmann learning, equilibrium propagation and coupled learning are named.
- Metadynamics' sign contrast is a good observation.
- Hopfield–Feinstein–Palmer "unlearning" (1983; prior reading) is the other classical sign contrast and is not named.

### 7.3 What survives

1. **κ as a memory device: lag = unabsorbed work, erased only through the relaxation spectrum** (§3.1–3.2). WFR flows and hybrid particle filters choose a reweighting/transport split for sampling efficiency. **Using the residual of an incomplete Bayes tilt as the state's memory, with persistence set by where the state sits,** I found nowhere. This is the most original single idea of the round.
2. **The landscape fitted online to its own driven occupation, with the negative phase from its own metastable coarse chain, plus a Poisson-likelihood write of inter-basin order.** Each ingredient is known (Boltzmann learning, MSMs, Poisson process likelihood). Their composition as a self-fitting memory whose fixed point is "free dynamics reproduce lived occupation and order" is new.
3. **The thermodynamic read-outs as one family** (ΔF surprise against W^diss disruption) taken from one step. The parts are textbook. Splitting surprise from dissipation as distinct read-outs is useful and, as a state's read-out family, new.

**Does not survive as new:** claim 3 (a theorem, Lee and Seo 2022); claim 5 (static FDT salience is the exponential-family linear-response identity, a reading); claim 4 (see m3).

### 7.4 Expressivity

- **Unique in the round:** time scales **exponential in learned geometry**, persistence that depends on location, multistability with learned non-reciprocal order, and a readable time asymmetry.
- **Against attention:** contains softmax twice as limits (selection, and Hopfield retrieval in K3).
- **Against SSMs:** contains a linear SSM as the one-well limit, and Kalman–Bucy at κ = 1, N → ∞.
- **Weak on:** composition (K₁·K₂ wells for two factors, the designer says); exact order beyond first-order Markov between wells; particle interaction (none).
- In high dimension, the Kramers story is carried mostly by selection and drive (F5), so the exponential time scales are cleanest in a low-rank well subspace, which should become part of the structure.

### 7.5 Objections and repairs

**S1 (serious): κ's novelty must be stated against WFR, birth–death Langevin and hybrid particle flows. As written, "exact interpolation between Bayesian reweighting and physical relaxation" reads as new where it is known.**

*Repair:*
- Write (O) explicitly as a WFR-type flow with Fisher–Rao share κ, and cite Lu–Lu–Nolen and the particle-flow line.
- Claim as new: the per-channel κ driven by protocol work, and the **lag identity** (§3.2) as the account of memory.
- Derive the joint form with CC3 (§8.3): κ ↔ CC3's δ⁻² share.

**m1: §3.6 is Lee and Seo's theorem, in a stronger form than argued.** *Repair:* cite parts I and II. Replace "flagged for critics" with the theorem. Correct "prefactor asymmetry" to "no asymmetry".

**m2: P1's fixed point is the moment-matching fixed point of maximum likelihood.** "Anticipation" is its reading, which is apt. *Repair:* say so, and cite Hopfield–Feinstein–Palmer for the opposite-sign rule.

**m3: power-law persistence is transmitted, not generated.** Pareto occupation → exponential depths → Pareto escape times. A heavy tail in lived states becomes a heavy tail in persistence. *Repair:* say that the operation **transmits** the statistics of lived states into its time scales. This is still a good property, but not an independent source of power laws (unlike CC1's frailty, which generates one from rate uncertainty alone).

**m4: FDT salience is linear response of an exponential-family tilt.** *Repair:* present it as a reading.

**m5: Still et al. read from the abstract only.** *Repair:* check the PRL equation before using λ_diss = 1 as "penalising nostalgia". The equality holds for a specific protocol class (state relaxed between changes, quasi-static), which §3.3 states correctly once.

---

## 8. Joins and special cases

### 8.1 CC1 ⊃ CC2 interface; CC2 is a layer on CC1

CC2 is written against CC1's interface (§1.4 there; §9.4 here). The join is mechanical:
- CC1's update consumes CC2's expected sufficient statistics (A2);
- clocks are tested per head with tuple-level L_H and L_E.

The join's novelty is CC2's §3.3 items 1–4 on top of CC1's §2.3 item 1.

### 8.2 CC4 and CC5: an estimated transport

- CC4's fast predict m_{t+1} = K_t(a_t)m_t, with K(a) = Σ_j ψ_j(a)K^{(j)}, is a product of input-selected linear maps: a linear CDE driven by ψ(a) (a 0-form drive in CC5's terms, with no areas).
- CC4's Level A writes that generator online by RLS from the transitions she lived. That is a **lived law of state change with a second-order (Bayesian) write and a posterior**. In other words, CC5's lived half with what CC5 lacks (F4), and without what CC5 has: point and direction keying, areas, and the group split.
- Conversely, CC5's lived write (2.7) is a first-order gradient step on the same kind of object.

**The join:** a connection whose lived half is an MNIW posterior over Lie-algebra corrections keyed by place and direction, written by RLS on transitions, forgotten by its canonical spectrum (N1), with transport as the state law. CC5 gains precisions. CC4 gains order, holonomy and non-solvable tracking.

### 8.3 CC3 and CC6: one WFR class

- Both states are particle measures updated by transport plus reweighting.
- CC6's (O) is Fisher–Rao reaction plus Fokker–Planck transport. CC3's step is the HK-JKO.
- CC6's κ sets the Fisher–Rao share of the input's work. CC3's δ sets the relative price of reaction against transport. These are the same knob in two parameterisations.
- CC3 adds unnormalised mass, births and two-sided coupling. CC6 adds noise, a non-reversible drive, metastability and a plastic landscape. CC3's V and k are a frozen version of CC6's V_M.

The join is a stochastic unbalanced WFR filter on an intensity, with a plastic metastable landscape.

### 8.4 CC1 and CC4: items that are operators

- One CC1 latent item with a matrix-valued latent is a Mesa/RLS regressor. CC4 is one RLS regressor of **dynamics**.
- A CC1 item whose latent is a CC4 operator (with spectral forgetting as its learned gate (P4)) is the "mixture of operators indexed by PCCA+ membership" that both designers point to (CC1 §11 item 8; CC4 §10).

### 8.5 One structure shared by four designs

The skew-minus-PSD (port-Hamiltonian / complete-recipe) generator appears in:
- CC1: (T-L), J − ½Q;
- CC5: Ω − D;
- CC6: −(D + Q)∇E;
- CB1 before them.

This is now the line's common dynamical primitive. It is known (Ma–Chen–Fox; AntisymmetricRNN). None of the designs can claim it.

### 8.6 Power laws across designs

All six reach power-law forgetting, by four different routes:
- CC1: rate uncertainty (frailty). The only route that **generates** a power law from inference.
- CC4: a deterministic log clock (assumed in the family).
- CC3 and CC5: mixtures of exponentials over learned fields or eigen-directions (assumed spread).
- CC6: transmission of heavy-tailed occupation.

The §5.5 S1 repair for CC4 would put CC4 on CC1's route.

---

## 9. Sources

**Confirmed this round (abstract or primary page; full text where marked):**
- Gated KalmaNet, arXiv 2511.21016.
- Kalman Linear Attention, arXiv 2602.10743.
- Attention as an Adaptive Filter, arXiv 2509.04154 (seen in search, not read).
- Särkkä and Nummenmaa VB adaptive KF (Aalto preprint; arXiv 1302.0681).
- Gamma frailty (Vaupel et al. 1979, via the demographic-research review and Rodríguez's notes).
- Caron, Davy and Doucet, UAI 2007, arXiv 1206.5254.
- Lücke and Eggert, JMLR 11:2855 (2010).
- D'Souza, Vijayakumar and Schaal, ICML 2004.
- Kolter and Jaakkola, AISTATS 2012.
- Sanford, Hsu and Telgarsky, arXiv 2408.14332.
- Halder and Georgiou, arXiv 1710.00064 and 1909.05827.
- Yan, Wang and Rigollet, Ann. Stat. 52(4) 2024.
- WFR-FM, arXiv 2601.06810.
- Schuhmacher, Vo and Vo, IEEE TSP 56(8) 2008.
- SIFt-RLS, arXiv 2404.10844.
- Variable-direction forgetting, arXiv 2003.03523.
- Multiple forgetting factors, arXiv 1503.07338.
- Online DMD, arXiv 1707.02876.
- Kalman-filter DMD, arXiv 1804.00143.
- Recursive Koopman with covariance regulation, arXiv 2606.15317.
- Walker et al. SLiCE, arXiv 2505.17761 (HTML, eq. 4).
- Irie et al. RFWP, arXiv 2106.06295.
- arXiv 2601.05240.
- Zenodo 18883346 and 18247940.
- arXiv 2610.37656.
- arXiv 2610.34945 (full text).
- arXiv 2601.21653.
- Lee and Seo, part II, arXiv 2008.08295 (full text, §3.2), and part I, arXiv 2008.08291.

**From prior reading, not re-checked this round:** Minka 2001; Hougaard; Huang et al. 2017; West and Harrison; Smith 1979; Griffiths and Ghahramani 2005; Zemel and Hinton 1994; Boyen and Koller 1998; Laugesen et al. 2015; Yang, Mehta and Meyn 2013; Daum and Huang; Li and Coates 2017; Attias 2003; Toussaint 2009; Schweppe 1965; Ba et al. 2016; Miconi 2018; Chang et al. 2019; Hopfield, Feinstein and Palmer 1983; Bouchaud 1992; Mahler 2003; Liero, Mielke and Savaré 2018.

---

## 10. Picks, strongest line, slots for round CD

**Most original: CC6.** The lag identity (memory = unabsorbed work, persisting at the local relaxation rate) and the self-fitted landscape with a coarse negative phase have no close neighbour in sequence modelling. Their neighbours are samplers, not memories. Its one theoretical claim that seemed new is a known theorem, which strengthens the design rather than weakening it.

**Boldest: CC5.** It changes what the state is (a group element), what order is (non-commutativity) and what learning by living writes (the law of composition, as curvature). Its claims against linear NCDEs must be narrowed. The core (a lived connection) survives every neighbour I found.

**Strongest operations.**
- **(a) CC1 + CC2**, the evidential filter with factorial composition: the deepest and most closed operation. Its novelty is narrower than claimed: GKA/KLA, frailty, ET and Bayesian backfitting take the hierarchy, the clocks' algebra, the beam and the write. What remains is a mixture of competing exact filters with existence, as an additive, attention-exact density.
- **(b) CC4 + CC5**, estimated transport: the strongest new line, combining the round's surviving N1 with its boldest core.

**Slots for round CD (5 proposed):**

| Slot | Kind | Content |
|---|---|---|
| CD1 | deepen (a) | **The joined filter (CC1 × CC2), re-centred on what survives.** Cite GKA, KLA, frailty, VB-AKF, ET and Bayesian backfitting in the original. Must derive: (i) a predictive a single exact Kalman layer cannot represent and the item mixture can; (ii) the associative-scan form (KLA-style) of the item bank at fixed responsibilities, or why none exists; (iii) a low-rank cross-precision among beam-co-selected items, so explaining away persists across ticks; (iv) the two-clock frailty with rewind, stated against the frailty literature |
| CD2 | deepen (b) | **Estimated transport (CC4 × CC5).** A state transported by a connection whose lived half is an MNIW posterior over 𝔯-valued corrections keyed by place and direction, written by RLS on lived transitions and forgotten by the canonical spectrum. Must derive: when a place- and direction-keyed regression is a genuine 1-form; holonomy of the lived half; precisions in 𝔯; containment of CC4 (0-form drive, no areas) and CC5 (first-order write, no posterior); the curvature formula against SLiCE's constant-A case |
| CD3 | deepen | **The driven landscape as a WFR filter (CC6 with CC3's unbalanced mass).** Write (O) as a WFR flow with Fisher–Rao share κ; derive the lag identity in that geometry; add CC3's births and unnormalised mass; cite Lee and Seo for the coarse chain; give a Lyapunov function, or its failure, for the joint (ρ, M) system; a low-rank well subspace as structure; factorial landscapes (wells per block) |
| CD4 | deepen | **Items that are operators (CC1 × CC4).** Each item a CC4 operator posterior with N1 forgetting as its learned gate, competing by CC1's existence tests. Must derive what a mixture of estimated dynamics represents that one operator cannot (switching regimes with their own spectra) and its relation to switching LDS / mixture Kalman filters |
| CD5 | deepen | **A random clock (CC4 S1 repair × CC1 clocks).** One clock law for all designs: gaps as a subordinator whose posterior is fitted from gap evidence, acting on a spectrum (CC4), on items (CC1) or on a landscape (CC6, through Kramers times). Must derive when power-law decay follows from inference rather than from an assumed family |

I leave the sixth slot empty. Round CC's other new start (CC3) is folded into CD3, and no further field earned a slot on originality.

---

## 11. For the operator

- **No operator switch is decided** in this file. Every design leaves the first long absences to innate priors or extrapolated parameters, at the switch places the designers name.
- **I have no candidate operator question that is genuinely theirs** from the originality angle.
- **One fact the operator should know:**
  - The Kalman reading of the modern linear layers, which CA–CC presented as the line's own result, has been published since Nov 2025 (Gated KalmaNet) and Feb 2026 (Kalman Linear Attention).
  - The line's remaining originality is in the mixture, existence and composition, not in the Kalman hierarchy.
- **Repository hygiene.** Nothing was written outside this file except downloaded paper PDFs and their text under /tmp/claude-0/cccc2/pdf/. Nothing was committed.
