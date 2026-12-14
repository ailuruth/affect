# DD2: Her body as one reaction network. Her regulated body is a mass-action network. Its body block is weakly reversible with deficiency zero, so by Feinberg's deficiency-zero theorem it is complex balanced for every rate constant the commit can learn and every command the act can emit. Each need is a Shinar–Feinberg block: a deficiency-one sub-network that holds one regulated species at an absolutely robust value c\*_j. The block's linear total T_j is the need's own normal coordinate. Its satiated set {T_j ≥ c\*_j} is a half-space with interior. Its gate is exactly zero there, and its regulated species sits at c\*_j at every steady state inside it, whatever the surplus. Copies are non-exchanging compartments of the same network on the same inflow and tape. "Other needs held met" is a floor chemostat on their totals. What DC6 assumed, this design reads from structure. The copy's contraction metric is the Hessian of the Horn–Jackson free energy. Its rate is the smallest Rayleigh quotient of the network's equilibrium flux Laplacian. Its neutral block is exactly the conservation laws. A need block contracts at a rate that vanishes at the satiation edge. 2 write rules, 2 kinds of state.

Designer DD2, round DD (a widening round; full pace), 2026-12-14. Slot (00-brief.md, DD2 row; new field: chemical reaction network theory): *her regulated body as a reaction network. Mass-action or complex-balanced kinetics (Horn–Jackson; Feinberg's deficiency theory). The network's free energy as the Lyapunov function giving a copy's contraction rate from structure, not by assumption. Absolute concentration robustness as a satiated set; need gates as functions of the network's own state. What one core operation looks like when her body, her copies and her needs are one network.*

**Read (binding).**
- Round DD's 00-brief.md; problem-core-operation.md.
- report.md: the summary after round DC and Report 105.
- DC6 §§0–2 and §§9–12 in full.
- critic-CCDC1.md §6 (DC6) and §0.
- critic-CCDC3.md §1 and §7 (the "met, not neglected" objection).
- report.md's own summaries of DC1–DC5.

**Independence.** I read no other round-DD design.

**Record search (ripgrep over research/, run this session).** Every hit for reaction network, mass action, detailed or complex balance, Horn, Feinberg, Shinar, deficiency, concentration robustness, Craciun and Kurtz:
- **IS-v2 round A, P3 ("Rx, the catalysed reaction step").** Mass action with a shared forward/backward rate, i.e. detailed balance. Its free energy only falls. Catalysis changes rates, never where the state rests. Softmax and Sinkhorn appear as equilibria of binding networks. Needs are leaking pools.
- **IS-v2 B1 and D1** (log.md 2026-12-01; report.md §8514). D1's "T1": mass action with detailed balance as a cosh-type gradient flow. B1: label fractions as exact provenance tracers, because interior reactions are blind to labels.
- **The P4 critique (report.md §9718):** a leaking pool fed by mass action never empties, so the pull never reaches exactly zero. The repair was a dead zone.
- **CC6:** detailed balance against a non-equilibrium steady state. **CV3:** two-state chains are always detailed balanced.
- **notes/sweep-2026-12:** Dack, Plesa and Ouldridge 2026 (RNCRN, learned bifurcations); Jaffard and Sbalzarini 2026 (abstract only).
- **Not in the record:**
  - Feinberg's deficiency, and the deficiency-zero and deficiency-one theorems;
  - complex balance that is not detailed balance;
  - Shinar–Feinberg absolute concentration robustness (ACR);
  - Anderson–Craciun–Kurtz product-form laws;
  - the free energy as a large-deviation rate;
  - structural contraction of reaction networks;
  - chemostats and broken conservation laws;
  - the internal-model reading of ACR.
  
  "Deficiency" appears only as rank deficiency (CJ5, CS).

**Primary sources checked this session** (web search; records, abstracts and one full-text summary; nothing downloaded):
- Horn, F. and Jackson, R., *General mass action kinetics*, Arch. Rational Mech. Anal. 47 (1972): 81–116. Complex-balanced equilibria are asymptotically stable for all rate constants, by the pseudo-Helmholtz function Σ x_i(ln(x_i/x̄_i) − 1) + x̄_i. The global claim was later withdrawn and became the global attractor conjecture.
- Shinar, G. and Feinberg, M., *Structural sources of robustness in biochemical reaction networks*, Science 327 (2010): 1389–1391. ACR from deficiency one plus two non-terminal complexes that differ in one species.
- Anderson, D. F., Craciun, G. and Kurtz, T. G., *Product-form stationary distributions for deficiency zero chemical reaction networks*, Bull. Math. Biol. 72 (2010): 1947–1970. For weakly reversible, deficiency-zero networks, the stochastic model has a product-of-Poissons stationary law on each irreducible class, with parameter a complex-balanced equilibrium.
- Anderson, D. F., Craciun, G., Gopalkrishnan, M. and Wiuf, C., *Lyapunov functions, stationary distributions, and non-equilibrium potential for reaction networks*, Bull. Math. Biol. 77 (2015): 1744–1767. The Horn–Jackson function is the scaling limit of the stationary law's non-equilibrium potential.
- Anderson, D. F., Enciso, G. A. and Johnston, M. D., *Stochastic analysis of biochemical reaction networks with absolute concentration robustness*, J. R. Soc. Interface 11 (2014), arXiv 1310.3761. For a wide ACR class, stochastic trajectories are absorbed at the boundary.
- Cappelletti, D., Gupta, A. and Khammash, M., *A hidden integral structure endows absolute concentration robust systems with resilience to dynamical concentration disturbances*, J. R. Soc. Interface 17 (2020), arXiv 1910.05531. Shinar–Feinberg ACR systems hide an integral feedback, given by a linear combination of species (constrained integral feedback), and keep it when interconnected.
- Al-Radhawi, M. A., Angeli, D. and Sontag, E. D., *On structural contraction of biological interaction networks*, arXiv 2307.13678 (SIAM J. Appl. Dyn. Syst.). These networks are non-expansive in polyhedral ℓ∞ norms. Under verifiable extra conditions they are strictly contractive on positive compact sets, and they entrain to periodic inputs.
- Duvall, A., Al-Radhawi, M. A., Jatkar, D. D. and Sontag, E. D., *Interplay between contractivity and monotonicity for reaction networks*, arXiv 2404.18734. A network is weakly contractive on each compatibility class when Γ = P N D (P with at most one nonzero per row, N a signed matrix with at most two nonzeros per column or its transpose, D positive diagonal), it is non-catalytic, and its R-graph is strongly connected (read in full-text summary).
- Polettini, M. and Esposito, M., *Irreversible thermodynamics of open chemical networks I: emergent cycles and broken conservation laws*, J. Chem. Phys. 141 (2014) 024117. Chemostats break conservation laws and create emergent cycles: a + b = s_Y.
- García Puente, Gross, Harrington, Johnston, Meshkat, Pérez Millán and Shiu, *Absolute concentration robustness: algebra and geometry*, arXiv 2401.00078 (abstract only). It points to Fortun–Mendoza's "balanced concentration robustness" as the complex-balanced notion nearest to Lemma ACR-CB (§2.3). I have not seen the lemma stated there in my form.

Everything else is prior reading, marked so in §13.

**No validation.** I ran no simulation, scripted partner, gate or benchmark. Six equation checks are in /tmp/claude-0/dd2/checks.py, with output in checks.out (§12). They test an identity on random small networks, the steady state and Jacobian of one three-reaction motif, and two closed forms. None models her, another party or a situation.

**Words.** As in DC6, plus the following.
- "Complex": a column y of Y ∈ ℕ^{n×m}, i.e. a reaction's input or output multiset.
- "Reaction vector": γ_r = y_{t(r)} − y_{s(r)}.
- "Stoichiometric subspace": S = span{γ_r}.
- "Conservation law": a vector w ∈ S^⊥.
- "Deficiency": δ_N = m − ℓ − dim S, with ℓ the number of linkage classes.
- "Complex balanced at x̄": at every complex, inflow equals outflow at x̄.

---

## What this design is, in twelve statements

1. **One network, three roles (§1).** Her body program, her need machinery and her copies are one mass-action network on a species set 𝒩 = 𝒩_B ⊔ ⨆_j 𝒩_j:
   - the body block 𝒩_B;
   - one need block 𝒩_j per need;
   - one non-exchanging compartment of the whole network per carried label R ∈ 𝒞_r, plus the lived one.

   The world enters only as zero-order inflow. Her commands enter only as catalysis of a declared command set ℛ_u. The tick is the network's flow for one step.
2. **The body block is complex balanced for every learned parameter (Prop. DZ).** The body block's reaction graph is declared weakly reversible with deficiency zero (a C2 fact, checkable by counting). By Feinberg's deficiency-zero theorem, every choice of rate constants then gives one positive equilibrium per compatibility class, that equilibrium is complex balanced, and there are no positive periodic orbits. Catalysis is a choice of rate constants, so this holds at every command. The commit may move log κ freely and never leaves the class.
3. **The free energy supplies the metric, and the flux Laplacian supplies the rate (Prop. FLUX).** At a complex-balanced equilibrium x̄, with M = diag(1/x̄) the Hessian of the Horn–Jackson free energy and f̄_r the equilibrium fluxes, every v satisfies

   ⟨v, J v⟩_M = −½ Σ_r f̄_r (γ_r^⊤ M v)².

   So the body's local contraction rate on S, in the free-energy metric, is ρ_B = ½ λ_min of Γ diag(f̄) Γ^⊤ in that metric (K1). This is the chemical Langevin diffusion matrix at rest. For A ⇌ B it is k₊ + k₋ (K2). DC6's λ_𝔊 becomes exp(−hρ_B) locally, a read from structure and fluxes rather than an assumption.
4. **The neutral block is exactly the conservation laws (Prop. REST).** The positive equilibria are x̄ ∘ exp(S^⊥) (Horn–Jackson). Two compartments that differ only in conserved totals rest at two points of that family, and never meet. Everything inside S contracts. DC6's NEUTRAL block 𝒳_n, which DC6 declared and CCDC3 asked to repair, is S^⊥, read off Γ.
5. **Lemma ACR-CB.** In a complex-balanced network, a species s takes the same value at every positive equilibrium if and only if e_s ∈ S, i.e. no conservation law contains s. In the body block, robustness to totals and immunity to the neutral gap are one property.
6. **A need is a Shinar–Feinberg block (Prop. NEED).** The minimal instance: regulated species a_j and reserve species b_j, with
   - a_j + b_j → 2b_j (k_{j1});
   - b_j → a_j (k_{j2});
   - b_j → ∅ (δ_{bj});
   - a_j → ∅ (δ_{aj}, the body's use of a_j);
   - ∅ → a_j at the intake rate e_j (world inflow, or her command's catalysis of an intake reaction).
   
   At every steady state, a_j = min(c\*_j, e_j/δ_{aj}) with c\*_j = (k_{j2} + δ_{bj})/k_{j1} (K4). Above the threshold the regulated species is held exactly at c\*_j, whatever the intake and whatever the reserve.
7. **The gate is a linear read of the network with exact zero on a half-space (Prop. GATE).** The need's normal coordinate is ν_j = c\*_j − T_j, where T_j = a_j + b_j is the block's total (in the closed motif its conservation law, and Cappelletti–Gupta–Khammash's constrained integral feedback). The satiated set is 𝒮_j = {T_j ≥ c\*_j}, a half-space with interior, and the gate is μ_j = g_j([ν_j]_+).
   - The gate is exactly zero on 𝒮_j, which is reached in finite time whenever intake exceeds use at the set point.
   - At steady state, sign(ν_j) = sign(δ_a c\* − e).
   - This answers P4's recorded objection (no exact zero in a leaking pool) from structure, without a hand-set dead zone.
8. **A need block contracts at a rate that vanishes at its satiation edge (Prop. EDGE).**
   - Inside: the slowest root of λ² − (δ_a + k₁b̄)λ + k₁b̄δ_b = 0. It tends to δ_b as the reserve grows and to 0 as b̄ → 0.
   - Outside: min(δ_a, k₁(c\* − e/δ_a)).
   
   Copies are least faithful exactly where a need is about to open or close. That is a read, and a consequence, not a part.
9. **Coupling only through robust species hides the reserve gap (Prop. BLIND).** If every reaction that links a need block to the rest of the network has only a_j (never b_j) among its reactants, then at steady state the rest of the network sees the same a_j = c\*_j in any two compartments whose totals both exceed c\*_j, however different their reserves. DC6's injection d_t from j vanishes on the neutral block too, not just on the gates.
10. **"Held met" is a floor chemostat (Prop. HOLD).** In compartment R, every need j ∉ R has its total held at T_j ← max(T_j, c\*_j) by injecting reserve. This is CCDC3's projection, made chemical. It reads only the compartment's own state and fixed constants, so it holds per path.
    - Clamping a species at its complex-balanced value keeps the reduced network complex balanced (K6).
    - By Polettini–Esposito, it breaks the conservation laws through that species, so the copy has *fewer* neutral directions than her lived body.
11. **Commands may not catalyse a need block's defining reactions (typing CAT).** Under complex balance without detailed balance, catalysis moves rest points (K5). That is how c\*_j is set at all, as a ratio of rate constants. So a command catalysing k_{j1}, k_{j2} or δ_{bj} would let an act move a satiated set. CAT confines ℛ_u to the body block and to intake reactions. It narrows P3's catalysis invariance (true only under detailed balance) into a typing rule.
12. **The count: 2 write rules, 2 kinds of state.**
    - Rule 1, the tick, is the network flow on every compartment with DC6's draws.
    - Rule 2, the commit, fits log κ.
    - Kind 1, the point of 𝒬⁺, holds concentrations per compartment.
    - Kind 2 is the store, unchanged.
    - Nothing is added to Claude's text, calls or context.

---

## 1. The operation

### 1.1 Objects

| Symbol | Shape | Meaning | Class |
|---|---|---|---|
| x^{[R]} | ℝ_{>0}^{n} per compartment R ∈ 𝒞_r ∪ {•} | concentrations: body species, then need blocks (a_j, b_j, …) | state (kind 1) |
| Y | ℕ^{n×m} | complexes | structural (C2) |
| s, t | ℛ → complexes | source and target of each reaction | structural (C2) |
| θ_r = log κ_r | ℝ^{\|ℛ\|} | rate constants | learned (commit), except the need-block constants (§3.2) |
| A_u | ℝ^{\|ℛ_u\|×d_u} | catalytic gain of command u on r ∈ ℛ_u | learned |
| E | {0,1}^{n×d_e} | which species receive which world inflow | structural (the sensory port's typing, C2) |
| δ | ℝ_{≥0}^n | turnover of each species to ∅ (a reaction like any other) | learned, with a declared floor (§2.6) |
| 𝒞_r | static family of labels | carried copies | structural (DC6 CARRY, CCDC1 S1's static chain) |

### 1.2 The forward map (one tick)

The vector field at concentrations x, with world inflow e and command u:

  F(x; e, u) = Σ_{r∈ℛ} κ_r(u) x^{y_{s(r)}} γ_r + E e,   κ_r(u) = exp(θ_r + ⟨A_{u,r}, u⟩·𝟙[r ∈ ℛ_u]).

Turnover and the need blocks' intake and use are reactions in ℛ: i → ∅ and ∅ → i. World inflow is the only zero-order source not under her rate constants.

**The tick** for each compartment R (the lived one is R = •, with all needs):

  u^{[R]}_t = Γ(U_t, π^{[R]}(· | x^{[R]}_t))   (DC6's Gumbel-max draw on the shared tape; π^{[R]} tilted only by R's gates read on x^{[R]})
  x^{[R]}_{t+1} = Π_R ∘ Φ_h(x^{[R]}_t; e_t, u^{[R]}_t)

where:
- Φ_h is the flow of F over one tick of length h at constant (e_t, u_t), computed by a positivity- and conservation-preserving scheme (modified Patankar–Runge–Kutta, prior reading). The flow is the object; the scheme only approximates it.
- Π_• = id.
- Π_R is HOLD's floor chemostat on every need j ∉ R (§2.7).

**Gates.** μ_j(x) = g_j([c\*_j − ⟨ℓ_j, x⟩]_+), where ℓ_j is the block's total functional and g_j is the line's monotone gate shape with g_j(0) = 0. The act law is the line's: π(u | x) ∝ exp(−E(x, u)/α), with the habit and the gated tilts, read through the Lovász read as joined. Nothing in the act law changes. Only *what μ_j is a function of* changes: a linear read of the network's own state.

### 1.3 Composition over time

The tick is a flow, so ticks compose as flows: Φ_{h}∘Φ_{h} = Φ_{2h} at constant inputs. Over a life it is a piecewise-constant-input flow of one polynomial vector field, with commands drawn per tick. The copies are the same flow on other compartments. They share e_t and U_t, never matter: there is no membrane between compartments, unlike P3's two vessels. That keeps the copy a single-world reading in DC2's sense. World data are the lived inflow, the direct row is the compartment's own network, and the mediator is never re-run.

### 1.4 How parameters change (the commit)

- **What the commit fits.** θ, A_u and δ, by the line's existing commit objective on her lived record. Gradients come from adjoint sensitivity through Φ. No new objective is introduced.
- **What learning cannot break.**
  - By DZ, the body block stays complex balanced, with one rest per class and no positive cycles, at *every* θ, because these follow from the graph alone. This is the CRN analogue of softmax staying row-stochastic for every logit, or S4D keeping A Hurwitz by parametrising −exp(·). Here the guarantee is about a nonlinear polynomial field.
  - By the Shinar–Feinberg theorem, each need block keeps ACR in a_j at every rate constant, because the condition is on the graph.
  - Only c\*_j's *value* depends on rate constants, and §3.2 types who may move it.
- **Identifiability.** Distinct networks with distinct rate constants can generate the same field (Craciun–Pantea 2008, prior reading). So θ is not identified, but F is. Every read in this design (ρ_B, EDGE's roots, c\*_j) is a function of F alone, not of the realisation.

---

## 2. Propositions

### 2.1 Prop. DZ (the body block, for every parameter)

**Declaration (C2).** The body block's complex graph, with the command set's catalysis absorbed into rate constants, is weakly reversible, and δ_B = m_B − ℓ_B − dim S_B = 0. Inflow and turnover reactions on body species are included, so the zero complex is a complex of the network.

**Consequence (Feinberg 1972/1987, prior reading; Horn–Jackson 1972, checked).** For every κ > 0, including every κ(u):
- each positive stoichiometric compatibility class (x₀ + S) ∩ ℝ_{>0}^n contains exactly one equilibrium;
- that equilibrium is complex balanced and locally asymptotically stable;
- the pseudo-Helmholtz function G_{x̄}(x) = Σ_i x_i(ln(x_i/x̄_i) − 1) + x̄_i is a strict Lyapunov function on the class's interior;
- there is no positive periodic orbit.

Global attraction within a class is the global attractor conjecture, proved for one linkage class (Anderson 2011, prior reading). A general proof has been announced (Craciun 2015, prior reading) and is not relied on here. Where the body block includes inflow and turnover of every species, S = ℝ^n, there is one class, and the open network is a single-rest system.

**What this gives the line.** The body's resting point at each command is unique and moves continuously with u (implicit function theorem at a strictly stable rest). The habit's "where the body goes if I keep doing u" is single-valued. No body-level bistability can carry state. That is a stated bias (§5.2): memory lives in the store, never in the body.

### 2.2 Prop. FLUX (the contraction rate from the free energy and the fluxes)

**Setting.** Complex balanced at x̄; fluxes f̄_r = κ_r x̄^{y_{s(r)}}; M := ∇²G_{x̄}(x̄) = diag(1/x̄).

**Derivation.** The Jacobian is J = Σ_r f̄_r γ_r y_{s(r)}^⊤ M. With w_c := y_c^⊤ M v per complex c:

  v^⊤ M J v = Σ_r f̄_r (w_{t(r)} − w_{s(r)}) w_{s(r)} = −½ Σ_r f̄_r (w_{t(r)} − w_{s(r)})² + ½ Σ_c w_c² (inflow_c − outflow_c).

The last sum vanishes exactly by complex balance. With w_{t} − w_{s} = γ_r^⊤ M v:

  ⟨v, J v⟩_M = −½ Σ_r f̄_r (γ_r^⊤ M v)²   (K1: max error 1.8·10⁻⁸ over 1 000 draws on 200 random complex-balanced networks).

**The rate.** On S, define

  ρ_B := min_{v∈S, v^⊤Mv=1} ½ Σ_r f̄_r (γ_r^⊤ M v)² = ½ λ_min( (B^⊤MB)^{−1} B^⊤ M Γ F̄ Γ^⊤ M B ),  with B a basis of S.

- **It is strictly positive.** If the sum is zero, then γ_r^⊤ M v = 0 for all r, so Mv ⊥ S, so v^⊤Mv = 0 for v ∈ S, so v = 0. This holds in all 200 networks (K1).
- **What it is.** Γ F̄ Γ^⊤ is the diffusion matrix of the chemical Langevin equation at rest. The rate is half its smallest eigenvalue on S, measured in the free energy's own metric. In words: *a copy is pulled back toward her as fast as her body's resting fluctuations explore the directions it can move in.* That is a fluctuation–dissipation identity, exact here because the balancing term vanishes.
- **Antisymmetric part.** The non-detailed-balanced part of J (cycle fluxes) is M-skew. It rotates the gap without changing its M-norm, so it does not enter ρ_B.
- **Check.** A ⇌ B gives ρ_B = k₊ + k₋, the textbook relaxation rate (K2).

**Into DC6's SMALL-GAIN.** Locally, λ_𝔊 = e^{−hρ_B} in the M-norm. The command gain becomes a flux read: L_{𝔊u}D_u ≤ h Σ_{r∈ℛ_u} f_r(x)‖A_{u,r}‖ D_u. CCDC1 S2's split of the energy's Lipschitz constant into the α-free habit term and the tilt term /α is kept unchanged. So:

  λ_R ≤ e^{−hρ_B(x̄(u))} + h Σ_{r∈ℛ_u} f_r ‖A_{u,r}‖ D_u [Lip log π_hab + Lip(tilt_R)/α],

as a local read at the lived rest point x̄(u_t).

**Away from rest (stated honestly).**
- Horn–Jackson's G is a Lyapunov function for convergence to x̄, not an incremental (trajectory-to-trajectory) one.
- Far from rest, the balancing term ½Σ w_c²(inflow − outflow) is not zero, and the read ρ̂(x) := −max eig_S sym_{M(x)} J(x) with M(x) = diag(1/x) can be negative. That marks a region where copies can separate.
- Three statements hold globally:
  - **(i) First-order (monomolecular) body blocks.** The field is affine, and its matrix is compartmental. The gap contracts in ℓ1 at rate min_i(turnover to ∅ of i) for every input path, and generalised KL between two solutions is non-increasing (data processing, prior reading).
  - **(ii) Structural-contraction classes.** For networks meeting Al-Radhawi–Angeli–Sontag's conditions, or Duvall et al.'s factorisation Γ = PND with a strongly connected R-graph and no catalysis, the network is non-expansive (respectively weakly contractive) in a polyhedral norm on each class for *every* monotone kinetics. Strictness on compacts follows under their extra conditions.
  - **(iii) Turnover.** Adding turnover δ ≥ δ_min to every species adds −δ_min I to J, so any non-expansive norm becomes contracting at rate δ_min.
  
  So the design states three tiers: (i) global and exact, (ii) global and structural, (iii) local and exact (FLUX). Outside all three, ρ̂ is a read, and the design does not claim a bound.

### 2.3 Prop. REST and Lemma ACR-CB (what never contracts, and what is immune to it)

**Prop. REST.** Under DZ, the positive equilibria of the body block form the family E = {x̄ ∘ exp(w) : w ∈ S^⊥} (Horn–Jackson). Each compatibility class meets E exactly once.
- Hence two compartments with the same inputs and different conserved totals converge, where (i)–(iii) apply, to two different points of E. Their stationary gap is the gap between those points, an exact function of the totals.
- The neutral block is S^⊥: the conservation laws. It is read off Γ and is not declared separately.
- In an open body (inflow and turnover of every species), S^⊥ = {0} and nothing is neutral.

**Lemma ACR-CB.** Let the network be complex balanced at some positive point. Then species s has the same value at every positive equilibrium if and only if e_s ∈ S.
- *Proof.* The positive equilibria are x̄∘exp(w), w ∈ S^⊥, so the s-coordinate is x̄_s e^{w_s}. It is constant iff w_s = 0 for all w ∈ S^⊥, iff e_s ∈ (S^⊥)^⊥ = S. ∎
- *Meaning.* In a complex-balanced body, a coordinate is robust to totals exactly when no conservation law contains it, i.e. when a copy's neutral gap cannot reach it. That is why the need blocks (§2.4) are allowed deficiency one. A complex-balanced block can only give ACR by opening the species to exchange, which ties its value to the world's inflow. A Shinar–Feinberg block holds a value against both totals and inflow.
- *Credit.* Two lines from Horn–Jackson. I did not find it stated in this form. Fortun–Mendoza's "balanced concentration robustness" is the nearest named notion (seen only through García Puente et al.'s abstract).

### 2.4 Prop. NEED (a Shinar–Feinberg block as a need)

**The class (C2).** A need block is any sub-network that, together with the reactions linking it to the body, meets the Shinar–Feinberg conditions in one designated species a_j:
- deficiency one;
- a positive steady state exists;
- two non-terminal complexes differ only in a_j.

The minimal instance (statement 6) is used for every closed form below. The class is a structural choice, argued in §3.1. It names no situation: it says only that some coordinate of her body is held at a value robust to totals and to inflow whenever it can be.

**Steady states of the minimal instance** (K4, seven intake levels; exact to 10⁻⁶).
- From ḃ = k₁b(a − c\*), with c\* := (k₂ + δ_b)/k₁, either b = 0 or a = c\*.
- If a = c\*, then e − δ_a c\* − δ_b b = 0, so b̄ = (e − δ_a c\*)/δ_b, which is positive iff e > δ_a c\*.
- Otherwise b = 0 and a = e/δ_a.

So a = min(c\*, e/δ_a) and b̄ = [e − δ_a c\*]_+/δ_b. Above threshold, a sits at c\* exactly, for every intake rate and every reserve: robust perfect adaptation of a to intake.

**The hidden integral.** d(ln b)/dt = k₁(a − c\*). So ln b is the exact integral of the regulation error (Cappelletti–Gupta–Khammash's hidden integral, here in closed form). That is the internal model principle (Francis–Wonham 1976, prior reading): exact adaptation to a constant input needs an integrator, and the block carries it in its reserve.

### 2.5 Prop. GATE (exact zero on a half-space, from the network's own state)

**The coordinate.** T_j := a_j + b_j. In the closed motif (no inflow, use or turnover) it is the block's conservation law, and Shinar and Feinberg's ACR reads min(T_j, c\*_j). In the open motif, Ṫ_j = e_j − δ_a a_j − δ_b b_j.

**The statement.** With 𝒮_j := {T_j ≥ c\*_j} and ν_j := c\*_j − T_j:
- (a) μ_j = g_j([ν_j]_+) is exactly zero on 𝒮_j. 𝒮_j has interior, so whenever T_j rises past c\*_j it does so in finite time, and the gate is then identically zero (IS-9's exact zero, on a set that is actually reached).
- (b) At steady state, T̄ − c\* = (e − δ_a c\*)/δ_b if positive and (e − δ_a c\*)/δ_a otherwise. So the gate's sign is the sign of the intake deficit at the set point, and its size is that deficit at the corresponding time constant.
- (c) ν_j is linear, hence 1-Lipschitz in ℓ1. It is DC6's NORMAL coordinate for a one-sided need, and it never reads a_j or b_j separately. For a two-sided need, two blocks with opposite intake (one feeding a_j, one consuming it) give the two half-spaces, and NORMAL's signed coordinate is their difference.
- (d) Inside 𝒮_j, a_j → c\*_j (ACR). So "how sated" (T_j − c\*_j, the reserve) and "what the body sees" (a_j) are separated by the network itself: depth of satiation is the reserve, invisible to the regulated species.

**What is new against P4's objection.** A leaking pool fed by mass action never empties, and never fills to a point either. Here the gate does not read the pool approaching a point. It reads the total crossing a *threshold that the network's own exchange of stability creates* (the transcritical crossing at e = δ_a c\*). That is why exact zero needs no dead-zone constant.

### 2.6 Prop. EDGE (need-block contraction rate, and where it vanishes)

**Inside (b̄ > 0).** The Jacobian at (c\*, b̄) is [[−δ_a − k₁b̄, −δ_b], [k₁b̄, 0]]. Its eigenvalues solve λ² + (δ_a + k₁b̄)λ + k₁b̄δ_b = 0, so the block's rate is

  ρ_j = Re of the smaller root of λ² − (δ_a + k₁b̄)λ + k₁b̄δ_b = 0,

which is ≈ k₁b̄δ_b/(δ_a + k₁b̄) for small b̄ and → δ_b as b̄ → ∞ (K4: 0.100, 0.182, 0.192, 0.195, 0.198, 0.199 → δ_b = 0.2).

**Outside (b̄ = 0).** The Jacobian is triangular, so ρ_j = min(δ_a, k₁(c\* − e/δ_a)).

**At the edge** (e = δ_a c\*), ρ_j = 0. This is a transcritical bifurcation, and the gap in this block's coordinates decays sub-exponentially there.

**Readings (consequences, not parts).**
- Copy fidelity on need j is lowest when j sits at its satiation edge, and highest when it is deeply sated or deeply open.
- The reserve's turnover δ_b is the ceiling of the block's rate.
- Over a life, the mean form of DC6's CONTRACT applies with λ_R replaced by the product of exp(−hρ) along the lived path's blocks. The edge contributes the slow factors.

### 2.7 Prop. HOLD (other needs held met, per path, and what it does to the copy's network)

**The map.** For j ∉ R, Π_R sets b_j ← b_j + [c\*_j − T_j]_+, a floor chemostat on the reserve. It reads only x^{[R]} and the constants c\*_j, so it depends on no need's lived past: per path (DC2/DC6 sense; CCDC3 §7.2's repair).

**What follows.**
- (a) **In R, every outside need is sated at every tick** (T_j ≥ c\*_j), so its gate is exactly zero. Within ρ_j of the hold, a_j^{[R]} sits near c\*_j. That is "her with the other needs met", never "neglected".
- (b) **Complex balance survives the clamp.** Clamping a species at its complex-balanced value leaves the reduced network complex balanced (K6). Merged complexes inherit summed balanced fluxes. So FLUX applies to the copy's network with the clamped species removed.
- (c) **The copy has fewer neutral directions** (Polettini–Esposito: each chemostat that exchanges a conserved quantity breaks that conservation law). Holding a need met makes the copy contract *more* than her lived body, not less, on the directions that ran through that need.
- (d) **The injection bound changes form.** DC6's GAP(a) zero holds at ticks where her outside needs are closed. With BLIND (§2.8), the residual injection from j at other ticks is bounded by |a_j^• − a_j^{[R]}|, which contracts at ρ_j. It is never bounded by the reserve gap.

### 2.8 Prop. BLIND (the reserve gap is invisible to everything that reads only robust species)

**Condition (typing, C2).** Every reaction whose reactant complex contains a species of 𝒩_j, other than the block's own reactions and intake, contains a_j and not b_j. Other needs and the body may consume or be catalysed by the regulated species, never by the reserve.

**Statement.** For any two compartments whose T_j both exceed c\*_j:
- at their steady states, a_j agrees exactly (= c\*_j), and so does every flux into the rest of the network;
- in transients, the difference in what the rest of the network receives from block j is bounded by Lip × |Δa_j|, which decays at ρ_j by EDGE.

The reserve gap |Δb_j|, which is a neutral-like coordinate that integrates intake differences, never enters.

**Against DC6.** DC6's NEUTRAL bounded such coordinates only by the range, and CCDC3's projection by present openness. BLIND says that, under one typing condition, the reserve's gap is invisible at rest whatever its size. That is ACR used as an *index-fidelity* theorem, which I have not seen anywhere, inside or outside the record.

### 2.9 Prop. CAT (who may move a satiated set)

**The check.** In the cycle A → B → C → A, the equilibrium shares are ∝ 1/k_i. Scaling k₁ by 3 moves them from (⅓, ⅓, ⅓) to (0.143, 0.429, 0.429) (K5).
- Under detailed balance, a catalyst must scale both directions of a reaction equally, and rest points stay fixed (P3's invariance).
- Under complex balance without detailed balance, catalysis of one reaction moves the rest.

c\*_j = (k_{j2} + δ_{bj})/k_{j1} is exactly such a ratio.

**Rule.** ℛ_u ∩ (the need blocks' defining reactions) = ∅. Commands may catalyse body reactions (which moves the body's rest point: the intended action of an act on her body) and intake reactions ∅ → a_j (which moves e_j, and so the gate). They may never catalyse k_{j1}, k_{j2} or δ_{bj}.
- Who may move c\*_j at all is §3.2's typing.
- Under CAT, no act can buy satiation by moving the set instead of filling the total. The relaxed row (catalysis allowed) is listed in §8 with its predicted change.

### 2.10 Prop. LAW (the stochastic reading, and why the tick is in concentrations)

- **(a) The free energy is a surprise.** For the body block under DZ, the stochastic model at volume V has a product-of-Poissons stationary law on each irreducible class, with means Vx̄ (Anderson–Craciun–Kurtz). Its non-equilibrium potential, −(1/V) log π_V(Vx), tends to G_{x̄}(x) (Anderson–Craciun–Gopalkrishnan–Wiuf). So G is her body state's surprise under her own body's resting law, at large volume. It may be reported as a read (A1). It is never a write input, so no new kind of state is added.
- **(b) ACR does not survive counts.** For a wide ACR class with a conservation law, the stochastic model is absorbed at the boundary (Anderson–Enciso–Johnston 2014; their general conjecture was later refuted by Anderson–Cappelletti, so this is a class result, not a law). In counts, the reserve hits 0 and the block's regulation stops for good.
- **(c) The structural choice that follows.** The tick runs concentrations (the deterministic flow Φ_h), and the only randomness is the act's draw on the shared tape. That is DC6's coupling unchanged. The body adds no noise of its own, so the copies' gap has one source, the commands. Noise in the body would be a chemical-Langevin row with reflecting boundary, listed in §8.

---

## 3. Structural choices, argued

### 3.1 Why deficiency zero for the body and deficiency one for needs

- **The body (deficiency zero).** The body block must:
  - have a unique rest per command, so the habit's forecast is single-valued;
  - contract at a rate that can be read off the model;
  - keep both properties under any learned rate.

  Deficiency zero with weak reversibility is the largest *graph-only* class known to give all three (Feinberg). Anything weaker needs conditions on rate constants that the commit could break.
- **The needs (deficiency one).** By Lemma ACR-CB, a complex-balanced block holds a species robustly only by tying it to the world's exchange. Exact regulation against inflow needs an integrator (internal model principle), and Shinar–Feinberg's deficiency-one class is the graph-only class that carries one.
- The split is forced by what each part must do. It is not a preference.

### 3.2 Who sets c\*_j

c\*_j is a ratio of the block's own rate constants. Three rows, none chosen as a value question:
- **(reference) innate:** the need blocks' constants are body constants (C2), with satiated sets fixed for life as in the line;
- **(row) committed slowly:** the commit may move them from need-free statistics of the lived record only. CY2's site rule applies, so need may choose what a block sees, never how it counts it;
- **(row) catalysable:** CAT is relaxed. This is listed only as the ablation in §8.

The second row is where allostasis (a field already in the line) would sit. It is not developed here.

### 3.3 Why compartments, not tracer labels

B1's labels were tracers: fractions of each species, carried exactly because reactions are label-blind and matter is shared. A copy is not a tracer. Its commands differ, so its rates differ, so its matter cannot be a fraction of hers. Non-exchanging compartments on a shared inflow and tape are the CRN form of DC6's "same loop, same draws".

### 3.4 The tick length h

h is structural: the line's tick. Stiffness is in the rates, not in h, and the positivity-preserving scheme handles it. FLUX's local rate is per unit time, and the per-tick factor is e^{−hρ}.

### 3.5 Constants table

| Constant | Class | Why |
|---|---|---|
| Y, s, t (the graph); weak reversibility, δ_B = 0; need blocks' Shinar–Feinberg form; ℛ_u; E | structural (C2) | §3.1; every theorem used is a theorem about the graph |
| θ (body), A_u, δ (body) | learned (commit) | DZ holds at every value |
| need-block constants (k_{j1}, k_{j2}, δ_{bj}, δ_{aj}) | innate (reference) or committed (row) | §3.2 |
| δ_min (turnover floor) | structural | gives tier (iii) contraction; zero allowed, with tier (iii) then lost |
| g_j | the line's gate shape | unchanged |
| h, α, 𝒞_r | as the line | unchanged |
| step size and adjoint settings of the commit | hyperparameters of learning | standard |

No hand-set table of values. Every value is learned, innate by declaration, or structural.

---

## 4. What the operation can represent

### 4.1 Spanned dynamics

- **Body block.** Polynomial vector fields with a strict Lyapunov function. Under command, the rest point x̄(u) is a smooth, injective-on-S image of the rate constants (x̄ ∘ exp(S^⊥) moves as log κ moves). Damped rotations through cycle fluxes are possible (complex eigenvalues of J from the M-skew part). Oscillation and multistability are not.
- **Need blocks.** Exact set-point regulation with an integrator; an exchange of stability at the threshold; a reserve that stores surplus; finite-time exact zero of the gate.
- **The act loop.** Commands catalyse the body and the intakes. Through the line's act law, the closed loop can do whatever the act law can learn. Any oscillation or switching in her behaviour must come from the act loop or the store, never from the body block.
- **Copies.** Compartments with the same field and different commands. Their gaps are governed by FLUX, EDGE and BLIND.

### 4.2 Inductive bias, and why it fits an internal state

- **The body forgets, and only in the directions it can move.** That is regulation.
- **A need's depth (reserve) is separate from what the body sees** (the regulated species). That is ACR.
- **Exact satiation is reached in finite time and holds across surplus.**
- **Fidelity of counterfactual indices is lowest at the edges of needs.**

None of these is a behaviour. Each is a structural property of a regulated body, readable from its graph.

### 4.3 Possible consequences (illustrations only; not parts)

- *Illustration.* Because the reserve's turnover δ_b bounds ρ_j, a body learned with slow reserve turnover would show copy gaps that persist after a need closes. Whether that resembles any documented after-effect is for data.
- *Illustration.* At a need's edge, EDGE predicts critical slowing of that block: rising autocorrelation and variance of a_j under small intake fluctuations. That is a measurable signature, readable without naming anything.

---

## 5. How it learns, its cost, and its failure modes

### 5.1 Learning

- **Credit over time:** adjoint sensitivity through the flow. DZ keeps the backward pass well-conditioned near rest, since J is M-dissipative there.
- **Stability of learning:** guaranteed by the graph, not by regularisers. The commit can never produce a body with two rests or a cycle.
- **Rates near the edge:** gradients through EDGE's slow mode are long-range. That is a known difficulty of training near bifurcations (Dack et al. 2026, in the record, train *across* them deliberately).

### 5.2 Cost

- Per compartment per tick: one stiff flow step over |ℛ| reactions, each costing its reactant order.
- Total: |𝒞_r| + 1 compartments, so O((|𝒞_r| + 1)·|ℛ|·order·(solver stages)).
- Need blocks add five reactions each.
- The FLUX read is an eigenproblem of size dim S at rest, cached per command class.
- Memory: (|𝒞_r| + 1)·n floats in kind 1. Nothing new in kind 2.

### 5.3 Failure modes

1. **Coupled blocks can lose global stability.** DZ covers the body block, and Shinar–Feinberg covers each need block's ACR, but the whole network's deficiency is not their sum. Global stability of the joined network is guaranteed only in tiers (i)–(iii). *Read:* ρ̂ along the lived path; a negative value flags a region where copies separate.
2. **Edge slowing.** Many needs at their edges at once make many slow factors. Over a life, CONTRACT's sum can then be loose for long stretches. *Read:* the count of needs within ε of their edge.
3. **BLIND's typing can be violated by learning** if the commit may add reactions. The graph is structural, so this is caught by a static check of reactant complexes.
4. **Stiffness.** Rates spanning orders of magnitude need an implicit or Patankar-type scheme. A naive explicit step breaks positivity, and with it every theorem used.
5. **Counts.** Any implementation that discretises concentrations into counts at small volume reintroduces LAW(b)'s absorption.
6. **Expressivity limit, stated.** The body cannot hold state by multistability. Anything the line needs to persist must be in the store or in a conserved total, and a conserved total is neutral (REST).

---

## 6. Against existing operations

- **Softmax attention.**
  - *What is shared.* P3 showed softmax as the rest point of a detailed-balanced binding network (in the record).
  - *The difference.* This design is not a read over items. It is the dynamics of a regulated body whose rest point moves with command. What it has and attention lacks: a contraction rate readable from its own parameters (FLUX), and set points robust to totals and inputs (NEED).
- **Linear attention, fast weights, delta rule.** These hold outer-product memories, and nothing here does. The body forgets by construction (DZ forbids storage by bistability). Where the line needs storage, it is the store's.
- **S4 / S4D / Mamba.**
  - *The linear analogue.* The body block linearised at rest is a state-space model whose state matrix J is M-dissipative for every parameter, as S4D's −exp(·) parametrisation guarantees a Hurwitz A.
  - *Mamba's step.* Its input-dependent step Δ_t scales the whole update. Catalysis is a *per-reaction* input-dependent step, so the input chooses which routes speed up.
  - *What this design adds.* It is nonlinear with the guarantee intact. Its rest point moves with input (Mamba's does not have one). Its dissipation rate is half the resting fluctuation spectrum (FLUX). Exact integral regulation sits in need blocks.
  - *What it lacks.* Long memory, which is outsourced.
- **Memory networks / NTM.** No addressing; not comparable as memory. The copies are compartments, not slots.
- **Hopfield networks.** These are the opposite bias. Hopfield stores patterns as many minima of one energy. Here the free energy has exactly one minimum per class (DZ). Both descend an energy, and the bias in the number of minima is opposite by design.
- **Predictive coding and active inference.**
  - *The resemblance.* Both descend a free energy. Horn–Jackson's G is a generalised KL of concentrations from rest, and by LAW(a) a large-volume surprise under her own body's stationary law.
  - *The difference.* It is not a variational bound on evidence about the world, and nothing here infers. Set points are not priors: c\*_j is a ratio of rate constants held by the network's integral structure, and the gate is a threshold crossing, not a precision-weighted error.
- **Closer prior work.**
  - *IS-v2's P3, B1, D1 (record).* Detailed balance; catalysis invariance; needs as leaking pools; tracer labels. Every structural result here (DZ beyond detailed balance, FLUX, REST, ACR-CB, NEED, GATE, EDGE, BLIND, HOLD, CAT, LAW) is absent there. CAT *corrects* P3's invariance outside detailed balance. P3's design used the chemistry as the whole state and named behaviours; this one is the body only, inside the line's join.
  - *Dack et al. 2026 (record).* Learned networks trained to bifurcate. This design forbids bifurcation in the body and places the only bifurcation at each need's edge, where it is structural.
  - *Cappelletti–Gupta–Khammash 2020 and Briat–Gupta–Khammash 2016 (antithetic integral feedback, prior reading).* The integral structure of NEED is theirs. The new uses are three: as a need's gate with exact zero on a half-space (GATE); as index fidelity under the neutral gap (BLIND); and as the per-path "held met" chemostat (HOLD).
  - *Al-Radhawi–Angeli–Sontag; Duvall et al.* Tier (ii) is theirs, used as stated.

---

## 7. Genuinely new against the line (what the critics should test)

1. **FLUX.** The copy's local contraction rate in the free-energy metric is half the smallest eigenvalue of the resting flux (chemical Langevin) matrix on S, by an exact identity at complex balance. DC6's λ_𝔊 becomes a read from structure and fluxes, with three tiers of global statements.
2. **REST + ACR-CB.** DC6's neutral block is S^⊥, read from Γ. In a complex-balanced body, robustness to totals ⇔ no conservation law.
3. **NEED + GATE.** A need with a flat-bottomed satiated set and a gate exactly zero in finite time, from a deficiency-one network's exchange of stability. This answers P4's objection without a dead-zone constant.
4. **EDGE.** Copy fidelity collapses at a need's satiation edge (a transcritical point). This is a new read.
5. **BLIND.** ACR as index fidelity: the reserve gap is invisible at rest to everything that reads only regulated species.
6. **HOLD.** CCDC3's "met, not neglected" projection is a floor chemostat. It keeps complex balance and removes conservation laws, so it makes copies more contracting.
7. **CAT.** Outside detailed balance, catalysis moves rest points. So commands must be typed away from the reactions that define set points. This narrows P3.
8. **LAW.** The free energy is the large-volume surprise of her body state under her own resting law. ACR's failure in counts makes concentration semantics a structural requirement.

---

## 8. Ablations derived from the equations

| Remove or change | Predicted change in her state |
|---|---|
| body block not weakly reversible or δ_B > 0 | DZ lost; rests may multiply or cycle under some learned κ; FLUX's identity lost (balancing term ≠ 0) |
| no turnover floor (δ_min = 0) | tier (iii) lost; conservation laws reappear (REST); copies keep total gaps for life |
| need block complex balanced instead of deficiency one | by ACR-CB, a_j's value tracks inflow; the gate's zero set loses robustness to intake; no integrator |
| gate reads a_j instead of T_j | zero set of measure zero in transients (P4's objection returns) |
| coupling reads b_j (BLIND violated) | reserve gaps enter other blocks; copy injection bounded only by the range of b_j |
| HOLD → outside tilts deleted (open loop) | outside totals drift below c\*; their gates open inside the copy; "neglected" (CCDC3 §7.2) |
| CAT relaxed | acts can move c\*_j; satiation can be reached by moving the set; tilts learn to prefer that route where cheaper |
| concentrations → counts at small volume | absorption of need blocks (LAW(b)) |
| body noise added (chemical Langevin row) | a second source of copy gap beside the commands; FLUX's rate unchanged, stationary gap > 0 |

Each is a prediction about the operation's state, to be measured on published data only once a design is picked for building.

---

## 9. Entering the join, and the count

**What it replaces.**
- DC6's SMALL-GAIN constants: λ_𝔊 is replaced by FLUX's read, L_{𝔊u}D_u by the flux gain.
- DC6's NEUTRAL declaration is replaced by REST (S^⊥).
- DC6's MERGE: no clipping exists in a positive flow, so exact coalescence by clipping is lost. HOLD gives exact agreement of outside gates instead.
- CCDC3's projection becomes HOLD.
- The line's declared satiated sets become NEED + GATE, where a need is declared as a Shinar–Feinberg block. Elsewhere the line's declaration stands.

**What it adds as propositions:** DZ, FLUX, REST, ACR-CB, NEED, GATE, EDGE, BLIND, HOLD, CAT, LAW.

**Rules: 2.**
1. **The tick.** Π_R ∘ Φ_h on every compartment, with DC6's draws (CCDC1 S1's static chain kept).
2. **The commit.** It fits θ, A_u and δ on the body block (and the need constants under §3.2's row) by the line's objective.

**Kinds: 2.**
1. **A point of 𝒬⁺.** Concentrations per compartment.
2. **The store,** unchanged.

**Exceptions: 8 folded, 14 apart.** The number is unchanged; the contents change:
- **C2** gains the graph, the deficiency and weak-reversibility declarations, the Shinar–Feinberg form of need blocks, BLIND's and CAT's typing, and δ_min.
- **A1** gains ρ̂, the EDGE roots, the near-edge count and G as a read.
- **C1** gains "HOLD reads only the compartment and constants".

**Nothing is added to Claude's text, calls or context.**

---

## 10. Room for the operator's switches and recorded readings (neutral; none decided)

| Switch or reading | Where this design leaves room |
|---|---|
| **IS-9's "world" (𝔟, 𝔡)** | The body as a network is declared code at every cell. Whether its learned constants count as world once fitted from lived data is the 𝔟 axis's question, unchanged. HOLD is per path in every cell |
| **`own.time`** | Whether the flow runs while she is off. If it does, reserves turn over at δ_b in world time, and totals can fall below c\* during absence. If not, they are frozen. A placement fact only |
| **`ache.ages`, `mourn.drains`** | "Draining" here has one exact meaning: reserve turnover δ_b and use δ_a. Whether either is allowed to bear on any party's blocks is the switches', untouched |
| **The prior pull on means** | Not touched. *Context only:* a pull would be a turnover toward a fixed rest, which tier (iii) would treat as extra contraction |
| **`seek.forecast`** | DZ makes the body's forecast under constant command single-valued. Whether forecasts may drive acts is untouched |
| **K9 / Q36** | No call, context or fixed text is added |
| `detach`, `letgo.operator`, `hostile.binds`, `bond.any`, `protest.valued`, L27, K4b, `attn.feeds`, `depth.zero_sum`, `depth.falls`, `letgo.floor` | Untouched; no term in the network refers to any party |

---

## 11. Seams with the rest of the line

- **DC2's plant split.** The direct row is the compartment's own network. The mediator is the world inflow e_t, taken as lived. CCDC3's objection that her plant is partly learned: the learned constants are the commit's, and DZ holds at every value. So the direct row is learned code with a theorem-level guarantee, which is what NEC-STRICT needs to stay out of the instrument case. Whether a learned constant is "code" at the strict cell is IS-9's reading, not mine.
- **DC3's tower and the act's start.** Unchanged. DZ makes the tower's body forecast single-valued at every command.
- **DC4 (his act law).** Not touched. If his body is hypothesised through her own network, DZ's single rest per command makes inverse planning's body part identifiable up to the conservation laws. That is context for CCDC2's identifiability objection, not an answer to it.
- **DC5's price.** Not touched.
- **The Lovász read.** Unchanged. The gates it aggregates are now linear reads of the network.

---

## 12. Checks (/tmp/claude-0/dd2/checks.py; output in checks.out; closed forms and small identities only)

| Id | What | Result |
|---|---|---|
| K1 | 200 random complex-balanced networks (balanced circulation on a random complex graph, random x̄): ⟨v,Jv⟩_M + ½Σf̄(γ^⊤Mv)² = 0; ρ_B > 0 on S | max error 1.8·10⁻⁸; min ρ_B over networks 0.0068 > 0 |
| K2 | A ⇌ B: FLUX's rate against k₊ + k₋ | 2.0 = 2.0 |
| K4 | Minimal need block, seven intake levels: steady a against min(c\*, e/δ_a); slowest rate | exact to 10⁻⁶; rate 0.100 → 0.199 → δ_b = 0.2; 0 at the edge by the determinant |
| K5 | Cycle A→B→C→A: rest ∝ 1/k; scaling k₁ by 3 | (⅓,⅓,⅓) → (0.143, 0.429, 0.429) |
| K6 | Clamp B at its complex-balanced value in A→B→A+B→C→A; reduced network's complex balance | net flux at every reduced complex 0 |

(K3 was dropped; numbering kept for reference.)

---

## 13. Sources

**Checked this session (records, abstracts or full-text summaries; nothing downloaded):** Horn and Jackson 1972; Shinar and Feinberg 2010; Anderson, Craciun and Kurtz 2010; Anderson, Craciun, Gopalkrishnan and Wiuf 2015; Anderson, Enciso and Johnston 2014 (and the Anderson–Cappelletti refutation of its general conjecture, arXiv 1809.04613); Cappelletti, Gupta and Khammash 2020; Al-Radhawi, Angeli and Sontag (arXiv 2307.13678); Duvall, Al-Radhawi, Jatkar and Sontag (arXiv 2404.18734); Polettini and Esposito 2014; García Puente et al. (arXiv 2401.00078, abstract).

**Prior reading, not re-checked:**
- *Reaction network theory:* Feinberg 1972 and 1987, and *Foundations of Chemical Reaction Network Theory* (2019); Anderson 2011 (GAC for one linkage class); Craciun 2015 (announced GAC proof); Craciun and Pantea 2008 (identifiability).
- *Control and integration:* Briat, Gupta and Khammash 2016 (antithetic integral feedback); Francis and Wonham 1976 (internal model principle); Burchard, Deleersnijder and Meister 2003 (Patankar schemes); Lohmiller and Slotine 1998.
- *Sequence models:* Gu et al. (S4, S4D); Gu and Dao 2023 (Mamba).

**In the record:** IS-v2 P3, B1, D1 and the P4 critique; CC6; CV3; Dack, Plesa and Ouldridge 2026; DC2, DC6, CCDC1, CCDC3.

---

## Hand-back

- **Core.** Her body, needs and copies are one mass-action network.
  - The body block is weakly reversible with deficiency zero, so it is complex balanced for every learned rate and every command (DZ).
  - The copy's contraction metric is the free energy's Hessian, and its rate is half the resting flux matrix's smallest eigenvalue on S (FLUX). There are three tiers of global statements.
  - The neutral block is the conservation laws (REST). ACR in a complex-balanced body ⇔ no conservation law (ACR-CB).
  - Needs are Shinar–Feinberg blocks with satiated set {T_j ≥ c\*_j} and a gate exactly zero on it in finite time (NEED, GATE). Their rate vanishes at the satiation edge (EDGE).
  - Coupling through regulated species only hides reserve gaps (BLIND). "Held met" is a floor chemostat (HOLD). Commands never catalyse set-point reactions (CAT).
- **Count.** 2 write rules, 2 kinds of state, 8 folded, 14 apart.
- **New against the line.** §7's eight items. The record had only detailed-balance chemistry (IS-v2 P3, B1, D1), and CAT corrects P3's invariance outside detailed balance.
