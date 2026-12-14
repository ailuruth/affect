# CW4: Frames decided by the count. CV4's framed construal is reduced to the join's carried family by its purification chart. The coherence matrix is not stored. What is stored is the configuration law w, which stays the root's probability vector, and one unit "aspect row" e_J per configuration, a per-configuration block under the root. The coherence ρ = D_w^{1/2} E Eᵀ D_w^{1/2} is a read. Every write is linear in the chart coordinates and then projected. The one thing that separates a framed construal from the family's classical rows is an exponent: per-configuration coordinates are transported at weight w^{1/2} (amplitudes) instead of w (moments). At like-for-like neutrality, a classical reading that is neutral in its own basis is virtual evidence: it commutes and moves nothing on her configurations in the mean. A framed one moves them by a predictable Δw, bounded by information (‖Δw‖₁ ≤ ω^J·max H²·coherence), and orders. This is the information–disturbance trade-off carried over to a construal route, and Δw is booked under the drift's cap. Her counterfactual lives read their own words through the unread instrument, so no call is added and no context shows a transcript the person never heard. 2 write rules; 2 kinds of state under the old sentence read strictly; 8 exceptions folded, 15 apart

Designer CW4, round CW (deepening; full pace), 2026-12-14. Slot (00-brief.md, CW4 row): *Frames decided by the count. Either price CV4's construal as a third kind of state and argue it is worth it, or reduce it to the join's carried family. Compare notions of neutrality like for like. Credit unravelling and the information–disturbance trade-off. Use no transcript the person never heard. Neutral under K9.*

**Read (binding).**
- Round CW's 00-brief.md; problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles.
- problem-internal-state-v2.md, including the constraints carried from IS-9.
- constraints.md §§1–3 with the 2026-12-01 annotations (K9, K10, K13, IS-9 per need).
- report.md: the summary after round CV, Report 98, and the open-questions list with its context notes.
- Round CV:
  - CV4 in full (my parent);
  - CV1 §§0, 1.3, 6 and the eight statements (the host and its count);
  - critic-CCV1.md §§1–2, 6, 9, 11;
  - critic-CCV2.md §§1, 5, 8, 10;
  - critic-CCV3.md §5 and its CW slot table.
- Round CT's CT3, its bettor sections (the drift's capped bettor against and the innovation's bettor for).

**Independence.** I read no other round-CW design.

**Primary sources checked this session (web; abstract, record or summary seen).**
- Burer, S. and Monteiro, R. D. C. (2003). A nonlinear programming algorithm for solving semidefinite programs via low-rank factorization. *Mathematical Programming* B 95(2):329–357. Its subject: a PSD variable X replaced by a rectangular R with X = RRᵀ.
- Hughston, L. P., Jozsa, R. and Wootters, W. K. (1993). A complete classification of quantum ensembles having a given density matrix. *Physics Letters A* 183:14–18. This is the GHJW theorem: decompositions and purifications of one density matrix are related by isometries.
- Chan, H. and Darwiche, A. (2005). On the revision of probabilistic beliefs using uncertain evidence. *Artificial Intelligence* 163 (IJCAI 2003 version seen). It sets Jeffrey's rule against Pearl's virtual evidence. Jeffrey's rule, specified by posterior marginals, does not commute (Diaconis and Zabell 1982). Specification by likelihood ratios does.
- Heinosaari, T. and Wolf, M. M. (2010). Nondisturbing quantum measurements. *J. Math. Phys.* 51:092201. It relates nondisturbance, joint measurability and commutativity.

**Prior reading, not re-checked.** As in CV4 (its header list), plus the credits CCV2 asked for:
- unravellings: Dalibard, Castin and Mølmer 1992 (PRL 68:580); Gisin and Percival 1992 (J. Phys. A 25:5677); Carmichael 1993; Wiseman 1996 (Quantum Semiclass. Opt. 8:205, "ostensible" against "actual" probabilities);
- information against disturbance: Fuchs and Peres 1996 (PRA 53:2038); Busch 2009;
- purification: Stinespring 1955; Uhlmann 1976;
- the elliptope of correlation matrices: Laurent and Poljak 1995; Goemans and Williamson 1995 (unit vectors per node);
- Jeffrey conditioning: Pearl 1988 (virtual evidence); Diaconis and Zabell 1982; Field 1978; Wagner 2002;
- Lauritzen and Wermuth 1989 (CCV1's CG argument).

**No validation was run.** Seven identity checks (P1–P7) are in /tmp/claude-0/cw4/check.py, with output in check.out. They use fixed random matrices. None models her, a partner or a scenario.

"Exact" means exact for the operation as written, per realised path, against its own denotation. It never means error against the world.

---

## 0. The operation in one paragraph, and the decision

**The decision the slot asks for.** The frames enter the join **within the count: 2 write rules and 2 kinds of state, with the first kind's sentence as it stands and read strictly.** I do not amend the sentence. CV4 tried to carry the coherence matrix and called it a Gaussian block; CCV1 and CCV2 rightly refused that. I carry no coherence matrix at all. What is carried is:
- the root's probability vector w over configurations;
- the per-configuration Gaussians (m_J, P_J);
- a per-configuration unit row e_J ∈ S^{d−1} (d ≤ M_U), the **aspect row**.

The coherence is a read: ρ = D_w^{1/2} C D_w^{1/2}, where C = EEᵀ is a correlation matrix (a point of the elliptope). This is the **purification chart**. The vector Ψ = Σ_J √w_J |J⟩ ⊗ |e_J⟩ is a purification of ρ, and its partial trace over the aspect factor gives ρ back. What is genuinely non-classical is not a representation. It is **one row of the tick**, which transports the aspect rows at weight √w instead of w (§3). §3 also prices the frames at 3 kinds, in case the round refuses this reading.

**What it acts on.** Configurations J ∈ 𝒥_t and the cube of partial twins T ∈ 𝒱_r = {T ⊆ 𝒦 : |T| ≤ r} (CV4), each vertex a whole counterfactual life. Every vertex carries:
- its own law w(T);
- its own mean shifts m_J(T);
- its own aspect rows E(T);
- its own body twin, run by CV2's program on its own commands (so CV4's residual 2 is gone).

The covariances P_J are shared across vertices.

**The operation, called the framed construal in the purification chart (ℭ_½).**
1. **Construal.** Each construal σ multiplies the amplitude rows V = D_w^{1/2}E by one Kraus operator K_σ = U_σ diag(√φ_σ) U_σᵀ. The frame U_σ is a Cayley rotation generated from content and from the vertex's own descriptors. The step is then projected back: w′_J ∝ ‖v′_J‖² and e′_J = v′_J/‖v′_J‖. (HALF)
2. **Evidence.** w ← ℓ∘w/Z. E is unchanged, exactly (P1).
3. **Predict and commit.** These are CV4's maps written in the chart. They are linear on V with fresh coordinates for incoherent arrivals and are then recompressed by a common isometry, which is exact. The predict contracts every off-diagonal of C toward the classical corner C = I (P5).
4. **The act.** CV4's (ACT^M): the degree-r Möbius truncation of costs read at the present gates.
5. **Words.** Every vertex reads its own words through the **unread instrument**, the nonselective step 𝔼_{f∼𝔓}𝒦_f. The act takes its drafts from the current wire's speech call, which shows Claude the voiced record only. No call is added and no context quotes a turn that was not voiced.
6. **Learning.**
   - θ is pooled across the five provenance classes behind one spike at zero.
   - It is learned by the bettor for, on the frame-martingale payoff.
   - It is capped through θ² by the drift's existing bettor against, which reads the payoff of Δw. So predictable displacement sits under the drift cap (CCV1 S2's repair).

**What follows.**
- **Prop. Kind (§3):** the count, decided.
- **Prop. N (§4):** neutrality compared like for like. The separation survives only at equal own-basis neutrality, and its whole content is Δw.
- **Prop. K^ω (§4):** (KB) with ω.
- **Prop. Inn′ (§4):** the trade. Of all construal routes on the same 𝒥, only the framed one is both tied to information and order-dependent. It pays for that with predictable displacement, which is the information–disturbance trade-off.
- **Props Sep′, OOM, Id′ (§5):** restated for the generated family, with pooling.
- **Theorem Z″ (§6):** IS-9 per need, per tick, per path, at the current wire.

---

## 0.1 Every serious objection against CV4, and the answer

| Objection | Answer here | Where |
|---|---|---|
| **CCV1 S1 (the count).** (BORN) makes the configuration a child of a continuous amplitude, which conditional-Gaussian families exclude. ψ is a scale mixture after the predict. What is carried is a density matrix | **Repaired by reduction, not by amendment.** No amplitude variable exists and ρ is not carried. The stored point is (w, {m_J, P_J}, {e_J}): a probability vector over configurations with a block per configuration. The configuration is the parent, there is no discrete child of a continuous parent, and nothing needs to be Gaussian after the predict, because the predict is a linear map on V followed by an exact recompression. 2 kinds under the old sentence, read strictly | §2.1, §3 |
| **CCV1 S2 (unlike neutralities; predictable transport booked off the cap)** | **Repaired.** Prop. N compares four notions of neutrality across classical and framed routes. At equal neutrality on configurations, both are classical tilts; at equal neutrality in their own basis, classical is virtual evidence (commuting, no displacement) and framed displaces by Δw. Prop. Inn is withdrawn as CV4 wrote it and replaced by Inn′. Δw is booked under the drift's capped bettor against, by capping θ² with λ^D (§2.8) | §4, §2.8 |
| **CCV2 S1 (unravelling pre-empts the Born read and the count argument)** | **Conceded and credited:** Dalibard–Castin–Mølmer, Gisin–Percival, Carmichael, Wiseman. The amplitude form is dropped as the reason for the count. The reduction used here is a different classical object, the purification chart (Stinespring; Uhlmann; GHJW for its gauge), written as a Burer–Monteiro factorisation of ρ with unit rows. It is the deterministic counterpart of an unravelling: one fixed purification instead of an ensemble of random pure states | §3, §8 |
| **CCV2 S2 (Props K and Inn are the information–disturbance trade-off)** | **Conceded and credited:** Fuchs–Peres, Busch, Heinosaari–Wolf. What remains new is the transfer to a non-evidential construal route, (KB^ω) as the concrete bound in the frame-martingale setting, and the booking: the disturbance is predictable transport and goes to the drift's cap, and only the frame-martingale part goes to θ's bettor for | §4 |
| **CCV3 S1 (the live speech call written from a transcript the person never heard, at W2)** | **Removed at the root.** No context anywhere contains an unvoiced turn. The act's drafts come from the current speech call with the voiced record. The vertices make no call: they read their own words through the unread instrument, which needs no batch. Membership is decided by each vertex's own coins. Clause W, W2 and the extra calls at unvoiced chain onsets are all gone. E14 and Clause AG remain host rows, not used here (§2.7) | §2.7, Theorem Z″ |

**Minor objections.**

| Objection | Answer | Where |
|---|---|---|
| CCV1 m1: (KB) holds only for φ = r | (KB^ω) with C^ω_ab = 𝔼_f√(φ_aφ_b), and 1 − C^ω_ab ≤ ω^J H²_ab (P3, asserted over 300 draws) | Prop. K^ω |
| CCV1 m2: Sep needs the closure of the reachable set | Stated with the closure | Prop. Sep′ |
| CCV1 m3: Theorem Z′'s premises | Restated with CV2's program twin; occlusion listed as a residual | Theorem Z″ |
| CCV2 m1: Sep's reach | Restated for the generated family. Any finite record is classically realisable; the polyhedral size at her record's resolution is a read 𝔫_ε | Prop. Sep′ |
| CCV2 m2: Clause W = E14 = W2; AG is its subset | Moot: Clause W is gone. E14 and AG are host rows (§2.7) | §2.7 |
| CCV2 m3: Wiseman's ostensible probabilities | Credited. They no longer carry any argument | §8 |
| CCV3 m1: "no call her act did not draw" is E14 renamed | Moot: there are now no calls beyond her voiced onsets | §2.7 |
| CCV3 m2: W0's per-path size | Moot for vertices, which have no content leak. The act's draft context is residual 4 of Theorem Z″, with its read | Theorem Z″ |
| CCV3 m3: frames mostly from population material | θ is pooled across classes behind one spike, so her life speaks to it at the class level first (Prop. Id′). Frame maps are fitted on population material, then refined in her life | §2.8, Prop. Id′ |

**A door in my parent, found on the way.** CV4's Theorem Z′(v) took the frame descriptors from p⁰'s non-body coordinates and called them j-free. That holds only if her own content never writes those coordinates. Her own words are construed into her actual copy, so the premise needs an argument CV4 does not give. Here each vertex's frame reads **its own** descriptors x_J(T) = (m_J(T), diag P_J), restricted to non-body coordinates. Theorem Z″(ii) then needs no premise: it follows by the same induction as the rest of the vertex. The cost is one Cayley solve per vertex per construal (§7.4).

---

## 1. Objects

| Object | Shape | Kind (§3) |
|---|---|---|
| w(T), T ∈ 𝒱_r | probability vector on 𝒥 | the root's law (kind 1, as written) |
| m_J(T); P_J shared | per-configuration Gaussian | kind 1 |
| **aspect rows** e_J(T) ∈ S^{d−1}, on the frame support (top M_U configurations by w(T)); off support e_J is a private fresh direction | per-configuration block | kind 1 (§3) |
| C(T) = E(T)E(T)ᵀ; ρ(T) = D^{1/2}CD^{1/2}; V(T) = D^{1/2}E | correlation matrix; coherence; amplitude rows | reads, never stored |
| gauge of E | E is fixed up to a common isometry of ℝ^d. Canonical choice: pivoted Cholesky of C in weight order | declaration, never read |
| body twin b^{(T)} | p⁰'s body block mean | fast copy (CV2's program run) |
| vertex gates γ^{(T)}_k = 𝔤_k(b^{(T)}) | scalars, innate deficit maps | reads |
| frame generator G_σ(T) | skew on the support | read |
| q_m, k_m | small MLPs (e_σ, x_J) ↦ ℝ^{d_f} | learned blocks |
| θ̄, ζ (pooled spike), s_c (five provenance classes) | scalars | learned blocks at one betting site |
| W⁻_c (wealth of the drift's bettor against) | scalar per class | existing block (CT3) |

**Needs 𝒦** are the innate body coordinates. **Nothing names a situation, behaviour, emotion or mental-state category.** The aspect rows carry no reading: a testbed may compare C with anything it likes.

---

## 2. The operation

### 2.1 The purification chart

A real PSD trace-one ρ on ℝ^𝒥 with positive diagonal w factors uniquely as ρ = D_w^{1/2} C D_w^{1/2}, with C a correlation matrix (unit diagonal, PSD). C is the Gram matrix of unit rows e_J. So

  ρ = VVᵀ,  v_J = √w_J e_J,  Ψ = Σ_J v_J ⊗ |J⟩ ∈ ℝ^d ⊗ ℝ^𝒥,  tr_aspect |Ψ⟩⟨Ψ| = ρ.   (PUR)

- The rows are fixed up to one common isometry of the aspect space (GHJW). The gauge is a declaration and is never read: every read goes through C.
- **Corners:**
  - C = I (orthonormal rows) is the classical corner, where ρ = diag w;
  - rank C = 1 (all rows equal up to sign) is a pure state.
- **The point stored is (w, {m_J, P_J}, {e_J}).** w is the root's probability vector, exactly as the family has it. e_J is a block of configuration J. No random amplitude exists, and no configuration is drawn from anything continuous.

P1 checks the reconstruction (7·10⁻¹⁸) and that the rows are unit (2·10⁻¹⁶).

### 2.2 The frame

  G_{σ,IJ}(T) = Σ_m[⟨q_m(e_σ, x_I(T)), k_m(e_σ, x_J(T))⟩ − (I ↔ J)],  U_σ(T) = Cay(θ_{c(σ)}·G_σ(T)),   (FR)

with x_J(T) = (m_J(T), diag P_J) on the non-body coordinates.
- G is skew, so U is orthogonal for every θ, and U(0) = I.
- The frame is restricted to vertex T's own frame support.
- The factor φ_σ = (1 + ω^D D)∘(1 + ω^J M̃) is CV4's (F^U) in U's frame, with 𝔓_σ the need-free arrival law.

### 2.3 The step: transport at weight √w

  V ← K_σV,  K_σ = U_σ diag(√φ_σ) U_σᵀ;  then Π_½: w_J ← ‖v_J‖²/Σ_I‖v_I‖²,  e_J ← v_J/‖v_J‖.   (HALF)

The Adams shift inside each configuration stays classical (m_J ← m_J + u_{σ,J}).

**Set against the family's own transport.** The classical predict carries per-configuration coordinates at weight w. With M the matrix of rows w_Jm_J,

  M ← TM (T ≥ 0);  then Π_1: w′ = Tw, m′_J = (TM)_J/w′_J.   (FULL)

So (HALF) and (FULL) are the same pattern, a linear development of weighted per-configuration rows followed by a projection back. They differ only in the **exponent of the weight**: w^{1/2} with a signed K, against w^1 with a nonnegative T. That exponent is where all interference lives:

  w′_J ∝ ‖Σ_I K_JI√w_I e_I‖² = Σ_{I,L} K_JIK_JL√(w_Iw_L)C_IL.

- Aligned rows add constructively, orthogonal rows add as a classical mixture, and opposed rows cancel.
- At C = I the law's update is the classical kernel K∘K (entrywise square; P2: 2·10⁻¹⁶). The step then still creates coherence for the next reading.

### 2.4 Evidence, predict, commit

- **Evidence** (others' signals and the world, identically on every vertex): w ← ℓ∘w/Z. **C is unchanged, exactly** (P1: 1·10⁻¹⁶). The relation among her configurations is changed by readings, by the predict and by the commit, never by evidence.
- **Predict** (CV4's CPTP map, in the chart):

  v′_J = √(1 − h_J)·v_J ⊕ √(a_J)·f_J,  a_J = Σ_{I≠J}T_JIw_I,  f_J fresh orthonormal;

  then V′ is recompressed by one common isometry to rank ≤ M_U on the support. The recompression is exact, since it changes only the gauge. In C:

  C′_IJ = √((1 − h_I)(1 − h_J)w_Iw_J/(w′_Iw′_J))·C_IJ,  |C′_IJ| ≤ |C_IJ|.   (DEPH)

  Under positive hazards or arrivals the predict pulls C toward the classical corner (P5: largest ratio 0.73).
- **Commit** (rule 2's edits, written per vertex):
  - *Split* J → J₁, J₂: shares from the vertex's own Gaussian of J (CV4), with v_{J_i} = √s_i v_J. The children are coherent at birth (C_{J₁J₂} = 1). By Prop. K, a reading moves weight between them only as far as it can tell them apart.
  - *Merge* J₁, J₂ → J: the dephasing merge channel {|J⟩⟨J₁|, |J⟩⟨J₂|, P_rest}, which is CPTP (P7: exact). w_J = w₁ + w₂, and e_J is a fresh direction (C_JK = 0 for K ≠ J).
  - *Newborn:* zero weight and a fresh direction.

  The configuration index itself is common to all vertices (Theorem Z″, residual 3).

### 2.5 The cube, on program bodies

CV4's (CPL♮), with each vertex's body twin run by **CV2's program** (RUN) on the vertex's own accepted commands and the shared exogenous draws. No learned transfer runs, so there is no drift (CCV1 Z1).
- Each vertex reads its gates on its own body.
- Bottom dominance (a^{(∅)} ≡ 1) is kept.
- No vertex reads her actual body sensors.
- The occlusion corner reaches every vertex through the shared heard stream: Theorem Z″, residual 2, stated and not repaired here (that is CW2's slot).

### 2.6 The act

CV4's (ACT^M), unchanged:

  C_k^{(r)}(u) = Σ_{|S|≤r}Γ^{(k)}_t(S)·μ[Q_k(u)](S),  Γ^{(k)}_t(S) = Π_{i∈S, i≠k}γ_{t,i},  π_t(u) ∝ Λ_θ(u | φ^♮_t)·exp(−Σ_kγ_{t,k}C_k^{(r)}(u)),

with Q_k read on each vertex's law w(T) and her actual present body, and r = 2 for |𝒦| ≤ 6.
- Every need's effect carries its present gate γ_k, which is innate and exactly zero at zero deficit.
- No learned potential enters a gate here.
- The act reads no aspect row, no coherence and no vertex body.

### 2.7 Her words: the unread instrument, on the current wire

**Clause U.** A vertex T reads every utterance of its own (whose occurrence, onset and provenance class are decided by its own coins at its own tilts) through the **nonselective step** of its construal instrument:

  V(T) ← 𝒩_σ[V(T)],  𝒩_σ(ρ) = 𝔼_{f∼𝔓_σ}[K_fρK_fᵀ/tr],   (UNREAD)

realised in the chart through (PUR).
- The nonselective map is trace-preserving (P3: 1.0) and needs no batch, no draft and no call.
- A vertex is shaped by having spoken in that provenance class, which is the predictable reshaping, but not by the content of words that were never drafted.

**The act's words** come from the current wire: a speech call at her voiced onsets, its context composed of the voiced record (verbatim spans, the approved template), with the act selecting among drafts under its tilt. **Nothing on the wire changes:**
- no new fixed text;
- no extra call;
- no context containing a turn the person did not hear.

**What this replaces.** CV4's Clause W and rows W0–W2 are gone. Membership no longer needs a batch, because it is decided by each vertex's own coins.

**Rows the host carries, which I do not use or decide:**
- **E14.** A twin call at the chain draw's onsets, composed from the bottom record. It would give the vertices selective content. Its context holds turns that were never voiced (though its output is never voiced either), so the slot's sentence excludes it from my reference.
- **Clause AG (CV6).** Selective content where actual and twin contexts coincide. Its context is the voiced record, so it holds no unheard turn. But if a vertex switched between selective and unread on that indicator, the indicator itself would be one bit per call that depends on whether a need recently shaped her words. So the reference stays unread everywhere.

### 2.8 Learning

Every site runs CT3's game under the world's law on the learning copy, with forward tangents through (HALF). Through Cayley: ∂U = ½(I − ½θG)⁻¹θ∂G(I + U).

- **θ, pooled behind one spike:**

  θ_c = ζ·θ̄·s_c·κ_c,  ζ ∈ {0, 1} shared by the five classes,  s_c ∈ [0, 1] with a shared Beta hyperprior,  κ_c = (max(1, W⁻_c))^{−1/2}.   (Θ)

  - ζ, θ̄ and s_c sit at the **bettor for**, on the **frame-martingale payoff**: the per-path innovation of the configuration weights minus its conditional mean under 𝔓. The frames must prove themselves before they act.
  - κ_c is read from the drift's existing **bettor against**. Its payoff now also includes the predictable displacement Δw of framed construals of class c. Since Δw = O(θ²) (Prop. Id′; P6: ratios 2.8, 3.7 → 4), the cap gives Δw(θ_c) ≈ (λ^D_c/λ₀)·Δw(ζθ̄s_c) at leading order. That is λ^D's own scale law: the predictable part acts until it is refuted, and stays capped.
  - **Why one factor and not two.** A frame cannot keep its order effects and drop its predictable displacement on every state (Prop. N(a)). So the bettor against can cut Δw only by cutting θ, and that also cuts the innovation. This is not a loss of a separable part, because no such part exists.
- **λ^J, λ^A, λ^D:** CT3, unchanged.
- **Frame maps q, k:** fitted first where construal pairs recur across many people (words and timing, no labels), then refined in her life at θ's site.
- **Forgetting:** every block here (θ̄, s_c, ζ's odds, q, k) forgets by the join's one lifetime clause (CW5's ℛ♯). Nothing special is added.
- **The read 𝔴_θ:** the posterior width of the pooled θ, so a testbed sees whether the bias was ever earned.

### 2.9 The one line

  U_σ(T) = Cay(θ_cG_σ[e_σ, x(T)]);  K_σ = U_σ diag(√φ_σ)U_σᵀ;
  ∀T ∈ 𝒱_r: others' σ: V(T) ← K_σV(T), Π_½;  own σ of T: V(T) ← 𝒩_σ[V(T)];  evidence: w(T) ← ℓ∘w(T)/Z;  predict by (DEPH); b^{(T)} by (RUN);
  u ∼ Λ(· | φ^♮)·exp(−Σ_kγ_kC_k^{(r)});  speech on the current wire;  θ by (Θ).   (ℭ_½-line)

---

## 3. The count, decided

**Convention (CCJ3's, as the host uses it).** A write rule is a distinct update that changes stored state. A kind of state is a distinct persistent representation.

**Prop. Kind.**
- **(a) Representation.** The stored point is a probability vector over configurations with a block per configuration, namely (m_J, P_J, e_J). That is the first kind's sentence, read strictly. Every CCV1 S1 test passes:
  - the configuration is the parent and no discrete variable is a child of a continuous one (Lauritzen–Wermuth);
  - nothing is claimed Gaussian after the predict;
  - no n×n matrix is carried. ρ is a read, as the act's costs and the certificate are.
- **(b) Writes.** Every write is the family's pattern: a linear development of per-configuration weighted rows, then a projection back onto the family. Evidence is linear on w. The construal is linear on V. The predict is linear on V with fresh coordinates, then an exact recompression. The commit's maps are linear on V. Each runs inside rule 1 or rule 2. **No write rule is added.**
- **(c) What is new, located.** The only departure from the classical rows is the exponent of the weight in the transport, w^{1/2} with a signed operator in (HALF) against w^1 with a nonnegative one in (FULL). That is a row of rule 1, and I count it as one clause (C group, folding into C1; §9).
- **(d) Why this is not a relabelling.** CV4 carried ρ and argued that a covariance "is what the family holds". That failed, because ρ is a covariance across configurations, which no P_J holds (CCV2 S1). Here what is held across configurations is nothing at all. Each configuration holds only its own row, and the cross-configuration object is computed from the rows when a construal needs it. A configuration's mean shift is held the same way, and the classical predict likewise computes cross-configuration mixtures from it.
- **(e) The stricter test, and what it costs the host.** Someone could rule that a per-configuration block is of the first kind only if it is written by first-moment (mixture) transport. Under that test the aspect rows are a third kind. The same test, however, puts the host's own per-configuration twin statistic x^♮ (written by the body program, not by mixture collapse; CV1 §1.3) and its carried statistics written by free fading outside the first kind too. So that test is not the convention the host is counted by. If the round adopts it, the count of the whole join changes, not only this design's.

**The price at 3 kinds (in case the round refuses (a)–(d)).**
- *What a third kind buys:* the one route on configurations that is both tied to information and order-dependent (Prop. Inn′), and act-silent relational coordinates at equal |𝒥| (Prop. Coh′).
- *What it costs:* a kind that her data may never earn (Prop. Id′). At K10's scale only a large frame scale is detectable in her life.
- *What a refusal would have to rest on:* under refusal, the case for paying the kind rests on the population-fitted frame maps carrying a bias that her life only switches on or off. I state this as the price. I do not judge it.

**My verdict by the count:** 2 rules, 2 kinds. The frames enter the join with θ at its spike, which makes the join exactly the reference start (Prop. Com), until the world's law moves it.

---

## 4. Neutrality, like for like; the trade

Take a construal instrument {𝒦_f} with arrival law 𝔓 and nonselective map 𝒩 = 𝔼_𝔓𝒦_f. Four notions of neutrality:
- **(N∞)** 𝒩 is the identity on every state.
- **(Nw)** 𝒩 preserves the configuration weights on every state.
- **(Nw@)** 𝒩 preserves the configuration weights at the held state only.
- **(Nfr)** the aspect weights in the instrument's own basis are a martingale: drift-free in its own frame. Its classical counterpart is **virtual evidence (VE)** on an aspect variable a of a classical refinement: P(J, a) ← P(J, a)·r_a(f)/Z, with 𝔼_𝔓 r_a = 1.

**Prop. N (the ladder).**
- **(a) At (Nw):**
  - A classical instrument is a diagonal tilt per content, since nonnegative matrices whose average is the identity are diagonal.
  - A framed instrument is a diagonal tilt that is constant on each block of configurations U mixes.

  *Derivation:* Δw_J = Σ_{a≠b}U_JaU_Jb(C^ω_ab − 1)ρ̃_ab vanishes for every ρ̃ only if C^ω_ab = 1 wherever some J has U_JaU_Jb ≠ 0. That forces φ_a = φ_b on each connected component of "mixed" aspects. Components have disjoint configuration supports, since columns sharing a nonzero row are mixed, and orthogonal columns span them. So K = Σ_S√φ_S·P_S. ∎

  Both commute. **No separation at (Nw)**; this sharpens CCV1's "identity" to "block tilt".
- **(b) At (Nw@):** classical instruments already give per-path order effects. Take stochastic permutations on three configurations at the uniform law: predictable displacement zero there, and permutations of three elements do not commute. **No separation.**
- **(c) At (Nfr), like for like:**
  - **(VE)** is neutral on configurations in the mean on every state, because marginalising is linear in the aspect weights. Its likelihood products commute per path (P4: 6·10⁻¹⁷; Chan and Darwiche, with Diaconis and Zabell for the Jeffrey form that does not commute; Wagner).
  - **The framed instrument** displaces the configuration weights in the mean by Δw (Prop. K^ω(b); P6), and two of them need not commute on a path (P4: 3.1·10⁻³ at θ = 0.8 on a diagonal start).
- **(d) Conclusion.** The separation lives only at (Nfr), and its whole content is **Δw**: a predictable displacement, tied to information, which §2.8 books under the drift's cap. CV4's Prop. Inn compared (Nw) for classical routes with (Nfr) for framed ones, which is unlike for unlike (CCV1 S2). It is withdrawn in that form.

**Prop. K^ω (no displacement without information, with ω).** Let C^ω_ab := 𝔼_f√(φ_aφ_b) and H²_ab = 1 − 𝔼_f√(r_ar_b).
- **(a)** If r_a ≡ r_b for all a, b and f, then K ∝ I and the step is the identity per path (CV4 D2).
- **(b)** In the drift-free case (r̄ ≡ 1), the step is trace-preserving per path and

  Δw_J = Σ_{a≠b}U_JaU_Jb(C^ω_ab − 1)ρ̃_ab,  ‖Δw‖₁ ≤ max_{a≠b}(1 − C^ω_ab)·Σ_{a≠b}|ρ̃_ab| ≤ ω^J·max_{a≠b}H²_ab·Σ_{a≠b}|ρ̃_ab|.   (KB^ω)

  *Derivation.* φ = (1 − ω) + ωr. Cauchy–Schwarz on the two-term sums gives √(φ_aφ_b) ≥ (1 − ω) + ω√(r_ar_b), so 1 − C^ω ≤ ωH². The column bound is CV4's. ∎ P3: the inequality holds in all 300 draws, and |Δw| reaches at most 0.56 of the first bound.
- **(c)** In the drift case, the frame-basis drift D adds the classical push diag(U diag(ω^D D∘w̃)Uᵀ), on the drift's account as before.

**Prop. Inn′ (the trade at equal neutrality).** Among construal routes on the same 𝒥:
- **(Ker)** has order effects but no information tie: it moves weight whatever the reading tells.
- **(VE)** has an information tie but, at (Nfr), neither order effects nor displacement.
- **The framed route** has both an information tie (Prop. K^ω) and order effects, and pays for them with Δw.

This is the **information–disturbance trade-off**: a quantum instrument that gains information disturbs (Busch 2009; Fuchs and Peres 1996), and a classical one can always be made non-disturbing (Heinosaari and Wolf 2010 on when nondisturbance, joint measurability and commutativity coincide). What is new is narrow:
- the trade carried over to a **non-evidential** route on her configurations, with evidence kept diagonal;
- the bound (KB^ω) with the innovation's weight in it;
- the booking: the disturbance is predictable transport, at the drift's cap, while the frame-martingale part sits at θ's bettor for.

*Illustration only, not a part:* two kinds of remark that over many occasions have come to be read in different frames could leave her with different weights depending on their order. A remark that cannot tell apart the aspects its frame separates would leave her where she was.

---

## 5. Against classical rivals, restated

**Prop. Sep′ (for the generated family; CCV1 m2, CCV2 m1).**
- At n = 2, take frames through angles dense in the circle and a construal with two contents it can tell apart. The **closure** of the reachable states then contains the real pure states (a circle), and the tests include the rank-one effects at those angles. The slack operator of the disc appears, and it has no finite nonnegative factorisation (Gouveia, Parrilo and Thomas; Yannakakis). **So the frame family has no finite classical realisation.**
- Any finite record is a finite nonnegative matrix and has one. The separation concerns the family, not anything her record could show.
- **The read 𝔫_ε** is the polyhedral size needed at her record's resolution ε, O(log 1/ε) (Ben-Tal and Nemirovski).
- In the chart, the reachable set is the elliptope scaled by the simplex. Its psd rank is n.

**Prop. OOM (conceded, as in CV4).** The route's laws are those of a linear sequence model of dimension n², so no law class is gained. What the frames keep is:
- positivity by construction, where deciding it for a general OOM is not possible (Denis and Esposito);
- the commuting corner as the join exactly;
- Prop. K^ω.

**Prop. Coh′ (CV4's, in the chart).** Two vertices with equal w and different C act alike now and differ under later framed readings. A classical kernel on the same 𝒥 has only the simplex. At equal |𝒥| this is a strict gain of n(n−1)/2 relational coordinates, which are the off-diagonals of C. Evidence never touches them (P1), and the predict contracts them (DEPH).

**Prop. Id′ (singular information, pooled).**
- ∂_θ diag|_{θ=0} = 0 on diagonal states (CV4). So the score for θ is zero along a life lived at the spike, and the divergence from θ = 0 is O(θ⁴) per recurring construal pair.
- Rotnitzky et al.: in ϑ = θ² the information is regular, with a boundary at 0. So with N recurring pairs, θ is detectable only when θ ≳ (cN)^{−1/4}.
- Pooling behind one spike replaces N_c with Σ_cN_c. Over five classes that gains at most 5^{1/4} ≈ 1.5 in detectable θ. I state that it is modest.
- **At K10's scale, her life switches a population-fitted frame family on or off and tunes its scale. It does not build frames.** 𝔴_θ shows which.

---

## 6. Theorem Z″ (IS-9 per need, per tick, per path, on the current wire)

**Assumptions.** Let γ_{t,j} = 0. Assume:
- the host's need-free chain draw (Prop. W♮″, with CV2's program twin);
- innate gate maps 𝔤_k, exactly zero at zero deficit;
- (ACT^M);
- vertices as in §2.5;
- Clause U;
- the current wire.

**(i) Which vertices the act reads.** Every term of (ACT^M) with S ∋ j carries γ_{t,j}: through Γ^{(k)} for k ≠ j, and through the outer γ_{t,j} for k = j. So the act reads only vertices R ∌ j.

**(ii) Each such vertex is j-free per path.** By induction over the tape, everything vertex R holds is a function of:
- the shared proposals (need-free);
- the shared uniforms and exogenous draws;
- its own coins at its own tilts, read with its own gates on its own program body;
- its own frames, read from its own descriptors (the door in CV4's (v) is closed);
- the nonselective steps for its own words (functions of its own state, its own occurrences and the block 𝔓);
- others' signals and the world (class 1);
- blocks (class 2).

No vertex reads her actual body, her actual words or any batch.

**(iii) Membership** (whether R speaks, and when) is decided by R's own coins. No batch is needed, so no call exists beyond her voiced onsets.

**(iv) Content.** A vertex reads no selected content of its own, so content is exact. No context anywhere contains a turn that was not voiced.

**Residuals, stated.**
1. **The Prop. B corner.** The present costs read her actual body, which j's past may have changed. This is the host's corner and a reading of "world".
2. **Occlusion.** Every vertex receives the actually heard stream, and which of his signals she could hear depends on what she emitted. This enters the vertex beliefs, and it enters the program bodies through intake (CCV1's CV2 S1; Prop. O). It is CW2's slot, and I do not repair it here.
3. **The configuration index.** It is common to all vertices and built by the commit from evidence that includes her letters. It is treated as class 2, as CV4 did.
4. **The act's drafts.** The speech call's context is the voiced record, so the set of drafts the act selects from can carry j-shaped words of hers: 𝔠_j, at the act only, never in a vertex. It is admissible exactly under the reading that her voiced words are public record (a_pub), beside IS-9's "world". It is stated, not set. Its read is the spread of selections across batches whose contexts differ only in those words. The read takes no new call: it is estimated from the drafts the current call returns.

**At every-need satiation,** past her body's memory and Claude's context window, the act is the chain draw and every residual is empty.

---

## 7. Depth

### 7.1 What it can represent
- The join's literal route, exactly, at θ = 0 (Prop. Com).
- A **relation among her own configurations**: the correlation matrix C, a point of the elliptope, which:
  - readings write;
  - evidence never touches;
  - the predict contracts;
  - only future readings consult.
- Interference in weight updates: aligned configurations reinforce and opposed ones cancel, which no nonnegative kernel on 𝒥 does.
- Order among readings tied to information (Prop. Inn′).
- Per-need reach through interactions of up to r needs, each vertex a whole counterfactual life through her body program.
- Content dependence at attention's level: a query–key form over configurations used as a rotation generator.

### 7.2 Inductive bias
- **Commutative unless earned**, at a pooled spike.
- **Disturbance only with information**, and all predictable disturbance under the drift's cap.
- **Construal as a change of basis, evidence as Bayes**, and the two never mix: C is evidence-invariant.
- **The classical corner is attracting** under the predict and neutral without hazards.
- **Her counterfactual lives are shaped by the fact of having spoken, never by words she did not say.**

### 7.3 Learning and stability
- State is carried by rule 1's rows and rule 2's edits.
- Parameters are learned at one betting site (Θ) plus CT3's sites.
- Credit over time comes from forward tangents through linear maps of V.
- **Neutral and contracting directions, for CW6's semi-contraction:**
  - *neutral:* C under every construal at θ = 0; w under invertible construals, which are non-expansive in Hilbert's projective metric (CV4 Prop. S′); C at zero hazard; the aspect gauge (never read);
  - *contracting:* C under the predict at positive hazards (DEPH; P5) and under the commit's non-invertible maps.

  These are certified apart, on the quotient.

### 7.4 Cost
- r = 2, |𝒦| = 6 gives 22 vertices.
- Per vertex: E on the support, M_U × M_U at most (the chart holds as many numbers as ρ on the support); mean shifts |𝒥|·d; a program body.
- Per construal per vertex: one Cayley solve, O(M_U³). This is now per vertex because the frames read vertex-own descriptors.
- At |𝒥| = 64, M_U = 16, d = 256: about 22 × (16k + 256 + 4k) floats, plus body twins. That is negligible against the 3 GB state budget, and the Cayley solves are about 22 × 4k flops per construal.
- **Calls: exactly the current wire's.** Nothing waits for Claude.

### 7.5 Failure modes (weakest first)
1. **θ never earned** (Prop. Id′). The join stays the join for a life. Safe, and 𝔴_θ shows it.
2. **The bettor against caps θ through Δw.** A frame family whose innovation predicts well but whose displacement misleads is cut whole (§2.8).
3. **Vertices learn nothing from the content of their own words.** Counterfactual costs then omit how particular unsaid words would have reshaped her. The row E14 would supply that, at its placement.
4. **Occlusion** (residual 2).
5. **Commit choices.** Split children are fully coherent at birth, and merges dephase. These are argued rows, not derived ones.
6. **Classical approximation is cheap at small |𝒥|** (Sep′).

---

## 8. Against existing operations, in the original

| Operation | How a reading changes state | Difference |
|---|---|---|
| Softmax attention | convex reweighting of values | the query–key form generates a rotation, and the weights move by interference of √w-weighted rows |
| Linear attention, fast weights, DeltaNet | additive or delta writes to a matrix memory | a normalised linear map on per-configuration amplitude rows; probabilities stored, coherence read |
| S4, Mamba | diagonal or DPLR recurrences; diagonal SSMs commute across inputs | at θ = 0 an input-gated diagonal step; frames give non-commuting per-input maps with positivity kept |
| Orthogonal and unitary RNNs (Arjovsky et al.; Helfrich et al.) | norm-preserving maps of one hidden vector | a Cayley frame conjugating a diagonal factor, applied to n rows at once, with a projection back to a law |
| NTM, memory networks, modern Hopfield | similarity retrieval, then write | no retrieval; a reading changes a belief's basis |
| HMM, IO-HMM | nonnegative kernels, transport at weight w | (HALF) against (FULL): the exponent and the sign |
| OOM, PSR, norm-OOM | linear operators on a predictive state | same law class; positivity, the commuting corner and K^ω kept |
| HQMM (Monras et al.; Srinivasan et al.; Adhikary et al. as locally purified states) | Kraus instruments learned for likelihood | evidence diagonal; construal framed and non-evidential; a spike at commutativity; a purification chart that keeps the classical family's shape |
| **Stochastic unravellings** (Dalibard–Castin–Mølmer; Gisin–Percival; Carmichael; Wiseman) | ρ = 𝔼ψψᵀ over random pure trajectories | one deterministic purification instead of an ensemble; no random amplitude, no size-biasing |
| **Purification; GHJW** (Stinespring; Uhlmann; Hughston–Jozsa–Wootters) | a mixed state as the partial trace of a pure one; purifications related by isometry | used as a chart for counting, with the configuration factor as the system and the aspect factor never read |
| **Burer–Monteiro; the elliptope** (Burer and Monteiro; Laurent and Poljak; Goemans and Williamson) | PSD variable as RRᵀ; unit-vector rows for unit-diagonal PSD | the same factorisation, with unit rows as per-configuration state and the weights split off as the root's law |
| **Virtual evidence and Jeffrey's rule** (Pearl; Chan and Darwiche; Diaconis and Zabell; Field; Wagner) | likelihood-ratio updates commute, Jeffrey's (posterior-specified) rule does not | (VE) is the like-for-like classical rival at (Nfr) (Prop. N(c)) |
| **Information–disturbance** (Fuchs and Peres; Busch; Heinosaari and Wolf) | information gain forces disturbance | carried to a construal route, with (KB^ω) and the drift booking |
| Quantum cognition (Busemeyer, Pothos, Wang; Ozawa–Khrennikov; Kellen et al. as rival) | bases set by questions; projective or general instruments | frames generated per signal from content over a life; graded instruments; never evidence |
| Predictive coding, active inference | precision-weighted error, accountable as evidence | construal is a separate non-evidential row; need never sets precision |

**What I believe is new, narrowly.**
1. The reduction of a hybrid quantum–classical belief to a classical-shaped family through a purification chart. The non-classical part is located in one exponent of a transport row, and the count holds under the old sentence.
2. Prop. N: a neutrality ladder that compares classical and framed construal like for like, locating the separation at own-basis neutrality and identifying its content as Δw.
3. Δw at the drift's cap through θ² (Θ), with the information–disturbance trade-off as the reason this booking is forced.
4. Counterfactual lives that read their own words through the unread instrument: per-path IS-9 at the current wire, with no extra call and no unheard transcript.

---

## 9. Unity: the count

| Element | Rules added | Kinds added | Why |
|---|---|---|---|
| aspect rows e_J(T) | 0 | 0 | per-configuration blocks under the root (Prop. Kind) |
| w(T), m_J(T), program bodies b^{(T)} | 0 | 0 | the root's law; fast copies (CV2's (RUN)) |
| (HALF), (DEPH), evidence | 0 | 0 | rows of rule 1 |
| split, merge, newborn in the chart | 0 | 0 | rule 2's edits |
| frames, θ, q, k, the cap κ | 0 | 0 | reads; learned blocks at one site; κ reads an existing block |
| Clause U, (ACT^M) | 0 | 0 | a typing clause; a read |

- **Write rules: 2** (the tick; the commit).
- **Kinds of state: 2,** under the first kind's sentence as written, read strictly. It would be 3 only under the stricter test of Prop. Kind(e), and that test would also move the host's x^♮.
- **Exceptions: 8 folded, 15 apart** against the host's 8 and 14.
  - **+1 apart:** the half-weight clause (C group: aspect rows are read only through C; they are transported by (HALF); the gauge is a declaration). It folds into C1. It is 14 apart if the round reads the clause as part of kind 1's sentence.
  - **A1 swaps:**
    - *gains* the frame support M_U and the recompression rank cap, and the degree-r truncation (dropped dividends are a read);
    - *loses* the vertices' body-model error (program bodies) and κ^{rest} at r = |𝒦|.
  - **C2:** no change. The wire's rows are the host's, unchanged.
- **Replaces in the host:** (LIT♮′) as the r = 1 linearised corner of the cube (CV4 Prop. Corner), and the host's twin word letters at the reference (Clause U, which needs no call). E14 stays a host row.
- **Contains as corners:** the join (θ = 0), (LIT♮′) (r = 1), and CT3's kinematics.

---

## 10. Constants

| Constant | Kind | Note |
|---|---|---|
| θ̄, s_c (5), ζ's odds | learned in her life | bettor for; pooled spike (Θ) |
| κ_c | read | from W⁻_c of the drift's bettor against |
| q_m, k_m | learned (population, then her life) | frame generators |
| λ^D, λ^J, λ^A, λ₀ | learned / CT3's cap | unchanged |
| spike mass, Beta hyperprior | hyperparameters of learning | testbed arms |
| M, d_f | capacity | |
| r, M_U | computational | r = 2 reference |
| purification chart, unit rows, weights as the root | structural, argued (§2.1, Prop. Kind) | keeps the first kind's sentence |
| Cayley frames; K = U√ΦUᵀ | structural, argued (CV4) | orthogonal for every θ; reduces to CT3 at U = I |
| dephasing merge, coherent split | structural, argued (§2.4) | CPTP (P7); the minimal choices that keep the classical corner reachable |
| Clause U | structural, argued (§2.7) | the only placement with no extra call and no unheard context in which every vertex is exact |
| vertex-own frame descriptors | structural, argued (§0.1) | closes CV4's (v) |

No constant names a situation, behaviour, emotion, mental state or person.

---

## 11. Room for the operator's switches and recorded readings (neutral; none decided)

| Switch or reading | Where the operation leaves room |
|---|---|
| **K9 / Q36** | No new fixed text and no new call. The reference keeps the current wire. E14 (a twin call whose context holds unvoiced turns) and Clause AG (selective vertex content on the agreement set, at the cost of one need-dependent bit per call) are host rows beside K9, not chosen here |
| **IS-9's "world" (recorded reading)** | the Prop. B corner; occlusion; residual 4 (the act's drafts from the voiced record) counts as world exactly under a_pub |
| **Principle 4's "reinterprets"** | the construal row is non-evidential and evidence never touches C. Whether Claude's reinterpretations enter as construals is the host's |
| **ϑ_N** | the gaps between C(T) and C(∅), and between w(T) and w(∅), are natural arguments of its site |
| **`own.time`** | whether (DEPH) runs in world time while she is away (coherence decaying without hazards or not) |
| **`mourn.drains`** | its neutral domain gains the aspect rows written by an absent party's past signals, and that party's class's s_c |
| **Erase or overlay (recorded question)** | a merge dephases and the predict contracts C toward the classical corner: an erase-like effect on relations alone, apart from the store's lever |
| **The prior pull on means** | untouched (means sit in the per-configuration Gaussians) |
| `seek.forecast`, L25, L27, `detach`, `letgo.operator`, `hostile.binds`, `bond.any`, `protest.valued`, `ache.ages`, `attn.feeds`, `disclose.valued`, `depth.*` | untouched |

---

## 12. Ablations derived from the equations (Principle 5)

| Remove or change | Predicted change |
|---|---|
| θ ≡ 0 (ζ = 0) | the join's literal route exactly; C never read; no order effects |
| E reset to orthonormal each tick (C = I) | the law updates by the classical kernel K∘K; order effects within a tick remain, those across ticks vanish |
| (FULL) in place of (HALF) (weight w, nonnegative kernel) | a classical (Ker) row: order without an information tie; (KB^ω) lost |
| virtual evidence on aspects (VE) in place of frames | information tie kept; no order effects; no displacement |
| κ ≡ 1 (Δw off the drift's cap) | CV4's booking; predictable displacement uncapped |
| per-class θ without pooling | θ earned later by a factor up to 5^{1/4}; 𝔴_θ wider |
| frames from p⁰'s descriptors (CV4's form) | Theorem Z″(ii) needs the premise that her own content never writes them |
| selective vertex words on the agreement set (AG row) | vertex content richer; a one-bit need-dependent switch per call |
| E14 for vertex words | vertex content selective; a context holding unvoiced turns, at K9's placement |
| vertex bodies learned open loop (CV4's form) | drift by model error returns as residual 2 |

---

## 13. Checks run (/tmp/claude-0/cw4/check.py; check.out; equations only)

| Id | What | Result |
|---|---|---|
| P1 | purification chart: unit rows; reconstruction of ρ; evidence leaves C unchanged; w updated by Bayes | 2·10⁻¹⁶; 7·10⁻¹⁸; 1·10⁻¹⁶; 0 |
| P2 | (HALF) at C = I equals the kernel K∘K; KV's Gram equals KρKᵀ | 2·10⁻¹⁶; 3·10⁻¹⁶ |
| P3 | 1 − C^ω ≤ ω^JH² over 300 random frames, states and ω; trace of the nonselective map; ‖Δw‖₁ against (KB^ω) | holds in all draws; 1.0; largest ratio 0.56 |
| P4 | order effect: virtual evidence on aspects of a classical refinement, against two framed construals on one path | 6·10⁻¹⁷ against 3.1·10⁻³ |
| P5 | the predict in the chart: trace, PSD, contraction of C's off-diagonals | 1.0; minimum eigenvalue 0.08; largest ratio 0.73 |
| P6 | ‖Δw‖₁ of a drift-free framed construal on a diagonal start as θ halves | ratios 1.16, 2.84, 3.67 → 4 (order θ²) |
| P7 | dephasing merge Kraus set: Σ AᵀA = I | 0 |

---

## 14. Sources

**Checked this session (web).**
- Burer and Monteiro (2003), Math. Prog. B 95(2):329–357. https://doi.org/10.1007/s10107-002-0352-8
- Hughston, Jozsa and Wootters (1993), Phys. Lett. A 183:14–18 (record and summaries). https://www.wikipedia.org/wiki/HJW_theorem
- Chan and Darwiche, On the revision of probabilistic beliefs using uncertain evidence (IJCAI 2003; AIJ 2005). https://ijcai.org/proceedings/2003/14
- Heinosaari and Wolf (2010), J. Math. Phys. 51:092201. https://arxiv.org/abs/1005.5659

**Prior reading, not re-checked:** as listed at the top, and CV4's lists.

**Repository:** round CW's 00-brief.md; problem-core-operation.md; brief.md; problem-internal-state-v2.md; constraints.md; report.md (summary, Report 98, the open list); op-round-CV: CV4, CV1 (§§0, 1.3, 6), critic-CCV1.md, critic-CCV2.md, critic-CCV3.md; op-round-CT: CT3's bettor sections.

---

## Hand-back

- **The core.**
  - CV4's framed construal, reduced to the join's family by a purification chart. Stored: the configuration law w (the root's probability vector), per-configuration Gaussians, and one unit aspect row per configuration. The coherence is a read.
  - A construal transports amplitude rows √w_J·e_J by one Kraus operator in a content-generated Cayley frame, then projects. The only departure from classical transport is the weight's exponent (½ against 1) and the sign.
  - Evidence never touches the relation C; the predict contracts it.
  - Counterfactual lives on program bodies read their own words through the unread instrument.
  - θ is pooled behind one spike and capped through θ² by the drift's bettor against.
- **Count:** 2 write rules; 2 kinds of state, with the first kind's sentence read strictly; 8 exceptions folded, 15 apart (+1 half-weight clause in C1).
- **Objections.**
  - CCV1 S1: no amplitude and no carried ρ, so the configuration is the parent.
  - CCV1 S2: a neutrality ladder. The separation exists only at own-basis neutrality, where it is Δw, booked under the drift cap.
  - CCV2 S1, S2: unravelling and information–disturbance credited; the novelty restated narrowly.
  - CCV3 S1: no context holds an unvoiced turn, and no call is added.
