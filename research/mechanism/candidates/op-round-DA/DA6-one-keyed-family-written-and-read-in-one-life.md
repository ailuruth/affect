# DA6: One keyed memory family, written and read in one life. Every memory a need opens takes every site at weight 1. Beside each site it stores the label's deficit as a key, read on a copy of her body run only by the label's needs. It is also *queried* by that same copy's present deficit. So the key and the query always come from the same life, and only *how much* the memory counts now is read on the body she has. The memory is CZ6's bounded family of slots, made keyed. Each slot holds a conditional law of the world given content and key, together with a footprint of the keys it was formed at, so slots are accessible in the need states they were formed in, and Bayes routes sites between them by key. Storage strength is the information a slot has taken. It never falls. Because content may drift between taken sites, a site after a gap teaches more (Körding, Tenenbaum and Shadmehr 2007). A candidate is never dropped for being new, only for being beaten by a newer newborn, so no block locks in as it ages. Recall searches dormant entries by key as well as content. Nothing is named. The prior pull stays open. 2 write rules, 2 kinds of state.

Designer DA6, round DA (a widening round; deepening slot; full pace), 2026-12-14. Slot (00-brief.md, DA6 row; deepens CZ2 and CZ6): *to key or to thin inside labels: one keyed memory family. CZ2's keys with CZ6's storage and retrieval strengths. No lock-in from drop rules as blocks age. Spacing effects stated honestly for drifting Bayesian memories (credit Körding). The prior pull stays open.* Also binding: answer or repair every serious objection the three CZ critics raised against CZ2 and CZ6.

**Read (binding).**
- Round DA's 00-brief.md and problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles.
- problem-internal-state-v2.md (the constraints carried from IS-9) and constraints.md §§1–3 with the 2026-12-01 annotations. IS-9: every effect of a need is exactly zero when its present deficit is zero. K13: no named emotion variables.
- report.md: the summary after round CZ, Report 102, and the open-questions list with its context notes (IS-9's reading of "world", `own.time`, the prior pull on means, `ache.ages`, `mourn.drains`, `attn.feeds`, K9).
- Round CZ: CZ2 and CZ6 in full. CZ1 skimmed, for the host's terms (class 1, Prop. B, the route list).
- critic-CCZ1.md, critic-CCZ2.md and critic-CCZ3.md: every section on CZ2 and CZ6, the joins, and the DA slots each proposes.

**Independence.** I read no other round-DA design.

**Primary sources.** I ran two web searches this session, reading records and abstracts only, and downloaded nothing:
- Körding, Tenenbaum and Shadmehr (2007), "The dynamics of memory as a consequence of optimal adaptation to a changing body", *Nature Neuroscience* 10: 779–786. Checked:
  - a Bayesian learner that tracks disturbances on several timescales, with uncertainty per timescale;
  - credit assignment over timescales;
  - spacing-dependent forgetting addressed by the same model.
- Mozer, Pashler, Cepeda, Lindsey and Vul (2009), "Predicting the optimal spacing of study: a multiscale context model of memory", NIPS 22. Checked:
  - spacing is nonmonotonic in the inter-study gap;
  - the model needs multiple timescales;
  - it synthesises SAM-style encoding variability with predictive utility over scales.

Everything else is prior reading or in the record, and is marked so in §13.

**No validation.** I ran no simulation, scripted partner, gate or benchmark. The equation checks are in /tmp/claude-0/da6/checks.py, with output in checks.out (§12). Each is a closed form or a deterministic covariance recursion. None models her, another party or a situation.

**Words.** As in CZ2:
- "Per path" means counterfactually per path: hold the world record W (her exposure counted as world, cell 𝔡 = 0) and the tape uniforms U fixed, rewrite a need's whole past, and the quantity does not change.
- "The copy" x^{[R]} is CZ2's carried run of her body under the act law tilted only by the needs in R, on the shared tape and the shared world inputs.
- "Lived" means read on her actual body x^•.

---

## What this design is, in nine statements

1. **One life per memory (Prop. ONE).** A memory of label R is written, keyed and queried on the copy x^{[R]}. The gate magnitude G_ρ(μ^•) of each reader is the only part of a read taken on the lived body.
   - Key and query then agree on every path, which answers all three serious objections to CZ2 (CCZ1 S1, CCZ2 S1, CCZ3 S1).
   - The query leaves Prop. B's corner. The corner is again only tilts and gate magnitudes.
2. **The lived deficit is measured, and split in two (Prop. SPLIT).** Her lived deficit on R's coordinates is μ^•_R = κ^{[R]} + Δ^{¬R}. The second term is the footprint other needs left on R's deficits through her body.
   - The reference stores κ^{[R]}, which is admissible under every cell of the recorded reading of "world".
   - A row stores Δ^{¬R} as a second key column and queries at the lived value. That row is admissible only under the permissive cell.
   - So the cell is one query coordinate and one record column, not a fork in the design. No cell is chosen here.
3. **Key, never thin (Prop. KT).** Keying (h ≡ 1, keyed model) is the reference inside labels, decided on four counts:
   - ignorability;
   - relevance at mild need;
   - **lock-in.** Thinning multiplies every promotion delay in a key region by 1/G there, so a change that happens only at mild need is promoted after 24 000 presented sites at G = 0.01, against 240 when keyed (C6);
   - the body route, which thinning at the lived gate reopens.

   Thinning survives as CZ2's capacity row. Keying's evidence price overtakes thinning's information loss after about 1–4 hours of contact in a label (C5).
4. **Keyed slots: a cluster-weighted family (KS).** Each slot i holds:
   - a conditional law of y given (z, κ), with key coefficients;
   - a Gaussian footprint (m_i, S_i) of the keys of the sites it took.

   Bayes then routes sites by key as well as content. A slot's retrieval strength at the present query is log n̄_i + log 𝒩(q_t; m_i, S_i). That is encoding specificity, derived. Splits by need region happen in the tick, as promotions, and are not left to the commit.
5. **Drift acts only at taken sites; storage is information (SP).**
   - At each taken site every slot's covariance grows by q_θ·Δ, where Δ is the elapsed time since the block last took a site and q_θ is learned per pool. Nothing moves in silence.
   - Storage strength grows by the slot's realised information gain, ½ log det of the ratio of its precisions after and before the site. It never falls.
   - So a site after a gap teaches more, and the same gap lowers retrieval strength through (HAZ)'s qΔ. That is Bjork's spacing mechanism, at a learned strength (C3).
   - **Honestly:** one drift scale gives larger increments after gaps, but its retention is always best when presentations are massed. An interior optimal gap that grows with the retention interval needs at least two drift scales (C4). That is kept as a row, credited to Körding et al. and Mozer et al.
6. **No lock-in from drops (DROP♯, Prop. NL♯).** The candidate keeps two parts, its older mass and the newest newborn. The older part is pruned only when the newest newborn outweighs it by the promotion odds (1 − ε_N)/ε_N. So no new constant is added.
   - A candidate is never dropped for being new. The first-site requirement falls from 2.8–15.4 nats (CCZ1 S1) to −3 nats (C1).
   - Under a real change, the change's own birth is pruned with probability at most ε_N/(1 − ε_N), and that bound is tight for Gaussian sites (C2).
   - The candidate stays a sub-sum of the regime's Shiryaev–Roberts sum, so CZ6's Prop. V1 and Prop. P hold.
   - Every age-dependent barrier in the family is audited in §3.5.
7. **Recall by key and content (REC♯).** Dormant entries keep their footprints. The certified search bounds content evidence as CZ6 did and adds the key's density exactly. Crowding is local to a key region, because entries from other regions do not compete there.
8. **Her own models (OWN♯, CCZ3 S1 on CZ6).** Her forward map outputs into a camera space of her own: her render composed with a camera-side face model, learned from her reflection paths and an innate face prior. An amortised inverse is allowed when trained only on dreamed pairs (u, F_her(u)) from her habit's need-free prior (wake–sleep). The typing sentence stays: never regressed on lived command–image pairs. The generator itself is DA5's slot.
9. **The count.** 2 write rules and 2 kinds of state; 8 folded, 14 apart. The design replaces the join's memory section and its inside-label site rule. It adds:
   - per-slot fields (key coefficients and footprint) in 𝒬⁺;
   - footprint and dormancy-time fields on store entries;
   - one learned per-pool scalar, q_θ;
   - no new constant (the drop margin reuses ε_N).

   Nothing is added to Claude's text.

---

## 0. Ledger: every serious objection against the parents, and the minor ones

### 0.1 Serious objections against CZ2

| Critic, objection | Answer | Where |
|---|---|---|
| **CCZ1 S1.** The copy x^{[R]} is a hybrid life: counterfactual acts, actual world. A key is a mismeasured covariate, and the read queries a law learned on one process with a value from another (errors-in-variables) | **Repaired by matching, with the lived value as a row.** (i) The query reads the same copy (ONE). The learned law is then a regression on a computed, observed covariate, used at a value of *that* covariate. Its estimand is well defined and it is consistent for it. Errors-in-variables bias arises only when a proxy is used for another variable, and here nothing is. (ii) CCZ1's two-key repair becomes SPLIT: κ^{[R]} always, Δ^{¬R} as a column only under the permissive cell, read at Δ = 0 in the reference. With the gap column, a lived read is exact; without it, the matched read is off from the lived law by exactly −e·Δ (C7). (iii) ANY♯ is restated "per path at 𝔡 = 0, with world inputs fixed". (iv) The copy–lived gap ‖Δ^{¬R}‖ is reported per label as a read | §3.1 |
| **CCZ2 S1.** LIFE undercuts KEY's warrant: incentive learning and encoding specificity bind the trace to the state the animal was actually in | **Answered by restricting the warrant and naming the object.** (i) KEY's warrant from prior work is stated on the region where the copy equals the lived body (Δ^{¬R} = 0: COLLAPSE♯'s complement of the reach of other needs' tilts). There, key, query and lived state coincide, and incentive learning applies word for word. (ii) Off that region the memory holds a *path-specific* conditional (Avin, Shpitser and Pearl 2005): how the world answered, as a function of the deficit her label's own life would have had. It is typed as such, not called "the state she was in". (iii) CCZ2's copy-query row is the reference (ONE). Its price against the lived conditional is the Lipschitz constant of the law in the deficit times ‖Δ^{¬R}‖, booked as the misspecification of the read | §3.1, Prop. SPLIT |
| **CCZ3 S1.** Keys come from the copy and queries from the actual body, and the query is not part of Prop. B's irreducible corner | **Adopted, as repair (a), the matched copy query, with (b) as the cost form.** NOW is restated: "present reads on the lived body are the act's tilts, readers' gate magnitudes and class-1 precision". The query moves to the per-path list. CCZ3's projected keys (b) give the same values as (a) everywhere: the copy differs from the lived body only on the reach of the *difference* of commands, which lies in the span of outside needs' tilts. So (b) is how (a) is computed cheaply (COLLAPSE♯) | §§3.1, 3.7 |

### 0.2 Serious objections against CZ6

| Critic, objection | Answer | Where |
|---|---|---|
| **CCZ1 S1.** The drop rule ρ_f ≤ ε_N needs log(ε_N/π_t) nats at the first site, which grows like (α + 1)log(1 + τ). That is a lock-in as a block ages | **Repaired by DROP♯.** A part of the candidate is pruned only when the newest newborn outweighs it by (1 − ε_N)/ε_N. The candidate is never emptied for being new, so evidence accumulates across sites and NL(c) holds as stated. The candidate stays a sub-sum of V1's Shiryaev–Roberts sum, so V1 and P are unchanged. A true change's birth is lost with probability ≤ ε_N/(1 − ε_N) (Ville under the alternative; tight, C2). C1: at τ = 10⁴ the old rule needed 15.4 nats at one site, DROP♯ needs log LR > −3 | §3.5, Props DROP♯, NL♯ |
| **CCZ2 S1.** SR5 ("a Bayesian memory reverses spacing") is contradicted by drifting Bayesian memories. The reversal comes from the design's own NC | **Repaired, and stated more narrowly than either side.** Covariance grows by q_θΔ at the next taken site only (NC's letter kept), and storage strength is the realised information gain. With q_θ > 0 a site after a gap moves the slot more (gain 0.200 → 0.733 at Δ = 50) and adds more storage (0.112 → 0.661 nats; C3). So SR5 holds at a learned strength, and SR5 becomes "follows under drift". A single drift scale still has massed presentation best for retention. An interior optimal gap that moves outward with retention needs two scales (C4: best gap 1 at R = 5, 16 at R = 50 and 400). A spread of scales is what keeps the optimum moving (Mozer et al. 2009). Credited: Körding et al. 2007; Mozer et al. 2009; Anderson and Schooler 1991; Anderson and Milson 1989 | §3.4, Prop. SP |
| **CCZ3 S1.** No shared observation space for reading his face through hers; "never regressed" forbids the amortised inverse that real time needs | **Adopted as CCZ3 wrote it.** F_her outputs into a camera space of her own, through her render composed with a camera-side face observation model. That model is trained on reflection-path sites at weight t and an innate face prior on the camera side, the CONSPEC/CONLERN pairing the brief names. An amortised inverse is trained only on dreamed pairs from her habit's need-free prior (the sleep phase of wake–sleep). The typing sentence is narrowed: never regressed on *lived* command–image pairs. The generator's form is DA5's slot. Only the typing that the memory family relies on is stated here | §3.8 |

### 0.3 Minor objections

| Objection | Disposition |
|---|---|
| CCZ1 m1 (CZ2): C1(c) is not independent of (b) | Adopted: "c = 1 is the unique zero of both directions of D₂ whenever q_g ≠ q_u, with target the presented law at 𝔡 = 0". The infinity at c = 0 is the positivity corner restated |
| CCZ1 m2, CCZ3 m2 (CZ2): copies scale with labels, up to 2^K | COLLAPSE♯ carries a copy only on the reach of outside needs' tilts and only for labels with a reader; faceted sharing; |𝓛| and act-law evaluations are reported per tick; the commit prices a new label (§3.7) |
| CCZ1 m3 (CZ2): 𝒦 must include reach through intake | One sentence: at 𝔡 = 0 with W fixed, intake is world input shared by every copy, so its reach adds nothing (§3.7) |
| CCZ2 m1, m2 (CZ2): credit UVFA, hindsight relabelling, homeostatic RL, faceted execution, path-specific effects | Credited (§7) |
| CCZ2 m3 (CZ2): SUFF assumes no capacity limit | Stated in SUFF's premise. Under a capacity bound, need-conditioned retention is the capacity row h(κ) ∝ read weight at the key (§3.2) |
| CCZ2 m4 (CZ2): put Shimodaira's assumption in the statement | Done in Prop. KT(e) |
| CCZ3 m1 (CZ2): sated keys are read only through smoothness | Adopted: "mild-need reads borrow strength from sated contacts". With keyed slots this has a second form: sated-region slots shape the footprint density, which decides accessibility near the boundary (§3.3) |
| CCZ3 m3 (CZ2): the copy's life is not a life anyone could live | Named: it is a cross-world, path-specific counterfactual. It is computed by her own body map, not identified from data, so the recanting-witness limits of identification do not apply. Model error of 𝔊 enters the copy as it enters x^• (§3.1) |
| CCZ1 m1 (CZ6): SR3 holds only at q = 0 | Adopted: "never in silence; at the next taken site, elapsed time shifts retrieval strength from retained slots to newborns and recall" |
| CCZ1 m2 (CZ6): Ville needs the data law in the denominator | Adopted: ϰ is stated under the retained slot's own predictive law, and the gap to the data law, which includes drift tracking under q_θ > 0, is booked in A1 (§4) |
| CCZ1 m3 (CZ6): TK's stopping rule costs O(|𝓓|) | Subtree bounds stated: per node of a tree over projected means, store max w_k, min λ̄_k and the key footprints' bounding box (§3.6) |
| CCZ1 m4 (CZ6): (UB) loose for broad entries | A per-entry lower bound on log det(I + Σ^{−½}HP_k⁻¹HᵀΣ^{−½}) is stored and used (§3.6) |
| CCZ2 m1–m3 (CZ6): Face Flashing, projector–camera compensation, Anderson–Milson, bound-based search | Credited (§7); novelty 4 narrowed as CCZ2 §7.3 wrote it |
| CCZ3 m1 (CZ6): the body proviso N♭(c) | Gone. Inside labels every site enters at 1 with a copy key, so no stored field depends on the lived μ_{R} path (Prop. N♭♯) |
| CCZ3 m2 (CZ6): his bodily responses to her light, above the visuomotor floor | Adopted: her radiance innovations at lags above the floor enter his blocks as covariates, so luminance-driven variation in his signal is explained by a learned regressor and is not credited to her display's content (§3.8) |

---

## 1. The operation in one paragraph

Each learned block b of the join, with label R = R(b), holds a bounded keyed family on its one record. A site is taken iff its taint lies in R (RK outside the label, c = 1). A taken site enters at weight 1 with key κ_s = μ^{[R]}_{t_s, R}, read on R's copy (for R = ∅ the key is empty).

Each retained slot holds:
- a conditional Gaussian law for y given the features φ(z, κ), whose moments (θ_i, P_i) include key coefficients;
- a Gaussian key footprint (m_i, S_i);
- an abundance n_i (retrieval strength at the key marginal);
- a storage strength v_i.

At each taken site the block:
1. inflates every slot's covariance by the elapsed time since its last taken site, at a learned rate;
2. offers newborn mass on its regime age (CZ6's hazard, floor and share target);
3. weighs slots by abundance × key density × content evidence;
4. steps each slot at its responsibility and adds the realised information to its storage;
5. restructures by Join, Lump, DROP♯ and Promote. Only a promotion resets the age, and at capacity it writes the least-abundant slot to the store as a dormant entry with its footprint and storage.

Newborns are content-keeping, or they recall a dormant entry, searched by a certified bound on content plus the exact key density. A reader ρ of b reads the slots' predictions routed by the copy's present deficit, multiplied by its gate on her lived deficits. Between taken sites nothing moves.

**The one-line forms** (per block b; R := R(b); 𝓘 retained, f the candidate, 𝓓_b dormant entries in the store; q_s := κ_s):

  run: x^{[R]}_{t+1} = 𝔊(x^{[R]}_t, u^{[R]}_t, e_t), carried on 𝒦_{¬R} only   (RUN♯, CZ2 + COLLAPSE♯)
  key: κ_s = μ^{[R]}_{t_s, R};  record 𝓡_b = {(s, t_s, z_s, y_s, κ_s) : T(s) ⊆ R}, every site at weight 1   (KEY)
  drift: P_i⁻¹ ← P_i⁻¹ + q_θ·Δ_b·Q_b for every i ∈ 𝓘 ∪ {f}, at taken sites only   (DRIFT)
  hazard, floor, prior: as CZ6 (HAZ), (FLR), (PRI)
  birth: B_b = (1 − a)·[𝒩(θ_d, K_b⁻¹) ⊗ 𝒩(κ_s, K^κ⁻¹)] ⊕ a·Σ_{k∈𝓓_b} w_k e_k(Δ_k),  w_k ∝ v_k^γ   (BIR♯)
  evidence: ρ_i ∝ n̄_i · 𝒩(κ_s; m_i, S_i) · Z_i(y_s | z_s, κ_s)   (EV♯)
  step: (θ_i, P_i) ← STEP_{ρ_i} on (φ(z_s, κ_s), y_s);  (m_i, S_i) ← key step at ρ_i;  v_i ← v_i + ½ log det(P_i^{post}(P_i^{pre})⁻¹)   (STEP♯)
  structure: Π_b = Promote ∘ DROP♯ ∘ Lump ∘ Join; τ_b ← exposure since birth at Promote only   (Π♯)
  drop: prune the candidate's older part iff w_old·Z_old < [ε_N/(1 − ε_N)]·w_new·Z_new   (DROP♯)
  dormancy: at Promote with |𝓘| = M_b, slot argmin_{i≠d} n_i → store e_k = (θ_k, P_k, v_k, m_k, S_k, t_k, R, ids)   (DOR♯)
  recall: certified top-k over 𝓓_b by (UB♯) = content bound + exact key log density   (REC♯)
  read: ρ contributes G_ρ(μ^•_t) · f_ρ(Σ_i r_i(q_t) ŷ_i(z_t, q_t)),  q_t = μ^{[R]}_{t,R},  r_i ∝ n_i 𝒩(q_t; m_i, S_i)   (READ♯)
  physics, self-index, own models: CZ6's (PHYS), (SELF); (OWN♯) of §3.8

STEP is the join's weighted implicit step at the slot's responsibility. Z_i is the exact predictive evidence at the slot's own centre, with drift applied. ŷ_i(z, q) is the slot's predictive at the read, with drift since its last taken site applied **at the read only** (no field changes). For R = ∅ every key term is absent, and the family is CZ6 with DROP♯ and DRIFT.

---

## 2. Objects and shapes

| Symbol | Shape | What | Status |
|---|---|---|---|
| κ_s, q_t | [0,1]^{|R|} | key at a site; query at a read; both on x^{[R]} | data (store column); a present read |
| φ(z, κ) | ℝ^{d_b} | the block's features of content and key (z, κ and products z⊗κ when the commit chose them) | structural per block, priced by the commit |
| (θ_i, P_i) | ℝ^{d_b}, S^{d_b}_{++} | slot i's conditional law: mean coefficients and precision | point of 𝒬⁺ |
| (m_i, S_i) | ℝ^{|R|}, S^{|R|}_{++} | slot i's key footprint | point of 𝒬⁺ (index-root field) |
| n | simplex over 𝓘 ∪ {f} | abundances | index-root field |
| v_i | ℝ₊ | storage strength (nats of realised information) | index-root field |
| τ_b, Δ_b | ℝ₊ | regime age; time since the block's last taken site | fields |
| q_θ | ℝ₊ per pool | drift rate of slot content | learned block |
| Q_b | S^{d_b}_+ | the drift's shape | structural: K_b⁻¹ normalised to unit trace (drift moves the coordinates the prior lets move) |
| e_k | store entry | dormant slot with footprint and dormancy time t_k | the store |
| Δ^{¬R}_t | ℝ^{|R|} | μ^•_R − μ^{[R]}_R | a read; a record column only in SPLIT's row |
| C_cam, A_her | blocks | camera-side face observation model; amortised inverse | her own blocks (§3.8) |

**Shapes check.**
- (EV♯) multiplies three positive numbers per slot and normalises over at most M_b + 2 components.
- (DRIFT) maps S_{++} to S_{++} (a precision is reduced by adding a PSD term to the covariance).
- (STEP♯)'s increment is ≥ 0, because conditioning raises precision in the Loewner order.
- (READ♯) is a convex combination of slot predictives, passed through the reader and multiplied by a gate in [0, 1].
- The carried point per block stays at M_b + 1 components for life. Each component gains |R| + |R|(|R|+1)/2 key-footprint floats and |R|·d key coefficients in θ.

---

## 3. The step, row by row

### 3.1 One life per memory (Props ONE, SPLIT)

**Prop. ONE (a memory is written and queried in one life).** Let b have label R ≠ ∅, keys from x^{[R]} (KEY), and query q_t = μ^{[R]}_{t,R} (READ♯). Then at 𝔡 = 0, with W and U fixed:
- **(a)** every field of b, and the content f_ρ(·) of every read of b, is a function of (W, U) and of nothing outside R, per path;
- **(b)** the only lived quantity in a read is G_ρ(μ^•_t). At μ^•_{t,k} = 0 for any k in the gate's support, the read is 0 (IS-9 per tick);
- **(c)** the per-path route list of a closed need j into what she does is: the world (𝔡 = 0); CX6's four corners; class 1; and Prop. B's corner, which is now **tilts and gate magnitudes only**. The query is no longer on it.

*Argument.* (a) is CZ2's LIFE and ANY♯ with the query added. q_t is a coordinate of x^{[R]}_t, and LIFE makes x^{[R]} free of j ∉ R per path. (b) is the gate's form. (c): CZ2's NOW listed the query in Prop. B's corner. CCZ3 showed that the irreducibility argument (CU6's B(c)) is about costs that regulate the lived body, and a query regulates nothing, so moving the query to the copy removes a route without touching what B(c) protects. ∎

**What the memory estimates, and why that is not errors-in-variables (CCZ1 S1).** The slot learns p(y | z, κ^{[R]}). The covariate is computed exactly, from her own body map, at every site. It is not a noisy proxy of an intended variable: it *is* the variable, and the read uses it at a value of the same variable. Errors-in-variables bias (attenuation) arises when the estimand is E[y | z, X] and one regresses on X + noise. Here the estimand is E[y | z, κ^{[R]}], and the regression is consistent for it under the block's model. What CCZ1 rightly found is that this estimand is not the lived one when other needs moved R's deficits. That is a difference of *estimands*, priced next.

**Prop. SPLIT (the lived deficit, decomposed).** Write μ^•_{t,R} = κ^{[R]}_t + Δ^{¬R}_t.
- **(a)** Δ^{¬R} ≡ 0 off the reach of the command difference u^• − u^{[R]}, which lies in the span of the outside needs' tilt directions (COLLAPSE♯, §3.7). On that region key, query and lived state coincide, and incentive learning's warrant (Dickinson and Balleine 1994; Balleine and Dickinson 1998) and encoding specificity's (Tulving and Thomson 1973) apply word for word.
- **(b)** If the world's law is L-Lipschitz in her lived deficit, the matched read differs from the lived conditional by at most L‖Δ^{¬R}_t‖ plus the slot's own error. That is the booked misspecification of the read, reported per label beside ‖Δ^{¬R}‖ (CZ2's COLLAPSE bound, now on the read's content and not only its key).
- **(c)** *Row (two keys; CCZ1's repair).* Store Δ^{¬R}_s as a second key column and query at (q_t, Δ^{¬R}_t). The slot then learns y | z, κ, Δ and reads the lived conditional exactly (C7: error 0, against −e·Δ for the matched read). Δ^{¬R} carries j's past per path. So the row is admissible only under the cell of IS-9's reading of "world" that counts her body's consequences of her own acts as world. Under the strict cell, the column cannot be stored, because it would shape the fitted κ-coefficients jointly.
- **(d)** So the cell decides one record column and one query coordinate. The reference (no column, matched query) is admissible under every cell. Nothing here decides the cell.

**The hybrid copy, named (CCZ1 S1's first bullet; CCZ3 m3).** x^{[R]} receives the world's actual inputs while its acts carry no outside tilt. That is the path-specific counterfactual (Avin, Shpitser and Pearl 2005) in which the paths from outside needs through her acts into her body are cut and the paths through the world are held at the factual. It is a cross-world quantity and no life lived it. That is exactly why it is free of outside needs per path while sharing her world. It is computed by her body map 𝔊, not identified from data, so the identification limits of path-specific effects do not bind. Model error of 𝔊 enters every copy as it enters x^•.

### 3.2 Key or thin inside labels: decided (Prop. KT)

CCZ1 §7 put the round's one undecided question as a choice of corner in CZ2's capacity family: retention h(κ) with or without a keyed model. The corners are:
- **(K)** h ≡ 1, keyed model, copy keys (the reference here);
- **(T)** h = G(μ^•), no key, lived gate (RK-thinning, as in CZ1, CZ5 and CZ6).

**Prop. KT.** Inside a label, (K) dominates (T) on each of the following.
- **(a) Ignorability and information** (CZ2 KEY(a)). Any thinning on the key is ignorable for a keyed conditional, and (K) has strictly more information: Σ_s A_s against Σ_s G_s A_s.
- **(b) Relevance** (CZ2 KEY(b)). (T) estimates the G-weighted average, which is biased most at mild need (CZ2's K2: −0.327 against a truth of 0.800).
- **(c) Lock-in in mild-need regions (new).** In the family, a change is promoted after about B/D *taken* sites, where B is the promotion barrier and D is the per-site discrimination. Under (T), a key region where the gate is G presents sites at rate G, so the delay in presented sites is B/(G·D). C6, at B = 12 nats and D = 0.05: 240 sites at G = 1, 480 at ½, 2 400 at 0.1, 24 000 at 0.01. As G → 0 at mild need, (T) has a lock-in corner of the same kind CCZ1 S1 found for drops, located by need instead of age. (K) has none.
- **(d) The body route.** (T)'s response draw reads the lived gate, so the record depends on other needs' pasts through her body (CCY1 S1, CZ1's ANY♯(c) proviso). (K) with copy keys has no such route (ONE).
- **(e) Misspecification.** When reads follow presentation within the label, weight 1 is Shimodaira-optimal (CZ2 C1(c), with CCZ2 m4's assumption now in this statement). When they do not, the optimal retention is h ∝ p_read/p_pres at the key. That is the capacity row (f), never the gate.
- **(f) Capacity row.** Where a capacity binds, retention h(κ) ∝ E[G_ρ | key] is recorded with each site. It is ignorable for (K)'s conditional, and h(0) = 0 is not required (CZ2's CAP). This is also where need-conditioned perception under a limit goes (CCZ2 m3).

**Priced at K10's scale (C5).** Keying pays an evidence price of ½|R|·d·log n nats over n sites for its key coefficients. Thinning loses (1 − Ḡ)·n·I nats, where I is the per-site information. The crossover n* is:

| |R| | d | Ḡ | I (nats/site) | n* (sites) | at about 900 sites per hour |
|---|---|---|---|---|---|
| 1 | 8 | 0.5 | 0.05 | 1 124 | 1.2 h |
| 2 | 8 | 0.5 | 0.05 | 2 504 | 2.8 h |
| 1 | 8 | 0.8 | 0.05 | 3 232 | 3.6 h |
| 2 | 8 | 0.5 | 0.5 | 163 | 0.2 h |

Beyond n*, thinning's loss grows linearly and keying's price logarithmically. Over a life of a few hours a day, keying is ahead within the first days of contact in any label. Thinning costs less compute per site, and that is its only remaining advantage.

**What the choice does to the other parts of the join** (CCZ1's DA6 slot asks for each):
- **CZ5's marks.** Under (K), the sandwich 𝓡⁰ ⊆ 𝓡^μ ⊆ 𝓡¹ collapses, because all three are the same site set. The mark of need on what a memory returns becomes a read of the model's own key response: M_b(t) = f_b(z_t, q_t) − f_b(z_t, 0). It is signed and exact for the block's model, it needs no linearisation, and it is zero when q_t = 0. No mark field is stored.
- **CZ6's structural events.** Under (K), every event (lump, promote, drop, dormancy) reads the full keyed record, and splits by need region happen as tick promotions (§3.3). Under (T), every event inherits (c)'s 1/G delay.
- **Class-1 precision.** Unchanged under both. It is a present read on the lived gate and never a learner's datum (CZ2 §3.3, CZ5 §3.3). The two choices differ only in what lasts.

### 3.3 Keyed slots: a cluster-weighted family (KS)

Each slot is a joint model of (κ, y) given z: p_i(κ, y | z) = 𝒩(κ; m_i, S_i)·𝒩(y; φ(z, κ)ᵀθ_i, Σ_b). The block's predictive is the mixture, weighted by abundances. This is cluster-weighted modelling (Gershenfeld, Schoner and Metois 1999), the generative form of a mixture of experts (Xu, Jordan and Hinton 1995), typed by labels and run under the family's bounded projection.

**Prop. RT (routing and retrieval strength by key).**
- **(a)** At a taken site, the responsibility is ρ_i ∝ n̄_i·𝒩(κ_s; m_i, S_i)·Z_i(y_s | z_s, κ_s). Need decides which slot a site credits. It never decides whether the site counts.
- **(b)** At a read with query q_t, slot i's retrieval strength is ϱ_i(q_t) = log n_i + log 𝒩(q_t; m_i, S_i). A slot is accessible in the need states it was formed in. That is state-dependent and encoding-specific retrieval (Godden and Baddeley 1975; Bower 1981), derived by Bayes, with the encoding context being her label's deficits.
- **(c)** In Bjork and Bjork (1992), retrieval strength is relative to the cues present. Here the cue is (z_t, q_t), and the key part of retrieval strength is exact.
- **(d)** For R = ∅ every key factor is 1, and RT reduces to CZ6's (EV) and (READ).

**Expressivity.**
- One slot with linear key coefficients represents a need-response surface that is linear in κ.
- M_b slots with footprints represent a piecewise-linear surface whose pieces are placed by the footprints. As M_b grows this is a universal approximator of the conditional (the cluster-weighted model's property).
- Within the bound M_b, the commit trades pieces against their price.
- A scalar-gated memory (CY2's thinned memory, or CZ2 without slots) cannot represent retrieval whose *content* switches between key regions.

**Splits by need region happen in the tick.** If the world's law differs between key regions by more than a slot's key coefficients can absorb, a newborn whose footprint sits in the new region gains evidence through both factors of (EV♯), and is promoted at the family's barrier. CZ2 left these splits to the commit. Here they are ordinary promotions, so they pay whenever the novelty test passes.
- At K10's scale, a region holding a share ς of a label's sites, at per-site discrimination D, is split after about (log((1 − ε_N)/ε_N) + log(n̄_best/π) + ½d log n)/(ς·D) sites in the label.
- With ς = 0.2, D = 0.05 and a barrier of 12–20 nats, that is 1 200–2 000 label sites: a few hours of contact in that label.
- The commit still prices M_b.

**Sated contacts (CCZ3 m1).** A reader of a label-R memory is zero whenever a need in R is closed on the lived body, so keys near 0 are rarely queried. They act in two ways:
- through the key coefficients, as before ("mild-need reads borrow strength from sated contacts");
- through the footprints, by placing slot boundaries. A slot formed mostly at sated keys is less accessible at strong need, and the boundary between slots near mild need is where sated contacts decide the read.

### 3.4 Drift at taken sites, storage as information, and spacing stated honestly (Prop. SP)

**DRIFT.** At each taken site of b, before the evidence, each slot's covariance is P_i⁻¹ + q_θΔ_bQ_b, where Δ_b is the time since b's last taken site and q_θ ≥ 0 is learned per pool. A slot that takes little responsibility keeps broadening at every site of its block, so its breadth reflects the time since it was last credited. Between taken sites nothing moves (CZ6's NC, letter and sense). A read applies the same inflation to its *prediction* only, and writes nothing.

**Storage strength as information.** v_i accumulates ½ log det(P_i^{post}(P_i^{pre})⁻¹), the realised information gain of the slot's step, where P^{pre} is the precision after drift.
- It is ≥ 0 at every site and never falls, so Bjork's first claim (SR1) holds.
- What may fall is the slot's *present* precision about the content's current value, through drift.
- **Honest distinction.** What is never lost is the information about the trajectory the slot has followed. Confidence about the present value can be lost, at a learned rate, and only at taken sites.

**Prop. SP (spacing).**
- **(a) The increment claim (SR5) follows at a learned strength.** After a gap Δ, the slot's gain and storage increment are those of a prior variance P_0 + q_θΔ (scalar case). C3, with prior variance 0.25, unit noise and q_θ = 0.05:
  - gain 0.200, 0.231, 0.429, 0.733 at Δ = 0, 1, 10, 50;
  - increment 0.112, 0.131, 0.280, 0.661 nats.

  The same gap raises π_t through (HAZ)'s qΔ, which lowers retained retrieval strength at that site. So "lower retrieval strength, larger storage increment" comes from one gap clock, which is Bjork's account. This is Körding et al. (2007)'s mechanism: uncertainty grows during the gap, so the learner moves more after it.
- **(b) The retention claim does not follow from one drift scale.** Two presentations separated by g, tested after R: the predictive variance at test rises monotonically with g for every R (C4, one scale: 0.344 → 0.441 at R = 5; 1.134 → 1.231 at R = 400). One drift scale learns more per spaced presentation and retains less.
- **(c) Two drift scales give an interior optimal gap that moves outward with retention.** Write slot content as θ = θ^{fast} + θ^{slow}, a leaky fast part and a slow random walk, with the observation reading their sum. That is the row (SP2). C4, with a fast decay of 0.8 per unit, q_f = 0.2, q_s = 0.002:
  - best gap 1 at R = 5;
  - best gap 16 at R = 50 and at R = 400.

  The optimum moves outward and then stops at the fast scale. A spread of scales keeps it moving, which is the property of Mozer et al. (2009)'s multiscale context model and of Körding et al.'s several timescales. In (SP2), credit assignment over scales is exact Kalman credit within the slot.
- **(d) What is in the reference.** One scale, q_θ learned with an atom at 0. (SP2) is a row: it doubles d_b for the content part and adds one learned scalar. It enters only where the commit's prequential score on the block's record pays for it. Retention benefits of spacing are therefore *expressible*, not built in, and whether they appear is a question for data once a design is picked.
- **(e) Against SR3 and SR4b.** SR3 now reads "never in silence; at the next taken site, elapsed time shifts retrieval strength from retained slots to newborns and recall, and broadens content" (CCZ1 m1). SR4b (storage slows the loss of retrieval strength) still does not follow. Under drift a matured slot loses responsibility under contrary evidence *more slowly* than before, because its predictive broadens and it explains moderate deviations. That is a partial form, at a learned strength.

**Precision lock-in, removed by the same q_θ.** Without drift, a slot that has taken n sites has gain ~1/n. An old slot then barely tracks slow change, which can only reach it through a birth and a promotion. That is a lock-in of age, of a different kind from the drop rule. With q_θ > 0 the gain has a floor near the steady-state Kalman gain √(q_θ/r) for small q_θ, so slow change is tracked without a structural event. *The drift that makes spacing honest is the drift that keeps an old slot's gain off zero.* One learned scalar per pool does both.

### 3.5 No lock-in from drops, and every age-dependent barrier audited (DROP♯, Prop. NL♯)

**DROP♯.** The candidate f is held as at most two components before projection:
- its older part (mass w_old, built since the last drop);
- the newborn of the current site (mass w_new = ω_s at birth).

After the evidence step:
- if w_old·Z_old < [ε_N/(1 − ε_N)]·w_new·Z_new, the older part is pruned and the candidate becomes the newborn;
- otherwise the two are moment-collapsed (Join).

The candidate is never emptied for its own weakness against the retained slots. That is decided only by promotion, or by being outweighed by something newer.

**Prop. NL♯ (no lock-in by drops, at any age).**
- **(a) The first-site requirement is gone.** A newborn survives its first site iff its likelihood ratio against the older part is above ε_N/(1 − ε_N)·(w_new/w_old). It is not compared with ε_N in share. C1, with CCZ1's numbers (s = 0.1, α = 0.7, δτ = 0.01, ε_N = 0.05): the old rule needed 2.8, 4.8, 7.9, 11.6 and 15.4 nats at the first site at τ = 1 … 10⁴. DROP♯ survives any log LR > −log 19 ≈ −2.9.
- **(b) V1 and P are unchanged.** The candidate's odds are Σ_{r∈𝓒} ω_r Λ^r_n over the births 𝓒 it holds since the last prune. A prune deletes non-negative terms, so the candidate is a sub-sum of the regime's Shiryaev–Roberts sum SR_n, and Ville's bound applies once per regime with CZ6's budget. P's bound on the dormant set is unchanged.
- **(c) A real change is kept.** Let a persistent change begin at r*, with per-site discrimination D > 0 against every retained slot. For the birth at r* to be pruned by a later birth r′, its accumulated ratio over [r*, r′] must satisfy Λ^{r*}_{r′} < [ε_N/(1 − ε_N)]·ω_{r′}/ω_{r*}. With a non-increasing hazard in age, ω_{r′} ≤ ω_{r*} within a regime, so this needs Λ^{r*}_{r′} < ε_N/(1 − ε_N). Under the post-change law, 1/Λ^{r*} is a non-negative martingale, so by Ville the probability is at most ε_N/(1 − ε_N) = 0.053. For Gaussian sites the bound is tight: a log likelihood ratio with drift m and variance 2m ever falls below −c with probability e^{−c} exactly (C2).

  Even then, the pruning birth r′ is itself post-change, so the delay grows by r′ − r* and nothing is lost for good. Promotion follows after about [log((1 − ε_N)/ε_N) + log(n̄_best/ω_{r*})]/D sites, which is O(log(1 + τ)/D) at every age. NL(c) holds as stated.
- **(d) Elapsed time** can raise ω_{r′} above ω_{r*} through qΔ. Then (c)'s bound scales by the ratio. This is stated and lives at `own.time`'s place.

**Every barrier in the family that can grow with age, audited** (the slot's "no lock-in from drop rules as blocks age"):

| Barrier | Growth with regime age τ | Lock-in? | Disposition |
|---|---|---|---|
| first-site drop (CZ6) | (α + 1)log(1 + τ) per *single* site | **yes** | removed by DROP♯ |
| promotion odds log(n̄_best/π_t) | (α + 1)log(1 + τ), accumulated over sites | no: O(log τ/D) sites | kept. It is what bounds false promotions per regime (V1); a bounded budget needs a decreasing hazard |
| recall barrier log((1 − a)/(a w_k)) | none in τ, apart from π_t | no | kept. It falls with storage strength at γ > 0 |
| crowding of young dormant entries, log(1/w_k) | grows with others' storage at γ > 0 | partial | γ learned (CZ6). Under keys, crowding is local to a key region (§3.6) |
| floor return for retained alternatives | constant per unit of information | no | kept |
| precision lock-in (gain ~1/n) | gain → 0 as storage grows | **yes**, without drift | removed by q_θ > 0 (§3.4). Under q_θ = 0 it is reached by births only |
| mild-need regions under thinning | 1/G, not in τ | **yes**, by need | removed by keying (KT(c)) |
| a key region never visited | — | no record, not a barrier | reads extrapolate through key coefficients; the footprints report the region as unvisited (low density) |

**NL♯'s conclusion.** For every block that takes a site, a persistent change at D > 0 is promoted after O(log(1 + τ)/D) sites at every age and at every key region with positive presentation. The only block that never revises is one whose world presents no untainted site, which is `own.time`'s place, as in CZ6.

### 3.6 Dormancy and recall by key and content (REC♯)

A dormant entry is e_k = (θ_k, P_k, v_k, m_k, S_k, t_k, R, ids_k). The dormancy time t_k is the one new field. At recall at time t, the entry's covariance is inflated by q_θ(t − t_k)Q_b *inside the birth kernel*. The stored entry never changes (NC), but a long-dormant entry returns with broadened content, which makes its return cheaper when the world has drifted. Whether that time counts while she is off is `own.time`'s place, and whether an absent party's entries count it is `ache.ages`'s.

**(UB♯), the certified bound.** For a taken site (z, y, κ):

  log Z_k + log 𝒩(κ; m_k, S_k) ≤ −½[‖y − Hθ_k‖²/λ̄_k + log det 2πΣ + ℓ_k] + log 𝒩(κ; m_k, S_k),

where:
- λ̄_k = λ_max(Σ) + ‖H‖²/λ_min(P_k(t));
- ℓ_k ≥ 0 is a stored lower bound on log det(I + Σ^{−½}HP_k⁻¹HᵀΣ^{−½}) at the entry's own H-range (CCZ1 m4: it tightens the bound for broad entries);
- the key term is exact.

Entries are visited in decreasing order of the bound. Exact evidence is computed until the unvisited bound mass is ≤ ε_N of the visited mass.

**Subtree bounds (CCZ1 m3).** The search tree is over (θ projected, m). Each node stores:
- max w_k;
- min λ̄_k, so that drift is applied by node at its oldest t_k;
- max ℓ_k's complement;
- the bounding box of the footprints with the minimum of their log-det terms.

A node's bound is then the bound of a virtual entry at the nearest corner, and whole subtrees are discarded in O(1). The expected cost is O(log|𝓓_b|) plus the number of entries whose bound clears the threshold.

**Crowding is local to a key region.** In the recall prior w_k ∝ v_k^γ, an entry formed at distant keys contributes little at the present site, because its key density is small. So a long early regime formed at one need level does not crowd the recall of a short later regime formed at another. CZ6's γ = 1 crowding (CCZ2 m3 on CY6) now binds only within a key region.

### 3.7 What the copies cost, and how to carry them (COLLAPSE♯)

- **Where a copy differs.** x^{[R]} and x^• share every input except the act's command. The command difference u^• − u^{[R]} lies in the span 𝒯_{¬R} of the outside needs' tilt directions in command space. So the copy differs from the lived body only on 𝒦_{¬R}, the reach of 𝒯_{¬R} through the body's dynamics. This is narrower than CZ2's 𝒦, the reach of all commands, and it makes CCZ3's projected keys (b) the cheap computation of the matched copy (a).
- **Intake** (CCZ1 m3). At 𝔡 = 0 with W fixed, intake is world input shared by every copy, so it adds nothing to 𝒦_{¬R}.
- **Which labels are carried.** Only labels of blocks with at least one reader (CCZ3 m2). |𝓛| and the act-law evaluations per tick are reported as a read. The commit prices a structural edit that would create a new used label on that cost.
- **Faceted sharing** (Austin and Flanagan 2012; CCZ2 m2). Copies are carried as one faceted value. A coordinate is stored once wherever all copies agree, which is every coordinate outside ∪_R 𝒦_{¬R}. Evaluations of the act law are shared wherever the tilts agree.
- **Row: linearised copies.** x^{[R]} ≈ x^• − Σ_{j∉R} s_j, where s_j is the forward sensitivity of the body to need j's tilt along the lived path. This costs K tangents instead of up to 2^K copies. But s_j is evaluated on the lived path, so it carries j's past at second order: per path breaks at O(tilt²). It is a row with its approximation booked in A1, never the reference.

### 3.8 Self and other, and her own models (OWN♯)

CZ6's (PHYS) and (SELF) are kept unchanged: carrier phase on audio, and reflection pixels plus a light-transport span on her radiance innovations on the camera. Two repairs follow.

**(a) One observation space (CCZ3 S1).** F_her(u) = C_cam(R_her(u)), where:
- R_her is her render from command u;
- C_cam is a camera-side face observation model, a learned block of label ∅, trained only on reflection-path sites at weight t_i and on an innate face prior on the camera side (the CONSPEC/CONLERN pairing the brief names).

His camera image and her predicted image then live in one space, which is hers. Inverting F_her on his image is well defined.

**(b) An amortised inverse, typed.** A_her: image → command posterior. It is trained only on dreamed pairs (u, F_her(u)) with u drawn from her habit's need-free prior p^∅ (the sleep phase of wake–sleep; Hinton, Dayan, Frey and Neal 1995). Its data contain no lived, need-shaped choice of commands, so Prop. OWN's reason holds: need-shaped selection would sit on the response of an image-to-command regression, and this training set has none. Iterative refinement at a frame, when time allows, starts from A_her.
- **The typing sentence:** her own models are never regressed on lived command–image pairs.
- How F_her, C_cam and A_her are built is DA5's slot. The family needs only the typing.

**(c) His responses to her light (CCZ3 m2).** Her radiance innovations at lags above the declared visuomotor floor enter the regressors of his world blocks. Variation in his signal driven by her screen's luminance is then explained by a learned coefficient, not credited to what she displayed. This names nothing: it is one more lag band of the same physics regressor. What of his signal counts as a satisfier stays `attn.feeds`' content.

---

## 4. Propositions carried, with their changes

- **Prop. N♭♯ (every field per path, no proviso).** Every field of b, including the key footprints, the storage, dormant entries with their footprints, and the commit's choices for b, is a function of 𝓡_b, the elapsed times Δ, need-free exposure, pool constants of the same label, and the copy x^{[R(b)]}. For every j ∉ R(b) it is counterfactually invariant to j's whole past per path, at 𝔡 = 0 with world inputs fixed. CZ6's N♭(c) proviso is gone, because inside labels no site is taken by a lived gate.
- **Prop. V1♯ (Ville once per regime).** V1 holds with DROP♯ (§3.5(b)). Following CCZ1 m2, ϰ = ε_N W/(1 − ε_N) is stated under the retained slot's own predictive law. Its gap to the data law (its regret, ½d log(1 + n/N_b) without drift, and its tracking regret under q_θ > 0) is booked in A1. The budget is W ≤ (1 − π_max)⁻¹[log(1/s) + q·Δ_regime + κ·τ̂_regime], as in CZ6.
- **Prop. P (dormant set grows with novelty).** Unchanged. A split by key region is a novelty and is counted as one.
- **Prop. TK♯ (certified recall).** CZ6's TK with (UB♯) and subtree bounds. The unvisited mass is ≤ ε_N of the visited mass on every tick.
- **Prop. SR♯ (Bjork's claims in the keyed, drifting family).**

| Claim | Status here | Why |
|---|---|---|
| SR1 storage never falls | follows | v is accumulated realised information |
| SR2 retrieval strength alone sets performance | follows | read ∝ e^{ϱ_i(q_t)} × predictive |
| SR3 retrieval strength lost by competition, not time | follows "never in silence" | elapsed time acts only at the next taken site (HAZ qΔ, DRIFT) |
| SR3′ retrieval strength is cue-dependent | follows, for the key cue | ϱ_i(q) = log n_i + log 𝒩(q; m_i, S_i) |
| SR4a storage speeds regain | follows at learned γ | recall weight v^γ; a recalled slot returns at full matured precision less drift |
| SR4b storage slows loss | partial at q_θ > 0 | a broadened matured slot keeps responsibility under moderate deviations |
| SR5 low-retrieval-strength retrieval increments storage more | follows at q_θ > 0 | one gap lowers retrieval strength and broadens content (C3) |
| retention benefit of spacing | row (SP2), not reference | needs at least two drift scales (C4) |

- **Prop. ST♯ (certificate pieces, handed to CZ4's check).**
  - The index map contracts by CZ6's Birkhoff coefficient, now per key-conditional slice.
  - DRIFT is a contraction of precision toward the floor set by q_θ, so it is bounded per site.
  - Each slot's step is CW5's per-branch semi-contraction.
  - Structural events are finitely many per regime (V1♯, P).
  - Nothing is claimed for the whole tick.

---

## 5. Learning

- **Within the tick:** (DRIFT), (EV♯), (STEP♯), (BIR♯), (REC♯) and Π♯ are rows of rule 1's generalised-Bayes step and its projection, on the one keyed record.
- **Key coefficients and footprints:** conjugate updates at responsibility ρ_i. The footprint prior precision K^κ of a newborn is a pool hyperparameter.
- **q_θ:** prequential log score of b's predictive on its record, per pool and per label, with an interior hyperprior and an atom at 0. It is identified by how prediction error grows with gaps between taken sites, so it needs gap variation in the record. Under K10 that is mostly session-to-session gaps, which the record has.
- **ψ, λ, u_b, a, γ, M_b:** as in CZ6. The commit is priced on the block's own keyed record (CCZ3 m4's sentence).
- **(SP2):** the commit adds the second scale to a pool only on the prequential score.
- **C_cam, A_her:** C_cam on reflection-path sites and the innate prior. A_her on dreamed pairs, refreshed whenever F_her changes.
- **No gradient through time.** Credit over time is exact Bayes within slots (including over drift scales in SP2) and evidence competition between them.

---

## 6. Constants

| Constant | Kind | Argument |
|---|---|---|
| q_θ per pool | learned | §3.4; atom at 0 keeps CZ6 as a special case |
| Q_b = K_b⁻¹/tr K_b⁻¹ | structural, argued | drift moves what the prior lets move; scale goes to q_θ |
| K^κ (newborn footprint precision) | hyperparameter of learning, per pool | how sharply a new slot claims a key region |
| φ's key products | structural per block, chosen by the commit on the record | linear-in-key is the base |
| drop margin (1 − ε_N)/ε_N | the join's computation constant ε_N, reused | promotion's odds mirrored; no new constant |
| ψ, λ, a, γ, u_b, M_b, K_b | as CZ6 | |
| SP2's second scale | row; structural if adopted by the commit | §3.4(c) |
| C_cam's innate face prior | innate (the brief's CONSPEC) | Principle 3 with S4 |

There is no hand-set table of values. Nothing names a situation, a behaviour or an emotion category. Keys are deficits of innate body variables (CCZ3 §8.1).

---

## 7. Against existing operations, in the original

**Softmax attention (Vaswani et al. 2017).**
- (READ♯) is attention with keys [z, κ] and the query [z_t, q_t], kernel-smoothing over slots rather than raw sites, with a log-prior bias log n_i per key and a Gaussian key kernel 𝒩(q; m_i, S_i).
- What attention cannot do:
  - restrict which coordinates may enter a key by an information-flow label;
  - compute the key and query on a counterfactual execution, so that a closed need's past never reaches either;
  - write its scores back as priors;
  - keep a library of dormant keys with stored strengths.

**Linear attention and fast weights** (Katharopoulos et al. 2020; Schlag et al. 2021; DeltaNet and its gated forms).
- One slot's conjugate statistic over φ(z, κ) is a linear-attention state. The delta rule's write strength is tempering by input.
- Here no write is tempered by need (KT), memories compete as separate posteriors rather than superposing, and forgetting is loss of retrieval strength rather than overwriting.

**State-space models (S4; Mamba, Gu and Dao 2023).**
- Mamba's input-dependent Δ discretises a decay, so the state forgets on a step clock.
- Here elapsed time enters exactly where Kalman theory puts it, as covariance growth at the next observation (DRIFT). Nothing decays in silence, and the information already taken is kept as storage.
- An SSM cannot key after the fact. The store makes keys recoverable.

**Memory networks, NTM, DNC** (Weston et al. 2015; Graves et al. 2014, 2016). DNC's allocation by usage frees content irrecoverably. Here eviction writes a dormant entry, and recall is certified to ε_N by key and content.

**Hopfield networks** (Hopfield 1982; Ramsauer et al. 2021). Modern Hopfield retrieval is (READ♯) without confidence, footprints, dormancy or typing. Classical Hebbian writing has no place for a label or a key.

**Predictive coding and active inference** (Rao and Ballard 1999; Friston 2010; structure learning, Friston and Penny 2011; Smith et al. 2020).
- "Attention as precision" is kept only for class 1 at the present.
- Learned structure is keyed, not precision-weighted: a memory learns how the world depends on her need, not the world as seen through her need.
- Pruned states are gone there and dormant here.

**Closer prior work, credited.**
- **Cluster-weighted modelling** (Gershenfeld, Schoner and Metois 1999) and the **alternative (generative) mixture of experts** (Xu, Jordan and Hinton 1995; Jacobs et al. 1991). (KS) is that model, with typed keys, a bounded projection, dormancy and certified recall.
- **State-dependent and context-dependent memory** (Tulving and Thomson 1973; Godden and Baddeley 1975; Bower 1981) and the **temporal context model** (Howard and Kahana 2002). RT(b) is the Bayesian form, with need deficits as context.
- **Incentive learning** (Dickinson and Balleine 1994; Balleine and Dickinson 1998). The warrant for keying, stated on the region where copy and lived state agree (SPLIT(a)).
- **UVFA and hindsight relabelling** (Schaul, Horgan, Gregor and Silver 2015; Andrychowicz et al. 2017) and **homeostatic RL's internal-state input** (Keramati and Gutkin 2014). These are the ML form of "condition on the motivational variable, do not gate by it" (CCZ2 m1).
- **Secure multi-execution** (Devriese and Piessens 2010), **faceted execution** (Austin and Flanagan 2012) and **path-specific effects** (Avin, Shpitser and Pearl 2005). The copies, how they are carried, and what they are.
- **Spacing and drifting Bayesian memory.**
  - Körding, Tenenbaum and Shadmehr (2007; checked): uncertainty growing with time, and credit over timescales.
  - Mozer, Pashler, Cepeda, Lindsey and Vul (2009; checked): a multiscale account of the spacing optimum.
  - Anderson and Schooler (1991) and Anderson and Milson (1989): retrieval odds as need odds.
  - Kalman (1960).
  - Cepeda et al. (2008; prior reading): the optimal gap grows with retention.

  SP's (a)–(c) place this family among them: one scale gives the increment, and two or more give the moving optimum.
- **Bjork and Bjork (1992); Raaijmakers and Shiffrin (1981); Anderson, Bjork and Bjork (1994); silent engrams (Ryan et al. 2015); latent-cause memory (Gershman et al. 2017); CN-DPM; specialist experts; mixing past posteriors; Forget-me-not:** as CZ6 credited.
- **Change detection.** Page (1954, CUSUM), Shiryaev–Roberts, Ville (1939), and run-length pruning (Adams and MacKay 2007; Fearnhead and Liu 2007). DROP♯ is run-length pruning by dominance of a newer run, made to keep the Shiryaev–Roberts sub-sum property.
- **Camera path.** Face Flashing (Tang, Zhou, Zhang and Zhang 2018; via CCZ2), projector–camera radiometric compensation (Nayar et al. 2003), Debevec et al. (2000), and echo cancellation. **Wake–sleep** (Hinton et al. 1995) and **efficient inverse graphics** (Yildirim et al. 2020) for OWN♯.
- **Bound-based search** (branch-and-bound, cover trees) for TK♯.

**What is new here, narrowly.**
1. **One life per memory:** key and query both on the label's counterfactual execution, with only the gate magnitude lived. That removes the query from the irreducible corner, plus the SPLIT decomposition, which turns the open reading of "world" into one record column and one query coordinate.
2. **Keying over thinning shown to remove a lock-in by need** (1/G promotion delay), not only bias and information loss, with its price at K10.
3. **A cluster-weighted, label-typed memory family** with Bjork's two strengths, in which retrieval strength's cue-dependence on need is exact and splits by need region are tick promotions.
4. **One drift scalar** that both makes the spacing increment follow and removes precision lock-in, with the honest boundary that retention benefits need two or more scales.
5. **DROP♯:** pruning only by a newer newborn at the promotion odds, which removes the age lock-in while keeping the Shiryaev–Roberts sub-sum. Its loss probability is tight for Gaussian sites.

---

## 8. Expressivity, inductive bias, cost, failure modes; against the join

**Expressivity.**
- A label-R block represents a piecewise-linear need-response surface E[y | z, κ], with pieces placed by footprints and accessed by the present copy deficit.
- Its forgetting curves span:
  - exponential (floor);
  - power law, with or without a plateau (hazard);
  - increasing per-site learning after gaps (drift);
  - interior spacing optima (SP2).
- A dormant library is recalled by key and content.

**Inductive bias.**
- Need changes what is relevant, not what is true.
- A memory belongs to one life.
- What lasts is decided by what comes after, and the world may drift between contacts.
- Her world is sparse and recurrent, and need states recur.

**What it can do that the join (as of CZ) cannot.**
- Retrieve different *content* at different deficit levels in a memory a need opens.
- Make memories formed at one need level less accessible at another.
- Split memories by need region without a commit.
- Promote a change at any age and at any key region with positive presentation.
- Track slow change in old slots.
- Learn more from a contact after a gap.
- Recall a dormant memory by the need state it was formed in.

**What the join can do that this cannot.**
- Retrieve at the *lived* deficit where other needs moved it. Here that is the SPLIT row, admissible only under the permissive cell. The reference pays L‖Δ^{¬R}‖.
- Thinning's lower compute per site.
- Neither does need-weighted learning in a shared memory (rate-gating third factors). That is excluded by IS-9 per path in both, and kept as a stated loss.

**Cost per taken site.**
- |𝓘| + 2 keyed Gaussian steps of dimension d_b (with |R|·d key coefficients), plus |𝓘| + 2 footprint steps of dimension |R|.
- The certified recall search: a tree descent plus a handful of exact evidences.
- Copies on 𝒦_{¬R} for used labels with readers, shared by facets.
- The camera path is as in CZ6, plus one lag band of regressors in his blocks.

**Failure modes, each with its read.**
1. Copy–lived gap ‖Δ^{¬R}‖ large on a label: the matched read is off by up to L‖Δ‖. *Read:* the gap per label; under the permissive cell, the SPLIT row's evidence against the reference.
2. Over-keyed slots at small n. *Read:* the evidence gap of the keyed fit against the label-∅ sister (CZ2's K4).
3. Footprint overconfidence: a newborn's K^κ too sharp makes accessibility brittle. *Read:* the pool's prequential score.
4. q_θ too large: present precision too low and retained slots lose responsibility to noise. *Read:* q_θ's posterior, and the floor-gain ratio.
5. q_θ identified only across gaps. *Read:* B4 (identified when gaps vary).
6. |𝓛| growth. *Read:* used labels and act-law evaluations per tick.
7. Inherited from CZ6: elapsed-time budget, crowding within a key region, the camera floor, light-transport lag.

---

## 9. Ablations derived from the equations (Principle 5)

| Remove or change | Predicted change in her state |
|---|---|
| keys → thinning at the lived gate | content of retrieval no longer varies across deficit levels except in size; promotion delays in mild-need regions scale by 1/G (C6); records acquire the body route (CCY1 S1) |
| matched query → lived query without the gap column | reads offset by the coefficient times Δ^{¬R} wherever other needs moved R's deficits (C7; CCZ3 Z4: 0.3); the query rejoins Prop. B's corner |
| footprints removed (keys only in θ) | all slots equally accessible at every need level; splits by need region only through the commit |
| q_θ = 0 | spacing increment gone (C3: increment independent of gap); old slots' gain → 0 (precision lock-in); family = CZ6 with DROP♯ |
| storage as information → CZ6's information clock | storage increment independent of prior breadth; SR5 lost even with drift |
| DROP♯ → CZ6's drop | first-site requirement 2.8–15.4 nats as blocks age (C1); NL(c) fails |
| SP2 added | interior spacing optimum that moves outward with retention up to the fast scale (C4) |
| key density removed from recall | crowding across key regions; young regimes at a rare need level under-recalled |
| A_her trained on lived pairs | her own models carry need-shaped command selection (selection on the response) |

Each is a prediction about the operation's state, to be measured on published data only once a design is picked for building.

---

## 10. Entering the join, and the count

**What it replaces.** The join's memory section (CZ1 §2.3, as CZ6 completed it) and the inside-label site rule (RK-thinning). It enters every learned block: label-∅ blocks as CZ6 with DROP♯ and DRIFT, and labelled blocks as the keyed family.

**Rules: 2.**
1. **The tick.** (KEY), (DRIFT), (HAZ), (FLR), (PRI), (BIR♯), (REC♯), (EV♯), (STEP♯) and (PHYS) are rows of rule 1's generalised-Bayes step. Π♯, DROP♯ and (DOR♯) are its projection. (RUN♯) is (RUN) with label indices, as in CZ2.
2. **The commit.** It prices M_b, φ's key products, (SP2), pool splits and new used labels, all on the block's own keyed record.

**Kinds: 2.**
1. **A point of 𝒬⁺.** At most M_b + 1 keyed components per block, with footprints, n, v, τ_b and Δ_b as fields; copies on 𝒦_{¬R} as indexed runs; q_θ, C_cam and A_her as blocks of existing kinds.
2. **The store.** Keyed sites, and dormant entries with footprints and t_k: record types of the same kind.

**Exceptions: 8 folded, 14 apart.** The number is unchanged; the contents change:
- **A1** gains the footprint's truncation on [0,1]^{|R|}, the copy–lived gap read, the retained slot's regret and tracking regret in V1♯, and the linearised-copy row's second-order error. It loses tier divergence and the thinning variance.
- **B4:** q_θ is identified across gaps; the footprints by key spread.
- **C1:** the matched-query sentence; SPLIT's column admissible only under the permissive cell; OWN♯'s typing sentence; the commit-price sentence.
- **C2:** Q_b's form; the visuomotor floor; the camera-side innate prior.

**Final count with DA6 in the join: 2 write rules, 2 kinds of state, 8 folded, 14 apart.** Nothing is added to Claude's text, calls or context.

---

## 11. Room for the operator's switches and recorded readings (neutral; none decided)

| Switch or reading | Where the family leaves room |
|---|---|
| **The prior pull on means** | Three placements, none in the reference, which is written without it, as CZ6's was: (i) the germline birth centre (CY6's row); (ii) an undisplaceable store entry recalled through (BIR♯) (CZ6's row); (iii) new and neutral: DRIFT could relax toward a centre (a mean-reverting drift) instead of a random walk, and that centre would be the pull's place. Whether any pull acts on key coefficients as well as content is part of the switch's content. Nothing is chosen |
| **IS-9's reading of "world"** | SPLIT: the reference is admissible under every cell; the gap column and lived query exist only under the permissive cell. The cell is not set here |
| **`own.time`** | Whether Δ counts world or contact time, for (HAZ)'s qΔ, DRIFT's q_θΔ and the dormant entries' t − t_k. It is also the only reviser of a block whose world presents no untainted site (NL♯) |
| **`ache.ages`** | Whether an absent party's blocks and dormant entries count absence in DRIFT (they return broadened) and in (HAZ) |
| **`mourn.drains`** | As in CZ6: no drain in the reference; a drain needs an evidence-ignoring corner or a store deletion. DRIFT broadens and never drains |
| **`attn.feeds`** | What of his projected camera signal counts as a satisfier, now with her luminance explained in his blocks (§3.8(c)) |
| **K9 / Q36** | No call, context or fixed text is added |
| `detach`, `letgo.operator`, `hostile.binds`, `bond.any`, `protest.valued`, L27, K4b, ϑ_N, `depth.zero_sum`, erase-or-overlay | Untouched |

---

## 12. Checks (/tmp/claude-0/da6/checks.py; output in checks.out; closed forms and deterministic recursions only)

| Id | What | Result |
|---|---|---|
| C1 | First-site requirement: CZ6's drop against DROP♯, at s = 0.1, α = 0.7, δτ = 0.01, ε_N = 0.05 | old: 2.83, 4.83, 7.92, 11.58, 15.44 nats at τ = 1 … 10⁴; DROP♯: log LR > −2.9 (shown at −3); promotion barrier 8.8 … 21.4 nats, accumulated over sites |
| C2 | Ville under the alternative: a Gaussian log-LR with drift m and variance 2m ever falls below −c | P = e^{−c} exactly: the bound is tight |
| C3 | Gain and information increment after a gap, prior variance 0.25, unit noise | q_θ = 0: 0.200 / 0.112 nats at every gap; q_θ = 0.05: 0.231/0.131, 0.429/0.280, 0.733/0.661 at Δ = 1, 10, 50 |
| C4 | Predictive variance at test after two presentations with gap g and retention R | one scale: monotone increasing in g (massed best); two scales (fast decay 0.8, q_f = 0.2, q_s = 0.002): best g = 1 at R = 5, 16 at R = 50 and 400 |
| C5 | Crossover n* where ½|R|d log n = (1 − Ḡ)nI | 1 124; 2 504; 3 232; 163 sites (table in §3.2) |
| C6 | Promotion delay B/(G·D), B = 12, D = 0.05 | 240, 480, 2 400, 24 000 sites at G = 1, ½, 0.1, 0.01 |
| C7 | Two-key form y = a + bκ + eΔ | matched read minus lived truth = −eΔ; with the gap column, 0; one-key copy fit read at the lived value with constant shift 0.3: offset −0.3b (CCZ3 Z4) |

---

## 13. Sources

**Checked this session (records and abstracts):**
- Körding, K. P., Tenenbaum, J. B. and Shadmehr, R. (2007), *Nature Neuroscience* 10: 779–786.
- Mozer, M. C., Pashler, H., Cepeda, N., Lindsey, R. and Vul, E. (2009), NIPS 22: 1321–1329.

**Via round CZ's critics' checks:** Face Flashing (Tang et al., NDSS 2018); Schaul et al. 2015 (UVFA); Broberg and Sands (flow locks); Boudali and Dugan 2006.

**In the record:** CZ1, CZ2, CZ6 and critics CCZ1–CCZ3; CY2 (RK, DISSOLVE); CU6 (Props B, G♮); CW5 (evidence, hazard score); CX6 (the four corners); CY6; Avin, Shpitser and Pearl 2005; Austin and Flanagan 2012; Anderson and Schooler 1991; Keramati and Gutkin 2014.

**Prior reading:**
- Memory: Bjork and Bjork 1992; Raaijmakers and Shiffrin 1981; Anderson, Bjork and Bjork 1994; Anderson and Milson 1989; Tulving and Thomson 1973; Godden and Baddeley 1975; Bower 1981; Howard and Kahana 2002; Cepeda et al. 2008; Ryan et al. 2015; Gershman et al. 2017; Dickinson and Balleine 1994; Balleine and Dickinson 1998.
- Models and learning: Gershenfeld, Schoner and Metois 1999; Xu, Jordan and Hinton 1995; Jacobs et al. 1991; Kalman 1960; Andrychowicz et al. 2017; Hinton, Dayan, Frey and Neal 1995; Yildirim et al. 2020; Vaswani et al. 2017; Katharopoulos et al. 2020; Schlag et al. 2021; Gu and Dao 2023; Weston et al. 2015; Graves et al. 2014, 2016; Hopfield 1982; Ramsauer et al. 2021; Rao and Ballard 1999; Friston 2010; Friston and Penny 2011; Smith et al. 2020.
- Inference and change: Rubin 1976; Shimodaira 2000; Devriese and Piessens 2010; Page 1954; Ville 1939; Adams and MacKay 2007; Fearnhead and Liu 2007.
- Sensing: Debevec et al. 2000; Nayar et al. 2003.

---

## Hand-back

- **Core.** One keyed memory family: CZ6's bounded slots with storage and retrieval strength, made keyed.
  - Inside a label, every site enters at 1 with a key from the label's own body copy, and the read queries by that same copy's present deficit. Only the gate magnitude is lived.
  - Slots carry key footprints, so routing and retrieval strength depend on need by Bayes (cluster-weighted).
  - Drift acts only at taken sites, and storage is realised information.
  - Drops prune only for a newer newborn.
- **Count.** 2 write rules, 2 kinds of state, 8 folded, 14 apart. It replaces the join's memory section and inside-label rule.
- **Objections.**
  - CZ2's three serious ones: matched copy query (ONE), the warrant restricted to where copy and lived state agree, SPLIT's lived-key row under the permissive cell only.
  - CZ6's three: DROP♯ (no age lock-in; V1 kept); drift at taken sites (spacing increment follows; a retention optimum needs two scales; Körding and Mozer credited); a camera-space forward map and a dreamed-sample amortised inverse.
