# Critic CCI2 on round CI: originality against prior work, and expressivity

Critic CCI2, round CI (widening), 2026-12-14. My angle (00-brief.md, Critique table): originality against prior work, read in the original. I ask what is genuinely new, and how expressive each operation is against attention, SSMs, delta-rule memories, Hopfield networks, predictive coding, active inference and each field's own standard operations. The round's main thread is unity: one operation, defined once.

**Read first, as the brief binds.** Round CI's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); the summary and Report 84 in report.md; CI1–CI6 in full; critic-CCH2.md for the prior work already found.

**Method.** I checked the citations the designers lean on. For every claimed novelty I searched for pre-emption, including 2024–2026 work, with web search for records, abstracts and, where reachable, text. "Record" means I saw a bibliographic record, an abstract or a search summary only; "prior reading" means I did not re-check it this round. Nothing was downloaded, no code was run, and only this file was written in the repository. /tmp/claude-0/cci2/ holds nothing.

**Grades.**
- *Fatal:* no repair keeps the core.
- *Serious:* a claimed novelty or a load-bearing statement is pre-empted or misread, so the claim must be narrowed, cited or re-stated.
- *Minor:* a missing citation or a framing to correct, with no effect on the core.

---

## 1. Summary

| | CI1 dual-affine step | CI2 handled tick | CI3 one generation map | CI4 renewal-test array | CI5 adjoint allostatic need | CI6 one-box tick |
|---|---|---|---|---|---|---|
| Fatal | none | none | none | none | none | none |
| Serious / minor | 3 / 3 | 3 / 4 | 3 / 3 | 3 / 4 | 4 / 3 | 2 / 3 |
| Closest prior found this round | Kulhavý's geometric recursive estimation (KL projection of the posterior, linear and exponential forgetting) and Kárný's fully probabilistic design (the act as KL to an ideal law), which already put estimation, forgetting and decision in one KL currency; conjugate-computation VI (Khan and Lin 2017); online variational filtering and parameter learning (Campbell et al. 2021); active-inference belief updates as natural gradient (Da Costa et al. 2021); Gibbs optimal design (Overstall et al.) | Pyro/ChiRho handlers; the causal hierarchy theorem and cross-world non-identifiability; agentmodels-style planning by nested query with an expected-utility factor; memo (Chandra et al., OOPSLA 2025) for recursive reasoning about minds; delayed sampling and ProbZelus for conjugate streaming; RxInfer for streaming active inference | Fixed Share (Herbster and Warmuth 1998: Bayes with uniform mutation) and learned switching rates; Rivoire and Leibler 2011 (population strategies as Bayesian filters); Frank's Price-equation line (Bayes, selection, and Kalman gain); Suchow, Bourgin and Griffiths 2017 (populations of memories in one mind); Levine 2018 (structured VI with dynamics fixed, the fix for control-as-inference optimism) | Restarted BOCPD with non-asymptotic false-alarm and delay bounds (Alami, Maillard and Féraud, ICML 2020); e-detectors; MDL change statistics with code-length thresholds and Type I bounds (Yamanishi and co-authors); Shiryaev's Bayes cost trade-off; online task mixtures with CRP expansion | Zone MPC (Grosman et al. 2010: zero cost inside a target zone, predicted over a horizon); allostatic active inference (Tschantz et al. 2022; Sennesh et al. 2022); rollout over a base policy (Bertsekas); controllability and helplessness (Huys and Dayan 2009) | Local module identification in dynamic networks (Van den Hof et al. 2013; Hendrickx, Gevers and Bazanella 2019); effect handlers (CI2's field); NegBin durations in semi-Markov models; Gibbs optimal design |
| What survives as new | the host-wide instantiation as one proximal step; "factor only by m-projection", which makes CH2's deflation and Boyen–Koller one rule; the nats ledger with its capacity bound per floor; (BK′) with exact evidence and projection terms | the classification of "off" forms by which operation their handler touches (Thm 1(c)); K4's three readings as typing disciplines on one handler stack; the decision-time rule as tail-resumption; one error budget for every approximate handler | (ET), a stationary retention threshold for jointly evidenced configurations; Kingman condensation as the condition for a newborn cause to become a held memory; branching and merging by certified information; the message rule by certified mutual information | the identity index (existing causes as alternatives, so a content change is a birth with the old kept); a commit rule as a stopping time inside an agent's filter; F as the ledger's code length; λ_d as the hazard read as a prior (Prop. 4) | the need as the adjoint of the same kernel that builds the state, over a state that includes causes, persons and scales; caution, the curiosity metric and self-efficacy as moments and derivatives of one function | the join itself, with all 33 round-CH objections answered; valued = expected post-map credit; the window-sum ledger as the write's precision; the typing sentence for estimating functions; one norm certificate for all clocks |

**Round-wide findings.**

1. **Each unity claim is an instance of a known unifying formalism, and that is the round's main result for the operator.**
   - CI1's one step is the information-geometric school of recursive estimation and decision: Kulhavý (Automatica 1990; *Recursive Nonlinear Estimation: A Geometric Approach*, Springer 1996) projects the posterior in KL with a Riemannian structure, Kulhavý and Zarrop (1993) give the linear/exponential forgetting duality CI1 uses, and Kárný's fully probabilistic design (Automatica 32(12), 1996; Kárný and Guy 2006) chooses the act by minimising KL to an ideal closed-loop law, with an explicit Gibbs minimiser. Together these already put estimation, forgetting and decision in one KL currency.
   - CI2's handled tick is Pyro/ChiRho's effect-handler practice made into a definition.
   - CI3's generation map is Del Moral's Feynman–Kac system and Fixed Share.

   None of the three formalisms has been used to define one agent's whole affective state operation with its act, its "off" forms, K4 and replay. So the unity can be had in three standard languages. They should be judged by which theorems each buys:
   - CI1: KL accounting, giving capacity and joint forgetting;
   - CI2: equational guarantees, giving null properties, noninterference and no-hindsight;
   - CI3: phase structure, giving retention thresholds and condensation.
2. **"Credit equals value by construction" is a definitional identity, and it appears three times** (CI1 Prop. 3, CI3 Prop. 3(c), CI6 Prop. U2).
   - Defining the design utility as the expected utility of the posterior actually computed is classical Bayesian decision-theoretic design (Lindley 1956; Chaloner and Verdinelli 1995).
   - For tempered (Gibbs) posteriors it is Gibbs optimal design (Overstall, Holloway-Brown and McGree, Statistical Science, in press 2025, arXiv 2310.17440; record). A Gibbs expected information gain also appears in arXiv 2511.07671 (record).
   - What is new is only that the map passed through is the agent's own ledger (windows, deflation, world check, masks). The three designs agree, which is a join, not a distinction.
3. **Four designs independently turn the floor into a learned hazard plus a margin.** The four are CI1 (ε_c as a Beta cluster above ε⁰), CI3 (modifier loci with a drift-barrier minimum), CI4 (Gamma–Poisson hazards, a margin ε_min, a priced budget F) and CI6 (learned drift Q^L, a read-time margin λ⁰). This settles CCH3's §8.2 three-way split as a consensus. Its precedents:
   - hazard learning in BOCPD (Turner, Saatçi and Rasmussen 2009);
   - switching-rate learning in prediction with expert advice (Fixed Share with a learned rate);
   - human change-point learning (Wilson, Nassar and Gold 2013).
4. **The components (CI4, CI5) sit close to classical fields; their novelty is placement.** CI4 is BOCPD with an identity index and a commit; restarted BOCPD already has matching non-asymptotic false-alarm and delay bounds. CI5 is zone MPC and rollout over the habit, carried through a rich learned latent.
5. **Expressivity did not move this round.** All six are Bayesian filters of one switching, input-driven model with learned parameters, as the line has been since CB. They differ in the vocabulary that makes the host one, plus four new capacities:
   - CI4: births with a stopping rule;
   - CI3: per-lineage parameter populations;
   - CI2: a space of questions (handlers);
   - CI5: a learned objective field.

   None adds verbatim recall or attention-scale content addressing (§8).

### 1.1 Citations the designers gave, checked

| Citation | Who relied on it | What I found |
|---|---|---|
| Khan and Rue, JMLR 24(281), 2023 | CI1, CI6 | Correct: the BLR covers Kalman, Newton, RMSprop and dropout as instances with conjugate one-step exactness. CI6's "(W) is the Gaussian Gauss–Newton case" is fair |
| Jones, Chang and Murphy, BONG, NeurIPS 2024 (arXiv 2405.19681) | CI1 | Correct: one natural-gradient step from the prior predictive, exact for conjugate models, recovering the EKF and R-VGA in a linearised variant |
| Ollivier 2018 (EJS 12(2)); 2019 (arXiv 1901.00696) | CI1, CI6 | Correct, including CI1's caveat that the trajectory-space equivalence needs process noise proportional to the posterior covariance |
| Kulhavý and Zarrop 1993 | CI1 | Correctly used for the forgetting duality. CI1 does not cite Kulhavý's 1990/1996 geometric recursive estimation, which is the nearer prior for the operation itself (CI1 S1) |
| Polyanskiy and Wu 2017, tensorisation of η_KL | CI1 | The input-free KL contraction coefficient does tensorise to the maximum over factors. CI1 cites it correctly, and the use (product kernel only) is stated |
| Clark, Ocone and Coumarbatch 1999 | CI1 | Record consistent: relative entropy of a wrongly started filter is a supermartingale. CI1's (E) is the discrete chain rule, elementary |
| Staton ESOP 2017; Dash, Kaddar, Paquet and Staton POPL 2023; Ścibior, Kammar and Ghahramani ICFP 2018 | CI2 | Titles, venues and the laws used ((Comm) with scores; (Disc) for normalised subterms) are as stated |
| Wang, Stein, Bingham, Feser, Kammar, Lee and Yallop 2025, typed abstractions for causal probabilistic programming | CI2 | The paper exists (Cambridge PDF located). CI2's summary (a graded causal monad, multi-world handlers sharing exogenous noise, identifiability left outside) matches its framing |
| Baudart et al., PLDI 2020 (ProbZelus) | CI2 | Correct |
| Shalizi, EJS 3 (2009), App. A | CI3 | Consistent with CCH2's reading and with CI3's quotations |
| Page and Nowak, JTB 219:93–98 (2002); Czégel et al., BioEssays 44(4) (2022); Harper arXiv 0911.1763 | CI3 | Correct as records |
| Dereich and Mörters, Acta Appl. Math. 127 (2013) | CI3 | Correct; the condensation criterion is as quoted |
| Adams and MacKay 2007; Shin, Ramdas and Rinaldo, NEJSDS 2024; Fuh, AoS 31(3), 2003; Lai, IEEE TIT 44(7), 1998; Romano et al., JMLR 24, 2023 | CI4 | Correct as records. Prop. 3 rests on Lai via secondary statements, which CI4 says |
| Stephan et al., Front. Hum. Neurosci. 10:550 (2016); Petzschner et al., Trends Neurosci. 44(1) (2021); Sennesh et al., Biol. Psychol. 167 (2022); Tschantz et al., Biol. Psychol. 169:108266 (2022) | CI5 | Correct as records. CI5's reading of Stephan (self-efficacy given in words only, no set-point learning rule) is fair. Tschantz et al. already simulate allostatic (anticipatory) control under active inference, which narrows CI5's "regulate ahead" (CI5 S1) |
| Miles 2023; Stensrud et al. 2022; Oberst and Sontag 2019; Wegner et al. 2024; Dufour and Wang 2025 | CI2, CI6 | As CCH2 found. CI6 now cites them all and narrows accordingly |

---

## 2. CI1: the dual-affine step

### 2.1 Strongest form
- Her whole state is one point of a product of exponential families.
- One tick is one proximal step, solved by one Bayesian-learning-rule step at unit rate from the predicted point. Predict is affine in μ, followed by an m-projection. Condition is affine in λ, and it serves Bayes on fast clusters, learning on slow ones, replay on a stored stretch, and the Gibbs act on the act cluster.
- Every approximation is an m-projection, so CH2's cross-block deflation and Boyen–Koller's product of marginals become one rule (Prop. 2(b)).
- Credit, value and forgetting are all in nats:
  - value = expected credit as an identity;
  - a capacity bound of inflow over floor per cluster;
  - a joint forgetting statement that takes the slowest cluster's KL contraction, plus exact evidence and projection terms.
- The §5 table reduces every CCH3 row except instrumented (GMM) losses and structural moves.

This is the most complete "one operation" of the round.

### 2.2 Prior work
- **The operation's frame.** Recursive Bayesian estimation as KL projection on a Riemannian family is Kulhavý (Automatica 1990; Springer 1996; record). Linear and exponential forgetting as dual mixtures to a reference are Kulhavý and Zarrop (1993; cited). The act as the KL-minimiser to an ideal law with an explicit Gibbs solution is Kárný's fully probabilistic design (Automatica 32(12):1719–1722, 1996; Kárný and Guy 2006 for state-space models, where it reduces to Kalman filtering plus a quadratic design; record).

  So "one currency (KL) for estimation, forgetting and the act" is the Prague school's programme. The act there is a KL to an ideal closed-loop law, not to a habit plus a need cost. Kárný's *Optimized Bayesian Dynamic Advising* (Springer 2006, prior reading) runs both in one system.
- **Filtering and learning as one natural-gradient step.** Beyond Ollivier and BONG (cited):
  - conjugate-computation VI (Khan and Lin, AISTATS 2017; prior reading) splits conjugate and non-conjugate parts with natural steps, which is exactly (C)'s "conjugate where seen, linearised elsewhere";
  - natural-gradient VI with mixtures of exponential families (Lin, Khan and Schmidt, ICML 2019; prior reading) is the CG-mixture case;
  - online variational filtering and parameter learning (Campbell, Shi, Rainforth and Doucet, NeurIPS 2021; record) learns state and parameters in one online objective;
  - Da Costa, Parr, Sengupta and Friston (Entropy 23:454, 2021; record) show active inference's state-estimation dynamics approximate natural gradient descent on free energy.
- **Value = expected credit:** finding 2 (Lindley; Chaloner–Verdinelli; Gibbs optimal design for tempered posteriors).
- **Tempering from the sandwich.** Holmes and Walker (Biometrika 2017) and Lyddon, Holmes and Walker (Biometrika 2019) give closed-form η by information matching. CI1's η = min{1, 1/λ_max(Ĥ^{−1/2}V̂Ĥ^{−1/2})} is in that family.
- **Credit as KL of the step** is Bayesian surprise (Itti and Baldi; cited). The (E) identity is the chain rule of KL.

### 2.3 What survives
1. **The host-wide instantiation** (§5): every write of a specific affective host as one proximal step with typed losses, kernels and masks. No prior work does this for an agent with an act, "off" forms and a reader of the other.
2. **"Factor only by m-projection"** applied to parameter blocks. This yields CH2's deflation as a Schur complement, so the deflation and Boyen–Koller are one rule. I found no prior statement tying a certainty deflation to the m-projection.
3. **The nats ledger:** the three-point identity with an alignment term, and a capacity of inflow over floor per cluster. Elementary, but it is the first statement in the line that gives "how fast learned content stops counting" a unit and a meaning.
4. **(BK′)** with an exact evidence term and an exact Pythagorean projection term.

### 2.4 Expressivity
- **Against attention.** A softmax over configurations followed by per-configuration Kalman gains is attention with a carried prior and a certainty-weighted value write. Wang, Shi and Fox (arXiv 2501.12352, 2025, "test-time regression"; prior reading) recast attention, SSMs and delta rules as online regression. In that frame CI1's step is the **natural-gradient, Bayesian, tempered** member of the family. Linear attention is unweighted least squares, DeltaNet is SGD, and MesaNet is exact RLS. CI1 is RLS with per-cluster certainty, a learned temperature and forgetting toward a reference. That is a precise and correct placement (CI1 §8 says most of this).
- **Lost:** verbatim recall, parallel training, depth.
- **Against active inference:** m-projection instead of mean field, which avoids its over-confidence. Otherwise it is the same VMP-type natural step.

### 2.5 One operation?
**Yes, in the operator's sense**, the clearest of the round. There is one map with two inputs that vary by place (kernel, loss), as attention has projections. Two named exceptions remain: moment-condition losses (the same step, another loss) and structural moves.

### 2.6 Objections and repairs
- **S1 (serious): the one-currency frame (KL for estimation, forgetting and the act) is Kulhavý's geometric recursive estimation plus Kárný's fully probabilistic design.** CI1's §1 says "what the field does not have" without them.
  - *Repair:* cite Kulhavý 1990/1996 and Kárný 1996 / Kárný and Guy 2006. Narrow "new" to items 1–4 of §2.3. State the difference from FPD: the act's KL is to the habit, the need cost is satiable, and the act cluster shares a ledger with learning.
- **S2 (serious): filtering and learning as one natural-gradient step is published beyond BONG/Ollivier** (CVI; Lin–Khan–Schmidt for mixtures; Campbell et al. 2021; Da Costa et al. 2021 for active inference).
  - *Repair:* cite these. Keep Prop. 1 as a recovery result, not a novelty. Say that what the line gains is the typed loss per cluster (run-predictive tangents with gain derivative), not the step.
- **S3 (serious): value = expected credit is decision-theoretic design with the posterior actually used, and for tempered posteriors it is Gibbs optimal design.**
  - *Repair:* cite Lindley 1956, Chaloner and Verdinelli 1995 and Overstall et al. (Stat. Sci., in press). Narrow to "carried through the agent's masks, windows and projections". Note that CI3 Prop. 3(c) and CI6 Prop. U2 state the same identity (§9).
- **m1:** cite Holmes and Walker 2017 and Lyddon, Holmes and Walker 2019 beside the η rule.
- **m2:** Prop. 4(c)'s capacity is a geometric series and Prop. 5's (E) is the chain rule. Say "elementary" so the reader does not take them as the field's contribution.
- **m3:** the m-projection/mean-field contrast for factorisation is Minka's (2005, "Divergence measures and message passing"; prior reading). Cite it beside Prop. 2(b).

---

## 3. CI2: the handled tick

### 3.1 Strongest form
- Her state is one probabilistic program `tick`, over sample, observe and cmd plus a normaliser, folded into the measure monad each tick. That fold is Bayes's filter with learning, with θ a latent.
- Every module of the line is a handler of the same term, built from three redirections (rename, fix, re-source):
  - the act is a nested query under do;
  - "off" forms are cmd-fixes or sample-fixes;
  - K4 is a mask;
  - replay is replay∘trace;
  - persons are a port swap, scales a clock.
- Equational laws give the guarantees once:
  - Thm 1: cmd-only fixes pass the sharp null;
  - Thm 2: the twin handler is unsound for the distribution theory, hence representation-dependent;
  - Thm 3: K4 as noninterference;
  - Thm 4: the decision-time rule as tail-resumption;
  - Prop. 5: perception and act share one log-normaliser;
  - Prop. 7: one error budget for every approximation.

### 3.2 Prior work
- **Handlers for do, condition, mask, scale, replay, block** are Pyro's poutine (Bingham et al. 2019), Edward2 (Moore and Gorinova 2018) and ChiRho, as CI2 says. The twin-world handler is ChiRho's.
- **Thm 2's content** (counterfactual answers depend on the noise representation, not on the interventional law) is cross-world non-identifiability. In general form it is the causal hierarchy theorem (Bareinboim, Correa, Ibeling and Icard 2022, prior reading): layer 3 is generically not determined by layers 1–2. Oberst and Sontag (2019) construct the explicit pairs. CI2's H2 is such a pair.
- **Thm 1** is Miles 2023 and Stensrud et al. 2022, as CI2 itself says.
- **The act as a nested query** whose score is the exponentiated **expected** utility, with a prior over actions, is the standard planning-as-inference agent in probabilistic programs (Evans, Stuhlmüller, Salvatier and Filan, *Modeling Agents with Probabilistic Programs*, agentmodels.org, 2017; prior reading): `factor(alpha * expectedUtility)` inside `Infer`, with the same distinction from sampled utility.
- **Reasoning about another mind by recursive nested queries** now has its own language: memo (Chandra, Chen, Tenenbaum and Ragan-Kelley, PACMPL OOPSLA 2025; record).
- **Learning as observe on θ in a stream** with conjugate updates is delayed sampling (Murray et al., AISTATS 2018; prior reading) and ProbZelus's semi-symbolic inference (Atkinson et al., OOPSLA 2022; prior reading).
- **Streaming inference for active-inference agents:** RxInfer (Bagaev, Podusenko and de Vries, JOSS 2023; record) and de Vries's reactive-message-passing agents (arXiv 2307.14145; record).
- **K4 as noninterference:** SlicStan and Gorinova et al.'s conditional independence by typing (cited).
- **Tail-resumption** is Leijen's term. Its content here, "the record is σ(D_t)-measurable", is adaptedness. The ML precedent for "log at decision time and never recompute" is logging propensities for counterfactual learning (Bottou et al. 2013).

### 3.3 What survives
1. **Thm 1(c)'s classification**: an "off" form keeps the sharp null by construction iff it fixes cmd sites only. That turns five estimands into two classes without computation. I found no prior statement of this classification by operation type.
2. **K4's three readings as three typing disciplines on one handler stack**, with one shadow handler, and the word clause as observe ↦ do.
3. **The decision-time rule as a syntactic form** that excludes hindsight credit, so that any new clause of the same form inherits it.
4. **Prop. 7, one budget for every approximate handler**, which turns the per-head-versus-joint-beam dispute into a priced choice.
5. **Using handler semantics as the definition of one agent's state operation.** The tools exist; this use does not, in what I found.

### 3.4 Expressivity
CI2 adds no state dynamics: its function class is the host's (it says so). It adds a second axis, the space of questions the same state can answer without new state. Attention has a few such variants (masks, cross-attention); SSMs and Hopfield networks have none. Active inference has one model but no typed interventions.

### 3.5 One operation?
**One term and one fold, as a definition: yes.** As an operation that computes, it is the line's kernels plus several numerical handlers (beam, Gaussian closure, fixed gain), which CI2 itself counts as plural (§9). It is the right **definition layer**, not a new dynamics.

### 3.6 Objections and repairs
- **S1 (serious): Thm 2 is cross-world non-identifiability (the causal hierarchy theorem; Oberst–Sontag) in handler terms.**
  - *Repair:* cite Bareinboim et al. 2022 and Pearl 2009 ch. 7 beside Oberst–Sontag. Narrow the new part to the formulation: "unsound for the distribution theory" is exactly the property a handler must not have if it is to be a function of meaning.
- **S2 (serious): the act as a nested query scored by exponentiated expected utility over a habit prior is the standard probabilistic-programming agent; reading the other by nested query has memo.**
  - *Repair:* cite agentmodels (Evans et al. 2017), Stuhlmüller and Goodman (cited) and memo (2025). Narrow to: the inner program is her own term under a port swap, with per-block deviations pooled by her own evidence.
- **S3 (serious): unity here is unity of specification. Pyro/ChiRho, ProbZelus and RxInfer already offer "one program, many handlers, streaming".** The design's numerical handlers stay several algorithms (its own §9), so on the operator's test it risks re-description.
  - *Repair:* fix one numerical living handler as canonical, CI1's step being the natural candidate (§9). Prove that it respects the laws Thms 1, 3 and 4 use, in Ścibior et al.'s sense of correct inference transformers. Then the term plus one handler is the operation.
- **m1:** cite Bottou et al. 2013 beside Thm 4 and say the content is adaptedness.
- **m2:** cite delayed sampling (Murray et al. 2018) and Atkinson et al. 2022 beside §3.2.
- **m3:** cite RxInfer and de Vries 2023 as the nearest streaming active-inference systems.
- **m4:** births as DPmem (Roy et al. 2008) are a CRP *sample*. That is not the line's guarded structural move, so "structure growth is inside sample" changes the algorithm. Say so, or adopt CI4's commit as the structural handler.

---

## 4. CI3: one generation map

### 4.1 Strongest form
- Her state is one population of typed lineages, changed only by transmission, recombination and selection, with the ledger as selection intensity:
  - Bayes is selection, and Price–Robertson on a Gaussian trait is Kalman;
  - floors are mutation, learned as modifier traits with a drift-barrier minimum;
  - births are infinite-allele mutation, and merges are neutrality;
  - the message choice is recombination, decided by certified mutual information;
  - the act is selection at a locus in linkage equilibrium with evidence, by invasion fitness.
- Forgetting gets phase structure:
  - (ET), a joint retention threshold κ > Σ_h ε_h across heads;
  - Kingman condensation, the condition for a born cause to become a held memory;
  - Lande's balance, which equals the Kalman steady state, with curiosity as the value of maintained variance.
- It is honest about renaming (§12).

### 4.2 Prior work
- **Filtering as mutation–selection, with mutation as switching:**
  - Fixed Share (Herbster and Warmuth, MLJ 1998; record) is exactly Bayes over experts followed by uniform mutation at a rate α. That is CI3's floored cause locus. Learning α online is in the expert-advice literature (Vovk 1999; Koolen and de Rooij's switching codes; prior reading).
  - Rivoire and Leibler (J. Stat. Phys. 2011, arXiv 1010.5092; record) show that a population's optimal switching strategy in a varying environment amounts to a Bayesian computation and that mutual information bounds the value of information. With Kussell–Leibler and Donaldson-Matasci (both cited), this covers Prop. 5(a) and Prop. 6(c).
  - Xue and Leibler (PNAS 2016; prior reading) treat evolutionary learning of the switching strategy itself.
- **Bayes, selection and the Price equation as one law.** Frank's line, and a commentary on it that reads Fisher's theorem as a rise in Kalman gain (record via search), place Kalman filtering beside the replicator and Price equations. Frank's line: Frank 2012, *Natural selection V*; Entropy 2018; and arXiv 2507.18549 (2025), "a universal force–metric–bias law of algorithmic learning and natural selection" (record). So Prop. 1 (Price = Kalman) and Prop. 6(a) (Lande = Kalman steady state) are in that orbit. CI3 already says the latter is "unlikely to be unknown".
- **Populations of memories in one mind as Bayesian evolutionary dynamics** is Suchow, Bourgin and Griffiths (TiCS 21(7), 2017; record). Campbell (arXiv 1606.07937, 2016) is the broader "universal Darwinism as Bayesian inference".
- **The act at an unlinked locus.** Control-as-inference's optimism and its standard fix, a structured variational posterior whose dynamics are held at the true dynamics, are Levine (arXiv 1805.00909, 2018; record). Holding the act in linkage equilibrium with world loci is that fix in population language.

### 4.3 What survives
1. **(ET)**: a stationary, online retention threshold for configurations evidenced only jointly, linear in summed leave rates. I found no filter-side statement. It answers the line's "joint bound across heads" in a new form (a phase boundary, not a rate).
2. **Kingman condensation as the criterion for a newborn cause to become a sharply held memory.** I found no use of house-of-cards condensation for memory or latent-cause formation.
3. **Branching and merging by certified information** (Prop. 9) and **the recombination rule** (Prop. 10), as decision rules priced by the ledger.
4. **Per-lineage parameter populations** justified by Shalizi's diversity term under misspecification.

### 4.4 Expressivity
- **Gained over the host:** multimodal parameter posteriors (per lineage), condensation and error-threshold phases, and frequency-dependent dynamics (cycles, chaos) in coupled demes.
- **Against modern Hopfield:** retrieval is one selection step and storage limits are condensation-type thresholds, a correct parallel (Ramsauer et al.).
- **Against attention:** C6 is right that softmax attention is one selection step on a uniform population, with the output the post-selection mean of the value trait.
- **Lost:** nothing over the host; cost ×K where lineages keep their own parameters.

### 4.5 One operation?
**One map, yes, at the level of CI1's step** (§9: 𝒮 is CI1's condition step, 𝒯 its predict, 𝒦 its m-projection interpolated). Two causal parts come from outside: the act's fitness (need cost under do) and the instrument's restriction of which factors select which loci. CI3 states both.

### 4.6 Objections and repairs
- **S1 (serious): filtering as selection with switching as mutation, and the mutation rate learned to track the environment, is Fixed Share and Rivoire–Leibler** (with Kussell–Leibler, cited). Prop. 5(a) is pre-empted, and the drift barrier a₀/(a₀ + b₀ + n_eff) is the Beta posterior's mean.
  - *Repair:* cite Herbster and Warmuth 1998, Rivoire and Leibler 2011 and Xue and Leibler 2016. Keep Prop. 5's three-way split (belief, margin, switch) as the line's, not the field's.
- **S2 (serious): Price = Kalman, and Bayes-as-selection inside one mind, are stated in Frank's line and in Suchow, Bourgin and Griffiths 2017.**
  - *Repair:* cite both and Campbell 2016. Narrow §7's item 5 to the Gaussian-versus-house-of-cards reading of the host's two kinds of change.
- **S3 (serious): "I found no prior statement of interventions as unlinked-locus selection" overstates the case.** The content is Levine's 2018 fix for control-as-inference optimism, and the act's tilt is KL control.
  - *Repair:* cite Levine 2018 §(structured VI) and Todorov 2009. Keep "linkage" as vocabulary that makes R1′ a rule about which loci share disequilibrium, which is useful.
- **m1:** recombination with ρ between 0 and 1 is a partially factored message. Cite the factored frontier (Murphy and Weiss 2001) beside Boyen–Koller.
- **m2:** Del Moral is named as the closest prior, rightly. Particle learning is cited. Add Liu–West's known degeneracy discussion beside F5.
- **m3:** "Ewens = CRP" and "the replicator is a Shahshahani gradient" are textbook; label them so.

---

## 5. CI4: the renewal-test array

### 5.1 Strongest form
- One array per head over (cause, start time), with ∗ = "not yet born", multiplied each tick by the cell's predictive over hers.
- Read with hazard weights, it is Bayes: assignment, content forgetting through the run-length posterior, and the predictive.
- Read without them, it is a set of e-processes. A ∗ cell whose e-value passes A = F/ρ commits a birth, and a content change is a birth with the old cause kept and dormant. The merge read is the same with null and alternative swapped.
- The floor splits into a learned hazard ρ and a priced cost F (the parameters' code length from the ledger's n).
- Guarantees:
  - Prop. 2: false writes at most Σρ/F, online;
  - Prop. 3: delay of order log(F/ρ)/I, with Lai's lower bound.
- Two re-readings of the host:
  - λ_d is the hazard used as a prior instead of a posterior (Prop. 4);
  - excess surprise is the log-odds increment, and the forgetting rate is its logistic.

### 5.2 Prior work
- **Guarantees for BOCPD-type detectors.** Alami, Maillard and Féraud, "Restarted Bayesian Online Change-point Detector achieves Optimal Detection Delay" (ICML 2020, PMLR 119:211–221; record). They analyse a pruned BOCPD variant with non-asymptotic false-alarm and delay bounds matching the lower bound. Alami, Mahfoud and Moulines (arXiv 2304.00232, 2023; record) extend it. Together with e-detectors (cited), this pre-empts "online guarantees for a run-length filter" as a kind of result.
- **Thresholds from code length.** MDL change statistics set alarm thresholds from code-length differences, with upper bounds on Type I error:
  - Yamanishi and Miyaguchi 2016; Yamanishi and Fukushima, IEEE TIT 2018 (prior reading);
  - Fukushima and Yamanishi on hierarchical changes (arXiv 2011.09465);
  - D-MDL (Scientific Reports 2021; records).

  The cost-rate threshold log(F/ρ) is the asymptotic form of Shiryaev's Bayes problem with delay cost against a false-alarm cost (cited only as the recursion).
- **Identity index and expansion.**
  - Run length × model index is Knoblauch and Damoulas (cited) and Fearnhead–Liu.
  - Online mixtures that reuse old models and expand by a CRP: Nagabandi et al. (MOLe, ICLR 2019) and Jerfel et al. (NeurIPS 2019) (prior reading).
  - The latent-cause account is Gershman et al. (cited).
- **(Ω)** is Nassar et al.'s change-point probability as a function of surprise (cited). It is not new as "one statistic".
- **Prop. 1** is textbook: Shiryaev's statistic is the posterior odds of a two-state absorbing Wonham/HMM filter. The host's non-absorbing chain matches to first order, as CI4 states.

### 5.3 What survives
1. **The commit as a stopping rule on a ∗ cell inside an agent's filter**, so a structural write is a decision with a stated error rate. Committing (rather than sampling a CRP birth) is new against latent-cause models, and BOCPD restart work does not keep identities.
2. **F as the ledger's certified code length**: an established cause is hard to supersede by noise, in nats.
3. **Prop. 4**: every constant discount in the host is the hazard used as a prior. A clean diagnosis of λ_d, parallel to CH3's Lemma 0.
4. **The structural and temporal half of the host as one recursion**, composable with CI1's write.

### 5.4 Expressivity
- **Gained:** growth of slots with an error rate; old content kept and re-engaged; a posterior over how much past belongs to the present.
- **Against DNC allocation:** learned gates versus a test. Against Mamba's Δ: a gate versus a posterior with a null.
- **Lost or absent:** gradual drift (a staircase of births) and joint explaining away across heads.
- **Against active inference:** Bayesian model expansion (Smith et al. 2020; prior reading) compares free energies in hindsight with no error rate, so CI4's contrast is fair.

### 5.5 One operation?
**For the structural and temporal half of the host only.** It is a component that wraps any write rule, not the whole operation. It fills the gap that CI1 (F1), CI2 (m4) and CI6 (exception 3) all leave: structural moves.

### 5.6 Objections and repairs
- **S1 (serious): online non-asymptotic false-alarm and delay bounds for BOCPD exist (R-BOCPD).**
  - *Repair:* cite Alami et al. 2020 and 2023. Narrow Props. 2–3 to the identity-indexed array with a commit under the agent's own predictive. Adopt R-BOCPD's analysis route for Prop. 3, which CI4 states without proof for the host.
- **S2 (serious): code-length thresholds with Type I bounds are MDL change detection, and the cost-rate threshold is Shiryaev's Bayes problem.**
  - *Repair:* cite Yamanishi and co-authors and Shiryaev's optimal-stopping threshold. Keep F's tie to the ledger's n as the new part.
- **S3 (serious): what Prop. 2 bounds is not "false" writes.** The null 𝒫 is her whole predictive, which already contains the ∗ alternative at hazard mass. Under 𝒫, births do occur, so Prop. 2 bounds all commits under her model, not false ones. The e-detector literature bounds alarms under a pre-change class that excludes the change (Shin, Ramdas and Rinaldo).
  - *Repair:* define the null as her predictive with the ∗ mass removed (the no-new-cause predictive p̃ already used in (Ω)), and form the e-process ℓ^∗/p̃. Then Prop. 2 is a false-alarm bound in the field's sense. CI4's own §13 composite-null repair (widening by the ledger) applies on top. I flag this for CCI1 to re-derive.
- **m1:** label Prop. 1 as textbook (Shiryaev's statistic as an HMM filter's odds).
- **m2:** cite MOLe and Jerfel et al. beside the identity index, and Smith et al. 2020 beside Bayesian model expansion.
- **m3:** the Summary's "new: excess surprise and forgetting rate as one statistic (Ω)" is Nassar et al.'s. Move it to "re-derived".
- **m4:** Turner, Saatçi and Rasmussen (cited) learn hazards in BOCPD. Prop. 5(a)'s unbiased soft count is its online form. Say so.

---

## 6. CI5: the adjoint allostatic need

### 6.1 Strongest form
- Belief is a measure moved forward by the learned kernel. Need is a function: an innate flat-topped body cost, gated by her own body forecast and moved backward by the same kernel's adjoint under her habit. The act lowers their pairing under KL to the habit.
- No new state or write rule is added.
- Properties:
  - exact satiation when the forecast stays in the set region (Prop. 1);
  - caution as the parameter-variance part of one expectation (Prop. 2);
  - the need's support is her body's observability Gramian (Prop. 3);
  - a closed-form self-efficacy and the curiosity metric as derivatives of one function (Prop. 4);
  - preview feedforward on her own forecast (Prop. 5);
  - the wish is never written into belief (Prop. 7).

### 6.2 Prior work
- **Anticipatory regulation with a zero-cost region over a predicted horizon is zone model predictive control.**
  - Grosman et al., J. Diabetes Sci. Technol. 2010 (record): the cost is zero inside the zone and positive outside, evaluated on the predicted trajectory. It was developed exactly for a satiable physiological variable (glucose).
  - Ferramosca et al. 2010 (prior reading): MPC for tracking zone regions.

  With an input regulariser, zone MPC's act is the default when the predicted trajectory stays in the zone. That is Prop. 1.
- **Allostasis as predictive control under active inference.** Tschantz, Barca, Maisto, Buckley, Seth and Pezzulo (Biol. Psychol. 169:108266, 2022; record) simulate homeostatic, allostatic and goal-directed interoceptive control with forecasts of deviations. Sennesh et al. 2022 (cited) frame allostasis as control.
- **Need as the value of the habit, and the act as one improvement step over it**, is the rollout algorithm over a base policy (Bertsekas and Tsitsiklis 1996; Bertsekas 2020; prior reading). With the KL to the habit it is one step of KL-regularised policy iteration: Todorov's passive dynamics, and policy-mirror-descent and MPO-type steps. The adjoint as the backward Kolmogorov operator is textbook, as CI5 says.
- **Self-efficacy as controllability.** Huys and Dayan, "A Bayesian formulation of behavioral control", Cognition 113:314–328 (2009; record), formalise controllability and derive helplessness from it. Lieder, Goodman and Huys 2013 (prior reading) extend it. CI5's E_t and its "high N, low E" readout are this idea in a quadratic closed form.
- **Caution s²tr(P)** is Wonham's multiplicative-noise LQ (1967) and Åström–Wittenmark cautious control (cited in part).
- **The Gramian** is the Lyapunov/Stein solution of LQ policy evaluation.
- **Homeostatic RL** (Keramati and Gutkin 2014, cited) already learns the value of an innate drive by living.

### 6.3 What survives
1. **The need as the adjoint of the same kernel that builds the state**, over a state that holds causes, persons, scales and the reader of the other. So need-relevance of every learned structure is learned, with no list of satisfiers. Zone MPC and allostatic active inference have a hand-built plant, not a learned affective latent.
2. **One function whose moments and derivatives give caution, the curiosity metric and self-efficacy.** This merges three of CH5's formulas into one.
3. **"Never multiplied into belief"** (Prop. 7) as the expectation-semiring choice, explicitly against control-as-inference.

### 6.4 Expressivity
- **Gained:** a field over the whole latent state (rank up to min(d_ℓ, d_b·H)) where the line had a cost on a handful of present body coordinates. Its "keys" are future-projected (CA^τ), not stored.
- **Lost:** robustness to forecast error.
- **Against EFE:** CI5's contrast is partly overstated (m1).

### 6.5 One operation?
**Not an operation of the whole; a component consistent with unity.** It adds a backward pass on the existing kernel and no write rule. In CI1's terms it is the act cluster's loss. In CI2's terms it is a backward handler. In CI3's terms it is invasion fitness. It joins any of them.

### 6.6 Objections and repairs
- **S1 (serious): forecast-gated, flat-topped, satiable predictive regulation is zone MPC, and allostasis as anticipatory control is in Tschantz et al. 2022.** Prop. 1's exact satiation under a forecast gate is zone MPC's property.
  - *Repair:* cite Grosman et al. 2010, Ferramosca et al. 2010 and Tschantz et al. 2022. Narrow "new" (§4, item 2) to the gate transported through a learned affective latent and frozen at decision time.
- **S2 (serious): the act is the rollout algorithm over the habit with a KL step.**
  - *Repair:* cite Bertsekas. Then **use** rollout's theorem: the one-step improvement over a base policy is no worse than the base policy (under exact evaluation). That gives CI5 a guarantee it lacks (the act does no worse in need than her habit, up to forecast error), and it states the cost of not iterating (N is the habit's value, not p*'s).
- **S3 (serious): self-efficacy as formal controllability is Huys and Dayan 2009.**
  - *Repair:* cite it and Lieder et al. 2013. Narrow Prop. 4(a) to the closed form in the command-effect metric and its link to the curiosity metric.
- **S4 (serious): the slot asked for the need cost to be learned. What is learned here is its transport (its value under the habit), which homeostatic RL already learns.** Set regions, scales and the cost's form stay innate, and g_k is inherited. On originality this is a narrower result than the slot names.
  - *Repair:* say plainly that the cost's *value function* is learned and the cost is innate (which Principle 2 may prefer). Alternatively, place one learned element of the cost itself: κ_*, the set-region drift, or g_k written by the host's one step on a pseudo-likelihood (CI5 §11 already points to CI1). Leave κ_*'s use at `ache.ages`, undecided.
- **m1:** §4's EFE row is overstated. Expected information gain does fall to zero as uncertainty is resolved, and the risk term is zero when predicted outcomes match the preferred law. *Repair:* say "EFE's terms need not vanish together at satiation" instead.
- **m2:** cite Wonham 1967 beside Prop. 2, and call Prop. 3 the LQ policy-evaluation Lyapunov equation.
- **m3:** Mattar and Daw's need × gain is mentioned and not adopted. Keep it so, and cite it as the precedent for "need-prioritised replay" in §7.

---

## 7. CI6: the one-box tick

### 7.1 Strongest form
- CCH3's reduction carried out with every round-CH repair:
  - one box, two layers of the same kind of stalk (fast and parameter);
  - one tick, predict–condition–intervene;
  - persons as a port swap, scales as NegBin clock subordination in **one** emission;
  - one write rule (W): a Gauss–Newton step on an estimating function typed by the weakest unbiased measure, with the certified ledger as its precision.
- The act, the two passing "off" forms, the shadow and replay are calls under handlings.
- Thirty-three objections are answered. New derivations:
  - U1: EM, conjugate and Kalman writes are one step under three metrics with one fixed point;
  - U2: valued = expected post-map credit;
  - U4: one norm certificate for all clocks;
  - U5: hidden-state identification of G given lived A and B.

### 7.2 Prior work
- **U5** (identify one coupling G from impulse responses to an external excitation, with the rest of the plant taken as known) is **local module identification in dynamic networks**:
  - Van den Hof, Dankers, Heuberger and Bombois, Automatica 2013; Dankers et al. 2016 (prior reading);
  - identifiability of one module with partial node measurements: Hendrickx, Gevers and Bazanella, IEEE TAC 2019; Bazanella, Gevers and Hendrickx 2019 (prior reading).

  Its condition (injectivity of one linear map, observability on range G) is of their kind.
- **The handlings w** (port permutation, clock, mask, intervention, data source) are effect handlers in CI2's sense and Pyro's poutine in practice. CI6 cites neither and does not state their laws.
- **NegBin subordination per scale** is Bochner subordination of the fine chain. NegBin dwell times are the standard semi-Markov device (Johnson and Willsky, JMLR 2013, HDP-HSMM; prior reading).
- **The sensed phase coordinates** (cos, sin of the time of day and week) are trigonometric seasonal components (Harvey 1989).
- **U2:** finding 2. **U1:** cited correctly (Xu–Jordan; Chernozhukov–Hong; Bissiri et al.).

### 7.3 What survives
1. **The join**, with all 33 objections placed. No prior system has this combination: a switching sheaf filter with two-port laws, a port-swapped reader, an instrumented command write and certified writes.
2. **The typing sentence**: each block uses the estimating function unbiased in the weakest measure available to it. A clean rule that turns CH4's decision-time lemma into a choice of estimating function. I found no statement of it.
3. **U4(a)**: one norm certificate for every clock through the count law's pgf. Elementary, and useful.
4. **U5(b)'s demonstration** that omitting her later commands' feedback biases Ĝ by a factor of 2–8.

### 7.4 Expressivity
As CH1's host, with CH4's cone layer dropped. This loses non-Gaussian predictive-state expressivity at coarse scales, as CI6 states in §9.3. Relations are now learned only through prediction (the Boltzmann prior reading is lost). The comparison with attention and delta rules in §8 is accurate: (W) is a delta rule with a precision ledger and an instrument.

### 7.5 One operation?
**One map with handlings, plus four named exceptions** (Π, the act's fixed point, structural moves, the three-part certification map). That is closer to "one operation" than the host was, and a little further than CI1. The write rule still carries three estimating-function types, and the certification map three parts.

### 7.6 Objections and repairs
- **S1 (serious): Prop. U5 is local module identification in dynamic networks with known neighbouring modules.**
  - *Repair:* cite Van den Hof et al. 2013, Hendrickx, Gevers and Bazanella 2019 and Dankers et al. 2016. Check U5(a)'s condition against their path-based identifiability conditions. Narrow to the in-agent use, with A and B taken from her lived posteriors and their uncertainty propagated (U5(c)).
- **S2 (serious): the "handlings" are effect handlers without their laws.** CI6 asserts that the act, the "off" forms, the shadow and replay are calls of one tick, but does not prove what CI2 proves: which handlings keep the sharp null, noninterference, and no-hindsight.
  - *Repair:* adopt CI2's Thms 1, 3 and 4 as the guarantees of CI6's handlings, and cite Plotkin–Pretnar and Pyro/ChiRho. This is the join of §9.
- **m1:** cite Bochner subordination and NegBin semi-Markov durations (Johnson and Willsky 2013) beside §1.2 and U4.
- **m2:** cite Harvey's trigonometric seasonals beside the phase sensor.
- **m3:** cite Lindley, Chaloner–Verdinelli and Gibbs optimal design beside U2 (finding 2).

---

## 8. Expressivity of the round, against the standard operations

| Operation | What the round's designs add that it cannot do | What it does that none of them can |
|---|---|---|
| **Softmax attention** | a carried prior and certainty across ticks (all); content selection that the need steers (CI1 act cluster, CI5 ∇N); causal typing of inputs (CI2 cmd versus observe); growth of slots with an error rate (CI4) | verbatim retrieval over unbounded context; parallel training at scale |
| **Linear attention, DeltaNet, TTT, MesaNet** (test-time regression, Wang, Shi and Fox 2025) | the natural-gradient, tempered, Bayesian member of the online-regression family (CI1, CI6 (W)); evidence-paced rather than gated forgetting (CI4 Prop. 4); per-lineage parameter populations (CI3) | hardware-efficient chunked scans; deep end-to-end stacks |
| **S4, Mamba, LRU** | switching posteriors; random clocks with one certificate (CI6 U4); a test-based hazard in place of a trained Δ (CI4) | HiPPO's fixed-cost long memory |
| **Memory networks, NTM, DNC** | allocation by a test with a bound (CI4); replace-not-add replay as an affine move (CI1) or re-selection (CI3) | differentiable read/write programs |
| **Modern Hopfield** | condensation conditioned on mutation (CI3 Prop. 4(b)); multistability with named sources (CI6) | exponential-capacity pattern completion |
| **Predictive coding** | one natural step instead of iterated Euclidean descent (CI1); precision as a coordinate of the same state | a local neural implementation |
| **Active inference** | m-projection instead of mean field (CI1); an act that is never multiplied into belief (CI5, CI3 linkage); "off" forms with null properties classified by handler type (CI2); exact satiation of need and curiosity together (CI5) | one variational principle stated as a gradient flow; deep policy planning in one formalism |

---

## 9. Joins and special cases

1. **CI1 ≅ CI3 in two vocabularies.**
   - CI3's selection 𝒮 at intensity β on an exponential-family locus is CI1's tempered condition step (C). Bayes in natural parameters is the discrete replicator, and the continuous replicator is natural gradient in the Shahshahani metric, which CI3 notes.
   - CI3's transmission 𝒯 is CI1's predict (P). CI3's recombination at ρ = 1 is CI1's m-projection onto the product family (Boyen–Koller), and 0 < ρ < 1 is a partial factorisation CI1 does not use.
   - CI1 adds the KL accounting (capacity, (BK′)). CI3 adds per-lineage parameters, modifier loci and the phase statements.
2. **CI6's (W) ⊂ CI1's (C).** (W) is the Gaussian Gauss–Newton case of the BLR under the run loss, with the certification map as temperature (CI6 says so).
3. **CI6's handlings ≅ CI2's handlers:** port permutation and clock are rename; intervention is fix; mask and data source are re-source. CI2 supplies the laws CI6 lacks (CI6 S2), and CI6 supplies the instance CI2 lacks (CI2 S3).
4. **Credit = value** is one identity in CI1 Prop. 3, CI3 Prop. 3(c) and CI6 U2 (finding 2).
5. **Learned floors** are one object in CI1 (ε_c Beta cluster), CI3 (modifier traits), CI4 (hazard ρ) and CI6 (Q^L). CI4's derived F and CI3's drift barrier are two readings of the margin.
6. **CI4 fills the structural gap of CI1 (F1), CI2 (m4) and CI6 (exception 3).** Its commit is a stopping rule. CI3's Kingman condensation is the stationary condition under which such a commit stops being revoked. CI4 (online decision) and CI3 (stationary phase) are the two halves of one account of births.
7. **CI5 is the act's loss for any host.** It is CI1's act-cluster ℓ, CI2's backward handler (fwd plus the adjoint of the cost) and CI3's invasion fitness, and it replaces CI6's per-candidate horizon rollout by one backward sweep.
8. **Special cases.** CI6 is CI1 restricted to Gaussian quasi-posteriors with three loss types. CI4's read 1 is CI1's condition step on a categorical cluster over (cause, start).

---

## 10. Picks

**Most original: CI2.**
- Its central results reuse known causal facts, but no prior work I found states them as properties of handler classes on one agent's term:
  - the classification of "off" forms by the operation their handler touches;
  - K4's readings as typing disciplines;
  - the decision-time rule as a syntactic form.
- It is also the only design whose field (effect-handler semantics) gives guarantees "once and for all" rather than per module, which is what unity needs at the definition level.
- Its pre-emptions (S1, S2) concern ingredients, not the combination.

**Boldest: CI3.**
- It stakes the whole host, the act and parameters included, on one generation map, and it predicts something no other design does: phase-like retention and abrupt loss of jointly evidenced configurations (ET), and a condensation threshold for new memories.
- Its risk is stated (renaming), and its new statements are falsifiable on published data once built.

**Runners-up.** On usefulness, CI1: the most complete single operation, and the natural canonical handler for CI2's term. On rigour of guarantees, CI4, once S3's null is corrected.

---

## 11. Strongest operations, and slots for round CJ (a deepening round)

**Strongest operations.**
- **(a) The one step on the one box:** CI6's box with CI1's dual-affine step as the living handler, defined by CI2's term, with CI2's laws as its guarantees.
- **(b) Structural moves as one sequential test:** CI4's commit and merge (with the null corrected), with CI3's (ET) and condensation as the stationary account.
- **(c) The act's loss as an adjoint:** CI5's need field as the act cluster's loss, with rollout's improvement guarantee.

**Proposed CJ slots (six, all deepening).**

| Slot | Content and primary references |
|---|---|
| **CJ1: one term, one step** | CI6's box written as CI2's term with CI1's step as the one living handler. Prove that the step (with m-projection, windows and tempering) is a sound inference transformer for the laws CI2's Thms 1, 3 and 4 use, so the guarantees hold for the filter actually run. Cite Kulhavý 1996, Kárný 1996, Khan and Lin 2017, Ścibior et al. 2018, Pyro/ChiRho |
| **CJ2: births and merges as one test** | CI4's array with the no-new-cause null (CI4 S3), F as CI1's capacity in nats, R-BOCPD's analysis route for delay (Alami et al. 2020), MDL thresholds (Yamanishi), and CI3's (ET) and Kingman condensation as when commits persist. One structural companion for CJ1, priced in the same currency |
| **CJ3: one learned rate per block** | The consensus of finding 3 made one object: ε_c / modifier / hazard / Q^L as one posterior per block, with a margin derived (CI4's F_min, CI3's drift barrier) and no drain. Show which forgetting statements follow from it: CI1 Prop. 4–5, CI3 (ET), CI4 Props. 2–4, CH3 Theorem E. Cite Turner et al. 2009, Fixed Share with learned rates, Rivoire–Leibler |
| **CJ4: the need as the act's loss** | CI5's adjoint as the act cluster's loss in CJ1, with rollout's improvement guarantee, the present and forecast gates both computed for the operator (IS-9), one learned element of the cost placed (κ_* or g_k) without deciding `ache.ages`, and self-efficacy narrowed to Huys–Dayan controllability. Cite zone MPC, Tschantz et al. 2022, Bertsekas |
| **CJ5: his effect with her state hidden, as module identification** | CI6's U5 checked against dynamic-network identifiability (Van den Hof et al. 2013; Hendrickx, Gevers and Bazanella 2019), entered as a moment-condition loss of the one step (CI1 F2), with the "off" forms as cmd-fixes (CI2 Thm 1) |
| **CJ6: the function class, against sequence models** | State precisely what the joined operation computes per tick and over time, against the test-time-regression family (Wang, Shi and Fox 2025: linear attention, DeltaNet, MesaNet as online regressions) and selective SSMs. Say which ablation of the joined operation reduces it to each, and name one behaviour of the full state that each reduced form cannot produce (brief.md: effective dimensionality and a low-dimensional ablation) |

If only three slots run, CJ1, CJ2 and CJ4 carry the most. They make the host one operation with a structural companion and an objective, all in one currency.

---

## 12. Sources (checked this round; "record" means bibliographic record, abstract or search summary only)

- Kulhavý, *Recursive Nonlinear Estimation: A Geometric Approach*, Springer 1996, and Automatica 1990 (DOI 10.1016/0005-1098(90)90025-D) (records).
- Kárný, *Towards fully probabilistic control design*, Automatica 32(12):1719–1722, 1996; Kárný and Guy, Systems & Control Letters 2006 (records).
- Overstall, Holloway-Brown and McGree, *Gibbs optimal design of experiments*, arXiv 2310.17440, Statistical Science in press (record); arXiv 2511.07671, Gibbs expected information gain (record).
- Campbell, Shi, Rainforth and Doucet, *Online variational filtering and parameter learning*, NeurIPS 2021 (record).
- Da Costa, Parr, Sengupta and Friston, *Neural dynamics under active inference*, Entropy 23:454, 2021 (record).
- Rivoire and Leibler, *The value of information for populations in varying environments*, arXiv 1010.5092 (record).
- Suchow, Bourgin and Griffiths, *Evolution in mind*, TiCS 21(7):522–530, 2017 (record).
- Frank, arXiv 2507.18549 (2025), and the 2018 Entropy paper (records); Campbell, arXiv 1606.07937 (record).
- Herbster and Warmuth, *Tracking the best expert*, MLJ 1998 (record).
- Levine, arXiv 1805.00909 (record).
- Alami, Maillard and Féraud, ICML 2020, PMLR 119:211–221; Alami, Mahfoud and Moulines, arXiv 2304.00232 (records).
- Yamanishi and co-authors on MDL change statistics: arXiv 2011.09465; arXiv 2007.15179 (records).
- Grosman et al., *Zone model predictive control*, J. Diabetes Sci. Technol. 2010 (record).
- Tschantz et al., Biol. Psychol. 169:108266, 2022 (record).
- Huys and Dayan, Cognition 113:314–328, 2009 (record).
- Chandra, Chen, Tenenbaum and Ragan-Kelley, memo, PACMPL OOPSLA 2025 (record).
- Bagaev, Podusenko and de Vries, RxInfer, JOSS 2023; de Vries, arXiv 2307.14145 (records).
- Perov et al., MultiVerse, AABI 2019 (record); Wang et al. 2025, typed abstractions for causal probabilistic programming (PDF located; framing only).
- **From prior reading, not re-checked:** Khan and Lin 2017; Lin, Khan and Schmidt 2019; Minka 2005; Holmes and Walker 2017; Lyddon, Holmes and Walker 2019; Lindley 1956; Chaloner and Verdinelli 1995; Bareinboim, Correa, Ibeling and Icard 2022; Pearl 2009; Evans, Stuhlmüller, Salvatier and Filan 2017; Murray et al. 2018; Atkinson et al. 2022; Bottou et al. 2013; Vovk 1999; Koolen and de Rooij; Xue and Leibler 2016; Murphy and Weiss 2001; Turner, Saatçi and Rasmussen 2009; Wilson, Nassar and Gold 2013; Nagabandi et al. 2019; Jerfel et al. 2019; Smith et al. 2020; Ferramosca et al. 2010; Bertsekas and Tsitsiklis 1996; Bertsekas 2020; Lieder, Goodman and Huys 2013; Wonham 1967; Van den Hof, Dankers, Heuberger and Bombois 2013; Dankers et al. 2016; Hendrickx, Gevers and Bazanella 2019; Johnson and Willsky 2013; Harvey 1989; Wang, Shi and Fox 2025 (arXiv 2501.12352); Kárný et al. 2006 (*Optimized Bayesian Dynamic Advising*).

---

## 13. For the operator

- **No operator switch is decided** in this file.
- **Facts the operator should know:**
  - "One operation" can be had in three standard unifying languages:
    - information geometry (Kulhavý and Kárný already put estimation, forgetting and decision in one KL currency);
    - effect handlers (Pyro and ChiRho in practice);
    - mutation–selection (Feynman–Kac and Fixed Share).

    What is new this round is their use for one agent's whole affective state, and the theorems each buys: capacity and joint forgetting in nats (CI1), guarantees by handler class (CI2), and phase-like retention and condensation (CI3).
  - "Credit equals value by construction" is a definitional identity, known in Bayesian experimental design, including for tempered posteriors. Three designs reach it.
  - CI5's forecast-gated satiable need is zone MPC carried through her learned state. Its exact-satiation reading (pull from a forecast deficit) differs from the strict present reading of IS-9. Both are computable. Which one binds is a reading for the operator, recorded and not decided.
- **Repository hygiene.** I wrote only this file. Nothing was downloaded, no code was run, /tmp/claude-0/cci2/ holds nothing, and nothing was committed.
