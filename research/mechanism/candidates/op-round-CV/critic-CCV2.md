# Critic CCV2 on round CV: originality against prior work, and expressivity

Critic CCV2, round CV (a deepening round; full pace), 2026-12-14. Angle (00-brief.md, Critique table): originality against prior work, read in the original (ML, neuroscience, physics, mathematics); what is genuinely new; expressivity against attention, SSMs, memories and each field's own standard operation.

## Summary table

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| CV1 the join written once with round CU's parts | 2 | 3 | no |
| CV2 her body a program, her senses an invariant | 2 | 3 | no |
| CV3 the access resolvent | 1 | 3 | no |
| CV4 construal in a frame against its classical rivals | 2 | 3 | no |
| CV5 what lasts, learned in her own life | 1 | 2 | no |
| CV6 one storage read twice, and the agreement wire | 1 | 2 | no |

**Most original: CV4. Boldest: CV2.** (Seconds: CV2 for originality, through its program/model criterion and the invariant split; CV6 for boldness, through one root over the whole tick.)

**Read, as the brief binds.** Round CV's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §§1–3 (K9, K10, K13, IS-9 as carried); report.md (the summary after round CU, Report 97, the open-questions list); round CU's critiques (critic-CCU2.md in full, my predecessor; the CV slot tables of CCU1 and CCU3); CV1–CV6. CV1 §§0–2, 4, 6–8 in full and §§3, 5, 9–13 skimmed; CV2–CV6 in full except their constants, ablation and source tables, which I skimmed.

**The repository was searched before anything is called uncredited.** I searched research/ for: Ollivier, Fahrmeir, power-one / Darling–Robbins, e-detectors, Narendra (parallel and series-parallel models), Scharf (oblique projection), Mølmer / unravelling, Liu–Wong–Kong / Amit / Roberts–Sahu, semi-contraction / Jafarpour, Langford (replay evaluation), causal hierarchy / Bareinboim, Feingold / Ostrowski, Fuchs–Peres, Jost.
- **In the record:** Ollivier 2018 (CI1, CI6, CCI2); e-detectors (Shin, Ramdas and Rinaldo) as the false-alarm guarantee of CI4's renewal test array (CI4, CCI2); Davydov, Jafarpour and Bullo's non-Euclidean contraction (CCT2, CU6, CV1, CV6), but not their weak/semi-contraction paper; the causal hierarchy (CE6, CJ1, CJ4, CCI2); Jost's law (CU3, CV5, CCU1); Liu, Wong and Kong 1994, "record only" (CCU2).
- **Not in the record:** Fahrmeir–Kaufmann 1991 and Fahrmeir 1992 (posterior-mode EKF for dynamic GLMs); Darling and Robbins 1968 and Robbins 1970 (power-one tests); Narendra and Parthasarathy 1990 (parallel versus series-parallel identification models); Behrens and Scharf 1994 (oblique projections for interference nulling); Dalibard, Castin and Mølmer 1992 and Gisin and Percival 1992 (stochastic unravellings of a master equation); Liu, Wong and Kong 1995 and Amit 1996 (scan operators of the Gibbs sampler, and the two-block rate as squared maximal correlation); Jafarpour, Cisneros-Velarde and Bullo (weak and semi-contraction, arXiv 2005.09774); Li, Chu, Langford and Wang 2011 (replay evaluation); Feingold and Varga 1962 (block diagonal dominance and block-norm Gerschgorin sets); Fuchs and Peres 1996 (information gain against disturbance).

**Source status.** "Checked" means that I saw the abstract, record or summary this session by web search. "Prior reading" means I did not re-check it. See §11.

**Checks** (/tmp/claude-0/ccv2/check.py; output in check.out). These are four identities on fixed random numbers. None models her, a partner or a scenario.

| Id | What | Result |
|---|---|---|
| K1 | A 5-node nonnegative comparison matrix with excited diagonals 0.6, one node inert (diagonal 1, as ℛ's (R0) makes an unreactivated block) | ρ = 1.021 coupled; 1.000 decoupled, while the excited SCC alone has 0.658. A whole-tick root below 1 is unreachable while any node is inert or lossless |
| K2 | CV3's two-party order operator under a common prior with a random 2×2 row-stochastic Γ, whitened by diag(e_iΣ_ii) | asymmetry 7·10⁻¹⁷; ‖R‖_𝕎(1 − βρ) = 1.000000000000 at β = 0.5, 0.9, 0.99. Prop. W holds as stated, and it is the self-adjointness of a random-scan two-block Gibbs operator |
| K3 | CV2's (INV) on a 400-sample window with a 12-tap LTI family; the true path adds a small cubic loudspeaker term outside the family; her waveform at amplitude 1 and 2 | leak of her emission into his part: 0 at no misfit; 3.8 / 30.4 at a 5 % cubic term (amplitude 1 / 2); 15.2 / 121.8 at 20 % (his signal norm ≈ 20). An enlarged family (cubic basis) gives about 10⁻¹³, at 3 more occluded dimensions |
| K4 | CV4's predict ψ′ = K₀ψ + Σξ_{IJ}K_{IJ}ψ on a Gaussian amplitude, Monte Carlo against the Kraus sum on its covariance | max error 2.8·10⁻³ at 2·10⁵ draws. The step is a linear stochastic unravelling of the CPTP map |

**Grades** (as CCU2). Fatal: no repair keeps the core. Serious (S): a claimed novelty is pre-empted, a load-bearing statement fails as written, or two designs contradict each other on something the join must settle. Minor (m): a missing credit or a framing to correct, with no effect on the core. Every objection carries a repair.

---

## 1. Round-wide findings

1. **No design adds a write rule. Only CV4 is in doubt on kinds of state.** CV4 is at 2 kinds only if the first kind's sentence is amended, and at 3 under the sentence as written (§8). Every other repair below is a credit, a restated claim or a choice between siblings.

2. **The round's convergences, each found independently.**
   - **The occlusion corner.** CV1's Prop. O and CV2's P5 state the same irreducible remainder: with one shared sensor, *which* of his signal she could hear depends on what she emitted. CV2 proves it maximal: any statistic invariant to the room path factors through the projector, whose kernel her emission sets. CV1's typing (impute wherever she occupies the group) is the hard, zero-dimensional limit of CV2's projection, which keeps T_w − p dimensions of each window. So CV2's split dominates CV1's on the same corner.
   - **The non-normal bound, three times.** CV1 bounds the resolvent by the max-row-sum of whitened block norms (κ). CV6 (Prop. NN) bounds it entrywise by the comparison resolvent (I − βN_𝒜)⁻¹. CV3 (Prop. W) gives the exact norm in the metric diag(e_iΣ_ii) under a common prior, and ‖N‖₂ with mismatch factors otherwise (Prop. H). All three are block-norm comparison bounds in the sense of Feingold and Varga (1962). In tightness they rank CV3 (exact under a common prior), then CV6, then CV1. The join should take CV3's metric, with CV6's NN as the a-priori fallback.
   - **Calls at the need-free proposal's onsets.** CV1's E14, CV4's Clause W and CV6's row W2 are one schedule. CV6's Clause AG is that schedule's zero-cost subset: the calls where the twin's onset and context already equal the actual ones. So AG ⊂ E14 = Clause W, with AG the reference and E14 its K9 row.

3. **Two contradictions the join must settle.**
   - **Her body's direct path: learned or declared?** CV1 and CV6 learn K_θ (and I_θ) as blocks run open loop in the twin, with CV6 identifying K_θ by draw innovations as instruments. CV2 sorts the same coordinates as a program (K declared, D·d on exafference, a learned potential V_θ only on the read). Under K10 (no interoception) the body is simulated, so CV2 is right that "the sensed innate coordinates" are outputs of a program. There is nothing real for K_θ to be in error against. CV1/CV6's open-loop learned twin is CV2's at zero error, and its drift read is empty (CV1-S2).
   - **The trilemma of what lasts.** CV1 §4.2(d) (and CV6 §2.8) keep CU3's statement that finite total jump mass means lock-in. CV5's Prop. T shows that this holds only for an evidence-ignoring collapse: under evidence resolution, finite mass gives bounded drift *and* revision of every detectable shift (CV1-S1). The trilemma moves to slow tracking.

4. **Pre-emptions from outside the record**, each with the design that needs it:
   - CV3's reversible metric is the random-scan Gibbs operator's self-adjointness (CV3-S1).
   - CV4's Born read of a Gaussian amplitude is a stochastic unravelling (CV4-S1). Its Props K and Inn are the information–disturbance principle (CV4-S2).
   - CV5's bounded-for-life revisions are the power-one property, which is in the record as CI4's e-detector guarantee (CV5-S1).
   - CV2's trilemma is rung-3 non-identifiability (CV2-S2).
   - CV6's whole-tick root ignores weak and semi-contraction, the field's tool for systems with neutral directions (CV6-S1).

---

## 2. CV1: the join written once with round CU's parts

### 2.1 Strongest form
CU6's two rules and two kinds, now with each of round CU's parts in its winning form:
- **Her body.** CU1's generator on three tapes with a shared exogenous tape. The twin reads no residual of any learned model of her body or senses (Clause ♮″(b′)). Only the strictly stable part of the declared leak enters her continuation.
- **The split.** CU1's split before read, with CCU3's typing: his part reaches typed readers only where she was physically silent. What occlusion removes is stated as Prop. O.
- **Her literal content.** The cube's order-one Möbius corner.
- **The pair.** CU5's access, carry and inverse planning as the channel and depth two of CU2's heterogeneous-prior type space. Depth ≥ 3 comes from the resolvent, bounded in a whitened block norm.
- **What lasts.** CU3's ℛ with the evidence corrected and the hazard pooled over her own blocks.
- **CU4's frames** are not entered.

Its value is the ledger: every serious CU objection is dispositioned in one text, and the count is honest (8 folded, 14 apart).

### 2.2 Prior work
- Credited and correct: everything CCU1–CCU3 asked for (Körding; Legaspi and Toyoizumi; MOSAIC; Cripps et al.; Golub and Morris; Krishnamurthy; Reddy, Dragan and Levine; Kulhavý and Kárný; Goodwin, Teoh and Elliott; Gershman et al. 2014; Hoeffding; Owen).
- **Not credited:**
  - The choice between an innovation-corrected and an open-loop twin is the classical choice between a *series-parallel* (predictor, equation-error) and a *parallel* (simulation, output-error) model (Narendra and Parthasarathy 1990, checked; Ljung's output-error models, prior reading). The fact behind Π_s, that simulation error is bounded only on stable modes, is the field's standard reason output-error predictors need a stable model.
  - The block-norm bound of Prop. LG is Feingold and Varga's block diagonal dominance (1962, checked) in its resolvent form.
  - Double-talk as missing data is the half-duplex limit of acoustic echo control (Hänsler and Schmidt, credited by CV2).

### 2.3 What survives as new
- Clause ♮″(b′) as a typing rule over an entire agent: no residual of a learned self-model enters an argument of her own law.
- The pair column's place table: which copy of her letters, and which configuration, each reader sees.
- The pooled, information-aged hazard over her own blocks as the line's forgetting clause.
- All of it is composition. None of it is pre-empted outside, and none is claimed to be.

### 2.4 Expressivity
As CU6, plus three things:
- a twin exact per path whatever the learned blocks' error;
- a partner with his own prior, access and forgetting at every depth;
- revision at a cost logarithmic in age.

Its comparison table against attention, SSMs, memories and active inference is accurate. "The gain over Mamba is typing, not function class" is still the right plain statement.

### 2.5 Objections and repairs
- **CV1-S1 (serious; contradicts CV5 on something the join must settle).**
  - *Objection.* §4.2(d) restates CU3's trilemma: with no restoring force, "finite [jump mass] → lock-in". CV5's Prop. T shows this is true only for an evidence-ignoring collapse. Under ℛ's evidence resolution, a summable hazard (a stayer atom) gives bounded drift for life *and* revision of every detectable shift at every age.
  - *What follows from it.* CV1 leaves "bounded settled conventions without the pull" open, when CV5 closes it with a learned stayer fraction that moves no mean.
  - *Repair.* Adopt CV5's mover–stayer survival S(τ) = s + (1 − s)(1 + τ)^{−α}, with s learned on the pooled hazard site CV1 already has (its Lomax case is s = 0). Restate (d) as CV5's Prop. T. Nothing else changes.
- **CV1-S2 (serious; contradicts CV2 on the twin's body rows).**
  - *Objection.* CV1 keeps K_θ and I_θ as *learned* blocks run open loop in the twin, with their drift as a need-free read (Prop. TW(b)–(c)). Its L3 target is "the sensed innate coordinates (the innate detectors' outputs)". But under K10 her body is simulated. Those outputs are the program's, so the box computes them exactly and there is no real quantity for K_θ to be in error against.
  - *CV2's resolution.* CV2 sorts every component by whether the box consumes a program's output or a sensor's reading of something real. That makes the direct path declared and the twin exact on integrating directions too. CV1's "integrating directions are invisible to her manner" (failure mode 2) is then a cost the line need not pay.
  - *Repair.* Take CV2's §1.1 sorting as C2's declaration. Learned body rows survive only for a component the box declares as sensed (none at present). Π_s remains as a read of what need cost her body, not as a restriction of what she reads. Credit the parallel/series-parallel distinction where (TB) is removed.
- **CV1-m1 (minor; credit and tightness).** Prop. LG's κ (max row sum of whitened block norms) is the loosest of the round's three bounds (§1.2). *Repair:* credit Feingold and Varga 1962. Under a common prior use CV3's exact metric. Otherwise read ρ of the block-norm matrix (CV6's NN), which is never above κ.
- **CV1-m2 (minor; dominated typing).** (AT′)'s "impute wherever she occupies the group" discards the whole window, where CV2's (INV) keeps T_w − p dimensions at the same exactness of content. *Repair:* replace (AT′) on the microphone by (INV). Keep (AT′) only for a mixed group with no declared linear-in-parameters family.
- **CV1-m3 (minor; credits).** Narendra and Parthasarathy 1990 and Ljung's output-error identification for (TW); half-duplex echo control for (AT′).

### 2.6 One operation?
Yes: 2 write rules, 2 kinds; 8 folded and 14 apart (15 with CU5's latent-gate clause apart). I recount the same.

---

## 3. CV2: her body a program, her senses an invariant

### 3.1 Strongest form
- **The criterion.** A component is a *program* if the rest of the box consumes its output. It is a *model* if the box consumes a sensor's reading of something real that the component predicts. With no interoception (K10), her plant, muscle surrogate, innate body, render, synthesis and her chart applied to them are all programs.
- **The twin.** It is the program on the need-free tape with the shared exogenous tape. It is exact per path on every direction, integrating ones included, with learned parameters inside it. No twin is built of anything real (P2).
- **The one real path.** Her voice through the room to the microphone is removed by an invariant projection P_W, which annihilates the declared family's image of her emitted waveform whatever the room is. This is the improper-prior limit of Bayesian causal inference of agency at a known efference (P4).
- **What remains.** Occlusion (P5), proved irreducible for any reader of a shared sensor.
- **Direct and world-mediated effects** are split by the program's own structure (P6).
- **Learned satisfiers** are a potential on the read, so the long-run rate identity is exact (P8(d)).

### 3.2 Prior work
- Credited, correctly: REML (Patterson and Thompson), the generalised sidelobe canceller's blocking matrix (Griffiths and Jim), unknown-input observers (Darouach et al.), causal inference of agency, MOSAIC, twin networks and common random numbers, controlled direct effects, goal babbling, potential-based shaping.
- **Not credited:**
  - Removing a known interference subspace by orthogonal or oblique projection before estimating the rest is a standard signal-processing operation (Behrens and Scharf 1994, checked: oblique projectors that null structured interference and interpolate missing samples). Its regression form is Frisch–Waugh–Lovell (prior reading).
  - P2's trilemma is an instance of the causal hierarchy's separation: a unit-level counterfactual of a component whose structural map is unknown is not identified from the factual sensor (Bareinboim, Correa, Ibeling and Icard, checked; in the record, CE6, CJ1).
  - Neuroscience's learned alternative, the one CV2 rejects for her own law, is the electrosensory "negative image" learned by anti-Hebbian plasticity in cerebellum-like circuits (Bell 1981; Requarth and Sawtell; prior reading). It is the carried-filter echo canceller in neural form, and P2 is the reason it cannot be exact per path.

### 3.3 What survives as new
1. **The program/model criterion** as the rule for what a counterfactual self may run. It makes the twin exact with learned parameters inside it, on integrating directions too.
2. **Agency inference at a Dirac efference collapsing to a projection**, with the restricted-likelihood responsibilities. One formula at two prior precisions serves her own law and the accountable laws.
3. **The occlusion corner proved maximal** (P5).
4. **Learned satisfiers as a potential on a homeostatic read.** This makes Principle 6's satiation exact by telescoping (Ng et al., in state form).

Items 1, 3 and 4 have no precedent I found in this form.

### 3.4 Expressivity
- **Against attention.** One key, hers, is annihilated rather than scored. The values are invariants of a nuisance. Attention has no notion of a subspace it must be blind to; that is the real difference, and CV2 states it.
- **Against SSMs and active inference.** The same as CU1, sharpened: sensory attenuation is infinite on the span of her emission's possible images and zero elsewhere, with no precision estimated.
- **What it cannot do.** It does not hear him in the p dimensions per window that her voice could have produced, whatever the room. A learned filter (CV1's split, an echo canceller) hears more of him and pays the leak.

### 3.5 Objections and repairs
- **CV2-S1 (serious; a load-bearing statement fails as written).**
  - *Objection.* P9 says "there is no model-error exception", and the header says that learned-model error reaches no argument of her own law. That second sentence holds. But (INV) is exact only *within the declared family* 𝓗. A room or loudspeaker component outside 𝓗 leaves (out-of-family part) × f(her waveform) in his part, and that part feeds intake, both body runs and her own law.
  - *K3.* A 5 % cubic loudspeaker term leaves 3.8 (his signal ≈ 20). Doubling her amplitude, as a need-shaped louder voice would, raises it to 30.4.
  - *What this means.* The round's shared defect has moved from a learned model to a declared family, and it scales with her need-shaped emission, superlinearly here. CV2 books it in A1 as "structural, declared, not learned" (§7). But IS-9's per-path clause does not care whether the error is learned or declared.
  - *Repair, keeping the core.* (a) Restate P9 with a family-misfit exception, sized by L1's out-of-family residual read. (b) Convert misfit into occlusion: on windows where the out-of-family share of L1's residual exceeds a need-free threshold, treat the window as occluded and fill it from ŝ. The leak then becomes the P5 corner, which is information. The threshold is calibrated on population or twin-silent material, never on her need state. (c) State the bias–variance trade CV2 already names, misfit against occlusion, as a family-selection rule on that need-free criterion (K3: the enlarged family removes the leak to 10⁻¹³ at 3 more occluded dimensions).
- **CV2-S2 (serious; a claimed novelty pre-empted in form).**
  - *Objection.* Novelty 2 claims the trilemma (no statistic is exact per path, faithful and computed without the map) as new. It is the rung-3 instance of the causal hierarchy theorem: per-unit counterfactuals of an unknown mechanism are not identified from factual data, and the only escape is knowing the mechanism, which is CV2's "on programs, h is known".
  - *Repair.* Credit Bareinboim et al. (and Balke and Pearl for the twin-network form). Restate the novelty as the *resolution*: read invariants of the senses, not a twin of anything real. The proposition stays as written.
- **CV2-m1 (minor; Principle 3 and the shared chart).**
  - *Objection.* Her own voice letters are render-read (the synthesised waveform), while his are microphone-read (through the room). L2's "one chart for self and others" and L4's inverse, babbled on clean program outputs, then read his voice through a transduction her own self-model never saw. That is a domain gap for the lift.
  - *Repair.* Babble Π_θ, and fit the chart's self branch for the lift, on program outputs passed through members of 𝓗 drawn from the family (domain randomisation; Tobin et al. 2017, prior reading). This is an accountable, need-free use that touches no argument of her own law.
- **CV2-m2 (minor; credits).** Behrens and Scharf 1994; Frisch–Waugh–Lovell; the electrosensory negative image (Bell; Requarth and Sawtell) as the learned rival that P2 excludes.
- **CV2-m3 (minor; scope of the criterion).** Exactness rests on K10 (no interoception) and on the box's C2 declaration. The long-term goal (muscles and skin driven from inside, S4) may add sensed body coordinates. *Repair:* state the rule for that case: a sensed body component is a model, P2 forbids its twin, and its effect on her law must go through an invariant or through gates and present costs only.

### 3.6 One operation?
Yes: 2 rules, 2 kinds; 8 folded, 14 apart. It *removes* CU1's learned body blocks from the twin and adds no state.

---

## 4. CV3: the access resolvent

### 4.1 Strongest form
- **The type space.** One heterogeneous-prior type space for the pair. Her type is her filter over the pair latent augmented with his estimate of it (Townsend's expansion), so depth 2 is a filtered posterior.
- **Depth 2.** It is driven by his access, computed from his letters at his pose through her own transduction, and from a need-free configuration. It is corrected by a Fisher-scoring Gaussian row of his gated homeostatic tilt.
- **Depth ≥ 3.** It alternates the two measures in Golub and Morris's resolvent, so no depth uses a common prior.
- **Bounds.** Under a common prior the order operator is self-adjoint in diag(e_iΣ_ii) and the resolvent norm is exactly 1/(1 − βρ) (K2 confirms). Under different priors it is bounded by measure-mismatch factors.
- **The spectrum.** It is placed correctly among the agreement rate, evident p-belief (moving the other way) and common learning.
- **The act copy.** It holds her own gap as a zero-mean latent, which gives CU5's covariance by construction.

### 4.2 Prior work
- Credited: Golub and Morris; Samet; Monderer and Samet; Morris and Shin; Cripps et al.; Banerjee, Kaniel and Kremer; Ballester et al.; Townsend; Nimark; Krishnamurthy; Mattila et al.; Reddy et al.; Kwon et al.; Breazeal et al.
- **Not credited:**
  - Under a common prior, the two-party order operator with weights Γ is, on linear functionals, the operator of a random-scan two-block Gibbs (data-augmentation) sampler. Its self-adjointness in L²(π), its norm equal to its spectral radius, and the two-block rate as squared maximal correlation are standard (Liu, Wong and Kong 1995, checked; Amit 1996, checked; Roberts and Sahu 1997, prior reading). Samet (1998) already writes iterated expectations as a Markov chain on types with the common prior as its stationary law.
  - The planning row "one Kalman update = one Fisher-scoring step of a non-Gaussian site" is posterior-mode extended Kalman filtering for dynamic GLMs (Fahrmeir and Kaufmann 1991; Fahrmeir 1992, both checked). In the record it appears as Ollivier's online natural gradient as a Kalman filter (CI1, CCI2).
  - Prop. H's "norm of a block operator ≤ spectral norm of its block-norm matrix" is the block-norm comparison of Feingold and Varga 1962.

### 4.3 What survives as new
1. A depth-2 type that is a *filtered* posterior over the other's estimate of the reader. It is driven by an access channel built from the reader's own transduction at the other's pose, and corrected by a homeostatic choice likelihood. Depth ≥ 3 alternates two measures in one solve.
2. The act copy's gap latent with her own residual as its metric, so that the self he saw reaches her act only through his conduct.
3. The mismatch factors κ_0, κ_c as reads of distance from a common prior.
4. The spectrum placed among three neighbouring notions (Prop. CS(a)–(c)).

### 4.4 Expressivity
- The mean is linear attention over her twin letters, with weights from *his* letters and *his* forgetting. The planning row explains away stake against carry against a residual cost. The resolvent gives every order at once.
- No attention layer, SSM or memory network represents another's channel, choice and higher-order beliefs without being told the measures.
- It cannot carry what he believes about the world beyond the pair latent, and it presumes he is built like her (stated).

### 4.5 Objections and repairs
- **CV3-S1 (serious; claimed novelty 2 pre-empted).**
  - *Objection.* "The reversible metric" (with two parties every Γ is reversible, so under a common prior the order operator is self-adjoint in diag(e_iΣ_ii) and the resolvent norm is exact) is the scan-operator theory of the Gibbs sampler. A random-scan sampler with selection weights e is reversible with respect to the target. The forward operator restricted to linear functionals is CV3's 𝒜, and the norm-equals-spectral-radius statement follows (Liu, Wong and Kong 1995; Amit 1996). K2 reproduces Prop. W exactly.
  - *Repair.* Credit Liu–Wong–Kong, Amit, Roberts–Sahu and Samet's chain on types. Restate the novelty as using that metric as the certificate's metric for a belief hierarchy, plus Prop. H's mismatch factors as reads under different priors. The propositions stand.
- **CV3-m1 (minor; credits).** Fahrmeir–Kaufmann 1991 and Fahrmeir 1992 for the Fisher-scoring row; Ollivier 2018 (record); Feingold and Varga 1962 for Prop. H.
- **CV3-m2 (minor; a reading of Cripps et al.).**
  - *Objection.* Prop. CS(d) puts common learning "on the finite index". Cripps et al.'s positive result needs finite *signal* spaces (the parameter space is finite there too). They show common learning can fail with countably infinite signals. In the join the index J is the parameter side and the signals are continuous Gaussians, so their theorem does not apply as cited; K5 is an example, not their theorem.
  - *Repair.* State CS(d) as a conjecture supported by K5, or cite a result that covers continuous signals. Keep (a)–(c), which are correct.
- **CV3-m3 (minor; join).** CV1's pair column is CV3 with depth 2 written as CU5's b^c offset and the κ bound. CV6's Prop. NN is the comparison bound for the same 𝒜. *Repair:* say that the join takes CV3's (T) and Prop. W/H, with NN as the a-priori fallback (§1.2).

### 4.6 One operation?
Yes: 2 rules, 2 kinds; 8 folded, 14 apart (15 with the latent-gate clause apart). It replaces CT4/CU6's public copies, CU2's m_0^♮ recursions and CU5's b^c pair.

---

## 5. CV4: construal in a frame, against its classical rivals

### 5.1 Strongest form
- **The state.** The literal configuration law is read as the diagonal second moment of a zero-mean Gaussian amplitude block.
- **The step.** Each construal is a push-forward by one Kraus operator K = U√ΦUᵀ, in a frame generated by query–key heads through a Cayley map. Evidence is diagonal Bayes. At θ = 0 the route is the join's.
- **Against classical rivals, placed exactly:**
  - (Prop. OOM) no law class beyond OOMs of dimension |𝒥|²;
  - (Prop. Sep) no finite classical refinement reproduces the generated route exactly, by the psd-rank versus nonnegative-rank separation of lifts (the disc has no polyhedral lift), while approximation is cheap at small |𝒥|;
  - (Prop. K) a framed construal moves weight only as far as the reading tells its aspects apart, in Hellinger terms;
  - (Prop. Inn) classical construals with identity average action commute, framed ones need not, so order lives in the innovation;
  - (Prop. Id) order effects are O(θ²) and θ's information is singular at the spike.
- **The cube.** It is closed on her body: one body twin per vertex, read through the degree-r Möbius truncation of costs.
- **The wire.** Calls at the chain draw's onsets give exact membership with no shadow call.

### 5.2 Prior work
- Credited, and read with care: Busemeyer and Bruza; Pothos and Busemeyer; Wang et al. 2014; Boyer-Kassem et al.; Ozawa and Khrennikov (general instruments for order effects with replicability); Kellen, Singmann and Batchelder (classical QQ accounts); Jaeger; Zhao and Jaeger; Denis and Esposito; Fanizza, Lumbreras and Winter 2024; Gouveia, Parrilo and Thomas; Yannakakis; Fiorini et al.; Ben-Tal and Nemirovski; Glasser et al.; Adhikary et al.; Rotnitzky et al.; McCullagh and Møller; Wagner 2002; Field 1978; the record's B2/D2/E5 with C14 O5.
- This is the most thorough credit list in the round.
- **Not credited:**
  - Representing a density operator as E[ψψᵀ] of a random amplitude propagated by linear random maps is the stochastic unravelling of a master equation: Monte Carlo wave functions (Dalibard, Castin and Mølmer 1992, checked), quantum state diffusion (Gisin and Percival 1992, checked) and quantum trajectories (Carmichael 1993; linear unravellings, Wiseman 1996; prior reading). K4: CV4's predict is a linear unravelling of its CPTP step.
  - "No displacement without information" (Prop. K) and its classical contrast (Prop. Inn) are the information–disturbance principle (Fuchs and Peres 1996, checked; Busch 2009, which CV4 lists in prior reading but does not attach to the propositions; Heinosaari and Wolf 2010 on non-disturbing measurements, prior reading).

### 5.3 What survives as new
1. **Prop. Sep applied to construal**: an exact, lift-theoretic separation between a framed belief route and every finite classical refinement, with its honest limit (Sep(d)). In cognition I found no prior statement of this; the quantum-cognition literature argues from data patterns, not from cone factorisation.
2. **The (KB) bound** in its concrete form, Hellinger information times the frame's coherence, as the stated reason a construal route should be framed rather than a free kernel. Order is typed into the innovation account, not the drift.
3. **A hybrid in which evidence stays diagonal and exactly Bayes, and only a non-evidential route rotates**, with a spike prior at commutativity and singular information there (Prop. Id). This answers the record's oldest objection (C14 O5) in a narrow, provable form.
4. **The cube with one body twin per vertex**, read by the degree-r Möbius truncation, and calls placed so membership is exact.

### 5.4 Expressivity
- Against attention and linear attention: a normalised two-sided product on a PSD state, read on its diagonal.
- Against diagonal SSMs: non-commuting per-input maps with positivity kept.
- Against OOMs: the same law class, with positivity decidable by construction.
- Against IO-HMMs: strictly more at equal |𝒥| (Prop. Coh′), not more than a refinement in approximation.

The design says all four correctly. What it buys is bias with a proof, not capacity her data could detect at small |𝒥|.

### 5.5 Objections and repairs
- **CV4-S1 (serious; claimed novelty 2 pre-empted, and the count argument rests on it).**
  - *Objection.* "The configuration law as the Born read of a Gaussian amplitude block, which places a hybrid quantum–classical filter inside a Gaussian family's representation" is the unravelling picture: any density operator is the second moment of a random amplitude, and any CPTP step is realised by linear random maps on it (K4).
  - *The count.* The count argument (2 kinds "because every P_J already is a covariance") follows from that relabelling and does not stand without it. P_J is a covariance over continuous coordinates *within* a configuration. ρ is a covariance *across* configurations, n² numbers per vertex that no P_J holds. Calling it "a Gaussian block" does not put it in the family as the family was defined.
  - *Repair.* Credit Dalibard–Castin–Mølmer, Gisin–Percival, Carmichael and Wiseman. State the count as CCU1 and CCU2 framed it: the family is *widened* to hybrid states (a decision for the round, not a reparameterisation), 3 kinds as written. The amplitude form remains useful as an implementation (it gives the permanental-process sampler and exact linear propagation), not as the reason for the count.
- **CV4-S2 (serious; claimed novelty 1 pre-empted in form).**
  - *Objection.* Prop. K ("no displacement without information; the displacement is bounded by it") and Prop. Inn ("classical non-disturbing construals commute") are the information–disturbance trade-off and its classical contrast: in quantum theory there is no information without disturbance (Busch 2009; Fuchs and Peres 1996), while classical measurements can always be made non-disturbing.
  - *Repair.* Credit them. Restate the novelty as the transfer of the trade-off to a construal route, with the Hellinger–coherence bound (KB) in the frame-diagonal martingale setting, and the consequence for the line's accounts (order belongs to the innovation's bettor-for, not the drift's capped bettor-against). The propositions stand.
- **CV4-m1 (minor; the reach of Prop. Sep).** Over any finite life the realised states and tests form a finite matrix, and every finite nonnegative matrix has a finite nonnegative factorisation. So Sep separates the *generated family*, not anything her record could show; Sep(d) concedes the approximate case at small |𝒥|. *Repair:* say "the frame family has no finite classical realisation", not "her route", and report the Ben-Tal–Nemirovski size needed at the resolution her data reach as a read.
- **CV4-m2 (minor; join).** Clause W = CV1's E14 = CV6's W2, and CV6's Clause AG is its zero-cost subset (§1.2). (LIT♮′) is the cube at r = 1 linearised (CV4 says so). *Repair:* one line in each.
- **CV4-m3 (minor; credit).** The squared-Gaussian (permanental) sampler for (BORN) is credited. Add that size-biasing by ‖ψ‖² is the standard "ostensible to actual probability" reweighting of linear unravellings (Wiseman 1996).

### 5.6 One operation?
2 write rules. 2 kinds only with the first kind's sentence amended; 3 under the sentence as written (CV4 states both). 8 folded, 15 apart (14 with the Born-read clause inside A1).

---

## 6. CV5: what lasts, learned in her own life

### 6.1 Strongest form
- **ℛ♯.** Every learned block is filtered under a jump latent and is exactly inert without reactivation. Its evidence is exact on Gaussian sites at each branch's own centre, and calibrated at any centres. It collapses after conditioning.
- **The lifetime law** is a mover–stayer survival S(τ) = s + (1 − s)(1 + τ)^{−α} in information age. It is learned from her own blocks' resolved revisions and survivals, pooled by structural class, with population material only as a weak hyperprior, and with events booked at resolution so the hazard does not confirm itself.
- **Bounded without the pull.** Any s > 0 makes the expected number of false revisions over a life finite, ≈ ε_N log(1/s), while every detectable shift is still revised at every age at a cost logarithmic in age. With no mean pulled, settled conventions are bounded.
- **The trilemma is corrected.** What needs a restoring force is tracking of arbitrarily slow change, not revision.
- **One clock** covers the public copies and the slowest feature member.

### 6.2 Prior work
- Credited, thoroughly: directional and partial forgetting (Kulhavý and Kárný; Bittanti et al.; Dedecius, Nagy and Kárný); resetting (Goodwin et al.; Fortescue et al.); geometric pooling (Kulhavý and Zarrop, which makes the join's relaxation an exact special case); change-point filters with learned hazards (Adams and MacKay; Wilson, Nassar and Gold 2010; Turner et al.); GPB/IMM; latent causes (Gershman et al.); frailty and cure models (Vaupel et al.; Aalen; Boag; Berkson and Gage; Maller and Zhou); mover–stayer (Blumen, Kogan and McCarthy); Ljung and Gunnarsson; Friedkin and Johnsen; Anderson and Schooler; Jost; Benna and Fusi.
- **Not credited:** the property "bounded probability of ever falsely rejecting, while every true alternative is eventually detected" is Robbins' power-one tests (Darling and Robbins 1968; Robbins 1970), proved with Ville's inequality on a mixture martingale (checked). In the record it is CI4's e-detector guarantee (Shin, Ramdas and Rinaldo, sums of e-processes started at each time; record, CI4 and CCI2). A summable hazard is a mixture of e-processes with summable weights.

### 6.3 What survives as new
1. **A lifetime law learned in the learner's own deployment**: mover–stayer in information age, pooled across the learner's own parameter blocks by structural type, with events booked at resolution (Prop. H2). That makes the estimate not self-confirming and reachable within one life (H1(d)).
2. **The per-centre exact evidence** as the whole architecture's only forgetting clause, with the join's relaxation as its exact information-form special case (§8.1).
3. **Prop. T's relocation of the trilemma** to slow tracking.

### 6.4 Expressivity
- Forgetting curves from exponential (d > 0, s = 1), through power law (s = 0), to power law with a plateau (s > 0), with multi-timescale retention from a learned spread of (α, s) and no cascade of variables.
- Against Gated DeltaNet, Titans and Mamba, the distinction stays sharp: confidence is released only on excitation, only against evidence, and content is kept.
- What it cannot do is track arbitrarily slow drift without lag at s > 0 (the d row, stated).

### 6.5 Objections and repairs
- **CV5-S1 (serious; claimed novelty 3 pre-empted in form).**
  - *Objection.* "Prop. B and Prop. T: bounded drift and revision of detectable shifts at every age, together, with no restoring force" is the power-one property. With a summable mixing weight over start times (Σπ_r/(1 − π_r) ≈ log(1/s)), Ville's inequality bounds the probability of ever crossing, and any persistent detectable alternative drives the mixture to infinity. The line already holds this as CI4's Prop. 2 (e-detectors).
  - *Repair.* Credit Darling and Robbins, Robbins 1970, Ville, and Shin–Ramdas–Rinaldo via CI4. State that ℛ♯'s contribution is to *learn* the summable weights (the stayer atom) from her own blocks' history, and to place them in information age. The bound itself is the tool's.
- **CV5-m1 (minor; identification).** Mover–stayer models have a known near-confounding of the stayer fraction with slow movers near the follow-up horizon (Frydman 1984 on estimating mover–stayer models, prior reading). H1(b) states the follow-up condition. *Repair:* report the joint posterior of (s_j, α_j) per class, not their marginal widths, so a testbed can see when "stayer" means "slower than observed".
- **CV5-m2 (minor; join).** CV1 §4.2(d) and CV6 §2.8 still carry the misstated trilemma (CV1-S1). CV6's Prop. ADT reads τ_a from a Lomax hazard. With s > 0 openings are finite in number per regime, so (ADT) holds eventually for every block. *Repair:* note in §9 that ℛ♯ makes CV6's dwell-time condition easier, and supply τ_a's formula under (HAZ♯).

### 6.6 One operation?
Yes: 2 rules, 2 kinds, no new exception. Index roots now range over blocks and the slowest feature member, which widens the family and is stated.

---

## 7. CV6: one storage read twice, and the agreement wire

### 7.1 Strongest form
- **One certificate.** One nonnegative comparison matrix over every carried node, fast and slow, round CU's parts included. Each entry is a block norm in the node's own metric, read from what the join carries. One Perron root certifies the tick. Its Perron vectors give one block-diagonal quadratic storage, read again at the world port for her side's passivity indices (Moylan–Hill with diagonal multipliers).
- **Clocks.** They separate exactly by an M-matrix Schur complement. Its fast half is the spectral gap the slow theory assumed, and its slow half's first-order limit is CT5's comparison matrix, with the fast loops' DC gains in its feedback columns.
- **Non-normal blocks** are handled by comparison of block norms. Reopening gains enter by an average-dwell-time term set by the hazard.
- **Clause AG.** It places Claude's regulating role on calls already made: a call whose onset and context equal the twin's *is* the twin's call, so its drafts are need-free twin parts at zero cost. Membership is a need-chosen garbling (class 1).

### 7.2 Prior work
- Credited: Dashkovskiy, Rüffer and Wirth; Bellman; Šiljak; Rantzer; Davydov, Jafarpour and Bullo; Moylan and Hill; Willems; Saberi and Khalil; Kokotović et al.; Berman and Plemmons; Hespanha and Morse; Trefethen and Embree; Kim, Papamakarios and Mnih; Rubin; Berger and Wolpert; Angrist, Imbens and Rubin.
- **Not credited:**
  - For systems with neutral directions (conserved quantities, consensus, inert components), the field's standard tool is weak and semi-contraction: contraction on a quotient, with a dichotomy for weakly contracting trajectories (Jafarpour, Cisneros-Velarde and Bullo, arXiv 2005.09774, checked; Wang and Slotine's partial contraction, prior reading).
  - Prop. NN's "comparison matrices of block norms never under-read" is Feingold and Varga 1962.
  - Clause AG, which keeps only the logged events where the logged action equals the target policy's, is the replay method of off-policy evaluation (Li, Chu, Langford and Wang 2011, checked), and per-decision importance sampling with indicator weights for a deterministic target (Precup, Sutton and Singh 2000, prior reading).

### 7.3 What survives as new
1. One comparison matrix over every learner *and* every carried statistic of an agent that learns from data its own acts produce, with each entry sourced from what it carries (Table E).
2. The same storage at the port, so internal contraction and pair passivity cannot rest on incompatible functions.
3. The Schur-complement statement that the fast reads are what make the slow columns finite (Prop. CLK). It is not in CT5 or CU6, and it is the round's best certificate result.
4. The dwell-time reading of reopening, with τ_a set by the hazard.
5. **Clause AG** as an exact, zero-cost identification of which calls of a frozen language model are the counterfactual self's. The replay-method idea is old; using it to type a frozen model's drafts as need-free is new.

### 7.4 Expressivity
- Reads add no function class. Clause AG adds one behaviour: Claude's need-free construals of her own exchange reach her act through p^∅ under open gates at the reference wire.
- Against SSMs: eigenvalue parametrisations do not compose under feedback, which is right.
- Against Hopfield and Cohen–Grossberg: V is a storage for a non-symmetric, multi-clock interconnection.

### 7.5 Objections and repairs
- **CV6-S1 (serious; a load-bearing statement fails as written).**
  - *Objection.* Prop. ONE certifies "the whole tick, fast and slow" if ρ(N̄) < 1. But by ℛ's (R0), every block not reactivated on a tick is the identity map, so its diagonal entry is exactly 1. On a lossless direction (CV6's own §2.8: the common value of a pair's convention; CV5's held blocks between openings) the entry is 1 in every metric. Then ρ(N̄) ≥ 1 on every tick on which any block is inert (K1: 1.021 coupled; exactly 1.000 when decoupled), so the certificate is never met.
  - *The field's form.* In this situation contraction theory uses *weak contraction* (ρ ≤ 1, non-expansive) together with *semi-contraction* on the quotient by the neutral subspace (Jafarpour, Cisneros-Velarde and Bullo).
  - *Repair, keeping the core.* (a) Split nodes per tick into excited and neutral. (b) Certify ρ(N̄_excited) < 1 on the excited SCCs (K1: 0.658). (c) Certify non-expansiveness (entries ≤ 1, no excited-to-neutral amplification) on the rest, which (R0) gives exactly. (d) State the whole-tick result as weak contraction plus semi-contraction modulo the inert and lossless subspace, with (ADT) governing transitions from neutral to excited. Prop. CLK's Schur complement then applies on the excited part.
- **CV6-m1 (minor; credits and tightness).** Feingold and Varga for Prop. NN. Under a common prior, CV3's exact metric is tighter than NN (§1.2). *Repair:* use CV3's metric for the consensus node where its prior assumption holds, and NN elsewhere.
- **CV6-m2 (minor; credit and a known caveat).**
  - *Objection.* Clause AG is the replay method (Li, Chu, Langford and Wang 2011; Precup et al. 2000). The replay literature's caveat applies: matched samples over-represent states where the two policies agree. Here those are low-need contexts, so p^∅'s regulating construals come disproportionately from calm stretches. Prop. AG(b) keeps this class 1 and mean-corrected per arrival, but the *distribution* of what is observed is skewed.
  - *Repair.* Credit both. Report, beside 𝔣_𝒜, the agreement fraction per need level as a read, so a testbed can see whose construals p^∅ holds.

### 7.6 One operation?
Yes: 2 rules, 2 kinds; 8 folded, 14 apart (15 with round CU's joined row). The certificate counts +1, not +2, under the convention that counts it. W1 is an E15 row, shown, not counted.

---

## 8. Joins, special cases, and the count

### 8.1 How the six join (CV1 as host)
- **Her body and senses (CV1, CV2, CV6, CV4's vertices).**
  - CV2's sorting replaces CV1's and CV6's learned open-loop body rows (CV1-S2). The twin then runs no learned block, and the drift reads are empty.
  - CV2's (INV) replaces CV1's (AT′) on the microphone (CV1-m2); (AT′) remains only for a mixed group with no declared family.
  - CV1's Prop. O and CV2's P5 are one corner.
  - CV4's per-vertex body twins become exact runs of CV2's program, with no learned transfer ("the vertices' body-model error", CV4's residual 2, disappears).
  - CV6's Prop. TW(c), the instrumented K_θ, is not needed for the declared body. It is kept for any sensed body component (CV2-m3).
- **The pair (CV1, CV3, CV6).** CV1's pair column ⊂ CV3's access resolvent. CV3's Prop. W is the exact metric under a common prior; CV6's Prop. NN is the comparison fallback; CV1's κ is the loosest of the three.
- **What lasts (CV1, CV5, CV6).** CV1's ℛ ⊂ CV5's ℛ♯ (at s = 0). CV1 §4.2(d) and CV6 §2.8 take CV5's Prop. T. CV6's Prop. ADT takes CV5's hazard for τ_a.
- **Construal and the literal route (CV1, CV4).** (LIT♮′) ⊂ CV4's cube (r = 1, linearised). CV4's frames enter only if the round widens the family.
- **The wire (CV1, CV4, CV6).** Clause AG ⊂ E14 = Clause W = W2. AG is the reference that changes nothing on the wire; E14/W2 is the K9 row that makes her word twins exact everywhere.
- **The certificate (CV6 over all).** Its nodes are CV1's components with CV2's twin node (fully declared: its diagonal is the program's own contraction), CV3's consensus node in CV3's metric, and CV5's blocks under ADT. On the quotient by the neutral subspace (CV6-S1).

### 8.2 Special cases
- CU6's (TB) = the series-parallel (innovation) twin. CV1's (TW) on learned rows = the parallel twin. CV2's twin = (TW) at zero model error, with every row declared.
- CU2 ⊂ CV3 (SC(a)); CU5 ⊂ CV3 (SC(b)); CT4 ⊂ CV3 (SC(c)).
- CU3's ℛ = CV5's ℛ♯ at s = 0. The join's (INF♭) = ℛ♯ with the gate off, the evidence ignored and the information-form collapse (exact).
- CT5's comparison matrix = CV6's slow Schur complement to first order.
- CU4's (READ) and CU6's (LIT♮) ⊂ CV4's cube.
- CV1's (AT′) = CV2's (INV) with all p dimensions imputed (the half-duplex limit).

### 8.3 Count per design with the join (CV1 as host, the design's part in place)

| Design | Write rules | Kinds of state | Exceptions | Note |
|---|---|---|---|---|
| CV1 | 2 | 2 | 8 folded, 14 apart (15 with the latent-gate clause apart) | index roots widened to blocks (stated) |
| CV2 | 2 | 2 | 8 folded, 14 apart | removes learned body blocks from the twin; A1 gains the family misfit (CV2-S1) |
| CV3 | 2 | 2 | 8 folded, 14 apart (15) | replaces the public copies and CU5's b^c pair |
| CV4 | 2 | 2 with the amended sentence; **3** as written | 8 folded, 15 apart (14 with the Born read in A1) | the amendment is a widening of the family, not a reparameterisation (CV4-S1) |
| CV5 | 2 | 2 | no new exception | the family's roots range over blocks and the slowest feature member |
| CV6 | 2 | 2 | 8 folded, 14 apart; the certificate +1 under the convention that counts it | reads only; Clause AG folds into C1 |

---

## 9. Expressivity of the round against the standard operations

| Operation | What the round adds | What it still lacks |
|---|---|---|
| Softmax attention | a key that is annihilated rather than scored, with values that are invariants of a nuisance (CV2); a query–key generator acting by conjugation on a PSD state (CV4); a perceiver-keyed read with a choice-likelihood correction and every order of a two-measure recursion (CV3) | content-addressed composition over fresh tokens at scale |
| Linear attention, DeltaNet, Titans | forgetting as an evidence-resolved release of confidence, with a learned stayer fraction (CV5) | parallel scans |
| S4, Mamba | two runs of one declared program on one noise, exact on integrating modes (CV2); clocks composed by a Schur complement (CV6) | HiPPO memory at fixed cost |
| NTM, memory networks | none new in storage | learned read/write programs |
| Hopfield, attractors | Bayesian hysteresis with a finite total escape mass (CV5); a non-symmetric storage from Perron weights (CV6) | pattern completion |
| Predictive coding, active inference | infinite attenuation on her emission's span, no precision estimated (CV2); another's channel and choice inverted with no common generative model (CV3) | one variational principle |
| Each field's own operation | GSC/oblique projection and unknown-input observers (CV2 contains them); Gibbs scan operators and Golub–Morris (CV3); unravellings, OOMs and lift theory (CV4); power-one tests, frailty and directional forgetting (CV5); network small gain, singular perturbation and replay evaluation (CV6) | semi-contraction for neutral directions (CV6-S1); a declared-family selection rule (CV2-S1) |

---

## 10. Picks, strongest operations, slots for round CW

**Most original: CV4.** Its §3 is the first answer in this line to C14's objection O5 ("is the quantum structure doing work?") that is a theorem rather than an example:
- exact separation from every finite classical refinement through lift theory;
- the same law class as OOMs, conceded;
- a Hellinger-bounded displacement and order typed into the innovation;
- a singular-information account of why the bias is hard to earn at her data scale.

Two of its claims are pre-empted (unravellings; information–disturbance). Its separation argument and its use against a cognitive rival are not. Second: CV2, for the program/model criterion and the occlusion corner proved maximal.

**Boldest: CV2.** It declares that her body is a program, so the twin is exact with no model at all. It takes her own voice off the microphone, replaces the round's learned self/world split by an invariant that refuses to hear him in the subspace her voice could fill, and accepts that loss as physics. Second: CV6, which stakes the whole tick on one Perron root (once repaired to its quotient).

**Strongest operations.**
- CV2's program-and-invariant step (P1 with (INV)) as the self-and-senses part of the tick.
- CV3's access resolvent as the pair column, in its exact metric.
- CV5's ℛ♯ with the learned stayer fraction as the join's one forgetting clause.
- CV6's Schur-complement certificate, on the quotient by neutral directions.

**Proposed slots for round CW (a deepening round; six).**

| Slot | Deepens | Content |
|---|---|---|
| **CW1** | CV1 + CV2–CV6 | **The join written once with round CV's parts.** CV2's sorting and (INV) in place of learned body rows and (AT′); CV3's access resolvent with its exact metric (NN as fallback); CV5's ℛ♯ with Prop. T in place of CU3's trilemma (CV1-S1); CV6's certificate on the quotient by inert and lossless directions; Clause AG as the reference with E14/W2 as its row; every credit of this critique; the count apart and folded. Nothing new added |
| **CW2** | CV2 | **Her senses at the edge of the family.** The family-misfit leak turned into occlusion by a need-free out-of-family test (CV2-S1); family selection on need-free material; a shared transduction for the lift by randomising over the family (CV2-m1); the rule for a sensed body component at S4 (CV2-m3); any visual mixed group |
| **CW3** | CV3 | **The pair beyond its stipulations.** The symmetric type expansion priced; more than two parties, where Γ need not be reversible and Prop. W fails (the genuinely non-normal case); credits to Gibbs scan theory (CV3-S1); common learning with continuous signals stated or left as a conjecture (CV3-m2); what one partner identifies |
| **CW4** | CV4 | **Construal decided on the count.** The family widened to hybrid states, argued as a widening with its cost, against a third kind (CV4-S1); Props K and Inn credited to information–disturbance (CV4-S2); Sep restated for the generated family, with the approximate classical size her data could resolve as a read; θ's singular information against K10's scale |
| **CW5** | CV5 | **What lasts, across the whole state.** ℛ♯ with a learned stayer fraction on blocks, public copies, the slowest feature and the pair's common value; the power-one credit and CI4's e-detector link (CV5-S1); (s, α) identified jointly (CV5-m1); the d row against s for slow tracking; ℛ♯'s effect on CV6's dwell time; the prior pull's row left open |
| **CW6** | CV6 | **One certificate with neutral directions.** Weak contraction with semi-contraction on the quotient by inert and lossless nodes (CV6-S1); the excited subgraph per tick; dwell-time transitions between neutral and excited; port storage against the less conservative KYP and passivity rows (skew couplings that small gain cannot certify); Clause AG's agreement fraction per need level (CV6-m2) |

If one slot must wait, CW6 can fold into CW1. CW1 should not wait, because both of this round's contradictions (the twin's body rows; the trilemma) are settled only in the host.

---

## 11. Sources

**Checked this session (record, abstract or summary, by web search):**
- Liu, J. S., Wong, W. H. and Kong, A. (1995). Covariance structure and convergence rate of the Gibbs sampler with various scans. *JRSS B* 57(1):157–169 (record).
- Amit, Y. (1996). Convergence properties of the Gibbs sampler for perturbations of Gaussians. *Ann. Statist.* 24(1) (two-block rate as squared maximal correlation).
- Darling, D. A. and Robbins, H. (1968); Robbins, H. (1970): power-one sequential tests with Ville's inequality (seen through secondary statements in the sequential-testing literature).
- Shin, J., Ramdas, A. and Rinaldo, A. (2023). E-detectors: a nonparametric framework for sequential change detection. *NEJSDS*; arXiv 2203.03532.
- Jafarpour, S., Cisneros-Velarde, P. and Bullo, F. Weak and semi-contraction for network systems and diffusively coupled oscillators. arXiv 2005.09774.
- Fahrmeir, L. (1992). Posterior mode estimation by extended Kalman filtering for multivariate dynamic generalized linear models. *JASA* 87(418):501–509. Fahrmeir, L. and Kaufmann, H. (1991). On Kalman filtering, posterior mode estimation and Fisher scoring in dynamic exponential family regression. *Metrika* 38:37–60.
- Ollivier, Y. (2018). Online natural gradient as a Kalman filter. *Electron. J. Statist.* 12(2):2930–2961.
- Dalibard, J., Castin, Y. and Mølmer, K. (1992). Wave-function approach to dissipative processes in quantum optics. *PRL* 68:580–583. Gisin, N. and Percival, I. C. (1992). *Phys. Lett. A* 167:315–318.
- Behrens, R. T. and Scharf, L. L. (1994). Signal processing applications of oblique projection operators. *IEEE Trans. Signal Process.* 42(6):1413–1424.
- Li, L., Chu, W., Langford, J. and Wang, X. (2011). Unbiased offline evaluation of contextual-bandit-based news article recommendation algorithms. WSDM; arXiv 1003.5956.
- Bareinboim, E., Correa, J. D., Ibeling, D. and Icard, T. (2022). On Pearl's hierarchy and the foundations of causal inference. ACM book chapter.
- Feingold, D. G. and Varga, R. S. (1962). Block diagonally dominant matrices and generalizations of the Gerschgorin circle theorem. *Pacific J. Math.* 12:1241–1250.
- Fuchs, C. A. and Peres, A. (1996). Quantum-state disturbance versus information gain. *PRA* 53:2038.
- Narendra, K. S. and Parthasarathy, K. (1990). Identification and control of dynamical systems using neural networks. *IEEE Trans. Neural Netw.* 1(1):4–27.

**Prior reading, not re-checked:** Roberts and Sahu 1997; Samet 1998; Carmichael 1993; Wiseman 1996; Busch 2009; Heinosaari and Wolf 2010; Frisch–Waugh–Lovell; Bell 1981 and Requarth and Sawtell (electrosensory negative images); Tobin et al. 2017; Ljung, *System Identification* (output-error models); Wang and Slotine 2005; Precup, Sutton and Singh 2000; Frydman 1984; Balke and Pearl 1994.

**Repository:** round CV's 00-brief.md and CV1–CV6; round CU's critiques (CCU2 in full); report.md; CI4 and critic-CCI2.md (e-detectors; Ollivier); critic-CCT2.md (Davydov–Jafarpour–Bullo); CE6, CJ1, CJ4 (the causal hierarchy).

No dataset or code was downloaded. No experiment was run.
