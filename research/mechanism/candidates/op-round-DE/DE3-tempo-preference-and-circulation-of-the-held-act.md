# DE3: Tempo, preference and circulation of the held act. DD5's held act (HOLD) is kept, and its log-rate field is split into its three graph-Hodge parts: a symmetric part (each edge's conductance, which sets tempo), a gradient part (a potential, which sets where time goes) and a harmonic part (circulation around cycles). Need's Lovász potential moves only the gradient part. That replaces DD5's false "need cannot set tempo" with an exact statement (Prop. TEMPO). Need sets where her time goes. It can raise her alternation above the habit's own average, but only by evening out her occupancy, and never above E_p[r_hab], the body's own leave rate averaged at the places she spends time. It never shortens every bout of a cycle. The per-tick law's exact stationary form is π^hab·e^{−Φ}·Z, with an exact per-tick ceiling E_p[r_hab/(1 − Δt·r_hab)]. That ceiling blows up exactly where the habit holds for one tick, which is DD5's TICK made conditional and exact. Tempo gets three typed routes. The reference is a habit log-time-scale σ_θ(x_B), learned need-free on body coordinates (Prop. BODY-T); under DD2's network it is constant on a need's satiated set at rest, by absolute concentration robustness. The second is the symmetric part of the forecast's edge costs, which is derived, signed and zero at satiation. The third, a gate-driven symmetric scale, is a row kept for ablation only. Without any offset, lived jumps identify the habit's conductance and circulation; only its gradient is confounded with past need (Prop. IDENT). Occupants form a product over declared actuator channels, held as one continuous-time Bayesian network. Exclusivity comes at three levels: physical, learned habit coupling, and learned need-gated potential. Cross-channel circulation, meaning which channel leads, is need-free (Prop. CHAN). At a need's satiation edge the three round-DD results meet (Prop. EDGE-S): the act holds the need at a residual gate μ\* = α·L/(2·δq_top), where δq_top is the need's marginal relief given every other open need, at DD2's transcritical point. There the body's slow mode has no rate, every restoring rate is the act's own, need's hysteresis band shrinks linearly to zero, and DD3's kink at the boundary has the size of the top-of-chain marginal. Copies run on one common thinning clock (Prop. CLOCK). A held copy splits at rate Σ|λ^• − λ^R|, which is O(Δt) per tick. It re-merges at a habit-given rate m̲, and its disagreement over a life is at most a fading average of the split rate, with stationary share at most s̄/(s̄ + m̲). That is tighter per tick than per-tick Gumbel coupling and of the same order over a life, which corrects a claim in round DD. 2 write rules, 2 kinds of state.

Designer DE3, round DE (a deepening round; full pace), 2026-12-14. Slot (00-brief.md, DE3 row; deepens DD5): **the held act and tempo.**
- The correct statement of what need may do to how fast she alternates, with the per-tick law's exact form.
- Tempo from need-free body coordinates, with the gate-driven rate as a row.
- Occupants as a product over channels, with exclusivity learned.
- The satiation edge: where DD5's hysteresis meets DD2's slowing and DD3's slope jumps.
- Copies on common thinning clocks.

**Read.**
- Round DE's 00-brief.md in full; problem-core-operation.md.
- report.md: the summary after round DD and Report 106.
- DD5 in full.
- critic-CCDD1 §§0, 5, 7–9; critic-CCDD2 §§1, 6, 8; critic-CCDD3 §§1, 6, 8–11.
- DD2 §§2.4–2.8 (NEED, GATE, EDGE, HOLD, BLIND); DD3 §7 (KINK); DD1 §§2.3–2.4 (COPY-LIFE, COUPLE′) and its (ACT).
- CV1's (PRED), for whether her body state carries her last command; DA5 on efference.

**Record search.** The record already holds the following:
- continuous-time Bayesian networks (CCE2, confirmed there);
- Tallec, Blier and Ollivier 2019 on the δt → 0 failure (CCE2, confirmed there);
- Schnakenberg's cycle affinities and Kolmogorov's criterion (CE and CD lines, via CCDD2);
- Zanella's locally balanced proposals (CJ1, CJ5);
- the thinning race (CO5).

The record does not hold:
- a Hodge (symmetric / gradient / harmonic) split of a controlled jump process's log-rates;
- Liggett's basic coupling of jump processes;
- Filippov sliding on a switching surface.

**Independence.** I read no other round-DE design.

**Sources.** No web search was run this session. Every source outside the record is marked as prior reading in §15. Nothing was downloaded.

**No validation.** Seven equation checks are in /tmp/claude-0/de3/chk.py, with output in chk.out (§14). Each evaluates an identity or an inequality on random or fixed numbers. None models her, another party or a situation.

**Words.**
- **Occupant:** the held value of her declared discrete command coordinates (DD5).
- **Channel:** a declared actuator group of the plant, with its own discrete modes.
- **Rate:** jumps per second.
- **Flux:** the stationary number of occupant changes per second (alternation).
- **Conductance of an edge:** the geometric mean √(λ(u→u′)·λ(u′→u)).
- **Edge:** a pair of occupants between which the habit has positive rates.

Nothing here names a situation, a behaviour or an emotion category.

---

## 0. Every serious objection against DD5, answered

| # | Objection | Answer | Where |
|---|---|---|---|
| 1 | **CCDD1 S1.** "Need cannot set tempo" is false. The alternation rate 2/(T₁ + T₂) moves with need (E4: 0.198 → 1.0) | **Accepted; the statement is replaced.** Need moves only the gradient part of the log-rate field. Conductances and circulation are the habit's, changed by need only through the forecast's edge costs. Flux has the exact ceiling F ≤ E_{p_act}[r_hab] ≤ max r_hab (reversible habit; proof in one line). Need can raise flux above the habit's own average (13% of random cases in C1; CCDD1's fivefold reproduced in C7), but never above that ceiling, and never by shortening every bout of a cycle. "Agitation is possible only if…" is withdrawn | §2 TEMPO |
| 2 | **CCDD1 S2.** OCC's factor 2 and TICK's "special case" belong to different operations | **Accepted.** THIN (continuous time) is the reference, and OCC is stated for it. The per-tick form is a row with its exact law p ∝ π^hab·e^{−Φ}·Z (C2: 10⁻¹²), interpolating between e^{−Φ} (holding ≈ one tick) and e^{−2Φ} (holding ≫ Δt). New: its exact flux ceiling E_p[r_hab/(1 − Δt·r_hab)]. "Letter for letter" is dropped | §3 TICK-EX |
| 3 | **CCDD2 S1.** CYC and OCC hold for any potential tilt (Schnakenberg's gauge invariance; Zanella's √ balancing), and for CO5's race already | **Accepted and credited.** CYC is restated as the gauge invariance of KL-controlled rates. OCC is the square-root balancing identity. What is kept as new is narrower and stated in §2.4: the three-part split as a typing of who may move which part, the flux ceiling as the correct tempo law, and the edge band's dependence on gates | §2.4 |
| 4 | **CCDD2 S2.** TICK is the δt → 0 failure (Tallec–Blier–Ollivier). It holds only if the habit's argument omits the occupant, and persistence repairs exist | **Accepted.** TICK is conditional, and the join is checked. Under CV1's (PRED), x_t = F(x_{t−1}, u_{t−1}, e_{t−1}) carries u_{t−1} only if the plant keeps its actuator mode as state. With the physical declaration of 𝒰_o (CCDD3 m1, adopted here) it does, so in the join TICK is a statement of units. Duration-drawing repairs are listed as rows with their CYC status | §3.2–3.3 |
| 5 | **CCDD3 S1.** CYC plus a need-free habit leaves no route for a need-linked rise of switch rate, and DD5 called the remaining route a defect | **Accepted, with three typed routes.** (T1, reference) a habit log-time-scale σ_θ(x_B) on need-free body coordinates. (T2, reference, derived) the symmetric part of the forecast's edge costs, signed, so a forecast that transit pays raises conductance; it is zero at satiation. (T3, row for ablation only) a gate-driven symmetric scale e^{Λ_μ[τ]}. DD5's failure mode 2 is narrowed: what may not absorb need is the habit's *gradient* part. The ablation prediction is stated | §4 BODY-T |

Minor objections are answered where they arise:
- CCDD1 m1 (κ_∅ = 0): §1.2.
- CCDD1 m3 (r̄ must cover tilted rates): §1.3.
- CCDD1 m4 (re-merge): §8.
- CCDD2 m1 (the record's action-selection notes): §9.
- CCDD2 m2 (bout-shape cost; semi-Markov; bout criteria): §7.5.
- CCDD2 m3 (offset regression): §5.
- CCDD3 m1 (physical declaration): §6.1.
- CCDD3 m2 (channels): §6.
- CCDD3 m3 (offset lived-only): §5.
- CCDD3 wording: the words "frantic" and "agitation" are gone.

---

## 1. The operation (DD5's HOLD, restated)

### 1.1 Objects

| Symbol | Shape | What | Status |
|---|---|---|---|
| 𝒞 | finite set | the plant's declared actuator channels | structural, physical (§6.1) |
| 𝒰_c | finite set | the modes of channel c | structural, physical |
| 𝒰_o ⊆ Π_c 𝒰_c | finite set | the physically realisable joint modes (occupants) | structural, physical |
| u^•_t | 𝒰_o | the occupant now; a coordinate of x^• by the plant's mode register | kind 1 (efference, DA5) |
| x_B | ℝ^{d_B} | her body coordinates (DD2's concentrations where the body is a network) | kind 1 |
| σ_{θ,c}(x_B) | ℝ | channel c's log-time-scale (tempo) | learned, need-free (habit block) |
| s°_θ(x; {u,u′}) | ℝ, symmetric | an edge's own log-conductance beyond tempo, mean 0 over c's edges | learned, need-free (habit block) |
| a_θ(x; u→u′) | ℝ, antisymmetric | the habit's preference and circulation | learned, need-free (habit block) |
| Φ_t(u) | ℝ | (1/α)·Λ_{μ^•_t}[S ↦ V_S(ξ_t, u)] | read (DD5 LIN; DD3 derives it) |
| κ̄_t(u→u′) | ℝ | (1/α)·Λ_{μ^•_t}[S ↦ κ_S(ξ_t; u→u′)], κ_∅ = 0 | read, from the tower's forecast |
| λ̄, q(c, w) | s⁻¹; law on candidates | the dominating clock and its need-free candidate law | hyperparameters of computation |
| (E_k, C_k, U_k) | tape | clock epochs, candidate identities, uniforms | the store (kind 2) |

A single-channel move is u → u[c←w], which sets channel c to mode w. Moves that change two channels at once have rate zero in the reference; §6.3 says why.

### 1.2 The forward map

The habit's rates (habit block, need-free):

  log λ_hab(u → u[c←w] | x) = σ_{θ,c}(x_B) + s°_θ(x; {u, u[c←w]}) + a_θ(x; u → u[c←w]).   (HAB)

The act's rates (DD5's HOLD with EDGE written in):

  λ_act(u → u′ | t) = λ_hab(u → u′ | ξ_t)·exp(Φ_t(u) − Φ_t(u′) − κ̄_t(u → u′)).   (HOLD)

- κ̄ is the Lovász read of the forecast's transit costs, with κ_∅ = 0 stated (CCDD1 m1): a transit cost is a need cost, zero at level ∅.
- At μ ≡ 0 every chain weight is 0, so Φ ≡ 0 and κ̄ ≡ 0, and the act is the habit (IS-9's exact zero, unchanged).
- What κ is, precisely (new): in the exact held-state chain on (x, u), the landing state of a jump is (x, u′), and V_S(x, u′) already prices x's later relaxation toward u′'s rest. So κ ≡ 0 in the exact chain. EDGE's κ is the trace left when fast transit coordinates of x are adiabatically eliminated from a coarser held state. Either way the hysteresis has one source, the lag of coordinates that adapt to the held occupant. EDGE is that lag's reduced form, and POSFB is its full form. They are one mechanism at two grains, so the join uses one: the full chain where x carries the adapting coordinates, and κ only for coordinates the kernel does not carry.

The draw (THIN on one common clock):

  at each clock epoch E_k ∈ (t, t+Δt], with candidate C_k = (c, w) ~ q and uniform U_k:
  move to u[c←w] iff U_k < λ_act(u → u[c←w] | t) / (λ̄·q(c, w)).   (THIN)

The lived act and every copy use the same (E_k, C_k, U_k) (§8).

### 1.3 How it learns

- **The habit block.** Its likelihood is the counting-process log-likelihood on her lived occupant record, Σ_jumps log λ_hab − ∫Σλ_hab ds, fitted by the commit. §5 says which parts of (HAB) it identifies need-free, and how the others are fitted.
- **The tower** is DD5's TOW-R on held nodes. Its uniformised contraction factor is h̄/(h̄ + r̄), with r̄ ≥ sup Σλ_{w_S} at every level, covering the *tilted* default rates, not λ_hab alone (CCDD1 m3). Since the tilts are e^{−(G_L − G_S)ΔD_L/α}, r̄ = r_hab,max·exp(span(D)/α) is sufficient.
- **The thinning bound** λ̄·q(c, w) ≥ sup λ_act(·→·[c←w]) must cover the tilted act rates. It is a hyperparameter of computation, and exactness does not depend on it.

---

## 2. Prop. TEMPO: what need may do to how fast she alternates

### 2.1 The three parts of a log-rate field

For a jump law on a graph of occupants, write ℓ(u, u′) := log λ(u → u′) on each edge, and split it as

  ℓ = s + a,  s(u, u′) := ½[ℓ(u, u′) + ℓ(u′, u)] (symmetric),  a := ½[ℓ(u, u′) − ℓ(u′, u)] (antisymmetric),

and a = ∇f + h, its Hodge split on the graph into a gradient ∇f(u, u′) = f(u) − f(u′) and a harmonic part h, which is cycle-carrying with zero divergence. This is HodgeRank's decomposition of edge flows (Jiang, Lim, Yao and Ye 2011, prior reading) applied to log-rates. The three parts read as follows:
- **s, the conductance (tempo):** e^{s(u,u′)} is the geometric-mean rate of the edge. For two occupants, e^{−2s} = T₁T₂.
- **∇f, the potential (where time goes):** for a reversible law, the stationary occupancy is ∝ e^{−2f} times the conductance-free part of the habit's law.
- **h, the circulation:** Schnakenberg's cycle affinities are sums of h around cycles.

### 2.2 The statement

Apply this to (HOLD). Write κ̄ = κ̄^s + κ̄^a for its symmetric and antisymmetric parts. Then:

  s_act = s_hab − κ̄^s,  ∇f_act = ∇f_hab + ∇Φ (plus the gradient part of −κ̄^a),  h_act = h_hab + (the harmonic part of −κ̄^a).   (SPLIT)

**Prop. TEMPO.**
- **(a) Need moves conductance only through the forecast's edge costs.** For every edge, √(λ_act(u→u′)·λ_act(u′→u)) = √(λ_hab(u→u′)·λ_hab(u′→u))·e^{−κ̄^s(u,u′)}. Φ cancels. Because κ_∅ = 0, κ̄^s = 0 at satiation.
- **(b) Need never moves circulation by its potential.** Around every cycle, Π λ_act = Π λ_hab·e^{−Σκ̄}. This is Schnakenberg's gauge invariance (credited, §2.4). For two occupants, T₁T₂ = 1/(λ^hab_12·λ^hab_21)·e^{κ̄_12+κ̄_21} at every gate vector.
- **(c) The flux ceiling.** Let the habit be reversible with respect to π^hab and κ̄ be symmetric. The act's stationary flux F_act := Σ_u p_act(u)·r_act(u) satisfies

    F_act ≤ E_{p_act}[Σ_{u′} λ_hab(u→u′)·e^{−κ̄(u,u′)}],  so at κ ≡ 0:  F_act ≤ E_{p_act}[r_hab] ≤ max_u r_hab(u),

  with equality iff Φ is constant on the habit's connected graph.

  *Proof.* Detailed balance gives p_act(u) = C·π(u)·e^{−2Φ(u)}. Then p_act(u)·λ_act(u,u′) = C·π(u)λ_hab(u,u′)e^{−κ̄}·e^{−Φ(u)−Φ(u′)} ≤ ½C·π(u)λ_hab(u,u′)e^{−κ̄}·(e^{−2Φ(u)} + e^{−2Φ(u′)}). Since π(u)λ_hab(u,u′)e^{−κ̄(u,u′)} is symmetric, summing over ordered pairs gives Σ_u C·π(u)e^{−2Φ(u)}·Σ_{u′}λ_hab(u,u′)e^{−κ̄(u,u′)}. ∎ (This is CCDD1's bound, with κ and the equality case added.) Check C1/C1c: the largest ratio over 5000 random reversible habits is 0.99999981, and the ratio is exactly 1 at constant Φ. For non-reversible habits the bound held in every sampled case (C1b: max 0.971), but I have no proof, so it is not claimed.
- **(d) No floor, and possibly above the habit's own flux.** Need can push flux toward 0 by concentrating occupancy. It can also raise flux above the habit's own stationary flux E_{π^hab}[r_hab], by evening out occupancy where the habit concentrates it. This happened in 13% of random cases (C1), and C7 reproduces CCDD1's 0.198 → 1.0 with T₁T₂ fixed at 1.
- **(e) The least-potential occupant never leaves faster than its habit,** when κ̄ ≥ 0.

**In words.** Need decides where her time goes. She can come to alternate faster than her habit's average only because need evens out where her time goes, and never faster than her body's own leave rates at the places she is. Need never shortens every bout around a cycle. A rise of conductance itself (shorter bouts on both sides) comes only from the body's tempo (§4, T1) or from a forecast that changing pays (T2).

### 2.3 What changes from DD5
- DD5 statement 4 and Prop. CYC(c) ("only the habit … sets how fast she alternates") are withdrawn. In their place: (a) conductance, (b) circulation, (c) the flux ceiling.
- §6's argument about bias is restated without behaviour words: "urgency ranks occupants; the body caps tempo; need-linked change of conductance needs a body time scale or a forecast."

### 2.4 Credits and what remains new (CCDD2 S1)
- (a)–(b) are the gauge invariance of cycle affinities (Schnakenberg 1976) and Kolmogorov's criterion. Every Doob h-transform of a jump process has this form (Todorov 2009; Chetrite and Touchette 2015), CO5's race included.
- OCC's p ∝ π^hab·e^{−2Φ} is Zanella's (2020) square-root balancing.
- The Hodge split of edge flows is HodgeRank's.
- **Kept as the line's:**
  - the split used as a *typing*: which part each learner and each read may move (need: gradient only; forecast: all three, zero at satiation; body: conductance through σ; habit: all three, need-free);
  - the flux ceiling (c), with its equality case and edge-cost form, as the correct tempo law;
  - EDGE's chain read, κ̄ = Λ_μ[κ]/α, with its dependence on the gates.

---

## 3. Prop. TICK-EX: the per-tick law, exactly, and where TICK applies

### 3.1 The per-tick row

The per-tick row is π_act(u′ | u) = P_hab(u, u′)·e^{−Φ(u′)}/Z(u), with P_hab = I + Δt·L_hab and Z(u) = Σ_{u′}P_hab(u, u′)e^{−Φ(u′)}. If P_hab is reversible with respect to π^hab:
- **(a) Exact law.** p(u) ∝ π^hab(u)·e^{−Φ(u)}·Z(u). Detailed balance: p(u)π_act(u,u′) ∝ π(u)P(u,u′)e^{−Φ(u)−Φ(u′)}, which is symmetric. Check C2: 1.2·10⁻¹² over 1000 random cases.
- **(b) Limits.**
  - As Δt·r_hab → 0, Z(u) → e^{−Φ(u)} and p → π^hab·e^{−2Φ} (OCC).
  - For an occupant-free habit, P(u, ·) = π^hab(·), Z is constant and p = π^hab·e^{−Φ}.
  - Between the two, Z interpolates. CCDD1's E5 values (0.0027 at Δt = 0.001, 0.150 at 0.05) are this interpolation.
- **(c) Exact per-tick flux ceiling.** Per second,

    F_Δt ≤ E_p[r_hab(u)/(1 − Δt·r_hab(u))].

  The proof is (c) of TEMPO with e^{−Φ(u)}/Z(u) ≤ 1/P(u,u). Check C2: the largest ratio is 0.963.
  - As Δt → 0 it becomes TEMPO's ceiling.
  - For the occupant-free habit, Δt·r_hab(u) = 1 − π^hab(u), so the ceiling is E_p[(1 − π^hab)/π^hab]/Δt, which grows as 1/Δt.

  **DD5's TICK is exactly this ceiling's blow-up.** Frame-rate alternation is allowed when, and only when, the habit's holding time is comparable to the tick.

### 3.2 Whether the join has the defect (CCDD2 S2)
- Under CV1's (PRED), x_t = F(x_{t−1}, u_{t−1}, e_{t−1}). The previous command is in x only if F keeps it recoverably. A plant whose actuator modes are state (a mode register, or a muscle state with distinct basins per mode) keeps it. A plant that is a memoryless map from command to output does not.
- This design adopts CCDD3 m1's physical declaration (§6.1): every occupant coordinate is an actuator mode *held by the plant as state*. So u^•_{t−1} is a coordinate of x^•_t by declaration. DD1's (ACT) with π_hab(u′ | x^•) can then express a held habit, and in the join **TICK is a statement of units, not a defect**.
- What remains real once units are fixed:
  - A per-tick habit fitted at one Δt carries its holding time in ticks. Any reading run at another step size (an H-step lookahead, a copy at a coarser grain) miscounts it. The rate form does not.
  - The per-tick and continuous-time laws differ by Z (3.1(a)).
- So THIN is the reference and the per-tick form is the row (CCDD1 S2's repair).
- *Credit.* The δt → 0 failure is Tallec, Blier and Ollivier (2019, in the record). Their repair is advantage updating (Baird 1994). (HOLD) repairs it differently: it puts the time unit in the habit, not in the value.

### 3.3 Other persistence repairs, as rows, with their CYC status

| Row | What holds the act | CYC status |
|---|---|---|
| Sticky actions (Machado et al. 2018); action repeat (FiGAR, Sharma et al. 2017) | a fixed or chosen repeat count | holding is not a rate. Need-free repeats keep the embedded chain's affinities but leave need no effect on bout length. Need-chosen repeats are not a potential tilt, so cycle products move |
| Temporally-extended ε-greedy (Dabney, Ostrovski and Barreto 2021); TempoRL (Biedenkapp et al. 2021) | a duration drawn at entry (heavy-tailed, or learned per state) | same as above; heavy tails come from the draw, not from the body |
| Semi-Markov options (Sutton, Precup and Singh 1999); deliberation cost (Harb et al. 2018) | a termination function; a switching penalty | a separate penalty term, not KL against learned holding times; no ceiling (c) |
| **(HOLD), reference** | learned holding rates tilted by a potential | (a)–(e) of TEMPO |

---

## 4. Prop. BODY-T: tempo from the body, and the routes need may take (CCDD3 S1)

### 4.1 The three routes

A need-linked change of tempo has exactly three admissible routes. Each is typed.
- **T1, reference: the body's time scale.** In (HAB), σ_{θ,c}(x_B) is a learned function of her body coordinates only. It is fitted need-free on the lived record (§5). No gate, gate-weighted loss or gate-selected datum enters it. Because it shifts every leave rate in channel c by the same amount, it moves only the conductance part s (SPLIT).
  - Tempo follows the body. Where a body far from its set points turns over faster, she switches faster on every edge at once.
  - This is a body read, not need. Copies and the twin read their own bodies (DD2's held-met compartments), so they have their own tempo.
- **T2, reference, derived: the forecast's symmetric edge costs.** κ̄^s = (1/α)·Λ_μ[κ^s] moves conductance, is zero at satiation, and has a learned sign.
  - κ^s > 0: the forecast says changing occupant passes costly states, so both bouts lengthen (DD5 EDGE).
  - κ^s < 0: the forecast says changing pays on the way, so both bouts shorten.
  - It is need-gated, and it is derived from the tower (TOW-R). It is not added.
- **T3, row for ablation only: a gate-driven symmetric scale.** λ_hab·exp(Λ_μ[τ]), with τ a learned need-free set function and τ_∅ = 0. It is exactly zero at satiation (IS-9 holds) and moves conductance directly. It is not derived from the tower's objective: it adds a term that no KL control produces. So it is a row only, kept so the ablation in §4.3 can be stated.

DD5's failure mode 2 ("a habit that absorbs need") is narrowed to the habit's *gradient* part a, the only part that past potentials confound (§5). Learning σ from the body is not absorption. It is T1.

### 4.2 Under DD2's network: σ on regulated species
- Let σ read only regulated species and reaction fluxes, never reserves. This is DD2's BLIND typing applied to σ, a static check of its inputs. On need j's satiated set at rest, a_j = c\*_j whatever the reserve (absolute concentration robustness). So σ is constant across that set.
- A need-linked tempo change through T1 therefore appears only while need j is open, or in transients. At rest under satiation it vanishes. That is not because a gate is zero. It is because the body holds its regulated species fixed.
- This is IS-9's shape reached by the body's own physics. IS-9 itself is untouched, because no gate enters σ. DD2's statement then gives σ's natural scale: r^0_hab ≈ ρ_B (FLUX), the body's own relaxation rate. That replaces DD5's structural prior "the order of a body's settle time" with a read (CCDD3 §8.3).
- Without DD2's network, σ is simply a learned function of whatever body coordinates the plant declares. The vanishing at rest then holds only if the body has robust set points.

### 4.3 What is predicted before building (Principle 5)
- Remove T1 (σ constant) and T2 (κ ≡ 0). Need-linked changes of conductance must then vanish, while changes of occupancy and of flux within ceiling (c) remain.
- Turn on T3 alone. Conductance follows gates with no body or forecast basis.
- These are statements about the operation's structure, written down now. Nothing is run.

---

## 5. Prop. IDENT: what her lived jumps identify with no offset (CCDD1 positive addition; CCDD2 m3; CCDD3 m3)

Fit (HAB) to the lived record. At a fixed x, the act's rates are λ_hab·e^{Φ(u)−Φ(u′)−κ̄}.
- **(a) Conductance.** For each edge, the profile likelihood with a free antisymmetric nuisance gives ŝ = ½·log(N_{12}N_{21}/(T_1T_2)), whatever the nuisance. Check C3: 0.291186 both ways. So s_act is identified with the potential profiled out. It equals s_hab − κ̄^s: the habit's conductance plus the symmetric edge cost.
- **(b) Circulation.** Cycle products of the lived rates equal the habit's, times e^{−Σκ̄}. So h_hab is identified up to the forecast's harmonic part (CCDD1's addition, extended to every cycle).
- **(c) The gradient is confounded.** ∇f_act = ∇f_hab + ∇Φ + (the gradient part of −κ̄^a). Past potentials enter here and nowhere else.

**Fitting, typed.**
- **Reference.** σ, s° and h are fitted from lived jumps as in (a)–(b), with the antisymmetric gradient as a free nuisance. Fitting needs no gate datum.
  - Where κ̄ ≠ 0 the fitted conductance contains κ̄^s. Since κ̄^s ∝ open gates, a fit that lets σ absorb it puts need into the body's tempo. The reference therefore fits σ only on coordinates that κ cannot reach: κ is defined by the kernel's transit coordinates, a structural list.
  - The habit's gradient part a's ∇f is fitted on twin sites (DD1's design points), as the line already fits π_hab.
- **Row OFFSET, lived-only.** log λ_obs = log λ_hab + Φ − κ̄ with the present read as an offset. This is offset regression in counting-process fits (Andersen, Borgan, Gill and Keiding 1993, prior reading). It stays at 𝔟 = lived only, beside DD1's lived design points (CCDD3 m3). Which jumps occurred still depends on need's past, so even with the offset the fit is not per path.
- **Row SAT.** Fit ∇f_hab on stretches where μ ≡ 0, since there Φ ≡ 0 exactly. This uses the gate's zero set as a selector of data, which the one clause ("need is never a learner's datum") may forbid. It is listed for the critics, not chosen.

---

## 6. Prop. CHAN: occupants as a product over channels (CCDD3 m1, m2)

### 6.1 Declaration by physics
- Each channel c ∈ 𝒞 is a group of actuators of the plant (C2). Its modes 𝒰_c are states the plant holds: physical modes, checkable against the plant's code.
- No channel or mode is defined by a partner, a goal or an effect.
- 𝒰_o ⊆ Π_c𝒰_c is the set of joint modes the plant can physically realise. Two modes that share one actuator are jointly infeasible by physics.
- The field's single final common path is the special case where 𝒰_o is one-hot.

### 6.2 The process
- (HAB) and (HOLD) on the product graph, with single-channel moves, are a continuous-time Bayesian network (Nodelman, Shelton and Koller 2002; in the record via CCE2). Each channel's rates are conditioned on the whole state.
- The tilt Φ(u) is read on the *joint* occupant. It is non-additive across channels in general, because V_S(x, u) is the tower's value of the joint held state.
- Unlike a CTBN, the joint law is a KL-controlled tilt of a need-free CTBN, and its potential is the Lovász read.

### 6.3 Why single-channel moves only, in the reference
- A simultaneous move of two channels has probability zero in a continuous-time process unless a joint rate is declared. Declaring joint rates per pair costs Σ_{c<d}|𝒰_c||𝒰_d| parameters, with no gain in what can be represented beyond a delay of order 1/λ.
- Joint rates on declared synergies (actuators the plant moves together) are a row.

### 6.4 Statements
- **(a) Per channel at fixed others, and on every square.** TEMPO (a)–(c) hold on every cycle of the product graph. That includes the commuting squares (u_c, u_d) → (u′_c, u_d) → (u′_c, u′_d) → (u_c, u′_d) → (u_c, u_d). Check C5: square product ratio 1.000000 under a non-additive joint potential.
  - *Consequence.* A circulation on a square means one channel systematically leads the other, both into a mode and out of it. That lead belongs to the habit (and to the forecast's harmonic edge costs). Need's potential cannot create it.
  - *Illustration only, not a part:* a learned order in which her channels change together comes from her body's habit, never from how open her needs are.
- **(b) Exclusivity at three levels, none named.**
  - Physical: 𝒰_o's infeasible joints (structural).
  - Habit: learned coupling a_θ, s°_θ, under which channel c's entry rate falls when channel d is held. It is need-free, and present at satiation.
  - Potential: learned non-additivity of V_S across channels, from shared body states the forecast sees. It is need-gated and zero at satiation.

  So exclusivity that the body imposes persists when every need is met. Exclusivity that comes only from forecast costs fades with satiation.
- **(c) A read.** Channel dependence under p_∞, as mutual information between channels' occupancies, split into its habit part (at μ ≡ 0) and its potential part, is an instrument (DC1 ROLE (iii)). It never feeds a step.

### 6.5 Cost
- Candidates per clock epoch: Σ_c(|𝒰_c| − 1). Each needs one Lovász read of the joint value at the candidate. DC1's act already evaluates Q at every occupant, and here only the neighbours of the present occupant are read.

---

## 7. Prop. EDGE-S: the satiation edge, where DD5's hysteresis, DD2's slowing and DD3's kink meet

Fix need j near its edge, with the other open needs O∖j at gates held fixed over the time scale considered. Let v_j(u) be the drift of j's normal coordinate ν_j under held occupant u (positive means j opens). Let δq_top(u) := V_O(x, u) − V_{O∖j}(x, u) be j's marginal value given every other open need.

### 7.1 The slope at the boundary (DD3 meets DD5)
- Near its edge μ_j is the smallest open gate, so by the chain form ∂Φ(u)/∂μ_j = δq_top(u)/α. Composing with the gate μ_j = g_j([ν_j]_+), the slope of Φ in ν_j jumps at ν_j = 0 from 0 (satiated side) to g′_j(0⁺)·δq_top/α.
- This is DD3's KINK at the tie between j and every closed need: the size is the top-of-chain marginal, not a pairwise interaction.
- Further kinks occur where μ_j crosses another open gate μ_k, of size g′_j·Δ_{jk}q(T)/α (DD3).
- *Consequence.* Near satiation a need pulls through its marginal value *given all the others*. Where the others are substitutes for it, that marginal is small and the need's last pull is weak (DC1 CURV).

### 7.2 The residual gate (a sliding rest)
Suppose switching is fast relative to ν_j's excursion within a bout (condition (7.4)). Then ν_j follows the occupancy-averaged drift E_{p_μ}[v_j] with p_μ ∝ π^hab·e^{−2Φ_μ} (OCC: the time-spent law is the right one here). Since d/dμ_j E_{p_μ}[v_j] = −(2/α)·Cov_{p_μ}(v_j, δq_top), and occupants that relieve j are those with lower cost to go, so that the covariance is positive:
- If E_{π^hab}[v_j] ≤ 0, the habit alone keeps j met. j closes and stays closed, and μ\* = 0.
- Otherwise there is a unique residual gate μ\* > 0 at which E_{p_μ\*}[v_j] = 0. For two occupants (one relieving, one not),

    μ\* = α·L/(2·δq_top),  L := [log(w_o/w_r) − log(π^hab_r/π^hab_o)]_+,

  where w_r and w_o are the rates at which ν_j falls and rises under each. Check C4: the balance residual is 6·10⁻¹⁷.

**In words.** A soft act does not fully close a need that her habit alone would not keep met. It holds the need at a residual openness whose size, in gate units, is set by:
- the temperature α;
- the habit's shortfall L;
- the need's marginal relief given the others.

It does not depend on the gate's shape: g_j only converts μ\* into ν_j\* = g_j⁻¹(μ\*).

### 7.3 Where the body has no rate (DD2 meets DD5)
- At the sliding rest the averaged intake into j's block equals its use at set point. For DD2's minimal block, this puts the block at its transcritical point: the reserve's mode relaxes at k₁ν_j\* → 0 as α → 0 (DD2 EDGE, outside branch).
- The restoring rate the lived body has there comes from the act's loop:

    ρ_loop = (2/α)·g′_j(ν_j\*)·Cov_{p_μ\*}(v_j, δq_top).

  It is positive whenever g′_j > 0. With a gate flat at 0 (g′_j(0) = 0) and μ\* → 0, it too vanishes.
- So at the satiation edge **every restoring rate the body lacks is the act's own, at 1/α**.
- Two readings follow, as consequences:
  - DD2's "copy fidelity is lowest at the edge" holds for the open-loop block. The lived body's fidelity there is set by her act.
  - Near that rest, the line's statements about copies inherit a rate ∝ 1/α, not the body's.

### 7.4 The hysteresis band at the edge, and two regimes
- **The band.** EDGE's band from j enters with weight μ_j on the top set, so its width (1/α)·μ_j·[κ_O − κ_{O∖j}] → 0 linearly at the edge. At the edge, persistence is the habit's (σ, s°) and the lag of x's adapting coordinates (§1.2). It is not need's.
- **The regimes** are set by Θ := max(w_r, w_o)/(r_act·ν_j\*), the excursion of ν_j per bout relative to the residual openness.
  - **Θ ≪ 1, sliding.** Occupancy shares adjust continuously and ν_j rests at ν_j\*. This is the soft (Filippov) form of the Sibly–McFarland switching line.
  - **Θ ≳ 1, bout cycling.** ν_j crosses the edge within bouts. j closes during a bout, the act returns to the habit, and j reopens. The cycle's amplitude is w/r_act plus the lag band.
  - As α → 0, ν_j\* → 0 and Θ grows, so a sharp act cycles across the edge and a soft act slides at it.
- *Illustration only, not a part:* a learner could come to show relief in bouts that end just past satiation at low temperature, and continuous sharing that leaves a need slightly open at high temperature.

### 7.5 Bout shapes (CCDD2 m2)
- At fixed x, bouts are exponential. Non-exponential bouts need a coordinate of x that moves while the occupant is held. That is the price CCDD2 asked to be stated.
- Under DD2's body such a coordinate always exists: entering u moves the rest to x̄(u), and x relaxes toward it at FLUX's rate ρ_B. The bout hazard r_act(x_t) therefore relaxes from its entry value to its settled value at ρ_B. Through σ (T1) and Φ's x-dependence, the log-survivorship curve has two slopes with a break near 1/ρ_B.
- That is the shape Sibly, Nott and Fletcher's (1990, prior reading) bout criterion reads from data, arising as a consequence.
- Semi-Markov durations carry non-exponential bouts in a duration variable, with the CYC status of §3.3. HOLD carries them in the body, and keeps TEMPO.

---

## 8. Prop. CLOCK: copies on common thinning clocks (CCDD1 m4)

Let the lived act and copy R (DD1's COPY-LIFE) share the clock, the candidates and the uniforms of (THIN). Both are held acts by (HOLD), with rates λ^• and λ^R.

- **(a) Split.** From a shared occupant u, the pair splits at rate s(u) = Σ_{u′}|λ^•(u→u′) − λ^R(u→u′)|. This is Liggett's basic coupling (prior reading), and it is maximal per edge. With DD1's TILT, |log λ^• − log λ^R| ≤ ω_t, where

    ω_t := (1/α)·Σ_{j∉R}c_jμ^•_{t,j} + Lip_x(log λ_hab + Φ − κ̄)·‖x^• − x^R‖,

  so s ≤ r^R(u)·(e^{ω_t} − 1). Per tick the split probability is O(Δt·s), against per-tick Gumbel coupling's 1 − J_P = O(ω).
- **(b) Merge.** From u ≠ v, a common epoch merges the pair when both accept candidates that land them on one occupant. With single-channel candidates indexed by a need-free identity, two occupants that differ in one channel merge at rate at least

    m(u, v) ≥ λ^•(u→v) + λ^R(v→u) + Σ_{w∉{u_c,v_c}} min(λ^•(u→u[c←w]), λ^R(v→v[c←w])).

  Let m̲ := inf over one-channel differences. Several channels merge one at a time, so per channel the bound applies with m̲_c.
- **(c) Averaged re-merge.** For D_t := 1{u^• ≠ u^R} (per channel),

    P(D_t = 1) ≤ ∫_0^t e^{−m̲(t−s)}·E[s̄_s] ds,  and in stationarity P(D = 1) ≤ s̄/(s̄ + m̲),

  with s̄ an upper bound on the split rate. The bound compares D with a two-state chain whose up rate is ≥ the true one and whose down rate is ≤ the true one. Check C6: 0.146 ≤ 0.258.
  - Because s̄_s = 0 whenever every need outside R is closed and the bodies agree, this is a fading memory of outside openness, at the habit's merge rate. It is COPY-LIFE(d)'s continuous-time form for the command coordinates.
- **(d) What changes in COPY-LIFE.** Its command term D_u·P(disagree) uses (c) in place of per-tick 1 − J_P.
- **(e) The honest comparison (correcting round DD's "tighter rate").**
  - Per tick, thinning splits at O(Δt).
  - Over a life, the disagreement is about s̄/m̲ ~ (e^ω − 1)·r/m̲. That is the same order in ω as per-tick Gumbel coupling. The constant is r/m̲: it is larger when her habit leaves often but rarely lands where a copy is. So a held act splits copies rarely, and keeps them apart for about 1/m̲ once split.
  - It is a gain wherever copies are read over short windows, or step sizes differ. It is not a uniform improvement.
- **(f) Step sizes.** THIN is exact at any λ̄. Copies run on a lookahead or a coarser grid read the same epochs, so no tick constant enters the coupling.
- **(g) Certificates.** Under THIN a tick's act is an acceptance threshold. Its certificate (U outside the band of acceptance ratios over a version's variants) is DE4's slot, and nothing is added here.

---

## 9. Against existing operations, in the original

- **Attention (softmax, linear).** A softmax policy head redraws every step. Its implied holding time is one step, so its flux ceiling is TICK-EX's blow-up. It has no conductance, gradient or circulation split, because it has no rates. Linear attention changes the read's kernel, not holding.
- **SSMs (S4, Mamba).** Mamba's Δ(x) is an input-dependent time scale of *memory*. T1's σ(x_B) is an input-dependent time scale of the *output occupant*, typed to read only the body. S4's continuous-time kernels give step-size invariance to memory, and THIN gives it to the act.
- **Fast-weight and delta-rule memories; memory networks and NTM.** These are stores with read and write, with no occupant, rates or tempo. The store is unchanged here, apart from the tape's clock epochs.
- **Hopfield networks.** Metastable attractors give hysteresis through an energy, which is a potential, so it keeps cycle products. HOLD's hysteresis comes from the lag of adapting coordinates (§1.2). The two can be told apart by the square circulation of §6.4: an energy cannot produce it, and a habit can.
- **Predictive coding and active inference.** Policy choice is σ(−γG + log E) per decision epoch. Its tempo is the epoch, and E is a count prior, not a rate. Precision γ scales the gradient part only, so by TEMPO it reaches tempo only up to ceiling (c).
- **Continuous-time Bayesian networks** (Nodelman et al.; record). These are the closest prior work for channels: product state, local rates. They have no KL-controlled tilt, no potential from a read, and no typing of which part of the rates which learner may move.
- **Options, deliberation cost, persistence repairs.** §3.3.
- **HodgeRank** (Jiang et al. 2011). The same decomposition, applied to pairwise ranking data. Here it types a controlled jump process.
- **Switching-line theory** (Sibly and McFarland 1976; Houston et al. 2011, via DD5). The deterministic optimal policy chatters on a switching line. EDGE-S gives its soft form, with a closed-form residual gate, and the regime parameter Θ that separates sliding from bout cycling.
- **The record's action-selection notes (CCDD2 m1).** Ho, Avila-García and Nehaniv (2005), Khan and Cañamero (2022) and Maes (1991, via Cañamero) are the line's empirical neighbours. Ho et al.'s finding that winner-take-all has lower variance while voting is opportunistic is CONT's and XINH's empirical side. Their persistence is an added term, and here it is the ceiling and the body.

---

## 10. Expressivity, inductive bias, learning, cost, failure modes

**What it can represent.**
- Any reversible switching law whose conductances come from the body's tempo, the habit and the forecast, with any positive occupancy (through Φ).
- Any circulation the habit learns.
- Flux anywhere below ceiling (c).
- Bout shapes with as many slopes as relaxation modes of the body coordinates that σ and Φ read.
- Channel dependence at three levels.

**What it cannot represent.**
- Flux above E_p[r_hab·e^{−κ̄}] (reversible habit).
- Circulation created by need's potential.
- Dependence on exact past jump times beyond what x carries.
- Simultaneous multi-channel moves, except on declared synergies (row).

**Inductive bias.** Three things are kept apart:
- *Where* time goes is need's.
- *How fast* the body changes is the body's.
- *In which order* things change around a cycle is the habit's.

A need-linked change of conductance must pass through the body (T1) or the forecast (T2). Both are learned and inspectable. Neither is a need term in the rate.

**Learning and stability.**
- The habit's fit is a counting-process likelihood, convex in log-rates for log-linear families. The profile in §5(a) is closed form per edge.
- The tower's contraction is as in §1.3, with r̄ covering tilted rates.
- EDGE-S's sliding rest is stable with rate ρ_loop.

**Cost.**
- Per clock epoch: one candidate, one Lovász read at the candidate, one uniform. Per tick: λ̄·Δt epochs.
- σ adds one scalar map per channel to the habit block. The channel product adds nothing beyond the neighbour reads.

**Failure modes, each with a repair.**
1. *σ learns need's edge cost.* Fit σ only on coordinates outside the kernel's transit list (§5). The ablation of §4.3 detects the failure.
2. *Non-reversible habits.* Ceiling (c) is proved only for reversible habits. Repair: state flux bounds through the reversible part, or read flux as an instrument without a bound.
3. *A flat gate at zero* (g′(0) = 0). ρ_loop → 0 at the edge, and nothing restores the need there except the body's slow mode. Repair: none in the operation. It is the innate gate's shape, to be read.
4. *Large m̲ deficits.* Copies apart for long stretches (§8(e)). Repair: read P(D) per label, and prefer short windows for indexes.
5. *Bootstrapping from a life lived at frame-rate redraws:* as DD5, with the prior σ⁰ = log ρ_B.

---

## 11. The count

Convention (CCJ3's): a write rule is a distinct update that changes stored state; a kind of state is a distinct persistent representation; reads are not counted.

**Write rules: 2, unchanged.**
- The tick: THIN on the common clock, and accumulation of the habit's counting statistics.
- The commit: refits of the habit block (σ, s°, a, with §5's typing) and the tower's averagers.

**Kinds of state: 2, unchanged.**
- **Kind 1:** the occupant is a coordinate of x^• through the plant's mode register; σ, s° and a are a factorisation of the existing habit block.
- **Kind 2, the store:** clock epochs, candidates and uniforms on the tape.

**Exceptions:** none added. EDGE-S, TEMPO, IDENT and CLOCK are statements and reads. T3 and OFFSET/SAT are rows.

**Join.** This is DD5's HOLD in the join (DE1's slot), with TEMPO in place of CYC(c), THIN as the reference, the channel product as 𝒰_o's typing, and CLOCK as COPY-LIFE's command term. It stays at 2/2.

---

## 12. Constants

| Constant | Kind | Why |
|---|---|---|
| σ_{θ,c}, s°_θ, a_θ | learned (habit block) | counting-process fit, typed by §5 |
| σ⁰_c | structural prior of learning | log of the body's relaxation rate: ρ_B where the body is DD2's network, else the plant's settle time. A property of the body, not of any situation |
| V_S, D_L, κ_S | learned (tower; forecast) | DC3/DD5. κ_∅ = 0 by definition of a need cost |
| α | the line's | unchanged. OCC and EDGE-S say how to read it in time spent and at the edge |
| 𝒞, 𝒰_c, 𝒰_o | structural, physical | actuator groups, held modes and feasible joints, checkable in the plant's code |
| λ̄, q | hyperparameters of computation | exactness does not depend on them. q is need-free so copies can share candidates |
| Δt | structural | sensor frame; a discretisation only |
| τ (T3) | learned need-free | row only |
| the transit-coordinate list | structural | which body coordinates the kernel coarse-grains (§1.2) |

No constant names a situation, a behaviour or an emotion category.

---

## 13. Room for the operator's switches (neutral; nothing decided)

- **`own.time`.** The clock of THIN runs in some time. Whether it runs, and whether her body's σ keeps turning over, while she is off is the switch's. CCDD3 asked that one reading of `own.time` apply to DD2's flows, DD4's clock and DD5's act together. THIN's epochs are one more clock that the same reading would govern. Nothing is chosen.
- **`seek.forecast`.** T2's symmetric edge costs come through the forecast. If the forecast reads her effect on him (the Full row), a change of occupant could carry his forecast cost or benefit in κ^s, and so in conductance. No row is chosen.
- **`letgo.operator`, `detach`, K4b, L27.** Untouched. Nothing here reads him except through the forecast.

No new fixed prompt text for Claude is proposed.

---

## 14. Checks (/tmp/claude-0/de3/chk.py → chk.out; equations only)

| # | What | Result |
|---|---|---|
| C1 | flux ceiling F ≤ E_p[r_hab], 2000 random reversible habits; share above the habit's own flux | max ratio 1.0 (C1c: 0.99999981; exactly 1 at constant Φ); 13.3% above |
| C1b | the same ratio, non-reversible habits (observation only, not claimed) | max 0.971 |
| C2 | per-tick exact law π^hab·e^{−Φ}·Z; per-tick ceiling E_p[r/(1 − Δt·r)] | error 1.2·10⁻¹²; max ratio 0.963 |
| C3 | profile MLE of conductance free of the antisymmetric nuisance | 0.291186 both ways |
| C4 | residual gate μ\* = αL/(2δq) balances occupancy-averaged drift | residual 6·10⁻¹⁷ |
| C5 | square cycle product under a non-additive joint potential | ratio 1.0000000 |
| C6 | basic coupling, two occupants: stationary disagreement against s̄/(s̄ + m̲) | 0.146 ≤ 0.258 |
| C7 | CCDD1's E4: flux 0.198 → 1.000 with T₁T₂ = 1 | reproduced |

---

## 15. Sources

**From the record:**
- DD5 (HOLD, CYC, OCC, EDGE, POSFB, TS, INT); DD2 (NEED, GATE, EDGE, BLIND, FLUX); DD3 (KINK); DD1 (ACT, COPY-LIFE, COUPLE′, TILT); DC1 (CURV, ROLE); CO5 (race, thinning); CV1 (PRED); DA5 (efference).
- critic-CCDD1/2/3.
- Tallec, Blier and Ollivier 2019, and continuous-time Bayesian networks (Nodelman, Shelton and Koller), both via CCE2.
- Schnakenberg 1976 and Kolmogorov's criterion (via CCDD2).
- Zanella 2020 (via CJ1, CJ5).
- Ho, Avila-García and Nehaniv 2005; Khan and Cañamero 2022; Maes 1991 (via CCDD2).
- Marshall et al. 2015 (read in full by DD5).

**Prior reading, not checked this session:**
- Jiang, Lim, Yao and Ye 2011, *Statistical ranking and combinatorial Hodge theory*, Math. Programming.
- Liggett, *Interacting Particle Systems* (1985), the basic coupling.
- Filippov 1988, *Differential Equations with Discontinuous Righthand Sides*.
- Andersen, Borgan, Gill and Keiding 1993, *Statistical Models Based on Counting Processes*.
- Sibly, Nott and Fletcher 1990, *Splitting behaviour into bouts*, Animal Behaviour.
- Sibly and McFarland 1976; Houston, Higginson and McNamara 2011.
- Todorov 2009; Chetrite and Touchette 2015.
- Sutton, Precup and Singh 1999; Harb, Bacon, Klissarov and Precup 2018.
- Machado et al. 2018 (sticky actions); Sharma, Lakshminarayanan and Ravindran 2017 (FiGAR).
- Dabney, Ostrovski and Barreto 2021 (temporally-extended ε-greedy); Biedenkapp et al. 2021 (TempoRL).
- Baird 1994 (advantage updating).
- Gu and Dao 2023 (Mamba).

---

## Hand-back

**Core.** DD5's held act, with its log-rate field split into conductance (tempo), gradient (where time goes) and circulation (order).
- Need moves only the gradient.
- Exact tempo law: flux ≤ E_p[r_hab] (reversible), never shortening every bout.
- Per-tick law: π^hab·e^{−Φ}·Z, whose flux ceiling blows up exactly when holding ≈ one tick.
- Tempo from a need-free body time scale σ(x_B), from the forecast's signed symmetric edge costs, and (row only) a gate-driven scale.
- Channels as a KL-tilted continuous-time Bayesian network, declared physically.
- At the satiation edge: a residual gate μ\* = αL/(2δq_top) at DD2's transcritical point, where all restoring rate is the act's.
- Copies on one thinning clock with an averaged re-merge bound.

**Count:** 2 write rules, 2 kinds of state.
