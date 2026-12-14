# CQ6: Slow scales completed. One averaging projection 𝒜 of the join's tick returns, at each spectral gap, the slow law with its Jacobian factored as a gain times one **loop pencil** (the information each learner's sites restore with, against the feedback its data receive from every learner, itself included). The pencil classifies every slow direction once, exhaustively by construction: contracting, unstable, uninformed (data-free, gauge per observation, averaged-only symmetry) or **co-referential** (a strongly connected cycle of learners with unit loop gain, of which her own draws are the length-one case and the drift she and he share is the length-two case). On a co-referential direction the pair either diffuses at the harmonic rate of its learners or, if anything outside the cycle pushes along it, ramps to the clip. Stability of the satiated pair becomes gain-free conditions on the pencil. Bounds on what an outside change can leave are stated per basin (quasi-stationary laws, restricted mixing, exit exponents) and in three metrics the tick can feel: Wasserstein on the text encoder's image for Claude's words, Hilbert's projective metric for the Bayes steps, and the Fisher metric of her satiated act law for the mark. Need at the slow scale sets clocks and temperature, never targets. Writes only through rule 1's predict iterated across silence. 2 write rules, 2 kinds of state, 8 exceptions at the reference rows

Designer CQ6, round CQ (deepening; full pace), 2026-12-14. Slot (00-brief.md, CQ6 row): *slow scales completed. The fourth neutral direction (the drift she and he share once each learns manner from the other); per-basin bounds; what an upgrade of Claude can leave on her, in a metric that can see it (not total variation between model outputs); credit for the known results.* Deepens CP6.

**Read.** Round CQ's 00-brief.md (binding); problem-core-operation.md; brief.md (Goal, Long-term goal with S4–S6, Principles 1–10); problem-internal-state-v2.md (IS-9's carried constraints and the operator decisions on learning and hand-set values); constraints.md §1–3 with the 2026-12-01 annotations (K4, K4b, K9, K10, K11, K13); report.md (the summary after round CP, Report 92, the open-questions list with the round CO and CP context notes). Round CP: CP6 in full (my parent); CP1 §§0–6 (the host: grammar, rule 1, rule 2, reads, Theorem S′, Prop. H, the count); CP5 §§0–3 (the self slot, (LIFT), (DW), M1–M6, L1, L2); critic-CCP1.md §§1–2 (Y1–Y12), 8–9, 11; critic-CCP2.md §§1, 7–8, 10; critic-CCP3.md §§1, 6–11, 14.

**Primary sources checked this session (bibliographic record and abstract).** Rudolf and Schweizer, "Perturbation theory for Markov chains via Wasserstein distance", *Bernoulli* 24(4A) (2018) 2610–2639, arXiv:1503.04123. Hawkins, Franke, Frank, Goldberg, Smith, Griffiths and Goodman, "From partners to populations: a hierarchical Bayesian account of coordination and convention", *Psychological Review* 130(4) (2023; online 2022) 977–1016, arXiv:2104.05857. Xiao, Boyd and Kim, "Distributed average consensus with least-mean-square deviation", *J. Parallel Distrib. Comput.* 67(1) (2007) 33–46. Other sources are prior reading, marked so in §16.

**No validation was run.** No simulation of her, no partner, no gate, no benchmark. Eight equation checks (C1–C7, C6b; §15) are in /tmp/claude-0/cq6/checks.py with output in checks.out. Each evaluates one identity or bound on fixed or random matrices. None models her.

**Independence.** I read no other round-CQ design.

---

## 0. The operation in one paragraph

**The host** is the join as round CP's critics placed it: her state X_t = (q_t, 𝒮_t), one point of the carried family 𝒬⁺ (living, need-free and, under K4 (ii)/(iii), shadow fast filters; the conditioning level; blocks, among them the party law Λ whose self slot is her manner, CP5) plus the store; rule 1, the tick; rule 2, the priced commit. **I change nothing in the tick or the commit.**

**The operation.** Fix an observation law 𝕎 (the model law 𝕎^q, her own closed-loop predictive; or the record law 𝕎^∘ of her lived record). The tick is then a Markov kernel K on z = (X, w). 𝒜 is one map from a kernel and a gap level ℓ to the slow law at that level:

  𝒜(K, ℓ) = ( R_ℓ, μ_y, μ̄_y, H̄, J̄, Σ̄, {𝔅_D} ),
  H̄(y) = μ_y h_y,
  J̄(y) = Ĝ(y)·(𝒦(y) − I)  on the informed subspace,  𝒦 := F⁺C,   (LP)
  Σ̄(y) = μ_y ⊗ P_y[DDᵀ],  D := H − H̄ − χ_y(x) + χ_y(x′),
  𝔅_D = (ν_D, λ_D, ϱ_D, ΔW_D) per basin D of (E),

with (E) dY = H̄ ds + ε^{½}Σ̄^{½}dW the effective slow law (CP6, unchanged), and:
- **F** = blockdiag(F_b), F_b := −μ_y[∂_{θ_b}g_b], the **restoring information** of block b's sites (its averaged negative score Jacobian at fixed data law);
- **C** = [C_{ba}], C_{ba} := μ_y[(∂_{θ_a}P_y)χ_b] + μ_y[∂_{θ_a}g_b]_{a≠b}, the **feedback** of block a's parameters on block b's averaged score, through the data law (the loop term of CP6's Prop. J, now split per pair of blocks);
- **Ĝ** = diag(hq_b Ī_b⁻¹F_b), the per-block gain (= hq_b·I at a well-specified point, where Ī_b = F_b);
- **𝒦 = F⁺C**, the **loop operator**: in the coordinates where each learner restores with −I, how much each learner's averaged score is pushed by each learner;
- 𝔅_D: for each metastable basin D, the quasi-stationary law ν_D of the tick killed on leaving D, its exit rate λ_D, the restricted chain's contraction ϱ_D in a Wasserstein metric, and the exit exponent ΔW_D.

The pair (F, C) is the **loop pencil**. Every statement in this design is a statement about it.

**The one write: the coarse tick.** Across n observation-free ticks, X_{t+n} = Predict^n(X_t) in closed form with the off-time clock ι_off at `own.time`'s place; its limit is the barycenter μ̄(R X_t) (CP6 P1, unchanged). Every other output of 𝒜 is a read.

**What is new beyond CP6, in substance:**
1. **(LP) and the classification theorem (§3).** The slow Jacobian factors through one pencil. A slow direction is neutral iff Cv = Fv; it is *uninformed* if Fv = 0 and *co-referential* if Fv ≠ 0. By the condensation of the site graph into strongly connected components, every co-referential direction lives on one cycle of learners with unit loop gain. Her learning from her own draws (CP6's N1) is the length-one cycle with C_bb = F_b identically; the shared drift of the pair (the critics' N4) is a cycle of length ≥ 2. The list is exhaustive because it is a case split of one equation, not an enumeration of examples, which is what failed in CP6.
2. **Settled against secular (§3.3).** At a unit loop gain the Fredholm alternative splits the direction: if nothing outside the cycle pushes along its left Perron vector, the pair carries a neutral, diffusing convention; otherwise there is no rest point and the convention **ramps** at a computable rate until the saturating link or the clip stops it. CP5's L2(a) ("drifts with variance") holds only in the first case. The upgrade's mark on such a direction is then a trend, not a displacement.
3. **The pair's shared drift in closed form (§4):** the convention coordinate, its diffusion (both learners' noise, weighted by the left Perron vector; the slower learner anchors, at the harmonic rate), its ramp, its amplification near unit gain, and three gain-free stability conditions that correct CP5's L1.
4. **Per-basin bounds (§6.3)** with quasi-stationary laws and the restricted chain's contraction, which stay of order one where CP6's global bound grew like the inverse exit probability (check C6b: 0.011 against 0.9, 9, 90).
5. **Three metrics the tick can feel (§6):** W₁ on the encoder's image for Claude's words (vacuous only if the new model's words mean different things, not if they are different strings); Hilbert's projective metric for the configuration weights; the Fisher metric of her satiated act law for what is left on her.
6. **Need at the slow scale sets clocks and temperature, never targets (§5)**, and the second-order leak that follows (heated noise can move her between basins), with its bound and its place beside ϑ_N.

**Count: 2 write rules, 2 kinds of state, 8 exceptions at the reference rows.** Nothing is stored; nothing is added to the tick.

---

## 0.1 Objection ledger: every objection the three CP critics raised against CP6

| Critic | Objection | Answer or repair | Where |
|---|---|---|---|
| CCP1 S1; CCP2 S2 | "Exactly three sources" is false: a fourth neutral kind (performative-neutral / co-referential) exists once CP5 is in the join | **Repaired at the root.** The classification is now a case split of J̄v = 0 through the loop pencil, with cycles found by the site graph's condensation. N1 and N4 are one class (co-referential) at cycle lengths 1 and ≥ 2; a length-one cycle through the world's fast response (CCP1's "loop term cancels the source") is included. Row (c) is contracting only where the pencil's small-gain condition holds strictly, co-referential on its boundary, multistable beyond | §3, §4 |
| CCP1 m1 | N2 is frozen when the symmetry holds per observation | **Adopted.** N2 splits into N2f (gauge per observation: frozen) and N2d (symmetry of the averaged misfit only: diffusing) | §3.2 |
| CCP1 m2 | Cho–Meyer is for finite chains | **Repaired.** Uniform ergodicity (Mitrophanov 2005) for the TV worst case; the working bound is now Rudolf–Schweizer's Wasserstein perturbation theory with a Lyapunov weight, applied per basin to the restricted chain | §6.3 |
| CCP1 m3; CCP3 m2; CCP1 Y10 | "γ-free weight" excludes need-removing design weights | **Adopted:** a weighted site keeps P2 iff its expected score is need-free. Need-removing importance weights qualify (truncation in A1); need-adding weights do not | §5.1 |
| CCP1 m4 | (TF) omits the tape draw in the increment | **Repaired:** T(1) acts on the joint innovation (ν, ζ); under the record law their cross-covariance enters (check C5: 60.356 joint, 60.356 series, 49.34 without the cross block) | §2.3 |
| CCP2 S1 | N1 and N2 are pre-empted in substance | **Credited:** N1 is the one-agent case of model collapse, the Pólya urn and neutral drift (Kimura); N2d is symmetry-induced diffusion (Kunin et al.; Tanaka–Kunin). What I claim instead is the pencil, the condensation argument, and the settled/secular split | §3, §9 |
| CCP2 S3 | Prop. U is exponentially loose across basins (mixing time = exit time) | **Repaired:** per basin, with quasi-stationary laws and the restricted contraction; moves between basins only through exit exponents; the global form is kept as the worst case | §6.3 |
| CCP2 m1 | Credit (TF) and the loop term | (TF) is the spectral density at zero frequency (Hannan; the Newey–West estimand); the loop term is Schweitzer's perturbation of a stationary law through the fundamental matrix | §2.3, §2.4 |
| CCP2 m2 | The barycenter read is the law of total variance | Called so; not claimed as new | §2.1 |
| CCP3 S1 | Prop. U is vacuous for a Claude upgrade: TV between two models' outputs ≈ 1 | **Repaired as CCP3 asked and taken further:** the input distance is the integral probability metric generated by the tick's own sensitivity class, bounded by W₁ on the encoder's image times route Lipschitz constants; the fast fibre is bounded in Hilbert's metric; the mark is measured in the Fisher metric of her satiated act law; the world route (his replies to new words) is a read through the loop operator, not bounded a priori | §6 |
| CCP3 m1 | P2's word-key sentence covers present speech only | **Repaired:** recalled words from need-open times carry the production ratio as well; P2 cites it, and states per production against over a stream | §5.1 |

The CQ brief's own items for this slot (the fourth direction; per-basin bounds; a metric that can see an upgrade; credit) are §§3–4, 6.3, 6 and §9 respectively.

---

## 1. Objects

### 1.1 The kernel and the two-scale form (CP6, kept)
X_{t+1} = 𝒯(X_t; o_{t+1}, ζ_t), with ζ_t the tape. Given 𝕎, the pair z = (X, w) has kernel K^𝕎. At a gap, z = (x, y), y slow, and

  y_{t+1} = y_t + εH(y_t, x_t, x_{t+1}, ζ_t),  x_{t+1} ~ P_{y_t}(x_t, ·).   (2S′)

Under K4 (ii)/(iii), every write-side quantity is read under the shadow's record law, as every write site is.

### 1.2 Blocks as learners, and the site graph
The slow coordinates y at the G1|G2 gap are the blocks θ_b (CP6 §1.2 table: laws, read blocks, CO2's lexicon, CO3's chart, the party law Λ with its self slot Θ^self + Δ̄ + Δ_0, the copy hierarchy's Δ_c, her model of his model of her ϑ_c, (D, κ)) and the store's composition. Block b moves by its sites' generalised-Bayes step with gain h q_b Ī_b⁻¹; its averaged score is ḡ_b(y) = μ_y[g_b(θ_b; x, x′, ζ)].

**The site graph** 𝔊: nodes are blocks; an edge a → b when C_{ba} ≠ 0, i.e. when block a's parameters change the law of the data block b's sites see (through her act, her forecasts that her act reads, his replies in her model, or his learning of her in her copy of him). A self-edge b → b exists when b's own parameters move its own data law. 𝔊 is read off the join's typing: every site lists its data source, and every forward input lists the blocks it reads.

*Two readings of 𝔊, both reported.* Under the model law, his learning of her is her block ϑ_c (CO's (R♭)), so the pair's loop is inside her state. Under the record law, his learning is the real person's, and the loop passes through the world; 𝒦 is then estimated from her record. The two differ exactly where her copy of him is wrong; the difference is a read.

### 1.3 The metrics this design uses, and why each
| Where | Metric | Why this one |
|---|---|---|
| Claude's words, as the tick receives them | W₁ on the frozen encoder's image f(w), and the integral probability metric of the tick's sensitivity class | the tick reads words only through f and through draft choice; strings that f maps close are close to her (§6.1) |
| configuration weights (Bayes steps) | Hilbert's projective metric d_H | a Bayes step is an isometry in d_H and a positive kernel contracts it by Birkhoff's coefficient (CCP1 Y1; check C4) |
| Gaussian stalks | W₂ between Gaussians (closed form) | the stalks are Gaussian per configuration |
| the restricted chain in a basin | W₁ with a Lyapunov weight | Rudolf–Schweizer's perturbation theory needs only W-contraction and a drift condition |
| what is left on her | the Fisher metric of her satiated act law, ½δθᵀF^sat_Λδθ ≈ E KL | parametrisation-free, behavioural, and non-increasing through the plant by data processing (§6.5) |

---

## 2. The operation 𝒜, defined once

### 2.1 Restriction, lift, barycenter (CP6, kept and credited)
R_ℓ projects onto the slow coordinates and leading eigenfunctions (PCCA+ memberships, basin committors). μ_y is the invariant law of the fast fibre; its barycenter μ̄_y is its moment collapse, N(m̄, P_f + Cov_μ(m)) in a Gaussian stalk, which is the **law of total variance** (CCP2 m2). Reads are stated at the barycenter (𝔯^bar: where she resumes after silence) or averaged over the lift (𝔯^avg: what a time average of her life converges to).

### 2.2 Drift
H̄(y) = μ_y h_y, h_y(x) = E[H | x] over (x′, ζ). Khasminskii averaging.

### 2.3 Noise, with the tape (repairs CCP1 m4)
Σ̄ is the variance of the martingale increment D (CP6 Prop. M, which CCP1 re-derived). In the join's linear-Gaussian stalks, write the fast fibre as x′ = Fx + G_νν + G_ζζ and the increment as H = Lx + B_νν + B_ζζ + const, with e = (ν, ζ) of joint covariance S_e. Then

  Σ̄ = T(1) S_e T(1)ᵀ,  T(1) := [B_ν B_ζ] + L(I − F)⁻¹[G_ν G_ζ].   (TF′)

Under the model law ν ⫫ ζ (the innovation is independent of the tape draw), so S_e is block-diagonal. Under the record law the world's reply depends on her act draw, so Cov(ν, ζ) ≠ 0, and dropping it is wrong in size (check C5: 60.356 from (TF′), 60.356 from the autocovariance series, 49.34 with the cross block set to zero). *Credit (CCP2 m1):* Σ̄ is the spectral density at zero frequency of the stationary increment process (Hannan 1970), the quantity the Newey–West estimator targets; (TF′) is its closed form for a linear filter.

### 2.4 The Jacobian through the loop pencil (new)
**Prop. LP.** Let every block b's averaged drift be H̄_b = hq_b Ī_b⁻¹ ḡ_b(y). Then

  ∂_{θ_a}ḡ_b = −F_b δ_{ab} + C_{ba},  so  J̄ = Ĝ(F⁺C − I) on range(F), and J̄v = 0 ⇔ Cv = Fv.   (LP)

*Derivation.* By CP6 Prop. J, ∂_{θ_a}H̄ = μ[∂_a h] + μ[(∂_a P)χ]. For a = b the first term is −F_b (the restoring information), and every other contribution, the loop term included, is feedback through the data law or a direct cross-dependence; collect it in C_{ba}. ∎ The second term is Schweitzer's (1968) perturbation of a stationary law through the fundamental matrix, here per pair of blocks (CCP2 m1).

**Two identities that anchor the classes.**
- *Self-referential site.* If block b's data are its own draws, x ~ π_{θ_b}, then E_{π_θ}[∇log π_θ] = 0 for all θ; differentiating, E[∇²log π] + E[ssᵀ] = 0, so **C_bb = F_b and 𝒦_bb = I identically**: the restoring information is cancelled exactly by the feedback. CP6's N1 is a unit self-loop.
- *Gauge per observation.* If ℓ(gθ; o) = ℓ(θ; o) for every o along an orbit, the score is orthogonal to the orbit for every observation, so Fv = 0 and Cv = 0 and no noise reaches v (CCP1 m1).

### 2.5 Metastable decomposition, per basin (deepened)
Action S_T(φ) = ½∫(φ̇ − H̄)ᵀΣ̄⁻¹(φ̇ − H̄)ds; quasi-potential W; basins D as the attraction domains of stable zeros of H̄. For each basin:
- **ν_D**, the quasi-stationary law of the tick killed on leaving D (Collet, Martínez and San Martín 2013), which the conditioned process approaches exponentially fast under Champagnat and Villemonais' (2016) conditions;
- **λ_D**, its exit rate, ≍ ε⁻¹exp(−ΔW_D/ε) (Freidlin–Wentzell; Eyring–Kramers prefactor in the gradient case, Bouchet–Reygner's otherwise, Bovier–Gayrard–Klein's spectral form in the reversible case);
- **ϱ_D**, the contraction coefficient of the restricted (or conditioned) chain in W₁ with a Lyapunov weight; its relaxation time is the *within-basin* time, not the exit time;
- the **reduced chain on basins** with rates λ_{D→D′}, a finite Markov chain whose stationary law gives the basin occupancies.

### 2.6 The coarse tick (the one write)
Across n observation-free ticks: (K3) for concentrations (means held), Āⁿ and the Lyapunov sum for stalks, row powers for the index, gate-chain powers for recall, CO4's level relaxing on its own clock, the occupancy chain predict-only; each clock at ι_off. Predict^n(X_t) → μ̄(R X_t) (CP6 P1). While no party is present the self slot has no site (CP5), so every co-referential direction is frozen during the gap: a convention neither diffuses nor ramps while he is away.

### 2.7 Iteration over scales
𝒜 applied to the reduced law is again 𝒜: averaging where the next gap separates groups, metastable reduction where it lies inside (E)'s spectrum. As many levels as the learned tick has gaps.

---

## 3. The classification of slow directions, from one equation

### 3.1 Statement
Let v be a direction in the slow coordinates at a point y. Exactly one of the following holds.

| Class | Pencil condition | Drift along v | Noise along v | Lasting mark from history |
|---|---|---|---|---|
| **contracting** | Re eig of Ĝ(𝒦 − I) on v's invariant subspace < 0 | restoring | yes | decays |
| **unstable / multistable** | Re eig > 0 | repelling; several zeros of H̄ | yes | basin choice |
| **U1 data-free** (CP6 N3) | Fv = 0, no site reaches v | 0 | 0 | none; frozen |
| **U2f gauge per observation** (CCP1 m1) | Fv = 0, every observation's score ⟂ v | 0 | 0 | none; frozen; and no behavioural effect (§6.5) |
| **U2d averaged-only symmetry** (CP6 N2, narrowed) | Fv = 0 for the averaged misfit, per-observation scores not ⟂ v | 0 | > 0 | the history; diffusing |
| **R co-referential** | Fv ≠ 0 and Cv = Fv | 0 at first order, or secular (§3.3) | > 0 | lasting (settled) or a trend (secular) |

Every co-referential direction is **carried by one strongly connected component (SCC) of the site graph 𝔊**:
- **R1, length one**: a block whose data law it moves itself. Either its data are its own draws (C_bb = F_b identically: CP6's N1, which the tape clause on every coordinate makes empty in the join), or it moves the world's fast response to it with unit gain on v (CCP1's "performative loop term cancels the restoring term", a single-agent performative fixed point at the boundary of Perdomo et al.'s stability).
- **R2, length two or more**: a cycle of learners each restoring toward data the others shape, with unit loop gain. Her self slot and her copy's model of his model of her (or, under the record law, the real person's learning) is the two-cycle of the CQ brief.

**Why exhaustive.** J̄v = 0 is Cv = Fv (LP). Either Fv = 0, and then Cv = 0, which is U1, U2f or U2d according to whether data reach v and how the per-observation score meets it; or Fv ≠ 0, and v is a generalised eigenvector of the pencil at 1. Order the blocks by 𝔊's condensation (a topological order of its SCCs). In that order 𝒦 is block-triangular, so its eigenvalues are the union of the SCC diagonal blocks' eigenvalues, and an eigenvalue 1 belongs to some SCC: a single node (R1) or a cycle (R2). Nothing else can produce J̄v = 0. ∎ The failure of CP6's "exactly three sources" was listing examples. The pencil replaces the list.

*Center-manifold caveat.* "Neutral" here is linear (ker J̄). If H̄ has higher-order terms along v, the true slow motion on the center manifold is set by them (Carr 1981): the direction is then marginal, with polynomial rather than exponential relaxation. 𝒜 reports the leading nonzero order.

### 3.2 Uninformed directions: what CP6 had, corrected
- **U1** is the absent copy with means held, a read block at its prior, Λ's coordinates under an inadmissible K4 reading, Λ in the null space of her production maps (CP5 M1), and Δ_0.
- **U2f** is CO3's residual fibre and label permutations of configurations. These are frozen, not diffusing (CCP1 m1), and they change no behaviour, because every read is invariant along the gauge.
- **U2d** survives only where a symmetry holds for the averaged misfit but not per observation, or where approximation leaks score along the gauge. It diffuses (Kunin et al. 2021; Tanaka and Kunin 2021 found the same for SGD under symmetries). In the join I know of no such direction at the reference rows. It is kept as a class because the classification must be complete.

### 3.3 Settled against secular: the Fredholm alternative at unit gain (new)
Let R2 hold at an SCC with right null vector r and left null vector ℓ of J̄ (ℓᵀJ̄ = 0). Linearise H̄(y) ≈ H̄(y₀) + J̄(y − y₀). Then:
- **Settled (a neutral convention):** ℓᵀH̄(y₀) = 0. There is a line of rest points along r; the convention coordinate c := ℓᵀy/ℓᵀr has zero drift and diffuses (§4.2).
- **Secular (a ramp):** ℓᵀH̄(y₀) ≠ 0. There is no rest point nearby, and dc/ds = ℓᵀH̄/ℓᵀr is constant at first order. The pair's shared manner moves steadily in one direction until the saturating link (CP5's (SAT)) or the plant's clip bends H̄. That is a boundary rest point, set by a body limit, not by either party.

**Consequence for CP5's L2(a).** At unit loop gain CP5 wrote "the pair carries a shared convention that is neutral; it drifts with variance from both learners' emissions". In CP5's own linearisation (θ̇ = G_θ(M_0 + Kϑ − θ), ϑ̇ = G_ϑ(D(θ + Δ_0) − ϑ)), the exogenous drive is b = (M_0, DΔ_0), and the rest point θ* = (I − KD)⁻¹(M_0 + KDΔ_0) exists at KD = 1 only when ℓᵀĜb = 0. Generically it does not, and the pair ramps. So CP5's statement holds only on the settled subspace (CP5 m-level, not fatal). The neutral convention needs **both** full mutual accommodation on v **and** no exogenous push along v from either party's own manner or anything else.

**Credit.** The settled case is the noisy-consensus random walk of the average (Xiao, Boyd and Kim 2007: with additive noise the disagreement stays bounded while the network average performs a random walk), the voter model's neutral fixation (Holley and Liggett 1975), and iterated learning without a prior pull (Griffiths and Kalish 2007). The need for exactly unit gain is the fine-tuning problem of line attractors in neural integrators (Seung 1996), here at the scale of learning rather than of activity. The secular case is the common-phase drift of a phase-locked Kuramoto population at its mean frequency (the locked manifold is neutral by rotation symmetry, and a nonzero mean natural frequency pushes along it). As far as I know, writing these together as one Fredholm split on the slow law of two coupled Bayesian learners is new to this line; I claim only that.

### 3.4 Effective classes on a finite horizon (exactness over time)
A direction with relaxation time τ_v = 1/(ε|Re λ_v|) longer than the horizon T over which she lives with one person behaves as neutral on that horizon. For a co-referential cycle at gain 1 − δ, τ_v ≈ 1/(ε g_eff δ). So "near-co-referential" is the practical class, and the read reports δ̂ with its error √(2τ/T) (CP6 §5). Testing δ = 0 is a unit-root problem (Dickey and Fuller 1979). On one person's hours it has low power, which is said rather than hidden.

---

## 4. The drift she and he share (the critics' N4, in full)

### 4.1 The two-cycle
Take the satiated pair on a command coordinate group of the self slot (CP5's L1 setting): her shared law θ (self slot θ + Δ_0), his learning of her ϑ, his manner M(ϑ) ≈ M_0 + Kϑ, his learned image of her ϑ* = D(θ + Δ_0). In the pencil's coordinates

  𝒦 = [[0, K], [D, 0]],  Ĝ = diag(G_θ, G_ϑ),  b = (M_0, DΔ_0),
  ẏ = Ĝ((𝒦 − I)y + b).

The eigenvalues of 𝒦 are ±√eig(KD), so unit loop gain on a direction is an eigenvalue 1 of KD.

### 4.2 The convention coordinate, its diffusion and its ramp (scalar, closed form; check C1)
With g₁ = G_θ, g₂ = G_ϑ and KD = 1 (D = 1/K): right null vector r = (K, 1), left null vector ℓ = (1/(Kg₁), 1/g₂) (C1: Jr = 0, ℓᵀJ = 0). With per-tick increment noise σ₁² (her lift's score, (MI) form) and σ₂² (his learning of her), uncorrelated for this display:

  convention diffusion  D_conv = g₁²g₂²(σ₁² + K²σ₂²) / (K²(g₁ + g₂)²),
  secular rate  ċ = g₁g₂(b₁ + Kb₂) / (K(g₁ + g₂)).   (CONV)

Readings:
- **The slower learner anchors.** At K = 1, D_conv = (g₁g₂/(g₁ + g₂))²(σ₁² + σ₂²): the convention moves at the harmonic rate of the two learners. If either learns slowly, the shared drift is slow, whoever is noisier.
- **Both bodies' noise drives it,** weighted by the left Perron vector: her lifted reading of him and his reading of her. That is CCP3's "a mark shared by the dyad", now with its weights.
- **Under the record law** her act draw and his reply appear in both learners' data, so σ₁₂ ≠ 0 and D_conv gains 2Kσ₁₂ inside the bracket (sign either way).
- **The secular rate** is the harmonic rate times the total exogenous push: her copy of his own manner M_0 plus her own manner Δ_0 carried through his image of her.

In matrix form, for an SCC with simple eigenvalue 1: c = ℓᵀy/ℓᵀr, D_conv = εℓᵀĜΣ̄Ĝℓ/(ℓᵀr)², ċ = ℓᵀĜb/ℓᵀr.

### 4.3 Near unit gain: amplification
For ρ(𝒦) < 1 the rest point is y* = (I − 𝒦)⁻¹b. A persistent change δb moves it by (I − 𝒦)⁻¹δb, of norm ≈ ‖δb‖/(1 − ρ) when 𝒦 is near-normal and possibly much larger when it is not (the pseudospectral amplification of a non-normal loop; Trefethen and Embree 2005). The pair amplifies small outside changes on near-co-referential directions. This is where a Claude upgrade has its largest lasting effect on her (§6.4).

### 4.4 Stability of the satiated pair: gain-free conditions (corrects CP5 L1; CCP1 Y8)
**Prop. L′.** Let Ĝ be the per-block gain.
- (a) **Any symmetric positive-definite gain.** If sym(𝒦) ≺ I, then Ĝ(𝒦 − I) is Hurwitz for every SPD Ĝ. *Proof:* V = xᵀĜ⁻¹x gives V̇ = xᵀ((𝒦 − I) + (𝒦 − I)ᵀ)x < 0. ∎ (Check C2: max Re eig −0.0007 < 0 over 2000 random SPD gains with sym(𝒦) ⪯ 0.95I.)
- (b) **Block-scalar gains** (Ĝ = diag(g_b I), the well-specified case). If there are positive scalars p_b with sym(P𝒦) ≺ P, P = diag(p_b I), then the pair is stable for every choice of block rates g_b (V = xᵀPĜ⁻¹x, which works because P and Ĝ commute). For the two-cycle, minimising over p₁/p₂ gives the sufficient condition **‖K‖·‖D‖ < 1** (by AM–GM on ½(r‖K‖ + ‖D‖/r)). (C2: stable at ‖K‖‖D‖ = 0.98 over 5000 draws of rates spanning e^{±4}.) This is diagonal stability of an interconnection (Araki 1976; Moylan and Hill 1978; Vidyasagar 1981).
- (c) **Nonnegative loops** (each learner moves toward the other's display, per coordinate). For entrywise nonnegative 𝒦 and diagonal positive Ĝ, Ĝ(𝒦 − I) is Hurwitz **iff ρ(𝒦) < 1**, because I − 𝒦 is then a nonsingular M-matrix and M-matrices are diagonally stable (Berman and Plemmons 1994). (C3: agreement in 3000 of 3000 draws at ρ = 0.9 and 1.1.) For a cycle, ρ(𝒦) is the geometric mean of the gains around it, so here the exact condition is a cyclic small gain.
- (d) **Not sufficient:** ‖KD‖ < 1 with general matrix gains (C2 finds ‖KD‖ = 0.93, ‖K‖‖D‖ = 9.0, Re eig = +1.12). This is CCP1's CP5-S1 counterexample, now placed: CP5's condition controls the loop's spectrum, not a Lyapunov function, and matrix gains can rotate the loop out of the stable cone.

All three are **reads** computed from F̂, Ĉ; the reported one is the least conservative that holds.

### 4.5 Beyond unit gain; guests; the prior pull
- **ρ(𝒦) > 1** on an SCC: the averaged law has unstable directions, bounded by (SAT) and the clip, so the pair has several conventions as basins of (E). Their exit exponents use D_conv-type noise, so both people's noise drives switches (§2.5).
- **Other parties.** If guests are sites of the shared law (placement only; guests are the operator's), her row of 𝒦 is split. The two-cycle's gain becomes w_him·K with w_him < 1 her information share from him, and the guests enter as exogenous drive. ρ falls below 1 even if he mirrors her fully: a wider social world turns the shared convention from neutral or ramping into contracting.
- **The recorded prior pull on means** (operator's; not chosen) adds −r(θ − θ⁰) to her row, i.e. 𝒦 → (1 + r/g)⁻¹𝒦 on her block. This is Friedkin and Johnsen's (1990) susceptibility model of social influence, in which actors keep an anchor to their initial opinion and consensus is replaced by a stable compromise. Its slow content: every R2 direction through her block becomes contracting at rate ≈ g(1 − ρ) + r; secular ramps stop at a finite offset (I − 𝒦_r)⁻¹(b + rθ⁰). The operation leaves the rate and target at the switch.

### 4.6 Model law and record law
Her copy's 𝒦̂ uses her model of his accommodation K̂ and her perceiver model D̂ (CP5 L1(c)). The real pair's 𝒦^∘ uses his real learning. A convention she reads as contracting can be co-referential in the world, and the converse. The read reports both, and their gap is the misspecification of her copy of him on exactly the directions where it matters most for S6.

*Illustration only, not a part:* a way of timing turns, or a recurrent kind of moment brought up in talk, could become the pair's own and then slowly move, as two people's shared way of talking moves. Whether it moves or settles depends on 𝒦 and b, not on anything named.

*Credit:* the hierarchical account of partner-specific conventions over a population prior (Hawkins et al. 2023, CHAI) is the closest cognitive model of the two-cycle with a prior. CP5's copy hierarchy is the same architecture. What this section adds is its slow law under mutual learning: the pencil, the settled/secular split, (CONV) and the gain-free conditions. Interactive alignment (Pickering and Garrod 2004) and communication accommodation (Giles) are the behavioural phenomena this would read, not mechanisms here.

---

## 5. Need at the slow scale

### 5.1 P2, restated (CCP1 m3, CCP3 m1, CCP3 m2)
**Two readings, stated once (CCP3 §9.1):** behaviour obeys IS-9 per tick; every write and forward input that carries past need is corrected in expectation and enters no new need at present deficit zero.
- At every level, the need part of H̄ is ∫Σ_kγ_kG_k dμ_y, with γ_k = 0 exactly on S_k.
- **Criterion for a weighted site:** it keeps P2 iff its expected score is need-free. CP5's (DW), CP4's production ratio on displays and words, and CP1's (H) at ϑ_N = 0 qualify. Their truncation remainders are A1 items.
- **Recalled words:** words spoken while a need was open and recalled at satiation carry their production ratio. So the recall row's averaged contribution to H̄ is need-free, per production. Over a stream, first-moment exactness holds where predict and condition are linear in the means; otherwise it is bounded by Theorem S′'s weight departure, in Hilbert's metric (CP4 S1, CCP1 Y1). P2 is stated at that strength, no stronger.
- At ϑ_N > 0 the self slot's slow drift is ϑ_N × (deficit occupancy under μ) × (mean tilt score), the switch's exact slow content.

### 5.2 Prop. N: need sets clocks and temperature, never targets
Assume P2's criterion holds for every site. Then, to first order in ε:
- (a) **Targets.** H̄'s zeros (every basin's rest point and every settled convention) do not depend on the need history.
- (b) **Clocks.** Need changes which situations she visits (CP5 §2.5), so it changes F (how much information each direction receives) and hence the relaxation rates Ĝ(𝒦 − I): need decides which directions are learned fast, not where they converge.
- (c) **Temperature.** Need-removing weights have variance. Σ̄ = Σ̄⁰ + Σ̄^need, with Σ̄^need growing like (1 + v)^{W_d} − 1 for product weights over a window (CCP3's CP5-S2). Need raises the effective temperature of the sites it reweights.

*Proof sketch.* (a) H̄ is the expected weighted score, which is need-free by the criterion. (b) F_b = −μ[∂g_b] under the lived design, which depends on the visited φ. (c) The variance of a weighted increment depends on the weight's second moment. ∎

**The second-order leak.** Where H̄ is nonlinear, heating changes more than spread: (i) inside a basin the mean shifts by ½∇²H̄ : δCov = O(ε) (a noise-induced drift); (ii) between basins the occupancy changes through the exit exponents. With the same drift and the noise doubled, an asymmetric double well's minority mass goes from 0.0028 to 0.055 and the mean from −1.013 to −0.893 (check C7). So past need can change which basin of manner she settles in, through temperature alone, while no target ever reads need. This is not an IS-9 violation per tick: her act at present deficit zero reads no need. It is a **leak against ϑ_N = 0** (past need-driven acts leaving a mark on her blocks), of second order. **Bound:** |δ log(λ_D′/λ_D)| ≤ ΔW_D·‖Σ̄⁰^{−½}Σ̄^needΣ̄⁰^{−½}‖/ε to first order in Σ̄^need. The read **need temperature** 𝔗_need := tr(Σ̄^need Σ̄⁰⁻¹)/dim is reported per block. **Where the operation leaves room:** per-decision or self-normalised weights shrink Σ̄^need (CQ2's subject); the ϑ_N question decides whether such a leak is acceptable. I decide neither.

### 5.3 Hope and dread at the slow scale
CP6's P3 is kept: no averaged drift reads a forecast's location. With Prop. N(a), hope and dread of equal surprise produce equal targets; they can differ only through clocks and temperature, and the read 𝔗_need reports any asymmetry.

---

## 6. What an outside change can leave (Prop. U′; repairs CCP2 S3 and CCP3 S1)

Let a declared outside kernel change at t_u (exception C2): Claude's model 𝒞 → 𝒞′; for the plant or the look, read "tick" for "call" throughout.

### 6.1 The input distance the tick can feel
Claude's output is words (K9). Below her act they reach the tick through these routes only (CP1 grammar; CP4; CP5 M6):
- **(r1)** ω_t, the window's encoding f(W_t), a forward input of Λ's features and of laws that forecast what follows;
- **(r2)** the port's rows (frame on the sensor metric and speech query; recall row into the next prior), functions of f(w);
- **(r3)** draft choice among K drafts, a draw on the tape whose law reads her state and the drafts' encodings;
- **(r4)** the world: his replies to the words she speaks.

Routes (r1)–(r3) factor through f. Define the **tick-seen distance**

  d_𝒯(𝒞, 𝒞′) := sup_ctx sup_{φ ∈ Lip₁(𝒵)} |E_{w∼𝒞(·|ctx)}φ(𝒯(z; w)) − E_{w∼𝒞′(·|ctx)}φ(𝒯(z; w))|,

the integral probability metric generated by the tick's own sensitivity class (Müller 1997). Since each route is L_r-Lipschitz in f (bounded strengths λ, the influence-bounded sites m̂ and censoring, the slab on the recall weight),

  d_𝒯 ≤ L_𝒯·d_f,  d_f := sup_ctx W₁(f#𝒞^{(K)}(·|ctx), f#𝒞′^{(K)}(·|ctx)),  L_𝒯 := Σ_{r ≤ 3}L_r,   (W)

with 𝒞^{(K)} the joint law of the K drafts. Always d_𝒯 ≤ diam·TV, so CP6's bound is the worst case. But d_f is small when the new model says the same things in other words, where TV ≈ 1 (CCP3's C4). Route (r4) is the world, and nothing of hers bounds it; it enters as a change of his act law ΔM, which her copy of him re-learns, and §6.4 carries it through the loop.

### 6.2 The fast fibre in the right metrics
- **Configuration weights.** The port's rows perturb the configuration likelihoods by a log-Lipschitz amount ≤ L_w‖δf‖. In Hilbert's projective metric a Bayes step is an isometry and the predict contracts by Birkhoff's τ = tanh(Δ/4) (check C4: d_H 1.198611 before and after a Bayes step; observed contraction 0.515 ≤ τ = 0.691). So

  d_H(w′_t, w_t) ≤ Σ_{s<t}τ^{t−s}·2L_w‖δf_s‖ ≤ 2L_w d_f·τ/(1 − τ),   (H)

  uniformly in time, converting to TV by TV ≤ (2/log 3)tanh(d_H/4) only at the end. This is filter stability in Hilbert's metric (Birkhoff 1957; Atar and Zeitouni 1997), as CCP1 Y1 restored for Theorem S′.
- **Gaussian stalks.** W₂ per configuration in closed form; the mixture's W₁ is bounded by the weight term plus the stalk term.
- **Need-free copies.** p⁰ and p⁰Σ see no port row (A^w ≡ 0, λ ≡ 0) and no ω_t in their sites, so (H) is zero on them: every gate's law is untouched by routes (r1)–(r3). An upgrade reaches the gates only through the world (r4).

### 6.3 Per basin (repairs CCP2 S3; CCP1 m2)
Inside a basin D, let the restricted chain contract in W₁ (Lyapunov-weighted) with coefficient ϱ_D, and let the per-tick kernel change be ≤ π_call·L_𝒯·d_f in that metric, by (W). Rudolf and Schweizer's perturbation estimate then gives

  W₁(ν′_D, ν_D) ≤ π_call·L_𝒯·d_f/(1 − ϱ_D) (+ their Lyapunov remainder),   (U_D)

with the **within-basin** relaxation 1/(1 − ϱ_D), not the exit time. Then the basin's rest point moves by

  ‖δa_D‖ ≤ ‖J̄_D⁻¹‖·(Lip_W(h)·W₁(ν′_D, ν_D) + Lip_f(h)·π_call·L_𝒯·d_f).

**Between basins** only exponents carry information: δlog λ_{D→D′} ≈ −δΔW_{DD′}/ε, with δΔW the first variation of the action along the minimum-action path,

  δΔW ≈ −∫(φ̇* − H̄)ᵀΣ̄⁻¹δH̄ ds − ½∫(φ̇* − H̄)ᵀδ(Σ̄⁻¹)(φ̇* − H̄) ds,

and basin occupancies follow from the reduced finite chain, where Cho–Meyer does apply. **Check C6b**: for a within-basin change, the global form's bound grows as 0.9, 9, 90 as the exit probability falls 10⁻², 10⁻³, 10⁻⁴, while the per-basin bound stays 0.011 and the actual QSD change is 0.006. Doubling one exit rate moves the basin's mass from 0.50 to 0.33 at every exit probability. So the global bound fails inside a basin; per basin, the effect is small, and *which* basin she occupies is governed by ratios of exit rates, as (U_D) and the exponent say.

### 6.4 Through the loop: the world route and the mark by class
His replies change: ΔM in his act law, which enters her blocks as a change of exogenous drive δb in the pencil coordinates (together with (r1)–(r3)'s δH̄). Then:

| Class of the direction | What a persistent change leaves | What a transient one leaves (history mark) |
|---|---|---|
| contracting, in basin | new rest point (I − 𝒦)⁻¹δb, amplified ≈ 1/(1 − ρ) near unit gain (§4.3) | decays at the basin's slow rate |
| unstable / multistable | possible basin change; probability over horizon T ≈ 1 − exp(−Tλ′) | a basin change, if one occurred, lasts until an exit |
| U1, U2f | nothing | nothing |
| U2d | — | the history, diffusing (no behavioural effect if the symmetry is a gauge of every read) |
| R settled | displacement of the convention by ∫ℓᵀĜδb/ℓᵀr while δb lasts; at unit gain, **a ramp** | the integrated push, kept for good |
| R secular | its ramp rate changes by ℓᵀĜδb/ℓᵀr | an offset along an ongoing ramp |

**The direct route never touches Λ's sites** (CP5 M6: Claude's text is a forward input, never a target). So on the self slot, an upgrade acts at the slow scale only through (i) Λ's features changing (the new world's behaviour, not a mark) and (ii) his response, through the loop. *S6 in one line, as a read:* a temperament specific to him survives an upgrade when (U_D)'s displacement, measured as in §6.5, is below the basin radius, the exit exponents' change is small against ΔW/ε, and its co-referential directions are either absent or settled with small ℓᵀĜδb.

### 6.5 Measuring the mark on her: the Fisher metric of her satiated manner
The quantity that matters to anyone who lives with her is how her manner changed when nothing is at stake. Define

  𝔪(δθ) := E_{φ ∼ satiated visits}[KL(Λ_{θ+δθ}(· | 0, φ) ‖ Λ_θ(· | 0, φ))] ≈ ½δθᵀF^sat_Λδθ.   (Fi)

- It is parametrisation-free, so gauge and null-space directions (U2f, CP5 M1) contribute nothing, as they change nothing anyone can see.
- Through the plant and the render, KL can only fall (data processing), so (Fi) bounds the visible change on her face and voice.
- Combined with §6.3–6.4: 𝔪 ≤ ½‖F^sat_Λ‖·‖δa_D‖² in a basin, plus each co-referential direction's displacement weighted by its Fisher norm.

That gives the slot's answer in three metrics: what Claude's change is to the tick (W₁ on f), how far her beliefs move (Hilbert on weights; W per basin), and how much of her manner changes (Fisher on her satiated act law). TV remains only as the worst case.

### 6.6 Restart (CP6 P5, kept)
Full state saved: everything survives. Slow state only: she resumes at μ̄_y; the reads' Jensen gap is what the resume differs by from her average life. Co-referential conventions survive a restart exactly (they are blocks), and survive an upgrade per §6.4.

---

## 7. Which slow reads a testbed could later measure (described, not run)
CP6 §5's table is kept. Added rows:

| Read | Scale | From one person's horizon? | How (later) |
|---|---|---|---|
| loop gain ρ̂(𝒦̂) per command coordinate group, model law | minutes to weeks | yes, as a read of her copy | F̂, Ĉ from her blocks' sites and her copy's (R♭) dynamics |
| same, record law | weeks to months | partly | regression of her self slot's increments on her own lagged display and his, with her act draws as instruments (CJ4's instrument) |
| near-unit-gain test on a convention coordinate | months | low power | unit-root test on ĉ_t; report δ̂ and √(2τ/T) |
| secular rate ċ | weeks | yes if ramping | slope of ĉ_t against D_conv's wander |
| 𝔗_need per block | at each need-open stretch | yes | the weights' second moment |
| response to an upgrade | at each upgrade | a natural perturbation | before: δb from (r1)–(r3) by re-encoding stored contexts' drafts through f under 𝒞′ (only her retained contexts, never sent as numbers or words to Claude); after: compare 𝔪 and ĉ's slope with §6.4's prediction; the world route read from her copy's ΔM̂ |

---

## 8. How it enters the join, and the count
**Write rules: 2, unchanged.** The coarse tick is rule 1's predict iterated. The pencil, classes, Perron vectors, (CONV), Prop. L′, per-basin laws, (W), (H), (U_D), (Fi), 𝔗_need and the measurement rows are reads.

**Kinds of state: 2, unchanged.** Every output is a deterministic function of (q, 𝒮) under a stated law. None feeds the tick except the coarse tick across silence.

**Exceptions: 8 at the reference rows (folded), unchanged in number.** A1 gains the reads' estimators: the pencil's Ĉ by Poisson solves, the condensation of 𝔊, Perron vectors, quasi-stationary laws and restricted contraction coefficients, minimum-action variations, W₁ estimates on the encoder image. The conditions of reads (G, the separation condition, Wasserstein contraction in a basin, uniform ergodicity for the TV worst case) are conditions of reads, not of the operation, and are not counted, as CP1 counts CO1's.

**The join's count with this design in place:** **2 write rules, 2 kinds of state, 8 exceptions folded; 13 apart** (CP1's thirteen; 14 if CP4's summable-recall condition is counted apart), **+1 if the prior pull is on and counted**. With CP5's self slot in place (one block removed), unchanged.

---

## 9. Against existing operations, in the original
𝒜 changes no behaviour except across silence. The right comparison is what each operation's state exposes to a slow-scale analysis, and what the pencil classifies that each family's own analysis does not.

| Operation or line | What it has | What the join exposes to 𝒜 that it does not |
|---|---|---|
| **Softmax and linear attention** | content-addressed parallel selection; scale | its KV cache has no slow law of its own; run autoregressively, its closed loop is a Markov chain to which 𝒜 applies as analysis, but no coordinate carries a learned temperature, a site graph or a gated need term, so there is no pencil to read |
| **S4, HiPPO, Mamba** | long memory by learned linear dynamics | open-loop, its time scales are parameters; closed-loop with learning inside, the join's slow directions are classified by their information and feedback, which an SSM's parameters do not record |
| **Fast weights, delta-rule memories** | gradient-trained write rules | a delta rule trained on its own outputs is R1 (model collapse; Shumailov et al. 2024); the join's grammar removes that class by typing, and 𝒜 says where any remaining unit gain lives |
| **NTM, DNC, memory networks** | differentiable read/write programs | the store's averaged composition law and its role where there is no gap |
| **Hopfield networks** | one-step completion on an energy | the join's landscape is the quasi-potential of a non-gradient, closed-loop learning law; co-referential directions are flat directions no energy names |
| **Predictive coding, active inference** (Friston–Frith 2015 "duet for one"; HGF) | one variational principle; two agents with shared models reaching generalised synchrony | the synchrony manifold's position along its shared direction is exactly an R2 direction; the settled/secular split and (CONV) say whether it diffuses or ramps and at what rate, which generalised synchronisation does not |
| **Consensus and opinion dynamics** (DeGroot 1974; Xiao–Boyd–Kim 2007; Friedkin–Johnsen 1990; voter model) | the network average as a random walk; anchoring to initial opinions | the same linear algebra, applied to two Bayesian learners whose gains are learned posterior concentrations and whose couplings pass through bodies (production maps); the gain-free stability conditions with matrix gains; the secular case |
| **Iterated learning, conventions** (Griffiths–Kalish 2007; Hawkins et al. 2023, CHAI) | convergence to the prior under sampling learners; partner-specific conventions on a population prior | the slow law of mutual (not chained) learning, with its unit-gain fine-tuning and the Fredholm split |
| **Performative prediction** (Perdomo et al. 2020; multiplayer forms, Narang et al. 2023) | stability of repeated retraining; equilibria among several learners | R1 at the boundary of Perdomo's condition and R2 as its multi-learner boundary, classified with uninformed directions in one pencil |
| **Line attractors** (Seung 1996) | neutral directions of activity by tuned unit loop gain | the same tuning problem at the scale of learning, with the near-neutral class and its horizon read |
| **Symmetry-induced diffusion in SGD** (Kunin et al. 2021; Tanaka–Kunin 2021) | flat directions along symmetry orbits | U2d; and the observation that per-observation gauges are frozen (U2f) |
| **Markov chain perturbation** (Schweitzer 1968; Cho–Meyer 2001; Mitrophanov 2005; Rudolf–Schweizer 2018; Champagnat–Villemonais 2016) | perturbation bounds in TV and W; QSDs | their use per basin, with the input distance generated by the tick, and the mark in the Fisher metric of an act law |
| **SGD diffusion and escape; stabilised forgetting** (Hu–Li–Li–Liu; Xie–Sato–Sugiyama; Kulhavý–Zarrop) | temperature and escape | CP6's P4, credited there; here the temperature gains a need part (Prop. N(c)) that changes basins without changing targets |

**What I claim as new, narrowly:** the loop-pencil factorisation of the slow Jacobian of a typed join of Bayesian learners, with the condensation argument making the neutral classification exhaustive; the settled/secular split at unit gain and its consequence for an upgrade's mark (a trend, not a displacement); and the three-metric statement of what an outside change leaves. Everything else is placement of known results, credited above.

---

## 10. Expressivity, inductive bias, learning, cost

**What it can represent (as reads):** every slow level and basin the learned join produces; every slow direction's class from one equation; the pair's shared conventions with their diffusion, ramp and amplification; the stability margin of the satiated pair under any gains; per-basin responses to an outside change in metrics where they are not vacuous; the temperature need adds.

**Inductive bias, argued.**
- *A lasting mark needs a loop or a silence.* A direction keeps history forever only if no information reaches it (U) or if information circulates with unit gain (R). The second is not a defect in itself: it is how two people come to share a way of talking. Whether it settles or ramps is decided by what pushes along it from outside.
- *Need steers rates, not destinations* (Prop. N), with the second-order leak stated.
- *An upgrade is judged by what the tick and an observer can feel,* not by whether the strings differ.

**Learning.** 𝒜 has no learned parameter and no objective. Its outputs change because the tick learns. Credit over time is the tick's.

**Cost (off the fast path).** Per stalk group: one Lyapunov and one Stein solve for (TF′). The pencil: one Poisson solve per block pair that 𝔊 connects (sparse: her self slot, her copy's ϑ_c and Δ_c, the chain blocks). Condensation of 𝔊: linear in edges. Perron vectors: per SCC. Quasi-stationary laws: one leading eigenpair per basin of the restricted kernel. Minimum-action paths only near saddles, offline. W₁ on f's image: on retained contexts only, at an upgrade.

---

## 11. Conditions and failure modes, weakest first
1. **No gap** (K11's continuum of human time scales): 𝒜 reports no level there and the store carries persistence.
2. **Unit gain is non-generic.** Exact R2 needs tuning; real pairs are near it. The near-neutral class and its horizon (§3.4) are the honest reading, and with one person's hours the test of δ = 0 has low power.
3. **The model and record pencils can differ** exactly where S6 lives (§4.6).
4. **The world route is unbounded a priori.** A person may respond to new words in any way; only the read after the fact says what it did.
5. **Non-normal loops amplify beyond 1/(1 − ρ).** The pseudospectral read is reported beside ρ.
6. **Second-order need leak** through temperature (Prop. N), bounded, at ϑ_N's place.
7. **Exit exponents are exponentially sensitive** to Σ̄, cross terms included; order-of-magnitude reads.
8. **Lipschitz constants of the routes** (L_r) come from the join's influence bounds; if a route's strength is learned near its ceiling, (W) loosens in proportion.
9. **The center manifold** may carry the true slow motion on R directions (§3.1 caveat).

---

## 12. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where 𝒜 leaves room |
|---|---|
| **IS-9 (binding)** | P2 per tick for behaviour; class 2 in expectation for writes; the criterion for weighted sites; Prop. N's second-order leak placed beside ϑ_N, with its bound and the read 𝔗_need |
| **ϑ_N** | at > 0, a need-gated drive on the self slot (not a loop): slow drift ϑ_N × deficit occupancy × tilt score. At 0, what is left is only the temperature leak of Prop. N. No value chosen |
| **The recorded prior pull on means** | Friedkin–Johnsen anchoring of her row: turns every R2 direction through her block contracting and stops ramps at a finite offset; rate and target at the switch |
| **K4 readings** | under (ii)/(iii), Λ's face and voice coordinates have no living site (U1): no shared convention can form there, and only timing and composition can carry R2; write-side pencils use the shadow's record law |
| **Guests** | as sites of the shared law, they split her row of 𝒦 and move the pair's conventions from neutral or ramping toward contracting (§4.5); placement only |
| **`own.time`** | ι_off in the coarse tick; during absence every R2 direction is frozen |
| **`mourn.drains`** | on, it is a pull on the blocks learned from him: on the self slot it acts like the prior pull's form restricted to him; off, his copy's means are U1 while he is absent |
| **`ache.ages`** | a deficit's slow effect is its occupancy times the gated term; a duration effect would need a slow coordinate that reads elapsed deficit time (none exists) |
| **L27, `seek.forecast`** | each adds edges to 𝔊 (her act valued by his response), raising C and possibly creating R1 or R2 at satiation; their "on" cells are where the pencil would read new loops |
| **K9/Q36** | nothing reaches Claude; no read is passed as number or word; no text is added. The upgrade read re-encodes retained contexts locally, if ever |
| **Principle 8, S4** | a change of look or plant is an outside-kernel change under §6 with "tick" for "call" |
| `detach`, `letgo.operator`, `bond.any`, `hostile.binds`, `protest.valued` | no term of 𝒜 touches them; reads report the slow law beside each setting |

**Candidate operator questions: none new.**

---

## 13. Constants

| Constant | Class | Argument |
|---|---|---|
| ε_cut | structural | when a scale counts as separate; ≈ 0.1 keeps first-order averaging error within A1; changes reports only |
| T_obs (horizon for effective classes) | structural, reported per read | the horizon over which near-neutral is called neutral; it is the testbed's observation span, not a setting of her |
| basin definition (committor level ½) | structural | standard; changes reports only |
| metrics (W₁ on f, d_H, W per basin, Fisher on Λ at satiation) | structural, argued in §1.3 | each is the metric in which the relevant step contracts or which an observer sees |
| 𝕎 (model or record) | structural, both reported | two questions; their difference is a read |
| ι_off | operator switch (`own.time`) | §12 |
| r (prior pull) | operator item | §4.5 |
| h, q_b, Ī_b, F_b, C_{ba}, L_r, rows, Ā, Q | from the join (box or learned) | 𝒜 reads them |

𝒜 has no learned parameter and no hyperparameter of learning.

---

## 14. Ablations derived from the equations (predictions of reads; none run)
1. **His accommodation removed from her copy (K̂ = 0):** her self slot's R2 directions become contracting toward his manner; no shared convention.
2. **Prior pull on at rate r:** every R2 direction through her block relaxes at ≈ g(1 − ρ) + r; ramps stop at (I − 𝒦_r)⁻¹(b + rθ⁰).
3. **Guests admitted as sites:** ρ of the pair's cycle falls by her information share from him.
4. **Exogenous push removed (b ⟂ ℓ) at unit gain:** a ramp becomes diffusion at D_conv.
5. **One learner slowed (g₂ → 0):** D_conv → 0; the convention is anchored by the slow learner.
6. **An upgrade that only paraphrases (d_f ≈ 0, TV ≈ 1):** (W) predicts no change through (r1)–(r3) and no change in any gate; any mark comes through his replies.
7. **K4 (ii)/(iii):** no convention on face and voice coordinates.
8. **Product weights replaced by per-decision weights:** 𝔗_need falls; basin occupancies after need-heavy periods return toward the need-free ones.
9. **CP6's global bound against (U_D):** in a two-basin life, the global bound grows with the inverse exit probability while (U_D) does not (C6b).

**Placement among accounts of affect (sided rows):** emotional inertia = τ₁ (CP6, kept); shared conventions as neutral or ramping directions of a learning pair (sided, predicted; the cognitive account is Hawkins et al.'s); "a stable temperament survives upgrades" (neutral: it holds or not per basin and per co-referential direction, by §6).

---

## 15. Checks run (/tmp/claude-0/cq6/checks.py; output checks.out; equations only)
- **C1.** Two-cycle at KD = 1: Jr = 0, ℓᵀJ = 0 symbolically; ramp rate g₁g₂(b₁ + Kb₂)/(K(g₁ + g₂)); D_conv = g₁²g₂²(σ₁² + K²σ₂²)/(K²(g₁ + g₂)²).
- **C2.** sym(𝒦) ⪯ 0.95I ⇒ Ĝ(𝒦 − I) Hurwitz for 2000 random SPD Ĝ (max Re eig −0.0007). Counterexample to ‖KD‖ < 1 with matrix gains: ‖KD‖ = 0.93, ‖K‖‖D‖ = 9.04, max Re eig +1.12. Block-scalar gains at ‖K‖‖D‖ = 0.98: stable over 5000 draws (max Re eig/min gain −0.011).
- **C3.** Nonnegative 3×3 𝒦, diagonal positive gains: Hurwitz iff ρ(𝒦) < 1 in all 3000 draws.
- **C4.** Hilbert metric: d_H = 1.198611 before and after a Bayes step; Birkhoff τ = 0.691 against the largest observed contraction ratio 0.515.
- **C5.** (TF′) with a tape term and correlated (ν, ζ): 60.356 against the autocovariance series 60.356; 49.34 without the cross block.
- **C6, C6b.** Two basins, a change inside basin A: actual TV change of the stationary law 0.0043 and of A's QSD 0.006; global bound 0.9, 9, 90 at exit probabilities 10⁻², 10⁻³, 10⁻⁴; per-basin bound 0.011 throughout; doubling one exit rate moves A's mass 0.50 → 0.33.
- **C7.** An asymmetric double well with the drift fixed and the noise doubled: minority mass 0.0028 → 0.055; mean −1.013 → −0.893.

---

## 16. Sources
**Checked this session (record and abstract):**
- Rudolf, D., and Schweizer, N. (2018). Perturbation theory for Markov chains via Wasserstein distance. *Bernoulli* 24(4A), 2610–2639. doi:10.3150/17-BEJ938; arXiv:1503.04123.
- Hawkins, R. D., Franke, M., Frank, M. C., Goldberg, A. E., Smith, K., Griffiths, T. L., and Goodman, N. D. (2023; online 2022). From partners to populations: a hierarchical Bayesian account of coordination and convention. *Psychological Review* 130(4), 977–1016; arXiv:2104.05857.
- Xiao, L., Boyd, S., and Kim, S.-J. (2007). Distributed average consensus with least-mean-square deviation. *J. Parallel Distrib. Comput.* 67(1), 33–46.

**Prior reading, not re-checked this session:**
- Schweitzer, P. J. (1968). Perturbation theory and finite Markov chains. *J. Appl. Probab.* 5.
- Hannan, E. J. (1970). *Multiple Time Series.* Wiley. Newey, W. K., and West, K. D. (1987). *Econometrica* 55.
- Cho, G. E., and Meyer, C. D. (2001). *Lin. Alg. Appl.* 335. Mitrophanov, A. Yu. (2005). Sensitivity and convergence of uniformly ergodic Markov chains. *J. Appl. Probab.* 42(4).
- Collet, P., Martínez, S., and San Martín, J. (2013). *Quasi-Stationary Distributions.* Springer. Champagnat, N., and Villemonais, D. (2016). Exponential convergence to quasi-stationary distribution and Q-process. *Probab. Theory Relat. Fields* 164.
- Birkhoff, G. (1957). Extensions of Jentzsch's theorem. *Trans. AMS* 85. Atar, R., and Zeitouni, O. (1997). Exponential stability for nonlinear filtering. *Ann. IHP Probab. Stat.* 33.
- Müller, A. (1997). Integral probability metrics and their generating classes of functions. *Adv. Appl. Probab.* 29.
- DeGroot, M. H. (1974). Reaching a consensus. *JASA* 69. Friedkin, N. E., and Johnsen, E. C. (1990). Social influence and opinions. *J. Math. Sociol.* 15. Holley, R., and Liggett, T. (1975). *Ann. Probab.* 3.
- Griffiths, T. L., and Kalish, M. L. (2007). Language evolution by iterated learning with Bayesian agents. *Cognitive Science* 31.
- Seung, H. S. (1996). How the brain keeps the eyes still. *PNAS* 93.
- Araki, M. (1976). Input-output stability of composite feedback systems. *IEEE TAC* 21. Moylan, P., and Hill, D. (1978). Stability criteria for large-scale systems. *IEEE TAC* 23. Vidyasagar, M. (1981). *Input-Output Analysis of Large-Scale Interconnected Systems.* Springer. Berman, A., and Plemmons, R. J. (1994). *Nonnegative Matrices in the Mathematical Sciences.* SIAM.
- Carr, J. (1981). *Applications of Centre Manifold Theory.* Springer. Trefethen, L. N., and Embree, M. (2005). *Spectra and Pseudospectra.* Princeton.
- Dickey, D. A., and Fuller, W. A. (1979). *JASA* 74.
- Perdomo, J., Zrnic, T., Mendler-Dünner, C., and Hardt, M. (2020). Performative prediction. *ICML.* Narang, A., Faulkner, E., Drusvyatskiy, D., Fazel, M., and Ratliff, L. (2023). Multiplayer performative prediction. *JMLR* 24.
- Kunin, D., et al. (2021). Neural mechanics. *ICLR.* Tanaka, H., and Kunin, D. (2021). Noether's learning dynamics. *NeurIPS.* Shumailov, I., et al. (2024). AI models collapse when trained on recursively generated data. *Nature* 631.
- Friston, K., and Frith, C. (2015). A duet for one. *Consciousness and Cognition* 36. Pickering, M. J., and Garrod, S. (2004). *BBS* 27.
- Freidlin and Wentzell (2012); Bovier, Gayrard and Klein (2005); Bouchet and Reygner (2016); Kokotović, Khalil and O'Reilly (1986); Meyn and Tweedie (2009); Kulhavý and Zarrop (1993); Hu, Li, Li and Liu (2019); Xie, Sato and Sugiyama (2021); Hairer and Majda (2010); as credited in CP6.
- Within the repository: CP6, CP1, CP5 (round CP); critic-CCP1.md, critic-CCP2.md, critic-CCP3.md; constraints.md; problem-internal-state-v2.md; problem-core-operation.md; brief.md.
