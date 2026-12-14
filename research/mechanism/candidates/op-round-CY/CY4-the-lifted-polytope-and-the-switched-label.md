# CY4: The lifted polytope and the switched label. The join's tick is a switched system whose switching depends on its own state and whose typing switches at commits. Each need's gate enters the certificate as a small polytope of (level, slope) pairs, not as a point of the need cube. The gate's own derivative is then inside the hull, and so are the branch weights' derivatives. The verdict is read from storages kept per mode, one per state of an automaton built from declared bounds: the union's spectral radius is not used. The union's *support* still does the typing, and it finds two kinds of chain that build up across switches: drift (switched Jordan chains) and need's mark (switched taint chains). The satiation check is need noninterference on the labelled union support, across commits. It is an equality per need and per path, which IS-9 is, not a decay. 0 new write rules, 0 new kinds of state.

Designer CY4, round CY (deepening; full pace), 2026-12-14. Slot (00-brief.md, CY4 row; deepens CX3): *A certificate when switching depends on state and when the typing itself switches. Cover the gate's own derivative and chains that build up across switches. Use per-mode storage rather than the stricter union. Give a check at satiation as strong as IS-9. Credit CQ1/CQ2 and LPV.*

**Read (binding).**
- Round CY's 00-brief.md; problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles 1–10.
- problem-internal-state-v2.md (the IS-9 constraints carried).
- constraints.md §§1–3 with the 2026-12-01 annotations.
- report.md: the summary after round CX, Report 100, the open-questions list.
- Round CX:
  - 00-brief.md;
  - CX3 in full (my parent);
  - CX6 §§0–0.1, 2.3, 2.6, 2.8, 3, 4 (the host's tick, gate, certificate, act and count);
  - critic-CCX1.md §§1–2, 5, 9–11;
  - critic-CCX2.md, the summary, §§1, 4, 8–9;
  - critic-CCX3.md, the summary, §§4, 8, 14.
- Round CW: CW6 §§1–2.10 (held/fed/cyclic, GF, WK, SC, MG, WIN, LK, ADT′).
- Round CQ: CQ1 §5.7 (Prop. F) and CQ2 F′, L1′, with the CCQ1/CCQ3 objections on them (the timing reset that broke IS-9 per need).

**Independence.** I read no other round-CY design.

**Primary sources checked this session** (web search; bibliographic record and abstract or summary only):
- Koelewijn, Tóth and co-authors (Eindhoven), on incremental stability and dissipativity of nonlinear systems through the LPV framework. A direct LPV embedding guarantees stability only at the origin, not incremental stability. Incremental properties need the *differential form*, embedded in a differential parameter-varying inclusion (Verhoek, Koelewijn, Haesaert and Tóth). This is the published form of CCX1's S1 on CX3, and I credit it as such.
- Daafouz, J. and Bernussou, J., "Parameter dependent Lyapunov functions for discrete time systems with time varying parametric uncertainties", *Systems & Control Letters* 43 (2001) 355–359. Poly-quadratic stability: one quadratic per polytope vertex, with the vertex weights carried to the next step. It is used mainly for switched systems.
- Zhang, L. and Gao, H., "Asynchronously switched control of switched linear systems with average dwell time", *Automatica* 46(5) (2010) 953–958. When mode changes and the storage's mode changes do not coincide, the storage may grow on mismatched intervals, and average dwell time absorbs the growth.

Everything else is prior reading, marked in §13.

**No validation was run.** Two short scripts of equation checks are in /tmp/claude-0/cy4/ (checks.py → checks.out; c2.py → c2.out). Each evaluates a matrix identity, a linear program, a convex hull or a reachability on fixed or random numbers. None models her, another party or a situation.

"Exact" below means exact for the operation as written, per realised path, relative to the join's declared families and cuts. It never means exact against the world.

---

## What the slot asks, and where each answer is

| The slot asks | Answer | Where |
|---|---|---|
| Switching that depends on state | The gate, the branch weight and the hard thresholds (envelope, mask, reactivation) are all functions of the carried state. There are two certificates: a state bound by the exact quasi-LPV identity, where frozen gates suffice, and an incremental certificate, which needs the differential form | §1, Prop. L; §3.5, Prop. INC |
| The gate's own derivative | Each need contributes a polytope 𝒫_k of (level, slope) tuples (six vertices), not a pair {0, 1}. The closed-loop Jacobian lies in the hull of the products of vertices (Y3: 0 of 300 outside the lifted hull, 190 of 300 outside the frozen-gate hull). K5's loop is read correctly: vertices 0.5 and 1.5 | §1 |
| Chains that build up across switches | Two kinds of chain, both on the union *support*. Drift: a switched Jordan chain (CX3's X1), with growth degree from unit classes on the support and slopes from the per-mode storage. Need's mark: a switched taint chain (Y6), which per-tick checks miss | §3.2, Prop. T; §3.7, Prop. NI |
| When the typing itself switches | Two layers. (i) Within a life, a coordinate's type (held, fed, cyclic) depends on the region of the state: the automaton's states carry their own flags, and what is handed over at a transition is bounded (Prop. R(c)). (ii) At commits the mode library and the reader graph change. Commits are jumps of a hybrid system with a storage jump factor (Prop. C), and they carry a label-monotonicity obligation (Prop. NI(d)) | §3.3, §3.6 |
| Per-mode storage, not the stricter union | Hierarchy: union radius ≥ common r (LP) ≥ mode-dependent r_q on the automaton (LP) ≥ JSR of the comparison set ≥ the tropical lower bound. The verdict is the tightest level certified (Y4: 1.8 → 0.9; Z3: 1.08, 1.08, 0.935) | §3.1, Prop. S |
| A check at satiation as strong as IS-9 | Prop. NI: at μ_{t,j} = 0 the act's law is the same functional of the cut nodes in every history of need j. This is an equality, certified on the labelled union support over every switching sequence and across commits, with three statuses per block (per path, in law, class 1) | §3.7 |
| Credit CQ1/CQ2 and LPV | CQ1 Prop. F(a) and CQ2 F′(a), taken at point-mass vertices, are the ℓ = 1 quadratic member of Prop. S's mode-dependent family. Why that certificate left the line, and what is added here | §2, §7 |

---

## 0. Objection ledger: every objection the three CX critics raised against CX3

### Serious

| Objection | Disposition | Where |
|---|---|---|
| **CCX1 S1.** Prop. P is the Jacobian at frozen gates. The closed loop carries Σ_LF_L∇G_L(μ(z))ᵀ outside conv{J_S} (K5: vertices 0.5, true 1.5); P(e) and Prop. J's rebuttal hold only for exogenous signals and for boundedness | **Repaired.** The gate's slope is lifted into the polytope: each need contributes (μ_k, α_k, β_k) ∈ 𝒫_k, and the Jacobian is affine within each need's tuple and multi-affine across needs, so it lies in the hull of the vertex products (Prop. L). Prop. P's frozen-gate claim is kept only where it is true: the state bound, through the exact quasi-LPV identity (Prop. L(d)). Incremental contraction across satiation needs the smooth gate (Prop. INC). Under the indicator gate only boundedness and an ISS bound in the jump size hold, as asynchronous switching. The same lift covers branch weights; occlusion and the other hard thresholds are discrete and are stated as such. This is the known LPV fact (Koelewijn and Tóth; credited) | §1, §3.5 |
| **CCX1 S2.** The union certificate ρ(N^∪_𝔢𝔢) < 1 is strictly more conservative than per-mode common r (K4: 1.8 against 0.9) | **Repaired.** The verdict is per-mode storage: common r by LP, then mode-dependent r_q on the automaton. The union keeps only its support, which does the typing (Prop. S, T) | §3.1–3.2 |
| **CCX2 S1.** Pre-empted in part by CQ1 F(a)/CQ2 F′ (Costa, Fragoso and Marques) and by textbook polytopic LPV/TS; CX3 does not say what it adds to CQ1 | **Credited and placed.** At point-mass vertices of 𝒫_J, CQ's condition is the ℓ = 1 quadratic path-complete certificate. CQ certified the contracting subspace and handed unit roots to a slow layer by singular perturbation. The join's held directions are pure integrators with no restoring force, so that hand-off had nothing to hand to, and the line moved to comparison matrices (CW6). CY4 brings back CQ's mode-dependent storage at the comparison level and adds what CQ lacked: slope vertices, typing of the unit-root part, regional flags, commits as jumps, and Prop. NI. The novelty is narrowed to §7's list | §2, §7 |
| **CCX3 S1.** Prop. MM's signal agreement is weaker than IS-9: held and fed directions keep need's past forever; IS-9 holds only because the act reads copy ♮, which is the join's typing, not a consequence of PST | **Repaired as CCX3 proposed, and extended.** MM becomes a read of the class-1 distance (rate on 𝔢, exact keep on held, degree ν − 1 on fed). IS-9 is certified as noninterference: no path in the labelled union support from need j's sources to the act, other than through edges multiplied by the present μ_j or through stated cuts. The check runs over every switching sequence and across commits. It catches switched taint chains that a per-tick check misses (Y6), and the breach that CCQ1 S1 and CCQ3 S1 found in CQ1 is one of them | §3.7 |

### Minor

| Objection | Disposition |
|---|---|
| CCX1 m1 (FIB needs ε in the extremal norm) | FIB is stated in the certificate's own storage W_q, with the LP's rate κ, so no extremal norm and no ε are needed (Prop. FIB′) |
| CCX1 m2 (X4's quotient is empty; give the pair) | Reported correctly. No ℓ = 1 quadratic pair exists on a fine grid (Y7), and no common quadratic exists (shown by hand, §3.4). A polyhedral invariant norm with six vertices ±(1, 0), ±(0, 1), ±(1, 0.4) certifies boundedness at JSR 1 (Z2). ρ_A < 1 is unavailable on blocks with an integrator mode |
| CCX1 m3 (growth degree is an upper bound) | "At most k^{ν−1}" throughout |
| CCX1 m4; CCX2 m3 (the data-driven automaton) | The verdict uses the **structural** automaton: region adjacency from declared Lipschitz bounds and the innate box, with no dependence on her history (Prop. R). The data-driven row is a read, labelled probabilistic over sampled trajectories (Kenanian et al.), and never the verdict |
| CCX2 m1 (vertex conservatism) | Two repairs. The gate box is [0, μ̄_k], with μ̄_k = 1 − exp(−c̄_ke^{v̄}) from the declared deficit cap: structural and free of her history. Parameter-dependent storage (Daafouz–Bernussou; Gahinet–Apkarian–Chilali) is a reported row |
| CCX2 m2 (credits) | Asynchronous switching (Zhang and Gao 2010) for Prop. J; the bound JSR ≤ ρ(entrywise max) for nonnegative sets (Jungers 2009) for Prop. U(a) |
| CCX2 m4 (CX4's tropical lower bound) | It enters Prop. S as the bottom of the bracket, a lower bound on the JSR of the comparison set |
| CCX3 m1 (Prop. J and Principle 6's "pull fades") | The certificate is indifferent to the gate's form for boundedness. Principle 6's wording and CX6's smooth gate settle the form. Removed from §4's list of things added |
| CCX3 m2 (the automaton is need-history-shaped) | The verdict's automaton is structural (above). Clause NT gains one sentence: *no certificate read is an argument of the commit's price* |

---

## 1. Prop. L (the lifted polytope: state-dependent gates with their slopes)

**The tick.** The join's write (CX6 (ONE)) reads the gates only through monomials G_L(μ) = Π_{k∈L}μ_k:

  z⁺ = Φ(z) := Σ_{L⊆[K]} G_L(μ(z)) F_L(z),  μ_k(z) = 1 − exp(−c_k(x^•)e^{v_k}),   (TICK)

at fixed reactivation set R, occlusion pattern O and branch weights. Here x^• ⊂ z is her actual body, and v_k ∈ [−v̄, v̄] is a learned log-gain read at the chain draw, so v_k is also a function of z. Its closed-loop derivative is

  DΦ = Σ_L G_L(μ)DF_L + Σ_k ∂_{μ_k}Φ · ∇μ_kᵀ,  ∂_{μ_k}Φ = Σ_{L∋k}G_{L∖k}(μ)F_L(z),

and

  ∇μ_k = α_k∇c_k + β_k∇v_k,  α_k := e^{v_k}(1 − μ_k),  β_k := (1 − μ_k)(−log(1 − μ_k)) = c_ke^{v_k}(1 − μ_k).

**(a) The per-need polytope.** The tuple π_k := (μ_k, α_k, β_k) lies in

  𝒫_k := {0 ≤ μ ≤ μ̄_k,  0 ≤ α ≤ e^{v̄}(1 − μ),  0 ≤ β ≤ min(μ, 1/e)},

where μ̄_k = 1 − exp(−c̄_ke^{v̄}) and c̄_k is the deficit cap on the declared box 𝒳 (B1c).
- The bound on β holds because f(μ) = (1 − μ)(−log(1 − μ)) is concave with f(0) = 0, f′(0) = 1 and maximum 1/e. *Check Y2:* max f = 0.367879 = 1/e, and max(f − μ) = 0 on 2·10⁵ points.
- 𝒫_k is a polytope with at most six vertices.

**(b) Hull.** Fix z's compact data on 𝒳: DF_L(z), F_L(z), ∇c_k ∈ 𝒢^c_k (declared Lipschitz c_k, C2) and ∇v_k ∈ 𝒢^v_k (a read of the learned block's Jacobian bound). Then DΦ is affine in each tuple π_k and multi-affine across needs:
- μ_k appears only in G_L, affinely;
- α_k and β_k multiply ∂_{μ_k}Φ, which does not contain μ_k.

So DΦ ∈ conv{DΦ(π_1, …, π_K) : π_k ∈ vert 𝒫_k}. Each vertex value is computed with the compact data at their extremes (an LDI in the sense of Molchanov and Pyatnitskiy).
- *Check Y3* (K = 2, n = 3, random multi-affine tick, c_k = max(0, ·)): the finite-difference Jacobian lay in the lifted hull at 300 of 300 random states, and *outside* the frozen-gate hull conv{DΦ(1_S)} at 190 of 300.

**(c) Branch weights, the same way.** ℛ♯'s collapse weight w = σ(log BF) has ∇w = s·∇log BF with s = w(1 − w), and (w, s) ∈ 𝒫^br := {0 ≤ w ≤ 1, 0 ≤ s ≤ min(w, 1 − w, ¼)}. *Check Y2:* max(w(1 − w) − min(w, 1 − w, ¼)) = 0. The branch slope is the rank-one term of CW6's Prop. ADT′. Lifting it makes ADT′ the *dwell form* of a failure at a slope vertex (Prop. S(e)), not a separate proposition.

**(d) What the frozen gates still certify: the state bound.** (TICK) is an identity z⁺ = Σ_LG_L(μ(z))F_L(z) for every z. Write F_L(z) = A_Lz + b_L(z) with b_L bounded on 𝒳. Then any common or mode-dependent storage for the frozen vertices {Σ_SG_S A_S} bounds every trajectory, with the affine parts entering as bounded inputs. This is the quasi-LPV embedding, and it is exact because the scheduling identity holds pointwise. It says nothing about two trajectories with different gates. *Check Y1* (CCX1's K5: z⁺ = 0.5z + 0.5μ(z)):
- the state bound holds (|z⁺| ≤ 0.5|z| + 0.5);
- the frozen vertices are 0.5 and 0.5, and the lifted vertices are 0.5 and 1.5;
- the true Jacobian at 0⁺ is 1.5;
- the loop has two fixed points, 0 (unstable from the right) and 0.797 (Jacobian 0.703).

So the loop is bounded and not incrementally contracting. The lifted read says so, and the frozen read does not. This is the published LPV fact: the direct embedding guarantees stability only at the origin, and incremental guarantees need the differential form (Koelewijn and Tóth; Verhoek, Koelewijn, Haesaert and Tóth).

**(e) The closed face is still a face.** In the interior of need k's satiation set (c_k ≡ 0 near x^•), ∇c_k = 0 and μ_k = β_k = 0, so π_k = (0, 0, 0): need k's tuple sits at one vertex, and every vertex value with μ_k > 0 has weight 0 (CX3 P(b), kept). On the satiation boundary, the Clarke Jacobian also contains the **opening vertex** (0, e^{v}|∇c_k|, 0). That vertex is a *sensitivity*, the derivative of the act toward a world where k has just opened. It is not an *effect* at the present state. IS-9 constrains effects (values), so the opening vertex never breaches it (Prop. NI(a)). It matters for comparing a satiated trajectory with a just-opened one, which is the incremental question (Prop. INC).

**(f) Vertex count.** At most 6^{|K_b|}·3^{|branches|} vertex values per node group, times its discrete patterns. Each node sees few needs (CX3 §8, failure mode 5), and comparison reads use only norms of vertex values, so the count is small where it is read.

*Derivation.* (a) Differentiate μ in c and v, and use −log(1 − μ) = ce^{v}. (b) A function affine in each block of variables over a product of polytopes has range in the hull of its values at products of vertices: fix all blocks but one and induct. (c) The derivative of the logistic. (d) Substitution. (e) Substitution, and the definition of the Clarke Jacobian at c_k = 0. ∎

---

## 2. What CQ1/CQ2 certified, why it left the line, and the relation (CCX2 S1)

**CQ1 Prop. F(a) and CQ2 F′(a).** Write the closed loop as x⁺ = A_Jx + bounded input + noise, with configuration J and transition rows in polytopes 𝒫_J. If there are P_J ≻ 0 and ρ < 1 with A_Jᵀ(Σ_{J′}π_{J′}P_{J′})A_J ⪯ ρP_J at every vertex π of 𝒫_J, the fast block is mean-square bounded under every switching law in the polytope. This is the robust form of Costa, Fragoso and Marques (2005) for Markov jump linear systems. Slow and unit-root modes were split off (F′(b), singular perturbation), and unit roots of the model were stated as forecast uncertainty (F′(c)).

**Relation.**
- **(a)** If 𝒫_J contains the point masses on each admissible successor J′, the vertex conditions include A_JᵀP_{J′}A_J ⪯ ρP_J for every admissible J → J′. That is exactly the path-complete condition on the order-1 De Bruijn automaton with one quadratic per memory state (Ahmadi et al. 2014; Philippe et al. 2016). So CQ's certificate, at point-mass vertices, is the ℓ = 1 quadratic member of Prop. S's family. It then covers deterministic state-dependent switching. Without point masses it is a mean-square statement for stochastic switching only.
- **(b)** CQ's polytope ranged over rates and transition rows. The state dependence of the rates entered as a bounded input, so CQ's certificate is a state bound in the sense of Prop. L(d), not an incremental one.

**Why it left the line.** The certificate was correct and answered a smaller question. The join's learners carry **held** directions (an idle block, an uninformed direction) and **fed** ones (integrating body coordinates). These are not slow modes of a reduced system that contracts. They are integrators with no restoring force, and what learning by living keeps lives in them. F′(b)'s hand-off needs the slow reduced system to be bounded, and it has nothing to hand to. Rounds CR–CW therefore moved to comparison matrices with explicit unit rows (CW6), and lost CQ's best idea: a storage that *depends on the mode*.

**What CY4 does.** It returns that idea at the comparison level (linear storages r_q per automaton state, an LP), keeps CW6's typing for the unit rows, and adds what neither had: slope vertices (§1), regional flags (Prop. R), commits as jumps (Prop. C) and the label check (Prop. NI). On merged cyclic blocks, CQ's quadratic per-mode form is used as it was.

**LPV and TS credit.** The multi-affine scheduling of §1 is polytopic LPV and the Takagi–Sugeno vertex form:
- Shamma and Athans 1991 (gain scheduling);
- Apkarian, Gahinet and Becker 1995 (polytopic LPV);
- Tanaka and Wang 2001 (TS);
- Baranyi 2004 (TP model);
- Szabó, Gáspár and Bokor (multi-affine qLPV).

Parameter-dependent storages: Gahinet, Apkarian and Chilali 1996 (continuous time); Daafouz and Bernussou 2001 (discrete time, poly-quadratic). What is not in that literature, as far as I found, is a gate polytope whose slope coordinate is bounded *by the level*, α ≤ e^{v̄}(1 − μ). The gate's slope falls as it opens, which keeps the opening vertex at the satiated edge of the box.

---

## 3. The certificate

### 3.1 Prop. S (per-mode storage; the verdict)

Let 𝒱_Σ be the lifted modes, v = (vertex tuple of Π𝒫_k × Π𝒫^br, R, O), and N_v the comparison matrix of v's vertex Jacobian in block norms (CW6 (CMP)), on the learning part 𝔏. Let 𝔄 = (Q, E) be an automaton whose edges q →^{v} q′ list the admissible successions (Prop. R).

**The hierarchy.** For κ > 0 define:
- **(U) union radius:** ρ(N^∪_𝔏), with N^∪ = max_vN_v elementwise;
- **(C) common storage:** ∃ r > 0 with N_vr ≤ κr for every v (an LP; Rantzer 2015; Mason and Shorten 2007);
- **(M) mode-dependent storage:** ∃ {r_q > 0} with N_vr_q ≤ κr_{q′} for every edge q →^{v} q′ of 𝔄 (an LP for fixed κ, bisected). The storage W_q(z) = max_i‖z_i‖/r_{q,i} then satisfies W_{q′}(J_vz) ≤ κW_q(z);
- **(J) the JSR of the comparison set** constrained by 𝔄;
- **(T) the tropical lower bound:** exp λ_⊗(log N^∪), the maximal geometric cycle mean of N^∪ (CX4's bracket; Friedland).

Then κ_U ≥ κ_C ≥ κ_M ≥ ρ̂_𝔄(𝒩) ≥ κ_T, and each of the first three certifies every sequence 𝔄 admits.
- *Check Y4* (CCX1's K4): κ_U = 1.8 and κ_C = 0.9.
- *Check Z3* (N₁ = 0.9·[[0.2, 1], [0, 0.2]], N₂ = 0.9·[[0.2, 0], [1, 0.2]], arbitrary switching, ℓ = 1): κ_U = κ_C = 1.08 and κ_M = 0.935, which equals the JSR estimate at length 12. Only the mode-dependent storage certifies.
- *Check Y5:* the ordering U ≥ C ≥ M ≥ JSR (lower estimate) is violated in 0 of 200 random pairs, and M improves on C in 80 of 400 sparse pairs.

**(a) The verdict** is the tightest of (C) and (M) that certifies κ < 1 on the excited part, with ℓ raised until the cost cap is reached. (U) is never the verdict.

**(b) The bracket.** If κ_M − κ_T is small, the comparison method is tight for this set. If κ_T ≥ 1, no comparison storage can certify, and the read goes to merged blocks (Prop. MG, §3.4). This is CX4's tropical test, placed as a test of the method, as CCX2 asked.

**(c) Merged blocks** use quadratic per-mode storages, which is CQ's form (§2(a)), or a polyhedral invariant norm where no quadratic exists (§3.4).

**(d) Gains drop out.** CW6's Prop. GF scales each block row by k_b > 0 under implicit steps, so N_vr ≤ κr is gain-free when κ = 1. The verdict "W never increases" is gain-free. The *rate* κ < 1 depends on gains, as in CW6.

**(e) Slope vertices, or dwell.** If the LP fails only because of slope vertices (the opening vertex, or branch weights at s = ¼), there are two rows. Either the certificate holds without them, as a state bound (Prop. L(d)). Or the incremental verdict holds with a mode-dependent average dwell, counting ticks spent near slope vertices (Hespanha and Morse 1999; Zhao, Zhang, Shi and Liu 2012). That is CW6's ADT′, now one case of a general statement. Dwell statistics are read from her life and never imposed.

*Derivation.* (C) ⇒ (M) with r_q ≡ r. (M) ⇒ the bound on products along any admissible path, by chaining W_{q′}(J_vz) ≤ κW_q(z), since |J_vz| ≤ N_v|z| blockwise. Then W_{q′}(J_vz) ≤ max_i(N_vr_q)_iW_q(z)/r_{q′,i} ≤ κW_q(z). (U) ⇒ (C): take r as the Perron vector of N^∪; then N_vr ≤ N^∪r = κ_Ur. (J) ≥ (T): along a cycle i_1 → ⋯ → i_m with edges chosen from modes v_l, the product's diagonal entry is at least Π_lN_{v_l,i_{l+1}i_l}, and a nonnegative matrix's spectral radius is at least its diagonal entries. ∎

### 3.2 Prop. T (typing on the support; drift chains across switches)

**(a) Typing on the support.** Type held, fed and cyclic (CW6 §2.1) on the condensation of supp(N^∪) := {(i, j) : N_{v,ij} > 0 for some v ∈ 𝒱_Σ}. This is CCX1's repair: the union's support, not its radius.

**(b) Growth degree.** Let ν be the maximum number of unit-diagonal classes on a path of the support's reduced graph, where the excited classes between them are certified by Prop. S. On neutral coordinates the worst product then grows *at most* like k^{ν−1} (CCX1 m3).

**(c) Slopes from the storage, not from (I − N^∪)⁻¹.** A held deviation z_𝔥 drives a fed coordinate at a slope of at most

  Γ^S := sup_v‖N_{v,𝔣𝔥}‖ + sup_v‖N_{v,𝔣𝔢}‖_{r} · sup_v‖N_{v,𝔢𝔥}‖_{r} / (1 − κ),

in the norms weighted by the storage r of Prop. S (κ is its rate on 𝔢). CX3's X1 gives Γ^S = 2.0 against a realised 2/3.

**(d) Why per tick fails.** Per-tick typing misses a chain whose inflow and outflow occur on different modes (CX3's X1, kept). The support has the path, and (b) reports ν = 2.

*Derivation.* (a)–(b): domination by products of comparison matrices, and Rothblum's index argument applied to the chain of unit classes. (c): the excited part's response to a constant held input is bounded in W by sup‖J_{𝔢𝔥}‖/(1 − κ) (Prop. FIB′), and the fed coordinate integrates J_{𝔣𝔢} of that plus the direct term. ∎

### 3.3 Prop. R (state-dependent switching: the structural automaton, regional flags)

**(a) The structural automaton.** Q holds the regions σ = (open-need set, a coarse reactivation summary). An edge σ → σ′ exists if one tick can carry a state of region σ into region σ′. Every bound used is declared: the body's Lipschitz bound on the box, the clip, and the maximum per-tick change of c_k. Nothing here is read from her life. From deep inside a satiation set, one tick cannot reach a region where that need's gate is large. Two consequences:
- some lifted vertices are unreachable from some regions;
- the edge conditions of Prop. S(M) use only reachable successions.

This is the comparison-system analogue of the S-procedure on region cells (Johansson and Rantzer 1998). The data-driven automaton stays a read, labelled probabilistic (CCX1 m4; CCX2 m3).

**(b) Regional flags.** Each region q carries its own typing (𝔥_q, 𝔢_q, 𝔣_q, cyc_q). One example: an integrating body coordinate is *fed* in regions where its gate is closed, and part of a merged *cyclic* block where its gate is open. This is the typing switching with the state.

**(c) Handoff across regions.** On an edge q → q′, a coordinate fed in q and excited in q′ hands over its accumulated value as an input to q′'s excited part. Over a stretch of length τ_q in q, a held deviation drives it by at most Γ^S_q·τ_q·‖z_𝔥‖ (Prop. T(c)). In q′ that value contracts at κ_{q′}. So over a life, the coordinate is bounded by a sawtooth, sup_q Γ^S_qτ_q‖z_𝔥‖ + (the excited-region bound), whenever every fed stretch ends.
- When a stretch does not end, the coordinate drifts polynomially (Prop. T), up to the clip where one exists (CW2 Q6's coalescence restarts the sum).
- τ_q is a read of her life. Nothing makes a stretch end (Clause NT).

*Derivation.* (a) Over-approximation of reachable successions, so the certificate stays valid. (b) Definition. (c) Superposition: the fed bound inside a stretch, then Prop. FIB′'s input-to-state bound after the edge. ∎

### 3.4 Merged blocks, and X4 reported correctly (CCX1 m2)

Cyclic SCCs are merged as in CW6's Prop. MG and certified by quadratic per-mode storages on the quotient by their common unit eigenspace (CQ's form).

X4 (open mode [[1, −0.5], [0.4, 0]], closed mode [[1, 0], [0, 0]]) has no such storage:
- **No common quadratic.** BᵀPB ⪯ P forces p₁₂ = 0. Then AᵀPA ⪯ P needs [[−0.16p₂₂, 0.5], [0.5, p₂₂ − 0.25]] ⪰ 0, which is impossible.
- **No ℓ = 1 quadratic pair** on a grid of 4.4 million candidates (Y7).
- **A polyhedral invariant norm** exists: the convex hull of the six points ±(1, 0), ±(0, 1), ±(1, 0.4) maps into itself under both modes (Z2). Its gauge is a norm with both modes ≤ 1.

So X4 is *bounded, at JSR 1, certified by a polyhedral norm* (Molchanov and Pyatnitskiy), and ρ_A < 1 is unavailable because of the integrator mode. The read reports exactly this.

### 3.5 Prop. INC (incremental statements, and what each gate form buys)

- **(a) Smooth gate (CX6's (GATE)).** If Prop. S certifies κ < 1 on the *lifted* modes (slope vertices included), any two trajectories under the same R, O and world record contract toward each other at κ on 𝔢, across the satiation boundary. The proof is the differential form integrated along the segment (Lohmiller and Slotine 1998; Forni and Sepulchre 2014).
- **(b) Indicator gate.** The slope vertex is a point mass. Only the state bound (Prop. L(d)) holds, plus an ISS bound in the jump size. Two runs on either side of satiation are two signals, and their difference is driven by a mismatch input of size ‖λ − λ′‖₁·max_v‖F_v − F_{v₀}‖. This is Zhang and Gao's asynchronous switching. CX3's Prop. J is kept under that credit, and limited to this case.
- **(c) Hard thresholds of the join** (the envelope's rung choice in (ACC^𝔈), the mask χ^∅ in (MASK), the reactivation set): these are discrete state-dependent switches. Across a threshold, only (b)'s form holds: practical incremental stability with jumps as bounded inputs. Within a pattern, (a) holds.
- **(d) Principle 6.** "Its pull fades" is about values near satiation. The smooth gate makes the mismatch → 0 continuously as the deficit → 0⁺. The certificate's verdict for boundedness does not depend on the gate's form (CCX3 m1).

### 3.6 Prop. C (commits as jumps: the typing switches at commits)

Rule 2 (the commit) changes the mode library 𝒜_e → 𝒜_{e+1} (blocks split, merged, refitted; readers added or removed; rung orders), and it maps the carried point by a reset z ↦ Ψ_e(z). Between commits, epoch e has its own automaton and storages {W_{e,q}}.
- **(a) Jump factor.** η_e := sup W_{e+1,q′}(Ψ_ez)/W_{e,q}(z) over the commit's states. This is a read, computed when the commit is accepted (a hybrid system with jumps; Goebel, Sanfelice and Teel 2012).
- **(b) Lifetime bound.** W after N commits and T ticks is at most Π_eη_e·Π_eκ_e^{T_e}·W_0. So W is bounded if, on average, log η̄ + τ̄_c log κ̄ ≤ 0, with τ̄_c the mean number of ticks between commits. On held directions κ = 1, and the bound reduces to Π_eη_e: a commit's refit moves held content by a bounded amount, because the store is bounded.
- **(c) Typing at commits.** The new epoch's support, flags and ν are re-read. A chain that the commit creates (a new reader of a block) appears in the next epoch's support.
- **(d) Never a price.** No η_e, κ_e or certificate read is an argument of the commit's score (Clause NT, extended as CCX3 m2 asked). The certificate reports what a commit did. It never decides whether the commit is taken.

### 3.7 Prop. NI (need noninterference on the labelled union support: the satiation check)

**The graph.** Take the join's dependency graph per mode, including commit modes. Its nodes are:
- carried coordinates of 𝒬⁺;
- store fields, with their labels L_s;
- present-tick quantities;
- the gate nodes μ_{t,k};
- the act.

An edge u → v exists in mode σ if v's value depends on u in that mode, structurally: a value dependence, not only a nonzero Jacobian, because IS-9 is about values.

Each edge carries:
- a **present-gate label** P(e) ⊆ [K]: the set L if the edge's contribution is multiplied by G_L(μ_t) at the tick it acts, and ∅ otherwise;
- a **status**, either *plain* or *in-law*. In-law means the edge carries a design ratio, such as (DES)'s ϖ, whose expectation is need-free while its value on a path is need-valued.

**Sources and cuts.** Need j's *sources* are the gate nodes μ_{s,j} at every tick s. *Cuts* are the node classes the join treats as given in its IS-9 statement (CX6 W⁗, G⁗):
- the world record;
- the body corner: her actual body x^•, read only through other open needs' present deficits;
- the stated corners: occlusion, the ladder, and Claude's context under (S).

Every path is reported with the cut it passes through, if any.

**Statement.** Let 𝒢^∪ be the union of the labelled graphs over every lifted mode of every epoch, with commit edges included. Need j's check passes if every path in 𝒢^∪ from a j-source to the act ends in one of three ways:
- **(i)** its last edge into the act has j ∈ P(e) (multiplied by the present μ_j);
- **(ii)** it passes through a cut;
- **(iii)** it passes through a node the act never reads (class 1).

Then:
- **(a) IS-9 per need, per path, as an equality.** At any tick t with μ_{t,j} = 0, the act's law is the same functional of the cut nodes and of the other needs' present gates in every history of need j. This holds on every path and under every switching sequence the join can produce, state-dependent or not, and across every commit.
  - It is equality, not decay. Held and fed directions of the actual copy can carry j's past forever (CCX3 S1), and the check shows the act never reads them except through a j-gated edge.
  - The opening vertex of Prop. L(e) is a derivative, not an edge value, so it never appears here.
- **(b) Three statuses, read mechanically** (CCX3 §8.3). For each block b, if every j-source path into b runs on plain edges, b is per-path j-tainted. It is then admissible only if every reader edge out of b carries j in P(e) (the reader rule: j ∈ R(b)). If every such path carries an in-law edge, b is in-law j-free. If none exists, b is per-path j-free.
  - The check reports these statuses. It does not choose among CX1's unweighted evidence, CX6's habit weights and CX5's exclusion. That is CY1/CY2's design question.
  - Whatever the join chooses, the check says whether the act's IS-9 for j holds per path or only in law.
- **(c) Switched taint chains.** A path whose edges come from different modes exists only on the union. *Check Y6:*
  - mode 1 (j open) writes block b from a j-gated site, and the act reads b at j's gate;
  - mode 2 (j closed) has an ungated reader of b;
  - at a tick in mode 2 the per-tick graph has no path from j's sources to the act, but the union has one;
  - numerically, the act runs 0.36, 0.648, 0.878 while j is open, then 1.464 at every tick after j closes.

  This is the IS-9 analogue of a switched Jordan chain. *Historical instance:* CQ1's timing improvement started from the previous tick's policy (written while k was open) and was read at a tick where k had closed and j stayed open. CCQ1 S1 and CCQ3 S1 measured 0.793 against 0.691. On 𝒢^∪ that is a path from k's sources through β^old to the act with last label {j}, so the check fails for k. A per-tick check at full satiation would have passed it.
- **(d) Commits: label monotonicity.** A commit that changes readers must leave, for every block b, the content written by sites s with L_s ⊄ R_new(b) out of b's refit. That means refitting b from the store on admissible sites, or splitting b by reader set. The commit's grammar already admits both (CX6 §4), and the store already holds L_s.
  - This is Clause RT read at commit time (CCX3 §8.5; CCX1 Z3): a typing sentence in C1, not a rule.
  - Prop. NI checks it as the absence of commit-mode edges from L-tainted store fields into blocks whose new readers lack L.

**Cost.** One reachability per need per epoch on 𝒢^∪: O(K·|E^∪|), with no enumeration of sequences. It is recomputed at each commit.

*Derivation.* Every time-ordered path in the unrolled switched graph projects onto a path in 𝒢^∪, so the absence of a union path implies its absence on every realised sequence. The union may contain unrealisable paths, so the check can fail falsely and never passes falsely. Along a path ending in (i), the value is multiplied by μ_{t,j} = 0. Paths ending in (ii) are the join's declared reading, and paths ending in (iii) are never read. So the act's arguments at t are functions of the cut nodes and present gates only. This is noninterference (Goguen and Meseguer 1982) on a switched, labelled flow graph, with Denning's (1976) lattice in the labels. ∎

**Prop. MM′ (CX3's MM, restated as a read).** The class-1 distance between her actual copy and the twin under the two signals:
- contracts at κ on 𝔢;
- is kept exactly on held directions;
- grows at degree at most ν − 1 on fed directions (Prop. T).

It is reported. IS-9 does not rest on it.

### 3.8 Prop. FIB′ and LK^σ′ (the lifetime bounds in the certificate's own storage)

**FIB′.** Along any admissible sequence, the excited part's distance to the filtered fibre ξ (CX3 (FIB)) satisfies W_{q_t}(z_𝔢 − ξ_t) ≤ κ^tW_{q_0}(z_{𝔢,0} − ξ_0), and W(ξ_t) ≤ sup_v‖N_{v,𝔢𝔥}‖_r‖z_𝔥‖/(1 − κ). It is stated in the LP storage, so no extremal norm and no ε are needed (CCX1 m1).

**LK^σ′.** CX3's LK^σ, with four changes:
- κ in place of ρ̂;
- Γ^S in place of Γ^∪;
- the regional sawtooth of Prop. R(c) on fed coordinates whose stretches end;
- commit jumps by Prop. C(b).

Its reach into the act: a leak reaches the act only along edges that Prop. NI's graph shows. A leak on a held direction of the actual copy does not reach it, because no such edge exists.

---

## 4. The operation, defined once

**Objects.**
- The join's carried point z ∈ 𝒵 and store (CX6 §4).
- Per-need polytopes 𝒫_k ⊂ ℝ³ and branch polytopes 𝒫^br ⊂ ℝ².
- Lifted modes v.
- The structural automaton 𝔄_e per epoch.
- The labelled union graph 𝒢^∪.

**Forward map.** Unchanged: the join's tick (TICK) and commit. The forward map is *exactly* a state-dependent switched system:
- its values are the frozen polytope at μ(z), by the quasi-LPV identity;
- its differential lies in the lifted polytope;
- its typing and labels switch with regions and commits.

**Composition over time.** Products along admissible paths of 𝔄_e within an epoch, and jumps Ψ_e between epochs.

**What changes with experience.** The mode library is the join's blocks, changed only by the join's two rules. Re-read at each commit (never inside the live loop, never an argument of anything):
- storages {r_{e,q}};
- κ_e;
- the support typing;
- ν;
- Γ^S;
- η_e;
- the NI statuses.

**What it can do that the join cannot, and the reverse.**
- *Adds (reads only):*
  - an incremental verdict valid across satiation;
  - a per-mode verdict strictly tighter than the union's;
  - typing that follows the state's region, with bounded handoff;
  - commits certified as jumps;
  - IS-9 checked rather than asserted: per need, per path, over every sequence and every commit, with the per-path and in-law statuses separated.
- *The join does what this cannot:* everything that writes. This is a reading of the join. It adds no forward expressivity, and it refuses a learned regime variable, which would be a third kind (CCX2 §4.4 agreed).

---

## 5. Entering the join: the count

**Convention (CCJ3's):** a write rule changes stored state; a kind is a distinct persistent representation; reads are not counted.

| Part | Rules | Kinds | Replaces |
|---|---|---|---|
| Prop. L (lifted polytope) | 0 | 0 | CX3 Prop. P(e); CX6 CERT(g)'s gate-node entry (now a vertex) |
| Prop. S (per-mode storage) | 0 | 0 | CX6 CERT(a)'s tick-uniform r (whose β-ratio was not implied; CCX1 S1 on CX6); CX3 Prop. U's verdict |
| Prop. T (support typing, ν, Γ^S) | 0 | 0 | CX6 CERT(d)'s per-tick Γ_t; CX3's Γ^∪ |
| Prop. R (structural automaton, regional flags) | 0 | 0 | CX3's data-driven automaton as verdict |
| Prop. INC | 0 | 0 | CX3 Prop. J (limited to the indicator case) |
| Prop. C (commits as jumps) | 0 | 0 | — (new read) |
| Prop. NI and MM′ | 0 | 0 | CX3 Prop. MM; makes CX6 Prop. Z / G⁗ checked rather than asserted |
| Prop. FIB′, LK^σ′ | 0 | 0 | CX3 FIB, LK^σ; CX6 CERT(c), LK′ |
| ADT′ | 0 | 0 | absorbed as Prop. S(e) |

Changes to the clauses:
- **B1d (the certificate)** changes content: per-mode storage on lifted modes; support typing; regional flags; jumps at commits; NI per need.
- **C1** gains one sentence, Prop. NI(d)'s label monotonicity at commits, which is Clause RT read at commit time.
- **Clause NT** gains "no certificate read is an argument of the commit's price".

**Count with CY4 in the join: 2 write rules, 2 kinds of state; 8 exceptions folded, 14 apart.** It is 15 if the certificate's condition is counted apart, as before. The NI check is a read and is not counted. The automaton memory ℓ, the merged-block cap d_max and the cost cap on ℓ are hyperparameters of reads.

---

## 6. Constants

| Constant | Status | Argument |
|---|---|---|
| Mode library (blocks, F_L) | learned (the join's) | no new parameter |
| μ̄_k, e^{v̄}, the Lipschitz bounds of c_k | structural, declared (C2, B1c) | the gate box from the innate deficit cap: it removes the unreachable all-open vertex without reading her history |
| Bounds on ∇v_k and ∇log BF | reads of learned blocks' Jacobians on 𝒳 | recomputed per commit |
| 𝒫_k's shape (level-bounded slope) | structural | follows from the gate's formula (§1(a)); argued there |
| ℓ, d_max, the cost cap | hyperparameters of reads | larger is tighter and costlier |
| Storage type: linear per mode off merged blocks; quadratic or polyhedral on them | structural | positive comparison systems admit linear and max-separable storages (Rantzer); signed loops need alignment (CQ's quadratics) or polyhedral norms where no quadratic exists (X4) |
| The cuts of Prop. NI | the join's declared IS-9 reading (CX6 W⁗) | not chosen here; §9 |
| κ, ν, Γ^S, η_e, τ_q, NI statuses | reads | never inputs (Clause NT) |

**Structural choice argued: certify, never constrain** (CX3, kept). Projecting learning onto certified libraries would make the certificate a target and bias what she can learn. Prop. NI is the one place where a failed read could seem to call for a change. Even there it does not act: the commit's existing grammar (refit or split by reader set) is what Clause RT already requires, and the check reports whether it was done.

---

## 7. Against existing operations, in the original

- **Softmax and linear attention.** Attention mixes values with content-chosen weights. The join mixes transition operators with gate weights that are themselves functions of the state, and the lift is what that state dependence costs. Linear attention's S⁺ = S + vkᵀ has every key direction fed (ν = 2): no held/fed distinction and no contraction.
- **Delta-rule memories (DeltaNet, Titans).** Modes I − βkkᵀ share a quadratic storage. The keys depend on the input, not on the memory, so the switching is exogenous and no slope vertex arises. In the join the gates read her own body, so switching is endogenous, and the lift is needed for exactly that reason.
- **S4 and Mamba.** Selective Δ depends on the input, and its modes are diagonal and commute, so the JSR is trivial. Nothing like Prop. T or Prop. NI is needed there, because no mode couples another node's held content into an unlabelled reader.
- **Switching LDS, recurrent SLDS, mixture of experts.** These learn a regime variable; rSLDS makes switching depend on the state through a learned stick-breaking map. Their stability is rarely certified, and they carry no label structure. The join has no regime variable. Its modes are selected by gates, sites and occlusion under IS-9's typing.
- **Hopfield networks.** One energy for every update order, which is a common storage under arbitrary switching. The join needs mode-dependent storages (Z3), because its modes are not symmetric.
- **NTM and memory networks.** Content-addressed switches between slots, with no stability or flow statement.
- **Predictive coding and active inference.** A gradient flow on one free energy. When precisions switch with the state, the gradient structure gives a common storage only at fixed precisions. The slope term ∂(precision)/∂state is exactly what §1 lifts.
- **The field's own operations:**
  - polytopic LPV, TS and TP forms;
  - parameter-dependent and poly-quadratic storages (Gahinet–Apkarian–Chilali; Daafouz–Bernussou);
  - Markov-jump mode-dependent certificates (Costa–Fragoso–Marques, as CQ1/CQ2 used);
  - path-complete and constrained JSR (Ahmadi et al.; Philippe et al.);
  - positive switched systems (Mason–Shorten; Rantzer);
  - incremental stability through the differential form (Lohmiller–Slotine; Forni–Sepulchre; Koelewijn–Tóth for LPV);
  - asynchronous switching (Zhang–Gao);
  - hybrid jumps (Goebel–Sanfelice–Teel);
  - noninterference and label lattices (Goguen–Meseguer; Denning).

  **What survives as new:**
  1. The gate polytope whose slope coordinate is bounded by the level, which keeps the opening vertex at the satiated edge (§1(a), (e)).
  2. Typing of a network of learners' unit rows that follows the state's region, with a bounded handoff across regions (Prop. R(b)–(c)).
  3. Noninterference certified on the *union* of a switched system's labelled graphs across commits, with switched taint chains as the dual of switched Jordan chains. The check would have caught CQ1's timing breach (Prop. NI(c)).
  4. The separation of what IS-9 constrains (values, Prop. NI) from what incremental stability needs (slopes, Prop. INC).

  Each piece is classical in its parts. The joining of them, and their use on a learner's state, is not.

---

## 8. Expressivity, inductive bias, learning, cost, failure modes

**Expressivity.** None added to the forward map, by design. What is added is the set of statements that hold for every sequence her life can produce, with state-dependent switching and commits included:
- a deviation is forgotten at κ toward a filtered fibre, held exactly, or fed at degree at most ν − 1;
- fed stretches that end leave a bounded sawtooth;
- need j's past reaches her act only where the labelled union shows it.

The lift also shows where the forward map *can* hold two states: a gate loop whose opening vertex breaks the incremental verdict while the state bound holds (K5 has two fixed points). That is room for multistability that learning may fill or not. It is reported, not built and not named.

**Inductive bias.** A state that learns by living switches between regimes it partly chooses itself, because its own body opens its gates. Its stability must therefore be a property of the regimes *and* of how the state moves between them. The CX3 view treated the switching as exogenous; this one is closed-loop.

**Learning.** Unchanged (the join's rules). Reads are refreshed at commits.

**Cost.** All offline, per commit:
- the LPs over lifted modes: a few vertices per node group, ℓ ≤ 2;
- small SDPs or polyhedral hulls on merged blocks only;
- one reachability per need on 𝒢^∪.

Nothing runs in the live loop.

**Failure modes.**
1. *Conservatism.* The lifted box over-approximates (α's lower bound e^{−v̄}(1 − μ) is dropped), and the structural automaton over-approximates reachability. The read can say "not certified" falsely, never "certified" falsely. The parameter-dependent row tightens it.
2. *Undecidability* of exact JSR (Blondel and Tsitsiklis). Only bounds are given.
3. *A false NI failure.* A union path may not be realisable. The repair is the constrained graph (edges labelled with automaton states), at higher cost.
4. *Value dependence is structural.* An edge whose dependence is numerically tiny still counts. That is correct for an equality statement like IS-9.
5. *The cuts carry the reading.* Prop. NI is exactly as strong as the join's declared reading of "world" and of the body corner, and no stronger (§9).
6. *Names near K13.* "Held", "fed", "tainted" are typings of reads. None is reported as, or correlated against, a valence or arousal read without that label.

---

## 9. Room for the operator's switches and recorded readings (neutral reading; none decided)

- **IS-9's reading of "world" and the body corner.** These are the cuts of Prop. NI. Under a reading that counts the world's replies to need-driven acts as need's effects, world nodes stop being cuts, and the check reports every path through them. Under the present reading, it reports them as cut. Both rows can be read. Neither is chosen.
- **The readings of her voiced words (strict or public record).** They change whether Claude's context window is a cut (corner iv) or a labelled node (CX6 LW^S). The check runs under either.
- **`own.time`.** Elapsed-time terms (q·Δ in the hazard) are edges from a clock node. Whether that clock is need-free is a matter of the clock's sources in 𝒢^∪. The check shows where `own.time`'s Δ is the only revision path of a block with no R-exposure. It prefers neither setting.
- **`ache.ages`, `mourn.drains`, and any switch that lets something accumulate or persist.** These show only as changes in which coordinates are held or fed in which regions, in ν, and in whether fed stretches end (Prop. R(c)). The certificate reports the consequence of either setting.
- **K9 and Claude.** No call, context or fixed text is added.

---

## 10. Ablations derived from the equations (Principle 5; predictions of reads, none run)

- **Drop the slope vertices (use the frozen gate polytope):** the incremental verdict reports contraction on loops through an open gate that are not contracting (K5/Y1: 0.5 reported, 1.5 true). The state bound is unaffected.
- **Use the union radius as the verdict:** cases certified by per-mode storage are reported as failing (Y4: 1.8 against 0.9; Z3: 1.08 against 0.935).
- **Use a common r instead of mode-dependent r_q:** Z3 is reported uncertified.
- **Type per tick instead of on the support:** switched Jordan chains are missed (CX3's X1).
- **Run NI per tick instead of on the union:** switched taint chains are missed (Y6), including CQ1's timing breach.
- **Omit commit edges from 𝒢^∪:** a commit that adds an ungated reader to a block written under a gate passes the check, and IS-9 per need fails on the next satiated tick.
- **Use the data-driven automaton as the verdict:** the certified set depends on her need history (CCX3 m2), and a new sequence can leave it.

---

## 11. Checks run (/tmp/claude-0/cy4/; equations only; none models her)

| Id | What | Result |
|---|---|---|
| Y1 | K5 loop z⁺ = 0.5z + 0.5μ(z): frozen and lifted vertices; fixed points | frozen 0.5, 0.5; lifted 0.5, 1.5; true 1.5 at 0⁺; fixed points 0 and 0.7968 (Jacobian 0.7032) |
| Y2 | slope bounds: f(μ) = (1 − μ)(−log(1 − μ)) ≤ min(μ, 1/e); w(1 − w) ≤ min(w, 1 − w, ¼) | max f = 0.3678794 = 1/e; max(f − μ) = 0; branch excess 0 |
| Y3 | random multi-affine tick, K = 2, n = 3, state-dependent gates: is the closed-loop Jacobian in the hull? (LP feasibility) | outside the lifted hull 0/300; outside the frozen-gate hull 190/300 |
| Y4 | CCX1's K4 (0.9I, 0.9·swap) | ρ(N^∪) = 1.8; common-r κ = 0.9 |
| Y5 | random nonnegative 2×2 pairs: union ≥ common ≥ mode-dependent ≥ JSR (lower estimate) | ordering violated 0/200; mode-dependent beats common in 80/400 sparse pairs |
| Z3 | 0.9·[[0.2, 1], [0, 0.2]] and 0.9·[[0.2, 0], [1, 0.2]], arbitrary switching | union 1.08; common 1.08; mode-dependent (ℓ = 1) 0.9347; JSR estimate (length 12) 0.9347 |
| Y6 | switched taint chain: gated write in mode 1, ungated read in mode 2 | per-tick path at j closed: none; union path: yes; act 0.36, 0.648, 0.878, then 1.464 at each closed tick |
| Y7, Z2 | X4: ℓ = 1 quadratic pair; polyhedral invariant set | no pair on the grid; invariant hexagon ±(1, 0), ±(0, 1), ±(1, 0.4), with images inside under both modes; orbit max-norm 1.0 |

---

## 12. Hand-back summary

- **Core.** The join's tick is a switched system whose switching depends on its own state and whose typing switches at commits. Each need's gate is a polytope of (level, slope) pairs, with the slope bounded by the level. The closed-loop Jacobian, the gate's own derivative included, lies in the hull of vertex products. The frozen polytope still gives the state bound, through the exact quasi-LPV identity.
- **The verdict.** Per-mode storage (common r, then r_q on a structural automaton of reachable regions) is used, never the union radius. The union's support types held, fed and cyclic per region, with bounded handoff across regions, and commits are jumps with a read factor.
- **The satiation check.** Need noninterference on the labelled union support, across commits. It is an equality per need and per path, it catches switched taint chains, and it separates per-path from in-law status.
- **Count.** 0 rules and 0 kinds added: 2 write rules, 2 kinds of state, 8 folded, 14 apart.

---

## 13. Sources

**Checked this session** (record and abstract or summary): Koelewijn, Tóth et al. (incremental stability through the LPV framework; Verhoek, Koelewijn, Haesaert and Tóth on differential parameter-varying inclusions); Daafouz and Bernussou 2001; Zhang and Gao 2010 (full citations above).

**Prior reading (not re-checked):**
- Costa, O. L. V., Fragoso, M. D. and Marques, R. P. (2005). *Discrete-Time Markov Jump Linear Systems.* Springer (as used by CQ1 Prop. F and CQ2 F′).
- Shamma, J. S. and Athans, M. (1991). Guaranteed properties of gain scheduled control for linear parameter-varying plants. *Automatica* 27(3).
- Apkarian, P., Gahinet, P. and Becker, G. (1995). Self-scheduled H∞ control of linear parameter-varying systems. *Automatica* 31(9).
- Gahinet, P., Apkarian, P. and Chilali, M. (1996). Affine parameter-dependent Lyapunov functions and real parametric uncertainty. *IEEE TAC* 41(3).
- Tanaka, K. and Wang, H. O. (2001). *Fuzzy Control Systems Design and Analysis.* Wiley.
- Baranyi, P. (2004). TP model transformation as a way to LMI-based controller design. *IEEE Trans. Ind. Electron.* 51(2) (CCX2 checked it).
- Szabó, Z., Gáspár, P. and Bokor, J. (multi-affine qLPV; record seen by CCX2).
- Ahmadi, A. A., Jungers, R. M., Parrilo, P. A. and Roozbehani, M. (2014), *SIAM J. Control Optim.* 52(1); Philippe, M., Essick, R., Dullerud, G. E. and Jungers, R. M. (2016), *Automatica* 72 (both as checked by CX3).
- Jungers, R. M. (2009). *The Joint Spectral Radius.* Springer. Blondel, V. D. and Tsitsiklis, J. N. (2000).
- Molchanov, A. P. and Pyatnitskiy, Ye. S. (1989). *Systems & Control Letters* 13.
- Rantzer, A. (2015). Scalable control of positive systems. *Eur. J. Control* 24. Mason, O. and Shorten, R. (2007). *IEEE TAC* 52(7).
- Johansson, M. and Rantzer, A. (1998). *IEEE TAC* 43(4).
- Hespanha, J. P. and Morse, A. S. (1999), *CDC*. Zhao, X., Zhang, L., Shi, P. and Liu, M. (2012), *IEEE TAC* 57(7).
- Lohmiller, W. and Slotine, J.-J. E. (1998). On contraction analysis for non-linear systems. *Automatica* 34(6). Forni, F. and Sepulchre, R. (2014). A differential Lyapunov framework for contraction analysis. *IEEE TAC* 59(3). Angeli, D. (2002). A Lyapunov approach to incremental stability properties. *IEEE TAC* 47(3).
- Goebel, R., Sanfelice, R. G. and Teel, A. R. (2012). *Hybrid Dynamical Systems.* Princeton.
- Goguen, J. A. and Meseguer, J. (1982). Security policies and security models. *IEEE S&P*. Denning, D. E. (1976). A lattice model of secure information flow. *CACM* 19(5).
- Rothblum, U. G. (1975). *Linear Algebra Appl.* 12 (as credited by CCW2). Friedland, S. (1986), limit eigenvalues of nonnegative matrices (as used by CX4).
- Kenanian, J., Balkan, A., Jungers, R. M. and Tabuada, P. (2019). *Automatica* 109.
- Linderman, S. et al. (2017), recurrent SLDS, *AISTATS*; Ghahramani and Hinton (2000).
- Rounds CQ, CW and CX: designs and critiques, with the status they give their sources.
