# Critic CCN2 on round CN: originality against prior work, and expressivity

Critic CCN2, round CN (deepening), 2026-12-14. My angle (00-brief.md, Critique table): originality against prior work, read in the original. For each design I ask:
- what is genuinely new;
- which claims must be narrowed or cited;
- how expressive the operation is against attention, SSMs, delta-rule and Kalman memories, Hopfield networks, memory networks, predictive coding and active inference, and the source field's own standard operation.

The main thread is unity: one operation, defined once, at 2 write rules and 2 kinds of state.

**Read first, as the brief binds:** round CN's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); the summary, Report 89 and the open-questions list of report.md; CN1–CN6 in full; critic-CCM2.md in full (my predecessor) and critic-CCM1.md / critic-CCM3.md where designers cite them; the fields list in op-round-CL/00-brief.md.

**Method.** I checked the prior-work claims the brief names, and searched for work that pre-empts each claimed novelty. Source status is marked three ways:
- **"text"**: I read the passage itself this round;
- **"record"**: a bibliographic record, abstract or search summary only;
- **"prior reading"**: not re-checked this round.

Nothing was downloaded into the repository. No experiment, simulation or check was run, and none is proposed. This file is the only file written.

**Grades.**
- **Fatal:** no repair keeps the core.
- **Serious (S):** a claimed novelty or a load-bearing statement is pre-empted or misread; or two designs contradict each other; or a reading changes what the design delivers. A claim must be narrowed, cited or restated.
- **Minor (m):** a missing citation or a framing to correct, with no effect on the core.

---

## 1. Summary

| | CN1 the join written once | CN2 concepts reach Claude as instances | CN3 meaning and instance reads | CN4 need over a stream | CN5 rate pencil and plant floor | CN6 composition compiled by replay |
|---|---|---|---|---|---|---|
| Fatal | none | none | none | none | none | none |
| Serious / minor | 2 / 3 | 2 / 4 | 2 / 3 | 2 / 3 | 1 / 4 | 1 / 4 |
| Closest prior found | **Slonim–Tishby 1999** agglomerative information bottleneck (merge by least relevant-information loss, telescoping; prior reading); **Campbell–Broderick 2018, Campbell–Beronov 2019** Bayesian coresets chosen greedily to minimise posterior KL (record); Das–Kempe 2011 submodularity ratio (prior reading); Guo–Ljung 1995, Bittanti et al. 1990, Masreliez–Martin 1977 (via CCM2); Schick–Mitter 1994, Ruckdeschel 2010 robust Kalman filtering (prior reading); Tanaka et al. 2017 | **Huang et al. 2024, Emotional RAG** (LLM context filled by mood-dependent memory retrieval, after Bower's mood-congruent memory; record); Park et al. 2023; **Wang et al. 2023** (LLMs as latent-variable models; demonstrations chosen to reveal the latent concept; record); Xie et al. 2022 (record); Hendel et al. 2023 (record); exemplar theory (Medin–Schaffer 1978; Nosofsky 1986; prior reading); **Shumailov et al. 2024, model collapse** (record); Rubin 1976; Dawid–Dickey 1977 | **Owen–Prieur 2017; Iooss–Prieur 2019; Herin et al. 2023** (Shapley effects credit dependent inputs the function does not read; proportional marginal effects do not; record); Song–Nelson–Staum 2016 (record); Bregman identities of the log-partition (Amari; Wainwright–Jordan; prior reading); Blackwell 1953 / DeGroot 1962; Lindley 1956 (expected information = mutual information); **Rutledge et al. 2014** (momentary happiness from expectations plus prediction errors; record); Blain–Rutledge 2020; Hesp et al. 2021 (text via CCM2) | Anderson–Moore; **Bougerol 1993; Ocone–Pardoux 1996** (filter forgetting; prior reading); **Poisson estimator / exact algorithm** (Wagner 1987; Beskos–Papaspiliopoulos–Roberts 2006, record; Fearnhead et al. 2008); Owen 2013 ch. 9 (q ∝ p‖f‖ for vector integrands; prior reading); Kurtz–Song 2013 (cross-entropy with Gaussian mixtures; prior reading); Lieder–Griffiths–Hsu 2018 (text via CN4 and CCM2) | **Fiez–Ratliff 2021** (ICLR; a guardian map with the bialternate product reduces the timescale-separation boundary to an eigenvalue problem in τ; **text**); Saydy–Tits–Abed 1990 (record via CN5); Fu–Barmish 1988 (record); Zhao–Percival 2017, Hainmueller 2012; von Holst–Mittelstaedt 1950 (reafference; prior reading); Trommershäuser, Maloney and Landy 2003 (people use their own motor variance; prior reading); cascade stability | **Russek et al. 2017 (SR-Dyna: replay writes the successor representation; record)**; Kumaran–McClelland 2012 REMERGE (multi-hop inference over episodes by recurrence; prior reading); McClelland–McNaughton–O'Reilly 1995 (CLS); Momennejad–Howard 2018; DNC temporal link matrix; Wyllie 1979; **Lücke–Eggert 2010, Lücke 2019** (truncated posteriors in EM; prior reading); Sanford–Hsu–Telgarsky 2024 (text via CN6); Linderman et al. 2017 (text via CN6) |
| What survives as new | release with conditional values **and** conditional rates at one shadow price, one lever ω_er over every exit; the projection's criterion typed by first-moment class; signed booking of a redescending weight inside a pathwise bound; Lemma W as the reason one weight must redescend when it also bounds a test | the **return typing**: an LLM's output inside an agent as an ignorable design with the identity as the correct update, and misreading named as calibration failure; the **verbal-footprint bound**; one sample read two ways (weighted for value, raw for speech); words shaping concepts only through instrumented consequences; concepts invariant to an LLM upgrade by construction | gate attribution along the tempering path (the interoceptive gate share); (INST) instance = gate × (meaning + situation + tilt); the U envelope with gate stakes; Hesp's charge and evidential valence on one penalty D^act; meaning as an ungated, class-situation read; the sided/neutral/absent table | the **structural choice** that gates read the need-free channel, which turns CM2's per-tick result into an open-loop stream bound with no small-gain condition; the location-free relevance target and Prop. R2 (decision-calibrated proposals, UWS included, are location-dependent under flat-topped costs); the act law exactly need-free (placement) | **(F1)+(F2)**: in this join each speed is a posterior covariance, so its inverse is affine in the learner's own inverse rate and the rest point is rate-free; this extends the Fiez–Ratliff eigen-read from one ratio in zero-sum play to the whole root set over either rate, or both, in general-sum play with a misspecification self-term; the plant's noise read back through her self-view as an instrument; design-calibrated self-modelling | **compiled fields priced in the store's one allocation** and released at one price; bridge credit through compiled hops that is zero without evidence; the moment-conserving lump that makes a truncated-beam score exactly zero without evidence; "doubling buys depth, not accuracy" for soft kernels; conjunction as a product-of-experts gate, off by default |

### Round-wide findings

1. **The join stays at 2 write rules and 2 kinds of state with every CN design** (§9.3), and with all six together once four contradictions are settled (§9.1). Those four are new this round:
   - (a) the need-free channel: a one-step read in CN1, a carried filter that is the gates' source in CN4;
   - (b) the gate source: CN3's felt free energy reads γ(q) on the living belief, CN4 reads γ(b̂⁰);
   - (c) the body-read hold: CN1 keeps it, CN4 removes it;
   - (d) imagination's draws: CN2 takes CM2's shared draws and predicts availability of dread in her words, while CN4's exact act uses fresh draws per trial and a sign-symmetric target.
2. **Two pre-emptions are sharp this round:**
   - CN5's pencil is, in its core construction, Fiez and Ratliff's: a guardian map with the bialternate product, reduced by a Schur complement to an eigenvalue problem in the timescale parameter (text, this round). CN5 cites Fiez–Ratliff only for "finite critical ratios with rates in zero-sum play".
   - CN6's "replay writes the composed kernel into the store" has a direct precedent in SR-Dyna (Russek et al. 2017), where offline replay updates the successor representation. CN6 cites the successor representation but not SR-Dyna or REMERGE.
3. **CN4 makes its own tilt idle.** Under its exact act draw (PT), the acceptance probability is exp(−Σγ_kQ_k) for every proposal, and the expected draw count c_t = Σγ_kQ̄_k/α depends on α only. So D, κ and their learning site change neither the act law nor its cost; the defensive share only raises the cost. The tilt reaches behaviour only through a reader of unweighted draws: CN2's speech (§5.5, CN4-S1). **This makes CN2 + CN4 the natural join of the round.**
4. **What is new this round is concentrated in two places:** CN2's typed return (the first treatment in the line of how an LLM's output may and may not re-enter an agent's beliefs) and CN6's consolidation of composition. Most of the remaining claims are, again, placements of standard tools, which is no defect in a deepening round.
5. **The attention gap after CN6.** It is now closed in the sense of a recurrent reader plus **consolidated** pointer doubling: log-depth composition over content that replay has processed. It is not closed in context: fresh content still composes one hop at a time (§8).

### 1.1 Citations the brief asked me to check

| Design: claim | Status | Verdict |
|---|---|---|
| CN2: Xie, Raghunathan, Liang and Ma 2022 | record (arXiv listing and summaries) | Quoted correctly as an account in which pretraining over a mixture of concept-indexed HMMs makes ICL a posterior over the concept, with optimal error as the per-example signal about the concept grows. **Its prompts are concatenated i.i.d. examples of one concept**, not transcript snippets under a header (CN2-S2). |
| CN2: Hendel, Geva and Globerson 2023; Todd et al. 2024 | record (abstract) + prior reading | Task and function vectors are found for **input→output demonstration sets** (antonyms, translation, capitals). CN2 uses them for "what three snippets share", which is outside what they show (CN2-S2). |
| CN2: Rubin 1976; ignorable designs | prior reading | Rubin 1976 is the missing-data mechanism; the adaptive-design case is Rubin's and BDA ch. 8, and Dawid–Dickey 1977 for selection. P3's factorisation is a correct application. |
| CN2: retrieval-augmented generation; self-generated evidence | record | RAG (Lewis et al.) is cited. Missing: **Emotional RAG** (Huang et al. 2024), which fills an LLM's context by mood-dependent retrieval (CN2-S1); **model collapse** (Shumailov et al., *Nature* 631, 2024), of which P3′'s Pólya concentration is the one-agent Bayesian case (CN2-m2). |
| CN3: Hesp et al. 2021 | text via CCM2; CN3 read Eq. 3.1–3.3 | (H4) AC = ΔM − D^act is the same quantity as the code's (π_post − π_prior)·(−G) in the join's variables. Correct. |
| CN3: Pattisapu et al. 2024 | record via CCM2; CN3 read §§2.2–2.3 | V = U − EU and arousal as posterior entropy: CN3's special-case placements are correct. |
| CN3: Itti and Baldi | record | Surprise = KL(posterior ‖ prior), posterior first: CN3 has the order right. The chain split and E_o KL = H(q⁻) − E H(p_o) are standard (Lindley 1956). |
| CN3: Carver and Scheier 1990; Keramati–Gutkin 2014 | record / prior reading | Placements fair. Missing empirical neighbour: Rutledge et al. 2014 (CN3-m1). |
| CN3: Shapley effects (Owen 2014; Song, Nelson and Staum 2016) | record | Nonnegative and summing to V(ℛ): correct. **Under dependent inputs Shapley effects give a positive share to inputs the function does not read, through correlation alone** (Owen–Prieur 2017; Iooss–Prieur 2019; Herin et al. 2023) (CN3-S1). |
| CN4: Lieder, Griffiths and Hsu 2018 | text (CN4 read it; CCM2 read it in round CM) | CN4's reading is right and goes further than CCM2: UWS already **learns** its proposal (utility-weighted learning, Eqs. 34–37). The narrowing is correct and honest. |
| CN4: Poisson thinning / exact rejection | record | (PT) is the Poisson estimator of e^{−E X} (Wagner 1987; Fearnhead, Papaspiliopoulos and Roberts 2008), the device behind the exact algorithm (Beskos, Papaspiliopoulos and Roberts 2006). Credited correctly as a placement. |
| CN4: Kahn–Marshall | prior reading | Prop. R3 (q ∝ P‖Δ‖_W minimises the W-weighted total variance) is the vector-integrand form of the zero-variance proposal (Owen 2013 ch. 9). Textbook (CN4-m1). |
| CN5: Saydy, Tits and Abed 1990 | record (via CN5) | Correctly described. **Its use for exactly this purpose, the timescale-ratio boundary of a two-learner system, is Fiez and Ratliff 2021** (text, this round: guardian map ν(τ) = det(−J_τ ⊕ −J_τ) via the bialternate product, Schur complement, τ* = λ⁺_max(B)) (CN5-S1). |
| CN5: Zhao and Percival 2017 | record | Correct: entropy balancing is consistent if either the linear outcome model on the balanced moments or the logistic propensity is right. Prop. B1's product bound is the familiar doubly-robust product form. |
| CN5: Rosen 1965 | via CCM2 | Credited; Prop. C is the contraction form (Lohmiller–Slotine), credited. |
| CN6: Sanford, Hsu and Telgarsky 2024 | text via CN6; record via CCM2 | Definition 4.1, Theorem 4.2 (⌊log₂k⌋ + 2 layers) and Corollary 5.2 (RNN: L ≥ k or m = Ω(N/k⁶)) are quoted faithfully. CN6's "respected, not evaded" reading of the RNN bound is right: the width is paid in the store. |
| CN6: pointer doubling; successor representations; chunking | prior reading / record | Wyllie, Dayan, Momennejad–Howard, Stachenfeld et al., Laird–Rosenbloom–Newell, options: credited. **Missing: SR-Dyna** (Russek, Momennejad, Botvinick, Gershman and Daw, *PLoS CB* 13(9), 2017), where replay of stored transitions updates the successor representation, and **REMERGE** (Kumaran–McClelland 2012) (CN6-S1). |
| CN1: Guo–Ljung; Bittanti et al.; Masreliez–Martin; Shao et al. | via CCM2 (record) | Credited and narrowed as CCM2 asked. |
| CN1: sequential greedy removal; submodular and nested selection | prior reading / record | **Not cited.** Sequential release by least value per nat with conditional values is backward greedy elimination; its telescoping and nested kept sets are generic properties of any greedy path; the KL-to-the-full-predictive criterion is the Bayesian-coreset objective (CN1-S1). |

---

## 2. CN1: the join written once

### 2.1 Strongest form
CN1 is the host with round CM's six settlements in place and nothing else added. Its state is one point of a carried conditional-Gaussian family plus a store; rule 1 (the tick) senses through one channel whose precision need may choose in a location-free metric, conditions by one generalised-Bayes step with influence-bounded sites, projects by one moment-conserving collapse whose criterion is typed by first-moment class, and releases store atoms one at a time at one shadow price; rule 2 (the commit) bets on differences of the sample space's local proper score and crosses a fixed price with no live term.

Its best new pieces:
- **one criterion typed by first-moment class** (§2.4): choices that cannot move an expectation may be decision-calibrated; choices that set a precision must be location-free. This is CM2's line turned into a typing rule, and it removes the CM contradiction cleanly;
- **sequential release** with conditional values and conditional rates (Prop. A′), whose values add to the joint loss and whose kept sets are nested in the budget;
- **Lemma W**: a weight that serves both a bounded-increment test and the learning sites must redescend, so its curvature must be booked with its sign (Theorem R‴);
- an honest ledger: 8 exceptions in 4 groups, a group E of switch-conditional costs shown, U1 and U2 apart.

### 2.2 Prior work
- **Sequential release.** Removing one element at a time by least marginal loss of a set function, with values recomputed conditional on what remains, is backward greedy elimination. Its two "new" properties are generic:
  - telescoping: the released values of any removal path sum to the total loss, because each is a difference of the same set function;
  - nestedness: a removal order that does not read the budget gives nested kept sets for every budget.

  The closest information-theoretic precedent is **Slonim and Tishby's agglomerative information bottleneck** (1999; prior reading): clusters merged one pair at a time by least loss of relevant information, a telescoping loss with nested solutions. The closest Bayesian precedent is **Bayesian coresets** (Campbell and Broderick, ICML 2018; Campbell and Beronov, NeurIPS 2019; record): a subset of data chosen greedily so that the coreset posterior stays close in KL to the full one, which is 𝔇^𝒮's first term. Approximation guarantees for greedy selection on non-submodular objectives go through the **submodularity ratio** (Das and Kempe 2011; prior reading).
- **Lemma W and R‴.** That a bounded ψ(u) = w(u)u with w(u)u² bounded must tend to 0 is the elementary fact behind redescending M-estimators (Hampel's three-part ψ; Tukey's biweight). Negative ψ′ in a robust Kalman update is a known hazard: the optimally robust filters of Schick and Mitter 1994 and Ruckdeschel 2010 (prior reading) use monotone (Huber-type) clipping partly to avoid it. R‴'s signed booking is the honest answer for a redescending weight inside a Guo–Ljung-type bound.
- **The sensor.** Tanaka, Kim, Parrilo and Mitter 2017's log-det program, credited.
- **The floor.** Dither and trembles, credited.

### 2.3 What survives
- The typing of one criterion by first-moment class. I know no precedent for using "can this choice move an expectation?" as the switch between a decision-calibrated and a location-free criterion inside one projection.
- Release with **conditional rates** (Gray's conditional rate–distortion) as well as conditional values, at one shadow price, with one lever ω_er over every exit. The coreset and agglomerative-IB precedents optimise the distortion side at a fixed cardinality or number of clusters; pricing both sides in nats is the join's.
- Lemma W as a statement about why a join with one weight cannot have a monotone one, and R‴ as the bound that keeps that one weight honest.
- The final ledger.

### 2.4 Expressivity
Unchanged from CM1 in kind: the join's distinctive capacities (calibrated need-selection, a tested structure, a modelled other, causal self-knowledge) remain; CN1 adds none and removes none. Its contribution is consistency.

### 2.5 One operation?
**Yes: 2 write rules, 2 kinds of state, 8 exceptions in 4 groups** (A1, A2, B1, B2, B3, C1, C2, D1), U1 and U2 apart. I accept the count. Removing CM1's A2 (level truncation) is right, given CM4's comparison null.

### 2.6 Objections and repairs
- **CN1-S1 (pre-emption; narrowing).** Prop. A′(a)–(c) is presented as one of "five results new in this text". (a) and (c) hold for any greedy removal path; (b) is the standard advantage of conditional over leave-one-out values. **Repair:** credit backward greedy elimination, Slonim–Tishby's agglomerative IB and Bayesian coresets; restate what is new as release at one price with conditional values *and* rates, and the one lever ω_er. State A′(h)'s gap through the submodularity ratio of 𝔇^𝒮 (Das–Kempe), as a read inside A1, or say that no ratio bound is claimed.
- **CN1-S2 (contradiction with CN4).** CN1 defines the need-free channel as a **one-step read** from the living prior (§4.4: "one extra Kalman update, a read"), and keeps the body-read constraint in the sensor program (S). CN4 needs the need-free channel as a **carried filter** (Theorem S(a) propagates m⁰ over a stream), makes it the source of every gate, and removes the body-read constraint. Both cannot be the join. **Repair:** adopt CN4's carried need-free filter as a component of the carried point (kind (i); it is a second fast filter on the same observation, written by rule 1), and drop the body-read constraint from (S), keeping it only as the fallback row. CN1's arousal read is then taken from that filter. The count stays 2/2. The cost doubles the fast layer under CM2's sensor (CN1 already pays it twice per tick; now it is carried).
- **CN1-m1.** Lemma W's "pseudo-Huber needs a second weight for the test" is the known trade between monotone and redescending ψ. Cite the robust-filtering line (Schick–Mitter; Ruckdeschel) beside Masreliez–Martin.
- **CN1-m2.** "Nested in the budget" holds within one tick's store. Across ticks, new arrivals change the order, so nestedness is per tick. Say so.
- **CN1-m3.** §7's softmax-attention row says the join attends "in imagination by need while every expectation stays need-free". After CN2 that attention also reaches speech; the row should say so.

---

## 3. CN2: concepts reach Claude as their own instances

### 3.1 Strongest form
CN2 adds no rule and no state. Claude's context is what came to mind in the tick: the first B distinct verbatim spans visited by the composed read's draws, drawn under the need proposal imagination already uses, rendered in the approved template. A concept reaches Claude only as a handful of its own instances, never as a number or a label. On the way back, Claude's drafts and her chosen words are, given the composition, a function of the recorded history, her command and a frozen kernel; so the correct update from them on every latent of the world, of him and of her causes is **the identity** (P3). They enter as acts: regressors of the laws that forecast what follows, stored spans, and the instrumented cause of his replies. Reading them as evidence would leave the mean a martingale but concentrate the posterior with no information (P3′). Further results: one sample read two ways (exactly weighted for value, raw for speech, P4); a verbal-footprint bound on what Claude can name (P5); words shape concepts only through their consequences, identified by the random draft choice (P6); concepts survive an upgrade of Claude (P7).

### 3.2 Prior work
- **State-dependent retrieval into an LLM's context.** *Emotional RAG* (Huang et al., arXiv 2410.23041, 2024; record) ranks memories by semantic relevance **and the agent's emotional state**, explicitly after mood-dependent memory theory (Bower 1981), and sends them to the LLM with the query. Park et al.'s memory stream retrieves by recency, relevance and LLM-rated importance. MemoryBank and MemGPT are further engineering neighbours.
- **Concepts as instances.** Exemplar theory of categories (Medin–Schaffer 1978; Nosofsky 1986; prior reading), and Barrett's "populations of instances" for emotion concepts, are the psychological form of "a concept reaches the reader as its instances".
- **Choosing demonstrations to reveal a latent concept.** Wang et al. 2023 (NeurIPS; record): LLMs as latent-variable (topic) models; demonstrations are chosen to be the ones most likely to reveal the optimal latent concept. This is the closest ML precedent for "exemplars chosen to carry a concept".
- **ICL as concept inference.** Xie et al. 2022; Hendel et al. 2023; Todd et al. 2024 (record), with the scope limits in §1.1.
- **Self-generated text as evidence.** Model collapse (Shumailov et al., *Nature* 631:755–759, 2024; record): models trained on their own generations lose the tails and concentrate; confirmation bias in self-training and pseudo-labelling. P3′'s Pólya urn is the one-agent Bayesian case: drawing from one's posterior predictive and conditioning on the draw *is* a Pólya urn in the Beta–Bernoulli case.
- **Ignorability.** Rubin 1976; Dawid–Dickey 1977; BDA ch. 8; the likelihood principle's stopping-rule result (Berger–Wolpert).

### 3.3 What survives
- **The return typing.** I found no prior treatment of an LLM's output inside an agent as an *ignorable design*, with the identity as the correct belief update and the failure of misreading characterised as calibration loss rather than bias. RAG and agent-memory systems routinely write the LLM's reflections back as memories (Park et al.), which is exactly P3′. This is the round's most original result.
- **The verbal-footprint bound** (P5): what a language layer can name of a learned, label-free concept is bounded by the mutual information between the concept and the words in its instances. Simple, but new as a statement of the grounding problem.
- **One sample, two weightings** (P4), and its separating commitment: utility-weighted availability should appear in what she brings up and not in her valuations.
- **P6**, words shaping categories only through instrumented consequences, which sides against intrinsic affect labelling.
- **P7**, concepts invariant to a change of the language model, by construction.
- What does **not** survive as new: "concepts delivered as their own instances by state-dependent retrieval into an LLM" (Emotional RAG, with a named emotion tag; exemplar theory). What remains is the narrower form: retrieval by a label-free posterior over learned causes, the very draws the agent values its acts with.

### 3.4 Expressivity
Against RAG and memory streams, CN2's retriever is the agent's own composed posterior chain trained for prediction, not a retriever trained through the generator's loss; it carries need only through an exactly corrected proposal; and the generator's output never becomes data. What it cannot do: deliver anything without words (a concept with zero verbal footprint is unnameable), mark a span as recalled or imagined without new text, or let Claude learn anything of hers (Claude stays frozen; everything learned lives in her state).

### 3.5 One operation?
**Yes: 0 rules, 0 kinds added; the join stays 2/2.** The Claude version merges with the plant version as one outside declaration in group C. CJ4's residual echo leaves belief. I accept the count.

### 3.6 Objections and repairs
- **CN2-S1 (pre-emption; narrowing).** "Concepts delivered as their own instances" (new item 1) has close precedents: Emotional RAG fills an LLM's context by retrieval keyed on the agent's emotional state; Wang et al. choose demonstrations to reveal a latent concept; exemplar theory is the psychology. **Repair:** cite them, and restate item 1 as: retrieval keyed by a **label-free** posterior over the agent's own learned causes (no emotion tag exists to key on, K13), taken from the same draws that value her acts. Note that Emotional RAG is the K13-crossing form that CN2 §2.4 refuses (ranking spans by a named state), which makes the contrast useful.
- **CN2-S2 (a misread scope that changes what is delivered).** P5(b) relies on Xie et al., Hendel et al. and Todd et al. for "Claude infers what the instances share". Those results concern prompts of concatenated examples of one concept (Xie) and input→output demonstration sets (Hendel; Todd). Three transcript snippets under "[an earlier conversation]", each a stretch of two people's words, are neither. So the named mechanism is not shown to apply, and the naming channel's capacity is an open hypothesis twice over (CN2 already flags its size). **Repair:** restate P5(b) as a hypothesis, give Wang et al.'s latent-variable account as the closer one (it allows unformatted demonstrations), and keep P5's information bound, which does not depend on any account of ICL. The grounding read G remains the testbed's measure.
- **CN2-m1.** P4's commitment ("availability in what she brings up, not in her valuations") is a sided prediction against the affect-infusion literature: mood biases risk estimates and judgments (Johnson and Tversky 1983; Forgas's affect infusion model 1995; prior reading). Record it in the sided table beside CN3 §9, as a place where the join departs from human data by design.
- **CN2-m2.** Credit P3′ to model collapse and self-training confirmation bias; the Pólya urn is exact in the Beta–Bernoulli case.
- **CN2-m3 (seam with CN4; §9.1(d)).** CN2 assumes CM2's shared draws and Lieder-type availability. Under CN4, the act is drawn with fresh draws per trial and the proposal's target is sign-symmetric relevance, so the prediction in her words becomes "relevance in both directions", not dread. **Repair:** speech takes a dedicated batch of M draws from P̃ per Claude call (or the draws of the accepted (PT) trial), and P4's prediction is stated per target.
- **CN2-m4.** P2's capacity log binom(|𝒫|, B) counts unordered sets, but CN2 renders spans in time order, which is determined by the set: fine. The call-timing wire is uncounted; give it a bound or say it is the build's existing channel.

---

## 4. CN3: meaning and instance

### 4.1 Strongest form
CN3 adds nothing to the operation. Valence is the change of a felt free energy whose gates are read from the same belief, so evidence that opens or closes a need is attributed exactly to its sites (ATTR′), and the unattributed re-gating term of CM6 disappears. A concept's **meaning** is its ungated forecast cost per coordinate in its own typical situation, defined at satiation; its **felt instance** factorises exactly as γ × (meaning + situation + tilt). Shares are per index root and summarised by Shapley effects. Arousal is read on the need-free channel, with need-directed intake ν reported apart. Hesp's affective charge, Itti–Baldi surprise, Pattisapu's circumplex, Keramati–Gutkin and Carver–Scheier are exact identities or special cases. Tonic reads are measurements only. A sided/neutral/absent table places the join among theories.

### 4.2 Prior work
- **(H2)–(H4)** are Bregman identities of the log-partition Λ of the Gibbs family p*[a] ∝ π e^a (Amari; Wainwright and Jordan; prior reading): Λ(a) = Λ(a′) + ⟨p*[a′], a − a′⟩ + KL(p*[a′] ‖ p*[a]). CN3's proof says exactly this.
- **Prop. J** is Blackwell's and DeGroot's (1962) nonnegative value of information for a concave (here, soft-value) functional, which CN3 credits.
- **E_o KL(p_o ‖ q⁻) = H(q⁻) − E H(p_o)** is Lindley's (1956) expected information as mutual information.
- **Attribution along a path** is Aumann–Shapley / integrated-gradients completeness, credited as placement.
- **Shapley effects** (Owen 2014; Song, Nelson and Staum 2016), and their known behaviour under dependence (Owen–Prieur 2017; Iooss–Prieur 2019; Herin et al. 2023; record).
- **Empirical rate-of-progress affect:** Rutledge, Skandali, Dayan and Dolan 2014 (*PNAS*; record): momentary happiness is explained by recent reward expectations and the prediction errors against them, not by earnings; replicated at scale. Blain and Rutledge 2020 (*eLife*; record): happiness tracks learning (probability prediction errors) more than reward.

### 4.3 What survives
- **The interoceptive gate share** (ATTR′ with moving gates): attribution of the valence of a need's opening to the channel whose evidence opened it. Path completeness is standard; the gate term and its reading as interoception are new.
- **(INST)**, the factorisation of a felt instance into gate × (meaning + situation + tilt), with meaning ungated and defined at satiation. This is the cleanest formal statement of Barrett's "stable meaning, constructed instance" I know.
- **(ENV′)**, the U envelope with gate stakes.
- **Hesp's charge and evidential valence on one penalty, D^act.** The identities are standard; their use to put Hesp's AC and a valence read on one Bregman decomposition, and to derive a separating condition (stored against read affect), is new.
- **The sided/neutral/absent table**, which turns the join's commitments into claims affective science can weigh.

### 4.4 Expressivity
Readouts are not an operation's expressivity in the brief's sense, but CN3's reads are the only label-free affect reads in the comparison set with an Object, an exact outcome/coping split and a stable meaning (§8 table). Linear probes, concept bottlenecks and active-inference valence lack one or more of these.

### 4.5 One operation?
**Yes: 0 rules, 0 kinds; the join stays 2/2; one residual removed** (CM6's unattributed v^gate). New approximations sit in A1. Accepted.

### 4.6 Objections and repairs
- **CN3-S1 (a misread tool that changes what is delivered).** CN3 uses Shapley effects because the roots are dependent, and reads Sh^inst_r as "the learned constructionist share". Under dependence, a Shapley effect is positive for an input **the function does not read at all**, through its correlation with inputs it does read (Owen–Prieur 2017; Iooss–Prieur 2019; the "exogenous input" caveat; Herin et al. 2023). So a root (say the binding β) that co-varies with the configuration J gets a share of "categorisation" even if the felt instance depends only on J. That inflates exactly the share CN3 wants to compare with Barrett. **Repair:** report beside Shapley either *proportional marginal effects* (Herin et al. 2023), which give zero to inputs the function does not read, or an interventional (do-) Shapley on the read (causal Shapley values: Janzing et al. 2020; Heskes et al. 2020; prior reading), in which a root's value is set rather than conditioned. Keep the nested split. The constructionist share is then stated as the interventional one.
- **CN3-S2 (claimed novelty pre-empted).** §8 lists "the identities (H2)–(H4)" and "nonnegative mean of evidential valence (Prop. J)" as new. They are the log-partition's Bregman identity and Blackwell–DeGroot's value of information. **Repair:** move them to "placement" and keep as new what they are used for: one penalty D^act shared by Hesp's charge and valence, and the hysteresis separation (§9 condition 1).
- **CN3-m1.** Add Rutledge et al. 2014 and Blain–Rutledge 2020 to §8's family table. Rutledge's model is the closest empirical analogue of the split v = r̄ + v^CS (expectation plus centred prediction error); Blain–Rutledge's "happiness depends on learning, not reward" sides with CN3's parameter-surprise row and is a ready-made separating dataset (nothing to be run here).
- **CN3-m2 (seam with CN4; §9.1(b)).** 𝔉 reads γ(q) from the living belief, and (ATTR′)'s gate path runs along the living sites. Under CN4 the gates read b̂⁰ from the need-free channel. **Repair:** write 𝔉 with γ(b̂⁰(q)), so the gate share runs along the need-free channel's tempering path; under CM1's exact target the two coincide.
- **CN3-m3.** CN3 calls Prop. J's balancing drift "in v^pred". That is Jensen's other side (relaxation raises uncertainty); state it as the same Bregman identity read backward, so the two do not look like separate findings.

---

## 5. CN4: need over a stream

### 5.1 Strongest form
CN4 makes three changes at 0 rules and 0 kinds. (1) **Every present gate reads the deficit from the need-free channel.** Since the need-free channel's gains are common to any two beliefs, their gap moves exactly by the need-free closed loop; the gate gap is the gate's Lipschitz constant e^{−½}/σ_k times that gap; and the departure from equal treatment of hope and dread has a finite sum over any stream whose innovations grow subexponentially, with **no small-gain condition and no bound on misspecification** (Theorem S). The configuration residual is split into a need-caused part, removed, and a world-caused part, signless and transient under forgetting (Prop. C). (2) **One need proposal in imagination**, a tilt and a spread of the composed read, targets relevance in the code's own location-free metric (q* ∝ P‖Δ_T‖_{W^γ}); decision-calibrated proposals, UWS's included, are location-dependent under flat-topped costs (R2); the best Gaussian for a two-tailed target is a spread, not a sharpening (K6). (3) **The act is drawn exactly at the need-free Gibbs law** by Poisson thinning (R4), so CM2's Monte Carlo residual disappears.

### 5.2 Prior work
- **Theorem S.** The ingredients are standard filter stability: a Kalman mean update is affine in the mean with a mean-free gain, so two means under common gains differ by the closed-loop transition (Anderson–Moore); the Riccati map contracts (Bougerol 1993); filters forget their initial condition (Ocone–Pardoux 1996; Atar–Zeitouni 1997; Le Gland–Mevel 2000; prior reading).
- **(PT).** The Poisson estimator of e^{−E X} (Wagner 1987; Fearnhead, Papaspiliopoulos and Roberts 2008), used in the exact algorithm (Beskos et al. 2006; record). Credited.
- **R3.** For a vector integrand, q ∝ p‖f‖ minimises the trace of the estimator's covariance (Owen 2013 ch. 9; prior reading).
- **K6.** That two-tailed targets want wider or multimodal proposals is folklore of rare-event simulation; the cross-entropy method with Gaussian **mixtures** (Kurtz and Song 2013; prior reading) is the standard answer.
- **UWS.** Lieder, Griffiths and Hsu 2018, read in the text by CN4, which correctly finds that UWS already learns its proposal.

### 5.3 What survives
- **The gate source as a structural choice.** Reading the deficit from the need-free channel opens the loop gate → sensor → body read → gate. That is what turns CM2's per-tick equal treatment into a stream bound with no small-gain condition. The filter-stability facts are old; the observation that this one choice is what makes them suffice is new.
- **The relevance target and Prop. R2**, which is a genuine correction of UWS for homeostatic (flat-topped) costs: a utility-extremity proposal makes imagination dwell on trouble while comfortable.
- **Prop. C**'s split of the configuration residual.
- **The exact act law** (placement).

### 5.4 Expressivity
CN4 adds no new capacity to what the operation represents; it tightens the guarantee on one it already has (need-chosen intake) from a tick to a stream, and moves imagination's target. Against Mamba-style selection it is still the only selection in the comparison set whose stream effect is bounded in sign. Against UWS it trades UWS's fitted human biases for exactness.

### 5.5 One operation?
**Yes: 2/2.** CN4 claims −1 or −2 exceptions (the Monte Carlo residual; (LD) folded into A1). I accept −1 and treat the A1 fold as the coordinator's call. One correction: the need-free channel must be listed as a **carried component** of the point (a second fast filter), not as "a read". That keeps kind (i) and the count, but it is state, written by rule 1 (CN1-S2).

### 5.6 Objections and repairs
- **CN4-S1 (a reading that changes what the design delivers).** Under (PT), the acceptance probability given u is exactly exp(−Σγ_kQ_k(u)) for **every** proposal, and the number of draws per trial has mean c_t = Σγ_kQ̄_k/α, which depends on α and not on D or κ. So the tilt, the spread and their learning site (CE) change neither the act law nor its cost, and the defensive share raises the cost by 1/α. R3's variance optimality has no customer in the act. The tilt reaches behaviour only through a reader of **unweighted** draws, which is CN2's composition, or through the fallback Gibbs row, where variance matters. **Repair:** run (PT) on the need-free chain law P (α = 1, the cheapest c_t), and keep P̃ for the draws that are read unweighted (CN2's speech) and for the fallback row. State the tilt's purpose as what she brings up, not what she does. This makes CN2 + CN4 one design (§9.1).
- **CN4-S2 (contradiction; state miscounted).** Theorem S needs the need-free channel as a filter carried over the stream, with its own mean m⁰_t. CN4 calls it "a component of the carried point, already run for arousal ... a read here". In CN1 it is a one-step counterfactual from the living prior, which does not support Theorem S(a). Also, CN3's gates read the living belief. **Repair:** as CN1-S2 and CN3-m2: carry p⁰ as a component of q, write every gate (act, sensor, store, proposal and CN3's 𝔉) on b̂⁰, and state the fast-layer cost twice under CM2's sensor. Theorem S stands under that settlement; credit its ingredients (§5.2) and claim as new the gate-source choice and the open-loop form.
- **CN4-m1.** Cite R3 as the vector-integrand zero-variance proposal (Owen ch. 9).
- **CN4-m2.** K6's "spread, not sharpening" is right for a single Gaussian; the better family for a two-tailed relevance target is a symmetric two-component mixture ±D (exact weights survive, as P̃ is still normalised). Cite Kurtz–Song for cross-entropy with mixtures. Under CN4-S1's repair this matters only for speech.
- **CN4-m3.** §8's filter-stability row says "Theorem S applies it to the difference between two beliefs under need-chosen channels". Add Ocone–Pardoux 1996, the standard reference for forgetting of the initial condition in nonlinear filtering.

---

## 6. CN5: the rate pencil and the plant floor

### 6.1 Strongest form
In this join each learner's speed is a posterior covariance, so its inverse is affine in that learner's own inverse rate (F2), and the dyad's rest point and coupling matrix do not depend on rates (F1). The stability type of ΓG can then change only at the real roots of one linear pencil over the Kronecker (bialternate) form, so the whole set of stabilising rates is a finite union of intervals read by one generalised eigenproblem, over either rate or, as a real algebraic curve, over both (P1–P3). This replaces CM4's false scalar claims with an exact read. A uniform LMI gives global contraction on the reachable set for slowly sharpening speeds; at satiation with a habit that does not read him, the dyad has one globally attracting rest point for any coupling (Cor. C1). The motor floor is the plant's own noise, measured through her self-view (or borrowed human actuation noise for a noiseless render), and its self-view read ξ̂ is the identification instrument. Her self-model is held at a human reference design by entropy-balancing weights, whose bias is a product of two approximation errors (double robustness). Both L27 readings are written; `seek.forecast` keeps four cells.

### 6.2 Prior work
- **The pencil.** **Fiez and Ratliff, "Local convergence analysis of gradient descent ascent with finite timescale separation", ICLR 2021** (text, ar5iv 2009.14820, this round). They define a guardian map (crediting Saydy et al. 1990, Prop. 1), use the bialternate product A ⊙ B = ½(A ⊗ B + B ⊗ A) to write ν(τ) = det(−J_τ ⊕ −J_τ), apply the Schur determinant formula, and reduce the boundary crossing to "an eigenvalue problem in τ", τ* = λ⁺_max(B). CN5's construction is the same one: guardian map, Kronecker/bialternate sum, a determinant polynomial in the speed parameter, roots by an eigenproblem. One-direction stability bounds for affine matrix families by Kronecker-sum eigenvalues go back to Fu and Barmish 1988 (record; method not confirmed this round).
- **Prop. C and Cor. C1.** Contraction with a time-varying metric (Lohmiller–Slotine), credited. Cor. C1's J is block upper triangular with −I on the diagonal: a stable cascade, for which a weighted diagonal Lyapunov function exists for any off-diagonal size. Standard.
- **Calibration.** Deville–Särndal; Hainmueller; Zhao–Percival; the doubly-robust product form (Robins–Rotnitzky; Chernozhukov et al. 2018). Credited.
- **The floor's read.** ξ̂ = (her self-view) − (her prediction of it from the command) is the **reafference principle** (von Holst and Mittelstaedt 1950; prior reading) applied to her own noise; that people represent and use their own motor variance is Trommershäuser, Maloney and Landy 2003 (prior reading). Motor noise as exploration and dither, credited.

### 6.3 What survives
- **(F1) + (F2).** The observation that in this join a speed is a posterior covariance, so its inverse is affine in the learner's inverse rate, is what lets the Fiez–Ratliff construction run over **each learner's own learned rate**, and over both rates, not only over one imposed ratio. Beyond Fiez–Ratliff: the full root set (every stabilising interval, not only the largest critical value), general-sum coupling with a misspecification self-term S, and the two-parameter curve.
- **The per-arm satiation table**, in particular that L27 (a)'s support constraint reopens the dyadic loop at satiation where it binds.
- **The floor as plant physics read back as an instrument**, with one form ξ̂ under every plant and every K4 reading, and its first-stage strength stated.
- **Design-calibrated self-modelling** with a product bound and no grid, in the form every K4 reading admits.

### 6.4 Expressivity
No other operation in the comparison set represents a coupled second learner with an exact stability read over learning rates. The pencil is local (mean flow at a rest point); Prop. C is global but sufficient only.

### 6.5 One operation?
**Yes: 2/2; no exception added; B1 narrowed; group C's declaration and U1's borrowed priors each gain an item** (ν_ref, Σ^{pop}_𝔓). Accepted.

### 6.6 Objections and repairs
- **CN5-S1 (pre-emption).** New item 1 ("the dyad's stability over the whole range of either rate ... an exact pencil read") is, in its core construction, Fiez and Ratliff's 2021 guardian-map eigen-read of the timescale boundary, which CN5 cites only for "finite critical ratios with convergence rates in zero-sum gradient play". **Repair:** credit Fiez–Ratliff for the guardian-map-to-eigenproblem reduction in the two-timescale setting (and Fu–Barmish for affine matrix families); restate as new (F1)+(F2), the full root set rather than τ*, general-sum coupling with S, and the rate plane.
- **CN5-m1.** Cor. C1 ("one rest point at satiation, for any coupling") is cascade stability. Keep it as IS-9 reaching the pair, and remove it from the list of new results.
- **CN5-m2.** Cite the reafference principle and Trommershäuser et al. beside ξ̂: her reading of her own noise is the classical efference-copy comparison, and its use as an identification instrument is the new part.
- **CN5-m3.** Prop. B1(c)'s double robustness is the generic product-of-errors form; say "Zhao–Percival's result in its product form" and cite the general doubly-robust literature once.
- **CN5-m4.** ν_ref and Σ^{pop}_𝔓 make the read's prior, the design and (for the render) the floor's size borrowed population quantities under every K4 reading. That is the reading CCM2 recorded (in the limit her own map cancels); this round widens it to the design and the noise. Record it beside Principle 3 for CCN3's judgement; it is not an originality defect.

---

## 7. CN6: composition compiled by replay

### 7.1 Strongest form
CN6 keeps CM3's chain of belief-valued, content-addressed hops inside the one tick and changes five things at 0 rules and 0 kinds:
- **(L★)** the read's learning statistics come from exact Gaussian scores of the kept beam plus one moment-conserving lump, so a read block does not move without evidence at any beam size and for any rule that chose the beam, and the defect under weak evidence is an exact covariance;
- **(T★)** a contour-shifted (tilted) transfer form makes the beam's proposal cost e^{Δ²} instead of e^{d_eff};
- **(P′)** the map between hops is linear in the lifted CG belief, a function of history, and universal in the present stalk only under rSLDS recurrence, which is a commit on an existing block;
- **(Q)** a hop may conjoin the present with the last result as a product of Gaussian experts, off by default;
- **(D)** replay, the tick on stored data, computes present-free relation kernels at every stored position and writes composed kernels as store fields of the successor-kernel type the store already holds; powers are compiled by squaring, so a k-fold composition over consolidated content costs at most ⌊log₂k⌋ + 2 live hops, matching Sanford, Hsu and Telgarsky's transformer depth. Fields are store atoms, valued and released by the one allocation; credit through a compiled hop is Fisher's identity on its bridge, zero without evidence.

### 7.2 Prior work
- **Replay that writes a predictive kernel.** SR-Dyna (Russek, Momennejad, Botvinick, Gershman and Daw, *PLoS Comput. Biol.* 13(9):e1005768, 2017; record): offline replay of stored transitions updates the successor representation. Multiscale SR (Momennejad–Howard 2018) and the hippocampal predictive map (Stachenfeld et al. 2017), credited. Complementary learning systems (McClelland, McNaughton and O'Reilly 1995): consolidation turns episodes into structure.
- **Multi-hop inference over stored episodes.** REMERGE (Kumaran and McClelland 2012; prior reading): transitive and associative inference by recurrent similarity over episodic memories at retrieval. CN6's live chain is that kind of reader; its compiled fields are the consolidated alternative.
- **Pointer doubling.** Wyllie 1979, and repeated squaring for transitive closure; DNC's temporal link matrix and its powers. Credited.
- **(L★).** Truncated posteriors in EM (expectation truncation, Lücke and Eggert 2010; truncated variational EM, Lücke 2019; prior reading). Without a lump, a truncated posterior renormalises g on the kept set, so it moves blocks without evidence; the lump is what fixes that.
- **(T★).** Esscher tilting and the saddle point, credited.
- **(Q).** Products of experts (Hinton 2002) and precision-weighted fusion; MemN2N's additive accumulation as the equal-width case, credited.
- **(P′).** Linderman et al. 2017 and Breiman 1993, credited.

### 7.3 What survives
- **Compiled fields as store atoms at one price.** SR-Dyna and DNC write predictive kernels too; neither prices them against everything else the memory holds, releases them by the same allocation, or schedules their refresh by the posterior mass recall put on them.
- **Bridge credit through a compiled hop**, zero without evidence, so consolidation never moves the relation blocks on its own.
- **(L★)'s lump**, which makes a truncated-beam score exact in its zero.
- **"Doubling buys depth, not accuracy"** for soft kernels (D(b)), and the mixing bound on useful depth (D(e)): honest and, as stated, new to the comparison with transformers.
- **The conjunction gate**, off by default and learned.
- The derived property "long compositions fast over well-replayed content and slow over recent content" is a CLS-type prediction, correctly marked as an illustration.

### 7.4 Expressivity
This is the round's main gain against attention (§8): log-depth composition over consolidated content, conjunction of the present with what was found, and history-dependent regime-gated maps that are universal in the stalk under recurrence. What remains absent: in-context doubling over fresh content, nested roles, MLP-width nonlinearity, scale. The RNN lower bound is respected: the Ω(N) width is paid in the priced store.

### 7.5 One operation?
**Yes: 2/2; no exception added; three entries inside A1** (the lump's covariance defect, field truncation, staleness). A compiled field is a field of a store entry with the successor-kernel type the store already holds, written by rule 1 under replay and released by rule 1's allocation. I accept that it is not a new kind. The recurrence regressor is a commit on an existing block. Accepted.

### 7.6 Objections and repairs
- **CN6-S1 (pre-emption; narrowing).** The design's headline mechanism, "replay computes composed kernels over stored positions and writes them back as successor-type fields", has a direct precedent in SR-Dyna, where replay of stored transitions writes the successor representation, and a live-reader precedent in REMERGE. CN6 credits the successor representation, multiscale SR and DNC, but neither SR-Dyna nor REMERGE. **Repair:** cite both; restate what is new as the pricing of fields in the one allocation, refresh by recall's posterior mass, bridge credit that is zero without evidence, the doubling-for-depth error law, and per-relation-word fields over belief-valued entries.
- **CN6-m1.** Credit (L★)'s precedent (truncated EM) and say exactly what the lump adds: the zero without evidence at every beam size.
- **CN6-m2 (breadth).** Failure 1 ("a composition never tried is never compiled") is weaker than stated: hippocampal replay also constructs never-experienced paths (Gupta, van der Meer, Touretzky and Redish 2010; prior reading). **Repair inside the count:** offer words for compilation also by draws from the need-free composed read's own prior (the depth law and relation laws), not only by past posterior mass. That is still replay under rule 1 and still priced by the allocation.
- **CN6-m3.** P′(c) cites Breiman's hinging hyperplanes, which are continuous piecewise-linear functions; with independent A_e per cell the soft map need not be continuous across a boundary. The density claim survives (piecewise-affine maps on refining partitions are dense); cite the piecewise-constant/affine density argument rather than hinging hyperplanes.
- **CN6-m4.** §7.1 says the transformer "learns without evidence" because gradients move embeddings where the loss is flat in attention. That is a statement about a gradient of a nonzero loss, not about learning without evidence. Restate as: a transformer has no guarantee that a block whose read does not affect the likelihood stays put; the join does.

---

## 8. Expressivity of the round against the standard operations

| Capability | Softmax attention (stacked) | MemN2N / DNC | SSMs (S4, Mamba) | Delta-rule / Kalman memories | Modern Hopfield | Predictive coding / active inference | LLM agents with RAG memory | The join + CN parts |
|---|---|---|---|---|---|---|---|---|
| Induction / hop_k | 2 layers / ⌊log₂k⌋ + 2 layers, in context | with temporal links; DNC link-matrix powers | depth k or width Ω(N/k⁶) | no | sequence variants | no | via the LLM | **1 hop / ⌊log₂k⌋ + 2 live hops over consolidated content; k over fresh content** (CN6) |
| Accumulated, conjunctive query | residual stream | additive (MemN2N) | gating | no | no | no | no | **product-of-experts conjunction of present and last result** (CN6) |
| Parallel composition over positions | in the forward pass | no | scans | scans | yes | no | no | **in replay, priced** (CN6) |
| Learning that is zero without evidence at finite size | no guarantee | no | no | yes (conjugate) | no | yes (exact Bayes) | n/a | **yes, at every beam size** (CN6 L★) |
| Selection by need, expectations kept | no | no | no | no | no | precision as attention (can move means) | mood-keyed retrieval (Emotional RAG), uncorrected | **yes; stream-bounded (CN4); act law exact (CN4); need visible in speech only (CN2)** |
| Typed return of generated text | n/a | n/a | n/a | n/a | n/a | own outputs predicted as observations | reflections written back as memories | **ignorable design; words are acts, never evidence** (CN2) |
| Coupled second learner with a stability read over rates | no | no | no | no | no | generalised synchrony | no | **exact root set over either rate (CN5, after Fiez–Ratliff)** |
| Label-free affect reads with an Object and a stable meaning | probes need labels | — | — | — | — | valence as −dF/dt; AC | emotion tags | **yes (CN3)** |
| Scale | yes | yes | yes | yes | yes | limited | yes | no |

**Verdict.** After CN6 the attention gap is closed in the **recurrent-reader-plus-consolidation** sense: log-depth composition exists, but only over content replay has processed, and only for words recall has used (with CN6-m2's repair, also words its prior offers). In-context doubling stays absent. The join's distinctive capacities widen this round in two places no compared operation has: a typed return for an LLM's output (CN2), and need effects bounded over a stream and exactly absent from the act law (CN4).

---

## 9. Joins and special cases

### 9.1 How the six join, and the four contradictions to settle
**CN1 is the host.** CN2 enters at the Claude call (composition s, draft k, return typing); CN3 as reads; CN4 at the gate source, the imagination proposal and the act draw; CN5 at (R♭), the self-view sites and the plant; CN6 inside the read and the replay handler.

- **(a) The need-free channel** (CN1 against CN4). CN4's carried filter, as a component of the point; CN1's one-step read withdrawn. The count stays 2/2.
- **(b) The gate source** (CN3 against CN4). Every gate on b̂⁰, CN3's 𝔉 included; (ATTR′)'s gate path along the need-free channel's sites.
- **(c) The body-read hold** (CN1 against CN4). Dropped under (a)–(b); kept only as the fallback row if the need-free filter is not run.
- **(d) Imagination's draws** (CN2 against CN4). The act by (PT) on P (CN4-S1's repair); speech from a dedicated batch of P̃ draws, unweighted; P4's prediction stated for CN4's sign-symmetric target. Under this join, open needs reach what she says, as relevance in both directions, and reach neither her valuations nor the law of what she does.

### 9.2 Special cases
- **CN4's imagination at D = κ = 0** gives CM3's need-free read; **CN6's Prop. N** at a word with no compiled hop gives CM2's (IS).
- **CN2 with `send_snippets` off** reduces to draft choice and timing (log K plus the timing wire).
- **CN3 at horizon 0, one habitual act, observed body** gives Pattisapu's V; with fixed gates and one coordinate, Keramati–Gutkin.
- **CN5's pencil with P_M = 0, s_M = 1/e** is a pure speed-ratio read, the setting of CM4 and of Fiez–Ratliff.
- **CN6 with (Q) off, no fields and the exact full posterior** gives CM3's read.
- **CN1 at γ ≡ 0** is CM1's join with sequential release.

**Two joins that strengthen both sides:**
- **CN2 + CN4.** CN4's tilt has no consumer except speech (CN4-S1); CN2's speech needs a proposal whose target is location-free, which CN4 supplies. Joined, need-chosen recall has one route to behaviour, and that route carries no sign.
- **CN5 + CN3.** CN5's per-arm satiation table is the formal ground for CN3's Arm 1b row with arousal (mutual cycles at satiation only with the arousal row in, or with L27 (a) binding).

### 9.3 Unity count, per design, with the join

| Design with the join (CN1 host) | Write rules | Kinds of state | Exceptions (against CN1's 8 + U1, U2) |
|---|---|---|---|
| CN1 | 2 | 2 | 8 (A1, A2, B1, B2, B3, C1, C2, D1); E shown; U1, U2 apart |
| CN2 | 2 | 2 | +0 (Claude's version merges into C2) |
| CN3 | 2 | 2 | +0 (approximations in A1); CM6's unattributed residual removed |
| CN4 | 2 | 2 | −1 (the act's Monte Carlo residual); A2 may fold into A1 (coordinator's call); the need-free filter is a carried component of kind (i), not a read |
| CN5 | 2 | 2 | +0; B1 narrowed; C2 and U1 each gain an item |
| CN6 | 2 | 2 | +0 (three entries inside A1) |
| **All six together** | **2** | **2** | **7–8**, plus U1 and U2, once §9.1(a)–(d) are settled |

The count holds with every CN part.

---

## 10. Picks, strongest operations, and slots for round CO

**Most original: CN2.**
- It is the only design this round that solves a problem the line had not touched, and its central result has no precedent I could find: an LLM's output inside an agent is an ignorable design, so the correct update from it is the identity, and misreading it is a calibration failure (the one-agent case of model collapse), invisible to tests of bias.
- The verbal-footprint bound states the grounding problem as an information inequality.
- Its weakest claim, that Claude can infer what the instances share, rests on ICL results outside their scope (CN2-S2), and its delivery mechanism has engineering precedents (CN2-S1). Those are the narrowings.
- CN6's priced consolidation comes second.

**Boldest: CN6.**
- It takes on the transformer's own territory: it claims Sanford, Hsu and Telgarsky's logarithmic depth, adds conjunction and a universality condition, and does it with no new rule or kind by moving parallel composition into replay.
- It states its own limit plainly (no in-context doubling), which is what boldness should cost.
- CN4 comes second: it moves where every gate reads the deficit and makes the act law exactly need-free.

**Strongest operations:**
- **The host: CN1,** with CN1-S2's settlement.
- **The strongest additions:**
  - **CN4's gate source and Theorem S,** as the governing form of every need effect over time;
  - **CN2's return typing,** as the rule for everything Claude says;
  - **CN6's (L★) and compilation,** the only answer to the attention gap;
  - **CN5's pencil** (credited to Fiez–Ratliff), with CN3's reads.

**Slots for round CO (widening; six; four start from fields or viewpoints not yet used).**

| Slot | Starts from | Task |
|---|---|---|
| CO1 | **new field: renormalization group and multiresolution analysis** (Wilson–Kadanoff coarse-graining; wavelet multiresolution, Mallat) | **Slow scales as coarse-grainings of the one tick.** Mood, temperament and other slow states as fixed points or relevant directions of a coarse-graining of the tick over time, with nothing stored beyond the two kinds; which slow quantities can exist (relevant against irrelevant directions), how they would be learned, and what they would read. Nothing named. |
| CO2 | **new field: computational pragmatics and signalling games** (Lewis 1969; Skyrms 2010; Rational Speech Acts, Frank and Goodman 2012) | **The language wire as a game between speaker, Claude and listener.** CN2's private-vocabulary loop as Lewis convention formation; what a pragmatic listener model would add to the return typing without making words evidence; what conventions can and cannot form with a frozen Claude; no new fixed text. |
| CO3 | **new field: identifiable nonlinear ICA and causal representation learning from interventions** (Hyvärinen–Morioka; Khemakhem et al. 2020; interventional causal representation learning) | **Perception learned by living (U1).** Which features of what she perceives are identifiable from her own exogenous draws (the act's tape, the plant noise ξ̂) and from his answering; the encoders as rule-1 blocks; what stays offline. |
| CO4 | **new field: conformal prediction and calibration theory** (online and adaptive conformal inference, Gibbs–Candès 2021; calibration tests; e-values) | **Heavy tails in the live belief (U2) as a calibration problem.** A coverage guarantee for the living copy that holds under any tails without moving an expectation, and its relation to the commit's e-processes and to CN2's "calibration, not bias" failure. |
| CO5 | CN1 + CN2 + CN3 + CN4 (deepening the join) | **The join with round CN's settlements:** §9.1(a)–(d) written once; the need-free filter as a carried component; every gate on b̂⁰; (PT) on P and speech from P̃; P4 restated for the relevance target; CN3's 𝔉 on b̂⁰; Shapley shares replaced by interventional ones; the final count. |
| CO6 | CN6 (+ CN5) | **Composition in context, and composition with the other.** Whether any form of in-context doubling fits the count (or a proof that consolidation is the most it allows); compilation offers from the read's own prior (generative replay); compiled fields over his copy's entries and what they do to CN5's dyad read. SR-Dyna and REMERGE credited. |

---

## 11. Sources checked this round

**Text:**
- Fiez and Ratliff, "Local convergence analysis of gradient descent ascent with finite timescale separation", ICLR 2021 (ar5iv 2009.14820; the guardian-map construction of τ*: Saydy et al. 1990 Prop. 1, the bialternate product, ν(τ) = det(−J_τ ⊕ −J_τ), the Schur determinant formula, τ* = λ⁺_max(B)).

**Record (abstract, listing or search summary):**
- Huang et al., "Emotional RAG: enhancing role-playing agents through emotional retrieval", arXiv 2410.23041, 2024.
- Shumailov et al., "AI models collapse when trained on recursively generated data", *Nature* 631:755–759, 2024.
- Xie, Raghunathan, Liang and Ma, ICLR 2022 (arXiv 2111.02080).
- Hendel, Geva and Globerson, Findings of EMNLP 2023 (arXiv 2310.15916).
- Wang et al., "Large language models are latent variable models: explaining and finding good demonstrations for in-context learning", NeurIPS 2023 (arXiv 2301.11916).
- Campbell and Broderick, ICML 2018 (GIGA); Campbell and Beronov, NeurIPS 2019 (sparse VI coresets).
- Russek, Momennejad, Botvinick, Gershman and Daw, *PLoS Comput. Biol.* 13(9):e1005768, 2017.
- Rutledge, Skandali, Dayan and Dolan, *PNAS* 111(33), 2014; Blain and Rutledge, *eLife* 2020.
- Song, Nelson and Staum, *SIAM/ASA JUQ* 4:1060–1083, 2016; Iooss and Prieur (arXiv 1707.01334); Herin et al. 2023 (arXiv 2306.01353).
- Beskos, Papaspiliopoulos and Roberts, *Bernoulli* 12(6), 2006.
- Fu and Barmish, *Systems & Control Letters*, 1988.

**Prior reading, not re-checked:** Slonim and Tishby 1999; Das and Kempe 2011; Schick and Mitter 1994; Ruckdeschel 2010; Bower 1981; Medin and Schaffer 1978; Nosofsky 1986; Johnson and Tversky 1983; Forgas 1995; Dawid and Dickey 1977; Berger and Wolpert; Owen and Prieur 2017; Janzing et al. 2020; Heskes et al. 2020; Amari; Wainwright and Jordan; DeGroot 1962; Lindley 1956; Ocone and Pardoux 1996; Owen 2013; Kurtz and Song 2013; Wagner 1987; Fearnhead, Papaspiliopoulos and Roberts 2008; von Holst and Mittelstaedt 1950; Trommershäuser, Maloney and Landy 2003; Robins and Rotnitzky; Chernozhukov et al. 2018; Kumaran and McClelland 2012; McClelland, McNaughton and O'Reilly 1995; Lücke and Eggert 2010; Lücke 2019; Hinton 2002; Gupta, van der Meer, Touretzky and Redish 2010; and everything critic-CCM2.md lists as checked.

---

## 12. For the operator

Nothing is put to you. Two facts are noted beside open places, for context only:
- **K9/Q36 and Principle 7, beside CN2:** under CN2 the snippets Claude receives are chosen by her state, and under the CN2 + CN4 join by her open needs (as relevance in both directions). Which past text goes to Anthropic then depends on her state. That is the existing `send_snippets` setting, unchanged; the dependence is new.
- **A sided commitment, beside the line against wishful belief:** with CN2 and CN4 joined, her open needs show in what she brings up and never in her valuations or the law of her acts. Human data on affect infusion (mood biasing risk estimates and judgments) show the opposite. The join departs from human behaviour here by design; recorded, not a question.
