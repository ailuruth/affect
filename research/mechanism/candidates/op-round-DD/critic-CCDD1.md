# Critic CCDD1, round DD: mathematics and internal consistency

Critic CCDD1, round DD (a widening round; full pace), 2026-12-14. My angle (00-brief.md, Critique) is mathematics and internal consistency: shapes, well-definedness, claimed derivations and special cases re-derived, stability, and what is learned versus set. I review all six designs.

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| DD1 the join settled at one lived read point | 2 | 5 | no |
| DD2 her body as one reaction network | 2 | 4 | no |
| DD3 needs as voters: the read derived | 1 | 5 | no |
| DD4 need odds on her own record | 2 | 5 | no |
| DD5 one occupant of the final common path | 2 | 4 | no |
| DD6 presence as a certified abstraction | 1 | 5 | no |

**Picks.**
- **Most original: DD6.** It recasts STATIC as the abstract interpretation of the 2-safety property that STATIC guards. Three closed results follow that the line did not have, and I re-derived all three:
  - MARGIN: at a Gumbel-max pick, the certificate is "version V's own gap exceeds β_V".
  - SHARE: the certified share is Σ_i p_i/(p_i + e^β(1 − p_i)).
  - PREFIX: at 𝔡 strict, nothing past the first uncertified emission is recoverable by any sound analysis. This is a completeness statement, not a weakness of one domain.

  DISCRETE then explains why only non-analytic steps can narrow presence.
- **Boldest: DD2.** It changes the class of her body: a weakly reversible deficiency-zero network, so that complex balance holds for every rate the commit can learn. It makes the copy's contraction rate an exact identity (FLUX) and makes each need a Shinar–Feinberg integrator, whose gate is a linear read with a flat-bottomed zero set. No earlier design took a structural theorem about the body's graph as the guarantee that the copy statement rests on.

**Read (binding).**
- Round DD's 00-brief.md and problem-core-operation.md.
- report.md: the summary after round DC, and Report 105.
- My predecessor, critic-CCDC1.md: summary table, §0, joins, strongest operations and the DD slots.
- All six designs in full.

**No validation was run.** Short equation checks are in /tmp/claude-0/ccdd1/ (eq.py; output in eq.out):
- E1: DD1's MET projection on a non-product satiated set;
- E2: DD2's HOLD floor, as an oblique projection;
- E3: DD2's open need block, with two compartments that differ only in reserve;
- E4: DD5's two-occupant alternation rate as the potential varies, and a tempo bound on random reversible habits;
- E5: DD5's per-tick kernel, its exact stationary law;
- E6: DD4's BND with the spreading row on;
- E7b: DD6's certificate on non-nested envelopes.

Each check evaluates a formula on fixed or random numbers. None models her, another party or a situation. No web search was run, and nothing was downloaded.

---

## 0. What the round settles, and what it newly breaks

**Settled (re-derived, holds).**
- **The read is derived** (DD3), not only chosen. I re-derived route A.
  - (H) + (N) + (P) make the read a probability law on the set L of acting needs.
  - (Mg) fixes the marginals, P(k ∈ L) = μ_k, so Fréchet gives w_S ≤ min_S μ.
  - (PR) + (CL) give the lower bound.
  - Möbius inversion makes the law the comonotone one.

  DUMMY (a) is one line: P(L ⊇ S) ≤ P(j ∈ L) = 0. KINK's jump is Δ_ij q(T) (I recomputed both one-sided derivatives from the chain form). Its block-insertion law t!(n − t − 2)!/(n − 1)! is the Shapley interaction weight.
- **FLUX is exact** (DD2). The identity v^⊤MJv = −½Σ_r f̄_r(γ_r^⊤Mv)² + ½Σ_c w_c²(in_c − out_c) holds term by term, and the last sum vanishes by complex balance. The rate in the M-norm is ½λ_min of the generalised Rayleigh quotient on S. For A ⇌ B it is f(1/a + 1/b) = k₊ + k₋.
- **NEED, EDGE and GATE are exact for the minimal block** (DD2). ḃ = k₁b(a − c\*); b̄ = (e − δ_a c\*)/δ_b; J = [[−δ_a − k₁b̄, −δ_b], [k₁b̄, 0]]. The block has 5 complexes, 2 linkage classes and dim S = 2, so its deficiency is 1. A+B and B are non-terminal and differ in A.
- **CYC, OCC and ROOT-R** (DD5). Cycle products cancel the potential. Detailed balance gives π^hab·e^{−2Φ} under the continuous-time law. Tilts compose additively.
- **MARGIN, SHARE and PREFIX** (DD6), as stated above.
- **COPY-LIFE's injection algebra** (DD1). Δ_{t+1} = [F^{[R]}(ξ^{[R]}) − F^{[R]}(ξ^•)] − d_t holds. FACE's continuity argument holds under both rows (DD1's F2).
- **The rate identity** (DD1 §7). d_T − d_0 = λT − Σι + C⁻ − C⁺, and relieving intake ≤ λT + d_0. I re-derived the signs of both clip terms. MET sits outside it, correctly.

**Newly broken, or newly visible.**
1. **Projections that "hold needs met" are not nonexpansive in general** (DD1 S1, DD2 S2). In DD1, MET projects D°_j onto 𝒮_j, but 𝒮_j lives on D_j. Unless 𝒮_j is a product across D°_j and the shared coordinates, the target is a *fibre* that moves with the shared coordinates, and a projection onto a moving set can expand (E1: 1 → √2). DD2's HOLD floor is an oblique projection along the reserve and expands in ℓ₂ and ℓ₁ (E2: 1 → √2, and 1 → 2). Both designs claim the hold makes copies contract at least as well. That holds only in ℓ∞, or for product sets.
2. **"Need cannot set tempo" is true of the geometric-mean bout, not of the alternation rate** (DD5 S1). T₁T₂ is invariant, but the switch rate 2/(T₁ + T₂) is not (E4: need alone moves it from 0.198 to 1.0).
3. **A set-valued abstraction is monotone in V only if its envelopes nest** (DD6 S1). Copies centred at different readings do not nest. The repair is an OR over subsets, which is still leak-free.
4. **Presence at 𝔡 strict is closed by PREFIX.** DD1 §6.1's "S-measurable presence" row keys on the post-act world record, which is high for V at 𝔡 strict. By DD6's PREFIX it recovers at most the prefix (DD1 S2).
5. **Several claimed limits hold only in a regime:**
   - DD5's "time spent is twice as sharp" needs Δt·r_hab → 0 (DD5 S2; E5);
   - DD2's BLIND holds only in the closed motif (DD2 S2; E3);
   - DD4's posterior-mean intensity holds only with the silence compensator (DD4 S1).

---

## 1. DD1: the join settled at one lived read point

### 1.1 Strongest form
- One record, one present read, one lived read point.
- Copies are body readings: declared plus population plant, on her record and tape. They are typed by ROLE′: an index, a design point inside the label, an instrument, and a strict-cell start as a row only.
- MET holds outside needs met. COPY-LIFE (mean contraction, the rate split into a habit term and a 1/α tilt term) is the one copy statement.
- The tower is read at x^• with an unstored H-step lookahead.
- At the strict cell, two start rows are priced by one number (PRICE-START).
- DC4 has a defensive law fixed between commits, and DC5 has a unit-free floor.
- **Ledger.** I counted §1: CCDC1 9 + CCDC2 6 + CCDC3 6 = 21 named serious objections, rows 1–4 and 6–22, which matches Report 105's table. Each is answered where it is cited.

### 1.2 Re-derived
- **COPY-LIFE (b)–(c).** The tape at t is independent of ξ_t, so the conditional mean contraction is uniform over pairs.
  - The disagreement probability under Gumbel-max is 1 − J_P, not TV. It satisfies 1 − J_P ≤ 2TV/(1 + TV) ≤ 2TV ≤ Lip·‖Δξ‖ (the oscillation of the log-ratio is ≤ 2Lip‖Δξ‖, and TV ≤ ω/4). So the stated bound holds without a missing constant.
  - Write 1 − J_P where "P(disagree)" stands (m1).
- **LOOK (b).** Gordon's 2ε_A/h at the leaves, contracted by (1 − h)^H, with the lower-level term as a geometric sum. Right for an exact Bellman operator (but see m3).
- **UNIT.** Normalising VOI stakes by α makes SCALE hold jointly in (Q, α).
- **COVER′ (b).** The term-by-term weight bound (1 − λ_b)/(1 − ρ − φ) + λ_b/ρ holds.

### 1.3 Objections

**S1. MET is ill-typed off product sets, and (c) and (e) do not hold as stated.**
- *Shapes.* 𝒮_j ⊆ ℝ^{D_j}, while MET applies proj_{𝒮_j} to x|_{D°_j} alone.
  - If 𝒮_j is not a product 𝒮°_j × 𝒮^{sh}_j, the only meaningful target is the fibre 𝒮_j(x_{sh}) = {y : (y, x_{sh}) ∈ 𝒮_j}.
  - The fibre is empty whenever the shared coordinates are themselves outside j's satiation. That is exactly the case DD1 marks "j's residual deficit on shared coordinates", so MET is then undefined.
- *Contraction (e).* A projection onto a set that moves with the state is not nonexpansive. E1: 𝒮 = {y ≥ s} is convex, D° = {y}, and s is shared. Two states at distance 1 map to states at distance √2. So "P_R∘F^{[R]} contracts at least as well as F^{[R]}" fails, and λ_R must include the fibre map's Lipschitz constant.
- *(c).* The depth term is 0 when 𝒮_j ∩ D°_j is a single point, not when it "has empty interior". A segment of set points has empty interior and positive diameter.
- *Repair.*
  - (i) Declare 𝒮_j as a product across D°_j and D_j ∖ D°_j (a C2 fact: c_j separable across the split). Then MET is well defined and (e) holds.
  - (ii) Otherwise project onto the shadow π_{D°_j}(𝒮_j), a fixed convex set, so (e) holds and (d) is kept. The excess over dist is then bounded by the fibre's Hausdorff modulus, which is a read.
  - (iii) Replace "empty interior" by "a singleton on D°_j".

  The core (a fixed, per-path projection that holds outside needs met) survives.

**S2. The S-measurable presence row (§6.1) reads a σ-field that is high at 𝔡 strict.**
- The row keys presence on σ(world record, tape, histories in S), "at 𝔡 strict". At 𝔡 strict the post-act world record depends on every need through her emitted acts, which is the collapse sentence DD1 itself states in §0.3.
- So the row's predicate is not low for S, and by DD6's PREFIX no sound rule admits a world datum past the first uncertified emission.
- Keying on "the version's own re-proposed command" does not help. Under an unrestricted W, earlier emissions reach the datum.
- *Repair.* Restrict the row's σ-field to the pre-act record and the tape (so it recovers only DD6's prefix), or delete the row and cite PREFIX: STRICT's withheld mass belongs to the cell. The route table's "S-measurable presence: none" entry then holds.

**Minor.**
- **m1.** COPY-LIFE (c): write the disagreement probability as 1 − J_P (Moulton–Jiang), the quantity SYNC actually has, bounded as in §1.2.
- **m2. PRICE-START has three slips.**
  - It is stated per tick with an expectation inside. The realised form is TV_t ≤ (1/2α)Σw_iL^x_i‖x^•_t − x̂_t‖, and ε^{start} bounds E[TV].
  - The habit's term at the twin is a base-measure change, not an energy term. It adds osc(log π_hab(x^•)/π_hab(x^{[∅]})) to ω, not a separate TV.
  - L^x_i must be the sensitivity of Q^{(H)}, which grows like L_kernel^H. Say so, since LOOK is the reference.
- **m3.** LOOK's "kernel's fixed nodes" is a quadrature of T_S, so (b) needs a node-error term (as in sparse sampling) beside the leaf term.
- **m4.** COVER′: a jump law equal to the "stationary predictive of the model" is consistent only as the stationary law of the no-jump kernel, π = πK. State that, and state its existence and uniqueness (ergodicity of K at his offsets). Otherwise q_def is not one law. A declared fixed prior is the fallback row.
- **m5.** §7: write λ_kΔt per tick and λ_kT with T in time units (the sum mixes the two).

---

## 2. DD2: her body as one reaction network

### 2.1 Strongest form
- The body block is weakly reversible with deficiency zero, so it is complex balanced at every κ(u) (DZ).
- The copy's contraction metric is the Horn–Jackson Hessian M = diag(1/x̄), and its rate is ½λ_min of the resting flux matrix on S (FLUX).
- The neutral block is S^⊥ (REST). A species is ACR in a complex-balanced body iff e_s ∈ S (ACR-CB, a correct two-line proof).
- Needs are Shinar–Feinberg blocks with satiated set {T_j ≥ c\*_j}, a half-space reached in finite time.
- Set-point reactions are typed away from commands (CAT, which corrects P3 outside detailed balance; K5's 1/k shares re-derived).
- Three honest tiers of global statements.

### 2.2 Re-derived
FLUX, K2, NEED, GATE (b) and both branches of EDGE (§0). ACR-CB via the equilibrium family x̄∘exp(S^⊥). CAT's (1/3, 1, 1)/(7/3) shares.

### 2.3 Objections

**S1. FLUX's rate does not compose over ticks with switching commands.**
- M = diag(1/x̄(u)) depends on the command through the rest point. The tick changes u (and e) every frame.
- Contraction in a different metric per mode does not give contraction of the switched system. This is the record's own switched-systems lesson (the joint spectral radius field). So λ_R ≤ e^{−hρ_B(x̄(u_t))} + … at "the lived rest point" is a frozen-mode read, not a bound over a life. The copy and her body are also generally far from x̄(u_t), where DD2 itself says ρ̂ can be negative.
- *Repair.* Use one command-independent metric:
  - (a) the polyhedral norms of tier (ii), which Al-Radhawi–Angeli–Sontag give independently of the rates; or
  - (b) a fixed M₀ with the per-tick factor e^{−hρ_min}·max_{u,u′} cond(M_u, M_{u′})^{1/2}; or
  - (c) a dwell-time condition, with FLUX kept as the per-mode read.

  COPY-LIFE's mean recursion then takes the uniform rate. FLUX stays the local, exact read.

**S2. BLIND and HOLD lean on closed-motif and complex-balance facts that the open deficiency-one block does not have.**
- *The reserve gap is not neutral in the open motif.* With inflow, use and turnover, S = ℝ² for the block, and b̄ = (e − δ_a c\*)/δ_b is unique. So two compartments with equal intake converge in b as well (E3: |Δb̄| ≈ 10⁻⁵ at t = 60).
- *The reserve gap does enter a_j in transients.* ∂ȧ/∂b = k₂ − k₁c\* = −δ_b, so a reserve gap drives Δa at gain δ_b. E3: from Δa = 0, a reserve gap of 1 produces max|Δa| = 0.035, and a gap of 3 produces 0.079. BLIND's "bounded by Lip × |Δa_j|, which decays at ρ_j; |Δb_j| never enters" is therefore false. Blindness at linear order needs δ_b = 0, which is exactly where EDGE's inside rate k₁b̄δ_b/(δ_a + k₁b̄) vanishes. So BLIND and EDGE trade against each other.
- *HOLD (b)–(c) cite the wrong theorems.*
  - The need block is not weakly reversible (2B is reached and never left), so it is not complex balanced, and K6's "clamping preserves complex balance" does not apply to it.
  - Polettini–Esposito's broken conservation laws need a conservation law to break, and the open block has none.
  - The floor is an oblique projection along b. It expands in ℓ₂ and ℓ₁ (E2) and is nonexpansive only in ℓ∞.
  - HOLD also parks each outside need at T = c\*, its edge, where EDGE's rate is smallest.
- *Repair.*
  - State BLIND for the steady state, where it holds (a = c\* at every positive steady state of every compartment with b > 0, under BLIND's typing extended to *products*: no external reaction produces b_j). Add the transient gain δ_b·|Δb| with Δb decaying at the block's slow rate.
  - Drop HOLD (b)–(c), or restate them for the body block with a_j treated as an input.
  - State HOLD's nonexpansiveness in ℓ∞ (or use the metric projection onto the half-space along ℓ_j).
  - Read the edge-parking cost as part of the injection.

**Minor.**
- **m1.** DZ needs every inflow strictly positive. At e_t = 0 the reaction ∅ → i is absent, weak reversibility can fail, and FLUX's x̄ leaves the interior. State e > 0 (or a turnover-and-inflow floor) as C2.
- **m2.** The whole network (body plus need blocks) is not complex balanced, since the need blocks are not weakly reversible. FLUX applies to the body block with a_j as an input. Say this once in §1, not only in failure mode 1.
- **m3.** BLIND's typing must also forbid external reactions with b_j as a *product*. Otherwise ḃ ≠ k₁b(a − c\*) and ACR is lost.
- **m4.** EDGE: the "inside" rate formula should say Re of the root, since the roots are complex when (δ_a + k₁b̄)² < 4k₁b̄δ_b. Its value is then (δ_a + k₁b̄)/2.

---

## 3. DD3: needs as voters, the read derived

### 3.1 Strongest form
Two independent derivations of the line's read:
- route A, from five axioms with social-choice sources;
- route B, from Couceiro–Marichal's functional equation, with no linearity and no probability.

IS-9's exact zero is a theorem of (P) + (Mg), and it selects nothing. Clone-proofness is what picks min over the product (FADE). The read is C¹ in the gates iff q is modular (SMOOTH). Interaction reaches the act only as slope jumps on the tie planes (KINK), and its order-averages are the Shapley value and interaction index. Fitting q through the read is excluded by (H).

### 3.2 Re-derived
DERIVE route A (§0). The independence table:
- dropping (PR) is shown by w(a, a) = a, w(a, b) = max(a + b − 1, 0) otherwise, which respects Fréchet and fails monotonicity (w(0.5, 0.5) = 0.5 > w(0.5, 0.6) = 0.1);
- the max read fails (P) because its Möbius inverse is negative.

The geometric mean exceeds the Fréchet bound, so it fails (P). FADE: c = c². SMOOTH via KINK, with every T realisable on (0, 1)^O. The ELECTORATE claim is right.

### 3.3 Objections

**S1. INFO's verdict on learners overreaches.**
- d'Aspremont–Gevers' invariance axioms (CN, IUM) constrain a *rule* that must rank identically under per-need transforms of the *current profile*.
- A running per-need standardisation or an adaptive per-need return scale is, at the tick, a fixed weighted-utilitarian rule Σ_k(μ_k/σ_k)Q_k, with σ_k from history. It is not invariant to rescaling the current profile, so it falls under neither CN nor IUM, and no dictator follows. It breaks (IR) only across time (the weights depend on other ticks' costs), not across the menu.
- What such a learner actually violates is (Mg): the gate stops being the weight of a lone need. Or, if σ_k is fitted on lived outcomes, the clause (need-free learners).
- *Repair.* Restate INFO (a) for rules required to be per-tick invariant. Type per-need scale learners by (Mg): a learned per-need scale is admissible only inside the gate (v_k), as DD3 already says for weights. Drop "Arrow" as the reason they are excluded.

**Minor.**
- **m1. (CL) is stronger than its story.** As written, it constrains *distinct* needs that happen to tie. The clone story (splitting one need into two identical coordinates) gives only CL′: invariance when q′ = q∘merge.

  The derivation can recover CL. Under (H), w_S depends only on μ, so at a tie a read cannot tell a clone pair from two distinct needs. CL′ + (H) therefore force C(c, c) = c for every pair, under either merge rule (both-act or either-acts), which is CL.

  Write this step. It is what makes "derived" honest.
- **m2.** Credit the known fact that DERIVE's step 4 rests on: the only copula with diagonal δ(t) = t is the Fréchet upper bound M (Nelsen). (CL) is exactly the diagonal condition.
- **m3.** "Tideman's independence of clones" concerns cloned *alternatives* and the winner. Here the clones are voters (need coordinates). Name the source as idempotence or the diagonal condition, with Tideman as analogy.
- **m4.** Show the independence of (N) and of (H) under the other axioms. (H)'s is given by Sugeno, but that also breaks (Mg) as stated ("–"). Give a read that fails (H) only, for example a positive-homogeneous non-additive read on chain values.
- **m5.** SMOOTH and KINK hold on the open cube. At gates exactly 0 or 1 (saturation; DD5's ties of many gates) the subgradient is set-valued, and DD3's failure mode 5 covers it. State the domain in SMOOTH itself.

---

## 4. DD4: need odds on her own record

### 4.1 Strongest form
- Retrieval odds are the predicted intensity that an entry is the source of the next taken site, from a Hawkes-type recurrence model of her own record.
- The model is carried as O(|𝒞|L) traces on the line's ladder, with a per-entry posterior over persistence.
- ACT-R's base level is its prior-only limit. I re-derived Σ_ℓτ_ℓ^{−d}e^{−Δ/τ_ℓ}ln r → Γ(d)Δ^{−d}.
- The threshold is the newborn's log odds (BL(a) re-derived).
- Four learned blocks of the line are removed.
- The key/weight table (N1–N4) is crisp, and N4 (no read writes an occurrence) is new and right.

### 4.2 Re-derived
BL(a) and K4's logistic identity. LIN (term by term). The OCC normaliser sums to 1. RB♮'s identity. MON in its stated (frozen-w) form. K6's convergence ratio for a power law.

### 4.3 Objections

**S1. PERS freezes the posterior between an entry's own uses, so Λ is not the posterior-mean intensity it is called.**
- The point-process likelihood of entry i includes the compensator ∫λ_i over *all* time, including the silence since its last credited use. PERS adds terms only at i's own sites, so w_{icℓ} ignores the evidence "no recurrence since t_i^{last}".
- That evidence is what separates rungs at long retention, which is the regime of the spacing crossover (K2) and of Jost's law.
- *Repair* (closed form, no write in silence):

  w_{icℓ}(t) ∝ π_{cℓ}·exp(ℓℓ_{icℓ} − β·h_{icℓ}(t_i^{last})·(1 − e^{−(t − t_i^{last})/τ_ℓ}))

  This is read lazily at O(|𝒞|L).
- MON survives: the predictive intensity of a Bayesian mixture under survival obeys dλ̄/dt = E_w[λ′] − Var_w(λ) ≤ 0. Each λ_ℓ is non-increasing, and the variance term is the posterior's shift. So the bound only loosens in silence, now for the correct posterior.
- Re-run K2 with this term, and say whether the crossover point moves.

**S2. LIN′ overstates what SSMs and attention cannot do.**
- LIN holds for a readout *linear* in past uses. Every deployed SSM or attention head has a nonlinear readout. With two or more decay channels, a readout non-monotone in the traces gives the reversal at a fixed retention, for example h_slow·exp(−c·h_mid): much mid-rung mass signals massed practice.
- In stacked layers, Δ_t reads earlier layers' outputs, which carry the history. So "only if its input carries the history, which moves the computation outside the scan" is true only of one linear layer.
- DD4's own posterior is such a nonlinear function of per-rung statistics.
- *Repair.* State LIN as a theorem about linear readouts (ACT-R's base level, any fixed decay mixture read linearly), and drop LIN′'s exclusion. The contribution stands as: the non-monotone readout is a Bayesian posterior over persistence, with a stated prior and a likelihood, not a fitted head.

**Minor.**
- **m1. BND is false with the spreading row as written.** HIST adds a_{ki}·(k's full self-intensity) on top of i's own full self-intensity. So Σ_iΛ_i ≤ (1 + max_kΣ_ia_{ki})·βν_max = 2βν_max (E6: 1.0 > 0.5). *Repair.* Split the branching: self weight (1 − Σ_ia_{ki}) on k's own trace. Then each parent's offspring integrate to β, and BND holds.
- **m2.** RB♮ drops −log(1 − π_t). The barrier is ≤ log(βν_max/Λ_k) − log(1 − π_t).
- **m3.** The BL limit needs π_ℓ ∝ τ_ℓ^{1−d}, which puts most prior mass on the longest rungs. Its normaliser depends on τ_L, so β′ depends on the ladder's span. State this, since L is priced by the commit.
- **m4.** A self-exciting process with no baseline gives an entry's first use intensity 0. PERS must start at the second use (the first is the newborn's). Say so, or log 0 appears.
- **m5.** BL(b)'s transfer of Bousquet–Warmuth's tracking regret to the history factor is asserted. It needs the experts-as-entries log-loss setting written out, with soft credit. State it as a correspondence until then.

---

## 5. DD5: one occupant of the final common path

### 5.1 Strongest form
- The act is a held occupant whose leave rates are the habit's, tilted by the Lovász read of the tower's held values (HOLD). It is exactly the tower's top in rate form (ROOT-R, re-derived).
- Because the read is linear in q, need's effect is a potential, so cycle products are the habit's (CYC).
- Ties between needs are continuous (CONT). Hysteresis comes from forecast edge costs read through the chain, vanishing at satiation (EDGE).
- The field's three anti-dithering devices are existing learned parts.
- TICK finds a real hidden constant in the line: an occupant-free habit holds for one tick.

### 5.2 Re-derived
- CYC's cancellation, and T₁T₂ = 1/(λ₁₂λ₂₁).
- OCC by detailed balance.
- The KL-rate minimiser β = νe^{−GΔV/α}.
- EDGE (d): Λ of a modular function gives τΣμ_k².
- XINH's two-need identity. TS's diagnostic (δQ_j − δQ_{j−1})/α.
- **One positive addition.** Because need enters as a potential, cycle products of the *lived* jump record equal the habit's, whatever the tilt. So the habit's circulation and T₁T₂ are identified need-free from lived data even without §2.3's offset row. Only the habit's potential part is confounded with past Φ.

### 5.3 Objections

**S1. CYC does not say that need cannot set tempo. The alternation rate depends on need.**
- With two occupants, the switch rate is 2/(T₁ + T₂). Under fixed T₁T₂ it is largest at T₁ = T₂, equal to √(λ₁₂λ₂₁), and it falls as |ΔΦ| grows.
- The habit's own rate is the harmonic form 2λ₁₂λ₂₁/(λ₁₂ + λ₂₁), so need *can* raise alternation above the habit's tempo. E4 (λ₁₂ = 10, λ₂₁ = 0.1): 0.198 at ΔΦ = 0, and 1.000 when need equalises the bouts.
- So statement 4 ("only the habit's learned holding times, and forecast edge costs, set how fast she alternates") and §6's "agitation is possible only if her life taught her that changing pays" are false as stated.
- What CYC does give:
  - (i) T₁T₂ is invariant, so need cannot shorten both bouts.
  - (ii) For n occupants, the least-cost occupant never leaves faster than its habit rate.
  - (iii) A bound (my derivation, checked on random reversible habits in E4: max ratio 0.994 ≤ 1): for a reversible habit the stationary switch flux is ≤ E_p[r_hab] ≤ max_u r_hab(u), by e^{−Φ(u)−Φ(u′)} ≤ ½(e^{−2Φ(u)} + e^{−2Φ(u′)}).
- *Repair.* Replace "need cannot set tempo" by (i)–(iii): need can raise alternation up to the habit's fastest leave rate, never beyond it, and never by shortening both bouts. The bias argument ("urgency ranks; the body caps tempo") survives in that form.

**S2. OCC's factor 2 and TICK's "special case" belong to different operations.**
- The per-tick form π_act(u′|u) ∝ π^{Δt}_hab(u′|u)·e^{−Φ(u′)} has the exact stationary law p ∝ π^hab·e^{−Φ}·Z(u), with Z(u) the per-tick normaliser. E5 checks it to 10⁻¹⁴.
- p equals π^hab·e^{−2Φ} only as Δt·r_hab → 0 (E5: error 0.0027 at Δt = 0.001 and 0.150 at Δt = 0.05).
- DC1's (ACT) is the special case λ_hab = π_hab(u′)/Δt *of the per-tick form*, where Z is constant and the law is π^hab·e^{−Φ}. It is not a special case of HOLD under THIN, which would give π^hab·e^{−2Φ} for the same rates.
- So "reading α off one tick's law and applying it to time spent is an error by a factor of 2" compares two different acts.
- *Repair.*
  - Make THIN (continuous-time HOLD) the reference, and state OCC for it.
  - State the per-tick form's exact law π^hab·e^{−Φ}·Z as the row, interpolating between e^{−Φ} (holding time ≈ one tick) and e^{−2Φ} (holding time ≫ Δt).
  - Drop "letter for letter".

**Minor.**
- **m1.** EDGE (c) needs κ_∅ = 0 (Λ_0[κ] = κ_∅). State it: transit costs are need costs, zero at level ∅.
- **m2.** The offset row (§2.3) is less needed than DD5 says (§5.2's positive addition). Only the habit's potential, not its circulation, absorbs past need.
- **m3.** TOW-R's uniformised contraction h̄/(h̄ + r̄) needs r̄ ≥ sup Σλ_{w_S} at *every* level. The defaults' rates are tilted by e^{−GΔD/α}, so r̄ must cover the tilted rates, not λ_hab.
- **m4.** INT (c)'s O(Δt) split rate under common thinning is a real improvement on Gumbel disagreement. Its re-merge needs both copies on one occupant, and DD5 leaves this open. It joins DD1's COPY-LIFE (§7).

---

## 6. DD6: presence as a certified abstraction

### 6.1 Strongest form
- Presence is the abstract interpretation of its 2-safety property. The line's types are the coarsest member, and pairwise score bounds certify argmax picks exactly (MARGIN).
- The certified share has a closed form (SHARE).
- Presence is a per-version up-set, and searching for a minimal label leaks (NO-SEARCH, correct).
- CERT-NI keeps IS-9 per path.
- PREFIX closes 𝔡 strict by completeness. DISCRETE says where partial presence can live.
- Widths ω_L and envelope radii are derived by widening and narrowing, never assumed.

### 6.2 Re-derived
- **MARGIN.** The conjunction over u and over variants swaps, since both are universal. m′_L = min(a_L, min_{outside}μ′) is maximised at outside gates 1. β_V does not depend on u.
- **SHARE.** Gumbel shift. 2/(1 + e^β) gives 0.538 and 0.095.
- **OCT (b).** The common-mode charge a_L|c|.
- **The envelope fixpoint** d/(1 − ρ).
- **Box monotonicity at 𝔟 lived.** Version V′'s box ⊆ version V's box, so the abstract Cert is monotone there.

### 6.3 Objections

**S1. At 𝔟 ≠ lived the abstract certificate is not monotone in V, so presence is not an up-set.**
- The concrete property is monotone (𝒱_{V′} ⊆ 𝒱_V). The abstract test at 𝔟 ≠ lived uses envelopes x^{[V]} ⊕ 𝔹(r^{(V)}) centred at *different* copies, which need not nest.
- E7b: Cert_V = 1 while Cert_{V′} = 0 for V′ ⊇ V. The 2^K-bit field is then not an up-set, and DB2's version induction, which needs a datum present at V to be present above V, breaks.
- *Repair.* File Cert♯_V := ⋁_{W⊆V} Cert_W. It is sound, since Cert_W certifies constancy on 𝒱_W ⊇ 𝒱_V, and it is leak-free, since every Cert_W with W ⊆ V reads only data low for W ⊆ V. It costs |↓V| tests, restricted to 𝔄. Alternatively, centre every envelope at the twin with radius per V, which nests by construction at a precision cost. NO-SEARCH is untouched: the OR runs downward, never upward.

**Minor.**
- **m1.** OCT (c): the property needs only upper bounds on s′(u) − s′(w_t), so the least complete refinement of intervals is the winner-difference domain, a sub-domain of zones (difference-bound matrices), not octagons (±x ± y). The octagon is complete, but it is not least.
- **m2.** Claude's lasting share at 𝔳 = S is E[Π_t SHARE_t], with each factor conditional on the past (the tower property), not ≈ Π SHARE. β_V and p_V at later ticks depend on earlier draws. The closed form is per item, and the batch share is a read.
- **m3.** DISCRETE needs the variant set of the high input to have interior (continuous gates as free sources). Discrete high inputs fall outside the identity theorem. List the Lovász read's min (the gate's zero set) explicitly among the non-analytic steps: it is the one the line relies on.
- **m4.** §3.2 propagates a *weight* ball through a network. That is bilinear in weights and activations, which DeepPoly (input perturbations, fixed weights) does not cover. Interval arithmetic is the sound transformer. Say so, and expect ω_L to be loose.
- **m5.** PREFIX's expected prefix 1/(1 − c) assumes per-tick certificates independent with constant c. State it as the geometric case. In general the prefix is the first-passage time of the certified indicator.

---

## 7. Joins and special cases

**The read (DD3 ⊂ everything).** DD3 is the derivation under every design's read. DD5's Prop. LIN is DD3's (H) used in time: the potential structure, and hence CYC, is a consequence of the read's linearity in q. DD3's KINK and DD5's CONT and TS are one statement read from two sides. Interaction acts only on tie planes, and the act's rates are continuous across them.

**Copies.**
- *Instances.* DD2 instantiates DD1's COPY-LIFE. λ_𝔊 is FLUX's read, under S1's uniform metric. NEUTRAL is S^⊥. MET is HOLD.
- *Depth term and reserve.* DD1's depth term (MET (c)) *is* DD2's reserve gap: 𝒮_j = {T_j ≥ c\*_j} has interior, and depth is T_j − c\*_j. DD2's corrected BLIND (S2) says how much of that depth reaches the rest of the body: at rest, nothing; in transients, at gain δ_b.
- *Projections.* Both projections need the same repair: product or shadow sets, with nonexpansiveness stated in the norm in which it holds (DD1 S1, DD2 S2).
- *A tighter rate.* DD5's held act under common thinning uniforms (INT (c)) changes COPY-LIFE's command term from D_u·(1 − J_P) per tick to D_u·Σ|λ^{copy} − λ^{lived}|·Δt. That is a tighter rate for the join.
- *Two bounds, two roles.* DD6's envelope r = d/(1 − ρ) is the per-path, worst-case counterpart of COPY-LIFE's mean bound. The join should keep both, each in its role: mean for indexes, worst case for certificates. ρ comes from DD2's tiers (i)–(iii).

**Presence.**
- DD6 replaces DD1's MED^s and DC2's per-call support, and keeps STATIC, ROLE and STRICT.
- PREFIX closes DD1's S-measurable row at 𝔡 strict (DD1 S2).
- DD6's certificate is written for one Gumbel-max per tick. Under DD5's HOLD, a tick's act is "hold, or accept a thinning candidate". The certificate becomes: the tape uniform U lies outside the band [min_𝒱 λ_act/λ̄, max_𝒱 λ_act/λ̄] for the proposed candidate. That is again non-analytic, and closed-form through the same β (the band's log-width is β_V plus the edge terms). This is the one new transformer the DD5 + DD6 join needs.

**Memory.**
- DD4 replaces the line's slot prior (FLR, u_b, a, γ) and keeps DD1's keys as its context factor. ζ is DD1's (KEY), and DC6's gap shows only in footprint breadth.
- DD4's N4 meets DD6 at the 𝔡 cell. A retrieval-practice benefit exists only when a self-caused recurrence counts as world. At 𝔡 strict that recurrence is a post-act world datum, and PREFIX places it at [K].

**Special cases.**
- DC1's (ACT) is DD5's per-tick form with λ_hab = π_hab/Δt (DD5 S2).
- CO5's race is HOLD restricted to occupancy coordinates.
- ACT-R's base level is DD4's prior-only limit.
- The line's R^{stat} is DD6's D component.
- DD3 contains DB1 LOV, DC1 COMONO and DA2 COUPLE's min as corollaries.

### Join count per design

| With | Rules | Kinds | Folded / apart | What changes in size |
|---|---|---|---|---|
| DD1 | 2 | 2 | 8 / 14 | MET on product or shadow sets (S1); one row removed (S2) |
| DD2 | 2 | 2 | 8 / 14 | kind 1 holds concentrations per compartment; 5 reactions per need; one cached eigenproblem per command class |
| DD3 | 2 | 2 | 8 / 14 | nothing (0 rules, 0 kinds, no parameters) |
| DD4 | 2 | 2 | 8 / 14 | 2\|𝒞\|L + 1 floats and J pairs per entry; four learned blocks removed |
| DD5 | 2 | 2 | 8 / 14 | the habit reparametrised in rates; averager nodes carry the occupant; tape uniforms for thinning |
| DD6 | 2 | 2 | 8 / 14 | the label field retyped as a 2^{\|𝔄\|}-bit up-set; two commit fixpoints |

Every design stays one operation in the join: 2 write rules and 2 kinds of state.

---

## 8. Strongest operations
- **DD6's MARGIN + SHARE + PREFIX.** These are exact statements, closed form, about the line's least settled object: presence at strict cells and Claude's lasting reach. With S1's downward closure, the certificate can be filed.
- **DD2's FLUX + NEED + GATE.** An exact contraction rate from structure, and a need with a flat-bottomed zero set from an integrator, with no dead-zone constant. With S1's uniform metric it becomes a bound over a life.
- **DD5's HOLD with the corrected CYC.** It removes a hidden constant from the act, joins the tower in rate form, and tightens the copy coupling.
- **DD3's DERIVE.** It turns the read from a choice into a theorem, and states exactly what (CL) costs (FADE, SMOOTH).

---

## 9. Proposed slots for round DE (a deepening round; six)

| Slot | Deepens | Slot |
|---|---|---|
| **DE1** | DD1 + DD2–DD6 | **The join with round DD.** One lived read point. MET on product or shadow sets, with its norm stated. COPY-LIFE with a command-independent rate (DD2's tier (ii) norm, or a conditioned M₀) and DD5's thinning coupling. DD6's certified presence in place of MED^s, with downward closure and PREFIX in place of the S-measurable row. DD4's occurrence prior with keys as context. DD3's DERIVE cited as the read's reason. The final count and size; nothing new |
| **DE2** | DD2 | **The body network over a life.** A contraction statement under switching commands and inflows: one polyhedral norm valid for every κ(u), or a dwell-time bound. Need blocks whose blindness to the reserve does not cost their rate: say what a deficiency-one or antithetic block can give of both, and state the BLIND–EDGE trade-off exactly. Stability of the joined body and need network |
| **DE3** | DD5 | **The held act, tempo and copies.** The correct tempo statement (geometric-mean bout invariant; switch flux ≤ E_p r_hab), with the per-tick law's exact form π^hab·e^{−Φ}·Z. Copies on common thinning clocks with an averaged re-merge statement. DD6's certificate under thinning. What the habit's cycle products identify from lived data with no offset |
| **DE4** | DD6 | **Certified presence across cells.** Downward-closed certificates at 𝔟 ≠ lived. The winner-difference domain as the least complete refinement. Claude's lasting share as E[Π SHARE_t] with its bound. Certificates through the Lovász read's zero set and through clamps in the body network (DD2's GATE half-space). LOW-PAST set beside IS-9's quantifier as a placement |
| **DE5** | DD4 | **Need odds with the full posterior.** The lazy silence compensator and MON for the Bayesian predictive. BND with split branching. LIN restricted to linear readouts, and an honest expressivity comparison with nonlinear-readout SSMs. Presence labels of occurrence traces under DD6 |
| **DE6** | DD3 | **The act law derived.** Extend DERIVE from the read to the act: what axioms (Luce's IIA over occupants, CYC's potential form, clones of candidates) force the Gibbs tilt π_hab·e^{−Λ/α} and its rate form. CL derived from clone-splitting plus (H). INFO restated for per-tick invariance and typed through (Mg) |

---

## 10. Sources

**In the designs' checked records** (I did not re-check them): Horn and Jackson 1972; Shinar and Feinberg 2010; Anderson, Craciun and Kurtz 2010; Al-Radhawi, Angeli and Sontag; Polettini and Esposito 2014; Couceiro and Marichal 2011; d'Aspremont and Gevers 1977; Marichal 2000; Anderson and Schooler 1991; Pavlik and Anderson 2005; Gershman et al. 2017; Bousquet and Warmuth 2002; Marshall et al. 2015; Cousot and Cousot 1977; Giacobazzi, Ranzato and Scozzari 2000; Miné 2006; Moulton and Jiang 2018; Robins, Richardson and Shpitser.

**Prior reading, cited here:** Nelsen, *An Introduction to Copulas* (the copula with identity diagonal is M); Ogata 1981 (point-process likelihood and compensator); the switched-systems record (CU line; the joint spectral radius) for S1 against DD2.

No dataset or code was downloaded. No experiment was run.
