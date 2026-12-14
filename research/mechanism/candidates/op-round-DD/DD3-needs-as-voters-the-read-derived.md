# DD3: Needs as voters: the present read derived, not chosen. The act's present read of need is treated as a collective decision. The electorate is not the needs. It is the lives she could be living, one for each set of needs that act, and every learned quantity the act consumes is a set function q over those lives. Five axioms, each from social choice, single out the line's Lovász read Λ_μ[q] = Σ_S Δ_S q · min_{k∈S} μ_k:
- **(H) Harsanyi linearity:** the read commutes with expectation over her need-free model;
- **(P) lives, not hybrids:** the read is a lottery over lives;
- **(Mg) a lone need at its gate;**
- **(PR) May's positive responsiveness**, for coalition weights;
- **(CL) Tideman's independence of clones:** splitting a need into two identical coordinates changes nothing.

A second route, with no probability in it, is Couceiro and Marichal's 2011 functional-equation theorem: comonotone (or horizontally min-) additivity plus agreement on crisp gates plus a weak regularity condition. **IS-9's exact zero is not an axiom anywhere.** It is a theorem of (P) + (Mg), and on its own it selects nothing. Four impossibilities follow:
- **Arrow over needs:** any per-need private scale of cost gives one need the whole act.
- **FADE:** no read is both independent across needs and clone-proof.
- **SMOOTH:** no read meeting the axioms is differentiable in the gates and also carries any interaction.
- **Needs cannot be the voters:** a rule fed only per-need costs cannot express interaction.

On learned interaction: Grabisch's Shapley interaction index of q is the mean kink of the read across the tie plane μ_i = μ_j, and the Shapley value is the read's gradient averaged over gate orders. Interaction reaches the act only through *which need is more open*. Adds 0 write rules and 0 kinds of state: the join stays at **2 write rules, 2 kinds of state**.

Designer DD3, round DD (a widening round; full pace), 2026-12-14. Slot (00-brief.md, DD3 row; new field: social choice and aggregation theory): *Needs as voters. Characterise the act's present read by axioms: IS-9's exact zero as a dummy-voter axiom, continuity, comonotone additivity, interaction indices (Shapley, Grabisch). Say which aggregators satisfy which, so the read is derived, not chosen; state what an impossibility result forbids. What the derivation says about learned interaction between needs.*

**Read (binding).** Round DD's 00-brief.md in full; problem-core-operation.md; report.md: the summary after round DC, Report 105 and Report 104; DB1 §2.2 (LOV); DC1 §3.4 (LOV, CURV, COMONO); DA2 §3.3 (COUPLE); critic-CCDB1 §§1–2 (the read re-derived, m2); critic-CCDB2 §1.1 (Schmeidler's CEU reading, the comonotone limit); critic-CCDC2 §10 (this slot's origin).

**Record search (ripgrep over research/, this session).** No hits for: Marichal, Couceiro, Sugeno integral, Tideman, clone independence, fuzzy coalition, Tsurumi, leximin, Banzhaf, d'Aspremont–Gevers (one listing only), Harsanyi 1955 (Harsanyi appears only as dividends, 1963, and types, 1967–68), or any statement that need costs must share a unit. **Already in the record, and credited where used:**
- Shapley shares and Möbius dividends as reads (DA2 Clause NT, DB2, CY3);
- Grabisch–Roubens 1999 interaction indices, named by CCY2 as a credit for CY3's ledgers;
- Schmeidler 1989 CEU and Quiggin's rank-dependent utility (CCDB2, DC1 CURV(b));
- Owen's multilinear extension (DC1 COMONO(c));
- DA2's Prop. COUPLE: min as the unique coupling under which visibility is a semiring homomorphism of PosBool[X]. COUPLE also says IS-9 does not choose among couplings.

**Sources checked this session (web; text read where marked):**
- Couceiro, M. and Marichal, J.-L. (2011), Axiomatizations of Lovász extensions of pseudo-Boolean functions, *Fuzzy Sets and Systems* 181: 28–38 (arXiv 1007.0714). **Text of pp. 1–8 read:** definitions (5)–(7), Theorems 3, 5 and 6, Remark 3.
- d'Aspremont, C. and Gevers, L. (1977), Equity and the informational basis of collective choice, *Review of Economic Studies* 44: 199–209. **Text of pp. 1–10 read:** the invariance axioms ON, CO, CN, CC, IUM and IOU; Theorems 1–7; SE, XE and IN; the Arrow reading on p. 7.
- Marichal, J.-L. (2000), An axiomatic approach of the discrete Choquet integral as a tool to aggregate interacting criteria, *IEEE Trans. Fuzzy Systems* 8: 800–807. **Text of the author's version read, pp. 3–9:** Theorem 2.1 (linear in the measure, nondecreasing, stable under r·x + s, properly weighted); the Shapley and interaction indices in Möbius form; Grabisch–Marichal–Roubens' integral form of I(v, S).
- Checked by record and abstract only: Schmeidler, D. (1986), Integral representation without additivity, *Proc. AMS* 97: 255–261; May, K. O. (1952), A set of independent necessary and sufficient conditions for simple majority decision, *Econometrica* 20: 680–684; Grabisch, M. and Roubens, M. (1999), An axiomatic approach to the concept of interaction among players in cooperative games, *Int. J. Game Theory* 28: 547–565; Tsurumi, M., Tanino, T. and Inuiguchi, M. (2001), A Shapley function on a class of cooperative fuzzy games, *EJOR* 129: 596–618 (fuzzy games in Choquet form).
- Prior reading, not re-checked: Arrow 1951/1963; Harsanyi 1955 (*JPE* 63: 309–321); Shapley 1953; Owen 1972; Aubin 1981 (fuzzy coalitions, multilinear); Tideman 1987 (independence of clones); Sen 1970/1977; Gevers 1979; Roberts 1980; Blackorby, Donaldson and Weymark 1984; Weymark 1981 (generalised Gini); Yager 1988 (OWA); Murofushi and Soneda 1993; Grabisch 1997; Lovász 1983; Choquet 1954; Luce 1959.

Nothing was downloaded beyond the web tool's own page cache. Equation checks only, in /tmp/claude-0/dd3/ (§13).

---

## 0. What is new against the line, said first

The line already *has* the read (DB1, DB2, DC1). It credits Choquet, Lovász, Grabisch, Schmeidler 1989 and Owen, and DA2's COUPLE argues for min from provenance. Six things are new here.

1. **A derivation from axioms with social-choice meaning (Theorem DERIVE, §3).**
   - **Route A, the lives as voters:**
     - (H) Harsanyi's aggregation theorem gives linearity in q. Its reason is the line's own: q is an expectation under the need-free model, and the read must not depend on whether that expectation is taken before or after aggregation.
     - (P) makes the read a lottery over lives.
     - (Mg) calibrates the gate.
     - (PR) is May's positive responsiveness, placed on coalition weights.
     - (CL) is Tideman's independence of clones, for need coordinates.
     - Together these force w_S(μ) = min_{k∈S} μ_k.
   - **Route B (Couceiro–Marichal Theorem 6)** gives the same read per fixed q from a functional equation. It assumes no linearity in q and no probability.
   - **Against Marichal 2000:** his theorem uses stability under r·x + s for all real s. That fits criteria on an interval scale. Gates are anchored at 0 (closed) and 1, so shifting all gates by s has no meaning for her. (CL) + (PR) + (P) is the replacement suited to a ratio scale with a meaningful zero.
   - **Against COUPLE:** COUPLE's idempotence (x ∧ x = x) is the algebraic core of (CL), and I say so. What is new is the cardinal statement for any real set function, with monotone responsiveness in place of the lattice-homomorphism condition, and a second route with no draw at all.
2. **IS-9 is a theorem here, not an axiom (Prop. DUMMY, §4).** Under (P) + (Mg) a closed need's weight is bounded by Fréchet, P(L ⊇ S) ≤ μ_j = 0. The "dummy-voter axiom" the slot asks for therefore holds automatically, and it is non-selective: it holds for the product, Łukasiewicz, min and Sugeno reads alike. Dropping (P) gives the max read, which satisfies every other axiom and **breaks IS-9**. So the exact zero comes from "a mixture of lives, never a hybrid", not from a dummy clause. DA2(c) said the coupling-level version of this; the aggregator-level version, and its source in (P), are new.
3. **The informational basis (Prop. INFO, §6.1).** With needs as voters and costs per need, d'Aspremont–Gevers' theorems apply to the act's ranking:
   - **Per-need private scale** (CN, equivalently IUM by their Theorem 1): one need dictates (Arrow).
   - **Common scale with individual origins** (IOU): gate-weighted utilitarianism, the join's additive tilt Σ_k μ_k Q_k, now *derived*.
   - **Level-only comparability** (CO) with separability: leximin or leximax, rule by the least or the most favoured rank.

   The line's common cost unit is therefore a necessity, not a convenience. **A learner that normalises each need's cost by its own scale either makes the act's ranking menu-dependent (it breaks IR) or makes one need a dictator.** This constraint is not stated in the record.
4. **Interaction lives on the tie planes (Prop. KINK, §7).**
   - The jump of ∂Λ/∂μ_i across μ_i = μ_j is the marginal interaction Δ_ij q(T), where T is the set of needs more open than both.
   - Grabisch's (Owen's) Shapley interaction index is that jump averaged over random orders of the other needs.
   - The Shapley value is ∂Λ/∂μ_k averaged over random gate orders.

   Grabisch–Marichal–Roubens give an integral (finite-difference) form. I have not found the kink form stated; it is two lines from the chain form.
5. **Two impossibilities about the read's shape (§6.2–6.3).**
   - **FADE:** stochastic independence across needs and clone-proofness are incompatible at any interior gate.
   - **SMOOTH:** under the axioms the read is C¹ in the gates iff q is modular. So "differentiable in need" and "needs interact" cannot both hold.

   COMONO(b) (DC1) stated the min-only limit as a capability given up. SMOOTH says why no axiom-respecting repair exists, and FADE says what the only escape costs.
6. **A typing consequence for learning (§7.4).** Because the read is linear in q with weight min μ_S on dividend S, fitting q *through* the read would weight each datum by the present gates. That breaks the line's clause ("need is never a weight on a site"). In social-choice words: the voters' preferences are formed before the vote, never by it. The record has the clause. Its derivation from (H), and the identification of which learners it binds (any block learned through the read, e.g. stakes; CCDB2 m2), are new.

What is **not** new: the read itself, its forms, its zero, its convexity iff q is submodular, its CEU reading, its comonotone limit and its cost. All are the line's, credited in §9.

---

## 1. The operation, defined once

DD3 adds no part. It derives the one need-dependent present read the join already uses and types what it may touch. The operation is stated here so that the derivation has an object.

**Objects.**
- O_t: the needs open at tick t, with n = |O_t|.
- μ_t ∈ [0, 1]^{O_t}: the present gates, as the join computes them (DC1 GATE), μ_k = 1 − exp(−c_k(x^•)·e^{v_k}).
- 𝒰: the candidate acts.
- For each u ∈ 𝒰, a set function q_u : 2^{O_t} → ℝ, with q_u(S) = Q_S(x_t, u): the need-free forecast with alive set S (DB3/DC3's tower pieces; any set function the join reads in present form is admissible, per DB1 §2.2's table).
- Reader-relative form (DB2, DC1): a reader with label R evaluates at the gate vector μ^R = (1 on R, μ elsewhere).

**Forward map (READ).** Sort the gates, μ_(1) ≥ … ≥ μ_(n), and set μ_(0) = 1 and μ_(n+1) = 0. Let S_i be the set of the i most open needs. Then

  Λ_μ[q] = Σ_{i=0}^{n} (μ_(i) − μ_(i+1)) · q(S_i) = Σ_{S⊆O_t} Δ_S q · min_{k∈S} μ_k = E_U[q({k : μ_k ≥ U})],  U ~ Unif[0, 1].   (READ)

**The act (unchanged from the join).** π_t(u) ∝ π_hab(u | x_t) · exp(−Λ_{μ_t}[q_u]/α).

**Over time.** The read holds no state. Composition over ticks runs through what the act does and through the learners of q. Over a life the chain (S_0 ⊂ … ⊂ S_n) is piecewise constant: it changes only when two gates cross, and those crossings are where interaction acts (§7).

**Learning.**
- The read has no parameters.
- q is learned need-free by the join's learners (the tower on her need-free model, at weight 1 on the lived record).
- **No gradient passes through Λ into q** (§7.4).
- Reads that are never inputs to any step (Clause NT): the Shapley values φ_k(q_u) and the interaction indices I_q(S) at the present state, as diagnostics of what she has learned.

**Cost.** One sort of n gates, then n + 1 evaluations of q_u per candidate act (DB1 LOV(d)).

---

## 2. The axioms, each with its social-choice source and its meaning for her

F : ℝ^{2^{O}} × [0, 1]^{O} → ℝ is any read of a set function q at gates μ. Write u_S(T) = 1[T ⊇ S] for the unanimity game on S, and w_S(μ) := F(u_S, μ) for the weight the read gives coalition S.

| Axiom | Statement | Source | Meaning for her |
|---|---|---|---|
| **(H)** linear in the lives' values | F(a·q + b·q′, μ) = a·F(q, μ) + b·F(q′, μ) | Harsanyi 1955: if every individual and society are expected-utility and Pareto indifference holds, social utility is affine in individual utilities. Marichal 2000's "linear w.r.t. the measure" | q_u(S) is an expectation under her need-free model. Without (H), the act would differ according to whether uncertainty over that model is averaged before or after the read, so the read would depend on how a learner represents its own uncertainty |
| **(N)** constants | F(c·1, μ) = c | normalisation | a cost that does not depend on which needs act is read as itself |
| **(P)** lives, not hybrids | q ≥ 0 ⇒ F(q, μ) ≥ 0 | weak Pareto over lives | the read is a lottery over the lives she could be living (DB1 LOV(c)), never an extrapolation beyond them |
| **(Mg)** a lone need at its gate | w_{k}(μ) = μ_k | Marichal's "properly weighted"; the join's ROLL | the gate *is* the weight with which a need's stand-alone term reaches the act. This defines what a gate means |
| **(PR)** responsiveness | w_S(μ) is nondecreasing in μ_k for each k ∈ S | May 1952 (positive responsiveness, non-strict form) | a member opening further never lowers its coalition's weight |
| **(CL)** clones | if μ_i = μ_j with i, j ∈ S, then w_S(μ) = w_{S∖j}(μ) | Tideman 1987 (independence of clones); the idempotence x ∧ x = x of COUPLE | duplicating a need coordinate at the same gate changes nothing. The read does not depend on the granularity at which a regulated variable is split into needs |
| (B) crisp agreement | F(q, 1_A) = q(A) | Marichal's properly weighted; Couceiro–Marichal's extension property | with gates exactly 0 or 1, the read is the life with exactly those needs |
| (CA) comonotone additivity | F(q, μ + μ′) − F(q, 0) = [F(q, μ) − F(q, 0)] + [F(q, μ′) − F(q, 0)] when μ and μ′ order the needs alike | Schmeidler 1986; Couceiro–Marichal (5) | profiles that agree on which need is more open add |
| (HMA) horizontal min-additivity | f(μ) = f(μ ∧ c) + f(μ − μ ∧ c), with f = F(q, ·) − q(∅) | Šipoš; Benvenuti et al.; Couceiro–Marichal (6) | openness acts in layers: the part of every gate below level c and the part above c are read separately |
| (D) dummy at zero | μ_j = 0 ⇒ F(q, μ) does not depend on q's values on sets containing j | IS-9; Sen's "unconcerned individuals" (d'Aspremont–Gevers SE) | a closed need is no voter |
| (E) equivariance | relabelling needs in both q and μ leaves F unchanged | May's anonymity, at the level of the rule | the rule names no need. This is not anonymity of q: needs differ in q, which is learned |

---

## 3. Theorem DERIVE

**Theorem DERIVE (route A: the lives as voters).** Let F satisfy (H), (N), (P), (Mg), (PR) and (CL) for every q and every μ ∈ [0, 1]^O. Then:
- F(q, μ) = Λ_μ[q] for all q and μ;
- the lottery over lives is the comonotone law L = {k : μ_k ≥ U};
- F satisfies (B), (D), (E), (CA) and (HMA).

The axioms are independent: dropping any one admits another read (§5).

*Proof.*
1. By (H) and finite dimension, F(q, μ) = Σ_A π_μ(A) q(A) for some weights π_μ. By (P) the weights are ≥ 0, and by (N) they sum to 1. So π_μ is a probability on 2^O, the law of a random set L of "needs that act".
2. Möbius-expand q = Σ_S Δ_S q · u_S. Then F(q, μ) = Σ_S Δ_S q · P(L ⊇ S), so w_S(μ) = P(L ⊇ S).
3. By (Mg), P(k ∈ L) = μ_k. By Fréchet, w_S(μ) ≤ min_{k∈S} μ_k.
4. Lower bound: let a = min_{k∈S} μ_k, and let μ′ lower every member of S to a, leaving the others unchanged. By (PR), w_S(μ) ≥ w_S(μ′). Under μ′ all members of S are clones at level a, so applying (CL) |S| − 1 times gives w_S(μ′) = w_{k}(μ′) = a by (Mg). Hence w_S(μ) = min_{k∈S} μ_k.
5. The upper set function S ↦ P(L ⊇ S) determines a law on 2^O uniquely, by Möbius inversion. Here it is the comonotone law, so F = Σ_S Δ_S q · min_S μ = Λ_μ[q].
6. (B): min over S of 1_A is 1[S ⊆ A], so F(q, 1_A) = Σ_{S⊆A} Δ_S q = q(A).
7. (D): min = 0 on every S ∋ j.
8. (E): min is symmetric.
9. (CA) and (HMA): Couceiro–Marichal Theorem 5 and (2). ∎

**Theorem DERIVE (route B: no lives, no linearity).** Fix q, put f(μ) = F(q, μ) on I^n with I = [0, 1], and f_0 = f − f(0). Suppose:
- (i) f_0 is comonotonically additive, or horizontally min-additive;
- (ii) each diagonal section δ_{f_0}^A(x) = f_0(x·1_A) is continuous at one point, or monotone, or bounded on one side on a set of positive measure;
- (B).

Then f is the Lovász extension of q, that is, f = Λ_·[q]. If, in addition, q is nondecreasing, f is the Choquet integral of μ with respect to the capacity q − q(∅).

*Proof.* Couceiro–Marichal Theorem 6 (text read; their I satisfies [0, 1] ⊆ I ⊆ ℝ₊) gives f as the Lovász extension of the pseudo-Boolean function f|_{{0,1}^n}, which (B) identifies with q. The Choquet case is their Remark 3(b), or Schmeidler 1986 (a monotone, comonotone-additive functional is a Choquet integral). ∎

**How the two routes meet.** Under (H), (N), (P) and (Mg), the pair (PR) + (CL) holds iff every w_S is comonotone-additive and regular, because route B applied to q = u_S forces w_S = min. So the probabilistic axioms and the functional equation describe one read.

**What (HMA) says about her, plainly.** Cut her gate profile at any level c. Whatever lies above c (which needs are more open than c, and by how much) does not change how the part below c is read. Openness acts as stacked layers, and each layer is the set of needs open at least that much. This is the content of "one uniform per tick" (DA2), now written as an equation about the read rather than a draw.

**Against Marichal 2000.** His Theorem 2.1 characterises the Choquet integral by:
- linearity in the measure (our H);
- nondecreasing in each argument;
- stability under x ↦ r·x + s for r > 0 and every real s;
- properly weighted (our B).

On a unanimity game, stability with s = a and r = b − a gives w(a, b) = a + (b − a)·w(0, 1) = a for a ≤ b, so min follows at once. That needs gates that can be shifted by any s while 0 keeps no special meaning. For her, gate 0 is *closed*, a fixed point that IS-9 makes absolute, and the domain is [0, 1]. DERIVE needs only (CL) on the diagonal, (PR) and (P). Those make sense for a ratio-like scale anchored at 0, and they are weaker than translation stability (translation stability implies CL).

---

## 4. Prop. DUMMY: IS-9 is implied, and it selects nothing

**(a) Implied.** Under (H), (N), (P) and (Mg): μ_j = 0 ⇒ w_S(μ) = P(L ⊇ S) ≤ P(j ∈ L) = 0 for every S ∋ j. So (D) holds for *every* read in the class, before (PR) or (CL) are used.

**(b) Non-selective.** Every grounded copula C gives a read w_S = C(μ_S) satisfying (H), (N), (P), (Mg), (PR) and (D):
- the product (Owen's multilinear extension);
- Łukasiewicz, w_ij = max(μ_i + μ_j − 1, 0), for pairs;
- min.

Outside the class, the Sugeno integral (§5) also satisfies (D). So the slot's "dummy-voter axiom" is necessary but leaves the copula free. It is (CL) that chooses.

**(c) Where the zero really comes from.** Drop (P) and keep the rest. The disjunctive weight w_S = max_{k∈S} μ_k satisfies (H), (N), (Mg), (PR) and (CL): at equal gates max = min. It gives a pair with one closed member the full weight of the open one. So **IS-9 per path is a consequence of reading a lottery over lives, never a hybrid**. This is the content of DB1 LOV(c) seen from the other side. A future design that relaxes (P), for example by letting signed learned weights mix lives (an "extrapolating" read), loses IS-9 even if it keeps every other axiom.

**(d) Two senses of "dummy".** In cooperative games a dummy (null) player j has q(S ∪ j) = q(S) + q(j) (or q(S ∪ j) = q(S)). That is a property of q, and Grabisch–Roubens' interaction axioms use it. IS-9 is a property of μ: a zero gate. The read respects both:
- if j is null in q, Λ does not depend on μ_j;
- if μ_j = 0, Λ does not depend on q's values on sets that contain j.

---

## 5. Which aggregators satisfy which axioms

Each row is one read of q at μ, written through its coalition weight w_S where it is linear in q. Columns: ✓ holds, ✗ fails, – not applicable.

| Read | w_S or form | H | P | Mg | PR | CL | D (IS-9) | CA/HMA | C¹ in μ | fades with n |
|---|---|---|---|---|---|---|---|---|---|---|
| **Lovász / Choquet (the join)** | min_S μ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | only if q is modular | no |
| multilinear (Owen 1972; Aubin's fuzzy games; CZ3's VIS) | Π_S μ | ✓ | ✓ | ✓ | ✓ | ✗ (c² ≠ c) | ✓ | ✗ | ✓ | yes (0.125 against 0.5 at three needs at ½) |
| Łukasiewicz (pairs) | max(Σ_S μ − \|S\| + 1, 0) | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | ✗ | piecewise | yes, to zero |
| disjunctive | max_S μ | ✓ | ✗ | ✓ | ✓ | ✓ | **✗** | ✗ | piecewise | no |
| geometric-mean coalition | (Π_S μ)^{1/\|S\|} | ✓ | ✗ (exceeds Fréchet) | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ off the faces | no |
| weighted sum (additive q only) | Σ_k μ_k q_k | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – (no interaction) |
| OWA (Yager) | Choquet with symmetric q | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | no; **but requires q to depend only on \|S\|**, so needs cannot differ |
| Sugeno integral | max_i min(μ_(i), q(S_i)) | ✗ (ordinal) | ✓ | – | ✓ | ✓ | ✓ for q ≥ 0 | comonotone maxitive and minitive | ✗ | no |
| softmax attention over lives | exp(s_A)/Σ exp(s_·) | ✓ | ✓ | ✗ | – | ✗ | **✗** (never exactly 0) | ✗ | ✓ | – |
| leximin over needs | lexical rule by the least favoured rank | ✗ | – | – | – | – | ✓ | – | ✗ | – |

**Independence of DERIVE's axioms**, shown by the table:
- dropping (CL) admits the multilinear read;
- dropping (P) admits the disjunctive read;
- dropping (Mg) admits min_S g(μ) for any increasing bijection g of [0, 1];
- dropping (PR) admits, for pairs, w_ij(a, b) = a if a = b and max(a + b − 1, 0) otherwise (it meets Fréchet and the diagonal, and is not monotone);
- dropping (H) admits the Sugeno integral, or any nonlinear functional of the chain values.

**Fuzzy-coalition games.** (READ) is exactly a cooperative game q extended to fuzzy coalitions (participation levels μ) in *Choquet form* (Tsurumi, Tanino and Inuiguchi 2001). The multilinear row is Aubin's and Owen's form. Needs participating in a coalition at their gate levels is that literature's object. The line's choice between the two forms is therefore a known fork in fuzzy cooperative game theory, and (CL) is what decides it.

---

## 6. What the impossibility results forbid

### 6.1 Prop. INFO: needs as voters, and the unit of their costs

**The setting.** Take additive q for now: q_u(S) = q_u(∅) + Σ_{k∈S} Q_k(u). Then each open need is a voter with a cost function Q_k over acts. The act's ranking of acts is a social welfare functional over the needs' costs. Assume:
- at least three candidate acts;
- unrestricted domain: any cost profile can be learned;
- (IR) binary independence: the ranking of u against u′ depends only on (Q_k(u), Q_k(u′))_k. Any read that scores each act on its own q_u meets this, and the join's does;
- (SP) strong Pareto among needs with positive gates.

By d'Aspremont–Gevers (text read):
- **(a) Private scales give a dictator.** If the act's ranking is invariant to a separate positive affine change of each need's cost (CN), or even to a separate change of scale with a common origin (IUM, equivalent by their Theorem 1), then one need decides every strict ranking. This is Arrow's theorem read on cardinal non-comparable information (their p. 7).
- **(b) A common scale gives the gate-weighted sum.** With a common scale and individual origins (IOU) and anonymity, the rule is utilitarian (their Theorem 3, after Milnor). Without anonymity, and with continuity, it is weighted utilitarian (Gevers 1979; Blackorby–Donaldson–Weymark 1984; prior reading). (Mg) then fixes the weights as the gates: Σ_k μ_k Q_k(u), the join's tilt (ROLL). **The line's additive tilt is derived, given a common unit.**
- **(c) Level-only comparability gives a rank dictator.** With comparable levels but no comparable gains (CO), separability over unconcerned needs (SE) and anonymity, the rule is leximin or leximax (their Theorems 4–7): the least or the most favoured non-indifferent rank decides lexically.

**What (a) forbids.** The record's needs have innate costs c_k in declared per-need metrics (DC1 C2), turned into one currency by the tower's KL price α. That currency is a structural comparability choice. The theorem says it cannot be given up without a dictator. Two families of learners are therefore excluded:
- **Per-need scale normalisation applied to costs before the read** (a running per-need standardisation, a per-need adaptive return scale). Normalising over the current menu of acts breaks (IR): the ranking of two acts then depends on the others, so a menu effect is built in. Normalising each need's cost so the ranking becomes invariant to its scale is (a).
- **Ordinal heads per need** (each need ranks acts, and the rankings are combined): Arrow, with the same verdict.

A learned per-need *weight* is admissible only as a parameter of the gate (v_k in GATE), where it is a weight, not an invariance, and IS-9 keeps it silent when the need is closed.

**What (c) says, neutrally.** A rule that knows only which need is worse off, and not by how much, can only let one rank dictate. Rule by the most deprived need, or by the least, is the only ordinal answer. If such switching is ever to *emerge* in her (a possible consequence, marked as illustration only, nothing named), it must come from learned q, steep where one need dominates, read by (READ). It must never come from a rule that discards magnitudes.

### 6.2 Prop. FADE

Under (H), (N), (P) and (Mg), suppose the read treats disjoint coalitions as independent, w_{S∪T} = w_S·w_T, and is clone-proof (CL). Then every gate is 0 or 1.

*Proof.* For a clone pair at gate c: c = w_{ij} = w_i·w_j = c², so c ∈ {0, 1}. ∎

So the multilinear read's geometric fading (DB1's ablation, DC1 COMONO(c)) is not an accident of one formula. Any read that treats needs as independent must change when a need is split into two identical coordinates.

### 6.3 Prop. SMOOTH

Under DERIVE's axioms, Λ_·[q] is C¹ on (0, 1)^O iff Δ_ij q(T) = 0 for all i, j and T ⊆ O ∖ {i, j}, that is, iff q is modular (additive). Then Λ_μ[q] = q(∅) + Σ_k μ_k (q(k) − q(∅)).

*Proof.* KINK (§7.1): the jump of ∂Λ/∂μ_i across μ_i = μ_j, with T the set of needs more open than both, is Δ_ij q(T). It vanishes for every placement of the pair iff all second differences vanish, which is modularity. ∎

**What it forbids.** No read that keeps (H), (P), (Mg), (PR) and (CL) can be differentiable in the gates while carrying any learned interaction. The two possible repairs each break an axiom:
- **Smoothing by jitter**, E_ε Λ_{μ+ε}[q], breaks (CL) by O(ε) and leaves (D) intact only if the jitter vanishes at zero gates;
- **Switching to the product** breaks (CL) and fades with the number of open needs.

Neither is proposed. Both are rows.

### 6.4 Prop. ELECTORATE

If the read sees only per-need costs (Q_k(u))_k (welfarism over needs: the consequence of IR + SP, d'Aspremont–Gevers' XNE), it cannot depend on q's interaction terms. Interaction requires coalitions as voters.

Read as a collective decision, (READ) is weighted utilitarianism *over the n + 1 nested lives of the gate chain*. Their weights (μ_(i) − μ_(i+1)) depend on the ranks of the gates, never on the ranks of the costs, so (IR) still holds for acts. This is the social-choice reason the line holds a set function rather than per-need values. It is also why rank-dependent weighting (the generalised Gini of Weymark 1981; Quiggin's RDU) appears here without the usual IR failure: the ranks belong to the gates, which are fixed at the tick, not to the acts' costs.

---

## 7. What the derivation says about learned interaction between needs

### 7.1 Prop. KINK (interaction lives on the tie planes)

Let i and j be adjacent in the gate order, and let T be the set of needs more open than both. Then:
- ∂Λ/∂μ_i = q(T ∪ i) − q(T) when μ_i > μ_j;
- ∂Λ/∂μ_i = q(T ∪ ij) − q(T ∪ j) when μ_j > μ_i.

The jump across the plane μ_i = μ_j is therefore Δ_ij q(T) = q(T ∪ ij) − q(T ∪ i) − q(T ∪ j) + q(T), the marginal interaction of i and j given T (Murofushi–Soneda; Owen).

**(a) The Shapley interaction index is the mean kink.** Let the other needs be ordered uniformly at random, and let the pair be inserted as one block at a uniform position among them. Then T has law t!(n − t − 2)!/(n − 1)!, which is exactly the Shapley interaction weight. So

  I_q(ij) = E[Δ_ij q(T)] = E[jump of ∂Λ/∂μ_i across μ_i = μ_j].

The same block insertion with |S| tied needs gives I_q(S) for any S (Grabisch 1997's weights (n − t − s)! t!/(n − s + 1)!).

**(b) The Shapley value is the averaged gradient.** For a uniform random strict order of the gates, φ_k(q) = E_σ[∂Λ/∂μ_k].

**(c) Not the same as Grabisch–Marichal–Roubens' integral form.** Their I(v, S) = ∫ (Δ_S C_v)(x) dx (finite differences with S's coordinates driven to 0 and 1 and the others uniform) is the same index read as a global finite difference. KINK reads it as a local jump. I have not found KINK stated; it follows from the chain form.

Checks K1–K3 (§13): the Shapley value against the order-averaged gradient differs by 1.5·10⁻¹⁰; I_q(01) = 0.083985 by the definition, by the Möbius form Σ_{T⊇ij} m(T)/(|T| − 1), and by the mean kink.

**What this says.**
1. **Interaction is visible to the act only where the order of openness changes.** Within a fixed order, need's present effect is linear in the gates (DC1 COMONO(a)). Learned complementarity or substitutability between two needs shows up as a change of slope when their gates cross. Its sign is the curvature sign: substitutes (Δ < 0 for a cost) give a convex kink, complements a concave one (DC1 CURV, Lovász 1983).
   - *Illustration only, a possible consequence, nothing named:* where two needs are learned to be complements, the act's sensitivity to the less open one jumps up as the two cross. A learner could come to show this as a discrete change in what she does near equal openness. Round DD5's switching question meets the read here.
2. **Interaction depends on gate magnitudes only through min.** A product-shaped dependence μ_iμ_j is unavailable (COMONO(b)). By FADE and SMOOTH, no admissible repair exists inside the read. Magnitude-dependent interaction can therefore enter only through q itself: the forecast pieces depend on her need-free model state, never on the gates.
3. **The interaction indices are the right diagnostics, and only diagnostics.** I_q(S) and φ_k of the learned q at the present state are reads (Clause NT, as DA2 and CY3 already allow for Shapley shares). They summarise "how much her learned worth of relieving i depends on j", averaged over orders. They never enter a step.

### 7.2 The order of interaction is a property of q, not of the read

The read needs only the n + 1 chain values of q, whatever q's representation:
- **k-additive q** (Grabisch 1997: Möbius dividends zero above size k) costs Σ_{s≤k} C(n, s) parameters to learn and changes nothing in the read;
- **tower pieces** (DC3's successor features plus residual) are read the same way.

So the derivation puts no prior on the order of interaction. The learner's representation of q is the only place where that bias lives, and it is the tower's (DC3).

### 7.3 Monotone q is not required

(READ) is a Choquet integral only where q is a capacity: q nondecreasing, q(∅) = 0 after centring. For a cost "more alive needs, more forecast cost" is natural, but DERIVE does not use it, and the non-monotone Lovász extension keeps every property above except monotonicity in μ. Monotonicity *of the read in the gates* is therefore something learning may or may not produce (DC1 CURV(c)), never something the read imposes.

### 7.4 Typing: the voters' preferences are formed before the vote

By (H), ∂Λ_μ[q]/∂(Δ_S q) = min_{k∈S} μ_k. If q, or any block that is read through Λ (DB5's stakes; CCDB2 m2), were fitted by gradient through the read on lived outcomes, each datum's update to dividend S would carry the weight min_S μ at the tick it was lived. That is need acting as a weight on a site, which the clause forbids. The derivation thus states which learners the clause binds: every learner whose output is read by (READ) must be fitted on the need-free record (the tower), and only the read may carry the gates.

---

## 8. Expressivity, inductive bias, learning, stability, cost, failure modes

**What it represents.**
- Any present effect of need that is linear in the gates within each order of openness, with arbitrary learned interaction between any subset of needs, expressed as slope changes across tie planes.
- An exact zero for every closed need.
- A lottery over the |O_t| + 1 nested lives, with no hybrids.
- With additive q, the gate-weighted sum. With symmetric q (forbidden as a constraint, possible as a learned outcome), an OWA.

**Inductive bias, and why it fits an internal state.**
- Openness acts in layers (HMA), so the read is invariant to how needs are partitioned into coordinates (CL).
- Interaction is keyed to *which need is more open*, which is ordinal in the gates and cardinal in q.

For a body whose regulated variables can be grouped at many granularities, CL is the bias that makes the act independent of that bookkeeping.

**How it learns.** It does not: no parameters. Everything learned is in q (need-free, the tower) and in the gates' v_k (the join's GATE learner).

**Stability.**
- The read is piecewise linear, with Lipschitz constant per gate max over chains of |q(S ∪ k) − q(S)| ≤ Σ_{T∋k} |Δ_T q| (DC1 LOV(d); CCDB1 m2).
- It is nonexpansive in q in the sup norm, because the chain weights are a probability: |Λ_μ[q] − Λ_μ[q′]| ≤ ‖q − q′‖_∞. So errors in learned pieces never grow through the read. This is (P) at work, and it is what lets the tower's contraction (DC3) pass through the act.

**Cost.** O(n log n) per tick for the sort, plus n + 1 forecasts per candidate act.

**Failure modes.**
1. **Kinks** (SMOOTH): anything differentiated in μ (sensitivity reads, any learner of v_k that looks through the act) sees discontinuous slopes at ties. Use the sorted-permutation subgradient (Berman et al. 2018; DC1). Never smooth by default.
2. **(CL) may be the wrong bias** if two needs that share a gate are genuinely independent sources of cost that should compound. Then the product row expresses it, at the price of FADE. The derivation makes this a stated fork, not a hidden choice.
3. **(H) fails if q is not an expectation**, for example a risk-sensitive forecast. The read is then still the Lovász read per q (route B needs no H), but the reason given in §2 for H no longer holds, and the act depends on where uncertainty is averaged.
4. **Comparability is structural** (INFO). If the declared per-need metrics behind c_k are miscalibrated against each other, every act inherits the miscalibration, and no learner inside the read can detect it. Only the tower's common price α separates it from the gates.
5. **Many ties** (several gates exactly equal, e.g. at saturation): the read is well defined (the chain form is continuous), but the subgradient is set-valued there.

---

## 9. Against existing operations, in the original

| Operation | What it is as an aggregation | What (READ) does that it cannot | What it does that (READ) does not |
|---|---|---|---|
| **Softmax attention** (Vaswani et al. 2017); Luce's choice rule (Luce 1959) | a linear-in-values lottery over items whose weights obey Luce's ratio IIA; each weight depends on every score through the normaliser | exact zero for an absent voter (D); weights that are a fixed function of each coalition's own members' gates; clone-proofness (a duplicated key doubles its softmax mass, the classic clone failure of Luce's rule) | learned scores over arbitrarily many items; smooth |
| **Linear attention** (Katharopoulos et al. 2020) | a kernel-weighted sum: additive in items | interaction between sources (ELECTORATE: per-item sums cannot express it) | linear-time recurrent form |
| **S4, Mamba** (Gu et al. 2022; Gu and Dao 2023) | input-dependent linear recurrences: per-step gating Δ multiplies the state (product-type composition) | non-fading conjunction of conditions (FADE: products of gates fade) | long-memory compression at fixed cost |
| **Fast weights, delta rule** (Schmidhuber 1992; Schlag et al. 2021) | outer-product writes, read linearly | a read with exact zeros and set-lattice interaction | online associative storage |
| **Memory networks / NTM** (Weston et al. 2015; Graves et al. 2014) | soft addressing, softmax over slots | as for softmax | content- and location-addressing |
| **Hopfield networks** (Ramsauer et al. 2021) | log-sum-exp energy: a smooth maximum | ordinal-in-gates, cardinal-in-values interaction with exact zeros; non-fading min | exponential storage capacity |
| **Predictive coding, active inference** (Friston 2010; Feldman and Friston 2010) | precision-weighted sums of errors: weighted utilitarianism over channels | coalition (interaction) terms with a clone-proof weight; INFO's verdict that precision must be on a common scale | one variational objective |
| **Multilinear extension; fuzzy games in product form** (Owen 1972; Aubin 1981) | product coalition weight | clone-proofness; no fading | smooth in gates (SMOOTH) |
| **Choquet integral, CEU, RDU** (Choquet 1954; Schmeidler 1986, 1989; Quiggin 1982; Marichal 2000; Tsurumi et al. 2001) | the same functional | the typing only: the variable is *which needs act*, the integrand is the gate vector anchored at a closed 0, and the axioms are chosen for a ratio scale with a meaningful zero (CL + PR + P in place of translation stability) | (theirs) arbitrary criteria scales |
| **Kolmogorov–Nagumo and quasi-arithmetic means; generalised Gini; OWA** | symmetric or rank-weighted means of values | needs that differ (OWA forces a symmetric q); exact zeros | — |
| **Sugeno integral** | the ordinal analogue (max–min) | cardinal trade-offs between lives, which a Gibbs act needs (H) | invariance to monotone rescaling of q |

---

## 10. Constants

| Constant | Kind | Argument |
|---|---|---|
| min as the coalition weight | structural, **derived** | DERIVE (route A or B); no tuning |
| the lottery's support: the gate chain | structural, derived | comonotone law (DERIVE, step 5) |
| sorted-permutation subgradient at ties | structural choice | the canonical subgradient of a piecewise-linear convex-or-concave form (Berman et al. 2018); used only where something differentiates in μ |
| common cost unit across needs | structural, **forced up to scale** (INFO) | without it, a dictator (CN/IUM) or a rank dictator (CO) |
| α, c_k, the declared per-need metrics, v_k | the join's (unchanged) | DC1 C2 and GATE |
| interaction order of q | learned representation (the tower) | the read is indifferent to it (§7.2) |

No hand-set table and no hyperparameter is added.

---

## 11. The join count

- **Write rules:** 0 added. The read writes nothing.
- **Kinds of state:** 0 added. The read holds nothing between ticks. Shapley and interaction indices are reads, never stored.
- **Exceptions:** none added, none removed. The join's 8 folded and 14 apart are as Report 105 records.

**The join stays at 2 write rules and 2 kinds of state.** DD3 is a special case of every round-DD design that keeps the read. It joins DD1 as the justification of DC1 §3.4. It joins DD5 at KINK, where crossings of gates are the only places the act's need-slopes jump.

---

## 12. Operator switches: where the operation leaves room (nothing decided)

- **Switches that change what counts as cost** (`hostile.binds`, L27, `seek.forecast`, `protest.valued`, `own.time`) act through q or through which forecast pieces exist. DERIVE is indifferent to them: it reads whatever q the switch produces.
- **Neutral context for `hostile.binds`.** Report AP describes its graded content as an exchange rate between two kinds of term. In INFO's language that is a comparability choice between two terms. A non-dictatorial aggregation of the two needs *some* common scale between them. Which scale is the operator's.
- **`detach`, `letgo.operator`, `mourn.drains`, `ache.ages`, `depth.*`** concern which needs are open and how gates move over time. The read takes gates as given, and no switch is touched.

---

## 13. Equation checks (in /tmp/claude-0/dd3/; no simulation, no partner, no gate, no benchmark)

| # | What | Result |
|---|---|---|
| K0 | Möbius form against chain form of (READ), random q on 5 needs | 4.0·10⁻¹⁶ |
| K0′ | horizontal min-additivity of f_0 at c = 0.4 | 0.0 |
| K1 | Shapley value against the gradient averaged over all 120 strict gate orders | 1.5·10⁻¹⁰ |
| K2 | I_q(01) by definition, by the Möbius form, and as the mean kink over block insertions | 0.0839851 for all three (agreement to 10⁻¹⁰) |
| K3 | Grabisch–Marichal–Roubens' integral form by Monte Carlo (n = 4, 20 000 draws) against the definition | 0.0874 against 0.0890 (Monte Carlo error) |
| K4 | the pair weights at (0, 0.7) and (0.3, 0.7): min, product, max, Łukasiewicz | (0, 0, 0.7, 0) and (0.3, 0.21, 0.7, 0): max alone breaks the exact zero; the product and Łukasiewicz miss the diagonal |
| K5 | clone at c = ½: min against product | 0.5 against 0.25 |

---

## 14. Summary for the critics

- **Core.** Need's present effect is a collective decision whose voters are the lives she could be living, one per set of acting needs. Every learned need-dependent quantity is a set function over those lives. Two routes single out the line's Lovász read:
  - (H) Harsanyi linearity, (P) a lottery over lives, (Mg) the gate's meaning, (PR) May's responsiveness for coalition weights, and (CL) Tideman's independence of clones for need coordinates;
  - Couceiro–Marichal's comonotone or horizontal min-additivity, with agreement on crisp gates and weak regularity.
- **IS-9's exact zero is a theorem of (P) + (Mg), and it selects nothing.** The disjunctive read, which drops (P), meets every other axiom and breaks it.
- **The impossibilities:**
  - **INFO** (d'Aspremont–Gevers, Arrow): per-need private cost scales give one need the act, level-only comparability gives a rank dictator, and a common unit gives exactly the gate-weighted tilt;
  - **FADE:** independence across needs and clone-proofness are incompatible;
  - **SMOOTH:** the read is C¹ in the gates iff q is additive;
  - **ELECTORATE:** needs alone cannot be the voters.
- **On learned interaction (KINK):** it reaches the act only as slope jumps where gates cross. Grabisch's Shapley interaction index is the mean jump, and the Shapley value is the order-averaged gradient. Its order is the learner's representation of q, never the read's. Fitting q through the read is excluded, because it would weight data by present gates.
- **Count:** 0 rules and 0 kinds of state added. The join stays at 2 and 2.
- **New against the line:** the axiomatic derivation and its social-choice reading, the replacement of translation stability by clones on a scale anchored at 0, DUMMY's source in (P), INFO's comparability constraint on learners, FADE, SMOOTH, KINK, and the typing of §7.4.
