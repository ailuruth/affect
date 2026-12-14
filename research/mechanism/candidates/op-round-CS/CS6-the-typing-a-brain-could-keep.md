# CS6: The typing a brain could keep. Every term the tick adds to a log-density is a local potential. Its gain is a product of broadcast modulators, each in one of three normalised classes: a gate that is exactly zero at rest, a change of measure with mean exactly one, or a predictable temperature. A {0, 1} receptor matrix says which modulator reaches which potential. Plasticity is the same pooling run through an eligibility trace that converts later, and the join is the case where conversion is immediate. Each fractional ratio factor carries its own normaliser. On the local row that normaliser is a bank of leaky integrators of the cumulants of each decision's log ratio, and the second-order bank needs two integrators. Wanting and learning to want are cells of the receptor table, not variables: a need column on a fast potential, or a need column on a plastic potential whose block is read inside or outside the same gate. A held datum is captured per datum, which is multi-hypothesis tracking's deferred association decided by the commit's own wealth. The design ends with a table of the join's guarantees a brain could keep. Nothing is added: 2 write rules, 2 kinds of state, 8 exceptions folded, 14 apart at the reference

Designer CS6, round CS (deepening; full pace), 2026-12-14. Slot (00-brief.md, CS6 row): *The brain typing completed. Normalised modulators (each factor normalised); wanting versus learning to want (incentive salience versus incentive learning) as typing, never as named variables; deferred attribution credited to multi-hypothesis tracking; which of the join's guarantees a brain could keep.* Parent: CR3 (receptor-typed eligibility).

**Read.** Round CS's 00-brief.md (binding); research/mechanism/problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md (IS-9's carried constraints); constraints.md §1–3 (K4, K4b, K9, K10, K12, K13); report.md (the summary after round CR, Report 94, the open-questions list). Round CR: CR3 in full (the parent); CR6 §§0–2.13, 3, 4, 5 (Props M′, M″, Tri, E′, 5′), 5.1, 6, 9–11 (the host); critic-CCR1.md §§1, 2, 5, 8.3, 9, 11; critic-CCR2.md §§1, 4, 8, 10, 11; critic-CCR3.md §§1, 4, 8–10, 14.

**No validation was run.** I simulated no version of her, used no partner, wrote no scenario and ran no gate or benchmark. Seven equation checks (N1–N6 and N1b, §12) are in /tmp/claude-0/cs6/checks.py, with their output in checks.out. Each one evaluates an identity or a bound on a three-point law, on random vectors or on a random matrix. None of them models her.

**Independence.** I read no other round-CS design.

**Nothing in the mechanism is named.** Modulators are indexed by the *type of their source*: an innate body coordinate k, a recorded production ratio, the predictive's spread, her own emission event, a structural verdict, another party's emission event, and (one reported row) a learned read of the need-free filter's slow coordinates. Cells of the receptor table are indexed by *where a need column sits and where the written block is read*. "Wanting", "incentive salience", "incentive learning", "habit" and the names of neuromodulators and brain areas appear only in §5 and §6, which are labelled readings with citations. They are not parts.

---

## 0. The operation in one paragraph

Fix a parameter block θ_b of the join, carried as a Gaussian belief in natural parameters (h_b, P_b), with h_b = P_bm_b.
- Every term the tick adds to a log-density is a **potential** ψ_τ. Each has a **local score** of the shape post ⊗ pre, and at the block's Laplace point each has a **natural-parameter increment** δη_τ.
- A vector of **modulators** μ_t is broadcast. Each modulator is a read of one source and belongs to exactly one of three **normalised classes**:
  - **Z**, gates and events: μ ∈ [0, 1], exactly 0 at rest.
  - **M**, changes of measure: E[μ | past] = 1 exactly, factor by factor.
  - **P**, predictable temperatures: μ ∈ [ν_lo, ν_hi], fixed before the observation it weights.
- A **receptor matrix** R ∈ {0, 1}^{𝒯×M} at induction (R^in) and at conversion (R^out) says which modulator reaches which potential. A potential's gain is the monomial G_τ(μ) = Π_mμ_m^{R_{τm}}.
- **Fast potentials** enter their target law at once.
- **Plastic potentials** enter an **eligibility trace** at their induction gain and convert into the block at a conversion fraction. The trace is a pending increment of the block's own family, plus pointers into the store on the hold row.

The join's generalised-Bayes step is the case of immediate conversion (g ≡ 1) with the box age profile. At the box profile the normaliser is identically 1.

**The one-line form.**

  Q⁺(z) ∝ Q⁻(z)·exp( Σ_{τ∈𝒯_fast} G_τ(μ_t)·ψ_τ(z; t) ),
  ε_{b,t} = 𝔞_b[ε_{b,t−1} − κ_{b,t−1}] + Σ_{τ∈𝒯_b} G^in_τ(μ_t)·δη_τ(t),  κ_{b,t} = g_{b,t}·ε_{b,t},  (h_b, P_b) ← (h_b, P_b) + κ_{b,t},   (RT4)
  μ^ρ_t = Π_{s≤t} r̂_s^{β_{t−s}} / Ẑ_s(β_{t−s})   (class M: each factor normalised),

where 𝔞_b[·] acts on the trace's mean half by a scalar a_b and on its precision half by the congruence diag(√a)·(·)·diag(√a). g_{b,t} ∈ [0, 1] is a scalar per block. Ẑ_s(β) estimates Z_s(β) = E_{π_s}[r_s^β], the normaliser of decision s's fractional ratio at its present age. On the local row, log Ẑ is read from a bank of leaky integrators (Prop. 4).

**What this round's version adds to CR3:**
1. **Each factor is normalised.** Every class-M factor has mean exactly one, so need-freeness of writes holds as CR3's (LEAK) states it. Its local form needs only a few integrators (Props 3–5).
2. **The receptor table is {0, 1}, and T1 is a property, not a list.** Four plastic cells and one fast cell follow from two questions: where does a need column sit, and is the block it writes read inside or outside the same gate. This is wanting against learning to want, as typing (§5).
3. **Per-datum capture on the hold row,** credited as multi-hypothesis tracking's deferred association. It equals store replay with an exact downdate at the same linearisation point (Prop. 8).
4. **The table of the join's guarantees a brain could keep** (§6), with a prediction where the brain's known typing differs (§7).
5. **CR6 S1 is settled.** The predictable gain μ^ν replaces the innovation-reading weight on every log-score site (the lift sites, the class sites and the learning copies). Door 5 is restated with the box.

---

## 0.1 Objection ledger: every objection the three CR critics raised against CR3, and the one against CR6 that this slot settles

| Critic, item | Objection | Disposition | Where |
|---|---|---|---|
| **CCR1 S1** | (LEAK) omits the normaliser of fractional ratios. E[r^β] = Z_β < 1, so a leaky profile shrinks a site's weight by Π_kZ_{β_k} even outside the features' lag support (E1: 0.539) | **Repaired.** Every fractional factor is divided by its own normaliser Z_s(β_{t−s}): exact at the join level (fresh proposals), and on the local row from a bank of leaky integrators of the cumulants of log r. The weight then has mean exactly 1 on every history (N1: 0.539 → 1.000; Monte Carlo 1.001). (LEAK) holds as stated, plus one term for the normaliser's error. In the local second-order form that error is 4.7 % in the product after 40 large-tilt decisions (N1b: 0.953) | §2.2(c), Props 3–5 |
| CCR1 m1 | ⊙ on the precision half does not keep it symmetric PSD | **Repaired.** The precision half decays by the congruence diag(√a)·ε^P·diag(√a), and g is a scalar per block (N6) | (RT4) |
| CCR1 m2 | Prop. 4 needs Σ_tg_t = ∞ | **Stated** | Prop. 6 |
| CCR1 m3 | μ^ν removes bounded influence on open ticks | **Stated, with Door 5's bound** using the cap on capped ticks and the sensor box on open ticks | §2.2(b), Prop. 7 |
| CCR1 m4 | Capture on a split has no rule for dividing a summed trace, and the held increments are stale linearisations | **Repaired.** The hold row keeps per-datum pointers into the store's raw windows (which the store already keeps). At a commit, each datum is recomputed at the committed structure's Laplace point and assigned to the children by the committed edit's own responsibilities. Mass is conserved and no stale point remains (N4) | §2.5, Prop. 8 |
| **CCR2 S1** | The brain audit misses incentive salience against incentive learning, so its verdict is the weaker half | **Repaired, as typing.** §5 places both on cells of the receptor table. It also shows a third route that the join has and the audit missed: an incentive-learning *signature* with no need column on plasticity at all (cell L⁰_□). Predictions per cell are in §7. A fact is set beside ϑ_N without deciding it | §§5, 7, 10 |
| **CCR2 S2** | "Attribute a datum after a later signal" is deferred data association (Reid 1979) and tagging and capture (Clopath et al. 2008) | **Credited.** The novelty is narrowed to three points: the hold is decided by a test martingale's wealth as a fraction of its own price; capture conserves mass and is recomputed per datum; and the predictive reads the pending mass | §2.5, §8 |
| CCR2 m1 | Credit Kappel et al., the synaptic filter, Ollivier, Gneiting–Ranjan | **Credited** | §8, §13 |
| CCR2 m2 | Graded exponents are used only as 0/1 | **Repaired.** R ∈ {0, 1}. Grading lives only in the age profile β, where it is argued | §2.3 |
| CCR2 m3 | μ^ν is CQ5's settlement restated | **Credited** (CQ5, CCQ1 Z3, Gneiting–Ranjan) | §2.2(b) |
| CCR3 m1 | T1 admits (CE) and (N′) by name | **Repaired.** T1′ is now a property of the cell (§2.3). Prop. 2 covers (CE) explicitly as a gated-block cell | §2.3, Prop. 2 |
| CCR3 m2 | No modulator reads her learned state, and "a mood-wide sharpening cannot be represented" overreads T1 | **Repaired, as a reported row.** Class P gains a member μ^s, a learned read of the need-free filter's slow coordinates. It acts on precisions and learning temperatures only and is learned by a prequential site (exception class C1). The overread is withdrawn: T1′ forbids only *need* columns on expectations | §2.2(e), §9 |
| CCR3 m3 | R ∈ [0, 1] admits unargued graded exponents | **Repaired** (as CCR2 m2) | §2.3 |
| **CCR1 S1 on CR6** (host; this slot's repair) | m̂ reads the current innovation on the lift, class and learning-copy sites, so they learn tilted laws | **Settled.** μ^ν on every log-score site; m̂ only on score-matching sites, which stay proper under any positive weight. Door 5 restated | §2.2(b), Prop. 7 |

None of these repairs adds a write rule or a kind of state (§3).

---

## 1. Objects (shapes and spaces)

| Object | Space | Notes |
|---|---|---|
| block θ_b | ℝ^{d_b} | every block of CR6 §1.3 |
| belief (h_b, P_b) | ℝ^{d_b} × S^{d_b}_{++} (diagonal or block-low-rank) | natural parameters |
| potentials ψ_τ, τ ∈ 𝒯 = 𝒯_fast ⊔ ⨆_b𝒯_b | log-factors on the fast latent z (fast) or on θ_b (plastic) | pre factor x_τ ∈ ℝ^{p_τ}, post factor y_τ |
| modulators μ_t | [0, ∞)^M, each in class Z, M or P | §2.2 |
| receptor matrices R^in, R^out | {0, 1}^{𝒯×M} | connectivity, §2.3 |
| read map ℛ | for each block b, the set ℛ(b) ⊂ 𝒯 of potentials whose value depends on θ_b | structural, read off the join's graph |
| trace ε_b | (mean half ℝ^{d_b}, precision half sym. PSD) | pending increment of b's own family |
| hold pointers 𝔥_b (hold row only) | finite list of (tick, site) indices into the store's raw windows | store indices, not a new representation |
| age profile β | [0, 1]^ℕ | box (reference) or leaky λ^k (local row) |
| normaliser bank n^{(j)}_t, j = 1..J (local row only) | ℝ^J | leaky integrators of cumulants (Prop. 4) |

**The read map** is new as an *object stated*, not as state: it is the join's dependency graph, already implicit in CR6's grammar, written so that T1′ can be a property (§2.3).

---

## 2. The operation

### 2.1 Potentials and local scores
As CR3 §2.1. For a log-linear site, ℓ_τ(θ) = ⟨θx_τ, T(y_τ)⟩ − A(θx_τ), so ∇ℓ_τ = (T(y_τ) − ∇A(θx_τ)) ⊗ x_τ and ∇²ℓ_τ = −(x_τx_τᵀ) ⊗ ∇²A. The score is post-synaptic error times pre-synaptic activity. Non-log-linear sites (the chart's flow layers) are local only as backpropagated quantities (§6).

### 2.2 The modulators, by normalised class

**Class Z: gates and events (zero baseline).** μ ∈ [0, 1], and μ = 0 exactly at rest. Members act only through monomials (T3).

(a) **Need gates:** μ^γ_{k,t} = 1 − exp(−c_k(C_{θ,k}m⁰_t)), where c_k is the innate flat-topped cost, zero on the set region S_k, and m⁰ is the need-free filter's mean.
(d) **Efference event:** μ^d_t = 1 on the post coordinates her own draw at t produced, and 0 elsewhere.
(e) **Structural verdict:** μ^v_{c,t} = clip(log W_t(c)/log(F_c/ρ_c), 0, 1), rule 2's wealth as a fraction of its fixed price.
(f) **Producer arrival** (reported): μ^o_{a,t} = 1 when party a's next emission on the group arrives.

*Normalisation of class Z* is its range [0, 1] together with the exact zero. The scale of c_k is innate (σ_k), so no member is a tuned number.

**Class P: predictable temperatures (unit baseline).**

(b) **Spread gain**, on every log-score site:

  μ^ν_t = clip( ν(tr Ŝ_t/tr S^{ref}), ν_lo, ν_hi ),  ν(1) = 1,  Ŝ_t read from p⁰'s predictive before o_t.   (ν)

A log score weighted by a positive *predictable* weight stays proper: E_P[w·(−log p(o))] with w fixed before o is minimised at p = P. Gneiting and Ranjan (2011) give the general statement for weighted scoring rules. This is CQ5's settlement (a predictable temperature) and CCQ1 Z3's diagnosis, extended from the chart to **every** log-score site of the join: the lift sites of the party law, the noise-class sites and the learning copies. The innovation-reading weight m̂ is kept only on score-matching sites, which are proper under any positive weight (CN1).

- **Bounded influence, stated honestly (CCR1 m3).** μ^ν does not bound an observation's influence. On a capped tick the cap of (CR) bounds it. On an open tick (u_t ≤ 0, cap infinite) only the declared sensor box bounds it. Prop. 7 gives the per-block bound.
- **Why μ^ν is not divided by its long-run mean.** Under a well-specified site any predictable positive weight leaves the target unchanged, and only the speed changes. Under misspecification the pseudo-true value becomes the μ^ν-weighted KL minimiser. Its source is p⁰'s spread, which carries no need, so the shift is need-free. Dividing by a running mean would change neither property. The clip [ν_lo, ν_hi] keeps the site's temperature in the join's range.

**Class M: changes of measure (unit mean, each factor normalised).**

(c) **The ratio modulator.** Decision s has the recorded estimate r̂_s of r_s = π_hab(u_s)/π_s(u_s), times the timing and speech factors (CR6's r̂′_s). At age k = t − s it enters with exponent β_k. Its **normaliser** is

  Z_s(β) := E_{u∼π_s}[r_s(u)^β] = exp Λ_s(β),  Λ_s(β) := log E_{π_s}[e^{β log r_s}],   (Z)

which is the cumulant generating function of log r_s under the lived law at s. The modulator is

  μ^ρ_t = Π_{s≤t} r̂_s^{β_{t−s}}·exp(−Λ̂_s(β_{t−s})).   (RATIO′)

Three facts fix it:
- Λ_s(0) = Λ_s(1) = 0, because E_{π_s}[r_s] = 1. So **at the box profile (β ∈ {0, 1}) every normaliser is exactly 1**, and (RATIO′) is CR6's (BDW′) unchanged.
- Λ_s is convex, so Λ_s ≤ 0 on [0, 1] (Hölder). This is CCR1's Z_β ≤ 1.
- Λ_s ≡ 0 at γ_s ≡ 0 (r_s ≡ 1). The normaliser reads past need only where the ratio does, which is allowed because the site weight reads need *to remove it*.

*Two estimators of Λ_s(β).*
- **Join level (exact in expectation).** Keep, for each decision in the window, the log ratios {log r̂_s(u^{(m)})}_{m≤M} of the M fresh (PT′) proposals that CR6 already draws to estimate Ẑ_s. Then Λ̂_s(β) = log M⁻¹Σ_m r̂_s(u^{(m)})^β, recomputed as the age changes.
- **Local row (a few integrators).** Prop. 4: log of the normaliser = a cumulant bank.

**(e) Reported row: a learned slow gain μ^s (CCR3 m2), class P.**

  μ^s_t = clip( exp( a_sᵀ(ψ^{slow}_t − ψ̄^{slow}_t) ), s_lo, s_hi ),   (S)

- ψ^{slow}_t is a fixed set of CQ6's slow reads computed on **p⁰** (never on p or p ⊕ τ).
- ψ̄^{slow} is a slow running mean, which normalises μ^s to unit geometric mean.
- a_s is learned by a prequential site: the next tick's log predictive of the block whose temperature μ^s sets (exception class C1, as λ^A's live site is).
- Admitted targets: the temperatures of log-score sites (learning rates) and the overall scale of the sensing precision weights. Its column is 0 on every act, habit, law target, conditioning step and modulator source.

It is need-free by source (T2), so IS-9 is untouched. It gives the join what CCR3 found missing: a gain that varies with her learned slow state. It is not the reference. Whether it earns a place is an ablation question (§7).

### 2.3 The receptor matrices, {0, 1}, and the typing as properties

R^in_{τm}, R^out_{bm} ∈ {0, 1}. **Every entry is connectivity:** a synapse from source m onto potential τ exists or does not. The only graded object in the operation is the age profile β, which is a design weight's support, argued in Prop. 3 (CCR2 m2, CCR3 m3).

**The read map and the two kinds of block.** For a block b, ℛ(b) is the set of potentials whose value depends on θ_b. Call b **gated by k** if every τ ∈ ℛ(b) has R^in_{τ,γ_k} = 1 (or carries γ_k inside its monomial), and **open** otherwise.

**Admissibility, restated (T1′–T4):**
- **T1′ (where a need column may sit).** R_{τ,γ_k} = 1 only if one of the following holds:
  - (i) τ is a fast potential whose target is an act, a precision, a sampling proposal or a release;
  - (ii) τ is a plastic potential on a block b that is gated by k and is not the target of an expectation, a law, a conditioning step or a modulator source;
  - (iii) τ is a plastic potential on an open block, admitted only behind an operator switch.
  
  Never on a potential whose role is an expectation, a law's target, a conditioning step or a modulator source.
- **T2 (acyclicity).** A modulator's source is not downstream of any potential carrying a need column. So μ^γ reads p⁰, μ^ν reads p⁰'s spread, and μ^s reads p⁰'s slow reads.
- **T3.** Class-Z modulators act only through monomials.
- **T4.** R^out has no need column, no outcome column, and no column whose source reads her own draws.

Under T1′, (CE) is a case of (ii): its blocks (D, κ) are read only by potentials that carry γ^Σ_k. (N′) is the only case of (iii) in the join, and it sits behind ϑ_N. No potential is admitted by name.

**Reference typing** (the join's, as connectivity; rows are roles in the operation):

| Potential (role) | μ^γ_k | μ^ν | μ^ρ | μ^d (veto) | μ^v | μ^o | μ^s (row) | Cell (§5) |
|---|---|---|---|---|---|---|---|---|
| act cost −Q_k (fast) | 1 (own k) | 0 | 0 | 0 | 0 | 0 | 0 | F^γ |
| habit log π_hab (fast) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| sensing weight W^k (fast) | 1 (own k) | 0 | 0 | 0 | 0 | 0 | scale | F^γ |
| store release ϑ_Rγ^Σ_kKL (fast) | 1 | 0 | 0 | 0 | 0 | 0 | 0 | F^γ |
| speech tilt (fast) | 1 | 0 | 0 | 0 | 0 | 0 | 0 | F^γ |
| lift sites, in | 0 | 1 | 1 | veto | 0 | 0 | temp. | L⁰_∘ |
| body-consequence blocks behind Q_k, in | 0 | 1 | 1 | veto | 0 | 0 | temp. | L⁰_□ (gated by k) |
| chart, class, level, counting, width, λ sites, learning copies, in | 0 | 1 | 0 | veto | 0 | 0 | temp. | L⁰_∘ |
| (CE), in | 1 (γ^Σ) | 0 | 0 | veto | 0 | 0 | 0 | L^γ_□ |
| (N′), in (only at ϑ_N > 0) | via the tilt score | 0 | 0 | — | 0 | 0 | 0 | L^γ_∘ (switch) |
| every block, out (reference) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| p⁰, p⁰Σ, p^χ, candidate copies | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |

The "body-consequence blocks behind Q_k" row is not new. It is the part of the forecast blocks through which Q_k(u) = E[c_k(b_{t+H}) | u] is computed. It is written out because it is the cell that §5 needs. Those blocks are read by living reads too (body forecasts, valence), but **the act reads them only inside −μ^γ_kQ_k**. That is the sense of "gated" used in §5, made precise in Prop. 9.

### 2.4 Induction
  δη_τ(t) = ( ∇ℓ_τ(m_b) − ∇²ℓ_τ(m_b)m_b , −∇²ℓ_τ(m_b) ),   ε_{b,t} = 𝔞_b[ε_{b,t−1} − κ_{b,t−1}] + Σ_{τ∈𝒯_b}G^in_τ(μ_t)·δη_τ(t),   (IND)

with the efference veto G^in_τ ← G^in_τ(1 − μ^d_t) on the post coordinates her own draw produced (CR3 §2.6). Adding δη to (h_b, P_b) is one Laplace step. It is the same integrator as CR4's linearly implicit step with G = P⁻¹ (CCR3 Y1), which is implicit SGD on generalised linear sites (Toulis and Airoldi 2017; credited through CR4).

### 2.5 Conversion, and the hold row with per-datum capture
  κ_{b,t} = g_{b,t}·ε_{b,t},  g_{b,t} = G^out_b(μ_t) ∈ [0, 1],  (h_b, P_b) ← (h_b, P_b) + κ_{b,t}.   (CONV)

**Reference:** R^out ≡ 0, so g ≡ 1 and the trace is empty between ticks.

**Hold row (reported).** For a block b inside the scope Ω(c) of a candidate edit c in play:
- g_{b,t} = 1 − max_{c∋b}μ^v_{c,t} while no edit commits.
- The held part is kept twice: as its pending natural-parameter sum (so the predictive reads (h_b + ε_b, P_b + ε^P_b) and forecasts do not wait), and as **pointers** 𝔥_b to the held data's raw windows in the store.
- **At a commit of c**, which splits b into children c′ ∈ ch(c): for each held datum i, recompute δη^{c′}_i at child c′'s current Laplace point and convert

  Σ_iϱ_{i,c′}·δη^{c′}_i into c′,  ϱ_{i,c′} = posterior responsibility of child c′ for datum i under the committed edit's own law,  Σ_{c′}ϱ_{i,c′} = 1.   (CAP)

- **At removal of c from play**, convert into b at its current point.
- **At H_hold**, convert into b, and book the truncation in A1.

**Credit (CCR2 S2).** Deferring the assignment of a datum to a structure until later data decide is the central device of **multi-hypothesis tracking** (Reid 1979). Its bounded deferral (N-scan pruning) is H_hold here. The soft per-datum assignment (CAP) is the probabilistic form (PMHT; Streit and Luginbuhl 1995). The neural counterpart, tags set by a datum and captured by a later signal, has a computational model in Clopath, Ziegler, Vasilaki, Büsing and Gerstner (2008), after Frey and Morris (1997).

What survives as new is narrow:
- the deferral is ended by a **test martingale's wealth as a fraction of its own fixed price**, so the hold inherits the commit's validity rather than a likelihood threshold;
- capture **conserves mass per datum** (Σϱ = 1) and is recomputed at the committed point, so there is no stale linearisation;
- the predictive **reads the pending mass**, so what waits is attribution, not prediction.

### 2.6 Fast potentials
  π_t(u) ∝ π_hab(u)·exp(−Σ_kμ^γ_{k,t}Q_k[p ⊕ τ^{oth}](u)),

drawn exactly by the Poisson objection stream (CR3 Prop. 7; CR6 (PT′)). The act-source clause of CR6 holds: the act reads present μ^γ, features from p⁰, Q_k from p ⊕ τ^{oth}, and the tape.

### 2.7 Iteration over time, and what learns
- **Per tick:** read the modulators (class Z, then P, then M); form the fast targets; induce; convert; commit (rule 2) when a wealth crosses its price; on the hold row, capture.
- **What learns:** every block through (IND)/(CONV) at the join's sites, and a_s on the μ^s row. **R is not learned**: it is the guarantee, and a learned typing could learn to undo IS-9.
- **Credit over time:** the trace (hold row); the join's path pairs (act timing); the lift's production maps (the self slot).

---

## 3. The join as a special case, and the count

**Prop. 1 (reduction; CR3's, unchanged).** At g ≡ 1 and the box profile, (IND)+(CONV) is one Laplace step of the join's (GB) on every block. The normalisers are identically 1 at the box (Λ(0) = Λ(1) = 0), so (RATIO′) is (BDW′). With μ^ν in place of m̂ on the log-score sites, this is CR6 with its S1 repaired.

**Count (CR6's convention: a write rule is a distinct update that changes stored state; a kind of state is a distinct persistent representation).**
- **Write rules: 2.** (IND)+(CONV) are rule 1's condition step, split at the reference into nothing (immediate conversion). (CAP) at a commit is part of rule 2's edit, which already assigns sufficient statistics to the edited blocks.
- **Kinds of state: 2.**
  - The trace is a pending increment of the block's own family, a point of 𝒬⁺'s kind.
  - The hold pointers are indices into the store's existing raw windows.
  - The normaliser bank is a fast read carried on the tick, like the leaky ratio integrator it corrects. Both are components of the tick's carried read state, of 𝒬⁺'s kind.
  - At the reference row all three are empty.
- **Exceptions:**
  - Reference row: **8 folded, 14 apart**, CR6's list unchanged. The m̂ → μ^ν substitution removes a defect rather than adding a clause.
  - Hold row on: +1 apart (A1: hold-horizon truncation; per-datum recomputation removes CR3's stale-linearisation item).
  - Local row on: +1 apart (A1: the bank's truncation and the estimate error of the cumulants, Prop. 4).
  - μ^s row on: +1 apart (C1: its prequential site).
  - Each folds into an existing class, so the folded count stays 8.

---

## 4. Propositions (arguments, not rigorous proofs)

### Prop. 2 (IS-9 per need, by cell)
Assume (M1) class-Z need gates with a hard zero, (M2) monomial action only (T3), (M3) T1′, and (M4) need-free sources (T2). Then for each k, at present deficit zero on k, every effect of need k on the present act is exactly zero, whatever the other needs are and whatever the history. The one exception is cell L^γ_∘, which exists only at ϑ_N > 0.

*Argument, cell by cell.*
- **F^γ:** every fast potential carrying μ^γ_k is multiplied by μ^γ_k = 0 (M1, M2). μ^γ_k reads m⁰, which no need-modulated potential touches (M4), so it cannot be opened by another need's sensing.
- **L⁰_□ and L^γ_□:** the written block is read only through potentials that carry μ^γ_k (T1′(ii) and the gating definition), so whatever it holds is multiplied by 0. **This covers (CE) explicitly** (CCR3 m1).
- **L⁰_∘:** no need column. Need enters only through the design of the data, which class M corrects in expectation per decision (Prop. 3): class 2.
- **L^γ_∘:** need k's past reaches an open block and thus the act at k's zero deficit. Only (N′) is in this cell, behind ϑ_N.

The act's timing start (PCI) carries nothing across ticks (CR6 M″). ∎

### Prop. 3 (class M: mean one, the target, the leak)
Let each factor be normalised exactly. Then:
- (a) E[μ^ρ_t | 𝓕_{t₀}] = 1 for every history and every profile β. By the tower over decisions, each factor r_s^{β}/Z_s(β) with β = β_{t−s} fixed at t is 𝓕_s-measurable and has conditional mean 1 given 𝓕_{s−}.
- (b) Reweighting by μ^ρ_t replaces, for each decision of age k, the lived kernel π_s by the **geometric interpolation** π_hab^{β_k}π_s^{1−β_k}/Z_s(β_k). This is the annealing path of Neal (2001), and Z_s(β) is its partition-function ratio.
- (c) The remaining need in a site's expected increment is

  ‖E_𝔻[μ^ρδη] − E_{𝔻⁰}[δη]‖ ≲ Σ_k(1 − β_k)·ε_k·c̄_{t−k}·‖δη‖_∞ + ‖δη‖_∞·E|Σ_s(Λ̂_s − Λ_s)(β_{t−s})|,   (LEAK′)

  with ε_k the site's feature sensitivity to the decision at lag k. **Off the lag support (ε_k = 0) there is no leak**, as CR3 claimed and CCR1 S1 showed false without the normaliser.

N1 checks this on CCR1's three-point law: unnormalised, the product over 40 decisions at β_k = 0.8^k has mean 0.539. Normalised, the mean is 1.000 exactly and 1.001 by Monte Carlo (2·10⁵ paths).

### Prop. 4 (the normaliser as a cumulant bank; local form)
Λ_s(β) = Σ_{j≥1}κ_{j,s}β^j/j!, with κ_{j,s} the cumulants of log r_s under π_s. Then

  log Z_t := Σ_sΛ_s(β_{t−s}) = Σ_j (1/j!)·Σ_s β_{t−s}^j κ_{j,s}.

For the leaky profile β_k = λ^k, the inner sum is a leaky integrator at rate λ^j:

  n^{(j)}_t = λ^j n^{(j)}_{t−1} + κ̂_{j,t},  log Ẑ_t = Σ_{j≤J}n^{(j)}_t/j!.   (BANK)

**Anchoring.** Λ_s(1) = 0 for every s. Subtracting the linear term βΛ_{s,J}(1) of the truncated series costs nothing (it is fed into the rate-λ integrator) and makes each truncated factor exact at both ends of the path. At J = 2 the anchored form is

  Λ_s(β) ≈ −½β(1 − β)·V_s,  V_s = Var_{π_s}(log r_s),

so the **second-order normaliser needs two integrators**, at λ and at λ², both fed by the decision's log-ratio variance:

  log Ẑ_t ≈ −½( N^{(1)}_t − N^{(2)}_t ),  N^{(1)}_t = λN^{(1)}_{t−1} + V_t,  N^{(2)}_t = λ²N^{(2)}_{t−1} + V_t.   (BANK₂)

V_t is estimated from the same fresh proposals that estimate r̂_t, so no stored per-decision history is needed.

*Accuracy (N2, N2s, N1b).*
- For a small tilt the second-order form is exact to 0.2 % (N2s: −5.653·10⁻⁴ against −5.662·10⁻⁴).
- For CCR1's large tilt (ratios between 0.4 and 2.5) the anchored J = 2 form errs by about 8 % per factor, and the 40-decision product has mean 0.953 (N1b), against 0.539 unnormalised.
- The unanchored Taylor bank converges slowly near β = 1 for large tilts (N2). That is why the anchored form is the stated one.
- The residual is booked in A1. It is third order in the tilt, its leading term per factor is κ_3(β³ − β)/6, of size |κ_3|·β(1 − β)(1 + β)/6, followed by higher cumulants.

*Reading (not a part).* The rate-λ integrator integrates log ratios centred by their expectation (κ_1 = −KL(π_s‖π_hab)). The rate-λ² integrator adds a variance correction. A slow homeostatic rescaling of an integrator, CCR1's phrase, is in this form two leaky traces.

*Banked profiles.* For β_k = Σ_ia_iλ_i^k, the powers β_k^j expand into exponentials at the products of the λ_i. The bank is finite for finite J and is built from the same parts.

### Prop. 5 (pathwise and second-moment bounds survive normalisation)
log r_s ≤ m_s (CR6's log sup) and −Λ_s(β) ≤ β·KL(π_s‖π_hab) ≤ βc̄_s, by convexity and Λ′(0) = −KL. So

  log sup_u [r_s^β/Z_s(β)] ≤ β(m_s + c̄_s).

N3: 0.7775 ≤ 0.9529, 0.4336 ≤ 0.4765 and 0.1165 ≤ 0.1191 at β = 0.8, 0.4, 0.1. A predictable budget Σ_sβ_{t−s}(m_s + c̄_s) ≤ v̄ therefore gives the pathwise bound μ^ρ ≤ e^{v̄} on the local row, as (BDW′) gives it at the box. The second moment follows as in CR6 Prop. M′(c), with E[(r^β/Z_β)²] = Z_{2β}/Z_β².

### Prop. 6 (trace conservation; CCR1 m1, m2)
For a datum inducing mass 1 at s, the converted total is Σ_{t≥s}g_tΠ_{s≤r<t}a(1 − g_r).
- At a = 1 it equals 1 **iff Σ_tg_t = ∞**. With a finite sum, the mass 1 − Π(1 − g_t) stays unconverted.
- At a < 1 and constant g it equals g/(1 − a(1 − g)) (CR3 K3: 0.8108).
- The congruence decay diag(√a)·ε^P·diag(√a) keeps the precision half symmetric PSD. Row-wise scaling does not keep it symmetric (N6).

### Prop. 7 (Door 5 with predictable gains; CR6 S1 settled)
For a block b with a log-score site reading o_t, one tick's step obeys

  ‖Δθ̄_b‖ ≤ h q_b‖Ī_b⁻¹‖·ν_hi·(s_hi on the μ^s row)·sup_{o ∈ cap_t ∪ box}‖∇ℓ_b(o)‖·(e^{v̄} on lift sites).

The supremum runs over the cap on capped ticks and over the sensor box on open ticks. Every site is proper (predictable weight). Bounded influence is a property of the observation model (cap, box), not of a weight. The noise-class sites now learn tail scales without a downward bias, since nothing discounts large innovations.

### Prop. 8 (per-datum capture equals replay with an exact downdate)
On the hold row with (CAP), the blocks after a commit equal those of the reference row followed by: a store replay of the held windows into the committed structure, with the old block's absorbed increments downdated exactly, at the same Laplace points.

For exponential-family sites under Laplace, a downdate subtracts the same natural-parameter increment that was added. N4 checks mass conservation (10.0) and the exact downdate (0, 0) on Gaussian mean sites.

The two rows differ only in:
- **linearisation point:** the reference's absorbed increments were computed at the old point, and its downdate must use that point;
- **compute:** the hold row does one write per datum, while the reference does a write, a downdate and a replay;
- **reach:** the store reaches beyond H_hold, and the hold row does not.

This answers CCR3's "hold row against store replay": the hold row is an exact, cheaper form of replay for data younger than H_hold, and nothing more.

### Prop. 9 (wanting and learning to want are separated by the cells)
Let Q_k(u) = E_{p⊕τ^{oth}}[c_k(b_{t+H}) | u, b_t] be computed from body-consequence blocks θ^B_k, whose features include the present body read b_t.

- **(a) Readout revaluation without a write (cell F^γ).** Between two ticks with no write, a change of μ^γ changes the act's log-odds between u and u′ by −Σ_kΔμ^γ_k(Q_k(u) − Q_k(u′)). Because c_k is flat-topped and nonlinear, Q_k at a new body state is recomputed at once from θ^B_k, which was learned at other states. Nothing is relearned.
- **(b) A delayed revaluation with no need on plasticity (cell L⁰_□).** If θ^B_k's dependence on b_t is uninformed at the new body region (its posterior there is the prior), Q_k there has the prior's predictive spread. It moves toward the true consequence only after data at that region are written. Those writes are need-free: their design is corrected by class M, and their weight carries no need column.
  - So a revaluation that waits for experience in the new state can emerge **without any need receptor on plasticity**, whenever the consequence of an act depends on the body state and has not been seen there.
  - The block is read by the act only inside −μ^γ_kQ_k, so it is invisible at k's zero deficit.
- **(c) Gated learning to want (cell L^γ_□).** A need column on a plastic site of a block gated by k writes at a rate proportional to μ^γ_k at learning time. Its content shows only when k is open again. This is (CE)'s cell.
- **(d) Learning to want that outlasts the need (cell L^γ_∘).** A need column on a plastic site of an open block, (N′) at ϑ_N > 0. Need k's past then shapes her act at k's zero deficit. This is the switch's content, not a property of the operation.

*Argument.* (a) is the fast pooling with a changed modulator. (b) is Bayesian learning of a regression in a region without data. (c) and (d) follow from the gating definition and Prop. 2. ∎

### Prop. 10 (efference gating against cancellation; CR3 Prop. 5, kept)
Under gating, a self-produced post coordinate adds nothing to the trace. Under exact subtractive cancellation, it adds zero-mean noise of variance Var_π(T(u))·‖x‖², and the block diffuses. Under biased cancellation it also drifts.

### Prop. 11 (a leaky wealth keeps fixed-time validity and loses time-uniformity)
Let the commit's wealth leak: log W^a_t = Σ_sa^{t−s}log(1 + λ_sX_s), with a < 1. For a ≤ 1, Jensen gives E[(1 + λX)^{a^{t−s}} | 𝓕_{s−}] ≤ 1, and the tower gives E[W^a_t] ≤ 1 at each fixed t (N5: 0.546). So Markov's inequality still gives P(W^a_t ≥ 1/α) ≤ α at a fixed time. But W^a is not a supermartingale in t (exponents change with age), so Ville's time-uniform guarantee is lost. A union over a fixed schedule of n check times restores a uniform guarantee at price log n added to the threshold.

---

## 5. Wanting and learning to want, as typing (a reading of Props 2 and 9; not a part)

The receptor table has five cells where a body coordinate's need can matter. Each cell is a position in the table, not a variable.

| Cell | Need column | Written block read | IS-9 at k's zero deficit | Reading (labelled; cited) |
|---|---|---|---|---|
| **F^γ** | on a fast potential (act, precision, proposal, release) | — | exact zero | **incentive salience**: learned value recomputed at readout from present state, without relearning (Zhang, Berridge, Tindell, Smith & Aldridge 2009; Tindell et al. 2009) |
| **L⁰_∘** | none | open | class 2 (corrected) | ordinary learning |
| **L⁰_□** | none | gated by k | exact zero | **model-based revaluation that waits for experience** when the consequence depends on state (Prop. 9b); the computational reading of Dayan & Berridge 2014 (Pavlovian value as model-based evaluation at readout) |
| **L^γ_□** | on a plastic site | gated by k | exact zero | **state-specific incentive learning**: what is learned under the need shows only under the need (Dickinson & Balleine 1994, 2002) |
| **L^γ_∘** | on a plastic site | open | **not zero** (switch) | need as a teaching signal that outlasts the need (Betley et al. 2015); value-free habit from repetition (Miller, Shenhav & Ludvig 2019; see below) |

**One parameter separates two literatures.**
- Zhang et al.'s factor κ multiplies (or adds, in log form) the cached value at readout. κ = 1 is the state at training, where the model reduces to ordinary temporal-difference learning (record, this session).
- The join's μ^γ_k is the same multiplicative readout, but with a **zero baseline**: at zero deficit the need-shaped part of the act's pull is absent, and only the need-free habit remains.
- So IS-9 is, at readout, the statement that the incentive-salience factor is zero-baseline. The unit-baseline part of a cue's pull lives in π_hab, which is learned from others through her own body and never from her own need.

**Why the join's revaluation is "model-based" by construction.** The join has no cached need-weighted value of her own acts. Principle 6 and T4 remove the outcome column, and the tape clause removes learning from her own draws. Q_k is computed at readout from consequence blocks. A brain also has cached, model-free values, and those need incentive learning (Dickinson and Balleine). Balleine et al. (1995, via the record) found that whether revaluation needs incentive learning depends on how distal the response is in a chain. In the join, distal acts reach Q_k only through the (PCI) horizon and the forecast's reach, so the analogue is the forecast's horizon, not a separate cache. This is a reading.

**Value-free habit and the own-draw site.** Miller, Shenhav and Ludvig (2019) model habits as strengthening recently taken actions independent of outcome, which reproduces insensitivity to devaluation. In the join's terms that is a site log π_hab(u_t) on her own drawn acts.
- Under the lived law its expected score is the **tilt score** E_{π_t}[∇log π_hab] − E_{π_hab}[∇log π_hab] = E_{π_t}[∇log π_hab], which is not zero whenever a need tilted the draw.
- Subtracting the habit-drawn first proposal's score, as (N′) does, removes exactly the part with zero expectation and leaves the need-shaped part.
- So **value-free habit formation from her own acts is, in this operation, ϑ_N's site**. With ϑ_N = 0 the join forms no habits from repeating its own acts. Her manner is learned from others' emissions through her own body.

This is a fact placed beside ϑ_N (§10). It is not an argument for either value.

---

## 6. Which of the join's guarantees a brain could keep (a reading)

"Keep" means: implementable with local quantities (pre, post, a few broadcast scalars, synapse-held traces), online, at the time constants known for plasticity. "Known brain typing" gives the evidence that mammals do or do not obey the clause. It is a fact for the testbed (Principle 5; the Long-term goal's competing theories), not a recommendation.

| Guarantee of the join | Can a brain keep it? | What it costs locally | Known brain typing |
|---|---|---|---|
| **G1. K4 typing** (which sources may write which sites) | yes, exactly: connectivity | nothing | — |
| **G2. IS-9 per need at readout** (M1–M3) | yes: rectified output with a hard zero, receptors without constitutive activity | a tonic floor ε leaks total variation ≈ 0.35ε·ΔQ (CR3 K5) | readout modulation by state without relearning exists (Zhang et al. 2009; Tindell et al. 2009) |
| **G3. Need-free gate source** (T2, M4) | yes for covert precision, via a parallel population upstream of need-modulated sensing; **no for overt sensing**, unless overt sensing is typed as an act with its own ratio | a duplicated population | hunger-sensing AgRP neurons drop on sensory detection of food before ingestion (Chen et al. 2015), so the gate reads a forecast and need-modulated sensing: **anticipatory, not present-deficit** |
| **G4. Need never biases an expectation** (T1′, need columns only in F^γ, L^γ_□) | yes as wiring | none | **violated**: the same neurons carry a negative-valence teaching signal (Betley et al. 2015), cell L^γ_∘ |
| **G5. Need-free writes in expectation** (class M) | **yes on the local row after this round's repair**: one leaky ratio integrator and a two-integrator normaliser (BANK₂), with (LEAK′) | the box window's exactness; a third-order residual (Prop. 4) | not known |
| **G6. Tape clause** (no learning from own draws) | yes by timed gating (corollary discharge; Crapse & Sommer 2008); not by cancellation (Prop. 10) | precise timing | **violated** where habits form from repetition (Miller et al. 2019): cell L^γ_∘ by Prop. 9's reading |
| **G7. Proper sites** (predictable weights) | yes: μ^ν from expected spread before the datum, as expected-uncertainty signals are read (Yu & Dayan 2005) | none | — |
| **G8. Bounded influence** | yes: saturation (box) on open ticks; censoring needs the cap's credit level | — | — |
| **G9. Per-synapse precision** (INC's curvature half) | diagonal yes (Aitchison et al. 2021; Kappel et al. 2015; Jegminat et al. 2022) | off-diagonal precision | — |
| **G10. Commit validity** | **fixed-time only** with a leaky wealth (Prop. 11); time-uniform needs an unleaky integrator, or a union over check times | log n on the threshold | phasic interrupt on unexpected change (Bouret & Sara 2005; Dayan & Yu 2006): leaky |
| **G11. Deferred attribution** (hold row) | yes for seconds: tags and capture (Frey & Morris 1997; Clopath et al. 2008; Gerstner et al. 2018) | beyond tag lifetimes (He et al. 2015: about 3–10 s) it needs replay, which Prop. 8 makes exact | — |
| **G12. Mass conservation of conversion** | only at a = 1; tags decay (a < 1) and lose mass g/(1 − a(1 − g)) | — | tags decay |
| **G13. Exact timing improvement** ((PCI) common-random-number path pairs) | **no** | a learned critic with booked bias (the join's fallback) | — |
| **G14. Learning-rate gain from slow state** (μ^s row) | yes (adaptive gain; Aston-Jones & Cohen 2005; Doya 2002) | — | exists |

**Summary.**
- A brain could keep G1, G2, G5 (newly, after normalisation), G6 by gating, G7, G8, G9, G11 for seconds and G14.
- It could keep G10 only at fixed times, and G3 only for covert sensing.
- It cannot keep G13.
- Mammals are known **not** to keep G3 (anticipatory need source), G4 (need teaches) or G6 (habit from repetition). All three violations land in one place: cell L^γ_∘ together with a forecast-reading gate.
- The join is stricter than a mammalian brain in exactly those cells.

---

## 7. Ablations per receptor, and competing-theory predictions (Principle 5)

**Per receptor (derived from the equations; one row per column of the table):**

| Remove or change | Predicted change |
|---|---|
| μ^γ_k on fast potentials (F^γ) | Her acts do not change when need k's deficit changes until something is relearned. Need k reaches behaviour only through class-2 traces |
| μ^ρ on lift sites | Her learned manner moves toward acts taken under need, in proportion to Σ_kε_kc̄ over her life |
| **the normaliser** (local row) | Data gathered after needy stretches count less: in expectation Π_kZ_{β_k}, e.g. 0.539 after 40 strongly tilted decisions. A posterior that pools stretches is pulled toward data from need-free stretches |
| μ^ν → m̂ on class sites | Learned tail scales biased downward. Far readings are under-expected, and committed classes are born later |
| μ^ν → m̂ on lift sites | Her forecasts of others and her habit learn a narrowed law (CQ5 K5's 0.902 pattern on the party law) |
| veto → cancellation | The act law random-walks at η²Var per tick, and drifts if the efference prediction is biased |
| T2 (gate reads p) | A closed need's effect reappears while another need steers sensing. Per-need IS-9 fails; IS-9 over all needs survives |
| hard zero → floor | A small need effect at satiation (CR3 K5) |
| hold row → reference | After a split commits, the children start without the held seconds until replay re-splits them |
| μ^s row on → off | Learning rates no longer follow her slow need-free state. Effect on prequential log score is measurable on her record |

**Competing-theory predictions (the Long-term goal's testbed; none decides anything):**

| Question | Join at the reference | A mammal-typed variant (one switch or row) | Distinguishing read |
|---|---|---|---|
| Does a change of need state change her act toward a cue at once? | yes, when the consequence is state-independent (F^γ) | same | — |
| Does revaluation wait for experience in the new state? | only when the consequence model is uninformed there (L⁰_□), at a rate that does **not** scale with the size of the deficit | with an L^γ_□ site, the rate scales with μ^γ_k at learning | learning rate per datum against deficit size |
| Does what was learned under need k show at satiation? | no (Prop. 2) | yes with L^γ_∘ (ϑ_N > 0) | manner at k's zero deficit after a needy stretch |
| Do repeated own acts become insensitive to devaluation? | no: no habit from own draws | yes with L^γ_∘ (value-free habit) | act frequency after the consequence is devalued |
| Does the need gate open before the deficit (anticipation)? | no: present deficit (G3) | yes with a forecast-reading gate, which breaks IS-9 at present deficit and is outside the binding line | gate activity against forecast and present body |

---

## 8. Against existing operations, in the original

| Operation | What (RT4) does that it cannot | What it does that (RT4) cannot |
|---|---|---|
| **Softmax attention** (Vaswani et al. 2017) | typed broadcast gains with exact zeros and mean-one changes of measure; a written guarantee of what can never modulate what | content-addressed mixing with learned QKV. The join's content selection lives in recall and sensing, not in the gain |
| **Linear attention, DeltaNet, Gated DeltaNet** (Schlag, Irie & Schmidhuber 2021; Yang, Kautz & Hatamizadeh 2024) | their k⊗v write with data-dependent β_t or decay is a two-factor write with an untyped third factor. (RT4) types it, separates zero-baseline from unit-mean from predictable classes, and carries a precision half | parallel scans; scale |
| **S4, Mamba** | Δ_t is an untyped, learned, input-dependent gate with no zero-at-rest and no mean-one guarantee | HiPPO memory; hardware efficiency |
| **Fast weights, TTT** | writes gated off on her own draws; conversion held for a valid verdict | arbitrary inner losses |
| **NTM, DNC, memory networks** | erase/add gates typed; release need-gated, never reaching content | differentiable addressing programs |
| **Modern Hopfield** (Ramsauer et al. 2021) | no global sharpness gain on expectations from need. Need-free slow gains act on learning rates and precisions only (μ^s) | one-shot completion |
| **Predictive coding, active inference** (Parr & Friston 2017) | precision is need-gated only on sensing. Preferences are not in the generative model, so need never biases a forecast. Own outputs are gated out of learning | one free-energy functional; policy precision as a learned gain |
| **Three-factor rules** (Frémaux & Gerstner 2016; Gerstner et al. 2018; Izhikevich 2007) | no outcome third factor; typed {0, 1} receptors with T1′–T4; mean-one ratio factors with a local normaliser; per-datum capture | outcome-driven credit for her own acts |
| **e-prop, RFLO** (Bellec et al. 2020; Murray 2019) | the learning signal is a typed need-free modulator; eligibility of a probabilistic site | approximate BPTT for arbitrary recurrent nets |
| **Backpropamine, ANML** (Miconi et al. 2019; Beaulieu et al. 2020) | fixed-form, normalised modulators; unlearned typing that cannot learn to undo IS-9 | learned modulator policies |
| **Bayesian synapses** (Aitchison et al. 2021; Kappel et al. 2015; Jegminat, Surace & Pfister 2022 synaptic filtering; Ollivier 2018 Kalman as online natural gradient) | the same precision-scaled step, plus typing, conversion and need-free class M | sampling-based synaptic uncertainty (Kappel) |
| **Implicit SGD** (Toulis & Airoldi 2017) | the integrator is the same (CCR3 Y1, through CR4). Here it carries a typed, normalised gain | — |
| **Multiple-hypothesis tracking** (Reid 1979; PMHT, Streit & Luginbuhl 1995) | deferral ended by a test martingale's wealth (time-uniform at the commit); mass-conserving per-datum capture; forecasts read pending mass | many explicit association hypotheses, with N-scan pruning by likelihood |
| **Tagging and capture models** (Clopath et al. 2008) | capture by a structural verdict, not a protein-synthesis signal; recomputation at the new point | biophysical time constants |
| **Annealed importance sampling / path sampling** (Neal 2001; Gelman & Meng 1998) | the geometric path is used as a *design weight*, per decision and per age. Its log normaliser is carried online as a cumulant bank of leaky integrators | sequential estimation of a single normalising constant |
| **Incentive-salience model** (Zhang et al. 2009) | the readout factor has a zero baseline (IS-9), and the unit-baseline pull is a need-free habit learned from others | a cached own-value with unit-baseline κ |
| **Value-free habit model** (Miller et al. 2019) | habit from own repetition is located exactly (ϑ_N's site) and is off unless the operator sets it | habit from own repetition as a default |
| **Weighted scoring rules** (Gneiting & Ranjan 2011) | applied as the typing rule for every site's temperature | — |

**What survives as new, stated narrowly.**
- (i) The three normalised modulator classes, with each fractional ratio factor normalised and its local normaliser written as an anchored cumulant bank (two integrators at second order).
- (ii) The {0, 1} receptor table with T1′ as a property of the read map, which yields the five cells of §5 and places incentive salience, state-specific incentive learning, need teaching and value-free habit on one table.
- (iii) Prop. 9(b): an incentive-learning signature with no need receptor on plasticity.
- (iv) The table of guarantees a brain could keep, including fixed-time validity of a leaky wealth (Prop. 11).

---

## 9. Expressivity, inductive bias, learning, cost, failure modes

**What it represents.**
- Everything the join represents (Prop. 1).
- On the rows: attribution decided after the datum by a valid verdict, per datum; a continuum of need-free design weights with mean one; and (μ^s) learning rates and precisions that move with her slow need-free state.
- The state's richness is the join's. The trace, pointers and bank are bookkeeping, not places for content.
- *Illustration only, not a part:* when a new regularity in another party's timing begins to win its bet, the last seconds of his emissions are attributed to the new structure per datum, and her forecasts read them meanwhile.

**What it cannot represent.**
- Outcome-modulated learning of her own acts (T4), except at ϑ_N > 0.
- A need-sourced gain on any expectation (T1′).
- Holds longer than H_hold without the store.
- Exact timing improvement in a local circuit.

**Inductive bias, argued.**
- Plasticity in brains is three-factor (Gerstner et al. 2018), so the form is the brain's.
- The typing constrains it where the brief does: need acts at readout and on gated blocks, never on what she believes about the world; she does not learn from her own dice; what she learns from others is corrected for need.
- The normalisation makes the correction mean-preserving at every profile, so locality costs only a bounded bias, not a systematic shrinkage tied to need.
- The bias toward fixed, unlearned typing is deliberate: the typing is IS-9.

**Learning.**
- Generalised-Bayes sites read as induction and conversion, with per-synapse precision as the learning rate.
- μ^s's weights a_s are learned by a prequential site.
- No objective on outcomes.

**Stability.**
- At the reference, the join's (Theorem S′; CR4's certificate where it holds).
- On the hold row, the held mass is bounded by H_hold·sup‖δη‖ and is read by the predictive.
- On the local row, μ^ρ ≤ e^{v̄} pathwise (Prop. 5).
- μ^s is clipped to [s_lo, s_hi], so every site temperature stays in [ν_lo·s_lo, ν_hi·s_hi].

**Cost (M1).**
- Reference: zero added; μ^ν costs one trace of Ŝ per group per tick.
- Local row: three scalars per window (ℓ_t, N^{(1)}, N^{(2)}) in place of W_max stored ratios, plus V_t from proposals already drawn.
- Hold row: one pending copy per block in an edit's scope, and pointers. The recomputation at a commit is one Laplace pass over the held data.
- μ^s row: a linear read and a prequential gradient.

**Failure modes, weakest first.**
1. **Large tilts on the local row.** The anchored second-order bank errs by about 8 % per factor at ratios near 0.4–2.5 (N2a). Over long needy stretches the product's mean drifts (N1b: 0.953). Remedy: J = 3 or 4 in the bank, or the join-level exact normaliser.
2. **Responsibilities in (CAP)** come from the committed edit's law. A wrong commit (probability at most its level) misassigns the held data. The store's replay can re-split them later.
3. **Open ticks** bound influence only by the box (Prop. 7). A very wide box makes one reading's pull large.
4. **μ^s** can learn to raise learning rates in slow states where data are informative, and so speed forgetting there. It is clipped, but its effect on the stability margins must be read per row.
5. **A tonic floor or a late veto** in any implementation breaks exact IS-9 or the tape clause (Props 2, 10).

---

## 10. Room for the operator's switches and recorded questions (neutral reading; none decided)

| Switch or question | Where the operation leaves room |
|---|---|
| **IS-9 (binding)** | Prop. 2 by cell. Classes M and P keep class-2 writes need-free in mean at every profile after normalisation |
| **ϑ_N** | The one admitted L^γ_∘ cell. Facts beside it, not arguments: mammals have need-carried teaching signals (Betley et al. 2015) and value-free habit from repetition (Miller et al. 2019), both in this cell. State-specific incentive learning lives in L^γ_□, which needs no switch. Its **placement** (which open block it writes) is left where the host puts it |
| **K4 readings, K4b** | rows of R^in as connectivity; conditioning never gated |
| **`seek.forecast`, L27, L25** | T4: no outcome column in R^out. An "on" cell would add fast potentials, not modulators of plasticity |
| **`mourn.drains`** | a decay a_b < 1 of *converted* mass is not in (RT4), which decays only unconverted trace mass (Prop. 6). The switch sits at the join's places, outside the trace |
| **`own.time`** | whether traces, the ratio integrator and the normaliser bank decay in world time or in session time while she is off |
| **The prior pull on means** | a dissipative term on blocks, outside the modulators. Nothing here moves it |
| **Repair: erasing or overlaying** | on the hold row, capture into a new structure leaves the old block untouched (overlay-like) for held data. Older data follow the join's ω_er |
| `detach`, `letgo.operator`, `bond.any`, `hostile.binds`, `protest.valued`, `ache.ages`, `depth.*`, `attn.feeds`, `disclose.valued` | places as in CR6 §9; nothing here moves them |

**No fixed prompt text for Claude is proposed.** Claude's words enter as in the join (return typing). No modulator reads them.

---

## 11. Constants

| Constant | Kind | Value or how set |
|---|---|---|
| R^in, R^out ∈ {0, 1} | structural | derived from T1′–T4 and the read map; not learned (a learned typing could undo IS-9) |
| modulator classes Z, M, P | structural | argued in §2.2: exact zero, exact mean one, predictability |
| rectifier of μ^γ | structural | 1 − e^{−x}, with a hard zero |
| ν(·), [ν_lo, ν_hi] | hyperparameter of learning | ν(1) = 1 |
| age profile β | structural | box with CR6's budget (reference); λ^k on the local row |
| λ | hyperparameter of learning (local row) | leak bound (LEAK′) reported |
| bank order J, anchoring | structural (local row) | J = 2 anchored as the stated form; residual in A1 |
| M (fresh proposals) | computation | CR6's, reused for Λ̂ and V |
| trace decay a_b | structural (reference 1) / hyperparameter (local) | — |
| H_hold | hyperparameter of learning (hold row) | bounded by memory |
| verdict map in μ^v | structural | wealth as a fraction of rule 2's own price |
| ψ^{slow} set, [s_lo, s_hi] | structural / hyperparameter (μ^s row) | CQ6's reads on p⁰ |
| a_s | learned (μ^s row) | prequential site |
| ϑ_N and every other switch | **open (operator)** | never set |

No constant names a situation, a behaviour or an emotion category.

---

## 12. Checks run (/tmp/claude-0/cs6/checks.py; output in checks.out; equations only)

| Id | What | Result |
|---|---|---|
| N1 | product of fractional ratio factors over 40 decisions at β_k = 0.8^k, CCR1's three-point law: unnormalised against normalised | 0.5391 against 1.0000; Monte Carlo (2·10⁵) 1.0010 |
| N1b | the same, with the anchored second-order bank (BANK₂) as normaliser | 0.953 |
| N2 / N2a | log Z_β exact against the Taylor cumulant bank (J = 1..4) and the anchored bank (J = 2..4) at β = 0.8, 0.4, 0.1 | exact −0.0445, −0.0671, −0.0249. Taylor J = 4: −0.0430, −0.0670, −0.0249. Anchored J = 2: −0.0410, −0.0615, −0.0231 |
| N2s | small tilt: exact against −½β(1 − β)V | −5.653·10⁻⁴ against −5.662·10⁻⁴ |
| N3 | log sup of a normalised factor against β(m + KL) | 0.7775 ≤ 0.9529; 0.4336 ≤ 0.4765; 0.1165 ≤ 0.1191 |
| N4 | per-datum capture on a split: mass, and equality with replay after an exact downdate (Gaussian mean sites) | mass 10.0 conserved; downdate leaves (0, 0); children equal |
| N5 | leaky wealth E[W^a_t], a = 0.9, λ = 0.5, symmetric ±1 increments, 30 steps | 0.546 ≤ 1 |
| N6 | trace decay: row-scaled against congruence on a PSD matrix | row-scaled not symmetric; congruence symmetric PSD |

---

## 13. Sources

**Checked this session (record: abstract, full text or search summary):**
- Zhang, Berridge, Tindell, Smith & Aldridge, "A neural computational model of incentive salience", *PLoS Computational Biology* 5(7):e1000437, 2009. A readout factor κ multiplies the cached value (or adds log κ); at κ = 1 the model reduces to ordinary TD learning; no relearning is needed. https://pmc.ncbi.nlm.nih.gov/articles/PMC2703828
- Miller, Shenhav & Ludvig, "Habits without values", *Psychological Review* 126(2):292–311, 2019. Value-free habits from action repetition reproduce insensitivity to devaluation. https://pmc.ncbi.nlm.nih.gov/articles/PMC6548181
- Instrumental incentive learning and the chain-position dependence of revaluation (Balleine et al. 1995), as summarised in PMC6773086. https://pmc.ncbi.nlm.nih.gov/articles/PMC6773086

**Through the repository's record (critic-CCR2's checked list):** Tindell, Smith, Berridge & Aldridge, *J. Neurosci.* 2009 (https://pmc.ncbi.nlm.nih.gov/articles/PMC2792765); Toulis & Airoldi, *Ann. Statist.* 45:1694, 2017; Betley et al., *Nature* 521:180, 2015, and He et al., *Neuron* 88:528, 2015, Aitchison et al., *Nat. Neurosci.* 24:565, 2021, Gerstner et al., *Front. Neural Circuits* 12:53, 2018 (CR3's checked list).

**Prior reading, not re-checked this session:**
- Dickinson & Balleine, "Motivational control of goal-directed action", *Animal Learning & Behavior* 22:1–18, 1994; Dickinson & Balleine, "The role of learning in the operation of motivational systems", Stevens' Handbook, 2002; Dayan & Berridge, *Cogn. Affect. Behav. Neurosci.* 14:473, 2014.
- Reid, "An algorithm for tracking multiple targets", *IEEE Trans. Automatic Control* 24:843–854, 1979; Streit & Luginbuhl, probabilistic multi-hypothesis tracking, NUWC report, 1995.
- Clopath, Ziegler, Vasilaki, Büsing & Gerstner, "Tag-trigger-consolidation", *PLoS Comput. Biol.* 4:e1000248, 2008; Frey & Morris, *Nature* 385:533, 1997.
- Kappel, Habenschuss, Legenstein & Maass, "Network plasticity as Bayesian inference", *PLoS Comput. Biol.* 11:e1004485, 2015; Jegminat, Surace & Pfister, "Learning as filtering", *PLoS Comput. Biol.* 18:e1009721, 2022; Ollivier, "Online natural gradient as a Kalman filter", *Electron. J. Statist.* 12:2930, 2018.
- Gneiting & Ranjan, "Comparing density forecasts using threshold- and quantile-weighted scoring rules", *J. Bus. Econ. Statist.* 29:411, 2011.
- Neal, "Annealed importance sampling", *Statistics and Computing* 11:125, 2001; Gelman & Meng, "Simulating normalizing constants", *Statistical Science* 13:163, 1998.
- Aston-Jones & Cohen, "An integrative theory of locus coeruleus–norepinephrine function", *Annu. Rev. Neurosci.* 28:403, 2005; Doya, *Neural Networks* 15:495, 2002; Yu & Dayan, *Neuron* 46:681, 2005; Dayan & Yu, *Network* 17:335, 2006; Bouret & Sara, *Trends Neurosci.* 28:574, 2005.
- Chen, Lin, Kuo & Knight, *Cell* 160:829, 2015; Crapse & Sommer, *Nat. Rev. Neurosci.* 9:587, 2008; Bell et al., *Nature* 387:278, 1997.
- Frémaux & Gerstner, *Front. Neural Circuits* 9:85, 2016; Izhikevich, *Cereb. Cortex* 17:2443, 2007; Bellec et al., *Nat. Commun.* 11:3625, 2020; Murray, *eLife* 8:e43299, 2019; Miconi et al., ICLR 2019; Beaulieu et al., ECAI 2020; Parr & Friston, *J. R. Soc. Interface* 14:20170376, 2017; Ramsauer et al., ICLR 2021; Schlag, Irie & Schmidhuber 2021; Yang, Kautz & Hatamizadeh, arXiv 2412.06464; Vaswani et al. 2017.

**Repository:** research/mechanism/candidates/op-round-CS/00-brief.md; op-round-CR CR3, CR6, critic-CCR1.md, critic-CCR2.md, critic-CCR3.md; brief.md; problem-core-operation.md; problem-internal-state-v2.md; constraints.md; report.md.
