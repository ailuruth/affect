# Critic CCM2 on round CM: originality against prior work, and expressivity

Critic CCM2, round CM (deepening), 2026-12-14. My angle (00-brief.md, Critique table): originality against prior work, read in the original. For each design I ask:
- what is genuinely new;
- which claims must be narrowed or cited;
- how expressive the operation is against attention, SSMs, delta-rule and Kalman memories, Hopfield networks, memory networks, predictive coding and active inference, and the source field's own standard operation.

The main thread is unity: one operation, defined once, at 2 write rules and 2 kinds of state.

**Read first, as the brief binds:** round CM's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); the summary, Report 88 and the open-questions list of report.md; CM1–CM6 in full; critic-CCL2.md in full and critic-CCL1.md and critic-CCL3.md where designers cite them.

**Method.** I checked the prior-work claims the brief names, and I searched for work that pre-empts each claimed novelty. Source status is marked three ways:
- **"text"**: I read the passage itself this round;
- **"record"**: a bibliographic record, abstract or search summary only;
- **"prior reading"**: not re-checked this round.

One PDF (Lieder, Griffiths and Hsu, the utility-weighted sampling paper) was converted to text in /tmp/claude-0/ccm2/uws/ so that its estimator could be searched. Nothing was downloaded into the repository, and no experiment, simulation or check was run. This file is the only file written.

**Grades.**
- **Fatal:** no repair keeps the core.
- **Serious (S):** one of three things holds. A claimed novelty or a load-bearing statement is pre-empted or misread. Or two designs contradict each other. Or a reading changes what the design delivers. In each case a claim must be narrowed, cited or restated.
- **Minor (m):** a missing citation or a framing to correct, with no effect on the core.

---

## 1. Summary

| | CM1 join by proper scores | CM2 need chooses the channel | CM3 reads learned by contrast | CM4 reciprocal tick, closed loop | CM5 one reference design | CM6 affect as reads |
|---|---|---|---|---|---|---|
| Fatal | none | none | none | none | none | none |
| Serious / minor | 2 / 4 | 3 / 2 | 2 / 4 | 2 / 3 | 2 / 4 | 2 / 4 |
| Closest prior found | **Guo and Ljung 1995** (tracking algorithms stable under excitation conditions; record); Bittanti, Bolzern and Campi 1990 (RLS with incomplete excitation; prior reading); **Masreliez and Martin 1977** (robustified Kalman filter with a bounded influence function; record); **Shao, Jacob, Ding and Tarokh 2019** and Dawid–Musio 2015 (prequential Hyvärinen model comparison, consistent under misspecification; record); **Parry, Dawid and Lauritzen 2012; Dawid, Lauritzen and Parry 2012** (proper local scoring rules on ℝ and on discrete spaces; record); Choe–Ramdas 2024; Kennedy–O'Hagan 2001 | **Lieder, Griffiths and Hsu 2018** (utility-weighted sampling: outcomes simulated from q̃ ∝ p·\|Δu − Δū\| and corrected by importance weights; applied to recall and availability; **text**); Kahn–Marshall; Howard 1966 (value of information is zero where no decision changes; prior reading); Brunnermeier and Parker 2005 (optimal expectations: belief distortion gives first-order gains at second-order cost; record); IB for agents (Polani et al.; van Dijk and Polani; prior reading); Sims; Arumugam–Van Roy | **Fisher's identity / Louis 1982 / Lange 1995** (posterior-minus-prior responsibility is the marginal-likelihood score); latent-alignment attention trained by marginal likelihood (Deng et al. 2018; prior reading); **Linderman et al. 2017** recurrent switching LDS and Sontag 1981 piecewise-affine hybrids (record); mixtures of experts; Hubbard–Stratonovich and transfer matrices; Minka's EP; prioritized sweeping (Moore–Atkeson 1993); Sanford–Hsu–Telgarsky 2024 (record); Olsson et al. 2022 | **Rosen 1965** (weighted diagonal strict concavity gives global convergence of the weighted gradient system; record); Arrow–McManus 1958, Cross 1978 and Kaszkurewicz–Bhaya 2000 (diagonal and block-diagonal stability imply D-stability; prior reading); Fiez–Ratliff 2021, Chasnov et al. 2019; **Selten 1975 trembles**, Fudenberg–Kreps 1993 and Esponda–Pouzo perturbed games; closed-loop identification with an external dither (Ljung 1999; Söderström–Stoica); Dhawale, Smith and Ölveczky 2017 and Wu et al. 2014 (motor noise as exploration); Camerer–Ho–Chong, LOLA, Nikolaidis et al. | **Movellan 2005** (an infomax controller that detects social contingency on a robot, after Watson's infant work; record) and Butko–Movellan 2010; **challenge–response liveness detection** in face biometrics (a recording cannot answer a fresh random prompt; record); Shimodaira 2000 and Sugiyama 2006 (covariate shift); Nehaniv–Dautenhahn and Heyes on the correspondence problem; Boucenna et al. 2014, 2016; Breazeal et al. 2005; Stoytchev 2011; Gold–Scassellati 2009 | **Carver and Scheier 1990** (affect as the rate of discrepancy reduction against a reference rate; record); **Keramati–Gutkin 2014** (reward = drive reduction); **Van de Cruys 2017**, Kiverstein et al. 2019 (valence as the rate of error reduction; record); **Hesp et al. 2021** (AC = (π − π̄)·G_π, updating a stored precision β̄; **text**); Joffily–Coricelli 2013 (record); **Itti–Baldi 2005/2009** (Bayesian surprise as KL of posterior from prior; record); Yu–Dayan 2005; **Pattisapu et al. 2024** (circumplex from expected free energy: valence as utility minus expected utility, arousal as posterior entropy; record); Kuppens et al. 2013 (record); Todorov 2009, Kappen 2005, Ortega–Braun 2013 (KL-control free energy) |
| What survives as new | bounded proper-score bets inside a precedence grammar with typed scores and a confidence-set nuisance; the weight read from a score-matching tilt of her own mixture predictive under an IMQ envelope; the separation "run bounded in closed loop, target's stability joint"; one allocation with one lever over every store exit | open needs as **present-gated** relevance variables (a location-free need metric); P2 equal latency for hope and dread through the update map; first-moment neutrality as one line across sensor, store, lumping and imagination; an amortised, learned need shift of a **composed** read with exact (not self-normalised) chain weights; the keepable load (ι) | the correction itself (CL1's site lacked −E_g∇log ĝ); pieces of the read **shared with the world model's regimes**, so nonlinearity is priced once by the commit; exact pairwise hop credit by a transfer form placed as the beam's proposal; recall ordering EP refinement, counted once; the induction-head correction (one hop already is one, because adjacency is structural) | (adapt) in a comparison null (from CL4, kept); the other's learning fed by her own self-view sample with expected features; the Berk–Nash self-term S as misfit × policy covariance, with the dangerous ratio at e = 1 − s; the loop factorised through D_mπ and so gated by need; the floor's draw typed as tape so the habit's fixed point is unmoved | one design reused for the self-model, the read's prior and the population bridge; post-stratification as the K4-admissible form of covariate-shift weighting; product-only identifiability with faithful imitation as a degenerate prior; reading (i)'s backward-moment porosity and the estimand clause; identity as a term of the binding's predictive among several copies | **(ATTR)**: valence attributed exactly to evidence sites, persons and causes along the Bayes step's own tempering path; **(ENV)**: evidential valence bounded by stakes × arousal, so the V flattens at satiation; the outcome/coping split as the Jensen gap of the soft value; constructionist in use but not in formation; theories mapped to separable reads |

### Round-wide findings

1. **The join stays at 2 write rules and 2 kinds of state with every CM design** (§9.3). It also stays there with all six together, once five contradictions between the designs are settled. Each contradiction has a repair (§9.1):
   - **(a) the level term.** CM2's location-free (D°) replaces (R*) on lumping. But (R*)'s level term ½(Δℱ)² is exactly what CM6's Prop. V1(c) uses to keep the felt level undistorted.
   - **(b) the living target.** CM1 keeps CL6's exact living target. CM2 lets a need-chosen sensor set its precision.
   - **(c) need in imagination.** CM2 shifts the query with exact likelihood-ratio weights. CM3 §9 places a sign-blind sharpening of the metric with no weights, which changes the imagined expectation.
   - **(d) exits from the store.** CM1 settles every exit inside rule 1. CM3 (merged positions) and CM5 (old cell statistics) still send them through rule 2.
   - **(e) the dyad's stability.** CM1's Prop. D and CM4's Prop. M4 overlap. M4 is the fuller statement and contains D.
2. **The cost of the join now sits in named exceptions, and they are shrinking.** CM1 groups them into 8 in 4 groups, with 2 unmet goals. CM4 removes one more (the level-1 truncation joins a misspecification group, which absorbs CM1's A2). CM3, CM5 and CM6 add none.
3. **Most of the round's new claims are again placements of standard tools,** and that is no defect in a deepening round. The pre-emptions this round are sharpest in four places:
   - CM2's need-tilted recall (Lieder, Griffiths and Hsu's utility-weighted sampling, read in the text);
   - CM1's pathwise theorem (persistence of excitation and robust Kalman filtering);
   - CM5's identity by contingency (Movellan's infomax contingency detector; challenge–response liveness);
   - CM6's valence functional (the rate-of-progress family: Carver–Scheier, Keramati–Gutkin, Van de Cruys).
4. **CM6 is not a relabelling of Joffily–Coricelli,** and it keeps their read apart correctly as V2. Its valence functional belongs to the older **soft-value rate** family. Its genuine contributions to affective modelling are four: exact attribution to an Object, the stakes envelope that flattens at satiation, the formation/use split, and the conversion of Russell against Barrett into a learned R² (§7.2).
5. **The attention gap after CM3.** CM3 closes it in the sense of a **recurrent reader with regime-gated nonlinearity**:
   - learned query and value maps;
   - piecewise-affine maps between hops;
   - induction in one hop, and hop_k at depth k;
   - recall that schedules learning.

   It does not close it in the transformer sense: there is no per-position parallelism, no pointer doubling, and recall never enters later computation as data (§8).

### 1.1 Citations the brief asked me to check

| Design: claim | Status | Verdict |
|---|---|---|
| CM4: Fiez–Ratliff (finite timescale separation, zero-sum only) | record (abstract via CCL2 and CM4) | Quoted correctly, and correctly limited to zero-sum. |
| CM4: LOLA; Camerer–Ho–Chong (sophisticated EWA, strategic teaching) | prior reading (CCL2 checked) | Correct. Row (c) of `seek.forecast` is rightly conceded to be of their kind. |
| CM4: Fudenberg–Lanzani–Strack | record (abstract, MIT and NSF) | The three abstract statements CM4 lists are right, and M5(c) now applies the general result correctly. **The fourth statement, "every uniformly strict Berk–Nash equilibrium is stable, whatever the discount factor", is not in the abstract** and CM4 had no full text (CM4-m1). |
| CM4: Arrow–McManus | prior reading (CM4 had the record only) | The diagonal-stability ⇒ D-stability statement is standard. The block version with scalar blocks is Kaszkurewicz–Bhaya's. **Rosen 1965 is the game-theoretic precedent for M4(d)'s certificate** (CM4-S1). |
| CM5: Stoytchev 2011; Gold–Scassellati 2009; Breazeal et al. 2005; Boucenna et al. 2014 | record (abstracts, as CM5 read) | Quoted faithfully. CM5's reading of Boucenna 2016 (the partner "considered as a mirror") is from the text and is correct. **Missing: Movellan 2005 / Butko–Movellan 2010 on detecting a contingent agent from one's own acts** (CM5-S1). |
| CM3: Olsson et al.; Frady et al.; Furlong–Eliasmith | prior reading / record | CM3's quotations of induction heads (prefix matching plus copying) are right. Its narrowing of V1 to Gaussian beliefs coded by characteristic functions accepts CCL2's repair correctly. Sanford–Hsu–Telgarsky 2024b: Theorem 4.2 (depth ⌊log₂k⌋ + 2) and Corollary 4.3 (conditional Ω(log k)) are confirmed in the record. The recurrent bound is confirmed only in the talk slides (record). |
| CM6: Kuppens et al. 2013 | record | Right: "a weak but consistent V-shaped relation" on average, and a variety of relations by person and circumstance. |
| CM6: Giordano–Broderick–Jordan 2018 | prior reading | Right as the identity "derivative of a posterior expectation = posterior covariance". |
| CM6: Russell, Scherer, Barrett, Seth (via repository notes) | prior reading | CM6's mappings are fair readings. One fact is worth adding: Scherer's own CPM is the source of the "sequential check" claim CM6 uses. |
| CM6: Joffily–Coricelli 2013 | record | Right: valence = −dF/dt of the model's free energy, with the second derivative for hope and fear, and valence setting the learning rate. CM6 correctly refuses the last part (§6.3). |
| CM6: Hesp et al. 2021, affective charge | **text** (PMC full text, Eq. 3.1–3.3) | **AC = (π − π̄)·G_π**: prior policy against posterior policy *within one inference*, scored by expected free energy. It updates the rate β̄ of a stored precision γ ("subjective fitness"), β̄ = β − AC. **CM6's "AC = Cov_{p*}(𝒥, d𝒥) to first order" is a between-tick analogue, not Hesp's quantity** (CM6-S1). The paper itself writes the sign both ways (Eq. 3.1 against §3.3.3). |
| CM6: Keramati–Gutkin 2014 | prior reading | Right: reward = drive reduction. |
| CM1: proper-score and Hyvärinen commits; Shao et al.; Dawid–Musio | record (Shao et al., JASA 2019) | **The prequential Hyvärinen score for model comparison, consistent under misspecification, is Shao et al.** (after Dawid–Musio). CM1's den cells bet on exactly this increment. Choe–Ramdas's comparison holds for any score with bounded differences (CM1-S2). |
| CM1: Choe–Ramdas | record (via CCL2) | Correctly credited. |
| CM2: Sims; Gray 1972; Arumugam–Van Roy; information bottleneck | prior reading; CM2 read Arumugam–Van Roy in text | Conditional rate–distortion is now named correctly (Gray). **The imagination proposal is Lieder–Griffiths–Hsu's utility-weighted sampling** (CM2-S1). |

---

## 2. CM1: the join written once with round CL's parts

### 2.1 Strongest form
Her state is one point of a carried conditional-Gaussian family plus a store. Two rules write it.
- **Rule 1** is one generalised-Bayes step whose world-type sites are weighted score-matching losses. The weight is predictable: a learned score-matching tilt of her own running predictive times an IMQ envelope. After the step comes one moment-conserving projection that also allocates the store at one shadow price. Sites are kept, so no store allocation touches a law.
- **Rule 2** commits a hypothesis edit when a product of bounded bets on proper-score differences crosses a code-length price. The score is the log score on finite-sum factors and the weighted Hyvärinen score on densities.

Four results follow:
- one threshold and one Ville argument for every cell, with no tail condition;
- Theorem R″: the run's error is bounded on every path whose booked information is persistent, uniformly in time and drift rate, against any data generator, an adapting other included;
- the closed-loop limit: what an adapting other can unsettle is the target, not the run;
- no cap, because the precision bound along unreached directions is the marginal of carrying a bias jointly.

Exceptions are grouped into 8 in 4 groups, with 2 unmet goals shown apart.

### 2.2 Prior work
- **Pathwise boundedness under persistence.** "Persistently informative" is persistence of excitation. Two lines of work already give pathwise error bounds under it:
  - bounded tracking error of RLS, LMS and Kalman-based adaptation with forgetting under excitation conditions (Guo and Ljung 1995, IEEE TAC 40(8), record, with its companion "Performance analysis of general tracking algorithms");
  - frozen errors on unexcited directions (Bittanti, Bolzern and Campi 1990, prior reading).

  Both are deterministic, per-path statements, so they hold in closed loop for the same reason R″ does. The bounded-influence weight that makes the injection bounded is the robustified Kalman filter (Masreliez and Martin 1977, record: "bounding the effect of the information carried by a new observation according to an influence function"), alongside the t-filters CL5 cited. CM1 cites only Robbins–Siegmund and Kushner–Yin, which are averaging lemmas. The closer precedent is the adaptive-control literature.
- **The commit's increment.** Choe–Ramdas compare forecasters by any score with bounded differences. Using the Hyvärinen score prequentially to compare models is Dawid–Musio 2015 and Shao, Jacob, Ding and Tarokh (JASA 2019, record), and the latter proves consistency under misspecification. Splitting the score by sample space is the classical one:
  - on a finite outcome space with no neighbourhood structure, the log score is the unique proper score that depends only on the probability of the outcome (Bernardo 1979; Dawid, Lauritzen and Parry 2012, record);
  - on ℝ^d the Hyvärinen score is the canonical 2-local rule (Parry, Dawid and Lauritzen 2012, record).
- **Prop. B (no cap).** The bounded marginal precision under a jointly carried discrepancy is model-discrepancy Bayes (Kennedy and O'Hagan 2001; Brynjarsdóttir and O'Hagan 2014, prior reading).
- **The store's allocation.** ECVQ and the knapsack water level (cited).

### 2.3 What survives
1. **The composition** (CL5's and the critics', narrowed again): bounded proper-score bets inside a precedence grammar of structural edits, with a confidence-set nuisance and the score typed by the factor's sample space. Categorical, density and unnormalised edits are then tested by one rule with one threshold. I found no anytime-valid structural-edit test that uses the Hyvärinen score this way (search, record).
2. **The weight's source.** It is read from a score-matching tilt of her own running mixture predictive, so it needs no t-likelihood. One block feeds the learning copies, the test's bound, the temperatures and R″'s constant.
3. **The separation stated for an agent:** the run's error is bounded in closed loop, while the target's stability is a joint property of two learners. Adaptive control knows this split (estimation error against closed-loop stability). Stating it for a Bayesian agent coupled to another learner, with the Jacobian as a read, is a correct and useful placement.
4. **One allocation with one lever** (ω_er) over every exit from the store, valued by the projection's own criterion, with sites kept.

### 2.4 Expressivity
Unchanged against attention, SSMs and memories from CL6's table, except:
- heavy-tailed robustness and a valid structural test now hold (CCL2's table, last row, closes);
- energy-based (unnormalised) edits can become committed structure, which no softmax or Hopfield layer does as a tested hypothesis.

It still has no learned retrieval maps until CM3 enters, and no parallel scale.

### 2.5 One operation?
Yes: 2 write rules, 2 kinds of state, 8 exceptions in 4 groups, 2 unmet goals apart. The reduction from 17 is real. Its biggest single gain is retiring exception 12, which the typed increment does.

### 2.6 Objections and repairs
- **CM1-S1 (R″'s novelty is the placement of a known theorem).**
  - Pathwise bounded error under excitation with bounded-influence updates is Guo–Ljung's tracking theory with Masreliez–Martin's robustification.
  - The frozen-error corollary (iii) is Bittanti et al.'s incomplete-excitation result.
  - "Holds in closed loop because it is a statement about the path" is how every persistence-of-excitation result holds.

  *Repair:* cite Guo–Ljung 1995, Bittanti et al. 1990 and Masreliez–Martin 1977 beside R″. Narrow the claim to its placement: the weight is learned from her own misfit tilt; persistence ι_W is a read of her own booked information; and the bound is stated against the generalised-Bayes denotation with typed sites. The core is untouched.
- **CM1-S2 (the typed score is the classical split, and the seam D1 has a known reading).**
  - Typing "log on finite sums, Hyvärinen on densities" is the canonical local proper score of each sample space: Bernardo's uniqueness on finite spaces, and Parry–Dawid–Lauritzen on ℝ.
  - Shao et al. already compare models by the prequential Hyvärinen score and show where it is consistent.

  *Repair:* restate the type as **"the canonical local proper score of the factor's sample space"**. That is one rule with no case split, and it turns the typing from a design choice into a theorem about which scores exist. Cite Shao et al. for the den cells' growth rate under misspecification. State D1 as Shao et al. would put it: under misspecification, the den cells select the Fisher-divergence projection and the projection selects the KL projection. That is a known disagreement, not a new seam.
- **CM1-m1.** Prop. B is the model-discrepancy result (Kennedy–O'Hagan; Brynjarsdóttir–O'Hagan). Cite it; "Bayes, not a clip" stands.
- **CM1-m2.** Prop. D is a subset of CM4's Prop. M4, which has the exact two-speed boundary with the self-term s and a certificate for every block speed. Adopt M4 there (§9.1(e)).
- **CM1-m3.** The stationarity-truncated temperature is SafeBayes with a constrained-parameter posterior, which is standard in Bayesian AR. The truncation is the right repair. Cite Grünwald's SafeBayes beside it, as CL6 did.
- **CM1-m4.** §7 still lists Kalman Linear Attention and Kalman Delta Networks from records via CL6. Mark them as such, as CM1 does for the others.

---

## 3. CM2: need chooses the channel, never the verdict

### 3.1 Strongest form
Open needs enter her one code as **relevance variables**: the code must stay informative about the future of every coordinate whose present deficit is nonzero, measured at innate resolution.
- Information is invariant to translation, so the need metric cannot tell a hopeful forecast from a dire one. Both leave on the same evidence at the same speed, under misspecification included (P2), and the present body read is held at the need-free sensor.
- Laws sit in the base layer, uncoded, so there is no cap. Everything a law or a commit reads uses the need-free water level μ⁰.
- In imagination, need shifts the composed read's query. Only a proposal is shifted, and every drawn tuple carries the exact chain likelihood ratio. So what comes to mind follows need, while every valuation is unchanged in expectation (P5).
- One line governs all of it: need may change only second-order quantities (precision, or which alternatives are sampled), and only when expectations are corrected exactly.

### 3.2 Prior work
- **P5, need-tilted recall with exact weights.** Lieder, Griffiths and Hsu, *Psychological Review* 125 (2018) (text, converted). Their "utility-weighted sampling" simulates outcomes from q̃(o) ∝ p(o)·|Δu(o) − Δū|, the approximate optimal importance distribution. It corrects by importance weights ("we have to weight each simulated outcome o_j by the ratio w_j"), in self-normalised form, and it is proposed as the mechanism of availability and of biased recall of extreme events. That is CM2's P5 in its essentials: the Kahn–Marshall proposal over memories, with weights, as a model of what comes to mind while weighing an act. CM2 cites Kahn–Marshall and Mattar–Daw but not Lieder et al.
- **P7.** Decision-calibrated attention vanishes where no act changes. That is the value-of-information property (Howard 1966, prior reading), applied to a flat-topped cost.
- **The wishful-belief line itself.** Brunnermeier and Parker 2005 (record) show why beliefs drift optimistic when distortion is allowed: the gain is first order and the cost second order. CM2's line refuses the first-order channel, which is the exact counter-design to theirs.
- **Relevance variables for agents.** Polani's "relevant information" line (van Dijk and Polani; Tishby–Polani 2011, prior reading) already takes the relevance variable from the agent's goals. What CM2 adds is the gate by present deficit.
- **Sims; Arumugam–Van Roy; Gray; Tanaka et al.** All are now cited and placed correctly.

### 3.3 What survives
1. **Present-gated relevance variables** (a location-free need metric, exactly zero at satiation), with its two coinciding derivations (Fisher information at innate scale; Sims's LQ metric of the cost's outside branch).
2. **P2 as a design consequence:** equal latency for hope and dread through the update map, with the body read held need-free. The proof is elementary once the metric is location-free. The point is choosing that metric for an agent whose costs are flat-topped.
3. **First-moment neutrality** as one stated line across sensor, store, lumping and imagination. I know no agent design that states it.
4. **Against Lieder et al., two real differences:**
   - (i) the need shift is *learned* as an amortised proposal of a *composed, multi-hop* read, trained by the estimator's own second moment;
   - (ii) the weights are *exact*, not self-normalised, because both chain laws are normalised. Lieder et al. explain human availability bias by self-normalised weights at small sample sizes. CM2's estimator removes that bias and keeps only the optimizer's-curse remainder (P5(d)).

   So CM2 predicts what Lieder et al. do not: **no availability bias in her valuations from need**. That is a commitment, worth adding to CM6's §6.3 list.
5. **The keepable load (ι)** in closed form.

### 3.4 Expressivity
- Against softmax attention: a query term set by present deficits, entering only a proposal that is corrected exactly. Attention has no calibration to preserve.
- Against SSM selection (Mamba's Δ_t): selection with probabilistic semantics and an exact zero at satiation.
- Against predictive coding's "attention as precision" (Feldman–Friston): here precision changes with a real channel, so the posterior stays calibrated. This is fair to the neural-gain reading; the contrast should say "believed precision without a channel change".

### 3.5 One operation?
Yes: 2/2. D is a block of 𝒬⁺ written by one more site (LD). μ⁰ and μ^in are reads. The living sensor is a likelihood choice. It adds one non-conjugate site to A1 and two duals as structural constants.

### 3.6 Objections and repairs
- **CM2-S1 (P5 is utility-weighted sampling).** *Repair:* cite Lieder, Griffiths and Hsu 2018 and their 2014 CogSci version. Narrow claim 5 of §7 to the amortised, learned, need-gated shift inside a composed read, with exact weights. State the contrast with self-normalised UWS as a derived prediction (no need-driven availability bias in valuation) and place it beside CM6's commitments.
- **CM2-S2 (claims 1–2 of "what is new" must be narrowed).**
  - "Open needs as relevance variables" has a precedent in IB-for-agents (relevance taken from the agent's goals).
  - P7 is the zero-value-of-information property.

  *Repair:* cite Polani's line, Howard 1966 and Brunnermeier–Parker. Keep as new the **present gate** on the relevance variables and the explicit statement that any regret-distorted attention (Arumugam–Van Roy; CL2) is location-dependent under a flat-topped homeostatic cost. That second point is worth keeping. It is a short corollary, not a theorem about rational inattention in general.
- **CM2-S3 (two contradictions with the host and with CM6).**
  - (a) CM2 runs (D°) on lumping (R1–R3) "for one distortion". That drops (R*)'s level term ½(ℱ[Π_Ap] − ℱ[p])². CM6's Prop. V1(c) uses that term to bound the projection's share of valence, and CM1 keeps it.
  - (b) CM2's living sensor moves coarse belief precision by need. CM1 keeps CL6's exact living target, and says a CM2 sensor would be a likelihood choice with a second dual.

  *Repair:* (a) by CM2's own §2, lumping with conserved moments is class 2 and admits (R*). Keep (R*), level term included, on R1–R3, and use (D°) only for the channel and the store. That is one criterion per kind of choice, which still reads as one rule. (b) Adopt CM2's sensor as a likelihood choice inside rule 1, with μ^in as the second dual, and report the identity-sensor row. These two are compatible once (a) is done.
- **CM2-m1.** In §7, the Feldman–Friston contrast should be worded as above (believed against channel precision).
- **CM2-m2.** Sharot et al. 2011 is context only, and is correctly marked so.

---

## 4. CM3: reads that compose, learned by contrast

### 4.1 Strongest form
CL1's chain of belief-valued hops inside one tick, deepened four ways:
- Every read block learns by the exact marginal-likelihood score: posterior minus prior responsibility, zero when the observation does not discriminate. Dirichlet blocks are updated by ADF, which leaves them unchanged under uninformative ticks.
- Exact pairwise hop posteriors come from a forward–backward pass in Fourier coordinates.
- Relations are piecewise affine on the join's own configuration cells. That gives a Gaussian-gated mixture of affine experts between hops, dense in the continuous maps as cells grow.
- Recall orders EP refinement of stored stretches, so recall changes *when* evidence is brought up to date, never how much it counts. The loop "recall → refinement → laws learn → recall fades" extinguishes itself.

The design also corrects CL1's own claim: a single hop already is an induction head, because successors are structural, and chains compute hop_k at depth k.

### 4.2 Prior work
- **(L).** Fisher's identity (Louis 1982; the EM gradient, Lange 1995, cited). For latent alignments it is how hard or latent attention is trained by marginal likelihood (Deng et al. 2018, "Latent alignment and variational attention", prior reading; the REINFORCE route of Xu et al. 2015). It is also the positive-minus-negative phase of Boltzmann learning. The query map as a conditional logit is classical. ADF leaving a Dirichlet unchanged under a flat likelihood is Minka.
- **(P).** State-gated piecewise-affine maps are recurrent switching LDS (Linderman et al. 2017, record: "discrete switches depend on the continuous state", with hyperplane partitions) and Sontag's 1981 piecewise-affine hybrids. Gaussian-gated experts and their universality are Jacobs et al. and Jiang–Tanner (cited).
- **(T).** Characteristic-function (Hubbard–Stratonovich) decoupling with transfer matrices is classical, as CM3 says.
- **(C).** EP site replacement and schedule independence are Minka's. Choosing what to refine by recent predictive use is prioritized sweeping (Moore and Atkeson 1993) and Mattar–Daw replay.
- **(K).** A Markov bound on random-coding interference. Ramsauer et al. is cited.

### 4.3 What survives
1. **Sharing the read's pieces with the world model's regimes,** so that nonlinearity between hops is earned by the whole model's predictive and priced once by the commit. rSLDS learns its own partition. Here the partition is the one her laws already pay for.
2. **Exact pairwise hop credit for a doubly coupled chain** (chain prior plus additive likelihood), used as the beam's proposal and as the source of (L)'s statistics. The device is classical; its use here is not.
3. **Recall that schedules consolidation, counted once.** It is a clean answer to "recall feeds learning without confirming itself", and it is self-extinguishing.
4. **The induction correction.** It is a genuine clarification of where the one-layer separation of Sanford et al. does and does not transfer to a store with structural adjacency.

(L) is the *correct* site and repairs CL1's defect. It is not new to the field, and §0's "What is new: (L)" over-claims (CM3-S1).

### 4.4 Expressivity
See §8. CM3 now has:
- learned query, key-in-bilinear-form and value maps;
- regime-gated nonlinearity between hops;
- induction in one hop and hop_k in k hops;
- belief-valued queries;
- exact tuple credit.

It still lacks:
- per-position parallel composition and pointer doubling, so hop_k costs k sequential hops, against log k layers for a transformer;
- query accumulation across hops (MemN2N's u^{k+1} = Hu^k + o^k), recorded as an unadopted option;
- nested roles (TPR-RNN);
- recall as in-context data.

Its nonlinearity has capacity |E|, set by commits, not by width.

### 4.5 One operation?
Yes: 2/2, with no exception added and one entry inside the approximation group.

### 4.6 Objections and repairs
- **CM3-S1 ((L) is presented as new).** *Repair:* credit Fisher, Louis, Lange and Deng et al., and present (L) as the correct site, with the zero-without-evidence property as its consequence. Keep L3 (ADF against variational counts) as the useful repair to the line.
- **CM3-S2 ((P) needs rSLDS, and the "MLP analogue" claim must be narrowed).** Universality holds only as |E| → ∞, and |E| is set by the commit for the laws' sake, not the read's. Per parameter this is far below an MLP: CM3 states the cost but still calls (P) "the analogue of the MLP between attention layers". *Repair:* cite Linderman et al. 2017 and Sontag 1981, and say "regime-gated affine maps (rSLDS-type), with the partition shared with the laws" rather than "the MLP analogue".
- **CM3-m1.** (T) is classical, as stated. Keep the claim at placement.
- **CM3-m2.** (C): cite prioritized sweeping and Mattar–Daw beside the R5 priority.
- **CM3-m3.** §1.2 says a merge of stored positions is a rule-2 merge (CL6 §3.3). Under CM1's settlement, merges of stored positions are Lloyd steps inside rule 1's allocation, and only merges of *causes* are rule 2. Restate (§9.1(d)).
- **CM3-m4.** §9's need term (sign-blind metric sharpening in rollouts, with no weights) changes the imagined expectation of Q whenever Q is nonlinear in the recalled value. It is location-free, but it is not first-moment neutral. Defer to CM2's weighted proposal (§9.1(c)).

---

## 5. CM4: the reciprocal tick in closed loop

### 5.1 Strongest form
His learning about her is carried as a slow stalk driven by her own rule under the port swap. What he learns from is her own self-view sample, with features taken in posterior expectation, so his driving residual is a martingale difference to first order and comes with a read that flags it. The commit's null holds (adapt) under comparison increments, so validity no longer needs him to be in her model.

The dyad's stability is stated for every speed matrix:
- the Berk–Nash self-term S, a misfit-times-policy covariance that is zero under correct specification;
- the exact two-speed boundary, whose apex 1 − s puts the dangerous ratio at e = 1 − s;
- a block-diagonal certificate for every SPD speed;
- the finding that the loop closes only through her policy's dependence on her belief, so it is need-gated and zero at satiation for a habit that does not read him.

An innate actuator floor, typed as tape, keeps every act direction informative at a constant rate, so the perturbed Berk–Nash limits pin beliefs on the whole support.

### 5.2 Prior work
- **M4(d).** A diagonal Lyapunov certificate implies stability for every positive diagonal speed (Arrow–McManus; Cross 1978). Block-diagonal stability implies stability under block-SPD multipliers (Kaszkurewicz and Bhaya 2000, prior reading). In games, Rosen 1965 (record) shows that weighted diagonal strict concavity makes the weighted gradient system globally convergent.
- **M5.** A constant full-support perturbation of play is Selten's trembling hand. Fudenberg–Kreps and Esponda–Pouzo's perturbed games are cited. An exogenous dither as an instrument of fixed strength in closed loop is the standard external-excitation route of closed-loop identification (Söderström–Stoica; Ljung). Motor noise as the substrate of exploration is Wu et al. 2014 (cited) and Dhawale, Smith and Ölveczky 2017 (prior reading).
- **M2.** Expected features are assumed-density filtering, or unscented moments.
- **Modelling the other as a learner.** Camerer–Ho–Chong, LOLA, M-FOS, Nikolaidis et al.: all conceded and cited.
- **Two agents with one model.** Friston and Frith 2015 (cited).

### 5.3 What survives
1. **(adapt) in an anytime-valid comparison null** (CL4's, kept). CCL2 found no precedent and I found none.
2. **His learning modelled from her displayed self-view sample** with expected features, which turns CL4's first-order residual into a second-order one with an attribution read r_c.
3. **The self-term S as a read of her misfit block,** and the dangerous speed ratio located at e = 1 − s. Each step is elementary, but I found the combination for two Bayesian trackers stated nowhere.
4. **The factorisation of the loop through D_mπ.** It makes mutual instability of expectations a need-gated property of the pair. This is the design's most useful *relational* statement, and a direct input for CM6's reads.
5. **Typing the floor's draw as tape** so that the habit's fixed point does not diffuse.

### 5.4 Expressivity
No standard operation carries a second learner with a stability read and a test against the other's adaptation. Attention can learn such structure only implicitly, in context.

### 5.5 One operation?
Yes: 2/2. CM4 removes one exception by forming one misspecification group from three, and it narrows exception 6. The floor is a constant of the box (CCM3's question whether it is hand-set). Under CM1's grouping, CM1's A2 is absorbed by CM4's group.

### 5.6 Objections and repairs
- **CM4-S1 (the stability certificate and the floor are classical).**
  - M4(d) is Rosen's weighted diagonal strict concavity, extended to block-SPD speeds by Kaszkurewicz–Bhaya.
  - M5 is trembles or perturbed games for convergence, plus external dither for identification.

  *Repair:* cite Rosen 1965, Cross 1978, Kaszkurewicz–Bhaya, Selten 1975, Ljung and Söderström–Stoica, and Dhawale et al. 2017. Narrow §9's novelty items 3–4 to items 3–5 of §5.3 here.
- **CM4-S2 (the floor's size is a hand-set constant, but it need not be).** CM4 argues the floor is body physics. If so, its covariance is a property of her plant that she can read rather than be given. The self-view residual is CM5's R_sv (render and encoder jitter around T's fit), and the floor's realised draw is on the tape. *Repair:* define Σ_♭ as the plant's **measured** motor noise, set with the face (Principle 8; S4), and estimated by CM5's self-view block. Then (i) the floor names no number chosen for exploration, and (ii) CM5's post-stratified coverage (ν_∅ → 0) follows from the floor's full support rather than from the habit's spread. This joins CM4 and CM5 at one constant.
- **CM4-m1.** "Every uniformly strict Berk–Nash equilibrium is stable, whatever the discount factor" is attributed to FLS from an abstract that does not contain it (record checked). Drop it or mark it unverified.
- **CM4-m2.** M4(g)'s boundedness argument cites R′'s open-loop form. Use CM1's R″ (pathwise, closed loop on persistently informative paths); the floor supplies the persistence.
- **CM4-m3.** M4(e)'s "zero at satiation" follows from IS-9 directly once B and S carry D_mπ. State it as a consequence, not a finding.

---

## 6. CM5: one reference design

### 6.1 Strongest form
Every quantity that should describe her body, not her habits, is taken at one fixed design ν₀ (uniform on her command range, already in the join).
- Self-view sites are post-stratified to ν₀ using only declassified emitted acts, so T converges to the ν₀-projection of her real face map whatever her policy.
- The read of another is the exact mean-field cut posterior with ν₀'s prior.
- The render-to-human bridge is a population prior δ^pop = T^h − T^{ν₀}_{render}, taken at the same design and recomputed when her face changes. So M_T + δ^pop → T^h, and a change of look moves her reading of others only transiently and only in gain.

Correspondence is identifiable only as a product with his copying gain; faithful imitation is a degenerate prior. A person is also recognised by how his response kernel answers her random draws. The line's validity rests on a hardware bound and its power on a learned self-lag profile.

### 6.2 Prior work
- **Identity from what she causes (D6).**
  - Movellan 2005 (ICDL, record): "An infomax controller for real time detection of social contingency". A humanoid robot acts to maximise information about whether a contingent agent is present, after Watson's infant experiments. Butko and Movellan 2010 extend it.
  - In biometrics, challenge–response liveness detection rests on exactly D6's "a replayed stream that does not answer her has B = 0": a recording cannot answer a fresh random prompt (record; standard).
  - CM5 names Boucenna 2016 as the closest. These two are closer for the live-versus-recorded part and for acting to discriminate (CM5's illustration).
- **Post-stratification and covariate shift.** Shimodaira, Sugiyama, Holt–Smith (cited).
- **Product-only identifiability (D5(a)).** The correspondence problem of imitation (Nehaniv and Dautenhahn 2002; Heyes 2001, cited), here as the bilinear gauge ambiguity of a factorisation.
- **Sensorimotor invariance.** Philipona et al. (cited, text).

### 6.3 What survives
1. **One design reused three times** (self-model, prior of the read, population bridge), which makes the three consistent. The idea is simple and I found it nowhere.
2. **Post-stratification as the form of covariate-shift weighting that every K4 reading admits.** New to the line, not to statistics.
3. **Faithful imitation as a degenerate prior** of a product-only identification, which states the precedents' assumption exactly.
4. **Reading (i)'s backward-moment porosity and the estimand clause** (a finding about the typing).
5. **Identity as a term of the binding's predictive among several copies,** with a rate driven by her exogenous draws. Movellan detects *whether* a contingent agent is there. CM5 discriminates *which* copy, inside one Bayes step.

### 6.4 Expressivity
Against attention and SSMs, CM5 pins another's percept to her own actuation axes and keys persons by their response to her randomness. No standard operation knows which inputs it caused.

### 6.5 One operation?
Yes: 2/2, with no exception added and exception 7 narrowed. Two structural constants are added (the cell partition, the anatomical basis).

### 6.6 Objections and repairs
- **CM5-S1 (D6's precedents).** *Repair:* cite Movellan 2005, Butko–Movellan 2010 and challenge–response liveness. Narrow D6 to item 5 of §6.3. Credit the illustration (acting more variably when binding is uncertain) to Movellan's infomax control.
- **CM5-S2 (D4 changes what "read through her own body" delivers in the limit).**
  - M_T + δ^pop → T^h holds by construction, since δ^pop is defined as T^h − T^{ν₀}_{render} and M_T → T^{ν₀}_{render}. So in the limit her own lived map cancels, and she reads human faces with the population human map projected onto an action-unit basis.
  - That is the standard population inverse an action-unit estimator computes (without emotion labels), expressed in her coordinates. Principle 3's content then survives only in three places: the coordinates (her command basis), the gain (her own self-uncertainty, transiently) and range(M_T).
  - This is an originality finding, not a defect of the mathematics: the like-me read and a population AU inverse coincide asymptotically.

  *Repair:* state D4 that way. Keep the read's distinctiveness where it lives (coordinates, gain, range, and "self before other"). Report the δ^pop → 0 row as the pure like-me read with its look-dependent bias, so the operator sees the trade between Principle 3 and Principle 8.
- **CM5-m1.** §3.2 says an old plant version's cell statistics "leave [the store] only by rule 2's priced eviction". Under CM1's settlement every store exit is rule 1's allocation. Restate (§9.1(d)).
- **CM5-m2.** Cite Nehaniv–Dautenhahn for the correspondence problem beside D5(a).
- **CM5-m3.** Stoytchev and Gold–Scassellati are still read from abstracts. Mark as such in §8, as §1 does.
- **CM5-m4.** The coverage condition (ν_∅ → 0) rests on "the habit's spread". Make it rest on CM4's floor (CM4-S2), which is constant and full-support by construction.

---

## 7. CM6: affect as reads of the tick

### 7.1 Strongest form
Nothing is added to the operation. Valence is the tick's decrease of her need free energy ℱ_t = −log E_{π_hab}e^{−𝒥_t}.
- It telescopes exactly over predict, evidence, projection and re-gating.
- Its evidential part splits exactly over the Bayes step's typed sites, by thermodynamic integration of a posterior covariance along the step's own tempering path. So every share has an Object: a channel, a person or a cause.
- It splits exactly into outcome and coping (a Jensen gap).
- It is a vector over need coordinates, and it is zero at satiation.

Arousal is the Rényi-2 information the tick took in. It is need-free, and it bounds evidential valence through a stakes-sloped envelope, which gives a V that flattens at satiation. Emotion concepts are her own committed causes, read for their need profiles, with a learned share R²_concept.

The theories of affect become reads that come apart under stated conditions. Where the join takes sides it says so:
- no mood-congruent belief by sign;
- no valence-driven learning rate;
- concepts formed need-free.

### 7.2 Is it new, or a relabelling of free-energy valence? (the brief's question)
**Not a relabelling of Joffily–Coricelli.** Their F is the variational free energy of the sensory model (surprise). CM6's ℱ is the **KL-control free energy** (soft value) of gated need costs over her habit, the functional of Todorov 2009, Kappen 2005 and Ortega–Braun 2013. CM6 keeps Joffily–Coricelli's read apart as V2, need-free, and states where the two diverge (§6.2(2)). That is correct and useful.

**But its valence functional is a known family.** v is a gated, soft-value, rate-of-progress signal:
- Carver and Scheier 1990 (record): affect is the velocity of discrepancy reduction against a reference rate. CM6's ḡ and its derived hedonic adaptation are this reference.
- Keramati–Gutkin 2014: drive reduction, which CM6 cites as its degenerate case.
- Van de Cruys 2017 and Kiverstein, Miller and Rietveld 2019 (record): valence as the rate of prediction-error reduction.
- TD-error-as-emotion (Broekens et al.; the Moerland–Broekens–Jonker survey).

Two further precedents bear on CM6's claims:
- **Hesp et al. 2021 (text).** AC = (π − π̄)·G_π is the shift from prior to posterior policy *within* an inference, scored by expected free energy. It updates a **stored** precision β̄ ("subjective fitness"). CM6's "AC = Cov_{p*}(𝒥, d𝒥) to first order" is a between-tick analogue in its own variables, not Hesp's quantity. And Hesp's valence is a persistent state, while CM6 refuses any stored affect. That is a real theoretical difference CM6 should list among its separations, not an identity.
- **Pattisapu et al. 2024 (record)** already place a circumplex on free-energy quantities: valence as utility minus expected utility, arousal as the entropy of posterior beliefs. CM6's circumplex should be compared with theirs.
- **Arousal as information taken in** is Itti and Baldi's Bayesian surprise, KL(posterior ‖ prior) (record). CM6's D₂ is its Rényi-2 upper version.

**What is genuinely new for affective modelling** (I found none of these stated):
1. **(ATTR):** exact, label-free attribution of valence to its Object (evidence site, person, cause) along the Bayes step's own tempering path, with completeness. This gives Russell's "attributed affect" an identity. The tools are classical (path sampling, integrated gradients, Bayesian sensitivity), but the placement is not.
2. **(ENV):** |v^ev| ≤ stakes·√(e^A − 1). It gives a **falsifiable** account of Kuppens et al.'s person-and-moment variation in the valence–arousal relation: the arms' slope is the stakes, and the V flattens at satiation.
3. **The outcome/coping split as an exact identity** of one valence (appraisal's conduciveness and coping potential as summands).
4. **Constructionist in use, not in formation,** set against Barrett's allostatic gating of learning, and the Russell–Barrett disagreement turned into a learned R²_concept.

So CM6 is a new contribution at the level of **structure and attribution of affect**, not at the level of what valence *is*.

### 7.3 Expressivity
Against linear probes and attention-as-explanation, CM6's reads have units, completeness and theorems, and they need no labels (Principle 1). Against active inference, CM6 separates two free energies (model surprise and need soft value) that that literature often runs together. Against homeostatic RL, v adds forecast, act-softening, coping and attribution.

### 7.4 One operation?
Yes: 0 rules and 0 kinds added, so the join stays at 2/2. Mood as a read of slow state, not a running mean, is the right refusal. The quadratures join the approximation group.

### 7.5 Objections and repairs
- **CM6-S1 (the valence functional's lineage, and the Hesp mapping).** *Repair:* place v in the rate-of-progress family (Carver–Scheier; Keramati–Gutkin; Van de Cruys; Kiverstein et al.; TD-as-emotion), with KL-control free energy named as ℱ's source (Todorov; Kappen; Ortega–Braun). Restate the Hesp row as an analogue, adding Hesp's stored precision as a separating feature in §6.2. Compare with Pattisapu et al. 2024. Keep items 1–4 of §7.2 as the contribution.
- **CM6-S2 (arousal's precedent and its choice).** D₂ of the posterior from the prediction is Bayesian surprise in Rényi-2 form (Itti–Baldi), and arousal tied to unexpected uncertainty is Yu–Dayan 2005 (LC–NE). *Repair:* cite both. Say that D₂ is chosen because it makes (ENV) a clean Cauchy–Schwarz bound, and that KL (Itti–Baldi's form) would give a weaker envelope. Add as a separating condition that Pattisapu et al.'s arousal (posterior entropy, a level) and CM6's (information taken in, a rate) come apart in steady uncertainty.
- **CM6-m1.** R²_concept is the law of total variance. The Barrett mapping is interpretive, as CM6 says. Cite Smith–Parr–Friston 2019 beside K1 as the active-inference precedent for learned emotion concepts.
- **CM6-m2.** Cite Marinier, Laird and Lewis 2009 beside the appraisal table: appraisals computed from an architecture's own processing.
- **CM6-m3.** V1(c) depends on (R*)'s level term. That holds only if CM2's (D°) is not used on lumping (§9.1(a)).
- **CM6-m4.** Add CM2's no-availability-bias prediction (§3.3 item 4) and CM4's need-gated loop gain (§5.3 item 4) to §6.3's commitments and §3.5's reads. The relational read "how mutually unstable our expectations are" is CM4's spectral read, and it is need-gated.

---

## 8. Expressivity of the round against the standard operations

| Capability | Softmax attention (stacked) | MemN2N / TPR-RNN | SSMs (S4, Mamba) | Delta-rule / Kalman memories | Modern Hopfield | Predictive coding / active inference | The join + CM parts |
|---|---|---|---|---|---|---|---|
| Learned query, key, value maps | yes, with MLPs between layers | yes | input-selected gates | yes | yes | no (generative model) | **yes** (CM3): affine per (relation, regime); key map only in bilinear form |
| Nonlinearity between steps | yes, free (MLP width) | none (H linear) | gating | no | iteration | through the generative model | **regime-gated affine (rSLDS-type), capacity \|E\| set by commits** (CM3) |
| Induction / hop_k | 2 layers / log k layers | with temporal encoding | needs width Ω(N/k⁶) or depth k | no | sequence variants | no | **1 hop / k hops** (CM3) |
| Parallel composition, pointer doubling | yes | no | scans | scans | yes | no | **no** |
| Recall that feeds learning | in context, as data | yes | n/a | yes | yes | n/a | **as scheduling only** (CM3 (C)) |
| Selection by internal need with calibration kept | no | no | no | no | no | precision as attention (can miscalibrate) | **yes** (CM2: second-moment only, exact weights in imagination) |
| Robust write with a valid structural test | no | no | no | t-filters: robust write, no test | no | no | **yes** (CM1) |
| Model of another learner, with stability read | no | no | no | no | no | generalised synchrony | **yes** (CM4) |
| Knows which inputs it caused; identity by contingency | no | no | no | no | no | partly (self-models without instrument) | **yes** (CM5, with CL3) |
| Label-free affect reads with an Object | probes need labels | — | — | — | — | valence as −dF/dt; AC | **yes** (CM6) |
| Scale | yes | yes | yes | yes | yes | limited | no |

**Verdict.** After CM3, the attention gap is closed in the **recurrent-reader** sense and not in the transformer sense (finding 5). The join's distinctive capacities are calibrated need-selection, tested structure, a modelled other, causal self-knowledge and attributed affect. Attention, SSMs and memories have none of them. They are where the design's originality lies, not in raw expressivity.

---

## 9. Joins and special cases

### 9.1 How the six join, and the five contradictions to settle
**CM1 is the host.** Each other design enters at a stated point:
- CM2 at the projection criterion (channel and store) and the rollout handler;
- CM3 at class rec and the R5 priority;
- CM4 at the fast layer (R♭) and the commit's null;
- CM5 at the self-view site weights, the read and the copy prior;
- CM6 as reads.

The contradictions, each with its repair:
- **(a) Lumping's criterion (CM2 against CM1 and CM6).** Keep (R*), level term included, on R1–R3; use (D°) only on the channel and store (CM2-S3).
- **(b) The living target (CM2 against CM1).** CM2's sensor as a likelihood choice with dual μ^in, plus the identity-sensor row.
- **(c) Need in imagination (CM2 against CM3 §9).** CM2's mean-shifted proposal with exact weights is the one consistent with first-moment neutrality. CM3's sharpening is location-free but changes valuation (CM3-m4). Adopt CM2's.
- **(d) Store exits (CM3 §1.2, CM5 §3.2 against CM1).** Merges of stored positions and releases of old cell statistics go through rule 1's allocation. Only merges of causes stay in rule 2.
- **(e) The dyad's stability (CM1 Prop. D against CM4 Prop. M4).** M4 replaces D. CM1's D(a)–(b) (the run in closed loop; persistence as the act's spread) stay, with persistence now supplied by CM4's floor.

### 9.2 Special cases
- **CM1 ⊂ CM3:** H = 1 and |E| = 1 (tied pieces) give CL6's read, which CM1 carries.
- **CM1's projection = CM2's (CODE°) at γ ≡ 0 on the channel** (W^k = 0). The two agree on lumping once (a) is settled.
- **CM1's Prop. D = CM4's M4 at s = 0** and scalar speeds.
- **CM4 at zero floor** (Σ_♭ → 0, β_♭ → 0) gives CL4 with CM1's increments.
- **CM5 with unweighted sites and δ^pop = 0** gives CL3.
- **CM6's valence restricted to one coordinate, no copies, no classes and the present drive** gives Keramati–Gutkin drive reduction (CM6 states this).
- **CM2's imagination at D = 0** gives CM3's need-free read.

**Two joins that strengthen both sides:**
- **CM4 + CM5 at one constant:** the floor's covariance is the plant's measured motor noise (CM5's self-view jitter), and the floor guarantees CM5's coverage (CM4-S2, CM5-m4).
- **CM4 + CM6:** the need-gated loop gain is a relational affect read (CM6-m4).

### 9.3 Unity count, per design, with the join

| Design with the join (CM1 host) | Write rules | Kinds of state | Exceptions (relative to CM1's 8 + 2 unmet goals) |
|---|---|---|---|
| CM1 | 2 | 2 | 8 (A1, A2, B1, B2, B3, C1, C2, D1); U1, U2 apart |
| CM2 | 2 | 2 | +1 site in A1 (LD); two duals and the compute cap as structural constants; removes cap and forecast-gate items (already gone in CM1) |
| CM3 | 2 | 2 | +0 (sites inside A1; curvature inside B1) |
| CM4 | 2 | 2 | −1 (A2 merges into one misspecification group with U2's model-class part); B1's persistence met by the floor |
| CM5 | 2 | 2 | +0; U1 narrowed; two structural constants (partition, anatomical basis) |
| CM6 | 2 | 2 | +0 (quadratures inside A1) |
| **All six together** | **2** | **2** | **about 7–8**, plus U1 and U2, once §9.1(a)–(e) are settled |

The count holds with every CM part, and the exception list is now shorter than round CK's.

---

## 10. Picks, strongest operations, and slots for round CN

**Most original: CM6.**
- It is the only design that says something new to a *source field* (affective science) rather than only to the join: exact attribution of valence to its Object with no labels; a stakes envelope that predicts where Kuppens et al.'s V varies and that it flattens at satiation; and the formation/use split set against Barrett.
- Its valence functional is not new (CM6-S1), and that is the narrowing.
- CM2's present-gated relevance variables and its exact-weight correction of utility-weighted sampling come second.

**Boldest: CM2.**
- It lets need into live perception and into what comes to mind, gives up decision calibration by an impossibility argument, makes the base layer hold the laws uncoded, and states one line (first-moment neutrality) that every need effect in the join must now pass.
- It is also the design that collides with the host and with CM6 (CM2-S3), which is what boldness costs.

**Strongest operations:**
- **The host: CM1,** with the typed increment restated as the canonical local proper score (CM1-S2) and R″ credited to the excitation literature.
- **The strongest additions:**
  - **CM2's first-moment neutrality,** as the governing law for every need effect;
  - **CM3's read** (regime-gated relations, exact pairwise credit, recall as scheduling), the only answer to the attention gap;
  - **CM4's M4 and the floor,** joined with CM5's design at one constant.
- **CM6's reads** are the strongest readout layer the line has had.

**Slots for round CN (deepening; six):**

| Slot | Starts from | Task |
|---|---|---|
| CN1 | CM1 + all | **The join written once with round CM's parts.** Settle §9.1(a)–(e). Restate the commit's score as the canonical local proper score of each factor's sample space, and D1 in Shao et al.'s terms. Credit R″ to Guo–Ljung, Bittanti et al. and Masreliez–Martin, and narrow it to its placement. Adopt M4 for the dyad. Give the final count and exceptions (target ≤ 8), with U1 and U2 apart. |
| CN2 | CM2 (+ CM3 §9) | **One line for need.** First-moment neutrality stated once and checked against every place need enters (sensor, store, lumping under (R*), imagination, the act). Lieder–Griffiths–Hsu credited, with the exact-weight difference stated as a commitment. CM3's sharpening variant judged against the line. The cross-configuration residual (P2's weakest point) repaired or bounded. |
| CN3 | CM6 (+ CM4, CM5) | **Readouts deepened.** v placed in the rate-of-progress family. Hesp's AC stated exactly. Pattisapu et al.'s circumplex and Itti–Baldi's surprise compared. Tonic affect at satiation: what the join can and cannot give, with Barrett's body budget as the comparison. Relational reads added: CM4's need-gated loop gain, CM5's Watson indices and contingency identity. Separating conditions kept abstract, with nothing run. |
| CN4 | CM4 + CM5 | **The dyad and the body at one constant.** The floor's covariance as the plant's measured motor noise, read through the self-view block. Coverage and persistence derived from it. M4 credited to Rosen and Kaszkurewicz–Bhaya. The local, mean-flow analysis extended where possible to a pathwise statement using R″. |
| CN5 | CM3 | **Composition beyond one reader.** Whether pointer doubling or query accumulation can be had at 0 rules and 0 kinds: for example, derived pointers written by replay as store content priced in rule 1's allocation. Recall that enters later computation as data without double counting, or a proof that scheduling is the most the count allows. rSLDS credited; the capacity of regime-gated nonlinearity against width stated. |
| CN6 | CM5 | **The like-me read in the limit.** D4 restated (her map cancels asymptotically). What Principle 3 keeps (coordinates, gain, range, self before other) set against what Principle 8 costs, as rows. Identity by contingency credited to Movellan and liveness, and narrowed to discrimination among copies. |

---

## 11. Sources checked this round

**Text:**
- Lieder, Griffiths and Hsu, "Over-representation of extreme events in decision making reflects rational use of cognitive resources", *Psychological Review* 125(1):1–32, 2018 (revision PDF from cocosci.dreamhosters.com, converted in /tmp/claude-0/ccm2/uws/; the utility-weighted sampling distribution q̃ ∝ p·|Δu − Δū| and the importance-weight correction, self-normalised).
- Hesp, Smith, Parr, Allen, Friston and Ramstead, "Deeply felt affect: the emergence of valence in deep active inference", *Neural Computation* 33(2):398–446, 2021 (PMC8594962; Eq. 3.1–3.3: AC = (π − π̄)·G_π, β̄ = β − AC; the sign written both ways in §3.3.3).

**Record (abstract, listing or search summary):**
- Shao, Jacob, Ding and Tarokh, *JASA* 114(528):1826–1837, 2019 (arXiv 1711.00136).
- Parry, Dawid and Lauritzen, *Ann. Statist.* 40(1):561–592, 2012; Dawid, Lauritzen and Parry, *Ann. Statist.* 40(1):593–608, 2012.
- Guo and Ljung, *IEEE TAC* 40(8):1376–1387, 1995.
- Masreliez and Martin, *IEEE TAC* 22(3):361–371, 1977.
- Fudenberg, Lanzani and Strack, *Econometrica* 89(3):1065–1098, 2021 (abstract wording).
- Rosen, *Econometrica* 33(3), 1965 (via later summaries).
- Linderman et al., AISTATS 2017 (arXiv 1610.08466).
- Sanford, Hsu and Telgarsky, ICML 2024 (arXiv 2402.09268; Thm 4.2, Cor 4.3; recurrent bound via slides).
- Movellan, ICDL 2005; Butko and Movellan, *Neural Networks* 2010.
- Challenge–response liveness detection (patents and arXiv 2610.16417).
- Carver and Scheier 1990 (summaries of the control-process model of affect).
- Van de Cruys 2017 (*Philosophy and Predictive Processing*); Kiverstein, Miller and Rietveld 2019.
- Joffily and Coricelli, *PLoS Comput. Biol.* 9(6):e1003094, 2013.
- Itti and Baldi, NIPS 2005; *Vision Research* 49(10), 2009.
- Kuppens, Tuerlinckx, Russell and Barrett, *Psychol. Bull.* 139(4):917–940, 2013.
- Pattisapu, Verbelen, Pitliya, Kiefer and Albarracin, arXiv 2407.02474, 2024.
- Brunnermeier and Parker, *AER* 2005.

**Prior reading, not re-checked:** Bittanti, Bolzern and Campi 1990; Bernardo 1979; Kennedy and O'Hagan 2001; Brynjarsdóttir and O'Hagan 2014; Grünwald (SafeBayes); Howard 1966; Polani et al., van Dijk and Polani; Tishby–Polani 2011; Louis 1982; Lange 1995; Deng, Kim, Chiu, Guo and Rush 2018; Xu et al. 2015; Sontag 1981; Minka 2001; Moore and Atkeson 1993; Mattar and Daw 2018; Cross 1978; Kaszkurewicz and Bhaya 2000; Selten 1975; Ljung 1999; Söderström and Stoica 1989; Dhawale, Smith and Ölveczky 2017; Nehaniv and Dautenhahn 2002; Todorov 2009; Kappen 2005; Ortega and Braun 2013; Keramati and Gutkin 2014; Broekens et al.; Moerland, Broekens and Jonker 2018; Yu and Dayan 2005; Smith, Parr and Friston 2019; Marinier, Laird and Lewis 2009; Friston and Frith 2015.

---

## 12. For the operator

Nothing is put to you. Two facts are noted beside open places, for context only:
- **Principle 3 beside Principle 8 and K4:** under CM5's design, her reading of a human face converges to the population human map in her own coordinates. Her lived self-map then matters only for the coordinates, the transient gain and what she can produce. Keeping the read purely "through her own body" (no population bridge) keeps a look-dependent bias. This is a trade between two principles, recorded, not a question.
- **No need-driven availability bias:** with CM2's exact weights, what comes to mind while she weighs an act follows her open needs, but her valuations do not. This differs from the leading cognitive model of availability (Lieder et al.), which explains human bias by approximate weights. It is a derived commitment of the join, recorded beside the line against wishful belief.
