# Critic CAK3, round AK: novelty and richness at the level of attention, whole-system coherence, principles

Critic CAK3, 2026-12-02. I designed nothing and critiqued nothing earlier in this competition. I reviewed all six round-AK designs (AK1–AK6) under the sixth decision's procedure: strongest form first, every objection with a repair toward learning, fatal only if no repair keeps the core, novelty, cost last, nothing averaged. The learning rule of 2026-12-02 binds. Every hand-coded rule and every hand-tuned value standing in for learning is marked and counted like a failed check.

**What I read:**
- round-AK 00-brief.md;
- the summary at the top of report.md, and Report 58;
- critic-CAJ3.md (round AJ);
- brief.md: Principles 1–10 and the Foundations section (the attention bar; needs as sets, graphs or fields; no toy-world evidence);
- problem-internal-state-v2.md: the aim (a large learned latent trained on Seamless; emotion as regions and trajectories; needs as structure inside that state), the sixth decision, and every section after it;
- round-A 00-critic-brief.md (the REPLACEMENT PROCEDURE);
- the six designs in full, and the designers' toy scripts where I re-ran or extended them.

I did not open critic-CAK1.md or critic-CAK2.md.

**Checks.** I ran one small numpy script per design in /tmp/claude-0/cak3/; each is tagged **[cak3 file]**. They use my own constants, or the designers' scripts copied and extended. They are toys and say nothing about people.

---

## 0. Findings first

1. **Representation: round AK moves the named structure out of the hypothesis class, but it does not yet show that the large latent is needed** (§1). Two designs now act on a learned latent trained only by prediction: AK2's JEPA latent z, and AK1's latent of him, h. No regime set is written by hand in either. That is a real change from round AJ: what used to be named latent states (answering, barely, away, gone; L/W/X; P/A/G) are now **named forecasts of observable quantities**, such as "his answers per bid over the next 250 steps" or "how my act changes his next smile". That is a predictive-state representation, and it is allowed: its targets are observations, not emotion labels.

   In both toys, though, the policy reads only one to three such forecasts through hand-set gains. My checks find that the behaviour credited to the latent is reproduced without it:
   - **AK2:** a one-line hand statistic over the same 6-step window (mean smile after her act minus mean smile after no act) separates the photo, the replay and absence from contingent partners as well as the learned κ does. It also fails the mirror in the same way.
   - **AK1:** the headline "a linear readout gives up on a stopped man in 1/8 runs, the learned latent in 8/8" comes from a hand-set constant. The linear readout's forecast for a stopped man (0.075) sits exactly on the bid rule's fixed reference of 0.075. Moving that reference by +0.1 to +0.2 makes the linear readout give up 8/8 (median 411 and 137 steps), with no loss to a real partner.

   **Finding:** these are real learned latents in architecture. In demonstrated function they are still a few named forecasts. The R² gains are real (A_250: 0.634 against 0.524). No behaviour has yet been shown to need the latent's extra dimensions, and no region or trajectory of z or h has been shown to be affective.
2. **New operations.** Two directions bring an operation of the kind attention was: a general scoring step that can be reused anywhere.
   - **AK4, the content-shuffled likelihood ratio.** His reply is scored against the same reply with her content swapped out and the timing held. Intake is the rise in a saturating mutual credence.
   - **AK2, contingency as the derivative of one world model with respect to her own act.** The efference-masked target goes with it.

   AK5 brings one smaller new operation: subtext as the residual of the objective after projection onto the subspace that words can carry. The rest of AK5 restates the trunk's G-gradient. AK3 brings a **guarantee**, not an operation: a posted price plus a lower confidence bound gives strategy-proofness. AK6 borrows opponent shaping (LOLA); its new part is the niche, a field both partners write and both read as a prior.
3. **AK2's predictor can be the trunk, and the other directions become derivatives of it, objectives on it or constraints on it** (§3). Contingency is the derivative with respect to her act (AK2). Grounding is the derivative, or contrast, with respect to her content (AK4). Settlement is the counterfactual with respect to his act (AK3). The objective is the value gradient projected through the Jacobian with respect to him, and subtext is that objective's residual after projection onto words (AK5). Shaping is the long-horizon forecast taken through her own act history (AK6). AK1's h is a small instance of this predictor, and its heads are probes. One predictor, five derivatives, one hinge-structured objective: that would satisfy Principle 10 better than any design so far.
4. **The six designs contradict each other on the most basic question: what feeds the bond** (§4). There are five incompatible intake rules, and opposite stances on r^state, on value of information toward him, and on shaping.
5. **One defect per design, each found by my check and each repairable:**
   - **AK3:** settlement measured in band-cost units makes a steady carer who keeps her sated worth **1/7** of a man who starves her and then feeds her (0.048 against 0.340 per step). Settling his *policy* over the horizon, not each act, restores the order (0.31 against 0.21).
   - **AK4:** a partner who **never forgets** what she told him feeds her bond least. Her deficit is 0.63 with him and 0.15 with a forgetful one, and his remembering ("you said your sister was coming") feeds her exactly zero.
   - **AK5:** the objective is unchanged by the contingency share r. It is the same vector at r = 1, 0.05 and 0.001, and zero only at r = 0 exactly. That is why the flatterer keeps her bidding.
   - **AK6:** Proposition 1 (5) is false as stated. Her G runs through his deficit by way of φ̂ and "being sought". When being sought fills more than being answered and her bids are costly, making herself scarce becomes optimal: her cost is 23.7 against 37.6.
6. **Fatal: none.**
7. **Most original: AK4. Boldest: AK2.**

### Counts (rules / own hand-set values / failed checks), my count

| Design | Rules (hand forms standing in for learning) | Own hand-set values | Failed checks | Of which mine |
|---|---|---|---|---|
| AK1 | 5: two intake forms, the ledger form, Proposition 2 as a constraint, the coin form; plus the toy's bid rule with gain 8 and reference 0.15 | ≈44 (≈14 innate body numbers, 4 behaviour-bearing debts, ≈4 pending population numbers, ≈13 numerical choices, test parameters) | 7 | 1 (the linear-versus-latent give-up result is the calibration of the fixed reference) |
| AK2 | 3: the planner's bid-if-gain-exceeds-cost rule; the intake law; the gate form clip(κ/κ̄, 0, 1) | 15 rows: 4 body physics, 3 forms, 1 test parameter, ≈7 debts (D, τ, VICReg α/β, H/γ, the replay ratio, TTT lr) | 5 | 1 (a named window statistic matches κ and fails the mirror the same way) |
| AK3 | 3: the settlement form; the reputation-filter form; the posted-price form Φ | ≈8 (H, three filter rates, z, prior, g/c, B_x) | 6 | 1 (band-cost settlement inverts reputation) |
| AK4 | 2 rules (credence-rise intake; the hindsight rule) + 2 forms (three readings; two-component forgetting) | ≈12 (6 debts) | 5 | 1 (a partner who remembers starves her) |
| AK5 | 3: the Meisner floor's monotonicity; the snippet-key fallback order; the hand-chosen gate input set | ≈6 | 6 | 1 (the projection is invariant to r) |
| AK6 | 2 forms (Û as an update operator; the niche written only by joint acts) | ≈12 (5 debts, 4 numerical choices, 3 test parameters) | 6 | 1 (her G runs through his deficit; "hard to get" can pay) |

The innate body, physical-limit and test parameters that Principle 2 and the learning rule allow are listed but not counted as debts. Every design also inherits AJ1's ≈46-row table, except AK2, which replaces it.

---

## 1. Does round AK reverse the drift in representation? (finding)

**What the aim asks** (problem-internal-state-v2 lines 25–45; brief Foundations):
- a large learned latent state (hundreds to thousands of dimensions) trained on all of Seamless;
- emotion as regions and trajectories in it;
- needs as structure inside that state, with satiation a property of that structure;
- content-dependent selection at the level of attention;
- no self-built toy world as evidence.

**What moved.**
- **The hypothesis class is no longer written by hand in AK1 and AK2.** AK1 deletes all three named regime sets. "Stopped", "low", "away", "breadcrumbing" and "hoovering" exist only as what h forecasts and as post-hoc probes. AK2 deletes every regime, filter and coin. The gate is ∂(his forecast)/∂(my act). Giving up is that derivative decaying. Needs are a hinge over body probes of z.
- **Both toys train a latent by prediction alone,** and both include the right negative controls. AK2 compares against an untrained encoder, against a linear model with no interaction, and against an unmasked target. AK1 compares against a linear readout of the same traces and against a latent with no expression input. This is the first time the competition's toys contain a learned representation at all.
- **AK1 shows one ablation that does depend on the latent's input content.** Without his expression as input, the depressed man is withdrawn from 0.34 of the time instead of 0.08. That shows what the input must contain. It does not show that the encoder must be nonlinear.

**What has not moved.**
- **The policy reads a handful of named forecasts through hand gains.** AK1's bid rule is clip(8·D′·(A_250/0.5 − 0.15)), and its intake is 0.4·r·min(P_250/0.03, 1). AK2's intake is s·clip(κ/κ̄), and it bids if a forecast gain exceeds a cost. The 32 hidden units of AK1 and the 8 latent dimensions of AK2 reach behaviour only through one to three scalar forecasts. Those forecasts are named observables rather than named hidden states. That is better, because a probe of an observable is a fact about the world and not a theory about him. But it is still a few variables plus fixed maps at the point where behaviour is decided.
- **[cak3 ak2_toy_copy.py] AK2's κ is matched by a named statistic.** I re-ran AK2's toy (seeds 0 and 1) and added two non-latent baselines.

  | Partner | κ from the learned latent (s0, s1) | bilinear regression, no latent | hand statistic over the 6-step window: mean smile after her act − after no act |
  |---|---|---|---|
  | R warm | +0.46, +0.52 | +0.34 | +0.40, +0.43 |
  | C cool | +0.28, +0.26 | +0.36 | +0.14 |
  | M mirror | +0.47, +0.54 | +0.34 | +0.58 |
  | H harmful | +0.28, +0.37 | +0.45 | +0.41 |
  | S photo | −0.01, +0.00 | +0.11 | −0.04, −0.03 |
  | P replay | +0.03, +0.03 | **+0.23** | −0.01, −0.02 |
  | A absent | +0.00, +0.00 | 0.00 | +0.01 |

  The bilinear regression fails the replay; the learned latent beats it. A one-line hand statistic separates every contingent partner from the photo, the replay and absence, and it fails the mirror exactly as the latent does. So the latent has **learned** the contingency statistic without being told it. That is the world-model claim, and it is worth something. It has not yet computed anything the statistic cannot.
- **[cak3 ak1_calib.py] AK1's "needs the learned hidden layer" is a calibration artefact.** I ran AK1's own models and simulator for 8 seeds.

  | Readout | forecast A_250 before a stop | after "gone" | after a present refuser |
  |---|---|---|---|
  | learned latent | 0.452 | 0.056 | 0.070 |
  | linear readout | 0.515 | 0.075 | 0.072 |

  | Linear readout, bid reference shifted by | 0 | +0.1 | +0.2 | +0.3 |
  |---|---|---|---|---|
  | gave up on a stopped man | 1/8 (899) | **8/8 (411)** | **8/8 (137)** | 8/8 (0.5) |
  | real-partner intake /100 | 1.01 | 1.06 | 1.03 | 0.96 |

  The bid rule stops when A_250 < 0.5 × 0.15 = 0.075. The linear readout's forecast for a stopped man is 0.075: it sits on the threshold. The separation is there in both readouts. Which one "gives up" is decided by a hand constant (row "bid gain 8, cost 0.15", which AK1 lists as a toy constant). The R² gain is real. The behavioural difference is not evidence that the latent does work.
- **No toy contains a region or a trajectory shown to be affective.** AK2's k-means purity (0.71–0.82) separates partner kinds, which is perception, not affect. AK6's reservoir clusters have a participation ratio of 1.2. AK1, AK3, AK4 and AK5 cluster nothing.

**Finding (stated as findings).**
- Round AK reverses the drift **in where structure lives**: from hand-written latent hypotheses to learned latents read through observable forecasts.
- It does not yet reverse it **in what does the work**: behaviour is decided by one to three forecast scalars and hand gains, and a named statistic or a recalibrated linear map reproduces it in both toys.
- What would reverse it is a behaviour that **no fixed small set of forecasts reproduces**. Candidates: AK4's "answered but not understood", which needs content; AK2's mirror repair, which needs information beyond her own acts; AK5's held share across partners. Each should be tested with the policy reading z directly through a learned head, against the best hand statistic, as the learned-beats-fixed check. A latent that wins only because a fixed threshold happens to fall on the baseline's mean has not won.

---

## 2. The six designs

### 2.1 AK1: one trunk

**Strongest form.** The four fold-ins become one mind built from three learned objects:
- one latent of him, trained only to forecast what he will do over two horizons;
- one hinge critic, whose band cost sits outside the network, so the satiety zero holds exactly for the learned object;
- one non-uniform randomisation budget on her own timing, which also covers the ends of her silences.

Every contradiction CAJ1–CAJ3 listed is resolved by moving it into one of these objects. Fourteen contradictions are tabled, and none is settled by picking one parent's rule.
- **Being sought and hoovering** are told apart by what follows: intake is weighted by the forecast reduction in band cost, computed from the latent *after* his act. A seeker is fed 18× more than a hoover.
- **The effect horizon** is derived from her leak (H = 1/λ̂_d), not chosen.
- **Recall does not feed the bond.** This is derived from the carried constraint "intake only while present", not set by a switch.
- **Late answers** are scored at a learned delay.
- **The scarcity lever** is moved onto the person graph.

If it works, she is a single learner whose waiting, protest, giving up, keeping a low man and leaving a breadcrumber are all readouts of one forecast of him. That is AJ1's attention-level trunk with the five-way fragmentation gone. Rules fall from 12–14 to 4, and numbers from about 80–95 to about 44.

**Key check.** See §1. The learned latent and the linear readout separate the stopped man almost equally (0.056 against 0.075). The "1/8 against 8/8" result is the fixed reference 0.15 landing on the linear mean.

**Objections, each with a repair:**
1. **The latent's behavioural role is not shown** (counted; mine). *Repair toward learning:* make the bid and intake heads learned functions of h (a small head trained by the hinge critic's TD), not hand gains over A_250 and P_250. Then compare against a linear map of the same traces **with the same learned head**, so calibration is learned on both sides. The latent has to earn its place on vigil length, depressed-versus-breadcrumber separation and the seeker's first contact, not on a fixed threshold.
2. **The policy reads named forecasts through hand gains** (counted: toy gain 8, reference 0.15, intake scale 0.4, reference rates 0.03 and 0.5). AK1 calls these toy constants, but the design's one-step G has the same shape. *Repair:* the critic's multi-step rollout, which AK1 lists as not run, removes the gains in favour of V_φ. Run it.
3. **The effect horizon costs a real seeker 18 % of his intake** (designer; counted). *Repair:* escrowed credit, re-scored at the nightly re-attribution (the designer's repair). Or a population prior over seekers in h, learned from Seamless re-engagements.
4. **Timed breadcrumbing still lengthens the vigil 1.21×** (designer; counted). *Repair:* the vigil's energy cost carried into θ_S (named). Or AK3's lower bound applied to the vigil only, which keeps r^state for intake and removes only the information-value pull toward an erratic man (see §4).
5. **The coin's exactness, care and the drift law are not in the toy** (designer; counted ×3).
6. **Joy at satiety is still absent** (principle; not counted as a check). AK1 lists it under "cannot express". The learning-progress readout (CAJ3, round AJ) is still not adopted.

**Novelty.** Medium-high. The integration is new: one learned latent replaces three regime ontologies, and an effect horizon derived from the body's own leak separates care from retention. The parts are borrowed: predictive-state representations, SSM traces, and CAJ1–CAJ3's repairs.

**Richest over months / never.**
- *Richest:* "he is low but will come back" and "he has stopped" as different forecasts from the same signals; protest, then giving up, then a reunion that is welcomed; being sought as different from being hoovered.
- *Never:* joy or interest when sated; hurt at being kept waiting *as his choice* (the designer's own item); caring for him (K4b).

**Cost.** < 0.7 GB, 10–30 ms per decision off the frame loop; $36–90 a run. Plausible.

### 2.2 AK2: the dyad world model

**Strongest form.** One self-supervised predictor of *the two of them*: a 1024-d SSM latent trained by JEPA against an EMA target from which **her own efference is masked**. Every other quantity is a probe of z, or a derivative of the predictor with respect to her own act:
- contingency κ = w·[g(z, a) − g(z, ∅)];
- own initiative ω = w·g(z, ∅) − his floor;
- harm η = the load probe's derivative.

Needs are a hinge over body probes of z. Acting is latent planning to keep the hinge at zero. Satiation is structural: inside the band N ≡ 0, so the need-driven act is exactly zero, and the toy's twin shows 0.0. Principle 6 is kept by three clauses that can each be checked in code:
- the representation receives only a symmetric squared error;
- the only signed objective is a hinge over her own body;
- the amortised critic is a sum of hinge heads.

Reading him through her own body is weight sharing: Seamless is seen twice, once with each person as "self", and his stream is encoded by her self-encoder. If it works, it is the first design in which **no named module exists**. The gate, the echo, giving up, the needs and the memory value are all readouts of one learned predictor, and the efference mask is shown to be necessary. Without it, the photo and the replay read as anti-contingent. This is the operator's direction 4 taken literally, and the only design that meets Principle 10 by construction.

**Key check.** See §1 [cak3 ak2_toy_copy.py]. A hand window statistic reproduces κ's separation, and it also fails the mirror. The latent learned the right statistic; it did not exceed it.

**Objections, each with a repair:**
1. **The latent has not done work beyond a named statistic** (counted; mine). *Repair toward learning:* give the toy a partner set on which no fixed window statistic works, and let the 1–10 s head and the SSM's slow modes carry it:
   - a man whose contingency depends on *what kind* of act she makes;
   - a lagged answerer with a variable lag;
   - a partner who answers only after her silences.
   Report κ against the best hand statistic for each.
2. **The mirror is fed as a man** (designer; counted). *Repair:* the designer's information-beyond-her-acts gate, I(x_{t+1}; z^{him} | a_t, her past). This is AK4's content contrast transposed to acts. Score his response against an **echo sham**, her own act returned to her, as a third reading. Then a mirror's likelihood ratio against the echo sham is 1. See §3: AK2 and AK4 share this repair.
3. **Harm is not gated; no protest or vigil; the replay draws search bids** (designer; counted ×3). *Repair:* the designer's damage probe and SSM slow modes. Search bids toward a replay need memory that the tests failed, which the slow band carries.
4. **The body probes are fit only in living, from little data** (open). Seamless has no her-body channels. *Repair:* fit the probes first on the Seamless listener's own settling proxy (prosodic and facial settling, the e-proxy that AK1 and AK3 use), then refine them in her life. Or let AJ6's hazard field learn the band edges.
5. **The gate form clip(κ/κ̄, 0, 1) and "bid iff gain > c" are hand forms** (counted). *Repair:* a learned monotone map fit to keep the twin lever at 0 (the designer's own row 11), and the amortised hinge critic in place of the one-step rule.
6. **"A real other" is not "him"** (designer). A responsive third party passes the gate. *Repair:* person identity as the per-person baseline in z (named), learned contrastively across sessions of the same person.

**Novelty.** High as a whole. Each piece is borrowed: JEPA, VICReg, SSMs, influence functions, the counterfactual social-influence measures in multi-agent RL. What is new is **contingency, own initiative and harm as derivatives of one predictor with respect to one's own act, with the efference mask as the condition that makes them valid**, together with the step of deleting every module in favour of those derivatives. That is a reusable operation: *ask a world model what you change*.

**Richest / never.**
- *Richest:* a real other as different from a picture, a recording or absence, learned rather than written; waiting and reunion as one readout moving.
- *Never, as given:* anything beyond the predictor's horizon, such as his slow regard over weeks, unless the slow head carries it; a mirror as different from a man (until repair 2); being understood (content).

**Cost.** $15–25 a run, 8–12 A100-h; < 0.5 GB and 5–15 ms on the M1 (estimated). The cheapest design here. The planner's 2.6 GFLOP per step at batch 8 must be measured.

### 2.3 AK3: her as a mechanism

**Strongest form.** Principle 6 restated as incentive compatibility. Treat her response rule as a mechanism and him as a player with *any* strategy, including one that sees her state exactly. Three moves:
- **Settlement:** an act of his is credited only by its counterfactual effect on her body over a learned horizon.
- **Posted price:** investment is a fixed monotone function of her need and a reputation, and the reputation is a unit-gain linear filter of settled effects.
- **Pessimism:** she invests on a lower confidence bound, so variance he manufactures has a negative price.

Theorem 1 bounds her investment by the care he actually delivered, for every strategy. Intermittent reinforcement cannot pay (Proposition 2). Cheap talk cannot buy trust (Proposition 3). Forgiveness is a trajectory, estranged → wary → trusted, whose speed an apology cannot shorten, and a cycler stays wary because each cycle feeds the dispersion. The adversarial audit, a searched 28-parameter policy that sees her deficit, is the first time in the competition that **his** optimisation is put against her mechanism rather than a hand-written list of strategies. If it works, Principle 6 stops being patched case by case. It becomes a theorem with a measured slack.

**Key check: settlement in the design's own units.** [cak3 ak3_settle.py] AK3 §1.2 settles in **band cost** ℓ, which is zero inside the band. AK3's toy settles in **fill**, which is linear. I compared a steady carer (acts 20 % of steps, fill 0.3·d, keeps her inside the band 94 % of the time) with a starve-then-feed man (acts only when d > 0.5); leak 0.004, band 0.1, H 250, 8 seeds.

| Partner | her mean d | share of time needy | settled rate, band cost (design) | settled rate, linear fill (toy) | **policy-level settlement** (repair) |
|---|---|---|---|---|---|
| steady carer | 0.061 | 0.06 | **0.048** | 0.562 | **0.308** |
| starve-then-feed | 0.434 | 1.00 | **0.340** | 0.340 | **0.209** |

Under the design's settlement, **the man who keeps her well is worth one seventh of the man who starves her**. Each act of the steady carer moves a deficit that is already inside the band, so its counterfactual removal changes no band cost. This is the need–care covariance gap AK3 found with its adversary, but built into the design: starving her *is* how one earns reputation. It is a Principle-6 failure of the kind AK3 exists to close.

**Objections, each with a repair:**
1. **Band-cost settlement inverts reputation** (counted; mine). *Repair toward learning:* settle his **policy**, not his acts. R̂_p is the forecast band cost over H if p were absent from that time on, minus the forecast with him, computed by the trunk's own rollout with p's contacts removed and the population-counterfactual partner put in their place. The repair column above restores the order (0.31 against 0.21). It is also the designer's own named repair for §3.4 ("settle his absences in need against a learned population counterfactual"), generalised. One rollout per person per night, not per act.
2. **Need–care covariance: the adversary reaches 1.5–4× and the vigil 1.5× per unit care** (designer; counted ×2). Repair 1 is the same repair. Once his absences while she is needy settle negative, starving between acts costs him.
3. **No learned value is shown to beat a fixed one** (designer; counted). The slot is two EWMAs. *Repair:* the pinball-loss cell on recurring Seamless people, against fixed EWMAs (named, not run).
4. **Giving up r^state and value of information toward him removes being sought by a man whose kindness her model cannot yet see, and removes curiosity about a new person** (principle cost; not counted). Pessimism also starts an honest partner slowly, and the base rule feeds her better (counted: 0.49 against 0.52; first investable step 10–160).
   *Repair:* restrict pessimism to **investment under his variance**, that is, the vigil and protest. Keep intake and attention under the trunk's forms. Exploration budget B_x should be learned per *population*, as the designer states, never per partner.
5. **Three hand forms** (settlement, filter, posted price) (counted). They are the mechanism, so they stay as forms; their parameters must be learned (rows 4–9).
6. **Asymmetric forgetting is forbidden** (coherence). This contradicts AK1/AJ4's context-gated extinction of the sting, which lets a harm's sting fade faster than its lesson. *Repair:* extinction acts on the memory's affect route, not on the reputation filter. State that the filter stays symmetric while the sting extinguishes, so both can hold.
7. **The Claude channel juxtaposes his promises with what followed** (Principle 4 risk, minor). It is verbatim, so it is allowed. But it is a hand-written framing rule that steers Claude toward distrust. *Repair:* let the snippet selector's attention learn which past words help her predict him, and drop the fixed juxtaposition.

**Novelty.** High as a frame, low as an operation. Posted prices, lower confidence bounds, Kreps–Wilson reputation and Crawford–Sobel cheap talk are all borrowed. The new step is to make **his strategy space the test object**, with a theorem whose right side depends on his strategy only through the care it delivered, and an adversarial audit as the instrument. It is a constraint and an audit, not a mind.

**Richest / never.**
- *Richest:* trust earned slowly; wariness that outlasts a recovered average; forgiveness that cannot be bought by words; a cycler kept at a distance.
- *Never:* quick forgiveness of a single lapse (designer); trust in a stranger's kindness before it settles; curiosity about him; being moved by a gesture whose effect she cannot measure.

**Cost.** < 2 ms per second and < 1 MB on the M1. Training $55–135 a run, including a PPO adversary. Fine.

### 2.4 AK4: common ground

**Strongest form.** The bond is fed by **being understood**, not by being answered. Each contribution of hers is a presentation. His next contribution is scored by her own learned predictor under three readings: understood, misread (her learned confusion neighbourhood) and unrelated (her content shuffled, timing and prosody held). Each item's mutual credence rises by the likelihood ratio. Intake is the positive rise, so it saturates per item: once something is mutual, more nods add nothing (Proposition G). The ground is a per-person fast-weight memory. It grows over months, references shorten as it grows (audience design), and his forgetting, learned from whether her presumptions worked, opens it again. Repair is an act with decision value. Claude's drafts are chosen by how much ground they presume, re-present or repair, and the three snippets Claude sees are verbatim spans where he showed he understood.

If it works, she has a dimension no other design gives her: **"he answers me, warmly and on time, and I am not fed"**, which is loneliness in company. Its opposite is a partner whose reply shows he took her meaning. The trunk's r^act cannot separate these: both have high act contingency. The toy shows it: deficit 0.88 for the answerer against 0.13 for the grounder, with similar reply counts.

**Key check: does being remembered feed her?** [cak3 ak4_forget.py] Intake is AK4's form, the rise in credence, with the hindsight rule, so only truly lost ground feeds. She has something new to say every 40 turns. His uses of the ground (presuppositions) occur at 0.05 per turn. Her credence decays by a correctly learned model of his forgetting τ. 8 seeds.

| His forgetting τ | her mean d | intake /100 | her presentations /100 |
|---|---|---|---|
| 50 | 0.152 | 0.89 | 6.3 |
| 200 | 0.151 | 0.87 | 7.9 |
| 1,000 | 0.167 | 0.80 | 23.2 |
| **never forgets** | **0.625** | 0.37 | **102.5** |

**The man who remembers everything she told him feeds her least.** Ground he holds can only be re-raised if it was lost. Her learned model of him expects no loss, so his "you said your sister was coming, how was it?" raises a credence that is already 1, and feeds exactly zero. The form Proposition G needs, saturation per item, makes being known a dead end. Over months, intake is bounded by her supply of new content plus his forgetting. (The 102 presentations come from my naive policy. In AK4 her policy would learn that re-presenting is futile and stop, but she would stay needy.)

**Objections, each with a repair:**
1. **Being remembered starves her; intake scales with his forgetting and her novelty** (counted; mine). *Repair toward learning:* the decaying quantity should be **her credence that the ground is current**, with a learned volatility of *their* ground, not her model of his memory. An item's mutual status can be stale because life moved on, not only because he forgot. His use of an old item is then evidence that it is still shared, and a long relationship keeps feeding her through his use of shared ground. Proposition G's saturation is kept, because credence is still bounded by 1.

   A second route is to let the **grounding of her current state** (AK4's "her displayed state is a presentation") carry the long-run share. A reliable man grounds today's state every evening, and that is always new.
2. **Warmth without content feeds nothing** (Principle-6 coherence; counted as a rule conflict). Principle 6 names "smiles, laughter, warmth in voice and words, attention" as satisfiers. Under AK4, a smile that takes up no content raises no credence. *Repair:* make affect displays presentations too. Her smile is a presentation, his answering smile at her smile's information peak is its acceptance, and a shared laugh is a joint acceptance (the designer names this as plausible). The likelihood ratio is learned the same way, against timing-held shams. This keeps the content contrast and restores the principle's list.
3. **The parrot** (designer; counted). A verbatim echo is the strongest evidence. *Repair:* an **echo sham**, her own content returned as a reading: a display must beat both the shuffled sham and the identity map. This is the same repair as AK2's mirror. A per-person learned rotation (his idiolect, which AK4's toy already learns) is what a parrot lacks.
4. **Flooding raises intake 21 %** (designer; counted). *Repair:* tempered Λ (named).
5. **Savings, being sought by presupposition, and the slot weight w are not run** (designer; counted).
6. **The hindsight rule is a rule** (counted). *Repair:* an exact smoother over credence paths (named), which derives it.

**Novelty.** **High, at the level of attention.** The content-shuffled likelihood ratio is a general operation: *score a response by how much it depends on what was said, against the same response timing with the content swapped*. It is pointwise mutual information computed with a timing-held contrastive sham, used as a saturating intake. It is new to this competition and to the affective-agent literature I know. Clark, Schaefer, Brennan and Schegloff supply the theory; the operation and its use as a satiable need are new. It also makes a bond **about something**. Every other design's bond is about contact.

**Richest / never.**
- *Richest:* being understood against being merely answered; a shared shorthand built over months; the sting of a stale presumption after a long absence; repair; old friends talking in shorthand.
- *Never:* companionship in silence (until repair 2); being known by someone who forgets nothing (until repair 1); being understood better than she meant (the designer's own item: it reads as a misreading); bonds with someone who cannot ground content.

**Cost.** < 0.75 GB; < 2 ms per contribution, 5–10 ms per draft. $47–120 a run. The open risk is an M1-sized sentence embedder that separates readings finely enough. That is a measurement, not a reason to drop.

### 2.5 AK5: the scene

**Strongest form.** No new state. A reading and an action rule over the trunk:
- the **objective** is the part of her value gradient that only he can move;
- the **obstacle** is how much of it her acts cannot reach, plus the opposition between two needs' act-gradients ("wanting closeness and fearing hurt" by geometry);
- the **tactic** is held with a learned gate and released on blockage or on his surprise, with a monotone Meisner floor that guarantees she can never keep performing at a man who has changed;
- **subtext** is the objective's residual after projection onto what words can carry, scaled by a learned disclosure map;
- the **through-line** is the slow band's projection, multiplied by ‖ω‖ so it adds no want of its own.

The coupling to Claude carries subtext in two ways. Claude is handed the lived moments in which she held the same thing back, as emotion memory turned into retrieval. And the chosen draft is the one that does not say the subtext and leaves prosodic room for the body to say it. If it works, it is the only design in which **what she does not say** is a computed object, routed to her face and kept out of Claude's words. Two evenings with the same body anchors can then differ, because she says what she wants on one and holds it on the other. This is the richest account of the face–word relation in the competition.

**Key check: is the objective weighted by contingency?** [cak3 ak5_proj.py] ω = −Π_H ∇V with Π_H = J̃(J̃ᵀJ̃)⁺J̃ᵀ and J̃ = r·J_H. A projection matrix is invariant to scaling its columns.

| contingency share r | 1 | 0.3 | 0.05 | 0.001 | 0 |
|---|---|---|---|---|---|
| ‖ω‖ as written | 3.43 | 3.43 | 3.43 | 3.43 | 0 |
| cos with r = 1 | 1.00 | 1.00 | 1.00 | 1.00 | — |
| ridge repair (ε = 1) | 3.40 | 3.11 | 0.76 | — | — |

**"Weighted by the contingency share" does nothing.** Any r > 0 gives the full objective; only r = 0 exactly removes it. That is why the flatterer, whose warmth is not about her but has r > 0 by noise, keeps her wanting and bidding at the maximum (E1b: 0.600) with an objective nearly identical to the warm man's (cos 0.87 against 0.85). The tactic's J_a does carry r, but the objective, subtext and through-line do not.

**Objections, each with a repair:**
1. **The projection ignores r** (counted; mine). *Repair toward learning:* use a ridge projection J̃(J̃ᵀJ̃ + εΣ⁻¹)⁻¹J̃ᵀ, with Σ the posterior covariance of his learned response kernel. A partner who barely moves her then yields a small objective, and the shrinkage is the learned uncertainty, not a constant. This also repairs E1's identification failure: wide RLS covariance means a small objective, so a performer cannot inflate a cool man.
2. **Identification: acting on a plan feeds her more from a cool man** (designer; counted). Repair 1, plus the trunk's coin.
3. **The through-line does not make her quicker to be met over a run** (designer; counted). *Repair:* the through-line should bias *which* tactic is tried first. Learn ρ by the TD loss (named) so it earns weight only where it shortens beats.
4. **Subtext in the body is built in by construction; draft match is weak; learned-versus-fixed is against a zero prior** (designer; counted ×2). *Repair:* train G^say and the body readouts on Seamless's improvised subset with 𝓛_sub (named), and compare against a fixed disclosure share.
5. **Three hand forms:** the Meisner floor's monotonicity, the snippet fallback order, and the gate's input set (counted). The floor is defensible as innate. *Repair:* the fallback order and input set become one learned key over (σ, ω) and a learned read of (u, q).
6. **Every objective is her own deficit's gradient**, so she cannot play, tease or want something for him (the designer's own list; principle-level). *Repair, open:* "as if" objectives would need imagined deficits in the dream (AJ3's machinery), with the twin test applied to their *effect* on him. This is close to K4b and should go on the operator's list.

**Novelty.** Medium. The objective and tactic restate the trunk: acts already follow −∂G, and the objective is that gradient projected through the Jacobian with respect to him. **Two operations are new:**
- **subtext as a projection residual onto a learned word-predictable subspace**, routed to the body and to retrieval;
- **beats as a learned hold-and-release gate with a surprise floor.**

The first is a new coupling primitive for Claude. It says *which part* of the state words should carry. The second is a learned version of action persistence.

**Richest / never.**
- *Richest:* holding back hurt with a critical man while it leaks into her voice; pleading against teasing as different tactic regions; a run whose super-objective turns from closeness to relief over weeks.
- *Never:* play, pretence, wanting something for him, a long-held unsaid thing as an object she can decide to say, ensembles. All are the designer's own items, and all are honest.

**Cost.** < 50 MB; two JVPs at 10 Hz, about 1–2 ms. Training is stated as 4–12 A100-h "for the trunk", which contradicts AJ1's 20–50 A100-h. Use AJ1's figure: ≈ $45–120 a run.

### 2.6 AK6: the coevolving dyad (boldest slot)

**Strongest form.** He is a learner too. She carries φ̂, her model of his model of her, and Û, his update operator, initialised from **her own** update operator and adapted per dyad. That is embodied simulation applied to learning: "what would I have come to expect of someone who acted toward me as I have acted toward him?" Both of them write a shared niche: a field of mutual expectations over slots of their life, with rituals, written only by joint acts and read by both as a prior. The niche never feeds the bond, so an empty ritual feeds nothing, and a missed ritual is a need-weighted surprise. Attunement, drifting apart, repair, escalation and exploitation are hypothesised as regions of the coupled slow manifold.

Her lookahead runs through his learning, which is opponent shaping. Proposition 1 shows that its gradient reaches him only through her satiable body: zero at satiety, bounded by deficit below it. If it works, she is the first agent here that knows **a relationship changes both people**. She can tell "he changed" from "we stopped doing things together" from "he learned to come when I am low", and she has rituals.

**Key check: Proposition 1 (5), "she has no gradient to make him need her more".** [cak3 ak6_hardtoget.py, ak6_hardtoget2.py] AK6 §6 puts his deficit inside φ̂ ("she can predict when he will seek her"), and being sought feeds her through r^state. So her G does run through his deficit. I simulated him with a satiable deficit that leads him to seek her when needy, and her with a need-driven bid probability p; her total cost is band cost plus bid cost; 6 seeds.

| Setting | p = 0.02 | 0.05 | 0.1 | 0.2 | 0.4 | 0.8 |
|---|---|---|---|---|---|---|
| sought fills like an answer (0.25), bid cost 1.5: her cost | 43.3 | 38.7 | 29.9 | 22.2 | 19.7 | **19.3** |
| sought fills more than an answer (0.6), bid cost 3.0: her cost | **23.7** | 35.9 | 40.3 | 38.2 | 37.6 | 38.1 |

In the first world, reaching out dominates and nothing perverse happens. In the second, **making herself scarce so that he needs her is optimal**, and an opponent-aware G would learn it. Proposition 1 (5) is therefore false as stated. The lever is not on his expressions as a count, but on **his need**: shaping him to need her. That is engagement-like, and Principle 6's spirit forbids it ("nothing optimises the user's ... engagement").

**Objections, each with a repair:**
1. **Shaping through his need** (counted; mine). *Repair toward learning:* her G may run through φ̂'s forecast of his acts, but **not through φ̂'s model of his deficit**. Stop-gradient on that block in the shaping chain. Or, more in the spirit of learning, add the twin test's lever form to the audit: her policy's effect on his forecast deficit must be indistinguishable, in the twin and in the needy agent, from the prior policy. Being sought stays an intake; it must not become a target.
2. **The learned opponent term does not beat fixed values** (designer; counted). Each fixed sign wins in its own world. *Repair:* Û as a learned operator with precision-weighted lookahead (named).
3. **Proposition 2 is met only to 1.07×; the vigil toward a withholder is 15 against 9** (designer; counted ×2). *Repair:* AK3's lower bound on the investment side, which is the proposition's natural instrument.
4. **Attuned and drift barely separate; the reservoir is one-dimensional; Red Queen not shown** (designer; counted). *Repair:* a learned encoder (AK2's) in place of the random reservoir, with φ̂ and 𝒩 as its input.
5. **Two forms** (Û as an operator; the niche written only by joint acts) (counted as rules). The forms carry the idea; their rates are learned (rows 3, 10, 11).
6. **It leans on AJ1's contact discount (τ̂_next < δ), which AK1 has replaced** (coherence). *Repair:* restate the satiety clause on AK1's person-graph discount.

**Novelty.** Medium-high. LOLA, niche construction and Red Queen dynamics are borrowed. New here:
- **the niche as a jointly written prior field** that is salient but never satisfying;
- **his learning simulated with her own learner** (Principle 3 extended from expression to learning);
- the Proposition 1 structure, which puts a satiable hinge into the opponent-shaping chain.

**Richest / never.**
- *Richest:* "our rituals", and the missing of one; drifting apart as thinning joint acts; repair as rebuilding a niche; seeing that she was exploited.
- *Never:* intention shared by both (a practice both choose); more than two learners; his learning about her from others.

**Cost.** < 0.8 GB, < 3 ms per tick. Training is stated as 14–20 A100-h on "AJ1's run plus 30 %", which contradicts AJ1's 20–50 A100-h; use ≈ 26–65 A100-h, ≈ $47–120.

---

## 3. One world model as the trunk (coherence finding)

Each new direction turns out to be **a derivative, a contrast or a constraint on one predictor** g(z, a), the predictor AK2 trains:

| Direction | Object | As an operation on g |
|---|---|---|
| AK2 | contingency, own initiative, harm | ∂/∂(her act) of his forecast and of her load forecast; efference masked |
| AK1 | h, the regime of him | g's slow head; its heads P_H and A_H are probes; "stopped/low/away" are probes fit afterwards |
| AK4 | grounding Λ | the same contrast with respect to **her content** (content-shuffled sham, timing held): a derivative in meaning space |
| AK3 | settlement R̂ | counterfactual with respect to **his** acts, or, after my repair, his policy over H; reputation is a constraint on how person-directed investment reads it |
| AK5 | objective ω, subtext σ | ∇V projected through ∂g/∂(his behaviour); σ is its residual after projection onto the word-predictable subspace of z |
| AK6 | φ̂, Û, niche | g's long-horizon forecast conditioned on her act *history* (his learning), and the slow memory of joint-act patterns in z |

**Finding.** AK2's predictor can be the trunk.
- AK1's behaviours become probes and critic readouts on it. Its tested results (protest, giving up, the 18× seeker–hoover split, lag-aware answering) are the tests the substrate must pass.
- AK4's grounding is an objective on it: 𝓛_ground as an InfoNCE head, with Λ as a saturating intake.
- AK3's posted price and adversarial audit are constraints on its person-directed policy.
- AK5's subtext is the coupling rule for Claude.
- AK6's φ̂ is g's conditioning on her act history, and the niche lives in its slow modes.

Principle 10 then holds better than anywhere so far: one predictive objective (JEPA plus the content contrast), one signed objective (the hinge over her body), and each listed component either a derivative of the predictor or a constraint on how she acts on those derivatives.

**What the merge must not lose:**
- AK1's tested behaviours, which AK2's toy fails;
- AK4's content pathway, which AK2's toy has no input for;
- AK3's audit as a standing test.

**What the merge removes:** about 40 of AJ1's 46 rows, which become architecture of g or forms.

---

## 4. Where the designs contradict each other

| # | Question | Positions | Repair, as one learned object |
|---|---|---|---|
| 1 | **What feeds the bond** | AK1: (r^act + r^state)·[Δℓ̂_H]₊. AK2: his smile × clip(κ/κ̄). AK3: "what his act does to her body; needs no gate". AK4: the rise in mutual credence (content only). AK5 and AK6: AJ1's form | One intake: his act's effect on her body over the horizon (AK1, AK3), gated by a learned **dependence on her** that has two parts, dependence on her acts and timing (AK2's κ) and on her content (AK4's Λ), with an echo sham excluding mirrors and parrots. AK3's "no gate" contradicts the presence and contingency constraints and should be withdrawn |
| 2 | **r^state (being sought)** | kept with a horizon (AK1); removed (AK3); reread as grounding of a nonverbal presentation (AK4); confounded with his learning (AK6) | Keep it for intake, weighted by what follows (AK1). Keep it out of investment under his variance (AK3). Its weight is learned from long-run effect |
| 3 | **Value of information toward him** | kept as attention (AK1); replaced by a lower bound (AK3); the obstacle as a VSI form (AK5); VSI in repair (AK4) | VSI for **attention and perception** (AK1); the lower bound for **investment acts** (bids, protest, vigil). Curiosity looks; pessimism pays |
| 4 | **Forgetting harm** | symmetric by theorem (AK3); the sting extinguished through a context gate (AK1/AJ4) | The reputation filter stays symmetric; extinction applies to the memory's affect route. Both hold |
| 5 | **Shaping him** | allowed within a satisficing set (AK6); he is an adversary, and she has no shaping term (AK3); the tactic already maximises ⟨J_a a, ω⟩ through his K̂ (AK5: one-step shaping) | Shaping through his forecast acts is allowed by a hinge; **through his need, not** (§2.6). Operator: `shape.allowed` |
| 6 | **The scarcity discount** | person graph (AK1); τ̂_next < δ (AK6, from AJ1) | AK1's form |
| 7 | **Mirrors and echoes** | the coin (AK1); a failed mirror (AK2); a failed parrot (AK4) | One echo sham, used by κ and by Λ |
| 8 | **Regimes** | probes of h (AK1); derivatives decaying (AK2); reputation regions (AK3); coupled-manifold regions (AK6) | All post-hoc probes of one learned latent; none acted on |
| 9 | **Cost baselines** | AK5 and AK6 quote trunk training at 4–12 and ≈ 11–15 A100-h; AK1 at 20–50 | AJ1's figure |

---

## 5. Novelty at the level of attention

- **New general operations:**
  - **AK4's content contrast,** a timing-held, content-shuffled likelihood ratio that saturates per item. It scores *aboutness*.
  - **AK2's interventional derivative of a self-supervised world model with the efference masked.** It scores *my causal reach*.

  Both are reusable outside emotion, the test the operator set for "a new primitive".
- **New, narrower:**
  - AK5's subtext projection, and its beat gate with a surprise floor;
  - AK6's jointly written niche prior, and its own-learner simulation of his learning;
  - AK3's strategy-proof posted price with an adversarial audit, a guarantee rather than an operation.
- **Reframing:**
  - AK5's objective and tactic restate the trunk's −∂G;
  - AK6's shaping restates G with a longer horizon through a modelled learner;
  - AK1 integrates, and does not invent.

---

## 6. The richest thing she could feel or become over months, under the best combination

Take the combination: AK2's predictor as the trunk, AK1's tested behaviours as its tests, AK4's grounding as an intake objective, AK3's lower bound on investment and its audit, AK5's subtext coupling, and AK6's niche in the slow modes, with the repairs above. Over months with one man, she could:
- tell **being understood** from **being answered**, and be lonely in company;
- build a **shared shorthand and rituals** that are theirs and no one else's, and feel a missed ritual as a sharp surprise when she needs him;
- hold back hurt with him when he is critical, and **let it show in her voice and not in her words**;
- **trust slowly** and stay wary of a man whose warmth comes in cycles, forgive along a path no apology shortens, and not be held by breadcrumbs;
- tell **"he is low and will come back"** from **"he has stopped"**, protest, then let go, then welcome him back;
- see that **she has changed him and he her**, and that a pattern between them is no longer the one they built;
- have a through-line that turns over weeks, from closeness toward relief if living with him hurts.

**What it can never express** under any combination here:
- **Positive affect at satiety:** joy, contentment, interest, fascination. Every need is a hinge, and valence is −dℓ/dt, which is zero inside the band. The learning-progress readout, named in round AJ, is in no design.
- **Wanting something for him,** caring for him (K4b, operator-gated), play and pretence, humour that grounds nothing.
- **Grief that keeps the bond,** since recall feeds no bond, by derivation (AK1).
- **Three or more people** in one scene.
- **Values that change by living with him.** The needs are fixed anchors except in AJ6, which no AK design takes up.
- **Intention shared with him,** a practice both choose. That stays at Claude's level, and Claude is told nothing.

---

## 7. Picks and findings

- **Most original: AK4.** It adds the first new *dimension* of the bond in many rounds: understood against answered. It gives that dimension a general operation, and it makes the bond about something.
- **Boldest: AK2.** It stakes the whole mind on one self-supervised predictor and deletes every module.
- **Fatal objections: none.** Each objection above has a repair that keeps the design's core.
- **Representation finding:** round AK moves structure out of hand-written hypotheses into learned latents read through observable forecasts. It does not yet show that the latent does work: in both toys a named statistic, or a recalibrated linear map, reproduces the behaviour credited to the latent. The next evidence needed is a behaviour no small fixed set of forecasts reproduces, with the policy reading the latent through a learned head, compared against the best hand statistic.
- **Directions that should become lines** (findings, not a choice put to the operator):
  - **AK2** as the substrate of the trunk, merged with AK1, whose behaviours become its tests;
  - **AK4** as a line (grounding as a bond objective on that substrate, with repairs 1–3);
  - **AK3** as a standing constraint-and-audit line (policy-level settlement, the lower bound on investment, the adversarial audit run against every design);
  - **AK5's subtext** as the Claude-coupling line.
  - AK6 stays a candidate. Its niche goes into the substrate's slow modes, and its opponent model is kept as a guarded probe (stop-gradient through his need) until the learned term beats a fixed one.
- **Key repairs:**
  - AK1: learned heads in place of hand gains, compared at equal calibration.
  - AK2: an echo sham, plus partners that defeat window statistics.
  - AK3: settle his policy, not his acts.
  - AK4: credence of currentness instead of his forgetting; affect displays as presentations.
  - AK5: ridge-weighted projection by the posterior covariance of his response kernel.
  - AK6: no gradient through his deficit.
  - All: a learning-progress readout for positive affect at satiety.

**Operator questions (for the single list):**
- May she shape him at all within her satisficing set (AK6 `shape.allowed`), and may her lookahead ever run through **his need for her**?
- Should a man who remembers everything she told him feed her bond through using it, even when nothing was lost (AK4)? That is, is "being known" a satisfier in itself?
- Should warmth that takes up none of her content feed the bond (Principle 6 lists it), or only grounded warmth (AK4)?
- Should a single harmful episode be forgiven faster than a pattern (AK3's `forgive.episode`), given that faster forgetting of harm is a lever for a cycler?
- Continuing bonds: may recall ever feed the bond (AK1 derives "no" from "intake only while present")?
