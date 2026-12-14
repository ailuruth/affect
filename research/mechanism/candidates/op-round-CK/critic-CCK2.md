# Critic CCK2 on round CK: originality against prior work, and expressivity

Critic CCK2, round CK (deepening), 2026-12-14. My angle (00-brief.md, Critique table): originality against prior work, read in the original. For each design I ask three things:
- what is genuinely new;
- which claims must be narrowed;
- how expressive the operation is against attention, SSMs, delta-rule and Kalman memories, Hopfield networks, predictive coding, active inference and each field's own standard operation.

The main thread is unity: one operation, defined once.

**Read first, as the brief binds:**
- round CK's 00-brief.md, problem-core-operation.md and brief.md (Goal, Long-term goal, Principles);
- the summary, Report 86 and the open-questions list in report.md;
- CK1–CK6 in full;
- critic-CCJ2.md in full; critic-CCJ1.md and critic-CCJ3.md as the designers quote them.

**Method.** I checked the prior-work claims the brief names (CK2, CK5, CK6, CK4, CK1, CK3), and searched for pre-emption of every claimed novelty. Source status is marked three ways:
- **"text"**: I read the passage itself;
- **"record"**: a bibliographic record, abstract or search summary only;
- **"prior reading"**: not re-checked this round.

Three papers' texts were fetched to /tmp/claude-0/cck2/ (Miller and Dunson 2019; Lacoste-Julien, Huszár and Ghahramani 2011; Schaul et al. 2016) so that the equations designers quote could be read. Nothing was downloaded into the repository and no experiment was run. This file is the only file written.

**Grades.**
- **Fatal:** no repair keeps the core.
- **Serious (S):** a claimed novelty or a load-bearing statement is pre-empted or misread, or two designs of the join contradict each other, so a claim must be narrowed, cited or restated.
- **Minor (m):** a missing citation or a framing to correct, with no effect on the core.

---

## 1. Summary

| | CK1 join written whole | CK2 universal edit test | CK3 one misfit spectrum | CK4 need sets resolution | CK5 recall read, port set | CK6 run forgetting |
|---|---|---|---|---|---|---|
| Fatal | none | none | none | none | none | none |
| Serious / minor | 2 / 3 | 2 / 3 | 2 / 3 | 2 / 3 | 3 / 3 | 1 / 3 |
| Closest prior found | particle learning and Storvik's filter (parameter sufficient statistics conditioned on each discrete history); MMAE / IMM; Lauritzen CG networks; **value-directed belief approximation** (Poupart and Boutilier 2000) and **risk-sensitive particle filters** (Thrun, Langford and Verma 2001) for K6; Awan and Rao 2023 (text-checked abstract) and timing-channel quantitative information flow for K5 | generalized universal inference (Dey, Martin and Williams; record confirmed); universal inference with a confidence-set nuisance (Wasserman et al.; Berger and Boos); e-detectors (Shin, Ramdas and Rinaldo); interval-null and equivalence testing for the merge margin; Gershman et al. 2017 | **Kennedy–O'Hagan model discrepancy** and its confounding with parameters (Brynjarsdóttir and O'Hagan 2014, record); the Durbin–Wu–Hausman contrast; random-effects design effect (Kish); **Miller and Dunson 2019 (text)**, who state the cap themselves | **Poupart and Boutilier 2000** (choose the projection scheme by the decision loss it causes) and **Thrun et al. 2001** (track hypotheses by the cost of losing them); rational inattention; curiosity as a satiable drive (Berlyne; Loewenstein 1994; Kismet's homeostatic stimulation drive; Oudeyer and Kaplan's homeostatic class); BALD | **analogue forecasting** (Lorenz 1969) and the **analog ensemble**, which corrects a model by the verified outcomes of its past look-alike forecasts (Delle Monache et al. 2013, record); **motion matching** (Clavet and Büttner, GDC 2016, record): match the present to a stored frame, play forward, re-search periodically; kNN-LM; sequence Hopfield memory (Chaudhry et al. 2023, record); JPDA; multi-environment identification | Rebeschini and van Handel (prior text, CCJ2); Araki 1975 (record confirmed, JMAA 52(2):309–321); Birkhoff/Hilbert contraction; disagreement percolation; Del Moral–Guionnet telescoping |
| What survives as new | one exact error identity whose named terms include I(J; θ \| ι), with merge = weak marginalisation = family projection as one map; the window as a coarser partition (K2); mean-held concentration relaxation stated once in Diaconis–Ylvisaker form; **the release theorem** (face-free proposal, one integer per tick, one envelope M_t setting leak, instrument strength and cost) | **the precedence restricted to the instrument-identified image, with an ambiguous group of CJ5's exact dimension**; the identity "universal = CJ2 − realised regret" as a statement about the line's two repairs; the confidence-set line at n_eff; κ_er as a lever in F's currency | the three currencies as three functionals of one spectral measure; the finiteness condition η_test < 1/σ²; **the target type χ_b selecting tempering or coarsening per block**; misfit as an editable group preceding content edits | **moment conservation plus sign-blindness as the formal line between need-conditioned attention and wishful belief**; the tail identity (need resolves only differences beyond set-region edges that change the act's ranking); the load as lived-site MI, capped by sensor capacity, monotone under learning, read at frozen occupancy (no dark room) | **values as innovations under current laws, so consolidation fades recall as a consequence (R4)**; a carried sticky posterior over stored entries inside the one Bayes step; recall confined to perception by a typed learning class (R5); **Prop. P** (what presence sets identify) | **Lemma X and Theorem S**: a proved smoothed-interaction recursion with factor 1/(1 − TT′), refuting CJ6's conjecture; Theorem F′'s singleton end; Theorem R's reading that the value of carrying an index for a block is I(J; θ_b)/(hq_b) |

### Round-wide findings

1. **The join still counts at 2 write rules and 2 kinds of state with every CK design** (§9.3), provided five new contradictions between CK designs are settled. Each has a one-line repair:
   - **(a) Two allocation rules.** CK1 K6 guards the belief by ε_N nats in a need-chosen direction. CK4 conserves every coarse moment and is sign-blind. Take CK4's.
   - **(b) Two epistemic coordinates.** CK1 uses an intensive log det over all parameters, relative to the prior. CK4 uses lived-site MI capped by sensor capacity. Take CK4's: it alone has a proof against the dark room.
   - **(c) Two misfit currencies for the test.** CK2 retires D̄ and reads the test's rate from the host's η = 1/φ. CK3 keeps D̄ and ties the test to the one-step variance σ². CK2's own Prop. U3 needs the one-step tail proxy, so the rate must be CK3's one-step functional. CK2's universal denominator then replaces D̄.
   - **(d) Two ways content leaves the store.** CK4 evicts raw stretches by need-weighted refinement value, as a projection. CK5 erases only by a priced commit. CK2's κ_er records block versions. Make them one: removal from the store is the commit, priced in F's currency, with κ_er as the one lever over both block versions and stretches.
   - **(e) Two release statements.** CK1 K5 releases one integer per tick. CK5 uses CCJ1's quantile-at-seed form, which leaks d_u·d_h reals per window. Take CK1's.
2. **The decision-directed approximation is older than the line thought.** "Need allocates the approximation, never the target" (CK1 K6, CK4 §4) has two direct precedents, both earlier than the loss-calibrated inference the designs cite:
   - value-directed belief state approximation for POMDPs: choose the projection onto a factored family by the expected utility it loses (Poupart and Boutilier, UAI 2000; record);
   - risk-sensitive particle filters: allocate particles by how costly it is to lose a hypothesis, with costs from an MDP value function (Thrun, Langford and Verma, NIPS 2001; record).

   What survives is CK4's moment conservation, sign-blindness and the exact present gate. Neither precedent states that the coarse belief is invariant to the decision weighting.
3. **CK5's read has strong precedents outside ML**, in meteorology and in game animation:
   - "key = a past state resembling the present, value = what followed" is Lorenz's method of analogues;
   - "value = what the model failed to predict then" is the analog ensemble's correction of a model by past verifying outcomes;
   - "follow the matched stretch forward, re-search periodically" is motion matching.

   What survives is the placement inside one Bayes step, with a carried posterior, innovation values under the current laws (hence R4), and the R5 cut.
4. **The capacity claim against modern Hopfield networks does not hold as stated** (CK5 S1). Exponential capacity in d·L is what any decoder gets for an L-tick cue of dimension d, a dense associative memory over concatenated stretches included. The real advantage is different: the cue is accumulated online at constant per-tick cost, without being held whole.
5. **The gap against attention is narrowed, not closed** (§8). The join now has a content-addressed, verbatim, carried read of its store, defined once, with a capacity statement. What attention still has and the read lacks:
   - learned query, key and value maps;
   - composition of several reads within one step;
   - recall that feeds learning (in-context learning);
   - parallel scale.

   The first is repairable inside the tick with no new rule (CK5 S3). Composition is a widening question for round CL.

### 1.1 Citations the brief asked me to check

| Citation | Who | What I found |
|---|---|---|
| Dey, Martin and Williams, *Generalized Universal Inference on Risk Minimizers*, arXiv 2402.00202 | CK2, CK3 | **Record confirmed** (title, authors; abstract: finite-sample validity under "a condition common in statistical learning", an anytime-valid version, data-driven tuning). CK2 read Eq. 2–3, §3.2 and Thms 3–4 in text; I found nothing inconsistent with its use. CK2's remark that unit-dominance is not needed for a predictable rate below η̄ follows from its Lemma U0′ and is plausible, but it is CK2's claim, not theirs |
| Wasserman, Ramdas and Balakrishnan, PNAS 2020; Grünwald, de Heide and Koolen, *Safe testing* | CK2 | Abstract-level only, as CK2 says. GRO = reverse-information-projection Bayes factor is their result; CK2's use is correct |
| Gershman, Monfils, Norman and Niv, eLife 2017 | CK2 | CK2 read it in text. Its summary (local MAP, power-law kernel, hand-set α, posterior-gated delta rule) matches the record CCJ2 checked |
| Shaj et al., *Kalman Linear Attention*, arXiv 2602.10743, ICML 2026 (PMLR 306) | CK5, CK1 | **Record confirmed**: Kalman filter in information form as an associative scan, explicit belief uncertainty; claims to solve permutation-composition (A5) tasks that linear SSMs and attention cannot. **CK1 and CK5 do not mention the A5 state-tracking claim.** It matters to their expressivity rows, because KLA's state-tracking ability is a stated expressive advantage over linear SSMs |
| Bui, Huang and Ying, *Kalman Delta Networks*, arXiv 2609.07816 | CK5, CK1, CK6 | **Record confirmed**: associative memory as a linear-Gaussian SSM; each write weighted by accumulated evidence and observation reliability; delta-rule models as fixed-gain Kalman filters (isotropic surrogate); Möbius-map uncertainty recurrences, so the layer scans in parallel; pretraining at 750M and 1.3B. CK5's reading of the write is marked as its own and is consistent |
| Araki 1975, JMAA 52(2):309–321 | CK6 | **Record confirmed** (DOI 10.1016/0022-247X(75)90099-2): M-matrix conditions for composite-system stability, continuous and discrete time. CK6's narrowed claim (only the gains are new) is right |
| Schaul et al., *Prioritized Experience Replay*, ICLR 2016 | CK4 (from a repository note) | **Text checked:** importance-sampling weights (1/N·1/P(i))^β "fully compensates for the non-uniform probabilities P(i) if β = 1". CK4's contrast in S5(b) is right |
| Mattar and Daw, Nat. Neurosci. 21, 2018 | CK4, CK1 (from a repository note) | **Record confirmed:** utility of a backup = gain × need, with need = expected future occupancy. CK4's mapping is right. Its "a backup with no effect on behaviour has zero utility" is a fair paraphrase of gain = 0 |
| Lacoste-Julien, Huszár and Ghahramani, AISTATS 2011 | CK4, CK1 | **Text checked:** d_L(p‖q) = R_p(h_q) − R_p(h_p) is their (5); KL(p‖q) = d_L for posterior density estimation under log loss; their Fig. 1 discussion of q3 "does not model all aspects of the posterior". CK4 quotes all three correctly |
| Awan and Rao, *Privacy-aware rejection sampling*, JMLR 24 (2023), arXiv 2108.00965 | CK1 | **Record confirmed:** runtime leaks; "unless the acceptance probability is constant across databases, the runtime of a rejection sampler does not satisfy ε-DP for any ε"; remedies make runtime data-independent. CK1's use is right |
| Miller and Dunson, JASA 2019, arXiv 1506.06101 | CK3 | **Text checked** (§3, around (3.4)): ζ_n = (1/n)/(1/n + 1/α). They also write that "the resulting precision is of order 1/(1/n + 1/α) = nζ_n" and that "ζ_n ≈ α/n when n ≫ α". **So they do state the cap**, contrary to CK3's "they do not state it" (CK3 S1) |
| Rebeschini and van Handel, AAP 2015 | CK6 | CK6 quotes §2.3.1 correctly (CCJ2 checked the same passage in text) |

---

## 2. CK1: the join written whole

### 2.1 Strongest form
Her state is one point of one conditional-Gaussian (CG) network: categorical roots (structural cells, a one-slice configuration coarsening), block posteriors conditioned on them, a fast CG mixture regressed on the blocks, and the act's tilt. Plus a store.

One tick is one Bayes step of one semi-modular program, then one family-wise moment-matching projection. Merge, weak marginalisation and family projection are one map with one defect. The projection's exact error is one entropy identity whose named terms are each a read; at CCJ1's 1.06-nat case the enlarged family loses 0.

Certainty relaxes toward the prior's at held means, in every family, with proper limits. The act is one Gibbs tilt at the habit's mean. Information enters only as a satiable coordinate.

Under the strictest K4 reading, the act is drawn by exact rejection from a face-free proposal. The release is then one integer per tick, and one envelope M_t sets the leak, the instrument's first stage and the cost. **Count: 2 write rules, 2 kinds of state, 11 named exceptions.**

### 2.2 Prior work
- **Parameter posteriors conditioned on a discrete index** (prior reading):
  - Storvik's filter (IEEE TSP 2002) and particle learning (Carvalho, Johannes, Lopes and Polson, Stat. Sci. 2010) carry parameter sufficient statistics conditioned on each particle's discrete history;
  - multiple-model adaptive estimation (Magill 1965; Maybeck) holds one filter per parameter hypothesis;
  - IMM's interaction step (cited by CK1) moment-matches across the previous mode.

  So 𝒬⁺'s new ingredient is not the conditioning. It is (i) the one-slice coarsening read by IMM mixing on **parameters** inside a semi-modular two-stage law, and (ii) the error identity that names I(J; θ | ι) as the cost of what the index does not hold.
- **The error identity** is the Bayesian-network chain rule (Koller and Friedman ch. 8), as CK1 says. The split into four named terms is a regrouping, but a useful one.
- **K6** (need allocates the approximation within ε_N nats) has two direct precedents that CK1 does not cite (§1, finding 2): Poupart and Boutilier 2000 and Thrun, Langford and Verma 2001.
- **K5** (a rejection sampler's count as the only leak):
  - Awan and Rao 2023 (checked) establish the leak;
  - bounding a timing channel's leak by the entropy of its observable count is standard quantitative information flow for side channels (Köpf and Basin, CCS 2007; Köpf and Smith, CSF 2010; prior reading).

  What is new is the **use**: the face-free proposal makes the tape a valid instrument, and one number M_t ties leak, first stage and cost. I found no precedent for that triple.
- **K3** sits in the Kulhavý–Kraus family, as CK1 says. Writing it once in Diaconis–Ylvisaker coordinates, with the incompatibility between held means and linear replay stated (K3(f)), is new as a statement.

### 2.3 What survives
- the release theorem (K5);
- the identity with I(J; θ | ι) and the one-map reading of merge, weak marginalisation and projection;
- the window as a coarser partition (K2), which removes CJ1's weakest point;
- mean-held relaxation stated once for every conjugate family, with the cost to exact replay named;
- the count, with every exception named.

### 2.4 Expressivity
CK1 enlarges the **belief** class, not the dynamics: parameter posteriors can now be multimodal across structural hypotheses and recent configurations. Against KLA and KDN this widens the gap they leave (each carries one linear-Gaussian memory). Against attention nothing changes; that is CK5's part.

KLA's claimed ability to track permutation-composition states (record) is a property of a parallel linear filter with input-dependent transitions. CK1's switching filter can represent such tasks through its configuration index, but only at a beam cost that grows with the group's size. This belongs in §5.3's "what they do that the tick cannot" row: tracking a large discrete group at constant cost.

### 2.5 One operation?
Yes: 2 rules, 2 kinds. With CK4's rule in place of K6 (S1), exception 9 (the ε_N guard) disappears, and CJ1's e-projection disappears with CK4's lumping. The count stays 2/2 with 9 exceptions.

### 2.6 Objections and repairs
- **S1 (K6 is pre-empted, and weaker than CK4's form).**
  - K6 lets need move the carried belief by up to ε_N nats per tick in a direction set by the need cost. That is the wishful channel CK4 removes by moment conservation and sign-blindness.
  - Its idea is Poupart and Boutilier's and Thrun et al.'s.
  - **Repair:** adopt CK4's criterion (𝒟 = projection KL + the act's Gibbs regret, with lumping into a moment-matched remainder), cite both precedents, and delete exception 9.
- **S2 (the first item of "new" is over-stated).** Conditioning parameter posteriors on a discrete index is particle learning's and Storvik's. **Repair:** cite them and narrow item 1 of §5.6 to the one-slice IMM-on-parameters coarsening inside the two-stage law, plus the identity that names the index-drop term.
- **m1.** K5(e) should cite timing-channel quantitative information flow beside Awan and Rao. The geometric max-entropy bound is that literature's standard move. **Repair:** one citation.
- **m2.** K4(d)'s example ℓ (intensive log det against the prior) differs from CK4's lived-site MI. CK1's form prices uncertainty in parameters no lived situation reads, which gives curiosity about the irrelevant; it has no proof against avoidance either. **Repair:** take CK4's ℓ. It meets K4(d)(i)–(iii), with (iii) replaced by the sensor cap.
- **m3.** §5.3 should state KLA's state-tracking claim and that the tick reaches it only at beam cost. **Repair:** one row.

---

## 3. CK2: the universal edit test

### 3.1 Strongest form
Every structural move (a tied partial child, or a merge) commits when its tempered predictive beats, by log(ηF/ρ), the **best hindsight fit** of everything that precedes it, within the region the continuing block's own posterior certifies. The rate is one predictable rate shared with the host.

So the test is an e-process under every law for which the preceding structure is the central risk minimiser, including a null that is still learning, the case CCJ1 broke. Its exact identity "universal = CJ2's statistic − realised regret" shows that the two repairs on record are one.

Her own act is tested first only on what her draw identifies. On CJ5's kernel a change commits as "the total effect of my command changed", unattributed. Merges are tested against "distinct by at least the line", so they are linear-time. One lever κ_er keeps erase-or-overlay open.

### 3.2 Prior work
- **Generalized universal inference** (record confirmed; CK2 read the text). (U) is its online form, as CK2 says.
- **Lemma U0** (an η-mix of densities stays an e-variable under the central condition) is the exponential stochastic inequality of the fast-rates literature: van Erven, Grünwald, Mehta, Reid and Williamson, JMLR 2015, who show the central condition and mixability-type conditions are two faces of one property; Grünwald and Mehta 2020 (prior reading). CK2 cites Grünwald–Mehta only as a "from prior reading" source. U0 should be labelled as theirs in substance.
- **The confidence-set nuisance** is Berger and Boos, as CK2 says. Universal inference per start is an e-detector (Shin, Ramdas and Rinaldo, record), as CK2 says.
- **The merge margin** "distinct by at least the line" is an **interval (minimum-effect) null**, the classical device for testing that a nested reduction is approximately valid (Hodges and Lehmann 1954; equivalence testing, Schuirmann 1987; prior reading). Its e-process form is CK2's placement, not a new kind of test.
- **The precedence restricted to the instrument-identified image with an ambiguous group** has no precedent I could find. The comparator account and Iso-Dream (cited) attribute everything one way or the other.

### 3.3 What survives
- precedence on the identified image, with γ_amb of CJ5's exact dimension;
- the identity U1 as a statement about the line's repairs;
- the confidence-set line at n_eff;
- the merge test as a placement;
- κ_er.

### 3.4 Expressivity
This is the line's one function-class gain carried forward (tied partial variants), now with **one representational addition**: a regime may differ in "the total effect of her command along U ∩ V" without saying whose coefficient changed. No standard operation represents a fact as explicitly unattributed. Attention, SSMs, memory networks and active inference's model reduction would each write such a change into a definite parameter.

### 3.5 One operation?
R2 is CK2's one rule, and it adds 0 kinds; the join stays 2/2. κ_er's trigger is switch-conditional.

With CK5 (stretches kept verbatim), κ_er must reach stretches too (m2). Otherwise the store can re-derive any erased version and the lever is moot.

### 3.6 Objections and repairs
- **S1 (join contradiction: which misfit functional sets the test's rate).**
  - CK2 reads η_s from "the one misfit block" as the host's tempering, which CK3 defines as 1/φ, the long-run variance.
  - CK2's own Prop. U3 shows the central rate is set by the **one-step** sub-Gaussian proxy. CK3's M1 shows φ < σ² when errors alternate. Then 1/φ > 1/σ², and the rate CK2 reads violates its own validity condition.
  - **Repair:** λ_s = w_s·min(1, s²/σ²_{ψ₂}), read from CK3's one-step functional, inflated by a tail factor where the block's innovation family is heavier than Gaussian. The posterior keeps 1/φ. CK3's D̄ is then unnecessary, because the universal denominator covers misfit through the central condition. "One rate" becomes "one block, two functionals", which is CK3's point.
- **S2 (several "new" items are placements of standard tools).**
  - Items 2 (the rate as the host's tempering, with U0) and 4 (the merge margin) rest on known results: the ESI/central-condition equivalence, and interval nulls.
  - **Repair:** cite van Erven et al. 2015 at U0 and Hodges–Lehmann/equivalence testing at U6. List them under "placement", keeping items 3 and 6 as new and items 1 and 5 as new statements about this host.
- **m1.** Under drift, C_a's coverage is Bayesian and charged per window (exception 4). The frequentist guarantee U2 then mixes a frequentist e-process with a Bayesian coverage term. **Repair:** state U2's second term as "posterior non-coverage under the host's model", not as a probability under Q.
- **m2.** κ_er versus CK5's verbatim store (above). **Repair:** one lever κ_er over block records and stored stretches. A stretch's erasure is priced by the nats it carries beyond the laws (CK5 R4), and is recorded or allowed by the same threshold.
- **m3.** Gershman et al. 2017 also have a retrieval-dependent update (rumination iterations), which CK2 notes. Their model also lets a single trial's assignment be revised later only through new evidence, not retrospectively; CK2's per-start cells do revise retrospectively. That is one more difference worth one line.

---

## 4. CK3: one misfit spectrum

### 4.1 Strongest form
How far her model's whitened moments depart from the world's is one learned spectral measure per misfit class: a continuous AR density plus an atom at zero. Three functionals of it are the line's three currencies:
- its density at zero tempers every block (η = 1/φ);
- its one-step variance sets the test's temper and a closed-form Rényi margin, finite exactly when η_test < 1/σ²;
- its atom is a persistent bias whose lifelong cap holds because the bias is one block.

Every block's write is CJ5's two-group loss with this block as the bias prior. A target type χ_b selects SafeBayes-type tempering (χ = 0) or coarsening (χ = 1). The atom is learnable only from her own exogenous acts.

### 4.2 Prior work
- **Miller and Dunson (text).** ζ_n = (1/n)/(1/n + 1/α). They also write that the precision is of order 1/(1/n + 1/α) = nζ_n, and that ζ_n ≈ α/n for n ≫ α. **The cap is theirs, stated.**
- **The objects differ.** Their α parameterises an exponential prior on the radius of a **relative-entropy neighbourhood** of the empirical distribution: a nonparametric coarsening. CK3's τ² is the variance of a **parametric persistent bias** in a moment. M2(b) is an identity of effective-sample-size curves, not of models.
- **M6 and the cap: Kennedy–O'Hagan model discrepancy** (JRSS B 2001; prior reading).
  - A simulator's persistent discrepancy is confounded with its calibration parameters, and only priors on the discrepancy or other data separate them. Brynjarsdóttir and O'Hagan 2014 (record) show that ignoring it gives biased, over-confident parameters.
  - In econometrics, δ_b is the **Durbin–Wu–Hausman contrast** between an efficient estimator (the model score) and a consistent one (the instrument).
  - Pooling τ² across blocks is a random-effects variance component, as CK3's REML step says.
  - So M6's content is known in each field. What is new is the agent's version: "the only exogenous reference she owns is her own draw", which comes from CJ4 and CJ5.
- **(V)** = nφ + n²τ² is the design effect, as CK3 says (Kish). The **target type** choosing between the two regimes per block, by whether the act reads the block as a cause, has no precedent I found.
- **The finiteness condition** η_test < 1/σ² is the standard positivity condition of the Gaussian Rényi divergence (van Erven and Harremoës; Gil et al.), read as a constraint on the test's temper. The reading is new; the algebra is not.

### 4.3 What survives
- three functionals of one measure, with the reason the test needs the one-step functional and the posterior the long-run one (M1's reading);
- the target type selecting tempering or coarsening per block;
- misfit as an editable coordinate group that precedes content edits;
- the channel-group lift that makes temperature classes derived rather than chosen.

### 4.4 Expressivity
CK3 adds no dynamics. It adds a **state of trust in her own model** with three separately learned parts, which changes:
- how fast every block learns;
- how readily structure commits;
- how sure she can become on causal directions she cannot check.

No standard operation carries a learned estimate of its own misspecification. Precision-weighting in predictive coding and KDN's reliability weighting are the χ = 0, φ = 1 case, as CK3 says.

### 4.5 One operation?
Yes: 0 rules and 0 kinds added (a block of the family plus prequential sites in the store). The join stays 2/2.

### 4.6 Objections and repairs
- **S1 (Miller–Dunson misread on one point; identification over-stated).** "That nζ_n → α is my derivation … they do not state it" is wrong: they state ζ_n ≈ α/n. M2(b)'s "is Miller and Dunson's coarsened-posterior power" identifies a curve, not a model. **Repair:** credit them with the cap. Restate M2(b) as "the same effective-sample-size curve, from a parametric persistent bias instead of a KL neighbourhood". Keep the per-block target type as the new part.
- **S2 (M6 and the cap are the model-discrepancy and Hausman literature).** **Repair:**
  - cite Kennedy and O'Hagan 2001 and Brynjarsdóttir and O'Hagan 2014 beside (M*) and M6;
  - cite the Durbin–Wu–Hausman contrast beside §2.2;
  - narrow item 4 of §6's "new" to "inside an agent, the over-identifying reference is its own draw, so trust in its model where unchecked is earned by acting where checked".
- **m1.** Join contradiction with CK2 on D̄ (see CK2 S1). **Repair:** keep the one-step functional and drop D̄ in favour of CK2's universal denominator. M5's per-cell freeze is then unnecessary, since CK2's maximum takes predictable per-tick rates (its Lemma U0′).
- **m2.** The atom-as-Wold-deterministic-part reading should cite Herglotz/Wold. A misfit with memory longer than her horizon behaving as an atom is the classical long-memory caveat in long-run variance estimation. **Repair:** one citation.
- **m3.** Yu and Dayan's expected/unexpected uncertainty is the right neighbour. Neuromodulatory accounts tie unexpected uncertainty to a separately learned signal, which is CK3's split between R and 𝔪. **Repair:** state that this is an analogy, not a prediction.

---

## 5. CK4: need sets the resolution; information load as a body coordinate

### 5.1 Strongest form
Inside the one tick, the projection's free choices (beam, merges, covariance rank, index conditioning, replay order, retention) minimise the regret of the tick's two decisions: the forecast under log loss, plus the act's Gibbs regret. Both are Lacoste-Julien et al.'s d_L.

Every choice is a sub-family containing the same coarse statistics, and the m-projection conserves them. So need never moves a coarse mean, covariance, configuration marginal or block moment, and the fine selection is sign-blind.

Information load is the conditional MI between parameters and the next observation, averaged over lived situations read from sites. It is an innate body coordinate:
- capped by sensor capacity;
- monotone under learning;
- read at frozen occupancy, so avoidance cannot lower it (no dark room);
- gated by the present deficit like every coordinate.

So curiosity is exactly zero at satiation, and the weight on information becomes a derived rate.

### 5.2 Prior work
- **Decision-directed approximation** (§1, finding 2):
  - Poupart and Boutilier 2000 choose among projection schemes onto factored families by the expected utility loss they cause (record);
  - Thrun, Langford and Verma 2001 allocate particles by the cost of losing track of a hypothesis, with the cost from an MDP value function (record);
  - Lacoste-Julien et al. 2011 (text) give the general criterion.

  CK4 cites the third and rational inattention, not the first two, which are the closest in **filtering**.
- **Moment-matched lumping of a mixture tail** is Gaussian-mixture reduction (Salmond 1990; Runnalls 2007; prior reading).
- **Curiosity as a satiable drive:**
  - Berlyne's drive theory of curiosity (1950s) and Loewenstein's information-gap account (1994), in which curiosity is aversive and satiated by information;
  - Kismet's homeostatic stimulation drive (Breazeal 2003; prior reading);
  - Oudeyer and Kaplan's typology, which CK4 cites and which already names a homeostatic class of intrinsic motivations.

  So "curiosity as a homeostatic variable" is not new. New is the **quantity** and its three proved properties: the sensor cap (L1), monotonicity under learning (L2), and frozen occupancy closing the dark-room route.
- **BALD and VIME** (cited) define the same MI as an acquisition score.

### 5.3 What survives
- **Moment conservation together with sign-blindness**, as the formal line between need-conditioned attention and wishful belief. Poupart–Boutilier and Thrun et al. both change the carried belief with the decision weighting; neither has a conservation statement.
- the tail identity S3;
- the load's three properties, and κ_I ≡ λ⁰ turned into a derived, state-dependent rate;
- one place for `ache.ages`.

### 5.4 Expressivity
This is the round's most direct answer to the brief's "what the agent needs and expects selects what it perceives, remembers and does": the effective state now depends on content and on need. Against attention, the query is the need's curvature carried by the adjoint, and the keys are the hypotheses' tail differences. Against Mamba, selection is the regret of her own decisions, not a learned function of the input.

Against KLA and KDN, it adds selection that follows need. It does not add a new function class: it changes **which** element of the class is carried under a budget. The brief's low-dimensional ablation is clean here: selection by weight alone lumps a low-mass hypothesis that disagrees about leaving a set region.

### 5.5 One operation?
Yes, if raw-stretch eviction is the projection applied to the store, as CK4 argues. That conflicts with CK5's "erasure only by a priced commit" (finding 1(d)). Unified as the commit, eviction is rule 2. Either way the count stays 2/2, provided there is **one** removal rule.

### 5.6 Objections and repairs
- **S1 (direct precedents uncited).** **Repair:**
  - cite Poupart and Boutilier 2000 and Thrun, Langford and Verma 2001 in §7;
  - narrow item 1 of "new" to "the loss-calibrated projection as the tick's own d_L on its two decisions, with coarse moments conserved, exactly need-free at zero deficit". Item 2 already carries the part neither precedent has.
- **S2 (curiosity as a homeostatic drive is old).** **Repair:**
  - cite Berlyne, Loewenstein 1994 and Breazeal's stimulation drive beside §1;
  - narrow item 4 to the specific load: lived-site MI, the sensor cap, monotonicity, and frozen occupancy against the dark room.
- **m1.** The removal rule for the store (finding 1(d)). **Repair:**
  - removal is CK2's commit on the store index;
  - its price is the nats a stretch carries beyond the laws (CK5 R4);
  - CK4's refinement value π_e decides only the order in which candidates for removal are offered, which is an approximation budget and therefore need-admissible;
  - κ_er is the one lever.
- **m2.** L1 is Shannon's capacity of a power-limited Gaussian channel, which CK4 says. The excess of the check at d = 32–128 over C_o shows the cap holds only for an emission that respects the sensor range. **Repair:** state that this is a constraint on the emission's parameterisation (a squashing output map), not a theorem about any learned emission.
- **m3.** Prop. S5(a), "EP's fixed points do not depend on refinement order", holds for the set of fixed points, not for which one is reached. CK4 names this in S5(d) and §12. The headline "need chooses the order of refinement, not the target" should carry the same qualifier.

---

## 6. CK5: recall by content, and persons as a set

### 6.1 Strongest form
Per head, the fast configuration gains a recall index over stored positions and archived causes:
- a gate draws it, scoring her present belief against stored beliefs by a probability product kernel with a learned tolerance;
- a learned stickiness follows the recalled stretch forward;
- the recalled **innovation** (what her current laws fail to predict there) is added to the predict;
- the next observation scores the recall.

So recall is a sample site of the one term, its posterior a factor of the beam, its five blocks written by the tick. Keys and values are caches that replay refreshes. Storage is window close, erasure the commit. Recall fades exactly as the laws learn what it holds (R4), and it is confined to perception by one typed learning class (R5).

Persons are the same read over level-1 copies of her own term, with injective binding of live port instances. Prop. P says what living with several people identifies about her own direct effect.

### 6.2 Prior work
- **Key = past state, value = what followed:** Lorenz's method of analogues (J. Atmos. Sci. 1969); kernel analog forecasting (Zhao and Giannakis 2016); prior reading.
- **Value = the model's error then:** the analog ensemble (Delle Monache et al., MWR 141, 2013; record). It finds past forecasts that match the current one and uses their verifying observations, which corrects the model by its past errors at look-alike states. This is the closest prior to CK5's innovation value.
- **Follow forward, re-search periodically:** motion matching (Clavet and Büttner, Ubisoft, GDC 2016; record): match the present pose and desired path to a stored frame, play forward from it, re-search every few frames. Video textures (Schödl et al. 2000) and motion graphs (Kovar et al. 2002) are earlier; prior reading.
- **ML:** kNN-LM and Memorizing Transformers (cited); induction heads (cited); episodic control (cited).
- **Hopfield:** Ramsauer et al. (CK5 read the text). Sequence capacity of dense associative memories with asymmetric weights is Chaudhry, Zavatone-Veth, Krotov and Pehlevan, NeurIPS 2023 (record), which CK5 does not cite.
- **Recall fades as the laws learn:** complementary learning systems (cited). Recall values as residuals of a parametric model are also a nonparametric discrepancy term in the Kennedy–O'Hagan sense; see §10, slot CL5.
- **Prop. P** is identification from heterogeneous environments with a shared mechanism: multiple-experiment identification in system identification; invariant causal prediction (Peters, Bühlmann and Meinshausen 2016); prior reading. **The exact count with the direct edge shared and in-edges per set is new to my search**, and so is the reading that a presence set with no other live pins B.
- **Binding:** JPDA and Dirichlet-process identities (cited); identity management in multi-target tracking (prior reading).

### 6.3 What survives
- recall as a categorical factor of the one Bayes step, with a carried, sticky posterior, scored by key and by what follows;
- innovation values under the current laws, so consolidation is a consequence (R4) and the store's erasure price is exact;
- recall confined to perception by a typed class (R5);
- persons as an open set of copies of her own term, bound by content with exclusion;
- Prop. P.

### 6.4 Expressivity, and the gap against attention
See §8 for the round-wide table. The read gives the join, for the first time:
- verbatim one-shot recall of a lived stretch before any law has learned it;
- a reading of which past is being re-entered that persists and follows the past forward (attention has no carried index);
- content matched in her own learned coordinates.

### 6.5 One operation?
Yes: 0 rules, 0 kinds. ι and β are categorical factors. Keys and values are projected caches of the store (CK1's argument for the parameter half). Copy births and stretch erasure are the commit. The join stays 2/2, provided the removal rule is one (finding 1(d)).

### 6.6 Objections and repairs
- **S1 (the capacity claim against Hopfield is not a gain of the read).**
  - Ramsauer et al.'s d is the dimension of one pattern, presented whole and noise-free. A dense associative memory over concatenated L-tick stretches (patterns of dimension dL) is likewise exponential in dL.
  - With noise, (Sep) plus the union bound is maximum-likelihood decoding of one of N codewords over a Gaussian channel. "log N ≲ L·d·½log(1 + s)" is the channel-coding rate, a limit for **every** decoder, Hopfield included.
  - **Repair:** restate R3: "the carried index reaches the channel-coding rate of the cue while accumulating it online at constant per-tick cost, without holding the cue". That is the real advantage over a one-shot dense memory, and it is a property of a forward HMM pass over stored stretches (sequential decoding). Cite Chaudhry et al. 2023 for sequence capacity in Hopfield models.
- **S2 (the read's core pattern has precedents outside ML).** **Repair:**
  - cite Lorenz 1969, Delle Monache et al. 2013 and motion matching in §8.5;
  - narrow item 1 of "new" to the placement: the read as a sample site of the one Bayes step, with a carried posterior, innovation values under the **current** laws (refreshed by replay, hence R4), and the R5 cut. None of the precedents refreshes stored values under a learning model, or derives fading from it.
- **S3 (the gap against attention is narrowed, not closed).**
  - The read has no learned query, key or value maps: the metric Σ_h and a scalar gain γ_h only. What she can match on is whatever her laws' stalks happen to represent.
  - It has no composition within a tick, and by R5 it does not feed learning.
  - **Repair, inside the tick and with no new rule:**
    - make γ_h a matrix block Γ_h (a Gaussian regression on the d-column);
    - make Σ_h⁻¹ low-rank plus diagonal, P_hᵀP_h + D_h (a learned retrieval projection, written by the responsibility-weighted outer products already in §2.4);
    - add a learned key map A_h, so the score is 𝒩(m_J; A_hk_ι, ·) and query and key may differ.

    Each is a conjugate or Gauss–Newton block of class rec. Composition and in-context learning stay open and are named as such (CL slot 2).
- **m1.** The release statement (§6.3) uses CCJ1's quantile-at-seed form. CK1 K5 releases one integer per tick. **Repair:** adopt CK1's.
- **m2.** The comparison with KLA omits its stated state-tracking ability (record). **Repair:** one row. A compressing parallel filter that tracks group states is what the read does not replace.
- **m3.** Prop. P's frame should cite multi-environment identification (ICP; multiple-experiment system identification) beside Legat and Hendrickx. **Repair:** one citation; the count stays new.

---

## 7. CK6: forgetting proved for the run

### 7.1 Strongest form
The only stored forgetting is the variance-only relaxation. The interaction that Dobrushin's comparison needs inside a tick is the **smoothed** one. CK6 bounds it by an exact cross-ratio lemma with evidence-tilted total-variation coefficients (Lemma X). Applied backward, Lemma X gives a recursion (Theorem S) whose dwell fixed point is L^em/(1 − TT′). That **refutes** CJ6's O(L^em) conjecture: the factor is the joint survival time of a displacement, 3–150 in the checks.

Theorem F then holds unconditionally, and its honest eight-head reading is much stricter than CJ6 claimed. A good-set form (F′) needs no interaction bound. The run's own errors (projection, linearisation, clip, commits) propagate by one vector inequality whose parameter diagonal is the learned drift rate.

### 7.2 Prior work
- Rebeschini and van Handel separate time from space (quoted correctly). The M-matrix test is Araki's (record confirmed) and Šiljak's.
- The tilted-TV cross-ratio bound is elementary. Its relatives:
  - Birkhoff's contraction (tilt-invariant, so blind to evidence, as CK6 notes);
  - Dobrushin coefficients of backward smoothing kernels, standard in filter-stability proofs (Douc, Moulines and coauthors; prior reading);
  - disagreement percolation (cited).

  I did not find Lemma X in this form. Its tightness check is convincing.
- Theorem R is the Del Moral–Guionnet / Boyen–Koller telescoping, as CK6 says. Theorem F′ is Dobrushin's comparison with a bad-set defect, a standard coupling device; its singleton end is a clean statement for this host.

### 7.3 What survives
- Lemma X;
- Theorem S with the refutation and the true factor;
- the reading that the value of carrying an index for a block is I(J; θ_b)/(hq_b), a **computed** criterion that can choose CK1's parent menus π(b).

### 7.4 Expressivity
CK6 adds no function class. It changes what the join can **claim**, and in one place the change is against the join's own expressivity. Multi-head richness comes from heads that share coordinates (attention's heads read the same residual stream freely). In the sticky regime the per-head stability statement then holds only for near-orthogonal emissions. The join's stability guarantee and its multi-head expressivity pull apart.

### 7.5 One operation?
Yes: reads only; 0 rules, 0 kinds. The join stays 2/2.

### 7.6 Objections and repairs
- **S1 (the stability guarantee does not cover the expressive regime).** With heads sharing coordinates (|cos θ| ≳ 0.01–0.1 in the sticky regime), the statement falls back to computed blocks, whose rates are slow, or to F′, whose defect is additive. That is the regime where the join is meant to outdo a set of independent clocks. **Repair:**
  - state the joint guarantee as the **block** statement by default, with the partition computed from (S1)–(S3), and the per-head form as its orthogonal special case;
  - offer Theorem S's I(J; θ_b)/(hq_b) and the blocks' L* as reads that the emission's learning may be regularised toward (a prior on emission geometry, an innate structural choice to be argued), not as a gate.
- **m1.** Lemma X should be placed beside the Dobrushin coefficients of backward kernels used in filter stability (Douc et al.), not only beside Birkhoff. **Repair:** one sentence.
- **m2.** §11 says that no standard operation "states a joint contraction whose cross term includes the future". That is true of sequence layers. Smoothing-stability results for HMMs (Douc et al.; Del Moral's forward–backward analyses) do bound smoothed quantities, though not the in-tick cross-head interaction. **Repair:** narrow to "the in-tick, cross-component interaction".
- **m3.** n_eff here (Λ⁰/I + 1/(hq)) and CK2's ((Λ − Λ⁰)/I) differ by Λ⁰/I. **Repair:** one definition across the join (CK2's, which counts lived information only).

---

## 8. Expressivity of the round against the standard operations, and whether the join closes the gap against attention

| Operation | What the joined round adds that it cannot do | What it does that the join cannot |
|---|---|---|
| **Softmax attention** | a carried, sticky posterior over **which** stored stretch is being re-entered, followed forward (CK5); recall values that fade as the laws learn (R4); a query that is exactly zero at satiation and keys that are decision-relevant tail differences (CK4); need-selected resolution with coarse moments conserved (CK4); an unattributed representation where no evidence can attribute (CK2) | **learned query, key and value maps** (the read has a metric and a gain only; S3 repair); **composition** of several reads in one step and multi-hop retrieval; recall that feeds learning (in-context learning; R5 cuts it); parallel training at scale |
| **Probabilistic attention** (Gabbur et al.) | switching dynamics and a carried index between steps; identity keys that adapt and episode keys that do not; exclusion over live instances | EM over a whole token set in one layer |
| **Linear attention, DeltaNet, Gated DeltaNet, MesaNet** | discrete entries retrieved by a mixture posterior, so N can exceed the key dimension without superposition interference; values as law residuals | chunked parallel scans; deep stacks |
| **Kalman Linear Attention, Kalman Delta Networks** | switching over laws with parameter posteriors conditioned per index (CK1); a learned estimate of its own misspecification setting learning rates, test rates and caps (CK3); verbatim recall (CK5) | parallel information-form scans at 1B scale; **KLA's claimed group-state tracking at constant cost** |
| **S4, Mamba** | a condition step; a test-based structural commit valid under a learning null (CK2); forgetting proved for the run (CK6) | HiPPO long memory at fixed cost; hardware scans |
| **NTM, DNC, memory networks** | addressing as a carried posterior; erasure priced by what an entry carries beyond the laws (R4) | differentiable read/write programs with learned addressing |
| **Modern Hopfield** | online accumulation of the cue at constant cost, reaching the channel-coding rate (CK5 R3, restated) | one-shot completion of a static pattern; dense parallel updates |
| **Predictive coding** | precision never moved by need (CK4); misfit kept apart from model noise (CK3) | a local neural implementation |
| **Active inference** | epistemic value as a capped, gated, dark-room-free body coordinate (CK4); recall inside the same Bayes step, with a typed cut (CK5) | one variational principle; deep policy trees |
| **Each field's own standard operation** | statistics: GUI with precedence and an ambiguous group (CK2); robust Bayes: one misfit spectrum with a target type (CK3); decision-directed filtering with conservation (CK4); analog forecasting inside a learning filter (CK5); statistical mechanics: a smoothed interaction recursion (CK6); quantitative information flow: one integer released per tick (CK1) | each field's tools at scale, and their sharper constants |

**Does the join now close the gap against attention?** In part.
- **The gap CCJ2 named is closed:** the join now has a content-addressed, verbatim read of its store, defined once as a sample site of the one tick, with no new rule. It is richer than attention's read on two axes: the reading persists and follows the past forward, and uncertainty sits in every score.
- **Not closed: what makes attention a general computation.**
  - **Learned retrieval maps.** These are repairable inside the tick (CK5 S3).
  - **Composition.** Several reads combined within one step, and reads of reads, are what induction and in-context learning rest on. The join can chain reads only across ticks. This is a widening question, CL slot 2.
  - **Learning from what is recalled.** R5 cuts this on purpose, for a stated reason (mutual explanation starves the laws). A version that lets recall teach the laws through replay only, never through the live read, would keep R5's protection. That is a design question for CL, not a defect.

---

## 9. Joins and special cases

### 9.1 How the six join
- **CK1 is the host.** CK4's resolution rule replaces K6. CK4's ℓ replaces K4(d)'s example. CK1's release (K5) is adopted by CK5.
- **CK2 is rule 2.** Its rate reads CK3's **one-step** functional; its universal denominator replaces CK3's D̄. Its commit also removes store entries (CK5 §4), with κ_er as the one lever over block records and stretches.
- **CK3 is one block of CK1's family**, plus prequential sites in the store. (M*) is the form of every block's write. CK5's recall blocks and copies take it like any block.
- **CK4 is the projection's argmin and one innate coordinate.** Its store eviction becomes the order in which candidates for the commit's removal are offered.
- **CK5 adds two categorical factors** (ι, β) to the fast configuration, five blocks per head, and a copy index on sites. Its I(ι; θ) and I(β; θ) are terms of CK1's identity, and CK6's I(J; θ_b)/(hq_b) read says whether to carry them.
- **CK6 is a read of the whole.** Its parameter diagonal reads CK1's K3, which CK3 and CK5 share.

### 9.2 Special cases
- CK1's K3 and CK6 §2 are the same predict. CK1 adds the (·)₊ guard, which CK6 should adopt.
- CK3's (M*) at χ = 0 with no group 1 is CJ1's learning copy at η = 1/φ. At φ ≡ 1 it is KDN's precision-weighted write for one Gaussian block.
- CK2 at α_C = 0, η = 1, one cause and full births is R-BOCPD's restart ratio minus the forecaster's realised regret (CK2's own reading).
- CK5's gate in the one-tick, point-belief, equal-norm limit is softmax attention (R2). With identity keys adapted, it is Gabbur et al.'s eq. (18).
- CK1's K6 at ε_N = 0 is CK4's (R) without the act term and without conservation, i.e. evidence-only allocation.
- CK5's Prop. P with one copy is CJ5's J1(a).

### 9.3 Unity count, per design, with the join

| Design | Rules added | Kinds added | Join with it (after the repairs of §1 finding 1) |
|---|---|---|---|
| CK1 | — (is the host: tick + commit) | — | 2 rules, 2 kinds (9 exceptions once CK4's rule replaces K6 and lumping replaces renormalised pruning) |
| CK2 | rule 2 itself; κ_er's record-on-erase is switch-conditional inside it | 0 | 2 / 2 |
| CK3 | 0 (𝔪's AR and IG steps are conjugate writes of the tick) | 0 (a block; prequential sites in the store) | 2 / 2 |
| CK4 | 0 if eviction is the projection of the store, or the order inside the commit's removal (repair) | 0 (ℓ is a read) | 2 / 2; **3 / 2 if eviction and CK5's priced erasure are both kept as separate writes** |
| CK5 | 0 (the read is a sample site; blocks of the tick; storage at window close; erasure and copy births by the commit) | 0 (ι, β factors; keys and values are caches of the store) | 2 / 2 |
| CK6 | 0 (reads) | 0 | 2 / 2 |

**The join with all six: 2 write rules (the tick; the priced commit, which also removes store entries) and 2 kinds of state (a point of CK1's 𝒬⁺; the store).**

---

## 10. Picks, strongest operations, and slots for round CL

**Most original: CK6.**
- Lemma X and Theorem S are a new, proved statement: the smoothed in-tick interaction of a floored, sticky factorial HMM obeys a recursion whose factor is the joint survival time of a displacement, 1/(1 − TT′). It sits in the regime Rebeschini and van Handel's theorem excludes.
- It **refutes** a conjecture the line carried, and turns the eight-head headline into an honest one. Everything else in the round is a placement of known tools, however well chosen. This is a result.
- Runner-up: CK5's Prop. P (what presence sets identify about her direct effect), a new identification count.

**Boldest: CK5.**
- It puts a nonparametric, verbatim, growing memory and an open set of persons into the one tick with **no** new rule. It derives consolidation from the definition of the value.
- It stakes the line's standing gap against attention on one sample site. If keys in a drifting latent (its weakest point) fail, recall degrades at exactly the place the line most needs it.
- Runner-up: CK4, which makes curiosity a body coordinate and need the allocator of the whole state's resolution.

**Strongest operations.**
- **(a) The join as CK1 writes it**, with CK4's resolution rule, CK5's read and CK2's commit reading CK3's one-step functional. This is the one operation.
- **(b) CK4's conservation-plus-sign-blindness rule.** It is the first formal statement in the line of how need may select what she perceives and keeps without biasing what she believes.
- **(c) CK5's read**, with learned retrieval maps added (S3 repair).

**Proposed CL slots (six; a widening round).** Four start from fields or viewpoints not used so far: CL2 vector-symbolic binding, CL3 rate–distortion theory, CL4 developmental contingency analysis, CL5 uncertainty quantification of computer models. No experiments.

| Slot | Field / viewpoint | Content |
|---|---|---|
| **CL1: the join reconciled (deepening)** | the line | CK1's host with the five repairs of §1 finding 1: CK4's resolution rule and ℓ; CK2's rate from CK3's one-step functional, with D̄ retired; one removal rule for the store (the commit, κ_er over records and stretches, CK4's value as offer order); CK1's release for CK5; one n_eff. The final count and exceptions. Cite Poupart–Boutilier, Thrun et al., particle learning, Kennedy–O'Hagan |
| **CL2: compositional reads** | **vector-symbolic architectures and tensor-product binding** (Plate's holographic reduced representations; Smolensky's tensor products; Kanerva) | The read CK5 cannot do: joining pieces of two stored stretches within one tick, role–filler structure in keys and values, and reads of reads. What a binding/unbinding algebra over her latent would add to the one tick's read, at what cost to the count; compared with multi-head and multi-layer attention and induction circuits |
| **CL3: the state's budget as a rate–distortion problem** | **rate–distortion theory with decision distortion** (Shannon; rate–distortion with side information, Wyner–Ziv; Sims's rational inattention read as a channel) | CK4's resolution budget and CK5's store size as one rate constraint whose distortion is the tick's two regrets; what the optimal carried family looks like as a function of the rate; whether forgetting (CK6) is the rate constraint's dual; a capacity law for her state in nats per tick |
| **CL4: what an infant can learn about self and other from contingency** | **developmental psychology: contingency analysis** (Watson's contingency detection; Gergely and Watson's self/other contingency; core-knowledge accounts) | CJ5/CK2/CK5's split between her own effect and its effect through others, read from the developmental viewpoint: which innate structure the operation needs at birth, and which order of learning (self before other; presence sets, Prop. P) follows from the equations; on paper, no simulation |
| **CL5: misfit and recall as one discrepancy** | **uncertainty quantification of computer models** (Kennedy–O'Hagan discrepancy; identifiability of calibration, Plumlee 2017; Brynjarsdóttir–O'Hagan) | CK3's persistent bias and CK5's recalled innovations are both "what her model fails to predict". Whether one discrepancy object over her latent (parametric atom plus nonparametric stored residuals) holds both, with Kennedy–O'Hagan's identifiability results deciding what her own draw can separate |
| **CL6: stability of the joined run with need-chosen resolution and recall (deepening)** | the line (filter stability) | CK4's weakest point (need-chosen fine structure compounding across ticks) and CK5's recall loops (the rich-get-richer Pólya prior), bounded with CK6's Theorem R and blocks: whether undirected per-tick selection stays undirected in accumulation, and how long a recalled stretch can dominate |

If only three run: CL1, CL2 and CL5. They give the reconciled operation, the remaining expressive gap against attention, and one object for what her model does not know.

---

## 11. Sources checked this round

**Text** (passages read):
- Miller and Dunson, *Robust Bayesian inference via coarsening*, JASA 114, 2019, arXiv 1506.06101: §3 around (3.4), including "ζ_n ≈ α/n when n ≫ α" and "precision … of order 1/(1/n + 1/α) = nζ_n".
- Lacoste-Julien, Huszár and Ghahramani, AISTATS 2011, PMLR 15: eq. (5), the KL special case, the q3 discussion.
- Schaul, Quan, Antonoglou and Silver, *Prioritized Experience Replay*, arXiv 1511.05952: the IS-weight passage.

**Records** (abstract or search summary):
- Dey, Martin and Williams, arXiv 2402.00202.
- Awan and Rao, arXiv 2108.00965 / JMLR 24.
- Shaj et al., *Kalman Linear Attention*, arXiv 2602.10743, PMLR 306 (ICML 2026).
- Bui, Huang and Ying, *Kalman Delta Networks*, arXiv 2609.07816.
- Araki, JMAA 52(2):309–321, 1975.
- Mattar and Daw, Nat. Neurosci. 21, 2018.
- Poupart and Boutilier, *Value-directed belief state approximation for POMDPs*, UAI 2000.
- Thrun, Langford and Verma, *Risk sensitive particle filters*, NIPS 14 (2001).
- Delle Monache et al., *Probabilistic weather prediction with an analog ensemble*, MWR 141:3498–3516, 2013.
- Clavet, *Motion Matching and the Road to Next-Gen Animation*, GDC 2016.
- Chaudhry, Zavatone-Veth, Krotov and Pehlevan, *Long sequence Hopfield memory*, NeurIPS 2023, arXiv 2306.04532.
- Brynjarsdóttir and O'Hagan, *Inverse Problems* 30:114007, 2014.
- Shin, Ramdas and Rinaldo, *E-detectors*, arXiv 2203.03532.
- Lones, Lewis and Cañamero (Frontiers 2016) on homeostatic novelty-seeking, as context for curiosity-as-drive.

**Prior reading, not re-checked:**
- inference and identification: Storvik 2002; Carvalho, Johannes, Lopes and Polson 2010; Magill 1965; Maybeck; Kennedy and O'Hagan 2001; Plumlee 2017; Durbin–Wu–Hausman;
- testing and learning theory: van Erven, Grünwald, Mehta, Reid and Williamson 2015; Hodges and Lehmann 1954; Schuirmann 1987;
- information flow: Köpf and Basin 2007; Köpf and Smith 2010;
- curiosity: Berlyne; Loewenstein 1994; Breazeal 2003;
- mixtures and analogues: Salmond 1990; Runnalls 2007; Lorenz 1969; Zhao and Giannakis 2016; Schödl et al. 2000; Kovar et al. 2002;
- causality and filter stability: Peters, Bühlmann and Meinshausen 2016; Douc et al.; Del Moral and Guionnet 2001;
- slot CL2's sources: Plate; Smolensky; Kanerva; Watson; Gergely and Watson; Wyner and Ziv.

---

## 12. For the operator

- **No operator switch is decided** in this file.
  - Context only: CK5 places `bond.any` at whether the social coordinate is one or per copy.
  - CK2 and CK5 both bear on the erasing-or-overlaying question. With stretches kept verbatim the question needs one lever over both block records and stretches, or it is answered "overlay" by the store.
- **Facts the operator should know:**
  - The joined operation still has **two write rules and two kinds of state** with all six designs, once five new small contradictions between designs are settled (§1).
  - The line's standing gap against attention is now closed for **recall by content** (a verbatim, persistent read of what she lived, defined once). It is not closed for **composition**: combining several recalled pieces in one step, which is what makes attention a general computation. That is proposed for round CL.
  - Two ideas the line had treated as new have older precedents: "decision value chooses the approximation, not the belief" (robotics and POMDP work, 2000–2001), and "recall the past state that resembles the present and use what followed" (weather forecasting, game animation). What remains new is narrower and is listed per design.
- **Repository hygiene.** I wrote only this file. Scratch is in /tmp/claude-0/cck2/ (three fetched papers' extracted texts). Nothing was committed or pushed.
