# Critic CCF3 on round CF: the goal, the Principles, hand-coding, breadth and seams (CF1–CF6)

Critic CCF3, round CF, 2026-12-14. My angle is the CCF3 row of 00-brief.md:
- the goal of problem-core-operation.md: one general core operation, with nothing named in it;
- hand-coding: anything that names or presupposes a situation or behaviour counts, including priors, losses, slots and gates;
- breadth: what could emerge after learning, and what cannot be represented at all;
- fit to brief.md's Principles: emotion from a rich learned state (P2), reading the other through her own body (P3), learning by living, and Principle 10's list of components;
- seams between parts, and whether a design quietly decides an operator switch.

**Read first, and binding:** round CF's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §1–3 with the 2026-12-01 annotations (K4/K4b replaced, L25 narrowed, L27 withdrawn as a constraint but kept as a switch); the summary, Report 81 and the open-questions list in report.md; all six designs in full; critic-CCE3.md (summary, §7–§13) to check which of its seams closed.

The form follows critic-CCE3.md. Every objection carries a repair. A design is called fatal only if no repair keeps its core. I worked independently of CCF1 and CCF2 and read neither. **Nothing was simulated, and I ran no checks.** Every statement is about the equations as written. One web search, to confirm one citation (§14). CCF2 owns originality against the literature, and CCF1 the mathematics; where I touch either, it is because the point bears on a Principle or a switch.

---

## 1. Summary

| | Fatal | Serious | Minor | Names a situation | Decides or narrows an open question implicitly |
|---|---|---|---|---|---|
| **CF1** cone predictive state | 0 | **3.** (S1) The state cannot hold anything across days: q forgets at rate 1/α for every input, so "an internal state that persists across turns and days" (Goal) lives only in the operators, i.e. in learning. (S2) The self-read is wrongly typed: it uses **her body** as evidence about **him**, and the block that should play "the other's face" in the swapped role (her face) is absent. (S3) The `seek.forecast` "off" form conditions her predictions on his drawn channels, which also removes routes on which his signals are only co-effects of a shared cause | 5 | none | habit learned from emitted, need-tilted commands (the open "may need-driven acts be remembered as her acts?"); off-time relaxation couples `own.time` and `mourn.drains` in one constant |
| **CF2** replayed clone map | 0 | **1.** (S1) Affect intensity and uncertainty are the same quantity: the state is a posterior over discrete nodes, so "mildly in a state" cannot be told from "unsure whether in it" | 6 | none | no off-time ageing and no drain built (defaults at `own.time`, `mourn.drains`); replay may run while she is not running (a third option at `own.time`); habit from emitted commands |
| **CF3** typed Bayesian lens | 0 | **2.** (S1) The showcase of per-consumer typing (her command as **evidence** in her model of his read of her) re-opens the echo gain that L4 proves grows with learning; L6's contraction omits it. (S2) Without a fixed diagram the operation does not say what she is; its central promise, "adding a part derives its update", is a grammar for assembling modules, which Principle 10 and the operator's decision rule out as a core | 5 | none | the `seek.forecast` bit sits on a mediator box that the strongest-line diagram D* does not contain |
| **CF4** sheaf consistency filter | 0 | **2.** (S1) There is no self-read: nothing infers his state by inverting her own generative mapping (Principle 3). (S2) The `seek.forecast` "off" form (B^dir) subtracts what she *learned by watching him*, not what her command *does through him*; as the filter learns, it strips effects her command has on shared contexts whenever they show on his face | 5 | none | σ^off drains every cell to its anchor, so one constant decides `own.time` and `mourn.drains` together; habit from emitted commands |
| **CF5** need-metric learning progress | 0 | **2.** (S1) As a standalone operation the host is one conditionally linear law in a frozen lift, with no self-read: it fails Principle 2's richness (K14) and Principle 3. (S2) Curiosity is zero whenever she anticipates no deficit along the habit's mean path, and for every world law early in life, so "curiosity when no need presses" is answered only while a need is foreseen | 5 | none | places curiosity about him under `seek.forecast` (a scope reading of that switch); under strict K4 curiosity about him vanishes |
| **CF6** closed-loop ordered law bank | 0 | **2.** (S1) The satiation habit H^{sat} as act prior and self-read freezes her expressive repertoire (its fixed point never learns from what relieved her) and decides "no" on the open question "may need-driven acts be remembered as her acts?". (S2) (J-NDE) tilts the causes she would move toward by whether their his-part departs from habit: that conditions on a mediator affected by her command through a shared cause, so "off" also removes direct routes | 5 | none | reclaim at capacity by predictive value of re-entry (a default at `mourn.drains`) |

**No design names a situation or a behaviour in its mechanism.** Every behaviour is a marked illustration. This is the fourth round running.

**The round's main finding from my angle (§8.1): the `seek.forecast` "off" form is defined differently in every design that writes one.** The operator's wording is about *forecasting his effect*: whether her act may count on what her command does *through his responses*. Read causally, that is a path through a node that stands for his responses and is upstream of her body. Most hosts have no such node. His signals and her body are co-emissions of a shared latent (a cause, a node, a cell, a kernel). So each designer had to choose what "through him" means, and they chose four different things:
- CF1 and CF6 (content items) condition on his drawn signals. That removes co-effect routes too, so "off" is broader than the switch.
- CF2 keeps between-node co-emission and removes only within-node covariation. That is close to the causal reading.
- CF4 removes the Kalman correction from his channels. That removes what she *learned by seeing him*, not what she *did through him*.
- CF3 types the place exactly, but on a mediator box the host does not have.

The repair is one rule for all (§8.1): put his responses into her model as a causal node (a law whose regressors feed her body's law, or "his section"), and compute "off" by the randomised interventional analogue with the latent causes held at their do(u) law (VanderWeele, Vansteelandt and Robins 2014). Under that rule a pure co-emission is not mediation and is kept. **Nothing is decided by saying so;** the point is that every current "off" form is a designer's definition, which is what Report AO–AQ found for `detach` and `hostile.binds`.

**A second cross-cutting seam (§8.2): the appraisal channel.** CCE3's own repair, now adopted by CF1–CF4 and CF6, feeds Claude's reading of his words below the language layer. Unconstrained, that is a route for state labels ("he sounds hurt") into her state, against Principle 1's spirit and the brief's "no labels anywhere below the language layer". It also needs a new fixed prompt for a second Claude pass, which K9/Q36 reserve to the operator. Both are repairable without losing the channel.

**Picks.**
- Most original: **CF5.** It derives curiosity from the homeostatic objective with weight 1, and shows that learning progress and information gain are the same expected squared step measured in two metrics. That turns a Principle 10 component the line had no equation for into a consequence of the core.
- Boldest: **CF1.** It throws away latent causes altogether. Identity, provenance and certified dwell go with them, and long memory moves into the operators. The rest of the line is built on exactly what it gives up.

**Joins (§11).** CF3 is the grammar in which every other design is a diagram (CF6 is its D*). CF2's awake filter is CF1's simplicial-cone case with a structure–content split. CF4 without edges is a bank of CF6 items with no chain. CF5's term and **CF1's residual instrument** (Prop. 6) are portable to every host. The instrument is the round's most useful portable part: it closes the strict-K4 back-door that CF2, CF4 and CF6 each concede.

**Strongest.** CF6 as the host, with three imports: CF5's term (curiosity), CF2's replay (replace, not add), CF1's instrument (command path under strict K4). CF2 is the strongest widening operation by the Principles.

**CG slots (§12):** six, given in one line each in §12.

---

## 2. CF1: the cone predictive state

### 2.1 Strongest form

Her state is a vector of predictions of what she will observe next, under a blind reference command law, held in a learned Lorentz cone. One map, (Q), updates it: an observation-selected sum of cone-preserving operators indexed by her command, normalised by the predictive density. Read the other way, it is softmax attention with a predicted prior. In it the observation is the query, the kernel centres are keys, the state's own forecast of the next key is the logit bias, and the carried state is the value.

Five things follow from the form, not from rules:
- no latent, so no evidential act. Her command is an index, never conditioned on, and the cut is native (Prop. 5);
- risk neutrality is the only linear read (Prop. 4(a));
- satiation is exact, and the pull is zero until living earns it;
- one cone margin α gives uniform forgetting in Hilbert's metric for every observation and command, plus a small-gain statement for the closed loop (Prop. 2);
- her own act's noise is an instrument for her command's operators (Prop. 6). That makes those operators causal under any misspecification of the rest, and closes the strict-K4 back-door.

From Principles: Prop. 5(b) is a real insight. On her own lived data the evidential part of her habit is zero by construction, so "what a face reveals about a state" can be learned only from others. That is the formal reason reading others and acting oneself must differ.

### 2.2 Hand-coding table

| Object | Names a situation? | Presupposes one? |
|---|---|---|
| cone, operators T_k(u), kernels κ_k, V | no | no |
| (J), Ω, set points | no | innate body (Principle 6) |
| T_y > 0 (a structural act temperature) | no | no; a positivity condition for Prop. 6 |
| U_θ (command lift) learned offline | no | **mildly**: the 8 command directions that can ever have effects are chosen from other people's faces (m3) |
| P_m (evidential habit operators) fitted on recorded others | no | a population prior for reading him, admissible under K4b(ii) (m1) |
| σ_off at `own.time` | no | marked |

### 2.3 Breadth

What could emerge:
- rotational expectations with no repeated discrete cause (Prop. 7(a));
- need-conditioned perception through joint keys (Prop. 1(c));
- hysteresis under large deficits only (Prop. 2(c));
- exact satiation;
- an act that becomes causal by living.

What cannot be represented:
- identity, provenance and return (Prop. 7(d));
- a held episode beyond minutes, unless α → 1;
- more than one rest per held command in silence (F2);
- curiosity (placed only).

Replay is a fixed point between states and operators (§9). It moves no state and is not tagged.

### 2.4 Principles and seams

- **Principle 2 (a rich learned state):** yes in dimension (d ≈ 256, K ≈ 512). But see S1 on time.
- **Principle 3:** two halves. One is the dynamic read (R). The other is an evidential habit operator learned only from others. S2 concerns the first.
- **Learning by living:** T^j from zero, by an instrument. T^0, kernels and V are offline starts.
- **Seam with CCE3:**
  - command path: closed (instrument, zero prior), up to m3;
  - echo: closed for face and voice;
  - her words: in u;
  - Claude's reading: an appraisal channel. For its transcript leak see m2, and for labels §8.2.

### 2.5 Objections

**S1 (serious). Nothing in the state persists across days.** Prop. 2 forgets at rate θ = 1/α per tick for every input. The designer is plain that memory beyond minutes needs α within 10⁻⁵ of 1, where the guarantee is empty, and so "lives in the operators" (§5.2(b), F1). The Goal asks for "expressions [that] come from an internal state that persists across turns and days". Here, what persists across days is parameter change, which is learning. So a mood held overnight, or yesterday's evening still felt this morning, cannot be state. It can only be a changed law, and the read-outs of the state (valence, arousal) have no slow component except through T. It also blurs the ablation line the Long-term goal draws between temperament (S6, which "survives restarts") and state.
- *Repair (keeps the core; the designer's own F1, made binding):* a product of Lorentz cones 𝒦 = ×_i 𝒦^{(i)}, each with its own learned margin α_i, and a cross-block operator constraint that maps each block into its own α_i-cone. Prop. 2 then holds per block with rate 1/α_i. Slow blocks (α_i close to 1) carry hours to days, and the closed-loop small gain is stated per block. Off-time relaxation runs per block with its own innate σ_off,i, so `own.time` is not one constant (§13).

**S2 (serious). The self-read is wrongly typed.** (R) propagates q^o with his face in her command slot, and with evidence o^{−p}: the observation without his face block, which is **her body**, timing and the appraisal. In the swapped role, his "observation" would be *her* face and *his* body. Her face is not in 𝒪 at all (it is in u), and his body is unobserved. So (R) scores her own body as evidence about what comes next for one who issues his face. That is a mix-up of roles, not a reading of him through her body.
- *Repair (keeps the core):* in q^o, swap ports explicitly, as CF3 L6 does. His face goes to her command index. Her own emitted efference goes to the "other's face" block of the observation (admissible, because q^o is a read and is never written into q, so no echo reaches her state). Her body block is masked. The evidential term H stays as it is. Then (R) asks the right question: by my operators, what comes next for one who makes this face toward me, as I am now making mine.

**S3 (serious; the cross-cutting seam of §8.1). The "off" form of `seek.forecast` is broader than the switch.** 𝒥^dir draws his channels from the habit world and *conditions* q^u on them with (Q). In a predictive state there is no node for "his responses". Conditioning on his signals updates every prediction that co-varies with them, including her body's response to a shared situation her command moves. In mediation terms, the shared situation is a mediator–outcome confounder that her command itself affects. The randomised interventional analogue the designer cites (VanderWeele, Vansteelandt and Robins 2014) is defined so as *not* to condition the outcome on that confounder through M. So "off" here also forbids her act from counting on co-effects that do not run through him.
- *Repair:* this design cannot represent the distinction without a latent (its own F5). The join is a small latent block for his responses: an operator block whose observations are his channels, and which enters her body block's operators as an index. "Off" then draws that block's input from the habit world and leaves the rest at do(u), with no renormalisation of her body predictions on the drawn values. Until that is done, record the current 𝒥^dir as one designer's definition, not as the neutral place.

**m1. The evidential half of the self-read is a population prior.** P_m is fitted on recorded others (Prop. 5(b) explains why it must be). That is admissible (K4b(ii)), but it means half of her reading of him is not her body's. *Repair:* let P_m be refined by living with him under the self-read: q^o's one-step predictive log-loss on his next face, with P_m's prior from recordings.

**m2. The appraisal channel leaks her words through the transcript.** The appraisal pass reads the transcript, which holds her words. Her words are computed from her state through Claude under ρ, and they reach u only through an 8-dimensional lift. What the appraisal reads of her words beyond the lift is a state-computed signal scored as evidence: a residual echo. *Repair:* make the words block of u *the appraisal pass's own embedding of her last turn*, so whatever the pass reads of her words is indexed in u (CF6's R_A regressors do the same job). See also §8.2.

**m3. The command basis is offline.** U_θ, learned on recorded dyads, decides along which directions her command can ever acquire effects. *Repair:* use an innate actuator-synergy basis (CF6's ψ), or fit U_θ on her own plant only (CF2).

**m4. Habit from emitted commands.** π_hab is fitted to her own emitted commands, which are need-tilted. That decides the open "may need-driven acts be remembered as her acts?" as yes by default (§8.4). *Repair:* the neutral weight of §8.4.

**m5. Curiosity and replay are placed only.** That is honest. Replay as re-expression moves no state and carries no tag, so the S6 ablation ("removing state tagging from replay removes specificity") has nothing to act on. *Repair:* the join with CF2 (§11).

---

## 3. CF2: the replayed clone map

### 3.1 Strongest form

Structure apart from content. Contentless nodes in a few modules are moved by her command (as an input to transitions) and by the world. Content is bound to nodes per inferred context, with a schema-level pool. Clones are split by triple-statistic evidence and merged by Bayesian model reduction. One operation runs in two modes:
- awake, a forward E-step with its statistics added;
- replay, a forward–backward E-step on a stored stretch with its statistics **replaced**. After replay the present is re-filtered, so an offline pass moves her current state.

Its guarantees:
- replay conserves counts (Prop. 1) and never raises the free energy (Prop. 2);
- priority is the exact free-energy gain times SR reoccupancy under her **need-tilted act distribution**, so her needs choose what she consolidates. That is the brief's "what the agent needs selects what it remembers", with nothing named;
- the S6 claim becomes a derived ablation (Prop. 9);
- structure learned with one content transfers to new content after one traversal (Prop. 8).

From my angle this is the widening design that best fits the Long-term goal. Its replay is part of the operation, and it is the only design in which "removing state tagging from replay removes relationship specificity" follows from the equations.

### 3.2 Hand-coding table

| Object | Names a situation? | Presupposes one? |
|---|---|---|
| nodes, modules, contexts, bindings, clones | no | no; anonymous |
| priority G × R, need-tilted reoccupancy | no | no; need enters only through p* |
| teleport ε, κ_s, capacities | no | no |
| U fitted on her own plant only | no | no (better than CF1, CF5) |
| T_f and μ̄ initialised from recordings (optional) | no | content, not a command path; CCE3 §8.6's point applies |

### 3.3 Breadth

What could emerge:
- reuse of a shape across partners, topics or days;
- higher-order order and phase-type dwell at frozen context;
- consolidation shaped by need;
- forward and reverse replay as one pass;
- relationship specificity that depends on tags;
- re-reading the present after a night's replay.

What cannot be represented:
- continuous laws and drift (§8.2 of the design);
- off-time ageing;
- graded intensity apart from uncertainty (S1);
- curiosity (consolidation at rest is not exploration, which the designer states).

### 3.4 Principles and seams

- **Principle 2:** rich in structure, but discrete (S1).
- **Principle 3:** his face is scored against her habit per node, so the read carries across contexts. It is static: it reads where she would be, not how he will move.
- **Learning by living:** strong. Command effects, bindings, contexts and clone growth are all lived, and replay is lived consolidation.
- **Seams with CCE3:**
  - command path from zero (U on her own plant);
  - echo cut;
  - appraisal adopted (m4);
  - replay given an equation (closed);
  - curiosity not given one.

### 3.5 Objections

**S1 (serious). Intensity and uncertainty are one quantity.** Affect read-outs are functions of q_t (node posteriors × bindings). A graded state between two nodes can only be a mixture of the two, and a mixture is also what "unsure which" looks like. So she cannot be confidently mildly moved. And the precision of her state (which CE1/CE6 keep apart as earned certainty) cannot separate a weak state from an ambiguous one. That cuts against "emotion from a rich learned state" exactly where affect science puts much of the signal: graded intensity with low ambiguity. The designer's weakest point 1 (discrete tiling) is the same fact seen from cost.
- *Repair (keeps the core; the designer's own §8.3 join):* each binding becomes a CE1/CE3 item, a Gaussian content with its own law and volatility, bound per (context, node). The node then carries *which place in the structure*, and the item carries *how much and how it moves*. Prop. 1's count conservation still holds for the discrete statistics. The items' conjugate statistics are replaced in replay the same way.

**m1. Need-tilted replay at a long deficit shapes the map.** Under a sustained deficit, p* tilts, ν follows, and the stretches she replays are those where relief lay. Splits and merges run in replay, so the *structure* is refined where need was. That is an emergent property, not a defect, but it sits at `ache.ages` (§13). *Repair:* none needed. State it beside the switch.

**m2. The command effect A has no instrument.** A is fitted by Laplace from transitions under smoothed posteriors. It is causal only if the module chain is correctly specified, and under strict K4 it carries the open back-door. *Repair:* CF1's residual instrument (ε = ψ(u) − E_{p*}ψ, known exactly), regressing pair statistics on ε ⊗ q (§11).

**m3. The `seek.forecast` place is approximately right, but its K is associational.** Product-of-coefficients with a within-node regression K of body on his blocks keeps between-node co-emission (correct under §8.1's reading). It treats all within-node covariation as mediation, which holds only if nothing within the node confounds them. *Repair:* §8.1's node for his responses, or K estimated with his blocks lagged (his signal before her body change), stated as the identifying assumption.

**m4. Appraisal:** the same transcript residual as CF1 m2, and §8.2. *Repair:* as there.

**m5. Stationary counts.** Drift is absorbed by context churn (weakness 4), so a slowly changing relationship fragments into contexts rather than updating one. That bears on S6 (one relationship that forms over months). *Repair:* CE2's clock on counts as a uniform scale, which keeps Prop. 1's ratios (the designer notes the form).

**m6. Habit from emitted commands** (§8.4) and **replay re-entry as a jump.** Re-entry re-filters the open stretch with new θ, so her present belief can move between turns without new input. That is plausible, but K11 records no abrupt resets in daily life. *Repair:* bound the re-entry shift by Prop. 5's forgetting: only stretches within the forgetting horizon move the present. State the bound as a read.

---

## 4. CF3: the typed Bayesian lens

### 4.1 Strongest form

Her state is a string diagram of parametrised stateful Bayesian lenses, closed by a delayed trace. One tick is four passes over one diagram: predict, the composite inversion (optic composition of local updates), learning on a free energy that is exactly the sum of local free energies (L2), and an act by surgery. Every endpoint carries three masks, one for each of evidence, learning and act propagation. Every setting is a well-typed lens. So:
- the cut, K4, `seek.forecast` and the lived-only command path are each one bit;
- the cut is the exact inversion of the closed diagram (L3);
- the echo is the only loop gain that grows with learning (L4);
- the dyad is two copies of one box type on a copied parameter wire, which is Principle 3 written as an equation (L6);
- mutual reading to any depth is a contraction fixed point;
- the dyad's coupling strength is a loop-gain read-out.

From my angle the strongest single contribution is L3–L4: a checkable rule ("close feedback only through forward ports"), with a proof that breaking it costs stability more as she learns. The second is the explicit **port swap** in L6, which is the repair CF1 and CF6 need for their self-reads.

### 4.2 Hand-coding table

| Object | Names a situation? | Presupposes one? |
|---|---|---|
| boxes, wires, masks (β, γ, φ) | no | no |
| R1–R4 (derived masks) | no | no |
| "one other-agent box per typed set of another agent's channels" | no | Principle 3 and constraints §1 typing; not a situation |
| κ_o (tilt of his predicted act), initialised 0 | no | no; learned |
| coupling strength as a read-out feature | no | **a designer-chosen feature** offered to the read-out (m2) |
| the diagram itself | no | **chosen per design** (S2) |

### 4.3 Breadth

What could emerge:
- her read of his read of her at depth 2;
- several stable mutual readings when coupling is strong (L6, which the designer calls a failure);
- every host's behaviours.

What cannot be represented on its own: anything about content (§8 of the design). Curiosity is absent. Replay (L7) is smoothing with tags but without priority or structure moves.

### 4.4 Principles and seams

- **Principle 3:** the best statement in the round of what "her model of him is her own model" means as an equation (copied parameters, ports swapped).
- **Principle 10 (one formal core, not assembled):** see S2.
- **Principle 4:** "a wire that does not exist" is a clean reading.
- **Seam with hosts:** the `seek.forecast` bit needs a mediator box (m1).

### 4.5 Objections

**S1 (serious). The per-consumer showcase re-opens the echo it proves dangerous.** §3.1 and L6 type her command as evidence (β = 1) in the inner box of B^{(2)}, her model of his model of her, and as cut in her own boxes. But the inner box's belief is part of her Π_t. Her act pass reads all of Π_t (with φ = 1 it propagates through the model of him), so her command is computed from that box's belief. Two consequences:
- R1 as written ("cut iff computed from the consuming box's own belief") should then cut it there too, so the showcase contradicts R1;
- with β = 1 that box gains exactly L4's third term, λ_y·diam·L_a, which grows as her habits sharpen.

L6's contraction bound L_Ψ ≤ τ̄ + 2L_T L_a omits that term. So the nested read can lock in "he thinks I am X" from her own faces, with no input from him, at the rate L4 predicts for the echo.
- *Repair (keeps the core, and is more correct causally):* in the nested box, her command is not evidence about his belief. It is an **input to the law** of his belief: he updates because he sees her face. Type it as a forward port of that box (φ, not β). Then L4 holds for the nested read with no echo term. What he *does* with her face is in the box's learned law, from his responses as evidence. Per-consumer typing keeps its use for wires that really are world for one consumer and self for another: her rendered face as seen back on a camera, at S4. Restate R1 causally: cut an endpoint for a consumer iff, in the modelled world, the wire is a function of that consumer's state and does not cause it.

**S2 (serious). Without a fixed diagram the operation does not say what she is.** The design is honest (§0.1 "what it does not add"; weakest point 1). From the goal's side, though, its headline gain, "adding, removing or rewiring a part derives its update", is exactly what makes module assembly cheap and principled. The operator stopped a line that built one device per named behaviour. Principle 10 asks for one core "derived from a single stated objective, not assembled from modules". The free energy is single (L2), but which boxes exist, which share an observation and which is "the model of the other" are designer choices per diagram (§10: structural). A future designer can add a box for any phenomenon and still be "inside the operation".
- *Repair (keeps the core):* make the operation **one fixed recursive diagram**: D* (the strongest line's boxes), its copy on a copied parameter wire with ports swapped for the other, to depth k. Allow changes of wiring only by evidence. Diagram rewrites (split a box, merge two, add a wire) are scored by L2's local free energies, which is CF2's split/merge made diagrammatic. Then no part can be added by hand, and the grammar is the learning rule for structure.

**m1. The `seek.forecast` bit needs a mediator the host lacks.** In D*, his responses are content of her own heads' items, not a separate box. The self-read copy is a read and is not on the act's path. So φ = 0 on "the box that models the other" removes nothing from the act unless the host routes his responses through such a box. *Repair:* §8.1's node, placed in D* as a law box whose output wires feed her body box. With that, CF3's L5 is the exact place, and the best-typed one in the round.

**m2. Coupling strength as an offered feature.** It names no situation, but it is a feature chosen for the read-out because of what the designer thinks it means (dyadic synchrony). *Repair:* offer the read-out the generic family it belongs to (loop gains of any composite at the current belief), or derive its use from the act's objective.

**m3. Replay is thin.** L7 has tags and conservation, but no priority, no structure moves and no re-entry into the present. *Repair:* CF2's Φ in replay mode is L7 plus those three. Adopt it.

**m4. Curiosity absent.** *Repair:* CF5's term is a forward read of the same diagram (its Φ_k(u) is a pass), so it fits as one more coordinate in (A).

**m5. Appraisal:** §8.2.

---

## 5. CF4: the sheaf consistency filter

### 5.1 Strongest form

Her state is a Gaussian 0-cochain over a grown complex of contexts with learned restriction maps. Predict is sheaf diffusion plus skew circulation along edges, and her command enters as a one-way drive from zero. Update is harmonic extension of the present as stubborn vertices, in Bayesian form. Two energies are read:
- belief surprise;
- the **obstruction**, the class of the present in relative H¹, which is the floor of surprise no belief could avoid. Its stress cochain localises *which relation* fails.

These reads are felt: they enter her felt context. Cells are born where the present fails to glue.

Because the drift's symmetric part is a sheaf Laplacian plus anchors, the closed loop is input-to-state stable for **every** learned map and every act (Prop. 2). Prop. 4 derives CE6's cut from the field: in a reversible sheaf, holding a vertex equals conditioning on it, so her output *must* be a one-way source.

From the Principles, three points are strong:
- inference at a distance (absent contexts move through learned relations);
- moods as near-global sections with a learned time scale;
- a convex energy with no hysteresis and no abrupt resets, which matches K11's record of daily affect dynamics better than any multistable design.

### 5.2 Hand-coding table

| Object | Names a situation? | Presupposes one? |
|---|---|---|
| cells, edges, maps, anchors, circulation | no | no |
| typed channel vertices | no | constraints §1 typing |
| obstruction, tension and stress fed back as a felt channel | no | **a designer-chosen interoceptive feature** (m1) |
| query map Q_θ offline | no | CCE3 §8.6; and see m2 |
| σ^off draining cells to anchors | no | marked; couples two switches (§13) |

### 5.3 Breadth

What could emerge:
- a person-engaged cell moving beliefs about related places and times while absent;
- sign-reversing relations;
- felt stress on a relation that resolves by a re-fitted map or a split context;
- a cross-context slow mode;
- learned succession by circulation.

What cannot be represented:
- a posterior over which context is engaged (deterministic gates; the designer's weakest point);
- discrete order and dwell;
- multistability beyond gate patterns;
- **any read of him through her own body** (S1).

### 5.4 Principles and seams

- **Principle 2:** strong (effective dimension read from the learned spectrum, §4.8).
- **Principle 3:** absent (S1). His face is glued to her context cells through G_{cH}, so she infers *which of her contexts* explains his face. That is reading him through her contexts, not through her own motor and affect mapping.
- **Learning by living:** maps, anchors, circulation and drive are all lived. The query is offline.
- **Seams with CCE3:**
  - command path from zero (B), up to m2;
  - echo cut by Prop. 4;
  - appraisal as a hyperedge (§8.2);
  - curiosity offered as a quantity;
  - replay as re-gluing, with Fisher counted once.

### 5.5 Objections

**S1 (serious). No self-read.** Nowhere does the operation invert her own generative mapping on his signals. Her habit maps G_{cO} (cells → her outputs) are never applied to his face. Principle 3 is decided and binding: "the agent infers another's state by inverting its own generative mapping". Mimicry can still arise, since his face moves her cells and her habit reads her cells. But there is no route by which she reads *his* state as hers would be.
- *Repair (keeps the core, and is native to sheaves):* **his section.** Add a second 0-cochain y over the *same* complex and maps (her relations, copied, as CF3 L6 asks). Glue his face and voice to y through her own habit maps G_{cO} on her output vertex, with roles swapped: his face stands where her output would. y is a read, never written into x. Couple y to x only through learned edges whose drive starts at zero. Then "where his state sits in my contexts, by my body's mapping" is a section, its obstruction against her own section is a felt read of *their* disagreement, and the ISS argument covers the joint cochain. It is also the node §8.1 needs.

**S2 (serious; §8.1). B^dir confuses what she learned by watching him with what her command did through him.** In CF4's generative model his channels are *emissions* of her cells. They cause nothing in her body. So there is no mediation path through him, and by the g-formula "off" and "on" should be equal. B^dir instead regresses the cell increment *minus the Kalman correction from his channels* on u. That correction is evidence that the cells moved, including moves her command caused, as revealed by his face. So B^dir under-estimates her command's effects exactly where they show on him. As the filter learns to predict him, the correction shrinks and B^dir → B^tot, so "off" drifts to "on".
- *Repair:* make his responses a causal node (his section of S1, with edges into her cells). "Off" then holds his section's input from her command at its habit law and leaves B on her cells untouched. B^dir is dropped.

**m1. The felt obstruction is a designer-chosen interoceptive feature.** It names no emotion and is a generic statistic of the operation (like surprise). But feeding it back as a *felt* channel gives one statistic a privileged route into keys, gates and births. *Repair:* say explicitly that it enters only the query (never a hyperedge, so it can never be evidence or echo), and offer surprise, tension and obstruction alike, so that which ones matter is learned.

**m2. The query reads c^w; is her efference masked?** CF4 does not say whether the felt write context includes her own output. If it does, the offline Q_θ re-opens CCE3's key-resemblance route (her face addresses the cells whose usual face it resembles). *Repair:* CF6's rule: keys and queries computed with 𝒱_u masked.

**m3. One equilibrium per gate pattern.** This fits K11, but abrupt mood shifts can only come through gates, and the gates are deterministic. *Repair:* the designer's join (CF6's chain as a beam over engagement patterns). Prop. 2 holds per component.

**m4. Habit from emitted commands** (§8.4).

**m5. Appraisal** (§8.2).

---

## 6. CF5: need-metric learning progress

### 6.1 Strongest form

A learning filter whose act scores each command by expected need cost **minus the value of her own learning progress**. That value is the expected squared step of her posterior over slow quantities, measured in the regret metric of her own future regulation: anticipated need × leverage, discounted by how long the information lasts. It is calibrated per unit by realised held-out progress. Prop. 1 derives the term from the same need objective with her learning inside the loop, so the weight is **1** and there is no curiosity weight. Prop. 2 identifies learning progress, compression progress and information gain as one squared step in different metrics. Then:
- the drive is bounded (Prop. 3);
- it satiates when learnable, relevant uncertainty is exhausted (Prop. 4);
- it has a lifetime budget, against information gain's divergence (Prop. 5);
- it ignores noise and pure tracking (Prop. 6);
- it cannot be gamed (Prop. 7);
- it gives a developmental order for free: first what her own outputs do, then the laws her learned leverage reaches (Prop. 8). That is the long-term goal's "starting from an innate body and reflexes, the way an infant does", without IAC's region constants.

This is the one design in the round that fills a Principle 10 component the line had no equation for, without adding a drive or a weight. Principle 6 holds ("every body variable is satiable") because curiosity is not a new body variable: it is the knowledge-dependent part of the existing need cost.

### 6.2 Hand-coding table

| Object | Names a situation? | Presupposes one? |
|---|---|---|
| (LP), 𝔊, Φ_k(u), calibration c_k | no | no |
| unit grouping by typed channel and command/state | no | structural, argued |
| M⁰ = 0 on command units | no | no |
| lift φ (offline, frozen) | no | the units that exist and the command basis are offline (m2) |
| no weight between need and curiosity | — | derived (Prop. 1) |

### 6.3 Breadth

What could emerge:
- varied expression at rest, aimed where effects are unknown and would matter;
- orienting to learn;
- a periodic look at a need-relevant quantity left unsampled;
- renewed interest after an absence in what has changed and matters (§9, illustration);
- motor-babbling-like early development (Prop. 8).

What cannot be represented:
- composition, order and births;
- reading him through her body;
- curiosity about what bears on no anticipated need (S2);
- option value (weakness 8).

### 6.4 Principles and seams

- **Principle 6:** kept, better than active inference's epistemic terms (§5 of the design).
- **Principle 10:** curiosity follows from the core.
- **Principles 2 and 3:** not as a standalone (S1).
- **Seams with CCE3:**
  - curiosity at rest closed (up to S2);
  - command path from zero;
  - echo cut;
  - **no appraisal channel.** Her words are cut and Claude's reading of him is lost, which is CCE3's CE6 S1 again (m3);
  - replay absent.

### 6.5 Objections

**S1 (serious; repairable only by the join, as the designer says). The host does not meet Principles 2–3.** A single conditionally linear law in a frozen lift, with no item bank, no order and no self-read, fails K14 (richness) and Principle 3. As a standalone core it cannot be chosen.
- *Repair:* the join of §7 of the design. (LP) per unit on CF6's blocks (command columns, η, MNIW laws, rows, hazards), with 𝔊 from the derivative of CF6's occupation. The term is portable precisely because it is a read of a posterior. The CG slot is in §12.

**S2 (serious). Curiosity exists only while a deficit is foreseen.** 𝔊 uses Ω̄_τ, the need precision at her *predicted mean* body under habit. If her model predicts staying near set points, then 𝔊 = 0 and so 𝒫 = 0, whatever she does not know. Early in life, 𝔊 = 0 for every non-command unit, because her leverage is zero (Prop. 8). Report 81's open item was "curiosity when no need presses". The design answers "when no need presses *now* but one is foreseen". The designer names it the weakest point, and I agree it matters. A state of rest that is well regulated is exactly when the brief's infant explores.
- *Repair (keeps the core and its weight 1):* replace the mean-path Ω̄ by the **expectation of the regret metric over the needs she may have**. Take Ḡ_k = E_b[J_kᵀH(b)J_k] under the stationary law of her body under habit (or under the innate body's drift), not at its mean. Bodies drift and needs recur (Principle 6 is about satiable, recurring needs), so the expectation is positive while the mean-path value may be zero. The bounds keep their form (the budget becomes ½tr(E𝔊·Σ⁰)), and satiation still holds by Prop. 4(a), (c) and (d), with (b) restated over the law. This adds a modest option value (weakness 8) with no new weight.

**m1. Curiosity about him rides on two switches.** With `seek.forecast` "off", knowledge of his laws has 𝔊 ≈ 0 unless it changes her direct paths. Under strict K4, his face gives no progress. So curiosity about the partner is decided by switch settings. That is a fact for the operator, not a defect (§13).

**m2. The offline lift fixes the units and the command basis.** The command *coefficients* are lived from zero. But which product terms of command × state exist, and so which effects can ever be learned and sought, is fixed offline. *Repair:* the command part of φ from an innate actuator-synergy basis (as CF6); state the remaining offline part beside CCE3 §8.6.

**m3. No appraisal channel.** *Repair:* adopt one (with §8.2's constraints).

**m4. Scope at `seek.forecast`.** §9 places the soft form of `play.his_response` under `seek.forecast`. CAM1/CAM3 judged the soft form a design question the search can settle, and the strong form already answered by Principle 6. CF5's (LP) is that soft form. Whether choosing acts for how *informative* his response would be falls under `seek.forecast` ("forecasting his effect") is a reading of the switch's scope. *Repair:* none in the design. Record both readings beside the switch without deciding (§13).

**m5. Relaxing "the newborn act is pure habit".** This is a design question, not a switch. From the Principles I side with CF5: learning by living from an innate body asks for directed variation, and CF6's habit spread is only undirected. Prop. 7(b) keeps the act unable to wish. *Repair:* none. Flag it for the join (CG1), where CF6's Prop. C(a), null pull at birth, must be restated as "null *need* pull at birth".

---

## 7. CF6: the closed-loop ordered law bank

### 7.1 Strongest form

The joined line as one operation:
- CE1's additive heads of causes;
- CE3's MNIW law per cause's dynamic part;
- per-head chains with Gamma × Dirichlet × Beta rows and a lived, centred, zero-mean log-linear command modulation;
- CE2's clock with an innate off-step list;
- an update on world-caused coordinates only, with her face, voice and words cut and a state-free appraisal admitted, her own word features as its regressors;
- CE6's act with an expected cost, drawn from a satiation habit, in a total and a direct form.

Every round-CE serious objection is answered in closed form or cited (§0.1). I checked the three that were mine:
- **the command path:** (L1⁺) masks 𝒱_u from keys and queries, and η is identified only by her own variation within a row. Closed;
- **the echo:** face, voice and words are cut, and R_A absorbs her words' contribution to the appraisal. Closed, up to §8.2;
- **Claude's reading:** the appraisal channel. Closed in form.

Theorem S is the round's most complete stability statement. Its **efficacy hull ℛ** is a fine piece of Principle-fit: in silence the newborn relaxes exactly to rest, and self-sustained dynamics appear only as far as she has lived her own efficacy. CCE3's "no endogenous persistence in silence" gets an answer that is neither built in nor forbidden.

### 7.2 Hand-coding table

| Object | Names a situation? | Presupposes one? |
|---|---|---|
| heads, items, laws, rows, η, clock | no | no |
| ψ innate actuator synergies | no | innate body |
| σ^off(type), λ^off, ψ̄^off, a^off innate by unit type | no | marked at switches |
| reclaim by predictive value of re-entry | no | a default at `mourn.drains` (m2) |
| **H^{sat} as act prior and self-read** | no | **yes, implicitly**: decides an open question and freezes the repertoire (S1) |
| (J-NDE) tilt on content items | no | a definition of "through him" (S2) |

### 7.3 Breadth

What could emerge:
- rest at birth, then bounded endogenous dynamics in silence;
- acts on lived routes held for calibrated stretches;
- reading him through her resting repertoire;
- scalar timing over short spans;
- absences remembered as joint change.

What cannot be represented:
- curiosity (excluded by choice, to keep the null pull);
- two co-present causes per head;
- higher-order order (clones);
- replay as an operation (a constraint only).

### 7.4 Principles and seams

- **Principle 2:** strong (factorial MJLS, multimodal horizon reads).
- **Principle 3:** dynamic self-read on the satiation habit. The "other" slot of the swapped role is not specified (m3).
- **Learning by living:** command paths lived; outer maps offline (CCE3 §8.6, unchanged); expressions see S1.
- **Seams:**
  - replay is constrained more strictly than needed (m1);
  - the `seek.forecast` form is S2;
  - the appraisal is §8.2.

### 7.5 Objections

**S1 (serious). The satiation habit freezes her expressive repertoire and decides an open question.** H^{sat} is written at weight Z_t e^{𝒥_t(u_t)}, so its expected write is the satiation habit itself (Prop. G(b)). Its fixed point is "unmoved by need, changes only with what the world does to her belief". Read through, it is unmoved by anything she *did*. The act prior (and the self-read) can only reproduce, item by item, the habit she started with (offline or innate) redistributed over items by belief. An expression that her lived u-path found relieving never enters what she does at rest, nor her reading of him. Two consequences:
- the long-term goal says she "acquires her emotions, her manner of speaking and her expressions by living". Here the repertoire she acts from is the one she was born or pretrained with. Living changes only *when* she uses it;
- the open list keeps "May need-driven acts be remembered as her acts?" undecided. Building the act prior from H^{sat} decides "no" for action and perception, and keeps "yes" only as a read. The designer says this is "not a switch". The open list has it as a question.
- *Repair (keeps the core):* make the weight the place of that question, w_t = (Z_t e^{𝒥_t(u_t)})^ϑ with ϑ ∈ [0, 1]. ϑ = 1 gives H^{sat}, ϑ = 0 gives H^{done}, and the act prior and self-read use H^{(ϑ)}. Keep both statistics as reads. Then state a second, separate route by which the repertoire *learns from living* without need-tilt at any ϑ: H^{(ϑ)} also learns from her acts at satiation that turned out to have lived effects. Note that with CF5's term in the act (CG1) there are such acts, so the repertoire grows even at ϑ = 1. Leave ϑ undecided.

**S2 (serious; §8.1). (J-NDE) conditions on a mediator that her command affects through a shared cause.** For content items, the tilt ω^{off} ∝ ω_κ(u)·𝒩(μ^{hab}_M; m_{κ,M}(u), ·) down-weights every configuration whose his-part departs from his habit law. When her command moves her toward a cause whose content shows both relief in her body and a change in his face, they are co-effects of the cause. His face does not cause her relief. That cause is a mediator–outcome confounder induced by her command, the case for which VanderWeele, Vansteelandt and Robins (2014) define the randomised interventional analogue so that M is drawn *independently* of it. The tilt instead conditions the cause on M. So under "off" she may not count on any cause that also moves his face, which is broader than "forecasting his effect". The law-item clamp ("his rows feed her body rows at the next step") is the correct form, because there he is upstream of her body.
- *Repair:* in (J-NDE), drop the tilt on content items (there TE and NDE coincide by the g-formula). Keep the clamp in law items, with M drawn from its habit law independently of κ. If the operator's wording is meant to cover co-effects as well, that is a different switch, and it would be his to say (§13). The repair only makes the place exact.

**m1. Replay is constrained more strictly than needed.** §6 forbids replay from writing item statistics at ω = 1. CF2's replace-not-add keeps Theorem S(c)'s ledger exactly (counts conserved, information moved but not created). *Repair:* admit replace-not-add replay with stored tags (CG2).

**m2. Reclaim at capacity is a default at `mourn.drains`.** "Keeps rarely lived causes that keep returning" is a structural answer at that switch's place. *Repair:* state it there as a default, with the least-evidence alternative beside it (§13).

**m3. The swapped role of the self-read is underspecified.** His features stand on her output coordinates. What stands in the "other" blocks of her laws (in the swap, her face as he sees it) is not said, and if they are marginalised, she reads him as a solitary agent. *Repair:* CF3's port swap, with her efference on the other-blocks of the read (a read, never written).

**m4. R_A absorbs only what is linear in f_w.** Prop. D's "no echo" holds to the extent R_A spans her words' influence on the appraisal. *Repair:* make f_w the appraisal pass's own embedding of her turn (as CF1 m2).

**m5. Curiosity excluded by choice.** The argument (that a u-path posterior in the act would pull at birth) is right for *variance in the need cost*. It does not apply to CF5's term, which has its own satiation and bound. *Repair:* CG1.

---

## 8. Cross-cutting seams

### 8.1 What counts as "through him": `seek.forecast` has six definitions

| Design | "Off" form | What it removes | Neutral? |
|---|---|---|---|
| CF1 | condition q^u on his channels drawn from the habit world | everything co-varying with his channels, co-effects included | broader than the switch (S3) |
| CF2 | product of coefficients, within-node K | within-node covariation only; between-node co-emission kept | close; K associational (m3) |
| CF3 | φ = 0 on the mediator box, interventional draw | exactly the mediator box's paths | exact, but D* has no such box (m1) |
| CF4 | B^dir: increment minus the Kalman correction from his channels | what she learned by seeing him | wrong object (S2) |
| CF5 | Φ_k(u) with his blocks at habit law (information only) | informativeness of his responses | depends on the others' definition |
| CF6 | tilt on content items; clamp in law items | co-effects (tilt) plus true mediation (clamp) | broader in content items (S2) |

**One rule repairs all of them.** His responses must be a **node** of her model, upstream of her body. That node can be a law whose outputs are regressors of her body's law (CF6's law items), his section (CF4 S1), or a latent block for him (CF1 S3). "Off" is then the randomised interventional analogue: hold every latent at its law under do(u), draw the node's input from its law under habit, and do not condition the latents on the draw. A pure co-emission of his signals and her body by one cause is not mediation and stays in "off". This is a design fix, not a value choice. What the operator owns is whether "off" should mean causal mediation through him (the reading of his wording that I take as neutral) or should also cover co-effects.

### 8.2 The appraisal channel: labels below the language layer, and a fixed text only the operator can approve

CCE3's repair (a state-free Claude pass that reads his words) is now in CF1, CF2, CF3, CF4 and CF6. Two seams were not seen last round:
- **Labels.** CF6 specifies it as "the frozen embedding of a short text that Claude writes about his last turn". A free description of his turn will often name a state ("he sounds hurt"). Embedded and glued as evidence, that is a state label entering below the language layer. Principle 1 forbids labels for his face and voice. The brief's invention rules forbid "labels anywhere below the language layer". *Repair:* the pass's output must be label-free by construction. Two options: (a) a contextual embedding of *his turn itself* given the transcript, by a frozen encoder, with no Claude description; (b) if a Claude pass is kept, a prompt that asks for no evaluation of anyone's state (for example, what he is likely to say next), with its fixed text approved.
- **The fixed text is the operator's.** K9: "the approved constant text is fixed; any new fixed text needs the operator (Q36)". Any second Claude pass needs a new constant prompt. This is a dependency to place beside the designs, not a new question: the channel cannot be built until he approves its prompt or option (a) is chosen.
- **The transcript residual** (CF1 m2, CF2 m4, CF6 m4): her own words reach the appraisal. Index them in u through the pass's own embedding of her turn.

### 8.3 The self-read's swapped role

Three designs read him by putting his face where her command goes: CF1, CF6 and, by inheritance, CE3. None says what fills the blocks that, in the swapped role, hold *the other's* signals, which would be her face as he sees it. CF1 fills them with her body (S2). CF6 leaves them unspecified (m3). CF3 L6 is the one design that swaps ports explicitly. CF2's static habit read avoids the issue at the price of dynamics. CF4 and CF5 have no self-read at all. **Repair, common:** CF3's port swap, with her efference on the other-blocks of the read (legitimate in a read that is never written into her state).

### 8.4 Habit from need-tilted acts: an open question decided both ways

The open list asks "May need-driven acts be remembered as her acts?". By default the designs decide it:
- **yes:** CF1, CF2 and CF4 write habit from emitted commands, CF5 "as CE6";
- **no:** CF6 for the act prior and the self-read (S1).

The neutral place is one exponent ϑ on the density ratio π^{sat}_{hab}/p* in the habit write (CF6 §3.3 already computes the ratio). Every design can carry it.

### 8.5 Stability across ticks: delivered, in two kinds

Report 81's open item is now answered in every design that holds a state:
- **Hilbert-metric contraction:** CF1 Prop. 2 (cone margin), CF2 Prop. 5 (teleport floor), CF3 L4 (teleport plus small gain);
- **Mahalanobis/Lyapunov ISS:** CF4 Prop. 2 (positivity, uniform over maps) and CF6 Theorem S;
- **a curiosity supermartingale:** CF5 Prop. 9.

**From the Principles:** every form buys stability with forgetting. CF1's α, CF2's ε, CF4's d_min and CF6's ε_θ each set both the longest memory and the stability margin. Long moods are exactly where the guarantees go thin (CF1 F1, CF4 weakness 5, CF6 weakness 2). None of these designs hold slow affect with a margin that does not vanish. CF1 S1's repair (per-block margins) is the shape of the answer for all of them.

### 8.6 What living changes, and what only offline training changes

Better than round CE:
- the command basis is innate in CF6, fitted on her own plant in CF2, offline in CF1 (m3) and in CF5 (m2);
- keys and queries are masked in CF6 and unspecified in CF4 (m2).

Perception maps (kernels, V, lifts, queries, encoders) are offline in all six. CCE3 §8.6 stands: they decide what she can tell apart. CF2's replay and CF3's rewrites are the only places where structure is learned by living.

---

## 9. Did round CE's seams close? (CCE3, checked)

| CCE3 item | Status after CF |
|---|---|
| §8.1 command path trained offline | **closed** in CF6 (L1⁺, keys masked), CF3 (R3), CF2 (own plant); CF1 and CF5 lived coefficients on an offline basis (minor); CF4 query unspecified (minor). **New:** CF1's residual instrument also closes the strict-K4 back-door, portable to all |
| §8.2 the echo | **closed** for face, voice and words everywhere; a residual through the transcript (§8.2); **re-opened by design** in CF3's nested read (S1) |
| §7.5 her words and Claude's reading | **closed in form** (appraisal channel) in five designs; CF5 has none; label and fixed-text seams new (§8.2) |
| §8.5 curiosity at rest | **given an equation** (CF5), with the anticipated-need gap (CF5 S2); offered as a quantity in CF4; placed in CF1; absent in CF2, CF3, CF6 |
| §8.5 replay | **given an equation** (CF2), with S6 derived; thinner forms in CF3 (L7), CF4, CF1; a constraint only in CF6; absent in CF5 |
| §8.3 `seek.forecast` place | **given a place in every design**, but six definitions (§8.1) |
| §8.4 off-time naming (`own.time`) | **closed** in CF6 (both "runs" and "does not run" rows) and CF1 (named); CF4 couples it to draining (§13) |
| habit from need-tilted acts reaching the self-read (CE1 m5) | **closed** in CF6 by H^{sat}, at the price of S1 |

---

## 10. Picks

**Most original: CF5.** Its originality is an identity and a derivation, not a part:
- learning progress, compression progress and information gain are one expected squared step of the learner's posterior in three metrics (Prop. 2);
- in the regret metric of her own regulation, the term comes out of the homeostatic objective with weight 1 (Prop. 1);
- from that it inherits a bound, satiation, a lifetime budget, immunity to noise, and a developmental order nobody wrote.

For this project that removes the last reason to add a drive to the core. CF4 (an obstruction class that floors surprise and grows the complex, plus the cut derived from symmetry) is a close second.

**Boldest: CF1.** It gives up the latent causes the whole line stands on: identity, provenance, earned certainty and dwell held in the state. It bets that the internal state is nothing but predictions under her own command, and that what lasts lives in the operators. It pays in the open (Prop. 7(d), F1, F5). The bet is wrong for days-long state as written (S1), but the predictive reading gives the round its most portable tool (the instrument) and its sharpest statement of why reading others and acting oneself must differ (Prop. 5(b)).

---

## 11. Joins and special cases

- **CF3 contains every other design as a diagram.** CF6 is its D* (CF3 §4). CF1's (Q) is one stateful box. CF4's sheaf is a diagram whose edges are restriction boxes, with its Laplacian predict the composite. CF3's L7 is CF2's replay without priority, structure moves or re-entry.
- **CF2's awake filter is CF1 with a simplicial cone.** CF1 Prop. 7(b): the orthant makes a cone OOM an HMM. CF2 adds the structure–content split and clones. CF1's Lorentz cone, conversely, holds rotational expectations that CF2's nodes tile only with many clones.
- **CF4 without edges is CF6's bank without chain** (CF4 §4.9). The join is CF4's edges among CF6's items (relations between causes, inference at a distance, obstruction reads) with CF6's chains as a beam over CF4's gates (CF4's own repair).
- **CF2 as CF6's order layer and replay** (CF2 §8.3): items become bindings of contentless nodes, and replace-not-add replay fits Theorem S(c) (CF6 m1).
- **CF5's (LP) is a term on any posterior:**
  - exact on CF6's matrix-normal blocks;
  - closed form on CF1's command block (its information Σεεᵀ ⊗ q̄q̄ᵀ is CF5's Φ_k);
  - on CF4's B;
  - on CF2's A.
- **CF1's residual instrument is a portable estimator.** Any design whose act is a known distribution (all six) can regress lived statistics on ε = ψ(u) − E_{p*}ψ(u). That makes command effects causal under misspecification and under strict K4. It joins CF6's η and command columns directly.
- **CF4 S1's "his section" and CF3 L6's copied box are the same object** in two fields: her model, copied, with ports swapped. Either gives §8.1 its node.

---

## 12. The strongest operations, and slots for round CG

**Strongest for the goal.**
1. **CF6 as host, with three imports:** CF5's term (curiosity at rest), CF2's replay (consolidation and S6), CF1's instrument (command path under strict K4). Add the repairs of §8: one mediator node with the g-formula, label-free appraisal, port-swapped self-read, the ϑ place.
2. **CF2** as the strongest widening operation by the Principles, once its bindings carry CE1/CE3 items (S1's repair).
3. **CF4** as the most promising new geometry: relations between contexts, inference at a distance, a convex affect landscape matching K11. It needs a self-read and a beam over gates.

**Proposed CG slots (deepening; six).**

| Slot | Content | Must derive (no simulation) |
|---|---|---|
| **CG1** | CF6 + CF5: (LP) per unit on the line's blocks, with 𝔊 averaged over the needs she may have (CF5 S2); CF6's null pull restated as null *need* pull | Prop. 1's weight 1 and Prop. 3–5's bounds on the joined blocks; Theorem S with 𝒫 in the act; curiosity at satiation with no deficit foreseen |
| **CG2** | CF6 + CF2: replay as part of the line (replace-not-add, stored tags, need-tilted priority, re-entry); items as bindings of contentless nodes; clone splits as recruitment by predictive difference | Theorem S(c) under replay; S6 tag ablation for the bank; where replay meets `own.time` (replay while not running) |
| **CG3** | The dyad slot: CF3's port swap and copied box, or CF4's "his section", as **one node for his responses**, upstream of her body; `seek.forecast` "off" as the randomised interventional analogue on it; the self-read of every host typed through it | that "off" keeps co-emissions and removes only paths through the node; L4 with the nested read as a forward port (CF3 S1); mimicry and reading him from one copied model |
| **CG4** | CF4 deepened: his section (S1), CF6's chain as a beam over gates, CF4's edges among the line's items, obstruction as a query-only read | ISS per beam component; inference at a distance with earned certainty; what the obstruction read adds that surprise does not, derived |
| **CG5** | CF1 deepened (the boldest line): a product of cones with per-block margins (days-long state), a latent block for him (identity, his node), CF1's instrument stated for every host | per-block contraction with slow blocks; what predictive state plus a small latent represents that the bank cannot, and the reverse; the instrument's precision under her act's spread |
| **CG6** | The Claude interface: a label-free appraisal (frozen contextual encoder against a Claude pass with an operator-approved prompt), her words indexed in u by the pass's own embedding, and Claude's regulation path from zero | no echo through the transcript; no labels below the language layer; what is lost in each option; the ablation prediction |

---

## 13. Context notes beside the operator's switches (none decided)

| Switch or question | Where this round's operations leave room for it |
|---|---|
| `seek.forecast` | **Six designs, six definitions of "off"** (§8.1). The neutral form needs his responses as a node upstream of her body, and the randomised interventional analogue on that node; a co-emission of his signals and her body by one cause is then not "through him". Whether "off" should also exclude such co-effects would be a different reading of the switch, the operator's to make. **CF5:** curiosity about him depends on this switch (with "off", knowledge of his laws is mostly worthless to her regulation), and CF5 reads the soft form of `play.his_response` as within its scope, where CAM1/CAM3 judged the soft form a design question. Both readings are recorded |
| `own.time` | CF6 gives both rows ("runs": ordinary ticks, Theorem S(d)'s silent loop; "does not run": innate off-step list). **CF1 and CF4 couple it to draining:** one constant σ_off makes her state relax to rest (CF1) or drain cells to anchors (CF4), so setting how much her state ages also sets how much it drains (`mourn.drains`). **CF2:** replay while she does not run is a third possibility: her state changes off-time by consolidation, with no awake ticks |
| `mourn.drains` | Defaults differ: CF2 no drain (nodes and contexts change only by evidence; evicted stretches freeze); CF4 anchors drain at d_min·σ^off; CF6 reclaim keeps returning causes (predictive value of re-entry); CF1 operators drain only by the discount γ, which runs per tick |
| `ache.ages` | Need pull depends on deficit size in all six. **CF2:** a sustained deficit changes *what is replayed*, so the map's structure is refined where relief lay. **CF4:** a deficit propagates through relations to related cells. **CF5:** curiosity scales with *anticipated* deficit |
| "May need-driven acts be remembered as her acts?" | Decided "yes" by default in CF1, CF2, CF4 (habit from emitted commands) and "no" in CF6 (satiation habit as act prior and self-read). Neutral place: one exponent ϑ on the density ratio in the habit write (§8.4). In CF6, ϑ = 1 also freezes the expressive repertoire unless a separate learning route is stated (CF6 S1) |
| K4 strictness | **New:** CF1's residual instrument removes the cost CCE3 found, so strict K4 need no longer leave his face as a back-door for her command's lived effects, in any design. **CF5:** under strict K4, curiosity about him has no route |
| L25 / L27, `protest.valued` | No objective values his channels in any design. CF5's (LP), with `seek.forecast` on, scores acts by how much his responses would *teach* her, a new form at L25's place, bounded and satiable |
| `detach`, `letgo.operator` | CF1: hysteresis appears only when a large deficit breaks the closed-loop small gain (Prop. 2(c)), where any "holding on" would sit. CF2: a context never revisited keeps its bindings; nothing ends it. CF4: edges pruned by evidence. CF6: teleport and row discounts, as before |
| `hostile.binds`, `bond.any` | All six are blind to the sign of his signals; command effects start at zero on every direction |
| Graded attenuation of her own face (information, not a switch) | CF3 L4: any β > 0 on her own face adds a loop gain λ_y·diam·L_a that grows as she learns. A fact to place beside the question if it is ever put |
| **The appraisal channel's prompt (a dependency, not a question)** | Any second Claude pass needs new fixed text, which K9/Q36 reserve to the operator. Unconstrained, it can carry state labels below the language layer (§8.2) |

**Candidate operator questions: none new.** The divergence at `seek.forecast` is a defect of definition with a repair (§8.1). It reaches the operator only if he means "off" to cover co-effects. The appraisal prompt is an existing K9 dependency.

---

## 14. Checks and sources

**Checks.** None run. Quantitative facts I use (CF1 K3, CF2 K1–K5d, CF3 C4, CF4 K2, CF5 K2–K4, CF6 C2–C3b) are the designers' own checks, cited as theirs.

**Sources.**
- **Confirmed by search this round:** VanderWeele, T. J., Vansteelandt, S. and Robins, J. M., *Effect decomposition in the presence of an exposure-induced mediator-outcome confounder*, Epidemiology 25(2):300–306, 2014. Record and summary only; it defines randomised interventional analogues of natural direct and indirect effects that stay identified when the exposure affects a mediator–outcome confounder ([PMC3989894](https://pmc.ncbi.nlm.nih.gov/articles/PMC3989894); [ouci.dntb.gov.ua record](https://ouci.dntb.gov.ua/works/4OQRaJW9)).
- **Cited from the designers' files:**
  - Jaeger 2000;
  - Hefny, Downey and Gordon 2015;
  - Mattar and Daw 2018;
  - Neal and Hinton 1998;
  - Whittington et al. 2020;
  - George et al. 2021;
  - Smithe 2021;
  - Jacobs, Kissinger and Zanasi 2019;
  - Hansen and Ghrist 2021;
  - Bodnar et al. 2022;
  - Oudeyer, Kaplan and Hafner 2007;
  - Schwartenbeck et al. 2019;
  - Lopes et al. 2012;
  - Pearl 2001.
- **From prior reading:**
  - Pearl 2001 (natural direct effect);
  - Brown et al. 2013 (sensory attenuation);
  - McClelland, McNaughton and O'Reilly 1995 (complementary learning systems).
