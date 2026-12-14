# DE6: The read and the act on a growing electorate. DD3 derived the line's Lovász read on a fixed list of needs, with the clone axiom (CL) as the step that picks min. All three critics found the weak point: (CL) was chosen, its credit was wrong, and over a fixed list it protects only the designer's bookkeeping. This design puts the read where the brief puts her needs: on a learned, growing set of coordinates that the learner refines and extends. Four results follow.

1. **Theorem GROW.** Require only that refining a coordinate leaves the act unchanged, whatever the tower then learns about the new one-child lives. Under DD3's other axioms this forces three things: the children copy the parent's gate, they share its unit, and the read is min. So (CL) becomes a theorem. The product read fails exactly when refinement creates interaction, and the tower's soft-optimal policies always create some (Prop. BORN).
2. **Theorem ACT.** Five axioms force the per-tick Gibbs tilt π_hab·e^{−Λ/α}: Luce's ratio rule over candidates, sight of need only through the read, consistency when a candidate is split, composition of tilts, and monotonicity. α is the one exchange rate INFO asks for. The habit must be a measure, which splits under refinement, and the tilt a level, which is copied. That is the same split GROW finds on needs.
3. **Theorem RATE.** Add tick-invariance (the habit's per-tick law is one step of a held jump process) and the rate form HOLD follows. The corrected tempo statement is a consequence: need moves the alternation rate but never above E_p[r_hab]. Need never shortens both bouts. A cost that no occupant changes never changes tempo.
4. **Learned interaction at order r.** Truncation is exact whenever at most r needs are open. Its bias is weighted by the (r+1)-th largest gate. Its noise gain is a stated Lebesgue constant L(n, r) = O(n^r), paid only on that same gate's share. Each refinement adds blocks of the tower's residual, and they gain read weight only as the children's gates come apart.

Adds 0 write rules and 0 kinds of state. **The join stays at 2 write rules and 2 kinds of state.**

Designer DE6, round DE (a deepening round; full pace), 2026-12-14. Slot (00-brief.md, DE6 row): *The read and the act law on a learned, growing set of needs. The derivation as a family consistent when needs are refined or added. Which axioms force the act's tilt and its rate form, not only the read. Learned interaction between needs (k-additive), what it costs through the tower's residual. Credits as the critics named them.*

**Read (binding).** Round DE's 00-brief.md in full; problem-core-operation.md; report.md: the summary after round DD, and Report 106. Round DD: DD3 in full; DD5 §§2–3 (HOLD, LIN, CYC, OCC, TICK); critic-CCDD1 §3 (DD3) and §5.3 (DD5 S1, S2); critic-CCDD2 §4 (DD3); critic-CCDD3 §4 (DD3). Round DC: DC3 §§1, 2.4–2.5 (ADD, residual averagers, CENTRE, commit grammar). constraints.md K11, K13, K14.

**Sources checked this session (web search; abstracts and summaries, no downloads):**
- Bolya, D. et al. (2023), Token Merging: your ViT but faster, *ICLR* (arXiv 2210.09461): "proportional attention", softmax(QKᵀ/√d + log s), with s the number of patches a merged token stands for.
- Yellott, J. I. (1977), The relationship between Luce's Choice Axiom, Thurstone's theory of comparative judgment, and the double exponential distribution, *J. Math. Psych.* 15: 109–144: invariance under uniform expansions of the choice set.
- Chen, T., Goodfellow, I. and Shlens, J. (2016), Net2Net: accelerating learning via knowledge transfer, *ICLR* (arXiv 1511.05641): function-preserving widening by replicating units and adjusting the next layer for the replication. The rule "divide outgoing weights by the number of replicas" is prior reading; I did not re-read it this session.

**Prior reading, not re-checked:**
- Nelsen, *An Introduction to Copulas* (2006); Klement, Mesiar and Pap, *Triangular Norms* (2000).
- Shafer, *A Mathematical Theory of Evidence* (1976): the commonality function, and "refinings" of compatible frames (ch. 6). Molchanov, *Theory of Random Sets* (2005). Denœux (2008), *Artificial Intelligence* 172: 234–264 (the cautious rule).
- Dalton (1920), the principle of population. Harsanyi (1955); Hammond's consistency argument; Weymark (1991) on Harsanyi. May (1952). Tideman (1987).
- Owen (1972), the diagonal formula; Grabisch, Marichal and Roubens (2000); Debreu (1960), the red-bus objection; Luce (1959).
- Shore and Johnson (1980), *IEEE Trans. Inf. Theory* 26: 26–37; Csiszár (1991), *Ann. Statist.* 19: 2032–2066.
- Keeney and Raiffa (1976); Roijers et al. (2013), *JAIR*; Gábor, Kalmár and Szepesvári (1998), *ICML*; van Hasselt et al. (2016), *NeurIPS* (PopArt); Hessel et al. (2019), *AAAI* (multi-task PopArt).
- Denneberg, *Non-additive Measure and Integral* (1994). Todorov (2009). Gu et al. (2022, S4) and Gu and Dao (2023, Mamba), on discretisation.

Equation checks only, in /tmp/claude-0/de6/ (§13). Nothing simulated, no partner, no gate, no benchmark.

---

## 0. What is new, said first

1. **(CL) is a theorem on a growing electorate (Theorem GROW, §3).** DD3 assumed (CL). Here the assumption is the one the brief makes necessary: the learner refines and extends her need coordinates (K14), and a refinement must not change what she does. Under (H), (N), (P) and (Mg), with the rule unable to see a coordinate's history, three things are forced:
   - **(a)** the children copy the parent's gate, and with it its learned gate parameter v;
   - **(b)** the children split the parent's cost unit;
   - **(c)** tied children act together almost surely, which is the identity diagonal. With (PR) this gives min (Nelsen's diagonal fact, credited).

   The tower is consistent with this at every level. The extension move (a new coordinate born closed) selects nothing, as DUMMY does.
2. **Why the product read fails, in one line (Prop. SPLIT).** A read that gives positive mass to a one-child life at a tie is consistent under refinement only if the tower's one-child values equal a pullback of the parent's. The tower never values them that way when its soft policies bend. Prop. BORN computes the gap: a non-positive order-2 piece equal to the curvature of the value in the cost unit. So FADE's price is now concrete. The product read is not wrong in general; it is wrong for a learner whose needs grow.
3. **Units are a measure, gates are a level, and the act has the same split (§§3–4).** Refinement copies levels and splits measures. On needs, the gate is the level and the unit ω the measure. On candidate acts, the tilt is the level and the habit the measure. The second half is Theorem ACT's clone step. It is the condition that Luce's rule escapes Debreu's red bus. ToMe's proportional attention is the same repair, found in attention (credited).
4. **The act law derived (Theorems ACT and RATE, §§4–5).**
   - Per tick: Luce + need only through the read + candidate splitting + composition of tilts + monotonicity ⇒ π ∝ π_hab·e^{−Λ/α}.
   - Composition is the tower's own invariance: the act must not depend on how ROOT's identity splits the read between default and top.
   - Adding tick-invariance gives HOLD as the unique Δt → 0 limit. The tempo statement corrected by CCDD1 (bout product invariant; flux ≤ E_p r_hab) and "a cost that no occupant changes never changes tempo" are consequences.
5. **INFO restated as a typing of per-need transformations (§6).** It answers CCDD1 S1, CCDD2 S2 and CCDD3 m1. The classes are output-preserving reparametrisations (PopArt; ω at refinement), per-need origins, per-need scales, and per-tick invariance. Each gets its verdict and its reason. Arrow is no longer given as the reason learners are excluded.
6. **The price of learned interaction at order r (§7), in the read's own terms:**
   - exact whenever at most r needs are open (IS-9 does the work);
   - bias ≤ μ_(r+1)·Σ_{|T|>r}|Δ_T q|;
   - noise gain 1 + μ_(r+1)(L(n, r) − 1), with L(n, r) = Σ_{u≤r} C(n, u)·C(n−u−1, r−u);
   - blocks Σ_{s≤r} C(n, s) residual averagers. A refinement adds Σ_{s≤r} C(n, s−1) blocks, which gain weight only in proportion to how far the children's gates have come apart.

What is **not** new: the read, DERIVE's steps, the tower, HOLD, CYC and OCC, which belong to the line (DD3, DC3, DD5). So do the classical facts used: Nelsen's diagonal, Shafer's commonality and refinings, Luce, Yellott, Shore–Johnson, Net2Net and ToMe, all credited where used.

---

## 1. The critics' objections to DD3, each answered

| # | Objection (critic) | Answer | Where |
|---|---|---|---|
| CCDD2 S1 | DERIVE selects min by one axiom, (CL), whose content is classical; (CL) is mis-credited to Tideman | **Adopted and taken further.** (CL) is renamed *duplication invariance (idempotence)*. Step 2 is credited to Shafer's commonality function (Molchanov's containment functional), step 4 to Nelsen (an identity diagonal forces M) and to Klement–Mesiar–Pap (min is the only idempotent t-norm), and the motivation to Denœux's cautious rule. Tideman is kept only as an analogy, marked as such; Dalton's population principle is named as the nearest social-choice notion. Then idempotence stops being chosen: GROW derives it from act-invariance under refinement on a growing electorate. The claim narrows to: "min follows from idempotence; idempotence follows from refinement on a learned set of needs, given the tower" | §3, §9 |
| CCDD2 S2 | INFO overreaches: output-preserving target normalisation is admissible; the domain is restricted; the content is Keeney–Raiffa and MORL | **Adopted.** INFO is restated as a typing of per-need transformations. Output-preserving normalisation is admissible, and ω at refinement is one instance. Dictatorship is a worst case over learnable profiles, not a statement about the tower's domain. The common unit is α together with the structural units ω. Keeney–Raiffa, Roijers et al., Gábor et al., van Hasselt et al. and Hessel et al. are credited | §6 |
| CCDD1 S1 | INFO(a) applies to rules that are invariant per tick, not to learners; type per-need scale learners by (Mg) | **Adopted as written.** INFO(a′) is stated for rules required to be invariant per tick. A learned per-need scale is admissible only as the gate parameter v_k, learned need-free. "Arrow" is dropped as the reason for excluding learners | §6 |
| CCDD3 S1 | (CL) protects only the designer's bookkeeping unless needs are a learned, growing set; state DERIVE as a projective family under refinement and extension | **Adopted; it is this design's core.** GROW is that family. Refinement consistency forces (CL) (and more: gate copying and unit splitting). Extension consistency is (D) and selects nothing. Cor. FIELD gives the projective limit: the read as a Choquet-type integral of a gate field over a learned space, which is K14's form | §3 |
| CCDD3 m1 | Per-need origins (expectation-relative costs, K11) are admissible and should be said so | **Adopted, with a sharper statement.** A per-need origin r_k is a modular shift constant across acts, so it moves Λ by Σμ_k r_k, the same for every act. It is invisible to the act and free for every level read. K11 is reachable | §6 (ii) |
| CCDD1 m1 | The clone story gives only CL′ (invariance under q′ = q∘merge); the step from CL′ + (H) to CL must be written | **Written, and strengthened.** Under (H) the weights depend on gates alone (a rule with no provenance input, (NP)), so a refinement tie cannot be told from a coincidental one. GROW(c) needs no merge rule at all: it needs only that the tower's one-child values are free | §3, step (c) |
| CCDD1 m2, CCDD2 S1 | Credit the copula fact | Nelsen; Klement–Mesiar–Pap | §3 |
| CCDD1 m3, CCDD2 S1 | Tideman concerns cloned candidates; here the clones are need coordinates | Renamed. Tideman's own object, cloned *candidates*, appears in this design for the act (Theorem ACT, (A3)), where it belongs, with Yellott's invariance and Debreu's red bus credited | §4 |
| CCDD1 m4 | Show the independence of (N) and of (H) | Fail (H) only: F(q, μ) = Λ_μ[q] + κΛ_μ[ψ(q − q(∅))] with ψ(x) = x²(x − 1)², κ > 0. It agrees with min on every unanimity game and every constant, and is not linear (check G8′). Fail (N) only: F = Λ_μ[q] + (m − 1)q(∅) with constant m > 1, which puts extra mass on the empty life | §3.5 |
| CCDD1 m5 | State SMOOTH's domain | SMOOTH and KINK are stated on the open cube (0, 1)^O. At faces (gates 0 or 1) and at multiple ties the subgradient is set-valued; DD3's failure mode 5 | §7.4 |
| CCDD2 m1 | (H) is assumed, not derived from Harsanyi | Renamed: *(H) linearity in q (ex ante/ex post consistency)*, with Hammond's argument as the reason, Harsanyi as the analogy and Weymark's caution noted | §2 |
| CCDD2 m2 | (PR) is monotonicity | Renamed: *(M) monotonicity, the non-strict part of May's positive responsiveness* | §2 |
| CCDD2 m3 | KINK credits: Owen's diagonal formula, Grabisch–Marichal–Roubens' integral form, Shapley's permutation definition; Debreu's red bus | Credited. The small new part is the tie-plane jump reading | §7.4, §9 |
| CCDD2 §4.4 | Softmax's clone failure belongs to normalising over items. Attention over coalitions fails (Mg) and (D), not (CL) by necessity | Adopted. The softmax row is restated, and ToMe's log-size correction is shown to be ACT's measure condition | §9 |
| CCDD1 §5.3 S1 (on DD5) | "Need cannot set tempo" is false | Here the correct statement is derived from the act axioms, not asserted: Theorem RATE (i)–(iv) | §5 |
| CCDD1 §5.3 S2 (on DD5) | The per-tick law and HOLD are different operations | Theorem RATE says which axiom separates them (tick-invariance (TI)) and that the per-tick law with a held kernel converges to HOLD (check G10). The finite-Δt stationary law is CCDD1's π^hab·e^{−Φ}·Z | §5 |

No objection is declined.

---

## 2. Objects

Everything here is the line's except where marked **(new typing)**.

| Symbol | Shape | What | Status |
|---|---|---|---|
| O_t | finite set | her need coordinates at time t; a learned set that the commit grammar refines, extends, merges and prunes | the line's lattice index, now **typed as learned and growing** |
| c_k(x) | ℝ_{≥0} | coordinate k's deficit in its declared family's metric | the line's (DC1 C2); its learning is the body block's (DE2), not this design's |
| v_k | ℝ | the gate parameter | learned (GATE) |
| μ_k = 1 − exp(−c_k e^{v_k}) | [0, 1] | the gate | the line's GATE |
| ω_k | ℝ_{>0} | the coordinate's cost unit | **(new typing)** structural, never learned. ω_k = 1 for each declared need, so the line is unchanged; set only by grammar moves (§3) |
| ℓ_S(x) = Σ_{k∈S} ω_k μ_k(x) | ℝ | flow cost of the alive set S | the line's ℓ_S = Σμ_k when ω ≡ 1. It is (H) + (Mg) applied to the modular unit function: Λ_μ[T ↦ ω(T ∩ S)] = Σ_{k∈S}ω_kμ_k |
| G_S = min_{k∈S} μ_k | [0, 1] | the tower's coalition weight and temperature factor | the line's |
| Q_S, V_S | ℝ | the tower's values | DB3/DC3: Q_S = Σ_{k∈S}Ψ^hab_k + R_S, with R_S held by averagers |
| Λ_μ[q] = ∫₀¹ q({k : μ_k ≥ u}) du | ℝ | the read | DD3 (READ) |
| π_hab(·\|u, x), λ_hab | measure; rates | the habit | the line's (DD5's held form) |
| α | ℝ_{>0} | the exchange rate | the line's |

**The axioms on reads, renamed as the critics asked.**
- (H) linearity in q (ex ante/ex post consistency);
- (N) constants;
- (P) a lottery over lives;
- (Mg) a lone need at its gate;
- (M) monotonicity (the non-strict part of May's responsiveness);
- (NP) **no provenance:** F_O sees only (q, μ), and the same rule serves every finite O. This was implicit in DD3 and is stated here, because GROW rests on it.

---

## 3. Theorem GROW: the read and the tower on a growing electorate

### 3.1 The grammar moves

The commit (rule 2) already admits, merges and prunes pieces (DC3 §2.5). Here it does the same to need coordinates. No new rule is added.

- **Refinement ρ_k.** Coordinate k is replaced by k′ and k″. At the move their deficit functions equal c_k: no information yet separates them. The move chooses (v_{k′}, v_{k″}) and (ω_{k′}, ω_{k″}). The tower's values on sets containing both children, or neither, are inherited. Values on sets containing exactly one child (the *one-child lives*) are whatever the tower computes. They are new quantities about the world, and the theorem must hold for every value they take.
- **Extension ε_j.** A new coordinate j is born with μ_j = 0 and a declared unit.
- **Merge** (the inverse of refinement) and **prune**.

**Requirement (R): a move is a reparametrisation.** For every body state x along which the children's deficits remain equal, the act after the move equals the act before it. Once the children's deficits come apart, which is what learning does, the act may change, and continuously so.

Why (R) is not bookkeeping the designer owns: the learner chooses when to refine. A coordinate that is open for long stretches can only be refined while open. If refining changed the act, she would act differently because her representation became finer, and not because anything happened (CCDD3 S1).

### 3.2 The theorem

**Theorem GROW.** Let the reads {F_O} satisfy (H), (N), (P), (Mg) and (NP). Let the tower's flow cost be ℓ_S and its temperature factor G_S as in §2, and let deficits range over an interval of positive length. Then (R) for refinement holds for every assignment of one-child values iff:
- **(a) gates copy:** v_{k′} = v_{k″} = v_k, so μ_{k′} = μ_{k″} = μ_k at every x along the tie;
- **(b) units split:** ω_{k′} + ω_{k″} = ω_k;
- **(c) idempotence:** tied children act together almost surely. So every pair of distinct coordinates at a common gate c has coalition weight c, which is (CL). With (M), w_S(μ) = min_{k∈S}μ_k for every S, and F_O = Λ_μ.

Further:
- **(d) the Lovász read with (a) and (b) is consistent at every level of the tower**, so the act is unchanged by the move;
- **(e) extension** at gate 0 satisfies (R) for every read meeting (P) + (Mg), with any declared unit. It selects nothing.

*Proof.*
1. **(c) first.** By (H), (N) and (P), F_{O′}(q′, μ′) = Σ_{A′} π_{μ′}(A′)·q′(A′), where π_{μ′} is a probability that depends on μ′ alone (NP). If π_{μ′} gave positive mass to some A′ containing exactly one child, perturbing q′(A′) (a one-child value, free by assumption) would change the act while the parent's act stays fixed. That violates (R). So P(exactly one child ∈ L′) = 0.
2. Hence P(both) = P(k′ ∈ L′) = μ_{k′} by (Mg). Also P(both) must carry the parent's mass P(k ∈ L) = μ_k, because both-children lives are valued as the parent's life and the rest of q′ is the parent's. So μ_{k′} = μ_{k″} = μ_k, and the pair weight at a tie of level c is c.
3. By (NP), the rule cannot tell this tie from any other tie of two coordinates. Every finite O′ with a tied pair is the refinement of the O that merges them. So the identity diagonal holds for every pair.
4. Repeating the refinement gives it for any tied set. DD3's DERIVE step 4, with (M) in place of (PR), then gives min. This is Nelsen's fact that the identity diagonal forces the upper Fréchet bound.
5. **(a).** Gates are equal at the tie for every x (step 2), and the GATE form 1 − exp(−c·e^{v}) is injective in v for c > 0. So v_{k′} = v_{k″} = v_k.
6. **(b).** The both-children set must have the parent's flow cost at every x: (ω_{k′} + ω_{k″})μ_k(x) = ω_kμ_k(x).
7. **(d).** Induction on the tower's levels.
   - At a set S′ containing both children or neither, cost and temperature equal those of m(S′) by (a) and (b).
   - Its default (DEF-R) is the chain read of the lower levels at the gates restricted to S′. At the tie, the chain gives one-child lower levels weight μ_{(i)} − μ_{(i+1)} = 0.
   - So the default, the soft policy and the value equal the parent's. The root read is the same chain argument once more.
8. **(e).** P(j ∈ L) = μ_j = 0, so lives containing j have no mass. The flow cost carries ω_j·0. ∎

*Check G1:* random q on four needs, a refinement at a tie, one-child values drawn at scale 5. Lovász: 0.57406 before and after. Product: 0.23009 before, −1.1778 after.

**What (a) adds to (c).** A refinement could instead try to share the parent's urgency out: v′ = v − log 2, the Poisson split that GATE's hazard form invites. Then the flow cost would need 2ω′(1 − e^{−ce^{v}/2}) = ω(1 − e^{−ce^{v}}) for every c, which no constant ω′ meets. Check G4: the ratio μ′/μ is 0.501, 0.623 and 0.993 at c = 0.01, 1 and 10. So with a bounded cumulant (the gate, ℓ_S = Σω_kμ_k), a coordinate cannot be refined by sharing its gate. It must be refined by sharing its unit. **Levels copy; measures split.**

### 3.3 Prop. SPLIT: what the product read would need

A read with positive one-child mass at ties satisfies (R) only on the set functions whose one-child values are fixed by the parent's. For the either-acts pullback these are q′(k′ ∪ T) = q(k ∪ T). That is, the tower would have to value "only the more open child acts" exactly as "the parent acts", for every world. The tower values that life at unit ω_{k′}, and Prop. BORN (§7.3) gives the gap. So:

**The product (multilinear) read is refinement-consistent only where refinement creates no interaction.** That happens only when the tower's policies do not bend with the cost unit: Ψ evaluation without control (DC3 ADD, the common-policy case).

This is FADE's price, stated against what the line has. A product-read learner whose needs grow would see her act jump at every refinement of an open coordinate, by an amount set by BORN. The fork DD3 left (its failure mode 2) closes for a growing electorate.

### 3.4 Merges, units, and the projective limit

**Prop. MERGE.**
- The pushforward of the comonotone law under the either-acts merge is the comonotone law with the merged gate max(μ_{k′}, μ_{k″}). Under the both-acts merge it is the comonotone law with gate min. The reason is that {μ ≥ U} commutes with ∨ and ∧ (DA2's COUPLE, as a semiring homomorphism of PosBool, credited).
- So the read of a pullback is consistent under merges even at unequal gates. Checks G2 and G3 agree to 10⁻¹⁶.
- The flow cost, however, is consistent only at a tie: (ω′ + ω″)·max ≠ ω′μ′ + ω″μ″.
- **So merges satisfy (R) only at ties, or when the coordinate is closed.** That is the grammar's condition, and it names nothing.

**Prop. UNIT (units re-normalise for free when closed).**
- While μ_k = 0, every set containing k has read weight 0 (D), and ℓ_S carries ω_k·0. So setting ω_k to any value leaves the act unchanged.
- The commit may therefore restore a refined child's unit to its family's declared per-coordinate unit at the next tick where the child is closed.
- History dependence of units, meaning a child's unit is its ancestor's share, is transient. It lasts only until the coordinate first closes.
- Only Ψ^hab_k (exactly linear in ω_k) and the residual blocks of sets containing k need refitting. They are not read while k is closed.
- *Failure mode:* a coordinate that never closes keeps its share unit for good (§8).

**Cor. FIELD (the projective limit).**
- Let a declared need family live on a learned space Z, and let the learner's coordinates be the cells of a finite partition 𝒫 of Z.
- Let the gate field μ: Z → [0, 1] be 𝒫-measurable, and let q be a set function on the algebra the learner has resolved.
- Then Λ_μ[q] = ∫₀¹ q({z : μ(z) ≥ u}) du, the Choquet-type (Lovász) integral of a simple function (Denneberg 1994, credited), whatever partition represents μ.
- GROW says it is the only read in DD3's class with this property. So **the read is one functional on her learned need space, and the line's coordinates are its finite-dimensional restrictions.**
- This is the first argument that the read scales to needs structured as fields over people, topics and episodes (K14).
- The unit measure ω over Z is the cost's comparability statement (INFO). Its declaration per family is the structural choice (§10).

Credit for the shape of the argument:
- Kolmogorov-type consistency of a projective family of random sets, here the comonotone ones;
- Shafer's 1976 refinings of compatible frames, where belief functions are required to agree under refinement of the frame;
- Net2Net's function-preserving widening: replicate a unit (the level copies) and adjust the next layer for the replication (the measure splits).

What is new is the use: the aggregation rule itself is selected by requiring function-preservation under the learner's own refinements.

### 3.5 Independence and the renamed axioms

- Under GROW's hypotheses, dropping (R) for open coordinates (refinement only when closed) re-admits every grounded copula: product, Łukasiewicz and min alike (§3.2 (e)).
- Dropping (NP) admits a rule that remembers which ties are refinements and treats only those idempotently. It would be min on lineage ties and product elsewhere, which is the bookkeeping CCDD3 objected to, now visible as an extra input.
- Fail (H) only: F = Λ_μ[q] + κΛ_μ[ψ(q − q(∅))], with ψ(x) = x²(x − 1)². Check G8′: 0.4 = min on a unanimity game; 2.0 on the constant 2; nonlinearity −0.057.
- Fail (N) only: F = Λ_μ[q] + (m − 1)q(∅), with m > 1.

---

## 4. Theorem ACT: the per-tick tilt from axioms

Fix a tick and a menu 𝒰 of candidate acts (including staying, where the act is held). For each u there is a habit mass a_u = π_hab(u | ·) and a read λ_u = Λ_{μ_t}[q_u].

**Axioms.**
- **(A1) Luce ratio rule:** π(u) = g(u)/Σ_{u′} g(u′) with g > 0 on the habit's support. This is IIA with a ratio scale (Luce 1959), DD3's (IR) at the level of the act.
- **(A2) Need only through the read:** g(u) = g(a_u, λ_u). The habit is need-free (the line's clause). Need reaches the act only through Λ (DD3 §7.4).
- **(A3) Candidate splitting:** splitting a candidate into two with identical consequences (equal λ), with habit mass split a = a′ + a″, leaves every other candidate's probability and the pair's total unchanged. This is Tideman's own object, clones of candidates (Tideman 1987), and Yellott's (1977) invariance under expansions of the choice set. Its failure is Debreu's (1960) red bus.
- **(A4) Composition of tilts:** the act under (π_hab, Λ₁ + Λ₂) equals the act under (π_act(π_hab, Λ₁), Λ₂). This is the tower's invariance: DB3's identity Σ_{L⊆S}G_LΔQ_L = G_SQ_S + Σ_{L⊊S}(G_L − G_S)ΔQ_L splits one read between default and top, and ROOT (the act is the tower's top) must not depend on the split.
- **(A5) Monotonicity:** a larger read never makes a candidate more likely (May, as in (M)). g is measurable.

**Theorem ACT.** (A1)–(A5) hold iff π(u) ∝ π_hab(u)·e^{−Λ(u)/α} for one constant α ∈ (0, ∞].

*Proof.*
1. By (A3), g(a, λ) = g(a′, λ) + g(a − a′, λ) for 0 < a′ < a. With g ≥ 0 this Cauchy equation gives g(a, λ) = a·f(λ).
2. By (A4), with two candidates at reads (0, 0) and (x, y): f(x + y)·f(0) = f(x)·f(y). So h = f/f(0) is multiplicative-exponential: h(x + y) = h(x)h(y).
3. By measurability and (A5), h(x) = e^{−x/α} with α > 0. α = ∞ is the need-blind act. ∎

Check G11: splitting a candidate's habit mass 0.3 into 0.1 + 0.2 leaves the others at 0.2704 and 0.2209 and the pair at 0.5087.

**What it says.**
- **α is the only free constant,** the exchange rate between the read's unit and nats of departure from habit. INFO's "common scale" is this α, together with the structural units ω (§6).
- **The habit must be a measure and the tilt a level.**
  - A habit given as a score per act coordinate, softmaxed, fails (A3): a duplicated coordinate doubles its share.
  - A habit learned as lived frequencies, or as a density against a reference measure on the act space, passes. A density transforms by its Jacobian under a change of act coordinates, and the tilt is a scalar function.
  - This is Shore–Johnson's coordinate-invariance in choice-theoretic form. Their axioms force minimum relative entropy, and with a linear expected-cost constraint give the same tilt; Csiszár 1991 gives the general version (credited). ACT reaches it from choice axioms, with composition standing in for their system independence.
- **The two halves of the design are one statement.**

  | | level (copied) | measure (split) |
  |---|---|---|
  | needs | gate μ_k | unit ω_k |
  | candidate acts | tilt e^{−λ/α} | habit π_hab |

**Independence.**
- Drop (A3): g = a^γ f(λ) (a tempered habit) or a softmax over act coordinates.
- Drop (A4): any decreasing f, for example (1 + λ/α)^{−κ}, or rank-based tilts.
- Drop (A1): nested logit, elimination by aspects, correlated probit.
- Drop (A5): α < 0, or non-measurable solutions.

---

## 5. Theorem RATE: the rate form and tempo

**(TI) Tick-invariance.** The habit's per-tick law is the Δt-step of a jump process:

  π^{Δt}_hab(u′ | u) = δ_{uu′}(1 − Δt·r_hab(u)) + Δt·λ_hab(u → u′) + o(Δt).

The act's law over any fixed interval has a limit as Δt → 0 that does not depend on Δt.

**Theorem RATE.** Apply Theorem ACT at every tick, with the menu being the occupants, staying included, and the habit masses π^{Δt}_hab(· | u). Then (TI) holds, and the act is the jump process

  λ_act(u → u′) = λ_hab(u → u′)·exp(Φ(u) − Φ(u′)),  Φ = Λ/α.  (HOLD)

If instead the habit does not hold, so that π_hab(u′ | u) = π_hab(u′), the switch rate is ∝ 1/Δt and (TI) fails. That is DD5's TICK, now an axiom violation.

*Proof.*
- For u′ ≠ u, π_act(u′ | u) = Δt·λ_hab(u → u′)e^{−Φ(u′)}/Z(u), with Z(u) = e^{−Φ(u)} + O(Δt).
- Divide by Δt and let Δt → 0. Check G10: the error is 0.033 at Δt = 10⁻² and 0.00034 at 10⁻⁴, which is linear in Δt. ∎

At finite Δt the exact stationary law is CCDD1's π^hab·e^{−Φ}·Z(u). It tends to π^hab·e^{−2Φ} (DD5's OCC) for a reversible habit. These are one operation at two step sizes, not two operations (CCDD1 §5.3 S2 answered).

**Consequences** (the corrected tempo statement, derived rather than asserted):
- **(i) The bout product is invariant.** HOLD's exponent is a potential difference, so cycle products equal the habit's (CYC). With two occupants, T₁T₂ = 1/(λ^hab_{12}λ^hab_{21}) at every read. Need never shortens both bouts and never lengthens both.
- **(ii) Need can move alternation, up to a ceiling.** For a reversible habit the stationary switch flux is
  Σ_{u≠u′} p(u)λ_act(u → u′) ≤ E_p[r_hab] ≤ max_u r_hab(u).
  This follows from e^{−Φ(u)−Φ(u′)} ≤ ½(e^{−2Φ(u)} + e^{−2Φ(u′)}) and reversibility (CCDD1's derivation; check G9: the maximum ratio over 2000 random habits is 0.989 ≤ 1). Need can raise her alternation by moving *where* she is, and only up to the habit's own leave rates there.
- **(iii) A cost that no occupant changes never changes tempo.** Adding κ to every Φ(u) leaves HOLD unchanged. This is (N) in time. It forbids the destination-only tilt λ_hab·e^{−Φ(u′)}, which some heat-bath schemes use, and under which an urge that no act relieves would change every rate.
- **(iv) The least-cost occupant never leaves faster than its habit rate** (CCDD1 (ii)).

So "urgency ranks; the body caps tempo" survives in its correct form, as a theorem of (A1)–(A5) + (TI).

---

## 6. INFO restated: a typing of per-need transformations

**(a′) Rules.** A rule required to rank acts identically under independent positive affine (CN) or scale-only (IUM) transformations of each need's *current* cost profile is dictatorial on an unrestricted domain of profiles (d'Aspremont–Gevers, Theorem 1 and its Arrow reading). This binds per-tick rules, not learners (CCDD1 S1). Because the tower's domain is restricted (one kernel, one α), it is a worst case over learnable profiles, not a statement about her actual domain (CCDD2 S2(b)).

**Learners: what each per-need transformation does to the act at a tick.**

| Class | Example | Effect on the act | Verdict and reason |
|---|---|---|---|
| (i) output-preserving reparametrisation | PopArt's target normalisation with compensating output layer (van Hasselt et al. 2016; Hessel et al. 2019); the unit split at refinement (GROW (b)); unit re-normalisation while closed (UNIT) | none | admissible: a change of parametrisation, not of comparability (CCDD2 S2(a)) |
| (ii) per-need origins | Q_k − r_k, expectation-relative per need (K11) | adds −Σ_kμ_kr_k, the same for every act | admissible and **inert for the act**. Free for any level read (CCDD3 m1). If the origin varied across acts it would no longer be an origin but a learned cost, and would belong to the tower |
| (iii) per-need scales learned from history | running standardisation σ_k; per-need adaptive return scale | at the tick, a fixed weighted rule Σ(μ_k/σ_k)Q_k; the lone need's weight is no longer its gate | excluded by **(Mg)**, not by Arrow. Admissible only as the gate parameter v_k learned need-free (GATE). If σ_k is fitted on lived outcomes, also excluded by the one clause (CCDD1 S1) |
| (iv) per-need invariance demanded of the rule | ordinal heads per need; per-need rank combination | — | (a′): dictatorial on an unrestricted domain. Level-only comparability gives lexical rule by a rank (leximin or leximax) |

**The common unit, placed.**
- The act's one exchange rate is α (Theorem ACT).
- Comparability across coordinates is fixed by the structural units ω: 1 per declared need; shares under refinement; restored to the declared unit when closed.
- This is Keeney–Raiffa's scaling constants on a common scale. The MORL scalarisations (linear, Chebyshev, lexicographic; Roijers et al. 2013; Gábor et al. 1998) are INFO's three verdicts, credited.
- What remains of INFO is narrower than DD3 claimed and is now a typing rule. **Comparability is structural (α, ω). Per-need learned scales live only in v_k.**

---

## 7. Learned interaction between needs at order r, through the tower's residual

### 7.1 Where interaction lives

DC3 ADD: Q_S = Σ_{k∈S}Ψ^hab_k + R_S, and every Möbius piece of order ≥ 2 is a piece of R alone, born of policy nesting and KL costs. The read needs q only on the n + 1 chain sets (DD3 §7.2). A learner that is *r-additive* stores R_S for |S| ≤ r and extrapolates larger sets by q̂(S) = Σ_{T⊆S, |T|≤r} Δ_T q̂.

### 7.2 Prop. TRUNC: the price of order r, in the read's terms

Let q̂ agree with q to within ε on stored sets, and let μ_(1) ≥ … ≥ μ_(n) be the sorted gates.

- **(a) Exact when at most r needs are open.** Every chain set beyond the r-th has weight μ_(i) − μ_(i+1), and these sum to μ_(r+1). If μ_(r+1) = 0, the read never touches an extrapolated set. Check G6b: error 0.0 with two needs open at r = 2. IS-9 is what makes truncation exact, not an approximation.
- **(b) Bias.** |Λ_μ[q] − Λ_μ[q_{≤r}]| ≤ μ_(r+1)·Σ_{|T|>r}|Δ_T q|, because each dropped piece enters with weight min_T μ ≤ μ_(|T|) ≤ μ_(r+1). Check G6: 0.078 ≤ 1.80.
- **(c) Noise gain.** On an extrapolated set of size m the coefficient of q̂(U) (|U| ≤ r) is (−1)^{r−|U|}C(m − |U| − 1, r − |U|), by Σ_{j≤k}(−1)^jC(N, j) = (−1)^kC(N − 1, k). So the sup-norm gain is
  L(m, r) = Σ_{u=0}^{r} C(m, u)·C(m − u − 1, r − u) = O(m^r).
  Check G5: 5, 9, 31, 49 and 111 at (m, r) = (3, 1), (5, 1), (5, 2), (6, 2), (6, 3), by explicit coefficients and by the formula.
  The read's error is at most ε·[(1 − μ_(r+1)) + μ_(r+1)·L(n, r)]. The gain is paid only on the share μ_(r+1).
- **(d) Storing values, not pieces, is right.** On stored sets the read is nonexpansive in q (DD3 §8: chain weights are a probability). Fitting Möbius pieces separately would amplify error by up to 2^{|T|} per piece. DC3 already stores values per set (averagers), and pieces are reads (Clause NT).

### 7.3 Prop. BORN: what a refinement creates

At a refinement, the tower values one-child lives at unit ω_{k′}. Write V(ω) for a level's soft value as a function of its unit at fixed gate. Then V(ω) = min_π[ω·A(π) + α·KL] is concave in ω (a minimum of affine functions). With the split ω_{k′} = ω_{k″} = ω/2:

  Δ_{k′k″}q′ = V(ω) − 2V(ω/2) + V(0) ≤ 0.

Check G7: −0.340. So **a refinement is born as a pair of substitutes,** of size equal to the curvature of the value in the cost unit.
- Under a common policy (pure evaluation), V is linear in ω and the piece is 0 (DC3 ADD's common-policy case).
- The piece reaches the read only with weight min(μ_{k′}, μ_{k″}) times the chain's gap structure. At the tie it is invisible (GROW). As the children's deficits come apart, it enters linearly in the gap.
- A 1-additive learner cannot represent it. **Any learner that refines open coordinates needs r ≥ 2 locally.**

### 7.4 KINK, credited, and its domain

- The jump of ∂Λ/∂μ_i across μ_i = μ_j is Δ_ij q(T), with T the set of needs more open than both (DD3 KINK). Its order-average is the Shapley interaction index.
- Credit: Owen's diagonal formula; Grabisch–Marichal–Roubens' integral form; the Shapley value as the gradient averaged over orders, which is Shapley's permutation definition. The tie-plane jump reading is the small new part (CCDD2 m3).
- **Domain** (CCDD1 m5): KINK and SMOOTH are stated on the open cube (0, 1)^O, at points with exactly one tie. At faces (gates 0 or 1) and at multiple ties the subgradient is the convex hull of the adjacent chains' gradients.
- **New here:** after a refinement, the children's tie plane is where BORN's piece first acts. A freshly split coordinate meets its sibling on a kink, and the act's slope in either child jumps by BORN as they cross.

### 7.5 What order r costs through the residual

- **Blocks:** Σ_{s=1}^{r} C(n, s) residual averagers (singletons included), plus n Ψ^hab blocks. Refining one coordinate adds Σ_{s=1}^{r} C(n, s − 1) blocks: those containing exactly one child, or both. They are initialised at DC3's CENTRE prior.
- **Replay:** round-robin over the lattice up to order r (DC3 FULL and BUDGET), so time per set is fixed by the lattice, never by need.
- **Read:** O(n log n) sort, plus n + 1 chain values, each a sum over Σ_{s<r}C(i − 1, s) pieces added when coordinate i enters. Per candidate act, O(Σ_{s≤r}C(n, s)).
- **Graceful growth.** A new block's error enters the read with weight at most |μ_{k′} − μ_{k″}| while it is young. Under min, refinement lets the tower learn new lives *before* they carry weight. Under product it would not (SPLIT).

### 7.6 The product row's FADE price, stated against data the line could later read

Nothing is run. These are the observable differences.
- Under min, an order-s piece carries weight min_T μ. Under product it carries Π_Tμ: at three needs half open, 0.5 against 0.125 (DD3's K-check).
- Under min, the act's sensitivity to gate i changes only on tie planes (KINK). Under product it changes smoothly, with cross-derivative Σ_{T∌i,j}Δ_{T∪ij}q·Π_Tμ.
- Under product, every refinement of an open coordinate moves the act by BORN-sized amounts (SPLIT).

Any of these three, read on lived data from her own act, would tell the two apart. That is a later measurement and the operator's decision, not this round's.

---

## 8. Expressivity, inductive bias, learning, stability, cost, failure modes

**What it represents.** On any learned coordinate system, the act is π_hab·e^{−Λ/α} in rate form, with Λ the Choquet-type integral of the gate field. It carries:
- arbitrary learned interaction of order ≤ r, exact when ≤ r needs are open;
- exact zeros for closed coordinates (IS-9);
- invariance of the act to how finely the learner has resolved her needs at the moment it resolves them.

**Inductive bias, and why it fits an internal state.**
- Her representation of needs grows with her life (people, topics, episodes; K14). An operation whose output depended on that representation's granularity would make her act change when she learns a distinction, not when the world changes.
- GROW makes granularity invisible at the move and lets the world's differences enter continuously as the children's deficits diverge.
- The price is DD3's: need's present effect is ordinal in the gates and cardinal in q (SMOOTH). Now this is a consequence of growth, not a stated preference (CCDD3 §4.4).

**How it learns.**
- The read and the act law have no parameters beyond α.
- Learned: q (the tower, need-free), v_k (GATE), λ_hab (counting-process likelihood on the lived record), and the coordinate system (commit grammar).
- Constrained by this design: refinement copies v and splits ω; merges only at ties or when closed; units restored only when closed; residual blocks for new sets start at CENTRE.

**Stability.**
- The read is nonexpansive in q in the sup norm.
- The act is a Gibbs tilt whose log-ratio is Lipschitz in Λ with constant 1/α.
- Grammar moves change the act by 0 at the move. After it, the change is Lipschitz in the children's gate gap.
- The tower's contraction (DC3 STAB″) is unchanged: new blocks are averagers.

**Cost.** §7.5. Per refinement, O(Σ_{s≤r}C(n, s − 1)) new blocks.

**Failure modes.**
1. **A coordinate that never closes** keeps its share unit permanently (UNIT). Its cost is then measured in its ancestor's currency. Visible as a row: ω_k ≠ declared unit, with time since last closure.
2. **Learner-driven refinement churn.** Refining and merging repeatedly is act-neutral but costs residual blocks. The commit's grammar prices moves on residuals (DC3), which bounds churn by fit, not by need.
3. **Deficits that never diverge.** Refined children with identical deficits forever are pure cost. The grammar's merge-at-tie removes them.
4. **(NP) violated by implementation,** for example a coordinate index leaking into the read. Then GROW's argument fails silently. Typing: the read's inputs are (q, μ) only.
5. **Order r too low where many needs are open:** bias μ_(r+1)·‖Δ_{>r}‖₁ and gain L(n, r), both visible as reads.
6. **A habit given as scores** rather than a measure: the act fails (A3), and a duplicated act coordinate doubles her tendency to it. Typing: π_hab is a measure.

---

## 9. Against existing operations, in the original

| Operation | Under refinement of its index set | What this design does that it cannot | What it does that this does not |
|---|---|---|---|
| **Softmax attention** (Vaswani et al. 2017); Luce's rule | Duplicating a key doubles its mass (Debreu's red bus; the item-normalisation failure). Attention over *coalitions*, with keys indexed by sets and values q(S), fails (Mg) and (D), not (CL) by necessity (CCDD2 §4.4) | a read consistent under refinement of what it aggregates over, with exact zeros; an act that splits correctly under candidate refinement | learned scores over many items; smooth |
| **ToMe's proportional attention** (Bolya et al. 2023) | adds log s to logits so that a merged token weighs as its parts would. This is ACT's (A3) for keys: the measure carried as a log-count | the same condition derived as necessary, and its counterpart on the other side (levels copy) | a cheap repair inside a trained network |
| **Linear attention** (Katharopoulos et al. 2020) | additive, so consistent under splitting values with weights | interaction between sources (ELECTORATE), with a refinement-consistent weight | linear-time recurrence |
| **S4, Mamba** (Gu et al. 2022; Gu and Dao 2023) | parameters in continuous time with a discretisation step, so tick-invariant by construction for memory | TI applied to the act: HOLD as the unique limit of the per-tick law; tempo bounds | long memory at fixed cost |
| **Fast weights, delta rule** (Schmidhuber 1992; Schlag et al. 2021) | outer-product slots, no index-set consistency | exact zeros, set-lattice interaction, refinement invariance | online associative storage |
| **Memory networks, NTM** (Weston et al. 2015; Graves et al. 2014) | softmax addressing: duplicated slots double their mass | as for softmax | content and location addressing |
| **Hopfield networks** (Ramsauer et al. 2021) | log-sum-exp over stored patterns: duplicating a pattern raises its weight by log 2 | as for softmax; a potential-only act with cycle invariance (RATE (i)) | exponential capacity |
| **Predictive coding, active inference** (Friston 2010) | policy posterior σ(−γG + log E) has ACT's form with habit E. A count-based E splits under refinement; E as logits does not. Precision γ is a common scale (INFO admits it). Policies are redrawn per epoch, which fails TI | refinement-consistent need aggregation (EFE preferences are log-probabilities over outcomes, additive or product); TI and its tempo bounds | one variational objective |
| **Net2Net** (Chen, Goodfellow and Shlens 2016) | function-preserving widening: replicate units, adjust the next layer for the replication | the same move used to *select* an aggregation rule, not only to initialise a wider network | general architecture growth |
| **Belief functions under refining** (Shafer 1976); Denœux's cautious rule (2008) | refinings of frames; an idempotent combination for non-distinct sources | a cardinal set function read at participation levels, inside a control law | combination of evidence |
| **Shore–Johnson, Csiszár; KL control** (Todorov 2009) | minimum relative entropy forced by consistency axioms; the Gibbs tilt | a choice-theoretic route (Luce + candidate splitting + composition), and its rate form under TI | general constraint sets |
| **Multi-objective RL** (Roijers et al. 2013) | scalarisations over a fixed set of objectives | a growing set of objectives with an act that is invariant at each refinement | Pareto-front methods |

---

## 10. Constants

| Constant | Kind | Argument |
|---|---|---|
| min as coalition weight | structural, **derived** (GROW, or DERIVE given (CL)) | no tuning |
| gate copying, unit splitting at refinement | structural, **derived** (GROW (a), (b)) | forced by (R) and a bounded cumulant |
| how ω_{k′} : ω_{k″} is divided | structural choice: equal halves | any division satisfies (R), and UNIT restores the declared unit at first closure, so the division matters only transiently. Equal halves is the symmetric choice and names nothing |
| declared per-coordinate unit of a family | structural (the line's: 1 per declared need) | INFO: comparability must be structural |
| merge only at ties or when closed; units restored only when closed | structural, derived (MERGE, UNIT) | the only moves that satisfy (R) |
| α | the line's | ACT's one free constant |
| r (interaction order) | hyperparameter of learning (cost) | TRUNC states its price; exact whenever ≤ r needs are open |
| habit as a measure | structural, derived (ACT (A3)) | otherwise the red-bus failure |
| TI's discretisation Δt | structural: discretisation only | RATE: the limit does not depend on it |

No hand-set table is added. No learned parameter is added.

---

## 11. The join count

- **Write rules: 0 added.** Refinement, extension, merge, prune and unit restoration are moves of the commit's existing grammar (rule 2). The act is rule 1's tick, unchanged.
- **Kinds of state: 0 added.** ω_k is a structural field of a coordinate's block (kind 1). New residual blocks are blocks of kind 1. The store is untouched.
- **Exceptions:** none added, none removed.

**The join stays at 2 write rules and 2 kinds of state.** DE6 is a special case of every round-DE design that keeps the read and the act. It gives DE1's normal form the reason for (OPEN) and for (ACT)/HOLD. It gives DE3's tempo statement its derivation. It types DE2's need blocks: units are a measure, gates a level.

---

## 12. Operator switches: where the operation leaves room (nothing decided)

- **`hostile.binds`, L27, `protest.valued`, `seek.forecast`, `own.time`** act through q, through which forecast pieces exist, or through whether the act runs. GROW and ACT read whatever q and habit result. As DD3 noted, `hostile.binds`'s graded content is a comparability choice between two cost terms. INFO (§6) adds that such a choice is structural (a unit), never a learned per-need scale.
- **`bond.any`.** Whether a need family over people is one coordinate or many is the learner's resolution. GROW makes that resolution invisible to the act at the moment it changes. The switch's content therefore lies in q and the gates, not in the read or the grammar.
- **`detach`, `letgo.operator`, `mourn.drains`, `ache.ages`.** Pruning or merging an *open* coordinate is not act-preserving (MERGE). It would be a change of her, not of bookkeeping, so the grammar never does it. Whether such a change ever occurs belongs to how gates and q evolve, and to the switches. Nothing here decides it.

---

## 13. Equation checks (in /tmp/claude-0/de6/; no simulation, no partner, no gate, no benchmark)

| # | What | Result |
|---|---|---|
| G1 | refinement at a tie, arbitrary one-child values: Lovász vs product | 0.574059 = 0.574059; product 0.2301 → −1.1778 |
| G2 | either-acts merge pullback, merged gate max | equal to 10⁻¹⁶ |
| G3 | both-acts merge pullback, merged gate min | equal to 10⁻¹⁶ |
| G4 | μ′/μ for GATE children, v′ = v and v′ = v − log 2, at c = 0.01, 1, 10 | 1, 1, 1; 0.501, 0.623, 0.993 (not constant) |
| G5 | L(m, r), explicit coefficients vs formula | 5, 9, 31, 49, 111 both ways |
| G6 | truncation error at r = 2 vs bound; exactness with two needs open | 0.078 ≤ 1.805; 0.0 |
| G7 | BORN on a random six-act soft problem | −0.340 ≤ 0 |
| G8′ | a read failing (H) only: unanimity game, constant, nonlinearity | 0.4 = min; 2.0; −0.057 |
| G9 | stationary flux / E_p r_hab, 2000 random reversible habits | max 0.989 ≤ 1 |
| G10 | per-tick Gibbs with held kernel vs HOLD rate | 0.033 at Δt = 10⁻², 0.00034 at 10⁻⁴ |
| G11 | candidate split under ACT | others and pair total unchanged (0.2704, 0.5087, 0.2209) |

(G8, a variance read, was a false start: it moves unanimity weights, so it fails (Mg). It is replaced by G8′.)

---

## 14. Summary for the critics

- **Core.** On a learned, growing set of need coordinates, a refinement must leave the act unchanged, whatever the tower learns about the new one-child lives. Under (H), (N), (P), (Mg) and no-provenance, this forces children to copy the parent's gate (and v), to split its cost unit, and to act together at ties. With monotonicity, the read is min: **(CL) is a theorem (GROW)**. Extension at gate 0 selects nothing. Merges are act-preserving only at ties or when closed. Units re-normalise free while closed. The projective limit is the read as a Choquet-type integral of a gate field over a learned space (K14).
- **The product read** is refinement-consistent only where refinement creates no interaction (SPLIT). The tower always creates some: BORN, a non-positive order-2 piece equal to the value's curvature in the cost unit.
- **The act.** Luce + need only through the read + candidate splitting + composition + monotonicity force π_hab·e^{−Λ/α}, with α the one exchange rate and the habit a measure (ACT). Tick-invariance forces HOLD (RATE), with the corrected tempo as a theorem:
  - the bout product is invariant;
  - flux ≤ E_p r_hab;
  - a cost that no occupant changes never changes tempo.
- **INFO** becomes a typing:
  - output-preserving reparametrisations and per-need origins are admissible;
  - per-need scales are admissible only as v_k;
  - per-tick invariance gives a dictator.
- **Order-r interaction:** exact when ≤ r needs are open; bias ≤ μ_(r+1)·‖Δ_{>r}‖₁; noise gain L(n, r) = O(n^r) on that share; refinement adds residual blocks that gain weight only as children diverge.
- **Credits** as the critics named them: Nelsen; Klement–Mesiar–Pap; Shafer (commonality, refinings); Molchanov; Denœux; Dalton; Tideman as an analogy and for candidates; Hammond and Weymark for (H); May's non-strict part for (M); Owen and Grabisch–Marichal–Roubens; Debreu; Keeney–Raiffa; MORL; PopArt. Added: Yellott, Shore–Johnson, Csiszár, Net2Net, ToMe.
- **Count:** 0 rules and 0 kinds added. The join stays at 2 and 2.
