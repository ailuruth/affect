# Critic CCU2 on round CU: originality against prior work, and expressivity

Critic CCU2, round CU (widening; full pace), 2026-12-14. Angle (00-brief.md, Critique table): originality against prior work, read in the original (ML, neuroscience, physics, mathematics); what is genuinely new; expressivity against attention, SSMs, memories and each field's own standard operation.

## Summary table

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| CU1 her body run on typed commands | 2 | 3 | no |
| CU2 the consensus resolvent | 1 | 3 | no |
| CU3 learning held labile on recall | 1 | 3 | no |
| CU4 construal in a frame, on a cube of partial twins | 1 | 3 | no |
| CU5 inverse planning through his access | 1 | 3 | no |
| CU6 the join written once with round CT's parts | 1 | 2 | no |

**Most original: CU1. Boldest: CU4.** (Seconds: CU4 for originality, through its cube; CU2 for boldness.)

**Read, as the brief binds.** Round CU's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §§1–3 (K13 and the IS-9 carry, read through problem-internal-state-v2.md as cited by the designs); report.md (the summary after round CT, Report 96, the open-questions list); round CT's critiques (critic-CCT2.md in full, my predecessor; the CU slot tables of CCT1 and CCT3); CU1–CU6 in full, except CU6 §§9–13, which I skimmed.

**The repository was searched before anything is called uncredited.** I searched candidates/ and notes/ for Krishnamurthy, inverse filtering, Cripps, common learning, Legaspi, Körding, Gershman 2014, Anderson–Schooler, observable operator models, Monras/HQMM, Lüders, density operators, Dragan, Reddy, Breazeal, Golub, IO-HMM, Kamenica.
- **In the record:** observable operator models and weighted automata (CCR2, CS5, CT1, CT6); HQMMs (CB3 on round B's B2); density-operator joint states with Kraus steps for the dyad (IS-v2 rounds A–E: B2, D2, E5 "joint dyad", with C14's objection O5, "is the quantum structure doing work?"); notes/wang-2014-quantum-question-order.md; Anderson and Schooler (CD6, CL2); Breazeal et al. 2005 (CM5); Kamenica–Gentzkow (CP4, CQ1); IO-HMMs (round AQ); Blom and Bar-Shalom's IMM (CT6, CU6).
- **Not in the record:** inverse filtering of an adversary's estimate and sensor (Krishnamurthy and coauthors; Mattila et al.); inferring another's internal model by inverse planning (Reddy, Dragan and Levine 2018); simulation-theoretic perspective taking with false-belief tests on a robot (Breazeal, Gray and Berlin 2009); Bayesian causal inference of self-attribution (Körding et al. 2007; Legaspi and Toyoizumi 2019); common learning (Cripps, Ely, Mailath and Samuelson 2008); heterogeneous-prior higher-order expectations in dynamic Gaussian markets (Banerjee, Kaniel and Kremer 2009); nonparametric switching-Kalman memory updating (Gershman, Radulescu, Norman and Niv 2014); directional forgetting and covariance resetting in recursive estimation (Kulhavý and Kárný 1984; Goodwin, Teoh and Elliott 1986).

**Source status.** "Checked": abstract, record or summary seen this session by web search. "Prior reading": not re-checked. See §11.

**Checks** (/tmp/claude-0/ccu2/check.py; output in check.out). Four identities on fixed random numbers; none models her or anyone.

| Id | What | Result |
|---|---|---|
| K1 | A classical signal-conditioned Markov kernel on 5 configurations followed by a diagonal (identical-learning) factor, two signals in both orders | ‖Δw‖₁ = 0.185: order effects in identical-learning form without any frame or coherence |
| K1b | CU4's Kraus step as a linear map on vec ρ (dimension \|𝒥\|²) | error 6·10⁻¹⁷: the route is an observable-operator model of dimension \|𝒥\|² with positivity built in |
| K2 | CU2's (RB): boundary belief P(X_c ≥ a \| X_0 = a) as the canonical correlation ρ rises | a = −1 (the side where p > ½ is possible): 0.841, 0.718, 0.591, 0.528 at ρ = 0, 0.5, 0.9, 0.99. Evident p-belief of the threshold event **falls** as s = ρ² → 1 |
| K3 | Scalar body, true transfer (0.9, 1.0), learned (0.9, 0.8); a 100-tick need gap; CU6's twin b^♮ = m^B − Δ against the never-needy body run on the same noise | zero before the gap; 2.0 at the gap's end; decays after. CU6's twin carries (model error) × (need gap) per path; CU1's program run on the twin tape is exact by construction |

**Grades** (as CCT2). Fatal: no repair keeps the core. Serious (S): a claimed novelty is pre-empted, a load-bearing statement fails as written, or two designs contradict each other on something the join must settle. Minor (m): a missing credit or a framing to correct, with no effect on the core. Every objection carries a repair.

---

## 1. Round-wide findings

1. **No design adds a write rule or a kind of state** (§8), and every repair below is a credit, a restated claim or a choice between siblings. Two designs widen the carried family rather than add to it (CU3: a two-branch index root on blocks; CU4: hybrid density states), and the count should say so in a sentence.

2. **The round's two convergences.**
   - *The twin of her body* was built twice, independently, in two forms that disagree on one term. CU1 runs the declared generator on the twin's command with the tape's shared exogenous draws and **never** reads the residual (its row S-inj is excluded, P4). CU6 runs its learned body transfer on the gap and subtracts it from her believed body, so the twin **does** carry the actual innovation. Under body-model error the second form puts (model error) × (need gap) into the twin per path (K3). This is the round's contradiction (CU1-S2, CU6-S1).
   - *Need provenance without saturation* was solved twice. CU4's cube of partial twins read at the Bernoulli product of the gates, and CU6's twin-plus-one-piece-per-need (LIT♮). CU6's piece δσ^{(k)} = σ(u^{(k)}) − σ(u^{(1)}) is exactly the singleton Möbius component μv({k}) of CU4's vertex function, linearised and read at μ_k. So **CU6's routing is CU4's cube truncated at Möbius degree 1**, with the interactions (degree ≥ 2) sent to κ^{rest} instead of read at Π_{k∈S}γ_k. The convergence, with the same membership argument (coupled draws on the act's own uniforms), is strong evidence for the structure; CU4 is the general form, CU6 the cheap corner.

3. **Pre-emptions from outside the record** (each with the design that needs it).
   - CU5's headline novelties (an access garbling of the inferrer's own state, inferred from the other's acts inside a nested closed-form filter; inversion of the other's choice to recover what he carries) are inverse filtering in the counter-adversarial line, Kalman case included (CU5-S1).
   - CU3's reactivation gate and confidence-releasing jump are, in estimation theory, directional forgetting and covariance resetting; its reconsolidation reading is Gershman et al. 2014 (CU3-S1).
   - CU1's split by responsibility is, as a mechanism for attributing sensation to oneself, Bayesian causal inference of agency (CU1-S1).
   - CU4's non-commutativity is not quantum in what it can do: a classical signal-conditioned kernel gives the same order effects (K1), and the whole route is a positivity-safe OOM of dimension |𝒥|² (K1b), a family the record already holds (CU4-S1).
   - CU2's commonality spectrum is the squared canonical spectrum, the contraction rate of alternating conditional expectations. It is the operator behind common learning (Cripps et al. 2008), and it is not common p-belief (K2; CU2-S1).

---

## 2. CU1: her body run on typed commands

### 2.1 Strongest form
One map 𝔊 (plant ∘ body ∘ transduction, read in her chart) is run each tick on three command tapes sharing one exogenous tape: her emitted command, the need-free first proposal made feasible on the twin's own plant, and each other party's lifted command. Because her plant is a declared program, the counterfactual of her body is computed, not estimated. The sensed stream is split before any belief step by a softmax over configurations of sources whose keys are the runs' predictions. Her own law reads only the twin run; acceptance alone reads the actual plant. So the efference twin, the plant twin and the lift through her body are one object, the plant door closes by derivation (P1, S2: exactly 0 in every cell), twin letters equal perceived letters noise-for-noise on declared channels (P3), and the IS-9 echo mask becomes a case of the split.

### 2.2 Prior work (read against the original)
- **Reafference and forward models** (von Holst and Mittelstaedt 1950; Wolpert, Ghahramani and Jordan 1995; Houde and Nagarajan 2011; Niziolek et al. 2013; Lind et al. 2014): credited, and the design reads them correctly. Niziolek et al.'s finding (the efference prediction tracks the target, not the production) is used carefully: the twin plays the target's role, and the gap is a read, never corrected toward.
- **Responsibility as a softmax of forward-model errors:** MOSAIC (Wolpert and Kawato 1998; Haruno et al. 2001), credited. **Attributing a sensation to self versus world by Bayesian causal inference** is a separate, closer line: causal inference in multisensory perception (Körding, Beierholm, Ma, Quartz, Tenenbaum and Shams 2007, prior reading), and the Bayesian model of sense of agency that treats "did my action cause this outcome" as common-cause inference weighted by cue reliability (Legaspi and Toyoizumi 2019, *Nat. Commun.* 10; checked; adapted from Sato, Toyoizumi and Aihara's ventriloquism model). (AT) with two sources is that computation.
- **Shared-noise counterfactual runs:** twin networks (credited); in simulation this is common random numbers (Glasserman and Yao 1992, prior reading).
- **The lift as analysis by synthesis through one's own motor system:** Yoshida and Man and Wolpert, Doya and Kawato 2003 (credited); also the motor theory (Liberman and Mattingly 1985), HAMMER's paired inverse–forward models for recognising others' actions (Demiris and Khadhouri 2006) and the MNS models (Oztop, Kawato and Arbib 2006), all prior reading.
- **Removing one's own voice from a microphone:** acoustic echo cancellation with double-talk detection (credited) is the field's standard operation; target-speaker extraction with a reference embedding (for example SpeakerBeam, Žmolíková et al. 2019, prior reading) is the learned feature-level version.

### 2.3 What survives as new
1. **One generator on typed tapes with a shared exogenous tape**, so that the twin of her body is exact per path wherever her body is a program, and the same generator lifts others. The pieces exist apart (CRN, IMC's model branch, analysis by synthesis); their union as the object her own law reads is not in any source I found.
2. **Split before read, with counterfactual-capable keys**: the self key can be re-evaluated at the twin's command (P5 b), so "what would be left had she not moved like that" is a read. Causal-inference models of agency attribute; they do not re-key on a coupled counterfactual.
3. **The refusal to inject the residual into the twin** (P4), argued from the separation principle and used only where it is exact. This is the sentence the join needs (§1.2).

### 2.4 Expressivity
Against softmax attention, (AT) is attention whose keys are generated by running a dynamical model on a command; its values are innovation shares that sum exactly to the observation, and its outputs are typed by source. A Mamba or S4 layer can carry the twin only if handed u^♮ as an input; the gain is the pair of runs on one noise and the typing, not the function class. Against active inference (Brown et al. 2013), the point is right and sharp: there the predicted reafference already carries preferences, so a need-free counterpart needs a second model; here it is the same generator on the other tape. What CU1 cannot express alone is everything above the senses (beliefs about others, literal routing, the store), as it says.

### 2.5 Objections and repairs
- **CU1-S1 (serious; claimed novelty 2 pre-empted in form).** "Attention over generators" splitting sensation into self and world by a softmax of prediction errors is Bayesian causal inference of agency (Legaspi and Toyoizumi 2019; Körding et al. 2007) and, for controllers, MOSAIC. *Repair:* credit both lines; state the novelty as (a) keys that are counterfactual runs on coupled tapes and (b) the routing of the parts by accountability (reafference only to body sites; exafference only to intake and others' laws). The core is untouched.
- **CU1-S2 (serious; contradiction the join must settle, shared with CU6-S1).** On learned components (her body under ω_𝔅 = ♮ through K_θ, I_θ; the room path ℋ_θ) CU1's twin runs open loop and never reads the innovation. It is need-free per path, but at zero gap it drifts from her actual body by the learned blocks' error (its own failure mode 4, stated for the room path only; it holds for the body rows too). CU6 makes the opposite choice. *Repair, for both:* keep CU1's form wherever the component is a declared program; on learned rows, **anchor on quiescence**: run the twin open loop while the gap is nonzero, and re-anchor it to her believed body only after the gap has been zero for the declared memory of that component (C2). Re-anchoring then happens only when the actual body is already need-free, so the twin is exact per path and does not drift. Exogenous inputs to her body enter both runs through w_t from the exafferent parts (CU1's own route), which is what CU6 wanted from the innovation.
- **CU1-m1 (minor).** (AT)'s exact Wiener split needs additive mixing at the sensor. That holds for sound pressure at the microphone, not for prosody features or blendshapes, which are most of what she senses. *Repair:* say that the split's exact case is the waveform; for feature-level groups, name the standard operation (target-speaker extraction, or the chart's row with mixing in a learned space) and book its error in A1.
- **CU1-m2 (minor; credits).** Common random numbers; Liberman and Mattingly; Demiris and Khadhouri; Oztop, Kawato and Arbib.
- **CU1-m3 (minor; framing).** "The twin is IMC run on a counterfactual command, which IMC never does": tube MPC's nominal trajectory (record, CCT2) is a model run on a command different from the executed one. *Repair:* say "never read by the controller's own continuation", which is the true difference.

### 2.6 One operation?
Yes: 2 write rules, 2 kinds. The configuration index a per mixed group is one more index root in 𝒬⁺; x^♮ is a carried need-free statistic. It replaces CT2's learned twin on declared channels, CT1's π^{(1)} and the echo mask.

---

## 3. CU2: the consensus resolvent

### 3.1 Strongest form
Two parties' posterior means on a pair latent that contains the shared record, each under its own prior and channel model; the interim regressions (IR) under each measure form Golub and Morris's interaction structure, and one resolvent (1 − β)(I − β𝔹)⁻¹ gives every order of average expectation at once, its Abel limit a derived consensus with pseudopriors, and its spectrum the directions held in common. CT4's collapse (Prop. CR0), Morris and Shin's public weight (Prop. MS, K1b) and CT4's forecast fixed point (Prop. EQ) are special cases; heterogeneous priors, noisy views of the record and private information become representable. The moment recursions (Bar-Shalom and Campo) keep it a carried statistic.

### 3.2 Prior work
- **Golub and Morris (2020):** taken whole and credited, read in the original by the designer. **Samet 1998; Monderer and Samet 1989; Morris and Shin; Carlsson and van Damme; Kajii and Morris; Townsend; Nimark; Bar-Shalom and Campo:** credited.
- **Not credited:** *common learning* (Cripps, Ely, Mailath and Samuelson, *Econometrica* 76, 2008; checked): whether two agents with private signals come to *commonly* learn a parameter, proved by a contraction argument that writes one agent's expected signals, conditional on the other's, as a Markov chain. That operator is CU2's round trip S, and it is the closest prior use of it to ask the CU2 slot's question (what a pair can know in common from a record). *Heterogeneous-prior higher-order expectations in dynamic Gaussian models:* Banerjee, Kaniel and Kremer (*RFS* 22, 2009; checked), where disagreement about others' beliefs (a higher-order difference of opinion) is what makes higher orders matter. *The resolvent as the equilibrium of linear-quadratic network games:* Ballester, Calvó-Armengol and Zenou 2006 (Bonacich centrality; prior reading), of which Prop. EQ is the two-party, two-measure case.

### 3.3 What survives as new
The finite type space carried to a dynamic linear-Gaussian one recomputed each window from two filters' cross-moments under two measures; the resolvent at a learned depth rate used as a feature of a learned law rather than as an equilibrium; Prop. RB's closed form for evident p-belief of threshold sets on a canonical direction; and the typing that lets his law read what he actually perceived while her own law reads the twin.

### 3.4 Expressivity
One solve gives every order of a two-party belief recursion, which neither attention, an SSM nor a memory network represents without being told the measures. Against APPNP and DEQs the resolvent is the same algebra (credited); the content is where the stochastic structure comes from. Its outputs are affine in the means at the reference (degree D as a row), so CT4's ℐ_D, which reads full posteriors, stays.

### 3.5 Objections and repairs
- **CU2-S1 (serious; a load-bearing reading fails as written).** §0 and Prop. CK read the spectrum as graded common belief: "eigenvalues near 1 are what is commonly p-believed for p near 1". Common p-belief (Monderer and Samet) is a property of events, and the design's own Prop. RB shows it is not monotone in s_k = ρ²: on the side where p > ½ is reachable, evident p-belief of a threshold set **falls** as ρ → 1 (K2: 0.841 at ρ = 0 to 0.528 at ρ = 0.99), because a near-perfect correlate makes the boundary type's belief tend to ½, while an independent party is believed to sit at the prior mean. What the spectrum measures is the squared canonical correlation, the contraction rate of alternating conditional expectations (von Neumann; Breiman and Friedman; credited), which is the rate at which iterated expectations agree (Samet) and the operator of common learning (Cripps et al. 2008). *Repair:* rename the spectrum the **commonality spectrum** (agreement rate of iterated expectations, direction by direction); credit Cripps et al.; keep common p-belief only through Prop. RB for named events; drop the sentence equating s_k ≈ 1 with common p-belief near 1. Prop. CK(a) (eigenvalue 1 as the meet) stands.
- **CU2-m1 (minor; credits).** Banerjee, Kaniel and Kremer 2009; Ballester, Calvó-Armengol and Zenou 2006.
- **CU2-m2 (minor; identification, framing).** His prior P_c is separated from his constant manner only by acquaintance (B4), and Γ, β only through the coordination slope of his law. With one partner, most of (CR)'s new structure will sit at its hyperprior. *Repair:* report, beside each read, the share of its variance that comes from Π^pop_P rather than his letters, as CT4's Prop. D does per depth.
- **CU2-m3 (minor; join).** CU2's channel for him (fixed learned R^{rec}_c, R^{priv}_c) is CU5's access garbling with time-varying (K_s, R_s) frozen. *Repair:* state that CU5's (A) is the natural C_c, R_c in (TS) (§8.1).

### 3.6 One operation?
Yes: 2 rules, 2 kinds; (MOM) and his Riccati step are carried statistics. It replaces CT4's four public copies.

---

## 4. CU3: learning held labile on recall

### 4.1 Strongest form
Each learned block is filtered under a jump latent with two run lengths (held and freshest), the tick's own Laplace evidence weighs them before any collapse, jump mass accrues with the block's age in information under a learned Lomax hazard, and nothing moves without a weighted site. The join's one-sided relaxation is the same step with the evidence ignored before collapse (§4.1). Consequences: an unvisited block is kept exactly; a confirming recall after absence restores full confidence; a contradicted convention is revised in O(log age) recalls; drift on a lossless direction is logarithmic in recalls (Prop. L).

### 4.2 Prior work
- **Change-point filtering** (Adams and MacKay 2007; Fearnhead and Liu 2007; Nassar et al. 2010; Wilson, Nassar and Gold 2013; Page; Lorden): credited. **Reconsolidation** (Nader et al. 2000; Lee 2009; Pedreira et al. 2004; Sevenster et al. 2013) and **latent-cause models** (Gershman et al. 2017): credited. **Attractor physics** (Seung; Burak and Fiete; Koulakov et al.; Goldman et al.): credited.
- **Not credited:** Gershman, Radulescu, Norman and Niv 2014 (*PLoS CB* 10:e1003939; checked): a nonparametric switching Kalman filter in which gradual change updates an existing trace and abrupt change opens a new one, which is CU3's (R3)–(R4) read as memory. In adaptive estimation, **directional forgetting** (Kulhavý and Kárný 1984; Kulhavý and Zarrop 1993; prior reading) forgets only in directions the data excite, which is (R0) and the low-rank fresh branch; **covariance resetting on detected change** (Goodwin, Teoh and Elliott 1986; Fortescue, Kershenbaum and Ydstie 1981's variable forgetting; prior reading) is the content-keeping, confidence-releasing jump. Power-law retention as optimal adaptation to environmental statistics is Anderson and Schooler 1991 (record, CD6) and, for multiple timescales, Körding, Tenenbaum and Shadmehr 2007 (prior reading). Collapse-before-update versus after is the GPB/IMM distinction (Blom and Bar-Shalom 1988; record).

### 4.3 What survives as new
The Bayes-factor resolution of a directional-forgetting estimator at each excitation, with age measured in the block's own information and a Lomax hazard chosen at the edge of divergence (Prop. L(d)); and its placement as the slow learners' forgetting inside a join whose fast layer already uses the same predict–condition–collapse.

### 4.4 Expressivity
Against Gated DeltaNet, Titans and Mamba, the distinction is correct and well put: their forgetting is a global or input-gated decay of content; ℛ releases confidence, not content, only on excitation and only against evidence. Against the HGF, precision does not fall without data. What it cannot express, as stated, is smooth drift without a staircase (the d_b row repairs it).

### 4.5 Objections and repairs
- **CU3-S1 (serious; claimed novelties pre-empted).** §4.2 lists three additions "from the field": the reactivation gate, age in information with a power-law hazard, and the content-keeping jump. The first is directional forgetting, the third covariance resetting, and the reconsolidation reading of the whole is Gershman et al. 2014; the power law from environmental statistics is Anderson and Schooler. *Repair:* credit these; state the novelty as the evidence-resolved, two-run-length form of directional forgetting with an information clock and a Lomax hazard, and Prop. L's trilemma. The operation is unchanged.
- **CU3-m1 (minor; framing of the slot's goal).** Prop. L(d) shows that drift stays unbounded (logarithmic) without a restoring force, and leaves the force at the prior pull. A second force exists that is not the pull: the pair. CU6's Prop. L′(d) shows that the *difference* of two parties' co-referential coordinates is dissipative. *Repair:* state "what lasts" as bounded disagreement with logarithmic common drift under ℛ, and multistable conventions (kept configurations from rule 2) as the bounded case, so the pull is not the only route.
- **CU3-m2 (minor; count).** A binary index root on *blocks* is new in placement: index roots so far index fast configurations. *Repair:* say that 𝒬⁺'s index roots now range over learned blocks too (a widening of the family, as for CU4), not a third kind.
- **CU3-m3 (minor).** "The join = ℛ with the evidence ignored" agrees with the join only to first order (covariance versus information mixing, §4.1). *Repair:* state the join as ℛ at α = 0 with collapse before update *in information form*, so the special case is exact.

### 4.6 One operation?
Yes: it replaces one clause of rule 1. 2 rules, 2 kinds.

---

## 5. CU4: construal in a frame, on a cube of partial twins

### 5.1 Strongest form
Two independent halves. (i) The literal copy's weights become the diagonal of a density operator; each construal is one Kraus step that conjugates CT3's own drift-and-innovation factor by a content-generated orthogonal frame (Cayley of a query–key skew generator), reducing exactly to CT3 at zero frame scale, which a spike prior keeps until the world's law earns it. Order effects in identical-learning form, predictable disturbance (Bhattacharyya dephasing in the frame), and coherence as act-silent state follow. (ii) Need provenance becomes a cube of coupled partial twins, one copy per set of needs allowed to tilt, read at the product law of the present gates: no union, no saturation, per-need reach γ_k, per-path IS-9 including membership (given shadow calls).

### 5.2 Prior work
- **Quantum cognition** (Busemeyer and Bruza; Pothos and Busemeyer; Wang and Busemeyer; Wang et al. 2014; Boyer-Kassem et al. 2016; the POVM reading of the QQ equality): credited and read honestly, including the negative evidence. **HQMMs** (Monras, Beige and Wiesner; Srinivasan, Gordon and Boots): credited. **Provenance semirings; Owen's multilinear extension; Harsanyi dividends:** credited.
- **Not credited:** the record's own density-operator dyad in IS-v2 rounds A–E (B2, D2, E5), with critic C14's objection O5 ("is the quantum structure doing work? a classical joint model does the same") and its dephasing ablation; **observable operator models** (Jaeger 2000; record, CCR2) and **norm-OOMs** (Zhao and Jaeger 2007; checked), which are linear operator models that avoid negative probabilities; Cayley-parameterised orthogonal recurrent maps (Helfrich, Willmott and Ye 2018, prior reading); input-output HMMs (Bengio and Frasconi 1995; record, round AQ) as the classical signal-conditioned kernel.

### 5.3 What survives as new
1. **The cube of coupled partial twins read at the Bernoulli product of the present gates.** Provenance polynomials are evaluated at probabilities in tuple-independent databases (credited), but evaluated here at *run* level on coupled draws, so membership is a coordinate of each vertex. This is new, and it is the round's best answer to CCT1's and CCT3's objections on CT3. CU6's (LIT♮) is its degree-1 corner (§1.2).
2. **A hybrid state in which evidence is diagonal and exactly Bayes and only the non-evidential route rotates**, with the commuting corner exactly the join's kinematics. Quantum-like models of judgement do not separate an evidential from a construal route.

### 5.4 Expressivity
Against attention and linear attention, the difference is real: a normalised two-sided product on a PSD state, read on its diagonal. Against diagonal SSMs (commuting across inputs) the frames give non-commuting per-input maps. But the right comparison is with classical non-diagonal maps (K1, K1b), below.

### 5.5 Objections and repairs
- **CU4-S1 (serious; the claimed capacities do not need quantum probability).** §6 says the join "cannot" make order matter in identical-learning form or hold ambivalence apart from uncertainty. (a) A classical signal-conditioned stochastic kernel on configurations followed by the diagonal factor gives order effects in identical-learning form (K1: ‖Δw‖₁ = 0.185). (b) The whole Kraus route is linear on vec ρ (K1b), so its sequence laws are those of an OOM/PSR of dimension |𝒥|², a family the record holds; the "coherence" coordinates are the extra dimensions of that linear state, and a classical refinement of configurations of size |𝒥|² carries the same information. (c) The record raised exactly this (C14 O5) against the IS-v2 density-matrix dyad. *Repair:* credit OOMs, norm-OOMs, IO-HMMs and the record's B2/D2/E5 with C14; restate what the CPTP form buys against the classical rivals at equal parameters: positivity by construction (OOMs' negative-probability problem avoided), |𝒥|(|𝒥|−1)/2 coordinates generated by M query–key heads rather than |𝒥|² free kernel entries, the frame-diagonal martingale with Bhattacharyya disturbance in closed form, and the spike at commutativity. Add the classical-kernel construal as a row (its ablation predicts the same order effects without Prop. Coh's evidence-invariant coherence). The cube half is unaffected.
- **CU4-m1 (minor; credits).** Jaeger; Zhao and Jaeger; Helfrich, Willmott and Ye; the record's IS-v2 quantum dyad.
- **CU4-m2 (minor; join).** The cube contains CU6's (LIT♮) as its Möbius-degree-1 linear corner. *Repair:* state it (Prop. NS gains a clause), and state the cost trade: |𝒱_r| full copies against K + 1 linear pieces, with degree ≥ 2 read at Π_{k∈S}γ_k (cube) or never (CU6's κ^{rest}).
- **CU4-m3 (minor; count).** Under the line's convention the hybrid state is a point of 𝒬⁺, but it widens the family from conditional-Gaussian mixtures to hybrid quantum–classical states. The design says this; the count line should carry it.

### 5.6 One operation?
2 rules, 2 kinds, with the family widened (stated). It replaces CT1's κ and CT3's κ^{(O)}.

---

## 6. CU5: inverse planning through his access

### 6.1 Strongest form
Her own tick run in his place (perceive through an access garbling computed from his letters; carry her law with his prior and forgetting; choose by her own gated tilt with his latent gates), inverted by Bayes on his letters into one Gaussian over what he carries about her and what is at stake for him. The nested carry is exact in closed form (N1); the planning score explains away stake against carry and is informative in proportion to his gates squared (IP, ID); her act's copy is centred on her twin letters with an access-shaped zero-mean width Γ that his conduct fills, so the self he saw enters her act only through what he did, with IS-9 per path (Prop. IS). CT4's public belief, BToM, inverse LMDP and Yoshida–Man are special cases.

### 6.2 Prior work
- **BToM, naive utility calculus, IRL, inverse LMDP, Townsend, Nimark, I-POMDPs, ToMnet, Kenny and DePaulo:** credited.
- **Not credited, and close:**
  - *Inverse filtering in counter-adversarial systems* (Krishnamurthy, Aprem, Rangaswamy, arXiv 1905.07230 "How to calibrate your adversary's capabilities"; Mattila, Rojas, Krishnamurthy and Wahlberg 2020, inverse filtering for HMMs; Krishnamurthy, Pattanayak, Gogineni, Kang and Rangaswamy 2020, adversarial radar inference; all checked). An adversary tracks *our* state with a Bayesian (in the Kalman case, Kalman) filter; we observe its actions; we estimate its posterior about us and calibrate its sensor accuracy. That is (A)+(C)+(I) without the homeostatic tilt: "his access to her" is "the adversary's sensor", "what he carries about her" is "the adversary's estimate of us".
  - *Inferring another's internal model from behaviour by inverse planning:* Reddy, Dragan and Levine 2018 (NeurIPS; checked) fit a person's internal dynamics model under which their actions are near-optimal; inverse rational control (Kwon, Daptardar, Schrater and Pitkow 2020, prior reading) infers an agent's internal beliefs and model assumptions from its actions.
  - *Simulation-theoretic perspective taking:* Breazeal, Gray and Berlin 2009 (*IJRR* 28; checked) run the robot's own perception, belief and action systems in the human's place, with a perspective transformation that decides what the human could see, and pass false-belief tasks. That is "her own tick in his place" with a hand-built access map.

### 6.3 What survives as new
(a) The zero-mean, access-shaped width Γ that keeps her own past need out of the nested mean while leaving exactly the access-opened directions for his conduct to fill (Prop. IS); (b) the homeostatic choice model in his slot, with latent gates, so the planning information scales with g² and explains away stake against carry; (c) the access map learned on population dyads from the other's own letters; (d) the inference being self-directed (what he carries about *her*) inside a learned relational law.

### 6.4 Expressivity
Its forward mean is linear attention over her (twin) letters whose weights come from *his* letters and *his* decay, the right description. Its covariance and the planning site are not available to any attention, SSM or memory layer. Against the join, it adds a depth-2 object about him; it cannot carry what he believes about the world beyond her, and it presumes he is built like her (stated).

### 6.5 Objections and repairs
- **CU5-S1 (serious; claimed novelties 1–2 pre-empted).** "An access garbling of the inferring agent's own letters, computed from the other's letters, inside a nested closed-form filter" and "inversion of the other's choice to recover what he carries about her" are inverse filtering (estimate the adversary's estimate of us and its sensor from its actions, Kalman case finite-dimensional) and inverse planning of internal models (Reddy et al.; inverse rational control); the self-simulation in his place is Breazeal, Gray and Berlin. *Repair:* credit; restate the novelty as §6.3 (a)–(d). The inverse-filtering line also supplies a known caveat worth importing: its estimators of the other's sensor converge slowly (the Krishnamurthy line reports sub-standard rates), which sharpens CU5's own Prop. ID warning for one partner.
- **CU5-m1 (minor; identification).** Prop. ID(a) makes the structured route informative only while his gates are open, and his gates are latent and inferred from the same letters. With one partner, most of what b^c learns will come from the habit route's population slopes (ID(c)). *Repair:* report the split of b^c's information between planning and habit routes as a read beside Prop. ID.
- **CU5-m2 (minor; framing).** "Gaze, orientation and timing as access" is the joint-attention literature's standard proxy; and the "forward map left unused" is Bayesian persuasion (credited). *Repair:* one credit to joint-attention models of what another can see (Breazeal et al. covers it).
- **CU5-m3 (minor; count).** The 15th clause counted apart (his gates latent) is honest; it could be folded as a site of rule 1 on a latent block, which the join already allows. *Repair:* fold it into B4 (identifiability), keeping 14 apart.

### 6.6 One operation?
2 rules, 2 kinds; 8 folded, 15 apart as written (14 with m3's fold).

---

## 7. CU6: the join written once with round CT's parts

### 7.1 Strongest form
CT1's join with every serious CT objection answered: a twin of her whole body (plant and innate body in one formula); Clause ♮′ closed on her body; her literal content as twin plus one first-order piece per need (membership fixed, no saturation); CT4's public beliefs as a credited definition with the gauge (diagonal O(d)) separated from the steering exclusion (cell c_tr); (PX♭) exactly inert at zero weight; CT5's (PAIR) with the loop's sign; what lasts stated per class of direction; CT6's development credited as Feynman–Kac. 2 rules, 2 kinds, 8 folded, 14 apart.

### 7.2 Prior work
Every CCT2 credit is taken up (Feynman–Kac, erasure policies, Grush, tube MPC, neutral drift, Ljung–Gunnarsson, Davydov–Jafarpour–Bullo, Esscher, Magill). The twin-plus-pieces decomposition is, in form, the first-order functional ANOVA (Hoeffding) or Möbius decomposition of the content over needs with the interaction terms dropped: credit Owen 1972 or Hoeffding 1948 beside it (prior reading). The twin's construction "model run on the counterfactual command, corrected by the actual innovation" is Pearl's abduction–action–prediction for a linear model with the noise abducted from the innovation, and a disturbance observer in control.

### 7.3 What survives as new
The ledger itself (every CT objection answered in one text); (LIT♮)'s membership argument (independently the degree-1 corner of CU4's cube); the twin closed on her body with the body as the line between twinned and actual; c_tr separating gauge from steering. All of it is the line's own composition; none of it is pre-empted outside.

### 7.4 Expressivity
As CT1, plus the twin and the per-need pieces. Its table against attention, SSMs and memories is accurate; the claim that the gain over Mamba is typing, not function class (Cirone et al.), is right and should be kept in this plain form.

### 7.5 Objections and repairs
- **CU6-S1 (serious; contradicts CU1 on the twin's form, and the per-path claim rests on a definition).** (TB) defines b^♮ = m^B − Δ with Δ propagated through her *learned* body transfer, equivalently the body model run on the chain draws plus the actual innovation ι^B. Under model error, ι^B depends on her actual command, so the twin carries (model error) × (need gap) per path (K3: 2.0 at the gap's end, 0 before, decaying after). During the episode these twin errors enter the twin letters and the slow fading features Z^{λ,♮}, where the own-continuation loop keeps them past satiation: the round-CT shared defect in model-error form. Prop. W♮ holds only because 𝔚 is defined to include "the innovations of her body" and Prop. TB(b) reads them as zero-mean "under her model". CU1 excludes this row explicitly (S-inj, P4). *Repair:* adopt CU1's generator wherever her body is a declared program, and on learned rows the anchor-on-quiescence form of CU1-S2's repair (open loop while the gap is nonzero; re-anchor only after the gap has been zero for the component's declared memory), with exogenous inputs to her body routed through CU1's exafferent parts. Then W♮(b) holds without the definition, and the twin tracks her real body at zero gap.
- **CU6-m1 (minor; credits).** Functional ANOVA or Möbius decomposition for (LIT♮); abduction–action–prediction and disturbance observers for (TB).
- **CU6-m2 (minor; join).** Prop. C′ keeps the common-prior closure as a definition, and Prop. L′ keeps the one-sided relaxation, in a round whose CU2 and CU3 remove both. *Repair:* list CU2's resolvent and CU3's ℛ as reported rows beside C′ and (INF♭), so the next join can take them without a new ledger.

### 7.6 One operation?
2 rules, 2 kinds, 8 folded, 14 apart, as stated and as I recount it.

---

## 8. Joins, special cases, and the count

### 8.1 How the six join
- **Her body (CU1, CU6):** one object, two forms; CU1's wins on declared components and is the base of the repair on learned ones (§1.2; CU1-S2, CU6-S1). CU1's split supplies CU6's "world inputs to her body" without the innovation.
- **Need provenance (CU4, CU6):** CU6's (LIT♮) = CU4's cube at Möbius degree 1, linearised; CU4 contains it and CT3's union routing (row Union) and CT1's κ.
- **Beliefs about beliefs (CU2, CU5, CU6):** all three contain CT4 (Prop. CR0; Prop. SC(a); Prop. C′). They compose: CU5's access garbling (A) is the time-varying channel C_c, R_c of CU2's type space (TS); CU5's nested carry is CU2's m_c with his filter written out; CU2's resolvent replaces CU5's depth-3 common-information closure. CU6 keeps the definition and should list both as rows.
- **What lasts (CU3, CU6):** ℛ replaces (INF♭)'s relaxation clause and composes with (PX♭) (both say: nothing moves without a weighted site). CU6's Prop. L′ is ℛ's evidence-ignoring case; its co-referential split (L′(d)) is CU3's missing bounded case.
- **Mixture posteriors:** CU1's (AT) (over source configurations, per tick) and CU3's (W) (over run lengths, per block) are the same Gaussian-sum predict–condition–collapse the join's fast layer already uses.

### 8.2 Special cases
CT4 ⊂ CU2, CU5; CT3's routing and CT1's κ ⊂ CU4's cube; CU6's (LIT♮) ⊂ CU4's cube; the join's relaxation ⊂ CU3's ℛ (to first order as written; exactly in information form, CU3-m3); CT2's twin, CT1's π^{(1)}, CT4's counterpart and CT6's shadow ⊂ CU1's generator (P2 b); CT3's kinematics = CU4 at θ = 0.

### 8.3 Count per design with the join (CU6 as host, the design's part in place)

| Design | Write rules | Kinds of state | Note |
|---|---|---|---|
| CU1 | 2 | 2 | activity configurations as index roots; replaces CU6's (TB) on declared components |
| CU2 | 2 | 2 | carried moment statistics; replaces C′ and CT4's public copies |
| CU3 | 2 | 2 | index roots widened to blocks (stated); replaces the relaxation clause |
| CU4 | 2 | 2 | carried family widened to hybrid states (stated); replaces (LIT♮) and κ pieces |
| CU5 | 2 | 2 | 8 folded; 15 apart as written, 14 if the latent-gate clause folds into B4 |
| CU6 | 2 | 2 | 8 folded, 14 apart |

---

## 9. Expressivity of the round against the standard operations

| Operation | What the round adds | What it still lacks |
|---|---|---|
| Softmax attention | keys generated by running a body on counterfactual commands (CU1); a resolvent over orders of belief (CU2); a frame-generating query–key form acting by conjugation (CU4); perceiver-weighted linear attention over her letters with a posterior (CU5) | content-addressed composition over fresh tokens at scale |
| Linear attention, DeltaNet, Titans | forgetting as evidence-resolved release of confidence on excitation only (CU3) | parallel scans |
| S4, Mamba | two runs of one recurrence on one noise, typed by reader (CU1); the gain is typing and structure, not function class | HiPPO memory at fixed cost |
| NTM, memory networks | none new in storage | learned read/write programs |
| Hopfield, attractors | Bayesian hysteresis whose barrier grows with confirmation (CU3) | pattern completion |
| Predictive coding, active inference | a need-free counterpart from the same generator rather than a flat-preference second model (CU1); nested inference about another's channel and choice (CU5) | one variational principle |
| Each field's own standard operation | echo cancellation and causal inference of agency (CU1 contains both); Golub–Morris consensus and Morris–Shin weights (CU2 contains both); change-point filtering and directional forgetting (CU3); Lüders and HQMM filtering (CU4 contains them); inverse filtering and BToM (CU5 contains both) | the feature-level source separation front end (CU1-m1) |

---

## 10. Picks, strongest operations, slots for round CV

**Most original: CU1.** Its central object, one declared generator run on coupled typed command tapes with a shared exogenous tape, splitting the sensed stream before any belief reads it, has components in the literature (MOSAIC, causal inference of agency, common random numbers, analysis by synthesis) but not as the thing her own law reads, and it alone closes the plant door exactly by construction. Second: CU4's cube.

**Boldest: CU4.** It puts a non-classical state on the construal route and replaces need sets with a cube of coupled counterfactual runs, staking order effects on the world's betting site. Its quantum half must still earn its place against classical rivals (CU4-S1); its cube already has. Second: CU2, which removes the line's oldest stipulation, the common prior.

**Strongest operations.** CU1's typed-command generator (the self-and-senses part of the tick); CU4's cube of partial twins, with CU6's (LIT♮) as its cheap corner; CU3's ℛ as the join's forgetting clause.

**Proposed slots for round CV (a deepening round; six).**

| Slot | Deepens | Content |
|---|---|---|
| **CV1** | CU6 + CU1–CU5 | **The join written once with round CU's parts.** CU1's generator as the twin on declared components, anchor-on-quiescence on learned rows (CU1-S2, CU6-S1); CU1's split as intake; CU4's cube with (LIT♮) as its degree-1 row; CU3's ℛ in place of the relaxation; CU2's resolvent in place of C′, with CU5's access as his channel; every credit of this critique; the count |
| **CV2** | CU1 | **Her body as world on learned components.** The twin on learned body rows with no per-path leak and no drift at zero gap (anchor-on-quiescence against alternatives); the split on feature-level groups where mixing is not additive (the field's target-extraction operation inside the join); the twin and the lift on S4's muscle model |
| **CV3** | CU2 + CU5 | **One type space for the pair.** CU5's access garbling as the channels of CU2's two-measure type space; the resolvent for depth ≥ 3 instead of a common-information closure; the commonality spectrum restated (agreement rate, common learning, common p-belief of named events kept apart, CU2-S1); what one partner identifies, credited to inverse filtering |
| **CV4** | CU4 | **Construal against its classical rivals.** The Kraus route against a signal-conditioned classical kernel and an OOM of dimension \|𝒥\|² at equal parameters (CU4-S1); what positivity and the frame-diagonal martingale buy; the cube's degree-2 terms against CU6's κ^{rest}; membership without shadow calls |
| **CV5** | CU3 | **What lasts with a force that is not the prior pull.** ℛ on the coupled pair (bounded disagreement, logarithmic common drift); multistable conventions as rule-2 configurations; ℛ applied to carried statistics so every memory has one clock; directional forgetting credited (CU3-S1) |
| **CV6** | CU5 | **His choosing in her terms.** The planning route's identification with one partner (planning against habit information), latent gates folded as a block, what the forward map would be at `seek.forecast`'s and `disclose.valued`'s cells, stated neutrally |

If one slot must wait, CV6 can. CV1 should not, because both of this round's contradictions (the twin's form; routing by cube or by pieces) are settled only in the host.

---

## 11. Sources

**Checked this session (record, abstract or summary, by web search):**
- Krishnamurthy, V., Aprem, A. and Rangaswamy, M. (2019). How to calibrate your adversary's capabilities? Inverse filtering for counter-autonomous systems. arXiv 1905.07230.
- Mattila, R., Rojas, C. R., Krishnamurthy, V. and Wahlberg, B. (2020). Inverse filtering for hidden Markov models with applications to counter-adversarial autonomous systems. arXiv 2001.11809.
- Krishnamurthy, V., Pattanayak, K., Gogineni, S., Kang, B. and Rangaswamy, M. (2020). Adversarial radar inference: inverse tracking, identifying cognition and designing smart interference. arXiv 2008.01559.
- Reddy, S., Dragan, A. D. and Levine, S. (2018). Where do you think you're going? Inferring beliefs about dynamics from behavior. NeurIPS; arXiv 1805.08010.
- Breazeal, C., Gray, J. and Berlin, M. (2009). An embodied cognition approach to mindreading skills for socially intelligent robots. *IJRR* 28(5):656–680.
- Legaspi, R. and Toyoizumi, T. (2019). A Bayesian psychophysics model of sense of agency. *Nat. Commun.* 10, doi 10.1038/s41467-019-12170-0.
- Gershman, S. J., Radulescu, A., Norman, K. A. and Niv, Y. (2014). Statistical computations underlying the dynamics of memory updating. *PLoS Comput. Biol.* 10:e1003939.
- Cripps, M. W., Ely, J. C., Mailath, G. J. and Samuelson, L. (2008). Common learning. *Econometrica* 76(4):909–933.
- Banerjee, S., Kaniel, R. and Kremer, I. (2009). Price drift as an outcome of differences in higher-order beliefs. *Rev. Financ. Stud.* 22(9):3707–3734.
- Zhao, M.-J. and Jaeger, H. (2007). Norm observable operator models. Technical report, Jacobs University.
- Liu, J. S., Wong, W. H. and Kong, A. (1994). Covariance structure of the Gibbs sampler. *Biometrika* 81:27–40 (record only; its link to maximal correlation is not cited here).

**Prior reading, not re-checked:** Körding, Beierholm, Ma, Quartz, Tenenbaum and Shams 2007 (*PLoS ONE* 2:e943); Glasserman and Yao 1992 (common random numbers); Liberman and Mattingly 1985; Demiris and Khadhouri 2006; Oztop, Kawato and Arbib 2006; Žmolíková et al. 2019 (SpeakerBeam); Ballester, Calvó-Armengol and Zenou 2006; Kulhavý and Kárný 1984; Kulhavý and Zarrop 1993; Goodwin, Teoh and Elliott 1986; Fortescue, Kershenbaum and Ydstie 1981; Anderson and Schooler 1991; Körding, Tenenbaum and Shadmehr 2007; Jaeger 2000; Bengio and Frasconi 1995; Helfrich, Willmott and Ye 2018; Kwon, Daptardar, Schrater and Pitkow 2020; Hoeffding 1948; Owen 1972; Blom and Bar-Shalom 1988.

**Repository:** round CU's 00-brief.md, CU1–CU6; round CT's critiques; report.md; IS-v2 rounds A–E (C14 O5; B2, D2, E5); critic-CCR2.md (OOMs); critic-CB3.md (HQMMs).

No dataset or code was downloaded. No experiment was run.
