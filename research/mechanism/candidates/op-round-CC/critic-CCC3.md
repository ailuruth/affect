# Critic CCC3 on round CC: the goal, the Principles, hand-coding, breadth and seams (CC1–CC6)

Critic CCC3, round CC, 2026-12-14. My angle is the CCC3 row of 00-brief.md:
- the goal of problem-core-operation.md (one general core operation, nothing named);
- hand-coding, where anything that names or presupposes a situation counts, even implicitly;
- breadth: what could emerge, and what cannot be represented at all;
- fit to brief.md's Principles (emotion from a rich learned state, reading the other through her own body, learning by living), and the seams.

I am bound by problem-core-operation.md, 00-brief.md, brief.md (Goal, Long-term goal, Principles), problem-internal-state-v2.md and constraints.md §1–3. The form follows critic-CCB1.md. I worked independently of CCC1 and CCC2 and read none of their files.

Every objection carries a repair. A verdict is fatal only if no repair keeps the core. Nothing was simulated. My only computations are four identity checks, E1–E4, in /tmp/claude-0/cccc3/checks.py (§13). I ran no searches this round. Prior work is cited from the designers' files or from prior reading, and CCC2 owns originality against the literature.

---

## 1. Summary

| | Fatal | Serious | Minor | Names a situation | Presupposes one, implicitly |
|---|---|---|---|---|---|
| **CC1** evidential variational filter | 0 | **2.** (S1) His face is read by association, not through her own body (shared with CC2). (S2) The read-out vector that carries the state into context and expression is a hand-picked list of eleven statistics. Two of them privilege endings | 5 | none | the ending-surprise read-out Σ r\|log A*/φ\| |
| **CC2** factorial evidential act | 0 | **2.** (S1) As CC1 S1. (S2) The act scores the set point against the next tick only, so the need cannot select acts whose relief takes longer than one tick | 4 | none | none |
| **CC3** unbalanced transport state | 0 | **2.** (S1) The wish problem is open: need atoms move and feed held mass, and that mass is what predicts the next present. (S2) The gap is one implicit step whose length is also the present's duration. As a result, whether held content survives an absence is decided by the numerical scheme, at the switches' place | 4 | none | none |
| **CC4** spectral conditioning | 0 | **3.** (S1) Needs select only the act, never what is perceived or remembered. (S2) 𝓛_live minimises the deficit through the world: a second, non-predictive objective that can learn to elicit his affiliative signals. (S3) A unimodal fast state: incompatible feelings and acts are averaged | 4 | none | the attribution block is a channel defined for one role |
| **CC5** lived-connection transport | 0 | **2.** (S1) Living writes the law of change with no evidence: the first surprise and the thousandth write at the same rate. (S2) An excursion that returns along its route leaves no content (check E4), so a transient event survives only through dwell, area and what it erased | 4 | none | the retrace-cancels bias: which events leave traces is decided by structure |
| **CC6** driven landscape | 0 | **3.** (S1) The body term is a fixed-precision satiation prior. She believes her body is nearer its set point than observed (E1), the term still acts at satiation, and well centres learn from that belief. (S2) One latent must explain her face and his face through one decoder, which assumes in perception that his face equals hers. (S3) There is no act: output is a readout, and the need reaches it only through S1's route | 4 | none | the shared-decoder copy assumption (S2) and satiation as the default belief (S1) |

**No design names a situation or a behaviour in its mechanism.** This round met the 2026-12-13 rule. All behaviours are marked illustrations. What remains is the implicit kind: five structural choices that presuppose a class of events or a role (the last column, and the hand-coding tables).

**Picks.** Most original: **CC6**. Boldest: **CC5** (§9).

**Joins.** CC2 is the factorial posterior of CC1's per-item filter, which was the plan. CC4's Level A is CC1's single item with a matrix latent and a spectral gate. CC6's fast law and CC3's step are two Wasserstein–Fisher–Rao updates on measures. CC5's 0-form corner contains CC4's fast propagation (§10).

**Strongest for the goal.** First, the CC1 + CC2 filter, with CC4's operator as its item latent. Second, CC6 as a new line. Proposed CD slots are in §11.

---

## 2. CC1: the evidential variational filter (EVF)

### 2.1 Strongest form

Her state is a set of items. Each item is a posterior over one cause's parameters: content, a latent, whether the cause still holds, hazard posteriors on two clocks, and volatility posteriors. One tick is one filter step:
- **predict**: an estimated transition. Survival is a power law. Drift is an OU process whose stationary law is the innate item. Reversion is tied to the item's own volatility by fluctuation–dissipation. Every learned departure sits here, and each can only lose information;
- **update**: one mirror step that is exactly Bayes. On the latent this is RLS/Kalman, the Mesa step, with Longhorn, DeltaNet, GLA and S4 as stated approximations;
- **test**: an exact projection of the clocks, which is the identity when the tick says nothing about the item.

The strongest claim for my angle is Proposition 6: for every θ, no learned map can make her more certain than evidence and the innate prior make her ("doubt is learned, certainty only earned"). That is learning by living stated as a theorem. Durability, temperament-like persistence and per-item time scales are earned only by lived tests, and offline training can set only how fast she doubts. No time constant is set.

### 2.2 Hand-coding table

No term names a situation. The illustrations in §12 are marked.

| Item | Given as | My reading | Repair |
|---|---|---|---|
| Read-out vector ρ_t: eleven chosen statistics (ô, v̂, ô^𝓛, H(r), KL(r‖p), F(P^s), F(P^a), Σrφ, Σrα/β, Σr v̂, Σr\|log A*/φ\|) | structural ("not variables with names") | A hand choice of what reaches the context, the face and Claude. **The last term presupposes a class of event.** It exists to signal "surprise about whether things still hold", which matters only for endings and returns. The clock read-outs privilege durability. Nothing here names a situation, but the designer has chosen which aspects of the state get to matter | S2 |
| Exactly two clocks (world, opportunity) | structural, argued | Argued as removing ζ (CCB1 §4.3). Why two, and why these two, is motivated by the absence question that the slot asked about. A third clock, such as body time (deficit-weighted exposure), cannot be expressed | m1 |
| Drift in units of the item's own spread | structural, "keeps the family closed" | A convenience with a behavioural consequence: a precise expectation drifts less in absolute terms. Chosen for conjugacy, not argued from the goal | m2 |
| Reversion γ = ½ν₀v (fluctuation–dissipation) | structural, argued | Elegant, but it decides something. An item never seen to drift never reverts, whatever ν₀ is. For certified items the learned gate (P4) is then the only route back to the innate field. This is a structural answer at `mourn.drains`' place | context note (§12) |
| No S < 1 (no learned protection) | structural, argued | Well argued (Prop. 6). It fits learning by living | keep |
| ϖ = key likelihood ratio as opportunity | structural, argued | Generic, no constant | keep |
| Normal–Gamma per raw coordinate (no within-item covariance on 𝒱) | structural | Joint structure within an item lives only in the latent block | m3 |
| n₀, ν₀, m⁰, clock priors | learned; first-absence priors at the switches' place | correct | keep |
| 10 Hz tick, N, H, d_ℓ, r_L, window 600 | capacity, hyperparameters | fine | — |

### 2.3 Breadth

**What could emerge.** All of these are illustrations.
- *Illustration:* some expectations fade with absence at a rate that slows as the absence lengthens. Others never fade in absence and are revised only when their context returns and fails.
- *Illustration:* after long gaps the state regresses toward its most-tested structure, which reads as temperament.
- *Illustration:* spacing. One confirmation after a long gap certifies more than many close together.
- *Illustration:* a well-evidenced association resists one surprise (RLS), while a fresh one is overwritten.
- *Illustration:* latent rhythms that keep phase across a gap.

**What it cannot represent, or represents badly:**
- **Need-conditioned perception and memory beyond the key path.** The need reaches memory only through c_{t+1} → keys (CCB1 m6). It cannot change the precision with which a channel is taken in.
- **Composition** (CC2's slot).
- **Consequences of an act beyond one tick** (CC2 S2).
- **Another's state in her own coordinates** (S1).
- **Amount as distinct from evidence.** Mass is confirmed count. It cannot say that a lot of something is present now, as against that something has often been present (contrast CC3).

### 2.4 Principles and seams

- **Emotion from a rich learned state (P2): good.** The state is large, structured and per item, and nothing in it is named. The bridge from state to affect is ρ_t, which is hand-chosen (S2).
- **Reading the other through her own body (P3): missing.** His face is a block of 𝒱. Items that co-cover his face and her face or body complete hers from his by association learned on Seamless, where a listener's face covaries with the speaker's. Her own generative mapping is never inverted. (S1)
- **Learning by living: strongest on what she expects.** It cannot change what she can tell apart. φ_K, φ_Q, A_θ and the transition maps are frozen live except in replay. The innate clock priors are learned only up to the offline window, and CC1 says so.
- **Evidence/act split: by construction** (ω; "a need is a query, not an observation"). This is the cleanest statement of the wish problem in the round.
- **Act:** delegated to CC2. As written, CC1 alone has no act beyond CB1's.
- **K4 seam:** a per-block ω on his F-blocks gives conditioning without writing. This design offers that cleanly; most of the round does not (§8).

### 2.5 Objections

**S1 (serious; also CC2). His face is read by association, not through her own body.**

*Repair (keeps the core):* add a **self-read** presentation, another ω = 0 query of the same filter.
- P^o_t puts his face and voice features on **her own** output coordinates 𝒱_y, with the key and nothing else.
- The posterior r(P^o) and its completion of 𝒱_b and ô^𝓛 answer "what am I, by my own history, when my face does this". That is Yoshida and Man's inversion, done by the same F.
- Its read-outs enter c_{t+1}.

It needs no new machinery. It is never written, so it is admissible under strict K4 (K4b). It also gives the brief's S4 its place: the face features on 𝒱_y are whatever her own inverse model produces.

One honest limit: Seamless has no body block, so the body half of the completion is learned only by living.

**S2 (serious). The read-out is a hand list.**

*Repair:* make ρ_t a learned pooling over the items' own sufficient statistics.
- Pool with H_ρ learned queries: ρ = Σ_j softmax(q_ρ·f_j + log r_j) W f_j.
- f_j holds item j's natural-parameter summaries and clock parameters (log n̄, φ, α/β, v̂, log A*/φ, κ, …).
- Everything the state holds can then reach the context, weighted by learning, and no statistic is privileged by the designer.

**Minor objections:**
- **m1.** Let the clock set be K_c learned exposure functionals (exposures weighted by learned gates on context, the body included), of which world and opportunity time are two. The first-absence priors stay at the switches' place.
- **m2.** State the behavioural consequence of own-spread units, or learn a per-item exponent on the spread.
- **m3.** Say that within-item covariance on 𝒱 exists only through the latent block, and give the latent observation A_θ enough rank for it.
- **m4.** Proposition 3 has her certainty grow without bound under held input (κ* ∝ t^{1/6}). Say whether this is what "temperament" should be, or whether the gate is meant to bound it. The convergence target is the switches' business only for first absences.
- **m5.** Spell out the act interface to CC2, so that CC1 is complete as one operation.

---

## 3. CC2: the factorial evidential posterior and the act over joint assignments

### 3.1 Strongest form

One normalised density F = −log Σ_J π(J | c) 𝒩(o; m_J, V_J) over joint assignments of items to heads, in two layers:
- its prior read is exactly multi-head attention (X7);
- its posterior is a Potts field whose coupling is minus the Gram matrix of contributions, so explaining away is an interaction;
- its write is an exact marginal information share whose fixed point is backfitting;
- the upper layer stores exactly the interaction contrast.

The act descends the same F over joint assignments, at a need precision g = ∫exp f with g(0) = 0. Additivity under the need gives pairwise inhibition between items that relieve the same deficit ("no double relief"). g is trained only in living, by a calibration gradient.

For the goal, this is the round's best account of **structure over people, topics, episodes and time without naming them**. Durable aspects add. Exceptions are stored only where met. A new combination is predicted out of the hull. Each aspect keeps its own clock.

### 3.2 Hand-coding table

No term names a situation.

| Item | Given as | My reading | Repair |
|---|---|---|---|
| Null item per head | structural, argued | Generic: an aspect can be absent | keep |
| L = 2 | structural, argued (Prop. 5) | Well argued | keep |
| Beam budgets k, m | inference budgets | fine; the model is defined without them | — |
| Zero-mean contribution prior with pseudo-count ν₀; τ² prior "concentrated near zero" | gauge, learned prior | The τ² prior scale is a hand choice that decides how much variability is excess and how much is floor | m1 |
| g argument \|δ\|/σ̃, σ̃ undecided | structural; switch's place | correct, and honest | keep (§12) |
| Act presentation on next-tick body coordinates | structural (inherited from CB1) | a one-step horizon, set by design | S2 |
| Value block = fixed concatenation of typed channels | typing (constraints §1) | allowed | — |

### 3.3 Breadth

**What could emerge.** All of these are illustrations.
- *Illustration:* an expression produced for the first time from components learned in different combinations (out of the hull).
- *Illustration:* a well-established aspect barely moves when a surprise is better explained by a fresh one.
- *Illustration:* of two routes that each relieve a deficit, she commits to one.
- *Illustration:* a person-specific exception stored only where the additive forecast failed.
- *Illustration:* a need whose acts repeatedly fail to relieve loses its pull, as g calibrates down.

**What it cannot represent:**
- **Relief that takes longer than one tick** (S2).
- **Multiplicative modulation between aspects at layer 1**, such as one aspect scaling another's intensity. This is left to cell-wise upper items, which do not generalise across cells.
- **Other** (S1).
- Cross-covariance between co-active items (stated by the designer).

### 3.4 Principles and seams

- **P2: good.** Affect read from a compositional state is the brief's "structure over people … and time". The read-out is CC1's (S2 there).
- **P3: missing** (S1, as CC1).
- **Learning by living:** items, clocks, σ², μ⁰, and **g, the one parameter that learns only in living**. g's calibration rule moves when the realised body outcome beats or misses the need-weighted bet. Under Principle 6 as rewritten (D172) that is calibration, not maximisation, and it never scores his face.
  - Seam: bond-type body variables are moved by his affiliative signals. Under **strict K4**, the living score on those variables reads something his face writes. Place: mask those body coordinates from the living score, or keep them. Context note (§12).
- **Evidence/act split:** derived again for tuples, with a sharpening. A one-energy variant would write wishes into the *most mobile* factors first (§6.3). That is the strongest argument in the round for keeping ω.
- **Act inside the operation:** yes. It is the same F, with mode-seeking over tuples.

### 3.5 Objections

**S1 (serious).** As CC1 S1. The self-read presentation becomes a tuple query, and the explaining-away split does not apply, because nothing is written.

**S2 (serious). The need cannot select acts whose relief takes longer than one tick.**
- F^a scores b* against m^b_J, the tuple's body contribution to the *next* content.
- An act whose body consequence arrives after seconds or minutes has no route to selection. The bond need, relieved by an exchange that unfolds, is the main case of that kind.
- *Repair (keeps the core).* Present the set point against the tuple's **horizon** body prediction, not its next-tick one. Each item's latent block has a transition (CC1 P3), so a discounted horizon read of the latent through B_θ is available in closed form. With CC4's operator as the item latent it is the resolvent r_γ(K) (§10, CD2).
  - The need precision then acts on predicted relief over a learned horizon, and satiation is still exact.
  - The dichotomy is unchanged, because the horizon read is still a query.

**Minor objections:**
- **m1.** Learn the τ² prior scale, or say what it decides: the share of variability called excess, which feeds volatility.
- **m2.** Layer-1 multiplicative modulation: allow an upper item to carry a learned *scale* of a lower contribution (a log-additive variant on a sub-block), or state the limit plainly.
- **m3.** The predictive beam must hypothesise lower assignments before content (failure 7). For the act this means k-fold work per tick at 10 Hz. Give the live budget.
- **m4.** g can calibrate down in early life (failure 4). The designer places it at a switch, correctly. Also say what holds g away from zero when needs rarely occur, since rare deficits give few calibration samples.

---

## 4. CC3: transport, reweigh, create

### 4.1 Strongest form

Her state is an **unnormalised** measure on a learned content space. Each tick it takes one JKO step of one learned free energy in the Hellinger–Kantorovich geometry, from its own prediction, with step length the real elapsed time. That one argmin:
- **transports** mass toward what it explains;
- **reweighs** mass by how much of it the present used;
- **creates** mass where the present is unexplained, at a threshold the geometry derives (πδ and 2δ²/Δt).

Two signed surprises stay separate: unexplained present mass and unmatched held mass. Absence of evidence (channel off) is separated from evidence of absence (channel on, content missing). His face and her face are costed through one decoder in her own face coordinates. The act is the same F minimised over her efference atom, and its first-order condition is attention over her state.

For my angle the gains are three:
- **amount** as a primitive, which no posterior has;
- **allocation derived from geometry** rather than designed;
- a **content-located field of time scales** that mass can slide along.

### 4.2 Hand-coding table

No term names a situation.

| Item | Given as | My reading | Repair |
|---|---|---|---|
| Per-type plans over available channels only | structural, argued | Generic. A good separation (sensor fact, not situation) | keep |
| Shared decoder G_{H_F} = G_{O_y} | structural, Principle 3 | Correct. Particles are parts, so one particle can explain his face while another explains hers. No copy is assumed | keep |
| η₀ = 0.05 | structural margin | a hand-set number, small and argued only as "strict" | m1 |
| Present mass = Δt·ω_τ, step length = Δt | structural | the same Δt plays two roles | S2 |
| Birth candidates at E_τ(u_a), refined once | structural, argued | fine | keep |
| Body atoms at e_θ(k, sgn δ) with mass Δt·g(\|δ\|/σ) | structural (g learned, g(0) = 0) | exact satiation holds. But the atoms are **presented to the update** | S1 |
| n_max with W₂ quantisation | capacity | fine | — |
| L_act: imitation of the recorded listener | offline, K4b(ii) | allowed. It makes her expressive habits Seamless-trained, not lived (§7.3) | context |

### 4.3 Breadth

**What could emerge.** All of these are illustrations.
- *Illustration:* habituation and dishabituation, with a change within πδ absorbed and one beyond it producing a birth.
- *Illustration:* an expected-but-absent reading, distinct from the channel being off.
- *Illustration:* mood-like self-sustaining clusters.
- *Illustration:* a partner's region of content whose mass tracks his moving baseline.
- *Illustration:* mimicry through the shared decoder.

**What it cannot represent:**
- **Calibrated uncertainty per content.** Spread is only across particles.
- **Order** inside the state (failure 5).
- **Verbatim recall** after merging.
- **Composition beyond co-explanation across channels.** A decoded content is not a sum of aspects.

### 4.4 Principles and seams

- **P2: good, and new in one respect.** Amount and the two surprises are raw material for affect that likelihood designs fold together.
- **P3: good** (the shared decoder; particles as parts).
- **Learning by living:** the state is the memory. θ changes only by replay. The ρ and V fields, which set what lasts, learn only within the window (failure 4).
- **Wish: open** (S1). The designer says so (failure 8) and offers a partial option that I think does not suffice.
- **K4:** because the state is the memory, any use of his face moves μ, which is a write. Conditioning without writing has no expression here except at act time (§8).

### 4.5 Objections

**S1 (serious). Needs move and feed held mass, and held mass is the prediction.**
- Body atoms are presented to (U). They pull state mass toward content that c_B relates to relief, and feed it.
- That mass is what the outer loss scores against the *next present* (§7.1). So the state comes to expect what she needs, and the expectation persists after satiation on the time scale 2δ²/ρ^s.
- The designer's option (ρ^s_B = 0, reweigh only) still writes mass, so it is still a wish, in amount.

*Repair (keeps the core):* two uses of one F, as in the evidential line.
- (i) The **evidence step** (U) takes only exteroceptive atoms, her efference, and the body's *observed* values as interoceptive atoms. The deficit is never an atom.
- (ii) The **act and salience step** is a JKO step of F_t + U_B^need from μ_t, at need mass Δt·g(|δ|). Its minimiser μ^a_t is used for the act argmin (§6) and for read-outs, and then discarded.
- Need-conditioned perception survives through μ^a's matched fractions, which can weight the next evidence step's ρ^in. This is "the need selects what is taken in" without content being written. Satiation is still exact.

**S2 (serious). The gap is decided by the scheme, at the switches' place.**
- With one implicit step of length Δt, a held particle with Ψ > 0 ends with √m = √m⁻ · 2δ²/(2δ² + ΔtΨ).
- As Δt grows, every such particle vanishes **however much mass it had** (E3: a particle of mass 10 and one of mass 0.1 both go to ~10⁻⁶ to 10⁻⁸ at Δt = 10⁵). Only content with Ψ ≤ 0, the self-sustaining clusters, survives. So "a gap of a day is one step" means that after any long absence, what she held is replaced by the self-supporting set.
- The present's mass is also Δt·ω. If the first tick after the gap carries the gap's Δt, a day's worth of mass arrives with the first frame.

*Repair:* separate the two roles of Δt.
- The present's mass uses its own duration h.
- The gap is applied as a silence step (only V and W act) whose step length is a learned monotone clock c_θ(Δ), as CC4 does with spectral powers.
- The switches' place is then c_θ's prior beyond the offline window, a stated prior and not a numerical consequence.

**Minor objections:**
- **m1.** η₀: learn it, or say that only its positivity matters and bound its effect.
- **m2.** Give the two surprises a learned read-out (as CC1 S2), not a fixed pair.
- **m3.** Order: a learned age direction in X (the designer's suggestion) is a hand device. Prefer an unbalanced **path** in X (positions with a velocity field b_θ that carries order), or say plainly that order is out of scope.
- **m4.** Say what the act does when the efference atom's mass Δt·ω_o competes with held mass across a gap (S2 again).

---

## 5. CC4: spectral conditioning on a learned transfer operator

### 5.1 Strongest form

Her slow state is a **posterior over her own Koopman operator** on learned observables, conditioned on her action (bilinear). Her fast state is a Gaussian belief over the current lifted observables. One primitive, Schur conditioning after a spectral predict, does every job:
- the write: RLS whose forgetting is a **learned function of the operator's own canonical spectrum**;
- the filter;
- reads at any horizon through powers and resolvents;
- reading him: his tied lift presented in her own output block, conditioned on her stationary covariance, so "what am I when my face looks like his";
- the act: her next input conditioned on her body set point at a horizon, with precision ω(0) = 0.

Moods can sit in slow modes and temperament in the protected top canonical subspace. Because that lives in 𝒮, not θ, it survives restarts and model upgrades, which is the S6 claim. Of the six designs this has the most explicit inversion of her own generative mapping (Principle 3). It is also the most literal form of "learning by living changes the dynamics", because the operator itself is what living estimates.

### 5.2 Hand-coding table

No term names a situation.

| Item | Given as | My reading | Repair |
|---|---|---|---|
| The **attributed block** (his state as she reads it) re-entered as a typed channel | structural, Principle 3 | A channel defined for one role: another person's inferred state. Principle 3 sanctions the read, but a dedicated channel whose content is "him" hard-wires a role into the lift. Once written into the operator, it also decides `hostile.binds`-type questions structurally | m1 |
| Horizon family {λ^c, (1−γ)/(1−γλ)}, M ≈ 6 | structural | a hand-chosen basis of spectral functions. Adequate, but its span limits which futures the act can weigh | m2 |
| κ projection onto the unit disc | structural, argued | fine | keep |
| Λ₀ = λ₀I, Ψ₀ = ψ₀I | learned scalars | isotropic priors on the operator: no prior structure over person and topic columns. The designer places `bond.any` there | context |
| ω_θ monotone with ω(0) = 0; σ̂_b the running spread | learned; statistic | Exact satiation. σ̂_b as the lived spread is a structural answer at `ache.ages`' place (a sustained deficit's urgency renormalises, as CCB1 found for CB1). It is not marked as a switch here | context note (§12) |
| Gap tick with c_θ(Δ) | learned | generic, no situation | keep |
| 𝓛_live = Σ‖(b′ − b*)/σ̂‖² | objective | a second objective, minimised through the world | S2 |

### 5.3 Breadth

**What could emerge.** All of these are illustrations.
- *Illustration:* a mood as a slow mode that outlasts its inputs and colours every read.
- *Illustration:* anticipation of a deficit before the body moves (allostasis as a resolvent read).
- *Illustration:* different dynamics with different people, with no slot for either.
- *Illustration:* a few recurring metastable states whose number can change as she lives.
- *Illustration:* power-law decay across a night under a logarithmic clock.
- *Illustration:* temperament as the protected canonical subspace.

**What it cannot represent:**
- **Two incompatible feelings or acts at once** (S3).
- **A sharp recall of one episode** (L1).
- **Need-shaped perception or memory** (S1).
- **Amount and existence of a cause.** Nothing ends or returns. Modes only decay.

### 5.4 Principles and seams

- **P2: good.** Emotion as spectral structure. The read-outs the designer gives for valence (the rate of fall of predicted deficits) and arousal (whitened innovation) are illustrations.
- **P3: strongest in the round** (tied lift, inversion on G). The body half needs lived covariance between her face and her body, which only living provides (Seamless has no body).
- **Learning by living: strongest in the round on dynamics.** The operator is re-estimated every tick. q_θ and c_θ learn only offline.
- **Evidence/act split: kept** (pseudo-presentations are not transitions).
- **Principle 10 (one core):** two objectives (S2).
- **K4:** his p-block enters both the regressor and the targets of Level A. The attribution, once in the lift, is written too. Removing his rows and columns from Level A while keeping the Φ = I attribution read gives conditioning without writing. The operation supports this cleanly.

### 5.5 Objections

**S1 (serious). Needs never select what she perceives or remembers.**
- The brief's richness bar asks that what she needs select what she perceives, remembers and does (need-conditioned attention).
- In CC4 observed blocks are conditioned at infinite precision (perception is exact), Level A weights every transition equally, and only the act sees Ω.

*Repair (keeps the core):*
- (i) A **need-tilted read**: m^Ω = 𝒰(m⁺; b* at Ω on the horizon reads), a query never written, used for the attribution and the horizon reads that feed read-outs.
- (ii) A **need-weighted write**: weighted RLS on real transitions, with weight 1 + h_θ(‖Ω^{1/2}∂β/∂x_t‖). Transitions that bear on a present deficit are learned more strongly. This is salience in memory. It writes nothing that did not happen (CCB1 m6), and it is exactly zero at satiation.

**S2 (serious). 𝓛_live optimises outcomes through the world.**
- It trains ω and f_j to lower the realised deficit. For a bond-type body variable that his affiliative signals feed, this is learning to elicit them.
- Principle 6 (D172) allows his signals to satisfy the need. It does not allow an objective on outcomes to be the teacher of her acts (L25, K4b). The term is also a second objective beside the VAMP score (Principle 10).

*Repair:* replace it with the predictive score of the next body under the act-conditioned belief, −log N(b_{t+1}; Π_b K(a_t)m^Ω, ·), as CC2's calibration rule does. ω then learns how far need-conditioned predictions are calibrated, and nothing is minimised through the world. Whether outcome learning on bond variables is allowed at all is the operator's (L27, K4); it is not the search's to build in.

**S3 (serious). A unimodal fast state.**
- The fast belief is one Gaussian and the act is one Schur step. Between two incompatible expressions she averages, so a half-smile results where a commitment was needed.
- For an internal state, this means one cannot be torn.

*Repair:* a **mixture of operator posteriors**, items each carrying an MNIW operator, with responsibilities from their one-step predictive likelihood. These are CC1's items with operator latents (CD2). PCCA+ membership, which the designer suggests, is a read-out, not a posterior, and would not give commitment.

**Minor objections:**
- **m1.** Do not give the attribution its own lift channel. Keep it a Φ = I read whose output enters the context like any read-out (as CC1 S1's self-read). Whether it may be written then sits with the switches, not in the lift.
- **m2.** Learn the spectral functions as a monotone spline family on the disc, of which λ^c and the resolvent are members.
- **m3.** Residual DMD weighting (F1) is a decreasing learned function: say it is learned, and that it decides what is "kept".
- **m4.** Level-A forgetting is global per mode. Content-local persistence comes only through the lift's coordinates. State this as the price of one spectrum.

---

## 6. CC5: lived-connection transport

### 6.1 Strongest form

Her state is an element of a learned matrix monoid: frames for keys and values, and the content between them. Experience is a path, and each stretch acts on her by right multiplication with its transport under a **connection**:
- a signed part (increments and Lévy areas into a reversible subalgebra);
- an unsigned part (a learned Finsler length into dissipation).

The connection has a slow half and a **lived half that surprise writes online, keyed by place and direction**. Order is non-commutativity. A return along a different route leaves holonomy. Living bends the geometry where it surprised her.

His face reaches the base through her own inverse motor model, and its 1-form components are tied to hers with learned departures. Needs enter the base through g(δ) with g(0) = 0, so they change how every input transforms her (need-conditioned transport) and vanish exactly at satiation.

For the goal, this is the round's most radical answer to learning by living. **What living changes is the law of change, not only the content.**

### 6.2 Hand-coding table

No term names a situation.

| Item | Given as | My reading | Repair |
|---|---|---|---|
| Signed/unsigned split (retrace cancels writes, not forgetting) | structural, argued | A strong presupposition about which events leave content: only those not undone along their route, plus dwell (a₀), areas and erasure. Argued as a feature, but it decides what is remembered | S2 |
| Tied 1-forms for his channels (a_his = a_own + Δ) | structural, Principle 3 | correct; the departures are learned | keep |
| Lived write Γ = −ηΠ(Gᵀ∂ℓ), η per head | learned (meta) | A first-order step with no evidence term | S1 |
| Act readout π(a) ∝ q(a)·exp(−Σ_t Σ_i g_i(δ̂)²) over rollouts of horizon h | structural | Unit weight and square are absorbed by the learned g. The horizon h and the composition of predicted means are hand choices | m1 |
| Heavy-tailed gap component in q_θ | structural | generic | keep |
| Store N, consolidation schedule | hyperparameters | The schedule decides when lived law becomes innate law, which is where `detach` and `letgo` act | context (§12) |
| Log-signature depth 2, rank R, tick | structural | fine | — |

### 6.3 Breadth

**What could emerge.** All of these are illustrations.
- *Illustration:* the same two exchanges in opposite orders leave different states.
- *Illustration:* she returns to a topic after a detour and addresses it differently (holonomy as key-frame rotation).
- *Illustration:* where one partner repeatedly surprised her, passing that place moves her differently before any outcome.
- *Illustration:* a held deficit slowly rotates her state through the time component.
- *Illustration:* his smile moves her as her own would, until learned departures differ.
- *Illustration:* readouts that probes would call valence as class functions (traces) of transports.

**What it cannot represent:**
- **How sure she is** (F4).
- **Multimodal states.**
- **Item existence, ending and return.**
- **Transient events that are undone along their route** (S2).

### 6.4 Principles and seams

- **P2: rich** (about 450k numbers plus the store), with emotion as class functions of a group element. That is genuinely structural.
- **P3: good** (through her inverse motor model, with a tie).
- **Learning by living: second-order** (the law), with consolidation into θ.
- **No wish route:** the set point is never presented as an observation. The deficit enters as real interoception, and the act readout writes nothing.
- **K4:** his increments move G, and G is memory. A mask in ℓ stops lived writes but not first-order writes. Under strict K4 his channels could enter only the act readout (§8).

### 6.5 Objections

**S1 (serious). Living writes the law with no evidence.**
- The first surprise at a place writes Γ at rate η, and so does the thousandth. Entries add in the kernel read until consolidation.
- So the lived law is as plastic in the sixth month as on the first day, and repeated surprises at one place accumulate without bound until a schedule consolidates them. A relationship cannot become settled except by the schedule.

*Repair (keeps the core):* give each store entry a count and read the lived half as an evidence-normalised kernel regression, a^M = Σ_s w_s n_s Γ̄_s / (n₀ + Σ_s w_s n_s), where entries merge by key proximity and update their mean correction Γ̄.
- Or, more fully, carry the invariant-EKF covariance in 𝔯 (the designer's F4 repair), with η scaled by it.
- Either way the law hardens where it has been tested and stays plastic where it has not. That is CC1's "certainty only earned", in the algebra.

**S2 (serious). Transients undone along their route leave no content.**
- C4 and my E4 (‖G − I‖ = 3·10⁻¹⁵) confirm it: for any point-dependent 1-form, an excursion and an exact return cancel in the signed part.
- A face that flashes and fades, retracing its blendshape path, writes nothing except through dwell (a₀ while away), area (if it loops in two coordinates) and dissipation (what it made her forget).
- That decides by structure that a brief, self-reversing expression barely matters. It is the opposite of what an affective state needs from a startle.

*Repair (keeps the core):* allow content writes in the unsigned part, an irreversible Hom write proportional to Finsler length, C^𝒟(p, λ̂)‖λ_s‖. That is unsigned and does not cancel on return. Keep the signed part for frames and reversible content. The split then says what is undone and what is not, and learning decides which writes are which.

**Minor objections:**
- **m1.** Act readout: replace rollouts of means with a learned discount over the predicted deficit path, and say that the act is a readout. It is outside the composition, which is fine but should be stated.
- **m2.** F1 (rotation aliasing across long gaps): the learned time warp ψ_θ(τ) is the right repair. Make it the default, because otherwise gap behaviour is a near-random function of gap length, at `own.time`'s place.
- **m3.** Need-conditioned selection needs L ≥ 2 (F8). Say so in the ablation statement.
- **m4.** Consolidation empties M into θ by replay. Name what is lost there: the place- and direction-keyed specificity that θ's networks may smooth. That is the operation's account of a relationship surviving model upgrades (S6), and it is fragile.

---

## 7. CC6: the driven landscape

### 7.1 Strongest form

Her state is a particle cloud (alternative hypotheses about one latent) on a landscape of K wells with a non-reciprocal drive between them.
- Experience is a **protocol** that does work on each particle. A learned fraction κ_c of it is absorbed by selection (exact Jarzynski reweighting at κ = 1). The rest has to be traversed by Langevin transport.
- What is not traversed is **lag, and lag is memory**. It is erased at the landscape's relaxation spectrum, which is seconds within a basin and Kramers times across barriers.
- The landscape is fitted online to her **lived occupation** against her own free dynamics, so that at the fixed point her undriven dynamics reproduce where living has held her and in what order: anticipation.
- Long gaps run on the exact metastable limit of the same generator, which has no constants of its own.
- Work, surprise, dissipation (KL lag), heat and entropy production are read-outs.

For the goal, this is the round's most direct realisation of problem-internal-state-v2's direction 4 (emotion as regions and trajectories of a landscape). It is also the cleanest "temperament is what living made her": **the stationary distribution of her free dynamics is fitted to her lived occupation.**

### 7.2 Hand-coding table

No term names a situation.

| Item | Given as | My reading | Repair |
|---|---|---|---|
| U_B = ½Σω_k(g_{B,k}(z) − h*)², ω_k learned but not deficit-gated | structural, Principle 6 | A **fixed-precision satiation prior** on the latent. It presupposes satiation as the default belief, acts at satiation, and biases occupation | S1 |
| Shared decoder for her own and his face within **one** latent | structural, Principle 3 | Each particle must explain both faces with one g_face(z). The generative model assumes his face = her face + noise. This is a copy assumption in perception, not mirroring that emerges | S2 |
| Output y = R_θ(s_t), or g_own of a sampled particle | structural (readout) | there is no act operation | S3 |
| τ_n (count decay), η_b, η_α | learning hyperparameters, "meta-learnable" | τ_n is a **time constant** of the landscape's memory. Meta-learned within a 4-minute window, it is hand-set at day scales | m1 |
| ESS < N/2, h, λ cap | numerics | fine | — |
| κ = 0 for self-change (S9) | structural, argued | well argued (no self-confirmation by selection) | keep |
| (P1) blind to the body's sign | structural | Honest, and placed at `hostile.binds` | context |
| λ_diss ∈ [0, 1] | learning hyperparameter | It decides whether nostalgia is penalised, a value-laden choice | m2 |

### 7.3 Breadth

**What could emerge.** All of these are illustrations.
- *Illustration:* moods as basin occupancy that shifts abruptly when an input lowers a barrier.
- *Illustration:* "positive input speeds the decay of negative states" (K11) as barrier tilting.
- *Illustration:* anticipation of the usual next basin before the input.
- *Illustration:* habituation as falling dissipated work. Novelty (ΔF) and disruption (W^diss) are distinct.
- *Illustration:* aging: the longer she has stayed, the longer she stays.
- *Illustration:* power-law persistence from Zipf-like lived states.
- *Illustration:* salience where her hypotheses disagree.

**What it cannot represent:**
- **Factorial composition** (designer).
- **Particles as parts.** She cannot hold two contents at once, only two hypotheses about one.
- **Another person as distinct from herself** (S2).
- **Need-directed action** (S3).
- **Day-scale rates that are not extrapolated** (designer).

### 7.4 Principles and seams

- **P2: the best fit in the round** for "emotion as structure in a learned state". Moods, regimes and their order are learned geometry.
- **P3: present but over-strong** (S2).
- **Learning by living: strong.** The landscape (centres, depths, drive) is written by living, and θ by replay.
- **Satiation:** the IS-9 property, that the need's effect vanishes at satiation, **fails** as written (S1).
- **Wish:** the designer claims, in §9's last paragraph, that a deficit changes memory only through where she actually was. "Where she was" is ρ, and U_B shapes ρ (S1).
- **K4:** any channel that moves ρ writes the landscape through occupation. Conditioning without writing needs the reweighting repair of S1, applied to his couplings.

### 7.5 Objections

**S1 (serious). The body term is a wish prior.** Check E1, a 1-D body coordinate with coupling precision 4, ω = 1 and h* = 0:
- with the observed body at 1.0, she believes 0.8; at 2.0, she believes 1.6;
- at satiation (observed 0) her precision is 5 against 4 without U_B, so the term still acts there.

Consequences:
- (a) **The interoceptive belief is optimistic** by ω/(Π_B + ω) of the deficit.
- (b) **The IS-9 satiation property fails.** The term acts at satiation.
- (c) **The wish is written in part.** (P1)'s negative phase π^θ is computed under E^free, which includes U_B, so the depth contrast is protected to leading order. But (P2) moves well centres and widths toward the biased particle positions with no U_B negative phase. (E2 shows the size of the occupation tilt that (P2) then follows: 0.5/0.5 becomes 0.82/0.18 for a 1.5-unit body cost.)

*Repair (keeps the core):*
- (i) Make the need term deficit-gated, U_B^need = ½Σ g_k(|δ_k|/σ_k)(g_{B,k}(z) − h*)², with g(0) = 0. This makes satiation exact.
- (ii) Compute every plasticity statistic on the **evidence-only occupation**, w̃_i ∝ w_i e^{+U_B^need(z_i)} (importance weights removing the need tilt).
- (iii) Let the act (S3) and the need-shaped read-outs use the tilted ensemble.

This is the evidence/act split in this field: one cloud, two weightings.

**S2 (serious). Self and other in one latent.**
- Particles are alternatives about one latent. Each particle must then make her own face and his face both near g_face(z).
- When both channels are on, the model asserts they are the same face. That is a copy built into perception, which Principle 3 does not ask for: it asks that mirroring *may* emerge.
- Π_partner can learn to be small, but then reading him through her own body is lost too.

*Repair (keeps the core):* split the latent, z = (z_s, z_o).
- g_face(z_s) explains her face and g_face(z_o) explains his: the same decoder, so still through her own body.
- A learned coupling term in E between z_s and z_o carries mirroring as a learned, unforced attraction. The wells live on z_s or on the pair. Reading him is then "the self-latent that would produce his face".

**S3 (serious). There is no act.**
- Output is a readout. The need reaches it only by tilting ρ, which S1 removes as a wish.

*Repair (keeps the core):* the act as selection on her own efference coordinate.
- Candidate outputs y_j are scored by the free-energy change of the predicted next arrival under the need-tilted ensemble, ΔF(y_j) = −log Σ_i w̃^need_i e^{−ℓ_own(y_j | z_i)}, plus the habit term.
- Sample at κ_own. This is the operation's own selection step applied to a protocol she chooses. Satiation is exact through (i).

**Minor objections:**
- **m1.** τ_n: tie count decay to the well's own Kramers exit rate, so that counts forget at the rate the well is left, or give it CC1's clock posterior. Either removes the only time constant in the design.
- **m2.** λ_diss: say that it decides whether carrying the past is penalised (nostalgia), and keep it at 0 unless the operator wants otherwise. This is not a switch now, but it is value-laden.
- **m3.** Factorial landscapes over learned subspaces (the designer's room): a product of landscapes, with wells per block, would give CC2's composition in this field.
- **m4.** The §3.6 claim, that the Q-form is reversible between basins at leading order, is the designer's own Laplace argument. It carries the need for F^nc. CCC1 should check it. I only note that the design's order-learning depends on it.

---

## 8. Cross-cutting seams (all six)

**1. The act inside or outside the operation.**

| Design | Act |
|---|---|
| CC1 | delegated to CC2 |
| CC2 | inside (the same F) |
| CC3 | inside (the same F) |
| CC4 | inside (the same Schur step) |
| CC5 | a readout of the same algebra (rollouts) |
| CC6 | outside (S3) |

**2. The wish problem.**
- Solved by construction: CC1, CC2, CC4. CC5 also, since no set point is presented as an observation.
- Open: CC3 and CC6. The repair in both is the same idea: one state, two weightings or two steps, and the need tilts only the act/salience copy.

**3. Reading through her own body.**
- Strong: CC4 (inversion on her own covariance), CC5 (inverse motor model with a tie), CC3 (shared decoder over parts).
- Over-strong: CC6 (one latent).
- Absent: CC1 and CC2 (S1; repair by the self-read query).
- In every design the *body* half of the reading is learned only by living, because Seamless has no body block. Reading him is fully available only after she has lived.

**4. What living changes and what only offline training changes.**
- Living changes: expectations and clocks (CC1), composition and g (CC2), held amounts (CC3), the dynamics themselves (CC4), the law of change (CC5), the landscape (CC6).
- Only offline training changes, in every design: the maps that decide what she can tell apart (keys, lift, decoder, encoder) and her expressive habits (imitation of recorded listeners, K4b(ii)).
- The long-term goal says she acquires expressions "by living … starting from an innate body and reflexes". Every design pretrains them on Seamless instead. That is allowed by the IS-v2 decisions and is not a defect of any design. It is a standing distance from the long-term goal, worth stating once (§12, context).

**5. K4: conditioning without writing.** Whether the operation can use his face without writing from it differs by family. This is not a new question. It is the shape that the open K4 question takes per design:
- **separable** (CC1, CC2: per-block ω; CC4: drop his rows from Level A, keep the Φ = I read);
- **not separable without a second weighting** (CC3, CC5, CC6), because the state is the memory.

Under strict K4, the latter three would need the two-copy construction of S1 (CC3, CC6) or would admit his channels only at act time (CC5). That is constraints §1's two-sector body in operational form.

---

## 9. Picks

**Most original: CC6.** Three of its ideas have no counterpart elsewhere in the round:
- memory as unabsorbed work, with κ_c as an exact per-channel interpolation between Bayes and inertia;
- a landscape whose negative phase is its own metastable coarse-graining, so that temperament is the fitted stationary law of her free dynamics;
- the argument that a learned *order* between regimes needs broken detailed balance.

Each ingredient is known (CCC2 will say how known). The operation they make, as a state that living shapes, is not.

**Boldest: CC5.** It stakes the state on a group element and memory on a connection that living writes. Order becomes non-commutativity, return becomes holonomy, and learning by living becomes curvature. It gives up probabilistic semantics to do so, and says so (F4).

---

## 10. Joins and special cases

- **CC2 ⊃ CC1** as the factorial posterior over CC1's per-item filter. The interfaces match (CC1 §9.4, CC2 §1.4).
- **CC4 Level A = one CC1 item with a matrix latent.** In CC1's fast-weight case, z = vec(S) with observation Sᵀk. Set k = ψ(a_{t−1}) ⊗ m_{t−1} and v = m_t. CC1's update is then CC4's RLS, and CC1's gate (P4) is CC4's 𝒫_A with constant q (CC4's C6). CC4's spectral forgetting is a learned transition of that item, which CC1's Proposition 6 admits, because it only removes information toward Λ₀. **So the join is CC1 items whose latents are CC4 operators:** a mixture of operator posteriors with existence and clocks, which is a switching Koopman filter. It repairs CC4 S3 (unimodality) and gives CC2 S2 its horizon act (the resolvent).
- **CC6's fast law and CC3's step are both Wasserstein–Fisher–Rao updates on measures.**
  - CC6 is balanced and noisy, and reweighs by the protocol's work. It is exact Bayes at κ = 1, with κ_c a per-channel reweigh share.
  - CC3 is unbalanced and deterministic (JKO), and reweighs by the first variation. Its δ sets the reweigh/transport ratio and the creation threshold.
  - CC6's wells (where she has lived) play the role of CC3's held measure (how much content she holds). A join would let CC6's particles move on a landscape induced by a CC3 measure. I do not propose it as a slot.
- **CC6's coarse chain and CC1's hazards are two derivations of one object.** CC6 derives rates between regimes from geometry (Kramers). CC1 holds per-item posteriors over ending and return rates, tested by evidence. Kramers rates could serve as the **prior means** of CC1's hazards, so geometry sets the prior and tests set the posterior. That would give CC1's first-absence priors a learned source in place of a bare innate prior. Placing it is still the switches' business.
- **CC5's 0-form corner contains CC4's fast propagation** (a point-evaluated generator times dt). CC5 adds spatial components, areas and a lived law. CC4 adds estimation, uncertainty and the functional calculus. They meet at CC5's F4 repair: a covariance in 𝔯.
- CC3 with Gaussian particles and a likelihood cost comes close to CB1. The designer says so.

---

## 11. The strongest operations, and slots for round CD

**Strongest for the goal.**
1. **The CC1 + CC2 filter, with CC4's operator as its item latent.**
   - It is the only line in which all of the following hold together: the evidence/act split, exact satiation, earned certainty (Prop. 6), composition with explaining away, a clean K4 place, and no time constant.
   - What it lacks for the goal is fixable without changing its core: reading through her own body (the self-read), a horizon for the need (the operator latent), and a learned read-out.
2. **CC6 as the strongest new line.** It is the best fit to "emotion from a rich learned state" and "temperament from living", once its three serious objections are repaired. Each repair is a reweighting or a split, not a new part.

CC4 is strongest as a **component** (the item latent and the horizon reads). CC5 and CC3 are worth one deepening slot each, because each carries something the others cannot: second-order lived law (CC5); amount and derived creation (CC3).

**Proposed CD slots (deepening; up to 6).**

| Slot | Line | Content | Must derive (no simulation) |
|---|---|---|---|
| **CD1** | CC1 + CC2 | The factorial evidential filter, written whole as one operation: CC2's tuple posterior over CC1's per-item filter. Additions: the **self-read** (his face as an ω = 0 query on her own face coordinates; S1 of both); a **learned read-out** pooling over item sufficient statistics (CC1 S2); K4's per-block ω on his F-blocks and on body coordinates his signals feed, kept as a switch | Props 1–3 of CC1 under the factorial update; what the self-read infers that association cannot; that nothing is written from the self-read or the act; ablations per Principle 5 |
| **CD2** | CC1 × CC4 | **Operator-valued items**: each item's latent is an MNIW transfer-operator posterior with spectral forgetting as its learned transition. The mixture is a switching Koopman filter with existence and clocks. Horizon reads and the act at a horizon (the resolvent; CC2 S2). Need-weighted writes and a need-tilted read (CC4 S1). The act scored by calibration, not 𝓛_live (CC4 S2) | that spectral forgetting is an information-losing transition (Prop. 6 holds); commitment between items (CC4 S3); the horizon act's satiation; what one operator cannot do and a mixture can |
| **CD3** | CC6 | The driven landscape with its splits: deficit-gated U_B and an evidence-only positive phase (S1); a self/other latent pair through one decoder with a learned coupling (S2); the act as selection on her own efference (S3); factorial landscapes over subspaces (m3); τ_n tied to Kramers exit (m1). Optionally, Kramers rates as hazard priors (the CC1 interface, §10) | the satiation property; that no plasticity statistic reads the need tilt; mirroring as a learned coupling, not a constraint; the §3.6 reversibility claim checked against Bouchet–Reygner and Landim–Mariani–Seo |
| **CD4** | CC5 | The lived connection with evidence: counted, merged store entries or an invariant-EKF covariance in 𝔯 scaling the lived write (S1); unsigned content writes on Finsler length (S2); the time warp ψ_θ as default (m2); K4 as a mask and the act-time-only option | that the lived law hardens with tested evidence; what is and is not undone on retrace after S2; consolidation's loss |
| **CD5** (lower priority) | CC3 | Transport, reweigh, create with the split (an evidence step and a discarded need/act step; S1) and a learned gap clock separate from the present's duration (S2) | satiation; that the need never writes mass; the gap's behaviour per clock prior |

A sixth slot is not needed. Round CD deepens, and the widening comes in a later round.

---

## 12. Context notes beside the operator's switches (none decided)

| Switch | Where this round's operations leave room for it |
|---|---|
| `own.time` | CC1: ν₀ and the gate, and whether self-generated presentations count as tests. CC3: the gap step (S2 makes it a learned clock instead of a numerical consequence). CC4: c_θ's prior beyond the window. CC5: a₀ and P₀ at gap points, and the time warp. CC6: whether plasticity runs in gaps (S13) |
| `ache.ages` | CC2: σ̃ in g. **CC4: σ̂_b, the lived running spread, normalises the deficit precision. A sustained deficit's urgency therefore renormalises toward a fixed value, a structural answer at this switch that CC4 does not mark.** CC1: the two clock priors. CC5: whether time-component generators at deficit points are bounded |
| `mourn.drains` | **CC1: fluctuation–dissipation ties reversion to observed drift, so for certified items only the learned gate (P4) can drain content.** CC3: the gap scheme (S2). CC5: P₀ against rotation into protected directions. CC6: τ_n and Kramers drainage |
| `detach`, `letgo.operator` | CC1: H_θ and R_θ. CC2: the null item's mass. CC4: q_θ's asymptote at s → 1. CC5: the consolidation schedule, which decides when the lived law becomes innate law. CC6: entrenchment (F3) |
| `hostile.binds`, `bond.any` | CC4: the isotropic Λ₀ over person columns (no prior structure across partners), and whether the attribution is written. CC6: (P1)'s blindness to the body's sign |
| `L27`, `protest.valued` | **CC4's 𝓛_live is the one term in the round that optimises outcomes through the world (S2).** Every other design scores only prediction or calibration |
| K4 strictness (the operator's open question) | Separable in CC1, CC2 and CC4. Not separable without a second weighting in CC3, CC5 and CC6 (§8, item 5). In every design with a living score on body variables, the bond-type variables his signals feed are the place where strict K4 acts (a mask on the living score) |
| Expressive habits pretrained on Seamless (not a switch) | Every design initialises her expressions by imitating recorded listeners (K4b(ii)). This is allowed, and it is a standing distance from the long-term goal's "acquires … expressions by living". Recorded for the operator's information only |

**Candidate operator questions: none new.**

---

## 13. Checks and sources

**Checks** (/tmp/claude-0/cccc3/checks.py; identities only):

| check | what | result |
|---|---|---|
| E1 | CC6: posterior of a 1-D body coordinate with coupling Π = 4 and U_B (ω = 1, h* = 0) | believed 0.8 for observed 1.0, and 1.6 for 2.0; precision 5 against 4 at satiation |
| E2 | CC6: two-well occupation without and with a 1.5-unit U_B difference | 0.5/0.5 → 0.82/0.18 |
| E3 | CC3: the implicit Hellinger step over long Δt (Ψ = 0.05, 2δ² = 2) | masses 10 and 0.1 both reach ~10⁻⁶ to 10⁻⁸ at Δt = 10⁵ |
| E4 | CC5: out-and-back under a point-dependent skew 1-form | ‖G − I‖ = 3·10⁻¹⁵ |

**Sources.** No searches this round. The literature cited above (Yoshida and Man; Levine 2018; Kramers; Bouchet and Reygner; Landim, Mariani and Seo; the invariant EKF of Barrau and Bonnabel; Mesa/MesaNet) is cited from the designers' files, from critic-CCB1 §8, or from prior reading.
