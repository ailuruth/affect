# CT6: One typed tilt, developed and projected. Every write the tick makes to her carried point is one operation: develop the tick's lifted letters in a representation whose zeroth-order generators are tilts (multiplication by a gained potential) and whose higher-order generators are transports, then project back to the carried family. The gain of every tilt is a monomial of broadcast modulators in three normalised classes, wired by a fixed {0, 1} receptor table. Five representations run it: belief, learning, act, jet and free-fading features. Their projections are stated honestly: truncation is always exact; normalisation is exact; the moment collapse is exact over time only under one condition on switching (no configuration ever receives predecessors with different moments), and is otherwise an assumed-density projection whose error is bounded by contraction, not by sufficiency; the jet is the derivative of the projected tick, which equals the projected derivative only under the same condition; the learning projection is exact only for log-quadratic sites; and across learning and commits, "one development" holds piecewise, joined by intertwiners at splits and by projections at merges. Forward mode, zeon algebras and invisibility-reset are credited. Her own letters at slow fading rates are read from a need-free self-shadow chain, so the own-letter loop at zero deficit is cut per path at slow rates and bounded at fast ones. At the local row the normaliser of the act's ratio has an exact form (a Rényi divergence written through the habit's cumulant function), a pathwise third-order bound, and a stated locality cost. Each receptor cell becomes a competing prediction for a later testbed, described and not run. 2 write rules, 2 kinds of state, 8 exceptions folded, 14 apart

Designer CT6, round CT (deepening; full pace), 2026-12-14. Slot (00-brief.md, CT6 row): *deepens CS5 + CS6. Projections and typing stated honestly. The development's projections with switching (when the collapse is exact and when it is not); forward-mode and invisibility-reset credited; the brain typing at the local row; each receptor cell read as a competing prediction a later testbed could separate (described, not run).*

**Read (binding).** Round CT's 00-brief.md; research/mechanism/problem-core-operation.md; brief.md (Goal, Long-term goal, Principles 1–10); problem-internal-state-v2.md (the decision and the constraints carried from IS-9); constraints.md §1–3 with the 2026-12-01 annotations (K4, K4b, K9, K10, K12, K13); report.md (the summary after round CS, Report 95, the open-questions list and the CT slot list). Round CS: CS1 (the host: §§0, 1, 2.1–2.8, 5 (Props M‴, M″, Tri, E″), 6 (the count)), CS5 and CS6 in full (the designs deepened), and critic-CCS1.md, critic-CCS2.md, critic-CCS3.md in full for CS5 and CS6, with their summaries, cross-design findings (CCS1 Y1–Y8, CCS2 §1, CCS3 §8) and CT slots.

**No validation was run.** Nothing simulates her, no partner, no scenario, no gate, no benchmark. Seven equation checks (K1–K6 and K1b, §14) are in /tmp/claude-0/ct6/checks.py and k1lib.py, output in checks.out. Each evaluates one identity or one bound on random numbers, a two-configuration scalar filter, or a discrete law. None models her.

**Independence.** I read no other round-CT design.

**Nothing in the mechanism is named.** Letters are typed by source (time, evidence, control; a party's channel group). Modulators are typed by the kind of their source (an innate body coordinate k, a recorded production ratio, the predictive's spread, her own emission event, a structural verdict, another party's emission event, a learned read of the need-free filter's slow coordinates). Cells of the receptor table are indexed by where a need column sits and where the written block is read. Words such as "incentive salience", "incentive learning", "habit", "vicarious trial and error", and the names of brain areas appear only in §6 and §7, which are labelled readings and testbed descriptions with citations, never parts.

---

## 0. The operation in one paragraph

Everything that reaches her is one path X with letters V = ℝe₀ ⊕ V_E ⊕ V_U (time, evidence, control), lifted by Chen's product with Marcus jumps to its signature S(X) in the tensor algebra (CS5 §1). A **representation** ϱ is a choice of a space 𝔐_ϱ that the letters act on (measures on a latent space, on a parameter block, on her command space; their dual-number extension; or the truncated tensor algebra itself), a **garbling** π_ϱ (which letters this representation sees), a **projection** Π_ϱ back to a carried family, and one **generator per letter** of the form

  ϱ^μ(e_i) = Σ_{τ ∈ 𝒯^ϱ_i} G_τ(μ_t)·M_{ψ_τ}  +  𝒜^ϱ_i,      G_τ(μ) = Π_m μ_m^{R_{τm}},   (TT)

where M_ψ is multiplication by a potential ψ (a **tilt**, the zeroth-order part), 𝒜^ϱ_i is a first- or second-order transport (drift, diffusion, the control letters' pure transport), μ_t is the vector of broadcast modulators read before the letter it weighs, and R ∈ {0, 1}^{𝒯×M} is the receptor table. **The one operation** is the typed development followed by its projection,

  x^ϱ_{t+1} = Π_ϱ[ ϱ^{μ_t}_{θ_t}( π_ϱ^⊗ S(X)_{t,t+1} ) · x^ϱ_t ],   (ONE)

run once per tick in each of five representations, in a fixed order (belief, learning, jet, features, act), with rule 2 (the commit) the only change of the representations themselves. The five:

| ϱ | Space it acts on | Tilts (zeroth order) | Transports | Projection Π_ϱ | Basepoint |
|---|---|---|---|---|---|
| **B, belief** | unnormalised measures on (x, J) | each evidence letter's likelihood, gained by sensing precisions | time (latent dynamics), control (tape term) | normalise, then the moment collapse Π_𝒬 | carried |
| **L, learning** | measures on each parameter block θ_b | each site's log score ψ_τ, gained by μ^ν·χ^{K4}·μ^ρ·(1 − μ^d) | the one-sided precision relaxation | Laplace / linearly implicit step (PX-lin′) | carried |
| **J, jet** | B ⊗ 𝔻, 𝔻 = ℝ[ε_o, ε_s]/(ε_o, ε_s)² | B's tilts plus injection letters with ε-coefficients | B's transports | the jet of Π_𝒬∘N | carried |
| **F, features** | T^{(N)}(V_φ), right multiplication | none (the free representation has no potentials) | R_{e_i}; time R_{e₀} − λ·deg | truncation at level N | carried |
| **A, act** | measures on her command u | the present cost letters −Q_k, gained by μ^γ_k | none | one exact draw (Poisson thinning) | **reset each tick to π_hab(· | X_t)** |

CS3's exact copy p^∅ (others' literal injections with real, not nilpotent, coefficients) is B on a different garbling; CCS2 m2 asked for it to be named as a representation, and in (ONE) it is one more row of B's kind, never a new kind. The **typing** is entirely in (TT): which letters a representation sees (π_ϱ), which modulator may reach which tilt (R), and where the basepoint is reset. IS-9 is a statement about A: its basepoint is reset every tick and its only need-gated tilts are the present cost letters (§4.3).

**The one-line form, with every projection named.**

  p_{t+1} = Π_𝒬N[B^{μ_t}_{θ_t}(S_{t,t+1}) p_t];   (p, κ)_{t+1} = J(Π_𝒬N)[(B ⊗ 𝔻)(S^ι_{t,t+1})](p, κ)_t;
  θ_{b,t+1} = Lap_b[L^{μ_t}(S_{t,t+1}) θ_{b,t}]  (≡ (PX-lin′));   Z^λ_{t+1} = trunc_N[Δ_{e^{−λ}} Z^λ_t ⊗ exp_⊗(P π^φ_λ ΔX)];
  u_t ~ A^{μ_t}(cost letters at t)·π_hab(· | φ(0, c; p⁰_t, Z_t)),  i.e. π_t(u) ∝ π_hab(u)·exp(−Σ_k μ^γ_{k,t} Q_k[p^∅ or p ⊕ κ^{oth}](u)).   (ONE′)

**What is new against CS5 and CS6.** (1) The five rows of (ONE) as one typed tilt-and-transport, so CS6's grammar is a statement about the generators of CS5's development, not beside it. (2) The projections stated with their exactness conditions, including switching (§3), which repairs CCS1 S1 on CS5. (3) Credits for forward mode, zeons, invisibility-reset and basepoint augmentation, and novelty restated as use and typing (CCS2 S1). (4) The own-letter loop cut at slow rates by a need-free self-shadow chain, and bounded at fast ones (CCS3 S1, CCS1 m4). (5) At the local row, an exact closed form for the act factor's normaliser, a pathwise third-order bound, the conditional-mean identity, and the locality cost of V_t stated (CCS1's and CCS2's CT6 slots). (6) T2 by class, the trace decay's shape, which blocks are truly gated, μ^s from universal slow features (CCS1 m1–m4, CCS3 m3 on CS6). (7) A testbed described per cell, with named-outside rows (§7).

---

## 0.1 Objection ledger: every objection the three CS critics raised against CS5 and CS6

| Critic, item | Objection | Disposition | Where |
|---|---|---|---|
| **CCS1 S1 (CS5)** | Prop. H(b): the collapse is an exact linear PSR for its core tests only at M = 1; with switching it holds for one step | **Repaired and sharpened.** Exactness over time holds iff condition (X) holds at every tick: no configuration receives, with positive mixing weight, predecessors whose moments differ. Three sufficient cases (single configuration with Gaussian-closed conditioning; configurations fixed between commits; a configuration-free latent law). Otherwise Π_𝒬 is assumed-density filtering, exact for the tick's moments, and its error over time is bounded by contraction of the true filter (Boyen and Koller 1998, credited), not by sufficiency. Censored ticks break Gaussian closure even at M = 1. K1, K1b | §3.3, Prop. X |
| **CCS2 S1 (CS5)** | The dual-number typing is forward-mode differentiation; the marker letter is invisibility-reset | **Credited**; novelty restated as use: the jet as the *proof* that no base reads the literal route; the basepoint at each party's own long-run baseline as IS-9's carried constraint | §3.4, §9 |
| **CCS3 S1 (CS5)** | Own emitted letters at slow fading rates form a long self-loop: a past need's mark can persist at zero deficit | **Repaired by typing**: at rates slower than λ_*, her own letters come from a need-free self-shadow chain (a tape draw from the habit reading only shadow and others' letters), so the mark is zero per path there; at rates ≥ λ_* emitted letters stay (continuity of execution) with a loop margin read and a prior below threshold. Prop. Ty″ names the channel and what remains (p⁰'s self-view group) | §4.4, Prop. SL |
| CCS1 m1 (CS5) | Prop. Sz's n ignores the design weight's ESS and the K4 reading | **Accepted**: n_eff = n/(1 + χ̄²) per group present at the reading in force | §8 |
| CCS1 m2 / CCS3 m2 (CS5) | N = 3 is argued against a one-layer SSM, not against her data | **Accepted**: N = 3 is the population law's order; her pair deviation is effectively level ≤ 2 in a first year; N = 2 a row | §8 |
| CCS1 m3 (CS5) | The posterior's cost, not the features' | **Repaired**: per-level Kronecker-diagonal posterior on signature columns, its approximation in A1 | §8 |
| CCS1 m4 (CS5) | own letters in fading features | as CCS3 S1 | §4.4 |
| CCS1 m5 (CS5) | Feature copies as state need one sentence in the host | **Stated**: 𝒬⁺ includes carried need-free statistics of the stream (developments of F and of the self-shadow) | §10 |
| CCS2 m1 (CS5) | Prop. C should say "one layer" | **Accepted**: against depth ≥ 2 the gain is typing and exact composition, not function class | §9 |
| CCS2 m2 (CS5) | p^∅ as a fourth representation | **Done**: a B-row on its own garbling; the jet is taken around it | §0, §3.4 |
| CCS2 m3 (CS5) | ē is level 1 of the fading features; learned rates better | **Accepted**: F with time-varying or learned λ stays group-like (K3); the jet gives ∂_λ; the bank's rates are learned by type-II from the borrowed default | §3.1 |
| CCS3 m1 (CS5) | P fixed for life | **Repaired**: rule 2 may propose rank additions of P from her own Hankel deficiency; validity stays with the bet | §3.6 |
| CCS1 m1 (CS6) | T2 as written excludes class M | **Repaired**: T2 binds classes Z and P; class M may read need-shaped laws (to remove need); T4 bars it from conversion | §4.1 |
| CCS1 m2 (CS6) | mean one on the local row is approximate | **Repaired**: exactly one at join level; on the local row E[μ^ρ | normalisers] = Π Z/Ẑ pathwise in the normalisers, with a computable third-order bound | §5, Props N1–N3 |
| CCS1 m3 (CS6) | 𝔞_b's shape | **Repaired**: scalar a_b on both halves (a_b·ε^P for the precision half) | §4.2 |
| CCS1 m4 (CS6) | which consequence blocks are truly gated | **Answered**: any block in p⁰'s predict (the tape term) is open; the gated cell holds only blocks read solely inside μ^γ_kQ_k. The delayed-revaluation prediction of Prop. 9(b) does not need gatedness; gatedness only upgrades its IS-9 status from class 2 to exact | §6.2 |
| CCS2 m1 (CS6) | normaliser is Rényi's divergence | **Credited**, and used: the act factor's exact closed form | §5 |
| CCS2 m2 (CS6) | Q_k's form is Keramati–Gutkin's | **Credited**; the contrast stated (uninformed outcome map, not a cached value) | §6.2, §7 |
| CCS2 m3 (CS6) | habit's tilt part vs repetition part | **Split** beside ϑ_N | §6.3, §11 |
| CCS2 CT6 slot | V_t needs counterfactual proposals | **Stated**: V_t = γᵀ Cov_{π_hab}(Q) γ to second order, read from habit draws only; the locality cost named | §5.3 |
| CCS3 m1 (CS6) | "no habit at ϑ_N = 0" holds for weights only | **Repaired** by §4.4 at slow rates; the fast-rate residual is a testbed row with ρ_self as its read | §4.4, §7 |
| CCS3 m2 (CS6) | F^γ labelled incentive salience while its dissociation is excluded | **Renamed** "state-gated readout"; the dissociation is a named-outside row | §6.1, §7 |
| CCS3 m3 (CS6) | μ^s reads a chosen list | **Repaired**: μ^s reads F's development on p⁰'s slow coordinates, with learned widths | §4.5 |

No serious objection against CS5 or CS6 is left open. One residual is stated rather than removed: p⁰'s own person block conditions on her self-view, which carries her tilted emissions as information (class 1); its loop length is the block's relaxation time, and the read that measures it is the same ρ_self (§4.4). The own-letter question in full is CT2's slot.

---

## 1. Objects

### 1.1 Letters and garblings
As CS5 §1.1–1.2. A garbling π acts on V by keeping, zeroing or freezing letters, and on the tensor algebra by π^⊗; it commutes with every development (naturality). The garblings in use: π_B (the base's letters; injection letters absent), π_ι (adds injection letters with ε-coefficients), π_∅ (others' injections real; p^∅), π_Σ (his face letters frozen at his neutral; K4 (ii)/(iii) writes), π^φ_λ (the feature garbling at rate λ; §4.4).

### 1.2 Modulators, by class (CS6 §2.2, kept)
- **Z** (zero at rest, values in [0, 1]): need gates μ^γ_k = 1 − exp(−c_k(C_{θ,k}m⁰_t)); the efference event μ^d; the structural verdict μ^v; the producer arrival μ^o.
- **M** (mean exactly one per factor): the ratio modulator μ^ρ_t = Π_s r̂_s^{β_{t−s}}/Ẑ_s(β_{t−s}).
- **P** (predictable temperature, in a clipped range): the spread gain μ^ν; the slow gain μ^s (row).

### 1.3 The receptor table
R^in, R^out ∈ {0, 1}. Columns are modulators; rows are tilts of the five representations. A tilt's gain is the monomial G_τ(μ). R is not learned (a learned typing could learn to undo IS-9).

### 1.4 State
X_t = (q_t, 𝒮_t), the host's. The B-copies, the L-blocks with their traces, the J-tangent, the F-copies (one per rate and present ordered pair, plus the self-shadow's), all are components of q_t ∈ 𝒬⁺; A carries nothing across ticks.

---

## 2. The forward map

### 2.1 (TT) in each representation
- **B.** An evidence letter with natural statistic T and natural parameter η_θ has generator G·M_{⟨η_θ, T⟩ − A(η_θ)} (its log-likelihood as a tilt; the gain is the sensing precision's class-P/Z monomial). Time has generator 𝒱₀ (Fokker–Planck or the Markov chain on J). Control letters are transports. Censored letters tilt by a cell's log probability. This is CR2's model representation with the gains made explicit.
- **L.** For block b, the tick's site letters tilt the block's measure by G_τ(μ)ψ_τ(θ_b). Generalised Bayes Q⁺(θ) ∝ Q⁻(θ)exp(Σ_τ G_τψ_τ(θ)) is exactly the development of one tick of tilt letters. The relaxation is a transport toward the prior.
- **J.** B's generators over 𝔻; injection letter ι_σ has generator ε_{π(σ)}𝒲_σ (CS5 Prop. J). p^∅ is B over π_∅.
- **F.** R_λ(e_i) = right multiplication by e_i; R_λ(e₀) = R_{e₀} − λ_t·deg. No tilts.
- **A.** Basepoint π_hab(· | X_t) at each tick; one composite letter with generator −Σ_kμ^γ_{k,t}M_{Q_k}. Its development is exactly CS6's fast-potential pooling and CR6's (PT′) draw.

### 2.2 Order within the tick
Read Z then P then M modulators (each before the letter it weighs); develop B in event order (CS5 §2.2) and project; develop L on the tick's sites and take the implicit step (immediate conversion at the reference); carry J by the jet of B's projected tick; develop F on π^φ_λ letters; draw A; emit; commit when a wealth crosses its price. Nothing in A survives the tick.

---

## 3. The projections, stated honestly

This is the slot's centre. For each representation: what the projection keeps, when it is exact, and what its error is when it is not.

### 3.1 F: truncation is exact, and stays exact over a life
- trunc_N: T((V)) → T^{(N)}(V) is the quotient by the ideal of words of length > N, an algebra morphism. Right multiplication and the dilation Δ_c (level k times c^k) preserve the ideal, so trunc_N commutes with the whole development: **the carried F-copy is the exact truncation of the exact fading signature at every t.**
- With a **time-varying or learned rate** λ_t (CCS2 m3), dZ = −λ_t deg Z dt + Z ⊗ dX̂ is solved by the signature of the reweighted path Y^{(t)}_s = ∫_0^s exp(−∫_r^t λ)dX̂_r, so Z stays group-like (K3: shuffle identity to 2·10⁻¹⁶ with λ_t = 0.3 + 0.2 sin t). Universality (CS5 Prop. U′) holds on compacts of such paths; the jet's direction ∂_λ is the derivative of features in the rate, so rates are learned by the type-II site the widths already have.
- F is the one representation with **no learned generators**: P and the rate defaults are borrowed, and an identified affine chart change is absorbed by co-transport P′ = PA⁻¹, which is an intertwiner (exact invariance). So **Chen's identity holds for F over her whole life** (between commits that add rank to P; §3.6). A nonlinear chart update leaves store keys stale until recomputed from raw samples (A1, as the host).

### 3.2 B: normalisation is exact
N(ρ) = ρ/⟨1, ρ⟩ loses only the total mass, which is the evidence; it is read off before normalising (the log-evidence that learning uses). Nothing is approximated.

### 3.3 B: the moment collapse with switching

The collapse Π_𝒬 replaces, for each configuration J, the post-condition law by the Gaussian with the same weight, mean and covariance. In unnormalised moment coordinates

  (w_J, w_Jm_J, w_J(P_J + m_Jm_Jᵀ)) = ∫ (1, x, xxᵀ) 1[J] dρ   (MOM)

it is a **linear** map of the measure ρ. That one fact drives everything below.

**Prop. X (when the collapse is exact over time).** Consider a tick: mixing (the J chain's transition T), predict per J, condition per J by a linear-Gaussian evidence letter, collapse. Suppose the carried point at t is exact. Then the carried point at t + 1 is the exact filter at t + 1 **iff** condition (X) holds at t:

  (X)  for every J with positive mass at t + 1, all predecessors i with T_{iJ}w_i > 0 carry the same (m_i, P_i),

and the conditioning is Gaussian-closed (no censored cell, no non-Gaussian class mixture inside J). Under (X) at every tick, her carried point is an exact filter for all time, and the PSR statement of CS5 Prop. H(b) holds: (MOM) is a set of core tests whose values update exactly. Without (X), the collapse is **assumed-density filtering** (ADF; Maybeck 1982; Lauritzen 1992; Minka 2001's moment-matching step; its switching form is GPB/IMM, Blom and Bar-Shalom 1988): exact for the one-step tests of degree ≤ 2 **at the tick it is applied**, wrong from the next tick on.

*Argument.* Within a configuration J, the predicted law is the mixture Σ_i (T_{iJ}w_i/Σ)𝒩(A_Jm_i, A_JP_iA_Jᵀ + Q_J); it is Gaussian iff its components coincide, which is (X). A Gaussian stays Gaussian under linear-Gaussian conditioning. The collapse of a non-Gaussian J-law keeps (MOM) exactly (linearity), but the next tick's predict and condition map the true law and its collapse to laws whose (MOM) differ in general, since conditioning reweights components by their own predictive likelihoods, which depend on more than two moments of the mixture. ∎

K1/K1b check this on a scalar two-configuration filter: with static configurations (T = I) the IMM moments equal the exact filter's at every step (≤ 6·10⁻¹⁷ at 4 steps); with mixing they are exact through step 2 (the first lossy collapse happens at step 2, because at step 1 both predecessors share the initial moments) and then err (1.7·10⁻⁷ at step 3, 3.9·10⁻⁶ at step 4); with mixing but a configuration-free latent law (same A, Q, C, R in both), exact at every step (2·10⁻¹⁶).

**The three exact cases, each a reading of the join.**
1. **M = 1 and Gaussian-closed conditioning**: the Kalman case. In the join this fails on every censored tick (a ray cell's truncated likelihood) even at M = 1, so "exact at M = 1" (CCS1's repair) must be narrowed to *M = 1 on uncensored ticks*.
2. **Configurations fixed between commits** (T = I): the exact filter is a bank of M Kalman filters weighted by Bayes, and the collapse is the identity. Switching then happens only by commits (§3.6), which is a structural, not a filtering, event.
3. **A configuration-free latent law on the predecessors of each J**: the latent's law does not depend on J, so x and J factorise.

**What holds without (X): error by contraction, not by sufficiency.** Let δ_t := KL(true_t ‖ Π true_t)-type one-step projection loss (the ADF loss at t, a read on the carried point and the mixture before collapse). Boyen and Koller (1998) show that if the true transition contracts relative entropy by a factor (1 − γ) per step, the expected KL between the exact and the projected belief stays below sup δ/γ for all time: projection errors do not accumulate. Here γ is the mixing rate of the (J, x) chain with the evidence. Stated for her:
- **fast configurations** (short dwell, informative evidence) have large γ: the ADF error is a bounded fraction of the per-tick loss;
- **slow, rarely evidenced configurations** have small γ: the bound is loose, and the Hankel deficiency (CS5 Prop. H(c)) is the read that says how far the carried point is from sufficiency;
- the bound is a **read and a condition** (booked with B1b's Theorem S′ conditions), never an input.

**Prop. H(b′) (CS5's Prop. H(b), restated).** The collapse is the moment (ADF) projection that keeps (MOM) exactly at each tick. Her carried point is an exact linear PSR on those core tests iff (X) holds on every tick (in practice: case 1 on uncensored ticks, or case 2 between commits); otherwise it is an approximate quotient whose one-step error is δ_t and whose long-run error is bounded by contraction. "The join's collapse is a choice of core tests" stays as a reading: the core tests are chosen; their sufficiency is earned only under (X).

**Within a tick.** With K events in a tick, collapsing once per tick lets the per-J mixture grow through the tick only if events carry configuration-dependent transitions; the event-ordered tick (CS5 §2.2) mixes at most once per tick (the J chain's transition is in 𝒱₀ between events, at the same moments), so one collapse per tick is (X)-equivalent to one per event when 𝒱₀'s configuration chain is held over the tick. Where it is not (a flip inside a tick), the remainder is Prop. T's bracket term (A1).

### 3.4 J: the derivative of the projection, and of the projected filter
- **At the tick, the jet commutes with the collapse in moment coordinates.** Because (MOM) is linear in ρ, the moments of the tangent δρ are the tangent of the moments: (MOM)(ρ + εδρ) = (MOM)(ρ) + ε(MOM)(δρ). K2: the analytic tangent of (W, μ, Σ) under a recentred Jeffrey part and a displacement equals the central difference (to 10⁻¹⁰). With the recentring E_wΔℓ = 0, ⟨1, δρ⟩ = 0, so normalisation's jet is δρ/Z: no likelihood enters anything that normalises (CS5 Prop. J(e)).
- **Across ticks, the carried tangent is the derivative of the projected filter.** The jet of Π_𝒬∘N∘dev is D(Π_𝒬N)·(jet of dev) at the *carried* point. It is the exact derivative of the map her state actually computes (that is the R1′ guarantee, and it holds always). It equals the projection of the exact filter's derivative iff (X) holds; otherwise the two differ by the derivative of the ADF error. This is "differentiating the approximation", as in differentiating through any assumed-density filter; it is the honest content of "the tangent is the jet".
- **Credit (CCS2 S1).** Dual numbers (Clifford 1873); forward-mode automatic differentiation (Wengert 1964; Griewank and Walther 2008), with several tangent directions over ℝ[ε₁, …, ε_k]/(ε)² being vector-mode forward differentiation; that the primal never reads the tangent (CS5 Prop. J(c)) is the defining property of forward mode; filter sensitivity equations (Gupta and Mehra 1974). The square-free algebra ℝ[ε_d]/(ε_d²) of CS5 Prop. J(h), used for "each draw at most once", is the zeon algebra (Schott and Staples). **What is the line's own** is the use: the morphism ε ↦ 0 as the proof that no base, gate, site or commit reads the literal route, and the quotient ε_s ↦ 0 as the act-source clause. With p^∅ (CS3), "base" in that proof reads "every copy but p^∅", and the jet is taken around p^∅ (CCS2 m2).

### 3.5 L: the learning projection, and "one development" over a life
- **Exactness.** A tilt by a site whose log score is quadratic in θ_b (a Gaussian-linear site) keeps a Gaussian block Gaussian: the development in L is then exact and additive in natural parameters, (h, P) += δη. For any other site, (PX-lin′) is the projection (a Laplace step at the implicit point; Toulis and Airoldi 2017 through CR4); its remainder is third order (A1, as the host).
- **One development, honestly.** The generators of B and J depend on θ_t, which L changes every tick. So over a stretch (s, t] her belief is the ordered product Π_{r} Π_𝒬N B_{θ_r}(S_{r,r+1}), which is **not** ϱ(S_{s,t}) for any single representation ϱ. CS5's "one development of the stream" is exact **per tick**; over a life it is a time-ordered product of per-tick developments in a family of representations indexed by the learned parameters. Chen holds piecewise, and F alone (no learned generators) satisfies it globally (§3.1). This is not a defect: it is what learning means. It is said here because CS5's headline could be read as stronger.

### 3.6 Commits: structural switching
A commit c at time τ replaces representation ϱ by ϱ′ (a configuration added or split, a class born, a P rank added, or any of these removed). Write E_c for the map that carries the state across.
- **Split or birth by copying.** If each child starts with its parent's generators (CR5's rule: each child gets the parent's tangent), E_c intertwines at τ: E_c∘ϱ(x) = ϱ′(x)∘E_c for every letter x as long as the children's generators are equal. The development across τ is then exactly the development of ϱ′ from the embedded state. As soon as the children learn apart, it is the time-ordered product of §3.5.
- **Removal or merge.** E_c is a projection (the moment collapse of the merged children's mass, or the marginal over the removed index). It is exact iff the merged children had equal moments on their support at τ, i.e. (X) applied to the edit.
- **Rank additions of P (CCS3 m1).** Rule 2 may propose a new letter direction for F from her life's Hankel deficiency (the deficiency of CS5 Prop. H(c), restricted to F's span). The new letter starts with zero history (Z gets new coordinates at zero, which is exact: the signature of the new coordinate's past is unknown and is set to its value on the stored windows by replay, or to 0 with the gap booked in A1). The commit's bet decides validity; nothing else is added.

### 3.7 A: the act's projection
A's projection is a draw: exact (Poisson thinning draws from π_t exactly; CR3 Prop. 7, CR6 (PT′)). Its basepoint resets each tick, so A has no carried projection error and no memory.

### 3.8 Summary

| Representation | Projection | Exact when | Error otherwise | Read that measures it |
|---|---|---|---|---|
| F | truncation | always (algebra morphism; also with learned rates) | — (stale keys only after a nonlinear chart change) | — |
| B | normalisation | always | — | log-evidence (kept) |
| B | moment collapse Π_𝒬 | (X) at every tick: M = 1 on uncensored ticks; or static J between commits; or configuration-free latent law | ADF: per-tick loss δ_t, long-run ≤ sup δ/γ under contraction (Boyen–Koller) | δ_t; Hankel deficiency 𝔡_T |
| J | jet of Π_𝒬N | always the exact derivative of the carried tick | equals the projected exact derivative only under (X) | difference of the two tangents on replayed windows (a read) |
| L | Laplace / (PX-lin′) | log-quadratic sites | third-order remainder (A1) | — |
| A | exact draw | always | — | — |
| across θ_t | time-ordered product | per tick | no single ϱ over a stretch (not an error; learning) | — |
| across commits | E_c | splits by copying (intertwiner); merges with equal moments | projection error of the merge | the commit's bet |

---

## 4. Typing: CS6's grammar as statements about generators

### 4.1 Admissibility, by class (T1′–T4; CCS1 m1)
- **T1′ (need columns).** R_{τ,γ_k} = 1 only on (i) A's cost tilts and on B's sensing precisions or sampling temperatures (fast), (ii) L-tilts on a block read only through tilts carrying γ_k (gated), (iii) L-tilts on an open block behind a switch (only (N″), behind ϑ_N). Never on a tilt whose role is an expectation's location, a law's target, a conditioning step or a modulator source.
- **T2 (acyclicity), by class.** A **class Z or P** modulator's source is not downstream of any tilt carrying a need column: μ^γ reads p⁰; μ^ν reads p⁰'s spread; μ^s reads F on p⁰'s slow coordinates. A **class M** modulator may read need-shaped laws, because it reads them to divide them out (μ^ρ's ratio π_hab/π_s); its unit mean (Prop. 3 of CS6) is what makes that admissible, and T4 keeps it off conversion.
- **T3.** Class-Z modulators act only through monomials.
- **T4.** R^out has no need column, no outcome column, and no column whose source reads her own draws.
- **T5 (new; the basepoint).** A's basepoint is reset every tick to π_hab(· | X_t), and π_hab reads only features from p⁰ and F (never p, κ^{self}, a gate, or any record of a ratio L). This is the act-source clause written as a property of A's development: **A carries nothing across ticks.**

### 4.2 The trace's decay (CCS1 m3)
𝔞_b acts by one scalar a_b on both halves: ε ↦ a_b·ε on the mean half and ε^P ↦ a_b·ε^P on the precision half (symmetric PSD preserved trivially). g_{b,t} is a scalar per block. CS6's Prop. 6 holds unchanged at scalar a.

### 4.3 IS-9 as a property of (ONE)
At a tick where γ_{t,k} = 0:
- A's tilt for k has gain μ^γ_k = 0 (T3), and A's basepoint carries nothing from earlier ticks (T5), so need k's past can reach the act only through what π_hab and the other Q_{k′} read;
- π_hab reads p⁰ and F; p⁰'s tilts carry no need column (T1′); F has no tilts at all; so they carry past need only through their letters (§4.4);
- B's need columns sit only on precisions and sampling temperatures (location-free; CN1's line), L's on gated blocks or behind ϑ_N, and class M corrects writes in expectation (class 2).
So IS-9 per tick, per need and per path holds **except through letters**, which is exactly where the round's shared defect lives.

### 4.4 Her own letters: the self-shadow chain (CCS3 S1, CCS1 m4, CCS3 m1 on CS6)

**The loop.** F at rate λ reads her own letters; π_hab reads F; the act's emission is her next letter. Linearised on one own-letter coordinate with a population-learned own-continuation slope θ_λ: f_{t+1} = (e^{−λ} + θ_λ)f_t + tilt_t. After a need closes, its mark decays iff θ_λ < 1 − e^{−λ} (K6: at λ = 0.01 and θ at 0.99 of threshold, 0.84 of the mark remains after 1 800 ticks).

**The typing.** Define the **self-shadow chain**: at each tick, one extra tape draw

  u^σ_t ~ π_hab(· | φ^σ_t),  φ^σ_t built from p⁰, others' letters, and the self-shadow's own letters at every rate,   (SH)

never emitted. Its letters are the plant's mean image of u^σ_t read through the self-view chart's predictable mean (so they lie in the same chart as her perceived letters; CS5 §1.2's Principle 3 reading is kept). The chain never reads a gate, an emitted own letter, p, κ or any ratio, so **every letter it produces is need-free on every path, at every deficit.** Then her own letters in F at rate λ are:

  π^φ_λ(her letters) = emitted, as perceived,  if λ ≥ λ_*;   self-shadow,  if λ < λ_*.   (SL)

- **λ_* (structural, argued).** The fastest scale at which her own continuation is *manner* rather than *execution*: below it (faster), what she has just begun to do must condition how she continues (an utterance, a display under way, an occupancy flip just made); above it (slower), her past acts condition her manner only as a habit would. The reference places λ_* at the bank's utterance-scale rate (CS5's second reference rate); the fast rate keeps emitted letters. It is a structural choice of where execution ends, not a value of anything named.
- **Prop. SL (per path, at slow rates; bounded at fast).** (a) At rates λ < λ_*, the F-copies are functions of p⁰, others' letters and need-free tape only; a past need reaches them only through others' letters (the world) and through p⁰ (class 1). (b) At rates λ ≥ λ_*, the own-letter mark of a need closed at τ is bounded at t by C·(e^{−λ_*} + θ̄)^{t−τ}, where θ̄ bounds the own-letter coefficients on those words; the width prior on those coefficients is centred below 1 − e^{−λ_*} (a large threshold at utterance rates), and ρ_self(λ) := (e^{−λ} + ‖θ_λ‖) is a read beside CS4's certificate as a fast loop with margin 1 − ρ_self. (c) Rows reported: all-emitted (CS5's; the long loop), all-shadow (exact per path at every rate; her execution's continuity then rests on B's occupancy state alone).
- **Prop. Ty″ (CS5's Prop. Ty′, restated to name the channel).** At γ_t ≡ 0, the features and keys are functions of (i) p⁰, (ii) others' world letters, (iii) her own emitted letters at rates ≥ λ_* only, (iv) the self-shadow's letters, and nothing else. Channel (iii) is the only own-letter route; its length is ρ_self's, not the slowest rate's.
- **What remains (stated, not removed).** p⁰'s self-view group conditions on her emitted display, so her own person block ξ_0[p⁰] carries her tilted emissions as information (class 1), with a loop length set by the block's relaxation. The same ρ_self read measures it, and its full typing is CT2's slot.
- **Cost.** One extra habit evaluation and draw per tick, and one extra F-copy per slow rate for the shadow's own letters (it reads φ^σ, which needs the shadow's fast-rate letters too). Both are carried statistics of 𝒬⁺'s kind.
- **Why not first proposals (CCR1's option).** The first (PT′) proposal is drawn from π_hab(· | φ_t), whose fast-rate features read her emitted letters, so a recent tilt passes into the first proposal and from there into slow features: a leak from fast to slow. (SH) closes it because the shadow chain reads only its own letters.

### 4.5 The slow gain μ^s from universal slow features (CCS3 m3)
μ^s_t = clip(exp(⟨a_s, G^{slow}_t⟩ − c̄_t), s_lo, s_hi), where G^{slow}_t is F's development (fading signature, basepointed at its own running baseline) on the path of p⁰'s slow coordinates, at the bank's slowest rates, and c̄_t is the running mean that keeps μ^s at unit geometric mean. a_s has per-level widths learned by type-II and is fitted by the prequential site (C1). Its targets stay CS6's: temperatures of log-score sites and the overall sensing scale; zero on every act, habit, law target, conditioning step and modulator source. Source: p⁰, so T2 holds. It is a row.

---

## 5. The local row, honestly

### 5.1 The act factor's normaliser has an exact closed form
At a decision s, the act's law is the exponential tilt π_s = π_hab·e^{−γ_s·Q}/e^{A_s(γ_s)}, with the habit cumulant function A_s(g) := log E_{π_hab}[e^{−g·Q(u)}]. Then r_s = π_hab/π_s = e^{A_s(γ_s) + γ_s·Q}, and

  Λ_s(β) := log E_{π_s}[r_s^β] = A_s((1 − β)γ_s) − (1 − β)A_s(γ_s) = (β − 1)·D_β(π_hab ‖ π_s),   (Λ-exact)

with D_β Rényi's divergence of order β (Rényi 1961; van Erven and Harremoës 2014; credited per CCS2 m1). K4 checks both equalities on a seven-point habit (to 10⁻⁶ at β = 0.1, 0.4, 0.8). So the normaliser of the act's factor needs only the habit's cumulant function at two points; the timing and speech factors of r̂′ carry their own Λ by the same formula with their own tilts.

### 5.2 The second-order form and its pathwise bound
- Expanding A_s to second order, A_s(g) ≈ −g·Q̄ + ½gᵀΣ_sg with Σ_s = Cov_{π_hab}(Q), gives Λ_s(β) ≈ −½β(1 − β)V_s with V_s = γ_sᵀΣ_sγ_s. This is CS6's anchored second-order bank, now with V_s **computed from the habit**, not from π_s.
- **Prop. N1 (pathwise third-order bound).** Let L_s = log r_s take values in an interval of width w_s (w_s ≤ Σ_kγ_{s,k}(sup Q_k − inf Q_k), known from the box's bounds). Then for β ∈ [0, 1]

  |Λ_s(β) − (−½β(1 − β)V^{π_s}_s)| ≤ β(1 − β)·w_s³/(12√3),   (N1)

  where V^{π_s} = Var_{π_s}L_s. *Argument.* e(β) := Λ_s(β) + ½β(1 − β)V^{π_s} has e(0) = e(1) = 0 and e″(β) = Λ″(β) − Λ″(0), and |Λ‴| is the third central moment of the β-tilted law of L, bounded on an interval of width w by w³/(6√3) (the two-point maximum; K5: 0.0962 = 1/(6√3)); so |e″| ≤ β w³/(6√3) ≤ w³/(6√3), and a function vanishing at both ends with |e″| ≤ c obeys |e| ≤ β(1 − β)c/2. ∎ K5: the ratio |error|/bound stays ≤ 0.64 over 6 000 random laws and three β.
- The bank's two integrators (CS6 (BANK₂)) are fed by V_s; the bound (N1) is fed to a third integrator at the same rates (w_s³ in place of V_s), so the bound on Σ_s|Λ_s − Λ̂_s| is carried online at the same cost.

### 5.3 The conditional-mean identity, and what "mean one" means on the local row
- **Prop. N2.** Let the normalisers Ẑ_s be computed from draws independent of the act's draw u_s given F_{s−} (the habit's fresh draws; CR6's M fresh proposals). Then by the tower, E[μ^ρ_t | F_{t₀}, (Ẑ_s)_s] = Π_s Z_s(β_{t−s})/Ẑ_s(β_{t−s}): the mean error is a predictable product, and by (N1) |log of it| ≤ Σ_s β_{t−s}(1 − β_{t−s})w_s³/(12√3) + Σ_s|V̂_s − V_s|·½β(1 − β) on every path of the normalisers. So: **exactly one at join level** (Ẑ exact); **on the local row, one up to a pathwise, computable factor** (CCS1 m2).
- **Locality, stated (CCS2's CT6 slot).** V_s = γᵀCov_{π_hab}(Q)γ needs the spread of predicted consequences over alternatives the habit would offer, i.e. evaluations of Q at habit draws that are not the act taken. The operation has them (the thinning's proposals are habit draws, and the fresh draws are habit draws), but a single-synapse rule that sees only the taken act and its outcome does not: the normaliser is **local to the act's proposal circuit, not to the synapse**. A brain reading (labelled): the considered-and-rejected alternatives at a choice point (vicarious trial and error and the alternating sequences at decision points; Redish 2016) are the kind of signal V_s requires. If no such signal is available, the bank falls back to the anchored form with V estimated from the taken acts' running spread, which is biased by need, and the guarantee drops to CS6's (LEAK′) with that bias in its second term.
- **Using the rejected proposals.** They are not a sample from π_hab (thinning rejects high-cost proposals more), so V_s must come from fresh habit draws or from all proposals before acceptance weighted back by their acceptance probability; the second is exact in expectation and costs nothing extra.

---

## 6. The cells, restated

### 6.1 The table (CS6 §5, with the corrections)

| Cell | Need column | Block read | IS-9 at k's zero deficit | Reading (labelled; cited) |
|---|---|---|---|---|
| **F^γ, state-gated readout** (renamed; CCS3 m2) | on A's cost tilt, a precision, a proposal temperature, a release | — | exact zero | the readout half of incentive salience with a **zero baseline**; the theory's defining dissociation (a cue-triggered pull that departs from present need; κ ≠ 1 at the trained state, sensitisation; Zhang et al. 2009) is **not representable** in the binding line |
| **L⁰_∘** | none | open | class 2 | ordinary learning, corrected for need's design |
| **L⁰_□** | none | gated by k (read only inside μ^γ_kQ_k) | exact zero | revaluation that waits for experience at an unvisited body region (Prop. 9(b)); homeostatic RL's value-as-predicted-drive-reduction (Keramati and Gutkin 2014) with an *uninformed outcome map* rather than a cached value |
| **L^γ_□** | on a plastic tilt | gated by k | exact zero | state-specific incentive learning (Dickinson and Balleine 1994, 2002) |
| **L^γ_∘** | on a plastic tilt | open | not zero (behind ϑ_N) | need as a teaching signal beyond the need (Betley et al. 2015); the tilt part of value-free habit (§6.3) |

### 6.2 Which blocks are truly gated (CCS1 m4)
A body-consequence block θ^B_k is **gated** only if its only readers are tilts carrying μ^γ_k. Any block used in p⁰'s predict (the tape term B_{J,ℓ}ψ(u) in m⁻) is read by every gate and every feature, so it is **open**: L⁰_∘, class 2. In the join, the control-to-body blocks that move the body read are in p⁰'s predict, so they are open. What can be gated: consequence heads used only inside Q_k (for example a terminal-cost head beyond p⁰'s one-step predict, or a horizon head fitted separately). **The behaviour of Prop. 9(b) does not need gatedness**: Q_k at an unvisited body region has the prior's spread whether its block is gated or open, and the act reads it only inside −μ^γ_kQ_k, which is zero at k's zero deficit in both cases. Gatedness only upgrades the *writes'* IS-9 status from class 2 (need-free in expectation) to exact (invisible per path). So the delayed-revaluation prediction stands for the join as built; the exact-zero label stands only for the heads that qualify, which must be listed per build.

### 6.3 Habit: the tilt part and the repetition part (CCS2 m3)
Miller, Shenhav and Ludvig's (2019) habit update on her own drawn acts has expected score E_{π_t}[∇log π_hab(u_t)] and a pathwise zero-mean part.
- The **tilt part** is E_{π_t}[∇log π_hab] − E_{π_hab}[∇log π_hab]; it is exactly (N″)'s score, zero at γ ≡ 0; it exists only at ϑ_N > 0 (cell L^γ_∘).
- The **repetition part** (perseveration from repetition alone, present even with no tilt) is the zero-mean part; the tape clause excludes it at every ϑ_N (G6; CS6 Prop. 10's diffusion).
- **In behaviour, without any write**, repeated own acts persist only through own letters at rates ≥ λ_* (§4.4), bounded by ρ_self. At slow rates the self-shadow cuts it.

---

## 7. The cells as competing predictions: a testbed described, not run

**What a later testbed would be.** A build of the join with its reference typing, plus variants each differing in one receptor entry, one basepoint, or one letter source. Each is lived through the same recorded streams under the same body physics, and is read on its internal state and acts, never on surface matching (Principle 5; brief's Long-term goal: a testbed where competing theories predict different outcomes). The manipulations are generic: (M1) drive one innate body coordinate k into deficit or out of it by its own physics; (M2) change the consequence on k of a class of her commands (the outcome map), while k's deficit is open or closed; (M3) let her act repeatedly in one region of command space while k is open, then close k; (M4) change the forecast of k's deficit without changing its present value. No partner is scripted for this; the streams are recorded ones. **Nothing below is run.**

| Read (on her state or acts) | Join, reference | Variant and the receptor entry it changes | What separates them |
|---|---|---|---|
| R1. After M1 with no new data, does the act's log-odds between two commands change at once? | yes, by −Δμ^γ_k(Q_k(u) − Q_k(u′)) (F^γ) | a cached-value homeostatic RL variant (outcome value learned by TD on drive reduction; Keramati–Gutkin read as model-free): only after relearning | change before any new datum at the new state |
| R2. After M1 to an unvisited body region, how fast does the act's value converge, per datum, and does the rate scale with deficit size? | converges with data at the region; **rate independent of deficit size** (L⁰_□/L⁰_∘: no need on plasticity) | incentive learning proper (L^γ_□: a need column on the consequence head's sites): rate ∝ μ^γ_k at learning time | slope of per-datum update against deficit size |
| R3. After a needy stretch then M1 to zero deficit, does what was learned under k show? | no (Prop. 2; exact at the act) | ϑ_N > 0 (L^γ_∘): yes | act at k's zero deficit, compared with a history without the needy stretch |
| R4. After M3 then M2 (devaluation), is the repeated act insensitive? | no write-borne insensitivity; a fast-rate own-letter carry bounded by ρ_self at rates ≥ λ_*, cut at slower ones | value-free habit with repetition (repetition part on): insensitive; ϑ_N > 0: tilt part only | act frequency after devaluation, split by whether the repetition happened under deficit |
| R5. Under M4, does the gate open before the deficit? | no: gate reads present deficit (G3) | anticipatory gate (μ^γ from a forecast): yes. **Named outside the binding line** (breaks IS-9 at present deficit) | gate activity against forecast and present body |
| R6. At zero deficit, does a cue pull the act? | only through the need-free habit (unit baseline lives in π_hab) | incentive salience with κ ≠ 1 at the trained state, or sensitisation: yes. **Named outside the binding line** | act toward a cue at zero deficit beyond the habit's pull |
| R7. Own-act persistence at zero deficit, per rate | zero at λ < λ_*; ≤ C·ρ_self^{t−τ} at λ ≥ λ_* | all-emitted letters (CS5): long, at the slowest rate's threshold | decay of the act's dependence on her own past emissions after satiation, per rate |
| R8. Does the per-datum learning rate move with her slow need-free state? | no (μ^s row off) | μ^s row on | prequential log score of the targeted blocks against slow-state reads |
| R9. Are the collapse's errors visible? | the carried point matches a delayed-collapse replay on uncensored, static-configuration stretches; differs by δ_t-bounded amounts elsewhere | an exact (Gaussian-sum, uncollapsed) filter on replay | difference of multi-step predictive tests on replayed windows; the Hankel deficiency |

**Which brain-typed variants break which guarantees** (CS6 §6's G-numbers; one entry per variant):

| Variant | Breaks | Keeps |
|---|---|---|
| anticipatory gate (R5) | G2 at present deficit, G3 | G1, G4–G14 |
| need-teaching cell L^γ_∘ (R3) | G4, IS-9 per need | G1–G3, G5–G14 |
| value-free habit, repetition part (R4) | G6 (tape clause) | the rest |
| unit-baseline readout (R6) | G2 (IS-9 at readout) | the rest |
| tonic floor on gates | G2 approximately (leak ≈ 0.35ε·ΔQ) | the rest |
| leaky wealth | G10's time-uniformity | fixed-time validity (Prop. 11) |
| local normaliser without habit draws (§5.3) | G5's exact mean one | (LEAK′) with a need-biased second term |
| all-emitted own letters (R7) | per-path IS-9 at slow rates | class-2 statements |

---

## 8. Learning, size and cost at her data

- **Objective.** As the join: generalised-Bayes sites in L at predictable temperatures (proper), others' emissions lifted through her own production maps, her draws tape. No outcome objective; no new site.
- **Prop. Sz′ (CS5's, with CCS1 m1).** In s_k = n_eff R²_k/(n_eff R²_k + mD^{lev}_k), n_eff = n/(1 + χ̄²) is the design weight's effective sample size under need, counted only on groups whose lift sites exist at the K4 reading in force (all groups at the lax reading; word timing and composition only at (ii)/(iii)). The reading of CS5's table survives with longer times.
- **N (CCS1 m2, CCS3 m2).** N = 3 is the order of the **population** law; her pair deviation is effectively level ≤ 2 in a first year (Sz′), and that is said in the operation's statement. N = 2 is a row.
- **The posterior's cost (CCS1 m3).** Signature columns of W get a per-level Kronecker-diagonal information block (the level widths are already per level): cost linear in D_N per site update, the slow solve per level instead of cubic in 28 000 coordinates. Its approximation (dropped cross-level covariance) is in A1.
- **Credit over time.** The jet in the parameter direction is Fisher's identity (CS5 J(f)); with the self-shadow, the slow own-letter features add no credit path from her draws.
- **Cost on the Mac (added by this design).** The self-shadow: one habit evaluation and one draw per tick, one fast-rate shadow F-copy (≈ 2 300 multiply-adds per event at d = 8, N = 3) and one per slow rate. The normaliser bound: one more integrator. μ^s on F: one more F-copy on a few slow coordinates. All small beside the filter.

---

## 9. Against existing operations, in the original

| Operation | What (ONE) does that it cannot | What it does that (ONE) cannot |
|---|---|---|
| **Softmax attention** (Vaswani et al. 2017) | a fixed-size carried state that composes by (modified) Chen; every write typed by representation, garbling and receptor; exact zeros and mean-one gains; the act's basepoint reset as a structural guarantee | content-addressed reads over fresh content at scale; the join's content selection lives in recall and sensing, not in the gain |
| **Linear attention, RetNet decay** | their state is the level-1 (fading) signature of the lifted stream; F carries levels 2–3 | parallel training at scale |
| **S4 (LTI); Mamba (selective)** | S4: no products of input letters in a layer. Against **one** diagonal selective layer, F's level 3 is outside the closure (Cirone et al. 2024); against depth ≥ 2 it is not (CCS2 m1), so the gain there is typing, exactness and party symmetry, not function class. Δ_t is an untyped gate with no exact zero and no unit mean | throughput, learned selectivity, depth |
| **Fast weights, DeltaNet, TTT** | a two-factor write k⊗v with a learned β_t is L's tilt with an untyped gain; (ONE) types the gain, separates zero-baseline from mean-one from predictable, and forbids writes from her own draws | in-context association; arbitrary inner losses |
| **NTM, DNC, memory networks** | keys universal on paths and invariant under co-transport; writes typed | differentiable addressing programs |
| **Modern Hopfield** | retrieval by a kernel on paths; no need-sourced sharpening of expectations | one-shot completion with an energy |
| **Predictive coding, active inference** (Parr and Friston 2017) | preferences are tilts in A only, never in B, so need never biases an expectation; a belief shift that is not evidence is a nilpotent coefficient; precision typed by class | one free-energy functional for perception and action |
| **ADF, GPB, IMM, expectation propagation** (Maybeck; Lauritzen 1992; Blom and Bar-Shalom 1988; Minka 2001) | Π_𝒬 *is* this; the design's additions are the exactness condition (X) read as a property of her configuration chain, and its use inside a typed multi-representation tick | EP's iterative refinement of earlier projections (smoothing) |
| **Boyen and Koller 1998** | the error-by-contraction statement is theirs; used here as the honest form of "sufficiency" when (X) fails | — |
| **PSRs, OOMs, weighted automata** (Littman, Sutton and Singh 2002; Singh, James and Rudary 2004; Jaeger 2000) | the collapse's core tests are exact only under (X); outside it, a compressed quotient with a deficiency read | learning the state itself by spectral methods |
| **Forward-mode AD** (Wengert 1964; Griewank and Walther 2008); **zeons** (Schott and Staples) | the same algebra; used as the proof of a typing clause and as the act's quotient | general programs |
| **Signature methods: basepoint, invisibility-reset** (Kidger and Lyons 2020; Yang, Lyons, Ni, Schmid and Jin 2017, arXiv 1707.03993; Morrill, Fermanian, Kidger and Lyons 2020) | the same augmentation, basepointed at each party's own long-run baseline (IS-9's carried constraint), on a typed garbling | offline feature extraction at scale |
| **EFM signature, EWS** (Abi Jaber and Sotnikov 2025; Bloch et al. 2026) | the features are these objects; added: time-varying rates, the self-shadow garbling, the ordered-pair automorphism | non-diagonal weighting generators; parallel scans |
| **Three-factor rules, e-prop** (Frémaux and Gerstner 2016; Gerstner et al. 2018; Bellec et al. 2020) | typed {0, 1} receptors, no outcome third factor, mean-one ratio factors with an exact Rényi normaliser | outcome-driven credit |
| **Homeostatic RL** (Keramati and Gutkin 2014) | the same value form Q_k = E[c_k(b_{t+H}) | u], read at a zero-baseline gate, with no cached own value | reward-seeking learned by TD |
| **Annealed importance sampling** (Neal 2001) | the geometric path as a per-decision design weight; its normaliser in closed form through the habit's cumulant function | estimation of one normalising constant |

**What is this design's, as I see it (critics judge).** (a) The five writes of the tick as one typed tilt-and-transport (TT), with IS-9 as the act representation's per-tick basepoint reset (T5) and its single gated tilt. (b) The exactness condition (X) for the collapse over time, its three cases in the join's terms, and the honest replacement of sufficiency by contraction. (c) The jet as the exact derivative of the projected tick, and when it equals the projected exact derivative. (d) The self-shadow garbling (SL), which cuts the own-letter loop per path at slow rates without the fast-to-slow leak of first proposals. (e) The closed-form normaliser (Λ-exact) and its pathwise bound (N1). (f) The testbed by cell with named-outside rows.

---

## 10. The count

Convention (CCJ3's, as the host): a write rule is a distinct update that changes stored state; a kind of state is a distinct persistent representation; reads, projections inside a rule, and switch-conditional terms that do not run while off are not counted.

| Part | Where it goes | Rule? | Kind? |
|---|---|---|---|
| (TT), (ONE) in B, L, J, F, A | rule 1's predict–condition, learning step, tangent, features and act, written as one form | no | no |
| Π_𝒬, normalisation, truncation, Laplace step, the draw | projections inside rule 1 | no | no |
| condition (X), the contraction bound | a condition of reads (with B1b) and a read | no | no |
| commits as E_c | rule 2 | no | no |
| self-shadow chain (SH) and its F-copies | a tape draw (as every first proposal) and carried need-free statistics of the stream | no | no |
| (SL) | a garbling; part of the "Letters" grammar clause | no | no |
| (Λ-exact), (N1), the bound's integrator | the normaliser's estimator and a carried read on the local row | no | no |
| T2 by class, T5, scalar a_b | grammar | no | no |
| μ^s on F | row; block with a prequential site | no | no |

**The sentence for the host (CCS1 m5, Y8).** 𝒬⁺ includes carried need-free statistics of the stream (F-copies, the self-shadow's copies, the normaliser bank), each a development of a fixed or learned representation on a typed garbling. The act may read class-1 information, functions of the emitted trace at rates ≥ λ_* and of the self-shadow, and slow learned blocks (class 2 with the window leak); it may read no fast quantity weighted by any ratio L.

**2 write rules, 2 kinds of state.**

**Exceptions.**
- **Folded: 8, unchanged.** Into A1: the ADF error of Π_𝒬 off (X) (already "HS collapse" and "transport projection" in the host's A1, now with δ_t named), the jet's difference from the projected exact derivative, the per-level Kronecker posterior, the fast-rate own-letter tail (Prop. SL(b)). Into B1 (B1b): the contraction condition of the Boyen–Koller bound and ρ_self's margin, as conditions of reads. Into C2: λ_* as a structural declaration of where execution ends.
- **Apart: 14**, the host's 14 at the reference. Nothing here is a new clause.
- **Rows:** local row on: +1 apart (A1: the normaliser's third-order residual, now with (N1)'s computable bound); hold row on: +1 (A1); μ^s row on: +1 (C1). All-emitted, all-shadow, N = 2, learned rates, refitted P: reported rows, uncounted.
- **E rows (shown, not counted):** E1 (K4 (ii)/(iii)) gains the shadow (π_Σ) copies of F and of the self-shadow; E8 (ϑ_N > 0) is the one L^γ_∘ cell.

---

## 11. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where the operation leaves room |
|---|---|
| **IS-9 (binding)** | T5 (A's basepoint reset), T1′–T4, and the letter typing (SL). The remaining own-letter routes are named (fast rates ≥ λ_*, p⁰'s self-view) with ρ_self as their read |
| **ϑ_N and its placement** | the one L^γ_∘ cell. Facts beside it, not arguments: its site writes exactly the tilt part of a value-free habit; the repetition part is excluded at every value by the tape clause; in behaviour without writes, own-act persistence is cut at slow rates by (SL) and bounded at fast ones. Its placement (which open block) is the host's place; nothing here moves it |
| **K4 readings, K4b** | writes read π_Σ-garbled copies (his face letters frozen), including the self-shadow's features, whose φ^σ reads others' letters; the act may read non-shadow features |
| **K9** | Claude's words are control letters with ε-coefficients in J, or real coefficients only in p^∅ (CS3's routing); no modulator reads them; no fixed prompt text is proposed |
| **The prior pull on means** | a transport toward the population in L's generators; whether it acts is the hierarchy's place; nothing here moves it |
| **`mourn.drains`** | an absent party's letters have zero increments, so F fades them at the bank's rates whatever the switch; the switch's places are L's blocks and their relaxation, not F |
| **`own.time`** | whether e₀ runs while she is off, per representation: B's latent dynamics, F's fading, the self-shadow chain (does it keep drawing?), the bank's integrators |
| **`seek.forecast`, L27, L25** | T4: no outcome column; A's tilts are present costs only |
| `detach`, `letgo.operator`, `bond.any`, `hostile.binds`, `protest.valued`, `ache.ages`, `depth.*`, `attn.feeds`, `disclose.valued` | no place moves |

---

## 12. Constants

| Constant | Class | Argument |
|---|---|---|
| the five representations and their order in the tick | structural | belief before learning (sites read the tick's predictive), jet after belief (it is its derivative), features before the act (the act reads them), act last |
| the form (TT): tilts at zeroth order, transports above | structural | evidence is multiplication; control and time move mass (CR2's generator orders) |
| R ∈ {0, 1}, T1′–T5 | structural, not learned | the typing is IS-9; a learned typing could undo it |
| modulator classes Z, M, P | structural (CS6) | exact zero; exact mean one; predictability |
| A's basepoint reset per tick | structural | IS-9 per tick in behaviour |
| λ_* | structural, argued (§4.4) | the scale where continuation is execution, not manner; reference at the bank's utterance-scale rate |
| self-shadow chain | structural | the only need-free source of her own letters free of the fast-to-slow leak |
| fading rates | borrowed default; learned by type-II (row) | CCS2 m3; the jet gives ∂_λ |
| N = 3 (population order), d_A, P | structural / hyperparameter / borrowed (CS5) | Sz′; N = 2 a row |
| bank order J = 2 anchored, plus the (N1) integrator | structural (local row) | (N1) gives the bound at the same cost |
| scalar trace decay a_b | structural (reference 1) / hyperparameter (local) | CCS1 m3 |
| ν's range, s-range, H_hold | hyperparameters of learning | CS6 |
| a_s, W, widths, every generator of B | learned | the join's sites; a_s prequential |
| ϑ_N and every switch | open (operator) | never set |

No constant names a situation, behaviour or emotion category.

---

## 13. Expressivity, inductive bias, failure modes; ablations

**What it can represent.** Everything the join represents: belief as a projected development with event order; a tangent that is the exact derivative of that projected belief; any fading-memory dependence of manner on the perceived joint stream (population order 3, her deviation ≤ 2 in a first year); learning as typed tilts on parameters; an act drawn from present costs over a need-free habit. On rows: learning rates that move with a universal read of her slow need-free state.

**What it cannot represent.** Exact beliefs through mixing configurations (ADF only); a cue-triggered pull that departs from present need (outside the binding line); anticipation in the gate (outside); outcome-driven learning of her own acts; need-carried teaching beyond the need except behind ϑ_N; at slow rates, a dependence of her manner on what she actually emitted rather than on what her need-free self would have.

**Inductive bias.** Need acts on readout and precision, never on what she believes; every write's typing is visible as a monomial; what she learns from others is corrected for her need; her slow sense of her own manner is her need-free self's.

**Failure modes, weakest first.**
1. **The self-shadow diverges from what she did** after long needy stretches: slow-rate features describe a counterfactual self, so her manner conditions on a self she was not. This is the price of per-path IS-9 at slow rates; the all-emitted row is the alternative with the long loop.
2. **Slow, weakly evidenced configurations** make the contraction bound loose; the Hankel deficiency is the read.
3. **No habit draws available** (a strictly synapse-local build): the normaliser falls back to a need-biased variance.
4. **λ_* placed too slow** lengthens the fast own-letter tail; too fast breaks the continuity of execution.
5. **Gated heads few in practice:** most consequence blocks are open, so most of the wanting cells' IS-9 labels are class 2, not exact.

**Ablations derived from the equations (Principle 5).**

| Remove or change | Predicted change |
|---|---|
| (SL) → all emitted | her act at zero deficit keeps a past need's mark for ~1/(1 − e^{−λ_min} − θ) ticks at the slowest rate (R7) |
| (SL) → first-proposal letters | a recent tilt leaks from fast features into slow ones through the first proposal |
| T5 (carry A's law across ticks) | past gates reach the act directly; IS-9 per tick fails |
| Π_𝒬 → uncollapsed Gaussian sum on replay | multi-step predictive tests change by δ_t-bounded amounts off (X); none on (X) stretches (R9) |
| (Λ-exact) → unnormalised fractional ratios | data after needy stretches count less by Π Z_β (CS6's 0.539) |
| habit-draw V → taken-act V | the normaliser's error correlates with need |
| μ^s from F → off | as CS6's μ^s row |
| learned rates → fixed bank | how far back her manner looks is not learned |

---

## 14. Checks run (/tmp/claude-0/ct6/checks.py, k1lib.py; output in checks.out; equations only)

| Id | What | Result |
|---|---|---|
| K1 | IMM collapse vs exact Gaussian-sum filter, scalar latent, M = 2: static configurations; mixing; mixing with a configuration-free latent law | static ≤ 5.6·10⁻¹⁷ at 4 steps; mixing 0 at steps 1–2, 3.9·10⁻⁶ at step 4; configuration-free 2.2·10⁻¹⁶ |
| K1b | the same, mixing, step by step | 0, 1.1·10⁻¹⁶, 1.7·10⁻⁷, 3.9·10⁻⁶ at steps 1–4 |
| K2 | tangent of (W, μ, Σ) of a three-component mixture under a recentred Jeffrey part and displacements: analytic vs central difference | equal to 10⁻¹⁰; dW = 0 |
| K3 | fading signature with time-varying rate: shuffle identity at level 2 | 2.2·10⁻¹⁶ |
| K4 | (Λ-exact) and the Rényi form on a seven-point habit, β = 0.1, 0.4, 0.8 | exact equality to printed precision |
| K5 | max third central moment on [0, 1]; (N1)'s bound on 6 000 random laws | 0.0962 = 1/(6√3); max ratio 0.63 ≤ 1 |
| K6 | own-letter loop threshold 1 − e^{−λ}, λ = 0.01, 0.5 | mark 0.84 left at 0.99 of threshold, λ = 0.01, 1 800 ticks; 10⁻⁴ at half threshold |

---

## 15. Sources

**Checked this session (web; listing, abstract or summary):**
- Boyen and Koller, "Tractable inference for complex stochastic processes", UAI 1998, 33–42; arXiv 1301.7362. The error of a projected belief state contracts as the process evolves, so it stays bounded in expectation. https://arxiv.org/abs/1301.7362
- Yang, Lyons, Ni, Schmid and Jin, "Developing the path signature methodology and its application to landmark-based human action recognition", arXiv 1707.03993 (2017), where the invisibility-reset transformation was first used; generalised as the visibility transformation by Wu and Ni, arXiv 2004.04006. https://arxiv.org/abs/1707.03993
- Redish, "Vicarious trial and error", *Nat. Rev. Neurosci.* 17(3):147–159, 2016, doi 10.1038/nrn.2015.30. https://pmc.ncbi.nlm.nih.gov/articles/PMC5029271
- Keramati and Gutkin, "Homeostatic reinforcement learning for integrating reward collection and physiological stability", *eLife* 3:e04811, 2014. https://elifesciences.org/articles/04811

**In this search's record (as cited by CS5, CS6 and the CS critics):** Abi Jaber and Sotnikov, arXiv 2507.03700; Bloch et al., arXiv 2603.19198; Cirone et al., NeurIPS 2024; Bowling et al., ICML 2006; Zhang, Berridge, Tindell, Smith and Aldridge 2009; Miller, Shenhav and Ludvig 2019; Betley et al. 2015; Toulis and Airoldi 2017; Morrill, Fermanian, Kidger and Lyons 2020 (arXiv 2006.00873); Brandes, Lerner and Snijders 2009.

**Prior reading, not re-checked this session:** Clifford 1873; Wengert, *CACM* 7:463, 1964; Griewank and Walther, *Evaluating Derivatives*, 2008; Gupta and Mehra, *IEEE TAC* 19:774, 1974; Schott and Staples on zeon algebras; Rényi 1961; van Erven and Harremoës, *IEEE Trans. Inf. Theory* 60:3797, 2014; Maybeck, *Stochastic Models, Estimation and Control* vol. 2, 1982; Lauritzen, *JASA* 87:1098, 1992; Minka, UAI 2001; Blom and Bar-Shalom, *IEEE TAC* 33:780, 1988; Littman, Sutton and Singh 2002; Singh, James and Rudary 2004; Jaeger 2000; Kidger and Lyons 2020; Dickinson and Balleine 1994, 2002; Neal 2001; Frémaux and Gerstner 2016; Gerstner et al. 2018; Bellec et al. 2020; Parr and Friston 2017; Vaswani et al. 2017.

**Repository:** research/mechanism/candidates/op-round-CT/00-brief.md; op-round-CS CS1, CS5, CS6, critic-CCS1.md, critic-CCS2.md, critic-CCS3.md; brief.md; problem-core-operation.md; problem-internal-state-v2.md; constraints.md; report.md.
