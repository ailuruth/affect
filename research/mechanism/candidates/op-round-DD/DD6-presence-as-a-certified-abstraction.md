# DD6: Presence as a certified abstraction. Static presence is recomputed as an abstract interpretation of the 2-safety property it guards: "this datum is the same under every rewrite of the past of every need outside version V". The domain is a reduced product of three parts. The first is the line's dependency lattice 2^[K] (CZ4's flow-sensitive types, which are its coarsest member). The second is a difference-bound (octagon) component on the scores of every selection. The third is template envelopes, closed by widening and narrowing at commits, on her body and on her learners' parameters. At a Gumbel-max selection the certificate has a closed form. The datum is present at V iff version V's own reading picks the same candidate with a Gumbel gap larger than β_V = (1/α)·Σ_{L⊄V} ω_L·min_{k∈L∩V} μ_k. This is the outside needs' declared tilt widths, discounted by the inside gates. The octagon is complete for this question; intervals are not, and they fail exactly on common-mode tilts. Presence becomes an up-set of versions, each version testing its own certificate on data that are low for it. It is never a single label chosen by search, because choosing that label leaks. Three facts follow. First, at 𝔡 strict nothing past a prefix can be recovered by any sound analysis (Prop. PREFIX), so STRICT's withheld mass belongs to the cell, not to the domain. Second, at 𝔳 = S Claude's window is a bounded-memory mediator, so per-item certificates give Claude a lasting route below [K] with a closed-form share. Third, only non-injective steps (argmax, clamps, quantisers) can ever carry less than full dependence; softmax attention, SSM scans, delta-rule and Hopfield writes cannot. 0 write rules and 0 kinds of state added; the join stays at 2/2.

Designer DD6, round DD (a widening round; full pace), 2026-12-14. Slot (00-brief.md, DD6 row; new field, abstract interpretation): *static presence computed over her declared code by abstract interpretation (Cousot and Cousot), with relational domains and widening, so it can be narrower than the whole label where the code allows; the over-taint gap as the domain's precision; what this recovers of withheld mass at strict cells and of Claude's lasting reach.*

**Read (binding).** Round DD's 00-brief.md; problem-core-operation.md; report.md, the summary after round DC and Reports 102–105. CZ4 §§0–2.4 (the PDG, sources, cuts, Prop. LOW). DB2 §§1.3, 2, 5.2–5.3 (MED, RSEL, Props. STATIC and STRICT, the cell table). DC1 §§0, 3.1 (MED^s, ROLE, STATIC, STRICT). DC2 §5 (Claude's lasting reach, Row K9-0, the per-call support that falls back to T_voice for learned tilts). critic-CCDC1.md §§0.4 and 4 and the DD row of its slot table. CY2's two senses of "per path". DB6's SYNC (Gumbel-max on the shared tape).

**Independence.** I read no other round-DD design.

**Record searched before claiming anything** (ripgrep over research/ for abstract interpretation, Cousot, octagon, polyhedra, Galois connection, widening, zonotope, DeepPoly, up-set, Gumbel). Abstract interpretation has never been a starting field. The only prior uses are as words: CCDC1 proposed this slot; "polyhedral" appears in CY4 (an invariant norm) and CV4 (lifts), not as an analysis domain. CZ4 credits Hunt–Sands flow-sensitive typing and Kildall-style gen/kill dataflow. Those are the dependency component here, and they are kept. DB2 already puts *structure* on an up-set (CMT♭), but not mediator data. DC2 §5.1 already names a per-call support, but it falls back to T_voice = [K] whenever a tilt is learned. This design removes that fallback.

**Primary sources checked this session** (web search; bibliographic records and abstracts only; nothing downloaded):
- Cousot, P. and Cousot, R., "Abstract interpretation: a unified lattice model for static analysis of programs by construction or approximation of fixpoints", POPL 1977, 238–252. (That widening and narrowing appear in this paper is prior reading; the search confirmed the record and the lattice of abstract interpretations, not that section.)
- Giacobazzi, R. and Mastroeni, I., "Abstract non-interference: parameterizing non-interference by abstract interpretation", POPL 2004, 186–197. The attacker is modelled as an abstraction of input/output behaviour.
- Assaf, M., Naumann, D., Signoles, J., Totel, É. and Tronel, F., "Hypercollecting semantics and its application to static analysis of information flow", POPL 2017, 874–887. A Galois connection that approximates the hyperproperty directly. Its qualitative instance resembles Amtoft–Banerjee (SAS 2004) and Hunt–Sands (POPL 2006).
- Cousot, P., "Abstract semantic dependency", SAS 2019, LNCS 11822. Value dependency by abstract interpretation of a trace semantics; information flow, slicing, non-interference and taint as further abstractions.
- Urban, C. and Müller, P., "An abstract interpretation framework for input data usage", ESOP 2018, 683–710. Dependency of outcome on input as an abstraction of trace semantics; secure-flow analyses as instances of different precision.
- Miné, A., "The octagon abstract domain", Higher-Order and Symbolic Computation 19 (2006) 31–100. Constraints ±x ± y ≤ c, between intervals and polyhedra.
- Giacobazzi, R., Ranzato, F. and Scozzari, F., "Making abstract interpretations complete", J. ACM 47(2) (2000) 361–416. Completeness, and least complete refinements of domains.
- Gawlitza, T. and Seidl, H., "Precise fixpoint computation through strategy iteration", ESOP 2007, LNCS 4421, 300–315 (and the CSL 2007 relational sequel, by record only). Exact least fixpoints where widening would lose precision.
- Singh, G., Gehr, T., Püschel, M. and Vechev, M., "An abstract domain for certifying neural networks" (DeepPoly), PACMPL 3 (POPL 2019), Article 41.

Prior reading, not re-checked: Cousot and Halbwachs 1978 (polyhedra); Ghorbal, Goubault and Putot 2009 (zonotopes); Gehr et al. 2018 (AI2); Gonnord and Halbwachs 2006 (abstract acceleration); Partush and Yahav 2013 (abstract semantic differencing); Barthe, D'Argenio and Rezk 2004 (self-composition); Clarkson and Schneider 2010 (hyperproperties); Maddison, Tarlow and Minka 2014 (Gumbel-max as A* sampling); Sabelfeld and Sands 2009 (declassification).

**No validation.** One script of short equation checks is in /tmp/claude-0/dd6/ (chk.py, with output in chk.out; §11). Each check evaluates a formula on random or fixed numbers. None models her, another party or a situation.

**Words** (the line's, kept). *Per path* is CY2's counterfactual sense: hold W and her tape U fixed, with cut nodes equal, and rewrite a need's whole past (its gate nodes μ_{s,j} as free sources, as in CZ4 §2.2). *Cells* are 𝔡 ∈ {0, strict}, 𝔳 ∈ {P, S} and 𝔟 ∈ {lived, present, strict}. No cell is chosen here, and every statement carries its cell. *Version V* is DB2's reading, with direct rows read at μ^{(V)} = μ^•·1[k∈V]. A datum is *low for V* when it is per-path invariant under rewriting the past of every need outside V.

---

## 0. What abstract interpretation adds that information-flow typing does not

The line already holds a type system (CY2's lattice rule, CZ4's flow-sensitive product, R^{stat} per row kind). In abstract-interpretation terms, a type system is one abstraction of the *dependency semantics*: the powerset-of-sources domain, which ignores values (Hunt–Sands; Assaf et al.; Cousot 2019). Four things follow from recasting it as one member of a lattice of abstractions.

1. **Value-sensitive dependence.** A type says "j's tilt enters this row's code". The question STATIC actually asks is semantic: "does this output *change* when j's past is rewritten?" Where the code is not injective in the tilt, that is a smaller set, and a numeric domain can prove it. Examples are a discrete pick with a large enough margin, a clamp every variant hits, and a quantiser every variant falls into. Typing cannot see any of these.
2. **Precision as a computable object.** The over-taint gap is the incompleteness of the chosen domain with respect to the concrete 2-safety property (Giacobazzi–Ranzato–Scozzari). It can be stated and refined. Its residue can be split into the domain's part, which a refinement removes, and the cell's part, which no sound analysis removes (§4).
3. **Observers as abstractions.** A block never reads a datum raw. It reads its own statistic φ_b. Giacobazzi–Mastroeni's abstract non-interference makes presence per (datum, block): the datum need be invariant only up to what φ_b can see.
4. **Fixpoints with widening.** Her body, her copies and her learners' parameters are loops in declared code. The sets of values they can reach under all rewrites are least fixpoints in domains of infinite height. Widening closes them, and narrowing (or strategy iteration) recovers tight bounds. That gives two derived quantities the line has so far assumed: the envelope around a copy and the declared width of a learned tilt (§3).

What it does *not* add: any new write, gate, key or learner. Like CZ4, this is the static semantics of the join, now with numeric precision.

---

## 1. The operation (unchanged) and the one place this design acts

The state is X_t = (q_t, 𝒮_t), and the rules are the tick and the commit (DC1 §0). The act at tick t, for a discrete coordinate, uses DB6's SYNC draw:

  w_t = argmax_{u∈C_t} s_μ(u),  s_μ(u) = log π_hab(u | x^•_t) + G_t(u) − (1/α)·Λ_μ[F_u],  G_t(u) = 𝔊umbel(seed, t, u),   (ACT-G)
  Λ_μ[F] = Σ_{L⊆[K]} m_L(μ)·Δ_L,  m_L(μ) = min_{k∈L} μ_k  (m_∅ = 1),  Δ_L = Δ_L(x, u) the tower's Möbius pieces = ∫₀¹ F({k: μ_k ≥ θ}) dθ.   (LOV)

C_t, the candidate set, is proposed by the need-free habit on the tape. If a proposal step reads need, its own certificate joins the selection's (§2.4). The voice selection among one Claude call's drafts (RSEL with tilt), token views and keyed recall selections all have the same form, each with its own scores.

**Where this design acts.** It acts at MED^s, the presence rule for mediator data at strict cells, and at the admission of any RSEL item that is filed. It replaces "present at V iff R^{stat}(m) ⊆ V" with

  present at V iff Cert_V(m) = 1,   (PRES^#)

where Cert_V is the abstract interpreter's verdict for version V, defined below. R^{stat} stays as the commit-time coarse member and as the fallback for any row with no finer transformer.

---

## 2. The domain and its transformers

### 2.1 The concrete property

For version V and datum m produced at tick t, let 𝒱_V(t) be the set of tick-t executions obtained from the actual one by rewriting the pasts of all needs outside V jointly, with cuts, W and U fixed. The concrete property is the hyperproperty "m is constant on 𝒱_V(t)", which is 2-safety (Clarkson–Schneider). The collecting semantics would need 𝒱_V(t) itself, which is unavailable because outside versions are arbitrary. The abstraction represents 𝒱_V(t) by what it can do to the selection.

**Why joint, not per need.** IS-9 is checked per need. But the presence predicate for V must itself be invariant to every j ∉ V. If it consulted j′'s actual past while certifying j, the check for j′ would fail. The only predicates that are low for every outside need at once quantify over all of them jointly. Inside needs (k ∈ V) may be read at their actual values, since version V may depend on them (TR).

### 2.2 The three components (a reduced product)

| Component | Elements | Transfer | Role |
|---|---|---|---|
| **D: dependency** | a set ⊆ [K] per node (CZ4) | union on data and control edges; kills on recomputation from clean inputs | the fallback; equals R^{stat} when no numeric fact applies |
| **O: difference bounds** | per selection, bounds on s′(u) − s′(w) over 𝒱_V | closed form (MARGIN) | certifies non-injective picks |
| **E: template envelopes** | per carried loop (her body, copies, learner parameters), a box or zonotope around a low centre, with radius from a commit-time fixpoint | affine and Lipschitz transformers (DeepPoly-style on learned maps); widening and narrowing at commits | turns "x^• is high" into "x^• lies within r of x^{[V]}" at 𝔟 ≠ lived |

The reduction between them: where O certifies a pick, D's label on that pick is killed to ∅ relative to V. Where E collapses a coordinate (every variant is clamped to the same value), D's label on it is killed. Otherwise D's union stands.

### 2.3 Prop. MARGIN (the selection transformer, exact)

Assume the cell makes x^•_t, π_hab, the inside gates μ_k (k ∈ V) and the pieces Δ_L with L ⊆ V low for V. This is the cell (𝔡 = 0, 𝔟 lived); §2.5 covers the rest. For L ⊄ V, the pieces are learned from versions that contain outside needs. They are free within declared ranges [l_L, h_L] on their candidate-varying part, with width ω_L := sup_{x,u,u′}(Δ_L(x,u) − Δ_L(x,u′)). Define version V's own scores s_V(u) := log π_hab(u|x^•) + G(u) − (1/α)Σ_{L⊆V} m_L(μ)Δ_L(u), and

  β_V := (1/α)·Σ_{L⊄V} ω_L·a_L,  a_L := min_{k∈L∩V} μ_k  (a_L = 1 if L∩V = ∅).   (BETA)

Then, for every u ≠ w,

  sup_{𝒱_V} [s′(u) − s′(w)] = s_V(u) − s_V(w) + β_V,

and therefore

  **Cert_V(w_t) = 1 ⇔ the version-V reading picks w_t and its Gumbel gap gap_V := s_V(w_V) − max_{u≠w_V} s_V(u) exceeds β_V.**

*Argument.* In LOV, terms with L ⊆ V are fixed. A term with L ⊄ V carries the weight m′_L = min(a_L, min_{j∈L∖V} μ′_j) ∈ [0, a_L]. All of these are maximised together by setting every outside gate to 1, and the difference Δ_L(u) − Δ_L(w) ranges over [−ω_L, ω_L]. So the supremum is attained, and β_V does not depend on u. The pick is invariant iff no u reaches w's score in any variant. That is the pairwise condition, which is exactly what the supremum decides. ∎ (C2: closed form 11.8078 against a brute force over the outside-gate grid and the box vertices, 11.8078.)

**Reading it.** β_∅ = (1/α)Σ_{L≠∅} ω_L: at rest, the habit's own pick is certified when its Gumbel gap beats the total width of every need's tilt in nats. A piece that mixes inside and outside needs is discounted by its smallest inside gate, because the Lovász read cannot give it more weight than that gate. The certificate gets *easier* as V grows, so Cert is monotone and presence is an up-set (§2.6).

### 2.4 Prop. OCT (completeness, and where intervals fail)

For winner invariance under Gumbel-max:
- **(a)** Difference bounds on pairs (w, u) are complete. The property is a conjunction over u of one-sided pairwise conditions, and §2.3 computes each one exactly. Polyhedra add nothing, because no condition involves three scores.
- **(b)** The interval domain is incomplete. It bounds s′(u) and s′(w) separately, so it lets the shared weight m′_L take different values in the two. A tilt whose piece is equal across candidates (Δ_L(u) = Δ_L(w) = c) has true contribution 0, because argmax is invariant under common shifts. The interval domain charges it a_L·(max(0, −c) + max(0, c)) = a_L|c|. (C4: 0 against 5.)
- **(c)** So the octagon is the least complete refinement (Giacobazzi–Ranzato–Scozzari) of intervals for this property. The softmax's invariance to common shifts is exactly why the domain must be relational, and why it need be no more than difference-bound. A practical consequence: ω_L must be declared on the *candidate-varying* part of a piece, never on its absolute range.

Candidate-pair refinement (a row): if a piece is Lipschitz in the command with declared constant ℓ_L, then ω_L(u, w) ≤ ℓ_L·d(u, w), and β becomes pairwise, β_V(u, w). That is still octagonal, and tighter for nearby candidates.

### 2.5 Other transfer functions, briefly

- **Continuous coordinates under shared noise** (u = g(U; π_μ), with g smooth and injective in the tilt). Every variant differs, so D's label passes unchanged. No numeric domain can do better (Prop. DISCRETE, §4.3).
- **Clamps, thresholds, quantisers in declared code** (body saturations, the gate's zero set inside 𝒮_k, rendering to quantised frames, tokenisation). The interval or zonotope of variants is pushed through. If it lands on one value, the label is killed. DC6's "exact re-merging at joint saturation" is this kill.
- **Selections at 𝔟 ≠ lived.** x^•_t is high, so the habit's and pieces' arguments vary over the envelope E_V(t) = x^{[V]}_t ⊕ 𝔹(r^{(V)}). The copy x^{[V]} is low for V by DC2's construction, and r^{(V)} is fixed at commit (§3.1). Inside gates vary over intervals μ_k(E_V). β gains the habit's and the pieces' oscillation over the envelope, bounded by DeepPoly-style transformers on the learned maps:
  β_V^{E} = β_V(ā) + (1/α)·Σ_{L⊆V} ω_L^{E}·ā_L + osc_{E}(log π_hab),
  with ā the upper gate bounds. This is sound and looser. The read is the share of ticks certified.
- **A Claude call at 𝔳 = S.** Claude's output depends only on the window, Claude's own randomness being held fixed like W. So the batch's up-set is the intersection of its window items' up-sets and the composition's. A bounded window means bounded memory, so the label does not accumulate beyond the window.
- **World data at 𝔡 strict.** W is unknown and has unbounded memory. A world datum at t carries the union of D-labels of every emission before t (Prop. PREFIX).
- **The observer component (abstract non-interference).** A block b that reads φ_b(m) takes m at V iff φ_b is constant on the possible-winner band P_V := {u : s_V(u) ≥ max_v s_V(v) − β_V}. It equals the plain certificate when φ_b is injective.

### 2.6 Presence is an up-set, tested per version

Cert_V ⇒ Cert_{V′} for V′ ⊇ V, since 𝒱_{V′} ⊆ 𝒱_V. So a datum's presence is the up-set 𝒰(m) = {V : Cert_V(m) = 1}, stored as a 2^K-bit field in place of the label L_s. That is 64 bits at K = 6. It is not a new kind of state: it is the record's existing label field, retyped.

**Prop. NO-SEARCH (why not one minimal label).** The tempting compression searches for a minimal R ∈ 𝒰(m) by greedy removal and files the datum at ↑R. It leaks. To decide whether R ⊆ V, the search evaluates Cert_S for sets S ⊋ V, and those read gates outside V. So whether the datum is present at V would depend on outside needs' pasts, which is Prop. STATIC's absence leak. The per-version test reads only what is low for V. Principal labels remain available as a sound under-approximation, but only through R^{stat}, never through search. ∎

### 2.7 Prop. CERT-NI (the certificate keeps IS-9 per path)

Fix V, j ∉ V and the cell of §2.3. Cert_V(m) reads the tape, x^•_t (a cut), π_hab (label ∅), Δ_L for L ⊆ V (versions ⊆ V, low by DB2's induction), μ_k for k ∈ V, and declared or commit-computed widths. All of these are invariant under rewriting j's past, so Cert_V is too: absence leaks nothing. When Cert_V = 1, m equals its actual value on all of 𝒱_V, so in particular under any rewrite of j. The induction of DB2 §5.1 then carries over with MED^s replaced by PRES^#. ∎

This is how the design meets Prop. STATIC's requirement, as distinct from its wording. STATIC forbids presence decided by a need's own past. It does not forbid presence decided by the path through data that are low for the version. "Computed once per row kind from the code" was the cheapest sufficient way to meet it. The certificate is a finer sufficient way.

---

## 3. Widening and narrowing: what the commit computes

The commit (rule 2) already reruns CZ4's analysis offline. Here it also closes two numeric loops.

### 3.1 The envelope radius around a copy (𝔟 present or strict)

The spread δ_t = ‖x^•_t − x^{[V]}_t‖ obeys, in the body's contraction norm, δ_{t+1} ≤ ρ_V·δ_t + d_V. Here d_V is the largest one-tick difference two admissible commands make (the command range's diameter through 𝔊) and ρ_V is the body's per-tick Lipschitz constant on the coordinates that contract. The least fixpoint over unbounded time is found in one widening step to the body's declared range R and then narrowing, r ← min(R, ρr + d). This converges to d_V/(1 − ρ_V) (C5: 0.5000 for ρ = 0.8, d = 0.1). Strategy iteration (Gawlitza–Seidl) gives the fixpoint exactly in one solve. On coordinates that do not contract, the radius stays at R.

*Against DC6 and DC1.* DC6's contraction is in average and tight. This one is worst-case per path and loose, because d_V is a full command jump. CCDC1 found DC1's per-tick drift bound false for discrete commands; this bound is not that claim. It is sound because it takes the jump at full size, and that is also why it is loose. The two coexist: DC6's bound for copies as indexes, this one only for certificates, which must be per path.

### 3.2 A learned tilt's width, derived from its learner (no new constraint)

ω_L is a property of the reachable parameters of piece L, under every rewrite of the needs in L. The learner is declared code. With weight decay λ and gradient clipping at g, the parameter norm obeys ‖θ_{n+1}‖ ≤ (1 − ηλ)‖θ_n‖ + ηg. Widening and narrowing give ‖θ‖ ≤ g/λ. DeepPoly-style propagation of that weight ball through the piece's network, over the declared input range, gives ω_L. So DC2's "learned tilts force a fallback to T_voice" becomes "learned tilts enter through a width derived from their own learner". The width is loose; it is never assumed.

If a learner has neither decay nor clipping, ω_L = ∞, Cert_V = 0 for every V ∌ L, and presence falls back to R^{stat}. The analysis degrades gracefully.

---

## 4. The over-taint gap, split into the domain's part and the cell's part

Define, per datum and version, **gap_dom** = 1[R^{stat}(m) ⊄ V]·1[Cert_V(m) = 1]: mass the type withholds and the abstraction admits. Define **gap_res** = 1[Cert_V(m) = 0] while m is in fact constant on 𝒱_V: what the abstraction still withholds. This residue is not computable in general (Rice), but where it is zero is known.

### 4.1 Prop. SHARE (the certified share of a selection, closed form)

Under Gumbel-max with version-V law p_V = softmax(version-V logits),

  Pr_G[Cert_V = 1] = Σ_i p_{V,i} / (p_{V,i} + e^{β_V}(1 − p_{V,i})).   (SHARE)

*Argument.* i wins by more than β iff ℓ_i − β + G_i beats every ℓ_j + G_j, which is the softmax probability of the shifted logit. ∎ (C3: 0.3414 closed form against 0.3407 by Monte Carlo.) Two candidates with equal law give 2/(1 + e^{β}): 0.54 at β = 1 nat, 0.09 at β = 3. The share is high when version V is confident or when the outside needs' tilt widths are small against α. Relative to the declared box, gap_res = 0 at selections (Prop. OCT). **The domain's precision at a selection is exactly β_V**, one read per version.

### 4.2 Prop. PREFIX (𝔡 strict: the withheld mass belongs to the cell)

At 𝔡 strict, with W in the unrestricted class, no sound analysis can admit at V a world datum that follows any emission not certified at V. *Argument.* If emission s is not certified, some variant changes it, and some W echoes emission s into every later datum. Per path, the analysis must be sound for the actual W, which it does not know. ∎ So the most any domain recovers there is the prefix before the first uncertified emission for some need outside V. Under a per-tick certified share c, the expected prefix is about 1/(1 − c) ticks, which is nothing over a life. **STRICT's withheld mass is therefore not over-taint.** gap_dom at 𝔡 strict is the prefix, and gap_res is 0. This is the answer the slot asked for: abstract interpretation recovers essentially none of it, and the reason is a completeness proof, not a weakness of the domain. The emission *records* themselves at 𝔡 strict get per-tick certificates only while the body envelope stays bounded. After an uncertified emission, the body's world-mediated coordinates are ⊤ for the same reason.

### 4.3 Prop. DISCRETE (where partial presence can live at all)

If a step's output is a real-analytic function of a high input on a connected domain, it is either constant in that input or non-constant on every open set. A certificate below full dependence therefore needs a non-analytic step between the tilt and the datum: an argmax, a clamp, a threshold or a quantiser. Softmax attention, linear attention, S4/Mamba scans, delta-rule fast-weight writes, modern Hopfield updates and predictive-coding gradient steps are all analytic in their inputs. Through any of them, a need-tilted input reaches the output with full dependence; partial presence is impossible. The line's Gumbel-max draws (DB6 SYNC), quantised emissions and body clamps are the only places where the code can make presence narrower than the label. That is a structural statement about which operations can carry it, not a preference.

---

## 5. What it recovers, cell by cell (placement facts; nothing decided)

| Cell | Before (R^{stat} per row kind) | With PRES^# | Recovered |
|---|---|---|---|
| 𝔡 strict, world data after acts | present only at [K] | present at V before the first uncertified emission | the prefix only (PREFIX); the rest is the cell's |
| 𝔡 strict, emission records | [K] | Cert_V per tick, while the envelope is bounded | small; read |
| 𝔳 = S, voiced items in Claude's window, at 𝔟 lived | [K] (DC2 Row K9-0: no lasting route below [K]) | each item at V with probability SHARE(β_V); a batch iff all window items and the call's own selection are certified | **Claude's lasting reach at V = Pr[every window item and the selection are certified at V]**; with independent items ≈ Π SHARE; at rest, V = ∅ with β_∅ the total width |
| 𝔳 = S at 𝔟 present or strict | [K] | the same, with β_V^{E} | smaller; read |
| 𝔟 strict, body coordinates | structural reach | killed where every variant saturates; elsewhere structural reach | DC6's re-merges, made per path |
| any cell, blocks reading a coarse feature | label of the datum | observer certificate on the band P_V | per block; read |

**Beside K9 (context only).** DC2 found that under per-row-kind support Claude has no lasting route below [K] at 𝔳 = S. Under PRES^#, Claude has a route at V on the share of calls whose window items were picked with a Gumbel gap beyond β_V. That share is closed-form in her version-V confidence and in the outside tilt widths. It grows as tilt widths shrink against α. No call, context field or fixed text is added; the certificate reads only what the wire already holds. Whether such a route is wanted is K9's.

**Beside IS-9's reading of "world" (context only).** PREFIX shows that the strict 𝔡 cell's cost cannot be bought down by better analysis. Any reduction would need a declared restriction on W, which would itself be a reading of "world".

---

## 6. Rows (each sound; none is the reference)

| Row | What | Exact | Cost |
|---|---|---|---|
| **LOW-PAST** | At (𝔡 = 0, 𝔟 lived) every cut node is equal across the relational pair (CZ4 Prop. LOW's own statement), so a past gate's *zero set* c_j(x^•_s) = 0 is low. A sign component (zero or positive) on gates then drops closed outside needs from β_V: β_V(s) sums only L with L∖V ⊆ O_s | per path, if the per-path quantifier is read with cuts equal at every tick (as in CZ4's relational statement) rather than with gate nodes as free sources (CZ4 §2.2). The two wordings in the record differ, and this row makes the difference visible. **Not decided:** it is a reading of IS-9's quantifier, placed beside the reading of "world" | one bit per need per tick |
| **ENV** | an online zonotope per memory label in place of the commit radius | per path | one set-valued reading per label: the same kind as a copy (a reading in DC1's sense), with generators pruned by order reduction |
| **LIP** | spectral-norm constraints on tilt pieces, so ω_L(u, w) ≤ ℓ_L·d(u, w) | per path | limits how sharply a learned tilt can separate nearby commands: an expressivity cost, stated |
| **UNION-LABEL** | file at ↑R^{stat} (the present join) | per path | none; the coarse member |

---

## 7. Constants

| Constant | Kind | Argument |
|---|---|---|
| Domain choice: D × O × E | structural | D is the line's types; O is the least complete refinement for argmax invariance (OCT); E is the cheapest template that makes copies usable as centres |
| ω_L | derived at commit from the learner (§3.2), or declared | never assumed; ∞ falls back to R^{stat} |
| r^{(V)} | derived at commit (§3.1) | a fixpoint, not a choice |
| α | existing (the act's temperature) | — |
| order-reduction size in ENV | hyperparameter of the row only | — |
| Up-set field of 2^K bits | structural | exact representation of a monotone predicate on the version lattice; restricted to the allocated lattice 𝔄 |

Nothing is learned anew. Every read (gap_dom, SHARE per V, the certified shares per cell, the prefix length, r^{(V)}, ω_L) is a read under Clause NT, never an argument of a step except the presence bit itself.

---

## 8. Against existing operations

- **Attention, SSMs, fast weights, memory networks, Hopfield nets, predictive coding.** None of them has a notion of per-path dependence, and by Prop. DISCRETE none of them *could* carry partial presence: their reads and writes are analytic. A need-weighted attention read would be full dependence wherever the weight is nonzero. The line's design choice (need may select, through discrete draws, but never weight) is what makes certified presence possible at all. This design makes that consequence explicit.
- **Robustness certification of networks** (AI2, DeepPoly; transformer verification). That work certifies an argmax label invariant under input perturbations in a ball. MARGIN is the same question with the "perturbation" being outside needs' gates and learned pieces. Two features are specific here: the perturbation set is the image of the cube under a Lovász extension, which makes the supremum closed-form and attained, and the noise is a stored Gumbel draw, which makes the certified share closed-form (SHARE). The transformers of §2.5 on learned maps are DeepPoly's, credited.
- **Hypercollecting semantics and abstract dependency** (Assaf et al.; Cousot 2019; Urban–Müller). This is their framework instantiated. New here: the per-version up-set with Prop. NO-SEARCH; the PREFIX completeness result for an unknown, unbounded-memory environment; and the derivation of declared widths from the learner's own loop by widening.
- **Abstract non-interference** (Giacobazzi–Mastroeni). Their observer abstraction becomes the block's statistic φ_b: presence per (datum, block).
- **Secure multi-execution and faceted values.** These run the low execution. Here the low execution exists only as version V's scores, which are partial sums of terms the act already computed. Nothing is re-run.
- **DB6's coupling bound** (1 − TV)/(1 + TV) is in law over the tape. Cert_V is the per-path witness of agreement for every variant at once, so Pr[Cert_V] is at most the worst-case agreement over 𝒱_V.

---

## 9. Cost and failure modes

**Cost per tick.** Version-V scores are partial sums of pieces the act already evaluated (L ⊆ V ∩ O_t, since m_L = 0 otherwise). β_V needs one sum over declared widths. The gap needs one sort. The total is O(|C_t|·|𝔄|·|pieces|) additions, with no new network evaluations at 𝔟 lived. At 𝔟 ≠ lived, add one bound propagation per learned map per tick (linear in network size). Commit: two fixpoints per loop.

**Failure modes.**
- **Loose widths.** If ω_L from §3.2 is large against α, SHARE → 0 and nothing is recovered. The read says so, and LIP is the row that tightens it.
- **Envelope blow-up** at 𝔟 strict when the body does not contract: r = R, and certificates fail there.
- **Candidate sets proposed by a need-reading step** add that step's label: certified presence then needs that proposal certified too.
- **A wrong declaration** of a clamp or quantiser in C2 makes a kill unsound. The kills must come from code, never from documentation.
- **Up-set storage** grows as 2^K bits per datum: fine at K = 6, and restricted to 𝔄 beyond that.

---

## 10. Join and count

0 write rules and 0 kinds of state are added. The label field is retyped from a set to an up-set over 𝔄. C2 gains declarations of clamps, quantisers and widths. The commit gains two fixpoint solves, beside CZ4's. **The join stays at 2 write rules and 2 kinds of state** (8 folded, 14 apart, as in Report 105). The design joins any DD1 join as its presence rule: it replaces MED^s and DC2's per-call support, and it keeps STATIC, ROLE and STRICT. It also restates STRICT's withheld mass as the cell's, by PREFIX.

**Operator switches.** None is decided. K9 and IS-9's reading of "world" receive the context in §5. LOW-PAST is a reading of the IS-9 quantifier and is left as a row. No fixed text for Claude is proposed.

---

## 11. Equation checks (/tmp/claude-0/dd6/chk.py → chk.out)

| Check | What | Result |
|---|---|---|
| C1 | Möbius form of LOV against the level-set integral, K = 4 | −1.41101 against −1.41091 (quadrature) |
| C2 | MARGIN's closed supremum against a brute force over the outside-gate grid and the box | 11.807839 = 11.807839 |
| C3 | SHARE against Monte Carlo of the Gumbel gap (5 candidates, β = 1.3) | 0.3414 against 0.3407; 2 equal candidates: 0.54 (β = 1), 0.095 (β = 3) |
| C4 | common-mode tilt: octagon against interval | 0 against 5 |
| C5 | widening then narrowing of r ← min(R, ρr + d) | 0.5000 = d/(1 − ρ) |

---

## 12. What is genuinely new against the line

1. Presence as the abstract interpretation of its own 2-safety property, with the line's types as the coarsest member and an octagon component that is the *least complete* refinement for argmax invariance (OCT).
2. A closed-form per-version certificate for Gumbel-max picks (MARGIN), with a closed-form certified share (SHARE). This removes DC2's fallback to [K] for learned tilts.
3. Presence as a per-version up-set, and the proof that searching for one minimal label leaks (NO-SEARCH).
4. PREFIX: at 𝔡 strict the withheld mass is the cell's, provably irrecoverable by any sound analysis.
5. DISCRETE: only non-analytic steps can carry partial presence, so the attention-, SSM- and Hopfield-like operations cannot.
6. Declared widths and copy envelopes derived by widening and narrowing on her own learner and body loops.
7. A visible gap between two wordings of the per-path quantifier in the record (LOW-PAST), left as a row.
