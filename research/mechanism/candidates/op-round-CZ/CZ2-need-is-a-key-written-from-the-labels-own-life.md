# CZ2: Need is a key and a query, never a weight or a filter. Each memory stores, beside every site it takes, the deficit its own label's life had at that moment. That deficit is computed on a copy of her body run only by the needs in the memory's label. The read queries the memory by her present, actual deficit. Outside a memory's label nothing of need is written at all (c = 1). Inside it, nothing is dropped: need decides where a site is filed and what is retrieved, not whether the site counts. So RK's per-path claim holds without CCY1's proviso. The only place a closed need's past still reaches what she does through her body is the present read of an open need, which is Prop. B's corner, and no operation can remove it.

Designer CZ2, round CZ (deepening; full pace), 2026-12-14. Slot (00-brief.md, CZ2 row; deepens CY2): *what need may still select.*
- Decide by argument between holding outside gates at 1 (c = 1) and excluding gated moments (c = 0).
- Handle blocks whose gate other needs reach through her body, where RK's per-path claim stops.
- Say what need-conditioned perception may and may not do without bringing lock-in back.
- Credit thinning and response models.
- Stay neutral on `own.time`.

**Read (binding).**
- Round CZ's 00-brief.md and problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles.
- problem-internal-state-v2.md (the IS-9 table) and constraints.md §§1–3 with the 2026-12-01 annotations.
- report.md: the summary after round CY, Report 101 and the open-questions list.
- Round CY: CY2 in full; CY1 §§0–0.1, 3.2–3.4; critic-CCY1.md §§0, 2, 7–9; critic-CCY2.md §§1, 3, 8–9; critic-CCY3.md §§3, 8–14.
- For Prop. B and the twin body: CU6's Prop. B, Prop. W♮ and Prop. G♮; CW1's Prop. B; CW2's (GATE) and L3.

**Independence.** I read no other round-CZ design.

**Primary sources.** Two web searches this session, records only, nothing downloaded:
- Balleine and Dickinson (1998), *Neuropharmacology* 37, 407–419 (contingency and incentive learning);
- Howard and Kahana (2002), *J. Math. Psych.* 46, 269–299 (the temporal context model).

Every other work is prior reading (§11).

**No validation.** Four equation checks are in /tmp/claude-0/cz2/checks.py, with output in checks.out (§10). Each evaluates an identity on random numbers. None models her, another party or a situation.

**Words.** As CY2 uses them:
- "Per path" means counterfactually per path: hold the world record W (with her exposure counted as world, cell 𝔡 = 0) and her tape uniforms U fixed, rewrite a need's whole past, and the quantity does not change (CCY2 m2's title is adopted).
- "In law" means equality of distributions or expectations.

---

## What this design is, in eight statements

1. **c = 1 outside the label, decided on three counts (Prop. C1).**
   - Per path, every constant c is admissible (CY2's DISSOLVE, re-derived by CCY1).
   - In information, c = 1 takes the most.
   - Under misspecification, the presented law has Rényi-2 divergence log[(1 − γ + cγ)(1 − γ + γ/c)] from the design. That is zero only at c = 1 and infinite at c = 0, where γ is the gated share of a block's site types. So c = 0's positivity corner and its misspecification price are the same object.
   - The body corner does not depend on c, because it lives only inside labels.
2. **Inside the label, keying replaces thinning (Prop. KEY).** Every untainted site enters at weight 1, with its label's deficit κ^b_s as a recorded covariate. The block learns a law conditional on that key.
   - Thinning at G_s discards the contacts at mild need, which are where reads at mild need get their information (CCY3 m1).
   - Keying keeps them. It is also exactly what incentive learning requires (§6).
   - Thinning survives only as a capacity row, where its optimal form is derived (Prop. CAP).
3. **The past is written from the label's own life (Prop. LIFE).** Every body-derived quantity a block of label R stores (its keys, and any relief or deficit target) is computed on a carried copy x^{[R]} of her body. That copy is run on the act law tilted only by the needs in R, on the shared tape and the shared world. Copy ♮ is x^{[∅]}, and the actual body is x^{[K]}.
   - This is secure multi-execution (Devriese and Piessens 2010), one execution per label, extended to her dynamical body.
   - It closes CCY1 S1 per path, with no proviso.
4. **The present is read on her actual body (Prop. NOW).** The gate, the act's costs and the read's query all read present actual deficits. Prop. B(c) (CU6) shows that no operation removes this while costs regulate the body she has. So the corner stays exactly where it was, and RK's memories add nothing to it.
5. **The copy collapses where her commands cannot reach R's deficits (Prop. COLLAPSE).** If the deficit coordinates 𝔅_R do not meet the reach 𝒦 of her commands in her body, then x^{[R]} = x^• on 𝔅_R. No copy is carried, and keys equal actual deficits.
6. **Need-conditioned perception is subsumed (Prop. SUFF).** Any percept that is a function of stored need-free features and μ_R is a function of a keyed record. So a keyed record is Blackwell-sufficient for every need-conditioned percept inside the label, whatever its form.
   - No site datum is ever formed by need: T_comp ≡ ∅ by construction, not "as the join stands".
   - Taint lock-in cannot return (Prop. NOLOCK).
   - Perception conditioned on need survives at the present: as a query, as a schedule of what is scored now, and as class-1 precision.
7. **What need may select, and what it may not (§5).**
   - *May:* the act (tilt); what is retrieved (query); what is scored first (schedule); how far present beliefs move (class-1 precision); within its label, which branch a site credits (routing by key); and which need-specific structure the commit grows, priced on the block's own keyed record.
   - *May not:* weight or drop a site for any memory; form a datum; store a key in a memory outside its label; or store a value read from a body that needs outside the label moved.
8. **The count.** 2 write rules and 2 kinds of state; 8 exceptions folded, 14 apart (16 by the every-sentence convention). 0 learned parameters are added to the operation's form. Labelled blocks gain key coefficients and readers gain a query map, both learned in their own blocks.
   - Removed from CY2's reference: the response draw inside labels and its 2^{#types} modes.
   - Added: the copies x^{[R]}, restricted to 𝒦. These are carried runs of the kind (RUN) already indexes, so they add no new kind of state.

---

## 0. The operation in one paragraph

Her state is X_t = (q_t, 𝒮_t): one point of the carried conditional-Gaussian family 𝒬⁺ and the store. Two rules change it, the tick and the commit. CZ2 changes, in the tick, which message each block takes from each site and what it stores beside it. It also lets readers query by present need. The rest of the tick is the join's, as CY1/CY2 write it.

  run: x^{[R]}_{t+1} = 𝔊(x^{[R]}_t, u^{[R]}_t, e_t),  R ∈ 𝓛 := {R(b)} ∪ {∅, [K]},  x^{[∅]} = x^♮, x^{[K]} = x^•,  e_t shared;   (RUN^𝓛)
  copy act: u^{[R]}_t = Act(tape_t; μ^{[R]}_t ⊙ 1_R; blocks with R(b) ⊆ R; p^∅; κ^{(k)}, k ∈ R);   (ACT^𝓛)
  copy gate: μ^{[R]}_{t,k} = 1 − exp(−c_k(x^{[R]}_{𝔅,t})·e^{v_{k,t}}),  k ∈ R;  v_k = V_{θ,k}(φ(ζ^{obs}_t), m_t, u^{(1)}_t), shared;   (GATE^𝓛)
  write: site s enters b iff T(s) ⊆ R(b), at weight 1, with key κ^b_s := μ^{[R(b)]}_{t_s, R(b)} ∈ [0,1]^{|R(b)|};   (KEY)
  record: 𝓡_b(t) = {(s, t_s, R^{obs}_s y_s, z_s, κ^b_s) : T(s) ⊆ R(b), t_s ≤ t};  x^b_t = Φ_b(𝓡_b(t), t);   (ONE♭)
  body data: every body-derived datum stored for b is read on x^{[R(b)]};   (LIFE)
  read: a reader ρ of b contributes G_ρ(μ^•_t)·f_ρ(x^b_t; μ^•_{t, supp G_ρ});   (READ^q)

Here:
- 𝔊 is the join's body map.
- The tape and e_t are shared by every copy.
- Act is the join's act law (PT′ on the chain draw u^{(1)}), evaluated with every need outside R at zero tilt.
- p^∅ and the pieces κ^{(k)} are the join's need-free twin belief and its per-need pieces (CU6 Prop. G♮).
- V_θ's arguments are observation, the mask and the chain draw. They are shared by every copy, and none of them is need-shaped (CW2's (GATE)).
- Φ_b is the same map in every life. For R(b) ≠ ∅, its model is conditional on (z, κ). For R(b) = ∅, κ is empty, and (KEY) is CY2's (RK) at c = 1 exactly.

What moves, against CY2:
- the response draw 1[U_s ≤ G_s(μ^{⟨R⟩})] inside labels becomes a stored key;
- μ at write time is read on the label's copy, not on her actual body;
- the read may take present need as a query.

---

## 1. Objection ledger: every objection the three CY critics raised against CY2

### 1.1 Serious

| Critic, objection | Disposition | Where |
|---|---|---|
| **CCY1 S1.** Prop. ANY fails for R(b) ≠ ∅. μ_{R(b)} reads her actual body, her body moves with acts that need j tilted, so the k-gated record depends on j's past | **Repaired at the root, not by a proviso.** Every value a block stores from her body, response or key, is read on x^{[R(b)]}. That copy is driven by acts tilted only by R(b)'s needs, on the shared tape and world (LIFE). Then 𝓡_b is a function of (W, U) and of nothing outside R(b), per path (Prop. ANY♯). The body route that remains is the *present* read of an open need's deficit, which is Prop. B's corner and is irreducible (CU6 B(c)). The memories add no route to it. Where her commands cannot reach R's deficits, the copy is the actual body (COLLAPSE). Check K3: actual-body keys move by up to 0.524 between two histories of the closed need; copy keys move by 0 | §2.3, Props. LIFE, ANY♯, NOW, COLLAPSE |
| **CCY2 S1.** Under RK, need selects nothing that any shared memory learns, and need-conditioned perception would bring lock-in back through taint | **Answered in two parts.** (i) *Perception:* a keyed record is Blackwell-sufficient for every percept that is a function of stored features and μ_R (SUFF). So no site datum is ever formed by need: T_comp ≡ ∅ by construction, and lock-in through taint is impossible (NOLOCK). Need-conditioned perception lives at the present: query, schedule and class-1 precision. This is CCY2's own repair, generalised from selection to any form. (ii) *Selection in memory:* need selects *where* a site is filed and *what is retrieved*, inside labels and at reads. It never selects *whether* a site counts. The lost capability, need-weighted learning in a shared memory, is stated plainly as a row, and IS-9 per path excludes it. Against three-factor plasticity and incentive learning, keying is the incentive-learning side, priced at K10's scale | §§3, 5, 6, Props. SUFF, NOLOCK, KEY |

CCY3 raised no serious objection.

### 1.2 Minor

| Source | Disposition |
|---|---|
| **CCY1 m1** (LAZY needs data frozen at time stamps) | Adopted. A tainted datum (a residual against b′) is formed at its time stamp and stored as a feature. A deferred step reads the stored value, never b′'s present state |
| **CCY1 m2** (COMMIT needs the gate history and cascades) | Copy gates are functions of (W, U) and the store, so they can be regenerated over the stored horizon. They are also kept as "gates as computed" (CX6's schema), one column per used label. Refits cascade in time-stamped taint order |
| **CCY1 m3** (2^{#types} modes) | Moot in the reference: every taken site enters at 1, so a block has one inflow mode. The key is a bounded datum in [0,1]^{|R|}, so a level box covers it. The capacity row's thinning uses visited patterns only |
| **CCY1 m4** (β̄ is not a repair) | Adopted. The per-mode LP is the verdict; β̄ is a row |
| **CCY2 m1** (SME's default value) | Credited as the same construction (Devriese and Piessens 2010). New here: the default is derived (1 for site rules, 0 for the tilt; §2.2), and the multi-execution reaches her body (x^{[R]}) |
| **CCY2 m2** (per path given exposure) | Adopted in every proposition's title |
| **CCY2 m3** (misspecification grows with c = 1) | Priced by the reverse D₂ (Prop. C1(c)), with CY3's ESS read ρ^{(0‖•)}(2) as the booked read. Under the presented law, c = 1 has the smallest price, not the largest |
| **CCY3 m1** (thinning learns least at mild need) | Repaired by KEY. Mild-need contacts enter at 1 with their key. CCY3's learned h(G) is derived as the optimal capacity row (Prop. CAP) |
| **CCY3 m2** (taint starvation for concepts matured under need) | A label-∅ sister is exact: untainted site records are identical across labels, and the keyed Gram matrix contains the sister's sufficient statistics (K4). Structure the commit chose on keyed evidence does not pass to the sister, because the sister chooses its own structure on its own record |
| **CCY3 m3** (store horizon; backlog) | Per-label sufficient statistics are the blocks' own states. For conjugate blocks, shrinking a label to ∅ is exact past the horizon (K4). Shrinking to a non-empty R′ needs the [R′] copy's keys: regenerated over the horizon, split beyond it. The pending-site backlog is a cost read |
| **CCY3 m4** (commit price untyped) | Adopted: *a structural edit of b is priced only on evidence admissible to R(b), or to the new readers' label for an edit that changes them.* Under KEY, the admissible evidence is b's own keyed record |

---

## 2. The two constants and the body

### 2.1 Prop. C1 (outside the label: c = 1, on three counts)

Fix b, a need j ∉ R(b), and site types of b whose writers are gated by j, with share γ of b's presented sites. A constant rule takes them with probability c.
- **(a) Per path.** Every c ∈ [0, 1] leaves b counterfactually free of j per path (DISSOLVE(a)).
- **(b) Information.** The expected observed information is (1 − γ)A_u + cγA_g, increasing in c. At c = 0, b's variance on the gated types is infinite; on mixed parameters it is inflated by 1/(1 − γ) (CCY3's Z2).
- **(c) Misspecification.** Take the read-relevant law of a label-∅ block to be the presented law p_pres = (1 − γ)q_u + γq_g, since its readers are open at every tick at which they read it and none of them filters by a single need. The design law is p_c ∝ (1 − γ)q_u + cγq_g. Then

   1 + χ²(p_pres ‖ p_c) = (1 − γ + cγ)(1 − γ + γ/c),  D₂(p_pres ‖ p_c) = log of it.

   By AM–GM, (a + cb)(a + b/c) ≥ (a + b)², with equality iff c = 1. So D₂ is 0 at c = 1, positive for c ∈ (0, 1), and +∞ at c = 0 (check K1: 0.446 at c = ¼ and 1.707 at c = 0.05 for γ = ½).
   - D₂ bounds the variance of any correction weight and the pseudo-true shift under misspecification (Cortes, Mansour and Mohri 2010).
   - Shimodaira (2000) gives optimal weight 1 when design = target, correctly specified or not.
   - So c = 1 is Shimodaira-optimal under misspecification exactly when reads follow presentation. c = 0's misspecification price is infinite exactly where its positivity corner is.
- **(d) The body.** Outside the label, c is constant and reads no μ, so the body cannot enter through it. The body question lives only inside labels (§2.3), under either c.

*Argument.* (a) is CY2's, re-derived by CCY1. (b) is linearity. (c): on disjoint supports, E_{p_c}[(p_pres/p_c)²] = (1 − γ)²/p_c(u) + γ²/p_c(g), with p_c(u) = (1 − γ)/Z, p_c(g) = cγ/Z and Z = 1 − γ + cγ. Collect terms. For overlapping supports, the same bound holds with the mixture's convexity, and equality at c = 1 is unchanged. ∎

**Where c = 1's price really is.** When a block's reads are not spread like its presentations, for example when one of its readers dominates and is open mostly under some need, the read law p_read differs from p_pres, and the Shimodaira-optimal weight is p_read/p_pres. That weight is need-valued, so it is never per path. It stays CY2's row (DES), and its price is booked as D₂(p_read ‖ p_pres), the ESS read CCY2 m3 asks for. Among need-free constants, c = 1 is still the one at which this price is smallest whenever reads put mass on gated types (on γ's side of the AM–GM bound).

**At K10's scale (arithmetic only).** Living gives a few hours a day. At about 2.5 rare events per 3.5–4 minutes, that is on the order of 10² rare events a day at three hours. If a share γ of them were presented while some need gated their writer:
- c = 0 removes that share from every label-∅ memory for life. At γ = ½, those memories need twice the days for the same variance on mixed parameters, and never learn the gated types.
- c = 1 removes nothing.

The line's 1/(1 − γ) factor (CY6's Prop. PR) is c = 0's whole information price. Under c = 1 it is 1.

**Decision.** c = 1 outside every label. The constant 0 is kept as a row, for the sole reason that it charges no scoring cost (CY2 §6's cost read).

### 2.2 Why the defaults differ (1 for site rules, 0 for the tilt)

SME substitutes a default for high inputs. In this operation, two different kinds of place read a need, and the per-path argument fixes only that the default is constant:
- **Site rules** (what a memory takes). Information and positivity pick the largest constant, 1 (C1).
- **The act's tilt and readers' gates in a copy's life** (ACT^𝓛). The default must be the value at which the need has no effect on what she does, since x^{[R]} is the life she would have lived with only R's needs acting. That value is 0, the habit's. A copy run at tilt 1 would be a life in which every outside need pulls fully, which is neither need-free nor the absence of need. Its record would be free of j per path, but its keys would describe a body that no reading of IS-9 asks for.

So the two defaults are not a choice between conventions. Each is the unique constant that serves its place's semantics.

### 2.3 Prop. LIFE (the past is written from the label's own life)

Let 𝓛 be the used labels. For R ∈ 𝓛, x^{[R]} is run by (RUN^𝓛)–(GATE^𝓛). Then, at 𝔡 = 0:
- **(a)** x^{[R]} and μ^{[R]} are, on every path, functions of (W, U) and of nothing outside R.
- **(b)** x^{[∅]} = x^♮ (the join's twin) and x^{[K]} = x^•.
- **(c)** If R ⊆ R′, then x^{[R]} reads no block with a label outside R, so the lives are well-founded on the lattice.

*Argument.* Induction on t, and on 𝓛 ordered by inclusion. The copy's arguments at t are:
- the shared e_t and tape;
- V_θ's shared need-free arguments;
- p^∅ (need-free per path; CU6 G♮(c));
- the pieces κ^{(k)}, k ∈ R (built at k's tilt alone on the twin record; G♮(a));
- readers with supp G_ρ ⊆ R, since every other reader is multiplied by a zero tilt;
- hence only blocks with R(b) ⊆ supp G_ρ ⊆ R, whose records are functions of (W, U) and of copies [R(b)] with R(b) ⊆ R, by the hypothesis.

So x^{[R]}_{t+1} = 𝔊(x^{[R]}_t, u^{[R]}_t, e_t) reads nothing outside R. (b) holds by definition of the tilt at R = ∅ and R = [K]. ∎ Check K3.

**Prop. ANY♯ (every statistic, per path at 𝔡 = 0, per need outside the label, without proviso).** For every block b and every j ∉ R(b), every measurable functional F(𝓡_b(t), t) is counterfactually invariant to j's whole past. This includes:
- moments, branch weights, takeovers;
- the age with its resets, the injected mass, hazard labels;
- the keys;
- every body-derived target.

*Argument.* CY2's induction, with "its response reads only μ_{R(b)} and U_s" replaced by "its key and body data are read on x^{[R(b)]}", which LIFE makes free of j. ∎

This is CCY1 S1's claim restored as CY2 first stated it. The induction no longer conditions on the realised μ_{R(b)} path.

### 2.4 Prop. NOW (the present is read on her actual body)

At tick t, the gate G_ρ(μ^•_t), the act's costs Q_k and the reader's query read the actual body.
- **(a)** IS-9 per tick holds for each: at μ^•_{t,j} = 0, every place gated by j outputs 0, and every function of present μ^• at μ_j = 0 equals its value for a self whose need j is satiated.
- **(b)** Per need, per path: with μ_j = 0 and μ_k > 0, all three read the actual body, which j's past acts may have moved. This is Prop. B's corner, now listed as "inside open needs' present reads (tilts, gate magnitudes, queries)".
- **(c)** No operation removes it while these places regulate her actual body (CU6's Prop. B(c)). The same argument applies to the query: a query that disagreed with the gate about the present deficit would retrieve for one need level and weigh the result by another.
- **(d)** No stored quantity enters the corner (ANY♯). So the class-2 part of Z♭'s route list is empty without proviso.

The routes by which a closed need j's past reaches the act are then exactly:
- the world (𝔡 = 0);
- CX6's four corners (plant carry, occlusion, the ladder, Claude's context window under (S));
- class 1;
- Prop. B's corner at present reads.

That is CY2's list, with the response route CCY1 S1 found removed rather than added.

### 2.5 Prop. COLLAPSE (when the copy is free)

Let 𝒦 be the set of body coordinates her commands reach under 𝔊: the reach of range(K) through the body's own dynamics (CV2 P6(c); the controllable subspace in the linear case). If 𝔅_R ∩ 𝒦 = ∅, then μ^{[R]}_R = μ^•_R on every path, keys equal actual deficits, and nothing is carried for R. In general only the coordinates 𝒦 are carried per label, at |𝓛|·dim 𝒦 floats, with one act-law evaluation per used label and tick.

Key–query mismatch is bounded:

  |κ − μ^•_R| ≤ L_c·e^{v̄}·‖Π_{𝔅_R}(x^{[R]} − x^•)‖,

where L_c is the Lipschitz constant of c_R declared in C2. It vanishes when no need outside R moves R's deficit coordinates. *Argument:* copies share every input outside 𝒦; the gate is Lipschitz in c with constant e^{v̄}. ∎

The bound is the memory's own footprint of Prop. B's corner: what retrieval loses because the present is read on a body that other needs moved. It is reported as a read per label.

**Rows.**
- **Actual-body write** (CY2 as written, with CCY1's proviso). Admissible under the cell of IS-9's reading of "world" that counts her body's consequences of her own acts as world. It costs no copies. Per path only given the realised μ_{R(b)} path.
- **Copy-♮ write for every label.** Admissible under every cell, and needs no new copy. Keys are then free of R's own past too, but they mismatch the query on every need that relieves itself (on 𝒦).

**The decision, and why it decides no reading.** The reference writes from x^{[R]} because:
- that is admissible under every cell of the recorded reading, so the reference's claim does not depend on which cell is set;
- it is free when 𝔅_R ∩ 𝒦 = ∅;
- its mismatch with the present is the smallest of the three writes that are per path (it differs from the actual body only by other needs' consequences).

Which cell holds still decides whether Prop. B's corner at present reads is admissible. This design does not touch that.

---

## 3. Perception conditioned on need

### 3.1 Prop. SUFF (a keyed record is sufficient for every need-conditioned percept inside its label)

Let a percept be any measurable map y_s = Ψ(ψ_s, μ_{R,t_s}) of stored need-free features ψ_s (Principle 7's feature streams) and of the needs in R. For a block of label R whose record holds (ψ_s, κ_s) with κ_s = μ^{[R]}_{R,t_s}:
- **(a)** y_s computed at the key, Ψ(ψ_s, κ_s), is a function of the record. So the keyed record is Blackwell-sufficient (Blackwell 1953) for the record of Ψ-percepts, for every Ψ, including warps, selections and modulations of the FiLM kind.
- **(b)** The block's conditional model on (z, κ) can represent Ψ as part of its own map. So "need-conditioned perception inside the label" is a learned function of the keyed record, not a different record.
- **(c)** A label-∅ block has no key. Its record is the need-free features, which every need-conditioned percept garbles relative to (ψ, μ).

∎ (definitions.)

### 3.2 Prop. NOLOCK (taint cannot lock a block in)

Under (KEY) with SUFF as the typing rule, *no site datum is formed by need* (T_comp ≡ ∅ for every site), so taints arise only from residuals and events of other blocks. Every block of every label then takes every need-free feature site its world presents, at weight 1. A block gathers no record only where its world presents no site, which is `own.time`'s place (§8). ∎

CCY2 S1's mechanism, a percept computed under need being typed missing for label-∅ memories, cannot arise. The percept is never stored, because its arguments are.

### 3.3 What need-conditioned perception may and may not do

| Place | May need condition it? | Form | Why it brings no lock-in |
|---|---|---|---|
| a site datum stored for any block | **no** | — | SUFF: the key plus features dominate it |
| the present percept the act reads | yes, on present μ^• | Ψ(ψ_t, μ^•_t) | a present read: NOW(a); Prop. B's corner per path |
| which stored features are scored now (schedule) | yes | an order over ψ under the real-time budget | LAZY: every block's state at a read is the same whatever ticks its steps ran on (with CCY1 m1's time-stamped data) |
| how far present beliefs move (class 1) | yes, as now | precision G_s(μ) on class-1 sites | class 1 is the join's existing place for it; never read as a learner's data |
| a read's query over a memory | yes, on present μ^•_{supp G_ρ} | f_ρ(x^b; μ^•) | NOW |
| a label-R memory's map from (z, κ) to y | yes, learned | the block's conditional model | inside the label; κ from x^{[R]} |

**Illustration only, not a part.** If cues of some kind are more informative about a body variable's relief when that variable's deficit is high, a memory keyed by that deficit could come to predict them more sharply at high keys. A read at high present deficit would then retrieve that sharper prediction. Nothing of that is declared: which cues, which deficits and which shape are all the block's learned conditional.

---

## 4. Inside the label: keying against thinning

### 4.1 Prop. KEY (keying dominates thinning)

Take a block of label R ≠ ∅ with sites (z_s, y_s) and stored keys κ_s. Compare:
- (T) CY2's thinning: take s iff U_s ≤ G_s(κ_s); model p(y | z).
- (T′) thinning with a keyed model p(y | z, κ).
- (K) keying: take every s at 1; model p(y | z, κ).

Then:
- **(a) Ignorability.** In (T′), selection depends on κ only, which the model conditions on, so it is ignorable for the conditional likelihood (Rubin 1976, first tier; selection on a regressor). (T′) and (K) target the same estimand. (K) has strictly more information: Σ_s A_s against Σ_s G_s A_s in expectation.
- **(b) Relevance.** In (T), the target is the G-weighted average of the conditional, E[y | z] under p(κ)G(κ)/∫pG. A read at present deficit μ needs E[y | z, κ = μ]. The two differ unless y ⫫ κ | z. They differ most at mild need, where G is small and the thinned record holds fewest sites. Check K2: the truth at μ* = 0.1 is 0.800, (T) gives −0.327, (K) gives 0.801, and (T′) gives 0.804 on half the sites.
- **(c) When the law does not depend on the key.** (K) shrinks the key's coefficients toward 0 under its prior and loses only their degrees of freedom: ½|R|·d log n in the evidence. (T) loses the discarded fraction outright.
- **(d) Per path.** All three are per path outside R (LIFE). Inside R, IS-9 is silent (no reader of b acts while a need in R is closed), so the choice rests on (a)–(c).

*Argument.* (a) is the likelihood factorisation p(y, r | z, κ) = p(y | z, κ)p(r | κ). (b) follows from the definition of the thinned design. (c) is the Laplace or BIC form of the evidence. ∎

**Against CY2's own reasons for thinning (Prop. RESP).** Keying keeps each of them:
- a posterior of a record per path (every taken site at 1);
- one map Φ_b with no μ argument (μ enters as a recorded datum);
- finite modes (one inflow mode);
- NEST. Records of untainted sites are now *identical* across labels. A larger label differs only by admitting more taints and storing more key coordinates. So NEST becomes containment of the label-∅ part, which is stronger than CY2's sub-record.

### 4.2 Prop. CAP (the capacity row: thinning, derived)

If a block's capacity binds (CY6's bounded family, or a compute budget), keep site s with probability h(κ_s), h known and recorded. Then:
- **(a)** By KEY(a), the keyed estimand is unbiased under correct specification for any h > 0 on the support.
- **(b)** Under misspecification, the retention minimising the pseudo-true shift for reads at the block's read law is h(κ) ∝ p_read(κ)/p_pres(κ) (Shimodaira 2000), clipped at 1. For a block of label R, p_read(κ) ∝ E[G_ρ(μ) | μ_R = κ]·p_pres(κ). So h's target is the expected read weight at the key, a quantity of b's own label, learned per pool by prequential score.
- **(c)** h(0) = 0 is not required. Retention at mild keys follows the read weight there.

This is CCY3 m1's learned h, with its target derived. It lives only where capacity binds. ∎

### 4.3 Routing: what need selects inside its label

A label-R block whose family has several branches (CY6's family) sets each site's branch responsibility from the joint (z, κ). The family's components carry κ as a regressor, so need decides which trace a site credits, never whether it counts. The commit may split such a block by key region into need-specific sub-memories. It prices the split on b's keyed record (CCY3 m4's sentence). Such memories are learned structure, not declared.

---

## 5. What need may still select (the slot's question, answered)

**At the present, on her actual body (NOW):**
1. what she does (the tilt; unchanged);
2. what is retrieved (the query; READ^q);
3. what is scored first (the schedule);
4. how far present beliefs move (class-1 precision);
5. how much each reader counts (the gate; unchanged).

**In what lasts, only inside its label and only as a key from the label's own life:**
6. where a site is filed (routing among branches; §4.3);
7. which need-specific structure grows (commit splits by key region, priced on b's record).

**Never:**
- weight a site, or drop one, for any memory (except the capacity row, where the drop is a known retention on the key);
- form a site datum (SUFF);
- write a key into a memory outside its label;
- write from a body that needs outside the label have moved (LIFE);
- choose structure from evidence outside R(b) (the commit typing).

**The capability given up,** stated as a row: *need-weighted learning in a shared memory*, the rate-gating form of three-factor plasticity, in which a neuromodulatory third factor tied to a need scales plasticity in a memory that other needs also read (Frémaux and Gerstner 2016). IS-9 per path excludes it (DISSOLVE). Inside a label, the third factor survives as a *key*: the need's level is bound to the trace and read back by the query. That is the incentive-learning form (§6). Rate-gating is kept only as the capacity row.

**Against the brief's clause** ("what the agent needs and expects selects what it perceives, remembers and does"):
- *perceives*: by query, schedule and class-1 precision, at the present;
- *remembers*: by retrieval for every memory, through the present query, and by filing inside labels;
- *does*: by the tilt.
- *Expects*: enters through V_θ's log-gain in μ (CW2), so the query carries forecast deficit change as well as level.

This is content-dependent selection with need as the query: attention's own form, typed.

---

## 6. Against existing operations, in the original

**Softmax attention (Vaswani et al. 2017).**
- Read (READ^q) for an episodic block is Nadaraya–Watson over stored sites, with kernel k((z_s, κ_s), (z_t, μ^•_t)). That is softmax attention with keys [z, κ] and query [z, μ] (Tsai et al. 2019's kernel reading).
- What attention cannot do: restrict which coordinates may enter a key by an information-flow label, and compute the key's need coordinates on a counterfactual execution of the body, so that a closed need's past never reaches the key. In attention, keys are whatever the layer computes.

**Linear attention and fast weights (Katharopoulos et al. 2020; Schlag et al. 2021).**
- A conjugate keyed block's sufficient statistic Σ_s φ(z_s, κ_s)φ(z_s, κ_s)ᵀ and Σ_s φ y_sᵀ is exactly a linear-attention state with feature map φ = [z, κ]. K4 shows its z-block is the label-∅ sister's statistic.
- The delta rule's write strength β_t and Mamba's input-dependent step Δ(x_t) (Gu and Dao 2023) are write-gating: tempering by input. KEY(b) shows why that is the wrong place for need when reads happen at other need levels.
- SSMs compress, so they cannot key after the fact. The store makes keying recoverable (COMMIT, K4).

**Memory networks and NTM (Weston et al. 2015; Graves et al. 2014).** Content addressing at write and read. Write weighting by an attention vector is selection at write, which CZ2 forbids for need outside labels and replaces by keys inside them.

**Hopfield networks (Hopfield 1982; Ramsauer et al. 2021).** Modern Hopfield retrieval is attention. Adding a need coordinate gives state-dependent retrieval as an energy over [pattern, key], with the same typing. Classical Hopfield's Hebbian write has no place to put a label.

**Predictive coding and active inference (Rao and Ballard 1999; Friston 2010; Feldman and Friston 2010).** "Attention as precision" is tempering. CZ2 keeps it in exactly one place, class-1 precision at the present. Learned structure is keyed rather than precision-weighted, so a memory learns how the world depends on her need, rather than learning the world as seen through her need.

**Closer prior work.**
- *Encoding specificity and context-dependent memory* (Tulving and Thomson 1973; Godden and Baddeley 1975; Bower 1981). The encoding state is bound to the trace, and match at retrieval drives recall. KEY with READ^q is the formal form with interoceptive state as context.
- *The temporal context model* (Howard and Kahana 2002). Items are bound to a drifting context vector at study, and the context at test cues them. TCM's context is unlabelled and self-generated. Here the context coordinates are need deficits, admitted per memory by label and computed on the label's own execution.
- *Incentive learning* (Dickinson and Balleine 1994; Balleine and Dickinson 1998). An outcome's value under a motivational state is learned by contact in that state, and contact while sated is what teaches low value when sated. Keying keeps those sated contacts; thinning at G discards them (K2's mild-need bias is the formal version). This is the strongest independent reason for KEY.
- *Reward-motivated encoding* (Adcock et al. 2006) and *three-factor rules* (Frémaux and Gerstner 2016). The rate-gating side, kept as a row (§5).
- *Secure multi-execution* (Devriese and Piessens 2010). One execution per security level with defaults. LIFE is SME extended to a dynamical body and an act law, with derived defaults (§2.2).
- *Thinning and response models.* Lewis and Shedler (1979) thinning, and Poisson sampling designs (Hájek). Rubin (1976) and Little and Rubin (2002) on ignorability. Heckman (1979) and Rosenbaum and Rubin (1983) on selection models and propensity. CZ2 uses them in one place only, the capacity row, where retention is a known propensity on a regressor, which is the ignorable case.
- *Mixtures of experts* (Jacobs et al. 1991). Routing by key is gating on a covariate.

**What is genuinely new here, narrowly.**
1. The rule "write from the label's own life, read the present on the actual body", which closes the body route for every stored quantity and shows the remaining corner is irreducible.
2. The decision of keying over thinning inside labels, on ignorability, relevance and incentive learning.
3. SUFF, which makes T_comp ≡ ∅ a theorem rather than a fact about the current join.
4. The D₂ price of c, identifying c = 0's positivity corner with an infinite misspecification price.

---

## 7. Expressivity, inductive bias, learning, cost, failure modes

**Expressivity.**
- A label-R memory now represents a *need-response surface*: a law of the world as a function of the label's deficits, learned at every deficit level, including satiety.
- CY2's thinned memory represented one G-weighted average.
- Effective dimensionality gains |R|·d per keyed block (more with branch routing).
- **Ablation predicted from the equations (Principle 5).** Remove the keys. A labelled memory's reads at mild and at strong present deficit become identical, up to its readers' gate magnitudes. Need-dependent retrieval vanishes, and the label-∅ sister and the labelled memory coincide. A low-dimensional version (scalar gates only, no keys) cannot produce retrieval that differs in *content*, not just in size, across deficit levels.

**Inductive bias.** Need changes what is relevant, not what is true. A memory stores what the world did and how needy her label's life was. The present need asks for the matching part. This fits an internal state learned by living: the world's law is learned from everything, and its bearing on each need is learned per need.

**Learning.**
- Key coefficients are learned in each block by its generalised-Bayes step (they are parameters of Φ_b's conditional).
- The query map q_ρ is a block whose readers are ρ, with label supp G_ρ. It is learned on sites taken under (KEY) at that label.
- The retention h (capacity row) is learned per pool by prequential score.
- No hyperparameter of learning is added beyond the priors on key coefficients, which are set by evidence like any conditional-Gaussian prior.

**Stability.** Every site enters at weight 1. Keys are bounded data in [0, 1]^{|R|}. So CW6's implicit-step verdict holds at any gain, and the certificate has one inflow mode per block. The gate's derivative enters no learner's Jacobian. The copies x^{[R]} are runs of 𝔊, whose stability is the body's.

**Cost.**
- |𝓛|·dim 𝒦 carried floats, and one act-law evaluation per used label and tick. This is zero for labels with 𝔅_R ∩ 𝒦 = ∅ (COLLAPSE).
- One stored key column per used label.
- Scoring of all untainted sites for every block. Inside labels this is more than CY2's thinning, and it is bounded by the capacity row where it binds.

**Failure modes, each with its read.**
1. *Key–query mismatch* on 𝒦 (COLLAPSE's bound). Read: the bound per label.
2. *Over-keyed blocks* at small n: key coefficients that the evidence cannot support. Read: the evidence gap of the keyed fit against the sister.
3. *Reads not following presentation* (C1's real price). Read: D₂(p_read ‖ p_pres) and CY3's ESS.
4. *Copy drift over long horizons* where 𝒦 is large. Read: the norm in COLLAPSE.
5. *Store horizon* for label shrinks to non-empty R′. Read: forced splits.

---

## 8. Neutral placements (nothing decided)

- **`own.time`.**
  - Under c = 1 (and KEY), a block lacks a record only where its world presents no untainted site.
  - Under c = 0, every all-gated block read at rest is in the same position.
  - The copies x^{[R]} are carried runs like x^♮. Whether they and the shared tape run while she is away is the same question CW2 placed for copy ♮. They inherit its answer, whatever it is.
  - Placement facts only.
- **IS-9's reading of "world".** The reference's write is admissible under every cell (§2.5). The cell decides only whether Prop. B's corner at present reads (tilt, gate, query) is admissible. The actual-body write is the row that the permissive cell would also admit.
- **K9 and Claude's wire.** Unchanged: no call, context or fixed text. Words that reach a memory as sites carry the wire's labels as taint, and SUFF applies to them as to any datum.
- **The prior pull, `mourn.drains`, `ache.ages`, `attn.feeds`.** Untouched. Under KEY, a satisfier memory's relief targets are read on x^{[R]}. Whether a party's signals feed it is the existing typing.

---

## 9. The count

**Write rules: 2.**
1. The tick. (KEY) is a row of the generalised-Bayes step: which message, with which recorded covariate. (RUN^𝓛) is (RUN) with more indices.
2. The commit. Its grammar already admits splits, now by key region too, and refits from the store. It gains the price-typing sentence.

**Kinds of state: 2.**
1. A point of 𝒬⁺. It gains the copies x^{[R]} on 𝒦, which are carried runs of the kind already indexed (x^♮, x^b), and key coefficients inside labelled blocks' conditionals.
2. The store. It gains one key column per used label inside the existing "gates as computed" field, and nothing else.

**Clauses.**

| Clause | Change |
|---|---|
| A1 | **minus** the thinning variance; **plus** key–query mismatch (COLLAPSE), over-keying, and D₂(p_read ‖ p_pres) |
| B1d | LP verdict; β̄ as a row (CCY1 m4) |
| C1 | **RT♭(b)** reads "at weight 1, with key from x^{[R(b)]}"; **plus** SUFF as typing (no datum formed by need); **plus** the commit price typing |
| C2 | **plus** L_c and 𝒦 declared |

**Final.** 2 write rules, 2 kinds of state; 8 exceptions folded, 14 apart (16 with every typing sentence apart). Nothing is added to Claude's text.

---

## 10. Checks (/tmp/claude-0/cz2/checks.py; output in checks.out; equations only)

| Id | What | Result |
|---|---|---|
| K1 | 1 + χ²(p_pres ‖ p_c) = (1 − γ + cγ)(1 − γ + γ/c) against direct evaluation; D₂ at c ∈ {0.05, ¼, ½, ¾, 1} | identity holds; for γ = ½, D₂ = 1.707, 0.446, 0.118, 0.021, 0 |
| K2 | A linear law in the key; a read at κ = 0.1; (T), (K), (T′) | 0.800 truth; (T) −0.327; (K) 0.801; (T′) 0.804 on 1 981 of 4 000 sites |
| K3 | A scalar recursion where a closed need's tilt reaches another need's deficit coordinate; keys from the actual body against from the label copy, under two histories of the closed need | actual: max difference 0.524; copy: 0 |
| K4 | Label-∅ sister from the keyed Gram matrix against a direct fit | equal |

---

## 11. Sources

**Searched this session (records only):** Balleine and Dickinson (1998), *Neuropharmacology* 37:407–419; Howard and Kahana (2002), *J. Math. Psych.* 46:269–299.

**Prior reading:**
- Adcock et al. (2006), *Neuron*;
- Blackwell (1953), *Ann. Math. Stat.*;
- Bower (1981);
- Cortes, Mansour and Mohri (2010);
- Devriese and Piessens (2010), IEEE S&P;
- Dickinson and Balleine (1994);
- Feldman and Friston (2010);
- Frémaux and Gerstner (2016);
- Friston (2010);
- Godden and Baddeley (1975);
- Graves et al. (2014);
- Gu and Dao (2023);
- Heckman (1979);
- Hopfield (1982);
- Jacobs et al. (1991);
- Katharopoulos et al. (2020);
- Lewis and Shedler (1979);
- Little and Rubin (2002);
- Ramsauer et al. (2021);
- Rao and Ballard (1999);
- Rosenbaum and Rubin (1983);
- Rubin (1976);
- Schlag et al. (2021);
- Shimodaira (2000);
- Tsai et al. (2019);
- Tulving and Thomson (1973);
- Vaswani et al. (2017);
- Weston et al. (2015).

**Within the record:** CY2 (RK, DISSOLVE, RESP, NEST, ANY, POS♭, COMMIT, LAZY); CY1 (RUN, GATE, Clause RT′); CU6 (Props. B, W♮, G♮); CW1 (Prop. B); CW2 ((GATE), L3); CV2 P6(c); critics CCY1 (S1, m1–m4), CCY2 (S1, m1–m3), CCY3 (m1–m4, §8.2).

---

## Hand-back

- **Core.** Need is a key and a query, never a weight or a filter.
  - Outside a label, every site enters at 1 (c = 1).
  - Inside a label, every site enters at 1 with the label's deficit as a recorded key.
  - The key and every body-derived datum are computed on a copy of her body run only by the label's needs. The read queries by her present actual deficit.
- **Decided by argument.**
  - c = 1, on per-path, information and misspecification grounds (D₂ is 0 only at c = 1, ∞ at c = 0).
  - Keying over thinning (ignorability, relevance, incentive learning).
  - Defaults 1 for site rules and 0 for the tilt.
- **The body.** CCY1 S1 is closed per path. The only remaining route is Prop. B's corner at present reads, which is irreducible. The copy is free where her commands cannot reach the label's deficits.
- **Perception.** Subsumed by keyed sufficiency: no datum is ever formed by need, so lock-in cannot return.
- **`own.time`.** Neutral.
- **Count.** 2 write rules, 2 kinds of state; 8 folded, 14 apart.
