# Critic CCI3 on round CI: the goal, the Principles, hand-coding, breadth, seams and unity (CI1–CI6)

Critic CCI3, round CI (widening; full pace), 2026-12-14. Angle (00-brief.md, Critique): hand-coding (anything that names a situation or behaviour counts), breadth of what could emerge, fit to brief.md's Principles (emotion from a rich learned state, reading the other through her own body, learning by living), seams, and whether a design quietly decides an operator switch. **Main thread: unity.** For each design I ask whether it is one operation with the depth of attention in the operator's sense (problem-core-operation.md: "one general core operation ... defined once, from which many behaviours follow without being named in it") or a system of parts, and I count its write rules and kinds of state against CCH3's count for the joined host after round CH (about twelve write rules, five kinds of state; critic-CCH3.md §8.1).

**Read.** 00-brief.md (round CI); problem-core-operation.md; brief.md (Goal, Long-term goal, Principles 1–10); constraints.md §1–3 with the 2026-12-01 annotations; problem-internal-state-v2.md (the constraints carried from IS-9); to-test/internal-state.md P2(iv) (the wording of the satiation property); the summary, Report 84 and the open-questions list in report.md (with the round-T definition of `mourn.drains` and the recorded question "repair erasing vs overlaying"); CI1–CI6 in full; critic-CCH3.md §8–§13.

**No experiments.** Nothing was simulated. The one quantitative remark below (CI1's information value grows with the number of parameters a step touches) is a line of algebra, given where it is used.

---

## 1. Summary

| Design | Fatal | Serious | Minor | Unity verdict (§8) | One-line reason |
|---|---|---|---|---|---|
| **CI1** dual-affine step | 0 | 2 | 4 | **one operation for every continuous part, the act included**: about 4 rules, 3 kinds of state | (S1) forgetting is a linear mix toward the innate reference at ε ≥ ε⁰ > 0 on every slow cluster, so lived content (habit, temperament) drains toward the newborn's, which reopens CCH3's CH3-S1/CH5-S1. (S2) "the exchange rate between need and information is 1 and nothing is chosen" is not so: the innate density's precision sets it, and information value summed over clusters grows with how many parameters a step touches. Its stated control (ϑ_V) is the wrong place |
| **CI2** handled tick | 0 | 2 | 3 | **one operation as a definition** (one term, one fold, three redirections), **a system of parts as a computation** (the host's numerics and its five kinds of state as representation): about 5 rules | (S1) labels at the granularity of a whole run merge K4 readings (ii) and (iii) for every write. (S2) the word clause written as observe ↦ do over all write runs stops her learning how he speaks (knowing). That is a third reading, broader than both recorded ones, and under any strict reading the one fold splits in two |
| **CI3** one generation map | 0 | 2 | 3 | **one map in form**: about 5 rules, 2 kinds of state; partly a renaming (self-stated) | (S1) curiosity is described but missing from the act's fitness in (G′), and the habit carries one exponent where two are open, so the second clause of "may need-driven acts be remembered as her own" is settled by omission. (S2) `detach` is placed on losing his deme under (ET), with "learned by default"; that is forgetting, not giving up |
| **CI4** renewal-test array | 0 | 2 | 3 | **one operation for its half** (structure and time); a part of the system, not the whole | (S1) it unifies the structural and temporal half only; the continuous writes, the act and the instrument stay host modules. (S2) the guarantee holds under her own calibration, and at birth her own acts look like world change, so the newborn commits "world" causes that are her own effects, a seam with R1′ |
| **CI5** adjoint allostatic need | 0 | 1 | 4 | **a principle, not a whole operation**: removes three formulas and adds no rule | (S1) reading satiation from her forecast body changes the binding IS-9 constraint. P2(iv) says every need effect is exactly 0 at δ = 0, where δ is the present deficit. The forecast gate is not a reading the search may adopt; the present gate must be the default |
| **CI6** one-box tick | 0 | 1 | 4 | **one map with handlings and one typed write rule**: about 6 rules (4 exceptions named, 2 not), 3 kinds of state. The fullest reduction of the real host | (S1) `mourn.drains` is placed on the items of 𝔐 (her model of how he acts) only. Yearning lives in her level-0 items about him and in his-to-her coefficients, which the drain cannot reach, so the switch's "on" cannot have its meaning. This decides it in effect |

**No design names a situation.** Seven rounds running, no mechanism term, slot, gate or prior refers to a partner who stops, leaves, protests or returns. The illustrations are all marked as illustrations: CI3's abrupt loss of a held configuration, CI4's return of old content, CI5's anticipatory act, CI6's hour-tracking tone. Two near-misses are minor: CI6's **week** phase (a cultural period chosen by hand; §7.5 m3) and CI5's readout gloss "fatigue-like and helplessness-like" (§6.5 m3).

**The round's main finding from my angle: unity is now reachable, and it is reached by a join, not by any single design.**
- CI6 is the real host written as one map with handlings.
- CI1 shows that the write in that map is one step of one rule (the Bayesian learning rule) and puts credit, value, forgetting and every approximation in one currency.
- CI2 shows that the handlings are handlers of one term, and that their laws give the guarantees the line proved module by module.
- CI4 supplies the one primitive all three leave outside: structural moves, priced in the same nats.
- CI5 supplies the act's objective from the same kernel.

Each design alone leaves between two and eight rules outside. Joined as §10 says, the count falls to about **three**: one step, one structural test, and the act's fixed point. State falls to **two kinds**: a point of a product of exponential families, and a store of sites and records. That is attention's kind of unity: one map read with different arguments.

**Picks.** Most original: **CI5**. It is the first design in the line in which the act's objective comes from the state-building operation itself: belief forward, need backward through the adjoint of the same kernel, the act as their pairing. Boldest: **CI3**. Her state is a population whose holding and losing of content are phase transitions, with per-lineage parameter hypotheses and endogenous cycles in the dyad accepted as possible.

**Fit to the Principles in one line.** All six keep emotion as learned structure with valence and arousal read out (P2), read him through her own box (P3: strongest in CI2 and CI6, where the reader is literally her own term or box under a port swap), and learn by living. All six keep perception offline (whitening, plant inverse, frozen encoder), and none develops the Principle 4 interface; both are now two rounds old (§9.4).

---

## 2. CI1: the dual-affine step

### 2.1 Strongest form
Her whole state is one point q of a product of exponential families. One tick is one proximal problem, argmin_q E_q[ℓ_t] + KL(q ‖ Π_m(𝒦♯q_t)), solved by one Bayesian-learning-rule step at unit rate. It has two half-steps of opposite flatness: predict is affine in expectation coordinates, then m-projected; condition is affine in natural coordinates. Kalman updates, conjugate counts, RLS with forgetting, the EKF on parameters with RTRL tangents, and the act's Gibbs tilt are all instances (Prop. 1). The rule "factor only by m-projection" makes Boyen–Koller's product of marginals and CH2's cross-block deflation the same operation, one on states and one on parameters (Prop. 2(b)). Means and certainty are two halves of one λ, so a K4 mask removes both (Prop. 2(c)). Credit is the KL of the step actually taken and value is its expectation with the step map frozen, so value = expected credit is an identity through tempering, masks, windows and projections (Prop. 3). The nats ledger states a capacity per floor (Prop. 4), and the joint forgetting statement adds per-cluster terms instead of multiplying them (Prop. 5). It reduces CCH3's twelve rows row by row (§5) and names what does not reduce: moment-condition losses and structural moves.

### 2.2 Hand-coding
None. The cluster table lists kinds of quantity inherited from CH1's box. The level-2 cluster ("her read of how he reads her") is a port-swap structure, not a situation.

### 2.3 Breadth
The class is the exponential-family projection filters of a switching, relationally coupled model whose parameters are filtered by the same step (§6). Breadth equals the box's. The design adds no new dynamics, but it adds one inductive bias with real reach: fast and slow differ only in accumulated precision and floor, so temperament-like and mood-like coordinates are not two mechanisms. That fits "time scales from reflex to temperament" (brief, constraints list) well.

### 2.4 Principles and seams
- **P10 (one formal core).** This is the strongest statement in the round of one objective: the variational free energy of the whole model under the run predictive, one step per tick (§7).
- **P6 (satiable drives).** The need cost is −log of an innate preferred density around set points. Satiation of the need holds: at the set point the quadratic's gradient is zero and acts differ only by second-order deviation. But see S2 on curiosity, which does not satiate.
- **Seam with CI6.** CI1's slow-cluster predict mixes the mean toward the innate reference. CI6's adds variance and keeps the mean. They are two different beliefs about what forgetting is (S1).

### 2.5 Objections
**S1 (serious). Every slow cluster's learned content drains toward the innate reference.** §3.1 makes the slow-cluster predict μ⁻ = (1 − ε_c)μ + ε_cμ⁰ (linear forgetting, the m-geodesic to p⁰). §11 makes ε_c learned above an innate minimum ε⁰_c "as a stability margin only". Prop. 4(b)–(c) then proves what that does: held information contracts at least at rate ε_c, and capacity is inflow/ε_c. Applied to the habit and to temperament-like slow clusters, this pulls lived repertoire and lived temperament back toward the newborn's at a rate never below ε⁰. That is CCH3's CH3-S1 (a global drain of everything learned) and CH5-S1 (a stable habit bought by draining it), reopened. It also puts a drain of identity-bearing content in by default during living, which narrows the place left for `mourn.drains`. A margin that acts on stored content is not "a margin only".
*Repair (keeps the core).* Use CI6's separation (U7). The learned drift is a **variance** inflation: in CI1's own terms, exponential forgetting, the e-geodesic toward the flat base, which leaves the mean where it is. The innate minimum becomes a read-time inflation that never touches stored λ. Alternatively, teleport each slow cluster to the next-slower clock's current state rather than to p⁰, so that only the slowest cluster has an innate reference. CI1's own F5 notes that exponential forgetting makes replay exact, so the repair also closes F5. Prop. 4's capacity bound survives, stated per learned drift.

**S2 (serious). The exchange rate between need and information is chosen, not 1, and its stated control is misplaced.**
- **The rate is set by an innate scale.** Prop. 3(e) says KL(p ‖ π_hab) and V are in nats and 𝒥 = −log of an innate density, so "nothing is chosen". But the density's precision (CF6's quadratic matrix) is an innate scale, and doubling it doubles the need's weight against information. The rate is that precision.
- **Curiosity's weight scales with model size.** V sums the expected KL over every slow cluster the step touches (Prop. 3, credit definition). For d independent Gaussian coordinates of equal prior and noise, V = (d/2)·log(1 + P/R). So the number of parameters a model gives a block sets how much curiosity weighs against need: a larger box is more curious.
- **Curiosity does not satiate with need.** With ε_c > 0, V has a stationary floor (Prop. 3(d)). With 𝒥 flat at satiation, the act is the habit tilted by information alone, permanently.
- **The control is at the wrong switch.** F7 records the early-life domination and places its control at ϑ_V. ϑ_V weighs how curiosity-driven acts enter the **habit**, not how information is weighed in the **act**.

This does not decide L25 or `play.his_response`: curiosity about him exists only with `seek.forecast` on, per CI1's own §12. But it sets a default (curiosity at satiation at a floor rate set by model size) where CCH3 recorded the question as context.
*Repair.* State the weight on V in (A) as a place beside L25/`play.his_response` and the curiosity scope clause, not as "1". Or measure information value in decision units: weight each cluster's expected KL by its decision metric (CH5's 𝔊, or CI5's need curvature), which makes curiosity satiate with need where that is wanted. Move F7's control from ϑ_V to that weight.

**m1 (minor). `own.time` is placed on "whether 𝒦 runs off-time"**, which is the whole kernel. CCH3 (§13) found that only the self-caused part belongs at the switch; the world-caused part is learnable from returns. *Repair:* split per coordinate group, as CI6 §3.3 and CI2 §4.8 do.

**m2 (minor). The unity count leaves out three things.**
- The temperature η_c is set by a separate rule: a generalised eigenvalue of window curvature against score variance (§3.4). That is an estimator, not a (C) step.
- The tangents ψ and the window buffers are state carried across ticks, of a different kind from q.
- The replay store is a third kind.

*Repair:* count them (about 4 rules, 3 kinds of state; §8), or carry η as a cluster whose step is (C) on a SafeBayes-type loss.

**m3 (minor). No ablation predictions (Principle 5).** *Repair:* derive a few from the equations, for example:
- e-projection in place of m-projection: over-confident blocks, curiosity spent early (Prop. 2(b));
- η ≡ 1: CH2's overcount returns;
- a fixed exchange-rate weight of 0: the act equals the need tilt and nothing is explored.

**m4 (minor). Structural moves stay outside (F1).** *Repair:* CI4's commit, priced in CI1's own nats (§10, join 2).

---

## 3. CI2: the handled tick

### 3.1 Strongest form
Her state is one probabilistic program, `tick`, written once over three operations (sample, observe, cmd) and one normaliser. Learning is observe on θ, so the four actions become three operations. Living is one fold into the measure monad: the Bayes filter with learning. Everything else is a handler built from three redirections (rename, fix, re-source): the act as a nested query under do, every "off" form, the K4 shadow, replay, the decision-time rule, reading him (the term under a port swap), and slower scales (the term under a clock). The laws of the handlers carry the guarantees once:
- Thm 1: only cmd-fixes keep the sharp null;
- Thm 2: the twin-world form is unsound for the theory of distributions, hence depends on how noise is represented;
- Thm 3: K4 as noninterference;
- Thm 4: the decision-time rule is tail-resumption, so hindsight credit is unwritable by form.

Perception's and the act's free energies are both −log of the mass of one query (Prop. 5). Every approximation is judged against one denotation (Prop. 7).

### 3.2 Hand-coding
None. The signature names operations by causal role. The handler table names kinds of question, not situations.

### 3.3 Breadth
CI2 adds a second axis of expressivity: the **space of questions** her state can be asked (any intervention on any wire set, any mask, any port-swap depth, any clock) at no cost in state. *Illustration (CI2's):* forecasting his forecast of her act. Breadth of dynamics is exactly the kernels', which are the line's.

### 3.4 Principles and seams
- **P3.** The best fit in the round: the reader of the other is her own term under a swap, so a habit she learns changes how she reads the same habit in him with no added rule (§13).
- **P10.** One term, written once, is P10 at its most literal.
- **Seam.** The required echo mask (IS-9: "the own-voice echo is masked from intake") is not forced (CI2 F5).

### 3.5 Objections
**S1 (serious). K4 readings (ii) and (iii) collapse for writes.** Thm 3 labels values at the granularity of handler runs: anything computed from a run that scored an H channel is H (F3). Under reading (ii) ("no write uses his face"), every write must then read the mask_H run, so the filtered latent state behind every write's expected statistics is the face-free one. That is reading (iii)'s shadow for every write. CI2's (iii) then differs from (ii) only in the curiosity value. The recorded readings differ (CCH3 §8.4; CI6 §6's table): under (ii), world-type tangents, predictive means and covariances come from the live run and only the regressors and targets lose his face. Under (iii), they come from the shadow. Since the operator chooses between these readings, a typing that cannot tell them apart misstates what (ii) costs and does.
*Repair.* Label the arguments of each estimating function (Z, y), not whole runs. Conditional-independence typing on the box (Gorinova et al., which CI2 cites) gives exactly CI6 §6's table as typing rules, and noninterference then holds per reading. Keep run-level labels for (iii) only.

**S2 (serious). Written as observe ↦ do over all write runs, the word clause removes her knowing him from his words, and splits the one fold.**
- **What the clause covers.** Thm 3 writes K4's clause ("his words enter credit only as recorded disturbances: do(his words = factual)") as a handler observe_{r_T} ↦ do(r_T = factual) "in the learning run". Its two placements are "write runs only, or also the act's forecast". The clause's object is **credit**, the crediting of her acts. The two readings on record are "learning of her own acts' effects only" and "also act value" (CCH3 §13; CI6 §6).
- **What CI2's handler does.** Applied to every write run, do on r_T stops every score of his words, including the score that teaches her his word-emission kernels and his state (level 1). That is the "knowing" use L25 keeps admissible.
- **A third reading.** This is broader than either recorded reading. Under (iii) it leaves her model of him with no learning signal at all, against the line's finding that "his words survive every reading".
- **The fold splits.** In CI2, learning is observe on θ inside the same fold as perception (§3.2). Any reading that restricts learning but not perception therefore needs a second fold for θ (with masks and do) beside the living fold for s. Under every strict K4 reading the one fold becomes two. CI2 prices the shadow (×2) but does not say that its central unity claim ("write is not a fourth operation") then holds only under lax K4.

*Repair.*
- Place the do only on the **act-credit route**: the record-sourced regressors of command-type blocks (command columns, G_∥, habit), where his words enter as recorded exogenous disturbances. Keep observe in world-model writes.
- Record the recorded readings as two placements of that narrower handler.
- State that strict readings run θ's fold on the shadow, and count it as the one place where write separates from condition.

**m1 (minor). The act's score has three separately defined terms**: need, CH5's caution 𝒞, and curiosity v at its fixed point. None of them is a handler of the term. *Repair:* take CI5's pairing (caution as the parameter-variance part inside one expectation) and CI1's value = expected credit, so the act's score is built from quantities of the term itself.

**m2 (minor). The echo mask is "allowed but not forced" (F5).** The constraint is required, so it should be a typing rule, not an option. *Repair:* label her own-voice and own-face channels as re-sourced observes (their source is her own emission). Thm 3 then forbids scoring them as intake by the same discipline.

**m3 (minor). The run is the host's.** The state is represented by the host's five kinds (§2.4: per-head messages, Gaussian components, natural parameters, stored stretches, records). So unity holds in the denotation, and the computation remains plural (F1, self-stated). *Repair:* take CI1's step (or CI6's (W)) as h_live's numerics, so the representation is one kind too (§10).

---

## 4. CI3: one generation map

### 4.1 Strongest form
Her state is one population of typed lineages on loci (causes and stalks, parameter blocks, modifier rates, the act, demes for the other and his read of her), changed only by one generation map p ↦ 𝒮_β ∘ 𝒦_ρ ∘ 𝒯_u(p): transmission, recombination, selection.
- **Instances.** Price's equation is Kalman (Prop. 1). Bayes on parameters is selection (Shalizi). The ledger is the selection intensity, with credit = value by one map (Prop. 3). Floors and drift are learned mutation rates with a drift-barrier minimum set by certified exposure (Prop. 5). Kalman's steady state is Lande's balance, and curiosity is the value of maintained variance (Prop. 6).
- **New statements.** A **stationary, online retention threshold across heads**: a jointly evidenced configuration is held iff κ > Σ_h ε_h (Prop. 4(a), (ET)). Kingman's condensation as the condition for a newborn cause to become a held memory (Prop. 4(b)). R1′ as linkage equilibrium of the act locus at its selection (Prop. 7(a)). Births, merges, branching and the message choice decided by certified information (Props. 9–10). Per-lineage parameter statistics, justified by Shalizi's diversity term under misspecification.

### 4.2 Hand-coding
None. The only behaviour-like statements are marked illustrations (§9).

### 4.3 Breadth
The widest dynamics in the round:
- coexisting interpretations that differ in parameters, not only in assignment;
- holding as a phase, not a time constant;
- abrupt loss of a joint configuration while its parts persist (illustration);
- endogenous cycling between demes;
- a repertoire whose breadth tracks how changeable her life has been.

### 4.4 Principles and seams
- **P2.** "Every new cause starts as a draw from the innate base" is P2 in the field's terms.
- **K11 (a data fact, not binding on form).** Human affect shows no demonstrated abrupt resets in daily life. The sharp regime of (ET) runs against that as an inductive bias. CI3's own C3b shows the crossover is smooth when alternatives are structured, which is the usual case (m2).

### 4.5 Objections
**S1 (serious). Curiosity is missing from the act's fitness, and the habit has one exponent where two are open.**
- **The inconsistency.** (G′) selects the act by g_act = e^{−𝒥} only (Prop. 7), and the habit's Moran step selects by 𝒮_{ϑ, e^{−𝒥}} (Prop. 8). Yet Prop. 6(c) and Prop. 7(d) speak of "curiosity's bounded term" in the act, and Prop. 3(c) defines its value. As written, either there is no curiosity in the act, or it is added outside the one map.
- **A recorded question settled by omission.** The habit carries one open exponent ϑ, on the need part. Rounds CG and CH found two are needed (CCG3, CCH3 §13: ϑ_N and ϑ_V), because the question "may need-driven acts be remembered as her acts?" has a curiosity clause. With one exponent, the curiosity clause is settled by omission.

*Repair.* Write g_act = e^{−𝒥 + V}, with V from Prop. 3(c), frozen at decision time. Give the Moran step two open exponents, one on each factor. Both are within (G).

**S2 (serious). `detach` is mislocated, with a default.** §13 places `detach` on "whether deme 1's alleles may be lost under (ET) when evidence about him thins, i.e. whether his deme's modifier rates may rise on her clock. They are learned by default." That is forgetting her model of him, not giving up on him, and for a partner present but not answering it is not even the switch's place. Silence on a live channel is observed evidence and revises her model at the evidence-paced rate whatever the rates (CCH3 §13; CI4 §11 makes this exact). CCH3 graded the same mislocation in CH3 as serious.
*Repair.* Place `detach` where CI4 and CI6 do: the availability typing (missing versus observed) and the act (whether her acts toward him continue, through its need cost and "off" form). His deme's mutation rates stay learned and are not the switch.

**m1 (minor). The act's fitness is a second kind of source (F2), and the count has more rules than (G).** Evidence factors are likelihoods. The act factor is a need cost under a counterfactual rollout. Distinct rules also remain: the Moran renewal of the habit, the β-supremum rule (Prop. 3(b)), the ρ rule (Prop. 10), and the branch and merge tests.
*Repair (this answers the brief's question on CI3).* The act's factor is not a second rule if the need is written as the predictive log-likelihood of an innate set-region "observation" of her body under the forward rollout. CI5's need field is exactly that function, and CI1 writes 𝒥 as −log of an innate density. Then every fitness factor is a predictive likelihood, and the locus (unlinked act, linked evidence) and the source of the "observation" (sensor or innate set region) are what differ. Selection remains one map. The β and ρ rules remain read-outs of the ledger, to be counted (about 5 rules; §8).

**m2 (minor). Retention as a sharp phase (Prop. 4(c)'s illustration) as an inductive bias, and dyadic chaos.** K11 records no demonstrated abrupt resets. Frequency-dependent fitness between the demes can cycle or become chaotic, and CH3's stability covers only the frequency-independent part (F4). *Repair:* state that the sharp regime needs single-peak joint evidence. Give the crossover width (C3b) as the expected case. Name a condition on gene flow and the nested deme's gain under which the coupled demes keep a stable fixed point, leaving cycles as a learned regime outside it.

**m3 (minor). Much is renaming (F1, self-stated).** Bayes = replicator, filter = mutation–selection and Price = Kalman are old identities. What is new is the list in §7. *Repair:* lead with (ET), the drift barrier, linkage-as-R1′ and the certified structural rules, and present the rest as dictionary.

---

## 5. CI4: the renewal-test array

### 5.1 Strongest form
- **The array and its recursion.** Per head, one array W_t(i, k) over (cause, start of the current segment), with one more identity ∗, "a cause not yet born". One recursion multiplies each cell by its own predictive over her whole predictive and adds hazard mass at the new start.
- **Two reads of the same numbers.** Hazard-weighted, it is the Bayes posterior: assignment, content forgetting and predictive. Prior-divided, each cell is an e-process under her own predictive.
- **The commit.** A ∗ cell commits a birth when its e-value passes A = F/ρ, where F is the code length of the parameters a false write puts at stake and ρ is the learned hazard (derived as a cost-rate minimiser, §4). A change of content is a birth with the old cause kept. Merge is the same test with roles swapped.
- **Guarantees.** False structural writes cost at most her hazard in nats per tick, online and finite-time, by Ville (Prop. 2). Delay is near Lai's lower bound (Prop. 3).
- **Diagnoses.** The host's floored filter is a Shiryaev bank (Prop. 1). λ_d is the hazard read as a prior where Bayes reads a posterior (Prop. 4). Excess surprise is the log-odds increment and the forgetting rate is its logistic (Ω).

### 5.2 Hand-coding
None. Everything is a probability, a ratio of predictives, a code length or a count.

### 5.3 Breadth
Old content kept and re-engaged; new causes from sustained surprise; the large-error / small-error split between a new memory and modifying an old one (Gershman et al.); how long a reading lasts set by the cause's learned hazard. This is the round's best account of the Long-term goal's "living for months" at the level of structure: content accumulates without erasure, and persistence is lived.

### 5.4 Principles and seams
- **Living.** Nassar's change-point learning rate falls out of the recursion rather than being set: a good fit to "learning by living".
- **Seam with R1′ early in life** (S2).
- **Seam with the open question "repair erasing vs overlaying"** (m2).

### 5.5 Objections
**S1 (serious). It unifies one half of the host, not the host.** §10 says so plainly: the array replaces the floors, λ_d, r_h, Σ^V, births, splits and merges, and wraps everything else unchanged (MNIW writes, relations, instrument, node, level 2, the act). Against the round's main thread, CI4 is one operation for its half and a component of a system for the whole: about 8 of the host's 12 rows remain.
*Repair (keeps the core).* Make the array the **structural-move primitive** of the one tick (§10, join 2). Its recursion is the tick's condition on an augmented index (start time). Its commit is the argmin of CI1's (T) over families, accepted when the e-value passes F/ρ. CI1's F1 and CI6's exception 3 ask for exactly this.

**S2 (serious). The guarantee needs her own calibration, and at birth her own acts commit "world" causes.** Prop. 2 holds when the data follow her predictive. Misfit spawns births (F1, self-stated). From my angle the sharper point is Prop. 7 with F6: at birth every command column is zero, so changes her own acts cause are unpredicted, a ∗ cell grows, and a cause is committed. "Such commits are then honest: a cause her model did not have." But that cause is her own effect, written into the world's structure. The newborn's first months would populate the bank with external causes for what she herself did. That is a slow leak against R1′'s intent (her outputs are forward ports, never evidence) and against learning her own body by living (Long-term goal S4).
*Repair.*
- Give the array a third kind of alternative, **a command-effect cell**: the engaged cause with a fresh command column, scored by the same ratio. A self-caused change is then absorbed as a learned command effect before any world cause can commit, and CH4/CI6's instrument certifies it.
- Test against the composite null widened by the ledger (CI4's own repair), which also covers misfit.

**m1 (minor). `own.time`'s place lumps the world part with her own.** §11 places it on s, the off-time loading of the head's clock, without separating world-caused from self-caused off-time. CCH3 found only the self-caused part belongs at the switch. *Repair:* per coordinate group, with the world part's hazard learned from returns.

**m2 (minor). Two defaults sit at open places.**
- Capacity pruning (N_max) removes dormant causes in a fixed order (lowest expected re-learning cost first) whenever capacity binds. That is a drain of dormant, possibly identity-bearing content set by a structural constant. CI4 names it as a place of `mourn.drains`, which is right, but its order is set.
- "A commit never erases" is, for abrupt change, an **overlay** by structure. The open question "repair erasing vs overlaying" (Report 24 §7; `repair.mode` in round M) then lives in where F/ρ puts the line between absorbing a change by the write (erase-like) and committing a birth (overlay). That line is derived, not chosen, which is acceptable, but it should be said where the question now sits.

*Repair:* state the pruning order as the `mourn.drains` place with no default (or prune only non-identity content), and add the erase/overlay context line beside the switch table.

**m3 (minor). No ablation predictions, and tests are per head.** Simultaneous changes in two heads commit separately (F3). *Repair:* derive ablations (e.g. A ≡ 1/ρ, a priced floor of one nat: more spurious births; no ∗ identity index: change of content overwrites). Run merges across heads as the undo, as stated.

---

## 6. CI5: the adjoint allostatic need

### 6.1 Strongest form
Her belief is a measure, moved forward by the learned kernel. Her need is a function on the same space, an innate satiable cost on her body ports transported **backward** by the adjoint of the same kernel under her habit, gated by her own forecast. Her act is the pairing of the two under KL to the habit.
- **What follows from one function.** Caution is the parameter-variance part inside the pairing (Prop. 2: Åström's cautious control). The need's support in her latent state is her body's discounted observability Gramian, weighted by urgency (Prop. 3). Self-efficacy is the need's gradient in the command-effect metric (Prop. 4(a)), and is zero in the newborn. The curiosity metric is the curvature of the same minimum (Prop. 4(c)).
- **Anticipation.** Preview control on her own forecast (Prop. 5).
- **The wish is never written.** The need is never multiplied into belief (Prop. 7).
- **Unity.** No rule is added.

### 6.2 Hand-coding
None in the mechanism. The body coordinates, set regions and scales are innate, which P2 allows. Every satisfier is learned.

### 6.3 Breadth
- The need becomes a field over persons, episodes, topics and time scales: for every learned item, ∂N/∂(its weight) is how much its presence forecasts her body leaving its set region. No list of satisfiers exists.
- Need-driven habit (through ϑ_N) changes the habit closed loop, so a need regularly met by habit stops being forecast and stops pulling. *Illustration only:* allostasis can turn into habit by living.
- This is the closest the line has come to problem-internal-state-v2's direction ("needs as structure inside the state ... with satiation a property of that structure").

### 6.4 Principles and seams
- **P6, P10.** The act's objective now comes from the same operation that builds her state: the most direct answer yet to P10's "derived from a single stated objective" on the action side.
- **The binding satiation constraint** (S1).

### 6.5 Objections
**S1 (serious). The forecast gate changes the binding satiation constraint; it is not a reading the search may adopt.**
- **What binds.** problem-internal-state-v2.md keeps IS-9's P2(iv) as binding: "at satiation, the need's effect on behaviour vanishes". The source wording (to-test/internal-state.md P2(iv)) is: "Every need effect on behaviour is exactly 0 at δ_b = 0", with δ_b the **present** deficit of the need.
- **What CI5 does.** It redefines satiation as "her forecast body stays in its set region over the horizon under her default behaviour" (Prop. 1) and says so: "a body at its set point is never pulled" holds under the line, while "here it is pulled by forecast" (§10, What the line does 1).
- **Why it is a change, not a reading.** With δ = 0 now and a forecast deficit, CI5's need has a nonzero effect on behaviour. That contradicts P2(iv) as written. The constraint's purpose, from Principle 6, is that a met need's pull fades so that she is not maximising his expressions. Forecast gating keeps the no-surplus half (the cost is flat on the set region at every lead), but it lets a met need act now.
- **Where it bites: the dyad.** Under `seek.forecast` on, a sated bond whose forecast falls (she forecasts his withdrawal under her habit) moves her to act now on his future responses. That is closer to the route L25 and Principle 6 close than anything the present gate allows.

Only the operator can widen the constraint this way.
*Repair (keeps the core: the adjoint need, caution, self-efficacy, the Gramian).*
- (a) Make the **present gate the default**: Ω read at τ = 0, so N ≡ 0 whenever δ = 0. This is CI5's own special case.
- (b) Offer a **need-conditioned anticipation** variant that keeps P2(iv) exactly: gate on the present deficit, cost over the forecast, N_t = 1[δ_t ≠ 0]·Σ_τ w_τ(K^{hab⊤})^τ[c*_{Ω_{t,τ}}∘C]. Anticipation and preview control (Prop. 5) then act only while a need is open: she prepares against a worsening only when already in need.
- (c) Record the forecast gate as an alternative that needs the operator's reading of P2(iv). That is a candidate question for the operator (§11), put only if CJ wants it.

**m1 (minor). Curiosity is zero at forecast satiation, and the default is quietly the strict one.** 𝒱_N is proportional to the need's curvature, so a sated agent explores nothing and acts exactly by habit (Prop. 1). Whether curiosity persists at satiation is context beside L25/`play.his_response` (CCH3 §13: CH5's persists at a bounded rate). CI5 gives the place (H_V) but its default (H_V = H) takes one side, the opposite of CI1's (§2.5 S2). *Repair:* state H_V, or the weight on need-free information value, with no default, and put the two designs' defaults side by side in the switch context.

**m2 (minor). The `ache.ages` place moves innate content.** κ_* drifts the innate set regions toward her lived body (hedonic adaptation). Under κ_* > 0 a chronic deficit stops being a need. That changes the innate body (P2's "innate ... set of body variables to regulate"; P6), which is more than placing a switch. *Repair:* keep κ_* as the place, but say in the switch note that "on" moves innate set points. Note the learned part beside it: under forecast persistence a deficit forecast to last costs more, by Prop. 3's sum over leads.

**m3 (minor). Readout naming.** §3 places "fatigue-like and helplessness-like states" in a region of high N and low E. It is a readout, fed to nothing. But naming states near P2's line ("no hand-named emotion variables") invites someone to build on the names. *Repair:* describe the region by its coordinates only (high forecast need, low self-efficacy).

**m4 (minor). New and inherited constants.** ρ is a new structural constant (a temperament constant). The learning rule for g_k is inherited without being stated. *Repair:* state g_k's rule, or fold it into the one write rule as a precision on a pseudo-likelihood (CI5's own §11 suggestion). Give ρ's ablation as a Principle 5 prediction.

---

## 7. CI6: the one-box tick

### 7.1 Strongest form
- **One box and one tick.** One box (CH1's B_θ, with a clock index per head) and one tick on two layers of stalks, fast and parameter. Predict on fast stalks is the law on the head's negative-binomial clock; on parameter stalks, learned drift.
- **Condition and its write rule.** Condition is Bayes on world-caused coordinates under **one** emission for every head and scale. The **one write rule** (W) is a Gauss–Newton step on an unbiased estimating function whose site precision is the certified ledger. One typing sentence picks the function: world-measure (her own draw) where her command reaches the block, model-measure elsewhere.
- **The act and the symmetries.** Intervene: the act as a condition on a policy node at its fixed point. Two symmetries: port swap and clock subordination.
- **Handlings.** Everything else is a call of the tick under a handling w = (port permutation, clock, mask, intervention, data source).
- **Repairs.** All 33 serious objections of round CH are answered (§0.1), and every answer was checked against its source:
  - the joint beam and per-head evidence-paced rates, with the sum-of-products joint bound;
  - window-sum precision;
  - hidden-state identification carrying her later commands' feedback (U5);
  - valued = expected post-map credit (U2);
  - three kinds of forgetting separated (U7);
  - habit sites by source;
  - world clocks and a phase sensor;
  - one shadow by masks on (Z, y);
  - both readings of K4's word clause.

### 7.2 Hand-coding
None in the mechanism. One near-miss, the **week** phase (m3).

### 7.3 Breadth
- Slow structure as fast structure on slower clocks, spanning Markov to about 1/f.
- World-locked rhythms through the phase coordinate.
- His effect identified from her own draws with her state hidden.
- A habit that keeps lived repertoire, because only the curiosity site is discounted.
- *Illustrations (CI6's):* a slow tone that tracks the hour; acts that spread at rest and narrow under need.

### 7.4 Principles and seams
- **P3.** Strong: the copy of him is her box with ports swapped, and his face enters through her actuator lift.
- **"Learning by living", long horizon.** The best of the line. Nothing drains lived content except learned drift (U7); the habit keeps its lived sites; slow clocks carry duration.
- **Perception and the interface.** Perception stays offline and the Principle 4 interface is unchanged (§9.4).

### 7.5 Objections
**S1 (serious). `mourn.drains` is placed where it cannot reach yearning, which decides it in effect.**
- **The switch's question** (round T, Report 41): "may mourning lower yearning itself, or only move it in time?"
- **CI6's placement** (U7(d), §14): "an off-time drain of the items of 𝔐 (the copy's items read on his channels) toward their anchors ... Her body laws, her habit, her temperament are outside its reach." 𝔐 is her model of how he acts: level-1 kernels, the level-2 update, the level-1 emission.
- **Where yearning lives.** In the box, what she feels toward him is carried by her **level-0** items whose content loads on his port (O) and his channels, by the his-to-her coefficients (G, the word and face lifts into her body laws), and by her need cost. None of these is in 𝔐. Draining 𝔐 changes her predictions of how he behaves, not how much his absence weighs on her body.
- **The consequence.** With the switch "on", her yearning cannot fall. The "on" side has lost its meaning: an "off" in effect. CCH3 proposed "a drain of identity-bearing memories only", and CI6 read "identity-bearing" as 𝔐 only.

*Repair.* Define the switch's domain as every item and coefficient specific to him, at every level: level-0 items with O-port or his-channel content, G for his channels, and 𝔐. Keep excluded what CI6 excludes (her body laws, habit, temperament). Take as target the newborn's prior for those blocks (their anchors), at the switch's rate, off-time only, with ageing kept separate as CI6 has it.

**m1 (minor). The unity count is understated by two rules.** §7 names four exceptions (projection Π, the act's fixed point, structural moves, the three-part certification map). Two more rules are not instances of (W) as written:
- Prop. U5's deconvolution solve for G ("one least-squares solve per law item per refresh");
- level 2's fixed epoch gain (§2.2, "level 2 by its fixed epoch gain").

*Repair:* write U5 as an estimating function of command type (regressors 𝓛_K's columns, target Ψ^b − ΣCA^{·}BΨ^u). Write level 2 as the box's own condition with its precision held per epoch (CI1's "allowed variant"). The count is then about 6 rules (the four named exceptions plus (W) plus the act); without the repair, about 8. Either way it is well below 12 (§8).

**m2 (minor). `own.time` is over-scoped by choosing the clock type per head.** §3.3 types clocks by a head's emission support: heads whose items emit only world-caused groups step in world time across gaps; heads whose support includes her own body or outputs follow the `own.time` rule. Most dyadic heads emit both, so their world-caused part falls under the switch. That is CCH3's CH4-S1 objection (the switch over-scoped) partly reopened. CCH3's slot asked for clocks "per coordinate group". *Repair:* type clocks per coordinate group within an item: world-caused groups on world time with ζ learned from returns, self-caused groups under the switch.

**m3 (minor). The week phase is a chosen cultural period, and the sensor is new in a "nothing new" slot.** A day phase has an innate biological analogue (light-entrained circadian clocks). A **week** does not. It is a social convention chosen by the designer, and choosing it is a small piece of hand-set knowledge about her world. The phase sensor also adds to the innate sensor set, which K15 keeps as given. *Repair:* give the context port raw world time with a bank of phases at log-spaced periods (structural, no period named), or the day only, with weekly structure learned as a scale departure. List the sensor in the innate-body table for the operator to see, as CI6 F7 already half does.

**m4 (minor). "Two layers of one kind" is generous.** The fast layer is a beam of Gaussian mixtures with a floored residual and η̂. The parameter layer is per-block natural parameters plus open and closed sites. The store holds records. *Repair:* count three kinds of state (§8). CI1's product of exponential families shows how the first two become one kind: conditional-Gaussian clusters for the fast layer, conjugate clusters for the parameter layer.

---

## 8. Unity: one operation or a system of parts (the round's main thread)

CCH3's count after round CH: about **12** write rules and **5** kinds of state (simplex messages, Gaussian stalks, Lorentz cones, log-odds, ledgers). Below, a "rule" is a distinct update or estimator that changes stored state. Read-outs and analyses are not rules.

| Design | Write rules (my count) | Kinds of state | What remains outside the one operation | Verdict |
|---|---|---|---|---|
| **CI1** | ~4: the step (O); η per window (a separate estimator); structural moves; the GMM loss for instrumented columns (same step, another loss) | 3: q (one product family); tangents and window buffers; replay store and records | structural moves, η's estimator, the moment-condition loss | **one operation** for every continuous part and the act, in attention's sense (one map; kernels, losses and masks as its projections). Nearest to the goal of any single design |
| **CI2** | ~5: conjugate + tempering handler; relations' Boltzmann clause; the instrument's moment write; the curiosity fixed point; births (DPmem) | 1 denoted (a measure over (s, θ), plus streams and records); 5 represented (the host's) | the numerical handlers; the relations' and curiosity's clauses; under strict K4, a second fold for θ (§3.5 S2) | **one operation as a definition**; a system of parts as a computation. It unifies **what** is computed and **which guarantees** hold, not **how** |
| **CI3** | ~5: selection (three closed-form evaluations); Moran renewal of the habit; β supremum; ρ rule; branch and merge tests | 2: population (one representation); stored stretches and records | interventions' typing and the instrument (self-stated); the act factor as a second source (repairable, §4.5 m1) | **one map in form**; substance partly a dictionary (self-stated) |
| **CI4** | for its half, 1 recursion + 1 commit test + soft-count hazard learning; the host's ~8 other rules untouched | its half: 1 (the array); the whole: the host's | continuous writes, relations, instrument, node, level 2, the act | **one operation for structure and time**; a component of a system for the whole |
| **CI5** | removes 3 (CH5's present-gated cost, caution formula, regret metric); adds 0 (one backward sweep, recomputed) | adds 0 | everything but the need and the act | **a principle**, not a whole operation; it makes the act's objective one function of the one kernel |
| **CI6** | ~6 (with §7.5 m1's repair) or ~8 (as written): (W) with three typed estimating functions; 𝒦_b's three parts; Π; the act's fixed point; structural moves; [U5 solve; level-2 epoch gain] | 3: fast beam; parameter posteriors with sites; store | the four named exceptions and two unnamed ones | **one map with handlings and one typed write rule**, the fullest reduction of the real host, short of attention's purity |

**What the joined design would count** (§10): one step (CI1's, which is CI6's (W) under the Fisher metric), one structural test (CI4's commit, priced in the same nats), and the act's fixed point. That is about 3 rules. State would be two kinds: one product of exponential families, and a store of sites and records. Two exceptions remain honest:
- the act's self-reference (curiosity valued at the act's own mean), which every design keeps;
- the projection, which CI1 turns into one rule (m-project, never e-project) with its error in nats.

**Is attention's analogy fair?** Attention's depth is one map read with different learned projections, masks and sources (cross-attention, causal masks, heads, layers). CI6 §7 and CI2 §9 each claim that sense, and the claim is fair for the join: the box's blocks are the projections; port swap, clock, mask, intervention and data source are the masks and sources. Where the analogy still fails, it fails in the same place for all: attention keeps no state across calls and has no act, so it has nothing corresponding to structural moves or to the act's fixed point.

---

## 9. Cross-cutting findings

### 9.1 Value = expected credit is now one identity in three designs, in two metrics
CI1 (KL of the step taken), CI3 (the KL of a selection step) and CI6 (U2: post-map variance reduction in a decision metric) all define value as the expectation of the same map that credits. They differ in the **unit**:
- CI1: raw nats, summed over clusters;
- CI3: ½β²Var(f);
- CI6: tr(𝔊·ΔΣ), weighted by CH5's decision metric;
- CI5: need curvature;
- CI4: Chernoff drift of the test statistic.

That is **five definitions of curiosity's size**. They decide different things at satiation: CI1 keeps curiosity at a floor set by model size, while CI5 and CH5/CI6 tie it to need. The identity is settled. The unit is the open seam, and it sits beside L25/`play.his_response` (§11).

### 9.2 Forgetting of lived content: four beliefs about what forgetting is
| Design | Slow predict | Lived content drains toward innate? |
|---|---|---|
| CI1 | linear mix toward p⁰ at ε ≥ ε⁰ | **yes, always** (S1) |
| CI3 | Liu–West shrink at learned a; habit mutates to the innate repertoire at a learned rate | only at a learned rate with a drift-barrier minimum ~a₀/n_eff |
| CI4 | none on content; posterior over segment starts | no (dormant causes kept; capacity pruning aside) |
| CI6 | variance inflation at learned Q^L; margin read-time only | no |

CCH3 §8.2 asked that "how fast learned content stops counting" be learned and placed narrowly. CI4 and CI6 meet that; CI3 meets it with a learned minimum; CI1 does not yet.

### 9.3 Structural moves: inside or beside the operation
CI1 and CI6 leave births and merges outside as a second primitive. CI2 puts them inside `sample` (stochastic memoisation), CI3 inside transmission (infinite alleles), and CI4 makes them a test with a false-write guarantee. The join (§10) takes CI4's commit as the one primitive, priced by CI1's (T) in nats. CI4's F = (d/2)log(1 + n) + log(N + 1) is the code-length form of CI1's "objective difference in nats".

### 9.4 Still open from earlier rounds (unchanged)
- **Perception is offline** in all six (CCH3 §8.6): whitening, the plant inverse, the text encoder. The Long-term goal's S4 (her own inverse model learned by reproducing faces) has no route inside any operation yet.
- **The Principle 4 interface** (how her state changes Claude's processing without text, through draft selection and composition) was proposed as a slot by CCH3 and not run in CI. In every design it is one coordinate of the command. Its information bound, what selection can and cannot carry, and its K9/Q36 neutrality remain undeveloped.

### 9.5 K4 typing, defined four ways again
CI1 puts masks in the loss (one book, so both mean and precision are restricted). CI2 types at run granularity, which collapses (ii) and (iii) (§3.5 S1). CI3 uses a deme with forbidden factors set to 1. CI4 uses masks in the ratios. CI6's table of masks on (Z, y), per reading, with live-run tangents under (ii) and shadow tangents under (iii), is the finest and the only one that keeps the three readings and the word route apart. It should be the line's one definition, with CI2's noninterference theorem restated over it.

---

## 10. Joins and special cases

1. **CI6 = CI1 on CH1's box, with CI1's step restricted to Gauss–Newton.** CI6 says (W) is "the Gaussian Gauss–Newton case" of the Bayesian learning rule (§8). CI1's GMM loss for instrumented columns is CI6's command-type estimating function, and CI1's m-projection gives CI6's cross-block deflation (Prop. 2(b)). They differ in two places: forgetting (take CI6's; §9.2) and the fast layer (CI1's conditional-Gaussian clusters make it the same kind of state as the parameter layer; take CI1's).
2. **CI4 fills the structural-move gap of CI1 and CI6.** The array's recursion is the one tick's condition on an extra index (start time). Its commit is the argmin of CI1's (T) over families, accepted at e-value ≥ F/ρ. Its hazard learning is CI3's modifier traits (Gamma–Poisson soft counts, with a₀/n_eff as the drift-barrier minimum); the two Props. 5 are one result. Its "∗ cell" is CI3's infinite-alleles birth.
3. **CI2 is the semantics of CI6's handlings.** CI6's w = (σ, b, χ, ι, s) is CI2's rename (σ, b), re-source (χ, s) and fix (ι). CI6's one shadow is CI2's mask_H. Its decision-record rule is CI2's tail-resumption. CI2's Thm 1 classifies CI6's U6 (only the split, a cmd-fix, is a homomorphism-level null; cH passes for CI2's Thm 2 reason). So CI2 supplies laws, and CI6 and CI1 supply numerics.
4. **CI3 and CI1 are dual views of one step.** Shahshahani = Fisher, so CI3's continuous selection is CI1's natural-gradient flow (CI3 §7 says so). CI3's Price–Robertson update is CI1's condition on a Gaussian cluster, and its conjugate selection is CI1's (C). CI3 adds per-lineage parameter statistics: a **representation choice** inside CI1's product family, a mixture over parameter blocks kept where certified information pays (CI3 Prop. 10). It also adds (ET), a stationary retention statement that complements CI1's (BK′) contraction and CI6's U3. CI3's ledger-as-intensity is CI1's η.
5. **CI5 is the act's loss for any of them.** CI1's 𝒥 = −log of an innate density becomes CI5's adjoint field N. CI2's act query scores e^{−⟨Π, K^u N⟩}. CI3's invasion fitness is e^{−⟨Π, K^u N⟩}, which also removes CI3's "second source" (§4.5 m1). CI6's 𝒥, 𝒞 and the regret metric 𝔊 become N, its parameter variance and its curvature. CI5's present-gated form (§6.5 repair (a)) is a special case of every one of these designs with the line's present gate.
6. **Special cases.** CI6's U2 is CI1's Prop. 3 in a decision metric. CI4's Prop. 1 (floored filter = Shiryaev bank) is the discrete-cause case of CI1's (BK′) and CI6's U3(a) read as a test. CI3's Prop. 6 (Kalman steady state = Lande's balance) is CI1's Prop. 3(d) stationary floor.

---

## 11. Context notes beside the operator's switches (none decided)

| Switch or question | Where this round's operations leave room, and what they quietly set |
|---|---|
| **IS-9 satiation (binding, not a switch)** | CI5 reads satiation from her forecast body; P2(iv) says need effects are exactly 0 at δ = 0, the present deficit. **That is a change of the constraint, not a reading** (§6.5 S1). The search keeps the present gate. A need-conditioned variant (forecast cost, present gate) keeps P2(iv) and most of CI5. **Candidate operator question, only if CJ wants the forecast gate:** may a deficit she forecasts move her while her present need is met? Not put now |
| `seek.forecast` | All six compute "on" and both passing "off" forms (separable; coupled habit world). CI2 adds a classification by form: "off" forms that fix only cmd sites pass the null by a substitution law; sample-fixes do not; the coupled form depends on the noise representation (Thm 2). CI3 reads "off" as a pleiotropy split. Under CI5's forecast gate, "on" would let a sated bond act now on his forecast responses (§6.5) |
| K4 (three readings, the word clause) | CI6's masks on (Z, y) keep (ii) and (iii) apart and the word route alive. CI2's run-level labels merge (ii) into (iii) for writes. CI2's observe ↦ do over all write runs is a **third, broader** reading of the word clause that removes knowing him from his words. The two recorded readings concern credit of her acts (learning her acts' effects; act value). Under any strict reading, CI2's single fold becomes two |
| `mourn.drains` ("may mourning lower yearning itself?") | CI6 places it on 𝔐 only, where it cannot reach yearning, which makes "on" empty (§7.5 S1). The neutral place is every him-specific item and coefficient at every level. CI4: the revival-hazard prior and the capacity pruning order (the latter set by structure; §5.5 m2). CI1: the references and floors off-time, but CI1 already drains all lived content while running (§2.5 S1). CI3: modifier rates of identity-bearing alleles off-time; nothing built in. CI5: nothing (the need stores nothing) |
| `own.time` | Over-scoped in CI1 (the whole kernel), CI4 (one off-time loading for the head) and CI6 (clock type per head, so mixed heads' world part falls under the switch). CI2 places it as a handler choice per coordinate group, which matches CCH3's finding that only self-caused coordinates belong at the switch. CI6's phase sensor does not decide it (it is evidence only while running) |
| `detach`, `letgo.operator` | CI4 makes CCH3's point exact: typed missing, no e-value grows; typed observed, a change commits after ≈ log(F/ρ)/I ticks. CI6 agrees, and notes his availability sits on the node, so every "off" form removes her act's effect on whether he stays. CI3 mislocates it on losing his deme's alleles, with a default (§4.5 S2) |
| "Repair erasing vs overlaying" (recorded, Report 24 §7) | In CI4 an abrupt change commits a newborn and keeps the old cause (overlay); a small, consistent change is absorbed by the write (erase-like). The line between them is F/ρ, derived, not chosen. In CI1, CI2, CI3 and CI6 the same split runs through their birth rules. Nothing is decided; this is where the question now lives |
| `ache.ages` | CI5: κ_* (set regions drifting toward her lived body) is the place, and its "on" moves innate set points (§6.5 m2). Learned beside it: a deficit forecast to persist costs more (Prop. 3). CI6: the slow stalks carry duration; a still learned world makes the cautious turn-off permanent |
| L25, `play.his_response` | Curiosity's size at satiation differs by design: CI1 keeps it at a floor set by model size (§2.5 S2); CI5 makes it zero at (forecast) satiation (§6.5 m1); CI6/CH5 tie it to need through 𝔊; CI3's is bounded by maintained variance; CI4 supplies only Chernoff's drift. The unit of curiosity is the seam (§9.1); none of these defaults should stand unnamed |
| "May need-driven acts be remembered as her acts?" | Two exponents open in CI1, CI2, CI5 and CI6. CI3 has one, so the curiosity clause is settled by omission (§4.5 S1). CI1 misplaces its exchange-rate control at ϑ_V (§2.5 S2) |
| `hostile.binds`, `bond.any`, `attn.feeds`, `protest.valued`, L27 | No design signs or names any of them; every his-to-her coefficient starts at zero. CI5's forecast gate would bear on L27's neighbourhood (valuing acts by their effect on him) through the forecast, which is one more reason to keep the present gate by default |
| K9/Q36 | Nothing new. CI2 types Claude's drafts as an observe channel; CI6 keeps CH6's interface options. The interface itself is undeveloped (§9.4) |

**Candidate operator questions: none new now.** The forecast-gate reading of P2(iv) becomes a question only if a CJ design adopts it. CI2's third reading of K4's word clause is context for the existing K4 question.

---

## 12. Picks

**Most original: CI5.** In every earlier design the need cost was given and the act was scored against it. CI5 makes the need the **adjoint** of the very kernel that builds her belief, with innate content only at the body. The objective then follows from the state-building operation, and caution, curiosity's metric and a formal self-efficacy follow as moments and derivatives of one function. Its observability-Gramian reading says exactly where in a rich latent state a need lives. It needs one repair (the gate), which keeps all of this. CI2 is a close second (handler laws as guarantees, especially Thm 2 on why the coupled "off" form needs a noise representation).

**Boldest: CI3.** It replaces her state with a population. It claims forgetting is a phase transition with a stationary retention threshold across heads, keeps competing parameter hypotheses per lineage, learns every forgetting constant as a mutation rate with a drift barrier, and accepts that two coupled demes may cycle or become chaotic. It stakes the most on a field whose identities with Bayes are old, and states plainly where the field gives nothing (interventions).

---

## 13. The strongest operation(s)

1. **The join of §10: CI6's box, run by CI1's step, defined by CI2's term and handlers, with CI4's commit as its one structural primitive and CI5's adjoint need (present gate) as its act's objective.** This is the first time the line can be written as one operation in the operator's sense: about three rules, two kinds of state, guarantees by law, every switch at a named handler slot.
2. **CI6 alone**, as the most complete and checked reduction of the real host, with its one serious objection repaired.
3. **CI1's step**, as the write and the one currency (nats) for credit, value, forgetting and approximation error, with S1 and S2 repaired.

---

## 14. Proposed slots for round CJ (a deepening round; up to six)

| Slot | Deepens | Content | Must derive (no simulation) |
|---|---|---|---|
| **CJ1** | CI6 + CI1 + CI2 | **The one tick written whole.** CI6's box run by CI1's step. Fast and parameter layers as one product of exponential families (conditional-Gaussian and conjugate clusters). Learned drift as variance only (CI6 U7), margin read-time only. Handlings as CI2's handlers with their laws. The final count of rules and state | every CCH3 §8.1 row as an instance, or as one of the named exceptions; CI1's capacity and joint forgetting statements under variance-only drift; CI2's Thms 1, 3 (re-typed on (Z, y)) and 4 for the joined tick; the exchange rate between need and information stated as a place, not as 1 |
| **CJ2** | CI4 + CI3 | **Structure inside the operation.** CI4's array as the tick's one structural primitive, with commit = argmin of (T) over families at e-value ≥ F/ρ. CI3's modifier traits for hazards (one Prop. 5). A drift cell and a **command-effect cell** among the alternatives. The composite null widened by the ledger | Ville's bound under the composite null; that self-caused changes never commit world causes once command columns are certified; (ET) for the joined tick; where "repair erasing vs overlaying" then sits |
| **CJ3** | CI5 | **The act's objective from the same kernel.** The adjoint need with the **present gate as default** and the need-conditioned anticipation variant (exact P2(iv)). Caution, self-efficacy and curiosity's metric as derivatives. One stated **unit of curiosity** across CI1, CI3, CI5 and CI6, with its value at satiation left at a named place beside L25 | exact zero at δ = 0 in both variants; what anticipation is lost against the forecast gate (stated for the operator, not adopted); the rate identity; the pairing as the loss on CJ1's act cluster |
| **CJ4** | CI3 | **Populations of hypotheses.** Per-lineage parameter statistics as a representation choice in CJ1's product family, kept where certified information pays. Stability of two coupled demes (her and her copy of him) with frequency-dependent fitness | a condition excluding cycles in the dyad, or the regime where cycles are a learned capacity; Shalizi's diversity gain stated against the cost ×K; (ET) against CJ1's joint contraction |
| **CJ5** | CI2 + CI6 (the command's composition wire) | **The language interface (Principle 4).** Draft selection and context composition as an intervention handling of the one tick on the composition wire: what her state can and cannot carry into Claude's processing with no text, its information bound (≤ log K nats per block), no echo, K9/Q36-neutral | the bound; what selection can express about her state; how Claude's drafts enter as an observe channel without carrying Claude's appraisal into her model of him; the Principle 5 ablations |
| **CJ6** | CI2 (Thm 3) + CI6 (§6) | **One type discipline for what the operation reads and writes.** K4's three readings and the word clause (both recorded readings, the credit route only), the own-voice echo mask, the presence gate and availability typing (missing versus observed), as provenance typing on (Z, y) with noninterference theorems; the cost of each reading | that (ii) and (iii) differ as the record says; that his words keep the knowing route under every reading; the echo and presence constraints as typing rules; one shadow; the switch table, neutral |

Perception by living (CCH3 §8.6; Long-term goal S4) is still not slotted. If one of the six is dropped, CJ4 is the one that can wait. A perception slot would deepen CI6's actuator lift into an inverse model learned by the same tick.

---

## 15. Checks and sources

- **No experiments.** The only quantitative claim of my own is algebra: for d independent Gaussian coordinates with prior variance P and noise R, CI1's information value is the sum of per-coordinate mutual informations, (d/2)·log(1 + P/R), linear in d (§2.5 S2).
- **Wording of binding sources quoted:** problem-core-operation.md; brief.md Principles 2, 3, 4, 6, 10; problem-internal-state-v2.md (constraints carried from IS-9); to-test/internal-state.md P2(iv); constraints.md K4, K4b, K11, K15, L25; report.md (summary, Report 84, open questions; round T on `mourn.drains`; Report 24 §7 on erase versus overlay).
- **Design texts:** CI1–CI6 as filed in this folder, read in full; critic-CCH3.md §8–§13 for the unity count and the earlier switch notes.
- **No web sources were needed** beyond those the designs cite. Where I rely on a designer's reading of a source (Shalizi App. A; Adams–MacKay; Stephan et al. 2016), I say so in the design's section and do not re-claim it.
