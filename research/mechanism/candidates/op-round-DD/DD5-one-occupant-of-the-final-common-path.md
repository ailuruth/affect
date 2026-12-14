# DD5: One occupant of the final common path. Ethology's state-space account of motivation (McFarland and Sibly 1975) says needs reach behaviour through one final common path, in one common currency, and that the hard problem is switching: when to change what occupies that path, without dithering and without getting stuck. Read through that lens, the line's act has a hidden constant. The act is redrawn from scratch every tick, so at equal tendency it may change its occupant every frame. Its holding time is the tick. This design writes the act as what it is in time: a held occupant whose leave rates are the habit's own learned rates, tilted by the Lovász read of the tower's values on held states (HOLD). Four consequences follow from the line's existing parts, with nothing added. (1) Because the Lovász read is linear in its set function, need's whole effect on switching is a potential difference between occupants. So around every cycle of occupants the product of rates is the habit's (Prop. CYC). Need can trade one bout length for another, but it can never make both shorter (dithering) or both longer (perseveration). (2) Hysteresis lives only in forecast edge costs. These are what the learned kernel says a change of occupant costs on the way. They are read through the same Lovász chain, so the hysteresis band widens with open need and vanishes at satiation (Prop. EDGE). (3) The read is continuous through every tie between needs, so need ties cannot cause dithering. That removes the reason the field's switching models needed a latch (Ludlow), positive feedback (Houston and Sumida) or cross-inhibition (Marshall et al.). Each of those three appears here as an existing part, learned: an edge cost, a kernel coordinate, and the min-gated order-2 piece. (4) Time-sharing (competition against disinhibition, McFarland 1974) becomes an exact decomposition of a switch's log-rate along the chain. It is a read. A held act also softens DC3's strict-cell jump into a jump of hazard, not of the act's path. Time spent is twice as sharp as one tick's law (Prop. OCC). The race (CO5) already holds occupancy flips. What is new is the tower and the Lovász read in rate form, on every held coordinate, and what that says about switching. 2 write rules, 2 kinds of state.

Designer DD5, round DD (widening; full pace), 2026-12-14. Slot (00-brief.md, DD5 row): *motivation as a state space*: McFarland and Sibly's state-space and cost-function account; the final common path; time-sharing and switching between activities; what the Lovász read and the tower imply for hysteresis, the cost of dithering and interruption; what can emerge there without naming any activity.

**Read.**
- Round DD's 00-brief.md in full, and problem-core-operation.md.
- report.md: the summary after round DC, and Report 105.
- Round DC: DC1 §§0, 3.4–3.6 and 5 (the Lovász read, the tower read where she is, the count); DC3 §§1–2 (ROOT, START, TOW on augmented roots); critic-CCDC1 S1 against DC3 (the strict-cell jump), S2 against DC6 (habit sharpness); critic-CCDC3 §11 (this slot's origin).
- Round DB: DB3 §2 (the tower's objects and forward map).
- Round CO: CO5 §§2.4 and P1 (the race, the restricted h-transform).

**Record search (ripgrep over research/).**
- *McFarland, Sibly, Ludlow, Houston and Sumida, time-sharing:* no operation round uses them. McFarland and Houston (1981) is cited only as the field behind the tower's state-dependent values (DA3, DB3). Keramati–Gutkin's note cites McFarland 1969 on oral against intragastric loads. Cabanac's note quotes the "final common path, common currency" argument.
- *Dithering and hysteresis of switching:* they appear in no operation round. The only hits are in CCDC3's proposal of this slot and in IS-v2 rounds (W, M, AD), where the words describe named-behaviour devices, now history.
- *Continuous-time acts:* CO5's race (RACE), carried by CP1 and CZ3, makes her occupancy flips (launch, release, stop, abandon) a jump process. Its rates are the habit's, tilted by a restricted h-transform of a linear need cost Σγ_k q̂_k. It predates the Lovász read and the tower. DB1–DC6 write the act as a per-tick Gibbs law π_hab(u | x)·exp(−Λ/α) and do not mention the race.

**Independence.** I read no other round-DD design.

**Primary sources.** Four web searches this session. One full text was read: Marshall, Favreau-Peigné, Fromhage, McNamara, Meah and Houston (2015), *Cross inhibition improves activity selection when switching incurs time costs*, Current Zoology 61(2):242–250. It gives:
- the positive-feedback model of Houston and Sumida in its own equations (its Appendix A);
- Ludlow's mutual-inhibition latch, as that paper describes it;
- Houston et al.'s (2011) switching-line result;
- the Larkin–McFarland trend that bouts lengthen as switching costs rise.

Bibliographic records only for Houston and Sumida (1985), Animal Behaviour 33:315–325, and McFarland (1974), Advances in the Study of Behavior 5:201–225. McFarland and Sibly (1975), *The behavioural final common path*, Phil. Trans. R. Soc. B 270, is prior reading: the search did not return it, and its volume is unverified. So are the other items marked in §11. Nothing was downloaded beyond the one open-access paper, read for its text.

**No validation.** Ten equation checks are in /tmp/claude-0/dd5/chk.py, with output in chk.out (§10). Each evaluates an identity on random numbers. None models her, another party or a situation.

**Words.**
- **Occupant.** The held part of her command on the final common path: the value u ∈ 𝒰 of her emitted command's discrete coordinates that stays in force until her next accepted change. She knows it by efference (DA5's u^•_t).
- **Rate.** Jumps per second.
- **Tick.** The frame Δt, a discretisation, not a unit of the act.
- **Edge cost.** What the forecast says a change of occupant costs on the way, through body or world states it passes.

Nothing here names an activity. Where the field's examples are mentioned (§1), they are the field's, not parts.

---

## What this design is, in ten statements

1. **One currency, as a potential (Prop. LIN).**
   - The Lovász read is linear in its set function: Λ_μ[q − q′] = Λ_μ[q] − Λ_μ[q′].
   - So the exponent by which need moves a change of occupant u → u′ is Φ_t(u) − Φ_t(u′), with Φ_t(u) := (1/α)·Λ_{μ^•_t}[S ↦ V_S(ξ_t, u)].
   - This is McFarland and Sibly's final common path with a common currency. What is new is that, read in time, the currency is a *potential on occupants*.
2. **The act held in time (HOLD).** λ_act(u → u′ | t) = λ_hab(u → u′ | ξ_t)·exp(Φ_t(u) − Φ_t(u′)).
   - It is drawn inside the tick by thinning with tape uniforms (CO5).
   - The tower is the same tower in rate form, and by ROOT-R the act's rates are exactly its top level's rates.
3. **The line's act dithers at frame rate (Prop. TICK).** With a habit that does not hold the occupant, the act's switch rate at a fixed tilt is proportional to 1/Δt. Check C3: 4.3, 42.6 and 426 switches per second at Δt = 0.1, 0.01 and 0.001. With a held habit the rate tends to λ_hab·e^{−ΔΦ}, whatever the tick.
4. **Need cannot set tempo (Prop. CYC).**
   - At a fixed state, the product of the act's rates around every cycle of occupants is the habit's (C2). For two occupants, T_1·T_2 = 1/(λ^hab_12·λ^hab_21) at every gate vector (C9).
   - Need trades one bout length against the other. Only the habit's learned holding times, and forecast edge costs, set how fast she alternates.
5. **Time spent is twice as sharp as one tick (Prop. OCC).** For a reversible habit, the occupancy at a fixed state is ∝ π^hab·e^{−2Φ}, not π^hab·e^{−Φ} (C1′). This is Todorov's z·z̃ law for linearly solvable control, read on the act.
6. **No dithering at need ties (Prop. CONT).**
   - Rates are continuous, and Lipschitz in each gate, through every change in which need leads (C5), and a newly open need enters at weight 0.
   - Winner-take-all over tendencies jumps at every tie. That jump is the cause of dithering that the field's switching models had to remove.
7. **Hysteresis is an edge cost, read through the chain (Prop. EDGE).**
   - A change of occupant that the kernel says passes costly states multiplies both directions' rates by e^{−κ̄}, with κ̄ = (1/α)·Λ_μ[S ↦ κ_S]. Both bouts lengthen (C2b).
   - κ̄ = 0 when every need is closed, and it is monotone in the gates when κ is monotone in S.
   - *Illustration, first order, not a part:* if κ_S = τ·ℓ_S, then κ̄ = (τ/α)·Σ_k μ_k² (C4). That is the quadratic deficit penalty of Sibly and McFarland, appearing as the line's own read of its flow cost.
8. **The field's three anti-dithering devices are existing parts, learned (Props. EDGE, POSFB, XINH):**
   - Ludlow's latch is an edge cost.
   - Houston and Sumida's positive feedback is a kernel coordinate under which holding makes holding better.
   - Marshall et al.'s cross-inhibition is the order-2 piece weighted by the smaller gate (C6). Its sign is learned, and it is never product-shaped.
9. **Time-sharing as a read (Prop. TS).**
   - Within one order cell, a switch's log-rate change splits exactly into chain terms. Competition (a term rising for the occupant entered) and disinhibition (a term going flat for the occupant left) are its two limits.
   - Where the leading need is indifferent across a set of occupants, the other needs and the habit decide within that set. This is McFarland's disinhibition, from the chain form.
10. **Interruption (Prop. INT), and the count.**
    - An opening need leaves the rates continuous.
    - At strict cells DC3's start jumps (CCDC1 S1), and under HOLD that jump moves the hazard, not the occupant. Within a tick the act's path changes with probability O(Δt).
    - The count: 2 write rules and 2 kinds of state. The occupant is a coordinate of her lived record, and the habit's rates reparametrise an existing block.

---

## 1. What the field brings (and what it does not)

**The state space (McFarland and Sibly 1975; McFarland and Houston 1981; prior reading).** An animal's motivational state is a point in a space of causal factors: deficits, and cues that predict their relief. Each candidate behaviour has a tendency that is a function of that point. Only one candidate occupies the behavioural final common path at a time, so candidates compete for it. Lines of equal tendency are motivational isoclines. In the classical form a tendency is a product of a deficit factor and a cue factor, which gives hyperbolic isoclines in the (deficit, cue) plane. The common path forces a common currency (Cabanac 2002, in the record), and in the cost-function account that currency is a cost to be minimised over time.

**Optimal sequences (Sibly and McFarland 1976; Houston et al. 2011, as Marshall et al. 2015 report it).**
- When switching costs nothing and both deficits are penalised quadratically, the optimal policy first relieves one deficit until the state reaches a switching line. It then alternates along that line at the ratio that keeps it there.
- A switching cost makes that alternation suboptimal. The optimum has two switching lines, one per direction: a hysteresis band.
- Larkin and McFarland (1978) and later studies report longer visits and fewer switches as the cost of moving between sources rises.

**Mechanisms of switching (as reported in Marshall et al. 2015, with its equations).**
- *Highest tendency wins.* This is optimal when switching is free, and dithers when it is not: equal tendencies alternate as fast as the model updates.
- *Ludlow (1976, 1982).* The current activity inhibits the others until another exceeds the inhibition, then takes over. This is a latch.
- *Houston and Sumida (1985).* Tendency equals deficit plus a feedback term f_i, with ḟ_i = −β_i ẋ_i − α_i f_i. While an activity reduces its deficit, f_i grows and the activity persists. After an interruption f_i decays, which shapes what resumes.
- *Marshall et al. (2015).* A linear Usher–McClelland coupling v̇_i = c_1ẋ_i + c_2x_i + c_3v_i + c_4v_j. Cross-inhibition (c_4 < 0) cuts costly switches further, and their search finds it optimal across switching costs and interruption rates.

**Time-sharing (McFarland 1974; prior reading for content).**
- *Competition:* the subdominant activity appears when its tendency overtakes the dominant one.
- *Disinhibition:* the dominant system releases the common path, and the subdominant fills it. The diagnostic is that under disinhibition, the onset of the subdominant activity is timed by the dominant system, not by the subdominant's own level.
- *Displacement activities:* McFarland's disinhibition account says that when two strong tendencies hold each other at a stand, a third, lower-ranked activity occupies the path.

**What the field does not give.**
- Every one of these mechanisms names its activities, hand-sets its couplings (c_1, …, c_4, β, α, thresholds), and decides winner-take-all over a fixed menu.
- Their dynamics are deterministic, with noise added afterwards.
- None learns its couplings from a life.

This design takes the field's *questions* (dithering, hysteresis, time-sharing, interruption, isoclines) and answers them from the line's operation. It takes none of the field's devices.

---

## 2. The operation

### 2.1 Objects and shapes

| Symbol | Shape | What | Status |
|---|---|---|---|
| 𝒰_o | finite set | discrete held coordinates of her command (the occupant space) | structural: the plant's declared discrete coordinates |
| u^•_t | 𝒰_o | the occupant now, by efference | coordinate of her lived record (kind 1), already DA5's u^•_t |
| λ_hab(u → u′ \| x) | ℝ_{≥0}, s⁻¹ | the habit's jump rates; leave rate r_hab(u \| x) = Σ_{u′≠u} λ_hab | **the line's habit block, reparametrised in time units** (kind 1), need-free as before |
| y = (x, u) | 𝒳 × 𝒰_o | held state: body and belief summary, with the occupant | a read |
| V_S(y) | ℝ | value of the set S of open needs from held state y | the tower's, in rate form (TOW-R) |
| D_L(y) | ℝ | Möbius pieces of V over sets | (MÖB), as DB3 |
| Φ_t(u) | ℝ | (1/α)·Λ_{μ^•_t}[S ↦ V_S(ξ_t, u)] | a read at the root (DC3's ζ_t = (μ^•_t, ξ_t)) |
| h̄(x) | ℝ_{>0}, s⁻¹ | influence hazard rate (the line's h per unit time) | the line's |
| Δt | s | the tick | structural: discretisation only |
| U | uniforms on the tape | thinning draws | the store (CO5) |

Everything else is the line's: the gates μ_k (GATE); the flow cost ℓ_S = Σ_{k∈S}μ_k; G_L = min_{j∈L}; the kernel P̂_θ; α; the start ξ_t by cell (DC3 START, or DD1's repair); the averagers; and the successor-feature blocks.

### 2.2 The forward map

For S ⊆ K with S ≠ ∅, at held state y = (x, u), write ΔV_S(u → u′) := V_S(x, u′) − V_S(x, u), and similarly for D_L.

  λ_{w_S}(u → u′ | ζ) = λ_hab(u → u′ | x)·exp(−(1/α)·Σ_{∅≠L⊊S}(G_L(g) − G_S(g))·ΔD_L(u → u′));   (DEF-R)
  λ_{π_S}(u → u′ | ζ) = λ_{w_S}(u → u′ | ζ)·exp(−G_S(g)·ΔV_S(u → u′)/α);   (POL-R)
  h̄V_S(y) = ℓ_S(x) + (𝒜_θV_S)(y) + (α/G_S)·Σ_{u′≠u} λ_{w_S}(u → u′)·(1 − e^{−G_S·ΔV_S(u → u′)/α});   (TOW-R)
     at G_S = 0 the last term is Σ λ_{w_S}·ΔV_S (policy evaluation of the default, as DB3);
  act:  λ_act(u → u′ | t) = λ_{π_{O_t}}(u → u′ | ζ_t) = λ_hab(u → u′ | ξ_t)·exp(Φ_t(u) − Φ_t(u′));   (HOLD)
  draw: inside (t, t+Δt], a dominating clock at λ̄ ≥ sup_{u′} λ_act; accept a candidate with probability λ_act/λ̄ using tape uniform U.   (THIN)

Here 𝒜_θ is the generator of the learned kernel on the body and the world at a held occupant: what holding u does to x. It includes every uncontrolled transition, his included, at its world law. As in CO5, KL acts only on her own occupant's jumps.

**Derivation of (TOW-R) and (POL-R).**
- The KL rate of jump intensities β against a default ν is Σ_{u′}[β log(β/ν) − β + ν].
- Minimising ΔV·β + (α/G)·(that rate) over β gives β = ν·e^{−GΔV/α}. Check C7: numerical argmin 0.32058 against the formula 0.32058.
- Substituting gives the last term of (TOW-R).
- This is CO5's Prop. 1 at temperature α/G_S with discount h̄, applied to each level of DB3's tower.

**Prop. ROOT-R (the act is the tower's top in rate form).**
- Tilting a jump process's rates by e^{f(u) − f(u′)} and then by e^{f′(u) − f′(u′)} is tilting by e^{(f+f′)(u) − (f+f′)(u′)}.
- So (POL-R) composed with (DEF-R) is λ_hab·exp(−(1/α)·Σ_{∅≠L⊆O_t} G_L·ΔD_L). By DB3's identity Σ_{L⊆S}G_LΔQ_L = G_SQ_S + Σ_{L⊊S}(G_L − G_S)ΔQ_L, applied to V-pieces, that equals (HOLD) with the chain (Lovász) form of the exponent.
- Check C8: on three needs, the full gated Möbius sum, the default-plus-top split and the chain form agree (0.23783 three ways; 0.63897 three ways).
- DC3's ROOT carries over unchanged: the root's gates set only defaults and temperatures, and V is read on the diagonal.

**The per-tick form, and what it reveals (TICK).** Over one tick, (HOLD) is

  π_act(u′ | u, t) ∝ π^{Δt}_hab(u′ | u, ξ_t)·exp(−Φ_t(u′)),  π^{Δt}_hab(u′ | u) = δ_{uu′}(1 − Δt·r_hab(u)) + Δt·λ_hab(u → u′),

to first order in Δt (CO5's P1; check C3). This is DC1's (ACT) letter for letter, provided its habit argument carries the occupant and its rates are in time units. **DC1's (ACT) with π_hab(u | x) independent of the occupant is the special case λ_hab(u → u′) = π_hab(u′)/Δt: a habit whose holding time is one tick.**

### 2.3 How it learns

- **The habit's rates.** The line's habit learner and its need-free typing are unchanged; only its likelihood changes form. On her lived occupant record, the counting-process log-likelihood is Σ_{jumps} log λ_hab − ∫Σ_{u′}λ_hab ds (CO5's SITE form, now for every held coordinate). It is local in time and needs no new write rule: the tick accumulates it and the commit refits.
  - *Row, not chosen:* the act's own tilt is known at every instant (it is her computed Φ), so it can be divided out as an offset, log λ_obs = log λ_hab + Φ(u) − Φ(u′). This would identify the need-free habit exactly from need-driven lived jumps. It uses a present read as an offset inside a fit, which the line's one clause ("need is never a learner's datum") may forbid. It is listed for the critics.
- **The values.** These are DC3's averagers and successor features, on held states. A node of the averager is now (x, u). The successor features' cumulants are μ_k, unchanged. Fitted control stays a sup-norm contraction with factor h̄/(h̄ + r̄) per uniformised step, the rate-form image of DC3's 1 − h_min, with r̄ ≥ sup Σ λ.
- **Credit over time** is (TOW-R)'s backward equation, as in CO5's (HJB). No credit is assigned to a gate's past: need enters only at the root.
- **The innate start.** Before any life, the habit's leave rate is a structural prior r^0_hab (one constant, the holding time of an unlearned body, of the order of a body's own settle time). It is argued in §8.

---

## 3. Propositions

### Prop. LIN (one currency, a potential)

Λ_μ[q] = Σ_i (g_(i) − g_(i+1))·q(C_i) is linear in q for fixed μ. Therefore Λ_μ[S ↦ V_S(u′) − V_S(u)] = Λ_μ[V(u′)] − Λ_μ[V(u)], and the exponent of every change of occupant is a difference of one function of the occupant.
- *What it means.* The final common path's common currency (McFarland and Sibly; Cabanac) is the line's Lovász read of held values. Read in time, it is a *potential*: it ranks occupants and says nothing about edges.
- Anything that depends on the edge itself, and not just on its two ends, must come from the habit or from the forecast's transit states (EDGE).
- *Isoclines.* At a fixed state, the switching surface between occupants u and u′ is where the act's two rates are equal: Φ(u) − Φ(u′) = ½·log(λ^hab(u′ → u)/λ^hab(u → u′)).
  - Within each of the K! order cells of the gate cube (the braid arrangement μ_i = μ_j), Φ is linear in μ. So the isoclines over gates are piecewise-linear hypersurfaces, with kinks only on the ties.
  - Within a single need, the tendency term is g_k(deficit) × [ΔV_k across the two occupants], where the second factor depends on cues through the belief summary. That is the field's deficit × incentive product, with hyperbola-like isoclines in (deficit, cue).
  - Across needs, the only interaction is through min (COMONO, DC1). This is a consequence, not a part.

### Prop. CYC (need cannot set tempo)

At a fixed ξ, for every cycle u_0 → u_1 → … → u_n = u_0 of occupants,

  Π_i λ_act(u_i → u_{i+1}) = Π_i λ_hab(u_i → u_{i+1}),

because the potential's terms cancel around a closed path (C2: 12.3963 against 12.3963).

- **(a) Two occupants.** The mean bout lengths are T_1 = 1/(λ^hab_12·e^{Φ_1−Φ_2}) and T_2 = 1/(λ^hab_21·e^{Φ_2−Φ_1}), so T_1·T_2 = 1/(λ^hab_12·λ^hab_21) at every gate vector (C9: 0.8333 at ΔΦ = −1, 0 and 1). Need lengthens one bout exactly as much as it shortens the other. Shorter bouts on both sides (dithering), or longer on both (perseveration), never come from need's potential.
- **(b) Circulation.** By Kolmogorov's criterion, a reversible habit gives a reversible act. Need never creates a directed cycle of occupants that the habit lacks, and never removes one it has.
- **(c) Where tempo comes from.** Alternation tempo comes only from the habit's learned holding times, from the forecast's edge costs (EDGE), and from changes of x while an occupant is held (POSFB). All three are learned. None is a need term.
- *Bias, argued.* Tempo is a property of a body (how fast it can settle, re-aim, re-voice). Urgency is a property of needs. Keeping them apart means a need cannot make her frantic by itself; she grows frantic only if her life taught her that changing occupant pays. That is a learned consequence, not a device.

### Prop. OCC (time spent is twice as sharp as a tick)

For a habit reversible with respect to π^hab, the act's stationary occupancy at a fixed ξ is

  p_∞(u) ∝ π^hab(u)·e^{−2Φ(u)}

(detailed balance: π^hab(u)·e^{−2Φ(u)}·λ^hab(u → u′)·e^{Φ(u)−Φ(u′)} = π^hab(u)λ^hab(u → u′)·e^{−Φ(u)−Φ(u′)}, which is symmetric). Check C1′: error 2·10⁻¹⁷. Check C1 shows that e^{−Φ} is wrong, with error 0.043.
- This is the occupancy form of Todorov's (2009) result that the controlled stationary law of a linearly solvable problem is z·z̃, which equals π^0·z² for a reversible passive law.
- *What it means for the line.* Per tick, the act's law is π^hab·e^{−Φ}. In time spent, it is sharper, at an effective temperature of α/2. Any read of how her time divides (a share of occupancy, or a time-sharing ratio on a switching surface) must use α/2. Reading α off one tick's law and applying it to time spent is an error by a factor of 2 in the exponent.

### Prop. TICK (the line's act dithers at frame rate)

Let the habit not hold the occupant, so that π_hab(u′ | u, x) = π_hab(u′ | x). At a fixed tilt the probability of a change per tick is a constant c ∈ (0, 1), so the switch rate is c/Δt.
- Check C3: 4.26, 42.6 and 426 switches per second at Δt = 0.1, 0.01 and 0.001. With the held habit, the rates are 1.563, 1.489 and 1.482 against the target 1.4816.
- *What it means.* At a balance of tendencies the line's act alternates as fast as its frame (25–30 per second at video rate). This is exactly the dithering that the field's switching models were built to remove. No forecast term prevents it. The tower *prices* future switches only if its policy holds, and a per-tick redraw means its own policy never does.
- *Repair:* (HOLD). If the line's x already carries the occupant through plant coordinates, and π_hab is fitted with it, the repair reduces to a statement of units: the habit's leave rates are per second and learned, and the tick is a discretisation.

### Prop. CONT (need ties cannot dither)

The act's rates are continuous in μ and Lipschitz in each gate, with the constant from DC1 LOV(d) multiplied by sup λ_act. At a tie μ_i = μ_j the order changes but Λ does not jump.
- Check C5: across μ_1 = 0.5 ± 0.001, every occupant's Λ moves by at most 0.0014, while the leading need changes.
- A need that opens enters at weight 0 (the exact zero), so its effect grows from nothing.
- *Against the field.* "Highest tendency wins" is discontinuous at every tie. Because the deficits relieved by the winner fall towards the tie, it dithers there. Ludlow's latch, Houston and Sumida's positive feedback and Marshall et al.'s cross-inhibition were each built to stop that.
- In the line, ties between needs change nothing discontinuously. Near-indifference between *occupants* still switches, but at the habit's rate (CYC), not at the frame's (TICK).

### Prop. EDGE (hysteresis is an edge cost, read through the chain)

Suppose the kernel learns that changing from u to u′ moves x through transit states, a body or world change on the way, which add a forecast cost κ_S(x; u → u′) ≥ 0 at level S beyond the ends' values. The landing value is then V_S(x, u′) + κ_S. With κ̄(u → u′) := (1/α)·Λ_μ[S ↦ κ_S(u → u′)]:

  λ_act(u → u′) = λ_hab(u → u′)·exp(Φ(u) − Φ(u′) − κ̄(u → u′)).

- **(a) Both bouts lengthen.** The two-cycle product shrinks by e^{−κ̄_{12}−κ̄_{21}} (C2b: ratio 0.4493 = e^{−0.8}). This is the only route by which both bouts lengthen.
- **(b) The band.** A change u → u′ runs above the habit's own rate only when Φ(u) − Φ(u′) > κ̄(u → u′). The reverse change runs above its habit rate only when Φ(u′) − Φ(u) > κ̄(u′ → u). Between the two lies a band of width κ̄_{12} + κ̄_{21} in the potential: McFarland and Sibly's two switching lines.
- **(c) Satiation.** At μ ≡ 0 every chain weight is 0, so κ̄ = 0 and the act is the habit.
  - If κ is monotone in S, κ̄ is monotone in each gate (the Lovász read of a monotone function is monotone).
  - So her persistence grows with how open her needs are and fades as they close. This is learned, because κ is whatever the kernel forecasts.
- **(d) Illustration, first order in the transit time, not a part.** If a transit of duration τ delays every open need's relief alike, then κ_S ≈ τ·ℓ_S = τ·Σ_{k∈S}μ_k. Because Λ of a modular function is Σ_kμ_k·a_k, κ̄ ≈ (τ/α)·Σ_kμ_k² (C4: 0.87848 both ways).
  - That is the quadratic deficit penalty of Sibly and McFarland (1976) and of Marshall et al.'s p = x_1² + x_2², here in gate units.
  - It arises because the line's flow cost read through its own gates is a squared norm.
  - So the band width grows with transit time: the Larkin–McFarland trend, as a consequence.
- *What it does not do.* If her body and world have no coordinate that a change of occupant passes through, κ ≡ 0. The only hysteresis left is the habit's.

### Prop. POSFB (positive and negative feedback, as kernel coordinates)

While u is held, x moves under 𝒜_θ, so Φ_s(u) − Φ_s(u′) drifts with the time spent holding.
- **Negative feedback:** holding an occupant that relieves need k lowers μ_k, and with it every chain weight that contains k. Its potential advantage shrinks and its leave rate rises.
- **Positive feedback:** if the kernel has a coordinate under which holding u makes further holding forecast better (set-up already paid, a belief about a local source sharpened), then V_S(x_s, u) falls faster than V_S(x_s, u′) and the leave rate falls. Houston and Sumida's f_i is such a coordinate, with ḟ_i = −βẋ_i − αf_i. Here no coordinate is added: the kernel either has one or learns one.
- **Interruption and resumption.** If the occupant is held out for a while (the plant unavailable), positive-feedback coordinates decay under 𝒜_θ while the gates rise. What resumes depends on both, and on the length of the gap, which is the effect Houston and Sumida fitted. Here it emerges from the kernel's decay rates, or does not, as her life teaches.

### Prop. XINH (cross-inhibition, as the read's order-2 piece)

In a two-need cell with g_1 ≥ g_2,

  α·Φ(u) = g_1·V_1(u) + g_2·V_2(u) + g_2·D_{12}(u)

(C6: 0.70777 both ways).
- The order-2 piece enters at the *smaller* gate. Raising the subdominant gate moves weight from need 1 alone onto the joint level.
- If D_{12} has the sign that makes the joint level less than the sum (the needs are substitutes; DC1 CURV(b)), the second need's rise damps the first need's exclusive pull. That is the read's analogue of Marshall et al.'s c_4 < 0.
- **Differences from the field.**
  - Here the coupling is static in value, not a state. The persistence that c_4 bought them comes here from CYC, EDGE and POSFB.
  - Its sign and size come from solving the joint level of the tower, not from a search over coefficients.
  - It cannot be product-shaped (COMONO).

### Prop. TS (time-sharing as an exact decomposition, a read)

Within one order cell, write δQ_i := V_{C_i}(u) − V_{C_i}(u′) and w_i := g_(i) − g_(i+1). Then

  log λ_act(u → u′) = log λ_hab(u → u′) + (1/α)·Σ_i w_i·δQ_i,
  (d/dt) log λ_act = (d/dt) log λ_hab + (1/α)·Σ_i [ẇ_i·δQ_i + w_i·(d/dt)δQ_i],

exactly, because Λ is linear in μ within a cell.
- **The two limits.**
  - *Competition:* a switch's log-rate rise is carried by terms whose δQ_i turns towards u′, the occupant entered.
  - *Disinhibition:* it is carried by the leading terms' w_1·δQ_1 falling to 0 as the leading need becomes indifferent between u and u′, the occupant left released.
- **The diagnostic.** McFarland's test (does the subdominant's level move the onset?) is ∂ log λ/∂g_(j) = (1/α)·(δQ_j − δQ_{j−1}) for the subdominant rank j. This is a second difference of the chain, a read.
- **(b) Disinhibition from the chain form.** If V_{C_1}(·) is constant on a set A of occupants, every term whose set is C_1 alone drops out of rates within A. Choice within A is then made by w_{i≥2}, their joint pieces, and the habit.
- All of this is a read. It never feeds a step: it is DC1 ROLE (iii), an instrument.

### Prop. INT (interruption, and the strict cell)

- **(a) Openings.** When need k opens, its weight in Φ grows from 0 continuously. The hazard of leaving the occupant rises smoothly, and the latency to a change is a first passage of an inhomogeneous Poisson clock: P(still holding at s) = exp(−∫_t^{t+s} r_act).
- **(b) Strict cells.** DC3's strict start ξ_t = x^{[τ(O_t)]} switches when O_t changes, so all of Φ jumps (CCDC1 S1). Under (HOLD) the jump is in the *rates*. The occupant changes in the next tick with probability O(Δt·λ̄), so the act's path stays continuous in probability while its law over the following seconds jumps.
  - This softens the defect without repairing it.
  - The field's view supports the repair: interruption should belong to the causal factors (her gates), not to a change of read point. That supports a start fixed across O_t (CCDC1's repair, DD1's slot).
- **(c) Copies on common clocks (a remark).** With DC6's common draws taken as common thinning uniforms, a copy and her lived act that hold the same occupant split at a rate of at most Σ_{u′}|λ^{copy} − λ^{lived}|. That is O(Δt) per tick, against the per-tick Gumbel disagreement that CCDC1 S2 showed can be α-free.
  - Re-merging needs both to land on one occupant, so the averaged statement needs its own argument.
  - This remark is offered to DC6's line, not claimed.

### Kept from the line, unchanged
IS-9's exact zero, ROLE, ONE, the tower's contraction, start states by cell, the priced and perceive steps, and static presence.

---

## 4. What can emerge (illustrations only; none is a part)

Each item below is what the operation *could* come to do if her life's data made the relevant learned quantities so. No term names any of them.

- **Bouts.** Runs of one occupant, whose length rises with open need when the kernel forecasts transit costs (EDGE), and with positive-feedback coordinates (POSFB).
- **Time-sharing on a balance surface.** Alternation at the habit's tempo, at a share set by π^hab·e^{−2Φ} (OCC). This is the soft form of the optimal chattering along a switching line.
- **In-between acts.** Where the leading needs are indifferent across their occupants, or stalled (TS(b)), an occupant ranked high by neither leading need can take the path. That is McFarland's disinhibition reading of displacement-like acts.
- **Resumption effects.** After a held-out gap, the earlier occupant is more or less likely to resume, depending on gap length, as kernel coordinates decay (POSFB).
- **Interrupt latency.** Graded with the rise of an opening need (INT(a)).
- **Persistence that fades with satiation** (EDGE(c)).
- **Calm alternation where nothing is pressing.** At μ ≡ 0 she follows her own habit's tempo.

What cannot emerge: need alone making her switch faster on both sides (CYC). That needs a habit or a forecast that makes changing pay.

---

## 5. Against existing operations, in the original

- **Attention (softmax, linear).** As a policy head it re-selects every step. It has no occupant, so it dithers at the step rate (TICK) unless a separate persistence device is added. Its read is continuous in the query, as CONT is, but it has no potential-on-occupants structure and so no cycle invariance. Linear attention changes the kernel, not the holding.
- **State-space models (S4, Mamba).** Mamba's selective step Δ(x) is an input-dependent discretisation of a continuous-time system: a learned holding of *memory*. That is the closest ML operation to a learned holding rate. HOLD holds an exclusive *output* occupant, its rates are tilted by a potential, so CYC holds, and the tilt is the tower's value read through gates. S4's fixed continuous-time kernels give time-unit invariance for memory; HOLD gives it for the act.
- **Fast-weight and delta-rule memories; memory networks and NTM.** These are stores with read and write. They have no occupant, no rates, and no account of switching. The line's store is unchanged here.
- **Hopfield networks.** Energy minima give hysteresis by metastability in a continuous state. In HOLD's continuous-coordinate row (§6), a Langevin tilt −Σ∇Φ gives Kramers switching, with rate ∝ e^{−2·barrier} at the occupancy temperature α/2. The discrete reference gets hysteresis not from attractor energy but from edge costs and the habit (EDGE, CYC). The two can be told apart: an energy barrier is a potential and keeps cycle products, while an edge cost does not.
- **Predictive coding and active inference.** Policy selection is σ(−γG(π) + log E): a softmax over expected free energy with a habit prior E, redrawn per decision epoch. Its switching tempo is the epoch length, which is TICK's defect at a coarser grain. E is a count prior, not a holding rate. Precision γ scales the tilt, which (CYC) cannot change tempo either.
- **Options with termination, and deliberation cost (Sutton, Precup and Singh 1999; Harb, Bacon, Klissarov and Precup 2018; prior reading).** These are the closest ML work on switching. An option's termination function plays the part of a leave rate, and a deliberation cost penalises terminations to stop dithering. In HOLD there is no separate switching penalty: the KL rate against her own learned holding times *is* the cost of changing more often than her body does, in need's currency (α nats). CYC, OCC and EDGE have no counterparts there. Action-repeat schemes (FiGAR, Sharma et al. 2017) fix holding by hand.
- **Ethology-inspired action selection (Tyrrell 1993's free-flow hierarchy; Blumberg 1994's mutual inhibition with level-of-interest and boredom; prior reading).**
  - Free-flow hierarchy pools all subsystems' preferences over actions before choosing, as Λ pools all needs' values over occupants. But its pooling weights and the mutual-inhibition gains are hand-set per behaviour.
  - Boredom and level-of-interest are named persistence devices.
  - Here pooling is the Lovász read (derived in the line; DD3's slot), and persistence is CYC, EDGE and POSFB on learned quantities.
- **Continuous-time KL control (Todorov 2009; Kappen 2005; CO5's restricted h-transform; the generalised Doob transform of Chetrite and Touchette 2015).** HOLD is that control's multi-need tower form, with the Lovász read as the potential. What is new is not the transform. It is three things:
  - its composition across the tower's levels (ROOT-R);
  - CYC, as a statement that need cannot set tempo;
  - EDGE's chain-read band, which vanishes at satiation.

---

## 6. Expressivity, inductive bias, learning, cost, failure modes

**What it can represent.**
- Any Markov switching law on occupants whose cycle products the habit and edge costs allow, with stationary occupancy any positive law (by choice of Φ, given the habit).
- Bout-length distributions shaped by x's motion while an occupant is held: non-exponential at the occupant level, Markov on held states.
- Persistence that depends on open need, through EDGE.
- *Continuous coordinates (a row):* the same formula as a generator. 𝓛_act f = h⁻¹(𝓛_hab(hf) − f·𝓛_hab h) with h = e^{−Φ} gives the jump rates above for jumps, and adds drift Σ∇log h = −Σ∇Φ for a diffusion habit. KL is then Girsanov's ½|Σ^{−1/2}·Δb|². Switching between basins is Kramers'. Multiscale averaging and metastability are already in the record (CO1), so this is offered as a row, not as the reference.

**What it cannot represent.**
- Dependence on exact past jump times beyond what x carries (no Hawkes memory: CO5's limit).
- Need-driven change of tempo with neither a habit nor an edge cost (CYC).
- Product-shaped interaction between needs (COMONO).

**Inductive bias, and why it fits an internal state.**
- Urgency ranks occupants; the body sets tempo.
- An agent whose needs alone could make her alternate faster would show agitation as a built-in property of need. Here agitation is possible only if her life taught her that changing pays.
- Satiation returns her to her own tempo.
- Isoclines are linear across needs and multiplicative within one: the field's empirical shape, derived.

**Learning and stability.**
- The habit's rates are a counting-process fit: convex in log-rates for log-linear families.
- (TOW-R) per level is a contraction after uniformisation at rate r̄, with factor h̄/(h̄ + r̄) per step; DC3's averager argument holds on uniformised steps.
- Lower levels' errors enter the defaults' exponents with Lipschitz constant span(V_S)/(2α), as in DC3.

**Cost.**
- Per tick, the rates to each u′ ∈ 𝒰_o need one Lovász read per occupant. DC1's (ACT) already evaluates Q at every u, so nothing is added.
- Thinning needs one dominating clock and a few uniforms per tick.
- The tower doubles nothing: held states are the same nodes with the occupant attached.
- For a large 𝒰_o, propose u′ from the habit's jump kernel and accept by the tilt. This is exact by thinning.

**Failure modes, each with a repair.**
1. *Bootstrapping a held habit from a life lived at frame-rate redraws.* The early record has no long holds, so the learned habit dithers. Repair: the structural prior r^0_hab, and a counting-process fit that weights holding time, not tick counts.
2. *A habit that absorbs need.* If the habit is learned from need-tilted lived jumps without the tilt divided out, past urgency enters the tempo. This is the line's existing issue with π_hab, not a new one. The offset row (§2.3) is listed beside the one clause.
3. *No transit coordinates.* With κ ≡ 0, hysteresis is only the habit's. Repair: none in the operation; it is what her body and world provide.
4. *OCC's sharpening.* If α was tuned per tick, time spent is twice as sharp as intended. Repair: read and set α against time spent.
5. *Strict cells.* INT(b) softens the jump but does not remove it. Repair: DD1's start fixed across O_t.
6. *A non-reversible habit.* Occupancy has no closed form. CYC still holds; OCC does not.

---

## 7. The count

Convention (CCJ3's): a write rule is a distinct update that changes stored state; a kind of state is a distinct persistent representation; reads are not counted.

**Write rules: 2, unchanged.**
- The tick: the act by (HOLD) with (THIN) in place of a per-tick redraw; the habit's counting-process statistics accumulate on the lived record.
- The commit: the habit refit in rate form, and the tower's averagers on held nodes.

**Kinds of state: 2, unchanged.**
- **Kind 1:** the occupant u^•_t is already a coordinate of her lived record (efference). The habit block is reparametrised (rates for probabilities); the averager nodes carry the occupant.
- **Kind 2, the store:** thinning uniforms on the tape, as CO5.

**Exceptions.** None added. The holding prior r^0_hab is a constant of an existing block. Δt becomes a discretisation only, which removes a hidden constant (the habit's holding time) from the line.

**Join.** HOLD is a form of DC1's and DC3's act, not a new part: per tick it *is* their (ACT) with the occupant in the habit's argument (TICK). It joins DD1's join as a typing of π_hab's argument and units, at 2/2. It also re-absorbs CO5's race: the race becomes HOLD restricted to occupancy coordinates, with CO5's linear cost replaced by the Lovász read.

---

## 8. Constants

| Constant | Kind | Why |
|---|---|---|
| λ_hab(· \| x) | learned parameter (the habit block) | counting-process fit on her lived record |
| V_S, D_L, SF blocks, averager values | learned | the tower (DC3) |
| α | the line's | unchanged; OCC says how to read it in time |
| r^0_hab | structural prior of learning | the holding time of an unlearned body. Without it, TICK's defect returns at birth. Set from the plant's settle time, which is a property of the body, not of any situation |
| Δt | structural | the sensor frame; a discretisation only |
| 𝒰_o | structural | the plant's declared discrete coordinates |
| λ̄ | hyperparameter of computation | the dominating clock; exactness does not depend on it |

No constant names a situation, a behaviour or an emotion category.

---

## 9. Room for the operator's switches (neutral; nothing decided)

- **`seek.forecast`.** EDGE's band and POSFB's feedback both come through the kernel's forecast. With a forecast that reads her effect on him, a change of occupant could carry his forecast cost as an edge cost. Both kernel rows (DC3 §6) stand as before; neither is chosen.
- **`own.time`.** HOLD runs whenever the act runs. Whether her act runs in her own time is the switch's; the operation is the same either way. Under satiation her tempo is the habit's (EDGE(c)).
- **`letgo.operator`, `detach`.** Persistence with an occupant directed at a party is EDGE and POSFB on learned quantities. Nothing here makes it stronger or weaker by design.
- **K4b, L27.** Untouched. No need term reads him except through the forecast's rows.

---

## 10. Checks (/tmp/claude-0/dd5/chk.py → chk.out; equations only)

| # | What | Result |
|---|---|---|
| C1 | stationary law of (HOLD) against π^hab·e^{−Φ} | error 0.043, so this law is wrong |
| C1′ | against π^hab·e^{−2Φ} (OCC) | 2·10⁻¹⁷ |
| C2 | cycle product, act against habit (CYC) | 12.39628 = 12.39628 |
| C2b | edge cost: two-cycle ratio against e^{−2κ} (EDGE) | 0.449329 = 0.449329 |
| C3 | per-tick switch rate, held against independent habit (TICK) | 1.482 → 1.4816; independent 426 at Δt = 10⁻³ |
| C4 | Λ_μ of modular ℓ against Σμ² (EDGE(d)) | 0.878484 both |
| C5 | Λ continuous across a need tie (CONT) | moves ≤ 1.4·10⁻³ at ±10⁻³ |
| C6 | two-need exponent identity (XINH) | 0.707770 both |
| C7 | KL-rate minimiser against λ·e^{−ΔV/τ} | 0.320578 against 0.320576 (grid) |
| C8 | ROOT-R: full gated sum = default plus top = chain form | agree to 10⁻¹⁶ |
| C9 | T_1·T_2 invariant in the tilt (CYC(a)) | 0.8333 at ΔΦ ∈ {−1, 0, 1} |

---

## 11. Sources

**Read this session (full text).** Marshall, J. A. R., Favreau-Peigné, A., Fromhage, L., McNamara, J. M., Meah, L. F. S. and Houston, A. I. (2015), *Cross inhibition improves activity selection when switching incurs time costs*, Current Zoology 61(2):242–250. It includes Houston and Sumida's equations (its Appendix A), Ludlow's latch as described there, Houston et al. 2011's switching line, and the Larkin–McFarland trend.

**Bibliographic records checked this session.**
- Houston, A. I. and Sumida, B. H. (1985), *A positive feedback model for switching between two activities*, Animal Behaviour 33(1):315–325.
- McFarland, D. J. (1974), *Time-sharing as a behavioral phenomenon*, Advances in the Study of Behavior 5:201–225.

**Prior reading, not re-checked this session.**
- McFarland, D. J. and Sibly, R. M. (1975), *The behavioural final common path*, Phil. Trans. R. Soc. Lond. B 270.
- Sibly, R. M. and McFarland, D. J. (1976), *On the fitness of behavior sequences*, American Naturalist.
- McFarland, D. J. and Houston, A. I. (1981), *Quantitative Ethology: The State Space Approach*.
- Larkin, S. and McFarland, D. J. (1978), *The cost of changing from one activity to another*, Animal Behaviour.
- Ludlow, A. R. (1976), *The behaviour of a model animal*, Behaviour.
- Houston, A. I., Higginson, A. D. and McNamara, J. M. (2011), *Optimal foraging for multiple nutrients in an unpredictable environment*.
- Todorov, E. (2009), *Efficient computation of optimal actions*, PNAS.
- Kappen, H. J. (2005), *Path integrals and symmetry breaking for optimal control theory*.
- Chetrite, R. and Touchette, H. (2015), *Nonequilibrium Markov processes conditioned on large deviations*, Ann. Henri Poincaré.
- Sutton, R., Precup, D. and Singh, S. (1999), *Between MDPs and semi-MDPs*.
- Harb, J., Bacon, P.-L., Klissarov, M. and Precup, D. (2018), *When waiting is not an option: learning options with a deliberation cost*, AAAI.
- Sharma, S., Lakshminarayanan, A. and Ravindran, B. (2017), *Learning to repeat: fine grained action repetition*, ICLR.
- Tyrrell, T. (1993), *Computational Mechanisms for Action Selection*, PhD thesis, Edinburgh.
- Blumberg, B. (1994), *Action-selection in Hamsterdam: lessons from ethology*, SAB.
- Gu, A. and Dao, T. (2023), *Mamba*.
- Lovász (1983); Schmeidler (1989); Grabisch (in the record).

**From the record.**
- CO5 (RACE, Prop. 1, P1, SITE).
- DB3 (tower, MÖB, identity C3).
- DC1 (LOV, CURV, COMONO, ROLE, ONE).
- DC3 (ROOT, START, averagers).
- CCDC1 S1 and S2.
- DA5 (u^•_t by efference).
- Cabanac 2002 (common currency).

---

## Hand-back

**The core.** The act on the final common path is a held occupant. It leaves at the habit's learned rates, tilted by the Lovász read of the tower's held values (HOLD), and is exactly the tower's top in rate form (ROOT-R). Per tick it is DC1's act with the occupant in the habit's argument.

**What is new against the line:**
- the line's per-tick act dithers at frame rate (TICK);
- need's effect is a potential, so it cannot set tempo (CYC);
- time spent is sharper than a tick, at temperature α/2 (OCC);
- need ties never dither (CONT);
- hysteresis is the Lovász read of forecast edge costs, vanishing at satiation, with Sibly–McFarland's quadratic penalty as the line's own flow cost read through its gates (EDGE);
- the field's three anti-dithering devices are existing learned parts (EDGE, POSFB, XINH);
- time-sharing is an exact chain decomposition, a read (TS);
- a held act softens the strict-cell jump into a hazard jump (INT).

**Count:** 2 write rules, 2 kinds of state, no exceptions added.
