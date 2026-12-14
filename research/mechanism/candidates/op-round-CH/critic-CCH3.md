# Critic CCH3 on round CH: the goal, the Principles, hand-coding, breadth and seams (CH1–CH6)

Critic CCH3, round CH (deepening), 2026-12-14. My angle is the CCH3 row of 00-brief.md:
- the goal in problem-core-operation.md: one general core operation, with the depth of attention, and nothing named in it;
- hand-coding: anything that names or presupposes a situation or behaviour counts, including priors, losses, slots and gates;
- breadth: what could emerge after learning, and what the operation cannot represent at all;
- fit to brief.md's Principles: emotion from a rich learned state (P2), reading the other through her own body (P3), learning by living, the single formal core (P10);
- seams between parts, and whether a design quietly decides an operator switch.

**Read first, and binding:** round CH's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §1–3 with the 2026-12-01 annotations (K4, K4b, K9, K10); the summary, Report 83 and the open-questions list in report.md; all six designs in full; critic-CCG3.md, to check which of my previous round's seams closed (§9).

The form follows critic-CCG3.md. Every objection carries a repair. A design is called fatal only if no repair keeps its core. I worked independently of CCH1 and CCH2 and read neither. **Nothing was simulated and no check was run.** Every statement is about the equations as written. Two web searches confirmed two bibliographic records used in the slot proposals (§14). Where I touch the mathematics (CCH1's angle) or prior work (CCH2's), it is because the point bears on a Principle, on breadth or on a switch.

---

## 1. Summary

| | Fatal | Serious | Minor | Names a situation | Decides or narrows an open question implicitly |
|---|---|---|---|---|---|
| **CH1** copied law tower | 0 | **3.** (S1) The joined host is now a system of modules: about a dozen distinct learning rules and five kinds of state inside one tick, held together by one generative model, not one operation (§8.1). (S2) The structural rule "no command modulation below ε_act" keeps her acts out of every slow head, so a slow state she regulates by acting has no direct route (Principle 10 lists regulation). (S3) Its K4 table says that under readings (ii) and (iii) "no lived route for his signals to move her need" exists and `seek.forecast` is moot. That is true of his face only; his words (H_T) survive every reading (CH6 §5) | 4 | none | the K4 table (S3) misstates the context the operator would decide K4 in |
| **CH2** run-information ledger | 0 | **2.** (S1) Two books per belief: the free energy writes the means at the complete-data gain while the ledger certifies their spread, so each slow quantity has two posteriors under two definitions (Principle 10). (S2) "K4 readings as credit choices" implement only the certainty side. K4 restricts writes, and under readings (i)–(iii) the free energy's means still learn from what the reading forbids | 3 | none | under "off", value of information about his responses is zero by construction (a scope clause of `seek.forecast`, shared with CH5; minor) |
| **CH3** evidence-paced forgetting | 0 | **2.** (S1) `mourn.drains` is placed on λ_d, one power discount that drains **all** learned content (her body laws, her habit, her temperament) to its innate start. Setting the switch would set how long her whole learned self persists. (S2) The per-head floors are placed beside `detach`, but the design's own Theorem E says that where his face is observed (a partner present who no longer answers) the floor does not bind. What binds there is how partial absence is typed and what her act does | 3 | none | (S1) couples a switch to a stability pace |
| **CH4** renormalised instrumented hierarchy | 0 | **2.** (S1) The slow blocks run on **session** time. Block 20 ("day scale") spans 14.6 h of session, about two weeks of life at 1 h a day. So world-time rhythms (the day, the week) are reachable only as rare departures, and the dyadic, affine-in-scale law predicts no privileged scale at all. Its own.time note also puts "whether coarse clocks count off-time" wholly at the switch, although by its own §7.1 split the world-caused part is learnable. (S2) Joined to CH1, its Lorentz blocks and CH1's Gaussian stalks are two predictive layers on one stream, both scored by the same bank. As written that double-counts evidence, and the host gains a second state geometry | 4 | none | (S1) widens `own.time`'s scope beyond its wording |
| **CH5** decision-time dual act | 0 | **2.** (S1) The habit's stationarity under learned drift needs a discount r_h toward the **innate** prior, which also drains what she learned by living. So at ϑ_V < 1 her repertoire either fills her range or erodes back toward the newborn's: the open exponent is coupled to repertoire retention. (S2) Its curiosity is "spent against learned drift", but no host design learns drift (CH3's λ_d is a pace; CH1's floors are margins). Whether curiosity is ever spent then rests on the fallback bank's hand-set levels and its prior mass on "no drift" | 4 | none | scope clause of `seek.forecast` (as CH2) |
| **CH6** split command and the other's node | 0 | **1.** (S1) It reads K4's clause "his words enter credit only as recorded disturbances" as **fixing** "off" on words under the original K4. "Credit" can also be read as learning only, which leaves `seek.forecast` open on words, and K4b's scoring clause ("his face, his engagement or his time") also bears on it. One reading is offered as the effect of K4 | 3 | none | (S1) would move part of `seek.forecast` under K4 by interpretation |

**No design names a situation or a behaviour in its mechanism.** Every behaviour is a marked illustration. This is the sixth round running. The places closest to hand-shaping are structural choices that are argued: CH1's same-stalk agreement and lead–lag as the first cross relations (a bias toward synchrony, kept from CG5); CH3's head order ≺, fixed at birth; CH4's grouping of coordinates into four groups by channel type; CH5's centring ψ̄ and its split of forgetting into belief and margin; CH6's fork sentence. None names a situation. Each is minor (§§2–7).

**The round's main finding from my angle (§8.1): the line is no longer one operation.** Six designs each deepen one part of the joined host, and each part is well argued. Put together, the host is: a box with heads of items, two-port laws (MNIW), sheaf relations (Boltzmann EM), chains of conjugate rows and habit maps; three copies of it (her, M, N) plus a fourth under strict K4 (a shadow, defined separately in CH1, CH2, CH4 and CH5); a second, Lorentz-cone predictive layer over a Haar transform (CH4); a parallel certainty ledger (CH2); a second covariance per unit (Σ^V, CH5); a decision record; a replay store; and an act that solves its own free-energy problem over distributions. I count about twelve distinct write rules (§8.1, table). Attention is one map, softmax(QKᵀ/√d)V, and multi-head, multi-layer models repeat it. This host is a probabilistic program assembled around one generative model. That is close to Principle 10's "single stated objective" in spirit, but it is a **system of modules**, not "one operation, defined once" in the operator's sense. It is repairable (§8.1): one box with two symmetries (port swap across persons, clock subordination across scales), one write rule for every block (the natural-parameter Bayesian learning rule, with the ledger as its temperature), and the act, the "off" forms, replay and the K4 shadow expressed as different handlings of that one box's four actions. Nothing in the six designs has to be lost for that, but some parts must be re-derived as instances or dropped.

**Second finding (§8.2): one constant is asked to do three jobs.** CH3's λ_d (a pace that also carries `mourn.drains`), CH5's r_h (the habit's discount toward its innate prior, needed for stationarity) and CH5's learned drift Q^L (needed for curiosity to be spent) are the same kind of quantity, a forgetting of learned content. No design learns it, and none separates the stability margin from the switch.

**Third finding (§8.3): the "off" estimand narrowed to two forms with a scope difference, but three designs still call a failing form a repair.** CH1 (H2b) and CH6 (C-2) show independently that drawing the node "given the situation" (configuration path) can still fail the sharp null when her command moves the situation. CH2, CH4 and CH5 still describe that form as the repair of Miles's flaw, and CH4 uses it. The two forms that pass are CH1's coupled habit-world form (cH, a cross-world natural effect) and the separable form (CH1's sep = CH6's (s)), and they differ in what "through him" means.

**Picks.**
- Most original: **CH4.** Slow state as the fast transport run on a learned random clock whose mean and amplitude follow a learned law in scale. This is the first answer in the line to "learned by living at the scale of days" that does not put innate content where data are missing: it puts an extrapolation with its width.
- Boldest: **CH6.** It splits her one command into two causal copies, makes the separable effect a typing fact of her own model, and identifies a contrast her life can never show (the copies are never apart) from her own act's noise.

**Joins (§11).** CH1's sep is CH6's (s). CH1's Prop. 6, CH4's Prop. H and CH6's Prop. I are one device (impulse responses to her act's residual). CH2's (PE), CH1's (PE), CH4's ψψᵀ/S and CH5's (Φ-PE) are one certificate, of which CH2's is the full form. CH3 is the stability of CH1's host and removes CH1's ε_act rule. CH5's decision record contains CH4's frozen regressors and CH2's decision-time habit features. Four shadows are one object.

**Strongest (§12).** CH1's box as the host, with CH3's stability, CH2's ledger folded into the write, CH5's act, CH6's node and split, and CH4's tying used as the way the one box is reused across time scales.

**CI slots (§12):** six, five from fields not yet used.

---

## 2. CH1: the copied law tower

### 2.1 Strongest form

One box type B_θ: H heads of items, each item a content, a stalk z with a two-port law (her output and the other's output, both in her actuator coordinates, centred, from zero), CG5's sheaf relations among stalks, chains of conjugate rows with two log-linear modulations, and habit maps. Run three times on one copied wire with ports swapped: her (level 0), her read of him as a tied section (level 1), her own backward statistic run forward as his read of her (level 2). One tick: a split-step predict (contracting laws, then sheaf relations) under one fixed norm, a joint sweep projected to per-head messages, certified writes, and an act scored by her need cost under do(u). It closes CG1's, CG5's and CG6's serious objections: (CW) is replaced by the prediction-error write; level 2's update enters the gain matrix; co-emission is restored, so "off" no longer reaches into shared contexts; the copied wire is a per-block hierarchy whose pooling is set by her own prequential evidence ("she copies him as far as copying predicts her"), which is Principle 3 and D171 with no new operator place. It adds the coupled habit-world "off" (cH), which passes the sharp null, and the node's coefficient identified by her own act's impulse responses. As a single statement of what "one box, read in another person" means, it is the line's best.

### 2.2 Hand-coding

| Item | Kind | Verdict |
|---|---|---|
| four port types S, O, Bd, C | typing from constraints.md §1 | not a situation |
| same-stalk agreement ρ_c and lead–lag ω_c as first cross relations | structural bias toward synchrony | minor (m1), kept from CCG3; argued and ablated |
| ε_act: heads below this floor carry no command columns or modulation | structural rule | serious for breadth (S2); not a situation |
| level-2 depth, k_M, s̄ | computation tolerances | fine |
| τ_b by prequential evidence | design rule, not a value | fine; it lets copying emerge (D171) |
| "no innate perceived-to-motor coupling" | structural, alternative named | fine |

### 2.3 Breadth

Can represent: her causes moved by her and by what he displays; his state read through her own laws; a belief about how he reads her; mirroring and imitation as learned pooling. Cannot: relations positive among three stalks but not pairwise; non-normal transients beyond the contraction bound; ToM depth beyond two; and (S2) a slow state her own acts move directly.

### 2.4 Principles and seams

Principle 3 is met most literally here (copy, swap ports, lift his face through her own plant's inverse). Learning by living holds for laws, rows, relations, pooling and level 2; perception maps (keys, encoder) remain offline (CCG3 §8.6, unchanged). Principle 10: see S1. Seams with CH3 (message type) and CH6 (node, K4) are in §8.

### 2.5 Objections

**S1 (serious). One operation in name; a system in fact.** Equation (O) is one line, but the tick contains: MNIW conjugate writes at a tempered weight α_t from a sensitivity recursion; Boltzmann online EM for relations and cross-edges with per-window Louis information; CG3's (Cert) for stored stretches; CG4's instrument with decision-time regressors for command columns; a back-door write plus local projections for G; a prequential one-dimensional search for each τ_b; a fixed-gain EKF for η refreshed per epoch; Boyen–Koller projection; guarded merges; nested rejection for the act; three rollouts (TE, cH, sep); and, under reading (iii), a fourth copy of the box. The split step is two factors learned by two different rules, and CH1 says so (Prop. 1(c)). These are well chosen parts, but "one operation, with the depth of attention, from which many behaviours follow without being named" (problem-core-operation.md) is not what this is. **Repair:** state one primitive, the box tick as four typed actions on a port graph (predict, condition, write, intervene), and show every other part as an instance: levels as port swaps; CH4's scale blocks as the same box on subordinated clocks; every conjugate write as one natural-parameter step (Khan and Rue's Bayesian learning rule), with CH2's ledger as its temperature; the act, cH/sep and the K4 shadow as different interventions or maskings of the same tick; replay as the condition action on stored stretches. Anything that does not reduce (the sheaf relations' Boltzmann phases are the likeliest) is either re-derived as a conjugate block (Gaussian relations have a natural-parameter form) or argued as a second primitive. §8.1 develops this.

**S2 (serious). Her acts cannot move slow heads.** Prop. 3(b) adopts "a head whose floor is below ε_act carries no command modulation and no command columns", so that (Eff) need not hold there. CH1 names the cost (weakness 6): a slow state she regulates by acting must live in a fast head or be reached through relations. Regulation is one of Principle 10's components, and a mood that lasts and is changed by what she does is the ordinary case. A stability convenience has become a limit on what can be learned. **Repair:** drop the hard rule. CH3's Theorem J checks (Eff) per head against the **evidence-paced** margin 1 − δ^h_t, which is O(1) wherever her body separates that head's causes. Where it is not, shrink the head's command prior in proportion to its floor (a learned-from-zero column with a tighter prior), and keep the stability statement conditional, as CH3 does. Under the (M)-style projection, the act's entry can be clipped like a law, rather than set to zero.

**S3 (serious). The K4 table erases the word route.** §6 says, under readings (ii) and (iii): `seek.forecast` is moot, M is pure simulation, there is "no lived route for his signals to move her need at all", "Principle 6's 'learned from by living' has no place". K4 restricts H_F (his face, head, gaze, prosody, breathing). His words are H_T, and K4 says they "enter credit only as recorded disturbances", which restricts credit, not learning that his words move her. In CH1, words reach her only through M's word-habit map and cross-edges y → x, and the table zeroes y → x wholesale under (ii). CH6 §5 corrects this: the word part of the node lives under every reading. This matters because the table is the context the operator would decide K4 in, and it overstates what strict K4 costs. **Repair:** split every his-to-her coefficient by channel type (face lift, word lift), as CH6 does; zero only the face part under (ii) and (iii); let M learn from his words on a face-free M under (iii).

**m1 (minor). Synchrony bias** (kept from CCG3 CG5 m1): same-stalk agreement is a structural preference for mirroring as the first relation available. Argued and ablated; fine as an inductive bias under D171. **Repair:** none needed beyond the stated ablation; report its effect on the S5 contagion claim, since a built-in preference for same-cell coupling would show up there.

**m2 (minor). cH depends on a designer's coupling of the chains.** Its value where paths exist depends on the innovation representation, "a stated synchronous coupling for the chains" (Prop. 5(f)). So the number an operator-facing "off" returns depends on a choice no one has argued as a model fact. **Repair:** state cH as the natural direct effect of a structural model (a cross-world quantity) and fix the coupling by the model's own construction (Gaussian innovations canonical; chain jumps by a stated, argued uniformisation); or offer sep alone where the representation is not canonical.

**m3 (minor). His absence.** M's items carry "no term for his absence beyond the availability mask". Good, but the mask's typing (missing versus observed-as-neutral) decides what the floors do at `detach` (§5.5 S2 on CH3). **Repair:** state the mask's typing per channel in the host, once.

**m4 (minor). The (iii) shadow as a fourth copy of B_θ** duplicates CH2's learning-sector filter, CH4's S^sh and CH5's S^sh. **Repair:** one shadow for the line (§8.4).

---

## 3. CH2: the run-information ledger

### 3.1 Strongest form

One certainty state for every slow quantity, defined against the information that the filter she actually runs carries about it: an awake prediction-error certificate (full tangent, below the conditional Fisher information for any predictive law, by one Cauchy–Schwarz step), stored observed information per stretch, replaced in replay, a window-sum projection (with the new finding that CG3's per-stretch clipping over-credits ×1.4–×6), a cross-block Schur deflation, and a one-sided sandwich check against the world. Curiosity's preposterior information is defined as the expected awake credit, so what she values and what she is credited with are one formula (Prop. 7). Hindsight earns no certainty (Prop. 8). Principle 10's "certainty earned only from the world" is made exact, and the inductive bias (under-confidence where the world is poorly seen) fits an internal state that must not over-learn from one person's few hours.

### 3.2 Hand-coding

None. Blocks are anonymous; tag cuts, moment sets and low-rank storage are structural or computational, and argued.

### 3.3 Breadth

Certainty becomes its own coordinate: equal exposure, unequal certainty; confusable causes lose certainty together; read-outs (valence, arousal) can depend on honest certainty. It adds no new behaviour beyond the host's; it makes the host's caution, curiosity and gates honest.

### 3.4 Principles and seams

Strong fit to Principle 10's "certainty earned from the world". Seam with CH1 and CH5 (who credits the mean write) in S1; with K4 in S2.

### 3.5 Objections

**S1 (serious). Two books per belief.** "The ledger is not a correction applied to the free energy's over-certain precision. It is a separate quantity." The means are the free energy's, written at its own complete-data precision; the certified precision is the ledger's; "the free energy's internal precision is used only inside its own E-step". So each block has a mean moved at one gain and a spread certified by another definition. A Bayesian update whose mean step uses a precision ×3–×300 larger than its certified precision (CH2's own K1 table) is not one posterior: the mean moves as if certain and is then reported as uncertain. CH1 does the opposite (it tempers the write itself, α_t). For Principle 10 (one formal core) and for the unity question (§8.1) the line must pick one. **Repair:** make the ledger the temperature of the write. Per block, write the natural parameters at the certified rate (a generalized-Bayes posterior with matrix temperature ℐ^cert(C)⁻¹, Bissiri et al.; the form CH1's α_t already approximates), so mean and spread are one posterior. CH2's Prop. 6 then bounds that posterior's precision directly, and Prop. 7 still holds, since the value is the expected increment of the same quantity.

**S2 (serious). K4 readings as credit choices do not implement K4.** §5.4 makes each reading of strict K4 "a choice of what may earn credit": under (i) his-face coordinates are removed from the prediction error; under (ii) the v-columns' tangent directions are dropped. That limits certainty. K4 limits **writes**: no learning target, write rule or sample weight may be a function of H_F. In CH2 the means are still written by the free energy's complete-data statistics (S1), which under (i) still use his face as an emission target for M, and under (ii) still regress on v. The brief asked me to check exactly this. Read as written, the per-reading numbers CH2 promises ("the information lost in each block") are the cost to certainty, not the cost to learning, and the readings are not honoured. **Repair:** apply each reading's mask to the free energy's sufficient statistics (C_e, Δ_e) and to the ledger together. Prop. 1's argument (dropping moments only lowers the bound) carries over to the masked statistics, so the ledger stays conservative and the reported numbers become the real cost of each reading.

**m1 (minor). The words route.** "Under readings (ii) and (iii) the node is empty" holds for CH2's node v, which is his face on her actuator coordinates. The line's node has a word part that survives every reading (CH6). **Repair:** add the word coordinate to the node and say so in §5.4.

**m2 (minor). A scope clause of `seek.forecast` set by construction.** "Under 'off', a command earns no value for what his response to it would teach her." Whether the switch's "off" covers curiosity about him (as against his effect on her body) is the scope question CCG3 recorded in both readings for CG2. CH2 (and CH5) now compute value only in the "off" world. **Repair:** let the world in which 𝒱 is valued carry its own setting, recorded beside the switch, both computed (cost: one extra moment rollout).

**m3 (minor). Newborn silence.** "Until T_b is positive definite at a mode, a block's certified information is held." With few data many blocks wait; at birth caution is high and certified learning stalls. That shapes the newborn's behaviour (more cautious, slower to commit) through a computational hold, not a model fact. **Repair:** state the hold's behavioural consequence in the ablation table and bound how long it lasts under the innate priors (prior information ℐ₀ is positive definite, so the projection can always certify the prior plus the PSD part of the data).

---

## 4. CH3: evidence-paced forgetting

### 4.1 Strongest form

A stability account true for the filter as run. Lemma 0 diagnoses the line's vacuous rates in one line: Birkhoff's coefficient is invariant under the diagonal scalings Bayes applies, so every Hilbert-metric rate could only report floors. Theorem E replaces it with Dobrushin coefficients of the backward-conditioned kernels: per head, 1/(1 + εβΛ), so the floor becomes **prior odds that evidence must beat**, and forgetting is counted in nats of separating evidence; across heads the coefficient is a sum, not a product of floors. Theorem G: contents forget at their observability. Theorem P: projections counted by discarded mass. Theorem J and (Drift): learning drift's stability condition does not depend on the learning rate. From my angle the gain is conceptual and large: "a reading lasts as long as experience does not contradict it" is now a theorem, and the long memory of a head is something she lives (low floor **and** rarely separated), not a constant set for it. It also removes the reason for CH1's ε_act rule.

### 4.2 Hand-coding

| Item | Verdict |
|---|---|
| per-head innate floors ε_h⁰ | structural, now dwell priors; fine |
| head order ≺ fixed at birth | structural designer order; minor (m1) |
| λ_d with lower bound λ_d⁰ | pace; placed at `mourn.drains` (S1) |

### 4.3 Breadth

Unchanged from the host, except the order ≺: a lower head cannot shape a higher head's predict. What changes is what can be said: a reading can last days and still be revised within tens of ticks when evidence separates.

### 4.4 Principles and seams

Fits "learning by living" well (persistence is lived). Seams: the message type differs from CH1's (CH1 carries per-head Boyen–Koller products; CH3 the joint beam), §8.5; λ_d's three jobs, §8.2.

### 4.5 Objections

**S1 (serious). `mourn.drains` placed on a global discount.** §1.4: every conjugate block θ_b decays toward its innate start at λ_d; §12: "whether learned content drains toward its innate start is the discount λ_d (and its lower bound λ_d⁰). λ_d⁰ = 0 keeps what was learned; λ_d⁰ > 0 drains it." λ_d applies to every block: her own body laws, her rows, her habit, the relations, the copied wire. So the switch's place, as written, would set how long her whole learned self (temperament, repertoire, what she knows of her own body) persists, not whether a loss drains. λ_d is also the slow eigenvalue in (Drift), the pace that lets learning track a changing world, and CH5 needs a learned drift of this kind for curiosity to be spent (§8.2). One constant then carries a switch, a stability margin and a belief about the world. **Repair:** separate three things. (a) A learned drift per block (Kulhavý–Zarrop forgetting with a learned target, as CH5's fallback bank does), which is a belief and feeds Σ^V. (b) A stability margin λ_d⁰ per block, argued as a margin. (c) At `mourn.drains`, an off-time drain of identity-bearing items only (the place CH4 §7.2 and CH1 §6 already name), with ageing and draining kept apart (CG4's separation).

**S2 (serious). The floors are placed beside `detach` where Theorem E says they do not bind.** §12: "whether a reading of a partner may be released without contrary evidence is a question about ε_h⁰ for the heads that carry it ... it does not decide whether silence counts as evidence." `detach`'s recorded wording is about a partner who is **present** but no longer answers. If his face is present, his channels are observed: by Theorem E the reading is revised in O(log(1/εβ)/κ) ticks whatever the floor. What decides the switch's behaviour is then (a) how partial absence is typed (his face present and words missing: are the words missing data or an observed "no reply"?) and (b) what her act does with the revised reading (whether bids stop is a question of the act and its "off" form, not of belief). So the floor is the switch's place only for a partner who is wholly absent, which is `own.time`'s and `ache.ages`'s ground. **Repair:** restate the places: floors for wholly unobserved stretches; the availability typing per channel (a host fact, stated once) and the act for "present but not answering". Nothing need be decided by restating.

**m1 (minor). The order ≺ fixed at birth.** A designer's ordering of heads decides which head may shape which other's predict for life. It names no situation, but it is a structural restriction of breadth argued only by convenience of proof. **Repair:** let replay propose order changes as structural moves (CG3's machinery), accepted only where Theorem J's triangular case still holds.

**m2 (minor). `ache.ages` beside the floors.** `ache.ages` concerns whether a need's pull grows with how long a deficit has lasted. That lives in the need cost (CH5: present precision depends on size, not duration) and in CH4's coarse blocks (duration carried by slow predictions), not in dwell priors of causes. **Repair:** move the note to the need cost and the slow blocks.

**m3 (minor). Online, only floors are guaranteed.** The evidence-paced rates use future observations (CH3 says so). For "the rates mean something" in the sense the slot asked, that is enough for analysis but not for any online quantity. **Repair:** state the online form (filtered odds, a one-sided bound) as a read beside the hindsight one, and keep both fed to nothing.

---

## 5. CH4: the renormalised instrumented hierarchy

### 5.1 Strongest form

CG4's per-scale Lorentz predictive blocks over an invertible causal Haar transform, now tied: every scale runs **one** shared, certified fine transport on a learned negative-binomial clock, and the clock's mean, shape, command gain and amplitudes follow a learned law in scale with exchangeable departures (the logscale diagram of wavelet analysis, used as the law of a dynamical operator). Unseen scales get the law's extrapolation **with its width carried**, not innate content. The certificate is computed once for all scales. The decision-time instrument identifies the held-step response at every lag under any misspecification, and the lags teach the world's own propagation of her perturbation free of confounding (Prop. H). It states the cost of each reading of strict K4 exactly, withdrawing CG4's claim, and names the innate remainder below the data's horizon: one law class with exchangeability, the off-time rule for self coordinates, and the gap tail. For "learned by living, starting from an innate body", this is the most important step of the round: the slow state is now a function of data she has.

### 5.2 Hand-coding

| Item | Verdict |
|---|---|
| coordinate groups (her body, timing, his face and voice, his words) | typed by constraints.md §1; minor (m3) |
| law class: affine plus a few splines in log scale | structural, argued; but see S1 |
| Haar, dyadic, B ≈ 20 | structural |
| typing rule "a route carries a lived effect only if its emission has a known exogenous part" | structural, argued (CG4) |

### 5.3 Breadth

Scale-free and short-memory structure exactly at its two limits; scale-specific structure only as departures, learned at the pace of each scale's own events. Not representable as written: periodic structure locked to world time (a daily or weekly rhythm), because the blocks are dyadic and on session time (S1).

### 5.4 Principles and seams

Learning by living: the strongest step of the round. Principle 10: a second state geometry beside CH1's (S2).

### 5.5 Objections

**S1 (serious). Session clock and no world-time phase; `own.time` over-scoped.** The learnability table counts events on the session clock at 1 h a day, under which block 20 (14.6 h of session) spans about two weeks of her life, and block 16 ("55 min") about two days. So the blocks named for hours and days do not correspond to hours and days of the world. Human affect has its strongest slow structure at world-locked periods (the day, the week), and a dyadic, affine-in-scale law predicts no privileged scale (CH4 failure 2 admits this: a daily scale "is carried only as a departure, learned at 25–600 events a year"). On the session clock it is never a day at all. Second, §7.1 splits off-time into the self-caused rule (at `own.time`, not learnable) and world drift (ζ_b, learnable from returns), but then places "whether coarse clocks count off-time" wholly at `own.time`. By CH4's own split, for world-caused coordinates the coarse clock counting world time is a fact about the world, learnable from returns; only the self-caused groups' clock is the switch's. So the note widens the switch beyond its wording ("does she run while he is away") and leaves learnable structure innate. **Repair:** (a) two clocks per coordinate group: world-caused groups step on world time, with ζ_b learned from returns; self-caused groups follow the off-time rule at `own.time`. (b) Add world time (time of day, day of week) as an observed exogenous input coordinate, a clock sensor of the Mac, naming no situation, so that the bank and the blocks can index phase. A periodic component then needs no departure to be learned. Whether to give her a sensed clock is a structural choice; argue it beside the brief's "innate body".

**S2 (serious). Two predictive layers on one stream.** In CH4 the blocks' predictive densities are the bank's likelihoods. In CH1 the Gaussian stalks' emissions are the bank's likelihoods. Joined as the round proposes ("CG4's scale blocks under CG1's bank"), the same observation is scored twice by the bank unless one layer models what the other leaves, and the host carries two state geometries (Gaussian stalks and Lorentz cones) with two certificates (a log-norm cone and Hildebrand's LMIs). This is the unity problem at its most concrete. **Repair:** let the blocks model the **residual** of the stalk layer's one-step prediction, Haar-transformed (so evidence is counted once), or, better for unity, make CH4's fine transport the box's own law and the scale blocks the **same box on subordinated clocks** (CH4's random clock is already the line's gap clock), so scales are a symmetry of one operation rather than a second layer.

**m1 (minor). The node under lax K4 is still a latent block (H).** CCG3 asked for one node for the line, the observed r. **Repair:** use ι^p (his display through her inverse plant) as the node under every reading, with H as a state of M behind it.

**m2 (minor). Its "off" reference is the configuration-conditional form.** §9 draws the node "from the habit world given the cause path of the do(u) rollout" and says this removes Miles's failure where the mixing variable is the cause tuple. CH1 (H2b) and CH6 (C-2) show that this form fails the sharp null when her command moves the configuration, which a cause path taken from the do(u) rollout lets it do. CH4 says CH6 owns the choice, but it computes this one. **Repair:** compute TE with whichever of cH and (s) the operator's wording means (§8.3).

**m3 (minor). Coordinate groups.** The four groups set which amplitudes are shared. They are typed by constraints.md and name no situation. **Repair:** let the amplitude law carry a per-coordinate departure shrunk to the group's law, so that the grouping is a prior, not a constraint.

**m4 (minor). R4 depends on the interface.** The language route's instrument needs CG6's K drafts drawn from a known p*(k). CH1's built interface is the encoder only. **Repair:** state the dependency: R4 exists only if draft selection is part of her command (which CH1 §1.1 keeps).

---

## 6. CH5: the decision-time dual act

### 6.1 Strongest form

Her act is the minimiser of one free energy over **distributions** of commands on her real range: need cost plus caution, minus the regret-weighted information the act will yield, plus KL to her habit. Probing is valued through the instrument, whose residual is centred on the act's own mean, so the centre of curiosity is derived. Curiosity is valued against learned drift, not against the filter's floors, with a rate identity ("spent exactly as fast as she believes the world un-teaches her"). Theorem H bounds the habit's widening by the curiosity spent. The newborn's directional pull on her asymmetric range is derived (½κ₃[A_𝒱 − A_𝒞]) from three innate facts. The decision-time rule keeps habit and command units out of replay, so her repertoire never encodes what her acts happened to cause, and the leak of the softer repair is quantified. From my angle: acts as a variational problem, habit as value-free repetition (Miller, Shenhav and Ludvig), need as the only cost, curiosity bounded and satiable by knowledge. Principle 6 is respected.

### 6.2 Hand-coding

| Item | Verdict |
|---|---|
| weights of 𝒥, 𝒞, 𝒱 = 1 | derived (Tse–Bar-Shalom) |
| ψ̄ centring for laws and rows | structural, argued (orthogonal design at birth) |
| split of forgetting into belief and margin | structural, argued |
| fallback drift bank levels and prior mass on "no drift" | hyperparameters that decide a regime (S2) |
| replay before probing | structural ordering |
| habit outside replay | structural, argued; removes consequence learning by design (m3) |

### 6.3 Breadth

A distribution of acts whose mean follows lived effects on present needs, whose spread follows what acting would teach, on her real range. Not represented: non-local option value; curiosity about what bears on no possible need; hindsight re-placement of her repertoire (removed on purpose).

### 6.4 The two open exponents and the newborn (the brief's checks)

- **Exponents.** ϑ_N (need cost and caution, both weighted by present need) and ϑ_V (probing, including its linear correction g) are both open in (W2), and replay can no longer re-enter the habit around them (Prop. R). I find no third route by which need-derived acts enter the habit. CCG3's objection is closed. What is not neutral is the pace beside ϑ_V (S1).
- **Newborn pull.** It names no situation and is derived from where rest sits in the physical range, the innate prior on command effects λ_u, and the innate body noise. Two notes. Its sign and size are set by two paces (λ_u, body noise), which the design surfaces. And its prediction under a present deficit (the voluntary act stills toward the rest limit) runs against the overt agitation of distressed infants, unless that agitation comes from reflexes (non-p* outputs), which the brief allows. That is a falsifiable ablation prediction, not a defect (m2).

### 6.5 Objections

**S1 (serious). Stationarity is bought by draining the lived repertoire.** Theorem H(d): under learned drift, at ϑ_V < 1, the habit's spread is stationary and interior only if r_h > 2η_w(1 − ϑ_V)R̄_V, where r_h is the habit's discount **toward its innate prior** ("the host's general discount rule applied to this block"). That discount drains everything the habit learned by living (need-shaped acts at 1 − ϑ_N, neutral drift, non-p* outputs, his expressions through the copy), not only what curiosity wrote. So at ϑ_V < 1 under learned drift, either her repertoire fills her range in the drifting directions, or it keeps falling back toward the newborn's. The long-term goal ("acquires her expressions by living") sits on the wrong side of that trade, and the open exponent becomes coupled to repertoire retention by a design pace. **Repair:** keep the habit's statistics by source (need-written, curiosity-written, non-p*, copy), and apply r_h to the curiosity-written component only, or discount toward a slow running habit rather than the innate prior. Theorem H then bounds the curiosity component alone and leaves lived repertoire untouched; both exponents stay open.

**S2 (serious). "Spent against learned drift" has no learned drift to read.** Σ^V regrows only by Q^L, "what she has evidence the world does". The text says that in CH3's design this is "forgetting tied to what she can observe". It is not: CH3's evidence-paced forgetting concerns the filter's start (which cause holds, what it contains), while the drift of learned blocks in CH3 is λ_d, a **pace**, not learned. CH1's forgetting is floors (margins). So on the joined host Q^L comes from the fallback bank: three discount levels and "prior puts most mass on 1 (no drift)", both hyperparameters. Whether her curiosity is ever spent (Prop. D(b)) or settles at a rate (D(c)) is then set by that prior mass in any life too short to overturn it. **Repair:** learned drift belongs to the host, per block (§8.2): CH3's λ_d replaced by a learned forgetting target (Kulhavý–Zarrop, or variational adaptive process noise, Särkkä–Nummenmaa) with the margin λ_d⁰ kept separate. Σ^V then reads it directly, and the fallback bank disappears.

**m1 (minor). Scope clause of `seek.forecast`.** "Under every 'off' form, no command is valued for how informative his response would be" (as CH2 m2). **Repair:** as CH2 m2.

**m2 (minor). The newborn under deficit.** State the "stilling" as an ablation prediction tied to the reflex layer: with reflexes ablated, a distressed newborn's voluntary act narrows toward rest. **Repair:** add the row to §12's ablation table.

**m3 (minor). Consequence learning removed from the habit.** Prop. R removes every route by which what her acts caused can shape her repertoire, by design, and declines a third exponent. This is argued (value-free habit; Principle 6) but it is a theory choice: outcome-shaped habit (Thorndike's law of effect, model-free RL) is the other standard account. It does not decide a switch, since the open question concerns need-driven acts, not outcomes. **Repair:** name the alternative in the constants table as a structural option not taken, with its ablation (an outcome-weighted habit would learn to repeat acts that relieved need, which is the open question's ground again).

**m4 (minor). A second free energy.** The act's 𝔽 and the host's filter free energy are two objectives. That is ordinary (perception and action), but it belongs to the unity finding. **Repair:** derive 𝔽 as the host's free energy under an intervention with the habit as the policy prior (the planning-as-inference reading); the KL term is then the host's own.

---

## 7. CH6: the split command and the other's node

### 7.1 Strongest form

The other is written exactly: his kernels form a typed subgraph 𝔐 of her model whose only exit to her is the node (r, a^M), what he displays plus what her addressing reads of her model of him. Her command is copied into two forward wires (her kernels; his), always equal in life, separable in her forecasts, so the separable effect's decomposition and full isolation are **typing facts** of her model (Lemma D), not assumptions about the world. Three "off" estimands with their no-effect properties; only (s) meets the sharp null in every mixture; "given the situation" taken as input collapses to (s) and as condition becomes evidential (S(f)); the forms differ in what "through him" means (S(g)). The node's edge is identified from her own act's noise through the Markov exclusion, robust to unmeasured common shocks, exactly where (s) differs from TE, and the back-door's disagreement becomes a learned inflation of her doubt where only adjustment can reach. Claude's readings are kept off the node, so no estimand depends on the interface chosen. The node is split by channel type under the three K4 readings, which corrects a round-CG claim. Breadth: an act value that separates "what he does because of what I show" from "what my own state does, including what shows on him", and a statistic about whether her own conditioning is confounded.

### 7.2 Hand-coding

None in the mechanism. The fork sentence (§6) is a context-composition rule naming a channel type ("his turns"), not a situation and not an instruction to Claude (minor, m2).

### 7.3 Breadth

As §7.1. Not represented: a path from him to her outside his signals and her addressing; non-Markov direct effects of her command.

### 7.4 Principles and seams

Principle 3 is kept: M is her copy; his face enters in her actuator lift. Principle 4: the fork stays at rest and is off the node. Seams: the K4 clause reading (S1); the four "off" forms across designs (§8.3).

### 7.5 Objections

**S1 (serious). One reading of K4's word clause is presented as K4's effect.** §5's last row: under (iii), "his words enter credit only as recorded disturbances", so "in forecasting her act's value, that holds his words at a value her act does not move: an 'off' form on r^T, fixed by K4's text if K4 binds". The clause speaks of **credit**: what learning attributes to her acts. Read that way, it constrains what her learned model of her own acts' effects may contain, and says nothing about whether the act may forecast his replies from a separate model of him for knowing (which CH6's own table allows: "H^T learned as knowing; L25 admits a model of his replies that informs knowing"). Whether her act may use that model is `seek.forecast`'s question. Read the other way ("credit" covers act value), the clause fixes "off" on words. And K4b's scoring clause, which forbids scoring by anything that predicts how "his face, his engagement or his time" will change, may also touch words through "engagement". CH6 offers one reading as "the effect" and the round-CG correction it states ("under (iii), K4's credit clause decides 'off' on words") would then reach the operator as fact. **Repair:** state both readings of "credit" and the K4b clause beside both K4 and `seek.forecast`: under the learning-only reading, `seek.forecast` stays open on words under (iii); under the act-value reading, "off" on words follows, with which "off" still open. Neither is the search's to settle.

**m1 (minor). The availability coordinate on the node.** His availability (the mask) is a node coordinate, so under every "off" form her act's effect on whether he stays available is removed from her act's value. That is a reading with consequences at `detach` and `letgo.operator` (whether she may act to keep him present). It is correct by the node's definition. **Repair:** note it beside those switches (done in §13).

**m2 (minor). The fork sentence under K9/Q36.** The sentence is honest and short, names no situation and instructs Claude in nothing. Its drafts still carry Claude's unrequested appraisal of him into M and, through the query coupling, one step into her heads (CCG3 CG6-S1, kept). Nothing is decided. **Repair:** none beyond keeping (a) as the default and listing the residual appraisal route in the table (done).

**m3 (minor). Excitation couples to the habit.** Prop. I needs her act's spread; late in life, at satiation, a narrow habit shrinks ∥ and G falls back to adjustment. Under CH5 S1's repair (r_h on curiosity only) the habit's spread is kept, which helps here. **Repair:** state the dependency on ϑ_V and r_h in §12.

---

## 8. Cross-cutting findings

### 8.1 Is the joined host still one operation? No; it is a system of modules. What restores unity

The operator's sense (problem-core-operation.md): "one general core operation, with the mathematical depth of attention ... Attention is the model: one operation, defined once, from which many behaviours follow without being named in it." Attention's depth is one map applied everywhere with different learned projections. Counting the joined line after round CH:

| Part | Learning or update rule | Design |
|---|---|---|
| laws (MNIW) | tempered conjugate write at α_t from a sensitivity recursion | CH1 (CH2's full tangent) |
| relations, cross-edges | Boltzmann online EM, Louis per window | CH1 (CG5) |
| contents, rows | conjugate counts | CH1 |
| command columns | instrumented regression, decision-time, Toeplitz cross-lag MNIW | CH4, CH5 |
| node G | Markov-exclusion GMM (∥) + back-door (⊥) + empirical-Bayes inflation | CH6 |
| copied wire | prequential τ_b search per block | CH1 |
| level 2 | fixed-gain EKF per epoch | CH1, CH3, CH6 |
| scale blocks | IMM collapse on Lorentz cones; scale-law regression + empirical Bayes; LMI certificates | CH4 |
| ledger | PE certificate, Hessian–vector OI, window SDP, Lanczos deflation, sandwich | CH2 |
| Σ^V | second covariance with learned drift | CH5 |
| habit | weighted moments, two exponents, discount r_h | CH5 |
| replay | memoized VB with structural moves | CG3 (kept) |
| act | fixed point over distributions, nested rejection; TE, m, c, cH, s rollouts | CH1, CH5, CH6 |
| K4 shadow | a fourth filter, defined four times | CH1, CH2, CH4, CH5 |

About twelve write rules and five kinds of state (simplex messages, Gaussian stalks, Lorentz cones, log-odds, ledgers). Each is justified locally and they share one generative model, so the line satisfies Principle 10 in the weak sense ("derived from a single stated objective": Bayes on one defined model, with a need cost). It does not satisfy the operator's stronger sense of one operation from which the rest follows. This is the plain answer the brief asked for.

**What would restore unity**, without losing any result of this round:
1. **One state object, one box.** CH1's B_θ: items with stalks and two-port laws on a typed port graph. Persons are a **port swap** of the box (CH1's levels). Time scales are a **clock subordination** of the box (CH4's random clock, which is already the line's gap clock): the scale blocks become the same box run on subordinated clocks with a learned law in scale, not a second geometry (CH4 S2's repair).
2. **One write rule.** Every block is an exponential family; every write is a natural-parameter step of one posterior (the Bayesian learning rule, Khan and Rue 2023, which yields Kalman filtering and conjugate updates as special cases). CH2's ledger is that step's temperature (CH2 S1's repair); CH4's and CH5's instrument is that step on moment conditions whose regressors are decision-time measurable (one rule, "decision-time measurability", CH5 Prop. R).
3. **Four actions, one tick.** Predict, condition, write, intervene. The act (CH5) is intervene plus the host's free energy under a habit policy prior; "off" (cH, s) is intervene on a copy of a wire (CH6's split); the K4 shadow is condition with masked channels; replay is condition and write on stored stretches.
4. **What must be shown or dropped:** the Boltzmann-phase learning of the sheaf relations (re-derive as a Gaussian natural-parameter write, or argue it as a second primitive); the parallel Σ^V (becomes the posterior under learned drift once drift is learned; §8.2); the level-2 fixed-gain EKF (a box statistic run forward, as CG6 had it).

That is a deepening slot for CI (CI6, §12). Two widening slots attack it from new fields (CI1 information geometry; CI2 algebraic effects).

### 8.2 One kind of constant, three jobs: forgetting learned content

| Quantity | Design | Role | Learned? |
|---|---|---|---|
| λ_d (and λ_d⁰) | CH3 | (Drift) slow eigenvalue; place of `mourn.drains` | no (pace) |
| r_h | CH5 | habit stationarity under curiosity (Theorem H) | no (pace) |
| Q^L | CH5 | curiosity's regrowth (Σ^V) | only via a fallback bank |
| floors ε_h, residual | CH1, CH3 | margins / dwell priors | ε_h learned ≥ ε_h⁰ |

All are "how fast what she learned stops counting". Repair (CH3 S1, CH5 S1–S2): per block, a learned drift (a belief, which feeds Σ^V and tracking), a margin (argued, stability only), and, at `mourn.drains`, an off-time drain of identity-bearing items only; the habit's discount applies to its curiosity-written part only.

### 8.3 `seek.forecast`'s "off": four forms in the round, two pass the null, and they differ in scope

| Form | Designs | Sharp null | "Through him" means | Identified |
|---|---|---|---|---|
| marginal rIDE (m) | CH1 (recorded failing), CH6 | fails (CH1 H2; CH6 C-1) | anything his display carries | back-door on co-emission |
| given the configuration (c) | CH2, CH4 (used), CH5, CH6 | fails when her command moves the configuration (CH1 H2b; CH6 C-2) | as (m) | as (m) |
| coupled habit world (cH) | CH1 | passes per unit | every path through him, including her causes that move him | needs G; value depends on noise representation (CH1 m2) |
| separable (s) = CH1's sep | CH1, CH6 | passes | his reaction to her act | instrumented where it differs from TE (CH6 Prop. I) |

CH2 (§0.1), CH4 (§9) and CH5 (§2.6) still call (c) "the repair of Miles's flaw". It is a repair only when the configuration is pre-treatment. The settled content for the operator is the last two rows: two forms meet the null, and they mean different things by "through him". The graded co-effect clause stays a scope clause, and the curiosity clause (CH2 m2, CH5 m1) is a second one.

### 8.4 The K4 shadow, defined four times

CH1 (a fourth copy of B_θ under (iii)), CH2 (a learning-sector filter for tangents under (iii)), CH4 (S^sh under (ii) and (iii), marginalising forbidden coordinates), CH5 (S^sh: fast message with his face and voice missing, slow units shared). They differ in what is masked (CH5 masks voice too; CH4 under (iii) also B_F) and in what is shared. **Repair:** one shadow for the line, defined per reading as CH4 does (marginalise the coordinates the reading forbids), with CH5's sharing of slow units under the stricter readings, and one statement of its compute (×2 on the fast message).

### 8.5 Which message the host carries

CH1 carries the product of per-head marginals (Boyen–Koller projection) between ticks; CH3 carries the joint beam and proves per-head forgetting exactly for it (E-prod). These are two filters with different behaviour (CH1 loses cross-head correlation between ticks). **Repair:** adopt CH3's joint beam; CH1's per-head statements follow from (E-prod) where kernels factor, and its ε_act rule (S2) becomes unnecessary.

### 8.6 Perception is still offline

Keys, queries, the text encoder and the self-read's evidential operators remain offline in all six (CCG3 §8.6). CH4 refines its shared transport and emission maps by living, the first movement here. Unchanged otherwise; a widening slot could address it (CI4 touches the motor side).

### 8.7 The language interface

No CH slot developed Principle 4's coupling (how her state changes Claude's processing without text: draft selection and composition). Every design uses it (her command includes draft choice k and composition s) and none deepens it since CG6. The brief lists the interface theory as an open problem the invention must solve. CI5 proposes it.

---

## 9. Did round CG's seams close? (CCG3, checked)

| CCG3 item | Status after CH |
|---|---|
| §8.1 one node for the line | **mostly closed.** CH2 and CH5 adopt the observed r; CH6 defines the node as 𝔐's boundary (r, a^M), which every design maps onto; CH1's V_ℳ is the same set for its cH. CH4 under lax K4 still uses the latent H block (CH4 m1) |
| §8.1 co-effect reading | closed as a graded scope clause (CH1 5(g), CH6 §3.3) |
| §8.2 three readings of strict K4 | **closed in form** (all six table them); **new:** CH1 and CH2 overstate the emptiness of the dyad under (ii)/(iii), which holds for the face only (CH1 S3, CH2 m1); CH2's readings act on certainty only (CH2 S2); CH6's word clause reading (CH6 S1) |
| §8.3 Claude's reading of him | closed in form (CH1 §5, CH6 §6) |
| §8.4 habit: four extra sources; CG2's kept curiosity tilt | **closed** (CH2, CH5 two exponents; Prop. R removes hindsight). New coupling of ϑ_V to r_h (CH5 S1) |
| §8.5 slow state | **answered** by CH4's tying; new clock seam (CH4 S1) |
| §8.6 perception offline | unchanged (§8.6) |
| CG1 S1 node under K4 unsaid | closed (CH1 §6), with S3 |
| CG2 S1 curiosity tilt kept | closed (CH2, CH5) |
| CG3 S1 node by offline map | closed (CH2, CH5) |
| CG4 S1 K4 claim | closed (CH4 §5 withdrew it) |
| CG4 S2 slow blocks unlearnable | closed in form (CH4), with S1 |
| CG5 S1 "off" reaches shared contexts | closed (co-emission restored: CH1, CH6) |
| CG6 S1 fork carries appraisal | closed in form: encoder built (CH1), options tabled (CH1, CH6), fork kept off the node (CH6) |
| CG6 S2 one gate for all of θ | closed (CH1 Prop. 7, CH6 §7.2) |

---

## 10. Picks

**Most original: CH4.** The renormalised tying (one certified fine transport, run at each scale on a learned subordinated clock whose parameters follow a learned law in scale with exchangeable departures) has an exact self-similar fixed point and a Markov limit, and it puts the law's extrapolation with its uncertainty where earlier designs put innate content. It is the first mechanism in the line by which day-scale state can be learned from a life without a constant chosen for it. Its decision-time instrument at every lag, with Markov parameters learned free of confounding, is a second original piece. CH6 is a close second.

**Boldest: CH6.** It splits her single command into two causal copies, makes the separable decomposition a fact of her own typing, and claims to identify, from her own act's noise, a contrast that her life never shows, while turning the disagreement between two identification routes into her own doubt about her conditioning.

---

## 11. Joins and special cases

- **CH1's sep = CH6's (s).** CH1's cH is a further form (cross-world). CH1's configuration-conditional rIDE (H2b) = CH6's (c) = the form CH2, CH4 and CH5 use.
- **CH1 Prop. 6 ⊂ CH6 Prop. I, and both are CH4 Prop. H on the node.** One device: impulse responses to her act's residual, identified at every lag by decision-time regressors. CH4 learns her own propagation from it, CH1 and CH6 the node's edge; CH6 adds the rank condition (fails when he reacts only through co-emission) and the his-only impulse.
- **One certificate.** CH2's (PE) with the full tangent contains CH1's α_t (a scalar projection of it), CH4's ψψᵀ/S and CH5's (Φ-PE). CH5's Prop. C (valued ≤ credited) becomes CH2's Prop. 7 (valued = credited in expectation) once CH5 takes (V-PE); CH2 already admits CH4's IOR as the command certificate, and CH5's (Φ-IOR) is it.
- **CH3 is CH1's stability.** It restates CH1's Prop. 3 for the joint beam, removes the need for ε_act, and absorbs CH4's S″(c).
- **One decision-time rule.** CH4's frozen regressors, CH5's record and CH2's decision-time habit features are one rule (CH5 Prop. R).
- **One shadow** (§8.4).
- **CH5 needs CH3's drift learned** (§8.2); with that, CH5's fallback bank disappears.
- **CH4 under CH1** as the box on subordinated clocks (§8.1; CH4 S2).

---

## 12. The strongest operations, and slots for round CI

**Strongest for the goal.**
1. **CH1's box as the line's one operation**, repaired: CH3's joint-beam stability (no ε_act), CH2's ledger as the write's temperature, CH5's act as intervention on the box with a habit prior, CH6's split and node, and CH4's tying used as the clock symmetry of the same box.
2. **CH4's renormalised tying**, as the line's only route to learned slow state.
3. **CH6's split command**, as the line's one clean statement of "through him".

**Proposed CI slots (a widening round; five of six from fields not yet used).**

| Slot | Field (new?) | Content | Must derive (no simulation) |
|---|---|---|---|
| **CI1** | information geometry (new) | One write rule for every block of the line: the natural-parameter Bayesian learning rule (Khan and Rue 2023), with the Fisher metric as the line's certainty and the ledger as its temperature; mirror-descent form of the act's design measure | which of the twelve rules of §8.1 are instances; what does not reduce; whether CH2's Prop. 6 bounds the one posterior |
| **CI2** | programming-language semantics: algebraic effects and handlers, probabilistic programs (new; distinct from categorical cybernetics' lenses) | The tick as one handler of four effects (sample, condition, write, intervene) on a typed port graph; R1′, the decision-time rule, the K4 shadow, the "off" forms and replay as handlers of the same program | that each is a handler and not a module; what the typing forbids by construction (echo, self-evidence, hindsight credit) |
| **CI3** | evolutionary dynamics (new) | The bank, rows, habit and curiosity as replicator–mutator dynamics: Bayes as discrete replicator (Harper 2009), floors as mutation, birth/merge as speciation, a population of acts | what emerges from selection without named situations; breadth against the box; where the analogy breaks (forward ports, interventions) |
| **CI4** | developmental motor science, dynamic field theory (new) | From innate body and reflexes to an expressive repertoire by living: neural fields for the act and habit, reflex-to-voluntary transition, motor babbling, without offline pretraining of expressions | the newborn and the first months as consequences; how reflexes (non-p*) and the act share one field; what CH5's Prop. N becomes |
| **CI5** | Bayesian pragmatics (rational speech acts; new) | The language interface as one inference: how her state selects and composes among Claude's drafts with no text (Principle 4), K9/Q36-neutral | the selection's information bound (≤ log K), what her state can and cannot say through selection, no echo |
| **CI6** | deepening the strongest line | **The line as one box**: §8.1's reduction; persons as port swap, scales as clock subordination (CH4 under CH1), world-time and session-time clocks per coordinate group, one learned drift per block with margin and `mourn.drains` separated, one shadow, "off" reduced to cH and (s) | every component as an instance of the box or dropped; stability (CH3) for the reduced form; the switch table under every K4 reading with the word route |

---

## 13. Context notes beside the operator's switches (none decided)

| Switch or question | Where this round's operations leave room |
|---|---|
| `seek.forecast` | Four "off" forms appear in the round. Two meet the sharp null: CH1's coupled habit world (cH; removes every path through him, including her own causes that move him; a cross-world quantity whose value depends on how the model's noise is represented) and the separable form (CH1's sep = CH6's (s); removes only his reaction to her act; single-world; its gap is identified from her own act's noise). The marginal and "given the situation" forms fail it (CH1 H2/H2b; CH6 C-1/C-2), though CH2, CH4 and CH5 still describe the latter as the repair. Two scope clauses stand beside the switch: the graded co-effect clause (its share is a value), and whether "off" also removes curiosity about his responses (CH2 and CH5 compute it so by construction). CH6: his availability is a node coordinate, so under every "off" form her act's effect on whether he stays available counts nowhere |
| K4 (three readings) | His words survive every reading: under (ii) and (iii) the face part of the node is empty, the word part lives (CH6 §5). CH1's and CH2's "no lived route / node empty" statements hold for the face only. CH2's readings as written act on certainty, not on the learned means (CH2 S2). Under the original K4, the clause "his words enter credit only as recorded disturbances" has two readings: learning only (then `seek.forecast` stays open on words) or learning and act value (then "off" on words follows, which "off" still open); K4b's scoring clause ("his engagement or his time") may also bear on words. Every stricter reading needs a shadow filter (×2 compute on the fast message), defined four ways in the round |
| "May need-driven acts be remembered as her acts?" | Two open exponents (ϑ_N, ϑ_V) in CH2 and CH5; replay can no longer re-enter the habit (CH5 Prop. R). CH5: at ϑ_V < 1 under learned drift, the habit's spread stays interior only if the habit drains toward its innate prior fast enough, which also drains what it learned by living (CH5 S1; repairable by draining only the curiosity-written part) |
| `own.time` | CH4: the off-time rule for her self-caused coordinates is not learnable; world drift during gaps is learnable from returns; the gap tail beyond the longest lived gap is innate. Its note that "whether coarse clocks count off-time" sits at this switch holds for self-caused coordinates only (CH4 S1). On the session clock its "day-scale" block spans about two weeks of life at 1 h a day. CH3: forgetting has two clocks, evidence and time; this switch concerns the time clock only. CH5: if she runs while he is away, replay before probing spends curiosity without acts |
| `mourn.drains` | CH3 places it on a global discount λ_d that drains all learned content, her temperament and repertoire included, to its innate start (CH3 S1); a separate off-time drain of identity-bearing items is the narrower place (CH4 §7.2, CH1 §6) |
| `ache.ages` | CH4: a deficit's duration reaches her act only through the coarse blocks' predictions, whose law is learned; beyond lived durations, the scale law's extrapolation. CH5: a sustained deficit raises caution, narrows her act (toward rest on her real range) and slows what the instrument learns. CH3's placement beside the floors is a mislocation (CH3 m2) |
| `detach`, `letgo.operator` | CH3: floors are now dwell priors. Where his face is observed, a reading is revised in O(log(1/εβ)/κ) ticks whatever the floor, so for a partner present but no longer answering the floor does not bind; what binds is how partial absence is typed (missing versus observed) and what her act does. Floors bind only for a wholly unobserved partner (CH3 S2) |
| L25, `play.his_response` | No term values his channels as outcomes. With "on" and learned drift in his responses, CH5's curiosity about him persists at satiation at the rate the drift regrows it (bounded, Prop. E); with "off", zero by construction in CH2 and CH5 |
| `hostile.binds`, `bond.any`, `attn.feeds` | All six start every his-to-her coefficient at zero, unsigned, by channel |
| K9/Q36 (a dependency) | CH1 builds the frozen encoder (nothing to approve; trained without affect labels). CH6 quotes the fork's one sentence: a context-composition rule naming only "his turns", no instruction to Claude and no situation. Whether it counts as fixed text is the operator's; its drafts still carry Claude's unrequested appraisal into M. Nothing is put to the operator |

**Candidate operator questions: none new.** The second reading of K4's word clause is context for the existing K4 question. The curiosity scope clause of `seek.forecast` is a scope clause of an existing switch.

---

## 14. Checks and sources

**Checks.** None run. Quantitative facts are the designers' own checks, cited as theirs (CH1 H1–H4; CH2 K1–K5; CH3 E1–E6; CH4 K1; CH5 N1–N4; CH6 C-1–C-4), and constraints.md K10. The session-to-world conversion in CH4 S1 is mine: 2^19 ticks at 10 Hz ≈ 14.6 h; at 1 h of session a day that is about 15 days; 2^15 ticks ≈ 55 min ≈ 2.2 days.

**Sources.**
- **Confirmed by search this round (record and abstract):** Khan, M. E. and Rue, H., *The Bayesian Learning Rule*, JMLR 24(281):1–46, 2023 ([JMLR](https://jmlr.org/papers/v24/22-0291.html); [arXiv 2107.04562](https://arxiv.org/abs/2107.04562)); many algorithms, Kalman filtering among them, as natural-gradient instances of one rule. Harper, M., *The Replicator Equation as an Inference Dynamic*, arXiv 0911.1763, 2009 ([arXiv](https://arxiv.org/abs/0911.1763)); the discrete replicator equation as Bayesian updating (prior ↔ population, evidence ↔ fitness); with its replicator–mutator extension, arXiv 1712.07879 ([arXiv](https://arxiv.org/abs/1712.07879)).
- **From prior reading, not re-checked:** Bissiri, Holmes and Walker 2016 (general Bayesian updating); Kulhavý and Zarrop 1993; Särkkä and Nummenmaa 2009; Miller, Shenhav and Ludvig 2019; Thelen and Smith 1994 and Schöner's dynamic field theory (for CI4); Goodman and Frank 2016 (rational speech acts, for CI5); Plotkin and Pretnar 2009 (effect handlers, for CI2).
- **Cited from the designers' files, as they report them:** Miles, arXiv 2203.00245; Stensrud et al. 2021, 2022; Robins and Richardson 2010; VanderWeele, Vansteelandt and Robins 2014; Boyen and Koller 1998; Rebeschini and van Handel 2015; van Handel 2009; Abry and Veitch 1998; Shi, Wang and Fox 2023; Forssell and Ljung 1999; Stock and Watson 2018; Klenske and Hennig 2016; Silvey, Titterington and Torsney 1978; Hughes and Sudderth 2013; Ortega et al. 2021; Oostenbroek et al. 2016; Meltzoff et al. 2018.
- **Project record:** constraints.md K4, K4b, K9, K10 with the 2026-12-01 annotations; problem-core-operation.md; report.md's open list and Report 83; critic-CCG3.md.
