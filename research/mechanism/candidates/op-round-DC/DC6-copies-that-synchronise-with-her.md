# DC6: Copies that synchronise with her. A label's body copy is her own body program driven by the same world and the same tape. It differs from her only through what the needs outside its label did. Where her regulated body forgets old commands, the copy forgets them too. So the copy's distance from her lived body is bounded by an exponentially weighted memory of how open the outside needs were *recently*, at a rate set by the body's own regulation and the act law's softness. The bound is never a constant over the whole life. Where the body has no regulation, there is no such bound, and the copy is held only by the body's range and by joint-saturation events that re-merge it exactly. The coupling is a Gumbel-max structural counterfactual (Oberst and Sontag 2019). Its agreement with her draws is at least e^{−ω/2} per tick, where ω is the outside tilts' oscillation. (1 − TV)/(1 + TV) is the worst-case guarantee, not a cap on any pair. A one-sided sequential coupling is a row. When open sets outnumber labels, the carried copies form a static family: every set up to order r, with Möbius extrapolation above it. That family is exact per path, with an error of second order where needs interact. Keys are the margin's normal coordinates, so two-sided needs have no atom either. Copy keys and static deletion are set side by side at the strict body cell: under deletion, the share of keyed reads is the minimum gate over the needs that reach the key. 2 write rules, 2 kinds of state.

Designer DC6, round DC (a deepening round; full pace), 2026-12-14. Slot (00-brief.md, DC6 row; deepens DB6): *copies over a life, with an honest coupling. A contraction or synchronisation bound on how far a copy drifts from her actual body, from the body's own regulation. The coupling as a Gumbel-max counterfactual, with worst-case and per-pair agreement stated. Which copies to carry when open sets outnumber labels. Copy keys against deletion at the strict body cell, with the share of keyless reads. Credit ICE and outshining; the prior pull stays open.* Also binding: answer every serious objection the three DB critics raised against DB6.

**Read (binding).**
- Round DC's 00-brief.md; problem-core-operation.md.
- report.md: the summary after round DB and Report 104.
- DB6 in full.
- DB2 §§1, 4.4 (COARSE), STATIC; DB3's (ACT) and its copy reads.
- critic-CCDB1.md §§0, 2.3, 6, 7; critic-CCDB2.md §§1, 7, 8.2; critic-CCDB3.md §§4.2, 7, 8.4, 11.

**Independence.** I read no other round-DC design.

**Primary sources checked this session** (web search; records and abstracts only; nothing downloaded):
- Oberst, M. and Sontag, D., *Counterfactual off-policy evaluation with Gumbel-max structural causal models*, ICML 2019, PMLR 97: 4881–4890 (arXiv 1905.05824). Counterfactual stability, and the Gumbel-max SCM that satisfies it.
- Murnane, K., Phelps, M. P. and Malmberg, K., *Context-dependent recognition memory: the ICE theory*, J. Exp. Psychol. General 128 (1999): 403–415. Item and context integrated in an ensemble and matched against a cue.
- Angeli, D., *A Lyapunov approach to incremental stability properties*, IEEE TAC 47(3) (2002): 410–421. Incremental (input-to-state) stability: trajectories stable with respect to one another.
- Flandoli, F., Gess, B. and Scheutzow, M., *Synchronization by noise*, Probab. Theory Relat. Fields 168 (2017): 511–556. Sufficient conditions under which a common noise synchronises trajectories of a random dynamical system.

Everything else is in the record (marked so) or prior reading (§13).

**No validation.** I ran no simulation, scripted partner, gate or benchmark. Six equation checks are in /tmp/claude-0/dc6/checks.py, with output in checks.out (§12). Each evaluates an inequality or identity on random numbers or a two-coordinate affine map. None models her, another party or a situation.

**Words** (as in DB6).
- "Per path": hold the world record W and the tape U fixed and rewrite a need's whole past; the quantity does not change.
- "The copy" x^{[R]}: her body run under the act law tilted only by the needs in R, on the shared tape and the shared world inputs.
- "Lived" (•): read on her actual body.
- "Gap": Δ^{¬R}_t := x^{[R]}_t − x^•_t, extended to the class-1 belief copies the act law reads (CCDB1 m3).

---

## What this design is, in ten statements

1. **The gap obeys one recursion (Prop. GAP).** The copy and her lived body are the same closed loop F^{[R]} driven by the same world input and tape, except for one injection per tick. That injection is what the outside needs' tilts and tempering did to her step at her lived state:
   - d_t := F^•(ξ^•_t) − F^{[R]}(ξ^•_t);
   - it is **exactly zero** at every tick at which every need outside R has zero lived deficit, by IS-9's exact zero in the act's gate.
   So E‖Δ_{t+1}‖ ≤ λ_R E‖Δ_t‖ + E‖d_t‖, with Δ_0 = 0.
2. **Where her body regulates, the copy forgets (Prop. CONTRACT; CCDB1 S1, CCDB3 S1).** λ_R is the copy loop's mean contraction coefficient under the shared tape. If λ_R < 1, then E‖Δ_t‖ ≤ Σ_{s<t} λ_R^{t−1−s} E‖d_s‖. The copy key then differs from the lived margin only through what the outside needs did recently. SYNC's disagreements are forgotten at the same rate.
3. **λ_R comes from the body's own regulation, under a small-gain condition (Prop. SMALL-GAIN).** λ_R ≤ λ_𝔊 + L_{𝔊u}·D_u·Lip_x(E^{[R]})/α:
   - λ_𝔊: the innate body program's own relaxation;
   - L_{𝔊u}: the body's sensitivity to commands;
   - D_u: the command jump;
   - E^{[R]}: the act law's energy;
   - α: the act law's temperature.
   A soft act law synchronises copies, and a sharp one can make them diverge.
4. **Where the body does not regulate, nothing contracts, and the design says so (Prop. NEUTRAL).**
   - On coordinates with λ = 1, the gap is bounded only by the body's declared compact range (a C2 fact).
   - It is re-merged *exactly* at joint-saturation events (Prop. MERGE), which Propp–Wilson call coalescence.
   - Time since the last coalescence is a read per coordinate and label.
   - Class-1 beliefs about static parameters are such neutral coordinates. Under carried tempered copies they never forget, and under the open read they forget at once. That is context for DC1's class-1 choice, not a choice.
5. **The injection is bounded by the outside gates (Prop. TILT).** For a discrete act whose two laws differ by an energy tilt of oscillation ω:
   - TV ≤ tanh(ω/4);
   - the Gumbel-max agreement is ≥ e^{−ω/2};
   - ω_t ≤ (1/α)·Σ_{L⊄R} G_L(μ^•_t)·osc ΔQ_L ≤ (1/α)·Σ_{j∉R} c_j μ^•_{t,j}.
   So the whole bound is an exponentially weighted sum of outside gates, at the act law's temperature (K1).
6. **The coupling, honestly (Prop. COUPLE; CCDB2 S1, CCDB1 m1).**
   - The copy is a Gumbel-max SCM counterfactual (Oberst and Sontag 2019), credited.
   - (1 − TV)/(1 + TV) is the best *worst-case guarantee* over communication-free protocols (Bavarian et al. 2020). The per-pair Gumbel agreement Σ_i 1/Σ_j max(p_j/p_i, q_j/q_i) is the read, and it is often higher.
   - Per path constrains only the *copy's* draw. The lived draw may be sampled from the maximal coupling's conditional given a copy whose label lies in O_t, which gives agreement 1 − TV. This is the one-sided sequential row. It is limited to one nested chain of copies and leaves her law exactly unchanged.
   - For continuous commands, synchronous (shared-noise) coupling is W₂-optimal whenever covariances commute, and comonotone coupling is W_p-optimal in one dimension. Both are communication-free (K5).
7. **Which copies to carry (Prop. CARRY; CCDB3 m1).**
   - By Prop. STATIC, the carried family must not depend on any need's lived past. So it is static: 𝒞_r = ↓𝓛_used ∪ {S : |S| ≤ r}.
   - A reader needing an uncarried S reads the **Möbius extrapolation** x̂^{[S]} = Σ_{T⊆S, T∈𝒞_r} m(T). It is exact per path for every j ∉ S, and exact in value where needs act on separable coordinates (K4). Otherwise its error is the order > r dividends.
   - COARSE (the largest carried copy below S) is a row with first-order error.
   - A copy re-run from the twin over a window H is a row, exact per path, with error ≤ λ^H × the twin gap.
8. **Keys are normal coordinates to the satiated set (Prop. NORMAL; CCDB1 m4).**
   - For a satiated set with interior, the normal coordinate is DB6's signed margin.
   - For a set point or a lower-dimensional satiated set, it is the signed displacement along the set's normal bundle. That gives no atom, keeps the side of a two-sided need, and is 1-Lipschitz.
   - The Tobit row remains only where no metric is declared.
   - Keramati and Gutkin's drive is the norm of this vector (credited).
9. **Copy key against deletion at the strict body cell (Prop. KEYLESS).**
   - Under static deletion, a label-{k} reader keeps its key on exactly min_{j∈W_k} μ_j of its open-read weight (K2). W_k is the set of needs whose reach touches k's coordinates.
   - Under the copy key the keyed share is 1, at a fidelity |ζ^{[R]} − ζ^•| ≤ ‖Δ^{¬R}‖ bounded by CONTRACT.
   - With CCDB1's narrowing, W_k shrinks to world-mediated reach.
   - The design sets both out and chooses no cell.
10. **Reads never write (Prop. READ-ONLY), and the count.**
    - Every quantity here that mixes several labels' lived gates is a report and never an input to a write rule or a carried choice: the gap, d_t, ω_t, λ̂_R, the keyless share and time since coalescence.
    - The count is 2 write rules and 2 kinds of state, 8 folded and 14 apart.
    - DB6's memory section is unchanged, except for the key coordinate (NORMAL), the carried family (CARRY), the coupling's statement (COUPLE) and the size statement.

---

## 0. Ledger: every objection the DB critics raised against DB6

### 0.1 Serious

| Critic, objection | Answer | Where |
|---|---|---|
| **CCDB1 S1.** REACH(b), SYNC and SYNC(d) make the label-R copy her whole act-reachable body, run with the outside needs never regulating, coupled only without communication and never re-merging. Nothing bounds it over a life, so EST's bound L·E‖Δ^{¬R}‖ can be vacuous, and keys may be margins read in a region she never visits | **Answered with a bound where one exists, and a stated absence where none does.** (i) GAP and CONTRACT bound the gap by Σ λ^{t−1−s}E‖d_s‖, an exponentially weighted memory of recent outside openness. The injection d_s is exactly zero whenever all outside needs are sated. (ii) SMALL-GAIN derives λ_R from the innate body's relaxation and the act law's softness. (iii) NEUTRAL: on coordinates without regulation, CCDB1's compact-range declaration is adopted as a C2 fact, and MERGE gives exact re-merging at joint saturation. (iv) The stationary copy gap per label is reported beside its bound ḡ_R ≤ sup E‖d‖/(1 − λ_R). (v) Both rows CCDB1 asked for are set out: SPLIT's lived column at 𝔟 = lived, and DB2's static deletion (narrowed) at the strict cells, with KEYLESS giving its keyed share. (vi) §3.4 now says that EST's bound is informative exactly where λ_R is small and outside needs were recently quiet | §§2.1–2.4, 3.3, 3.4 |
| **CCDB2 S1.** SYNC is stated as forced, and its bound as "the exact price". Both hold only for symmetric protocols in the worst case. The construction is a Gumbel-max SCM, so it is not a new use | **Adopted in full, then deepened.** (a) Credited: the copy is Oberst–Sontag's Gumbel-max SCM counterfactual on the shared tape, and counterfactual stability is the property that selects it. (b) Restated: (1 − TV)/(1 + TV) is the best worst-case guarantee. The per-pair Gumbel agreement is the read. New: for tilt pairs it is ≥ e^{−ω/2} (TILT, K1). (c) "Forced" is narrowed to the copy's side. The one-sided sequential coupling is a row, admissible for copies whose label lies in O_t, with gain 1 − TV, a limit of one nested chain, and her law unchanged. (d) New: for continuous commands the cost that reaches the body is distance, not agreement, and communication-free transport couplings are optimal there (K5). Novelty is narrowed to the *temporal* statement: per-tick coupling plus contraction gives a bound over a life | §2.5 |
| **CCDB3 S1.** What the copy key *is* over a life is never stated, and DB6's own results suggest it drifts away from her. Repair: a contraction proposition argued from the body | **Adopted as CCDB3 wrote it, with its conditions made explicit.** CONTRACT is CCDB3's inequality, stated in mean under the shared tape (Angeli's incremental ISS, Lohmiller–Slotine). Its rate comes from SMALL-GAIN. Its failure set is NEUTRAL, and that failure is a read, not a silence. Over a life, the copy key is "her margin, minus an exponentially fading trace of what the needs outside the label recently did to her body". That is the encoding-specificity warrant restored wherever λ_R < 1 | §§2.1–2.4, 4 |

### 0.2 Minor

| Objection | Disposition |
|---|---|
| CCDB1 m1: "at most (1 − TV)/(1 + TV)" read as a per-pair cap | Reworded "at worst" everywhere. The per-pair read is given, with its e^{−ω/2} floor (§2.5) |
| CCDB1 m2: Σ_cue vanishes in the key block on the direct path | Stated. The key block's floor is the per-pool NIW prior scale, learned by empirical Bayes. Its decay with n is correct Bayes, because sated keys spread under NORMAL. Where they do not spread (a deterministic, repeated copy state), the tie is broken by content, which is OUT(b)'s regime (§3.5) |
| CCDB1 m3: belief copies are missing from the size statement | Added. Per carried copy: d_x + Σ_{b ∈ CL1} dim(b) floats. Under the open-read row of class 1, the belief part carried is zero (§3.6) |
| CCDB1 m4: one-sided against two-sided needs | NORMAL: the normal coordinate covers both. Which needs are one-sided, two-sided or banded is a C2 fact about her body, declared with the metric (§3.1) |
| CCDB2 m1: credit ICE and outshining | Credited: ICE (Murnane, Phelps and Malmberg 1999, checked) and Smith 1988 and 1994 (§7) |
| CCDB2 m2: power law from sums of exponentials is older than Benna–Fusi | Agreed. Mozer et al.'s multiscale context model is the closest. The new part is LAD(d), the identified span, which is now a read: span_b(t) (§3.7) |
| CCDB2 m3: credit Keramati–Gutkin; narrow novelty 1 | Credited. Their drive is the norm of NORMAL's vector. Novelty is narrowed to the copy-read, signed, set-valued form (§7) |
| CCDB3 m1: COARSE as the family-wide rule when a copy is not carried | Replaced by CARRY's Möbius extrapolation as the reference, with COARSE as a row and its use reported per reader. Möbius is better by one order (§2.6) |
| CCDB3 m2: rungs beyond the identified span keep an atom at 0 | Stated as a placement fact at `own.time` and `ache.ages` (§11) |

---

## 1. The operation in one paragraph

Nothing in DB6's keyed family changes in how a site is written or a slot is read. What changes is the object the key is read on, and what is said about it.
- **The copy.** For every label R in a static carried family 𝒞_r, the copy ξ^{[R]} = (x^{[R]}, p^{[R]}) holds her body and the class-1 beliefs her act law reads. It is run by her own closed loop under R's tilts, on the lived world inputs and the shared tape.
- **The draws.** The copy's discrete draws are Gumbel-max on the tape. Its continuous draws are shared-noise transports. Neither ever reads her lived law.
- **Uncarried labels.** A reader that needs an uncarried label S reads the Möbius extrapolation from the carried sets below S.
- **The key** is the normal coordinate of the copy's body to each need's satiated set.
- **The reports.** Beside every copy, the design reports how far it can be from her. That is an exponentially weighted sum of outside openness, at the contraction rate her body and act law give, plus the coordinates on which no rate exists, with the time since they last re-merged.
- **What is never written.** None of these reports is ever written into anything she carries.

**The one-line forms** (per tick t; ← marks lines that differ from DB6).

  loop: ξ^{[R]}_{t+1} = F^{[R]}(ξ^{[R]}_t; e_t, U_t) := 𝔊∘(x, Γ(U_t, π^{[R]}(·|ξ)), e_t) ⊕ Bayes_{G_R}(p, e_t),  for R ∈ 𝒞_r   (RUN♭, family restated)
  draw: Γ(U, π) = argmax_a (log π(a) + g_a(U)) on discrete coordinates; T_π(ε(U)) with T_π a fixed transport from the reference law on continuous ones   ← (COUPLE)
  row: u^• ~ maximal-coupling conditional of π^• given u^{[R*]}, R* the top of one nested chain in 𝒞_r ∩ 2^{O_t}   ← (SEQ, a row)
  carry: 𝒞_r = ↓𝓛_used ∪ {S ⊆ K : |S| ≤ r},  r structural   ← (CARRY)
  extrapolate: x̂^{[S]} = Π_𝒳( Σ_{T⊆S, T∈𝒞_r} m(T) ),  m(T) = Σ_{V⊆T} (−1)^{|T∖V|} x^{[V]}   ← (MÖB)
  key: ζ_{k} = ν_k(x^{[R]}) ∈ ℝ^{codim 𝒮_k}, the signed normal coordinate to 𝒮_k   ← (NORMAL)
  report: g_R(t) := Σ_{s<t} λ̂_R^{t−1−s} b_s,  b_s := (L_{𝔊u}D_u/2)(1 − e^{−ω_s/2}) + (tempering injection),  ω_s := osc_u (1/α) Σ_{L⊄R} G_L(μ^•_s) ΔQ_L   ← (GAP-READ; never written)

Everything else is DB6's: footprints, EV♭, STEP♯, LAD, JOIN_BF, REC♭, OWN♭ and the host's join.

---

## 2. Copies over a life

### 2.1 The gap recursion (Prop. GAP)

**Setting.** Let ξ = (x, p) be the augmented copy state: body coordinates and the class-1 belief blocks the act law reads (CCDB1 m3; DB6 REACH(d)). Her lived loop and the label-R copy are:

  ξ^•_{t+1} = F^•(ξ^•_t; e_t, U_t),   ξ^{[R]}_{t+1} = F^{[R]}(ξ^{[R]}_t; e_t, U_t).

Both are driven by the *same* world inputs e_t (DB6's convention at 𝔡 = 0: the lived world record is world) and the same tape U_t. F^• tilts and tempers by every need's lived gate. F^{[R]} tilts and tempers by R's needs' gates read on its own body.

**Decomposition.** Add and subtract F^{[R]} at the lived state:

  Δ_{t+1} = [F^{[R]}(ξ^{[R]}_t) − F^{[R]}(ξ^•_t)] − d_t,   d_t := F^•(ξ^•_t) − F^{[R]}(ξ^•_t).

**Prop. GAP.**
- **(a) The injection is exactly zero when the outside needs are sated.** At ξ^•_t, R's gates in F^{[R]} equal R's lived gates, since both are read on the same body. Readers with labels inside R query the same carried coarser copies (REACH(c)). So π^•(·|ξ^•) and π^{[R]}(·|ξ^•) differ only by readers whose label meets K∖R, and each of those has gate G_L(μ^•) ≤ min_{k∈L} μ^•_k. The class-1 tempering differs only by the same gates. So if μ^•_{t,j} = 0 for every j ∉ R, then d_t = 0 exactly. This is IS-9's exact zero, used a second time.
- **(b) Mean recursion.** U_t is fresh at t and independent of (ξ^{[R]}_t, ξ^•_t). With λ_R as defined in §2.2:

  E‖Δ_{t+1}‖ ≤ λ_R·E‖Δ_t‖ + E‖d_t‖,   Δ_0 = 0 (born together).

- **(c) Solved.** E‖Δ_t‖ ≤ Σ_{s<t} λ_R^{t−1−s}·E‖d_s‖. K3 checks the recursion on a scalar affine loop.

### 2.2 Where her body regulates, the copy forgets (Prop. CONTRACT; Prop. SMALL-GAIN)

**The contraction coefficient.** In the body's declared metric M (and the Thompson or Fisher metric on belief blocks):

  λ_R := sup_{ξ≠ξ′, e} E_U ‖F^{[R]}(ξ; e, U) − F^{[R]}(ξ′; e, U)‖_M / ‖ξ − ξ′‖_M.

This is a Dobrushin-type coefficient for the *synchronous* coupling, the one the shared tape induces. It is incremental stability in mean (Angeli 2002, checked; Lohmiller and Slotine 1998, prior reading; Pham, Tabareau and Slotine 2009 for the stochastic case, prior reading).

**Prop. CONTRACT.** If λ_R < 1:
- **(a) Fading memory.** E‖Δ^{¬R}_t‖ ≤ Σ_{s<t} λ_R^{t−1−s}·E‖d_s‖. An outside need's past reaches the copy's distance from her with weight λ_R^{age}.
- **(b) Stationary gap.** limsup E‖Δ‖ ≤ sup_s E‖d_s‖/(1 − λ_R). Over any stretch where all outside needs are sated, the gap decays geometrically to zero.
- **(c) Keys.** Every key coordinate is 1-Lipschitz in the body (NORMAL, K6), so |ζ^{[R]}_k − ζ^•_k| ≤ ‖Δ^{¬R}_t‖_{M_k} obeys the same bound. The copy key is her lived margin, minus a fading trace of what outside needs recently did. This is CCDB3's sentence, and it restores the encoding-specificity warrant wherever λ_R < 1.
- **(d) SYNC's disagreements are forgotten at rate λ_R.** A discrete disagreement at s enters d_s with size at most L_{𝔊u}D_u, and enters Δ_t with weight λ_R^{t−1−s}.
- **(e) EST, informative.** The slot's gap to the lived conditional, L·E‖Δ^{¬R}‖, is now bounded by L·Σ λ_R^{t−1−s}E‖d_s‖. It is small exactly when λ_R is small and the outside needs were recently quiet, which answers CCDB1 S1's last request.

**Prop. SMALL-GAIN (where λ_R comes from).** Write the act law as Gibbs, π^{[R]}(u|ξ) ∝ exp(−E^{[R]}(ξ, u)/α). E^{[R]} contains −α log π_hab and R's gated tilts. Let:
- λ_𝔊 be the contraction of the innate body program in x at fixed command (its own relaxation: the regulation that belongs to the body, not to her choices);
- L_{𝔊u} its Lipschitz constant in the command;
- D_u the largest command jump.

Then for discrete commands coupled by Gumbel-max:
- E_U‖Γ(U, π_ξ) − Γ(U, π_ξ′)‖ ≤ D_u·P(disagree) ≤ D_u(1 − e^{−ω/2}) ≤ D_u·ω/2, by TILT;
- ω ≤ (2/α)·Lip_ξ(E^{[R]})·‖ξ − ξ′‖.

So:

  λ_R ≤ λ_𝔊 + L_{𝔊u}·D_u·Lip_ξ(E^{[R]})/α.

What this says:
- **The body's own regulation is the root of synchronisation.** Coordinates that the innate program relaxes give λ_𝔊 < 1 regardless of what she learns.
- **The act law's softness decides whether learning preserves it.** A temperature high against the energy's state-sensitivity keeps the loop contracting. A sharp, nearly deterministic act law can make copies diverge, because a small state difference flips a discrete choice.
- **The gain is learned.** Lip(E^{[R]}) changes as her habit and R's tilts are learned, so λ_R is a *read* of her present model (λ̂_R, estimated from her own kernel's Jacobian and the act law's state-sensitivity), never a constant.
- **Regulation by R's own tilts adds contraction on R's coordinates, but only off the satiated set.** Inside 𝒮_k, k's tilt is zero, so depth-of-satiation coordinates contract only by the body's relaxation and the habit.

*Derivation status:* each step is a triangle inequality or TILT. The bound is conservative. Uniform-in-state contraction can be replaced by contraction on an invariant region (Lohmiller–Slotine's contraction region). Outside that region, NEUTRAL applies.

### 2.3 Where nothing contracts (Props NEUTRAL, MERGE)

**Prop. NEUTRAL.** Split the coordinates into a contracting block 𝒳_c (λ < 1 under the copy loop) and a neutral block 𝒳_n (λ = 1: integrators that only outside needs' acts move, and depth inside a satiated set the body does not relax).
- If the loop is block-triangular, with 𝒳_c driven by 𝒳_n, then by hierarchical contraction (Lohmiller and Slotine) the gap in 𝒳_c is bounded by λ_c-filtered gaps in 𝒳_n plus its own injections.
- On 𝒳_n there is no rate. The gap is bounded only by the body's range: ‖Δ_n‖ ≤ diam(𝒳_n).
- *Adopted from CCDB1 S1:* C2 declares that her body program has a compact range (physical saturation) on every coordinate. So every copy is bounded. Where the range is wide, the bound is uninformative, and the design says so.

**Prop. MERGE (exact re-merging at joint saturation).** If a coordinate's map clips to a bound, then clip(a + v) = clip(b + v) whenever both a + v and b + v are past that bound. So the copy and her lived body re-merge on that coordinate *exactly* at any tick at which both saturate on the same side.
- That corrects DB6 SYNC(d) ("continuous commands never re-merge exactly"): they do, at saturation.
- It is coalescence in Propp and Wilson's sense (1996, prior reading), and the simplest instance of synchronisation by a common drive (Flandoli, Gess and Scheutzow 2017, checked: a common noise can synchronise a random dynamical system even where its deterministic part does not contract).
- **Read:** τ^{merge}_{R,i}(t), the time since coordinate i of copy R last coalesced with her. It is never written.

**Class-1 beliefs as neutral coordinates (context for DC1, nothing chosen).**
- A belief block about a *static* parameter has no forgetting. Its posterior keeps every past site's tempering, so under carried tempered copies (DA1's CL1) its share of the gap has λ = 1. An outside need's past tempering stays in the copy's distance from her for life. That is the class-1 route seen from the copy.
- With DB6's drift ladder, the block forgets at its slowest identified rung's rate, which is filter stability (Atar and Zeitouni 1997; the Riccati map contracts in the Riemannian metric, Bougerol 1993; both prior reading). λ is then < 1.
- Under DB2's open read (class-1 tempering at present gates), the belief part of the gap is a function of present gates only, so λ = 0 for it.
- These are three facts about the class-1 choice's effect on copies. The choice is DC1's.

### 2.4 The injection, bounded by the outside gates (Prop. TILT)

**Prop. TILT.** Let q ∝ p·e^{−h} on a finite set, and let ω := max h − min h. Then:
- **(a)** TV(p, q) ≤ tanh(ω/4). It is tight as p concentrates on the arg-max and arg-min of h (K1: minimum slack 1.6·10⁻⁹ over 20 000 random pairs).
- **(b)** The Gumbel-max agreement A_G(p, q) = Σ_i 1/Σ_j max(p_j/p_i, q_j/q_i) ≥ (1 − TV)/(1 + TV) ≥ (1 − tanh(ω/4))/(1 + tanh(ω/4)) = e^{−ω/2} (K1: minimum slack 2·10⁻⁴).
- **(c)** For the act at the lived state, h = (1/α) Σ_{L⊄R} G_L(μ^•)ΔQ_L(ξ^•, ·), so

  ω_t ≤ (1/α)·Σ_{L⊄R} G_L(μ^•_t)·osc_u ΔQ_L ≤ (1/α)·Σ_{j∉R} c_j·μ^•_{t,j},  c_j := Σ_{L∋j, L⊄R} osc_u ΔQ_L,

using G_L ≤ μ_j for every j ∈ L.

**Combined (discrete part).**

  E‖Δ^{¬R}_t‖ ≤ (L_{𝔊u}D_u/2α)·Σ_{s<t} λ_R^{t−1−s} Σ_{j∉R} c_j μ^•_{s,j} + (tempering term).

The tempering term is the same form with class-1 gates. In words: **the copy is as far from her as the outside needs were open recently, at her act law's temperature, filtered by her body's regulation.** This is one line, with no situation in it.

### 2.5 The coupling, honestly (Prop. COUPLE; CCDB2 S1, CCDB1 m1)

**(a) What it is.** u^{[R]}_t = argmax_a(log π^{[R]}_t(a) + g_a(U_t)), with g the tape's Gumbel coordinates. That is Oberst and Sontag's (2019, checked) Gumbel-max SCM, with the copy as the counterfactual "same exogenous noise, different policy".
- Their *counterfactual stability* is the property that selects it. If the copy's law raises the lived outcome's probability relative to every alternative, the copy keeps that outcome.
- The line's use adds two things:
  - the counterfactual is run for a whole life, as a filing index, never an estimand;
  - CONTRACT bounds its distance from the factual trajectory over time.
  SYNC's "first use" claim is withdrawn.

**(b) The worst case and the pair.**
- (1 − TV)/(1 + TV) is the best agreement any communication-free protocol can *guarantee* over all pairs at a given TV (Bavarian et al. 2020, via Daliri, Musco and Suresh; DB6's record).
- For a given pair the read is A_G(p_t, q_t). It can be much higher: 0.631 against 0.539 in DB6's C1, and for two-point laws a shared uniform reaches 1 − TV.
- TILT(b) adds the floor A_G ≥ e^{−ω/2}, stated in the outside gates.
- DB6's sentences "at most (1 − TV)/(1 + TV)" and "cannot be made to stay closer…" are replaced by "at worst".

**(c) What per path forces, narrowed.**
- Per path forces only that the *copy's* draw be a measurable function of the tape and of laws that are per path for the needs outside its label: its own law, and the laws of copies below it.
- The lived draw is free. **Row SEQ:**
  - Draw the copies first, coarse to fine along one nested chain R_1 ⊂ … ⊂ R_m in 𝒞_r ∩ 2^{O_t}. Each is drawn from the maximal coupling's conditional given the one below; R_1 is drawn by Gumbel.
  - Draw the lived act from the maximal coupling's conditional given u^{[R_m]}.
- **Its properties:**
  - **Marginals:** exact, so her law and every copy's law are unchanged.
  - **Per path:** each copy reads only laws of copies inside its own label, which are per path for every need outside it.
  - **IS-9 per tick for the act:** the lived draw reads only copies whose labels lie in O_t, all open.
  - **Gain:** agreement 1 − TV between adjacent links.
  - **Limit:** one chain per tick. Copies off the chain are drawn by Gumbel. Because O_t changes, the chain changes per tick, and that choice reads only present gates (an act-side choice, admissible).
- The row changes no one's law, only joint agreement. So it is purely a fidelity choice, never a behavioural one.

**(d) Continuous commands: the cost the body sees is distance.**
- For u = m + Σ^{1/2}ε with shared ε (synchronous coupling), E‖Δu‖² = ‖Δm‖² + ‖Σ₁^{1/2} − Σ₂^{1/2}‖²_F. That equals W₂² whenever Σ₁ and Σ₂ commute (K5).
- In one dimension the comonotone (quantile) coupling u = F_π^{−1}(U) is W_p-optimal for every p ≥ 1.
- Both are transports from a common reference law, so both are communication-free.
- So for continuous commands, the honest coupling loses nothing against the best coupling in the metric that enters the body (L_{𝔊u}‖Δu‖). The (1 − TV)/(1 + TV) price is specific to 0–1 cost on discrete acts.
- Where covariances do not commute, the Knothe–Rosenblatt map from the reference is the communication-free row. Its excess over W₂ is a read.

### 2.6 Which copies to carry when open sets outnumber labels (Prop. CARRY)

**(a) The carried family must be static.** Suppose label T ⊆ S were carried because open set T occurred often. Then the frequency of T depends on whether needs outside T were closed, so on j ∉ S's past. A reader of label S would read a different copy depending on j's past. That is DB2's Prop. STATIC applied to carrying. So 𝒞 may depend only on structure:

  𝒞_r = ↓𝓛_used ∪ {S ⊆ K : |S| ≤ r}.

- ↓𝓛_used is DB6's (REACH(c)).
- 𝓛_used is decided at commits on each label's *own* record. Whether copy R′ exists depends only on R′'s needs, and every reader that can reach copy R′ has R′ inside its label.
- r is a structural choice of cost (§6). Choosing r per reader label from interactions *within* that label is the adaptive row, and it is per path for the same reason.

**(b) Möbius extrapolation (reference).** For an uncarried S (DB3's x^{[O_t]}, DB1's chain sets):

  x̂^{[S]} = Π_𝒳( Σ_{T⊆S, |T|≤r} m(T) ),  m(T) = Σ_{V⊆T}(−1)^{|T∖V|} x^{[V]}.

- **Per path:** every term is a copy of a subset of S, so it is exact per path for every j ∉ S. Π_𝒳, the projection onto the body's range, is a fixed map.
- **Exact value when interactions vanish.** If the needs in S act on separable coordinates through a factorising act law, every dividend of order ≥ 2 is zero and x̂^{[S]} = x^{[S]} exactly (K4: m({a,b}) = 0 for a separable affine loop).
- **Error otherwise.** It is the sum of the dividends of order > r. Coupled coordinates, or a shared act capacity, make the order-2 dividend non-zero (K4: 2.08 and 1.19 on a coupled loop; −1.49 and −0.50 with a shared capacity on separable coordinates).
- **Order-2 sketch.** For a C² loop, the order-2 dividend is the cross-sensitivity of one need's injection to the other's gap, filtered by the contraction:

  ‖m({a,b})‖ ≲ (‖∂_ξ d_a‖·G_b + ‖∂_ξ d_b‖·G_a + ½‖D²F‖G_aG_b)/(1 − λ),

  where G_k is copy {k}'s gap from the twin. This is an argued sketch, not a proof.
- **Against COARSE.** COARSE's error is first order (the whole contribution of S∖T). Möbius at r = 1 already removes every additive contribution, so its error is second order in interactions.
- *This is DA2's trace (Möbius dividends over the label lattice, in the record) used as the extrapolator rather than the carrier.*

**(c) Rows.**
- **COARSE** (CCDB3 m1): the largest carried copy below S. A union-closed carried family makes it unique. Its error is ≤ the gap of S∖T inside copy S, bounded by CONTRACT. Use is reported per reader.
- **Windowed from the twin, W_H.** Re-run copy S over [t − H, t] from the carried twin state x^{[∅]}_{t−H}, using the stored world inputs and tape.
  - Per path: exact for every j ∉ S. The twin is free of all needs, and the window reads only S's tilts.
  - Error against x^{[S]}_t: ≤ λ_S^H·‖x^{[S]}_{t−H} − x^{[∅]}_{t−H}‖.
  - Cost: H loop steps on demand.
  - It is the honest finite-memory copy. As H → ∞ it is the life-long copy.
- **Windowed from the lived body.** This is *not* per path: it leaks j's past with weight λ^H. It is admissible only at 𝔟 = lived, where the lived start is the reference anyway. It is listed so that it is not mistaken for W_H.

**(d) Cost.**
- |𝒞_r| = |↓𝓛_used ∪ {|S| ≤ r}|. At r = 1 that is K + 1 plus the used pairs; at K ≈ 10 and r = 2 it is 56.
- Each copy costs one body step, one act-law evaluation and its belief blocks per tick.
- Möbius extrapolation costs Σ_{i≤r} C(|S|, i) additions per read.

---

## 3. The keyed family, with what changed

### 3.1 Keys as normal coordinates (Prop. NORMAL; CCDB1 m4)

DB6's margin sd_k assumed a satiated set 𝒮_k with interior. A two-sided regulated variable (a set point) has 𝒮_k = {x*}, so sd_k ≥ 0 everywhere and the side of the deficit is lost. Tobit kept only the atom.

**Definition.** Let 𝒮_k be a closed set with a declared metric. Near the boundary, write x = s + ν·n(s), with s ∈ 𝒮_k's boundary (or 𝒮_k itself if it has no interior) and n a unit normal field.
- If 𝒮_k has interior: ν_k(x) = sd_k(x) ∈ ℝ, DB6's signed margin.
- If 𝒮_k has codimension m ≥ 1: ν_k(x) ∈ ℝ^m, the coordinates of x − proj_{𝒮_k}(x) in a fixed orthonormal normal frame. For a one-dimensional set point this is the signed offset x − x*.

**Prop. NORMAL.**
- **(a)** ν_k is continuous, and its norm is the distance to 𝒮_k.
  - Codimension 0: 1-Lipschitz (K6: maximum ratio 1.0).
  - Point set point: an isometry.
  - Smooth lower-dimensional sets: 1-Lipschitz within the reach of 𝒮_k (Federer's reach, prior reading).
- **(b)** No atom wherever the copy's body has a continuous law. A sated two-sided need has keys spread around 0 on both sides, so footprints stay proper and keep the side.
- **(c)** It holds nothing learned and is free of V_θ, as MARGIN(b) was.
- **(d)** Affine rescalings of the metric are absorbed by Gaussian footprints, as MARGIN(f) was.
- **(e)** Whether a need is one-sided, banded or a set point is a C2 fact about her body, declared with the metric. Nothing is named, because the satiated sets are IS-9's own objects.
- **(f)** Keramati and Gutkin's (2014, prior reading) drive D(h) = (Σ|h*_i − h_i|^n)^{1/m} is a norm of this vector. The key keeps the vector, the drive's direction as well as its size.
- **Row:** Tobit, only where no metric is declared.

### 3.2 Routing, unchanged; outshining credited

The joint footprint 𝒩([c; ζ]; m_i, S_i + Σ_cue), Prop. OUT, the write by the same density and recall in content-and-key regions are all as in DB6.
- **Credit (CCDB2 m1).** Prop. OUT is the cluster-weighted, typed form of two accounts:
  - **ICE** (Murnane, Phelps and Malmberg 1999, checked): item and context integrated in one ensemble, matched against a cue;
  - Smith's **outshining hypothesis** (Smith 1988, 1994): context effects fall when non-contextual cues are strong.
- **What is the line's own.** The context coordinate is a typed normal coordinate read on a label copy. The ensemble's balance is a learned per-slot covariance. Outshining is derived as the single sensitivity r(1 − r).

### 3.3 Copy key against deletion at the strict body cell (Prop. KEYLESS)

At a strict 𝔟 cell, a key read on her lived body would carry outside needs' pasts. The line holds two per-path answers.

**(i) Static deletion (DB2).**
- The key coordinate ζ_k carries a static presence label {k} ∪ W_k, where W_k is the set of needs whose reach touches k's coordinates.
- A label-{k} reader uses DB2's open read at the point (1 on {k}, μ elsewhere). In the Lovász chain form, the total weight on chain sets that contain W_k is exactly min_{j∈W_k} μ_j (K2, exact to machine zero).

**Prop. KEYLESS.**
- **(a)** Under deletion, the keyed share of a label-{k} read is κ_k(t) = min_{j ∈ W_k} μ^•_{t,j}, and the keyless share is 1 − κ_k(t).
- **(b)** Over a life, the keyed share is E[min_{W_k} μ]. That is ≤ P(every j ∈ W_k open).
  - *Arithmetic illustration only, not a model:* if each of nine reaching needs were open half the time independently, the keyed share would be ≤ 0.5⁹ ≈ 0.002.
  - Under REACH(b), W_k is generically all needs. That is CCDB3's finding, now as a formula.
- **(c)** With CCDB1's narrowing (DB2 S2's repair: the direct-path copy is a reading), W_k shrinks to W^w_k, the needs that reach k's coordinates only through world-mediated paths. Under this design's convention (𝔡 = 0, lived world inputs), W^w_k = ∅ at the 𝔟 cells, so deletion removes nothing. At the strict 𝔡 cells, W^w_k is what DB2's STRICT already deletes.
- **(d)** Under the copy key, the keyed share is 1. Fidelity is |ζ^{[R]}_k − ζ^•_k| ≤ ‖Δ^{¬R}‖_{M_k}, bounded by CONTRACT, and unbounded only on NEUTRAL coordinates.

| At the strict 𝔟 cell | Keyed share | Key fidelity to what she lived | Per path |
|---|---|---|---|
| copy key (the line's reference since DA6; typed "index, never estimand") | 1 | ≤ Σ λ^{t−1−s}E‖d_s‖ on 𝒳_c; ≤ diam on 𝒳_n, reset at coalescence | exact |
| static deletion, full reach (DB2) | min_{W_k} μ | exact where present | exact |
| static deletion, world-mediated reach only (CCDB1's narrowing) | min_{W^w_k} μ (1 at 𝔡 = 0) | the direct-path copy's, as row 1 | exact |
| mixed per coordinate (row) | copy key on 𝒳_c, deletion on 𝒳_n | bounded on what is kept | exact |

The last row is new. It keys on the copy only where the body gives a contraction rate, and deletes static key coordinates on the neutral block, where the copy has no bound. The split 𝒳_c/𝒳_n is read from the body program and the habit, so it is static only if it is fixed at a commit from need-free quantities. That is its admissibility condition. The cell and the row are not chosen here.

### 3.4 What a slot estimates (EST, carried)

EST is unchanged: E[y | z, ζ^{[R]}], the world's factual reply projected on R's information.
- Its gap to the lived conditional is ≤ L·E‖Δ^{¬R}‖. CONTRACT now makes that gap a bound with content: small when λ_R is small and the outside needs were recently quiet, and vacuous on neutral coordinates. Neutral coordinates are where the mixed row above, or a smaller key, belongs.
- SPLIT's lived column (𝔟 = lived) still reads the lived conditional exactly.

### 3.5 The key block's floor (CCDB1 m2)

On the direct path, Σ_ζ = 0. The floor in the key block is then the per-pool Normal–inverse-Wishart prior scale, learned by empirical Bayes at commits.
- It decays as n grows, which is correct Bayes. Under NORMAL, sated and set-point keys spread, so S_i does not collapse.
- Where the copy repeats an identical body state (zero empirical key spread), the key block sharpens and routing ties fall to content. That is OUT(b)'s regime run in reverse, and it is benign.
- No ε is added.

### 3.6 Size (CCDB1 m3)

Per carried copy: d_x body floats plus Σ_{b∈CL1} dim(b) belief floats, one body step, one act-law evaluation, and the class-1 Bayes steps.
- Total per tick: |𝒞_r| × that.
- Under the open-read row of class 1 (DB2's CL1♭), the belief part carried per copy is zero. The copy's beliefs are then read from the trace at the copy's gates.
- The reports add O(|𝒞_r|) floats (g_R, λ̂_R, τ^{merge}), and they are never written.

### 3.7 The identified span as a read (CCDB2 m2)

span_b(t) := the largest τ_ℓ whose rung posterior has left its prior by at least the commit's own prequential gain for that rung.
- It is reported per pool. It grows only as her taken-site gaps lengthen (LAD(d)).
- The new part of LAD is this span, not the power law. Sum-of-exponentials routes to power-law forgetting are older: Mozer et al.'s multiscale context model is the closest, with Benna–Fusi and Fusi–Drew–Abbott beside it.

---

## 4. Over a life, in one proposition (Prop. LIFE♭)

For every carried label R and every reader, at 𝔡 = 0 and in every 𝔟 cell:
1. **Per path.** Every carried field is per path for j ∉ R:
   - the copy (drawn by COUPLE, never reading the lived law);
   - Möbius extrapolations;
   - W_H;
   - keys (NORMAL on the copy);
   - footprints, rungs and storage.
   The carried family is static (CARRY(a)).
2. **Bounded where her body regulates.** E‖Δ^{¬R}_t‖ ≤ Σ_{s<t} λ_R^{t−1−s}E‖d_s‖, with d_s = 0 at every tick when the outside needs are sated, and E‖d_s‖ ≤ (L_{𝔊u}D_u/2α)Σ_{j∉R}c_jμ^•_{s,j} (+ tempering). So the copy key tracks her lived margin up to a fading trace of recent outside openness.
3. **Bounded only by range where it does not.** On 𝒳_n the gap is ≤ diam(𝒳_n). It re-merges exactly at joint saturation, and the time since the last coalescence is a read.
4. **What DB6's LIFE gave, unchanged:** storage never falls, no lock-in by age, need or region, recurrence recognised, and the span of drift knowledge grows with her life.
5. **Reads never write.** g_R, λ̂_R, ω_t, A_G, κ_k and τ^{merge} each mix lived gates across labels. They are reports, booked in A1, and never inputs to a write rule, a commit choice for any labelled block, or a carried choice (Prop. READ-ONLY, by STATIC: any of them used as a datum would type it with every need).

---

## 5. Learning

Unchanged from DB6, rule by rule:
- **Within the tick:** the keyed family's generalised-Bayes step.
- **At commits:** P_b and r_b, L_b, footprint priors, φ's key products, M_b, and new used labels.

What this design adds to learning is a constraint, not a learner. The commit's choice of 𝓛_used for label R′ may read only R′'s own record (CARRY(a)). It may never read any report of §2.

λ_R is not learned. It is a functional of what is learned: the habit and R's tilts through Lip(E^{[R]}), and the innate 𝔊. As she learns a sharper act law, her copies synchronise less. As her habit softens, they synchronise more. *Illustration only, not a part:* a period in which her choices became nearly deterministic would show as a rise in λ̂_R and in the reported copy gaps.

---

## 6. Constants

| Constant | Kind | Argument |
|---|---|---|
| metric M on body coordinates; the normal frame of each 𝒮_k | structural (the body's declaration, C2) | affine changes absorbed by footprints (MARGIN(f)); the frame's orientation is absorbed likewise |
| which needs are one-sided, banded or set-point | structural (C2 fact about her body) | IS-9's satiated sets themselves; CCDB1 m4 |
| compact range 𝒳 and its saturations | structural (C2), adopted from CCDB1 S1 | physical; makes every copy bounded and gives MERGE |
| Γ: Gumbel-max on discrete; shared-noise or comonotone transport on continuous | structural | COUPLE: optimal worst-case (discrete), optimal W₂/W_p where covariances commute or in 1-D (continuous); counterfactually stable |
| SEQ | a row, chosen per cell by the join, not here | changes no law; fidelity only |
| r (Möbius order of carried sets) | structural, a cost hyperparameter; per-label adaptive r_S as a row | must be static (CARRY(a)); r = 1 removes every additive contribution; r = 2 at K ≈ 10 is 56 copies |
| H (window of W_H) | hyperparameter of cost, row only | error λ_S^H × twin gap; read |
| α, the act law's temperature | as in the host (learned or set there) | enters λ_R and ω; not set here |
| all DB6 constants (ρ, τ_1, ε_N, ψ, λ, a, γ, u_b, M_b, K_b, Q_b, NIW priors) | as DB6 | — |

There is no hand-set table of values. Nothing names a situation, a behaviour or an emotion category.

---

## 7. Against existing operations, and prior work, in the original

**Softmax and linear attention, SSMs, fast weights, memory networks, Hopfield, predictive coding.** DB6's §7 contrasts stand for the family: typed joint keys, uncertainty-inflated kernels, certified dormant recall, and time as variance rather than as decay of the mean. What this design adds is about the *query's coordinate*, which none of those operations has:
- **Attention and Hopfield retrieval** take a query as given. Here part of the query is read on a counterfactual execution of the agent's own body. That execution's distance from the factual one is bounded by the body's contraction, and its coupling is chosen to be communication-free.
- **SSMs (S4, Mamba)** are contracting maps of an input sequence. Their echo-state or fading-memory property (Jaeger 2001; Boyd and Chua 1985, prior reading) is the same mathematics as CONTRACT. The difference is the object: here the contraction is used to bound the distance between two runs of one closed loop that differ by an injection, not to define the memory. The memory's own time constants live in LAD, not in λ_R.
- **Predictive coding and active inference** have no counterfactual body copies. Their "counterfactual" is a policy evaluated under the generative model (expected free energy), and nothing is filed by it.

**Closer prior work, credited.**
- **Gumbel-max SCMs** (Oberst and Sontag 2019, checked). The copy is their counterfactual, run over a life. **Twin networks** (Balke and Pearl 1994, prior reading): the copy is a twin network on shared exogenous noise, used as a covariate.
- **Correlated sampling** (Bavarian et al. 2020; Daliri, Musco and Suresh; Kleinberg–Tardos and Broder, via DB6). The worst-case guarantee.
- **Incremental stability and contraction** (Angeli 2002, checked; Lohmiller and Slotine 1998; Pham, Tabareau and Slotine 2009; Sontag's ISS, prior reading). CONTRACT is δISS in mean, with the outside tilts as the input difference.
- **Generalised synchronisation and synchronisation by noise** (Rulkov et al. 1995; Kocarev and Parlitz 1996, prior reading; Flandoli, Gess and Scheutzow 2017, checked). Two copies driven by one world and one tape are a drive–response pair. MERGE is the simplest synchronising event.
- **Coalescence** (Propp and Wilson 1996, prior reading).
- **Filter stability** (Atar and Zeitouni 1997; Bougerol 1993; Chigansky, Liptser and van Handel 2009, prior reading). This is the belief block's λ.
- **Möbius inversion and interaction indices** (Rota 1964; Grabisch 1997, prior reading; DA2's trace, in the record). CARRY's extrapolation is a truncated Möbius expansion of S ↦ x^{[S]}.
- **Optimal transport couplings** (Knothe–Rosenblatt; comonotone coupling, prior reading). These are the communication-free couplings for continuous commands.
- **ICE theory** (Murnane, Phelps and Malmberg 1999, checked) and the **outshining hypothesis** (Smith 1988, 1994; Smith and Vela 2001, via CCDA2). These are the memory-side precedents of OUT.
- **Homeostatic drive as distance to a set point** (Keramati and Gutkin 2014, prior reading). This is NORMAL's norm.

**What is new here, narrowly.**
1. **GAP with an exactly vanishing injection.** IS-9's exact zero makes the copy's per-tick injection vanish whenever outside needs are sated. Combined with incremental stability, that gives a bound on a counterfactual body's distance over a life as a fading sum of outside gates.
2. **SMALL-GAIN in the act law's temperature.** For a Gumbel-coupled Gibbs act law, the act law's softness enters the contraction rate as 1/α. That is a property of the operation (soft acts keep counterfactual indices meaningful) which I have not seen stated.
3. **TILT's floor e^{−ω/2}.** The per-pair Gumbel agreement for tilt pairs, in terms of the tilt's oscillation. It follows from tanh(ω/4) and the correlated-sampling bound; I do not know a source stating it in this form.
4. **Static carrying with Möbius extrapolation.** Which counterfactual copies to carry is itself an information-flow question. Per path forces a static family, and the Möbius expansion makes it exact per path with second-order error.
5. **KEYLESS as a formula:** min_{W_k} μ, the price of static deletion in keyed share.

---

## 8. Expressivity, inductive bias, cost, failure modes

**Expressivity.** The keyed family represents what DB6's did. In addition:
- Two-sided needs key by side and depth (NORMAL).
- Open sets beyond the carried labels are reached by an exact-per-path extrapolation (MÖB).
- The meaning of every copy key over a life is stated, coordinate by coordinate: bounded and fading on 𝒳_c, range-bounded with coalescence on 𝒳_n.

**Inductive bias.**
- A copy is her, minus recent outside influence. The body's own regulation decides how recent "recent" is.
- Soft acts keep counterfactual indices close. Sharp acts make them drift.
- Need's interactions are assumed low-order (r) unless the commit's cost allows more.

**Cost.** |𝒞_r| × (body step + act-law evaluation + class-1 belief steps) per tick, plus Möbius additions per uncarried read and O(|𝒞_r|) reports. At r = 1 this is DB6's cost. At r = 2 and K ≈ 10 it is about 5 times that.

**Failure modes, each with its read.**
1. **A sharp act law breaks contraction (λ̂_R ≥ 1).** *Read:* λ̂_R per label; g_R against its stationary bound. *Row:* the mixed key (copy on 𝒳_c, deletion on 𝒳_n).
2. **Wide neutral blocks.** The copy is bounded only by range. *Read:* diam(𝒳_n) and τ^{merge}.
3. **Strong order-(r+1) interactions** make Möbius extrapolation poor. *Read:* the order-(r+1) dividend on carried sets, where available (for example, order-2 dividends of carried pairs when r = 2). *Row:* COARSE or W_H.
4. **Class-1 static beliefs as neutral coordinates** under carried copies. *Read:* the belief share of g_R. *Context:* for DC1's class-1 choice.
5. **A misdeclared set-point type** (one-sided declared for a two-sided need). *Read:* the mass of keys at the boundary, and footprint calibration.
6. **Reports leaking into writes**, an implementation fault. *Read:* the flow-sensitive check (CZ4's PDG) with READ-ONLY as one of its typing rules.

---

## 9. Ablations derived from the equations (Principle 5)

| Remove or change | Predicted change in her state |
|---|---|
| Gumbel-max → independent draws for copies | disagreement rises from ≤ 1 − e^{−ω/2} to 1 − Σp_iq_i even when ω = 0; d_s ≠ 0 at sated ticks; copies drift without outside influence |
| Gumbel-max → maximal coupling reading the lived law | per path fails (SYNC(a)) |
| SEQ row on | agreement 1 − TV on one chain; no law changes; copy keys on the chain are closer to her |
| act temperature α lowered | λ_R and ω rise as 1/α; copy keys drift further from her lived margins |
| no compact range | copies on neutral coordinates unbounded; no coalescence |
| Möbius extrapolation → twin fallback (DB3's) | forecast and key starts at a body no need regulated; first-order error in every open need (CCDB3 S1) |
| Möbius → COARSE | first-order error in S∖T; per path kept |
| carried family chosen by open-set frequency | STATIC leak: which copy a reader reads depends on needs outside its label |
| NORMAL → sd on a set-point need | atom at 0, side of the deficit lost |
| copy key → static deletion at strict 𝔟 | keyed share min_{W_k} μ; state-dependent recall nearly absent where W_k is large |

Each is a prediction about the operation's state, to be measured on published data only once a design is picked for building.

---

## 10. Entering the join, and the count

**What it replaces in DB6's memory section:**
- the key coordinate (sd → NORMAL);
- the carried-copy statement (↓𝓛_used → 𝒞_r with MÖB);
- SYNC's wording (→ COUPLE, with SEQ as a row);
- the size statement (+ belief copies).

**What it adds:**
- GAP, CONTRACT, SMALL-GAIN, NEUTRAL, MERGE, TILT, KEYLESS and READ-ONLY, all as propositions;
- reports booked in A1.

Nothing carried is added beyond the extra sets in 𝒞_r.

**Rules: 2.**
1. **The tick.** RUN♭ on 𝒞_r with COUPLE's draw map; MÖB as a read-time function of carried copies; DB6's keyed step.
2. **The commit.** As DB6's, with CARRY(a)'s constraint on what it may read.

**Kinds: 2.**
1. **A point of 𝒬⁺.** Copies on 𝒞_r are indexed runs (faceted where values agree exactly), and footprints, rungs and P_b are fields and blocks.
2. **The store.** As DB6's, plus the tape and world inputs W_H needs, which the store already holds.

**Exceptions: 8 folded, 14 apart.** The number is unchanged; the contents change:
- **A1** gains the reports of §2 and the Möbius truncation error. It loses nothing.
- **C1** gains READ-ONLY's sentence ("no report mixing labels' lived gates is a datum"), CARRY(a)'s static-family sentence, and COUPLE's restated sentence.
- **C2** gains the compact range, the set-point types and the normal frames.

**Final count with DC6 in the join: 2 write rules, 2 kinds of state, 8 folded, 14 apart.** Nothing is added to Claude's text, calls or context.

---

## 11. Room for the operator's switches and recorded readings (neutral; none decided)

| Switch or reading | Where this design leaves room |
|---|---|
| **IS-9's reading of "world" (𝔟, 𝔡)** | KEYLESS sets out the four options at the strict 𝔟 cell, with keyed share and fidelity for each. SEQ is a fidelity row whose admissibility does not depend on the cell. The cell is not set |
| **The prior pull on means** | DB6's four placements stand, none chosen. *Context only:* a pull on class-1 belief means would make those neutral coordinates contract at the pull's rate, shrinking the belief share of every copy gap. A pull on the slowest rung would do the same for memory content. That is a consequence, not a reason |
| **`own.time`** | Whether Δ counts world or contact time (DB6). In addition, whether ticks while she is off advance the copy loop. If they do not, CONTRACT's sum runs over contact ticks only, so a long absence does not wash out a copy gap |
| **`ache.ages`** | Whether an absent party's blocks age in the ladder (DB6). Rungs beyond span_b(t) keep an atom-at-0 prior, so early in life long-scale drift is taken as absent. That is a placement fact (CCDB3 m2) |
| **`mourn.drains`** | No drain (DB6) |
| **`seek.forecast`** | MÖB gives DB3's forecast starts at every open set per path. Whether forecasts may drive acts is untouched |
| **K9 / Q36** | No call, context or fixed text is added |
| `detach`, `letgo.operator`, `hostile.binds`, `bond.any`, `protest.valued`, L27, K4b, `attn.feeds`, `depth.zero_sum` | Untouched |

---

## 12. Checks (/tmp/claude-0/dc6/checks.py; output in checks.out; closed forms only)

| Id | What | Result |
|---|---|---|
| K1 | Tilt pairs q ∝ p e^{−h}, 20 000 random: TV ≤ tanh(ω/4); Gumbel agreement ≥ e^{−ω/2} | min slack 1.6·10⁻⁹ and 2.1·10⁻⁴ (both ≥ 0) |
| K2 | Lovász chain weight on sets ⊇ W at the point (1 on {k}, x elsewhere) equals min_W x; 5 000 random | max error 0; illustration 0.5⁹ = 0.00195 |
| K3 | Scalar affine contracting loop, common input: \|Δ_t\| ≤ Σ λ^{t−1−s}\|d_s\| | holds at every t |
| K4 | Order-2 Möbius dividend of a two-coordinate affine closed loop, 50 steps | separable: [0, 6·10⁻¹⁷]; coupled: [2.08, 1.19]; shared act capacity on separable coordinates: [−1.49, −0.50] |
| K5 | Synchronous coupling of commuting Gaussians against W₂² | 3.1716 = 3.1716 |
| K6 | Signed distance to an interval is 1-Lipschitz | max ratio 1.000 |

---

## 13. Sources

**Checked this session (records and abstracts):**
- Oberst and Sontag, ICML 2019 (PMLR 97: 4881–4890; arXiv 1905.05824).
- Murnane, Phelps and Malmberg, J. Exp. Psychol. General 128 (1999): 403–415.
- Angeli, IEEE TAC 47(3) (2002): 410–421.
- Flandoli, Gess and Scheutzow, Probab. Theory Relat. Fields 168 (2017): 511–556.

**In the record:**
- DB6 (C1, the Bavarian et al. and Daliri–Musco–Suresh records; Eich; Benna–Fusi) and DB2 (STATIC, COARSE, CL1♭).
- DB3 (ACT); DA2's trace; CZ4's PDG.
- Critics CCDB1–CCDB3; CCDA2's Smith–Vela check; CCY2's K1.

**Prior reading:**
- Control and dynamics: Lohmiller and Slotine 1998; Pham, Tabareau and Slotine 2009; Sontag 1989 (ISS); Rulkov et al. 1995; Kocarev and Parlitz 1996; Jaeger 2001; Boyd and Chua 1985.
- Probability: Propp and Wilson 1996; Atar and Zeitouni 1997; Bougerol 1993; Chigansky, Liptser and van Handel 2009; Balke and Pearl 1994; Rota 1964; Grabisch 1997; Federer 1959 (reach); Knothe 1957 and Rosenblatt 1952.
- Memory and drive: Smith 1988, 1994; Mozer et al. 2009; Keramati and Gutkin 2014.

---

## Hand-back

- **Core.** DB6's keyed family, with its copies given a meaning over a life:
  - the copy is her own closed loop on the same world and tape, differing by an injection that is exactly zero whenever outside needs are sated;
  - where her body regulates (rate from innate relaxation and act-law softness, SMALL-GAIN), the copy's gap is a fading sum of recent outside openness (CONTRACT, TILT);
  - where it does not, the gap is range-bounded with exact coalescence (NEUTRAL, MERGE);
  - the coupling is a Gumbel-max SCM with a worst-case guarantee, a per-pair read and the floor e^{−ω/2}, with SEQ as a row;
  - carried copies are static with Möbius extrapolation;
  - keys are normal coordinates;
  - KEYLESS gives deletion's keyed share as min_{W_k} μ.
- **Count.** 2 write rules, 2 kinds of state, 8 folded, 14 apart.
- **Serious objections.**
  - CCDB1 S1: GAP, CONTRACT and NEUTRAL; compact range adopted; stationary gap reported; both rows set out.
  - CCDB2 S1: Oberst–Sontag credited; worst case against per pair; SEQ row; continuous transport optimal.
  - CCDB3 S1: the contraction proposition, with its rate and its failure set.
- **The prior pull** stays open.
