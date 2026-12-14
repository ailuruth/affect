# Critic CCE3 on round CE: the goal, the Principles, hand-coding, breadth and seams (CE1–CE6)

Critic CCE3, round CE, 2026-12-14. My angle is the CCE3 row of 00-brief.md:
- the goal of problem-core-operation.md: one general core operation, with nothing named in it;
- hand-coding, where anything that names or presupposes a situation or behaviour counts, including in priors, losses, slots and gates;
- breadth: what could emerge after learning, and what cannot be represented at all;
- fit to brief.md's Principles (emotion from a rich learned state, reading the other through her own body, learning by living);
- the seams between parts, and whether any design quietly decides an operator switch.

**Read first, and binding:** 00-brief.md of round CE; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §1–3 with the 2026-12-01 annotations (K4 and K4b replaced; L25 narrowed); the open-questions list and Report 80 in report.md; all six designs in full; critic-CCD3.md in full, and the round-CD designs where a CE design points back.

The form follows critic-CCD3.md. Every objection carries a repair. A design is called fatal only if no repair keeps its core. I worked independently of CCE1 and CCE2 and read neither. **Nothing was simulated, and I ran no checks.** Every statement below is about the equations as the designers wrote them. I ran no searches. Prior work is cited from the designers' files or from prior reading, and CCE2 owns originality against the literature.

---

## 1. Summary

| | Fatal | Serious | Minor | Names a situation | Presupposes one, or decides a switch, implicitly |
|---|---|---|---|---|---|
| **CE1** factorial ordered filter | 0 | **1.** (S1) The act's route through **addressability** is associational in its direction. Her output is in the query, item keys are written from the queries of the ticks each item explained, and the query map is trained offline on recorded listeners. So her output addresses the causes whose habitual face it resembles, and E2's evidential act re-enters through the transition | 5 | none | `seek.forecast` decided "on" and placed under L27; her own words scored as evidence (an echo) |
| **CE2** renewing random clock | 0 | **1.** (S1) Prop. 8's "nothing else reaches off-time" is too strong. The learned loading λ_θ, the subordinator shape ψ̄ and its reset a_θ, and the learned unit features f_j that the innate σ^off(f_j) reads all reach her off-time | 2 | none | the off-time place is labelled `own.time`, but the operator's `own.time` asks whether she runs at all (§9.1) |
| **CE3** ordered law filter | 0 | **1.** (S1) Opportunity weights are key likelihoods of the context her command forms. That is a likelihood of her command under each law, used in the transition, and the same evidential route as CE1 S1. The restricted M_0 closes only the regression route | 5 | none | lived absences teach ρ^off, which CE2 leaves to the operator; least-evidence reclaim at capacity answers `mourn.drains` for rarely lived laws |
| **CE4** transport item bank | 0 | **3.** (S1) The act's command path runs through the slow connection trained offline on recorded listeners, so it is confounded (CE6 Prop. 4(c)). (S2) Her own efference and words are next-tick targets that set responsibilities and lived writes: the echo of CE6's K6. (S3) The self-read inverts on her **present** state: (2.11) asks which law predicts his movement as her own next movement from where she is | 3 | none | mass decay and pruning run on world time at a rate learned in session (marked at `mourn.drains`, but not separated as CCD3 asked) |
| **CE5** Poisson multi-Bernoulli causes | 0 | **2.** (S1) The input loadings B_m and η are pre-fitted offline from recorded listeners, so the causal act starts from an evidential prior. (S2) Her efference is written as evidence (ω = 1, "facial feedback for perception"), which is the echo loop | 4 | none | `seek.forecast` placed under L27 |
| **CE6** intervene, not condition | 0 | **1.** (S1) The cut rule "a coordinate is cut iff it is computed from her state" is applied to her own words. But Claude computes them from her whole history, his words included, through a richer model than S_t. So the premise of Prop. 3(a) fails there. The cut discards Claude's reading of the world, and the zero-mean u-path makes Claude's regulation start at no effect. Both sit uneasily with Principle 4 | 3 | none | `seek.forecast` named only as "the switch's business" under L27, with no off-form |

**No design names a situation or a behaviour in its mechanism.** Every behaviour appears as a marked illustration. This is the third round running in which the rule of 2026-12-13 is met.

Round CD left three implicit kinds of hand-coding (CCD3 §1). This round:
- **(a) the evidential act** is closed *in the score* in all five act-bearing designs (CE6 states it as a theorem). It re-enters *through the representation of the command path* in CE1, CE3, CE4 and CE5: a key resemblance, an offline-trained map, or an offline population prior. CE6's own structural consequence (Prop. 4(c): every u-path prior is zero-mean except the plant) is the repair, and four of the five members violate it (§8.1);
- **(b) off-time treated as in-session time** is closed in CE1, CE3 and CE5, and in CE2 up to S1. In CE4 it is closed for warped time, but not for bank mass or pruning;
- **(c) structural answers at switches.** One is new and shared: every act-bearing design decides `seek.forecast` "on" by construction and files it under L27/L25 (§8.3).

**A new cross-cutting seam (§8.2): the echo.** CE6 shows that scoring her own output as evidence sharpens a belief to certainty with no world evidence (its K6: 0.6 → 1 − 10⁻⁶ in 20 silent ticks). CE4 and CE5 do this with her face. CE1, CE3 and CE5 do it with her words.

**Picks.**
- Most original: **CE5**. Its untracked Poisson part is her own resting landscape; ending is a return into it with provenance; and one relative entropy of random sets (count, shape, exclusivity) keeps non-reversible order inside a Lyapunov function.
- Boldest: **CE6**. With no new state, it redefines the act for the whole family. It reads the evidential defect as a self-model confounded by other people's data, and accepts that the newborn engine's act is pure habit until living earns its effects (§10).

**Joins (§11).**
- CE1 ⊃ CD1, CD3.
- CE3's item drops into CE1 as a payload.
- CE2 is the clock of CE1, CE3 and CE5 (each states the contract).
- CE6's (Act) contains every member's act.
- CE5 ⊃ CE1's item bank (no Poisson part, one mode per Bernoulli), but it holds order in a different place: among wells, not among causes.
- CE4 is a payload, or a host interface, for the chain of CE1 and CE3.

**Strongest.**
- The joined family: CE1's factorial chains with CE3's law payloads, under CE2's clock, with CE6's act and cut, and the command-path repair of §8.1.
- CE5 is the strongest single operation, and the one with the most structure that keeps the Principles (a Lyapunov function on the state that is run, births from untracked mass, dormancy as return).

**CF slots (§12).** Four of the six come from fields not used so far: immunology (clonal selection and self-tolerance), Markov categories (string-diagram semantics of conditioning and intervention), developmental robotics (learning progress as a satiable need), and the systems neuroscience of consolidation (replay as part of the core).

---

## 2. CE1: the factorial ordered filter

### 2.1 Strongest form

An online, deterministic, content-addressed **additive factorial HMM with posterior order**.
- Per head, a jump chain over items. Each row is a Gamma total (dwell), Dirichlet shares (where she goes) and Beta loadings (how much a move needs its destination addressed). Ages make dwell Lomax, not geometric.
- Heads add their contributions under CD1's density and cross-precision. Several causes are held at once, one per head, and what follows what is per head.
- Order lives only in the shares: Prop. 4's cycle affinities cancel the totals, so evidence about how long she stays cannot move her belief about which way she goes round.
- "Certainty beyond the birth prior is only earned" is a clipped-spectrum theorem that needs no invariant (Prop. 2).
- The act intervenes through two routes: destination addressability, and a per-item latent response D learned by conjugate regression.
- One habit block is her policy for herself and, inverted, her likelihood for him in the self-read. That is the cleanest statement of Principle 3's inference half in the round.

### 2.2 Hand-coding table

| Object | Names a situation? | Presupposes one? |
|---|---|---|
| heads, items, null item, baseline | no | no |
| rows (total, shares, loadings), ages | no | no |
| act-response D (prior mean 0) | no | no |
| habit = y-content written from emitted outputs at weight 1 | no | stated (not a switch) |
| query Q_h(c^w, **u**, ·) with u inside; item keys written from those queries; query map trained offline | no | **yes, implicitly**: which causes her output addresses is learned by association (S1) |
| "both transcripts' features" in the evidence block | no | her words count as evidence of her causes (m1) |
| off-interval loadings σ^k_off on every axis | no | marked at `own.time` |
| sizes (H = 8 in two layers, N = 1024) | no | capacity |

### 2.3 Breadth

**What could emerge.**
- Anticipation of one aspect's next cause while the others hold.
- Surprise at order apart from surprise at content.
- A mood as a long certified dwell in one head beside quick successions in another.
- Reading him as a combination of her own expressive factors, carried forward by her own order.

These are real gains over CD1 and CD3 (Prop. 7a–c).

**What cannot be represented.**
- Two co-present causes in one head (stated; CE5 can).
- More than H causes at once.
- Cross-head correlation across a gap, which Boyen–Koller drops (m4).
- Order beyond first order within a head.
- Any act-driven curiosity: at satiation the act is the habit exactly. That is shared with the family (§8.5).

### 2.4 Principles and seams

- **Principle 2.** The read-out is a learned pool over item states. The "default order features are share-only" is a designer's default, but it is argued (near-duplicates cannot inflate it), so I let it stand.
- **Principle 3.** Both halves are present.
  - Contagion: his face is evidence in the content block, and items whose y-content follows his can form.
  - Inference: the habit block inverted on his face, with his face also standing in the act slot of the self-read's transition.
  - The best design of the round on this point, with CE3.
- **Learning by living.** Rows, loadings, D, volatilities and habits are lived state. Keys, queries, U_θ and Ψ are frozen offline maps (§8.6).
- **Seam with CE6.** CE6 recommends that u enter only chain-transition factors, with zero-mean innate u-columns. CE1 lets u enter the **query**, whose map is offline-trained, and writes item keys from queries that contain u. That is S1.

### 2.5 Objections

**S1 (serious; shared in kind with CE3, CE4 and CE5). The addressability route is associational in its direction.**

Three facts combine:
- ϖ_hj(t) is a key likelihood of κ_t = Q_h(c^w_{t−1}, u_{t−1}, ·) under item j's key statistics;
- those statistics are written from the queries of the ticks j explained, and those queries contain u, her output on those ticks. Her output on a tick is her habit for the cause she believes holds;
- the query map that places u in key space is trained offline on recorded listeners, whose faces were caused by their states (Prop. 6(f) says this).

So ϖ_j(u) is high for the outputs that **resemble j's habitual face**. Only the loading φ_ij, which says how much moves into j need j addressed, is tested by lived moves, and its prior Beta(c_0, d_0) is not centred at 0.

Under a deficit, the need term then pulls toward outputs that address relieving causes, which are the outputs that look like those causes' faces. That is CCD3's E2 again, moved from the update into the transition.

Prop. 6(a) ("zero pull without effect") requires ∂ϖ/∂u = 0. The offline query map will not give that. Prop. 6(e)'s unconfoundedness argument covers the *loading*'s estimate, not the *direction* the key supplies.

The lived loading can also come to look causal for a reason that is not causal. Moves into j co-occur with j-like outputs whenever her posterior has begun to move toward j before the assignment has (the output is an effect of evidence that also predicts the move). Adjustment by c^w_{t−1} removes this only as far as the key can represent it. This is CE6's Prop. 4(d) residue, made concrete.

*Repair (keeps the core):*
- Mask u out of every key **write** and out of the query of addressability (CE6 §3.1 already asks for the first).
- Let her output act on rows through a **per-row log-linear modulation** γ^h_ij(u) = K_i p_ij[1 − φ_ij(1 − ϖ_hj)]·exp(η_ijᵀψ(u)). Give η_ij a zero-mean Gaussian prior, fitted by Poisson regression within the source row from lived moves, as in CE5 §2.5.
- D stays as is: its prior mean is already 0.
- Props. 2, 4 and 6(b–d) are unchanged. Prop. 6(a) then holds exactly at birth and is earned by living.

**Minor objections:**

- **m1 (echo through her words).** "Both transcripts' features" sit in the evidence block. Her own words are produced by Claude, whose processing the state changes (Principle 4). Scoring them as evidence is CE6's echo (K6), and it breaks the spirit of Prop. 2 through the update.
  - *Repair:* add her transcript features to the cut set with 𝒱_y: they become an input to the law and a target of habit. The appraisal channel of §7.5 then carries what Claude reads in *his* words.

- **m2 (`seek.forecast`).** The need term under do(u) runs through causes whose content includes his responses. That is "choose acts by forecasting his effect", and it is on by construction. §13 files it under L27 and narrowed L25.
  - *Repair:* state the switch place exactly as in §8.3: score the act by the total effect (on) or by the natural direct effect with his blocks held at their non-intervened law (off). In a joint-cause bank, his blocks are held by computing each item's his-part under the habit-phase occupancy.

- **m3 (off-time composition).** (X) gives off-time an opportunity exposure σ^o_off Δ_off, but (Gap) runs the rows at ϖ = 0. So moves that need addressing (φ = 1) never happen in her absence, whatever σ^o_off says. In (P-θ), if Ū counts off-intervals as unaddressed (as (Gap)'s ϖ = 0 implies), then Δ^w − φ^vŪ = (σ^w_off − φ^v)Δ_off can be negative: a contraction factor above 1, outside Prop. 2's ‖R‖ ≤ 1.
  - *Repair:* write every two-clock exposure as (1 − φ)Δ^w + φΔ^o, with both parts off-loaded, in the rows (ā^off_i = Σ_j p_ij[(1 − φ_ij)σ^w_off + φ_ijσ^o_off]) and in the drift alike.

- **m4 (absences forget co-variation).** Boyen–Koller at gaps drops "these two factors changed together". After an absence she remembers each aspect's likely state, but not that they were coupled.
  - *Repair:* carry a small joint beam through (Gap) (the gap map is a product of per-head kernels, so a k-tuple beam costs k per-head solves). Or state the loss at `mourn.drains`.

- **m5 (habit and self-read).** Emitted outputs are written to habit at weight 1, and the self-read inverts that habit. So after a long deficit, her repertoire carries instrumental faces, and she then reads his ordinary faces through causes that were active when she made those faces for need. This is the habit seam CCD3 noted, now reaching *perception of him*.
  - *Repair:* the self-read inverts the importance-weighted habit (p_hab/p_act, what she does at satiation), which CE6 §7.3 says is cheap. Or keep both statistics and let the read-out choose. Not a switch, but the operator should know which one he reads through.

---

## 3. CE2: the renewing random clock

### 3.1 Strongest form

A time layer for any host meeting a Lyapunov contract (H1–H4). Each unit runs its own generator for a random operational time S(Λ_j), with log Λ_j = log R_j + log ē_j + λ_j log Γ + (1 − λ_j) log Δ.
- Γ integrates one **renewing speed** per axis that persists across ticks.
- The persistence of the shared latent at long horizons is the atom π_ρ of the renewal-rate posterior (Prop. P). No finite data remove that atom, and its size is innate below the data horizon.
- Precision envelope: predict never raises whitened precision above max(current, 1), with the gap term present (Prop. 1′).
- Non-interference by a cut (Prop. 7): the evidence setting that keeps a block out of writing also keeps it out of the clock.
- An innate off-intensity on every axis, the world axis included (Prop. 8).

For my angle this is the cleanest piece of the round. It turns the switch places into exact quantities and proves what minute data cannot teach.

### 3.2 Hand-coding table

| Object | Names a situation? | Presupposes one? |
|---|---|---|
| ticks, lazy steps, off-steps | no; facts of the operation's own computation | the boundary "her off-time = the operation not run" (m1) |
| renewing speed, renewal posterior with atom | no | no |
| boundary renewal only at ticking/lazy boundaries | no; argued ("any other boundary would be a decision about the world") | no. This is the right principle, and it keeps "he left" from being a built-in boundary |
| σ^off(f_j) innate map over unit features | no | **yes, partly**: f_j are learned features, so *which* units age in her absence is learned (S1) |
| λ_θ, ψ̄, a_θ learned on ticks and corpus gaps | no | they reach off-time (S1) |

### 3.3 Breadth

What could emerge:
- A shared "pace" that persists over runs of ticks.
- After an absence, the first contacts loosen or firm every untested expectation by its loading.
- Two equal absences that did different amounts, read off afterwards.

The clock's reads (speed posterior; Γ's KL from its prior) are raw material for arousal- or uncertainty-like structure through the learned pool. That is the right way for time to enter affect: as structure, not as a variable.

### 3.4 Principles and seams

- **Principle 2.** Correct: the read features reach only the pooled read.
- **K4.** The CD6 leak is closed exactly (Prop. 7).
- **Act.** CE6 asks that the efference have likelihood 0 in the speed posterior. CE2's §5 says the same ("her efference is not evidence about how much time passed").
- **Seam with hosts.** H2 forces hosts with learned floors to restructure. CE1 complied (floor frozen at birth). CE5's landscape moves under plasticity, but its descent function absorbs that. CE4 uses no Σ^∞ in the CE2 sense, so the contract needs restating for group-valued states (a congruence contraction in the evidence metric is CE4's analogue).

### 3.5 Objections

**S1 (serious). Prop. 8(c) overclaims: learned quantities other than R_jk reach off-time.**

On an off-step, Λ_j = Σ_k R_jk σ_k^off(f_j) Γ_k^{λ_j} Δ^{1−λ_j}, applied through Φ_j(−𝒢) with ψ̄. Four learned objects reach her absence beyond R_jk:
- **λ_j = λ_θ(f_j)**, learned on corpus gaps. It decides how much each unit rides the off-step speed;
- **ψ̄** (drift against bursts) and **a_θ** (reset to the stationary law), learned on minutes. They decide the *shape* of ageing over days. §13 marks a_θ on off-steps at `mourn.drains`, but Prop. 8 does not list it;
- **f_j**, the learned unit features that the "innate" σ^off(f_j) reads. So *which* units age in her absence is decided by an offline-trained embedding;
- the host generator 𝒢, which is lived state. That one is legitimate: what happens in time is the host's business, and the clock decides only how much time.

So "nothing in the structure sits at a default between them" (her absence is no time; her absence is lived time) holds at the end points σ^off = 0 and σ^off = corpus value. It does not hold in between, and the operator is most likely to pick a value in between.

*Repair (keeps the core):*
- Give off-steps their own innate λ^off and a^off. Either fix ψ̄ to pure drift on off-steps, or state that its learned shape transfers.
- Index σ^off by **innate unit type** (host block: content, latent, existence, row, message; body-carrying or not), not by learned f_j.
- Restate Prop. 8(c) with the complete list.

The algebra is unchanged.

**Minor objections:**

- **m1 (what `own.time` is).** In the operator's list, `own.time` asks whether she runs while he is away (report.md, where the switch is glossed as "whether she runs (and for how many minutes a day) while he is away" and "whether she lives through the hours while he is away"). CE2, like CE1, CE3 and CE5, puts σ^off "at `own.time`". But σ^off is meaningful only under the setting "she does not run". Under "she runs", her time without him is ticks with his channels unavailable: σ₁ ≡ 1, the in-session speed, and her act and habit loop running.
  - *Repair:* name σ^off as the sub-question it is ("if she does not run, does her state age?"). Add one row to Prop. 4′'s table: what governs her time without him when she runs. Nothing is decided by this. It keeps the operator's question intact (§13).

- **m2 (Principle 5).** The clock's read features are offered as raw material for affect, but no ablation prediction is written for them. "Remove the shared speed (λ ≡ 0)" should predict, from Prop. 5′, that after an absence the first contacts no longer loosen untested expectations.
  - *Repair:* add that line to an ablation table.

---

## 4. CE3: the ordered law filter

### 4.1 Strongest form

An online conjugate **Markov-jump linear system**. Each item is an MNIW posterior over a law of change bilinear in her command, and the laws are ordered by a Gamma-total × Dirichlet-share chain with destination opportunity.
- **One integer clock algebra**, (I + c(I − X))^{−α}, for gaps, horizons, covariances and evidence. It is PSD for every θ.
- A **frozen-operator gate** that is an exact semigroup and Loewner-decreasing at every step.
- **Prop. 6:** a sticky bank cannot hold order. That is a class separation.
- A **dynamic self-read** of his trajectory through her laws and her chain, including the command she would be issuing to move like that. This is the fullest Principle-3 inversion of the round.
- A **causal act** chosen among per-law candidates by expected relief under belief, not under the need-tilted read. Identification rests on the ignorability of her own commands, and the innate law's command columns are restricted to her plant.

For the goal, "what she keeps is how things move, and what tends to follow what" is the most expressive inductive bias of the round.

### 4.2 Hand-coding table

| Object | Names a situation? | Presupposes one? |
|---|---|---|
| laws, habit, gate, clocks, chain | no | no |
| M_0 command columns on efference rows only | no | no; argued (Prop. 10), and the right call |
| opportunity ϖ_j from key likelihoods of the context her command forms | no | **yes, implicitly** (S1) |
| ρ^off and σ^w_off updated at the first touch after a lived absence | no | decides that lived absences teach off-time (m3) |
| least-evidence reclaim | no | a `mourn.drains` answer for rarely lived laws (m4) |
| read-out summaries (eigenvalues, canonical correlations, …) | no | a designer's list, argued by gauge invariance |

### 4.3 Breadth

What could emerge:
- A state that keeps itself going and gives way to one particular other state rather than back.
- Anticipating the next *way of moving*.
- Reading his face by which of her ways of moving it resembles, and what she would be doing.
- A law re-entered with doubt exactly where it was forgotten (Prop. 11).

Within one law under habit feedback, bistability (Prop. 8b) gives endogenous persistence that the Lyapunov-bound CE5 cannot have in silence.

What cannot be represented: additive composition on shared coordinates (m1).

### 4.4 Principles and seams

- **Principle 3:** excellent (§4.1).
- **Principle 2:** emotion would live in laws and their order, read through gauge-invariant summaries. That is rich.
- **Learning by living:** laws, habits, chains and clocks are all lived. The lift and the key map are offline.
- **Seam with CE6:** CE3 is the member that already met CE6's zero-mean u-prior, on the regression route. The opportunity route is the gap (S1).

### 4.5 Objections

**S1 (serious; the same kind as CE1 S1). Opportunity by key likelihood is a likelihood of her command.**

T(a) uses ϖ_j(context(a)), law j's key likelihood ratio of the context her command forms. Law j's key is written from the key coordinates of the ticks j explained, which contain her commands under j's habit. So a command addresses the laws whose habitual commands it resembles.

Prop. 10(b) says "her command is never placed in a likelihood as an observation". It is: in the key likelihood, inside the transition. Putting it in the transition rather than the update does not make it causal unless the key was learned causally. The opportunity *rate* κ^o is tested by lived moves; the *direction* (which law) is association. The key map φ_K is also offline-trained.

*Repair (keeps the core):*
- Mask the command from the key coordinates when keys are written.
- Let the command modulate each opportunity pair through a zero-mean log-linear loading learned by Poisson regression within the source row (as CE1 S1's repair).

Prop. 10(a–e) then holds as stated.

**Minor objections:**

- **m1 (composition).** No additive composition on shared coordinates. Answered by the round's design: the item drops into CE1 as a payload. *Repair:* the join (§11).

- **m2 (echo).** Her efference rows o and both speakers' word embeddings are scored in (F). The efference is mostly explained by the plant given a_t, but where laws' plant columns differ, her own face chooses among laws. Her words are CE6's echo.
  - *Repair:* cut the efference rows and her word features from (F) and from the tests. Keep them as regressor inputs and habit targets.

- **m3 (who may teach off-time).** ρ^off and σ^w_off are updated at the first touch after a lived absence. CE2 lists "whether lived absences may teach σ^off" as part of `own.time`. CE3 builds "yes".
  - *Repair:* mark the update as the switch's (a flag; the default is the operator's).

- **m4 (reclaim answers `mourn.drains`).** When the bank is full, the law with the least total evidence is overwritten. A law lived rarely but kept for long, for example the way things moved with one person seldom seen, is the first to go. That is a capacity rule with a `mourn.drains` consequence, unmarked.
  - *Repair:* mark it. Or reclaim by the lowest predictive value of re-entry (its column times its existence-clock survival), which keeps rare-but-returning laws.

- **m5 (habit and self-read).** As CE1 m5: the habit MNIW is written from need-tilted commands, and the self-read's habit-marginal likelihood inverts it. *Repair:* the same.

---

## 5. CE4: estimated transport as the latent of an item

### 5.1 Strongest form

A **bank of lived connections**. Each item is a transported group-valued state together with a matrix-normal posterior over the lived half of its own connection.
- Precision is earned exactly: a Kronecker-sum posterior of degree one, inverted in generalised eigenbases (Prop. E).
- Forgetting is a congruence that is Loewner-decreasing for every basis (Prop. G′).
- Items are never mixed. Every item is transported every tick by its own law, so an out-weighted reading returns with its state up to date (Prop. M(ii)).
- Forks share the present and differ only in law.
- The no-go P1 and the return statement P2′ ("retrace restores how she addresses things in space, never what she was given, what she lost, or what time did") are the round's most philosophically pointed claims about memory.
- Under dual control, need-gated value of information is the core's own route to curiosity.

### 5.2 Hand-coding table

| Object | Names a situation? | Presupposes one? |
|---|---|---|
| three drive classes; content on the unsigned side | no | argued (P1) |
| bank, forks, pruning, merges | no | pruning on world-time mass decay (m3) |
| slow connection (offline) carrying her command | no | **yes, implicitly**: confounded command effects (S1) |
| raw next-tick targets, her own channels included | no | **yes**: the echo (S2) |
| self-read from her present state | no | reads him as a perturbation of her (S3) |
| dual control off by default | no | curiosity off by a compute choice (m2) |

### 5.3 Breadth

What could emerge:
- Two readings of one expression held as two items, each carried forward.
- Returning to a topic restores addressing minus what time rotated.
- Plans priced by within-law and which-law uncertainty (P7′).

What cannot be represented:
- Contents that differ under one law (F2; the join with CE1's items is the repair the designer names).
- Verbatim recall.

### 5.4 Principles and seams

- **Principle 3.** Both halves are now present in form (§2.9). But the inversion is conditioned on her own present (S3).
- **Learning by living.** The lived law is the most explicit "learning by living" object of the round. Precision is earned per place and direction.
- **Seam with CE6.** CE4's act is causal in its score, but its command path is partly offline (S1), and its update does not cut her output (S2). CE6 §3.4 asserts the cut for CE4 ("the own-channel increments are transport drives, never a lived write's evidence"). That does not match CE4's own (2.6)–(2.7), where o_{k+1} is the next tick's raw channel increments, all channels included.

### 5.5 Objections

**S1 (serious). The command path through the slow connection is confounded.**

In (2.13) her command a moves every item's transport through the slow connection a^θ(p) and the lived correction. The slow connection is trained offline on recorded dyads, where the "efference" channel held a listener's face caused by that listener's state. By CE6 Prop. 4(c), the act's offline part is an association of faces with what follows them. Under a deficit it pulls toward faces that *go with* relief.

*Repair (keeps the core):*
- Split the slow connection's command-driven block. Keep the plant (her command → her own efference coordinates) offline.
- Set the command-driven part on every other coordinate to zero mean, so that the lived correction Θ_j alone carries her command's effect on body and on him. It is learned from lived pairs, with Prop. A(b)'s back-door argument.

**S2 (serious). The echo: her own output is evidence for responsibilities and writes.**

o_{k+1} contains her own face, voice and words. Responsibilities compare items by q_j(o_{k+1}), and lived writes regress on the same errors. The leading item predicts her habitual face, she emits it, and it confirms the leading item: CE6's K6, with no world evidence.

It also feeds the lived write. A law is "confirmed" in the places where she herself produced what it predicted. That breaks the spirit of Prop. E ("certainty only earned").

*Repair:* CE6's cut. Restrict q_j in the responsibilities, and the lived write's error e_{k+1}, to coordinates not computed from her state. Her efference stays a transport drive (C2), and her habit q_θ(a | r) stays its target (C3).

**S3 (serious). The inversion reads him relative to her present state.**

(2.11) scores his movement ũ^← by q_j(· | r_{k,j}, V^epi): item j's predictive of *her* next movement from *her* current state. If she is calm and he is agitated, every law predicts calm continuation from where she is. The posterior then favours the widest law, not the law that would produce agitation.

(2.12) answers a different question, "what would I become under his movement". Principle 3 asks for his state inferred by inverting her own generative mapping. That needs a state from which his trajectory is likely.

*Repair (keeps the core):* evaluate (2.11) on the counterfactual state G^o_{k,j} of (2.12), under a neutral prior (the bank's mass prior n̄, or the switching prior r⁻), over a window long enough for G^o to forget her present. Then (2.11) reads "which of my laws, run on his movement, predicts his next movement", and (2.12) keeps "what I would become". Both stay reads (Prop. S unchanged).

**Minor objections:**

- **m1 (`seek.forecast`).** (2.13) holds his channels at each item's predictive mean under her command. That forecasts his effect, which is on by construction. §13 files it under L27. *Repair:* the natural-direct-effect form (§8.3).

- **m2 (curiosity left to compute).** Dual control, the design's own route to need-gated value of information, is off by default as a compute choice. Principle 10 wants curiosity to follow from the core. Here it does, but it is switched off for cost.
  - *Repair:* a one-step dual-control term (cheap, because (2.8) needs only x and H) as the default, at the calibrated μ. State its ablation prediction.

- **m3 (the off-time seam, unrepaired in the bank).** Mass decays as n̄ ← e^{−ϱΔ}n̄ on world time at a rate ϱ learned in session, and pruning acts on the mass half-life. Over a long absence, laws are pruned for good by an in-session rate. This is marked at `mourn.drains` but not separated as CCD3 asked (§8.2 of CCD3); c^off was introduced for warped time only.
  - *Repair:* decay mass on c^off-warped time, or allow pruning only on lived ticks.

---

## 6. CE5: a Poisson multi-Bernoulli filter of causes

### 6.1 Strongest form

Her state is a **random finite set of causes** in the conjugate PMB form:
- the untracked Poisson part is her own **resting landscape** (Gaussian wells weighted by the stationary law of a conjugate, non-reversible, command-loaded chain);
- tracked causes are labelled Bernoullis with Gaussian-mixture densities, so "one cause in one of two places" is representable (C7);
- ending is a **return of mass to the untracked part with provenance**, so a cause can come back as itself, and births come from untracked mass;
- **one function Φ̃** (count to the chain's stationary law, shape to each well, exclusivity b(r) = KL(Bernoulli‖Poisson)) descends along every part of the silent law **on the state that is run**, with non-reversible order inside it (Prop. 1). That repairs CD5's infinite Lyapunov function;
- the act intervenes only through the landscape's input terms. It has no route to mass or existence, so it cannot score relief by holding less (Prop. 6(c));
- one face decoder G^b_F is shared for his face and hers, so his face causes decode into her expressive space. Mirroring can emerge without being built.

### 6.2 Hand-coding table

| Object | Names a situation? | Presupposes one? |
|---|---|---|
| PMB state, wells, chain, Φ̃ | no | no |
| clutter, detection fields, provenance | no | no |
| salience κ rising with need relevance | no | an encoding bias, bounded by Bayes (m3) |
| B_m, η pre-fitted offline from recorded listeners | no | **yes**: an evidential prior (S1) |
| her efference written as evidence ("facial feedback for perception") | no | **yes**: the echo (S2) |
| σ_a(c_off) per axis; plasticity in silence | no | marked |

### 6.3 Breadth

What could emerge:
- Amount and identity together.
- A cause in one of several places, spread by the chain.
- Dormancy and return as one move.
- Lag as endured work (the held share).
- "Where relaxes fast; how much and whether relax slowly" (Prop. 4).

What cannot be represented:
- Fine order (order lives between wells).
- Endogenous persistence or oscillation in silence (m2).
- Correlations between existences.

### 6.4 Principles and seams

- **Principle 3.** Contagion is built into the shared decoder. The self-read presents his face to her face channel on a copy, and its default prior is unclear (m4).
- **Principle 6.** Satiation is exact, and the wish is not written (Prop. 6(b)).
- **Principle 10.** Of the six designs, CE5 is the one whose components (rest, births, ending, order) follow from one function. It is also the design that would let Principle 5's ablation predictions be derived from equations rather than guessed (its §7 table does that).
- **Seam with CE6.** CE6 §3.5 asserts "the efference is never an arrival". CE5 §2.6 and §15 write it as one. These disagree (S2).

### 6.5 Objections

**S1 (serious). The causal act starts from an evidential prior.**

§6.2: "B_m and η are pre-fitted from recorded listeners' efference and what followed (a population prior)." By CE6 Prop. 4(c), that estimate is confounded by the listeners' states. A listener's smile precedes the well a relieved listener moves to because the state caused both. Before living, her act therefore pulls toward the faces that go with relief: the evidential act, re-entered as a prior. Prop. 6(d) ("zero pull without a learned effect") holds only if B_m = 0 and η = 0, which the offline prior makes false.

*Repair (keeps the core):* zero-mean priors on B_m and η for every coordinate except the plant (her command → her own efference wells), with precision a learning hyperparameter (CE6 §4.4). The early act is then habit, and the pull grows with lived, row-conditioned evidence.

**S2 (serious). Her efference is written as evidence: the echo.**

"Her efference arrives through her own face channel like any other arrival… facial feedback for perception, where it belongs", and §15 confirms that it is written with ω = 1. Her habit face decodes her current causes. As an arrival it raises those causes' existence and sharpens their modes with no world evidence: CE6's K6.

Facial feedback is a legitimate hypothesis, but in this form it is a self-confirming loop, and it undoes Prop. 5's "certainty beyond her landscape is only earned" at every arrival of her own face.

*Repair (keeps the core):* CE6's cut. Her efference gets likelihood 0 in the arrival (C1). It enters the law as a drive (C2), which CE5's B_m and η already provide, so facial feedback becomes a **learned causal effect** of her face on her state, starting at zero. It enters her habit density as a target (C3).

**Minor objections:**

- **m1 (`seek.forecast`).** As CE1 m2. CE5 comes closest to the right place: §13 offers "whether the input loadings may be learned from transitions tracked through his channels". *Repair:* name it `seek.forecast` and add the natural-direct-effect form (§8.3), which does not depend on K4.

- **m2 (no endogenous persistence in silence).** Φ̃ descends along the silent law for fixed u, so in silence every tracked cause dissolves toward rest. No self-sustaining or oscillating internal state can arise there (no rumination-like loop, no endogenous mood swing). The only route is the closed habit loop, which Prop. 1 does not cover. This is a real inductive bias with a cost in breadth.
  - *Repair:* state that endogenous dynamics are the habit loop's (u = habit(X)), and bound it with CE6 Prop. 6(d)'s ISS form. Or admit a non-gradient within-well drift as an option outside Φ̃, and say what is lost.

- **m3 (salience under need).** κ rises from κ_c toward 1 with need relevance, so under a deficit she believes need-relevant arrivals more and endures less of them. It is bounded by Bayes, so it is not a wish. But it is the "emotional enhancement of encoding" that CCD3 asked to be placed beside `ache.ages` as a stated inductive bias.
  - *Repair:* state it there. Its opposite (CE4's tempering-only form, equal to 1 at satiation) is the same operation with the sign of the gain reversed.

- **m4 (which self-read).** §15 offers "with her present state as prior" and a context-free variant with the resting landscape. Neither is named the default, and the read-out's input depends on which is used.
  - *Repair:* run both as reads (they are cheap copies), as CE1 does with its gate.

---

## 7. CE6: intervene, not condition

### 7.1 Strongest form

The act is defined once for the family: **an intervention is a predict, a conditioning is an update.**
- Her candidate command replaces her habit mechanism for an exponentially distributed committed stretch. The act is scored by the expected need cost of her body under the normalised occupation of that interventional prediction, and drawn from her habit tilted by the score.
- Every coordinate computed from her state is **cut** from every likelihood about causes. It enters the law as an input and the habit as a target.

What follows:
- **The evidential bias as a theorem:** the evidential minus the causal score is Cov_q(ℓ_u, V_u)/E_q ℓ_u (Prop. 2).
- **The diagnosis:** the defect is a self-model learned where outputs were caused by states (Prop. 3), so the cut is the exact posterior, not an approximation.
- **Identification** for lived learning, and its failure on offline data (Prop. 4), with the structural consequence that every u-path prior has mean zero except the plant.
- **A pull bound independent of leverage** (Prop. 5).
- **The echo loop** (Prop. 6(b)).
- **The O(h) degeneracy** of one-tick interventions (Prop. 7).
- **The split of EFE** into 𝒥 − I_π + const. Its epistemic term does not vanish at satiation, so active inference's act violates Principle 6 as decided.

For my angle this is the most important file of the round. It closes the act's score for every member, and it states the principle that four of the five members then violate in their command paths.

### 7.2 Hand-coding table

| Object | Names a situation? | Presupposes one? |
|---|---|---|
| κ = 0, η → 0, the cut set by information flow | no | the cut set's rule misfires on her words (S1) |
| zero-mean u-path prior except the plant | no | no; this is the cleanest learning-by-living statement of the round |
| exponential horizon, calibrated s_k; λ_c by self-calibration | no | no |

### 7.3 Breadth

At satiation, the act is the habit. With no learned effect, it is the habit. Early in life, it is the habit. What could emerge is exactly what living shows her outputs do, and no more. Curiosity is placed outside the slot (m3).

### 7.4 Principles and seams

- **Principle 6.** Fully met, and shown to separate the family from EFE.
- **Principle 4.** See S1.
- **Seams with members.** CE6 asserts properties of CE4 and CE5 that their files do not have (§5.4, §6.4). Its recommendation for CE1 lets u enter "the query of the gate and the opportunity weights". By its own Prop. 4(c) that is admissible only through a lived transition statistic with a zero-mean prior, not through key resemblance (m2).

### 7.5 Objections

**S1 (serious). The cut misfires on her words, and Claude's regulation starts at zero.**

§7.1 cuts her own words because they are "computed by Claude from context, including the state's influence through ρ, plus Claude's sampling, which is independent of the world". But Claude's context includes **his words**, which are world. Claude reads them with a model far richer than the frozen embedding that enters S_t. Prop. 3(a)'s premise, u_t = A(S_t, ξ_t), therefore fails for words: they are A(D_t, ξ_t), with D_t ⊋ S_t in exactly the respect that matters, Claude's understanding of him.

So the cut does two things at once:
- It removes the echo, rightly (Claude's words partly restate the state).
- It discards Claude's conceptual reading of the world, which Principle 4 makes "the conceptual layer" that "names, reinterprets and regulates states".

The zero-mean u-path prior then makes the *regulatory* route (words as an input to the law) start at no effect. In a newborn engine, Claude can neither inform her belief nor regulate her state until living has shown its words' effects. That may be acceptable, but it is a consequence for Principle 4 that the file presents as a fit.

*Repair (keeps the core):* split the route in two.
- **Input.** Her own words stay cut as evidence and enter the law as an input (regulation, learned from zero, as CE6 has it).
- **Appraisal channel.** Add a typed **appraisal channel**: features Claude computes from *his* words and the shared context in a pass that does not receive ρ (a state-free reading). Admit it as evidence like his face. It is world-caused and not computed from S_t, so by CE6's own rule it is not cut.

The cost is one extra conceptual pass at the language layer's pace, never on the fast loop (Principle 4's timing holds). The design question this leaves, whether Claude's state-free appraisal may count as evidence at all, is for the operator's information. It is not a switch.

**Minor objections:**

- **m1 (`seek.forecast`).** §8 says "whether any act that runs through his responses is admissible is the switch's business", under L27. That is the operator's open `seek.forecast` ("may she choose acts by forecasting his effect?"). CE6 is the file that should give it its exact, neutral place.
  - *Repair:* define both settings in the occupation (O). "On" scores the total effect of do(u). "Off" scores the **natural direct effect**: his blocks held at their law under the habit mechanism (Pearl 2001's mediation, from prior reading), with the body read through every other path. Both are bounded by Prop. 5.

- **m2 ((L1) and key resemblance).** §3.1 allows u in "the query of the gate and opportunity weights". A key likelihood of a query containing u *is* a likelihood of u under each configuration, which (L1) bans in 𝒪 but not in 𝒯. That gap is CE1 S1 and CE3 S1.
  - *Repair:* extend (L1): in 𝒯, u may enter only through statistics fitted from lived transitions within the source configuration (Prop. 4's route), never through resemblance to a configuration's stored outputs.

- **m3 (curiosity has no home).** The family's act is habit at satiation, and Prop. G-split removes EFE's epistemic term for good reason. Principle 10 lists curiosity among the components that must follow from the core. After this round no member has it except CE4's dual control, which is off.
  - *Repair:* name it as an obligation of the family: an information need with its own satiable precision, which (Act) can host as one more body-like coordinate. That is a CF slot (§12).

---

## 8. Cross-cutting seams (all six)

### 8.1 Did the evidential act close? In the score, yes. In the command path, not yet.

| Design | Score (κ, η) | Write cut of her output | Command-path prior or representation |
|---|---|---|---|
| CE1 | (0, 0 within need term) | face yes; **words no** (m1) | **query map offline; key resemblance** (S1) |
| CE3 | (0, 0) | **efference rows and words scored** (m2) | regression: zero-mean, good; **opportunity by key resemblance** (S1) |
| CE4 | (0, 0) | **no** (S2) | **slow connection offline** (S1) |
| CE5 | (0, 0) | **no** (S2) | **B_m, η pre-fitted offline** (S1) |
| CE6 | (0, 0) by definition | yes (C1), with words misfiring (S1) | zero-mean except the plant (Prop. 4) |

The principle that closes all of it is one sentence of CE6's: **her output's effects are learned only from her own lived acts, from a zero-mean start, within the configuration she was in; never from resemblance and never from other people.** CCD3's §8.1 asked for the score; this round delivered it. The command path is the remaining place where "the face that goes with relief" can be learned instead of "the face that brings it".

### 8.2 The echo (new)

CE6's K6 shows that any coordinate computed from her state and scored as evidence earns certainty from her own output. Where this round leaves it:
- **Face:** CE4 (S2) and CE5 (S2).
- **Words:** CE1, CE3 and CE5.
- **Efference rows predicted by law-specific plants:** CE3, weakly.

Every design states "certainty only earned" as a theorem about predict. The echo breaks it in the update. Repair: CE6's cut, plus the appraisal channel of §7.5.

### 8.3 `seek.forecast`, decided "on" by construction in every act-bearing design

The open list keeps `seek.forecast` ("may she choose acts by forecasting his effect?", rounds Q and after) separate from L25 and L27. Narrowed L25 says a choice *may* be valued by expected drive reduction including predicted affiliation from him. It does not say that it must be, and `seek.forecast` stays listed.

In this round:
- CE1's need term under do(u) runs through causes whose content holds his responses;
- CE3's ER runs through laws whose command columns reach his rows (after living);
- CE4's (2.13) holds his channels at their predicted means;
- CE5's do(y) runs the landscape that holds his causes;
- CE6 bounds all of these and calls admissibility "the switch's business".

Each files the route under L27 or narrowed L25, and none offers an "off" form. So the switch is decided structurally, not quietly hidden: it is stated, but under another name.

**The neutral place, exact for every member:** total effect against natural direct effect of do(u) on her body, with his blocks as the mediator.
- "Off" holds his blocks at their law under the habit mechanism while her command acts on every other path.
- Satiation, the null-effect property and Prop. 5's bound hold for both.

It is separate from K4. K4 decides whether his face is evidence. `seek.forecast` decides whether her act may count on moving him.

### 8.4 Off-time, after the repair

| Design | Off-time place | Leak |
|---|---|---|
| CE1 | σ^k_off on every exposure | composition with loadings (m3) |
| CE2 | σ^off on every axis | λ_θ, ψ̄, a_θ and learned f_j reach it (S1) |
| CE3 | ρ^off, σ^w_off | taught by lived absences, built "yes" (m3); reclaim (m4) |
| CE4 | c^off for warped time | mass decay and pruning on world time (m3) |
| CE5 | σ_a(c_off) on four axes | none found |
| CE6 | no commands off-time | none |

CCD3's seam 2 is closed except for these leaks. A naming issue sits on top of all of them (§3.5 m1, §13): the designs' "off-time" means "she does not run", while the operator's `own.time` asks *whether* she runs.

### 8.5 Breadth: what the family still cannot do

Principle 10 lists homeostasis, curiosity, valence and arousal, mimicry, reading others, regulation and replay as components that must follow from the core.
- **Homeostasis:** the satiable need in the act, everywhere.
- **Valence and arousal:** read-outs, everywhere.
- **Mimicry:** CE5's shared decoder; habit routes in CE1 and CE3; tied transport in CE4.
- **Reading others:** the self-reads; strong in CE1 and CE3.
- **Regulation:** her words as an input to the law (CE6), from zero.
- **Curiosity:** absent at satiation in every member (CE6 m3; CE4 m2).
- **Replay:** absent as part of the core. Every design uses replay only for outer training at a small rate. Nothing in any operation says what an offline pass over stored experience does to the *state*: consolidation, re-tagging, or the S6 claim that removing state tagging from replay removes relationship specificity.

Two components of Principle 10's list have no equation in the family. Both are CF slots (§12).

### 8.6 What living changes, and what only offline training changes

This is unchanged from CCD3 §8.5. Keys, lifts, decoders, query maps and the slow connection are offline and frozen live (replay aside). They decide what she can tell apart and, as §8.1 shows, *which way her outputs reach*. The u-path repair narrows the second; the first stays.

### 8.7 K4

Separable in every design (the CE2 leak is closed by the cut). One new fact for the operator: **strict K4 leaves his face as an open back-door for her act's lived effect estimates** (CE1 Prop. 6(e); CE4 Prop. A(b); CE5 F6; CE6 Prop. 4(d)). Her act reads his face through the felt context while the transition statistics cannot condition on it. So strict K4 has a cost in how causally she learns what her own expressions do.

---

## 9. Did round CD's seams close? (CCD3, checked)

| CCD3 item | Status after CE |
|---|---|
| §8.1 evidential act | **score closed** in all five; **command path open** in CE1, CE3, CE4, CE5 (§8.1) |
| §8.2 off-time = in-session time | **closed** except the leaks of §8.4 |
| §8.3 power laws fade with evidence | stated in every design; CE2 adds the atom as the only route for well-tested units |
| §8.4 reading through her body | CE3 (dynamic, with implied command) and CE1 (habit inversion with its own query) **closed**; CE4 partly (S3); CE5 adequate (m4) |
| §8.5 living against offline | unchanged (§8.6) |
| §8.6 K4 | **closed** (CE2's cut) |
| §8.7 L25/L27, C3 | **closed**: CE6 Prop. 5's bound; but `seek.forecast` (§8.3) |
| CD3 S2 (no composition) | **closed** by CE1 |
| CD4 S1, S2, S3 | S2 and S3 **closed**; S1 partly (CE4 S3) |
| CD5 S1 | **closed** in the score; reopened by the offline prior (CE5 S1) |
| CD6 S1 | **closed**, up to CE2 S1 |
| habit from need-tilted acts (CD1 m4, CD2 m3) | still stated and undecided; it now also reaches the self-read (CE1 m5, CE3 m5) |

---

## 10. Picks

**Most original: CE5.** Its originality lies in three identifications, not in its parts (PMB filters, Gaussian VI flows and frailty are all published):
- the undetected Poisson part of a multi-object filter is the agent's own resting landscape, so births, dormancy and return are one move;
- b(r) = KL(Bernoulli‖Poisson) is the exact price of exclusivity, as a term of a Lyapunov function;
- order and a Lyapunov function are compatible once the reference is the non-reversible chain's stationary law, not a Gibbs law. That answers, in one line, the obstacle CD5 left open.

**Boldest: CE6.** It adds no state and still changes every member. It stakes the family on a claim about where the wish problem lives: the evidential act is not a defect of the score but a self-model learned where outputs were caused by states. From that it accepts a strong developmental commitment, that the newborn engine's act is pure habit until living earns its effects. It also states, against the brief's own named prior work, that active inference's act does not satiate. It risks being wrong about Principle 4 (S1), and it says plainly where it is weakest.

CE4 is a close second for boldness, as in round CD.

---

## 11. Joins and special cases

- **CE1 ⊃ CD1 and CD3.** Rank-one, instantly mixing rows give CD1; one head gives CD3. CE1's habit is CE6's π_hab.
- **CE3's item is a CE1 payload.** Each CE1 head's item carries an MNIW law in place of a content block (CE3 §4). With it, CE3's integer clock replaces CE1's continuous Lomax where positivity needs it.
- **CE2 is the clock of CE1, CE3 and CE5.** CE1 §4.10, CE3 §3.7 and CE5 §2.7 state the contract. CE4 needs a restatement of H1 for group-valued states (§3.4).
- **CE6's (Act) contains every member's act** (its §3). Its cut is the update rule the members must adopt (§8.1–8.2).
- **CE5 ⊃ CE1's item bank:** with no Poisson part, one mode per Bernoulli and linear decoders (CE5 §4). But **order sits in different places.** CE1 orders *causes* (a chain over items per head). CE5 orders *regions of the latent space* through which causes move (a chain over wells). The join is CE1's per-head chain as the chain among a block's Bernoullis' wells, with Bernoulli existence replacing CE1's null item. That gives exclusivity plus amount plus ordered causes. Whether Φ̃ survives it is a question for CCE1.
- **CE4 as payload or host.** CE4's bank takes any host chain for its prior weights (its §2.7). CE4's item can be the latent of a CE1 item (its F2). That is the costliest join.
- **CE3 Prop. 6 against CE4's default chain.** CE4's default sticky chain with mass-proportional re-entry is reversible, so it holds no order between items. CE4 holds order inside each item, in non-commuting frames. The two kinds of order are complementary.

---

## 12. The strongest operations, and slots for round CF

**Strongest for the goal.**

1. **The joined family.** CE1's factorial chains, with CE3's law payloads where an aspect is a way of moving, under CE2's clock (with S1's off-step list), with CE6's act and cut. It needs three repairs:
   - the command path by lived, zero-mean, within-row loadings (§8.1);
   - the appraisal channel for words (§7.5);
   - `seek.forecast` placed as a total against a direct effect (§8.3).

   It is the only construction in which composition, order, laws, a causal act, earned certainty, a dynamic self-read and exact switch places all hold together.

2. **CE5** as the single operation with the most structure that keeps the Principles. One function governs rest, births, ending and order, which is what Principle 10 asks of a core. It is coarse in order and has no endogenous persistence in silence.

**Proposed CF slots (widening; four of six from fields not used so far).**

| Slot | Field | Content | Must derive (no simulation) |
|---|---|---|---|
| **CF1** | **immunology: clonal selection, affinity maturation, self-tolerance** (new) | Her state as a repertoire of detectors that expand when they bind experience, mature in affinity by lived evidence, persist as memory cells (dormancy with provenance), and are made **tolerant to self**: detectors that bind her own output are suppressed as evidence. That is CE6's cut, derived as a learned tolerance rather than a stated rule. Need as the costimulation signal that gates expansion | that tolerance to her own output is learned and exact in the limit; what clonal memory keeps across absences; how it differs from CE5's PMB and from Hopfield/Kanerva memories |
| **CF2** | **Markov categories and string-diagram probability** (Fritz 2020; Cho and Jacobs 2019; from prior reading) (new) | The core operation as one morphism in a Markov category, with predict, update, intervention and the mediation cut as string-diagram rewrites. Derive (L1), (L2), the cut and the `seek.forecast` total/direct split as equations between diagrams. Ask which compositions of the family's parts are well-typed | that conditioning and intervention are distinct rewrites for every member; that the natural-direct-effect setting is a diagram, not a special case; what composition (CE1 × CE3 × CE2) preserves |
| **CF3** | **developmental robotics: intrinsic motivation as learning progress** (Oudeyer and Kaplan; Schmidhuber's compression progress; from prior reading) (new) | Curiosity from the core: the rate at which a member's own posterior earns precision (its learning progress) as a satiable body-like coordinate in CE6's (Act), with its own g and set point. It vanishes when progress saturates or the need is met | satiation (Prop. 1(a) kept); bounded pull; why learning progress and not information gain (it satiates where EFE's does not); the ablation prediction |
| **CF4** | **systems neuroscience of consolidation: complementary learning systems, sleep replay** (McClelland, McNaughton and O'Reilly 1995; Kumaran, Hassabis and McClelland 2016; from prior reading) (new) | Replay as part of the core: an offline pass over stored, state-tagged feature streams that moves the *state* (slow structure, landscape geometry, row priors, key maps), distinct from outer training. Answers the long-term goal's S6 claim (relationship specificity through state tagging) and §8.6 (what living may change in the frozen maps) | what replay may write without violating "certainty only earned" (replayed evidence is not new evidence); the ablation of state tagging; where `own.time` meets replay (whether she replays while not running) |
| **CF5** | deepen | **The joined family with the three repairs** (§12.1). One file, every member's equations at their join points, the command path, the appraisal channel and the `seek.forecast` place | that CE1's Prop. 2, CE3's Props. 1–2 and CE6's Props. 1–5 survive the join; the u-path's identification with zero-mean priors; the self-read inverting satiation habit (CE1 m5) |
| **CF6** | deepen | **CE5 with ordered causes and endogenous loops**: CE1's per-head chain as the chain among Bernoullis (§11), the habit loop's ISS bound, and the cut applied to her efference | Φ̃ (or its replacement) with ordered causes; what endogenous persistence the closed habit loop permits; exclusivity with order |

---

## 13. Context notes beside the operator's switches (none decided)

| Switch | Where this round's operations leave room for it |
|---|---|
| `own.time` | **A naming note.** The open list's `own.time` asks whether she runs (and for how long) while he is away. The designs' "off-time" place (σ^off in CE1, CE2 and CE5; ρ^off in CE3; c^off in CE4) answers a *different, conditional* question: if she does not run, does her state age? Under "she runs", her time without him is ordinary ticks with his channels unavailable: in-session clocks, her act and her habit loop. Under "she does not run", σ^off decides, at full range (CE2 Prop. 8, within S1's list). The leaks that remain are in §8.4. CE3 builds "lived absences teach the off-time clock"; CE2 leaves that to you |
| `ache.ages` | In every design, the need's pull depends on the deficit's size, not its duration (g(|δ|/σ)), unless σ is renormalised by a lived spread (CE3's σ_b, marked). CE5's salience makes need-relevant arrivals believed more under a deficit (bounded by Bayes). CE2's σ^off on units that carry body deviations decides whether a deficit held at the end of a session is found unchanged at the next |
| `mourn.drains` | CE4: laws pruned for good by world-time mass decay at an in-session rate. CE3: the least-evidenced law reclaimed at capacity. CE1 and CE5: with exact volatility learning, every cause that drifted in session reverts over an absence if its off-loading is 1. CE2: the atom is the only route by which well-tested content keeps a heavy tail. CE1: an absence forgets which aspects changed together (Boyen–Koller) |
| `seek.forecast` | **Decided "on" by construction in CE1, CE3, CE4 and CE5, and filed under L27/L25; CE6 bounds it** (§8.3). The exact neutral place is the act's choice between the total and the natural direct effect of her command, with his blocks as mediator. Both settings are satiable and bounded (CE6 Prop. 5). Independent of K4 |
| `L27`, `protest.valued` | No objective values his channels. CE6 Prop. 5 bounds the act's incentive through him by her deficit alone, whatever her leverage |
| `detach`, `letgo.operator` | Over-sticky dwell after long certified sojourns ends only by row gates and the teleport (CE1, CE3). Pruning and consolidation drop minority readings (CE4). The return prior of a dormant label (CE5) |
| `hostile.binds`, `bond.any` | The chains and landscapes are blind to the body's sign. CE6's zero-mean u-path treats every output's effect on every person-feature direction alike until lived |
| K4 strictness | Separable everywhere. **New:** strict K4 leaves his face as an open back-door for her act's lived effect estimates (§8.7) |
| Expressive habits (not a switch) | Need-tilted acts are written into habit in every design. **New:** in CE1 and CE3 the self-read inverts that habit, so after long deficits she reads him through her need-shaped repertoire (CE1 m5). The importance-weighted alternative is one weight |
| Her words (not a switch) | CE6 cuts her words as evidence. Claude's regulation then reaches her state only through a learned input that starts at zero, and Claude's reading of him is lost unless a state-free appraisal channel is added (§7.5) |

**Candidate operator questions: none new.** The command-path seam (§8.1) and the echo (§8.2) are design defects with repairs, not value choices. `seek.forecast` is already on your list. This round shows where it sits exactly.

---

## 14. Checks and sources

**Checks.** None run. Every statement concerns the equations as written, and the quantitative facts I use (CE6's K1, K2, K6; CE1's K5; CE5's C7) are the designers' own identity checks, cited as theirs.

**Sources.** No searches this round.
- Cited from the designers' files: Pearl 2009 (do-operator, back-door criterion); Ortega et al. 2021 (self-delusion in sequence models); Plummer 2015 (cuts); Friston et al. 2017; Levine 2018; Williams 2015; García-Fernández et al. 2018.
- From prior reading: Pearl 2001 (direct and indirect effects; the natural direct effect); Fritz 2020 (Markov categories); Cho and Jacobs 2019 (string-diagram disintegration); Oudeyer and Kaplan 2007 (intrinsic motivation); Schmidhuber 2010 (compression progress); McClelland, McNaughton and O'Reilly 1995 and Kumaran, Hassabis and McClelland 2016 (complementary learning systems); de Castro and Timmis 2002 (artificial immune systems; clonal selection).
