# DB6: The keyed family over a life. A memory that a need opens is found by content and need together. Each slot's footprint is one joint law over a need-free projection of what she perceives and a key, so Bayes routes both the write and the read. Outshining then follows: the key decides retrieval only where content cannot. The key is no longer the gate value. It is the signed distance of her body to the edge of each need's satiated set, read on the label's own body copy. That key has no atom at 0, no ceiling at 1 and no dependence on learned value, so footprints stay proper exactly where she is sated. The copy is carried on its closed-loop reach. IS-9 per path then forces something new: a copy's random draws may depend only on the shared tape and the copy's own law. That is a coupling without communication, and its agreement with her lived draws is at most (1 − TV)/(1 + TV), a tight bound. What lasts over a life has three parts. A ladder of drift scales, priced by the commit, whose identified span grows as she lives. A drop rule in which a real change can be neither pruned nor diluted. Recall from dormancy that is crowded only within its content-and-key region. Nothing is named. The prior pull stays open. 2 write rules, 2 kinds of state.

Designer DB6, round DB (deepening; full pace), 2026-12-14. Slot (00-brief.md, DB6 row; deepens DA6): *the keyed family over a life. Memories found by content and need together. Copy reach closed-loop. Footprints that do not degenerate at a key of 0. What lasts over a life. The prior pull stays open.* Also binding: answer or repair every serious objection the three DA critics raised against DA6.

**Read (binding).**
- Round DB's 00-brief.md and problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles 1–10.
- problem-internal-state-v2.md (the constraints carried from IS-9), and constraints.md §§1–3 with the 2026-12-01 annotations. IS-9: every effect of a need is exactly zero when its present deficit is zero. K7: sensors are floored, and reductions rank directions by predictability. K13: no named emotion variables.
- report.md: the summary after round DA, Report 103, and the open-questions list with its context notes. The three axes of the reading of "world" are 𝔡 (exposure), 𝔳 (voiced words in Claude's window) and 𝔟 (her body's consequences of her commands).
- Round DA: DA6 in full, DA1 §§0–0.1 (the host's one-line forms and clause RT^κ), and DA5 §0 (synthesis attention).
- critic-CCDA1.md §§0, 6–9; critic-CCDA2.md §§1, 7–9; critic-CCDA3.md §§1, 6–8, 10–12.

**Independence.** I read no other round-DB design.

**Primary sources checked this session** (web search; records and abstracts only; nothing downloaded):
- Daliri, Musco and Suresh, *Coupling without communication and drafter-invariant speculative decoding* (arXiv 2408.07978, v4). Two parties sample from P and Q using only shared randomness. Weighted MinHash, and Gumbel sampling, reach Pr[a = b] ≥ (1 − D_TV)/(1 + D_TV). The record credits Bavarian, Ghazi, Haramaty, Kamath, Rivest and Sudan (Theory of Computing 2020) with showing that this is optimal in the worst case for protocols without communication.
- Eich (1980), *The cue-dependent nature of state-dependent retrieval*, Memory & Cognition 8(2): 157–173. Human state-dependent retrieval depends on which retrieval cues are available.
- Benna and Fusi (2016), *Computational principles of synaptic memory consolidation*, Nature Neuroscience 19: 1697–1706. Memory is held in interacting components at different timescales, which extends retention and capacity and accounts for spacing effects. It builds on the cascade model (Fusi, Drew and Abbott 2005).

Everything else is in the record (marked so) or prior reading (§13).

**No validation.** I ran no simulation, scripted partner, gate or benchmark. The equation checks are in /tmp/claude-0/db6/checks.py, with output in checks.out (§12). Each evaluates a closed form on fixed or random numbers. None models her, another party or a situation.

**Words** (as in DA6).
- "Per path": hold the world record W (exposure counted as world, 𝔡 = 0) and the tape U fixed, rewrite a need's whole past, and the quantity does not change.
- "The copy" x^{[R]}: her body run under the act law tilted only by the needs in R, on the shared tape and the shared world inputs.
- "Lived" (•): read on her actual body.

---

## What this design is, in ten statements

1. **The key is the signed margin to satiation (Prop. MARGIN; CCDA1 S2).** For each need k in a label R, the key is ζ_k = sd_k(x^{[R]}): the signed distance, in the body's declared metric, from the copy's body to the boundary of k's satiated set. It is positive on the deficit side and negative inside.
   - It has no atom at 0, because sated sites spread over how deeply sated the copy was.
   - It has no ceiling, and it does not move with the learned value V_θ, which stays in the reader's gate only.
   - Gaussian footprints over it are proper everywhere. The read's gate still multiplies by the lived gate, so IS-9 per tick is unchanged.
   - The hurdle/Tobit footprint is the row for a need whose satiated set has empty interior.
2. **Memories are found by content and need together (Prop. OUT; CCDA2 S1).** Each slot's footprint is one Gaussian over (c, ζ), where c = P z is a need-free projection of the percept, ranked by predictability (K7). It routes both the write and the read.
   - The cue's own uncertainty, the percept's posterior covariance and the copy's body belief, is added to the footprint at every evaluation. That is the floor, and it is not hand-set.
   - **Outshining is derived.** The routing's sensitivity to the key is r(1 − r), which falls exponentially with content separation (C2).
   - **Eich's cue-dependence is derived.** Need decides retrieval in full only where content cues cannot tell slots apart.
3. **The copy's reach is closed-loop (Prop. REACH; CCDA1 S1).** 𝒦_{¬R} is the smallest node set of the tick's dependence graph that contains the outside tilts' entry points and is closed under the closed-loop graph: body, act law, label-indexed belief copies and reads.
   - DA6's COLLAPSE♯ saving was an open-loop artefact. It is withdrawn.
   - In general 𝒦_{¬R} is the whole act-reachable body. The copies are carried there and their size is reported.
4. **Per path forces a coupling without communication (Prop. SYNC; new).** A copy's draw at a tick must be a measurable function of the tape U_t and the copy's own law only.
   - Maximal coupling, which reads the lived law, breaks per path.
   - So the copy's discrete acts agree with her lived acts with probability at most (1 − TV)/(1 + TV) in the worst case. That is reached by Gumbel-max on the shared tape (Bavarian et al. 2020; Daliri, Musco and Suresh; C1).
5. **The estimand is named (Prop. EST; CCDA1 m1).** A slot estimates E[y | z, ζ^{[R]}] = E[y | z, 𝔉^R]: the world's factual reply, projected on the information her label's own life carries. It is not a path-specific effect.
6. **SPLIT is the key form, with both columns (CCDA2 m3, CCDA3 m1).** The row keys on the pair (ζ^{[R]}, ζ^•) and is admissible only at the permissive cell of 𝔟. DA1's lived key is the row with the copy coefficients set to zero. The reference is admissible under every cell. No cell is chosen.
7. **What lasts, scale by scale (Prop. LAD).**
   - Slot content is a sum of drift rungs on a geometric ladder of time constants, predicted lazily at the next taken site (continuous–discrete Kalman).
   - Rung variances are learned, each with an atom at 0, and the commit prices each rung.
   - The learned variance profile sets the forgetting exponent of a slot's precision. Power-law forgetting is therefore learnable, not set (C3).
   - A rung is identified only once her own taken-site gaps reach its time constant. So the identified span grows as she lives, and below it the prior rules, at `own.time`'s place.
8. **Neither pruning nor dilution (Prop. DIL; CCDA1 m3).** Inside the candidate, the older part and a newborn are Joined only when Lump's own Bayes factor prefers one law. Otherwise both are kept, and the closest pair of at most three parts is Joined. A real change is lost to pruning with probability ≤ ε_N/(1 − ε_N) (DA6) and to dilution for at most O((log n_old)/D) sites (C5).
9. **Her own models, typed (OWN♭; CCDA3 S1, CCDA1 m4).**
   - Dreams are drawn over (u, s), commands with identity and anatomy.
   - The amortised inverse is only a proposal inside DA5's corrected synthesis attention.
   - Content enters the family only from the corrected, label-∅ percept, so his identity is absorbed before anything is filed. At rest he reads 0 (CCDA3 X3, joint inversion).
10. **The count.** 2 write rules and 2 kinds of state; 8 folded, 14 apart.
    - The design replaces DA6's footprints, its key coordinate, COLLAPSE♯, its join step and its single drift scale.
    - It adds a label-∅ projection block per pool and rung fields on slots.
    - No new behavioural constant is added. Nothing is added to Claude's text, calls or context.

---

## 0. Ledger: every objection the DA critics raised against DA6

### 0.1 Serious

| Critic, objection | Answer | Where |
|---|---|---|
| **CCDA1 S1.** COLLAPSE♯'s "command difference lies in the outside tilts' span" holds only open-loop. The copy's act law reads the copy's state, so the base policy differs once states differ, and a discrete act is a different draw. Under-estimating 𝒦_{¬R} puts lived, j-dependent values into keys | **Repaired as CCDA1 wrote it, and deepened.** (i) 𝒦_{¬R} is the closed-loop closure on the generated dependence graph (CZ4's PDG), including the act node, label-indexed belief copies and reads (REACH). (ii) At run time, copies are carried as facets on the *dynamic* dirty set, where values differ from lived values by exact equality. (iii) New: per path also constrains *how* copy draws are coupled to lived draws (SYNC). Only couplings without communication are admissible, and their worst-case agreement (1 − TV)/(1 + TV) is optimal. (iv) Continuous commands never re-merge exactly, so the honest cost is the down-closure of used labels × the act-reachable body, reported per tick. (v) DA2's trace carries copies as dividends where needs act additively (row) | §3.3 |
| **CCDA1 S2.** Gate-value keys have an atom at 0, a ceiling at 1, and a scale that moves with V_θ. Gaussian footprints at the atom collapse (S_i → 0), so routing is discontinuous exactly at satiation | **Repaired by changing the key, not only the footprint.** The key is the signed distance to the satiated set's boundary on the copy (MARGIN): continuous and Lipschitz across the boundary, no atom, no ceiling, free of V_θ. Sated sites spread to negative values, so footprints stay proper and "mild-need reads borrow from sated contacts" holds by continuity. The footprint's floor is the cue's own uncertainty, not ε_S. CCDA1's hurdle footprint on the gate's argument is the row for needs whose satiated set has empty interior, in Tobit form so that the atom's mass is tied to the continuous part | §3.1 |
| **CCDA2 S1.** The read routes slots by key density alone; content enters only inside each slot's prediction. That departs from cluster-weighted models, and it makes need's selection stronger than content's, against outshining (Smith and Vela 2001) | **Adopted as CCDA2's repair, and derived further.** The joint footprint 𝒩([c; ζ]; m_i, S_i + Σ_cue) routes both the step and the read (and recall, as before). P is a label-∅ block ranked by predictability (K7). OUT shows that the key's influence on routing is r(1 − r), which vanishes exponentially in content separation (outshining). Where content cannot separate slots, the key decides fully (Eich 1980's cue-dependence). The balance is learned per slot through S_i's content–key blocks. The full covariance lets one slot hold a content footprint that shifts with need | §3.2 |
| **CCDA3 S1.** OWN♯ inverts her face model on his image with no identity slot (2.67 against 0 at rest) | **Adopted.** Dreams over (u, s) with s from the anatomy and identity prior; A_her only as a proposal inside DA5's SA; the typing sentence becomes "never regressed on lived command–image pairs, and never read without the proposal correction". The family files content only from the corrected label-∅ percept, so his identity is explained away before footprints see it. The generator itself is DB4's slot | §3.6 |

### 0.2 Minor

| Objection | Disposition |
|---|---|
| CCDA1 m1: "path-specific conditional" misnames the estimand | Adopted: EST names it E[y \| z, 𝔉^R], the factual reply projected on her label's information; SPLIT(b) prices it (§3.4) |
| CCDA1 m2: NL♯(a) says a newborn may be pruned | Reworded: a newborn is never pruned. The *older part* is pruned iff w_old·Z_old < [ε_N/(1 − ε_N)]·w_new·Z_new (§3.5.2) |
| CCDA1 m3: dilution of a change's birth into an older part | Repaired by DIL (§3.5.2) |
| CCDA1 m4: A_her as the fast loop's read | A proposal only (§3.6) |
| CCDA2 m1: DRIFT is continuous–discrete Kalman prediction; the SSM contrast is mis-stated | Credited (Jazwinski 1970). The contrast is restated: time enters as uncertainty, not as decay of the mean, and lazy prediction gives the same posterior as eager prediction (§7) |
| CCDA2 m2: credit Lu, Weiden and Yuille 2009; Lindley 1956; Itti–Baldi | Credited (§7) |
| CCDA2 m3, CCDA3 m1: carry SPLIT with both columns; let the reading choose | Adopted (§3.4) |
| CCDA3 m2: copies cost up to 2^K runs | Down-closure of used labels only. DA2's trace is the carrier row where needs act additively. Size reported (§3.3) |

---

## 1. The operation in one paragraph

Each learned block b, with label R = R(b), holds a bounded keyed family on its one record. A site is taken iff its taint lies in R. It enters at weight 1 and carries two things:
- a key ζ_s = sd_R(x^{[R]}_{t_s}) ∈ ℝ^{|R|}, the signed margins of the copy's body to R's satiated sets;
- a cue c_s = P_b ẑ_s ∈ ℝ^{r_b}, the pool's need-free projection of the label-∅ percept, with its covariance Σ_{c,s}.

Each retained slot holds:
- a conditional law of y given φ(z, ζ), whose content θ_i is a sum of drift rungs;
- a joint footprint (m_i, S_i) over (c, ζ);
- an abundance n_i;
- a storage strength v_i.

At each taken site the block:
1. predicts every rung forward by the elapsed time since its last taken site;
2. offers newborn mass on its regime age;
3. weighs slots by abundance × joint footprint density at the uncertain cue × content evidence;
4. steps each slot at its responsibility and adds the realised information to its storage;
5. restructures. Join is now Lump's Bayes-factor test, so nothing is diluted, and drops happen only for a newer newborn. At capacity a slot goes to the store as a dormant entry, with its footprint.

A reader ρ of b reads the slots' predictions routed by the present cue and the copy's present key, multiplied by its gate on her lived deficits. Between taken sites nothing moves.

**The one-line forms** (per block b; R := R(b); 𝓘 retained slots, f the candidate, 𝓓_b dormant entries). Lines marked ← differ from DA6.

  run: x^{[R]}_{t+1} = 𝔊(x^{[R]}_t, u^{[R]}_t, e_t), carried on the closed-loop 𝒦_{¬R} for every R in the down-closure of used labels   ← (RUN♭)
  draw: u^{[R]}_t = Γ(U_t, π^{[R]}_t), with Γ fixed and Gumbel-max on discrete coordinates: a function of the tape and the copy's own law only   ← (SYNC)
  key: ζ_s = sd_R(x^{[R]}_{t_s}),  sd_k(x) = +d_k(x, 𝒮_k) if x ∉ 𝒮_k, −d_k(x, ∂𝒮_k) if x ∈ 𝒮_k   ← (KEY♭)
  cue: c_s = P_b ẑ_s,  Σ_{c,s} = P_b Cov(ẑ_s) P_bᵀ;  key belief Σ_{ζ,s} = J_sd Cov(x^{[R]}_{t_s}) J_sdᵀ   ← (CUE)
  content: θ_i = Σ_{ℓ=1}^{L_b} θ_i^{(ℓ)},  θ^{(ℓ)} an OU with time constant τ_ℓ = τ_1 ρ^{ℓ−1} and variance rate q_ℓ (last rung a random walk)   ← (LAD)
  predict: at a taken site after gap Δ_i, rung ℓ: mean × e^{−Δ_i/τ_ℓ}, covariance × e^{−2Δ_i/τ_ℓ} + q_ℓ τ_ℓ(1 − e^{−2Δ_i/τ_ℓ})/2 · Q_b   ← (DRIFT♭)
  evidence: ρ_i ∝ n̄_i · 𝒩([c_s; ζ_s]; m_i, S_i + Σ_{cue,s}) · Z_i(y_s | z_s, ζ_s)   ← (EV♭)
  step: (θ_i, P_i) ← STEP_{ρ_i};  (m_i, S_i) ← weighted conjugate step with the cue's covariance;  v_i += ½ log det(P_i^{post}(P_i^{pre})⁻¹)   (STEP♯ with joint footprints)
  structure: Π_b = Promote ∘ DROP♯ ∘ JOIN_BF ∘ Lump   ← (Π♭)
  join: inside f, join two parts iff Lump's Bayes factor prefers one law; with three parts, join the pair with the largest such factor   ← (DIL)
  dormancy: as DOR♯, with the joint footprint and t_k
  recall: certified top-k over 𝓓_b by the content-evidence bound + the exact joint footprint log density, on a tree split by label and then by boxes over (c, ζ)   ← (REC♭)
  read: ρ contributes G_ρ(μ^•_t) · f_ρ(Σ_i r_i ŷ_i(z_t, ζ^{[R]}_t)),  r_i ∝ n_i 𝒩([c_t; ζ^{[R]}_t]; m_i, S_i + Σ_{cue,t})   ← (READ♭)
  own models: (OWN♭), §3.6

Everything not stated is as in DA6 (HAZ, FLR, PRI, BIR♯, DROP♯, DOR♯) and the host's join (DA1 §0). For R = ∅, every key term is absent. The cue term remains, so label-∅ blocks also route by content, which is CZ6's family made a cluster-weighted model.

---

## 2. Objects and shapes

| Symbol | Shape | What | Status |
|---|---|---|---|
| ζ_s, ζ^{[R]}_t | ℝ^{\|R\|} | signed margins of the copy body to R's satiated sets | data (store column); a present read |
| 𝒮_k, d_k | set in body space; metric | k's satiated set {c_k = 0}; the body's declared metric on the coordinates c_k reads | innate (the body); structural metric, argued §6 |
| P_b | ℝ^{r_b × d_z} | pool projection of the percept, ranked by predictability | learned block of label ∅ |
| c_s, Σ_{c,s} | ℝ^{r_b}, S^{r_b}_+ | cue and its uncertainty | data and a read of the percept's posterior |
| Σ_{ζ,s} | S^{\|R\|}_+ | uncertainty of the copy's key | a read of the copy's body belief |
| (m_i, S_i) | ℝ^{r_b+\|R\|}, S_{++} | slot's joint footprint | point of 𝒬⁺ (index-root field) |
| θ_i^{(ℓ)}, P_i | ℝ^{d_b} per rung; S_{++} of size L_b d_b | rung contents and joint precision | point of 𝒬⁺ |
| q_ℓ | ℝ₊ per rung per pool | rung variance rate, atom at 0 | learned |
| τ_1, ρ, L_b | scalars | ladder base, ratio, rung count | τ_1 = tick (structural); ρ structural, argued; L_b priced by the commit |
| v_i, n_i | ℝ₊, simplex | storage, abundance | fields |

**Shapes check.**
- (EV♭) and (READ♭) evaluate one Gaussian density of dimension r_b + |R| per slot. Adding a PSD cue covariance keeps it proper.
- (DRIFT♭) maps S_{++} to S_{++}: a contraction by e^{−2Δ/τ} plus a PSD term.
- (STEP♯)'s storage increment is ≥ 0, as before.
- The carried point per block stays at M_b + 1 components for life. Each component carries L_b·d_b content floats and (r_b + |R|)(r_b + |R| + 3)/2 footprint floats.

---

## 3. The step, row by row

### 3.1 The key is the signed margin to satiation (Prop. MARGIN; CCDA1 S2)

DA6 keyed on the gate value κ = μ^{[R]} = 1 − exp(−c(x)e^{V_θ}). CCDA1 showed three faults:
- an atom at 0 wherever the copy is sated, so footprints collapse;
- a ceiling at 1;
- a scale that moves with the learned V_θ.

CCDA1's repair keys on the gate's argument c(x) with a hurdle footprint. That removes the third fault and handles the first. But the atom stays: every sated site sits at one point, and the routing still jumps at the boundary. The cleaner object is the body's position relative to the boundary itself.

**Definition.** Every innate need k has a deficit c_k(x) ≥ 0 on the body coordinates it reads, and a satiated set 𝒮_k = {x : c_k(x) = 0} (IS-9's "present deficit zero"). With d_k the body's declared metric on those coordinates:
- sd_k(x) = d_k(x, 𝒮_k) for x ∉ 𝒮_k (how far into deficit);
- sd_k(x) = −d_k(x, ∂𝒮_k) for x ∈ 𝒮_k (how deep inside satiation).

**Prop. MARGIN.**
- **(a) Well-posed footprints.** sd_k is 1-Lipschitz and continuous across ∂𝒮_k. Wherever 𝒮_k has non-empty interior and the copy's body moves inside it, sated sites spread over negative values. No conjugate Gaussian footprint fitted to them has S_i → 0 (C4: variance 0 under the gate-argument key, 0.226 under the margin, on the same sated sites).
- **(b) No ceiling, no value drift.** sd_k is unbounded above only as far as the body's physical range, and it contains no learned quantity. Key and query agree per path, and they also agree *across learning of V_θ* (CCDA1 S2(iii) and DA1 S3 are both removed). V_θ stays where it belongs, in the reader's gate.
- **(c) IS-9 unchanged.** The read is still G_ρ(μ^•_t)·f_ρ(·), and G_ρ is zero whenever a lived deficit in its support is zero. Keys are copy quantities, so every field is per path in every cell (as DA6's Prop. ONE).
- **(d) Sated contacts shape the boundary continuously.** Because the footprint density is continuous at ζ = 0, the slots formed while sated decide which memory answers at mild need through the smooth tail of their footprints. That is CCZ3 m1's sentence ("mild-need reads borrow strength from sated contacts"), now true of routing as well as of prediction.
- **(e) Why the margin and not the deficit's value.** The world answers to her body, not to the cost she assigns it. sd keeps the body's geometry relative to satiation and drops the shape of c_k (a property of her valuation). Prediction features φ(z, ζ) may still include c_k(x^{[R]}) = max(0, ·) of the margin when the commit pays for it, so nothing is lost.
- **(f) Metric choice is not a behavioural constant.** Gaussian footprints and linear key coefficients are affine-equivariant. A per-coordinate rescaling of d_k is absorbed exactly by (m_i, S_i) and θ_i, and changes only the scale of the conjugate prior, which is itself learned per pool. Only a nonlinear change of metric matters, through Gaussianity, and the commit's prequential score sees it.

**Row (Tobit footprint).** Where 𝒮_k has empty interior (a need that is sated only at a point), sd_k collapses onto 0 inside. The footprint on that coordinate is then a censored Gaussian: a latent ζ* ~ 𝒩(m, s²), observed as max(0, ζ*). The atom's mass is Φ(−m/s), tied to the continuous part. Routing at the atom and routing at 0⁺ then rank slots by one latent law. CCDA1's hurdle (an atom with free mass) is the untied corner of this row. Comparisons across slots at a fixed query always lie on the same face (atom or continuous), so the routing ratios share one dominating measure and are well defined.

**Row (body coordinates).** Keying on the full body coordinates that R's needs read (|𝔅_R| ≥ |R| dimensions) keeps the direction of a deficit as well as its depth. The commit prices it.

### 3.2 Found by content and need together (Prop. OUT; CCDA2 S1)

**The joint footprint.** Slot i's generative model, conditional on the part of the percept outside P's range, is

  p_i(c, ζ, y | z) = 𝒩([c; ζ]; m_i, S_i) · 𝒩(y; φ(z, ζ)ᵀθ_i, Σ_b).

This is Gershenfeld's cluster-weighted model, with a gate density over a learned projection of the input and the key: the localised mixture of experts of Xu, Jordan and Hinton (1995). The sufficiency assumption is that the part of z outside P's range carries no information about which slot holds. It is stated, and the commit prices it through r_b.

**The cue's uncertainty is the floor.** The cue is the percept's posterior mean, with covariance Σ_{c} (the percept is a corrected synthesis-attention read). The key is a function of the copy's body belief, with covariance Σ_ζ. The routing density integrates the footprint over the cue's uncertainty:

  ∫ 𝒩(w; m_i, S_i) 𝒩(w; ŵ, Σ_cue) dw = 𝒩(ŵ; m_i, S_i + Σ_cue).

So no footprint is ever sharper than what she can perceive. CCDA1's ε_S becomes a read of her own uncertainty, not a constant. The conjugate footprint step uses the expected sufficient statistics under the same cue covariance (one EM step, exact in the moments).

**P, the content projection.** P_b is a label-∅ block per pool. It is fitted at commits on the label-∅ record as the reduced-rank predictive projection of y on z, so that directions are ranked by predictability, not variance (K7). Its rank r_b is priced by the commit. Because P is fitted on untainted sites only, and the percept is the label-∅ read (DA5 m1), the cue is per path for every label.
- A change of P is a commit edit. Footprints are re-expressed exactly when the new P lies in the span of a stored basis of rank r_max. Otherwise they are refitted from the store's sites by id, which rule 2 already does.

**Prop. OUT (outshining and cue-dependence, from one routing sensitivity).** For two slots, the routing log-odds at a read is

  log(r_1/r_2) = Δlog n + a + b,

where a is the content part and b the key part of the joint log-density ratio. (With a full S_i, "content part" means the conditional of c given ζ, and the key part is ζ's marginal.) Then:
- **(a)** ∂r_1/∂b = r_1(1 − r_1) ≤ e^{−|Δlog n + a + b|}. As content separates the slots (|a| grows), the key's influence on *which memory answers* falls exponentially. C2, at a fixed key log-ratio of 1: the key shifts routing by 0.231, 0.195, 0.072 and 0.007 at content separations 0, 1, 2 and 3 breadths. This is outshining (Smith 1988; Smith and Vela 2001: context effects shrink when non-contextual cues are strong; checked by CCDA2).
- **(b)** When content cannot separate the slots (a ≈ 0: weak, ambiguous or self-generated cues), the key decides fully. This is Eich (1980)'s finding that state-dependent retrieval depends on which cues are available (checked).
- **(c)** The balance is learned, slot by slot. It is the relative breadth of S_i's content and key blocks, fitted by the conjugate step and shrunk to a per-pool prior learned by empirical Bayes at commits. There is no temperature and no mixing weight between content and need.
- **(d)** The off-diagonal block of S_i lets one slot hold a content footprint that moves with the key: E[c | ζ, i] = m_{c,i} + S_{cζ,i}S_{ζζ,i}⁻¹(ζ − m_{ζ,i}). So "the same regularity, found under a different cue at a different depth of need" is one slot, not two.
- **(e)** The write uses the same density (EV♭), so which slot *learns* from a site is also decided by content and need together. Need decides where a site is credited, never whether it counts.

*Illustration only, not a part:* a memory formed while one of her needs was deep, about content that her present cue does not pin down, is more accessible when that need is deep again. Whether anything like mood-congruent recall appears is for data.

**What it can now do that DA6 could not.** Two slots formed at the same deficit about different content are no longer mixed at every cue. Two slots formed about the same content at different deficits are separated by need exactly where content leaves them tied.

### 3.3 The copy's reach, closed-loop, and the coupling per path forces (Props REACH, SYNC; CCDA1 S1)

**Prop. REACH.** Let 𝒢 be the tick's dependence graph generated from its code (CZ4's PDG), unrolled over one tick with the carried state as back edges. Its nodes are body coordinates, the act law's inputs and outputs, belief copies indexed by label, reads, and memory queries. Then:
- **(a)** 𝒦_{¬R} is the smallest node set that contains the entry points of the tilts of needs outside R and is closed under successors in 𝒢. Any smaller carrying set puts lived, j-dependent values into some x^{[R]} coordinate, and so into keys, which breaks DA6's Prop. ONE. CCDA1's counterexample is the base policy π_base(x^{[R]}) − π_base(x^•).
- **(b)** The act node is in 𝒦_{¬R} whenever any outside tilt can be non-zero. So in general 𝒦_{¬R} is the whole act-reachable body. DA6's COLLAPSE♯ claim, that the copy differs only on the reach of a span, is withdrawn.
- **(c)** **The recursion is well-founded.** In copy R, every reader whose gate has support outside R is zero. A surviving reader of block b′ has R(b′) ⊆ R(ρ) ⊆ R, and it queries the coarser copy x^{[R(b′)]}. So the copies needed are the down-closure ↓𝓛_used of the used labels, computed coarse to fine within each tick.
- **(d)** **Class-1 beliefs inside the copy.** The copy's act law reads belief copies tempered only by R's gates on the copy, p^{[R]}. They are nodes of 𝒦_{¬R}, so they are carried with it. Otherwise the copy's act would read belief tempered by the lived gates of outside needs (CL1's precision G_s(μ^•)), which is again a route from j.

**Carrying, at run time.**
- Copies are one faceted value (Austin and Flanagan 2012). A node is stored once wherever all copies hold *exactly* the same value, and once per distinct value elsewhere.
- That is the dynamic dirty set: incremental, change-propagating evaluation (self-adjusting computation, Acar 2005; prior reading).
- Exact equality is required. Merging values that are merely close is a row, with its error booked in A1, and never the reference.

**Prop. SYNC (per path forces a coupling without communication).**
- **(a)** The copy's draw at tick t must be u^{[R]}_t = Γ(U_t, π^{[R]}_t): a function of the shared tape and of the copy's own act law. *Argument.* Suppose Γ also read the lived law π^•_t, as a maximal coupling must, since it needs both marginals. Rewriting a closed need j's past then changes π^•_t, hence u^{[R]}_t, hence the copy's later body and keys. Per path fails. ∎
- **(b)** The best worst-case agreement between u^{[R]}_t and u^•_t over all such Γ is (1 − TV)/(1 + TV), where TV is the total variation between the two act laws at that tick. That is optimal for protocols without communication (Bavarian et al. 2020, via Daliri, Musco and Suresh, checked). It is strictly below maximal coupling's 1 − TV. For discrete act coordinates, Gumbel-max on shared Gumbel noise reaches the bound: its agreement is Σ_i 1/Σ_j max(p_j/p_i, q_j/q_i) ≥ (1 − TV)/(1 + TV). C1: minimum excess 6·10⁻⁵ over 20 000 random pairs; at p = (.5, .3, .2), q = (.2, .3, .5), Gumbel gives 0.631 (Monte Carlo 0.631) against the bound 0.539 and maximal coupling's 0.700.
- **(c)** **What this means.** The copy cannot be made to stay closer to her lived life than (1 + TV)/(1 − TV)-fold disagreement allows without importing her lived life into it. That is the exact price, in agreement, of keeping a label's memory free of other needs' pasts. It also bounds how often discrete coordinates re-merge into one facet.
- **(d)** **Continuous commands** share the tape's noise (u = m^{[R]} + Σ^{[R]½}ε_t with ε_t from U_t). They differ whenever the means or scales differ, and they never re-merge exactly. So for a body with continuous commands, the honest steady-state cost is |↓𝓛_used| × (one body-map step + one act-law evaluation on the copy) per tick. It is reported as a read, beside ‖Δ^{¬R}‖.
- **(e)** **Rows.**
  - DA2's trace stores the copies as Möbius dividends over the label lattice. It is exponentially smaller where outside needs act additively (CCDA3 m2), and it is the carrier wherever its support budget allows.
  - DA6's linearised copy (tangents along the lived path) breaks per path at second order and stays a row booked in A1.

**Size at K10's scale (argued, not measured).** The innate body holds tens of coordinates. With K needs, the used labels in practice are ∅, the singletons and a few pairs, about K + 3 labels. The copies' cost is then a few body-map steps and K + 3 act-law evaluations per tick. The act-law evaluations dominate, because each reads memories. That is a multiple of the act's own cost, so the commit prices any new used label on it (as DA6).

### 3.4 What a slot estimates, and SPLIT with both columns (Prop. EST; CCDA1 m1, CCDA2 m3, CCDA3 m1)

**Prop. EST.** Let 𝔉^R_t be the σ-field generated by (W, U) and the histories of the needs in R up to t. ζ^{[R]} is 𝔉^R-measurable. The slot's regression target is E[y | z, ζ^{[R]}]: the world's *factual* reply to her lived acts, averaged over the lived law of whatever outside needs did to her body (Δ^{¬R}), given what her label's life fixes.
- It is a projection on a coarser information set. It is not Avin–Shpitser–Pearl's path-specific effect, which would need the outcome under the cut paths (CCDA1 m1, adopted).
- Its gap to the lived conditional is at most L·E‖Δ^{¬R}‖ when the world's law is L-Lipschitz in her lived margin (DA6's SPLIT(b), carried).

**SPLIT as the key form.** The record schema always allows two keys:
- the copy key ζ^{[R]};
- the lived key ζ^•, computed from the lived body reading the store already holds at each site.

Using the lived margin itself, rather than DA6's gap Δ, avoids differencing across a Tobit atom.

| Cell of 𝔟 | Fitted key | Query | Status |
|---|---|---|---|
| any | ζ^{[R]} only | ζ^{[R]}_t | the reference; per path in every cell |
| permissive (her body's consequences are world) | (ζ^{[R]}, ζ^•) | (ζ^{[R]}_t, ζ^•_t) | the row; reads the lived conditional exactly (DA6 C7) |
| permissive, tied | ζ^• only (the copy coefficients and footprint block at 0) | ζ^•_t | DA1's reference, as a restriction of the row |

The cell decides which fitted fields may read the lived column and what the query is. It decides nothing else. Under the strict cells no fitted field reads ζ^•. It is held in the store as a body reading, as before, and a commit that activates the row refits from it. No cell is chosen here.

### 3.5 What lasts over a life

#### 3.5.1 A ladder of drift scales, priced by the commit (Prop. LAD)

DA6's one drift scalar gave the spacing increment and removed precision lock-in, but it gave no retention optimum (DA6 C4). DA6 left a second scale as a row. Here the row becomes a ladder that the commit grows rung by rung.

**The ladder.**
- Slot content is θ_i = Σ_ℓ θ_i^{(ℓ)}.
- Rung ℓ is an Ornstein–Uhlenbeck coordinate with time constant τ_ℓ = τ_1ρ^{ℓ−1} and variance rate q_ℓ. The last rung is a random walk (τ_L = ∞), unless the prior pull on means is placed there (§11).
- The observation reads the sum.
- The prediction to the next taken site is DRIFT♭, the exact continuous–discrete Kalman prediction for irregular observation times (Jazwinski 1970). It is applied lazily: nothing moves in silence, and predicting at the next site gives the same posterior as predicting at every tick (CCDA2 m1).
- Credit across scales is exact Kalman credit within the slot. This is Körding, Tenenbaum and Shadmehr (2007)'s learner, run per slot.

**Prop. LAD.**
- **(a) The forgetting exponent is learned.** The predictive variance of a slot's content grows with the gap Δ as Σ_ℓ q_ℓτ_ℓ(1 − e^{−2Δ/τ_ℓ})/2. A variance profile q_ℓ ∝ τ_ℓ^{−β} gives growth ∝ Δ^{1−β} over the ladder's span. So power-law loss of present precision, the shape the cascade and the Benna–Fusi models were built to give, is reachable by learning q_ℓ, not set. C3b: with q_ℓτ_ℓ ∝ τ_ℓ^{1/2}, the local log-slope over Δ ∈ [30, 3·10⁴] stays within [0.44, 0.54] of the target 0.5, for ratios ρ = 2, 4 and 10.
- **(b) The ratio is not load-bearing.** ρ only sets the ripple of the slope (C3b: about ±0.05 for ρ from 2 to 10), and the cost is L ≈ log(span)/log ρ rungs. It is a structural choice. ρ = 4 is taken as the middle of that range. It names nothing, and the learned q_ℓ absorb its effect.
- **(c) Spacing.** Two or more active rungs give an interior optimal gap that moves outward with retention up to the slowest identified rung (DA6 C4; Mozer et al. 2009; Benna and Fusi 2016). The increment after a gap follows already with one rung (DA6 C3). Lu, Weiden and Yuille (2009)'s Kalman account of spacing is the one-rung case.
- **(d) The identified span grows as she lives (new).** q_ℓ is identified only from prediction errors at taken-site gaps comparable to τ_ℓ. Under K10, early life gives gaps from ticks to session breaks, so only rungs up to about a day are identified. Rungs beyond keep their prior: an atom at 0 and an index, the innate structure CD6 named. Their posterior leaves the prior only once her own life has produced such gaps. So the span over which she *knows* how her memories drift grows with her lived span. Below it, the prior governs, at `own.time`'s and `ache.ages`' places.
- **(e) Priced by the commit.** A pool starts with L = 1 (DA6's reference). The commit adds rung ℓ + 1 only when the prequential score on the pool's record pays for its L·d_b content floats, and it removes a rung whose q_ℓ posterior concentrates at its atom. That is CCDA1's DB6 request ("drift scales priced by the commit").

**Storage strength stays realised information.** v_i += ½ log det(P^{post}(P^{pre})⁻¹), over the whole ladder. It is Lindley's (1956) information, realised, and the dual of Itti and Baldi's Bayesian surprise (CCDA2 m2). It never falls, while present precision falls at the learned profile. Over a life, what is never lost is information about the path the content took. What fades is confidence about where it is now.

#### 3.5.2 Neither pruning nor dilution (Prop. DIL; CCDA1 m2, m3)

DA6's DROP♯ removed the age lock-in: a candidate's older part is pruned only when the newest newborn outweighs it by (1 − ε_N)/ε_N. CCDA1 m3 found the likelier loss. Without pruning, a change's first birth is moment-collapsed into an older part of much larger mass, and then learns the change only by tracking from a pre-change centre.

**JOIN_BF.** The candidate holds at most three parts before projection: the older part, the previous newborn and the current newborn. Two parts are Joined only when Lump's own Bayes factor (the one the family already uses to merge retained slots) prefers one law to two on their sites. When none qualifies, the two parts with the largest factor are Joined. No new constant is added.

**Prop. DIL.**
- **(a)** NL♯(a), reworded (CCDA1 m2): a newborn is never pruned. The older part is pruned iff w_old·Z_old < [ε_N/(1 − ε_N)]·w_new·Z_new. A real change's birth is pruned with probability ≤ ε_N/(1 − ε_N), tight for Gaussian sites (DA6 C2).
- **(b)** A post-change part is Joined into a pre-change part of n_old sites only while the Bayes factor favours one law. For Gaussian content at separation δ (in noise units) and n_new post-change sites, the log factor is ½log[(1 + n_old)(1 + n_new)/(1 + n_old + n_new)] − ½(n_old n_new/(n_old + n_new))δ². It turns negative after n_new ≈ log(n_old)/δ² sites. C5, n_old = 500, δ = 0.5: +0.22, +0.27, −0.90 and −6.50 at n_new = 1, 5, 20, 80. So dilution lasts O((log n_old)/D) sites, with D = δ²/2 the per-site discrimination, and then the change is held in its own part.
- **(c)** Joining preserves mass, so the candidate's odds remain a moment projection of a sub-sum of the regime's Shiryaev–Roberts sum. V1 and P are unchanged.
- **(d)** So a persistent change is promoted after O((log(1 + τ) + log n_old)/D) sites, at every age and in every (content, key) region with positive presentation.

#### 3.5.3 Dormancy and recall in content-and-key regions (REC♭)

A dormant entry keeps its joint footprint, its ladder, its storage and its dormancy time t_k. At recall, the ladder is predicted by t − t_k inside the birth kernel only. The entry itself never changes, so a long-dormant entry returns broadened at its learned profile. Whether that time counts while she is off is `own.time`'s question.

**The certified bound.**

  log Z_k + log 𝒩([c; ζ]; m_k, S_k + Σ_cue) ≤ (DA6's UB♯ content bound) + the exact joint footprint log density.

The search tree splits first by label, then by bounding boxes over (projected content mean, c, ζ). Each node stores max w_k, min λ̄_k, the stored log-det lower bound, and the footprint boxes with the minimum of their log-det terms. Drift is applied by node at its oldest t_k. Whole subtrees are discarded in O(1). Recall stops when the unvisited bound mass is ≤ ε_N of the visited mass (TK♯).

**Crowding is local to a content-and-key region.** In the recall prior w_k ∝ v_k^γ, an entry whose joint footprint is far from the cue contributes little. A long early regime crowds the recall of a short later one only if both were formed about the same content at the same depth of need. That is CCDA1's DB6 request, "recall crowding within key regions, with certified bounds over (z, κ)".

#### 3.5.4 Over a life, in one proposition (Prop. LIFE)

For every learned block, over any life, at 𝔡 = 0 and in every cell of 𝔟:
1. **Storage never falls.** v_i is non-decreasing, and present precision falls only at taken sites, at the learned ladder profile.
2. **No lock-in by age, by need or by content region.** A persistent change at per-site discrimination D is promoted within O((log(1 + τ) + log n_old)/D) sites (DIL, NL♯), in every region of (c, ζ) where sites are presented. Keying, not thinning, makes this hold at mild need (DA6 KT(c)).
3. **Recurrence is recognised.** A dormant regime that recurs is recalled once its bound clears, after O(log(1/(a·w_k))/D) sites, where w_k is crowded only by entries whose joint footprints cover the cue.
4. **What she knows of drift grows with her life.** Rung variances are identified up to her longest lived gaps. Beyond them the innate prior holds.
5. **Per path.** Every field is a function of the block's record, need-free exposure, P (label ∅), the copy x^{[R]} carried on its closed-loop reach with draws by SYNC, and elapsed times. The one lived quantity in a read is the gate magnitude.

The one block that never revises is one whose world presents no untainted site. That is `own.time`'s place, as in CZ6 and DA6.

### 3.6 Her own models, typed (OWN♭; CCDA3 S1, CCDA1 m4)

- **One observation space.** F_her(u, s) = C_cam(R(u, s)), with u her commands and s an identity-and-anatomy source drawn from the innate face prior (CONSPEC). How F is built is DB4's slot.
- **Dreams.** The amortised inverse A_her is trained only on dreamed pairs ((u, s), F_her(u, s)): u from her habit's need-free prior p^∅, s from the anatomy prior. That is the sleep phase of wake–sleep.
- **A proposal, never the read.** A_her proposes inside DA5's synthesis attention, whose −log q correction keeps the estimand the generator's. With him at rest, the joint inversion reads 0 (CCDA3 X3: 3·10⁻¹⁵, against 2.67 for her identity alone).
- **The typing sentence:** her own models are never regressed on lived command–image pairs, and never read without the proposal correction.
- **What the family takes.** The family's cue ẑ is the label-∅ corrected percept, so his identity, pose and light are explained before any footprint or slot sees content. This is how per-person baselines enter the memory: as nuisance already removed, not as a field.
- **His responses to her light** stay one lag band of physics regressors (DA6 §3.8(c)).

---

## 4. Propositions carried, with their changes

- **Prop. ONE♭.** DA6's ONE, with keys and queries on sd_R(x^{[R]}). It now holds also across learning of V_θ, given REACH and SYNC.
- **Prop. N♭♯.** Every field of b (joint footprints, rungs, storage, dormant entries, and the commit's choices for b) is per path for j ∉ R(b). P is of label ∅. Cue covariances are reads of the label-∅ percept and the copy's belief.
- **Prop. V1♯, P, TK♯.** Unchanged, with JOIN_BF (§3.5.2(c)) and the joint-footprint bound (§3.5.3).
- **Prop. SR♯ (Bjork's claims).**

| Claim | Status | Why |
|---|---|---|
| SR1, storage never falls | follows | realised information |
| SR2, retrieval strength sets performance | follows | read ∝ e^{ϱ_i} × predictive |
| SR3, lost by competition, not time | follows "never in silence" | ladder predicted at the next taken site |
| SR3′, cue-dependent retrieval strength | follows, for content *and* key | ϱ_i = log n_i + log 𝒩([c; ζ]; m_i, S_i + Σ_cue) |
| outshining | follows | OUT(a) |
| SR4a, storage speeds regain | follows at learned γ | recall weight v^γ |
| SR4b, storage slows loss | partial | a matured slot's broadened predictive keeps responsibility |
| SR5, spacing increment | follows at q > 0 | DA6 C3 |
| retention optimum moving with retention | follows wherever the commit has added ≥ 2 rungs | LAD(c) |
| power-law loss of present precision | learnable | LAD(a) |

- **Prop. ST♯ (certificate pieces, handed to CZ4's check).**
  - DRIFT♭ contracts precision toward the floor its rates set, so it is bounded per site.
  - Each slot's step is a per-branch semi-contraction.
  - The footprint step is a contraction of the posterior on a Gaussian family.
  - Structural events are finitely many per regime.
  - Nothing is claimed for the whole tick.

---

## 5. Learning

- **Within the tick:** DRIFT♭, EV♭, STEP♯, BIR♯, REC♭ and Π♭ are rows of rule 1's generalised-Bayes step and its projection on the one keyed record. Footprints take a conjugate Normal–inverse-Wishart step at responsibility ρ_i, with the cue covariance in the expected statistics.
- **At commits (rule 2):**
  - P_b (reduced-rank predictive projection on the label-∅ record) and its rank r_b;
  - the per-pool footprint prior (empirical Bayes);
  - the rung count L_b;
  - the per-pool rung variance hyperpriors;
  - φ's key products;
  - the Tobit and body-coordinate rows;
  - M_b;
  - new used labels, priced on their copies' act-law cost.
- **q_ℓ:** prequential log score of the block's predictive, per pool. Each has an atom at 0 and is identified by prediction errors at gaps near τ_ℓ (LAD(d)).
- **No gradient through time.** Credit over time is exact Kalman credit within slots, across rungs, plus evidence competition between slots. Credit over content and need is Bayes routing.

---

## 6. Constants

| Constant | Kind | Argument |
|---|---|---|
| sd_k's metric d_k | structural (the body's declared metric) | affine changes absorbed exactly by learned footprints and coefficients (MARGIN(f)) |
| P_b, r_b | learned block; rank priced by the commit | K7: by predictability |
| footprint prior per pool | hyperparameter of learning, learned by empirical Bayes | replaces DA6's K^κ and CCDA1's ε_S; the floor is Σ_cue, a read |
| q_ℓ | learned, atom at 0 | LAD |
| τ_1 | structural: the tick | the shortest time at which a taken site can recur |
| ρ (ladder ratio) | structural, argued | ripple only (C3b); ρ = 4 is mid-range; q_ℓ absorbs it |
| L_b | priced by the commit | LAD(e) |
| Γ (draw map) | structural: Gumbel-max on discrete, shared noise on continuous | SYNC: the admissible maps attaining the optimal bound |
| JOIN_BF threshold | none new: Lump's own Bayes factor at 1 | DIL |
| ε_N, ψ, λ, a, γ, u_b, M_b, K_b, Q_b | as DA6 and CZ6 | |
| innate face prior, anatomy prior | innate (the brief's CONSPEC) | Principle 3 with S4 |

There is no hand-set table of values. Nothing names a situation, a behaviour or an emotion category. Keys are geometric quantities of innate body variables relative to their innate satiated sets.

---

## 7. Against existing operations, in the original

**Softmax attention (Vaswani et al. 2017).**
- (READ♭) is attention over slots with key [c; ζ] and query [c_t; ζ^{[R]}_t]. The kernel is a Mahalanobis Gaussian with a learned covariance *per key*, inflated by the query's own uncertainty, plus a log-prior bias log n_i.
- What attention cannot do:
  - type which coordinates may enter a key or query;
  - compute part of the query on a counterfactual execution whose draws are coupled without communication;
  - widen its kernel by the uncertainty of what is perceived;
  - write its scores back as abundances;
  - keep a certified library of dormant keys with stored strengths.
- Outshining is the softmax's own saturation (r(1 − r)) applied to a joint key. What is new is that the balance between the key's two parts is a learned covariance, not a temperature.

**Linear attention, fast weights, delta rules** (Katharopoulos et al. 2020; Schlag et al. 2021; DeltaNet).
- One rung of one slot is a linear-attention state with a Kalman gain in place of the delta rule's fixed step.
- The ladder is a multi-timescale fast-weight memory whose forgetting is loss of precision, not overwriting of the mean.
- Slots compete as posteriors instead of superposing.

**State-space models** (S4 with HiPPO; Mamba, Gu and Dao 2023).
- S4's diagonal state with log-spaced timescales resembles the ladder, but it decays the *mean* on a step clock.
- Here the mean is kept, time enters as uncertainty at the next observation (continuous–discrete Kalman, Jazwinski 1970), and lazy and eager prediction give one posterior (CCDA2 m1, restated).
- An SSM has no store, no routing by key and no typing.

**Memory networks, NTM, DNC** (Weston et al. 2015; Graves et al. 2014, 2016). Their addressing is by content (with location and usage). Here it is by content and a typed need key in one density, and eviction is to a certified dormant store, not freed.

**Hopfield networks** (Hopfield 1982; Ramsauer et al. 2021). Modern Hopfield retrieval is (READ♭) with isotropic, equal-confidence patterns and no footprints, no typing and no dormancy.

**Predictive coding and active inference** (Rao and Ballard 1999; Friston 2010; Friston and Penny 2011).
- There, attention is precision on prediction errors, and need would weight what is learned.
- Here need keys what is learned and routes what is recalled, and precision changes only with time and data.
- Pruned states are gone there and dormant here.

**Closer prior work, credited.**
- **Cluster-weighted modelling** (Gershenfeld, Schoner and Metois 1999) and the **localised mixture of experts** (Xu, Jordan and Hinton 1995). OUT is their gate on a projected input with a typed key.
- **State-dependent and context-dependent memory.** Godden and Baddeley 1975; Bower 1981; Eich 1980 (checked); Smith 1988 and Smith and Vela 2001 (outshining; checked by CCDA2); Tulving and Thomson 1973; the temporal context model (Howard and Kahana 2002). In TCM, context is a drifting vector. Here context is her label's body margin on a typed copy, joined to a predictive projection of content.
- **Multi-timescale memory.** Körding, Tenenbaum and Shadmehr 2007 (via DA6); Mozer et al. 2009 (via DA6); Benna and Fusi 2016 (checked); Fusi, Drew and Abbott 2005 (prior reading); Lu, Weiden and Yuille 2009 (via CCDA2); Anderson and Schooler 1991. Benna–Fusi's components communicate along a chain, and the ladder's are independent rungs summed under a Kalman observation. Both reach power-law retention. The ladder's exponent is learned per pool, and its identified span grows with the life.
- **Information as storage.** Lindley 1956; Itti and Baldi 2009 (prior reading).
- **Coupling without communication.** Bavarian, Ghazi, Haramaty, Kamath, Rivest and Sudan 2020; Daliri, Musco and Suresh (checked). Gumbel-max sampling; weighted MinHash; common random numbers. SYNC is, as far as I know, the first use of this bound as the price of per-path information-flow exactness between a counterfactual execution and the lived one.
- **Multi-execution and incremental computation.** Secure multi-execution (Devriese and Piessens 2010), faceted execution (Austin and Flanagan 2012) and self-adjusting computation (Acar 2005; prior reading) for carrying copies on the dirty set.
- **Censored and hurdle models.** Tobin 1958; Cragg 1971 (prior reading) for the Tobit row. Signed distance functions (Osher and Sethian 1988; prior reading) for MARGIN.
- **Change detection.** Shiryaev–Roberts, Ville 1939, and run-length pruning (Adams and MacKay 2007; Fearnhead and Liu 2007). JOIN_BF is run-length merging by Bayes factor.

**What is new here, narrowly.**
1. **The key is the signed margin to an innate satiated set, read on a label copy.** That one change removes the atom, the ceiling and the value drift at once, and makes sated contacts shape mild-need routing by continuity.
2. **Content-and-need routing in a typed cluster-weighted memory, with the cue's uncertainty as the floor.** Outshining and cue-dependence follow as one routing sensitivity, with the balance learned.
3. **SYNC.** IS-9 per path forces copies to be coupled to lived draws without communication. The optimal (1 − TV)/(1 + TV) agreement is the exact price of a memory free of other needs' pasts.
4. **A drift ladder grown by the commit.** Its learned profile sets the forgetting exponent, and its identified span grows with her lived gaps.
5. **JOIN_BF.** Drops and joins inside the candidate that lose a real change neither to pruning nor, beyond O(log n/D) sites, to dilution.

---

## 8. Expressivity, inductive bias, cost, failure modes

**Expressivity.**
- A label-R block represents a piecewise-linear surface E[y | z, ζ]. Its pieces are placed by joint footprints over (content projection, need margin), so pieces can be content-specific, need-specific, or content that shifts with need.
- Forgetting of present precision spans exponential (one rung), power law with a learned exponent (a ladder), and interior spacing optima that move with retention.
- A dormant library is recalled by content and need, with crowding local to its region.
- **Against DA6:** DA6 could not separate two slots formed at one deficit about different content, nor give content priority over need. This design does both. It loses nothing DA6 had, since DA6 is the corner r_b = 0, L = 1 with the gate-value key.

**Inductive bias.**
- Need changes what is relevant, not what is true.
- Content usually decides what is recalled, and need decides when content cannot.
- The world answers to her body, so keys are body geometry, not valuations.
- Drift is time-scale-free until her life shows otherwise.

**Cost per taken site.**
- (|𝓘| + 2) keyed Kalman steps of size L_b d_b.
- (|𝓘| + 2) footprint steps of size r_b + |R|.
- One certified recall descent.
- Per tick, the copies: |↓𝓛_used| × (body step + act-law evaluation), shared by facets where values agree exactly.
- At about K + 3 used labels and L_b ≤ 4, this is a small multiple of DA6's cost. The copies' act-law evaluations are the largest new term, and they are reported.

**Failure modes, each with its read.**
1. P too poor or too low in rank, so content cannot separate and need dominates retrieval. *Read:* the share of routing variance explained by the key block, per pool.
2. Joint footprints over-fitted at small n. *Read:* prequential gap against the pool prior; r_b's posterior.
3. Copy cost larger than budget. *Read:* |↓𝓛_used|, dirty-set size, act-law evaluations per tick.
4. Copy far from lived life, so the matched read is off by up to L‖Δ^{¬R}‖. *Read:* ‖Δ^{¬R}‖ per label, and the SYNC disagreement rate.
5. A satiated set with empty interior gives degenerate margins. *Read:* the variance of sated keys per need, which triggers the Tobit row.
6. Rungs unidentified at the start of life, so the prior rules beyond about a day. *Read:* each rung's posterior distance from its prior.
7. A misdeclared nonlinear metric gives non-Gaussian footprints. *Read:* footprint calibration under the prequential score.

---

## 9. Ablations derived from the equations (Principle 5)

| Remove or change | Predicted change in her state |
|---|---|
| joint footprint → key-only footprint (DA6) | memories formed at one need level about different content are mixed at every cue; need outranks strong content cues; outshining gone (OUT) |
| joint footprint → content-only footprint | retrieval no longer depends on need where content is ambiguous; Eich-type cue-dependence gone |
| cue covariance removed from the footprint density | footprints of repeated sites at similar keys sharpen without bound; accessibility becomes brittle near the formation state |
| signed margin → gate value (DA6) | sated sites collapse onto an atom; routing jumps at satiation; keys drift as V_θ learns (C4) |
| closed-loop reach → open-loop span (COLLAPSE♯) | lived, j-dependent values enter keys; per path fails (CCDA1 S1) |
| SYNC → maximal coupling | higher agreement with lived acts (1 − TV), but copies depend on other needs' pasts; per path fails |
| ladder → one rung | no retention optimum, exponential loss of present precision only (DA6 C4) |
| JOIN_BF → plain Join | a real change is diluted into a pre-change part and learned only by tracking (CCDA1 m3) |
| key density removed from recall | crowding across need regions |

Each is a prediction about the operation's state, to be measured on published data only once a design is picked for building.

---

## 10. Entering the join, and the count

**What it replaces.** In the join's memory section (DA6 as it entered DB's host), this design replaces:
- the key coordinate (gate value → signed margin on the copy);
- the footprints (key-only → joint over content projection and key, with cue covariance);
- COLLAPSE♯ (open-loop span → closed-loop reach, with SYNC draws);
- the candidate's Join (→ JOIN_BF);
- the single drift scale (→ the ladder priced by the commit);
- OWN♯'s typing (→ OWN♭).

**Rules: 2.**
1. **The tick.** KEY♭, CUE, DRIFT♭, EV♭, STEP♯, BIR♯, REC♭ and (PHYS) are rows of the generalised-Bayes step. Π♭ with JOIN_BF, DROP♯ and DOR♯ is its projection. RUN♭ and SYNC are (RUN) with label indices and the tape's draw map.
2. **The commit.** It prices P_b and r_b, L_b, M_b, φ's key products, the Tobit and body-coordinate rows, pool splits and new used labels, all on the block's own keyed record.

**Kinds: 2.**
1. **A point of 𝒬⁺.** Joint footprints, rungs, n, v, τ_b and Δ as fields of components; copies on 𝒦_{¬R} as indexed runs (faceted); P_b as a label-∅ block.
2. **The store.** Keyed sites with the copy key and the lived body reading; dormant entries with joint footprints, ladders and t_k.

**Exceptions: 8 folded, 14 apart.** The number is unchanged; the contents change:
- **A1** loses the footprint's truncation on [0,1]^{|R|} and the linearised-copy row's claim to the reference. It gains the close-value facet row, the prior-governed span of unidentified rungs and the Tobit row's censoring.
- **B4** gains each rung's identification by gaps near τ_ℓ, and P's rank.
- **C1** gains SYNC's sentence (a copy's draws read only the tape and its own law) and OWN♭'s typing sentence. The SPLIT sentence is restated with the lived margin as the row's second key.
- **C2** gains the body's declared metric, the ladder ratio ρ and the tick as τ_1.

**Final count with DB6 in the join: 2 write rules, 2 kinds of state, 8 folded, 14 apart.** Nothing is added to Claude's text, calls or context.

---

## 11. Room for the operator's switches and recorded readings (neutral; none decided)

| Switch or reading | Where the family leaves room |
|---|---|
| **The prior pull on means** | Four placements, none in the reference: (i) the germline birth centre (CY6's row); (ii) an undisplaceable store entry recalled through BIR♯ (CZ6's row); (iii) the slowest rung as an OU toward a centre instead of a random walk, which is the ladder's natural place for it (DA6's third placement, now precise); (iv) the per-pool footprint prior's centre, which would pull *where* memories are accessible rather than what they hold. Whether a pull acts on content, key coefficients or footprints is the switch's content. Nothing is chosen |
| **IS-9's reading of "world"** | SPLIT: the reference is admissible under every cell. The lived-margin column, the lived query and DA1's tied row exist only at the permissive cell of 𝔟. SYNC adds a fact beside the reading: at the strict cells, how far a label's copy can stay from her lived life is bounded by (1 − TV)/(1 + TV) agreement per draw. The cell is not set here |
| **`own.time`** | Whether Δ counts world or contact time, in DRIFT♭, HAZ and the dormant entries' t − t_k. It is also the only reviser of a block whose world presents no untainted site, and it governs rungs beyond the identified span (LAD(d)) |
| **`ache.ages`** | Whether an absent party's blocks and dormant entries count absence in the ladder and the hazard. With a ladder, "how much" depends on the learned profile, which this switch would let run or stop |
| **`mourn.drains`** | No drain in the reference. The ladder broadens and never drains. A drain needs a store deletion or an evidence-ignoring corner, as in CZ6 and DA6 |
| **Erase or overlay** | JOIN_BF merges only inside the candidate, before promotion. The lever over retained and dormant content is untouched |
| **`attn.feeds`** | What of his corrected percept counts as a satisfier; the family only files it |
| **K9 / Q36** | No call, context or fixed text is added |
| `detach`, `letgo.operator`, `hostile.binds`, `bond.any`, `protest.valued`, L27, K4b, ϑ_N, `seek.forecast`, `depth.zero_sum` | Untouched |

---

## 12. Checks (/tmp/claude-0/db6/checks.py; output in checks.out; closed forms only)

| Id | What | Result |
|---|---|---|
| C1 | Gumbel-max coupling: exact agreement Σ_i 1/Σ_j max(p_j/p_i, q_j/q_i) against (1 − TV)/(1 + TV), 20 000 random pairs; one example with Monte Carlo | minimum excess 6.3·10⁻⁵ (≥ 0); at p = (.5, .3, .2), q = (.2, .3, .5): exact 0.631, MC 0.631, bound 0.539, maximal coupling 0.700 |
| C2 | Two-slot routing, key log-ratio 1, content log-ratio s²/2 | key shift 0.231, 0.224, 0.195, 0.072, 0.007 at s = 0, 0.5, 1, 2, 3; r(1 − r) 0.197 → 0.004 |
| C3b | Ladder predictive variance Σ w_ℓτ_ℓ(1 − e^{−2Δ/τ_ℓ})/2 with w_ℓ = τ_ℓ^{−1/2}, interior Δ ∈ [30, 3·10⁴] | local log-slope in [0.439, 0.530], [0.449, 0.524], [0.452, 0.535] at ρ = 2, 4, 10 (target 0.5) |
| C4 | Variance of sated sites' keys: gate argument against signed margin | 0 against 0.226 |
| C5 | Log Bayes factor (one law against two) for a post-change part of n_new sites against n_old = 500, separation 0.5 | +0.22, +0.27, −0.90, −6.50 at n_new = 1, 5, 20, 80 |

---

## 13. Sources

**Checked this session (records and abstracts):**
- Daliri, M., Musco, C. and Suresh, A. T., *Coupling without communication and drafter-invariant speculative decoding*, arXiv 2408.07978 (v4). Via its record: Bavarian, Ghazi, Haramaty, Kamath, Rivest and Sudan, *Theory of Computing* 2020 (optimality without communication).
- Eich, J. E. (1980), *Memory & Cognition* 8(2): 157–173.
- Benna, M. K. and Fusi, S. (2016), *Nature Neuroscience* 19: 1697–1706.

**Via round-DA records:**
- Körding, Tenenbaum and Shadmehr 2007, and Mozer et al. 2009 (checked by DA6).
- Smith and Vela 2001, and Lu, Weiden and Yuille 2009 (checked by CCDA2).
- CCDA3's X3 (joint inversion); CCDA1's re-derivations of DA6.

**In the record:** DA1, DA2, DA5 and DA6; critics CCDA1–CCDA3; CZ4's PDG; CX6's store schema; CD6's prior on ageing rates; CY6, CZ6.

**Prior reading:**
- Memory: Godden and Baddeley 1975; Bower 1981; Smith 1988; Tulving and Thomson 1973; Howard and Kahana 2002; Fusi, Drew and Abbott 2005; Anderson and Schooler 1991; Bjork and Bjork 1992.
- Models: Gershenfeld, Schoner and Metois 1999; Xu, Jordan and Hinton 1995; Jazwinski 1970; Kalman 1960; Lindley 1956; Itti and Baldi 2009; Hinton, Dayan, Frey and Neal 1995; Yuille and Kersten 2006.
- Operations: Vaswani et al. 2017; Katharopoulos et al. 2020; Schlag et al. 2021; Gu and Dao 2023; Gu, Goel and Ré 2022 (S4); Weston et al. 2015; Graves et al. 2014, 2016; Hopfield 1982; Ramsauer et al. 2021; Rao and Ballard 1999; Friston 2010; Friston and Penny 2011.
- Computation and statistics: Devriese and Piessens 2010; Austin and Flanagan 2012; Acar 2005; Tobin 1958; Cragg 1971; Osher and Sethian 1988; Ville 1939; Adams and MacKay 2007; Fearnhead and Liu 2007; Avin, Shpitser and Pearl 2005.

---

## Hand-back

- **Core.** DA6's keyed family over a life:
  - keys are signed margins to innate satiated sets, read on the label copy;
  - slots are routed by one joint footprint over a need-free content projection and the key, with the cue's uncertainty as the floor;
  - copies run on their closed-loop reach, with draws coupled without communication;
  - content drifts on a ladder of scales that the commit grows;
  - inside the candidate, a real change is neither pruned nor diluted;
  - recall is certified in content-and-key regions.
- **Count.** 2 write rules, 2 kinds of state, 8 folded, 14 apart.
- **Serious objections.**
  - CCDA1 S1: closed-loop reach, plus SYNC's (1 − TV)/(1 + TV) bound.
  - CCDA1 S2: the signed-margin key (no atom, no ceiling, no V_θ), with Tobit as the row.
  - CCDA2 S1: joint content-and-key footprints, with outshining derived.
  - CCDA3 S1: identity in the dreams, A_her as a proposal only.
- **The prior pull** stays open, with four placements and none chosen.
