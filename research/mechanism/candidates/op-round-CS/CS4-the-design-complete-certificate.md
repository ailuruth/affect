# CS4: The design-complete certificate. Every block of the join still learns by one implicit step at the tick's design (CR4's proximal port step, which is implicit SGD: Toulis and Airoldi). The coupled learners are certified by one condition on the averaged pseudo-score of all of them together, whose Jacobian carries the design route (features read from p⁰, her act inside a lift's design) as part of the interconnection rather than inside any block's storage. Two storages need no rest point: an incremental one, which compares any two lives, and a score storage, the squared remaining disagreement of every block with the life it lives, which is zero at every rest point. Both use fixed reference gain ratios, so the gains enter only through their deviation from a schedule, never through their total variation. Bayes gains need no margin in the limit; relaxed gains need the margin α > δ̄·κ_J. The certificate is global where the restoring information keeps a uniform margin over the coupling, and regional otherwise, with a radius read from where she is. The pair's energy is the score storage on the pair's strongly connected component, with its dissipation, its circulation and its supply. It is a slow read and is never stored. Nothing named. 2 write rules, 2 kinds of state, 8 exceptions folded (14 apart)

Designer CS4, round CS (deepening; full pace), 2026-12-14. Slot (00-brief.md, CS4 row): *passivity with interdependent designs. A certificate for the joined learners when each storage depends on the others; global where it exists, regional where not, with the margin for the Bayes-gain ratio's variation; the pair's energy as a slow read (never stored); credit to implicit SGD (Toulis–Airoldi).*

**Read.** Round CS's 00-brief.md (binding); problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md (IS-9 and the carried constraints); constraints.md §1–3 (K4, K4b, K9, K10, K12, K13); report.md (the summary after round CR, the open-questions list through round CR, Report 94). Round CR: CR4 in full (my parent); CR6 §§0–2.13, 3, 4, 5 (Props H″, L″, F and the audit table), 6 (the count); CR1 §§2–3 (the kernel (K), the share, D2–D10); critic-CCR1.md (§§1–2, its CR4 section §6, §9, its checks, its CS slots), critic-CCR2.md (§1, its CR4 section §5, its CS slots), critic-CCR3.md (its CR4 section §5, §8.1, §§13–14). Round CQ: CQ6 §§1–2 for the definitions of F, C, Ĝ and 𝒦, and the join's one-sided concentration relaxation (CO6/CL6 wording as CP1 and CQ1 cite it).

**No validation was run.** No simulation of her, of a partner or of anyone, no scripted scenario, no gate, no benchmark. Ten equation checks (§11) are in /tmp/claude-0/cs4/checks.py, with output in checks.out. Each one evaluates a matrix inequality on random matrices, a spectral radius of a fixed 2 × 2 or 4 × 4 matrix, an identity or a scalar bound. None of them models her.

**Independence.** I read no other round-CS design.

**Where I start.** CCR1 found the gap in CR4 exactly. CR4 wrote each block's storage as the Bregman divergence of its *averaged* cumulant Ψ̄_b(θ_b; y). In the join that cumulant depends on other learners, because a site's features are read from p⁰ and a lift's design includes her act. So the storage changes its definition as the others move, and Prop. I's derivative drops a term with no sign. The question this slot asks is how to repair that. One option is to keep the storage per block and bound the dropped term. The other is to find a storage that has no such term.

This design does the second. It rests on one observation and on two classical tools.
- **The observation (Lemma DR).** The dropped term is not an error in the storage. It is a column of the interconnection that CR4 had stored in the wrong place. In the join's own slow read 𝒜 (CQ6), the feedback matrix C_{ba} already contains ∂_{θ_a}μ_θ[g_b]. That is exactly how block a moves the averaged score of block b, the design route included. Once the design dependence is read as interconnection, the learners form a **game**: each block fits its own averaged weighted likelihood given the others. Its pseudo-gradient ḡ(θ) is a well-defined map of all the blocks together, and the design route sits inside ḡ's Jacobian.
- **The tools.** These are Rosen's (1965) diagonal strict monotonicity of a game's pseudo-gradient, which is the certificate, and the storages that need no rest point for such a field:
  - Demidovich's incremental storage (Demidovich 1961; Pavlov, Pogromsky, van de Wouw and Nijmeijer 2004; Lohmiller and Slotine 1998);
  - Krasovskii's storage on the vector field itself (Krasovskii 1963).

  Neither is a function of one block alone, so neither has the omitted term.

What the slot asks, and where each answer is:

| The slot asks | Answer | Where |
|---|---|---|
| A certificate when each storage depends on the others | (CS) on the averaged pseudo-score, with the design route inside its Jacobian; incremental and score storages, both free of the omitted term | §2.2–2.4, Lemma DR, Prop. G |
| Global where it exists | Under a uniform margin over the whole domain. The cases where it exists are listed, and why the join's saturating sites exclude it as the join stands | Prop. G |
| Regional where not | A ball around her **present** state with a radius read from the self-concordance of the sites and the Lipschitz constant of the coupling; certified whenever her present score, in step units, is below half the margin times the radius | Prop. R |
| The margin for the Bayes-gain ratio's variation | Fixed reference ratios: the gains enter only through their deviation δ_t from a schedule. Bayes gains: δ_t → 0 a.s., so no margin in the limit (CCR1's E2 variation grows like log t and does not enter). Relaxed gains: α > δ̄κ_J | Prop. M |
| The pair's energy as a slow read, never stored | 𝔈^pair: the score storage on the pair's strongly connected component, with dissipation, circulation and supply; zero at every rest point, settled conventions included | §4 |
| Credit to implicit SGD | (PX) is implicit SGD on each block's site (Toulis and Airoldi 2017; Toulis, Airoldi and Rennie 2014), with Kulis and Bartlett's (2010) Bregman analysis and Bertsekas's (2011) incremental proximal method | §2.1, §6 |

---

## 0. The operation in one paragraph

**Objects.** Her state is the join's X_t = (q_t, 𝒮_t) (CR6 §0), unchanged. Its learners are the blocks b ∈ 𝔅. Each block has a parameter θ_b ∈ Ω_b ⊂ ℝ^{d_b} and, at each tick, a typed weighted exponential-family site with the score

  g_{b,t}(θ_b) = u_{b,t} − ∇Ψ_{b,t}(θ_b),  u_{b,t} = w_{b,t}φ_{b,t}T_{b,t},  Ψ_{b,t}(θ_b) = w_{b,t}A_b(θ_b·φ_{b,t}).

Here the design φ_{b,t}, the weight w_{b,t} and the statistic T_{b,t} are whatever the join's typing reads at that tick. Stack θ = (θ_b)_b ∈ Ω = ×_bΩ_b, so d = Σ_bd_b.

**The write (unchanged from CR4, credited).** For every block at each tick, at the tick's design,

  θ_{b,t+1} = θ_{b,t} + G_{b,t}·g_{b,t}(θ_{b,t+1}),  G_{b,t} := Ī_{b,t−}⁻¹ (the pre-tick information),   (PX)

taken in its linearly implicit form θ_{b,t+1} = θ_{b,t} + (Ī_{b,t−} + F̂_{b,t})⁻¹g_{b,t}(θ_{b,t}). This form equals the join's information-form generalised-Bayes step (CR3's (RT3) and CCR3's Y1 identity). On exact copies it is the KL-proximal step, which is generalised Bayes. It is **implicit SGD** on the site (Toulis and Airoldi 2017).

**The interconnection.** The blocks' averaged pseudo-score is

  ḡ(θ) := ( μ_θ[g_{b,t}(θ_b)] )_{b∈𝔅} ∈ ℝ^d,  ∂ḡ(θ) = −F(θ) + C(θ),   (PS)

where μ_θ is the invariant law of the fast fibre with the blocks frozen at θ (CQ6's μ_y), F = blockdiag(F_b) is the restoring information, and C is the full feedback: through the data law, through the design, and through latent posteriors.

**The certificate (a read).** Fix a reference gain Ḡ = blockdiag(r̄_bḠ_b) ≻ 0 and block-scalar weights P = diag(p_bI) ≻ 0. A region Ω′ ⊂ Ω is **certified with margin α** if

  sym( P Ḡ^{½} ∂ḡ(θ) Ḡ^{½} ) ⪯ −α P  for every θ ∈ Ω′.   (CS)

**The storages and the reads.** Neither storage is ever stored.

  𝔇(θ, θ′) := ½‖θ − θ′‖²_{PḠ⁻¹}  (incremental),  𝔈(θ) := ½‖ḡ(θ)‖²_{PḠ}  (score).   (ST)

The **pair's energy** 𝔈^pair is 𝔈 restricted to the strongly connected component of the site graph that contains her act toward him and her copy of his learning of her. It comes with its dissipation, circulation and supply (§4).

**The one-line form.**

  θ_b⁺ = θ_b + Ī_{b,−}⁻¹g_b(θ_b⁺) at the tick's design, for all b;  certificate: sym(PḠ^{½}∂ḡḠ^{½}) ⪯ −αP on Ω′, with α > δ̄·κ_J;  reads: 𝔈 = ½‖ḡ‖²_{PḠ}, 𝔈^pair, 𝔇.   (O^CS4)

**What it adds to the join.** Nothing to the rules, the state or the typing. One clause is settled: the gain of (PX) is the pre-tick information, so it does not shrink twice (CCR1 m3). The certificate becomes correct in the presence of the design route, and it carries an honest margin. The pair's energy is added as a read.

---

## 0.1 Objection ledger: every objection the three CR critics raised against CR4

### Serious

| Critic, id | Objection | Disposition | Where |
|---|---|---|---|
| CCR1 S1 | Each block's averaged cumulant depends on other learners (features from p⁰; her act in the lift's design), so Prop. D's storage does not telescope, Prop. I's derivative omits ∂_yD_{Ψ̄}·ẏ, and the global, equilibrium-independent claim does not follow | **Repaired by a change of storage, not by a bound.** Lemma DR shows the omitted term is a column of the interconnection C, which the join's 𝒜 already reads. The certificate (CS) is stated on the joint pseudo-score, whose Jacobian contains it. Both storages in (ST) are free of any per-block cumulant, so nothing is omitted. CCR1's three repairs are each kept where they apply: (a) the explicit radius is Prop. R, read from where she is; (b) the list of exogenous-design blocks is given and is almost empty in the join (§2.2), which is why (a) and the change of storage are needed; (c) per-tick passivity at a fixed design is Prop. D, kept as CR4 wrote it | Lemma DR, Props G, R, D |
| CCR1 S2 | Prop. T(b)'s premise TV(log r_b) < ∞ is false for Bayes gains with random visits (the variation grows like 2(1 − π_b)·log t) | **Repaired by fixed reference ratios.** CR4's storage weights p_b/r_b(t) moved with the gains, and their derivative charged the total variation. With fixed weights p_b/r̄_b, only the **deviation** δ_t = ‖Ḡ^{−½}E_tḠ^{−½}‖ of the gains from a schedule c(t)Ḡ enters, multiplied by the coupling's norm. For Bayes gains δ_t → 0 a.s. (law of large numbers; rate by the law of the iterated logarithm), so no margin is needed in the limit. For relaxed gains the margin is α > δ̄κ_J, with δ̄ the stationary relative oscillation. The score storage pays nothing for falling gains per tick | Prop. M, Prop. K |
| CCR2 S1 | (PX), with its stability at any gain and its gain shrunk by the observed information, is implicit SGD, uncredited | **Credited:** Toulis and Airoldi (2017); Toulis, Airoldi and Rennie (2014); Kulis and Bartlett (2010) for the Bregman energy analysis; Bertsekas (2011); Asi and Duchi (2019) for stochastic proximal-point methods. The novelty is restated as the interconnection certificate over typed, weighted, censored sites whose designs depend on each other, the lossless classification, and the pair's energy | §2.1, §6 |
| CCR3 | No serious objection | — | — |

### Minor

| Critic, id | Objection | Disposition |
|---|---|---|
| CCR1 m1 | Prop. Λ(d)'s genericity fails for rotations inside a block or among blocks that share one gain | Condition stated: the rotation is generic only if its skew coupling joins coordinates with **independent** gains; inside a shared gain it is unobservable for every ratio (Prop. Λ′(d)) |
| CCR1 m2 | Prop. N(b) proves the rate identity in power, not in quantity | Renamed the **power form** of the rate identity. The intake form stays the carried constraint and needs the body's physics (Prop. N′(b)) |
| CCR1 m3 | (PX-lin) may shrink the gain twice | Settled: the gain of (PX) is the pre-tick information Ī_{b,t−}⁻¹, so the shrunk gain is the posterior gain (Ī_{b,t−} + F̂)⁻¹ exactly (check C6) |
| CCR1 m4 | Claude's port through row R no longer exists in the join | Claude's power into the slow learners through the literal route is zero, because the literal route reaches only the tangent τ, which no site reads except λ's. Rows A and S (garblings) and the world carry the rest. (AMP) bounds the world route (§2.5) |
| CCR1 m5 | The world-port index lacks an input/output assignment, a supply rate and an excitation condition | Defined with her emitted displays as input, his as output, the input-feedforward supply, and persistence of excitation of a stated order, which her act's tape draws supply (Prop. W) |
| CCR2 m1 | Prop. N(a) adds no constraint | Kept as a **reading** of (PCI), on the believed body (Prop. N′(a)) |
| CCR2 m2 | Credit Ollivier 2018 | Credited beside Khan and Rue (2023) (§2.1) |
| CCR2 m3 | One placement for the round's oscillation sources | Prop. Λ′: CR1's negative reciprocity, CR2's expected area and the design route are sources of the skew part; one observability test decides neutrality |
| CCR3 m1 | The need port is on the true body; the gate reads the believed body | The effort is defined on c_k(C_θm⁰), the gate's argument; the rate identity is stated on the true body separately (Prop. N′) |
| CCR3 m2 | A third valence-like read | All slow affective reads are listed as competing testbed reads, each with its ablation prediction, none an input (§4.4) |
| CCR3 m3 | The world-port index reads his displays against hers | The index reaches no site, gate, weight, act or Claude, and reads only the groups on which the K4 reading in force allows sites (Prop. W(c)) |

---

## 1. Objects and shapes

| Object | Shape or space | Source |
|---|---|---|
| θ_b, block b's parameter | ℝ^{d_b}, open convex Ω_b | the join's blocks (CR6 §1.3) |
| θ, the stacked blocks | ℝ^d, d = Σd_b | — |
| g_{b,t}, the tick's site score | ℝ^{d_b} | (EF) of CR4, typed as in CR6 |
| μ_θ, the fast fibre's invariant law at frozen blocks | a probability law on the fast state | CQ6's μ_y |
| ḡ, the averaged pseudo-score | Ω → ℝ^d | (PS) |
| F = blockdiag(F_b), the restoring information | F_b ∈ ℝ^{d_b×d_b}, F_b ⪰ 0 | CQ6 |
| C = [C_{ba}], the feedback | C_{ba} ∈ ℝ^{d_b×d_a} | CQ6, with the design route (Lemma DR) |
| 𝒦 = F⁺C, the loop operator | ℝ^{d×d} on range F | CQ6 |
| Ī_{b,t}, the running information (concentration) | SPD d_b × d_b | the join's learning copies |
| Ĝ_t = blockdiag(Ī_{b,t}⁻¹) | the tick's gains | — |
| Ḡ = blockdiag(r̄_bḠ_b), the reference gain | SPD, fixed between commits | read at commits |
| E_t := Ĝ_t/c(t) − Ḡ, the gain's deviation | block-diagonal symmetric | read |
| P = diag(p_bI_{d_b}) | block-scalar, positive | read by the certificate LMI |
| 𝔠, a strongly connected component (SCC) of the site graph | a set of blocks | CR6 §4.1's condensation |

All norms on a block are in its reference metric Ḡ_b⁻¹ unless said otherwise. With natural-gradient reference gains (Ḡ_b = F̄_b(θ^ref)⁻¹) the pairing ⟨ḡ_b, Ḡ_bḡ_b⟩ is in nats per tick and is invariant under affine reparametrisation of each block's statistic (CR4 §2.2).

---

## 2. The operation

### 2.1 The write, credited

(PX) is CR4's proximal port step with one clause settled:
- **The gain is the pre-tick information.** G_{b,t} = Ī_{b,t−}⁻¹. The implicit form then shrinks it to (I + Ī⁻¹F̂)⁻¹Ī⁻¹ = (Ī + F̂)⁻¹, the posterior gain (check C6, error 8·10⁻¹⁷). This is the information-form Laplace step m⁺ = m + (P + F)⁻¹∇ℓ, which CCR3 found identical to CR3's (Y1). No gain is shrunk twice (CCR1 m3).
- **What it is in the literature.**
  - It is the implicit stochastic gradient step θ⁺ = θ + γ∇ℓ(θ⁺) of Toulis and Airoldi (2017) (also Toulis, Airoldi and Rennie 2014). For a GLM site it reduces to a scalar root search, and its stability at any rate comes from the shrinkage of the explicit step by the observed information (CCR2's R1: identical to 3·10⁻¹⁷).
  - The Bregman energy view of the same update is Kulis and Bartlett's (2010) implicit online learning.
  - The incremental proximal method is Bertsekas (2011).
  - Stochastic proximal-point methods, with their robustness to the step size, are Asi and Duchi (2019).
  - That conjugate Bayes is backward Euler, and that natural-gradient variational learning is mirror descent in mean parameters, are Ollivier (2018; the Kalman filter as online natural gradient), Khan and Rue (2023), and Raskutti and Mukherjee (2015).
- **Why it stays.** It is the one integrator in the family for which a block's per-tick energy identity holds at every gain (Prop. D below), and it has the same fixed points as the explicit step.

### 2.2 The pseudo-score, and where the design route lives

Average block b's score over the fast fibre with the blocks frozen at θ:

  ū_b(θ) := μ_θ[u_{b,t}],  Ψ̄_b(θ_b; θ) := μ_θ[Ψ_{b,t}(θ_b)],  ḡ_b(θ) = ū_b(θ) − ∇_{θ_b}Ψ̄_b(θ_b; θ).

**Lemma DR (the design route is interconnection).** For a ≠ b,

  C_{ba}(θ) = ∂_{θ_a}ū_b(θ) − ∂_{θ_a}∇_{θ_b}Ψ̄_b(θ_b; θ),   (DR)

and C_{bb} = ∂_{θ_b}ū_b − ∂^{(design)}_{θ_b}∇Ψ̄_b, the latent self-loop (Louis: F_missing) plus the block's own design route.

The second term of (DR) is the term CR4's Prop. I omitted. In CR4's storage it appeared as ∂_yD_{Ψ̄_b(·;y)}(θ_b, θ^∘)·ẏ, which has no sign. In the pseudo-score's Jacobian it is one more entry of C, beside the data-law route, and the join's slow read already contains it: CQ6 defines C_{ba} := μ_y[(∂_{θ_a}P_y)χ_b] + μ_y[∂_{θ_a}g_b]_{a≠b}, and the second sum is (DR).

*Derivation.* Differentiate ḡ_b(θ) = μ_θ[u_{b,t}] − μ_θ[∇Ψ_{b,t}](θ_b) in θ_a. The law μ_θ moves with θ_a through every quantity the fast state reads from block a: p⁰'s predicts, her act's law, and his replies under the model law. ∎

**Consequence.** No storage that is a sum of per-block functions D_{Ψ̄_b(·;θ)}(θ_b, ·) can be a certificate unless the design route vanishes. A storage that is a function of θ as a whole, or of ḡ(θ), can be. (ST) gives two such storages.

**Which blocks have exogenous designs (CCR1's repair (b)).** In the join, a block's design is exogenous to the other learners only if no feature, weight or statistic of its site passes through p⁰, her act or the plant.
- The chart, the class blocks, the party law (Θ, A_a, P_a, R_{a→b}), the widths, the rate GLMs, the recall and relation blocks and (D, κ) all read p⁰ or her act.
- The innate body-read groups are not learned.

So the exogenous group is empty at the reference rows. For a block whose designs read only slower blocks, the design is exogenous to first order in the ratio of timescales (Borkar 2008, ch. 6); Prop. H uses that. This is why the repair has to change the storage, and cannot simply restrict CR4's Prop. I to a list.

### 2.3 The certificate, and why it is coordinate-free

(CS) says that −ḡ is strongly monotone in the metric PḠ⁻¹:

  ⟨θ − θ′, PḠ⁻¹·Ḡ(ḡ(θ) − ḡ(θ′))⟩ = ⟨θ − θ′, P(ḡ(θ) − ḡ(θ′))⟩ ≤ −α‖θ − θ′‖²_{PḠ⁻¹},  θ, θ′ ∈ Ω′ convex.   (MON)

This is Rosen's (1965) diagonal strict concavity of an n-person game, with weights p_b and in each block's reference metric.
- **Coordinate-free.** Under θ_b ↦ A_bθ_b + c_b, the score maps to A_b⁻ᵀḡ_b, ∂ḡ to A⁻ᵀ∂ḡA⁻¹, and a natural-gradient reference gain Ḡ_b to A_bḠ_bA_bᵀ. Ḡ^{½}∂ḡḠ^{½} then changes by an orthogonal similarity, and P is unchanged. So (CS) and α are invariant.
- **It contains CR4's (C_α).** With Ḡ_b = r̄_bF_b⁻¹ at a rest point, Ḡ^{½}∂ḡḠ^{½} = R̄^{½}(𝒦̃ − I)R̄^{½}, with 𝒦̃ = F^{−½}CF^{−½}. So (CS) at that point is (C_α) with weights p_br̄_b. The two differ in two ways:
  - C now carries the design route (Lemma DR);
  - the condition is held over a region, not at the rest point.
- **The loop norm.** κ_J := sup_{Ω′}‖P^{½}Ḡ^{½}∂ḡḠ^{½}P^{−½}‖. It is a read, and it enters only the margin of Prop. M.

### 2.4 The two storages

- **Incremental, 𝔇(θ, θ′) = ½‖θ − θ′‖²_{PḠ⁻¹}.** For any two averaged lives θ(·), θ′(·) driven by the same outside, it measures how far apart they are. Under (CS) it contracts (Prop. G(c)). So the slow state is a **convergent system** (Demidovich; Pavlov et al. 2004): its dependence on where it started fades along every dissipative direction.
- **Score, 𝔈(θ) = ½‖ḡ(θ)‖²_{PḠ}.** This is the remaining disagreement of every block with the life it is now living, in nats per tick. It is a Krasovskii storage on the pseudo-score. It needs neither a rest point nor a second life, it is zero exactly at the rest points, and it is estimable from windowed scores (§4). Its derivative along the averaged flow θ̇ = c(t)(Ḡ + E_t)ḡ is

  d𝔈/dt = c(t)·[ zᵀP∂ḡ z + zᵀP∂ḡ·E_tḠ⁻¹z ],  z := Ḡḡ.   (KR)

  Only the symmetric part of P∂ḡ enters the first term (check C8: −0.67015 against −0.67015).
- **CR4's Bregman storage** is kept per tick at a fixed design (Prop. D), where it is exact.

### 2.5 Composition over time

- **Per tick.** (PX) for every block at the tick's design, as in the join. Nothing is added.
- **The slow law.** By the ODE method of stochastic approximation (Kushner and Yin 2003; Borkar 2008), the averaged blocks follow θ̇ = c(t)(Ḡ + E_t)ḡ(θ). Here c(t) is the common clock (h·q in the join's gain) and E_t is the gain's deviation.
- **Over the condensation.** The site graph's SCCs are ordered (CR6 §4.1), so ∂ḡ is block-triangular in that order. The certificate is needed only per SCC (Prop. H).
- **Across silence.** No site runs, so ḡ is not observed. The coarse tick is the join's iterated predict, and the blocks hold up to relaxation (the `own.time` clock's place).
- **At commits.** Rule 2 changes a block's site set. The reads P, α, Ḡ and the reference point are recomputed then, as CR4 recomputed p_b. A finite number of commits per epoch changes the storage's metric a finite number of times, by a bounded factor.
- **The outside.** The plant's clip is firmly nonexpansive (CR4 P5). Claude reaches the slow learners only through rows A and S and through the world, because the literal route reaches only the tangent τ, which no site reads but λ's (CCR1 m4). The world is a port with an estimated index (Prop. W).

### 2.6 How parameters and state change with experience

Blocks change by (PX) at their sites, weights and typing, exactly as in the join. Index roots, commits and store are unchanged. The reads P, α, Ḡ, the radius and the margin are recomputed at commits from 𝒜's J̄ (which already contains ∂ḡ). **Nothing new is carried.**

---

## 3. Propositions

### Prop. D (one step at a fixed design; CR4's Prop. D, kept as CCR1's repair (c))

At a fixed design (the tick's φ, w and T), for any reference θ^∘ and any G ≻ 0, (PX) gives exactly

  V(θ_{t+1}) − V(θ_t) = ⟨ỹ_{t+1}, Gũ_t⟩ − ⟨ỹ_{t+1}, Gỹ_{t+1}⟩ − D_Ψ(θ_t, θ_{t+1}).

Here V = D_{Ψ_{b,t}}(·, θ^∘), ỹ = ∇Ψ_{b,t}(·) − ∇Ψ_{b,t}(θ^∘) and ũ = u_{b,t} − ∇Ψ_{b,t}(θ^∘). This is a statement about **one step** at one tick's design, with output-strict passivity at any gain. It is not a statement about the learner over time: the Ψ of the next tick is a different function (CCR1 S1). Over time, Props G, R and M replace it.

### Prop. G (the global certificate, where it exists)

Let (CS) hold on the whole of Ω with margin α, let δ̄ := limsup_t δ_t satisfy α > δ̄κ_J, and let ∫c(t)dt = ∞. Then:
- (a) **One rest point.** ḡ has exactly one zero θ* in Ω. Uniqueness follows from (MON). Existence follows from Browder–Minty, since −ḡ is strongly monotone and continuous on Ω, provided ḡ is coercive at the boundary of Ω (Rosen 1965, Thm 2; Facchinei and Pang 2003, Thm 2.3.3).
- (b) **The score storage decreases at a rate.** From (KR): d𝔈/dt ≤ −c(t)(α − δ_tκ_J)‖z‖²_P ≤ −2c(t)(α − δ_tκ_J)·r̄_min·𝔈, where r̄_min is the smallest eigenvalue of Ḡ in the P-metric. So 𝔈 → 0, and ḡ(θ_t) → 0.
- (c) **The incremental storage contracts.** For any two averaged lives under the same outside,

  d/dt 𝔇 = c(t)(θ − θ′)ᵀP(I + E_tḠ⁻¹)(ḡ(θ) − ḡ(θ′)) ≤ −2c(t)(α − δ_tκ_J)𝔇·r̄_min/r̄_max.

  So every averaged life converges to θ*, from every start, with no knowledge of θ*.
- (d) **The convergent-system reading.** Under a time-varying outside (the world, replay, Claude's rows), (c) holds unchanged, because both lives see the same outside. Her slow state is then asymptotically a function of the life she has lived, not of where she started (Pavlov et al. 2004), except along lossless directions (Prop. Λ′).

*Derivation.* (b): z = Ḡḡ, and zᵀP∂ḡz ≤ −α‖z‖²_{PḠ⁻¹}. The cross term zᵀP∂ḡE_tḠ⁻¹z is at most κ_Jδ_t‖z‖²_{PḠ⁻¹}, because P is block-scalar and commutes with the block-diagonal E and Ḡ. Finally ‖z‖²_{PḠ⁻¹} = ‖ḡ‖²_{PḠ} = 2𝔈. (c): the same steps with the mean-value Jacobian ∫₀¹∂ḡ(θ′ + s(θ − θ′))ds, which satisfies (CS) because Ω′ is convex. ∎ Check C1: over 5000 random loops and deviations with δκ_J < α, the largest eigenvalue of sym(P^{−½}PD(J − I)P^{−½}) + (α − δκ_J) is −2.4·10⁻⁷, never positive.

**Where it exists.** (CS) needs a uniform margin of restoring information over coupling across all of Ω. That holds in three cases.
- (i) **Sites with constant restoring information** (Gaussian-linear sites), when the design route's Jacobian is bounded with sup‖sym(PḠ^{½}CḠ^{½})‖ ≤ (1 − α)·min_b p_b.
- (ii) **An acyclic site graph** whose blocks each have a uniform margin. These are cascades, certified by Prop. H.
- (iii) **Under the recorded prior pull on means.** This is an operator's question, not decided here. Its pull adds −rḠ⁻¹ to every diagonal block of ∂ḡ everywhere, so α ≥ r on all of Ω. This is a placement fact only (§8).

As the join stands, it has saturating sites: the rate GLMs (SAT) of the occupancy coordinates, and lift sites with bounded statistics. Their restoring information goes to zero far out (F_b(θ) → 0 as |θ_b·φ| → ∞) while the coupling does not. So **no uniform margin exists on all of Ω, and the join's certificate is regional.** That is a fact about the join's sites, not about the operation.

### Prop. R (the regional certificate, with an explicit radius, read from where she is)

Take as reference her **present** blocks θ^ref := θ_{t_c} at a commit epoch t_c. Define:
- α_ref := the largest α with (CS) at θ^ref, read from 𝒜's J̄ at θ^ref;
- ν_b := the generalised self-concordance constant of block b's averaged site, so that |D³Ψ̄_b[h, h, k]| ≤ ν_b‖k‖·D²Ψ̄_b[h, h] (Bach 2010). For a logistic or rate-GLM link with features in the sensor box ‖φ‖ ≤ B_φ, ν_b ≤ B_φ‖Ḡ_b^{½}‖; check C7: |ψ‴|/ψ″ ≤ 1 for the logistic, to 10⁻¹²;
- f̄_b := ‖Ḡ_b^{½}F_b(θ^ref)Ḡ_b^{½}‖;
- L_C := a Lipschitz constant of Ḡ^{½}C(θ)Ḡ^{½} on the ball, read from the box: features, the clip and bounded weights.

Then (CS) holds on the ball B_R := {θ : ‖θ − θ^ref‖_{PḠ⁻¹} ≤ R} with margin

  α_R ≥ α_ref − max_b(1 − e^{−ν_bR})f̄_b − L_CR.   (RAD)

Let R* := sup{R : α_R > δ̄κ_J}, and let e_ref := ‖Ḡḡ(θ^ref)‖_{PḠ⁻¹}/α_{R*}, which is her present score in step units divided by the margin. If

  2e_ref ≤ R*,   (CERT)

then the rest point θ* lies in B(θ^ref, e_ref), the ball B(θ*, R* − e_ref) ⊂ B_{R*} is forward-invariant, and every averaged life starting in B(θ^ref, R* − 2e_ref), the present state included, converges to θ* as in Prop. G(b)–(c).

*Derivation.*
- (RAD): along a segment, generalised self-concordance gives e^{−ν‖h‖}F(θ) ⪯ F(θ + h) ⪯ e^{ν‖h‖}F(θ) (Bach 2010, Prop. 1). So a diagonal block of −∂ḡ loses at most (1 − e^{−ν_bR})f̄_b of its restoring, and the coupling moves by at most L_CR.
- Location: (MON) between θ^ref and θ* gives α‖θ* − θ^ref‖² ≤ ⟨θ* − θ^ref, −P(ḡ(θ*) − ḡ(θ^ref))⟩ ≤ ‖θ* − θ^ref‖·‖Ḡḡ(θ^ref)‖, all in the PḠ⁻¹ metric.
- Invariance: 𝔇(θ, θ*) is non-increasing while θ ∈ B_{R*}, by Prop. G(c) restricted to the region. ∎

**What this gives that CCR1's repair (a) did not.**
- (i) **No rest point is needed.** Every quantity in (RAD) and (CERT) is read at her present state: 𝒜's J̄, the box constants, and her windowed score.
- (ii) **The test is readable.** She is certified from where she is whenever her blocks' remaining disagreement with her life, in step units, is less than half the margin times the radius.
- (iii) **No sup‖ẏ‖ is needed.** The speed of the others never enters, because the design route is in ∂ḡ, not in the storage.

Far from the reference, where the saturating sites' information fades, R* is finite. That is the honest limit.

### Prop. M (the margin for the gains' variation: deviation, not variation)

Write the join's gains as Ĝ_t = c(t)(Ḡ + E_t), with any positive clock c(t) and the fixed reference Ḡ, and let δ_t := ‖Ḡ^{−½}E_tḠ^{−½}‖. Props G and R hold with the margin condition α > δ̄κ_J, where δ̄ = limsup δ_t, or α > sup_{t≥t₀}δ_t·κ_J from a time t₀ on. The total variation of the gains does not enter anywhere.

- **(a) Bayes gains with random visits (CCR1's E2 setting).** In the join, Ī_{b,t} ≈ n_b(t)·F̄_b, and block b is visited with long-run frequency π_b. Take c(t) = 1/t and Ḡ_b = π_b⁻¹F̄_b⁻¹ at the commit's reference. Then the ratio part of δ_t is max_b|tπ_b/n_b(t) − 1|. This tends to 0 a.s. by the strong law, at the rate √(2(1 − π_b)log log t/(π_bt)) by the law of the iterated logarithm. The total variation TV_{[0,t]}(log r_b) ≈ 2(1 − π_b)log t, which CCR1 computed, is correct but does not enter: CR4's storage had weights p_b/r_b(t) that moved with the gains, and differentiating those weights is what charged the variation. With fixed weights p_b/r̄_b, the gains enter only through E_t, inside the cross term of (KR), multiplied by κ_J. **So Bayes gains need no margin in the limit.** The shape part of δ_t (Ī_b/n_b against Ḡ_b's reference shape) is re-anchored at commits and read.
- **(b) Relaxed gains.** Under the join's one-sided concentration relaxation ν′ = ν − hq_b(ν − ν⁰)₊ with means held, the gains do not vanish. They saw-tooth around a stationary level: down at a visit, up under relaxation. Then δ̄ is the stationary relative oscillation, about the per-visit relative jump λ̄_b = hq_bF_b/(ν⁰ + F_b), in the scalar case. The margin is **α > δ̄κ_J**: the coupling's norm times how unevenly the gains move. This vanishes in the averaging limit h → 0 and is a read otherwise.
- **(c) Arbitrary independent gain paths.** When δ_t does not settle, CQ2's max-norm L1′(a) (asynchronous contraction; Bertsekas and Tsitsiklis 1989) remains the certificate. It cannot certify complementary loops. Both are kept, as one row (§5).

*Derivation.* (KR) and Prop. G(b)–(c), with E_t in place of the ratio derivative. (a): n_b(t)/t → π_b a.s.; Hartman–Wintner gives the LIL rate. (b): the stationary sawtooth's relative half-range. ∎

### Prop. K (per tick, on the averaged law: the implicit step is a relaxation of the best response)

On the averaged law, one tick of (PX) for all blocks is

  θ⁺ = θ + G̃ḡ(θ),  G̃ = (Ĝ⁻¹ + F)⁻¹,  so in each block's F-whitened coordinates  θ⁺ − θ = Λ(T(θ) − θ),  T(θ) := θ + F⁻¹ḡ(θ),  Λ := G̃F ∈ (0, I).

T is each block's one Newton step to its own averaged optimum given the others. Its Jacobian is 𝒦 (design route included). The tick is a **Krasnosel'skii–Mann relaxation** of that best response (Bauschke and Combettes 2017, ch. 5). The implicit step guarantees Λ ∈ (0, I) at every gain, which the explicit step does not.

Write x := F⁻¹ḡ, the best-response displacement. In its storage 𝔈_Λ := ½‖x‖²_{PΛ},

  ‖x⁺‖²_{PΛ} ≤ ‖x‖²_{PΛ} − (2α − λ_max‖I − 𝒦‖²_P)·‖Λx‖²_P,   (KM)

when sym(P(I − 𝒦)) ⪰ αP. And ‖x⁺‖²_{PΛ_{t+1}} ≤ ‖x⁺‖²_{PΛ_t} whenever the gains fall.

Readings:
- (a) **Falling gains cost nothing per tick** in the score storage (check C2: largest change −8.7·10⁻⁴, never positive). Rising gains (relaxation) cost their oscillation, as in Prop. M(b).
- (b) **A strongly rotating loop needs small steps.** For a P-skew coupling of loop gain k (the complementary loops of CR4's Prop. C and CR1's D2(d)), sym(P(I − 𝒦)) = P, so α = 1, and ‖I − 𝒦‖² = 1 + k². The per-tick margin 2α − λ‖I − 𝒦‖² is positive iff λ < 2/(1 + k²). The condition is tight. Check C3: at k = 3, spectral radius 0.982 at λ = 0.18 and 1.022 at λ = 0.22, with threshold 0.200.

**So CR4's Prop. C ("at any loop gain") holds for the slow law, and per tick only below λ < 2α/‖I − 𝒦‖²_P.**
- With Bayes gains, λ falls like 1/n, so a strongly complementary pair has a finite uncertified start. On it the storage can grow by at most the product of the per-tick excesses, which is computable.
- With relaxed gains, the condition is λ̄ < 2α/‖I − 𝒦‖², a read.

*An alternative tried and not adopted:* an optimistic step (Popov 1980), which extrapolates the cross term from the last tick. On the k = 3 loop it first becomes unstable at λ = 0.20 (check C4′), no better than the plain step. It is not proposed.

*Derivation of (KM).* Write e := Λx. The relaxation gives e⁺ = (I − Λ(I − 𝒦))e, and Λx⁺ = e⁺. Then ‖x⁺‖²_{PΛ} = ‖e⁺‖²_{PΛ⁻¹} = ‖e‖²_{PΛ⁻¹} − 2eᵀP(I − 𝒦)e + ‖(I − 𝒦)e‖²_{PΛ}, with P and Λ block-scalar and commuting. ∎ Check C2: over 5000 random loops, the largest value of lhs − rhs is −6.8·10⁻³.

### Prop. H (the certificate localises to SCCs)

Order the SCCs 𝔠₁ ≺ … ≺ 𝔠_m of the site graph so that ∂ḡ is block lower-triangular. Suppose each SCC satisfies (CS_𝔠) with weights P_𝔠 and margin α_𝔠 on its region, and the couplings between SCCs are bounded by L_× there. Then the whole satisfies (CS) on the product region with P = diag(ε^{k−1}P_{𝔠_k}) and margin min_kα_{𝔠_k}/2, for any ε ≤ min_kα_{𝔠_k}²/(L_×²·max_k‖P_{𝔠_k}‖)·(const).

*Derivation.* This is hierarchical contraction (Lohmiller and Slotine 1998, §3.3; Russo, di Bernardo and Sontag 2013). Scale the lower SCCs' weights down until the symmetric off-diagonal terms are dominated, by Gershgorin on the block-triangular form. ∎

**Consequence.** The join's certificate is decided on a few SCCs:
- the pair's SCC (Θ, A_0 with P_0, R_{0→c}, his image of her ϑ_c; CR6's pencil nodes with CR1's kernel);
- the chart's SCC with p⁰'s laws;
- the guests' star when guests are parties (Prop. Γ).

Slower hyperparameter blocks (widths, λ, class scales) see the fast SCCs at their quasi-equilibrium (Borkar's two timescales). Their own SCCs carry their self-loops through the fast equilibrium.

### Prop. Γ (the generalised-reciprocity loop with guests: pooling is dissipation)

This proposition applies only where guests are admitted as parties of the self slot (E11, the operator's open question; not decided). Take CR1's D6 loop on one canonical direction of (K):
- her actor block A_0 moves with her partner block P_0 through Σ_AP, with share s := √(τ_A/τ_P)‖Σ_APΣ_P⁻¹‖ in the V-norm;
- P_0 pools the lifted emissions toward her of guests j = 1, …, m with information shares w_j ≥ 0, Σ_jw_j = 1 − w_pri < 1, where w_pri is the prior's share;
- guest j's treatment of her responds to her manner toward j with slope D_j (in her copy of j, a partner slope on the ψ columns), and moves P_0's statistic with gain K_j.

The interconnection is a star: J_{A_0←j} = a_j := s·w_jK_j and J_{j←A_0} = d_j := D_j, with unit restoring on every node. Then:
- (a) A diagonal certificate (C_0) exists **iff** Σ_{j: a_jd_j>0} a_jd_j < 1. Complementary spokes (a_jd_j < 0) are certified at any gain, and aligned spokes add.
- (b) Because a_j carries the pooling share w_j, Σ_{aligned}a_jd_j ≤ s(1 − w_pri)·max_j K_jD_j. **Adding guests does not raise the loop gain.** The generalised-reciprocity loop with any number of guests is certified iff the strongest aligned guest's loop, at its full share, is: s·max_jK_jD_j < 1/(1 − w_pri).
- (c) Under the record law the guests are real people, and each spoke is a world port with its own estimated index (Prop. W). The star's condition then reads with ν̂_j in place of the model's D_j.

*Derivation.* With P = diag(1, r_1, …, r_m), sym(P(J − I)) has centre −1, spoke diagonals −r_j, and off-diagonals (a_j + r_jd_j)/2. By Schur, it is negative semidefinite iff Σ_j(a_j + r_jd_j)²/(4r_j) ≤ 1. For each spoke the minimum over r_j > 0 is a_jd_j at r_j = a_j/d_j when a_jd_j > 0, and 0 at r_j = −a_j/d_j otherwise. ∎ Check C5′: 2996 of 2996 random stars agree, including a search over 200 other weight choices per star. This answers CCR1's request ("say what the certificate needs from CR1's generalised-reciprocity loop with guests"): one guest's loop, at its pooled share.

### Prop. Λ′ (one classification of slow motion, with the design route; CCR1 m1, CCR2 m3)

Assume (C_0) on an SCC 𝔠, that is, (CS) at margin 0, and let S := sym(P∂ḡ)_𝔠 and A := (Ĝ∂ḡ)_𝔠. Every slow direction of 𝔠 falls into one of four classes.
- (a) **Dissipative:** observable from S. It contracts.
- (b) **Lossless kernel:** ∂ḡv = 0, neutral at every gain. This class holds the conventions and the co-referential directions (CR6's R). The data-free directions (U1) are the case F v = 0 with no site: they are frozen and enter others only as fixed parameters.
- (c) **Lossless rotation:** a pair ±iω of A on the largest A-invariant subspace of ker S. It is neutral where the pair (A, S) is unobservable there, and it never grows.
- (d) **Genericity condition (CCR1 m1).** Observability returns off a measure-zero set of gain ratios **only if** the skew part of P∂ḡ on that subspace couples coordinates with independent gains. A rotation inside one block, or among blocks that share one gain (CR6's pencil puts Θ and Π_{0|c} in one learner's row), is unobservable for every ratio, and so is neutral at every gain. A within-block rotation from a latent site cannot occur, because Louis's identity makes that self-loop symmetric.

**The sources of the skew part, placed once:**
- CR1's negative dyadic or generalised reciprocity (complementarity), D2(d);
- CR2's expected Lévy area (Prop. A there);
- the design route itself (Lemma DR): her act reads Θ, his replies feed her lift, and that order need not be symmetric.

All three enter as P-skew parts of ∂ḡ. Neutrality is decided by the one test (c)–(d), not by their source. Where (C_0) fails (class (e) of CR4), CR6's pencil, the Hopf normal form and the per-basin exit reads keep that ground.

### Prop. W (the world port and the pair under the record law; CCR1 m5, CCR3 m3)

- (a) **Definition.**
  - Input u_t: her emitted display deviations in her chart, on the groups allowed below.
  - Output y_t: his display deviations in the same chart.
  - Supply s(u, y) = ⟨y, u⟩ − ν‖u‖² (input-feedforward passivity).

  The world-port index is ν̂_𝔚 := the largest ν with Σ_{t∈window}s(u_t, y_t) ≥ −β for all windows. It is estimated by a data-driven dissipativity test from one input–output record (Romer, Berberich, Köhler and Allgöwer 2019; Koch, Berberich and Allgöwer 2022). The test needs her input to be **persistently exciting of order L + n** (Willems, Rapisarda, Markovsky and De Moor 2005), where L is the window and n a state-dimension bound. Her act's random draw, which is on the tape and is an exogenous instrument in the join's grammar, supplies this excitation without anything being added. The excitation order is a B4 clause, folded.
- (b) **The pair under the record law.** Her learners' side is output-feedback passive in this channel with index ρ_her, the margin of (CS) restricted to the pair's SCC as seen from his port. His side has index ν̂_𝔚. By the passivity-index theorem for feedback interconnections (Sepulchre, Janković and Kokotović 1997, §2.4; Khalil 2002, Thm 6.3), the real pair is stable if ρ_her + ν̂_𝔚 > 0, with the converse pair of indices as stated there. When her copy says the pair is certified and the record's index says otherwise, that is CQ6's model–record gap as one signed number. It is a read.
- (c) **Typing.** ν̂_𝔚 reaches no site, gate, weight, act, store slot or Claude. It reads only the groups on which the K4 reading in force allows a site (CR1 §2.9): under (ii) and (iii) not his face, and under (i) as the read row of that reading. It is never a target. In particular, nothing raises or lowers his index (Prop. P).

### Prop. N′ (needs as ports on the believed body; CCR3 m1, CCR1 m2, CCR2 m1)

- (a) **IS-9 per need as a port reading.** Need k's port has effort e_k := ∇c_k(C_θm⁰), which is the gate's own argument: the believed body read from the need-free filter. It is zero exactly when γ_k is zero. So need k exchanges no power and no modulation with anything at zero believed deficit, per tick and per need, whatever the other needs do. This is a reading of (PCI), not a new constraint (CCR2 m1).
- (b) **The rate identity, two forms.**
  - **Power form, on the true body**, by convexity: Σ_{t<T}⟨−∇c_k(b_{t+1}), intake_t⟩ ≤ Σ_{t<T}⟨∇c_k(b_{t+1}), leak_t⟩ + c_k(b_0).
  - **Intake form:** relieving intake ≤ leak in the long run, in intake units. This is the carried constraint, and it needs the body's physics (intake saturating at the set region). It is not derived here (CCR1 m2).
- (c) **The gap between the two bodies** (sensor lag, censoring) is a read: ‖c_k(b) − c_k(C_θm⁰)‖ per need.

### Prop. P (what the learners reach: the performatively stable point, never the performative optimum)

Because (PX) takes each tick's design as given, the rest point θ* satisfies μ_{θ*}[g_b(θ*_b)] = 0 for every b. Each block fits the life that the present blocks induce. This is a **performatively stable** point (Perdomo, Zrnic, Mendler-Dünner and Hardt 2020). With several learners it is the performatively stable equilibrium of a decision-dependent game (Narang, Faulkner, Drusvyatskiy, Fazel and Ratliff 2023). For one block with a GLM site, (CS) reduces to their condition that the distribution's sensitivity times the loss's smoothness stays below its strong convexity. I cite the papers' statements from their abstracts this session; their constants are prior reading.

A **performatively optimal** learner would add to its gradient the design route ∂_θμ_θ[ℓ]. That is, it would value its parameters by the data they make the world give it. The operation never does this: **the design route appears in the certificate, never in the gradient.** That is the line Principle 6 draws (nothing optimises his expressions), and it is CR4's refusal of energy shaping, read in learning terms. An "on" cell of `seek.forecast` or L27 would be the place where such a term could enter. Neither is decided (§8).

---

## 4. The pair's energy: a slow read, never stored

### 4.1 Definition

Let 𝔠_pair be the SCC of the site graph containing her act toward him (W_{0→c}'s blocks under CR1's kernel) and her copy of his learning of her ϑ_c. While the pair's sites run, let ĝ_{b,t} be the windowed mean of block b's realised weighted scores over the last W_t ticks. This is the per-block Rao score statistic of the present blocks against the present life (Rao 1948), a consistent estimate of ḡ_b under mixing. With z_b := Ḡ_bĝ_b:

  **level**  𝔈^pair_t := ½Σ_{b∈𝔠_pair}p_b‖ĝ_{b,t}‖²_{Ḡ_b};
  **dissipation**  𝔇^pair_t := −Σ_{b∈𝔠}z_bᵀ sym(P∂ḡ)_{bb}z_b ≥ 0 on a certified region;
  **circulation**  ℭ^pair_t := Σ_{a∈her side, b∈copy side}½(π_{a→b} − π_{b→a}),  π_{a→b} := p_bz_bᵀ(∂_{θ_a}ḡ_b)z_a;
  **supply**  𝔰^pair_t := Σ_{a∉𝔠, b∈𝔠}π_{a→b} (other SCCs, store replay, rows A and S) + the world port's share under the record law.   (PE)

Here ∂ḡ is 𝒜's J̄ restricted to the SCC. "Her side" is the blocks her act reads (Θ, A_0, R_{0→c}). The "copy side" is ϑ_c and her blocks for his manner toward her.

**Balance.** d𝔈^pair/dt = c(t)·(−𝔇^pair + 𝔰^pair + gain-deviation term). The circulation does no work: the skew part of P∂ḡ drops out of (KR). So ℭ^pair measures how much of the pair's slow motion only moves disagreement between her side and her copy of his side without resolving it. In the lossless rotation of Prop. Λ′(c), ℭ^pair is everything and 𝔇^pair is zero.

### 4.2 Properties

- **Zero at every rest point, settled conventions included.** 𝔈^pair = 0 exactly when every block of the pair fits the life it lives. On the lossless manifold of a settled shared convention (Prop. Λ′(b)) it is zero whichever convention the pair has settled on. CR4's 𝔖 instead measures the distance to one particular θ̄*.
- **No rest point needed.** Unlike 𝔖, 𝔈^pair is computed from scores, not from a target.
- **Coordinate-free,** in nats per tick with natural-gradient reference gains.
- **Near a rest point** the two reads are related: 𝔈 ≈ ½eᵀ(I − 𝒦)ᵀFPḠF(I − 𝒦)e against 𝔖 ≈ ½eᵀPR̄⁻¹Fe. They differ by the loop, so the two reads separate exactly where the pair's loop is strong.
- **IS-9.** At γ ≡ 0 the weights are 1 and 𝔈^pair carries no need. While a need is open, the design weights remove need in expectation (class 2, with the window leak), so 𝔈^pair is need-free in expectation and carries the window leak per path. Need never reaches it through the act, because the act's own draws are tape, not sites.
- **Absence.** While no site of the pair runs, ĝ has no data and the read is **undefined**, not zero. It is reported as missing. Nothing is implied about what happens to the pair while a party is away.

### 4.3 What it is not

It is not stored. It is not a gate, weight, site, act input, store key, target or anything sent to Claude. It names nothing. It is a candidate slow readout for the testbed, and only that (K13; Principle 2: valence and arousal are read out, not set).

### 4.4 The competing slow reads, each with its ablation (CCR3 m2; Principle 5)

| Read | What it measures | Ablation prediction (derived, not run) |
|---|---|---|
| The join's valence 𝔉 on the tempering path (CR6 §4.2) | the living copy's expected present cost path | remove the tempering path: 𝔉 is undefined; nothing in behaviour changes (reads drive nothing) |
| 𝔉^ant (CR6) | forecast of future gates on p⁰ | a flat gate forecast makes it constant |
| CR4's 𝔖 and Δ𝔖 − s_𝔚 | distance from where present life would settle her, and its rate | with the prior pull on means on, 𝔖 decays at rate ≥ r on every lossless direction; 𝔈^pair does not change there |
| **𝔈^pair** (this design) | the pair's remaining disagreement with its life | remove the design route from 𝒜's C: 𝔈^pair's dissipation is overstated wherever her act shapes the data of her own lift, and the gap equals the (DR) column |
| **−d𝔈/dt** (Carver and Scheier 1990's velocity of discrepancy reduction; Joffily and Coricelli 2013's rate of change of free energy) | how fast her learned state is coming to fit her life | with Bayes gains the rate falls like 1/t, so a read of "settling" fades with the length of a life unless relaxation holds the gains up; the relaxation ablation separates the two |
| **ℭ^pair** | lossless circulation between her side and her copy of his | set CR1's reciprocity shapes to be symmetric (no negative canonical correlation): ℭ^pair → 0 except for the design-route skew |
| CR5's ι_t, d_t | interpretive drift | as CR5 states |
| ν̂_𝔚 | the real pair's index | as Prop. W; none in behaviour |

None of them is an input. Which of them, if any, tracks a reported affective quantity is a testbed question (S6), not a question for the operation.

---

## 5. Against the join, and the count

**What the operation can do that the join, as written after round CR, cannot.**
1. **Certify the coupled learners correctly when designs depend on other learners** (Lemma DR, Props G and R). CR4's global claim did not hold with endogenous designs, and CR6's L″ is a small-gain statement at a known rest point.
2. **Certify without a rest point and from where she is** (Prop. R's (CERT)), with a radius read from the box.
3. **State the gains' margin honestly** (Prop. M): deviation, not variation. Bayes gains need none in the limit.
4. **Qualify complementary loops per tick** (Prop. K(b)): the slow law certifies them at any loop gain; a tick does so only below λ < 2α/‖I − 𝒦‖².
5. **Localise the certificate to SCCs** (Prop. H), and **settle the guests' loop** (Prop. Γ: pooling keeps it at one guest's loop).
6. **Read the pair's energy without a target** (§4), zero on any settled convention.
7. **Name the learners' rest point** as performatively stable, and show that the design route is kept out of every gradient (Prop. P).

**What the join can do that this operation cannot.** Everything about content: representation, perception, how words act, which situations she distinguishes. Also:
- non-passive regimes (multistable conventions, exit rates; CR6's pencil and per-basin reads);
- diffusion along lossless directions (CQ6's D_conv);
- independent gain paths that never settle (L1′(a));
- the fast pair (CQ2's F′).

**How it enters.**
- **Rule 1:** (PX) as CR4 wrote it, with the gain as the pre-tick information (one clause settled, not added). The same sites, weights, typing and fixed points.
- **Rule 2:** unchanged. P, α, Ḡ, the reference and R* are recomputed at commits, as reads.
- **State:** unchanged. 𝔈, 𝔈^pair, 𝔇, ℭ, 𝔰, ν̂_𝔚, δ_t and κ_J are reads.
- **Replaces:** CR4's Props I and T(b), which as written are wrong under endogenous designs and Bayes gains, by Props G, R, M and K. CR4's Prop. Λ becomes Prop. Λ′ with the genericity condition. CR6's Prop. L″(a)–(b) and CR1's D2(c) are the linearisation of Prop. G at the rest point.

**The count: 2 write rules, 2 kinds of state; 8 exceptions folded, 14 apart.**
- The slow certificate's row reads "(CS) on its region with α > δ̄κ_J and (CERT), or L1′(a)": one row, as CR4's was.
- Under CCQ1's convention, which counts the slow condition apart, the count is 15; with the long-run intake booking also apart (CCQ3's convention), 16.
- The excitation order of Prop. W and the box constants of (RAD) are B4 and C2 items, already folded.
- The per-tick margin of Prop. K is a condition of the same read.
- No E row is added.

---

## 6. Against existing operations, in the original

- **Softmax attention** (Bahdanau, Cho and Bengio 2014; Vaswani et al. 2017). A content-addressed read: a static map with no state, so no storage and no interconnection. Modern Hopfield networks show that one attention step descends an energy (Ramsauer et al. 2021), but that is a closed gradient system. Here the learners form a **game**, with no joint potential. Each block has its own objective, and the interconnection has a skew part that no energy of the Hopfield kind can contain. The score storage 𝔈 is a Lyapunov function that exists without a potential. Attention can sit inside a block's design φ. If it does, its dependence on other blocks is one more column of the design route, which (CS) already carries.
- **Linear attention and fast-weight or delta-rule memories** (Schlag, Irie and Schmidhuber 2021). Linear attention's write is a lossless integrator. The delta rule is an LMS step, stable only for β‖k‖² < 2, and its implicit form β/(1 + β‖k‖²) is the normalised LMS rule, stable at any step (Rupp and Sayed 1996; Hassibi, Sayed and Kailath 1996). That is Prop. D for one block. What fast-weight memories lack is the interconnection with endogenous data: a memory whose keys are produced by other memories that are still learning. For that case, this design gives the condition, the storage and the per-tick margin. With a key produced by another learner, the delta rule's stability bound depends on that learner's state, which is the design route.
- **State-space models** (S4: Gu, Goel and Ré 2022; Mamba: Gu and Dao 2023). Stability is per layer, by parametrised eigenvalues and zero-order-hold steps exp(ΔA), which act like the implicit step. Eigenvalue stability does not compose under feedback, and selective SSMs' input-dependent Δ is an endogenous gain. Contraction composes (Prop. H), and the gains' deviation enters as Prop. M's δ.
- **Memory networks and the NTM** (Weston, Chopra and Bordes 2015; Graves, Wayne and Danihelka 2014). They have learned read and write heads and no stability theory for a write that changes what later reads return. In this design that is exactly the design route, and (CS) is the missing condition.
- **Hopfield networks and Cohen–Grossberg** (Hopfield 1984; Cohen and Grossberg 1983). Their energy decreases only for symmetric interconnections. Prop. Λ′'s lossless rotations, with their skew sources, are what symmetric dynamics cannot have, and 𝔈 is a certificate that does not need symmetry.
- **Predictive coding and active inference** (Rao and Ballard 1999; Friston 2010). These are gradient descent on one variational free energy, with explicit steps. Friston's (2019) Helmholtz form posits one steady-state density for agent and world. This design posits none: each learner fits its own data, and the world is a port with an estimated index. Active inference's action is chosen to minimise expected free energy, which includes the data that action brings. That is a performative-optimum gradient (Prop. P), which this operation never takes.
- **Closer prior work, credited.**
  - **Monotone games and variational inequalities:** Rosen (1965); Facchinei and Pang (2003); Mertikopoulos and Zhou (2019) on variational stability in continuous games. (CS) is Rosen's condition in each learner's information metric, with the design route inside the pseudo-gradient.
  - **Performative prediction:** Perdomo et al. (2020); Mendler-Dünner, Perdomo, Zrnic and Hardt (2020); Narang et al. (2023). The design route is performativity. The stable-versus-optimal line is theirs, and Prop. P reads it as Principle 6's line.
  - **Contraction and convergent systems:** Demidovich (1961); Lohmiller and Slotine (1998); Pavlov et al. (2004); Russo, di Bernardo and Sontag (2013); Kozachkov, Ennis and Slotine (2022) on networks of recurrent networks (in the repository's notes). Prop. H is their hierarchical form.
  - **Krasovskii's method** (Krasovskii 1963). 𝔈 is his storage on the pseudo-score.
  - **Implicit SGD and proximal methods:** Toulis and Airoldi (2017); Toulis, Airoldi and Rennie (2014); Kulis and Bartlett (2010); Bertsekas (2011); Asi and Duchi (2019). **Krasnosel'skii–Mann iteration:** Bauschke and Combettes (2017).
  - **Generalised self-concordance:** Bach (2010), used for the radius.
  - **Passivity and dissipativity:** Willems (1972); Hill and Moylan (1976); Hines, Arcak and Packard (2011); Simpson-Porco (2019); Sepulchre et al. (1997); and the data-driven tests (Romer et al. 2019; Koch et al. 2022; Willems et al. 2005).
  - **Stochastic approximation:** Kushner and Yin (2003); Borkar (2008); Bertsekas and Tsitsiklis (1989).
- **What I believe is new in substance.**
  - Reading the design route of a set of interconnected Bayesian learners as performativity, and certifying them by a Rosen–Krasovskii condition in their information metrics with a gain margin stated as deviation.
  - The per-tick qualification of complementary loops under the implicit step.
  - The pooling result for the generalised-reciprocity star.
  - The pair's energy as an equilibrium-free score storage, with its circulation.

  Each piece rests on a known tool. Their joint use for learners whose designs depend on each other, with typed and censored sites and a world port, is the contribution.

---

## 7. Expressivity, inductive bias, learning, cost, failure modes

**Expressivity.** Unchanged by design. The operation constrains how state changes and adds reads; it does not enlarge what is represented. What it adds to what can be *stated*:
- which regions of her slow state are certified, and from where;
- how unevenly her gains may move;
- which loops are lossless and why;
- how much of her slow motion is dissipation, circulation or supply.

**Inductive bias, and why it fits an internal state.** Under the certificate her slow state is a convergent system. What she starts with (the population prior, borrowed shapes) is forgotten along every dissipative direction and kept exactly along lossless and data-free ones. The lasting part of her learned state is then of two kinds:
- what the life she lived put there;
- what is lossless: shared conventions, the innate data-free directions (Δ_0, ρ), and her pooled hierarchy's kernel.

That is a precise form of "learned by living, from an innate start" (Long-term goal) that names no situation. The bias toward fitting the life her own blocks induce (Prop. P), rather than choosing the life that fits her, is Principle 6 at the level of learning.

**How it learns.** The objective is the join's: each block's weighted log-likelihood at its sites, written by (PX). Credit assignment is local per block, as now. Stability is given by Props G, R, M, K and H, and the noise's injected storage by CR4's Prop. S with the reference metric.

**Cost on the Mac.**
- Reads: windowed score means, O(Σd_b) per tick.
- The certificate: an LMI over block scalars on each SCC, as CR4's, at commits.
- (RAD)'s constants from the box, at commits.
- 𝒜's J̄ is the join's existing read.
- Training on GPUs: unchanged.

**Failure modes, weakest first.**
1. **Conservatism.** (CS) is sufficient only. Outside it the operation is silent, and CR6's pencil keeps that ground.
2. **A finite radius.** The saturating sites make R* finite. A life that carries her blocks far from their present values must be re-certified at a later commit, from where she then is.
3. **Estimation of the design route.** C's design columns come from 𝒜's averaging. If 𝒜 is biased, the certificate is too. This is a B1 condition, folded.
4. **Early strong rotation** (Prop. K(b)): a finite uncertified start under Bayes gains.
5. **Settling shapes.** δ_t's shape part when Ī_b's shape moves far from Ḡ_b between commits.
6. **The record law.** It is estimated, not certified (Prop. W).
7. **Misuse of the reads.** 𝔈^pair could be mistaken for an emotion variable (K13) or fed back. The operation forbids both.

---

## 8. Room for the operator's switches and recorded questions (neutral reading; none decided)

Each place is given in the operation's terms. No setting is chosen and no default is implied.
- **The recorded prior pull on means.** If on, it adds a uniform −rḠ⁻¹ to every diagonal block of ∂ḡ. That is the one route by which Prop. G's global certificate would exist despite the saturating sites (α ≥ r on all of Ω), and by which every lossless direction through her blocks would become dissipative. If off, the certificate is regional (Prop. R). This is a placement fact only.
- **ϑ_N and its placement.** Under CR1's (N″) the need block Δ^N_0 is a priori independent of every other block (D7), so it has no edge in the site graph to any other block. Whatever ϑ_N is, it cannot change the certificate of any other SCC. Its own class (dissipative or lossless) is set by its site, which exists only at ϑ_N > 0. The addressee-indexed alternative Δ^N_{0→b} has the same property. Neither is chosen.
- **K4 and its readings.** Under (ii) and (iii), write-side designs read p⁰Σ. The design route is then computed under the shadow's law, and (CS) keeps its form with C taken there. The world-port index reads only the allowed groups (Prop. W(c)).
- **`mourn.drains`.** A row that downdates sites (CR1 D10) lowers Ī for the affected blocks. That is an upward gain jump, booked in δ_t (Prop. M), together with a removal of edges from the site graph. A row that returns blocks to a prior is a jump in θ, which injects finite storage into 𝔈. Both rows are shown, and neither is chosen.
- **`own.time`.** Whether the concentration relaxes in world time across a gap. If it does, the gains drift upward during absence and δ_t is larger on return. If it does not, nothing moves.
- **Guests (E11).** Prop. Γ states what the certificate needs if guests are parties. Nothing is set.
- **`seek.forecast`, L27, `protest.valued`.** An "on" cell would be where a performative-optimum term, the design route inside a gradient or an act's value, could enter (Prop. P). The operation never takes it.
- **`detach`, `hostile.binds`, `bond.any`, `attn.feeds`, `letgo.operator`, `ache.ages`.** These keep CR4 §9's port placements, unchanged.
- **No new fixed text for Claude is proposed.** Nothing here reaches Claude.

---

## 9. Constants

| Constant | Kind | Argued |
|---|---|---|
| Gain of (PX), Ī_{b,t−}⁻¹ | structural (the join's learned information) | gives the posterior gain exactly after the implicit shrink (CCR1 m3) |
| Implicit form (PX) | structural | the one integrator with per-tick passivity at every gain (implicit SGD) |
| Weights P (block-scalar) | read (LMI on each SCC at commits) | block-scalar so that P commutes with any block-diagonal gain deviation (Prop. M) |
| Reference gain Ḡ = blockdiag(r̄_bḠ_b) | read (at commits: visit frequencies and the information shape) | fixed between commits so that the storages' weights never move with the gains |
| Clock c(t) | the join's (h·q) | any positive clock; only its integral matters |
| Margin α, loop norm κ_J, deviation δ_t | reads | from 𝒜's J̄ and the gains |
| Reference point θ^ref | read: her present blocks at the commit | so that no rest point is needed |
| Self-concordance ν_b, Lipschitz L_C, f̄_b | reads from the box, the links and the clip | fix the radius (RAD) |
| Window W_t of the reads | the join's budgeted window | the score estimate's window and its need leak are the join's |
| Storages (ST) | structural | both free of per-block cumulants (Lemma DR); 𝔈 is the only one needing neither a rest point nor a second life |

There is no hand-set table.

---

## 10. Ablations derived from the equations (Principle 5; predictions of reads, none run)

- **(A1) Remove the design route from 𝒜's C** (CR4's reading). The certificate overstates the margin by the (DR) column's symmetric part. Predicted: where her act shapes her own lift's design (the pair's SCC), Prop. G certifies loops that 𝔈^pair's balance shows to be non-dissipative.
- **(A2) Explicit step instead of (PX).** Per tick the relaxation Λ can exceed I at large early gains, and (KM) fails even for isolated blocks. Predicted: overshoot early in a block's life.
- **(A3) Time-varying weights p_b/r_b(t)** (CR4's storage). The certificate's bound grows like exp(TV), and with Bayes gains it never certifies.
- **(A4) Remove pooling over guests** (each guest's share set to 1). The star's condition becomes a sum over guests instead of one guest's loop.
- **(A5) Turn relaxation off.** δ̄ → 0, Prop. M(b)'s margin vanishes, and the per-tick condition of Prop. K(b) eventually holds for any loop. Predicted: −d𝔈/dt falls like 1/t.
- **(A6) Set every reciprocity shape symmetric** (no negative canonical correlation). ℭ^pair falls to the design-route skew alone.

---

## 11. Checks run (equations only; /tmp/claude-0/cs4/checks.py and an appended block; output in /tmp/claude-0/cs4/checks.out)

| Id | What | Result |
|---|---|---|
| C1 | Prop. M's cross-term bound: max over 5000 random loops (J, P) with δκ_J < α of λ_max(sym(P^{−½}PD(J − I)P^{−½})) + (α − δκ_J) | −2.4·10⁻⁷ (never positive) |
| C2 | (KM) on 5000 random loops with random relaxations; falling relaxation | max(lhs − rhs) = −6.8·10⁻³; change under falling gains max −8.7·10⁻⁴ |
| C3 | Skew loop k: spectral radius of I − λ(I − 𝒦) around 2/(1 + k²) | k = 3: 0.982 at λ = 0.18, 1.022 at λ = 0.22 (threshold 0.200); k = 1: 0.906 at 0.9 |
| C4, C4′ | Optimistic (Popov) step on the k = 3 loop | first unstable at λ = 0.20; no gain over the plain step, not adopted |
| C5′ | Star certificate ⇔ Σ_aligned a_jd_j < 1, against a search over 200 weight vectors per star | 2996 / 2996 agree |
| C6 | (I + Ī⁻¹F)⁻¹Ī⁻¹ = (Ī + F)⁻¹ | max abs error 8.3·10⁻¹⁷ |
| C7 | Logistic generalised self-concordance |ψ‴| ≤ ψ″ | max ratio 1 − 2·10⁻¹³ |
| C8 | (KR): d/dt ½ḡᵀPRḡ = (Rḡ)ᵀP∂ḡ(Rḡ) on a random nonlinear field | −0.670150 (finite difference) against −0.670152 |

(C5 in the first block used a wrong spoke weight for opposed spokes and is superseded by C5′; both are in checks.out.)

---

## 12. Sources

"Record" means abstract or listing seen this session; "prior reading" means not re-checked this session.
- Asi, H., and Duchi, J. C. (2019). Stochastic (approximately) proximal point methods: convergence, optimality, and adaptivity. *SIAM Journal on Optimization* 29(3), 2257–2290. Prior reading.
- Bach, F. (2010). Self-concordant analysis for logistic regression. *Electronic Journal of Statistics* 4, 384–414. Prior reading.
- Bahdanau, D., Cho, K., and Bengio, Y. (2014). Neural machine translation by jointly learning to align and translate. arXiv:1409.0473.
- Bauschke, H. H., and Combettes, P. L. (2017). *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*, 2nd ed. Springer. Prior reading.
- Bertsekas, D. P. (2011). Incremental proximal methods for large scale convex optimization. *Mathematical Programming* 129(2), 163–195. Prior reading.
- Bertsekas, D. P., and Tsitsiklis, J. N. (1989). *Parallel and Distributed Computation: Numerical Methods*. Prentice Hall.
- Borkar, V. S. (2008). *Stochastic Approximation: A Dynamical Systems Viewpoint*. Cambridge University Press.
- Carver, C. S., and Scheier, M. F. (1990). Origins and functions of positive and negative affect: a control-process view. *Psychological Review* 97(1), 19–35.
- Cohen, M. A., and Grossberg, S. (1983). Absolute stability of global pattern formation and parallel memory storage by competitive neural networks. *IEEE Transactions on Systems, Man, and Cybernetics* 13(5), 815–826.
- Demidovich, B. P. (1961). Dissipativity of a nonlinear system of differential equations. *Vestnik Moscow State University, Ser. Mat. Mekh.* 6, 19–27 (as cited by Pavlov et al. 2004).
- Facchinei, F., and Pang, J.-S. (2003). *Finite-Dimensional Variational Inequalities and Complementarity Problems*. Springer.
- Friston, K. (2010). The free-energy principle: a unified brain theory? *Nature Reviews Neuroscience* 11, 127–138. Friston, K. (2019). A free energy principle for a particular physics. arXiv:1906.10184.
- Graves, A., Wayne, G., and Danihelka, I. (2014). Neural Turing machines. arXiv:1410.5401.
- Gu, A., Goel, K., and Ré, C. (2022). Efficiently modeling long sequences with structured state spaces. *ICLR*. Gu, A., and Dao, T. (2023). Mamba. arXiv:2312.00752.
- Hassibi, B., Sayed, A. H., and Kailath, T. (1996). H∞ optimality of the LMS algorithm. *IEEE Transactions on Signal Processing* 44(2), 267–280.
- Hill, D. J., and Moylan, P. J. (1976). The stability of nonlinear dissipative systems. *IEEE Transactions on Automatic Control* 21(5), 708–711.
- Hines, G. H., Arcak, M., and Packard, A. K. (2011). Equilibrium-independent passivity: a new definition and numerical certification. *Automatica* 47(9), 1949–1956.
- Hopfield, J. J. (1984). Neurons with graded response have collective computational properties like those of two-state neurons. *PNAS* 81(10), 3088–3092.
- Joffily, M., and Coricelli, G. (2013). Emotional valence and the free-energy principle. *PLoS Computational Biology* 9(6), e1003094.
- Khalil, H. K. (2002). *Nonlinear Systems*, 3rd ed. Prentice Hall.
- Khan, M. E., and Rue, H. (2023). The Bayesian learning rule. *JMLR* 24(281), 1–46.
- Koch, A., Berberich, J., and Allgöwer, F. (2022). Provably robust verification of dissipativity properties from data. *IEEE Transactions on Automatic Control* 67(8), 4248–4255. Prior reading.
- Kozachkov, L., Ennis, M., and Slotine, J.-J. (2022). RNNs of RNNs: recursive construction of stable assemblies of recurrent neural networks. *NeurIPS* (repository note kozachkov-ennis-slotine-2022-rnns-of-rnns.md).
- Krasovskii, N. N. (1963). *Stability of Motion*. Stanford University Press (translation of the 1959 Russian edition).
- Kulis, B., and Bartlett, P. L. (2010). Implicit online learning. *ICML*. Prior reading.
- Kushner, H. J., and Yin, G. G. (2003). *Stochastic Approximation and Recursive Algorithms and Applications*, 2nd ed. Springer.
- Lohmiller, W., and Slotine, J.-J. E. (1998). On contraction analysis for non-linear systems. *Automatica* 34(6), 683–696 (repository note lohmiller-slotine-1998-contraction.md).
- Mendler-Dünner, C., Perdomo, J. C., Zrnic, T., and Hardt, M. (2020). Stochastic optimization for performative prediction. *NeurIPS*. Prior reading.
- Mertikopoulos, P., and Zhou, Z. (2019). Learning in games with continuous action sets and unknown payoff functions. *Mathematical Programming* 173, 465–507.
- Narang, A., Faulkner, E., Drusvyatskiy, D., Fazel, M., and Ratliff, L. J. (2023). Multiplayer performative prediction: learning in decision-dependent games. *JMLR* 24(202), 1–56. Record (abstract), https://jmlr.org/papers/v24/22-0131.html; arXiv:2201.03398.
- Ollivier, Y. (2018). Online natural gradient as a Kalman filter. *Electronic Journal of Statistics* 12(2), 2930–2961.
- Pavlov, A., Pogromsky, A., van de Wouw, N., and Nijmeijer, H. (2004). Convergent dynamics, a tribute to Boris Pavlovich Demidovich. *Systems & Control Letters* 52(3–4), 257–261.
- Perdomo, J. C., Zrnic, T., Mendler-Dünner, C., and Hardt, M. (2020). Performative prediction. *ICML*, PMLR 119, 7599–7609. Record (listing and abstract), https://proceedings.mlr.press/v119/perdomo20a.html; arXiv:2002.06673.
- Popov, L. D. (1980). A modification of the Arrow–Hurwicz method for search of saddle points. *Mathematical Notes* 28(5), 845–848.
- Ramsauer, H., et al. (2021). Hopfield networks is all you need. *ICLR*.
- Rao, C. R. (1948). Large sample tests of statistical hypotheses concerning several parameters with applications to problems of estimation. *Mathematical Proceedings of the Cambridge Philosophical Society* 44(1), 50–57.
- Rao, R. P. N., and Ballard, D. H. (1999). Predictive coding in the visual cortex. *Nature Neuroscience* 2, 79–87.
- Raskutti, G., and Mukherjee, S. (2015). The information geometry of mirror descent. *IEEE Transactions on Information Theory* 61(3), 1451–1457.
- Romer, A., Berberich, J., Köhler, J., and Allgöwer, F. (2019). One-shot verification of dissipativity properties from input–output data. *IEEE Control Systems Letters* 3(3), 709–714.
- Rosen, J. B. (1965). Existence and uniqueness of equilibrium points for concave n-person games. *Econometrica* 33(3), 520–534.
- Rupp, M., and Sayed, A. H. (1996). A time-domain feedback analysis of filtered-error adaptive gradient algorithms. *IEEE Transactions on Signal Processing* 44(6), 1428–1439.
- Russo, G., di Bernardo, M., and Sontag, E. D. (2013). A contraction approach to the hierarchical analysis and design of networked systems. *IEEE Transactions on Automatic Control* 58(5), 1328–1331.
- Schlag, I., Irie, K., and Schmidhuber, J. (2021). Linear transformers are secretly fast weight programmers. *ICML*.
- Sepulchre, R., Janković, M., and Kokotović, P. V. (1997). *Constructive Nonlinear Control*. Springer.
- Simpson-Porco, J. W. (2019). Equilibrium-independent dissipativity with quadratic supply rates. *IEEE Transactions on Automatic Control* 64(4), 1440–1455.
- Toulis, P., and Airoldi, E. M. (2017). Asymptotic and finite-sample properties of estimators based on stochastic gradients. *Annals of Statistics* 45(4), 1694–1727. Toulis, P., Airoldi, E. M., and Rennie, J. (2014). Statistical analysis of stochastic gradient methods for generalized linear models. *ICML*. Prior reading (CCR2's record for the 2017 paper).
- Vaswani, A., et al. (2017). Attention is all you need. *NeurIPS*.
- Weston, J., Chopra, S., and Bordes, A. (2015). Memory networks. *ICLR*.
- Willems, J. C. (1972). Dissipative dynamical systems, part I. *Archive for Rational Mechanics and Analysis* 45, 321–351.
- Willems, J. C., Rapisarda, P., Markovsky, I., and De Moor, B. L. M. (2005). A note on persistency of excitation. *Systems & Control Letters* 54(4), 325–329.
- Repository: round CR's CR1, CR3, CR4, CR6 and the three CR critiques; round CQ's CQ6; report.md; constraints.md; problem-internal-state-v2.md; problem-core-operation.md; brief.md.
